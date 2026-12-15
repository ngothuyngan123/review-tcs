# 03 — Đánh giá ảnh hưởng từ Dev

> Auto-fill từ Redmine #47561 — ticket có **4 vòng Dev handoff** (10/12 11:00 → 14:30 → 15:49 → 17:03). File này dùng **bản handoff cuối cùng (17:03, commit `daade23b27de`)** làm chuẩn vì nó **cumulative** (gộp đủ D-1 → D-14 của các vòng trước). Toàn văn từng vòng xem ở `01-bug-task.md` mục Journal.

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | Dev Studio (không có tên cá nhân cụ thể trên Redmine) |
| Commit / Pull Request | `daade23b27deaea150e8992ee878497a09f72fb1` (bản cuối); các commit trung gian: `4804dd20a90602b93afa91719484d4b0fe1dd066` → `4848861eff7dac5fc8c9e63aac44710b129c3c6a` → `782e1995fa09b4a21dbdb7cddcee12df12f76210` → `daade23b27de...` |
| Branch | `ai_studio_fixbug_47561` (nhánh gốc `release_step_20261209 @f619a7600a01`) |
| Ngày submit đánh giá | 2026-12-10 (handoff cuối 17:03) |
| Auto-filled | 2026-12-11 by /new-task |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — chỉ tick khi đã đọc lại 4 vòng Journal ở `01-bug-task.md` và xác nhận đầy đủ 4 mục (nguyên nhân, cách fix, caller đã check, mục 4.1/4.2/4.3 không sót impact). ⚠️ Lưu ý riêng: cần xác nhận thêm trạng thái #47582 và #7843 (xem Ghi chú Leader ở file 01).

---

## 1. Nguyên nhân

**3 lỗi gốc (ticket ban đầu):**
1. `TemplateV2Service::saveButton` dòng 672 (và bản sao `ApiTemplateService` dòng 1272) dùng `$panel['image_server'] ?? env('URL_SERVER_MEDIA')`. MCP luôn gửi `image_server = ""` nên khi ảnh panel chưa có trên máy xử lý request, `getimagesize()` nhận đường dẫn tương đối và ném exception.
2. Dòng 851 (và bản sao `ApiTemplateService` dòng 1428) đọc `$button['flag_open_url_in_browser']` không có mặc định → request thiếu khoá bị Undefined array key → 500.
3. `ConversationService::getFriend` dòng 211 đọc thẳng `$request['page']` trong khi controller cho phép thiếu `page` → 500.

