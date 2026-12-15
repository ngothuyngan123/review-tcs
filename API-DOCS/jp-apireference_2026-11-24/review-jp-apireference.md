# Review docs JP 「L Message（エルメ）API/Webhook リファレンス」 (追記案 2026/11/23)

> Report tổng hợp cho Leader — **draft, chưa gửi đi đâu**. Gộp 3 câu hỏi vào 1 file: (1) docs JP ↔ docs VN `api_v1.3.0_1123.html` · (2) docs JP ↔ `spec-features/admin` hiện tại · (3) chạy test production theo docs JP (24/11/2026, 12:33 – 13:06 JST).
> Mỗi điểm có 2 cột (A) / (B) — **không tự chọn bên**. Cột `Quyết định Leader` để trống cho Leader ghi. **Leader đã chốt 24/11: JW-1 · JW-2 · JS-4 · JS-5 · JS-7 · JS-10 · JS-11 · JS-12 · JS-13 · JS-14 · JS-16 · JS-17 · JS-21 – JS-25 · JW-3** (spec admin đã cập nhật theo).

## Tóm tắt — trả lời 3 câu hỏi

| Câu hỏi | Trả lời ngắn |
|---|---|
| **1. Docs JP có mâu thuẫn với `api_v1.3.0_1123.html` không?** | **Có — 12 điểm** (`[MAJOR]` 6 · `[MINOR]` 5 · `[NIT]` 1) ở §1.1. Ngoài ra docs JP **tự mâu thuẫn 9 điểm** (§1.2) và có **37 quy tắc chỉ 1 bên ghi** (§1.3). So với bản VN trước, bản 1123 đã đóng 2 điểm: **JV-6** (Base URL bỏ `/v1`, giờ khớp JP) và **O-02** (bỏ câu "block chạy trước scenario" mà server đã bác) |
| **2. Docs JP có mâu thuẫn với `spec-features/admin` không?** | **Có — 50 điểm**: phần API 25 (`[BLOCKER]` 1 · `[MAJOR]` 6 · `[MINOR]` 15 · `[NIT]` 3) ở §2.1 · phần Webhook転送 25 (`[BLOCKER]` 2 · `[MAJOR]` 8 · `[MINOR]` 12 · `[NIT]` 3) ở §2.2. Spec admin từ lần trước chỉ đổi `staff-management` (không liên quan API) → kết luận giữ nguyên, chỉ dịch số dòng trích. **Leader đã chốt 24/11: 18 / 50** — JW-1 · JW-3 (spec theo docs JP) · JW-2 (spec theo server) · JS-5 (web = API; spec + câu ngoặc docs JP sửa) · JS-7 (spec theo docs JP) · JS-10 (web chặn không xoá 対応ステータス; spec theo docs JP) · JS-11 (bác — không so màn web) · JS-14 (ポイント chạy khi bằng đúng; spec theo docs JP) · JS-4, JS-12, JS-16, JS-17, JS-21 – JS-25 (bỏ khỏi mâu thuẫn) → spec admin đã update. JS-7, JS-10, JS-14, JW-1, JW-3 hết mâu thuẫn, JS-4, JS-11, JS-12, JS-16, JS-17, JS-21 – JS-25 bỏ (chuyển §2.3); JS-13 chưa verify (chuyển §3.5); còn 32 chờ chốt |
| **3. Test production cho docs JP** | **605 test API (933 request) + 11 bước webhook**. Khớp docs **486** · lệch **30 test = 20 điểm** (`[BLOCKER]` 1 · `[MAJOR]` 7 · `[MINOR]` 11 · `[NIT]` 1) ở §3.1 · thăm dò 24 · không verify được 61 · bỏ qua 4. Webhook: **0 / 10 thao tác qua `/do_action` được forward** (W-01, `[BLOCKER]`) + 1 điểm mới **W-08** (giá trị field PDF trong webhook là đường dẫn tương đối). **Server không đổi hành vi so với lần chạy sáng 24/11** — mọi điểm lệch vẫn còn. Đã khôi phục friend 59907930 về trạng thái ban đầu (so lại không chênh lệch) |

### Điểm nặng nhất — cần Leader / WSSJ chốt trước

| Mã | Mức | Nội dung | Phần |
|---|---|---|---|
| **JW-2 · W-01** | `[BLOCKER]` | Docs JP L2210 và spec admin (`webhook-relay` §2.8.2 L377) đều nói thao tác tag / friend_info qua Public API `/do_action` được forward. **Chạy thật 2 lần: 0 / 10**. Tag do 「タグ追加時アクション」 gắn thì có forward. **Leader chốt 24/11: qua Public API không forward là đúng** → đã update spec; docs JP L2210 cần sửa | §2.2 · §3.3 |
| **JW-1** | `[BLOCKER]` | Docs JP nói kênh LINE公式アカウントデータ転送 có `X-Lme-Signature`; spec admin (FA-047 §1.2, BR-20, BR-44): kênh LINE không ký. Bên nhận làm theo docs sẽ từ chối 100% request kênh LINE. Chưa kiểm được header kênh LINE. **Leader chốt 24/11: kênh LINE có `X-Lme-Signature`** → đã update spec, hết mâu thuẫn. Còn rủi ro triển khai: code chưa chắc gửi header (W-14) | §2.3 · §3.3 |
| **JS-1 · L-01** | `[BLOCKER]` | `value` TEXT 「任意の文字列」 (L1959) — server: > 500 ký tự trả **200 nhưng không lưu**, client không biết mất dữ liệu | §2.1 · §3.1 |
| JV-1 · JV-2 | `[MAJOR]` | Xử lý 409 `conflict` và gửi lại sau 5xx: JP và VN hướng dẫn ngược nhau → nguy cơ gửi trùng tin / cộng điểm 2 lần | §1.1 |
| JV-3 · JV-102 · JV-103 · JV-104 | `[MAJOR]` | `scenario.stop` dừng 1 hay tất cả · `last_message_date` không đổi khi ステップ配信 / tin API · friend bị chặn có trong `display` mặc định · URL media tương đối | §1.1 · §3.2 |
| L-05 · L-06 · L-07 · L-08 | `[MAJOR]` | Rate limit không đếm theo LOA · có lỗi trả HTML thay vì JSON · POINT tràn số 32-bit · `/friend-info-fields` lặp trang, mất field chuẩn | §3.1 |

## 0. Nguồn và phạm vi

| Hạng mục | Giá trị |
|---|---|
| Docs được review (JP) | `spec-features/api-public/docs/L_Message（エルメ）API_Webhook_リファレンス_株式会社ミショナ.html` — 「L Message（エルメ）API/Webhook リファレンス」, bản **現行仕様への追記案・変更点表示版（2026/11/23）** (L380). Docs không ghi số version → folder đặt theo tên `jp-apireference_<ngày>`. Chỉ xét nội dung **sau khi sửa** (bỏ chữ gạch `del` và mẫu code cũ). `L<n>` của JP = số dòng trong file HTML này |
| So với (VN) | `spec-features/api-public/docs/api_v1.3.0_1123.html` — 「Đặc tả chi tiết LME Public API v1 (Phase 1)」 bản 1.3.0 (21/11/2026). `L<n>` của VN = số dòng trong file HTML này. Docs VN không có phần Webhook → JP §7 chỉ so với spec admin (Phần 2) |
| So với spec | `spec-features/admin/**` hiện tại (reverse-engineer từ code, **không phải oracle** — rule chỉ có ở spec ghi "cần kiểm chéo"). Không dùng hợp đồng `api-public/public-api-spec.md` 1.2.0, `webhook/forward-contract-spec.md`, catalog, kho TC làm căn cứ mâu thuẫn |
| Test production | `https://api.lmes.jp/v1` · bot 45545 (`StepDuy1`, bot QA dùng chung) · chỉ gửi tin / ghi dữ liệu vào friend **59907930** và fixture `APIV1122_*` · key đọc từ `.env`, không ghi vào file nào |
| Cách đọc docs | Bản text sinh bằng `scripts/api_docs_extract.py text` (không đọc thẳng HTML, không chạy JS trong file) |
| Bằng chứng chạy thật | Thư mục [_evidence/](_evidence/) cạnh file này — output máy của script test, không phải report (xem §3.0) |
| Không làm | Không gửi câu hỏi cho WSSJ / dev · không ghi Redmine / Studio · không sửa docs HTML / `public-api-spec.md` · không WebFetch `lme.jp/manual` · cột `Quyết định Leader` để trống |

### 0.1 Input đổi gì so với lần review 23–24/11 (sáng)

| Input | So với lần trước | Ảnh hưởng tới report |
|---|---|---|
| Docs JP | **Không đổi** — cùng file, cùng số dòng (đã kiểm L540, L1589, L1690, L1959…) | Mọi `L<n>` JP của lần trước vẫn đúng |
| Docs VN | Lần trước so với `api-detail-spec_vi_new.html`. Bản `api_v1.3.0_1123.html` khác bản đó **đúng 3 chỗ**: **L140** Base URL `https://api.lmes.jp/v1` → `https://api.lmes.jp` · **L229 – L230** bảng Base URL production / staging bỏ `/v1` · **L1648** bỏ câu 「block.block chạy trước scenario — … scenario.start / resume cho friend vừa bị chặn bị bỏ qua (không báo lỗi)」 | **JV-6 đóng** (Base URL VN giờ khớp JP L592 / L596; đường dẫn VN L428 – L439 vẫn mang `/v1` → ghép ra `https://api.lmes.jp/v1/...` đúng). **O-02 đóng** (VN bỏ câu đã bị live F-02 bác; giờ cả 2 bản cùng im lặng → chuyển sang §1.4). Số dòng VN còn lại không đổi |
| spec-features/admin | Từ lần trước chỉ `staff-management/*` đổi (dòng 「招待中 (…まで有効)」 cho lời mời chưa chấp nhận — Leader chốt 24/11) | Không đổi kết luận nào. Chỉ dịch số dòng trích ở JS-9, JW-25, Phụ lục A: L293 – L307 → **L297 – L311**, L717 – L719 → **L722 – L724**, L189 → **L193**, L714 → **L719**, L1045 → **L1050** |
| Production | Chạy lại toàn bộ bộ test ngày 24/11 chiều (Phần 3) | Cột "Lần 1 → Lần 2" ở §3 cho biết điểm nào server đã đổi |

### 0.2 Mức độ

`[BLOCKER]` mất dữ liệu / sai quyền / mất event mà client không biết · `[MAJOR]` client code theo docs sẽ làm sai hành vi · `[MINOR]` sai chi tiết, client vẫn dùng được · `[NIT]` câu chữ. Mỗi điểm có 2 cột (A) / (B) — **không tự chọn bên**, Leader chốt.

## 1. Câu 1 — Docs JP ↔ docs VN `api_v1.3.0_1123.html`

> Phạm vi: phần API (JP §1 – §6, §8). JP §7 Webhook転送 không so vì docs VN không có phần Webhook (đối chiếu ở §2.2).
> Cột `Live prd 22/11 (theo docs VN)` dẫn kết quả lần chạy 22/11 theo docs VN ([../v1.3.0_2026-11-22/03-live-verify-prd.md](../v1.3.0_2026-11-22/03-live-verify-prd.md)). Kết quả chạy theo docs JP 24/11 ở §3.2.

| Mục | Số điểm | Ghi chú |
|---|---|---|
| §1.1 Mâu thuẫn JP ↔ VN | 12 | `[MAJOR]` 6 · `[MINOR]` 5 · `[NIT]` 1. Đã đóng so với bản VN trước: JV-6 (Base URL) |
| §1.2 JP tự mâu thuẫn | 9 | `[MAJOR]` 1 · `[MINOR]` 6 · `[NIT]` 2 |
| §1.3 Quy tắc chỉ 1 bên ghi | 37 | 17 dòng §1 – §4, §8 + 20 dòng §5 – §6. Đã bỏ O-02 (VN 1123 không còn câu này) |
| §1.4 Cả 2 bản cùng lệch server | 12 | Không tính vào số mâu thuẫn |

### 1.1 Mâu thuẫn JP ↔ VN 1123

