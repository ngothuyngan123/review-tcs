<!-- source: MCP LME TEST STUDIO task #560 — testcase_list + manual_list_cases (staging, prd) lấy 09/12/2026 chiều; cột Prd cập nhật lại 10/12/2026 (manual_list_cases prd); 1.451 TC. Main case chọn theo /pick-maincase (luồng chính · fix trực tiếp · hồi quy). -->
# 17 — Main case theo tính năng · sprint #45229 · release production 09/12/2026

## Cách đọc

- **Main case** = tập TC nhỏ nhất của 1 tính năng mà chỉ cần 1 case fail là không release / phải rollback. Mỗi tính năng chọn theo 3 slot: **luồng chính** chạy trọn · **fix trực tiếp** của sprint trên tính năng đó · **hồi quy** dữ liệu cũ / chỗ dùng chung.
- Chỉ chọn trong 1.451 TC đang có trên Studio task #560. Bỏ TC của ticket Reject; ticket đã revert phần đổi spec chỉ giữ TC kiểm hành vi cũ.
- Cột **Staging** / **Prd** = kết quả mới nhất trên test tool: `Đạt (<người> dd/mm)` · `Đạt (AI dd/mm)` · `FAIL` · `Member skip` · `AI skip …, chưa ai test` · `Chưa test`. Kết quả member nhập tay được ưu tiên hơn kết quả AI. Ô **in đậm** = chưa có kết quả Đạt.
- Cột **Prd** cập nhật 10/12/2026; ô Đạt hiện bằng ✅, vd `✅ (quyend 09/12)` = quyend nhập Đạt ngày 09/12 · `✅ (AI 09/12)` = AI chạy Đạt. `—` = TC chỉ chạy local.
- `Chỉ chạy local` = TC có phạm vi env chỉ `local` trên tool, không có lượt staging / prd.
- Trên prd: chỉ ghi dữ liệu ở bot test nội bộ; case tấn công không chạy lại (xem [15-test-production-theo-member-2026-12-09.md](15-test-production-theo-member-2026-12-09.md) §2).

