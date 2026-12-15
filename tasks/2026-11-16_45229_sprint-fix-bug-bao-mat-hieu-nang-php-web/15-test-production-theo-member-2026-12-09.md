<!-- source: Sheet "Lme - Schedule 2026" tab "Fix bug all" đọc 2026-12-09 (assign, Status test / staging / production, cột D "Cross check main tính năng") + 12-man-hinh-test-theo-member-2026-12-03.md (màn hình theo ticket, gom từ Studio task #560). -->

# 15 — Sprint #45229: thứ tự test trên production theo member (release 09/12/2026)

## 1. Cách xếp thứ tự

Mỗi member test từ trên xuống theo cột `#`. Thứ tự nhóm:

| Thứ tự | Nhóm | Gồm |
|---|---|---|
| 1 | **① LINE friend** | Bạn bè thao tác hoặc nhìn thấy trực tiếp: LIFF, form trang khách, đặt lịch, nhận tin, link rút gọn, rich menu, mua hàng. Cổng affiliater và landing affiliate (người ngoài, không phải admin) xếp cuối nhóm này. |
| 2 | **② User admin** | Xếp theo hạng tần suất dùng U1 → U13 (bảng 1.1). |
| 3 | **③ Super admin** | Màn System Admin. |
| 4 | **④ Job nền / hạ tầng** | Không có màn hình. Kiểm sau khi job chạy, cần Dev xem log. |

### 1.1. Hạng tần suất dùng của user admin

⚠️ Tôi xếp theo hiểu biết nghiệp vụ, **không có số liệu usage**. Leader sửa nếu thấy khác.

| Hạng | Tính năng | Lý do |
|---|---|---|
| U1 | Đăng nhập web · 2FA · chọn / đổi bot (アカウント一覧, header) | Cửa vào của mọi phiên làm việc |
| U2 | Chat 1:1 · チャット管理 · チャット設定 · app LME (chat, thông báo, đặt lịch trên app) | Trả lời bạn bè hằng ngày |
| U3 | 友だちリスト · 友だち詳細 | Tra cứu bạn bè, gắn tag hằng ngày |
| U4 | 一斉配信 · テンプレート · テスト送信 | Gửi tin vài lần mỗi tuần |
| U5 | タグ管理 · modal アクション | Đi kèm gửi tin và kịch bản |
| U6 | Salon / Lesson / Event phía admin | Hằng ngày với bot dùng đặt lịch |
| U7 | 回答フォーム (sửa form, 回答一覧, CSV) | Xem câu trả lời thường xuyên |
| U8 | ステップ配信 · 自動応答 · リッチメニュー · 友だち追加時設定 · リマインド配信 | Thiết lập, sửa theo đợt |
| U9 | 友だち情報管理 · QRコードアクション · アクションスケジュール · コンバージョン | Thiết lập, ít sửa |
| U10 | CSV管理 · クロス分析 · 友だち数推移グラフ · 配信エラー | Phân tích, nhập / xuất theo đợt |
| U11 | マイページ · đặt lại mật khẩu · スタッフ管理 / 操作権限 · thư mục · 通知設定 · メディア | Thiết lập tài khoản, ít đổi |
| U12 | 契約情報・領収書 · 契約詳細 · đổi thẻ / chuyển khoản · 決済連携 · 販売管理 | Tháng / năm 1 lần, nhưng dính tiền |
| U13 | Đăng ký tài khoản mới · thêm bot · ASP管理 · エルメ紹介プログラム · MCP | Mỗi người dùng 1 lần, hoặc ít bot dùng |

## 2. Lưu ý khi test trên production

| Lưu ý | Chi tiết |
|---|---|
| Chỉ ghi dữ liệu trên bot test nội bộ | Bot khách: chỉ mở xem. Không lưu, gửi, xoá, huỷ hợp đồng. |
| Không chạy lại case tấn công | SQLi, XSS, IDOR, rate limit, token giả đã test ở staging. Trên prd chỉ kiểm luồng đúng vẫn chạy và **không bị chặn nhầm**. |
| Ticket hiệu năng | Staging hầu hết "không verify được". Prd mới có dữ liệu thật: mở màn ở bot nhiều dữ liệu, chỉ thao tác xem, ghi thời gian phản hồi. |
| RULE-08 | Media, domain / link rút gọn, job nền, bill tiền phải kiểm trên prd. Không lấy kết quả staging thay. |
| Ghi kết quả | Cột "Status test production" (cột S) của Sheet "Fix bug all". Hôm nay cột này còn trống. |

## 3. Không cần test trên prd

Sheet để **Reject ở cả 3 cột** (test · staging · production):

| Ticket | Member | Lý do theo Sheet |
|---|---|---|
| T2 #45232 → #45157 MCP OAuth | PhapBT | Chưa cần làm 2FA trên MCP và mobile |
| T11 #45241 → #44673 Hoa hồng event hiện là Form | CucDTK | Không phải bug, Dev xác nhận đã fix |
| T6 #45236 → #43558 Collation emoji | LoanTT | Không phải bug, Dev xác nhận đã fix |
| T10 #45240 → #41706 6 lệch khung đặt lịch Salon | QuyenD | Không tái hiện được nữa |
| T3 #45233 → #43708 /error/logs công khai | NganNT | Đã fix trước đó |

Ticket có **phần đổi spec đã revert** (phần còn lại vẫn release, expected theo hành vi cũ): #45154 · #41309 · #44685 · #42533 (cột Code ghi "Đã revert") · #44620 · #44641 (cột Code ghi "Reject").

## 4. Tổng quan

| Member | Task con | ① LINE friend | ② User admin | ③ Super admin | ④ Job / hạ tầng |
|---|---|---|---|---|---|
| AnhPTN | T1 · T4 · T14 · T21 | 4 | 16 | 2 | 2 |
| PhapBT | T2 | 0 | 3 | 0 | 1 |
| CucDTK | T5 · T11 · T20 | 6 | 18 | 0 | 1 |
| LoanTT | T6 · T18 | 4 | 10 | 0 | 0 |
| HaoDTB | T7 · T19 | 1 | 12 | 2 | 0 |
| ThanhNTP | T8 · T10 Event · T10 Lesson | 3 | 10 | 1 | 1 |
| QuyenD | T9 · T10 Salon · T16 | 8 | 8 | 0 | 1 |
| TrangNQ | T12 · T13 · T17 | 4 | 16 | 0 | 1 |
| NganNT | T3 · T15 | 3 | 8 | 0 | 3 |

Số trong bảng = số dòng tính năng của member, kể cả dòng trùng với member khác (mục 6).

---

## 5. Danh sách theo member

Cột **Ticket** ghi `T<n> #<ticket gốc>`; task con Redmine của T<n> là #4523<n>… (T1 = #45231 … T21 = #45251). "Hồi quy" = mảng ở cột D "Cross check main tính năng" của Sheet, không gắn ticket.

### 5.1. AnhPTN — T1 · T4 · T14 · T21

Hồi quy: đăng ký / login / reset pass (web + app) · danh sách bot · マイページ · スタッフ管理 · thêm bot.

**Thứ tự task:** T21 #45230 → T14 #38931 → T1 #45150 → T1 #45163 → T14 #37947 → T4 #45162 → T14 #41219 → T4 #40979 → T1 #45156 → T1 #44081 → T1 #44098 → T4 #45159 → T14 #36612 → T14 #37956 → T14 #43554 → T1 #45167

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ① | Rich menu dùng alias: bạn bè bấm chuyển tab rich menu trên LINE | T21 #45230 | |
| 2 | ① | Link rút gọn /l, /s trong tin: bạn bè bấm thì mở đúng trang đích | T21 #45230 | RULE-08 domain. Trùng CucDTK, đề xuất CucDTK làm |
| 3 | ① | Salon trang khách đặt lịch (LIFF) ở bot nhiều booking: mở được, đặt được | T14 #38931 | Staging không verify được lỗi hết bộ nhớ. Trùng QuyenD, đề xuất QuyenD làm |
| 4 | ① | Cổng affiliater: mở TOP, đăng nhập không lỗi 500 | T21 #45230 | Người ngoài, không phải LINE friend |
| 5 | ② U1 | Đăng nhập web (/login-v2) + 2FA + logout | T1 #45150 · #45163 | |
| 6 | ② U1 | Lưu ở 1 màn bất kỳ sau khi đăng nhập: không báo lỗi CSRF / hết phiên | T1 #45163 | Lỗi CSRF làm hỏng mọi thao tác lưu |
| 7 | ② U1 | アカウント一覧 (/admin/home) + header 操作アカウント切り替え: đổi bot, mở tab mới | T14 #37947 | |
| 8 | ② U2 | Đăng nhập app LME iOS / Android | T1 #45150 | |
| 9 | ② U2 | Chat nhóm · memo · gửi media đổi thumbnail | T4 #45162 | |
| 10 | ② U3 | 友だち詳細 · レポートメッセージ | T4 #45162 | |
| 11 | ② U9 | QRコードアクション: tải CSV ở danh sách (/basic/landing), データ詳細 | T14 #41219 | |
| 12 | ② U11 | Thư mục: đổi tên / di chuyển / sắp xếp ở 8 màn (タグ管理 · 自動応答 · リッチメニュー · 画像リッチメニュー · 友だち情報管理 · コンバージョン · アクションスケジュール · テンプレート) | T4 #40979 | ThanhNTP làm phần tạo / xoá thư mục |
| 13 | ② U11 | Xoá thư mục ở 商品販売 V2 · イベント予約 · URL分析 · コンバージョン | T4 #40979 | Chỉ trên bot test |
| 14 | ② U11 | Đặt lại mật khẩu: web, link gửi từ app, màn v3 (/reset-password) | T1 #45156 · #44081 · #44098 | NganNT #42266 cũng chạm, đề xuất AnhPTN làm |
| 15 | ② U11 | マイページ: đổi email | T1 #45156 | |
| 16 | ② U11 | スタッフ管理 · 操作権限設定 · staff bị thu hồi quyền bot thì không vào được bot | T4 #45159 | |
| 17 | ② U12 | 契約情報・解約: dán bằng chuột thì nút bật | T14 #36612 | Chỉ kiểm nút bật, **không bấm huỷ hợp đồng** |
| 18 | ② U13 | Đăng ký tài khoản mới: dán bằng chuột thì nút bật, path_intro đúng nguồn, kích hoạt tài khoản | T14 #36612 · #37956 · T1 #45156 | Trùng CucDTK #41625, đề xuất AnhPTN làm |
| 19 | ② U13 | Thêm bot (/admin/bot-add-v2) · đổi bot (/admin/change-bot-sub) · bước QR kiểm kết bạn | T14 #43554 · #36612 | |
| 20 | ② U13 | Liên kết Google Sheet (QR / form / lesson): callback OAuth thành công | T21 #45230 | |
| 21 | ③ | System Admin: đăng nhập thay user (login as user) | T1 #45167 | |
| 22 | ③ | System Admin: quản lý tài khoản | T4 #45159 | |
| 23 | ④ | Job: univapay check_status_webhook · RecoverBotsFlagGetOldFriend · landing:insert_google_sheet · Google salon | T21 #45230 | Dev xem log sau khi job chạy |
| 24 | ④ | .htaccess chặn thư mục rác | T21 #45230 | |

### 5.2. PhapBT — T2

Hồi quy: MCP · liên kết / phân quyền staff.

**Thứ tự task:** T2 #45152. (#45157 Reject, bỏ.)

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ② U2 | App LME iOS / Android: đăng nhập, mở chat, nhận thông báo (API mobile + JWT) | T2 #45152 | |
| 2 | ② U11 | Staff đăng nhập app / MCP chỉ thấy bot được cấp quyền | T2 #45152 · hồi quy | |
| 3 | ② U13 | MCP: kết nối, đăng nhập (không hiện màn 2FA), gọi 1 tool đọc + 1 tool ghi trên bot test | T2 #45152 · hồi quy | Sheet: staging còn bug màn 2FA khi login MCP. NganNT #42266 cũng chạm, đề xuất PhapBT làm |
| 4 | ④ | Route /admin/setting (màn cũ アカウント設定) đã tắt | T2 #45152 | Sheet: staging chưa tắt, đã báo Dev |

### 5.3. CucDTK — T5 · T11 · T20

Hồi quy: upload file ở mọi màn (admin + LINE friend) · liên kết Univapay / Stripe · link rút gọn · ASP · hoa hồng affiliate · クロス分析 · đổi bot.

**Thứ tự task:** T5 #45164 → T5 #44620 → T20 #41309 → T20 #44641 → T11 #45165 → T20 #43194 → T20 #41152 → T20 #41625 → T11 #44685 → T11 #44898 → T11 #44757 → T11 #43559 → T20 #42838

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ① | Form trang khách (LIFF): bạn bè upload ảnh / file khi trả lời; ảnh JPEG đúng hướng, đúng tỷ lệ | T5 #45164 · #44620 | RULE-08 media |
| 2 | ① | QR (/liff-access): bạn bè quét QR thì action chạy, 外部通知 gửi đi | T20 #41309 | Phần đổi spec đã revert. Trùng QuyenD, đề xuất CucDTK làm |
| 3 | ① | Form V3: bạn bè nộp câu trả lời | T20 #41309 | |
| 4 | ① | Rich menu / 画像リッチメニュー: ảnh vừa upload hiển thị đúng trên LINE | T5 #45164 · hồi quy | RULE-08 media |
| 5 | ① | Link rút gọn trong tin: bạn bè bấm thì mở đúng đích | Hồi quy | RULE-08 domain. Gộp luôn phần /l, /s của AnhPTN |
| 6 | ① | Cổng affiliater: 利用規約, TOP | T11 #45165 | Người ngoài |
| 7 | ② U1 | Đổi bot | Hồi quy | Trùng AnhPTN, đề xuất AnhPTN làm |
| 8 | ② U2 | Chat 1:1: gửi media, tải file | T5 #45164 | |
| 9 | ② U2 | Chat 1:1: multi action, gửi template có URL | T20 #44641 | |
| 10 | ② U3 | 友だち情報 mục 画像 / PDF: upload, mở link file (/redirect/friend-file) khi đã đăng nhập | T5 #45164 · #44620 | |
| 11 | ② U4 | テンプレート V2: ảnh / video / audio / button | T5 #45164 | RULE-08 media |
| 12 | ② U4 | テンプレート V2 tin văn bản có URL (URL表示期限, アクション設定) · Quick Test | T20 #44641 | Phần đổi spec đã revert |
| 13 | ② U7 | 回答後の設定 (form): lưu được | T5 #44620 · #45164 | |
| 14 | ② U8 | リッチメニュー / 画像リッチメニュー: upload ảnh, mở lại màn sửa thấy ảnh | T5 #45164 | |
| 15 | ② U10 | CSV管理 「インポート」: file hợp lệ, file lớn | T5 #45164 | RULE-08 media |
| 16 | ② U10 | クロス分析 | Hồi quy | Trùng HaoDTB, đề xuất HaoDTB làm |
| 17 | ② U11 | マイページ ảnh đại diện · メディア · popup | T5 #45164 | |
| 18 | ② U11 | スタッフ管理 → 操作権限設定: mở nhanh | T20 #43194 | Hiệu năng |
| 19 | ② U12 | 契約情報・領収書 (/basic/point-settings) · 契約詳細: danh sách hợp đồng, số tiền, ngày kết nối, 決済失敗 | T20 #41152 · #42838 | Hiệu năng + bill tiền. Trùng ThanhNTP, đề xuất ThanhNTP làm |
| 20 | ② U13 | Đăng ký tài khoản (/register_v2): mail kích hoạt tới | T20 #41625 | Trùng AnhPTN, đề xuất AnhPTN làm |
| 21 | ② U13 | ASP管理: 共通設定 · 条件設定 → ページプレビュー · nút 戻る ở 5 tab · 成約状況 | T11 #45165 · #44685 · #44898 | #44685 phần đổi spec đã revert |
| 22 | ② U13 | エルメ紹介プログラム (/admin/manage-affiliate-reward) · 紹介リンク・成約状況 | T11 #45165 | |
| 23 | ② U13 | Đăng ký エルメ紹介者 khi đang đứng ở bot staff | T11 #44757 | |
| 24 | ② U13 | Thông báo đăng ký affiliater: hiện ở thông báo + push app LME | T11 #43559 | Sheet: staging còn bug #47045 |
| 25 | ④ | Webhook Univapay hợp đồng LME | T20 #42838 | RULE-08 bill tiền. Trùng ThanhNTP, đề xuất ThanhNTP làm |

### 5.4. LoanTT — T6 · T18

Hồi quy: タグ管理 · フォーム · modal bộ lọc · 一斉配信.

**Thứ tự task:** T6 #45155 → T6 #43566 → T18 #42533 → T18 #41554 → T18 #41711 → T18 #42862 → T18 #41516 → T18 #43380 → T18 #42534

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ① | Form trang khách (LIFF): điền và gửi câu trả lời, upload ảnh | T6 #45155 · #43566 | RULE-08 media |
| 2 | ① | Trang 回答状況 của bạn bè (xem lại câu trả lời) | T6 #45155 | |
| 3 | ① | Bạn bè trả lời form vừa copy | T18 #42533 | Phần đổi spec đã revert |
| 4 | ① | Bạn bè nhận 一斉配信 đúng theo bộ lọc | Hồi quy | |
| 5 | ② U2 | チャット管理 絞り込み theo thư mục / tag; action hiển thị bộ lọc đã lưu | T18 #41554 | Hiệu năng |
| 6 | ② U3 | Modal bộ lọc ở 友だちリスト | Hồi quy | Trùng HaoDTB, đề xuất HaoDTB làm |
| 7 | ② U3 | 友だち詳細 tab form | T6 #45155 | |
| 8 | ② U4 | 一斉配信: bộ lọc → 再計算 số người | T18 #41711 | Hiệu năng. HaoDTB, NganNT cũng chạm, đề xuất LoanTT làm |
| 9 | ② U5 | タグ管理: tạo / sửa tag | T18 #42862 | Hiệu năng |
| 10 | ② U5 | Modal アクション → タグ新規追加 | T18 #41516 | Hiệu năng |
| 11 | ② U7 | フォーム編集 (/basic/form-answer/edit/{id}): mở nhanh | T18 #43380 | Hiệu năng |
| 12 | ② U7 | 回答一覧 · 回答データ詳細 · xuất CSV câu trả lời | T6 #45155 | |
| 13 | ② U7 | フォーム一覧 → コピー | T18 #42533 | |
| 14 | ② U8 | リッチメニュー → 表示設定 & 実行友だち (bộ lọc) | T18 #42534 | Hiệu năng. HaoDTB cũng chạm, đề xuất LoanTT làm |

### 5.5. HaoDTB — T7 · T19

Hồi quy: 友だち詳細 (web + app) · 友だち情報管理 · 友だちリスト · 通知設定 · CSV管理.

**Thứ tự task:** T7 #45151 → T7 #45160 → T7 #37991 → T7 #41783 → T7 #44842 → T19 #41502 · #41505 · #41515 · #41761 → T19 #41506 → T19 #41710 → T19 #41509

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ① | Landing affiliate gọi API /api/affilate/*: trả về danh sách, không báo `result=error` | T7 #45151 | Người ngoài. Staging 04/12 fail, bug #47292 |
| 2 | ② U2 | Chat 1:1 panel phải 「友だち情報」: lưu cài đặt hiển thị | T7 #45160 | |
| 3 | ② U2 | App LME: 友だち詳細 | Hồi quy | |
| 4 | ② U3 | 友だちリスト: 絞込み, tìm từ khoá (có ký tự % và _), 一括アクション | T7 #45151 · #45160 | Staging: tìm có % và _ ra sai |
| 5 | ② U3 | 友だち詳細 タグ履歴: gắn tag đã đạt giới hạn người từ chat right bar, 一括アクション, form, QR, broadcast, scenario, schedule, app | T7 #37991 | |
| 6 | ② U4 | 一斉配信 bộ lọc | T7 #45151 | Trùng LoanTT, đề xuất LoanTT làm |
| 7 | ② U8 | リッチメニュー bộ lọc | T7 #45151 | Trùng LoanTT, đề xuất LoanTT làm |
| 8 | ② U9 | 友だち情報管理 → 回答人数 → 情報一覧: xoá, xuất CSV khi check all | T7 #41783 | Staging: bot 30.000 friend loading lâu (#47140) |
| 9 | ② U9 | 友だち情報管理: trường mặc định 国内住所 (khoá 管理名) | T7 #44842 | |
| 10 | ② U10 | CSV管理: xuất theo bộ lọc | T7 #45151 · hồi quy | |
| 11 | ② U10 | クロス分析: 分析リスト, 編集 → リストを表示 | T19 #41502 · #41505 · #41515 · #41761 | Hiệu năng. Gộp phần hồi quy クロス分析 của CucDTK |
| 12 | ② U10 | 友だち数推移グラフ (/basic/overview/chart) | T19 #41506 | Hiệu năng |
| 13 | ② U11 | 通知設定 | Hồi quy | |
| 14 | ③ | System Admin → 日次売上 (/admin/management_daily_sales) | T19 #41710 | Hiệu năng |
| 15 | ③ | System Admin → 売上データ → 当日決済 (/admin/payment-daily) | T19 #41509 | Hiệu năng |

### 5.6. ThanhNTP — T8 · T10 Event · T10 Lesson

Hồi quy: quản lý hợp đồng · イベント予約 · ステップ配信 · bill item Stripe + Univapay · tạo / sửa / xoá thư mục ở mọi màn.

**Thứ tự task:** T10 #43567 → T8 #45158 → T10 #44689 → T10 #42825 → T10 #41698 → T10 #44897 → T8 #44580 → T8 #41127

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ① | LIFF イベント予約: bạn bè chọn ngày, đặt event | T10 #43567 | Staging còn bug #46913 (admin xoá ngày đang chọn) |
| 2 | ① | Bạn bè mua 商品 (bill item) qua Stripe / Univapay; webhook store (/mobile/univapay-callback-payment) | T8 #45158 · hồi quy | RULE-08 bill tiền. Gộp phần Stripe / Univapay của CucDTK |
| 3 | ① | Bạn bè nhận tin ステップ配信 đúng lịch | Hồi quy | |
| 4 | ② U2 | App LME: event, số booking theo course (get-list-slot-by-event) | T10 #44689 | |
| 5 | ② U2 | App LME: Lesson tab 新規予約 / 本日 | T10 #42825 | Hiệu năng |
| 6 | ② U3 | 友だち詳細 tab サロン・面談予約 / レッスン予約 → プレビュー action | T10 #41698 | |
| 7 | ② U6 | Event admin · Lesson 予約カレンダー | T10 #41698 · hồi quy | |
| 8 | ② U8 | ステップ配信 phía admin | Hồi quy | |
| 9 | ② U10 | CSV管理: Lesson nhập 受付枠, Salon nhập ca nhân viên (Shift_JIS, ký tự ♪) | T10 #44897 | |
| 10 | ② U11 | Thư mục: tạo / xoá ở mọi màn | Hồi quy | AnhPTN làm phần đổi tên / di chuyển / sắp xếp |
| 11 | ② U11 | マイページ 操作履歴 sau khi mua slot | T8 #44580 | Bill tiền: xem trên giao dịch có sẵn |
| 12 | ② U12 | 契約情報・領収書 · 契約詳細 · お支払い期間の変更 · メインカード情報の変更 · huỷ chuyển khoản | T8 #45158 · #41127 | Bill tiền. Gộp phần hợp đồng của CucDTK |
| 13 | ② U12 | 決済連携 Stripe (/basic/list-items) | T8 #45158 | |
| 14 | ③ | System Admin: 返金管理 · 年次決済 | T8 #45158 | |
| 15 | ④ | Webhook Univapay hợp đồng LME · lệnh recover sau huỷ chuyển khoản | T8 #45158 · #41127 | RULE-08 bill tiền: theo dõi giao dịch thật đầu tiên sau release |

### 5.7. QuyenD — T9 · T10 Salon · T16

Hồi quy: サロン · レッスン · QRコードアクション · アクションスケジュール · modal アクション · コンバージョン.

**Thứ tự task:** T16 #41345 → T10 #40822 → T16 #41712 → T16 #41524 → T16 #42270 → T9 #45154 → T16 #44642 → T16 #41755 → T10 #44795 → T16 #41504 → T9 #43557 · #43565 → T16 #42535 → T16 #42595 → T16 #41491 → T16 #41469 → T9 #43556

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ① | Salon trang khách (LIFF): xem khung giờ tuần / tháng, bot nhiều data vẫn hết loading | T16 #41345 · T10 #40822 | Hiệu năng. Gộp phần của NganNT (#41717, #41529) và AnhPTN (#38931) |
| 2 | ① | Salon LIFF: đặt lịch (create-order) | T16 #41712 | Hiệu năng |
| 3 | ① | Salon LIFF: lịch sử & huỷ booking | T16 #41524 | Hiệu năng |
| 4 | ① | Lesson LIFF: lịch sử & huỷ booking | T16 #42270 | Hiệu năng |
| 5 | ① | LIFF Salon / Lesson mở từ LINE app và từ trình duyệt ngoài | T9 #45154 | Phần đổi spec đã revert |
| 6 | ① | Event: bạn bè huỷ / đổi / cập nhật booking của mình | T9 #45154 | |
| 7 | ① | 商品販売 LIFF (get-ucode) · thanh toán Univapay khi đặt lịch | T9 #45154 | RULE-08 bill tiền |
| 8 | ① | Bạn bè quét QRコードアクション thì action chạy | Hồi quy | Trùng CucDTK #41309, đề xuất CucDTK làm |
| 9 | ② U2 | App LME salon: tạo booking, đổi nhân viên | T16 #44642 · T9 #45154 | |
| 10 | ② U2 | App LME: mở thông báo đặt lịch salon / lesson | T16 #41755 | Hiệu năng |
| 11 | ② U5 | Modal アクション | Hồi quy | |
| 12 | ② U6 | Salon admin 予約カレンダー 日 / 週 / 月: ngày chưa tới 受付開始 không báo 「予約受付の締切を過ぎています」 | T10 #44795 · T16 #41504 | Gồm API app get-detail-list-calendar |
| 13 | ② U6 | Salon admin: đổi trạng thái booking → Google Sheet cập nhật | T9 #43557 · #43565 | |
| 14 | ② U6 | Salon admin コース・スタッフ: xoá nhân viên, xoá course menu, sửa course; Lesson xoá khoá học | T16 #42535 · #42595 · #41491 | Chỉ trên bot test |
| 15 | ② U6 | Googleカレンダー連携: liên kết OAuth, xoá đồng bộ | T9 #45154 · T16 #41469 | |
| 16 | ② U9 | QRコードアクション · アクションスケジュール · コンバージョン (phía admin) | Hồi quy | |
| 17 | ④ | Job gia hạn watch Google Calendar · job xoá event Google | T9 #43556 · T16 #41469 | Dev xem log |

### 5.8. TrangNQ — T12 · T13 · T17

Hồi quy: Chat 1:1 · チャット設定 · talk list · テンプレート · 自動応答 · 配信エラー (Sheet ghi: chưa test).

**Thứ tự task:** T13 #42241 → T13 #33315 → T17 #42863 → T12 #45169 → T13 #44649 → T13 #45174 → T13 #41126 → T13 #43555 → T17 #41656 → T17 #41236 → T13 #44617 → T17 #42269 → T17 #42532 → T13 #41192 → T12 #45168

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ① | Bạn bè nhận tin admin gửi từ Chat 1:1 (web + app LME); gửi lỗi thì admin thấy thông báo lỗi | T13 #42241 | |
| 2 | ① | Bạn bè kết bạn → nhận tin 友だち追加時設定 (có text riêng) | T13 #33315 | |
| 3 | ① | Bạn bè gửi keyword → nhận 自動応答 | T17 #42863 · hồi quy | |
| 4 | ① | Event LIFF + preview, tin 回答後の設定 của form: dữ liệu admin nhập hiển thị đúng, không vỡ ký tự | T12 #45169 | |
| 5 | ② U2 | Chat 1:1 web + app: reply / trích dẫn tin, avatar tin gốc đúng | T13 #44649 | Sheet: staging còn 1 bug bên app |
| 6 | ② U2 | Chat 1:1: tin kết bạn có trigger; tooltip ở detail trigger send all | T13 #33315 · #45174 | |
| 7 | ② U2 | Chat 1:1: modal アクション → タグ新規追加 (mất mạng / hết phiên phải báo lỗi), lưu action | T13 #41126 · #43555 | |
| 8 | ② U2 | Chat 1:1: tải file | T17 #41656 | Hiệu năng |
| 9 | ② U2 | Chat 1:1: danh sách bạn (lọc AND / OR) | Hồi quy | Gộp phần NganNT #45186 |
| 10 | ② U2 | チャット管理 (/basic/talk-list): 一覧 / 次へ, tick 返信を含める | T17 #41236 · T13 #44617 | Hiệu năng |
| 11 | ② U2 | チャット設定 | Hồi quy | |
| 12 | ② U4 | テンプレート V2: lưu パネル・ボタン / イメージマップ, テスト送信 (cả audio) | T17 #42269 · #42532 · T13 #41192 | |
| 13 | ② U4 | 一斉配信: テスト送信, modal xem trước tin (tooltip) | T17 #42532 · T13 #45174 | |
| 14 | ② U8 | 自動応答: tạo / sửa (web + app LME) | T17 #42863 | Hiệu năng |
| 15 | ② U8 | 友だち追加時設定: modal アクション, lưu action | T13 #33315 · #41126 · #43555 | |
| 16 | ② U8 | Màn soạn có dữ liệu admin nhập hiển thị đúng: テンプレート · 自動応答 · リマインド配信 · soạn broadcast / scenario · thêm / sửa bot | T12 #45169 | |
| 17 | ② U9 | QRコードアクション / 友だち追加時設定: tải ảnh QR | T17 #41656 | |
| 18 | ② U9 | コンバージョン 「反応友だち一覧」 | T12 #45168 | |
| 19 | ② U10 | クロス分析: danh sách friend của 1 ô | T12 #45168 | |
| 20 | ② U10 | 配信エラー | T12 #45169 · hồi quy | Sheet: chưa test |
| 21 | ④ | Lệnh template:recover-audio-duration | T13 #41192 | Dev xem log |

### 5.9. NganNT — T3 · T15

Sheet chưa ghi mảng hồi quy.

**Thứ tự task:** T3 #45153 → T3 #45161 → T15 #41717 · #41529 → T15 #45186 → T15 #41718 → T15 #42266 → T3 #45166

| # | Nhóm | Tính năng / màn hình cần test | Ticket | Ghi chú |
|---|---|---|---|---|
| 1 | ① | Trang public phía bạn bè mở được mà không cần đăng nhập admin: LIFF, form, đặt lịch, affiliate | T3 #45153 | Ticket đổi middleware route: lỗi là bạn bè không mở được trang |
| 2 | ① | Bạn bè nhận tin do job gửi (job gọi API nội bộ bằng KEY_CERTIFICATION_API), vd gửi tin Chat 1:1 | T3 #45161 | Key cấu hình riêng trên prd |
| 3 | ① | Salon LIFF + API khung giờ (get-list-time-booking) | T15 #41717 · #41529 | Trùng QuyenD, đề xuất QuyenD làm |
| 4 | ② U1 | Đã đăng nhập thì /ajax quản trị chạy bình thường · staff bị thu hồi quyền không vào được bot · アカウント一覧 | T3 #45153 | |
| 5 | ② U2 | Chat 1:1: danh sách bạn (GET /basic/chat/get-friends, lọc AND / OR) | T15 #45186 | Trùng TrangNQ, đề xuất TrangNQ làm |
| 6 | ② U3 | 友だち詳細 · bộ lọc 友だちリスト | T3 #45153 | |
| 7 | ② U3 | 友だちリスト ブロック (/basic/friendlist/block) | T15 #41718 | |
| 8 | ② U4 | 一斉配信 bộ lọc | T3 #45153 | Trùng LoanTT, đề xuất LoanTT làm |
| 9 | ② U11 | Đặt lại mật khẩu (link mail) | T15 #42266 | Trùng AnhPTN, đề xuất AnhPTN làm |
| 10 | ② U12 | 販売管理 | T3 #45153 | |
| 11 | ② U13 | MCP OAuth: cấp / làm mới token | T15 #42266 | Trùng PhapBT, đề xuất PhapBT làm |
| 12 | ④ | laravel.log không ghi token / mật khẩu · job Google Calendar salon · .htaccess | T3 #45166 | Dev xem log |
| 13 | ④ | Route debug / log-viewer đã xoá · /api/upload_image_common · /ajax/check-file-exist | T3 #45153 · #45161 | |
| 14 | ④ | Lệnh recover payment Univapay | T15 #41718 | |

---

## 6. Chỗ trùng giữa member — đề xuất 1 người làm

| Tính năng | Member có trong list | Đề xuất người test | Lý do |
|---|---|---|---|
| Salon LIFF khung giờ / đặt lịch | QuyenD · NganNT · AnhPTN | QuyenD | Chủ mảng Salon |
| Link rút gọn /l, /s | AnhPTN · CucDTK | CucDTK | Chủ mảng link rút gọn |
| QRコードアクション phía bạn bè | CucDTK · QuyenD | CucDTK | Có ticket #41309 |
| Bạn bè mua 商品 Stripe / Univapay | ThanhNTP · CucDTK · QuyenD | ThanhNTP | Chủ mảng bill item. QuyenD chỉ làm thanh toán khi đặt lịch |
| 契約情報・領収書 · 契約詳細 · webhook Univapay hợp đồng | ThanhNTP · CucDTK | ThanhNTP | Chủ mảng hợp đồng |
| 一斉配信 bộ lọc · rich menu bộ lọc | LoanTT · HaoDTB · NganNT | LoanTT | Chủ mảng broadcast, có ticket #41711, #42534 |
| 友だちリスト bộ lọc / modal bộ lọc | HaoDTB · LoanTT | HaoDTB | Có ticket #45151 |
| クロス分析 | HaoDTB · CucDTK · TrangNQ | HaoDTB | Có 4 ticket T19. TrangNQ chỉ làm danh sách friend của ô (#45168) |
| Chat 1:1 danh sách bạn | TrangNQ · NganNT | TrangNQ | Chủ mảng Chat 1:1 |
| Đăng ký tài khoản · đặt lại mật khẩu · đổi bot | AnhPTN · CucDTK · NganNT | AnhPTN | Chủ mảng đăng nhập / tài khoản |
| Thư mục ở các màn | AnhPTN · ThanhNTP | Chia: AnhPTN đổi tên / di chuyển / sắp xếp; ThanhNTP tạo / xoá | AnhPTN có ticket #40979, ThanhNTP có ở cột D Sheet |
| MCP | PhapBT · NganNT | PhapBT | Chủ mảng MCP |
