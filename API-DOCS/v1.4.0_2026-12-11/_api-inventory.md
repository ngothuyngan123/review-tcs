# Inventory docs Public API — Đặc tả bổ sung LME Public API v1 — Booking & Form response · bản 1.4.0

> Nguồn: `spec-features/api-public/docs/api_v2_booking_v3_v1.4.0.html` · sinh bởi `scripts/api_docs_extract.py inventory` · **L = số dòng trong file HTML nguồn** (dùng để trích dẫn trong report).
> Ô trống = docs không ghi → nguyên liệu `DOC-MISS`. KHÔNG sửa tay — chạy lại script.

## Endpoint (11)

| # | Method · Path | Tiêu đề | L |
|---|---|---|---|
| 1 | `GET /lesson-calendars` | Lấy danh sách calendar đặt lịch | L279 |
| 2 | `GET /lesson-calendars/detail` | Lấy chi tiết cấu hình calendar đặt lịch | L364 |
| 3 | `GET /lesson-calendars/receptions` | Lấy danh sách khung giờ tiếp nhận | L489 |
| 4 | `GET /lesson-calendars/bookings` | Lấy lịch sử booking của calendar | L595 |
| 5 | `POST /lesson-calendars/create-bookings` | Tạo booking cho calendar đặt lịch | L721 |
| 6 | `GET /salons` | Lấy danh sách salon đặt lịch | L851 |
| 7 | `GET /salons/detail` | Lấy chi tiết cấu hình salon đặt lịch | L932 |
| 8 | `GET /salons/work-schedules` | Lấy lịch làm việc của nhân viên | L1123 |
| 9 | `GET /salons/bookings` | Lấy lịch sử booking của salon | L1208 |
| 10 | `POST /salons/create-bookings` | Tạo booking cho salon | L1319 |
| 11 | `GET /forms/responses` | Lấy danh sách câu trả lời form | L1432 |

## `GET /lesson-calendars` — Lấy danh sách calendar đặt lịch (L279)

### [input] Request header (L285)
| L | Header | Bắt buộc | Mô tả |
|---|---|---|---|
| L286 | X-LME-API-KEY | Bắt buộc | API key (tài liệu gốc 2.2). |

### [input] Query parameter (L288)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L289 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L290 | limit | integer | Tuỳ chọn | Số calendar/trang, 1–500. > 500 bị kẹp về 500 + warnings. | 100 |
| L291 | calendar_manager_names | string, CSV | Tuỳ chọn | Tìm gần đúng (chứa chuỗi) theo tên quản lý nội bộ calendar_manager_name, không phân biệt hoa/thường. Mỗi giá trị được trim; giá trị rỗng/trùng bị bỏ qua. Nhiều giá trị → OR. | Không lọc theo tên |

### [output] Response (L295)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L298 | data.calendars[] | array<LessonCalendarSummary> | — | Calendar của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L299 | data.not_found_calendar_manager_names | array<string> | — | Chỉ xuất hiện khi truyền calendar_manager_names và có giá trị không khớp calendar nào — liệt kê các giá trị đó. |
| L300 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo. Hiện có: limit_clamped. |
| L301 | pagination | Pagination | — | total_items = số calendar sau khi lọc. |

### [field] Object LessonCalendarSummary (L304)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L307 | calendar_id | integer | — | Calendar ID — dùng cho /lesson-calendars/detail và /lesson-calendars/bookings. |
| L308 | calendar_manager_name | string | — | Tên quản lý nội bộ trên LME (エルメ上での管理名) — không hiển thị cho end user. |
| L309 | calendar_line_name | string | — | Tên hiển thị phía LINE (店舗名) — end user thấy trên màn hình đặt lịch. |
| L310 | enable_use_calendar | boolean | — | true = calendar đang bật. |
| L311 | stats.course_count | integer | — | Số khoá học của calendar (gồm cả khoá học đang ẩn). |
| L312 | stats.total_bookings | integer | — | Số booking đang hiệu lực — status approved + admin_booked + request_cancel. Cộng từ bộ đếm của các khung giờ tiếp nhận (chưa xoá). |
| L313 | stats.total_cancels | integer | — | Số booking đã huỷ — status cancelled + admin_cancelled. Cùng cách tính với total_bookings. |
| L314 | created_at | datetime | — | Ngày tạo calendar. |

### [error] Lỗi riêng (L318)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L319 | 400 | invalid_request | Parameter 'page' has an invalid format (expected a numeric value). | page/limit không phải số nguyên | Truyền số nguyên |
| L320 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |

## `GET /lesson-calendars/detail` — Lấy chi tiết cấu hình calendar đặt lịch (L364)

### [input] Query parameter (L370)
| L | Parameter | Type | Bắt buộc | Mô tả |
|---|---|---|---|---|
| L371 | calendar_id | integer | Bắt buộc | Calendar ID (từ /lesson-calendars). Mỗi request lấy 1 calendar. |

### [output] Response (L375)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L378 | data.calendar.calendar_id | integer | — | Calendar ID. |
| L379 | data.calendar.calendar_manager_name | string | — | Tên quản lý nội bộ trên LME (管理名). |
| L380 | data.calendar.calendar_line_name | string | — | Tên hiển thị phía LINE (店舗名). |
| L381 | data.calendar.description_top | string | Có | Mô tả hiển thị đầu màn hình đặt lịch. |
| L382 | data.calendar.image_top | string | Có | URL ảnh đầu màn hình đặt lịch. |
| L383 | data.calendar.enable_use_calendar | boolean | — | true = calendar đang bật. |
| L384 | data.calendar.courses[] | array<Course> | — | Khoá học, sắp theo thứ tự hiển thị. |
| L385 | data.calendar.forms[] | array<BookingFormQuestion> | — | Câu hỏi form khi đặt lịch. |
| L386 | data.calendar.booking_settings | BookingSettings | — | Cài đặt duyệt / huỷ + action / message theo sự kiện (không có limit_per_customer). |
| L387 | data.calendar.created_at | datetime | — | Ngày tạo. |
| L388 | data.calendar.updated_at | datetime | — | Ngày cập nhật. |

### [error] Lỗi riêng (L391)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L392 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền param | Thêm calendar_id |
| L393 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | Truyền chuỗi hoặc nhiều ID dạng CSV | Truyền 1 ID số |
| L394 | 404 | not_found | Lesson calendar not found: 999 | Calendar không tồn tại, đã xoá hoặc thuộc bot khác | Làm mới danh sách qua /lesson-calendars |

## `GET /lesson-calendars/receptions` — Lấy danh sách khung giờ tiếp nhận (L489)

### [input] Query parameter (L495)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L496 | calendar_id | integer | Bắt buộc | Calendar ID (từ /lesson-calendars). | — |
| L497 | from_date | date | Tuỳ chọn | Ngày của khung giờ từ (bao gồm), YYYY-MM-DD. | Hôm nay (giờ Nhật) |
| L498 | to_date | date | Tuỳ chọn | Ngày của khung giờ đến (bao gồm). Phải ≥ from_date và to_date − from_date ≤ 30 ngày (tối đa 31 ngày tính cả 2 đầu, ví dụ 2026-12-01 → 2026-12-31). | from_date + 30 ngày |
| L499 | course_ids | integer, CSV | Tuỳ chọn | Chỉ lấy khung giờ của các khoá học này (courses[].id của /lesson-calendars/detail). Nhiều ID → OR. | Mọi khoá học |
| L500 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L501 | limit | integer | Tuỳ chọn | Số khung giờ/trang, 1–500. | 100 |

### [output] Response (L505)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L508 | data.receptions[] | array<Reception> | — | Khung giờ của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L509 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L510 | pagination | Pagination | — | total_items = số khung giờ khớp điều kiện. |

