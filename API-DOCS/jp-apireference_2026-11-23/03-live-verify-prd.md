# 03 — Verify docs JP (追記案 2026/11/23) bằng request thật — production

| Hạng mục | Giá trị |
|---|---|
| Docs | `spec-features/api-public/docs/L_Message（エルメ）API_Webhook_リファレンス_株式会社ミショナ.html` — 「現行仕様への追記案・変更点表示版（2026/11/23）」, chỉ xét nội dung **sau khi sửa**. `L<n>` = số dòng trong file HTML này |
| Môi trường | Production `https://api.lmes.jp/v1` |
| Bot | 45545 (`StepDuy1`) — bot QA dùng chung, 35 friend |
| Friend nhận tin / bị ghi dữ liệu | **Chỉ** 59907930. Ghi dữ liệu chỉ vào fixture `APIV1122_*` (tag A/B/C/D/LIM/ACT, field TXT/DATE/PT/SEL, scenario SC/SC2, template GRP/EMPTY). Không đụng field IMAGE / FILE / built-in |
| Key | full `…df31…18c9` · read `…6808…6ba1` · hết hạn `…6bd7…c176` · bot khác `…354b…dc44` — đọc từ `.env`, không ghi vào file nào |
| Webhook | Kênh **L Messageデータ転送** → requestbin `mvrpavenyq.rbmock.dev` (đọc header + body qua API share) · Kênh **LINE公式アカウントデータ転送** → Google Apps Script (chỉ ghi body vào sheet `Webhook_Log`, **không ghi header**) |
| Thời gian chạy (JST, 24/11/2026) | Webhook kênh LME 02:39:52 – 02:56:31 · API chỉ đọc 03:16:13 – 03:22:03 · API có ghi 03:22:58 – 03:34 |
| Khối lượng | 605 test API (1.034 request) + 11 bước webhook kênh LME + phân tích 12 request kênh LINE (từ 23/11) |
| Bằng chứng | [_live-results.json](_live-results.json) (605 test: khẳng định · request · expected · actual · verdict) · [_live-evidence.jsonl](_live-evidence.jsonl) (mọi request/response, key đã che, dữ liệu cá nhân friend khác 59907930 đã che) · [_webhook-results.json](_webhook-results.json) · [_webhook-evidence.jsonl](_webhook-evidence.jsonl) · [_webhook-lme-received.json](_webhook-lme-received.json) (request kênh LME nhận được, `X-Lme-Signature` đã che) · [_restore.json](_restore.json) · [_test-plan.md](_test-plan.md) · [_scripts/](_scripts/) |
| Liên quan | Mâu thuẫn JP ↔ VN: [01-jp-vs-vi-docs.md](01-jp-vs-vi-docs.md) (`JV-*`, `JI-*`, `JJ-*`) · JP ↔ spec: [02-jp-vs-spec-features.md](02-jp-vs-spec-features.md) (`JS-*`, `JW-*` — ID theo bản so với spec-features/admin 24/11) · Lần chạy trước theo docs VN: [../v1.3.0_2026-11-22/03-live-verify-prd.md](../v1.3.0_2026-11-22/03-live-verify-prd.md) (`F-*`, `P-*`) |

> ⚠️ `_live-evidence.jsonl` còn dữ liệu cá nhân của friend 59907930 (tài khoản QA). `_webhook-*` có LINE user ID. Không gửi các file này ra ngoài nếu không cần.

## 0. Kết quả tổng

| Kết quả | Số test | Ý nghĩa |
|---|---|---|
| Khớp docs JP | 487 | Server trả đúng như docs JP mô tả (gồm 2 test kiểm tay — SD-05, SD-T1) |
| Lệch docs JP | 30 (gộp thành 20 điểm ở §1) | Docs JP nói A, server trả B |
| Webhook lệch docs | 1 điểm (10 bước) | Thao tác qua Public API không được forward (§3) |
| Thăm dò | 22 | Docs JP không nói; ghi lại hành vi thực tế (§4) |
| Không verify được | 61 | Cần màn web / app LINE / chờ 24 giờ / dữ liệu đặc biệt (§5) |
| Bỏ qua | 5 | Thiếu điều kiện (vd tên friend không có chữ Latin) hoặc ràng buộc an toàn (field -6) |

| Nhóm | Test | Khớp | Lệch | Thăm dò | Không verify |
|---|---|---|---|---|---|
| AU §2.2 xác thực / scope | 38 | 28 | 0 | 0 | 10 |
| HD §2.7 header / response | 11 | 11 | 0 | 0 | 0 |
| RQ §2.1 / §2.3 base URL / request | 24 | 18 | 3 | 2 | 1 |
| PG §2.4 phân trang (6 endpoint) | 79 | 77 | 1 | 0 | 1 |
| FR §3.1 /friends | 48 | 42 | 1 | 2 | 2 |
| FD §3.2 /friends/detail | 20 | 13 | 4 | 2 | 1 |
| MS §4 /tags · /friend-info-fields · /scenarios · /templates · /handling-statuses · §8.1 | 24 | 19 | 1 | 0 | 4 |
| CV §5.3 /conversations | 34 | 28 | 2 | 3 | 1 |
| CVD §5.4 /conversations/detail | 21 | 11 | 5 | 2 | 3 |
| PV · PA §5.1 lỗi + kiểm tra /messages/push | 79 | 65 | 4 | 1 | 9 |
| TV · TA §5.2 lỗi /messages/template | 23 | 19 | 0 | 2 | 2 |
| DV §6 lỗi /do_action | 70 | 64 | 0 | 1 | 3 |
| DW §6 /do_action có ghi | 61 | 43 | 4 | 1 | 12 |
| SC ステップ配信 + block | 24 | 17 | 3 | 3 | 1 |
| SD gửi tin thật | 13 | 8 | 0 | 1 | 4 |
| ID §2.6 Idempotency | 23 | 17 | 0 | 2 | 4 |
| RL §2.5 rate limit | 13 | 7 | 2 | 0 | 3 |

> Bản chạy chỉ đọc gặp 19 FAIL, bản có ghi gặp 16 FAIL. Sau khi kiểm tay, 5 test được chuyển nhóm vì lỗi nằm ở harness hoặc dịch vụ ngoài, không phải ở server: SD-05, SD-T1 → khớp · TV-13, ID-16 → thăm dò · PV-44 → không verify. Lý do ghi ở cột `note` của `_live-results.json`.

