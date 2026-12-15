# 02 — Review docs Public API v1 · bản `1.4.0` (cập nhật `11/12/2026`) — Đặc tả bổ sung Booking & Form response · phạm vi review: Lesson + Salon

> Report cho Leader đọc. File này do `/review-docs-api` sinh ra, nằm ở `API-DOCS/v1.4.0_2026-12-11/`.
> **Không lệnh nào đọc hoặc chặn theo file này.** Docs sai hoặc thiếu thì Leader gửi câu hỏi ở §9 cho WSSJ/dev, rồi cập nhật [public-api-spec.md](../../spec-features/api-public/public-api-spec.md) theo bản đã chốt.
> Đây là lần review thứ 2 của bản 1.4.0, sau khi dev sửa theo report 04/12 ([v1.4.0_2026-12-04](../v1.4.0_2026-12-04/02-api-docs-review.md)). Trạng thái từng điểm của report 04/12: **§10**.
>
> **Thứ tự section = thứ tự ưu tiên review:** ① §2 mâu thuẫn trong docs (cả ví dụ) · ② §3 khớp spec · ③ §4 chưa rõ / dễ hiểu sai · ④ §5 dễ đọc · sau đó mới tới phần ưu tiên thấp (§6 – §8).
>
> **Cách đọc bảng:** `L<n>` = số dòng trong `spec-features/api-public/docs/api_v2_booking_v3_v1.4.0.html` (bản 11/12); `L<n> bản 04/12` = dòng trong `api_v2_booking_v2_v1.4.0.html`; `L<n> gốc` = dòng trong tài liệu gốc `api-detail-spec_vi_new.html` (bản 1.3.0, 21/11/2026).
> Bảng có **Chỗ A / Chỗ B**: 2 chỗ nói khác nhau → **Mâu thuẫn là gì** giải thích bằng lời thường → **(A)** và **(B)** là 2 hướng sửa, Leader chọn 1.
> Cột `Quyết định Leader` để trống cho Leader ghi (vd `Theo (A)` · `Theo (B)` · `Khác: …`).
>
> **Mã không dùng lại** (Leader bỏ khỏi report 09/12):
> - `DOC-SPEC-2` — không cần sửa nhãn 「アクションを実行する」 của `run_actions`.
> - `DOC-SPEC-3` — API làm giống admin đặt hộ trên web: bỏ tick 「コース所要時間を基準に終了時間を設定」 thì nhập giờ kết thúc tự do.
> - `DOC-SPEC-6` — không cần: `user_name` không phải theo cài đặt hiển thị tên khách.
> - `DOC-INT-12` · `DOC-SPEC-5` · `DOC-CLEAR-13` · `DOC-SEC-1` · `DOC-CODE-12` · `DOC-CODE-13` — ngoài phạm vi `/forms/responses`.

## 0. Nguồn

| Trường | Giá trị |
|---|---|
| Docs mới | `spec-features/api-public/docs/api_v2_booking_v3_v1.4.0.html` · bản `1.4.0` (nháp, header L140: "cập nhật 11/12/2026 — chưa phát hành, chưa có client dùng") · nguồn gốc `API-DOCS/api_v2_booking_v3.html` |
| Phạm vi review | Lesson booking (5 endpoint) + Salon booking (5 endpoint) + object / bảng giá trị dùng chung. `GET /forms/responses` **ngoài phạm vi** (Leader 09/12) |
| Docs cũ (diff) | `spec-features/api-public/docs/api_v2_booking_v2_v1.4.0.html` · bản `1.4.0` (04/12/2026, changelog ⑦ ⑧ ngày 09/12). `_api-diff.md`: 14 dòng đổi ở bảng lỗi; thân docs đổi ở 64 vùng (đã đọc hết) |
| Tài liệu gốc tham chiếu | `spec-features/api-public/docs/api-detail-spec_vi_new.html` · bản `1.3.0` (21/11/2026) |
| Report bản trước | [v1.4.0_2026-12-04/02-api-docs-review.md](../v1.4.0_2026-12-04/02-api-docs-review.md) — 44 điểm (INT 12 · SPEC 3 · CLEAR 18 · UX 6 · RISK 3 · VER 2) + 12 `DOC-CODE` |
| Không flag lại | Các mã Leader đã bỏ 09/12 (danh sách đầu file) · `DOC-SPEC-1`, `-4`, `-7` đã chốt 09/12 và dev đã sửa đúng (§10) |
| Spec đối chiếu | [lesson-booking](../../spec-features/admin/lesson-booking/): `feature-spec.md` BR-20, BR-26, BR-28, BR-29, BR-44 (L1248), BR-49 · `ui-spec.md` L639 – L646 (tab 「予約完了・リクエスト承認時アクション」 của khoá học), L1425 (受付期限)<br>[salon-booking](../../spec-features/admin/salon-booking/): `feature-spec.md` §2.2 luồng 予約追加 (L262 – L281), BR-03, BR-11 (L891 – L896) · `ui-spec.md` L146, L203 – L216 · `db-mapping.md` L104 (`payment_time`) · `job/job-spec.md` §9.1<br>Spec reverse-engineer **không phải oracle**: rule chỉ có ở spec thì ghi `(spec reverse, cần kiểm chéo)` |
| Kho TCs đối chiếu | `kho-tcs/fa019-datlichbaihoc-レッスン予約.md`: TC-LSN-46, 209, 211, 213, 218<br>`kho-tcs/fa020-datlichsalon-サロン・面談予約.md`: MT-06, MT-13, MT-20 (`✅ ĐÃ CHỐT`) · TC-SLN-104, 105, 116, 249, 255, 267, 268, 272, 274. Kho chỉ dùng làm ghi chú, không làm căn cứ "Trái" |
| Trạng thái code | Route `/v1/*` **chưa có trong source** ([public-api-spec.md §0](../../spec-features/api-public/public-api-spec.md)) → mọi hành vi trong docs chỉ là expected. Changelog ⑨ ghi "đối chiếu hành vi admin đặt hộ trong code LME" — chưa có kết quả chạy do human dán |
| File phụ | `_api-inventory.md` · `_api-diff.md` · `_api-check.md` (cùng folder, script sinh, không sửa tay). `_api-check.md` mục 5 (L803, L1387) và mục 6 (L400, L810, L999, L1394) là **báo nhầm của script** — đã mở từng dòng: body mẫu khớp curl, object có tên kiểu (`BookingSettings`, `LessonBooking`, `SalonBooking`) bị script hiểu là lệch kiểu |
| Input thiếu | Chưa có kết quả chạy thật · spec lesson / salon là spec reverse |

---

## 1. Tóm tắt