### [field] Object Reception (L513)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L516 | reception_id | integer | — | ID khung giờ — dùng cho POST /lesson-calendars/create-bookings; trùng với reception_id của GET /lesson-calendars/bookings. |
| L517 | course_id | integer | — | ID khoá học của khung giờ. |
| L518 | course_name | string | — | Tên khoá học hiện tại. |
| L519 | date | date | — | Ngày diễn ra, YYYY-MM-DD. |
| L520 | start_time | string | — | Giờ bắt đầu HH:mm. |
| L521 | end_time | string | — | Giờ kết thúc HH:mm. |
| L522 | limit_type | string | — | limited = giới hạn số chỗ theo capacity / unlimited = không giới hạn. |
| L523 | capacity | integer | Có | Số chỗ tối đa (定員). null khi unlimited. |
| L524 | booked_count | integer | — | Số chỗ đã dùng — booking approved + admin_booked + request_cancel. Đây là số LME dùng để quyết định khung giờ đã đầy khi khách đặt qua LINE. |
| L525 | remaining | integer | Có | capacity − booked_count (không âm). null khi unlimited. 0 = đã đầy. |
| L526 | counts.approved | integer | — | Số booking approved + admin_booked. |
| L527 | counts.request | integer | — | Số booking request (chờ duyệt — chưa tính vào booked_count). |
| L528 | counts.request_cancel | integer | — | Số booking request_cancel. |
| L529 | counts.cancelled | integer | — | Số booking cancelled + admin_cancelled. |
| L530 | counts.full_slot | integer | — | Số khách đăng ký nhận thông báo khi có chỗ trống (full_slot). |
| L531 | accept_from | datetime | Có | Thời điểm bắt đầu nhận đặt lịch qua LINE theo cài đặt 受付期限 → 「受付開始」 của calendar (cài ở cấp calendar, mọi khung giờ dùng chung quy tắc). null = không giới hạn thời điểm bắt đầu. |
| L532 | accept_until | datetime | — | Hạn chót nhận đặt lịch qua LINE theo cài đặt 受付期限 → 「受付終了」 của calendar; không cài thì bằng giờ bắt đầu của khung giờ. |

### [error] Lỗi riêng (L536)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L537 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền calendar_id | Thêm param |
| L538 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | calendar_id/page/limit không phải số nguyên | Truyền số nguyên |
| L539 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |
| L540 | 404 | not_found | Lesson calendar not found: 999 | Calendar không tồn tại / đã xoá / thuộc bot khác | Làm mới qua /lesson-calendars |
| L541 | 404 | not_found | course_ids not found: [999] | Khoá học không thuộc calendar | Lấy ID từ /lesson-calendars/detail |
| L542 | 422 | validation_error | course_ids must contain positive integer IDs (comma-separated), got: abc | course_ids không phải số | Truyền ID số |
| L543 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L544 | 422 | validation_error | from_date must be <= to_date | Khoảng ngày đảo ngược | Đổi lại thứ tự |
| L545 | 422 | validation_error | Date range must not exceed 31 days | to_date − from_date > 30 ngày | Chia nhỏ khoảng ngày |

## `GET /lesson-calendars/bookings` — Lấy lịch sử booking của calendar (L595)

### [input] Query parameter (L601)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L602 | calendar_id | integer | Bắt buộc | Calendar ID (từ /lesson-calendars). | — |
| L603 | from_date | date | Tuỳ chọn | Lọc theo ngày của khung giờ (booking_date) từ ngày này (bao gồm), YYYY-MM-DD. | Không giới hạn đầu |
| L604 | to_date | date | Tuỳ chọn | Lọc theo ngày của khung giờ đến ngày này (bao gồm), YYYY-MM-DD. Phải ≥ from_date. | Không giới hạn cuối |
| L605 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L606 | limit | integer | Tuỳ chọn | Số booking/trang, 1–500. | 100 |

### [output] Response (L611)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L614 | data.bookings[] | array<LessonBooking> | — | Booking của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L615 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L616 | pagination | Pagination | — | total_items = số booking khớp điều kiện (mọi status). |

### [field] Object LessonBooking (L619)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L622 | id | integer | — | Booking ID. |
| L623 | reception_id | integer | — | ID khung giờ tiếp nhận. |
| L624 | course_id | integer | Có | ID khoá học. |
| L625 | course_name | string | — | Tên khoá học lưu tại thời điểm đặt (snapshot); nếu booking không lưu tên thì lấy tên hiện tại của khoá học; không có khoá học → "指定なし". |
| L626 | booking_date | string | — | Ngày + giờ bắt đầu ~ kết thúc của khung giờ, YYYY-MM-DD HH:mm ~ HH:mm. |
| L627 | lmessage_friend_id | integer | Có | Friend ID của LME. null nếu booking không gắn với friend. |
| L628 | line_friend_id | string | Có | LINE user ID. null nếu booking không gắn với friend. |
| L629 | user_name | string | Có | Có gắn friend → tên LINE hiện tại của friend; không gắn friend → tên nhập khi đặt lịch. |
| L630 | status | string | — | Trạng thái booking — xem 6.1. |
| L631 | payment_status | string | — | Trạng thái thanh toán — xem 6.2. |
| L632 | payment_amount | integer | Có | Số tiền của booking (yên). Có giá trị kể cả khi chưa thanh toán — trạng thái xem ở payment_status. 0 với khoá học miễn phí; null nếu không có dữ liệu. |
| L633 | form_answers[] | array<BookingFormAnswer> | — | Câu trả lời form khi đặt lịch. Mảng rỗng nếu không có. |
| L634 | created_at | datetime | — | Thời điểm tạo booking. |

### [error] Lỗi riêng (L637)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L638 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền calendar_id | Thêm param |
| L639 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | calendar_id/page/limit không phải số nguyên | Truyền số nguyên |
| L640 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |
| L641 | 404 | not_found | Lesson calendar not found: 999 | Calendar không tồn tại / đã xoá / thuộc bot khác | Làm mới danh sách qua /lesson-calendars |
| L642 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L643 | 422 | validation_error | from_date must be <= to_date | Khoảng ngày đảo ngược | Đổi lại thứ tự |

## `POST /lesson-calendars/create-bookings` — Tạo booking cho calendar đặt lịch (L721)

### [input] Request header (L728)
| L | Header | Bắt buộc | Mô tả |
|---|---|---|---|
| L729 | X-LME-API-KEY | Bắt buộc | Key scope full. |
| L730 | Content-Type | Bắt buộc | application/json |
| L731 | Idempotency-Key | Khuyến nghị | ≤ 100 ký tự (tài liệu gốc 2.9). Bỏ trống → không chống tạo trùng. |

### [input] Request body (L734)
| L | Field | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L735 | calendar_id | integer | Bắt buộc | Calendar ID (từ /lesson-calendars). | 400 |
| L736 | reception_id | integer | Bắt buộc | ID khung giờ tiếp nhận (受付枠) — lấy từ /lesson-calendars/receptions. Khoá học và ngày giờ của booking lấy theo khung giờ này. | 400 |
| L737 | selected_friend_type | string | Bắt buộc | Cách chỉ định khách đặt lịch (6.6): friend → khách là friend của bot, chỉ định bằng lmessage_friend_id; guest → khách không phải friend, chỉ nhập tên bằng user_name (booking không gắn friend). Tương ứng mục 「追加するお客様」 khi admin đặt hộ trên LME: friend = 「エルメ上に表示されている」, guest = 「LINE公式アカウントに友だち追加していない」「または、エルメ上に表示されていない」. | 400 |
| L738 | lmessage_friend_id | integer | Có điều kiện | Friend được đặt lịch. Bắt buộc khi selected_friend_type = friend; không gửi khi guest. | friend → 400 |
| L739 | user_name | string | Có điều kiện | Tên khách, tối đa 255 ký tự (vượt → 422). Bắt buộc khi selected_friend_type = guest; không gửi khi friend (tên lấy theo tên LINE của friend). | guest → 400 |
| L740 | form_answers | array<BookingFormAnswerInput> | Tuỳ chọn | Câu trả lời cho câu hỏi form khi đặt lịch (forms[] của /lesson-calendars/detail). Câu hỏi required = true phải có câu trả lời. | Không lưu câu trả lời (lỗi 422 nếu calendar có câu hỏi bắt buộc) |
| L741 | run_actions | boolean | Tuỳ chọn | true → chạy action và gửi message tự động như khi admin đặt hộ với tuỳ chọn 「アクションを実行する」 — chạy những gì xem ở "Cách hoạt động". Chỉ có tác dụng khi selected_friend_type = friend (bỏ qua với guest). | false |

