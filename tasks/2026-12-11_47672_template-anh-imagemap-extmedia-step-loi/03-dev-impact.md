# 03 — Đánh giá ảnh hưởng từ Dev

> Auto-fill từ Redmine #47672 (Journal #168735 + #168770 — Dev Studio) by `/new-task` (2026-12-11). Đây là input QUAN TRỌNG NHẤT để xác định coverage TCs — **cần Tester verify trước khi dùng cho `/write-tc` / `/review-tc`**.

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | `Do Van Tu TuDV` |
| Commit / Pull Request | `<chưa có link PR — commit trên branch: 25ce0a66825d18c7877dcf56639d5e74d9a2a5f5>` |
| Branch | `ai_studio_fixbug_47672` (nhánh gốc `release_step_20261209` @a9a568307363) |
| Ngày submit đánh giá | `2026-12-11` |
| Auto-filled | `2026-12-11 by /new-task` |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — chỉ tick khi đã đọc lại Section "Đánh giá ảnh hưởng" từ Redmine (Journal #168735 + #168770) và xác nhận đầy đủ 4 mục (nguyên nhân, cách fix, caller đã check, mục 4.1/4.2/4.3 không sót impact).

---

## 1. Nguyên nhân

Nhánh tải ảnh của `saveMedia` (`TemplateV2Service:1443/1459`, `ApiTemplateService:1980/1997`) dùng `str_replace('ext-media', FOLDER_MEDIA)` thay **mọi chuỗi con** chứa `"ext-media"`, không chỉ segment đầu path.

Với `FOLDER_MEDIA = '/ext-media-step/'` và `img_path` **đã ở dạng thư mục thật** `/ext-media-step/media/...` (do server upload trả về sẵn, không phải dạng chuẩn `/ext-media/...`), `str_replace` thay luôn chuỗi con `"ext-media"` nằm trong chính `"ext-media-step"` → path bị đổi sai thành `//ext-media-step/-step/media/...`.

Guard #45230 B11 `TemplateMediaPath::isAllowedDownloadPath()` chuẩn hoá path này ra `ext-media-step/-step/media/...`, không khớp prefix hợp lệ `ext-media-step/media/` → từ chối tải ảnh, `saveMedia` trả `false` → lưu mẫu tin ảnh có imagemap báo lỗi.

Trigger: ảnh **không có sẵn** trên server đang xử lý request (phải đi nhánh tải lại từ media server — case xảy ra khi request rơi sang server khác sau cân bằng tải, hoặc file local đã bị dọn), **và** `FOLDER_MEDIA` là dạng thư mục thật có prefix `ext-media` + hậu tố (vd `/ext-media-step/`), không phải dạng chuẩn `/ext-media/` hay không chứa chuỗi `ext-media` (vd `/msg_template/`).

Trước #45230, code đã sai tương tự (tạo thư mục rác `public/ext-media-step/-step/...` rồi ghi ảnh vào đó) nhưng vẫn "chạy được" (ghi nhầm chỗ, không bị chặn) nên không lộ; guard #45230 B11 mới biến nó thành lỗi lưu rõ ràng.

Cùng lỗi tồn tại ở **2 chỗ** (mỗi file 2 vị trí str_replace: `$imagePath` và `$tmpContent`):
- `TemplateV2Service::saveMedia` (web v2 + app mobile)
- `ApiTemplateService::saveMedia` (API save-template — MCP/job)

⚠️ Lưu ý Dev ghi rõ: nhánh `ai_studio_fixbug_47545` (ticket liên quan #47545) **vẫn còn nguyên** các str_replace lỗi này — cần đối chiếu khi 2 nhánh merge.

## 2. Cách fix

- **D-1**: Thêm `TemplateMediaPath::toMediaFolderPath($path)` — chỉ thay segment `ext-media` **đứng đầu path và theo sau là `/`** (regex `#^(/*)ext-media(?=/)#`, dùng `preg_replace_callback`). Hành vi:
  - Path dạng chuẩn `/ext-media/...` → cho kết quả **giống hệt** `str_replace` cũ.
  - Path **đã ở thư mục thật** (vd `/ext-media-step/media/...`) → **giữ nguyên**, không bị đổi sai nữa.
  - `FOLDER_MEDIA = 'ext-media'` (không đổi, môi trường chuẩn) → không đổi, như cũ.
- **D-2**: Thay cả 4 chỗ `str_replace('ext-media', FOLDER_MEDIA)` trong `saveMedia` của `TemplateV2Service` và `ApiTemplateService` bằng helper `toMediaFolderPath()` mới.
- **D-3**: Bổ sung test `QueueRetryAndMediaPath45230Test`:
  - Path thật của bot 82452 (`/ext-media-step/media/...`) với `FOLDER_MEDIA` cả 2 dạng `'/ext-media-step/'` và `'ext-media-step/'` → giữ nguyên + qua guard `isAllowedDownloadPath`.
  - Path dạng chuẩn → đổi giống cách cũ (không regression).
  - URL ngoài (`https://...`, `//host/...`) hoặc path có `..`/local → vẫn bị guard chặn (không mở lỗ hổng bảo mật).

**Điểm Dev gợi ý test (từ Journal #168770 — tham khảo khi viết TC, không thay cho 81 quan điểm checklist):**

- Môi trường `FOLDER_MEDIA=/ext-media-step/` (STEP): app mobile tạo mẫu tin ảnh, upload ảnh, bật imagemap + đặt vùng, lưu khi file ảnh **không có** trên server xử lý (xoá file local sau upload, hoặc request rơi sang server khác). Kỳ vọng: lưu thành công, không log `img_path ngoài thư mục media`, không báo Chatwork.
- Cùng kịch bản ở web v2 (mẫu tin, kịch bản bước, gửi hàng loạt, sự kiện, chat hẹn giờ) và API save-template (MCP): lưu thành công, ảnh imagemap được sinh ra.
- Sau khi lưu: file ảnh tải về đúng chỗ `public/ext-media-step/media/images/{admin}/{bot}/...`, không sinh thư mục rác `ext-media-step/-step/...`.
- Hồi quy: `img_path` dạng chuẩn `/ext-media/media/...` vẫn lưu được như trước, kể cả trên môi trường `FOLDER_MEDIA=/msg_template/` (không chứa `ext-media`).
- Hồi quy bảo mật: `img_path` là URL `https://...`, `//host/...`, đường dẫn local máy hoặc có `..` vẫn bị từ chối, báo lỗi lưu có kiểm soát (không lỗi 500).
- Ảnh đã có sẵn local: lưu imagemap vẫn đọc ảnh local, không tải lại (không đi qua nhánh sửa).

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | `TemplateV2Service::saveMedia` (web v2, app mobile) | Thay 2 chỗ `str_replace('ext-media', FOLDER_MEDIA)` → `TemplateMediaPath::toMediaFolderPath()` | Root cause chính — nhánh tải ảnh khi ảnh không có sẵn local |
| 2 | `ApiTemplateService::saveMedia` (API save-template, MCP/job) | Thay 2 chỗ `str_replace('ext-media', FOLDER_MEDIA)` → `TemplateMediaPath::toMediaFolderPath()` | Cùng lỗi, caller khác (API thay vì web/mobile) |
| 3 | `TemplateMediaPath` (class dùng chung) | Thêm helper mới `toMediaFolderPath()`; `isAllowedDownloadPath()` (guard #45230 B11) **không đổi** nhưng nay nhận input đã qua helper mới | Chuẩn hoá path trước khi guard kiểm tra |
| 4 | `AffiliateManagementController:834` | **KHÔNG sửa** — Dev liệt kê "việc cần làm thêm, ngoài phạm vi task", vẫn dùng `str_replace('ext-media', FOLDER_MEDIA)` cùng pattern lỗi | Dev chủ động để ngoài phạm vi #47672, cần ticket riêng |

File đã sửa (nguyên văn Dev, repo `php-web`):
```
app/Services/Templates/ApiTemplateService.php     |  8 +---
app/Services/Templates/TemplateMediaPath.php      | 22 +++++++++++
app/Services/Templates/TemplateV2Service.php      |  8 +---
tests/Feature/QueueRetryAndMediaPath45230Test.php | 45 +++++++++++++++++++++++
4 files changed, 71 insertions(+), 12 deletions(-)
```

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | `TemplateV2Service::saveMedia` | `app/Services/Templates/TemplateV2Service.php` | Direct | Chỉ nhánh tải ảnh khi ảnh không có sẵn local; nhánh ảnh có sẵn local không đổi |
| F2 | `ApiTemplateService::saveMedia` | `app/Services/Templates/ApiTemplateService.php` | Direct | Caller: API save-template, dùng cho MCP/job |
| F3 | `TemplateMediaPath::toMediaFolderPath` (mới) | `app/Services/Templates/TemplateMediaPath.php` | Direct (hàm mới) | Helper dùng chung cho F1 + F2 |
| F4 | `TemplateMediaPath::isAllowedDownloadPath` (guard #45230 B11) | `app/Services/Templates/TemplateMediaPath.php` | Indirect | Logic guard không đổi, nhưng input nay đi qua F3 trước — cần regression bảo mật (URL ngoài / `..` / local path vẫn phải bị chặn) |

### 4.2. List data bị update khi fix bug

Theo Dev: **không có** migration / thay đổi dữ liệu DB (đã kiểm diff).

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | — | — | Không có data/DB bị chạm. Thư mục rác `public/ext-media-step/-step/...` do code **cũ** (trước fix) sinh ra là file trên server, không phải dữ liệu DB — Dev note cần dọn tay trên server STEP/production, không phải việc của test. Không cần recover data (lần lưu lỗi bị guard chặn trả `false` **trước khi ghi** template, không có bản ghi hỏng/ghi dở — #45529). |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | Lưu mẫu tin ảnh có imagemap — Web v2 (mẫu tin, kịch bản bước テンプレート, gửi hàng loạt, sự kiện, chat hẹn giờ) | F1 | Medium (chỉ nhánh ảnh không có sẵn local — khó tự tái hiện, cần giả lập: xoá file local sau upload / điều kiện load-balance 2 server) |
| T2 | Lưu mẫu tin ảnh có imagemap — App Mobile LME (tạo/lưu mẫu tin) | F1 | Medium — đúng case gốc trong log lỗi (bot_id=82452) |
| T3 | API save-template (`Api/TemplateController`) — MCP/job gọi | F2 | Medium |
| T4 | Guard bảo mật `isAllowedDownloadPath` (chặn path ngoài thư mục media) | F3, F4 | Low — logic guard không đổi, nhưng regression bảo mật vẫn cần test (không mở lỗ hổng do refactor path trước khi guard) |
| T5 | `AffiliateManagementController` (vẫn còn `str_replace` lỗi cũ, ngoài phạm vi #47672) | Dev note "việc cần làm thêm" | — Không đề xuất TC trong task này. Chỉ ghi nhận để Leader theo dõi/mở ticket riêng |

---

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót — đặc biệt `AffiliateManagementController` để ngoài phạm vi, và nhánh `ai_studio_fixbug_47545` còn code lỗi cũ)
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file) — Dev khẳng định không có data impact, cần verify
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
