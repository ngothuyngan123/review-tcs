<!-- source: MCP LME TEST STUDIO task #560 — testcase_list lấy 15:23 + task_get_report lấy 15:34 ngày 2026-12-04; Sheet "Lme - Schedule 2026" tab "Fix bug all" đọc 2026-12-04. -->
# 14 — Sprint #45229: tổng hợp test trên staging, theo member

**Số liệu tới 15:34 ngày 04/12/2026. Chỉ tính 1.078 TC thuộc phạm vi staging, không gồm 342 TC chỉ chạy ở local.**

| Kết quả trên staging | Số TC | Tỷ lệ |
|---|---|---|
| Pass | 667 | 61,9% |
| Fail | 20 | 1,9% |
| Blocked | 1 | 0,1% |
| Member chọn skip | 87 | 8,1% |
| **Chưa có kết quả** | **303** | **28,1%** |
| — AI skip, chưa ai điền kết quả | 132 | 12,2% |
| — AI chưa chạy, chưa ai điền kết quả | 157 | 14,6% |
| — AI chạy lỗi giữa chừng, chưa ai điền kết quả | 14 | 1,3% |
| **Tổng** | **1078** | 100% |

Mỗi TC tính 1 lần theo kết quả pass / fail / blocked mới nhất, dù do AI hay member chạy.

## 1. Tổng hợp theo member

| Member | Tổng TC | Pass | Fail | Blocked | Member skip | **Chưa có kết quả** | AI skip | AI chưa chạy | AI lỗi |
|---|---|---|---|---|---|---|---|---|---|
| AnhPTN | 158 | 91 | 0 | 0 | 3 | **64** | 33 | 29 | 2 |
| PhapBT | 23 | 15 | 1 | 0 | 0 | **7** | 4 | 3 | 0 |
| CucDTK | 183 | 96 | 8 | 0 | 48 | **31** | 19 | 5 | 7 |
| LoanTT | 68 | 53 | 1 | 0 | 0 | **14** | 9 | 5 | 0 |
| HaoDTB | 155 | 136 | 4 | 0 | 9 | **6** | 3 | 3 | 0 |
| ThanhNTP | 97 | 45 | 4 | 0 | 2 | **46** | 10 | 36 | 0 |
| QuyenD | 121 | 73 | 0 | 1 | 19 | **28** | 18 | 8 | 2 |
| TrangNQ | 161 | 114 | 2 | 0 | 5 | **40** | 16 | 24 | 0 |
| NganNT | 68 | 14 | 0 | 0 | 1 | **53** | 9 | 43 | 1 |
| Chưa có người | 44 | 30 | 0 | 0 | 0 | **14** | 11 | 1 | 2 |
| **Tổng** | **1078** | 667 | 20 | 1 | 87 | **303** | 132 | 157 | 14 |

- **TC task con**: gán theo người test của ticket trong Sheet. Cột "Task con" ghi `T<n> #task con → #ticket gốc`.
- **TC hồi quy**: không gắn ticket nào, gán theo danh sách màn hình của từng member ở cột "Sub function 2" của Sheet.
- `(Reject)`: ticket đang để Reject trong Sheet.

## 2. TC fail (20) và blocked (1)

