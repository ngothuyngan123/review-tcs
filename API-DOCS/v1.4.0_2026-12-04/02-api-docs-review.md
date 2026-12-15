# 02 — Review docs Public API v1 · bản `1.4.0` (`04/12/2026`) — Đặc tả bổ sung Booking & Form response · phạm vi review: Lesson + Salon

> Report cho Leader đọc. File này do `/review-docs-api` sinh ra, nằm ở `API-DOCS/v1.4.0_2026-12-04/`.
> **Không lệnh nào đọc hoặc chặn theo file này.** Docs sai hoặc thiếu thì Leader gửi câu hỏi ở §9 cho WSSJ/dev, rồi cập nhật [public-api-spec.md](../../spec-features/api-public/public-api-spec.md) theo bản đã chốt.
> Chạy lại `/review-docs-api` trên cùng bản → **giữ nguyên** cột `Quyết định Leader` đã điền (merge theo mã `DOC-*`), chỉ thêm dòng mới.
>
> **Thứ tự section = thứ tự ưu tiên review:** ① §2 mâu thuẫn trong docs (cả ví dụ) · ② §3 khớp spec · ③ §4 chưa rõ / dễ hiểu sai · ④ §5 dễ đọc · sau đó mới tới phần ưu tiên thấp (§6 – §8).
>
> **Cập nhật 11/12 — dev đã sửa theo report này ở bản `api_v2_booking_v3.html` (1.4.0, cập nhật 11/12/2026):** 39 / 44 điểm đã sửa / đã trả lời · 3 sửa một phần (`DOC-CLEAR-2`, `-4`, `-15`) · 2 chưa sửa (`DOC-UX-5`, `DOC-VER-2`). Trạng thái ghi ở cột `#` của từng dòng: `đã sửa — L<n> bản 11/12` (`L<n> bản 11/12` = dòng trong `spec-features/api-public/docs/api_v2_booking_v3_v1.4.0.html`). Điểm còn mở + điểm mới phát sinh: [v1.4.0_2026-12-11/02-api-docs-review.md](../v1.4.0_2026-12-11/02-api-docs-review.md).
>
> **Cách đọc bảng:** `L<n>` = số dòng trong `spec-features/api-public/docs/api_v2_booking_v2_v1.4.0.html`; `L<n> bản cũ` = dòng trong `api_v2_booking_v1.html` (bản bổ sung 06/10/2026); `L<n> gốc` = dòng trong tài liệu gốc `api-detail-spec_vi_new.html` (bản 1.3.0, 21/11/2026).
> Bảng có **Chỗ A / Chỗ B**: 2 chỗ nói khác nhau → **Mâu thuẫn là gì** giải thích bằng lời thường → **(A)** và **(B)** là 2 hướng sửa, Leader chọn 1.
> Cột `Quyết định Leader` để trống cho Leader ghi (vd `Theo (A)` · `Theo (B)` · `Khác: …`).
>
> **Leader bỏ khỏi report 09/12** (mã không dùng lại):
> - `DOC-SPEC-2` — không cần sửa nhãn 「アクションを実行する」 của `run_actions`.
> - `DOC-SPEC-3` — API làm giống admin đặt hộ trên web: bỏ tick 「コース所要時間を基準に終了時間を設定」 thì nhập giờ kết thúc tự do.
> - `DOC-SPEC-6` — không cần: `user_name` không phải theo cài đặt hiển thị tên khách.
> - `DOC-INT-12` · `DOC-SPEC-5` · `DOC-CLEAR-13` · `DOC-SEC-1` · `DOC-CODE-12` · `DOC-CODE-13` — ngoài phạm vi: lần này chỉ review Lesson + Salon, không review `/forms/responses`.

## 0. Nguồn

| Trường | Giá trị |
|---|---|
| Docs mới | `spec-features/api-public/docs/api_v2_booking_v2_v1.4.0.html` · bản `1.4.0` (nháp, 04/12/2026; changelog ⑦ ⑧ ghi thêm ngày 09/12/2026) · nguồn gốc `API-DOCS/api_v2_booking_v2.html` |
| Phạm vi review | Lesson booking (5 endpoint) + Salon booking (5 endpoint) + object / bảng giá trị dùng chung. `GET /forms/responses` **ngoài phạm vi** lần này (Leader 09/12) |
| Docs cũ (diff) | `spec-features/api-public/docs/api_v2_booking_v1.html` · bản bổ sung 06/10/2026, **không có số bản** (copy từ `API-DOCS/api_v2_booking_v1.html`). Không có bản nào cùng loạt mang số bản nhỏ hơn 1.4.0; các file 1.3.0 là tài liệu gốc (không có endpoint booking) nên chọn bản bổ sung cùng loạt để diff |
| Tài liệu gốc tham chiếu | `spec-features/api-public/docs/api-detail-spec_vi_new.html` · bản `1.3.0` (21/11/2026) — docs 1.4.0 dẫn "tài liệu gốc 1.3.0" cho xác thực, mã lỗi, phân trang, idempotency |
| Report bản trước | Không có cho loạt booking (các folder `API-DOCS/v1.3.0_*` là review tài liệu gốc) |
| Spec đối chiếu | [lesson-booking](../../spec-features/admin/lesson-booking/): `feature-spec.md` BR-20, 21, 26, 28, 29, 44, 48, 49, P07, P11, P13, P30 · `logic-spec` §9.2 bước 7 · `ui-spec.md` L1318, L1322, L1425 · `db-mapping` U-09<br>[salon-booking](../../spec-features/admin/salon-booking/): `feature-spec.md` §2.2 予約追加, BR-03, BR-11 · `db-mapping` `calendar_salon`, §5.4, §6.1, §6.7<br>Spec reverse-engineer **không phải oracle**: rule chỉ có ở spec thì ghi `(spec reverse, cần kiểm chéo)` |
| Kho TCs đối chiếu | `kho-tcs/fa019-datlichbaihoc-レッスン予約.md` · `kho-tcs/fa020-datlichsalon-サロン・面談予約.md` (MT-07, MT-08, MT-10, MT-12, MT-13, MT-20, MT-27, MT-39 — đều `✅ ĐÃ CHỐT`). Kho chỉ dùng làm ghi chú, không làm căn cứ "Trái" |
| Trạng thái code | Route `/v1/*` **chưa có trong source** ([public-api-spec.md §0](../../spec-features/api-public/public-api-spec.md)) → mọi hành vi trong docs chỉ là expected, chưa có chứng cứ chạy thật. Chưa có kết quả chạy do human dán |
| File phụ | `_api-inventory.md` · `_api-diff.md` · `_api-check.md` (cùng folder, do script sinh, không sửa tay; script chạy trên cả docs, gồm `/forms/responses`). `_api-check.md` mục 5 (2 dòng) và mục 6 (4 dòng) là **báo nhầm của script** — đã mở L773–L779, L1339 và các khối object: body mẫu khớp curl, object có tên kiểu (`BookingSettings`, `LessonBooking`, `SalonBooking`) bị script hiểu là lệch kiểu |
| Input thiếu | Bản bổ sung 06/10/2026 không có số bản (diff ghi `bản ?`) · chưa có kết quả chạy thật · spec lesson / salon là spec reverse |

---

## 1. Tóm tắt

