# Verify docs Public API v1 bằng request thật — production

| Hạng mục | Giá trị |
|---|---|
| Docs | `spec-features/api-public/docs/api-detail-spec_vi_new.html` — bản 1.3.0 (21/11/2026). `L<n>` = số dòng trong file HTML này |
| Môi trường | Production `https://api.lmes.jp/v1` |
| Bot | 45545 (`StepDuy1`, hash MCP `qPVVda`) — bot QA dùng chung, 35 friend |
| Friend nhận tin | 59907930 (chỉ gửi tin tới friend này) |
| Key | full `…d5aa…c354` · read `…6808…6ba1` · hết hạn `…6bd7…ec176` · bot khác `…051a…393c` (key không ghi vào file nào) |
| Thời gian chạy | 22/11/2026 11:12 – 12:10 JST |
| Khối lượng | 1.209 request ghi log · 550 test · 12/12 endpoint |
| Bằng chứng | [_live-results.json](_live-results.json) (550 test: khẳng định · request · expected · actual) · [_live-evidence.jsonl](_live-evidence.jsonl) (mọi request/response, key đã che) |

> ⚠️ `_live-evidence.jsonl` chứa dữ liệu prd của bot 45545 (tên LINE, email, LINE user ID của các friend QA). Không gửi file này ra ngoài nếu không cần.

## 0. Kết quả tổng

| Kết quả | Số test | Ý nghĩa |
|---|---|---|
| Khớp docs | 501 | API trả đúng như docs mô tả |
| Lệch docs | 28 (gộp thành 19 điểm ở §1) | Docs nói A, API trả B |
| NIT | 1 | Khác chi tiết không đáng kể |
| Thăm dò | 20 | Docs không nói; ghi lại hành vi thực tế ở §2 |
| Không verify được | 52 khẳng định | Liệt kê đủ ở §4 kèm lý do |

| Nhóm docs | Test | Khớp | Lệch |
|---|---|---|---|
| 2.2 Xác thực & scope | 17 | 17 | 0 |
| 2.3 / 2.6 Định dạng request & lỗi chung | 35 | 29 | 6 |
| 2.4 – 2.5 Response & header | 12 | 12 | 0 |
| 2.7 Rate limit | 12 | 8 | 2 |
| 2.8 Phân trang (6 endpoint danh sách + `/handling-statuses`) | 86 | 85 | 1 |
| 2.9 Idempotency | 19 | 19 | 0 |
| GET /friends | 42 | 40 | 1 |
| GET /friends/detail | 24 | 19 | 4 |
| GET /tags · /friend-info-fields · /scenarios · /templates | 9 (+ phần phân trang) | 9 | 0 |
| GET /conversations | 36 | 30 | 0 |
| GET /conversations/detail | 12 | 11 | 1 |
| POST /messages/push + 5. Message object | 87 | 76 | 3 |
| POST /messages/template | 26 | 25 | 0 |
| POST /do_action + 6. Action object | 133 | 121 | 10 |

## 1. Docs nói A — API trả B

Sắp theo mức độ. Cột (A) / (B) không tự chọn bên: có thể API sai, cũng có thể docs cần sửa theo API.

