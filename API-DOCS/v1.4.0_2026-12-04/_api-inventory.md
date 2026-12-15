# Inventory docs Public API — Đặc tả bổ sung LME Public API v1 — Booking & Form response · bản 1.4.0

> Nguồn: `spec-features/api-public/docs/api_v2_booking_v2_v1.4.0.html` · sinh bởi `scripts/api_docs_extract.py inventory` · **L = số dòng trong file HTML nguồn** (dùng để trích dẫn trong report).
> Ô trống = docs không ghi → nguyên liệu `DOC-MISS`. KHÔNG sửa tay — chạy lại script.

## Endpoint (11)

| # | Method · Path | Tiêu đề | L |
|---|---|---|---|
| 1 | `GET /lesson-calendars` | Lấy danh sách calendar đặt lịch | L275 |
| 2 | `GET /lesson-calendars/detail` | Lấy chi tiết cấu hình calendar đặt lịch | L360 |
| 3 | `GET /lesson-calendars/receptions` | Lấy danh sách khung giờ tiếp nhận | L485 |
| 4 | `GET /lesson-calendars/bookings` | Lấy lịch sử booking của calendar | L589 |
| 5 | `POST /lesson-calendars/create-bookings` | Tạo booking cho calendar đặt lịch | L711 |
| 6 | `GET /salons` | Lấy danh sách salon đặt lịch | L820 |
| 7 | `GET /salons/detail` | Lấy chi tiết cấu hình salon đặt lịch | L901 |
| 8 | `GET /salons/work-schedules` | Lấy lịch làm việc của nhân viên | L1092 |
| 9 | `GET /salons/bookings` | Lấy lịch sử booking của salon | L1176 |
| 10 | `POST /salons/create-bookings` | Tạo booking cho salon | L1283 |
| 11 | `GET /forms/responses` | Lấy danh sách câu trả lời form | L1382 |

## `GET /lesson-calendars` — Lấy danh sách calendar đặt lịch (L275)

### [input] Request header (L281)
| L | Header | Bắt buộc | Mô tả |
|---|---|---|---|
| L282 | X-LME-API-KEY | Bắt buộc | API key (tài liệu gốc 2.2). |

### [input] Query parameter (L284)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L285 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L286 | limit | integer | Tuỳ chọn | Số calendar/trang, 1–500. > 500 bị kẹp về 500 + warnings. | 100 |
| L287 | calendar_manager_names | string, CSV | Tuỳ chọn | Tìm gần đúng (chứa chuỗi) theo tên quản lý nội bộ calendar_manager_name, không phân biệt hoa/thường. Mỗi giá trị được trim; giá trị rỗng/trùng bị bỏ qua. Nhiều giá trị → OR. | Không lọc theo tên |

### [output] Response (L291)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L294 | data.calendars[] | array<LessonCalendarSummary> | — | Calendar của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L295 | data.not_found_calendar_manager_names | array<string> | — | Chỉ xuất hiện khi truyền calendar_manager_names và có giá trị không khớp calendar nào — liệt kê các giá trị đó. |
| L296 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo. Hiện có: limit_clamped. |
| L297 | pagination | Pagination | — | total_items = số calendar sau khi lọc. |

### [field] Object LessonCalendarSummary (L300)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L303 | calendar_id | integer | — | Calendar ID — dùng cho /lesson-calendars/detail và /lesson-calendars/bookings. |
| L304 | calendar_manager_name | string | — | Tên quản lý nội bộ trên LME (エルメ上での管理名) — không hiển thị cho end user. |
| L305 | calendar_line_name | string | — | Tên hiển thị phía LINE (店舗名) — end user thấy trên màn hình đặt lịch. |
| L306 | enable_use_calendar | boolean | — | true = calendar đang bật. |
| L307 | stats.course_count | integer | — | Số khoá học của calendar (gồm cả khoá học đang ẩn). |
| L308 | stats.total_bookings | integer | — | Số booking đang hiệu lực — status approved + admin_booked + request_cancel. Cộng từ bộ đếm của các khung giờ tiếp nhận (chưa xoá). |
| L309 | stats.total_cancels | integer | — | Số booking đã huỷ — status cancelled + admin_cancelled. Cùng cách tính với total_bookings. |
| L310 | created_at | datetime | — | Ngày tạo calendar. |

### [error] Lỗi riêng (L314)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L315 | 400 | invalid_request | Parameter 'page' has an invalid format (expected a numeric value). | page/limit không phải số nguyên | Truyền số nguyên |
| L316 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |

## `GET /lesson-calendars/detail` — Lấy chi tiết cấu hình calendar đặt lịch (L360)

### [input] Query parameter (L366)
| L | Parameter | Type | Bắt buộc | Mô tả |
|---|---|---|---|---|
| L367 | calendar_id | integer | Bắt buộc | Calendar ID (từ /lesson-calendars). Mỗi request lấy 1 calendar. |

### [output] Response (L371)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L374 | data.calendar.calendar_id | integer | — | Calendar ID. |
| L375 | data.calendar.calendar_manager_name | string | — | Tên quản lý nội bộ trên LME (管理名). |
| L376 | data.calendar.calendar_line_name | string | — | Tên hiển thị phía LINE (店舗名). |
| L377 | data.calendar.description_top | string | Có | Mô tả hiển thị đầu màn hình đặt lịch. |
| L378 | data.calendar.image_top | string | Có | URL ảnh đầu màn hình đặt lịch. |
| L379 | data.calendar.enable_use_calendar | boolean | — | true = calendar đang bật. |
| L380 | data.calendar.courses[] | array<Course> | — | Khoá học, sắp theo thứ tự hiển thị. |
| L381 | data.calendar.forms[] | array<BookingFormQuestion> | — | Câu hỏi form khi đặt lịch. |
| L382 | data.calendar.booking_settings | BookingSettings | — | Cài đặt duyệt / huỷ + action / message theo sự kiện (không có limit_per_customer). |
| L383 | data.calendar.created_at | datetime | — | Ngày tạo. |
| L384 | data.calendar.updated_at | datetime | — | Ngày cập nhật. |

### [error] Lỗi riêng (L387)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L388 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền param | Thêm calendar_id |
| L389 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | Truyền chuỗi hoặc nhiều ID dạng CSV | Truyền 1 ID số |
| L390 | 404 | not_found | Lesson calendar not found: 999 | Calendar không tồn tại, đã xoá hoặc thuộc bot khác | Làm mới danh sách qua /lesson-calendars |

## `GET /lesson-calendars/receptions` — Lấy danh sách khung giờ tiếp nhận (L485)

### [input] Query parameter (L491)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L492 | calendar_id | integer | Bắt buộc | Calendar ID (từ /lesson-calendars). | — |
| L493 | from_date | date | Tuỳ chọn | Ngày của khung giờ từ (bao gồm), YYYY-MM-DD. | Hôm nay (giờ Nhật) |
| L494 | to_date | date | Tuỳ chọn | Ngày của khung giờ đến (bao gồm). Phải ≥ from_date và cách from_date tối đa 31 ngày. | from_date + 30 ngày |
| L495 | course_ids | integer, CSV | Tuỳ chọn | Chỉ lấy khung giờ của các khoá học này (courses[].id của /lesson-calendars/detail). Nhiều ID → OR. | Mọi khoá học |
| L496 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L497 | limit | integer | Tuỳ chọn | Số khung giờ/trang, 1–500. | 100 |

### [output] Response (L501)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L504 | data.receptions[] | array<Reception> | — | Khung giờ của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L505 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L506 | pagination | Pagination | — | total_items = số khung giờ khớp điều kiện. |