---

## 1. Docs JP nói A — server trả B

Sắp theo mức độ. Cột (A) / (B) không tự chọn bên: có thể server sai, cũng có thể docs cần sửa theo server. Cột `22/11` = điểm đã thấy khi chạy theo docs VN.

| ID | Mức | Mục | Chỗ docs JP | (A) Docs JP nói | (B) Server thực tế | Test | 22/11 | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|
| L-01 | `[BLOCKER]` | §6.1 friend_info `value` TEXT (JS-1) | L1959 「TEXT は任意の文字列」 | Ghi được chuỗi tuỳ ý | 500 ký tự → lưu. **501 / 2.000 ký tự → 200 nhưng không lưu**, giữ giá trị cũ (`seed`). Client không có cách nào biết mất dữ liệu | DW-FI-02 · DW-FI-03 · DW-FI-04 | F-04 | |
| L-02 | `[MAJOR]` | §5.3 `display_status` (JV-103 · JS-16) | L1589 「display_status=all で非表示やブロックの友だちも取得対象に含められます」 | Friend bị chặn chỉ có khi dùng `all` | Danh sách mặc định (`display`) **đã có** 4 hội thoại `blocked` + 4 hội thoại `block`. Friend 59907930 bị block qua API vẫn nằm trong danh sách mặc định | CV-29 · SC-13 | — (mới, chỉ JP có câu này) | |
| L-03 | `[MAJOR]` | §5.4 · §3.2 URL media (JV-104 · JS-17) | L1690 「ドメインからファイル名までを含む完全なURLが返ります」 · L1778 「一部の古いデータは /msg_template/… で始まる相対パス」 · L903 IMAGE／FILE：URL | Luôn là URL đầy đủ (L1690); nếu tương đối thì prefix `/msg_template/…` (L1778) | `/conversations/detail`: 26 / 235 URL là đường dẫn tương đối, prefix `/ext-media/…` (24) và `/ext-media-step/…` (2), không gặp `/msg_template/`. `/friends/detail` field IMAGE / FILE: 6 / 13 giá trị là `/ext-media-bak/…`. Ghép `https://p.lmes.jp` + path thì tải được | CVD-10 · CVD-11 · FD-17 | F-11 · F-13 | |
| L-04 | `[MAJOR]` | §5.3 `/conversations` (JS-2) | L1591 「LOAの1対1チャット」 · L1621 `lmessage_friend_id`「/friends/detail、/do_action で使用します」 | Mọi dòng là friend 1:1, ID dùng được cho `/friends/detail`, `/do_action` | 2 dòng (61903630 hội thoại nhóm, 60435425) có trong `/conversations` nhưng **không có trong `/friends`**; `/friends/detail` → 404 | CV-30 | F-10 | |
| L-05 | `[MAJOR]` | §2.5 rate limit | L651 「LOA単位」 · L657 書き込み 60リクエスト／分 | 1 bộ đếm / LOA; request thứ 61 trong phút → 429 | 70 POST trong cùng 1 cửa sổ (`X-RateLimit-Reset` giống nhau): **65 × 422 được xử lý**, chỉ 5 × 429. `X-RateLimit-Remaining` lặp giá trị (57, 58, 59… mỗi giá trị 2 lần) → nhiều bộ đếm song song | RL-05 · RL-09 | F-03 | |
| L-06 | `[MAJOR]` | §2.8 định dạng lỗi | L718 エラーレスポンスの形式 (JSON) · L741 lỗi chung | Lỗi trả JSON `{success, request_id, error}` | Trả **trang HTML Apache**, không JSON, không `X-Request-Id`: JSON bị cắt giữa chừng → 500 (2 / 5 lần, 3 lần còn lại 400 đúng) · URL ~9 KB → 414 · push `url=http://169.254.169.254/latest/meta-data/` → **403 HTML** (docs: 422 "internal address rejected") | RQ-15 · RQ-22 · PV-33f | F-07 · F-15 (PV-33f mới) | |
| L-07 | `[MAJOR]` | §6.1 POINT | L1959 POINT 整数 (không nêu min / max) | Cộng / trừ điểm bình thường | `point_replace 2147483647` rồi `point_plus 1` → **−2147483648** (tràn số nguyên 32-bit), vẫn 200 | DW-PT-08 | F-05 | |
| L-08 | `[MAJOR]` | §4.2 phân trang `/friend-info-fields` | L1082 · L642 | Built-in trước, custom sau; duyệt trang lấy đủ | `limit=2`: trang 1 = [-1, -2], trang 2–5 **lặp** [375325, 375323]; field built-in -3 … -10 không bao giờ xuất hiện | PG-FF-13 | F-06 | |
| L-09 | `[MINOR]` | §3.2 `scenarios[]` (JV-8) | L870 「配信中のステップ配信」 | Chỉ scenario đang chạy | Trả cả `completed` (99) và `stopped` (21) trên toàn bot; friend 59907930 sau khi dừng SC vẫn có SC `stopped`. Khớp L904 「参加したステップ配信」 | FD-19 · SC-09 | — | |
| L-10 | `[MINOR]` | §1.2 chỉ định friend (JV-7) | L509 「lmessage_friend_id または line_friend_id で指定します」 | Mọi use case nhận được cả 2 loại ID | `/friends/detail?line_friend_id=U…` → 400 `Missing required parameter 'lmessage_friend_id'` · `/do_action` với `["U…"]` (có / không `id_type`) → 400. Chỉ `/messages/*` nhận `line_friend_id` (PA-13, TA-03 khớp) | FD-06 · DW-JV7-01 · DW-JV7-02 | — | |
| L-11 | `[MINOR]` | §5.4 `data` của `scenario` (JJ-103) | L1727 · L1764 「array [{type, content}]：…scenario」 | Phần tử luôn là `{type, content}` | 108 bản ghi là `[{scenario_name, start_day, start_time}]` (ghi nhận bắt đầu scenario) — khớp L1750; L1727 / L1764 thiếu dạng này | CVD-16 · SC-04 | — | |
| L-12 | `[MINOR]` | §5.4 `scenario_empty_step` | L1752 `{scenario_name, start_day, start_time}` (すべて null の場合あり) | Luôn đủ 3 key (có thể null) | 2 bản ghi chỉ có key `scenario_name` | CVD-08 | — (mới) | |
| L-13 | `[MINOR]` | §5.4 button panel | L1778 「ボタンには常にタイトル、本文、ボタンのラベルが含まれます」 | Luôn có title / text / buttons | 13 panel thiếu 1 trong 3 phần | CVD-09 | — (mới) | |
| L-14 | `[MINOR]` | §4.4 thứ tự `/templates` (JS-11) | L1243 「フォルダ内は並び順の降順、同順位はIDの大きい順」 | Template tạo sau (ID lớn) đứng trước | `APIV1122_GRP` (16976065) ở vị trí 394, `APIV1122_EMPTY` (16976067, tạo sau) ở 395 → thứ tự **tăng** như màn テンプレート. Giả định 2 template cùng thư mục | MS-TP-03 | — (mới) | |
| L-15 | `[MINOR]` | §3.2 / §4.2 giá trị SELECT | L903 · L1086 「label … /friends/detail で表示される値」 · L2378 都道府県 | Giá trị SELECT = đúng 1 `label`; -6 là 1 trong 47 tỉnh | Field 25442: `label` có khoảng trắng cuối, `value` không → không khớp chuỗi. -6 có giá trị `東京都_edit`, `dc 2`… ngoài 47 tỉnh | FD-16 | F-12 | |
| L-16 | `[MINOR]` | §3.1 `emails` | L780 「完全一致」 | Khớp chính xác | Không phân biệt hoa / thường và cắt khoảng trắng 2 đầu | FR-23 · FR-25 | F-16 | |
| L-17 | `[MINOR]` | §5.1 redirect của `url` media | L1416 「リダイレクトは追従します」 | Theo redirect | Redirect sang **host khác** (httpbin → p.lmes.jp) → 422 `media url returned HTTP 403` | PA-02 | F-09 | |
| L-18 | `[MINOR]` | §5.1 `duration` | L1397 正の整数（ミリ秒） | Chỉ nhận số nguyên dương | `1.5` và chuỗi `"60000"` đều qua bước kiểm tra | PV-24 · PV-25 | F-17 | |
| L-19 | `[MINOR]` | §2.8 sai path / method | L741 `Endpoint not found: {METHOD} {path}` | Sai method → 404 | `DELETE /v1/tags`, `PATCH /v1/do_action` **không có Content-Type** → 400 `Content-Type must be application/json` (kiểm Content-Type trước route). `PUT` có Content-Type → 404 đúng | RQ-09 · RQ-11 (RQ-10 khớp) | F-14 | |
| L-20 | `[NIT]` | §5.1 message lỗi GIF | L1416 `Allowed: [image/jpeg, image/jpg, image/png]` | Thứ tự như docs | `Allowed: [image/jpg, image/jpeg, image/png]` | PV-37 | F-19 | |