| Hạng mục | Số liệu |
|---|---|
| Phạm vi đã rà | 10 endpoint (Lesson 5 + Salon 5) · mọi dòng param / field của 10 endpoint (`_api-inventory.md`) · 19 khối JSON ví dụ + 2 body request · 2 tính năng đối chiếu spec (Lesson · Salon) · toàn bộ nội dung dev thêm ở bản 11/12 (changelog ⑨) |
| Check máy | JSON lỗi 0 · phân trang lệch 0 · epoch lệch năm 0 · anchor hỏng 0 · code tabs lệch 2 (báo nhầm) · ví dụ ↔ bảng field lệch 4 (báo nhầm) · dữ liệu mẫu lệch 0 · mảng ↔ phân trang lệch 0 |
| 44 điểm report 04/12 | **39 đã sửa / đã trả lời** · **3 sửa một phần** (`DOC-CLEAR-2`, `-4`, `-15`) · **2 chưa sửa** (`DOC-UX-5`, `DOC-VER-2`) — chi tiết §10 |
| ① – ④ trọng tâm (còn mở) | INT 1 (quy tắc 1 · ví dụ 0) · SPEC 1 · CLEAR 6 (3 cũ + 3 mới) · UX 2 (1 cũ + 1 mới) |
| Ưu tiên thấp (còn mở) | SEC 0 · RISK 1 (mới) · VER 2 (1 cũ + 1 mới) · CODE 16 |
| Severity (còn mở) | `[BLOCKER] 0` · `[MAJOR] 2` · `[MINOR] 9` · `[NIT] 2` |

**Điểm cần Leader xem trước:**
1. `DOC-SPEC-8` (mới, `[MAJOR]`) — Lesson: khoá học chỉ cài tin 「予約リクエスト承認時」 mà admin đặt hộ trên calendar リクエスト制 → docs nói chạy tin 承認 của **calendar**; cảnh báo trên màn hình khoá học nói khoá học đã cài thì tin của calendar **không** chạy. Friend nhận tin khác nhau tuỳ bên nào đúng.
2. `DOC-CLEAR-15` (sửa một phần, `[MAJOR]`) — `end_time` = `start_time` đã chặn 422. Còn `end_time` < `start_time` (vd gõ nhầm 13:00 ~ 12:00) vẫn tạo booking 23 tiếng qua ngày; docs ghi "giống admin đặt hộ trên LME" nhưng web báo lỗi 「開始時間は終了時間よりも前の時間を設定して下さい」.
3. `DOC-CLEAR-20` (mới) — đặt booking ngày đã qua / khoá học đang ẩn: docs không nói; WSSJ tự hỏi ở 7.4 (L1797) với ghi chú "app cho phép", trong khi web Salon chặn ngày quá khứ.
4. `DOC-CLEAR-21` (mới) — tự phân công nhân viên Salon: `/salons/detail` không cho biết salon có bật tự phân công không; tiêu chí chọn nhân viên thiếu "làm được dịch vụ" và "chưa đạt 受付上限" (kho MT-20 ✅).

---

## 2. ① Docs tự mâu thuẫn (`DOC-INT`)

> Đã rà 6 quy tắc chung (2.1 áp dụng từ tài liệu gốc · 2.2 ngày giờ / enum · bảng §3 · bảng giá trị §6 · mục 7 · changelog) × 10 endpoint Lesson + Salon + 19 khối JSON ví dụ + 2 body request. 12 / 12 điểm `DOC-INT` của report 04/12 đã sửa (§10). Ví dụ mới (booking 3215 đầu Ví dụ 1, stats salon 278, `seasonal`, `payment_method`, câu trả lời rỗng) đều khớp nhau và khớp bảng field.

| # | Loại | Chỗ A | Chỗ B | Mâu thuẫn là gì | (A) | (B) | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|
| DOC-INT-14 | Quy tắc | **L1338** · POST /salons/create-bookings, `staff_id`: "Nhân viên (staff[].id của /salons/detail). Nhận cả nhân viên đang ẩn trên trang đặt lịch" | **L956** · /salons/detail `staff[]`: "Nhân viên đang hiển thị trên trang đặt lịch."<br>**L975** · Object Staff: "Chỉ gồm nhân viên chưa xoá và đang hiển thị trên trang đặt lịch" | POST nói nhận nhân viên đang ẩn, nhưng nguồn ID duy nhất docs chỉ ra (`staff[]` của /salons/detail) lại không có nhân viên ẩn. Client không có cách lấy ID nhân viên ẩn, hoặc hiểu là nhân viên ẩn không đặt được | /salons/detail trả cả nhân viên đang ẩn, thêm cờ `visible` giống Object Course (L1610, L1621) | Giữ /salons/detail như cũ; L1338 ghi rõ ID nhân viên ẩn chỉ lấy được từ `staff_id` của GET /salons/bookings hoặc màn hình LME | `[MINOR]` | |

---

## 3. ② Docs trái spec (`DOC-SPEC`)

### Phạm vi đối chiếu

| Endpoint / action | Spec + rule đã đọc | Kho đã đọc | Kết quả |
|---|---|---|---|
| `GET /lesson-calendars`, `/detail`, `/receptions`, `/bookings` | lesson-booking `feature-spec.md` BR-20, BR-28 · `ui-spec.md` L1425 (受付期限 = 「受付開始」 / 「受付終了」) | fa019 | Khớp: `booked_count` = approved + admin_booked + request_cancel (BR-20, L524); nhãn 受付期限 (L531 – L532); tên tính năng レッスン予約 (L138, L192, L282) |
| `POST /lesson-calendars/create-bookings` | lesson-booking BR-26, BR-28, BR-29, BR-44, BR-49 · `ui-spec.md` L639 – L646 | fa019 TC-LSN-46, 209, 211, 213, 218 | Khớp: admin_booked / no_bill / tiền = giá khoá học (BR-29, TC-LSN-218 ↔ L762); full_slot chuyển thành booking (BR-28 ↔ L772); khách không phải friend không nhận action (BR-26, TC-LSN-213 ↔ L741); 実行しない vẫn tạo booking (BR-49, TC-LSN-211); friend info bỏ câu checkbox / 日時 có giờ (TC-LSN-209 ↔ L771). Trái → DOC-SPEC-8. Docs im lặng → DOC-CLEAR-4, DOC-CLEAR-20 |
| `GET /salons`, `/detail`, `/work-schedules`, `/bookings` | salon-booking `feature-spec.md` BR-03, BR-11 · `db-mapping.md` L104 · `ui-spec.md` L146 | fa020 TC-SLN-249, TC-SLN-255 | Khớp: loại 個人 có nhân viên 「運営者」 (BR-03 ↔ L1148); xoá dịch vụ thì booking chuyển sang 「削除済み予約」 (TC-SLN-249 ↔ L1237); booking `request` không chiếm giờ (L1155). Spec không nói rõ: nghĩa cột `payment_time` của booking → DOC-CLEAR-22 |
| `POST /salons/create-bookings` | salon-booking `feature-spec.md` §2.2 予約追加 (L262 – L281, dispatch `CalendarSalonStaffAssignmentAdmin`) · `ui-spec.md` L203 – L216 (ghi chú L214) · `job/job-spec.md` §9.1 | fa020 MT-06, MT-13, MT-20 · TC-SLN-104, 105, 116, 267, 268, 272, 274 | Khớp: chỉ chặn ngày nghỉ + giờ bị chặn từ Google, cùng message (TC-SLN-116 ↔ L1380 – L1381); không kiểm giờ làm / trùng booking (MT-13 ↔ L1350); action dịch vụ / nhân viên đè action salon (ui-spec L214 ↔ L1351); admin không bị chặn bởi thời gian nhận đặt (TC-SLN-272); không có nhân viên phù hợp thì giữ 指定なし (TC-SLN-267 B5 ↔ L1357). Docs chưa rõ → DOC-CLEAR-15, DOC-CLEAR-20, DOC-CLEAR-21 |
| Rule thuần API (phân trang, rate limit, idempotency, khoảng 31 ngày, thứ tự lỗi) | Chỉ có ở hợp đồng API | — | Spec không nói |