| ID | Mức | Endpoint | Chỗ docs | (A) Docs nói | (B) API thực tế | Request tái hiện |
|---|---|---|---|---|---|---|
| F-01 | `[BLOCKER]` | POST /do_action `friend_info` | L881 bảng "Giá trị chấp nhận khi ghi" · L883 · L1926 · L2029–L2030 | Field IMAGE / FILE không hỗ trợ ghi qua /do_action | Ghi được: `set` IMAGE bằng URL JPEG → 200, lưu nguyên URL ngoài · `clear` IMAGE / FILE → 200, **xoá luôn file** · `set` FILE bằng PDF (cả JPEG) → 200 · có validate riêng chưa có trong docs (`IMAGE field value must be JPEG/PNG`, `exceeds max size 1MB`, `has no host`, `FILE field value host cannot be resolved`) | `{"type":"friend_info","action":"clear","field_id":25798}` |
| F-02 | `[BLOCKER]` | POST /do_action `block` + `scenario` | L1648 "Hệ quả của thứ tự này" | `block.block` chạy trước scenario → `scenario.start` / `resume` trong cùng request bị bỏ qua | Scenario vẫn bắt đầu và **step gửi ngay được gửi tới friend vừa bị chặn**. Tái hiện 2/2 lần (11:48:14 và 11:50:34): lịch sử có 「ブロックしました」 + bản ghi bắt đầu scenario + message step0 cùng giây | `[{"type":"block","action":"block"},{"type":"scenario","action":"start","scenario_id":346189}]` |
| F-03 | `[MAJOR]` | Mọi endpoint | L353–L357 · L327 | 300 GET / 60 POST mỗi phút **mỗi bot**; nhiều key dùng chung hạn mức | Hạn mức đếm theo **từng node**, không theo bot. 324 GET trong 7,5 s → 0 lần 429. 650 GET trong 1 phút → 362 thành công. 62 POST trong 1 phút → cả 62 được xử lý (POST thứ 61, 62 thực thi thật). `X-RateLimit-Remaining` cùng phút chạy 2 chuỗi song song (299→0 và 299…241→238) | 320 GET `/handling-statuses` đồng thời trong < 10 s |
| F-04 | `[MAJOR]` | POST /do_action `friend_info.set` | L877 | TEXT: "Chuỗi bất kỳ. API không giới hạn độ dài ở bước kiểm tra" | Vượt độ dài cột thì **200 nhưng không ghi** (giữ giá trị cũ): TEXT custom & built-in -9: ≤ 500 lưu, 501 / 1.000 / 6.000 không lưu · -1 (システム表示名) 129 ký tự không lưu · -3 (メールアドレス) 256 ký tự không lưu | set field 375319 = `"a"×501`, đọc lại `/friends/detail` |
| F-05 | `[MAJOR]` | POST /do_action `point_plus` / `point_minus` | L878 · L1935–L1937 | POINT số nguyên, cho phép âm, API không giới hạn min/max | `point_plus` / `point_minus` tính trên **số nguyên 32-bit, bị tràn**: 2147483647 + 1 → −2147483648 · −2147483648 − 1 → 2147483647 · `point_plus 99999999999` từ trống → 0. Trong khi `set` / `point_replace` lưu đúng 99999999999. Tất cả đều 200 | `point_replace "2147483647"` rồi `point_plus "1"` |
| F-06 | `[MAJOR]` | GET /friend-info-fields | L807 · L370–L382 | Trang 1 bắt đầu bằng built-in, sau đó custom; phân trang offset chuẩn | Khi `limit` < 9: trang 2, 3, 4, 5 trả **cùng 1 nhóm field** (limit=2: `[371383, 371345]` ×4) và built-in -3 … -10 **không bao giờ xuất hiện**. `total_pages` vẫn = ceil(634/limit). limit ≥ 9 duyệt đúng 634/634 | `?limit=2&page=2` … `?page=5` |
| F-07 | `[MAJOR]` | POST (mọi endpoint) | L263 · L272 · L343 | JSON lỗi cú pháp → 400 `invalid_request`; mọi response kể cả lỗi là JSON | Body bị **cắt giữa chừng** (vd `{"lmessage_friend_ids": [1,`) → ~50% lần trả **500 trang HTML Apache** (không JSON, không `X-Request-Id`, không `X-RateLimit-*`): 7/12 · 4/8 · 4/8 · 4/6 lần. Lỗi cú pháp khác (`{bad json}`, dấu phẩy thừa, plain text) luôn 400 đúng | POST `/do_action` raw `{"lmessage_friend_ids": [1,` × 10 lần |
| F-08 | `[MAJOR]` | POST /do_action `scenario` | L1966 | Cùng friend + cùng scenario chạy quá 10 lần trong 1 giờ → lần vượt bị bỏ qua | 15 lần `scenario.start` (11:46:45 → 12:07:5x, 11 lần trong khung 12h) → **cả 15 lần đều chạy và gửi step0** | `scenario.start 346189` × 15 trong 21 phút |
| F-09 | `[MAJOR]` | POST /messages/push (url media) | L1794 bảng "Kiểm tra URL media" · L1805 | `url` (image/video/audio): redirect "Được theo" | Chỉ theo được redirect **cùng host** (httpbin→httpbin 200; http→https cùng host 200). Redirect **sang host khác** → 422 `media url returned HTTP 403` với 3 host đích khác nhau (samplelib.com, w3schools.com, p.lmes.jp) dù gọi thẳng URL đích đều 200 | image `url=https://httpbin.org/redirect-to?url=<URL p.lmes.jp>` |
| F-10 | `[MAJOR]` | GET /conversations ↔ /friends · /friends/detail · /do_action | L453 · L1237 | `/friends` gồm mọi friend LME quản lý; `lmessage_friend_id` của Conversation dùng cho `/conversations/detail`, `/friends/detail`, `/do_action` | 2 hội thoại có trong `/conversations` (`/conversations/detail` 200) nhưng **không có trong `/friends`**, `/friends/detail` → 404 `Friend not found`, `/do_action` → 404 `lmessage_friend_ids not found` | ID 61903630 (`1509 グループベトナム…`, blocked) · 60435425 (line_name `""`) |
| F-11 | `[MAJOR]` | GET /friends/detail | L627 · L2029–L2030 · L1594 | IMAGE / FILE → URL string (cảnh báo URL tương đối chỉ có ở /conversations/detail) | 7 giá trị là **đường dẫn tương đối** `/ext-media-bak/media/…` (thiếu host). Ghép `https://p.lmes.jp` + path → 200 | `/friends/detail?lmessage_friend_id=59907930` field 25799 · friend 6520049, 6520101, 63983699 |
| F-12 | `[MINOR]` | GET /friends/detail ↔ /friend-info-fields | L627 · L836 · L2048 | Giá trị SELECT là nhãn option; `label` ở /friend-info-fields "là giá trị thấy được ở /friends/detail"; -6 đọc ra là tên tỉnh | Field 25442: label `'select 1 '` / `'select 2 '` (có khoảng trắng cuối) nhưng value `'select 1'` / `'select 2'` → không khớp chuỗi. Field -6 trả `'東京都_edit'`, `'岩手県_edit'`, `'dc 2'` (ngoài 47 tỉnh) | friend 60888137, 6775258, 24277155 (25442) · 24240868, 26363359, 20927820 (-6) |
| F-13 | `[MINOR]` | GET /conversations/detail | L1594 | URL tương đối là bản ghi cũ bắt đầu bằng `/msg_template/…` | Gặp prefix khác: `/ext-media-step/media/voices/…` (audio trong template) · `/ext-media/media/image…` (quick reply ảnh). Không gặp `/msg_template/` | quét 37 hội thoại |
| F-14 | `[MINOR]` | Path / method sai | L344 | Sai path hoặc sai method → 404 `Endpoint not found: {METHOD} {path}` | Method khác GET mà **thiếu Content-Type** → 400 `Content-Type must be application/json` trước khi xét route: `DELETE /v1/tags`, `PATCH /v1/do_action`, `POST /v1/unknown`. Có Content-Type thì 404 đúng | `DELETE /v1/tags` không body |
| F-15 | `[MINOR]` | Mọi endpoint | L272 · L269 | Mọi response (kể cả lỗi) là JSON UTF-8; URL nên < 8 KB | URL ~9 KB → **414 trang HTML Apache** (không JSON) | `GET /friends?line_names=a×9000` |
| F-16 | `[MINOR]` | GET /friends `emails` | L464 | Email "khớp chính xác" | So khớp **không phân biệt hoa/thường** và **bỏ khoảng trắng 2 đầu** (`ngan123@gmail.com4` và ` Ngan123@gmail.com4 ` đều ra email lưu `Ngan123@gmail.com4`) | `?emails=ngan123@gmail.com4` |
| F-17 | `[MINOR]` | POST /messages/push · /do_action | L263 · L966 · L1815 · L1880 | Sai kiểu field → 400; `duration` là số nguyên dương | Kiểm kiểu lỏng: `text: 123` (số) → 200, **đã gửi "123"** · `duration: 1.5` → 200 · `duration: "60000"` → 200 · `friend_id: 12.5` → bị cắt thành 12 (`friend not found: 12`) · `friend_id: [..]` → 422 (không phải 400) · `value` số của friend_info được coi như chuỗi | `{"type":"text","text":123}` |
| F-18 | `[MINOR]` | POST /do_action `block.unblock` | L1582 bảng log hệ thống · L2005 | Log 「ブロックを解除しました」 = LME bỏ chặn friend | `unblock` qua API → normal nhưng **không tạo log** (chờ 20 s). `block` qua API có log 「ブロックしました」 | `{"type":"block","action":"unblock"}` |
| F-19 | `[NIT]` | POST /messages/push | L1806 | `Allowed: [image/jpeg, image/jpg, image/png]` | `Allowed: [image/jpg, image/jpeg, image/png]` (khác thứ tự) | image url GIF |