> ⚠️ **Cần xử lý ngay**
> - **NEW-210** (Broadcast 一斉配信, 「テンプレートを引用して編集する」): **FAIL trên prd** (AI 09/12) — sau 「決定」 màn 「配信メッセージ登録」 chỉ có tên template + 「登録」, không có ô soạn; phải 「登録」 → 「編集」 mới sửa được. Nội dung ký tự đặc biệt vẫn giữ nguyên văn. Staging Đạt (ngannt 02/12). Member cần chạy tay trên prd để kết luận là bug hay bước TC đã cũ.
> - **NEW-558** (Lesson, tin báo có chỗ trống #42270): **Blocked trên prd** (quyend 09/12), ghi "Bên salon ko có chức năng dky chờ chỗ trống" — nhưng TC dựng trên lịch **Lesson** (レッスン予約 có 「空き枠通知」), cần chạy lại trên Lesson. Expected job / gửi ngay vẫn chờ chốt (§6 #1).
> - NEW-1545 (#45161, 1:1チャット tải ảnh / PDF): FAIL trên prd lúc chiều 09/12, ngannt đã nhập lại Đạt trên prd cùng ngày (ô ghi chú trống).
> - **NEW-1114** (#45154, IDOR trang public Salon / Lesson): FAIL trên staging (AI 04/12), nhưng là lỗi có sẵn từ trước sprint (trùng Redmine #42437), member đã skip. Không phải lỗi do bản release này, không chặn release.
> - Main case do AI chọn từ 1.451 TC, **Leader cần soát** — các điểm phân vân ở §6.

## 1. Tổng quan

| Nhóm | Tính năng | TC trên tool | Main case | MC Đạt staging | MC ✅ prd | MC chưa có kết quả staging | Slot thiếu TC |
|---|---|---|---|---|---|---|---|
| 1 | Salon / 面談予約 (đặt lịch) | 172 | 8 | 7 | 7 | **1** |  |
| 1 | Lesson / レッスン予約 | 29 | 5 | 3 | 2 | **1** |  |
| 1 | Event / イベント予約 | 25 | 6 | 5 | 3 | **1** |  |
| 1 | Mua item / 商品販売 + thanh toán phía khách | 38 | 5 | 2 (+2 chỉ local) | 0 | **1** | 1 |
| 1 | QRコードアクション / QR / 流入経路 | 37 | 5 | 4 | 2 | **1** |  |
| 1 | Form trả lời (khách điền + quản trị form) | 77 | 6 | 4 (+1 chỉ local) | 3 | **1** |  |
| 1 | Kết bạn / nhận tin từ LINE (webhook, postback, LIFF access, 友だち追加時設定) | 19 | 4 | 4 | 0 | 0 | 1 |
| 2 | Chat 1:1 / チャット管理 | 118 | 8 | 7 | 8 | **1** |  |
| 2 | Template テンプレート | 40 | 6 | 5 | 5 | **1** |  |
| 2 | Broadcast 一斉配信 | 34 | 5 | 3 | 2 | **2** |  |
| 2 | Scenario ステップ配信 / リマインド | 28 | 5 | 5 | 3 | 0 | 1 |
| 2 | Rich menu | 17 | 4 | 3 | 3 | **1** |  |
| 2 | Friend info 友だち情報 | 46 | 6 | 6 | 6 | 0 |  |
| 2 | Friend list / filter 友だちリスト | 25 | 5 | 5 | 5 | 0 |  |
| 2 | Friend detail 友だち詳細 / memo | 21 | 6 | 5 | 4 | **1** |  |
| 2 | Tag タグ | 15 | 4 | 4 | 4 | 0 | 1 |
| 2 | Trả lời tự động 自動応答 | 11 | 4 | 4 | 4 | 0 |  |
| 2 | Chat nhóm | 23 | 6 | 4 (+1 chỉ local) | 4 | **1** | 1 |
| 2 | Action (modal / lưu action) | 7 | 4 | 4 | 1 | 0 |  |
| 3 | Đăng nhập / 2FA / session / đăng ký / quên MK | 142 | 8 | 6 (+1 chỉ local) | 3 | **1** | 1 |
| 3 | Bot / アカウント一覧 / header / home | 43 | 6 | 6 | 5 | 0 |  |
| 3 | Phân quyền / staff スタッフ | 36 | 6 | 4 | 2 | **2** |  |
| 3 | Thư mục (folder) | 29 | 5 | 5 | 3 | 0 |  |
| 3 | Mypage / tài khoản | 32 | 6 | 3 | 3 | **3** |  |
| 3 | App LME (mobile) + API app | 64 | 6 | 3 (+1 chỉ local) | 1 | **2** | 1 |
| 3 | MCP (OAuth / tool) | 26 | 4 | 2 | 1 | **2** | 2 |
| 3 | Hợp đồng / bill LME (契約・Univapay) | 76 | 6 | 1 (+3 chỉ local) | 1 | **2** | 1 |
| 3 | ASP / affiliate / エルメ紹介 | 68 | 6 | 4 | 2 | **2** | 1 |
| 3 | Phân tích (クロス分析, URL, conversion, CSV, backup) | 58 | 6 | 5 | 4 | **1** |  |
| 3 | System Admin (日次売上…) | 31 | 6 | 5 (+1 chỉ local) | 1 | 0 |  |
| 3 | Hạ tầng: route / API nội bộ / log / job / migration / webhook転送 / thông báo | 64 | 6 | 2 (+3 chỉ local) | 0 | **1** | 1 |
| | **Tổng** | **1451** | **173** | **130** (+13 chỉ local) | **92** | **29** | **12** |

## 2. Nhóm 1 — Tính năng bạn bè LINE dùng nhiều

### 2.1. Salon / 面談予約 (đặt lịch) — 8 main case / 172 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-171 | hồi quy | Khách đặt lịch salon qua trang khách (LIFF) đủ các bước, admin thấy booking 予約確定 | Luồng chính: đặt lịch là thao tác khách dùng nhiều nhất, đi qua create-order (#41712) | Đạt (AI 01/12) | ✅ (quyend 09/12) |
| 2 | NEW-242 | hồi quy | Khách huỷ lịch salon từ 予約履歴 trên trang khách, admin thấy trạng thái huỷ | Luồng chính: huỷ lịch phía khách, chạm fix huỷ chậm #41524 và Sheet #43565 | Đạt (quyend 04/12) | ✅ (quyend 09/12) |
| 3 | NEW-1113 (T05-45154-T05-16) | #45154 | Mở LIFF Salon/Lesson trong app LINE thật và Chrome desktop/mobile, redirect_uri đúng (dùng chung cho Lesson) | Fix trực tiếp: sửa token LIFF; hỏng thì khách không mở được trang đặt lịch | Đạt (quyend 30/11) | ✅ (quyend 09/12) |
| 4 | NEW-385 | #41345 | Lịch tuần trang khách hiển thị đúng khung trống/kín với ca thường, ca qua đêm và booking vắt qua nửa đêm | Fix trực tiếp: viết lại truy vấn khung giờ; sai thì khách đặt nhầm hoặc mất khung | Đạt (quyend 30/11) | ✅ (quyend 09/12) |
| 5 | NEW-11 | #40822 | Lịch tuần bot nhiều dữ liệu: icon loading quay trong lúc tải và tắt khi lưới khung hiện xong | Fix trực tiếp hiệu năng tải khung (#40822, #41345); staging không verify được, prd có dữ liệu thật | Đạt (quyend 27/11) | ✅ (quyend 09/12) |
| 6 | NEW-947 | #45154 | Chủ bot liên kết Google Calendar cho nhân viên (staff > 0): OAuth hoàn tất, token gắn đúng nhân viên, booking mới đồng bộ | Fix trực tiếp: guard OAuth mới không được chặn nhầm luồng liên kết đúng | Đạt (quyend 30/11) | ✅ (quyend 09/12) |
| 7 | NEW-946 | #45154 | Callback OAuth Google Calendar salon với state sửa, thiếu, đã huỷ hoặc phiên người khác bị từ chối, không gắn token | Fix trực tiếp lỗ bảo mật AUTH-M7; case tấn công, không chạy lại trên prd | **Member skip (quyend 04/12)** | ✅ (AI 09/12) |
| 8 | NEW-1414 (TC-FUNC001-02) | hồi quy | Lịch nhận đặt 180 ngày, 14 ngày đầu không ca: tự nhảy tới tuần có ca, đi hết phạm vi tuần/tháng, không request 422 | Hồi quy: trần 31 ngày mới của API khung giờ (#47170) có thể làm FE bị chặn | Đạt (AI 03/12) | **AI skip 09/12, chưa ai test** |

### 2.2. Lesson / レッスン予約 — 5 main case / 29 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-248 | hồi quy | Khách đặt bài học qua trang khách trên app LINE thật, 残り giảm và admin thấy 予約確定 | Luồng chính: đặt lesson là thao tác chính của khách | Đạt (quyend 04/12) | ✅ (quyend 09/12) |
| 2 | NEW-249 | hồi quy | Khách huỷ bài học từ 予約履歴, admin thấy trạng thái huỷ và 残り tăng lại | Luồng chính: huỷ lesson, chạm fix huỷ chậm #42270 (đếm chỗ khung viết lại) | Đạt (AI 30/11) | ✅ (quyend 09/12) |
| 3 | NEW-1114 (T05-45154-T05-17) | #45154 | Trang public Salon/Lesson: id_token sai kèm u_code đúng/sai không xem được booking của U2 (dùng chung Salon) | Fix trực tiếp lỗ IDOR booking; case tấn công, không chạy lại trên prd | **FAIL (AI 04/12)** | **AI skip 09/12, chưa ai test** |
| 4 | NEW-1115 (T05-45154-T05-18) | #45154 | Bước thanh toán Univapay khi đặt Salon/Lesson: get-info-card, customer ID và calendar_type (dùng chung Salon) | Fix trực tiếp guard bước thẻ; hỏng thì lịch trả phí không đặt được, RULE-08 | **Member skip (quyend 04/12)** | **AI skip 09/12, chưa ai test** |
| 5 | NEW-558 | #42270 | Khung kín có khách đăng ký nhận thông báo: khách huỷ thì người chờ nhận tin có chỗ trống | Fix trực tiếp #42270: người chờ phải nhận tin 空き枠; ý 'qua job' chờ Leader chốt (D-13) | Đạt (quyend 30/11) | **Blocked (quyend 09/12)** |

### 2.3. Event / イベント予約 — 6 main case / 25 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-309 | hồi quy | Khách đặt chỗ sự kiện qua trang khách, admin thấy người tham gia trong 参加者 | Luồng chính: đặt sự kiện là thao tác chính của khách | Đạt (AI 04/12) | **AI skip 09/12, chưa ai test** |
| 2 | NEW-310 | hồi quy | Khách huỷ đặt chỗ sự kiện từ 予約履歴, admin thấy trạng thái huỷ | Luồng chính: chủ booking huỷ được, guard IDOR #45154 không chặn nhầm | Đạt (AI 30/11) | ✅ (AI 09/12) |
| 3 | NEW-665 | #45153 | Khách chưa đăng nhập quản trị đặt chỗ sự kiện từ LIFF: tải slot, đặt chỗ, mở thanh toán không bị chặn | Fix trực tiếp đổi middleware route; hỏng thì khách không đặt được sự kiện | Đạt (AI 01/12) | ✅ (AI 09/12) |
| 4 | NEW-885 | #43567 | Event trả phí: mở form thẻ rồi quay lại không F5, dữ liệu không đổi, vẫn đặt tiếp được | Fix trực tiếp lỗi JS #43567 khiến khách không đặt được sự kiện | Đạt (thanhntp 04/12) | ✅ (thanhntp 09/12) |
| 5 | NEW-1108 (T05-45154-T05-11) | #45154 | Booking Event public chặn IDOR: không huỷ, đổi, xoá, cập nhật hay xem được booking của người khác | Fix trực tiếp lỗ bảo mật; case tấn công, không chạy lại trên prd | **Member skip (quyend 04/12)** | **AI skip 09/12, chưa ai test** |
| 6 | NEW-1518 | #47317 | Sau deploy trình duyệt còn cache JS cũ: mở lại/F5 thường vẫn chạy bản mới trang đặt sự kiện LIFF | Hồi quy: JS LIFF event đổi trong sprint; cache bản cũ gây lỗi ngay sau release | Đạt (thanhntp 07/12) | **AI skip 09/12, chưa ai test** |

### 2.4. Mua item / 商品販売 + thanh toán phía khách — 5 main case / 38 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-400 | hồi quy | Khách mở 商品ページ, nhập お客様情報 và tới form thẻ thì dừng | Luồng chính: phần mua chạy được trên staging/prd, không phát sinh tiền thật | Đạt (AI 01/12) | **AI skip 09/12, chưa ai test** |
| 2 | NEW-1338 | #45154 | Thanh toán Stripe 商品販売 v2 và bản cũ (dùng thử, giá lần đầu, thường) tạo đơn/hợp đồng đúng tiền, chạy action, thông báo | Luồng chính: thanh toán hoàn tất ghi đơn; chỉ local, không TC staging/prd nào khác | Chỉ chạy local — skip (AI 04/12) | — |
| 3 | NEW-7 | #45154 | Trong app LINE, khách chưa có u_code bấm mua ở trang sản phẩm v2 được chuyển sang trang nhập thông tin với u_code của mình | Fix trực tiếp get-ucode bắt id_token; hỏng thì khách không mua được | **Member skip (quyend 01/12)** | **Member skip (quyend 09/12)** |
| 4 | NEW-8 | #45154 | API get-ucode: gửi lineId của khách khác không kèm id_token bị 403, không trả u_code | Fix trực tiếp lỗ lấy u_code người khác; case tấn công, không chạy lại trên prd | Đạt (AI 04/12) | **AI skip 09/12, chưa ai test** |
| 5 | NEW-939 | #45158 | Webhook Univapay store của 商品販売 và イベント予約 hợp lệ vẫn ghi nhận thanh toán như trước (chỉ local) | Fix trực tiếp: xác minh webhook mới không được từ chối thanh toán thật; chỉ local | Chỉ chạy local — Đạt (AI 13/11) | — |

- ⚠️ Slot thiếu TC: Khách thanh toán thật (Stripe/UnivaPay) hoàn tất, đơn vào 販売履歴, action chạy: không TC chạy staging/prd (NEW-400 dừng trước form thẻ, NEW-1338 chỉ local)

### 2.5. QRコードアクション / QR / 流入経路 — 5 main case / 37 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-527 | hồi quy | Khách quét QR hoặc mở link QR action từ LINE: action chạy, số liệu và 「データ詳細」 cập nhật | Luồng chính: quét QR là lối vào chính của khách tới action | Đạt (quyend 07/12) | ✅ (quyend 09/12) |
| 2 | NEW-1445 (45229-41309-after-revert-callback-error) | #41309 | Landing/QR có 外部通知 bị lỗi: khách vẫn mở được LIFF như cũ | Fix trực tiếp: callback 外部通知 chuyển sau response, lỗi callback không được chặn khách | Đạt (cucdtk 01/12) | **AI skip 09/12, chưa ai test** |
| 3 | NEW-674 | #45153 | Sau khi thêm check_login nhóm /basic: chủ bot tạo QR landing mới, sửa và xem chi tiết click URL vẫn chạy | Fix trực tiếp đổi middleware; không được chặn nhầm admin tạo QR | Đạt (AI 06/12) | **AI skip 09/12, chưa ai test** |
| 4 | NEW-1537 | #47357 | Lưu logo QR JPG/PNG hợp lệ ở 流入経路 オプション設定: logo hiện ở QR; tệp lạ bị chặn, logo cũ giữ | Fix trực tiếp #45164 bỏ SVG, kiểm chữ ký ảnh; RULE-08 media phải kiểm prd | **Chưa test** | ✅ (cucdtk 09/12) |
| 5 | NEW-900 | #41309 | Helper đổi rich menu dùng chung: action đổi rich menu vẫn đúng qua QR landing và qua gắn tag ở admin | Hồi quy chỗ dùng chung: helper đổi rich menu sửa trong #41309 | Đạt (cucdtk 01/12) | **AI lỗi, chưa ai test** |

### 2.6. Form trả lời (khách điền + quản trị form) — 6 main case / 77 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-522 | hồi quy | Khách mở form qua LIFF khi không có phiên admin, điền và gửi; admin thấy câu trả lời, tag, 友だち情報 | Luồng chính: khách điền form, admin nhận câu trả lời; chạm route public #45153 | **AI skip 04/12, chưa ai test** | **AI skip 09/12, chưa ai test** |
| 2 | NEW-258 | #42533 | Khách trả lời form V3: tin trả lời, bản sao câu hỏi và action vẫn tới LINE như trước | Luồng chính: tin/action sau khi gửi form; kiểm hành vi cũ sau revert timeout push | Đạt (loantt 03/12) | **AI lỗi, chưa ai test** |
| 3 | NEW-280 | #45155 | Câu trả lời chứa HTML/script hiển thị dạng chữ ở 「回答一覧」 form V3, không chạy script | Fix trực tiếp XSS từ câu trả lời khách; payload tấn công không chạy lại trên prd | Đạt (loantt 30/11) | ✅ (loantt 09/12) |
| 4 | NEW-291 | #43566 | Khách upload ảnh ở form LIFF không còn lỗi 500; file lưu vào thư mục của bot sở hữu form | Fix trực tiếp: lỗi upload ảnh làm khách không gửi được form; RULE-08 media | Đạt (loantt 30/11) | ✅ (loantt 09/12) |
| 5 | NEW-1440 (45229-post-revert-44620-45164-liff-unrestricted-k049) | #45164 | Form khách mục 「指定無し」 chặn file .php/.html/.svg/.js, kể cả HTML mang đuôi .jpg | Fix trực tiếp lỗ upload file nguy hiểm (Leader chốt Q14); không chạy lại trên prd | Đạt (cucdtk 03/12) | ✅ (cucdtk 09/12) |
| 6 | NEW-283 | #45155 | Câu trả lời cũ lưu thẻ <br> vẫn xuống dòng, HTML khác vẫn là chữ ở 5 màn kết quả (chỉ local) | Hồi quy dữ liệu cũ trước release: escape mới có thể vỡ hiển thị; chỉ local | Chỉ chạy local — Đạt (AI 21/11) | — |

### 2.7. Kết bạn / nhận tin từ LINE (webhook, postback, LIFF access, 友だち追加時設定) — 4 main case / 19 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-424 | hồi quy | Khách chặn rồi bỏ chặn bot trên LINE thật: nhận tin chào 「ブロック解除友だち用」 đúng LINE名 và được gắn tag | Luồng chính: tin và action 友だち追加時設定 tới khách | Đạt (ngannt 04/12) | **AI skip 09/12, chưa ai test** |
| 2 | NEW-662 | #45153 | Endpoint public vẫn không đòi đăng nhập: webhook LINE, liff-access, huỷ đơn định kỳ LIFF, slot/thanh toán booking, đăng ký affiliate | Fix trực tiếp đổi middleware; webhook LINE bị chặn thì mọi tin của khách mất | Đạt (AI 04/12) | **AI skip 09/12, chưa ai test** |
| 3 | NEW-1362 (qa33315-job-follow-history-message-id-20261120) | #33315 | Job lịch sử kết bạn/QR liên kết message_id đúng vị trí tin text riêng | Fix trực tiếp #33315: tin text riêng khi kết bạn phải gắn đúng lịch sử | Đạt (trangnq 04/12) | **Chưa test** |
| 4 | NEW-1376 (33315-handoff-doaction-callers-20261120) | #33315 | doAction overload: postback, rich menu, intro, tag giữ hành vi cũ, không gán nhầm nguồn kết bạn | Hồi quy chỗ dùng chung: doAction gọi từ nhiều đường, sửa trong #33315 | Đạt (trangnq 04/12) | **AI skip 09/12, chưa ai test** |

- ⚠️ Slot thiếu TC: Bạn bè mới kết bạn nhận tin 「新規友だち用」 kèm action trên app LINE thật: không TC kiểm trực tiếp phía khách (NEW-423 chỉ lưu cài đặt)

## 3. Nhóm 2 — Tính năng user admin dùng nhiều

### 3.1. Chat 1:1 / チャット管理 — 8 main case / 118 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-111 | hồi quy | Gửi text có emoji, xuống dòng, URL và sticker từ 1:1チャット; lịch sử hiện đúng, user test nhận đúng trên LINE | Luồng chính: thao tác admin làm hằng ngày, hỏng là không trả lời được bạn bè | Đạt (trangnq 04/12) | ✅ (trangnq 09/12) |
| 2 | NEW-975 | #45161 | Bạn bè gửi chữ, ảnh, bấm postback rich menu: tin hiện ngay ở 1:1チャット, ảnh xem được, action chạy | Luồng chính chiều nhận; #45161 siết khoá API nội bộ, sai khoá là mất toàn bộ tin đến | Đạt (ngannt 04/12) | ✅ (trangnq 09/12) |
| 3 | NEW-593 | #45164 | Gửi ảnh JPG, video MP4, âm thanh M4A, PDF hợp lệ ở chat 1:1; user test nhận đủ | Fix trực tiếp: #45164 đổi luồng upload, hỏng là không gửi được media ở chat | Đạt (cucdtk 30/11) | ✅ (cucdtk 09/12) |
| 4 | NEW-768 | #45186 | Lọc tag 「どれか1つ以上満たす(or)」 và 「すべて満たす(and)」 + 「絞り込み表示」 ở 1:1チャット cho đúng danh sách hội thoại | Fix trực tiếp: lỗi 500 danh sách bạn màn chat; sai là admin không tìm được hội thoại | Đạt (AI 01/12) | ✅ (ngannt 09/12) |
| 5 | NEW-131 | #44649 | Trả lời trích dẫn tin gửi bằng hồ sơ người gửi khác: khối trích dẫn hiện đúng avatar, tên của tin gốc | Fix trực tiếp #44649: reply trích dẫn dùng hằng ngày, sai avatar gây nhầm người gửi | Đạt (trangnq 27/11) | ✅ (trangnq 09/12) |
| 6 | NEW-18 | #33315 | Bạn bè mới kết bạn: tin text riêng của 友だち追加時設定 hiện ở chat 1:1, có 「詳細情報」 nguồn 新規友だち用 | Fix trực tiếp: #33315 đổi cách lưu tin kết bạn do job tạo; cần app LINE thật | Đạt (trangnq 30/11) | ✅ (trangnq 09/12) |
| 7 | NEW-1307 | #41236 | チャット管理 bấm 「次へ」 theo con trỏ, có tin mới đến giữa hai lần bấm: trang sau không lặp, không sót tin | Fix trực tiếp: #41236 đổi phân trang sang con trỏ, sai là mất tin ở チャット管理 | Đạt (trangnq 30/11) | ✅ (trangnq 09/12) |
| 8 | NEW-1545 | #45161 | Đã đăng nhập tải ảnh, PDF của tin mới và tin trước release ở 1:1チャット; tin mất file vẫn báo lỗi như cũ | Hồi quy dữ liệu cũ: route /ajax/check-file-exist bị siết, file tin cũ chỉ có trên prd | **Chưa test** | ✅ (ngannt 09/12) |

### 3.2. Template テンプレート — 6 main case / 40 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-214 | hồi quy | Tạo template 「パネル・ボタン」 có nút mở URL, nhãn ký tự đặc biệt: xem trước, tin trên LINE đúng nhãn, bấm nút mở đúng URL | Luồng chính: tạo template rồi gửi, kiểm cả tin trên LINE | Đạt (trangnq 06/12) | ✅ (trangnq 09/12) |
| 2 | NEW-1546 | #45161 | Upload ảnh template 画像 (ảnh thường, image map) và 「パネル・ボタン」 qua server ảnh: lưu, mở lại đúng ảnh, bạn bè nhận đúng | Fix trực tiếp: upload_image_common bị siết khoá, hỏng là không tạo được template ảnh | **Chưa test** | ✅ (ngannt 09/12) |
| 3 | NEW-611 | #45164 | Upload ảnh, video, âm thanh ở テンプレート V2 vẫn lưu và gửi thử được | Fix trực tiếp: #45164 đổi service upload chung, hỏng là mất template media | Đạt (cucdtk 04/12) | ✅ (trangnq 09/12) |
| 4 | NEW-236 | #42532 | Gửi thử template chèn tên bạn bè tới từ 2 tài khoản test: mỗi người nhận đúng tên của mình | Fix trực tiếp: #42532 sửa send-template-v2, sai là lộ tên người khác | Đạt (trangnq 02/12) | ✅ (trangnq 09/12) |
| 5 | NEW-223 | #42269 | Sửa template パネル・ボタン 10 panel × 4 nút (sửa, xoá, thêm, đổi thứ tự): lưu đúng, mở lại khớp, không bản ghi mồ côi | Fix trực tiếp: #42269 viết lại luồng lưu template V2, sai là hỏng template đang dùng | Đạt (trangnq 30/11) | **AI skip 09/12, chưa ai test** |
| 6 | NEW-1008 | #45169 | Mở lại nút, carousel đã lưu có action chọn thư mục, kịch bản, tag, リマインド: ô chọn hiện đúng giá trị đã lưu | Hồi quy dữ liệu cũ: sửa escape #45169 có thể làm mất action khi lưu lại | Đạt (AI 04/12) | ✅ (AI 09/12) |

### 3.3. Broadcast 一斉配信 — 5 main case / 34 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-207 | hồi quy | Gửi broadcast ngay tới đối tượng lọc chỉ gồm user test: chuyển sang 「配信履歴」, user test nhận đủ, friend khác không nhận | Luồng chính: broadcast tới đúng tập lọc, gửi sai tập là sự cố với khách | **AI lỗi, chưa ai test** | **AI lỗi, chưa ai test** |
| 2 | NEW-237 | #42532 | テスト送信 一斉配信 gồm 3 bong bóng tới nhiều tài khoản test: mỗi người nhận đủ 3 tin đúng thứ tự | Fix trực tiếp: #42532 sửa luồng gửi thử, admin gửi thử trước mỗi lần phát | Đạt (trangnq 02/12) | ✅ (trangnq 09/12) |
| 3 | NEW-564 | #45151, #41711 | Cùng một bộ lọc: số friend sau lọc ở 友だちリスト khớp số 「再計算」 ở 一斉配信 | Fix trực tiếp: #45151 viết lại filter engine dùng chung, lệch là gửi sai người | Đạt (haodtb 03/12) | ✅ (haodtb 09/12) |
| 4 | NEW-204 | #41711 | Điều kiện 「◯日目まで送信済み」 ở nhóm OR kết hợp tag, 友だち情報: số 「再計算」 bằng hợp các tập | Fix trực tiếp: #41711 đổi truy vấn đếm điều kiện kịch bản ở bộ lọc broadcast | **AI skip 04/12, chưa ai test** | **AI skip 09/12, chưa ai test** |
| 5 | NEW-210 | hồi quy | Thêm tin bằng 「テンプレートを引用して編集する」 có ký tự đặc biệt: form sửa, lưu và payload gửi LINE đúng nguyên văn | Hồi quy: sửa escape #45169 ở form soạn broadcast, sai là tin gửi khách bị biến dạng | Đạt (ngannt 02/12) | **FAIL (AI 09/12)** |

### 3.4. Scenario ステップ配信 / リマインド — 5 main case / 28 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-218 | hồi quy | Tạo kịch bản mới 2 mốc 「ステップ開始直後」 và 1 ngày sau kèm tin text: lưu, mở lại đúng | Luồng chính: tạo kịch bản; form soạn kịch bản bị sửa escape trong sprint | Đạt (AI 30/11) | ✅ (thanhntp 09/12) |
| 2 | NEW-220 | hồi quy | Bắt đầu kịch bản cho user test từ 1:1チャット: tin 「ステップ開始直後」 tới ngay, user test được đếm ở 「購読中の友だち」 | Luồng chính: kịch bản gửi đúng bước đầu tới bạn bè | Đạt (thanhntp 07/12) | **AI lỗi, chưa ai test** |
| 3 | NEW-1291 | #46246, #42241 | 「一括テスト送信」 ステップ配信: tin chữ đúng 5000 ký tự sau thay LINE名 gửi được; 5001 ký tự trả 422, không gửi | Fix trực tiếp: đổi xử lý gửi thử, sai là chặn nhầm tin hợp lệ hoặc lỗi 5xx | Đạt (trangnq 30/11) | ✅ (trangnq 09/12) |
| 4 | NEW-1533 | #47345, #45234 | API リマインド配信: lưu, 一括フォルダ変更, 一括削除 lẫn mục bot khác hoặc Lesson ⇒ 403 không ghi; mục bot mình vẫn chạy | Fix trực tiếp T4 (High) chặn bot_id; phần gọi id bot khác không chạy lại trên prd | Đạt (AI 07/12) | **AI skip 09/12, chưa ai test** |
| 5 | NEW-326 | hồi quy | Thêm bước nhắc 「リマインドメッセージ登録」 có tin text vào リマインド: lưu xong chuyển chế độ sửa, mở lại đúng | Hồi quy: màn リマインド vừa bị siết quyền #47345, luồng thường phải còn chạy | Đạt (AI 30/11) | ✅ (AI 09/12) |

- ⚠️ Slot thiếu TC: Bạn bè đã đăng ký kịch bản trước release nhận tiếp bước theo mốc ngày/giờ do job gửi — chưa có TC (NEW-220 chỉ kiểm bước gửi ngay)

### 3.5. Rich menu — 4 main case / 17 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-332 | hồi quy | Tạo rich menu qua wizard 4 bước (ảnh 2500×1686, layout, action URL, 詳細設定): lưu, mở lại sửa đúng từng bước | Luồng chính: tạo rich menu; màn tạo gọi route danh sách vừa sửa ở #45405 | Đạt (AI 30/11) | ✅ (AI 09/12) |
| 2 | NEW-333 | hồi quy | 「表示・停止する」 hiển thị rich menu cho tất cả friend: user test thấy menu, bấm vùng chạy đúng action, sau đó dừng | Luồng chính: bạn bè thấy và bấm rich menu; cần app LINE thật | **AI skip 04/12, chưa ai test** | **AI skip 09/12, chưa ai test** |
| 3 | NEW-567 | #42534, #45151 | Hiển thị rich menu theo bộ lọc: 実行人数 và danh sách 実行友だち khớp tập lọc ở 友だちリスト | Fix trực tiếp: lọc rich menu được viết lại, sai là hiện menu cho sai người | Đạt (AI 30/11) | ✅ (AI 09/12) |
| 4 | NEW-608 | #45164 | Tải ảnh 画像リッチメニュー của bot mình từ danh sách và từ màn tạo: tải được | Fix trực tiếp: #45164 chuyển file khỏi public, hỏng là không tải được ảnh | Đạt (cucdtk 30/11) | ✅ (cucdtk 09/12) |

### 3.6. Friend info 友だち情報 — 6 main case / 46 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-1285 (45160-my-page-chat-friend-info-set-update) | #45160 | Panel phải 「友だち情報」 ở Chat 1:1 lưu đúng giá trị khi nhập lần đầu và khi cập nhật | Luồng chính: admin nhập 友だち情報 hằng ngày từ chat; #45160 sửa panel này | Đạt (haodtb 27/11) | ✅ (AI 09/12) |
| 2 | NEW-296 | #41783 | 情報一覧 chọn tất cả 1.200 friend rồi 「CSV書き出し」: xuất đủ 1.200 dòng, không bị cắt | Fix trực tiếp: tái hiện bug #41783 vượt max input vars | Đạt (haodtb 27/11) | ✅ (haodtb 09/12) |
| 3 | NEW-934 | #41783, #47339 | 情報一覧: 全選択 xử lý mọi trang; bỏ tick thì chỉ xử lý friend còn chọn ở trang hiện tại | Fix trực tiếp #41783: chọn sai tập là xoá nhầm dữ liệu của khách | Đạt (haodtb 07/12) | ✅ (haodtb 09/12) |
| 4 | NEW-967 | #44842 | Trường mặc định 生年月日: khoá 管理名, khoá folder nhưng vẫn lưu được action | Fix trực tiếp #44842: trường mặc định khoá tên, folder nhưng vẫn cho thêm action | Đạt (haodtb 04/12) | ✅ (haodtb 09/12) |
| 5 | NEW-599 | #45164 | Upload PDF cho mục 友だち情報 loại PDF ở chat 1:1: lưu với tên server sinh, mở được | Fix trực tiếp: #45164 đổi luồng upload file 友だち情報 | Đạt (cucdtk 30/11) | ✅ (cucdtk 09/12) |
| 6 | NEW-1210 (44842-custom-fields-edit-regression-20261113) | #44842 | Trường 友だち情報 tự tạo vẫn sửa tên, chuyển folder và lưu cấu hình bình thường | Hồi quy: khoá trường mặc định #44842 không được lan sang trường tự tạo | Đạt (haodtb 30/11) | ✅ (haodtb 09/12) |

### 3.7. Friend list / filter 友だちリスト — 5 main case / 25 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-469 | #45151 | 「絞込み」 nhóm AND kết hợp タグ, 友だち情報 và loại trừ tag trả đúng tập friend | Luồng chính: filter 友だちリスト dùng hằng ngày; #45151 viết lại filter engine | Đạt (haodtb 03/12) | ✅ (haodtb 09/12) |
| 2 | NEW-470 | #45151 | Bộ lọc kết hợp nhóm AND và nhóm OR trả đúng giao của AND với hợp của OR | Fix trực tiếp #45151: tổ hợp AND/OR dễ sai nhất sau khi viết lại engine | Đạt (haodtb 27/11) | ✅ (haodtb 09/12) |
| 3 | NEW-963 | #45151 | Tìm từ khoá chứa % hoặc chuỗi SQLi, chọn toàn bộ kết quả chạy 「友だち一括アクション」: tag chỉ gắn friend khớp nghĩa đen | Fix trực tiếp SQLI-H1: sai là gắn tag cho cả bot; chuỗi SQLi không chạy lại prd | Đạt (haodtb 27/11) | ✅ (haodtb 09/12) |
| 4 | NEW-667 | #45153 | Đã đăng nhập: mở modal bộ lọc 友だちリスト / 一斉配信, đếm số người, lưu bộ lọc thành công | Fix trực tiếp #45153: route bộ lọc chuyển nhóm cần đăng nhập, hỏng là không lọc được | Đạt (AI 04/12) | ✅ (ngannt 09/12) |
| 5 | NEW-1422 | #46521 | Friend đã ẩn (非表示) vẫn có trong kết quả 「絞込み」, sau 「条件クリア」 và khi chọn tất cả chạy 一括アクション | Hồi quy: tập chọn dùng chung cho tag, rich menu, kịch bản, gửi tin hàng loạt | Đạt (haodtb 04/12) | ✅ (haodtb 09/12) |

### 3.8. Friend detail 友だち詳細 / memo — 6 main case / 21 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-495 | hồi quy | Mở 友だち詳細 từ danh sách: mọi tab tải dữ liệu, không lỗi quyền | Luồng chính: màn tra cứu bạn bè hằng ngày, chịu middleware quyền mới | Đạt (ngannt 04/12) | ✅ (haodtb 09/12) |
| 2 | NEW-666 | #45153 | Chủ bot mở マイページ (友だち詳細), lưu 友だち情報 và 表示設定 bằng route hiện hành | Fix trực tiếp #45153: route chuyển nhóm cần đăng nhập, hỏng là không lưu được | Đạt (AI 01/12) | ✅ (haodtb 09/12) |
| 3 | NEW-668 | #45153 | Staff đã nhận lời mời dùng マイページ và bộ lọc của bot được mời: không bị check_bot_member chặn | Fix trực tiếp #45153: chặn nhầm staff là khách dùng staff không làm việc được | Đạt (AI 04/12) | ✅ (haodtb 09/12) |
| 4 | NEW-375 | #37991 | Tag đầy, action chạy nhiều lần: mỗi lần gắn thất bại ghi 「制限到達」 ở タグ履歴 và chạy action limit | Fix trực tiếp #37991: spec đã chốt, sai lịch sử limit là rủi ro High | Đạt (haodtb 30/11) | ✅ (haodtb 09/12) |
| 5 | NEW-376 | #37991 | Tag chưa đạt giới hạn: gắn bình thường, タグ履歴 ghi 「登録」, không chạy action limit | Fix trực tiếp #37991 đối chứng: mọi lần gắn tag thường đều đi qua code này | Đạt (haodtb 30/11) | **AI lỗi, chưa ai test** |
| 6 | NEW-811 | #45162 | API legacy /admin/save_memo: ID friend hoặc hội thoại của bot khác không sửa được memo | Fix trực tiếp #45162 (T4 High): lỗ IDOR memo; không chạy lại trên prd | **Member skip (anhptn@mcp 04/12)** | **AI skip 09/12, chưa ai test** |

### 3.9. Tag タグ — 4 main case / 15 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-510 | hồi quy | Sửa tag ở タグ管理: đổi tên, thêm 「アクション設定」, lưu lại không đổi tên thì không báo trùng | Luồng chính: thiết lập tag kèm action; luồng save-tag vừa sửa ở #42862 | Đạt (AI 01/12) | ✅ (ngannt 09/12) |
| 2 | NEW-183 | #41516, #41126 | Tạo tag mới từ modal アクション: lưu đúng bot, thư mục, đứng đầu thư mục, chọn được ngay khi quay lại | Fix trực tiếp #41516; trùng nội dung NEW-21 của #41126 nên chỉ chọn 1 | Đạt (AI 30/11) | ✅ (quyend 09/12) |
| 3 | NEW-150 | #42862 | Đổi tên tag: lựa chọn trong câu hỏi 「複数選択肢（タグ用）」 cập nhật đúng, form vẫn gắn tag khi trả lời | Fix trực tiếp #42862: đổi tên tag cập nhật form, sai là form không gắn tag | Đạt (AI 01/12) | ✅ (ngannt 09/12) |
| 4 | NEW-151 | #42862 | Đổi tên tag chỉ đổi lựa chọn khớp tuyệt đối tên cũ; không đụng tên gần giống, form của bot khác | Fix trực tiếp #42862: sai là sửa lan dữ liệu form của bot khác | Đạt (loantt 01/12) | ✅ (AI 09/12) |

- ⚠️ Slot thiếu TC: Gắn tag có 「アクション設定」 cho friend (タグ編集 / 一括アクション) rồi kiểm action của tag chạy thật (gửi tin, gắn tag khác) — chưa có TC

### 3.10. Trả lời tự động 自動応答 — 4 main case / 11 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-329 | hồi quy | User test gửi đúng từ khoá thì bot trả lời theo quy tắc 自動応答, gửi từ khác thì không | Luồng chính: bạn bè nhận trả lời tự động; cần app LINE thật | Đạt (trangnq 04/12) | ✅ (trangnq 09/12) |
| 2 | NEW-252 | #42863 | Tạo 自動応答 nhiều keyword: lưu đúng, quy tắc mới đứng đầu thư mục | Fix trực tiếp: #42863 viết lại luồng lưu 自動応答 cho nhanh | Đạt (AI 30/11) | ✅ (trangnq 09/12) |
| 3 | NEW-254 | #42863 | Keyword trùng rule khác báo 「キーワードは既に登録されています。」; sửa chính rule giữ keyword cũ không báo trùng giả | Fix trực tiếp #42863: báo trùng giả là admin không sửa được quy tắc đang dùng | Đạt (AI 30/11) | ✅ (trangnq 09/12) |
| 4 | NEW-253 | #42863 | Sửa điều kiện 絞り込み của 自動応答 (bớt 2, thêm 1): điều kiện lưu khớp, không còn điều kiện thừa | Fix trực tiếp #42863: điều kiện lưu sai là trả lời nhầm người | Đạt (AI 30/11) | ✅ (AI 09/12) |

### 3.11. Chat nhóm — 6 main case / 23 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-1052 | #45581 | Gửi chữ, sticker, media tới chat nhóm: đúng 1 tin tới đúng nhóm, bấm gửi liên tiếp không gửi đôi | Luồng chính gửi tin nhóm; chỉ local, không có TC staging/prd cho tin chữ | Chỉ chạy local — Đạt (AI) | — |
| 2 | NEW-1055 | #45592 | Gửi PDF tên có emoji, ký hiệu markup tới グループチャット: lịch sử hiện 「[PDF]: <tên gốc>」 nguyên chữ, mở đúng tệp | Luồng chính: TC duy nhất gửi tin vào nhóm chạy được trên staging/prd | Đạt (trangnq 06/12) | ✅ (ngannt 09/12) |
| 3 | NEW-809 | #45162 | Chủ bot đổi tên và xem thành viên chat nhóm của bot mình thành công | Fix trực tiếp #45162 (T4 High): ràng chủ sở hữu không được chặn nhầm chủ bot | Đạt (anhptn 01/12) | ✅ (anhptn 09/12) |
| 4 | NEW-810 | #45162 | API nhóm legacy: đổi tên, đọc thành viên nhóm của bot khác bị từ chối | Fix trực tiếp #45162: lỗ IDOR chat nhóm; không chạy lại trên prd | **Member skip (anhptn@mcp 04/12)** | **AI skip 09/12, chưa ai test** |
| 5 | NEW-890 | #45162 | Tìm chat nhóm bằng dấu nháy, chuỗi SQL: trả theo nghĩa đen, không lộ nhóm bot khác; tìm theo nội dung, tên nhóm vẫn đúng | Fix trực tiếp #45162: SQLi tìm kiếm nhóm; phần chuỗi SQL không chạy lại trên prd | Đạt (anhptn 01/12) | ✅ (anhptn 09/12) |
| 6 | NEW-1004 | #45460 | Menu 「…」 của nhóm có 「ブックマーク」, 「非表示」, 「ブロック」, không có 「共有リンクをコピー」; mỗi mục chạy đúng nhóm | Fix trực tiếp: menu nhóm đổi trong sprint, chạy nhầm nhóm là ẩn hoặc chặn sai | Đạt (trangnq 06/12) | ✅ (ngannt 09/12) |

- ⚠️ Slot thiếu TC: Gửi tin chữ, sticker tới chat nhóm và nhóm LINE nhận được — chỉ có NEW-1052 chạy local, chưa có TC chạy staging/prd

### 3.12. Action (modal / lưu action) — 4 main case / 7 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-1427 (44641-template-multi-action-line-receive) | #44641 | Chat 1:1 chạy Multi Action gửi tin văn bản có URL: LINE user nhận đúng tin | Luồng chính: chạy action từ chat; #44641 đã revert, chỉ kiểm hành vi cũ | Đạt (cucdtk 01/12) | **AI skip 09/12, chưa ai test** |
| 2 | NEW-51 | #43555 | Lưu action mới có item thiếu filters: trả 200 success, action được lưu, không báo 「save action error」 | Fix trực tiếp: tái hiện #43555, hỏng là không lưu được action | Đạt (trangnq 30/11) | **Member skip (trangnq 09/12)** |
| 3 | NEW-52 | #43555 | Sửa action đang có điều kiện với payload thiếu filters: lưu nội dung mới, điều kiện cũ giữ nguyên | Fix trực tiếp #43555: action cũ đã có điều kiện không được mất điều kiện | Đạt (AI 02/12) | **Member skip (trangnq 09/12)** |
| 4 | NEW-1299 | #45169 | Tên mẫu tin, tag có thẻ HTML hiển thị dạng chữ ở preview アクション (nhiều màn) và ô 「選択中」 | Fix trực tiếp XSS-M4 preview dùng chung; phần chèn thẻ HTML không chạy lại trên prd | Đạt (trangnq 27/11) | ✅ (trangnq 09/12) |

## 4. Nhóm 3 — Tính năng khác bị sprint ảnh hưởng

### 4.1. Đăng nhập / 2FA / session / đăng ký / quên MK — 8 main case / 142 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-406 | #45229 | Chủ tài khoản đăng nhập → chọn bot → mở 7 màn chính → đăng xuất, không có trang lỗi | Luồng chính: smoke đăng nhập → chọn bot → đăng xuất, cửa vào của mọi phiên làm việc | **AI skip 04/12, chưa ai test** | **AI skip 09/12, chưa ai test** |
| 2 | NEW-43 | #45150 | Tài khoản bật 2FA: đúng mật khẩu chỉ sang bước nhập mã, nhập mã đúng mới đăng nhập được | Luồng chính: luồng 2FA bị viết lại; hỏng thì khách bật 2FA không vào được | Đạt (anhptn 27/11) | ✅ (anhptn 09/12) |
| 3 | NEW-409 | #45163 | Trên HTTPS: đăng nhập, F5 và mở lại tab không bị lặp lại màn đăng nhập | Fix trực tiếp: đổi cờ cookie phiên; sai cấu hình prd thì mọi người lặp đăng nhập | Đạt (anhptn 04/12) | ✅ (anhptn 09/12) |
| 4 | NEW-91 | #45156 | Đặt lại mật khẩu qua mail đầy đủ: mật khẩu mới đăng nhập được, mật khẩu cũ bị từ chối, không tự đăng nhập | Fix trực tiếp: token đặt lại lưu băm, dùng một lần; hỏng thì khách quên mật khẩu bị kẹt | Đạt (anhptn 27/11) | ✅ (anhptn 09/12) |
| 5 | NEW-707 | #41625 | Đăng ký user mới từ bước nhập email đến lần đăng nhập đầu tiên | Fix trực tiếp: /register_v2 gửi mail sau response; hỏng thì khách mới không đăng ký được | Đạt (cucdtk 04/12) | **AI skip 09/12, chưa ai test** |
| 6 | NEW-893 | #45150 | Đang chờ mã 2FA của tài khoản A, gọi endpoint 2FA cũ với id/email người khác: không phát mã, không đăng nhập thành B | Fix trực tiếp: AUTH-C1 chiếm tài khoản qua 2FA; case tấn công, không chạy lại trên prd | Đạt (anhptn 27/11) | **AI skip 09/12, chưa ai test** |
| 7 | NEW-38 | #45150 | Mật khẩu chung PASS_LOGIN không còn đăng nhập được vào tài khoản người khác | Fix trực tiếp: AUTH-C3 mật khẩu vạn năng; chỉ local (không TC khác), không chạy lại trên prd | Chỉ chạy local — Đạt (AI 04/12) | — |
| 8 | NEW-95 | #44081 | Link đặt lại dạng cũ /change_password?token= (kiểu app từng gửi) chuyển sang màn đặt lại mới | Hồi quy: app bản cũ vẫn gửi link dạng cũ; hỏng thì khách đặt lại từ app bị kẹt | Đạt (anhptn 04/12) | **AI skip 09/12, chưa ai test** |

- ⚠️ Slot thiếu TC: Phiên / cookie ghi nhớ đăng nhập tạo trước deploy: sau release mở màn và lưu không bị 419, không lặp đăng nhập — chưa có TC

### 4.2. Bot / アカウント一覧 / header / home — 6 main case / 43 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-717 | hồi quy | 「アカウント一覧」: hiển thị đủ cột, tìm theo tên và LINE ID, phân trang, sao chép MCP ID, chọn bot | Luồng chính: cửa vào mọi bot ngay sau đăng nhập | Đạt (AI 01/12) | ✅ (AI 09/12) |
| 2 | NEW-1327 | #46279 | Chọn bot ở mọi lối (アカウント一覧, header 操作アカウント切り替え, sau 承認, cuối thêm bot) cho chủ và staff; staff bị thu hồi không 500 | Fix trực tiếp: set-bot-invite thêm kiểm quyền; hỏng thì chủ/staff không chọn được bot | Đạt (anhptn 07/12) | ✅ (anhptn 09/12) |
| 3 | NEW-305 | #43554 | Thêm LINE公式アカウント (/admin/bot-add-v2) đang chờ quét QR, bot tạm còn tồn tại: màn vẫn poll, không sang màn thất bại sớm | Fix trực tiếp: kiểm bot tạm mới thêm; báo thất bại nhầm thì không thêm được bot | Đạt (anhptn 01/12) | ✅ (anhptn 09/12) |
| 4 | NEW-864 | #45169 | Tên LINE公式アカウント chứa thẻ HTML hiển thị dạng chữ ở bước xác nhận (bước 5) luồng thêm bot và mọi nơi hiện tên bot | Fix trực tiếp: XSS-M4 tên bot; case tấn công, không chạy lại trên prd | Đạt (trangnq 06/12) | ✅ (trangnq 09/12) |
| 5 | NEW-477 | #41506 | 「友だち数推移グラフ」 trên bot thật, khoảng 6 tháng: biểu đồ vẽ được, số liệu giống bản trước deploy | Fix trực tiếp: truy vấn biểu đồ Home viết lại; chỉ prd có dữ liệu thật để so | Đạt (haodtb 30/11) | **AI skip 09/12, chưa ai test** |
| 6 | NEW-729 | hồi quy | Onboarding kết nối LINE OA (bot-add-v2): đi từng bước, 「途中保存」 rồi mở lại tiếp tục đúng bước | Hồi quy: luồng thêm bot dùng chung màn #43554 sửa; bản lưu dở phải mở lại được | Đạt (AI 01/12) | ✅ (AI 09/12) |

### 4.3. Phân quyền / staff スタッフ — 6 main case / 36 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-727 | #43194 | Chủ bot đổi quyền theo vai trò ở 「操作権限設定」: staff vai trò đó mất rồi được lại đúng màn tương ứng | Luồng chính: staff đúng quyền vào được, bỏ quyền bị chặn; màn vừa tối ưu truy vấn | Đạt (cucdtk 01/12) | **AI skip 09/12, chưa ai test** |
| 2 | NEW-799 | #45153 | Staff bị thu hồi quyền bot mở lại trang quản trị bằng URL: bị đưa về 「アカウント一覧」 kèm thông báo lỗi | Fix trực tiếp: middleware CheckBotMember; hỏng thì staff đã bị thu hồi vẫn vào được bot | Đạt (anhptn 03/12) | **AI skip 09/12, chưa ai test** |
| 3 | NEW-1314 | #46269 | Phiên chưa/không còn bot (tài khoản mới chưa thêm bot, staff bị thu hồi hết bot) vẫn dùng màn cấp tài khoản, không báo 「この権限は許可されていません。」 | Fix trực tiếp: chặn nhầm thì tài khoản mới không thêm được bot đầu tiên | Đạt (ngannt 07/12) | ✅ (anhptn 09/12) |
| 4 | NEW-803 | #45153 | Staff gửi request ajax kèm bot chưa từng được mời (sửa bot đang chọn): bị từ chối 403 | Fix trực tiếp: IDOR sang bot người khác; case tấn công, không chạy lại trên prd | Đạt (anhptn 07/12) | ✅ (AI 09/12) |
| 5 | NEW-806 | #45159 | Gọi thẳng API lưu phân quyền bằng phiên staff hoặc chủ bot khác: bị từ chối 403, dữ liệu không đổi | Fix trực tiếp: leo quyền sửa phân quyền; case tấn công, không chạy lại trên prd | **Member skip (anhptn 03/12)** | **AI lỗi, chưa ai test** |
| 6 | NEW-723 | hồi quy | Staff mở URL mời, đăng nhập và bấm 「承認する」: staff thấy bot, chủ thấy staff trong danh sách 「スタッフ管理」 | Hồi quy: luồng mời staff đi qua middleware quyền mới; hỏng thì staff mới không vào được | **AI lỗi, chưa ai test** | **AI skip 09/12, chưa ai test** |

### 4.4. Thư mục (folder) — 5 main case / 29 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-817 | #40979 | 「タグ管理」: đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot chạy đúng | Luồng chính: màn thư mục dùng nhiều nhất bị thêm kiểm bot_id; chặn nhầm là hỏng | Đạt (ngannt 06/12) | ✅ (anhptn 09/12) |
| 2 | NEW-821 | #40979 | 「テンプレート」: đổi tên, chuyển thư mục, sắp xếp item và thư mục của chính bot chạy đúng | Luồng chính: template dùng hằng tuần, cùng bản sửa kiểm bot_id | Đạt (anhptn 04/12) | ✅ (anhptn 09/12) |
| 3 | NEW-846 | #45358 | 「自動応答」 mở menu 「フォルダ名変更」 rồi 「並べ替え」 item: tải lại đúng thứ tự, mỗi item một vị trí khác nhau | Fix trực tiếp: bug sprint lưu mọi item position=1, mất thứ tự trả lời tự động | Đạt (anhptn 04/12) | ✅ (AI 09/12) |
| 4 | NEW-829 | #40979 | 「テンプレート」: gửi id thư mục/item của bot khác vào đổi tên/chuyển/sắp xếp, dữ liệu bot khác giữ nguyên | Fix trực tiếp: IDOR thư mục giữa các bot; case tấn công, không chạy lại trên prd | Đạt (anhptn 01/12) | **AI skip 09/12, chưa ai test** |
| 5 | NEW-834 | #40979 | Màn dùng chung pattern thư mục (QR, URL, クロス分析, イベント, 商品販売 V2): thao tác bot mình vẫn chạy, id bot khác bị chặn | Hồi quy: chỗ dùng chung pattern thư mục; trên prd chỉ chạy phần bot mình | Đạt (anhptn 01/12) | **AI skip 09/12, chưa ai test** |

### 4.5. Mypage / tài khoản — 6 main case / 32 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-711 | hồi quy | 「マイページ」: đổi tên tài khoản, tên công ty, số điện thoại rồi mở lại thấy đúng | Luồng chính: lưu thông tin tài khoản trên マイページ mới | Đạt (AI 01/12) | ✅ (ngannt 09/12) |
| 2 | NEW-713 | #45156 | 「マイページ」 đổi email bằng mã xác thực, rồi đăng nhập bằng email mới | Luồng chính: đổi email viết lại theo mã; hỏng thì khách đổi email mất đăng nhập | Đạt (anhptn 04/12) | ✅ (anhptn 09/12) |
| 3 | NEW-923 | #45156 | Endpoint đổi email マイページ: khách chưa đăng nhập hoặc A gửi userId của B kèm email tuỳ ý, email B không đổi | Fix trực tiếp: AUTH-C2 chiếm tài khoản qua đổi email; case tấn công, không chạy lại trên prd | **Member skip (anhptn@mcp 04/12)** | **AI skip 09/12, chưa ai test** |
| 4 | NEW-192 | #45156 | Gửi mã xác thực xoá tài khoản bằng id người khác: mã chỉ tới email người đang đăng nhập; chưa đăng nhập bị từ chối | Fix trực tiếp: AUTH-C2 đường xoá tài khoản; case tấn công, không chạy lại trên prd | **Member skip (anhptn@mcp 04/12)** | **AI skip 09/12, chưa ai test** |
| 5 | NEW-604 | #45164 | Đổi ảnh đại diện ở 「マイページ」: ảnh mới hiển thị, file ảnh cũ bị xoá, tên file do server sinh | Fix trực tiếp: upload qua SecureFileService mới; RULE-08 media phải kiểm trên prd | Đạt (cucdtk 30/11) | ✅ (cucdtk 09/12) |
| 6 | NEW-1542 | #45229 | Bỏ マイページ cũ: các liên kết 「マイページ」 phía User Admin dẫn tới /admin/my-page, màn System Admin vẫn mở được | Hồi quy: liên kết trỏ màn cũ đã gỡ thì khách không vào được マイページ | **Chưa test** | **AI skip 09/12, chưa ai test** |

### 4.6. App LME (mobile) + API app — 6 main case / 64 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-373 | #45152 | App LME iOS/Android đăng nhập bằng tài khoản hợp lệ, mở đúng dữ liệu tài khoản | Luồng chính: API đăng nhập/JWT app viết lại; hỏng thì khách không vào được app | Đạt (phapbt 27/11) | **AI skip 09/12, chưa ai test** |
| 2 | NEW-1372 (33315-app-history-before-after-job-fix-20261120) | #33315 | App LME Chat 1:1: lịch sử xen kẽ text riêng dạng template cũ và text có nguồn sau fix hiển thị đúng | Luồng chính: xem chat trên app, gồm tin lưu trước release | Đạt (trangnq 06/12) | **AI skip 09/12, chưa ai test** |
| 3 | NEW-366 | #45152 | Tài khoản bật 2FA vẫn đăng nhập API app mobile bình thường, không bị đòi mã (2FA mobile hoãn sau sprint) | Fix trực tiếp: login API đổi; đòi mã nhầm thì khách bật 2FA mất app | Đạt (phapbt 27/11) | ✅ (AI 09/12) |
| 4 | NEW-970 | #45152 | Staff chưa chấp nhận hoặc đã từ chối lời mời gọi API app theo bot bị từ chối; staff đã chấp nhận vẫn dùng được | Fix trực tiếp: AC-M1 quyền staff trên API app; chặn nhầm staff hợp lệ là hỏng | **AI skip 06/12, chưa ai test** | **AI skip 09/12, chưa ai test** |
| 5 | NEW-367 | #45152 | Đặt lại mật khẩu từ app (link qua API mobile): mở màn đặt lại mới; sau đó JWT cũ bị 401, đăng nhập lại được | Fix trực tiếp: link đặt lại từ app (#44081) và thu hồi JWT sau đặt lại | **Member skip (anhptn@mcp 04/12)** | **AI skip 09/12, chưa ai test** |
| 6 | NEW-371 | #45152 | Token app phát trước bản sprint (không có claim mới) vẫn dùng được; đổi mật khẩu ở マイページ không chặn token | Hồi quy: mọi app đang đăng nhập dùng token cũ; chỉ local, không TC khác | Chỉ chạy local — Đạt (AI 01/12) | — |

- ⚠️ Slot thiếu TC: App LME nhận push thông báo tin bạn bè gửi tới sau release (API mobile/JWT đổi theo #45152) — chưa có TC

### 4.7. MCP (OAuth / tool) — 4 main case / 26 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-1496 (TC-REGSHARED001-06) | hồi quy | Qua MCP gửi tin text, tạo và sửa template text, gửi template cho F01: get sau ghi đúng, LINE nhận đủ 2 tin | Luồng chính: gọi tool đọc và ghi trên bot test bằng kết nối MCP thật | **AI skip 08/12, chưa ai test** | **AI skip 09/12, chưa ai test** |
| 2 | NEW-363 | #45152 | Tool ghi qua MCP (tạo tag) chỉ chạy cho staff đã chấp nhận lời mời; staff chưa chấp nhận/đã từ chối không tạo được tag | Fix trực tiếp: kiểm trạng thái staff mới thêm; sai thì staff hợp lệ bị chặn hoặc lọt quyền | Đạt (phapbt 27/11) | ✅ (phapbt 10/12) |
| 3 | NEW-683 | #42266 | Refresh đồng thời 5 refresh token khác nhau của cùng user: cả 5 nhận token mới, token cũ bị thu hồi, không lỗi 500 | Fix trực tiếp: deadlock khi làm mới token; hỏng thì client MCP rớt kết nối | Đạt (AI 04/12) | **AI skip 09/12, chưa ai test** |
| 4 | NEW-770 | #42266 | Đặt lại mật khẩu: thu hồi mọi refresh token MCP của user đó (mọi client); refresh token của user khác vẫn dùng được | Fix trực tiếp: câu thu hồi theo user viết lại; sai phạm vi thì rớt MCP người khác | **AI skip 04/12, chưa ai test** | **AI skip 09/12, chưa ai test** |

- ⚠️ Slot thiếu TC: Kết nối MCP mới qua OAuth (đăng nhập MCP, tài khoản 2FA không hỏi mã, 許可する, đổi code lấy token) chỉ có TC gắn #45157 Reject (NEW-347, NEW-348, NEW-355)
- ⚠️ Slot thiếu TC: Access/refresh token MCP cấp trước release vẫn làm mới và gọi tool được sau deploy (client đang kết nối không phải kết nối lại) — chưa có TC

### 4.8. Hợp đồng / bill LME (契約・Univapay) — 6 main case / 76 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-68 | #42838 | Webhook Univapay thu tiền định kỳ thành công cho hợp đồng おまとめ nhiều slot: hợp đồng gia hạn như trước, phản hồi không treo | Luồng chính: thu tiền định kỳ qua webhook, hỏng thì không gia hạn; bắt buộc kiểm trên prd | **Member skip (cucdtk 01/12)** | **AI skip 09/12, chưa ai test** |
| 2 | NEW-935 | #41127, #45158 | Chuyển khoản gia hạn được thanh toán: webhook lấy lại charge, status_payment 4→1, hạn cộng đúng 1 năm, gửi lại không cộng lần 2 | Luồng chính: gia hạn chuyển khoản; chỉ local, bill tiền bắt buộc kiểm trên prd qua giao dịch thật | Chỉ chạy local — Đạt (AI) | — |
| 3 | NEW-442 | #45158 | Webhook giả mạo: body báo successful nhưng charge thật trên Univapay thất bại thì hợp đồng không được gia hạn | Fix trực tiếp: hỏng thì gia hạn không cần trả tiền; chỉ local, không chạy lại trên prd | Chỉ chạy local — Đạt (AI) | — |
| 4 | NEW-224 | #41127 | Hợp đồng chờ chuyển khoản gia hạn (status_payment=4) đổi năm sang tháng ở お支払い期間の変更: trạng thái và expired_date trở về như trước lúc chờ | Fix trực tiếp: tái hiện bug gốc #37142, sai trạng thái và hạn là sai tiền; chỉ local | Chỉ chạy local — Đạt (thanhntp 08/12) | ✅ (thanhntp 09/12) |
| 5 | NEW-106 | #41152 | 契約情報・領収書 sau khi viết lại query: danh sách hợp đồng và số tiền hoá đơn theo lần thanh toán mới nhất hiển thị đúng | Fix trực tiếp: query mới sai thì sai số tiền 領収書; bill tiền, bắt buộc kiểm trên prd | Đạt (cucdtk 01/12) | **AI skip 09/12, chưa ai test** |
| 6 | NEW-1493 (TC-JOB001-01) | hồi quy | Job handle:bill_max_friend (06:00) với 1 bot thẻ hợp lệ, 1 bot thẻ lỗi: tính phí, đánh lỗi như trước, log không lộ thẻ, token UnivaPay | Hồi quy: job bill tiền hằng ngày vượt giới hạn bạn bè; bắt buộc kiểm trên prd | **AI skip 04/12, chưa ai test** | **AI skip 09/12, chưa ai test** |

- ⚠️ Slot thiếu TC: Mua mới / nâng cấp gói bot trả thẻ hoặc chuyển khoản → webhook Univapay → 契約詳細 cập nhật: chưa có TC chạy staging/prd (NEW-1272 chỉ local, chỉ kiểm 操作履歴)

### 4.9. ASP / affiliate / エルメ紹介 — 6 main case / 68 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-554 | hồi quy | ASP管理: đăng ký affiliater mới (アフィリエイター新規登録) và sửa 基本情報 được lưu, mở lại đúng | Luồng chính: affiliater đăng ký, đầu vào của toàn bộ ASP và hoa hồng | Đạt (cucdtk 04/12) | ✅ (AI 09/12) |
| 2 | NEW-556 | hồi quy | Affiliater đăng nhập cổng ASP xem được trang chủ, chi tiết LOA và báo cáo thưởng | Luồng chính: affiliater xem báo cáo thưởng trên cổng ASP, mặt người ngoài thấy trực tiếp | Đạt (cucdtk 04/12) | **AI skip 09/12, chưa ai test** |
| 3 | NEW-750 | #45165 | Lưu 共通設定 có script/onerror/iframe/javascript: trong 利用規約, TOPページ設定: DB lưu nguyên, cổng affiliater lọc khi hiển thị, không chạy script | Fix trực tiếp: XSS-H4, hỏng thì script chạy trên trình duyệt affiliater; không chạy lại trên prd | Đạt (AI 04/12) | **Member skip (cucdtk 09/12)** |
| 4 | NEW-953 | #45165 | 紹介リンク・成約状況: gửi user_id người khác và rate_aff bị sửa vẫn chỉ trả dữ liệu của mình với tỉ lệ thưởng đã lưu | Fix trực tiếp: AC-M2, hỏng thì lộ dữ liệu người khác, sai tỉ lệ thưởng; không chạy lại trên prd | **Member skip (cucdtk 01/12)** | **Member skip (cucdtk 09/12)** |
| 5 | NEW-966 | #45151 | API /api/affilate/* get-list-data-export với email chủ và csvManagementId của chính bot vẫn trả dữ liệu đúng contract cũ (đã revert HMAC) | Fix trực tiếp: sau revert giữ hành vi cũ; hỏng thì landing affiliate bên ngoài ngừng chạy | **Member skip (haodtb 03/12)** | **Member skip (haodtb 09/12)** |
| 6 | NEW-760 | #45165 | エルメ紹介プログラム sau whitelist cột sắp xếp: lọc tháng, 「全期間」, sắp xếp cột và xuất CSV vẫn bình thường | Hồi quy: màn hoa hồng エルメ紹介 của khách bị chạm khi whitelist cột sắp xếp | Đạt (cucdtk 01/12) | ✅ (cucdtk 09/12) |

- ⚠️ Slot thiếu TC: Bạn bè kết bạn / thao tác qua link affiliater → 成約状況 ghi nhận và 報酬 tính đúng: không có TC hợp lệ (NEW-757, NEW-954 thuộc #44673 Reject)

### 4.10. Phân tích (クロス分析, URL, conversion, CSV, backup) — 6 main case / 58 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-624 | hồi quy | Tạo クロス分析 trục タグ với 分析項目, xem bảng kết quả 分析リスト khớp dữ liệu bạn bè | Luồng chính: クロス分析 ra đúng số sau khi viết lại 4 API hiệu năng | Đạt (haodtb 04/12) | ✅ (haodtb 09/12) |
| 2 | NEW-566 | #45151 | CSV管理 xuất CSV theo bộ lọc: số dòng và giá trị cột khớp danh sách friend đã lọc | Luồng chính: xuất CSV qua filter engine mới; sai là khách nhận file sai dữ liệu | Đạt (haodtb 04/12) | ✅ (haodtb 09/12) |
| 3 | NEW-278 | #41502 | Bot nhiều friend: 「分析対象人数」 ở trang kết quả クロス分析 khớp số friend lọc cùng điều kiện ở 友だちリスト | Fix trực tiếp: query hiệu năng mới chỉ lộ sai trên dữ liệu lớn; kiểm trên prd bot thật | Đạt (haodtb 30/11) | **AI skip 09/12, chưa ai test** |
| 4 | NEW-1383 | #45153, #46269 | CSV管理: thao tác theo id (xoá, sửa, cập nhật, xuất) với csv của bot khác bị 403 「この権限は許可されていません。」, không trả tệp | Fix trực tiếp: hỏng thì tải được CSV bạn bè của bot khác; không chạy lại trên prd | **AI skip 04/12, chưa ai test** | **Member skip (haodtb 09/12)** |
| 5 | NEW-606 | #45164 | CSV管理 tab 「インポート」: import CSV hợp lệ, lịch sử hiện đúng tên file gốc, job xử lý xong | Fix trực tiếp: kiểm upload mới không chặn nhầm CSV hợp lệ; media RULE-08, bắt buộc kiểm trên prd | Đạt (cucdtk 30/11) | ✅ (cucdtk 09/12) |
| 6 | NEW-794 | #45230 | URL rút gọn /l/{unique_key}, /s/{bot_id}/{unique_key}: key hợp lệ vẫn chuyển hướng đúng đích; key chứa emoji, ký hiệu trả 404 thay vì 500 | Hồi quy: link rút gọn trong tin đã gửi phải còn chạy; domain RULE-08, bắt buộc kiểm trên prd | Đạt (anhptn 01/12) | ✅ (anhptn 09/12) |

### 4.11. System Admin (日次売上…) — 6 main case / 31 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-561 | #41710 | 日次売上 スタンダード・プロ: đối chiếu dữ liệu theo ngày, gói và kỳ thanh toán | Luồng chính: 日次売上 đúng số sau khi viết lại query thống kê; kiểm trên prd với dữ liệu thật | Đạt (haodtb 04/12) | **Member skip (haodtb 09/12)** |
| 2 | NEW-570 | #41509 | 当日決済 (/admin/payment-daily): ngày có dữ liệu, thẻ tỉ lệ スタンダード/プロ và 月払い/年払い đúng số 件, tiền và % | Luồng chính: 当日決済 đúng số sau khi viết lại query; kiểm trên prd với dữ liệu thật | Đạt (haodtb 30/11) | ✅ (haodtb 09/12) |
| 3 | NEW-1398 (qa-41710-daily-sales-enterprise-monthly) | #41710 | 日次売上 エンタープライズ: đối chiếu số liệu bảng 月払い | Fix trực tiếp: query mới từng đếm sai 解約 エンタープライズ (bug #46536); kiểm trên prd | Đạt (AI 01/12) | **Member skip (haodtb 09/12)** |
| 4 | NEW-877 | #45159 | ユーザーリスト: từ khoá trên URL chứa ký tự thoát chuỗi JS, thẻ script hiển thị dạng chữ, không chạy; tìm bằng email vẫn đúng | Fix trực tiếp: XSS-C2 nhắm phiên super admin; phần tấn công không chạy lại trên prd | Đạt (AI 01/12) | **AI skip 09/12, chưa ai test** |
| 5 | NEW-1165 (45158-review-20261111-refund-positive) | #45158 | System Admin lưu hoàn tiền hợp lệ (sandbox) vẫn hoạt động sau thay đổi bảo mật #45158 | Fix trực tiếp: hỏng thì không hoàn tiền được; chỉ local, bill tiền bắt buộc kiểm trên prd | Chỉ chạy local — Đạt (thanhntp 08/12) | — |
| 6 | NEW-633 | hồi quy | System Admin 返金管理 và 年毎の決済 mở được, hiển thị dữ liệu theo năm, tháng | Hồi quy: hai màn tiền bị #45158 chạm; bill tiền, bắt buộc kiểm trên prd | Đạt (AI 01/12) | **AI skip 09/12, chưa ai test** |

### 4.12. Hạ tầng: route / API nội bộ / log / job / migration / webhook転送 / thông báo — 6 main case / 64 TC

| # | TC | Ticket | Nội dung kiểm | Vì sao là main case | Staging | Prd |
|---|---|---|---|---|---|---|
| 1 | NEW-656 | #45161 | API nội bộ do job gọi nhận đúng KEY_CERTIFICATION_API vẫn xử lý bình thường; log không ghi giá trị key | Luồng chính: job gửi tin qua API nội bộ; chỉ local, job RULE-08 bắt buộc kiểm trên prd | Chỉ chạy local — Đạt (AI 21/11) | — |
| 2 | NEW-414 | #45229 | Sau release, F5 thường (không hard-reload) vẫn tải bản JS/CSS mới ở các màn có file đổi | Luồng chính: smoke ngay sau deploy; chỉ staging/prd mới tái hiện được cache bản cũ | **AI skip 05/12, chưa ai test** | **AI skip 09/12, chưa ai test** |
| 3 | NEW-657 | #45161 | API nội bộ do job gọi từ chối key sai, key rỗng hoặc thiếu và key kiểu boolean true | Fix trực tiếp: lỗ so sánh lỏng cho gọi API nội bộ không cần key; không chạy lại trên prd | Đạt (AI 04/12) | **AI skip 09/12, chưa ai test** |
| 4 | NEW-789 | #45230 | job:RecoverBotsFlagGetOldFriend (03:10): LINE treo với 1 bot thì lệnh không đứng, ghi lỗi bot đó và chạy tiếp bot sau | Fix trực tiếp: lỗi production làm job ngừng giữa chừng; chỉ local, job bắt buộc kiểm trên prd | Chỉ chạy local — Đạt (AI 13/11) | — |
| 5 | NEW-859 | #45230 | Cấu hình queue database retry_after và worker thực tế; mô phỏng hai worker không xử lý trùng một job | Fix trực tiếp: sai thì một job chạy hai lần; chỉ local, job bắt buộc kiểm cấu hình prd | Chỉ chạy local — Đạt (AI 13/11) | — |
| 6 | NEW-837 | #45246–#45250 | Sau 6 migration index F-49: màn hình và số liệu các màn liên quan (talk list, クロス分析, 契約情報…) không đổi | Hồi quy: index chạm bảng dùng chung nhiều màn; hỏng là sai số hoặc chậm toàn hệ thống | Đạt (loantt 01/12) | **AI lỗi, chưa ai test** |

- ⚠️ Slot thiếu TC: Job thật trên staging/prd gọi API nội bộ bằng KEY_CERTIFICATION_API cấu hình riêng (vd bạn bè nhận tin do job gửi): nhóm 3b chưa có TC, NEW-656 chỉ local

## 5. Việc cần làm trước / ngay sau release

**2 main case đang FAIL + 1 Blocked** (staging hoặc prd; prd cập nhật 10/12):

- NEW-1114 (Lesson / レッスン予約) — Trang public Salon/Lesson: id_token sai kèm u_code đúng/sai không xem được booking của U2 (dùng chung Salon) · staging: FAIL (AI 04/12) · prd: AI skip 09/12, chưa ai test · lỗi có sẵn trước sprint (trùng #42437), member skip — không chặn release
- **NEW-210** (Broadcast 一斉配信) — Thêm tin bằng 「テンプレートを引用して編集する」 có ký tự đặc biệt: form sửa, lưu và payload gửi LINE đúng nguyên văn · staging: Đạt (ngannt 02/12) · **prd: FAIL (AI 09/12)** — sau 「決定」 không có ô soạn, phải 「登録」 → 「編集」 → member chạy tay xác nhận
- **NEW-558** (Lesson / レッスン予約) — Khung kín có khách đăng ký nhận thông báo: khách huỷ thì người chờ nhận tin có chỗ trống · staging: Đạt (quyend 30/11) · **prd: Blocked (quyend 09/12)** — ghi "Bên salon ko có chức năng dky chờ chỗ trống", TC là Lesson → chạy lại trên Lesson
- NEW-1545 (Chat 1:1) — prd FAIL chiều 09/12 đã chuyển Đạt (ngannt 09/12)

**29 main case chưa có kết quả Đạt / FAIL trên staging:**

- NEW-946 (Salon / 面談予約 (đặt lịch)) — Callback OAuth Google Calendar salon với state sửa, thiếu, đã huỷ hoặc phiên người khác bị từ chối, không gắn token · Member skip (quyend 04/12)
- NEW-1115 (Lesson / レッスン予約) — Bước thanh toán Univapay khi đặt Salon/Lesson: get-info-card, customer ID và calendar_type (dùng chung Salon) · Member skip (quyend 04/12)
- NEW-1108 (Event / イベント予約) — Booking Event public chặn IDOR: không huỷ, đổi, xoá, cập nhật hay xem được booking của người khác · Member skip (quyend 04/12)
- NEW-7 (Mua item / 商品販売 + thanh toán phía khách) — Trong app LINE, khách chưa có u_code bấm mua ở trang sản phẩm v2 được chuyển sang trang nhập thông tin với u_code của mình · Member skip (quyend 01/12)
- NEW-1537 (QRコードアクション / QR / 流入経路) — Lưu logo QR JPG/PNG hợp lệ ở 流入経路 オプション設定: logo hiện ở QR; tệp lạ bị chặn, logo cũ giữ · Chưa test
- NEW-522 (Form trả lời (khách điền + quản trị form)) — Khách mở form qua LIFF khi không có phiên admin, điền và gửi; admin thấy câu trả lời, tag, 友だち情報 · AI skip 04/12, chưa ai test
- NEW-1545 (Chat 1:1 / チャット管理) — Đã đăng nhập tải ảnh, PDF của tin mới và tin trước release ở 1:1チャット; tin mất file vẫn báo lỗi như cũ · Chưa test
- NEW-1546 (Template テンプレート) — Upload ảnh template 画像 (ảnh thường, image map) và 「パネル・ボタン」 qua server ảnh: lưu, mở lại đúng ảnh, bạn bè nhận đúng · Chưa test
- NEW-207 (Broadcast 一斉配信) — Gửi broadcast ngay tới đối tượng lọc chỉ gồm user test: chuyển sang 「配信履歴」, user test nhận đủ, friend khác không nhận · AI lỗi, chưa ai test
- NEW-204 (Broadcast 一斉配信) — Điều kiện 「◯日目まで送信済み」 ở nhóm OR kết hợp tag, 友だち情報: số 「再計算」 bằng hợp các tập · AI skip 04/12, chưa ai test
- NEW-333 (Rich menu) — 「表示・停止する」 hiển thị rich menu cho tất cả friend: user test thấy menu, bấm vùng chạy đúng action, sau đó dừng · AI skip 04/12, chưa ai test
- NEW-811 (Friend detail 友だち詳細 / memo) — API legacy /admin/save_memo: ID friend hoặc hội thoại của bot khác không sửa được memo · Member skip (anhptn@mcp 04/12)
- NEW-810 (Chat nhóm) — API nhóm legacy: đổi tên, đọc thành viên nhóm của bot khác bị từ chối · Member skip (anhptn@mcp 04/12)
- NEW-406 (Đăng nhập / 2FA / session / đăng ký / quên MK) — Chủ tài khoản đăng nhập → chọn bot → mở 7 màn chính → đăng xuất, không có trang lỗi · AI skip 04/12, chưa ai test
- NEW-806 (Phân quyền / staff スタッフ) — Gọi thẳng API lưu phân quyền bằng phiên staff hoặc chủ bot khác: bị từ chối 403, dữ liệu không đổi · Member skip (anhptn 03/12)
- NEW-723 (Phân quyền / staff スタッフ) — Staff mở URL mời, đăng nhập và bấm 「承認する」: staff thấy bot, chủ thấy staff trong danh sách 「スタッフ管理」 · AI lỗi, chưa ai test
- NEW-923 (Mypage / tài khoản) — Endpoint đổi email マイページ: khách chưa đăng nhập hoặc A gửi userId của B kèm email tuỳ ý, email B không đổi · Member skip (anhptn@mcp 04/12)
- NEW-192 (Mypage / tài khoản) — Gửi mã xác thực xoá tài khoản bằng id người khác: mã chỉ tới email người đang đăng nhập; chưa đăng nhập bị từ chối · Member skip (anhptn@mcp 04/12)
- NEW-1542 (Mypage / tài khoản) — Bỏ マイページ cũ: các liên kết 「マイページ」 phía User Admin dẫn tới /admin/my-page, màn System Admin vẫn mở được · Chưa test
- NEW-970 (App LME (mobile) + API app) — Staff chưa chấp nhận hoặc đã từ chối lời mời gọi API app theo bot bị từ chối; staff đã chấp nhận vẫn dùng được · AI skip 06/12, chưa ai test
- NEW-367 (App LME (mobile) + API app) — Đặt lại mật khẩu từ app (link qua API mobile): mở màn đặt lại mới; sau đó JWT cũ bị 401, đăng nhập lại được · Member skip (anhptn@mcp 04/12)
- NEW-1496 (MCP (OAuth / tool)) — Qua MCP gửi tin text, tạo và sửa template text, gửi template cho F01: get sau ghi đúng, LINE nhận đủ 2 tin · AI skip 08/12, chưa ai test
- NEW-770 (MCP (OAuth / tool)) — Đặt lại mật khẩu: thu hồi mọi refresh token MCP của user đó (mọi client); refresh token của user khác vẫn dùng được · AI skip 04/12, chưa ai test
- NEW-68 (Hợp đồng / bill LME (契約・Univapay)) — Webhook Univapay thu tiền định kỳ thành công cho hợp đồng おまとめ nhiều slot: hợp đồng gia hạn như trước, phản hồi không treo · Member skip (cucdtk 01/12)
- NEW-1493 (Hợp đồng / bill LME (契約・Univapay)) — Job handle:bill_max_friend (06:00) với 1 bot thẻ hợp lệ, 1 bot thẻ lỗi: tính phí, đánh lỗi như trước, log không lộ thẻ, token UnivaPay · AI skip 04/12, chưa ai test
- NEW-953 (ASP / affiliate / エルメ紹介) — 紹介リンク・成約状況: gửi user_id người khác và rate_aff bị sửa vẫn chỉ trả dữ liệu của mình với tỉ lệ thưởng đã lưu · Member skip (cucdtk 01/12)
- NEW-966 (ASP / affiliate / エルメ紹介) — API /api/affilate/* get-list-data-export với email chủ và csvManagementId của chính bot vẫn trả dữ liệu đúng contract cũ (đã revert HMAC) · Member skip (haodtb 03/12)
- NEW-1383 (Phân tích (クロス分析, URL, conversion, CSV, backup)) — CSV管理: thao tác theo id (xoá, sửa, cập nhật, xuất) với csv của bot khác bị 403 「この権限は許可されていません。」, không trả tệp · AI skip 04/12, chưa ai test
- NEW-414 (Hạ tầng: route / API nội bộ / log / job / migration / webhook転送 / thông báo) — Sau release, F5 thường (không hard-reload) vẫn tải bản JS/CSS mới ở các màn có file đổi · AI skip 05/12, chưa ai test

## 6. Điểm cần Leader chốt

| # | TC / tính năng | Vấn đề | Đề xuất |
|---|---|---|---|
| 1 | NEW-558 (Lesson, #42270 tin 空き枠) | Expected ghi "gửi qua job" (Leader Q18), nhưng sau khi revert D-13 code gửi tin ngay trong request (file 09) | Chốt expected trước khi chạy trên prd |
| 2 | NEW-1414 (Salon, trần 31 ngày API khung giờ) | Giới hạn 31 ngày (D-60) còn chờ Tu xác nhận | Giữ làm main case hồi quy; sửa expected nếu trần đổi |
| 3 | NEW-1427 (Action, #44641) | #44641 đã revert phần đổi spec; TC chỉ kiểm hành vi cũ (khách nhận đúng tin có URL) | Giữ — Action không còn TC giao diện nào chạy action trọn luồng |
| 4 | MCP — luồng kết nối OAuth | Chỉ có TC gắn #45157 (Reject): NEW-347, NEW-348, NEW-355, NEW-362. Danh sách prd của PhapBT vẫn có "MCP kết nối, đăng nhập không hiện 2FA" | Nếu coi là hồi quy → thêm NEW-347 / NEW-362 vào main case MCP |
| 5 | App LME — push thông báo | Không có TC push nào trong bộ TC | Xác nhận #45152 có chạm đường đăng ký nhận push không; có thì cần viết TC |
| 6 | Hợp đồng / bill LME | Luồng mua mới / nâng gói → webhook → 契約詳細 chưa có TC chạy staging / prd. 3 main case tiền chỉ chạy local (NEW-935, NEW-442, NEW-224) | Trên prd chỉ kiểm được qua giao dịch thật trên bot test hoặc log Dev |
| 7 | ASP — link affiliater → 成約 → 報酬 | Chỉ có TC của #44673 (Reject): NEW-757, NEW-954 | Nếu coi là hồi quy → thêm 1 trong 2 TC này |
| 8 | Hạ tầng — job gọi API nội bộ (KEY_CERTIFICATION_API) | NEW-656, NEW-789, NEW-859 chỉ chạy local; key cấu hình riêng trên prd | Dev xem log job prd sau deploy (trùng TC-ENV003-03 ở [16-main-case-ngannt-2026-12-09.md](16-main-case-ngannt-2026-12-09.md)) |
| 9 | #44685 preview (NEW-753, NEW-754, NEW-1241 → NEW-1245) | Code đã revert, không có TC nào kiểm riêng hành vi cũ | Không chọn main case; xác nhận không cần test |
| 10 | NEW-616 (友だち情報, #44620 link `/redirect/friend-file`) | #44620 revert → link công khai như cũ; không chọn | Thêm vào 友だち情報 nếu coi link này là luồng khách dùng |
| 11 | Xếp lại tính năng | Một số TC được chuyển sang tính năng hợp hơn khi chọn: NEW-667 → 友だちリスト; NEW-666, NEW-668 → 友だち詳細; NEW-665 → Event; NEW-770 → MCP; NEW-367 → App LME | Chỉ ảnh hưởng cách nhóm, không đổi nội dung TC |