### [input] Object BookingFormAnswerInput (L746)
| L | Field | Type | Bắt buộc | Mô tả |
|---|---|---|---|---|
| L749 | form_id | integer | Bắt buộc | ID câu hỏi — forms[].id của endpoint detail tương ứng. ID không thuộc calendar / salon → 422. |
| L750 | answer | string \| array<string> | Bắt buộc | Câu trả lời, theo form_type của câu hỏi: text / textarea → string. radio → string, phải là 1 trong các lựa chọn của options. checkbox → mảng string, mỗi phần tử phải thuộc options. datetime → YYYY-MM-DD (câu chỉ hỏi ngày) hoặc YYYY-MM-DD HH:mm (câu có ghi giờ). Sai kiểu (vd gửi string cho checkbox) → 400; giá trị không thuộc options hoặc sai định dạng ngày giờ → 422. |

### [output] Response (L780)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L783 | data.booking | LessonBooking | — | Booking vừa tạo — cùng cấu trúc với phần tử của GET /lesson-calendars/bookings. |

### [error] Lỗi riêng (L786)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L787 | 400 | invalid_request | calendar_id is required. | Thiếu calendar_id / reception_id / selected_friend_type | Thêm field |
| L788 | 400 | invalid_request | lmessage_friend_id is required when selected_friend_type is friend. | friend nhưng thiếu lmessage_friend_id | Thêm lmessage_friend_id |
| L789 | 400 | invalid_request | user_name is required when selected_friend_type is guest. | guest nhưng thiếu / rỗng user_name | Thêm user_name |
| L790 | 404 | not_found | Lesson calendar not found: 999 | Calendar không tồn tại / đã xoá / thuộc bot khác | Làm mới qua /lesson-calendars |
| L791 | 404 | not_found | Reception not found: 9999 | Khung giờ không tồn tại, đã xoá hoặc thuộc calendar khác | Kiểm tra reception_id |
| L792 | 404 | not_found | Friend not found | lmessage_friend_id không tồn tại hoặc thuộc bot khác | Kiểm tra lại qua /friends |
| L793 | 422 | validation_error | selected_friend_type must be one of: friend, guest | Giá trị selected_friend_type không hợp lệ | Dùng friend hoặc guest |
| L794 | 422 | validation_error | user_name must not be specified when selected_friend_type is friend. | Gửi kèm field của loại còn lại (user_name với friend, lmessage_friend_id với guest) | Bỏ field thừa |
| L795 | 422 | validation_error | form_answers[0].form_id 999 does not belong to this calendar. | Câu hỏi không thuộc calendar | Lấy ID từ /lesson-calendars/detail |
| L796 | 422 | validation_error | Required question is not answered: form_id 536 | Thiếu câu trả lời cho câu hỏi bắt buộc | Bổ sung form_answers |
| L797 | 400 | invalid_request | form_answers[0].answer must be an array for checkbox question. | answer sai kiểu so với form_type | Xem BookingFormAnswerInput |
| L798 | 422 | validation_error | form_answers[0].answer is not a valid option: form_id 540 | Giá trị radio / checkbox không thuộc options; hoặc datetime sai định dạng | Lấy lựa chọn từ forms[].options |
| L799 | 422 | validation_error | Duplicate form_id in form_answers: 536 | 1 form_id gửi nhiều lần | Gộp về 1 phần tử |
| L800 | 422 | validation_error | user_name must not exceed 255 characters. | user_name quá 255 ký tự | Rút gọn tên |

## `GET /salons` — Lấy danh sách salon đặt lịch (L851)

### [input] Query parameter (L857)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L858 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L859 | limit | integer | Tuỳ chọn | Số salon/trang, 1–500. | 100 |
| L860 | calendar_manager_names | string, CSV | Tuỳ chọn | Tìm gần đúng (chứa chuỗi) theo calendar_manager_name, không phân biệt hoa/thường. Mỗi giá trị được trim; giá trị rỗng/trùng bị bỏ qua. Nhiều giá trị → OR. | Không lọc theo tên |

### [output] Response (L864)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L867 | data.salons[] | array<SalonSummary> | — | Salon của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L868 | data.not_found_calendar_manager_names | array<string> | — | Chỉ xuất hiện khi truyền calendar_manager_names và có giá trị không khớp salon nào. |
| L869 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L870 | pagination | Pagination | — | total_items = số salon sau khi lọc. |

### [field] Object SalonSummary (L873)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L876 | calendar_id | integer | — | Salon ID — dùng cho /salons/detail và /salons/bookings. |
| L877 | calendar_manager_name | string | — | Tên quản lý nội bộ trên LME (エルメ上での管理名, tối đa 10 ký tự) — không hiển thị cho end user. |
| L878 | calendar_line_name | string | — | Tên hiển thị phía LINE (店舗名, tối đa 30 ký tự). |
| L879 | enable_use_calendar | boolean | — | true = salon đang bật. |
| L880 | use_course | boolean | — | true = bật chức năng chọn dịch vụ (course). |
| L881 | use_staff | boolean | — | true = bật chức năng chọn nhân viên (staff). |
| L882 | stats.course_count | integer | — | Số dịch vụ (chưa xoá, gồm cả dịch vụ đang ẩn). |
| L883 | stats.staff_count | integer | — | Số nhân viên đang hiển thị trên trang đặt lịch (= số phần tử staff[] của /salons/detail). |
| L884 | stats.total_bookings | integer | — | Số booking đang hiệu lực (chưa xoá) — status approved + admin_booked + request_cancel. Cùng định nghĩa với /lesson-calendars. |
| L885 | stats.total_cancels | integer | — | Số booking đã huỷ (chưa xoá) — status cancelled + admin_cancelled. |
| L886 | created_at | datetime | — | Ngày tạo salon. |

### [error] Lỗi riêng (L889)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L890 | 400 | invalid_request | Parameter 'page' has an invalid format (expected a numeric value). | page/limit không phải số nguyên | Truyền số nguyên |
| L891 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |

## `GET /salons/detail` — Lấy chi tiết cấu hình salon đặt lịch (L932)

### [input] Query parameter (L938)
| L | Parameter | Type | Bắt buộc | Mô tả |
|---|---|---|---|---|
| L939 | calendar_id | integer | Bắt buộc | Salon ID (từ /salons). Mỗi request lấy 1 salon. |

### [output] Response (L943)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L946 | data.salon.calendar_id | integer | — | Salon ID. |
| L947 | data.salon.calendar_manager_name | string | — | Tên quản lý nội bộ trên LME (管理名). |
| L948 | data.salon.calendar_line_name | string | — | Tên hiển thị phía LINE (店舗名). |
| L949 | data.salon.enable_use_calendar | boolean | — | true = salon đang bật. |
| L950 | data.salon.use_course | boolean | — | true = bật chức năng chọn dịch vụ. |
| L951 | data.salon.use_staff | boolean | — | true = bật chức năng chọn nhân viên (cùng giá trị với /salons). |
| L952 | data.salon.setting_time_unit | integer | — | Đơn vị thời gian (phút) của slot đặt lịch (mặc định 30). |
| L953 | data.salon.description_top | string | Có | Mô tả hiển thị đầu màn hình đặt lịch. |
| L954 | data.salon.image_top | string | Có | URL ảnh đầu màn hình đặt lịch. |
| L955 | data.salon.menus[] | array<MenuGroup> | — | Nhóm dịch vụ. |
| L956 | data.salon.staff[] | array<Staff> | — | Nhân viên đang hiển thị trên trang đặt lịch. |
| L957 | data.salon.forms[] | array<BookingFormQuestion> | — | Câu hỏi form khi đặt lịch. |
| L958 | data.salon.booking_settings | BookingSettings | — | Cài đặt duyệt / huỷ + limit_per_customer + action / message theo sự kiện. |
| L959 | data.salon.time_free.before_minutes | integer | — | Buffer trước booking (phút). 0 = không có. |
| L960 | data.salon.time_free.after_minutes | integer | — | Buffer sau booking (phút). 0 = không có. |
| L961 | data.salon.seasonal[] | array<object> | — | Khoảng ngày áp dụng cài đặt theo mùa — mỗi phần tử {date_start, date_end} (YYYY-MM-DD). Mảng rỗng nếu không dùng. |
| L962 | data.salon.created_at | datetime | — | Ngày tạo. |
| L963 | data.salon.updated_at | datetime | — | Ngày cập nhật. |

