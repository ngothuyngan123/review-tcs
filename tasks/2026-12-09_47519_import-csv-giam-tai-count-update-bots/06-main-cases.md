<!-- generated: /pick-maincase 2026-12-09 · pool: 04-tc-list.md (MCP LME TEST STUDIO — task_id=699, ticket 47519, 18 TC fetch + 3 append NEW-19 → NEW-21) -->
# 06 — Main cases · #47519 Import CSV giảm tải COUNT / UPDATE bots

## 0. Tóm tắt

| Mục | Giá trị |
|---|---|
| Loại task | Spec change: Studio gắn `fix-bug`, nhưng file 01 không có bước tái hiện lỗi. Thay đổi gồm 3 điểm: chỉ đếm 「未読」 một lần ở cuối file · file không có cột 「ステータスメッセージ」 thì không đếm · điều kiện đếm đổi từ `<> 1` sang `= 0` |
| Bộ TC | 21 TC (04-tc-list.md: 21 · §7 chưa có trên tool: 0 · 04-tc-write: không áp dụng). 3 TC ở §7 đã push thành NEW-19 → NEW-21. 5 TC ở §7 Leader loại ngày 09/12 nên không đưa vào pool |
| Main case | 12 TC (57% bộ TC) · Bắt buộc sau release: 4 |
| Cách chạy main case | Tester tự chạy manual: 5 (NEW-1, NEW-2, NEW-19, NEW-20, NEW-21) · Manual được một phần, phần trace / log cần Dev: 3 (NEW-3, NEW-10, NEW-17) · Cần Dev dựng trên local: 4 (NEW-6, NEW-9, NEW-12, NEW-18) |
| Điều kiện release | NEW-18 đang **Không đạt** (bug Studio #7772, chưa có Redmine). Chưa release được cho tới khi bug được fix và chạy lại Đạt, hoặc Leader chấp nhận rủi ro |
| Slot chưa có main case | 2 |
| Input thiếu | Chưa rõ prd chạy import bằng job Java hay Laravel (I3 report 05) · Chưa rõ ngoài badge web còn nơi nào đọc `bots.count_user_unconfirm` (I4) |
| Studio | Có dùng: task #699 `dev_impact` + `requirements` (REQ-001 → REQ-009) |
| Số lượng > 20% bộ TC | Vẫn giữ, vì mỗi case lấp 1 slot riêng: 9 requirement + rule có cột / không cột + option action |

## 1. Main cases (12)

| # | TC ID | Slot | Tên case | Surface | Môi trường chạy | Sau release | Tiêu chí đạt | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| 1 | NEW-1 | F1·REQ-005, F2 (được phép), F6 (mặc định) | Tải CSV có cột 「ステータスメッセージ」 qua màn hình → 完了済, badge 「未読」 đúng | web, job | dev, local, prd, staging | Bắt buộc — happy path qua UI | C1 REQ-005 · C4 badge web · C3 upload thật, action 「稼働させない」 | Manual ✅ |
| 2 | NEW-21 | F1·REQ-001, F3 (hành vi mới: 1 lần cuối file), C6·job | Trên server thật: đúng job Java xử lý, đúng 1 log đếm cuối file, badge đúng | job, web | đề xuất: staging, prd (Studio lưu `all`) | Bắt buộc — RULE-08 job + chốt I3 | C1 REQ-001 · C2 ENV-003 Cao · C5 prd | Manual ✅, Dev / ops đọc log + DB. Log ra Laravel `handle:import_csv` → fix không có tác dụng trên prd. Chưa chạy |
| 3 | NEW-3 | F1·REQ-002, F3 (giữa file chưa đếm), F5 (bot A↔B) | Chỉ đếm cuối file; loại bạn chặn / ẩn; tính cả bạn ngoài file; bot B không đổi | job | local | Không — cần điểm dừng giữa file | C1 REQ-001, REQ-002 · C2 DATA-COUNT-001 Cao | ⚠️ Đã sửa trên Studio 09/12 → chạy lại. Manual một phần (xem §4) |
| 4 | NEW-10 | F1·REQ-003 | File có dòng lỗi (line_id rỗng / không tồn tại / không có hội thoại) → dòng hợp lệ sau đó vẫn nhập, vẫn đếm cuối file | job | local | Không — scope local | C1 REQ-003 · C2 MSG-USER-001 Cao · C3 file khách hay có dòng lỗi | Manual một phần |
| 5 | NEW-12 | F1·REQ-004 | Lỗi COUNT cuối file → import vẫn 完了済, dữ liệu dòng giữ nguyên, không UPDATE, có log lỗi | job | local | Không — phải gây lỗi DB | C1 REQ-004 · `catch` mới trong diff | Cần Dev. Chưa có trigger thật lock wait timeout (G6 — Leader đã loại TC) |
| 6 | NEW-6 | F1·REQ-006, F3 (phần giữ nguyên) | Cập nhật từng dòng (trạng thái, tin chưa xác nhận, memo, tag, friend info, lịch sử) giống trước fix | job | local | Không — so bản cũ / bản mới | C1 REQ-006 · C2 FRIEND-001 Cao · dữ liệu khách | Cần Dev. Bản cũ chỉ chạy 1 lượt |
| 7 | NEW-18 | F1·REQ-007 (2 file cùng bot) | 2 file cùng bot chạy xen kẽ → số cuối = số thực tế, số cũ không ghi đè | job | local | Không — cần điểm dừng | C1 REQ-007 · C2 CONC-002 (→ Cao, chat) · TC từng Không đạt | ⚠️ **Không đạt** — bug Studio #7772, chưa có Redmine (I1 BLOCKER). Cần Dev |
| 8 | NEW-20 | F1·REQ-007 (web / LINE ghi trong lúc import), C6·line-friend | Trong lúc file 実行中: bạn nhắn tin, admin xác nhận, bạn chặn bot → badge cuối = thực tế | line-friend, web, job | đề xuất: dev, local, staging | Không — không dựng được 1.003 bạn trên prd | C1 rủi ro hồi quy Studio (G5 BLOCKER) · C4 LINE + badge · C2 CONC-002 → Cao | Manual ✅. Chưa chạy |
| 9 | NEW-9 | F1·REQ-009 | File lớn (878 / 2.000 dòng, bot 217k hội thoại): bản mới chỉ 1 COUNT + 1 UPDATE, số cuối đúng, có số đo thời gian | job | local | Không — đo trên DB local | C1 mục tiêu task (giảm tải DB) | Cần Dev. Fail = không có lý do release, không phải lý do rollback. Đo trên prd: Leader đã loại TC-PERFLARGE001-01 (09/12) |
| 10 | NEW-2 | F2 (bị chặn: không có cột → không đếm), F3 (hành vi cũ không còn) | Tải CSV không có cột trạng thái → memo nhập đúng, badge 「未読」 giữ nguyên | web, job | dev, local, prd, staging | Bắt buộc — hành vi mới thấy ngay trên luồng thật | C1 REQ-005, REQ-001 · C4 badge web · C3 file thường không có cột | Manual ✅ |
| 11 | NEW-17 | F2 (sát ngưỡng: kết quả = 0), F5 | Đổi bạn chưa đọc cuối cùng sang đã đọc → số = 0 vẫn UPDATE, mốc đếm đổi, bot B không đổi | job | local | Không — scope local | C1 REQ-001, REQ-002 · C2 FUNC-004 Cao · badge kẹt số cũ thì khách thấy ngay | Manual một phần |
| 12 | NEW-19 | F6 (option 「稼働させる」), C6·line-friend | Import có cột + chạy action tag → mỗi bạn nhận 1 tin action, badge đúng | job, line-friend, web | dev, local, prd, staging | Bắt buộc — tin LINE tới bạn thật | C1 F2 vòng lặp từng dòng (G1) · C4 app LINE · C2 FUNC-001 Cao | Manual ✅ (3 tài khoản LINE thật). Chưa chạy |

## 2. Slot chưa có main case (2)

| # | Slot | Case cần có | Surface | Expected cốt lõi | Môi trường |
|---|---|---|---|---|---|
| 1 | F4 — file đang chạy lúc deploy | Bot test, 2 bạn QA47519_F01 (đã đọc), QA47519_F02 (chưa đọc), file CSV 1.000 dòng có cột 「ステータスメッセージ」 (F01 = 0, F02 = 1). Upload ở 「CSV管理」 → 「インポート」. Khi 「インポート履歴」 đang 実行中 thì deploy / restart job Java | job, web | Sau khi job khởi động lại: file 完了済; dữ liệu không mất, không nhân đôi; chỉ 1 lần đếm cuối file; badge 「未読」 = số thực tế. ⚠️ Leader đã loại TC-REGRUN001-01 (09/12) — nếu giữ quyết định đó thì bỏ dòng này | staging, prd |
| 2 | C6·mobile-app | **Chỉ cần nếu Dev xác nhận app LME đọc `bots.count_user_unconfirm`** (I4). Import CSV có cột, đổi QA47519_F01 từ đã đọc sang chưa đọc (= 0) → mở app LME cùng bot | mobile-app, job | Số chưa đọc trên app LME = badge 「未読」 trên web = số đếm thực tế | dev, local, prd, staging |

## 3. Slot không áp dụng

| Slot | Lý do |
|---|---|
| F5 — staff không có quyền | Task không đổi UI / quyền. Phần bot A↔B đã có ở NEW-3, NEW-17 |
| F7 — nhiều điểm vào | Chỉ có 1 điểm vào là 「CSV管理」 → 「インポート」. MCP chỉ có tool đọc CSV (`list_csv_managements` / `get_csv_management_detail`) |
| F8 — tắt flag | Task không thêm flag. Flag có sẵn `ENABLE_HANDLE_IMPORT_CSV` (chọn job Java hay Laravel) được kiểm ở NEW-21 |
| F1·REQ-008 — job đếm tin gửi | Không xếp main case: diff không sửa method đếm cũ, rủi ro Medium. NEW-7 vẫn là TC hồi quy thường (đã sửa trên Studio 09/12 → chạy lại) |

## 4. TC cần sửa trước khi chạy

| TC ID | Vấn đề | Cần sửa |
|---|---|---|
| NEW-18 | Không đạt, bug Studio #7772 chưa có ticket Redmine | Raise Redmine → Dev fix → chạy lại. Còn fail thì không release |
| NEW-3 | Đã sửa trên Studio 09/12 (bỏ bạn có `confirm_count = 2`, C1). Kết quả Đạt trong file 04 là của bản cũ | Chạy lại. Tester chạy manual được bước 5 (công thức: bạn chặn / ẩn bị loại, bạn ngoài file được tính, bot B không đổi) trên staging. Bước 2–3 (dừng giữa file) cần Dev |
| NEW-1, NEW-2 | Bước "lưu request thật do trình duyệt gửi" và tiền điều kiện "không có Laravel cùng lấy yêu cầu" là bước dành cho runner tự động | Tester manual bỏ bước lưu request. Trên prd chạy NEW-21 trước để chốt job Java đang xử lý (I3) |
| NEW-10, NEW-17 | Các bước viết cho runner local ("đưa yêu cầu vào hàng đợi", đọc trace) | Manual: upload file qua 「CSV管理」, kiểm badge 「未読」 + `bots.count_user_unconfirm` / `last_time_count_user_confirm`. Phần trace / log bỏ qua dòng nhờ Dev |
| NEW-6, NEW-9, NEW-12 | Cần Dev chạy bản cũ, gây Exception, hoặc dựng DB 217k hội thoại trên local — tester không tự chạy manual được | Hẹn Dev chạy cùng, hoặc Leader chấp nhận kết quả Studio local (đều Đạt) |
| NEW-20 | Cần 1.003 bạn; riêng F1001, F1003 phải là tài khoản LINE thật để nhắn tin / chặn bot | Dựng trên staging: seed 1.000 bạn đã đọc + 3 tài khoản LINE thật |
