<!-- source: §9 "Main cases" của 05-review-report-45153 / 45161 / 45166 / 42266 / 41717 / 41529 (folder này) + 06-main-cases.41718.md (folder 45229-B); #45186 chọn mới hôm nay. Kết quả lấy từ MCP LME TEST STUDIO task #560 testcase_list (1.449 TC) ngày 2026-12-09; kết quả prd cập nhật 2026-12-10 từ run_list(env=prd) + run_get 14 lượt chạy prd (9315 · 9351 · 9356–9361 · 9363–9365 · 9367 · 9369 · 9372 · 9373). -->

# 16 — Main case từng task của NganNT (release production 09/12/2026)

**Cách đọc**
- **Main case** = tập TC nhỏ nhất mà fail 1 case là không release / phải rollback. 7 task lấy nguyên §9 của report đã duyệt; riêng #45186 chưa có report nên chọn mới ở đây.
- **Kết quả tới 10/12**: lượt mới nhất trên Studio. "AI skip" = runner bỏ qua, chưa có kết luận. Phần `prd: …` / **Đạt prd** lấy từ các lượt chạy env prd (giờ VN); không ghi gì về prd = chưa có lượt prd.
- ✅ trước mã TC = **Đạt trên prd** (lượt prd mới nhất là Đạt, manual hoặc AI).
- **Loại TC** = cách kiểm chứng của TC, lấy theo nhóm TC trên Studio (`tc_group`); TC chưa push / mới push lấy cột `Nhóm` + `Surface` ở §7 report. `UI` = thao tác trên màn hình (web / trang khách LIFF / app LINE) · `API` = gửi request thẳng tới endpoint · `JOB` = job / lệnh nền · `MCP` = gọi tool qua MCP · `DATA` = kiểm dữ liệu DB · `(log)` = kết luận bằng log prd (cần Dev lấy log).
- **Slot `B1`–`B6`** (còn nhắc trong ghi chú dưới bảng / mục 2) = vai trò của TC trong bộ main case task fix bug: `B1` tái hiện bug · `B2` trigger khác · `B3` nhánh sát chỗ sửa Dev nói "không đổi" · `B4` nơi gọi khác của hàm dùng chung · `B5` dữ liệu tạo trước bản fix · `B6` môi trường khách gặp (prd).
- **Prd sau release**: `Bắt buộc` = chạy trên production ngay sau release (theo cột "Sau release" của §9). Còn lại không cần chạy trên prd.
- `Chưa có trên Studio` = TC đề xuất ở §7 report, chưa push lên task #560. Phải push hoặc chạy theo nội dung trong report.

## 1. Tóm tắt

| Task con → ticket | Nội dung fix | Main case | Prd bắt buộc | Chưa có trên Studio | ✅ Đạt prd (tới 10/12) |
|---|---|---|---|---|---|
| T3 #45233 → #45153 | Route public / debug / thiếu middleware | 12 | 3 | 2 | 3 · bắt buộc 1/3 |
| T3 #45233 → #45161 | API nội bộ (KEY_CERTIFICATION_API) | 9 | 2 | 1 | 3 · bắt buộc 1/2 |
| T3 #45233 → #45166 | Log & secret | 9 | 1 | 2 | 0 · bắt buộc 0/1 |
| T3 #45233 → #43708 | /error/logs công khai | — | — | — | — |
| T15 #45245 → #45186 | Undefined index filterFriendOrAnd | 3 | 1 | 0 | 3 · bắt buộc 1/1 |
| T15 #45245 → #42266 | Deadlock token MCP OAuth | 6 | 2 | 2 | 0 · bắt buộc 0/2 |
| T15 #45245 → #41717 | Timeout khung giờ salon | 5 | 2 | 1 | 1 · bắt buộc 0/2 |
| T15 #45245 → #41529 | Hết bộ nhớ API khung giờ salon | 4 (3 dùng chung #41717) | 2 (dùng chung) | 1 (dùng chung) | 1 (dùng chung) · bắt buộc 0/2 |
| T15 #45245 → #41718 | Packets out of order | 5 | 1 | 2 | 0 · bắt buộc 0/1 |

#43708: Sheet để Reject cả 3 cột (đã fix trước đó) → không có main case.

## 2. Việc cần làm trước / ngay khi release