### [field] Object MenuGroup (L967)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L970 | menu_name | string | Có | Tên nhóm dịch vụ. null với nhóm dịch vụ chưa phân nhóm. |
| L971 | menu_image | string | Có | URL ảnh nhóm dịch vụ. |
| L972 | courses[] | array<Course> | — | Dịch vụ trong nhóm (chưa xoá, gồm cả dịch vụ đang ẩn), sắp theo thứ tự trong nhóm. |

### [field] Object Staff (L976)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L979 | id | integer | — | Staff ID. |
| L980 | staff_name | string | — | Tên nhân viên. |
| L981 | staff_image | string | Có | URL ảnh nhân viên. |
| L982 | staff_description | string | Có | Mô tả nhân viên. |
| L983 | staff_bill | integer | — | Phụ thu chỉ định nhân viên (yên); 0 = không phụ thu. |
| L984 | is_all_course | boolean | — | true = phụ trách tất cả dịch vụ. |
| L985 | course_ids | string | Có | ID dịch vụ phụ trách, nối bằng dấu phẩy (ví dụ "349,538"). Khi is_all_course = true field này vẫn có thể có giá trị — dùng is_all_course để xác định phạm vi. |
| L986 | actions | ItemActions | Có | Action chạy khi khách chọn nhân viên này. |
| L987 | messages | ItemMessages | Có | Message gửi khi khách chọn nhân viên này. |

### [error] Lỗi riêng (L990)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L991 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền param | Thêm calendar_id |
| L992 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | Truyền chuỗi hoặc nhiều ID dạng CSV | Truyền 1 ID số |
| L993 | 404 | not_found | Salon not found: 999 | Salon không tồn tại, đã xoá hoặc thuộc bot khác | Làm mới danh sách qua /salons |

## `GET /salons/work-schedules` — Lấy lịch làm việc của nhân viên (L1123)

### [input] Query parameter (L1129)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L1130 | calendar_id | integer | Bắt buộc | Salon ID (từ /salons). | — |
| L1131 | from_date | date | Tuỳ chọn | Từ ngày (bao gồm), YYYY-MM-DD. | Hôm nay (giờ Nhật) |
| L1132 | to_date | date | Tuỳ chọn | Đến ngày (bao gồm). Phải ≥ from_date và to_date − from_date ≤ 30 ngày (tối đa 31 ngày tính cả 2 đầu). | from_date + 30 ngày |
| L1133 | staff_id | integer | Tuỳ chọn | Chỉ lấy lịch của nhân viên này (staff[].id của /salons/detail). | Mọi nhân viên |

### [output] Response (L1137)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1140 | data.schedules[] | array<WorkSchedule> | — | Mỗi phần tử = 1 nhân viên × 1 ngày có giờ làm. Mảng rỗng khi không có. |

### [field] Object WorkSchedule (L1143)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1146 | date | date | — | Ngày, YYYY-MM-DD. |
| L1147 | staff_id | integer | — | Staff ID — dùng làm staff_id của POST /salons/create-bookings. |
| L1148 | staff_name | string | — | Tên nhân viên. Salon loại 個人 (「1人で運営している（個人タイプ）」) có đúng 1 nhân viên do LME tự tạo, tên "運営者" (giống app). |
| L1149 | outside_season | boolean | — | true = ngày nằm ngoài khoảng cài đặt theo mùa (seasonal của /salons/detail) khi salon dùng chức năng này. |
| L1150 | times[] | array<object> | — | Các khoảng giờ làm trong ngày, mỗi phần tử {start_time, end_time} (HH:mm), sắp theo giờ bắt đầu. |

### [error] Lỗi riêng (L1160)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L1161 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền calendar_id | Thêm param |
| L1162 | 400 | invalid_request | Parameter 'staff_id' has an invalid format (expected a numeric value). | calendar_id/staff_id không phải số nguyên | Truyền số nguyên |
| L1163 | 404 | not_found | Salon not found: 999 | Salon không tồn tại / đã xoá / thuộc bot khác | Làm mới qua /salons |
| L1164 | 404 | not_found | Staff not found: 999 | Nhân viên không thuộc salon | Lấy ID từ /salons/detail |
| L1165 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L1166 | 422 | validation_error | from_date must be <= to_date | Khoảng ngày đảo ngược | Đổi lại thứ tự |
| L1167 | 422 | validation_error | Date range must not exceed 31 days | to_date − from_date > 30 ngày | Chia nhỏ khoảng ngày |

## `GET /salons/bookings` — Lấy lịch sử booking của salon (L1208)

### [input] Query parameter (L1214)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L1215 | calendar_id | integer | Bắt buộc | Salon ID (từ /salons). | — |
| L1216 | from_date | date | Tuỳ chọn | Lọc theo ngày diễn ra của booking (booking_date) từ ngày này (bao gồm), YYYY-MM-DD. | Không giới hạn đầu |
| L1217 | to_date | date | Tuỳ chọn | Lọc theo ngày diễn ra của booking đến ngày này (bao gồm), YYYY-MM-DD. Phải ≥ from_date. | Không giới hạn cuối |
| L1218 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L1219 | limit | integer | Tuỳ chọn | Số booking/trang, 1–500. | 100 |

### [output] Response (L1224)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1227 | data.bookings[] | array<SalonBooking> | — | Booking của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L1228 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L1229 | pagination | Pagination | — | total_items = số booking khớp điều kiện (mọi status). |

### [field] Object SalonBooking (L1232)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1235 | id | integer | — | Booking ID. |
| L1236 | course_id | integer | Có | ID dịch vụ. null nếu không chỉ định dịch vụ (LME lưu 0 hoặc trống đều trả null). |
| L1237 | course_name | string | — | Tên hiện tại của dịch vụ. Không chỉ định dịch vụ → "指定なし". Khi dịch vụ bị xoá, LME xoá luôn mọi booking của dịch vụ đó nên booking này không còn được trả về. |
| L1238 | staff_id | integer | Có | ID nhân viên. null nếu không chỉ định nhân viên (LME lưu 0 hoặc trống đều trả null). |
| L1239 | staff_name | string | — | Tên hiện tại của nhân viên. Không chỉ định nhân viên → "指定なし"; salon loại 個人 → "運営者". Khi nhân viên bị xoá, LME xoá luôn mọi booking của nhân viên đó nên booking này không còn được trả về. |
| L1240 | booking_date | string | — | Ngày + giờ bắt đầu ~ kết thúc, YYYY-MM-DD HH:mm ~ HH:mm. Booking qua nửa đêm ghi 翌 trước giờ kết thúc, giống LME: 2026-12-12 22:00 ~ 翌01:00. Ngày trong chuỗi là ngày bắt đầu. |
| L1241 | lmessage_friend_id | integer | Có | Friend ID của LME. null nếu booking không gắn với friend. |
| L1242 | line_friend_id | string | Có | LINE user ID. null nếu booking không gắn với friend. |
| L1243 | user_name | string | Có | Có gắn friend → tên LINE hiện tại của friend; không gắn friend → tên nhập khi đặt lịch. |
| L1244 | status | string | — | Trạng thái booking — xem 6.1. |
| L1245 | payment_status | string | — | Trạng thái thanh toán — xem 6.2. |
| L1246 | payment_method | string | — | Cách thanh toán khách chọn: prepaid = 事前決済 (thanh toán trước online) / on_site = 現地決済 (thanh toán tại salon). Booking on_site + payment_status = unpaid là trạng thái bình thường (LME hiển thị 「現地決済」), không phải khách chưa trả online. Booking admin đặt hộ luôn là prepaid + no_bill. |
| L1247 | payment_amount | integer | Có | Tổng tiền của booking (yên) = giá dịch vụ + phụ thu nhân viên (staff_bill) — phụ thu chỉ cộng khi nhân viên được chỉ định lúc đặt; booking do hệ thống tự phân công nhân viên không cộng staff_bill. Có giá trị kể cả khi chưa thanh toán. null nếu không có dữ liệu. |
| L1248 | form_answers[] | array<BookingFormAnswer> | — | Câu trả lời form khi đặt lịch. Mảng rỗng nếu không có. |
| L1249 | created_at | datetime | — | Thời điểm tạo booking. |