**Hệ quả của F-01 trên dữ liệu thật:** test `clear` field IMAGE 25798 của friend 59907930 đã xoá ảnh gốc (`/ext-media-bak/media/images/29/45545/form/1792650237wuzQmX.png`, 9,7 MB). Không ghi lại được qua API vì giới hạn 1 MB. File gốc vẫn tải được tại `https://p.lmes.jp/ext-media-bak/media/images/29/45545/form/1792650237wuzQmX.png` → cần upload lại trên web LME nếu cần.

## 2. Hành vi thực tế docs chưa nói (thăm dò)

| ID | Endpoint | Chỗ docs | Thử | Thực tế |
|---|---|---|---|---|
| P-01 | GET /conversations | L1222 · L1221 | `display_status=HIDDEN` · `tag_mode=AND` | Nhận chữ hoa (200). Docs chỉ nói hoa/thường cho `type` (L1788, L1908) và `id_type` (phân biệt, L967 — đúng) |
| P-02 | POST /do_action | L1909 | `action: "REMOVE"` | Nhận chữ hoa (200, tag được gỡ) |
| P-03 | GET /conversations | L1221 | `tag_mode=xor` khi không có tag_ids / tag_names | Vẫn 422 `tag_mode must be or\|and, got: xor` dù docs nói "chỉ có tác dụng khi có tag" |
| P-04 | GET /conversations | L1215 · L1249 | `confirm_status=abc` / `read` | 422 cùng message `confirm_status must be 0 (read) or 1 (unread), got: abc` |
| P-05 | GET /conversations | L1217 | `handling_status_names=見込みあり` (6 trạng thái trùng tên) | Lọc theo mọi ID cùng tên |
| P-06 | POST /do_action | L1928 · L1945 | `set` SELECT có cả `option_id` + `value` | 200, dùng `option_id` |
| P-07 | POST (key read) | L246 | key read + body sai / JSON lỗi / thiếu Content-Type | Luôn 403 `API key is read-only` (kiểm scope trước) |
| P-08 | POST | L342 | `Content-Type: application/json; charset=utf-8` | Được chấp nhận |
| P-09 | `/v2/tags` | L323 | version không tồn tại | 404 `Unsupported API version: /v2/tags (only /v1 is available)` — message không có ở bảng L333–L346; response không có `X-RateLimit-*` |
| P-10 | `https://api.lmes.jp/tags` (không /v1) | L323 | thiếu version | 401 `{"error":"invalid_request","error_description":"Missing or invalid Authorization header"}` — format khác hẳn Public API |
| P-11 | 429 nhóm ghi | L345 | > 60 POST/phút | `Rate limit exceeded: 60 requests/minute (write)`, `X-RateLimit-Limit: 60` (docs chỉ ghi mẫu nhóm đọc) |
| P-12 | POST /messages/push | L967 | `id_type: null` | Coi như mặc định `lmessage_friend_id`, 200 (đã gửi tin) |
| P-13 | POST /do_action | L1927 | `point_replace "007"` · `point_plus " 3 "` | Lưu 7 · value được trim |
| P-14 | /conversations/detail (template nhóm) | L1547 | gửi template nhóm có `{name}` | Phần tử con lưu **đã thay token** (`APIV1122_GRP msg 1/2 サポート…`); còn push text lưu nguyên `{name}` — đúng với chữ "có thể" của L1547 |