### [field] Object Reception (L509)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L512 | reception_id | integer | — | ID khung giờ — dùng cho POST /lesson-calendars/create-bookings; trùng với reception_id của GET /lesson-calendars/bookings. |
| L513 | course_id | integer | — | ID khoá học của khung giờ. |
| L514 | course_name | string | — | Tên khoá học hiện tại. |
| L515 | date | date | — | Ngày diễn ra, YYYY-MM-DD. |
| L516 | start_time | string | — | Giờ bắt đầu HH:mm. |
| L517 | end_time | string | — | Giờ kết thúc HH:mm. |
| L518 | limit_type | string | — | limited = giới hạn số chỗ theo capacity / unlimited = không giới hạn. |
| L519 | capacity | integer | Có | Số chỗ tối đa (定員). null khi unlimited. |
| L520 | booked_count | integer | — | Số chỗ đã dùng — booking approved + admin_booked + request_cancel. Đây là số LME dùng để quyết định khung giờ đã đầy khi khách đặt qua LINE. |
| L521 | remaining | integer | Có | capacity − booked_count (không âm). null khi unlimited. 0 = đã đầy. |
| L522 | counts.approved | integer | — | Số booking approved + admin_booked. |
| L523 | counts.request | integer | — | Số booking request (chờ duyệt — chưa tính vào booked_count). |
| L524 | counts.request_cancel | integer | — | Số booking request_cancel. |
| L525 | counts.cancelled | integer | — | Số booking cancelled + admin_cancelled. |
| L526 | counts.full_slot | integer | — | Số khách đăng ký nhận thông báo khi có chỗ trống (full_slot). |
| L527 | accept_from | datetime | Có | Thời điểm bắt đầu nhận đặt lịch qua LINE theo cài đặt 受付期間 của calendar. null = không giới hạn thời điểm bắt đầu. |
| L528 | accept_until | datetime | — | Hạn chót nhận đặt lịch qua LINE theo cài đặt 受付期間; không cài thì bằng giờ bắt đầu của khung giờ. |

### [error] Lỗi riêng (L532)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L533 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền calendar_id | Thêm param |
| L534 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | calendar_id/page/limit không phải số nguyên | Truyền số nguyên |
| L535 | 404 | not_found | Lesson calendar not found: 999 | Calendar không tồn tại / đã xoá / thuộc bot khác | Làm mới qua /lesson-calendars |
| L536 | 404 | not_found | course_ids not found: [999] | Khoá học không thuộc calendar | Lấy ID từ /lesson-calendars/detail |
| L537 | 422 | validation_error | course_ids must contain positive integer IDs (comma-separated), got: abc | course_ids không phải số | Truyền ID số |
| L538 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L539 | 422 | validation_error | Date range must not exceed 31 days | to_date cách from_date quá 31 ngày, hoặc from_date > to_date | Chia nhỏ khoảng ngày |

## `GET /lesson-calendars/bookings` — Lấy lịch sử booking của calendar (L589)

### [input] Query parameter (L595)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L596 | calendar_id | integer | Bắt buộc | Calendar ID (từ /lesson-calendars). | — |
| L597 | from_date | date | Tuỳ chọn | Lọc theo ngày của khung giờ (booking_date) từ ngày này (bao gồm), YYYY-MM-DD. | Không giới hạn đầu |
| L598 | to_date | date | Tuỳ chọn | Lọc theo ngày của khung giờ đến ngày này (bao gồm), YYYY-MM-DD. Phải ≥ from_date. | Không giới hạn cuối |
| L599 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L600 | limit | integer | Tuỳ chọn | Số booking/trang, 1–500. | 100 |

### [output] Response (L605)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L608 | data.bookings[] | array<LessonBooking> | — | Booking của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L609 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L610 | pagination | Pagination | — | total_items = số booking khớp điều kiện (mọi status). |

### [field] Object LessonBooking (L613)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L616 | id | integer | — | Booking ID. |
| L617 | reception_id | integer | — | ID khung giờ tiếp nhận. |
| L618 | course_id | integer | Có | ID khoá học. |
| L619 | course_name | string | — | Tên khoá học lưu tại thời điểm đặt (snapshot); nếu booking không lưu tên thì lấy tên hiện tại của khoá học; không có khoá học → "指定なし". |
| L620 | booking_date | string | — | Ngày + giờ bắt đầu ~ kết thúc của khung giờ, YYYY-MM-DD HH:mm ~ HH:mm. |
| L621 | lmessage_friend_id | integer | Có | Friend ID của LME. null nếu booking không gắn với friend. |
| L622 | line_friend_id | string | Có | LINE user ID. null nếu booking không gắn với friend. |
| L623 | user_name | string | Có | Có gắn friend → tên LINE hiện tại của friend; không gắn friend → tên nhập khi đặt lịch. |
| L624 | status | string | — | Trạng thái booking — xem 6.1. |
| L625 | payment_status | string | — | Trạng thái thanh toán — xem 6.2. |
| L626 | payment_amount | integer | Có | Số tiền của booking (yên). Có giá trị kể cả khi chưa thanh toán — trạng thái xem ở payment_status. 0 với khoá học miễn phí; null nếu không có dữ liệu. |
| L627 | form_answers[] | array<BookingFormAnswer> | — | Câu trả lời form khi đặt lịch. Mảng rỗng nếu không có. |
| L628 | created_at | datetime | — | Thời điểm tạo booking. |

### [error] Lỗi riêng (L631)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L632 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền calendar_id | Thêm param |
| L633 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | calendar_id/page/limit không phải số nguyên | Truyền số nguyên |
| L634 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |
| L635 | 404 | not_found | Lesson calendar not found: 999 | Calendar không tồn tại / đã xoá / thuộc bot khác | Làm mới danh sách qua /lesson-calendars |
| L636 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L637 | 422 | validation_error | from_date must be <= to_date | Khoảng ngày đảo ngược | Đổi lại thứ tự |

## `POST /lesson-calendars/create-bookings` — Tạo booking cho calendar đặt lịch (L711)

### [input] Request header (L718)
| L | Header | Bắt buộc | Mô tả |
|---|---|---|---|
| L719 | X-LME-API-KEY | Bắt buộc | Key scope full. |
| L720 | Content-Type | Bắt buộc | application/json |
| L721 | Idempotency-Key | Khuyến nghị | ≤ 100 ký tự (tài liệu gốc 2.9). Bỏ trống → không chống tạo trùng. |

### [input] Request body (L724)
| L | Field | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L725 | calendar_id | integer | Bắt buộc | Calendar ID (từ /lesson-calendars). | 400 |
| L726 | reception_id | integer | Bắt buộc | ID khung giờ tiếp nhận (受付枠) — lấy từ /lesson-calendars/receptions. Khoá học và ngày giờ của booking lấy theo khung giờ này. | 400 |
| L727 | selected_friend_type | string | Bắt buộc | Cách chỉ định khách đặt lịch (6.6): friend → khách là friend của bot, chỉ định bằng lmessage_friend_id; guest → khách không phải friend, chỉ nhập tên bằng user_name (booking không gắn friend). Tương ứng lựa chọn 「友だちから選択」/「名前を入力」 khi admin đặt hộ trên LME. | 400 |
| L728 | lmessage_friend_id | integer | Có điều kiện | Friend được đặt lịch. Bắt buộc khi selected_friend_type = friend; không gửi khi guest. | friend → 422 |
| L729 | user_name | string | Có điều kiện | Tên khách. Bắt buộc khi selected_friend_type = guest; không gửi khi friend (tên lấy theo tên LINE của friend). | guest → 422 |
| L730 | form_answers | array<BookingFormAnswerInput> | Tuỳ chọn | Câu trả lời cho câu hỏi form khi đặt lịch (forms[] của /lesson-calendars/detail). Câu hỏi required = true phải có câu trả lời. | Không lưu câu trả lời (lỗi 422 nếu calendar có câu hỏi bắt buộc) |
| L731 | run_actions | boolean | Tuỳ chọn | true → chạy action và gửi message tự động như khi admin đặt hộ với tuỳ chọn 「アクションを実行する」. Chỉ có tác dụng khi selected_friend_type = friend (bỏ qua với guest). | false |