### [error] Lỗi riêng (L1252)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L1253 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền calendar_id | Thêm param |
| L1254 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | calendar_id/page/limit không phải số nguyên | Truyền số nguyên |
| L1255 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |
| L1256 | 404 | not_found | Salon not found: 999 | Salon không tồn tại / đã xoá / thuộc bot khác | Làm mới danh sách qua /salons |
| L1257 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L1258 | 422 | validation_error | from_date must be <= to_date | Khoảng ngày đảo ngược | Đổi lại thứ tự |

## `POST /salons/create-bookings` — Tạo booking cho salon (L1319)

### [input] Request header (L1326)
| L | Header | Bắt buộc | Mô tả |
|---|---|---|---|
| L1327 | X-LME-API-KEY | Bắt buộc | Key scope full. |
| L1328 | Content-Type | Bắt buộc | application/json |
| L1329 | Idempotency-Key | Khuyến nghị | ≤ 100 ký tự (tài liệu gốc 2.9). Bỏ trống → không chống tạo trùng. |

### [input] Request body (L1332)
| L | Field | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L1333 | calendar_id | integer | Bắt buộc | Salon ID (từ /salons). | 400 |
| L1334 | booking_date | date | Bắt buộc | Ngày đặt lịch, YYYY-MM-DD, giờ Nhật. | 400 |
| L1335 | start_time | string | Bắt buộc | Giờ bắt đầu HH:mm (00:00–23:59; 24:00 → 422). Không bắt buộc theo bước setting_time_unit — giống admin đặt hộ trên LME. | 400 |
| L1336 | end_time | string | Bắt buộc | Giờ kết thúc HH:mm. end_time < start_time → booking kết thúc vào ngày hôm sau (ví dụ 22:00 ~ 01:00), giống admin đặt hộ trên LME. end_time = start_time → 422 (LME sẽ hiểu thành booking 24 giờ; API chặn để tránh gửi nhầm). | 400 |
| L1337 | course_id | integer | Tuỳ chọn | Dịch vụ (menus[].courses[].id của /salons/detail). | Không chỉ định dịch vụ (course_name = "指定なし") |
| L1338 | staff_id | integer | Tuỳ chọn | Nhân viên (staff[].id của /salons/detail). Nhận cả nhân viên đang ẩn trên trang đặt lịch (giống admin đặt hộ trên LME). Salon loại 個人 → luôn gán nhân viên 「運営者」 và bỏ qua giá trị gửi lên (kể cả ID không tồn tại — không trả 404). | Không chỉ định nhân viên (response staff_id = null) |
| L1339 | selected_friend_type | string | Bắt buộc | friend → chỉ định friend bằng lmessage_friend_id; guest → khách không phải friend, nhập tên bằng user_name. Quy tắc giống POST /lesson-calendars/create-bookings (6.6). | 400 |
| L1340 | lmessage_friend_id | integer | Có điều kiện | Friend được đặt lịch. Bắt buộc khi selected_friend_type = friend; không gửi khi guest. | friend → 400 |
| L1341 | user_name | string | Có điều kiện | Tên khách, tối đa 255 ký tự (vượt → 422). Bắt buộc khi selected_friend_type = guest; không gửi khi friend. | guest → 400 |
| L1342 | form_answers | array<BookingFormAnswerInput> | Tuỳ chọn | Câu trả lời cho forms[] của /salons/detail. Câu hỏi bắt buộc phải có câu trả lời. | Không lưu câu trả lời |
| L1343 | run_actions | boolean | Tuỳ chọn | true → chạy action và gửi message tự động như khi admin đặt hộ với 「アクションを実行する」. Chỉ có tác dụng khi selected_friend_type = friend (bỏ qua với guest). | false |

### [output] Response (L1365)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1368 | data.booking | SalonBooking | — | Booking vừa tạo — cùng cấu trúc với phần tử của GET /salons/bookings. |

### [error] Lỗi riêng (L1371)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L1372 | 400 | invalid_request | booking_date is required. | Thiếu calendar_id / booking_date / start_time / end_time / selected_friend_type; hoặc thiếu lmessage_friend_id / user_name theo selected_friend_type (cùng message với POST Lesson) | Thêm field |
| L1373 | 404 | not_found | Salon not found: 999 | Salon không tồn tại / đã xoá / thuộc bot khác | Làm mới qua /salons |
| L1374 | 404 | not_found | Course not found: 999 | Dịch vụ không thuộc salon hoặc đã xoá | Lấy ID từ /salons/detail |
| L1375 | 404 | not_found | Staff not found: 999 | Nhân viên không thuộc salon hoặc đã xoá | Lấy ID từ /salons/detail |
| L1376 | 404 | not_found | Friend not found | lmessage_friend_id không tồn tại hoặc thuộc bot khác | Kiểm tra lại qua /friends |
| L1377 | 422 | validation_error | booking_date must be in format YYYY-MM-DD | Sai định dạng ngày; start_time/end_time không phải HH:mm hợp lệ (gồm 24:00) | Sửa định dạng |
| L1378 | 422 | validation_error | end_time must be different from start_time. | end_time = start_time | Sửa giờ kết thúc |
| L1379 | 422 | validation_error | selected_friend_type must be one of: friend, guest | selected_friend_type sai giá trị hoặc gửi kèm field của loại còn lại — cùng các lỗi 422 của POST /lesson-calendars/create-bookings | Xem 6.6 |
| L1380 | 422 | validation_error | 指定された日時には休業日が設定されています。休業日に予約を追加することはできませんので、休業日設定を削除してください。 | Nhân viên được chỉ định nghỉ vào ngày đặt (hoặc ngày hôm sau với booking qua nửa đêm) | Đổi ngày / nhân viên |
| L1381 | 422 | validation_error | 指定の時間帯はブロックされています。予約時間を変更してください。 | Trùng thời gian bị chặn từ Google カレンダー (tính cả buffer time) | Đổi giờ |
| L1382 | 422 | validation_error | form_answers[0].form_id 999 does not belong to this salon. | Câu hỏi không thuộc salon | Lấy ID từ /salons/detail |
| L1383 | 422 | validation_error | Required question is not answered: form_id 483 | Thiếu câu trả lời cho câu hỏi bắt buộc | Bổ sung form_answers |
| L1384 | 400 / 422 | — | (cùng message với POST Lesson) | answer sai kiểu (400) / không thuộc options, form_id trùng, user_name quá 255 ký tự (422) | Xem POST Lesson |

## `GET /forms/responses` — Lấy danh sách câu trả lời form (L1432)

### [input] Query parameter (L1438)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L1439 | form_id | integer | Bắt buộc | ID form (回答フォーム). Mỗi request lấy câu trả lời của 1 form. | — |
| L1440 | lmessage_friend_id | integer | Tuỳ chọn | Chỉ lấy câu trả lời của friend này. Friend không tồn tại / thuộc bot khác → 404. | Mọi friend |
| L1441 | from_date | date | Tuỳ chọn | Lọc theo ngày trả lời (answered_at) từ ngày này (bao gồm), YYYY-MM-DD, giờ Nhật. | Không giới hạn đầu |
| L1442 | to_date | date | Tuỳ chọn | Lọc theo ngày trả lời đến ngày này (bao gồm). Phải ≥ from_date. | Không giới hạn cuối |
| L1443 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L1444 | limit | integer | Tuỳ chọn | Số câu trả lời/trang, 1–500. | 100 |

### [output] Response (L1449)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1452 | data.form_id | integer | — | ID form. |
| L1453 | data.form_name | string | — | Tên quản lý của form trên LME (フォーム名). |
| L1454 | data.responses[] | array<FormResponse> | — | Câu trả lời của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L1455 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L1456 | pagination | Pagination | — | total_items = tổng số câu trả lời khớp điều kiện (không phải số phần tử của trang hiện tại). |

