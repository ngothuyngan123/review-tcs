# 05 — Review Report

> Draft cho Leader verify. Report chỉ ghi phần THIẾU + việc phải làm.

## 0. Nguồn TC

| Trường | Giá trị |
|---|---|
| Nguồn đã dùng | (1) Studio task #699 |
| Tổng số TC review | 18 |

---

## 1. Coverage — đánh giá ảnh hưởng Dev + diff code

| Chiều | Kết quả |
|---|---|
| **(a) dev-impact** — Dev tự kê ở `03-dev-impact.md` mục 4 | 11/11 mục có TC (BUG · F1–F5 · D1 · D2 · T1–T3; không tính D3 vì không có migration, T4 vì ngoài phạm vi) — 2 mục RISK → **CHƯA ĐỦ** |
| **(b) diff code** — Studio `dev_impact` (`spec_delta.diffAvailable = false` → điểm sửa lấy thêm từ diffstat 2 file trong handoff Dev: `ConversationRepository.java`, `HandleImportCsvTask.java`) | 9/11 điểm có TC — 2 GAP · 2 RISK → **CHƯA ĐỦ** |

**Kết luận**: 16/22 vùng ảnh hưởng đủ TC · 2 GAP · 4 RISK.

| # | Vùng thiếu | Chiều | TC hiện có | Thiếu gì | Severity |
|---|---|---|---|---|---|
| G1 | F2 — vòng lặp từng dòng `readDataCSVV1`: nhánh chạy action 「稼働させる」 (BR-16) | dev-impact | NEW-6 | RISK — cả 18 TC đều để 2 cờ action = 0 | [MAJOR] |
| G2 | T2 — hiệu năng job import (mục tiêu chính của task) | dev-impact | NEW-9 | RISK — chỉ đo trên dữ liệu local | [MAJOR] |
| G3 | `readFileCSVV2` — lỗi xảy ra **trước** khi đọc được dòng nhãn (cờ "có cột trạng thái" = false) | diff code | không có | GAP — NEW-11 chỉ gây lỗi **sau** khi đã nhận diện header | [MAJOR] |
| G4 | Điều kiện đếm đổi từ `<> 1` sang `= 0` (`is_blocked`, `is_hide`) | diff code | NEW-3, NEW-16 | RISK (câu 5) — Dev nói "tương đương khi data chỉ có 0/1", chưa TC nào kiểm giá trị thật của `is_blocked` / `is_hide` trên prd (`confirm_count` đã chốt chỉ có 0/1 — §4 C1) | [MAJOR] |
| G5 | Rủi ro hồi quy Studio: web / LINE đổi trạng thái đọc trong lúc file đang 実行中 | diff code | không có | GAP — NEW-8, NEW-18 chỉ có 2 worker import, không có writer web / webhook | [BLOCKER] |
| G6 | `catch` riêng của bước đếm cuối file | diff code | NEW-12, NEW-13 | RISK (câu 2) — 2 trigger đều là lỗi giả lập; thiếu trigger thật "lock wait timeout" trên dòng `bots` | [MAJOR] |

> NEW-18 (2 file cùng bot) có TC nhưng **Không đạt** → ghi ở §5 I1, không tính là GAP.

---

## 2. Thiếu so với quan điểm test

**Kết luận**: 13 quan điểm Trigger khớp task · 10 chưa cover đủ.

| # | Mã quan điểm | Ưu tiên | Thiếu gì | Severity |
|---|---|---|---|---|
| Q1 | `ENV-003` | Cao | GAP — 0 TC đã chạy staging / prd (18/18 chạy local), task chạm job nền (RULE-08) | [BLOCKER] |
| Q2 | `REG-RUN-001` | Cao | GAP — NEW-5 mang mã này nhưng kiểm 3 file nối tiếp, không có file đang 実行中 lúc job khởi động lại / release. Đổi mã NEW-5 sang `DATA-COUNT-001` | [BLOCKER] |
| Q3 | `JOB-001` | Cao | RISK — các TC lỗi job NEW-11, NEW-12, NEW-13 mang mã không có trong checklist; đổi mã sang `JOB-001`. Thiếu nhánh lỗi trước header (G3) | [MAJOR] |
| Q4 | `PERF-LARGE-001` | Trung bình | RISK — chỉ có NEW-9 (mã không có trong checklist, đo local). Đổi mã NEW-9 + G2 | [MAJOR] |
| Q5 | `FUNC-001` | Cao | RISK — luồng import qua màn hình chỉ có NEW-1 (mã không có trong checklist); đổi mã NEW-1 sang `FUNC-001`. Thiếu nhánh 「稼働させる」 (G1) | [MAJOR] |
| Q6 | `DATA-COUNT-001` | Cao | RISK (RULE-01) — mã này chỉ có Normal (NEW-3). Boundary nằm ở NEW-16, NEW-17 (mã khác) → đổi mã. Thiếu Abnormal (G4) | [MAJOR] |
| Q7 | `CONC-002` | Trung bình → Cao (chat / friend) | RISK — chỉ có NEW-18 (Boundary, đang fail). Thiếu dữ liệu mới phát sinh trong lúc tính lại cả bot (G5) | [MAJOR] |
| Q8 | `CONC-001` | Cao | RISK (RULE-01) — NEW-8 (Normal); Boundary nằm ở NEW-18 (mã `CONC-002`). Thiếu Abnormal: tranh lock dòng `bots` (G6) | [MAJOR] |
| Q9 | `DATA-DB-001` | Cao | RISK (RULE-01) — mã này chỉ có NEW-4 (Normal). Kiểm WHERE 2 bot đã có ở NEW-3; Abnormal / Boundary đã có ở NEW-13 / NEW-17 → đổi mã hoặc ghi lý do trên Studio, không cần TC mới | [MINOR] |
| Q10 | `REG-SHARED-001` | Cao | RISK (RULE-01) — chỉ NEW-7 (Normal). Job `HandleCheckNumberOfMessagesSentCurrent` không đổi code → ghi lý do "không có nhánh biên / lỗi mới" vào NEW-7, không cần TC mới | [MINOR] |

