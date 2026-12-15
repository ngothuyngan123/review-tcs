<!-- source: MCP LME TEST STUDIO task #560 task_get_report (bugs logged + open) + Redmine REST (con của #45229) + Sheet "Fix bug all" (assign). Lấy 2026-12-03. -->

# Sprint #45229 — Bug đang mở trên Studio (task #560)

- **Bug đang mở trên Studio** = `open` (chưa log Redmine, 25) + `logged` (đã log Redmine, 27). Sắp theo tên member, trong mỗi member theo ngày.
- **Task con** = issue `[PHP Web] Tn …` trên Redmine (#45231 = T1 … #45251 = T21) → **ticket gốc** được giao member trong Sheet "Fix bug all". `⚠️` = tôi tự suy, chi tiết ở mục Ghi chú.
- Bug hồi quy chung (không gắn ticket sprint) → gán member theo phân công tính năng Leader đưa 03/12.
- **Ngày log**: bảng 1 = ngày Studio tạo bug; bảng 2 = ngày tạo issue trên Redmine.

## 1. Bug chưa log Redmine (25)

| # | Member | ID bug Studio | Tiêu đề bug | Task con → ticket gốc | Status Redmine | Ngày log (Studio) |
|---|---|---|---|---|---|---|
| 1 | AnhPTN | 6952 | [Nghi testcase lỗi thời] 解約 bước 2: cắt mật khẩu/bỏ tick thì nút 「解約する」 vẫn bật (spec #42789 luôn bấ… | #45244 T14 → #36612 Enable nút khi paste | Chưa log | 2026-12-01 |
| 2 | AnhPTN | 6999 | TC NEW-731: kịch bản dừng ở bước 3, chưa chấm được hành vi ứng dụng | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-02 |
| 3 | AnhPTN | 7125 | Staging HTTPS: cookie phiên và XSRF-TOKEN không có cờ Secure | #45231 T1 → #45163 Session, CSRF, header | Chưa log | 2026-12-02 |
| 4 | CucDTK | 6886 | 回答後の設定 — #44620 / #45164 Sau revert — lưu 「回答後の設定」 chỉ áp dụng kiểm tra mới cho tag_id | #45235 T5 → #44620 Link media form công khai | Chưa log | 2026-12-01 |
| 5 | CucDTK | 6954 | Cần xác minh chênh lệch số tiền biên lai hợp đồng 1247 | #45250 T20 → #41152 point-settings 契約情報 | Chưa log | 2026-12-01 |
| 6 | CucDTK | 6959 | 4 testcase chưa chấm được — AI nghi: test-bug: Helper mở chat ngay sau lưu template khi chuyển trang còn diễn ra, gây ERR_ABORTED trước… | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-01 |
| 7 | CucDTK | 6964 | Chat 1:1 — nút メディア送信 và tab Basic info ở khung bên phải → 友だち情報 (画像): Friend info SVG không lưu được; HTTP null, alert=png, jpg画像を選択してください。 | #45235 T5 → #45164 Upload & tải file | Chưa log | 2026-12-01 |
| 8 | CucDTK | 6965 | リッチメニュー – upload ảnh (hồi quy): Màn sửa không hiển thị ảnh rich menu vừa lưu | #45235 T5 (cả nhóm, không gắn ticket) | Chưa log | 2026-12-01 |
| 9 | CucDTK | 6967 | Báo cáo: số liệu/kết quả khác mong đợi | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-01 |
| 10 | CucDTK | 7002 | [Nghi testcase lỗi thời] QR 外部通知: expected đòi báo lỗi khác F-62 | #45250 T20 → #41309 liff-access QR | Chưa log | 2026-12-02 |
| 11 | CucDTK | 7006 | [Nghi testcase lỗi thời] Upload JPG lỗi còn đòi câu báo server | #45235 T5 → #44620 Link media form công khai | Chưa log | 2026-12-02 |
| 12 | CucDTK | 7007 | [Nghi testcase lỗi thời] 回答後の設定 còn đòi chỉ kiểm tag_id | #45235 T5 → #44620 Link media form công khai | Chưa log | 2026-12-02 |
| 13 | HaoDTB | 6948 | ステップ 手動変更/強制停止 ở 友だち詳細: 手動停止履歴 số dòng=0 | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-01 |
| 14 | HaoDTB | 6949 | Panel 1:1チャット 友だち情報: panel タグ hiện đủ tag của U1 (1 tag, thiếu 1) | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-01 |
| 15 | HaoDTB | 6962 | Thông tin friend — thiết lập trường (友だち情報管理): 生年月日 保存 HTTP null | #45237 T7 → #44842 国内住所 trường mặc định | Chưa log | 2026-12-01 |
| 16 | LoanTT | 6865 | Form liên kết hồ sơ: 回答一覧 không giữ emoji trong email và hiển thị 都道府県 khác 「東京都」 đã chọn | #45236 T6 → #43558 Emoji / collation | Chưa log | 2026-12-01 |
| 17 | LoanTT | 6956 | Form/tag: thông báo giữ hai dòng và dấu nháy | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-01 |
| 18 | LoanTT | 6957 | Form/tag: chặn tên trùng với thông báo đã dùng | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-01 |
| 19 | LoanTT | 6968 | TC NEW-1416: kịch bản dừng ở bước 6, chưa chấm được hành vi ứng dụng | #45236 T6 → #43558 Emoji / collation | Chưa log | 2026-12-01 |
| 20 | PhapBT | 6792 | Chat web mobile: /login-mobile, /chat-mobile trả 404 (route web mobile cũ bị tắt ở #45935) | ⚠️ #45232 T2 → #45152 Mobile app (login, JWT, web mobile) | Chưa log | 2026-11-30 |
| 21 | PhapBT | 7005 | [Nghi testcase lỗi thời] Chat web mobile còn đòi route đã bỏ | ⚠️ #45232 T2 → #45152 Mobile app (login, JWT, web mobile) | Chưa log | 2026-12-02 |
| 22 | TrangNQ | 6870 | Chat 1:1: URL friend_id không giữ đúng hội thoại hoặc phạm vi bot | #45243 T13 (cả nhóm, không gắn ticket) | Chưa log | 2026-12-01 |
| 23 | TrangNQ | 7014 | Chat1:1: đang tải tin cũ thì bấm hội thoại khác không chuyển | #45243 T13 → #44649 Reply tin: avatar | Chưa log | 2026-12-02 |
| 24 | Chưa có chủ | 6945 | 2 testcase chưa chấm được — AI nghi: Assertion panel/tab タグ đọc trước khi dữ liệu tag render (API xác nhận friend có tag) — test-bug chờ… | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-01 |
| 25 | Chưa có chủ | 6960 | 3 testcase chưa chấm được — AI nghi: test-bug: Lưu trả HTTP 200 nhưng helper đọc body sau redirect làm mất response, đúng Gotcha đã ghi về… | — Hồi quy chung, không gắn ticket | Chưa log | 2026-12-01 |

## 2. Bug đã log Redmine (27)

| # | Member | ID bug Studio | Bug Redmine | Tiêu đề bug | Task con → ticket gốc | Status Redmine | Ngày log Redmine |
|---|---|---|---|---|---|---|---|
| 1 | AnhPTN | 6996 | #47111 | TOP: クイックログイン không tìm thấy user mà tìm kiếm chính đã trả về | — Hồi quy chung, không gắn ticket | New | 2026-12-02 |
| 2 | CucDTK | 6831 | #47045 | [Manual] #43559 — App LME trên iOS nhận push ASP khi affiliater đăng ký qua link công khai thất bại | #45241 T11 → #43559 Thông báo đăng ký affiliate | New | 2026-12-01 |
| 3 | CucDTK | 6953 | #47086 | Ngày kết nối LINE trong danh sách hợp đồng khác màn chi tiết | #45250 T20 → #41152 point-settings 契約情報 | Fix done - Đợi test | 2026-12-01 |
| 4 | CucDTK | 6995 | #47112 | ASP: chi tiết bot thiếu giới thiệu có định dạng | #45241 T11 → #45165 Affiliate / ASP (bảo mật) | Fix done - Đợi test | 2026-12-02 |
| 5 | CucDTK | 7155 | #47208 | CSV管理: xem trước CSV hợp lệ 100 MiB chạy gần 6 phút rồi lỗi 504, không vào được bước import | #45235 T5 → #45164 Upload & tải file | Fix done - Đợi test | 2026-12-03 |
| 6 | CucDTK | 7174 | #47213 | ASP: thông báo đăng ký của chủ A gửi sang bot của tài khoản B | #45241 T11 → #43559 Thông báo đăng ký affiliate | New | 2026-12-03 |
| 7 | CucDTK | 7179 | #47216 | Tải file chat trả 502 với đường dẫn avatar không hợp lệ | #45235 T5 → #45164 Upload & tải file | Reject | 2026-12-03 |
| 8 | HaoDTB | 6750 | #46870 | Tin Chatwork báo request chậm (và mọi tin Chatwork kèm thông tin người dùng) ghi nguyên email đăng nhập | — Leader giao 03/12 (gốc: #45233 T3 → #45166 Log & secret) | New | 2026-11-27 |
| 9 | HaoDTB | 7010 | #47140 | [Manual] #41783 — 情報一覧 tải ổn định và hiển thị đúng với từ 30.000 friend có giá trị 友だち情報 thất bại | #45237 T7 → #41783 友だち情報 情報一覧 | New | 2026-12-02 |
| 10 | LoanTT | 7178 | #47215 | Trang kết quả form trả 404 cho tham số sai kiểu | #45236 T6 → #45155 Form trả lời (bảo mật) | New | 2026-12-03 |
| 11 | LoanTT | 7180 | #47217 | Chọn tất cả friend nhưng bắt đầu kịch bản với danh sách rỗng | — Hồi quy chung, không gắn ticket | New | 2026-12-03 |
| 12 | LoanTT | 6538 | #47218 | 友だちリスト: ẩn/bỏ ẩn friend — 友だちリスト sau ẩn: F2 hiện=false, 検索結果 4人 (trước 5) | — Hồi quy chung, không gắn ticket | New | 2026-12-03 |
| 13 | PhapBT | — (ngoài 500 bug báo cáo trả về) | #45599 | [LME-Studio] Chat web mobile (/login-mobile → chat 1:1): gửi tin chữ luôn báo 「送信エラーです。確認してください。」, tin không gửi/không lưu — /basic/send_mes | ⚠️ #45232 T2 → #45152 Mobile app (login, JWT, web mobile) | Re-open | 2026-11-09 |
| 14 | PhapBT | — (ngoài 500 bug báo cáo trả về) | #46125 | [LME-Studio] [Manual] Không hiển thị màn xác thực mã 2FA trên mobile khi bật xác thực | #45232 T2 → #45152 Mobile app (login, JWT, web mobile) | Feedback | 2026-11-17 |
| 15 | PhapBT | 7011 | #47134 | MCP từ chối token OAuth vừa được web cấp | #45232 T2 → #45157 MCP OAuth | Fix done - Đợi test | 2026-12-02 |
| 16 | PhapBT | — (ngoài 500 bug báo cáo trả về) | #47172 | MCP OAuth: thiếu code_verifier trả HTTP 404 thay vì lỗi kiểm tra dữ liệu | #45232 T2 → #45157 MCP OAuth | Fix done - Đợi test | 2026-12-02 |
| 17 | QuyenD | — (ngoài 500 bug báo cáo trả về) | #45409 | [LME-Studio] API khung giờ salon: khoảng1năm/10năm gây500 timeout30giây | #45246 T16 → #41345 API khung giờ salon chậm | Re-open | 2026-11-06 |
| 18 | QuyenD | 6794 | #47069 | Salon P2 (スタッフ数の合計 + 合算する): khung 18:00 vẫn chọn được dù A/B đang dọn dẹp tới 20:00 và C tan ca 19:30 | #45240 T10 → #41706 Khung đặt lịch Salon | Re-open | 2026-12-01 |
| 19 | ThanhNTP | 6748 | #46913 | [Manual] Event LIFF biên: danh sách ngày được tải lại sau khi ngày đang chọn không còn (admin xoá ngày E2 trong lúc khách đang mở trang) — k | #45240 T10 → #43567 Event LIFF | New | 2026-11-30 |
| 20 | ThanhNTP | 6912 | #47060 | [Manual] #41698 Lesson: đặt có Text + Multi action, hủy chỉ Multi action thất bại | #45240 T10 → #41698 Preview action Salon/Lesson | Fix done - Đợi test | 2026-12-01 |
| 21 | ThanhNTP | 6914 | #47061 | [Manual] #41698 Lesson: đặt có Text + Multi action, hủy chỉ Text thất bại | #45240 T10 → #41698 Preview action Salon/Lesson | Fix done - Đợi test | 2026-12-01 |
| 22 | ThanhNTP | 7024 | #47143 | [Manual] #41127: nâng gói スタンダード→プロ khi chờ chuyển khoản gia hạn (status_payment=4) phải khôi phục trạng thái và hạn đúng (tách từ NEW-937)  | #45238 T8 → #41127 Hợp đồng chờ CK gia hạn | Fix done - Đợi test | 2026-12-02 |
| 23 | ThanhNTP | 7182 | #47228 | [Manual] #41127 Đổi kỳ sang thẻ khi chờ cấp tài khoản: hủy charge chuyển khoản và đóng yêu cầu cấp tài khoản thất bại | #45238 T8 → #41127 Hợp đồng chờ CK gia hạn | New | 2026-12-03 |
| 24 | ThanhNTP | 7183 | #47229 | [Manual] #41127 Sau hủy charge chuyển khoản gia hạn: job bỏ qua request đã đóng và không gửi mail thất bại | #45238 T8 → #41127 Hợp đồng chờ CK gia hạn | New | 2026-12-03 |
| 25 | TrangNQ | 6826 | #47029 | [Manual] #44649 App LME — Reply tin do bot mặc định B0 gửi: khung trích dẫn hiển thị đúng tên/avatar bot thất bại | #45243 T13 → #44649 Reply tin: avatar | Fix done - Đợi test | 2026-12-01 |
| 26 | TrangNQ | 6872 | #47068 | Chat 1:1: tải trang tin cũ sau khi sửa hồ sơ người gửi bị trùng tin và sai thứ tự | #45243 T13 → #44649 Reply tin: avatar | Fix done - Đợi test | 2026-12-01 |
| 27 | TrangNQ | 7177 | #47214 | Cài đặt sau trả lời form lưu tag không hợp lệ và báo thành công | #45242 T12 → #45169 Escape Blade/JS | New | 2026-12-03 |

## Ghi chú

- **Studio đếm 27 bug `logged` nhưng báo cáo chỉ trả 500 bug mới nhất** (23 bug `logged`). 4 bug còn lại tôi tìm qua Redmine (issue con #45229, Studio/AI tạo): #45409, #45599, #46125, #47172 — không tra được ID Studio. #47172 tạo 02/12 nhưng không có bản ghi Studio tương ứng (lượt r-8659 không sinh bug cho TC 38494) → có thể Leader AI log thẳng Redmine; 4 bug này có thể không khớp đúng 4 bug Studio còn thiếu.
- **⚠️ #45599, 6792, 7005**: TC không gắn ticket sprint (#45599 gắn #45594, bàn giao #507) → gán PhapBT #45152 vì #45152 có phạm vi "web mobile".
- **#46870**: Leader giao **HaoDTB** ngày 03/12. Bug không thuộc ticket nào của HaoDTB (gốc: chuỗi #46270 → #45233 T3 → #45166 Log & secret) nên cột task con ghi nguồn gốc.
- **#45409**: Leader chốt 03/12 gán **QuyenD** (#45246 T16 → #41345). TC NEW-703 vốn gắn #41717 (NganNT).
- **#47069**: Sheet đang để #41706 = Reject nhưng Redmine Re-open. **#47216**: Redmine đã Reject, Studio chưa cập nhật.
- **#47218** Studio phát hiện 22/11, log Redmine 03/12 · **#46913** 27/11 → 30/11 · **#47069** 30/11 → 01/12.
- Bug Studio chưa log có ~10 cái AI nghi TC lỗi thời / kịch bản dừng giữa chừng (6945, 6952, 6959, 6960, 6968, 6999, 7002, 7005, 7006, 7007) → member xem lại trước khi log.
- Ngoài Studio: Redmine còn #46538 (New, HaoDTB nộp tay — 通知設定 イベント予約), #40166 / #40169 (New, bug cũ gộp vào #41126 của TrangNQ).