### [input] Object BookingFormAnswerInput (L736)
| L | Field | Type | Bắt buộc | Mô tả |
|---|---|---|---|---|
| L739 | form_id | integer | Bắt buộc | ID câu hỏi — forms[].id của endpoint detail tương ứng. ID không thuộc calendar / salon → 422. |
| L740 | answer | string \| array<string> | Bắt buộc | Câu trả lời. checkbox → mảng các lựa chọn; datetime → YYYY-MM-DD HH:mm; loại khác → string. |

### [output] Response (L754)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L757 | data.booking | LessonBooking | — | Booking vừa tạo — cùng cấu trúc với phần tử của GET /lesson-calendars/bookings. |

### [error] Lỗi riêng (L760)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L761 | 400 | invalid_request | calendar_id is required. | Thiếu calendar_id / reception_id / selected_friend_type | Thêm field |
| L762 | 404 | not_found | Lesson calendar not found: 999 | Calendar không tồn tại / đã xoá / thuộc bot khác | Làm mới qua /lesson-calendars |
| L763 | 404 | not_found | Reception not found: 9999 | Khung giờ không tồn tại, đã xoá hoặc thuộc calendar khác | Kiểm tra reception_id |
| L764 | 404 | not_found | Friend not found | lmessage_friend_id không tồn tại hoặc thuộc bot khác | Kiểm tra lại qua /friends |
| L765 | 422 | validation_error | selected_friend_type must be one of: friend, guest | Giá trị selected_friend_type không hợp lệ | Dùng friend hoặc guest |
| L766 | 422 | validation_error | lmessage_friend_id is required when selected_friend_type is friend. | friend nhưng thiếu lmessage_friend_id | Thêm lmessage_friend_id |
| L767 | 422 | validation_error | user_name is required when selected_friend_type is guest. | guest nhưng thiếu / rỗng user_name | Thêm user_name |
| L768 | 422 | validation_error | user_name must not be specified when selected_friend_type is friend. | Gửi kèm field của loại còn lại (user_name với friend, lmessage_friend_id với guest) | Bỏ field thừa |
| L769 | 422 | validation_error | form_answers[0].form_id 999 does not belong to this calendar. | Câu hỏi không thuộc calendar | Lấy ID từ /lesson-calendars/detail |
| L770 | 422 | validation_error | Required question is not answered: form_id 536 | Thiếu câu trả lời cho câu hỏi bắt buộc | Bổ sung form_answers |

## `GET /salons` — Lấy danh sách salon đặt lịch (L820)

### [input] Query parameter (L826)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L827 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L828 | limit | integer | Tuỳ chọn | Số salon/trang, 1–500. | 100 |
| L829 | calendar_manager_names | string, CSV | Tuỳ chọn | Tìm gần đúng (chứa chuỗi) theo calendar_manager_name, không phân biệt hoa/thường. Mỗi giá trị được trim; giá trị rỗng/trùng bị bỏ qua. Nhiều giá trị → OR. | Không lọc theo tên |

### [output] Response (L833)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L836 | data.salons[] | array<SalonSummary> | — | Salon của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L837 | data.not_found_calendar_manager_names | array<string> | — | Chỉ xuất hiện khi truyền calendar_manager_names và có giá trị không khớp salon nào. |
| L838 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L839 | pagination | Pagination | — | total_items = số salon sau khi lọc. |

### [field] Object SalonSummary (L842)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L845 | calendar_id | integer | — | Salon ID — dùng cho /salons/detail và /salons/bookings. |
| L846 | calendar_manager_name | string | Có | Tên quản lý nội bộ trên LME (エルメ上での管理名, tối đa 10 ký tự) — không hiển thị cho end user. |
| L847 | calendar_line_name | string | — | Tên hiển thị phía LINE (店舗名, tối đa 30 ký tự). |
| L848 | enable_use_calendar | boolean | — | true = salon đang bật. |
| L849 | use_course | boolean | — | true = bật chức năng chọn dịch vụ (course). |
| L850 | use_staff | boolean | — | true = bật chức năng chọn nhân viên (staff). |
| L851 | stats.course_count | integer | — | Số dịch vụ (chưa xoá, gồm cả dịch vụ đang ẩn). |
| L852 | stats.staff_count | integer | — | Số nhân viên đang hiển thị trên trang đặt lịch (= số phần tử staff[] của /salons/detail). |
| L853 | stats.total_bookings | integer | — | Số booking đang hiệu lực (chưa xoá) — status approved + admin_booked + request_cancel. Cùng định nghĩa với /lesson-calendars. |
| L854 | stats.total_cancels | integer | — | Số booking đã huỷ (chưa xoá) — status cancelled + admin_cancelled. |
| L855 | created_at | datetime | — | Ngày tạo salon. |

### [error] Lỗi riêng (L858)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L859 | 400 | invalid_request | Parameter 'page' has an invalid format (expected a numeric value). | page/limit không phải số nguyên | Truyền số nguyên |
| L860 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |

## `GET /salons/detail` — Lấy chi tiết cấu hình salon đặt lịch (L901)

### [input] Query parameter (L907)
| L | Parameter | Type | Bắt buộc | Mô tả |
|---|---|---|---|---|
| L908 | calendar_id | integer | Bắt buộc | Salon ID (từ /salons). Mỗi request lấy 1 salon. |

### [output] Response (L912)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L915 | data.salon.calendar_id | integer | — | Salon ID. |
| L916 | data.salon.calendar_manager_name | string | Có | Tên quản lý nội bộ trên LME (管理名). |
| L917 | data.salon.calendar_line_name | string | — | Tên hiển thị phía LINE (店舗名). |
| L918 | data.salon.enable_use_calendar | boolean | — | true = salon đang bật. |
| L919 | data.salon.use_course | boolean | — | true = bật chức năng chọn dịch vụ. |
| L920 | data.salon.use_staff | boolean | — | true = bật chức năng chọn nhân viên (cùng giá trị với /salons). |
| L921 | data.salon.setting_time_unit | integer | — | Đơn vị thời gian (phút) của slot đặt lịch (mặc định 30). |
| L922 | data.salon.description_top | string | Có | Mô tả hiển thị đầu màn hình đặt lịch. |
| L923 | data.salon.image_top | string | Có | URL ảnh đầu màn hình đặt lịch. |
| L924 | data.salon.menus[] | array<MenuGroup> | — | Nhóm dịch vụ. |
| L925 | data.salon.staff[] | array<Staff> | — | Nhân viên đang hiển thị trên trang đặt lịch. |
| L926 | data.salon.forms[] | array<BookingFormQuestion> | — | Câu hỏi form khi đặt lịch. |
| L927 | data.salon.booking_settings | BookingSettings | — | Cài đặt duyệt / huỷ + limit_per_customer + action / message theo sự kiện. |
| L928 | data.salon.time_free.before_minutes | integer | — | Buffer trước booking (phút). 0 = không có. |
| L929 | data.salon.time_free.after_minutes | integer | — | Buffer sau booking (phút). 0 = không có. |
| L930 | data.salon.seasonal[] | array<object> | — | Khoảng ngày áp dụng cài đặt theo mùa — mỗi phần tử {date_start, date_end} (YYYY-MM-DD). Mảng rỗng nếu không dùng. |
| L931 | data.salon.created_at | datetime | — | Ngày tạo. |
| L932 | data.salon.updated_at | datetime | — | Ngày cập nhật. |

