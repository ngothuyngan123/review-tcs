<!-- source: Redmine REST API (redmine.melonglobal.net, project Lme id 96) quét 2026-12-10 — 1.001 ticket open (status_id=open) + cây con #45229 (parent_id=~45229, 505 ticket) + journal của #45229, T1–T21 và 104 ticket nội dung trong cây · Sheet "Lme - Schedule 2026" tab "Fix bug all" đọc 2026-12-10 (cột Status test staging / production). Lúc quét chỉ đọc. Cập nhật 10/12/2026: theo yêu cầu Leader đã chuyển 35 ticket nhóm A sang Closed và 56 bug QA Reject sang ApprovedReject (trừ #46081) trên Redmine (acc ai-lme-css, kèm note), không ghi Sheet. Đồng bộ lại trạng thái Redmine của 229 ticket trong report lúc 10/12/2026 ~12:00 (giờ VN); ~14:00 đọc lại Sheet "Fix bug all" và Closed thêm 50 ticket gốc có kết quả test production — xem mục 0.1. Cuối ngày 10/12: theo yêu cầu Leader đã Closed nốt 9 ticket gốc còn open của mục 1.1 (acc ai-lme-css, kèm note ghi kết quả Sheet lúc đóng). -->

# 18 — Ticket Redmine còn open thuộc sprint #45229 (đối chiếu nội dung) · 10/12/2026

Mục đích: sau release production 09/12/2026, biết ticket open nào **thuộc #45229** (theo cây con và theo nội dung đã sửa) để xét đóng.

Cách đối chiếu:
- **Theo cây**: ticket là con / cháu của #45229 trên Redmine.
- **Theo nội dung** (ticket ngoài cây): dò số ticket, route, controller, màn hình của 810 ticket open ngoài cây trong mô tả + ghi chú bàn giao của #45229, T1–T21 và 104 ticket nội dung. Chỉ xếp "đã sửa trong #45229" khi bàn giao Dev ghi rõ đúng lỗi đó.
- Trạng thái test production lấy từ Sheet "Fix bug all" (cột `Status test production`), không lấy từ Studio.

## 0. Tóm tắt