### [output] Object FormResponse (L1459)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1462 | id | integer | — | ID câu trả lời (回答ID). |
| L1463 | lmessage_friend_id | integer | — | Friend ID của LME của người trả lời. |
| L1464 | line_friend_id | string | Có | LINE user ID. null nếu không còn dữ liệu friend. |
| L1465 | line_name | string | — | Tên LINE hiện tại của friend. Chuỗi rỗng "" nếu không lấy được. |
| L1466 | answers[] | array<FormAnswerItem> | — | Câu trả lời từng câu hỏi, theo thứ tự lưu tại thời điểm trả lời (snapshot). Mảng rỗng nếu không có dữ liệu. |
| L1467 | duration_seconds | integer | Có | Thời gian friend dùng để trả lời (giây), tính từ lúc mở form đến lúc gửi. null nếu không ghi nhận được. |
| L1468 | answered_at | datetime | — | Thời điểm gửi câu trả lời. |

### [field] Object FormAnswerItem (L1471)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1474 | question | string | — | Tiêu đề câu hỏi tại thời điểm trả lời — trùng với tên cột khi tải CSV câu trả lời trên LME. Không đổi khi câu hỏi được sửa sau đó. |
| L1475 | field_name | string | — | Tên hệ thống của câu hỏi trong form (ví dụ text_1, select_3, date_time). Dùng để phân biệt 2 câu hỏi trùng tiêu đề; không phải giá trị hiển thị. |
| L1476 | value | string \| array<string> \| object | Có | Giá trị trả lời, nguyên trạng như LME lưu: câu hỏi nhập chữ → string; chọn nhiều → array<string>; ngày giờ → object. null hoặc "" nếu bỏ trống câu không bắt buộc. |

### [error] Lỗi riêng (L1481)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L1482 | 400 | invalid_request | Missing required parameter 'form_id'. | Không truyền form_id | Thêm param |
| L1483 | 400 | invalid_request | Parameter 'form_id' has an invalid format (expected a numeric value). | form_id/lmessage_friend_id/page/limit không phải số nguyên | Truyền số nguyên |
| L1484 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |
| L1485 | 404 | not_found | Form not found: 999 | Form không tồn tại, đã xoá hoặc thuộc bot khác | Kiểm tra lại form_id |
| L1486 | 404 | not_found | Friend not found | lmessage_friend_id không tồn tại hoặc thuộc bot khác | Kiểm tra lại ID qua /friends |
| L1487 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L1488 | 422 | validation_error | from_date must be <= to_date | Khoảng ngày đảo ngược | Đổi lại thứ tự |

## Bảng ngoài endpoint (quy ước chung · object · bảng giá trị · changelog)

#### › 2. Quy ước chung › 2.1 Áp dụng từ tài liệu gốc
### [other] 2.1 Áp dụng từ tài liệu gốc (L221)
| L | Hạng mục | Quy ước | Tài liệu gốc |
|---|---|---|---|
| L224 | Base URL | Production https://api.lmes.jp / Staging https://api-stg.lmes.jp. Mọi endpoint nằm dưới /v1. | 2.1 |
| L225 | Xác thực | Header X-LME-API-KEY ở mọi request. Bot được suy ra từ API key — không truyền bot_id. | 2.2 |
| L226 | Định dạng response | {success, request_id, data, pagination}; lỗi {success:false, request_id, error:{code, message}}. | 2.4 |
| L227 | Status code & mã lỗi | Bảng mã lỗi và "Lỗi chung — áp dụng cho mọi endpoint" (401/403/404 endpoint/429/500). Mỗi endpoint ở mục 4 chỉ liệt kê lỗi riêng. | 2.6 |
| L228 | Định dạng request | POST gửi JSON với Content-Type: application/json; JSON lỗi / field sai kiểu → 400; field lạ bị bỏ qua. | 2.3 |
| L229 | Rate limit | GET thuộc nhóm Đọc (300 request / phút / bot), POST thuộc nhóm Ghi (60 request / phút / bot) — dùng chung hạn mức với các endpoint khác của bot. | 2.7 |
| L230 | Idempotency | Áp dụng thêm cho POST /lesson-calendars/create-bookings và POST /salons/create-bookings: gửi header Idempotency-Key để retry không tạo trùng booking. Khác tài liệu gốc ở 2 điểm, vì POST tạo booking có gửi message không thu hồi được: Lần đầu đang xử lý: trả 409 in_progress cho tới khi lần đầu kết thúc — server không giải phóng key sau 60 giây. Lần đầu lỗi 500: booking có thể đã được tạo. Trước khi … | 2.9 |
| L235 | Phân trang | page mặc định 1 (bỏ trống, 0, âm → 1). limit mặc định 100, 1–500; > 500 kẹp về 500 + data.warnings: ["limit_clamped"]; ≤ 0 → 400. Endpoint danh sách trong tài liệu này đều trả khối pagination ở cấp gốc — trừ /salons/work-schedules (không phân trang, giới hạn bằng khoảng ngày ≤ 31 ngày) (object Pagination: page, limit, total_items, total_pages, has_next). | 2.8 |

#### › 2. Quy ước chung › 2.2 Ngày giờ, URL ảnh, enum
### [other] 2.2 Ngày giờ, URL ảnh, enum (L239)
| L | Hạng mục | Quy ước |
|---|---|---|
| L242 | Ngày (query) | YYYY-MM-DD, theo giờ Nhật. Sai định dạng hoặc ngày không tồn tại → 422 validation_error; from_date > to_date → 422. |
| L243 | Ngày giờ (response) | created_at, updated_at, answered_at: YYYY-MM-DDTHH:mm:ss+09:00. |
| L244 | Khung giờ booking | booking_date: chuỗi YYYY-MM-DD HH:mm ~ HH:mm (ngày + giờ bắt đầu ~ giờ kết thúc, giờ Nhật). |
| L245 | URL ảnh | image_top, course_image, menu_image, staff_image: URL đầy đủ; null nếu chưa cài. |
| L246 | Enum | status, payment_status, form_type, approve_type, cancel_type trả unknown nếu dữ liệu LME có giá trị ngoài danh sách ở mục 6. Client nên xử lý được giá trị mới. |
| L247 | Placeholder | Nội dung message (messages.*) trả nguyên trạng như cài trên LME, gồm cả placeholder chưa thay ({name}, [LESSON_CALENDAR_date_time], [SALON_CALENDAR_course]…). |

#### › 3. Danh sách API
### [other] 3. Danh sách API (L255)
| L | Method | Path | Mục đích | Scope | Rate limit | Phân trang |
|---|---|---|---|---|---|---|
| L258 | GET | /v1/lesson-calendars | Danh sách calendar đặt lịch (Lesson) kèm thống kê | read / full | Đọc | Có |
| L259 | GET | /v1/lesson-calendars/detail | Cấu hình chi tiết 1 calendar | read / full | Đọc | Không |
| L260 | GET | /v1/lesson-calendars/receptions | Khung giờ tiếp nhận + số chỗ còn trống | read / full | Đọc | Có |
| L261 | GET | /v1/lesson-calendars/bookings | Lịch sử booking của 1 calendar | read / full | Đọc | Có |
| L262 | POST | /v1/lesson-calendars/create-bookings | Tạo booking vào 1 khung giờ (admin đặt hộ) | full | Ghi · có Idempotency-Key | — |
| L263 | GET | /v1/salons | Danh sách salon đặt lịch kèm thống kê | read / full | Đọc | Có |
| L264 | GET | /v1/salons/detail | Cấu hình chi tiết 1 salon | read / full | Đọc | Không |
| L265 | GET | /v1/salons/work-schedules | Giờ làm việc theo ngày của nhân viên | read / full | Đọc | Không (≤ 31 ngày) |
| L266 | GET | /v1/salons/bookings | Lịch sử booking của 1 salon | read / full | Đọc | Có |
| L267 | POST | /v1/salons/create-bookings | Tạo booking theo ngày giờ (admin đặt hộ) | full | Ghi · có Idempotency-Key | — |
| L268 | GET | /v1/forms/responses | Danh sách câu trả lời của 1 form (回答フォーム) | read / full | Đọc | Có |