### [field] Object MenuGroup (L936)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L939 | menu_name | string | Có | Tên nhóm dịch vụ. null với nhóm dịch vụ chưa phân nhóm. |
| L940 | menu_image | string | Có | URL ảnh nhóm dịch vụ. |
| L941 | courses[] | array<Course> | — | Dịch vụ trong nhóm (chưa xoá, gồm cả dịch vụ đang ẩn), sắp theo thứ tự trong nhóm. |

### [field] Object Staff (L945)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L948 | id | integer | — | Staff ID. |
| L949 | staff_name | string | — | Tên nhân viên. |
| L950 | staff_image | string | Có | URL ảnh nhân viên. |
| L951 | staff_description | string | Có | Mô tả nhân viên. |
| L952 | staff_bill | integer | — | Phụ thu chỉ định nhân viên (yên); 0 = không phụ thu. |
| L953 | is_all_course | boolean | — | true = phụ trách tất cả dịch vụ. |
| L954 | course_ids | string | Có | ID dịch vụ phụ trách, nối bằng dấu phẩy (ví dụ "349,538"). Khi is_all_course = true field này vẫn có thể có giá trị — dùng is_all_course để xác định phạm vi. |
| L955 | actions | ItemActions | Có | Action chạy khi khách chọn nhân viên này. |
| L956 | messages | ItemMessages | Có | Message gửi khi khách chọn nhân viên này. |

### [error] Lỗi riêng (L959)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L960 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền param | Thêm calendar_id |
| L961 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | Truyền chuỗi hoặc nhiều ID dạng CSV | Truyền 1 ID số |
| L962 | 404 | not_found | Salon not found: 999 | Salon không tồn tại, đã xoá hoặc thuộc bot khác | Làm mới danh sách qua /salons |

## `GET /salons/work-schedules` — Lấy lịch làm việc của nhân viên (L1092)

### [input] Query parameter (L1098)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L1099 | calendar_id | integer | Bắt buộc | Salon ID (từ /salons). | — |
| L1100 | from_date | date | Tuỳ chọn | Từ ngày (bao gồm), YYYY-MM-DD. | Hôm nay (giờ Nhật) |
| L1101 | to_date | date | Tuỳ chọn | Đến ngày (bao gồm). Phải ≥ from_date và cách from_date tối đa 31 ngày. | from_date + 30 ngày |
| L1102 | staff_id | integer | Tuỳ chọn | Chỉ lấy lịch của nhân viên này (staff[].id của /salons/detail). | Mọi nhân viên |

### [output] Response (L1106)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1109 | data.schedules[] | array<WorkSchedule> | — | Mỗi phần tử = 1 nhân viên × 1 ngày có giờ làm. Mảng rỗng khi không có. |

### [field] Object WorkSchedule (L1112)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1115 | date | date | — | Ngày, YYYY-MM-DD. |
| L1116 | staff_id | integer | — | Staff ID — dùng làm staff_id của POST /salons/create-bookings. |
| L1117 | staff_name | string | — | Tên nhân viên. Salon chỉ có 1 nhân viên → "運営者" (giống app). |
| L1118 | outside_season | boolean | — | true = ngày nằm ngoài khoảng cài đặt theo mùa (seasonal của /salons/detail) khi salon dùng chức năng này. |
| L1119 | times[] | array<object> | — | Các khoảng giờ làm trong ngày, mỗi phần tử {start_time, end_time} (HH:mm), sắp theo giờ bắt đầu. |

### [error] Lỗi riêng (L1129)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L1130 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền calendar_id | Thêm param |
| L1131 | 400 | invalid_request | Parameter 'staff_id' has an invalid format (expected a numeric value). | calendar_id/staff_id không phải số nguyên | Truyền số nguyên |
| L1132 | 404 | not_found | Salon not found: 999 | Salon không tồn tại / đã xoá / thuộc bot khác | Làm mới qua /salons |
| L1133 | 404 | not_found | Staff not found: 999 | Nhân viên không thuộc salon | Lấy ID từ /salons/detail |
| L1134 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L1135 | 422 | validation_error | Date range must not exceed 31 days | Khoảng ngày quá 31 ngày hoặc đảo ngược | Chia nhỏ khoảng ngày |

## `GET /salons/bookings` — Lấy lịch sử booking của salon (L1176)

### [input] Query parameter (L1182)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L1183 | calendar_id | integer | Bắt buộc | Salon ID (từ /salons). | — |
| L1184 | from_date | date | Tuỳ chọn | Lọc theo ngày đặt lịch (booking_date) từ ngày này (bao gồm), YYYY-MM-DD. | Không giới hạn đầu |
| L1185 | to_date | date | Tuỳ chọn | Lọc theo ngày đặt lịch đến ngày này (bao gồm), YYYY-MM-DD. Phải ≥ from_date. | Không giới hạn cuối |
| L1186 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L1187 | limit | integer | Tuỳ chọn | Số booking/trang, 1–500. | 100 |

### [output] Response (L1191)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1194 | data.bookings[] | array<SalonBooking> | — | Booking của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L1195 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L1196 | pagination | Pagination | — | total_items = số booking khớp điều kiện (mọi status). |

### [field] Object SalonBooking (L1199)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1202 | id | integer | — | Booking ID. |
| L1203 | course_id | integer | Có | ID dịch vụ. 0 hoặc null nếu không chỉ định dịch vụ. |
| L1204 | course_name | string | — | Tên hiện tại của dịch vụ. Không chỉ định dịch vụ → "指定なし". |
| L1205 | staff_id | integer | Có | ID nhân viên. 0 hoặc null nếu không chỉ định nhân viên. |
| L1206 | staff_name | string | — | Tên hiện tại của nhân viên. Không chỉ định nhân viên → "指定なし". |
| L1207 | booking_date | string | — | Ngày + giờ bắt đầu ~ kết thúc, YYYY-MM-DD HH:mm ~ HH:mm. |
| L1208 | lmessage_friend_id | integer | Có | Friend ID của LME. null nếu booking không gắn với friend. |
| L1209 | line_friend_id | string | Có | LINE user ID. null nếu booking không gắn với friend. |
| L1210 | user_name | string | Có | Có gắn friend → tên LINE hiện tại của friend; không gắn friend → tên nhập khi đặt lịch. |
| L1211 | status | string | — | Trạng thái booking — xem 6.1. |
| L1212 | payment_status | string | — | Trạng thái thanh toán — xem 6.2. |
| L1213 | payment_amount | integer | Có | Tổng tiền của booking (yên) = giá dịch vụ + phụ thu nhân viên (staff_bill). Có giá trị kể cả khi chưa thanh toán. null nếu không có dữ liệu. |
| L1214 | form_answers[] | array<BookingFormAnswer> | — | Câu trả lời form khi đặt lịch. Mảng rỗng nếu không có. |
| L1215 | created_at | datetime | — | Thời điểm tạo booking. |