---

## 2. Mâu thuẫn ở report 01 / 02 — server đứng về bên nào

> Chỉ là bằng chứng để Leader chốt, không phải kết luận docs nào đúng. "Bên khớp server" = câu chữ mô tả đúng hành vi hiện tại.

| Mã | Câu hỏi | Server thực tế | Bên khớp server | Test |
|---|---|---|---|---|
| JV-1 | Gặp 409 `conflict` thì gửi lại thế nào | Đổi chỉ khoảng trắng JSON đã ra 409 `conflict`; gửi đúng byte cũ → replay `Idempotency-Replayed: true` | Cả 2 mô tả đúng mã lỗi; chỉ hướng dẫn của JP (gửi lại đúng byte, key cũ) tránh được thực thi lần 2 | ID-04 · ID-05 |
| JV-3 | `scenario.stop` kèm `scenario_id` | Kèm `scenario_id` của SC2 vẫn dừng SC (dừng tất cả) | VN + JP §6 L1961; JP §1.4 L540 · §4.3 L1175 cần sửa | SC-07 · DV-X3 |
| JV-4 | ID lạ có luôn 404 không | Friend lạ trong `lmessage_friend_ids` (còn friend hợp lệ), `scenario_id` kèm stop, `handling_status_id` kèm detach → bị bỏ qua, 200 | VN L216; JP L722 thiếu 3 ngoại lệ | DV-X3 · DV-X4 · DV-X5 · DW-TG-07 · DW-HS-03 |
| JV-6 | Base URL có `/v1` | `/v1/tags` → 200 · `/tags` → 401 dạng khác Public API · `/v1/v1/tags` → 404 | Mỗi bản tự nhất quán; ghép base bản này + path bản kia thì lỗi | RQ-01 |
| JV-7 | Chỗ nào nhận `line_friend_id` | Chỉ `/messages/push`, `/messages/template` | VN; JP L536 / L1953; JP L509 cần sửa | FD-06 · DW-JV7-01 · PA-13 · TA-03 |
| JV-8 | `scenarios[]` gồm những gì | Gồm `following` / `completed` / `stopped` | VN; JP L904; JP L870 cần sửa | FD-19 · SC-09 |
| JV-10 | Có PUT / DELETE không | `PUT /v1/do_action` → 404 `Endpoint not found` | VN (chỉ POST); JP L608 · L657 cần bỏ PUT / DELETE | RQ-10 |
| JV-102 | `last_message_date` có đổi khi ステップ配信 / tin API không | Step gửi ngay của scenario **không** đổi `last_message_date`. Tin gửi qua `/messages/push` **cũng không** đổi (docs cả 2 bản không nói) | JP L1589 (phần ステップ配信); VN thiếu. 一斉配信 / staff trả lời tay chưa kiểm (§5) | SC-02 · SD-02 |
| JV-103 | Friend bị chặn có trong `display` mặc định | Có | VN; JP L1589 cần bỏ 「やブロック」 | CV-29 · SC-13 |
| JV-104 | URL media đầy đủ hay tương đối | Có đường dẫn tương đối (prefix khác docs) | VN + JP L1778 (prefix sai); JP L1690 cần sửa | CVD-10 · CVD-11 · FD-17 |
| JI-2 | `/handling-statuses?page=abc` | 200, tham số bị bỏ qua | JP L1292; L741 cần ghi ngoại lệ | PG-HS-01 |
| JI-3 | `url` media nhận `http://` không | Nhận (qua bước kiểm tra) | JP §5 L1375; L2394 cần sửa | PA-01 |
| JI-4 | Định dạng `request_id` | `req_YYYYMMDD_` + 8 hex | JP L704; ví dụ L695 cần sửa | HD-08 |
| JJ-101 · JS-6 | `scenario.start` dừng scenario khác | Start SC2 → SC chuyển `stopped`, step chờ bị xoá | JP L1947; khuyến nghị gửi hàng loạt ở L1364 cần thêm cảnh báo | SC-21 |
| JJ-103 | Dạng `data` của `scenario` | Có phần tử `{scenario_name…}` | JP L1750 (+ VN L2073) | CVD-15 · CVD-16 · SC-03 · SC-04 |
| JS-1 | Độ dài TEXT | ≤ 500 lưu; > 500 không lưu (200) | spec admin `friend-information/db/db-mapping.md` L93 (`value` varchar(500)) | DW-FI-02 · 03 · 04 |
| JS-2 | `/conversations` có hội thoại nhóm | Có | spec chat-11 | CV-30 |
| JS-5 | Gỡ rồi gắn lại tag 1度のみ qua API | Action chạy lại (đổi 対応ステータス, gắn tag C) | JP L1947 (khác web / kho TC-TAG-178) | DW-ACT-04 |
| JS-10 | Block có gỡ 対応ステータス không | Không gỡ (giữ 2139661) | JP L2105 (khác spec web) | SC-12 |
| JS-11 | Thứ tự `/templates` | Tăng dần (giả định cùng thư mục) | spec message-template L99; JP L1243 cần sửa | MS-TP-03 |
| JS-15 | Chuỗi dòng log hệ thống | Gặp 4 chuỗi: メッセージ受信により追加 · 非表示しました · ブロックを解除しました · ブロックしました — không gặp chuỗi nào khác (không gặp ブロックされました trên bot này) | Khớp danh sách JP L1779 trên dữ liệu bot 45545 | CVD-13 |
| — (thứ tự áp action) | Thứ tự `tag.add` / `tag.remove` | add chạy trước remove bất kể thứ tự khai báo | JP L1945 (spec admin không nói) | DW-TG-03 |