| # | Việc | Lý do |
|---|---|---|
| 1 | Push các TC `Bắt buộc` còn chưa có trên Studio: TC-ENV003-01 (#45153) · TC-ENV003-03 (#45161) · TC-ENV003-04 (#45166) · TC-ENV001-01 (#42266) · TC-ENV003-01 (#41717) · TC-ENV003-02 (#41718) | 6/12 main case bắt buộc trên prd chưa có trên Studio (TC-FUNC001-09 đã push 09/12 = NEW-1545) → member không ghi được kết quả lên tool |
| 2 | Đổi ID 1 trong 2 TC đang cùng tên **TC-ENV003-01** (#45153 allowlist push-notify · #41717 log 7 ngày) trước khi push | Push dùng `client_ref = TC No.` → TC thứ 2 bị bỏ qua |
| 3 | #41718 slot B5: Dev / DBA đối soát dữ liệu ca lỗi prd (`line_user_id = 62856142`, `bot_id = 108684`) | §2 của 06-main-cases.41718 ghi "chạy 1 lần trước release" — chưa thấy kết quả |
| 4 | Hẹn Dev lấy log prd ngày thứ 7 (16/12) cho 4 TC đếm exception: TC-ENV001-01 · TC-ENV003-01 (#41717) · TC-ENV003-02 · slot B6 của #45186 | Exception chỉ thấy trên prd, member không tự đọc log server |

---

## 3. T3 #45233 → #45153 — Route public / debug / thiếu middleware

Nguồn: [05-review-report-45153.md](05-review-report-45153.md) §9.

| # | TC | Loại TC | Nội dung kiểm | Kết quả tới 10/12 | Prd sau release |
|---|---|---|---|---|---|
| 1 | NEW-651 | API | Khách chưa đăng nhập gọi route /ajax ghi dữ liệu → 401, DB không đổi | Đạt staging (AI 05/12) · prd: AI skip 10/12 — cần người gọi API ghi dữ liệu bằng phiên khách | Không |
| 2 | NEW-654 | API | `/command` + route debug / test trả 404; `/updateTable` không sửa được bảng users | Đạt staging (ngannt 07/12) · prd: AI skip 10/12 — route debug, cần người kiểm | Không |
| 3 | NEW-1010 | API | push-notify khi đã cấu hình allowlist: người gọi ngoài danh sách 403, IP trong danh sách / khoá nội bộ được nhận | Chỉ local: Đạt 21/11 | Không — prd kiểm ở #12 |
| 4 | ✅ NEW-798 | UI | Staff bị thu hồi quyền khi đang mở màn → ajax kế tiếp 403 「この権限は許可されていません。」 | **Đạt prd** (anhptn 09/12) · Đạt staging (anhptn 03/12) | Không |
| 5 | NEW-1315 | UI | Tab 友だちリスト mở sẵn của staff bị thu hồi: lọc / tìm → 403, xoá dữ liệu đã tải, báo quyền | Đạt staging (ngannt 07/12) · prd: AI skip 10/12 — thiếu tài khoản staff để thu hồi quyền | Không |
| 6 | ✅ NEW-667 | UI | Bộ lọc 友だちリスト / 一斉配信: mở modal, đếm số người, lưu bộ lọc khi đã đăng nhập | **Đạt prd** (ngannt 09/12) · Đạt staging (haodtb 04/12) | **Bắt buộc** |
| 7 | NEW-662 | API | Endpoint public không đòi đăng nhập: webhook LINE, liff-access, huỷ đơn định kỳ LIFF, slot / thanh toán, đăng ký affiliater | Đạt staging (AI 05/12) · prd: AI skip 10/12 — cần người kiểm endpoint public | **Bắt buộc** |
| 8 | ✅ NEW-1314 | UI | Phiên chưa / không còn bot: アカウント一覧, thêm bot, マイページ dùng được; mở màn của bot thì về アカウント一覧, không câu báo | **Đạt prd** (anhptn 09/12) · Đạt staging (ngannt 07/12) | Không |
| 9 | TC-FUNC001-10 | UI | 2 nút mở LP / form thanh toán ở 「アフィリエイトセンター設定」 mở đúng trang (make_encode chỉ nhận whitelist) | Chưa có trên Studio | Không |
| 10 | NEW-1290 | API | 147 route cấp tài khoản bỏ check_bot_member: gọi bằng id tài khoản khác đều bị từ chối | Chỉ local: Đạt 19/11 | Không |
| 11 | NEW-799 | UI | Staff đã bị thu hồi mở lại trang bằng URL → về アカウント一覧 kèm 「この権限は許可されていません。」 | Đạt staging (anhptn 03/12) · prd: AI skip 10/12 — staff test chưa được cấp quyền làm tiền điều kiện | Không |
| 12 | TC-ENV003-01 (#45153) | JOB | Sau deploy: vận hành đặt allowlist theo IP job → job vẫn tạo thông báo PC; máy ngoài (kể cả giả X-Forwarded-For) 403 | Chưa có trên Studio | **Bắt buộc** — đặt sai IP là mất toàn bộ thông báo PC |

## 4. T3 #45233 → #45161 — API nội bộ (KEY_CERTIFICATION_API)

Nguồn: [05-review-report-45161.md](05-review-report-45161.md) §9.

| # | TC | Loại TC | Nội dung kiểm | Kết quả tới 10/12 | Prd sau release |
|---|---|---|---|---|---|
| 1 | NEW-657 | API | 8 API nội bộ từ chối khoá sai / rỗng / thiếu / `true` / mảng / số | Đạt staging (AI 05/12) · prd: AI skip 10/12 — cần người kiểm khoá sai / `true` / mảng | Không |
| 2 | NEW-974 | API | check-file-exist: khách 401; người đã đăng nhập không dò được file ngoài thư mục media | **Chưa chạy được** (AI skip local 04/12) | Không |
| 3 | NEW-659 | API | upload_image_common từ chối path ngoài allow-list, đuôi không phải ảnh, file giả ảnh | Chỉ local: Đạt 13/11 | Không |
| 4 | NEW-417 | API | `.env` trống khoá → API nội bộ từ chối kèm Chatwork, web vẫn chạy | Local Đạt · staging member skip (03/12) | Không |
| 5 | NEW-656 | API | Khoá đúng: setting-action-friend-info-date / start-scenario-api xử lý như cũ; log không ghi khoá | Chỉ local: Đạt 21/11 | Không |
| 6 | ✅ NEW-1546 (TC-MEDIA001-01) | UI | Upload ảnh template 画像 / image map / パネル・ボタン スタンダード qua server ảnh, bạn bè nhận đúng ảnh | **Đạt prd** (ngannt 09/12) · push Studio 09/12 | Không |
| 7 | ✅ NEW-975 | UI | Tin chữ / ảnh / postback của bạn bè đi qua job → API nội bộ: hiện realtime ở 1:1チャット, ảnh xem được, action chạy | **Đạt prd** (trangnq 09/12) · local + staging AI skip (cần app LINE thật) | Không — prd kiểm ở #9 |
| 8 | ✅ NEW-1545 (TC-FUNC001-09) | UI | 1:1チャット tải ảnh / PDF của tin mới + tin trước release; tin mất file vẫn báo lỗi | **Đạt prd** (ngannt 09/12, chạy lại) · lượt đầu cùng ngày Không đạt: tải ảnh do bạn bè gửi bị lỗi | **Bắt buộc** — dữ liệu cũ chỉ có trên prd |
| 9 | TC-ENV003-03 | JOB | Sau deploy + đặt khoá: tin / ảnh / postback / kịch bản chạy, log không có cảnh báo khoá | Chưa có trên Studio | **Bắt buộc** — khoá web ≠ job là 8 luồng ngừng |

Thêm: **TC-DEPLOYLIVE001-02** (chưa có trên Studio) bắt buộc chạy ngay nếu bật cờ `UPLOAD_IMAGE_REQUIRE_KEY` trên prd. Slot B4 xoá sự kiện đặt lịch (`/api/delete-booking-event`) chưa có main case, chờ Dev trả lời §5 I7.

## 5. T3 #45233 → #45166 — Log & secret

Nguồn: [05-review-report-45166.md](05-review-report-45166.md) §9.

| # | TC | Loại TC | Nội dung kiểm | Kết quả tới 10/12 | Prd sau release |
|---|---|---|---|---|---|
| 1 | NEW-660 | API | Log không ghi mật khẩu / token: đăng nhập web + app, đổi mật khẩu ở マイページ, request chậm | Chỉ local: Đạt 02/12 | Không |
| 2 | NEW-977 | UI | Log không ghi mật khẩu đăng ký, mã 2FA, mã đổi email, link kích hoạt, session id | Chỉ local: Đạt 01/12 | Không |
| 3 | NEW-978 | UI | Thiếu `EMAIL_API_TOKEN`: không gửi, không dùng token cũ; khôi phục token thì mail tới | Chỉ local: Đạt 13/11 | Không |
| 4 | NEW-976 | API | Chữ ký job sai bị từ chối, log không có chữ ký / body; ký đúng vẫn qua | Chỉ local: Đạt 13/11 | Không |
| 5 | NEW-1494 (TC-NOTIMAIL001-01) | UI | Mail đăng ký / đặt lại mật khẩu / mã 2FA gửi qua API bằng token .env, tới hộp thư | Local Đạt 06/12 · staging AI skip · prd: AI skip 10/12 — cần email chưa đăng ký / tài khoản 2FA riêng | Không |
| 6 | NEW-59 | JOB | Job gia hạn / đồng bộ Google Calendar salon không log access / refresh token | Chỉ local: Đạt 19/11 | Không |
| 7 | TC-SEC002-06 | UI | Khách đặt salon + trả thẻ UnivaPay TEST: đặt / trả được, log không có token giao dịch | Chưa có trên Studio | Không |
| 8 | NEW-1496 (TC-REGSHARED001-06) | MCP | Qua MCP gửi tin text + tạo / sửa / gửi template text tới F01 | **Chưa có kết luận** (staging AI skip 08/12) · prd: AI skip 10/12 — không kết nối được MCP prd (trang uỷ quyền đòi captcha) | Không |
| 9 | TC-ENV003-04 | UI | Sau deploy `.env` mới: mail thật tới 3 hộp thư, LINE Login, job sáng hôm sau | Chưa có trên Studio | **Bắt buộc** — sai `.env` là mất mail / LINE Login toàn hệ thống (`manual`) |

Slot B3 LINE Login chỉ áp khi Dev xác nhận prd còn dùng LINE Login → dùng NEW-193 (local Đạt 04/12).

## 6. T15 #45245 → #45186 — Undefined index filterFriendOrAnd (chọn mới)

Chưa có report. Pool: 4 TC trên Studio (NEW-765 · 766 · 767 · 768). Loại task: fix bug exception production — API `GET /basic/chat/get-friends` lỗi 500 khi thiếu tham số `filterFriendOrAnd`.

| # | TC | Loại TC | Nội dung kiểm | Kết quả tới 10/12 | Prd sau release |
|---|---|---|---|---|---|
| 1 | ✅ NEW-765 | API | GET danh sách bạn chat chỉ có botIdCurrent + page (thiếu filterFriendOrAnd…) → 200, kết quả giống mặc định màn chat (trước fix: 500) | **Đạt prd** (AI 10/12) · Đạt staging (AI 05/12) | Không — gửi request tay |
| 2 | ✅ NEW-766 | API | Lọc tag khi thiếu filterFriendOrAnd → theo 'or'; gửi 'and' → chỉ bạn có đủ tag | **Đạt prd** (AI 10/12) · Đạt staging (AI 05/12) | Không |
| 3 | ✅ NEW-768 | UI | Màn 1:1チャット: lọc tag 「どれか1つ以上満たす(or)」 / 「すべて満たす(and)」 + 「絞り込み表示」 cho kết quả đúng | **Đạt prd** (ngannt 09/12) · Đạt staging (AI) | **Bắt buộc** — lọc tag ở Chat 1:1 dùng hằng ngày, sai là admin không tìm được hội thoại |

**Không chọn:** NEW-767 (giá trị lạ 'AND' / 'xyz' / mảng không lỗi 500) — request dựng tay, không phải lý do rollback; chạy ở vòng regression. Local Đạt 06/12, staging AI lỗi giữa chừng, prd ✅ Đạt (AI 10/12).

**Slot chưa có TC:** B6 — 7 ngày sau release log prd không còn `Undefined index: filterFriendOrAnd` ở `ConversationService`. Cần Dev lấy log (giống TC-ENV003-0x của các ticket T15 khác).

## 7. T15 #45245 → #42266 — Deadlock token MCP OAuth

Nguồn: [05-review-report-42266.md](05-review-report-42266.md) §9.

| # | TC | Loại TC | Nội dung kiểm | Kết quả tới 10/12 | Prd sau release |
|---|---|---|---|---|---|
| 1 | NEW-684 | API | Tải trộn 60 giây: 10 luồng refresh + 2 luồng gửi lại code đã dùng → không 500, token user khác không bị đụng | Chỉ local: Đạt 03/12 | Không |
| 2 | NEW-770 | UI | Đặt lại mật khẩu → thu hồi mọi refresh token MCP của user (2 client); user khác vẫn dùng được | Local Đạt · staging AI skip 05/12 (cần hộp thư) · prd: AI skip 10/12 — runner không đặt lại mật khẩu trên prd | Không |
| 3 | NEW-769 | API | Gửi lại code đã dùng → chỉ thu hồi token của đúng user + client | Đạt staging (AI 05/12) · prd: AI skip 10/12 — cần người kiểm (gửi lại code đã dùng) | **Bắt buộc** — xác nhận cấp + làm mới token trên prd |
| 4 | NEW-685 | API | Gửi song song cùng 1 refresh token × 5 vòng: mỗi vòng đúng 1 request 200, còn lại 400 invalid_grant | Đạt staging (AI 05/12) · dev từng fail · prd: AI skip 10/12 — runner không gửi race trên prd | Không |
| 5 | TC-SEC002-01 | API | Đặt lại mật khẩu trong lúc 10 luồng đang refresh → sau đó không token cũ nào dùng được | Chưa có trên Studio | Không |
| 6 | TC-ENV001-01 | DATA (log) | 7 ngày sau release không còn deadlock ở `oauth_refresh_tokens`, không 500 ở `/token` `/refresh` | Chưa có trên Studio | **Bắt buộc** (`manual`, chỉ chạy trên prd) |

## 8. T15 #45245 → #41717 — Timeout khung giờ salon

Nguồn: [05-review-report-41717.md](05-review-report-41717.md) §9.

| # | TC | Loại TC | Nội dung kiểm | Kết quả tới 10/12 | Prd sau release |
|---|---|---|---|---|---|
| 1 | NEW-701 | UI | Lịch salon dữ liệu lớn: khách chọn khung tuần, bấm 「予約確定」 → đơn được lưu, không hết thời gian chạy | Local Đạt (quyend tay 22/11) | Không |
| 2 | NEW-702 | UI | Lịch salon dữ liệu lớn dạng tháng: chuyển 3 tháng liên tiếp đều tải xong | Local Đạt (quyend tay 22/11) | Không |
| 3 | ✅ NEW-1413 (TC-FUNC004-01) | API | API khung giờ: 1 và 31 ngày trả khung; 32 ngày bị 422 「表示期間は31日以内で指定してください。」 | **Đạt prd** (AI 10/12) · Local Đạt · staging AI skip 05/12 · bug #46986, #47170 đã Closed | Không |
| 4 | NEW-1414 (TC-FUNC001-02) | UI | Lịch nhận đặt 180 ngày, 14 ngày đầu không có ca: tuần + tháng đi hết phạm vi, không request nào bị 422 | Đạt staging (AI) · prd: AI skip 10/12 — bot test đã kín hạn mức lịch salon, chưa dựng được lịch 180 ngày | **Bắt buộc** — chặn nhầm là khách không đặt được lịch. Không bấm 「予約確定」 → chạy được trên bot test prd |
| 5 | TC-ENV003-01 (#41717) | DATA (log) | 7 ngày sau release không còn exception hết thời gian / hết bộ nhớ ở luồng khung giờ salon | Chưa có trên Studio · ⚠️ trùng ID với #45153 | **Bắt buộc** (`manual`, chỉ chạy trên prd) |

Slot B4 app LME (tạo booking ở ngày thứ 60) chỉ áp khi Dev xác nhận app gọi cùng API khung giờ.

## 9. T15 #45245 → #41529 — Hết bộ nhớ API khung giờ salon

Nguồn: [05-review-report-41529.md](05-review-report-41529.md) §9. 3/4 main case dùng chung #41717 → chạy 1 lần.

| # | TC | Loại TC | Nội dung kiểm | Kết quả tới 10/12 | Prd sau release |
|---|---|---|---|---|---|
| 1 | NEW-762 | API | API khung giờ tuần (đúng request FE) trên lịch dữ liệu lớn: JSON trả đủ, khớp khung hiển thị | Chỉ local: Đạt 04/12 | Không |
| 2 | ✅ NEW-1413 | API | Dùng chung #41717 (#3) | **Đạt prd** (AI 10/12) · Như #41717 | Không |
| 3 | NEW-1414 | UI | Dùng chung #41717 (#4) | Như #41717 · prd: AI skip 10/12 — bot test đã kín hạn mức lịch salon, chưa dựng được lịch 180 ngày | **Bắt buộc** (dùng chung) |
| 4 | TC-ENV003-01 (#41717) | DATA (log) | Dùng chung #41717 (#5) | Chưa có trên Studio | **Bắt buộc** (dùng chung) |

Slot B2b (endpoint thật của exception) và B4 (app) có điều kiện, chờ Dev.

## 10. T15 #45245 → #41718 — Packets out of order

Nguồn: [06-main-cases.41718.md](../2026-11-16_45229-B_t15-exception-salon-du-lieu-lon/06-main-cases.41718.md).

| # | TC | Loại TC | Nội dung kiểm | Kết quả tới 10/12 | Prd sau release |
|---|---|---|---|---|---|
| 1 | TC-DATAREF001-01 | DATA | Xoá từng người + hàng loạt ở ブロックされた友だち khi bạn bè có đơn salon: xoá đủ đơn, bot khác không bị chạm | Chưa có trên Studio | Không |
| 2 | NEW-699 | JOB | Lệnh khôi phục đơn thanh toán quá hạn chạy 2 lượt với đơn salon chờ webhook: exit 0, không lỗi giao thức DB | Chỉ local: Đạt 13/11 · ⚠️ `status_webhook` 3/4 chưa chốt | Không |
| 3 | NEW-700 | JOB | Queue worker: DB đóng kết nối do `wait_timeout` giữa 2 job salon → job sau vẫn xử lý xong | Chỉ local: Đạt 13/11 | Không |
| 4 | NEW-697 | UI | Xoá hàng loạt 30 bạn bè ở ブロックした友だち có đơn salon: xoá đủ, không 500 | Chỉ local: Đạt 13/11 | Không |
| 5 | TC-ENV003-02 | JOB (log) | 7 ngày sau release không còn `Packets out of order` ở 2 câu SQL đọc đơn salon; lệnh chạy đủ 288 lượt / ngày | Chưa có trên Studio | **Bắt buộc** (`manual`, chỉ chạy trên prd) |

Slot B5 (đối soát dữ liệu ca lỗi prd) phải chạy 1 lần trước release — xem mục 2 #3.

---

## 11. Gom lại: việc chạy trên prd sau release (14 = 12 main case + 1 TC có điều kiện + 1 slot chưa có TC)

| # | Task | TC | Loại TC | Có trên Studio | Khi nào | Kết quả prd (tới 10/12) |
|---|---|---|---|---|---|---|
| 1 | #45153 | NEW-662 — endpoint public phía bạn bè không đòi đăng nhập | API | Có | Ngay sau release | AI skip — cần người kiểm |
| 2 | #45153 | ✅ NEW-667 — bộ lọc 友だちリスト / 一斉配信 | UI | Có | Ngay sau release | **Đạt** (ngannt 09/12) |
| 3 | #45186 | ✅ NEW-768 — lọc tag or / and ở 1:1チャット | UI | Có | Ngay sau release | **Đạt** (ngannt 09/12) |
| 4 | #42266 | NEW-769 — cấp + làm mới token MCP | API | Có | Ngay sau release | AI skip — cần người kiểm |
| 5 | #41717 · #41529 | NEW-1414 — lịch salon 180 ngày không bị 422 | UI | Có | Ngay sau release | AI skip — bot test kín hạn mức lịch salon |
| 6 | #45161 | ✅ NEW-1545 (TC-FUNC001-09) — 1:1チャット tải ảnh / PDF tin cũ + mới | UI | Có (push 09/12) | Ngay sau release | **Đạt** (ngannt 09/12, chạy lại; lượt đầu Không đạt) |
| 7 | #45161 | TC-ENV003-03 — tin / ảnh / postback / kịch bản chạy sau khi đặt khoá | JOB | Chưa | Ngay sau release | — |
| 8 | #45166 | TC-ENV003-04 — mail thật, LINE Login, job sáng hôm sau | UI | Chưa | Sau release + sáng 10/12 | — |
| 9 | #45153 | TC-ENV003-01 — allowlist push-notify | JOB | Chưa | Khi vận hành đặt allowlist | — |
| 10 | #45161 | TC-DEPLOYLIVE001-02 — bật cờ `UPLOAD_IMAGE_REQUIRE_KEY` | UI | Chưa | Chỉ khi bật cờ | — |
| 11 | #42266 | TC-ENV001-01 — không còn deadlock token MCP | DATA (log) | Chưa | Ngày thứ 7 (16/12) | — |
| 12 | #41717 · #41529 | TC-ENV003-01 — không còn timeout / hết bộ nhớ khung giờ salon | DATA (log) | Chưa | Ngày thứ 7 (16/12) | — |
| 13 | #41718 | TC-ENV003-02 — không còn Packets out of order | JOB (log) | Chưa | Ngày thứ 7 (16/12) | — |
| 14 | #45186 | (chưa có TC) không còn Undefined index filterFriendOrAnd | — | Chưa | Ngày thứ 7 (16/12) | — |
