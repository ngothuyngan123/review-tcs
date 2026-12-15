# UI Spec — MCP OAuth: Màn cấp quyền 「アプリの権限を許可」

| Thuộc tính | Giá trị |
|---|---|
| Tính năng | Kết nối MCP của L Message (OAuth cho client AI: Claude / ChatGPT / client URL remote MCP server) |
| Màn hình | Màn cấp quyền (consent) — bước sau đăng nhập MCP, trước khi trả authorization code về client |
| URL | `GET /mcp/oauth/permissions?client_id=…&redirect_uri=…&state=…&code_challenge=…&code_challenge_method=S256` (theo TC Studio NEW-349 / NEW-350, chưa có spec code-first) |
| Xác nhận | `POST /mcp/oauth/confirm-permissions` với mảng `permissions` (theo NEW-351) |
| Controller / View | `Auth\McpAuthController@showPermissions` / `@confirmPermissions` · `resources/views/auth/mcp_permissions.blade.php` (dẫn từ TC Studio sprint #45229, **chưa đọc code**) |
| Áp dụng | Mọi client OAuth của MCP đều đi qua màn này — app ChatGPT, connector Claude, client nối bằng URL remote MCP server (NEW-362) |

---

## Nguồn dữ liệu spec

| Mục | Giá trị |
|---|---|
| Ngày lập | **2026-11-27** |
| Nguồn chính | **4 ảnh chụp màn hình do human (Test Leader) cung cấp** ngày 2026-11-27, client = 「Claude」 — lưu ở [img/](img/) |
| Nguồn phụ | TC Studio sprint #45229 NEW-347 … NEW-364 (`tasks/2026-11-16_45229_sprint-fix-bug-bao-mat-hieu-nang-php-web/04-tc-list.md`) — AI viết, dẫn dòng code `McpAuthController.php`, **chưa Leader chốt** ⇒ chỉ dùng làm tham chiếu endpoint / permission key |
| Môi trường chụp | Chưa ghi rõ (tài khoản test) — **cần human bổ sung** env (prd / staging) |
| Phương pháp | **Screenshot-first**: bố cục, chữ, danh sách mục lấy nguyên văn từ ảnh. Hành vi tương tác (bỏ tick, Cancel…) **không suy ra được từ ảnh tĩnh** ⇒ ghi ở §5 "Chưa xác định" |
| Xác nhận bổ sung | **2026-11-27 — Leader xác nhận trên UI hiện tại: không bỏ tick được** (→ R5, đóng U1) |
| Ticket liên quan | #46712 (khách hỏi spec phân quyền MCP, Q1–Q5) · #45157 (bảo mật OAuth MCP) · #42266 (deadlock refresh token) |

| Ảnh | Nội dung |
|---|---|
| [oauth-permission-01-overview-friend.png](img/oauth-permission-01-overview-friend.png) | Toàn màn — trạng thái mở đầu, nhóm 1 đang bung |
| [oauth-permission-02-message.png](img/oauth-permission-02-message.png) | Nhóm 2 「メッセージに関するコンテンツと情報」 bung |
| [oauth-permission-03-tag-folder-form.png](img/oauth-permission-03-tag-folder-form.png) | Nhóm 3 「タグ・フォルダ・フォームに関する情報」 bung |
| [oauth-permission-04-analytics.png](img/oauth-permission-04-analytics.png) | Nhóm 4 「データ分析に関する情報」 bung |

---

## 1. Bố cục

Màn 2 cột trên nền xám nhạt, khung trắng bo góc:

```
┌──────────────────────────────┬──────────────────────────────────────────┐
│ [icon client]                │ L Messageが外部AIサービスに連携する情報     │
│                              │ ┌──────────────────────────────────────┐ │
│ 「<tên client>」アプリが       │ │☑ 友だちに関するコンテンツと情報       ˅ │ │
│ L Messageにアクセスすることを  │ │   ☑ 友だち数推移                       │ │
│ 許可します。                  │ │   ☑ …                                 │ │
│                              │ │☑ メッセージに関するコンテンツと情報    › │ │
│ L Messageアカウント           │ │☑ タグ・フォルダ・フォームに関する情報  › │ │
│ ┌──────────────────────────┐ │ │☑ データ分析に関する情報               › │ │
│ │ (N) <tên tài khoản LME>   │ │ └──────────────────────────────────────┘ │
│ └──────────────────────────┘ │ <đoạn điều khoản — §4>                    │
│   他のアカウントにログインする   │                    [キャンセル] [許可する] │
└──────────────────────────────┴──────────────────────────────────────────┘
```

## 2. Cột trái — thông tin client & tài khoản

| # | Thành phần | Nội dung hiển thị | Ghi chú |
|---|---|---|---|
| L1 | Icon client | Logo của client (ảnh chụp: logo Claude màu cam) | Lấy theo client OAuth |
| L2 | Tiêu đề | 「「<tên client>」アプリがL Messageにアクセスすることを許可します。」 — ảnh chụp: 「「Claude」アプリがL Message にアクセスすることを許可します。」 | `<tên client>` = `client_name` lúc client đăng ký (`/api/mcp/oauth/register`) |
| L3 | Nhãn | 「L Messageアカウント」 | — |
| L4 | Ô tài khoản | Avatar tròn xanh chữ cái đầu + **tên tài khoản LME** đang đăng nhập | Ảnh chụp hiện **tên tài khoản**, không phải email (khác expected NEW-347 B3 "email đúng tài khoản") — xem §5 U6 |
| L5 | Link | 「他のアカウントにログインする」 (gạch chân, xám) | Đổi tài khoản trước khi cấp quyền — hành vi xem §5 U7 |

## 3. Cột phải — danh sách quyền 「L Messageが外部AIサービスに連携する情報」

### 3.1 Hành vi hiển thị (quan sát từ ảnh)

| # | Quy tắc | Nguồn |
|---|---|---|
| R1 | 4 nhóm dạng **accordion**, mỗi nhóm 1 checkbox nhóm + mũi tên: `›` = đang thu, `˅` = đang bung | Ảnh 01 – 04 |
| R2 | Mở màn: **nhóm 1 bung sẵn**, nhóm 2 – 4 thu lại | Ảnh 01 |
| R3 | **Mặc định tick toàn bộ** — cả 4 checkbox nhóm và 39 mục con | Ảnh 01 – 04 |
| R4 | Mỗi mục con có checkbox riêng (thụt lề dưới nhóm) | Ảnh 01 – 04 |
| R5 | **Không bỏ tick được** — mọi checkbox (nhóm + mục con) luôn tick, checkbox chỉ để hiển thị. Người dùng chỉ có 2 lựa chọn: cấp **toàn bộ 39 mục** (「許可する」) hoặc 「キャンセル」. Không chọn riêng từng nhóm / mục qua giao diện | Leader xác nhận 2026-11-27 (UI hiện tại) — khớp câu dev #46712 Q1 "bắt buộc phải chọn all". Ghi chú: TC NEW-351 cho thấy **API** `confirm-permissions` vẫn nhận danh sách con, nhưng giao diện không cho tạo ra danh sách đó |

### 3.2 Danh sách mục (39 mục / 4 nhóm) + tool MCP tương ứng

> Cột **Tool MCP** là **suy luận** từ nhãn ↔ tên tool trong [docs/](../docs/) (permission key = tên tool, theo NEW-351 `permissions=["list_bots","list_tags"]`). **Cần dev xác nhận** bằng hằng `ALL_PERMISSIONS` (`McpAuthController.php:42`).
> Cột **PII** = response của tool có chứa thông tin cá nhân bạn bè (tên LINE, SĐT, email, ngày sinh, địa chỉ, nội dung chat / câu trả lời) theo docs.

| Nhóm | # | Mục (nguyên văn) | Tool MCP (suy luận) | PII | Docs |
|---|---|---|---|---|---|
| **1. 友だちに関するコンテンツと情報** | 1 | 友だち数推移 | `get_friend_stats` | — | [02](../docs/02-friend-stats.md) |
| | 2 | 友だち一覧 | `list_friends` | Có (`line_name`) | [12](../docs/12-friend.md) |
| | 3 | 友だち詳細 | `get_friend_detail` | **Có** (携帯電話 / メールアドレス / 生年月日 / 住所 / ghi chú) | [12](../docs/12-friend.md) |
| | 4 | 友だち情報一覧 | `list_friend_info_fields` | — (định nghĩa trường) | [09](../docs/09-friend-info.md) |
| | 5 | 友だち情報登録友だち | `get_field_friends` | Có (`line_name` + giá trị) | [09](../docs/09-friend-info.md) |
| **2. メッセージに関するコンテンツと情報** | 6 | メッセージ配信一覧 | `list_broadcasts` | — | [05](../docs/05-broadcast.md) |
| | 7 | メッセージ送信 | `send_message` | — (**tool ghi / gửi** duy nhất trên màn) | [11](../docs/11-chat.md) |
| | 8 | 会話一覧 | `list_conversations` | Có (`line_name`) | [11](../docs/11-chat.md) |
| | 9 | 会話詳細 | `get_conversation_detail` | **Có** (nội dung tin 1:1) | [11](../docs/11-chat.md) |
| | 10 | 自動返信一覧 | `list_autoreplies` | — | [16](../docs/16-autoreply.md) |
| | 11 | 自動返信詳細 | `get_autoreply_detail` | — | [16](../docs/16-autoreply.md) |
| | 12 | 自動返信履歴 | `get_autoreply_reply_history` | Cần dev xác nhận | [16](../docs/16-autoreply.md) |
| | 13 | シナリオ一覧 | `list_scenarios` | — | [06](../docs/06-scenario.md) |
| | 14 | シナリオ詳細 | `get_scenario_detail` | — | [06](../docs/06-scenario.md) |
| | 15 | リッチメニュー一覧 | `list_richmenus` | — | [07](../docs/07-richmenu.md) |
| | 16 | リッチメニュー詳細 | `get_richmenu_detail` | — | [07](../docs/07-richmenu.md) |
| **3. タグ・フォルダ・フォームに関する情報** | 17 | タグ一覧 | `list_tags` | — | [08](../docs/08-tag.md) |
| | 18 | タグ登録友だち | `get_tag_friends` | Có (`line_name`) | [08](../docs/08-tag.md) |
| | 19 | フォーム一覧 | `list_forms` | — | [04](../docs/04-form-survey.md) |
| | 20 | フォーム詳細 | `get_form_detail` | — | [04](../docs/04-form-survey.md) |
| | 21 | フォーム回答 | `get_form_responses` | **Có** (`line_name` + câu trả lời) | [04](../docs/04-form-survey.md) |
| **4. データ分析に関する情報** | 22 | クロス分析一覧 | `list_cross_analyses` | — | [14](../docs/14-crosslytics.md) |
| | 23 | クロス分析詳細 | `get_cross_analysis_detail` | — | [14](../docs/14-crosslytics.md) |
| | 24 | クロス分析結果 | `get_cross_analysis_result` | — (số liệu tổng hợp) | [14](../docs/14-crosslytics.md) |
| | 25 | CSVエクスポート一覧 | `list_csv_managements` | — | [13](../docs/13-csv-manager.md) |
| | 26 | CSVエクスポート詳細 | `get_csv_management_detail` | — | [13](../docs/13-csv-manager.md) |
| | 27 | 流入経路一覧 | `list_traffic_sources` | — | [03](../docs/03-traffic-source.md) |
| | 28 | 流入経路詳細 | `get_traffic_source_detail` | — | [03](../docs/03-traffic-source.md) |
| | 29 | URL一覧 | `list_urls` | — | [10](../docs/10-url.md) |
| | 30 | URL詳細 | `get_url_detail` | — | [10](../docs/10-url.md) |
| | 31 | 商品一覧 | `list_products` | — | [15](../docs/15-product.md) |
| | 32 | 商品詳細 | `get_product_detail` | — | [15](../docs/15-product.md) |
| | 33 | 商品注文履歴 | `get_product_order_history` | Cần dev xác nhận | [15](../docs/15-product.md) |
| | 34 | サロン一覧 | `list_salons` | — | [17](../docs/17-salonbooking.md) |
| | 35 | サロン詳細 | `get_salon_detail` | — | [17](../docs/17-salonbooking.md) |
| | 36 | サロン予約履歴 | `get_salon_bookings` | Có (`user_name`) | [17](../docs/17-salonbooking.md) |
| | 37 | レッスン一覧 | `list_lesson_calendars` | — | [18](../docs/18-lessonbooking.md) |
| | 38 | レッスン詳細 | `get_lesson_calendar_detail` | — | [18](../docs/18-lessonbooking.md) |
| | 39 | レッスン予約履歴 | `get_lesson_calendar_bookings` | Có (`line_name`) | [18](../docs/18-lessonbooking.md) |

Đếm: nhóm 1 = 5 · nhóm 2 = 11 · nhóm 3 = 5 · nhóm 4 = 18 · **tổng 39**. Trong đó **38 mục đọc + 1 mục gửi** (`メッセージ送信`).

### 3.3 Tool có trong docs MCP nhưng KHÔNG có mục trên màn

So [docs/](../docs/) (và danh sách tool connector L Message trên claude.ai ngày 2026-11-27) với 39 mục ở §3.2:

| Loại | Tool không có mục trên màn |
|---|---|
| **Ghi / gửi — đợt 2** (32 tool) | `create_tag` · `update_tag` · `create_friend_info_field` · `update_friend_info_field` · `create_form_survey` · `update_form_survey` · `create_broadcast` · `update_broadcast` · `create_scenario` · `update_scenario` · `create_scenario_step` · `update_scenario_step` · `create_autoreply` · `update_autoreply` · `create_text_template` · `update_text_template` · `create_image_template` · `update_image_template` · `create_location_template` · `update_location_template` · `create_form_template` · `update_form_template` · `create_group_template` · `update_group_template` · `create_folder` · `update_folder` · `create_action` · `update_action` · `create_filter` · `update_filter` · `update_welcome_message` · `update_conversation_handling_status` |
| **Đọc** | `list_bots` · `filter_friends` (trả danh sách bạn bè ⇒ **có PII**) · `get_tag_detail` · `list_folders` · `list_templates` · `get_template_detail` · `get_group_template_detail` · `list_broadcast_templates` · `list_handling_statuses` · `list_affiliates` · `list_conversions` · `list_events` · `get_welcome_message` · `get_file_params` (tiện ích upload) |

⇒ Màn **chỉ liệt kê bộ tool đọc của đợt 1 + `send_message`**. Các tool ghi đợt 2 (quản lý tag, friend info, step, template…) **không hiện để người dùng thấy / bỏ tick**. Cơ chế cấp quyền cho nhóm tool này chưa rõ — xem §5 U3.

Nhóm 3 tên có chữ 「フォルダ」 nhưng **không có mục nào về folder** (`list_folders` / `create_folder` / `update_folder` không có trên màn).

## 4. Chân màn — điều khoản & nút

| # | Thành phần | Nội dung (nguyên văn ảnh, client = Claude) |
|---|---|---|
| F1 | Đoạn điều khoản (chữ xám nhỏ) | 「L Messageは、お客様が付与した権限をClaudeと共有します。L Messageの利用規約とプライバシーポリシーをご覧ください。L Messageがお客様の権限を共有することに同意することにより、お客様はClaudeのプライバシーポリシーおよび利用規約にも同意したことになります。インストール前にClaudeの利用規約をご確認ください。」 |
| F2 | Link trong F1 | 「L Messageの利用規約」 · 「プライバシーポリシー」 · 「Claudeのプライバシーポリシー」 · 「利用規約」 (gạch chân) — chữ "Claude" thay theo tên client (suy luận) |
| F3 | Nút phụ | 「キャンセル」 — viền xám, nền trắng |
| F4 | Nút chính | 「許可する」 — nền xanh, chữ trắng |

## 5. Chưa xác định — cần dev xác nhận

| # | Câu hỏi | Vì sao chưa chốt được | Liên quan |
|---|---|---|---|
| ~~U1~~ | ~~Bỏ tick mục con có được không?~~ | **Đã chốt 2026-11-27 → R5: không bỏ tick được** | #46712 Q1-b |
| ~~U2~~ | ~~Checkbox nhóm: bỏ tick nhóm có bỏ cả mục con?~~ | Không áp dụng (R5) | — |
| U3 | **32 tool ghi đợt 2 + 14 tool đọc ở §3.3 được cấp quyền thế nào?** (A) luôn được cấp ngầm, không qua màn · (B) không gọi được với token cấp từ màn này. Vì R5 ép cấp đủ 39 mục, đây là câu **quyết định người dùng thực sự đồng ý cho AI làm gì** | Màn không có mục; NEW-351 ghi chú code "MCP server coi token không có quyền là cho phép mọi tool" | #46712 Q3 |
| ~~U4~~ | ~~Bỏ tick hết 39 mục rồi bấm 「許可する」~~ | Không áp dụng trên UI (R5). API: NEW-351 B5 `permissions=[]` ⇒ 422 | — |
| U5 | 「キャンセル」 trả gì về client (`error=access_denied` + `state`?) hay chỉ đóng / quay lại | Không có TC / spec | — |
| U6 | Ảnh hiện **tên tài khoản**, không có dòng 「リダイレクト先: <host>」 mà NEW-347 B3 kỳ vọng (`mcp_permissions.blade.php:421`) | Có thể ảnh chụp bản prd cũ, chưa có fix sprint #45229 (#45157) — hoặc dòng này nằm ngoài vùng chụp | NEW-347 |
| U7 | 「他のアカウントにログインする」: đăng xuất phiên LME hiện tại rồi quay về màn đăng nhập MCP giữ `client_id` / `redirect_uri` / `state`? | Không có TC | NEW-349 (phiên hết hạn) |
| ~~U8~~ | ~~Lần kết nối lại cùng client: màn có nhớ lựa chọn lần trước không~~ | Không áp dụng (R5 — luôn tick hết) | — |

## 6. Ghi chú cho support / test

- Danh sách 4 nhóm / 39 mục ở §3.2 **khớp nguyên văn** câu dev trả lời khách ở #46712 Q1 (Journal #158779, 2026-11-26); câu "không chọn riêng được, bắt buộc chọn all" khớp R5.
- Câu "連携されるのは運用集計データで、友だちの氏名・電話番号などの個人情報は送信されません" (thông cáo app ChatGPT, khách trích ở #46712 Q2) **không khớp** màn này: 友だち詳細 · 会話詳細 · フォーム回答… luôn được cấp và không bỏ được (R5 + cột PII §3.2).
- Muốn giới hạn phạm vi AI truy cập: **không làm được qua màn này** (R5). Cách duy nhất có trong repo là kết nối bằng **tài khoản staff** có role bị tắt tính năng — chặn theo cả tính năng, gồm cả tool đọc ([framework/mcp-rules.md](../../../framework/mcp-rules.md) MCP-RULE-02).
- Test màn này: R5 (thử bỏ tick từng mục / từng nhóm → không bỏ được) · U3 · U5 – U7; oracle quyền = claim `permissions` trong access token (decode JWT, NEW-347 B6) — phải đủ 39 mục; tool ở §3.3 gọi được hay không → theo kết quả U3.
