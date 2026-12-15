# 01 — Bug Task từ khách hàng

> Auto-fill từ Redmine #47672 by `/new-task` (2026-12-11). File chỉ giữ thông tin cần để viết/review TC — metadata khác (ngày báo cáo, priority, URL) tra thẳng trên Redmine khi cần.

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#47672 — [Template][Mobile] Lưu mẫu tin ảnh có imagemap lỗi khi img_path đã ở thư mục thật (/ext-media-step/...): str_replace thay ext-media lần 2 → guard #45230 B11 từ chối` |
| Module / Màn hình | `Template (mẫu tin ảnh có imagemap) — Web v2 (mẫu tin / kịch bản bước / gửi hàng loạt / sự kiện / chat hẹn giờ), App Mobile LME (tạo/lưu mẫu tin), API save-template (Api/TemplateController — dùng cho MCP/job)` |

## Mô tả bug (bản dịch tiếng Việt)

**Hiện tượng**

Log production ngày 2026-12-10 12:43:08 (laravel-2026-12-10.log dòng 13355850), bot_id=82452 (admin U46620):
```
[TemplateMobileController@saveTemplateInternal] [Mobile][createTemplate][B82452] start
[TemplateMediaPath@reportRejected:114] TemplateV2Service::saveMedia img_path ngoài thư mục media, bỏ qua tải ảnh bot_id=82452 img_path=/ext-media-step/media/images/46620/82452/bill-item/YZspPzs1Mt6QBu9Nhp1jJQCfGVbhYvbpx6L6vhgt.png
```
Chatwork: "TemplateV2Service::saveMedia img_path không hợp lệ (không tạo thư mục dưới public, bỏ qua tải ảnh image map)" → `saveMedia` trả `false`, lưu mẫu tin ảnh có imagemap bị lỗi.

**Nguyên nhân**