#### › 5. Object dùng chung › 5.1 Action — action tự động
### [field] 5.1 Action — action tự động (L1555)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1558 | type | string | — | Loại action — xem bảng giá trị bên dưới. |
| L1559 | action | string | Có | Thao tác — giá trị theo từng type. |
| L1560 | tag_ids | array<integer> | — | tag: ID các tag được gắn / gỡ. |
| L1561 | scenario_id | integer | — | scenario (start / resume): ID scenario. |
| L1562 | start_from | integer | — | scenario (resume): chạy lại từ ngày thứ N. |
| L1563 | handling_status_id | integer | — | handling_status (attach): ID trạng thái xử lý. |
| L1564 | field_id | integer | — | friend_info: ID friend info field (số âm = field built-in). |
| L1565 | value | string | — | friend_info (set / point_replace / point_plus / point_minus): giá trị ghi vào — field SELECT là nhãn lựa chọn, field POINT là số điểm. Không có khi cài điểm ngẫu nhiên (khoảng điểm xem ở content). |
| L1566 | template_id | integer | — | template: ID template được gửi. |
| L1567 | richmenu_id | integer | — | richmenu (show): ID rich menu được hiển thị. |
| L1568 | content | string | — | Mô tả nội dung action (tên tag / template / scenario… đã được resolve). |

### [other] 5.1 Action — action tự động (L1571)
| L | type | action | Field kèm theo | Mẫu content |
|---|---|---|---|---|
| L1572 | tag | add / remove | tag_ids | タグ「予約確定」をつける / タグ「予約確定」をはずす (nhiều tag nối bằng , ) |
| L1573 | scenario | start / stop / resume | scenario_id (start, resume); start_from (resume) | ステップ「新規登録フォロー」を開始 / ステップ停止 / ステップ「新規登録フォロー」を3日目から再開 |
| L1574 | friend_info | set / clear / today / point_replace / point_plus / point_minus / point_clear | field_id; value (set, point_replace/plus/minus) | 友だち情報「来店回数」に「1」を登録 / 友だち情報「来店回数」に1をプラス / 友だち情報「来店回数」の登録情報を削除 |
| L1575 | handling_status | attach / detach | handling_status_id (attach) | 対応ステータス「対応中」をつける / 対応ステータス外す |
| L1576 | block | block / unblock / hide / show | — | ブロックする / ブロック解除 / 非表示にする / 再表示する |
| L1577 | favorite | add / remove | — | ブックマークつける / ブックマーク外す |
| L1578 | template | send | template_id | テンプレート「予約確定のご案内」を送信 |
| L1579 | text | send | — | テキスト「ご予約ありがとうございます」を送信 (cắt 50 ký tự + ...) |
| L1580 | richmenu | show / hide | richmenu_id (show) | リッチメニュー「会員メニュー」を表示 / リッチメニュー表示を停止 |
| L1581 | remind | start / stop | — | リマインド「前日通知」を開始 / リマインド「前日通知」を停止 |

#### › 5. Object dùng chung › 5.2 ItemActions / ItemMessages — action và message theo khoá học / nhân viên
### [field] 5.2 ItemActions / ItemMessages — action và message theo khoá học / nhân viên (L1594)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1597 | actions.after_booking | array<Action> | — | Chạy sau khi khách đặt lịch xong. Vắng nếu chưa cài. |
| L1598 | actions.on_approve | array<Action> | — | Chạy khi booking được duyệt. Vắng nếu chưa cài. |
| L1599 | messages.after_booking | string | — | Message gửi sau khi khách đặt lịch xong. Vắng nếu chưa cài. |
| L1600 | messages.on_approve | string | — | Message gửi khi booking được duyệt. Vắng nếu chưa cài. |

#### › 5. Object dùng chung › 5.3 Course — khoá học (Lesson) / dịch vụ (Salon)
### [field] 5.3 Course — khoá học (Lesson) / dịch vụ (Salon) (L1611)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1614 | id | integer | — | Course ID. |
| L1615 | course_name | string | — | Tên hiển thị cho end user. |
| L1616 | system_name | string | Có | Tên quản lý nội bộ. |
| L1617 | duration_minutes | integer | — | Thời lượng (phút). |
| L1618 | amount | integer | Có | Giá (yên). 0 = miễn phí; null = chưa cài giá. |
| L1619 | course_image | string | Có | URL ảnh. |
| L1620 | course_description | string | Có | Mô tả. |
| L1621 | visible | boolean | — | true = hiển thị trên trang đặt lịch. |
| L1622 | actions | ItemActions | Có | Action chạy khi khách chọn khoá học / dịch vụ này. |
| L1623 | messages | ItemMessages | Có | Message gửi khi khách chọn khoá học / dịch vụ này. |

#### › 5. Object dùng chung › 5.4 BookingFormQuestion — câu hỏi form khi đặt lịch
### [field] 5.4 BookingFormQuestion — câu hỏi form khi đặt lịch (L1628)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1631 | id | integer | — | ID câu hỏi. |
| L1632 | form_type | string | — | Loại câu hỏi — xem 6.3. |
| L1633 | question | string | — | Nội dung câu hỏi. |
| L1634 | sub_question | string | Có | Câu hỏi phụ / ghi chú. |
| L1635 | required | boolean | — | true = bắt buộc trả lời. |
| L1636 | options | string | Có | Lựa chọn của radio / checkbox, trả nguyên trạng chuỗi lưu trong LME. null với text / textarea / datetime. |

#### › 5. Object dùng chung › 5.5 BookingSettings — cài đặt duyệt / huỷ và action / message theo sự kiện
### [field] 5.5 BookingSettings — cài đặt duyệt / huỷ và action / message theo sự kiện (L1641)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1644 | approve_type | string | Có | Cách xác nhận booking — xem 6.4. null nếu chưa có cài đặt. |
| L1645 | cancel_type | string | Có | Cách xử lý huỷ — xem 6.4. null nếu chưa có cài đặt. |
| L1646 | limit_per_customer | integer | — | Chỉ Salon. Số booking tối đa mỗi khách; 0 = không giới hạn. Chỉ áp dụng khi khách tự đặt qua LINE (đếm booking sắp tới có status approved / admin_booked / request_cancel, gồm cả booking admin đặt hộ). POST /salons/create-bookings không bị chặn bởi giới hạn này. |
| L1647 | actions | object | — | Luôn đủ 8 key sự kiện (6.5). Mỗi value là array<Action>, hoặc null nếu chưa cài. |
| L1648 | messages | object | — | Cùng 8 key với actions. Mỗi value là message text (nguyên trạng, gồm placeholder), hoặc null nếu chưa cài. |

#### › 5. Object dùng chung › 5.6 BookingFormAnswer — câu trả lời form khi đặt lịch
### [field] 5.6 BookingFormAnswer — câu trả lời form khi đặt lịch (L1653)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1656 | question | string | — | Nội dung câu hỏi tại thời điểm đặt lịch. |
| L1657 | answer | string | — | Câu trả lời. Chuỗi rỗng "" nếu khách bỏ trống câu không bắt buộc — kể cả với booking tạo qua POST: câu không gửi trong form_answers vẫn có mặt với answer = "", nên response của POST và GET giống nhau. |

#### › 6. Bảng giá trị › 6.1 status của booking
### [other] 6.1 status của booking (L1667)
| L | Giá trị | Ý nghĩa | Tính vào stats |
|---|---|---|---|
| L1668 | request | Đang chờ admin duyệt. | — |
| L1669 | approved | Đã xác nhận (gồm cả booking được xác nhận tự động). | total_bookings |
| L1670 | admin_booked | Admin đặt hộ từ màn hình quản lý. | total_bookings |
| L1671 | request_cancel | Khách đang yêu cầu huỷ. | total_bookings |
| L1672 | full_slot | Chỉ có ở Lesson. Khung giờ đã đầy — khách đăng ký nhận thông báo khi có chỗ trống (通知受取希望). Không phải booking đã xác nhận. Salon không có chức năng này nên /salons/bookings không trả giá trị này. | — |
| L1673 | cancelled | Khách đã huỷ. | total_cancels |
| L1674 | admin_cancelled | Admin huỷ. | total_cancels |
| L1675 | denied | Admin từ chối. | — |
| L1676 | unknown | Giá trị LME ngoài danh sách trên. | — |

#### › 6. Bảng giá trị › 6.2 payment_status
### [other] 6.2 payment_status (L1680)
| L | Giá trị | Ý nghĩa |
|---|---|---|
| L1681 | unpaid | Chưa thanh toán. |
| L1682 | paid | Đã thanh toán. |
| L1683 | no_bill | Không tính tiền. |
| L1684 | refunded | Đã hoàn tiền. |
| L1685 | unknown | Giá trị LME ngoài danh sách trên. |

