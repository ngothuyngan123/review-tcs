# 01 — Bug Task từ khách hàng

> File này **chỉ giữ thông tin cần để viết/review TC**. Metadata Redmine (ngày báo cáo, người báo, priority, URL, môi trường phát hiện) tra thẳng trên Redmine khi cần, KHÔNG chép lại vào đây.

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#47519 — [JOB][Import CSV] Giảm tải COUNT conversation + UPDATE bots khi import CSV` |
| Module / Màn hình | CSV Management — Job import CSV (`HandleImportCsvTask`, java-job) / màn Quản lý CSV (`SCR-CSV-01`, tab 「インポート」 và 「インポート履歴」) — theo `feature=csv-management` từ Studio task #699 |

## Mô tả bug (bản dịch tiếng Việt)

<!-- Ticket là cải tiến hiệu năng job nội bộ (KHÔNG phải bug khách báo) — description đã ở tiếng Việt, giữ nguyên thuật ngữ JP. Không có section "Tái hiện bug" riêng. -->

■ Hiện trạng
HandleImportCsvTask: mỗi dòng CSV (có conversation) đều chạy
  - COUNT conversation của cả bot (is_blocked <> 1 AND confirm_count = 1 AND is_hide <> 1)
  - UPDATE bots SET count_user_unconfirm, last_time_count_user_confirm
→ File N dòng = N lần COUNT + N lần UPDATE cùng 1 dòng bots: chậm và tranh lock dòng bots với web/job khác.

■ Nội dung sửa
1. Đưa COUNT + UPDATE bots ra khỏi vòng lặp
   - Chỉ chạy 1 lần sau khi import xong file (trong finally → file lỗi giữa chừng vẫn cập nhật).
   - File không có cột ステータスメッセージ (status_message) thì bỏ qua, vì không đổi confirm_count.
   - Lỗi khi đếm được bắt riêng (log + Chatwork), không ảnh hưởng kết quả import.
   - Khác biệt: trong lúc đang import, count_user_unconfirm chưa cập nhật; xong file mới cập nhật. Kết quả cuối giống như cũ.

2. Đổi điều kiện COUNT từ "<> 1" sang "= 0"
   - is_blocked = 0 AND confirm_count = 1 AND is_hide = 0 → toàn điều kiện "=", MySQL dùng được hết index (dự kiến nhanh hơn ~5 lần).
   - Thêm method mới ConversationRepository.countAllByBotIdAndIsBlockedAndConfirmCountAndIsHide; chỉ callsite import CSV dùng.
     Method cũ giữ nguyên (HandleCheckNumberOfMessagesSentCurrent vẫn dùng).

■ Test (Dev tự đề xuất trong description gốc)
- Import CSV có cột ステータスメッセージ (giá trị 0 và 1) → sau khi xong, bots.count_user_unconfirm khớp số đếm thực tế.
- Import CSV không có cột ステータスメッセージ → bots.count_user_unconfirm không bị UPDATE.
- File lớn (vài nghìn dòng): so thời gian import trước/sau.

## Steps to reproduce

<!-- Không áp dụng — đây là ticket cải tiến hiệu năng (Improve nội bộ), không phải bug tái hiện từ hành vi lỗi cụ thể. -->

## Expected result

-

## Actual result

-

## Ảnh / video / log đính kèm

- [ ] Có screenshot
- [ ] Có video
- [ ] Có log / request-response

<!-- issue.attachments = 0, không có đính kèm. -->

## Ghi chú thêm của Leader

⚠️ Ticket không có section "Tái hiện bug" vì đây là cải tiến hiệu năng job nội bộ (tracker "Improve nội bộ"), không phải bug end-user báo. Root cause + cách fix đã có đầy đủ ở Journal Dev (xem dưới) và file `03-dev-impact.md`. TCs nên tập trung verify: (a) kết quả cuối cùng của `count_user_unconfirm` / `last_time_count_user_confirm` giống behavior cũ dù thời điểm cập nhật đổi, (b) file không có cột `ステータスメッセージ` thì không đổi 2 field này, (c) lỗi ở bước đếm không làm fail import (`upload_status` vẫn `DONE`), (d) hồi quy các field cập nhật theo từng dòng (confirm_count, unconfirm_message, tag, friend info, memo) không đổi.