---

## 3. Webhook転送 (§7)

### 3.1 Kênh L Messageデータ転送 — nhận ở requestbin

| ID | Mức | Chỗ docs JP | Khẳng định | Thực tế | Kết quả | Quyết định Leader |
|---|---|---|---|---|---|---|
| W-01 | `[BLOCKER]` | L2131 · L2210 「tag の付与・解除、または friend_info の登録・更新・削除が行われた際に…転送します」 | Mọi thao tác tag / friend_info đều được forward | **Thao tác gọi trực tiếp qua Public API `/do_action` không được forward**: 10 bước (gắn / gỡ tag, gắn 2 tag, set / clear TEXT, set DATE, `point_replace` + `point_plus` POINT, set SELECT, tag + friend_info trong 1 request) đều 200 nhưng không có request nào tới trong 80 giây / bước, kiểm lại sau đó vẫn không có. Các thao tác tag / friend_info khác của harness lúc 03:22–03:34 cũng không được forward. **Đối chứng cùng friend, cùng khung giờ:** tag C do 「タグ追加時アクション」 của tag ACT gắn (được kích hoạt bởi `tag.add ACT` qua API) thì **có** forward, 1–2 giây sau (03:29:51 · 03:29:53 · 03:30:10). Thao tác ngoài API lúc 02:38:44 (friend 6520035) cũng có forward. → JW-2 ở report 02: cả docs JP lẫn spec admin (`webhook-relay` §2.8.2 L377 liệt kê "API `/do_action`" là nguồn được forward) đều trái thực tế | FAIL | |
| W-02 | — | L2157 · L2158 · L2274–L2282 · L2286–L2291 | Header | `Content-Type: application/json; charset=utf-8` · `X-Lme-Signature` dạng `whsec_…` (38 ký tự), cùng 1 giá trị ở cả 4 request · `X-Lme-Delivery-Id` UUID, mỗi request 1 giá trị · `X-Lme-Timestamp` epoch ms 13 chữ số, sớm hơn lúc requestbin nhận ~0,4 giây ở mẫu 02:38:44 (= lúc gửi) · không có `X-Line-Signature` · `User-Agent: okhttp/3.14.4` | PASS | |
| W-03 | — | L2217–L2224 · L2241–L2267 | Payload | `{"events":[…]}`; mỗi phần tử `lmessage_friend_id` (int) · `line_friend_id` (string `U…`) · `type: "tag"` · `action: "add"` · `tag_id` (int) — đúng bảng §7.4 | PASS | |
| W-04 | — | L2229–L2236 | Gom nhiều thao tác / request | 02:38:44: 4 thao tác gắn tag trong 1 request · 03:29–03:30: mỗi request 1 phần tử | PASS | |
| W-05 | — | L2131 「操作が完了した直後」 · L2159 | Thời điểm · thành công | Tới 1–2 giây sau thao tác; requestbin trả 200, không có gửi lại | PASS | |
| W-06 | — | L2208 | Gắn lại tag đã có thì không báo | Không kết luận được: đường API không forward gì (W-01). Riêng tag ACT đang gắn được gắn lại (DW-ACT-03) thì action không chạy → không có event tag C — đúng | Không verify | |
| W-07 | — | L2224 friend_info `value` · L2223 `field_id` âm cho built-in | Định dạng `value` theo kiểu field, `clear` không có `value` | Không có mẫu: các thao tác friend_info đều đi qua API (W-01). Cần thao tác trên web | Không verify | |

### 3.2 Kênh LINE公式アカウントデータ転送 — nhận ở Google Apps Script

Phân tích 12 request bot nhận từ 23/11 11:43 tới 24/11 02:37 (destination `U9c36d7b6…`). Dữ liệu trước đó trong sheet (21–26/10, có destination khác) không tính.

