# 01 — Bug Task từ khách hàng

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#47442 — Improve các request > 100s để phù hợp vs timeout của cloudeflare` |
| Module / Màn hình | Chat 1:1 (チャット管理 / talk-list) · 友だち追加履歴 (theo ngày + 31 ngày) · LIFF callback (QR/landing) — module `php-web` (feature "talk") |

## Mô tả bug (bản dịch tiếng Việt)

⚠️ Đây là ticket **Improve nội bộ** (không phải bug khách báo) — Description gốc trên Redmine chỉ ghi:

> Base trên branch release_staging_20261127

Toàn bộ nội dung "vấn đề cần cải tiến" + cách fix nằm trong **journal Dev handoff** (không nằm trong Description), nội dung như sau (dịch sát, giữ thuật ngữ JP):

Mục tiêu: tối ưu 4 nhóm request hay vượt 100s (bị Cloudflare cắt), **giữ nguyên input/output** với bản cũ:

1. **友だち追加履歴 (theo ngày, tab follow/chặn)**: dữ liệu và 流入経路 (nguồn vào) giữ như cũ, tải nhanh hơn với bot nhiều friend (bỏ truy vấn từng friend riêng lẻ).
2. **友だち追加履歴 31 ngày**: số liệu giữ như cũ, số truy vấn SQL cố định thay vì chạy 2 câu cho mỗi ngày (31 ngày × 2 = 62 câu → cố định).
3. **Chat 1:1 (チャット管理) — đổi 既読/未読 (đã đọc/chưa đọc) nhiều message**: xử lý theo lô (batch) thay vì từng message; badge chỉ đếm 1 lần; chỉ tác động message/hội thoại của **bot đang đăng nhập** (fix IDOR); request thiếu `type_action` trả `422` thay vì `500`.
4. **Chat 1:1 danh sách (talk-list, `get-talk-list-v2`)**: mỗi câu SQL tối đa **30s** (hạ từ 300s), áp cho cả bảng V2 và bảng năm cũ; quá giờ (lỗi MySQL 3024) → hiện alert 「検索に時間がかかっています。期間やキーワードを絞って再度お試しください。」; request > 10s ghi log warning (bot, filter, thời gian từng câu).
5. **Trang LIFF (QR/landing) — gửi tin LINE cho bạn cũ**: tin nhắn/action LINE cho bạn cũ (message_add_old, action_old, action_limit, general_message, callback 外部通知 #41309) chuyển sang gửi **sau khi trang đã response/chuyển hướng** (dùng `app()->terminating`), giữ đúng thứ tự cũ; bước gửi lỗi → ghi log + báo Chatwork (gộp 1 tin), các bước sau vẫn chạy.
6. **Trang LIFF — gọi LINE verify/getProfile**: thêm timeout connect **5s**, timeout tổng **10s**/lần gọi; retry tối đa **3 lần** (chỉ khi lỗi mạng, 5xx hoặc 429), **ngân sách tổng 80s** cho cả 2 bước (verify + getProfile) để tránh cộng dồn retry vượt quá. Hết lượt retry → trả `502 LINE_TIMEOUT`, trang LIFF hiện 「通信エラーが発生しました。ページを再読み込みしてください。」 + nút 「再読み込み」; phía FE ajax chờ tới 90s. Lỗi 4xx khác (token sai) vẫn đi tiếp như base, không retry.

**Rủi ro Dev tự nêu:**
- D-7 (LIFF timeout/retry): nếu cả 2 bước LINE (verify + getProfile) cùng chậm hết lượt retry → có thể mất tới ~88s combined; Dev đã thêm ngân sách tổng 80s để chặn việc này.
- D-5 (talk-list 30s): bot lọc theo điều kiện thưa sẽ nhận **thông báo** thay vì kết quả. Dev: "Trước đây request này cũng bị Cloudflare cắt ở 100s, nên không mất gì so với hiện tại."

**Vòng 2 (không đổi code)** — Dev điều tra 4 bug do Automation Test Studio báo và kết luận **not_a_bug** cho cả 4 (xem journal #163775 / #163782), kèm yêu cầu sửa testcase:
- **Bug #7673** (NEW-23/TA-004 — nút 「全N件選択」/chọn toàn bộ trang): base đã luôn trả `total_msg=0` từ commit `712eed881c` (03/2024) → nút chọn mọi trang **chưa bao giờ hiện**, kể cả trước ticket này. Ticket không đổi phần này. Server vẫn xử lý `type_action=all` đúng qua gọi API trực tiếp.
- **Bug #7674** (NEW-37 — LIFF init failure): view không còn thẻ `#result` từ commit `b73ddc9f34` (07/2025, đã có trên base) → lỗi `appendChild` đã có từ trước, không do ticket. Phần ticket thêm vào (không gửi `/liff-access`, không hiện 再読み込み khi tất cả app_id init lỗi) vẫn đúng như testcase NEW-37 yêu cầu.
- **Bug #7675** (NEW-35 — bước gửi tin cho bạn cũ `message_add_old`): do **lỗi ở fixture** test automation (fixture đã có sẵn `bot_line_user` nên nhánh OLD không được kích hoạt), không phải lỗi code.
- **Bug #7676** (TA-023 — bot A / bot B): snapshot DB đúng như mong đợi; script automation đọc kết quả khi UI màn hình còn đang ở bot A (chưa chuyển sang bot B) → lỗi script, không phải lỗi code.

## Steps to reproduce

<!-- Không áp dụng — đây là ticket Improve (tối ưu hiệu năng), không phải bug tái hiện được từ hành vi lỗi cụ thể. Phần "test" tương ứng là so sánh HÀNH VI/SỐ LIỆU bản cũ (base) vs bản mới (head) sau khi tối ưu — xem "Điểm cần test" trong journal, đã đưa vào 03-dev-impact.md mục 4. -->

## Expected result

-

## Actual result

-

## Ảnh / video / log đính kèm

- [ ] Có screenshot
- [ ] Có video
- [x] Có log / request-response (file đính kèm bản thiết kế)

- `slow-request-100s-fix-plan.html` — https://redmine.melonglobal.net/attachments/download/45862/slow-request-100s-fix-plan.html (bản thiết kế/fix-plan D-1..D-9, chưa đọc nội dung HTML — mở trực tiếp nếu cần đối chiếu thêm chi tiết từng D-x).

## Ghi chú thêm của Leader

- **Tracker = "Improve nội bộ"**, status hiện tại `Fix done - Đợi test`. Không có Section "Tái hiện bug" / "Đánh giá ảnh hưởng" theo format chuẩn trong Description — toàn bộ thông tin phải trích từ journal Dev handoff (đã gộp vào mục Mô tả bug trên + file `03-dev-impact.md`).
- Có **2 lượt bàn giao** từ Dev: lượt 1 (journal #163685, 08/12 14:28) — code D-1..D-8; D-9 (journal #163775) chỉ chạy lại test, không đổi code; lượt 2 (journal #163782, 08/12 16:23) — **không có commit mới**, chỉ bổ sung kết luận `not_a_bug` cho 4 bug automation (#7673–#7676) + yêu cầu sửa testcase tương ứng. File `03-dev-impact.md` dùng nội dung lượt 2 (đầy đủ nhất, cùng branch/commit).
- Branch: `ai_studio_implement_47442` — base `release_staging_20261127@df8b30532acf`, commit `99417fbf11159f81a4c28c4d2e611f04d84950f3`.
- **Lưu ý deploy** (Dev tự nêu, Leader/tester cần biết khi set up env test):
  - Cần xác nhận **migration `2026_09_15_103000_add_index_for_delete_friend_landing_cleanup`** (index `detail_landing_click_bot_line_landing_index`) đã chạy trước/cùng bản này — **thiếu index này thì D-1/D-2 (friend-history by-date) vẫn chạy nhưng KHÔNG đạt tốc độ kỳ vọng** (mỗi lô vẫn quét bảng log). Leader/QA cần kiểm DB test có index này chưa trước khi đánh giá kết quả performance.
  - Có đổi file blade `liff_callback.blade.php` → deploy cần `php artisan view:clear` nếu quy trình không tự làm; QA cần **hard reload (Ctrl+F5)** để lấy bản JS/view mới (không tăng version trong `config/sns-line.php`) — liên quan `DEPLOY-ASSET-001`/`DEPLOY-LIVE-001`.
- **Việc Dev cố ý để ngoài phạm vi ticket** (ghi rõ trong handoff, không đề xuất TC cho các mục này trừ khi Leader yêu cầu mở rộng):
  - `add-friend-by-date` vẫn trả JSON rất lớn (bot lớn tới ~217k dòng/ngày) trong 1 response — chưa phân trang, để ticket riêng.
  - `change-status-message` với `type_action=all` trên bot lớn: chưa chuyển sang job async (dự kiến "làm sau").
  - App mobile (`public/js/mobile/chat.js`, hàm `changStatus`) gọi `/ajax/change-status-message` **thiếu `type_action`** → trước đây lỗi `500`, giờ lỗi `422` (bản chất vẫn KHÔNG hoạt động được ở cả 2 bản) — không phải regression theo nghĩa "mới hỏng", nhưng mã lỗi đổi, cần note lại nếu còn test màn mobile web này.
  - Nếu `getProfile` trả `502` rồi người dùng bấm `再読み込み` (tải lại) nhiều lần → **có khả năng sinh thêm dòng `detail_landing_click` trùng** (Dev tự nêu nghi vấn, **chưa xác nhận có chống trùng hay không** — đáng đưa vào GAP/RISK ở report).
  - Nếu muốn khôi phục nút 「全N件選択」 (chọn toàn bộ các trang) ở チャット管理, hoặc muốn trang LIFF hiện thông báo khi cả 3 LIFF app_id init lỗi → đều là ticket riêng, **không thuộc phạm vi review lần này** (đã kết luận `not_a_bug`/hành vi base).
- **Khi review**: vì đây là tối ưu performance + giữ nguyên hành vi, trọng tâm test = (a) **so sánh số liệu/danh sách bản cũ vs mới phải khớp 100%** cho các luồng friend-history/talk-list/LIFF, (b) **hành vi MỚI khi có lỗi/timeout** (talk-list quá 30s, LINE timeout/retry 502, batch đổi trạng thái 422) phải đúng theo Dev tả, (c) **không có migration dữ liệu** (Dev đã tự kiểm diff, xác nhận "không có").

## Dữ liệu định danh ca lỗi

<!-- Không áp dụng — ticket Improve, không có ca lỗi cụ thể (bot_id/friend_id) để tái hiện; input test là bộ TC Studio đã có (xem 04-tc-list.md) + điểm test Dev tự liệt kê ở 03-dev-impact.md. -->

## Journal / note từ Redmine (nguyên văn)

**Journal #163685 — Dev Studio — 2026-12-08 (Dev handoff, lượt 1, 14:28):**

```
Dev handoff — 08/12 14:28 · nhánh ai_studio_implement_47442

Tóm tắt:
Bản giao tối ưu 4 request hay vượt 100s (Cloudflare) ở module web, giữ nguyên input/output: lịch sử add friend theo ngày và 31 ngày, đổi 既読/未読 nhiều message ở chat 1:1, talk-list trang đầu (trần 30s/câu + thông báo), truy cập LIFF (gửi LINE sau response + timeout/retry LINE). Khi test chú ý nhất: số liệu/danh sách phải trùng bản cũ, thứ tự tin LINE gửi cho bạn cũ ở LIFF không đổi, và hành vi mới khi LINE lỗi (trang LIFF hiện thông báo + nút 再読み込み).

Branch: ai_studio_implement_47442
- sns-line: ai_studio_implement_47442 (nhánh gốc release_staging_20261127 @df8b30532acf, commit 99417fbf11159f81a4c28c4d2e611f04d84950f3)
```

**Journal #163775 — Dev Studio — 2026-12-08 (điều tra 4 bug automation):**

```
Dev Studio · Nội dung thực hiện

**Kết quả:** tôi đã điều tra 4 bug automation (#7673 đến #7676). Không bug nào do code của ticket gây ra, nên không cần sửa code. Cả 4 được kết luận **not_a_bug**, căn cứ ghi trong bản nháp hiện tại (tab Thiết kế).

- **#7673 (chọn toàn bộ, 全0件選択):** base luôn trả total_msg = 0 kể từ commit 712eed881c (03/2024), nên nút chọn mọi trang chưa bao giờ hiện, kể cả trước ticket. Ticket chỉ đổi phần server xử lý `type_action=all`, và đã có test gọi thẳng API.
- **#7674 (LIFF init failure):** trên base, view cũng không có thẻ `#result` (bị xoá ở b73ddc9f34, 07/2025), nên lỗi appendChild đã có từ trước. Phần ticket thêm vào đúng như testcase NEW-37 đòi: không gửi truy cập, không hiện 再読み込み.
- **#7675 (bước gửi tin cho bạn cũ):** fixture đã có sẵn bot_line_user. Nhánh có bước message_add_old chỉ chạy khi chưa có bản ghi này (base cũng vậy), nên lỗi giả lập không bao giờ được kích hoạt. Lỗi nằm ở fixture.
- **#7676 (bot A / bot B):** snapshot DB của lượt chạy đúng như mong đợi: bot B vẫn còn tin chưa xác nhận. Script kiểm tra khi màn hình còn ở bot A.

**Rủi ro:** không có rủi ro hồi quy vì không đổi code.
```

**Journal #163782 — Dev Studio — 2026-12-08 (Dev handoff, lượt 2, 16:23 — đầy đủ nhất, dùng làm nguồn chính cho 03-dev-impact.md):**

```
Dev handoff — 08/12 16:23 · nhánh ai_studio_implement_47442

Tóm tắt:
Bản giao tối ưu 4 request hay vượt 100s (Cloudflare) ở module web, giữ nguyên input/output: lịch sử add friend theo ngày và 31 ngày; đổi 既読/未読 nhiều message ở chat 1:1; talk-list trang đầu (trần 30s/câu kèm thông báo); truy cập LIFF (gửi LINE sau response, LINE có timeout/retry). Vòng này không đổi code, chỉ trả lời 4 bug automation (đều not_a_bug, testcase cần sửa).

Không có commit mới so với lần bàn giao trước (08/12 14:28): nhánh giữ nguyên commit đã bàn giao.

Branch: ai_studio_implement_47442
- sns-line: ai_studio_implement_47442 (nhánh gốc release_staging_20261127 @df8b30532acf, commit 99417fbf11159f81a4c28c4d2e611f04d84950f3)
```

> Nội dung đầy đủ (Nội dung thay đổi / File đã sửa / Đánh giá ảnh hưởng / Migration / Lưu ý deploy / Việc cần người làm thêm / Điểm cần test / verdict 4 bug) của journal #163782 đã được parse vào `03-dev-impact.md`, không chép lại nguyên văn ở đây để tránh trùng lặp — xem file đó.