| Hạng mục | Số liệu |
|---|---|
| Phạm vi đã rà | 10 endpoint (Lesson 5 + Salon 5) · ~227 dòng param/field · 19 khối JSON ví dụ + 2 body request · 2 tính năng đối chiếu spec (Lesson · Salon) |
| Check máy | JSON lỗi 0 · phân trang lệch 0 · epoch lệch năm 0 (docs không dùng epoch) · anchor hỏng 0 · code tabs lệch 2 (báo nhầm) · ví dụ ↔ bảng field lệch 4 (báo nhầm) · dữ liệu mẫu lệch 0 · mảng ↔ phân trang lệch 0. Rà tay phát hiện thêm 7 điểm ví dụ bất hợp lý mà máy không bắt được (§2) |
| ① – ④ trọng tâm | INT 12 (quy tắc 5 · ví dụ 7) · SPEC 3 (3 đã chốt) · CLEAR 18 · UX 6 |
| Leader đã chốt | 3 / 44 — DOC-SPEC-1 (docs sửa nhãn theo GUI) · DOC-SPEC-4 (docs liệt kê đủ trường hợp không ghi friend info) · DOC-SPEC-7 (Lesson đổi tên thành レッスン予約) — 09/12 · bỏ khỏi report 09/12: DOC-SPEC-2, DOC-SPEC-3, DOC-SPEC-6 + 6 mã ngoài phạm vi `/forms/responses` |
| Ưu tiên thấp | SEC 0 · RISK 3 · VER 2 · CODE 12 |
| Severity | `[BLOCKER] 0` · `[MAJOR] 10` · `[MINOR] 29` · `[NIT] 5` |
| Trạng thái ở bản 11/12 | 39 đã sửa / đã trả lời · 3 sửa một phần (`DOC-CLEAR-2`, `-4`, `-15`) · 2 chưa sửa (`DOC-UX-5`, `DOC-VER-2`). 3 điểm Leader chốt 09/12 (`DOC-SPEC-1`, `-4`, `-7`) đều đã sửa đúng |

---

## 2. ① Docs tự mâu thuẫn (`DOC-INT`)

> Đã rà 6 quy tắc chung của bản bổ sung (2.1 áp dụng từ tài liệu gốc · 2.2 ngày giờ / enum · bảng §3 · bảng giá trị §6 · mục 7 · changelog) × 10 endpoint Lesson + Salon + 19 khối JSON ví dụ + 2 body request.

| # | Loại | Chỗ A | Chỗ B | Mâu thuẫn là gì | (A) | (B) | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|
| DOC-INT-1<br>đã sửa — L1155 bản 11/12 | Quy tắc | **L853** · GET /salons, `stats.total_bookings`: "Số booking đang hiệu lực … approved + admin_booked + request_cancel"<br>**L520** · Reception `booked_count`: "approved + admin_booked + request_cancel" | **L1124** · /salons/work-schedules, cách tính giờ trống: "Trừ các booking đang hiệu lực … status request / approved / admin_booked / request_cancel" | Cùng cụm "booking đang hiệu lực" nhưng chỗ không có `request`, chỗ có. Client tính giờ trống của Salon không biết booking chờ duyệt có chiếm giờ nhân viên hay không → đặt chồng lên booking chờ duyệt, hoặc báo hết giờ sai. Lưu ý: quy tắc Leader đã chốt cho Salon / Lesson là "request không giữ suất" | Booking `request` không chiếm giờ → bỏ `request` khỏi L1124 (khớp L523 của Lesson: request "chưa tính vào booked_count") | Booking `request` chiếm giờ → giữ L1124, sửa L853 / L308 ghi rõ "đang hiệu lực" của stats khác với "chiếm giờ" | `[MAJOR]` | |
| DOC-INT-2<br>đã sửa — L498, L1132 bản 11/12 | Quy tắc | **L494** · /lesson-calendars/receptions, `to_date`: "cách from_date tối đa 31 ngày" · mặc định "from_date + 30 ngày"<br>**L1101** · /salons/work-schedules: giống | **L539** · lỗi receptions: "to_date cách from_date quá 31 ngày"<br>**L1094** · work-schedules: "tối đa 31 ngày / request"<br>**L261** · bảng §3: "≤ 31 ngày" | "Cách tối đa 31 ngày" cho phép 01/12 → 01/01 (32 ngày tính cả 2 đầu), còn "31 ngày / request" và mặc định "+30 ngày" lại là 31 ngày tính cả 2 đầu. Client gọi đúng biên có thể nhận 200 hoặc 422 tuỳ cách hiểu | Ghi 1 công thức: to_date − from_date ≤ 30 (31 ngày tính cả 2 đầu), sửa L494 / L1101 / L539 | Ghi to_date − from_date ≤ 31, sửa L1094 / L261 thành "32 ngày" và mặc định thành "+31 ngày" | `[MINOR]` | |
| DOC-INT-3<br>đã sửa (theo 400) — L738–L739, L788–L789 bản 11/12 | Quy tắc | **L728** · POST /lesson-calendars/create-bookings, `lmessage_friend_id`: "Bắt buộc khi selected_friend_type = friend … friend → 422"<br>**L766–L767** · lỗi riêng: 422 "lmessage_friend_id is required when …", "user_name is required when …" (Salon L1304–L1305 giống) | **L761** · lỗi riêng: 400 "calendar_id is required." (thiếu calendar_id / reception_id / selected_friend_type)<br>**L319 gốc** · tài liệu gốc 2.6: 400 khi "thiếu field/param bắt buộc ở cấp request" | Thiếu field bắt buộc ở cấp request lúc trả 400, lúc 422 tuỳ field. Client viết 1 nhánh "thiếu field = 400" sẽ không bắt được lỗi thiếu `lmessage_friend_id` / `user_name` | Đổi 2 lỗi thiếu có điều kiện sang 400 cho khớp tài liệu gốc 2.6 | Giữ 422, ghi ngoại lệ "thiếu field bắt buộc có điều kiện → 422" ở mục 2.1 và bảng 6.6 | `[MINOR]` | |
| DOC-INT-4<br>đã sửa — L1382 bản 11/12 | Quy tắc | **L769** · lỗi POST Lesson: 422 "form_answers[0].form_id 999 does not belong to this calendar." | **L1336** · lỗi POST Salon: 422 "Required question is not answered: form_id 483" cho "Thiếu câu trả lời câu hỏi bắt buộc; hoặc form_id không thuộc salon" | Cùng nguyên nhân "form_id không thuộc calendar / salon", Lesson có message riêng còn Salon dùng chung message "thiếu câu bắt buộc". Client Salon gửi nhầm form_id sẽ đọc lỗi là thiếu câu trả lời và tìm sai chỗ | Salon thêm dòng lỗi riêng giống Lesson | Lesson gộp về 1 message như Salon, và L739 ghi rõ message dùng chung | `[MINOR]` | |
| DOC-INT-5<br>đã sửa — L877, L947 bản 11/12 | Quy tắc | **L304** · LessonCalendarSummary `calendar_manager_name`: Có thể null "—"<br>**L375** · /lesson-calendars/detail: "—" | **L846** · SalonSummary `calendar_manager_name`: Có thể null "Có"<br>**L916** · /salons/detail: "Có"<br>**L1693** · 7.1: "Thống nhất tên field giữa Lesson và Salon" | Cùng tên field và mục 7.1 nói đã thống nhất giữa 2 loại, nhưng Lesson không null còn Salon có thể null. Client dùng chung 1 kiểu cho 2 loại sẽ lỗi khi gặp null. Cột `calendar_salon.manager_name` là NOT NULL (salon db-mapping) | Salon sửa về không null | Lesson sửa thành có thể null, ghi lý do | `[MINOR]` | |
| DOC-INT-6<br>đã sửa — L655–L672, L713 bản 11/12 | Ví dụ bất hợp lý | **L640** · /lesson-calendars/bookings Ví dụ 1: `calendar_id=142&from_date=2026-11-01&to_date=2026-11-30`<br>**L688**: "total_items": 2 (booking 3209, 3208) | **L692–L696** · Ví dụ 2 (khách 鈴木 一郎): booking 3215, course_id 300 「朝の英会話（60分）」 (khoá của calendar 142), "2026-11-29 09:00 ~ 10:00" | Booking 3215 thoả điều kiện lọc của Ví dụ 1 và theo quy tắc sắp "khung giờ mới nhất trước" (L592) phải đứng đầu, nhưng Ví dụ 1 không có. Người đọc không biết Ví dụ 1 bị rút gọn hay 3215 thuộc calendar khác | Ví dụ 1 thêm 3215 ở đầu, `total_items` 3 | Ví dụ 2 đổi sang ngày ngoài tháng 11/2026, hoặc ghi rõ là calendar khác / ví dụ tách rời | `[MINOR]` | |
| DOC-INT-7<br>đã sửa — L715, L249 bản 11/12 | Ví dụ bất hợp lý | **L700–L703** · Ví dụ 2 (booking 3215, không gắn friend): "status": "request", "payment_status": "unpaid", "form_answers": [] | **L442** · calendar 142: "approve_type": "auto"<br>**L437–L438** · câu 536, 537 "required": true<br>**L714** · admin đặt hộ → "admin_booked … payment_status = no_bill" | Calendar 142 duyệt tự động nên không có booking `request`; 2 câu bắt buộc mà `form_answers` rỗng; khách không phải friend chỉ tạo được bằng admin đặt hộ → phải là `admin_booked` / `no_bill`. Khung L245 lại nói "Booking có thể được tạo bởi người chưa là friend" — không rõ qua đường nào | Sửa ví dụ: status `admin_booked`, `no_bill`, có câu trả lời 536 / 537 | Nếu có đường cho người chưa là friend tự đặt thì L245 ghi rõ đường đó, và ví dụ dùng calendar duyệt tay | `[MINOR]` | |
| DOC-INT-8<br>đã sửa — L909 bản 11/12 | Ví dụ bất hợp lý | **L878** · GET /salons ví dụ (salon 278): "course_count": 5, "staff_count": 3 | **L988, L1008** · /salons/detail (salon 278): chỉ có dịch vụ 349, 538<br>**L1024, L1037**: chỉ có nhân viên 453, 454 | L851 và L941 đều nói tính cả dịch vụ ẩn; L852 nói `staff_count` "= số phần tử staff[] của /salons/detail". Số đếm 5 / 3 không khớp 2 / 2 và ví dụ detail không ghi là rút gọn | Sửa stats thành 2 / 2 | Bổ sung dịch vụ / nhân viên vào ví dụ detail, hoặc ghi chú ví dụ detail đã rút gọn | `[MINOR]` | |
| DOC-INT-9<br>đã sửa — L1112 bản 11/12 | Ví dụ bất hợp lý | **L1081** · /salons/detail (salon 278): "seasonal": 2026-07-01 → 2026-08-31 | **L1150, L1157, L1164** · /salons/work-schedules (salon 278) ngày 2026-12-12, 2026-12-13: "outside_season": false | L1118: `outside_season` = true khi ngày nằm ngoài khoảng theo mùa. Tháng 12 nằm ngoài 07–08 nên phải là true. Các booking 11–12/2026 của salon 278 (L1241, L1260, L1356) cũng nằm ngoài mùa | Sửa `outside_season` = true | Đổi `seasonal` thành mảng rỗng (không dùng mùa) hoặc khoảng chứa tháng 11–12 | `[MINOR]` | |
| DOC-INT-10<br>đã sửa — L531, L583–L584 bản 11/12 | Ví dụ ↔ docs | **L562–L563** · /lesson-calendars/receptions, reception 4410 (calendar 142): accept_from "2026-11-12T09:00", accept_until "2026-12-11T18:00" (mở trước 30 ngày, đóng 18:00 hôm trước) | **L577–L578** · reception 4411 (cùng calendar 142, cùng ngày): accept_from null, accept_until "2026-12-12T15:00" (= giờ bắt đầu)<br>**L527** · accept_from: "theo cài đặt 受付期間 của calendar" | 2 khung cùng calendar nhưng hạn nhận đặt lịch theo 2 quy tắc khác nhau, trong khi L527 nói đây là cài đặt của calendar. Spec lesson db-mapping U-09 cũng chỉ có cài đặt cấp calendar. Client không biết hạn tính theo calendar hay theo khoá học | Sửa 4411 cùng quy tắc với 4410 | Nếu 受付期間 cài riêng được theo khoá học thì L527 / L528 ghi rõ | `[MINOR]` | |
| DOC-INT-11<br>đã sửa — L829, L1414, L1657 bản 11/12 | Ví dụ ↔ docs | **L796–L799** · POST /lesson-calendars/create-bookings response: `form_answers` chỉ 2 câu, không có câu 538 (không bắt buộc, không gửi)<br>**L1363–L1365** · POST /salons/create-bookings: không có câu 913 | **L1607** · BookingFormAnswer `answer`: "Chuỗi rỗng "" nếu khách bỏ trống câu không bắt buộc"<br>**L663** · GET bookings Ví dụ 1: câu 538 có "answer": "" | GET trả câu bỏ trống dạng "", còn response của POST bỏ hẳn câu đó. Client so dữ liệu vừa tạo với GET sau đó sẽ thấy lệch | Ví dụ POST thêm câu bỏ trống với `answer` "" | L1607 ghi rõ: POST chỉ trả câu đã gửi, GET trả đủ câu | `[MINOR]` | |
| DOC-INT-13<br>đã sửa theo (B) — L1809 ① bản 11/12 | Ví dụ bất hợp lý | **L1757** · changelog ①: "ví dụ dùng chung bộ dữ liệu mẫu với tài liệu gốc" | **L418, L445, L997** · ví dụ booking dùng tag 112, 111, 201 (tổng cộng tag 111–114, 201–204)<br>**L777–L784 gốc** · GET /tags tài liệu gốc: chỉ tag 101–105, "total_items": 5 | Bot mẫu của tài liệu gốc chỉ có 5 tag 101–105, nhưng ví dụ booking dùng 8 tag khác. Client đối chiếu 2 tài liệu sẽ không tìm thấy các tag này | Đổi tag trong ví dụ booking về 101–105 | Bỏ câu "dùng chung bộ dữ liệu mẫu" hoặc nói rõ phạm vi dùng chung (friend, bot) | `[MINOR]` | |