### [error] Lỗi riêng (L1218)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L1219 | 400 | invalid_request | Missing required parameter 'calendar_id'. | Không truyền calendar_id | Thêm param |
| L1220 | 400 | invalid_request | Parameter 'calendar_id' has an invalid format (expected a numeric value). | calendar_id/page/limit không phải số nguyên | Truyền số nguyên |
| L1221 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |
| L1222 | 404 | not_found | Salon not found: 999 | Salon không tồn tại / đã xoá / thuộc bot khác | Làm mới danh sách qua /salons |
| L1223 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L1224 | 422 | validation_error | from_date must be <= to_date | Khoảng ngày đảo ngược | Đổi lại thứ tự |

## `POST /salons/create-bookings` — Tạo booking cho salon (L1283)

### [input] Request header (L1290)
| L | Header | Bắt buộc | Mô tả |
|---|---|---|---|
| L1291 | X-LME-API-KEY | Bắt buộc | Key scope full. |
| L1292 | Content-Type | Bắt buộc | application/json |
| L1293 | Idempotency-Key | Khuyến nghị | ≤ 100 ký tự (tài liệu gốc 2.9). |

### [input] Request body (L1296)
| L | Field | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L1297 | calendar_id | integer | Bắt buộc | Salon ID (từ /salons). | 400 |
| L1298 | booking_date | date | Bắt buộc | Ngày đặt lịch, YYYY-MM-DD, giờ Nhật. | 400 |
| L1299 | start_time | string | Bắt buộc | Giờ bắt đầu HH:mm. | 400 |
| L1300 | end_time | string | Bắt buộc | Giờ kết thúc HH:mm. end_time ≤ start_time → booking kết thúc vào ngày hôm sau (ví dụ 22:00 ~ 01:00). | 400 |
| L1301 | course_id | integer | Tuỳ chọn | Dịch vụ (menus[].courses[].id của /salons/detail). | Không chỉ định dịch vụ (course_name = "指定なし") |
| L1302 | staff_id | integer | Tuỳ chọn | Nhân viên (staff[].id của /salons/detail). Salon chỉ có 1 nhân viên → luôn gán nhân viên đó, bỏ qua giá trị gửi lên. | Không chỉ định nhân viên (staff_id = 0) |
| L1303 | selected_friend_type | string | Bắt buộc | friend → chỉ định friend bằng lmessage_friend_id; guest → khách không phải friend, nhập tên bằng user_name. Quy tắc giống POST /lesson-calendars/create-bookings (6.6). | 400 |
| L1304 | lmessage_friend_id | integer | Có điều kiện | Friend được đặt lịch. Bắt buộc khi selected_friend_type = friend; không gửi khi guest. | friend → 422 |
| L1305 | user_name | string | Có điều kiện | Tên khách. Bắt buộc khi selected_friend_type = guest; không gửi khi friend. | guest → 422 |
| L1306 | form_answers | array<BookingFormAnswerInput> | Tuỳ chọn | Câu trả lời cho forms[] của /salons/detail. Câu hỏi bắt buộc phải có câu trả lời. | Không lưu câu trả lời |
| L1307 | run_actions | boolean | Tuỳ chọn | true → chạy action và gửi message tự động như khi admin đặt hộ với 「アクションを実行する」. Chỉ có tác dụng khi selected_friend_type = friend (bỏ qua với guest). | false |

### [output] Response (L1320)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1323 | data.booking | SalonBooking | — | Booking vừa tạo — cùng cấu trúc với phần tử của GET /salons/bookings. |

### [error] Lỗi riêng (L1326)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L1327 | 400 | invalid_request | booking_date is required. | Thiếu calendar_id / booking_date / start_time / end_time / selected_friend_type | Thêm field |
| L1328 | 404 | not_found | Salon not found: 999 | Salon không tồn tại / đã xoá / thuộc bot khác | Làm mới qua /salons |
| L1329 | 404 | not_found | Course not found: 999 | Dịch vụ không thuộc salon hoặc đã xoá | Lấy ID từ /salons/detail |
| L1330 | 404 | not_found | Staff not found: 999 | Nhân viên không thuộc salon hoặc đã xoá | Lấy ID từ /salons/detail |
| L1331 | 404 | not_found | Friend not found | lmessage_friend_id không tồn tại hoặc thuộc bot khác | Kiểm tra lại qua /friends |
| L1332 | 422 | validation_error | booking_date must be in format YYYY-MM-DD | Sai định dạng ngày; start_time/end_time không phải HH:mm | Sửa định dạng |
| L1333 | 422 | validation_error | lmessage_friend_id is required when selected_friend_type is friend. | selected_friend_type sai giá trị, thiếu field tương ứng hoặc gửi kèm field của loại còn lại — cùng các lỗi của POST /lesson-calendars/create-bookings | Xem 6.6 |
| L1334 | 422 | validation_error | 指定された日時には休業日が設定されています。 | Nhân viên nghỉ vào ngày đặt | Đổi ngày / nhân viên |
| L1335 | 422 | validation_error | 指定の時間帯はブロックされています。予約時間を変更してください。 | Trùng thời gian bị chặn từ Google カレンダー (tính cả buffer time) | Đổi giờ |
| L1336 | 422 | validation_error | Required question is not answered: form_id 483 | Thiếu câu trả lời câu hỏi bắt buộc; hoặc form_id không thuộc salon | Bổ sung / sửa form_answers |

## `GET /forms/responses` — Lấy danh sách câu trả lời form (L1382)

### [input] Query parameter (L1388)
| L | Parameter | Type | Bắt buộc | Mô tả | Khi bỏ trống |
|---|---|---|---|---|---|
| L1389 | form_id | integer | Bắt buộc | ID form (回答フォーム). Mỗi request lấy câu trả lời của 1 form. | — |
| L1390 | lmessage_friend_id | integer | Tuỳ chọn | Chỉ lấy câu trả lời của friend này. Friend không tồn tại / thuộc bot khác → 404. | Mọi friend |
| L1391 | from_date | date | Tuỳ chọn | Lọc theo ngày trả lời (answered_at) từ ngày này (bao gồm), YYYY-MM-DD, giờ Nhật. | Không giới hạn đầu |
| L1392 | to_date | date | Tuỳ chọn | Lọc theo ngày trả lời đến ngày này (bao gồm). Phải ≥ from_date. | Không giới hạn cuối |
| L1393 | page | integer | Tuỳ chọn | Trang cần lấy, từ 1. | 1 |
| L1394 | limit | integer | Tuỳ chọn | Số câu trả lời/trang, 1–500. | 100 |

### [output] Response (L1399)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1402 | data.form_id | integer | — | ID form. |
| L1403 | data.form_name | string | — | Tên quản lý của form trên LME (フォーム名). |
| L1404 | data.responses[] | array<FormResponse> | — | Câu trả lời của trang hiện tại. Mảng rỗng khi không có kết quả. |
| L1405 | data.warnings | array<string> | — | Chỉ xuất hiện khi có cảnh báo (limit_clamped). |
| L1406 | pagination | Pagination | — | total_items = tổng số câu trả lời khớp điều kiện (không phải số phần tử của trang hiện tại). |