### Điểm trái spec (còn 1 / 4 — 3 đã chốt 09/12 và dev đã sửa ở bản này)

| # | Khía cạnh | Docs ghi | Spec / kho ghi | Khác nhau ở đâu | (A) | (B) | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|
| DOC-SPEC-1<br>đã sửa — L737, L1721, L1723 – L1724 | Câu chữ | **L1723** · 6.6 friend: "(LME: 「エルメ上に表示されている」)"<br>**L1724** · 6.6 guest: "(LME: 「LINE公式アカウントに友だち追加していない」「または、エルメ上に表示されていない」 …)" | Màn hình GUI: Lesson 「追加するお客様」 / Salon 「予約を追加するお客様」 = 「エルメ上に表示されている」 / 「LINE公式アカウントに友だち追加していない」「または、エルメ上に表示されていない」 | Đã khớp: nhãn cũ 「友だちから選択」 / 「名前を入力」 không còn trong docs | ✅ Leader chọn — docs đổi nhãn theo màn hình GUI | — | `[MINOR]` ✅ đã chốt 09/12 · ✅ đã sửa 11/12 | Docs sửa nhãn theo màn hình GUI. |
| DOC-SPEC-4<br>đã sửa — L771, L1358 | Logic | **L771** · POST Lesson, Friend info: "… được ghi vào friend info của friend, trừ: câu trả lời rỗng, câu checkbox, câu không liên kết friend info, câu datetime có ghi giờ"<br>**L1358** · POST Salon: "giống POST /lesson-calendars/create-bookings" | Web: chỉ ghi friend info khi khách là friend; bỏ qua câu trả lời rỗng, câu checkbox, câu không liên kết friend info, câu 日時 có giờ (kho TC-LSN-209) | Đã khớp: docs liệt kê đủ 4 trường hợp không ghi | ✅ Leader chọn — docs liệt kê đủ các trường hợp không ghi như web | — | `[MINOR]` ✅ đã chốt 09/12 · ✅ đã sửa 11/12 | Docs liệt kê đủ các trường hợp không ghi friend info. |
| DOC-SPEC-7<br>đã sửa — L138, L192, L282 | Câu chữ | **L138** · tổng quan: "Lesson booking (レッスン予約)"<br>**L192** · mục 1: giống<br>**L282** · /lesson-calendars: "tính năng レッスン予約" | GUI: tên tính năng Lesson là 「レッスン予約」 | Đã khớp: 予約カレンダー không còn trong docs | ✅ Leader chọn — docs đổi tên Lesson thành 「レッスン予約」 | — | `[MINOR]` ✅ đã chốt 09/12 · ✅ đã sửa 11/12 | Docs đổi tên tính năng Lesson thành レッスン予約. |
| DOC-SPEC-8 | Logic | **L764** · POST Lesson, "Action và message tự động": "Khoá học không cài gì → chạy cài đặt của calendar … approve_type = admin → action + message on_approve. actions.on_approve / messages.on_approve của khoá học không chạy khi admin đặt hộ." | **lesson `ui-spec.md` L639** · tab khoá học 「予約完了・リクエスト承認時アクション」 (2 sub-tab 「予約完了時」 / 「予約リクエスト承認時」, L641 – L646): 「このアクションが設定されている場合は、全体設定の予約（リクエスト承認）時アクションは稼働しません。」<br>**lesson `feature-spec.md` L1248** · BR-44: "cấu hình cấp khoá học đè cấp lịch; chỉ fallback khi cả actionId và nội dung cấp khoá học đều rỗng" (spec reverse, cần kiểm chéo) | Calendar リクエスト制; khoá học X chỉ cài tin + action ở 「予約リクエスト承認時」, không cài 「予約完了時」; POST `run_actions` = true. Theo docs: friend nhận tin + action 承認 **của calendar**. Theo cảnh báo trên màn hình khoá học: khoá học đã cài nên tin 承認 của calendar **không** chạy | Docs sửa theo cảnh báo GUI: khoá học cài ở sub-tab nào thì cũng không chạy cài đặt của calendar; ghi rõ khi đó friend nhận gì | Docs giữ (changelog ⑨ ghi đã đối chiếu code); thêm 1 câu nói rõ trường hợp khoá học chỉ cài 「予約リクエスト承認時」 vẫn chạy tin của calendar — khác cảnh báo trên màn hình khoá học; cập nhật spec lesson BR-44 cho luồng admin đặt hộ | `[MAJOR]` | |

---

## 4. ③ Chưa rõ / dễ khiến client hiểu sai (`DOC-CLEAR`)

> Đã rà lại 6 ý (kiểu · bắt buộc · default · min/max · vượt → ? · sai kiểu → ?) cho mọi param của 2 POST và mọi field mới (`payment_method`, `selected_friend_type`, `user_name` ≤ 255, `start_time` 24:00, `end_time`), cùng mọi câu "giống admin đặt hộ trên LME" (11 chỗ). 15 / 18 điểm `DOC-CLEAR` của report 04/12 đã sửa; 3 điểm còn lại giữ mã cũ.

