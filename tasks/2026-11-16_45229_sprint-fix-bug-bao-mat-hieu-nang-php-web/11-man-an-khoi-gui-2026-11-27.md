<!-- source: rà ngày 2026-11-27 từ spec-features/ · Studio task #560 (Redmine #45229) + task #507 (Redmine #43845) — TC và kết quả AI · report các task trong tasks/ · framework/ignore-features.md. KHÔNG đọc code trực tiếp. -->

# Màn / chức năng đã ẩn khỏi GUI — đề nghị Dev xoá khỏi code

> Ngày rà: 2026-11-27 · Người tổng hợp: QA (Test Leader duyệt)
> **Quyết định QA:** các màn dưới đây **không viết TC, không test**. TC đang có trên test tool sẽ được xoá / bỏ bước (mục 7).
> **Đề nghị Dev:** xoá route + controller + view + JS của từng mục. Riêng mục có ghi ⚠️ ở cột "Lưu ý khi xoá" thì kiểm trước khi xoá.

## 0. Cách đọc

- **Màn ẩn khỏi GUI** = còn route / controller / view trong code nhưng người dùng **không vào được bằng thao tác trên màn hình**. Cụ thể là bị chuyển về 404, route đã comment, hoặc không có nút / link / menu nào dẫn tới.
- **Bằng chứng** lấy từ spec reverse-engineer (`spec-features/`), ghi chú TC và kết quả lượt chạy AI trên Studio, và report review các task. QA **không đọc code trực tiếp**, nên số dòng (`web.php:1042` …) là số tại thời điểm ghi nguồn. Dev grep lại theo tên route / class.
- Mục 5 là những chỗ bằng chứng **chưa đủ hoặc mâu thuẫn**: Dev xác nhận trước, đừng xoá ngay.
- Mục 6 là những thứ **trông giống màn cũ nhưng đang dùng**: **không xoá**.

| Nhóm | Ý nghĩa | Số mục |
|---|---|---|
| A | Màn đã tắt hẳn (mở URL → 404 / bị chuyển trang), code còn | 3 |
| B | Route đã comment (không còn đường vào), còn controller / view / JS chết | 9 |
| C | Route còn sống nhưng GUI không có nút / link (chỉ vào được bằng gõ URL) | 9 |
| D | Route chết (khai báo nhưng method không tồn tại) | 4 |
| E | Cần Dev xác nhận | 6 |

**Phát hiện thêm (lỗi GUI, không phải màn ẩn):** link 「サロン・面談予約はこちら」 ở màn 「レッスン予約（新規作成）」 trỏ `/basic/manager-booking` (màn đã tắt, mục A2) nên ra **404, kể cả trên production**. Đề nghị sửa link sang `/basic/calendar-salon`. Nguồn: task #507 NEW-101 bước 4.

## 1. Nhóm A — Màn đã tắt hẳn

| # | Màn / chức năng | Route · file còn trong code | Hiện trạng trên GUI | Nguồn | Lưu ý khi xoá |
|---|---|---|---|---|---|
| A1 | サイトスクリプト (Site script — JS nhúng website ngoài để ghi lượt truy cập của bạn bè) | `/basic/sitescript` · `/basic/sitescript/add/{id}` · `/basic/sitescript/show-user-accessed/{id}/{time}` · `POST /ajax/get-list-group-sitescript` · `SiteScriptController` · `resources/views/basic/sitescript/*` · `public/js/sitescript/*` | `SiteScriptController@index` luôn `redirect('/404')` (dòng `return view` đã comment); giống base `8877b06f2c11` và production | #560 NEW-998 (run 7780), NEW-479 (run 7776) · #507 NEW-759 | ⚠️ Trang phân tích `show-user-accessed` và API `get-list-group-sitescript` vẫn gọi thẳng được. ⚠️ Còn các điểm ngoài màn, Dev quyết giữ hay xoá: loại link site script khi gửi tin (`open_url_type=4`), lịch sử truy cập site ở 友だち詳細 (`/basic/frienslist/mypage/site_access_history/{id}`), bảng `site_script` trong データコピー, script `/s/{id}` khách đã nhúng trên website |
| A2 | カレンダー予約 cũ (Booking Manager — màn quản trị lịch đặt chỗ kiểu cũ) | `/basic/manager-booking` · `/add-booking-calendar` · `/setting/{id}` · `/{id}/course` · `/{id}/staff` · `BookingManagerController` · route `booking_manager/*`, `filter-booking-by-condition` | Mọi URL → 404 như production; tắt từ 07/2025; menu 予約 không còn mục này | `framework/ignore-features.md` IG-01 · #507 NEW-34, NEW-101, NEW-209 | ⚠️ **Không xoá** trang KHÁCH đặt lịch cũ `/app-booking-calendar` (LIFF chuyển sang salon / lesson, vẫn đang dùng; xem mục 6). Sửa link 「サロン・面談予約はこちら」 (mục 0) trước khi xoá |
| A3 | 継続商品 V1 — huỷ hợp đồng (商品販売 bản cũ) | Nút huỷ ở màn danh sách 継続商品 V1 (`cycle_order_history`, blade dòng 186-190, đã comment) · trang khách V1 `/order-item/cancel` | Nút huỷ không hiển thị; trang khách V1 redirect 404 | task #43724 `04-tc-list.md` NEW-15 | ⚠️ Chỉ xoá phần **V1**. Trang khách V2 `/v2/order-item/cancel`, `/v2/order-item/change` đang dùng |