| Nhóm | Số ticket | Đề xuất |
|---|---|---|
| A. Ticket gốc trong 21 nhóm, Redmine Fix done, Sheet production = Test Done / Test done main case | 35 | **Đã Closed 10/12** (kèm note) |
| B1. Ticket gốc, Sheet production = Test logic round 1 | 7 | Chờ test production xong |
| B2. Ticket gốc, tester ghi "không verify được", production chưa có kết quả | 27 | Leader quyết: đóng theo kết quả staging hay chờ số liệu production (đa số là ticket hiệu năng T16–T20) |
| B3. Ticket gốc, production chưa có kết quả | 24 | Chưa đóng — chờ test production |
| C. Ticket gốc Reject / Feedback / Sheet lệch Redmine | 7 | Leader quyết từng ticket (mục 1.1) |
| J. Ticket gốc có phần job Java (#33315, #37991) | 2 | Đóng khi cả web + Java release-t12-2026 lên production |
| Bug QA con còn **Reject** | 57 | **Đã ApprovedReject cả 57 ngày 10/12** (56 qua ai-lme-css · #46081 do Ngô Thúy Ngần) |
| Bug QA con còn **New / Fix done** | 11 | Không đóng — 6 bug test production 09/12 còn mở |
| 21 task con T1–T21 + #45229 | 22 | Đóng sau khi ticket con của nhóm đã đóng |
| **Ngoài cây** — nội dung đã sửa trong #45229 | 6 | Đóng cùng #45229 sau khi chạy lại đúng TC gốc (mục 2) |
| **Ngoài cây** — có thể đã sửa một phần | 6 | Dev / Leader xác nhận (mục 3) |
| **Ngoài cây** — liên quan một phần, ticket có nhánh / release riêng | 16 | **Không** đóng theo #45229 (mục 4) |
| **Ngoài cây** — không phải nội dung #45229, nhưng code đã đi cùng bản build | 5 | Đóng theo ticket release riêng của nó (mục 5) |
| Ticket release mang code #45229 | 4 | Đóng khi xác nhận deploy production (mục 6) |
| **Quét list bug 7 tracker (222 ticket)** — đối chiếu nội dung | 22 liên quan | 8 ticket mới phát hiện: #43071 trùng lỗi đã sửa · #47561, #47545 lỗi sau release ở code #45229 · #47137 mâu thuẫn kết luận · #47173 cần Dev xác nhận · #41443, #42336, #45214 liên quan một phần (mục 8) |

Số liệu: Redmine open toàn dự án 1.001 · trong cây #45229 còn open 191 (+ chính #45229) = 102 ticket gốc + 21 task con + 68 bug QA · ngoài cây 810 — đối chiếu nội dung ra 37 ticket liên quan (mục 2 → 6), còn lại không thuộc #45229.

### 0.1. Đồng bộ trạng thái Redmine — 10/12/2026 ~12:00 (giờ VN)

Đọc lại trạng thái 229 ticket trong report; cột `Redmine` ở các mục đã cập nhật theo trạng thái mới.

| Mục | Còn open / tổng |
|---|---|
| 1.1 Ticket gốc | 0 / 102 (94 đóng qua ai-lme-css + 8 do người khác) — 9 ticket cuối Closed nốt cuối ngày 10/12 |
| 1.2 Bug QA New / Fix done | 3 / 11 (#47541 nay là Reject) |
| 1.3 Bug QA Reject | 0 / 57 |
| 1.4 Task con + #45229 | 22 / 22 |
| 2 · 3 · 4 Ngoài cây | 6 / 6 · 6 / 6 · 16 / 16 |
| 5 Code đi cùng build | 4 / 5 |
| 6 Ticket release | 4 / 4 |

Ticket do **người khác** đổi trạng thái sau lúc quét (ngoài 91 ticket đổi qua ai-lme-css):

| Ticket | Mục | Trước → Nay | Người đổi | Lúc | Ghi chú |
|---|---|---|---|---|---|
| #45152 | 1.1 T2 | Reject → Closed | TuDV | 10/12 11:42 | Report đề xuất "Leader quyết" — Sheet ghi còn 2 bug (màn 2FA khi login MCP, route /admin/setting chưa tắt); Closed thay vì ApprovedReject |
| #45157 | 1.1 T2 | Reject → Closed | TuDV | 10/12 11:42 | Report đề xuất duyệt Reject; Closed thay vì ApprovedReject |
| #45153 | 1.1 T3 | Fix done → Closed | TuDV | 10/12 11:41 | Sheet chưa có kết quả test production |
| #45166 | 1.1 T3 | Fix done → Closed | TuDV | 10/12 11:44 | Sheet chưa có kết quả test production |
| #37991 | 1.1 T7 | Fix done → Closed | TuDV | 10/12 11:40 | Có phần job Java ở release-t12-2026 (#47473 vẫn Fix done); Sheet production = Test logic round 1 |
| #44673 | 1.1 T11 | Reject → ApprovedReject | TuDV | 10/12 11:39 | Khớp đề xuất |
| #40166 | 1.2 | New → Closed | Ngọc Ánh | 10/12 11:05 | |
| #40169 | 1.2 | New → Closed | Ngọc Ánh | 10/12 11:09 | |
| #46538 | 1.2 | New → Closed | Đoàn Thị Bích Hảo | 10/12 10:50 | Verify trên staging 10/12: đã insert bản ghi mobile notify + push |
| #46963 | 1.2 | Fix done → Closed | Quỳnh Trang Nguyễn | 10/12 11:09 | |
| #47500 | 1.2 | New → Closed | Kim Cúc | 10/12 10:23 | |
| #47537 | 1.2 | New → Closed | AI Auto test Lme | 10/12 09:43 | Studio: bug #7781 pass khi re-test trên prd (lượt #9365) |
| #47538 | 1.2 | New → Closed | AI Auto test Lme | 10/12 10:35 | Studio: bug #7785 pass khi re-test trên prd (lượt #9365) |
| #47539 | 1.2 | New → Closed | AI Auto test Lme | 10/12 11:42 | Studio: bug #7791 pass khi re-test trên prd (lượt #9380) |
| #47541 | 1.2 | New → Reject | AI Auto test Lme | 10/12 10:13 | CucDTK reject trên Studio (bug #7806): PDF hiện text nút 「PDFをひらく」 — chờ Leader duyệt |
| #46081 | 1.3 | Reject → ApprovedReject | Ngô Thúy Ngần | 10/12 11:16 | ThanhNTP xác nhận reject đúng |
| #45935 | 5 | Fix done → Closed | TuDV | 10/12 11:44 | |
| #43558 | 1.1 T6 | Fix done → Closed | Ngô Thúy Ngần | 10/12 13:33 | Tái hiện lại không phải bug, A Tư xác nhận đã fix |
| #41706 | 1.1 T10 | Fix done → Closed | Ngô Thúy Ngần | 10/12 13:33 | Tái hiện lại không phải bug, A Tư xác nhận đã fix |

**Đợt 2 — ~14:00 10/12:** đọc lại Sheet "Fix bug all" (70 dòng đổi trạng thái so với sáng, chủ yếu cột production) → Closed thêm **50 ticket gốc** có `Test production` = Test Done / Test done main case (48 Fix done + 2 Feedback #37956, #38931), note giống nhóm A. Bug ghi ở cột bug của Sheet (#46374, #46368, #46236, #46269) đều đã Closed. Lưu ý: #33315 có phần job Java ở release-t12-2026 — #47473 lúc đóng vẫn Fix done.

**Đợt 3 — cuối ngày 10/12:** Leader yêu cầu Closed nốt 9 ticket gốc còn open → đã Closed cả 9 (Fix done - Đợi test → Closed, acc ai-lme-css). Note mỗi ticket: 「Đóng theo yêu cầu Leader sau release production 09/12/2026 (sprint #45229). Sheet "Fix bug all" lúc đóng: staging = … · production = ….」 Mục 1.1 không còn ticket gốc open (✅ trước số ticket ở các bảng = đang Closed / ApprovedReject trên Redmine).

| Ticket | T | Sheet staging / production lúc đóng | Ghi chú |
|---|---|---|---|
| ✅ #43559 | T11 | Test logic round 1 / Test logic round 1 | Bug staging #47045 đã Closed |
| ✅ #44898 | T11 | Test Done / Test logic round 1 | Production chưa test xong |
| ✅ #41152 · #43194 · #44641 | T20 | Test done main case / Test logic round 1 | Production chưa test xong |
| ✅ #41625 | T20 | Test Done / Test logic round 1 | Production chưa test xong |
| ✅ #41718 | T15 | Test done main case / — | Production chưa có kết quả (dev không có proxysql) |
| ✅ #41711 | T18 | Test Done / Test done main case | Tester ghi "không verify được" |
| ✅ #42533 | T18 | — / Test Done | Tester ghi "không verify được" |

## 1. Ticket trong cây #45229 còn open

### 1.1. Ticket gốc của 21 nhóm (lúc quét 102 / 104 còn open · cuối ngày 10/12: đã Closed hết)

2 ticket đã Closed: #43708 (T3, đã fix trước sprint) và #43566 (T6). **35 ticket nhóm A đã Closed ngày 10/12/2026** (Leader yêu cầu), mỗi ticket kèm note: 「Đóng sau release production 09/12/2026 (sprint #45229). Kết quả test production trên Sheet "Fix bug all": Test Done / Test done main case.」 Cột `Test staging` / `Test production` lấy nguyên văn từ Sheet (đọc lại ~14:00 10/12); `—` = Sheet để trống.

| T | Ticket | Nội dung | Redmine | Tester | Test staging | Test production | Đề xuất |
|---|---|---|---|---|---|---|---|
| T1 | ✅ #44081 | Link reset password từ app mobile chưa tính reset_token_expired | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T1 | ✅ #44098 | Màn đặt lại mật khẩu v3 (/reset-password) — Link hết hạn trong lúc đa… | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T1 | ✅ #45150 | [Security] T01 · Đăng nhập web & 2FA (8 lỗi: 3 Critical, 1 High, 3 Me… | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T1 | ✅ #45156 | [Security] T07 · Tài khoản: đổi email, reset mật khẩu, kích hoạt (4 l… | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T1 | ✅ #45163 | [Security] T14 · [Hạ tầng] Session, CSRF, logout & header bảo mật (3 … | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T1 | ✅ #45167 | [Security] T19 · Login as user (impersonation) (1 lỗi: 1 High) | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T2 | ✅ #45152 | [Security] T03 · Mobile app (login, JWT, API mobile, web mobile) (4 l… | Closed 10/12 | PhapBT | Test Done | Test Done | **Đã Closed 10/12** |
| T2 | ✅ #45157 | [Security] T08 · MCP OAuth (4 lỗi: 2 Critical, 1 High, 1 Low) | Closed 10/12 | PhapBT | Reject | Reject | **Đã Closed 10/12** |
| T3 | ✅ #45153 | [Security] T04 · [Hạ tầng] Route public / debug / thiếu middleware (5… | Closed 10/12 | NganNT | Test done main case | Test done main case | **Đã Closed 10/12** |
| T3 | ✅ #45161 | [Security] T12 · API nội bộ (KEY_CERTIFICATION_API) (2 lỗi: 1 Critica… | Closed 10/12 | NganNT | Test done main case | Test Done | **Đã Closed 10/12** |
| T3 | ✅ #45166 | [Security] T17 · Log & secret (3 lỗi: 1 High, 2 Medium) | Closed 10/12 | NganNT | Test done main case | Test Done | **Đã Closed 10/12** |
| T4 | ✅ #40979 | [Triển khai ngang][Bảo mật] Thiếu kiểm tra bot_id ở rename/moveItem/s… | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T4 | ✅ #45159 | [Security] T10 · Admin: quản lý tài khoản, nhân viên & phân quyền (3 … | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T4 | ✅ #45162 | [Security] T13 · Chat & tin nhắn (2 lỗi: 2 High) | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T5 | ✅ #44620 | Security chặn link media friend upload form => hiện tại upload form t… | Closed 10/12 | CucDTK | Test Done | Test Done | **Đã Closed 10/12** |
| T5 | ✅ #45164 | [Security] T15 · Upload & tải file (5 lỗi: 5 High) | Closed 10/12 | CucDTK | Test Done | Test Done | **Đã Closed 10/12** |
| T6 | ✅ #43558 | [lme][mysql8] lỗi "Conversion from collation utf8mb4_unicode_ci into … | Closed 10/12 | LoanTT | Reject | Reject | **Đã Closed 10/12** |
| T6 | ✅ #45155 | [Security] T06 · Form trả lời (回答フォーム) (3 lỗi: 3 Critical) | Closed 10/12 | LoanTT | Test Done | Test done main case | **Đã Closed 10/12** |
| T7 | ✅ #37991 | [Detail friend][Tag] Tag limit chưa ghi lại lịch sử | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T7 | ✅ #41783 | Màn list friend được gắn friend info case xóa và export csv check all… | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T7 | ✅ #44842 | [Manual] 国内住所: không thể sửa 5 trường mặc định thất bại | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T7 | ✅ #45151 | [Security] T02 · Bộ lọc friend (filter engine) & export CSV (4 lỗi: 1… | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T7 | ✅ #45160 | [Security] T11 · Danh sách friend & My page friend (2 lỗi: 2 Critical) | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T8 | ✅ #41127 | [Bill tiền tool] TỔNG HỢP: Luồng hợp đồng bỏ sót trạng thái chờ chuyể… | Closed 10/12 | ThanhNTP | Test Done | Test done main case | **Đã Closed 10/12** |
| T8 | ✅ #44580 | [My page] Mua slot mới (chưa add bot) cũng đang lưu lịch sử thành liê… | Closed 10/12 | ThanhNTP | Test Done | Test done main case | **Đã Closed 10/12** |
| T8 | ✅ #45158 | [Security] T09 · Thanh toán & hợp đồng (3 lỗi: 2 Critical, 1 High) | Closed 10/12 | ThanhNTP | Test Done | Test done main case | **Đã Closed 10/12** |
| T9 | ✅ #43556 | [lme][CalendarSalon] watchEventGoogleCalendar lỗi "Illegal string off… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T9 | ✅ #43557 | [lme][CalendarSalon] updateStatusBooking lỗi "Undefined offset: 0" ->… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T9 | ✅ #43565 | [lme][salon] Lỗi Undefined offset: 0 khi cập nhật trạng thái booking … | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T9 | ✅ #45154 | [Security] T05 · Booking / Calendar (Google Calendar, LIFF booking) (… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T10 | ✅ #40822 | [Salon][Friend] Khi có quá nhiều data, icon loading ra MH tuần/ tháng… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T10 | ✅ #41698 | [Salon][Lesson] Action ở màn Preview đang hiển thị sai | Closed 10/12 | ThanhNTP | Test Done | Test done main case | **Đã Closed 10/12** |
| T10 | ✅ #41706 | [Salon] 6 lệch ở luồng khung đặt lịch (2 chào khung không ai phục vụ … | Closed 10/12 | QuyenD | Reject | Reject | **Đã Closed 10/12** |
| T10 | ✅ #43567 | [lme][event booking] Lỗi JS slot.newPlans undefined trên LIFF đặt lịc… | Closed 10/12 | ThanhNTP | Test Done | Test done main case | **Đã Closed 10/12** |
| T10 | ✅ #44689 | [Event_App] Course không có booking nào nhưng lại hiển thị là 1 | Closed 10/12 | ThanhNTP | Test Done | Test done main case | **Đã Closed 10/12** |
| T10 | ✅ #44795 | [Salon][Admin][Tuần/ Tháng] ngày chưa tới 受付開始 báo 「予約受付の締切を過ぎています」 | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T10 | ✅ #44897 | [Lesson] Nhập CSV khung tiếp nhận bài học và ca làm salon: Shift_JIS … | Closed 10/12 | ThanhNTP | Test Done | Test Done | **Đã Closed 10/12** |
| T11 | ✅ #43559 | [lme][Affiliate] insertNotifyAff lỗi "Column 'bot_id' cannot be null"… | Closed 10/12 | CucDTK | Test logic round 1 | Test logic round 1 | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T11 | ✅ #44673 | [ASP_Quản lý_Tab Hoa hồng] Hoa hồng của event booking nhưng hiển thị … | ApprovedReject 10/12 | CucDTK | Reject | Reject | **Đã ApprovedReject 10/12** |
| T11 | ✅ #44685 | [ASP_Tab 共通設定] Click btn ページプレビュー ko có phản ứng | Closed 10/12 | CucDTK | Test Done | Test Done | **Đã Closed 10/12** |
| T11 | ✅ #44757 | [Affiliate] User đăng ký affiliate, đang đứng ở bot staff, nhấn save … | Closed 10/12 | CucDTK | Test Done | Test Done | **Đã Closed 10/12** |
| T11 | ✅ #44898 | [ASP][Setting điều kiện] Click Back bị ra mh 404 | Closed 10/12 | CucDTK | Test Done | Test logic round 1 | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T11 | ✅ #45165 | [Security] T16 · Affiliate / ASP (2 lỗi: 1 High, 1 Medium) | Closed 10/12 | CucDTK | Test Done | Test Done | **Đã Closed 10/12** |
| T12 | ✅ #45168 | [Security] T21 · Trang báo cáo (Site script / Conversion / Cross anal… | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T12 | ✅ #45169 | [Security] T22 · Escape dữ liệu operator trong Blade/JS (hardening) (… | Closed 10/12 | TrangNQ | Test done main case | Test done main case | **Đã Closed 10/12** |
| T13 | ✅ #33315 | [Action kết bạn] Case setting cả message text riêng thì tin nhắn hiển… | Closed 10/12 | TrangNQ | Test done main case | Test done main case | **Đã Closed 10/12** |
| T13 | ✅ #41126 | [Chat 1:1][Modal action] TỔNG HỢP: Lưu tag thất bại im lặng - mất mạn… | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T13 | ✅ #41192 | [Template] Gửi send test audio cho Line friend hiển thị lỗi The reque… | Closed 10/12 | TrangNQ | Test done main case | Test done main case | **Đã Closed 10/12** |
| T13 | ✅ #42241 | Khi send message call api lỗi message' => 'Internal Server Error' => … | Closed 10/12 | TrangNQ | Test done main case | Test done main case | **Đã Closed 10/12** |
| T13 | ✅ #43555 | [lme][Action] saveAction lỗi "Undefined index: filters" -> không lưu … | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T13 | ✅ #44617 | [talk-list] Khi tích chọn checkbox 返信を含める thì không hiển thị list talk | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T13 | ✅ #44649 | [Chat 11] Reply tin nhắn - Hiển thị avatar ở tin nhắn gốc chưa đúng | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T13 | ✅ #45174 | [Trigger chat 1:1] Vào xem detail trigger của send all thì không hiển… | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T14 | ✅ #36612 | Kiểm tra lại toàn bộ các logic xử lý disable button khi chưa nhập đủ … | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T14 | ✅ #37947 | [admin/home] + [header]: Có một số button mở ra màn hình mới nhưng đa… | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T14 | ✅ #37956 | [Đăng ký user] Một số user đăng ký bị lưu path_intro là inarticle3 | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T14 | ✅ #38931 | Allowed memory size of # bytes exhausted (tried to allocate # bytes)/… | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T14 | ✅ #41219 | [Qr Landing] Down load csv ở màn list không hiển thị data trong csv | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T14 | ✅ #43554 | [lme][Bot] step2CheckFriend lỗi 500 "Trying to get property 'admin_id… | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |
| T15 | ✅ #41529 | Allowed memory size of # bytes exhausted (tried to allocate # bytes)/… | Closed 10/12 | NganNT | Test done main case | Test done main case | **Đã Closed 10/12** |
| T15 | ✅ #41717 | Maximum execution time of # seconds exceeded/var/www/html/lme_shorten… | Closed 10/12 | NganNT | Test done main case | Test done main case | **Đã Closed 10/12** |
| T15 | ✅ #41718 | Packets out of order. Expected # received #. Packet size= ? (SQL:../v… | Closed 10/12 | NganNT | Test done main case | — | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T15 | ✅ #42266 | SQLSTATE: Serialization failure: # Deadlock found when trying to get … | Closed 10/12 | NganNT | Test done main case | Test Done | **Đã Closed 10/12** |
| T15 | ✅ #45186 | Undefined index: filterFriendOrAnd/var/www/html/sns-line/app/Services… | Closed 10/12 | NganNT | Test done main case | Test Done | **Đã Closed 10/12** |
| T16 | ✅ #41345 | GET /ajax/mobile/calendar-salon/get-list-time-booking chậm max 20s (1… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #41469 | POST /ajax/calendar-salon/action/google-sync/delete chậm max 464s (3 … | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #41491 | POST /basic/calendar-salon/api/course/{id}/check-booking-cancel chậm … | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #41504 | GET /basic/calendar-salon/{id}/booking-staff chậm max 26s (11 lần/24h) | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #41524 | POST /ajax/mobile/calendar-salon/calendar-cancel-booking chậm max 13s… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #41712 | POST /ajax/mobile/calendar-salon/create-order chậm max 151s (54 lần/2… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #41755 | POST /api/mobile/notify/get-detail-notify-salon chậm max 60s (6 lần/2… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #42270 | POST /ajax/calendar-cancel-booking chậm max 114s (9 lần/24h) | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #42535 | POST /basic/calendar-salon/api/staff/{id}/delete chậm max 150s (3 lần… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #42595 | POST /basic/calendar-salon/{id}/delete-course-menu chậm max 51s (1 lầ… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #42825 | POST /api/mobile/calendar-lesson/get-list-booking-lesson-by-tab chậm … | Closed 10/12 | ThanhNTP | Test Done | Test done main case | **Đã Closed 10/12** |
| T16 | ✅ #44642 | POST /api/mobile/calendar-salon/create-booking chậm max 11s (13 lần/2… | Closed 10/12 | QuyenD | Test Done | Test done main case | **Đã Closed 10/12** |
| T17 | ✅ #41236 | POST /ajax/get-talk-list-v2 chậm max 300s (18 lần/24h) | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T17 | ✅ #41656 | POST /ajax/download-file-chat11 chậm max 60s (6 lần/24h) | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T17 | ✅ #42269 | POST /ajax/template-v2/save-template chậm max 83s (21 lần/24h) | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T17 | ✅ #42532 | POST /basic/send-template-v2 chậm max 63s (7 lần/24h) | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T17 | ✅ #42863 | POST /ajax/save-data-detail-auto-reply chậm max 22s (1 lần/24h) | Closed 10/12 | TrangNQ | Test Done | Test done main case | **Đã Closed 10/12** |
| T18 | ✅ #41516 | POST /ajax/save-add-tag-in-modal-action chậm max 22s (1 lần/24h) | Closed 10/12 | LoanTT | Test Done | Test Done | **Đã Closed 10/12** |
| T18 | ✅ #41554 | POST /ajax/get-list-group-tag chậm max 32s (11 lần/24h) | Closed 10/12 | LoanTT | Test Done | Test Done | **Đã Closed 10/12** |
| T18 | ✅ #41711 | POST /ajax/get-filter-number-broadcast chậm max 34s (10 lần/24h) | Closed 10/12 | LoanTT | Test Done | Test done main case | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T18 | ✅ #42533 | POST /ajax/copy-formanswer chậm max 18s (2 lần/24h) | Closed 10/12 | LoanTT | — | Test Done | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T18 | ✅ #42534 | GET /basic/rich-menu/filter-friend/{id} chậm max 24s (6 lần/24h) | Closed 10/12 | LoanTT | Test Done | Test Done | **Đã Closed 10/12** |
| T18 | ✅ #42862 | POST /ajax/save-tag chậm max 7s (16 lần/24h) | Closed 10/12 | LoanTT | Test Done | Test Done | **Đã Closed 10/12** |
| T18 | ✅ #43380 | GET /basic/form-answer/edit/{id} chậm max 16s (50 lần/24h) | Closed 10/12 | LoanTT | Test Done | Test Done | **Đã Closed 10/12** |
| T19 | ✅ #41502 | GET /basic/cross-analysis/result-cross/{id} chậm max 53s (9 lần/24h) | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T19 | ✅ #41505 | POST /basic/getDataCrossReset chậm max 22s (6 lần/24h) | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T19 | ✅ #41506 | POST /ajax/get-data-chart-overview chậm max 18s (3 lần/24h) | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T19 | ✅ #41509 | POST /admin/payment-daily/statistic chậm max 15s (7 lần/24h) | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T19 | ✅ #41515 | POST /basic/initDataCross chậm max 8s (12 lần/24h) | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T19 | ✅ #41710 | POST /admin/ajax-daily-standard-and-pro chậm max 35s (3 lần/24h) | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T19 | ✅ #41761 | POST /basic/analysis/initAnalysis chậm max 34s (1 lần/24h) | Closed 10/12 | HaoDTB | Test Done | Test done main case | **Đã Closed 10/12** |
| T20 | ✅ #41152 | POST /ajax/point-settings/get-data-contract chậm max 49s (3 lần/24h) | Closed 10/12 | CucDTK | Test done main case | Test logic round 1 | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T20 | ✅ #41309 | POST /liff-access chậm max 159s (21 lần/24h) | Closed 10/12 | CucDTK | Test Done | Test done main case | **Đã Closed 10/12** |
| T20 | ✅ #41625 | POST /register_v2 chậm max 95s (1 lần/24h) | Closed 10/12 | CucDTK | Test Done | Test logic round 1 | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T20 | ✅ #42838 | POST /univapay/get-callback-webhook chậm max 311s (1 lần/24h) | Closed 10/12 | CucDTK | Test Done | Test Done | **Đã Closed 10/12** |
| T20 | ✅ #43194 | GET /ajax/get-setting-role-access chậm max 6s (39 lần/24h) | Closed 10/12 | CucDTK | Test done main case | Test logic round 1 | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T20 | ✅ #44641 | POST /ajax/get-metadata-url-all chậm max 20s (15 lần/24h) | Closed 10/12 | CucDTK | Test done main case | Test logic round 1 | **Đã Closed 10/12** (Leader yêu cầu đóng nốt) |
| T21 | ✅ #45230 | [PHP Web] Lỗi production sau khi lên Laravel 13 / PHP 8.5 (B1–B11): a… | Closed 10/12 | AnhPTN | Test Done | Test done main case | **Đã Closed 10/12** |

### 1.2. Bug QA con còn New / Fix done (11) — đồng bộ 10/12: 8 đã Closed, #47541 Reject, còn 2

6 bug `Bug tester production` tạo ngày 09/12 là lỗi test production sau release; cần xử lý trước khi đóng nhóm tương ứng (T3, T4, T7, T16 và 2 bug chưa map nhóm).

| Ticket | Tracker | Redmine | Nhóm | Ngày tạo | Assignee | Nội dung |
|---|---|---|---|---|---|---|
| ✅ #40166 | Bug Tester | Closed 10/12 | T13 | 25/08 | Tuấn Anh Trần | Mất mạng khi lưu tag trong popup modal action: màn hình phải báo lỗi, không im lặng |
| ✅ #40169 | Bug Tester | Closed 10/12 | T13 | 25/08 | Tuấn Anh Trần | Session hết hạn khi lưu tag trong popup modal action: phải báo lỗi hoặc đưa về đăng nhập, khôn… |
| ✅ #46538 | Bug Tester | Closed 10/12 | — | 22/11 | Do Van Tu TuDV | [Notify setting] [イベント予約] Không insert bản ghi vào bảng mobile notify khi thực hiện yêu cầu th… |
| ✅ #46963 | Bug Tester | Closed 10/12 | — | 30/11 | Thinh Nguyen | Check trên mobile |
| ✅ #47500 | Bug Tester | Closed 10/12 | — | 09/12 | Do Van Tu TuDV | [Image rich menu] Chọn 2 image rich menu nhưng down load zip về giải nén chỉ ra 1 image |
| ✅ #47537 | Bug tester production | Closed 10/12 | T16 | 09/12 | — | Lịch salon đổi trạng thái khung sau khi chuyển ngày rồi quay lại |
| ✅ #47538 | Bug tester production | Closed 10/12 | T3 | 09/12 | — | Không hủy được đơn kiểm thử từ chi tiết lịch sử đơn hàng |
| ✅ #47539 | Bug tester production | Closed 10/12 | T7 | 09/12 | — | 4 testcase chưa chấm được — AI nghi: Quyền 副管理人 của tài khoản staff trên bot221947 bị một luồn… |
| #47540 | Bug tester production | New | — | 09/12 | — | メッセージ配信 プレビュー: tin text chứa 「A&amp;B」 hiển thị thành 「A&B」 |
| #47541 | Bug tester production | Reject | — | 09/12 | — | 回答状況: câu trả lời loại ファイル (PDF, PNG) hiển thị trống, không có nút ダウンロード/ảnh |
| #47542 | Bug tester production | New | T4 | 09/12 | — | Staff vẫn tạo được thư mục tag sau khi bị tắt quyền quản lý tag |

### 1.3. Bug QA con đang Reject (57) — đã ApprovedReject cả 57 ngày 10/12

Trạng thái `Reject` trên Redmine vẫn tính là open. Leader duyệt thì chuyển `ApprovedReject` (trạng thái đóng). Cột `Nhóm` suy từ TC Studio của bug; `—` = chưa map được. `Lý do reject` lấy từ ghi chú lúc chuyển Reject trên Redmine (viết gọn lại). `(AI)` = AI của Test Studio reject (leader-ai / claude-qa) — 18 bug, căn cứ phần lớn là quyết định của Tu (F-59, F-62, thẻ #178 / #194 / #201 / #208) hoặc thẻ 59 → nên soát trước khi duyệt.

| Ticket | Tracker | Nhóm | Ngày tạo | Nội dung | Người reject | Lý do reject | Leader duyệt |
|---|---|---|---|---|---|---|---|
| ✅ #45360 | Bug Tester | T2 | 06/11 | Đổi mật khẩu ở マイページ chưa vô hiệu hoá token đăng nhập mobile cũ | leader-ai (AI) | F-59 (Tu 22/11, thẻ #201): đổi mật khẩu ở マイページ không đăng xuất thiết bị khác → token cũ còn dùng là đúng; TC 38509 lỗi thời | ApprovedReject 10/12 |
| ✅ #45395 | Bug Tester | T8 | 06/11 | Webhook store bỏ qua Authorization khi đã cấu hình token | leader-ai (AI) | Thẻ 59: UNIVAPAY_WEBHOOK_AUTH_TOKEN là token hệ thống; webhook store xác minh charge qua API theo key store → không phải bug | ApprovedReject 10/12 |
| ✅ #45396 | Bug Tester | T2 | 06/11 | API mobile: JWT legacy thiếu claim vẫn dùng sau đổi mật khẩu | leader-ai (AI) | F-59 (Tu 22/11, thẻ #201): đổi mật khẩu khi đang đăng nhập không thu hồi JWT app cũ; TC 38508 lỗi thời | ApprovedReject 10/12 |
| ✅ #45407 | Bug Tester | T3 | 06/11 | push-notify không xác thực người gọi, khách vẫn ghi thông báo cho bot | leader-ai (AI) | Thẻ #194 (Tu 22/11): PUSH_NOTIFY_ALLOWED_IPS rỗng thì nhận mọi người gọi như cũ; TC 39110 lỗi thời | ApprovedReject 10/12 |
| ✅ #45409 | Bug Tester | T15 | 06/11 | API khung giờ salon: khoảng1năm/10năm gây500 timeout30giây | quyend | Lượt r-8932 (04/12) AI chạy đạt | ApprovedReject 10/12 |
| ✅ #45420 | Bug Tester | — | 07/11 | Lịch đặt đời cũ: URL 予約履歴 mở 受付停止, không hiện lịch sử dù API có booking | leader-ai (AI) | Thẻ 59: lịch đặt cũ — base ép tab lịch sử về tab đang mở, nút lịch sử đã tắt → URL 予約履歴 không phải luồng được hỗ trợ | ApprovedReject 10/12 |
| ✅ #45425 | Bug Tester | — | 07/11 | 管理画面トップ: popup quảng cáo (ポップアップ設定) đang hiệu lực nhưng /admin/home không hiển thị | leader-ai (AI) | Thẻ 59: menu ポップアップ設定 đã ẩn → không yêu cầu popup quảng cáo hiện ở /admin/home | ApprovedReject 10/12 |
| ✅ #45429 | Bug Tester | — | 07/11 | 機能紹介設定: lưu テキスト xong, màn ログイン (/login-v2) không hiển thị nội dung giới thiệu | leader-ai (AI) | Thẻ 59: login-v2 không có khối giới thiệu của 機能紹介設定 → không phải bug | ApprovedReject 10/12 |
| ✅ #45544 | Bug Tester | T6 | 07/11 | チャット 友だち情報: lưu メールアドレス/電話番号 có emoji ⇒ HTTP 500 SQLSTATE 3988 (line_user utf8mb3, migration bỏ qua… | leader-ai (AI) | S-7 (Tu 22/11, thẻ #178): emoji ở cột utf8mb3 lưu thành 「?」, không còn 500 → đúng hành vi mới; TC 38317 sửa theo | ApprovedReject 10/12 |
| ✅ #45551 | Bug Tester | — | 07/11 | グループチャット: menu 「…」 mất 「非表示」 (regression #45460, commit b0339035ac) | claude-qa (AI) | Ở base, mục 「非表示」 của グループチャット chưa từng hoạt động (chat_group.js không có hideFriend) → Dev bỏ mục này là đúng | ApprovedReject 10/12 |
| ✅ #45591 | Bug Tester | T13 | 08/11 | routes/api.php: POST /api/mobile/chat/send-message-text/send-template-chat/send-media-chat khai trù… | claude-qa (AI) | Đúng thiết kế (PM 09/11): 3 route send-* chỉ dành cho job/MCP (api-job-auth); token app gọi → 401 là đúng | ApprovedReject 10/12 |
| ✅ #45599 | Bug Tester | — | 09/11 | Chat web mobile (/login-mobile → chat 1:1): gửi tin chữ luôn báo 「送信エラーです。確認してください。」, tin không gửi… | Bùi Pháp | Web mobile cũ đã tắt ở #45935 (/login-mobile, /v2/*, /chat-mobile) → ngoài phạm vi test | ApprovedReject 10/12 |
| ✅ #45698 | Bug Tester | T12 | 10/11 | Form settings: mở cài đặt thì danh sách tag rỗng do request bị từ chối | trangnq | Route cũ | ApprovedReject 10/12 |
| ✅ #45830 | Bug Tester | T16 | 12/11 | Salon: hủy booking dọn nhắc lịch khi phân bổ nhân viên còn đang xử lý | quyend | Remind chỉ tạo sau khi phân bổ nhân viên xong → huỷ booking khi chưa phân bổ thì không có remind là đúng; đã sửa TC | ApprovedReject 10/12 |
| ✅ #46008 | Bug Tester | T6 | 16/11 | Kết quả form: thiếu tên PDF gốc ở các màn kết quả và panel chat | Tran Loan | File tải lên được đổi tên là đúng expected; đã sửa expected TC | ApprovedReject 10/12 |
| ✅ #46081 | Bug Tester | T20 | 16/11 | Màn hợp đồng thiếu nhãn 従量課金 theo số bạn của bot vượt ngưỡng | hainn | F-48: nhãn 従量課金 chỉ hiện khi max_friend_plan = 2 hoặc 3; base cũng vậy → không phải bug | ApprovedReject 10/12 |
| ✅ #46100 | Bug Tester | — | 17/11 | [Manual] Đổi mật khẩu ở アカウント設定 vẫn dùng được token cũ trên mcp | Bùi Pháp | Đổi mật khẩu giữ nguyên kết nối MCP; chỉ đặt lại mật khẩu (reset) mới đăng xuất | ApprovedReject 10/12 |
| ✅ #46107 | Bug Tester | — | 17/11 | [Manual] Không hiển thị màn nhập mã 2FA trên MCP khi user bật xác thực | phapbt | MCP chưa làm 2FA | ApprovedReject 10/12 |
| ✅ #46125 | Bug Tester | — | 17/11 | [Manual] Không hiển thị màn xác thực mã 2FA trên mobile khi bật xác thực | Bùi Pháp | Không làm 2FA cho app mobile (Dev: hoãn có chủ ý ở #45152, app chưa có màn nhập mã) | ApprovedReject 10/12 |
| ✅ #46147 | Bug Tester | — | 17/11 | [Manual] Sai mật khẩu liên tiếp vượt ngưỡng ⇒ bị chặn kể cả khi nhập đúng, hết thời gian khoá thì đ… | anhptn | Revert về spec cũ: không áp ngưỡng khoá khi sai mật khẩu nhiều lần | ApprovedReject 10/12 |
| ✅ #46240 | Bug Tester | T13 | 18/11 | Chat 1:1: tin kết bạn (友だち追加時設定) không có 「詳細情報」 vì job không ghi action_from | trangnq | Test lại trên staging đạt | ApprovedReject 10/12 |
| ✅ #46249 | Bug Tester | T13 | 18/11 | Chat 1:1 アクション: LINE từ chối tin vượt 5000 ký tự nhưng app vẫn báo thành công | trangnq | NEW-1147 đạt; NEW-1303 không dựng được tiền điều kiện để test tay → giao AI chạy lại | ApprovedReject 10/12 |
| ✅ #46314 | Bug Tester | T2 | 20/11 | [Manual] Webview app mở  /v2/list-bot?authAppToken=chuoi-hong-qa4522 đang bị redirect về màn login … | Bùi Pháp | Test lại đạt trên lme2 | ApprovedReject 10/12 |
| ✅ #46361 | Bug Tester | T13 | 20/11 | [Manual] #42241 Chat 1:1 gửi template button cũ thiếu tên nút trả 422, không 5xx thất bại | trangnq | Dev giữ như base: nút không tên gửi với nhãn 「　」, trả 200 (#42241 chỉ yêu cầu không trả 5xx) | ApprovedReject 10/12 |
| ✅ #46383 | Bug Tester | T13 | 20/11 | [Manual] #42241 App LME Chat1:1 gửi template button thiếu tên nút: báo lỗi đúng thất bại | trangnq | Giống #46361: API app gửi được với nhãn 「　」, trả 200, Dev không đổi code | ApprovedReject 10/12 |
| ✅ #46387 | Bug Tester | — | 20/11 | [Nghi testcase] マイページ gửi mã đổi email chậm không sinh dòng RequestTime1 (route không qua CheckLogi… | anhtt | Route không qua middleware check_login nên không ghi log, email không bị lộ | ApprovedReject 10/12 |
| ✅ #46502 | Bug Tester | T4 | 21/11 | Xoá thư mục: group_id không tồn tại hoặc không phải số vẫn trả HTTP 200 | leader-ai (AI) | F-62 (thẻ #208): thư mục không tồn tại / id sai dạng xử lý như base; expected 404/400 của TC 38980 lỗi thời | ApprovedReject 10/12 |
| ✅ #46503 | Bug Tester | T11 | 21/11 | 紹介リンク・成約状況: filter_month không hợp lệ (2026-13) vẫn trả HTTP 200 | leader-ai (AI) | F-62 (thẻ #208): bỏ validate filter_month như base; expected 422 của TC 39090 lỗi thời | ApprovedReject 10/12 |
| ✅ #46504 | Bug Tester | T5 | 21/11 | Tải file chat (download-file-chat11): đường dẫn bất thường không bị chặn 422 mà vẫn gọi server medi… | leader-ai (AI) | F-62 (thẻ #208): download-file-chat11 bỏ luật thư mục như base; expected 422 của TC 39006 lỗi thời | ApprovedReject 10/12 |
| ✅ #46540 | Bug Tester | T2 | 22/11 | API app: sau khi đặt lại mật khẩu qua link, JWT cũ không kèm header remember-token-mobile vẫn gọi A… | anhtt | Chỉ kiểm header như base | ApprovedReject 10/12 |
| ✅ #46624 | Bug Tester | — | 25/11 | 商品販売 v2: mở lại URL sản phẩm đã xoá hiện sai thông báo | hieutm | Đúng spec bill-item SCR-BIL-22; câu thông báo đổi ở bug #45438, QA chốt 07/11 | ApprovedReject 10/12 |
| ✅ #46815 | Bug Tester | T13 | 27/11 | [Manual] #42241 Chat 1:1: text đúng 5000 ký tự sau replace {name} gửi thành công thất bại | Tuan PA | (Không ghi lý do khi Reject) — Dev: không tái hiện với dữ liệu tester; {name} lấy 本名 trước LINE名, vượt 5000 ký tự mới bị chặn | ApprovedReject 10/12 |
| ✅ #47084 | Bug Tester | T1 | 01/12 | Gửi lại mail kích hoạt: email chưa đăng ký vẫn trả thành công, không báo 「メールアドレスが登録されていません。」 | anhptn | Giữ nguyên spec | ApprovedReject 10/12 |
| ✅ #47136 | Bug Tester | T11 | 02/12 | ASP: nội dung giới thiệu lưu lại vẫn chứa button ngoài danh sách cho phép | leader-ai (AI) | F-62 (thẻ 208): lưu nội dung như base, lọc button lúc hiển thị; TC 43652 đã sửa | ApprovedReject 10/12 |
| ✅ #47143 | Bug tester staging | T8 | 02/12 | [Manual] #41127: nâng gói スタンダード→プロ khi chờ chuyển khoản gia hạn (status_payment=4) phải khôi phục … | thanhntp | Testcase đã thay đổi | ApprovedReject 10/12 |
| ✅ #47215 | Bug Tester | T6 | 03/12 | Trang kết quả form trả 404 cho tham số sai kiểu | hieutm | F-102 (Tu 30/11, theo release #42420/#42765): id/form_id không phải số nguyên dương → 404; expected 400/422 trái quyết định | ApprovedReject 10/12 |
| ✅ #47216 | Bug Tester | T5 | 03/12 | Tải file chat trả 502 với đường dẫn avatar không hợp lệ | hainn | F-109 (F-62 D-64): giống base, không sửa code; tester sửa TC | ApprovedReject 10/12 |
| ✅ #47239 | Bug tester staging | T1 | 03/12 | Staging HTTPS: cookie phiên và XSRF-TOKEN không có cờ Secure | Ngọc Ánh | Do cấu hình môi trường (staging) | ApprovedReject 10/12 |
| ✅ #47241 | Bug Tester | — | 03/12 | [Nghi testcase lỗi thời] Upload JPG lỗi còn đòi câu báo server | cucdtk | Theo spec step: file html đổi đuôi jpg báo lỗi giống step; câu 「画像に不具合があります」 có từ base | ApprovedReject 10/12 |
| ✅ #47255 | Bug Tester | T5 | 03/12 | CSV管理 インポート: file HTML đổi đuôi .csv bị từ chối nhưng báo 「CSVファイルを選択してください。」 thay vì 「ファイルの形式が正しくあ… | leader-ai (AI) | Trùng #45450 (file HTML đổi đuôi .csv bị từ chối nhưng báo sai câu) | ApprovedReject 10/12 |
| ✅ #47257 | Bug Tester | T3 | 03/12 | API /admin/delete-account-myself/{id khác}: từ chối nhưng trả HTTP 200 {success:false} thay vì 403/… | leader-ai (AI) | ngannt chấp nhận HTTP 200 + nội dung thất bại (thẻ 350); TC 48442 đã cập nhật; vẫn phải không xoá tài khoản | ApprovedReject 10/12 |
| ✅ #47258 | Bug Tester | T3 | 03/12 | API /admin/delete-account-myself khi chưa xác thực mã: từ chối nhưng trả HTTP 200 {success:false} t… | leader-ai (AI) | ngannt chấp nhận HTTP 200 + nội dung thất bại (thẻ 350); TC 48443 đã cập nhật; vẫn phải không xoá tài khoản | ApprovedReject 10/12 |
| ✅ #47260 | Bug tester staging | T14 | 03/12 | QRコードアクション CSVダウンロード: ngày có số liệu 0 bị xuất thành ô trống thay vì 0 (có sẵn ở base) | anhptn | Expected: để trống | ApprovedReject 10/12 |
| ✅ #47327 | Bug tester staging | T10 | 05/12 | Salon: course và staff đều có action thì Preview booking chỉ hiện action staff, mất action course | thanhntp | Course và staff đều có action thì preview chỉ hiện 1 trong 2 action là đúng | ApprovedReject 10/12 |
| ✅ #47336 | Bug Tester | T13 | 06/12 | Lưu template legacy: API nhận nút có nhãn nhưng thiếu post_back (trả 200, đổi DB) thay vì 400 | leader-ai (AI) | F-62 (thẻ 208): bỏ kiểm 400 khi nút có nhãn thiếu post_back, giữ action cũ; cần sửa expected B5 của TC 39158 | ApprovedReject 10/12 |
| ✅ #47338 | Bug tester staging | T13 | 06/12 | [Manual] Template audio cũ đang lưu duration -1 (dữ liệu trước fix) gửi thử vẫn thành công thất bại | trangnq | Sau khi chạy job khôi phục, gửi lại template OK | ApprovedReject 10/12 |
| ✅ #47339 | Bug Tester | T7 | 06/12 | 情報一覧: chọn tất cả 1.200 friend rồi bỏ tick 2 người thì chỉ xuất/xoá 99 friend của trang đang xem th… | hieutm | F-113 (Tu 06/12): bỏ tick sau 全選択 → chỉ xử lý dòng đang tick ở trang hiện tại; TC 39071 / NEW-934 đổi expected 1.198 → 98 | ApprovedReject 10/12 |
| ✅ #47358 | Bug tester staging | T5 | 07/12 | Upload B2: GET /b2/upload-url với phiên đã chọn bot trả HTTP500 システムエラー, không cấp token | Kim Cúc | Không tái hiện: logic gọi Backblaze như base, local cấp token được → 500 trên staging nghi do môi trường | ApprovedReject 10/12 |
| ✅ #47361 | Bug tester staging | T11 | 07/12 | ASP preview không giữ đúng dữ liệu hoặc ngữ cảnh | Kim Cúc | Lỗi môi trường (tài khoản dùng chung bị đổi bot); lần trước chọn đúng bot đã đạt | ApprovedReject 10/12 |
| ✅ #47362 | Bug tester staging | — | 07/12 | 回答後の設定: danh sách hoặc lưu lựa chọn sai | Tran Loan | Test tay đúng case: API và màn hình khớp nhau | ApprovedReject 10/12 |
| ✅ #47374 | Bug Tester | — | 07/12 | 友だちリスト mở từ bản nháp 一斉配信: nút 「条件クリア」 bị khoá, không bấm được dù đang lọc | hieutm | Sau 一括アクション trang tự tải lại, hết lọc → nút クリア bị khoá là đúng SCR-FL-01, giống base | ApprovedReject 10/12 |
| ✅ #47387 | Bug tester staging | T5 | 07/12 | API mobile send-media: file sai định dạng trả HTTP200 (expected 400/422) | Kim Cúc | Đúng quy ước API mobile (v123): /api/mobile/* trả 200 + result:error; expected 400/422 là cũ | ApprovedReject 10/12 |
| ✅ #47392 | Bug Tester | T5 | 07/12 | QRコード オプション設定: upload logo PNG trong suốt thì đường dẫn /msg_template/media/images/1512/48484/landi… | Kim Cúc | Thực tế đạt expected; automation dùng mẫu URL cũ thiếu tiền tố landing_qr_logo_ | ApprovedReject 10/12 |
| ✅ #47394 | Bug Tester | — | 07/12 | リマインド配信: ID sai dạng vẫn gửi tin thử | quyend | Môi trường — staging đã đạt | ApprovedReject 10/12 |
| ✅ #47395 | Bug Tester | — | 07/12 | リマインド配信: lưu bằng ID mục Lesson làm đổi thư mục | quyend | Staging đã đạt | ApprovedReject 10/12 |
| ✅ #47396 | Bug Tester | T9 | 07/12 | Sự kiện: thao tác huỷ lịch của chính chủ trả 403 | Kieu Son Tung | 403 do 2 API booking-event (delete / rollback confirm-fail) kiểm delete_token theo release #42781; test gọi thẳng API không gửi token → đúng thiết kế | ApprovedReject 10/12 |
| ✅ #47505 | Bug Tester | — | 09/12 | [Liên kết item] Liên kết univapay xong không hiển thị mã đã nhập ở trường アプリシークレット | Kim Cúc | Spec anh Tư chốt ẩn アプリシークレット | ApprovedReject 10/12 |


### 1.4. Task con T1–T21 và ticket cha

| Task con | Nhóm | Redmine | Cập nhật cuối |
|---|---|---|---|
| #45229 | Ticket cha — Sprint fix bug, bảo mật và hiệu năng PHP Web LME – 11/2026 | Feedback | 10/12 |
| #45231 | [PHP Web] T1 Đăng nhập, 2FA, tài khoản, phiên | Đang fix | 07/12 |
| #45232 | [PHP Web] T2 MCP OAuth và đăng nhập/API mobile phía server | Đang fix | 06/12 |
| #45233 | [PHP Web] T3 Route public, debug, API nội bộ, log và secret | Đang fix | 06/12 |
| #45234 | [PHP Web] T4 Phân quyền theo bot_id, admin và nhân viên | Đang fix | 10/12 |
| #45235 | [PHP Web] T5 Upload và tải file | Đang fix | 09/12 |
| #45236 | [PHP Web] T6 Form trả lời | Đang fix | 10/12 |
| #45237 | [PHP Web] T7 Danh sách friend, bộ lọc, export, thông tin frie… | Đang fix | 07/12 |
| #45238 | [PHP Web] T8 Thanh toán và hợp đồng | Feedback | 10/12 |
| #45239 | [PHP Web] T9 Booking: bảo mật, Google Calendar/Sheet | Đang fix | 26/11 |
| #45240 | [PHP Web] T10 Salon/Lesson/Event: khung giờ, màn hình, LIFF | Đang fix | 10/12 |
| #45241 | [PHP Web] T11 Affiliate/ASP | Đang fix | 07/12 |
| #45242 | [PHP Web] T12 Báo cáo và escape (hardening) | Đang fix | 27/11 |
| #45243 | [PHP Web] T13 Chat 1:1, trigger, action, template | Đang fix | 06/12 |
| #45244 | [PHP Web] T14 Lỗi 500 và UI chung | Đang fix | 04/12 |
| #45245 | [PHP Web] T15 Exception PHP do AI phát hiện | Đang fix | 26/11 |
| #45246 | [PHP Web] T16 Hiệu năng: đặt lịch Salon/Lesson, thông báo | Đang fix | 03/12 |
| #45247 | [PHP Web] T17 Hiệu năng: chat, template, gửi tin | Đang fix | 06/12 |
| #45248 | [PHP Web] T18 Hiệu năng: friend, tag, bộ lọc, rich menu, form | Đang fix | 26/11 |
| #45249 | [PHP Web] T19 Hiệu năng: phân tích, thống kê admin | Đang fix | 26/11 |
| #45250 | [PHP Web] T20 Hiệu năng: webhook, LIFF, đăng ký, khác | Đang fix | 26/11 |
| #45251 | [PHP Web] T21 Lỗi production sau khi lên Laravel 13 / PHP 8.5 | Đang fix | 26/11 |

## 2. Ngoài cây #45229 — nội dung đã sửa trong #45229 (6)

Cả 6 ticket là bug test WAF trên production (con #45133, Studio task #546, tạo 05–06/11 trên bản production trước sprint). Bàn giao #45229 ghi sửa đúng lỗi này. Đề xuất: chạy lại đúng TC gốc trên production sau 09/12, đạt thì đóng.

| Ticket | Redmine | Lỗi (theo ticket) | Bằng chứng trong #45229 | Lưu ý trước khi đóng |
|---|---|---|---|---|
| #45206 | New · TuDV | 自動応答 作成: tên thư mục 「TC45133-{{1+1}}」 hiện thành 「TC45133-2」 | T12 #45242 bàn giao 27/11: "auto-reply tạo/sửa … tên thư mục, template, kịch bản, tag, リマインダ hiện dạng chữ kể cả khi chứa thẻ HTML hay {{ … }}" | Chạy lại TC NEW của task #546 |
| #45207 | New · TuDV | Modal アクション タグ: tên tag chứa thẻ HTML bị render | T12 bàn giao: "Ô 選択中 sau khi chọn template/tag ở modal cũ … tên hiện nguyên văn"; "Màn タグ, preview action: tên tag … hiện dạng chữ" | Chạy lại TC gốc |
| #45211 | New · TuDV | コンバージョン編集: 管理名 có 「"」 → lỗi JS, form trống | T12 bàn giao: "Form V1/V3, Conversion, Form V3 tạo/sửa: dữ liệu đưa vào JS an toàn; giá trị lưu không đổi" | Chạy lại TC gốc |
| #45323 | New · Pham Dinh Vinh | Danh sách template render 管理名 bằng v-html | T12 bàn giao: "Danh sách テンプレート, modal chọn action, nhãn và preview action … tên dạng chữ" | Chạy lại TC gốc |
| #45212 | New · TuDV | マイページ / アカウント設定: ユーザー名 có emoji → lỗi SQL 3988, không lưu | Bàn giao #45229: "Bug #5143 đã sửa (sns-line@e76b2407e010): マイページ đổi tên có emoji không còn 500; emoji lưu thành '?' (cột utf8mb3)"; bug con #45356, #46007 đã Closed | Expected của #45212 là **giữ nguyên emoji**, #45229 lưu emoji thành 「?」 ở マイページ → Leader chốt expected rồi mới đóng |
| #45324 | New · Pham Dinh Vinh | 友だちリスト: tìm theo tên có emoji → success=false (SQL 3988) | #43558 (T6, collation emoji); bàn giao #45229: "友だちリスト/ユーザーリスト: xuất CSV và tìm từ khoá emoji không còn 500"; bug con #45546 Closed | Hết lỗi SQL, nhưng emoji ở cột utf8mb3 thành 「?」 → kết quả tìm có thể khác expected "ra bạn test" → chạy lại TC NEW-70 |

## 3. Ngoài cây #45229 — có thể đã sửa một phần, cần Dev / Leader xác nhận (6)

| Ticket | Redmine | Lỗi (theo ticket) | Phần #45229 đã làm | Chỗ chưa chắc |
|---|---|---|---|---|
| #45205 | New · TuDV | Xem trước tin (template_v2 item-preview, v-html): tin văn bản chứa HTML bị render | Bug con #47540 (test production 09/12) ghi "Phần `<b>50%</b>` hiện dạng chữ đúng" ở メッセージ配信 プレビュー | #47540 còn lỗi entity 「A&amp;B」 → 「A&B」; chưa thấy bàn giao nhắc riêng item-preview |
| #45209 | New · TuDV | QRコード編集 紹介時アクション: xem trước tin 紹介先 render HTML | T12: preview action "gửi template" ở QR v2 hiện tên template dạng chữ; link 友だちに追加する (tin 紹介) được escape | Ticket nói **nội dung tin**, bàn giao chỉ nói **tên template** và link |
| #45321 | New · Pham Dinh Vinh | Template panel: màn soạn render tiêu đề / text panel bằng v-html | T12: "preview template con/carousel/ボタン/quick reply: tên dạng chữ" | Bàn giao nói **tên**, ticket nói **tiêu đề / text** của panel |
| #39151 | New · Kieu Son Tung | send-test-template-v3: nhân viên không được cấp quyền template vẫn gửi thử được | T3 D-2: middleware CheckBotMember chặn staff không thuộc bot / bị thu hồi ở 2 nhóm route `check_login` (#45153 AC-H7) | Kịch bản tái hiện (staff không có `user_staff_bots`) có thể đã bị chặn; quyền **theo tính năng** (basic_access) chưa thấy sửa |
| #43341 | Đang fix · TuDV | Packets out of order ở request web (MySQL qua proxy, query bot_contracts) | #41718 (T15): cùng loại exception, sửa bằng reconnect theo lô ở **command dài** | Ticket là request web, không phải command → Dev xác nhận có cùng nguyên nhân không |
| #46933 | Fix done · Kim Cúc | Lỗi JS khi gọi /basic/chat/get-friends (statusText error), tái phát sau #45961 | #45186 (T15): get-friends thiếu tham số không còn 500 | Ticket có bản sửa riêng (Fix done); chưa rõ lỗi JS do 500 của #45186 hay nguyên nhân khác |

## 4. Ngoài cây #45229 — liên quan một phần, KHÔNG đóng theo #45229 (16)

Các ticket bảo mật T01–T22 của #45229 ghi rõ: "Đã loại các lỗi trùng ticket cũ; lỗi trùng một phần chỉ ghi phần CÒN LẠI". Ticket dưới đây có nhánh / release riêng — đóng theo ticket của chính nó.

| Ticket | Redmine | Nội dung | Quan hệ với #45229 |
|---|---|---|---|
| #42413 | Fix done | BK-T1 IDOR booking event (public) | #45154 (T05) "Ticket liên quan"; /ajax/booking-event/* đã có ở BK-T1 |
| #42414 | Fix done | BK-T2 IDOR booking calendar app & lịch sử | #45154: /ajax/get-friend-info-app-booking đã có ở BK-T2 |
| #42437 | Đang fix | CAL-T2 IDOR calendar salon / lesson (public) | #45154: /ajax/mobile/calendar-salon/* ở CAL-T2; T9 làm verify LIFF theo mẫu #42437 nhưng bằng class riêng (mẫu chưa merge) |
| #42439 | Fix done | CAL-T4 Google Calendar sync / link / phân công staff | #45154 "Ticket liên quan"; callback OAuth calendar-salon là phần #45229 làm |
| #42415 | Fix done | BK-T3 BookingManagerController nhận bot_id từ client | #45162 (T13): "BookingManagerController đã ở BK-T3 #42415" |
| #42756 | Fix done | Step message – profile, step, copy & sort | #45162: "StepMessageController deleteProfilesBots ở IDOR-MSG-14 #42756" |
| #42424 | Fix done | Bạn bè – gửi action, rich menu/CSV, my page | #45155 (T06): "#42424 sửa IDOR cùng route, không sửa v-html" |
| #42429 | Fix done | Thông tin bạn bè – xoá giá trị | T7: nhánh chưa merge, gộp sẽ conflict |
| #42431 | Fix done | Filter V2 – route public ghi đè dữ liệu | #45153: "3 route lọc friend public đã ở #42431"; T7: nhánh chưa merge |
| #43398 | Fix done | SQL Injection | T7: nhánh chưa merge, gộp sẽ conflict |
| #43715 | Đang fix | SEC-10 → SEC-16 (báo cáo bảo mật 22/10) | #45164 / #45167 / #45159: trùng một phần SEC-10 #43716, SEC-12 #43718, SEC-14 #43720 — #45229 chỉ làm phần còn lại |
| #43767 | Fix done | API mobile nhận botId từ client | #45152 (T03) "Ticket liên quan" |
| #44703 | New | MOB-05 logout không thu hồi token, chưa có 2FA mobile | #45152: 2FA login mobile ngoài phạm vi (trùng MOB-05) |
| #40468 | Fix done | [JOB] notify PC tự INSERT thay vì gọi API | #45229 giữ route /api/notify/push-notify; xoá route khi #40468 lên release (Java #47473) |
| #42153 | Fix done | [Ads] thiếu quyền 広告連携 ở setting-role-access | #45159: "#42153 chỉ thêm màn Ads vào phân quyền, không phải lỗi tự nâng quyền" |
| #45648 | Đang fix | Khoá màn hình Login (ログイン回数制限) | Tách khỏi #45229: "KHÔNG còn khoá tạm khi sai nhiều lần (F-56, AnhTT 19/11 — khoá làm ở #45648)" |

## 5. Ngoài cây — code đi cùng bản build #45229 (nhánh đã gộp release_staging_20261117)

Bàn giao #45229 30/11 và 01/12: "Nhánh đã gộp release_staging_20261117 (…) mọi tính năng của release 1117 đi cùng bản này". Đây **không** phải nội dung #45229, nhưng code đã có trong bản build release 09/12. Đóng theo ticket release riêng của từng ticket.

| Ticket | Redmine | Nội dung |
|---|---|---|
| #42789 | Fix done | [Hủy hợp đồng] Fix UI — trang huỷ hợp đồng mới |
| ✅ #45935 | Closed 10/12 | Xoá route thừa của web mobile cũ |
| #46826 | Đang fix | [MCP][Form survey] PR Form MCP |
| #42765 | Fix done | Auto reply – folder, id liên kết & sort (#45229 F-102 theo chính sách mã lỗi của #42765) |
| #41389 | New | Spec Ads (tính năng 広告連携 của release 1117) |

## 6. Ticket release mang code #45229

| Ticket | Redmine | Module · nhánh | Nội dung |
|---|---|---|---|
| #47305 | Fix done | PHP Web · release_staging_20261127 | Release bổ sung sprint #45229 (@f616875ce1); release note đã duyệt 04/12 |
| #47473 | Fix done | Java Job · release-t12-2026 | Phần job của #33315, #37991 (+ #40468); release note đã duyệt 09/12 |
| #46909 | Fix done | Java Job · staging-t10-2026 | #37991 (staging) |
| #46931 | Fix done | Java Job · staging-t10-2026 | #33315 (staging) |

## 7. Ghi chú phạm vi

- 22 bug QA con chưa map được nhóm T (cột `Nhóm` = `—`): bug không có TC Studio hoặc TC không ghi ticket.
- Ticket nhóm #45133 còn lại (16 / 25: #45196, #45200, #45201, #45202, #45208, #45210, #45213, #45214, #45215, #45253, #45276, #45277, #45304, #45319, #45320, #45322) **không** thấy trong bàn giao #45229 → không thuộc sprint.
- Ticket cùng vùng code nhưng thuộc sprint khác, **không** thuộc #45229: #46917, #46918, #47458, #47460 (sprint super admin #45806); #46949, #46950, #46953 (thư viện media #44726) — chỉ dẫn #45150 / #45230 làm mẫu.
- Trạng thái Redmine và Sheet chụp ngày 10/12/2026.

## 8. Quét list bug open 7 tracker (222 ticket) — đối chiếu nội dung với #45229 · 10/12/2026 ~16:00

Nguồn: bộ lọc Redmine project snsline, status open, tracker Bug tự detect · Bug tester staging · Bug tester production · AI detect performance · AI detect exception · Triển khai ngang · Bug API. So **nội dung** từng ticket (mô tả + comment) với mô tả + comment của #45229, 21 task con (từng mục D-x bàn giao) và toàn bộ ticket con / bug QA trong cây — không chỉ dò số ticket.

| Kết quả | Số ticket | Ticket |
|---|---|---|
| Đã nằm trong cây #45229 | 12 | 9 ticket gốc còn open của §1.1 lúc quét (#41152, #41625, #41711, #41718, #42533, #43194, #43559, #44641, #44898 — đã Closed cuối ngày 10/12) + 3 bug QA §1.2 (#47540, #47541, #47542) |
| Ngoài cây — trùng lỗi #45229 đã sửa | 7 | **Mới: #43071** · đã có ở §2: #45206, #45207, #45211, #45212, #45323, #45324 |
| Ngoài cây — lỗi mới sau release, ở đúng code #45229 vừa sửa | 2 | **#47561, #47545** |
| Ngoài cây — trùng nội dung nhưng #45229 đã kết luận ngược | 1 | **#47137** |
| Ngoài cây — cần Dev / Leader xác nhận | 7 | **Mới: #47173** · đã có ở §3: #39151, #43341, #45205, #45209, #45321, #46933 |
| Ngoài cây — liên quan một phần, sửa riêng, KHÔNG đóng theo #45229 | 5 | **Mới: #41443, #42336, #45214** · đã có ở §4: #43715, #44703 |
| Không thuộc #45229 | 188 | Tool MCP (Studio task MCP), job Java, app Flutter (MOB-01…04, avatar, filter app), Salon/Lesson 受付上限 v2 (#42274 / #42335, Studio task #339 / #373 / #376 — #45229 không nhắc tới), sprint khác #45184 (#33311, #35932, #43066), exception / hiệu năng do AI auto-fixbug sửa nhánh riêng (#41669, #41670, #44669, #45204, #45639, #43538, #44706, 10 ticket hiệu năng…), 13 ticket nhóm #45133 còn lại ở §7 |

Chi tiết 8 ticket **mới** phát hiện (chưa có ở §2 → §6):

| Ticket | Redmine | Nội dung | Khớp với #45229 ở đâu | Đề xuất |
|---|---|---|---|---|
| #43071 | New · Bug tester staging 14/10 | 予約カレンダー (週): ô chưa tới mốc 受付開始 báo 「予約受付の締切を過ぎています」 thay vì 「予約の受付を開始していません。」 | Trùng #44795 (T10, đã Closed 10/12) — T10 D-5: tuần/tháng báo 「予約の受付を開始していません。」 khi chưa tới giờ mở nhận đặt | Chạy lại đúng bước của ticket trên production → đóng cùng #45229 |
| #47561 | Fix done · exception 10/12 | Gộp 3 lỗi production 10/12 trên nhánh release_staging_20261127: `TemplateV2Service::saveButton` dòng 673 (image_server rỗng) + dòng 851 (thiếu flag_open_url_in_browser → 500, template mồ côi) + `ConversationService::getFriend` dòng 211 (thiếu `page`) | `saveButton` là hàm T21 vừa sửa (D-26 kiểm img_path trước khi ghi template); `getFriend` thiếu `page` là phần **sót** của #45186 (T15 chỉ đặt mặc định filterFriendOrAnd / searchKey / lineId / filterTypeFriend) | Gắn liên quan #45229 (nghi sót / hồi quy sau release); test lại luồng lưu template nút web + MCP + chat get-friends |
| #47545 | Fix done · 10/12 | Ảnh upload vào server A, request lưu mẫu tin 1 giây sau tới server B → không thấy file → 500 (9/11 lỗi ngày 10/12) | Đúng luồng T21 D-25 / D-27 (saveMedia / saveButton ghi template sau khi kiểm/tải ảnh; `TemplateMediaPath::localImageFile`) — #45229 chưa xử lý trường hợp nhiều server sau load balancer | Gắn liên quan #45229; Dev xác nhận lỗi có từ trước hay tăng sau D-25 |
| #47137 | Fix done · 02/12 | Salon 合算 + 指定なし: khung 18:00 ON — dữ liệu y hệt #41706 Phần 2 (A 12–20:30, B 12–20:00, C 12–19:30, A/B bận 17:30–19:30, course 2h) | #45229 kết luận **ngược**: bug con #47069 (cùng kịch bản) Closed vì "không phải bug, đúng thiết kế 合算 theo T10/#41706"; nay Dev Studio sửa riêng ở nhánh ai_studio_fixbug_47137 để khung OFF | Leader chốt 1 hướng: (A) giữ thiết kế #45229 → Reject #47137 · (B) theo #47137 → #47069 kết luận sai, test lại #41706 Phần 2 |
| #47173 | New · 03/12 (Ngô Thúy Ngần) | マイページ: đang chọn bot mình là staff, bấm 「エルメアカウント削除へ進む」 → 302, 「エラーが発生しました」 | Cùng luồng #45229 sửa: T1 xoá エルメアカウント (delete-account-myself); T3 middleware `check_bot_member` + miễn kiểm staff cho 147 route cấp tài khoản. #45229 không ghi đã sửa lỗi này | Dev xác nhận route xoá tài khoản có nằm trong nhóm miễn kiểm staff không — nếu chặn do `check_bot_member` thì là lỗi của #45229 |
| #41443 | Fix done | POST /basic/friendlist/post-advance-filter-v2 chậm 132s | #45229 sửa **bảo mật** cùng endpoint (T7 filter engine bind / LIKE escape; T3 bot rỗng trả 403); phần **hiệu năng** (N+1 trong postFilterAdvance) do AI auto-fixbug sửa nhánh riêng | Không đóng theo #45229; khi release nhánh riêng test chung bộ lọc 友だちリスト |
| #42336 | Fix done | [JOB] Import CSV tạo memo trùng | T7 D-5 (#45446) cũng đổi luồng import 個別メモ (memo 「CSV追加」) | Không đóng theo #45229; test lại import 個別メモ sau khi gộp 2 bản sửa |
| #45214 | New | CSV管理: import 個別メモ có 「\」 → CSVダウンロード mất 「\」 | Cùng luồng import 個別メモ T7 D-5 sửa nhưng **khác lỗi** — #45229 không sửa | Không đóng theo #45229 |

Lưu ý: #45633 được nhắc ở 5 task con nhưng chỉ là chủ của 1 test đang đỏ (McpTemplateKeepCategoryTest), không phải nội dung #45229 sửa → xếp "không thuộc".