### [output] Object FormResponse (L1409)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1412 | id | integer | — | ID câu trả lời (回答ID). |
| L1413 | lmessage_friend_id | integer | — | Friend ID của LME của người trả lời. |
| L1414 | line_friend_id | string | Có | LINE user ID. null nếu không còn dữ liệu friend. |
| L1415 | line_name | string | — | Tên LINE hiện tại của friend. Chuỗi rỗng "" nếu không lấy được. |
| L1416 | answers[] | array<FormAnswerItem> | — | Câu trả lời từng câu hỏi, theo thứ tự lưu tại thời điểm trả lời (snapshot). Mảng rỗng nếu không có dữ liệu. |
| L1417 | duration_seconds | integer | Có | Thời gian friend dùng để trả lời (giây), tính từ lúc mở form đến lúc gửi. null nếu không ghi nhận được. |
| L1418 | answered_at | datetime | — | Thời điểm gửi câu trả lời. |

### [field] Object FormAnswerItem (L1421)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1424 | question | string | — | Tiêu đề câu hỏi tại thời điểm trả lời — trùng với tên cột khi tải CSV câu trả lời trên LME. Không đổi khi câu hỏi được sửa sau đó. |
| L1425 | field_name | string | — | Tên hệ thống của câu hỏi trong form (ví dụ text_1, select_3, date_time). Dùng để phân biệt 2 câu hỏi trùng tiêu đề; không phải giá trị hiển thị. |
| L1426 | value | string \| array<string> \| object | Có | Giá trị trả lời, nguyên trạng như LME lưu: câu hỏi nhập chữ → string; chọn nhiều → array<string>; ngày giờ → object. null hoặc "" nếu bỏ trống câu không bắt buộc. |

### [error] Lỗi riêng (L1431)
| L | HTTP | code | message (ví dụ) | Nguyên nhân | Cách xử lý |
|---|---|---|---|---|---|
| L1432 | 400 | invalid_request | Missing required parameter 'form_id'. | Không truyền form_id | Thêm param |
| L1433 | 400 | invalid_request | Parameter 'form_id' has an invalid format (expected a numeric value). | form_id/lmessage_friend_id/page/limit không phải số nguyên | Truyền số nguyên |
| L1434 | 400 | invalid_request | limit must be a positive integer (1..500), got: 0 | limit ≤ 0 | Dùng 1–500 |
| L1435 | 404 | not_found | Form not found: 999 | Form không tồn tại, đã xoá hoặc thuộc bot khác | Kiểm tra lại form_id |
| L1436 | 404 | not_found | Friend not found | lmessage_friend_id không tồn tại hoặc thuộc bot khác | Kiểm tra lại ID qua /friends |
| L1437 | 422 | validation_error | from_date must be in format YYYY-MM-DD | Sai định dạng ngày (cả to_date) | Dùng YYYY-MM-DD |
| L1438 | 422 | validation_error | from_date must be <= to_date | Khoảng ngày đảo ngược | Đổi lại thứ tự |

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
| L230 | Idempotency | Áp dụng thêm cho POST /lesson-calendars/create-bookings và POST /salons/create-bookings: gửi header Idempotency-Key để retry không tạo trùng booking. | 2.9 |
| L231 | Phân trang | page mặc định 1 (bỏ trống, 0, âm → 1). limit mặc định 100, 1–500; > 500 kẹp về 500 + data.warnings: ["limit_clamped"]; ≤ 0 → 400. Endpoint danh sách trong tài liệu này đều trả khối pagination ở cấp gốc (object Pagination: page, limit, total_items, total_pages, has_next). | 2.8 |

#### › 2. Quy ước chung › 2.2 Ngày giờ, URL ảnh, enum
### [other] 2.2 Ngày giờ, URL ảnh, enum (L235)
| L | Hạng mục | Quy ước |
|---|---|---|
| L238 | Ngày (query) | YYYY-MM-DD, theo giờ Nhật. Sai định dạng hoặc ngày không tồn tại → 422 validation_error; from_date > to_date → 422. |
| L239 | Ngày giờ (response) | created_at, updated_at, answered_at: YYYY-MM-DDTHH:mm:ss+09:00. |
| L240 | Khung giờ booking | booking_date: chuỗi YYYY-MM-DD HH:mm ~ HH:mm (ngày + giờ bắt đầu ~ giờ kết thúc, giờ Nhật). |
| L241 | URL ảnh | image_top, course_image, menu_image, staff_image: URL đầy đủ; null nếu chưa cài. |
| L242 | Enum | status, payment_status, form_type, approve_type, cancel_type trả unknown nếu dữ liệu LME có giá trị ngoài danh sách ở mục 6. Client nên xử lý được giá trị mới. |
| L243 | Placeholder | Nội dung message (messages.*) trả nguyên trạng như cài trên LME, gồm cả placeholder chưa thay ({name}, [LESSON_CALENDAR_date_time], [SALON_CALENDAR_course]…). |

#### › 3. Danh sách API
### [other] 3. Danh sách API (L251)
| L | Method | Path | Mục đích | Scope | Rate limit | Phân trang |
|---|---|---|---|---|---|---|
| L254 | GET | /v1/lesson-calendars | Danh sách calendar đặt lịch (Lesson) kèm thống kê | read / full | Đọc | Có |
| L255 | GET | /v1/lesson-calendars/detail | Cấu hình chi tiết 1 calendar | read / full | Đọc | Không |
| L256 | GET | /v1/lesson-calendars/receptions | Khung giờ tiếp nhận + số chỗ còn trống | read / full | Đọc | Có |
| L257 | GET | /v1/lesson-calendars/bookings | Lịch sử booking của 1 calendar | read / full | Đọc | Có |
| L258 | POST | /v1/lesson-calendars/create-bookings | Tạo booking vào 1 khung giờ (admin đặt hộ) | full | Ghi | — |
| L259 | GET | /v1/salons | Danh sách salon đặt lịch kèm thống kê | read / full | Đọc | Có |
| L260 | GET | /v1/salons/detail | Cấu hình chi tiết 1 salon | read / full | Đọc | Không |
| L261 | GET | /v1/salons/work-schedules | Giờ làm việc theo ngày của nhân viên | read / full | Đọc | Không (≤ 31 ngày) |
| L262 | GET | /v1/salons/bookings | Lịch sử booking của 1 salon | read / full | Đọc | Có |
| L263 | POST | /v1/salons/create-bookings | Tạo booking theo ngày giờ (admin đặt hộ) | full | Ghi | — |
| L264 | GET | /v1/forms/responses | Danh sách câu trả lời của 1 form (回答フォーム) | read / full | Đọc | Có |

#### › 5. Object dùng chung › 5.1 Action — action tự động
### [field] 5.1 Action — action tự động (L1505)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1508 | type | string | — | Loại action — xem bảng giá trị bên dưới. |
| L1509 | action | string | Có | Thao tác — giá trị theo từng type. |
| L1510 | tag_ids | array<integer> | — | tag: ID các tag được gắn / gỡ. |
| L1511 | scenario_id | integer | — | scenario (start / resume): ID scenario. |
| L1512 | start_from | integer | — | scenario (resume): chạy lại từ ngày thứ N. |
| L1513 | handling_status_id | integer | — | handling_status (attach): ID trạng thái xử lý. |
| L1514 | field_id | integer | — | friend_info: ID friend info field (số âm = field built-in). |
| L1515 | value | string | — | friend_info (set / point_replace / point_plus / point_minus): giá trị ghi vào — field SELECT là nhãn lựa chọn, field POINT là số điểm. Không có khi cài điểm ngẫu nhiên (khoảng điểm xem ở content). |
| L1516 | template_id | integer | — | template: ID template được gửi. |
| L1517 | richmenu_id | integer | — | richmenu (show): ID rich menu được hiển thị. |
| L1518 | content | string | — | Mô tả nội dung action (tên tag / template / scenario… đã được resolve). |