| # | Nhóm | Docs ghi | Client có thể hiểu sai thế nào | Cần làm rõ | Câu hỏi cho WSSJ / dev | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|
| DOC-CLEAR-2<br>sửa một phần — L739, L800, L1335 | (a) | **L737** · POST Lesson `selected_friend_type`: "friend … guest …"<br>**L793** · lỗi: "selected_friend_type must be one of: friend, guest" (Salon L1379 giống) | Client gửi `"Friend"` hoặc `"GUEST"` → không biết 200 hay 422. Tài liệu gốc nói 2 kiểu: `id_type` "phân biệt chữ hoa/thường" (**L967 gốc**), `type` của message "Không phân biệt hoa/thường" (**L1788 gốc**) | Phần còn lại sau khi dev sửa: `selected_friend_type` có phân biệt hoa / thường không (độ dài `user_name`, 24:00, `setting_time_unit` đã rõ) | `selected_friend_type` = `"Friend"` → 200 hay 422? | `[MINOR]` | |
| DOC-CLEAR-4<br>sửa một phần — L1349 (Salon) | (b) | **L1349** · POST Salon: "Thứ tự kiểm tra: field bắt buộc / kiểu dữ liệu (400) → salon / dịch vụ / nhân viên / friend thuộc bot (404) → giá trị input … (422)"<br>**L760 – L776** · POST Lesson "Cách hoạt động": không có dòng thứ tự kiểm tra | POST Lesson gửi `reception_id` không tồn tại + `lmessage_friend_id` của bot khác + thiếu câu bắt buộc → client không biết lỗi nào trả trước, viết xử lý lỗi theo thứ tự của Salon có thể sai | Thứ tự kiểm tra của POST Lesson | POST Lesson có cùng thứ tự kiểm tra như Salon (400 → 404 calendar / khung giờ / friend → 422) không? Đề nghị ghi vào mục "Cách hoạt động" của POST Lesson | `[MINOR]` | |
| DOC-CLEAR-15<br>sửa một phần — L1336, L1378 (`end_time` = `start_time` → 422) | (e) | **L1336** · POST Salon `end_time`: "end_time < start_time → booking kết thúc vào ngày hôm sau (ví dụ 22:00 ~ 01:00), giống admin đặt hộ trên LME" | Client gõ nhầm 13:00 ~ 12:00 → API tạo booking 23 tiếng qua ngày, khoá lịch nhân viên tới trưa hôm sau và gửi tin xác nhận. Admin đặt hộ trên web cùng thao tác thì báo lỗi 「開始時間は終了時間よりも前の時間を設定して下さい」 (kho TC-SLN-104 B5, nguồn corpus, chưa chốt). Câu "giống admin đặt hộ trên LME" chỉ đúng với app quản lý (7.3 L1770) | `end_time` < `start_time` cố ý cho đặt qua ngày hay nên chặn như web; nếu cho thì có giới hạn độ dài booking không | Web chặn giờ kết thúc < giờ bắt đầu khi nhập tay; API cố ý khác web không? Nếu giữ, có giới hạn độ dài tối đa của booking qua ngày không, và "LME" ở L1336 là app hay web? | `[MAJOR]` | |
| DOC-CLEAR-20 | (c) | **L736** · POST Lesson `reception_id`: "Khoá học và ngày giờ của booking lấy theo khung giờ này"<br>**L1334** · POST Salon `booking_date`: "Ngày đặt lịch, YYYY-MM-DD"<br>**L1610** · Object Course: "Trả cả course đang ẩn trên trang đặt lịch"<br>**L1797** · 7.4: "Booking ngày đã qua / calendar đang tắt: app cho phép; Public API có chặn không." | Client gửi booking cho ngày hôm qua, cho khoá học / dịch vụ đang ẩn, hoặc calendar / salon đang tắt → không biết 200 hay 422. Nếu 200 thì friend nhận tin xác nhận cho buổi đã qua. Web: Salon chặn ngày quá khứ 「過去の日付は選択できません。」 (kho TC-SLN-104 B2); Lesson không hiện khoá học OFF ở modal đặt hộ (kho TC-LSN-46) — đều là nguồn corpus | API có chặn ngày đã qua, khoá học / dịch vụ đang ẩn, calendar / salon đang tắt không; mã lỗi gì | Booking ngày đã qua / khoá học hoặc dịch vụ đang ẩn / calendar hoặc salon đang tắt → 200 hay 422? Web Salon chặn ngày quá khứ — API theo web hay theo app? | `[MINOR]` | |
| DOC-CLEAR-21 | (a)(c) | **L1357** · POST Salon "Tự phân công nhân viên": "salon có cài phân công khi khách không chỉ định … chọn nhân viên đang hiển thị trên trang đặt lịch và còn trống giờ … Không có nhân viên phù hợp → staff_id giữ null"<br>**L946 – L963** · /salons/detail: không có field nào cho cài đặt tự phân công | (1) Client nhận `staff_id` = null nhưng không biết salon có bật tự phân công không → không biết nên chờ rồi đọc lại hay coi như 指定なし. (2) Tiêu chí ở L1357 thiếu 2 điều kiện so với kho MT-20 ✅: nhân viên **làm được dịch vụ** và **chưa đạt 受付上限** — client tưởng nhân viên không làm dịch vụ đó vẫn có thể được gán | Field cho biết salon bật tự phân công (không / ngẫu nhiên / theo thứ tự); tiêu chí chọn nhân viên đầy đủ | Có thêm field cài đặt tự phân công vào /salons/detail không? Tiêu chí chọn nhân viên có gồm "làm được dịch vụ" và "chưa đạt 受付上限" như web (kho MT-20) không? | `[MINOR]` | |
| DOC-CLEAR-22 | (e) | **L1246** · SalonBooking `payment_method`: "Cách thanh toán khách chọn: prepaid = 事前決済 (thanh toán trước online) … Booking admin đặt hộ luôn là prepaid + no_bill"<br>**L1347** · POST Salon: "payment_method = prepaid"<br>**L1750** · 7.1: "từ cột payment_time 1 / 2" | Booking admin đặt hộ không có thanh toán và khách không chọn gì, nhưng trả `prepaid` ("thanh toán trước online"). Client lọc `prepaid` để đối soát tiền online sẽ tính cả booking admin đặt hộ. Spec salon `db-mapping.md` L104 ghi cột `payment_time` của booking là "1=thanh toán khi đặt, 2=có thể chọn" — khác cách docs hiểu 2 = 現地決済 (spec reverse, cần kiểm chéo) | Nghĩa của `prepaid` với booking admin đặt hộ; giá trị 2 của `payment_time` là 現地決済 hay "có thể chọn" | Booking admin đặt hộ có nên trả `payment_method` = null (không áp dụng) thay vì `prepaid` không? Cột `payment_time` = 2 của booking chắc chắn là khách chọn 現地決済? | `[MINOR]` | |