---

## 3. ② Docs trái spec (`DOC-SPEC`)

### Phạm vi đối chiếu

| Endpoint / action | Spec + rule đã đọc | Kho đã đọc | Kết quả |
|---|---|---|---|
| `GET /lesson-calendars`, `/detail`, `/receptions`, `/bookings` | lesson-booking `feature-spec.md` BR-20, BR-21, BR-28 · `db-mapping` U-09 · form_type 1–5 | fa019 | Khớp: stats / `booked_count` nhóm {approved, admin_booked, request_cancel} (BR-20); form_type khớp 6.3. Trái → DOC-SPEC-7. Docs im lặng → DOC-CLEAR-10 |
| `POST /lesson-calendars/create-bookings` | lesson-booking BR-26, BR-28 / P11, BR-29, BR-44, BR-48, BR-49, BR-P07, BR-P13, BR-P30 · `logic-spec` §9.2 bước 7 · `ui-spec.md` L1318, L1322 | fa019 | Khớp: admin_booked / no_bill / amount = giá khoá học (BR-29, P13); full_slot bị ghi đè (BR-28 / P11); không kiểm số chỗ (P07); remind (P30); khách nhập tay không gửi tin (BR-26). Trái → DOC-SPEC-1, 4. Docs im lặng → DOC-CLEAR-5, 6, 19 |
| `GET /salons`, `/detail`, `/work-schedules`, `/bookings` | salon-booking `feature-spec.md` BR-03, BR-11 · `db-mapping` `calendar_salon`, §6.1, §6.7 | fa020 MT-07, MT-08, MT-12 | Khớp: loại 個人 có nhân viên 「運営者」 (BR-03). Docs im lặng → DOC-CLEAR-3, 12, 16, 18 |
| `POST /salons/create-bookings` | salon-booking `feature-spec.md` §2.2 予約追加 · `ui-spec.md` modal 予約追加 · `db-mapping` §5.4 | fa020 MT-10, MT-13, MT-20, MT-27, MT-39 | Khớp: chỉ chặn ngày nghỉ + thời gian bị chặn từ Google, không kiểm giờ làm / trùng booking (MT-13); giờ kết thúc nhập tự do như admin bỏ tick 「コース所要時間を基準に終了時間を設定」. Trái → DOC-SPEC-1, 4. Docs im lặng → DOC-CLEAR-7, 8, 9, 11 |
| Rule thuần API (phân trang, rate limit, idempotency, khoảng 31 ngày) | Chỉ có ở hợp đồng API | — | Spec không nói |

### Điểm trái spec (còn 0 / 3 — 3 đã chốt 09/12, dev đã sửa ở bản 11/12)

