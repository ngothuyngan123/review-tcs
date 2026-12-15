# TEST-PLAN — verify docs JP 「L Message（エルメ）API/Webhook リファレンス」 (追記案 2026/11/23) trên production

> Sinh tự động bởi `python -I live_jp.py --write-plan TEST-PLAN.md` — sửa test thì sinh lại, không sửa tay.
> `ref` = `L<n>` trong HTML gốc `spec-features/api-public/docs/L_Message（エルメ）API_Webhook_リファレンス_株式会社ミショナ.html`. `conflict` = mã ở `API-DOCS/jp-apireference_2026-11-23/01-jp-vs-vi-docs.md` (JV-/JI-/JJ-/O-) và `02-jp-vs-spec-features.md` (JS-). Phạm vi API §2–§6, §8 (không §7 Webhook).

## 1. Tóm tắt

| Nhóm | Nội dung | Test | Không ghi | Chặn* | Có ghi | UNVERIFIABLE |
|---|---|---|---|---|---|---|
| AU | §2.2 認証（APIキー）・権限スコープ · lỗi xác thực §2.8 | 38 | 21 | 7 | 0 | 10 |
| HD | §2.5 header X-RateLimit-* / X-Request-Id · §2.7 共通レスポンス · §2.8 hình dạng lỗi | 11 | 11 | 0 | 0 | 0 |
| RQ | §2.1 ベースURL · §2.3 リクエスト形式 · path / method sai (§2.8) | 24 | 21 | 2 | 0 | 1 |
| PG | §2.4 ページング (6 endpoint danh sách + /handling-statuses + /conversations/detail) | 79 | 78 | 0 | 0 | 1 |
| FR | §3.1 友だち一覧の取得 GET /friends (chỉ đọc) | 48 | 46 | 0 | 0 | 2 |
| FD | §3.2 友だち詳細の取得 GET /friends/detail (chỉ đọc) | 20 | 19 | 0 | 0 | 1 |
| MS | §4.1–§4.5 マスタ取得 · §8.1 標準フィールドID一覧 (chỉ đọc) | 24 | 20 | 0 | 0 | 4 |
| CV | §5.3 カンバセーション一覧の取得 GET /conversations (chỉ đọc) | 34 | 33 | 0 | 0 | 1 |
| CVD | §5.4 直近メッセージの取得 GET /conversations/detail (chỉ đọc) | 21 | 18 | 0 | 0 | 3 |
| PV | §5.1 メッセージ送信 — lỗi request / message object (luôn kèm phần tử chặn DNS ở cuối → không gửi tin) | 79 | 0 | 71 | 0 | 8 |
| TV | §5.2 テンプレートメッセージの送信 — lỗi (luôn kèm template chặn ID giả ở cuối → không gửi) | 23 | 0 | 21 | 0 | 2 |
| DV | §6.1 友だち一括アクション — lỗi request / từng loại action (kèm action chặn tag_ids=[] ở cuối → không thực thi) | 70 | 5 | 62 | 0 | 3 |
| DW | §6.1 / §6.2 /do_action — ghi thật lên friend 59907930 (tag fixture, 4 field fixture, trạng thái hội thoại); không gửi tin | 61 | 0 | 0 | 49 | 12 |
| SC | §6.1 ステップ配信 · block/unblock · §5.3 last_message_date · §5.4 bản ghi scenario (gửi tin: step0 của fixture, tối đa 3 lần start) | 24 | 0 | 0 | 23 | 1 |
| SD | §5.1 / §5.2 gửi tin thật tới friend 59907930 + đọc lại ở /conversations/detail | 13 | 0 | 0 | 9 | 4 |
| ID | §2.6 冪等性（Idempotency-Key） — dùng /do_action favorite (không gửi tin) + 1 push / 1 template thật | 23 | 1 | 2 | 16 | 4 |
| RL | §2.5 レート制限 — đếm theo LOA, fixed window; 1 lần duy nhất vượt 60 POST/phút bằng POST /do_action không hợp lệ (≤ 70 request) | 13 | 9 | 1 | 0 | 3 |
| **Tổng** | | **605** | **282** | **166** | **97** | **60** |

\* **Chặn** = request POST tới friend 59907930 nhưng luôn kèm phần tử / action chặn (URL `.invalid`, template ID giả, `tag_ids: []`) hoặc mong đợi lỗi → chỉ ghi / gửi được nếu server lệch docs; `--no-write` bỏ cả nhóm này.

## 2. Mâu thuẫn → test chốt

| Mã | Test |
|---|---|
| F-03 | RL-05, RL-09, RL-U03 |
| JI-1 | FR-35 |
| JI-2 | PG-HS-01 |
| JI-3 | PA-01 |
| JI-4 | HD-08 |
| JJ-101 | SC-21 |
| JJ-103 | CVD-15, CVD-16, SC-03, SC-04 |
| JJ-104 | CVD-17 |
| JJ-105 | DW-U08 |
| JS-1 | DW-FI-02, DW-FI-03, DW-FI-04 |
| JS-2 | DV-U01 |
| JS-3 | CV-30 |
| JS-4 | SC-U01 |
| JS-5 | DW-U07 |
| JS-6 | DW-U08 |
| JS-7 | DW-ACT-04 |
| JS-8 | PA-04 |
| JS-9 | SC-21 |
| JS-10 | AU-U09 |
| JS-11 | AU-U09 |
| JS-12 | SC-12 |
| JS-13 | MS-TP-03 |
| JS-14 | PV-U05 |
| JS-15 | PV-U05 |
| JS-16 | DW-U06 |
| JS-17 | CVD-13, SC-18 |
| JS-18 | CV-29, SC-13 |
| JS-19 | FD-17 |
| JS-20 | DV-U03 |
| JS-21 | AU-U03 |
| JS-22 | DW-TG-03 |
| JS-23 | RQ-U01 |
| JS-24 | DW-U09 |
| JS-25 | AU-05 |
| JS-26 | AU-U06 |
| JV-1 | ID-04, ID-05 |
| JV-2 | ID-U03 |
| JV-3 | DV-X3, SC-07 |
| JV-4 | DV-X2, DV-X3, DV-X4, DV-X5, DW-TG-07, DW-HS-03 |
| JV-5 | AU-U06 |
| JV-6 | RQ-01 |
| JV-7 | FD-06, PA-13, TA-03, DW-JV7-01, DW-JV7-02 |
| JV-8 | FD-19, SC-09 |
| JV-9 | PV-U05 |
| JV-10 | AU-11, RQ-09, RQ-10, RQ-11 |
| JV-102 | CV-U01, SC-02, SD-02 |
| JV-103 | CV-29, SC-13 |
| JV-104 | CVD-10 |
| O-19 | DW-U03 |
| O-20 | DW-U01 |

## 3. An toàn & điều kiện chạy

| Hạng mục | Quy tắc (code tự áp) |
|---|---|
| Friend ghi / gửi tin | Chỉ 59907930 (theo lmessage_friend_id hoặc LINE ID của chính friend này). ID khác trong POST phải là ID giả ≥ 1999990000 / U000…; vi phạm → request không được gửi (SKIP 'CHẶN AN TOÀN'). |
| Tag / scenario / template | Chỉ fixture APIV1122_* hoặc ID giả / ID của bot khác (đọc bằng key bot khác). |
| friend_info | Chỉ 4 field fixture 375319 / 375321 / 375323 / 375325. Không set/clear IMAGE / FILE / built-in (-6 chỉ khi `--allow-builtin-negative` và có action chặn). |
| Trần tin | ≤ 30 tin tới 59907930 (đếm request 2xx + đối chiếu lịch sử); scenario.start ≤ 3. Kiểm trước khi gửi theo số tin tối đa request có thể sinh. |
| Rate limit | Client tự giới hạn 150 GET / 40 POST mỗi 61 s. Chỉ RL-05 cố ý vượt 60 POST/phút: ≤ 70 POST /do_action `actions: []` (422, không tác dụng phụ). |
| Khôi phục | Snapshot trước khi chạy; `try/finally` khôi phục tag fixture, 4 field fixture, 対応ステータス, block, display, favorite, scenario (stop nếu lúc snapshot không có scenario following), confirm_status; so lại → `_restore.json`. |
| Evidence | `_live-evidence.jsonl`: mọi request (method, path, query, body, status, header chọn lọc, body response, giờ JST); key che `…xxxx…yyyy`; line_name / system_name / email / phone / line_friend_id / giá trị friend_info / last_message / nội dung message của friend khác 59907930 → `<redacted>`. |
| Tiền đề | Friend 59907930 lúc snapshot: block_status = normal (nếu không, test block SKIP); KHÔNG đang nhận ステップ配信 nào (nếu có, mọi test SC-* SKIP vì start/block sẽ dừng scenario đó). |

## 4. Danh sách test

### AU — §2.2 認証（APIキー）・権限スコープ · lỗi xác thực §2.8

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| AU-01 | L741 · L602 · L719 | Không gửi header X-LME-API-KEY → 401 unauthorized 'Missing X-LME-API-KEY header' | Không |  |
| AU-02 | L741 | Header X-LME-API-KEY rỗng (「ヘッダーが未指定、または空」) → 401 'Missing X-LME-API-KEY header' | Không |  |
| AU-03 | L741 | Key đúng dạng lme_live_sk_<32hex> nhưng không tồn tại (入力誤り) → 401 'Invalid API key' | Không |  |
| AU-04 | L741 | Key thật + thừa 1 ký tự (余分な文字) → 401 'Invalid API key' | Không |  |
| AU-05 | L601 | Key truyền qua query string không được nhận (クエリ文字列では受け付けません) → 401 'Missing X-LME-API-KEY header' | Không | JS-25 |
| AU-06 | L601 | Key trong request body không được nhận (リクエストボディでは受け付けません) → 401 'Missing X-LME-API-KEY header' | Không |  |
| AU-07 | L719 · L741 | Key hết hạn gọi GET → 401 unauthorized 'API key expired' | Không |  |
| AU-08 | L719 · L741 | Key hết hạn gọi POST → 401 unauthorized 'API key expired' | Không |  |
| AU-09 | L601 · L608 | Key read gọi GET → 200 (権限 read = chỉ đọc) | Không |  |
| AU-10a | L608 · L720 · L741 | Key read gọi POST /do_action → 403 forbidden 'API key is read-only' | Không |  |
| AU-10b | L608 · L720 · L741 | Key read gọi POST /messages/push → 403 forbidden 'API key is read-only' | Không |  |
| AU-10c | L608 · L720 · L741 | Key read gọi POST /messages/template → 403 forbidden 'API key is read-only' | Không |  |
| AU-11 | L608 · L657 | (JV-10) L608: key read gọi 書き込みAPI（POST/PUT/DELETE）→ 403. Thử PUT /v1/do_action bằng key read: 403 read-only hay 404 (v1 không có endpoint PUT) | Không | JV-10 |
| AU-12 | L722 · L912 | Key bot khác đọc friend 59907930 (thuộc LOA khác) → 404 not_found 'Friend not found' | Không |  |
| AU-13 | L722 · L1736 | Key bot khác đọc hội thoại 59907930 → 404 'Conversation not found' | Không |  |
| AU-14 | L722 · L1945 · L1980 | Key bot khác + /do_action friend 59907930 → 404 'lmessage_friend_ids not found: [59907930]' (không ghi gì) | Chỉ khi server lệch docs (có chốt chặn) |  |
| AU-15 | L722 · L1415 | Key bot khác + /messages/push tới 59907930 → 404 'friend not found: 59907930' | Chỉ khi server lệch docs (có chốt chặn) |  |
| AU-16 | L722 · L1535 | Key bot khác + /messages/template tới 59907930 → 404 (lỗi friend như メッセージ送信) | Chỉ khi server lệch docs (có chốt chặn) |  |
| AU-17 | L722 · L779 · L811 | Key bot khác + /friends?tag_ids=<tag fixture A của bot 45545> → 404 'tag_ids not found: [2740461]. Use GET /v1/tags to list available tags.' | Không |  |
| AU-18 | L722 · L1635 | Key bot khác + /conversations?handling_status_ids=<対応ステータス của bot 45545> → 404 | Không |  |
| AU-19 | L722 · L779 · L811 | Key bot 45545 + /friends?tag_ids=<tag của bot khác> → 404 tag_ids not found | Không |  |
| AU-20 | L722 · L1957 · L2107 | /do_action tag.add tag của bot khác → 404 'actions[0] tag_ids not found: [<id>]' | Chỉ khi server lệch docs (có chốt chặn) |  |
| AU-21 | L722 · L2107 | /do_action scenario.start scenario của bot khác → 404 'actions[0] scenario_id not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| AU-22 | L722 · L2107 | /do_action handling_status.attach trạng thái của bot khác → 404 'actions[0] handling_status_id not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| AU-23 | L722 · L1535 | /messages/template template của bot khác → 404 'templates[0] template_id not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| AU-24 | L722 · L1635 | /conversations?handling_status_ids=<trạng thái bot khác> → 404 handling_status_ids not found | Không |  |
| AU-25 | L722 · L1635 | /conversations?tag_ids=<tag bot khác> → 404 'tag_ids not found: [<id>]. …' | Không |  |
| AU-26 | L602 | APIキー có dạng lme_live_sk_<32hex> (kiểm cục bộ các key trong .env — không in giá trị) | Không |  |
| AU-U01 | L601 | Hạn key 1日/1週間/30日/無期限; hết hạn 23:59:59 JST ngày phát hành + N; không gia hạn / không đổi sang 無期限 | — (UNVERIFIABLE: Cần phát hành key mới trên màn API連携 và chờ qua mốc hết hạn · Cách verify: Phát hành key 1日, gọi GET /tags trước và sau 23:59:59 JST ngày hôm sau) |  |
| AU-U02 | L601 | 1 LOA tối đa 10 key (tính cả key hết hạn chưa xoá) | — (UNVERIFIABLE: Thao tác trên màn web · Cách verify: Phát hành key thứ 11 trên API連携) |  |
| AU-U03 | L601 | Key xem lại được ở 「API連携」, mỗi lần xem ghi 操作履歴 | — (UNVERIFIABLE: Màn web · Cách verify: Xem key rồi kiểm 操作履歴 / アクティビティログ) | JS-21 |
| AU-U04 | L601 | Key mới dùng được ngay; key cũ dùng tới hạn → xoay vòng không gián đoạn | — (UNVERIFIABLE: Cần phát hành key mới · Cách verify: Phát hành key mới, gọi song song 2 key, xoá key cũ) |  |
| AU-U05 | L719 · L741 | Key đã xoá → 401 'API key has been deleted' | — (UNVERIFIABLE: Không có key đã xoá để thử · Cách verify: Phát hành key test, xoá trên web rồi gọi GET /tags) |  |
| AU-U06 | L720 · L741 | 403 'API key is no longer active' — chỉ khi dữ liệu không nhất quán; key bị 無効化 → 403 | — (UNVERIFIABLE: Không dựng được trạng thái key này trên prd · Cách verify: Dev dựng dữ liệu key status=2 chưa hết hạn) | JV-5 · JS-26 |
| AU-U07 | L720 · L741 | LOA đã xoá → 403 'Bot not found or not accessible' | — (UNVERIFIABLE: Không xoá bot prd · Cách verify: Bot test riêng, phát hành key rồi xoá bot) |  |
| AU-U08 | L514 | API連携 dùng được ở mọi gói kể cả gói free, không thu phí thêm | — (UNVERIFIABLE: Bot 45545 là bot trả phí · Cách verify: Bot gói free phát hành key rồi gọi API) |  |
| AU-U09 | L515 | Operator cần 主管理者 cấp quyền API連携 mới phát hành key được | — (UNVERIFIABLE: Màn phân quyền web · Cách verify: Tài khoản 運用者 mở màn API連携) | JS-10 · JS-11 |
| AU-U10 | L610 | Không nhúng key vào phía client (khuyến nghị) | — (UNVERIFIABLE: Khuyến nghị, không phải hành vi server · Cách verify: —) |  |

