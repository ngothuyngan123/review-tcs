<!-- source: Sheet "Lme - Schedule 2026" tab "Fix bug all" (assign + trạng thái, đọc 2026-12-03) + MCP LME TEST STUDIO task #560 testcase_list (1.414 TC, trường screen, đọc 2026-12-03). -->

# Sprint #45229 — Màn hình / chức năng cần test theo member

**Cách lập:** mỗi ticket lấy từ cột `Assignee test` của Sheet. Màn hình gom từ trường `screen` của các TC trên Studio. TC được gắn vào ticket qua `TICKET-<id>`, `REQ-X-<id>` hoặc `#<id>` trong tiêu đề.
- **Số TC** là số TC Studio gắn đúng ticket đó. 1 TC có thể đếm ở nhiều ticket.
- **Còn mở:** chỉ ghi khi Sheet chưa ở trạng thái `Test Done` ở cả 2 cột (`Status test` · `Status test staging`), hoặc khi cột Note / bug có ghi chú.

## Tổng quan

| Member | Nhóm | Mảng chính | Ticket | TC gắn ticket |
|---|---|---|---|---|
| AnhPTN | T1 · T4 · T14 · T21 | Đăng nhập / 2FA / tài khoản · phân quyền staff & bot_id · lỗi 500 + UI chung · lỗi production sau Laravel 13 | 16 | ~210 |
| PhapBT | T2 | MCP OAuth · đăng nhập / API app mobile | 2 | 31 |
| CucDTK | T5 · T11 · T20 | Upload / tải file · Affiliate / ASP · hiệu năng webhook Univapay, LIFF, đăng ký, phân quyền | 14 | ~160 |
| LoanTT | T6 · T18 | Form trả lời (bảo mật + emoji) · hiệu năng tag / bộ lọc / rich menu / form | 10 | ~70 |
| HaoDTB | T7 · T19 | Friend list + bộ lọc + export + thông tin friend · phân tích chéo / biểu đồ / thống kê System Admin | 12 | ~130 |
| ThanhNTP | T8 · T10 (Event + Lesson) | Thanh toán & hợp đồng · Event LIFF · Lesson (CSV, preview, app) | 8 | ~125 |
| QuyenD | T9 · T10 (Salon) · T16 | Booking bảo mật + Google Calendar/Sheet · Salon khung giờ · hiệu năng đặt lịch Salon/Lesson | 18 | ~150 |
| TrangNQ | T12 · T13 · T17 | Escape trang báo cáo · Chat 1:1 / trigger / action / template · hiệu năng chat & gửi tin | 15 | ~170 |
| NganNT | T3 · T15 | Route public / debug / API nội bộ / log · exception PHP (deadlock, memory, timeout) | 9 | ~75 |