---

## 5. ④ Dễ đọc (`DOC-UX`)

> Đã rà thuật ngữ JP / VN / EN, nhãn màn hình, bảng lỗi, message tiếng Nhật, cấu trúc mục của bản 11/12. 5 / 6 điểm `DOC-UX` của report 04/12 đã sửa.

| # | Vị trí | Hiện tại | Gợi ý sửa | Severity | Quyết định Leader |
|---|---|---|---|---|---|
| DOC-UX-5<br>chưa sửa | **L1333** · POST Salon `calendar_id`: "Salon ID"<br>**L946** · /salons/detail `data.salon.calendar_id`<br>**L1319** · path `POST /salons/create-bookings` ≠ GET `/salons/bookings` | Tên `calendar_id` cho salon dễ nhầm với calendar Lesson; 2 path khác nhau cho cùng tài nguyên booking (changelog ⑦ L1809 đã giải thích lý do tách path) | Cân nhắc `salon_id`; nếu giữ `calendar_id`, ghi 1 câu ở đầu nhóm Salon "calendar_id = Salon ID" | `[NIT]` | |
| DOC-UX-7 | **L1377** · lỗi POST Salon: message ví dụ "booking_date must be in format YYYY-MM-DD" cho cả nguyên nhân "start_time/end_time không phải HH:mm hợp lệ (gồm 24:00)"<br>**L1380** · message ngày nghỉ: 「…休業日設定を削除してください。」 | Message ví dụ nói `booking_date` trong khi lỗi nằm ở giờ; message ngày nghỉ bảo xoá cài đặt ngày nghỉ — việc client API không làm được (cột "Cách xử lý" lại ghi "Đổi ngày / nhân viên") | Thêm 1 dòng message riêng cho `start_time` / `end_time`; ghi chú cạnh L1380 "message giữ nguyên như app (7.3 L1779) — client xử lý theo cột Cách xử lý" | `[NIT]` | |

---

## 6. Bảo mật & rủi ro (`DOC-SEC` · `DOC-RISK`) — ưu tiên thấp

> Rà nhẹ: ID bot khác (calendar / salon / khung giờ / dịch vụ / nhân viên / friend → 404, L790 – L792, L1373 – L1376), friend đã xoá → 404 (L774), idempotency, retry sau 500. `DOC-SEC` sạch. 3 điểm `DOC-RISK` của report 04/12 đã sửa (L230, L534, L776, L1350).

| # | Chỗ A | Chỗ B | Vấn đề là gì | (A) | (B) | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|
| DOC-RISK-4 | **L230** · 2.1 Idempotency: "Lần đầu đang xử lý: trả 409 in_progress cho tới khi lần đầu kết thúc — server không giải phóng key sau 60 giây" | **L230** · cùng dòng: "Lần đầu lỗi 500: booking có thể đã được tạo. Trước khi gửi lại, tìm booking bằng GET …" | Nếu lần đầu không bao giờ kết thúc (tiến trình bị dừng giữa chừng), key kẹt ở `in_progress` không rõ bao lâu. Client chỉ còn cách đổi key, nhưng docs chỉ hướng dẫn kiểm booking trước khi gửi lại cho trường hợp 500 — đổi key mà không kiểm thì tạo trùng booking và gửi trùng tin | Ghi thời hạn tối đa của trạng thái `in_progress` (vd hết hạn theo TTL 24 giờ của key) và hướng dẫn: hết thời hạn / đổi key thì kiểm booking như sau lỗi 500 | Ghi rõ server luôn kết thúc lần đầu (thành công hoặc lỗi) nên `in_progress` không kẹt; client chỉ cần chờ và gọi lại cùng key | `[MINOR]` | |

---

## 7. Version & changelog (`DOC-VER`) — ưu tiên thấp

> Rà: changelog ⑨ (L1809) ↔ thân docs ↔ diff bản 04/12. `DOC-VER-1` đã sửa (header L140, footer L1830, changelog ⑨). Không có TC nào trong `tasks/`, `MCP/`, `kho-tcs/` dẫn tới endpoint booking của Public API.

| # | Chỗ A | Chỗ B | Vấn đề là gì | (A) | (B) | TC bị ảnh hưởng | Severity | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|
| DOC-VER-2<br>chưa sửa | **L1798** · 7.4: "POST trả data: khác quy ước "POST không trả data" của tài liệu gốc 2.4 — nếu chốt cần ghi thêm ngoại lệ ở tài liệu gốc." | **L296 gốc** · 2.4: "Các POST không trả data"<br>**L400 gốc** · 2.9 Áp dụng: chỉ "POST /messages/push, POST /messages/template, POST /do_action" | Bản này đã tự ghi Idempotency áp dụng thêm cho 2 POST (L230), nhưng 7.4 vẫn chỉ nhắc 2.4. Đọc tài liệu gốc thì 2.9 và bảng §3 gốc chưa có 2 POST tạo booking | Khi chốt 1.4.0, tài liệu gốc cập nhật 2.4, 2.9, §3 | 7.4 liệt kê đủ các mục tài liệu gốc cần sửa | — | `[MINOR]` | |
| DOC-VER-3 | **L1809** · changelog ⑨ (11/12/2026): liệt kê các sửa theo review nội bộ | **L1335** · `start_time` 24:00 → 422<br>**L774** · friend đã xoá khỏi bot → 404<br>**L1237, L1239** · xoá dịch vụ / nhân viên → booking không còn trả về<br>**L1221** · booking qua nửa đêm lọc theo ngày bắt đầu<br>**L1672** · `full_slot` chỉ có ở Lesson<br>**L531 – L532** · nhãn 受付期限 → 「受付開始」 / 「受付終了」 | Các thay đổi hành vi / câu chữ này có trong thân docs nhưng changelog ⑨ không nhắc. Người đọc so bản 04/12 với 11/12 chỉ qua changelog sẽ bỏ sót (vd 24:00 đổi sang bị chặn) | Bổ sung các ý trên vào changelog ⑨ | Giữ nguyên vì bản nháp chưa có client dùng (L140); chỉ ghi đủ khi phát hành bản chính thức | — | `[MINOR]` | |

---

## 8. Khẳng định cần chạy thật (`DOC-CODE`)

> Route chưa có code nên các câu dưới đây **chưa có chứng cứ**. Danh sách cho tester chạy hoặc để `/write-tc` viết TC (`Surface = public-api`, `Nhóm = API`). AI **không** tự gọi API. POST gửi tin chỉ chạy staging. Mã cũ giữ nguyên, cập nhật dòng và expected theo bản 11/12.