## 2. Nhóm B — Route đã comment, còn code chết

| # | Màn / chức năng | Route · file còn trong code | Hiện trạng trên GUI | Nguồn | Lưu ý khi xoá |
|---|---|---|---|---|---|
| B1 | 1:1チャット bản cũ | Route `/chat-v2` (comment ở `routes/web.php:1042`) · `ChatController::index`, `getFriends`, `getFriendsES` (`ChatController.php:533`) · view `chats/chat_basic` · `public/js/chats/chat.js` | Không còn route vào; chat hiện hành là `/basic/chat-v3` | task #41998 `03-dev-impact.md`, `05-review-report.md` G2 · #560 NEW-1058 | Task #43398 ghi Dev đã xoá 3 hàm trong `ChatController`; kiểm xem đã merge chưa. ⚠️ **Không xoá** `public/js/chats/chat-v2.js`, file này đang được chat-v3 nạp (#560 NEW-414, NEW-765) |
| B2 | 回答フォーム — danh sách form v1 / v2 | Route index v1, v2, `edit_v2` (comment ở `routes/web.php:1305-1310`) · `resources/views/basic/form_answer/index.blade.php`, `index_v2.blade.php` · `index.js` (chỉ 2 view trên nạp) | Màn danh sách đang dùng là `index_v3` | task #44387 `05-review-report.md` X1 · #507 NEW-1002 | — |
| B3 | 管理画面トップ bản cũ (view `admin.index`) | View `admin.index` · link 「フリー」 chỉ có trong view này | View không còn render; trang chủ hiện là `index_v3` | task #43715 `04-tc-list.md` NEW-15 · #507 | — |
| B4 | タグ管理 bản cũ | JS màn tag cũ (Dev xác định file) · nhánh `addAndEditGroup` của tag chỉ được gọi từ JS này | Màn không còn render | task #42422 `04-tc-list.md` NEW-26 | Không nhầm với `ReplyController::addAndEditGroup` (自動応答, đang dùng) |
| B5 | 従業員管理 bản cũ (`employees_management`) | View `employees_management` cũ · route `/basic/employees-management/edit/{id}` | View không còn render | #507 NEW-732 · task #33107 `05-review-report.md` | Màn hiện hành `/admin/employees-management` đang dùng |
| B6 | 友だち詳細 (マイページ) bản cũ | `POST /ajax/stopRemind` (EP-20) · `POST /ajax/remove-tag-line-user-my-page` (EP-23) | Route của màn cũ không còn render; Leader chốt 22/11 coi như đã bỏ (OEM duyệt) | `05-review-report-45153.md` §8 dòng 3 · `spec-features/admin/detail-friend/feature-spec.md` L157, L174 | — |
| B7 | URL分析 bản cũ | View `basic/url/index.blade.php` · route `/basic/url/search`, `/basic/url/add_url` | Màn đang dùng (`index_v2`) không có ô tìm kiếm; nút 「新規作成」 bị comment (giống base) | #560 NEW-998 (run 7780) | Xoá URL theo checkbox (`POST /ajax/url/delete`) đang dùng, giữ |
| B8 | Modal 「アクション編集」 V3 | `modal_select_action_pro.blade.php` | Không màn nào include; nút 「アクション編集」 ở リッチメニュー mở modal V2 | task #43240 `05-review-report.md` G11 (run 3672) · `spec-features/admin/action-settings/shared-spec.md` L51 | — |
| B9 | シナリオ — 2 hàm không còn view | `ScenarioController@setting` (return view đã comment, không dùng) · `ScenarioController@edit` (phần lớn return view đã comment, hàm rỗng) | Không có màn | `spec-features/admin/scenario/web/logic-spec.md` L50, L76 | Kiểm route trỏ 2 hàm này trước khi xoá |