| ID | Mức | Chỗ docs JP | Khẳng định | Thực tế | Kết quả | Quyết định Leader |
|---|---|---|---|---|---|---|
| W-11 | — | L520 · L2130 | Forward mọi loại event | Gặp `message` (text, sticker) · `follow` · `unfollow` | PASS (các loại đã gặp) | |
| W-12 | — | L2173 · L2180 「加工や変換を行わずにそのまま」 | Body nguyên văn LINE | Body đúng định dạng webhook LINE: `destination` + `events[]` có `webhookEventId`, `deliveryContext`, `replyToken`, `mode`, `message.quoteToken`… (so theo cấu trúc; không so được từng byte với body LINE gửi LME) | PASS | |
| W-13 | — | L2130 「通常は数秒以内」 | Độ trễ | 2–4 giây từ `events[].timestamp` tới lúc Apps Script ghi (gồm thời gian xử lý của Apps Script) | PASS | |
| W-14 | `[BLOCKER]` nếu lệch (JW-1) | L2130 · L2183 · L2344 | Kênh LINE có `X-Lme-Signature` · `X-Lme-Delivery-Id` · `X-Lme-Timestamp`; secret khác kênh LME | **Không kiểm được**: Apps Script không đọc được request header (chính L2344 cũng ghi vậy) | Không verify | |

### 3.3 Phần §7 chưa verify được và cần gì

| Chỗ docs JP | Khẳng định | Cần gì |
|---|---|---|
| L2130 · L2183 · L2279 · L2300 (JW-1, JW-3) | Kênh LINE có `X-Lme-Signature`; secret riêng từng kênh | Tạm đổi URL kênh LINE sang requestbin (vd `https://mvrpavenyq.rbmock.dev/line`), chờ 1 phút, nhắn 1 tin vào bot → so header với kênh LME |
| L2161 · L2163 · L2280 · L2314–L2316 · L2324–L2335 | Gửi lại tối đa 3 lần cách 1 phút, cùng `X-Lme-Delivery-Id`; bảng lỗi hiển thị | Endpoint trả được 500 / 503 / 504 / 408 / 401 / 404 / chậm > 10 giây (requestbin hiện trả cố định 200) + xem màn 「Webhook転送」 → エラー一覧 |
| L2141–L2145 · L2302 · L2307 | Cài đặt đọc lại mỗi 1 phút; sau 「再生成」 còn gửi secret cũ ≤ 1 phút | Thao tác bật / tắt / đổi URL / 再生成 trên màn web rồi bắn event liên tục |
| L2138 | Không gửi dữ liệu trước lúc bật | Tạo event khi kênh tắt → bật → xác nhận không nhận event cũ |
| L2210 (đường ngoài API) · L2223 · L2224 | Thao tác web / CSV / form / app gửi event đúng `field_id` âm, `value`, `clear` | Thao tác trên web với friend 59907930: set / clear friend info built-in và custom, gắn / gỡ tag |
| L2182 | Bot hết hạn > 7 ngày / bị xoá thì không forward | Bot test riêng |
| L2151 | IP nguồn không cố định | Hỏi infra (lần này IP nguồn kênh LME: `23.81.45.160`) |

---

## 4. Hành vi docs JP không nói (thăm dò)

| ID | Chỗ docs JP | Thử | Thực tế |
|---|---|---|---|
| SD-02 | L1589 · L1626 | `last_message_date` sau khi push qua API | **Không đổi** (vẫn là giờ tin friend nhắn lúc 02:37:39 dù tin API gửi lúc 03:32:18) — docs chỉ nói staff trả lời tay / 一斉配信 / ステップ配信 |
| SC-22 | L1962 | `resume` `start_from=99` (lớn hơn step cuối) | SC chuyển `completed`, có bản ghi `scenario_empty_step`; **終了後シナリオ SC2 chạy ngay và gửi step0** (VN L1973 có nói, JP im lặng) |
| FR-35 | L872 ↔ L776–L782 | `/friends?line_friend_ids=U…` | Tham số lạ bị **bỏ qua**, trả toàn bộ 35 friend → không có cách tra `lmessage_friend_id` từ LINE ID ngoài duyệt hết danh sách (JI-1) |
| CV-33 | L1611 | `/conversations?tag_ids=a&tag_ids=b` | Lặp tham số = OR (như `/friends` L786), docs `/conversations` không nói |
| CV-10 | L1600 · L732 | `confirm_status=abc` | 422 `confirm_status must be 0 (read) or 1 (unread), got: abc` (không phải 400) |
| CV-26 | L1606 | `tag_mode=xor` không kèm tag | 422 `tag_mode must be or|and` dù L1606 nói chỉ có tác dụng khi có tag |
| DV-X10 | L1956 | `action: "ADD"` | Nhận chữ hoa (docs chỉ nói `type` không phân biệt hoa / thường) |
| TV-15 | L1516 | `template_id: "abc"` | 400 `Request body is invalid (malformed JSON or wrong field type).` |
| TV-13 | L1535 | Template nhóm rỗng + template_id giả trong cùng request | Server kiểm tồn tại của mọi `template_id` trước → lỗi 404 ở `templates[1]` ra trước 422 `has no sendable message` |
| ID-16 | L680 · L724 | 4 push đồng thời cùng key | 1 thực thi + 3 replay, lần này không gặp 409 `in_progress` (request đầu xong trước; 22/11 đã gặp `in_progress`) |
| ID-19 | L684 | Key có khoảng trắng giữa / ký hiệu | Được nhận, replay bình thường |
| SC-06 | L1177 | `followers_count` sau khi start | Cập nhật ngay (0 → 1) |
| SC-18 | L1779 | `unblock` qua API | Không tạo log 「ブロックを解除しました」 (F-18) |
| RQ-23 | L596 · L741 | `/v2/tags` | 404 `Unsupported API version: /v2/tags (only /v1 is available)` — message không có ở bảng L741 |
| CVD-12 | L1778 | Host của URL tuyệt đối | p.lmes.jp 192 · URL ngoài (w3schools, httpbin…) 16 · `step.lme.jp` 1 |
| CVD-17 | L1752 ↔ L1763 (JJ-104) | `message_type: unknown` | Không gặp; 9 bản ghi `action` |
| FD-09 · FD-12 | L894 · L899 · L903 | `line_name` null / `value` null | Không đủ dữ liệu để kết luận (không có friend thiếu tên LINE; 3 TEXT `null`) |