| # | Khẳng định (L + trích) | Request tối thiểu để kiểm | Expected theo docs | Để chốt | Môi trường | Kết quả (tester điền) |
|---|---|---|---|---|---|---|
| DOC-CODE-1 | **L772** · "bản ghi đó được chuyển thành booking mới … data.booking.id là ID của bản ghi cũ" | Friend có booking `full_slot` ở khung X → POST Lesson cùng friend, khung X | 200, `data.booking.id` = ID bản ghi `full_slot` cũ, status `admin_booked` | Hành vi docs | staging | |
| DOC-CODE-2 | **L771** · "Action gắn với lựa chọn của friend info được chạy khi giá trị khớp lựa chọn — không phụ thuộc run_actions" | POST Lesson `run_actions` = false, câu radio liên kết friend info có action gửi tin | Friend info được ghi; action của lựa chọn chạy; tin tự động của calendar / khoá học không gửi | Hành vi docs | staging | |
| DOC-CODE-3 | **L764** · Lesson: "khoá học thay thế calendar, không chạy cả hai" | Calendar và khoá học cùng cài 「予約完了時」 → POST `run_actions` = true | Friend chỉ nhận tin + action của khoá học | Hành vi docs | staging | |
| DOC-CODE-4 | **L1357** · tự phân công: "booking được tạo với staff_id = null, response trả ngay … Sau khi phân công xong mới chạy action / message" | Salon bật phân công ngẫu nhiên, POST không `staff_id`, `run_actions` = true | Response `staff_id` = null; sau job: `staff_id` có giá trị, tin gửi sau khi phân công | DOC-CLEAR-21 | staging | |
| DOC-CODE-5 | **L1380 – L1381** · 2 lỗi 422 tiếng Nhật | Nhân viên nghỉ ngày đặt / giờ bị chặn từ Google → POST Salon | 422 + đúng message | Hành vi docs | staging | |
| DOC-CODE-6 | **L1336** · "end_time < start_time → booking kết thúc vào ngày hôm sau" · **L1378** end = start → 422 | POST Salon 22:00 ~ 01:00; 10:00 ~ 10:00 | 200, `booking_date` "… 22:00 ~ 翌01:00"; 422 "end_time must be different from start_time." | DOC-CLEAR-15 | staging | |
| DOC-CODE-7 | **L524** · `booked_count` "là số LME dùng để quyết định khung giờ đã đầy" | Khung có `booked_count` = `capacity` → bạn bè đặt qua LINE | LINE báo đầy | Hành vi docs | staging | |
| DOC-CODE-8 | **L1155** · "booking request chờ duyệt không chiếm giờ" | Booking `request` giờ X của nhân viên A → bạn bè khác đặt giờ X với A qua LINE | Đặt được | Hành vi docs | staging | |
| DOC-CODE-9 | **L498** · "to_date − from_date ≤ 30 ngày (tối đa 31 ngày tính cả 2 đầu)" | receptions `from_date` 2026-12-01, `to_date` 2026-12-31 / 2027-01-01 | 200 / 422 "Date range must not exceed 31 days" | Hành vi docs | staging | |
| DOC-CODE-10 | **L1247** · "booking do hệ thống tự phân công nhân viên không cộng staff_bill" | Booking không chỉ định, được phân công sang nhân viên có `staff_bill` > 0 → GET /salons/bookings | `payment_amount` = giá dịch vụ | Hành vi docs | staging | |
| DOC-CODE-11 | **L1132** · `to_date` mặc định "from_date + 30 ngày" | work-schedules chỉ gửi `from_date`; gửi `from_date` > `to_date` | Trả 31 ngày; 422 "from_date must be <= to_date" | Hành vi docs | staging | |
| DOC-CODE-14 | **L770** · "bot Free đã hết hạn mức → booking vẫn được tạo (200), message không được gửi; action vẫn chạy" | Bot Free hết hạn mức → POST `run_actions` = true, calendar có tin + action gắn tag | 200; tin không tới friend; tag được gắn | Hành vi docs | staging | |
| DOC-CODE-15 | **L1338** · "Salon loại 個人 → luôn gán nhân viên 「運営者」 … kể cả ID không tồn tại — không trả 404" | Salon 個人, POST `staff_id` = 999 | 200, `staff_name` "運営者" | Hành vi docs | staging | |
| DOC-CODE-16 | **L1349** · thứ tự kiểm tra lỗi của POST Salon | POST Salon `staff_id` không tồn tại + thiếu câu bắt buộc | 404 "Staff not found" (404 trước 422) | DOC-CLEAR-4 | staging | |
| DOC-CODE-17 | **L764** · "actions.on_approve / messages.on_approve của khoá học không chạy khi admin đặt hộ" | Calendar リクエスト制; khoá học chỉ cài 「予約リクエスト承認時」 → POST `run_actions` = true | Theo docs: friend nhận tin + action 承認 của calendar | DOC-SPEC-8 | staging | |
| DOC-CODE-18 | **L1335** · "24:00 → 422. Không bắt buộc theo bước setting_time_unit" | POST Salon `start_time` 24:00; 10:10 với `setting_time_unit` = 30 | 422; 200 | Hành vi docs | staging | |

---

## 9. Tổng hợp

| Severity (còn mở) | ① INT | ② SPEC | ③ CLEAR | ④ UX | SEC | RISK | VER | Tổng |
|---|---|---|---|---|---|---|---|---|
| `[BLOCKER]` | 0 | 0 | 0 | — | 0 | 0 | 0 | 0 |
| `[MAJOR]` | 0 | 1 | 1 | — | 0 | 0 | 0 | 2 |
| `[MINOR]` | 1 | 0 | 5 | 0 | 0 | 1 | 2 | 9 |
| `[NIT]` | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |

`DOC-CODE`: 16 khẳng định cần chạy thật (không tính severity).

### Đối chiếu 10 điểm WSSJ tự nêu ở 7.4

| Điểm 7.4 | Finding liên quan |
|---|---|
| **L1789** · số bản 1.4.0 | Không có finding (header L140 + changelog ⑨ đã ghi rõ bản nháp) |
| **L1790** · lấy `form_id` (chưa có GET /forms) | Ngoài phạm vi (`/forms/responses`) |
| **L1791** · `answers[].value` 4 điểm | Ngoài phạm vi (`/forms/responses`) |
| **L1792** · câu trả lời của friend đã xoá | Ngoài phạm vi (`/forms/responses`) |
| **L1793** · giờ trống Salon | Không có finding mới (`DOC-INT-1` đã sửa — L1155) |
| **L1794** · giờ làm 24h / theo thứ | Không có finding |
| **L1795** · kiểm tra quá tải | Không có finding mới (`DOC-RISK-3` đã sửa — L534, L776, L1350) |
| **L1796** · mặc định `run_actions` | Không có finding mới (`DOC-CLEAR-5`, `-19` đã sửa) |
| **L1797** · booking ngày đã qua / calendar tắt | DOC-CLEAR-20 |
| **L1798** · POST trả data | DOC-VER-2 |

