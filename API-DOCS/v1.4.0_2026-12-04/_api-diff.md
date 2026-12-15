# Diff cấu trúc docs Public API — bản ? → 1.4.0

> Cũ: `spec-features/api-public/docs/api_v2_booking_v1.html` · Mới: `spec-features/api-public/docs/api_v2_booking_v2_v1.4.0.html` · L cũ / L mới = số dòng trong từng file HTML.
> **Heuristic** — khớp theo tên param/field và message lỗi. Mỗi dòng là ỨNG VIÊN: mở L hai bên để xác nhận trước khi ghi `DOC-VER`. Đổi câu chữ message lỗi sẽ hiện thành 1 dòng bớt + 1 dòng thêm.

## 1. Endpoint

| Trạng thái | Endpoint | L cũ | L mới |
|---|---|---|---|
| giữ | `GET /lesson-calendars` | L169 | L275 |
| giữ | `GET /lesson-calendars/detail` | L239 | L360 |
| giữ | `GET /lesson-calendars/bookings` | L366 | L589 |
| giữ | `GET /salons` | L456 | L820 |
| giữ | `GET /salons/detail` | L535 | L901 |
| giữ | `GET /salons/bookings` | L730 | L1176 |
| **bỏ** | `OBJECT Action` | L825 | — |
| **bỏ** | `OBJECT ItemActions / ItemMessages` | L866 | — |
| **bỏ** | `OBJECT Course` | L887 | — |
| **bỏ** | `OBJECT Form` | L905 | — |
| **bỏ** | `OBJECT BookingSettings` | L919 | — |
| **bỏ** | `OBJECT Booking status / FormAnswer` | L942 | — |
| **thêm** | `GET /lesson-calendars/receptions` | — | L485 |
| **thêm** | `POST /lesson-calendars/create-bookings` | — | L711 |
| **thêm** | `GET /salons/work-schedules` | — | L1092 |
| **thêm** | `POST /salons/create-bookings` | — | L1283 |
| **thêm** | `GET /forms/responses` | — | L1382 |

## 2. Thay đổi theo endpoint