---

## 5. Không verify được (61)

Danh sách đầy đủ (lý do + cách verify) ở bảng dưới. Nhóm lý do chính:

| Lý do | Ví dụ |
|---|---|
| Cần thao tác / xem màn web LME | Hạn / số key / xem lại key (AU-U01–U04) · quyền 運用者 (AU-U09) · 送信エラー一覧 (RL-U01) · 操作履歴 (DW-U11) · staff trả lời tay → `last_message_date` (CV-U01) |
| Cần app LINE / friend thật khác | Token được thay khi gửi (SD-U01) · friend chặn OA (PV-U08, DW-U07, DW-U08) · nút template (TV-U01) |
| Ràng buộc an toàn của lần chạy | IMAGE / FILE (DV-U01) · field built-in (DV-U03) · start > 10 lần / giờ (SC-U01) · burst 300 GET (RL-U03) |
| Cần dữ liệu / bot đặc biệt | Bot gói free (AU-U08, CVD-U01) · hết hạn mức (PV-U05, DW-U10) · bot hết hạn (PV-U06) · key đã xoá / bot đã xoá (AU-U05–U07) |
| Cần dev giả lập / chờ thời gian | Idempotency 24 giờ (ID-U01) · treo > 60 giây (ID-U02) · 500 cho POST (ID-U03, ID-U04) · lỗi giữa chừng (DW-U01) |
| Khuyến nghị cho client (không phải hành vi server) | Timeout ≥ 60 giây (DW-U02) · phân trang lệch (PG-U01) |
| Khác (host ngoài, staging) | preview_url 302 (PV-44, httpbin trả 403) · staging (RQ-U01) · file > 200 MB (PV-U01) |

