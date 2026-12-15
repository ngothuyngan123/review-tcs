<!-- generated: /pick-maincase 2026-12-14 (round 2) · pool: 04-tc-list.md (MCP LME TEST STUDIO — task_id=711, ticket 47617, 27 TC + 5 TC push từ §7: NEW-26 → NEW-30) + §7 05-review-report.md (4 TC chưa trên tool, Leader loại trừ khi sync 11/12) -->
# 06 — Main cases · #47617 Job import CSV chạy tiếp từ dòng đã xử lý khi restart

> **Round 2 (14/12) so với round 1 (`06-main-cases.md`, 11/12):** input không đổi — file 01 · 03 · 04 · 05 giữ nguyên từ 11/12, Studio task #711 cập nhật lần cuối 11/12, REQ-002 (lô 100) vẫn ghi "chưa được PO xác nhận". Chọn lại theo slot ra **đúng 12 main case như round 1**. Chỉ khác 3 chỗ: (1) dòng `Bộ TC` ghi rõ 4 TC §7 là TC Leader đã loại trừ; (2) cột `Môi trường chạy` của NEW-26 / NEW-28 / NEW-29 / NEW-30 ghi rõ là phạm vi ở report 05 §7, vì Studio đã gộp thành `all`; (3) cuối §3 đổi lý do không chọn 4 TC §7 thành "Leader loại trừ".

## 0. Tóm tắt

| Mục | Giá trị |
|---|---|
| Loại task | Fix bug + Spec change — lỗi memo 「CSV追加」 bị ghi trùng khi job restart, sửa bằng cách đổi hành vi restart: chạy tiếp từ `processed_row` thay vì nhập lại từ đầu file |
| Bộ TC | 36 TC (04-tc-list.md: 32 — 27 TC AI + 5 TC push từ §7 · §7 chưa trên tool: 4 — cả 4 Leader đã loại trừ khi sync 11/12 · 04-tc-write chưa push: 0) |
| Main case | 12 TC (33% bộ TC) · Bắt buộc sau release: 2 (NEW-30, NEW-29) |
| Kết quả hiện có của 12 main case | Đạt 7 (đều do AI chạy ở local) · chưa có kết luận 1 (NEW-25 skip) · chưa test 4 (NEW-26, NEW-28, NEW-29, NEW-30) |
| Điều kiện release | (1) Chạy DDL thêm cột `processed_row` **trước** khi deploy job. (2) PO / Leader chốt lưu tiến độ "theo lô 100" hay "mỗi dòng" (report 05 §5 I1): cả 7 main case đã Đạt đều chấm theo bản nháp "lô 100". (3) Ngay sau release chạy NEW-30 trước tiên: file đứng mãi ở 「作業中」 hoặc `processed_row` ≠ 4 → rollback job |
| Slot chưa có main case | 0 |
| Input thiếu | Studio `diffAvailable = false` → slot B2–B5 dựa trên file 03 + `dev_impact` dạng mô tả, không phải diff thật (I7) · chưa xác nhận prd đang chạy job Java hay Laravel `handle:import_csv` (I3) |
| Studio | Đã dùng task #711 (`dev_impact` + `requirements`, REQ-001 → REQ-011), đọc lại ngày 14/12: không đổi so với 11/12 |

> Số main case vượt mức gợi ý 20%. Đã rà lại, vẫn giữ vì mỗi case lấp 1 slot riêng (xem cột `Slot`). Các TC cùng rule nhưng không chọn được liệt kê ở cuối §3.

## 1. Main cases (12)