| Endpoint | Loại | Thay đổi | Key | Cũ | Mới |
|---|---|---|---|---|---|
| `GET /lesson-calendars` | input | thêm | `X-LME-API-KEY` | — | L282 |
| `GET /lesson-calendars` | input | đổi kiểu | `calendar_manager_names` | string (CSV) (L175) | string, CSV (L287) |
| `GET /lesson-calendars` | output | đổi kiểu | `data.calendars[]` | array<object> (L179) | array<LessonCalendarSummary> (L294) |
| `GET /lesson-calendars` | output | bớt | `data.calendars[].calendar_id` | L180 | — |
| `GET /lesson-calendars` | output | bớt | `data.calendars[].calendar_line_name` | L182 | — |
| `GET /lesson-calendars` | output | bớt | `data.calendars[].calendar_manager_name` | L181 | — |
| `GET /lesson-calendars` | output | bớt | `data.calendars[].created_at` | L187 | — |
| `GET /lesson-calendars` | output | bớt | `data.calendars[].enable_use_calendar` | L183 | — |
| `GET /lesson-calendars` | output | bớt | `data.calendars[].stats.course_count` | L184 | — |
| `GET /lesson-calendars` | output | bớt | `data.calendars[].stats.total_bookings` | L185 | — |
| `GET /lesson-calendars` | output | bớt | `data.calendars[].stats.total_cancels` | L186 | — |
| `GET /lesson-calendars` | output | đổi kiểu | `pagination` | object (L190) | Pagination (L297) |
| `GET /lesson-calendars` | error | thêm | `limit must be a positive integer (1..500), got: 0` | — | L316 |
| `GET /lesson-calendars` | error | thêm | `parameter 'page' has an invalid format (expected a numeric value).` | — | L315 |
| `GET /lesson-calendars/detail` | output | bớt | `data.calendar` | L247 | — |
| `GET /lesson-calendars/detail` | output | đổi kiểu | `data.calendar.description_top` | string\|null (L251) | string (L377) |
| `GET /lesson-calendars/detail` | output | đổi kiểu | `data.calendar.forms[]` | array<Form> (L255) | array<BookingFormQuestion> (L381) |
| `GET /lesson-calendars/detail` | output | đổi kiểu | `data.calendar.image_top` | string\|null (L252) | string (L378) |
| `GET /lesson-calendars/detail` | error | thêm | `lesson calendar not found: 999` | — | L390 |
| `GET /lesson-calendars/detail` | error | thêm | `missing required parameter 'calendar_id'.` | — | L388 |
| `GET /lesson-calendars/detail` | error | thêm | `parameter 'calendar_id' has an invalid format (expected a numeric value).` | — | L389 |
| `GET /lesson-calendars/bookings` | output | đổi kiểu | `data.bookings[]` | array<object> (L378) | array<LessonBooking> (L608) |
| `GET /lesson-calendars/bookings` | output | đổi kiểu | `pagination` | object (L380) | Pagination (L610) |
| `GET /lesson-calendars/bookings` | error | thêm | `from_date must be <= to_date` | — | L637 |
| `GET /lesson-calendars/bookings` | error | thêm | `from_date must be in format yyyy-mm-dd` | — | L636 |
| `GET /lesson-calendars/bookings` | error | thêm | `lesson calendar not found: 999` | — | L635 |
| `GET /lesson-calendars/bookings` | error | thêm | `limit must be a positive integer (1..500), got: 0` | — | L634 |
| `GET /lesson-calendars/bookings` | error | thêm | `missing required parameter 'calendar_id'.` | — | L632 |
| `GET /lesson-calendars/bookings` | error | thêm | `parameter 'calendar_id' has an invalid format (expected a numeric value).` | — | L633 |
| `GET /salons` | input | đổi kiểu | `calendar_manager_names` | string (CSV) (L462) | string, CSV (L829) |
| `GET /salons` | output | đổi kiểu | `data.salons[]` | array<object> (L466) | array<SalonSummary> (L836) |
| `GET /salons` | output | bớt | `data.salons[].calendar_id` | L467 | — |
| `GET /salons` | output | bớt | `data.salons[].calendar_line_name` | L469 | — |
| `GET /salons` | output | bớt | `data.salons[].calendar_manager_name` | L468 | — |
| `GET /salons` | output | bớt | `data.salons[].created_at` | L477 | — |
| `GET /salons` | output | bớt | `data.salons[].enable_use_calendar` | L470 | — |
| `GET /salons` | output | bớt | `data.salons[].stats.course_count` | L473 | — |
| `GET /salons` | output | bớt | `data.salons[].stats.staff_count` | L474 | — |
| `GET /salons` | output | bớt | `data.salons[].stats.total_bookings` | L475 | — |
| `GET /salons` | output | bớt | `data.salons[].stats.total_cancels` | L476 | — |
| `GET /salons` | output | bớt | `data.salons[].use_course` | L471 | — |
| `GET /salons` | output | bớt | `data.salons[].use_staff` | L472 | — |
| `GET /salons` | output | đổi kiểu | `pagination` | object (L480) | Pagination (L839) |
| `GET /salons` | error | thêm | `limit must be a positive integer (1..500), got: 0` | — | L860 |
| `GET /salons` | error | thêm | `parameter 'page' has an invalid format (expected a numeric value).` | — | L859 |
| `GET /salons/detail` | output | bớt | `data.salon` | L543 | — |
| `GET /salons/detail` | output | đổi kiểu | `data.salon.calendar_manager_name` | string\|null (L545) | string (L916) |
| `GET /salons/detail` | output | đổi kiểu | `data.salon.description_top` | string\|null (L551) | string (L922) |
| `GET /salons/detail` | output | đổi kiểu | `data.salon.forms[]` | array<Form> (L555) | array<BookingFormQuestion> (L926) |
| `GET /salons/detail` | output | đổi kiểu | `data.salon.image_top` | string\|null (L552) | string (L923) |
| `GET /salons/detail` | output | đổi kiểu | `data.salon.menus[]` | array<object> (L553) | array<MenuGroup> (L924) |
| `GET /salons/detail` | output | đổi kiểu | `data.salon.staff[]` | array<object> (L554) | array<Staff> (L925) |
| `GET /salons/detail` | output | bớt | `data.salon.time_free` | L557 | — |
| `GET /salons/detail` | output | thêm | `data.salon.time_free.after_minutes` | — | L929 |
| `GET /salons/detail` | output | thêm | `data.salon.time_free.before_minutes` | — | L928 |
| `GET /salons/detail` | error | thêm | `missing required parameter 'calendar_id'.` | — | L960 |
| `GET /salons/detail` | error | thêm | `parameter 'calendar_id' has an invalid format (expected a numeric value).` | — | L961 |
| `GET /salons/detail` | error | thêm | `salon not found: 999` | — | L962 |
| `GET /salons/bookings` | output | đổi kiểu | `data.bookings[]` | array<object> (L742) | array<SalonBooking> (L1194) |
| `GET /salons/bookings` | output | đổi kiểu | `pagination` | object (L744) | Pagination (L1196) |
| `GET /salons/bookings` | error | thêm | `from_date must be <= to_date` | — | L1224 |
| `GET /salons/bookings` | error | thêm | `from_date must be in format yyyy-mm-dd` | — | L1223 |
| `GET /salons/bookings` | error | thêm | `limit must be a positive integer (1..500), got: 0` | — | L1221 |
| `GET /salons/bookings` | error | thêm | `missing required parameter 'calendar_id'.` | — | L1219 |
| `GET /salons/bookings` | error | thêm | `parameter 'calendar_id' has an invalid format (expected a numeric value).` | — | L1220 |
| `GET /salons/bookings` | error | thêm | `salon not found: 999` | — | L1222 |