**Đã loại (×) có lý do**:

| Mã | Lý do loại |
|---|---|
| `SYNC-APP-001` | Chưa có bằng chứng app LME đọc `bots.count_user_unconfirm` → hỏi Dev (§5 I4), chưa đẻ TC |
| `COMPAT-LEGACY-001` | Nhánh V1 (`path_file` rỗng) kết thúc DONE trước `readFileCSVV2` (job-spec luồng import bước 2) → không đi qua chỗ sửa |
| `MSG-001` | Import không gửi tin theo điều kiện lọc; action gửi tin khi import đã nằm ở G1 |

---

## 3. TC trùng lặp nội dung

Đã rà 18 TC, không phát hiện trùng lặp.

- NEW-2 / NEW-4 và bước 2 của NEW-5 cùng đi qua nhánh "file không có cột 「ステータスメッセージ」" nhưng kiểm 2 tầng khác nhau (badge trên màn hình / số lần đếm trong trace job) → giữ cả.
- NEW-12 / NEW-13: 2 trigger lỗi khác nhau (COUNT / UPDATE) → không trùng.

---

## 4. Mâu thuẫn trong TCs

| # | Loại | TC liên quan | Nội dung check trùng nhau | Expected A | Expected B / nguồn đối chiếu | Khả năng sai | Severity | Ai chốt |
|---|---|---|---|---|---|---|---|---|
| C1 | `CONF-KHO` | NEW-3, NEW-7, NEW-16 | Hội thoại có `confirm_count = 2` có được tính là chưa đọc 「未読」 không | 3 TC dựng hội thoại `confirm_count = 2` (NEW-3 bạn c · NEW-7 1 hội thoại · NEW-16 bạn c) và cho kết quả: không tính vào số chưa đọc | kho FA-001 `MT-15` (L116, ✅ ĐÃ CHỐT): "`conversation.confirm_count` chỉ có giá trị 1 hoặc 0. Không tăng count sau khi giá trị đã là 1" → dữ liệu `= 2` không tồn tại | **TC sai** — Leader chốt 09/12: không có `confirm_count = 2`, kho đúng.<br>Sửa trên Studio: bỏ hội thoại `= 2` khỏi dữ liệu 3 TC + bỏ câu "c có confirm=2 bị loại" ở expected.<br>Số kỳ vọng giữ nguyên (NEW-3 = 3 · NEW-7 = 1 · NEW-16 = 1) vì hội thoại đó vốn không được tính.<br>✅ Đã sửa trên Studio 09/12: NEW-3 → v2 · NEW-7 → v3 · NEW-16 → v2. Kết quả Đạt hiện có là của dữ liệu cũ → chạy lại 3 TC. | [MINOR] | Leader — đã chốt 09/12 |

**Đã rà**: 18 TC × `spec-features/admin/csv-management/` (`feature-spec.md`, `job/job-spec.md`, `db/db-mapping.md`) + `kho-tcs/fa001-chat11-11チャット.md` (MT-08, MT-15, MT-19, nhóm 「Bộ đếm chưa xác nhận」) — 1 mâu thuẫn (C1 — Leader đã chốt 09/12: TC sai).
- kho-tcs **chưa có FA-014** (CSV管理) → chưa đối chiếu được kho của chính tính năng.
- Không có `CONF-TC`, `CONF-SPEC`.
- Không có `CONF-IGNORE`: đã đối chiếu `ignore-features.md` IG-01 → IG-22; IG-13 là import ở 友だちリスト, khác import ở CSV管理 của task này.

---

## 5. Issues khác

