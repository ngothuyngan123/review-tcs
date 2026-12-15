# Diff cấu trúc docs Public API — bản 1.4.0 → 1.4.0

> Cũ: `spec-features/api-public/docs/api_v2_booking_v2_v1.4.0.html` · Mới: `spec-features/api-public/docs/api_v2_booking_v3_v1.4.0.html` · L cũ / L mới = số dòng trong từng file HTML.
> **Heuristic** — khớp theo tên param/field và message lỗi. Mỗi dòng là ỨNG VIÊN: mở L hai bên để xác nhận trước khi ghi `DOC-VER`. Đổi câu chữ message lỗi sẽ hiện thành 1 dòng bớt + 1 dòng thêm.

## 1. Endpoint

| Trạng thái | Endpoint | L cũ | L mới |
|---|---|---|---|
| giữ | `GET /lesson-calendars` | L275 | L279 |
| giữ | `GET /lesson-calendars/detail` | L360 | L364 |
| giữ | `GET /lesson-calendars/receptions` | L485 | L489 |
| giữ | `GET /lesson-calendars/bookings` | L589 | L595 |
| giữ | `POST /lesson-calendars/create-bookings` | L711 | L721 |
| giữ | `GET /salons` | L820 | L851 |
| giữ | `GET /salons/detail` | L901 | L932 |
| giữ | `GET /salons/work-schedules` | L1092 | L1123 |
| giữ | `GET /salons/bookings` | L1176 | L1208 |
| giữ | `POST /salons/create-bookings` | L1283 | L1319 |
| giữ | `GET /forms/responses` | L1382 | L1432 |

## 2. Thay đổi theo endpoint

| Endpoint | Loại | Thay đổi | Key | Cũ | Mới |
|---|---|---|---|---|---|
| `GET /lesson-calendars/receptions` | error | thêm | `from_date must be <= to_date` | — | L544 |
| `GET /lesson-calendars/receptions` | error | thêm | `limit must be a positive integer (1..500), got: 0` | — | L539 |
| `POST /lesson-calendars/create-bookings` | error | thêm | `duplicate form_id in form_answers: 536` | — | L799 |
| `POST /lesson-calendars/create-bookings` | error | thêm | `form_answers[0].answer is not a valid option: form_id 540` | — | L798 |
| `POST /lesson-calendars/create-bookings` | error | thêm | `form_answers[0].answer must be an array for checkbox question.` | — | L797 |
| `POST /lesson-calendars/create-bookings` | error | thêm | `user_name must not exceed 255 characters.` | — | L800 |
| `GET /salons/work-schedules` | error | thêm | `from_date must be <= to_date` | — | L1166 |
| `POST /salons/create-bookings` | error | thêm | `(cùng message với post lesson)` | — | L1384 |
| `POST /salons/create-bookings` | error | thêm | `end_time must be different from start_time.` | — | L1378 |
| `POST /salons/create-bookings` | error | thêm | `form_answers[0].form_id 999 does not belong to this salon.` | — | L1382 |
| `POST /salons/create-bookings` | error | bớt | `lmessage_friend_id is required when selected_friend_type is friend.` | L1333 | — |
| `POST /salons/create-bookings` | error | thêm | `selected_friend_type must be one of: friend, guest` | — | L1379 |
| `POST /salons/create-bookings` | error | bớt | `指定された日時には休業日が設定されています。` | L1334 | — |
| `POST /salons/create-bookings` | error | thêm | `指定された日時には休業日が設定されています。休業日に予約を追加することはできませんので、休業日設定を削除してください。` | — | L1380 |

## 3. Mục lục (h2/h3) thêm / bớt

| Thay đổi | Mục | L |
|---|---|---|

Tổng: 11 endpoint · 14 thay đổi param/field/lỗi (ứng viên).
