# 03 — Đánh giá ảnh hưởng từ Dev

> **Đây là input QUAN TRỌNG NHẤT** để xác định coverage TCs.

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | Thanh Duy Nguyen (`issue.assigned_to`) |
| Commit / Pull Request | `<chưa có>` — Redmine chỉ ghi commit hash `5ff4365e0a6f40b9dd2e4fa93709942427678a19` trên branch `ai_studio_implement_47519`, không có link PR |
| Branch | `ai_studio_implement_47519` (gốc `release-t11-2026@ec0b77e717d8`) |
| Ngày submit đánh giá | 2026-12-09 (Journal #164183, `Dev Studio`, 17:08) |
| Auto-filled | 2026-12-09 by `/new-task` |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — ⚠️ Redmine #47519 **KHÔNG có section "Đánh giá ảnh hưởng" theo format chuẩn 4 mục** (1/2/3/4.1/4.2/4.3). Nội dung dưới đây được Claude **tổng hợp lại** từ description (mục "Nội dung sửa") + 2 journal của `Dev Studio` (#164178, #164183) trên Studio task #699. Tester **bắt buộc** đọc lại nguyên văn 2 journal ở `01-bug-task.md` trước khi tick.

---

## 1. Nguyên nhân

Trong `HandleImportCsvTask` (dòng ~268-269 bản cũ), mỗi dòng CSV (có conversation) chạy:
- 1 lệnh `COUNT conversation` của cả bot (`is_blocked <> 1 AND confirm_count = 1 AND is_hide <> 1`)
- 1 lệnh `UPDATE bots SET count_user_unconfirm, last_time_count_user_confirm`

→ File N dòng = N lần COUNT + N lần UPDATE cùng 1 dòng `bots`: chậm (đo trên DB bản sao, bot 217k conversation: 1 lần COUNT ≈125ms, file 878 dòng ≈110s chỉ cho COUNT) và **tranh lock dòng `bots`** với web / job khác — nay import chạy 10 thread song song nên tranh lock càng nặng.

## 2. Cách fix

- **D-1**: Thêm method mới `ConversationRepository.countAllByBotIdAndIsBlockedAndConfirmCountAndIsHide(botId, 0, 1, 0)` — đổi điều kiện từ `<> 1` / `<> 1` sang `is_blocked = 0 AND confirm_count = 1 AND is_hide = 0` (toàn "="), dự kiến MySQL dùng được index tốt hơn. Method cũ **giữ nguyên**, không xoá.
  - ⚠️ Dev tự đo lại trên DB bản sao: điều kiện `= 0` **KHÔNG nhanh hơn** `<> 1` (188ms so với 124ms) vì không có index chứa `confirm_count`, optimizer phải ghép index. Dev vẫn giữ fix "vì production có thể có index khác" — **chưa có bằng chứng production**, chỉ là giả thuyết.
- **D-2**: Bỏ COUNT + UPDATE khỏi vòng lặp từng dòng (`readDataCSVV1`). Đếm + update lại **đúng 1 lần** trong `finally` của `readFileCSVV2`, **chỉ khi header file có cột 「ステータスメッセージ」** (status_message) — file không có cột này thì bỏ qua cả COUNT và UPDATE (vì không đổi `confirm_count`).
  - Lỗi khi đếm/update được bắt riêng (catch riêng, log + báo Chatwork), **không** làm fail kết quả import — `upload_status` vẫn `DONE`.
  - Khác biệt hành vi: trong lúc đang import, `count_user_unconfirm` **chưa** cập nhật (giữ giá trị cũ) — chỉ cập nhật khi xong file. Giá trị cuối cùng kỳ vọng giống như cũ.

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | `HandleCheckNumberOfMessagesSentCurrent` (java-job) | Không đổi — vẫn dùng method COUNT cũ (điều kiện `<> 1`) | Dev xác nhận chỉ callsite import CSV chuyển sang method mới; method cũ giữ nguyên cho job này |
| 2 | Web `totalUserConfirmMessage` (#41963) | Không đổi, KHÔNG thuộc phạm vi task #47519 | Dev tự nêu ở mục "Việc cần người làm thêm": web đếm `confirm_count > 0`, job (cả cũ và mới) đếm `confirm_count = 1` — **lệch sẵn từ trước**, không phải do fix này gây ra, nhưng cần biết khi verify badge 未読 |

⚠️ **Input thiếu**: Dev không liệt kê mục 3 theo bảng chuẩn — bảng trên do Claude tổng hợp từ journal, Leader/tester cần xác nhận lại không sót caller nào khác của `ConversationRepository` (method cũ) hoặc của `bots.count_user_unconfirm`.

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | `ConversationRepository.countAllByBotIdAndIsBlockedAndConfirmCountAndIsHide` (method **mới**) | `.../linedb/repository/ConversationRepository.java` | Direct | Chỉ callsite import CSV dùng |
| F2 | `HandleImportCsvTask.readDataCSVV1` (vòng lặp từng dòng) | `.../sns/line/threads/csv/HandleImportCsvTask.java` | Direct | Bỏ COUNT + UPDATE khỏi vòng lặp |
| F3 | `HandleImportCsvTask.readFileCSVV2` (block `finally`) | cùng file trên | Direct | Thêm đếm + update lại 1 lần cuối file, có điều kiện header + try/catch riêng |
| F4 | `HandleCheckNumberOfMessagesSentCurrent` | `.../sns/line/task/HandleCheckNumberOfMessagesSentCurrent.java` | Indirect (đã check, KHÔNG đổi) | Dev confirm vẫn dùng method COUNT cũ — TC regression nên verify job này không bị ảnh hưởng |
| F5 | Notify Chatwork khi lỗi đếm | Không rõ file cụ thể (Dev chỉ nói "log + báo Chatwork") | Direct (mới) | ⚠️ Input thiếu: Dev không nêu tên function/class gửi Chatwork — tester cần hỏi lại nếu cần verify log/tin nhắn thật |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | `bots.count_user_unconfirm` | UPDATE | Giá trị cuối cùng kỳ vọng **giống hệt cũ**; chỉ **thời điểm** cập nhật đổi (cuối file thay vì từng dòng) và **điều kiện đếm** đổi (`<>1`→`=0`, tương đương khi data chỉ có 0/1) |
| D2 | `bots.last_time_count_user_confirm` | UPDATE | Cùng thời điểm với D1 |
| D3 | *(không migration / không đổi schema)* | — | Dev xác nhận "Migration / thay đổi dữ liệu: không có (đã kiểm diff)" |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | Badge 未読 (unread) trên web — đọc từ `bots.count_user_unconfirm` | F2, F3, D1, D2 | Medium — Dev tự nêu "Rủi ro thấp" tổng thể nhưng cũng nói rõ: trong lúc import badge **chưa** cập nhật tới khi xong file; file không có cột status thì **không còn** đếm lại badge (hành vi mới so với trước — trước đây badge luôn được đếm lại mỗi dòng dù có cột status hay không, nay file thiếu cột thì giữ nguyên số cũ) |
| T2 | Job import CSV (hiệu năng, log/notify lỗi) | F2, F3, F5 | Low/Medium — thay query + thêm catch riêng; AI run trên Studio (task #699) đã phát hiện 1 fail liên quan **race-condition nhiều file cùng bot** (xem `04-tc-list.md` TC `NEW-18`) — **mâu thuẫn** với tự đánh giá "Rủi ro thấp" của Dev, cần Leader/tester xác nhận lại |
| T3 | `HandleCheckNumberOfMessagesSentCurrent` (job đếm tin đã gửi hiện tại) | F4 | Low — method cũ không đổi, nhưng nên có ít nhất 1 TC regression xác nhận |
| T4 | *(ngoài phạm vi task, chỉ để tham khảo khi verify badge)* Web `totalUserConfirmMessage` (#41963) dùng công thức khác job (`> 0` vs `= 1`) | Dev tự nêu ở "Việc cần người làm thêm" | N/A — không sửa trong task này, nhưng tester cần biết để không nhầm lệch số badge là bug mới |

⚠️ **Lệch tự đánh giá cần Leader chú ý**: Journal #164183 Dev tự chấm "Đánh giá ảnh hưởng — Rủi ro thấp", nhưng Studio AI run (task #699, 18 TC, env `local`) đã có **1 TC fail** đúng vào đúng rủi ro Dev tự nêu ("COUNT và UPDATE riêng biệt không có khóa chung theo bot; nhiều worker hoặc writer web/job có thể ghi đè số đã cũ, cần xác minh runtime" — trích `dev_impact` Studio). Đây là input quan trọng cho §1/§2 report khi chạy `/review-tc`.

---

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót — bảng mục 3 do Claude tổng hợp, không phải Dev tự liệt kê theo format chuẩn)
- [ ] Mục 4.1 không thiếu function (so với mục 3) — đặc biệt F5 (Chatwork notify) chưa rõ tên function
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng — đặc biệt T2 (race-condition nhiều file cùng bot, đã có TC fail trên Studio)
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