### Câu hỏi gửi WSSJ / dev (copy được)

1. `[1.4.0 (11/12) · mục 4 POST /salons/create-bookings]` `staff_id` nhận cả nhân viên đang ẩn, nhưng `staff[]` của /salons/detail không có nhân viên ẩn. Client lấy ID nhân viên ẩn ở đâu? Có thêm nhân viên ẩn + cờ `visible` vào /salons/detail không? — `DOC-INT-14`
2. `[1.4.0 (11/12) · mục 4 POST /lesson-calendars/create-bookings]` Calendar リクエスト制, khoá học chỉ cài 「予約リクエスト承認時」 (không cài 「予約完了時」), admin đặt hộ `run_actions` = true: docs nói chạy tin 承認 của calendar; cảnh báo trên màn hình khoá học 「このアクションが設定されている場合は、全体設定の予約（リクエスト承認）時アクションは稼働しません。」 nói tin của calendar không chạy. Bên nào đúng? — `DOC-SPEC-8`
3. `[1.4.0 (11/12) · mục 4 POST create-bookings, 6.6]` `selected_friend_type` có phân biệt hoa / thường không (`"Friend"` → 200 hay 422)? — `DOC-CLEAR-2`
4. `[1.4.0 (11/12) · mục 4 POST /lesson-calendars/create-bookings]` Đề nghị ghi thứ tự kiểm tra lỗi của POST Lesson như POST Salon (L1349). — `DOC-CLEAR-4`
5. `[1.4.0 (11/12) · mục 4 POST /salons/create-bookings]` Web chặn giờ kết thúc < giờ bắt đầu khi nhập tay (「開始時間は終了時間よりも前の時間を設定して下さい」). API cố ý cho đặt qua ngày khác web không? Nếu giữ, có giới hạn độ dài booking qua ngày không? "LME" ở L1336 là app hay web? — `DOC-CLEAR-15`
6. `[1.4.0 (11/12) · mục 4 POST create-bookings, 7.4]` Booking ngày đã qua / khoá học hoặc dịch vụ đang ẩn / calendar hoặc salon đang tắt → 200 hay 422? Web Salon chặn ngày quá khứ — API theo web hay theo app? — `DOC-CLEAR-20`
7. `[1.4.0 (11/12) · mục 4 GET /salons/detail, POST /salons/create-bookings]` Có thêm field cho biết salon bật tự phân công nhân viên (không / ngẫu nhiên / theo thứ tự) không? Tiêu chí chọn nhân viên có gồm "làm được dịch vụ" và "chưa đạt 受付上限" không? — `DOC-CLEAR-21`
8. `[1.4.0 (11/12) · mục 5 SalonBooking]` Booking admin đặt hộ có nên trả `payment_method` = null thay vì `prepaid` không? Cột `payment_time` = 2 của booking chắc chắn là khách chọn 現地決済? — `DOC-CLEAR-22`
9. `[1.4.0 (11/12) · mục 4, 5]` Đề nghị chỉnh câu chữ: tên `calendar_id` của Salon; message riêng cho lỗi `start_time` / `end_time`; ghi chú message ngày nghỉ giữ như app. — `DOC-UX-5`, `DOC-UX-7`
10. `[1.4.0 (11/12) · mục 2.1 Idempotency]` Lần đầu không bao giờ kết thúc thì key ở `in_progress` tối đa bao lâu? Hết thời hạn đó / đổi key thì client có cần kiểm booking như sau lỗi 500 không? — `DOC-RISK-4`
11. `[1.3.0 · mục 2.4, 2.9, 3]` Khi chốt 1.4.0, tài liệu gốc có cập nhật 2.4, danh sách Idempotency ở 2.9 và bảng §3 không? — `DOC-VER-2`
12. `[1.4.0 (11/12) · mục 8]` Đề nghị bổ sung vào changelog ⑨: `start_time` 24:00 → 422, friend đã xoá → 404, xoá dịch vụ / nhân viên thì booking không còn trả về, lọc theo ngày bắt đầu với booking qua nửa đêm, `full_slot` chỉ Lesson, nhãn 受付期限. — `DOC-VER-3`

### Việc sau review

- [ ] Leader chốt các dòng `Quyết định Leader` (ưu tiên §2 → §5).
- [ ] Cập nhật [public-api-spec.md](../../spec-features/api-public/public-api-spec.md) lên bản `1.4.0` (README `api-public`: markdown là bản workflow đọc, HTML là bản gốc).
- [ ] TC bị ảnh hưởng ở §7 → không có.
- [ ] Chạy `DOC-CODE` ở §8 (hoặc `/write-tc` để viết TC `public-api`).

---

## 10. Trạng thái 44 điểm của report 04/12

