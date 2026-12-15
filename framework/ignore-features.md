# Danh sách tính năng IGNORE — tính năng / hàm cũ LME đã bỏ

> Dùng bởi `/review-tc` (BƯỚC 1 mục 4 + BƯỚC 4c `CONF-IGNORE`).
> Tính năng trong danh sách này **đã không còn dùng** trên LME, nên:
> - không tính vào coverage ở §1 / §2 (kể cả khi diff vẫn sửa file của nó);
> - Dev ghi nó trong đánh giá ảnh hưởng → báo ở **§4 report** (`CONF-IGNORE`);
> - TC đang có trên test tool cho nó → đề nghị **xóa**;
> - **KHÔNG** đề xuất TC bổ sung (§7) cho nó.
>
> Thêm dòng mới khi Leader xác nhận 1 tính năng đã bỏ. Cột `Nhận diện` phải đủ cụ thể để grep được (file, class, route, tên màn).

| # | Tính năng | Nhận diện (file · class · route · màn hình · từ khoá) | Ghi chú | Ngày thêm | Người chốt |
|---|---|---|---|---|---|
| IG-01 | Booking Manager cũ (lịch đặt chỗ kiểu cũ) | `app/Http/Controllers/Basic/BookingManagerController.php` · class `BookingManagerController` (mọi method, vd `ajaxFilterBookingByCondition`, `getListTimeBlockByCondition`) · route `booking_manager/*`, `filter-booking-by-condition` · màn 「カレンダー予約」 cài đặt lịch kiểu cũ · Dev hay ghi "Booking manager (outside glossary)" | Thay bằng Lesson Booking (FA-019) / Salon Booking (FA-020). Ví dụ đã gặp: #41996 (F9 / T10, Studio NEW-31) | 2026-10-06 | Leader |
| IG-02 | サイトスクリプト (Site script — JS nhúng website ngoài để ghi lượt truy cập của bạn bè) | `app/Http/Controllers/Basic/SiteScriptController.php` · class `SiteScriptController` (`index`, `add`, `ajaxSiteScript` / `deleteGroup`) · route `/basic/sitescript`, `/basic/sitescript/add/{id}`, `/basic/sitescript/show-user-accessed/{id}/{time}`, `/ajax/get-list-group-sitescript` · màn 「サイトスクリプト」 + trang 「…の分析」 · view `resources/views/basic/sitescript/*` · `public/js/sitescript/*` · từ khoá `sitescript`, `SiteScript`, `site script` | Màn đã tắt trong code: `SiteScriptController@index` luôn `redirect('/404')`, giống base và production (Studio #43845 NEW-759, #45229 NEW-998). Đã xoá TC #45229: NEW-479, NEW-774, NEW-1320; bỏ phần site script khỏi NEW-998, NEW-771, NEW-834, NEW-843, NEW-1203. ⚠️ **Chưa xác nhận** các điểm liên quan ngoài màn: loại link site script khi gửi tin (`open_url_type=4`), lịch sử truy cập site ở chi tiết bạn bè (`site_access_history`), bảng `site_script` trong backup / copy bot — chưa tính vào IGNORE, hỏi Leader khi task chạm tới | 2026-11-27 | Leader |

> **IG-03 → IG-22** thêm 2026-11-27: Leader chốt "màn đã ẩn khỏi GUI không test, đề nghị Dev xoá khỏi code". Bằng chứng + lưu ý khi xoá ở [tasks/2026-11-16_45229_.../11-man-an-khoi-gui-2026-11-27.md](../tasks/2026-11-16_45229_sprint-fix-bug-bao-mat-hieu-nang-php-web/11-man-an-khoi-gui-2026-11-27.md) (mã A/B/C/D trong cột Ghi chú). Mục **E1–E6** của report chưa chốt → KHÔNG thuộc danh sách này. Cột "Không nhầm" = thứ trông giống nhưng đang dùng, vẫn test.

| # | Tính năng | Nhận diện (file · class · route · màn hình · từ khoá) | Ghi chú | Ngày thêm | Người chốt |
|---|---|---|---|---|---|
| IG-03 | 継続商品 V1 — huỷ hợp đồng | nút huỷ màn danh sách 継続商品 V1 (`cycle_order_history`, blade đã comment) · trang khách V1 `/order-item/cancel` (redirect 404) | A3. **Không nhầm**: V2 `/v2/order-item/cancel`, `/v2/order-item/change` đang dùng | 2026-11-27 | Leader |
| IG-04 | 1:1チャット bản cũ | route `/chat-v2` (đã comment) · `ChatController::index` / `getFriends` / `getFriendsES` · view `chats/chat_basic` · `public/js/chats/chat.js` | B1. **Không nhầm**: `/basic/chat-v3` + `public/js/chats/chat-v2.js` (JS của chat-v3) + `GET /basic/chat/get-friends` đang dùng | 2026-11-27 | Leader |
| IG-05 | 回答フォーム — danh sách form v1 / v2 | route index v1 / v2 / `edit_v2` (đã comment, `web.php:1305-1310`) · `form_answer/index.blade.php`, `index_v2.blade.php` + `index.js` | B2. **Không nhầm**: `index_v3`, `/basic/form-answer/edit/{id}` đang dùng | 2026-11-27 | Leader |
| IG-06 | 管理画面トップ bản cũ | view `admin.index` (không còn render) · link 「フリー」 trong view này | B3. Trang chủ hiện hành `index_v3` vẫn test | 2026-11-27 | Leader |
| IG-07 | タグ管理 bản cũ | JS màn tag cũ (không còn render) · nhánh `addAndEditGroup` của **tag** | B4. **Không nhầm**: `ReplyController::addAndEditGroup` (自動応答) đang dùng | 2026-11-27 | Leader |
| IG-08 | 従業員管理 bản cũ | view `employees_management` cũ (không còn render) | B5. **Không nhầm**: `/admin/employees-management` đang dùng. Route `/basic/employees-management/edit/{id}` chưa chốt (report E1) | 2026-11-27 | Leader |
| IG-09 | 友だち詳細 (マイページ) bản cũ | `POST /ajax/stopRemind` (EP-20) · `POST /ajax/remove-tag-line-user-my-page` (EP-23) | B6. Leader chốt 22/11 (review #45153, OEM duyệt) | 2026-11-22 | Leader |
| IG-10 | URL分析 bản cũ — tìm kiếm / thêm URL | view `basic/url/index.blade.php` · route `/basic/url/search`, `/basic/url/add_url` · nút 「新規作成」 (đã comment) | B7. **Không nhầm**: xoá URL theo checkbox `POST /ajax/url/delete` (màn `index_v2`) đang dùng | 2026-11-27 | Leader |
| IG-11 | Modal 「アクション編集」 V3 | `modal_select_action_pro.blade.php` (không màn nào include) | B8. **Không nhầm**: modal V2 của nút 「アクション編集」 đang dùng | 2026-11-27 | Leader |
| IG-12 | シナリオ — hàm không còn view | `ScenarioController@setting` · `ScenarioController@edit` (return view đã comment) | B9 | 2026-11-27 | Leader |
| IG-13 | 友だちリスト — import CSV | `GET /basic/friendlist/import` · `POST /basic/friendlist/read_file_csv` · `POST /basic/friendlist/save_file_csv` · `FriendlistController@getImportCSV` | C1. **Không nhầm**: import ở **CSV管理** (`/basic/csv-management/read_file_csv`, `save_file_csv`) đang dùng | 2026-11-27 | Leader |
| IG-14 | 友だちリスト — nút 「この検索条件でCSVエクスポート」 | nút `#exportCsv` (đã comment, `friendlist/index.blade.php:292`) · `POST /basic/friendlist/export` · `GET /basic/friendlist/download-csv` | C2. #6601 not-a-bug. **Không nhầm**: xuất ở **CSV管理** đang dùng | 2026-11-27 | Leader |
| IG-15 | 友だち詳細 — lịch sử trả lời form (link 「フォーム回答」) | link 「フォーム回答」 (đã comment) · `GET /basic/frienslist/mypage/answer_form/{line_user_id}` · `FriendlistController::answerformMyPage` | C3. Route còn gọi thẳng được — rủi ro hết khi Dev xoá route | 2026-11-27 | Leader |
| IG-16 | 配信エラー — chi tiết tin lỗi v1 | `GET /basic/error-list-setting/{id}` · `ErrorListController@renderViewSetting` · nút 「全文確認」 ở view cũ | C4. **Không nhầm**: màn `error-list-v2` đang dùng | 2026-11-27 | Leader |
| IG-17 | あいさつメッセージ loại 「質問」 cũ | tab 「質問」 (`question.blade.php`) · khối 「選択肢N選択時返信」 trong 「質問・ボタン」 · `/basic/add-friend/edit-setting-message/new` với tin 質問 cũ · `template_backup.js` | C5. **Không nhầm**: テンプレート loại 質問 chưa chốt (report E4) | 2026-11-27 | Leader |
| IG-18 | 自動応答 — ô tìm kiếm trên danh sách | ô tìm kiếm (đã comment, `reply/index.blade.php:240-243`) · `AutoReply::searchByKeyWord` | C6 | 2026-11-27 | Leader |
| IG-19 | QRコードアクション — 「有効期間の設定」 | SCR-QRL-13 · mục menu (đã comment, `setting_basic.blade.php:23-30`) · field `use_qr_page_over_time`, `action_limit_id` · 「稼働OFF時に個別アクション」 | C7. Dev có thể mở lại menu thay vì xoá → khi đó bỏ dòng này | 2026-11-27 | Leader |
| IG-20 | LINE公式アカウント入れ替え — đổi bot theo lịch | nhánh `botIdChange` + `type_change` · bảng `schedule_change_bots` | C8. **Không nhầm**: luồng đổi bot ngay (SCR-CHB-*) đang dùng | 2026-11-27 | Leader |
| IG-21 | Gửi mail qua Gmail | lời gọi gửi Gmail trong `AuthController` / `LoginMobileController` (đã comment) | C9. Màn liên kết Gmail (SCR-GML-01) — Dev quyết xoá hay giữ | 2026-11-27 | Leader |
| IG-22 | Route chết (method không tồn tại) | `GET /basic/sales/add-single-item` · `GET /v2/order-item/index/{item_code}/{u_code?}` · `POST /basic/ajaxAddBooking` · `GET /change_password_v2` | D1–D4. **Không nhầm**: `/order-item/index/{item_code}/{u_code}` (không có `/v2`) là trang mua sản phẩm bản cũ, đang dùng | 2026-11-27 | Leader |