## 3. Phần đã verify khớp docs (tóm tắt)

| Nhóm | Nội dung đã kiểm và khớp |
|---|---|
| Xác thực | Thiếu / rỗng / sai / thừa ký tự key → 401 đúng message · key qua query / body không nhận · key hết hạn 401 `API key expired` (GET + POST) · key read gọi 3 POST → 403 `API key is read-only` · key bot B đọc/ghi dữ liệu bot A → 404 ở mọi endpoint (friend, tag, trạng thái, template, scenario) |
| Request / lỗi chung | 400 `Content-Type must be application/json` · 400 body sai kiểu / rỗng / mảng · 404 `Endpoint not found: …` (path sai, hoa/thường, `/do-action`, `/friend_info_fields`, dấu `/` cuối, sai method có Content-Type) |
| Response & header | `success` / `request_id` / `data` / `pagination`; lỗi chỉ có `success` / `request_id` / `error` · `X-Request-Id` = `request_id`, dạng `req_YYYYMMDD_8hex` (ngày JST) · `X-RateLimit-Limit` 300 (GET) / 60 (POST, kể cả 422) · 401/403 có `X-RateLimit-*`, Remaining = Limit · `Reset` = giây 00 phút kế · không có `Retry-After` ngoài 429 · POST thành công không có `data` |
| Phân trang | 6 endpoint: mặc định page 1 / limit 100 · page 0, -1, rỗng → 1 · page / limit không phải số → 400 đúng message · limit 0 / -5 → 400 `got: 0` / `got: -5` · limit 1000 → kẹp 500 + `warnings: ["limit_clamped"]` · limit 500 không có warnings · trang vượt → 200 mảng rỗng · total_pages / has_next đúng · `/friends` không có khối pagination · `/handling-statuses` bỏ qua page/limit · `/conversations/detail` không phân trang |
| Idempotency | Replay + `Idempotency-Replayed: true` · body giữ `request_id` cũ, header ID mới · replay không thực thi lại · body khác / khoảng trắng JSON khác / path khác → 409 `conflict` · key trim · 101 ký tự → 400 · 100 ký tự OK · header rỗng = không gửi · 4xx không lưu · phạm vi theo key · GET bỏ qua · push / template không gửi trùng · **409 `in_progress`** khi gửi đồng thời |
| Rate limit (phần khớp) | 401 / 403 / 400-Content-Type không trừ hạn mức; 422 có trừ · key read + full dùng chung bộ đếm (trên cùng node) · 429: `rate_limited`, `Rate limit exceeded: 300 requests/minute (read)`, `Retry-After` ≥ 1, Remaining 0 · đọc/ghi đếm riêng · request bị 429 không thực thi |
| GET /friends | `line_names` gần đúng, không phân biệt hoa/thường, khớp cả system_name, OR, `%` `_` nghĩa đen · `tag_ids` OR, 404 / 422 đúng message, tag bot khác 404 · `tag_names` bị bỏ qua · `added_date_from/to` bao gồm 2 đầu, 5 dạng sai → 422 đúng message (kể cả 2026-02-30), from > to → 422 · AND giữa filter · sắp xếp ngày kết bạn mới nhất trước · gồm friend chặn OA / bị LME chặn / hội thoại ẩn · `friend_count` của tag khớp |
| GET /friends/detail | 400 / 404 đúng message · 9 field · system_name / email / phone = field -1 / -3 / -2 · POINT number · DATE YYYY-MM-DD · field chưa có dữ liệu không xuất hiện · scenario status 3 giá trị |
| GET /tags · /friend-info-fields · /scenarios · /templates · /handling-statuses | Tag ID giảm dần, tag mới lên đầu · built-in 9 field đầu, không có -5, -6 đủ 47 option, SELECT chưa có option → `options: null` · scenario ID giảm dần, 3 số đếm khớp MCP · `/templates` không có template con, thứ tự khớp MCP 500/500 · handling-statuses mảng phẳng |
| GET /conversations | Mọi filter (`confirm_status`, `handling_status_ids/names`, `line_names`, `tag_ids/names`, `tag_mode`, `display_status`) + mọi lỗi 404 / 422 đúng message · favorite đứng đầu rồi tin mới nhất · không có field favorite · 8 field |
| GET /conversations/detail | 400 / 404 · ≤ 100 message mới nhất trước · 6 field trạng thái · dạng `data` của 21 message_type và phần tử con (≈ 1.800 message) · không có message > 365 ngày (bot trả phí) · hội thoại hết lịch sử → `messages: []` |
| POST /messages/push | Toàn bộ lỗi friend / messages / text / audio / URL (ftp, > 2000, không host, DNS, localhost, 127/10/172.16/192.168/169.254/[::1], timeout 5 s, 404, 405 HEAD, GIF, WebP, > 10 MB) / preview_url (http, > 2000, internal, DNS, 302, WebP, > 1 MB, 404) đúng message · lỗi ở phần tử sau thì không gửi phần tử trước · 5 message trộn loại gửi đúng thứ tự · đọc lại đúng url · `mark_confirmed` true / false / bỏ trống · token lưu nguyên, `[FRIEND_INFO_<id>]` lưu mã hoá · text 5.000 OK · token vượt giới hạn sau khi thay → không có trong lịch sử · bị LME chặn → 422 `ブロックしていますので送信できません。` |
| POST /messages/template | Toàn bộ lỗi (thiếu / rỗng / > 5 / thiếu id / 404 / template con / bot khác / edited_content với ảnh & nhóm / nhóm rỗng → `has no sendable message`) · có lỗi thì không gửi template nào · 5 template đúng thứ tự · edited_content → message_type text · edited_content rỗng = nội dung gốc · template nhóm → nhiều message · edited_content > 5.000 → 200 nhưng không có trong lịch sử |
| POST /do_action | Toàn bộ lỗi cấp request và từng action (tag / friend_info 24 case / scenario / handling_status / block / favorite / confirm) đúng message · validate trước, 1 action sai thì không chạy gì · friend trùng xử lý 1 lần · 150 phần tử trùng hợp lệ · friend lạ bị bỏ qua · thứ tự tag.add → tag.remove · type không phân biệt hoa/thường · field thừa bị bỏ qua · TEXT trim · DATE / today (JST) / clear · POINT set / replace / plus / minus / âm / clear · SELECT & -6 option_id · built-in -1 / -2 / -3 / -4 · handling_status attach thay thế / detach (ID kèm bị bỏ qua) · favorite (lên đầu danh sách) · confirm / unconfirm · hide (ẩn + đã đọc + log 「非表示しました」) / show · block (log, dừng scenario, giữ trạng thái xử lý) · scenario start / start lại / dừng scenario khác / stop dừng tất cả (ID sai không 404) / resume bỏ step < ngày + step gửi ngay / start_from > ngày cuối → completed + chạy 終了後シナリオ ngay / nhiều action scenario thì cái cuối thắng / start bỏ qua start_from · tag có action (gắn tag + đổi trạng thái): chạy sau nhóm 1 và ghi đè handling_status, 1度のみ không chạy lại khi đang có tag, gỡ rồi gắn lại thì chạy lại · tag 人数上限: không gắn cho friend mới, không lỗi, friend đã có không tính vượt · friend chặn OA vẫn áp tag / friend info |