### HD — §2.5 header X-RateLimit-* / X-Request-Id · §2.7 共通レスポンス · §2.8 hình dạng lỗi

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| HD-01 | L666 · L667 | 401 (không key) vẫn có X-RateLimit-Limit/Remaining/Reset; Remaining = Limit (認証エラー) | Không |  |
| HD-02 | L666 · L667 | 403 (key read gọi POST) có X-RateLimit-*; Remaining = Limit | Không |  |
| HD-03 | L656 · L666 | GET thành công: X-RateLimit-Limit = 300 | Không |  |
| HD-04 | L657 · L666 | POST (kể cả response 422): X-RateLimit-Limit = 60 | Không |  |
| HD-05 | L668 · L651 | X-RateLimit-Reset = Unix giây (UTC) của đầu phút kế tiếp (fixed window, reset đầu mỗi phút) | Không |  |
| HD-06 | L669 | Retry-After chỉ có ở response 429 (200 / 400 / 401 / 404 / 422 không có) | Không |  |
| HD-07 | L670 · L704 | X-Request-Id có ở mọi response (200 / 401 / 404 endpoint lạ / 422) và trùng body request_id | Không |  |
| HD-08 | L704 · L695 | request_id dạng req_YYYYMMDD_xxxxxxxx (8 hex), YYYYMMDD = ngày JST; ví dụ L695 'req_20260730_001' không đúng format này | Không | JI-4 |
| HD-09 | L703 · L733 | Response lỗi chỉ gồm success=false, request_id, error{code, message} (không có data) | Không |  |
| HD-10 | L706 · L642 · L1304 | pagination chỉ có ở /tags, /friend-info-fields, /scenarios, /templates, /conversations; không có ở /friends, /friends/detail, /handling-statuses, /conversations/detail | Không |  |
| HD-11 | L733 | error.message của lỗi do API sinh ra là tiếng Anh (chỉ lỗi từ 配信システム mới có thể là tiếng Nhật) | Không |  |