**Phát sinh thêm trong quá trình fix (vòng 2 — 14:30):**
4. Nhánh ảnh panel không có trên máy xử lý (local) nhưng `image_server` rỗng vẫn bị lưu `""` thay vì trỏ về media server → màn sửa step/job lấy ảnh sai host (#7844). `getimagesize(URL)` 404 ném `ErrorException` thô, nhánh báo lỗi rõ nghĩa `width and height empty path` không bao giờ chạy tới (#7845).

**Phát sinh thêm (vòng 3 — 15:49, #47585):**
5. `chat-v2.js` handler cuộn `#list_friend2` (dòng 1102-1109) không kiểm `isFetching`: đổi bộ lọc trong lúc danh sách đang cuộn ở đáy → list bị xoá kéo theo sự kiện cuộn → `is_more_friend` vẫn `true` của bộ lọc cũ → trang 2 được tải song song với trang 1, có thể đứng đầu danh sách mới.

**Phát sinh thêm (vòng 4 — 17:03, #47606):**
6. `chat-v2.js filterFriend()` xoá danh sách rồi gửi request mới mà không huỷ request cũ; `loadFriend()` nối mọi response vào `listFriend` không kiểm response có thuộc lượt tải hiện tại — đổi bộ lọc liên tục lúc đang tải → response của bộ lọc cũ / response trùng lặp đều vào danh sách.

(5) và (6) là lỗi **có sẵn trên base** `release_step_20261209`, KHÔNG do 3 lỗi gốc gây ra — Dev phát hiện qua QA Test Studio và fix chung branch này.

## 2. Cách fix

Cumulative, trạng thái cuối cùng (bản 17:03):

| Mã | Fix | Vị trí |
|---|---|---|
| D-1 | `image_server` rỗng → fallback `URL_SERVER_MEDIA` dùng `!empty()` thay `??` | `TemplateV2Service.php:672` |
| D-2 | Tương tự D-1 (bản sao, lối vào broadcast MCP) | `ApiTemplateService.php:1272` |
| D-3 | `$button['flag_open_url_in_browser'] ?? null` | `TemplateV2Service.php:851` |
| D-4 | Tương tự D-3 (bản sao) | `ApiTemplateService.php:1428` |
| D-5 | `page` mặc định `1` khi thiếu (theo tiền lệ #45186) | `ConversationService::getFriend` |
| D-7 | Nhánh ảnh panel không có trên máy (local) → lưu `image_server = URL_SERVER_MEDIA` khi rỗng, thay vì giữ `""` | `TemplateV2Service.php:713`, `ApiTemplateService.php:1308` |
| D-8 | Đo ảnh qua URL bằng `@getimagesize` để ném đúng lỗi `'width and height empty path'` thay vì để Laravel ném `ErrorException` thô | `TemplateV2Service.php:673`, `ApiTemplateService.php:1273` |
| D-9 | Cập nhật test `image_server` rỗng (kỳ vọng `URL_SERVER_MEDIA`) + test ảnh thiếu mọi nơi | test suite |
| D-10 | Handler cuộn `#list_friend2` thêm điều kiện `!t.isFetching` — không tải trang 2 song song khi danh sách đang tải lại | `public/js/chats/chat-v2.js` (#47585) |
| D-11 | Cache-buster `chat-v2.js` → `-47585` | `index.blade.php` |
| D-12 | `loadFriend()`: bộ đếm lượt `friendListGen` (tăng khi tải trang 1); bỏ response/lỗi của lượt cũ | `chat-v2.js` (#47606) |
| D-13 | `filterFriend()`: chỉ hạ `isLoadingSearch` khi không còn request đang tải (`!isFetching`) | `chat-v2.js` |
| D-14 | Cache-buster `chat-v2.js` `-47585` → `-47606` | `index.blade.php` |

File đã sửa (final diff, bản 17:03):
```
app/Services/ConversationService.php               |   4 +-
app/Services/Templates/ApiTemplateService.php      |   8 +-
app/Services/Templates/TemplateV2Service.php       |   8 +-
public/js/chats/chat-v2.js                         |  41 ++++++---
resources/views/basic/chat/index.blade.php         |   2 +-
.../ConversationGetFriendDefaultParamsTest.php     |  19 +++-
tests/Feature/T17BaseHttpTimeoutF62Test.php        |   3 +-
tests/Feature/TemplateLocalImagePath45251Test.php  | 100 +++++++++++++++++++++
8 files changed, 162 insertions(+), 23 deletions(-)
```

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | `ApiTemplateService::saveButton` (bản sao `TemplateV2Service::saveButton`, lối vào MCP broadcast) | D-2, D-4, D-7, D-8 áp song song | Trùng logic, phải sửa đồng bộ cả 2 service |
| 2 | Job Java `MessageBuilder` (đọc `tmp_button.image_server` + `buttons.flag_open_url_in_browser` qua `getImageServerWithDefault`) | Không sửa code job — Dev xác nhận job đọc `null`/`URL_SERVER_MEDIA` an toàn (`isOpenUrlInBrowser` coi `null` là `false`) | Đảm bảo dữ liệu mới (null / URL_SERVER_MEDIA) không làm job gửi tin lỗi |
| 3 | `Basic\ChatController::getFriends` (caller duy nhất của `ConversationService::getFriend`) | Không sửa, chỉ service tầng dưới đổi | Xác nhận không còn caller khác bị ảnh hưởng |
| 4 | `chat-v2.js` mọi lối vào tải danh sách bạn (mở màn, lọc nhanh, lọc tag, xoá lọc, modal lọc, tìm kiếm/pendingTerm, deep link `friend_id`, cuộn tải thêm) | D-10, D-12, D-13 | Handler cuộn + `loadFriend`/`filterFriend` dùng chung cho mọi lối vào này |

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | `TemplateV2Service::saveButton` — web `/ajax/template-v2/save-template`, mọi `actionType` (template, scenario, sendAll, event, schedule_send) | `app/Services/Templates/TemplateV2Service.php` | Direct | D-1, D-3, D-7, D-8 |
| F2 | `ApiTemplateService::saveButton` — MCP `/api/mobile/create-template`, `/api/mobile/update-template`, `/api/mobile/save-template` (broadcast) | `app/Services/Templates/ApiTemplateService.php` | Direct (bản sao logic F1) | D-2, D-4, D-7, D-8 |
| F3 | `ConversationService::getFriend` — `/basic/chat/get-friends` | `app/Services/ConversationService.php` | Direct | D-5 |
| F4 | `chat-v2.js loadFriend()` / `filterFriend()` — màn 1:1チャット danh sách bạn bè | `public/js/chats/chat-v2.js` | Direct | D-10, D-12, D-13; mọi lối vào tải danh sách bạn |
| F5 | Job Java `MessageBuilder.getImageServerWithDefault` — đọc `tmp_button.image_server` khi gửi tin có panel ảnh | job gửi tin (Java, ngoài repo php-web) | Indirect | Đọc dữ liệu mới (URL_SERVER_MEDIA) — Dev xác nhận an toàn, KHÔNG sửa code job |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | `tmp_button.image_server` | UPDATE (hành vi lưu) | Trước: có thể lưu `""`. Sau D-7: panel ảnh không có local → lưu `URL_SERVER_MEDIA` thay vì rỗng |
| D2 | `buttons.flag_open_url_in_browser` | UPDATE (hành vi lưu) | Trước: Undefined index → 500 (không lưu được). Sau D-3/D-4: lưu `null` khi thiếu khoá |
| D3 | Không có migration DB (Dev xác nhận "đã kiểm diff — không có") | — | — |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | Lưu Template form (ボタン・カルーセル) qua web — mọi context (テンプレート, 一斉配信, シナリオ, イベント, 予約配信) | F1, D1, D2 | Medium — điều kiện hẹp (chỉ khi input rỗng/thiếu khoá) nhưng chạm hàm `saveButton` dùng chung mọi actionType |
| T2 | Lưu/broadcast Template form qua MCP (`create-template`, `update-template`, `save-template`) | F2, D1, D2 | Medium — bản sao logic T1, MCP luôn gửi `image_server=""` nên là nguồn gốc kích hoạt bug |
| T3 | Job gửi tin (一斉配信, ステップ配信) đọc panel ảnh + nút URL | F5, D1, D2 | Low — chỉ đọc dữ liệu, Dev đã xác nhận an toàn với null/URL_SERVER_MEDIA |
| T4 | Màn chat 1:1 (1:1チャット) — danh sách bạn bè: lọc nhanh, lọc tag, tìm kiếm, cuộn tải thêm, deep link `friend_id`, `get-friends` thiếu `page` | F3, F4 | Medium — JS dùng chung cho MỌI lối vào tải danh sách, 2 bug con (#47585, #47606) phát sinh ngay trong quá trình fix cho thấy vùng này dễ regression |

---

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix — **lưu ý: 6 nguyên nhân (3 gốc + 3 phát sinh), không chỉ 3 lỗi ban đầu**
- [ ] Mục 2 (cách fix) có thể trace về code — 14 điểm sửa D-1 → D-14, đã liệt kê commit cuối
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót) — đặc biệt xác nhận Job Java (F5) không cần sửa code
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC — **đặc biệt: #47582 (có coi là đã fix gộp qua #47585/#47606 chưa?) và NEW-39 đang `fail` trên Studio (xem file 04 + ghi chú ở file 01)**
