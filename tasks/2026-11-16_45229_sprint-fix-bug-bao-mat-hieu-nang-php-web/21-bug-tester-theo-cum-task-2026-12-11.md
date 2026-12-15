<!-- source: Redmine REST API (redmine.melonglobal.net) · project snsline · tracker_id=9 (Bug Tester) · bộ lọc mặc định = ticket đang mở · lấy lúc 16:24 11/12/2026 (giờ VN), đối chiếu bản lấy lúc 16:07 11/12/2026 · đổi tracker 6 bug thuộc parent đã Closed theo yêu cầu Leader, ngoài ra chỉ đọc -->

# 21 — Bug Tester đang mở, chia theo cụm task · 11/12/2026

Phạm vi: toàn project **Lme** (`snsline`), tracker **Bug Tester**, chỉ ticket đang mở (giống view `issues?set_filter=1&tracker_id=9`). Trạng thái lấy lại trên Redmine lúc **16:24 11/12/2026** (giờ VN). Bản HTML dễ đọc: [21-bug-tester-theo-cum-task-2026-12-11.html](21-bug-tester-theo-cum-task-2026-12-11.html).

**80 bug đang mở** · New 50 · Fix done - Đợi test 23 · Re-open 3 · Feedback 1 · Reject 1 · Đang fix 1 · Resolved 1 · thuộc 34 parent, 0 bug không có parent.