| # | Severity | TC / phạm vi | Vấn đề | Đề xuất fix |
|---|---|---|---|---|
| I1 | [BLOCKER] | NEW-18 | **Không đạt**: 2 file cùng bot chạy xen kẽ → số cũ (1) của file A ghi đè số đúng (2) của file B. Bug Studio #7772 đang mở, **chưa có ticket Redmine**. Dev tự chấm "Rủi ro thấp" (Journal #164183) | Raise Redmine từ bug #7772. Chạy lại NEW-18 trên base `ec0b77e717d8` cùng lịch xen kẽ để biết lỗi mới hay có sẵn (code cũ cũng COUNT rồi UPDATE tách rời ở dòng cuối). Leader quyết trước release |
| I2 | [MAJOR] | 18/18 TC | RULE-08 / ENV-003: task chạm job nền, toàn bộ TC chỉ chạy local | Chạy NEW-1, NEW-2 (scope đã có prd) + TC-ENV003-01 trên staging và prd |
| I3 | [MAJOR] | Input thiếu | Chưa rõ prd chạy import bằng job Java hay Laravel command `handle:import_csv` (`ENABLE_HANDLE_IMPORT_CSV`, job-spec §10 #1; config trong repo = 0). Nếu là Laravel thì fix #47519 không có tác dụng trên prd | Dev xác nhận cấu hình prd trước khi test |
| I4 | [MAJOR] | Input thiếu | Dev chưa kê nơi đọc `bots.count_user_unconfirm` ngoài badge web (app LME, API app…). Mục 3 file 03 do Claude tổng hợp từ journal | Dev liệt kê. Có app LME đọc → thêm TC `SYNC-APP-001` (badge trên app sau import) |
| I5 | [NIT] | NEW-12, F5 | Dev không nêu class gửi Chatwork của bước đếm cuối file; job-spec ghi 2 room (291087346 cho `readFileCSVV2`, 316148419 cho import task). NEW-12 chỉ kiểm qua mock | Dev xác nhận room thật để ops theo dõi được |

---

## 6. TCs thừa / ngoài phạm vi task

Đã rà 18 TC — không có TC nào ngoài phạm vi task.

- NEW-7 không map thẳng F/D/T của fix nhưng là regression dẫn từ caller method cũ Dev kê (`HandleCheckNumberOfMessagesSentCurrent`, F4 / T3) → không phải TC thừa.

---

## 7. TCs đề xuất bổ sung (8)

**Đã đối chiếu trước khi viết**:

| Mục | Kết quả |
|---|---|
| File kho TCs đã đọc | kho-tcs chưa có FA-014 (CSV管理) — không đối chiếu được kho của tính năng. Đã đọc targeted `kho-tcs/fa001-chat11-11チャット.md` (MT-08 L109, MT-15 L116, MT-19 L120, nhóm 「Bộ đếm chưa xác nhận」 12 TC) |
| Vùng regression phát hiện từ kho | FA-001 nhóm 「Bộ đếm chưa xác nhận」 — badge 「未読」 đọc `bots.count_user_unconfirm`; đã có NEW-1 + TC-FUNC001-01, TC-CONC002-01 |
| Conflict expected vs kho | NEW-3 / NEW-7 / NEW-16 vs MT-15 → CONF-KHO C1, đã đưa §4 + §8; Leader chốt 09/12: TC sai, kho đúng. TC đề xuất không dựng `confirm_count` ngoài 0/1 |
| GAP dùng lại TC kho | Không |
| Căn cứ TC regression `R<x>` | Không có TC R — rủi ro hồi quy Studio (`HandleCheckNumberOfMessagesSentCurrent`) đã có NEW-7; nơi đọc bộ đếm ngoài web chưa rõ → §5 I4 |
| Xác nhận chống trùng | Đã đối chiếu 18 TC ở BƯỚC 0 + kho FA-001 — không TC đề xuất nào trùng (TC-ENV003-01 khác NEW-1 ở chỗ kiểm job Java + log trên server thật) |

| ID | Nhóm | Mã quan điểm | Màn hình/chức năng | Loại case | Chạy | Phạm vi ENV | Surface | Tên case | Tiền điều kiện | Các bước thực hiện | Dữ liệu nhập | Kết quả mong đợi | Kết quả thực thi | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TC-FUNC001-01 | Job | FUNC-001 | CSV management CSV管理: Import có cột trạng thái 「ステータスメッセージ」 + chạy action tag 「稼働させる」 | Normal | auto | dev, local, prd, staging | job, line-friend, web | Import CSV có cột trạng thái và bật chạy action tag → action gửi tin chạy đủ từng dòng, số chưa đọc 「未読」 đúng sau khi xong file | - Bot test riêng; Tự động xác nhận khi trả lời 「返信時の自動確認済み変更」 = TẮT (tin action gửi không đổi trạng thái đọc).<br>- Tag 「QA47519_TAG_ACT」 có action gửi text 「テキスト送信」 nội dung "QA47519 action tag".<br>- 4 bạn bè システム表示名 QA47519_F01 … QA47519_F04 (gọi tắt F01 … F04): chưa chặn bot, chưa ẩn, chưa có tag QA47519_TAG_ACT.<br>- Trạng thái đọc trước import: F01 đã đọc 確認済み · F02 chưa đọc 未確認 · F03 đã đọc 確認済み · F04 chưa đọc 未確認.<br>- Mọi hội thoại khác của bot đã đọc → badge 「未読」 trước import = 2 (F02, F04).<br>- File q_act.csv xuất từ 「CSV管理」 của chính bot, có cột 「ステータスメッセージ」 + cột tag QA47519_TAG_ACT, chỉ giữ 3 dòng F01, F02, F03. | 1. Mở Quản lý CSV 「CSV管理」 → tab Import 「インポート」; ghi lại số trên badge 「未読」.<br>2. Bấm 「ファイル選択」, chọn q_act.csv.<br>3. Ở modal Xác nhận chạy action 「アクション稼働に関する確認」, nhóm Action khi gắn tag 「タグ追加時アクション」 chọn 「稼働させる」.<br>4. Nhóm Action khi đăng ký friend info 「友だち情報 登録時アクション」 chọn 「稼働させない」.<br>5. Bấm 「アップロード」.<br>6. Chờ dòng q_act.csv ở Lịch sử import 「インポート履歴」 chuyển 「完了済」.<br>7. Mở app LINE của F01, F02, F03, xem tin nhận từ bot.<br>8. Tải lại màn admin, xem badge 「未読」 và trạng thái đọc của F01–F04 ở 1:1チャット. | q_act.csv:<br>F01: 「ステータスメッセージ」 = 0 (chưa đọc), tag QA47519_TAG_ACT = 1<br>F02: 「ステータスメッセージ」 = 1 (đã đọc), tag = 1<br>F03: 「ステータスメッセージ」 = 0 (chưa đọc), tag = 1 | - 「インポート履歴」: q_act.csv 「完了済」.<br>- F01, F02, F03 mỗi bạn nhận đúng 1 tin "QA47519 action tag" trên LINE.<br>- F01–F03 đều có tag QA47519_TAG_ACT.<br>- Badge 「未読」 = 3: F01, F03 (file đặt chưa đọc), F04 (ngoài file, vẫn chưa đọc).<br>- F02 không tính: file đặt đã đọc.<br>- Tin action gửi không đổi trạng thái đọc của F01–F03. | | Lấp G1, Q5 · vòng lặp `readDataCSVV1` vừa bỏ COUNT/UPDATE cũng là nơi gọi action (feature-spec csv-management BR-16); 18 TC Studio đều để 2 cờ action = 0 · Đánh giá spec: Spec ghi rõ (BR-16); nghĩa 0/1 của cột trạng thái lấy theo NEW-1 / NEW-3 đã pass — spec không ghi (§8 dòng 6) · Evidence: ảnh LINE 3 bạn + ảnh badge + giá trị `bots.count_user_unconfirm` |
| TC-PERFLARGE001-01 | Job | PERF-LARGE-001 | CSV management CSV管理: Thời gian import file lớn trên bot khách trước / sau release #47519 | Normal | manual | prd | job | So thời gian import CSV có cột trạng thái trên bot nhiều hội thoại trước và sau release #47519 | - Production; Dev / DBA có quyền đọc bản sao DB prd + log job Java import.<br>- Chọn 1 bot khách có ≥ 200.000 hội thoại, đã import CSV có cột 「ステータスメッセージ」 ≥ 500 dòng trong 30 ngày trước release.<br>- Sau release, cùng bot có ≥ 1 lượt import có cột trạng thái, số dòng chênh ≤ 20% so với lượt trước release.<br>- Chỉ đọc, không ghi gì vào DB prd. | 1. Lấy thời điểm bắt đầu 実行中 → 完了済 của lượt import trước release (log job + 「インポート履歴」).<br>2. Lấy cùng số liệu cho lượt import sau release.<br>3. Tính thời gian xử lý / 1.000 dòng của 2 lượt.<br>4. Trên bản sao DB prd, đo thời gian 1 lần đếm theo điều kiện cũ `is_blocked <> 1 AND confirm_count = 1 AND is_hide <> 1` cho bot đó, 5 lần.<br>5. Đo tương tự với điều kiện mới `is_blocked = 0 AND confirm_count = 1 AND is_hide = 0`, 5 lần; chạy EXPLAIN cho cả 2.<br>6. Đếm số log đếm cuối file của lượt sau release. | Bot khách: ghi bot_id lúc chạy.<br>2 lượt import: ghi số dòng + mã file lúc chạy. | - Lượt sau release chỉ có 1 log đếm cuối file.<br>- Thời gian xử lý / 1.000 dòng sau release thấp hơn trước release.<br>- Thời gian trung bình 1 lần đếm điều kiện mới ≤ điều kiện cũ trên prd.<br>- 2 điều kiện cho cùng 1 kết quả đếm.<br>- Điều kiện mới chậm hơn (như Dev đo trên bản sao: 188ms so với 124ms) → báo Dev cân nhắc quay về điều kiện cũ, vẫn giữ việc đếm 1 lần cuối file. | | Lấp G2, Q4 · NEW-9 chỉ đo fixture local · chỉ prd vì phải đo trên dữ liệu + index thật của production · manual vì chỉ chạy prd · Đánh giá spec: Spec không ghi (mục tiêu hiệu năng chỉ có ở ticket) · Evidence: log job + kết quả EXPLAIN + bảng thời gian |
| TC-JOB001-01 | Job | JOB-001 | CSV management CSV管理: Job import lỗi đọc file trước khi đọc được dòng nhãn — không đếm lại bộ đếm chưa đọc | Abnormal | auto | dev, local, prd, staging | job | Job import lỗi đọc file trước khi nhận diện header → không COUNT / UPDATE bộ đếm chưa đọc, yêu cầu vẫn 完了済 | - Job Java import bản #47519 đang chạy (`ENABLE_HANDLE_IMPORT_CSV` bật); cảnh báo Chatwork trỏ về room test hoặc mock.<br>- Bot test riêng; bạn bè システム表示名 QA47519_F01 (gọi tắt F01), chưa chặn, chưa ẩn, đang đã đọc 確認済み.<br>- File q_nofile.csv xuất từ 「CSV管理」 của bot, có cột 「ステータスメッセージ」, 1 dòng F01. | 1. Dừng job Java import.<br>2. Ghi lại `bots.count_user_unconfirm` + `last_time_count_user_confirm` của bot test.<br>3. Ở 「CSV管理」 → 「インポート」 upload q_nofile.csv, 2 nhóm action chọn 「稼働させない」.<br>4. Xoá file vừa upload khỏi thư mục media của node chạy job và khỏi nguồn `URL_MEDIA_BACKUP`.<br>5. Bật lại job Java import; chờ ≥ 15 giây (job chờ 10 giây rồi thử tải bản backup).<br>6. Xem 「インポート履歴」, log job, Chatwork room test, giá trị bots của bot test, trạng thái đọc F01. | q_nofile.csv: F01, 「ステータスメッセージ」 = 0 (chưa đọc) | - Dòng q_nofile.csv ở 「インポート履歴」 chuyển 「完了済」 (upload_status = 2), không kẹt 実行中.<br>- Log job có lỗi đọc file của đúng file này (`#readFileCSVV2 Exception: …`).<br>- Chatwork room test nhận 1 cảnh báo.<br>- `count_user_unconfirm` + `last_time_count_user_confirm` giữ đúng giá trị ghi ở bước 2: job chưa đọc được dòng nhãn nên không đếm lại.<br>- Không có log lỗi `#updateCountUserUnConfirm error`.<br>- F01 vẫn đã đọc. | | Lấp G3, Q3 · nhánh false của `finally` do lỗi trước header; NEW-11 chỉ gây lỗi sau khi đã nhận diện header · ⚠️ RULE-08 (job) giữ 4 env; trên prd chỉ làm với bot test, cần Dev / ops dừng job + xoá file → Leader quyết có chạy prd không · Đánh giá spec: Spec ghi rõ (job-spec: mọi kết thúc đều DONE; catch `readFileCSVV2` log + Chatwork) · Evidence: log job + ảnh lịch sử import + giá trị bots trước / sau |
| TC-DATACOUNT001-01 | Data | DATA-COUNT-001 | Chat 1:1 1:1チャット: Bộ đếm chưa đọc 「未読」 — dữ liệu hội thoại ngoài 0/1 trên production | Abnormal | manual | prd | job | Dữ liệu `conversation` thật trên prd có giá trị `is_blocked` / `is_hide` ngoài 0/1 không — điều kiện đếm mới `= 0` có cho cùng số với `<> 1` | - Production; Dev / DBA có quyền chạy truy vấn chỉ đọc trên bản sao DB prd.<br>- Không ghi dữ liệu. | 1. Đếm số hội thoại theo từng giá trị của `is_blocked` (gồm NULL) trên toàn bảng `conversation`.<br>2. Làm tương tự cho `is_hide`.<br>3. Có giá trị khác 0/1: với từng bot có hội thoại mang giá trị đó, đếm số chưa đọc theo điều kiện cũ `is_blocked <> 1 AND confirm_count = 1 AND is_hide <> 1`.<br>4. Đếm theo điều kiện mới `is_blocked = 0 AND confirm_count = 1 AND is_hide = 0` cho cùng các bot.<br>5. Ghi danh sách bot có 2 số khác nhau. | — (truy vấn chỉ đọc) | - `is_blocked` chỉ có 0 / 1 (NULL bị cả 2 điều kiện loại như nhau).<br>- `is_hide` chỉ có 0 / 1.<br>- 0 bot có số đếm cũ khác số đếm mới → badge 「未読」 không đổi sau release.<br>- Có giá trị ngoài 0/1 → ghi số bot + số hội thoại lệch, chuyển Dev / Leader quyết (quay về điều kiện cũ hoặc Recover data). | | Lấp G4, Q6 · câu 5: Dev coi `<> 1` → `= 0` "tương đương khi data chỉ có 0/1" nhưng chưa ai kiểm dữ liệu thật · không kiểm `confirm_count`: Leader chốt 09/12 chỉ có 0/1 (kho FA-001 MT-15) · chỉ prd vì phải kiểm dữ liệu khách hàng thật · manual vì chỉ chạy prd · Đánh giá spec: rich-menu db-mapping L275 ghi "is_blocked khác 0 = bị block" → giá trị khác 1 có thể tồn tại · Evidence: kết quả truy vấn |
| TC-CONC002-01 | Job | CONC-002 | CSV management CSV管理: Bạn nhắn tin / admin xác nhận / bạn chặn bot trong lúc job import đang chạy | Abnormal | auto | dev, local, prd, staging | job, line-friend, web | Trạng thái đọc đổi từ LINE / web trong lúc import đang 実行中 → số chưa đọc 「未読」 cuối cùng vẫn khớp thực tế | - Bot test riêng; 「返信時の自動確認済み変更」 = TẮT.<br>- 1.003 bạn bè システム表示名 QA47519_F0001 … QA47519_F1003 (gọi tắt F0001 … F1003), chưa chặn, chưa ẩn.<br>- F0001–F1000: đã đọc 確認済み. F1001: đã đọc. F1002: chưa đọc 未確認. F1003: chưa đọc.<br>- Mọi hội thoại khác của bot đã đọc → badge 「未読」 trước test = 2 (F1002, F1003).<br>- File q_big.csv xuất từ 「CSV管理」, có cột 「ステータスメッセージ」, 1.000 dòng F0001–F1000 (không có F1001–F1003).<br>- Đã đo trước: job xử lý q_big.csv ≥ 30 giây trên env này (thiếu thì tăng số dòng; ở local được dùng điểm tạm dừng giữa file). | 1. Ở 「CSV管理」 → 「インポート」 upload q_big.csv, 2 nhóm action chọn 「稼働させない」.<br>2. Khi q_big.csv ở 「インポート履歴」 đang 実行中: F1001 gửi tin text "QA47519 conc" tới bot từ app LINE.<br>3. Vẫn trong lúc 実行中: admin mở 1:1チャット của F1002, đổi sang đã xác nhận 「確認済み」.<br>4. Vẫn trong lúc 実行中: F1003 chặn bot trên app LINE.<br>5. Chờ q_big.csv 「完了済」, đợi thêm 1 phút không thao tác.<br>6. Tải lại màn admin, xem badge 「未読」 và `bots.count_user_unconfirm`.<br>7. Đếm độc lập số hội thoại chưa chặn, chưa ẩn, `confirm_count = 1` của bot. | q_big.csv: F0001–F1000, 「ステータスメッセージ」 = 1 (đã đọc) | - q_big.csv 「完了済」.<br>- Badge 「未読」 = 1 và `bots.count_user_unconfirm` = 1: F1001 (vừa nhắn tin → chưa đọc).<br>- Không tính F1002: admin đã xác nhận.<br>- Không tính F1003: đã chặn bot.<br>- Không tính F0001–F1000: file đặt đã đọc.<br>- Số đếm độc lập ở bước 7 = 1, bằng số lưu ở bots — không bị số cũ (2) hay số cộng / trừ trùng ghi đè. | | Lấp G5, Q7 · căn cứ dev_impact Studio: "COUNT và UPDATE riêng biệt không có khóa chung theo bot; nhiều worker hoặc writer web/job có thể ghi đè số đã cũ" · writer khác của bộ đếm: Laravel ChatService, Spring Boot async `updateConfirmCount`, chặn / ẩn / xoá bạn (chat-setting db-mapping) · NEW-8 / NEW-18 chỉ có 2 worker import · Đánh giá spec: Spec không ghi (chưa có quy tắc giữa các writer) · Evidence: ảnh badge + giá trị bots + kết quả đếm độc lập |
| TC-CONC001-01 | Job | CONC-001 | CSV management CSV管理: Dòng `bots` đang bị khoá bởi giao dịch khác khi job ghi bộ đếm cuối file | Abnormal | auto | dev, local, prd, staging | job | Dòng `bots` bị khoá quá thời gian chờ khi job cập nhật bộ đếm cuối file → lỗi được bắt riêng, import vẫn 完了済, dữ liệu từng dòng giữ nguyên | - Job Java import bản #47519 chạy; cảnh báo Chatwork trỏ về room test hoặc mock.<br>- Bot test riêng; 2 bạn bè システム表示名 QA47519_F01, QA47519_F02 (gọi tắt F01, F02): đã đọc 確認済み, chưa chặn, chưa ẩn.<br>- File q_lock.csv xuất từ 「CSV管理」, có cột 「ステータスメッセージ」, 2 dòng F01, F02.<br>- Biết giá trị `innodb_lock_wait_timeout` của DB env (mặc định 50 giây). | 1. Ghi lại `bots.count_user_unconfirm` + `last_time_count_user_confirm` của bot test.<br>2. Mở 1 phiên DB riêng: bắt đầu transaction, khoá dòng bots của bot test (`SELECT … FOR UPDATE`), giữ transaction mở.<br>3. Ở 「CSV管理」 → 「インポート」 upload q_lock.csv, 2 nhóm action chọn 「稼働させない」.<br>4. Giữ khoá tới khi quá `innodb_lock_wait_timeout` + 10 giây kể từ lúc job xử lý xong dòng cuối.<br>5. Rollback transaction ở bước 2.<br>6. Xem 「インポート履歴」, log job, Chatwork room test, trạng thái đọc F01 / F02, giá trị bots. | q_lock.csv:<br>F01: 「ステータスメッセージ」 = 0 (chưa đọc)<br>F02: 「ステータスメッセージ」 = 0 (chưa đọc) | - q_lock.csv 「完了済」, không kẹt 実行中.<br>- F01, F02 chuyển chưa đọc: dữ liệu từng dòng đã ghi, không bị huỷ do lỗi bộ đếm.<br>- Log job có `#updateCountUserUnConfirm error` (lock wait timeout) gắn đúng file + bot.<br>- Chatwork room test nhận 1 cảnh báo.<br>- `count_user_unconfirm` + `last_time_count_user_confirm` giữ giá trị ghi ở bước 1 (UPDATE thất bại). | | Lấp G6, Q8 · câu 2: catch riêng mới có 2 trigger giả lập (NEW-12 lỗi COUNT, NEW-13 lỗi UPDATE); thiếu trigger thật tranh lock dòng bots — đúng nguyên nhân ticket nêu · sau test badge thiếu F01, F02 tới lần đếm lại kế tiếp: hành vi Dev chấp nhận, Recover data bằng 1 lần import / thao tác chat · ⚠️ RULE-08 giữ 4 env; trên prd chỉ khoá dòng bots của bot test, cần Dev / DBA → Leader quyết · Đánh giá spec: Spec không ghi (catch riêng chỉ có ở handoff Dev) · Evidence: log job + ảnh lịch sử + giá trị bots trước / sau |
| TC-ENV003-01 | Job | ENV-003 | CSV management CSV管理: Import trên server thật — job Java xử lý, đếm 1 lần cuối file | Normal | auto | dev, local, prd, staging | job, web | Import CSV có cột trạng thái trên server thật → đúng job Java bản #47519 xử lý, chỉ 1 lần đếm cuối file, badge 「未読」 đúng | - Server đã deploy bản chứa #47519.<br>- Bot test riêng; 2 bạn bè システム表示名 QA47519_F01, QA47519_F02 (gọi tắt F01, F02), chưa chặn, chưa ẩn; F01 đã đọc 確認済み, F02 chưa đọc 未確認.<br>- Mọi hội thoại khác của bot đã đọc → badge 「未読」 = 1 (F02).<br>- File q_env.csv xuất từ 「CSV管理」 của bot, có cột 「ステータスメッセージ」, 2 dòng F01, F02.<br>- Có người đọc được log job Java import trên server (Dev / ops). | 1. Ghi lại `bots.count_user_unconfirm` + `last_time_count_user_confirm` của bot test.<br>2. Ở 「CSV管理」 → 「インポート」 upload q_env.csv, 2 nhóm action chọn 「稼働させない」.<br>3. Chờ q_env.csv 「完了済」.<br>4. Tải lại màn hình, xem badge 「未読」.<br>5. Dev / ops lọc log job import theo mã file q_env.csv. | q_env.csv:<br>F01: 「ステータスメッセージ」 = 0 (chưa đọc)<br>F02: 「ステータスメッセージ」 = 1 (đã đọc) | - 「インポート履歴」: q_env.csv 「完了済」.<br>- Badge 「未読」 = 1: F01 (file đặt chưa đọc); F02 không tính (file đặt đã đọc).<br>- Log thuộc job Java import, không phải Laravel command `handle:import_csv` → `ENABLE_HANDLE_IMPORT_CSV` đang bật trên server.<br>- Đúng 1 log đếm cuối file cho q_env.csv.<br>- `last_time_count_user_confirm` đổi đúng 1 lần, sau thời điểm dòng cuối được ghi. | | Lấp Q1 · RULE-08: 18/18 TC Studio chỉ chạy local; NEW-1 / NEW-2 đã có scope prd nhưng chưa chạy → chạy kèm · job-spec §10 #1: chưa rõ prd import bằng job Java hay Laravel → nếu Laravel thì fix không có tác dụng · ý nghĩa chính ở lượt staging + prd · Đánh giá spec: Spec ghi rõ (job-spec luồng import) · Evidence: ảnh badge + trích log server |
| TC-REGRUN001-01 | Job | REG-RUN-001 | CSV management CSV管理: Job import khởi động lại khi có file đang 実行中 (lúc release) | Normal | auto | dev, local, prd, staging | job | Job Java import khởi động lại (deploy / restart) khi 1 file đang 実行中 → file được xử lý tiếp bằng bản mới, đếm cuối file, kết thúc 完了済 | - Bot test riêng; 「返信時の自動確認済み変更」 = TẮT.<br>- 1.002 bạn bè システム表示名 QA47519_F0001 … QA47519_F1002 (gọi tắt F0001 … F1002), chưa chặn, chưa ẩn.<br>- F0001–F1000: chưa đọc 未確認. F1001: chưa đọc. F1002: đã đọc 確認済み.<br>- Mọi hội thoại khác của bot đã đọc → `bots.count_user_unconfirm` trước test = 1.001.<br>- File q_restart.csv xuất từ 「CSV管理」, chỉ có cột 「ステータスメッセージ」 (không memo / tag / friend info, để xử lý lại dòng đã chạy không sinh dữ liệu trùng), 1.000 dòng F0001–F1000.<br>- Đã đo trước: job xử lý q_restart.csv ≥ 30 giây trên env này. | 1. Ở 「CSV管理」 → 「インポート」 upload q_restart.csv, 2 nhóm action chọn 「稼働させない」.<br>2. Khi q_restart.csv ở 「インポート履歴」 đang 実行中 (upload_status = 77), dừng job Java import (deploy / restart).<br>3. Khởi động lại job.<br>4. Chờ q_restart.csv 「完了済」.<br>5. Tải lại màn hình, xem badge 「未読」 và `bots.count_user_unconfirm`.<br>6. Đếm độc lập số hội thoại chưa chặn, chưa ẩn, `confirm_count = 1` của bot. | q_restart.csv: F0001–F1000, 「ステータスメッセージ」 = 1 (đã đọc) | - Sau khi khởi động lại, job nạp lại yêu cầu đang 実行中 và xử lý tới hết; q_restart.csv 「完了済」, không kẹt 実行中.<br>- F0001–F1000 đều đã đọc.<br>- Badge 「未読」 = 1 = `bots.count_user_unconfirm`: F1001 (ngoài file, vẫn chưa đọc). F1002 đã đọc từ trước.<br>- Số đếm độc lập ở bước 6 = 1. | | Lấp Q2 · NEW-5 mang mã REG-RUN-001 nhưng chỉ kiểm 3 file nối tiếp · job-spec: khởi động nạp lại yêu cầu 100 / 77 · trên prd chạy trong lần release thật với bot test · Đánh giá spec: Spec ghi rõ (job restart nạp lại 100, 77) · Evidence: lịch sử import + log job + giá trị bots |

---

## 8. Spec update needed

| # | Section spec | Nội dung cần update | Nguồn mâu thuẫn | Ai chốt |
|---|---|---|---|---|
| 1 | `spec-features/admin/csv-management/job/job-spec.md` — luồng import bước (5) + bảng ghi L317 (`bots.count_user_unconfirm`) | Đếm + ghi bộ đếm **1 lần** trong `finally` của `readFileCSVV2`, chỉ khi header có 「ステータスメッセージ」; điều kiện `is_blocked = 0 AND confirm_count = 1 AND is_hide = 0`; lỗi đếm bắt riêng, log + Chatwork, vẫn DONE | Fix #47519 | Dev |
| 2 | `csv-management/feature-spec.md` L354 + `db/db-mapping.md` L668 | Chuỗi SQL còn mô tả UPDATE bots theo từng dòng → sửa như dòng 1 | Fix #47519 | Dev |
| 3 | `csv-management/job/job-spec.md` L196 `numberThread = 5` (import) | Dev nói import chạy 10 thread → xác nhận và sửa | Journal Dev #164178 / #164183 | Dev |
| 4 | `spec-features/admin/chat-setting/db/db-mapping.md` L91 | Ghi "`last_time_count_user_confirm` — chỉ Laravel set" là sai: job Java import cũng set (trước và sau fix) | job-spec csv-management L317 | Dev |
| 5 | `kho-tcs/fa001-chat11-11チャット.md` MT-15 (L116) | Không cần sửa kho — Leader chốt 09/12: không có `confirm_count = 2`, kho đúng. Việc còn lại là sửa dữ liệu NEW-3 / NEW-7 / NEW-16 trên Studio (§4 C1) | C1 CONF-KHO ở §4 | Leader — đã chốt 09/12 |
| 6 | `csv-management/feature-spec.md` L354 / `job/job-spec.md` L315 | Chưa ghi nghĩa giá trị 「ステータスメッセージ」 khi import (TC Studio đã pass dùng 0 = chưa đọc 未確認, 1 = đã đọc 確認済み) và cách xử lý khi `confirm_count` đang > 0 | Spec không ghi (BƯỚC 1) | Dev |