## 4. Không verify được

| # | Chỗ docs | Khẳng định | Lý do | Cách verify |
|---|---|---|---|---|
| 1 | L236 | Hạn key 1日 / 1週間 / 30日 / 無期限; hết hạn 23:59:59 JST ngày phát hành + N; không gia hạn | Không biết ngày phát hành key hết hạn; cần chờ qua mốc | Phát hành key 1日, gọi trước / sau 23:59:59 ngày hôm sau |
| 2 | L236 | Tối đa 10 key / bot (tính cả key hết hạn chưa xoá) | Chức năng màn web | Thử phát hành key thứ 11 trên web |
| 3 | L236 | Xem lại key trên màn API連携, mỗi lần xem ghi lịch sử | Màn web | Kiểm 操作履歴 |
| 4 | L236 | Prefix `lme_live_sk_` giống mọi môi trường | Không có key staging | So key staging |
| 5 | L254 · L337 | Key đã xoá → 401 `API key has been deleted` | Không có key đã xoá | Xoá 1 key test rồi gọi |
| 6 | L255 · L341 | Bot đã xoá → 403 `Bot not found or not accessible` | Không xoá bot prd | Bot test riêng rồi xoá |
| 7 | L339 | 403 `API key is no longer active` | Chỉ khi dữ liệu key không nhất quán | Dev dựng dữ liệu |
| 8 | L257 | Xoay vòng key không gián đoạn | Cần phát hành key mới | Phát hành key mới, chạy song song |
| 9 | L230 | Base URL staging | Ngoài phạm vi (chỉ test prd) | Chạy lại bộ test trên staging |
| 10 | L299 | Lỗi từ hệ thống gửi tin có thể là tiếng Nhật | Chỉ gặp 「ブロックしていますので送信できません。」 | — |
| 11 | L322 · L999–L1000 · L1104–L1105 | 403 `quota_exceeded` (月1000通 / LINEプラン) | Không làm hết hạn mức trên prd | Bot free đã dùng 1.000 tin |
| 12 | L980–L985 | Cách đếm hạn mức (1 request = 1 tin, hoàn lại khi lỗi, gói LINE OA đếm theo lần gọi, reset 00:01 ngày 1, 配信数アラート 500 / 1.000) | Cần bot free + quan sát bộ đếm | Bot free, đếm trên màn web |
| 13 | L1001 · L1106 | 422 `Bot plan expired (over 7 days)` | Không có bot hết hạn | Bot hết hạn > 7 ngày |
| 14 | L1003 · L1109 · L326 | 422 do hệ thống gửi tin LME từ chối | Không tìm được input kích hoạt | Hỏi Dev điều kiện |
| 15 | L328 · L346 | 500 `server_error` dạng JSON `Internal server error` | Chỉ gặp 500 dạng HTML (F-07) | — |
| 16 | L405 | Kết quả idempotency lưu ≥ 24 giờ, dọn định kỳ | Cần chờ 24 giờ | Gửi lại cùng key sau 24 giờ |
| 17 | L416 | Lần đầu treo > 60 s thì giải phóng key | Không tạo được request treo | Dev giả lập |
| 18 | L417 · L974 | 500 với POST có thể đã thực thi một phần | Không tái hiện 500 cho POST hợp lệ | — |
| 19 | L267 | Filter ngày hiểu theo JST ở ranh giới giờ | Không có friend kết bạn sát 00:00 JST | Friend kết bạn 23:30 JST |
| 20 | L489 · L490 | `added_time` của friend old = ngày LME ghi nhận; ý nghĩa new / old | Chỉ kiểm được giá trị enum | Đối chiếu màn web |
| 21 | L548–L558 · L605 | Friend không có tên LINE: `/friends` trả `""`, `/friends/detail` trả `null` | Không có friend như vậy trong `/friends` (ID 60435425 có line_name `""` nhưng không có trong `/friends` — F-10) | Friend không tên LINE |
| 22 | L627 | DATE cũ `2002.06.21`, `2026/1/5` được chuẩn hoá; POINT không parse được → null | Không có dữ liệu như vậy | Dev dựng dữ liệu cũ |
| 23 | L743 | `/tags` chỉ trả tag chưa xoá; khác thứ tự kéo-thả màn タグ一覧 | Không có tool xoá tag; cần màn web | Xoá 1 tag test; đối chiếu màn web |
| 24 | L892 | `/scenarios` chỉ trả scenario chưa xoá | Không có tool xoá | Xoá 1 scenario test |
| 25 | L1153 | Không trả template nội bộ (gắn broadcast) và template thuộc thư mục đã xoá; template xoá bị xoá hẳn | Không có ID template nội bộ / thư mục đã xoá | Lấy template của broadcast qua MCP rồi gọi |
| 26 | L1102 | Template nội bộ → 404 ở /messages/template | Như #25 | Như #25 |
| 27 | L1108 | Template đơn rỗng không bị chặn (200 rồi gửi lỗi) | Không tạo được template đơn rỗng | — |
| 28 | L955 | Friend thấy tên / ảnh mặc định LINE OA, không có 送信者プロフィール | Cần xem trên app LINE | Xem LINE của friend 59907930 |
| 29 | L955 · L1072 · L1818–L1831 | Token được thay bằng giá trị thật khi gửi (`{name}`, `[FRIEND_INFO_*]`, `[date…]`, `[remain…]`; friend chưa có giá trị → rỗng) | API chỉ cho xem bản lưu (đã kiểm: lưu nguyên token) | Xem trên LINE tin `APIV15929-tok …` đã gửi lúc 11:52:13 tới friend 59907930 |
| 30 | L1832 | URL trong text được rút gọn theo cài đặt bot / template | Cần xem tin trên LINE | Như #29 |
| 31 | L1071 | Nút trong template giữ hành động đã cấu hình | Cần bấm nút trên LINE | — |
| 32 | L969 | Cài đặt 「返信時の自動確認済み変更」 không áp dụng cho API | Không biết bot đang bật hay tắt (đã kiểm: API không tự đánh dấu đã đọc) | Bật cài đặt trên web rồi test lại SND-05 |
| 33 | L1002 · L1107 | 422 khi friend **đã chặn LINE OA** (`blocked`) | Chỉ gửi tin tới friend 59907930 theo phạm vi được cho phép; đã kiểm nhánh LME chặn (`block`) | Friend test tự chặn OA |
| 34 | L2013 | `unblock` cho friend `blocked` đặt lại `normal` | Không có friend test đang chặn OA | Như #33 |
| 35 | L1661 | Friend đã chặn OA: scenario.start / resume bị bỏ qua | Tránh gửi tin cho friend ngoài phạm vi (phần tag / friend info đã kiểm) | Như #33 |
| 36 | L1867 · L1879 | Video / audio tối đa 200 MB | Không có file công khai > 200 MB đúng định dạng | Host file 201 MB |
| 37 | L1794 | HEAD không có Content-Length → GET đếm byte | Không tìm được host như vậy | Host tự dựng |
| 38 | L1854 | preview_url không có Content-Type thì xét đuôi .jpg/.jpeg/.png | Như #37 | Như #37 |
| 39 | L1810 · L1846 | Hành vi phía LINE (HTTPS / TLS1.2, preview > 1 MB không hiển thị) | Phía LINE | Xem trên LINE |
| 40 | L1344 | Bot free chỉ trả 180 ngày | Bot 45545 là bot trả phí | Bot free |
| 41 | L1376 | Friend chưa có hội thoại → 404 `Conversation not found` | Mọi friend của bot đều có hội thoại (chỉ kiểm ID không tồn tại / bot khác) | Friend mới chưa nhắn |
| 42 | L1541 · L1565 · L1519 | `unknown`, phần tử con `introduction`, scenario `data` dạng string | Không gặp trong dữ liệu | — |
| 43 | L1654 | Lỗi khi áp cho 1 friend không rollback friend khác | Không tạo được lỗi riêng lẻ | Dev giả lập |
| 44 | L1658 | 「何度でもアクション稼働」 chạy lại cả khi đã có tag | Chỉ dựng tag 1度のみ | Tag repeat_action = 1 |
| 45 | L1659 | Hành động khi đạt 人数上限 | Tag test không gắn limit action | Tag có limit action |
| 46 | L1981 · L1982 | Scenario chọn trực tiếp trong tag thắng action scenario; アクション chạy scenario cùng hàng đợi | Không cấu hình được qua tool; L1982 tự ghi "không xác định trước" | Tag có scenario |
| 47 | L1660 | Hành động của field 選択肢 / 年月日 / ポイント | Field test không gắn action | Field có action |
| 48 | L1662 · L1664 | Tin do action tính vào hạn mức; /do_action không kiểm hạn mức trước | Cần bot free | Như #12 |
| 49 | L1665 | Thay đổi qua API ghi nhận như thao tác của người sở hữu key | Cần màn 操作履歴 web | Xem 操作履歴 lúc 11:40–12:10 ngày 22/11 |
| 50 | L1650 | Khuyến nghị timeout ≥ 60 s cho request lớn | Khuyến nghị | — |
| 51 | L393 | Phân trang offset lệch khi dữ liệu đổi | Khuyến nghị | — |
| 52 | L358 · L360 | `Retry-After` khớp đúng số giây tới reset | Không đo được chính xác thời điểm nhận 429 trong burst đa luồng | Gọi tuần tự tới 429 |