So với bản lấy lúc 16:07: **−6 bug thuộc parent đã Closed chuyển sang Bug tự detect theo yêu cầu Leader** · **−1 bug đổi tracker** ([#40706](https://redmine.melonglobal.net/issues/40706) → Bug tự detect) · không có bug mới · không bug nào đổi trạng thái. Chi tiết ở cuối file.

**Cách đọc**

- Mỗi cụm gom các parent cùng tính năng. Ticket cấp trên của parent trên Redmine chỉ là thư mục theo tháng (09/2026, 10/2026, 12/2026), nên cụm được chia theo tính năng. Cụm K (Sprint #45229) đã hết bug mở từ 11:15 nên không còn trong danh sách.
- Mỗi parent có 1 bảng riêng. Trong bảng, bug xếp theo trạng thái: **Re-open** / **Reject** → Feedback → Đang fix → New → Resolved → Fix done - Đợi test.
- Cột `Nguồn`: `Studio` = bug do LME Test Studio log (đã bỏ tiền tố `[LME-Studio]` khỏi tiêu đề), `Tay` = tester log tay.
- Bug phát sinh sau 16:07 có chữ 🆕 ở cột ID; bug đổi trạng thái sau 16:07 ghi trạng thái cũ trong ngoặc.
- Bug không có parent được xếp vào cụm cùng tính năng, ghi `Không có parent`.

## 0. Tổng quan theo cụm

| Cụm | Số bug | New | Fix done - Đợi test | Khác | Số parent | Thay đổi từ 16:07 |
|---|---|---|---|---|---|---|
| A. Salon / Lesson (đặt lịch) | 9 | 1 | 7 | Resolved 1 | 7 | −3 đổi tracker |
| B. Improve nội bộ: phân tách bot & sắp xếp | 9 | 2 | 7 | — | 3 | −3 đổi tracker |
| C. Import CSV | 11 | 10 | 0 | Re-open 1 | 2 | — |
| D. Chat 1:1 mới (PHP Web) | 11 | 8 | 2 | Reject 1 | 5 | — |
| E. Quảng cáo (API liên kết quảng cáo + job Java) | 8 | 4 | 3 | Feedback 1 | 2 | — |
| F. Media, upload & job nền | 15 | 11 | 3 | Re-open 1 | 6 | — |
| G. Kịch bản (scenario) & tin bước | 5 | 5 | 0 | — | 4 | — |
| H. App điện thoại | 5 | 4 | 0 | Re-open 1 | 2 | −1 đổi tracker |
| I. Hợp đồng, tài khoản & đăng nhập | 3 | 2 | 1 | — | 2 | — |
| J. Public API + Webhook (Lesson / Salon) | 4 | 3 | 0 | Đang fix 1 | 1 | — |
| **Tổng** | **80** | **50** | **23** | Re-open 3, Reject 1, Feedback 1, Đang fix 1, Resolved 1 | 34 | −7, +0 |

**Cần chú ý**

- **Re-open / Reject (4):** [#47661](https://redmine.melonglobal.net/issues/47661) Re-open · [#43262](https://redmine.melonglobal.net/issues/43262) Re-open · [#38417](https://redmine.melonglobal.net/issues/38417) Re-open · [#47582](https://redmine.melonglobal.net/issues/47582) Reject.
- **20 bug chưa có người phụ trách:** [#47675](https://redmine.melonglobal.net/issues/47675) · [#47671](https://redmine.melonglobal.net/issues/47671) · [#47661](https://redmine.melonglobal.net/issues/47661) · [#47660](https://redmine.melonglobal.net/issues/47660) · [#47659](https://redmine.melonglobal.net/issues/47659) · [#47658](https://redmine.melonglobal.net/issues/47658) · [#47657](https://redmine.melonglobal.net/issues/47657) · [#47656](https://redmine.melonglobal.net/issues/47656) · [#47645](https://redmine.melonglobal.net/issues/47645) · [#47644](https://redmine.melonglobal.net/issues/47644) · [#47476](https://redmine.melonglobal.net/issues/47476) · [#47469](https://redmine.melonglobal.net/issues/47469) · [#47468](https://redmine.melonglobal.net/issues/47468) · [#47380](https://redmine.melonglobal.net/issues/47380) · [#47379](https://redmine.melonglobal.net/issues/47379) · [#47376](https://redmine.melonglobal.net/issues/47376) · [#47355](https://redmine.melonglobal.net/issues/47355) · [#42830](https://redmine.melonglobal.net/issues/42830) · [#42810](https://redmine.melonglobal.net/issues/42810) · [#42685](https://redmine.melonglobal.net/issues/42685).
- **3 parent đã Closed nhưng còn bug mở:** [#42105](https://redmine.melonglobal.net/issues/42105) (5) · [#40451](https://redmine.melonglobal.net/issues/40451) (3) · [#40892](https://redmine.melonglobal.net/issues/40892) (1).
- **[#33311](https://redmine.melonglobal.net/issues/33311) Khi import thì đang lưu vào DB theo đúng data trong file:** cả 10 bug vẫn New, trong khi parent đang Fix done - Đợi test.

## A. Salon / Lesson (đặt lịch) — 9 bug

_re-test salon, rà soát bug calendar, bảo mật IDOR calendar._

### A1. Re-test & rà soát Salon / Lesson — 2 bug

#### [#43402](https://redmine.melonglobal.net/issues/43402) [Salon/Lesson][Re-test #42274 #42335] D. Bảo mật, thanh toán & đặt đồng thời — 1 bug

Parent: Bug tự detect · Feedback

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#43581](https://redmine.melonglobal.net/issues/43581) | API app duyệt booking Salon #26755 đã xoá trên web trả HTTP 200 result=ok (Lesson #990239067: HTTP 404) — báo duyệt thành công giả | New | Kieu Son Tung | Studio | 20/10/2026 |

#### [#42302](https://redmine.melonglobal.net/issues/42302) [Calendar Salon/Lesson] Rà soát bug-calendar: kiểm chứng FIX-01 → FIX-14 — 1 bug

Parent: Bug tự detect · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#42685](https://redmine.melonglobal.net/issues/42685) | Trang đặt lịch của khách (Salon/Lesson) trả về khoá secret Stripe/UnivaPay của bot trong HTML công khai | Fix done - Đợi test | — | Studio | 12/10/2026 |

### A2. Bảo mật IDOR calendar (CAL-T1 → T7) — 7 bug

#### [#42437](https://redmine.melonglobal.net/issues/42437) CAL-T2 · [Security][IDOR] Calendar salon / lesson (PUBLIC) – đọc chi tiết booking, lịch sử, friend info của người khác; thanh toán theo botId client — 3 bug

Parent: Improve nội bộ · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#44358](https://redmine.melonglobal.net/issues/44358) | Trang đặt lịch ngoài LINE: F5 sau khi id_token hết hạn không đăng nhập lại, kẹt báo không có quyền | Fix done - Đợi test | Nguyen Ngoc Hai | Studio | 26/10/2026 |
| [#44139](https://redmine.melonglobal.net/issues/44139) | Lesson: mở 予約履歴一覧 từ browser ngoài bị báo lỗi không có quyền | Fix done - Đợi test | Nguyen Ngoc Hai | Studio | 23/10/2026 |
| [#44138](https://redmine.melonglobal.net/issues/44138) | Salon: mở 予約履歴一覧 khi chưa xác thực trả HTTP 400, không 403 + alert quyền | Fix done - Đợi test | Nguyen Ngoc Hai | Studio | 23/10/2026 |

#### [#42436](https://redmine.melonglobal.net/issues/42436) CAL-T1 · [Security][IDOR] Calendar salon / lesson (PUBLIC) – end user huỷ, xoá, ghi đè booking của người khác — 1 bug

Parent: Improve nội bộ · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#44112](https://redmine.melonglobal.net/issues/44112) | Trang khách salon: mở chi tiết booking UnivaPay từ lịch sử thì không hiện khối カード情報 | Fix done - Đợi test | Nguyen Ngoc Hai | Studio | 23/10/2026 |

#### [#42440](https://redmine.melonglobal.net/issues/42440) CAL-T5 · [Security][IDOR] Calendar salon / lesson – course, staff, action, filter: sửa/xoá/copy theo id và gắn action/filter của bot khác — 1 bug

Parent: Improve nội bộ · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#42810](https://redmine.melonglobal.net/issues/42810) | [CAL-T5] Sao chép khoá học/nhân viên salon: điều kiện lọc cũ bot_id NULL không được nhân bản — KA-L1: gốc filter_id=9501341 → bản sao "9501341" (dùng chung [9501341]), màn hiển thị 0 điều kiện; KA-L2: gốc filter_id=9501342,9501343 → bản sao " | Resolved | — | Studio | 12/10/2026 |

#### [#42441](https://redmine.melonglobal.net/issues/42441) CAL-T6 · [Security][IDOR] Calendar salon – ca làm / lịch làm việc staff / import CSV theo id không scope calendar + bot — 1 bug

Parent: Improve nội bộ · Feedback

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#45103](https://redmine.melonglobal.net/issues/45103) | Nhập CSV ca: tệp PNG đổi tên .csv không bị chặn ở bước kiểm loại tệp (400 thay vì 422) | Fix done - Đợi test | Nguyen Ngoc Hai | Studio | 04/11/2026 |

#### [#42442](https://redmine.melonglobal.net/issues/42442) CAL-T7 · [Security][IDOR] Calendar salon / lesson – cài đặt form, message, thanh toán: bypass middleware bằng id trong body — 1 bug

Parent: Improve nội bộ · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#42830](https://redmine.melonglobal.net/issues/42830) | Dữ liệu cũ có câu hỏi form/cài đặt tin nhắn lệch bot với lịch hoặc trỏ 友だち情報 bot khác (salon 0, lesson 0, tin nhắn 2, 友だち情報 0 dòng) | Fix done - Đợi test | — | Studio | 12/10/2026 |

## B. Improve nội bộ: phân tách bot & sắp xếp — 9 bug

_rich menu, tag, auto reply, category service V2, truy cập chéo bot._

#### [#42771](https://redmine.melonglobal.net/issues/42771) Category service V2 – Sort position — 5 bug

Parent: Improve nội bộ · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#44364](https://redmine.melonglobal.net/issues/44364) | API sắp xếp rich menu ghi thứ tự khi ID chứa khoảng trắng đầu | New | Truong Minh Hieu | Studio | 26/10/2026 |
| [#44361](https://redmine.melonglobal.net/issues/44361) | API EP-06 POST /ajax/rich-menu/list/sort — API sắp xếp rich menu nhận id không phải số — cả lượt không ghi, không lỗi 5xx; id số biên vẫn… | New | Truong Minh Hieu | Studio | 26/10/2026 |
| [#44365](https://redmine.melonglobal.net/issues/44365) | Rich menu: API di chuyển ghi được menu hoặc thư mục của bot khác | Fix done - Đợi test | Truong Minh Hieu | Studio | 26/10/2026 |
| [#44363](https://redmine.melonglobal.net/issues/44363) | Hợp đồng: staff bị gỡ quyền vẫn nhận thông báo lưu thành công | Fix done - Đợi test | Truong Minh Hieu | Studio | 26/10/2026 |
| [#44362](https://redmine.melonglobal.net/issues/44362) | Rich menu: sắp xếp toàn ID bot khác trả thành công thay vì từ chối | Fix done - Đợi test | Truong Minh Hieu | Studio | 26/10/2026 |

#### [#42427](https://redmine.melonglobal.net/issues/42427) Rich menu – Update/xoá, folder & mobile action public — 2 bug

Parent: Improve nội bộ · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#44889](https://redmine.melonglobal.net/issues/44889) | [Manual] Link vùng image map cũ có bot rỗng: ghi nhận hành vi và số lượng bản ghi bị ảnh hưởng (cần leader chốt) thất bại | Fix done - Đợi test | Truong Minh Hieu | Studio | 03/11/2026 |
| [#44888](https://redmine.melonglobal.net/issues/44888) | [Manual] Nút còn nút cha nhưng template đã bị xoá: ghi nhận hành vi mở URL và callback (cần leader chốt) thất bại | Fix done - Đợi test | Truong Minh Hieu | Studio | 03/11/2026 |

#### [#42422](https://redmine.melonglobal.net/issues/42422) Tag – Copy, folder, template, sort & id phụ — 2 bug

Parent: Improve nội bộ · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#44241](https://redmine.melonglobal.net/issues/44241) | validate-limit: limit nhỏ hơn số người đã gắn trả HTTP 500 thay vì 422 | Fix done - Đợi test | Truong Minh Hieu | Studio | 24/10/2026 |
| [#44028](https://redmine.melonglobal.net/issues/44028) | API mobile save-tag: sửa tag với tag_id dạng mảng [TA1,TA2] thì báo thành công và ghi đè TA1 | Fix done - Đợi test | Truong Minh Hieu | Studio | 22/10/2026 |

## C. Import CSV — 11 bug

_lưu ngày sai định dạng, action khi import, trùng memo._

#### [#33311](https://redmine.melonglobal.net/issues/33311) Khi import thì đang lưu vào DB theo đúng data trong file  — 10 bug

Parent: Bug tự detect · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#43030](https://redmine.melonglobal.net/issues/43030) | Import lại cùng ngày lên bản ghi cũ đang lưu dạng `yyyy/MM/dd` → hiển thị đúng, không sinh trùng lịch gửi: dữ liệu CSV import không khớp | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43029](https://redmine.melonglobal.net/issues/43029) | Import ngày hợp lệ không sửa được dữ liệu Invalid date cũ | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43028](https://redmine.melonglobal.net/issues/43028) | Import lại CÙNG ngày (cùng hoặc khác định dạng) → không sinh trùng lịch gửi (生年月日 + 年月日): dữ liệu CSV import không khớp | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43027](https://redmine.melonglobal.net/issues/43027) | Import CSV lưu nguyên ngày calendar thay vì yyyy-MM-dd và không reject ngày sai | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43026](https://redmine.melonglobal.net/issues/43026) | Import CSV lưu hoặc hiển thị sai ngày | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43025](https://redmine.melonglobal.net/issues/43025) | SCR-CSV-01 — Tab Import (CSV管理) — Upload CSV có ngày không tồn tại (browser) → lịch sử import hiển thị message_error cho row bị loại | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43024](https://redmine.melonglobal.net/issues/43024) | Import CSV ngày → lưu đúng → action 「年月日」 gửi tin đúng giờ → 友だち詳細 hiển thị lịch sử (生年月日 + friend info 年月日): dữ liệu CSV import không khớp | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43023](https://redmine.melonglobal.net/issues/43023) | Import CSV — dữ liệu cũ trước fix — Bản ghi cũ đang hiện `Invalid date` (import trước fix) được sửa bằng import ngày hợp lệ | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43022](https://redmine.melonglobal.net/issues/43022) | Import CSV bỏ sót friend info khi version ID 9903579481791894064 vượt giới hạn Long | New | Thanh Duy Nguyen | Studio | 14/10/2026 |
| [#43021](https://redmine.melonglobal.net/issues/43021) | Import CSV — định dạng ngày — Ngày có khoảng trắng đầu/cuối → job tự trim rồi lưu `yyyy-MM-dd`, cả 生年月日 và friend info 年月日 | New | Thanh Duy Nguyen | Studio | 14/10/2026 |

#### [#42336](https://redmine.melonglobal.net/issues/42336) [JOB] Import csv gây duplicate memo — 1 bug

Parent: Bug tự detect · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#43262](https://redmine.melonglobal.net/issues/43262) | Import CSV: action tag/friend info không theo lựa chọn ở hộp thoại アクション稼働に関する確認 | **Re-open** | Thanh Duy Nguyen | Studio | 16/10/2026 |

## D. Chat 1:1 mới (PHP Web) — 11 bug

_màn chat 1:1 mới, cột phải, 担当者/通知対象, bộ lọc hội thoại._

#### [#47125](https://redmine.melonglobal.net/issues/47125) [PHP Web] Cột phải: tab thông tin, 流入元, folder 友だち情報 — 4 bug

Parent: Feature · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47380](https://redmine.melonglobal.net/issues/47380) | 友だち情報: thẻ PDF thiếu trang đầu thật và số trang | New | — | Studio | 07/12/2026 |
| [#47379](https://redmine.melonglobal.net/issues/47379) | 友だち情報: không đổi hoặc Esc vẫn gửi lưu | New | — | Studio | 07/12/2026 |
| [#47376](https://redmine.melonglobal.net/issues/47376) | Thông tin cơ bản: thiếu thao tác 「LINE名を再取得」 | New | — | Studio | 07/12/2026 |
| [#47355](https://redmine.melonglobal.net/issues/47355) | Màn chat 1:1 mới trắng, không hiển thị cột phải | Fix done - Đợi test | — | Studio | 07/12/2026 |

#### [#47128](https://redmine.melonglobal.net/issues/47128) [PHP Web] 担当者 và 通知対象 — 2 bug

Parent: Feature · Feedback

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47469](https://redmine.melonglobal.net/issues/47469) | Lựa chọn thông báo bị đổi về giá trị cũ sau khi lưu thành công | New | — | Studio | 08/12/2026 |
| [#47468](https://redmine.melonglobal.net/issues/47468) | Số người phụ trách hiển thị cũ sau các lần lưu đồng thời | New | — | Studio | 08/12/2026 |

#### [#47122](https://redmine.melonglobal.net/issues/47122) [PHP Web] Khung màn chat 1:1 mới, header và composer — 1 bug

Parent: Feature · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47476](https://redmine.melonglobal.net/issues/47476) | Header chat mới: tên trong chip phụ trách biến mất ở 1280 × 720 | Fix done - Đợi test | — | Studio | 08/12/2026 |

#### [#47561](https://redmine.melonglobal.net/issues/47561) [AI][Bug Exception] Gộp 3 lỗi: TemplateV2Service saveButton() (dòng 673, 851) + ConversationService getFriend() (dòng 211) — 3 bug

Parent: AI detect exception · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47582](https://redmine.melonglobal.net/issues/47582) | 1:1チャット: đổi bộ lọc nhanh khi đang tải thì danh sách lẫn hội thoại sai bộ lọc | **Reject** | Kieu Son Tung | Studio | 10/12/2026 |
| [#47685](https://redmine.melonglobal.net/issues/47685) | API create-template: lỗi nút cuối vẫn để lại template và các panel đã ghi | New | Kieu Son Tung | Studio | 11/12/2026 |
| [#47675](https://redmine.melonglobal.net/issues/47675) | API save-template trả HTTP 500 khi ảnh panel không lấy được (mong đợi 200 success=false hoặc 422) | New | — | Studio | 11/12/2026 |

#### [#35932](https://redmine.melonglobal.net/issues/35932) [Chat 1:1] Đặt lịch send có delay message: message hiển thị ở màn chat 1:1 bị hiện code của friend info — 1 bug

Parent: Bug tự detect · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#43065](https://redmine.melonglobal.net/issues/43065) | Tự động trả lời bằng template group: tin đầu (gửi qua reply) không có quote_token/line_message_id nên chat 1:1 không có nút trả lời | New | Thanh Duy Nguyen | Studio | 14/10/2026 |

## E. Quảng cáo (API liên kết quảng cáo + job Java) — 8 bug

_job gửi conversion, gắn click quảng cáo, UI màn Ads._

#### [#42105](https://redmine.melonglobal.net/issues/42105) Job Java xử lý api quảng cao google, facebook — 5 bug

Parent: Feature · Closed · ⚠️ parent đã Closed nhưng còn bug mở

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#43175](https://redmine.melonglobal.net/issues/43175) | Job gửi conversion không gom lô theo bot/platform/đích và không có cấu hình kích thước lô (send_batch_size) — mỗi event một HTTP request | New | Thanh Duy Nguyen | Studio | 15/10/2026 |
| [#43169](https://redmine.melonglobal.net/issues/43169) | Job quảng cáo — batch — Meta batch: gom đúng bot/platform và tuân kích thước lô cấu hình | New | Thanh Duy Nguyen | Studio | 15/10/2026 |
| [#42921](https://redmine.melonglobal.net/issues/42921) | [Ads][tab 送信ログ] Chưa có cơ chế tự động xóa log quá thời hạn lưu 3 tháng | New | Thanh Duy Nguyen | Tay | 13/10/2026 |
| [#43152](https://redmine.melonglobal.net/issues/43152) | Bạn bè đã có (kể cả đang chặn) quét QR 流入経路 có gclid: web không ghi ads_friend_clicks nên click của lượt quét không được gắn cho người đó | Fix done - Đợi test | Thanh Duy Nguyen | Studio | 15/10/2026 |
| [#42775](https://redmine.melonglobal.net/issues/42775) | [Ads] Có data click landing từ new friend nhưng không count vào gg ads | Fix done - Đợi test | Thanh Duy Nguyen | Tay | 12/10/2026 |

#### [#40451](https://redmine.melonglobal.net/issues/40451) API liên kết quảng cáo — 3 bug

Parent: Feature · Closed · ⚠️ parent đã Closed nhưng còn bug mở

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47373](https://redmine.melonglobal.net/issues/47373) | [APi quảng cáo] Không ghi nhận action api quảng cáo khi submit form | Feedback | Tuấn Anh Trần | Tay | 07/12/2026 |
| [#46730](https://redmine.melonglobal.net/issues/46730) | [Meta] Ô nhập giá tiền chưa validate | New | Tuấn Anh Trần | Tay | 26/11/2026 |
| [#47119](https://redmine.melonglobal.net/issues/47119) | [Salon/Lesson] Add action quảng cáo không hiển thị tại ở màn 予約の全承認・リクエスト khi chọn option リクエスト制にする | Fix done - Đợi test | Tuấn Anh Trần | Tay | 02/12/2026 |

## F. Media, upload & job nền — 15 bug

_ảnh lưu sai máy chủ khi tạo mẫu tin, recover media theo bot, thư viện media, upload video lớn, credential job Java, job sync Google._

#### [#47545](https://redmine.melonglobal.net/issues/47545) ảnh được upload lên server khác nhưng request tạo template lại tới server khác — 6 bug

Parent: Bug tự detect · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47661](https://redmine.melonglobal.net/issues/47661) | API lưu tin ảnh: thiếu ảnh trả nội dung lỗi khác nhánh base | **Re-open** | — | Studio | 11/12/2026 |
| [#47660](https://redmine.melonglobal.net/issues/47660) | Template v2 パネル: tạo mới mẫu tin lỗi do thiếu ảnh thì còn dòng template không tên, không panel (có s… | New | — | Studio | 11/12/2026 |
| [#47659](https://redmine.melonglobal.net/issues/47659) | [Nghi testcase] Chưa chấm được đối chứng base 51575: ảnh đã chép lên máy chủ ảnh thì base vẫn lưu OK… | New | — | Studio | 11/12/2026 |
| [#47658](https://redmine.melonglobal.net/issues/47658) | API save-step-message: lưu tin ảnh có vùng tap thì luôn HTTP 500 "登録できませんでした" | New | — | Studio | 11/12/2026 |
| [#47657](https://redmine.melonglobal.net/issues/47657) | Tin chào mừng: lưu tin ảnh thư viện có vùng tap thì HTTP 500 「登録できませんでした」 | New | — | Studio | 11/12/2026 |
| [#47656](https://redmine.melonglobal.net/issues/47656) | Mẫu tin v1 sửa: bật リッチメッセージ khi ảnh vắng ở máy lưu thì báo 「領域設定が間違っています」, không lưu được | New | — | Studio | 11/12/2026 |

#### [#46631](https://redmine.melonglobal.net/issues/46631) Recover lại các media đang chưa theo bot về cho theo bot — 3 bug

Parent: Bug tự detect · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47671](https://redmine.melonglobal.net/issues/47671) | Mất file gốc nhưng job vẫn đổi đường dẫn khi file đích đã tồn tại | New | — | Studio | 11/12/2026 |
| [#47645](https://redmine.melonglobal.net/issues/47645) | Job không quét ảnh bot do lỗi trùng tên cột truy vấn | New | — | Studio | 11/12/2026 |
| [#47644](https://redmine.melonglobal.net/issues/47644) | Tải ảnh bị ngắt vẫn lưu file dở và cập nhật đường dẫn | New | — | Studio | 11/12/2026 |

#### [#44726](https://redmine.melonglobal.net/issues/44726) Thư viện quản lý media — 2 bug

Parent: Feature · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47222](https://redmine.melonglobal.net/issues/47222) | Form v3 — trang trả lời: Biên dung lượng PDF trên form v3 giữ đúng validation giao diện | New | Tuan PA | Studio | 03/12/2026 |
| [#47221](https://redmine.melonglobal.net/issues/47221) | Hồi quy — Popup: Lọc dữ liệu popup theo kỳ và mở bạn bè đã thêm | New | Tuan PA | Studio | 03/12/2026 |

#### [#47177](https://redmine.melonglobal.net/issues/47177) Sửa logic thành upload theo từng phần đối với các trường hợp upload quá 100MB ví dụ như video, audio, ... => để ko quá 100MB — 1 bug

Parent: SpecImprove · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47626](https://redmine.melonglobal.net/issues/47626) | [Upload image] Upload vidoe dưới 200MB( 195MB) hệ thống báo lỗi | Fix done - Đợi test | Nga Vũ Thị | Tay | 10/12/2026 |

#### [#43775](https://redmine.melonglobal.net/issues/43775) [java] File credential bị commit vào git, 1 file tải được qua web — 2 bug

Parent: Bug tự detect · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#44010](https://redmine.melonglobal.net/issues/44010) | Job thông báo App: số đếm vẫn 0 dù đã xử lý 2 thông báo theo lịch | New | Tuan PA | Studio | 22/10/2026 |
| [#44011](https://redmine.melonglobal.net/issues/44011) | Job Firebase: file rỗng hoặc mảng JSON thiếu cảnh báo kèm đường dẫn | Fix done - Đợi test | Tuan PA | Studio | 22/10/2026 |

#### [#40892](https://redmine.melonglobal.net/issues/40892) Chuyển job sync google spreadsheet từ code php sang java — 1 bug

Parent: Triển khai ngang · Closed · ⚠️ parent đã Closed nhưng còn bug mở

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#41054](https://redmine.melonglobal.net/issues/41054) | xóa booking ko thấy insert vào tbl calendar_sync_googles, cũng chưa xóa trên gg sheet | Fix done - Đợi test | Đỗ Quyên | Tay | 17/09/2026 |

## G. Kịch bản (scenario) & tin bước — 5 bug

_scenario chạy song song, step từ template, xoá step._

#### [#41145](https://redmine.melonglobal.net/issues/41145) [Scenario] Sửa lỗi kịch bản (scenario) bị dừng giữa chừng khi nhiều xử lý chạy cùng lúc — 2 bug

Parent: Bug tự detect · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#41178](https://redmine.melonglobal.net/issues/41178) | Tin của mốc gửi bị gửi lặp hoặc thiếu khi nhiều xử lý chạy cùng lúc — số lần tin mốc gửi ngay được đẩy đi (thực tế=2, mong đợi=1) | New | Thanh Duy Nguyen | Studio | 21/09/2026 |
| [#41177](https://redmine.melonglobal.net/issues/41177) | Job ghi lỗi trạng thái cũ khi dọn scenario_step_time — log job không có lỗi dọn lịch (thực tế=1, mong đợi=0) | New | Thanh Duy Nguyen | Studio | 21/09/2026 |

#### [#45217](https://redmine.melonglobal.net/issues/45217) [Scenario] Tạo step message kiểu chọn từ template テンプレートを引用して編集する thì bị lỗi không hiển thị ảnh — 1 bug

Parent: Bug tự detect · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47415](https://redmine.melonglobal.net/issues/47415) | Sau 「テンプレートを引用して編集する」, sửa template gốc bị chặn vì trùng 管理名 với bản sao trong step | New | Truong Minh Hieu | Studio | 07/12/2026 |

#### [#42755](https://redmine.melonglobal.net/issues/42755) Step message – Xoá step theo filter & lưu step/template — 1 bug

Parent: Improve nội bộ · Feedback

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#44222](https://redmine.melonglobal.net/issues/44222) | Sửa tin step (update) gửi thử thì user test nhận nội dung đã lưu thay vì nội dung đang soạn | New | Truong Minh Hieu | Studio | 24/10/2026 |

#### [#42753](https://redmine.melonglobal.net/issues/42753) Scenario – Xoá step, danh sách friend & lưu scenario/folder — 1 bug

Parent: Improve nội bộ · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#43051](https://redmine.melonglobal.net/issues/43051) | index_v2: mở màn khi kịch bản chưa có step thì app tự chèn step 「ステップ開始時」 (delay_type=1) — sau khi xoá vẫn còn 1 step_message, lệch expected "không còn timing nào" | New | Truong Minh Hieu | Studio | 14/10/2026 |

## H. App điện thoại — 5 bug

_bug app Flutter, upload video lớn trên app, hiển thị số trên app, lịch sử bill Lesson trên app._

#### [#41128](https://redmine.melonglobal.net/issues/41128) [App] TỔNG HỢP: Bug thuộc app điện thoại (repo Flutter) - cần bàn giao team mobile (gộp 4 bug) — 4 bug

Parent: Bug tự detect · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#38417](https://redmine.melonglobal.net/issues/38417) | [Notify setting][App] Bị nhảy số badge ở app khi có notify từ bot khác đến | **Re-open** | Thinh Nguyen | Tay | 02/07/2026 |
| [#35966](https://redmine.melonglobal.net/issues/35966) | [App] Đã nhấn đặt lịch gửi template text cũ  -> click vào edit đặt lịch đang cho phép edit template | New | Thinh Nguyen | Tay | 18/04/2026 |
| [#33150](https://redmine.melonglobal.net/issues/33150) | Salon: Setting info type date có setting ngày, admin booking dưới app không fill ngày đã setting | New | Thinh Nguyen | Tay | 16/12/2025 |
| [#29893](https://redmine.melonglobal.net/issues/29893) | [21/05/2025] [app + web salon] [friend info setting time ]Book trên web thì app ko hiển thị time. Book trên app thì web ko hiển thị time | New | Do Van Tu TuDV | Tay | 21/05/2025 |

#### [#47188](https://redmine.melonglobal.net/issues/47188) [App] Sửa logic thành upload theo từng phần đối với các trường hợp upload quá 100MB ví dụ như video, audio, ... => để ko quá 100MB — 1 bug

Parent: SpecImprove · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47665](https://redmine.melonglobal.net/issues/47665) | [App mobile] Upload video 195MB hiển thị % loading mãi không gửi đi được | New | Thinh Nguyen | Tay | 11/12/2026 |

## I. Hợp đồng, tài khoản & đăng nhập — 3 bug

_huỷ hợp đồng / xoá tài khoản, bill max friend, khoá màn hình login._

#### [#34422](https://redmine.melonglobal.net/issues/34422) [Quản lý hợp đồng] Bot chính bill transfer nhấn change sang bill tháng (card) success => Màn list pt bill của bot chính hiện transfer còn pt bill của max friend thì hiện card — 2 bug

Parent: Bug tự detect · Fix done - Đợi test

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#42519](https://redmine.melonglobal.net/issues/42519) | [Manual] Năm → tháng: chưa job bill — kỳ, ghi chú và giá đồng bộ list/detail max friend thất bại | New | Do Van Tu TuDV | Studio | 08/10/2026 |
| [#42518](https://redmine.melonglobal.net/issues/42518) | [Manual] Detail max friend transfer-card: chưa job bill — phương thức cũ và ghi chú giống detail hợp đồng chính thất bại | New | Do Van Tu TuDV | Studio | 08/10/2026 |

#### [#45648](https://redmine.melonglobal.net/issues/45648) Chức năng KHOÁ màn hình Login — 1 bug

Parent: Feature · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#47162](https://redmine.melonglobal.net/issues/47162) | [Manual] UI màn khóa đăng nhập 1 giờ thất bại | Fix done - Đợi test | Nguyen Ngoc Hai | Studio | 02/12/2026 |

## J. Public API + Webhook (Lesson / Salon) — 4 bug

_API liên kết Phase 2._

#### [#43530](https://redmine.melonglobal.net/issues/43530) [API liên kết + Webhook] Phase 2: Lesson booking & Salon booking — 4 bug

Parent: Feature · Đang fix

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Nguồn | Tạo ngày |
|---|---|---|---|---|---|
| [#46204](https://redmine.melonglobal.net/issues/46204) | API bookings Lesson/Salon: friend đã rời bot vẫn trả user_name là tên LINE hiện tại của friend | Đang fix | Thanh Duy Nguyen | Studio | 18/11/2026 |
| [#47610](https://redmine.melonglobal.net/issues/47610) | Public API chi tiết Lesson trả image_top là URL ảnh bị 404 (host khác host web đang dùng) | New | Thanh Duy Nguyen | Studio | 10/12/2026 |
| [#47567](https://redmine.melonglobal.net/issues/47567) | [API_Lesson] /lesson-calendars/detail trả sai mã lỗi khi truyền calendar_id thuộc bot khác | New | Văn Đức Nguyễn | Tay | 10/12/2026 |
| [#47440](https://redmine.melonglobal.net/issues/47440) | /v1/salons/detail: action 友だち情報 điểm kiểu thay thế (point_replace) trả content「<tên>」の登録情報を削除 thay vì số điểm | New | Thanh Duy Nguyen | Studio | 08/12/2026 |

## Thay đổi so với bản lấy lúc 16:07 11/12/2026

Lúc 16:07 có 87 bug đang mở, nay là 80.

### Chuyển sang Bug tự detect theo yêu cầu Leader (6)

Bug Bug Tester đang mở thuộc parent đã Closed (Lme, parent tracker Bug tự detect / Improve nội bộ): [#38537](https://redmine.melonglobal.net/issues/38537), [#39176](https://redmine.melonglobal.net/issues/39176), [#42764](https://redmine.melonglobal.net/issues/42764), [#42770](https://redmine.melonglobal.net/issues/42770). Trạng thái và parent giữ nguyên; bug Bug Tester đã Closed bên trong các parent này không đổi. Đổi qua tài khoản AI LME CSS lúc 16:18.

| ID | Tiêu đề bug | Trạng thái | Parent | Tracker nay |
|---|---|---|---|---|
| [#41044](https://redmine.melonglobal.net/issues/41044) | BR-18: EP-A50 add-work-schedule cho phép ghi ca CHÉO TENANT (route ngoài calendarSalonInBot, không kiểm tra calendar thuộc bot) | Fix done - Đợi test | #38537 | Bug tự detect |
| [#41043](https://redmine.melonglobal.net/issues/41043) | EP-B05 get-detail-list-calendar không hỗ trợ displayMode 'tuần' — trả data rỗng thay vì cấu trúc slot theo tuần | New | #38537 | Bug tự detect |
| [#41042](https://redmine.melonglobal.net/issues/41042) | EP-A50 add-work-schedule không validate staff_id bắt buộc — chấp nhận request thiếu staff_id | Fix done - Đợi test | #38537 | Bug tự detect |
| [#41067](https://redmine.melonglobal.net/issues/41067) | [App][Broadcast] Hiển thị số phía trong app không hiển thị dấu phẩy để phân cách hàng nghìn | Fix done - Đợi test | #39176 | Bug tự detect |
| [#43617](https://redmine.melonglobal.net/issues/43617) | [Auto reply] Vẫn get detail,sao chép, sửa, bật/tắt, chuyển thư mục, action auto reply của bot khác | New | #42764 | Bug tự detect |
| [#43180](https://redmine.melonglobal.net/issues/43180) | Xoá thư mục: thư mục tag của bot A, id không tồn tại hoặc âm bị từ chối, không xoá gì — Body status: actual=undefined expected=false | Fix done - Đợi test | #42770 | Bug tự detect |

### Đổi tracker khác (1)

| ID | Tiêu đề bug | Trạng thái | Tracker nay | Người đổi | Lúc (giờ VN) | Cụm cũ |
|---|---|---|---|---|---|---|
| [#40706](https://redmine.melonglobal.net/issues/40706) | [Manual] RULE-04 — rà toàn hệ thống bản ghi lệch chủ sở hữu trước khi đóng ticket thất bại | Re-open | Bug tự detect | Ngô Thúy Ngần | 16:15 | B. Improve nội bộ: phân tách bot & sắp xếp |

### Đã đóng (0)

Không có.

### Bug mới phát sinh (0)

Không có.

### Đổi trạng thái (0)

Không có.

### Parent không còn bug Bug Tester mở (5)

- [#33107](https://redmine.melonglobal.net/issues/33107) Bot A đang access được link của bot B  (Closed)
- [#38537](https://redmine.melonglobal.net/issues/38537) [Salon] Tạo lịch làm việc từ 19h-00 giờ, ở app hiển thị O cả ngày hôm sau (Closed)
- [#39176](https://redmine.melonglobal.net/issues/39176) [LME-Studio] Số người nhận trong thông báo broadcast không có dấu phân cách hàng nghìn (Closed)
- [#42764](https://redmine.melonglobal.net/issues/42764) Auto reply – Route public detail & lưu/xoá auto reply (Closed)
- [#42770](https://redmine.melonglobal.net/issues/42770) Rich menu V2 – Upload/restore/setting/copy/folder (Closed)

## Thay đổi 16:00 → 16:07 11/12/2026 (bản trước)

Lúc 16:00 có 92 bug đang mở, nay là 87.

Cụm không còn bug mở: L. Khác.

### Đổi tracker (4)

| ID | Tiêu đề bug | Trạng thái | Tracker nay | Người đổi | Lúc (giờ VN) | Cụm cũ |
|---|---|---|---|---|---|---|
| [#45779](https://redmine.melonglobal.net/issues/45779) | [Lme][Scenario] Gía trị category_id đang bị cập nhật thành giá trị khác -111 sau khi cập nhật template location thuộc scenario | New | Bug tự detect | Ngô Thúy Ngần | 16:03 | G. Kịch bản (scenario) & tin bước |
| [#43775](https://redmine.melonglobal.net/issues/43775) | [java] File credential bị commit vào git, 1 file tải được qua web | Fix done - Đợi test | Bug tự detect | Ngô Thúy Ngần | 16:02 | F. Media, upload & job nền |
| [#42122](https://redmine.melonglobal.net/issues/42122) | [Salon] Booking ko thấy random cho staff  | New | Bug tự detect | Ngô Thúy Ngần | 16:05 | L. Khác |
| [#41367](https://redmine.melonglobal.net/issues/41367) | Xóa plan trong khi friend đang booking thì đang booking success  | Fix done - Đợi test | Bug tự detect | Ngô Thúy Ngần | 16:06 | L. Khác |

### Đã đóng (1)

| ID | Tiêu đề bug | Trạng thái lúc 16:00 | Trạng thái nay | Người đóng | Lúc (giờ VN) | Cụm |
|---|---|---|---|---|---|---|
| [#44900](https://redmine.melonglobal.net/issues/44900) | Tin chào bạn cũ: lưu video (.mov/.mp4) báo thành công nhưng mở lại URL video rỗng | Fix done - Đợi test | ApprovedReject | Ngô Thúy Ngần | 16:05 | L. Khác |

### Bug mới phát sinh (0)

Không có.

### Đổi trạng thái (0)

Không có.

### Parent đổi trạng thái (1)

| Parent | Tiêu đề | Lúc 16:00 | Nay |
|---|---|---|---|
| [#47545](https://redmine.melonglobal.net/issues/47545) | ảnh được upload lên server khác nhưng request tạo template lại tới server khác | Fix done - Đợi test | Đang fix |

### Parent không còn bug Bug Tester mở (2)

- [#26684](https://redmine.melonglobal.net/issues/26684) [LME] BUG NỘI BỘ TỰ DETECT (Closed)
- [#41278](https://redmine.melonglobal.net/issues/41278) [Event booking] Đổi booking sang slot bị xóa  (Closed)

## Thay đổi 15:33 → 16:00 11/12/2026 (bản trước)

Lúc 15:33 có 118 bug đang mở, nay là 92.

### Chuyển sang Bug tự detect theo yêu cầu Leader (23)

Toàn bộ bug con tracker Bug Tester của [#42274](https://redmine.melonglobal.net/issues/42274) [SALON] [Re-test v1] và [#42335](https://redmine.melonglobal.net/issues/42335) [Salon] [Re-test v2] — thêm #42974 (đã Closed từ trước) cũng được chuyển, tổng 24 ticket. Trạng thái và parent giữ nguyên; bug con tracker Bug tester staging không đổi. Đổi qua tài khoản AI LME CSS lúc 15:59.

| ID | Tiêu đề bug | Trạng thái | Parent | Tracker nay |
|---|---|---|---|---|
| [#43439](https://redmine.melonglobal.net/issues/43439) | [Manual] Khách không thấy giờ qua đêm nếu không staff nào có thể phục vụ trọn buổi thất bại | New | #42274 | Bug tự detect |
| [#43438](https://redmine.melonglobal.net/issues/43438) | [Manual] Gửi lại yêu cầu hủy sau khi mất kết nối vẫn giữ một yêu cầu hủy chờ duyệt thất bại | New | #42274 | Bug tự detect |
| [#43074](https://redmine.melonglobal.net/issues/43074) | Lesson: khung sức chứa 1 (2026-10-20 10:00) — 2 khách đặt đồng thời, request vắt qua 2 giây (A giây N, B giây N+1) đều được 予約確定 ⇒ vượt sức chứa | New | #42274 | Bug tự detect |
| [#43003](https://redmine.melonglobal.net/issues/43003) | 2.07·SALON-07 — Đồng bộ Google chuyển sang đợt tiếp theo dù có event lỗi, bỏ sót phần cần chạy lại — Đồng bộ lại phải đưa đủ hai lịch bận Google vào Salon sau một lỗi tạm thời | New | #42274 | Bug tự detect |
| [#43001](https://redmine.melonglobal.net/issues/43001) | Trang khách Salon: tải giờ trống lỗi HTTP 500 thì màn tuần hiện 「この週には予約可能な日程がありません」 như lịch hết chỗ, không có nút thử lại | New | #42274 | Bug tự detect |
| [#43000](https://redmine.melonglobal.net/issues/43000) | Lesson: khung sức chứa 1 vừa trống — khách キャンセル待ち (F01) và khách mới (F02) đặt đồng thời đều được 予約確定 ⇒ khung 2026-10-20 10:00 có 2 người | New | #42274 | Bug tự detect |
| [#42999](https://redmine.melonglobal.net/issues/42999) | Khách bot B hủy booking 23904 của khách bot A qua POST calendar-cancel-booking (không kiểm chủ booking) | New | #42274 | Bug tự detect |
| [#42998](https://redmine.melonglobal.net/issues/42998) | Khách bot B gửi create-order với bookingId 23902 của khách bot A ⇒ app ghi đè booking của khách khác (không kiểm chủ booking) | New | #42274 | Bug tự detect |
| [#42996](https://redmine.melonglobal.net/issues/42996) | Duyệt lại booking Lesson #990238284 sau crash (thu xong, chưa ghi DB) ⇒ thu tiền khách lần 2 (2 khoản 5.500 JPY) | New | #42274 | Bug tự detect |
| [#42995](https://redmine.melonglobal.net/issues/42995) | payment-stripe tin amount client: gửi amount=50 (tổng thật 6.000) ⇒ Stripe thu 50 JPY / booking lưu số sai | New | #42274 | Bug tự detect |
| [#42994](https://redmine.melonglobal.net/issues/42994) | 2 admin duyệt cùng booking Lesson #990238283 ⇒ 2 khoản thu 5.500 JPY (mong đợi 1) | New | #42274 | Bug tự detect |
| [#42993](https://redmine.melonglobal.net/issues/42993) | create-order tin cờ client: QA đặt approve_type=1/checkHasPayment/paymentTime=1/charge_id bịa ⇒ booking cần-duyệt thành 予約確定/đã thanh toán với charge_id không receipt | New | #42274 | Bug tự detect |
| [#42991](https://redmine.melonglobal.net/issues/42991) | Sự kiện Google nhiều ngày ghi dở (đã có dòng ngày đầu) bị coi là đã đồng bộ ⇒ chạy lại cùng cửa sổ vẫn không bổ sung các ngày còn thiếu | New | #42274 | Bug tự detect |
| [#42990](https://redmine.melonglobal.net/issues/42990) | Salon: gửi lại request hủy khi booking đang キャンセルリクエスト thì booking bị rút hủy, tự về 予約確定 (status 1) — booking admin tạo cũng về 1 thay vì 2 | New | #42274 | Bug tự detect |
| [#42989](https://redmine.melonglobal.net/issues/42989) | Lesson: gửi lại request hủy khi booking đang キャンセルリクエスト thì booking tự về 予約確定 (status 1) nhưng bộ đếm khung không cập nhật (total_approve=0, total_request_cancel=1) | New | #42274 | Bug tự detect |
| [#42987](https://redmine.melonglobal.net/issues/42987) | 2.04·SALON-04 — Gửi lại yêu cầu huỷ có thể tự rút yêu cầu huỷ — Gửi lại yêu cầu hủy không tự khôi phục lịch hẹn | New | #42274 | Bug tự detect |
| [#42985](https://redmine.melonglobal.net/issues/42985) | delete-order-confirm-fail xoá/sửa được booking 23868 của khách khác (bookingId tuỳ ý, không kiểm chủ/ trạng thái đã thanh toán) | New | #42274 | Bug tự detect |
| [#42982](https://redmine.melonglobal.net/issues/42982) | Lesson: admin thêm khách nhập tay「ウォークインB24221」sau khi đã chọn khách LINE đang キャンセル待ち thì bản ghi chờ của khách LINE bị ghi đè thành booking của khách nhập tay | New | #42274 | Bug tự detect |
| [#42973](https://redmine.melonglobal.net/issues/42973) | Salon: đổi ca qua đêm 22:00→翌03:00 thành 00:00–01:00 cùng ngày vẫn được lưu (web シフト編集 / CSV インポート / API app cùng guard totalBookingInRangTime) dù staff còn booking 予約確定 23:00→翌02:00 — booking bị bỏ lại ngoài ca | New | #42274 | Bug tự detect |
| [#42957](https://redmine.melonglobal.net/issues/42957) | Lesson: xoá 受付枠 không bị chặn khi khung còn booking キャンセルリクエスト (xoá hàng loạt 「選択した受付枠を一括削除」 gồm K1, K2 trống + K3 còn booking キャンセルリクエスト) — guard chỉ kiểm total_approve>0 | New | #42274 | Bug tự detect |
| [#42924](https://redmine.melonglobal.net/issues/42924) | Nhập ca bằng CSV không được thay ca đang chứa booking bằng ca sáng không phù hợp | New | #42274 | Bug tự detect |
| [#42917](https://redmine.melonglobal.net/issues/42917) | Ở bước 3: friend vẫn booking success | New | #42274 | Bug tự detect |
| [#43038](https://redmine.melonglobal.net/issues/43038) | API mobile change-status-booking trả HTTP 200 khi truy cập booking bot khác | New | #42335 | Bug tự detect |

### Đổi tracker khác (2)

| ID | Tiêu đề bug | Trạng thái | Tracker nay | Người đổi | Lúc (giờ VN) | Cụm cũ |
|---|---|---|---|---|---|---|
| [#44591](https://redmine.melonglobal.net/issues/44591) | App - Load thiếu item trong lịch sử bill Lesson | Fix done - Đợi test | Bug tự detect | Ngô Thúy Ngần | 15:54 | H. App điện thoại |
| [#43767](https://redmine.melonglobal.net/issues/43767) | API mobile nhận botId từ client – đọc chat và gửi tin thay bot khác | Fix done - Đợi test | Bug API | Ngô Thúy Ngần | 15:59 | B. Improve nội bộ: phân tách bot & sắp xếp |

### Đã đóng (2)

| ID | Tiêu đề bug | Trạng thái lúc 15:33 | Trạng thái nay | Người đóng | Lúc (giờ VN) | Cụm |
|---|---|---|---|---|---|---|
| [#47662](https://redmine.melonglobal.net/issues/47662) | SCR-TPL-02B Panel/Button có ảnh 「パネル・ボタン」 — Máy chủ ảnh phản hồi chậm quá ngưỡng: lưu panel kết thúc bằng báo lỗi, màn không bị treo | New | Closed | AI Auto test Lme | 15:58 | F. Media, upload & job nền |
| [#47655](https://redmine.melonglobal.net/issues/47655) | Template v2 パネル「画像」: máy chủ ảnh trả lời chậm 60s thì màn lưu chờ quá mức timeout Dev công bố | New | Closed | AI Auto test Lme | 15:58 | F. Media, upload & job nền |

### Bug mới phát sinh (1)

| ID | Tiêu đề bug | Trạng thái | Phụ trách | Parent | Cụm | Tạo lúc (giờ VN) |
|---|---|---|---|---|---|---|
| [#47685](https://redmine.melonglobal.net/issues/47685) | API create-template: lỗi nút cuối vẫn để lại template và các panel đã ghi | New | Kieu Son Tung | #47561 | D. Chat 1:1 mới (PHP Web) | 15:56 |

### Đổi trạng thái (1)

| ID | Tiêu đề bug | Lúc 15:33 | Nay | Người đổi | Lúc (giờ VN) |
|---|---|---|---|---|---|
| [#47661](https://redmine.melonglobal.net/issues/47661) | API lưu tin ảnh: thiếu ảnh trả nội dung lỗi khác nhánh base | New | Re-open | AI Auto test Lme | 15:58 |

### Parent đổi trạng thái (2)

| Parent | Tiêu đề | Lúc 15:33 | Nay |
|---|---|---|---|
| [#47545](https://redmine.melonglobal.net/issues/47545) | ảnh được upload lên server khác nhưng request tạo template lại tới server khác | Đang fix | Fix done - Đợi test |
| [#47561](https://redmine.melonglobal.net/issues/47561) | [AI][Bug Exception] Gộp 3 lỗi: TemplateV2Service saveButton() (dòng 673, 851) + ConversationService getFriend() (dòng 211) | Closed | Đang fix |

### Parent không còn bug Bug Tester mở (2)

- [#42274](https://redmine.melonglobal.net/issues/42274) [SALON] [Re-test v1] Re-test tính năng salon theo list testcase sẵn có (Feedback)
- [#42335](https://redmine.melonglobal.net/issues/42335) [Salon] [Re-test v2] Re-test lại toàn bộ tính năng calendar salon (New)

## Thay đổi 10:27 → 15:33 11/12/2026 (bản trước)

Lúc 10:27 có 111 bug đang mở, nay là 118. Cả 105 bug còn mở từ lúc 10:27 không đổi trạng thái.

### Đã đóng (6)

| ID | Tiêu đề bug | Trạng thái lúc 10:27 | Trạng thái nay | Người đóng | Lúc (giờ VN) | Cụm cũ |
|---|---|---|---|---|---|---|
| [#47629](https://redmine.melonglobal.net/issues/47629) | download-img-info trả 404 khi id sai định dạng | New | Closed | AI Reader | 11/12 11:15 | K. Sprint #45229 (folder này) |
| [#47628](https://redmine.melonglobal.net/issues/47628) | Image rich menu: tải 1 ảnh mở tab mới thay vì tải file (có sẵn từ base) | New | Closed | AI Reader | 11/12 11:15 | K. Sprint #45229 (folder này) |
| [#47606](https://redmine.melonglobal.net/issues/47606) | [Manual] Đổi bộ lọc liên tục khi danh sách đang tải — danh sách cuối cùng khớp bộ lọc đang chọn thất bại | Fix done - Đợi test | Closed | AI Auto test Lme | 11/12 13:30 | D. Chat 1:1 mới (PHP Web) |
| [#46555](https://redmine.melonglobal.net/issues/46555) | [Hủy hợp đồng] Add Show/Hide Password (xem mật khẩu) khi nhập password | Fix done - Đợi test | Closed | Ngọc Ánh | 11/12 10:58 | I. Hợp đồng, tài khoản & đăng nhập |
| [#42919](https://redmine.melonglobal.net/issues/42919) | [Xóa liên kết bot] Fix UI | Feedback | Closed | Ngọc Ánh | 11/12 10:58 | I. Hợp đồng, tài khoản & đăng nhập |
| [#42789](https://redmine.melonglobal.net/issues/42789) | [Hủy hợp đồng] Fix UI | Fix done - Đợi test | Closed | Ngọc Ánh | 11/12 10:58 | I. Hợp đồng, tài khoản & đăng nhập |

### Bug mới phát sinh (13)

| ID | Tiêu đề bug | Trạng thái | Parent | Cụm | Tạo lúc (giờ VN) |
|---|---|---|---|---|---|
| [#47675](https://redmine.melonglobal.net/issues/47675) | API save-template trả HTTP 500 khi ảnh panel không lấy được (mong đợi 200 success=false hoặc 422) | New | #47561 | D. Chat 1:1 mới (PHP Web) | 11/12 15:26 |
| [#47671](https://redmine.melonglobal.net/issues/47671) | Mất file gốc nhưng job vẫn đổi đường dẫn khi file đích đã tồn tại | New | #46631 | F. Media, upload & job nền | 11/12 15:15 |
| [#47665](https://redmine.melonglobal.net/issues/47665) | [App mobile] Upload video 195MB hiển thị % loading mãi không gửi đi được | New | #47188 | H. App điện thoại | 11/12 14:59 |
| [#47662](https://redmine.melonglobal.net/issues/47662) | SCR-TPL-02B Panel/Button có ảnh 「パネル・ボタン」 — Máy chủ ảnh phản hồi chậm quá ngưỡng: lưu panel kết thúc bằng báo lỗi, màn không bị treo | New | #47545 | F. Media, upload & job nền | 11/12 14:14 |
| [#47661](https://redmine.melonglobal.net/issues/47661) | API lưu tin ảnh: thiếu ảnh trả nội dung lỗi khác nhánh base | New | #47545 | F. Media, upload & job nền | 11/12 14:14 |
| [#47660](https://redmine.melonglobal.net/issues/47660) | Template v2 パネル: tạo mới mẫu tin lỗi do thiếu ảnh thì còn dòng template không tên, không panel (có s… | New | #47545 | F. Media, upload & job nền | 11/12 14:13 |
| [#47659](https://redmine.melonglobal.net/issues/47659) | [Nghi testcase] Chưa chấm được đối chứng base 51575: ảnh đã chép lên máy chủ ảnh thì base vẫn lưu OK… | New | #47545 | F. Media, upload & job nền | 11/12 14:13 |
| [#47658](https://redmine.melonglobal.net/issues/47658) | API save-step-message: lưu tin ảnh có vùng tap thì luôn HTTP 500 "登録できませんでした" | New | #47545 | F. Media, upload & job nền | 11/12 14:10 |
| [#47657](https://redmine.melonglobal.net/issues/47657) | Tin chào mừng: lưu tin ảnh thư viện có vùng tap thì HTTP 500 「登録できませんでした」 | New | #47545 | F. Media, upload & job nền | 11/12 14:09 |
| [#47656](https://redmine.melonglobal.net/issues/47656) | Mẫu tin v1 sửa: bật リッチメッセージ khi ảnh vắng ở máy lưu thì báo 「領域設定が間違っています」, không lưu được | New | #47545 | F. Media, upload & job nền | 11/12 14:09 |
| [#47655](https://redmine.melonglobal.net/issues/47655) | Template v2 パネル「画像」: máy chủ ảnh trả lời chậm 60s thì màn lưu chờ quá mức timeout Dev công bố | New | #47545 | F. Media, upload & job nền | 11/12 14:09 |
| [#47645](https://redmine.melonglobal.net/issues/47645) | Job không quét ảnh bot do lỗi trùng tên cột truy vấn | New | #46631 | F. Media, upload & job nền | 11/12 11:43 |
| [#47644](https://redmine.melonglobal.net/issues/47644) | Tải ảnh bị ngắt vẫn lưu file dở và cập nhật đường dẫn | New | #46631 | F. Media, upload & job nền | 11/12 11:43 |

### Parent đổi trạng thái (2)

| Parent | Tiêu đề | Lúc 10:27 | Nay |
|---|---|---|---|
| [#47561](https://redmine.melonglobal.net/issues/47561) | [AI][Bug Exception] Gộp 3 lỗi: TemplateV2Service saveButton() (dòng 673, 851) + ConversationService getFriend() (dòng 211) | Fix done - Đợi test | Closed |
| [#47177](https://redmine.melonglobal.net/issues/47177) | Sửa logic thành upload theo từng phần đối với các trường hợp upload quá 100MB ví dụ như video, audio, ... => để ko quá 100MB | Feedback | Đang fix |

### Parent / cụm không còn bug mở (2)

- [#45229](https://redmine.melonglobal.net/issues/45229) → cụm **K. Sprint #45229** không còn bug mở ([#47629](https://redmine.melonglobal.net/issues/47629), [#47628](https://redmine.melonglobal.net/issues/47628) được AI Reader đóng lúc 11/12 11:15).
- [#39532](https://redmine.melonglobal.net/issues/39532) Update Hủy hợp đồng/Xóa liên kết/ Xóa account Lme → cả 3 bug ([#42919](https://redmine.melonglobal.net/issues/42919), [#46555](https://redmine.melonglobal.net/issues/46555), [#42789](https://redmine.melonglobal.net/issues/42789)) được Ngọc Ánh đóng lúc 11/12 10:58.

## Thay đổi 10/12/2026 → 11/12/2026 10:27 (bản trước)

Ngày 10/12 có 129 bug đang mở, nay còn 111.

### Đã đóng (19)

| ID | Tiêu đề bug | Trạng thái 10/12 | Trạng thái nay | Người đóng | Lúc (giờ VN) |
|---|---|---|---|---|---|
| [#47578](https://redmine.melonglobal.net/issues/47578) | [API friend infor field] Không phân trang 9 field mặc định | Fix done - Đợi test | Closed | Bùi Pháp | 11/12 08:47 |
| [#47465](https://redmine.melonglobal.net/issues/47465) | Chat mới: tên hội thoại bị ẩn ở màn hình 1366 × 768 | Fix done - Đợi test | Closed | AI Auto test Lme | 11/12 10:11 |
| [#46854](https://redmine.melonglobal.net/issues/46854) | AdSendLogCleanupTask: phân vùng vừa tách từ pmax mà đã quá hạn không bị xoá trong cùng lượt, hôm sau còn báo sai "trượt lịch" | New | Closed | Kim Cúc | 10/12 18:37 |
| [#45894](https://redmine.melonglobal.net/issues/45894) | [Xóa media] Bot đã xóa nhưng mở link ảnh trước khi xóa bot vẫn xem được ảnh | Reject | Closed | Ngô Thúy Ngần | 11/12 08:59 |
| [#44716](https://redmine.melonglobal.net/issues/44716) | [Error List] Xem detail tin nhắn gửi payload html thì bị hiển thị alert | New | Closed | Ngô Thúy Ngần | 11/12 08:59 |
| [#43145](https://redmine.melonglobal.net/issues/43145) | [Ads Web] Không hiển thị được avt default của LINE USER | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:43 |
| [#42798](https://redmine.melonglobal.net/issues/42798) | Kết bạn qua link đo lường có click cả Google lẫn Meta: job xếp hàng gửi cho CẢ HAI nền tảng thay vì chỉ nền tảng của click mới nhất | Re-open | Closed | Kim Cúc | 10/12 18:38 |
| [#42796](https://redmine.melonglobal.net/issues/42796) | Hàng đợi conversion lưu email và số điện thoại của bạn bè ở dạng rõ (không băm) | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:38 |
| [#42795](https://redmine.melonglobal.net/issues/42795) | Job gán click quảng cáo của người khác cho người kết bạn trong vòng 2 phút (click /fl/ không gắn với đúng người, không đánh dấu đã dùng) | Re-open | Closed | Kim Cúc | 10/12 18:38 |
| [#42654](https://redmine.melonglobal.net/issues/42654) | [Ads] UI, màu text placeholder  ở tab 送信ログ sai màu | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:45 |
| [#42608](https://redmine.melonglobal.net/issues/42608) | [Ads] Tab lịch sử chưa hiển thị đúng avt của user | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:44 |
| [#42540](https://redmine.melonglobal.net/issues/42540) | [Asd] Bug UI - Meta | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:47 |
| [#42368](https://redmine.melonglobal.net/issues/42368) | Link đo lường /fl vẫn ghi click quảng cáo khi bot không có kết nối dùng được (chưa kết nối / chỉ kết nối lỗi / đã ngắt) | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:47 |
| [#42285](https://redmine.melonglobal.net/issues/42285) | Chưa giới hạn điểm khởi phát: nút 「広告コンバージョン」 dùng được ở mọi màn (ステップ配信, タグ, 自動応答…), khối có sẵn ở điểm không được phép không bị cảnh báo/bỏ khi lưu | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:48 |
| [#42239](https://redmine.melonglobal.net/issues/42239) | Màn あいさつメッセージ (新規友だち用) chưa có link đo lường LME và ghi chú 広告API連携: ô URL vẫn là link line.me | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:49 |
| [#42191](https://redmine.melonglobal.net/issues/42191) | [Ads]  Modal 送信先の広告アカウントを選択 không hiển thị tên account quảng cáo | Feedback | Closed | Kim Cúc | 10/12 18:50 |
| [#42168](https://redmine.melonglobal.net/issues/42168) | Tab 媒体連携 vẫn còn khối 「広告に設定する友だち追加リンク」 (select 対象のコンバージョン, 2 card 計測用リンク/通常の友だち追加リンク, 2 nút コピー) dù DC-12/DC-14 đã bỏ | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:50 |
| [#42154](https://redmine.melonglobal.net/issues/42154) | [Ads] Add menu sai chỗ | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:50 |
| [#42153](https://redmine.melonglobal.net/issues/42153) | [Ads] Chưa add phân quyền ở màn admin/setting-role-access | Fix done - Đợi test | Closed | Kim Cúc | 10/12 18:51 |

### Rời khỏi danh sách vì đổi tracker (2)

| ID | Tiêu đề | Trạng thái | Tracker hiện tại |
|---|---|---|---|
| [#46025](https://redmine.melonglobal.net/issues/46025) | Merge code #41568: Modal thông báo thẻ thanh toán sắp hết hạn vào branch code đã nâng version php 8.5 và laravel 13 | Fix done - Đợi test | Feature |
| [#42837](https://redmine.melonglobal.net/issues/42837) | [error-list-v2] detail error: hien thi sai 友だち名 | New | Bug tự detect |

### Bug mới phát sinh (3)

| ID | Tiêu đề bug | Trạng thái | Parent | Cụm |
|---|---|---|---|---|
| [#47629](https://redmine.melonglobal.net/issues/47629) | download-img-info trả 404 khi id sai định dạng | New | #45229 | K. Sprint #45229 (folder này) |
| [#47628](https://redmine.melonglobal.net/issues/47628) | Image rich menu: tải 1 ảnh mở tab mới thay vì tải file (có sẵn từ base) | New | #45229 | K. Sprint #45229 (folder này) |
| [#47626](https://redmine.melonglobal.net/issues/47626) | [Upload image] Upload vidoe dưới 200MB( 195MB) hệ thống báo lỗi | Fix done - Đợi test | #47177 | F. Media, upload & job nền |

### Đổi trạng thái (1)

| ID | Tiêu đề bug | 10/12 | 11/12 |
|---|---|---|---|
| [#47476](https://redmine.melonglobal.net/issues/47476) | Header chat mới: tên trong chip phụ trách biến mất ở 1280 × 720 | New | Fix done - Đợi test |