| # | TC ID | Slot | Tên case | Surface | Môi trường chạy | Sau release | Tiêu chí đạt | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| 1 | NEW-5 | B1, F1·REQ-001, F1·REQ-003, F3 (cũ → mới) | Ngắt job sau 150 dòng: bản cũ nhập lại từ đầu (365 memo); bản sửa chạy tiếp từ dòng 102, chỉ 50 khách có 2 memo (265 memo) | job | local | Không — cần chạy cả bản base và harness ngắt job | C1 BUG (memo trùng) + REQ-001/003 · C2 REG-RUN-001 Cao · C4 đếm memo theo từng khách · có đối chứng bản base | Đạt (AI, local). Phủ luôn REQ-004: chạy tiếp từ 102 chỉ đúng khi các lần đổi trạng thái không đè `processed_row`. ⚠️ oracle lô 100 chưa chốt (I1) |
| 2 | NEW-29 | B2 (trigger khác: deploy thật) | File đang chạy dở lúc deploy job thật → job khởi động lại thì chạy tiếp từ vị trí đã lưu, số bạn có 2 memo ≤ 100 | job, web | staging, prd (theo §7 report 05; Studio lưu `all`) | Bắt buộc — RULE-08 job; chạy ở lần deploy job kế tiếp | C1 G4 (dừng job theo quy trình deploy, không kill tay) · C2 REG-RUN-001 Cao · C4 log `#resume` + memo của F001–F250 · C5 prd | Chưa test. Lần deploy đưa fix lên prd thì `processed_row` = 0, nên case chỉ có ý nghĩa từ lần deploy job sau đó (I6). Trên prd chỉ dùng bot test nội bộ |
| 3 | NEW-3 | B3 (nhánh liền kề: file chưa chạy) | File đang chờ trong hàng đợi, chưa chạy dòng nào → sau restart nhập từ dòng đầu, đủ 3 khách, mỗi khách 1 memo | job | local | Không — cần dựng hàng đợi rồi khởi động lại job | C1 Dev handoff "IN_QUEUE chưa chạy → chạy từ dòng đầu" · C2 REG-RUN-001 Cao · C4 memo đủ 3 khách | Đạt (AI, local). Fail = file trong hàng đợi bị bỏ dòng, mất dữ liệu. ⚠️ I1 |
| 4 | NEW-30 | B4 (web upload + EP-11), F1·REQ-009 / 010 / 011, F3 (phần giữ nguyên), F6 (「稼働させない」), C6·web | Sau release, nhập CSV 3 dòng trên bot test → 「完了済」 trong 10 phút, 「インポート履歴」 trả `processed_row` = 4, mỗi bạn 1 memo, tag 友だち数 +3 | web, job | staging, prd (theo §7 report 05; Studio lưu `all`) | Bắt buộc — RULE-08 job + cột DB mới trên server | C1 D1 + REQ-010/011 · C2 ENV-003 Cao · C3 luồng nhập thường hay dùng nhất · C4 タグ管理 友だち数 + memo + response EP-11 HTTP 200 · C5 prd | Chưa test. Chạy đầu tiên ngay sau release. `processed_row` = 4 chứng minh cột đã có trên DB (G2) và đúng job Java bản mới đã xử lý (I3) |
| 5 | NEW-4 | B5, F4 (dữ liệu trước release) | Bản ghi đang chạy tạo trước bản sửa (`processed_row` = 0 sau DDL) → nhập lại từ dòng đầu, không bỏ sót dòng | job | local | Không — cần dựng bản ghi trước khi chạy DDL | C1 D1 / REQ-009 · C2 DATA-MIG-001 Cao · C4 memo theo khách | Đạt (AI, local). Đúng tình huống file đang 「作業中」 lúc deploy lần đầu (I6). ⚠️ I1 |
| 6 | NEW-6 | F1·REQ-008 | 2 file chạy xen kẽ → mỗi file lưu và chạy tiếp theo đúng tiến độ của mình, không lẫn sang file kia | job | local | Không — cần điều phối 2 worker | C1 REQ-008 · C2 CONC-001 Cao · C4 memo theo khách của từng file | Đạt (AI, local). Fail = file này bỏ qua hoặc nhập lại dòng theo tiến độ của file khác. ⚠️ I1 |
| 7 | NEW-7 | F1·REQ-007 (kết quả nhập sau chạy tiếp) | Chạy tiếp từ vị trí 3 → 2 dòng cuối vẫn vào đúng cột (2 dòng header được đọc lại); tag, friend info, memo, trạng thái khớp lượt chạy liền; đếm chưa đọc 1 lần cuối file | job | local | Không — cần dựng file đang chạy ở vị trí 3 | C1 T1 + REQ-007 · C2 DATA-COUNT-001 Cao · C4 tag / 友だち情報 / memo / số chưa đọc của từng khách | Đạt (AI, local). Số chưa đọc đếm 1 lần cuối file, kể cả khi chạy tiếp (Leader 11/12, report 05 C2). ⚠️ I1 |
| 8 | NEW-25 | F1·REQ-007 (action khi xử lý lại dòng), F6 (「稼働させる」), C6·line-friend | Dòng đã nhập nhưng chưa lưu tiến độ bị xử lý lại sau restart → không gửi lại action tag / friend info, mỗi user nhận đúng 1 tin | job, line-friend | local (manual, app LINE thật) | Không — cần ngắt cứng job | C1 REQ-007 · C2 MSG-001 Cao · C4 tin nhận trên app LINE thật | Chưa có kết luận (skip: phải xem tin trên app LINE). Quy tắc Leader 11/12: bạn đã có tag thì không chạy lại action, kể cả tag 「何度でも」; friend info chỉ chạy action khi giá trị đổi. C3 (`CONF-KHO`) là kho MT-13 cần sửa, TC đúng. ⚠️ I1 · sửa TC theo §4 |
| 9 | NEW-26 | F1·REQ-003 (vùng chạy lại: tag) | Ngắt cứng khi 4 dòng tag chưa lưu tiến độ → sau restart 友だち数 TA = 5, TB = 2, khớp danh sách bạn | job, web | dev, local, staging (theo §7 report 05; Studio lưu `all`) | Không — ngắt cứng job (kill -9) | C1 G1 (rủi ro của thiết kế lô 100) · C2 DATA-COUNT-001 Cao · C4 タグ管理 友だち数 + danh sách | Chưa test. Fail = mỗi lần restart làm lệch 友だち数 của tag (vd gỡ tag bị trừ 2 lần) |
| 10 | NEW-28 | F1·REQ-003 (vùng chạy lại: friend info) | Ngắt cứng khi 4 dòng friend info chưa lưu tiến độ → sau restart 回答人数 I1 = 5, I2 = 4, không bạn nào có 2 dòng | job, web | dev, local, staging (theo §7 report 05; Studio lưu `all`) | Không — ngắt cứng job (kill -9) | C1 G1 · C2 FRIEND-001 Cao · C4 回答人数 + 友だち詳細 | Chưa test. Khác NEW-26 ở luồng ghi: friend info ghi / xoá giá trị, tag gắn / gỡ |
| 11 | NEW-9 | F2 (sát ngưỡng lô 100) | Nhập file 1 / 99 / 100 / 101 / 200 / 215 dòng → đủ số dòng, mốc lưu đúng từng biên, vị trí cuối = số dòng + 1 | job | local | Không — NEW-30 đã kiểm `processed_row` trên prd | C1 REQ-002 · C2 FUNC-004 Cao | Đạt (AI, local). ⚠️ I1 — nếu chốt "mỗi dòng" thì toàn bộ chuỗi mốc lưu đổi |
| 12 | NEW-17 | F2 (nhánh lỗi ghi tiến độ) | Mọi lần ghi `processed_row` đều lỗi → cả 2 file vẫn nhập hết, mỗi file 1 cảnh báo Chatwork | job | local | Không — cần gây lỗi DB có kiểm soát | C1 REQ-005 · C2 JOB-001 Cao | Đạt (AI, local). Fail = bước ghi tiến độ mới thêm làm dừng cả file import. ⚠️ I1 |