| # | Khía cạnh | Docs ghi | Spec / kho ghi | Khác nhau ở đâu | (A) | (B) | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|
| DOC-SPEC-1<br>đã sửa — L737, L1721, L1723–L1724 bản 11/12 | Câu chữ | **L1672–L1673** · bảng 6.6: friend = "LME 「友だちから選択」", guest = "LME 「名前を入力」"<br>**L727** · POST, `selected_friend_type`: "Tương ứng lựa chọn 「友だちから選択」 …" | Màn hình GUI: Lesson 「追加するお客様」 = 「エルメ上に表示されている」 / 「LINE公式アカウントに友だち追加していない」「または、エルメ上に表示されていない」; Salon 「予約を追加するお客様」 | Docs (L727, L1672–L1673) vẫn ghi 「友だちから選択」 / 「名前を入力」 — chưa khớp nhãn trên GUI | ✅ Leader chọn — docs đổi nhãn theo màn hình GUI | — | `[MINOR]` ✅ đã chốt 09/12 | Docs sửa nhãn theo màn hình GUI. |
| DOC-SPEC-4<br>đã sửa — L771, L1358 bản 11/12 | Logic | **L746** · POST Lesson, Friend info: "được ghi vào friend info của friend (trừ câu hỏi checkbox)"<br>**L1315** · POST Salon: giống | Web: chỉ ghi friend info khi khách là friend; bỏ qua câu trả lời rỗng, câu checkbox, câu không liên kết friend info, câu 日時 có giờ | Docs chỉ loại câu checkbox — còn thiếu câu trả lời rỗng, câu không liên kết friend info, câu 日時 có giờ | ✅ Leader chọn — docs liệt kê đủ các trường hợp không ghi như web | — | `[MINOR]` ✅ đã chốt 09/12 | Docs liệt kê đủ các trường hợp không ghi friend info. |
| DOC-SPEC-7<br>đã sửa — L138, L192, L282 bản 11/12 | Câu chữ | **L138** · tổng quan: "Lesson booking (予約カレンダー)"<br>**L192** · mục 1: giống<br>**L278** · /lesson-calendars: "calendar đặt lịch (予約カレンダー)" | GUI: tên tính năng Lesson là 「レッスン予約」 (予約カレンダー chỉ là tên 1 tab) | Docs (L138, L192, L278) vẫn gọi Lesson là 予約カレンダー | ✅ Leader chọn — docs đổi tên Lesson thành 「レッスン予約」 | — | `[MINOR]` ✅ đã chốt 09/12 | Docs đổi tên tính năng Lesson thành レッスン予約. |

---

## 4. ③ Chưa rõ / dễ khiến client hiểu sai (`DOC-CLEAR`)

> Nhóm (d) "nên / khuyến nghị": Không có điểm mới — `Idempotency-Key` "Khuyến nghị" (L721) đã nói bỏ trống thì không chống trùng; khuyến nghị kiểm `remaining` trước khi đặt (L750) đã được WSSJ nêu ở 7.4.