#### › 6. Bảng giá trị › 6.3 form_type (BookingFormQuestion)
### [other] 6.3 form_type (BookingFormQuestion) (L1690)
| L | Giá trị | Ý nghĩa | options |
|---|---|---|---|
| L1691 | text | Nhập 1 dòng | null |
| L1692 | textarea | Nhập nhiều dòng | null |
| L1693 | radio | Chọn 1 | chuỗi lựa chọn |
| L1694 | checkbox | Chọn nhiều | chuỗi lựa chọn |
| L1695 | datetime | Ngày giờ | null |
| L1696 | unknown | Giá trị LME ngoài danh sách trên | nguyên trạng |

#### › 6. Bảng giá trị › 6.4 approve_type / cancel_type
### [field] 6.4 approve_type / cancel_type (L1700)
| L | Field | Giá trị | Ý nghĩa |
|---|---|---|---|
| L1701 | approve_type | auto | Tự động xác nhận. |
| L1702 | admin | Cần admin duyệt. |  |
| L1703 | cancel_type | auto | Huỷ ngay khi khách yêu cầu. |
| L1704 | admin | Cần admin duyệt huỷ. |  |
| L1705 | no_cancel | Khách không tự huỷ được. |  |

#### › 6. Bảng giá trị › 6.5 Key sự kiện của BookingSettings
### [other] 6.5 Key sự kiện của BookingSettings (L1709)
| L | Key | Thời điểm |
|---|---|---|
| L1710 | on_auto_approve | Booking được xác nhận tự động (approve_type = auto). |
| L1711 | on_request | Khách gửi yêu cầu đặt lịch (approve_type = admin). |
| L1712 | on_approve | Admin duyệt yêu cầu đặt lịch. |
| L1713 | on_reject | Admin từ chối yêu cầu đặt lịch. |
| L1714 | on_auto_cancel | Booking bị huỷ ngay (cancel_type = auto). |
| L1715 | on_request_cancel | Khách gửi yêu cầu huỷ (cancel_type = admin). |
| L1716 | on_approve_cancel | Admin duyệt yêu cầu huỷ. |
| L1717 | on_reject_cancel | Admin từ chối yêu cầu huỷ. |

#### › 6. Bảng giá trị › 6.6 selected_friend_type (POST tạo booking)
### [other] 6.6 selected_friend_type (POST tạo booking) (L1722)
| L | Giá trị | Ý nghĩa | lmessage_friend_id | user_name | run_actions |
|---|---|---|---|---|---|
| L1723 | friend | Khách là friend của bot (LME: 「エルメ上に表示されている」). Booking gắn với friend; user_name của response = tên LINE của friend. | Bắt buộc | Không gửi (→ 422) | Có tác dụng |
| L1724 | guest | Khách không phải friend (LME: 「LINE公式アカウントに友だち追加していない」「または、エルメ上に表示されていない」 — admin nhập tên khách). Booking không gắn friend — lmessage_friend_id / line_friend_id của response là null. | Không gửi (→ 422) | Bắt buộc | Bỏ qua |

#### › 7. Khác với MCP & điểm cần xác nhận
### [other] 7. Khác với MCP & điểm cần xác nhận (L1732)
| L | Endpoint | MCP tool tương ứng |
|---|---|---|
| L1733 | /lesson-calendars / /lesson-calendars/detail / /lesson-calendars/bookings | list_lesson_calendars / get_lesson_calendar_detail / get_lesson_calendar_bookings |
| L1734 | /salons / /salons/detail / /salons/bookings | list_salons / get_salon_detail / get_salon_bookings |
| L1735 | /forms/responses | get_form_responses |

#### › 7. Khác với MCP & điểm cần xác nhận › 7.3 Khung giờ / lịch làm / POST tạo booking — so với API app quản lý LME
### [other] 7.3 Khung giờ / lịch làm / POST tạo booking — so với API app quản lý LME (L1768)
| L | Endpoint | API app quản lý (PHP routes/api.php) |
|---|---|---|
| L1769 | POST /lesson-calendars/create-bookings | calendar-lesson/add-booking → CalendarLessonController@addNewBooking |
| L1770 | POST /salons/create-bookings | calendar-salon/create-booking → CalendarSalonController@createBooking |
| L1771 | GET /lesson-calendars/receptions | calendar-lesson/get-detail-list-calendar-month-day (displayMode=day) → CalendarLessonController@getDetailListCalendarMonthOrDay |
| L1772 | GET /salons/work-schedules | calendar-salon/get-staff-working → CalendarSalonController@getWorkingStaffDataCustom |

#### › 8. Lịch sử cập nhật
### [other] 8. Lịch sử cập nhật (L1806)
| L | Bản | Ngày | Nội dung thay đổi |
|---|---|---|---|
| L1809 | 1.4.0 (nháp) | 04/12/2026 | ① Chuyển bản bổ sung Lesson / Salon booking (06/10/2026) sang bố cục của tài liệu gốc 1.3.0: request header, cột "Khi bỏ trống" / "Có thể null", bảng lỗi riêng, ví dụ curl / Python / Node.js / Ruby; ví dụ dùng chung friend mẫu với tài liệu gốc (lmessage_friend_id 12345, 12346) — tag, template, calendar, salon trong ví dụ booking là dữ liệu mẫu riêng của tài liệu này. ② Thêm GET /v1/forms/responses… |
| L1826 | bổ sung | 06/10/2026 | Bản bổ sung đầu tiên: 6 API GET nhóm Lesson booking & Salon booking. |

## Tổng hợp

- 11 endpoint · 66 bảng · 188 dòng param/field (input + object) · 72 dòng lỗi

### Param kiểu ID theo endpoint (nguyên liệu ma trận bot A ↔ B — DOC-SEC)

| Endpoint | Param ID (L) |
|---|---|
| `GET /lesson-calendars` | `calendar_id` (L307) |
| `GET /lesson-calendars/detail` | `calendar_id` (L371) |
| `GET /lesson-calendars/receptions` | `calendar_id` (L496), `course_ids` (L499), `reception_id` (L516), `course_id` (L517) |
| `GET /lesson-calendars/bookings` | `calendar_id` (L602), `id` (L622), `reception_id` (L623), `course_id` (L624), `lmessage_friend_id` (L627), `line_friend_id` (L628) |
| `POST /lesson-calendars/create-bookings` | `calendar_id` (L735), `reception_id` (L736), `lmessage_friend_id` (L738), `form_id` (L749) |
| `GET /salons` | `calendar_id` (L876) |
| `GET /salons/detail` | `calendar_id` (L939), `id` (L979), `course_ids` (L985) |
| `GET /salons/work-schedules` | `calendar_id` (L1130), `staff_id` (L1133), `staff_id` (L1147) |
| `GET /salons/bookings` | `calendar_id` (L1215), `id` (L1235), `course_id` (L1236), `staff_id` (L1238), `lmessage_friend_id` (L1241), `line_friend_id` (L1242) |
| `POST /salons/create-bookings` | `calendar_id` (L1333), `course_id` (L1337), `staff_id` (L1338), `lmessage_friend_id` (L1340) |
| `GET /forms/responses` | `form_id` (L1439), `lmessage_friend_id` (L1440) |

Param ID trong object (message / action):

- `tag_ids` (L1560, 5. Object dùng chung › 5.1 Action — action tự động)
- `scenario_id` (L1561, 5. Object dùng chung › 5.1 Action — action tự động)
- `handling_status_id` (L1563, 5. Object dùng chung › 5.1 Action — action tự động)
- `field_id` (L1564, 5. Object dùng chung › 5.1 Action — action tự động)
- `template_id` (L1566, 5. Object dùng chung › 5.1 Action — action tự động)
- `richmenu_id` (L1567, 5. Object dùng chung › 5.1 Action — action tự động)
- `id` (L1614, 5. Object dùng chung › 5.3 Course — khoá học (Lesson) / dịch vụ (Salon))
- `id` (L1631, 5. Object dùng chung › 5.4 BookingFormQuestion — câu hỏi form khi đặt lịch)