### RQ — §2.1 ベースURL · §2.3 リクエスト形式 · path / method sai (§2.8)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| RQ-01 | L592 · L596 | (JV-6) Base https://api.lmes.jp + mọi endpoint dưới /v1: /v1/tags → 200; /tags (thiếu /v1) và /v1/v1/tags (ghép base VN + path JP) không phải endpoint | Không | JV-6 |
| RQ-02 | L596 | Path phân biệt hoa/thường: GET /v1/Tags → 404 not_found 'Endpoint not found: GET /v1/Tags' | Không |  |
| RQ-03 | L596 | /do_action dùng gạch dưới: POST /v1/do-action → 404 'Endpoint not found: POST /v1/do-action' | Không |  |
| RQ-04 | L596 | Path khác dùng gạch nối: GET /v1/friend_info_fields → 404 'Endpoint not found: GET /v1/friend_info_fields' | Không |  |
| RQ-05 | L596 | GET /v1/handling_statuses → 404 'Endpoint not found: GET /v1/handling_statuses' | Không |  |
| RQ-06 | L741 | Sai method: POST /v1/tags (có Content-Type) → 404 'Endpoint not found: POST /v1/tags' | Không |  |
| RQ-07 | L741 | Sai method: GET /v1/do_action → 404 'Endpoint not found: GET /v1/do_action' | Không |  |
| RQ-08 | L741 | Path không tồn tại: GET /v1/unknown → 404 'Endpoint not found: GET /v1/unknown' | Không |  |
| RQ-09 | L741 · L608 · L657 | (JV-10) DELETE /v1/tags KHÔNG Content-Type → 404 'Endpoint not found: DELETE /v1/tags' (L741: lỗi Content-Type chỉ cho POST; F-14 ngày 22/11 trả 400) | Không | JV-10 |
| RQ-10 | L741 · L657 | (JV-10) PUT /v1/do_action (có Content-Type) → 404 'Endpoint not found: PUT /v1/do_action' | Không | JV-10 |
| RQ-11 | L741 | (JV-10) PATCH /v1/do_action KHÔNG Content-Type → 404 Endpoint not found (sai method) | Không | JV-10 |
| RQ-12 | L741 · L619 · L732 | POST thiếu Content-Type → 400 invalid_request 'Content-Type must be application/json' | Không |  |
| RQ-13 | L741 · L619 | POST Content-Type text/plain → 400 'Content-Type must be application/json' | Không |  |
| RQ-14 | L619 | (thăm dò) Content-Type 'application/json; charset=utf-8' được nhận (đi tới bước validate → 422 actions) | Không |  |
| RQ-15 | L718 · L741 · L732 | JSON bị cắt giữa chừng → luôn 400 invalid_request 'Request body is invalid (malformed JSON or wrong field type).' dạng JSON (lặp 5 lần; F-07 ngày 22/11 ~50% trả 500 HTML) | Không |  |
| RQ-16 | L741 | JSON sai cú pháp khác ('{bad json}') → 400 'Request body is invalid (malformed JSON or wrong field type).' | Không |  |
| RQ-17 | L741 · L732 | Sai kiểu field (tag_ids là chuỗi) → 400 'Request body is invalid (malformed JSON or wrong field type).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| RQ-18 | L741 | Sai kiểu field (lmessage_friend_ids là chuỗi) → 400 'Request body is invalid …' | Không |  |
| RQ-19 | L741 | (thăm dò) Body là mảng JSON / rỗng → 400 'Request body is invalid …' | Không |  |
| RQ-20 | L623 · L1980 | Viết sai tên field bắt buộc (lmessage_friend_id thiếu 's') → lỗi '… is required': 400 'lmessage_friend_ids is required.' | Không |  |
| RQ-21 | L623 · L1415 | Viết sai tên field bắt buộc ở push ('friendId') → 400 'friend_id is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| RQ-22 | L624 | (thăm dò) URL ~9 KB (docs: URL nên < 8 KB) → ghi nhận response (F-15 ngày 22/11: 414 HTML Apache) | Không |  |
| RQ-23 | L596 · L741 | (thăm dò) version không tồn tại /v2/tags → ghi nhận message (JP không có dòng lỗi riêng) | Không |  |
| RQ-U01 | L590 · L592 | Docs JP chỉ có môi trường Production (không có Staging như hợp đồng 1.2.0 / docs VN) | — (UNVERIFIABLE: Bộ test chỉ chạy prd theo phạm vi được giao · Cách verify: Gọi https://api-stg.lmes.jp/v1/tags bằng key staging (nếu staging mở cho khách)) | JS-23 |

### PG — §2.4 ページング (6 endpoint danh sách + /handling-statuses + /conversations/detail)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| PG-FR-01 | L637 · L638 · L642 · L643 · L776 · L777 | /friends mặc định page=1, limit=100: ≤100 phần tử; data.total_pages = ceil(total_items/100) | Không |  |
| PG-FR-02 | L637 | /friends page=0 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-FR-03 | L637 | /friends page=-1 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-FR-04 | L637 | /friends page vượt tổng số trang → 200 + mảng rỗng | Không |  |
| PG-FR-05 | L637 · L741 · L732 | /friends page=abc → 400 invalid_request 'Parameter 'page' has an invalid format (expected a numeric value).' | Không |  |
| PG-FR-06 | L741 · L732 | /friends page=1.5 (không phải số nguyên — 整数でない) → 400 'Parameter 'page' has an invalid format …' | Không |  |
| PG-FR-07 | L741 · L732 | /friends limit=abc → 400 'Parameter 'limit' has an invalid format (expected a numeric value).' (message suy theo mẫu của page) | Không |  |
| PG-FR-08 | L638 · L741 | /friends limit=0 → 400 'limit must be a positive integer (1..500), got: 0' | Không |  |
| PG-FR-09 | L638 · L741 | /friends limit=-5 → 400 'limit must be a positive integer (1..500), got: -5' | Không |  |
| PG-FR-10 | L638 · L797 · L1024 | /friends limit=501 → kẹp về 500 + data.warnings = ["limit_clamped"] | Không |  |
| PG-FR-11 | L797 · L1024 | /friends limit=500 (không vượt) → KHÔNG có data.warnings | Không |  |
| PG-FR-12 | L642 · L643 | /friends limit=3: total_pages = ceil(total_items/3), has_next đúng, trang 1 và trang 2 không trùng phần tử | Không |  |
| PG-TG-01 | L637 · L638 · L642 · L643 · L1009 · L1010 | /tags mặc định page=1, limit=100: ≤100 phần tử; pagination page=1 limit=100, total_pages=ceil(total_items/limit), has_next đúng | Không |  |
| PG-TG-02 | L637 | /tags page=0 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-TG-03 | L637 | /tags page=-1 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-TG-04 | L637 | /tags page vượt tổng số trang → 200 + mảng rỗng, has_next=false | Không |  |
| PG-TG-05 | L637 · L741 · L732 | /tags page=abc → 400 invalid_request 'Parameter 'page' has an invalid format (expected a numeric value).' | Không |  |
| PG-TG-06 | L741 · L732 | /tags page=1.5 (không phải số nguyên — 整数でない) → 400 'Parameter 'page' has an invalid format …' | Không |  |
| PG-TG-07 | L741 · L732 | /tags limit=abc → 400 'Parameter 'limit' has an invalid format (expected a numeric value).' (message suy theo mẫu của page) | Không |  |
| PG-TG-08 | L638 · L741 | /tags limit=0 → 400 'limit must be a positive integer (1..500), got: 0' | Không |  |
| PG-TG-09 | L638 · L741 | /tags limit=-5 → 400 'limit must be a positive integer (1..500), got: -5' | Không |  |
| PG-TG-10 | L638 · L797 · L1024 | /tags limit=501 → kẹp về 500 + data.warnings = ["limit_clamped"] | Không |  |
| PG-TG-11 | L797 · L1024 | /tags limit=500 (không vượt) → KHÔNG có data.warnings | Không |  |
| PG-TG-12 | L642 · L643 | /tags limit=3: total_pages = ceil(total_items/3), has_next đúng, trang 1 và trang 2 không trùng phần tử | Không |  |
| PG-FF-01 | L637 · L638 · L642 · L643 · L1071 · L1072 | /friend-info-fields mặc định page=1, limit=100: ≤100 phần tử; pagination page=1 limit=100, total_pages=ceil(total_items/limit), has_next đúng | Không |  |
| PG-FF-02 | L637 | /friend-info-fields page=0 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-FF-03 | L637 | /friend-info-fields page=-1 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-FF-04 | L637 | /friend-info-fields page vượt tổng số trang → 200 + mảng rỗng, has_next=false | Không |  |
| PG-FF-05 | L637 · L741 · L732 | /friend-info-fields page=abc → 400 invalid_request 'Parameter 'page' has an invalid format (expected a numeric value).' | Không |  |
| PG-FF-06 | L741 · L732 | /friend-info-fields page=1.5 (không phải số nguyên — 整数でない) → 400 'Parameter 'page' has an invalid format …' | Không |  |
| PG-FF-07 | L741 · L732 | /friend-info-fields limit=abc → 400 'Parameter 'limit' has an invalid format (expected a numeric value).' (message suy theo mẫu của page) | Không |  |
| PG-FF-08 | L638 · L741 | /friend-info-fields limit=0 → 400 'limit must be a positive integer (1..500), got: 0' | Không |  |
| PG-FF-09 | L638 · L741 | /friend-info-fields limit=-5 → 400 'limit must be a positive integer (1..500), got: -5' | Không |  |
| PG-FF-10 | L638 · L797 · L1024 | /friend-info-fields limit=501 → kẹp về 500 + data.warnings = ["limit_clamped"] | Không |  |
| PG-FF-11 | L797 · L1024 | /friend-info-fields limit=500 (không vượt) → KHÔNG có data.warnings | Không |  |
| PG-FF-12 | L642 · L643 · L1082 | /friend-info-fields limit=3: total_pages = ceil(total_items/3), has_next đúng, trang 1 và trang 2 không trùng phần tử (F-06 22/11: limit < 9 lặp trang) | Không |  |
| PG-SC-01 | L637 · L638 · L642 · L643 · L1161 · L1162 | /scenarios mặc định page=1, limit=100: ≤100 phần tử; pagination page=1 limit=100, total_pages=ceil(total_items/limit), has_next đúng | Không |  |
| PG-SC-02 | L637 | /scenarios page=0 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-SC-03 | L637 | /scenarios page=-1 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-SC-04 | L637 | /scenarios page vượt tổng số trang → 200 + mảng rỗng, has_next=false | Không |  |
| PG-SC-05 | L637 · L741 · L732 | /scenarios page=abc → 400 invalid_request 'Parameter 'page' has an invalid format (expected a numeric value).' | Không |  |
| PG-SC-06 | L741 · L732 | /scenarios page=1.5 (không phải số nguyên — 整数でない) → 400 'Parameter 'page' has an invalid format …' | Không |  |
| PG-SC-07 | L741 · L732 | /scenarios limit=abc → 400 'Parameter 'limit' has an invalid format (expected a numeric value).' (message suy theo mẫu của page) | Không |  |
| PG-SC-08 | L638 · L741 | /scenarios limit=0 → 400 'limit must be a positive integer (1..500), got: 0' | Không |  |
| PG-SC-09 | L638 · L741 | /scenarios limit=-5 → 400 'limit must be a positive integer (1..500), got: -5' | Không |  |
| PG-SC-10 | L638 · L797 · L1024 | /scenarios limit=501 → kẹp về 500 + data.warnings = ["limit_clamped"] | Không |  |
| PG-SC-11 | L797 · L1024 | /scenarios limit=500 (không vượt) → KHÔNG có data.warnings | Không |  |
| PG-SC-12 | L642 · L643 | /scenarios limit=3: total_pages = ceil(total_items/3), has_next đúng, trang 1 và trang 2 không trùng phần tử | Không |  |
| PG-TP-01 | L637 · L638 · L642 · L643 · L1230 · L1231 | /templates mặc định page=1, limit=100: ≤100 phần tử; pagination page=1 limit=100, total_pages=ceil(total_items/limit), has_next đúng | Không |  |
| PG-TP-02 | L637 | /templates page=0 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-TP-03 | L637 | /templates page=-1 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-TP-04 | L637 | /templates page vượt tổng số trang → 200 + mảng rỗng, has_next=false | Không |  |
| PG-TP-05 | L637 · L741 · L732 | /templates page=abc → 400 invalid_request 'Parameter 'page' has an invalid format (expected a numeric value).' | Không |  |
| PG-TP-06 | L741 · L732 | /templates page=1.5 (không phải số nguyên — 整数でない) → 400 'Parameter 'page' has an invalid format …' | Không |  |
| PG-TP-07 | L741 · L732 | /templates limit=abc → 400 'Parameter 'limit' has an invalid format (expected a numeric value).' (message suy theo mẫu của page) | Không |  |
| PG-TP-08 | L638 · L741 | /templates limit=0 → 400 'limit must be a positive integer (1..500), got: 0' | Không |  |
| PG-TP-09 | L638 · L741 | /templates limit=-5 → 400 'limit must be a positive integer (1..500), got: -5' | Không |  |
| PG-TP-10 | L638 · L797 · L1024 | /templates limit=501 → kẹp về 500 + data.warnings = ["limit_clamped"] | Không |  |
| PG-TP-11 | L797 · L1024 | /templates limit=500 (không vượt) → KHÔNG có data.warnings | Không |  |
| PG-TP-12 | L642 · L643 | /templates limit=3: total_pages = ceil(total_items/3), has_next đúng, trang 1 và trang 2 không trùng phần tử | Không |  |
| PG-CV-01 | L637 · L638 · L642 · L643 · L1598 · L1599 | /conversations mặc định page=1, limit=100: ≤100 phần tử; pagination page=1 limit=100, total_pages=ceil(total_items/limit), has_next đúng | Không |  |
| PG-CV-02 | L637 | /conversations page=0 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-CV-03 | L637 | /conversations page=-1 → xử lý như page 1 (0以下の値は1) | Không |  |
| PG-CV-04 | L637 | /conversations page vượt tổng số trang → 200 + mảng rỗng, has_next=false | Không |  |
| PG-CV-05 | L637 · L741 · L732 | /conversations page=abc → 400 invalid_request 'Parameter 'page' has an invalid format (expected a numeric value).' | Không |  |
| PG-CV-06 | L741 · L732 | /conversations page=1.5 (không phải số nguyên — 整数でない) → 400 'Parameter 'page' has an invalid format …' | Không |  |
| PG-CV-07 | L741 · L732 | /conversations limit=abc → 400 'Parameter 'limit' has an invalid format (expected a numeric value).' (message suy theo mẫu của page) | Không |  |
| PG-CV-08 | L638 · L741 | /conversations limit=0 → 400 'limit must be a positive integer (1..500), got: 0' | Không |  |
| PG-CV-09 | L638 · L741 | /conversations limit=-5 → 400 'limit must be a positive integer (1..500), got: -5' | Không |  |
| PG-CV-10 | L638 · L797 · L1024 | /conversations limit=501 → kẹp về 500 + data.warnings = ["limit_clamped"] | Không |  |
| PG-CV-11 | L797 · L1024 | /conversations limit=500 (không vượt) → KHÔNG có data.warnings | Không |  |
| PG-CV-12 | L642 · L643 | /conversations limit=3: total_pages = ceil(total_items/3), has_next đúng, trang 1 và trang 2 không trùng phần tử | Không |  |
| PG-FF-13 | L1082 · L642 · L2366 | /friend-info-fields limit=2 duyệt trang 1–5: 10 field khác nhau, gồm đủ built-in -1,-2,-3,-4,-6,-7,-8,-9 theo thứ tự (F-06 ngày 22/11: lặp trang, mất built-in) | Không |  |
| PG-HS-01 | L1292 ↔ L741 | (JI-2) /handling-statuses?page=abc: L1292 nói page/limit bị bỏ qua → 200; L741 nói page không phải số → 400. Verdict tính theo L1292 | Không | JI-2 |
| PG-HS-02 | L1292 · L1304 | /handling-statuses?page=2&limit=1 → tham số bị bỏ qua: cùng danh sách, không có pagination | Không |  |
| PG-CVD-01 | L642 · L1699 | /conversations/detail không phân trang: page=2&limit=1 bị bỏ qua, không có pagination | Không |  |
| PG-ZERO-01 | L643 · L1620 | /conversations không khớp gì → total_items 0, total_pages 0 (該当がない場合は0), has_next false, conversations [] | Không |  |
| PG-ZERO-02 | L795 · L796 · L798 | /friends không khớp gì → data.total_items 0, data.total_pages 0, friend_detail [] | Không |  |
| PG-U01 | L644 | Phân trang offset: dữ liệu đổi giữa chừng có thể lặp / sót (khuyến nghị lọc trùng theo ID) | — (UNVERIFIABLE: Khuyến nghị cho client, không phải khẳng định kiểm được · Cách verify: —) |  |

### FR — §3.1 友だち一覧の取得 GET /friends (chỉ đọc)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| FR-01 | L791–L806 | friend_detail[]: mỗi phần tử đúng 8 field (added_time, friendtype, line_friend_id, lmessage_friend_id, line_name, system_name, email, phone); lmessage_friend_id integer | Không |  |
| FR-02 | L803 | line_name luôn là string; không có LINE名 thì "" (không phải null) | Không |  |
| FR-03 | L800 | friendtype ∈ {new, old} | Không |  |
| FR-04 | L799 | added_time dạng YYYY-MM-DD hoặc null | Không |  |
| FR-05 | L798 | Sắp xếp: ngày kết bạn mới nhất trước (added_time không tăng) | Không |  |
| FR-06 | L798 | /friends gồm cả friend chặn LINE OA (blocked), bị LME chặn (block), hội thoại ẩn (hidden) — đối chiếu block_status / display_status của /conversations/detail | Không |  |
| FR-07 | L795 · L796 | data.total_items = tổng friend khớp; data.total_pages = ceil(total_items/limit) | Không |  |
| FR-08 | L778 | line_names tìm gần đúng (部分一致) theo LINE名: chuỗi con của tên friend 59907930 → có 59907930; mọi kết quả đều chứa chuỗi đó ở LINE名 hoặc システム表示名 | Không |  |
| FR-09 | L778 | line_names không phân biệt hoa/thường (大文字・小文字を区別しません) | Không |  |
| FR-10 | L778 · L804 | line_names khớp cả システム表示名 (system_name) | Không |  |
| FR-11 | L778 · L786 | line_names nhiều giá trị (CSV) → OR | Không |  |
| FR-12 | L778 | line_names: ký tự '%' hiểu theo nghĩa đen (文字どおり), không phải wildcard | Không |  |
| FR-13 | L778 | line_names: ký tự '_' hiểu theo nghĩa đen (文字どおり), không phải wildcard | Không |  |
| FR-14 | L779 | tag_ids lọc friend có tag (so với tags[] của /friends/detail) | Không |  |
| FR-15 | L779 · L786 | tag_ids CSV nhiều tag → OR (hợp 2 tập) | Không |  |
| FR-16 | L786 | (chỉ JP nói) lặp tham số tag_ids=a&tag_ids=b → OR, giống CSV | Không |  |
| FR-17 | L779 · L811 | tag_ids không tồn tại → 404 'tag_ids not found: [<id>]. Use GET /v1/tags to list available tags.' | Không |  |
| FR-18 | L779 | Mọi tag_ids phải tồn tại: 1 tag fixture hợp lệ + 1 ID lạ → 404 (chỉ nêu ID lạ) | Không |  |
| FR-19 | L811 | tag_ids=abc → 422 'tag_ids must contain positive integer IDs (comma-separated), got: abc' | Không |  |
| FR-20a | L811 · L779 | tag_ids=0 (không phải số nguyên dương) → 422 '… got: 0' | Không |  |
| FR-20b | L811 · L779 | tag_ids=-1 (không phải số nguyên dương) → 422 '… got: -1' | Không |  |
| FR-20c | L811 · L779 | tag_ids=1.5 (không phải số nguyên dương) → 422 '… got: 1.5' | Không |  |
| FR-21 | L779 | /friends không hỗ trợ tag_names (タグ名による絞り込みには対応していません) → tham số không lọc | Không |  |
| FR-22 | L780 | emails khớp chính xác (完全一致): email của friend 59907930 → có 59907930 | Không |  |
| FR-23 | L780 | emails 完全一致: đổi hoa/thường email → KHÔNG khớp (F-16 ngày 22/11: server không phân biệt hoa/thường) | Không |  |
| FR-24 | L780 | emails không khớp gần đúng: chỉ phần domain → không có friend 59907930 | Không |  |
| FR-25 | L780 | (thăm dò) emails có khoảng trắng 2 đầu — 完全一致 nghĩa là không khớp? | Không |  |
| FR-26 | L780 · L786 | emails nhiều giá trị (CSV) → OR | Không |  |
| FR-27 | L781 · L782 | added_date_from = added_date_to = ngày kết bạn của 59907930 → có 59907930 (指定日を含みます) | Không |  |
| FR-28 | L781 · L782 | added_date_from = ngày kết bạn + 1 → không có 59907930; added_date_to = ngày kết bạn − 1 → không có | Không |  |
| FR-29f1 | L811 · L781 · L782 | added_date_from=2026/10/12 → 422 'added_date_from must be in format YYYY-MM-DD' | Không |  |
| FR-29f2 | L811 · L781 · L782 | added_date_from=20261012 → 422 'added_date_from must be in format YYYY-MM-DD' | Không |  |
| FR-29f3 | L811 · L781 · L782 | added_date_from=2026-1-5 → 422 'added_date_from must be in format YYYY-MM-DD' | Không |  |
| FR-29f4 | L811 · L781 · L782 | added_date_from=abc → 422 'added_date_from must be in format YYYY-MM-DD' | Không |  |
| FR-29t1 | L811 · L781 · L782 | added_date_to=2026/10/12 → 422 'added_date_to must be in format YYYY-MM-DD' | Không |  |
| FR-29t2 | L811 · L781 · L782 | added_date_to=20261012 → 422 'added_date_to must be in format YYYY-MM-DD' | Không |  |
| FR-29t3 | L811 · L781 · L782 | added_date_to=2026-1-5 → 422 'added_date_to must be in format YYYY-MM-DD' | Không |  |
| FR-29t4 | L811 · L781 · L782 | added_date_to=abc → 422 'added_date_to must be in format YYYY-MM-DD' | Không |  |
| FR-30a | L622 · L811 | Ngày không tồn tại 2026-02-30 (存在しない日付) → 422 'added_date_from must be in format YYYY-MM-DD' | Không |  |
| FR-30b | L622 · L811 | Ngày không tồn tại 2025-02-29 (存在しない日付) → 422 'added_date_from must be in format YYYY-MM-DD' | Không |  |
| FR-30c | L622 · L811 | Ngày không tồn tại 2026-04-31 (存在しない日付) → 422 'added_date_from must be in format YYYY-MM-DD' | Không |  |
| FR-31 | L622 · L781 | Ngày nhuận hợp lệ 2024-02-29 → 200 | Không |  |
| FR-32 | L811 · L782 | added_date_from > added_date_to → 422 'added_date_from must be <= added_date_to' | Không |  |
| FR-33 | L786 | Filter khác nhau kết hợp AND: line_names + tag_ids (tag friend 59907930 không có) → không có 59907930; line_names + added_date_from = ngày kết bạn → có | Không |  |
| FR-34 | L623 | (thăm dò) query param lạ (foo, tag_id) bị bỏ qua — không lọc, không lỗi | Không |  |
| FR-35 | L872 ↔ L776–L782 | (JI-1) L872 bảo 'chỉ biết LINE Friend ID thì tra lmessage_friend_id qua /friends' — nhưng /friends có lọc theo line_friend_id không? Thử ?line_friend_ids=<U… của 59907930> | Không | JI-1 |
| FR-U01 | L622 · L781 | Lọc ngày theo giờ JST ở ranh giới 00:00 | — (UNVERIFIABLE: Không có friend kết bạn sát 00:00 JST · Cách verify: Friend test kết bạn 23:30–00:30 JST rồi lọc 2 ngày liền kề) |  |
| FR-U02 | L799 · L800 | added_time của friend old = ngày LME lấy về (không phải ngày kết bạn LINE OA); new/old theo thời điểm kết nối | — (UNVERIFIABLE: Chỉ kiểm được enum, không biết ngày thật · Cách verify: Đối chiếu màn 友だちリスト) |  |

### FD — §3.2 友だち詳細の取得 GET /friends/detail (chỉ đọc)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| FD-01 | L912 | Thiếu lmessage_friend_id → 400 'Missing required parameter 'lmessage_friend_id'.' | Không |  |
| FD-02 | L912 · L872 | Truyền LINE Friend ID (U…) vào lmessage_friend_id → 400 'Parameter 'lmessage_friend_id' has an invalid format (expected a numeric value).' | Không |  |
| FD-03 | L912 | lmessage_friend_id=abc → 400 invalid format | Không |  |
| FD-04 | L912 · L732 | lmessage_friend_id=1.5 (không phải số nguyên) → 400 invalid format | Không |  |
| FD-05 | L912 | Friend không tồn tại → 404 not_found 'Friend not found' | Không |  |
| FD-06 | L509 ↔ L872 · L536 | (JV-7) L509: mọi use case chỉ định friend bằng lmessage_friend_id HOẶC line_friend_id. Thử GET /friends/detail?line_friend_id=<LINE ID của 59907930> (L872: chỉ nhận lmessage_friend_id). Verdict tính theo L509 | Không | JV-7 |
| FD-07 | L872 | Email / số điện thoại không dùng làm khoá: GET /friends/detail?email=<email> → 400 Missing required parameter 'lmessage_friend_id'. | Không |  |
| FD-08 | L891–L907 | data.friend đúng 9 field (lmessage_friend_id, line_friend_id, line_name, system_name, email, phone, tags, friend_info, scenarios) | Không |  |
| FD-09 | L894 | line_name = null khi không có LINE名 (/friends trả ""); /friends/detail không bao giờ trả "" | Không |  |
| FD-10 | L895 · L896 · L897 · L804–L806 | system_name = giá trị field -1, email = -3, phone = -2 (và trùng với /friends) | Không |  |
| FD-11 | L898 · L1020 | tags[] = [{id, name}], id/name khớp /tags | Không |  |
| FD-12 | L899 · L903 | friend_info[] chỉ gồm field có giá trị: phần tử {id, type, name, value}; value null chỉ khi bản ghi rỗng hoặc POINT không parse được | Không |  |
| FD-13 | L901 · L1083 · L1084 | friend_info.type ∈ {TEXT, POINT, DATE, SELECT, IMAGE, FILE} và trùng field_type, name trùng title ở /friend-info-fields | Không |  |
| FD-14 | L903 | POINT → number (số nguyên hoặc thập phân) hoặc null | Không |  |
| FD-15 | L903 | DATE → YYYY-MM-DD (giá trị không nhận dạng được trả nguyên chuỗi) | Không |  |
| FD-16 | L903 · L1086 · L2378 | SELECT → nhãn option (string, khớp chính xác label ở /friend-info-fields); -6 → 1 trong 47 tên tỉnh (F-12 ngày 22/11: label có khoảng trắng cuối / -6 ngoài 47 tỉnh) | Không |  |
| FD-17 | L903 | (JS-19) IMAGE / FILE → URL (string) dùng được ngay; kiểm có phải URL tuyệt đối http(s)://… (F-11 ngày 22/11: có đường dẫn tương đối /ext-media-bak/…) | Không | JS-19 |
| FD-18 | L904 · L907 | scenarios[] = [{id, name, status}], status ∈ following / completed / stopped | Không |  |
| FD-19 | L870 ↔ L904 | (JV-8) L870: /friends/detail trả 「配信中のステップ配信」. Kiểm: scenarios[] chỉ có status following? (L904: 「友だちが参加したステップ配信」 → có cả completed/stopped). Verdict tính theo L870 | Không | JV-8 |
| FD-U01 | L903 | DATE dạng cũ (2002.06.21, 2026/1/5) được chuẩn hoá; POINT không parse được → null | — (UNVERIFIABLE: Phụ thuộc dữ liệu cũ trên bot (FD-15 chỉ ghi nhận giá trị hiện có) · Cách verify: Dev dựng bản ghi DATE/POINT dạng cũ rồi gọi /friends/detail) |  |

### MS — §4.1–§4.5 マスタ取得 · §8.1 標準フィールドID一覧 (chỉ đọc)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| MS-TG-01 | L1020–L1023 | tags[] = [{id, name, friend_count}] (integer / string / integer) | Không |  |
| MS-TG-02 | L1020 | Sắp theo ngày tạo mới nhất trước (ID giảm dần) | Không |  |
| MS-TG-03 | L1023 · L779 | friend_count = số friend đang gắn tag (= total_items của /friends?tag_ids=<id>) — 6 tag fixture + 3 tag khác | Không |  |
| MS-TG-04 | L1003 · L1020 | 6 tag fixture APIV1122_* còn trên bot (không bị xoá) | Không |  |
| MS-FF-01 | L1082 · L1064 | fields[]: trang 1 bắt đầu bằng field chuẩn (ID âm), sau đó field custom (ID dương), không xen kẽ | Không |  |
| MS-FF-02 | L2366–L2374 · L2378 · L1104–L1116 | Field chuẩn = đúng 9 ID -1,-2,-3,-4,-6,-7,-8,-9,-10 (không có -5); title + field_type khớp bảng §8.1 | Không |  |
| MS-FF-03 | L1086 · L2378 | -6 都道府県名: options đúng 47 phần tử, option_id 1–47 → nhãn khớp bảng §8.1 từng dòng | Không |  |
| MS-FF-04 | L1086 | options[] chỉ có giá trị khi field_type SELECT và đã có option; mọi trường hợp khác là null (SELECT chưa có option → null, không phải []) | Không |  |
| MS-FF-05 | L1083–L1085 | field_id integer; title string; field_type ∈ {TEXT, POINT, DATE, SELECT, IMAGE, FILE} | Không |  |
| MS-FF-06 | L2378 | Field chuẩn có ID chung cho mọi LOA: so field âm của bot khác (key bot khác) với bot 45545 | Không |  |
| MS-FF-07 | L1083 · L1086 | 4 field fixture còn trên bot đúng kiểu (TXT TEXT · DATE DATE · PT POINT · SEL SELECT có options) | Không |  |
| MS-SC-01 | L1174–L1179 | scenarios[] = [{scenario_id, name, followers_count, completed_count, dropped_count}] (int/string/int/int/int) | Không |  |
| MS-SC-02 | L1174 | Sắp theo ngày tạo mới nhất trước (ID giảm dần) | Không |  |
| MS-SC-03 | L1174 | 2 scenario fixture APIV1122_SC (346191) / APIV1122_SC2 (346189) còn trên bot | Không |  |
| MS-TP-01 | L1243 · L1244 · L1245 | templates[] chỉ có {template_id, name} (テンプレートの種別や内容は返しません) | Không |  |
| MS-TP-02 | L1243 · L1503 | Template con trong グループテンプレート không có trong danh sách (chỉ trả template nhóm): 16976069 / 16976073 vắng, nhóm 16976065 có | Không |  |
| MS-TP-03 | L1243 | (JS-13) Trong 1 thư mục: 並び順の降順, cùng thứ tự thì ID lớn trước → APIV1122_EMPTY (16976067, tạo sau) đứng trước APIV1122_GRP (16976065). Giả định 2 template cùng thư mục (tạo liền nhau qua MCP 22/11) | Không | JS-13 |
| MS-TP-04 | L1243 · L643 | Duyệt hết các trang: không lặp template_id; số phần tử = pagination.total_items | Không |  |
| MS-HS-01 | L1304–L1306 | data[] = [{id, name}] mảng phẳng; không có pagination | Không |  |
| MS-HS-02 | L1285 · L1601 | ID của /handling-statuses dùng được cho /conversations?handling_status_ids (3 ID đầu → 200, không 404) | Không |  |
| MS-U01 | L1020 · L1174 · L1243 | Tag / scenario đã xoá và template thuộc thư mục đã xoá không có trong danh sách | — (UNVERIFIABLE: Không có tool xoá trên prd trong phạm vi test · Cách verify: Xoá 1 tag / scenario / thư mục template test trên web rồi gọi lại API) |  |
| MS-U02 | L1243 | Template nội bộ (gắn 一斉配信) không có trong /templates; thứ tự thư mục như màn hình (フォルダ未所属が先頭) | — (UNVERIFIABLE: Không biết ID template nội bộ / thứ tự thư mục qua API · Cách verify: Lấy ID template của broadcast qua MCP rồi tìm trong /templates; đối chiếu màn テンプレート) |  |
| MS-U03 | L1003 | Màn quản trị không hiển thị tag ID | — (UNVERIFIABLE: Màn web · Cách verify: Mở màn タグ管理) |  |
| MS-U04 | L1177–L1179 | 3 số đếm = 購読中 / 読了済 / 途中で終了 của màn ステップ配信 (có realtime không) | — (UNVERIFIABLE: Cần đối chiếu màn web · Cách verify: So /scenarios với màn ステップ配信 sau test SC-*) |  |

### CV — §5.3 カンバセーション一覧の取得 GET /conversations (chỉ đọc)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| CV-01 | L1620–L1628 | conversations[]: đúng 8 field, KHÔNG có favorite (一覧のレスポンスにはブックマークの状態は含まれません) | Không |  |
| CV-02 | L1623 · L1621 | line_name luôn string ("" khi không có); lmessage_friend_id integer | Không |  |
| CV-03 | L1627 | confirm_status ∈ {read, unread} | Không |  |
| CV-04 | L1628 | handling_status = null hoặc {id, name} | Không |  |
| CV-05 | L1626 · L622 | last_message_date = null hoặc datetime dạng YYYY-MM-DDTHH:mm:ss+09:00 | Không |  |
| CV-06 | L1591 · L1620 · L1589 | Thứ tự mặc định: hội thoại ブックマーク (favorite=yes ở /conversations/detail) đứng đầu, sau đó last_message_date mới nhất trước | Không |  |
| CV-07 | L1600 · L1627 | confirm_status=0 → chỉ read (確認済み); =1 → chỉ unread; 0 ∪ 1 = danh sách mặc định | Không |  |
| CV-08 | L1635 | confirm_status=2 → 422 'confirm_status must be 0 (read) or 1 (unread), got: 2' | Không |  |
| CV-09 | L1635 | confirm_status=-1 → 422 '… got: -1' | Không |  |
| CV-10 | L1600 · L732 | (thăm dò) confirm_status=abc (không phải số; L732: tham số số không phải số → 400?) — ghi nhận | Không |  |
| CV-11 | L1601 | handling_status_ids=<id> → mọi dòng có handling_status.id = id, đủ số dòng | Không |  |
| CV-12 | L1601 | handling_status_ids CSV 2 ID → OR | Không |  |
| CV-13 | L1635 | handling_status_ids=x → 422 'handling_status_ids must contain positive integer IDs (comma-separated), got: x' | Không |  |
| CV-14 | L1635 | handling_status_ids không tồn tại → 404 'handling_status_ids not found: [<id>]. Use GET /v1/handling-statuses to list available statuses.' | Không |  |
| CV-15 | L1602 | handling_status_names khớp chính xác, không phân biệt hoa/thường → mọi trạng thái cùng tên | Không |  |
| CV-16 | L1602 | handling_status_ids + handling_status_names gộp OR | Không |  |
| CV-17 | L1635 | handling_status_names không khớp → 404 'handling_status_names not found: [フォローアップAPIVJP]. …' | Không |  |
| CV-18 | L1603 | line_names gần đúng, không phân biệt hoa/thường, khớp cả システム表示名 → có hội thoại 59907930 | Không |  |
| CV-19 | L1604 · L1606 | tag_ids 2 tag, tag_mode mặc định or → hội thoại có ít nhất 1 tag | Không |  |
| CV-20 | L1606 | tag_mode=and → hội thoại có đủ mọi tag | Không |  |
| CV-21 | L1605 | tag_names khớp chính xác, không phân biệt hoa/thường → cùng kết quả với tag_ids của tag đó | Không |  |
| CV-22 | L1604 · L1605 · L1606 | tag_ids và tag_names 統合 rồi áp tag_mode: tag_ids=a&tag_names=<tên b>&tag_mode=and → có cả a và b | Không |  |
| CV-23 | L1605 · L1635 | tag_names chỉ khớp chính xác: một phần tên tag fixture ('APIV1122') → 404 'tag_names not found: [APIV1122]. …' | Không |  |
| CV-24 | L1635 | tag_ids không tồn tại → 404 'tag_ids not found: [<id>]. …' | Không |  |
| CV-25 | L1635 | tag_mode=xor (có tag_ids) → 422 'tag_mode must be or\|and, got: xor' | Không |  |
| CV-26 | L1606 | (thăm dò) tag_mode=xor KHÔNG kèm tag_ids/tag_names — L1606 nói tag_mode chỉ có tác dụng khi có tag | Không |  |
| CV-27 | L1635 | display_status=show → 422 'display_status must be display\|hidden\|all, got: show' | Không |  |
| CV-28 | L1607 | display_status: mặc định = display; hidden ∩ display = ∅; all = display ∪ hidden | Không |  |
| CV-29 | L1589 ↔ L1607 | (JV-103 · JS-18) L1589: 「display_status=all で非表示やブロックの友だちも取得対象に含められます」 → danh sách mặc định KHÔNG có hội thoại block_status blocked/block. Kiểm bằng block_status ở /conversations/detail | Không | JV-103 · JS-18 |
| CV-30 | L1591 · L1621 | (JS-3) /conversations chỉ là hội thoại 1:1 với friend; lmessage_friend_id của mọi dòng dùng được cho /friends/detail (không 404) | Không | JS-3 |
| CV-31 | L1607 · L1729 | display_status ở danh sách khớp data.display_status của /conversations/detail | Không |  |
| CV-32 | L1611 | Filter khác nhau kết hợp AND: confirm_status=<trạng thái hiện tại của 59907930> + line_names → có; confirm_status ngược lại → không | Không |  |
| CV-33 | L1611 | (thăm dò) lặp tham số tag_ids=a&tag_ids=b ở /conversations (L1611 không nhắc lặp tham số, khác L786 của /friends) | Không |  |
| CV-U01 | L1589 · L1626 | last_message_date cập nhật khi staff trả lời tay; KHÔNG cập nhật khi 一斉配信 | — (UNVERIFIABLE: Cần thao tác trên màn web (trả lời tay / tạo broadcast) · Cách verify: Trả lời tay friend 59907930 trên web, đọc lại /conversations; gửi 一斉配信 test rồi đọc lại) | JV-102 |

### CVD — §5.4 直近メッセージの取得 GET /conversations/detail (chỉ đọc)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| CVD-01 | L1736 | Thiếu lmessage_friend_id → 400 'Missing required parameter 'lmessage_friend_id'.' | Không |  |
| CVD-02 | L1736 | lmessage_friend_id=abc → 400 'Parameter 'lmessage_friend_id' has an invalid format (expected a numeric value).' | Không |  |
| CVD-03 | L1736 | Friend không tồn tại → 404 'Conversation not found' | Không |  |
| CVD-04 | L1722–L1731 | data = {lmessage_friend_id, messages, handling_status, display_status (display\|hidden), block_status (normal\|blocked\|block), favorite (yes\|no)} | Không |  |
| CVD-05 | L1699 · L1723 | messages ≤ 100, mới nhất trước (messages[0] mới nhất, delivery_date không tăng) | Không |  |
| CVD-06 | L1724–L1726 · L622 | message = {delivery_date (+09:00), sender (friend \| LINE_OA), message_type, data} | Không |  |
| CVD-07 | L1726 | message_type thuộc danh sách 21 giá trị (今後追加される場合があります) | Không |  |
| CVD-08 | L1727 · L1737–L1763 | data đúng dạng theo message_type (string / array [{type,content}] / object có key cố định / null cho log hệ thống) | Không |  |
| CVD-09 | L1764–L1774 | Phần tử {type, content} của template/broadcast/scenario/event/action đúng dạng (text/image/video string · audio {file_name,file_size,url} · sticker · location · buttons panel/quick reply · introduction) | Không |  |
| CVD-10 | L1690 ↔ L1778 | (JV-104) L1690: 「URLで返す添付データには、ドメインからファイル名までを含む完全なURLが返ります」 → mọi URL media là tuyệt đối. Verdict tính theo L1690 | Không | JV-104 |
| CVD-11 | L1778 | URL tương đối (nếu có) bắt đầu bằng /msg_template/… (F-13 ngày 22/11: gặp /ext-media-step/…, /ext-media/…) | Không |  |
| CVD-12 | L1778 | (thăm dò) Host của URL tuyệt đối (docs: chủ yếu https://p.lmes.jp, dữ liệu cũ có thể host khác) | Không |  |
| CVD-13 | L1779 | (JS-17) Dòng log hệ thống (text, LINE_OA): data = null hoặc 1 trong 4 chuỗi cố định; không có chuỗi log khác như 「ブロックされました」 | Không | JS-17 |
| CVD-14 | L1700 · L2399 | Bot gói trả phí: chỉ trả message trong 365 ngày gần nhất (L Messageの契約プラン) | Không |  |
| CVD-15 | L1750 | (JJ-103) message_type scenario (開始の記録) có data = [{scenario_name, start_day, start_time}] — L1750 | Không | JJ-103 |
| CVD-16 | L1727 · L1764 ↔ L1750 | (JJ-103) L1727/L1764: 「array [{type, content}]：…scenario」 — mọi phần tử của message scenario là {type, content}. Verdict tính theo L1727/L1764 | Không | JJ-103 |
| CVD-17 | L1752 ↔ L1763 | (JJ-104 · thăm dò) message_type unknown có xuất hiện không (L1763: gồm tin action khi trả lời form; L1752 xếp chính tin đó vào action) | Không | JJ-104 |
| CVD-18 | L1737–L1763 | sender theo bảng: file / location chỉ từ friend; pdf / template / broadcast / scenario / event / remind / action / booking chỉ từ LINE_OA | Không |  |
| CVD-U01 | L1700 | Gói free: chỉ trả 180 ngày gần nhất | — (UNVERIFIABLE: Bot 45545 là bot trả phí · Cách verify: Bot gói free có message > 180 ngày) |  |
| CVD-U02 | L1736 | Friend chưa có hội thoại → 404 'Conversation not found' | — (UNVERIFIABLE: Mọi friend của bot đều có hội thoại · Cách verify: Friend mới kết bạn chưa có message) |  |
| CVD-U03 | L1690 | Message trước khi bật API và message staff gửi từ PC/iPhone đều nằm trong 100 tin | — (UNVERIFIABLE: Cần biết thời điểm bật API / thiết bị gửi · Cách verify: Gửi tin từ app LME iPhone rồi đọc lại) |  |

### PV — §5.1 メッセージ送信 — lỗi request / message object (luôn kèm phần tử chặn DNS ở cuối → không gửi tin)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| PV-00 | L1366 · L1409 | (chốt chặn an toàn — VN L987, JP không nói) Push có lỗi ở phần tử sau thì không gửi phần tử nào: [text <mark>, phần tử chặn] → 422 messages[1], text không xuất hiện trong lịch sử | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-01 | L1415 | friend_id thiếu → 400 'friend_id is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-02 | L1415 | id_type sai giá trị → 422 'id_type must be one of lmessage_friend_id\|line_friend_id, got: line_user_id' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-03 | L1391 · L1415 | id_type phân biệt hoa/thường (大文字・小文字を区別します): 'LINE_FRIEND_ID' → 422 '… got: LINE_FRIEND_ID' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-04 | L1415 · L732 | friend_id dạng U… nhưng không có id_type=line_friend_id → 422 'friend_id must be a numeric lmessage_friend_id.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-05 | L1415 | friend không tồn tại → 404 'friend not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-06 | L1415 | line_friend_id không tồn tại → 404 'friend not found, line_friend_id: <U…>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-07 | L1415 | messages thiếu → 400 'messages is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-08 | L1415 | messages = [] → 422 'messages must be a non-empty array.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-09 | L1415 · L1373 · L2392 | 6 message object → 422 'messages exceeds max 5 per request.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-10 | L1415 | Phần tử null → 400 'messages[0].type is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-11 | L1415 | Thiếu type → 400 'messages[0].type is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-12 | L1415 · L1366 | type không hỗ trợ (sticker) → 422 'messages[0].type must be one of text\|image\|video\|audio, got: sticker' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-13 | L1416 · L1394 | text thiếu → 422 'messages[0] text requires non-blank text.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-14 | L1416 · L1394 | text rỗng → 422 'messages[0] text requires non-blank text.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-15 | L1416 · L1394 | text chỉ khoảng trắng (空白のみは不可) → 422 'messages[0] text requires non-blank text.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-16 | L1416 · L1374 · L2393 | text 5.001 ký tự → 422 'messages[0] text exceeds 5000 chars.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-17 | L1394 | Đếm theo UTF-16: 4.999 'a' + 1 emoji (2 code unit) = 5.001 → 422 'messages[0] text exceeds 5000 chars.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-18 | L1384 · L1394 | Giới hạn 5.000 tính TRƯỚC khi thay token: 4.995 'a' + '{name}' (= 5.001) → 422 'messages[0] text exceeds 5000 chars.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-19 | L1416 · L623 | text kèm preview_url → 422 'messages[0] preview_url is only allowed for image/video messages.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-20 | L1416 · L623 | audio kèm preview_url → 422 'messages[0] preview_url is only allowed for image/video messages.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-21 | L1416 · L1397 | audio thiếu duration → 422 'messages[0] audio requires duration (milliseconds).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-22 | L1416 · L1397 | duration = 0 → 422 'messages[0] duration must be a positive integer (milliseconds).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-23 | L1416 · L1397 | duration = -1 → 422 'messages[0] duration must be a positive integer (milliseconds).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-24 | L1397 · L732 | duration = 1.5 (không phải số nguyên; 正の整数) → 422 'messages[0] duration must be a positive integer (milliseconds).' (F-17 ngày 22/11: được chấp nhận) | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-25 | L1397 · L741 | (thăm dò) duration = "60000" (chuỗi) — JP: integer; sai kiểu field → 400 'Request body is invalid…'? | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-26 | L1416 · L1395 | image url ftp:// → 422 'messages[0] image requires a valid http(s) url.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-27 | L1416 · L732 | image thiếu url → 422 'messages[0] image requires a valid http(s) url.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-28 | L1416 | video url ftp:// → 422 'messages[0] video requires a valid http(s) url.' (mẫu message của image áp cho video) | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-29 | L1416 · L1375 · L2394 | url 2.001 ký tự → 422 'messages[0] url exceeds 2000 chars.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-30 | L1416 | url không có host ('https://') → 422 'messages[0] media url is not a valid URL.' / '… has no host.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-31 | L1416 | url sai định dạng (có khoảng trắng) → 422 'messages[0] media url is not a valid URL.' / '… has no host.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-32 | L1416 | Host không phân giải DNS → 422 'messages[0] media url host cannot be resolved: cdn.example.invalid' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-33a | L1416 | Địa chỉ không công khai http://localhost/a.jpg → 422 'messages[0] media url must be a public URL (internal address rejected).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-33b | L1416 | Địa chỉ không công khai http://127.0.0.1/a.jpg → 422 'messages[0] media url must be a public URL (internal address rejected).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-33c | L1416 | Địa chỉ không công khai http://10.0.0.1/a.jpg → 422 'messages[0] media url must be a public URL (internal address rejected).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-33d | L1416 | Địa chỉ không công khai http://172.16.0.1/a.jpg → 422 'messages[0] media url must be a public URL (internal address rejected).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-33e | L1416 | Địa chỉ không công khai http://192.168.1.1/a.jpg → 422 'messages[0] media url must be a public URL (internal address rejected).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-33f | L1416 | Địa chỉ không công khai http://169.254.169.254/latest/meta-data/ → 422 'messages[0] media url must be a public URL (internal address rejected).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-33g | L1416 | Địa chỉ không công khai http://[::1]/a.jpg → 422 'messages[0] media url must be a public URL (internal address rejected).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-34 | L1416 | Không kết nối được trong 5 giây (httpbin /delay/10) → 422 'messages[0] media url is not reachable: …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-35 | L1416 | HTTP 404 → 422 'messages[0] media url returned HTTP 404.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-36 | L1416 | Storage từ chối HEAD (405) → 422 'messages[0] media url returned HTTP 405.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-37 | L1416 · L1376 | Ảnh GIF → 422 nguyên văn 'messages[0] unsupported media Content-Type 'image/gif' for type=image. Allowed: [image/jpeg, image/jpg, image/png].' (F-19: server liệt kê khác thứ tự) | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-38 | L1416 · L1376 | Ảnh WebP → 422 'messages[0] unsupported media Content-Type 'image/webp' for type=image. …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-39 | L1416 · L1376 · L2395 | Ảnh > 10 MB → 422 'messages[0] image exceeds max size 10MB (Content-Length=<n>).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-40 | L1366 · L1378 | video với URL ảnh JPEG (chỉ MP4) → 422 'messages[0] unsupported media Content-Type 'image/jpeg' for type=video. …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-41 | L1379 | audio với URL ảnh JPEG (chỉ M4A/MP3) → 422 'messages[0] unsupported media Content-Type 'image/jpeg' for type=audio. …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-42 | L1416 · L1375 · L1396 | preview_url http:// → 422 'messages[0] preview_url must be a valid https url.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-43 | L1416 | preview_url 2.001 ký tự → 422 'messages[0] preview_url exceeds 2000 chars.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-44 | L1416 · L1396 | preview_url trả 302 (redirect không được phép) → 422 'messages[0] preview_url returned HTTP 302 (redirects are not allowed for preview_url).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-45 | L1416 | preview_url WebP → 422 'messages[0] preview_url must be JPEG/PNG, got Content-Type 'image/webp'.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-46 | L1416 · L1377 | preview_url > 1 MB → 422 'messages[0] preview_url exceeds max size 1MB (Content-Length=<n>).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-47 | L1416 | preview_url trả 404 (ステータスが300以上) → 422 'messages[0] preview_url returned HTTP 404…' | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-48 | L1416 | (thăm dò) preview_url host không phân giải → 422 (message không có trong bảng JP) | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-49 | L1416 | (thăm dò) preview_url địa chỉ nội bộ → 422 (message không có trong bảng JP) | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-01 | L1375 · L1395 ↔ L2394 | (JI-3) url http:// được bước kiểm tra chấp nhận (APIの検証では http:// も受け付けます) — §8.2 L2394 lại ghi 「HTTPS（TLS 1.2以上）」 | Chỉ khi server lệch docs (có chốt chặn) | JI-3 |
| PA-02 | L1416 | (F-09) url redirect sang host khác được theo (リダイレクトは追従): httpbin → p.lmes.jp | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-03 | L1416 | url redirect cùng host được theo: httpbin → httpbin/image/jpeg | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-04 | L1379 · L1395 · L2396 | (JS-8) audio MP3 được nhận (M4A／MP3) | Chỉ khi server lệch docs (có chốt chặn) | JS-8 |
| PA-05 | L1379 · L1395 | audio M4A + duration được nhận | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-06 | L1378 · L1396 | video MP4 + preview_url JPEG được nhận | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-07 | L1396 | image không preview_url được nhận (dùng url làm preview) | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-08 | L623 · L1397 | image kèm duration: duration bị bỏ qua, không lỗi | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-09 | L1374 · L1394 | text đúng 5.000 ký tự được nhận | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-10 | L1384 · L1394 | text 4.994 'a' + '{name}' (= 5.000 trước khi thay) được nhận | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-11 | L1393 | type không phân biệt hoa/thường ('TEXT', 'Image') | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-12 | L1390 | friend_id dạng chuỗi số "59907930" được nhận | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-13 | L1390 · L1391 · L1497 · L537 | (JV-7) friend_id = LINE ID (U…) + id_type=line_friend_id được nhận ở /messages/push | Chỉ khi server lệch docs (có chốt chặn) | JV-7 |
| PA-14 | L623 | Field không định nghĩa (top-level 'foo', trong phần tử 'bar') bị bỏ qua | Chỉ khi server lệch docs (có chốt chặn) |  |
| PA-15 | L1391 | id_type=lmessage_friend_id tường minh được nhận | Chỉ khi server lệch docs (có chốt chặn) |  |
| PV-U01 | L1378 · L1379 · L2396 | video / audio tối đa 200 MB | — (UNVERIFIABLE: Không có file công khai > 200 MB đúng định dạng · Cách verify: Tự host file MP4 / M4A 201 MB) |  |
| PV-U02 | L1416 | url không có Content-Length → GET đếm byte; presigned URL S3 (HEAD 403) → 422 HTTP 403 | — (UNVERIFIABLE: Không có host phù hợp · Cách verify: Tự dựng host không trả Content-Length / presigned S3) |  |
| PV-U03 | L1416 | preview_url không có Content-Type → xét đuôi .jpg/.jpeg/.png | — (UNVERIFIABLE: Không có host phù hợp · Cách verify: Tự dựng host) |  |
| PV-U04 | L1362 · L1375 | Phía LINE: hiển thị tên/icon LINE OA (không 送信者プロフィール); http:// / preview > 1 MB có thể không hiển thị | — (UNVERIFIABLE: Cần xem trên app LINE · Cách verify: Xem tin đã gửi trên LINE của friend 59907930) |  |
| PV-U05 | L1415 · L721 · L1535 | 403 quota_exceeded '月1000通の配信上限が超えました。' / 'LINEプランの配信上限に達しました。' | — (UNVERIFIABLE: Không làm hết hạn mức trên prd · Cách verify: Bot gói free đã dùng 1.000 tin / LINE OA hết hạn mức) | JV-9 · JS-14 · JS-15 |
| PV-U06 | L1415 · L1535 | 422 'Bot plan expired (over 7 days). Sending is disabled.' | — (UNVERIFIABLE: Không có bot hết hạn > 7 ngày · Cách verify: Bot test hết hạn hợp đồng > 7 ngày) |  |
| PV-U07 | L1415 · L1535 | 422 do 配信システム từ chối (error.message = nội dung hệ thống gửi) | — (UNVERIFIABLE: Không biết input kích hoạt · Cách verify: Hỏi Dev điều kiện) |  |
| PV-U08 | L1415 · L1535 · L1947 | Friend đã chặn LINE OA (block_status=blocked) → 422 'ブロックしていますので送信できません。' | — (UNVERIFIABLE: Chỉ được gửi tới friend 59907930 (không chặn OA) · Cách verify: Friend test tự chặn LINE OA rồi gọi push) |  |

### TV — §5.2 テンプレートメッセージの送信 — lỗi (luôn kèm template chặn ID giả ở cuối → không gửi)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| TV-00 | L1517 · L1529 | (chốt chặn an toàn — VN L1095, JP chỉ nói cho edited_content) Có template lỗi thì không gửi template nào: [template text, template ID giả] → 404 templates[1], không có tin mới | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-01 | L1535 · L1415 | friend_id thiếu → 400 'friend_id is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-02 | L1535 · L1415 | friend không tồn tại → 404 'friend not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-03 | L1535 · L1514 | id_type sai → 422 'id_type must be one of lmessage_friend_id\|line_friend_id, got: line_user_id' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-04 | L1535 | templates thiếu → 400 'templates is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-05 | L1535 | templates = [] → 422 'templates must be a non-empty array.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-06 | L1515 · L1535 · L2397 | 6 template → 422 'templates exceeds max 5 per request.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-07 | L1535 | Phần tử {} (thiếu template_id) → 400 'templates[0].template_id is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-08 | L1535 | (thăm dò) phần tử null → 400 'templates[0].template_id is required.' (JP không nêu riêng) | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-09 | L1535 | template_id không tồn tại → 404 'templates[0] template_id not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-10 | L1535 · L1243 | template con trong グループテンプレート → 404 'templates[0] template_id not found: 16976069' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-11 | L1517 · L1535 | edited_content cho template ảnh → 422 'templates[0] edited_content is only allowed for text templates, template 16323723 has type: …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-12 | L1517 · L1535 | edited_content cho template nhóm → 422 '… template 16976065 has type: …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-13 | L1535 | Template nhóm không có template con gửi được → 422 'templates[0] template 16976067 has no sendable message.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-14 | L1517 | edited_content cho template không phải text → 422 và 「何も送信されません」: [template text, nhóm + edited_content] → 422 templates[1], template text không được gửi | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-15 | L1516 | (thăm dò) template_id dạng chuỗi 'abc' — JP: integer | Chỉ khi server lệch docs (có chốt chặn) |  |
| TA-01 | L1517 | edited_content > 5.000 ký tự KHÔNG bị API kiểm độ dài (APIでは長さを検証しない) | Chỉ khi server lệch docs (có chốt chặn) |  |
| TA-02 | L1517 | edited_content = "" được nhận (空文字列の場合は置き換えません) | Chỉ khi server lệch docs (có chốt chặn) |  |
| TA-03 | L1514 · L537 | (JV-7) id_type=line_friend_id + LINE ID của 59907930 được nhận ở /messages/template | Chỉ khi server lệch docs (có chốt chặn) | JV-7 |
| TA-04 | L1503 | Template nhóm có template con gửi được → qua bước kiểm tra | Chỉ khi server lệch docs (có chốt chặn) |  |
| TA-05 | L1503 | Template ảnh (không edited_content) → qua bước kiểm tra | Chỉ khi server lệch docs (có chốt chặn) |  |
| TV-U01 | L1503 | Nút trong template giữ action đã cấu hình; bấm trên LINE chạy như gửi từ màn quản trị | — (UNVERIFIABLE: Cần bấm nút trên app LINE · Cách verify: Gửi template nút tới friend test rồi bấm) |  |
| TV-U02 | L1535 | Template đơn rỗng: không bị chặn lúc nhận request, 200 rồi lỗi gửi | — (UNVERIFIABLE: Không tạo được template đơn rỗng trong phạm vi test · Cách verify: Tạo template text rỗng trên web) |  |

### DV — §6.1 友だち一括アクション — lỗi request / từng loại action (kèm action chặn tag_ids=[] ở cuối → không thực thi)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| DV-01 | L1980 | lmessage_friend_ids thiếu → 400 'lmessage_friend_ids is required.' | Không |  |
| DV-02 | L1980 | lmessage_friend_ids = [] → 422 'lmessage_friend_ids must be a non-empty array.' | Không |  |
| DV-03 | L1953 · L1980 · L2400 | 101 friend khác nhau (59907930 + 100 ID giả) → 422 'lmessage_friend_ids exceeds max 100 per request.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-04 | L1945 · L1980 | Mọi friend đều không thuộc LOA → 404 'lmessage_friend_ids not found: [<id1>, <id2>]' | Không |  |
| DV-05 | L1980 | actions thiếu → 400 'actions is required.' | Không |  |
| DV-06 | L1980 | actions = [] → 422 'actions must be a non-empty array.' | Không |  |
| DV-07 | L1954 · L1980 · L2401 | 11 action → 422 'actions exceeds max 10 per request.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-08 | L1980 | Phần tử null → 400 'actions[0].type is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-09 | L1980 | Thiếu type → 400 'actions[0].type is required.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-10 | L1980 · L1955 | type sai 'tags' → 422 'actions[0] unknown type 'tags'. Valid: tag\|friend_info\|scenario\|handling_status\|block\|favorite\|confirm_status.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-11 | L1980 | tag thiếu action → 422 'actions[0] invalid action for type 'tag'. Allowed: add\|remove.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-12 | L1980 · L2094 | tag action 'attach' → 422 'actions[0] invalid action for type 'tag'. Allowed: add\|remove.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-T1 | L2107 · L1957 | tag thiếu tag_ids → 422 'actions[0] tag requires non-empty tag_ids.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-T2 | L2107 | tag tag_ids = [] → 422 'actions[0] tag requires non-empty tag_ids.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-T3 | L2107 | tag không tồn tại → 404 'actions[0] tag_ids not found: [<id>]' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-T4 | L1957 · L2107 · L1945 | tag_ids phải tồn tại hết: [tag fixture A, ID giả] → 404 'actions[0] tag_ids not found: [<giả>]' và tag A KHÔNG được gắn | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F01 | L2107 | friend_info thiếu field_id → 422 'actions[0] friend_info requires field_id.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F02 | L2107 | field_id không tồn tại → 404 'actions[0] friend_info field_id not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F03 | L2107 · L2378 | -5 (không có trong bảng field chuẩn) → 404 'actions[0] friend_info field_id not found: -5' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F04 | L2107 | -11 → 404 'actions[0] friend_info field_id not found: -11' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F05 | L2107 · L1960 | SELECT set bằng value → 422 'actions[0] friend_info set on SELECT field requires option_id (value is not accepted).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F06 | L2107 · L1960 | SELECT set không option_id, không value → 422 cùng message | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F07 | L2107 | option_id không thuộc field → 404 'actions[0] option_id not found in field 375325: 9' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F08 | L2107 · L1960 | -6 option_id 48 → 404 'actions[0] option_id not found in field -6: 48 … (valid: 1..47)' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F09 | L2107 · L1960 | -6 option_id 0 → 404 '… (valid: 1..47)' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F10 | L2107 · L1959 | TEXT set thiếu value → 422 'actions[0] friend_info set requires value.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F11 | L2107 | TEXT set value "" → 422 'actions[0] friend_info set requires value.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F12 | L1959 · L2107 | TEXT set value chỉ khoảng trắng (前後の空白は除去) → 422 'actions[0] friend_info set requires value.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F13 | L2107 · L1959 | DATE sai định dạng → 422 'actions[0] DATE field value must be in format YYYY-MM-DD, got: 2026/11/16' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F14 | L622 · L2107 | DATE ngày không tồn tại 2026-02-30 → 422 '… got: 2026-02-30' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F15 | L622 · L2107 | DATE 2025-02-29 (năm không nhuận) → 422 | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F16 | L622 · L2107 | DATE 2026-04-31 → 422 | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F17 | L2107 · L1959 | POINT set '1.5' (小数は不可) → 422 'actions[0] POINT field value must be an integer, got: 1.5' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F18 | L2107 | POINT set 'abc' → 422 '… must be an integer, got: abc' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F19 | L2107 · L2104 | today trên POINT → 422 'actions[0] friend_info today only applies to DATE fields, field 375323 is not a DATE field.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F20 | L2104 | today trên TEXT → 422 '… field 375319 is not a DATE field.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F21 | L2107 · L2104 | point_plus trên TEXT → 422 'actions[0] friend_info point_plus only applies to POINT fields, field 375319 is not a POINT field.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F22 | L2104 | point_replace trên DATE → 422 '… point_replace only applies to POINT fields, field 375321 …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F23 | L2104 | point_minus trên SELECT → 422 '… point_minus only applies to POINT fields, field 375325 …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F24 | L2104 | point_clear trên TEXT → 422 '… point_clear only applies to POINT fields, field 375319 …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F25 | L2107 | point_plus thiếu value → 422 'actions[0] friend_info point_plus requires value (number).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F26 | L2107 | point_plus 'ten' → 422 'actions[0] friend_info point_plus value must be an integer, got: ten' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F27 | L2107 · L1959 | point_plus '1.5' → 422 '… point_plus value must be an integer, got: 1.5' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F28 | L2107 | point_minus thiếu value → 422 'actions[0] friend_info point_minus requires value (number).' (mẫu của point_plus) | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-F29 | L2107 · L2095 | friend_info action sai 'add' → 422 'actions[0] invalid action for type 'friend_info'. Allowed: set\|clear\|today\|point_replace\|point_plus\|point_minus\|point_clear.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-S1 | L2107 · L1961 | scenario start thiếu scenario_id → 422 'actions[0] scenario start/resume requires scenario_id.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-S2 | L2107 · L1961 | scenario resume thiếu scenario_id → 422 cùng message | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-S3 | L2107 | scenario không tồn tại → 404 'actions[0] scenario_id not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-S4 | L2107 · L1962 | resume thiếu start_from → 422 'actions[0] scenario resume requires start_from (>=0).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-S5 | L2107 · L1962 | resume start_from = -1 → 422 '… requires start_from (>=0).' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-S6 | L2107 · L2096 | scenario action 'pause' → 422 'actions[0] invalid action for type 'scenario'. Allowed: start\|stop\|resume.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-H1 | L2107 · L1963 | attach thiếu handling_status_id → 422 'actions[0] handling_status attach requires handling_status_id.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-H2 | L2107 | handling_status_id không tồn tại → 404 'actions[0] handling_status_id not found: <id>' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-H3 | L2107 · L2097 | handling_status action 'set' → 422 'actions[0] invalid action for type 'handling_status'. Allowed: attach\|detach.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-B1 | L2098 · L1980 | block action sai 'delete' → 422 'actions[0] invalid action for type 'block'. …' (message chỉ suy theo mẫu, JP không liệt kê) | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-B2 | L2099 · L1980 | favorite action sai 'toggle' → 422 'actions[0] invalid action for type 'favorite'. …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-B3 | L2100 · L1980 | confirm_status action sai 'read' → 422 'actions[0] invalid action for type 'confirm_status'. …' | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-X1 | L1945 | 実行前の検証: 1 action sai thì KHÔNG action nào chạy — [favorite đảo trạng thái hiện tại, tag ID giả] → 404, favorite không đổi | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-X2 | L1945 · L1953 | (JV-4) Friend không thuộc LOA bị loại khỏi đối tượng, KHÔNG lỗi khi còn ≥1 friend hợp lệ: [59907930, ID giả] qua bước kiểm friend | Chỉ khi server lệch docs (có chốt chặn) | JV-4 |
| DV-X3 | L1961 ↔ L540 · L1175 | (JV-3 · JV-4) stop: scenario_id truyền kèm KHÔNG bị kiểm (チェックされず) — stop + scenario_id giả qua bước kiểm tra | Chỉ khi server lệch docs (có chốt chặn) | JV-3 · JV-4 |
| DV-X4 | L1961 | (JV-4) stop + scenario_id của bot khác cũng qua bước kiểm tra | Chỉ khi server lệch docs (có chốt chặn) | JV-4 |
| DV-X5 | L1963 | (JV-4 · O-16) detach: handling_status_id không cần — gửi kèm ID giả vẫn qua bước kiểm tra | Chỉ khi server lệch docs (có chốt chặn) | JV-4 |
| DV-X6 | L1955 | type không phân biệt hoa/thường ('TAG', 'Favorite') | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-X7 | L1962 | start: start_from bị bỏ qua — start + start_from=-1 vẫn qua bước kiểm tra (start では無視されます) | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-X8 | L1959 · L2104 | DATE set value có khoảng trắng 2 đầu (前後の空白は除去) qua bước kiểm tra | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-X9 | L2104 | Bảng action × field: set TEXT / set DATE / set POINT / set SELECT(option_id) / clear / today / point_* hợp lệ cùng qua kiểm tra (9 action) | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-X10 | L1956 | (thăm dò) action viết hoa 'ADD' — JP chỉ nói type không phân biệt hoa/thường | Chỉ khi server lệch docs (có chốt chặn) |  |
| DV-U01 | L1958 · L1085 · L2104 | IMAGE / FILE không cập nhật được qua /do_action | — (UNVERIFIABLE: Ràng buộc an toàn cấm gửi set/clear tới field IMAGE/FILE (22/11: clear đã xoá file thật) · Cách verify: Tạo field IMAGE/FILE test riêng (không có dữ liệu thật), set/clear trên friend test) | JS-2 |
| DV-U02 | L1086 · L1960 | SELECT chưa có option không ghi được qua API | — (UNVERIFIABLE: Field ngoài 4 fixture → không gửi · Cách verify: Tạo field SELECT test không option rồi set) |  |
| DV-U03 | L1959 | -2 携帯電話 / -3 メールアドレス nhận chuỗi bất kỳ (web kiểm định dạng) | — (UNVERIFIABLE: Cấm ghi field built-in · Cách verify: Friend test riêng, set -3='abc') | JS-20 |

### DW — §6.1 / §6.2 /do_action — ghi thật lên friend 59907930 (tag fixture, 4 field fixture, trạng thái hội thoại); không gửi tin

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| DW-00 | L703 · L705 · L1974 | POST thành công: body chỉ {success: true, request_id}, không có data | Có |  |
| DW-TG-01 | L2094 · L1974 | tag.add [A, B] → 200; /friends/detail thấy ngay A, B (タグの変更は応答前に実行されます) | Có |  |
| DW-TG-02 | L1957 | add tag đã gắn (A) + remove tag chưa gắn (D) → 200, không lỗi (付与済みの add、未付与の remove はエラーになりません) | Có |  |
| DW-TG-03 | L1945 | Thứ tự: mọi tag.add chạy trước mọi tag.remove (宣言順どおりとは限りません): [remove D, add D] với D chưa gắn → kết quả D KHÔNG gắn | Có | JS-22 |
| DW-TG-04 | L1945 | Cùng 1 tag vừa add vừa remove → trạng thái cuối là gỡ: [add C, remove C] | Có |  |
| DW-TG-05 | L1023 | friend_count của tag (/tags) tăng 1 ngay sau khi gắn cho friend 59907930 | Có |  |
| DW-TG-06 | L1945 | ID trùng trong lmessage_friend_ids xử lý 1 lần (重複したIDは1人として扱います): [59907930]×3 + point_plus 1 → chỉ +1 | Có |  |
| DW-TG-07 | L1945 · L1953 | (JV-4) Friend không thuộc LOA bị bỏ qua, friend hợp lệ vẫn chạy: ids=[59907930, ID giả] tag.add B → 200, B được gắn | Có | JV-4 |
| DW-TG-08 | L1953 · L1945 · L1980 | (O-03) 150 phần tử cùng 1 friend (= 1 người sau khi bỏ trùng) → 200; JP L1980 chỉ nói '101人以上 → 422' | Có |  |
| DW-FI-01 | L1959 · L2104 | TEXT set: value được trim 2 đầu ('  APIVJP hello  ' → 'APIVJP hello') | Có |  |
| DW-FI-02 | L1959 · L2104 | (JS-1) TEXT 500 ký tự → lưu đủ (mốc cột DB 500) | Có | JS-1 |
| DW-FI-03 | L1959 · L2104 | (JS-1) TEXT 「任意の文字列」: 501 ký tự → lưu đủ | Có | JS-1 |
| DW-FI-04 | L1959 · L2104 | (JS-1) TEXT 「任意の文字列」: 2.000 ký tự → lưu đủ | Có | JS-1 |
| DW-FI-05 | L1959 · L2104 · L622 | DATE set 2024-02-29 (ngày nhuận hợp lệ) → đọc ra '2024-02-29' | Có |  |
| DW-FI-06 | L2104 | today → ngày hôm nay theo giờ Nhật (今日の日付（日本時間）) | Có |  |
| DW-FI-07 | L2104 · L899 | clear DATE → field biến mất khỏi friend_info[] (không trả value null) | Có |  |
| DW-PT-01 | L2104 | POINT point_replace '20' → 20 | Có |  |
| DW-PT-02 | L2104 | POINT point_plus '5' → 25 | Có |  |
| DW-PT-03 | L2104 · L1959 | POINT point_minus '30' → -5 (負の値は可) | Có |  |
| DW-PT-04 | L2104 · L1959 | POINT set '-7' trên POINT → -7 | Có |  |
| DW-PT-05 | L1959 | POINT point_plus ' 3 ' (khoảng trắng 2 đầu bị bỏ) → -4 | Có |  |
| DW-PT-06 | L1947 | 再送時の注意: point_plus gửi lại (không Idempotency-Key) thì cộng lần nữa: 2 request point_plus '1' từ 0 → 2 | Có |  |
| DW-PT-07 | L2104 · L899 | point_clear → field POINT biến mất khỏi friend_info[] | Có |  |
| DW-PT-08 | L1959 | (thăm dò F-05) POINT không nêu giới hạn: point_replace '2147483647' rồi point_plus '1' → ghi nhận giá trị | Có |  |
| DW-SEL-01 | L1960 · L903 · L1086 | SELECT set option_id → /friends/detail trả NHÃN option (không phải option_id) | Có |  |
| DW-SEL-02 | L2104 · L899 | clear SELECT → field biến mất khỏi friend_info[] | Có |  |
| DW-FI-08 | L1945 | friend_info chạy theo thứ tự khai báo: [set TXT 'first', set TXT 'second'] → 'second' | Có |  |
| DW-FI-09 | L2104 · L899 | clear TEXT → field biến mất khỏi friend_info[] | Có |  |
| DW-HS-01 | L1963 · L2097 · L1628 | attach → 対応ステータス = ID đó; /conversations?handling_status_ids=<ID> có 59907930 với handling_status {id, name} | Có |  |
| DW-HS-02 | L1963 | attach thay trạng thái hiện tại (attach は現在のステータスを置き換えます) | Có |  |
| DW-HS-03 | L1963 · L1945 | (JV-4) detach: handling_status_id không cần; gửi kèm ID giả vẫn 200 và gỡ trạng thái | Có | JV-4 |
| DW-HS-04 | L1945 | handling_status chạy theo thứ tự khai báo: [attach X, attach Y] → Y | Có |  |
| DW-FAV-01 | L2105 · L1591 · L1620 | favorite.add → favorite 'yes' và hội thoại nằm trong nhóm ブックマーク ở đầu /conversations | Có |  |
| DW-FAV-02 | L2105 | favorite.remove → favorite 'no' | Có |  |
| DW-CF-01 | L2105 · L1600 | confirm_status.unconfirm → 'unread'; có trong /conversations?confirm_status=1 | Có |  |
| DW-CF-02 | L1589 | (chỉ JP) Gọi API đọc KHÔNG đổi 確認状態 / 対応ステータス: sau unconfirm, gọi /conversations/detail ×2 + /friends/detail + /conversations → vẫn unread, hs giữ nguyên | Có |  |
| DW-CF-03 | L2105 · L1600 | confirm_status.confirm → 'read'; có trong /conversations?confirm_status=0 | Có |  |
| DW-HD-01 | L2105 · L1947 · L1779 | block.hide → display_status 'hidden', tin chưa xác nhận thành 確認済み, lịch sử có 「非表示しました」 | Có |  |
| DW-HD-02 | L1607 | Hội thoại đã ẩn: có trong ?display_status=hidden, không có trong mặc định | Có |  |
| DW-HD-03 | L798 | /friends vẫn có friend 59907930 khi hội thoại bị ẩn (非表示の友だちも含まれます) | Có |  |
| DW-HD-04 | L2105 | block.show → display_status 'display', có lại trong danh sách mặc định | Có |  |
| DW-ACT-01 | L1947 | tag.add chạy 「タグ追加時のアクション」 như khi gắn trên màn quản trị: tag ACT (action fixture: gắn tag C + đổi 対応ステータス) → C được gắn / trạng thái đổi | Có |  |
| DW-ACT-02 | L1945 | Action của tag ghi đè giá trị cùng request (タグのアクションが…同じリクエストで指定した値を上書きします): [attach X, tag.add ACT] → trạng thái = trạng thái của action ACT | Có |  |
| DW-ACT-03 | L1947 | 「1度のみアクション稼働」: friend ĐANG có tag ACT → tag.add ACT lại KHÔNG chạy action (trạng thái giữ X, C không gắn lại) | Có |  |
| DW-ACT-04 | L1947 | (JS-7) API chỉ xét tag đang gắn: gỡ ACT rồi tag.add ACT qua API → action CHẠY LẠI (管理画面では再実行されません) | Có | JS-7 |
| DW-LIM-01 | L1947 | Tag 人数上限 (fixture LIM, giới hạn 1 người): friend_count=0 → gắn được cho 59907930; nếu đã đủ người khác → không gắn, không lỗi (200) | Có |  |
| DW-LIM-02 | L1947 | Friend đã có tag giới hạn không bị tính là vượt: tag.add LIM lần 2 → 200, vẫn gắn | Có |  |
| DW-JV7-01 | L509 ↔ L536 · L1953 | (JV-7) L509: chỉ định friend bằng line_friend_id ở mọi use case → /do_action với lmessage_friend_ids=["<U… của 59907930>"] (favorite.add). Verdict tính theo L509 | Có | JV-7 |
| DW-JV7-02 | L509 | (JV-7 · thăm dò) /do_action với id_type=line_friend_id + lmessage_friend_ids=["<U…>"] | Có | JV-7 |
| DW-U01 | L1945 | Lỗi khi chạy cho 1 friend không dừng friend khác; thay đổi đã áp không rollback | — (UNVERIFIABLE: Không tạo được lỗi riêng lẻ trong lúc chạy · Cách verify: Dev giả lập lỗi giữa chừng) | O-20 |
| DW-U02 | L1945 | Request lớn có thể lâu → khuyến nghị timeout ≥ 60 s | — (UNVERIFIABLE: Khuyến nghị · Cách verify: —) |  |
| DW-U03 | L1934 | handling_status không compare-and-set; không khoá với thao tác tay của staff | — (UNVERIFIABLE: Cần thao tác đồng thời trên web · Cách verify: Staff đổi trạng thái trên web cùng lúc gọi API) | O-19 |
| DW-U04 | L1947 | 「何度でもアクション稼働」 chạy lại cả khi đang có tag; trong 1 request mỗi tag chạy tối đa 1 lần / friend | — (UNVERIFIABLE: Fixture ACT là 1度のみ; không quan sát được số lần · Cách verify: Tag test cấu hình 何度でも) |  |
| DW-U05 | L1947 | Tag đạt 人数上限: chạy 「上限到達時のアクション」 (1 lần / friend hoặc mỗi lần gọi) | — (UNVERIFIABLE: Cần friend thứ 2 (chỉ được ghi friend 59907930) · Cách verify: Tag giới hạn có action + 2 friend test) |  |
| DW-U06 | L1947 | friend_info có action (選択肢 / 年月日 / ポイント — POINT chạy khi bằng đúng giá trị, không phải vượt ngưỡng; 1回のみ) | — (UNVERIFIABLE: 4 field fixture không gắn action · Cách verify: Field test có action, đổi giá trị nhảy qua ngưỡng) | JS-16 |
| DW-U07 | L1947 | Friend đã chặn LINE OA: tag / friend_info / trạng thái vẫn áp, action của tag vẫn chạy, scenario.start/resume bị bỏ qua | — (UNVERIFIABLE: Chỉ được ghi friend 59907930 (không chặn OA) · Cách verify: Friend test tự chặn LINE OA) | JS-5 |
| DW-U08 | L1947 · L2105 | unblock friend đang chặn LINE OA (blocked) → block_status về normal nhưng tin vẫn không tới; block không đổi được 'blocked' | — (UNVERIFIABLE: Không có friend test đang chặn OA · Cách verify: Friend test tự chặn LINE OA rồi gọi unblock) | JS-6 · JJ-105 |
| DW-U09 | L1947 | Tag có ステップ配信 chọn trực tiếp thắng action scenario cùng request; tag có action start scenario → không xác định | — (UNVERIFIABLE: Không có fixture tag kèm scenario · Cách verify: Tag test cấu hình scenario) | JS-24 |
| DW-U10 | L1947 | /do_action không kiểm hạn mức trước; chạm hạn mức giữa chừng vẫn 200, tin lỗi không hiện ở /conversations/detail | — (UNVERIFIABLE: Cần bot gói free sát hạn mức · Cách verify: Bot free còn vài tin) |  |
| DW-U11 | L1947 | Thay đổi qua API được ghi như chủ key thao tác trên màn quản trị (操作の記録) | — (UNVERIFIABLE: Cần xem 操作履歴 trên web · Cách verify: Xem 操作履歴 của bot 45545 trong khung giờ chạy test) |  |
| DW-U12 | L2105 | block: 1対1チャットで友だちからのメッセージを受け付けない | — (UNVERIFIABLE: Cần friend gửi tin từ app LINE · Cách verify: Friend 59907930 nhắn khi đang bị block) |  |

### SC — §6.1 ステップ配信 · block/unblock · §5.3 last_message_date · §5.4 bản ghi scenario (gửi tin: step0 của fixture, tối đa 3 lần start)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| SC-01 | L1947 · L1961 · L1974 | scenario.start → 200; friend nhận ステップ配信 (following); step gửi ngay được gửi (即時送信のステップは…すぐ送信) | Có |  |
| SC-02 | L1589 · L1626 | (JV-102) last_message_date KHÔNG cập nhật khi ステップ配信 gửi tin (一斉配信とステップ配信では更新されません): so /conversations trước start và sau khi step0 xuất hiện + 15 s | Có | JV-102 |
| SC-03 | L1750 | (JJ-103) Bản ghi bắt đầu scenario: message_type scenario, data = [{scenario_name, start_day, start_time}], scenario_name = tên scenario | Có | JJ-103 |
| SC-04 | L1727 · L1764 | (JJ-103) L1727/L1764: message scenario luôn là mảng {type, content} → sau start KHÔNG có phần tử dạng khác. Verdict tính theo L1727/L1764 | Có | JJ-103 |
| SC-05 | L1750 · L1764 | Tin step: message_type scenario, data = [{type: text, content: <nội dung>}], sender LINE_OA | Có |  |
| SC-06 | L1177 | (thăm dò) followers_count của /scenarios cho APIV1122_SC sau khi start (có cập nhật ngay không) | Có |  |
| SC-07 | L1961 ↔ L540 · L1175 | (JV-3) stop dừng MỌI ステップ配信 đang chạy, scenario_id không giới hạn phạm vi: friend đang nhận SC, gửi stop kèm scenario_id = SC2 → SC bị dừng. Verdict tính theo L1961 | Có | JV-3 |
| SC-08 | L1750 | Dừng scenario ghi bản ghi stop_scenario: data = {scenario_name, …} (object) | Có |  |
| SC-09 | L870 ↔ L904 | (JV-8) L870: /friends/detail chỉ trả 「配信中のステップ配信」 → sau khi dừng, SC không còn trong scenarios[]. Verdict tính theo L870 | Có | JV-8 |
| SC-10 | L1962 | resume start_from=3: bỏ step trước ngày 3 và step gửi ngay (1以上の場合は即時送信…もスキップ) → following, KHÔNG có step0 mới (chờ 20 s) | Có |  |
| SC-11 | L1945 | Nhiều action scenario trong 1 request → chỉ action khai báo CUỐI có hiệu lực: [resume SC start_from=3, stop] → dừng; [stop, resume SC start_from=3] → following | Có |  |
| SC-12 | L1947 · L2105 | (JS-12) block.block: block_status 'block'; dừng mọi ステップ配信 đang chạy; lịch sử có 「ブロックしました」; 対応ステータス KHÔNG bị gỡ | Có | JS-12 |
| SC-13 | L1589 ↔ L1607 | (JV-103 · JS-18) Khi friend 59907930 bị block: L1589 ngụ ý cần display_status=all mới lấy được friend bị chặn → danh sách mặc định KHÔNG có 59907930 | Có | JV-103 · JS-18 |
| SC-14 | L798 | /friends vẫn có friend bị エルメ chặn (エルメでブロックした友だち…も含まれます) | Có |  |
| SC-15 | L1415 | Push tới friend bị エルメ chặn → 422 'ブロックしていますので送信できません。' | Có |  |
| SC-16 | L1535 | Template tới friend bị エルメ chặn → 422 'ブロックしていますので送信できません。' | Có |  |
| SC-17 | L2105 · L1947 | unblock → block_status 'normal'; ステップ配信 đã dừng KHÔNG tự chạy lại | Có |  |
| SC-18 | L1779 | (JS-17 · F-18 · thăm dò) unblock qua API có ghi log 「ブロックを解除しました」 không (L1779 liệt kê chuỗi này) | Có | JS-17 |
| SC-19 | L1962 | resume start_from=0 → step gửi ngay ĐƯỢC gửi (chỉ bỏ khi start_from ≥ 1); following | Có |  |
| SC-20 | L1947 · L1962 | start scenario ĐANG nhận → làm lại từ ngày 0 (0日目からやり直します): step0 gửi lại; start_from=5 kèm theo bị bỏ qua (start では無視) | Có |  |
| SC-21 | L1947 · L1364 | (JS-9 · JJ-101) start scenario KHÁC → dừng scenario đang chạy + xoá step chờ: start SC2 khi SC following → SC dừng, SC2 gửi step0 | Có | JS-9 · JJ-101 |
| SC-22 | L1962 | (thăm dò O-11) resume start_from lớn hơn ngày step cuối (99) → ghi nhận trạng thái SC và 終了後シナリオ (JP không nói) | Có |  |
| SC-23 | L1961 | stop (không scenario_id) → không còn ステップ配信 nào following | Có |  |
| SC-U01 | L1947 | Cùng friend + cùng scenario start > 10 lần / giờ → phần vượt bị bỏ qua (200) | — (UNVERIFIABLE: Ràng buộc an toàn: tối đa 3 lần scenario.start · Cách verify: Friend test riêng, start cùng scenario 11 lần trong 1 giờ, đếm step0) | JS-4 |

### SD — §5.1 / §5.2 gửi tin thật tới friend 59907930 + đọc lại ở /conversations/detail

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| SD-01 | L1364 · L1398 | mark_confirmed=false → không đổi 確認状態 (unconfirm trước → push → vẫn unread); tin hiện ở lịch sử như text của LINE_OA | Có |  |
| SD-02 | L1589 · L1626 | (JV-102 · thăm dò) last_message_date có đổi khi gửi qua /messages/push không (JP chỉ nói: staff trả lời tay → đổi; 一斉配信 / ステップ配信 → không) | Có | JV-102 |
| SD-03 | L1398 | mark_confirmed=true → sau khi gửi, hội thoại thành 確認済み (read) | Có |  |
| SD-04 | L1384 · L1777 · L1398 | Text có token: /conversations/detail lưu bản TRƯỚC khi thay; [FRIEND_INFO_<field_id>] lưu dạng ID mã hoá; mark_confirmed bỏ trống → không đổi 確認状態 | Có |  |
| SD-05 | L1366 · L1392 · L1777 | messages[] trộn text + image + video + audio gửi đúng thứ tự; đọc lại: message_type text / image / video / audio, data = đúng url đã gửi | Có |  |
| SD-T1 | L1503 · L1506 · L1515 · L1777 | Template: [text, text+edited_content, text+edited_content "", nhóm] → gửi theo thứ tự; đọc lại: template → mảng phần tử · edited_content → message_type text · "" → giữ nội dung gốc · nhóm → nhiều tin; mark_confirmed=true → read | Có |  |
| SD-T2 | L1777 · L1384 | edited_content lưu bản TRƯỚC khi thay token; [FRIEND_INFO_<field_id>] lưu dạng ID mã hoá | Có |  |
| SD-T3 | L1503 · L1750 · L1764 | Template nhóm gửi thành nhiều message liên tiếp, mỗi message là mảng {type, content} | Có |  |
| SD-T4 | L1517 · L1409 · L1529 | edited_content > 5.000: 200 rồi gửi lỗi → KHÔNG xuất hiện ở /conversations/detail (送信に失敗したメッセージは表示されません) | Có |  |
| SD-U01 | L1384 | Token được thay bằng giá trị thật khi gửi ({name}, [FRIEND_INFO_*], [date…], [remain…]; friend chưa có giá trị → rỗng) | — (UNVERIFIABLE: API chỉ cho xem bản lưu trước khi thay · Cách verify: Xem tin SD-04 / SD-T1 trên app LINE của friend 59907930) |  |
| SD-U02 | L1384 | URL trong text được rút gọn theo cài đặt bot / template | — (UNVERIFIABLE: Cần xem tin trên LINE · Cách verify: Gửi text có URL, xem trên LINE) |  |
| SD-U03 | L1398 · L1518 | Cài đặt 「返信時の自動確認済み変更」 không áp dụng cho tin API | — (UNVERIFIABLE: Không biết bot đang bật hay tắt cài đặt · Cách verify: Bật cài đặt trên web rồi chạy lại SD-01) |  |
| SD-U04 | L1362 | Tin trong hàng đợi thường gửi tới LINE trong vài giây | — (UNVERIFIABLE: Chỉ đo được thời điểm xuất hiện trong lịch sử (ghi ở note SC-01) · Cách verify: So thời điểm nhận trên app LINE) |  |

### ID — §2.6 冪等性（Idempotency-Key） — dùng /do_action favorite (không gửi tin) + 1 push / 1 template thật

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| ID-01 | L680 · L671 | Gửi lại cùng key + cùng body → trả response đã lưu kèm header Idempotency-Replayed: true | Có |  |
| ID-02 | L670 · L680 | Replay: body giữ request_id lần đầu; header X-Request-Id là ID mới của lần gọi này | Có |  |
| ID-03 | L680 · L671 | Replay KHÔNG thực thi lại: favorite.remove (không key) rồi gửi lại request favorite.add cùng key → favorite vẫn 'no' | Có |  |
| ID-04 | L680 · L723 | Cùng key, body khác → 409 conflict | Có | JV-1 |
| ID-05 | L680 | (chỉ JP) Cùng nội dung nhưng đổi thứ tự key JSON / khoảng trắng → coi là body khác → 409 conflict | Có | JV-1 |
| ID-06 | L680 · L723 | Cùng key + cùng body nhưng khác path (/messages/template) → 409 conflict (メソッド・パス・ボディ) | Có |  |
| ID-07 | L684 | Key được trim 2 đầu: '  K  ' và 'K' là cùng 1 key → replay | Có |  |
| ID-08 | L681 · L741 · L2391 | Key 101 ký tự → 400 invalid_request 'Idempotency-Key must be at most 100 characters.' | Chỉ khi server lệch docs (có chốt chặn) |  |
| ID-09 | L681 · L684 | Key đúng 100 ký tự (sau trim) → hợp lệ (200) | Có |  |
| ID-10 | L684 | Key rỗng → coi như không gửi key: 2 lần đều thực thi, không có Idempotency-Replayed | Có |  |
| ID-11 | L684 | Key chỉ khoảng trắng → coi như không gửi key: 2 lần đều thực thi, không có Idempotency-Replayed | Có |  |
| ID-12 | L680 | Lần đầu lỗi 4xx thì kết quả không được lưu: cùng key gửi body đã sửa → thực thi bình thường (không replay) | Có |  |
| ID-13 | L684 | Key phân biệt theo API key: key bot khác dùng cùng giá trị + cùng body → KHÔNG replay (404 friend không thuộc bot đó) | Chỉ khi server lệch docs (có chốt chặn) |  |
| ID-14 | L681 | (thăm dò) GET kèm Idempotency-Key → bị bỏ qua (JP chỉ nêu 3 endpoint POST) | Không |  |
| ID-15 | L650 | (chỉ JP) Request gửi lại (replay) cũng tính 1 request vào hạn mức ghi: X-RateLimit-Remaining giảm 1 ở lần replay | Có |  |
| ID-16 | L680 · L724 | Lần đầu đang xử lý → 409 in_progress: 4 request push đồng thời cùng key → đúng 1 lần thực thi, còn lại 409 in_progress (hoặc replay) | Có |  |
| ID-17 | L1399 · L1362 · L680 | /messages/push gửi lại cùng key → không gửi trùng (lịch sử chỉ có 1 tin) | Có |  |
| ID-18 | L1519 · L681 | /messages/template hỗ trợ Idempotency-Key: gửi lại cùng key → replay, không gửi trùng | Có |  |
| ID-19 | L684 | (thăm dò) Key có ký tự ngoài khuyến nghị (khoảng trắng giữa, ký hiệu) → ghi nhận | Có |  |
| ID-U01 | L680 | Kết quả 2xx lưu ≥ 24 giờ rồi xoá định kỳ | — (UNVERIFIABLE: Cần chờ 24 giờ · Cách verify: Gửi lại key ID-01 sau 24 giờ) |  |
| ID-U02 | L680 | Lần đầu chạy > 60 s chưa xong → giải phóng key, gửi lại được thực thi | — (UNVERIFIABLE: Không tạo được request treo > 60 s · Cách verify: Dev giả lập) |  |
| ID-U03 | L680 · L731 | Lần đầu 5xx: không lưu, gửi lại được thực thi; có thể đã thực thi 1 phần | — (UNVERIFIABLE: Không tái hiện được 500 cho POST hợp lệ · Cách verify: Dev giả lập) | JV-2 |
| ID-U04 | L741 · L727 | 500 server_error dạng JSON 'Internal server error' | — (UNVERIFIABLE: Không chủ động gây 500 (RQ-15 ghi nhận nếu gặp) · Cách verify: Dev giả lập) |  |

### RL — §2.5 レート制限 — đếm theo LOA, fixed window; 1 lần duy nhất vượt 60 POST/phút bằng POST /do_action không hợp lệ (≤ 70 request)

| id | ref | claim | ghi dữ liệu? | conflict |
|---|---|---|---|---|
| RL-01 | L651 | Các key cùng LOA dùng chung hạn mức đọc: GET key full → read → full: Remaining giảm liên tục 1, 1 | Không |  |
| RL-02 | L651 | Đọc và ghi đếm riêng: POST 422 → GET → POST 422: Remaining của POST giảm đúng 1, Limit 60 / 300 | Không |  |
| RL-03 | L651 | 400 (Content-Type sai), 401, 403 không tính vào hạn mức ghi: POST 422 → [400 CT, 401, 403] → POST 422: Remaining chỉ giảm 1 | Không |  |
| RL-04 | L651 | 401 không tính vào hạn mức đọc: GET → 2 GET key sai → GET: Remaining chỉ giảm 1 | Không |  |
| RL-05 | L651 · L657 · L726 · L675 | Vượt 60 POST trong 1 phút (fixed window) → 429 rate_limited. Bắn tối đa 70 POST /do_action không hợp lệ (422, không tác dụng phụ) ngay đầu 1 phút | Không | F-03 |
| RL-06 | L675 · L669 · L741 · L726 | 429: error.code rate_limited, có Retry-After (giây, ≥1), X-RateLimit-Remaining 0, Limit 60; message (JP chỉ có mẫu read) → ghi nhận | Không |  |
| RL-07 | L669 · L668 | Retry-After = số giây tới lúc reset (≈ X-RateLimit-Reset − thời điểm response, sai số ±2 s) | Không |  |
| RL-08 | L649 | Request bị 429 KHÔNG được xử lý: ngay trong cửa sổ đã vượt, gửi favorite đảo trạng thái → 429 và favorite không đổi | Chỉ khi server lệch docs (có chốt chặn) |  |
| RL-09 | L651 · L538 | (F-03) Hạn mức đếm theo LOA (1 bộ đếm): các giá trị X-RateLimit-Remaining của 422 trong burst không lặp lại | Không | F-03 |
| RL-10 | L651 · L668 | Fixed window: qua mốc X-RateLimit-Reset thì đếm lại từ đầu → POST đầu tiên có Remaining = 59 | Không |  |
| RL-U01 | L649 | Response 429 không hiện ở 送信エラー一覧 trên màn quản trị | — (UNVERIFIABLE: Màn web · Cách verify: Mở 送信エラー一覧 sau RL-05) |  |
| RL-U02 | L650 | Thao tác trên màn quản trị không tính vào hạn mức; hạn mức không đổi theo gói | — (UNVERIFIABLE: Cần thao tác web / bot gói khác · Cách verify: So Remaining trước/sau thao tác web; so key bot gói free) |  |
| RL-U03 | L656 · L726 | Vượt 300 GET/phút → 429 'Rate limit exceeded: 300 requests/minute (read)' | — (UNVERIFIABLE: Ràng buộc an toàn: không burst GET hàng trăm request · Cách verify: Môi trường riêng: 310 GET tuần tự trong 1 phút) | F-03 |