| # | Nhóm | Docs ghi | Client có thể hiểu sai thế nào | Cần làm rõ | Câu hỏi cho WSSJ / dev | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|
| DOC-CLEAR-1<br>đã sửa — L750, L759, L797–L800 bản 11/12 | (a) | **L740** · BookingFormAnswerInput `answer`: "checkbox → mảng các lựa chọn; datetime → YYYY-MM-DD HH:mm; loại khác → string" | Client gửi giá trị radio / checkbox không có trong `options`, hoặc gửi "2026-12-12" cho câu chỉ có ngày → không biết bị 422 hay được lưu nguyên giá trị lạ vào booking và friend info | Có kiểm theo `options` không · định dạng khi câu 日時 chỉ có ngày · sai kiểu mảng / chuỗi → 400 hay 422 · 1 `form_id` gửi 2 lần | `answer` của radio không thuộc options / checkbox gửi string / datetime thiếu giờ / form_id trùng → mã lỗi gì, hay lưu nguyên? | `[MAJOR]` | |
| DOC-CLEAR-2<br>sửa một phần — L739, L800, L1335 bản 11/12; còn hoa / thường → DOC-CLEAR-2 report 11/12 | (a) | **L729** · `user_name`: "Bắt buộc khi selected_friend_type = guest" (không ghi độ dài)<br>**L727** · `selected_friend_type`: friend / guest<br>**L1299–L1300** · `start_time` / `end_time`: "HH:mm" | Client gửi tên 300 ký tự, gửi "Friend" viết hoa, hoặc gửi "24:00" / "10:10" → không biết bị chặn hay được lưu / cắt | Độ dài tối đa `user_name` · enum có phân biệt hoa / thường · giờ có nhận 24:00 và có phải theo bước `setting_time_unit` không | `user_name` tối đa bao nhiêu ký tự, vượt thì 422 hay tự cắt? `"Friend"` → 200 hay 422? `start_time` "24:00" hoặc "10:10" khi `setting_time_unit` = 30 → ? | `[MINOR]` | |
| DOC-CLEAR-3<br>đã trả lời — L1237, L1239 bản 11/12 | (a) | **L1204** · SalonBooking `course_name`: "Tên hiện tại của dịch vụ"<br>**L1206** · `staff_name`: "Tên hiện tại của nhân viên" | Dịch vụ / nhân viên đã xoá (spec salon BR-11 cho xoá khi chỉ còn booking quá khứ) → client không biết booking cũ trả tên gì; nếu trả "指定なし" thì dễ hiểu nhầm là booking không chỉ định | Giá trị `course_id` / `course_name` / `staff_name` khi dịch vụ / nhân viên đã xoá | Booking của dịch vụ / nhân viên đã xoá trả `course_name`, `staff_name` thế nào? | `[MINOR]` | |
| DOC-CLEAR-4<br>sửa một phần — L1349 (Salon) bản 11/12; POST Lesson chưa có → DOC-CLEAR-4 report 11/12 | (b) | **L1302** · POST Salon, `staff_id`: "Salon chỉ có 1 nhân viên → luôn gán nhân viên đó, bỏ qua giá trị gửi lên"<br>**L1330** · lỗi: 404 "Staff not found: 999" | Salon 1 nhân viên, client gửi `staff_id` 999 → không biết được tạo (bỏ qua) hay 404. Docs cũng không nói thứ tự kiểm khi 2 POST có nhiều lỗi cùng lúc | Lỗi nào thắng · thứ tự kiểm của 2 POST | Salon 1 nhân viên + `staff_id` không tồn tại → 200 hay 404? Gửi đồng thời ID sai + thiếu câu bắt buộc → lỗi nào trả trước? | `[MINOR]` | |
| DOC-CLEAR-5<br>đã sửa — L764, L1351 bản 11/12; phát sinh DOC-SPEC-8 report 11/12 | (c) | **L715** · khung tác dụng phụ: "chạy action và gửi message tự động của calendar / khoá học"<br>**L1287** · Salon: "của salon / dịch vụ / nhân viên"<br>**L1659–L1666** · bảng 6.5: không có key nào cho admin đặt hộ | Client không biết tin nào sẽ tới friend: action của calendar và của khoá học chạy cả 2 hay khoá học đè calendar; chạy key `on_auto_approve`, `on_approve` hay `after_booking`. Có thể nhận 2 tin trùng hoặc thiếu tin. Spec lesson BR-44: action cấp khoá học đè cấp lịch; kho salon MT-10 (✅): action riêng dịch vụ / nhân viên ưu tiên hơn action chung | Danh sách action / message chạy khi `run_actions` = true, thứ tự ưu tiên | `run_actions` = true chạy những key nào của BookingSettings và ItemActions? Calendar và khoá học cùng cài thì chạy cả 2 hay khoá học đè? | `[MAJOR]` | |
| DOC-CLEAR-6<br>đã sửa — L770 bản 11/12 | (c) | **L731** · `run_actions`: "true → chạy action và gửi message tự động" (không nhắc hạn mức gửi) | Bot gói Free đã gửi gần hết hạn mức tháng: client không biết POST trả 403 `quota_exceeded`, hay vẫn tạo booking mà tin không đi, hay vẫn gửi vượt. Spec lesson BR-48: mỗi tin tăng `free_send_count` | Tin do `run_actions` có tính hạn mức Free không; hết hạn mức thì POST làm gì | Bot Free hết hạn mức, POST với `run_actions` = true → mã lỗi gì, booking có được tạo không? | `[MAJOR]` | |
| DOC-CLEAR-7<br>đã sửa — L1357 bản 11/12; phát sinh DOC-CLEAR-21 report 11/12 | (c) | **L1314** · POST Salon: "salon có cài phân công nhân viên … mà không truyền staff_id → action / message không chạy lúc tạo, dù run_actions = true" | Client tưởng sẽ không bao giờ có tin, hoặc tưởng `staff_id` 0 trong response là kết quả cuối. Spec salon §2.2: tạo booking xong đẩy job `CalendarSalonStaffAssignmentAdmin`; kho salon MT-20 (✅): phân bổ nhân viên bằng job chạy sau | Sau khi job phân bổ: `staff_id` đổi, tin có gửi không, client lấy kết quả ở đâu | Salon tự phân bổ: response trả `staff_id` gì; bao lâu sau phân bổ xong; tin / action có gửi sau khi phân bổ không (khi `run_actions` = true)? | `[MAJOR]` | |
| DOC-CLEAR-8<br>đã sửa — L1247, L1347 bản 11/12 | (c) | **L1213** · SalonBooking `payment_amount`: "= giá dịch vụ + phụ thu nhân viên (staff_bill)"<br>**L1311** · POST Salon: giống | Booking không chỉ định nhân viên, hệ thống phân bổ sang nhân viên có phụ thu: client cộng `staff_bill` vào tổng tiền, nhưng kho salon MT-39 (✅) chốt booking phân bổ ngẫu nhiên không tính phí nhân viên → client báo sai số tiền | Công thức `payment_amount` khi nhân viên do hệ thống phân bổ | Booking được phân bổ sang nhân viên có `staff_bill` 1000 → `payment_amount` có cộng 1000 không? | `[MAJOR]` | |
| DOC-CLEAR-9<br>đã sửa — L1350, L1646 bản 11/12 | (c) | **L1596** · BookingSettings `limit_per_customer`: "Chỉ Salon. Số booking tối đa mỗi khách" (POST Salon không nhắc) | Client không biết POST đặt hộ có bị chặn khi khách đã đủ số booking, và booking tạo qua API có tính vào giới hạn khi khách tự đặt qua LINE sau đó không. Kho salon MT-13 (✅): admin đặt hộ không bị chặn nhưng booking vẫn tính vào giới hạn | Quan hệ POST ↔ `limit_per_customer` | Khách đã có số booking = `limit_per_customer` → POST Salon có 422 không? Booking tạo qua API có tính vào giới hạn không? | `[MINOR]` | |
| DOC-CLEAR-10<br>đã sửa — L1672 bản 11/12 | (e) | **L1622** · bảng 6.1 (dùng chung Lesson / Salon), `full_slot`: "Khung giờ đã đầy — khách đăng ký nhận thông báo khi có chỗ trống" | Client Salon viết nhánh xử lý `full_slot` không bao giờ xảy ra. Kho salon MT-07 (✅): Salon không có 通知受取希望; status 3 của Salon nghĩa khác (キャンセルリクエスト中) | Ghi rõ `full_slot` chỉ có ở Lesson | /salons/bookings có bao giờ trả `full_slot` không? | `[MINOR]` | |
| DOC-CLEAR-11<br>đã sửa — L1338 bản 11/12; phát sinh DOC-INT-14 report 11/12 | (c) | **L944** · Staff: "Chỉ gồm nhân viên chưa xoá và đang hiển thị trên trang đặt lịch"<br>**L1095** · work-schedules: cùng điều kiện | Nhân viên ẩn không có trong `staff[]` nên client không lấy được ID, nhưng admin vẫn đặt được cho nhân viên ẩn (kho salon MT-13 ✅). Client giữ `staff_id` cũ của nhân viên vừa bị ẩn không biết POST trả 404 hay tạo được | POST Salon với nhân viên đang ẩn | POST Salon với `staff_id` của nhân viên đang ẩn → 200 hay 404 "Staff not found"? | `[MINOR]` | |
| DOC-CLEAR-12<br>đã sửa — L1246, L1687 bản 11/12; phát sinh DOC-CLEAR-22 report 11/12 | (c) | **L1631–L1633** · bảng 6.2 `payment_status`: unpaid / paid / no_bill | Khách chọn 現地決済 (thanh toán tại chỗ): client thấy `unpaid`, tưởng khách chưa trả online và gửi nhắc thanh toán nhầm. Kho salon MT-12 (✅): 現地決済 lưu ở `payment_time` = 2 | 現地決済 hiện ra sao trong API | Booking chọn 現地決済 trả `payment_status` gì; có field nào phân biệt với "chưa thanh toán online" không? | `[MINOR]` | |
| DOC-CLEAR-14<br>đã sửa — L774, L1360 bản 11/12 | (c) | **L728** · POST, `lmessage_friend_id`: "Friend được đặt lịch" (không nói trạng thái friend) | Friend đã chặn LINE OA hoặc bị LME chặn: client không biết POST tạo được booking không, tin `run_actions` có gửi không | POST với friend chặn / bị chặn / đã xoá | `lmessage_friend_id` của friend đã chặn OA / bị chặn trên LME / đã xoá → 200, 404 hay 422? Tin `run_actions` xử lý ra sao? | `[MINOR]` | |
| DOC-CLEAR-15<br>sửa một phần — L1378 (end = start → 422) bản 11/12; end < start vẫn qua ngày → DOC-CLEAR-15 report 11/12 | (e) | **L1300** · POST Salon, `end_time`: "end_time ≤ start_time → booking kết thúc vào ngày hôm sau (ví dụ 22:00 ~ 01:00)" | Client gửi nhầm `end_time` = `start_time` (10:00 ~ 10:00) sẽ tạo booking 24 tiếng, chặn lịch nhân viên cả ngày. Trong khi admin đặt hộ trên web báo lỗi 「開始時間は終了時間よりも前の時間を設定して下さい」 khi giờ kết thúc ≤ giờ bắt đầu (kho TC-SLN-104, nguồn corpus, chưa chốt) — API làm giống admin đặt hộ thì lẽ ra cũng chặn | giờ kết thúc ≤ giờ bắt đầu: chặn 422 như web, hay cố ý cho thành booking qua ngày; `end_time` = `start_time` xử lý thế nào | Admin đặt hộ trên web chặn giờ kết thúc ≤ giờ bắt đầu; API có chặn giống (422) không, hay cố ý cho đặt qua ngày? `end_time` = `start_time` → 422 hay booking 24 giờ? | `[MAJOR]` | |
| DOC-CLEAR-16<br>đã sửa — L1240, L1221 bản 11/12 | (e) | **L1207** · SalonBooking `booking_date`: "YYYY-MM-DD HH:mm ~ HH:mm" | Booking 22:00 ~ 01:00: chuỗi không có ngày kết thúc, client tưởng giờ bị ngược; lọc `from_date` / `to_date` theo ngày bắt đầu hay ngày kết thúc cũng chưa rõ. DB salon có cột `end_date_booking` | Cách biểu diễn booking qua ngày; filter theo ngày nào | Booking qua nửa đêm trả `booking_date` thế nào? `from_date` = ngày hôm sau có lấy được booking này không? | `[MINOR]` | |
| DOC-CLEAR-17<br>đã sửa — L1216–L1217, L1221 bản 11/12 | (e) | **L1184** · /salons/bookings `from_date`: "Lọc theo ngày đặt lịch (booking_date)" | "Ngày đặt lịch" có thể hiểu là ngày khách bấm đặt (`created_at`). Lesson có câu L602 nói rõ không phải `created_at`, Salon không có | Thêm câu giống L602 | /salons/bookings lọc theo ngày diễn ra hay `created_at`? | `[MINOR]` | |
| DOC-CLEAR-18<br>đã sửa — L1148, L1338 bản 11/12 | (e) | **L1117** · work-schedules `staff_name`: "Salon chỉ có 1 nhân viên → "運営者""<br>**L1302** · POST: "Salon chỉ có 1 nhân viên → luôn gán nhân viên đó" | "Salon chỉ có 1 nhân viên" có thể là salon loại 個人 (spec salon BR-03: tự tạo nhân viên 「運営者」) hoặc salon loại スタッフ chỉ còn 1 người. API không trả loại salon nên client không phân biệt được; tên 「運営者」 cũng khác `staff_name` ở /salons/detail | Định nghĩa "chỉ 1 nhân viên"; trả loại salon | "Salon chỉ có 1 nhân viên" là loại 個人, hay mọi salon còn đúng 1 nhân viên? Có thêm field loại salon vào /salons/detail không? | `[MINOR]` | |
| DOC-CLEAR-19<br>đã sửa — L725, L771, L1323 bản 11/12 | (e) | **L746** · POST Lesson, Friend info: "kể cả action gắn với lựa chọn của friend info đó" | Câu này không nói có phụ thuộc `run_actions` không. Client gửi `run_actions` = false để không gửi gì, nhưng action của friend info (gắn tag, gửi tin…) vẫn chạy → friend vẫn nhận tin | Action friend info có chạy khi `run_actions` = false không | `run_actions` = false: action gắn với lựa chọn friend info có chạy không, có gửi tin không? | `[MAJOR]` | |