| # | Test | Chỗ docs JP | Khẳng định | Lý do không verify | Cách verify |
|---|---|---|---|---|---|
| 1 | AU-U01 | L601 | Hạn key 1日/1週間/30日/無期限; hết hạn 23:59:59 JST ngày phát hành + N; không gia hạn / không đổi sang 無期限 | Cần phát hành key mới trên màn API連携 và chờ qua mốc hết hạn | Phát hành key 1日, gọi GET /tags trước và sau 23:59:59 JST ngày hôm sau |
| 2 | AU-U02 | L601 | 1 LOA tối đa 10 key (tính cả key hết hạn chưa xoá) | Thao tác trên màn web | Phát hành key thứ 11 trên API連携 |
| 3 | AU-U03 | L601 | Key xem lại được ở 「API連携」, mỗi lần xem ghi 操作履歴 | Màn web | Xem key rồi kiểm 操作履歴 / アクティビティログ |
| 4 | AU-U04 | L601 | Key mới dùng được ngay; key cũ dùng tới hạn → xoay vòng không gián đoạn | Cần phát hành key mới | Phát hành key mới, gọi song song 2 key, xoá key cũ |
| 5 | AU-U05 | L719 · L741 | Key đã xoá → 401 'API key has been deleted' | Không có key đã xoá để thử | Phát hành key test, xoá trên web rồi gọi GET /tags |
| 6 | AU-U06 | L720 · L741 | 403 'API key is no longer active' — chỉ khi dữ liệu không nhất quán; key bị 無効化 → 403 | Không dựng được trạng thái key này trên prd | Dev dựng dữ liệu key status=2 chưa hết hạn |
| 7 | AU-U07 | L720 · L741 | LOA đã xoá → 403 'Bot not found or not accessible' | Không xoá bot prd | Bot test riêng, phát hành key rồi xoá bot |
| 8 | AU-U08 | L514 | API連携 dùng được ở mọi gói kể cả gói free, không thu phí thêm | Bot 45545 là bot trả phí | Bot gói free phát hành key rồi gọi API |
| 9 | AU-U09 | L515 | Operator cần 主管理者 cấp quyền API連携 mới phát hành key được | Màn phân quyền web | Tài khoản 運用者 mở màn API連携 |
| 10 | AU-U10 | L610 | Không nhúng key vào phía client (khuyến nghị) | Khuyến nghị, không phải hành vi server | — |
| 11 | RQ-U01 | L590 · L592 | Docs JP chỉ có môi trường Production (không có Staging như hợp đồng 1.2.0 / docs VN) | Bộ test chỉ chạy prd theo phạm vi được giao | Gọi https://api-stg.lmes.jp/v1/tags bằng key staging (nếu staging mở cho khách) |
| 12 | PG-U01 | L644 | Phân trang offset: dữ liệu đổi giữa chừng có thể lặp / sót (khuyến nghị lọc trùng theo ID) | Khuyến nghị cho client, không phải khẳng định kiểm được | — |
| 13 | FR-U01 | L622 · L781 | Lọc ngày theo giờ JST ở ranh giới 00:00 | Không có friend kết bạn sát 00:00 JST | Friend test kết bạn 23:30–00:30 JST rồi lọc 2 ngày liền kề |
| 14 | FR-U02 | L799 · L800 | added_time của friend old = ngày LME lấy về (không phải ngày kết bạn LINE OA); new/old theo thời điểm kết nối | Chỉ kiểm được enum, không biết ngày thật | Đối chiếu màn 友だちリスト |
| 15 | FD-U01 | L903 | DATE dạng cũ (2002.06.21, 2026/1/5) được chuẩn hoá; POINT không parse được → null | Phụ thuộc dữ liệu cũ trên bot (FD-15 chỉ ghi nhận giá trị hiện có) | Dev dựng bản ghi DATE/POINT dạng cũ rồi gọi /friends/detail |
| 16 | MS-U01 | L1020 · L1174 · L1243 | Tag / scenario đã xoá và template thuộc thư mục đã xoá không có trong danh sách | Không có tool xoá trên prd trong phạm vi test | Xoá 1 tag / scenario / thư mục template test trên web rồi gọi lại API |
| 17 | MS-U02 | L1243 | Template nội bộ (gắn 一斉配信) không có trong /templates; thứ tự thư mục như màn hình (フォルダ未所属が先頭) | Không biết ID template nội bộ / thứ tự thư mục qua API | Lấy ID template của broadcast qua MCP rồi tìm trong /templates; đối chiếu màn テンプレート |
| 18 | MS-U03 | L1003 | Màn quản trị không hiển thị tag ID | Màn web | Mở màn タグ管理 |
| 19 | MS-U04 | L1177–L1179 | 3 số đếm = 購読中 / 読了済 / 途中で終了 của màn ステップ配信 (có realtime không) | Cần đối chiếu màn web | So /scenarios với màn ステップ配信 sau test SC-* |
| 20 | CV-U01 | L1589 · L1626 | last_message_date cập nhật khi staff trả lời tay; KHÔNG cập nhật khi 一斉配信 | Cần thao tác trên màn web (trả lời tay / tạo broadcast) | Trả lời tay friend 59907930 trên web, đọc lại /conversations; gửi 一斉配信 test rồi đọc lại |
| 21 | CVD-U01 | L1700 | Gói free: chỉ trả 180 ngày gần nhất | Bot 45545 là bot trả phí | Bot gói free có message > 180 ngày |
| 22 | CVD-U02 | L1736 | Friend chưa có hội thoại → 404 'Conversation not found' | Mọi friend của bot đều có hội thoại | Friend mới kết bạn chưa có message |
| 23 | CVD-U03 | L1690 | Message trước khi bật API và message staff gửi từ PC/iPhone đều nằm trong 100 tin | Cần biết thời điểm bật API / thiết bị gửi | Gửi tin từ app LME iPhone rồi đọc lại |
| 24 | PV-44 | L1416 · L1396 | preview_url trả 302 (redirect không được phép) → 422 'messages[0] preview_url returned HTTP 302 (redirects are not allowed for preview_url).' | URL thử (httpbin) trả 403 cho server LME nên không tạo được tình huống preview_url 302 | — |
| 25 | PV-U01 | L1378 · L1379 · L2396 | video / audio tối đa 200 MB | Không có file công khai > 200 MB đúng định dạng | Tự host file MP4 / M4A 201 MB |
| 26 | PV-U02 | L1416 | url không có Content-Length → GET đếm byte; presigned URL S3 (HEAD 403) → 422 HTTP 403 | Không có host phù hợp | Tự dựng host không trả Content-Length / presigned S3 |
| 27 | PV-U03 | L1416 | preview_url không có Content-Type → xét đuôi .jpg/.jpeg/.png | Không có host phù hợp | Tự dựng host |
| 28 | PV-U04 | L1362 · L1375 | Phía LINE: hiển thị tên/icon LINE OA (không 送信者プロフィール); http:// / preview > 1 MB có thể không hiển thị | Cần xem trên app LINE | Xem tin đã gửi trên LINE của friend 59907930 |
| 29 | PV-U05 | L1415 · L721 · L1535 | 403 quota_exceeded '月1000通の配信上限が超えました。' / 'LINEプランの配信上限に達しました。' | Không làm hết hạn mức trên prd | Bot gói free đã dùng 1.000 tin / LINE OA hết hạn mức |
| 30 | PV-U06 | L1415 · L1535 | 422 'Bot plan expired (over 7 days). Sending is disabled.' | Không có bot hết hạn > 7 ngày | Bot test hết hạn hợp đồng > 7 ngày |
| 31 | PV-U07 | L1415 · L1535 | 422 do 配信システム từ chối (error.message = nội dung hệ thống gửi) | Không biết input kích hoạt | Hỏi Dev điều kiện |
| 32 | PV-U08 | L1415 · L1535 · L1947 | Friend đã chặn LINE OA (block_status=blocked) → 422 'ブロックしていますので送信できません。' | Chỉ được gửi tới friend 59907930 (không chặn OA) | Friend test tự chặn LINE OA rồi gọi push |
| 33 | TV-U01 | L1503 | Nút trong template giữ action đã cấu hình; bấm trên LINE chạy như gửi từ màn quản trị | Cần bấm nút trên app LINE | Gửi template nút tới friend test rồi bấm |
| 34 | TV-U02 | L1535 | Template đơn rỗng: không bị chặn lúc nhận request, 200 rồi lỗi gửi | Không tạo được template đơn rỗng trong phạm vi test | Tạo template text rỗng trên web |
| 35 | DV-U01 | L1958 · L1085 · L2104 | IMAGE / FILE không cập nhật được qua /do_action | Ràng buộc an toàn cấm gửi set/clear tới field IMAGE/FILE (22/11: clear đã xoá file thật) | Tạo field IMAGE/FILE test riêng (không có dữ liệu thật), set/clear trên friend test |
| 36 | DV-U02 | L1086 · L1960 | SELECT chưa có option không ghi được qua API | Field ngoài 4 fixture → không gửi | Tạo field SELECT test không option rồi set |
| 37 | DV-U03 | L1959 | -2 携帯電話 / -3 メールアドレス nhận chuỗi bất kỳ (web kiểm định dạng) | Cấm ghi field built-in | Friend test riêng, set -3='abc' |
| 38 | DW-U01 | L1945 | Lỗi khi chạy cho 1 friend không dừng friend khác; thay đổi đã áp không rollback | Không tạo được lỗi riêng lẻ trong lúc chạy | Dev giả lập lỗi giữa chừng |
| 39 | DW-U02 | L1945 | Request lớn có thể lâu → khuyến nghị timeout ≥ 60 s | Khuyến nghị | — |
| 40 | DW-U03 | L1934 | handling_status không compare-and-set; không khoá với thao tác tay của staff | Cần thao tác đồng thời trên web | Staff đổi trạng thái trên web cùng lúc gọi API |
| 41 | DW-U04 | L1947 | 「何度でもアクション稼働」 chạy lại cả khi đang có tag; trong 1 request mỗi tag chạy tối đa 1 lần / friend | Fixture ACT là 1度のみ; không quan sát được số lần | Tag test cấu hình 何度でも |
| 42 | DW-U05 | L1947 | Tag đạt 人数上限: chạy 「上限到達時のアクション」 (1 lần / friend hoặc mỗi lần gọi) | Cần friend thứ 2 (chỉ được ghi friend 59907930) | Tag giới hạn có action + 2 friend test |
| 43 | DW-U06 | L1947 | friend_info có action (選択肢 / 年月日 / ポイント — POINT chạy khi bằng đúng giá trị, không phải vượt ngưỡng; 1回のみ) | 4 field fixture không gắn action | Field test có action, đổi giá trị nhảy qua ngưỡng |
| 44 | DW-U07 | L1947 | Friend đã chặn LINE OA: tag / friend_info / trạng thái vẫn áp, action của tag vẫn chạy, scenario.start/resume bị bỏ qua | Chỉ được ghi friend 59907930 (không chặn OA) | Friend test tự chặn LINE OA |
| 45 | DW-U08 | L1947 · L2105 | unblock friend đang chặn LINE OA (blocked) → block_status về normal nhưng tin vẫn không tới; block không đổi được 'blocked' | Không có friend test đang chặn OA | Friend test tự chặn LINE OA rồi gọi unblock |
| 46 | DW-U09 | L1947 | Tag có ステップ配信 chọn trực tiếp thắng action scenario cùng request; tag có action start scenario → không xác định | Không có fixture tag kèm scenario | Tag test cấu hình scenario |
| 47 | DW-U10 | L1947 | /do_action không kiểm hạn mức trước; chạm hạn mức giữa chừng vẫn 200, tin lỗi không hiện ở /conversations/detail | Cần bot gói free sát hạn mức | Bot free còn vài tin |
| 48 | DW-U11 | L1947 | Thay đổi qua API được ghi như chủ key thao tác trên màn quản trị (操作の記録) | Cần xem 操作履歴 trên web | Xem 操作履歴 của bot 45545 trong khung giờ chạy test |
| 49 | DW-U12 | L2105 | block: 1対1チャットで友だちからのメッセージを受け付けない | Cần friend gửi tin từ app LINE | Friend 59907930 nhắn khi đang bị block |
| 50 | SC-U01 | L1947 | Cùng friend + cùng scenario start > 10 lần / giờ → phần vượt bị bỏ qua (200) | Ràng buộc an toàn: tối đa 3 lần scenario.start | Friend test riêng, start cùng scenario 11 lần trong 1 giờ, đếm step0 |
| 51 | SD-U01 | L1384 | Token được thay bằng giá trị thật khi gửi ({name}, [FRIEND_INFO_*], [date…], [remain…]; friend chưa có giá trị → rỗng) | API chỉ cho xem bản lưu trước khi thay | Xem tin SD-04 / SD-T1 trên app LINE của friend 59907930 |
| 52 | SD-U02 | L1384 | URL trong text được rút gọn theo cài đặt bot / template | Cần xem tin trên LINE | Gửi text có URL, xem trên LINE |
| 53 | SD-U03 | L1398 · L1518 | Cài đặt 「返信時の自動確認済み変更」 không áp dụng cho tin API | Không biết bot đang bật hay tắt cài đặt | Bật cài đặt trên web rồi chạy lại SD-01 |
| 54 | SD-U04 | L1362 | Tin trong hàng đợi thường gửi tới LINE trong vài giây | Chỉ đo được thời điểm xuất hiện trong lịch sử (ghi ở note SC-01) | So thời điểm nhận trên app LINE |
| 55 | ID-U01 | L680 | Kết quả 2xx lưu ≥ 24 giờ rồi xoá định kỳ | Cần chờ 24 giờ | Gửi lại key ID-01 sau 24 giờ |
| 56 | ID-U02 | L680 | Lần đầu chạy > 60 s chưa xong → giải phóng key, gửi lại được thực thi | Không tạo được request treo > 60 s | Dev giả lập |
| 57 | ID-U03 | L680 · L731 | Lần đầu 5xx: không lưu, gửi lại được thực thi; có thể đã thực thi 1 phần | Không tái hiện được 500 cho POST hợp lệ | Dev giả lập |
| 58 | ID-U04 | L741 · L727 | 500 server_error dạng JSON 'Internal server error' | Không chủ động gây 500 (RQ-15 ghi nhận nếu gặp) | Dev giả lập |
| 59 | RL-U01 | L649 | Response 429 không hiện ở 送信エラー一覧 trên màn quản trị | Màn web | Mở 送信エラー一覧 sau RL-05 |
| 60 | RL-U02 | L650 | Thao tác trên màn quản trị không tính vào hạn mức; hạn mức không đổi theo gói | Cần thao tác web / bot gói khác | So Remaining trước/sau thao tác web; so key bot gói free |
| 61 | RL-U03 | L656 · L726 | Vượt 300 GET/phút → 429 'Rate limit exceeded: 300 requests/minute (read)' | Ràng buộc an toàn: không burst GET hàng trăm request | Môi trường riêng: 310 GET tuần tự trong 1 phút |

