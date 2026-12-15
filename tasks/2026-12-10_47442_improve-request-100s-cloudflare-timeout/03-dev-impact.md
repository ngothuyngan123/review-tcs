# 03 — Đánh giá ảnh hưởng từ Dev

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | Thanh Phương (`issue.assigned_to`); handoff ghi tên tác nhân "Dev Studio" |
| Commit / Pull Request | `<chưa có link PR>` — commit `99417fbf11159f81a4c28c4d2e611f04d84950f3` trên nhánh `ai_studio_implement_47442` |
| Branch | `ai_studio_implement_47442` (base `release_staging_20261127@df8b30532acf`) |
| Ngày submit đánh giá | 2026-12-08 (journal #163782, 16:23 — lượt bàn giao cuối, không có commit mới so với lượt #163685 14:28) |
| Auto-filled | 2026-12-10 by /new-task |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — chỉ tick khi đã đọc lại Section "Đánh giá ảnh hưởng" từ Redmine và xác nhận đầy đủ 4 mục (nguyên nhân, cách fix, caller đã check, mục 4.1/4.2/4.3 không sót impact).

> ⚠️ **Input thiếu**: Redmine #47442 **không có section "Đánh giá ảnh hưởng phía dev" theo format chuẩn** trong Description — toàn bộ nội dung dưới đây được trích từ journal handoff #163782 (08/12, 16:23, đầy đủ nhất trong 2 lượt bàn giao) + #163775 (verdict 4 bug automation). Đây là ticket **Improve nội bộ** (tối ưu performance, giữ nguyên input/output), không phải bug-fix thông thường, nên không có mục "Nguyên nhân bug" cổ điển — thay vào đó là "Vấn đề cần tối ưu" theo từng D-x.

---

## 1. Nguyên nhân

<!-- "Nguyên nhân" ở đây = lý do cần tối ưu (không phải root cause của bug) -->

Dev **không viết mục nguyên nhân riêng**. Dưới đây chỉ là phần suy ngược từ câu chữ của "Hướng sửa" / "Nội dung thay đổi" (chỗ nào Dev không nói thì ghi rõ):

4 nhóm request hay vượt **100s** (ngưỡng timeout của Cloudflare):

1. **友だち追加履歴 theo ngày**: Dev ghi "lấy landing theo lô **thay N+1**", "không còn truy vấn từng friend" → base truy vấn từng friend.
2. **友だち追加履歴 31 ngày**: Dev ghi "số truy vấn cố định **thay vì 2 câu mỗi ngày**".
3. **Chat 1:1 — đổi 既読/未読 nhiều message**: Dev ghi "xử lý theo lô, badge đếm 1 lần" → base không xử lý theo lô. Dev không nói base đếm badge sai.
4. **Chat 1:1 — talk-list**: Dev ghi "hạ giới hạn thời gian của mỗi câu truy vấn **từ 300s xuống 30s**".
5. **Trang LIFF**: Dev ghi "hoãn gửi tin LINE **sau response**" → base gửi trước response. Về verify/getProfile: Dev chỉ ghi D-7 là "**đảo quyết định F-62/F-65**", **không nói** base có timeout/retry hay không.

## 2. Cách fix

| D-x | Luồng | Cách fix |
|---|---|---|
| D-1 | 友だち追加履歴 theo ngày | Đổi điều kiện ngày sang dạng **range**, lấy landing theo **lô** (batch) thay N+1; output giữ nguyên. Friend có nhiều click add-friend → lấy click **sớm nhất**; không có click → `landing_name` rỗng. Lọc **theo `bot_id`** (base không lọc — Dev ghi là thay đổi hành vi, QA cần kiểm landing dùng chung giữa nhiều bot). |
| D-2 | 友だち追加履歴 31 ngày | Port lại phần `initDataHistoryAddFriend` từ commit cũ `c69466f2d6` (gộp OR-count, thống kê 31 ngày trong 1 câu SQL thay vì 2 câu/ngày), **không lấy phần migration** của commit đó. |
| D-3 | Chat 1:1 — đổi 既読/未読 | Xử lý `message`/`unconfirm`/`conversation` theo **lô**; thêm điều kiện `bot_id` (fix lỗ hổng **IDOR** — trước đây có thể đổi trạng thái tin của bot khác); đếm badge (`count_user_unconfirm`) **1 lần** thay vì nhiều lần; request thiếu `type_action` → trả **422** (trước là 500). |
| D-4 | Chat 1:1 — talk-list | `Log::warning` khi 1 request talk-list chạy > **10s**, kèm `bot_id`, filter, thời gian từng câu SQL con. |
| D-5 | Chat 1:1 — talk-list | `MAX_EXECUTION_TIME` **30s/câu SQL** (hạ từ 300s), áp cho cả bảng V2 và bảng năm cũ (legacy), gom vào 1 hằng số dùng chung. Khi quá giờ (lỗi MySQL **3024**) → endpoint trả `{status:false, msg:"検索に時間がかかっています。期間やキーワードを絞って再度お試しください。"}` + ghi log warning; lỗi SQL khác xử lý như base. FE không cần sửa vì `talk_list/index.js` đã `alert(data.msg)` khi `status=false`. |
| D-6 | LIFF — gửi tin cho bạn cũ | Hoãn gửi tin LINE (sau response) bằng `app()->terminating`, **giữ đúng thứ tự** gửi như base; bước lỗi → ghi log + 1 tin Chatwork (gộp), các bước sau **vẫn chạy**. Callback 外部通知 (#41309) chạy **sau** các bước gửi tin. |
| D-7 | LIFF — verify/getProfile LINE | Timeout connect **5s**, timeout tổng **10s**/lần gọi; retry tối đa **3 lần** (chỉ lỗi mạng, 5xx, 429); **ngân sách tổng 80s** cho cả verify+getProfile (chặn trường hợp cả 2 bước cùng hết lượt retry → tối đa ~88s). Hết ngân sách/lượt retry → trả **502 `LINE_TIMEOUT`** kèm câu đã duyệt 「通信エラーが発生しました。ページを再読み込みしてください。」. FE: ajax timeout **90s**, có nút 「再読み込み」. Lỗi 4xx khác (token sai) **không retry**, đi tiếp như base. |
| D-8 | Tất cả D-1..D-7 | Viết Test Feature/Unit (mock LINE, không gọi dịch vụ ngoài) — 6 file test mới/sửa (xem mục 3). |
| D-9 | (vòng 2, không đổi code) | Chạy lại `ChangeStatusMessage47442Test` và `LiffAccess47442Test` trên HEAD làm bằng chứng cho verdict 4 bug automation #7673–#7676 (đều `not_a_bug`). |

**Giả định Dev tự nêu**: ngưỡng 30s (D-5) dùng theo đề xuất ban đầu vì người báo (NgaVT) chỉ xác nhận câu thông báo tiếng Nhật, không xác nhận lại số giây.

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
> Số trong cột "Thay đổi" = **tổng số dòng đổi** theo diffstat của Dev (thêm + bớt gộp), không tách được thêm/bớt. Toàn diff: 15 file, +2208 / −281.

| 1 | `app/BotLineUser.php` | 7 dòng đổi — hằng trần 30s cho `makeDataTalkList`/`getListMessages*` | Dùng chung cho talk-list trang đầu **và** trang sau (keyset paging, #45247) — mọi bộ lọc talk-list đều đi qua đây |
| 2 | `app/Repositories/LandingRepositoryInterface.php` + `app/Repositories/Eloquents/LandingRepository.php` | 10 + 62 dòng đổi — thêm hàm mới, constructor nhận thêm `DetailLandingClick` | Mọi nơi resolve `LandingRepositoryInterface` qua container (màn landing/QR) đều dùng repository này |
| 3 | `app/Http/Controllers/Basic/BasicController.php` | 187 dòng đổi | Màn 友だち追加履歴 theo ngày + 31 ngày (D-1, D-2) |
| 4 | `app/Http/Controllers/Basic/TalkListController.php` | 368 dòng đổi — **bỏ inject `ConversationRepository`** | Caller: test stub `RouteSpecRevertT3Test` + các màn chat 1:1 gọi controller này — Dev ghi "đã chạy test caller" |
| 5 | `app/Http/Controllers/LiffController.php` (`handleLiffAccess`) | 171 dòng đổi | Luồng bạn cũ / QR action / action_limit / general_message; callback 外部通知 (#41309) chạy sau các tin |
| 6 | `app/Services/Line/LiffAccessLineClient.php` (156 dòng) + `app/Services/Line/LiffAccessLineTimeoutException.php` (33 dòng) | Diffstat chỉ có đường dẫn, Dev không ghi rõ là file mới (khả năng cao là mới) | Gọi LINE verify/getProfile có timeout/retry (D-7) |
| 7 | `resources/views/liff_callback.blade.php` | 148 dòng đổi | Mọi trang LIFF callback (`liff_app_id`, `_old`, `_booking`) dùng chung hàm `callLiffAccess` |
| 8 | `public/js/mobile/chat.js` (`changStatus`, **không sửa trong ticket**) | Không đổi code, nhưng **hành vi đổi theo D-3**: gọi `/ajax/change-status-message` thiếu `type_action` → trước trả 500, giờ trả 422 (cả 2 bản đều không hoạt động được) | Ngoài phạm vi ticket — Dev ghi cần ticket riêng nếu màn mobile web còn dùng |

**Test đã viết** (D-8, số = dòng đổi theo diffstat): `AddFriendHistory47442Test.php` (372), `ChangeStatusMessage47442Test.php` (312), `LiffAccess47442Test.php` (406), `LiffActionTimeoutT20Test.php` (47 — Dev ghi "đã viết lại theo timeout mới"), `TalkListKeysetPagingTest.php` (6), `TalkListSlowRequest47442Test.php` (204).

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | `LandingRepository` (hàm mới + constructor đổi) | `app/Repositories/Eloquents/LandingRepository.php` | Direct | Mọi màn landing/QR resolve `LandingRepositoryInterface` qua container đều đi qua đây |
| F2 | `TalkListController` (bỏ inject `ConversationRepository`) | `app/Http/Controllers/Basic/TalkListController.php` | Direct | Ảnh hưởng mọi màn chat 1:1 gọi controller này |
| F3 | `BotLineUser::makeDataTalkList` / `getListMessages*` (trần 30s) | `app/BotLineUser.php` | Direct | Dùng chung cho talk-list **trang đầu** và **trang sau** (keyset paging #45247) — mọi bộ lọc talk-list |
| F4 | `LiffController::handleLiffAccess` | `app/Http/Controllers/LiffController.php` | Direct | Luồng bạn cũ/QR action/action_limit/general_message, callback 外部通知 (#41309) |
| F5 | Hàm chung `callLiffAccess` trong `liff_callback.blade.php` | `resources/views/liff_callback.blade.php` | Direct | Mọi trang LIFF callback (`liff_app_id`, `_old`, `_booking`) |
| F6 | `public/js/mobile/chat.js` → `changStatus` | — | Indirect (không sửa code, hành vi đổi do F2/D-3) | 500→422, vẫn không hoạt động được ở cả 2 bản — không phải regression thực sự nhưng mã lỗi đổi |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | `unconfirm_message` | UPDATE (theo lô) | Badge 1:1チャット |
| D2 | `conversation.confirm_count`, `conversation.status_last_message` | UPDATE (theo lô) | Badge + trạng thái hội thoại |
| D3 | `bots.count_user_unconfirm` | UPDATE (đếm 1 lần / request) | Badge 1:1チャット |
| D4 | `sync_elasticsearch` | Ghi (ít dòng hơn base, **trạng thái cuối giống nhau** — Dev tự xác nhận) | Đồng bộ ES cho 1:1チャット |
| D5 | `detail_landing_click` | READ (D-1/D-2); **có khả năng ghi trùng** khi user bấm 再読み込み nhiều lần sau 502 ở D-7 (Dev tự nêu, **chưa xác nhận có chống trùng**) | ⚠️ Đưa vào GAP/RISK — chưa có TC cho case "bấm lại 再読み込み nhiều lần" |
| D6 | Migration / schema | **Không có** (Dev tự kiểm diff, xác nhận) | — |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | 友だち追加履歴 (theo ngày, tab follow/chặn) | F1, D5 | Medium — đổi cách tính (batch) + thêm lọc `bot_id` (hành vi mới so với base) |
| T2 | 友だち追加履歴 31 ngày (ホーム 友だち数推移詳細) | F1 | Medium — số liệu phải khớp base, số query đổi |
| T3 | Chat 1:1 — đổi 既読/未読 (batch, badge, IDOR fix) | F2, F3, D1-D4 | **High** — IDOR fix (chặn đổi tin bot khác) + badge đếm lại + ES sync, dùng thật mỗi ngày |
| T4 | Chat 1:1 — talk-list (danh sách, filter, keyset paging #45247) | F3 | **High** — trần 30s áp cho MỌI filter talk-list, kể cả trang sau (không chỉ trang đầu theo tên ticket) |
| T5 | LIFF callback — gửi tin cho bạn cũ (QR/landing, message_add_old/action_old/action_limit/general_message, callback 外部通知 #41309) | F4, F5 | **High** — đổi thời điểm gửi (sau response) + thứ tự phải giữ nguyên, **chưa verify runtime với LINE thật** (Dev tự nêu) |
| T6 | LIFF — verify/getProfile LINE (timeout/retry/502) | F4, F5 | Medium — hành vi lỗi mới (502 `LINE_TIMEOUT` + nút 再読み込み); nhánh mạng/5xx/429 retry, 4xx khác không retry |
| T7 | App mobile web — chat 1:1 (`public/js/mobile/chat.js`) | F6 | Low — đã hỏng ở base (500), vẫn hỏng ở head (422); chỉ đổi mã lỗi, không phải màn đang hoạt động |
| T8 | 4 bug automation Test Studio (#7673–#7676) | D-9, không đổi code | N/A — kết luận `not_a_bug`; **việc cần làm = sửa testcase**, không phải test lại code |

---

## Điểm cần test (Dev tự liệt kê trong journal #163782 — dùng làm input bổ sung cho BƯỚC 2/3 review, KHÔNG thay thế 81 quan điểm checklist-lme)

- **D-1/D-2** (friend-history): danh sách/thứ tự/`landing_name` trùng bản cũ; friend nhiều click → lấy click sớm nhất; friend không click → `landing_name` rỗng; ngày sai định dạng → kết quả rỗng; bot nhiều friend (vài chục nghìn) trả về **trong <100s**; số liệu 31 ngày (followed/blocked/active_friend/total_friend) trùng bản cũ.
- **D-3** (đổi 既読/未読): confirm_count/status_last_message/count_user_unconfirm/sync ES trùng base cho status 1,2, simple/all; **id message của bot khác không bị đổi** (IDOR fix); >65.535 id không lỗi placeholder; `messages` không phải mảng → 422.
- **D-4/D-5** (talk-list): request >10s ghi đúng 1 dòng warning, request nhanh không log; câu talk-list vượt 30s (giả lập lỗi 3024) → alert đúng câu JP; lỗi SQL khác xử lý như base; truy vấn nhanh không đổi kết quả.
- **D-6** (LIFF gửi tin): response trả về **trước khi** push tin; thứ tự tin như cũ; bước lỗi → 配信エラー + Chatwork (gộp 1 tin), bước sau vẫn chạy, redirect vẫn chạy.
- **D-7** (LIFF timeout/retry): LINE treo >10s / 5xx / 429 → retry tối đa 3 lần rồi 502 `LINE_TIMEOUT` + câu JP + nút 再読み込み; 4xx khác **không retry**, như base; tổng thời gian < 90s.
- **4 bug automation** (#7673-#7676): verdict `not_a_bug` — **không cần test lại**, chỉ cần tester sửa lại testcase theo hướng dẫn trong journal (bỏ assert nút 「全N件選択」, bỏ assert chữ「init failure」, sửa fixture OLD, assert sau khi đã chuyển hẳn sang bot B).

---

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót)
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
- [ ] ⚠️ Riêng ticket này: xác nhận với Dev case **D5 (detail_landing_click ghi trùng khi bấm lại 再読み込み)** có cần TC hay không (Dev tự nêu nghi vấn, chưa xác nhận hành vi).