- `img_path` là đường dẫn hợp lệ do chính server sinh khi upload (`Api/TemplateController:238`: `env('FOLDER_MEDIA') . 'media/images/.../bill-item/'`), đã ở dạng thư mục thật `/ext-media-step/...` chứ không phải dạng chuẩn `/ext-media/...`.
- Ảnh không có ở server đang xử lý (upload ở server khác, cùng bối cảnh #47545) nên đi nhánh tải ảnh trong `saveMedia`.
- Nhánh này luôn chạy `str_replace("ext-media", env('FOLDER_MEDIA'), $imagePath)` — thay cả chuỗi con, nên `/ext-media-step/media/...` thành `//ext-media-step/-step/media/...`.
- Guard #45230 B11 `TemplateMediaPath::isAllowedDownloadPath()` chuẩn hoá ra `ext-media-step/-step/media/...`, không khớp prefix `ext-media-step/media/` → từ chối.
- Trước #45230 code cũng đã sai (tạo thư mục rác `public/ext-media-step/-step/...` rồi ghi ảnh vào đó) nhưng vẫn chạy được nên không lộ; guard mới biến nó thành lỗi lưu.

Cùng lỗi ở `TemplateV2Service::saveMedia` và `ApiTemplateService::saveMedia` (2 chỗ str_replace mỗi file: `$imagePath` và `$tmpContent`).
Lưu ý: nhánh `ai_studio_fixbug_47545` vẫn còn nguyên các str_replace này.

**Hướng sửa (Dev, phần trong Description — xem thêm 03-dev-impact.md)**

- Thêm `TemplateMediaPath::toMediaFolderPath($path)`: chỉ thay segment `ext-media` đứng đầu path và theo sau là `/` (regex `#^(/*)ext-media(?=/)#`). Dạng chuẩn `/ext-media/...` cho kết quả giống hệt str_replace cũ; path đã ở thư mục thật giữ nguyên; `FOLDER_MEDIA = 'ext-media'` thì không đổi như cũ.
- Thay 4 chỗ str_replace trong `saveMedia` của `TemplateV2Service` và `ApiTemplateService` bằng helper này.
- Test `QueueRetryAndMediaPath45230Test`: path thật của bot 82452 với `FOLDER_MEDIA '/ext-media-step/'` và `'ext-media-step/'` giữ nguyên + qua guard; dạng chuẩn đổi giống cách cũ; URL vẫn bị chặn.

**Phạm vi ảnh hưởng (theo Dev)**

Lưu mẫu tin ảnh có imagemap (web v2, Mobile, API save-template) khi ảnh không có trên server đang xử lý request. Các luồng gửi img_path dạng chuẩn `/ext-media/...` không thay đổi kết quả.

## Steps to reproduce

<!-- Redmine không có section "Tái hiện bug" riêng — bug được Dev tự phát hiện từ log production, không phải QA report theo format Steps/Expected/Actual. -->

1.
2.
3.

## Expected result

-

## Actual result

-

> ⚠️ Bug không tái hiện được theo format Steps/Expected/Actual trong Redmine — bug do Dev tự phát hiện qua log production + phân tích code, root cause đã được Dev confirm qua đánh giá ảnh hưởng (xem `03-dev-impact.md`). TCs nên tập trung verify cách fix (dựng lại điều kiện: `FOLDER_MEDIA` dạng thư mục thật, ảnh không có sẵn local) + regression impact.

## Ảnh / video / log đính kèm

- [ ] Có screenshot
- [ ] Có video
- [x] Có log / request-response

Log production trích trong Mô tả bug (laravel-2026-12-10.log dòng 13355850) — không có attachment đính kèm trên Redmine (0 attachments).

## Ghi chú thêm của Leader

- Liên quan #47545 (bối cảnh ảnh upload ở server khác, dẫn tới việc đi nhánh tải ảnh trong `saveMedia`) — nên đối chiếu khi review để tránh trùng/conflict TC.
- Bug chỉ xảy ra khi **đồng thời** 2 điều kiện: (1) `FOLDER_MEDIA` là dạng thư mục thật có tiền tố `ext-media` + hậu tố (vd `/ext-media-step/`, không phải `/ext-media/` chuẩn hay không chứa `ext-media` như `/msg_template/`), và (2) ảnh không có sẵn trên server đang xử lý request (phải tải lại từ media server). Môi trường cần: STEP (FOLDER_MEDIA=/ext-media-step/).
- Dev note: "Việc cần người làm thêm (ngoài phạm vi task)" — `AffiliateManagementController:834` vẫn dùng `str_replace('ext-media', FOLDER_MEDIA)` trên toàn chuỗi, cùng pattern lỗi nhưng Dev để ngoài phạm vi task này (chưa sửa) → không đề xuất TC cho chỗ này trong task #47672, chỉ ghi nhận để leader theo dõi ticket riêng. Đồng thời còn thư mục rác `public/ext-media-step/-step/...` trên server STEP/production do code cũ sinh ra, cần dọn (không phải việc của test).
- Theo Dev: không có migration / thay đổi dữ liệu DB; không cần recover data (lần lưu bị guard từ chối trả `false` trước khi ghi template, không có bản ghi hỏng).
- Branch: `ai_studio_fixbug_47672` (từ `release_step_20261209`).

## Dữ liệu định danh ca lỗi

| Mục | Giá trị |
|---|---|
| bot_id | `82452` |
| admin_id (U) | `46620` (không phải friend — bug ở bước lưu mẫu tin, không liên quan friend cụ thể) |
| Đối tượng cấu hình | `Mẫu tin ảnh có imagemap — bill-item image, img_path=/ext-media-step/media/images/46620/82452/bill-item/YZspPzs1Mt6QBu9Nhp1jJQCfGVbhYvbpx6L6vhgt.png` |
| Thời điểm lỗi | `2026-12-10 12:43:08` |
| Đối chứng | `img_path dạng chuẩn /ext-media/... hoặc ảnh đã có sẵn local → lưu thành công (không đổi hành vi)` |

## Journal / note từ Redmine (nguyên văn)

**Journal #168735 — Dev Studio — 2026-12-11:**

```
Dev Studio · Nguyên nhân & hướng sửa

Nguyên nhân:
Nhánh tải ảnh của saveMedia (TemplateV2Service:1443/1459, ApiTemplateService:1980/1997) dùng str_replace('ext-media', FOLDER_MEDIA) thay mọi chuỗi con. Với FOLDER_MEDIA '/ext-media-step/' và img_path đã ở thư mục thật '/ext-media-step/media/...' (do upload trả về), path bị đổi thành '//ext-media-step/-step/media/...', nên guard #45230 B11 isAllowedDownloadPath() từ chối và việc lưu mẫu tin ảnh có imagemap báo lỗi.

Hướng sửa:
- D-1 Thêm TemplateMediaPath::toMediaFolderPath(): chỉ thay segment ext-media đứng đầu path (regex #^(/*)ext-media(?=/)#, preg_replace_callback)
- D-2 Thay 4 chỗ str_replace('ext-media', FOLDER_MEDIA) trong saveMedia của TemplateV2Service và ApiTemplateService bằng helper mới
- D-3 Bổ sung QueueRetryAndMediaPath45230Test: path thật /ext-media-step/... giữ nguyên và qua guard, dạng chuẩn giống cách cũ, URL vẫn bị chặn
```

**Journal #168770 — Dev Studio — 2026-12-11:**

```
Dev handoff — 11/12 16:02 · nhánh ai_studio_fixbug_47672

Nguyên nhân:
Nhánh tải ảnh của saveMedia (TemplateV2Service:1443/1459, ApiTemplateService:1980/1997) dùng str_replace('ext-media', FOLDER_MEDIA) thay mọi chuỗi con. Với FOLDER_MEDIA '/ext-media-step/' và img_path đã ở thư mục thật '/ext-media-step/media/...' (do upload trả về), path bị đổi thành '//ext-media-step/-step/media/...', nên guard #45230 B11 isAllowedDownloadPath() từ chối và việc lưu mẫu tin ảnh có imagemap báo lỗi.

Nội dung thay đổi:
- Lưu mẫu tin ảnh có imagemap (web v2: mẫu tin, kịch bản bước, gửi hàng loạt, sự kiện, chat hẹn giờ): img_path dạng /ext-media-step/media/... không còn bị đổi sai thành /ext-media-step/-step/... nên không còn bị từ chối khi phải tải ảnh về.
- App mobile – lưu mẫu tin ảnh có imagemap: hết lỗi 'Save template error' trong trường hợp trên.
- API save-template (Api/TemplateController, dùng cho MCP/job): sửa tương tự trong ApiTemplateService.

File đã sửa (php-web):
  app/Services/Templates/ApiTemplateService.php     |  8 +---
  app/Services/Templates/TemplateMediaPath.php      | 22 +++++++++++
  app/Services/Templates/TemplateV2Service.php      |  8 +---
  tests/Feature/QueueRetryAndMediaPath45230Test.php | 45 +++++++++++++++++++++++
  4 files changed, 71 insertions(+), 12 deletions(-)

Đánh giá ảnh hưởng — Rủi ro thấp: Thay đổi nhỏ, chỉ trong nhánh tải ảnh của saveMedia. Path dạng chuẩn cho kết quả giống code cũ và guard bảo mật giữ nguyên. Riêng việc tải thật từ media server chưa được kiểm chứng ở runtime.
- TemplateV2Service::saveMedia: mọi màn web v2 và app mobile lưu tin ảnh có imagemap. Thay đổi chỉ nằm ở nhánh ảnh không có sẵn local.
- ApiTemplateService::saveMedia: API save-template do MCP/job gọi.
- TemplateMediaPath (class dùng chung, có thêm helper mới): guard isAllowedDownloadPath không đổi, nhưng nay nhận path từ helper mới.
- Môi trường có FOLDER_MEDIA không chứa 'ext-media' (vd /msg_template/): kết quả đổi path giống hệt trước.

Migration / thay đổi dữ liệu: không có (đã kiểm diff).

Recover dữ liệu: Không cần recover — Lần lưu bị guard từ chối trả false trước khi ghi template (#45529; Mobile chỉ đổi name/category khi status true), nên không có bản ghi hỏng hay ghi dở. Người dùng đã thấy lỗi và lưu lại được sau khi có bản sửa. Thư mục rác public/ext-media-step/-step/ do code trước #45230 sinh ra là file trên server, không phải dữ liệu DB.

Việc cần người làm thêm (ngoài phạm vi task):
- AffiliateManagementController:834 vẫn dùng str_replace('ext-media', FOLDER_MEDIA) trên toàn chuỗi. Cần đánh giá, và nếu cần thì sửa bằng TemplateMediaPath::toMediaFolderPath trong ticket riêng.
- Dọn thư mục rác public/ext-media-step/-step/... trên các server web STEP/production (do code trước #45230 sinh ra).

Điểm cần test:
- Môi trường có FOLDER_MEDIA=/ext-media-step/ (STEP): app mobile tạo mẫu tin ảnh, upload ảnh, bật imagemap và đặt vùng, rồi lưu khi file ảnh không có trên server xử lý (ví dụ xoá file local sau khi upload, hoặc request rơi sang server khác sau cân bằng tải). Kỳ vọng: lưu thành công, không có log 'img_path ngoài thư mục media', không có báo Chatwork.
- Cùng kịch bản trên ở web v2 (mẫu tin, kịch bản bước, gửi hàng loạt, sự kiện, chat hẹn giờ) và API save-template (MCP): lưu thành công, ảnh imagemap được sinh ra.
- Sau khi lưu, file ảnh được tải về đúng chỗ public/ext-media-step/media/images/{admin}/{bot}/... Không sinh thư mục rác dạng ext-media-step/-step/...
- Hồi quy: img_path dạng chuẩn /ext-media/media/... vẫn lưu được như trước, kể cả trên môi trường FOLDER_MEDIA=/msg_template/.
- Hồi quy bảo mật: img_path là URL https://..., //host/..., đường dẫn local máy hoặc có '..' vẫn bị từ chối, báo lỗi lưu có kiểm soát (không lỗi 500).
- Ảnh đã có sẵn local: lưu imagemap vẫn đọc ảnh local, không tải lại.

Branch: ai_studio_fixbug_47672
- sns-line: ai_studio_fixbug_47672 (nhánh gốc release_step_20261209 @a9a568307363, commit 25ce0a66825d18c7877dcf56639d5e74d9a2a5f5)
```