### [other] 5.1 Action — action tự động (L1521)
| L | type | action | Field kèm theo | Mẫu content |
|---|---|---|---|---|
| L1522 | tag | add / remove | tag_ids | タグ「予約確定」をつける / タグ「予約確定」をはずす (nhiều tag nối bằng , ) |
| L1523 | scenario | start / stop / resume | scenario_id (start, resume); start_from (resume) | ステップ「新規登録フォロー」を開始 / ステップ停止 / ステップ「新規登録フォロー」を3日目から再開 |
| L1524 | friend_info | set / clear / today / point_replace / point_plus / point_minus / point_clear | field_id; value (set, point_replace/plus/minus) | 友だち情報「来店回数」に「1」を登録 / 友だち情報「来店回数」に1をプラス / 友だち情報「来店回数」の登録情報を削除 |
| L1525 | handling_status | attach / detach | handling_status_id (attach) | 対応ステータス「対応中」をつける / 対応ステータス外す |
| L1526 | block | block / unblock / hide / show | — | ブロックする / ブロック解除 / 非表示にする / 再表示する |
| L1527 | favorite | add / remove | — | ブックマークつける / ブックマーク外す |
| L1528 | template | send | template_id | テンプレート「予約確定のご案内」を送信 |
| L1529 | text | send | — | テキスト「ご予約ありがとうございます」を送信 (cắt 50 ký tự + ...) |
| L1530 | richmenu | show / hide | richmenu_id (show) | リッチメニュー「会員メニュー」を表示 / リッチメニュー表示を停止 |
| L1531 | remind | start / stop | — | リマインド「前日通知」を開始 / リマインド「前日通知」を停止 |

#### › 5. Object dùng chung › 5.2 ItemActions / ItemMessages — action và message theo khoá học / nhân viên
### [field] 5.2 ItemActions / ItemMessages — action và message theo khoá học / nhân viên (L1544)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1547 | actions.after_booking | array<Action> | — | Chạy sau khi khách đặt lịch xong. Vắng nếu chưa cài. |
| L1548 | actions.on_approve | array<Action> | — | Chạy khi booking được duyệt. Vắng nếu chưa cài. |
| L1549 | messages.after_booking | string | — | Message gửi sau khi khách đặt lịch xong. Vắng nếu chưa cài. |
| L1550 | messages.on_approve | string | — | Message gửi khi booking được duyệt. Vắng nếu chưa cài. |

#### › 5. Object dùng chung › 5.3 Course — khoá học (Lesson) / dịch vụ (Salon)
### [field] 5.3 Course — khoá học (Lesson) / dịch vụ (Salon) (L1561)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1564 | id | integer | — | Course ID. |
| L1565 | course_name | string | — | Tên hiển thị cho end user. |
| L1566 | system_name | string | Có | Tên quản lý nội bộ. |
| L1567 | duration_minutes | integer | — | Thời lượng (phút). |
| L1568 | amount | integer | Có | Giá (yên). 0 = miễn phí; null = chưa cài giá. |
| L1569 | course_image | string | Có | URL ảnh. |
| L1570 | course_description | string | Có | Mô tả. |
| L1571 | visible | boolean | — | true = hiển thị trên trang đặt lịch. |
| L1572 | actions | ItemActions | Có | Action chạy khi khách chọn khoá học / dịch vụ này. |
| L1573 | messages | ItemMessages | Có | Message gửi khi khách chọn khoá học / dịch vụ này. |

#### › 5. Object dùng chung › 5.4 BookingFormQuestion — câu hỏi form khi đặt lịch
### [field] 5.4 BookingFormQuestion — câu hỏi form khi đặt lịch (L1578)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1581 | id | integer | — | ID câu hỏi. |
| L1582 | form_type | string | — | Loại câu hỏi — xem 6.3. |
| L1583 | question | string | — | Nội dung câu hỏi. |
| L1584 | sub_question | string | Có | Câu hỏi phụ / ghi chú. |
| L1585 | required | boolean | — | true = bắt buộc trả lời. |
| L1586 | options | string | Có | Lựa chọn của radio / checkbox, trả nguyên trạng chuỗi lưu trong LME. null với text / textarea / datetime. |

#### › 5. Object dùng chung › 5.5 BookingSettings — cài đặt duyệt / huỷ và action / message theo sự kiện
### [field] 5.5 BookingSettings — cài đặt duyệt / huỷ và action / message theo sự kiện (L1591)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1594 | approve_type | string | Có | Cách xác nhận booking — xem 6.4. null nếu chưa có cài đặt. |
| L1595 | cancel_type | string | Có | Cách xử lý huỷ — xem 6.4. null nếu chưa có cài đặt. |
| L1596 | limit_per_customer | integer | — | Chỉ Salon. Số booking tối đa mỗi khách; 0 = không giới hạn. |
| L1597 | actions | object | — | Luôn đủ 8 key sự kiện (6.5). Mỗi value là array<Action>, hoặc null nếu chưa cài. |
| L1598 | messages | object | — | Cùng 8 key với actions. Mỗi value là message text (nguyên trạng, gồm placeholder), hoặc null nếu chưa cài. |

#### › 5. Object dùng chung › 5.6 BookingFormAnswer — câu trả lời form khi đặt lịch
### [field] 5.6 BookingFormAnswer — câu trả lời form khi đặt lịch (L1603)
| L | Field | Type | Có thể null | Mô tả |
|---|---|---|---|---|
| L1606 | question | string | — | Nội dung câu hỏi tại thời điểm đặt lịch. |
| L1607 | answer | string | — | Câu trả lời. Chuỗi rỗng "" nếu khách bỏ trống câu không bắt buộc. |

#### › 6. Bảng giá trị › 6.1 status của booking
### [other] 6.1 status của booking (L1617)
| L | Giá trị | Ý nghĩa | Tính vào stats |
|---|---|---|---|
| L1618 | request | Đang chờ admin duyệt. | — |
| L1619 | approved | Đã xác nhận (gồm cả booking được xác nhận tự động). | total_bookings |
| L1620 | admin_booked | Admin đặt hộ từ màn hình quản lý. | total_bookings |
| L1621 | request_cancel | Khách đang yêu cầu huỷ. | total_bookings |
| L1622 | full_slot | Khung giờ đã đầy — khách đăng ký nhận thông báo khi có chỗ trống (通知受取希望). Không phải booking đã xác nhận. | — |
| L1623 | cancelled | Khách đã huỷ. | total_cancels |
| L1624 | admin_cancelled | Admin huỷ. | total_cancels |
| L1625 | denied | Admin từ chối. | — |
| L1626 | unknown | Giá trị LME ngoài danh sách trên. | — |

#### › 6. Bảng giá trị › 6.2 payment_status
### [other] 6.2 payment_status (L1630)
| L | Giá trị | Ý nghĩa |
|---|---|---|
| L1631 | unpaid | Chưa thanh toán. |
| L1632 | paid | Đã thanh toán. |
| L1633 | no_bill | Không tính tiền. |
| L1634 | refunded | Đã hoàn tiền. |
| L1635 | unknown | Giá trị LME ngoài danh sách trên. |

#### › 6. Bảng giá trị › 6.3 form_type (BookingFormQuestion)
### [other] 6.3 form_type (BookingFormQuestion) (L1639)
| L | Giá trị | Ý nghĩa | options |
|---|---|---|---|
| L1640 | text | Nhập 1 dòng | null |
| L1641 | textarea | Nhập nhiều dòng | null |
| L1642 | radio | Chọn 1 | chuỗi lựa chọn |
| L1643 | checkbox | Chọn nhiều | chuỗi lựa chọn |
| L1644 | datetime | Ngày giờ | null |
| L1645 | unknown | Giá trị LME ngoài danh sách trên | nguyên trạng |