**TC chưa gắn member (301 TC):** 211 TC hồi quy chung (`REQ-REGRESSION-*`: BOOKING-PAYMENT 61 · MESSAGING 58 · FRIEND-FORM 53 · AUTH-ADMIN 39), 62 TC bug phát sinh sau (`SESSION-1832-*`, vd #46536 日次売上), 26 TC không có key, 2 TC `REQ-INTEGRATION`. Sheet không gán nhóm hồi quy này cho ai.

---

## AnhPTN — T1 · T4 · T14 · T21

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T1 | #45150 | Đăng nhập web & 2FA | Đăng nhập web (/login-v2) · 2FA · đăng nhập app LME iOS/Android · API /api/mobile/login | 28 | Không verify được AUTH-C4 · bug tester #45985, #46147 |
| T1 | #45156 | Tài khoản: đổi email, reset mật khẩu, kích hoạt | Đổi email マイページ · đặt lại mật khẩu · kích hoạt tài khoản mới | 27 | Bug tester #45986 · Redmine #46460, #46540 |
| T1 | #45163 | Session, CSRF, logout, header bảo mật | Đăng nhập / logout · session hết hạn · header bảo mật · callback liên kết Stripe, Google Calendar salon | 23 | Không verify được bug 2, 3 |
| T1 | #45167 | Login as user (impersonation) | System Admin đăng nhập thay user | 11 | — |
| T1 | #44081 | Link reset password từ app chưa tính hạn token | Link đặt lại mật khẩu gửi từ app mobile | 9 | — |
| T1 | #44098 | Màn /reset-password v3: link hết hạn khi đang mở | Màn đặt lại mật khẩu v3 (/reset-password) | 4 | — |
| T4 | #45159 | Admin: quản lý tài khoản, nhân viên & phân quyền | スタッフ管理 · 操作権限設定 (/admin/setting-role-access) · staff bị thu hồi quyền bot · System Admin | 11 | Bug tester #46269 |
| T4 | #45162 | Chat & tin nhắn: ràng chủ sở hữu | Chat nhóm / memo / media (đổi thumbnail) · memo API legacy (/admin/save_memo) · 友だち詳細 · レポートメッセージ · Affiliate 期間報酬設定 | 11 | — |
| T4 | #40979 | Thiếu kiểm tra bot_id ở rename / move / sort của thư mục | Thư mục (category) ở 8 màn: タグ管理 · 自動応答 · リッチメニュー · 画像リッチメニュー · 友だち情報管理 · コンバージョン · アクションスケジュール · テンプレート (cả sort pack). Xoá thư mục: 商品販売 V2 · イベント予約 · URL分析 · コンバージョン | 27 | — |
| T14 | #43554 | step2CheckFriend lỗi 500 khi bot không tồn tại | Thêm LINE公式アカウント (/admin/bot-add-v2) · đổi bot (/admin/change-bot-sub) · bước QR kiểm kết bạn | 5 | Không verify được · bug tester #46236 |
| T14 | #38931 | Hết bộ nhớ (doctrine) | Trang khách đặt lịch salon (LIFF) với dữ liệu lớn | 4 | Không verify được |
| T14 | #37947 | Nút không mở được tab mới | Admin home アカウント一覧 (/admin/home) · header dropdown 操作アカウント切り替え | 9 | — |
| T14 | #36612 | Nút không enable khi paste bằng chuột | Đăng nhập · đăng ký (email) · gửi mail reset mật khẩu · thêm bot (Channel) · 契約情報・解約 | 10 | — |
| T14 | #41219 | CSV QR landing không có data | QRコードアクション: danh sách (/basic/landing) tải CSV · データ詳細 | 5 | — |
| T14 | #37956 | path_intro bị lưu sai | Đăng ký user — nguồn path_intro (query / cookie / link mail) | 5 | Không verify được · bug tester #46374, #46368 |
| T21 | #45230 | Lỗi production sau Laravel 13 / PHP 8.5 (B1–B11) | Cổng affiliater · callback OAuth Google Sheet (QR / form / lesson…) · job nền: univapay check_status_webhook, RecoverBotsFlagGetOldFriend, landing:insert_google_sheet, Google salon · URL rút gọn /l, /s · rich menu alias · .htaccess chặn thư mục rác | 22 | Không verify được |

## PhapBT — T2

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T2 | #45157 | MCP OAuth | Màn uỷ quyền MCP (/mcp/oauth/*) · API token / refresh / register (/api/mcp/oauth/*) · gọi tool MCP bằng token OAuth | 19 | **Reject** — chưa làm 2FA trên MCP & mobile |
| T2 | #45152 | Mobile app: login, JWT, API mobile | API mobile đăng nhập & JWT (/api/mobile/*) · đăng nhập app LME iOS/Android · MCP gọi tool | 12 | Staging: Test logic round 1 · còn 2 bug (màn 2FA hiện khi login MCP…) |

## CucDTK — T5 · T11 · T20

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T5 | #45164 | Upload & tải file | Form trả lời trang khách (LIFF) + API upload · Chat 1:1 gửi media · 友だち情報 mục ảnh/PDF · マイページ ảnh đại diện · CSV管理 「インポート」 · 画像リッチメニュー / tạo ảnh rich menu · 回答後の設定 · Template V2 media · メディア | 50 | — |
| T5 | #44620 | Link media friend upload form đang công khai | Link file 友だち情報 (/redirect/friend-file) · form khách (LIFF) · 回答後の設定 · form liên kết Google スプレッドシート · tải file chat / ảnh info | 10 | Cột Code: Reject |
| T11 | #45165 | Affiliate / ASP (bảo mật) | ASP管理 tab 共通設定 (/admin/affiliate-management) · cổng affiliater (利用規約, TOP) · エルメ紹介プログラム (/admin/manage-affiliate-reward) · 紹介リンク・成約状況 | 11 | — |
| T11 | #43559 | Không tạo thông báo đăng ký affiliate (bot_id null) | Thông báo đăng ký affiliater · push app LME iOS/Android | 7 | Staging: Test logic round 1 · bug staging #47045 |
| T11 | #44673 | Hoa hồng event booking hiển thị là Form | ASP管理 成約状況 (danh sách, CSV) | 2 | **Reject** — không phải bug |
| T11 | #44685 | Nút ページプレビュー không phản ứng | ASP管理 条件設定 → ページプレビュー (bot gốc / bot staff) | 7 | Code đã revert |
| T11 | #44757 | Đứng ở bot staff đăng ký affiliate báo không có quyền | エルメ紹介者 情報登録 · lối vào 「紹介者登録」 | 8 | — |
| T11 | #44898 | Nút Back ra 404 | ASP管理: nút 戻る ở 5 tab (条件設定 · 案件設定 · chi tiết affiliater · soạn email…) · thao tác của staff bot được mời | 17 | — |
| T20 | #42838 | Webhook Univapay chậm 311s | Webhook Univapay hợp đồng LME · 契約情報・領収書 · 契約詳細 (決済失敗) | 10 | — |
| T20 | #41309 | /liff-access chậm 159s | LIFF access QR landing gửi action · 外部通知 · form V3 khách nộp | 11 | Code đã revert |
| T20 | #41625 | /register_v2 chậm 95s | Đăng ký tài khoản — mail gửi sau response · luồng đăng ký đầy đủ | 6 | — |
| T20 | #43194 | get-setting-role-access chậm | スタッフ管理 → 操作権限設定 | 7 | — |
| T20 | #44641 | get-metadata-url-all chậm | Template V2 tin văn bản (URL表示期限・アクション設定) · Quick Test · Chat 1:1 multi action / gửi template | 8 | Cột Code: Reject |
| T20 | #41152 | point-settings get-data-contract chậm | 契約情報・領収書 (/basic/point-settings) · 契約詳細 | 6 | — |

## LoanTT — T6 · T18

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T6 | #45155 | Form trả lời: XSS / SQLi | 回答一覧 · 回答データ詳細 · xuất CSV câu trả lời · trang 回答状況 của bạn bè · 友だち詳細 tab form · trang khách điền form (LIFF) | 16 | Bug — tái hiện step form 253425 |
| T6 | #43566 | Upload ảnh form LIFF lỗi admin_id | Trang khách điền form (LIFF) upload ảnh · màn chỉnh sửa form upload ảnh | 3 | — |
| T6 | #43558 | Lỗi collation khi có emoji | Lưu dữ liệu có emoji: マイページ · form (回答一覧 / 編集 / CSV / LIFF) · 友だちリスト bộ lọc · Chat 1:1 · salon LIFF · メディア PDF · 一斉配信 bộ lọc | 22 | **Reject** — không phải bug |
| T18 | #43380 | Mở màn sửa form chậm | フォーム編集 (/basic/form-answer/edit/{id}) | 4 | Không verify được |
| T18 | #42862 | save-tag chậm | タグ管理 sửa tag | 3 | Không verify được |
| T18 | #41554 | get-list-group-tag chậm | チャット管理 絞り込み (thư mục / tag) · action hiển thị bộ lọc đã lưu | 5 | Không verify được |
| T18 | #41516 | Thêm tag trong modal action chậm | Modal アクション → タグ新規追加 | 3 | Không verify được |
| T18 | #41711 | Đếm số người bộ lọc broadcast chậm | 一斉配信 bộ lọc → 再計算 số người | 4 | Không verify được |
| T18 | #42534 | Filter friend rich menu chậm | Rich menu → thiết lập hiển thị & 実行友だち | 3 | Không verify được |
| T18 | #42533 | Copy form chậm | フォーム一覧 → コピー · khách trả lời form copy (LIFF) | 5 | Code đã revert · không verify được |

## HaoDTB — T7 · T19

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T7 | #45151 | Bộ lọc friend (filter engine) & export CSV | 友だちリスト 絞込み · 友だち一括アクション · 一斉配信 bộ lọc · rich menu bộ lọc · CSV管理 xuất theo bộ lọc · API /api/affilate/* | 18 | SQLI-L3 tái hiện được (search % và _) |
| T7 | #45160 | Danh sách friend & My page friend | Panel phải 「友だち情報」 ở Chat 1:1 / 友だち詳細 (lưu cài đặt hiển thị) · 友だちリスト | 15 | AC-C9 tái hiện được qua Postman |
| T7 | #41783 | Xoá / export CSV check all vượt max input vars | 友だち情報管理 → 回答人数 → 情報一覧 (xoá, export CSV) | 16 | Tái hiện được → bug |
| T7 | #37991 | Tag bị limit chưa ghi lịch sử (spec đã chốt) | 友だち詳細 タグ履歴 · gắn tag từ: Chat 1:1 right bar, 一括アクション, form, QR, broadcast, scenario, schedule, app LME | 20 | Tái hiện được → bug |
| T7 | #44842 | 国内住所: không sửa được 5 trường mặc định | 友だち情報管理 — thiết lập trường mặc định | 11 | Tái hiện được → bug |
| T19 | #41502 | Kết quả cross analysis chậm | クロス分析 → 分析リスト (/basic/cross-analysis/result-cross/{id}) · 編集 → リストを表示 | 6 | Không verify được |
| T19 | #41505 | getDataCrossReset chậm | クロス分析 → 分析リスト | 3 | Không verify được |
| T19 | #41515 | initDataCross chậm | クロス分析（編集） | 3 | Không verify được |
| T19 | #41761 | initAnalysis chậm | クロス分析 → 分析リスト | 4 | Không verify được |
| T19 | #41506 | Biểu đồ overview chậm | 友だち数推移グラフ (/basic/overview/chart) | 19 | Không verify được |
| T19 | #41710 | Thống kê daily standard / pro chậm | System Admin → 日次売上 (/admin/management_daily_sales) | 10 | Không verify được · STG chỉ check màn bình thường |
| T19 | #41509 | payment-daily statistic chậm | System Admin → 売上データ → 当日決済 (/admin/payment-daily) | 6 | Không verify được |

## ThanhNTP — T8 · T10 Event · T10 Lesson

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T8 | #45158 | Thanh toán & hợp đồng (bảo mật) | Webhook Univapay hợp đồng LME + store (/mobile/univapay-callback-payment) · 返金管理 / 年次決済 (System Admin) · huỷ chuyển khoản / đổi thẻ · 決済連携 Stripe (/basic/list-items) · 契約情報・領収書 | 38 | Không verify được · còn TC bổ sung sau revert chưa test |
| T8 | #41127 | Bỏ sót trạng thái chờ chuyển khoản GIA HẠN (spec đã chốt) | お支払い期間の変更 · 契約詳細 khi đang chờ chuyển khoản · メインカード情報の変更 · webhook Univapay · lệnh recover sau huỷ chuyển khoản | 20 | Status: Done testcase · STG 1 bug |
| T8 | #44580 | Mua slot mới lưu sai lịch sử | マイページ 操作履歴 (/admin/my-page) | 5 | — |
| T10 Event | #43567 | LIFF đặt event lỗi JS, user không đặt được | LIFF イベント予約 (booking_event_day) | 11 | Staging: Test logic round 1 · STG 1 bug |
| T10 Event | #44689 | Course không có booking vẫn hiện 1 | App LME event — API get-list-slot-by-event | 4 | Status test (cột Q) trống · chưa tái hiện được |
| T10 Lesson | #44897 | Nhập CSV khung bài học / ca salon (Shift_JIS, ♪, thiếu cột) | CSV管理: Lesson nhập 受付枠 · Salon nhập ca nhân viên | 7 | — |
| T10 Lesson | #41698 | Action ở màn Preview hiển thị sai | 友だち詳細 tab サロン・面談予約 / レッスン予約 → プレビュー action · Lesson 予約カレンダー | 34 | Staging: Test logic round 1 · STG 2 bug (local pass, chưa release stg) |
| T10 Lesson | #42825 | API lesson theo tab chậm | App LME Lesson tab 新規予約 / 本日 | 6 | Không verify được |

## QuyenD — T9 · T10 Salon · T16

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T9 | #45154 | Booking / Calendar (bảo mật) | OAuth Google Calendar salon · LIFF Salon / Lesson (token, ngoài LINE app) · booking đã xoá không đổi staff · Event public chống IDOR (huỷ / đổi / cập nhật) · API get-ucode + 商品販売 LIFF · app salon đổi nhân viên · thanh toán Univapay khi đặt lịch | 41 | Code đã revert · không verify được |
| T9 | #43556 | Không gia hạn watch channel Google Calendar | Job gia hạn watch Google Calendar salon · liên kết Google Calendar | 12 | Không verify được |
| T9 | #43557 | Google Sheet không cập nhật trạng thái booking | Salon admin chi tiết booking (đổi trạng thái) → Google Sheet · LIFF lịch sử & huỷ | 11 | Bug |
| T9 | #43565 | (cùng lỗi #43557) | Như #43557 | 7 | Bug |
| T10 Salon | #41706 | 6 lệch ở luồng khung đặt lịch | Salon trang khách đặt lịch (LIFF) · 予約カレンダー 日/週/月 · API khung giờ | 20 | **Reject** — không tái hiện, Dev xác nhận đã fix |
| T10 Salon | #44795 | Chưa tới 受付開始 lại báo đã quá hạn | Salon admin 予約カレンダー 週 / 月 · API app get-detail-list-calendar | 5 | Bug |
| T10 Salon | #40822 | Nhiều data thì loading tuần / tháng không quay | Salon trang khách đặt lịch (LIFF) tuần / tháng | 4 | Bug |
| T16 | #41712 | Tạo order salon chậm 151s | Salon LIFF đặt lịch (create-order) | 4 | Không verify được |
| T16 | #41345 | Lấy khung giờ salon chậm | Salon LIFF + API get-list-time-booking | 10 | Không verify được |
| T16 | #41469 | Xoá đồng bộ Google chậm 464s | Salon admin Googleカレンダー連携 · job xoá event Google | 6 | Không verify được |
| T16 | #42535 | Xoá staff chậm | Salon admin コース・スタッフ → xoá nhân viên nhiều booking | 4 | Không verify được |
| T16 | #42270 | Huỷ booking chậm | Lesson LIFF lịch sử & huỷ | 3 | Không verify được |
| T16 | #41491 | check-booking-cancel course chậm | Salon admin コース作成・編集 · Lesson xoá khoá học | 6 | Không verify được |
| T16 | #41755 | API thông báo salon chậm | App LME thông báo đặt lịch salon / lesson (get-detail-notify-*) | 3 | Không verify được |
| T16 | #42595 | Xoá course menu chậm | Salon admin コース・スタッフ → xoá course menu nhiều booking | 4 | Không verify được |
| T16 | #44642 | App tạo booking salon chậm | App LME salon tạo booking | 3 | Không verify được |
| T16 | #41524 | Huỷ booking salon (mobile) chậm | Salon LIFF lịch sử & huỷ | 3 | Không verify được |
| T16 | #41504 | booking-staff chậm | Salon admin 予約カレンダー 日表示 · Googleカレンダー連携 · migration index | 6 | Không verify được |

## TrangNQ — T12 · T13 · T17

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T12 | #45168 | Trang báo cáo (Site script / Conversion / Cross analysis) | コンバージョン 「反応友だち一覧」 (/basic/conversion/visited/{id}) · クロス分析 danh sách friend của ô | 3 | Bug |
| T12 | #45169 | Escape dữ liệu operator trong Blade/JS | Form 回答後の設定 · テンプレート · 自動応答 · 配信エラー · Event LIFF + preview · リマインド配信 · コンバージョン · thêm / sửa bot · soạn broadcast / scenario | 23 | XSS-M4 bug · M2, M3, L1, L2 không tái hiện được |
| T17 | #41236 | Talk list v2 chậm 300s | チャット管理 (/basic/talk-list) 一覧 / 次へ · migration index | 9 | Không verify được |
| T17 | #41656 | Tải file chat chậm | Chat 1:1 tải file · QRコードアクション / 友だち追加時設定 tải ảnh QR | 8 | Không verify được |
| T17 | #42269 | Lưu template v2 chậm | Template V2 パネル・ボタン · イメージマップ | 6 | Không verify được |
| T17 | #42532 | send-template-v2 chậm | Chat 1:1 gửi template · Template V2 テスト送信 · 一斉配信 テスト送信 | 5 | Không verify được |
| T17 | #42863 | Lưu auto reply chậm | 自動応答 作成・編集 (/basic/reply) · app LME save-autoreply | 5 | Không verify được |
| T13 | #33315 | Action kết bạn có text riêng chưa gắn trigger ở chat 1:1 | Chat 1:1 web + app LME (iOS/Android) · 友だち追加時設定 · lịch sử kết bạn · チャット管理 · xuất CSV chat | 27 | Status test: Test logic round 1 · bug |
| T13 | #41126 | Lưu tag thất bại im lặng (mất mạng / hết phiên) | Chat 1:1 modal アクション → タグ新規追加 · 友だち追加時設定 modal アクション | 9 | Bug |
| T13 | #43555 | saveAction lỗi "filters" | Lưu action (/ajax/action/save, /api/save-action) · 友だち追加時設定 | 6 | Bug |
| T13 | #44617 | Tick 返信を含める không hiện list talk | チャット管理 (/basic/talk-list) | 6 | Bug |
| T13 | #44649 | Reply tin: avatar tin gốc sai | Chat 1:1 web + app LME — khung reply / trích dẫn | 27 | Staging: Re-test fix bug round 1 · STG còn 1 bug bên app |
| T13 | #45174 | Detail trigger send all không hiện tooltip | Chat 1:1 · 一斉配信 modal xem trước tin · 配信エラー / テスト送信 | 3 | Bug |
| T13 | #41192 | Send test audio lỗi request body | Template V2 テスト送信 audio · lệnh template:recover-audio-duration · Chat 1:1 | 9 | Bug |
| T13 | #42241 | Gửi tin lỗi trả 502 | Chat 1:1 web + app LME · テスト送信 (一斉配信 / リマインド / template / form) · talk list gửi tin | 26 | Status test: Re-test fix bug round 1 |

*T13 còn 25 TC chỉ gắn nhóm (không gắn ticket): chủ yếu Chat nhóm / memo / media và Chat 1:1.*

## NganNT — T3 · T15

| Nhóm | Ticket | Nội dung fix | Màn hình / chức năng cần test | TC | Còn mở |
|---|---|---|---|---|---|
| T15 | #45186 | Undefined index filterFriendOrAnd | Chat 1:1 — danh sách bạn (GET /basic/chat/get-friends) | 4 | Status test: Re-test fix bug round 1 |
| T15 | #42266 | Deadlock | MCP OAuth cấp / làm mới token · đặt lại mật khẩu (link mail) | 8 | Status test (cột Q) trống · lên staging check MCP |
| T15 | #41718 | Packets out of order | 友だちリスト ブロック (/basic/friendlist/block) · lệnh recover payment Univapay | 4 | Status test (cột Q) trống · dev không có proxysql |
| T15 | #41717 | Quá thời gian thực thi | Salon trang khách đặt lịch (LIFF) + API khung giờ | 3 | Status test: Test logic round 1 |
| T15 | #41529 | Hết bộ nhớ | API khung giờ salon (get-list-time-booking) | 3 | Status test: Test logic round 1 |
| T3 | #45153 | Route public / debug / thiếu middleware | Route /ajax quản trị bắt đăng nhập · trang public phía LINE user (LIFF, form, affiliate, booking) · 友だち詳細 & bộ lọc 友だちリスト / 一斉配信 · route debug đã xoá · staff bị thu hồi quyền · アカウント一覧 · 販売管理 | 38 | Code đã revert · Status test: Test logic round 1 |
| T3 | #45161 | API nội bộ (KEY_CERTIFICATION_API) | API nội bộ do job gọi · /api/upload_image_common · /ajax/check-file-exist · gửi tin Chat 1:1 (hồi quy) | 7 | — |
| T3 | #45166 | Log & secret | laravel.log không lộ token / mật khẩu · job Google Calendar salon · .htaccess | 8 | — |
| T3 | #43708 | /error/logs mở công khai | Route log-viewer / debug đã xoá | 2 | **Reject** — đã fix trước đó |