## 3. Nhóm C — Route còn sống, GUI không có nút / link

| # | Màn / chức năng | Route · file còn trong code | Hiện trạng trên GUI | Nguồn | Lưu ý khi xoá |
|---|---|---|---|---|---|
| C1 | 友だちリスト — import CSV | `GET /basic/friendlist/import` · `POST /basic/friendlist/read_file_csv` · `POST /basic/friendlist/save_file_csv` (`FriendlistController@getImportCSV` / `readFileCsv` / `saveFileCsv`) | Không có nút import; chỉ mở được bằng gõ URL | `spec-features/admin/friend-list/feature-spec.md` L519, L638 · #507 NEW-410 | Import đang dùng nằm ở **CSV管理 → tab 「インポート」** (`/basic/csv-management/read_file_csv`, `save_file_csv`), giữ |
| C2 | 友だちリスト — nút 「この検索条件でCSVエクスポート」 | Nút `#exportCsv` (comment từ commit `207c36bdae`, 22/11/2022, `resources/views/basic/friendlist/index.blade.php:292`) · `POST /basic/friendlist/export` · `GET /basic/friendlist/download-csv` | Không có nút; #6601 kết luận not-a-bug | #560 NEW-566 · task #46666 `03-dev-impact.md` T5 | Xuất CSV đang dùng ở **CSV管理**, giữ |
| C3 | 友だち詳細 — lịch sử trả lời form của bạn bè | Link 「フォーム回答」 (đã comment) · `GET /basic/frienslist/mypage/answer_form/{line_user_id}` (`web.php:2225`, `FriendlistController::answerformMyPage`) | Không có link; trang vẫn mở bằng URL | #560 NEW-849 | ⚠️ Route còn sống, gọi thẳng được: #560 đã sửa XSS và chặn bạn bè của bot khác trên route này. Xoá route thì hết rủi ro |
| C4 | 配信エラー — chi tiết tin lỗi bản v1 | `GET /basic/error-list-setting/{id}` (`ErrorListController@renderViewSetting`, `web.php:2052`) | Nút 「全文確認」 chỉ còn ở view cũ; màn `error-list-v2` không có | `spec-features/admin/error-message/web/api-spec.md` L46 · task #44625 `05-review-report.md` I8 (run 6153) | ⚠️ Route này set `is_confirmed = 1`. Dev kiểm màn v2 có dùng chung không |
| C5 | あいさつメッセージ (tin kết bạn) loại 「質問」 cũ | Tab 「質問」 (`question.blade.php`, ẩn từ 10/2021) · khối 「選択肢N選択時返信」 trong tab 「質問・ボタン」 (ẩn cố định từ 12/2021) · `template_backup.js` | Màn tạo mới `/basic/add-friend/setting-message/new` không có; chỉ tới được qua `/basic/add-friend/edit-setting-message/new` khi bot còn tin 質問 cũ | #560 NEW-775 | ⚠️ Bot cũ có thể còn tin 質問 đang gửi; Dev kiểm luồng gửi trước khi xoá phần soạn |
| C6 | 自動応答 — ô tìm kiếm trên danh sách | Ô tìm kiếm (comment ở `index.blade.php:240-243`) · endpoint tìm (`AutoReply::searchByKeyWord`) | Không có ô tìm kiếm | task #42764 `04-tc-list.md` NEW-18 | — |
| C7 | QRコードアクション — 「有効期間の設定」 (SCR-QRL-13) | Mục menu (comment ở `setting_basic.blade.php:23-30`) · EP-11 vẫn sống | Không có mục menu; field `use_qr_page_over_time`, `action_limit_id` không màn nào lưu được; 「稼働OFF時に個別アクション」 không cấu hình được | `spec-features/admin/qr-landing/feature-spec.md` L135, L986 · `db/db-mapping.md` L824 | ⚠️ Dữ liệu cũ còn `use_qr_page_over_time = 1` (566/566 dòng). Dev kiểm logic đọc 2 field trước khi xoá. Nếu tính năng vẫn cần thì **mở lại menu** thay vì xoá |
| C8 | LINE公式アカウント入れ替え — nhánh đổi bot theo lịch | Nhánh `botIdChange` + `type_change` (tạo `schedule_change_bots`, `BotController.php:4790-4820`) | Không có đường vào UI | `spec-features/admin/change-bot/web/api-spec.md` L609 | — |
| C9 | Gửi mail qua Gmail | Mọi lời gọi gửi Gmail trong `AuthController` / `LoginMobileController` đã comment | Không còn đường gửi; chỉ còn màn liên kết Gmail (SCR-GML-01) | #507 (#43845) `05-review-report.md` §8 dòng 2 | Dev quyết có xoá luôn màn liên kết Gmail (SCR-GML-01) không, vì liên kết xong không còn dùng vào việc gì |

