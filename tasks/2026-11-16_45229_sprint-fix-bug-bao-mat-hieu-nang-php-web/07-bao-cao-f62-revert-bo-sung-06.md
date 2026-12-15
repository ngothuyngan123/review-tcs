<!-- draft: bổ sung cho 07-bao-cao-f62-revert.html · nguồn 06-compare-spec-v2.md (lượt 2, 22/11) · chờ Leader đọc trước khi convert sang HTML -->
# Báo cáo F-62 — bổ sung: điểm khác spec của 06-compare-spec-v2 chưa có trong báo cáo

> Draft cho Leader đọc. Sau khi duyệt, mục 3 + mục 4 sẽ thành **1 mục riêng** trong `07-bao-cao-f62-revert.html` (sau §5 friend ẩn); mục 2.1 dùng để sửa lại các mục F62 liên quan.

## 0. Phạm vi đối chiếu

| Mục | Nội dung |
|---|---|
| Nguồn | `06-compare-spec-v2.md` lượt 2 (22/11), Studio task #560 |
| Dòng đem đối chiếu | 254 dòng TC khác spec: §1.1 (46) · §1.2 (25) · §1.3 (140) · ✅ đã duyệt đổi spec (43). Thêm 6 dòng §0.3 (spec trái quyết định Leader) ở mục 4 |
| Báo cáo đem so | `07-bao-cao-f62-revert.html`: 74 mục (73 F-62 + F62-81) + mục riêng §5 (friend ẩn) |
| Cách tính "đã có" | Có mục 07 cùng màn / endpoint **và** cùng khía cạnh hành vi. Cùng màn nhưng khác khía cạnh = chưa có (ghi ở cột "Mục 07 liên quan") |
| Mốc thời gian | Điểm "chưa có" không nằm trong handoff F-62 → F-62 không chạm; hành vi theo TC giống nhau ở Mốc 1 và Mốc 2. Chưa đối chiếu từng điểm với các vòng sửa sau Mốc 2 (v61–v66) |
| Spec dùng so lại | spec-features hiện tại (24/11). Từ bản commit 20/11 tới nay có 10 file spec được sửa (chưa commit) theo quyết định Leader 22/11 (Q3 · Q4 · Q7 · Q18 · Q19 · Q21 · Q23) → 7 điểm nay khớp / khớp một phần, đánh dấu ở cột "Spec hiện tại (24/11)". Các file spec khác không đổi → giữ kết luận của file 06 |
| Gộp | 4 nhóm điểm trùng giữa các task được gộp: 2FA chờ mã sau /logout · /register_user_v2 wizard cũ · gỡ tag bằng chip / 停止 リマインド · phiên / JWT app / webview sau đổi mật khẩu ở アカウント設定 |
| Lưu ý | AI đối chiếu (draft), không sửa TC / spec / Redmine. Cột (A) / (B) chép từ file 06 — một số dòng file 06 ghi ngược cột, đã ghi chú trong ô |

## 1. Kết quả tổng

| Nhóm trong 06 | Số dòng TC | Đã có trong 07 | Chưa có |
|---|---|---|---|
| §1.1 đổi hành vi không có ticket | 46 | 5 | 41 |
| §1.2 trái quyết định Leader | 25 | 1 | 24 |
| §1.3 đổi hành vi theo ticket sprint | 140 | 11 | 129 |
| ✅ Leader đã duyệt đổi spec theo TC | 43 | 12 | 31 |
| **Tổng** | **254** | **29** | **225** → **143 điểm** |

| Điểm chưa có | Số điểm |
|---|---|
| [BLOCKER] | 2 |
| [MAJOR] | 90 |
| [MINOR] | 51 |
| Quyết định Leader: Chưa chốt | 81 |
| Quyết định Leader: Chốt một phần | 8 |
| Quyết định Leader: Đã chốt | 54 |
| So với spec hiện tại (24/11): Vẫn khác | 129 |
| So với spec hiện tại (24/11): Khớp một phần | 2 |
| So với spec hiện tại (24/11): Khớp | 12 |

## 2. Đã có trong báo cáo 07