| Member | TC | Nội dung | Lỗi trên staging | Bug (trạng thái trên Studio) | Người chạy |
|---|---|---|---|---|---|
| PhapBT | NEW-357 | Đổi code MCP: code_verifier sai bị từ chối invalid_grant (400); thiếu code_verifier bị lỗ… | Thiếu `code_verifier` trả 404, mong đợi 422 | Chưa có bug | AI |
| CucDTK | NEW-106 | Màn 契約情報・領収書 sau khi viết lại query hiển thị đúng danh sách hợp đồng và số tiền hoá đơn t… | Ngày kết nối ở danh sách hợp đồng khác 契約詳細 | #47086 đang mở | AI (member pass trước đó) |
| CucDTK | NEW-584 | #45164 Sau revert — Form LIFF resize JPEG theo đúng hướng và tỷ lệ khi upload | TC đã sửa sau lượt fail, cần chạy lại | — | AI (member pass trước đó) |
| CucDTK | NEW-601 | Chat 1:1: 「メディア送信」 và mục 「画像」 của 「友だち情報」 đều từ chối cùng file SVG | TC đã sửa sau lượt fail, cần chạy lại | — | AI (member pass trước đó) |
| CucDTK | NEW-607 | File HTML đổi đuôi .csv bị từ chối khi import ở CSV管理, không tạo lịch sử | File HTML đổi đuôi .csv bị từ chối nhưng sai thông báo | Trùng #45450 | AI |
| CucDTK | NEW-751 | Giới thiệu điều kiện (intro_content) có định dạng ở trang chi tiết bot của affiliater: hi… | Trang bot của affiliater không hiện phần giới thiệu điều kiện | #47112 đang mở | AI (member pass trước đó) |
| CucDTK | NEW-1305 | #43559 — App LME trên iOS nhận push ASP khi affiliater đăng ký qua link công khai | Member báo fail, không ghi chi tiết | #47045 đang mở | cucdtk |
| CucDTK | NEW-1442 | #45164 Sau revert — CSV管理 nhận CSV hợp lệ lớn hơn 100 MB | CSV 100 MB: xem trước báo lỗi 504 sau gần 6 phút | #47208 đang mở | AI (member pass trước đó) |
| CucDTK | NEW-1474 | #47086 契約詳細: 「LINE公式アカウント接続日」 trùng ngày 「LOA接続日」 ở danh sách 契約情報・領収書 cho bot có ngày kế… | Ngày kết nối ở 契約詳細 khác ngày ở danh sách hợp đồng | Cùng lỗi #47086 đang mở | AI |
| LoanTT | NEW-515 | Tạo tag trùng tên bị chặn với thông báo đã dùng | TC đã sửa sau lượt fail, cần chạy lại | — | AI |
| HaoDTB | NEW-619 | #45151 sau revert: API landing giữ contract base và ghi nhận ba field chờ Q3 | Landing hợp lệ nhưng API trả `result=error`, không có danh sách friend | Cùng lỗi #47292 đang mở | AI |
| HaoDTB | NEW-620 | #45151 sau revert: lọc landing theo bot và giữ thông báo lỗi như base | Landing hợp lệ nhưng API trả `result=error`; thông báo khi không có admin khác bản gốc | #47292 đang mở | AI |
| HaoDTB | NEW-621 | #45151 sau revert: Affiliate giới hạn 30 request/phút/IP, request 31 trả JSON 429 | Chặn request thứ 31 đúng, nhưng request hợp lệ sau đó trả `result=error` | Cùng lỗi #47292 đang mở | AI |
| HaoDTB | NEW-1481 | #41783 — 情報一覧 tải, xuất CSV và xóa Check all với từ 30.000 friend có giá trị 友だち情報 | Dữ liệu lớn: màn loading quá lâu | #47140 đang mở | haodtb |
| ThanhNTP | NEW-85 | Event LIFF biên: danh sách ngày được tải lại sau khi ngày đang chọn không còn (admin xoá… | Admin xoá ngày đang chọn: màn khách treo ở chữ loading, không chọn được ngày khác | #46913 đang mở | AI |
| ThanhNTP | NEW-1060 | #41127: nâng gói スタンダード→プロ khi chờ chuyển khoản gia hạn (status_payment=4) phải khôi phục… | Nâng gói xong, khoản chuyển khoản gia hạn cũ trên UnivaPay chưa được huỷ | #47143 đang mở | thanhntp |
| ThanhNTP | NEW-1457 | #41698 Lesson: đặt có Text + Multi action, hủy chỉ Text | Huỷ lịch xong, preview vẫn hiện multi action của lần đặt | #47061 đang mở | thanhntp |
| ThanhNTP | NEW-1458 | #41698 Lesson: đặt có Text + Multi action, hủy chỉ Multi action | Huỷ lịch xong, preview vẫn hiện tin text của lần đặt | #47060 đang mở | thanhntp |
| QuyenD | NEW-1120 | #45154 T05-23: Event và calendar FE 4xx message + cache JS cũ Ctrl+F5 | **Blocked**: member ghi "không test được" | — | quyend |
| TrangNQ | NEW-1377 | #46382/#46366 Chat 1:1 (chat-v3): sửa hoặc xoá hồ sơ người gửi ngay trên màn đang mở hội… | Cuộn lên tải tin cũ: tin bị trùng và sai thứ tự | #47068 đang mở | AI (member pass trước đó) |
| TrangNQ | NEW-1446 | #44649 App LME — Reply tin do bot mặc định B0 gửi: khung trích dẫn hiển thị đúng tên/avat… | Member báo fail, không ghi chi tiết | #47029 đang mở | trangnq |

## 3. AI skip, chưa ai điền kết quả (132 TC)

### AnhPTN (33)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-95 | T1 #45231 → #44081 | [T1] Đăng nhập | Link đặt lại dạng cũ /change_password?token= chuyển sang màn đặt lại mới | Cần hộp thư test / mã 2FA / link trong mail |
| #38338 | T1 #45231 → #44081 | [T1] Đăng nhập | API mobile gửi link đặt lại mật khẩu: link mới mở màn đặt lại v3 | Cần tài khoản đăng ký bằng @msn.com |
| NEW-197 | T1 #45231 → #44098 | [T1] Đăng nhập | POST /confirm_password thiếu token ⇒ 422; token chuỗi sai ⇒ 410; mật khẩu không đổi | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-196 | T1 #45231 → #45150 | [T1] 2FA | Endpoint 2FA System Admin cũ không còn nhận id/email từ client | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-984 | T1 #45231 → #45150 | Xác thực 2 bước — bước 「２段階認証」 khi đăng nhập | #45357: đang chờ mã ở tab 1, tab 2 bị đưa về đăng nhập — nhập mã SAI vẫn báo sai, sau đó nhập mã đúng vẫn đăn… | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-985 | T1 #45231 → #45150 | Xác thực 2 bước — bước 「２段階認証」 khi đăng nhập | #45357 đối chứng: người ĐÃ đăng nhập bấm đăng xuất — phiên mất hẳn, không giữ lại bước chờ mã hay quyền truy… | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-96 | T1 #45231 → #45156 | [T1] Đăng nhập | Các màn đặt lại phiên bản cũ /reset_password và /reset_password_v2 cũng từ chối token đã dùng/không tồn tại | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-192 | T1 #45231 → #45156 | [T1] Đăng nhập | Gửi mã xác thực xoá tài khoản bằng id của người khác ⇒ mã chỉ tới email của người đang đăng nhập; chưa đăng n… | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-713 | T1 #45231 → #45156 | [T1] Đăng nhập | Mypage: đổi email bằng mã xác thực và đăng nhập bằng email mới | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-923 | T1 #45231 → #45156 | [T1] Đăng nhập | #45156 AUTH-C2: endpoint đổi email của マイページ — khách chưa đăng nhập hoặc người dùng A gửi userId của B kèm em… | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-929 | T1 #45231 → #45156 | [T1] Đăng nhập | #45156 D-8: đặt lại mật khẩu affiliater — link chỉ dùng một lần, link cũ mất hiệu lực khi phát link mới, toke… | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-1025 | T1 #45231 → #45156 | [T1] Đăng nhập | #45503 (bug 5337): POST /confirm_password với token dạng mảng/đối tượng (token[]=x, token[]=, token[a]=b) và… | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-1026 | T1 #45231 → #45156 | [T1] Đăng nhập | #45503 (bug 5337) rà ngang: GET /reset-password, /reset_password, /reset_password_v2 với token[]=x hiện màn l… | Cần đăng nhập tay qua reCAPTCHA |
| NEW-1027 | T1 #45231 → #45156 | [T1] Đăng nhập | #45503 đối chứng dương: token đặt lại hợp lệ lấy từ mail TEST vẫn đổi được mật khẩu sau bản sửa; dùng lại cùn… | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-140 | T1 #45231 → #45163 | [T1] Session/header | Cookie phiên trên HTTPS có Secure, HttpOnly và SameSite=Lax | Thiếu thời hạn cookie trước sprint để so sánh |
| NEW-200 | T1 #45231 → #45163 | [T1] Đăng nhập | POST /postReset không có CSRF token ⇒ 419, không gửi mail | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-201 | T1 #45231 → #45163 | [T1] Đăng nhập | POST /change_password (V1) cần CSRF và không đổi mật khẩu khi token đặt lại sai | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-1198 | T1 #45231 → #45163 | [T1] Đăng nhập | Ghi nhớ đăng nhập giữ hành vi sau thoát và mở lại trình duyệt | Cần mật khẩu web; phải tắt hẳn trình duyệt rồi mở lại |
| NEW-1199 | T1 #45231 → #45163 | [T1] Đăng nhập | Phiên và 2FA được duy trì khi request chuyển router | Cần hạ tầng nhiều router (load balancer) |
| #38339 | T1 #45231 → #45163 | [T1] Đăng nhập | POST /postReset (V1) có CSRF gửi mail đặt lại với link màn v3 | Cần tài khoản đăng ký bằng @outlook.com |
| NEW-146 | T1 #45231 → #45167 | [T1] Đăng nhập | Đăng nhập hộ từ màn 「当日決済」 và 「有効接続率（他社乗り換え）」 vẫn hoạt động | Chưa có dữ liệu tháng này của tài khoản test |
| NEW-408 | T1 #45231 → #45167 | [T1] Đăng nhập | Smoke System Admin: 2FA → Top → ユーザーリスト → đăng nhập hộ sang domain khác, hai phiên độc lập | Cần mật khẩu System Admin + mã 2FA |
| NEW-644 | T14 #45244 → #37956 | [T14] Đăng ký — Nguồn path_intro (#37956) | Cookie path_intro=inarticle3 được chấp nhận theo kết luận D-8 | Cần mã giới thiệu 招待コード + hộp thư test |
| NEW-431 | Hồi quy chung | Quyền & đổi bot trên màn gửi tin | Staff được cấp quyền bot test thao tác các màn gửi tin (gửi tin 1:1, lưu nháp broadcast, mở template, lưu tin… | Cần tài khoản staff |
| NEW-705 | Hồi quy chung | Đăng nhập / 2FA / Reset mật khẩu / Logout | Quên mật khẩu: nhận mail, đặt mật khẩu mới, đăng nhập bằng mật khẩu mới | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-706 | Hồi quy chung | Đăng nhập / 2FA / Reset mật khẩu / Logout | Sai mật khẩu 1 lần báo lỗi, nhập đúng ngay sau đó vẫn đăng nhập được | Cần đăng nhập tay qua reCAPTCHA |
| NEW-709 | Hồi quy chung | Cài đặt 2FA đăng nhập (ログイン時の2段階認証) | Bật 2FA: lưu ngay, ghi lịch sử, lần đăng nhập sau phải nhập mã gửi qua mail | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-710 | Hồi quy chung | Cài đặt 2FA đăng nhập (ログイン時の2段階認証) | Tắt 2FA: lịch sử ghi đúng, đăng nhập không còn hỏi mã, phân trang lịch sử 10 dòng | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-718 | Hồi quy chung | Chọn tài khoản LINE (アカウント一覧) / đổi bot | 「アカウント一覧」: đánh dấu yêu thích và sắp xếp lại bot, lưu và hủy | Bot nằm ngoài danh sách cấp cho AI |
| NEW-722 | Hồi quy chung | Quản lý nhân viên (スタッフ管理) | Mời staff: 3 bước phát hành URL mời và sao chép, danh sách hiện 「招待中」 | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-723 | Hồi quy chung | Quản lý nhân viên (スタッフ管理) | Staff mở URL mời, đăng nhập và 「承認する」 ⇒ thấy bot, chủ thấy staff trong danh sách | AI dừng giữa kịch bản, hẹn chạy lại |
| NEW-725 | Hồi quy chung | Quản lý nhân viên (スタッフ管理) | Xoá staff khỏi bot: biến khỏi danh sách, staff không còn thấy bot, bot khác giữ nguyên | Cần thêm tài khoản staff |
| NEW-726 | Hồi quy chung | Quản lý nhân viên (スタッフ管理) | Sắp xếp và lưu thứ tự staff; dòng chủ ở đầu như base | Cần thêm tài khoản staff |

### PhapBT (4)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-347 | T2 #45232 → #45157 (Reject) | MCP OAuth — màn ủy quyền & endpoint web (/mcp/oauth/*) | Luồng ủy quyền MCP đầy đủ trên trình duyệt: đăng nhập → màn quyền hiển thị đúng domain chuyển hướng → 「許可する」… | Cần đăng nhập tay qua reCAPTCHA |
| NEW-348 | T2 #45232 → #45157 (Reject) | MCP OAuth — màn ủy quyền & endpoint web (/mcp/oauth/*) | Đăng nhập MCP bằng tài khoản bật 2FA (F-100): như base, đúng mật khẩu vào thẳng màn quyền MCP, không gửi mã | Cần reCAPTCHA thật + hộp thư test |
| NEW-352 | T2 #45232 → #45157 (Reject) | MCP OAuth — màn ủy quyền & endpoint web (/mcp/oauth/*) | Đăng nhập MCP: sai mật khẩu báo lỗi chung; tài khoản chưa kích hoạt không được đăng nhập mà chuyển sang màn k… | Cần đăng nhập tay qua reCAPTCHA |
| NEW-364 | T2 #45232 → #45157 (Reject) | MCP server — gọi tool bằng token OAuth (backend-mcp-line) | Đổi mật khẩu ở マイページ: access token + refresh token MCP cũ vẫn dùng được (chỉ đặt lại mật khẩu mới thu hồi) | AI không đăng nhập được MCP (reCAPTCHA) |

### CucDTK (19)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-611 | T5 #45235 | テンプレート V2 – media ảnh/video/âm thanh (hồi quy) | Upload ảnh, video, âm thanh ở テンプレート V2 vẫn lưu và gửi thử được | Cần thao tác trên app LINE thật |
| NEW-612 | T5 #45235 | メディア – upload ảnh/video/âm thanh/PDF (hồi quy) | Upload ảnh, video, âm thanh, PDF ở màn メディア vẫn hoạt động như trước (màn không đi qua service upload chung) | Chưa đối chiếu được tin gửi thật sang LINE |
| NEW-1404 | T11 #45241 | ASP管理 — tab 「共通設定」 (/admin/affiliate-management) | #46509 ASP管理 「共通設定」: chủ ASP chưa từng có cài đặt chung bấm 「保存」 ngay lần đầu (không tải lại màn) ⇒ lưu được,… | Cần tài khoản chưa từng mở 共通設定 |
| NEW-756 | T11 #45241 → #43559 | [T11] ASP — Thông báo đăng ký affiliater (#43559) | Có affiliater mới qua link công khai: đúng 1 thông báo 「ASP管理」 「[アフィリエイター新規登録] <tên>」 cho 1 bot bật ASP của c… | Cần 3 bot cùng chủ |
| NEW-956 | T11 #45241 → #43559 | [T11] ASP — Thông báo đăng ký affiliater (#43559) | #43559: Chủ ASP không còn bot nào bật ASP — affiliater đăng ký qua link vẫn thành công, không tạo thông báo b… | Cần chủ tài khoản không có bot ASP |
| NEW-1306 | T11 #45241 → #43559 | App LME trên Android — Push notification ASP管理 | #43559 — App LME trên Android nhận push ASP khi affiliater đăng ký qua link công khai | Cần app LME trên điện thoại |
| NEW-757 | T11 #45241 → #44673 (Reject) | ASP管理 — 成約状況 (danh sách kết quả, CSV) | Kết quả affiliate từ đặt lịch カレンダー予約/イベント予約: 成約状況 và CSV hiển thị 報酬条件 đúng loại | Cần thao tác trên app LINE thật |
| NEW-157 | T20 #45250 → #41309 | Form V3 — trang khách nộp form | Form V3: khách nộp form khi LINE đóng kết nối lúc push (không có response) ⇒ request kết thúc ngay khi stub đ… | Phải chạy ở local (giả lập phản hồi LINE) |
| NEW-707 | T20 #45250 → #41625 | [T20] Đăng ký — Hồi quy luồng đầy đủ (#41625) | Đăng ký user mới từ nhập email đến đăng nhập lần đầu | Cần mã giới thiệu 招待コード + hộp thư test |
| NEW-531 | Hồi quy chung | URL分析 (/basic/url) | User test bấm URL trong tin LINE: 総クリック数 và danh sách bạn ở 詳細確認 tăng | Cần thao tác trên app LINE thật |
| NEW-550 | Hồi quy chung | エルメ紹介プログラム | Đăng ký/cập nhật 紹介者情報 (エルメ紹介者 情報登録) lưu đúng và mở lại có dữ liệu | Tài khoản chưa được bật chương trình 継続報酬 |
| NEW-551 | Hồi quy chung | エルメ紹介プログラム | エルメ紹介プログラム（継続報酬用）: 3 tab, lọc tháng, sắp xếp và tìm kiếm | Tài khoản chưa được bật chương trình 継続報酬 |
| NEW-552 | Hồi quy chung | エルメ紹介プログラム | エルメ紹介プログラム (一般): 2 tab, 全期間, 報酬発生者のみ表示 và CSV chạy đúng | Modal đồng ý điều khoản đang che màn |
| NEW-554 | Hồi quy chung | ASP管理 / trang affiliater | Đăng ký affiliater mới (アフィリエイター新規登録) và sửa 基本情報 được lưu | Cần bot gói Pro có ASP |
| NEW-555 | Hồi quy chung | ASP管理 / trang affiliater | Thêm 成果報酬案件 ở 報酬条件 cho 1 LOA và mở lại đúng điều kiện | Cần bot gói Pro có ASP |
| NEW-556 | Hồi quy chung | ASP管理 / trang affiliater | Affiliater đăng nhập trang ASP xem được trang chủ, chi tiết LOA và báo cáo thưởng | Cần tài khoản affiliater |
| NEW-624 | Hồi quy chung | クロス分析 | Tạo クロス分析 trục タグ với 分析項目 và xem bảng kết quả khớp dữ liệu bạn bè | AI dừng giữa kịch bản, hẹn chạy lại |
| NEW-625 | Hồi quy chung | クロス分析 | Bấm ô số trong bảng クロス分析 mở đúng danh sách bạn và xuất CSV khớp bảng | AI dừng giữa kịch bản, hẹn chạy lại |
| NEW-626 | Hồi quy chung | クロス分析 | Sao chép cấu hình クロス分析 ở danh sách | AI dừng giữa kịch bản, hẹn chạy lại |

### LoanTT (9)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-178 | T6 #45236 → #43558 (Reject) | Form trả lời – Màn chỉnh sửa form (フォーム編集) | Form có tên, tiêu đề, trợ giúp, CSS và câu trả lời chứa emoji: lưu không 500; cột utf8mb4/JSON giữ emoji, cột… | Cần mở trang khách trong app LINE |
| NEW-181 | T6 #45236 → #43558 (Reject) | メディア PDF, tên tài khoản và tìm kiếm 友だちリスト | Tên PDF ở メディア, tên tài khoản và từ khoá tìm kiếm 友だちリスト có emoji không còn lỗi 500 | Màn メディア đã gỡ khỏi web, cần sửa TC |
| NEW-1298 | T6 #45236 → #45155 | Form trả lời – Trang 回答状況 của bạn bè | #46209 「回答状況」 và lịch sử trả lời: tệp không phải ảnh hiện tên tệp gốc dạng chữ trên nút 「ダウンロード」; câu trả lời… | Cần mở trang khách trong app LINE |
| NEW-203 | T18 #45248 → #41711 | Gửi hàng loạt — bộ lọc (一斉配信) | Đếm 「再計算」 với điều kiện 「◯日目まで送信済み」 ở nhóm AND khớp danh sách 友だちリスト | Chưa có friend nào vào kịch bản từ 2 ngày trở lên |
| NEW-204 | T18 #45248 → #41711 | Gửi hàng loạt — bộ lọc (一斉配信) | Điều kiện 「◯日目まで送信済み」 ở nhóm OR kết hợp tag và 友だち情報 cho số đếm bằng hợp các tập | Chưa có friend nào vào kịch bản từ 2 ngày trở lên |
| NEW-207 | Hồi quy chung | Gửi hàng loạt (メッセージ配信) | Gửi broadcast ngay tới đối tượng lọc chỉ gồm user test — chuyển sang 「配信履歴」, user test nhận đủ tin, friend kh… | Cần thao tác trên app LINE thật |
| NEW-211 | Hồi quy chung | Gửi hàng loạt (メッセージ配信) | Broadcast đã hẹn giờ: còn hơn 5 phút thì sửa được, còn dưới 5 phút thì bị chặn với 「配信日時5分前から配信内容の編集はできません。」 | Cần thao tác trên app LINE thật |
| NEW-518 | Hồi quy chung | フォーム作成 (/basic/form-answer) | 「共通デザイン設定」 và 「各種設定」 lưu được, 「プレビュー」 hiển thị đúng màu, đếm ngược và khoá nút gửi | AI dừng giữa kịch bản, hẹn chạy lại |
| NEW-522 | Hồi quy chung | Form công khai cho khách (form-render-v3) | Khách mở form qua đường LIFF khi không có phiên admin, điền và gửi; admin thấy câu trả lời, tag, 友だち情報 | Cần thao tác trên app LINE thật |

### HaoDTB (3)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-1402 | T19 #45249 → #41710 | System Admin → Old menu → 日次売上 (/admin/management_daily_sal… | 日次売上｜Đối chiếu 27 chỉ số ở ba bảng tổng hợp đầu màn hình | Chưa có số liệu chuẩn để đối chiếu 27 chỉ số |
| NEW-1422 | Hồi quy chung | 友だちリスト (/basic/friendlist) | #46521 友だちリスト: friend đã ẩn (非表示) VẪN có trong kết quả 「絞込み」, sau 「条件クリア」 và ở các thao tác chọn tất cả (一括アク… | Cần bot có đúng 5 friend (3 hiện, 2 ẩn) |
| NEW-1431 | Hồi quy chung | 友だちリスト (/basic/friendlist) | #46521 F-84: 友だちリスト giữ friend ẩn ở mọi lối vào — mở từ màn khác (số khớp màn nguồn, thao tác hàng loạt đúng… | AI dừng giữa kịch bản, hẹn chạy lại |

### ThanhNTP (10)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-885 | T10 #45240 → #43567 | Event LIFF — trang đặt sự kiện (booking_event_day) | #43567 Event trả phí: mở form thẻ rồi quay lại khi dữ liệu không đổi, không F5 — tiếp tục đặt được | Cần thanh toán test + iPhone mở trong LINE |
| NEW-219 | Hồi quy chung | Kịch bản (ステップ配信) | 「一括テスト送信」 các bước của kịch bản tới user test — LINE nhận đủ tin theo thứ tự bước | Cần thao tác trên app LINE thật |
| NEW-220 | Hồi quy chung | Kịch bản (ステップ配信) | Bắt đầu kịch bản cho user test từ 1:1チャット — tin 「ステップ開始直後」 tới ngay, user test được đếm ở 「購読中の友だち」 | Cần thao tác trên app LINE thật |
| NEW-309 | Hồi quy chung | イベント予約 | Khách (user test) đặt chỗ sự kiện qua trang khách, admin thấy trong 参加者 | Cần thao tác trên app LINE thật |
| NEW-311 | Hồi quy chung | イベント予約 | Admin 手動登録 người tham gia và duyệt yêu cầu ở sự kiện リクエスト制 | Bot staging chưa có user test |
| NEW-396 | Hồi quy chung | 商品販売 (quản trị) | Sao chép và xoá sản phẩm ở 商品一覧 | Bot chưa liên kết cổng thanh toán test |
| NEW-397 | Hồi quy chung | 商品販売 (quản trị) | Lọc 販売履歴 theo khoảng ngày + từ khoá và xuất 「CSV書出し」 khớp danh sách | Chưa có đơn hàng test trong 30 ngày |
| NEW-399 | Hồi quy chung | 商品販売 (quản trị) | Lưu 「事業者・特商法設定」 ở 各種設定 và hiển thị trên trang 特定商取引法に基づく表記 của khách | Bot staging chưa có user test |
| NEW-401 | Hồi quy chung | 商品販売 (trang khách LIFF) | Sản phẩm 非公開 hoặc đã xoá: trang khách báo không mua được, đúng câu từng trường hợp | Bot chưa liên kết cổng thanh toán test |
| NEW-547 | Hồi quy chung | 契約情報・解約 / 契約詳細 / 領収書 | Kéo-thả sắp xếp hợp đồng ở 契約情報・解約 được giữ sau khi tải lại | Danh sách có hợp đồng của bot khác, AI không lưu thứ tự |

### QuyenD (18)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-163 | Hồi quy chung | サロン・面談予約 (quản trị) | Tạo mới lịch salon loại スタッフタイプ qua luồng 基本情報の入力 và mở lại đúng dữ liệu | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-164 | Hồi quy chung | サロン・面談予約 (quản trị) | Sửa 管理名 và sắp xếp lại lịch salon (並び替え) được giữ sau khi tải lại | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-165 | Hồi quy chung | サロン・面談予約 (quản trị) | Admin thêm đặt lịch thủ công (予約追加) cho user test hiển thị đúng ở 本日／新着の予約 và 予約カレンダー | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-166 | Hồi quy chung | サロン・面談予約 (quản trị) | Admin huỷ đặt lịch salon từ chi tiết booking và khung giờ trống lại trên trang đặt lịch | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-167 | Hồi quy chung | サロン・面談予約 (quản trị) | Admin duyệt yêu cầu đặt lịch (リクエスト) do khách gửi, booking chuyển sang 予約確定 | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-168 | Hồi quy chung | サロン・面談予約 (quản trị) | Tạo, sửa, sao chép và xoá コース/スタッフ của lịch salon phản ánh đúng sau khi tải lại | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-169 | Hồi quy chung | サロン・面談予約 (quản trị) | Lưu cài đặt 予約設定 (前後の空き時間, 店舗とスタッフの受付上限, tin nhắn đặt/huỷ) giữ nguyên sau khi tải lại | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-170 | Hồi quy chung | サロン・面談予約 (quản trị) | Xoá lịch salon bằng mã xác thực gửi qua email | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-242 | Hồi quy chung | サロン・面談予約 (trang khách LIFF) | Khách huỷ đặt lịch salon từ 予約履歴 trên trang khách, admin thấy trạng thái huỷ | Cần thao tác trên app LINE thật |
| NEW-244 | Hồi quy chung | サロン・面談予約 (trang khách LIFF) | Lịch salon bật thanh toán (テスト環境): khách đi tới bước nhập thẻ và dừng trước khi thanh toán | Bot chưa liên kết cổng thanh toán test |
| NEW-245 | Hồi quy chung | サロン・面談予約 (trang khách LIFF) | Lịch salon đang tắt (無効) không cho khách đặt lịch | Bot staging chưa có user test |
| NEW-246 | Hồi quy chung | レッスン予約 | Tạo lịch レッスン予約 mới kèm khoá học đầu tiên và mở lại đúng | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-247 | Hồi quy chung | レッスン予約 | Thêm 受付枠 lặp theo thứ trong 2 tuần hiển thị đúng trên 予約カレンダー và trang khách | Bot staging đã đủ 10 lịch salon, không tạo thêm được |
| NEW-248 | Hồi quy chung | レッスン予約 | Khách (user test) đặt bài học qua trang khách, 残り giảm và admin thấy 予約確定 | Cần thao tác trên app LINE thật |
| NEW-250 | Hồi quy chung | レッスン予約 | Admin thêm đặt lịch thủ công (予約追加) cho bài học và lọc 予約一覧 thấy đúng booking | Bot staging chưa có user test |
| NEW-524 | Hồi quy chung | QRコードアクション (/basic/landing) | Mở 「QRコードアクション」: bảng 13 cột, tìm theo 管理名, lọc 「全件表示」 | AI dừng giữa kịch bản, hẹn chạy lại |
| NEW-527 | Hồi quy chung | QRコードアクション (/basic/landing) | User test quét QR/mở link QR action từ LINE: số liệu và 「データ詳細」 cập nhật, action chạy | Cần thao tác trên app LINE thật |
| NEW-533 | Hồi quy chung | コンバージョン (/basic/conversion) | Tạo コンバージョン với tên có dấu ngoặc kép, đặt action, xem 「コード表示」 | AI dừng giữa kịch bản, hẹn chạy lại |

### TrangNQ (16)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-864 | T12 #45242 → #45169 | Thêm / sửa / thay LINE OA (bot) | #45169 XSS-M4: tên LINE公式アカウント chứa thẻ HTML đánh dấu hiển thị dạng chữ ở bước xác nhận của luồng thêm bot (b… | Cần LINE OA chưa kết nối, tên có chứa thẻ HTML |
| NEW-1008 | T12 #45242 → #45169 | Template (テンプレート) | Template: mở lại nút/carousel đã lưu với action chọn thư mục, kịch bản, tag, リマインド — ô chọn hiển thị đúng giá… | AI dừng giữa kịch bản, hẹn chạy lại |
| NEW-1022 | T13 #45243 | Chat 1:1 (/basic/chat-v3) | Chat-v3: ẩn hội thoại nhóm, tìm trong danh sách đã ẩn và 再表示 được; trạng thái đồng nhất với グループチャット | Bot test chưa có nhóm LINE |
| NEW-1043 | T13 #45243 | Chat 1:1 hiện hành (/basic/chat-v3) | Chat 1:1 hiện hành: mở trực tiếp friend_id đúng quyền, xử lý ID không hợp lệ và hội thoại đã ẩn; xác nhận dan… | Bot test chưa có nhóm LINE |
| NEW-1372 | T13 #45243 → #33315 | App LME — Chat 1:1 (iOS/Android) | #33315 App LME: lịch sử xen kẽ text riêng dạng template cũ và text có nguồn sau fix hiển thị đúng | Cần app LME trên điện thoại |
| NEW-1381 | T13 #45243 → #44649 | Chat 1:1 (/basic/chat-v3) | #46491 Chat 1:1 (chat-v3): đang trích dẫn một tin rồi gửi chữ kèm ảnh/tệp ⇒ tin chữ đi kèm giữ khối trích dẫn… | Cần thao tác trên app LINE thật |
| NEW-112 | Hồi quy chung | Chat 1:1 (1:1チャット) | Gửi ảnh JPG và file PDF qua 「メディア送信」 ở 1:1チャット — hiển thị thumbnail/tên file, xem/tải được và user test nhận… | AI dừng giữa kịch bản, hẹn chạy lại |
| NEW-114 | Hồi quy chung | Chat 1:1 (1:1チャット) | Đặt lịch gửi 「送信予約」 trong 1:1チャット rồi huỷ — user test hiện ở bộ lọc 「送信予約中の友だち」 và biến mất sau khi huỷ | Cần thao tác trên app LINE thật |
| NEW-116 | Hồi quy chung | Chat 1:1 (1:1チャット) | Gán rồi dừng rich menu riêng cho user test từ 1:1チャット — app LINE đổi menu tương ứng | Cần thao tác trên app LINE thật |
| NEW-117 | Hồi quy chung | Chat 1:1 (1:1チャット) | Gửi tin tới user test đang chặn bot bị từ chối với thông báo chặn; bỏ chặn thì gửi lại được | Cần thao tác trên app LINE thật |
| NEW-119 | Hồi quy chung | Cài đặt chat (チャット設定) | Bật xem trước khi gửi ở チャット設定: gửi text ở 1:1チャット hiện modal xem trước rồi mới gửi; tắt lại thì gửi thẳng | Cần thao tác trên app LINE thật |
| NEW-122 | Hồi quy chung | Quản lý chat (チャット管理) | Ô trả lời nhanh ở チャット管理: để trống bị chặn, 5000 ký tự gửi được, 5001 ký tự bị chặn | Cần thao tác trên app LINE thật |
| NEW-213 | Hồi quy chung | Template (テンプレート) | Tạo template ảnh bằng editor V2 (chọn file từ máy) — lưu, mở lại đúng ảnh và 「プレビュー・テスト」 tới user test | Cần thao tác trên app LINE thật |
| NEW-214 | Hồi quy chung | Template (テンプレート) | Tạo template 「パネル・ボタン」 có nút mở URL, nhãn chứa ký tự đặc biệt — xem trước và tin trên LINE hiển thị đúng nhã… | Cần thao tác trên app LINE thật |
| NEW-331 | Hồi quy chung | Trả lời tự động (自動応答) | Quy tắc đang tắt 「稼働状況」 hoặc ngoài khung giờ 「スケジュール」 thì không trả lời khi user test gửi từ khoá | Cần thao tác trên app LINE thật |
| NEW-739 | Hồi quy chung | Lỗi gửi tin (配信エラー) | 「配信エラー」: xoá 1 lỗi chưa xác nhận, số đếm giảm | Chưa có tin lỗi gửi để xoá |

### NganNT (9)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-663 | T3 #45233 → #45153 | Trang/endpoint public phía LINE user (LIFF, form, affiliate… | Khách hàng huỷ đơn định kỳ từ trang LIFF (chưa đăng nhập quản trị) vẫn huỷ được | Chưa có hợp đồng 継続商品 đang chạy |
| NEW-670 | T3 #45233 → #45153 | 販売管理 — 商品一覧 / 注文編集 / 注文履歴詳細 | Sales: 「商品一覧」 tải danh sách, 「注文編集」 lưu và huỷ đơn, 「注文履歴詳細」 (v2) huỷ đơn — chạy bình thường khi đã đăng nhập | Bot chưa liên kết cổng thanh toán test |
| NEW-673 | T3 #45233 → #45153 | アカウント設定 (/admin/setting) — đổi email bằng mã & mã xoá tài k… | Mã xác thực xoá tài khoản từ nút 「エルメアカウント削除へ進む」 ở マイページ: gửi mã và nhập mã sai hiển thị lỗi đúng (route send… | Cần tài khoản không còn bot nào |
| NEW-674 | T3 #45233 → #45153 | QRコードアクション / URL分析 (nhóm /basic) | Nhóm /basic sau khi thêm check_login: tạo QR landing mới, sửa và xem chi tiết click URL vẫn chạy với chủ bot | AI không lấy được link rút gọn từ chat |
| NEW-1319 | T3 #45233 → #45153 | [T4] Phân quyền bot — staff bị thu hồi quyền | #46269 Các đường khác dẫn tới phiên không bot (chủ xoá bot cuối cùng, tài khoản chưa có bot chấp nhận lời mời… | Cần hộp thư test / mã 2FA / link trong mail |
| NEW-975 | T3 #45233 → #45161 | Chat 1:1 (1:1チャット) | #45161 AC-C7 hồi quy chiều dương: sau khi siết khoá API nội bộ, tin user test gửi hiện ngay ở 1:1チャット, ảnh xe… | Cần thao tác trên app LINE thật |
| NEW-1415 | T15 #45245 → #41717 | Salon booking サロン予約 (trang khách): khách đang mở trang đặt… | Khách mở trang đặt lịch trước release (JS bản cũ) rồi thao tác tiếp sau release: không lỗi 422, đặt được lịch | Phải mở trang trước lúc release |
| NEW-698 | T15 #45245 → #41718 | Danh sách bạn bè đã chặn (/basic/friendlist/block) | Bạn bè tự chặn bot (app LINE) có đơn salon: hiện ở 「ブロックされた友だち」, xoá bằng nút 「削除」 đúng người, không lỗi | Cần user test đang chặn bot |
| NEW-770 | T15 #45245 → #42266 | Đặt lại mật khẩu (/reset_password → link trong mail) | Đặt lại mật khẩu ⇒ thu hồi mọi refresh token MCP của user đó (mọi client); refresh token của user khác vẫn dù… | Cần hộp thư test / mã 2FA / link trong mail |

### Chưa có người (11)

| TC | Task con | Màn hình | Nội dung | Vì sao AI skip |
|---|---|---|---|---|
| NEW-316 | Hồi quy chung | カレンダー予約 (đời cũ) | カレンダー予約 cũ: quản trị khoá, URL lịch sử không kích hoạt tính năng đã bỏ | Màn カレンダー予約 cũ, đã đề nghị xoá TC (file 11) |
| NEW-333 | Hồi quy chung | Rich menu (リッチメニュー) | 「表示・停止する」 hiển thị rich menu cho tất cả friend ngay — user test thấy menu, bấm vùng chạy đúng action; sau đó… | Cần thao tác trên app LINE thật |
| NEW-406 | Hồi quy chung | Smoke toàn hệ thống | Smoke chủ tài khoản: đăng nhập → chọn bot → mở 7 màn chính → đăng xuất, không có trang lỗi | Cần mật khẩu web để đăng nhập tay |
| NEW-414 | Hồi quy chung | Smoke toàn hệ thống | Sau release, F5 thường (không hard-reload) vẫn tải bản JS/CSS mới ở các màn có file đổi | Cần deploy thật + trình duyệt còn cache cũ |
| NEW-424 | Hồi quy chung | Cài đặt kết bạn (友だち追加設定) | 「ブロック解除友だち用」: user test chặn rồi bỏ chặn bot thì nhận tin chào thay đúng LINE名 và được gắn tag | Cần thao tác trên app LINE thật |
| NEW-732 | Hồi quy chung | Header quản trị | Popover 「友だち追加情報」: sao chép, cập nhật thông tin, tải QR | AI không điều khiển được hộp thoại lưu file QR |
| NEW-745 | Hồi quy chung | System Admin | 「LOA情報」: lọc theo kỳ và đổi 業種 hàng loạt | Bot nằm ngoài danh sách cấp cho AI |
| NEW-746 | Hồi quy chung | System Admin | 「お知らせ」: đăng, sửa, xoá thông báo hệ thống và user thấy/không thấy ở header | Cấu hình áp dụng toàn hệ thống, AI không lưu thử |
| NEW-747 | Hồi quy chung | System Admin | 「ポップアップ設定」: lưu tiêu đề, nội dung, link, thời điểm bắt đầu và mở lại đúng | Cấu hình áp dụng toàn hệ thống, AI không lưu thử |
| NEW-748 | Hồi quy chung | System Admin | 機能紹介設定: lưu và mở lại nội dung; login-v2 không có khối giới thiệu | Cấu hình áp dụng toàn hệ thống, AI không lưu thử |
| NEW-1378 | Hồi quy chung | script dùng chung (lme-toast / datepicker) nhiều màn | #6294 Các màn bỏ nạp trùng lme-toast.js và màn スタッフ管理（アクセス履歴） nạp datepicker-ja sau jQuery UI: mở và lưu ở từ… | Cần LINE OA chưa liên kết |

## 4. AI chưa chạy lượt nào, chưa ai điền kết quả (157 TC)

### AnhPTN (29)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-814 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Trả lời tự động (自動応答): đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot vẫn chạy đúng |
| NEW-815 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Ảnh rich menu (画像リッチメニュー): đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot vẫn chạy đúng |
| NEW-816 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Rich menu (リッチメニュー): đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot vẫn chạy đúng |
| NEW-817 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Quản lý tag (タグ管理): đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot vẫn chạy đúng |
| NEW-818 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Quản lý thông tin friend (友だち情報管理): đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot vẫn chạy đ… |
| NEW-819 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Conversion (コンバージョン): đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot vẫn chạy đúng |
| NEW-820 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Lịch chạy action (action schedule): đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot vẫn chạy đ… |
| NEW-821 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Template (テンプレート): đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot vẫn chạy đúng |
| NEW-823 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Ảnh rich menu (画像リッチメニュー): gửi id thư mục/item của bot khác vào thao tác đổi tên/chuyển/sắp xếp — dữ liệu bot… |
| NEW-824 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Rich menu (リッチメニュー): gửi id thư mục/item của bot khác vào thao tác đổi tên/chuyển/sắp xếp — dữ liệu bot khác… |
| NEW-825 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Quản lý tag (タグ管理): gửi id thư mục/item của bot khác vào thao tác đổi tên/chuyển/sắp xếp — dữ liệu bot khác g… |
| NEW-826 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Quản lý thông tin friend (友だち情報管理): gửi id thư mục/item của bot khác vào thao tác đổi tên/chuyển/sắp xếp — dữ… |
| NEW-827 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Conversion (コンバージョン): gửi id thư mục/item của bot khác vào thao tác đổi tên/chuyển/sắp xếp — dữ liệu bot khác… |
| NEW-828 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Lịch chạy action (action schedule): gửi id thư mục/item của bot khác vào thao tác đổi tên/chuyển/sắp xếp — dữ… |
| NEW-830 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Đổi tên/sắp xếp thư mục không ghi đè thư mục của MÀN KHÁC trong cùng bot |
| NEW-831 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Tạo thư mục mới rồi sắp xếp ngay — không lỗi, thứ tự đúng (các màn đã sửa trong commit) |
| NEW-832 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | 友だち情報管理 và lịch chạy action: tạo thư mục mới rồi sắp xếp ngay — không lỗi 'Undefined offset', thứ tự đúng |
| NEW-833 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | Sắp xếp với danh sách vị trí thiếu phần tử — server không lỗi, tự cấp vị trí kế tiếp |
| NEW-846 | T4 #45234 → #40979 | [T4] Thư mục (category) 8 màn danh sách | #45358 (biến thể NEW-814): ở 「自動応答」 mở menu thư mục 「フォルダ名変更」 rồi mới 「並べ替え」 item — thứ tự lưu đúng, mỗi item… |
| NEW-986 | T4 #45234 → #40979 | Thư mục (category) 8 màn danh sách | #45358: 自動応答 sắp xếp item ở 「未分類」 sau khi mở menu thư mục — tải lại đúng thứ tự, mỗi item một vị trí |
| NEW-988 | T4 #45234 → #40979 | Thư mục (category) 8 màn danh sách | #45358 đối chứng: sắp xếp ở các màn thư mục khác (タグ管理, テンプレート) không bị ảnh hưởng bởi bản sửa 自動応答 |
| NEW-810 | T4 #45234 → #45162 | [T4] Chat nhóm / memo / media — ràng chủ sở hữu | #45162 API nhóm legacy: đổi tên/đọc thành viên khác bot bị từ chối; leave_room kiểm riêng phạm vi |
| NEW-811 | T4 #45234 → #45162 | [T4] Memo — API legacy /admin/save_memo | #45162 API legacy /admin/save_memo: ID friend hoặc hội thoại bot khác không sửa được memo |
| NEW-812 | T4 #45234 → #45162 | [T4] Media — API đổi thumbnail | #45162 API đổi thumbnail: chủ/staff hợp lệ cùng bot được phép, người ngoài bot không sửa được |
| NEW-813 | T4 #45234 → #45162 | [T4] Chat nhóm / memo / media — ràng chủ sở hữu | #45162 Hồi quy UI hiện hành: staff bị thu hồi quyền không lưu được tên hiển thị nhóm ở Chat 1:1 |
| NEW-308 | T14 #45244 → #43554 | API kiểm tra kết bạn bước QR (POST /admin/step2-check-frien… | Gọi trực tiếp API kiểm tra kết bạn với bot không tồn tại / rỗng / sai kiểu ⇒ 404 bot_not_found sạch; bot tạm… |
| NEW-661 | T14 #45244 → #45230 | public/.htaccess — chặn thư mục rác | public/.htaccess trả 403 cho đường dẫn rác /root/, /Users/, /https: (Apache) và không ảnh hưởng tài nguyên th… |
| NEW-1207 | T14 #45244 → #45230 | [T21] Kiểm tra triển khai | #45230 B10: xác nhận sau deploy không còn cron compress log trùng |
| NEW-1208 | T14 #45244 → #45230 | [T21] Kiểm tra triển khai | #45230 B11: kiểm thư mục rác cũ sau deploy và dữ liệu hợp lệ còn nguyên |

### PhapBT (3)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-970 | T2 #45232 → #45152 | API mobile — đăng nhập & xác thực JWT (/api/mobile/*) | #45152 AC-M1: staff chưa chấp nhận hoặc đã từ chối lời mời gọi API app theo bot bị từ chối; staff đã chấp nhậ… |
| NEW-361 | T2 #45232 → #45157 (Reject) | MCP OAuth — API token/refresh/register (/api/mcp/oauth/*) | Đăng ký client MCP động: tạo client id dạng UUID; giới hạn số redirect_uri, định dạng URL và tần suất đăng ký |
| NEW-1486 | Hồi quy chung | MCP OAuth — API token/refresh/register (/api/mcp/oauth/*) | #47172 MCP OAuth — gọi đổi code, làm mới token và đăng ký client khi THIẾU trường bắt buộc ⇒ 422 kèm lỗi theo… |

### CucDTK (5)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-1488 | T11 #45241 → #43559 | [T11] ASP — Thông báo đăng ký affiliater (#43559) | Thông báo 「[アフィリエイター新規登録]」 khi đăng ký affiliater qua link công khai của chủ A trên trình duyệt đang đăng nhậ… |
| NEW-1489 | T11 #45241 → #43559 | [T11] ASP — Thông báo đăng ký affiliater (#43559) | Thông báo 「[アフィリエイター新規登録]」 khi chủ A đang đăng nhập và chọn bot ASP A2 (không phải bot id nhỏ nhất) rồi đăng… |
| NEW-1490 | T11 #45241 → #43559 | [T11] ASP — Thông báo đăng ký affiliater (#43559) | Thông báo 「[アフィリエイター新規登録]」 khi trình duyệt còn giữ phiên chọn bot A3 nhưng A3 đã bị xoá ở trình duyệt khác ⇒… |
| NEW-1479 | T11 #45241 → #45165 | Cổng affiliater — trang 「利用規約」 và trang TOP/chi tiết (/v2/a… | #47112 Cổng affiliater: 「紹介文」 của điều kiện 友だち追加 ở trang chi tiết bot và trang 「詳細を見る」 — {{ }} hiện nguyên v… |
| NEW-1480 | T11 #45241 → #45165 | Cổng affiliater — trang 「利用規約」 và trang TOP/chi tiết (/v2/a… | #47112 Cổng affiliater: khung 「紹介文」 điều kiện 友だち追加 ở trang chi tiết bot theo 「受付状況」 (停止中 ⇒ không hiện), theo… |

### LoanTT (5)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-1266 | T6 #45236 | Quản lý nhân viên (スタッフ管理) | #634 S-7: 「スタッフ追加」 và 「スタッフ情報編集」 với 「スタッフ名」 có emoji — lưu không lỗi, danh sách và header của staff hiện đún… |
| NEW-1269 | T6 #45236 | [#45236] API đăng ký app — Emoji (/api/mobile/register) | #634 S-7: API đăng ký app (POST /api/mobile/register) với username/company_name có emoji — không 500, biên 50… |
| NEW-180 | T6 #45236 → #43558 (Reject) | API mở form công khai theo URL (/basic/form-answer/form-ren… | URL form chứa emoji ở mã form trả trang không tìm thấy, không lỗi 500 |
| NEW-288 | T6 #45236 → #45155 | API trang 回答状況 (/basic/my-page/form-answer/{id}/{form_id}) | Tham số id/form_id sai dạng ở URL 回答状況 bị từ chối; không lỗi SQL, không lộ dữ liệu |
| NEW-289 | T6 #45236 → #45155 | API trang 回答状況 (/basic/my-page/form-answer/{id}/{form_id}) | 回答状況 của bạn bè thuộc bot khác trả 404 như id không tồn tại (#42420) — không lộ câu trả lời của bot khác; đối… |

### HaoDTB (3)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-321 | T19 #45249 → #41505 | Phân tích chéo — trang kết quả 「分析リスト」 (/basic/cross-analys… | Danh sách 「更新履歴」 sau poll: đúng 7 ngày gần nhất, mỗi ngày lấy lần lưu muộn nhất, biên 00:00:00 và 23:59:59 |
| NEW-561 | T19 #45249 → #41710 | System Admin → Old menu → 日次売上 (/admin/management_daily_sal… | 日次売上｜スタンダード・プロ: đối chiếu dữ liệu theo ngày, gói và kỳ thanh toán |
| NEW-563 | T19 #45249 → #41710 | System Admin → Old menu → 日次売上 (/admin/management_daily_sal… | 日次売上｜スタンダード・プロ: kiểm tra số đếm 解約 tại ranh giới tháng |

### ThanhNTP (36)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-1462 | T8 #45238 → #45158 |  | #45158 sau revert — Tạo affiliater hợp lệ không bị giới hạn 10 lần/phút |
| NEW-1463 | T8 #45238 → #45158 |  | #45158 sau revert — Lưu ASP設定 khi tài khoản có LINE bot tạm |
| NEW-1464 | T8 #45238 → #45158 |  | #45158 sau revert — Ngắt tài khoản LINE theo loại hợp đồng |
| NEW-1465 | T8 #45238 → #45158 |  | #45158 sau revert — Quyền và phản hồi gốc của thao tác hồ sơ bot, 従量課金 và ASP |
| NEW-1179 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Lesson web: từ chối yêu cầu hủy có action — Preview đúng booking |
| NEW-1180 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Lesson app LME: admin hủy/duyệt/từ chối với thực thi action — kiểm Preview trên web |
| NEW-1182 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Salon app LME: admin hủy/duyệt/từ chối với thực thi action — kiểm Preview trên web |
| NEW-1183 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Salon app LME: chọn không thực thi action khi hủy |
| NEW-1184 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Lesson: booking thực thi action riêng course — web/app và Preview |
| NEW-1185 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Salon: booking thực thi action riêng course — web/app và Preview |
| NEW-1186 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Salon: booking thực thi action riêng staff — web/app và Preview |
| NEW-1187 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Salon: kết hợp action chung/course/staff, kiểm đủ nguồn theo spec |
| NEW-1188 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Lesson: kết hợp action chung/course, kiểm đúng nguồn theo spec |
| NEW-1189 | T10 #45240 → #41698 | 友だち詳細 — Lesson/Salon Preview | #41698 Lesson/Salon: cùng friend có hai booking, Preview không trỏ chéo |
| NEW-1452 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #41698 Salon: đặt có Text + Multi action, hủy chỉ Text |
| NEW-1453 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #41698 Salon: đặt có Text + Multi action, hủy chỉ Multi action |
| NEW-1454 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #41698 Salon: đặt chỉ Text, hủy có Text + Multi action |
| NEW-1455 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #41698 Salon: đặt chỉ Multi action, hủy có Text + Multi action |
| NEW-1456 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #41698 Salon: hủy chọn 実行する khi chưa cấu hình action hủy |
| NEW-1459 | T10 #45240 → #41698 | 友だち詳細 → tab lịch đặt Lesson → プレビュー | #41698 Lesson: đặt chỉ Text, hủy có Text + Multi action |
| NEW-1460 | T10 #45240 → #41698 | 友だち詳細 → tab lịch đặt Lesson → プレビュー | #41698 Lesson: đặt chỉ Multi action, hủy có Text + Multi action |
| NEW-1461 | T10 #45240 → #41698 | 友だち詳細 → tab lịch đặt Lesson → プレビュー | #41698 Lesson: hủy chọn 実行する khi chưa cấu hình action hủy |
| NEW-1468 | T10 #45240 → #41698 | 友だち詳細 → tab lịch đặt Lesson → プレビュー | #47061 Lesson: khách tự huỷ qua trang khách (LIFF) lượt đặt có Text + Multi action — プレビュー chỉ còn thành phần… |
| NEW-1469 | T10 #45240 → #41698 | 友だち詳細 → tab lịch đặt Lesson → プレビュー | #47061 Lesson: khách gửi yêu cầu huỷ, admin 「キャンセルリクエストを承認する」 + 「実行する」 cho lượt đặt có Text + Multi action —… |
| NEW-1470 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #47083 Salon: khách tự huỷ trên trang lịch sử đặt (キャンセルを全承認する) — プレビュー chỉ còn thành phần キャンセル完了時; キャンセル完了時… |
| NEW-1471 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #47083 Salon: khách gửi yêu cầu huỷ, admin 「キャンセルリクエストを承認する」/「キャンセルリクエストを否認する」 + 「実行する」 — プレビュー chỉ còn thành… |
| NEW-1472 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #47083 Salon (リクエスト制にする): khách gửi yêu cầu đặt, admin 「新規予約リクエストを承認する」/「新規予約リクエストを否認する」 + 「実行する」 — プレビュー chỉ… |
| NEW-1476 | T10 #45240 → #41698 | 友だち詳細 → tab lịch đặt Lesson → プレビュー | #47091 Lesson: khách tự huỷ / gửi yêu cầu huỷ qua trang khách (LIFF) khi moment huỷ không có Text/action (để… |
| NEW-1477 | T10 #45240 → #41698 | 友だち詳細 → サロン・面談予約 → プレビュー | #47083 Salon: admin huỷ từ 「本日／新着の予約」 với 「実行する」 — chế độ huỷ cần duyệt dùng action duyệt huỷ, chế độ không c… |
| NEW-1168 | T10 #45240 → #43567 | LIFF イベント予約 | #43567 Event LIFF: Giữ trang khoảng 61 phút, dữ liệu không đổi rồi xác nhận |
| NEW-1169 | T10 #45240 → #43567 | LIFF イベント予約 | #43567 Event LIFF: Giữ trang lâu, slot bị xóa rồi xác nhận trực tiếp không tải lại |
| NEW-1170 | T10 #45240 → #43567 | LIFF イベント予約 | #43567 Event LIFF: Giữ trang lâu, slot hết chỗ rồi xác nhận trực tiếp |
| NEW-1171 | T10 #45240 → #43567 | LIFF イベント予約 | #43567 Event LIFF: Slot còn tồn tại nhưng plan đã chọn không còn khả dụng |
| NEW-1173 | T10 #45240 → #43567 | LIFF イベント予約 | #43567 Event LIFF: Mở form thẻ, slot hết chỗ, quay lại không F5 |
| NEW-1174 | T10 #45240 → #43567 | LIFF イベント予約 | #43567 Event LIFF: F5 tại bước chọn/form thẻ sau khi slot bị xóa |
| NEW-1485 | Hồi quy chung | 自動応答 (/basic/reply) — thư mục | #42765 自動応答: thư mục đã bị xoá ở tab khác — 「フォルダ名変更」 và 「フォルダ削除」 ở tab cũ báo 「データが見つかりません。」, không tạo thư… |

### QuyenD (8)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-1061 | T9 #45239 → #45154 | OAuth Google Calendar salon (/basic/calendar-salon/oauth) | #45154 AUTH-M7: liên kết Google Calendar salon bằng tài khoản Google thật — callback hợp lệ thành công và chỉ… |
| NEW-1112 | T9 #45239 → #45154 |  | #45154 T05-15: LIFF Salon/Lesson reload token còn hạn, hủy login và stale liff_login_tried_ v7 |
| NEW-1295 | T9 #45239 → #45154 | API app mobile — salon đổi nhân viên (save-staff-assignment) | #46524 API app salon: đổi/gán nhân viên cho đơn đã xoá mềm (POST save-staff-assignment) bị từ chối bot_invali… |
| NEW-1316 | T9 #45239 → #45154 | API app mobile — salon đổi nhân viên (save-staff-assignment) | #45154 Đổi/gán staff lịch salon (web và API app) bằng lịch, đơn hoặc staff của bot khác ⇒ bị chặn, không ghi… |
| NEW-276 | T10 #45240 → #41706 (Reject) | Salon — API khung giờ trang khách (get-list-time-booking) | API khung giờ trang khách: ca 09:00–20:00, khoá 120 phút — danh sách khung ngày D có 18:00 nhưng không có 19:… |
| NEW-637 | T16 #45246 → #41491 | API kiểm tra xoá khoá học salon (/basic/calendar-salon/api/… | API kiểm tra xoá khoá học: khoá của bot khác ⇒ 403, id không tồn tại ⇒ 404, khoá của mình ⇒ 200 |
| NEW-781 | T16 #45246 → #44642 | API app mobile — salon tạo booking (create-booking) | App tạo booking có 2 câu hỏi cùng ghi vào tên khách: lịch sử thông tin bạn bè ghi đúng chuỗi cũ → mới qua 2 l… |
| NEW-1487 | Hồi quy chung | API khung giờ trang đặt lịch salon (GET /ajax/mobile/calend… | #47170 API khung giờ trang đặt lịch salon — trần 31 ngày áp như nhau khi tắt/bật tự nhảy tuần; khoảng ngày đả… |

### TrangNQ (24)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-775 | T12 #45242 → #45169 | Template — tên template/nút ở danh sách chọn template và ch… | Tên template/nút chứa thẻ HTML: danh sách chọn template và chi tiết step message hiển thị dạng chữ |
| NEW-1075 | T12 #45242 → #45169 | Form trả lời — cài đặt sau trả lời (/basic/form-answer/sett… | #45169 XSS-L1 Form settings — lưu hợp lệ hiện đúng 「変更しました。」 |
| NEW-1076 | T12 #45242 → #45169 | Form trả lời — cài đặt sau trả lời (/basic/form-answer/sett… | #45169 XSS-L1 Form settings — chuỗi nhập trong flash lỗi hiện nguyên văn, không tạo thẻ |
| NEW-1077 | T12 #45242 → #45169 | Form trả lời — cài đặt sau trả lời (/basic/form-answer/sett… | #45169 XSS-L1 Form settings — lỗi lưu báo chung, không lộ SQL hay cấu trúc dữ liệu |
| NEW-1080 | T12 #45242 → #45169 | Thông báo Olioa — tạo mới | #45169 XSS-L1 Olioa tạo mới — bỏ trống tên hiện đúng lỗi 「通知名を入力してください。」 |
| NEW-1081 | T12 #45242 → #45169 | Thông báo Olioa — sửa thông báo | #45169 XSS-L1 Olioa sửa — bỏ trống tên hiện đúng lỗi 「通知名を入力してください。」 |
| NEW-1278 | T12 #45242 → #45169 | Form trả lời — cài đặt sau trả lời (/basic/form-answer/sett… | #45698 「回答後の設定」 của form: mở màn thì danh sách tag, mẫu tin và kịch bản nạp đủ; chọn và lưu được |
| NEW-1279 | T12 #45242 → #45169 | API cài đặt sau trả lời form (POST /ajax/init-data-setting/… | #45698 API dữ liệu cài đặt sau trả lời (POST /ajax/init-data-setting/{id}): form của bot mình 200 đủ dữ liệu;… |
| NEW-1297 | T12 #45242 → #45169 | API lưu cài đặt sau trả lời form (POST /basic/form-answer/s… | #46213 Lưu cài đặt sau trả lời với giá trị không thuộc bot hoặc không hợp lệ: từ chối lưu; giá trị đặc biệt h… |
| NEW-1004 | T13 #45243 | Chat nhóm / memo / media — ràng chủ sở hữu | グループチャット #495: menu 「…」 của nhóm có 「ブックマーク」, 「非表示」 (hoặc 「再表示」 ở 「非表示中」), 「ブロック」; KHÔNG có 「共有リンクをコピー」 (chỉ… |
| NEW-1006 | T13 #45243 | Chat nhóm / memo / media — ràng chủ sở hữu | グループチャット: đặt và bỏ 「ブックマーク」 giữ trạng thái sau tải lại |
| NEW-1362 | T13 #45243 → #33315 | Chat 1:1 / 友だち追加時設定 / lịch sử kết bạn | #33315 JOB lịch sử kết bạn/QR liên kết message_id đúng vị trí tin text |
| NEW-1364 | T13 #45243 → #33315 | Chat 1:1 / 友だち追加時設定 / lịch sử kết bạn | #33315 JOB hồi quy template ảnh ngoài text riêng: gửi và lưu theo hành vi cũ; hồi quy template tự chọn/action… |
| NEW-1373 | T13 #45243 → #33315 | Chat 1:1 — danh sách hội thoại / 最終メッセージ | #33315 最終メッセージ hiển thị text kết bạn đã thay LINE名 sau đổi cách lưu |
| NEW-1374 | T13 #45243 → #33315 | Xuất CSV lịch sử chat | #33315 Xuất CSV chat chứa text riêng do JOB tạo: nội dung và quan hệ tin đúng |
| NEW-1376 | T13 #45243 → #33315 | Postback / richmenu / intro / tag — action | #33315 doAction overload: hồi quy postback/richmenu/intro/tag không đổi hành vi và không gán nhầm nguồn kết b… |
| NEW-1466 | T13 #45243 → #44649 | App LME API — danh sách tin Chat 1:1 (V3/V4) | #47029 App LME V3/V4 — danh sách tin Chat 1:1: tin gửi bằng hồ sơ mặc định B0 trả ảnh bot hiện tại dù ảnh hồ… |
| NEW-1467 | T13 #45243 → #44649 | App LME → Chat 1:1 → khung trích dẫn trong ô soạn | #47029 App LME V3/V4 — trả lời tin do hồ sơ mặc định B0 gửi: khung trích dẫn ô soạn và 「送信情報」 hiện avatar bot… |
| NEW-1473 | T13 #45243 → #44649 | Chat 1:1 (/basic/chat-v3) | #47068 Chat 1:1 (chat-v3): cuộn lên tải tin cũ nhanh nhiều lần, làm mới sau sửa hồ sơ người gửi khi đang tải… |
| NEW-1478 | T13 #45243 → #44649 | Chat 1:1 (/basic/chat-v3) | #47068 Chat 1:1: chờ tải tin cũ xong mới đổi hội thoại; xoá hồ sơ khi tải, kiểm tin đủ và đúng thứ tự |
| NEW-1482 | T13 #45243 → #44649 | API app mobile — danh sách tin Chat 1:1 (V3/V4) | #47160 API app mobile — danh sách tin Chat 1:1 V3/V4: tin gửi bằng hồ sơ mặc định B0 trả ảnh hồ sơ người gửi… |
| NEW-1483 | T13 #45243 → #44649 | APP LME — Chat 1:1 (khung trích dẫn trong ô soạn) | #47160 APP LME iOS/Android (bản chưa có #46526): bấm 「リプライ」 trên tin do hồ sơ mặc định B0 gửi ⇒ khung trích d… |
| NEW-1055 | T13 #45243 → #45586 | Chat nhóm / memo / media — ràng chủ sở hữu | #45592 (#506) グループチャット gửi PDF có tên gốc chứa emoji, ký hiệu markup và dấu nháy — lịch sử hiện 「[PDF]: <tên… |
| NEW-1058 | T13 #45243 → #45586 | Chat nhóm / memo / media — ràng chủ sở hữu | #45594 (#507) bấm link tin PDF ở グループチャット, チャット (chat-v3) và chi tiết 配信エラー — mở đúng tệp, Console không lỗi… |

### NganNT (43)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-998 | T3 #45233 | Route quản trị lẻ ngoài /ajax được thêm check_login & nhóm… | #491 xoá route trùng: các màn dùng route từng khai trùng (thư mục/tag, URL分析, gửi thử ステップ配信, copy kịch bản,… |
| NEW-650 | T3 #45233 → #45153 | Route /ajax/* quản trị chuyển vào nhóm cần đăng nhập (check… | Đối chứng dương rồi chặn khách: các route /ajax đọc dữ liệu friend/bộ lọc (trước public) trả dữ liệu cho chủ… |
| NEW-651 | T3 #45233 → #45153 | Route /ajax/* quản trị chuyển vào nhóm cần đăng nhập (check… | Khách chưa đăng nhập gọi các route /ajax ghi dữ liệu (đơn hàng, thư mục kịch bản, 友だち情報, bộ lọc, slot/Univapa… |
| NEW-653 | T3 #45233 → #45153 | Route quản trị lẻ ngoài /ajax được thêm check_login & nhóm… | Nhóm route /basic trước không có check_login (tạo/sửa/xoá QR landing, backup export, restore, chi tiết click… |
| NEW-654 | T3 #45233 → #45153 | Route debug/test/command/log-viewer đã xoá & /admin/make_en… | Route debug/test vẫn bị xoá (/command, /sendmail, /haitest, /test-curl, /updateTable, /component, /layout-bas… |
| NEW-655 | T3 #45233 → #45153 | Route debug/test/command/log-viewer đã xoá & /admin/make_en… | /admin/make_encode chỉ chuyển hướng tới 2 màn LP hợp lệ với id số; route/id khác trả 404 |
| NEW-668 | T3 #45233 → #45153 | 友だち詳細 (マイページ) & bộ lọc 友だちリスト/一斉配信 | Staff đã chấp nhận lời mời (quyền hợp lệ) dùng 「マイページ」 và bộ lọc của bot được mời: không bị check_bot_member… |
| NEW-720 | T3 #45233 → #45153 | Chọn tài khoản LINE (アカウント一覧) / đổi bot | Staff hợp lệ được mời vào 2 bot đổi qua lại giữa 2 bot và thao tác bình thường |
| NEW-803 | T3 #45233 → #45153 | [T4] Phân quyền bot — staff bị thu hồi quyền | Staff gửi request ajax kèm bot chưa từng được mời (sửa bot đang chọn) — bị từ chối 403 |
| NEW-1288 | T3 #45233 → #45153 | API hợp đồng bot (GET /ajax/bot-contract/{id}/{type?}) | #45153 IDOR: tài khoản A gọi GET /ajax/bot-contract/{id} với id hợp đồng của tài khoản B — phải bị từ chối, k… |
| NEW-1289 | T3 #45233 → #45153 | API cập nhật thông tin bot từ LINE (POST /ajax/reGetAvatarB… | #45153 reGetAvatarBot: gọi POST /ajax/reGetAvatarBot với bot_id của tài khoản khác — bị từ chối, ảnh và tên b… |
| NEW-1314 | T3 #45233 → #45153 | [T4] Phân quyền bot — staff bị thu hồi quyền | #46269 Phiên chưa/không còn bot (tài khoản mới chưa thêm bot, staff vừa bị thu hồi hết bot) vẫn dùng được các… |
| NEW-1315 | T3 #45233 → #45153 | [T4] Phân quyền bot — staff bị thu hồi quyền | #46734: tab danh sách friend cũ xoá dữ liệu và lựa chọn khi request bị từ chối sau thu hồi quyền |
| NEW-1325 | T3 #45233 → #45153 | [T4] Route cấp tài khoản bỏ check_bot_member (#45153) | #46269/#663 Route trùng tên createLandingPages: 「アフィリエイトセンター設定」 lưu được bot của chính mình cả khi phiên khôn… |
| NEW-1327 | T3 #45233 → #45153 | Chọn tài khoản LINE (アカウント一覧) / đổi bot | #46279 Chọn bot ở mọi lối gọi set-bot-invite (アカウント一覧, đổi bot ở header, ngay sau khi chấp nhận lời mời, cuối… |
| NEW-1383 | T3 #45233 → #45153 | CSV管理 (/basic/csv-management) | #45153/#46269 CSV管理: phiên không có bot — lưu bộ lọc ⇒ 403, lưu tệp CSV bị chuyển về 「アカウント一覧」 như base, khôn… |
| NEW-1393 | T3 #45233 → #45153 | [T4] Phân quyền bot — staff bị thu hồi quyền | #46269 Phiên không còn bot (tab khác mở 「アカウント一覧」): ở tab cũ, 「友だちリスト（ブロックした友だち）」 tải danh sách bạn bè đã chặ… |
| NEW-657 | T3 #45233 → #45161 | API nội bộ do job gọi (KEY_CERTIFICATION_API) | API nội bộ do job gọi từ chối key sai, key rỗng/thiếu và key kiểu boolean true (lỗ hổng so sánh lỏng cũ) |
| NEW-1491 | T3 #45233 → #45166 | Mypage マイページ: xoá tài khoản bằng mã xác thực (nút エルメアカウント削… | Xoá tài khoản bằng mã (nhập sai rồi đúng) và yêu cầu mail đặt lại mật khẩu: laravel.log không có mã xác thực,… |
| NEW-1492 | T3 #45233 → #45166 | Account list アカウント一覧 + đổi bot ở header + Chat 1:1 1:1チャット:… | Mở アカウント一覧, đổi bot, nhận và gửi 1 tin chat: laravel.log không có channel access token / channel secret của b… |
| NEW-1493 | T3 #45233 → #45166 | Billing 契約プラン・決済情報: job tính phí vượt giới hạn bạn bè handl… | Chạy job bill max friend cho 1 bot thẻ hợp lệ và 1 bot thẻ lỗi: tính phí / đánh lỗi như trước, log không có d… |
| NEW-1494 | T3 #45233 → #45166 | Đăng ký 新規登録 + Quên mật khẩu パスワード再設定 + Mã 2FA ログイン: gửi ma… | Kênh mail API với EMAIL_API_TOKEN hợp lệ trong .env: mail đăng ký, mail đặt lại mật khẩu, mail mã 2FA đều đi… |
| NEW-1495 | T3 #45233 → #45166 | Template テンプレート: tạo / sửa tin vị trí 位置情報 (bản đồ Google M… | Tạo template 位置情報 bằng ô tìm vị trí + pin, sửa sang vị trí khác rồi gửi: bản đồ tải được, lưu / mở lại đúng v… |
| NEW-1496 | T3 #45233 → #45166 | MCP L Message: gửi tin text + tạo / sửa template text rồi g… | Qua MCP: gửi 1 tin text, tạo group + template text, sửa template, gửi template cho F01 — các tool trả thành c… |
| NEW-1497 | T3 #45233 → #45166 | Mypage マイページ: xoá tài khoản bằng nút 「エルメアカウント削除へ進む」 (tới k… | Tài khoản không còn bot hoạt động xoá được tài khoản từ nút 「エルメアカウント削除へ進む」 ở マイページ: nhận mã qua mail, nhập m… |
| NEW-1498 | T3 #45233 → #45166 | Mypage マイページ: 「エルメアカウント削除へ進む」 khi tài khoản còn bot đang ho… | Tài khoản còn đúng 1 bot đang hoạt động bấm 「エルメアカウント削除へ進む」: sang màn không cho xoá, không gửi được mã, tài k… |
| NEW-1499 | T3 #45233 → #45166 | Mypage マイページ: xoá tài khoản — gửi lại mã xác thực (mã cũ hế… | Gửi mã xoá tài khoản 2 lần: mã lần 1 bị báo sai, mã lần 2 được chấp nhận; dừng trước bước xoá thì tài khoản c… |
| NEW-1500 | T3 #45233 → #45166 | Mypage マイページ: xoá tài khoản — hạn 24 giờ của mã xác thực | Mã xoá tài khoản hiệu lực 24 giờ: mã phát cách đây 24 giờ 01 phút báo hết hạn, mã phát cách đây 23 giờ 59 phú… |
| NEW-1501 | T3 #45233 → #45166 | Mypage マイページ: xoá tài khoản — dữ liệu DB của tài khoản bị x… | Xoá tài khoản A (2 staff, 1 bot đã xoá, ảnh đại diện): DB xoá user + staff + quyền + slot / hợp đồng / quyền… |
| NEW-1502 | T3 #45233 → #45166 | API xoá tài khoản /admin/delete-account-myself/{id}: gọi bằ… | Gọi thẳng API xoá tài khoản bằng id của tài khoản khác: bị từ chối 403 hoặc 404, chưa đăng nhập bị từ chối; c… |
| NEW-1503 | T3 #45233 → #45166 | API xoá tài khoản /admin/delete-account-myself/{id}: gọi th… | Gọi thẳng API xoá tài khoản của chính mình khi chưa xác thực mã (chưa gửi mã / nhập mã sai): bị từ chối, tài… |
| NEW-1504 | T3 #45233 → #45166 | Mypage マイページ: bỏ dở luồng xoá tài khoản sau khi gửi mã | Bỏ dở luồng xoá tài khoản (sau khi gửi mã, hoặc sau khi mã đúng nhưng chưa bấm xoá): tài khoản còn nguyên, ch… |
| NEW-1505 | T3 #45233 → #45166 | Mypage マイページ: sau khi xoá tài khoản — phiên trình duyệt khá… | Sau khi xoá tài khoản, phiên đang mở ở trình duyệt khác và token app LME (JWT) của tài khoản đó không dùng đư… |
| NEW-1506 | T3 #45233 → #45166 | Mypage マイページ: mail mã xoá tài khoản trên prd (hộp thư thật)… | prd: mail mã xoá tài khoản tới đủ hộp thư thật, không vào Spam; xoá 1 tài khoản test tới cùng thì ảnh đại diệ… |
| NEW-764 | T15 #45245 → #41529 | API khung giờ trang đặt lịch salon (GET /ajax/mobile/calend… | API khung giờ với calendarId không tồn tại hoặc thiếu: lỗi 4xx sạch, không 500 |
| NEW-1412 | T15 #45245 → #41529 | Salon booking サロン予約 (API khung giờ get-list-time-booking):… | Ngày hợp lệ cuối tháng 2 trả khung giờ; ngày không tồn tại (30/02, tháng 13) bị từ chối 422, không bị tự quy… |
| NEW-1413 | T15 #45245 → #41717 | Salon booking サロン予約 (API khung giờ get-list-time-booking):… | Khoảng ngày 1 ngày và 31 ngày trả khung giờ; 32 ngày bị từ chối 422 |
| NEW-683 | T15 #45245 → #42266 | MCP OAuth — cấp/làm mới token (POST /api/mcp/oauth/token, /… | Refresh đồng thời 5 refresh token khác nhau của cùng user: cả 5 nhận token mới, token cũ bị thu hồi, không lỗ… |
| NEW-685 | T15 #45245 → #42266 | MCP OAuth — cấp/làm mới token (POST /api/mcp/oauth/token, /… | Gửi song song cùng một refresh token: chỉ 1 request nhận token mới, request còn lại 400 invalid_grant |
| NEW-769 | T15 #45245 → #42266 | MCP OAuth — cấp/làm mới token (POST /api/mcp/oauth/token, /… | Gửi lại authorization code đã dùng ⇒ chỉ thu hồi refresh token của đúng user + client đó; client khác của use… |
| NEW-765 | T15 #45245 → #45186 | API danh sách bạn bè màn chat (GET /basic/chat/get-friends) | GET danh sách bạn bè màn chat chỉ có botIdCurrent + page (thiếu searchKey/lineId/filterTypeFriend/filterFrien… |
| NEW-766 | T15 #45245 → #45186 | API danh sách bạn bè màn chat (GET /basic/chat/get-friends) | Lọc tag khi thiếu filterFriendOrAnd ⇒ theo 'or' (có ít nhất 1 tag); gửi 'and' ⇒ chỉ friend có đủ tag |
| NEW-767 | T15 #45245 → #45186 | API danh sách bạn bè màn chat (GET /basic/chat/get-friends) | Giá trị lọc lạ ('AND', 'xyz', mảng) và searchKey dạng mảng: không lỗi 500 — xử lý như 'or' hoặc trả 4xx |

### Chưa có người (1)

| TC | Task con | Màn hình | Nội dung |
|---|---|---|---|
| NEW-1059 | Hồi quy chung | Kiểm tay trên app LINE thật — sprint #45229 | Kiểm tay trên app LINE thật: tin do 6 bản sửa sprint #45229 gửi tới user test hiển thị đúng (tách từ NEW-122/… |

## 5. Member đã chọn skip (87 TC)

| Member được giao | TC | Task con | Nội dung | Người skip | Lý do ghi trên tool |
|---|---|---|---|---|---|
| AnhPTN | NEW-908 | T1 #45231 → #45150 | #45150 API phía server của app: thông tin sai không cấp token, thông tin đúng c… | anhptn | skip api |
| AnhPTN | NEW-806 | T4 #45234 → #45159 | Gọi trực tiếp API lưu phân quyền bằng phiên staff hoặc chủ bot khác — bị từ chố… | anhptn | skip api |
| AnhPTN | NEW-581 | T14 #45244 → #41219 | API thống kê QR v2: ngày sai định dạng hoặc QR thuộc bot khác ⇒ lỗi 4xx sạch, k… | anhptn | skip api |
| CucDTK | NEW-1444 | T5 #45235 → #44620 | #44620 / #45164 Sau revert — link tel/mailto/line/sms hoạt động, javascript bị… | cucdtk | Chỉ test được mở link form |
| CucDTK | NEW-589 | T5 #45235 → #45164 | GIF động upload qua API form trang khách – lưu được và vẫn còn chuyển động sau… | cucdtk | API |
| CucDTK | NEW-590 | T5 #45235 → #45164 | Gọi thẳng API upload form trang khách với file nguy hiểm (php/svg/html/js, MIME… | cucdtk | API |
| CucDTK | NEW-597 | T5 #45235 → #45164 | API gửi media: giữ giới hạn màn/base, từ chối ảnh quá giới hạn và SVG | cucdtk | API |
| CucDTK | NEW-598 | T5 #45235 → #45164 | API app mobile gửi media: file sai định dạng không gửi tin | cucdtk | API |
| CucDTK | NEW-603 | T5 #45235 → #45164 | Gọi thẳng API lưu cài đặt QR với logo SVG hoặc HTML giả PNG – 422, logo cũ giữ… | cucdtk | API |
| CucDTK | NEW-609 | T5 #45235 → #45164 | Tải ảnh 画像リッチメニュー của bot khác hoặc đường dẫn lạ qua URL – 404 | cucdtk | API |
| CucDTK | NEW-613 | T5 #45235 → #45164 | /b2/upload-url chỉ cấp token upload khi đã đăng nhập và đã chọn bot | cucdtk | API |
| CucDTK | NEW-614 | T5 #45235 → #45164 | API tải file chat 1:1 chỉ trả file của bot đang chọn – file bot khác bị từ chối… | cucdtk | API |
| CucDTK | NEW-615 | T5 #45235 → #45164 | Tải file mục thông tin bạn bè (download-img-info) – bot khác 403, không tồn tại… | cucdtk | API |
| CucDTK | NEW-866 | T5 #45235 → #45164 | #45164 AC-H3 / T5 D-5: /b2/upload-url với phiên đã đăng nhập nhưng chưa có bot… | cucdtk | API |
| CucDTK | NEW-867 | T5 #45235 → #45164 | #45164 XSS-N2: khách chưa đăng nhập gửi file PDF hợp lệ vào API lưu 友だち情報 — bị… | cucdtk | API |
| CucDTK | NEW-868 | T5 #45235 → #45164 | #45164: API upload logo QR từ chối định dạng ngoài allow-list | cucdtk | API |
| CucDTK | NEW-869 | T5 #45235 → #45164 | #45164 AC-H1: biến thể đường dẫn bất thường ở API tải ảnh rich menu và tải file… | cucdtk | API |
| CucDTK | NEW-1125 | T5 #45235 → #45164 | #45164: tải file chat chỉ còn trên media server vẫn kiểm quyền bot và tài khoản | cucdtk | API |
| CucDTK | NEW-1126 | T5 #45235 → #45164 | #45164: tải nhiều ảnh rich menu với danh sách trộn quyền không lộ ảnh bot khác | cucdtk | API |
| CucDTK | NEW-1127 | T5 #45235 → #45164 | #45164: backend upload form giữ biên ảnh 200MiB/PDF 50MiB; ảnh 10MiB kiểm riêng… | cucdtk | API |
| CucDTK | NEW-1129 | T5 #45235 → #45164 | #45164: マイページ – ảnh đại diện từ chối file ngoài allow-list | cucdtk | API |
| CucDTK | NEW-1130 | T5 #45235 → #45164 | #45164: Lịch đặt cũ – ảnh lịch/nhân viên/khoá từ chối file ngoài allow-list | cucdtk | API |
| CucDTK | NEW-1131 | T5 #45235 → #45164 | #45164: Salon – nhập CSV ca nhân viên từ chối file ngoài allow-list | cucdtk | API |
| CucDTK | NEW-754 | T11 #45241 → #44685 | Mở preview TOP với master_id của chủ ASP khác không thuộc quyền: bị chặn, quay… | cucdtk | API |
| CucDTK | NEW-750 | T11 #45241 → #45165 | Lưu 共通設定 kèm script/onerror/iframe/javascript: trong 利用規約, TOPページ設定: bị lọc khi… | cucdtk | API |
| CucDTK | NEW-761 | T11 #45241 → #45165 | API hoa hồng エルメ紹介: tham số user_id của người khác bị bỏ qua, CSV ngoài thư mục… | cucdtk | API |
| CucDTK | NEW-953 | T11 #45241 → #45165 | #45165 AC-M2: Gọi 決済状況 (ajaxManagePaymentStatus) với user_id của người khác và… | cucdtk | API |
| CucDTK | NEW-955 | T11 #45241 → #45165 | #45165 ASP管理 「共通設定」: 説明文 (page_add_friend_explain), 利用規約, TOPページ設定 chứa script… | cucdtk | API |
| CucDTK | NEW-1282 | T11 #45241 → #45165 | #45165 AC-M2 — 契約未確定 hiển thị dữ liệu đúng tài khoản và kiểm tra tháng lọc | cucdtk | API |
| CucDTK | NEW-107 | T20 #45250 → #41152 | Hợp đồng có lịch sử thanh toán hỗn hợp: dòng lịch sử mới nhất dùng cho hoá đơn… | cucdtk | Không dựng được nhiều điêu kiện test |
| CucDTK | NEW-109 | T20 #45250 → #41152 | Dữ liệu lớn: nhiều hợp đồng, bảng lịch sử thanh toán lớn và bot nhiều bạn — màn… | cucdtk | không setting được 60 hợp đồng |
| CucDTK | NEW-154 | T20 #45250 → #41309 | #41309 liff-access khi LINE đóng kết nối lúc push (không có response) ⇒ request… | cucdtk | API |
| CucDTK | NEW-155 | T20 #45250 → #41309 | #41309 Callback QR chậm: kiểm thời điểm response và payload theo bản bàn giao | cucdtk | API |
| CucDTK | NEW-156 | T20 #45250 → #41309 | #41309 Push trả 401, refresh thành công và lần push lại gặp timeout | cucdtk | API |
| CucDTK | NEW-901 | T20 #45250 → #41309 | #41309 LINE verify ID token chậm: đối chiếu timeout và action QR với base | cucdtk | API |
| CucDTK | NEW-902 | T20 #45250 → #41309 | #41309 liff-access của người mới khi LINE getProfile chậm 25 giây ⇒ chờ, không… | cucdtk | API |
| CucDTK | NEW-1240 | T20 #45250 → #41309 | #41309 So sánh truy vấn và kết quả liff-access trên dữ liệu đại diện trước/sau… | cucdtk | API |
| CucDTK | NEW-1397 | T20 #45250 → #41309 | #41309 QR Landing: job Java xử lý lỗi khi LINE gắn rich menu chậm | cucdtk | Không dựng được điều kiện job gắn rich menu chậm |
| CucDTK | NEW-640 | T20 #45250 → #41625 | Máy chủ mail lỗi: đăng ký vẫn hoàn tất, tài khoản được tạo, lỗi chỉ ghi log và… | cucdtk | Không setting được dữ liệu điều kiện test |
| CucDTK | NEW-641 | T20 #45250 → #41625 | Mail chậm: màn hoàn tất trả về trước khi mail được gửi, mail tới sau theo đúng… | cucdtk | Nhajahn được email đăng ký bình thường nhưng không settting được email gửi về chậm |
| CucDTK | NEW-68 | T20 #45250 → #42838 | Webhook thu tiền định kỳ thành công cho hợp đồng おまとめ nhiều slot: kết quả như t… | cucdtk | API |
| CucDTK | NEW-69 | T20 #45250 → #42838 | Webhook thu tiền định kỳ thất bại: phản hồi trước, mail báo lỗi thanh toán gửi… | cucdtk | API |
| CucDTK | NEW-70 | T20 #45250 → #42838 | Gửi mail lỗi thanh toán sau response thất bại (máy chủ mail lỗi) không làm webh… | thanhntp | api |
| CucDTK | NEW-1232 | T20 #45250 → #42838 | #42838: Mail lỗi thanh toán vẫn gửi ở mốc bộ đếm trước webhook 3 và 4 sau khi c… | cucdtk | API |
| CucDTK | NEW-1233 | T20 #45250 → #42838 | #42838: Bộ đếm lỗi thanh toán 1→2 không phát sinh mail sau response | cucdtk | API |
| CucDTK | NEW-1355 | T20 #45250 → #42838 | #42838: Bộ đếm lỗi thanh toán 2→3 không phát sinh mail sau response | cucdtk | API |
| CucDTK | NEW-1356 | T20 #45250 → #42838 | #42838: Univapay gửi lại webhook charge failed không gửi trùng mail báo lỗi | cucdtk | API |
| CucDTK | NEW-679 | T20 #45250 → #43194 | Quyền trỏ tới chức năng đã xoá và chức năng nhiều chức năng con: màn vẫn tải, k… | cucdtk | Không test được màn đã xóa |
| CucDTK | NEW-689 | T20 #45250 → #44641 | #44641 Sau revert — get-metadata-url-all bỏ qua ftp: và javascript: | cucdtk | API |
| CucDTK | NEW-690 | T20 #45250 → #44641 | #44641 Sau revert — chỉ lấy URL HTTP/HTTPS, URL trùng chỉ lấy một lần trong bat… | cucdtk | API |
| CucDTK | NEW-928 | T20 #45250 → #44641 | #44641 URL redirect 5 hoặc 6 lần lấy metadata; redirect sang scheme khác HTTP/H… | cucdtk | API |
| HaoDTB | NEW-1425 | T7 #45237 | #45237 友だちリスト 「絞込み」 điều kiện ステップ (シナリオ): request bị sửa scenario_search thành… | haodtb | api |
| HaoDTB | NEW-384 | T7 #45237 → #37991 | API mobile gắn tag đã đạt giới hạn: response không đổi, lịch sử có 「制限到達」 | haodtb | api |
| HaoDTB | NEW-618 | T7 #45237 → #44842 | Gửi lưu 国内住所 với 管理名 bị sửa (bỏ qua ô disabled) không đổi tên trong action | haodtb | api |
| HaoDTB | NEW-966 | T7 #45237 → #45151 | #45151 AC-C4: get-list-data-export với email chủ + csvManagementId của chính bo… | haodtb | api |
| HaoDTB | NEW-1226 | T7 #45237 → #45160 | #45160 AC-C9 saveSettingDisplayInfoV2: Chưa đăng nhập → HTTP401/403/404 | haodtb | api |
| HaoDTB | NEW-1227 | T7 #45237 → #45160 | #45160 AC-C9 saveSettingDisplayInfoV2: Phiên hết hiệu lực → HTTP401/403/404 | haodtb | api |
| HaoDTB | NEW-1230 | T7 #45237 → #45160 | #45160 AC-C9 saveSettingDisplayInfoItem: Chưa đăng nhập → HTTP401/403/404 | haodtb | api |
| HaoDTB | NEW-1231 | T7 #45237 → #45160 | #45160 AC-C9 saveSettingDisplayInfoItem: Phiên hết hiệu lực → HTTP401/403/404 | haodtb | api |
| HaoDTB | NEW-478 | T19 #45249 → #41506 | Biên khoảng 1 ngày và ranh giới 00:00:00/23:59:59: friend follow cuối ngày tính… | haodtb | k dựng được điều kiện |
| ThanhNTP | NEW-459 | T8 #45238 → #45158 | Lưu thứ tự với id hợp đồng của user khác bị 403; id không phải số bị từ chối, k… | thanhntp | api |
| ThanhNTP | NEW-82 | T10 #45240 → #44897 | Endpoint nhập CSV ca salon: file thiếu cột trả 400 kèm message định dạng, không… | thanhntp | api |
| QuyenD | NEW-1153 | T9 #45239 → #43556 | #43556 Gia hạn watch thành công rồi thay đổi event Google: callback tiếp tục nh… | quyend | Ko dựng dc tiền dk |
| QuyenD | NEW-7 | T9 #45239 → #45154 | Trang sản phẩm v2 trong app LINE: khách chưa có u_code bấm nút mua được chuyển… | quyend | Ko tạo được tiền dk. Check bill bình thường |
| QuyenD | NEW-8 | T9 #45239 → #45154 | get-ucode: gửi lineId của khách khác mà không có id_token ⇒ 403, không trả u_co… | quyend | api |
| QuyenD | NEW-9 | T9 #45239 → #45154 | get-ucode: id_token giả hoặc sai kiểu ⇒ 403; id_token hết hạn ⇒ 200 status=fals… | quyend | api |
| QuyenD | NEW-10 | T9 #45239 → #45154 | OAuth Google Calendar salon: mở URL bắt đầu kết nối với lịch/nhân viên của bot… | quyend | api |
| QuyenD | NEW-1064 | T9 #45239 → #45154 | #45154 get-ucode: id_token hợp lệ U1 nhưng lineId client là U2 — chỉ trả u_code… | quyend | api |
| QuyenD | NEW-1065 | T9 #45239 → #45154 | #45154 get-ucode: id_token B1 không được lấy u_code của bot B2 | quyend | api |
| QuyenD | NEW-1068 | T9 #45239 → #45154 | #45154 Salon OAuth: staff thuộc lịch khác cùng bot bị từ chối | quyend | api. Local đã pass |
| QuyenD | NEW-1100 | T9 #45239 → #45154 | #45154 T05-03: Booking đã xóa không cho đổi staff kể cả staff có Google block g… | quyend | api local đã pass |
| QuyenD | NEW-1104 | T9 #45239 → #45154 | #45154 T05-07: Ma trận 6 endpoint Google Salon guard cross-bot, staff thiếu, ca… | quyend | api |
| QuyenD | NEW-1108 | T9 #45239 → #45154 | #45154 T05-11: Booking Event Public chống IDOR huỷ/đổi/xóa/cập nhật và xem dữ l… | quyend | api |
| QuyenD | NEW-1110 | T9 #45239 → #45154 | #45154 T05-13: #44358 Salon Chrome ngoài LINE token hết hạn F5 login lại đúng m… | quyend | Ko dựng được tiền dk |
| QuyenD | NEW-1111 | T9 #45239 → #45154 | #45154 T05-14: #44358 Lesson Chrome ngoài LINE token hết hạn F5 login lại đúng… | quyend | Ko dựng được tiền dk |
| QuyenD | NEW-1114 | T9 #45239 → #45154 | #45154 T05-17: Salon/Lesson public id_token sai + u_code đúng/sai, không xem đư… | quyend | api |
| QuyenD | NEW-1115 | T9 #45239 → #45154 | #45154 T05-18: Salon/Lesson bước Univapay get-info-card, customer ID và calenda… | quyend | api |
| QuyenD | NEW-1116 | T9 #45239 → #45154 | #45154 T05-19: Event cancel-v2/change-booking/confirm-fail/rollback và preview… | quyend | api |
| QuyenD | NEW-1119 | T9 #45239 → #45154 | #45154 T05-22: Event payment friend info, 3DS lần 2 và log không lộ token | quyend | api |
| QuyenD | NEW-78 | T10 #45240 → #44795 | API mobile get-detail-list-calendar (xem tháng): ngày chưa tới giờ mở nhận đặt… | quyend | api |
| QuyenD | NEW-387 | T16 #45246 → #41345 | API khung giờ tuần: gọi lặp cùng tham số cho kết quả giống hệt nhau và khớp lịc… | quyend | API |
| TrangNQ | NEW-777 | T12 #45242 → #45169 | URL địa chỉ event dạng javascript: không thành link chạy được ở trang đặt chỗ;… | trangnq | Không dựng được tiền điều kiện để test |
| TrangNQ | NEW-1090 | T13 #45243 → #44617 | #44617 チャット管理 từng trắng bảng hiển thị lại sau fix với dữ liệu tin cũ giữ nguyên | trangnq | Không dựng được tiền điều kiện để test |
| TrangNQ | NEW-1308 | T17 #45247 → #41236 | #41236 チャット管理: đã bấm 「次へ」 rồi đổi từ khoá/「表示期間」 và tìm lại (Enter hoặc kính l… | trangnq | Không tạo được tiền điều kiện test |
| TrangNQ | NEW-189 | T17 #45247 → #41656 | Hợp đồng lỗi: link_url không tồn tại / chứa 「..」 / stream sai ⇒ JSON lỗi có kiể… | trangnq | Testcase API |
| TrangNQ | NEW-881 | T17 #45247 → #42863 | #42863 API save-autoreply: kiểm keyword trùng, sửa rule và thứ tự thư mục qua x… | trangnq | Testcase API |
| NganNT | NEW-652 | T3 #45233 → #45153 | Khách chưa đăng nhập gọi các route quản trị lẻ ngoài /ajax (ẩn popup quảng cáo,… | cucdtk | API |

## 6. AI chạy lỗi giữa chừng, chưa ai điền kết quả (14 TC)

| Member | TC | Task con | Nội dung |
|---|---|---|---|
| AnhPTN | NEW-409 | T1 #45231 → #45163 | HTTPS: hồi quy đăng nhập, F5 và mở lại tab không lặp login |
| AnhPTN | NEW-704 | Hồi quy chung | Đăng nhập thành công vào 「アカウント一覧」 rồi đăng xuất về màn đăng nhập |
| CucDTK | NEW-610 | T5 #45235 | Upload ảnh rich menu 2500x1686 vẫn hoạt động như trước (màn không đi qua service upload chung) |
| CucDTK | NEW-528 | Hồi quy chung | Mở 「URL分析」 hiển thị URL đã gửi và số liệu theo cột |
| CucDTK | NEW-529 | Hồi quy chung | Đổi tên trang URL và 「一括フォルダ変更」 sang thư mục mới |
| CucDTK | NEW-530 | Hồi quy chung | Từ 「詳細確認」 mở 「URL分析（詳細情報）」 và 3 nút 「詳細確認」 tới màn click khi đã đăng nhập |
| CucDTK | NEW-532 | Hồi quy chung | Mở URL màn chi tiết click khi đã đăng xuất bị đưa về đăng nhập, đăng nhập lại mở được |
| CucDTK | NEW-731 | Hồi quy chung | 「LINE公式アカウント入れ替え」: nhập thông tin channel đã kết nối L Message bị từ chối, bot giữ nguyên |
| CucDTK | NEW-1323 | Hồi quy chung | Khôi phục cấu hình クロス分析 từ 削除したアイテム |
| QuyenD | NEW-946 | T9 #45239 → #45154 | #45154 AUTH-M7: Callback OAuth salon với state sửa, thiếu, đã huỷ hoặc mở ở phiên người khác bị từ chối, khôn… |
| QuyenD | NEW-536 | Hồi quy chung | 「コピー」 và 「削除」 コンバージョン |
| NganNT | NEW-667 | T3 #45233 → #45153 | Bộ lọc 友だちリスト/一斉配信 dùng route chuyển nhóm: mở modal bộ lọc, đếm số người, lưu bộ lọc thành công khi đã đăng n… |
| Chưa có người | NEW-631 | Hồi quy chung | System Admin 月次売上: xem năm hiện tại và năm trước, 合計/平均 nhất quán |
| Chưa có người | NEW-1384 | Hồi quy chung | #6377 Bỏ plugin advtemplate khỏi TinyMCE ở 18 màn: trình soạn thảo mở được, thanh công cụ hiện đủ, Console kh… |

## 7. TC đang để "chỉ chạy ở local" nhưng nên test trên staging (66 TC)

Không tính trong 1.078 TC ở trên. Lọc từ 342 TC để phạm vi local, theo điều kiện và các bước ghi trong TC.

| Member | TC | Nhóm | Nội dung | Kết quả ở local |
|---|---|---|---|---|
| AnhPTN | NEW-891 | Chat nhóm (グループチャット) và link mở hội thoại | #45162: tìm kiếm chat nhóm với key dạng mảng, dấu nháy và wildcard không lỗi SQL, chỉ trả dữ liệu bot hiện tại | Chưa có kết luận |
| AnhPTN | NEW-807 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | Đọc cấu hình phân quyền của bot không thuộc mình qua API — bị từ chối, không tạo dữ liệu mới | Pass |
| AnhPTN | NEW-844 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #40979 D-5: xoá 1 hoặc nhiều conversion bằng id của bot khác — 403, không xoá gì (kể cả id của bot mình trong… | Pass |
| AnhPTN | NEW-845 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #40979 §4.2: chuyển item (自動応答, テンプレート, コンバージョン, 画像リッチメニュー) vào thư mục của MÀN KHÁC trong cùng bot bị từ chố… | Pass |
| AnhPTN | NEW-875 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45159 AC-C1: chủ tài khoản gửi thẳng request sửa/xoá nhân viên của chủ khác, sửa user chủ, gán bot của chủ k… | Pass |
| AnhPTN | NEW-876 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45159 + ruling: nhân viên (users.level) gọi thẳng API tự đổi level/bot của chính mình — phải bị từ chối; sửa… | Pass |
| AnhPTN | NEW-878 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45162 AC-H8: xoá/tạo cài đặt 期間報酬 cá nhân của bot khác qua API — 403/404, dữ liệu bot khác không đổi; chủ bo… | Pass |
| AnhPTN | NEW-924 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45156 AUTH-C2 (đường thứ hai): /ajax/send-auth-code + /ajax/check-code-auth-delete với id của người khác khô… | Pass |
| AnhPTN | NEW-987 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45358 biên: request sắp xếp mang danh sách vị trí trùng nhau (như JS cũ còn trong cache) — server vẫn lưu dã… | Pass |
| AnhPTN | NEW-1016 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45543/#45231: đặt lại và đổi mật khẩu affiliater với email[]/password[] dạng mảng — trả 422, không 500, khôn… | Pass |
| AnhPTN | NEW-888 | Đăng nhập, template, khác | #45162 XSS-H1: 「LINE名」 chứa cú pháp Vue {{ }} và dấu nháy hiển thị nguyên văn ở 友だち詳細, trang và các tab vẫn h… | Pass |
| AnhPTN | NEW-930 | Đăng nhập, template, khác | #45156 D-8: link đặt lại mật khẩu affiliater quá 24 giờ bị từ chối, mật khẩu không đổi; link còn hạn vẫn dùng… | Pass |
| AnhPTN | NEW-1359 | Đăng nhập, template, khác | #46205 Mã xác thực xoá bot (契約詳細) và xoá tài khoản (nút 「エルメアカウント削除へ進む」 ở マイページ) vẫn xác minh được qua /ajax/… | Pass |
| AnhPTN | NEW-1386 | Đăng nhập, template, khác | 2FA đăng nhập: mã quá 24 giờ ⇒ 「認証コード期限が切れました。再度発行をしてください」, không đăng nhập; mã còn hạn (23 giờ 50 phút) vẫn… | Pass |
| PhapBT | NEW-968 | Đăng nhập, template, khác | #45157 AUTH-N1 (F-100): System Admin đăng nhập MCP như base: đúng mật khẩu vào thẳng màn quyền, không gửi mã;… | Pass |
| PhapBT | NEW-1358 | Đăng nhập, template, khác | #45396/#45360 Ma trận phiên sau đổi mật khẩu/email ở マイページ: giữ thiết bị khác theo BR-09; reset qua mail kiểm… | Pass |
| CucDTK | NEW-1475 | Kiểm lại bug tìm ra trên staging (#47086) | #47086 Màn chi tiết hợp đồng lỗi thanh toán vượt số bạn (延滞中): 「LINE公式アカウント接続日」 hiện ngày kết nối LINE公式アカウント… | Pass |
| CucDTK | NEW-1508 | Kiểm lại bug tìm ra trên staging (#47208) | #47208 CSV管理 インポート: xem trước file CSV khoảng 100 MiB / ~900 nghìn dòng hoàn tất không timeout, 対象人数 trong イン… | Pass |
| LoanTT | NEW-182 | Emoji ở thông tin bạn bè / tài khoản | Audit charset sau #491: cột đã migrate giữ emoji, JSON escape ở cột legacy giải mã đúng | Chưa có kết luận |
| LoanTT | NEW-854 | Emoji ở thông tin bạn bè / tài khoản | #43558/#45356: マイページ lưu và hiển thị nguyên emoji ở 会社・組織名 | Pass |
| LoanTT | NEW-856 | Emoji ở thông tin bạn bè / tài khoản | #43558: 宛名の自動入力 lưu và hiển thị nguyên emoji tên người nhận hoá đơn | Pass |
| LoanTT | NEW-857 | Emoji ở thông tin bạn bè / tài khoản | #43558: System Admin tìm ở 「ユーザーリスト」 với từ khoá có emoji — không lỗi 500/3988; từ khoá quy về '?' như cột ut… | Chưa có kết luận |
| LoanTT | NEW-1012 | Emoji ở thông tin bạn bè / tài khoản | #45544: chat 1:1 panel 友だち情報 lưu メールアドレス/電話番号/都道府県 có emoji — không 500 và giữ nguyên emoji sau khi tải lại | Pass |
| LoanTT | NEW-1013 | Emoji ở thông tin bạn bè / tài khoản | #45546: lọc 友だちリスト theo メールアドレス/携帯電話 bằng từ khoá emoji (=, 含む, 含まない, ≠ ở AND/OR và ô tìm tự do) — không khớp… | Chưa có kết luận |
| LoanTT | NEW-1014 | Emoji ở thông tin bạn bè / tài khoản | #493 rà ngang: import CSV 友だち情報 có email/電話番号/都道府県 chứa emoji — không 500, giữ nguyên emoji; dòng không emoji… | Pass |
| LoanTT | NEW-1015 | Emoji ở thông tin bạn bè / tài khoản | #493 rà ngang: khách đặt lịch サロン/レッスン/イベント điền thông tin liên kết 友だち情報 (email/電話番号/都道府県) có emoji — đặt lị… | Chưa có kết luận |
| LoanTT | NEW-1017 | Emoji ở thông tin bạn bè / tài khoản | #45546 segment 一斉配信: điều kiện メールアドレス/携帯電話 có emoji ở AND/OR — số đối tượng và danh sách người nhận không gồ… | Pass |
| LoanTT | NEW-1018 | Emoji ở thông tin bạn bè / tài khoản | #493 rà ngang: action 「友だち情報」 đổi メールアドレス/電話番号/都道府県 sang giá trị có emoji (chạy từ 1:1チャット) — không 500, giữ… | Chưa có kết luận |
| LoanTT | NEW-1019 | Emoji ở thông tin bạn bè / tài khoản | #493 rà ngang: khách mua 商品販売 (thẻ Stripe) điền thông tin liên kết 友だち情報 có emoji — thanh toán xong không 500… | Chưa có kết luận |
| LoanTT | NEW-849 | Đăng nhập, template, khác | #45155 XSS-N1: mở thẳng URL trang lịch sử trả lời form của friend — tiêu đề form, tiêu đề câu hỏi, câu trả lờ… | Pass |
| HaoDTB | NEW-1424 | CSV, sao chép dữ liệu | #45437 Import CSV (CSV管理) gắn tag đã đầy: friend vượt giới hạn không được gắn tag, 「タグ履歴」 ghi dòng 「制限到達」 với… | Pass |
| ThanhNTP | NEW-1507 | Kiểm lại bug tìm ra trên staging (#47143) | #47143 Nâng gói スタンダード→プロ trả bằng 銀行振込 khi đang chờ chuyển khoản gia hạn (còn hạn / quá hạn 30 ngày): không… | Fail |
| ThanhNTP | NEW-1509 | Kiểm lại bug tìm ra trên staging (#47228, #47229) | #47228/#47229 Đổi sang thẻ khi đang chờ cấp tài khoản chuyển khoản gia hạn: modal 「振込口座が発行されました」 của hợp đồng… | Pass |
| ThanhNTP | NEW-1511 | Kiểm lại bug tìm ra trên staging (#47240) | #47240 Màn 「料金プランのアップグレード」 nâng gói スタンダード→プロ của hợp đồng đã hết hạn (năm / tháng): 「次回決済日までの日数」 = 0日, 「請求金額… | Pass |
| ThanhNTP | NEW-1512 | Kiểm lại bug tìm ra trên staging (#47238) | #47238/#311 biên: nâng gói スタンダード→プロ khi đang chờ chuyển khoản gia hạn, hạn hợp đồng đã quá hơn 7 ngày nhưng… | Fail |
| ThanhNTP | NEW-455 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | Gọi trực tiếp endpoint hoàn tiền / dữ liệu 年次決済 bằng tài khoản không phải System Admin trả 403 JSON, không tạ… | Pass |
| ThanhNTP | NEW-457 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | Huỷ chuyển khoản hợp đồng của user khác qua endpoint bị từ chối 403, hợp đồng và charge không đổi | Pass |
| ThanhNTP | NEW-458 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | Đổi thẻ / tái ký đổi thẻ cho hợp đồng của user khác qua endpoint bị từ chối 403 trước khi gọi Univapay | Pass |
| ThanhNTP | NEW-398 | Thanh toán, hợp đồng | Admin đổi đơn 単品 sang 返金済み chỉ trên エルメ (không gọi cổng thanh toán) từ 注文詳細 | Pass |
| QuyenD | NEW-1023 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45480 (bug 5325): xoá lịch レッスン予約 bằng mã — mã chỉ đến qua mail đúng admin, response gửi mã không chứa mã; m… | Pass |
| QuyenD | NEW-1024 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45480 (bug 5325): API gửi mã xoá lịch lesson — không lộ mã; khác bot 403, không tồn tại 404, thiếu id 400; s… | Pass |
| QuyenD | NEW-1336 | Thanh toán, hợp đồng | #6256 商品販売 bản cũ: hoàn tất thanh toán Stripe lấy người mua theo u_code ở server — request của trang với line… | Chưa có kết luận |
| QuyenD | NEW-1337 | Thanh toán, hợp đồng | 商品販売 v2: sản phẩm bị admin xoá khi khách đang ở bước xác nhận đơn (Stripe) ⇒ bấm mua báo 「この商品ページはすでに削除されています… | Pass |
| QuyenD | NEW-1338 | Thanh toán, hợp đồng | #665 Hồi quy thanh toán Stripe hợp lệ 商品販売 (v2 và bản cũ) sau khi thêm kiểm khách: sản phẩm dùng thử, sản phẩ… | Chưa có kết luận |
| TrangNQ | NEW-1029 | Chat nhóm (グループチャット) và link mở hội thoại | グループチャット #495: bộ lọc 「全てのグループ（非表示除く）」 mặc định không hiện nhóm đã ẩn; 「非表示中」 chỉ hiện nhóm đã ẩn với mục 「再表… | Pass |
| TrangNQ | NEW-1030 | Chat nhóm (グループチャット) và link mở hội thoại | グループチャット #495: 「非表示」 nhóm — huỷ hộp xác nhận không đổi gì; đồng ý thì nhóm rời 「全てのグループ（非表示除く）」, xuất hiện ở… | Pass |
| TrangNQ | NEW-1031 | Chat nhóm (グループチャット) và link mở hội thoại | グループチャット #495: 「再表示」 ở bộ lọc 「非表示中」 — API nhận đúng id của nhóm được chọn, nhóm về 「全てのグループ（非表示除く）」 và giữ s… | Pass |
| TrangNQ | NEW-1032 | Chat nhóm (グループチャット) và link mở hội thoại | グループチャット #495: 「ブロック」 nhóm — nhóm rời màn グループチャット, bỏ chặn được ở /basic/chat-v3; thành viên là friend 1:1 k… | Pass |
| TrangNQ | NEW-1033 | Chat nhóm (グループチャット) và link mở hội thoại | グループチャット #496: menu 「…」 của nhóm KHÔNG có 「共有リンクをコピー」 (共有リンク chỉ 1:1); đối chứng link 1:1 của friend vẫn hoạt… | Pass |
| TrangNQ | NEW-1034 | Chat nhóm (グループチャット) và link mở hội thoại | Đối chứng #495: menu và chức năng chat 1:1 (/basic/chat-v3, 非表示中の友だち) không đổi — chia sẻ link, ẩn/再表示, chặn/… | Pass |
| TrangNQ | NEW-1035 | Chat nhóm (グループチャット) và link mở hội thoại | #495 cô lập dữ liệu giữa bot: thao tác 非表示/再表示/ブロック của màn nhóm với nhóm thuộc bot của chủ khác không làm đổ… | Pass |
| TrangNQ | NEW-1044 | Chat nhóm (グループチャット) và link mở hội thoại | Chat-v3 #497: hội thoại nhóm bị mình chặn có nút 「ブロック解除」 cạnh banner 「ブロックしています」 — bỏ chặn xong nhóm về グループ… | Pass |
| TrangNQ | NEW-1045 | Chat nhóm (グループチャット) và link mở hội thoại | #45555 /basic/friendlist/unblock-friend: listLineId sai kiểu hoặc có id không phải số nguyên dương ⇒ 400 「lis… | Pass |
| TrangNQ | NEW-1047 | Chat nhóm (グループチャット) và link mở hội thoại | Chat-v3 #498: link 「名前」 ở màn 予約 slot (/basic/chat-v3?line_id=<id>) mở đúng hội thoại; ?line_id chữ/markup/mả… | Pass |
| TrangNQ | NEW-1050 | Chat nhóm (グループチャット) và link mở hội thoại | #500: link hội thoại ẩn, đổi bộ lọc, xác nhận đã đọc, tải trang sau; link nhóm/1:1 vừa ẩn vừa chặn mở đúng và… | Pass |
| TrangNQ | NEW-1051 | Chat nhóm (グループチャット) và link mở hội thoại | #45577 (#501) グループチャット: nhóm BỊ CHẶN (không ẩn) chỉ vào danh sách khi mở bằng ?line_id — đứng đầu, được chọn,… | Pass |
| TrangNQ | NEW-1052 | Chat nhóm (グループチャット) và link mở hội thoại | #45581 (#502) グループチャット gửi tin qua endpoint chat-v3: chữ/sticker/media tới nhóm thường gửi đúng 1 tin tới đún… | Pass |
| TrangNQ | NEW-1038 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45251/#41229 màn Template V2: lưu tin 「パネル・ボタン」 khi request mang id panel hoặc id nút của bot khác — bị từ c… | Pass |
| TrangNQ | NEW-1040 | Đăng nhập, template, khác | Hồi quy #496 màn Template V2: sửa panel/nút, thêm panel mới, nhân bản panel (コピー) có ảnh và nút rồi lưu — vẫn… | Pass |
| NganNT | NEW-801 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | Chủ bot xoá bot đang chọn — vẫn dùng được trang quản trị, không bị chặn quyền | Pass |
| NganNT | NEW-971 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #43708: trang xem log /error/logs không còn — xem, tải, xoá file qua tham số đều 404 và file không bị xoá | Pass |
| NganNT | NEW-972 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45153 AC-H10: init-data-list-bot và bill-item-* chặn khách, giữ luồng owner | Pass |
| NganNT | NEW-974 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45161 AC-L2: /ajax/check-file-exist — khách bị chặn, người đã đăng nhập không dò được file ngoài thư mục cho… | Chưa có kết luận |
| NganNT | NEW-1390 | Phân quyền: dùng dữ liệu của bot / tài khoản khác | #45153: Bảy route test/debug đã xoá; notify-exception-chat11 công khai và giới hạn số lần gọi | Pass |
| NganNT | NEW-1326 | Thanh toán, hợp đồng | #46276–#46280 Hồi quy luồng thật sau khi thêm kiểm chủ: chủ hợp đồng xem 契約情報, gắn bot vào 枠 trống, 接続解除/一括解除… | Chưa có kết luận |
| NganNT | NEW-1423 | CSV, sao chép dữ liệu | #44615 データコピー: sau khi copy từ bot nguồn sang bot đích hoàn tất, modal 「データコピーが完了しました」 hiện thông tin của bot… | Pass |

## 8. TC đúng là chỉ chạy được ở local, nhưng chưa có pass / fail ở môi trường nào (33 TC)

| Member | TC | Nội dung |
|---|---|---|
| AnhPTN | NEW-790 | landing:insert_google_sheet: bot bị thu hồi token thì bỏ các landing còn lại của bot đó, bot khác vẫn ghi she… |
| AnhPTN | NEW-792 | app:create-google-sheet: token Google bị thu hồi thì kết nối chuyển REVOKED, không bị chọn lại mỗi phút; liên… |
| AnhPTN | NEW-852 | #45230 B5: 4 callback OAuth Google Sheet nhận code bị Google từ chối (code giả, code đã dùng ⇒ invalid_grant)… |
| AnhPTN | NEW-853 | #45230 B5: Job thử lại ghi Google Sheet của salon gặp token bị thu hồi ⇒ đóng bản ghi lỗi ngay lần đầu, tắt đ… |
| AnhPTN | NEW-1296 | #46236 Thêm LINE公式アカウント: ở màn thất bại (bot nháp bị xoá/hết giờ chờ quét QR) bấm 「ステップ1に戻って再設定」 quay về Step… |
| AnhPTN | NEW-1361 | #6281 Các màn hợp đồng/hoá đơn/thêm bot/ASP hiện lỗi server khi route cấp tài khoản trả 403/404 (thao tác ở t… |
| CucDTK | NEW-1002 | #45235 D-59/60: upload ảnh ở 「フォーム編集」 vượt giới hạn PHP ⇒ 422 kèm file=null và thông báo thử lại; ảnh hợp lệ… |
| ThanhNTP | NEW-230 | Chờ chuyển khoản gia hạn mà hạn đã qua 1 ngày: huỷ qua đổi kỳ ⇒ về lỗi thanh toán (延滞中) với hạn cũ; nhập thẻ… |
| ThanhNTP | NEW-446 | Header Authorization khi có cấu hình UNIVAPAY_WEBHOOK_AUTH_TOKEN: thiếu/sai bị 401, đúng (có hoặc không tiền… |
| ThanhNTP | NEW-1163 | Webhook STORE Lesson hợp lệ xác minh charge và cập nhật booking đúng một lần |
| QuyenD | NEW-55 | Tái hiện #43556: token Google còn hạn (chuỗi JSON trong DB) — lệnh gia hạn tạo watch channel mới, không còn l… |
| QuyenD | NEW-56 | Token Google đã hết hạn: lệnh gia hạn tự làm mới token rồi tạo watch channel, lưu token mới kèm refresh_token |
| QuyenD | NEW-783 | Job xoá event Google gặp403 mất quyền: không tự retry, đóng bản ghi lỗi như base |
| QuyenD | NEW-784 | Worker chạy với APP_KEY khác web: job xoá event Google không giải mã được token, không xoá event, ghi lỗi rõ… |
| QuyenD | NEW-915 | #41345 So khớp JSON get-list-time-booking giữa base và nhánh trên cùng DB với ma trận tham số FE (trừ cấu hìn… |
| QuyenD | NEW-1109 | #45154 T05-12: BookingCallerService verify LINE cache + Chatwork fallback chống lặp |
| QuyenD | NEW-1118 | #45154 T05-21: Unit và mutation BookingCallerServiceTest 26+2 toSql, BookingEventQaRound2Test 9/9 |
| QuyenD | NEW-1293 | #46127 Khách huỷ ngay booking salon khi Google Sheet lỗi: huỷ vẫn thành công, màn báo đã huỷ, Google event và… |
| QuyenD | NEW-1391 | #45154 Huỷ lịch đặt cũ qua trang mở bằng link ?userId=: trong 24 giờ huỷ được; trang để quá 24 giờ (caller_to… |
| TrangNQ | NEW-65 | Lệnh --apply chỉ sửa template voice có duration NULL/≤0, không đụng template hợp lệ hoặc loại khác |
| TrangNQ | NEW-863 | #45169 XSS-L2: URL địa chỉ sự kiện dạng scheme không phải http/https (hoa/thường lẫn lộn, có khoảng trắng/ký… |
| TrangNQ | NEW-880 | #42269 Lưu template イメージマップ mới (ảnh chọn từ server media, có cài vùng) khi server media treo: báo lỗi trong… |
| TrangNQ | NEW-917 | #42241 Chat 1:1 gửi ảnh khi LINE trả 500 ⇒ HTTP 502 hoặc 424 (cả hai Đạt), alert lỗi gửi kèm câu nhắc kiểm tr… |
| TrangNQ | NEW-920 | #42532 Chat 1:1 「テンプレート送信」 template nhóm khi LINE push treo 45 giây ⇒ push bị cắt ≈30 giây, response 200 + cờ… |
| TrangNQ | NEW-1021 | #45548: nút template legacy5/6/7 giữ action sau sửa; chặn nút thiếu action ở UI và API |
| TrangNQ | NEW-1277 | #41236 F-51 migration 2026_11_17_100000: tạo đúng 2 index (bot_id, msg_kind, id) ở messages_v2s/messages trên… |
| TrangNQ | NEW-1303 | #46249 アクション Chat 1:1 gửi tin hợp lệ nhưng LINE từ chối: HTTP 424, màn báo lỗi gửi, không báo thành công, lịc… |
| TrangNQ | NEW-1363 | #33315 JOB text riêng kết bạn gửi lỗi rồi gửi lại: giữ nguồn và lịch sử, không gửi trùng |
| TrangNQ | NEW-1370 | #33315 App LME: text riêng kết bạn gửi lỗi rồi gửi lại giữ đúng nội dung, trạng thái và nguồn |
| TrangNQ | NEW-1375 | #33315 JOB lỗi dựng source text riêng: fallback lưu cũ, cảnh báo, không ảnh hưởng gửi LINE |
| NganNT | NEW-762 | API khung giờ tuần (đúng request FE) trên lịch dữ liệu lớn: JSON trả đủ và khớp khung hiển thị, kích thước hợ… |
| NganNT | NEW-1049 | #45407: job gửi thông báo PC qua push-notify; kiểm allowlist, khoá nội bộ và xử lý lỗi |
| NganNT | NEW-1332 | #46276–#46279 Màn hợp đồng/枠 khi route cấp tài khoản trả 403/404 (thao tác ở tab cũ sau khi dữ liệu đã đổi ở… |