Dev tự nêu "Việc cần người làm thêm (ngoài phạm vi task)": lệch cách đếm 未読 giữa web (`totalUserConfirmMessage` #41963, đếm `confirm_count > 0`) và job (đếm `confirm_count = 1`) — chưa thống nhất, cần ticket riêng; không đưa vào scope coverage của task #47519 này nhưng nên flag ở report (§5/§8) vì có thể gây badge lệch khi web & job cùng update.

Branch: `ai_studio_implement_47519` (gốc `release-t11-2026@ec0b77e717d8`, commit `5ff4365e0a6f40b9dd2e4fa93709942427678a19`), repo `linect-service` (java-job).

**MCP LME TEST STUDIO**: task #699 (feature `csv-management`, type `fix-bug`, status `done-ai`) đã có 18 TC do AI viết + chạy ở env `local` (1 lượt, `dev-studio@api`); `aiResult = fail` (17 pass / 1 fail). TC fail: `NEW-18` — "Hai file cùng bot không để số đếm cũ ghi đè kết quả cuối" (liên quan đúng rủi ro race-condition Dev tự nêu ở Journal #164183: "COUNT và UPDATE riêng biệt không có khóa chung theo bot"). Chi tiết xem `04-tc-list.md`.

## Journal / note từ Redmine (nguyên văn)

**Journal #164178 — Dev Studio — 2026-12-09:**

```
Dev Studio · Nội dung thực hiện

**Bản nháp hiện tại** (tab Thiết kế) đã viết xong và đủ để thực thi. Không còn câu hỏi nào cho người.

**Nguyên nhân chậm:** trong `HandleImportCsvTask`, dòng 268-269 chạy lệnh COUNT conversation và lệnh UPDATE `bots` cho từng dòng CSV. Import nay chạy 10 thread song song nên càng tranh lock dòng `bots`.

**Cách làm:**
- D-1: thêm method repository mới `countAllByBotIdAndIsBlockedAndConfirmCountAndIsHide`, gọi với (botId, 0, 1, 0). Method cũ giữ nguyên.
- D-2: bỏ COUNT/UPDATE khỏi vòng lặp. Đếm lại một lần trong `finally` của `readFileCSVV2`, chỉ khi header có cột 「ステータスメッセージ」. Lỗi khi đếm được bắt riêng (ghi log và báo Chatwork), file import vẫn DONE.

**Đo trên DB bản sao** (dữ liệu csv mới nhất 28/05/2026):
- Bot có 217k conversation: một lần COUNT khoảng 125 ms. File lớn nhất có 878 dòng, nên trước đây tốn khoảng 110 s chỉ cho COUNT. Sau khi sửa còn 1 lần COUNT.
- Đổi sang điều kiện `= 0` **không nhanh hơn** trên bản sao: 188 ms so với 124 ms. Lý do: không có index nào chứa `confirm_count`, optimizer chọn ghép index (intersect) và vẫn đọc hết 217k dòng.
- Vẫn làm theo ticket vì giờ mỗi file chỉ đếm 1 lần (lệch khoảng 60 ms) và production có thể có index khác.

**Rủi ro:** trong lúc import, badge 未読 chưa cập nhật; file không có cột trạng thái không còn đếm lại badge. Cả hai ticket đã chấp nhận.

**Giả định:** "có cột" nghĩa là header chứa 「ステータスメッセージ」, không xét giá trị từng dòng.

Tự trả lời: giữ điều kiện `confirm_count = 1` hay theo web `> 0`? → giữ `= 1` (nguồn: ticket

Hướng sửa:
- D-1 Thêm ConversationRepository.countAllByBotIdAndIsBlockedAndConfirmCountAndIsHide; totalUserConfirmMessage của import CSV dùng (botId, 0, 1, 0)
- D-2 Bỏ COUNT + UPDATE bots khỏi readDataCSVV1; đếm lại 1 lần trong finally của readFileCSVV2 khi header có ステータスメッセージ, try/catch riêng log + Chatwork
```

**Journal #164183 — Dev Studio — 2026-12-09:**

```
Dev handoff — 09/12 17:08 · nhánh ai_studio_implement_47519

Tóm tắt:
Job import CSV không còn đếm conversation và UPDATE bảng bots theo từng dòng CSV. Chỉ file có cột 「ステータスメッセージ」 mới được đếm lại 未読 (count_user_unconfirm) 1 lần khi import xong file. Khi test, chú ý nhất: badge 未読 đúng sau khi import xong; file không có cột status không làm đổi badge; import vẫn DONE kể cả khi bước đếm lỗi.

Nội dung thay đổi:
- Job import CSV: số 未読 của bot (bots.count_user_unconfirm, last_time_count_user_confirm) được tính 1 lần khi import xong file, không còn tính theo từng dòng
- Job import CSV: file không có cột 「ステータスメッセージ」 không cập nhật lại số 未読 của bot nữa
- Job import CSV: khi bước đếm lỗi thì ghi log #updateCountUserUnConfirm error và báo Chatwork; trạng thái import vẫn DONE

File đã sửa (java-job):
  .../linedb/repository/ConversationRepository.java  |  1 +
  .../sns/line/threads/csv/HandleImportCsvTask.java  | 23 ++++++++++++++++++----
  2 files changed, 20 insertions(+), 4 deletions(-)

Đánh giá ảnh hưởng — Rủi ro thấp: Thay đổi gói trong job import CSV: chỉ bỏ truy vấn thừa theo từng dòng và đổi điều kiện tương đương (dữ liệu is_blocked/is_hide chỉ có 0/1). Không đổi schema hay API.
- Badge 未読 trên web đọc từ bots.count_user_unconfirm: trong lúc import, giá trị chưa đổi cho tới khi xong file
- Import song song nhiều file cùng bot (10 thread): mỗi file đếm lại khi kết thúc
- HandleCheckNumberOfMessagesSentCurrent vẫn dùng method COUNT cũ, không đổi

Migration / thay đổi dữ liệu: không có (đã kiểm diff).

Việc cần người làm thêm (ngoài phạm vi task):
- Lệch có sẵn: web totalUserConfirmMessage (#41963) đếm confirm_count > 0, còn job (import CSV, HandleCheckNumberOfMessagesSentCurrent) đếm = 1, nên badge 未読 có thể khác nhau tùy bên cập nhật sau cùng. Cần ticket riêng nếu muốn thống nhất.
- Nếu cần COUNT thật sự nhanh: chạy EXPLAIN trên production cho điều kiện = 0. Trên DB bản sao không có index nào chứa confirm_count, và = 0 chậm hơn <> 1 (188 ms so với 124 ms). Có thể cân nhắc index (bot_id, confirm_count, is_blocked, is_hide) bằng ticket riêng.
- Môi trường build thiếu thư viện retrofit2 converter-jackson nên gradle compileJava lỗi ngay trên base; cần kiểm tra lại build.gradle hoặc libs.

Điểm cần test:
- Import CSV có cột ステータスメッセージ (giá trị 0 và 1): sau khi xong file, bots.count_user_unconfirm bằng số conversation is_blocked=0, confirm_count=1, is_hide=0 của bot và last_time_count_user_confirm được cập nhật.
- Import CSV không có cột ステータスメッセージ: bots.count_user_unconfirm và last_time_count_user_confirm không đổi.
- Log job: mỗi file chỉ có 1 dòng #updateCountUserUnConfirm, không còn đếm theo từng dòng.
- File có dòng lỗi (line_id rỗng, LineUser không tồn tại): vẫn đếm lại cuối file và upload_status = DONE.
- Giả lập lỗi khi đếm: import vẫn DONE, có log error và tin Chatwork (mock, không gửi room thật).
- Hồi quy: confirm_count/status_last_message, unconfirm_message, tag, friend info, memo theo từng dòng giữ như cũ.
- File vài trăm đến vài nghìn dòng trên bot nhiều conversation: so thời gian START đến DONE trước và sau.
- Nhiều file cùng bot import song song: giá trị cuối đúng sau khi file cuối xong

Branch: ai_studio_implement_47519
- linect-service: ai_studio_implement_47519 (nhánh gốc release-t11-2026 @ec0b77e717d8, commit 5ff4365e0a6f40b9dd2e4fa93709942427678a19)
```
