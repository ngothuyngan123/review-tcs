# Check máy docs — Đặc tả bổ sung LME Public API v1 — Booking & Form response · bản 1.4.0 

> Kết quả là ỨNG VIÊN `DOC-EX` / `DOC-INT` — AI mở L<n> xác nhận trước khi ghi report.

## 1. JSON trong khối code

ok 20 · fragment 1 · nhiều dòng 0 · có placeholder (bỏ qua) 0 · **không parse được 0**

## 2. Số học phân trang

Không phát hiện lệch.

## 3. Số epoch (giây) trong docs — so với ngày phát hành docs ?

Không có.

## 4. Anchor nội bộ

Không có link hỏng / id trùng.

## 5. Code tabs (khối `EX` trong script) ↔ request mẫu cùng endpoint

| L | data-ex | Lệch |
|---|---|---|
| L773 | `lessonBookingCreate` | body mẫu không parse được (fail) |
| L1339 | `salonBookingCreate` | body mẫu không parse được (fail) |

## 6. Ví dụ ↔ bảng field của docs (field · kiểu · tập giá trị)

| L | Endpoint | Lệch |
|---|---|---|
| L396 | `GET /lesson-calendars/detail` | `data.calendar.booking_settings` = `{"approve_type": "auto", "cancel_type": "admin", "…` trái kiểu `BookingSettings` (bảng L382) |
| L780 | `POST /lesson-calendars/create-bookings` | `data.booking` = `{"id": 3221, "reception_id": 4410, "course_id": 30…` trái kiểu `LessonBooking` (bảng L757) |
| L968 | `GET /salons/detail` | `data.salon.booking_settings` = `{"approve_type": "admin", "cancel_type": "auto", "…` trái kiểu `BookingSettings` (bảng L927) |
| L1346 | `POST /salons/create-bookings` | `data.booking` = `{"id": 8861, "course_id": 349, "course_name": "カット…` trái kiểu `SalonBooking` (bảng L1323) |

## 7. Dữ liệu mẫu giữa các ví dụ (cùng ID mà khác giá trị)

Nhất quán.

## 8. Số phần tử mảng ↔ phân trang

Khớp.

> Mục 6–8 là ứng viên `DOC-INT` (ví dụ ↔ docs / ví dụ bất hợp lý). Các quy tắc ngữ nghĩa (thứ tự sắp xếp, quy tắc riêng endpoint, câu chuyện dữ liệu giữa endpoint) vẫn phải rà tay.