## 4. Nhóm D — Route chết (method không tồn tại)

| # | Route | Trỏ tới | Hậu quả khi gọi | Nguồn |
|---|---|---|---|---|
| D1 | `GET /basic/sales/add-single-item` | `@viewAddSingleItem` (`web.php:900`) | Method không tồn tại | `spec-features/admin/bill-item/web/api-spec.md` L65 |
| D2 | `GET /v2/order-item/index/{item_code}/{u_code?}` | `@orderIndex` (`web.php:3738`) | Method không tồn tại trong V2 | `spec-features/admin/bill-item/web/api-spec.md` L136 |
| D3 | `POST /basic/ajaxAddBooking` | `BookingEventDayController@ajaxAddBooking` (`web.php:1178`) | HTTP 500 `BadMethodCallException` | `spec-features/admin/event-booking/web/api-spec.md` L115 |
| D4 | `GET /change_password_v2` | `AuthController@changePasswordV2` | Method không tồn tại | `spec-features/admin/login-account/web/api-spec.md` L42 · #560 NEW-999 |

## 5. Nhóm E — Cần Dev xác nhận (chưa xoá)

| # | Màn / chức năng | Vì sao chưa chắc | Nguồn | Dev cần trả lời |
|---|---|---|---|---|
| E1 | 12 route "bản cũ" còn truy cập được: `/basic/booking_event/{id}/edit` · `/basic/booking_event/{id}/copy` · `/basic/booking_event/event/{id}/slots` · `/basic/booking_event/detail-slot/{slot_id}` · `/basic/booking_event/list-plan/{slot_id}` · `/basic/booking_event/event/booking-all-slot/{id}` · `/basic/booking_event/event/booking-slot/{eventId}/slots/{slotId}` · `/basic/employees-management/edit/{id}` · `/basic/reply/edit/{item_id}` · `/basic/edit` · `/basic/list-items` · `/basic/message-template/edit/{id}` | AI liệt kê khi rà phân quyền; chưa kiểm GUI còn link tới không | task #33107 `05-review-report.md` TC-COMPATLEGACY001-03 | Route nào GUI còn link tới? Route nào là bản cũ đã thay? |
| E2 | 自動応答 — màn sửa `/basic/reply/edit/{id}` | #507 NEW-805 ghi "màn cũ chỉ mở được bằng URL", nhưng #560 NEW-1078 / NEW-1079 coi đây là màn sửa đang dùng | #507 NEW-805 · #560 NEW-1078, NEW-1079 | Màn sửa 自動応答 đang dùng là route nào? |
| E3 | イベント予約 — khối 「アクション設定」 (`#tabSettingActionBasic`, `add_v2.blade.php`) và nút export CSV ở SCR-EBD-10/11 | Spec không thấy trên UI (11 cột action / approval mức event toàn giá trị mặc định); route export (`export-csv_tab`, `export-csv-slot-or-plan`, `download-csv`) có nhưng không thấy nút | `spec-features/admin/event-booking/feature-spec.md` L1154, L1156 | Khối và nút này có hiện trong điều kiện nào không? |
| E4 | テンプレート loại 「質問」 ở màn template cũ (partial question / modal) | TC ghi "mở theo URL tạo template cũ nếu menu chỉ còn Template V2" | #560 NEW-862 | GUI hiện còn tạo được template loại 質問 không? |
| E5 | 「アカウント設定」 cũ `/admin/setting` | Leader chốt 27/11 không dùng (chỉ test マイページ); chưa rõ GUI còn link không; luồng xoá tài khoản hiện chỉ vào được từ màn cũ | review #45166 (sprint #45229) | GUI còn link tới màn cũ không? Xoá tài khoản sẽ vào từ đâu? |
| E6 | Route `app.booking_calendars` (`AppBookingCalendar.php`, `web.php:3834`) | #560 NEW-316 ghi "deprecated, route trả 404"; #507 lại ghi trang khách đặt lịch cũ `/app-booking-calendar` vẫn đang dùng | #560 NEW-316 · #507 (#43845) `05-review-report.md` L264 | Phần nào của đặt lịch cũ phía khách đã chết, phần nào còn dùng? |