---

## 5. ④ Dễ đọc (`DOC-UX`)

| # | Vị trí | Hiện tại | Gợi ý sửa | Severity | Quyết định Leader |
|---|---|---|---|---|---|
| DOC-UX-1<br>đã sửa — L544, L1166 bản 11/12 | **L539** · lỗi receptions<br>**L1135** · lỗi work-schedules | from_date > to_date dùng chung message "Date range must not exceed 31 days" — đọc message tưởng khoảng quá dài | Tách message "from_date must be <= to_date" như **L637** / **L1224** / **L1438** | `[NIT]` | |
| DOC-UX-2<br>đã sửa — L1236, L1238 bản 11/12 | **L1203 / L1205** · SalonBooking `course_id` / `staff_id`: "0 hoặc null nếu không chỉ định" | Một trạng thái "không chỉ định" ghi 2 kiểu (0 hoặc null), client phải kiểm cả 2 → dễ sót | Chọn 1 giá trị duy nhất (0 hoặc null) và ghi rõ | `[MINOR]` | |
| DOC-UX-3<br>đã sửa — L235, L262, L267, L539, L1329 bản 11/12 | **L532–L539** · lỗi receptions: không có dòng `limit` ≤ 0 (L316 / L634 có)<br>**L1293** · Salon `Idempotency-Key`: thiếu "Bỏ trống → không chống tạo trùng" (L721 Lesson có)<br>**L231** · "Endpoint danh sách … đều trả khối pagination" nhưng work-schedules "Phân trang: không" (L1094)<br>**L250–L268** · bảng §3 không có cột Idempotency | Các mục cùng loại viết không đều nhau, người đọc phải so chéo | Bổ sung cho đồng bộ giữa các endpoint | `[NIT]` | |
| DOC-UX-4<br>đã sửa — L1380 bản 11/12 | **L1334** · POST Salon: 422 "指定された日時には休業日が設定されています。" | Message của app đầy đủ: 「指定された日時には休業日が設定されています。休業日に予約を追加することはできませんので、休業日設定を削除してください。」 (kho salon MT-13) — docs cắt mất phần hướng dẫn | Ghi đủ message như app, hoặc ghi rõ API trả bản rút gọn | `[NIT]` | |
| DOC-UX-5<br>chưa sửa bản 11/12 → DOC-UX-5 report 11/12 | **L872** · Salon dùng `calendar_id` làm ID salon<br>**L1757** ⑦ · POST `/salons/create-bookings` ≠ GET `/salons/bookings` | Tên `calendar_id` cho salon dễ nhầm với calendar Lesson; 2 path khác nhau cho cùng tài nguyên booking | Cân nhắc `salon_id`; ghi chú cạnh 2 path để người đọc không nhầm | `[NIT]` | |
| DOC-UX-6<br>đã sửa — L531–L532 bản 11/12 | **L527–L528** · `accept_from` / `accept_until`: "theo cài đặt 受付期間" | Màn LME ghi nhãn 「受付期限」 với 「受付開始」 / 「受付終了」 (lesson `ui-spec.md` L1425) — người vận hành tìm 受付期間 không thấy | Dùng nhãn trên màn | `[NIT]` | |

---

## 6. Bảo mật & rủi ro (`DOC-SEC` · `DOC-RISK`) — ưu tiên thấp

> Chạy nhẹ. Bot A ↔ B: mọi param ID đều ghi "thuộc bot khác → 404" (bảng "Param kiểu ID" trong `_api-inventory.md`) — không phát hiện lệch. `DOC-SEC`: không phát hiện trong phạm vi Lesson + Salon.