## 5. Tác động lên prd trong lúc test

| Hạng mục | Chi tiết |
|---|---|
| Tin đã gửi tới friend 59907930 | 22 request `/messages/push` + 4 request `/messages/template` thành công (11:30 – 11:56) · scenario test gửi 6 lần `APIV1122_SC step0` + 15 lần `APIV1122_SC2 step0` · tổng ≈ 86 dòng mới trong lịch sử chat |
| Trạng thái friend 59907930 | Đã khôi phục và so với baseline: tag · friend info · handling_status `AT連打新630152` · favorite yes · display · normal · unread — **khớp**, trừ field IMAGE 25798 (xem dưới F-01) |
| Còn lại trên friend 59907930 | Field 25798 (`info image`) trống · scenarios[] có thêm `APIV1122_SC` (stopped) và `APIV1122_SC2` (completed) — không còn step chờ gửi · log 「ブロックしました」 / 「非表示しました」 trong lịch sử |
| Friend khác | 5975793 (blocked OA): gắn tag + set field test rồi gỡ — đã sạch · 60243010: test tag giới hạn, không bị gắn — đã sạch |
| Fixture tạo trên bot 45545 qua MCP LME (chưa xoá — MCP không có tool xoá) | Tag `APIV1122_A/B/C/D/LIM/ACT` (2740461 · 2740463 · 2740465 · 2740467 · 2740469 · 2740471) · action chain 22369305 · scenario `APIV1122_SC` 346191, `APIV1122_SC2` 346189 · friend info field `APIV1122_TXT/DATE/PT/SEL` (375319 · 375321 · 375323 · 375325) · template nhóm `APIV1122_GRP` 16976065 (con 16976069, 16976073), `APIV1122_EMPTY` 16976067 |
| Rate limit | 5 cửa sổ 1 phút trong khoảng 11:58 – 12:05 bắn ≈ 1.700 GET + ≈ 210 POST → người khác dùng API của bot 45545 trong các phút đó có thể đã gặp 429 |