## 6. Không đưa vào — đang dùng, KHÔNG xoá

| Thứ trông giống màn cũ | Vì sao giữ |
|---|---|
| `public/js/chats/chat-v2.js` | File JS của 1:1チャット hiện hành (chat-v3) |
| `/v2/order-item/cancel`, `/v2/order-item/change` | Trang khách 継続商品 V2 |
| `/order-item/index/{item_code}/{u_code}` | Trang mua của sản phẩm bản cũ, khách vẫn dùng (#560 NEW-1335, NEW-1336, NEW-1338) |
| `/app-booking-calendar` (trang khách đặt lịch cũ) | LIFF chuyển sang salon / lesson, vẫn đang dùng |
| AI tạo tin trả lời (ChatGPT連携) ở 1:1チャット | Nút đang ẩn (`v-if=false`) vì **chưa release**, không phải đã bỏ (Leader 26/11) |
| API連携 | Flag `API_INTEGRATION_ENABLED` không được dùng nhưng màn vẫn hiện, không phải màn ẩn |
| Trường bị ẩn trên màn (vd 「年齢」 `d_5`) | Là trường, không phải màn |

## 7. Ảnh hưởng tới TC (phía QA)

Phạm vi: task #560 (sprint #45229, đang chạy). TC của task đã đóng (#507 NEW-34 / 101 / 209 / 759 / 410 / 805 / 1002 …) không sửa.

**Đã xử lý 27/11** (màn A1 サイトスクリプト):

| TC | Đã làm |
|---|---|
| NEW-479 · NEW-774 · NEW-1320 | Xoá (Studio đánh dấu xoá, khôi phục được) |
| NEW-771 · NEW-834 · NEW-843 · NEW-1203 | Bỏ phần サイトスクリプト |
| NEW-998 | Bỏ bước サイトスクリプト |

**Chờ Leader duyệt, sửa 1 lần:**

| TC | Màn ẩn | Đề xuất | Ghi chú |
|---|---|---|---|
| NEW-998 | B7 · C1 | Bỏ "tìm kiếm, thêm URL" ở URL分析 (chỉ giữ xoá theo checkbox) · bỏ bước "友だちリスト: import CSV" · sửa tiêu đề, cột màn hình, tiền điều kiện, đánh số lại mong đợi | Bảng 7 chỗ sửa đã gửi Leader trong chat 27/11 |
| NEW-316 | A2 | Xoá | TC chỉ kiểm màn quản trị カレンダー予約 cũ vẫn 404. Phần trang khách xem E6 |
| NEW-849 | C3 | Xoá | ⚠️ TC đang canh XSS và chặn bot khác trên route còn sống. Nên xoá **sau khi Dev xoá route**, hoặc giữ tới lúc đó |
| NEW-999 | D4 | Giữ; bỏ bước mở `/change_password_v2` khi Dev đã xoá route | TC chính kiểm việc gỡ `/basic/restore` (#45371) |
| NEW-862 | E4 | Chờ Dev trả lời E4 | — |
| NEW-1078 · NEW-1079 | E2 | Chờ Dev trả lời E2 | — |