## 2. Slot chưa có main case (0)

Không có.

## 3. Slot không áp dụng

| Slot | Lý do |
|---|---|
| B6 | Ticket "Improve nội bộ", Dev tự phát hiện: không có khách báo, không có bot / dữ liệu ca lỗi thật. Môi trường thật đã có ở NEW-29, NEW-30 |
| F5 | Task không đổi phân quyền. Bảng 「インポート履歴」 vẫn lọc theo `bot_id` (report 05 §2 đã loại `PERM-003`; NEW-24 đã kiểm) |
| F7 | Chỉ có 1 điểm vào: upload ở màn 「CSV管理」. App LME không có chức năng import (report 05 §2 đã loại `SYNC-APP-001`) |
| F8 | Task không thêm cờ bật / tắt. Cờ `ENABLE_HANDLE_IMPORT_CSV` (I3) được kiểm gián tiếp ở NEW-30 |

**TC có liên quan nhưng không chọn làm main case:**

| TC | Lý do không chọn |
|---|---|
| NEW-1, NEW-2 (REQ-004) | Đã phủ trong NEW-5 / NEW-6 / NEW-9: chạy tiếp đúng vị trí chỉ khi các lần đổi trạng thái không đè `processed_row` |
| NEW-22 (REQ-006) | Ngưỡng còn chờ Leader xác nhận. Chỉ xảy ra khi file đổi sau khi đã lưu tiến độ, hiếm; hậu quả là cảnh báo LOW |
| NEW-27 (badge 「未読」 ở vùng chạy lại) | Số chưa đọc được đếm lại toàn bộ 1 lần cuối file (Leader 11/12), NEW-7 đã kiểm |
| NEW-8 (file không có cột 「ステータスメッセージ」) | Hành vi của #47519, task này không đổi |
| NEW-10 → NEW-16, NEW-18 → NEW-21 | Biến thể biên / lỗi của cùng rule với NEW-5, NEW-9, NEW-17 |
| #51954, #51955, NEW-23, NEW-24 | Phần upload trên màn hình, DDL và EP-11 đã nằm trong NEW-30 chạy trên server |
| TC-JOB001-01 (chưa trên tool) | Leader loại trừ khi sync 11/12. Lỗi giữa file: hành vi giống bản base, expected còn chờ chốt (report 05 §8 #5) |
| TC-DATAMIG001-01 (chưa trên tool) | Leader loại trừ khi sync 11/12. Deploy job khi DB thiếu cột: xử lý bằng checklist release (chạy DDL trước). NEW-30 xác nhận cột đã có trên server |
| TC-CONC001-01 (chưa trên tool) | Leader loại trừ khi sync 11/12. 5 worker + 1 file chờ: rule tách tiến độ theo file đã có NEW-6 |
| TC-PERFLARGE001-01 (chưa trên tool) | Leader loại trừ khi sync 11/12. Đo thời gian chạy tiếp trên file lớn, không phải điều kiện release |

## 4. TC cần sửa trước khi chạy

| TC ID | Vấn đề | Cần sửa |
|---|---|---|
| NEW-25 | (1) Tiền đề chưa ghi tag dùng 「1度のみ」 hay 「何度でも」: nếu là 1度のみ thì "không chạy lại" là hiển nhiên, không kiểm được quy tắc. (2) Đang skip vì phải xem tin trên app LINE thật, nhưng vẫn để chạy tự động (report 05 §5 I5) | Ghi rõ tag đặt 「何度でも」; chuyển `exec_mode` = manual, chạy trên app LINE thật |
| NEW-3, NEW-4, NEW-5, NEW-6, NEW-7, NEW-9, NEW-17, NEW-25 | Expected chấm theo bản nháp "lưu theo lô 100", PO chưa xác nhận (I1) | PO / Leader chốt "lô 100" hay "mỗi dòng". Nếu chốt "mỗi dòng" → Dev sửa code, sửa expected trên Studio (`testcase_update`) rồi chạy lại |
| NEW-26, NEW-28 | Studio ghi `env_scope` = all, nhưng case có bước kill -9 job. Tiền đề "4 dòng chưa lưu tiến độ" cũng dựa trên lô 100 | Khi chạy chỉ dùng dev / local / staging. Nếu chốt "mỗi dòng" thì sửa expected bước 5 (`processed_row` sẽ là 5, không phải 0) |
| NEW-29 | Lần deploy đưa fix lên prd có `processed_row` = 0, nên case chỉ có ý nghĩa từ lần deploy job tiếp theo (I6). Cần dừng job theo đúng quy trình deploy | Hẹn lịch deploy / restart job với vận hành; staging có thể chạy bằng một lần deploy lại |