| # | Chỗ A | Chỗ B | Vấn đề là gì | (A) | (B) | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|
| DOC-RISK-1<br>đã sửa — L230 bản 11/12; phát sinh DOC-RISK-4 report 11/12 | **L721** · POST Lesson `Idempotency-Key`: "≤ 100 ký tự (tài liệu gốc 2.9)"<br>**L715** · "Luôn dùng Idempotency-Key khi có retry để tránh tạo trùng booking" | **L416 gốc** · tài liệu gốc 2.9: "Nếu lần đầu treo quá 60 giây, server giải phóng key và thực thi lại." | POST tạo booking gồm gửi tin LINE, đồng bộ Google Calendar / Sheet (L749, L1316). Lần đầu chạy quá 60 giây mà client gửi lại cùng key → server tạo booking thứ 2 và gửi tin lần 2, không thu hồi được. Để MAJOR vì chỉ xảy ra khi lần đầu quá 60 giây — Leader nâng BLOCKER nếu thấy cần | Server giữ key của POST tạo booking tới khi lần đầu chạy xong | Docs ghi rõ giới hạn 60 giây và timeout client phải ngắn hơn | `[MAJOR]` | |
| DOC-RISK-2<br>đã sửa — L230 bản 11/12 | **L417 gốc** · tài liệu gốc 2.9: lỗi 500 "Không lưu — gửi lại cùng key sẽ được thực thi lại … với /messages/*, kiểm tra /conversations/detail trước khi gửi lại" | **L715 / L1287** · POST tạo booking: chỉ nói "Luôn dùng Idempotency-Key khi có retry" | Gặp 500 sau khi booking đã tạo một phần: gửi lại cùng key vẫn chạy lại → booking trùng + tin trùng. Docs không hướng dẫn kiểm booking đã tạo chưa (vd GET bookings theo ngày + friend) như đã làm cho /messages/* | Docs thêm bước kiểm trước khi retry sau 500 | Server lưu cả kết quả 500 của POST tạo booking (không chạy lại) | `[MAJOR]` | |
| DOC-RISK-3<br>đã sửa — L534, L776, L1350 bản 11/12 | **L750** · POST Lesson: "Kiểm tra remaining … trước khi gọi nếu không muốn đặt vượt số chỗ"<br>**L1313** · Salon giống | **L1743** · 7.4: "Có nên chặn luôn ở Public API (422) không." | Kiểm `remaining` rồi mới POST không nguyên tử: 2 hệ thống / khách LINE đặt cùng lúc vẫn đặt vượt chỗ. 7.4 đã nêu nhưng thân docs chưa cảnh báo client | Docs ghi rõ kiểm trước không chống được đặt vượt khi gọi đồng thời | API chặn đặt vượt (422) | `[MINOR]` | |

---

## 7. Version & changelog (`DOC-VER`) — ưu tiên thấp

> Changelog ③ (sai định dạng ngày 400 → 422) khớp diff: **L371 bản cũ** "Sai format → 400" → **L1700** / bảng lỗi bản mới 422 ✓. ⑦ ⑧ khớp thân docs.
> TC bị ảnh hưởng: **không có** — đã grep `tasks/*/04-tc-list.md`, `tasks/*/05-review-report.md`, `MCP/*/04-tc-*.md`, `kho-tcs/*.md`, `API-DOCS/` theo các path booking: chưa có TC Public API nào cho nhóm này.

| # | Chỗ A | Chỗ B | Vấn đề là gì | (A) | (B) | TC bị ảnh hưởng | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|
| DOC-VER-1<br>đã sửa — L140, L1809 ⑨ bản 11/12 | **L140** · header: "Bản: 1.4.0 (bản nháp, 04/12/2026)"<br>**L1770** · footer: giống | **L1757** · changelog ⑦ ⑧ "(09/12/2026)": đổi path POST, thêm field bắt buộc `selected_friend_type` | Thay đổi phá vỡ tương thích (đổi path, thêm field bắt buộc) ngày 09/12 nhưng số bản và ngày vẫn là 04/12. Ai đã code theo bản 04/12 không biết phải sửa; không có hướng dẫn chuyển đổi | Cập nhật ngày / số bản + thêm hướng dẫn chuyển đổi cho ⑦ ⑧ | Còn là bản nháp chưa phát hành → ghi rõ "bản nháp, chưa có client dùng" | — | `[MINOR]` | |
| DOC-VER-2<br>chưa sửa bản 11/12 → DOC-VER-2 report 11/12 | **L1746** · 7.4: "POST trả data: khác quy ước "POST không trả data" của tài liệu gốc 2.4" | **L296 gốc** · 2.4: "Các POST không trả data"<br>**L400 gốc** · 2.9 Áp dụng: chỉ "POST /messages/push, POST /messages/template, POST /do_action" | Ngoài 2.4, tài liệu gốc còn liệt kê cố định danh sách POST áp dụng Idempotency (2.9) và bảng §3 — 7.4 chỉ nhắc 2.4. Đọc tài liệu gốc thì `Idempotency-Key` bị bỏ qua với POST tạo booking | Khi chốt 1.4.0, tài liệu gốc cập nhật 2.4, 2.9, §3 | 7.4 liệt kê đủ các mục tài liệu gốc cần sửa | — | `[MINOR]` | |

---

## 8. Khẳng định cần chạy thật (`DOC-CODE`)

> **Cập nhật 11/12:** danh sách dưới đây đã được viết lại theo bản 11/12 (dòng mới + expected mới, thêm `DOC-CODE-15` → `-18`) ở §8 của [report 11/12](../v1.4.0_2026-12-11/02-api-docs-review.md) — tester chạy theo bản đó.

> Route chưa có code nên các câu dưới đây **chưa có chứng cứ**. Danh sách cho tester chạy hoặc để `/write-tc` viết TC (`Surface = public-api`, `Nhóm = API`). AI **không** tự gọi API. POST gửi tin chỉ chạy staging.

| # | Khẳng định (L + trích) | Request tối thiểu để kiểm | Expected theo docs | Để chốt | Môi trường | Kết quả (tester điền) |
|---|---|---|---|---|---|---|
| DOC-CODE-1 | **L747** · POST Lesson: "bản ghi đó được chuyển thành booking mới … data.booking.id là ID của bản ghi cũ" | Friend có booking `full_slot` ở khung X → POST Lesson cùng friend, khung X | 200, `data.booking.id` = ID bản ghi `full_slot` cũ, status `admin_booked` | Hành vi docs | staging | |
| DOC-CODE-2 | **L746** · "kể cả action gắn với lựa chọn của friend info đó" | POST Lesson `run_actions` = false, có câu liên kết friend info gắn action gửi tin | Friend info được ghi; action có chạy không — docs chưa nói | DOC-CLEAR-19 · DOC-SPEC-4 | staging | |
| DOC-CODE-3 | **L715** · "chạy action và gửi message tự động của calendar / khoá học" | Calendar và khoá học cùng cài action / message → POST `run_actions` = true | Danh sách tin friend nhận | DOC-CLEAR-5 | staging | |
| DOC-CODE-4 | **L1314** · "action / message không chạy lúc tạo, dù run_actions = true" | Salon bật phân bổ tự động, POST không `staff_id`, `run_actions` = true | Response `staff_id`; sau job: `staff_id`, tin có gửi | DOC-CLEAR-7 | staging | |
| DOC-CODE-5 | **L1334–L1335** · 2 lỗi 422 tiếng Nhật | Nhân viên nghỉ ngày đặt / giờ bị chặn từ Google → POST Salon | 422 + đúng message | DOC-UX-4 | staging | |
| DOC-CODE-6 | **L1300** · "end_time ≤ start_time → booking kết thúc vào ngày hôm sau" | POST Salon 10:00 ~ 10:00 | Docs chưa nói | DOC-CLEAR-15 | staging | |
| DOC-CODE-7 | **L520** · `booked_count` "là số LME dùng để quyết định khung giờ đã đầy" | Khung có `booked_count` = `capacity` → bạn bè đặt qua LINE | LINE báo đầy | DOC-INT-1 | staging | |
| DOC-CODE-8 | **L1124** · giờ trống trừ booking `request` | Booking `request` giờ X của nhân viên A → bạn bè khác đặt giờ X qua LINE | Docs nói bị chiếm | DOC-INT-1 | staging | |
| DOC-CODE-9 | **L494** · "cách from_date tối đa 31 ngày" | receptions `from_date` 2026-12-01, `to_date` 2026-12-31 / 2027-01-01 / 2027-01-02 | 200 / 200 / 422 (theo L494) | DOC-INT-2 | staging | |
| DOC-CODE-10 | **L1213** · `payment_amount` = giá dịch vụ + `staff_bill` | Booking không chỉ định, được phân bổ sang nhân viên có `staff_bill` > 0 → GET /salons/bookings | Docs: có cộng `staff_bill` | DOC-CLEAR-8 | staging | |
| DOC-CODE-11 | **L1101** · `to_date` mặc định "from_date + 30 ngày" | work-schedules chỉ gửi `from_date`; gửi `from_date` > `to_date` | Trả 31 ngày; 422 | DOC-INT-2 · DOC-UX-1 | staging | |
| DOC-CODE-14 | **L731** · `run_actions` = true gửi message | Bot Free hết hạn mức → POST `run_actions` = true | Docs chưa nói | DOC-CLEAR-6 | staging | |

---

## 9. Tổng hợp

| Severity | ① INT | ② SPEC | ③ CLEAR | ④ UX | SEC | RISK | VER | Tổng |
|---|---|---|---|---|---|---|---|---|
| `[BLOCKER]` | 0 | 0 | 0 | — | 0 | 0 | 0 | 0 |
| `[MAJOR]` | 1 | 0 | 7 | — | 0 | 2 | 0 | 10 |
| `[MINOR]` | 11 | 3 | 11 | 1 | 0 | 1 | 2 | 29 |
| `[NIT]` | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 5 |

`DOC-CODE`: 12 khẳng định cần chạy thật (không tính severity).

### Đối chiếu 10 điểm WSSJ tự nêu ở 7.4

| Điểm 7.4 | Finding liên quan |
|---|---|
| **L1737** · số bản 1.4.0 | DOC-VER-1 |
| **L1738** · lấy `form_id` (chưa có GET /forms) | Ngoài phạm vi lần này (`/forms/responses`) |
| **L1739** · `answers[].value` 4 điểm | Ngoài phạm vi lần này (`/forms/responses`) |
| **L1740** · câu trả lời của friend đã xoá | Ngoài phạm vi lần này (`/forms/responses`) |
| **L1741** · giờ trống Salon | DOC-INT-1 · DOC-CLEAR-11 |
| **L1742** · giờ làm 24h / theo thứ | Không có finding riêng |
| **L1743** · kiểm tra quá tải | DOC-RISK-3 |
| **L1744** · mặc định `run_actions` | DOC-CLEAR-5 · DOC-CLEAR-19 |
| **L1745** · booking ngày đã qua / calendar tắt | Không có finding riêng |
| **L1746** · POST trả data | DOC-VER-2 |

### Câu hỏi gửi WSSJ / dev (copy được)

1. `[1.4.0 · mục 4 GET /salons/work-schedules]` Booking `request` (chờ duyệt) có chiếm giờ của nhân viên Salon không? L1124 tính vào giờ bận, còn L853 / L308 / L520 định nghĩa "booking đang hiệu lực" không gồm `request`. — `DOC-INT-1`
2. `[1.4.0 · mục 4 receptions / work-schedules]` Giới hạn khoảng ngày là `to_date − from_date ≤ 30` hay `≤ 31`? L494 / L1101 và L1094 / L261 đang nói khác nhau. — `DOC-INT-2`
3. `[1.4.0 · mục 4 POST create-bookings]` Thiếu `lmessage_friend_id` / `user_name` theo `selected_friend_type` nên trả 400 (theo tài liệu gốc 2.6) hay 422? — `DOC-INT-3`
4. `[1.4.0 · mục 4 POST /salons/create-bookings]` `form_id` không thuộc salon có message riêng như Lesson (L769) không? — `DOC-INT-4`
5. `[1.4.0 · mục 4 GET /salons, /salons/detail]` `calendar_manager_name` của Salon có thể null không? Lesson ghi không null, DB salon NOT NULL. — `DOC-INT-5`
6. `[1.4.0 · mục 4 GET /lesson-calendars/receptions]` 受付期間 chỉ cài theo calendar, hay có thể cài riêng theo khoá học? Ví dụ 4410 / 4411 cùng calendar nhưng khác quy tắc. — `DOC-INT-10`
7. `[1.4.0 · mục 2]` Người chưa là friend tự tạo booking được qua đường nào (khung L245)? — `DOC-INT-7`
8. `[1.4.0 · mục 4 ví dụ]` Đề nghị sửa dữ liệu mẫu: booking 3215 (status / payment / form_answers, và không có trong Ví dụ 1), stats salon 278 (5 / 3 so với 2 / 2), `outside_season` tháng 12, câu bỏ trống trong response POST, tag 111–114 / 201–204 không có trong tài liệu gốc. — `DOC-INT-6, 7, 8, 9, 11, 13`
9. `[1.4.0 · mục 6.6, mục 4 POST]` Đề nghị đổi nhãn 「友だちから選択」 / 「名前を入力」 theo màn hình LME: 「エルメ上に表示されている」 / 「LINE公式アカウントに友だち追加していない」「または、エルメ上に表示されていない」 (Leader đã chốt). — `DOC-SPEC-1` ✅
10. `[1.4.0 · mục 4 POST create-bookings]` Đề nghị liệt kê đủ các trường hợp không ghi friend info như web: câu trả lời rỗng, câu checkbox, câu không liên kết friend info, câu 日時 có giờ (Leader đã chốt). — `DOC-SPEC-4` ✅
11. `[1.4.0 · mục 1, mục 4 GET /lesson-calendars]` Đề nghị đổi tên tính năng Lesson từ 予約カレンダー thành 「レッスン予約」 theo menu LME (Leader đã chốt). — `DOC-SPEC-7` ✅
12. `[1.4.0 · mục 4 POST create-bookings]` `answer` của radio không thuộc options / checkbox gửi string / datetime thiếu giờ / `form_id` trùng → mã lỗi gì, hay lưu nguyên? — `DOC-CLEAR-1`
13. `[1.4.0 · mục 4 POST create-bookings]` `user_name` tối đa bao nhiêu ký tự? `selected_friend_type` có phân biệt hoa / thường? `start_time` "24:00" hoặc lệch `setting_time_unit` → ? — `DOC-CLEAR-2`
14. `[1.4.0 · mục 4 GET /salons/bookings]` Booking của dịch vụ / nhân viên đã xoá trả `course_name`, `staff_name` thế nào? — `DOC-CLEAR-3`
15. `[1.4.0 · mục 4 POST /salons/create-bookings]` Salon 1 nhân viên + `staff_id` không tồn tại → 200 hay 404? Thứ tự kiểm lỗi của 2 POST? — `DOC-CLEAR-4`
16. `[1.4.0 · mục 4 POST create-bookings · mục 6.5]` `run_actions` = true chạy những key nào; calendar và khoá học cùng cài thì chạy cả 2 hay khoá học đè? — `DOC-CLEAR-5`
17. `[1.4.0 · mục 4 POST create-bookings]` Bot Free hết hạn mức gửi, POST `run_actions` = true → mã lỗi gì, booking có được tạo không? — `DOC-CLEAR-6`
18. `[1.4.0 · mục 4 POST /salons/create-bookings]` Salon tự phân bổ nhân viên: response trả `staff_id` gì, tin / action có gửi sau khi phân bổ không? — `DOC-CLEAR-7`
19. `[1.4.0 · mục 5 SalonBooking]` Booking được phân bổ sang nhân viên có `staff_bill` → `payment_amount` có cộng `staff_bill` không? — `DOC-CLEAR-8`
20. `[1.4.0 · mục 5.5]` POST Salon có bị chặn bởi `limit_per_customer` không; booking tạo qua API có tính vào giới hạn không? — `DOC-CLEAR-9`
21. `[1.4.0 · mục 6.1]` /salons/bookings có bao giờ trả `full_slot` không? — `DOC-CLEAR-10`
22. `[1.4.0 · mục 4 POST /salons/create-bookings]` `staff_id` của nhân viên đang ẩn → 200 hay 404? — `DOC-CLEAR-11`
23. `[1.4.0 · mục 6.2]` Booking chọn 現地決済 trả `payment_status` gì? — `DOC-CLEAR-12`
24. `[1.4.0 · mục 4 POST create-bookings]` Friend đã chặn OA / bị chặn trên LME / đã xoá → 200, 404 hay 422? — `DOC-CLEAR-14`
25. `[1.4.0 · mục 4 POST /salons/create-bookings]` Admin đặt hộ trên web chặn giờ kết thúc ≤ giờ bắt đầu; API có chặn giống (422) không, hay cố ý cho đặt qua ngày? `end_time` = `start_time` → 422 hay booking 24 giờ? — `DOC-CLEAR-15`
26. `[1.4.0 · mục 5 SalonBooking]` Booking qua nửa đêm trả `booking_date` thế nào; filter theo ngày bắt đầu hay kết thúc? — `DOC-CLEAR-16`
27. `[1.4.0 · mục 4 GET /salons/bookings]` `from_date` / `to_date` lọc theo ngày diễn ra hay `created_at`? — `DOC-CLEAR-17`
28. `[1.4.0 · mục 4 work-schedules / POST Salon]` "Salon chỉ có 1 nhân viên" là loại 個人, hay mọi salon còn đúng 1 nhân viên? Có thêm field loại salon không? — `DOC-CLEAR-18`
29. `[1.4.0 · mục 4 POST create-bookings]` `run_actions` = false: action gắn với friend info có chạy, có gửi tin không? — `DOC-CLEAR-19`
30. `[1.4.0 · mục 4, 5]` Đề nghị chỉnh câu chữ: message đảo ngày, giá trị trống 0 / null, đồng bộ bảng lỗi / Idempotency, message ngày nghỉ đầy đủ, tên `calendar_id` của Salon, nhãn 受付期限. — `DOC-UX-1 → 6`
31. `[1.4.0 · mục 4 POST create-bookings]` Quy tắc "lần đầu treo quá 60 giây thì giải phóng key" của tài liệu gốc 2.9 có áp cho POST tạo booking không? — `DOC-RISK-1`
32. `[1.4.0 · mục 4 POST create-bookings]` Gặp 500 thì client kiểm booking đã tạo chưa bằng cách nào trước khi gửi lại? — `DOC-RISK-2`
33. `[1.4.0 · mục 7.4]` Nếu không chặn đặt vượt ở API, đề nghị ghi cảnh báo "kiểm remaining trước không chống được gọi đồng thời". — `DOC-RISK-3`
34. `[1.4.0 · mục 8]` Thay đổi ⑦ ⑧ ngày 09/12 có tăng số bản / ngày và thêm hướng dẫn chuyển đổi không? — `DOC-VER-1`
35. `[1.3.0 · mục 2.4, 2.9, 3]` Khi chốt 1.4.0, tài liệu gốc có cập nhật 2.4, danh sách Idempotency ở 2.9 và bảng §3 không? — `DOC-VER-2`

### Việc sau review

- [ ] Leader chốt các dòng `Quyết định Leader` (ưu tiên §2 → §5).
- [ ] Cập nhật [public-api-spec.md](../../spec-features/api-public/public-api-spec.md) lên bản `1.4.0` (README `api-public`: markdown là bản workflow đọc, HTML là bản gốc).
- [ ] TC bị ảnh hưởng ở §7 → không có.
- [ ] Chạy `DOC-CODE` ở §8 (hoặc `/write-tc` để viết TC `public-api`).