| ID | Mức | Mục | Chỗ A — JP | Chỗ B — VN | Mâu thuẫn là gì | Live prd 22/11 (theo docs VN) | (A) JP đúng → sửa VN | (B) VN đúng → sửa JP | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|---|
| JV-1 | `[MAJOR]` | Idempotency — xử lý 409 `conflict` (gộp JV-101 của phần §5–§6; agent đề xuất BLOCKER, hạ MAJOR vì chỉ xảy ra khi client tự đổi body lúc gửi lại) | L731 §2.8 「エラーコードごとの再試行」: 「409 conflict \| しない。同じ操作の再送であれば、初回と同一のボディを送信する（新しいキーは別の操作にのみ使用…）」 (cùng ý ở L680 bảng 「処理済み・異なる内容」 và bullet 「同じ操作の再送」) | L324 §2.6 Status code & mã lỗi: 「409 \| conflict \| Xung đột idempotency \| Không — dùng key mới」 | Gặp 409 `conflict`: JP bảo giữ key cũ, gửi lại đúng body gốc (key mới chỉ cho thao tác khác); VN bảo đổi sang key mới. Làm theo VN khi lần đầu đã thành công → thao tác chạy lần 2 (gửi trùng tin / cộng điểm 2 lần) | 22/11 §3 Idempotency: body khác **hoặc chỉ khác khoảng trắng JSON** → 409 `conflict` (tức 409 xảy ra cả khi client serialize lại JSON của cùng thao tác) | Sửa VN L324 cột Retry: "Không. Nếu là gửi lại cùng thao tác → gửi lại đúng body gốc (byte-by-byte) với key cũ; key mới chỉ dùng cho thao tác khác" | Sửa JP L731 + L680: bỏ chỉ dẫn giữ key cũ, ghi "dùng key mới" — kèm cảnh báo gửi trùng nếu lần đầu đã thực thi |  |
| JV-2 | `[MAJOR]` | Idempotency — gửi lại sau 5xx (gộp JV-105) | L680 §2.6 bullet 「5xx の後の再送」: 「直近の履歴にメッセージが見当たらない場合でも、未処理とは判断できません。処理結果を確認できない場合は、自動で再送しないでください。」 | L417 §2.9 bảng Hành vi khi gửi lại: 「Riêng lỗi 500 với POST: … với /messages/*, kiểm tra /conversations/detail trước khi gửi lại.」 (lặp lại ở L974) | VN coi "không thấy tin trong /conversations/detail" là đủ để gửi lại; JP nói không thấy tin vẫn chưa chứng minh chưa xử lý và cấm tự động gửi lại | 22/11 §3 push/template: có request 200 mà tin **không có trong lịch sử** (token vượt giới hạn sau khi thay · edited_content > 5.000) → "không thấy" ≠ "chưa gửi". 22/11 §4 #18: chưa tái hiện được 500 cho POST | Sửa VN L417 + L974: thêm "không thấy trong /conversations/detail chưa chứng minh chưa gửi; không xác nhận được thì không tự động gửi lại"; mở rộng cho /do_action (kiểm /friends/detail) | Sửa JP L680: bỏ câu cấm tự động gửi lại, cho phép gửi lại khi /conversations/detail không có tin |  |
| JV-3 | `[MAJOR]` | `scenario.stop` có dùng `scenario_id` không | L540 §1.4 用語: 「scenario \| ステップ配信。scenario_id で開始／停止／再開を指定します。」 (cùng ý L1175 §4.3: 「開始／停止の操作に使用するステップ配信ID」) | L216 §1 Phạm vi một API key: 「Ngoại lệ — ID sai bị bỏ qua, response vẫn 200: … scenario_id gửi kèm scenario.stop」 + L2120 §8: 「scenario.stop: dừng tất cả scenario của friend, không chỉ scenario truyền trong scenario_id.」 | JP §1.4/§4.3: stop chỉ định bằng `scenario_id` (dừng đúng scenario đó); VN: stop bỏ qua `scenario_id`, dừng mọi scenario đang chạy của friend | 22/11 §3 /do_action: 「stop dừng tất cả (ID sai không 404)」 | Sửa VN L216 + L2120 (+ L892): stop chỉ dừng scenario truyền vào; ID sai → 404 | Sửa JP L540 + L1175: "start／resume は scenario_id で指定。stop は配信中のすべてを停止（scenario_id 不要）" — khớp chính JP §6 L1961 |  |
| JV-102 | `[MAJOR]` | §5.3 /conversations — `last_message_date` | L1589 (khung カンバセーション一覧の状態と更新日時): 「last_message_date はスタッフの手動返信で更新されます。一斉配信とステップ配信では更新されません。」 (L1626: 「同期の基準には使用しないでください」) | L1242 Object Conversation: 「last_message_date … Thời điểm tin nhắn cuối, +09:00.」 (L1209: sắp "theo tin nhắn cuối mới nhất") | VN: thời điểm tin nhắn cuối (mọi loại tin); JP: 一斉配信 / ステップ配信 không cập nhật field này, không được dùng làm mốc đồng bộ | — (CV-ORD-01 chỉ kiểm thứ tự sắp xếp, chưa kiểm broadcast / scenario) | Sửa VN L1242: thêm "không cập nhật khi 一斉配信 / ステップ配信, không dùng làm mốc đồng bộ" | Sửa JP L1589 + L1626: bỏ câu "一斉配信とステップ配信では更新されません" |  |
| JV-103 | `[MAJOR]` | §5.3 /conversations — `display_status` và friend bị chặn | L1589: 「display_status=all で非表示やブロックの友だちも取得対象に含められます。」 | L1222 Query parameter: 「display_status — display = đang hiển thị, hidden = đã ẩn, all = cả hai. Mặc định display」 | JP ngụ ý mặc định (display) không có friend bị chặn, phải dùng all; VN: filter chỉ theo ẩn / hiện, không liên quan trạng thái chặn | 22/11 §3 /conversations (CV-DS-01: all = display ∪ hidden, không giao; FR-SCOPE-01: hội thoại blocked / block không nằm trong 3 hội thoại hidden → có trong display mặc định) — khớp VN | Sửa VN L1222: ghi display mặc định loại friend chặn OA / bị LME chặn | Sửa JP L1589: bỏ 「やブロック」 (JP L1607 tự định nghĩa all = 両方 display + hidden) |  |
| JV-104 | `[MAJOR]` | §5.4 /conversations/detail — URL media (JP còn tự mâu thuẫn L1690 ↔ L1778 — gộp JJ-102) | L1690 (khung 直近100件の数え方と添付ファイル): 「画像など、URLで返す添付データには、ドメインからファイル名までを含む完全なURLが返ります。」 | L1594 Lưu ý khi xử lý data: 「một số bản ghi cũ trả đường dẫn bắt đầu bằng /msg_template/… (thiếu host)」 | JP: luôn là URL đầy đủ có domain; VN: có bản ghi trả đường dẫn tương đối, client phải tự ghép host | F-13: gặp URL tương đối thật (`/ext-media-step/…`, `/ext-media/…`), không gặp `/msg_template/` | Sửa VN L1594: bỏ cảnh báo URL tương đối | Sửa JP L1690: bỏ câu "完全なURLが返ります" (JP L1778 đã nói giống VN — xem JJ-102) |  |
| JV-4 | `[MINOR]` | 404 khi ID thuộc LOA khác — có ngoại lệ không | L722 §2.8 エラーレスポンス: 「404 \| not_found \| … または指定したリソースが別のLOAに属している場合」 — không nêu ngoại lệ | L216 §1: 「Ngoại lệ — ID sai bị bỏ qua, response vẫn 200: friend không thuộc bot trong lmessage_friend_ids của /do_action (khi còn ít nhất 1 friend hợp lệ); scenario_id gửi kèm scenario.stop; handling_status_id gửi kèm handling_status.detach.」 | JP: ID thuộc LOA khác luôn 404; VN: 3 trường hợp trả 200 và lặng lẽ bỏ qua ID | 22/11 §3 /do_action: friend lạ bị bỏ qua · stop ID sai không 404 · detach ID kèm bị bỏ qua | Sửa VN L216: bỏ 3 ngoại lệ, mọi ID lạ → 404 | Sửa JP L722: thêm 3 ngoại lệ (JP §6 L1945, L1961 đã ghi 2/3; detach chưa ghi) |  |
| JV-5 | `[MINOR]` | Key ở trạng thái 無効 → 401 hay 403 | L720 §2.8: 「403 \| forbidden \| 対象へのアクセス権限がない \| APIキーが無効化されている、…」 | L253 §2.2 Vòng đời key: 「Hết hạn (kể cả khi LME đã chuyển key sang 無効) \| 401 "API key expired"」; L321 403 chỉ có "Key read gọi POST, bot đã xoá" | JP đưa "key bị 無効化" làm nguyên nhân thường gặp của 403; VN nói key hiện 無効 (do hết hạn) trả 401, còn 403 `API key is no longer active` chỉ khi dữ liệu key không nhất quán | 22/11 §3 Xác thực: key hết hạn → 401 `API key expired` (GET + POST). 22/11 §4 #7: 403 `no longer active` chưa verify | Sửa VN L253: key 無効 → 403 | Sửa JP L720: bỏ 「APIキーが無効化されている」 hoặc thêm 「データ不整合時のみ」 như chính JP L741 |  |
| JV-7 | `[MINOR]` | Chỉ định friend bằng `line_friend_id` ở đâu (gộp JJ-106) | L509 §1.2: 「いずれのケースでも、対象の友だちは lmessage_friend_id または line_friend_id で指定します。」 | L483 Object FriendSummary: 「lmessage_friend_id … Friend ID của LME — dùng cho mọi endpoint khác.」; `id_type` chỉ có ở /messages/push (L967), /messages/template (L1082) | JP §1.2: mọi use case (tag, friend info, scenario qua /do_action, xem chi tiết friend) đều chỉ định được bằng `line_friend_id`; VN: chỉ /messages/* nhận `line_friend_id` | 22/11 §3 /friends/detail: 400 đúng message (VN L640: truyền U… → 400) | Sửa VN: cho /friends/detail, /do_action nhận `line_friend_id` (thêm `id_type`) | Sửa JP L509: chỉ /messages/* nhận `line_friend_id` qua `id_type` — khớp chính JP L536, L566 |  |
| JV-8 | `[MINOR]` | `/friends/detail` `scenarios[]` gồm những gì | L870 §3.2: 「1人の友だちの詳細情報（タグ、友だち情報、**配信中の**ステップ配信）を取得します。」 | L611 `data.friend.scenarios[]`: 「Scenario friend đã tham gia.」 + L635 status `following` / `completed` / `stopped` | JP mô tả chỉ trả scenario đang chạy; VN trả mọi scenario friend từng tham gia (cả đã xong / đã dừng) | 22/11 §3 /friends/detail: scenario status đủ 3 giá trị | Sửa VN L611 + L635: chỉ scenario đang chạy | Sửa JP L870: 「参加したステップ配信」 — khớp chính JP L904 |  |
| JV-9 | `[MINOR]` | `quota_exceeded` — gói LME trả phí có trần tháng không (gộp JV-106) | L721 §2.8: 「403 \| quota_exceeded \| 配信通数の上限に到達 \| **L Messageのプラン**（無料プランは月1,000通）、またはLINE公式アカウントのプランの配信上限」 | L980 Cách tính hạn mức gửi tin: 「Bot gói trả phí của LME không bị giới hạn 1.000 tin/tháng.」; L322 chỉ nêu "Gói free vượt 1.000 tin/tháng" | JP nói chung "gói L Message" có trần 配信通数 (gói free chỉ là ví dụ); VN chỉ gói free của LME có trần | — (22/11 §4 #11, #12 chưa verify) | Sửa VN L322 + L980: nêu trần tháng của gói LME trả phí | Sửa JP L721: 「L Messageの無料プラン（月1,000通）」 |  |
| JV-10 | `[NIT]` | Nhóm "ghi" có PUT / DELETE | L608 §2.2 権限スコープ: 「書き込みAPI（POST/PUT/DELETE）」; L657 §2.5: 「書き込み（POST/PUT/DELETE）\| 60リクエスト／分」 | L246 §2.2: 「read \| Chỉ GET」; L354 §2.7: 「Ghi \| POST \| 60 request / phút / bot」 | JP có PUT/DELETE trong nhóm ghi; VN chỉ POST (v1 không có endpoint PUT/DELETE — chính JP L553–L566 cũng chỉ GET/POST) | F-14: `DELETE /v1/tags` → 400 Content-Type (thiếu header) / 404 `Endpoint not found` | Sửa VN: thêm PUT/DELETE vào nhóm ghi | Sửa JP L608 + L657: chỉ POST |  |

### 1.2 Docs JP tự mâu thuẫn

> Các cặp JP tự mâu thuẫn đã nằm ở §1.1 không đếm lại: L540 / L1175 ↔ L1961 (JV-3) · L722 ↔ L1945 / L1961 (JV-4) · L720 ↔ L741 (JV-5) · L509 ↔ L536 / L566 / L1710 / L1953 (JV-7) · L870 ↔ L904 (JV-8) · L608 / L657 ↔ L553–L566 (JV-10) · L1690 ↔ L1778 (JV-104).

| ID | Mức | Mục | Chỗ A — JP | Chỗ B — JP | Mâu thuẫn là gì | Live prd 22/11 (theo docs VN) | (A) Chỗ A đúng → sửa Chỗ B | (B) Chỗ B đúng → sửa Chỗ A | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|---|
| JJ-101 | `[MAJOR]` | §5.1 gửi hàng loạt ↔ §6.1 tác dụng phụ ステップ配信 | L1364: 「同じ内容を複数の友だちに送る場合：…ステップ配信を作成し、/do_action の scenario（start）で開始してください。」 | L1947: 「start／resume は配信中の他のステップ配信を停止し、送信待ちのステップを削除します。」 | Cách gửi hàng loạt JP khuyên sẽ âm thầm dừng ステップ配信 đang chạy của từng friend, nhưng khuyến nghị không cảnh báo | 22/11 §3 DW-SC-03 (start scenario khác → dừng mọi scenario đang nhận) — hành vi L1947 đúng | Giữ khuyến nghị L1364 → thêm cảnh báo tác dụng phụ ngay tại L1364 | L1947 là hành vi chuẩn → bỏ hoặc thu hẹp khuyến nghị L1364 (chỉ dùng cho friend không có ステップ配信 đang chạy) |  |
| JI-1 | `[MINOR]` | Tra `lmessage_friend_id` từ LINE Friend ID | L872 §3.2: 「LINE Friend IDしか分からない場合は、先に /friends で対象の lmessage_friend_id を特定してください。」 | L776–L782 §3.1 Input: filter chỉ có `line_names`, `tag_ids`, `emails`, `added_date_*` | JP chỉ cách tra theo LINE Friend ID qua /friends, nhưng /friends không có filter theo LINE Friend ID (chỉ còn cách duyệt hết danh sách) | — | Thêm filter `line_friend_ids` cho /friends | Sửa L872: "duyệt /friends và so `line_friend_id`" (VN L592 hướng dẫn tra theo email) |  |
| JI-2 | `[MINOR]` | `page` / `limit` sai kiểu ở /handling-statuses | L741 §2.8 lỗi chung: 「400 invalid_request \| Parameter 'page' has an invalid format … \| 一覧取得APIで page／limit が整数でない」 | L1292 §4.5: 「本APIはパラメータを受け付けません。page／limit を指定しても無視されます。」 | `/handling-statuses?page=abc`: theo A → 400; theo B → bị bỏ qua, trả 200 (VN L319 ↔ L1605 mơ hồ y hệt) | 22/11 §3 phân trang: 「/handling-statuses bỏ qua page/limit」 — không ghi rõ đã thử giá trị không phải số | Sửa L1292: thêm "giá trị không phải số → 400" | Sửa L741: thêm "/handling-statuses を除く" |  |
| JI-3 | `[MINOR]` | Media `url` bắt buộc HTTPS? (gộp JJ-107) | L2394 §8.2 制限値: 「/messages/push \| メディアURL \| 最大2,000文字 / HTTPS（TLS 1.2以上）」 | L1375 + L1395 §5: 「url：APIの検証では http:// も受け付けます」 (chỉ `preview_url` là HTTPS のみ) | Bảng 制限値 ghi HTTPS như giới hạn API; §5 nói API nhận `http://` cho `url`, chỉ `preview_url` mới bắt HTTPS (VN L1810 nói như §5) | 22/11 §3 push: `preview_url` http → lỗi đúng message; F-09: `url` http→https cùng host → 200 | Sửa §5: `url` http → 422 | Sửa L2394: 「url：HTTPS 推奨（http:// も受付）/ preview_url：HTTPS のみ」 |  |
| JJ-103 | `[MINOR]` | §5.4 dạng `data` của scenario | L1727: 「array [{type, content}]：template、broadcast、event、action、scenario」 (L1764 cùng ý) | L1750: 「scenario（開始の記録）… array（[{scenario_name, start_day, start_time}]）」 | L1727 / L1764 nói mọi phần tử mảng scenario là {type, content}; L1750 có phần tử dạng {scenario_name, start_day, start_time} | 22/11 §3 DW-SC-01 (bản ghi bắt đầu dạng [{scenario_name…}]) — L1750 đúng | Sửa L1750: bỏ dạng {scenario_name…} | Sửa L1727 + L1764: thêm dạng {scenario_name, start_day, start_time} (VN L2073 đã ghi 2 dạng; VN L1545 cùng lỗi như JP L1764) |  |
| JJ-104 | `[MINOR]` | §5.4 message_type của tin action khi trả lời form | L1752: 「action：アクション（リッチメニュー、ボタン、フォーム回答など）による送信」 | L1763: 「unknown：未分類（現在はフォーム回答時のアクションによる送信を含む）」 | Tin gửi bởi action khi trả lời form được xếp vào cả action lẫn unknown | 22/11 §4 #42 (không gặp unknown) | Sửa L1763: bỏ "フォーム回答時のアクションによる送信" | Sửa L1752: bỏ "フォーム回答" (VN L1526 / L1541 cùng lỗi) |  |
| JJ-105 | `[MINOR]` | §6 unblock friend đang chặn OA | L1947: 「(block_status = "blocked")に unblock を実行しないでください。状態が normal に戻りますが…」 | L2105: 「block は…友だちによるLINE公式アカウントのブロック（block_status = "blocked"）は変更できません。」 | L1947: unblock đổi được blocked → normal; L2105: block không đổi được block_status = "blocked" | 22/11 §4 #34 (chưa verify) | Sửa L2105: "LINE側のブロックは解除できない（block_status は normal に変わる）" | Sửa L1947: bỏ "状態が normal に戻ります" |  |
| JI-4 | `[NIT]` | Format `request_id` trong ví dụ | L695 §2.7 ví dụ: 「"request_id": "req_20260730_001"」 | L704 §2.7: 「形式は req_YYYYMMDD_xxxxxxxx」 | Đuôi ví dụ 3 ký tự, format quy định 8 ký tự hex | 22/11 §3 Response & header: `req_YYYYMMDD_8hex` | Sửa L704 format | Sửa L695 ví dụ thành 8 hex (VN L277 `req_20261116_7a001357`) |  |
| JI-5 | `[NIT]` | Danh sách API Phase 1 | L519 §1.3 「API：友だちの一覧／詳細の取得、タグをつける／外す、友だち情報の更新、ステップ配信の開始／停止、メッセージ送信、テンプレートの取得、カンバセーションの取得。」 | L504 §1.2 (CRM: 「対応ステータスの更新」) · L541–L542 §1.4 (/do_action `handling_status`, `confirm_status`) · L561, L566 §1.5 | Danh sách Phase 1 thiếu đổi 対応ステータス, block / favorite / confirm_status và lấy danh sách 対応ステータス, trong khi §1.2/§1.4/§1.5 nói là có | 22/11 §3 /do_action: handling_status, block, favorite, confirm chạy được | Bỏ các thao tác đó khỏi §1.2/§1.4/§1.5 | Bổ sung L519 |  |

### 1.3 Quy tắc chỉ có ở 1 bên (ảnh hưởng cách client gọi API)

#### 1.3.1 Phần §1–§4, §8

| Bên có | L<n> + trích | Bên kia im lặng ở | Hệ quả |
|---|---|---|---|
| VN | L230 §2.1 「Staging \| https://api-stg.lmes.jp」 (+ L236 prefix `lme_live_sk_` giống mọi môi trường · L336 key môi trường khác → `Invalid API key` · L956 「thử nghiệm trên staging trước」) | JP L590–L596 §2.1 chỉ có Production | Client đọc JP không có môi trường thử → test thẳng prd (tin gửi không thu hồi được); hoặc VN hứa staging mà hợp đồng JP không có |
| VN | L980 「1 request gửi thành công = 1 tin, dù request có 1 hay 5 phần tử… Nếu toàn bộ message trong request gửi lỗi, tin đó được hoàn lại」 · L981 gói LINE OA: ≤ 5 message = 1 lần gọi · L985 reset 00:01 ngày 1 (JST), 配信数アラート ở 500 / 1.000 · L2122 | JP §1.3 L514 「配信通数の制限」, §2.8 L721 「月1,000通」 — không nói cách đếm | Client theo JP ước tính hạn mức theo số message object → lệch tới ×5 so với thực tế |
| VN | L272 §2.4 「Mọi response (kể cả lỗi) là JSON UTF-8」 | JP §2.7–§2.8 (L691–L741) không cam kết | Live F-07, F-15: có response HTML (500 Apache khi body bị cắt, 414 khi URL > 8 KB) → client parse JSON theo VN sẽ lỗi |
| VN | L307–L309 §2.5 X-RateLimit-* 「Mọi response /v1」 | JP L666 chỉ nói 「401／403 の応答にも含まれます」 | Live F-07, F-15, P-09: có response thiếu X-RateLimit-* → client đọc header theo VN gặp null |
| JP | L650 §2.5 「再送したリクエストも1リクエストとして数えます」 | VN §2.7 L357–L361 | Retry / replay idempotency vẫn trừ hạn mức ghi 60/phút → vòng retry có thể tự gây 429 |
| JP | L650 §2.5 「上限値は契約プランによって変わりません」 | VN §2.7 L351–L361 | Client VN không biết gói trả phí có hạn mức cao hơn không |
| JP | L650 §2.5 「管理画面での操作はカウントに含まれません」 | VN §2.7 L357–L361 | Client VN không biết thao tác web có ăn chung 300/60 không |
| JP | L649 §2.5 「429 の応答は管理画面の送信エラー一覧には表示されません」 | VN §2.7 L360 | Client không giám sát 429 qua màn LME được, phải tự log |
| JP | L515 §1.3 「運用者アカウントで…主管理者が当該運用者にAPI連携・Webhook転送の権限を付与する必要があります。権限がない場合、APIキーの発行…はできません。」 | VN §2.2 L236 | Operator không phát hành được key mà tài liệu VN không giải thích lý do. **Leader 24/11 (JS-7): rule JP đúng → gợi ý VN 1123 thêm vào §2.2 cạnh L236:** "Tài khoản 運用者 chỉ dùng được màn API連携 / Webhook転送 khi 主管理者 cấp quyền 「API連携」 / 「Webhook転送」 ở màn phân quyền nhân viên. Không có quyền thì không phát hành được API key và không cài đặt được Webhook転送." |
| JP | L514 §1.3 「API連携とWebhook転送はフリープランを含む全プランで利用でき、連携機能の追加料金はありません」 | VN §1 L203–L216 | Client VN không biết gói free dùng được API / không mất phí |
| JP | L1003 §4.1 「管理画面にはタグIDが表示されません。タグIDは本API（GET /v1/tags）で取得してください。」 | VN L743 | Client VN đi tìm tag ID trên màn hình LME |
| JP | L786 §3.1 「同一フィルタ内に複数の値を指定した場合（カンマ区切り、**またはパラメータの繰り返し指定**）は、OR条件」 | VN L468 (+ L269) chỉ nói CSV | Client VN không biết `tag_ids=101&tag_ids=102` được hỗ trợ, hoặc đoán chỉ giá trị cuối có hiệu lực |
| JP | L601 §2.2 「新しいキーは発行後すぐに利用でき、古いキーも有効期限まで引き続き利用できます」 | VN L257 (chỉ có các bước xoay vòng) | Client VN không chắc key mới dùng ngay / key cũ còn chạy song song |
| VN | L400 §2.9 「GET bỏ qua header này」 (Idempotency-Key) | JP L681 | Client JP không biết gửi Idempotency-Key ở GET có lỗi không |
| VN | L402 §2.9 「Server không chặn ký tự khác」 | JP L684 (chỉ 推奨) | Client JP không biết ký tự ngoài khuyến nghị bị 400 hay được nhận |
| VN | L1153 /templates 「Template đã xoá trên LME bị xoá hẳn nên không còn trong danh sách.」 | JP L1243 (chỉ loại template thuộc 削除済みフォルダ) | Client JP không chắc template đã xoá có còn trong danh sách |
| VN | L2111–L2122 §8 「Hướng dẫn chuyển đổi từ tài liệu 1.2.0」 (messages[0] mới nhất · friend lạ bị bỏ qua · scenario.stop dừng tất cả · tag.add/remove không theo thứ tự khai báo · token bị thay · đếm hạn mức theo request…) | JP không có lịch sử / hướng dẫn chuyển đổi (L380 chỉ ghi 「現行仕様への追記案 · 変更点表示版」) | Client đã code theo bản cũ, đọc JP không biết điểm nào phải rà lại |

#### 1.3.2 Phần §5–§6

| # | Bên có | L<n> + trích | Bên kia im lặng ở | Hệ quả |
|---|---|---|---|---|
| O-01 | VN | L1648: 「Cuối cùng là thao tác scenario」 (L1978: 「áp sau cùng (sau tag)」) | JP L1945 実行順序 — không nêu vị trí ステップ配信 | Client đọc JP không đoán được thứ tự giữa scenario và block / friend_info |
| O-03 | VN | L1671: 「1–100 friend (đếm sau khi bỏ trùng)」 | JP L1953 / L1980 「101人以上」 | Client đọc JP có thể tự khử trùng thừa hoặc chờ 422; live §3 DW-IDS-03 (150 phần tử trùng → 200) khớp VN |
| O-04 | VN | L987: push 「Nếu có lỗi, không message nào được gửi」 (thứ tự friend → mảng → từng message) | JP L1415–L1416 | Client đọc JP không biết push là all-or-nothing → có thể gửi lại sai phần; live §3 khớp VN |
| O-05 | VN | L1095: template 「Có lỗi thì không template nào được gửi」 | JP L1535 (chỉ nói cho edited_content ở L1517) | Như O-04; live §3 (TPL) khớp VN |
| O-09 | VN | L983–L984: hạn mức kiểm lại lúc gửi; LINE OA vừa hết thì vẫn 200 rồi lỗi phía LINE | JP L1409 / L1415 | Client đọc JP coi 200 là còn hạn mức → mất tin mà không biết |
| O-10 | VN | L1664: /do_action 「mỗi lần gửi do action kích hoạt … tính 1 tin cho mỗi friend — 100 friend × 1 template = 100 tin」 | JP L1947 配信上限 | Client đọc JP ước tính sai hạn mức khi chạy action hàng loạt |
| O-11 | VN | L1973: start_from > ngày step cuối → scenario completed, 終了後シナリオ chạy ngay, bỏ qua điều kiện ngày / giờ (khác web) | JP L1962 start_from | Client đọc JP không lường scenario kế tiếp tự chạy và gửi tin; live §3 DW-SC-06 khớp VN |
| O-12 | VN | L1982: 「scenario của tag thường thắng … Step gửi ngay của scenario bị bỏ vẫn có thể đã được gửi」 | JP L1947 「事前に確定できません」 | Client đọc JP không biết có thể đã có tin gửi đi từ scenario "thua" |
| O-13 | VN | L1810: URL 「còn hiệu lực ít nhất tới khi friend mở message (tránh signed URL hết hạn nhanh)」 | JP L1395 (chỉ nói 公開された HTTPS) | Client đọc JP dùng signed URL ngắn hạn → friend mở tin không xem được |
| O-15 | VN | L1806: kiểm Content-Type 「nếu server trả header này」 | JP L1416 | Client đọc JP tưởng URL thiếu Content-Type bị chặn; thật ra lọt bước kiểm (22/11 §4 #37 chưa verify) |
| O-16 | VN | L216: handling_status_id gửi kèm detach — ID sai bị bỏ qua, vẫn 200 | JP L1963 「detach の場合は不要です」 | Nhỏ; live §3 DW-HS-02 khớp VN |
| O-17 | VN | L1879: audio nhận audio/aac, audio/mp4…; LME web chat 1:1 ≤ 25 MB, template audio chỉ .m4a | JP L1379 / L1395 「M4A／MP3」 | Nhỏ — client đọc JP không biết AAC được nhận và giới hạn rộng hơn web |
| O-18 | VN | L1344: bot trả phí — màn chat LME hiện toàn bộ lịch sử, API chỉ 365 ngày | JP L1700 | Nhỏ — client đọc JP không giải thích được chênh lệch với màn LME |
| O-19 | JP | L1934: 「handling_status の変更は…compare-and-set を行いません…排他制御はない」 | VN L1990 attach | Client đọc VN có thể tưởng attach an toàn khi nhân viên đang sửa đồng thời |
| O-20 | JP | L1945: 「反映済みの変更はロールバックしません」 (cả trong friend bị lỗi) | VN L1654 (chỉ nói không rollback các friend khác) | Client đọc VN tưởng friend lỗi giữ nguyên trạng thái cũ; thật ra có thể áp dở dang |
| O-21 | JP | L1364: gửi cùng nội dung cho nhiều friend bằng ステップ配信 + /do_action scenario.start | VN L955 / L1067 (chỉ nói 1 friend / request) | Cách JP khuyên có tác dụng phụ dừng scenario khác — xem JJ-101 |
| O-22 | JP | L1589: 「読み取りAPIの呼び出しによって確認状態や対応ステータスは変更されません」 | VN L1209 / L1339 | Nhỏ — client đọc VN không chắc gọi đọc có đánh dấu 確認済み hay không |
| O-23 | JP | L1690: 「API有効化前のメッセージも…取得できます」「PCやiPhoneからスタッフが送信したメッセージも対象です」 | VN L1339–L1345 | Nhỏ |
| O-24 | JP | L1945: 「厳密な実行順序が必要な場合は、リクエストを分け…」 | VN L1648 | Nhỏ — VN chỉ cấm add + remove cùng tag |
| O-25 | JP | L1366 「/messages/text と /messages/media を統合」; L1936 「/update-tag、/friend-info-field-update…を統合」 | VN L955 / L1645 | `[NIT]` — tên endpoint cũ không có trong danh sách API (L1350–L1355, L1927), dễ khiến client đi tìm |

### 1.4 Hai bản nói giống nhau nhưng server prd lệch cả hai (không tính vào số mâu thuẫn)

| Live | Nội dung | JP | VN |
|---|---|---|---|
| F-01 | IMAGE / FILE "không ghi được qua API" — server vẫn `set` được, `clear` xoá luôn file | L1085 · L1958 · L2104 | L881 · L1926 |
| F-02 | `block` trước `scenario.start` trong 1 request — scenario vẫn chạy, step gửi ngay tới friend vừa bị LME chặn. VN 1123 **đã bỏ** câu sai cũ (「scenario.start / resume cho friend vừa bị chặn bị bỏ qua」); giờ **cả 2 bản đều im lặng** về trường hợp này | L1947 | L1648 (đã bỏ câu) |
| F-03 | Rate limit "theo LOA / bot" — server đếm theo node | L538 · L651 | L357 |
| F-04 | TEXT "chuỗi bất kỳ" — vượt cột DB (128 / 255 / 500) thì 200 nhưng không ghi | L1959 | L877 |
| F-05 | POINT không giới hạn — `point_plus` / `point_minus` tràn số nguyên 32-bit | L1959 | L878 |
| F-06 | `/friend-info-fields` phân trang — `limit` < 9 lặp trang, mất field built-in | L1082 | L807 |
| F-08 | Start cùng scenario > 10 lần / giờ bị bỏ qua — server vẫn chạy cả 15 lần | L1947 | L1966 |
| F-09 | `url` media "theo redirect" — chỉ theo được redirect cùng host | §5.1 | L1794 |
| F-10 | `/friends` gồm mọi friend — có hội thoại ở `/conversations` mà không có ở `/friends` | L798 | L453 |
| F-12 | `label` = giá trị ở `/friends/detail` — khoảng trắng cuối khác nhau | L1086 · L2378 | L836 · L2048 |
| F-16 | `emails` "khớp chính xác" — server không phân biệt hoa / thường, có trim | L780 | L464 |
| F-17 / F-18 | Kiểm kiểu lỏng (`text: 123` → 200) · `unblock` không tạo log | §5 · §6 | L263 · L2005 |

### 1.5 Phần đã so, không lệch

| Đã so khớp, không lệch | Toàn bộ ví dụ request/response của §3–§4 (giống từng dòng với "Ví dụ 1" bản VN) · bảng 47 tỉnh §8.1 ↔ VN §7.3 (diff máy: trùng khớp) · bảng 9 field chuẩn · phân trang (page/limit/pagination) · rate limit 300/60, header X-RateLimit-* · idempotency (trim, 100 ký tự, phạm vi theo key, 24 giờ, 60 giây in_progress) · lỗi chung 401/403/400/404/429/500 (message) · lỗi riêng /friends, /friends/detail · thứ tự sắp xếp /friends, /tags, /scenarios, /templates · §8.2 制限値 ↔ VN (messages 5, text 5.000, URL 2.000, ảnh 10 MB / preview 1 MB, video/audio 200 MB, templates 5, 100 message, 180/365 ngày, 100 friend × 10 action) · ví dụ X-RateLimit-Reset 1794816060 = 2026-11-16 17:01:00 JST (đã tính lại, đúng) |

Phần §5–§6: bảng giới hạn, bảng token, mọi bảng lỗi push / template / conversations / do_action, ma trận action × field, bảng message_type và ví dụ request / response giống hệt nhau.

## 2. Câu 2 — Docs JP ↔ `spec-features/admin`

> **Nguồn đối chiếu: chỉ `spec-features/admin/**`** — spec web từng tính năng (reverse-engineer từ code, **không phải oracle**: rule chỉ có ở spec ghi "cần kiểm chéo"). Không dùng hợp đồng `api-public/public-api-spec.md` 1.2.0, `webhook/forward-contract-spec.md`, catalog, kho TC, quy tắc Leader làm căn cứ mâu thuẫn. Rule API thuần (rate limit, phân trang, header, mã lỗi chung, idempotency) không có ở admin → Phụ lục A dòng đầu.
> Cột `Live prd 22/11 (theo docs VN)` / `Live 24/11 lần 1` = bằng chứng chạy thật trước đó. Lần 2 (§3) cho cùng kết quả ở mọi điểm có test.
> Bảng phạm vi đối chiếu (từng rule × file spec × kết quả) ở **Phụ lục A** (API) và **Phụ lục B** (Webhook).

| Phần | Số điểm | `[BLOCKER]` | `[MAJOR]` | `[MINOR]` | `[NIT]` |
|---|---|---|---|---|---|
| API (§1 – §6, §8) — §2.1 | 25 | 1 | 6 | 15 | 3 |
| Webhook転送 (§7 + ý Webhook ở §1, §8) — §2.2 | 25 | 2 | 8 | 12 | 3 |
| **Tổng** | **50** | **3** | **14** | **27** | **6** |

> Bảng trên là **số phát hiện ban đầu**. Leader đã chốt 24/11: **18 / 50** — **chuyển §2.3: JS-7 · JS-10 · JS-14 · JW-1 · JW-3 (hết mâu thuẫn) · JS-11 (Leader bác — không so màn web) · JS-4, JS-12, JS-16, JS-17, JS-21 – JS-25 (Leader bỏ khỏi mâu thuẫn)** · **chuyển §3.5 (chưa verify, chưa tính là mâu thuẫn): JS-13** · đã chốt nhưng docs JP còn phải sửa, giữ trong bảng: JS-5 · JW-2. Hiện còn **34** điểm trong bảng §2.1 / §2.2. Dòng đã chốt ghi "✅ đã chốt" ở cột Mức; cột Chỗ B / Mâu thuẫn / (A) / (B) đã viết lại theo spec sau update, nội dung cũ để ở phần _trước: …_. Còn 46 điểm chờ chốt.

### 2.1 Phần API (§1–§6, §8) — còn 10 / 11 chờ chốt (JS-5 đã chốt, chờ WSSJ sửa docs · JS-7, JS-10, JS-14 hết mâu thuẫn · JS-4, JS-11, JS-12, JS-16, JS-17, JS-21 – JS-25 Leader bỏ → §2.3 · JS-13 chưa verify → §3.5)

| ID | Mức | Mục | Chỗ A — JP | Chỗ B — spec | Mâu thuẫn là gì | Live prd 22/11 (theo docs VN) | (A) JP đúng → spec cần update | (B) spec đúng → sửa JP | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|---|
| JS-1 | `[BLOCKER]` | §6.1 friend_info `value` TEXT | **L1959** 6.1 Input `value`: 「TEXT は任意の文字列」 (cũng L2104) | `friend-information/db/db-mapping.md` **L93** `value` varchar(500) · **L250 – L252** `view_name` varchar(128), `phone_number` varchar(15), `email` varchar(100) · `friend-list/feature-spec.md` **L537** + `detail-friend/feature-spec.md` **L523**: システム表示名 `max:20` | Docs cho ghi chuỗi dài tuỳ ý; DB / web giới hạn độ dài từng field (cần kiểm chéo: `max:20` và email 100 lệch live) | F-04: vượt cột → 200 nhưng không ghi; thực tế TEXT 500, -1 128, -3 255 | Mở rộng cột / bỏ giới hạn → spec `friend-information/db` và `friend-list` cập nhật | JP ghi giới hạn từng field + server trả 422 khi vượt |  |
| JS-2 | `[MAJOR]` | §5.3 `/conversations` | **L1591**: 「LOAの1対1チャットにおけるカンバセーション一覧」 · **L1621**: `lmessage_friend_id` 「/friends/detail、/do_action で使用します」 | `chat-11/feature-spec.md` **L119 – L120**: danh sách chat có hội thoại nhóm (`conversation_kind=1`, bộ lọc groupChat); lọc all chỉ `is_hide=0` | Docs coi mọi hội thoại là friend 1:1; spec có hội thoại nhóm không phải friend (cần kiểm chéo) | F-10: hội thoại nhóm 61903630 có ở `/conversations`; `/friends/detail`, `/do_action` → 404 | API chỉ trả 1:1 → server lọc bỏ hội thoại nhóm (live vẫn trả); spec ghi API khác web | JP ghi `/conversations` có hội thoại nhóm, cách nhận biết, ID nhóm không dùng được cho `/friends/detail`, `/do_action` |  |
| JS-3 | `[MAJOR]` | §6.1 副作用 ステップ配信 | **L1947**: 「同じ友だち・同じステップ配信を1時間に10回を超えて開始した場合、超過分は無視されます」 | `scenario/job/job-spec.md` **L259 – L265** `MonitorScenarioManager`: > 10 lần / giờ chỉ cảnh báo Chatwork · `feature-spec.md` **L601** | Docs nói lần thứ 11 bị bỏ qua; spec chỉ cảnh báo, không chặn | F-08: 15 lần start trong 21 phút, cả 15 lần chạy và gửi step0 | Server phải chặn (hiện không) + spec job ghi "chặn" | JP bỏ câu 「無視」; ghi API không giới hạn số lần start |  |
| JS-5 | `[MAJOR]` · ✅ đã chốt 24/11 | §6.1 副作用 tag.add 1度のみ | **L1947**: 「一度外したタグをAPIで再付与するとアクションが再実行されます（管理画面では再実行されません）」 | Spec (đã sửa 24/11): 「1度のみ」 gỡ tag rồi gắn lại ⇒ action chạy lại, web và API như nhau | Câu trong ngoặc 「（管理画面では再実行されません）」 sai — màn quản trị cũng chạy lại | Khớp JP về API: gỡ rồi gắn lại thì chạy lại (DW-ACT-04) | ✅ Leader chọn | — | Gỡ tag rồi gắn lại thì action chạy lại — web và API như nhau. **Docs JP cần sửa L1947:** 「APIは現在付いているタグだけで判定し、過去の履歴は考慮しないため、一度外したタグをAPIで再付与するとアクションが再実行されます（管理画面では再実行されません）。」 → 「過去の付与履歴は考慮しないため、一度外したタグを再付与するとアクションが再実行されます（管理画面で付与した場合も同様です）。」 · Docs VN L1658 sửa tương tự |
| JS-6 | `[MAJOR]` | §5.1 送信対象と複数の友だちへの送信 | **L1364**: 「同じ内容を複数の友だちに送る場合：…ステップ配信を作成し、/do_action の scenario（start）で開始してください」 | `detail-friend/web/logic-spec.md` **L244 – L250** `changeScenario`: scenario cũ `is_following=0` — mỗi friend chỉ 1 scenario | Docs giới thiệu là cách gửi hàng loạt; theo spec làm vậy dừng scenario friend đang chạy và xoá step chờ | Khớp spec: start dừng scenario khác | API có cách start không dừng scenario đang chạy → spec ghi API khác web | JP thêm cảnh báo tại L1364: friend đang ở scenario khác bị dừng, mất step chờ |  |
| JS-8 | `[MINOR]` | §5.1 制限 audio | **L1379**: 「音声 M4A／MP3、最大200 MB」 (cũng L1395, L2396) | `message-template/ui/ui-spec.md` **L352** + `feature-spec.md` **L443**: audio chỉ `.m4a` · `chat-11/web/api-spec.md` **L305**: chat 1:1 chuyển audio sang M4A | API nhận và gửi MP3; web chỉ nhận .m4a (template) hoặc đổi sang M4A trước khi gửi (chat 1:1) | Không verify | Spec ghi API nhận MP3 (khác web) | API chỉ nhận M4A (hoặc tự chuyển) → sửa server + JP |  |
| JS-9 | `[MINOR]` | §1.3 利用権限 | **L515**: 「運用者アカウントで…当該運用者に…権限を付与」 | `staff-management/feature-spec.md` **L297 – L311**, **L722 – L724**: quyền tick theo cột vai trò 「副管理者」「運用者」「サポート」 | Docs nói cấp cho từng 運用者; web cấp theo vai trò, áp cho mọi staff cùng vai trò | — | Có cấp riêng từng staff → `staff-management` cập nhật | JP sửa: cấp ở 「操作権限」 theo vai trò 副管理人 / 運用者 / サポート |  |
| JS-15 | `[MINOR]` | §5.4 システムログの行 | **L1779**: 「data は null、または次の固定文字列のいずれか：ブロックしました…、ブロックを解除しました、非表示しました、メッセージ受信により追加」 | `chat-11/ui/ui-spec.md` **L88 – L89**: log 「ブロックされました」 (friend chặn OA) và 「ブロックを解除しました」 + 流入経路 (friend bỏ chặn) | Danh sách docs thiếu 「ブロックされました」 mà màn chat có | F-18: `unblock` qua API không tạo log | API trả `null` cho log ngoài danh sách → JP ghi rõ | JP thêm 「ブロックされました」, ghi 「ブロックを解除しました」 là friend bỏ chặn OA |  |
| JS-18 | `[MINOR]` | §6.1 `value` -2 携帯電話 / -3 メールアドレス | **L1959**: 「TEXT は任意の文字列」 (áp cả -2, -3 — L2367 – L2368) | `friend-list/feature-spec.md` **L211 – L213** + `detail-friend/web/logic-spec.md` **L291**: email `email`, phone regex `^\+?[0-9]{9,15}$` · `friend-list/feature-spec.md` **L478** BR-07: 0 → +81 | API ghi được "abc" vào email, "090-1234-5678" vào SĐT; web chặn định dạng đó và chuẩn hoá +81 (cần kiểm chéo) | Chỉ kiểm độ dài (F-04) | API cố ý không kiểm định dạng → spec ghi khác web | JP ghi định dạng -2 / -3 + lỗi 422 |  |
| JS-19 | `[MINOR]` | §2.2 キー再表示 | **L601** §2.2 (mục phát hành / xem lại key ở màn 「API連携」): 「キーは管理画面の「API連携」で再表示できます（**表示のたびに操作履歴に記録されます**）」 — không nói 「操作履歴」 của màn nào | LME có **2 chỗ cùng tên 「操作履歴」**:<br>① Màn 「API連携」 → nút 「操作履歴」 (drawer — `api-integration/ui/ui-spec.md` **L319 – L354**, `web/logic-spec.md` **L372** BR-19): chỉ có 3 loại 「発行」「削除」「無効」, **không có lần xem key** (ui-spec L353)<br>② Màn 「接続設定」 (`/admin/setting-bot/{id}`) → 「アクティビティログ」 → tab 「操作履歴」 (`web/logic-spec.md` **L365** BR-12, **L142** · `ui/ui-spec.md` **L195**, **L418**): mỗi lần xem key ghi 1 dòng 「APIキー表示」 (tag 「API連携」), kể cả lần xem ngầm khi bấm 「コピー」 lần đầu — spec ghi mức tin cậy hiển thị: Trung bình | Câu L601 đặt trong mục màn 「API連携」, mà màn này có sẵn nút 「操作履歴」 → khách sẽ mở **chỗ ①** để kiểm "ai đã xem key", nhưng ở đó không có lần xem nào; lần xem thật ra nằm ở **chỗ ②** trên một màn khác. Hệ quả: khách tưởng chưa ai xem key, hoặc tưởng LME không ghi lại việc xem key — sai khi cần điều tra lộ key | Không verify (màn web) | Muốn chỗ ① (drawer 「操作履歴」 của API連携) cũng hiện lần xem key → dev thêm loại 「表示」 vào drawer; cập nhật BR-12, BR-19 | Giữ hệ thống như hiện tại → JP L601 ghi rõ nơi xem, vd: 「表示のたびに「接続設定」画面の「アクティビティログ」（操作履歴タブ）に記録されます。「API連携」画面の「操作履歴」には表示されません。」 |  |
| JS-20 | `[MINOR]` | §6.1 タグとステップ配信の組み合わせ | **L1947**: 「タグの設定でステップ配信を直接選択している場合…優先されます」 · cùng đoạn: 「タグのアクションがステップ配信を開始する場合は…事前に確定できません」 | `tag-management/feature-spec.md` **L605** (action card ステップ配信) · **L742** (アクション設定 gồm テンプレート, タグ, 友だち情報, ステップ配信, その他) — không có ô chọn scenario riêng | Tag chỉ gắn scenario qua action ステップ配信 → 2 câu nói cùng 1 cấu hình nhưng cho 2 kết quả | Không verify | Có cấu hình thứ 2 thật → `tag-management` mô tả | JP gộp thành 1 câu, chọn 1 kết quả |  |

### 2.2 Phần Webhook転送 (§7) — còn 22 / 23 chờ chốt (JW-2 đã chốt, chờ WSSJ sửa docs · JW-1, JW-3 hết mâu thuẫn → §2.3)

> ⚠️ Job chuyển tiếp chạy theo flag `ENABLE_FORWARD_WEBHOOK_CALLBACK` / `ENABLE_FORWARD_WEBHOOK_LME`. Trên bot 45545 ngày 24/11 cả 2 kênh đều đang forward thật.
> Ghi chú JW-13: request kênh LME nhận được lúc 02:38:44 ngày 24/11 gồm 4 thao tác **đều là `tag/add`** — chưa có mẫu trộn tag với friend_info, nên chưa có bằng chứng chạy thật cho JW-13.

| ID | Mức | Mục | Chỗ A — JP | Chỗ B — spec (admin) | Mâu thuẫn là gì | Live 24/11 lần 1 | (A) JP đúng → spec cần update | (B) spec đúng → sửa JP | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|---|
| JW-2 | **[BLOCKER]** · ✅ đã chốt 24/11 | 7.4 | L2210 7.4: 「tag の付与・解除、または friend_info の登録・更新・削除が行われた際に…転送します」 | Spec (đã sửa 24/11): thao tác tag / friend_info qua Public API **không** forward | Docs JP L2210 nói mọi thao tác tag / friend_info đều được forward — sai với thao tác qua API | `/do_action`: 0 / 10 được forward (cả 2 lần chạy) | — | ✅ Leader chọn | Thao tác tag / friend_info qua Public API **không** forward. **Docs JP cần sửa:** L2210 thêm 「ただし、API（POST /do_action）で行った操作は転送されません。」 · L2131 (bảng §7.1) thêm 「（APIで行った操作を除く）」 |
| JW-4 | **[MAJOR]** Bên nhận tin nhầm event giả là event thật (xác thực sai) | 7.3 | L2171 7.3: 「送信元の確認には、エルメが付与する X-Lme-Signature を使用してください」 | §1.1 #3 L32 + §9.2 #4 L1214: webhook LINE **không kiểm `X-Line-Signature`** → event giả được lưu và kênh 1 chuyển tiếp nguyên văn | JP ngầm hiểu chữ ký LME = event thật từ LINE; LME nhận cả event giả và chuyển đi như event thật | Chưa kiểm | LME kiểm `X-Line-Signature` thật ở `callbackWebHook` trước khi bật flag (V-04); spec cập nhật sau khi fix | JP thêm cảnh báo: chữ ký chỉ chứng minh request do LME gửi, **không** chứng minh nội dung đến từ LINE |  |
| JW-5 | **[MAJOR]** Bên nhận dedupe đúng docs vẫn xử lý trùng (xác suất thấp: crash, deploy chồng) | 7.2 / 7.5 / 7.8 | L2163 7.2: 「再送時は初回と同一の X-Lme-Delivery-Id…重複を判別し、破棄」 · L2280 7.5: 「同一内容の送信であれば3回の送信すべてで同じ値」 | §9.2 #17 L1227 + job-spec R-08 L683: job bị kill / UPDATE lỗi → khởi động lại gửi **UUID mới** · §9.2 #20 L1230 + R-11 L686: >1 instance → gửi trùng | JP nói cùng nội dung thì luôn cùng Delivery-Id; spec admin có đường gửi lại cùng nội dung với Delivery-Id khác | UUID ✓; trường hợp trùng chưa kiểm | Job sinh `delivery_id` xác định từ id bảng nguồn (đề xuất ở §9.2 #17); spec cập nhật R-08 | JP nói rõ Delivery-Id chỉ chống trùng do retry. Kênh LINE gợi ý thêm `webhookEventId` trong body; kênh LME nêu rõ không có khoá dự phòng |  |
| JW-6 | **[MAJOR]** Bên nhận sắp thứ tự theo docs sẽ để giá trị cũ ghi đè giá trị mới (vd friend_info set A được retry đè set B) | 7.8 / 7.5 | L2343 7.8: 「受信順序に依存しない実装…必要に応じて X-Lme-Timestamp をご利用ください」 (chính L2281 ghi 「再送のたびに新しい値」) | §7.6 L1098: `X-Lme-Timestamp` = "epoch ms **lúc gửi** (không phải lúc phát sinh), lấy mới mỗi lần thử" · BR-45 L957: payload kênh 2 không có thời điểm phát sinh | JP khuyên dùng Timestamp để xử lý thứ tự, nhưng giá trị này là giờ gửi nên event cũ được retry mang giờ mới hơn | `X-Lme-Timestamp` ≈ lúc gửi (khớp spec admin) | Job thêm thời điểm phát sinh (vd `occurred_at` cho từng phần tử, hoặc Timestamp = giờ phát sinh); sửa BR-45, §7.6 | JP bỏ gợi ý dùng `X-Lme-Timestamp` để xử lý thứ tự; ghi rõ kênh LME không có trường thời điểm phát sinh (kênh LINE dùng `events[].timestamp` của LINE) |  |
| JW-7 | **[MAJOR]** Bên nhận kiểm `== ""` hoặc schema `string` bắt buộc → parse lỗi trả 4xx → cả lô ≤500 event bị ghi 1 lỗi, không retry | 7.4 | L2219 7.4: `line_friend_id` string, 必須 — 「本項目が空文字列となることがあります」 | job-spec L326: "`string \| null` — `null` nếu line_user đã xoá" · BR-45 L957 | JP nói giá trị rỗng là chuỗi `""`; spec admin nói là `null` | String `U…` (bạn bè còn tồn tại); trường hợp bị xoá chưa kiểm | Job đổi `null` → `""`; sửa BR-45 + job-spec | Sửa type thành `string \| null`, câu thành 「null となることがあります」 |  |
| JW-8 | **[MAJOR]** Event mất không có dòng lỗi + secret bị mang sang host khác | 7.7 / 7.8 | L2330 7.7: 「上記以外のステータスコード → 実際のコード」 (3xx được ghi lỗi kèm mã thật) | §7.6 L1103: OkHttp **tự đi theo** 301/302/303 (POST → GET, bỏ body), giữ header gồm `X-Lme-Signature`; không đi theo 307/308 · §3.8.5 L822 | JP ngầm hiểu mọi mã ngoài bảng (gồm 3xx) đều ghi lỗi; spec admin nói 301/302/303 bị đi theo bằng GET không body, đích cuối trả 2xx thì tính là thành công | `User-Agent: okhttp/3.14.4` → đã biết phiên bản (G-04); hành vi 3xx chưa chạy | Job tắt `followRedirects` / `followSslRedirects` (V-04) để 3xx ghi lỗi đúng như L2330 | JP thêm vào 7.8: không được redirect; 301/302/303 sẽ bị đi theo bằng GET và mất body |  |
| JW-9 | **[MAJOR]** Bên nhận nhận dữ liệu lịch sử / sai định dạng, không thu hồi được | 7.1 | L2138 7.1: 「有効化した時点以降に発生したイベントのみを転送…過去データが遡って送信されることはありません」 | §1.1 #6 L35 + §9.2 #9 L1219: job không có mốc bắt đầu; bật flag lần đầu thì mọi dòng cũ `status_sync = NULL` có thể bị gửi nếu chưa chạy script recover | JP cam kết không gửi dữ liệu quá khứ; spec admin nói cam kết này chỉ đúng khi đã chạy recover trước lúc bật flag | Chưa kiểm | Job thêm mốc `created_at ≥ thời điểm bật kênh` (G-03), hoặc đưa recover vào checklist release bắt buộc | Không phát hành L2138 trước khi recover xong, hoặc JP nêu ngoại lệ |  |
| JW-10 | **[MAJOR]** (cần kiểm chéo) Event mất không có dòng lỗi nếu còn đường khác không ghi lịch sử | 7.4 | L2210 7.4: 「…が行われた際に…転送します」 (mọi đường thao tác) | §2.8.2 L377: "Thay đổi **không** ghi lịch sử ⇒ không bao giờ được chuyển tiếp" · G-09 L1287: chưa rà hết đường ghi `tag_history` / `friend_info_history` | JP hứa báo mọi thao tác; spec admin chỉ báo thao tác có ghi lịch sử, mà chưa xác minh mọi đường (app LME, LIFF form, CSV, scenario…) đều ghi | Đã chứng minh `/do_action` không ghi (JW-2); các đường khác chưa kiểm | Dev rà và bổ sung ghi lịch sử ở mọi đường; đóng G-09 | JP liệt kê đường được báo / không được báo |  |
| JW-11 | [MINOR] | 7.6 | L2300 7.6: cùng 1 ô vừa ghi 「当該LINE公式アカウントの「署名シークレット」です」 (1 secret / tài khoản) vừa ghi 「転送機能ごとに発行」 | §1.2 L51: 1 secret / bot | Cùng 1 ô JP vừa nói secret thuộc tài khoản (1 cái), vừa nói mỗi kênh 1 cái | — | Sửa câu đầu L2300 thành secret theo từng kênh (đi cùng JW-3 (A)) | Bỏ câu 「転送機能ごとに発行」 |  |
| JW-12 | [MINOR] (cần kiểm chéo) | 7.4 / 8.1 | L2223 7.4: 「標準項目は負のID…カスタム項目は正のID」 · L2361 8.1 | job-spec R-13 L688: `field_id` gửi thẳng `friend_information_setting_id`, **QA-015 âm/dương chưa chốt** · csv-management L353: history chỉ ghi trường chuẩn −1…−6 · L352 + friend-information db-mapping L461: −7…−10 lưu ở `friend_information_value` | JP khẳng định trường chuẩn (−1…−10) gửi ID âm; spec admin chỉ xác nhận history ghi −1…−6, còn −7…−10 chưa rõ | Chưa kiểm | Đóng QA-015; xác nhận −7…−10 có ghi history với ID âm | JP chỉ liệt kê `field_id` thực sự xuất hiện trong webhook |  |
| JW-13 | [MINOR] Bên nhận có thể dựa vào thứ tự trong 1 request mà thực tế không có | 7.4 | L2241–L2267 SAMPLE INPUT: tag `add` + friend_info `set` + `clear` trong cùng 1 `events[]` | BR-45 L957 + §2.8.2 bước 3: "tag và friend info **không bao giờ** chung 1 request" | Ví dụ JP trộn tag với friend_info trong 1 request; spec admin nói không bao giờ trộn | 4 thao tác web gom 1 request — **chưa rõ có trộn loại**. Nếu có trộn thì BR-45 sai, JP đúng | Job gom chung 2 bảng nguồn; sửa BR-45 (hoặc chỉ sửa BR-45 nếu Live chứng minh đã trộn) | Sửa ví dụ thành 2 request riêng; thêm câu 「tag と friend_info は別リクエストで送信」 |  |
| JW-14 | [MINOR] | 7.2 / 8.2 | L2160 7.2: 「タイムアウト 10秒 — 接続および応答待ちの合計時間」 · L2402 8.2 | BR-48 L960: "10 giây cho **mỗi pha** connect / write / read, không có `callTimeout` ⇒ tổng có thể > 10s" | JP nói 10s là tổng; spec admin tính 10s cho từng pha, tổng có thể tới ~30s | Chưa kiểm | Job đặt `callTimeout(10s)`; sửa BR-48 | Sửa L2160: 「接続・送信・応答待ちの各段階で10秒」 |  |
| JW-15 | [MINOR] | §1.3 | L520 1.3: 「すべてのイベントを転送…イベント種別による絞り込みは行わず」 | §2.8.1 L363: request chỉ có `delivery` → không lưu; `events` rỗng (verify) → không lưu · BR-43 L955: `status ∈ {11,111}` (LINE gửi lại, trùng) → IGNORE | JP nói chuyển tiếp tất cả; spec admin bỏ 3 loại: request chỉ có `delivery`, request verify rỗng, webhook LINE gửi lại bị đánh trùng | Body nguyên văn ✓; 3 loại bị lọc chưa kiểm | Job forward cả 3 loại; sửa BR-34 / BR-43 | JP ghi ngoại lệ: 「delivery のみのリクエスト・検証リクエスト・LINE の再送（重複）は転送しません」 |  |
| JW-16 | [MINOR] (hiếm, nhưng bên nhận parse lỗi → 4xx → mất event) | 7.3 | L2173 7.3: 「加工や変換を行わずにそのまま転送」 · L2180 | §9.2 #21 L1231 + job-spec R-12 L687: body >65.535 byte bị **cắt cụt** → gửi JSON hỏng | JP nói gửi nguyên văn; spec admin nói body lớn bị cắt cụt | Chưa kiểm body lớn | Đổi kiểu cột `callback_event.request` / kiểm JSON trước khi gửi; cập nhật BUG-07 | JP ghi giới hạn kích thước body |  |
| JW-17 | [MINOR] (cần kiểm chéo: event treo ở trạng thái chưa xử lý thì không bao giờ được gửi) | 7.1 | L2130 7.1: 「エルメ側が当該イベントを受信した直後（通常は数秒以内）」 | BR-43 L955: chỉ quét `status NOT IN (0,1,100,101)` — gửi **sau khi** `HandlePostbackTask` xử lý xong | JP nói gửi ngay lúc LME nhận; spec admin nói chờ LME xử lý nghiệp vụ xong mới gửi | Trễ 2–4 s — khớp 「数秒以内」, chưa phân biệt được 2 cách | Job forward ngay khi lưu `callback_event`, không chờ xử lý; sửa BR-43 | Sửa L2130 thành 「エルメ側での処理完了後」 |  |
| JW-18 | [MINOR] | 7.3 | L2182 7.3 (chỉ ở bảng kênh LINE): 「削除済み…または有効期限切れから7日を超えたアカウントは、転送の対象外」 | BR-42 L954: gate còn có hợp đồng đã huỷ (`bot_contracts.status = 3`), bot tạm `is_deleted = 2`; áp cho **cả 2 kênh** · BR-50 L962: event bị bỏ qua thì không gửi bù | JP thiếu điều kiện "hợp đồng đã huỷ" và chỉ ghi cho kênh LINE; spec admin áp cho cả 2 kênh | — | Job bỏ điều kiện hợp đồng huỷ (nếu BA không cần); spec cập nhật | JP thêm 「解約済み」, chuyển câu sang 7.2 共通仕様 + ghi 「停止期間中のイベントは後から送信されません」 |  |
| JW-19 | [MINOR] | 7.1 | L2144 7.1: vừa tắt / đổi URL chỉ ghi 「変更前の送信先にもリクエストが届く可能性」 | §2.3 L252 + §7.8 L1125: tắt kênh → event đang chờ retry bị IGNORE, **không** vào danh sách lỗi · §7.8 L1126: đổi URL → lần retry của event cũ đi tới **URL mới** | JP không nói event đang chờ retry bị bỏ (khi tắt) hoặc được gửi tới URL mới (khi đổi URL) | — | Giữ hành vi (spec đã có) | JP bổ sung 2 hành vi này vào L2144 |  |
| JW-20 | [MINOR] Người dùng đánh giá thấp số event đã mất | 7.2 / 7.7 | L2161 7.2: 「1件の障害につきエラー1行」 · L2316 7.7: 「エラー記録を1件登録」 | BR-31 L943 + §9.2 #15 L1225: kênh 2 ghi **1 dòng lỗi cho cả lô ≤500 event**, chỉ lưu event đầu lô | JP không nói 1 dòng lỗi kênh LME có thể đại diện tới 500 thao tác | Đã thấy lô 4 thao tác / 1 request ⇒ lỗi sẽ gộp theo lô | Job ghi 1 dòng / event, hoặc lưu số event của lô; sửa BR-31 | JP ghi rõ: 「L Messageデータ転送ではリクエスト単位で1行」 |  |
| JW-21 | [MINOR] Người dùng đọc chú thích trên màn hình hiểu sai cơ chế gửi lại | 7.2 / 7.7 | **L2161** §7.2: 「初回を含めて最大3回（再送は最大2回）」, chỉ gửi lại khi 「タイムアウト（408、504を含む）またはHTTP 5xx」, lỗi khác 「再送せず、その時点でエラーを記録」 · **L2314 – L2316** §7.7: như trên | Chú thích ở card 「転送エラー」 màn 「Webhook転送」 (ui-spec L176 · feature-spec L346): 「転送に失敗した場合は自動で**最大3回まで再送**を試みます。**3回とも失敗したものだけ**をここに記録します。」 · Job (BR-31, BR-47): **khớp docs JP** | Docs JP và job giống nhau; **chỉ chú thích trên màn hình sai**, ở 2 ý:<br>① **Số lần**: màn hình 「最大3回まで再送」 → hiểu là gửi lại 3 lần (tổng 4); thực tế tổng 3 lần (gửi lại 2).<br>② **Lỗi nào được gửi lại**: màn hình 「3回とも失敗したものだけ」 → hiểu là mọi lỗi đều thử đủ 3 lần rồi mới ghi; thực tế chỉ timeout / 5xx được gửi lại, lỗi khác (404, 401, không kết nối được…) ghi ngay sau lần 1.<br>Vd: endpoint trả 404 → lỗi hiện ngay; người dùng tưởng LME đã thử 3 lần | — (requestbin luôn trả 200, chưa thử lỗi) | Sửa chú thích trên màn cho khớp docs JP, vd: 「タイムアウト・5xxの場合のみ1分間隔で最大2回再送します（初回を含め最大3回）。再送しても失敗したもの、および再送対象外のエラーをここに記録します。」 | Đổi job theo chú thích màn hình (gửi lại 3 lần cho mọi loại lỗi) → sửa docs JP L2161, L2314 – L2316 |  |
| JW-22 | [MINOR] | 7.5 | L2279 7.5: 「文字列の比較のみで検証できます」 | §2.4 L272: chú thích UI 「X-Lme-Signature に**署名を付与**して送信します…この値を検証すると」 (V-02) · BR-46 L958: secret thô | JP nói giá trị là secret, chỉ cần so chuỗi; chú thích trên màn nói "đính kèm chữ ký", dễ hiểu thành HMAC | Cùng 1 giá trị ở mọi request ⇒ là secret thô, không phải HMAC theo body (khớp JP + BR-46) | Sửa chú thích UI thành "gửi kèm secret, so sánh chuỗi" (V-02 phương án a) | Nếu chọn HMAC (V-02 phương án b) thì JP sửa L2279 / L2344 |  |
| JW-23 | [NIT] Không trái logic (500 ≤ 1.000), chỉ ảnh hưởng boundary test | 7.4 / 8.2 | L2234 7.4: 「1,000要素まで」 · L2404 8.2 | BR-45 L957: "≤1000 (thực tế ≤500)" · §1.6 L118: `MAX_EVENTS_PER_REQUEST = 1000` · job-spec L242 (scanner `LIMIT 500`) | JP ghi trần 1.000; spec admin nói thực tế không bao giờ vượt 500 | — | Giữ ghi chú "thực tế ≤500"; TC boundary dùng 500 / 501 | JP ghi 500 nếu muốn khớp thực tế |  |
| JW-24 | [NIT] | 7.2 | L2161 7.2: 「1イベントの処理は最長で約2分」 · L2403 8.2 | §2.8.3 L396: "≈ 2 phút + thời gian timeout của 3 lần gọi + ≤5s trễ quét" | Khi lỗi là timeout, tổng thời gian thực tế dài hơn 2 phút | — | — | Sửa thành 「約2分＋各回の待機時間」 |  |
| JW-25 | [NIT] | §1.3 | L515 1.3: 「API連携・Webhook転送の権限を付与」 | webhook-relay §1.3 L67: mục quyền 「Webhook転送」 **riêng**, thuộc nhóm 「システム設定」 · §1.4 L74: Staff `is_admin = 1` có thể bị middleware chặn · staff-management L1050: danh sách `access_feature` chưa đủ (không xác nhận được) | JP viết như 1 quyền chung; spec admin có 2 mục quyền riêng | — | — | Tách thành 2 quyền 「API連携」 / 「Webhook転送」. Gợi ý L515: 「…主管理者が当該運用者に「API連携」「Webhook転送」の権限をそれぞれ付与する必要があります。」 (Leader 24/11: 2 mục quyền đều có trên màn phân quyền Staff — DB-02 cũ sai; cấp theo vai trò hay từng người vẫn để ở JS-9) |  |

### 2.3 Đã chốt — hết mâu thuẫn với spec (15, lưu vết)

> Sau quyết định Leader 24/11, spec admin đã sửa theo docs JP nên các điểm dưới **không còn là mâu thuẫn docs JP ↔ spec** — đã rút khỏi bảng §2.1 / §2.2. Giữ ở đây để tra cứu; việc còn lại ghi ở cột cuối.

| ID | Mức ban đầu | Mục | Mâu thuẫn ban đầu | Quyết định Leader 24/11 | Spec đã sửa | Việc còn lại |
|---|---|---|---|---|---|---|
| JS-4 | `[MAJOR]` | §6.1 block `unblock` | Docs JP L1947: unblock friend đang chặn OA → trạng thái về `normal` nhưng tin vẫn không tới · spec `friend-list` (BR-01, BR-02): web không bỏ chặn được friend tự chặn OA, giữ trạng thái chặn | **Leader bỏ khỏi mâu thuẫn** | Không cần | — (§3.5 DW-U08 vẫn liệt kê là chưa verify) |
| JS-7 | `[MAJOR]` | §1.3 利用権限 | Docs JP L515: 主管理者 phải cấp quyền API連携・Webhook転送 cho 運用者 · spec FA-046 (BR-26, R-15, DB-02): mục 「API連携」 không hiện ở màn phân quyền nên không cấp được | 「API連携」 và 「Webhook転送」 đều có trên màn phân quyền Staff → docs JP đúng, spec sai | `api-integration` logic-spec L379 BR-26 · L428 R-02 · L441 R-15 (đóng) · db-mapping L732 DB-02 (đóng) · ui-spec · api-spec · `webhook-relay` · `staff-management` | Docs JP L515 giữ nguyên (gợi ý ghi tên 2 quyền ở JW-25) · Docs VN 1123 bổ sung rule (§1.3) · JS-9 (cấp theo vai trò hay từng 運用者) còn mở |
| JS-10 | `[MINOR]` | §6.2 block `block` | Docs JP L2105: chặn qua API 「対応ステータスは外れません」 · spec `detail-friend` (feature-spec L205, api-spec L362): chặn trên web → `conversation.id_status = null` (xoá 対応ステータス) · live: API giữ trạng thái (SC-12) | Chặn / bỏ chặn trên web **không** xoá 対応ステータス → API giống web; docs JP đúng, spec sai | `detail-friend` feature-spec L205 (block) · api-spec L362 (block) + EP-09 (unblock) · db-mapping L657 (unblock) | Docs JP giữ nguyên · Kiểm chéo bước "giảm `status_chat.count`" khi chặn (feature-spec L209, api-spec L367) — đi kèm việc xoá trạng thái theo code-first cũ |
| JS-11 | `[MINOR]` | §4.4 `/templates` thứ tự | Docs JP L1243: trong thư mục 「並び順の降順、同順位はIDの大きい順」 · spec `message-template` (feature-spec L99 `ORDER BY template.position` tăng, logic-spec §7.14 tạo mới `max + 1`): màn テンプレート để template mới ở cuối | **Leader bác finding: không so thứ tự API với màn web** — không phải mâu thuẫn | Không cần | Phần docs ↔ server vẫn giữ: **L-14** (§3.1) — API trả tăng dần, trái docs JP L1243 |
| JS-12 | `[MINOR]` | §1.3 · §2.8 · §5.1 quota L Message | Docs JP L1415 (cũng L514, L721): 「L Messageの契約プランの月間配信通数の上限に到達（無料プランは月1,000通）」 — gợi ý gói trả phí cũng có trần tháng · spec `chat-11` BR-07 + `error-message` job: trần 1.000 tin / tháng chỉ gói Free | **Leader bỏ khỏi mâu thuẫn** | Không cần | — |
| JS-14 | `[MINOR]` | §6.1 副作用 friend_info ポイント | Docs JP L1947: action ポイント chạy khi 「更新後の値が設定値と一致したとき」, không phải khi vượt ngưỡng · spec `friend-information` BR-02 (L426): "Trigger khi đạt ngưỡng" | Docs JP đúng → spec sửa: chỉ chạy khi điểm bằng đúng giá trị đã cài (cài 10, điểm 8 → 12 không chạy) | `friend-information` feature-spec L235, L238, L426 BR-02, L437, L707 · db-mapping L405, L479 · ui-spec L172 – L175, L291, L301, L395 · logic-spec L294 | Docs JP giữ nguyên · Chưa chạy thật (DW-U06 §3.5) · Kho FA-015: MT-11 nửa "= hay ≥" đã có câu trả lời, TC-FRI-94 nhánh 150 điểm nay expected KHÔNG chạy |
| JS-16 | `[MINOR]` | §5.3 状態と更新日時 | Docs JP L1589: 「display_status=all で非表示やブロックの友だちも取得対象に含められます」 (ngụ ý friend bị chặn chỉ ra khi `all`) · spec `chat-11` L119: lọc all = `is_hide=0`, không lọc `is_blocked` (web mặc định vẫn có friend bị chặn) | **Leader bỏ khỏi mâu thuẫn** | Không cần | Phần docs ↔ server / JP ↔ VN vẫn giữ: **L-02** (§3.1 — API mặc định `display` đã có friend bị chặn, trái L1589) · **JV-103** (§1.1) |
| JS-17 | `[MINOR]` | §3.2 `friend_info.value` IMAGE / FILE | Docs JP L903: 「IMAGE／FILE：URL（string）」 · spec `detail-friend` L363: `value` lưu path file, web đọc qua signed URL (EP-28 `getFileUrl`, api-spec L108, L800 – L808) | **Leader bỏ khỏi mâu thuẫn** | Không cần | Phần docs ↔ server / JP ↔ VN vẫn giữ: **L-03** (§3.1 — `/friends/detail` trả giá trị IMAGE / FILE là đường dẫn tương đối `/ext-media-bak/…`, F-11) · **JV-104** (§1.1) · **W-08** (§3.3) · §4 câu 9 |
| JS-21 | `[MINOR]` | §4.3 `/scenarios` thứ tự | Docs JP L1174: 「並び順は作成の新しい順（ID降順）です」 · spec `scenario` (logic-spec L35, L88 · feature-spec L61 – L62): màn ステップ配信 sắp theo thư mục + `position` kéo-thả | **Leader bỏ khỏi mâu thuẫn** (thứ tự API không so với màn web) | Không cần | — |
| JS-22 | `[MINOR]` | §4.2 `/friend-info-fields` phạm vi | Docs JP L1082 `data.fields[]` 「フィールドの一覧」 + ví dụ L1123 – L1124 có field IMAGE / FILE · spec `friend-information` (logic-spec L62 `whereIn('type_data', [1, 2, 3, 6])`, feature-spec L390, L424 – L425): màn 友だち情報管理 không hiện field 画像 / PDF | **Leader bỏ khỏi mâu thuẫn** | Không cần | — (L-08 phân trang `/friend-info-fields` là điểm khác, vẫn giữ) |
| JS-23 | `[NIT]` | §2.2 認証 | Docs JP L601: 「APIキーは X-LME-API-KEY ヘッダーでのみ受け付けます」 · spec `api-integration` logic-spec L450 §15 (+ L232): xác thực `/v1` 「theo X-LME-Channel-Id + chữ ký」 (từ comment, middleware không tồn tại) | **Leader bỏ khỏi mâu thuẫn** | Không cần | — (live 17 / 17 test xác thực khớp `X-LME-API-KEY`) |
| JS-24 | `[NIT]` | §2.8 全エンドポイント共通のエラー | Docs JP L741: 403 「API key is no longer active」 chỉ khi dữ liệu không nhất quán, hết hạn thường → 401 「API key expired」 · spec `api-integration` logic-spec L301 – L310 §9: `status=2` 「無効」 là kết quả bình thường của job hết hạn → key hết hạn có thể nhận 403 | **Leader bỏ khỏi mâu thuẫn** | Không cần | — (§3.5 AU-U06 vẫn liệt kê 403 'no longer active' là chưa verify) |
| JS-25 | `[NIT]` | §3.2 `scenarios[].status` sau khi chặn | Docs JP L2105 block 「配信中のステップ配信を停止」 · L907 status 「completed / stopped」 · spec `friend-list` L479 BR-08 (chặn → `is_following = 0`) + `scenario` db-mapping L126 (`0` = kết thúc / đọc xong) → `/friends/detail` có thể trả `completed` | **Leader bỏ khỏi mâu thuẫn** | Không cần | — |
| JW-1 | `[BLOCKER]` | §7.1 / §7.3 / §7.5 / §7.8 | Docs JP L2130 / L2183 / L2344: kênh LINE公式アカウントデータ転送 có `X-Lme-Signature` · spec FA-047 (§1.2, BR-20, BR-44): kênh LINE không ký | Kênh LINE có `X-Lme-Signature` → docs JP đúng, spec cập nhật | `webhook-relay` feature-spec L8 (ghi chú) · L55 §1.2 · L937 BR-20 · L961 BR-44 · L1105 §7.6 · job-spec L438 · ui-spec · logic-spec · db-mapping | **Vẫn `[BLOCKER]` về triển khai**: code v1 phân tích chưa gửi header ở kênh LINE, prd chưa kiểm được (W-14, §3.3.3) → hỏi dev (§4 câu 1); chỉ phát hành docs sau khi code xong |
| JW-3 | `[MAJOR]` | §7.1 / §7.6 | Docs JP L2135 · L2300: mỗi kênh 1 secret riêng, đều xem được trên màn 「Webhook転送」 · spec cũ: 1 secret / bot, chỉ ở tab L Message | Web đã thêm secret riêng cho kênh 1 → docs JP đúng | `webhook-relay` | JW-11 (câu đầu L2300 còn ghi 1 secret / tài khoản) |

## 3. Câu 3 — Test production theo docs JP

### 3.0 Cách chạy và kết quả tổng

| Hạng mục | Giá trị |
|---|---|
| Môi trường | Production `https://api.lmes.jp/v1` · bot 45545 (`StepDuy1`, bot QA dùng chung, 35 friend) |
| Friend nhận tin / bị ghi dữ liệu | **Chỉ** 59907930. Ghi dữ liệu chỉ vào fixture `APIV1122_*` (tag A / B / C / D / LIM / ACT, field TXT / DATE / PT / SEL, scenario SC / SC2, template GRP / EMPTY). Không đụng field IMAGE / FILE / built-in, không đụng friend khác (chỉ đọc) |
| Key | full · read · hết hạn · bot khác — đọc từ `.env`, không in / không ghi vào file nào (evidence chỉ ghi dạng che `…xxxx…xxxx`) |
| Rào an toàn trong script | Mọi POST qua `guard()` (chặn friend / tag / scenario / template ngoài fixture) · trần 30 tin · tối đa 3 lần `scenario.start` · tự giới hạn 150 GET / 40 POST mỗi 61 giây (trừ 1 burst cố ý) · snapshot friend 59907930 trước khi ghi, khôi phục + so lại sau khi chạy |
| Lần chạy | **Lần 1**: 24/11 03:16 – 03:34 (API) + 02:39 – 02:56 (webhook). **Lần 2 (report này)**: 24/11 **12:33:10 – 12:49:22** (API, phần có ghi 12:41:37 – 12:49:22) + **12:51:12 – 13:06:35** (webhook kênh LME). Cùng script `API-DOCS/jp-apireference_2026-11-23/_scripts/live_jp.py` + `webhook_lme.py`, cùng docs JP |
| Khối lượng lần 2 | 605 test API (**933 request**) + 11 bước webhook kênh LME |
| Bằng chứng ([_evidence/](_evidence/)) | `_live-results.json` (605 test: khẳng định · request · expected · actual · verdict; 5 test kiểm tay có thêm `verdict_raw`) · `_live-results-summary.json` · `_live-evidence.jsonl` (mọi request / response, key đã che, dữ liệu cá nhân của friend khác 59907930 đã che) · `_restore.json` · `_webhook-results.json` · `_webhook-evidence.jsonl` · `_webhook-snapshot.json` |

> ⚠️ `_live-evidence.jsonl` còn dữ liệu cá nhân của friend 59907930 (tài khoản QA); `_webhook-*` có LINE user ID. Không gửi các file này ra ngoài nếu không cần.
> Cột `conflict` trong `_live-results.json` dùng **mã JS cũ** (script viết trước khi Phần 2 đánh lại ID). Đổi sang mã ở report này: JS-3 → JS-2 · JS-4 → JS-3 · JS-6 → JS-4 · JS-7 → JS-5 · JS-9 → JS-6 · JS-10 → JS-7 · JS-11 → JS-9 · JS-12 → JS-10 · JS-13 → JS-11 · JS-14 → JS-12 · JS-15 → JS-13 · JS-16 → JS-14 · JS-17 → JS-15 · JS-18 → JS-16 · JS-19 → JS-17 · JS-20 → JS-18 · JS-21 → JS-19 · JS-24 → JS-20 · JS-25 → JS-23 · JS-26 → JS-24 (JS-1, JS-8 giữ nguyên).

| Kết quả | Lần 1 | **Lần 2** | Ý nghĩa |
|---|---|---|---|
| Khớp docs JP | 487 | **486** | Server trả đúng như docs JP mô tả (gồm SD-05, SD-T1 kiểm tay) |
| Lệch docs JP | 30 | **30** (gộp thành 20 điểm ở §3.1) | Docs JP nói A, server trả B — **đúng 30 test của lần 1, không thêm, không bớt** |
| Thăm dò | 22 | **24** | Docs JP không nói; ghi lại hành vi thực tế (§3.4). Thêm ID-15 (lần 1 PASS) và RL-08 (lần 1 bỏ qua) |
| Không verify được | 61 | **61** | Cần màn web / app LINE / chờ 24 giờ / dữ liệu đặc biệt (§3.5) — cùng danh sách |
| Bỏ qua | 5 | **4** | Thiếu điều kiện (tên friend không có chữ Latin · tag LIM đã đủ người) hoặc ràng buộc an toàn (field -6) |

**Kết luận lần 2: server prd không đổi hành vi so với sáng 24/11** — mọi điểm lệch của lần 1 vẫn còn, chỉ khác vài con số do dữ liệu bot thay đổi (số URL, số bản ghi, số 429 trong burst).

Harness báo thô lần 2: PASS 484 · FAIL 35 · INFO 22 · UNVERIFIABLE 60 · SKIP 4. Sau khi kiểm tay, 5 test chuyển nhóm **giống hệt lần 1** (lý do ghi ở `note` của `_live-results.json`): SD-05, SD-T1 → khớp (harness đối chiếu lệch cửa sổ lịch sử; đọc lại `/conversations/detail` thì thứ tự và nội dung đúng) · TV-13, ID-16 → thăm dò · PV-44 → không verify (httpbin trả 403 cho server LME, không tạo được tình huống 302).

| Nhóm | Test | Khớp | Lệch | Thăm dò | Không verify | Bỏ qua |
|---|---|---|---|---|---|---|
| AU §2.2 xác thực / scope | 38 | 28 | 0 | 0 | 10 | 0 |
| HD §2.7 header / response | 11 | 11 | 0 | 0 | 0 | 0 |
| RQ §2.1 / §2.3 base URL / request | 24 | 18 | 3 | 2 | 1 | 0 |
| PG §2.4 phân trang (6 endpoint) | 79 | 77 | 1 | 0 | 1 | 0 |
| FR §3.1 /friends | 48 | 42 | 1 | 2 | 2 | 1 |
| FD §3.2 /friends/detail | 20 | 13 | 4 | 2 | 1 | 0 |
| MS §4 master · §8.1 | 24 | 19 | 1 | 0 | 4 | 0 |
| CV §5.3 /conversations | 34 | 28 | 2 | 3 | 1 | 0 |
| CVD §5.4 /conversations/detail | 21 | 11 | 5 | 2 | 3 | 0 |
| PV · PA §5.1 lỗi + kiểm tra /messages/push | 79 | 65 | 4 | 1 | 9 | 0 |
| TV · TA §5.2 lỗi /messages/template | 23 | 19 | 0 | 2 | 2 | 0 |
| DV §6 lỗi /do_action | 70 | 64 | 0 | 1 | 3 | 2 |
| DW §6 /do_action có ghi | 61 | 43 | 4 | 1 | 12 | 1 |
| SC ステップ配信 + block | 24 | 17 | 3 | 3 | 1 | 0 |
| SD gửi tin thật | 13 | 8 | 0 | 1 | 4 | 0 |
| ID §2.6 Idempotency | 23 | 16 | 0 | 3 | 4 | 0 |
| RL §2.5 rate limit | 13 | 7 | 2 | 1 | 3 | 0 |
| **Tổng** | **605** | **486** | **30** | **24** | **61** | **4** |

### 3.1 Docs JP nói A — server trả B (20 điểm)

Sắp theo mức độ. Cột (A) / (B) không tự chọn bên: có thể server sai, cũng có thể docs cần sửa theo server. Cột `Đã thấy 22/11 (VN)` = điểm đã thấy khi chạy theo docs VN ngày 22/11. Cột `Lần 1 → lần 2` = kết quả 2 lần chạy theo docs JP ngày 24/11.

| ID | Mức | Mục | Chỗ docs JP | (A) Docs JP nói | (B) Server thực tế | Test | Lần 1 → lần 2 (24/11) | Đã thấy 22/11 (VN) | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|---|
| L-01 | `[BLOCKER]` | §6.1 friend_info `value` TEXT (JS-1) | L1959 「TEXT は任意の文字列」 | Ghi được chuỗi tuỳ ý | 500 ký tự → lưu. **501 / 2.000 ký tự → 200 nhưng không lưu**, giữ giá trị cũ (`seed`). Client không có cách nào biết mất dữ liệu | DW-FI-02 · DW-FI-03 · DW-FI-04 | Còn (giống) | F-04 |  |
| L-02 | `[MAJOR]` | §5.3 `display_status` (JV-103) | L1589 「display_status=all で非表示やブロックの友だちも取得対象に含められます」 | Friend bị chặn chỉ có khi dùng `all` | Danh sách mặc định (`display`) **đã có** 4 hội thoại `blocked` + 4 hội thoại `block`. Friend 59907930 bị block qua API vẫn nằm trong danh sách mặc định | CV-29 · SC-13 | Còn (giống) | — (mới, chỉ JP có câu này) |  |
| L-03 | `[MAJOR]` | §5.4 · §3.2 URL media (JV-104) | L1690 「ドメインからファイル名までを含む完全なURLが返ります」 · L1778 「一部の古いデータは /msg_template/… で始まる相対パス」 · L903 IMAGE／FILE：URL | Luôn là URL đầy đủ (L1690); nếu tương đối thì prefix `/msg_template/…` (L1778) | `/conversations/detail`: 26 / 233 URL là đường dẫn tương đối, prefix `/ext-media/…` (24) và `/ext-media-step/…` (2), không gặp `/msg_template/`. `/friends/detail` field IMAGE / FILE: 5 / 13 giá trị là `/ext-media-bak/…`. Ghép `https://p.lmes.jp` + path thì tải được | CVD-10 · CVD-11 · FD-17 | Còn — `/conversations/detail` 26 / 233 URL tương đối · `/friends/detail` 5 / 13 (lần 1: 26 / 235 · 6 / 13) | F-11 · F-13 |  |
| L-04 | `[MAJOR]` | §5.3 `/conversations` (JS-2) | L1591 「LOAの1対1チャット」 · L1621 `lmessage_friend_id`「/friends/detail、/do_action で使用します」 | Mọi dòng là friend 1:1, ID dùng được cho `/friends/detail`, `/do_action` | 2 dòng (61903630 hội thoại nhóm, 60435425) có trong `/conversations` nhưng **không có trong `/friends`**; `/friends/detail` → 404 | CV-30 | Còn (giống) | F-10 |  |
| L-05 | `[MAJOR]` | §2.5 rate limit | L651 「LOA単位」 · L657 書き込み 60リクエスト／分 | 1 bộ đếm / LOA; request thứ 61 trong phút → 429 | 70 POST trong cùng 1 cửa sổ (`X-RateLimit-Reset` giống nhau): **67 × 422 được xử lý**, chỉ 3 × 429. `X-RateLimit-Remaining` lặp giá trị (53 … 59, mỗi giá trị 2 lần) → nhiều bộ đếm song song. Ngay sau các 429, 1 POST favorite trong cùng cửa sổ vẫn được xử lý (200, đổi trạng thái — RL-08). Replay idempotency: Remaining 45 → 55 → 44 (ID-15) | RL-05 · RL-09 · RL-08 · ID-15 | Còn — 67 × 422 + 3 × 429 (lần 1: 65 + 5); thêm RL-08, ID-15 | F-03 |  |
| L-06 | `[MAJOR]` | §2.8 định dạng lỗi | L718 エラーレスポンスの形式 (JSON) · L741 lỗi chung | Lỗi trả JSON `{success, request_id, error}` | Trả **trang HTML Apache**, không JSON, không `X-Request-Id`: JSON bị cắt giữa chừng → 500 (2 / 5 lần, 3 lần còn lại 400 đúng) · URL ~9 KB → 414 · push `url=http://169.254.169.254/latest/meta-data/` → **403 HTML** (docs: 422 "internal address rejected") | RQ-15 · RQ-22 · PV-33f | Còn (giống) | F-07 · F-15 (PV-33f mới) |  |
| L-07 | `[MAJOR]` | §6.1 POINT | L1959 POINT 整数 (không nêu min / max) | Cộng / trừ điểm bình thường | `point_replace 2147483647` rồi `point_plus 1` → **−2147483648** (tràn số nguyên 32-bit), vẫn 200 | DW-PT-08 | Còn (giống) | F-05 |  |
| L-08 | `[MAJOR]` | §4.2 phân trang `/friend-info-fields` | L1082 · L642 | Built-in trước, custom sau; duyệt trang lấy đủ | `limit=2`: trang 1 = [-1, -2], trang 2–5 **lặp** [375325, 375323]; field built-in -3 … -10 không bao giờ xuất hiện | PG-FF-13 | Còn (giống) | F-06 |  |
| L-09 | `[MINOR]` | §3.2 `scenarios[]` (JV-8) | L870 「配信中のステップ配信」 | Chỉ scenario đang chạy | Trả cả `completed` (100) và `stopped` (20) trên toàn bot; friend 59907930 sau khi dừng SC vẫn có SC `stopped`. Khớp L904 「参加したステップ配信」 | FD-19 · SC-09 | Còn — completed 100 · stopped 20 (lần 1: 99 · 21) | — |  |
| L-10 | `[MINOR]` | §1.2 chỉ định friend (JV-7) | L509 「lmessage_friend_id または line_friend_id で指定します」 | Mọi use case nhận được cả 2 loại ID | `/friends/detail?line_friend_id=U…` → 400 `Missing required parameter 'lmessage_friend_id'` · `/do_action` với `["U…"]` (có / không `id_type`) → 400. Chỉ `/messages/*` nhận `line_friend_id` (PA-13, TA-03 khớp) | FD-06 · DW-JV7-01 · DW-JV7-02 | Còn (giống) | — |  |
| L-11 | `[MINOR]` | §5.4 `data` của `scenario` (JJ-103) | L1727 · L1764 「array [{type, content}]：…scenario」 | Phần tử luôn là `{type, content}` | 106 bản ghi là `[{scenario_name, start_day, start_time}]` (ghi nhận bắt đầu scenario) — khớp L1750; L1727 / L1764 thiếu dạng này | CVD-16 · SC-04 | Còn — 106 bản ghi (lần 1: 108) | — |  |
| L-12 | `[MINOR]` | §5.4 `scenario_empty_step` | L1752 `{scenario_name, start_day, start_time}` (すべて null の場合あり) | Luôn đủ 3 key (có thể null) | 2 bản ghi chỉ có key `scenario_name` | CVD-08 | Còn (giống) | — (mới) |  |
| L-13 | `[MINOR]` | §5.4 button panel | L1778 「ボタンには常にタイトル、本文、ボタンのラベルが含まれます」 | Luôn có title / text / buttons | 13 panel thiếu 1 trong 3 phần | CVD-09 | Còn (giống) | — (mới) |  |
| L-14 | `[MINOR]` | §4.4 thứ tự `/templates` | L1243 「フォルダ内は並び順の降順、同順位はIDの大きい順」 | Template tạo sau (ID lớn) đứng trước | `APIV1122_GRP` (16976065) ở vị trí 394, `APIV1122_EMPTY` (16976067, tạo sau) ở 395 → thứ tự **tăng** như màn テンプレート. Giả định 2 template cùng thư mục | MS-TP-03 | Còn (giống) | — (mới) |  |
| L-15 | `[MINOR]` | §3.2 / §4.2 giá trị SELECT | L903 · L1086 「label … /friends/detail で表示される値」 · L2378 都道府県 | Giá trị SELECT = đúng 1 `label`; -6 là 1 trong 47 tỉnh | Field 25442: `label` có khoảng trắng cuối, `value` không → không khớp chuỗi. -6 có giá trị `東京都_edit`, `dc 2`… ngoài 47 tỉnh | FD-16 | Còn (giống) | F-12 |  |
| L-16 | `[MINOR]` | §3.1 `emails` | L780 「完全一致」 | Khớp chính xác | Không phân biệt hoa / thường và cắt khoảng trắng 2 đầu | FR-23 · FR-25 | Còn (giống) | F-16 |  |
| L-17 | `[MINOR]` | §5.1 redirect của `url` media | L1416 「リダイレクトは追従します」 | Theo redirect | Redirect sang **host khác** (httpbin → p.lmes.jp) → 422 `media url returned HTTP 403` | PA-02 | Còn (giống) | F-09 |  |
| L-18 | `[MINOR]` | §5.1 `duration` | L1397 正の整数（ミリ秒） | Chỉ nhận số nguyên dương | `1.5` và chuỗi `"60000"` đều qua bước kiểm tra | PV-24 · PV-25 | Còn (giống) | F-17 |  |
| L-19 | `[MINOR]` | §2.8 sai path / method | L741 `Endpoint not found: {METHOD} {path}` | Sai method → 404 | `DELETE /v1/tags`, `PATCH /v1/do_action` **không có Content-Type** → 400 `Content-Type must be application/json` (kiểm Content-Type trước route). `PUT` có Content-Type → 404 đúng | RQ-09 · RQ-11 (RQ-10 khớp) | Còn (giống) | F-14 |  |
| L-20 | `[NIT]` | §5.1 message lỗi GIF | L1416 `Allowed: [image/jpeg, image/jpg, image/png]` | Thứ tự như docs | `Allowed: [image/jpg, image/jpeg, image/png]` | PV-37 | Còn (giống) | F-19 |  |

### 3.2 Mâu thuẫn ở §1 / §2 — server đứng về bên nào

> Lần 2 cho **cùng kết quả** ở mọi dòng. Chỉ là bằng chứng để Leader chốt, không phải kết luận docs nào đúng. "Bên khớp server" = câu chữ mô tả đúng hành vi hiện tại.

| Mã | Câu hỏi | Server thực tế | Bên khớp server | Test |
|---|---|---|---|---|
| JV-1 | Gặp 409 `conflict` thì gửi lại thế nào | Đổi chỉ khoảng trắng JSON đã ra 409 `conflict`; gửi đúng byte cũ → replay `Idempotency-Replayed: true` | Cả 2 mô tả đúng mã lỗi; chỉ hướng dẫn của JP (gửi lại đúng byte, key cũ) tránh được thực thi lần 2 | ID-04 · ID-05 |
| JV-3 | `scenario.stop` kèm `scenario_id` | Kèm `scenario_id` của SC2 vẫn dừng SC (dừng tất cả) | VN + JP §6 L1961; JP §1.4 L540 · §4.3 L1175 cần sửa | SC-07 · DV-X3 |
| JV-4 | ID lạ có luôn 404 không | Friend lạ trong `lmessage_friend_ids` (còn friend hợp lệ), `scenario_id` kèm stop, `handling_status_id` kèm detach → bị bỏ qua, 200 | VN L216; JP L722 thiếu 3 ngoại lệ | DV-X3 · DV-X4 · DV-X5 · DW-TG-07 · DW-HS-03 |
| JV-6 | Base URL có `/v1` | `/v1/tags` → 200 · `/tags` → 401 dạng khác Public API · `/v1/v1/tags` → 404 | **Đã đóng ở VN 1123**: VN L229 Base URL `https://api.lmes.jp` + đường dẫn `/v1/…` = JP L592 / L596 → khớp server | RQ-01 |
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
| JS-5 | Gỡ rồi gắn lại tag 1度のみ qua API | Action chạy lại (đổi 対応ステータス, gắn tag C) | JP L1947 về API. Leader 24/11: web cũng chạy lại → spec BR-07 (đã update) và kho TC-TAG-178 sai; câu 「（管理画面では再実行されません）」 của JP sai | DW-ACT-04 |
| JS-10 | Block có gỡ 対応ステータス không | Không gỡ (giữ 2139661) | JP L2105. Leader 24/11: web cũng không gỡ → spec `detail-friend` đã sửa, nay khớp | SC-12 |
| JS-15 | Chuỗi dòng log hệ thống | Gặp 4 chuỗi: メッセージ受信により追加 · 非表示しました · ブロックを解除しました · ブロックしました — không gặp chuỗi nào khác (không gặp ブロックされました trên bot này) | Khớp danh sách JP L1779 trên dữ liệu bot 45545 | CVD-13 |
| — (thứ tự áp action) | Thứ tự `tag.add` / `tag.remove` | add chạy trước remove bất kể thứ tự khai báo | JP L1945 (spec admin không nói) | DW-TG-03 |

### 3.3 Webhook転送 (§7)

#### 3.3.1 Kênh L Messageデータ転送 — nhận ở requestbin

Lần 2 chạy 12:51:12 – 13:06:35 JST: 11 bước gọi `/do_action` lên friend 59907930 (tag fixture A / B, field TXT / DATE / PT / SEL), mỗi bước chờ tối đa 80 giây xem requestbin có nhận request không, rồi khôi phục. Đọc thêm toàn bộ request requestbin đã nhận từ 23/11 để có đối chứng.

| ID | Mức | Chỗ docs JP | Khẳng định | Thực tế (lần 2) | Lần 1 | Kết quả | Quyết định Leader |
|---|---|---|---|---|---|---|---|
| W-01 | `[BLOCKER]` (JW-2) | L2131 · L2210 「tag の付与・解除、または friend_info の登録・更新・削除が行われた際に…転送します」 | Mọi thao tác tag / friend_info đều được forward | **Thao tác gọi trực tiếp qua Public API `/do_action` không được forward**: 10 bước cần có event (gắn / gỡ tag, gỡ rồi gắn lại, 2 thao tác tag trong 1 request, set / clear TEXT, set DATE, `point_replace` + `point_plus`, set SELECT, tag + friend_info trong 1 request) đều 200 nhưng **0 request** tới trong 80 giây / bước. Các thao tác tag / friend_info khác của bộ test API lúc 12:41 – 12:49 cũng không có request nào. **Đối chứng cùng friend, cùng khung giờ:** tag C (2740465) do 「タグ追加時アクション」 của tag ACT gắn (kích hoạt bởi `tag.add ACT` qua API) thì **có** forward: 12:43:35 · 12:43:37 · 12:43:55, trễ 1–2 giây | Giống (0 / 10; tag C forward 03:29:51 · 03:29:53 · 03:30:10) | FAIL | 24/11 (JW-2): không forward là đúng thiết kế — server đúng, docs JP L2210 sai |
| W-02 | — | L2157 · L2158 · L2274 – L2282 · L2286 – L2291 | Header | `Content-Type: application/json; charset=utf-8` · `X-Lme-Signature` dạng `whsec_…` (38 ký tự), **cùng 1 giá trị ở cả 10 request** từ 23/11 tới nay (secret thô, không phải HMAC theo body) · `X-Lme-Delivery-Id` UUID, mỗi request 1 giá trị · `X-Lme-Timestamp` epoch ms, sớm hơn lúc requestbin nhận ~0,05 – 0,4 giây (= lúc gửi) · không có `X-Line-Signature` · `User-Agent: okhttp/3.14.4` | Giống | PASS | |
| W-03 | — | L2217 – L2224 · L2241 – L2267 | Payload | `{"events":[…]}`; phần tử có `lmessage_friend_id` (int) · `line_friend_id` (string `U…`) · `type` · `action` · `tag_id` hoặc `field_id` (+ `value`) — đúng bảng §7.4 | Giống | PASS | |
| W-04 | — | L2229 – L2236 | Gom nhiều thao tác / request | Lần 2: mỗi request 1 phần tử. Mẫu 4 thao tác / 1 request vẫn chỉ có ở 23/11 02:38:44 (friend 6520035, toàn `tag/add`) → JW-13 (có trộn tag + friend_info trong 1 request không) vẫn chưa có bằng chứng | Giống | PASS | |
| W-05 | — | L2131 「操作が完了した直後」 · L2159 | Thời điểm · thành công | Tới 1–2 giây sau thao tác; requestbin trả 200, không có gửi lại | Giống | PASS | |
| W-06 | — | L2208 | Gắn lại tag đã có thì không báo | Không kết luận được: đường API không forward gì (W-01) | Giống | Không verify | |
| W-07 | — | L2221 · L2223 · L2224 | `clear` không có `value`; custom field dùng ID dương | **Lần này verify được một phần** nhờ 3 request **không do script test tạo** (24/11 04:18:01 · 04:19:09 · 04:19:14 JST, lúc không có lần chạy nào — thao tác ngoài API trên field 25799 của friend 59907930): `set` có `value` · **`clear` không có field `value`** · `field_id` = 25799 (dương) — khớp L2221 / L2223 / L2224. Field chuẩn (ID âm) chưa có mẫu | Không verify | PASS (phần đã có mẫu) | |
| W-08 | `[MINOR]` **(mới)** | L2224 `value`「操作後の項目の値」 | `value` là giá trị sau thao tác, client dùng được ngay | Field 25799 là field file PDF: `value` = **đường dẫn tương đối** `/ext-media-step/media/pdf/29/45545/…pdf` (không có host). Docs §7.4 không nói giá trị của field 画像 / PDF là đường dẫn, cũng không nói host để ghép — cùng loại vấn đề với L-03 ở API | — (chưa có mẫu) | FAIL | |

#### 3.3.2 Kênh LINE公式アカウントデータ転送 — nhận ở Google Apps Script

Lần 2 **không phân tích lại** kênh này (Apps Script chỉ ghi body vào sheet, không ghi header → điểm nặng nhất W-14 / JW-1 vẫn không kiểm được bằng cách này). Kết quả lần 1 (12 request từ 23/11 11:43 tới 24/11 02:37):

| ID | Mức | Chỗ docs JP | Khẳng định | Thực tế (lần 1) | Kết quả | Quyết định Leader |
|---|---|---|---|---|---|---|
| W-11 | — | L520 · L2130 | Forward mọi loại event | Gặp `message` (text, sticker) · `follow` · `unfollow` | PASS (các loại đã gặp) | |
| W-12 | — | L2173 · L2180 「加工や変換を行わずにそのまま」 | Body nguyên văn LINE | Body đúng định dạng webhook LINE (`destination` + `events[]` có `webhookEventId`, `deliveryContext`, `replyToken`, `mode`, `message.quoteToken`…) — so theo cấu trúc, không so được từng byte | PASS | |
| W-13 | — | L2130 「通常は数秒以内」 | Độ trễ | 2 – 4 giây từ `events[].timestamp` tới lúc Apps Script ghi | PASS | |
| W-14 | `[BLOCKER]` nếu lệch (JW-1) | L2130 · L2183 · L2344 | Kênh LINE có `X-Lme-Signature` · `X-Lme-Delivery-Id` · `X-Lme-Timestamp`; secret khác kênh LME | **Không kiểm được**: Apps Script không đọc được request header (chính L2344 cũng ghi vậy) | Không verify | 24/11 (JW-1): kênh LINE phải có `X-Lme-Signature` — kiểm khi code xong (§3.3.3) |

#### 3.3.3 Phần §7 chưa verify được và cần gì

| Chỗ docs JP | Khẳng định | Cần gì |
|---|---|---|
| L2130 · L2183 · L2279 · L2300 (JW-1, JW-3) | Kênh LINE có `X-Lme-Signature` (Leader đã chốt 24/11 — cần kiểm khi code xong); secret riêng từng kênh (Leader xác nhận 24/11 — web đã thêm) | Tạm đổi URL kênh LINE sang requestbin, chờ 1 phút, nhắn 1 tin vào bot → so header với kênh LME |
| L2161 · L2163 · L2280 · L2314 – L2316 · L2324 – L2335 | Gửi lại tối đa 3 lần cách 1 phút, cùng `X-Lme-Delivery-Id`; bảng lỗi hiển thị | Endpoint trả được 500 / 503 / 504 / 408 / 401 / 404 / chậm > 10 giây (requestbin hiện trả cố định 200) + xem màn 「Webhook転送」 → エラー一覧 |
| L2141 – L2145 · L2302 · L2307 | Cài đặt đọc lại mỗi 1 phút; sau 「再生成」 còn gửi secret cũ ≤ 1 phút | Thao tác bật / tắt / đổi URL / 再生成 trên màn web rồi bắn event liên tục |
| L2138 | Không gửi dữ liệu trước lúc bật | Tạo event khi kênh tắt → bật → xác nhận không nhận event cũ |
| L2210 (đường ngoài API) · L2223 · L2224 | Thao tác web / CSV / form / app gửi event đúng `field_id` âm cho field chuẩn | Thao tác trên web với friend 59907930: set / clear field chuẩn (-1 … -10) |
| L2182 | Bot hết hạn > 7 ngày / bị xoá thì không forward | Bot test riêng |
| L2151 | IP nguồn không cố định | Hỏi infra |

### 3.4 Hành vi docs JP không nói (thăm dò)

| ID | Chỗ docs JP | Thử | Thực tế |
|---|---|---|---|
| SD-02 | L1589 · L1626 | `last_message_date` sau khi push qua API | **Không đổi** (giữ giá trị trước đó 2026-11-24T05:37:09 dù tin API gửi lúc 12:46:07; lần 1 cũng vậy) — docs chỉ nói staff trả lời tay / 一斉配信 / ステップ配信 |
| SC-22 | L1962 | `resume` `start_from=99` (lớn hơn step cuối) | SC chuyển `completed`, có bản ghi `scenario_empty_step`; **終了後シナリオ SC2 chạy ngay và gửi step0** (VN L1973 có nói, JP im lặng) |
| FR-35 | L872 ↔ L776–L782 | `/friends?line_friend_ids=U…` | Tham số lạ bị **bỏ qua**, trả toàn bộ 35 friend → không có cách tra `lmessage_friend_id` từ LINE ID ngoài duyệt hết danh sách (JI-1) |
| CV-33 | L1611 | `/conversations?tag_ids=a&tag_ids=b` | Lặp tham số = OR (như `/friends` L786), docs `/conversations` không nói |
| CV-10 | L1600 · L732 | `confirm_status=abc` | 422 `confirm_status must be 0 (read) or 1 (unread), got: abc` (không phải 400) |
| CV-26 | L1606 | `tag_mode=xor` không kèm tag | 422 `tag_mode must be or\|and` dù L1606 nói chỉ có tác dụng khi có tag |
| DV-X10 | L1956 | `action: "ADD"` | Nhận chữ hoa (docs chỉ nói `type` không phân biệt hoa / thường) |
| TV-15 | L1516 | `template_id: "abc"` | 400 `Request body is invalid (malformed JSON or wrong field type).` |
| TV-13 | L1535 | Template nhóm rỗng + template_id giả trong cùng request | Server kiểm tồn tại của mọi `template_id` trước → lỗi 404 ở `templates[1]` ra trước 422 `has no sendable message` |
| ID-16 | L680 · L724 | 4 push đồng thời cùng key | 1 thực thi + 3 replay, cả 2 lần chạy 24/11 đều không gặp 409 `in_progress` (request đầu xong trước; 22/11 đã gặp `in_progress`) |
| ID-19 | L684 | Key có khoảng trắng giữa / ký hiệu | Được nhận, replay bình thường |
| ID-15 | L650 「再送したリクエストも1リクエストとして数えます」 | Replay idempotency có trừ hạn mức ghi không | Remaining 45 → **55** → 44 (lần 1: 42 → 41 → 40). Chuỗi không liên tục → nhiều bộ đếm (L-05); không kết luận được replay có bị trừ hay không |
| RL-08 | L649 「HTTP 429 が返されたリクエストは処理されません」 | Ngay trong cửa sổ đã có 429, gửi POST favorite đảo trạng thái | **200, favorite đổi yes → no** — request không bị 429 nên không kiểm được 「429 không được xử lý」; thêm bằng chứng hạn mức không đếm theo LOA (L-05). Lần 1 bỏ qua test này |
| SC-06 | L1177 | `followers_count` sau khi start | Cập nhật ngay (0 → 1) |
| SC-18 | L1779 | `unblock` qua API | Không tạo log 「ブロックを解除しました」 (F-18) |
| RQ-23 | L596 · L741 | `/v2/tags` | 404 `Unsupported API version: /v2/tags (only /v1 is available)` — message không có ở bảng L741 |
| CVD-12 | L1778 | Host của URL tuyệt đối | p.lmes.jp 192 · URL ngoài (w3schools, httpbin…) 14 · `step.lme.jp` 1 |
| CVD-17 | L1752 ↔ L1763 (JJ-104) | `message_type: unknown` | Không gặp; 9 bản ghi `action` |
| FD-09 · FD-12 | L894 · L899 · L903 | `line_name` null / `value` null | Không đủ dữ liệu để kết luận (không có friend thiếu tên LINE; 3 TEXT `null`) |

### 3.5 Không verify được (61 test + 1 điểm chuyển từ §2)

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
| 3 | AU-U03 | L601 | Key xem lại được ở 「API連携」, mỗi lần xem ghi 操作履歴 | Màn web | Xem key rồi kiểm **cả 2 chỗ** (JS-19): nút 「操作履歴」 của màn API連携 và 「接続設定」 → 「アクティビティログ」 → tab 「操作履歴」 |
| 4 | AU-U04 | L601 | Key mới dùng được ngay; key cũ dùng tới hạn → xoay vòng không gián đoạn | Cần phát hành key mới | Phát hành key mới, gọi song song 2 key, xoá key cũ |
| 5 | AU-U05 | L719 · L741 | Key đã xoá → 401 'API key has been deleted' | Không có key đã xoá để thử | Phát hành key test, xoá trên web rồi gọi GET /tags |
| 6 | AU-U06 | L720 · L741 | 403 'API key is no longer active' — chỉ khi dữ liệu không nhất quán; key bị 無効化 → 403 | Không dựng được trạng thái key này trên prd | Dev dựng dữ liệu key status=2 chưa hết hạn |
| 7 | AU-U07 | L720 · L741 | LOA đã xoá → 403 'Bot not found or not accessible' | Không xoá bot prd | Bot test riêng, phát hành key rồi xoá bot |
| 8 | AU-U08 | L514 | API連携 dùng được ở mọi gói kể cả gói free, không thu phí thêm | Bot 45545 là bot trả phí | Bot gói free phát hành key rồi gọi API |
| 9 | AU-U09 | L515 | Operator cần 主管理者 cấp quyền API連携 mới phát hành key được | Màn phân quyền web | Tài khoản 運用者 mở màn API連携 (Leader 24/11: mục 「API連携」 có trên màn phân quyền — vẫn nên chạy để xác nhận) |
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
| 43 | DW-U06 | L1947 | friend_info có action (選択肢 / 年月日 / ポイント — POINT chạy khi bằng đúng giá trị, không phải vượt ngưỡng — Leader xác nhận 24/11, JS-14; 1回のみ) | 4 field fixture không gắn action | Field test có action, đổi giá trị nhảy qua ngưỡng |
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

#### Điểm §2 chuyển sang đây — chưa verify, chưa tính là mâu thuẫn

> Leader 24/11: các điểm dưới chưa có bằng chứng chạy thật → rút khỏi bảng mâu thuẫn §2, giữ ở đây chờ verify. Verify xong mới quyết là mâu thuẫn hay không.

| ID | Mức ban đầu | Chỗ docs JP | Docs JP nói | Spec admin nói | Vì sao chưa verify | Cách verify |
|---|---|---|---|---|---|---|
| JS-13 | `[MINOR]` | §5.1 L1415 · §2.8 L721 | Hết hạn mức tin của LINE OA → 403 「LINEプランの配信上限に達しました。」 ngay lúc nhận request | `error-message/job/job-spec.md` L439, L442: request đầu vẫn gửi, LINE trả "monthly limit" rồi job mới bật cờ `isReachLineApiLimit` để chặn các request sau · L545 – L547: câu lỗi theo gói (spec reverse, cần kiểm chéo) | Không làm hết hạn mức LINE OA trên prd (cùng lý do PV-U05) | Bot test có LINE OA đã gần hết số tin tháng: gọi `/messages/push` liên tiếp — lần chạm hạn mức đầu tiên trả 403 ngay, hay 200 rồi lỗi ở 「エラー一覧」; các lần sau có 403 không |

### 3.6 Tác động lên prd trong lúc test (lần 2)

| Hạng mục | Chi tiết |
|---|---|
| Tin đã gửi tới friend 59907930 | **22 tin** theo bộ đếm của harness (trần 30; chi tiết `sent_log` trong `_evidence/_restore.json`): `/messages/push`, `/messages/template`, step0 của `APIV1122_SC` và của 終了後シナリオ `APIV1122_SC2` · thêm các dòng log 「非表示しました」 / 「ブロックしました」 và bản ghi bắt đầu / dừng scenario trong lịch sử chat. `scenario.start`: 3 / 3 lần |
| Trạng thái friend 59907930 | Snapshot trước phần ghi → khôi phục 12:49:01 – 12:49:22: tag · friend_info fixture · 対応ステータス 2169601 · favorite · confirm_status (`unread`) — **so lại không còn chênh lệch** (`_restore.json`: `ok: true`, `diff_after: []`). Script webhook (12:51 – 13:06) cũng khôi phục OK (tag + 4 field fixture về snapshot, `restore_ok: true`) |
| Còn lại trên friend 59907930 | `scenarios[]` có lịch sử `APIV1122_SC` / `APIV1122_SC2` (`stopped` / `completed`) — không còn step chờ gửi · các dòng log và tin test trong lịch sử chat |
| Webhook | Kênh LME đã gửi 3 request (tag C do action của tag ACT, 12:43) tới requestbin bên thứ ba, có LINE user ID của friend 59907930. 11 bước webhook qua API không phát sinh request nào (W-01) |
| Rate limit | 1 burst 70 POST `/do_action` không hợp lệ (422, không tác dụng phụ) trong cửa sổ kết thúc 12:49:00 JST. Người khác dùng API ghi của bot 45545 trong phút đó có thể đã gặp 429 |
| Không đụng | Field IMAGE / FILE / built-in · friend khác 59907930 (chỉ đọc) · fixture ngoài `APIV1122_*` |

## 4. Câu hỏi gửi WSSJ / dev và việc sau review

> Chỉ để Leader copy — **chưa gửi đi đâu**. Xếp theo mức nặng. Mỗi câu ghi `[JP 追記案 2026/11/23 · mục]` để bên nhận tra được. Câu nào live đã có câu trả lời thực tế thì ghi kèm, để bên nhận chỉ cần chốt "server sai" hay "docs sửa theo server".

### 4.1 Câu hỏi

| # | Mức | Mã | Câu hỏi | Live 24/11 đã thấy |
|---|---|---|---|---|
| 1 | `[BLOCKER]` | JW-1 | [JP · §7.1 L2130 / §7.3 L2183 / §7.8 L2344] Kênh 「LINE公式アカウントデータ転送」 có gửi `X-Lme-Signature` / `X-Lme-Delivery-Id` / `X-Lme-Timestamp` không? Spec admin (FA-047 §1.2, BR-20, BR-44) nói kênh LINE không ký. Nếu đây là yêu cầu mới thì docs chỉ được phát hành sau khi code xong. → **Leader chốt 24/11: có** (spec admin đã update). Còn hỏi dev: code kênh 1 đã gửi header chưa / khi nào xong | Chưa kiểm được (Apps Script không đọc header) |
| 2 | `[BLOCKER]` | JW-2 | [JP · §7.4 L2210] Thao tác tag / friend_info gọi qua Public API `/do_action` có được chuyển tiếp ở kênh 「L Messageデータ転送」 không? Docs JP và spec admin đều nói có. → **Leader chốt 24/11: không** (spec admin đã update). Còn gửi WSSJ: sửa L2210, ghi rõ 「API経由の操作は転送されません」 · hỏi tag / friend_info do action dây chuyền sau thao tác API có forward không (prd: có) | 0 / 10 bước qua API được forward ở **cả 2 lần** chạy 24/11; tag do 「タグ追加時アクション」 gắn thì có (W-01) |
| 3 | `[BLOCKER]` | JS-1 · L-01 | [JP · §6.1 L1959] `value` TEXT dài bao nhiêu thì ghi được? Hiện vượt cột DB thì server trả 200 mà không lưu — đây là bug server (phải 422) hay docs phải ghi giới hạn từng field (TEXT 500 · -1 128 · -3 255)? | 501 / 2.000 ký tự → 200 nhưng giữ giá trị cũ, cả 2 lần (L-01) |
| 4 | `[MAJOR]` | JV-1 | [JP · §2.6 L680 / §2.8 L731 · VN L324] Gặp 409 `conflict`: giữ key cũ + gửi lại đúng byte body gốc (JP) hay đổi key mới (VN)? Live: chỉ đổi khoảng trắng JSON cũng ra 409 | Đổi khoảng trắng JSON → 409; đúng byte cũ → replay |
| 5 | `[MAJOR]` | JV-2 | [JP · §2.6 L680 · VN L417] Sau 5xx của POST, "không thấy tin ở `/conversations/detail`" có đủ để tự gửi lại không? | Có request 200 mà tin không có trong lịch sử (22/11) → "không thấy" ≠ "chưa gửi" |
| 6 | `[MAJOR]` | JV-3 | [JP · §1.4 L540 / §4.3 L1175 ↔ §6 L1961 · VN L2120] `scenario.stop` dừng đúng scenario `scenario_id` hay dừng tất cả? | Dừng tất cả, `scenario_id` bị bỏ qua |
| 7 | `[MAJOR]` | JV-102 | [JP · §5.3 L1589 / L1626] `last_message_date` cập nhật khi nào (staff trả lời tay / 一斉配信 / ステップ配信 / tin gửi qua API)? Client có được dùng làm mốc đồng bộ không? | ステップ配信 và tin `/messages/push` **không** đổi field này |
| 8 | `[MAJOR]` | JV-103 | [JP · §5.3 L1589] Friend bị chặn có trong `display_status` mặc định không? | Có (4 `blocked` + 4 `block` trong danh sách mặc định) |
| 9 | `[MAJOR]` | JV-104 · W-08 | [JP · §5.4 L1690 ↔ L1778 · §3.2 L903 · §7.4 L2224] URL media luôn tuyệt đối hay có đường dẫn tương đối? Prefix thật là gì (`/ext-media/`, `/ext-media-step/`, `/ext-media-bak/`)? URL có hết hạn không? | `/conversations/detail` 26 / 233 URL tương đối (`/ext-media/`, `/ext-media-step/`) · `/friends/detail` 5 / 13 (`/ext-media-bak/`) · webhook field PDF cũng là đường dẫn tương đối (W-08, §7.4 L2224) |
| 10 | `[MAJOR]` | JJ-101 · JS-6 | [JP · §5.1 L1364 ↔ §6.1 L1947] Cách "gửi hàng loạt bằng ステップ配信 + `scenario.start`" sẽ dừng scenario đang chạy của friend — docs có thêm cảnh báo tại L1364 không? | start dừng scenario khác, xoá step chờ |
| 11 | `[MAJOR]` | JS-2 · L-04 | [JP · §5.3 L1591 / L1621] `/conversations` có hội thoại nhóm / hội thoại không có trong `/friends` — server có lọc không, hay docs ghi cách nhận biết? | 2 hội thoại không có ở `/friends`, `/friends/detail` → 404 |
| 12 | `[MAJOR]` | JS-3 | [JP · §6.1 L1947] Start cùng scenario > 10 lần / giờ: bị bỏ qua (docs) hay vẫn chạy (spec job chỉ cảnh báo, live 22/11 chạy cả 15 lần)? | Không chạy lại (ràng buộc an toàn) — 22/11: chạy cả 15 lần |
| 13 | `[MAJOR]` | JS-4 | [JP · §6.1 L1947 / §6.2 L2105] `unblock` friend đang chặn OA: API ghi `normal` (docs) — web giữ chặn. Chấp nhận khác web hay sửa server? → **Leader 24/11: bỏ khỏi mâu thuẫn** (không cần hỏi) | Chưa verify (không có friend test chặn OA) |
| 14 | `[MAJOR]` | JS-5 | [JP · §6.1 L1947] Tag 1度のみ gỡ rồi gắn lại qua API thì action chạy lại (khác web) — đây là thiết kế? → **Leader chốt 24/11: web cũng chạy lại.** Gửi WSSJ: sửa L1947 「APIは現在付いているタグだけで判定し、過去の履歴は考慮しないため、一度外したタグをAPIで再付与するとアクションが再実行されます（管理画面では再実行されません）。」 → 「過去の付与履歴は考慮しないため、一度外したタグを再付与するとアクションが再実行されます（管理画面で付与した場合も同様です）。」 · VN 1123 L1658 có cùng câu sai → bỏ "(khác LME web — trên web hành động không chạy lại trong trường hợp này)", thay "(giống khi gắn lại trên LME web)" | Khớp JP: gỡ rồi gắn lại tag ACT qua API → action chạy lại (DW-ACT-04, cả 2 lần) |
| 15 | `[MAJOR]` | JS-7 | [JP · §1.3 L515] Hiện 主管理者 có cấp được quyền 「API連携」 cho 運用者 không? Spec FA-046 BR-26 / R-15: mục này thiếu `menu_id` nên không hiện ở màn phân quyền → **Leader xác nhận 24/11: có trên màn phân quyền** (cả 「API連携」 lẫn 「Webhook転送」). Spec đã update, docs JP L515 giữ nguyên — **không cần hỏi WSSJ** | Chưa verify (màn web) |
| 16 | `[MAJOR]` | JW-3 · JW-11 | [JP · §7.1 L2135 / §7.6 L2300] Secret theo kênh hay 1 secret / LOA? Kênh LINE xem secret ở đâu? → **Leader xác nhận 24/11: mỗi kênh 1 secret riêng** (JW-3 không cần hỏi); còn sửa câu đầu L2300 (JW-11) | Kênh LME: 1 giá trị `whsec_…` cố định |
| 17 | `[MAJOR]` | L-05 | [JP · §2.5 L651 / L657] Hạn mức 60 POST / phút đếm theo LOA hay theo node? | 67 × 422 + 3 × 429 trong 1 cửa sổ; `X-RateLimit-Remaining` lặp; POST ngay sau 429 vẫn được xử lý (L-05) |
| 18 | `[MAJOR]` | L-06 | [JP · §2.8 L718] Có cam kết mọi lỗi là JSON không? Hiện có trang HTML Apache (JSON bị cắt → 500, URL dài → 414, URL metadata nội bộ → 403) | JSON bị cắt → 500 HTML 2 / 5 lần · URL ~9 KB → 414 HTML · URL metadata nội bộ → 403 HTML (L-06, cả 2 lần) |
| 19 | `[MAJOR]` | L-07 | [JP · §6.1 L1959] POINT có min / max không? Hiện tràn số nguyên 32-bit, vẫn 200 | `2147483647` + 1 → `-2147483648`, vẫn 200 (L-07) |
| 20 | `[MAJOR]` | L-08 | [JP · §4.2 L1082] `/friend-info-fields` với `limit` nhỏ lặp trang, mất field built-in — bug server? | `limit=2`: trang 2 – 5 lặp [375325, 375323], không bao giờ ra field -3 … -10 (L-08) |
| 21 | `[MINOR]` | JV-4 · JV-5 · JV-7 · JV-8 · JV-9 · JV-10 | Các điểm JP ↔ VN mức MINOR / NIT ở §1.1 — mỗi điểm đã có (A) / (B), chỉ cần bên nhận chọn 1 | Xem §3.2 |
| 22 | `[MINOR]` | JS-8 · JS-9 · JS-15 · JS-18 · JS-19 · JS-20 · JW-12 … JW-25 | Các điểm JP ↔ spec admin mức MINOR / NIT ở §2.1 / §2.2 | Xem §3.2 |

### 4.2 Việc sau review

1. Leader đọc §1.1 → §2.2, điền cột `Quyết định Leader` (chọn (A) hoặc (B) cho từng điểm).
2. Gửi câu hỏi §4.1 cho WSSJ / dev (Leader tự gửi). `[BLOCKER]` còn mở: JS-1. JW-1, JW-2 Leader đã chốt 24/11 — chỉ còn phần sửa docs / hỏi tiến độ code ở câu 1, 2.
3. Điểm chọn "server sai" → tạo ticket bug (kèm `test id` + dòng trong `_evidence/_live-results.json`).
4. Điểm chọn "spec admin cần update" → cập nhật `spec-features/admin/<feature>` (đúng file / dòng đã trích).
5. Mục §3.5 (không verify được) → giao tester làm trên web / app LINE / bot riêng, hoặc `/write-tc` để viết TC `Surface = public-api`.

## Phụ lục A — Bảng phạm vi đối chiếu phần API với spec-features/admin

> Kết quả: `Khớp` · `Trái → JS-n` · `Docs im lặng` (admin có rule, JP không nói) · `Spec admin không nói` · `Khác web — docs ghi rõ` (JP tự nói khác web, không tính finding).

| Mục JP | Rule | Nguồn spec admin (file + dòng) | Kết quả |
|---|---|---|---|
| §1.5 · §2.1 · §2.3 – §2.8 · §8.2 (phần API chung) | Base URL, định dạng request / ngày giờ, phân trang, rate limit + header, response chung, mã lỗi chung, retry | — | Spec admin không nói — chỉ có ở hợp đồng API |
| §1.3 利用プラン L514 | API連携 dùng được mọi gói kể cả Free, không thu phí | `api-integration/web/logic-spec.md` L335 – L346 §11 (không kiểm gói) | Khớp |
| §1.3 利用プラン L514 | Bot hết hạn hợp đồng có vào màn API連携 được không | `api-integration/web/logic-spec.md` L344 (`IsExpire` → redirect) | Docs im lặng |
| §1.3 利用プラン L514 · §2.8 L721 · §5.1 L1415 | Gửi tin chịu 「契約プランの月間配信通数の上限」 | `chat-11/feature-spec.md` L469 BR-07 · `error-message/job/job-spec.md` L438 | Leader 24/11: bỏ khỏi mâu thuẫn (JS-12) |
| §1.3 利用権限 L515 | 主管理者 cấp quyền API連携 cho 運用者 | `api-integration/web/logic-spec.md` L379 BR-26 · L441 R-15 | Trái → JS-7 (Leader 24/11: spec sai, đã update → nay **Khớp**) |
| §1.3 利用権限 L515 | Cấp quyền theo từng 運用者 | `staff-management/feature-spec.md` L297 – L311, L722 – L724 | Trái → JS-9 |
| §1.3 利用権限 L515 | Không có quyền → không phát hành key | `api-integration/web/logic-spec.md` L342 | Khớp |
| §1.3 利用権限 L515 | Bot Free không thêm được staff | `staff-management/feature-spec.md` L193, L719 | Docs im lặng |
| §1.3 利用権限 L515 | Staff có quyền thấy full key của mọi key (kể cả key 主管理者 phát hành) | `api-integration/web/logic-spec.md` L428 R-02 | Docs im lặng |
| §2.2 L601 | Quyền full / read; hạn 1日 / 1週間 / 30日 (mặc định) / 無期限 | `api-integration/web/logic-spec.md` L359 BR-06 · L360 BR-07 | Khớp (UI gọi 「全権限」 / 「読み取り専用」) |
| §2.2 L601 | Hết hạn 23:59:59 JST ngày phát hành + N; ví dụ 20/11 + 30 → 20/12 | `api-integration/web/logic-spec.md` L361 BR-08 · L189 | Khớp |
| §2.2 L601 | Không gia hạn / không đổi sang 無期限 | `api-integration/web/logic-spec.md` L46 – L70 (không có EP sửa key) | Khớp |
| §2.2 L601 | Tối đa 10 key / LOA, tính cả key hết hạn chưa xoá | `api-integration/web/logic-spec.md` L357 BR-04 | Khớp |
| §2.2 L601 | Tên key ≤ 50 ký tự, không trùng | `api-integration/web/logic-spec.md` L355 – L356 BR-02, BR-03 | Docs im lặng |
| §2.2 L601 | Xem lại key; mỗi lần xem ghi 操作履歴 (không nói của màn nào) | `api-integration/web/logic-spec.md` L365 BR-12 · L372 BR-19 | Trái → JS-19 |
| §2.2 L601 | Chỉ nhận key ở header `X-LME-API-KEY` | `api-integration/web/logic-spec.md` L450 §15 · L232 | Leader 24/11: bỏ khỏi mâu thuẫn (JS-23) |
| §2.2 L601 | Key mới dùng ngay; key cũ dùng tới hạn | `api-integration/web/logic-spec.md` L450 §15 (tầng `/v1` ngoài source) | Spec admin không nói |
| §2.2 L602 | `lme_live_sk_<32hex>`, cấp theo LOA | `api-integration/web/logic-spec.md` L362 BR-09 | Khớp |
| §2.2 L606 · §2.8 L741 | 403 `no longer active` chỉ khi dữ liệu không nhất quán | `api-integration/web/logic-spec.md` L301 – L310 §9 | Leader 24/11: bỏ khỏi mâu thuẫn (JS-24) |
| §2.2 L608 | Key read gọi API ghi → 403 | `api-integration/web/logic-spec.md` L359 BR-06 ("áp quyền do Public API ngoài") | Spec admin không nói |
| §2.6 L680 – L684 | Idempotency theo API key; trạng thái đang xử lý; lưu response | `api-integration/web/logic-spec.md` L403 (`api_idempotency_keys`: UNIQUE `api_key_id` + key, `status` 0 / 1, `response_body`) | Khớp |
| §2.6 L680 | Lưu ≥ 24 giờ rồi dọn định kỳ | `api-integration/web/logic-spec.md` L452 (job dọn chưa có trong source) | Spec admin không nói |
| §2.5 L649 | 429 không hiện ở 送信エラー一覧 | `error-message/feature-spec.md` L580 – L591 (enum nguồn không có API) | Spec admin không nói |
| §3.1 L778 | `line_names` gần đúng theo LINE名 / システム表示名 | `friend-list/web/logic-spec.md` L404 (`friend_name`: `name` / `view_name` LIKE) | Khớp |
| §3.1 L779 | `tag_ids` chỉ OR; không có `tag_names` | `friend-filter` (web có AND / OR) | Khớp (API hẹp hơn web) |
| §3.1 L780 | `emails` khớp chính xác | `friend-list/web/logic-spec.md` L395 (keyword web tìm LIKE trên email) | Spec admin không nói (khác tính năng; live F-16: không phân biệt hoa thường + trim) |
| §3.1 L781 – L782 | Lọc theo ngày kết bạn JST | `friend-list/feature-spec.md` L186 (`followed_at`) | Khớp |
| §3.1 L798 | Thứ tự ngày kết bạn mới nhất trước | `friend-list/web/logic-spec.md` L76 (`followed_at DESC`) | Khớp |
| §3.1 L798 | Gồm friend chặn OA / bị LME chặn / ẩn | `friend-list/web/logic-spec.md` L44, L61 (`is_blocked = 0`) · `friend-list/feature-spec.md` L474 BR-03 | Khác web — Leader đã quyết không flag |
| §3.1 L799 – L800 | `added_time`; `friendtype` new / old | `friend-list/feature-spec.md` L451 (`followed_at` + `is_old_friend`) | Khớp |
| §3.2 L895 – L897 | `system_name` = -1 · `email` = -3 · `phone` = -2 | `friend-information/web/logic-spec.md` L418 – L430 BR-10 | Khớp |
| §3.2 L899 | `friend_info[]` chỉ gồm field có giá trị | `friend-information/db/db-mapping.md` L93 (`friend_information_value` theo friend) | Khớp |
| §3.2 L903 | POINT đọc ra là number, có thể thập phân | `friend-list/feature-spec.md` L203 (Number input) | Spec admin không nói về thập phân |
| §3.2 L903 | DATE dạng cũ (`2026/1/5`) được chuẩn hoá | `detail-friend/web/logic-spec.md` L293 (web nhận `Y-m-d` hoặc `Y/m/d`) | Khớp |
| §3.2 L903 | SELECT trả label; -6 trả tên tỉnh | `friend-information/db/db-mapping.md` L93 (lưu option text) · L455 (`province`) | Khớp (live F-12: có giá trị -6 ngoài 47 tỉnh) |
| §3.2 L903 | IMAGE / FILE trả URL | `detail-friend/feature-spec.md` L363 · `web/api-spec.md` L108, L800 – L808 | Leader 24/11: bỏ khỏi mâu thuẫn (JS-17) |
| §3.2 L907 | `scenarios[].status` following / completed / stopped | `scenario/db/db-mapping.md` L126, L139 – L143 | Khớp (spec không nói map 1–1) |
| §3.2 L907 · §6.2 L2105 | Trạng thái scenario sau khi LME chặn friend | `friend-list/feature-spec.md` L479 BR-08 · `scenario/db/db-mapping.md` L126 | Leader 24/11: bỏ khỏi mâu thuẫn (JS-25) |
| §4.1 L1003 | Màn quản trị không hiện tag ID | `tag-management/ui/ui-spec.md` (không có cột ID) | Khớp |
| §4.1 L1020 | Không gồm tag đã xoá | `tag-management/feature-spec.md` L634 BR-08 | Khớp |
| §4.1 L1020 | ID giảm dần, khác thứ tự kéo-thả | `tag-management/feature-spec.md` L580, L641 BR-15 | Khác web — docs ghi rõ |
| §4.1 L1023 | `friend_count` | `tag-management/feature-spec.md` L578 (`count_user_tag`) | Khớp |
| §4.2 L1082 | Trả cả field 画像 / PDF | `friend-information/web/logic-spec.md` L62 · `feature-spec.md` L390, L424 – L425 | Leader 24/11: bỏ khỏi mâu thuẫn (JS-22) |
| §4.2 L1082 | Thứ tự field custom | `friend-information` (field theo folder) | Docs im lặng |
| §4.2 L1085 · §6.1 L1958 · §6.2 L2104 | IMAGE / FILE không cập nhật qua `/do_action` | `action-settings/db/db-mapping.md` L858 – L868 §6.3 (type 4 / 5 "Không hiển thị trong action") | Khớp action web (màn 友だち詳細 upload được — `detail-friend/feature-spec.md` L363; docs không nói) |
| §4.2 L1086 · §8.1 L2378 | `options` chỉ SELECT; -6 cố định 47 | `bill-item/feature-spec.md` L377 · `friend-information/web/logic-spec.md` L433 | Khớp |
| §4.3 L1174 | Không gồm scenario đã xoá | `scenario/feature-spec.md` L469 (xoá cascade) | Khớp |
| §4.3 L1174 | Thứ tự ID giảm dần | `scenario/web/logic-spec.md` L35, L88 · `feature-spec.md` L61 – L62 | Leader 24/11: bỏ khỏi mâu thuẫn — thứ tự API không so với màn web (JS-21) |
| §4.3 L1177 – L1179 | 3 số đếm = 購読中 / 読了済 / 途中で終了 | `scenario/feature-spec.md` L72 – L74, L384 – L386 | Khớp nhãn |
| §4.3 L1177 – L1179 | Số đếm là counter cache, không realtime | `scenario/feature-spec.md` L384 – L386 | Docs im lặng |
| §4.4 L1243 | Loại template con / template nội bộ | `message-template/feature-spec.md` L98 (`in_park = 0`) | Khớp |
| §4.4 L1243 | Không gồm template trong thư mục đã xoá | `message-template/feature-spec.md` L301 (xoá thư mục = xoá cứng template bên trong) | Khớp |
| §4.4 L1243 | Thư mục 未分類 đứng đầu | `message-template/feature-spec.md` L299 | Khớp |
| §4.4 L1243 | Trong thư mục: `position` giảm dần | `message-template/feature-spec.md` L99 · `web/logic-spec.md` L520 – L529 §7.14 | Không so (Leader 24/11: thứ tự API không so với màn web — JS-11 bỏ) |
| §4.5 L1304 | Danh sách 対応ステータス, không phân trang | `chat-setting/feature-spec.md` L56 | Khớp |
| §4.5 L1304 | Thứ tự trả về | `chat-setting/feature-spec.md` L56 (`position ASC, id DESC`) | Docs im lặng |
| §5.1 L1362 | Không gắn 送信者プロフィール | `chat-11/feature-spec.md` L476 BR-14 | Khác web — docs ghi rõ |
| §5.1 L1364 | Cùng nội dung nhiều friend → `scenario.start` | `detail-friend/web/logic-spec.md` L244 – L250 | Trái → JS-6 |
| §5.1 L1364 | Tin API hiện ở chat 1:1, đếm 配信通数 như gửi từ màn quản trị | `chat-11/feature-spec.md` L469 BR-07 | Khớp |
| §5.1 L1373 – L1378 · §8.2 L2393 – L2396 | Text 5.000 · ảnh JPEG/PNG 10 MB · video MP4 200 MB · audio 200 MB | `message-template/feature-spec.md` L443, L620 · `ui/ui-spec.md` L351 – L352 | Khớp |
| §5.1 L1379 · L1395 · §8.2 L2396 | Audio nhận MP3 | `message-template/ui/ui-spec.md` L352 · `feature-spec.md` L443 · `chat-11/web/api-spec.md` L305 | Trái → JS-8 |
| §5.1 L1396 | `preview_url` bỏ trống → dùng `url` | `chat-11/web/api-spec.md` L303 (web resize 1040px + thumbnail 240px) | Khác web — docs nói hành vi API (không nói khác web) |
| §5.1 L1384 | `[FRIEND_INFO_*]` built-in + custom (lưu dạng ID mã hoá) | `message-template/web/logic-spec.md` L501 – L518 §7.13 | Khớp |
| §5.1 L1384 | `{name}` / `[date…]` / `[remain]` | — | Spec admin không nói |
| §5.1 L1384 | URL trong text rút gọn theo cài đặt bot | `chat-11/feature-spec.md` L477 BR-15 | Khớp |
| §5.1 L1398 · §5.2 L1518 | `mark_confirmed`; không áp 「返信時の自動確認済み変更」 | `chat-11/feature-spec.md` L470 BR-08 | Khác web — docs ghi rõ |
| §5.1 L1415 | 403 trần 1.000 tin Free | `chat-11/feature-spec.md` L469 BR-07 | Khớp rule (câu chữ khác web 「配信数上限に達しています」 — Leader đã OK câu API, tham khảo) |
| §5.1 L1415 · §2.8 L721 | 403 hết hạn mức LINE OA lúc nhận request | `error-message/job/job-spec.md` L439, L442, L545 – L547 | Chưa verify → JS-13 chuyển §3.5 (Leader 24/11) |
| §5.1 L1415 | 422 bot hết hạn > 7 ngày | `scenario/feature-spec.md` L598 | Khớp |
| §5.1 L1415 | 422 friend bị chặn | `chat-11/feature-spec.md` L471 BR-09 | Khớp rule (câu chữ khác web, tham khảo) |
| §5.1 L1409 · §5.4 L1723 | Tin gửi lỗi không có trong `/conversations/detail` | `chat-11` (không mô tả hiển thị tin lỗi) | Spec admin không nói |
| §5.x (không có mục) | Tin gửi qua API có tính vào 配信数アラート không | `notify-setting/feature-spec.md` L560 – L571 | Docs im lặng |
| §5.2 L1503 | Gửi được mọi loại template; nhóm → nhiều tin | `message-template/feature-spec.md` L39 | Khớp |
| §5.2 L1503 | Template nhóm có cài đặt gửi trễ 2 – 5 giây | `message-template/feature-spec.md` L233 – L235, L794 (`is_delay_message`) | Docs im lặng |
| §5.2 L1517 | `edited_content` ≤ 5.000 | `message-template/feature-spec.md` L620 | Khớp |
| §5.2 L1535 | Template đơn rỗng: 200 rồi lỗi gửi | `error-message/job/job-spec.md` L437 (lỗi `006`) | Khớp |
| §5.3 L1591 · L1620 | Favorite trước, rồi tin mới nhất | `chat-11/feature-spec.md` L464 BR-02 | Khớp |
| §5.3 L1591 · L1621 | Danh sách = chat 1:1; ID dùng được cho `/friends/detail`, `/do_action` | `chat-11/feature-spec.md` L119 – L120 | Trái → JS-2 |
| §5.3 L1589 | Friend bị chặn chỉ ra khi `display_status=all` | `chat-11/feature-spec.md` L119 | Leader 24/11: bỏ khỏi mâu thuẫn (JS-16) |
| §5.3 L1589 · L1626 | `last_message_date` đổi khi staff trả lời | `chat-11/feature-spec.md` L57 | Khớp |
| §5.3 L1600 · L1627 | `confirm_status` 0 = 確認済み / 1 = 未確認 | `chat-11/db/db-mapping.md` L486 – L487 | Khớp |
| §5.3 L1601 – L1602 | Lọc theo 対応ステータス ID / tên | `chat-setting/feature-spec.md` L56 | Khớp |
| §5.3 L1601 | Xoá 対応ステータス → hội thoại về null, ID cũ mất | `chat-setting/feature-spec.md` L86, L312 BR-02 | Docs im lặng |
| §5.3 L1603 – L1606 | `line_names` theo LINE名 / システム表示名; tag AND / OR | `chat-11/feature-spec.md` L121 – L122, L466 BR-04 | Khớp |
| §5.3 L1607 | `display_status` display / hidden / all | `chat-11/feature-spec.md` L119 – L120 | Khớp |
| §5.4 L1700 | Free 180 ngày / trả phí 365 ngày | — | Spec admin không nói |
| §5.4 L1729 – L1731 | `display_status` / `block_status` / `favorite` | `chat-11/db/db-mapping.md` (`is_hide`, `is_blocked`, `is_bookmark`) · `friend-list/feature-spec.md` L472 BR-01 (`blocked_by`) | Khớp |
| §5.4 L1779 | Log hệ thống: null hoặc 4 chuỗi cố định | `chat-11/ui/ui-spec.md` L88 – L89 | Trái → JS-15 |
| §6.2 L2105 unblock | Bỏ chặn có tạo log không | `friend-list/web/logic-spec.md` L173 (web tạo message unblock) | Docs im lặng (live F-18: API không tạo log) |
| §6.1 L1945 | Validate trước, all-or-nothing; thứ tự thực thi; friend LOA khác bị bỏ qua | — | Spec admin không nói — chỉ có ở hợp đồng API |
| §6.1 L1947 tag.add | Action của tag: テンプレート / タグ / 友だち情報 / ステップ配信 / その他 | `tag-management/feature-spec.md` L742 | Khớp |
| §6.1 L1947 tag.add | 1度のみ: gắn lại sau khi gỡ thì chạy lại | `tag-management/feature-spec.md` L633 BR-07 | Trái → JS-5 (Leader 24/11: spec sai, đã update BR-07 → nay **Khớp**; riêng câu 「管理画面では再実行されません」 của JP sai) |
| §6.1 L1947 人数上限 | Không gắn, không lỗi; action đạt giới hạn 1 lần / friend hoặc mỗi lần | `tag-management/feature-spec.md` L631 – L632 BR-05, BR-06 · `db/db-mapping.md` L461 – L462 | Khớp |
| §6.1 L1947 friend_info | Action ở 選択肢 / 年月日 / ポイント; 記述 không có; chế độ 1 lần không chạy lại | `friend-information/feature-spec.md` L417 – L426 BR-02 · L463 – L466 BR-04 · `action-settings/db/db-mapping.md` L858 – L868 | Khớp |
| §6.1 L1947 friend_info | ポイント chạy khi "bằng đúng" giá trị | `friend-information/feature-spec.md` L426 BR-02 | Trái → JS-14 (Leader 24/11: spec sai, đã sửa BR-02 → nay **Khớp**) |
| §6.1 L1947 scenario | 1 friend 1 scenario; start dừng scenario cũ, xoá step chờ | `detail-friend/web/logic-spec.md` L244 – L250 | Khớp |
| §6.1 L1947 scenario | > 10 lần / giờ → bỏ qua | `scenario/job/job-spec.md` L259 – L265 · `feature-spec.md` L601 | Trái → JS-3 |
| §6.1 L1947 tag + scenario | Scenario chọn trực tiếp trong tag thắng; action scenario của tag không xác định | `tag-management/feature-spec.md` L605, L742 | Trái → JS-20 |
| §6.1 L1947 blocked OA | Tag / friend info / trạng thái vẫn áp; action của tag vẫn chạy; `scenario.start` bị bỏ qua | `tag-management` · `action-settings` (không có rule friend chặn OA) | Spec admin không nói |
| §6.1 L1947 · §6.2 L2105 block | Dừng scenario, xoá step chờ, log 「ブロックしました」 | `detail-friend/feature-spec.md` L200 – L210 | Khớp |
| §6.2 L2105 block | Giữ 対応ステータス | `detail-friend/feature-spec.md` L205 · `web/api-spec.md` L362 | Trái → JS-10 (Leader 24/11: spec sai, đã sửa → nay **Khớp**) |
| §6.1 L1947 unblock | Friend đang chặn OA → trạng thái về normal | `friend-list/feature-spec.md` L472 – L473 BR-01, BR-02 · `web/logic-spec.md` L168 – L176 | Leader 24/11: bỏ khỏi mâu thuẫn (JS-4) |
| §6.2 L2098 · L2105 | block / unblock / show / hide | `action-settings/shared-spec.md` L398 (1=ブロック, 2=解除, 3=表示, 4=非表示) | Khớp |
| §6.2 L2105 hide | Ẩn + 確認済み + log 「非表示しました」 | `chat-11/feature-spec.md` L467 BR-05 | Khớp |
| §6.2 L2105 favorite | Lên đầu `/conversations` | `chat-11/feature-spec.md` L464 BR-02 | Khớp |
| §6.1 L1963 · §6.2 L2097 | `attach` thay trạng thái hiện tại / `detach` gỡ | `action-settings/ui/ui-spec.md` L535 (「{name}をつける」 / 「ステータスを外す」) | Khớp |
| §6.1 L1961 | `stop` dừng scenario đang chạy, không xét `scenario_id` | `action-settings/web/logic-spec.md` L184 (停止 → `id=0`) | Khớp |
| §6.1 L1962 | `resume` + `start_from` = 途中から | `action-settings/web/logic-spec.md` L179, L181 | Khớp |
| §6.1 L1962 | `start_from` ≥ 1 bỏ step gửi ngay; `start_from` lớn hơn step cuối | — | Spec admin không nói (JP cũng im lặng phần vượt step cuối; live: completed + chạy 終了後シナリオ) |
| §6.1 L1947 配信上限 | Không kiểm trước; lỗi ghi vào lịch sử lỗi gửi | `error-message/feature-spec.md` L580 – L591 | Spec admin không nói |
| §6.1 L1947 操作の記録 | Ghi như chủ key thao tác | — | Spec admin không nói |
| §6.1 (không có mục) | `/do_action` trên friend bị LME chặn (`block`) | — | Spec admin không nói |
| §6.1 (không có mục) | Bot đang backup → chặn mọi thao tác ghi | `tag-management/feature-spec.md` L628 BR-02 · `friend-information/feature-spec.md` L481 BR-07 | Docs im lặng |
| §6.1 L1953 – L1954 | Tối đa 100 friend / 10 action | — | Spec admin không nói — chỉ có ở hợp đồng API |
| §6.1 L1959 · §6.2 L2104 | TEXT nhận chuỗi dài tuỳ ý | `friend-information/db/db-mapping.md` L93, L250 – L252 · `friend-list/feature-spec.md` L537 | Trái → JS-1 |
| §6.1 L1959 | -2 携帯電話 / -3 メールアドレス nhận chuỗi bất kỳ | `friend-list/feature-spec.md` L211 – L213, L478 BR-07 · `detail-friend/web/logic-spec.md` L291 | Trái → JS-18 |
| §6.1 L1959 | POINT số nguyên, cho âm | `friend-list/feature-spec.md` L203 (Number input) | Spec admin không nói (live F-05: `point_plus` / `point_minus` tràn 32-bit) |
| §6.1 L1959 | DATE chỉ nhận `YYYY-MM-DD` | `detail-friend/web/logic-spec.md` L293 (web nhận cả `Y/m/d`) | Khớp (API chặt hơn) |
| §6.1 L1960 | `option_id`; -6 = 1 … 47 | `bill-item/feature-spec.md` L377 | Khớp |
| §8.1 L2366 – L2378 | 9 built-in, không có -5 | `friend-information/web/logic-spec.md` L418 – L440 BR-10 (`d_5` 年齢 bị comment) | Khớp |

## Phụ lục B — Bảng phạm vi đối chiếu phần Webhook với spec-features/admin

Trạng thái: **Khớp** · **Trái** · **Docs im lặng** (admin có rule, JP không nói) · **Spec admin không nói** (JP có, admin không có cơ sở đối chiếu).

> Bảng dưới là kết quả đối chiếu **trước** quyết định Leader 24/11. Sau khi update spec admin: phần JW-1 (`X-Lme-Signature` ở kênh LINE) nay **khớp** spec ở các dòng 9 · 34 · 68; dòng 28 còn JW-4. Phần JW-3 (mỗi kênh 1 secret riêng) nay **khớp** ở dòng 11 · 50 · 54 (dòng 54 còn JW-11); dòng 37 (JW-2) đổi thành **docs JP trái spec mới** (spec: Public API không forward).

| # | Mục JP | Rule | Nguồn spec (admin) | Trạng thái | Live 24/11 lần 1 |
|---|---|---|---|---|---|
| 1 | §1.1 L485, L491 | Có 2 cơ chế độc lập: API vào và Webhook転送 ra | webhook-relay feature-spec §1.2 | Khớp | — |
| 2 | §1.3 L514 | Webhook転送 dùng được ở mọi gói, kể cả Free | billing-plan: không có rule · webhook-relay BR-42 L954 (gate không xét gói) | Khớp (gián tiếp) — billing-plan không nói, cần kiểm chéo bằng bot Free | — |
| 3 | §1.3 L515 | Staff phải được chủ bot cấp quyền thì mới cấu hình được | webhook-relay §1.3 L67, §1.4 L74, BR-02 L913, BR-03 L914 · staff-management L1050 (danh sách `access_feature` chưa đủ) | Khớp một phần → JW-25 (Leader 24/11: 2 mục quyền đều có trên màn phân quyền Staff) | — |
| 4 | §1.3 L520 | Kênh LINE chuyển tiếp mọi event, kể cả event LME không xử lý | BR-43 L955 · §2.8.1 L363 · rule Leader đã chốt (accountLink status 9 được forward) | Khớp với status 9. Trái ở phần lọc delivery / trùng / verify → JW-15. Status 3/5–8/10/30/31/33/50 **chưa chốt** | Body nguyên văn LINE |
| 5 | §1.3 L521, L526 | Kênh LME chỉ có tag + friend_info; form / scenario ngoài phạm vi | BR-45 L957 · §2.8.2 | Khớp | — |
| 6 | §1.5 L567–L568 | 2 dòng POST tới URL đã cấu hình | §1.2 | Khớp | — |
| 7 | 7.1 L2125 | 2 kênh có URL và công tắc riêng; đổi kênh này không ảnh hưởng kênh kia | BR-05 L916 · BR-13 L925 | Khớp | — |
| 8 | 7.1 L2130 | Kênh LINE gửi 「受信した直後（通常は数秒以内）」 | BR-43 L955 (gửi sau khi `HandlePostbackTask` xử lý xong) | Trái nhẹ → JW-17 | Trễ 2–4 s |
| 9 | 7.1 L2130, L2131 | Cột 認証: cả 2 kênh 「X-Lme-Signature ヘッダーあり」 | §1.2 L50 · BR-20 L932 · BR-44 L956 | **Trái** → JW-1 | Kênh LME có header · kênh LINE chưa kiểm |
| 10 | 7.1 L2131 | Kênh LME gửi ngay khi thao tác xong | §7.8 L1119+ (~1–3 s) | Khớp | 1–2 s (tag do タグ追加時アクション) |
| 11 | 7.1 L2135 | Secret khác nhau theo từng kênh, xem được trên màn | §1.2 L51 · §2.3 L227 · BR-20 L932 | **Trái** → JW-3 (Leader 24/11: spec đã sửa → nay Khớp) | Kênh LME: 1 giá trị cố định |
| 12 | 7.1 L2138 | Không gửi dữ liệu có trước lúc bật | §1.1 #6 L35 · §9.2 #9 L1219 | **Trái** (tuỳ vận hành) → JW-9 | — |
| 13 | 7.1 L2141 | Job đọc cấu hình theo chu kỳ 1 phút | BR-50 L962 · §7.2 | Khớp | — |
| 14 | 7.1 L2143 | Vừa bật: event có thể không gửi, không vào danh sách lỗi | §2.3 Luồng 2 bước 5 · §9.2 #7 L1217 | Khớp | — |
| 15 | 7.1 L2144 | Vừa tắt / đổi URL: đích cũ còn có thể nhận request ≤1 phút | §7.8 L1125–L1126 | Khớp. Hành vi event đang chờ retry thì JP không nói → JW-19 | — |
| 16 | 7.1 L2145 | Vừa tái tạo secret: xem 7.6 | §2.5 Luồng 7 · BR-23 L935 | Khớp (với kênh 2) | — |
| 17 | 7.2 L2151 | IP nguồn không cố định; không được lọc theo IP | — (admin không có rule về IP nguồn của job) | **Spec admin không nói** | — |
| 18 | 7.2 L2157 | Method POST | BR-44 L956 · BR-45 L957 | Khớp | — |
| 19 | 7.2 L2158 | `Content-Type: application/json; charset=utf-8` | §2.8.1 bước 4 L366 | Khớp. Header phụ (`Accept`, `User-Agent`) JP không nêu (NIT) | Content-Type khớp; có `User-Agent: okhttp/3.14.4` |
| 20 | 7.2 L2159 | Thành công = 2xx; LME không đọc body | BR-48 L960 | Khớp | — |
| 21 | 7.2 L2160 | Timeout 10s là **tổng** kết nối + chờ phản hồi | BR-48 L960 (10s **mỗi pha**, không có `callTimeout`) | **Trái** → JW-14 | — |
| 22 | 7.2 L2161 | Tối đa 3 lần (gồm lần đầu), cách 1 phút; chỉ retry khi timeout / 408 / 504 / 5xx | BR-31 L943 · BR-47 L959 · §3.8.5 · §1.6 L118 | Khớp | — |
| 23 | 7.2 L2161 | 1 event xử lý xong trong 「最長で約2分」 | §2.8.3 L396 | Trái nhẹ → JW-24 | — |
| 24 | 7.2 L2161 | Lỗi không-retry ghi ngay; lỗi retry ghi khi 3 lần đều hỏng; 1 sự cố = 1 dòng | BR-31 L943 · job-spec L161 | Khớp. Kênh 2: 1 dòng = cả lô → JW-20 | — |
| 25 | 7.2 L2162 | Không đảm bảo thứ tự | BR-50 L962 · §9.2 #42 L1252 | Khớp | — |
| 26 | 7.2 L2163 | Gửi trùng thì luôn mang cùng `X-Lme-Delivery-Id` | BR-47 L959 · §9.2 #17 L1227 · job-spec R-08 L683, R-11 L686 | Khớp (retry) / **Trái** (restart) → JW-5 | UUID ✓; trùng chưa kiểm |
| 27 | 7.3 L2171 | Không chuyển `X-Line-Signature` gốc | BR-44 L956 | Khớp | Kênh LME không có `X-Line-Signature`; kênh LINE chưa kiểm |
| 28 | 7.3 L2171 | Dùng `X-Lme-Signature` để xác nhận nguồn | §1.2 L50 · §1.1 #3 L32 · §9.2 #4 L1214 | **Trái** → JW-1, JW-4 | — |
| 29 | 7.3 L2171 | replyToken chỉ dùng 1 lần; LME dùng trước thì bên nhận không dùng lại được | BR-43 L955 (forward sau khi LME xử lý) | Khớp (gián tiếp) | — |
| 30 | 7.3 L2171 | Giữ Webhook URL ở LME thì link kết bạn / QR / nút 日程調整 vẫn chạy | — | **Spec admin không nói** | — |
| 31 | 7.3 L2173, L2180 | Gửi nguyên văn, không biến đổi | BR-34 L946 · BR-44 L956 · §9.2 #21 L1231 (cắt cụt >65.535 byte) | Khớp, trừ body lớn → JW-16 | Body nguyên văn LINE |
| 32 | 7.3 L2181 | Event media chỉ có content ID, không có file | BR-44 (body thô LINE) — admin không nói riêng về media | Khớp (gián tiếp) / Spec admin không nói | — |
| 33 | 7.3 L2182 | Bot xoá / hết hạn >7 ngày thì ngừng; cấu hình giữ nguyên | BR-42 L954 · BR-50 L962 | Khớp một phần → JW-18 | — |
| 34 | 7.3 L2183 | Kênh LINE có `X-Lme-Signature` + `Delivery-Id` + `Timestamp` | BR-44 L956 · §2.8.1 L366 | **Trái** (Signature) → JW-1 · Khớp (2 header còn lại) | Chưa kiểm header kênh LINE |
| 35 | 7.3 L2188–L2203 | SAMPLE body LINE + response 200 | BR-44 L956 (body thô) · BR-48 L960 (2xx) | Khớp | Body nguyên văn LINE |
| 36 | 7.4 L2208 | Gắn lại tag đã có thì không báo; gỡ rồi gắn lại thì báo | G-09 L1287 (không nói `tag_history` có ghi khi gắn lại tag đã có) | **Spec admin không nói** — cần kiểm chéo | — |
| 37 | 7.4 L2210 | Báo mọi lần gắn/gỡ tag, đăng ký/sửa/xoá friend_info | §2.8.2 L377 (liệt kê cả API `/do_action`) · job-spec L303 · R-23 L698 · G-09 L1287 | Khớp trên giấy / **Trái thực tế** → JW-2, JW-10 | `/do_action` không forward 10/10 |
| 38 | 7.4 L2210 | (không nói) gán lại friend_info cùng giá trị | §2.8.2 L377 (`friend_info_history` chỉ ghi khi giá trị đổi) | Docs im lặng | — |
| 39 | 7.4 L2218 | `lmessage_friend_id` integer, bắt buộc | BR-45 L957 | Khớp | — |
| 40 | 7.4 L2219 | `line_friend_id` rỗng thì là chuỗi `""` | job-spec L326 (`null`) · BR-45 L957 | **Trái** → JW-7 | String `U…` (bạn bè còn tồn tại; chưa thử trường hợp bị xoá) |
| 41 | 7.4 L2220–L2221 | `type` = tag/friend_info; `action` = add·remove / set·clear | §3.8.6 | Khớp. `tag_history.action` giá trị lạ → `add` (NIT, Docs im lặng) | — |
| 42 | 7.4 L2222 | `tag_id` integer, 1 tag mỗi phần tử | BR-45 L957 | Khớp | — |
| 43 | 7.4 L2223 | Trường chuẩn mang `field_id` âm, trường tuỳ biến mang ID dương | job-spec R-13 L688 (QA-015 chưa chốt) · csv-management L352–L353 · friend-information db-mapping L461 | Spec admin không nói chắc → JW-12 | Chưa kiểm |
| 44 | 7.4 L2224 | `value` = giá trị sau thao tác; `clear` thì không có `value` | §3.8.6 | Khớp. Định dạng `value` cho SELECT / DATE / POINT — Docs im lặng + Spec admin không nói | — |
| 45 | 7.4 L2234 | Tối đa 1.000 phần tử / request | BR-45 L957 (thực tế ≤500) · §1.6 L118 (`MAX_EVENTS_PER_REQUEST = 1000`) · job-spec L242 | Khớp giới hạn trên → JW-23 | — |
| 46 | 7.4 L2235 | 1 request chỉ chứa dữ liệu của 1 LOA | §2.8.2 bước 3 | Khớp | — |
| 47 | 7.4 L2229, L2236 | Gom nhiều thao tác vào 1 request; có thể chỉ có 1 phần tử | §2.8.2 | Khớp | 4 thao tác web gom 1 request |
| 48 | 7.4 L2241–L2267 | SAMPLE: tag và friend_info chung 1 request | BR-45 L957 (không bao giờ chung) | **Trái** → JW-13 | 4 thao tác web gom 1 request — chưa rõ có trộn loại |
| 49 | 7.4 (không có) | Payload kênh LME không có định danh bot, không có thời điểm phát sinh | BR-45 L957 | Docs im lặng (NIT; liên quan JW-6) | — |
| 50 | 7.5 L2274, L2279 | `X-Lme-Signature` có ở cả 2 kênh, giá trị khác nhau | §1.2 L50–L51 · BR-20 L932 | **Trái** → JW-1, JW-3 | Kênh LINE chưa kiểm |
| 51 | 7.5 L2279 | Giá trị = secret `whsec_…`, chỉ cần so sánh chuỗi | BR-46 L958 | Khớp (kênh 2). Chữ trên UI lệch → JW-22 | `whsec_…` 38 ký tự, cùng giá trị mọi request |
| 52 | 7.5 L2280 | `Delivery-Id` UUID, giữ nguyên qua 3 lần gửi | BR-47 L959 | Khớp (trừ JW-5) | UUID ✓ |
| 53 | 7.5 L2281 | `Timestamp` epoch ms = giờ gửi, mỗi lần retry có giá trị mới | §7.6 L1098 | Khớp | Epoch ms ≈ lúc gửi |
| 54 | 7.6 L2300 | Nguồn secret: 「当該LINE公式アカウントの署名シークレット」 + 「転送機能ごとに発行」 | §1.2 L51 (1 secret / bot) | **Trái** → JW-3, JW-11 | Kênh LME: 1 giá trị |
| 55 | 7.6 L2301 | Tiền tố `whsec_` | BR-17 L929 (`whsec_` + 32 ký tự = 38) | Khớp | 38 ký tự ✓ |
| 56 | 7.6 L2302 | Web huỷ secret cũ ngay; job còn gửi secret cũ ≤1 phút | BR-23 L935 · §2.5 | Khớp | — |
| 57 | 7.6 L2306–L2307 | Bên nhận chấp nhận cả secret cũ + mới ~2 phút | §2.5 (401 → `UNAUTHORIZED`, không retry, mất lô) | Khớp | — |
| 58 | 7.6 (không có) | Thiếu `LARAVEL_APP_KEY` thì job vẫn gửi nhưng không có header | §1.6 · BR-46 L958 | Docs im lặng (rủi ro vận hành) | — |
| 59 | 7.7 L2312 | Danh sách lỗi tách theo kênh | BR-25 L937 | Khớp. Chỉ 100 dòng, không lưu lần thành công — Docs im lặng | — |
| 60 | 7.7 L2314–L2316 | Luồng 3 lần gửi | BR-47 L959 · §7.5 | Khớp. Lỗi không-retry ở lần 2/3 ghi ngay — Docs im lặng | — |
| 61 | 7.7 L2324 | Không kết nối được / DNS lỗi → 「接続できませんでした」 | §3.8.5 `CONNECT_FAILED` (gồm cả lỗi SSL) | Khớp | — |
| 62 | 7.7 L2325, L2335 | 「—」/408/504 → 「タイムアウト（10秒）」 | §3.8.5 `TIMEOUT` | Khớp | — |
| 63 | 7.7 L2326–L2329 | 401/403 · 404 · 503 · 5xx khác | §3.8.5 | Khớp | — |
| 64 | 7.7 L2330 | Mã khác → cột mã hiện mã thật | §3.8.5 L822 `HTTP_ERROR` · §7.6 L1103 | Khớp cột mã. 「エラー内容」 = 「その他のエラー」 — Docs im lặng. 3xx → JW-8 | `okhttp/3.14.4` (đã biết phiên bản, 3xx chưa chạy) |
| 65 | 7.8 L2341 | Trả 2xx trong 10s | BR-48 L960 | Khớp (xem JW-14) | — |
| 66 | 7.8 L2342 | Dedupe theo `X-Lme-Delivery-Id` | BR-47 L959 · R-08 L683 | → JW-5 | — |
| 67 | 7.8 L2343 | Dùng `X-Lme-Timestamp` để xử lý thứ tự | §7.6 L1098 | **Trái** → JW-6 | ≈ lúc gửi |
| 68 | 7.8 L2344 | Cả 2 kênh: so chuỗi `X-Lme-Signature` với secret | BR-20 L932 · BR-44 L956 | **Trái** → JW-1 | — |
| 69 | 7.8 (không có) | URL đích: https, chỉ cổng 443, host public phân giải được, ≤1.024 ký tự, không trỏ `/line/callback/add` | BR-06 → BR-14, BR-11b | Docs im lặng | — |
| 70 | 7.8 (không có) | Endpoint không được redirect | §7.6 L1103 | Docs im lặng → JW-8 | — |
| 71 | 8.1 L2361, L2366–L2374 | ID trường chuẩn −1…−4, −6…−10 (không có −5) | csv-management L352–L353 · event-booking BR-20 L732 · friend-information db-mapping L461 | Khớp ID (đủ −1…−4, −6…−10 ở admin). History cho −7…−10 chưa rõ → JW-12 | — |
| 72 | 8.2 L2402–L2405 | Timeout 10s · retry 3 lần / 1 phút · 1.000 phần tử · cache 1 phút | BR-47 · BR-48 · BR-50 · §1.6 L118 | Khớp retry + cache. Timeout → JW-14; 1.000 → JW-23. Cache trạng thái bot ≤2 phút — Docs im lặng (NIT) | — |
| 73 | (vận hành) | Flag job `ENABLE_FORWARD_WEBHOOK_*` mặc định = 0: UI vẫn 「転送中」 nhưng không gửi gì | §1.6 · §9.2 #12 L1222 | Docs im lặng — điều kiện bắt buộc trước khi phát hành docs | Môi trường test 24/11 forward được ⇒ flag đang bật ở môi trường đó |