## 3. Mục lục (h2/h3) thêm / bớt

| Thay đổi | Mục | L |
|---|---|---|
| bớt | Action tự động | cũ L825 |
| bớt | Action và message theo course / nhân viên | cũ L866 |
| bớt | API index | cũ L155 |
| bớt | Cài đặt approve/cancel và action/message theo sự kiện | cũ L919 |
| bớt | Câu hỏi form khi booking | cũ L905 |
| bớt | Enum trạng thái và câu trả lời form của booking | cũ L942 |
| bớt | Error chung | cũ L147 |
| bớt | Khác với MCP | cũ L977 |
| bớt | Khóa học (Lesson) / Dịch vụ (Salon) | cũ L887 |
| bớt | Lấy lịch sử booking của một calendar | cũ L366 |
| bớt | Lấy lịch sử booking của một salon | cũ L730 |
| bớt | Quy định chung (tóm tắt) | cũ L126 |
| bớt | Response chung | cũ L140 |
| thêm | 7.2 /forms/responses | mới L1703 |
| thêm | 5.1 Action — action tự động | mới L1503 |
| thêm | 6.4 approve_type / cancel_type | mới L1648 |
| thêm | 5.6 BookingFormAnswer — câu trả lời form khi đặt lịch | mới L1601 |
| thêm | 5.4 BookingFormQuestion — câu hỏi form khi đặt lịch | mới L1576 |
| thêm | 5.5 BookingSettings — cài đặt duyệt / huỷ và action / message theo sự kiện | mới L1589 |
| thêm | 6. Bảng giá trị | mới L1614 |
| thêm | 5.3 Course — khoá học (Lesson) / dịch vụ (Salon) | mới L1559 |
| thêm | 3. Danh sách API | mới L250 |
| thêm | 6.3 form_type (BookingFormQuestion) | mới L1638 |
| thêm | 5.2 ItemActions / ItemMessages — action và message theo khoá học / nhân viên | mới L1542 |
| thêm | 6.5 Key sự kiện của BookingSettings | mới L1657 |
| thêm | 7.3 Khung giờ / lịch làm / POST tạo booking — so với API app quản lý LME | mới L1715 |
| thêm | 7. Khác với MCP & điểm cần xác nhận | mới L1679 |
| thêm | 7.1 Lesson & Salon booking | mới L1687 |
| thêm | Lấy danh sách câu trả lời form | mới L1382 |
| thêm | Lấy danh sách khung giờ tiếp nhận | mới L485 |
| thêm | Lấy lịch làm việc của nhân viên | mới L1092 |
| thêm | Lấy lịch sử booking của calendar | mới L589 |
| thêm | Lấy lịch sử booking của salon | mới L1176 |
| thêm | 2.2 Ngày giờ, URL ảnh, enum | mới L234 |
| thêm | 6.2 payment_status | mới L1629 |
| thêm | 2. Quy ước chung | mới L217 |
| thêm | 6.6 selected_friend_type (POST tạo booking) | mới L1669 |
| thêm | 6.1 status của booking | mới L1616 |
| thêm | Tạo booking cho calendar đặt lịch | mới L711 |
| thêm | Tạo booking cho salon | mới L1283 |
| thêm | 1. Tổng quan | mới L191 |
| thêm | 2.1 Áp dụng từ tài liệu gốc | mới L219 |
| thêm | 7.4 Điểm cần WSSJ xác nhận | mới L1734 |

Tổng: 17 endpoint · 66 thay đổi param/field/lỗi (ứng viên).