| Điểm (report 04/12) | Nội dung ngắn | Trạng thái | Căn cứ ở bản 11/12 | Mã ở report này |
|---|---|---|---|---|
| DOC-INT-1 | "Booking đang hiệu lực" có gồm `request` không | Đã sửa | **L1155**: "booking request chờ duyệt không chiếm giờ" — khớp L524 | — |
| DOC-INT-2 | Biên 31 ngày | Đã sửa | **L498**, **L1132**: "to_date − from_date ≤ 30 ngày (tối đa 31 ngày tính cả 2 đầu)"; **L545**, **L1167** | — |
| DOC-INT-3 | Thiếu field theo `selected_friend_type` trả 422, trái 2.6 gốc | Đã sửa (theo 400) | **L738 – L739**, **L743**, **L788 – L789**, **L1372** | — |
| DOC-INT-4 | `form_id` không thuộc salon dùng chung message | Đã sửa | **L1382**: "does not belong to this salon" | — |
| DOC-INT-5 | `calendar_manager_name` Salon có thể null | Đã sửa | **L877**, **L947**: cột "Có thể null" = — | — |
| DOC-INT-6 | Booking 3215 không có trong Ví dụ 1 | Đã sửa | **L655 – L672**: 3215 đứng đầu Ví dụ 1; **L713** `total_items` 3 | — |
| DOC-INT-7 | 3215 dữ liệu vô lý | Đã sửa | **L715**: admin_booked / no_bill, có câu trả lời form; **L249** viết lại | — |
| DOC-INT-8 | Stats salon 278 | Đã sửa | **L909**: `course_count` 2, `staff_count` 2 | — |
| DOC-INT-9 | `outside_season` | Đã sửa | **L1112**: `seasonal` [] | — |
| DOC-INT-10 | 4410 / 4411 khác quy tắc 受付期間 | Đã sửa | **L531**: "cài ở cấp calendar, mọi khung giờ dùng chung quy tắc"; **L583 – L584** | — |
| DOC-INT-11 | Response POST bỏ câu trả lời rỗng | Đã sửa | **L829**, **L1414** có `answer` ""; **L1657**, **L759** | — |
| DOC-INT-13 | Tag 111–114 / 201–204 không có trong tài liệu gốc | Đã sửa (theo hướng B) | **L1809** ①: "tag, template, calendar, salon trong ví dụ booking là dữ liệu mẫu riêng" | — |
| DOC-SPEC-1 ✅ | Nhãn 6.6 theo GUI | Đã sửa theo quyết định Leader | **L737**, **L1721**, **L1723 – L1724** | — |
| DOC-SPEC-4 ✅ | Liệt kê đủ trường hợp không ghi friend info | Đã sửa theo quyết định Leader | **L771**, **L1358** | — |
| DOC-SPEC-7 ✅ | Lesson đổi tên thành レッスン予約 | Đã sửa theo quyết định Leader | **L138**, **L192**, **L282** | — |
| DOC-CLEAR-1 | Validate `answer` | Đã sửa | **L750**, **L759**, **L797 – L800** | — |
| DOC-CLEAR-2 | Độ dài `user_name` / hoa-thường / 24:00 / `setting_time_unit` | Sửa một phần | **L739**, **L800**: `user_name` ≤ 255; **L1335**: 24:00 → 422, không theo `setting_time_unit`. Còn thiếu hoa / thường | DOC-CLEAR-2 |
| DOC-CLEAR-3 | Tên dịch vụ / nhân viên đã xoá | Đã trả lời | **L1237**, **L1239**: xoá dịch vụ / nhân viên thì LME xoá booking, API không trả về — khớp kho TC-SLN-249 (booking chuyển sang 「削除済み予約」) | — |
| DOC-CLEAR-4 | Thứ tự lỗi; salon 1 nhân viên + `staff_id` sai | Sửa một phần | **L1349**: thứ tự kiểm tra của Salon; **L1338**: loại 個人 bỏ qua `staff_id`. POST Lesson chưa có thứ tự | DOC-CLEAR-4 |
| DOC-CLEAR-5 | `run_actions` chạy key nào | Đã sửa | **L764** (Lesson), **L1351** (Salon). Phát sinh điểm mới | DOC-SPEC-8 |
| DOC-CLEAR-6 | Hạn mức gói Free | Đã sửa | **L770** | — |
| DOC-CLEAR-7 | Tự phân công nhân viên | Đã sửa | **L1357**. Phát sinh điểm mới | DOC-CLEAR-21 |
| DOC-CLEAR-8 | `payment_amount` khi tự phân công | Đã sửa | **L1247**, **L1347** | — |
| DOC-CLEAR-9 | `limit_per_customer` | Đã sửa | **L1350**, **L1646** | — |
| DOC-CLEAR-10 | `full_slot` chỉ Lesson | Đã sửa | **L1672** | — |
| DOC-CLEAR-11 | Nhân viên ẩn | Đã sửa | **L1338**. Phát sinh điểm mới | DOC-INT-14 |
| DOC-CLEAR-12 | 現地決済 | Đã sửa | **L1246** `payment_method`; **L1687**; ví dụ **L1281**, **L1301**. Phát sinh điểm mới | DOC-CLEAR-22 |
| DOC-CLEAR-14 | Friend chặn / bị chặn / đã xoá | Đã sửa | **L774**, **L1360** | — |
| DOC-CLEAR-15 | `end_time` ≤ `start_time` | Sửa một phần | **L1378**: `end_time` = `start_time` → 422. **L1336**: `end_time` < `start_time` vẫn qua ngày | DOC-CLEAR-15 |
| DOC-CLEAR-16 | Booking qua nửa đêm | Đã sửa | **L1240** ghi 翌; **L1221** | — |
| DOC-CLEAR-17 | `from_date` Salon lọc theo ngày nào | Đã sửa | **L1216 – L1217**, **L1221** | — |
| DOC-CLEAR-18 | "Salon chỉ có 1 nhân viên" là loại 個人? | Đã sửa | **L1148**, **L1239**, **L1338** | — |
| DOC-CLEAR-19 | Action friend info khi `run_actions` = false | Đã sửa | **L725**, **L771**, **L1323** | — |
| DOC-UX-1 | Message đảo ngày | Đã sửa | **L544**, **L1166** | — |
| DOC-UX-2 | "0 hoặc null" | Đã sửa | **L1236**, **L1238**; ví dụ **L1273** | — |
| DOC-UX-3 | Đồng bộ bảng lỗi / Idempotency / pagination / §3 | Đã sửa | **L539**, **L1329**, **L235**, **L262**, **L267** | — |
| DOC-UX-4 | Message ngày nghỉ bị cắt | Đã sửa | **L1380** | — |
| DOC-UX-5 | `calendar_id` cho salon; 2 path | Chưa sửa | **L1333**, **L946**, **L1319** | DOC-UX-5 |
| DOC-UX-6 | 受付期間 → 受付期限 | Đã sửa | **L531 – L532** | — |
| DOC-RISK-1 | Giải phóng key sau 60 giây | Đã sửa | **L230**. Phát sinh điểm mới | DOC-RISK-4 |
| DOC-RISK-2 | Retry sau 500 | Đã sửa | **L230** | — |
| DOC-RISK-3 | Kiểm `remaining` không nguyên tử | Đã sửa | **L534**, **L776**, **L1350** | — |
| DOC-VER-1 | Header 04/12 có thay đổi 09/12 | Đã sửa | **L140**, **L1830**, changelog ⑨ **L1809** | — |
| DOC-VER-2 | Tài liệu gốc 2.4 / 2.9 / §3 | Chưa sửa | **L1798** chỉ nhắc 2.4 | DOC-VER-2 |

**Tổng:** 39 đã sửa / đã trả lời · 3 sửa một phần · 2 chưa sửa. 5 điểm đã sửa phát sinh điểm mới ở report này (`DOC-SPEC-8`, `DOC-CLEAR-21`, `DOC-INT-14`, `DOC-CLEAR-22`, `DOC-RISK-4`).