---

## 6. Tác động lên prd trong lúc test

| Hạng mục | Chi tiết |
|---|---|
| Tin đã gửi tới friend 59907930 | 22 tin theo bộ đếm của harness (trần 30; chi tiết `sent_log` trong `_restore.json`): `/messages/push`, `/messages/template`, step0 của `APIV1122_SC` và của 終了後シナリオ `APIV1122_SC2` · thêm các dòng log 「非表示しました」 / 「ブロックしました」 và bản ghi bắt đầu / dừng scenario trong lịch sử chat |
| Trạng thái friend 59907930 | Snapshot 03:22:58 → khôi phục 03:34: tag · friend_info fixture · 対応ステータス 2169601 · favorite · display · block · confirm_status (`unread`) — **so lại không còn chênh lệch** (`_restore.json`). Script webhook (02:39–02:56) cũng khôi phục OK |
| Còn lại trên friend 59907930 | `scenarios[]` có thêm lịch sử `APIV1122_SC` (`stopped`) / `APIV1122_SC2` (`completed`) — không còn step chờ gửi · các dòng log trong lịch sử chat |
| Webhook | Kênh LME đã gửi 3 request (tag C) tới requestbin bên thứ ba, có LINE user ID của friend 59907930 |
| Rate limit | 1 burst 70 POST `/do_action` không hợp lệ (422, không tác dụng phụ) lúc ~03:2x. Người khác dùng API ghi của bot 45545 trong phút đó có thể đã gặp 429 |
| Không đụng | Field IMAGE / FILE / built-in · friend khác 59907930 (chỉ đọc) · fixture ngoài `APIV1122_*` |