| Mục 07 | Màn / chức năng | TC trong 06 (nhóm) | Vì sao tính là đã có |
|---|---|---|---|
| F62-07 | /ajax/check-code-auth-delete kèm new_email | NEW-1359 (1.3) | F62-07 cùng /ajax/check-code-auth-delete kèm new_email: mốc 1 trả 403 không đổi email (đúng expected TC), mốc 2 đã về đổi email như base ⇒ TC đang theo mốc 1. |
| F62-12 | MCP OAuth — đăng ký client, đăng nhập | NEW-361 (1.1) · NEW-351 (1.3) · NEW-357 (1.3) · NEW-348 (1.3) | F62-12 ghi F-62 bỏ giới hạn đăng ký client MCP về như base; TC vẫn chờ 422/429 theo chính giới hạn đó (cùng màn, cùng khía cạnh). / F62-12 Mốc 2 ghi giữ 'PKCE S256 sai 400, quyền rỗng 422' ở MCP OAuth — đúng hành vi TC kiểm (phần 'quyền lạ bị loại' 07 không nhắc). / F62-12 Mốc 2 ghi giữ 'PKCE S256 sai 400' — cùng hành vi TC kiểm ở /api/mcp/oauth/token. / F62-12 Mốc 2 ghi giữ 'hỏi 2FA khi bật' cho đăng nhập MCP OAuth — cùng hành vi TC kiểm. |
| F62-14 | Phiên chưa chọn bot mở /basic/* (check_bot_member, BasicAccess) | NEW-1314 (1.3) | F62-14 cùng màn /basic/* khi phiên chưa chọn bot: Mốc 2 về アカウント一覧 im lặng như base; TC vẫn chờ kèm 「この権限は許可されていません。」 (theo Mốc 1). |
| F62-22 | Thư mục/mục ở 13 màn (応答, タグ, リッチメニュー, 画像リッチメニュー, イベント, event-day, コンバージョン, テンプレート, QR, URL, クロス分析, 商品販売V2, サイトスクリプト) — id không tồn tại | NEW-843 (✅B) · NEW-845 (✅B) · NEW-825 (✅B) · NEW-829 (✅B) · NEW-822 (✅B) | F62-22 cùng khía cạnh mã HTTP khi id thư mục của bot khác / không tồn tại ở các màn này (có cả xoá thư mục event-day/conversion → 404/400). / F62-22 cùng khía cạnh mã HTTP id bot khác / không tồn tại khi moveItem ở 応答 · テンプレート · コンバージョン · 画像リッチメニュー. / F62-22 có タグ trong 13 màn, cùng khía cạnh id bot khác → 403 / id không tồn tại. / F62-22 có テンプレート trong 13 màn, cùng khía cạnh id bot khác → 403 / id không tồn tại. / F62-22 có 応答 (自動応答) trong 13 màn, cùng khía cạnh id bot khác → 403 / id không tồn tại. |
| F62-25 | reGetAvatarBot, accept-bill-max-friend, get-setting-add-friend-aff | NEW-1290 (1.3) · NEW-1289 (✅B) | F62-25 (reGetAvatarBot) và F62-26 (route cấp tài khoản) mô tả cùng việc kiểm chủ trước khi đọc/ghi khi gọi bằng id tài khoản khác, spec không có bước kiểm chủ. / F62-25 cùng reGetAvatarBot, cùng khía cạnh kiểm quyền trước khi gọi LINE (spec EP-05 không kiểm chủ); mốc 2 mã/câu về base 200. |
| F62-26 | Route cấp tài khoản (hợp đồng, enterprise, 従量課金, sub-card, ASP設定, ảnh bot, mời staff, huỷ liên kết bot) | NEW-1290 (1.3) | F62-25 (reGetAvatarBot) và F62-26 (route cấp tài khoản) mô tả cùng việc kiểm chủ trước khi đọc/ghi khi gọi bằng id tài khoản khác, spec không có bước kiểm chủ. |
| F62-41 | 友だち情報管理 › 情報一覧 — 一括削除 | NEW-303 (1.1) · NEW-302 (1.1) | F62-41 cùng 情報一覧 一括削除 và cùng khía cạnh: 全選択 xoá theo tập server lúc thực thi, gồm cả friend có giá trị sau khi tải màn (mốc 2, spec ghi Leader chốt 22/11 #41783). / F62-41 nêu id chọn lẻ không hợp lệ ở 一括削除 (mốc 1 → 403, mốc 2 → 200 không xoá, spec không nói) — cùng khía cạnh lineIds bot khác của deleteFriendInfo; lưu ý TC vẫn kỳ vọng 403 như mốc 1. |
| F62-45 | LIFF trang sản phẩm v2 — ID token hết hạn | NEW-8 (✅B) | F62-45 ghi get-ucode (LIFF trang sản phẩm v2) token sai/thiếu/sai dạng/quá dài → 403 và spec không có khái niệm ID token — cùng khía cạnh 'thiếu id_token → 403'. |
| F62-56 | テスト送信 — step / broadcast / リマインド / template / 予約送信 | NEW-1292 (1.1) · NEW-1141 (✅B) | F62-56 cùng テスト送信 template, cùng khía cạnh lô tin quá 5000 ký tự + báo 422 thay cho 200 success:false; lưu ý TC kỳ vọng không tài khoản nào nhận, còn F62-56 mốc 2 ghi tài khoản khác vẫn nhận. / F62-56 ghi テスト送信 (gồm template) báo 422 khi tin quá dài, trái spec gửi thử template trả 200 success:false — cùng màn, cùng khía cạnh. |
| F62-61 | LIFF huỷ booking salon/lesson — tin 空き枠 | NEW-558 (1.3) | F62-61 cùng luồng LIFF huỷ booking lesson, cùng khía cạnh tin 空き枠 gửi qua job hay trong request; lưu ý mốc 2 (F-62) đã về gửi trong request, còn TC vẫn kỳ vọng không chờ gửi tin (= mốc 1). |
| F62-64 | API khung giờ LIFF (tuần salon, init lịch salon, by-course lesson, lịch tháng lesson) | NEW-703 (1.3) · NEW-763 (1.3) · NEW-764 (✅B) | F62-64 (API khung giờ LIFF, tuần salon = get-list-time-booking) ghi tuần salon vẫn chặn khoảng > 31 ngày — cùng quy tắc 31 ngày của #45409; lưu ý 07 ghi lỗi chỉ {status:false} không câu, còn #45409 có câu 「表示期間は31日以内で指定してください。」. / Cùng quy tắc 31 ngày của API khung giờ tuần salon như NEW-703, đã có ở F62-64 (tuần salon vẫn chặn > 31 ngày). / F62-64 ghi API khung giờ salon trả lỗi {status:false} 422/404 khi tham số sai — cùng khía cạnh mã lỗi; lưu ý 07 ghi 'không câu', còn TC / #45410 có thông báo 「カレンダーが見つかりません。」 / 「パラメータが不正です。」. |
| F62-70 | download-file-chat11 (chat 1:1 stream, QR base64) | NEW-614 (1.2) | F62-70 Mốc 2 ghi 'giữ 422 file bot khác/path xấu' và stream ở download-file-chat11 — cùng hành vi; lưu ý 07 chưa nêu điểm này trái RULE-13 (403/404). |
| F62-78 | Mật khẩu chung PASS_LOGIN | NEW-38 (1.3) · NEW-906 (1.3) | F62-78 nói PASS_LOGIN ở POST /login V1 đã bỏ (Leader chốt 24/11), spec-features còn S-01 là spec cũ cần sửa — cùng endpoint, cùng hành vi. / F62-78 nêu spec còn PASS_LOGIN ở bước xác nhận mật khẩu huỷ hợp đồng (EP-20) và Leader chốt 24/11 không dùng PASS_LOGIN nữa — cùng hành vi. |
| F62-79 | Chat 1:1 web (chat-v3) — tin chữ quá 5000 ký tự / LINE lỗi | NEW-1382 (✅B) · NEW-1136 (✅B) · NEW-104 (✅B) | F62-79 cùng chat-v3 send-message-v2, cùng hành vi chặn tin quá 5000 ký tự bằng 422 (spec không có quy tắc này). / F62-79 ghi chat-v3 trả 422 khi tin quá 5000 ký tự sau khi thay thẻ tên — cùng endpoint send-message-v2, cùng khía cạnh. / F62-79 ghi chat-v3 LINE lỗi → 424 (spec 200 success:false) — cùng khía cạnh mã HTTP khi LINE lỗi của send-message-v2 / send-template-v2. |
| §5 | 友だちリスト — friend đã ẩn vẫn hiện (QA #46521, TC NEW-493) | NEW-493 (1.1) | Mục §5 của 07 chính là friend đã ẩn vẫn hiện ở 友だちリスト (QA #46521, TC NEW-493). |

### 2.1 Đã có trong 07 nhưng TC / quyết định Leader nói khác mục 07

| Mục 07 | TC | TC đang kỳ vọng | Mục 07 ghi (Mốc 2) | Cần làm |
|---|---|---|---|---|
| F62-70 | NEW-614 | File của bot khác → 403 / 404 (06 §1.2: theo RULE-13) | Giữ 422 cho file bot khác / path xấu | Ghi lệch RULE-13 vào F62-70 (cột Lệch Leader) — chưa có trong 07 |
| F62-64 | NEW-703 · NEW-763 · NEW-764 | Lỗi kèm câu: 「表示期間は31日以内で指定してください。」 · 「カレンダーが見つかりません。」 · 「パラメータが不正です。」 (#45409 / #45410) | Lỗi chỉ {"status":false} mã 422 / 404, không câu | Kiểm lại câu chữ trên bản hiện tại; sửa TC hoặc sửa F62-64 |
| F62-56 | NEW-1292 | Lô có tin quá dài: không tài khoản nào nhận | Tài khoản có tin quá dài không nhận lô đó, tài khoản khác vẫn nhận | Nếu Q25 chốt giữ F-62 → sửa TC theo Mốc 2; hoặc Leader chốt "tất cả hoặc không" (Q22) |
| F62-41 | NEW-302 | id chọn lẻ không hợp lệ ở 一括削除 → 403 (như Mốc 1) | 200, không xoá | Leader chốt: nhóm "id bot khác / không tồn tại → 403/404" (đã duyệt 22/11) có áp cho ca này không |
| F62-07 | NEW-1359 | /ajax/check-code-auth-delete kèm new_email → 403 (như Mốc 1) | Đổi email như base, chỉ sang địa chỉ đã nhận mã | Nếu Q25 chốt giữ F-62 → sửa TC theo Mốc 2 |
| F62-14 | NEW-1314 | Phiên chưa chọn bot mở /basic/* → về アカウント一覧 kèm 「この権限は許可されていません。」 (như Mốc 1) | Về アカウント一覧 im lặng như base | Nếu Q25 chốt giữ F-62 → sửa TC theo Mốc 2 |
| F62-12 | NEW-361 | Đăng ký client MCP vượt giới hạn → 422 / 429 (như Mốc 1) | Bỏ giới hạn đăng ký client như base | Nếu Q25 chốt giữ F-62 → sửa TC theo Mốc 2 |
| F62-61 | NEW-558 | Tin 空き枠 gửi qua job (như Mốc 1, = Q18) | Gửi ngay trong request như base | Đã có ở 07 §6 dòng "Lệch Q18" — chờ Leader chốt |

## 3. Mục riêng — điểm khác spec chưa có trong báo cáo

> Sắp theo task, trong task theo mức độ. Mã `K-xx` là mã tạm của mục riêng này.

### 3.1 Tổng hợp theo task

| Task | Số điểm | BLOCKER | MAJOR | MINOR | Chưa chốt | Số TC |
|---|---|---|---|---|---|---|
| T1 | 26 | 0 | 23 | 3 | 23 | 48 |
| T2 | 10 | 0 | 6 | 4 | 6 | 10 |
| T3 | 7 | 2 | 3 | 2 | 5 | 13 |
| T4 | 5 | 0 | 0 | 5 | 2 | 6 |
| T5 | 10 | 0 | 3 | 7 | 7 | 11 |
| T6 | 4 | 0 | 2 | 2 | 3 | 5 |
| T7 | 4 | 0 | 1 | 3 | 3 | 13 |
| T8 | 11 | 0 | 7 | 4 | 8 | 21 |
| T9 | 7 | 0 | 7 | 0 | 1 | 12 |
| T10 | 2 | 0 | 2 | 0 | 0 | 2 |
| T13 | 12 | 0 | 12 | 0 | 1 | 16 |
| T14 | 8 | 0 | 3 | 5 | 6 | 12 |
| T15 | 4 | 0 | 1 | 3 | 2 | 5 |
| T16 | 2 | 0 | 2 | 0 | 0 | 3 |
| T17 | 5 | 0 | 1 | 4 | 4 | 7 |
| T19 | 1 | 0 | 1 | 0 | 0 | 2 |
| T20 | 3 | 0 | 2 | 1 | 3 | 4 |
| T21 | 1 | 0 | 1 | 0 | 1 | 2 |
| RG-AUTH-ADMIN | 2 | 0 | 0 | 2 | 1 | 3 |
| RG-BOOKING-PAYMENT | 5 | 0 | 2 | 3 | 1 | 6 |
| RG-FRIEND-FORM | 3 | 0 | 2 | 1 | 1 | 3 |
| RG-MESSAGING | 1 | 0 | 0 | 1 | 0 | 1 |
| SESSION | 10 | 0 | 9 | 1 | 3 | 20 |

### 3.2 Danh sách

#### T1

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-001 | Đổi email (マイページ · アカウント設定) — mã xác thực gửi tới email mới | NEW-713 · NEW-925 · NEW-926 · NEW-1333 | 1.1 | [MAJOR] | Đã chốt | Khớp | F62-11 |
| K-002 | /login-mobile — câu báo sai mật khẩu | NEW-927 · NEW-370 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | F62-08 · F62-10 |
| K-003 | GET /reset_password_v2 (EP-09) — token đã dùng / không khớp hiện màn link vô hiệu | NEW-96 · NEW-1026 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-08 |
| K-004 | POST /confirm_password (EP-12) — token đã dùng / chuỗi sai trả 410 + chuyển màn link vô hiệu | NEW-93 · NEW-1027 · NEW-1025 · NEW-197 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-08 |
| K-005 | POST /confirm_password (EP-12) — token quá 24h trả 410 + màn link vô hiệu thay câu 「リンクの有効期限が切れました」 | NEW-922 · NEW-98 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-08 |
| K-006 | 2FA đang chờ mã — tab khác bị đưa qua /logout vẫn giữ bước chờ | NEW-43 · NEW-933 · NEW-984 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-01 · F62-03 |
| K-007 | 2FA V1 send-code-two-factor-verify / check-verify-code — không phát mã nữa (S-02) | NEW-893 · NEW-196 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-01 |
| K-008 | URL 2FA System Admin V1 cũ (EP-21 / EP-22) chuyển về /verify-code-login | NEW-48 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-01 |
| K-009 | Đổi email EP-20/21 — định danh theo phiên, chưa đăng nhập trả 401 (AUTH-C2) | NEW-923 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-07 · F62-11 |
| K-010 | GET /logout từ site khác (Sec-Fetch-Site: cross-site) không đăng xuất | NEW-198 · NEW-136 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-011 | POST /logout + CSRF | NEW-199 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-012 | LINE Login callback — client id/secret lấy từ cấu hình (S-10) | NEW-193 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-013 | Link cũ /change_password?token= (EP-14) — chuyển sang /reset-password (V3) và kiểm token / hạn 24h | NEW-95 · NEW-911 · NEW-201 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-09 |
| K-014 | POST /postReset (V1) — link trong mail đặt lại trỏ /reset-password (V3) | #38339 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-04 |
| K-015 | Đăng nhập hộ (login-by-id) — key_login chỉ dùng 1 lần / 1 phiên | NEW-147 · NEW-1194 · NEW-932 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-016 | Token đặt lại mật khẩu lưu dạng băm — link phát trước deploy mất hiệu lực | #38223 · NEW-99 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-77 |
| K-017 | POST /login V1 lỗi — không flash mật khẩu vào old input / session (AUTH-M5) | NEW-894 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-78 · F62-10 |
| K-018 | Cookie phiên — Secure bật mặc định khi không đặt SESSION_SECURE_COOKIE | NEW-415 · NEW-409 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-019 | Cookie phiên — SameSite=Lax | NEW-140 · NEW-410 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-020 | POST /login V1 — bắt 2FA, chưa có phiên trước khi nhập mã (S-09) | NEW-195 · NEW-892 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-01 · F62-78 |
| K-021 | Đăng nhập tài khoản chưa kích hoạt + sai mật khẩu — báo lỗi chung | NEW-37 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-04 · F62-10 |
| K-022 | Đăng nhập tài khoản is_deleted=1 bị chặn | NEW-41 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-10 |
| K-023 | Mã 2FA chỉ dùng một lần | NEW-47 | ✅B | [MAJOR] | Đã chốt | Khớp | F62-01 · F62-02 · F62-03 |
| K-024 | Mã thao tác send-auth-code / check-code-auth-delete — bỏ id client, bắt đăng nhập | NEW-192 · NEW-924 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-05 · F62-07 |
| K-025 | Đăng nhập hộ — token gắn admin phát hành, admin_id sai không đăng nhập được | NEW-148 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |
| K-026 | Đặt lại mật khẩu (EP-12) — xoá cả reset_token_expired | NEW-909 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |

#### T2

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-027 | API app: staff chưa chấp nhận / đã từ chối gọi API theo bot — trả 200+result=error (đọc) / 422 (ghi) thay vì 403/404 | NEW-970 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-028 | MCP: tool ghi của staff đã bị xoá khỏi bot — web trả 422 bot_invalid_setting thay vì 403 | NEW-363 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-029 | アカウント設定: đổi mật khẩu — access / refresh token MCP cũ, TC để expected mở | NEW-364 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | F62-09 · F62-12 |
| K-030 | /login-mobile (webview app) bắt nhập mã 2FA với tài khoản bật 2FA | NEW-969 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-01 |
| K-031 | /api/mobile/login + get-info-user: object user thu gọn còn 5 trường | NEW-365 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-13 |
| K-032 | Webview: mở URL kèm authAppToken cũ ⇒ huỷ luôn phiên web đang hợp lệ | NEW-1046 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-033 | Đăng nhập MCP sai mật khẩu / email lạ — câu lỗi khác câu chuẩn màn đăng nhập | NEW-352 | 1.2 | [MINOR] | Chốt một phần | Vẫn khác | F62-12 |
| K-034 | MCP OAuth: màn cấp quyền từ chối client / redirect_uri chưa đăng ký (400) | NEW-350 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-12 |
| K-035 | MCP OAuth: System Admin đăng nhập phải qua 2FA — mã gửi tới email nào | NEW-968 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-12 |
| K-036 | MCP OAuth: trang hoàn tất bỏ tham số target, encode state/code đúng | NEW-353 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-12 |

#### T3

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-037 | Thông báo PC (push-notify): chưa cấu hình allowlist IP ⇒ chặn mọi request của job (fail-closed) | NEW-1049 · NEW-1011 | 1.3 | [BLOCKER] | Chưa chốt | Vẫn khác | — |
| K-038 | マイページ (友だち詳細): nút 「停止」 リマインド và gỡ tag bằng chip 「現在ついているタグ」 bị coi là route đã bỏ | NEW-666 · NEW-498 | ✅B | [BLOCKER] | Đã chốt | Vẫn khác | — |
| K-039 | push-notify: chặn caller ngoài allowlist IP / không có khoá nội bộ (403 'Forbidden') | NEW-1010 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-040 | push-notify: cặp userId/bot không hợp lệ thì không tạo thông báo | NEW-973 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-041 | Đăng ký (SCR-REG-02): gửi mail đăng ký lỗi / thiếu token mail API ⇒ báo lỗi thay vì 「認証メールが送信されました」 | NEW-978 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-04 |
| K-042 | Gỡ route /basic/restore, /basic/restore/import-zip, /change_password_v2 | NEW-999 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-17 |
| K-043 | Route trước không xác thực (khách gọi được) nay bắt đăng nhập — khách nhận 401 JSON / 302 | NEW-650 · NEW-651 · NEW-653 · NEW-652 · NEW-972 | 1.3 · ✅B | [MINOR] | Chốt một phần | Vẫn khác | F62-16 · F62-15 |

#### T4

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-044 | Lưu memo friend bằng id của bot khác — không được ghi (403/404) | NEW-811 · NEW-1200 | 1.3 · ✅B | [MINOR] | Chốt một phần | Vẫn khác | — |
| K-045 | スタッフ管理: nhân viên tự nâng level / bot của chính mình qua API legacy — bị chặn | NEW-876 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-26 |
| K-046 | スタッフ管理: sửa / xoá nhân viên của chủ khác qua API legacy — 403 | NEW-875 | ✅B | [MINOR] | Đã chốt | Vẫn khác | F62-26 |
| K-047 | 操作権限設定: lưu phân quyền bằng phiên staff / chủ khác — 403 JSON thay vì redirect | NEW-806 | ✅B | [MINOR] | Đã chốt | Vẫn khác | F62-26 |
| K-048 | 友だちリスト: staff bị thu hồi khi đang mở màn — request ajax kế tiếp 403 ngay | NEW-798 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-14 |

#### T5

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-049 | Form khách: API upload chặn svg / html / js / php kể cả mục ファイルアップロード 「指定無し」 | NEW-590 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-18 · F62-33 |
| K-050 | Logo QR (流入経路): file SVG bị chặn | NEW-603 · NEW-868 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-18 · F62-32 |
| K-051 | Form cũ đã bật điền sẵn mục 友だち情報 画像/PDF — trang khách không còn điền sẵn | NEW-585 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-052 | API app mobile gửi media sai định dạng — TC ghi cứng HTTP 200 + result=error | NEW-598 | 1.2 | [MINOR] | Đã chốt | Vẫn khác | F62-79 · F62-31 |
| K-053 | download-img-info: id=abc trả 404 thay vì 400/422 | NEW-615 | 1.2 | [MINOR] | Đã chốt | Vẫn khác | F62-70 |
| K-054 | /b2/upload-url khi chưa đăng nhập — đòi 401 + câu riêng thay vì 200 rỗng | NEW-613 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |
| K-055 | Form LIFF: file HTML đổi đuôi .pdf — câu lỗi khác câu chuẩn của kho | NEW-586 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-31 · F62-33 |
| K-056 | CSV管理 › インポート: file HTML đổi đuôi .csv bị chặn với câu mới thay 「エラー」 | NEW-607 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-31 · F62-29 |
| K-057 | マイページ ảnh đại diện: file PNG đuôi .svg bị chặn với câu mới; giữ ảnh cũ tới khi lưu ảnh mới | NEW-605 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-31 |
| K-058 | Chat 1:1 › 友だち情報 mục PDF: tên file lưu / URL bỏ tên gốc | NEW-599 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-32 |

#### T6

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-059 | 回答一覧 — tiêu đề câu hỏi (質問文) operator nhập HTML bị escape, hiện thẻ thô | NEW-281 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-060 | Form — xuất CSV câu trả lời: emoji / kanji 4 byte bị thay (CP932) | NEW-179 | 1.1 | [MAJOR] | Chưa chốt | Vẫn khác | F62-37 |
| K-061 | 友だち詳細 — tab form trả lời / lịch sử trả lời form (answer_form): escape tiêu đề form/câu hỏi do operator nhập | NEW-290 · NEW-849 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |
| K-062 | Lưu 友だち情報 qua 'API app' — app quản trị không có chức năng sửa friend info | NEW-1014 | 1.2 | [MINOR] | Đã chốt | Vẫn khác | — |

#### T7

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-063 | Webhook転送 kênh 2 — sự kiện tag 制限到達 (action=3) không được forward | NEW-996 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-064 | 友だち情報管理 › 情報一覧 — 「chọn tất cả」 gửi is_check_all=1 thay mảng lineIds (一括削除 + CSV書き出し) | NEW-296 · NEW-297 · NEW-1209 · NEW-1261 · NEW-1258 · NEW-301 · NEW-1257 · NEW-1259 · NEW-1260 | 1.3 | [MINOR] | Đã chốt | Khớp một phần | F62-41 |
| K-065 | 一斉配信 絞り込み — lưu bộ lọc mang id filters_v2 của bot khác: không ghi đè, tạo dòng mới | NEW-565 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-42 |
| K-066 | 友だちリスト — tìm kiếm: %, _ so khớp nghĩa đen thay vì wildcard (cả 友だち一括アクション theo kết quả tìm) | NEW-472 · NEW-963 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-42 · §5 |

#### T8

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-067 | 決済連携 Stripe Connect — state đổi từ cờ 1/2 sang chuỗi ngẫu nhiên gắn phiên; state sai bị từ chối kèm alert | NEW-1161 · NEW-461 · NEW-460 · NEW-1162 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-43 |
| K-068 | Webhook Univapay STORE — xử lý theo charge lấy lại từ Univapay; body giả / charge không tồn tại / khác store bị từ chối | NEW-940 · NEW-941 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-069 | Webhook Univapay STORE — bot_id sai / bot chưa liên kết / không giải mã được → 404 | NEW-452 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-070 | Webhook Univapay (STORE + SYSTEM) — API Univapay lỗi / timeout / 5xx / 429 / key store sai → 503 + Chatwork, chưa ghi nhận thanh toán | NEW-1166 · NEW-942 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-071 | お支払い期間の変更 — huỷ chuyển khoản gia hạn lần 2 từ tab cũ không huỷ hợp đồng (EP-28 cancelTransfer) | NEW-229 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-072 | 契約詳細 → 解約 khi đang chờ chuyển khoản gia hạn (status_payment=4) — khôi phục cờ / hạn trước rồi mới 解約 | NEW-936 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-06 |
| K-073 | 契約情報・領収書 — gia hạn đang 入金待ち: nút 振込キャンセル hiện ở trạng thái disabled | NEW-1357 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-074 | 契約詳細 「次回決済日」 = expired_date_contract + 1 ngày | NEW-225 · NEW-232 · NEW-935 · NEW-441 · NEW-224 | 1.1 · ✅B | [MINOR] | Chốt một phần | Khớp | — |
| K-075 | Lưu thứ tự hợp đồng — id hợp đồng người khác → 403, order.* không phải số bị từ chối | NEW-459 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-26 |
| K-076 | Lệnh univapay:check_status_webhook — bỏ qua bot đã xoá | NEW-464 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |
| K-077 | Lệnh univapay:check_status_webhook — gộp 1 tin Chatwork / lượt, chỉ báo khi store chuyển 1 → 0, không báo lặp | NEW-465 · NEW-1205 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |

#### T9

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-078 | LIFF 商品販売 v2 — get-ucode lấy danh tính theo id_token, bỏ qua lineId client; token kênh khác bị từ chối | NEW-1064 · NEW-1065 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-44 · F62-45 |
| K-079 | LIFF 商品販売 v2 — get-ucode botId không tồn tại / không hợp lệ → 404 | NEW-9 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-45 · F62-44 |
| K-080 | イベント予約 LIFF public — chống IDOR, bắt buộc token chính chủ (cancel-v2 / change-booking / rollback / get-history-booking-app) | NEW-1108 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-46 · F62-47 · F62-48 |
| K-081 | イベント予約 LIFF — preview admin bị 403 khi update / cancel | NEW-1116 | 1.1 | [MAJOR] | Chốt một phần | Vẫn khác | F62-46 |
| K-082 | サロン / レッスン予約 LIFF public — history / detail / check-friend bắt credential; LIFF sai kênh / thiếu openid → 403 | NEW-1114 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-48 |
| K-083 | サロン / レッスン予約 thanh toán UnivaPay — get-info-card / create-customer đòi danh tính, bot lấy từ calendar | NEW-1115 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-084 | サロン予約 — 削除済み予約: cho gán / đổi staff (link phân công + EP-46) trên booking đã xoá | NEW-1098 · NEW-1099 · NEW-1100 · NEW-1101 · NEW-1102 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |

#### T10

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-085 | レッスン予約 予約システムの削除 — response gửi mã (EP-69) không còn trả mã; sai mã (EP-70) trả 422 | NEW-1023 | 1.3 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-086 | API gửi mã xoá lịch lesson / salon — lịch bot khác / không tồn tại / thiếu id trả 403/404/400; salon EP-43 cũng bỏ mã khỏi response | NEW-1024 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | — |

#### T13

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-087 | Chat 1:1 共有リンクをコピー — link 1:1 mở 友だち詳細 (my_page) thay vì màn chat 1:1 | NEW-1043 · NEW-1034 | 1.1 | [MAJOR] | Chốt một phần | Vẫn khác | F62-81 |
| K-088 | API app mobile gửi tin — bot không thuộc user / conversation không tồn tại trả 200 result:error | NEW-1053 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | F62-79 |
| K-089 | unblock-friend — listLineId chứa id của bot khác bị bỏ qua im lặng (không lỗi) | NEW-1045 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-090 | Bỏ chặn hội thoại nhóm LINE (グループチャット 「ブロック」 / chat-v3 「ブロック解除」) — không gọi LINE, không tạo tin 「ブロックを解除しました」 | NEW-1032 · NEW-1044 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-81 |
| K-091 | Chat 1:1 「テンプレート送信」 — template button thiếu tên nút trả HTTP 422 | NEW-1138 | 1.3 | [MAJOR] | Đã chốt | Vẫn khác | F62-79 |
| K-092 | トークリスト (チャット管理) modal trả lời — gửi text 5001 ký tự trả HTTP 422 | NEW-1140 | 1.3 | [MAJOR] | Đã chốt | Vẫn khác | F62-79 |
| K-093 | グループチャット gửi qua endpoint chat-v3 — hội thoại bị chặn trả 422, nhóm của bot khác 403/404 | NEW-1052 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-79 · F62-81 |
| K-094 | Chat 1:1 (chat-v3) gửi tin / ảnh khi LINE trả 500 — 424 + câu nhắc 「送信できたかどうかは、画面を再読み込みしてトーク履歴をご確認ください。」 | NEW-102 · NEW-917 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-79 |
| K-095 | Chat 1:1 (chat-v3) — hết 1000 tin gói Free trả HTTP 422 | NEW-1139 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-79 |
| K-096 | テスト送信 của 一斉配信 / ステップ配信 / シナリオ / リマインド配信 khi LINE lỗi — trả 424 | NEW-105 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-56 |
| K-097 | テンプレート — nút có nhãn mà thiếu action bị chặn ở UI và API (400 + câu mới) | NEW-1021 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | F62-69 |
| K-098 | テンプレート audio — template.duration lưu theo ms (spec cũ: giây) + lệnh template:recover-audio-duration --apply | NEW-65 · NEW-60 | ✅B | [MAJOR] | Đã chốt | Khớp | — |

#### T14

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-099 | API thống kê QR v2 (EP-16) — QR bot khác / thiếu id / ngày rác trả 404/4xx thay vì 500 | NEW-581 | 1.1 | [MAJOR] | Chốt một phần | Vẫn khác | F62-22 |
| K-100 | Admin home アカウント一覧 — mở tab mới ở nút thêm LOA trả phí bỏ qua confirm 未接続枠 | NEW-392 | 1.1 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-101 | Đăng ký tài khoản — path_intro đổi sang sp.html khi có cookie is_mobile=1 | NEW-645 | 1.1 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-102 | Màn gửi mail đặt lại mật khẩu — TC mở /reset_password nhưng chờ nhãn nút của /reset-password | NEW-484 | 1.1 | [MINOR] | Chưa chốt | Vẫn khác | F62-04 · F62-77 |
| K-103 | Admin home アカウント一覧 — nút thêm LOA (trả phí / 「フリープランでLINE公式アカウント追加」) thành link mở được tab mới | NEW-393 · NEW-395 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |
| K-104 | Header dropdown 操作アカウント切り替え — 「アカウント一覧」 thành link mở được tab / cửa sổ mới | NEW-388 · NEW-389 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |
| K-105 | Thêm / đổi LOA — bot tạm bị xoá khi chờ quét QR: step2-check-friend trả 404 bot_not_found, màn thất bại hiện ngay, dừng poll | NEW-306 · NEW-304 · NEW-307 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-59 |
| K-106 | API step2-check-friend — bot_id rỗng / sai kiểu / không tồn tại đều trả 404 bot_not_found | NEW-308 | ✅B | [MINOR] | Đã chốt | Vẫn khác | F62-59 |

#### T15

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-107 | MCP OAuth — gửi lại code đã dùng ở client C2, TC vẫn chấp nhận refresh của client C1 bị 400 | NEW-684 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | F62-12 |
| K-108 | Xoá bạn bè đã chặn — tiền đề tìm friend tự chặn ở 「ブロックした友だち」 (/basic/friendlist/block) | NEW-698 | 1.1 | [MINOR] | Đã chốt | Khớp | — |
| K-109 | Đặt lại mật khẩu (confirm_password) thu hồi refresh token MCP — tên action log + chia lô 500 | NEW-686 | 1.1 | [MINOR] | Chưa chốt | Vẫn khác | F62-09 |
| K-110 | API danh sách bạn bè chat — thiếu filterTypeFriend / filterFriendOrAnd vẫn 200, mặc định 'all' / 'or' | NEW-766 · NEW-765 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |

#### T16

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-111 | Salon コース作成・編集 — booking 予約確定 đã qua (kể cả qua đêm) không còn chặn xoá course | NEW-636 · NEW-634 | 1.1 | [MAJOR] | Chốt một phần | Khớp một phần | — |
| K-112 | レッスン予約 — API xoá course lesson chặn ở server (422) khi còn booking tương lai | NEW-904 | ✅B | [MAJOR] | Đã chốt | Vẫn khác | — |

#### T17

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-113 | Template V2 パネル・ボタン — lưu được 2+ panel × 4 nút và cập nhật panel/nút tại chỗ | NEW-223 | 1.1 | [MAJOR] | Chưa chốt | Vẫn khác | F62-69 |
| K-114 | 自動応答 — rule mới 'đứng cuối thư mục' (web + API app save-autoreply) | NEW-881 · NEW-252 | 1.1 | [MINOR] | Đã chốt | Khớp | F62-24 |
| K-115 | チャット管理 — tab mặc định khi mở màn: 「未確認のみ」 vs 「一覧」 | NEW-172 | 1.1 | [MINOR] | Chưa chốt | Vẫn khác | — |
| K-116 | download-file-chat11 — Chat 1:1 nhận luồng file (stream, header X-File-Name) thay JSON base64 | NEW-871 · NEW-187 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-70 |
| K-117 | download-file-chat11 — server media lỗi / treo trả 502 + 「ダウンロードに失敗しました。」 (thêm param stream=1) | NEW-870 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | F62-70 |

#### T19

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-118 | クロス分析 — 「分析対象人数」 bị đòi bằng số của 友だちリスト (bỏ qua friend chặn / bị chặn) | NEW-344 · NEW-278 | 1.2 | [MAJOR] | Đã chốt | Khớp | — |

#### T20

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-119 | 操作権限設定 — staff có quyền 操作権限設定 mở được màn phân quyền | NEW-679 | 1.1 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-120 | Đăng ký POST /register_v2 — mail đăng ký gửi sau khi trả response | NEW-641 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | — |
| K-121 | Màn hoàn tất đăng ký /register/success — tên 「新規登録３＞登録完了」 thay vì 「アカウント登録完了」 | NEW-639 · NEW-640 | 1.1 | [MINOR] | Chưa chốt | Vẫn khác | — |

#### T21

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-122 | Template V2 save-template — lưu bị từ chối trả HTTP 400 + 「保存できませんでした。」 | NEW-795 · NEW-1038 | 1.1 | [MAJOR] | Chưa chốt | Vẫn khác | F62-69 |

#### RG-AUTH-ADMIN

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-123 | スタッフ管理: lời mời chưa chấp nhận hiện dòng 「招待中 (…まで有効)」 trong danh sách | NEW-721 · NEW-722 | 1.1 | [MINOR] | Đã chốt | Khớp | F62-26 |
| K-124 | 配信エラー: câu xác nhận khi xoá 1 lỗi khác spec | NEW-739 | 1.1 | [MINOR] | Chưa chốt | Vẫn khác | — |

#### RG-BOOKING-PAYMENT

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-125 | サロン・面談予約 wizard 基本情報の入力 — スタッフタイプ chỉ 1 nhân viên × 1 ngày ca vẫn đi hết | NEW-163 | 1.1 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-126 | 商品販売 trang khách — item_code không tồn tại (SP đã xoá): câu báo vẫn là text cũ | NEW-401 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | F62-45 |
| K-127 | イベント予約 イベント編集 — chế độ duyệt (全承認 / リクエスト制) đặt ở tab 「詳細設定」 | NEW-251 · NEW-311 | 1.1 | [MINOR] | Đã chốt | Khớp | — |
| K-128 | サロン・面談予約 — 予約システムの削除: DB lịch 'đánh dấu xoá' (soft delete) | NEW-170 | 1.1 | [MINOR] | Chưa chốt | Vẫn khác | — |
| K-129 | サロン・面談予約 「店舗とスタッフの受付上限」 — giới hạn nhân viên mô tả là 'số booking / ngày' | NEW-169 | 1.1 | [MINOR] | Đã chốt | Khớp | — |

#### RG-FRIEND-FORM

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-130 | QRコードアクション — modal QRコード表示: URL hiển thị / copy dạng line.me/R/app | NEW-525 | 1.1 | [MAJOR] | Đã chốt | Vẫn khác | F62-22 |
| K-131 | データコピー — QRコードアクション được copy sang bot đích | NEW-541 | 1.1 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-132 | データコピー — 「コピーされるデータ」 hiện 15 nhóm (spec 13) + nhãn tab / nút khác spec | NEW-540 | 1.1 | [MINOR] | Chưa chốt | Vẫn khác | — |

#### RG-MESSAGING

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-133 | チャット設定 › 対応ステータス編集 — thêm mới qua modal + 「保存」, dòng mới ở đầu danh sách | NEW-118 | 1.2 | [MINOR] | Đã chốt | Vẫn khác | — |

#### SESSION

| Mã | Điểm khác spec | TC | Nhóm 06 | Mức | Leader | Spec hiện tại (24/11) | Mục 07 liên quan |
|---|---|---|---|---|---|---|---|
| K-134 | 商品販売 bản cũ (V1) /order-item/index — TC giả định trang mua V1 còn chạy | NEW-1338 · NEW-1336 · NEW-1335 | 1.1 | [MAJOR] | Chưa chốt | Vẫn khác | F62-44 · F62-45 |
| K-135 | Đổi email (アカウント設定) — email đích lưu Cache, xoá cache giữa 2 bước làm mã 'hết hạn' | NEW-1312 | 1.1 | [MAJOR] | Đã chốt | Vẫn khác | F62-07 · F62-11 |
| K-136 | API app salon save-staff-assignment — thao tác booking bot khác trả bot_invalid_setting (200) | NEW-1316 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-137 | Phiên / JWT app sau đổi mật khẩu, đổi email khi đang đăng nhập (アカウント設定 · đổi email) — TC để mở | NEW-1358 · NEW-371 · NEW-368 · NEW-993 · NEW-372 | 1.2 | [MAJOR] | Đã chốt | Vẫn khác | F62-07 · F62-09 · F62-13 |
| K-138 | 商品販売 v2 — mở lại URL sản phẩm đã bị xoá: câu báo | NEW-1337 | 1.2 | [MAJOR] | Đã chốt | Khớp | F62-44 · F62-45 |
| K-139 | Đổi email EP-21 — email đích phải đúng địa chỉ đã nhận mã + kiểm định dạng | NEW-1265 | 1.3 | [MAJOR] | Đã chốt | Vẫn khác | F62-07 |
| K-140 | Đăng ký qua /register_user_v2 — điểm vào wizard cũ + tên màn hoàn tất 「新規登録３＞登録完了」 | NEW-1264 · NEW-979 · NEW-980 · NEW-981 · NEW-638 | 1.3 | [MAJOR] | Chưa chốt | Vẫn khác | F62-04 |
| K-141 | アカウント設定 — lưu không đổi mật khẩu hiện 「保存しました。」 | NEW-1262 | 1.3 | [MAJOR] | Đã chốt | Vẫn khác | — |
| K-142 | CSV管理 — phiên không bot / thao tác csv của bot khác bị chặn 403 | NEW-1383 | ✅B | [MAJOR] | Đã chốt | Khớp | F62-22 |
| K-143 | チャット管理 「次へ」 — phân trang con trỏ thay offset khi có tin mới | NEW-1307 | 1.3 | [MINOR] | Chưa chốt | Vẫn khác | — |

### 3.3 Chi tiết từng điểm

#### T1

##### K-001 · Đổi email (マイページ · アカウント設定) — mã xác thực gửi tới email mới

| Mục | Nội dung |
|---|---|
| Màn / endpoint | マイページ /admin/my-page EP-07 send-email-verification · アカウント設定 /admin/setting POST /ajax/send-change-email-code (EP-20, cùng logic EP-07) |
| Task | T1 / SESSION |
| TC (dòng trong 06) | NEW-713 (L127) · NEW-925 (L126) · NEW-926 (L128) · NEW-1333 (L170) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Mã xác thực đổi email gửi tới email HIỆN TẠI, không phải email mới; EP-20 dùng cùng hàm với EP-07. |
| Nguồn spec | my-page/feature-spec.md:136 「⚠ Ma gui den EMAIL HIEN TAI, khong phai email moi」 · :415 BR-04 「Gui ma xac thuc den **email hien tai** (khong phai email moi)」 |
| So với spec hiện tại (24/11) | Khớp — my-page/feature-spec.md:136, :416 — mã gửi tới email mới (sửa theo Q23) |
| TC / code sprint | Mã gửi tới email MỚI; nhập mã thì đổi email thành công (NEW-1333 chủ yếu kiểm che email trong log, nhưng B3 khẳng định mã tới email mới). |
| Khác ở đâu | TC đọc mã ở hộp thư email mới; spec-features ghi mã tới email hiện tại. Phần không yêu cầu mật khẩu hiện tại đã khớp spec. |
| Ticket | Không có ticket nêu đổi người nhận mã (#45156 / #46270 không nêu) |
| Kết quả chạy | NEW-713 pass · NEW-926 pass · NEW-925 fail (bug #46508) · NEW-1333 error (bug #46308, #46387) |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống ở cả 4 dòng; thuộc Q23 — Leader chốt 22/11 (B) Theo TC: mã gửi email mới. spec-features my-page BR-04 vẫn ghi email hiện tại. |
| (A) Giữ spec | Giữ spec: mã tới email hiện tại → sửa expected 4 TC (và bước của NEW-191/923/1265/1300/1312/1358). |
| (B) Đổi spec theo TC | Đổi spec: mã tới email mới (xác minh quyền sở hữu) → sửa my-page BR-04 + feature-spec:136. |
| Mục 07 liên quan | F62-11 |
| Vì sao mục 07 liên quan chưa đủ | F62-11 chỉ nhắc 'mã gửi tới email mới' như phần đã khớp Q23; khía cạnh chính của mục là mật khẩu hiện tại, và F62-11 chỉ nói マイページ, không nói アカウント設定. Phân vân → not_covered. |

##### K-002 · /login-mobile — câu báo sai mật khẩu

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /login-mobile (web mobile) · POST /api/mobile/login · sau /change-password-mobile |
| Task | T1 |
| TC (dòng trong 06) | NEW-927 (L178) · NEW-370 (L179) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt 20/11: email chưa đăng ký hoặc sai mật khẩu → cùng 1 câu 「メールアドレス・パスワードに誤りがあります。」, áp cả /login-mobile. |
| Nguồn spec | memory reset-password-unregistered-email-message.md (Leader chốt 2026-11-20) · login-account/web/api-spec.md:139 EP-05 notice 「メールアドレス・パスワードに誤りがあります。」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Sai mật khẩu (kể cả mật khẩu cũ sau đặt lại) báo 「メールアドレス、もしくはパスワードが正しくありません。」 (câu của code nhánh). |
| Khác ở đâu | Câu lỗi TC chấm khác câu Leader đã chốt cho mọi màn đăng nhập, kể cả /login-mobile. |
| Ticket | #45150 · #45152 · #45156 AUTH-H2 |
| Kết quả chạy | NEW-370 pass · NEW-927 skip |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; trái quyết định Leader 20/11 (sec 1.2). |
| (A) Giữ spec | Theo Leader: sửa expected sang 「メールアドレス・パスワードに誤りがあります。」 và kiểm code /login-mobile trả đúng câu. |
| (B) Đổi spec theo TC | Giữ câu cũ → Leader phải đổi quyết định 20/11. |
| Mục 07 liên quan | F62-08 · F62-10 |
| Vì sao mục 07 liên quan chưa đủ | F62-08 nói token của change-password-mobile, F62-10 nói khoá đăng nhập khi sai nhiều lần; không mục nào nói câu báo sai mật khẩu ở /login-mobile. |

##### K-003 · GET /reset_password_v2 (EP-09) — token đã dùng / không khớp hiện màn link vô hiệu

| Mục | Nội dung |
|---|---|
| Màn / endpoint | GET /reset_password_v2 (EP-09, legacy) |
| Task | T1 |
| TC (dòng trong 06) | NEW-96 (L213) · NEW-1026 (L293) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-09 tìm user theo token, không kiểm hạn, luôn trả view reset_password_v2 (token không khớp → form gửi mail); không có nhánh màn lỗi. |
| Nguồn spec | login-account/web/api-spec.md:196 「EP-09: Tìm user theo token, không kiểm tra hạn, trả auth.reset_password_v2」 · feature-spec.md:387 S-03 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Token đã dùng hoặc token không khớp (kể cả ?token[]=x) → màn link vô hiệu 「このページは古いURLから開かれた無効なページです。…」 (SCR-LU-07), không 500, không lộ email. |
| Khác ở đâu | Spec EP-09 không có màn lỗi; TC kỳ vọng màn link vô hiệu. /reset_password (EP-08) và /reset-password (EP-28) ra màn lỗi thì khớp spec. |
| Ticket | #45156 · #45503 (bug 5337) |
| Kết quả chạy | NEW-96 pass · NEW-1026 pass (bug #45503) |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec EP-09 → sửa B2: /reset_password_v2 hiện form gửi mail, không 500. |
| (B) Đổi spec theo TC | Đổi spec EP-09 theo #45156: token sai / đã dùng → view lỗi như EP-08. |
| Mục 07 liên quan | F62-08 |
| Vì sao mục 07 liên quan chưa đủ | F62-08 nói token sai / đã dùng của route app change-password-mobile, khác endpoint /reset_password_v2. |

##### K-004 · POST /confirm_password (EP-12) — token đã dùng / chuỗi sai trả 410 + chuyển màn link vô hiệu

| Mục | Nội dung |
|---|---|
| Màn / endpoint | SCR-LGN-09 step 3 · POST /confirm_password (EP-12) |
| Task | T1 |
| TC (dòng trong 06) | NEW-93 (L214) · NEW-1027 (L222) · NEW-1025 (L231) · NEW-197 (L242) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Token không tồn tại (đã dùng ⇒ reset_token=NULL, hoặc chuỗi sai) rơi vào rule exists → 422 errors.token 「このページは古いURLから開かれた無効なページです。…」, lỗi hiện ngay trên form, không chuyển màn; EP-12 không có mã 410. |
| Nguồn spec | login-account/web/api-spec.md:237 「token ｜ required｜exists:users,reset_token — lỗi「このページは古いURLから開かれた無効なページです。…」」 · :245 「Validate fail ｜ 422 ｜ {'errors': {...}}」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Token đã dùng (2 tab, gửi lại) hoặc chuỗi sai → HTTP 410, FE tự chuyển sang màn link vô hiệu (SCR-LU-07); mật khẩu không đổi. |
| Khác ở đâu | Lệch mã HTTP (422 → 410) và cách hiển thị (lỗi trên form → chuyển màn). Ý 'không dùng lại được, mật khẩu giữ nguyên' khớp. |
| Ticket | #45156 AUTH-H2 · #44098 · #45503 |
| Kết quả chạy | Cả 4 pass (NEW-1025 kèm bug #45503) |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec: 422 errors.token + lỗi trên form → sửa expected. |
| (B) Đổi spec theo TC | Đổi spec EP-12 theo #44098/#45156: token sai / đã dùng → 410 + chuyển màn link vô hiệu. |
| Mục 07 liên quan | F62-08 |
| Vì sao mục 07 liên quan chưa đủ | F62-08 nói lỗi token của route app change-password-mobile, khác endpoint /confirm_password. |

##### K-005 · POST /confirm_password (EP-12) — token quá 24h trả 410 + màn link vô hiệu thay câu 「リンクの有効期限が切れました」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | SCR-LGN-04 / SCR-LGN-09 step 3 · POST /confirm_password (EP-12) |
| Task | T1 |
| TC (dòng trong 06) | NEW-922 (L227) · NEW-98 (L228) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Token quá 24h → 422 + errors.token 「リンクの有効期限が切れました。お手数ですが、再度パスワード再設定のお手続きをお願いします。」 hiện dưới form, không chuyển màn. |
| Nguồn spec | login-account/web/api-spec.md:246 「Token quá 24h → 422 {'errors': {'token': ['リンクの有効期限が切れました。お手数ですが、再度パスワード再設定のお手続きをお願いします。']}}」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Hết hạn → 410, trang tự chuyển sang màn link vô hiệu 「このページは古いURLから開かれた無効なページです。…」 (SCR-LU-07); không hiện màn hoàn tất. |
| Khác ở đâu | Khác cả mã HTTP (422 → 410), câu báo (「リンクの有効期限…」 → 「このページは古いURL…」) và cách hiển thị (chuyển màn). |
| Ticket | #44098 (D-7) |
| Kết quả chạy | Cả 2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec → B2 = 422 + 「リンクの有効期限が切れました。…」 trên form. |
| (B) Đổi spec theo TC | Đổi spec theo #44098: token hết hạn → 410 + chuyển màn link vô hiệu. |
| Mục 07 liên quan | F62-08 |
| Vì sao mục 07 liên quan chưa đủ | F62-08 nói token quá 24h ra màn link vô hiệu ở route app change-password-mobile, khác endpoint /confirm_password. |

##### K-006 · 2FA đang chờ mã — tab khác bị đưa qua /logout vẫn giữ bước chờ

| Mục | Nội dung |
|---|---|
| Màn / endpoint | SCR-LGN-03a · /admin/home (AdminAccess) → GET /logout (EP-20) · POST /auth-code-login (EP-07) |
| Task | T1 · X-OTHER |
| TC (dòng trong 06) | NEW-43 (L215) · NEW-933 (L221) · NEW-984 (L289) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | /logout chạy Auth::logout + Session::flush ⇒ mất user_id chờ 2FA; nhập mã đúng sau đó bị 422 「認証コードが間違っています。」, phải đăng nhập lại. |
| Nguồn spec | login-account/feature-spec.md:144 「Auth::logout(), Session::flush(), giữ lại cờ mời staff」 · web/api-spec.md:173 「Không có session / mã sai → 422 認証コードが間違っています。」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mở trang quản trị ở tab khác (bị đưa về đăng nhập) rồi nhập mã đúng vẫn vào được trang quản trị, không báo hết hạn (cần bản sửa bug #45357). |
| Khác ở đâu | Spec làm mất phiên chờ 2FA khi qua /logout; TC kỳ vọng phiên chờ được giữ. |
| Ticket | #45150 · bug #45357 · #45357 (commit b0a1d1b7e1) |
| Kết quả chạy | Cả 2 pass (NEW-43 kèm bug #45357) · pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — Q4 có nhắc NEW-43 'chờ 2FA sau /logout' nhưng quyết định Q4 ngày 22/11 không nói phần này. · Chưa chốt (Q4 nêu 'chờ 2FA sau /logout' còn treo, quyết định 22/11 chưa nói phần này) |
| (A) Giữ spec | Giữ spec → mã đúng sau khi qua /logout báo 422 mã sai, đăng nhập lại từ đầu. |
| (B) Đổi spec theo TC | Duyệt giữ bước chờ 2FA khi tab khác bị đưa qua /logout → cập nhật login-account §2.4/EP-20. |
| Mục 07 liên quan | F62-01 · F62-03 |
| Vì sao mục 07 liên quan chưa đủ | F62-01 (hạn mã) và F62-03 (câu báo lỗi 2FA) cùng màn 2FA nhưng không nói việc giữ phiên chờ khi qua /logout. |
| Gộp từ | A-11 + B-17 (mã nháp của lần đối chiếu) |

##### K-007 · 2FA V1 send-code-two-factor-verify / check-verify-code — không phát mã nữa (S-02)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /ajax/send-code-two-factor-verify (EP-23) · POST /ajax/check-verify-code (EP-24) |
| Task | T1 |
| TC (dòng trong 06) | NEW-893 (L217) · NEW-196 (L218) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-23 nhận email bất kỳ, sinh mã cho user id, gửi tới email truyền lên, trả status true + user_id Hashids, ghi đè mã 2FA của nạn nhân; EP-24 với hashid + mã đó → đăng nhập (lỗ hổng S-02 còn). |
| Nguồn spec | login-account/web/api-spec.md:319 EP-23 「email (bất kỳ). Tạo mã … gửi tới email truyền lên. Trả {'status': true, 'user_id': <Hashids>, …}」 · feature-spec.md:385 S-02 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | EP-23 trả status=false, không phát mã, không gửi mail; không thể thành phiên của user khác. |
| Khác ở đâu | TC: endpoint 2FA V1 không còn phát mã. Spec: vẫn phát mã tới email tuỳ ý, status true. B3/B4 (mã sai không đăng nhập) khớp. |
| Ticket | #45150 AUTH-C1 |
| Kết quả chạy | Cả 2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (không thuộc Q nào). |
| (A) Giữ spec | Giữ spec (S-02 còn) → sửa B1/B2. |
| (B) Đổi spec theo TC | Đổi spec theo #45150 AUTH-C1: EP-23 luôn status=false, chỉ dùng phiên chờ → cập nhật S-02 thành đã sửa. |
| Mục 07 liên quan | F62-01 |
| Vì sao mục 07 liên quan chưa đủ | F62-01 chỉ nhắc EP-24 V1 legacy trong ngữ cảnh hạn mã 10 phút, không nói việc phát mã của EP-23. |

##### K-008 · URL 2FA System Admin V1 cũ (EP-21 / EP-22) chuyển về /verify-code-login

| Mục | Nội dung |
|---|---|
| Màn / endpoint | GET /view-send-code-two-factor-verify/{id} (EP-21) · /enter-verify-code/{id} (EP-22) |
| Task | T1 |
| TC (dòng trong 06) | NEW-48 (L234) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-21 hiện màn chọn email nhận mã (dropdown); EP-22 hiện màn nhập mã V1, user không tồn tại → 404; chữ trên /verify-code-login là 「メール記載の認証コードをご入力ください」. |
| Nguồn spec | login-account/web/api-spec.md:318 EP-21 「render admin.two-factory-verify.send_code với danh sách email nhận mã」 · :320 EP-22 「Render enter_code_v2; user không tồn tại → 404」 · ui-spec.md:142 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | 2 URL cũ chuyển về màn nhập mã chung /verify-code-login với 「認証メールが送信されました」; không dropdown 「認証メール」, không gửi mail. |
| Khác ở đâu | TC gỡ 2 màn 2FA V1 và đổi chữ trên màn nhập mã; spec vẫn có 2 màn V1 và câu khác. |
| Ticket | #45150 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — Q4 có liệt kê NEW-48 nhưng quyết định Q4 không nói màn 2FA V1 EP-21/22. |
| (A) Giữ spec | Giữ spec → sửa B1/B2 (lỗ hổng S-02 xử lý riêng). |
| (B) Đổi spec theo TC | Gỡ màn 2FA V1, chuyển về /verify-code-login → cập nhật EP-21/22 + câu chữ màn. |
| Mục 07 liên quan | F62-01 |
| Vì sao mục 07 liên quan chưa đủ | F62-01 nói hạn mã 2FA, không nói 2 URL màn V1 EP-21/22. |

##### K-009 · Đổi email EP-20/21 — định danh theo phiên, chưa đăng nhập trả 401 (AUTH-C2)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /ajax/send-change-email-code (EP-20) · /ajax/validate-code-change-email (EP-21) |
| Task | T1 |
| TC (dòng trong 06) | NEW-923 (L219) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-20/21 lấy userId từ request, không đối chiếu người đang đăng nhập, không có nhánh 401 ⇒ A đổi được email của B. Câu 401 chuẩn của check_login là 「ログインが必要です。再度ログインしてください。」. |
| Nguồn spec | my-page/web/api-spec.md:441 EP-20 「Request params: userId (int), email」 · :451 EP-21 「userId, code, email」 · login-account/web/logic-spec.md:156 câu 401 chuẩn |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Chưa đăng nhập → 401 JSON 「Send code verify failed. Please, login again」, không gửi mail; userId client bị bỏ qua, chỉ email của người đang đăng nhập đổi. |
| Khác ở đâu | Sửa lỗ hổng AUTH-C2 là đổi hành vi so với spec; câu 401 cũng khác câu chuẩn của check_login. B3 còn khẳng định mã tới email mới (xem A-01). |
| Ticket | #45156 AUTH-C2 · bug #45986 |
| Kết quả chạy | pass · bug #45986 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (Q23 chỉ liên quan ý mã tới email mới ở B3). |
| (A) Giữ spec | Giữ spec = giữ lỗ hổng (không khuyến nghị). |
| (B) Đổi spec theo TC | Duyệt định danh theo phiên + 401; chốt câu 401 (「ログインが必要です。…」 hay 「Send code verify failed…」) → cập nhật my-page EP-20/21. |
| Mục 07 liên quan | F62-07 · F62-11 |
| Vì sao mục 07 liên quan chưa đủ | F62-07 nói /ajax/check-code-auth-delete, F62-11 nói mật khẩu hiện tại ở マイページ; không mục nào nói 401 / bỏ userId client ở EP-20/21. |

##### K-010 · GET /logout từ site khác (Sec-Fetch-Site: cross-site) không đăng xuất

| Mục | Nội dung |
|---|---|
| Màn / endpoint | GET /logout (EP-20) |
| Task | T1 |
| TC (dòng trong 06) | NEW-198 (L220) · NEW-136 (L245) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-20 GET /logout luôn Auth::logout + Session::flush rồi 302 login, không kiểm Sec-Fetch-Site / nguồn request. |
| Nguồn spec | login-account/web/api-spec.md:304-312 EP-20 GET /logout: '3. Auth::logout(); giữ cờ invite; Session::flush(); khôi phục cờ invite. 4. 302 login' · feature-spec.md:144 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Request cross-site (link đặt ở site khác) không huỷ phiên; người dùng vẫn đăng nhập, mở trang quản trị bình thường. |
| Khác ở đâu | Spec: mọi GET /logout đều đăng xuất; TC: cross-site thì không. Same-origin khớp. |
| Ticket | #45163 (diff: logout chặn GET Sec-Fetch-Site cross-site) |
| Kết quả chạy | Cả 2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec: GET /logout luôn đăng xuất → sửa expected thành bị đăng xuất. |
| (B) Đổi spec theo TC | Đổi spec theo #45163: GET /logout cross-site không đăng xuất → cập nhật EP-20, BR-18. |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói /logout. |

##### K-011 · POST /logout + CSRF

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /logout (routes /logout match GET\|POST) |
| Task | T1 |
| TC (dòng trong 06) | NEW-199 (L244) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Chỉ có route GET /logout (EP-20); không có POST /logout. |
| Nguồn spec | login-account/web/api-spec.md:47 'EP-20 ｜ GET ｜ /logout' (29 endpoint, không có POST /logout) · feature-spec.md:300 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | POST /logout thiếu token → 419; có token → đăng xuất, 302 về đăng nhập. |
| Khác ở đâu | TC coi /logout nhận cả POST; spec không có route POST nên không đăng xuất, không phải 419/302. |
| Ticket | #45163 (diff: routes /logout match GET｜POST) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec: chỉ GET → bỏ / sửa TC. |
| (B) Đổi spec theo TC | Đổi spec theo #45163: thêm POST /logout (bắt CSRF) vào EP-20. |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói /logout. |

##### K-012 · LINE Login callback — client id/secret lấy từ cấu hình (S-10)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | GET /line/callback/redirect-login (EP-25) |
| Task | T1 |
| TC (dòng trong 06) | NEW-193 (L224) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | client_id / client_secret của LINE Login vẫn viết cứng trong UserController (S-10). |
| Nguồn spec | login-account/web/api-spec.md:327 EP-25: client_id / client_secret '… vẫn hardcode (dòng 2928-2929)' · feature-spec.md:394 S-10 'LINE OAuth client_id/secret … fallback hardcode' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | loginLine đọc LINE_LOGIN_CLIENT_ID/SECRET từ config, secret viết cứng cũ không còn; callback lỗi không lộ secret. |
| Khác ở đâu | TC: credentials lấy từ config; spec: viết cứng. |
| Ticket | #45150 (SEC-02 spec cũ) · bug #45985 |
| Kết quả chạy | skip · bug #45985 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (không thuộc Q nào). |
| (A) Giữ spec | Giữ spec (hardcode) → TC chỉ giữ phần 'không lộ secret', bỏ phần 'dùng config'. |
| (B) Đổi spec theo TC | Đổi spec theo #45150: credentials lấy từ config services.line_login → cập nhật EP-25, đóng S-10. |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói LINE Login callback. |

##### K-013 · Link cũ /change_password?token= (EP-14) — chuyển sang /reset-password (V3) và kiểm token / hạn 24h

| Mục | Nội dung |
|---|---|
| Màn / endpoint | SCR-LGN-06 · GET /change_password (EP-14) · POST /change_password (EP-16) → /reset-password (EP-28) |
| Task | T1 |
| TC (dòng trong 06) | NEW-95 (L225) · NEW-911 (L226) · NEW-201 (L296) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | GET /change_password luôn render form V1 「新しいパスワード」 (không kiểm token khi GET), submit thì tự đăng nhập; POST không kiểm hạn ⇒ quá 24h vẫn đặt lại được. |
| Nguồn spec | login-account/web/api-spec.md:262 「EP-14 GET /change_password → view('auth.change_password') (không kiểm tra token khi GET)」 · :278 EP-16 'không kiểm tra hạn' · ui-spec.md:169 SCR-LGN-06 「Thành công → tự đăng nhập」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | GET /change_password chuyển /reset-password?token (màn V3); token sai → màn link vô hiệu; quá 24h bị chặn; không còn màn V1 tự đăng nhập. |
| Khác ở đâu | Spec vẫn có màn V1 cho mọi token và không kiểm hạn; TC chuyển sang V3 và chặn token sai / quá hạn. |
| Ticket | #44081 (mục 1) · #45156 |
| Kết quả chạy | Cả 3 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec (màn V1 còn) → sửa B1–B3 / bỏ đoạn 'sau đó sang màn link vô hiệu'. |
| (B) Đổi spec theo TC | Đổi spec theo #44081: EP-14 redirect /reset-password?token, kiểm hạn 24h → cập nhật EP-14, Luồng 4, BR-16. |
| Mục 07 liên quan | F62-09 |
| Vì sao mục 07 liên quan chưa đủ | F62-09 nói /change_password đặt lại thành công thì tự đăng nhập (mốc 2 như base) — khác khía cạnh (định tuyến GET + kiểm token). Cần đối chiếu ý 'không còn màn V1 tự đăng nhập' của NEW-95 với F62-09 mốc 2. |

##### K-014 · POST /postReset (V1) — link trong mail đặt lại trỏ /reset-password (V3)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /postReset (EP-10) → mail 「【ご確認】パスワード再設定のご連絡」 → màn đặt lại |
| Task | T1 |
| TC (dòng trong 06) | #38339 (L236) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Mail V1 chứa link /change_password?token=… mở màn V1, không kiểm hạn, đổi xong tự đăng nhập. |
| Nguồn spec | login-account/web/api-spec.md:209 EP-10 「mail link `/change_password?token=…` qua `ResetPassword::resetPassword` → 302 `resetPasswordSuccess`」 · feature-spec.md:136 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mail chứa link /reset-password?token=… mở màn 「新しいパスワードを設定してください」 (V3) với email tài khoản. |
| Khác ở đâu | TC: mail của V1 trỏ màn V3; spec: trỏ /change_password (V1). B3 (302 + CSRF) khớp. |
| Ticket | #44081 · #45156 · #45163 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12 — #38339 ghi lệch). |
| (A) Giữ spec | Giữ spec: link V1 vẫn /change_password → sửa B4/B5. |
| (B) Đổi spec theo TC | Đổi spec theo #44081/#45156: mọi mail đặt lại trỏ V3 (24h) → cập nhật login-account EP-10/S-05. |
| Mục 07 liên quan | F62-04 |
| Vì sao mục 07 liên quan chưa đủ | F62-04 nói giới hạn số lần gửi mail đặt lại, không nói link trong mail. |

##### K-015 · Đăng nhập hộ (login-by-id) — key_login chỉ dùng 1 lần / 1 phiên

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Đăng nhập hộ login-by-id (key_login, System Admin) |
| Task | T1 |
| TC (dòng trong 06) | NEW-147 (L229) · NEW-1194 (L297) · NEW-932 (L299) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | key_login hiệu lực 3 giờ, không nói dùng một lần ⇒ dùng lại / dùng đồng thời trong hạn đều đăng nhập được. |
| Nguồn spec | login-user/web/logic-spec.md:143 「generateKeyLogin(User $user) — tạo key_login có hiệu lực 3 giờ cho luồng login-by-id」 · login-user/db/db-mapping.md:54 「hiệu lực 3 giờ」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Lần dùng thứ 2 / phiên thứ 2 bị chuyển về /login; chỉ 1 phiên thành công từ 1 token. (Phần không log token ở NEW-932 khớp.) |
| Khác ở đâu | Spec cho dùng lại trong 3 giờ; TC chỉ cho dùng 1 lần. Ảnh hưởng vận hành System Admin (không mở lại / bookmark link đăng nhập hộ). |
| Ticket | #45167 (AUTH-H1) |
| Kết quả chạy | Cả 3 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — Q4 chỉ chốt hạn token đăng nhập hộ 3h theo spec (A), không nói dùng 1 lần. |
| (A) Giữ spec | Giữ spec: key_login dùng lại được trong 3 giờ → sửa TC. (Dòng 06 NEW-147 ghi ý này ở cột (B); cột (A) ghi 'Chấp nhận link một lần' — 2 cột có vẻ bị đảo.) |
| (B) Đổi spec theo TC | Đổi spec theo #45167: token đăng nhập hộ dùng 1 lần (+ TTL theo NEW-190). |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói đăng nhập hộ. |

##### K-016 · Token đặt lại mật khẩu lưu dạng băm — link phát trước deploy mất hiệu lực

| Mục | Nội dung |
|---|---|
| Màn / endpoint | SCR-LGN-09 · POST /post_reset_v2 (EP-11) · GET /reset-password?token (EP-28) |
| Task | T1 |
| TC (dòng trong 06) | #38223 (L240) · NEW-99 (L230) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | reset_token lưu plain text (1 token/user), trùng token trên link; link còn hạn mở step 3. |
| Nguồn spec | login-account/feature-spec.md:126 「UPDATE users.reset_token = RandomString(80).timestamp.user_id (plain text)」 · :260 BR-11 「plain text, 1 token/user」 · web/api-spec.md:343 「Còn hạn → view reset-password-v3 → step 3」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | DB lưu token băm (tra theo sha256), khác token trên link; link dạng cũ (plain) còn hạn thì ra màn link không hợp lệ, không 500. |
| Khác ở đâu | Spec lưu thô nên link cũ còn hạn vẫn dùng được; TC lưu băm nên mọi link phát trong 24h trước deploy mất hiệu lực với khách. |
| Ticket | #45156 / #44081 (NEW-99 note: 'cần human xác nhận chấp nhận hành vi này') |
| Kết quả chạy | Cả 2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec (plain text, link cũ dùng được) → bỏ ý băm. |
| (B) Đổi spec theo TC | Đổi spec theo #45156: lưu băm, cập nhật BR-11/S-05; chấp nhận link cũ mất hiệu lực khi deploy (cần thông báo khách). |
| Mục 07 liên quan | F62-77 |
| Vì sao mục 07 liên quan chưa đủ | F62-77 cùng EP-11 post_reset_v2 nhưng nói email chưa đăng ký → 422, không nói cách lưu token. |

##### K-017 · POST /login V1 lỗi — không flash mật khẩu vào old input / session (AUTH-M5)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /login (EP-03, V1) |
| Task | T1 |
| TC (dòng trong 06) | NEW-894 (L232) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Nhánh sai thông tin 302 back kèm notice và flash cả password vào old input (nằm trong session). |
| Nguồn spec | login-account/web/api-spec.md:101 EP-03 'Sai thông tin ｜ 302 back, notice「メールアドレス、もしくはパスワードが正しくありません。」(kèm password trong old input)' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Trang trả về không chứa mật khẩu đã nhập (ô mật khẩu rỗng); session và HTML không có chuỗi mật khẩu. |
| Khác ở đâu | Spec flash password vào old input; TC loại password khỏi old input / session. |
| Ticket | #45150 AUTH-M5 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec → sửa TC. |
| (B) Đổi spec theo TC | Đổi spec theo #45150 AUTH-M5: withInput except password ở EP-03 (và EP-16). |
| Mục 07 liên quan | F62-78 · F62-10 |
| Vì sao mục 07 liên quan chưa đủ | F62-78 cùng POST /login V1 nhưng nói PASS_LOGIN; F62-10 nói khoá khi sai nhiều lần. |

##### K-018 · Cookie phiên — Secure bật mặc định khi không đặt SESSION_SECURE_COOKIE

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Cookie phiên (Set-Cookie) sau GET /login · POST /login-v2 — config/session.php |
| Task | T1 |
| TC (dòng trong 06) | NEW-415 (L233) · NEW-409 (L239) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | secure = env(...,false) ⇒ mặc định không có Secure, đăng nhập qua HTTP bình thường; http_only=true; same_site=null. |
| Nguồn spec | login-account/web/logic-spec.md:167 'secure = env(...,false), http_only=true, same_site=null' · feature-spec.md:395 S-11 'cookie secure mặc định false' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Không đặt env → Set-Cookie phiên có Secure (mặc định true); trên HTTP mất phiên là đúng thiết kế. NEW-409 kiểm thêm SameSite=Lax cho cookie phiên và XSRF-TOKEN (xem A-27). |
| Khác ở đâu | Spec mặc định Secure tắt; TC mặc định Secure bật. HttpOnly khớp. |
| Ticket | #45163 (config/session.php secure mặc định true) |
| Kết quả chạy | Cả 2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (không thuộc Q nào). |
| (A) Giữ spec | Giữ spec → sửa expected (không Secure, phiên giữ được trên HTTP). |
| (B) Đổi spec theo TC | Đổi spec theo #45163: secure mặc định true → cập nhật logic-spec mục session, sửa S-11. |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói thuộc tính cookie phiên. |

##### K-019 · Cookie phiên — SameSite=Lax

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Cookie phiên (Set-Cookie) sau GET /login · POST /login-v2 — config/session.php |
| Task | T1 |
| TC (dòng trong 06) | NEW-140 (L238) · NEW-410 (L294) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | same_site=null ⇒ cookie phiên không có thuộc tính SameSite. |
| Nguồn spec | login-account/web/logic-spec.md:167 'secure = env(...,false), http_only=true, same_site=null' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Cookie phiên có SameSite=Lax (NEW-140 kèm Secure; NEW-410 local HTTP: Secure trống do env ghi đè false). |
| Khác ở đâu | Spec không đặt SameSite; TC đòi SameSite=Lax. NEW-140 còn kỳ vọng Secure bật mặc định (cùng ý A-26); NEW-409 (xếp ở A-26) cũng kỳ vọng SameSite=Lax. |
| Ticket | #45163 |
| Kết quả chạy | Cả 2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (không thuộc Q nào). |
| (A) Giữ spec | Giữ spec → bỏ 'SameSite = Lax' khỏi expected. |
| (B) Đổi spec theo TC | Đổi spec theo #45163: same_site 'lax' — cần rà luồng cross-site (LINE callback, nhúng iframe). |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói thuộc tính cookie phiên. |

##### K-020 · POST /login V1 — bắt 2FA, chưa có phiên trước khi nhập mã (S-09)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /login (EP-03, V1 legacy) |
| Task | T1 |
| TC (dòng trong 06) | NEW-195 (L235) · NEW-892 (L237) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | V1 không xét 2FA cho user thường → đăng nhập luôn, 302 adminIndex/botAdd; role -1 đăng nhập đầy đủ + cookie remember trước rồi mới sang màn V1 chọn email (lỗ hổng S-09). |
| Nguồn spec | login-account/web/api-spec.md:103-104 「Thành công, không có bot_contracts → 302 botAdd」「Thành công → 302 adminIndex」 · :102 「Thành công role -1 → 302 viewSendCodeTwoFactorVerify … đã Auth đăng nhập trước khi qua 2FA」 · feature-spec.md:388 S-09 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | User bật 2FA và System Admin qua V1 đều 302 tới /verify-code-login, chưa đăng nhập, không có cookie remember_web_*; nhập mã qua /auth-code-login. |
| Khác ở đâu | Spec: V1 bỏ qua 2FA (user thường) hoặc đăng nhập trước 2FA (role -1). TC: V1 bắt 2FA như V2. |
| Ticket | #45150 (SEC-07, AUTH-C4) |
| Kết quả chạy | Cả 2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (không thuộc Q nào). |
| (A) Giữ spec | Giữ spec (S-09 còn) → sửa TC. |
| (B) Đổi spec theo TC | Đổi spec theo #45150: V1 bắt 2FA như V2 → cập nhật login-account EP-03 / S-09. |
| Mục 07 liên quan | F62-01 · F62-78 |
| Vì sao mục 07 liên quan chưa đủ | F62-01 nói hạn mã 2FA của super admin, F62-78 cùng POST /login V1 nhưng nói PASS_LOGIN; không mục nào nói V1 bỏ qua 2FA. |

##### K-021 · Đăng nhập tài khoản chưa kích hoạt + sai mật khẩu — báo lỗi chung

| Mục | Nội dung |
|---|---|
| Màn / endpoint | SCR-LGN-01 · POST /login-v2 (EP-05) |
| Task | T1 |
| TC (dòng trong 06) | NEW-37 (L241) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | is_active=0 được kiểm trước mật khẩu → mật khẩu sai vẫn redirect /account/resend-email/{email} (S-06). |
| Nguồn spec | login-account/feature-spec.md:251 BR-02 「is_active = 0 kiểm tra trước mật khẩu → redirect trang gửi lại mail kích hoạt」 · :155 「is_active = 0 (không cần mật khẩu đúng) → 200 redirect /account/resend-email/{email}」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Báo 「メールアドレス・パスワードに誤りがあります。」 như sai mật khẩu thường, không chuyển màn tài khoản chưa kích hoạt. |
| Khác ở đâu | Spec xét kích hoạt trước mật khẩu; TC xét mật khẩu trước. Thêm: theo FA-039 đăng ký không tạo được user inactive → tiền đề phải dựng is_active=0 bằng DB. |
| Ticket | #45150 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec BR-02 (S-06 còn) → sửa B1. |
| (B) Đổi spec theo TC | Đổi spec theo #45150: kiểm mật khẩu trước is_active. |
| Mục 07 liên quan | F62-04 · F62-10 |
| Vì sao mục 07 liên quan chưa đủ | F62-04 nói gửi lại mail kích hoạt, F62-10 nói khoá khi sai nhiều lần; không mục nào nói thứ tự kiểm is_active / mật khẩu. |

##### K-022 · Đăng nhập tài khoản is_deleted=1 bị chặn

| Mục | Nội dung |
|---|---|
| Màn / endpoint | SCR-LGN-01 · POST /login-v2 (EP-05) |
| Task | T1 |
| TC (dòng trong 06) | NEW-41 (L243) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | users.is_deleted không được kiểm khi đăng nhập (câu hỏi mở #6: có chủ ý?). |
| Nguồn spec | login-account/feature-spec.md:270 BR-21 「users.is_deleted không được kiểm tra khi đăng nhập」 · :374 câu hỏi mở #6 「có chủ ý?」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Tài khoản is_deleted=1 không đăng nhập được, báo lỗi sai thông tin. |
| Khác ở đâu | TC theo spec cũ login-user BR-06 chặn is_deleted; spec mới không kiểm ⇒ đăng nhập bình thường. |
| Ticket | #45150 (TC tự nêu, note thừa nhận chưa chắc thuộc phạm vi) · bug #45421 |
| Kết quả chạy | pass · bug #45421 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (không thuộc Q nào). |
| (A) Giữ spec | Giữ spec BR-21 → sửa B1, xử lý #45421. |
| (B) Đổi spec theo TC | Đổi spec: chặn is_deleted=1 khi đăng nhập (trả lời câu hỏi mở #6). |
| Mục 07 liên quan | F62-10 |
| Vì sao mục 07 liên quan chưa đủ | F62-10 cùng màn đăng nhập nhưng nói khoá khi sai nhiều lần. |

##### K-023 · Mã 2FA chỉ dùng một lần

| Mục | Nội dung |
|---|---|
| Màn / endpoint | SCR-LGN-03a · POST /auth-code-login (EP-07) |
| Task | T1 |
| TC (dòng trong 06) | NEW-47 (L379) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Mã không bị xoá sau khi dùng; dùng lại được trong 24h nếu còn session; không giới hạn lần thử. |
| Nguồn spec | login-account/web/api-spec.md:177 「Mã không bị xoá sau khi dùng (có thể dùng lại trong 24h nếu còn session)」 · feature-spec.md:253 BR-04 「không xoá sau dùng; không giới hạn lần thử」 |
| So với spec hiện tại (24/11) | Khớp — login-account/feature-spec.md:253 BR-04 — mã 2FA dùng 1 lần (sửa theo Q4) |
| TC / code sprint | Mã đã dùng mất hiệu lực; trình duyệt còn session chờ nhập lại mã đó bị báo mã sai / hết hiệu lực, vẫn chưa đăng nhập. |
| Khác ở đâu | Spec cho dùng lại mã trong 24h; TC chỉ cho dùng 1 lần. |
| Ticket | #45150 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC — 2FA mã dùng 1 lần (sửa login BR-04/S-08), Leader 22/11 (Q4). |
| (A) Giữ spec | Giữ BR-04 → sửa B5 (A đăng nhập được). |
| (B) Đổi spec theo TC | Mã dùng 1 lần → cập nhật login-account BR-04 / S-08. |
| Mục 07 liên quan | F62-01 · F62-02 · F62-03 |
| Vì sao mục 07 liên quan chưa đủ | F62-01/02/03 cùng màn 2FA nhưng nói hạn mã, nhập sai nhiều lần, câu báo lỗi — không nói mã dùng 1 lần. |

##### K-024 · Mã thao tác send-auth-code / check-code-auth-delete — bỏ id client, bắt đăng nhập

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /ajax/send-auth-code (EP-17) · /ajax/check-code-auth-delete (EP-18) |
| Task | T1 |
| TC (dòng trong 06) | NEW-192 (L292) · NEW-924 (L298) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-17 nhận id (User ID), email luôn lấy từ user theo id đó; EP-18 nhận user_id client; middleware chỉ web, không yêu cầu đăng nhập. |
| Nguồn spec | my-page/web/api-spec.md:369-380 EP-17 nhận `id` (User ID), 「Email luon lay tu user.email」 · :391 EP-18 nhận `user_id`; middleware chỉ web (:46-47, không auth) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Chưa đăng nhập → 401 / chuyển đăng nhập, không gửi mail; id client bị bỏ qua, mã chỉ tới email người đang đăng nhập. NEW-924 thêm: auth_change_mail_user bắt buộc password. |
| Khác ở đâu | Spec định danh theo id client và không bắt đăng nhập; TC định danh theo phiên (sửa IDOR). |
| Ticket | #45156 AUTH-C2 (+ #45153 route auth) |
| Kết quả chạy | Cả 2 pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt. |
| (A) Giữ spec | Giữ spec: định danh theo id client, không bắt đăng nhập. (Cột (A) dòng 06 ghi 'Chấp nhận định danh theo phiên (spec change IDOR fix) ⇒ cập nhật my-page api-spec EP-17' — thực chất là hướng đổi spec; NEW-924 ghi 'Như NEW-923'.) |
| (B) Đổi spec theo TC | Đổi spec: định danh theo phiên + 401 → cập nhật my-page EP-17/18. (Cột (B) trống ở cả 2 dòng 06.) |
| Mục 07 liên quan | F62-05 · F62-07 |
| Vì sao mục 07 liên quan chưa đủ | F62-05 nói giới hạn số lần gửi mã / huỷ mã khi sai, F62-07 nói đổi email qua check-code-auth-delete; không mục nào nói bỏ id client + 401. |

##### K-025 · Đăng nhập hộ — token gắn admin phát hành, admin_id sai không đăng nhập được

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Đăng nhập hộ login-by-id (key_login, System Admin) |
| Task | T1 |
| TC (dòng trong 06) | NEW-148 (L300) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | login-by-id bằng key_login còn hạn là đăng nhập được, không gắn với admin phát hành. |
| Nguồn spec | login-user/web/logic-spec.md:143 「generateKeyLogin(User $user) — tạo key_login có hiệu lực 3 giờ cho luồng login-by-id」 · login-user/db/db-mapping.md:417 「key_login … external login-by-id (deep link)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Giá trị định danh hiển thị ở danh sách hoặc token với admin_id khác đều bị từ chối; admin_id đúng đăng nhập được đúng user. |
| Khác ở đâu | TC thêm ràng buộc token theo admin phát hành; spec không có. |
| Ticket | #45167 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt. |
| (A) Giữ spec | Giữ spec: token không gắn admin → sửa TC. (Cột (A) dòng 06 ghi 'Chấp nhận token gắn admin phát hành (spec change #45167)' — thực chất là hướng đổi spec.) |
| (B) Đổi spec theo TC | Đổi spec theo #45167: token gắn admin phát hành. (Cột (B) dòng 06 trống.) |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói đăng nhập hộ. |

##### K-026 · Đặt lại mật khẩu (EP-12) — xoá cả reset_token_expired

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /confirm_password (EP-12) |
| Task | T1 |
| TC (dòng trong 06) | NEW-909 (L295) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Side effect chỉ đặt reset_token=null; reset_token_expired giữ mốc cũ. |
| Nguồn spec | login-account/web/api-spec.md:252 'Side effects: UPDATE users (password=bcrypt, is_active=1, reset_token=null, remember_token_reset_pass=Str::random(20))' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Sau reset, reset_token và reset_token_expired đều NULL. |
| Khác ở đâu | TC thêm xoá reset_token_expired; spec không có. Phần link mới đặt P2, P1 bị từ chối khớp. |
| Ticket | #44081 mục 2 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (thuộc Q12). |
| (A) Giữ spec | Giữ spec → bỏ assertion reset_token_expired NULL. |
| (B) Đổi spec theo TC | Đổi spec theo #44081: EP-12 xoá cả reset_token_expired. |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói side effect của /confirm_password. |

#### T2

##### K-027 · API app: staff chưa chấp nhận / đã từ chối gọi API theo bot — trả 200+result=error (đọc) / 422 (ghi) thay vì 403/404

| Mục | Nội dung |
|---|---|
| Màn / endpoint | API mobile /api/mobile/* (JWT) + ghi qua M2M |
| Task | T2 |
| TC (dòng trong 06) | NEW-970 (L180) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Quy ước Leader (RULE-13): truy cập dữ liệu bot không thuộc quyền ⇒ 403/404; trả 200 là bug; không sửa expected theo code. |
| Nguồn spec | memory salon-app-api-http-codes.md 「Truy cập / thao tác booking của bot khác → bắt buộc HTTP 403 hoặc 404; trả 200 là bug」; lme-app-badge-rule.md; framework/checklist-lme.md:83, :89 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Đọc bằng JWT ⇒ HTTP 200 + result=error, error_code=bot_invalid_setting; ghi M2M ⇒ HTTP 422 bot_invalid_setting; không trả dữ liệu, DB không đổi. |
| Khác ở đâu | Phần chặn dữ liệu khớp; chỉ khác mã HTTP: TC chấp nhận 200/422 (căn cứ 'QA thẻ63 chốt 07/11' trên Studio), quy ước Leader là 403/404. |
| Ticket | #45152 (AC-M1) |
| Kết quả chạy | pass · bug #45398 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (dòng §1.2 — trái RULE-13 đã chốt) |
| (A) Giữ spec | Giữ RULE-13 ⇒ expected 403/404 cho cả đọc và ghi, báo Dev. |
| (B) Đổi spec theo TC | Leader chấp nhận ngoại lệ 200+result=error / 422 cho API app (ghi vào memory). |
| Mục 07 liên quan | — |

##### K-028 · MCP: tool ghi của staff đã bị xoá khỏi bot — web trả 422 bot_invalid_setting thay vì 403

| Mục | Nội dung |
|---|---|
| Màn / endpoint | MCP server — gọi tool bằng token OAuth (backend-mcp-line → web) |
| Task | T2 |
| TC (dòng trong 06) | NEW-363 (L181) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | MCP-RULE-02: staff không có quyền / bị thu hồi khi token MCP còn hiệu lực ⇒ lần gọi kế tiếp bị chặn 403 (RULE-13). |
| Nguồn spec | framework/mcp-rules.md:16 MCP-RULE-02 「Staff không có quyền → mọi tool … bị chặn … Bị thu hồi quyền khi OAuth token MCP vẫn còn hiệu lực → lần gọi kế tiếp bị chặn ｜ 403 (RULE-13)」; framework/checklist-lme.md:83, :89 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Tool trả lỗi không có quyền, không tạo tag; web trả 422 bot_invalid_setting dù MCP server còn cache quyền (B2 không nêu mã). |
| Khác ở đâu | Chặn đúng (không tạo tag) nhưng mã lỗi 422 trái quy ước 403/404. |
| Ticket | #45152 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (dòng §1.2 — trái MCP-RULE-02 / RULE-13) |
| (A) Giữ spec | Giữ RULE-13/MCP-RULE-02 ⇒ expected 403 (hoặc 404), báo Dev đổi mã. |
| (B) Đổi spec theo TC | Leader nới ngoại lệ 422 cho endpoint ký nội bộ MCP→web. |
| Mục 07 liên quan | — |

##### K-029 · アカウント設定: đổi mật khẩu — access / refresh token MCP cũ, TC để expected mở

| Mục | Nội dung |
|---|---|
| Màn / endpoint | アカウント設定 (/admin/setting) → MCP server list_bots · POST /api/mcp/oauth/refresh |
| Task | T2 |
| TC (dòng trong 06) | NEW-364 (L185) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt 19/11: đổi mật khẩu ở アカウント設定 KHÔNG thu hồi refresh token MCP (refresh cũ vẫn 200); 22/11: không xoay remember_token_reset_pass ⇒ access token cũ cũng còn dùng được. |
| Nguồn spec | memory mcp-refresh-token-revoke-rule.md 「Đổi mật khẩu ở アカウント設定 (/admin/setting) KHÔNG thu hồi refresh token MCP — Leader chốt 2026-11-19 … expected refresh token MCP cũ vẫn 200」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | B3–B4 chỉ ghi lại phản hồi khi dùng access/refresh token cũ, chỉ kết luận bug nếu #45157 áp cho luồng này; spec_ids trỏ 'UserController:707-714 xoay remember_token_reset_pass' + note oracle claude-qa #10464. |
| Khác ở đâu | Đã có quyết định (token cũ vẫn dùng được) nhưng TC để expected mở và trỏ căn cứ ngược ⇒ tester không có căn cứ chấm FAIL nếu token bị thu hồi. |
| Ticket | #45157 REQ-T2-MCP-MOBILE-03 |
| Kết quả chạy | skip |
| Mức | [MAJOR] |
| Quyết định Leader | Đã chốt 19/11 + 22/11 (memory): token MCP cũ vẫn 200 — TC cần sửa |
| (A) Giữ spec | Sửa TC: B3 list_bots bằng access token cũ trả dữ liệu; B4 refresh R1 → 200 cặp token mới; bỏ oracle claude-qa + spec_ids UserController:707-714. |
| (B) Đổi spec theo TC | Leader đổi quyết định 19/11 + 22/11. |
| Mục 07 liên quan | F62-09 · F62-12 |

##### K-030 · /login-mobile (webview app) bắt nhập mã 2FA với tài khoản bật 2FA

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Web mobile (webview app) — /login-mobile, /v2/list-bot |
| Task | T2 |
| TC (dòng trong 06) | NEW-969 (L246) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Spec chỉ mô tả 2FA khi cờ=1 ở /login-v2 (V1 bỏ qua 2FA là lỗ hổng S-08); /login-mobile không có trong spec-features; base bỏ qua 2FA. |
| Nguồn spec | login-user/feature-spec.md:448-453 §6.3 (2FA khi cờ=1 chỉ ở /login-v2; V1 bỏ qua 2FA được ghi là lỗ hổng S-08 :699); /login-mobile không có trong spec-features (Grep 'login-mobile': 0) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Tài khoản bật 2FA đăng nhập /login-mobile phải nhập mã gửi mail trước khi có phiên; trước khi nhập mã, /v2/list-bot và /admin/home về màn đăng nhập; nhập đúng mã thì vào danh sách bot. |
| Khác ở đâu | Người dùng app (webview) có bật 2FA sẽ thêm bước nhập mã — đổi hành vi khách đang dùng; spec không mô tả /login-mobile. |
| Ticket | #45152, #45231 (AUTH-N2) |
| Kết quả chạy | pass · bug #46125 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (Q10) |
| (A) Giữ spec | (file 06 ghi ở cột A) Duyệt áp 2FA cho /login-mobile + bổ sung spec. |
| (B) Đổi spec theo TC | (file 06 ghi ở cột B) Hoãn như /api/mobile/login (PM đã hoãn 2FA cho API app). |
| Mục 07 liên quan | F62-01 |

##### K-031 · /api/mobile/login + get-info-user: object user thu gọn còn 5 trường

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /api/mobile/login · /api/mobile/get-info-user |
| Task | T2 |
| TC (dòng trong 06) | NEW-365 (L247) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Không có spec /api/mobile/login (để ngoài phạm vi FA-040); base trả nhiều trường user hơn. |
| Nguồn spec | login-account/feature-spec.md:46 (ngoài phạm vi); lesson-booking/web/api-spec-public.md:31 chỉ mô tả middleware MobileAuthenticate |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | data.user (login) và user_info (get-info-user) chỉ còn id, admin_id, username, email, role. |
| Khác ở đâu | Base trả nhiều trường hơn (#45152 bỏ vì lộ trường nhạy cảm); app Flutter đang chạy nếu đọc trường khác sẽ hỏng. Quyết định 22/11 không chạm phần này. |
| Ticket | #45152 REQ-T2-MCP-MOBILE-06 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (Q10) |
| (A) Giữ spec | Giữ response cũ, chỉ bỏ trường nhạy cảm. |
| (B) Đổi spec theo TC | Duyệt còn 5 trường — xác nhận app Flutter hiện hành chỉ đọc các key đó. |
| Mục 07 liên quan | F62-13 |

##### K-032 · Webview: mở URL kèm authAppToken cũ ⇒ huỷ luôn phiên web đang hợp lệ

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Web mobile (webview app) — /v2/list-bot?authAppToken=, /login-mobile |
| Task | T2 |
| TC (dòng trong 06) | NEW-1046 (L248) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | check_remember_token chỉ logout khi session remember_token khác users.remember_token_reset_pass ⇒ phiên đăng nhập sau đặt lại mật khẩu (token khớp) vẫn hợp lệ. Web mobile / API app ngoài phạm vi spec. |
| Nguồn spec | login-account/web/logic-spec.md:157 「check_remember_token … So session('remember_token') với users.remember_token_reset_pass bằng !==; khác → logout + invalidate」 · feature-spec.md:46 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mở /v2/list-bot với token app cũ ⇒ về /login-mobile, không hiện danh sách bot và huỷ phiên S (F5 vẫn ở /login-mobile, tab /basic khác cũng mất đăng nhập). |
| Khác ở đâu | Theo spec phiên S vẫn hợp lệ; TC đòi token sai trên URL là huỷ cả phiên đang hợp lệ. Tên TC + data_input vẫn ghi 'token mất hiệu lực sau đổi mật khẩu' dù tiền đề đã sửa sang đặt lại mật khẩu qua link. |
| Ticket | #45360 / #45232 — Q10 chưa chốt |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (Q10) |
| (A) Giữ spec | Giữ hành vi cũ: token sai chỉ không tạo phiên, không huỷ phiên đang hợp lệ → sửa B1/B2. |
| (B) Đổi spec theo TC | Chấp nhận huỷ phiên → bổ sung spec webview/MobileAccess + báo OEM; cả 2 hướng đều sửa tên/data_input sang 'sau đặt lại mật khẩu qua link'. |
| Mục 07 liên quan | — |

##### K-033 · Đăng nhập MCP sai mật khẩu / email lạ — câu lỗi khác câu chuẩn màn đăng nhập

| Mục | Nội dung |
|---|---|
| Màn / endpoint | MCP OAuth — màn đăng nhập (/mcp/oauth/*) |
| Task | T2 |
| TC (dòng trong 06) | NEW-352 (L197) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt 20/11: email chưa đăng ký hoặc sai mật khẩu → cùng 1 câu 「メールアドレス・パスワードに誤りがあります。」 như /login-v2 (áp cả /login-mobile, affiliater); quyết định chưa nêu tên màn MCP. |
| Nguồn spec | memory reset-password-unregistered-email-message.md 「Đăng nhập thì khác (Leader chốt 2026-11-20): email chưa đăng ký hoặc mật khẩu sai → cùng 1 câu 「メールアドレス・パスワードに誤りがあります。」 giống màn đăng nhập web /login-v2 …」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | 422 {errors:{notice:[「メールアドレスまたはパスワードが正しくありません。」]}} — cùng 1 câu cho email lạ và sai mật khẩu. |
| Khác ở đâu | Phần 'cùng 1 câu, không lộ email tồn tại' khớp; câu chữ khác câu chuẩn Leader đã chốt. |
| Ticket | #45157 |
| Kết quả chạy | pass · bug #45413 |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt cho màn MCP (quyết định 20/11 chưa nêu MCP) |
| (A) Giữ spec | Áp quyết định 20/11 cho đăng nhập MCP ⇒ sửa TC + code sang 「メールアドレス・パスワードに誤りがあります。」. |
| (B) Đổi spec theo TC | MCP giữ câu riêng (nếu base đã dùng) ⇒ ghi ngoại lệ vào memory/spec. |
| Mục 07 liên quan | F62-12 |

##### K-034 · MCP OAuth: màn cấp quyền từ chối client / redirect_uri chưa đăng ký (400)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | MCP OAuth — GET /mcp/oauth/permissions |
| Task | T2 |
| TC (dòng trong 06) | NEW-350 (L301) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | spec-features/mcp và mcp-rules không mô tả MCP OAuth; trước fix màn permissions không kiểm client/redirect_uri (chỉ /authorize kiểm). |
| Nguồn spec | spec-features/mcp/README.md + docs/01–30 và framework/mcp-rules.md không mô tả MCP OAuth (Grep 'oauth｜OAuth｜…': 0 kết quả); note: Trước fix, màn permissions không kiểm client/redirect_uri (chỉ authorize kiểm) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | redirect_uri sai ⇒ 400 Redirect URI mismatch (so khớp tuyệt đối), không hiện nút 「許可する」; client sai ⇒ 400 Invalid client. |
| Khác ở đâu | Thêm kiểm ở màn quyền mà spec/base không có; chỉ chặn đường tấn công, client hợp lệ đi qua /authorize không đổi. |
| Ticket | #45157 |
| Kết quả chạy | fail |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (Q10) |
| (A) Giữ spec | (file 06 ghi ở cột A) Duyệt + bổ sung spec OAuth MCP (màn quyền kiểm client + redirect_uri khớp tuyệt đối). |
| (B) Đổi spec theo TC | — (file 06 để trống) |
| Mục 07 liên quan | F62-12 |

##### K-035 · MCP OAuth: System Admin đăng nhập phải qua 2FA — mã gửi tới email nào

| Mục | Nội dung |
|---|---|
| Màn / endpoint | MCP OAuth — màn ủy quyền & endpoint web (/mcp/oauth/*) |
| Task | T2 |
| TC (dòng trong 06) | NEW-968 (L302) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Role -1 luôn 2FA; luồng web cho chọn email nhận mã từ danh sách admin, gửi qua SMTP ADMIN_MAIL_*; luồng MCP không được mô tả. |
| Nguồn spec | login-user/feature-spec.md:453 role -1 luôn 2FA; web/logic-spec.md:64 「viewSendCodeTwoFactoryVerify … hiển thị danh sách admin để chọn gửi mã」, :225 「sendMailCodeVerifyAdmin … SMTP custom (ADMIN_MAIL_*)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | System Admin đăng nhập MCP không vào thẳng màn quyền; chuyển sang bước nhập mã, mail mã tới đúng email của tài khoản System Admin; trước khi nhập mã chưa có phiên. |
| Khác ở đâu | Web gửi mã tới email chọn từ danh sách ADMIN_MAIL, TC gửi tới email tài khoản; base MCP nhiều khả năng không hỏi mã (AUTH-N1 là phát hiện mới). F62-12 chỉ ghi chung 'hỏi 2FA khi bật', không nói System Admin và người nhận mã. |
| Ticket | #45157 (AUTH-N1) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (Q10) |
| (A) Giữ spec | (file 06 ghi ở cột A) Duyệt 2FA bắt buộc cho System Admin qua MCP + chốt địa chỉ nhận mã (email tài khoản hay danh sách ADMIN_MAIL). |
| (B) Đổi spec theo TC | (file 06 ghi ở cột B) Giữ base. |
| Mục 07 liên quan | F62-12 |

##### K-036 · MCP OAuth: trang hoàn tất bỏ tham số target, encode state/code đúng

| Mục | Nội dung |
|---|---|
| Màn / endpoint | MCP OAuth — /mcp/oauth/success |
| Task | T2 |
| TC (dòng trong 06) | NEW-353 (L303) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | spec MCP không mô tả OAuth; trước fix showSuccess nhận target từ URL (open redirect) và in state thô. |
| Nguồn spec | spec-features/mcp/README.md + docs/01–30 và framework/mcp-rules.md không mô tả MCP OAuth (0 kết quả); note: Trước fix showSuccess nhận target từ URL ⇒ open redirect + XSS qua {!! !!} |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Đích chuyển hướng lấy từ code đã lưu, bỏ target trên URL; nối '&' khi redirect_uri đã có query; state encode RFC3986, không phá thẻ <script>. |
| Khác ở đâu | Chỉ đổi với URL giả / state lạ; client hợp lệ có redirect_uri chứa query được sửa đúng. |
| Ticket | #45157 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (Q10) |
| (A) Giữ spec | (file 06 ghi ở cột A) Duyệt + bổ sung spec. |
| (B) Đổi spec theo TC | — (file 06 để trống) |
| Mục 07 liên quan | F62-12 |

#### T3

##### K-037 · Thông báo PC (push-notify): chưa cấu hình allowlist IP ⇒ chặn mọi request của job (fail-closed)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /api/notify/push-notify — job linect-service gửi thông báo PC (アクション 通知) |
| Task | T3 |
| TC (dòng trong 06) | NEW-1049 (L212) · NEW-1011 (L254) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-18 chỉ có middleware api, không xác thực caller; job gọi không kèm token/userId, thông báo luôn được ghi cho chủ bot. |
| Nguồn spec | notify-setting/web/api-spec.md:624 「Middleware: `api`」; job/job-spec.md:590 job gọi 「Body: {notifyTitle, notifyContent, botId}」 (không token, không userId) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | PUSH_NOTIFY_ALLOWED_IPS rỗng ⇒ mọi request không mang khoá nội bộ (gồm job thật) bị 403, không tạo thông báo PC; job ghi onFailure, Chatwork cảnh báo tối đa 1 tin/ngày. |
| Khác ở đâu | Spec: chưa cấu hình gì thì job vẫn tạo được thông báo. TC: chưa cấu hình là chặn hết ⇒ chủ bot/staff ngừng nhận thông báo PC nếu prd quên cấu hình IP. NEW-1011 còn kèm kiểm cặp user/bot (cùng hành vi B-03). |
| Ticket | #45407, handoff #499 ; #45407, QA11102/handoff #499 |
| Kết quả chạy | NEW-1049: fail; NEW-1011: fail |
| Mức | [BLOCKER] |
| Quyết định Leader | Chưa chốt (Q2) |
| (A) Giữ spec | Chưa cấu hình allowlist thì job vẫn được nhận (fail-open + log/Chatwork cảnh báo); userId chỉ để log. |
| (B) Đổi spec theo TC | Chấp nhận fail-closed theo #499: đưa PUSH_NOTIFY_ALLOWED_IPS = IP thật của server job vào checklist deploy bắt buộc, cập nhật spec EP-18. |
| Mục 07 liên quan | — |

##### K-038 · マイページ (友だち詳細): nút 「停止」 リマインド và gỡ tag bằng chip 「現在ついているタグ」 bị coi là route đã bỏ

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 友だち詳細 (マイページ) — POST /ajax/stopRemind, POST /ajax/remove-tag-line-user-my-page |
| Task | T3 · RG-FRIEND-FORM |
| TC (dòng trong 06) | NEW-666 (L391) · NEW-498 (L392) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Tab リマインド配信 có nút 「停止」 gọi stopRemind; bảng 「現在ついているタグ」 click chip để gỡ 1 tag. |
| Nguồn spec | detail-friend/feature-spec.md:157 「Action Stop reminder: Click 停止 → `EP-20 POST /ajax/stopRemind`」; :174 「`EP-23 POST /ajax/remove-tag-line-user-my-page` body `{line_user_id, tag_id}`」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | TC chỉ kiểm request từ UI hiện hành; coi 2 route đã bỏ nên không kiểm. |
| Khác ở đâu | Spec vẫn mô tả 2 chức năng đang dùng. Nếu nhánh đã xoá 2 route thì khách mất chức năng dừng remind và gỡ tag nhanh ở マイページ. |
| Ticket | #45153 (căn cứ 'dev/user xác nhận' không nêu ticket) · Không có ticket ('User xác nhận' không có trong memory Leader) |
| Kết quả chạy | pass |
| Mức | [BLOCKER] |
| Quyết định Leader | Đã chốt 22/11 (Q1): (B) theo TC — 2 route coi như ĐÃ BỎ → OEM duyệt; spec detail-friend EP-20/EP-23 cần cập nhật · ✅ Theo TC (Q1, B) — 2 route stopRemind / remove-tag-my-page ĐÃ BỎ → OEM duyệt. Leader 22/11 |
| (A) Giữ spec | Giữ 2 chức năng ⇒ bổ sung TC hồi quy, kiểm route còn chạy sau khi chuyển nhóm check_login. |
| (B) Đổi spec theo TC | Xác nhận đã bỏ có chủ đích (UI prd không còn nút/chip) ⇒ cập nhật spec detail-friend EP-20/EP-23. |
| Mục 07 liên quan | — |
| Gộp từ | B-04 + C-35 (mã nháp của lần đối chiếu) |

##### K-039 · push-notify: chặn caller ngoài allowlist IP / không có khoá nội bộ (403 'Forbidden')

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /api/notify/push-notify |
| Task | T3 |
| TC (dòng trong 06) | NEW-1010 (L255) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | API nội bộ chỉ có middleware api, không xác thực, không có response body. |
| Nguồn spec | notify-setting/web/api-spec.md:624 「Middleware: `api`」; :647 「Không có response body rõ ràng (void method).」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Caller ngoài allowlist IP và không có khoá nội bộ ⇒ HTTP 403 JSON {success:false, message:'Forbidden'}, không tạo thông báo; header giả không vượt được kiểm IP. |
| Khác ở đâu | Thêm lớp xác thực caller mà spec không có ⇒ đổi hợp đồng với job Java, phụ thuộc cấu hình IP khi deploy (prd có LB). Q2 ghi NEW-1010 lại nói 'chưa cấu hình thì như cũ' — ngược B-01. |
| Ticket | #45407, #45153 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (Q2) |
| (A) Giữ spec | Giữ spec: endpoint mở, chỉ log. |
| (B) Đổi spec theo TC | Chấp nhận chặn theo #45407 + cập nhật EP-18 (403 'Forbidden', nguồn IP theo TrustProxies) + điều kiện deploy cấu hình allowlist. |
| Mục 07 liên quan | — |

##### K-040 · push-notify: cặp userId/bot không hợp lệ thì không tạo thông báo

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /api/notify/push-notify |
| Task | T3 |
| TC (dòng trong 06) | NEW-973 (L253) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | userId chỉ dùng để ghi log; người nhận thông báo lấy từ bot.admin_id. |
| Nguồn spec | notify-setting/web/api-spec.md:634 「`userId` … (chỉ dùng cho log, user thực sự lấy từ bot.admin_id)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Gửi userId không thuộc bot ⇒ không tạo thông báo (B4); caller ngoài allowlist bị từ chối, không 500 (B2). |
| Khác ở đâu | Spec vẫn tạo thông báo cho chủ bot dù userId sai; TC không tạo gì — trái trực tiếp câu 'userId chỉ dùng cho log'. Job thật không gửi userId nên cần chắc job không bị chặn nhầm. NEW-1011 (B-01) cũng kiểm điểm này ở B4/B5. |
| Ticket | #45153 AC-H11, #45407 |
| Kết quả chạy | fail |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (Q2) |
| (A) Giữ spec | Giữ spec: userId chỉ để log, vẫn tạo thông báo cho chủ bot. |
| (B) Đổi spec theo TC | Đổi spec: endpoint kiểm userId thuộc bot — cập nhật EP-18. |
| Mục 07 liên quan | — |

##### K-041 · Đăng ký (SCR-REG-02): gửi mail đăng ký lỗi / thiếu token mail API ⇒ báo lỗi thay vì 「認証メールが送信されました」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | FA-039 SCR-REG-02 · POST /send_mail_register (EP-05) |
| Task | T3 |
| TC (dòng trong 06) | NEW-978 (L252) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-05 luôn 200 sendMail:true kể cả gửi mail lỗi (BR-26), UI sang state 「認証メールが送信されました」; token mail API có giá trị fallback viết cứng. |
| Nguồn spec | register-account/feature-spec.md:66 「200 {message:'認証メールが送信されました', sendMail:true} (kể cả gửi mail lỗi — BR-26)」 · login-account/feature-spec.md:394 S-10 「EMAIL_API_TOKEN fallback hardcode」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Thiếu token: sendMail=false, màn báo lỗi gửi mail rõ ràng, không hiện thông báo thành công; log cảnh báo thiếu cấu hình, không dùng token viết cứng. |
| Khác ở đâu | Spec báo đã gửi dù lỗi và có token fallback; TC báo lỗi và bỏ token viết cứng. B3 (khôi phục token gửi được) khớp. |
| Ticket | #45166 / #45390 (AUTH-H6) |
| Kết quả chạy | pass · bug #45390 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec: gửi mail lỗi vẫn báo đã gửi (GAP-08) → sửa B1/B2. |
| (B) Đổi spec theo TC | Đổi spec theo #45390: báo lỗi gửi mail + bỏ token viết cứng, cập nhật BR-26 / S-10. |
| Mục 07 liên quan | F62-04 |

##### K-042 · Gỡ route /basic/restore, /basic/restore/import-zip, /change_password_v2

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/restore, /basic/restore/import-zip, /change_password_v2 |
| Task | T3 |
| TC (dòng trong 06) | NEW-999 (L304) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | /change_password_v2 là dead route (gọi sẽ 500); /basic/restore không có trong spec backup (chỉ EP-01..EP-03). |
| Nguồn spec | login-user/feature-spec.md:708 「S-12 ｜ Dead route `/change_password_v2` ｜ … gọi sẽ 500 error」; backup/web/api-spec.md chỉ có EP-01..EP-03 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Route bị gỡ: không 500, không thực thi restore / đổi mật khẩu, xử lý như URL không tồn tại. |
| Khác ở đâu | Spec ghi route còn (trả 500); TC coi như URL không tồn tại. Không ảnh hưởng khách nếu restore thật sự không còn dùng. F62-17 (route test/debug) không gồm 3 route này. |
| Ticket | #45371, handoff #491 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ route. |
| (B) Đổi spec theo TC | Chấp nhận gỡ — cập nhật spec login-user (bỏ EP-15), xác nhận không còn luồng khôi phục データコピー nào gọi /basic/restore. |
| Mục 07 liên quan | F62-17 |

##### K-043 · Route trước không xác thực (khách gọi được) nay bắt đăng nhập — khách nhận 401 JSON / 302

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /ajax đọc friend/bộ lọc (get_data_my_page, initDataFriendInfo, initDataFilter*…) · /ajax ghi (save-order, cancel-order, save-cycle-order, save-filter…) · /basic/create-landing-v2, landing edit/delete, backup/export-zip, url/detail-click · route lẻ (hide-popup-ads, push, notifications mark-read, paypal, Stripe connect…) · /ajax/init-data-list-bot, /ajax/bill-item-* |
| Task | T3 |
| TC (dòng trong 06) | NEW-650 (L306) · NEW-651 (L399) · NEW-653 (L305) · NEW-652 (L307) · NEW-972 (L308) |
| Nhóm trong 06 | 1.3 · ✅B |
| Spec hiện tại | Các route này chỉ có middleware web hoặc không có middleware xác thực (spec ghi là lỗ hổng hiện tại); khách chưa đăng nhập vẫn gọi được. |
| Nguồn spec | bill-item/feature-spec.md:867 「EP-46…EP-55 … ⚠ Toàn bộ không có middleware auth」; csv-management/web/api-spec.md:22 「⚠ KHÔNG có middleware xác thực」; qr-landing/feature-spec.md:52 「… thiếu `basic_access` ⇒ … endpoint lưu vẫn nhận (R-06)」; bill-item/web/api-spec.md:42 「… không xác thực đăng nhập」; payment-system-integration/web/api-spec.md:16 EP-03 「web」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Khách chưa đăng nhập nhận 401 JSON 「ログインが必要です。再度ログインしてください。」 hoặc 302 về màn đăng nhập; không trả dữ liệu, không ghi DB. Kèm thêm: NEW-652 xoá hẳn POST /basic/connect-paypal (404) và giới hạn tần suất /api/notify-exception-chat11; NEW-972 chủ khác gọi bill-item bị 403 / không ghi. |
| Khác ở đâu | Spec: các route mở cho request không có phiên. TC: bắt đăng nhập (chuyển nhóm check_login, #45153). Người đã đăng nhập không đổi; cần chắc không route nào được gọi từ trang LIFF / khách (tiền lệ #45370 create_new_aff). |
| Ticket | #45153 ; #45153 · #45164 ; #45153 AC-H10 |
| Kết quả chạy | NEW-650: skip · bug #45405; NEW-651: pass; NEW-653: pass · bug #45371; NEW-652: fail; NEW-972: pass · bug #45406 |
| Mức | [MINOR] |
| Quyết định Leader | NEW-651 đã duyệt (B) Leader 22/11 (mục TC ĐÃ DUYỆT, ghi kèm Q1); NEW-650 / 652 / 653 / 972 chưa chốt (Q6 'route trước public nay vào nhóm đăng nhập') |
| (A) Giữ spec | Giữ route public như spec. |
| (B) Đổi spec theo TC | Chấp nhận chuyển vào nhóm check_login (+ check_bot_member) — cập nhật middleware trong spec detail-friend / csv-management / friend-filter / bill-item / qr-landing R-06 / notify-setting / payment; xác nhận không có caller ngoài phiên quản trị. |
| Mục 07 liên quan | F62-16 · F62-15 |

#### T4

##### K-044 · Lưu memo friend bằng id của bot khác — không được ghi (403/404)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /admin/save_memo (detail-friend EP-10) · POST /basic/chat/save-memo (chat-11 EP-23) |
| Task | T4 |
| TC (dòng trong 06) | NEW-811 (L375) · NEW-1200 (L309) |
| Nhóm trong 06 | 1.3 · ✅B |
| Spec hiện tại | Cập nhật memo theo id / conversation_id client gửi, không ràng bot, luôn success. |
| Nguồn spec | detail-friend/web/api-spec.md:467-468 「Nếu có `id` → UPDATE `bot_line_user.memo`. Ngược lại → UPDATE `conversation.memo`.」; :470 「Response: `{"success": true, "memo": "..."}`」; chat-11/web/api-spec.md:431-447 EP-23 không nêu kiểm bot |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Id bot khác ⇒ không sửa dữ liệu bot X, không 500; /admin/save_memo trả 403 JSON 「この権限は許可されていません。」, id không tồn tại 404, abc 403. |
| Khác ở đâu | Spec ghi được memo bot khác; TC chặn. Chỉ ảnh hưởng request tự sửa id. |
| Ticket | #45162 |
| Kết quả chạy | NEW-811: pass; NEW-1200: skip |
| Mức | [MINOR] |
| Quyết định Leader | NEW-811 đã duyệt (B) 22/11 — nhóm 'id bot khác / không tồn tại → 403/404' (Q7); NEW-1200 chưa chuyển sang mục duyệt nhưng cùng hành vi |
| (A) Giữ spec | Giữ spec. |
| (B) Đổi spec theo TC | Chấp nhận ràng bot + mã lỗi cho cả 2 endpoint — cập nhật detail-friend EP-10 và chat-11 EP-23. |
| Mục 07 liên quan | — |

##### K-045 · スタッフ管理: nhân viên tự nâng level / bot của chính mình qua API legacy — bị chặn

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /admin/employees-management/edit (phiên nhân viên) |
| Task | T4 |
| TC (dòng trong 06) | NEW-876 (L310) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-22 dùng admin_access cho role ∈ {-1,0,1,2} ⇒ nhân viên legacy (role 2) qua được; spec không mô tả kiểm level / editAccess. |
| Nguồn spec | staff-management/web/api-spec.md:38 EP-22 middleware 「`admin_access`, `https_protocol`, `check_remember_token`」; login-user/web/logic-spec.md:335 「`admin_access` … Check `Auth::user()->role` ∈ {-1, 0, 1, 2}」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Bị từ chối (403 hoặc middleware quyền chặn), không success=true; nhân viên giữ level cũ và chỉ có bot cũ. |
| Khác ở đâu | Base cho nhân viên tự sửa chính mình; TC chặn. Căn cứ: ticket AC-C1/AC-H6 + 'RULING QA leader 06/11' trên Studio (không có trong memory Leader). |
| Ticket | #45159 AC-C1/AC-H6 |
| Kết quả chạy | pass · bug #45454 |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec. |
| (B) Đổi spec theo TC | Chấp nhận chặn tự nâng quyền — cập nhật spec staff-management (luồng legacy). |
| Mục 07 liên quan | F62-26 |

##### K-046 · スタッフ管理: sửa / xoá nhân viên của chủ khác qua API legacy — 403

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /admin/employees-management/edit, /admin/employees-management/delete/{id} |
| Task | T4 |
| TC (dòng trong 06) | NEW-875 (L376) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Endpoint legacy xoá/sửa theo id trên URL/body, không mô tả kiểm nhân viên thuộc chủ. |
| Nguồn spec | staff-management/web/api-spec.md:668 EP-22 「Logic: Xóa user khỏi `users`, xóa toàn bộ `AccessBot` của user.」; web/logic-spec.md:524 「`deleteEmployee` xóa hẳn user khỏi DB」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Id ngoài phạm vi (kể cả id hỏng / không tồn tại) ⇒ 403 JSON {success:false, msg:「この権限は許可されていません。」}, không success=true, không 500. |
| Khác ở đâu | Spec không kiểm chủ; TC ràng chủ + 403. Chỉ ảnh hưởng request tự sửa id. |
| Ticket | #45159 AC-C1, #45234 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Đã duyệt (B) 22/11 — nhóm 'id bot khác / tài khoản khác / id không tồn tại → 403/404' (Q7); spec EP-21/EP-22 cần cập nhật |
| (A) Giữ spec | Giữ spec. |
| (B) Đổi spec theo TC | Chấp nhận ràng chủ + 403 — cập nhật EP-21/EP-22 staff-management. |
| Mục 07 liên quan | F62-26 |

##### K-047 · 操作権限設定: lưu phân quyền bằng phiên staff / chủ khác — 403 JSON thay vì redirect

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /admin/setting-role-access/edit |
| Task | T4 |
| TC (dòng trong 06) | NEW-806 (L374) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | bot_id không thuộc admin hiện tại ⇒ redirect về employeesManagement (không ghi); tính năng Admin-only. |
| Nguồn spec | staff-management/web/api-spec.md:366 「Kiểm tra `bot_id` thuộc về admin hiện tại — nếu không → redirect về employeesManagement」; feature-spec.md:31 「Đây là tính năng **Admin-only** — staff không có quyền truy cập.」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | HTTP 403 JSON, không redirect giả thành công. |
| Khác ở đâu | Dữ liệu như spec (không ghi), chỉ đổi hợp đồng response redirect → 403. Ticket AC-H6 ngụ ý base cho staff lưu được — cần chắc staff có quyền 操作権限設定 ở prd thật sự không lưu được. |
| Ticket | #45159 AC-H6, ruling QA Studio #10464 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Đã duyệt (B) 22/11 — nhóm Q7; còn việc Leader xác nhận staff có quyền 操作権限設定 ở prd có lưu được không |
| (A) Giữ spec | Giữ redirect như spec. |
| (B) Đổi spec theo TC | Đổi sang 403 JSON — cập nhật EP-11; Leader xác nhận staff có quyền 操作権限設定 ở prd có lưu được không. |
| Mục 07 liên quan | F62-26 |

##### K-048 · 友だちリスト: staff bị thu hồi khi đang mở màn — request ajax kế tiếp 403 ngay

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 友だちリスト — các request ajax (nhóm check_login) |
| Task | T4 |
| TC (dòng trong 06) | NEW-798 (L311) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Nhóm AJAX chỉ có check_login + check_remember_token, không có basic_access; phạm vi bot dựa getBotId() đọc session ⇒ staff bị thu hồi vẫn gọi được ajax với current_bot_id cũ. |
| Nguồn spec | error-message/web/api-spec.md:492 「nhóm AJAX chỉ dùng `check_login` + `check_remember_token`, **không có `basic_access`, `is_expire`**. Việc giới hạn phạm vi bot phụ thuộc hoàn toàn vào `getBotId()` đọc từ session」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Ajax kế tiếp trả HTTP 403, body JSON 「この権限は許可されていません。」; màn không hiện dữ liệu mới; hiệu lực ngay, không cần đăng nhập lại. |
| Khác ở đâu | Đúng ý nghiệp vụ thu hồi nhưng là đổi hợp đồng nhóm ajax (thêm check_bot_member). F62-14 chỉ nói màn /basic/* (staff bị thu hồi vẫn kèm câu), không nói ajax 403. |
| Ticket | #45153 AC-H7 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec. |
| (B) Đổi spec theo TC | Chấp nhận check_bot_member cho nhóm ajax — cập nhật spec error-message / staff-management (403 「この権限は許可されていません。」). |
| Mục 07 liên quan | F62-14 |

#### T5

##### K-049 · Form khách: API upload chặn svg / html / js / php kể cả mục ファイルアップロード 「指定無し」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | API upload file form trang khách (/ajax/render/upload-image-form-answer) |
| Task | T5 |
| TC (dòng trong 06) | NEW-590 (L257) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Kho: mục 「指定無し」 nhận mọi định dạng (đã thử ảnh, mp4, m4a, pdf, doc, txt, csv). |
| Nguồn spec | kho-tcs/fa011 L280 TC-FORM-163 「item 指定無し nhận mọi định dạng」 · note NEW-1127: request chỉ gửi form_id + file nên server không phân biệt mục |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mỗi file nguy hiểm (svg/html/js/php) ⇒ HTTP 422, success=false, 「ファイルの形式が正しくありません。正しい形式のファイルを選択してください。」; body không có đường dẫn file. |
| Khác ở đâu | Endpoint chung chặn bất kể mục ⇒ form dùng 指定無し không còn nhận SVG (vd khách gửi logo), HTML, JS. Chưa có TC xác nhận allow-list mới còn nhận doc/xls/txt/csv/zip. |
| Ticket | #45164 XSS-H3 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (Q14) |
| (A) Giữ spec | Giữ kho: 指定無し nhận mọi định dạng (chỉ đổi tên, không cho thực thi). |
| (B) Đổi spec theo TC | Duyệt allow-list mới cho 指定無し → chốt danh sách định dạng + cập nhật kho TC-FORM-163. |
| Mục 07 liên quan | F62-18 · F62-33 |

##### K-050 · Logo QR (流入経路): file SVG bị chặn

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Cài đặt QR – upload logo · /ajax/v2/landing/edit/{id}/setting-option (path_logo) |
| Task | T5 |
| TC (dòng trong 06) | NEW-603 (L259) · NEW-868 (L258) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Logo QR nhận jpeg, png, jpg, gif, svg (≤10MB); có nhánh riêng bỏ resize cho SVG. |
| Nguồn spec | qr-landing/web/api-spec.md:404 「`path_logo` … `image｜mimes:jpeg,png,jpg,gif,svg｜max:10240` (10 MB)」 · :414 「resize về tối đa 2048 px (bỏ qua SVG)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | File .svg ⇒ 422 lỗi trường path_logo, không tạo file mới, không đổi logo đang lưu; NEW-868 xếp .svg chung nhóm ngoài allow-list với .php/.phtml/.html. |
| Khác ở đâu | Khách đang dùng logo SVG sẽ không lưu được nữa; logo SVG đã lưu trước đó hiển thị ra sao chưa có TC. Chặn .php/.html thì hợp lý (spec `image` đã chặn). |
| Ticket | #45164 XSS-H3 (QRCode logo bỏ svg) ; #45164 XSS-H3 · #45235 D-7 |
| Kết quả chạy | NEW-603: pass; NEW-868: pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (Q14) |
| (A) Giữ spec | Giữ spec: logo QR nhận SVG → bỏ .svg khỏi data TC. |
| (B) Đổi spec theo TC | Duyệt bỏ SVG theo #45164 → cập nhật spec EP-23 + chốt xử lý logo SVG đã lưu + báo khách. |
| Mục 07 liên quan | F62-18 · F62-32 |

##### K-051 · Form cũ đã bật điền sẵn mục 友だち情報 画像/PDF — trang khách không còn điền sẵn

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Form trả lời — trang khách (LIFF) |
| Task | T5 |
| TC (dòng trong 06) | NEW-585 (L380) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Gắn giá trị bạn bè khi is_display_info_friend=1; form cũ đã bật điền sẵn 画像/PDF là điểm spec ghi chưa chốt (Gaps #13). |
| Nguồn spec | form-answer/web/api-spec.md:324 「gắn giá trị bạn bè nếu is_display_info_friend=1 (… form cũ đã bật → feature-spec Gaps #13)」; form-answer/feature-spec.md:756 Gaps #13 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mục PDF và ảnh trống, dữ liệu trang không chứa đường dẫn file đã đăng ký; 名前 vẫn điền sẵn. |
| Khác ở đâu | Form cũ đã lưu cờ = 1 đang điền sẵn file cho khách; TC đổi thành trống. |
| Ticket | #44620 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Đã chốt 22/11 (Q17): (B) theo TC — bỏ điền sẵn 画像/PDF + Recover data; cần đóng Gaps #13, cập nhật BR-15 |
| (A) Giữ spec | Form cũ giữ điền sẵn file như trước. |
| (B) Đổi spec theo TC | Trang khách bỏ điền sẵn 画像/PDF với mọi form → đóng Gaps #13, cập nhật BR-15. |
| Mục 07 liên quan | — |

##### K-052 · API app mobile gửi media sai định dạng — TC ghi cứng HTTP 200 + result=error

| Mục | Nội dung |
|---|---|
| Màn / endpoint | API app mobile — chat gửi media |
| Task | T5 |
| TC (dòng trong 06) | NEW-598 (L198) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | RULE-13: sai format ⇒ 400 hoặc 422; ngoại lệ 200 + result=error chỉ dành cho chặn nghiệp vụ API app salon. |
| Nguồn spec | framework/checklist-lme.md:81 RULE-13 「400 hoặc 422 — sai format」 + :89 「… Không sửa expected cho khớp code」 · memory salon-app-api-http-codes.md |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | HTTP 200 ('giữ hợp đồng app'), result="error", errorMessage 「ファイルの形式が正しくありません。」; không gửi tin. |
| Khác ở đâu | Lỗi định dạng file là sai format, không phải chặn nghiệp vụ salon ⇒ theo RULE-13 phải 400/422; TC đặt expected theo code. |
| Ticket | #45164 (commit 03371f8476) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (dòng §1.2 — trái RULE-13) |
| (A) Giữ spec | Theo RULE-13: 400 hoặc 422. |
| (B) Đổi spec theo TC | Leader mở rộng ngoại lệ 200 + result=error cho API chat app → cập nhật memory/RULE-13. |
| Mục 07 liên quan | F62-79 · F62-31 |

##### K-053 · download-img-info: id=abc trả 404 thay vì 400/422

| Mục | Nội dung |
|---|---|
| Màn / endpoint | API tải file đã upload — download-img-info |
| Task | T5 |
| TC (dòng trong 06) | NEW-615 (L200) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | RULE-13: sai cấu trúc / kiểu / format (vd 'abc' cho field số) ⇒ 400 hoặc 422. |
| Nguồn spec | framework/checklist-lme.md:88 RULE-13 「400 hoặc 422 … sai cấu trúc / kiểu / format (thiếu tham số, `"abc"` cho field số)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | B3 id không tồn tại ⇒ 404; B4 id=abc ⇒ 404. |
| Khác ở đâu | Chỉ B4 lệch: id không phải số phải 400/422, TC để 404. 403 bot khác, 200 bot mình, 404 id không tồn tại thì khớp. |
| Ticket | #45164 · #44620 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (dòng §1.2 — trái RULE-13) |
| (A) Giữ spec | Sửa expected B4: 400 hoặc 422. |
| (B) Đổi spec theo TC | Leader chấp nhận 404 cho tham số URL sai kiểu. |
| Mục 07 liên quan | F62-70 |

##### K-054 · /b2/upload-url khi chưa đăng nhập — đòi 401 + câu riêng thay vì 200 rỗng

| Mục | Nội dung |
|---|---|
| Màn / endpoint | API cấp token upload B2 (/b2/upload-url) |
| Task | T5 |
| TC (dòng trong 06) | NEW-613 (L312) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | check_login hiện tại khi chưa đăng nhập: HTTP 200 body rỗng, không redirect, không 401. |
| Nguồn spec | lesson-booking/web/api-spec.md:1307 「check_login … khi chưa đăng nhập … Laravel phát HTTP 200 với body rỗng, không redirect, không 401」 · framework/checklist-lme.md:82 RULE-13 「401 — Authentication failed」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Không trả uploadUrl / authorizationToken; chuyển trang đăng nhập hoặc HTTP 401 kèm 「セッションの有効期限が切れました。再度ログインしてください。」. |
| Khác ở đâu | Khớp RULE-13 (401) nhưng là hành vi mới của check_login; base trả 200 rỗng (không lộ token) thì TC vẫn fail. Câu riêng của /b2/upload-url spec không có. |
| Ticket | #45164 AC-H3 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (Q6) |
| (A) Giữ spec | Chỉ yêu cầu không trả token (chấp nhận 200 rỗng như base). |
| (B) Đổi spec theo TC | Đổi check_login trả 401 theo RULE-13 → cập nhật spec middleware. |
| Mục 07 liên quan | — |

##### K-055 · Form LIFF: file HTML đổi đuôi .pdf — câu lỗi khác câu chuẩn của kho

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Form trả lời — trang khách điền form (LIFF), mục PDF |
| Task | T5 |
| TC (dòng trong 06) | NEW-586 (L313) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Kho: upload sai định dạng ở form khách báo 「ファイルの形式が正しくありません。」; spec form-answer không có message upload. |
| Nguồn spec | kho-tcs/fa011 L281 TC-FORM-164 「Tất cả đều báo lỗi「ファイルの形式が正しくありません。」」 · spec form-answer không có message upload |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | File giả PDF (FE cho qua, server chặn) ⇒ alert 「ファイルの形式が正しくありません。正しい形式のファイルを選択してください。」, HTTP 422, success=false; mục PDF không gắn file. |
| Khác ở đâu | Cùng lỗi sai định dạng trên cùng form ra 2 câu khác nhau. Chặn file giả là theo ticket (base server nhận); câu chữ do code đặt. |
| Ticket | #45164 (S-3 kiểm nội dung file); message code-only |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Thống nhất message như kho 「ファイルの形式が正しくありません。」. |
| (B) Đổi spec theo TC | Chấp nhận message dài cho nhánh server → ghi vào spec/kho. |
| Mục 07 liên quan | F62-31 · F62-33 |

##### K-056 · CSV管理 › インポート: file HTML đổi đuôi .csv bị chặn với câu mới thay 「エラー」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | CSV管理 – tab 「インポート」 |
| Task | T5 |
| TC (dòng trong 06) | NEW-607 (L314) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Lỗi đọc / xem trước CSV báo 「エラー」; whitelist MIME theo Content-Type client khai nên file HTML đuôi .csv vẫn qua. |
| Nguồn spec | csv-management/feature-spec.md:288 「Nếu thất bại → alert(a.message) (thường 「エラー」)」 · web/api-spec.md:467 「{"success": false, "message": "エラー"}」 · EP-14 whitelist MIME theo Content-Type client khai |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Bắt buộc báo 「ファイルの形式が正しくありません。」 ('không chấp nhận chỉ 「エラー」'), chặn cả bước upload theo nội dung file; không báo import thành công. |
| Khác ở đâu | Thêm kiểm nội dung + câu lỗi mới. F62-31 chỉ nói câu CSV 「CSVファイルを選択してください。」 về như base, không nói chặn theo nội dung. |
| Ticket | #45164 XSS-H3 (CsvManagement) · bug #45450 |
| Kết quả chạy | pass · bug #45450 |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ 「エラー」 như spec, chỉ cần không import được. |
| (B) Đổi spec theo TC | Duyệt message mới cho file sai nội dung → cập nhật spec csv-management. |
| Mục 07 liên quan | F62-31 · F62-29 |

##### K-057 · マイページ ảnh đại diện: file PNG đuôi .svg bị chặn với câu mới; giữ ảnh cũ tới khi lưu ảnh mới

| Mục | Nội dung |
|---|---|
| Màn / endpoint | マイページ – ảnh đại diện tài khoản |
| Task | T5 |
| TC (dòng trong 06) | NEW-605 (L315) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Kiểm MIME theo nội dung jpeg/png/gif/webp (PNG đuôi .svg qua được), sai báo 「JPG、PNG、GIF、WEBP形式の画像を選択してください。」; BR-06 xoá file cũ trước khi upload mới. |
| Nguồn spec | my-page/web/api-spec.md:269 validate MIME nội dung jpeg/png/gif/webp, message 「JPG、PNG、GIF、WEBP形式の画像を選択してください。」 · feature-spec.md:441 BR-06 「Khi upload moi → xoa file cu truoc」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | File này bị chặn, báo 「ファイルの形式が正しくありません。」 (HTTP 422); ảnh cũ vẫn mở được (không xoá trước khi lưu ảnh mới). |
| Khác ở đâu | Khác 2 chỗ trong cùng TC: câu lỗi mới và đổi thứ tự xoá ảnh cũ (BR-06). F62-31 có câu lỗi avatar Mốc 2 「画像のアップロードに失敗しました」 — không phải câu TC chờ, và không nói thứ tự xoá. |
| Ticket | #45164 XSS-H3 (MyPage avatar) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Dùng message spec 「JPG、PNG、GIF、WEBP形式の画像を選択してください。」. |
| (B) Đổi spec theo TC | Chấp nhận message mới + cập nhật BR-06 (xoá ảnh cũ sau khi lưu ảnh mới). |
| Mục 07 liên quan | F62-31 |

##### K-058 · Chat 1:1 › 友だち情報 mục PDF: tên file lưu / URL bỏ tên gốc

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Chat 1:1 – khung thông tin bạn bè (友だち情報) mục ảnh/PDF |
| Task | T5 |
| TC (dòng trong 06) | NEW-599 (L316) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Spec chat-11 / friend-information không mô tả tên file lưu; theo note TC, trước sprint tên lưu = timestamp + 6 ký tự + "_" + tên gốc. |
| Nguồn spec | spec chat-11 / friend-information không mô tả tên file lưu · note chính TC: 「Trước sprint tên lưu = timestamp+6 ký tự+'_'+tên gốc」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Đường dẫn dạng /…media/pdf/{admin_id}/{bot_id}/<timestamp><10 ký tự>.pdf, không chứa tên gốc; tên hiển thị = 10 ký tự đầu tên server + '….pdf'; 「PDFをひらく」 mở đúng PDF. |
| Khác ở đâu | URL mở / tải PDF mất tên gốc so với hành vi hiện tại. |
| Ticket | #45164 (tên file do server sinh) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ tên gốc trong tên file lưu. |
| (B) Đổi spec theo TC | Duyệt tên do server sinh. |
| Mục 07 liên quan | F62-32 |

#### T6

##### K-059 · 回答一覧 — tiêu đề câu hỏi (質問文) operator nhập HTML bị escape, hiện thẻ thô

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Form trả lời – 回答一覧 (màn kết quả trả lời, V3 + giao diện cũ) |
| Task | T6 |
| TC (dòng trong 06) | NEW-281 (L260) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Spec form-answer không mô tả HTML trong 質問文; hiện HTML do operator nhập được render ở trang khách và ở 回答一覧 (v-html). |
| Nguồn spec | spec-features/admin/form-answer (feature-spec/ui-spec SCR-FA11-09) không mô tả HTML trong 質問文 · note TC: 「Trang khách vẫn in tiêu đề câu hỏi bằng v-html (HTML do operator chủ ý)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | 回答一覧 hiện tiêu đề câu hỏi và tên bạn bè nguyên văn dạng chữ (escape); link sang 友だち詳細 vẫn bấm được. |
| Khác ở đâu | Operator dùng HTML (<br>, <span>…) trong 質問文 sẽ thấy thẻ thô ở 回答一覧, trong khi trang khách vẫn render HTML. Escape câu trả lời của LINE user là hợp lý; riêng dữ liệu operator là đổi hiển thị. |
| Ticket | #45155 (XSS lưu trữ màn quản trị) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — thuộc Q15 (lọc / escape HTML, chưa chốt) |
| (A) Giữ spec | Chỉ escape dữ liệu LINE user nhập, giữ render HTML của operator ở màn kết quả. |
| (B) Đổi spec theo TC | Duyệt escape toàn bộ, chấp nhận lệch với trang khách → ghi vào spec SCR-FA11-09. |
| Mục 07 liên quan | — |

##### K-060 · Form — xuất CSV câu trả lời: emoji / kanji 4 byte bị thay (CP932)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Form trả lời – Xuất CSV câu trả lời (nút 「CSV」, EP-19) |
| Task | T6 |
| TC (dòng trong 06) | NEW-179 (L130) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Kho (đã chạy production) kỳ vọng CSV giữ đúng toàn bộ ký tự, kể cả emoji; spec EP-19 không ghi encoding. |
| Nguồn spec | kho-tcs/fa011 L556 TC-FORM-439 data 「テスト①②③㈱\n2行目 🎉🦁」 → 「màn kết quả, CSV và Google Sheet đều hiển thị ĐÚNG toàn bộ ký tự, không mất/hỏng」 · form-answer/web/api-spec.md:277-282 EP-19 không ghi encoding |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | CSV theo CP932: ký tự có trong CP932 giữ đúng, emoji / kanji 4 byte bị thay thế trong file (chỉ yêu cầu giữ trên màn / DB). |
| Khác ở đâu | Kho kỳ vọng CSV giữ emoji, TC chấp nhận mất emoji ⇒ khách mất emoji trong file xuất. Căn cứ TC là QA10821 của Studio, không có ticket / quyết định Leader. |
| Ticket | Không có ticket (QA10821 Studio · bug #45431) |
| Kết quả chạy | fail |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — thuộc Q16 (Emoji, chưa chốt) |
| (A) Giữ spec | Giữ kho: CSV phải giữ emoji (encoding hỗ trợ, vd UTF-8 BOM) → TC sai. |
| (B) Đổi spec theo TC | Chốt CSV là CP932, emoji bị thay → cập nhật kho TC-FORM-439/473 + ghi encoding vào spec EP-19. |
| Mục 07 liên quan | F62-37 |

##### K-061 · 友だち詳細 — tab form trả lời / lịch sử trả lời form (answer_form): escape tiêu đề form/câu hỏi do operator nhập

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 友だち詳細 — tab form trả lời (SCR-FMP-07) · /basic/frienslist/mypage/answer_form/{line_user_id} (EP-32) |
| Task | T6 |
| TC (dòng trong 06) | NEW-290 (L318) · NEW-849 (L317) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Spec detail-friend (EP-32, SCR-FMP-07) không nói escape; trang khách render 質問文 bằng v-html. |
| Nguồn spec | spec-features/admin/detail-friend/web/api-spec.md:856-866 EP-32 (không nói escape) · spec detail-friend SCR-FMP-07 / form-answer không mô tả |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Tiêu đề form/câu hỏi, câu trả lời, các ô 郵便番号/都道府県/市区町村/町名・番地/建物名 hiện nguyên văn dạng chữ; giá trị cũ 'dòng A<br>dòng B' đổi thành xuống dòng rồi escape. |
| Khác ở đâu | Cùng vấn đề C-01 nhưng ở 友だち詳細: tiêu đề câu hỏi do operator nhập (có thể chủ ý dùng HTML) nay hiện thẻ thô. Phần câu trả lời / địa chỉ do LINE user nhập escape là hợp lý; B3 của NEW-849 (friend bot khác → 404) khớp RULE-13. |
| Ticket | #45155 (XSS-N1) |
| Kết quả chạy | Cả 2 pass; NEW-849 có bug #45988 |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt — thuộc Q15; cột (A) của 2 dòng ghi 'Theo quyết định ở NEW-281' |
| (A) Giữ spec | Theo quyết định ở NEW-281 (giữ render HTML operator). |
| (B) Đổi spec theo TC | Cột (B) trống — đi theo quyết định ở NEW-281. |
| Mục 07 liên quan | — |

##### K-062 · Lưu 友だち情報 qua 'API app' — app quản trị không có chức năng sửa friend info

| Mục | Nội dung |
|---|---|
| Màn / endpoint | CSV管理 インポート + API app lưu 友だち情報 (trường email / 都道府県) |
| Task | T6 |
| TC (dòng trong 06) | NEW-1014 (L201) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt: app quản trị di động KHÔNG có chức năng sửa friend info (khớp kho TC-LSN-469) → luồng 'admin sửa qua app' là N/A. |
| Nguồn spec | memory lesson-booking-friend-info-format.md: 「App quản trị di động KHÔNG có chức năng sửa friend info (khớp kho TC-LSN-469) → luồng 'admin sửa thông tin qua app' là N/A」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | B3 gọi API app lưu 友だち情報 cho F2, kỳ vọng thành công theo hợp đồng cũ và F2 hiển thị nguyên emoji. |
| Khác ở đâu | TC kiểm luồng app sửa 友だち情報 mà Leader chốt là không có (chỉ còn gọi thẳng API). Thêm: B2 'không chấp nhận ?' trái NEW-857 (emoji ở cột utf8mb3 thành '?'). |
| Ticket | #43558 R493 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Cột trống — TC trái quyết định Leader đã chốt (§1.2: app không sửa friend info); phần emoji thuộc Q16 + cặp mâu thuẫn NEW-1014 ↔ NEW-857 ở Q24 (chưa chốt) |
| (A) Giữ spec | Bỏ B3 hoặc đổi sang endpoint thật được dùng (không gọi là 'API app'). |
| (B) Đổi spec theo TC | Leader xác nhận app có luồng sửa 友だち情報. |
| Mục 07 liên quan | — |

#### T7

##### K-063 · Webhook転送 kênh 2 — sự kiện tag 制限到達 (action=3) không được forward

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Job HandleForwardLmeEventManager (Webhook転送 kênh 2 — tag) |
| Task | T7 |
| TC (dòng trong 06) | NEW-996 (L261) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Kênh 2 map tag_history.action: 1 → add, 2 → remove, giá trị khác → add (action=3 sẽ bị forward thành sự kiện add). |
| Nguồn spec | webhook-relay/feature-spec.md:833 §3.8.6 「tag_history ｜ 1 / 2 / khác ｜ add / remove / add」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | action=3 (制限到達, mới từ #37991/#45437) luôn bị bỏ qua; collector không nhận sự kiện. |
| Khác ở đâu | Theo spec bên thứ 3 nhận một sự kiện add giả cho action=3; TC kỳ vọng không forward. Hợp lý hơn nhưng là đổi hợp đồng webhook ra bên thứ 3. |
| Ticket | #37991, #45437 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec (forward action khác thành add) → TC sai, bên thứ 3 nhận add giả. |
| (B) Đổi spec theo TC | Chốt action=3 IGNORE → cập nhật webhook-relay §3.8.6 + forward-contract-spec. |
| Mục 07 liên quan | — |

##### K-064 · 友だち情報管理 › 情報一覧 — 「chọn tất cả」 gửi is_check_all=1 thay mảng lineIds (一括削除 + CSV書き出し)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 友だち情報管理 → 情報一覧 (POST /basic/deleteFriendInfo EP-11, /basic/friend-info-export-csv EP-13) |
| Task | T7 |
| TC (dòng trong 06) | NEW-296 (L319) · NEW-297 (L320) · NEW-1209 (L321) · NEW-1261 (L322) · NEW-1258 (L323) · NEW-301 (L324) · NEW-1257 (L325) · NEW-1259 (L326) · NEW-1260 (L327) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-11 bắt buộc mảng lineIds; EP-13 lineIds tuỳ chọn (null → xuất tất cả); không có tham số is_check_all. |
| Nguồn spec | friend-information/web/api-spec.md:353 EP-11 「lineIds ｜ body ｜ array of integer ｜ Có」; :408 EP-13 「lineIds ｜ body ｜ array of integer ｜ Không ｜ Lọc theo line_user IDs (nếu null → xuất tất cả)」 |
| So với spec hiện tại (24/11) | Khớp một phần — friend-information/web/api-spec.md:355, :367 — thêm is_check_all, xoá theo tập server (Q3); lineIds vẫn ghi bắt buộc; phần CSV書き出し chưa có |
| TC / code sprint | Chọn tất cả: client gửi id trường + is_check_all=1 (server tự dựng tập), không gửi mảng toàn bộ lineIds; chọn lẻ gửi lineIds dạng JSON. |
| Khác ở đâu | Chỉ đổi hợp đồng request nội bộ (chống PHP max_input_vars cắt ~1.000 phần tử). Kết quả nghiệp vụ (xoá / xuất đủ friend của bot) khớp spec, khách không thấy khác. |
| Ticket | #41783 |
| Kết quả chạy | 9/9 pass |
| Mức | [MINOR] |
| Quyết định Leader | Cột trống ở cả 9 dòng; thuộc Q3 (Q3 liệt kê '9 TC #41783 lệch payload is_check_all') — ✅ CHỐT 22/11: (B) Theo TC |
| (A) Giữ spec | Giữ contract cũ (lineIds bắt buộc) — không khả thi với >1.000 friend. |
| (B) Đổi spec theo TC | Cập nhật api-spec EP-11/EP-13: thêm is_check_all=1 (server tự dựng tập), lineIds JSON khi chọn lẻ. |
| Mục 07 liên quan | F62-41 |

##### K-065 · 一斉配信 絞り込み — lưu bộ lọc mang id filters_v2 của bot khác: không ghi đè, tạo dòng mới

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 一斉配信 — 絞り込み (FilterV2::saveFilter) |
| Task | T7 |
| TC (dòng trong 06) | NEW-565 (L328) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Item có id → update đúng dòng đó (không kiểm bot_id); không có id → tạo mới. |
| Nguồn spec | friend-filter/web/logic-spec.md:199 「Upsert filter records: nếu item có id → update; nếu không → tạo mới」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | id filters_v2 thuộc bot khác ⇒ dòng của bot B giữ nguyên, bot A có dòng mới bot_id = bot A. |
| Khác ở đâu | Sửa lỗ hổng IDOR; chỉ chạm request sửa tay, thao tác UI bình thường không đổi. |
| Ticket | #45151 (commit 82af5d1704) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec (update theo id). |
| (B) Đổi spec theo TC | Cập nhật spec saveFilter: chỉ update id thuộc bot hiện tại, id lạ ⇒ tạo mới. |
| Mục 07 liên quan | F62-42 |

##### K-066 · 友だちリスト — tìm kiếm: %, _ so khớp nghĩa đen thay vì wildcard (cả 友だち一括アクション theo kết quả tìm)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 友だちリスト — ô tìm tự do + 「絞込み」 友だち名; 友だち一括アクション (POST /basic/friendlist/send-action) |
| Task | T7 |
| TC (dòng trong 06) | NEW-472 (L329) · NEW-963 (L330) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Tìm bằng LIKE '%keyword%' trên name / email / view_name, không escape ⇒ % và _ là wildcard ('%' ra toàn bộ, '50%' khớp cả '50xoff'). |
| Nguồn spec | friend-list/web/logic-spec.md:395 「Keyword search: … search OR trên line_user.name, line_user.email, line_user.view_name」; feature-spec.md:460 「LIKE '%keyword%' trên 3 cột」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | % và _ khớp nghĩa đen (ESCAPE '!'); sau khi tìm '50%', action gắn tag hàng loạt chỉ áp cho friend chứa literal '50%'. |
| Khác ở đâu | Kết quả tìm và tập friend nhận 一括アクション hẹp lại so với spec ('%' không còn ra toàn bộ; F3 '50xoff' không còn bị gắn tag). NEW-963 là cùng thay đổi ở đường GHI. |
| Ticket | #45151 · bug #45418 |
| Kết quả chạy | NEW-472 pass · bug #45418; NEW-963 pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ wildcard như spec. |
| (B) Đổi spec theo TC | Duyệt so khớp nghĩa đen → cập nhật spec friend-list (tìm kiếm + send-action). |
| Mục 07 liên quan | F62-42 · §5 |

#### T8

##### K-067 · 決済連携 Stripe Connect — state đổi từ cờ 1/2 sang chuỗi ngẫu nhiên gắn phiên; state sai bị từ chối kèm alert

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 決済連携 Stripe (/basic/list-items → /sales/stripe/test/connect; callback /basic/list-items?code=…&state=…) |
| Task | T8 |
| TC (dòng trong 06) | NEW-1161 (L263) · NEW-461 (L264) · NEW-460 (L265) · NEW-1162 (L266) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | state là cờ môi trường cố định 1 = test / 2 = production; Stripe OAuth thất bại → trang chính bình thường, không lưu, không báo lỗi cho user. |
| Nguồn spec | payment-system-integration/web/api-spec.md:47 「`state` ｜ query ｜ int ｜ … `1` = test, `2` = production」; :79 「Stripe OAuth thất bại … Hiển thị trang chính bình thường, không lưu gì ｜ Log error, không hiện lỗi cho user trực tiếp」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | state là chuỗi ngẫu nhiên 40 ký tự, dùng 1 lần, gắn phiên + bot, hạn 30 phút; state thiếu / rỗng / sửa / cũ / đã dùng / bot khác / khác phiên / quá 30 phút (kể cả 1/2 kiểu cũ) bị từ chối trước khi đổi token, màn hiện alert 「この権限は許可されていません。」. |
| Khác ở đâu | Callback state=1 hợp lệ theo spec nay bị từ chối, thêm alert mà spec không có. Khách mất phiên LME, đổi bot ở tab khác hoặc onboarding Stripe > 30 phút sẽ bị chặn kết nối. |
| Ticket | #45158 AUTH-N4 |
| Kết quả chạy | 4/4 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — thuộc Q9 (chưa chốt) |
| (A) Giữ spec | Giữ spec state=1/2. |
| (B) Đổi spec theo TC | Đổi spec EP-01/02/03 theo #45158 — chốt thêm: 30 phút có đủ cho onboarding không, đổi bot ở tab khác, message có hợp ngữ cảnh; thêm TC luồng production (EP-03). |
| Mục 07 liên quan | F62-43 |

##### K-068 · Webhook Univapay STORE — xử lý theo charge lấy lại từ Univapay; body giả / charge không tồn tại / khác store bị từ chối

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Webhook Univapay store (POST /mobile/univapay-callback-payment) — salon / harness |
| Task | T8 |
| TC (dòng trong 06) | NEW-940 (L268) · NEW-941 (L270) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Webhook không xác thực, không verify chữ ký; job xử lý theo body; luôn trả {"status":"success"}. |
| Nguồn spec | payment-system-integration/web/api-spec.md:365-374 EP-10 Response 「{"status": "success"}」; web/logic-spec.md:182-190 「Endpoint này không có authentication — UnivaPay gọi trực tiếp. Không có signature verification」; bill-item/web/api-spec.md:174 EP-94 「Luôn trả {"status":"success"}」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Gọi lại API Univapay lấy charge đúng store trước khi xử lý; body giả (status / metadata) không được ghi nhận; charge không tồn tại / khác store bị từ chối (404 {"status":"failed"}), không dispatch job. STORE bỏ qua header Authorization (token sai vẫn xử lý). |
| Khác ở đâu | Spec: body báo successful là ghi nhận thanh toán (spec tự ghi rủi ro bảo mật); TC chỉ tin charge lấy lại. Thêm mâu thuẫn: NEW-941 cho STORE bỏ qua header theo code, trái kế hoạch #45238 'token sai bị từ chối'. |
| Ticket | #45158 AC-C6 / S-5; TICKET-45238 (mâu thuẫn về token STORE) |
| Kết quả chạy | 2/2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — thuộc Q9 (chưa chốt) |
| (A) Giữ spec | Giữ spec (tin body, luôn 200). |
| (B) Đổi spec theo TC | Đổi spec EP-10 / EP-94 theo #45158 S-5 (+ phần webhook ở bill-item / lesson / salon / event-booking); đồng thời chốt mâu thuẫn #45238 (kiểm token) vs code (không đọc Authorization). |
| Mục 07 liên quan | — |

##### K-069 · Webhook Univapay STORE — bot_id sai / bot chưa liên kết / không giải mã được → 404

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Webhook Univapay store (POST /mobile/univapay-callback-payment) |
| Task | T8 |
| TC (dòng trong 06) | NEW-452 (L368) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Webhook store luôn trả 200 success, không xác minh store / bot. |
| Nguồn spec | payment-system-integration/web/api-spec.md:365-374 EP-10 Response 「{"status": "success"}」; bill-item/web/api-spec.md:174 EP-94 「Luôn trả {"status":"success"}」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | HTTP 404 {"status":"failed"} khi Univapay không thấy charge ở store của bot hoặc metadata.bot_id ≠ body; bot chưa liên kết → 404, log 「VerifyUnivapayWebhook reject unknown store」 (Univapay ngừng gửi lại). |
| Khác ở đâu | Spec luôn 200. Với 404, webhook thật của bot đã 入れ替え hoặc đổi liên kết Univapay sau khi tạo charge sẽ bị từ chối ⇒ booking không được ghi nhận thanh toán, không có Chatwork. |
| Ticket | #45158 S-5 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; dòng nằm ở mục ✅ TC ĐÃ DUYỆT (B) — duyệt 2026-11-22 nhóm 'id bot khác / không tồn tại → 403/404' (file 06 nêu 'NEW-452 (webhook STORE sai bot → 404)'). Q9 (có NEW-452) vẫn ghi chưa chốt |
| (A) Giữ spec | Giữ spec (luôn 200). |
| (B) Đổi spec theo TC | Đổi spec EP-10 / EP-94 theo #45158 — chốt thêm case bot 入れ替え / đổi liên kết Univapay sau khi tạo charge. |
| Mục 07 liên quan | — |

##### K-070 · Webhook Univapay (STORE + SYSTEM) — API Univapay lỗi / timeout / 5xx / 429 / key store sai → 503 + Chatwork, chưa ghi nhận thanh toán

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Webhook /univapay/get-callback-webhook (SYSTEM) + /mobile/univapay-callback-payment (STORE) |
| Task | T8 |
| TC (dòng trong 06) | NEW-1166 (L267) · NEW-942 (L269) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | STORE luôn 200 success, xử lý theo body, không gọi lại API Univapay, không cần key store. Endpoint SYSTEM không có trong spec. |
| Nguồn spec | payment-system-integration/web/api-spec.md:365-374 EP-10 Response 「{"status": "success"}」; web/logic-spec.md:182-190 「5. Trả về { status: "success" }」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Gọi lại API Univapay; timeout / 5xx / 429 hoặc key store sai (401/403) ⇒ HTTP 503 {"status":"failed"}, gửi Chatwork (không lộ secret), booking / claim không đổi tới khi Univapay gửi lại. |
| Khác ở đâu | Trước fix webhook vẫn ghi nhận theo body. Nay bot có key Univapay sai / đã đổi mà chưa cập nhật LME ⇒ khách đã trả tiền nhưng booking không được ghi nhận; Chatwork bắn mỗi lần Univapay retry (chưa throttle). |
| Ticket | #45158 S-5 (TICKET-45229: PM chốt xác minh webhook bằng gọi lại API Univapay); TICKET-45238 |
| Kết quả chạy | 2/2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — thuộc Q9 (chưa chốt) |
| (A) Giữ spec | Giữ spec (tin body, luôn 200). |
| (B) Đổi spec theo TC | Đổi spec webhook theo #45158 S-5 — chốt thêm chính sách retry của Univapay (số lần / thời gian tối đa) và case key store sai. |
| Mục 07 liên quan | — |

##### K-071 · お支払い期間の変更 — huỷ chuyển khoản gia hạn lần 2 từ tab cũ không huỷ hợp đồng (EP-28 cancelTransfer)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | お支払い期間の変更 (/basic/change-bill-type/{id}) → EP-28 cancelTransfer |
| Task | T8 |
| TC (dòng trong 06) | NEW-229 (L262) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | cancelTransfer: hợp đồng chờ thanh toán (status_payment=5, chưa quá hạn) → status_payment=1; không rơi vào nhánh nào → mặc định SET CANCEL (huỷ hợp đồng). |
| Nguồn spec | detail-contract/web/api-spec.md:622-629 EP-28 「Chờ thanh toán (status_payment=5, chưa quá hạn): Set status_payment=1」 … 「Mặc định: Set CANCEL」; feature-spec.md:110 「Mặc định: SET CANCEL」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Lần huỷ thứ 2 (status_payment đã =1) không làm gì: hợp đồng vẫn status=1 「正常」, các cột cancel NULL, hạn giữ nguyên. |
| Khác ở đâu | Theo spec lần 2 rơi nhánh mặc định CANCEL ⇒ hợp đồng khách bị huỷ; TC giữ 正常. Đúng hướng bảo vệ khách nhưng là đổi rule EP-28; rule lấy từ oracle (AI). |
| Ticket | #41127 — rule 'lần huỷ thứ hai từ tab cũ không được huỷ hợp đồng' lấy từ oracle |
| Kết quả chạy | pass · bug #45372 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec: lần 2 rơi nhánh CANCEL (huỷ hợp đồng khách) — không hợp lý. |
| (B) Đổi spec theo TC | Đổi EP-28: hợp đồng không còn chờ chuyển khoản ⇒ không làm gì / báo lỗi, không huỷ — cập nhật detail-contract §2.1.1 + api-spec EP-28. |
| Mục 07 liên quan | — |

##### K-072 · 契約詳細 → 解約 khi đang chờ chuyển khoản gia hạn (status_payment=4) — khôi phục cờ / hạn trước rồi mới 解約

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 契約詳細 → 解約 (/basic/detail-contract/{id}/cancel) |
| Task | T8 |
| TC (dòng trong 06) | NEW-936 (L271) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | saveCancelReason: quá hạn hoặc status_payment=2 ⇒ CANCEL; chưa quá hạn ⇒ WAITING_CANCEL; không đụng status_payment / charge chuyển khoản. Chốt #41127 chỉ gồm huỷ chuyển khoản + đổi sang thẻ. |
| Nguồn spec | detail-contract/web/logic-spec.md:278-289 saveCancelReason (chưa quá hạn ⇒ WAITING_CANCEL — không đụng status_payment / charge chuyển khoản); 01-bug-task.md:21 chốt #41127 chỉ gồm huỷ chuyển khoản + đổi sang thẻ |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Hợp đồng status_payment=4: khôi phục trạng thái thanh toán và hạn về giá trị trước khi chờ, rồi hoàn tất 解約; hợp đồng không còn 入金待ち. |
| Khác ở đâu | Spec giữ status_payment=4 + charge đang chờ khi 解約 hợp đồng còn hạn. TC mở rộng #41127 sang 解約 (căn cứ oracle claude-qa #10522 — AI) và không nói charge chuyển khoản có bị huỷ trên Univapay không. |
| Ticket | #41127 · bug #45453 |
| Kết quả chạy | pass · bug #45453 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec: 解約 không đụng cờ 4 → sửa TC, đóng bug #45453. |
| (B) Đổi spec theo TC | Mở rộng chốt #41127 sang 解約 → bổ sung spec (gồm xử lý charge chuyển khoản). |
| Mục 07 liên quan | F62-06 |

##### K-073 · 契約情報・領収書 — gia hạn đang 入金待ち: nút 振込キャンセル hiện ở trạng thái disabled

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 契約情報・領収書 (/basic/point-settings) → 契約詳細 |
| Task | T8 |
| TC (dòng trong 06) | NEW-1357 (L187) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt 2026-10-16: hợp đồng gia hạn đang chờ chuyển khoản KHÔNG có nút 振込キャンセル, chỉ có 「契約詳細」. |
| Nguồn spec | detail-contract/feature-spec.md:87 「Gia hạn 1 năm (契約期間の延長) ｜ 「契約詳細」 (không có 振込キャンセル)」; kho fa031 TC-BLP-117 「Dòng hiện status 入金待ち và nút「契約詳細」(KHÔNG có 振込キャンセル)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Nút 振込キャンセル vẫn hiện nhưng disabled ('Expected UI theo xác nhận QA'); クレジットカードに変更する disabled. |
| Khác ở đâu | TC kỳ vọng có nút (disabled), spec + Leader nói không có nút. Phần クレジットカードに変更する disabled khớp kho TC-BLP-117. |
| Ticket | #41127 |
| Kết quả chạy | fail |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống — TC trái quyết định Leader 2026-10-16 (§1.2); cặp mâu thuẫn NEW-1060 ↔ NEW-1357 thuộc Q24 (chưa chốt) |
| (A) Giữ spec | Sửa TC: danh sách không có nút 振込キャンセル (chỉ 「契約詳細」), giữ ý クレジットカードに変更する disabled. |
| (B) Đổi spec theo TC | Leader đổi quyết định 2026-10-16, cho phép hiện nút disabled. |
| Mục 07 liên quan | — |

##### K-074 · 契約詳細 「次回決済日」 = expired_date_contract + 1 ngày

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 契約詳細 (/basic/detail-contract/{id}) / 契約情報・領収書 — sau お支払い期間の変更, huỷ chuyển khoản, webhook Univapay gia hạn |
| Task | T8 |
| TC (dòng trong 06) | NEW-225 (L153) · NEW-232 (L402) · NEW-935 (L403) · NEW-441 (L404) · NEW-224 (L405) |
| Nhóm trong 06 | 1.1 · ✅B |
| Spec hiện tại | 次回決済日 đọc thẳng bot_contracts.expired_date_contract (cùng ngày hết hạn). |
| Nguồn spec | detail-contract/feature-spec.md:403 「｜ 9 ｜ Ngày TT tiếp ｜ … bot_contracts.expired_date_contract ｜ Read ｜ — ｜ Ngày hết hạn = ngày TT tiếp ｜」; db/db-mapping.md:468 「次回決済日 ｜ bot_contracts ｜ expired_date_contract ｜ Direct」; kho fa031 TC-BLP-130 |
| So với spec hiện tại (24/11) | Khớp — detail-contract/feature-spec.md:403 + db/db-mapping.md:468 — 次回決済日 = expired_date_contract + 1 ngày (sửa theo Q21) |
| TC / code sprint | 次回決済日 = expired_date_contract + 1 ngày (vd hạn hôm nay → ngày mai; hạn 30/11 → 01/12). |
| Khác ở đâu | Lệch 1 ngày so với spec / kho TC-BLP-130. Phần nghiệp vụ #41127 trong các TC (status_payment, giữ hạn, CANCEL_TRANSFER) khớp chốt. |
| Ticket | Không có ticket (NEW-224 ghi 'tái hiện #37142' ở tiêu đề) |
| Kết quả chạy | 4 pass (NEW-232, 935, 441, 224); NEW-225 skip |
| Mức | [MINOR] |
| Quyết định Leader | ✅ Theo TC (Q21, B) — Leader 22/11 cho NEW-232/935/441/224; NEW-225 cột trống nhưng Q21 ghi 'NEW-225 (lệch)' thuộc câu này. Q21 ghi đã sửa detail-contract; ⚠ kho TC-BLP-130 còn cần cập nhật |
| (A) Giữ spec | 次回決済日 = expired_date_contract → sửa expected TC. |
| (B) Đổi spec theo TC | +1 ngày → sửa spec detail-contract §4 #9 + db-mapping:468 + kho TC-BLP-130. |
| Mục 07 liên quan | — |

##### K-075 · Lưu thứ tự hợp đồng — id hợp đồng người khác → 403, order.* không phải số bị từ chối

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Hợp đồng — POST /ajax/point-settings/save-contract-position (EP-03) |
| Task | T8 |
| TC (dòng trong 06) | NEW-459 (L331) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Validation chỉ order required\|array; lỗi trả HTTP 200 + status=false; không kiểm id thuộc user. |
| Nguồn spec | detail-contract/web/api-spec.md:124 「`order` ｜ body ｜ array ｜ Có ｜ `required｜array`」; :136 「｜ 200 ｜ `{"status": false, "message": "..."}` — Validation error hoặc exception ｜」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | id hợp đồng người khác ⇒ HTTP 403 {"status":false,"message":"この権限は許可されていません。"}, không cập nhật cả mảng; order.* phải là số, sai bị từ chối validation, không 500. |
| Khác ở đâu | Thêm kiểm chủ + 403 và rule order.* numeric mà spec không có. Chỉ ảnh hưởng request giả mạo nếu FE luôn gửi id số. |
| Ticket | #45158 (commit 08c726758c) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Cột trống, chưa chốt. Phần 'id tài khoản khác → 403' trùng mô tả nhóm đã duyệt (B) 22/11 ('thao tác trên id của bot khác / tài khoản khác / id không tồn tại ⇒ 403/404') nhưng NEW-459 không có trong danh sách TC nêu tên của nhóm; phần order.* numeric chưa chốt |
| (A) Giữ spec | Giữ spec. |
| (B) Đổi spec theo TC | Cập nhật EP-03 theo #45158: order.* numeric + chỉ id trong phạm vi user/staff, ngoài phạm vi ⇒ 403. |
| Mục 07 liên quan | F62-26 |

##### K-076 · Lệnh univapay:check_status_webhook — bỏ qua bot đã xoá

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Lệnh univapay:check_status_webhook (job J5) |
| Task | T8 |
| TC (dòng trong 06) | NEW-464 (L332) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Quét mọi s_strip_bot có univapay_app_id + univapay_webhook_id khác null (không lọc bot đã xoá); OK → status_webhook=1, lỗi → 0 + notifyChatwork. |
| Nguồn spec | bill-item/job/job-spec.md:356 「s_strip_bot có univapay_app_id và univapay_webhook_id khác null」; :360 「OK → s_strip_bot.status_webhook = 1; lỗi → = 0 + notifyChatwork(...)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Bot is_deleted=1 không được kiểm (D giữ nguyên status_webhook=1). |
| Khác ở đâu | Phạm vi quét hẹp lại: bot đã xoá không còn bị kiểm và đổi cờ. (B4 của NEW-464 cũng kiểm tin Chatwork gộp — xem C-19.) |
| Ticket | #45230 B6 (commit 211cc2eb7e) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec. |
| (B) Đổi spec theo TC | Cập nhật J5 theo #45230 B6: loại bot đã xoá — cảnh báo vận hành nội bộ, không tác động khách. |
| Mục 07 liên quan | — |

##### K-077 · Lệnh univapay:check_status_webhook — gộp 1 tin Chatwork / lượt, chỉ báo khi store chuyển 1 → 0, không báo lặp

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Lệnh univapay:check_status_webhook (job J5) |
| Task | T8 |
| TC (dòng trong 06) | NEW-465 (L333) · NEW-1205 (L334) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Mỗi lần chạy, bot lỗi nào cũng notifyChatwork riêng. |
| Nguồn spec | bill-item/job/job-spec.md:360 「OK → s_strip_bot.status_webhook = 1; lỗi → = 0 + notifyChatwork(...)」; :793 log 「status webhook univapay error botId: {id}」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | 1 tin gộp / lượt (dòng 「store chuyển 1 → 0」 / 「lỗi khác/timeout」); store đã =0 thì lượt sau im lặng; store 403 → status_webhook=0, command không crash; tin không lộ token. |
| Khác ở đâu | Store hỏng kéo dài chỉ được báo 1 lần thay vì mỗi đêm; format tin đổi. Chỉ là cảnh báo vận hành nội bộ. NEW-464 (xếp ở C-18) cũng kiểm tin gộp ở B4. |
| Ticket | #45230 B6 (commit 211cc2eb7e) |
| Kết quả chạy | 2/2 pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ cảnh báo từng bot mỗi đêm. |
| (B) Đổi spec theo TC | Cập nhật J5 theo #45230 B6 (gộp tin + chỉ báo khi chuyển 1→0). |
| Mục 07 liên quan | — |

#### T9

##### K-078 · LIFF 商品販売 v2 — get-ucode lấy danh tính theo id_token, bỏ qua lineId client; token kênh khác bị từ chối

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /ajax/get-ucode-by-line-user-id (bill-item EP-88) |
| Task | T9 |
| TC (dòng trong 06) | NEW-1064 (L396) · NEW-1065 (L397) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Server tra u_code theo lineId client gửi (params lineId, botId, retry); không có id_token. |
| Nguồn spec | bill-item/web/api-spec.md:511-521 EP-88 — params chỉ `lineId`, `botId`, `retry`; bill-item/feature-spec.md:347 「Định danh người mua dựa trên `u_code` (mã `bot_line_user`) truyền trong URL, lấy qua LIFF bằng **EP-88**」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | id_token U1 + lineId U2 ⇒ chỉ trả u_code U1; token kênh B1 gọi botId B2 ⇒ từ chối ('thường 403'), không trả uCode B2. |
| Khác ở đâu | Theo spec lineId U2 trả u_code U2, botId B2 + lineId bạn B2 trả uCode; TC cho id_token quyết định danh tính. NEW-1065 ghi 'thường 403' — chưa chốt mã, trái RULE-13. 07 chỉ có nhánh LINE verify lỗi (F62-44) và token hết hạn / sai (F62-45), không có nhánh token hợp lệ khác lineId / khác kênh. |
| Ticket | #45154 |
| Kết quả chạy | 2/2 pass |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC (Q8, B) — LIFF bắt id_token: thiếu/sai → 403, botId không tồn tại → 404. Leader 22/11 |
| (A) Giữ spec | Giữ spec: tra u_code theo lineId client gửi, không cần id_token. |
| (B) Đổi spec theo TC | Danh tính từ id_token LIFF, thiếu/sai/khác kênh ⇒ 403 「この権限は許可されていません。」 — cập nhật EP-88, chốt ngoại lệ bot chưa cấu hình kênh (NEW-6) và mã cụ thể cho NEW-1065. |
| Mục 07 liên quan | F62-44 · F62-45 |

##### K-079 · LIFF 商品販売 v2 — get-ucode botId không tồn tại / không hợp lệ → 404

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /ajax/get-ucode-by-line-user-id (bill-item EP-88) |
| Task | T9 |
| TC (dòng trong 06) | NEW-9 (L369) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Không mô tả nhánh botId không tồn tại; response chỉ có status true/false (uCode / url kết bạn / msgError). |
| Nguồn spec | bill-item/web/api-spec.md:511-521 EP-88 「**Response**: `{"status": true, "uCode": "…"}` / `{"status": false, "url": "<url_add_friend>"}` / `{"status": false, "msgError": "商品販売ページ中に…"}`」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | botId không tồn tại / không hợp lệ ⇒ 404; id_token giả / hết hạn / sai kiểu ⇒ 403, không trả uCode, không 500. |
| Khác ở đâu | Thêm mã 404 cho API khách đang dùng. Phần token → 403 đã có ở F62-45; riêng 'token hết hạn → 403' của TC khác mốc 2 của F62-45 (HTTP 200 + câu base 「商品販売ページ中に…」). |
| Ticket | #45154 |
| Kết quả chạy | skip |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC (Q8, B) — botId không tồn tại → 404, Leader 22/11; cũng nằm trong nhóm duyệt (B) 22/11 'id bot khác / không tồn tại → 403/404' (file 06 nêu 'NEW-9 (get-ucode botId sai → 404)') |
| (A) Giữ spec | Giữ spec: get-ucode tra u_code theo lineId client gửi, không cần id_token. |
| (B) Đổi spec theo TC | Đổi spec EP-88 theo #45154: thiếu/sai token ⇒ 403, botId sai ⇒ 404. |
| Mục 07 liên quan | F62-45 · F62-44 |

##### K-080 · イベント予約 LIFF public — chống IDOR, bắt buộc token chính chủ (cancel-v2 / change-booking / rollback / get-history-booking-app)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /ajax/booking-event/cancel-v2 · change-booking · delete/rollback-confirm-fail · /mobile/get-history-booking-app (EP-73…) |
| Task | T9 |
| TC (dòng trong 06) | NEW-1108 (L393) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Endpoint AJAX public cho LINE user không có middleware auth; định danh theo tham số client gửi. |
| Nguồn spec | event-booking/web/api-spec.md:21 「AJAX public LINE User ｜ `/ajax` … ｜ *(không có middleware auth)*」; :117 「### 2.4 Public — LINE User (không auth)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Request thiếu token / sai line_id bị coi là trái quyền và bị từ chối (403 / 404 / dữ liệu rỗng 'theo contract'), không đổi booking / slot / payment / actions; chính chủ chạy đúng. |
| Khác ở đâu | Spec không đòi token; TC từ chối request thiếu token, chưa chốt mã HTTP từng endpoint. 07 chỉ có nhánh huỷ cancel-v2 (không xác định người huỷ → 401 như base; LINE lỗi → huỷ theo line_user_id client; token huỷ ?userId=), không nói change-booking / rollback / get-history. |
| Ticket | #45154 T05-11 / #42413 (BK-T1, nhánh riêng chưa merge) |
| Kết quả chạy | skip |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC (Q8, B) — LIFF bắt id_token: thiếu/sai → 403, botId không tồn tại → 404. Leader 22/11 |
| (A) Giữ spec | Giữ public như spec (chỉ chặn IDOR, không đòi token mới). |
| (B) Đổi spec theo TC | Bắt buộc id_token / u_code chính chủ, trái quyền ⇒ 403/404 — chốt mã từng endpoint và hành vi cho trình duyệt ngoài / JS cache cũ. |
| Mục 07 liên quan | F62-46 · F62-47 · F62-48 |

##### K-081 · イベント予約 LIFF — preview admin bị 403 khi update / cancel

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Event LIFF — cancel-v2 / change-booking / rollback-change-booking-confirm-fail (EP-73/74/76) |
| Task | T9 |
| TC (dòng trong 06) | NEW-1116 (L131) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Spec event không có luật chặn preview khi update / cancel (preview chỉ có EP-15/16); ở lesson preview là chế độ xem thử, không có nhánh 403. |
| Nguồn spec | event-booking/web/api-spec.md:21 (AJAX public không auth); lesson api-spec-public.md:21 「`uCode == 'preview'` ⇒ `$lineId = 'preview'`, bỏ qua lọc filter bạn bè」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Preview admin bị 403 khi update / cancel; thao tác khác chủ 403; không nhân đôi booking / counter. |
| Khác ở đâu | TC thêm luật mới 'preview ⇒ 403' với căn cứ 'quyết định đã chấp nhận' không nêu người chốt / ticket. Phần 'khác chủ 403' cùng câu hỏi NEW-1108 (C-22). |
| Ticket | #45154 T05-19 / #42413 — nguồn 'quyết định đã chấp nhận' không truy vết được |
| Kết quả chạy | skip |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (cột trống); phần 'khác chủ 403' đi theo Q8 ✅ (B) |
| (A) Giữ spec | Preview giữ hành vi cũ (không chặn 403). |
| (B) Đổi spec theo TC | Chốt preview admin bị 403 khi update / cancel — ghi rõ người chốt và bổ sung vào spec event. |
| Mục 07 liên quan | F62-46 |

##### K-082 · サロン / レッスン予約 LIFF public — history / detail / check-friend bắt credential; LIFF sai kênh / thiếu openid → 403

| Mục | Nội dung |
|---|---|
| Màn / endpoint | LIFF Salon / Lesson — API history / detail / check-friend (lesson EP-P15/P16/P17) |
| Task | T9 |
| TC (dòng trong 06) | NEW-1114 (L394) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Danh tính chỉ dựa vào line_user_id client gửi hoặc uCode trên URL; không token, không chữ ký. |
| Nguồn spec | lesson-booking/web/api-spec-public.md:19 「Danh tính người dùng ｜ Chỉ dựa vào tham số **`line_user_id`** (= `line_user.line_id`) do client gửi, hoặc `uCode` trên URL. Không token, không chữ ký」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Thiếu credential hợp lệ (id_token / u_code chính chủ) ⇒ 403; LIFF khác kênh hoặc không cấp scope openid ⇒ 403; link u_code chính chủ vẫn chạy. |
| Khác ở đâu | Spec: line_user_id client gửi là đủ để xem history / detail. TC chặn 403 — bot có LIFF không cấp openid sẽ chặn khách thật. |
| Ticket | #45154 T05-17 / #42437 (CAL-T2, nhánh riêng chưa merge) |
| Kết quả chạy | fail |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC (Q8, B) — Leader 22/11 (⚠ bot thiếu scope openid có thể chặn khách thật — OEM) |
| (A) Giữ spec | Giữ spec: định danh bằng line_user_id / u_code như cũ. |
| (B) Đổi spec theo TC | Bắt buộc id_token (hoặc u_code chính chủ), 403 khi thiếu / sai kênh / thiếu openid — OEM duyệt + rà bot đang dùng LIFF không có openid. |
| Mục 07 liên quan | F62-48 |

##### K-083 · サロン / レッスン予約 thanh toán UnivaPay — get-info-card / create-customer đòi danh tính, bot lấy từ calendar

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /ajax/calendar/get-info-card-event-booking (EP-P09) · /ajax/calendar/call-create-customer-id (EP-P08) + bản salon |
| Task | T9 |
| TC (dòng trong 06) | NEW-1115 (L395) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Không cần danh tính user; botId / token UnivaPay / environment do client gửi; không đối chiếu calendar->bot_id. |
| Nguồn spec | lesson-booking/web/api-spec-public.md:284-289 EP-P08 (`calendarId`, `botId`), :304-316 EP-P09 (`botId`, `token` UnivaPay, `environment` do client gửi — không có danh tính user); :903 S-13 「botId do client gửi, không đối chiếu calendar->bot_id」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Bot xác định từ calendar; yêu cầu token / u_code chính chủ; sai credential ⇒ 4xx, không lộ dữ liệu, không 500. |
| Khác ở đâu | Đổi luồng thanh toán của khách: request thiếu / sai danh tính bị chặn. Mã + message hiển thị cho khách chưa chốt. |
| Ticket | #45154 T05-18 / #42437 |
| Kết quả chạy | skip |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC (Q8, B) — Leader 22/11 |
| (A) Giữ spec | Giữ spec (chỉ sửa đối chiếu bot ↔ calendar). |
| (B) Đổi spec theo TC | get-info-card / create-customer đòi danh tính chính chủ, 4xx khi sai — chốt mã + message hiển thị cho khách. |
| Mục 07 liên quan | — |

##### K-084 · サロン予約 — 削除済み予約: cho gán / đổi staff (link phân công + EP-46) trên booking đã xoá

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Salon admin — tab 削除済み予約 → chi tiết booking; POST /basic/calendar-salon/{id}/save-staff-assignment (EP-46) |
| Task | T9 |
| TC (dòng trong 06) | NEW-1098 (L274) · NEW-1099 (L272) · NEW-1100 (L336) · NEW-1101 (L335) · NEW-1102 (L273) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Kho: chi tiết booking đã xoá chỉ xem, không thao tác; spec salon chỉ có phân công từ panel booking, EP-53 chỉ GET danh sách — không nói booking đã xoá được đổi staff. |
| Nguồn spec | kho-tcs/fa020-datlichsalon-サロン・面談予約.md:298 TC-SLN-142 「Bấm 詳細: mở detail booking đã xóa (chỉ xem, không thao tác được)」; salon feature-spec.md:296-301 (phân công chỉ từ panel booking, UPDATE staff_id) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Detail booking đã xoá hiện link スタッフを割り当てる／スタッフの割り当てを変更する; đổi staff SA1→SA2 / gán / về 指定なし trả 200 success, ghi 1 dòng lịch sử, giữ deleted_at, không side effect (remind / Google / Sheet / LINE); staff bị block Google → 「指定の時間帯はブロックされています。予約時間を変更してください。」. |
| Khác ở đâu | Thao tác trên booking đã xoá là hành vi mới, đổi UI admin đang dùng. Chi tiết phụ (nhãn lịch sử, message block Google, không ghi Sheet) khớp kho TC-SLN-277 / 116 / 382; chỉ tiền đề 'thao tác được' trái kho TC-SLN-142. |
| Ticket | #45154 T05-01…T05-05 / #42439 (CAL-T4) — bản sửa #42439 ở nhánh riêng, chưa merge #45229 |
| Kết quả chạy | 5/5 pass; bug #46212 (NEW-1098), #46215 (NEW-1099), #46282 (NEW-1101), #46218 (NEW-1102) |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ như kho TC-SLN-142: booking đã xoá chỉ xem, không có link phân công, API đổi staff trên booking đã xoá phải bị từ chối. |
| (B) Đổi spec theo TC | Cho gán / đổi staff trên booking đã xoá (giữ deleted_at, ghi lịch sử, không side effect) — cập nhật kho TC-SLN-142 + spec EP-46 / EP-53. |
| Mục 07 liên quan | — |

#### T10

##### K-085 · レッスン予約 予約システムの削除 — response gửi mã (EP-69) không còn trả mã; sai mã (EP-70) trả 422

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /ajax/calendar/send-mail/delete (EP-69), check-author/delete (EP-70) |
| Task | T10 |
| TC (dòng trong 06) | NEW-1023 (L275) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-69 trả {success:true, code:<mã 10 ký tự>} (lỗ hổng A-05). Sai mã trả body success=false 「認証コードが間違っています。」, không ghi mã HTTP (quy ước 200). |
| Nguồn spec | lesson-booking/web/api-spec.md:1008 — 「Response OK: {"success": true, "code": "<mã 10 ký tự>", "message": "Send mail success"}」 · :1011 (🔴 A-05) · :1026 — 「Sai mã: {"success": false, "message": "認証コードが間違っています。"}」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Response gửi mã: 200 success=true, code rỗng, mã chỉ đi qua mail tới admin đang đăng nhập. Sai mã → 「認証コードが間違っています。」 (422), lịch không bị xoá. |
| Khác ở đâu | Đổi contract response EP-69 (bỏ code — vá A-05). Phụ: sai mã TC đòi HTTP 422, spec chỉ có body success=false. |
| Ticket | #45480 (bug Studio 5325) — sửa A-05 |
| Kết quả chạy | pass · bug #45480 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Thuộc Q18 — Leader chốt 22/11 (B) Theo TC (xoá lịch lesson bằng mã: bỏ code + 403/404/400/422). |
| (A) Giữ spec | Duyệt spec change theo #45480: bỏ code khỏi response EP-69 + sai mã trả 422, cập nhật api-spec EP-69/EP-70 (xác nhận FE không còn đọc code và hiện đúng message khi nhận 422). |
| (B) Đổi spec theo TC | Giữ contract cũ (không khuyến nghị — lộ mã). |
| Mục 07 liên quan | — |

##### K-086 · API gửi mã xoá lịch lesson / salon — lịch bot khác / không tồn tại / thiếu id trả 403/404/400; salon EP-43 cũng bỏ mã khỏi response

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /ajax/calendar/send-mail/delete (lesson EP-69) + POST /ajax/calendar-salon/send-mail/delete (salon EP-43) |
| Task | T10 |
| TC (dòng trong 06) | NEW-1024 (L370) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Response OK có code. Lịch không thuộc bot / không tồn tại → body success=false 「Calendar does not exist」, không nêu 4xx. Salon không nêu body response. |
| Nguồn spec | lesson-booking/web/api-spec.md:1008 (response OK có `code`) · :1009 — 「Lỗi: {"success": false, "message": "Calendar does not exist"} hoặc {"success": false, "message": "<exception message>"}」 · logic-spec.md:64 · salon feature-spec.md:487-501 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Lesson + salon: 200 success=true, code = '' (mã không có ở body/header). Lịch bot khác → 403, không gửi mail; id không tồn tại → 404; thiếu id → 400; không 500, không đổi DB. |
| Khác ở đâu | Bỏ code theo #45480 (cùng hướng với NEW-1023). Phần 403/404/400 chỉ căn cứ code denyCalendar + validateInput @4be99cac0f và #41474 (không có trong danh sách ticket sprint). |
| Ticket | #45480 (bug 5325); phần 403/404/400: #41474 + code @4be99cac0f (code-only) |
| Kết quả chạy | pass · bug #45480 |
| Mức | [MAJOR] |
| Quyết định Leader | Mục OK-B (Leader đã duyệt đổi spec theo TC), cột Quyết định trống. Thuộc Q7 — chốt 22/11 (B): id bot khác / không tồn tại → 403/404. |
| (A) Giữ spec | Chốt cả 2 thay đổi (bỏ code + lỗi 403/404/400), cập nhật api-spec EP-69 lesson + EP-43 salon. |
| (B) Đổi spec theo TC | Chỉ duyệt bỏ code theo #45480; lỗi cross-bot / không tồn tại giữ body 「Calendar does not exist」 → sửa expected B2/B3. |
| Mục 07 liên quan | — |

#### T13

##### K-087 · Chat 1:1 共有リンクをコピー — link 1:1 mở 友だち詳細 (my_page) thay vì màn chat 1:1

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/chat-v3 header — 「共有リンクをコピー」 |
| Task | T13 |
| TC (dòng trong 06) | NEW-1043 (L132) · NEW-1034 (L133) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Link 1:1 dán ra phải mở đúng màn chat 1:1 của friend (deep link chat 1:1 = /basic/chat-v3?friend_id={id}). Spec chat-11 không mô tả icon 共有リンク. |
| Nguồn spec | kho-tcs/fa001-chat11-11チャット.md:274 — TC-CHT-146 'Link dán ra mở đúng màn chat 1:1 của friend A' · chat-management/ui/ui-spec.md:75,84 — deep link /basic/chat-v3?friend_id={id} |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Link 1:1 = <URL app>/basic/friendlist/my_page/<line_user_id>, mở trang 友だち詳細 (HTTP 200, 'giống trước'). NEW-1043 thêm: link nhóm = /basic/chat-v3?friend_id=<id nhóm>; link hội thoại đã ẩn phải chọn đúng hội thoại (QA65). |
| Khác ở đâu | Kho: link 1:1 mở màn chat 1:1; TC (theo code): mở my_page. Phần link nhóm của NEW-1043 đã có ở F62-81 (mốc 2 nhóm không còn 共有リンクをコピー); quy tắc link hội thoại ẩn (QA65) spec chưa mô tả. |
| Ticket | NEW-1043: #45554 / #45559 (QA64, QA65) · NEW-1034: không ticket nào yêu cầu đổi link 1:1 (TC gắn #45551/#45460) |
| Kết quả chạy | NEW-1043 pass · bug #45559; NEW-1034 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt (cột trống). Nhánh 1:1 không thấy trong Q nào; phần link nhóm liên quan Q22 (chốt 22/11: 共有リンク nhóm KHÔNG hiện). |
| (A) Giữ spec | Link 1:1 theo kho (mở chat-v3) → sửa TC/code. |
| (B) Đổi spec theo TC | Giữ my_page → sửa kho TC-CHT-146; NEW-1043 thêm: chốt link nhóm ?friend_id và quy tắc link hội thoại ẩn (QA65) vào spec. |
| Mục 07 liên quan | F62-81 |

##### K-088 · API app mobile gửi tin — bot không thuộc user / conversation không tồn tại trả 200 result:error

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /api/mobile/chat/v2/send-message, /api/mobile/chat/send-template, /api/mobile/chat/v2/send-media |
| Task | T13 |
| TC (dòng trong 06) | NEW-1053 (L188) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Quy ước Leader: truy cập bot khác / bot không tồn tại → 403/404; chỉ lỗi nghiệp vụ mới được 200 + result=error. |
| Nguồn spec | memory lme-app-badge-rule.md — '… bot_id không tồn tại → 403/404' · memory salon-app-api-http-codes.md — 'Truy cập / thao tác … của bot khác → bắt buộc HTTP 403 hoặc 404; trả 200 là bug' · framework/checklist-lme.md:83 RULE-13 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mọi ca lệch (F1+F2, G1+G2, conversationId không tồn tại, botIdCurrent không thuộc user) → HTTP 200 result:'error' (bot_invalid_setting / conversation_recipient_mismatch), không push, không ghi tin. |
| Khác ở đâu | TC chấp nhận 200 + result:error cho cross-bot / conversation không tồn tại; quy ước Leader đòi 403/404. F62-79 chỉ ghi API app trả 200 result:error cho lỗi gửi (quá 5000 / LINE lỗi), không nói cross-bot. |
| Ticket | #45585 / #45590 |
| Kết quả chạy | pass · bug #45590 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Dòng mục 1.2 — trái quyết định Leader đã chốt (cross-bot / không tồn tại → 403/404, RULE-13). Không thấy trong danh sách TC của Q nào. |
| (A) Giữ spec | Theo quyết định Leader: botIdCurrent khác bot / conversation không tồn tại ⇒ 403/404, sửa TC + báo Dev. |
| (B) Đổi spec theo TC | Mở rộng ngoại lệ 200+result=error cho API chat app → cập nhật memory/RULE-13. |
| Mục 07 liên quan | F62-79 |

##### K-089 · unblock-friend — listLineId chứa id của bot khác bị bỏ qua im lặng (không lỗi)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /basic/friendlist/unblock-friend |
| Task | T13 |
| TC (dòng trong 06) | NEW-1045 (L189) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | RULE-13: bot A truy cập / sửa dữ liệu bot B → 403 hoặc 404. Spec friend-list: lỗi trả 500 {success:false}. |
| Nguồn spec | framework/checklist-lme.md:83 RULE-13 — '403 hoặc 404 ｜ Bot A access/sửa dữ liệu của bot B' · memory salon-app-api-http-codes.md · friend-list/web/api-spec.md:459 — 'Response lỗi (500): {"success": false}' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | listLineId có id bot khác: không lỗi, bỏ qua id đó (log ghi bỏ qua), không gọi LINE; id hợp lệ vẫn bỏ chặn. Thiếu / sai listLineId → 400 'listLineId is required.'. |
| Khác ở đâu | B2 chấp nhận 'không lỗi' (200) khi có id bot khác — trái quy ước Leader 403/404. B1 trả 400 khác spec (500) nhưng khớp RULE-13 (400/422). |
| Ticket | #45555 |
| Kết quả chạy | pass · bug #45560 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Dòng mục 1.2 — trái RULE-13 (id bot khác → 403/404). Cần chốt thêm ca trộn id hợp lệ + id bot khác. |
| (A) Giữ spec | Theo RULE-13: có id bot khác ⇒ 403/404 (cần chốt thêm ca trộn id hợp lệ + id bot khác). |
| (B) Đổi spec theo TC | Chấp nhận bỏ qua im lặng với batch → ghi ngoại lệ vào RULE-13. |
| Mục 07 liên quan | — |

##### K-090 · Bỏ chặn hội thoại nhóm LINE (グループチャット 「ブロック」 / chat-v3 「ブロック解除」) — không gọi LINE, không tạo tin 「ブロックを解除しました」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | グループチャット / chat-v3 banner 「ブロックしています」 → POST /basic/friendlist/unblock-friend (EP-13) |
| Task | T13 |
| TC (dòng trong 06) | NEW-1032 (L276) · NEW-1044 (L278) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | unblock-friend luôn gọi LINE getProfile, còn follow mới set is_blocked = 0 và tạo tin unblock; chỉ có luồng 1:1 (danh sách ブロックした chỉ conversation_kind = 0). |
| Nguồn spec | friend-list/web/api-spec.md:447-468 EP-13 — '1. Kiểm tra bạn bè còn follow trên LINE không (gọi LINE API getProfile) 2. Nếu còn follow → set is_blocked = 0 …, tạo message unblock trong messages_v2s' · friend-list/web/api-spec.md:440 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Với nhóm: bỏ chặn thành công (is_blocked=0, blocked_by=0), không gọi LINE, không tạo tin 「ブロックを解除しました」, nhóm hiện lại ở グループチャット sau reload. Có nút 「ブロック解除」 cho nhóm ở chat-v3. |
| Khác ở đâu | Spec chỉ có bỏ chặn 1:1 (gọi LINE, tạo tin). TC thêm nhánh nhóm không gọi LINE / không tạo tin; menu 「ブロック」 trên màn nhóm cũng là chức năng mới (#495), spec chưa mô tả. Nhánh 1:1 vẫn như spec. |
| Ticket | #45551 / #45555 (oracle tạm QA64) |
| Kết quả chạy | NEW-1032 pass · bug #45555, #45556; NEW-1044 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Thuộc Q22 — chốt một phần 22/11: ブロック nhóm GIỮ test (prod sai); phạm vi khác chưa chốt. |
| (A) Giữ spec | Giữ EP-13 như spec — không hỗ trợ bỏ chặn nhóm. |
| (B) Đổi spec theo TC | Bổ sung spec EP-13 nhánh nhóm: nút 「ブロック解除」 ở chat-v3, không gọi LINE, không tạo tin, chỉ đổi is_blocked/blocked_by. |
| Mục 07 liên quan | F62-81 |

##### K-091 · Chat 1:1 「テンプレート送信」 — template button thiếu tên nút trả HTTP 422

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/chat-v3 — 「テンプレート送信」 POST /basic/send-template-v2 (EP-10) |
| Task | T13 |
| TC (dòng trong 06) | NEW-1138 (L277) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | LINE từ chối payload → HTTP 200 + success:false (EP-10 dùng chung ChatService, spec không ghi mã lỗi riêng). |
| Nguồn spec | chat-11/web/api-spec.md:269 — 「｜ 200 ｜ `success: false` ｜ Loi gui LINE API ｜」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Template Button không có name button bị từ chối khi gửi: HTTP 422, success=false kèm thông báo lỗi. |
| Khác ở đâu | Spec 200 + success:false; TC đòi 422 (căn cứ 「QA bổ sung 11/11/2026」). Bản sửa sau lượt 1 chỉ viết lại câu, vẫn 422. F62-79 chỉ ghi 422 cho tin chữ quá 5000 ký tự, không nói template button thiếu tên. |
| Ticket | #42241 — Q5 |
| Kết quả chạy | fail · bug #46361 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Thuộc Q5 — Q5 chốt 22/11: 422 cho text > 5000 / hết 1000 tin Free / bị chặn, không nêu ca template button thiếu tên nút → coi như chưa chốt. |
| (A) Giữ spec | Giữ 200 + success:false → sửa expected. |
| (B) Đổi spec theo TC | Đổi spec chat-11 EP-10 sang 422. |
| Mục 07 liên quan | F62-79 |

##### K-092 · トークリスト (チャット管理) modal trả lời — gửi text 5001 ký tự trả HTTP 422

| Mục | Nội dung |
|---|---|
| Màn / endpoint | チャット管理 / Talk list — modal trả lời (EP-04) |
| Task | T13 |
| TC (dòng trong 06) | NEW-1140 (L279) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | LINE API từ chối → HTTP 200 {success:false, msg: <LINE API error raw body>}. |
| Nguồn spec | chat-management/web/api-spec.md:222 (EP-04) — 「｜ 200 ｜ Gửi LINE API thất bại ｜ `{"success": false, "msg": "{LINE API error raw body}"}` ｜」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Gửi text 5001 ký tự → HTTP 422, body thất bại, UI báo lỗi; không 500/502/5xx. |
| Khác ở đâu | Spec 200 + success:false khi LINE từ chối; TC đòi 422. F62-79 có cùng quy tắc 422 quá 5000 nhưng chỉ cho Chat 1:1 (chat-v3), không nói トークリスト. |
| Ticket | #42241 — Q5 |
| Kết quả chạy | skip |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Thuộc Q5 — Leader chốt 22/11: 422 cho text > 5000 (theo TC). |
| (A) Giữ spec | Giữ 200 + success:false → sửa expected. |
| (B) Đổi spec theo TC | Đổi spec chat-management EP-04 sang 422. |
| Mục 07 liên quan | F62-79 |

##### K-093 · グループチャット gửi qua endpoint chat-v3 — hội thoại bị chặn trả 422, nhóm của bot khác 403/404

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/chat/group — send-message-v2 / send-sticker-v2 / send-media-v2 |
| Task | T13 |
| TC (dòng trong 06) | NEW-1052 (L371) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Bạn / hội thoại bị chặn → 200 success:false 「ブロックしていますので、メッセージが送信できません。」; LINE lỗi → 200 success:false. |
| Nguồn spec | chat-11/web/api-spec.md:263-269 — 「200 ｜ success: false ｜ User bi blocked: 「ブロックしていますので、メッセージが送信できません。」」 và 「200 ｜ success: false ｜ Loi gui LINE API」 · framework/checklist-lme.md RULE-13 (502 cho lỗi bên thứ 3) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | LINE lỗi → 424, ô nhập giữ nội dung. 3 endpoint v2 với nhóm bị chặn → 422, không tạo tin, không gọi LINE; với nhóm bot B → 403/404, không ghi dữ liệu. |
| Khác ở đâu | 424 cho LINE lỗi đã có ở F62-79. Chưa có trong 07: 422 cho hội thoại bị chặn (spec 200 + câu chặn) và 403/404 cho nhóm bot khác. Endpoint dùng chung với Chat 1:1 nên mã đổi luôn cho 1:1. |
| Ticket | #45581 · #42241 |
| Kết quả chạy | pass · bug #45585, #45586, #45587 |
| Mức | [MAJOR] |
| Quyết định Leader | Mục OK-B, cột Quyết định trống. Thuộc Q5 — chốt 22/11: 422 cho bị chặn, LINE 5xx = 502/424; NEW-1052 còn phải chạy thật. |
| (A) Giữ spec | Giữ 200 success:false → sửa B7/B8. |
| (B) Đổi spec theo TC | 424/422/403/404 → sửa spec chat-11 + RULE-13 (gộp Q5/Q7). |
| Mục 07 liên quan | F62-79 · F62-81 |

##### K-094 · Chat 1:1 (chat-v3) gửi tin / ảnh khi LINE trả 500 — 424 + câu nhắc 「送信できたかどうかは、画面を再読み込みしてトーク履歴をご確認ください。」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/chat-v3 — POST /basic/send-message-v2, POST /basic/send-media-v2 |
| Task | T13 |
| TC (dòng trong 06) | NEW-102 (L381) · NEW-917 (L382) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Lỗi gửi LINE API → HTTP 200 + success:false (send-media-v2 dùng cùng ChatService, không có bảng lỗi riêng); RULE-13 cũ ghi 502. |
| Nguồn spec | chat-11/web/api-spec.md:263-269 — 'HTTP 200 ｜ success: false ｜ Loi gui LINE API' · framework/checklist-lme.md:86 RULE-13 — '502 ｜ Lỗi từ dịch vụ bên thứ ba: LINE API…' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Request gửi trả HTTP 424 (không 502/500), body success=false có msg; alert lỗi gửi kèm câu 「送信できたかどうかは、画面を再読み込みしてトーク履歴をご確認ください。」 và cảnh báo gửi lại có thể trùng. |
| Khác ở đâu | Mã 424 cho gửi chữ ở chat-v3 đã có ở F62-79. 07 chưa ghi câu nhắc mới (chỉ có ở code AI, ajax-error.js commit 66a826e025) và không nói rõ gửi ảnh (send-media-v2). |
| Ticket | #42241 (NEW-917 thêm REQ-X-42241-01 + #45243 D-1/D-2, commit dca8deaff1, 66a826e025) |
| Kết quả chạy | NEW-102 pass; NEW-917 skip |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC — 502 hoặc 424 đều Đạt (Leader 22/11). Thuộc Q5 — cờ send_uncertain + câu 「送信できたか…」 đã DUYỆT. |
| (A) Giữ spec | Giữ 502 theo RULE-13 (hoặc 200 theo spec) → sửa TC. |
| (B) Đổi spec theo TC | Chấp nhận 424 cho lỗi LINE → cập nhật RULE-13, spec chat-11 EP-08..11 và thêm câu 「送信できたかどうか…」 vào spec (OEM duyệt câu chữ). |
| Mục 07 liên quan | F62-79 |

##### K-095 · Chat 1:1 (chat-v3) — hết 1000 tin gói Free trả HTTP 422

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/chat-v3 — POST /basic/send-message-v2 (EP-08) |
| Task | T13 |
| TC (dòng trong 06) | NEW-1139 (L383) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Hết hạn mức Free → HTTP 200 + success:false + limit_max:true, lỗi 「配信数上限に達しています」. |
| Nguồn spec | chat-11/web/api-spec.md:263-269 — 「｜ 200 ｜ `success: false, limit_max: true` ｜ Vuot qua gioi han gui mien phi (1000 tin/free plan) ｜」 · chat-11/feature-spec.md:469 BR-07 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Request gửi trả HTTP 422 với thông báo hết hạn mức, không 5xx; used không tăng, không gọi LINE. |
| Khác ở đâu | Đổi mã HTTP 200 → 422; phần không tăng used / không gọi LINE khớp spec. Câu báo lỗi TC không ghi nguyên văn — nên chốt theo câu Leader đã duyệt trong memory. F62-79 chỉ nhắc trần 1000 tin trong spec, không ghi 422. |
| Ticket | #42241 + QA bổ sung 11/11/2026 (bug #45790) |
| Kết quả chạy | pass · bug #45790 |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC — Leader 22/11. Thuộc Q5 (422 cho hết 1000 tin Free). |
| (A) Giữ spec | Giữ 200 + success:false (FE đọc body) → sửa expected về 200 + UI báo lỗi. |
| (B) Đổi spec theo TC | Lỗi nội dung / hạn mức trả 422 → OEM duyệt + cập nhật api-spec, kiểm FE / app / caller khác vẫn hiện đúng câu lỗi. |
| Mục 07 liên quan | F62-79 |

##### K-096 · テスト送信 của 一斉配信 / ステップ配信 / シナリオ / リマインド配信 khi LINE lỗi — trả 424

| Mục | Nội dung |
|---|---|
| Màn / endpoint | テスト送信 — 一斉配信, ステップ配信, シナリオ, リマインド配信 |
| Task | T13 |
| TC (dòng trong 06) | NEW-105 (L385) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | RULE-13 (cũ) ghi 502 cho lỗi LINE API; hiện tại trả 502; message-send-all EP-19 không định nghĩa mã lỗi. |
| Nguồn spec | framework/checklist-lme.md:86 RULE-13 (502 cho lỗi LINE API) · 01-bug-task.md:39 (hiện tại trả 502) · spec-features/admin/message-send-all/web/api-spec.md:386-396 (EP-19 không định nghĩa mã lỗi) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mỗi màn: request trả 424 (không 502); alert 「エラーが発生しました。」 (không hiện câu tiếng Anh thô của LINE); không treo loading. |
| Khác ở đâu | TC đòi 424 ở cả 4 màn gửi thử; quy ước cũ và hành vi hiện tại là 502. F62-56 chỉ ghi gửi thử báo 422 khi tin quá dài, không nói LINE lỗi. Phụ: TC gọi màn nhắc lịch là 「イベント」, đúng là リマインド配信. |
| Ticket | #42241 |
| Kết quả chạy | pass · bug #45432 |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC — Leader 22/11. Thuộc Q5 (LINE 5xx = 502/424). |
| (A) Giữ spec | Giữ 502 → sửa TC. |
| (B) Đổi spec theo TC | Chốt 424 cho mọi luồng gửi thử → cập nhật RULE-13 + spec message-send-all/scenario; đổi tên 「イベント」 → 「リマインド配信」. |
| Mục 07 liên quan | F62-56 |

##### K-097 · テンプレート — nút có nhãn mà thiếu action bị chặn ở UI và API (400 + câu mới)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | テンプレート editor / API lưu template (MessageTemplateController) |
| Task | T13 |
| TC (dòng trong 06) | NEW-1021 (L387) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Server không kiểm action của nút; chỉ 「ボタンテキスト」 bắt buộc (max 20 ký tự). |
| Nguồn spec | message-template/web/logic-spec.md:218-235 (bảng 'Validation rules trong code' không có rule action của nút) · feature-spec.md:629 — '「ボタンテキスト」 … Max 20 ký tự, bắt buộc' (action không ghi bắt buộc) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | UI chặn, hiện 「アクションを入力してください。」, không gửi request lưu; API trả HTTP 400 「ボタンのアクションを選択してください。」, không 500, dữ liệu template / nút không đổi. |
| Khác ở đâu | Rule chặn mới: action của nút thành bắt buộc ở cả UI và API (spec: nút không có action vẫn lưu được). |
| Ticket | #45548 |
| Kết quả chạy | skip |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC — Leader 22/11. |
| (A) Giữ spec | Giữ spec: nút không có action vẫn lưu được. |
| (B) Đổi spec theo TC | Action của nút bắt buộc — UI 「アクションを入力してください。」, API 400 「ボタンのアクションを選択してください。」, áp cho cả 5 màn soạn tin + MCP. |
| Mục 07 liên quan | F62-69 |

##### K-098 · テンプレート audio — template.duration lưu theo ms (spec cũ: giây) + lệnh template:recover-audio-duration --apply

| Mục | Nội dung |
|---|---|
| Màn / endpoint | テンプレート save-template, send-test-template-v3 + lệnh template:recover-audio-duration --apply |
| Task | T13 |
| TC (dòng trong 06) | NEW-65 (L400) · NEW-60 (L401) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | getDurationSeconds() lưu template.duration theo giây; cột duration = thời lượng media (giây) cho video/voice. |
| Nguồn spec | message-template/feature-spec.md:457-461 — 「getDurationSeconds() → lưu template.duration … duration = {seconds}」 · db/db-mapping.md:69 — 「Thời lượng media (giây) — cho type=video/voice」 |
| So với spec hiện tại (24/11) | Khớp — message-template/feature-spec.md:457, :461 + db/db-mapping.md:69, :534 — duration = ms (sửa theo Q19) |
| TC / code sprint | Lưu template voice: duration > 0 theo ms (không -1). Lệnh --apply khôi phục T1/T2/T3/T7 về thời lượng thật theo ms trên production; T4 giữ 5000. |
| Khác ở đâu | Đổi đơn vị cột duration từ giây sang ms; mọi luồng đọc template.duration (job broadcast/step, app) có thể lệch đơn vị; lệnh recover ghi DB production hàng loạt. #41192 chỉ yêu cầu hết lỗi 「The request body has 1 error(s)」. Phụ (NEW-60): câu gửi thử 「…が送信されました」 khác EP-70 「テスターに送信しました」. |
| Ticket | #41192 (REQ-X-41192-03, handoff Recover · Sau deploy; ticket không nêu đơn vị) |
| Kết quả chạy | NEW-65 skip; NEW-60 pass |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC (Q19, B) — template.duration = ms (spec cũ ghi giây); chốt TRƯỚC khi chạy template:recover-audio-duration --apply. Leader 22/11. |
| (A) Giữ spec | Giữ giây → lệnh recover phải ghi giây, sửa TC + code trước khi chạy --apply. |
| (B) Đổi spec theo TC | DB lưu ms → sửa spec message-template, giữ TC; chốt trước khi chạy --apply trên prd. |
| Mục 07 liên quan | — |

#### T14

##### K-099 · API thống kê QR v2 (EP-16) — QR bot khác / thiếu id / ngày rác trả 404/4xx thay vì 500

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /ajax/v2/landing/get-init-detail-landing (EP-16) |
| Task | T14 |
| TC (dòng trong 06) | NEW-581 (L134) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Thiếu id / id không tồn tại → HTTP 500; EP-16 không kiểm bot_id của landing (QR bot khác vẫn trả tên QR); ngày rác → 500. |
| Nguồn spec | spec-features/admin/qr-landing/web/api-spec.md:334 — 'id không tồn tại ⇒ … HTTP 500. Không kiểm bot_id của landing' · qr-landing/feature-spec.md:959 (R-02: EP-16 thuộc 17 endpoint không kiểm bot_id) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Ngày rác → 4xx (400/422) có thông báo, không 500. QR bot khác / thiếu id → 404 「Qr not found!」, không lộ dữ liệu QR của bot khác. |
| Khác ở đâu | TC đòi 404/4xx = vá lỗ hổng R-02 của spec. TC chỉ dẫn #41219 (định dạng ngày), không dẫn ticket nào yêu cầu kiểm bot_id cho EP-16. |
| Ticket | #45400 (B2, bug Studio gắn TC); B3/B4 không nêu ticket (có thể thuộc T4 #45159) |
| Kết quả chạy | pass · bug #45400 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Thuộc Q7 — Leader chốt 22/11 (B) Theo TC: id bot khác / không tồn tại → 403/404. Phần ngày rác → 4xx không nằm trong Q7. |
| (A) Giữ spec | Xác nhận kiểm bot_id của EP-16 thuộc T4 #45159 → duyệt spec change, ghi 404 「Qr not found!」 + 4xx ngày sai vào api-spec. |
| (B) Đổi spec theo TC | Không thuộc ticket nào → code AI tự đổi quyền, Dev giải trình trước release. |
| Mục 07 liên quan | F62-22 |

##### K-100 · Admin home アカウント一覧 — mở tab mới ở nút thêm LOA trả phí bỏ qua confirm 未接続枠

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /admin/home — nút 「LINE公式アカウント追加」 → /admin/bot-add |
| Task | T14 |
| TC (dòng trong 06) | NEW-392 (L135) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Nút 「LINE公式アカウント追加」 chuyển tới /admin/bot-add. Base hiện confirm 「利用していない未接続枠があります。アカウントを追加しますか？」 khi còn 未接続枠. |
| Nguồn spec | spec-features/admin/bot-edit/ui/ui-spec.md:163 — 「LINE公式アカウント追加」 → /admin/bot-add (không mô tả confirm) · NEW-394 B1 + note NEW-392: base có confirm 「利用していない未接続枠があります。アカウントを追加しますか？」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mỗi lần mở thẳng tab mới tới màn thêm LOA trả phí (/admin/bot-add); tab /admin/home không đổi, không hiện confirm. |
| Khác ở đâu | Mở tab mới (theo ticket) kéo theo bỏ confirm 未接続枠: khách còn slot chưa kết nối vào thẳng màn mua slot trả phí mà không được nhắc. #37947 chỉ yêu cầu mở tab mới; TC tự ghi 'cần PO xác nhận'. |
| Ticket | #37947 (chỉ căn cứ phần mở tab mới) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ confirm: còn 未接続枠 thì vẫn phải nhắc (chặn mở tab mới hoặc tab mới hiện confirm) → sửa code + TC. |
| (B) Đổi spec theo TC | Chấp nhận bỏ confirm khi mở tab mới → OEM/PO duyệt (liên quan mua slot trả phí), ghi spec. |
| Mục 07 liên quan | — |

##### K-101 · Đăng ký tài khoản — path_intro đổi sang sp.html khi có cookie is_mobile=1

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /register_user → /redirect-regist/{token} → POST /register_v2 (EP-08) |
| Task | T14 |
| TC (dòng trong 06) | NEW-645 (L136) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | UI v3 không đọc cookie is_mobile, luôn gửi chuỗi rỗng → users.is_mobile NULL, path_intro giữ URL LP gốc. |
| Nguồn spec | register-account/ui/ui-spec.md:125 — 「`is_mobile` luôn gửi chuỗi rỗng `''` (không còn đọc cookie `is_mobile` như bản cũ)」 · feature-spec.md:194 BR-11 · :162 users.is_mobile 「UI v3 luôn NULL」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Có cookie is_mobile=1 thì users.path_intro = https://lme.jp/sp.html/qa45229-x37956-lp/. |
| Khác ở đâu | Spec: path_intro giữ https://lme.jp/qa45229-x37956-lp/, is_mobile NULL; TC chờ đổi sang sp.html. Phần lấy URL LP từ lần gửi mail khi mở ở trình duyệt khác thì khớp (BR-22). |
| Ticket | #37956 (ticket không yêu cầu sp.html) |
| Kết quả chạy | pass · bug #46374 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt. Thuộc Q20 — mục cookie is_mobile / path_intro chưa chốt. |
| (A) Giữ spec | Giữ spec — B3 = https://lme.jp/qa45229-x37956-lp/, is_mobile NULL. |
| (B) Đổi spec theo TC | Đổi spec: FE đọc lại cookie is_mobile và áp quy tắc sp.html. |
| Mục 07 liên quan | — |

##### K-102 · Màn gửi mail đặt lại mật khẩu — TC mở /reset_password nhưng chờ nhãn nút của /reset-password

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /reset_password (SCR-LGN-04 legacy) vs /reset-password (SCR-LGN-09) |
| Task | T14 |
| TC (dòng trong 06) | NEW-484 (L154) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | /reset_password: ô email, nút 「送信する」 (disabled khi trống). /reset-password step 1: ô 「登録メールアドレス」, nút 「送信」. |
| Nguồn spec | login-account/ui/ui-spec.md:152 SCR-LGN-04 — 「Ô email (placeholder `example@mail.com`), nút「送信する」(disabled khi trống)」 · :219 SCR-LGN-09 — ô「登録メールアドレス」, nút「送信」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mở /reset_password, dán email thì nút 「送信」 bật ngay, không lỗi định dạng. |
| Khác ở đâu | Hành vi 'dán → nút bật' khớp cả 2 màn; chỉ lệch URL / tên nút (TC lấy nhãn màn V3 cho URL legacy). |
| Ticket | #36612 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec — sửa URL TC thành /reset-password. |
| (B) Đổi spec theo TC | Giữ /reset_password, đổi nhãn thành 「送信する」. |
| Mục 07 liên quan | F62-04 · F62-77 |

##### K-103 · Admin home アカウント一覧 — nút thêm LOA (trả phí / 「フリープランでLINE公式アカウント追加」) thành link mở được tab mới

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /admin/home — nút thêm LOA → /admin/bot-add, /admin/bot-add-v2 |
| Task | T14 |
| TC (dòng trong 06) | NEW-393 (L337) · NEW-395 (L338) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Chỉ có 1 nút 「LINE公式アカウント追加」 dạng button, click chuyển /admin/bot-add trong cùng tab; không có biến thể 「フリープランでLINE公式アカウント追加」 → /admin/bot-add-v2. |
| Nguồn spec | spec-features/admin/bot-edit/ui/ui-spec.md:163 — nút là button → navigate /admin/bot-add (chỉ có 1 nút 「LINE公式アカウント追加」) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Nút là link: menu chuột phải có mở tab mới / sao chép địa chỉ liên kết; tab mới mở /admin/bot-add (NEW-393) hoặc /admin/bot-add-v2 (NEW-395), tab hiện tại không đổi. |
| Khác ở đâu | Mở tab mới là hành vi mới theo #37947, spec chưa ghi; spec cũng thiếu biến thể nút gói free. NEW-393 kéo theo bỏ confirm 未接続枠 như NEW-392 (tiền đề không nói có / không 未接続枠). |
| Ticket | #37947 (T14) |
| Kết quả chạy | pass (cả 2 TC) |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ như base (click chuyển trang trong cùng tab). |
| (B) Đổi spec theo TC | Duyệt spec change theo #37947: nút điều hướng là thẻ link, mở được tab mới bằng Ctrl/Cmd/Shift/chuột giữa/menu chuột phải — ghi spec header + admin home; chốt chung với NEW-392 về confirm 未接続枠; Dev bổ sung spec 2 biến thể nút theo trạng thái đã dùng gói free. |
| Mục 07 liên quan | — |

##### K-104 · Header dropdown 操作アカウント切り替え — 「アカウント一覧」 thành link mở được tab / cửa sổ mới

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Header — dropdown 操作アカウント切り替え → /admin/home |
| Task | T14 |
| TC (dòng trong 06) | NEW-388 (L339) · NEW-389 (L340) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Spec không mô tả mục 「アカウント一覧」 của header; base là div onclick, không mở được tab mới. |
| Nguồn spec | grep 「操作アカウント切り替え」 toàn spec-features: 0 kết quả · bot-edit/ui/ui-spec.md:163 chỉ ghi 「LINE公式アカウント追加」 → navigate /admin/bot-add |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Ctrl/Cmd/Shift+click, chuột giữa, menu chuột phải (「新しいタブでリンクを開く」, 「リンクのアドレスをコピー」) mở /admin/home ở tab / cửa sổ mới; tab ban đầu giữ nguyên. |
| Khác ở đâu | Đổi từ div onclick sang thẻ link theo ticket; spec chưa ghi. |
| Ticket | #37947 (T14) |
| Kết quả chạy | pass (cả 2 TC) |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ như base (click chuyển trang trong cùng tab). |
| (B) Đổi spec theo TC | Duyệt spec change theo #37947: nút điều hướng là thẻ link, mở được tab mới bằng Ctrl/Cmd/Shift/chuột giữa/menu chuột phải — ghi vào spec header + admin home. |
| Mục 07 liên quan | — |

##### K-105 · Thêm / đổi LOA — bot tạm bị xoá khi chờ quét QR: step2-check-friend trả 404 bot_not_found, màn thất bại hiện ngay, dừng poll

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /admin/bot-add-v2, /admin/change-bot-sub/{id} — POST /admin/step2-check-friend (EP-05) |
| Task | T14 |
| TC (dòng trong 06) | NEW-306 (L341) · NEW-304 (L342) · NEW-307 (L343) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-05 chỉ có response 「chưa scan」 {success:false} và 「lỗi」 {success:false, msg}; màn thất bại SCR-BAV-09 chỉ bật khi hết 180 giây / fail_provider / deleteBot. Base: bot tạm mất → 500, FE poll tới hết giờ. |
| Nguồn spec | bot-add-v2/web/api-spec.md:247-258 — EP-05 chỉ có 「Response chưa scan」 {success:false} và 「Response lỗi」 {success:false, msg} · bot-add-v2/ui/ui-spec.md:466-478 — SCR-BAV-09 kích hoạt khi (1) hết 180s (2) fail_provider (3) deleteBot · feature-spec.md:460 BR-007 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Lần kiểm tra kế tiếp trả HTTP 404 {"success":false,"msg":"","code":"bot_not_found"} (không 500), chuyển màn 「接続テストがうまくいかなかった場合」, đồng hồ dừng, không poll nữa. |
| Khác ở đâu | Spec không có 404 / bot_not_found và không có trigger 'bot tạm không còn'. NEW-306 thêm: note TC chờ 100 phút để tab hết giờ, spec BR-007 đếm ngược 180 giây. NEW-307: tiền đề mở change-bot-sub từ nút đổi tài khoản trái spec (route legacy, chỉ vào bằng URL trực tiếp). |
| Ticket | #43554 (T14) · bug Studio #46236 gắn NEW-304 |
| Kết quả chạy | pass (cả 3 TC); NEW-304 bug #46236 |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec EP-05, chỉ ghi nhận hết 500 — vẫn phải chốt response mới. (NEW-307: sửa tiền đề mở bằng URL trực tiếp, ghi rõ route legacy, hoặc bỏ case.) |
| (B) Đổi spec theo TC | Thêm response 404 {code:"bot_not_found"} vào EP-05 + trigger thứ 4 của SCR-BAV-09 (bot tạm không còn ⇒ dừng poll ngay); chốt thời hạn đếm ngược 180 giây (spec) hay 100 phút (note TC). |
| Mục 07 liên quan | F62-59 |

##### K-106 · API step2-check-friend — bot_id rỗng / sai kiểu / không tồn tại đều trả 404 bot_not_found

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /admin/step2-check-friend (EP-05) |
| Task | T14 |
| TC (dòng trong 06) | NEW-308 (L377) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | bot_id kiểu integer, bắt buộc; EP-05 chỉ có 2 dạng response, không định nghĩa response khi bot_id sai. |
| Nguồn spec | spec-features/admin/bot-add-v2/web/api-spec.md:205-212 (bot_id integer, bắt buộc) + :247-258 (chỉ 2 dạng response) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | bot_id không tồn tại / rỗng / 'abc' → HTTP 404 JSON {"success":false,"msg":"","code":"bot_not_found"}; không trang HTML lỗi, không stack trace. |
| Khác ở đâu | TC chốt 404 bot_not_found cho cả bot_id rỗng / sai kiểu, thay vì 422 validate; spec chưa có response này. |
| Ticket | #43554 (T14) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Mục OK-B (Leader đã duyệt đổi spec theo TC), cột Quyết định trống. Không thuộc Q nào. |
| (A) Giữ spec | bot_id rỗng / sai kiểu trả 422 validate, chỉ bot không tồn tại mới 404. |
| (B) Đổi spec theo TC | Chấp nhận 404 bot_not_found cho mọi trường hợp như TC → ghi vào spec EP-05. |
| Mục 07 liên quan | F62-59 |

#### T15

##### K-107 · MCP OAuth — gửi lại code đã dùng ở client C2, TC vẫn chấp nhận refresh của client C1 bị 400

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /api/mcp/oauth/token, /api/mcp/oauth/refresh |
| Task | T15 |
| TC (dòng trong 06) | NEW-684 (L190) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Gửi lại authorization code đã dùng chỉ thu hồi token của đúng user + client đó; luồng refresh trên client khác không bị ảnh hưởng. |
| Nguồn spec | memory mcp-refresh-token-revoke-rule.md — 'Gửi lại authorization code đã dùng … thu hồi token của đúng user + client đó' · note TC: 'luồng (a) trên C1 không bị ảnh hưởng — nếu thấy token C1 bị thu hồi là sai phạm vi' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | B2: request refresh của luồng (a) trên C1 trả 200 hoặc 400 invalid_grant 'khi token đã bị thu hồi bởi luồng b'. |
| Khác ở đâu | Luồng (b) gửi lại code U trên C2 chỉ được thu hồi token U/C2. TC chấp nhận 400 ở luồng (a) ⇒ bug thu hồi tràn sang C1 vẫn Pass. |
| Ticket | #42266 (T15) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Dòng mục 1.2 — trái quyết định Leader (phạm vi thu hồi = user + client). |
| (A) Giữ spec | Theo quyết định Leader: sửa B2 — mọi request luồng (a) phải 200, có 400 ở luồng (a) là Fail. |
| (B) Đổi spec theo TC | Nếu chấp nhận 400 ở luồng (a) thì phải đổi quyết định phạm vi thu hồi (user + client). |
| Mục 07 liên quan | F62-12 |

##### K-108 · Xoá bạn bè đã chặn — tiền đề tìm friend tự chặn ở 「ブロックした友だち」 (/basic/friendlist/block)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/friendlist/block (SCR-FRL-06) vs /basic/friendlist/user-block (SCR-FRL-05) |
| Task | T15 |
| TC (dòng trong 06) | NEW-698 (L155) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Friend tự chặn bot (blocked_by = 0) chỉ hiện ở /user-block 「ブロックされた友だち」; /block 「ブロックした友だち」 chỉ có friend do admin chặn (blocked_by = 1). |
| Nguồn spec | friend-list/feature-spec.md:325-339 — SCR-FRL-05 「ブロックされた友だち」 /basic/friendlist/user-block: blocked_by = 0 · :374 — SCR-FRL-06 「ブロックした友だち」 /basic/friendlist/block: blocked_by = 1 |
| So với spec hiện tại (24/11) | Khớp — TC NEW-698 đã sửa trên Studio 24/11 (v2) theo spec SCR-FRL-05: bạn bè tự chặn bot hiện ở 「ブロックされた友だち」 /basic/friendlist/user-block |
| TC / code sprint | User test chặn bot bằng app LINE rồi được tìm và xoá ở /basic/friendlist/block; đơn salon của user không còn trong 予約管理. |
| Khác ở đâu | Theo spec friend tự chặn không hiện ở /block ⇒ B1–B3 không chạy được trên màn đã ghi. Chỉ là đổi hành vi nếu nhánh AI đã gộp 2 danh sách chặn. |
| Ticket | #41718 (T15) |
| Kết quả chạy | skip |
| Mức | [MINOR] |
| Quyết định Leader | Leader chốt 24/11: (A) giữ spec — TC đặt sai màn. Đã sửa NEW-698 trên Studio (v2): tiền đề bạn bè tự chặn bot từ app LINE → kiểm hiện ở 「ブロックされた友だち」 /basic/friendlist/user-block, không có ở 「ブロックした友だち」, rồi xoá ở /user-block. |
| (A) Giữ spec | Giữ spec: sửa TC — xoá ở /basic/friendlist/user-block, hoặc admin chặn friend trên LME rồi xoá ở /block. |
| (B) Đổi spec theo TC | Nếu nhánh AI đã gộp 2 danh sách chặn → spec change cần duyệt. |
| Mục 07 liên quan | — |

##### K-109 · Đặt lại mật khẩu (confirm_password) thu hồi refresh token MCP — tên action log + chia lô 500

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /reset_password → link mail → POST /confirm_password |
| Task | T15 |
| TC (dòng trong 06) | NEW-686 (L156) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Thu hồi bằng 1 câu UPDATE oauth_refresh_tokens; log ghi [action=confirm_password]. |
| Nguồn spec | login-account/web/api-spec.md:252 — 「UPDATE `oauth_refresh_tokens SET is_revoked=1 WHERE user_id=? AND is_revoked=0` (dòng 583-585); log `logInfo('[action=confirm_password][entity=User][id=…]')`」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Log có dòng [action=reset_password][entity=User][id=<U>]; 1.201 token bị thu hồi qua 3 lô 500/500/201. |
| Khác ở đâu | Nghiệp vụ thu hồi khớp quyết định Leader. Lệch: tên action trong log (reset_password vs confirm_password) và chia lô 500 (spec 1 câu UPDATE) — chỉ có từ code AI. |
| Ticket | #42266 |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ log confirm_password → sửa dòng Log, bỏ chi tiết 3 lô khỏi B3. |
| (B) Đổi spec theo TC | Chấp nhận đổi tên action log → cập nhật api-spec EP-12. |
| Mục 07 liên quan | F62-09 |

##### K-110 · API danh sách bạn bè chat — thiếu filterTypeFriend / filterFriendOrAnd vẫn 200, mặc định 'all' / 'or'

| Mục | Nội dung |
|---|---|
| Màn / endpoint | GET /basic/chat/get-friends (EP-03) |
| Task | T15 |
| TC (dòng trong 06) | NEW-766 (L344) · NEW-765 (L345) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | filterTypeFriend bắt buộc; filterFriendOrAnd tuỳ chọn (or/and), không ghi mặc định. Base: thiếu khoá → 500 'Undefined array key'. |
| Nguồn spec | chat-11/web/api-spec.md:85-86 — `filterTypeFriend` — Bắt buộc: Có; `filterFriendOrAnd` — Không, giá trị `or`/`and` |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Thiếu filterTypeFriend và các khoá lọc vẫn 200 success true, kết quả như màn chat (mặc định 'all' + 'or'); lọc tag khi thiếu filterFriendOrAnd dùng 'or'. |
| Khác ở đâu | Tham số bắt buộc thành tuỳ chọn có mặc định (#45186). Mặc định 'or' spec không ghi; logic and/or khi có giá trị thì khớp spec. |
| Ticket | #45186 (T15) |
| Kết quả chạy | pass (cả 2 TC) |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ bắt buộc: thiếu filterTypeFriend → 422 có thông báo (sửa code/TC). |
| (B) Đổi spec theo TC | Chấp nhận mặc định 'all' / 'or' như TC → cập nhật api-spec EP-03. |
| Mục 07 liên quan | — |

#### T16

##### K-111 · Salon コース作成・編集 — booking 予約確定 đã qua (kể cả qua đêm) không còn chặn xoá course

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Salon admin コース・スタッフ → コース作成・編集 — POST /basic/calendar-salon/api/course/{id}/check-booking-cancel → /delete |
| Task | T16 |
| TC (dòng trong 06) | NEW-636 (L137) · NEW-634 (L138) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Course còn booking status 0/1/2/5, kể cả booking đã qua giờ, thì không xoá được; spec: còn booking active → từ chối xoá. |
| Nguồn spec | kho-tcs/fa020-datlichsalon-サロン・面談予約.md:405 — TC-SLN-248 「Course KHÔNG bị xóa (kể cả booking đã qua thời gian)」 · salon-booking/feature-spec.md:372 — 「còn booking active → từ chối xóa」 |
| So với spec hiện tại (24/11) | Khớp một phần — salon-booking/feature-spec.md:896 — cho xoá course khi chỉ còn booking quá khứ (Q18); ca qua đêm chưa nói |
| TC / code sprint | Booking 予約確定 hôm qua / hôm nay đã kết thúc không chặn, hiện hộp xác nhận và xoá được (luật bookingFromNowOn). Booking qua đêm (hôm qua 23:00 → 00:30 hôm nay) tính theo date_booking nên không chặn. |
| Khác ở đâu | Kho: 予約確定 đã qua vẫn chặn xoá. TC: chỉ booking từ hiện tại trở đi mới chặn — giống lesson BR-30 (Support #27091) nhưng salon không có căn cứ. Xoá course kéo booking vào 削除済み予約. NEW-636 tự ghi ca qua đêm 'cần chốt spec'. |
| Ticket | #41491 (chỉ tối ưu query, không nêu đổi luật chặn) |
| Kết quả chạy | pass (cả 2 TC) |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống. Thuộc Q18 — Leader chốt 22/11 (B) Theo TC: cho xoá khi chỉ còn booking quá khứ. Ca qua đêm tính theo date_booking hay giờ kết thúc (NEW-636 C3) chưa thấy chốt riêng. |
| (A) Giữ spec | Giữ kho TC-SLN-248: booking 予約確定/リクエスト đã qua vẫn chặn xoá → TC sai, kiểm code có đổi luật không. (Cột A của NEW-636: booking qua đêm tính theo date_booking như TC.) |
| (B) Đổi spec theo TC | Salon dùng luật 'từ thời điểm hiện tại' như lesson BR-30 → sửa kho TC-SLN-248 + ghi rõ spec EP-29. (Cột B của NEW-636: tính theo giờ kết thúc, C3 bị chặn.) |
| Mục 07 liên quan | — |

##### K-112 · レッスン予約 — API xoá course lesson chặn ở server (422) khi còn booking tương lai

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /basic/calendar-management/api/course/{id}/delete (EP-15, gọi thẳng) |
| Task | T16 |
| TC (dòng trong 06) | NEW-904 (L389) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | BR-30 chỉ kiểm ở front-end, server không kiểm lại (gọi thẳng là xoá được); lỗi EP-15 trả HTTP 500. |
| Nguồn spec | lesson-booking/feature-spec.md:1196 BR-30 — 「⚠ chỉ kiểm ở FRONT-END, server không kiểm lại」 · web/logic-spec.md:793 + :1119 · web/api-spec.md:304 (EP-15 lỗi trả HTTP 500) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Gọi thẳng API delete khi khoá còn booking tương lai → HTTP 422 「「ステータス：予約確定、リクエスト」の予約が残っています。…」; khoá, 受付枠, booking không đổi. |
| Khác ở đâu | Spec: server không chặn (lỗ hổng spec tự ghi ⚠). TC: server chặn 422. Luồng UI không đổi. |
| Ticket | #41359 (TC ghi 'chặn ở server từ #41359'; không thuộc danh sách T16) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | ✅ Theo TC — Leader 22/11. Thuộc Q18 (chốt B). |
| (A) Giữ spec | Giữ spec (server không chặn) → TC sai. |
| (B) Đổi spec theo TC | Duyệt chặn ở server 422 theo #41359 → cập nhật BR-30 + EP-15; xác nhận #41359 đã release hay thuộc sprint này. |
| Mục 07 liên quan | — |

#### T17

##### K-113 · Template V2 パネル・ボタン — lưu được 2+ panel × 4 nút và cập nhật panel/nút tại chỗ

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Template V2 soạn tin パネル・ボタン — POST /ajax/template-v2/save-template |
| Task | T17 |
| TC (dòng trong 06) | NEW-223 (L139) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Từ 2 panel trở lên chỉ tối đa 3 nút/panel (UI chặn nút thứ 4). Lưu = xoá hết tmp_button/buttons cũ rồi insert lại (id mới). |
| Nguồn spec | message-template/ui/ui-spec.md:287 — 「※選択肢はパネル1枚の場合は4つ、パネル2枚以上の場合は3つまで登録できます。」 · feature-spec.md:375 'Max 10 panels, max 4 buttons (1 panel) hoặc 3 buttons (2+ panels)' · feature-spec.md:388-402 resetRelationShipTemplate() · kho fa010 TC-TMT-209 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Template 10 panel × 4 nút lưu thành công; panel/nút giữ nguyên id, cập nhật tại chỗ, không tạo bản sao. |
| Khác ở đâu | (1) Spec + kho chặn nút thứ 4 khi có 2+ panel; TC lưu được 10×4 = nới giới hạn (LINE carousel chỉ nhận 3 action/cột ⇒ có thể gửi tin lỗi). (2) Spec lưu kiểu xoá rồi insert (id mới); TC đòi giữ id. |
| Ticket | #42269 (hiệu năng lưu template) — không ticket nào yêu cầu đổi giới hạn nút / cách lưu |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec: sửa TC về 10 panel × 3 nút, kiểm UI vẫn chặn nút thứ 4; DB chỉ kiểm 'không mồ côi', không ép giữ id. |
| (B) Đổi spec theo TC | Chấp nhận nới giới hạn nút + update tại chỗ → cập nhật spec SCR-TMT-06, xác nhận LINE gửi được carousel 4 nút. |
| Mục 07 liên quan | F62-69 |

##### K-114 · 自動応答 — rule mới 'đứng cuối thư mục' (web + API app save-autoreply)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | 自動応答 作成・編集 (/basic/reply, POST /ajax/save-data-detail-auto-reply) + API app POST /api/mobile/save-autoreply |
| Task | T17 |
| TC (dòng trong 06) | NEW-881 (L157) · NEW-252 (L159) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Rule mới position = max + 1, danh sách sort position DESC ⇒ rule mới hiện ở ĐẦU thư mục. |
| Nguồn spec | auto-reply/feature-spec.md:111 — 「Sort theo position DESC」 · :637 BR-05 — 「Tạo mới → position = max + 1」 · web/logic-spec.md:218 · kho fa003 TC-RPL-285 |
| So với spec hiện tại (24/11) | Khớp — NEW-252 (v2) và NEW-881 (v2) đã sửa trên Studio 24/11: rule mới đứng đầu thư mục |
| TC / code sprint | Rule mới có position lớn nhất và 'đứng cuối thư mục' (NEW-881 tạo qua API app rồi xem trên web). |
| Khác ở đâu | Chỉ phần 'position lớn nhất' khớp; 'đứng cuối' trái thứ tự hiển thị DESC (rule mới phải ở đầu). Có thể chỉ sai câu chữ TC, trừ khi UI mới thật sự đưa rule mới xuống cuối. |
| Ticket | #42863 (hiệu năng lưu auto reply) — không yêu cầu đổi thứ tự |
| Kết quả chạy | NEW-881 skip; NEW-252 pass |
| Mức | [MINOR] |
| Quyết định Leader | Leader chốt 24/11: (A) giữ spec — tạo auto reply mới thì đứng đầu thư mục. Đã sửa NEW-252 (v2) và NEW-881 (v2) trên Studio. |
| (A) Giữ spec | Giữ spec: rule mới đứng đầu thư mục → sửa câu chữ TC (B2 NEW-881, B4 NEW-252). |
| (B) Đổi spec theo TC | Leader xác nhận rule mới phải ở cuối → sửa spec auto-reply (đổi thứ tự hiển thị so với base). |
| Mục 07 liên quan | F62-24 |

##### K-115 · チャット管理 — tab mặc định khi mở màn: 「未確認のみ」 vs 「一覧」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | チャット管理 /basic/talk-list (POST /ajax/get-talk-list-v2) |
| Task | T17 |
| TC (dòng trong 06) | NEW-172 (L158) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Mở trang thì tab 「一覧」 được chọn mặc định (hiện cả tin đã xác nhận). |
| Nguồn spec | chat-management/ui/ui-spec.md:47 — 「Tab 1 ｜ 「一覧」 ｜ … ｜ Tab mac dinh khi mo trang」 · ui-spec.md:220 「hien thi SCR-TLK-01 voi tab「一覧」duoc chon mac dinh」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mở チャット管理 mặc định 「未確認のみ」; tìm từ khoá chỉ hiện tin chưa xác nhận, preview 「メッセージにqa45229-41236を含む」. |
| Khác ở đâu | TC coi tab mặc định là 「未確認のみ」 nên B2 chỉ kỳ vọng tin chưa xác nhận; spec mặc định 「一覧」. Câu preview 「…を含む」 spec không mô tả. |
| Ticket | Không có ticket (#41236 là tối ưu truy vấn) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec: mặc định 「一覧」 → sửa bước 1/B2 của TC. |
| (B) Đổi spec theo TC | UI thật mặc định 「未確認のみ」 (hoặc nhớ tab lần trước) → sửa ui-spec. |
| Mục 07 liên quan | — |

##### K-116 · download-file-chat11 — Chat 1:1 nhận luồng file (stream, header X-File-Name) thay JSON base64

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/chat-v3 — POST /ajax/download-file-chat11 (EP-39) |
| Task | T17 |
| TC (dòng trong 06) | NEW-871 (L347) · NEW-187 (L348) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | EP-39 tải file chat (image/audio/pdf) trả base64, tên file trong JSON. |
| Nguồn spec | chat-11/web/logic-spec.md:69 — 「ajaxDownloadFileChat11() … Download file chat (image/audio/pdf). Tra ve base64 encoded data」 · chat-11/feature-spec.md:510 — 「Download file (image/audio/pdf) dang base64」 · web/api-spec.md:53 EP-39 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Endpoint trả luồng file nhị phân (Content-Disposition attachment), tên file ở header X-File-Name (mã hoá URL); file tải về đủ dung lượng, SHA-256 trùng, không cần nhận JSON base64. |
| Khác ở đâu | Kết quả người dùng giống cũ, nhưng đổi hợp đồng của endpoint dùng chung (QR landing gọi cùng endpoint). F62-70 có nhắc 'chat 1:1 stream, QR base64' nhưng chỉ mô tả kiểm path / hạn 120 giây / trần 200MB, không ghi stream vs base64 là điểm khác spec. |
| Ticket | #41656 (T17) |
| Kết quả chạy | NEW-871 pass · bug #45530; NEW-187 pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt. Thuộc Q20 (stream + 「ダウンロードに失敗しました。」 chưa chốt). |
| (A) Giữ spec | Giữ JSON base64 → TC sai (cột A của NEW-187; NEW-871 ghi lựa chọn này ở cột B). |
| (B) Đổi spec theo TC | Duyệt đổi sang stream + X-File-Name theo #41656 → cập nhật EP-39, xác nhận mọi nơi gọi (Chat 1:1, QR) đã đổi FE cùng lúc (cột B của NEW-187; NEW-871 ghi ở cột A). |
| Mục 07 liên quan | F62-70 |

##### K-117 · download-file-chat11 — server media lỗi / treo trả 502 + 「ダウンロードに失敗しました。」 (thêm param stream=1)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | API tải file chat — POST /ajax/download-file-chat11 (EP-39) |
| Task | T17 |
| TC (dòng trong 06) | NEW-870 (L349) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Endpoint chỉ trả base64 (JSON); không có param stream, không có mã / câu lỗi khi server media lỗi. |
| Nguồn spec | chat-11/feature-spec.md:510 — 'EP-39 … Download file (image/audio/pdf) dang base64' · web/logic-spec.md:69 — 'Tra ve base64 encoded data' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Server media lỗi / treo → HTTP 502 JSON {success:false, msg:「ダウンロードに失敗しました。」}. stream=1 trả file nhị phân (Content-Disposition attachment); không stream trả JSON success=true, data base64. |
| Khác ở đâu | Spec không có param stream, mã 502 hay câu lỗi. F62-70 chỉ ghi 'cắt khi server đứng (5s/15s/20s)', không nói mã / câu trả về khi server media lỗi. |
| Ticket | #41656 (tải file chat chậm) — đổi sang stream là cách fix của ticket |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt. Thuộc Q20. |
| (A) Giữ spec | Chấp nhận hợp đồng mới ⇒ cập nhật spec EP-39 (param stream, 502 + 「ダウンロードに失敗しました。」, timeout). |
| (B) Đổi spec theo TC | Giữ base64 cho mọi caller ⇒ TC / code phải quay lại. |
| Mục 07 liên quan | F62-70 |

#### T19

##### K-118 · クロス分析 — 「分析対象人数」 bị đòi bằng số của 友だちリスト (bỏ qua friend chặn / bị chặn)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | クロス分析 — 「クロス分析（編集）」 /basic/cross-analysis/edit/{id} + 「分析リスト」 /basic/cross-analysis/result-cross/{id} |
| Task | T19 |
| TC (dòng trong 06) | NEW-344 (L191) · NEW-278 (L192) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | クロス分析 đếm cả bạn đã chặn / bị chặn (Leader chốt); 友だちリスト chỉ lấy is_blocked=0. |
| Nguồn spec | memory cross-analysis-counts-blocked.md — 'Bộ lọc bạn bè ở クロス分析 tính cả bạn đã chặn, khác 友だちリスト / 一斉配信 / トークリスト' · friend-list/feature-spec.md:142 — 'Base: BotLineUser WHERE bot_id=? AND is_blocked=0' |
| So với spec hiện tại (24/11) | Khớp — NEW-344 (v6) và NEW-278 (v4) đã sửa trên Studio 24/11: 分析対象人数 = số ở 友だちリスト + số friend đã chặn / bị chặn khớp điều kiện |
| TC / code sprint | 「分析対象人数」 = N, N lấy ở 「友だちリスト」 lọc cùng điều kiện. |
| Khác ở đâu | Bot có friend chặn thì 分析対象人数 phải lớn hơn N đúng bằng số friend chặn / bị chặn; TC đòi bằng N ⇒ sai oracle, và nếu code bị sửa thành loại bạn chặn thì TC lại Pass (che spec change). |
| Ticket | NEW-344: #41515 · NEW-278: #41502 (hiệu năng, không ticket nào đổi quy tắc đếm) |
| Kết quả chạy | pass (cả 2 TC) |
| Mức | [MAJOR] |
| Quyết định Leader | Leader chốt 24/11: sửa theo đề xuất (A) — giữ quyết định クロス分析 đếm cả bạn chặn; đã sửa expected NEW-344 (v6), NEW-278 (v4). |
| (A) Giữ spec | Giữ quyết định Leader: sửa oracle = N (友だちリスト) + số friend thoả điều kiện đã chặn / bị chặn (hoặc dựng bot không có friend chặn và ghi rõ). |
| (B) Đổi spec theo TC | Đổi quy tắc クロス分析 loại bạn chặn → cập nhật memory/spec. |
| Mục 07 liên quan | — |

#### T20

##### K-119 · 操作権限設定 — staff có quyền 操作権限設定 mở được màn phân quyền

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /admin/setting-role-access — 「操作権限を変更する」 |
| Task | T20 |
| TC (dòng trong 06) | NEW-679 (L140) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Staff (副管理者 / 運用者 / サポート) không truy cập được tính năng スタッフ管理 (BR-004). EP-03 kiểm checkBotHasPermission('settingRoleAccess'), không quyền → redirect adminIndex. |
| Nguồn spec | staff-management/feature-spec.md:45 Actors — 「Không truy cập được tính năng này」 · :780-788 BR-004 「Staff (role > 0) không có quyền truy cập các trang quản lý staff」 · web/api-spec.md:100 EP-03 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Staff vai trò 運用者 được cấp thêm quyền 操作権限設定 mở được màn, thấy bot A trong 「対象のアカウント」, không 500. |
| Khác ở đâu | Actors/BR-004: staff không vào được; TC: staff có quyền route thì vào được. Spec tự lệch nhẹ vì EP-03 kiểm theo quyền route. |
| Ticket | #43194 (hiệu năng, không yêu cầu đổi quyền) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ BR-004: staff bị redirect adminIndex → sửa B2. |
| (B) Đổi spec theo TC | Staff có quyền settingRoleAccess được mở (đúng checkBotHasPermission) → sửa Actors/BR-004 ghi rõ ngoại lệ. |
| Mục 07 liên quan | — |

##### K-120 · Đăng ký POST /register_v2 — mail đăng ký gửi sau khi trả response

| Mục | Nội dung |
|---|---|
| Màn / endpoint | POST /register_v2 (EP-08) → /register/success |
| Task | T20 |
| TC (dòng trong 06) | NEW-641 (L282) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Mọi mail gửi đồng bộ trong request (1 user + 3 nội bộ 「自動登録」 + N affiliate); không có background job. |
| Nguồn spec | register-account/feature-spec.md:243 — 「Mail gửi **đồng bộ** trong request: … EP-08 tối đa 1 (user) + 3 (nội bộ 「自動登録」) + N (affiliate)」 · :28 「Background job: Không có — mail gửi đồng bộ trong request」 · web/logic-spec.md:176 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Màn hoàn tất hiện trước, không chờ chuỗi gửi mail (app()->terminating của #41625). |
| Khác ở đâu | Spec: màn hoàn tất chỉ hiện sau khi gửi mail xong; TC: response trả trước rồi mới gửi. Thứ tự 6 mail khớp spec; tên màn 「新規登録３＞登録完了」 cũng lệch. |
| Ticket | #41625 |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt. Thuộc Q20 (mail gửi sau response chưa chốt). |
| (A) Giữ spec | Giữ spec — mail đồng bộ, bỏ B2. |
| (B) Đổi spec theo TC | Đổi spec theo #41625: gửi mail sau response. |
| Mục 07 liên quan | — |

##### K-121 · Màn hoàn tất đăng ký /register/success — tên 「新規登録３＞登録完了」 thay vì 「アカウント登録完了」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /register_user/{hashUserId} (EP-02), POST /register_v2 (EP-08) → /register/success (SCR-REG-06) |
| Task | T20 |
| TC (dòng trong 06) | NEW-639 (L160) · NEW-640 (L161) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Màn hoàn tất SCR-REG-06 có tiêu đề 「アカウント登録完了」. |
| Nguồn spec | register-account/ui/ui-spec.md:180 — SCR-REG-06 tiêu đề 「アカウント登録完了」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Màn hoàn tất hiện 「新規登録３＞登録完了」 (đăng ký qua link giới thiệu; cả khi máy chủ mail lỗi vẫn HTTP 200). |
| Khác ở đâu | Nhãn lấy từ spec cũ register-user (đã xoá), không có ticket đổi tên. Phần mail khớp BR-12/BR-20; NEW-640 còn dựa log 'sendRegisterV2MailsAfterResponse…' của code gửi mail sau response (#41625) — xem điểm mail sau response. |
| Ticket | NEW-639: không có ticket · NEW-640: #41625 (liên quan) |
| Kết quả chạy | pass (cả 2 TC) |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt. Thuộc Q20 (tên màn hoàn tất chưa chốt). |
| (A) Giữ spec | Giữ spec — sửa nhãn TC thành 「アカウント登録完了」. |
| (B) Đổi spec theo TC | Đổi spec nếu prd thực sự hiện 「新規登録３＞登録完了」. |
| Mục 07 liên quan | — |

#### T21

##### K-122 · Template V2 save-template — lưu bị từ chối trả HTTP 400 + 「保存できませんでした。」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Template V2 — POST /ajax/template-v2/save-template (image map, パネル・ボタン) |
| Task | T21 |
| TC (dòng trong 06) | NEW-795 (L141) · NEW-1038 (L142) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Mọi lỗi lưu template V2 trả HTTP 200 + success:false, error 'Save template error'. |
| Nguồn spec | message-template/web/api-spec.md:271-277 (EP-30) — lỗi lưu 「｜ 200 ｜ `success: false` ｜」, 'Save template error' · grep 「保存できませんでした」 toàn spec-features + kho = 0 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | img_path ngoài media (NEW-795) hoặc id panel/nút của bot khác (NEW-1038) → HTTP 400, success=false, 「保存できませんでした。」, không 500, không báo lưu thành công. |
| Khác ở đâu | Việc chặn img_path / id bot khác đúng ticket; phần lệch là mã HTTP (400 vs 200) + câu lỗi. Nếu code map false→400 chung cho saveTemplate thì mọi lỗi lưu thường cũng đổi mã. NEW-1038 dùng route /basic/template-v2/save-template, khác spec /ajax/…. |
| Ticket | #45230 B11 / #45529 (chặn img_path) · #45251 / #41229 (chặn id bot khác) — không ticket nào yêu cầu đổi mã sang 400 |
| Kết quả chạy | NEW-795 pass · bug #45529; NEW-1038 pass |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt. Thuộc Q20 (400 「保存できませんでした。」 chưa chốt). |
| (A) Giữ spec | Giữ EP-30: 200 success:false → sửa B1–B2 (NEW-795), B1/B4 (NEW-1038). |
| (B) Đổi spec theo TC | Chốt 400 + 「保存できませんでした。」 cho saveTemplate → cập nhật EP-30, kiểm các lỗi lưu thường (vd 「配信予定日時5分前からは配信内容の編集はできません。」, 'Data template empty') có bị đổi sang 400 không. |
| Mục 07 liên quan | F62-69 |

#### RG-AUTH-ADMIN

##### K-123 · スタッフ管理: lời mời chưa chấp nhận hiện dòng 「招待中 (…まで有効)」 trong danh sách

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Quản lý nhân viên (スタッフ管理) — danh sách nhân viên của bot |
| Task | RG-AUTH-ADMIN |
| TC (dòng trong 06) | NEW-721 (L163) · NEW-722 (L162) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | user_staff_bots.status = 0 (chưa chấp nhận) không hiển thị; EP-06 JOIN qua user_invite_id (lời mời chưa nhận chưa có); chữ 「招待中」 không có trong spec. |
| Nguồn spec | staff-management/_internal/validation-report.md:192 「`user_staff_bots.status` = 0 ｜ Không hiển thị (pending)」; web/api-spec.md:171 EP-06 JOIN `user_staff_bots` ↔ `users` qua `user_invite_id` |
| So với spec hiện tại (24/11) | Khớp — Spec staff-management đã sửa 24/11 theo Leader: lời mời chưa chấp nhận hiện 「招待中 (yyyy/mm/dd hh:mmまで有効)」 — feature-spec.md SCR-EMP-01 + §3.4 + #7a, ui-spec.md, web/api-spec.md EP-06, db/db-mapping.md §4.1 + §5.1, _internal/validation-report.md |
| TC / code sprint | Ngay sau phát hành URL mời, danh sách có dòng staff trạng thái 「招待中 (…まで有効)」 kèm hạn 24h. |
| Khác ở đâu | Spec: lời mời chưa nhận không hiện. TC: hiện kèm hạn. Spec tin cậy trung bình (chỉ validation-report nói rõ, EP-06 không ghi lọc status). |
| Ticket | Không có ticket |
| Kết quả chạy | NEW-721: pass; NEW-722: pass |
| Mức | [MINOR] |
| Quyết định Leader | Leader chốt 24/11: (B) — URL mời đã phát hành mà staff chưa chấp nhận thì hiện 「招待中 (yyyy/mm/dd hh:mmまで有効)」 → đã cập nhật spec. TC NEW-721 / NEW-722 giữ nguyên. |
| (A) Giữ spec | Production không hiện dòng chờ ⇒ TC sai / nhánh đổi hiển thị → bỏ B5, báo bug nhánh. |
| (B) Đổi spec theo TC | Production có hiện 「招待中 (…まで有効)」 ⇒ cập nhật spec SCR-EMP-01/02. |
| Mục 07 liên quan | F62-26 |

##### K-124 · 配信エラー: câu xác nhận khi xoá 1 lỗi khác spec

| Mục | Nội dung |
|---|---|
| Màn / endpoint | Lỗi gửi tin (配信エラー) — tab 「未確認エラー」 |
| Task | RG-AUTH-ADMIN |
| TC (dòng trong 06) | NEW-739 (L164) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Xoá qua thanh hàng loạt 「エラーメッセージ削除」 với câu 「N件の再送登録済みメッセージを削除しますがよろしいですか？」 (hoặc radio 「このエラーメッセージを削除する」 trong modal chi tiết). |
| Nguồn spec | error-message/feature-spec.md:1443 「confirm('N件の再送登録済みメッセージを削除しますがよろしいですか？')」; logic-spec.md:520; feature-spec.md:443 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Thao tác xoá trên 1 dòng, hộp thoại 「1件の配信エラーを削除しますがよろしいですか？」; xác nhận xong dòng biến mất. |
| Khác ở đâu | Câu chữ và điểm vào (xoá từng dòng) khác spec. |
| Ticket | Không có ticket |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ câu spec ⇒ sửa TC. |
| (B) Đổi spec theo TC | Nhánh đổi câu / thêm xoá từng dòng ⇒ OEM duyệt + cập nhật spec FA-028. |
| Mục 07 liên quan | — |

#### RG-BOOKING-PAYMENT

##### K-125 · サロン・面談予約 wizard 基本情報の入力 — スタッフタイプ chỉ 1 nhân viên × 1 ngày ca vẫn đi hết

| Mục | Nội dung |
|---|---|
| Màn / endpoint | サロン・面談予約 — 基本情報の入力 (wizard tạo lịch) |
| Task | RG-BOOKING-PAYMENT |
| TC (dòng trong 06) | NEW-163 (L143) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Kho: wizard スタッフタイプ cần 2 staff × 3 ngày ca, thiếu thì báo lỗi; spec salon im lặng về wizard. |
| Nguồn spec | kho-tcs/fa020-datlichsalon-サロン・面談予約.md:185-186 TC-SLN-29/30 「必ずスタッフ2名の3日分のシフトを登録してください（仮のシフトでも構いません」 · salon-booking/feature-spec.md:96 im lặng về wizard |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | B1–B5 mỗi bước lưu thành công, không bị chặn bởi 「シフトの時間が連続する場合は…」 với 1 nhân viên + ca 1 ngày. |
| Khác ở đâu | TC đang pass ⇒ hoặc code đã bỏ validate 2 staff × 3 ngày (đổi hành vi), hoặc dữ liệu test được bù. |
| Ticket | Không có ticket (hồi quy #45229) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; thuộc Q18 — ✅ CHỐT 22/11: (B) Theo TC ('1 NV × 1 ngày không lỗi'); Q18 ghi 'NEW-163 (lệch)' ở lượt 2 và file 06 ghi spec cho Q18 chưa sửa |
| (A) Giữ spec | Giữ kho: wizard chặn khi thiếu 2 staff × 3 ngày → sửa TC + kiểm code. |
| (B) Đổi spec theo TC | Bỏ ràng buộc → cập nhật kho TC-SLN-29/30 + spec salon (gộp Q18). |
| Mục 07 liên quan | — |

##### K-126 · 商品販売 trang khách — item_code không tồn tại (SP đã xoá): câu báo vẫn là text cũ

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /v2/order-item/detail/<item_code>/<u_code> (trang khách 商品販売) |
| Task | RG-BOOKING-PAYMENT |
| TC (dòng trong 06) | NEW-401 (L193) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt 2026-10-05 (#41004): SP đã xoá / mã SP bịa → 「この商品ページはすでに削除されています。」; spec bill-item:359 và kho TC-BIL-122 còn text cũ (Leader đã bác). |
| Nguồn spec | memory item-deleted-link-message.md (Leader chốt 2026-10-05, #41004): SP đã xoá / mã SP bịa → 「この商品ページはすでに削除されています。」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | B3 (item_code giả qa45229notexist) báo 「商品が非公開か、存在していません」, không form mua, không 500. |
| Khác ở đâu | B3 (SP không tồn tại) TC kỳ vọng text cũ, trái chốt Leader. B2 (SP 非公開) giữ text cũ được — chờ PO #42041. Bước 'chuyển sang 非公開' có thể không làm được trên V2 vì saveItem luôn ghi status_valid = 1. |
| Ticket | Quyết định Leader #41004; case SP ẩn chờ PO #42041 |
| Kết quả chạy | pass · bug #45438 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống — TC trái quyết định Leader đã chốt #41004 (§1.2) |
| (A) Giữ spec | Theo Leader: tách B3 → expected 「この商品ページはすでに削除されています。」 và kiểm code trả đúng; B2 giữ text 非公開 chờ #42041. |
| (B) Đổi spec theo TC | Giữ text cũ cho mã không tồn tại → Leader phải huỷ quyết định #41004. |
| Mục 07 liên quan | F62-45 |

##### K-127 · イベント予約 イベント編集 — chế độ duyệt (全承認 / リクエスト制) đặt ở tab 「詳細設定」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | イベント予約 — イベント編集 tab 「詳細設定」 (và 参加者 / 手動登録 / 予約詳細 dùng sự kiện đó) |
| Task | RG-BOOKING-PAYMENT |
| TC (dòng trong 06) | NEW-251 (L165) · NEW-311 (L167) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Chế độ duyệt là thuộc tính từng khung giờ: 予約枠設定 → 「予約承認方法」 (0=全承認 / 1=リクエスト制); tab 詳細設定 chỉ có 基本設定 / 予約枠表示設定 / 開催情報. |
| Nguồn spec | event-booking/feature-spec.md:176-186 §2.2c 「詳細設定」 chỉ có 基本設定 / 予約枠表示設定 / 開催情報; :235 SCR-EBD-07 「予約枠設定」 field 「予約承認方法」 `approval_system` 0=全承認 / 1=リクエスト制 |
| So với spec hiện tại (24/11) | Khớp — NEW-251 (v2) và NEW-311 (v2) đã sửa trên Studio 24/11: chế độ duyệt đặt ở 「予約枠設定」 của khung giờ (「予約承認方法」) |
| TC / code sprint | Bước / tiền đề chọn duyệt tự động hoặc リクエスト制 ở tab 「詳細設定」 rồi lưu. |
| Khác ở đâu | TC thao tác ở chỗ spec không có ⇒ pass không chứng minh chế độ duyệt; yêu cầu 「承認待ち」 có thể không sinh đúng. Nếu code mới thêm chế độ duyệt ở 詳細設定 thì là spec change. Phần 手動登録 bỏ qua 定員/期限/回数 của NEW-311 khớp spec. |
| Ticket | Không có ticket |
| Kết quả chạy | NEW-251 pass; NEW-311 skip |
| Mức | [MINOR] |
| Quyết định Leader | Leader chốt 24/11: sửa theo đề xuất (A) giữ spec — đã sửa bước / tiền đề NEW-251 (v2), NEW-311 (v2). |
| (A) Giữ spec | Giữ spec → sửa bước / tiền đề: đặt 「予約承認方法」 ở 予約枠設定 của khung. |
| (B) Đổi spec theo TC | Nếu code mới có chế độ duyệt ở 詳細設定 → spec change cần duyệt. |
| Mục 07 liên quan | — |

##### K-128 · サロン・面談予約 — 予約システムの削除: DB lịch 'đánh dấu xoá' (soft delete)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | サロン・面談予約 — 予約設定 > 予約システムの削除 |
| Task | RG-BOOKING-PAYMENT |
| TC (dòng trong 06) | NEW-170 (L166) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | calendar_salon không có SoftDeletes; xoá lịch = xoá cứng cascade courses / staffs / bookings / shifts / settings / Google Calendar events. |
| Nguồn spec | salon-booking/db/db-mapping.md:11 「Table: calendar_salon ｜ SoftDeletes: Không」; feature-spec.md:499 「Cascade delete toàn bộ: courses, staffs, bookings, shifts, settings, Google Calendar events...」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Card lịch biến mất, 「登録カレンダー数」 giảm 1; bản ghi lịch còn trong DB và được 'đánh dấu xoá'; URL đặt lịch cũ không cho đặt (không 500). |
| Khác ở đâu | Nếu code mới chuyển sang soft-delete là đổi cách lưu dữ liệu; nếu không thì expected DB của TC sai. |
| Ticket | Không có ticket |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt |
| (A) Giữ spec | Giữ spec → sửa expected DB: không còn calendar_salon + course / staff / booking / shift của lịch. |
| (B) Đổi spec theo TC | Nếu code mới chuyển soft-delete → spec change cần duyệt. |
| Mục 07 liên quan | — |

##### K-129 · サロン・面談予約 「店舗とスタッフの受付上限」 — giới hạn nhân viên mô tả là 'số booking / ngày'

| Mục | Nội dung |
|---|---|
| Màn / endpoint | サロン・面談予約 — 予約設定 > 「店舗とスタッフの受付上限」 |
| Task | RG-BOOKING-PAYMENT |
| TC (dòng trong 06) | NEW-169 (L168) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Giới hạn nhân viên là số booking ĐỒNG THỜI trong cùng khung giờ (スタッフごとの同時受付上限), không phải trần theo ngày. |
| Nguồn spec | salon-booking/feature-spec.md:459 DB `limited_quantity`, `setting_staffs_limit` (JSON per-staff); :464 「店舗全体の同時受付上限」; kho fa020:206 TC-SLN-50 「同時に対応できる数」 |
| So với spec hiện tại (24/11) | Khớp — NEW-169 đã sửa trên Studio 24/11 (v2): 「スタッフごとの同時受付上限」 = 3 (booking cùng lúc trong 1 khung giờ) |
| TC / code sprint | Đặt 'giới hạn số booking/ngày của nhân viên = 3' (受付上限: 3/ngày/nhân viên), lưu và hiện đúng giá trị. |
| Khác ở đâu | TC mô tả sai bản chất setting ⇒ người chạy / AI có thể chấm theo luật 'tối đa 3 booking/ngày' không tồn tại. |
| Ticket | Không có ticket |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Leader chốt 24/11: sửa theo đề xuất (A) giữ spec — đã sửa bước / dữ liệu / expected NEW-169 (v2). |
| (A) Giữ spec | Giữ spec → sửa bước / dữ liệu thành 「スタッフごとの同時受付上限」 = 3 (đồng thời). |
| (B) Đổi spec theo TC | Nếu sprint thêm trần theo ngày → cần ticket + duyệt spec change. |
| Mục 07 liên quan | — |

#### RG-FRIEND-FORM

##### K-130 · QRコードアクション — modal QRコード表示: URL hiển thị / copy dạng line.me/R/app

| Mục | Nội dung |
|---|---|
| Màn / endpoint | QRコードアクション (/basic/landing) — modal QRコード表示 |
| Task | RG-FRIEND-FORM |
| TC (dòng trong 06) | NEW-525 (L144) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | URL hiển thị và copy ở modal là link domain LME {URL_OUTSIDE_STEP}landing-qr/{liff_app_id}?uLand={code}; chỉ ảnh QR mới mã hoá https://line.me/R/app/{liff_app_id}?uLand={code}. |
| Nguồn spec | qr-landing/ui/ui-spec.md:808 「Chuỗi hiển thị ở cả hai nơi: {env(URL_OUTSIDE_STEP)}landing-qr/{bots.liff_app_id}?uLand={landing.code}」; feature-spec.md:469 + BR-02 (:503) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Modal hiện URL dạng https://line.me/R/app/{liffId}?uLand={code 6 ký tự}; ảnh QR tải được; nút copy URL hoạt động. |
| Khác ở đâu | Nếu code đã đổi URL hiển thị thì khách copy / đăng link khác trước; nếu không thì TC sai. |
| Ticket | Không có ticket |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; thuộc Q17 — ✅ CHỐT 22/11: (A) Theo spec (NEW-493/525/541 sửa về spec) |
| (A) Giữ spec | Giữ spec: URL hiển thị = {URL_OUTSIDE_STEP}landing-qr/{liff_app_id}?uLand={code} → sửa expected TC. |
| (B) Đổi spec theo TC | Xác nhận đổi URL hiển thị sang line.me/R/app → cập nhật BR-02 / field #5 qr-landing. |
| Mục 07 liên quan | F62-22 |

##### K-131 · データコピー — QRコードアクション được copy sang bot đích

| Mục | Nội dung |
|---|---|
| Màn / endpoint | データコピー /basic/backup → /basic/backup/processing/{id} |
| Task | RG-FRIEND-FORM |
| TC (dòng trong 06) | NEW-541 (L146) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | 13 loại dữ liệu được copy, không có QRコードアクション; dữ liệu khác phải thiết lập tay; kho: bot đích trống QR. |
| Nguồn spec | backup/ui/ui-spec.md:52-67 (13 loại, không có QRコードアクション; 「上記以外のデータはコピーされませんので、手動での設定をお願い致します。」); kho fa033 ghi chú 「QR không backup」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | B5: bot đích có tag / form / QR cùng tên, mở chi tiết thấy cấu hình khớp nguồn; lịch sử có dòng mới. |
| Khác ở đâu | TC kỳ vọng QR có ở bot đích trong khi spec + kho nói QR không được copy. TC không nêu căn cứ. |
| Ticket | Không có ticket |
| Kết quả chạy | skip |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; thuộc Q17 — ✅ CHỐT 22/11: (A) Theo spec (NEW-493/525/541 sửa về spec) |
| (A) Giữ spec | Giữ spec: QR không được copy → bỏ QR khỏi B5 (thay bằng loại có trong 13 nhóm, vd テンプレート). |
| (B) Đổi spec theo TC | Xác nhận bản mới copy cả QR → cập nhật spec backup + kho fa033. |
| Mục 07 liên quan | — |

##### K-132 · データコピー — 「コピーされるデータ」 hiện 15 nhóm (spec 13) + nhãn tab / nút khác spec

| Mục | Nội dung |
|---|---|
| Màn / endpoint | データコピー /basic/backup |
| Task | RG-FRIEND-FORM |
| TC (dòng trong 06) | NEW-540 (L169) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Label 「コピーされるデータ」 + danh sách 13 loại; kho MT-04 (13 hay 15 loại) còn chờ Leader quyết. |
| Nguồn spec | backup/feature-spec.md:86 「Label「コピーされるデータ」+ danh sách 13 loại dữ liệu được sao chép」; kho fa033 MT-04 「Danh sách「コピーされるデータ」là 13 loại hay 15 loại?」 ⏳ CHỜ QUYẾT ĐỊNH |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Trang mở không lỗi, hiện 15 nhóm; nhãn tab 「コピー登録」/「コピー履歴」, nút 「コードを確認」「コピー内容の確認に進む」. |
| Khác ở đâu | 15 nhóm vs 13 nhóm (SpecImprove #34158 có thể thêm CSV管理・クロス分析); nhãn UI trong TC khác spec (「登録」, 「コピー実行」, bảng 「データコピー履歴」). |
| Ticket | Không có ticket; kho MT-04 chưa chốt |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (kho MT-04 chờ Leader) |
| (A) Giữ spec | Giữ 13 nhóm theo spec → sửa TC. |
| (B) Đổi spec theo TC | Chốt MT-04 = 15 nhóm → cập nhật spec backup §1.3 + ui-spec (kèm nhãn nút mới). |
| Mục 07 liên quan | — |

#### RG-MESSAGING

##### K-133 · チャット設定 › 対応ステータス編集 — thêm mới qua modal + 「保存」, dòng mới ở đầu danh sách

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /basic/chat-setting — 対応ステータス編集 |
| Task | RG-MESSAGING |
| TC (dòng trong 06) | NEW-118 (L202) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt: 「＋ 新規追加」 sinh 1 dòng nhập ở cuối danh sách, nhấn Enter là lưu, không có nút 「保存」 riêng (spec-features chat-setting còn mô tả modal — lạc hậu). |
| Nguồn spec | kho-tcs/fa041-caidatchat-チャット設定.md:74 MT-02 (Leader chốt 2026-09-21) — '「＋ 新規追加」sinh 1 DÒNG NHẬP ở cuối danh sách … nhấn Enter là lưu … KHÔNG có nút「保存」riêng cho Tab 1' |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Bấm 「対応ステータス新規追加」, nhập 「ステータス名」, chọn カラー, bấm 「保存」; status mới hiện ở đầu danh sách. |
| Khác ở đâu | TC viết theo luồng modal + 保存 và dòng mới ở đầu; kho: CRUD inline, dòng mới ở cuối, Enter để lưu. Ghi chú TC '≤10 ký tự theo BR-12' cũng lệch kho (bộ đếm 0/20). |
| Ticket | Không có ticket |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Cột trống. Dòng mục 1.2 — trái kho MT-02 (Leader chốt 2026-09-21). |
| (A) Giữ spec | Theo MT-02 → sửa bước / expected TC theo luồng inline. |
| (B) Đổi spec theo TC | Nếu UI hiện tại là modal và dòng mới lên đầu → cập nhật kho MT-02. |
| Mục 07 liên quan | — |

#### SESSION

##### K-134 · 商品販売 bản cũ (V1) /order-item/index — TC giả định trang mua V1 còn chạy

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /order-item/index/{item_code}/{u_code} (EP-71) → POST /ajax/payment-credit-card-item · kèm v2 /v2/order-item/* |
| Task | SESSION |
| TC (dòng trong 06) | NEW-1338 (L147) · NEW-1336 (L150) · NEW-1335 (L151) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Trang mua bản cũ V1 đã vô hiệu: /order-item/index redirect 404 ngay dòng đầu ⇒ khách không mua được sản phẩm bản cũ. Endpoint /ajax/payment-credit-card-item không có trong spec. |
| Nguồn spec | bill-item/web/api-spec.md:149 「EP-71 ｜ GET ｜ /order-item/index/{item_code}/{u_code} ｜ redirect()->route('404') ngay dòng đầu (:1572)」 · feature-spec.md:72 「V1 đã vô hiệu hoá (3/4 route redirect()->route('404') ngay dòng đầu)」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Mua OT/OF/ON qua trang V1 thành công; server lấy người mua theo u_code (bỏ qua line_user_id client); u_code sai / SP bản cũ bị xoá giữa chừng thì báo lỗi trên trang V1. |
| Khác ở đâu | TC kỳ vọng mua / thanh toán thành công qua trang V1 (dựa code), spec ghi route này trả 404 nên luồng không tồn tại với khách. NEW-1335 còn dùng câu lỗi u_code v2 「…お客様情報を取得できませんでした」 mà spec không ghi. |
| Ticket | #45154 (devHandoff #665, Test Studio #6256–#6259, commit b277abd689) |
| Kết quả chạy | Cả 3 TC skip |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; thuộc Q22 — Leader 22/11 chốt một phần: 商品販売V1 GIỮ test (prod sai); phạm vi khác chưa chốt. |
| (A) Giữ spec | Giữ spec (V1 404): bỏ bước bản cũ / đổi expected = 404, hoặc kiểm endpoint /ajax/payment-credit-card-item trực tiếp. |
| (B) Đổi spec theo TC | Nếu sprint mở lại trang V1 / prod còn dùng → cập nhật bill-item EP-71/72/73 (thay đổi lớn, cần OEM duyệt). |
| Mục 07 liên quan | F62-44 · F62-45 |
| Vì sao mục 07 liên quan chưa đủ | F62-44/45 nói LIFF trang sản phẩm v2 (get-ucode, ID token), không nói trang V1 /order-item/index trả 404. |

##### K-135 · Đổi email (アカウント設定) — email đích lưu Cache, xoá cache giữa 2 bước làm mã 'hết hạn'

| Mục | Nội dung |
|---|---|
| Màn / endpoint | アカウント設定 · POST /ajax/send-change-email-code → /ajax/validate-code-change-email |
| Task | SESSION |
| TC (dòng trong 06) | NEW-1312 (L148) |
| Nhóm trong 06 | 1.1 |
| Spec hiện tại | Mã lưu ở bảng users, hạn 24h ⇒ sau cache:clear (deploy) nhập mã đúng vẫn đổi được email. |
| Nguồn spec | my-page/web/api-spec.md:206 EP-07 「Ma co hieu luc 24 gio」 · :236 EP-08 「So sanh ma voi users.change_email_auth_code, kiem tra het han 24h」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Email đích lưu Cache (thiết kế dev D-49); xoá cache giữa 2 bước thì báo 「認証コード期限が切れました。再度発行をしてください」, email giữ nguyên, không 500. |
| Khác ở đâu | TC đòi báo hết hạn sau khi xoá cache; spec cho mã còn hiệu lực 24h vì lưu DB. Rủi ro prd nhiều máy web không dùng cache chung. |
| Ticket | Không có ticket (lưu Cache là thiết kế dev D-49; #46205/#46206 là bug khác) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; thuộc Q11 — Leader chốt 22/11 (A) Theo spec (Q11 nêu 'mã lưu cache'). |
| (A) Giữ spec | Giữ spec: mã hợp lệ 24h kể cả sau deploy → dev lưu email đích ở DB. |
| (B) Đổi spec theo TC | Chấp nhận deploy làm hỏng mã đang chờ → cập nhật spec + xác nhận cache dùng chung trên prd. |
| Mục 07 liên quan | F62-07 · F62-11 |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói nơi lưu mã / email đích (DB hay Cache). |

##### K-136 · API app salon save-staff-assignment — thao tác booking bot khác trả bot_invalid_setting (200)

| Mục | Nội dung |
|---|---|
| Màn / endpoint | API app POST save-staff-assignment (Api\CalendarSalonController, routes/api.php:309) |
| Task | SESSION |
| TC (dòng trong 06) | NEW-1316 (L194) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt 2026-10-13: truy cập / thao tác booking của bot khác bắt buộc HTTP 403 hoặc 404; trả 200 là bug. |
| Nguồn spec | memory salon-app-api-http-codes.md (Leader chốt 2026-10-13): 「Truy cập / thao tác booking của bot khác → bắt buộc HTTP 403 hoặc 404; trả 200 là bug」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | JWT chủ bot khác / staff chưa chấp nhận, đã từ chối → lỗi nghiệp vụ bot_invalid_setting (HTTP 200 + result=error), không ghi gì. |
| Khác ở đâu | Đây là thao tác cross-bot, Leader yêu cầu 403/404; TC chấp nhận 200 + bot_invalid_setting. |
| Ticket | #45154 (Test Studio #6188; commit d5d5ee1e51, 0e1e260ae2) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; trái quyết định Leader 2026-10-13 (sec 1.2). |
| (A) Giữ spec | Theo Leader: sửa B4/B5 = HTTP 403/404, không ghi gì. |
| (B) Đổi spec theo TC | Giữ bot_invalid_setting 200 → Leader sửa lại quyết định 2026-10-13. |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói API app salon. |

##### K-137 · Phiên / JWT app sau đổi mật khẩu, đổi email khi đang đăng nhập (アカウント設定 · đổi email) — TC để mở

| Mục | Nội dung |
|---|---|
| Màn / endpoint | アカウント設定 /admin/setting · マイページ · đổi email · JWT app |
| Task | SESSION · T2 T2 |
| TC (dòng trong 06) | NEW-1358 (L195) · NEW-371 (L182) · NEW-368 (L186) · NEW-993 (L184) · NEW-372 (L183) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader 22/11 (thẻ #201 chấp nhận F-59): đổi mật khẩu / email khi đang đăng nhập KHÔNG xoay remember_token_reset_pass ⇒ JWT app cũ vẫn 200; chỉ đặt lại qua link mới thu hồi. spec my-page BR-09 (bản cũ) ghi /admin/setting xoay token. |
| Nguồn spec | memory mcp-refresh-token-revoke-rule.md (cập nhật 2026-11-22) · my-page/feature-spec.md:468 BR-09 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | B1 để mở (đối chiếu account-setting/BR-03), B4–B5 ghi 'chưa đủ oracle' ⇒ thực tế không chấm tác động phiên. |
| Khác ở đâu | TC miễn chấm đúng các nhánh Leader đã chốt; theo Leader cả 3 nhánh P2 không bị đăng xuất, JWT J1/J3/J4 vẫn 200. B3 và B6 khớp. |
| Ticket | #45396 · #45360 (F-59) · #45152 REQ-T2-MCP-MOBILE-07 · bug #45397 ; #45360 · #45396 · REQ-T2-MCP-MOBILE-11 · bug #46460 · #45152 REQ-T2-MCP-MOBILE-08 · bug #45439 |
| Kết quả chạy | skip · bug #46460 · NEW-371: error · bug #45397; NEW-368: error · bug #45397; NEW-993: error · bug #46460 · skip · bug #45439 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; trái quyết định Leader 22/11 (sec 1.2). Q10 (chưa chốt) có nêu 'JWT app 401 khi đổi MK ở マイページ'. · Đã chốt 22/11 (memory, F-59): JWT app cũ vẫn 200 — TC trái quyết định, cần sửa TC · Đã chốt 22/11 (memory): vẫn vào được — TC trái quyết định, cần sửa TC |
| (A) Giữ spec | Theo Leader: sửa B1/B4/B5 thành expected cứng 'P2 vẫn đăng nhập, API app bằng J1/J3/J4 trả 200' + sửa spec my-page BR-09/EP-21. |
| (B) Đổi spec theo TC | Không áp dụng — quyết định đã chốt. |
| Mục 07 liên quan | F62-07 · F62-09 · F62-13 |
| Vì sao mục 07 liên quan chưa đủ | F62-07 (đổi email qua check-code-auth-delete không đăng xuất thiết bị khác), F62-09/F62-13 (sau ĐẶT LẠI mật khẩu) khác endpoint / khác luồng; không mục nào nói đổi mật khẩu ở アカウント設定 khi đang đăng nhập. |
| Gộp từ | A-06 + B-07 + B-08 (mã nháp của lần đối chiếu) |

##### K-138 · 商品販売 v2 — mở lại URL sản phẩm đã bị xoá: câu báo

| Mục | Nội dung |
|---|---|
| Màn / endpoint | v2 /v2/order-item/detail/{item_code}/{u_code} |
| Task | SESSION |
| TC (dòng trong 06) | NEW-1337 (L196) |
| Nhóm trong 06 | 1.2 |
| Spec hiện tại | Leader chốt 2026-10-05: SP đã xoá, mọi link (mua · đổi thẻ · huỷ · preview) báo 「この商品ページはすでに削除されています。」 (bill-item feature-spec còn text cũ — Leader coi là CONF-SPEC). |
| Nguồn spec | memory item-deleted-link-message.md (Leader chốt 2026-10-05) · bill-item feature-spec.md:359/:926 còn text cũ |
| So với spec hiện tại (24/11) | Khớp — NEW-1337 đã sửa trên Studio 24/11 (v2): B4 mở lại URL sản phẩm đã xoá → 「この商品ページはすでに削除されています。」 |
| TC / code sprint | B4: trang báo 「商品が非公開か、存在していません」, không 500. |
| Khác ở đâu | TC dùng text cũ cho SP đã xoá; Leader chốt câu 「この商品ページはすでに削除されています。」. |
| Ticket | #45154 (rà #665; Q20) |
| Kết quả chạy | pass |
| Mức | [MAJOR] |
| Quyết định Leader | Leader chốt 24/11 (nhắc lại quyết định #41004, 2026-10-05): bấm link sản phẩm đã bị xoá → 「この商品ページはすでに削除されています。」. Đã sửa NEW-1337 (v2). |
| (A) Giữ spec | Theo Leader: sửa B4 = 「この商品ページはすでに削除されています。」 và kiểm code trang detail v2. |
| (B) Đổi spec theo TC | Giữ text cũ → Leader sửa quyết định 2026-10-05 (khi đó B3 cũng phải xem lại). |
| Mục 07 liên quan | F62-44 · F62-45 |
| Vì sao mục 07 liên quan chưa đủ | F62-44/45 nói get-ucode và ID token của trang sản phẩm v2, không nói câu báo SP đã xoá. |

##### K-139 · Đổi email EP-21 — email đích phải đúng địa chỉ đã nhận mã + kiểm định dạng

| Mục | Nội dung |
|---|---|
| Màn / endpoint | アカウント設定 · POST /ajax/validate-code-change-email (EP-21) |
| Task | SESSION |
| TC (dòng trong 06) | NEW-1265 (L286) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Mã chỉ so với cột của user, email đích lấy từ request ⇒ gửi email khác + mã đúng vẫn đổi; controller không validate định dạng email. |
| Nguồn spec | my-page/web/api-spec.md:236 EP-08 「So sanh ma voi users.change_email_auth_code … Neu hop le → cap nhat users.email」 · :451-452 EP-21 「Tuong tu EP-08」 · :442 「khong co validation email format o controller」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Gửi email khác địa chỉ đã nhận mã hoặc sai định dạng → success:false kèm thông báo lỗi, không 500, email giữ E0. |
| Khác ở đâu | TC ràng email đích với mã và kiểm định dạng; spec không có 2 ràng buộc này. B5 còn khẳng định chỉ email mới nhận mã (xem A-01). |
| Ticket | #45156 · bug #46205 |
| Kết quả chạy | pass · bug #46205 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; thuộc Q11 — Leader chốt 22/11 (A) Theo spec (Q11 nêu 'mã ràng email nhận mã'). |
| (A) Giữ spec | Giữ spec → sửa B2/B4. |
| (B) Đổi spec theo TC | Duyệt ràng email đích với mã + kiểm định dạng → cập nhật my-page EP-20/21. |
| Mục 07 liên quan | F62-07 |
| Vì sao mục 07 liên quan chưa đủ | F62-07 có ràng buộc 'chỉ sang đúng địa chỉ đã nhận mã' nhưng ở endpoint /ajax/check-code-auth-delete, không phải EP-21 validate-code-change-email. |

##### K-140 · Đăng ký qua /register_user_v2 — điểm vào wizard cũ + tên màn hoàn tất 「新規登録３＞登録完了」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | /register_user_v2 → /redirect-regist → POST /register_v2 (EP-08) → /register/success |
| Task | SESSION · X-OTHER T20 |
| TC (dòng trong 06) | NEW-1264 (L285) · NEW-979 (L290) · NEW-980 (L288) · NEW-981 (L291) · NEW-638 (L283) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | /register_user_v2 → 302 `/`; màn hoàn tất tên 「アカウント登録完了」; spec không nói charset / emoji của username. |
| Nguồn spec | register-account/ui/ui-spec.md:180 「アカウント登録完了」 · web/api-spec.md:65-69 EP-03 /register_user_v2 → 302 `/` · db/db-mapping.md:54 `username` varchar(255) |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Vào wizard cũ qua /register_user_v2, hoàn tất ở 「新規登録３＞登録完了」; tên có emoji hiện đúng ở マイページ / header (thành '?' là FAIL). |
| Khác ở đâu | Lệch chắc chắn ở điểm vào và tên màn hoàn tất; phần emoji spec im lặng (theo note TC, code #634 S-7 đổi emoji thành '?' khi cột utf8mb3). |
| Ticket | #45236 (D-69 F-50) · #634 S-7 · #45355 (điểm vào) · #45355 (commit b92c882eee) · #45355 (điểm vào) · #41625 |
| Kết quả chạy | pass · NEW-979: pass; NEW-980: pass; NEW-981: pass · pass · bug #45355 |
| Mức | [MAJOR] |
| Quyết định Leader | Chưa chốt — thuộc Q20 (mục /register_user_v2 + màn hoàn tất chưa chốt) và Q16 (emoji, chưa chốt). · Chưa chốt (Q20 — phần /register_user_v2 chưa chốt) · Lần 2: lệch còn lại là điểm vào /register_user_v2 (spec mới → 302 `/`) và tên màn wizard cũ — chưa chốt (phần form 1 bước đã vào spec mới). Thuộc Q20. |
| (A) Giữ spec | Giữ spec: điểm vào /register_user, tên màn 「アカウント登録完了」; Leader chốt rule emoji (giữ hay '?'). |
| (B) Đổi spec theo TC | Đổi spec theo #45355 / #634. |
| Mục 07 liên quan | F62-04 |
| Vì sao mục 07 liên quan chưa đủ | F62-04 chỉ nói giới hạn gửi mail xác thực đăng ký, không nói điểm vào / màn hoàn tất. |
| Gộp từ | A-31 + B-18 + D-25 (mã nháp của lần đối chiếu) |

##### K-141 · アカウント設定 — lưu không đổi mật khẩu hiện 「保存しました。」

| Mục | Nội dung |
|---|---|
| Màn / endpoint | アカウント設定 /admin/setting → POST /admin/setting/update (EP-14) |
| Task | SESSION |
| TC (dòng trong 06) | NEW-1262 (L287) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Chỉ 2 flash: đổi mật khẩu → 「パスワードが変更されました」, còn lại → 「失敗しました。」 (kể cả khi đã lưu được); không có 「保存しました。」. |
| Nguồn spec | my-page/web/api-spec.md:329-331 (EP-14): 「Thanh cong (co doi pass): 「パスワードが変更されました」 / Loi: 「失敗しました。」」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Lưu không đổi mật khẩu → 「保存しました。」, không hiện 「失敗しました。」; dữ liệu mới lưu đúng. |
| Khác ở đâu | TC thêm flash mới 「保存しました。」; spec hiện báo 「失敗しました。」. |
| Ticket | #46007 (Test Studio #5851, commit 69fb08bc70) |
| Kết quả chạy | pass · bug #46210 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; thuộc Q11 — Leader chốt 22/11 (A) Theo spec (Q11 nêu flash 「保存しました。」). |
| (A) Giữ spec | Giữ spec: lưu không đổi mật khẩu vẫn hiện 「失敗しました。」 → sửa B1/B2. |
| (B) Đổi spec theo TC | Duyệt fix #46007: thêm flash 「保存しました。」 → cập nhật my-page api-spec EP-14. |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói アカウント設定 lưu thông tin. |

##### K-142 · CSV管理 — phiên không bot / thao tác csv của bot khác bị chặn 403

| Mục | Nội dung |
|---|---|
| Màn / endpoint | CSV管理 /basic/csv-management · EP-05 · EP-09 save-filter · EP-11/12 · read/save_file_csv |
| Task | SESSION |
| TC (dòng trong 06) | NEW-1383 (L372) |
| Nhóm trong 06 | ✅B |
| Spec hiện tại | Spec tự ghi lỗ hổng là hành vi hiện tại: save-filter không có middleware xác thực; sortItem / deleteItem / deleteItems không kiểm bot_id; IDOR thiếu bot_id (S-1, S-3). |
| Nguồn spec | csv-management/web/api-spec.md:21 + :317 EP-09 save-filter 「KHÔNG có middleware xác thực」 (S-1) · :155 「sortItem, deleteItem, deleteItems không kiểm tra bot_id」 · :526 S-3 |
| So với spec hiện tại (24/11) | Khớp — csv-management/web/api-spec.md:531 — S-1 / S-3 đã fix, kiểm bot_id (sửa theo Q7) |
| TC / code sprint | Lưu định nghĩa, sắp xếp, xoá, xoá nhiều, cập nhật, sửa csv của bot khác ⇒ 403 「この権限は許可されていません。」; xoá nhiều lẫn id lạ thì không xoá dòng nào. |
| Khác ở đâu | Spec cho thao tác được csv của bot khác; TC chặn 403 + thêm quy tắc xoá nhiều lẫn id lạ thì không xoá gì. |
| Ticket | #45153 · #46269 |
| Kết quả chạy | fail · bug #46501 |
| Mức | [MAJOR] |
| Quyết định Leader | Cột trống; mục OK-B — thuộc Q7: Leader chốt 22/11 (B) id bot khác / không tồn tại → 403/404 (Q7 liệt kê NEW-1383 lệch). spec csv-management vẫn ghi S-1/S-3. |
| (A) Giữ spec | Giữ spec = giữ lỗ hổng (không khuyến nghị). |
| (B) Đổi spec theo TC | Duyệt chặn; chốt mã 403 (Q7) + quy tắc xoá nhiều lẫn id lạ → cập nhật csv-management S-1/S-3. |
| Mục 07 liên quan | F62-22 |
| Vì sao mục 07 liên quan chưa đủ | F62-22 chỉ nhắc quyết định CSV管理 trong cột spec; mục 07 nói 13 màn thư mục / mục khác và ghi rõ CSV管理 nằm ngoài 13 màn. |

##### K-143 · チャット管理 「次へ」 — phân trang con trỏ thay offset khi có tin mới

| Mục | Nội dung |
|---|---|
| Màn / endpoint | チャット管理 /basic/talk-list (ajax lấy danh sách tin) |
| Task | SESSION |
| TC (dòng trong 06) | NEW-1307 (L351) |
| Nhóm trong 06 | 1.3 |
| Spec hiện tại | Phân trang lazy load theo offset: client gửi offset, server trả 100 records tiếp theo ⇒ tin mới đến giữa 2 lần 「次へ」 làm trang sau lặp dòng cuối trang trước. |
| Nguồn spec | chat-management/web/api-spec.md:42 「phân trang kiểu lazy load (offset-based)」 · web/logic-spec.md:527 「Client gửi offset + currentYear + isLoadMsgNew → server trả 100 records tiếp theo」 |
| So với spec hiện tại (24/11) | Vẫn khác — spec chưa đổi từ 22/11 |
| TC / code sprint | Trang 2 bắt đầu ngay sau dòng cuối trang 1, không lặp, không thiếu; tin mới không chen vào (con trỏ id < lastMessageId). |
| Khác ở đâu | Spec offset (chấp nhận lặp dòng); TC đòi con trỏ, giữ đúng tập tin lúc bấm 「一覧」. |
| Ticket | #41236 (T17, commit 86799b264e) |
| Kết quả chạy | pass |
| Mức | [MINOR] |
| Quyết định Leader | Chưa chốt (không thuộc Q nào). |
| (A) Giữ spec | Giữ spec offset (chấp nhận lặp dòng). |
| (B) Đổi spec theo TC | Duyệt con trỏ cho bảng tin mới (「未確認のみ」 vẫn offset) → cập nhật chat-management EP-02 + logic-spec §BR-3. |
| Mục 07 liên quan | — |
| Vì sao mục 07 liên quan chưa đủ | Không mục 07 nào nói チャット管理. |

## 4. Spec đang trái quyết định Leader (06 §0.3)

| # | File spec / kho | Đang ghi | Quyết định Leader | TC | Có trong 07? |
|---|---|---|---|---|---|
| 1 | register-account/web/api-spec.md:187 EP-14 POST /account/resend-email | Luôn 200 {success:true} + set is_active=0 | Email chưa đăng ký → 「メールアドレスが登録されていません。」; không vô hiệu hoá tài khoản đang hoạt động | NEW-895 | Một phần — F62-04 có "chỉ gửi lại kích hoạt cho tài khoản chưa kích hoạt", chưa có câu báo email chưa đăng ký |
| 2 | login-account/web/api-spec.md:101 POST /login V1 | Sai thông tin → 「メールアドレス、もしくはパスワードが正しくありません。」 | Email lạ / sai mật khẩu → 「メールアドレス・パスワードに誤りがあります。」 — chưa rõ có áp cho V1 | NEW-38 · NEW-370 · NEW-927 | Chưa — liên quan điểm "/login-mobile — câu báo sai mật khẩu" ở mục 3 |
| 3 | my-page/feature-spec.md:469 BR-09 + :515 EP-21 | Đổi email qua TwoFactorVerifyController cập nhật remember_token_reset_pass ⇒ đăng xuất phiên khác | Đổi mật khẩu / email khi đang đăng nhập KHÔNG xoay token ⇒ JWT app / phiên cũ vẫn 200 | NEW-1358 · 993 · 368 · 371 · 372 | Một phần — F62-07 nêu "không đăng xuất thiết bị khác" ở check-code-auth-delete; EP-21 / BR-09 chưa có |
| 4 | friend-information/ ui-spec + api-spec | Trường mặc định sửa được 管理名 | 9 trường mặc định khoá 管理名 + 保存先フォルダ; action chỉ ở 生年月日 / 都道府県 | NEW-1211…1217 · 569 · 967 · 618 (nay khớp) | Chưa |
| 5 | friend-list/web/logic-spec.md:141,536 | view_name nullable｜max:20 | DB 128 / 255 / 500, web chưa validate độ dài | — | Chưa |
| 6 | Kho TC-FORM-201 | Mục 画像 / PDF có tuỳ chọn điền sẵn | Không có tuỳ chọn điền sẵn (form-answer BR-15, NEW-592) | NEW-592 (nay khớp) | Chưa |