#### › 6. Bảng giá trị › 6.4 approve_type / cancel_type
### [field] 6.4 approve_type / cancel_type (L1649)
| L | Field | Giá trị | Ý nghĩa |
|---|---|---|---|
| L1650 | approve_type | auto | Tự động xác nhận. |
| L1651 | admin | Cần admin duyệt. |  |
| L1652 | cancel_type | auto | Huỷ ngay khi khách yêu cầu. |
| L1653 | admin | Cần admin duyệt huỷ. |  |
| L1654 | no_cancel | Khách không tự huỷ được. |  |

#### › 6. Bảng giá trị › 6.5 Key sự kiện của BookingSettings
### [other] 6.5 Key sự kiện của BookingSettings (L1658)
| L | Key | Thời điểm |
|---|---|---|
| L1659 | on_auto_approve | Booking được xác nhận tự động (approve_type = auto). |
| L1660 | on_request | Khách gửi yêu cầu đặt lịch (approve_type = admin). |
| L1661 | on_approve | Admin duyệt yêu cầu đặt lịch. |
| L1662 | on_reject | Admin từ chối yêu cầu đặt lịch. |
| L1663 | on_auto_cancel | Booking bị huỷ ngay (cancel_type = auto). |
| L1664 | on_request_cancel | Khách gửi yêu cầu huỷ (cancel_type = admin). |
| L1665 | on_approve_cancel | Admin duyệt yêu cầu huỷ. |
| L1666 | on_reject_cancel | Admin từ chối yêu cầu huỷ. |

#### › 6. Bảng giá trị › 6.6 selected_friend_type (POST tạo booking)
### [other] 6.6 selected_friend_type (POST tạo booking) (L1671)
| L | Giá trị | Ý nghĩa | lmessage_friend_id | user_name | run_actions |
|---|---|---|---|---|---|
| L1672 | friend | Khách là friend của bot (LME 「友だちから選択」). Booking gắn với friend; user_name của response = tên LINE của friend. | Bắt buộc | Không gửi (→ 422) | Có tác dụng |
| L1673 | guest | Khách không phải friend (LME 「名前を入力」). Booking không gắn friend — lmessage_friend_id / line_friend_id của response là null. | Không gửi (→ 422) | Bắt buộc | Bỏ qua |

#### › 7. Khác với MCP & điểm cần xác nhận
### [other] 7. Khác với MCP & điểm cần xác nhận (L1681)
| L | Endpoint | MCP tool tương ứng |
|---|---|---|
| L1682 | /lesson-calendars / /lesson-calendars/detail / /lesson-calendars/bookings | list_lesson_calendars / get_lesson_calendar_detail / get_lesson_calendar_bookings |
| L1683 | /salons / /salons/detail / /salons/bookings | list_salons / get_salon_detail / get_salon_bookings |
| L1684 | /forms/responses | get_form_responses |

#### › 7. Khác với MCP & điểm cần xác nhận › 7.3 Khung giờ / lịch làm / POST tạo booking — so với API app quản lý LME
### [other] 7.3 Khung giờ / lịch làm / POST tạo booking — so với API app quản lý LME (L1716)
| L | Endpoint | API app quản lý (PHP routes/api.php) |
|---|---|---|
| L1717 | POST /lesson-calendars/create-bookings | calendar-lesson/add-booking → CalendarLessonController@addNewBooking |
| L1718 | POST /salons/create-bookings | calendar-salon/create-booking → CalendarSalonController@createBooking |
| L1719 | GET /lesson-calendars/receptions | calendar-lesson/get-detail-list-calendar-month-day (displayMode=day) → CalendarLessonController@getDetailListCalendarMonthOrDay |
| L1720 | GET /salons/work-schedules | calendar-salon/get-staff-working → CalendarSalonController@getWorkingStaffDataCustom |

#### › 8. Lịch sử cập nhật
### [other] 8. Lịch sử cập nhật (L1754)
| L | Bản | Ngày | Nội dung thay đổi |
|---|---|---|---|
| L1757 | 1.4.0 (nháp) | 04/12/2026 | ① Chuyển bản bổ sung Lesson / Salon booking (06/10/2026) sang bố cục của tài liệu gốc 1.3.0: request header, cột "Khi bỏ trống" / "Có thể null", bảng lỗi riêng, ví dụ curl / Python / Node.js / Ruby; ví dụ dùng chung bộ dữ liệu mẫu với tài liệu gốc. ② Thêm GET /v1/forms/responses — danh sách câu trả lời form (回答フォーム). ③ Sai định dạng from_date / to_date của /lesson-calendars/bookings, /salons/booki… |
| L1766 | bổ sung | 06/10/2026 | Bản bổ sung đầu tiên: 6 API GET nhóm Lesson booking & Salon booking. |

## Tổng hợp

- 11 endpoint · 66 bảng · 187 dòng param/field (input + object) · 62 dòng lỗi

### Param kiểu ID theo endpoint (nguyên liệu ma trận bot A ↔ B — DOC-SEC)

| Endpoint | Param ID (L) |
|---|---|
| `GET /lesson-calendars` | `calendar_id` (L303) |
| `GET /lesson-calendars/detail` | `calendar_id` (L367) |
| `GET /lesson-calendars/receptions` | `calendar_id` (L492), `course_ids` (L495), `reception_id` (L512), `course_id` (L513) |
| `GET /lesson-calendars/bookings` | `calendar_id` (L596), `id` (L616), `reception_id` (L617), `course_id` (L618), `lmessage_friend_id` (L621), `line_friend_id` (L622) |
| `POST /lesson-calendars/create-bookings` | `calendar_id` (L725), `reception_id` (L726), `lmessage_friend_id` (L728), `form_id` (L739) |
| `GET /salons` | `calendar_id` (L845) |
| `GET /salons/detail` | `calendar_id` (L908), `id` (L948), `course_ids` (L954) |
| `GET /salons/work-schedules` | `calendar_id` (L1099), `staff_id` (L1102), `staff_id` (L1116) |
| `GET /salons/bookings` | `calendar_id` (L1183), `id` (L1202), `course_id` (L1203), `staff_id` (L1205), `lmessage_friend_id` (L1208), `line_friend_id` (L1209) |
| `POST /salons/create-bookings` | `calendar_id` (L1297), `course_id` (L1301), `staff_id` (L1302), `lmessage_friend_id` (L1304) |
| `GET /forms/responses` | `form_id` (L1389), `lmessage_friend_id` (L1390) |

Param ID trong object (message / action):

- `tag_ids` (L1510, 5. Object dùng chung › 5.1 Action — action tự động)
- `scenario_id` (L1511, 5. Object dùng chung › 5.1 Action — action tự động)
- `handling_status_id` (L1513, 5. Object dùng chung › 5.1 Action — action tự động)
- `field_id` (L1514, 5. Object dùng chung › 5.1 Action — action tự động)
- `template_id` (L1516, 5. Object dùng chung › 5.1 Action — action tự động)
- `richmenu_id` (L1517, 5. Object dùng chung › 5.1 Action — action tự động)
- `id` (L1564, 5. Object dùng chung › 5.3 Course — khoá học (Lesson) / dịch vụ (Salon))
- `id` (L1581, 5. Object dùng chung › 5.4 BookingFormQuestion — câu hỏi form khi đặt lịch)
