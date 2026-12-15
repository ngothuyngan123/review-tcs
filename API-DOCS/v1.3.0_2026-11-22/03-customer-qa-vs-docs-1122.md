# 04 — Đối chiếu câu hỏi khách (category API public, 10–11/2026) với docs Public API 1.3.0 bản 22/11

> Report cho Leader đọc. Không gửi đi đâu, không ghi Redmine.
> `L<n>` = số dòng trong `spec-features/api-public/docs/api-detail-spec_vi_new.html`. Đây là bản 1.3.0, trong docs ghi ngày 21/11/2026, nhận về ngày 22/11. Số dòng đọc qua bản text của `scripts/api_docs_extract.py`. Số dòng của bản 16/11 (nếu nhắc tới) ghi rõ là "bản 16/11 L<n>".
> "Câu trả lời gửi khách" = comment của エルメサポート / WSSサポーター đã gửi khách trên Slack. Ghi chú nội bộ của dev chỉ dùng để đối chiếu và có ghi rõ khi trích.
> "Live prd 22/11" = kết quả gọi API thật trên production ở [03-live-verify-prd.md](03-live-verify-prd.md) (cùng bản docs). Dùng làm bằng chứng hành vi server thật.
> Report trước: [../v1.3.0_2026-11-16/03-customer-qa-vs-docs.md](../v1.3.0_2026-11-16/03-customer-qa-vs-docs.md). Mã `QA-*` / `CQ-*` / `P*` cũ được giữ nguyên để tra ngược; mã mới đánh số tiếp theo.
> Cột `Quyết định Leader` để trống cho Leader ghi.

## 0. Nguồn

| Trường | Giá trị |
|---|---|
| Ticket cha | #41821 `CHECK REPORT FROM CUSTOMER 10/2026` (99 ticket con) · #44892 `… 11/2026` (59 ticket con, cập nhật 23/11) |
| Lọc | Category = `API public` → **17 ticket** (10 ticket tháng 10, 7 ticket tháng 11). Lấy lại qua REST API ngày 23/11 và đọc đủ mô tả + toàn bộ comment |
| Thêm ngoài bộ lọc | #46297 (category `Webhook`) có 2 câu hỏi về API (gói cước, tin API hiện ở chat 1:1). Chỉ xét 2 câu này |
| So với report 16/11 | **+3 ticket mới** (#46545 · #46561 · #46575, tạo 23/11) · #45054 có **8 comment mới** (20–22/11: trả lời E3/E5–E9 + khách hỏi lại) · #46186 đã **Closed** (19/11) · #46091 có trả lời đầy đủ ngày 18/11 · 10 ticket tháng 10 + #45318 không có nội dung mới |
| Docs đối chiếu | Public API v1 bản **1.3.0 ngày 21/11** (file `api-detail-spec_vi_new.html`) |
| Bằng chứng server | [03-live-verify-prd.md](03-live-verify-prd.md) — 550 test trên prd ngày 22/11 |
| Spec phụ | `spec-features/admin/api-integration/web/logic-spec.md` (key: số lượng, hạn dùng, tên) |
| Không xét | Webhook (docs riêng `spec-features/webhook/`), giá gói, quyền nhân viên, app mobile, chuyển đổi từ tool khác, xử lý dữ liệu khi huỷ kết nối — ngoài phạm vi docs API |

### Danh sách ticket

| Ticket | Mã | Tháng | Chủ đề | Trạng thái 23/11 | So với 16/11 |
|---|---|---|---|---|---|
| #42161 | TY-12333 | 10 | Dùng API/Webhook, gắn lại tag, ảnh hưởng tính năng, `mark_confirmed` | Closed | — |
| #42337 | TY-12350 | 10 | Lọc đối tượng khi gửi tin qua API | Closed | — |
| #42669 | TY-12367 | 10 | Chuyển từ L Step: gói, LINE user ID, custom API | Closed | — |
| #42670 | TY-12357 | 10 | Phát URL quà qua GAS/Webhook/API | Closed | — |
| #42671 | TY-12384 | 10 | Cập nhật trạng thái xử lý có điều kiện, rollback, thứ tự action | Closed | — |
| #42842 | TY-12401 | 10 | Không phát hành được API key (bug KH) | Closed | — |
| #43645 | TY-12465 | 10 | 10 điểm: gói, gửi hàng loạt, do_action, rate limit, idempotency, kết quả gửi, lịch sử | Closed | — |
| #43646 | TY-12476 | 10 | Chuyển hệ thống: step giữa chừng, idempotency, cập nhật thuộc tính, block_status | Closed | — |
| #44351 | 32587 | 10 | Xem tag ID ở đâu | Closed | — |
| #44397 | TY-12514 | 10 | 401 khi gọi API tag (khách gọi nhầm API khác) | Closed | — |
| #45054 | TY-12611 | 11 | E1–E9: lịch sử > 100 tin, đếm 100 tin, phân biệt tin, đọc an toàn, file đính kèm, môi trường test | **KH Feedback** — khách hỏi lại 21/11 về kế hoạch phân biệt tin nhân viên / tự động, xin trả lời **trước 27/11**; support báo "đang kiểm tra" (23/11) | 8 comment mới |
| #45318 | TY-12650 | 11 | Đổi key sắp hết hạn sang key không thời hạn | Closed | — |
| #46091 | — | 11 | Vượt rate limit 60/phút khi gửi 70 người | Closed | Có trả lời 18/11 |
| #46186 | TY-12756 | 11 | Tag gắn qua do_action không lên số người ở タグ管理 | Closed (19/11) | Đã trả lời + đóng |
| #46297 | TY-12784 | 11 | (category Webhook) chữ ký Webhook, **gói cước API**, **tin API hiện ở chat 1:1** | Closed | Mới đưa vào |
| #46545 | AF-20261123114409 | 11 | API仕様・ドキュメントについて | **New** — chưa đọc được nội dung (file CSV trên Drive; tài khoản Drive và service account đều không mở được) | **Mới** |
| #46561 | AF-20261123151301 | 11 | 認証・APIキー／アクセストークンについて | **New** — trùng lần gửi form với #46575 (cùng mã AF, cùng giờ 15:13:01); nội dung nằm ở #46575 | **Mới** |
| #46575 | AF-20261123151301 | 11 | `/v1/do_action`: `tag_ids[]` thất bại một phần · thời hạn + hành vi `Idempotency-Key` | **New** — chưa trả lời | **Mới** |

---

## 1. Tóm tắt

| Câu hỏi | Trả lời ngắn |
|---|---|
| 1. Docs có khớp nội dung đã trả lời khách không? | **Chưa khớp hết.** Còn **12 chỗ** câu trả lời gửi khách trái hoặc lệch docs 22/11 (§2.1): 8 chỗ cũ còn mở, **4 chỗ mới** từ các câu trả lời 06/11–21/11 (số key tối đa, môi trường test, `confirm_status`, URL file đính kèm). **2 chỗ cũ đã xử lý**: QA-3 đã đính chính với khách ngày 21/11, QA-6 đã được docs bổ sung (§2.2). Live prd 22/11 xác nhận server chạy **đúng docs** ở QA-1 (replay idempotency) và QA-2 (`unknown type`), nên ở 2 chỗ này câu trả lời gửi khách là sai. |
| 2. Docs đã trả lời được hết câu hỏi của khách chưa? | **Chưa.** Trong 26 nhóm câu hỏi: **6 Đủ** · **14 Một phần** · **6 Không** (§3). So với bản 16/11: 2 nhóm lên Đủ (CQ-11, CQ-19), 2 nhóm từ Không lên Một phần (CQ-17, CQ-20). Câu bị hỏi nhiều nhất mà docs vẫn không có: **API dùng được ở gói nào, có tốn phí không** (nay là **5 ticket**). Bản 22/11 còn **bỏ** 2 nội dung khách từng hỏi: chính sách tương thích / thông báo thay đổi (CQ-25) và mục "9. Hỗ trợ". |
| 3. Docs đã nêu rõ toàn bộ param chưa? | **Chưa.** 13 param / trạng thái được rà: **10 chưa rõ**, **2 rõ một phần** (P4 `value`, P8 key), **1 đã rõ** ở bản 22/11 (P10 `start_from`). Tất cả 13 điểm đều có khách hỏi (§4). |

### 1.1 Thay đổi chính của docs 22/11 so với 16/11 có liên quan câu hỏi khách

| Nội dung docs 22/11 | Vị trí | Ảnh hưởng tới câu hỏi khách |
|---|---|---|
| Thêm tác dụng phụ của `friend_info` (action theo option / ngày / điểm) | L1660 | QA-6 khớp; CQ-17 lên Một phần |
| Thứ tự áp action của `/do_action`: mọi `tag.add` rồi mới tới mọi `tag.remove`, không theo thứ tự khai báo | L1648 | #46186 khớp (trước đây docs ghi "chạy tuần tự theo thứ tự khai báo") |
| Gắn lại tag qua API sau khi đã gỡ → action chạy lại (khác web) | L1658 | #42161 ② khớp |
| Hạn dùng key 1日 / 1週間 / 30日 / 無期限, hết hạn 23:59:59 JST, không gia hạn, tối đa 10 key / bot (tính cả key hết hạn chưa xoá) | L236 · L253 | CQ-19 lên Đủ; phát sinh QA-11 |
| `start_from` lớn hơn step cuối → scenario chuyển `completed` | L1973 | P10 đã rõ |
| `set` thiếu / rỗng `value` → 422 | L1947 | P4 rõ một phần |
| `/friends` gồm cả friend bị LME chặn và hội thoại đang ẩn | L453 | CQ-11 lên Đủ |
| Template nhóm gửi thành nhiều message liên tiếp | L1070 | Làm rõ QA-9 |
| **Bỏ** "CHÍNH SÁCH TƯƠNG THÍCH" (bản 16/11 L237) | — | CQ-25: docs không còn nói thay đổi API được báo thế nào |
| **Bỏ** mục "9. Hỗ trợ" (bản 16/11 L2063–L2067) | — | CQ-3: docs không còn nói gửi `request_id` cho ai |
| **Bỏ** bảng "Chiến lược retry khuyến nghị" (bản 16/11 L446–L455) | — | CQ-13 vẫn Đủ, nhưng ý về retry nay nằm rải ở L328 · L360 · L396 · L416–L417 |
| Vẫn giữ Base URL staging + "thử nghiệm trên staging trước" | L230 · L956 | Phát sinh QA-12 |

---

## 2. Câu 1 — Docs có khớp với câu trả lời đã gửi khách không

### 2.1 Chỗ không khớp (còn mở)

| # | Trạng thái | Chỗ A — câu trả lời gửi khách | Chỗ B — docs 22/11 | Mâu thuẫn là gì | Live prd 22/11 | (A) | (B) | Mức | Quyết định Leader |
|---|---|---|---|---|---|---|---|---|---|
| QA-1 | Còn mở — chưa đính chính | **#43646** (28/10, 02/11): "Nếu request đầu tiên đã được xử lý bình thường, khi gửi lại sẽ trả về HTTP 409" · "không thể phân biệt đã hoàn tất / đang xử lý / thất bại một phần từ 409" | **L414** · lần đầu đã thành công, gửi lại đúng request → "Trả lại nguyên response đã lưu + header Idempotency-Replayed: true"<br>**L416** · đang xử lý → 409 `in_progress`; **L415** · khác body → 409 `conflict` | Theo docs, gửi lại sau khi lần đầu xong sẽ nhận **200 (bản lưu)**; còn 409 có `error.code` để phân biệt "đang xử lý" với "khác nội dung". Khách được báo ngược lại nên sẽ viết sai nhánh retry | **Khớp docs**: replay + `Idempotency-Replayed: true`, không thực thi lại; 409 `in_progress` khi gửi đồng thời; 409 `conflict` khi đổi body | Câu trả lời sai → đính chính với khách #43646 | Server thật trả 409 → sửa docs L414 (live 22/11 cho thấy server không trả 409) | `[MAJOR]` | |
| QA-2 | Còn mở — chưa đính chính | **#43646** (28/10) · mục 4: "Khi clear điểm, hãy chỉ định point cho type và dùng point_clear" | **L1677** · `type` = `friend_info`, action có `point_clear`<br>**L1696** · type khác → 422 "unknown type … Valid: tag\|friend_info\|…"<br>**L1956–L1962** · ví dụ friend_info không có `point_clear` | Khách làm theo sẽ gửi `"type": "point"` → bị 422 | **Khớp docs**: lỗi `unknown type` trả đúng message | Câu trả lời sai → đính chính: `{"type":"friend_info","action":"point_clear","field_id":…}` | Docs thêm ví dụ `point_clear` vào L1956–L1962 cho rõ | `[MAJOR]` | |
| QA-4 | Còn mở — **khách đang chờ trả lời câu hỏi tiếp, hạn 27/11** | **#45054** (09/11) · E3②: "Không thể phân biệt từ response API các loại gửi như trả lời tự động, tin chào, **gửi hàng loạt, gửi theo bước**, gửi hẹn giờ, template gửi thủ công"<br>(20–21/11 · E3-1: "Ngoài response API không có cách chính thức nào để phân biệt tin nhân viên trả lời tay và tin gửi tự động" — không nhắc lại, cũng không sửa câu 09/11) | **L1518** · `broadcast` = 一斉配信 · **L1519** · `scenario` = step · **L1523** · `event` = nhắc lịch · **L1526** · `action`<br>**L1514** · `template` = gửi template từ chat, **auto reply**, rich menu, /messages/template<br>**L1496** · `text` = nhân viên gõ, /messages/push text, thông báo form, dòng log<br>**L1582** · dòng log cùng `text` + `LINE_OA`, "chưa có field riêng để phân biệt" | Docs cho thấy gửi hàng loạt, step, nhắc lịch, action **có** `message_type` riêng, và auto reply ra `template` còn nhân viên gõ tay ra `text`. Khách ngày 21/11 vẫn hiểu là "không phân biệt được tin tự động và tin nhân viên" và đang dựa vào điểm này để quyết định có triển khai hay không | **Khớp docs**: dạng `data` của template / broadcast / event / action / scenario là mảng, đúng như 7.4 | Câu trả lời quá rộng → khi trả lời câu hỏi 21/11, nói rõ: **phân biệt được** broadcast / step / nhắc lịch / action / auto reply (`template`) với tin nhân viên gõ (`text`); **không phân biệt được** template nhân viên gửi tay với auto reply (cùng `template`), và tin nhân viên gõ với text gửi qua API / dòng log (cùng `text` + `LINE_OA`) | Server không trả đúng các loại này → sửa 7.4 (live 22/11 không cho thấy điều này) | `[MAJOR]` | |
| QA-5 | Còn mở — 21/11 vẫn giữ ý | **#45054** (09/11) · E5②: "last_message_date được cập nhật khi nhân viên gửi riêng; với tin gửi tự động như gửi hàng loạt hay theo bước thì **không** được cập nhật"<br>(21/11 · E5-2: "Trường hợp last_message_date không được cập nhật khi gửi tự động, không có cơ chế nào khác để phát hiện") | **L1242** · `last_message_date` = "Thời điểm tin nhắn cuối, +09:00" (không có ngoại lệ) | Docs không nói tin tự động bị loại. Khách đọc docs sẽ hiểu mọi tin (kể cả broadcast) đều cập nhật; nếu dùng field này để phát hiện thay đổi sẽ bị sót | Không verify (live chỉ kiểm thứ tự sắp xếp theo field này) | Câu trả lời đúng hành vi → docs bổ sung ngoại lệ ở L1242 | Câu trả lời sai → đính chính | `[MAJOR]` | |
| QA-12 | **Mới** | **#45054** (20–21/11) · E9-2: "Chúng tôi **không cung cấp môi trường test chuyên dụng** để kiểm thử API hay việc sử dụng app với nhiều staff" | **L230** · Base URL Staging `https://api-stg.lmes.jp/v1`<br>**L956** · "Luôn dùng Idempotency-Key khi có retry; **thử nghiệm trên staging trước**"<br>**L236** · prefix key "giống nhau ở mọi môi trường (kể cả staging)" | Khách được báo là không có môi trường test, nhưng docs đưa URL staging và khuyên thử trên staging trước. Khách đọc docs sẽ thử gọi staging bằng key prd và nhận 401, hoặc hỏi lại xin key staging | — (live chỉ chạy prd) | Câu trả lời đúng (khách không dùng được staging) → bản docs đưa cho khách bỏ dòng staging ở L230 và câu "thử nghiệm trên staging trước" ở L956 | Khách dùng được staging → đính chính với khách #45054 và hướng dẫn cách lấy key staging | `[MAJOR]` | |
| QA-7 | Còn mở | **#43645** (28/10) · mục 4: rate limit "áp dụng theo **từng tài khoản L Message**" | **L357** · "Tính **theo bot**: nhiều API key của cùng 1 bot dùng chung hạn mức" | 1 tài khoản L Message có thể có nhiều bot. Câu trả lời khiến khách hiểu các bot dùng chung hạn mức. Ghi chú dev 27/10 ghi "Tính theo bot (OA)" — đúng docs | **Khác cả hai**: hạn mức đếm theo **từng node server**, không theo bot — 62 POST trong 1 phút đều được xử lý; 650 GET trong 1 phút có 362 thành công (F-03) | Câu trả lời dùng từ chưa chuẩn → lần sau ghi "theo từng bot (LINE公式アカウント)" | Server tính theo tài khoản → sửa docs L357. (Riêng việc đếm theo node là lỗi server / docs cần Leader quyết ở report 03 F-03) | `[MINOR]` | |
| QA-8 | Còn mở — **#46575 hỏi lại đúng điểm này (23/11)** | **#43645**, **#43646**: Idempotency-Key "hiệu lực **24 giờ**" / "giữ 24 giờ kể từ request đầu tiên" | **L405** · "lưu **ít nhất** 24 giờ… thời điểm dọn không cố định… có thể nhận replay hoặc được thực thi như request mới" | Câu trả lời nói đúng 24 giờ, docs nói tối thiểu 24 giờ rồi không chắc. Khách dùng lại key sau đúng 24 giờ sẽ gặp kết quả không đoán trước | Không verify (cần chờ 24 giờ) | Docs đúng → trả lời #46575 và các lần sau: "ít nhất 24 giờ, không dùng lại key" | Server dọn đúng 24 giờ → docs ghi chắc | `[MINOR]` | |
| QA-9 | Còn mở — đúng một phần | **#45054** (09/11) · E2④: "Khi một thao tác gửi gồm nhiều tin nhắn, **mỗi tin** được đếm là 1 tin" (trong giới hạn 100) | **L1514** · `template` là **1 dòng**, `data` là mảng phần tử (template nhiều bong bóng nằm trong 1 dòng)<br>**L1070** · template nhóm "được gửi thành nhiều message liên tiếp" | Câu trả lời chỉ đúng với /messages/push nhiều message và template nhóm; **sai** với template đơn nhiều bong bóng (1 dòng chiếm 1 trong 100). Ghi chú dev 04/11: "template nhiều bong bóng tính 1, dòng sự kiện hệ thống cũng bị tính" | Template nhóm 2 con → đọc lại thành **2 dòng** riêng (TPL-03) | Câu trả lời thiếu → đính chính: template đơn nhiều bong bóng = 1 dòng; template nhóm = mỗi template con 1 dòng; dòng log hệ thống cũng chiếm chỗ | Docs sai → sửa mục ví dụ `data` | `[MINOR]` | |
| QA-10 | Còn mở | **#44397** (26/10): dẫn link `lme.jp/apireference/#sec2-1`, `#sec2-2`, `#sec2-4` (page/limit), `#sec2-7` (request_id), `#sec2-8` (401), `#sec4-1` (tags) | Docs 22/11 · không có anchor `#secX-Y` (anchor dạng `#base-url`, `#pagination`, `#rate-limit`, `#ep-tags`…); số mục cũng khác: 2.4 là Định dạng response, 2.7 là Rate limit, 2.8 là Phân trang | Khi bản mới thay bản đang public, link trong câu trả lời cũ trỏ sai mục hoặc không tới mục nào | — | Docs giữ thêm anchor cũ `#secX-Y` để link cũ vẫn chạy | Chấp nhận; câu trả lời sau dẫn theo anchor mới | `[MINOR]` | |
| QA-11 | **Mới** | **#45318** (06/11) · mục 1: "số API key có thể **kích hoạt đồng thời** tối đa là 10 key" | **L236** · "Tối đa 10 key / bot (**tính cả key đã hết hạn nhưng chưa xoá**)"<br>spec `logic-spec.md` L215: đếm `is_deleted = 0`, không lọc trạng thái | Khách hiểu 10 là số key **đang hoạt động**. Thực tế key hết hạn mà chưa xoá vẫn chiếm chỗ → khách còn 9 key hết hạn chưa xoá sẽ chỉ tạo thêm được 1 key | Không verify (màn web) | Câu trả lời chưa chính xác → lần sau ghi "tối đa 10 key chưa xoá / bot, tính cả key đã hết hạn" | Màn hình chỉ đếm key còn hạn → sửa docs L236 (spec code-first đang cho thấy điều ngược lại) | `[MINOR]` | |
| QA-13 | **Mới** | **#45054** (20–21/11) · E5-1: "có thể kiểm tra … đã xác nhận / chưa xác nhận bằng **confirm_status（read／unread）**" | **L1215** · query `confirm_status` nhận **số**: 0 = đã đọc, 1 = chưa đọc<br>**L2084** · `read` / `unread` chỉ là giá trị field trong response | Ví dụ request trong câu trả lời đúng (không truyền `confirm_status`). Nhưng nếu khách lọc theo câu chữ `confirm_status=read` sẽ bị 422 | `confirm_status=read` → 422 "confirm_status must be 0 (read) or 1 (unread), got: read" (P-04) | Câu trả lời dễ hiểu sai → lần sau ghi rõ: lọc dùng `0` / `1`, field response trả `read` / `unread` | — (docs đúng, live khớp) | `[MINOR]` | |
| QA-14 | **Mới** | **#45054** (20–21/11) · E6-1: "URL **đầy đủ (từ domain đến tên file)** được trả về ở `messages[].data`" | **L1594** · "một số bản ghi cũ trả đường dẫn bắt đầu bằng `/msg_template/…` (thiếu host). Khi gặp, ghép với host `https://p.lmes.jp`" | Khách được báo URL luôn đầy đủ nên sẽ dùng thẳng. Với bản ghi cũ, URL là đường dẫn tương đối → tải file lỗi | Có URL tương đối ở `/conversations/detail` (`/ext-media-step/…`, `/ext-media/…`) và cả `/friends/detail` (`/ext-media-bak/…`) (F-11, F-13) | Câu trả lời thiếu → bổ sung trong lần trả lời tới: URL có thể là đường dẫn tương đối, ghép `https://p.lmes.jp` | — (docs đúng nhưng thiếu prefix và thiếu `/friends/detail`, xem P13) | `[MINOR]` | |

### 2.2 Đã xử lý kể từ report 16/11

| # | Nội dung cũ | Đã xử lý thế nào | Bằng chứng |
|---|---|---|---|
| QA-3 | #45054 (09/11) E5④: "lấy cả đã xác nhận và chưa xác nhận thì chỉ định `display_status=all`" | **Đã đính chính với khách 21/11** (E5-1): `display_status` = hiển thị / ẩn, `confirm_status` = đã đọc / chưa đọc, không chỉ định `confirm_status` để lấy cả hai | Comment Slack 21/11 18:44 · docs L1215, L1222 (còn lỗi chữ `read/unread` → QA-13) |
| QA-6 | #42161 (09/10) mục 4: "thao tác tag **hoặc thông tin friend** qua API thì sub-action cũng chạy" — bản 16/11 chỉ nêu `tag.add` và `scenario` | **Docs 22/11 đã bổ sung** tác dụng phụ của `friend_info` | L1660 |
| #46186 | Theo dõi: "gắn + gỡ cùng tag trong 1 request" | WSS trả lời khách 18/11: action gắn tag chạy trước, rồi mới xoá → tag mất. Khớp docs 22/11 (mọi `tag.add` rồi mới tới `tag.remove`) và live 22/11. Ticket Closed 19/11 | L1648 · live "thứ tự tag.add → tag.remove" khớp. ⚠️ Mâu thuẫn trong mô tả của khách vẫn chưa được giải thích (xem §5 Theo dõi) |

### 2.3 Câu trả lời khớp docs nhưng server thật khác (live prd 22/11)

| Nội dung đã trả lời khách | Ticket | Docs | Live prd 22/11 | Hệ quả với khách |
|---|---|---|---|---|
| "Từ request thứ 61 trở đi sẽ bị từ chối với 429 và không được xử lý" — trả lời: đúng | #46091 | L354 · L360 | 62 POST trong 1 phút **đều được xử lý** (POST thứ 61, 62 thực thi thật) — hạn mức đếm theo node (F-03) | Khách thiết kế "gửi tối đa 60 / phút" vẫn an toàn. Nhưng khách dựa vào 429 để biết request nào chưa chạy thì có thể **gửi trùng** khi tự gửi lại các request tưởng đã bị chặn → nên dùng `Idempotency-Key`. Chờ Leader quyết F-03 ở report 03 |

### 2.4 Chỗ khớp (đã đối chiếu với docs 22/11)

| Nội dung đã trả lời khách | Ticket | Docs 22/11 |
|---|---|---|
| Tin gửi qua API được tính vào số tin như gửi từ màn hình quản lý | #42161, #43645 | L980 · L985 |
| `messages/push` / `messages/template` chỉ gửi cho 1 friend, không có API gửi hàng loạt | #43645, #46091 | L955 · L966 |
| do_action 100 friend / 10 action là giới hạn cứng; 1 action sai → cả request bị từ chối; lỗi riêng lẻ không làm request thất bại, không rollback | #43645, #42671 | L1671–L1672 · L1649 · L1654 |
| Rate limit cửa sổ cố định theo phút, 429 kèm `Retry-After`; request lỗi xác thực không bị trừ | #43645, #46091 | L358–L359 · L310 (live khớp phần này) |
| Request bị 429 không được thực thi, LME không tự gửi lại; chống trùng chỉ khi có `Idempotency-Key` | #46091 | L360 · L407 |
| Khuyến nghị chờ `Retry-After` rồi tự gửi lại, kèm `Idempotency-Key` để không xử lý trùng | #46091 (18/11) | L360 · L396 |
| Idempotency: phạm vi theo key, ≤ 100 ký tự, chỉ lưu response 2xx, request lỗi gửi lại được | #43645, #43646 | L404 · L401 · L413 · L417 (live khớp) |
| `success: true` = đã nhận vào hàng đợi, không phải đã tới người nhận | #43645, #45054 | L973 |
| `/conversations/detail` tối đa 100 tin mới nhất, không phân trang; 180 / 365 ngày theo gói LME; tin gửi lỗi không trả về | #43645, #45054 | L1342–L1345 · L391 |
| `block_status`: `block` = LME chặn, `blocked` = friend chặn OA, `normal` | #43646 | L1360 · L2085 |
| `mark_confirmed=false` không đổi trạng thái đã đọc | #42161 | L969 |
| Gắn lại tag đang có thì không xử lý lại; gỡ tag rồi gắn lại thì xử lý lại (câu trả lời nói về Webhook, docs API nói về action của tag) | #42161 | L1914 · L1658 (ngoại lệ docs có nêu: tag cài 「何度でもアクション稼働」 thì action chạy lại cả khi đang có tag — câu trả lời không nhắc) |
| Thao tác tag hoặc friend info qua API thì action đã cài cũng chạy | #42161 | L1658 · L1660 (mới khớp từ bản 22/11) |
| API gửi không có lọc đối tượng; lọc bằng `/conversations`, liên kết khách theo tên / email | #42337 | L459–L468 · L1212–L1224 |
| Base URL, `/v1`, header `X-LME-API-KEY`, định dạng key, `page` / `limit` (mặc định 100, tối đa 500) | #44397 | L229 · L237 · L236 · L370–L371 |
| Lấy tag ID bằng `GET /tags` | #44351 | L740+ |
| Key cũ còn hạn vẫn dùng được khi đã phát hành key mới; không gia hạn / đổi sang vô thời hạn được | #45318 | L257 · L236 · L253 |
| Key hiển thị hạn 2026/11/09 hết hiệu lực 00:00 ngày 10/11 giờ Nhật (= 23:59:59 ngày 09/11) | #45318 | L236 |
| `tag.add` chạy trước `tag.remove` → gắn và gỡ cùng tag trong 1 request thì tag mất | #46186 | L1648 (live khớp) |
| `display_status=all` lấy cả hội thoại hiển thị lẫn ẩn; không truyền `confirm_status` thì lấy cả đã đọc / chưa đọc | #45054 (21/11) | L1222 · L1215 |
| Lấy chi tiết hội thoại định kỳ trong giới hạn 300 request / phút | #45054 (21/11) | L353 |
| Phân trang offset có thể trùng / sót khi có tin mới | #45054 (21/11) | L393 |
| URL file đính kèm nằm ở `messages[].data` của `/conversations/detail` | #45054 (21/11) | L1370 · L1497–L1501 |
| Tin gửi qua API hiển thị ở chat 1:1 của LME | #46297 | L955 |

---

## 3. Câu 2 — Docs đã trả lời được hết câu hỏi của khách chưa

> Đủ = khách đọc docs là tự trả lời được · Một phần = docs có nhưng thiếu ý khách hỏi · Không = docs không nói.

| # | Câu hỏi của khách | Ticket | Docs 22/11 | So với 16/11 | Docs có / thiếu gì | Đề xuất bổ sung |
|---|---|---|---|---|---|---|
| CQ-1 | API dùng được ở gói nào, có tốn phí, có cần đăng ký không | #42161, #42669, #43645, #45054, **#46297** | **Không** | = (thêm 1 ticket) | Docs chỉ nói hạn mức tin theo gói (L980–L985), không nói gói nào dùng được API. Câu trả lời thực tế: mọi gói, không phí thêm (#42161, #46297). Khách #46186, #46575 đang dùng API trên フリープラン | Thêm 1 dòng ở §1: mọi gói dùng được, không phí, không cần đăng ký |
| CQ-2 | Rate limit có dùng chung với màn hình quản trị không, có khác theo gói không; request 422 / replay có bị trừ không | #43645 | Một phần | = | L357–L361: theo bot, 401/403/400-Content-Type không trừ. Thiếu: màn hình quản trị không dùng chung, không khác theo gói, 422 và replay có bị trừ. Live: 422 bị trừ; đếm theo node, không theo bot (F-03) | Ghi rõ 3 ý ở §2.7 (sau khi chốt F-03) |
| CQ-3 | Có API / Webhook lấy kết quả gửi thực tế, tra theo `request_id` không | #43645, #45054 | Một phần | ↓ (bản 22/11 bỏ mục "9. Hỗ trợ") | L973: 200 = vào hàng đợi. L295 · L346: `request_id` "gửi kèm khi liên hệ hỗ trợ" nhưng không còn nói liên hệ ai. Không nói "không có API tra kết quả" | Ghi rõ ở /messages/push; khôi phục đầu mối hỗ trợ |
| CQ-4 | Gửi cùng nội dung cho nhiều người thế nào | #43645, #46091 | Một phần | = | L955: push 1 friend; L361: /do_action gom 100 friend là 1 request. Không nói thẳng "không có gửi hàng loạt", không gợi ý cách | Thêm mục "Gửi cho nhiều friend": lặp push, hoặc tạo step / template gắn tag rồi gọi /do_action |
| CQ-5 | Dùng LINE user ID để gắn tag / cập nhật friend info | #42669 | Một phần | = | Push nhận `line_friend_id` (L966–L967), nhưng do_action chỉ nhận `lmessage_friend_ids` (L1671) và `/friends` không lọc theo LINE user ID (L459–L466) → không đổi được LINE user ID sang `lmessage_friend_id` trừ khi duyệt toàn bộ danh sách | Nói rõ hạn chế, hoặc thêm filter `line_friend_ids` cho `/friends` |
| CQ-6 | Lấy tin cũ hơn 100, phân trang detail, gửi lại sự kiện | #45054 | **Đủ** | = | L1342 "Không lấy được message cũ hơn qua API này" | — |
| CQ-7 | 100 tin đếm thế nào (gửi + nhận, template nhiều bong bóng, dòng log, tin trước khi bật API) | #45054 | Một phần | = | Suy được từ L1514 (template 1 dòng), L1070 (template nhóm nhiều message), L1582 (log là dòng `text`). Không có câu nói thẳng cách đếm, không nói tin trước khi bật API | Thêm cách đếm vào bảng Giới hạn L1341–L1345 |
| CQ-8 | Phân biệt tin nhân viên gửi tay với tin tự động; có ID tin nhắn không | #45054 (hỏi lại 21/11) | Một phần | = | 7.4 phân biệt broadcast / step / event / action / template (L1514–L1526); L1582 nói log không phân biệt được với tin nhân viên. Không nói: text API cùng `text` + `LINE_OA` với tin nhân viên gõ; template nhân viên gửi tay cùng `template` với auto reply; **không có ID tin nhắn** (ConversationMessage chỉ có 4 field, L1365–L1370) | Thêm 1 đoạn "Không có ID tin nhắn" + bảng "nguồn gửi → message_type" |
| CQ-9 | Gọi GET có làm đổi trạng thái đã đọc / trạng thái xử lý không | #45054 | **Không** | = | Docs không nói | Ghi ở §1: GET chỉ đọc, không đổi trạng thái |
| CQ-10 | `last_message_date` đổi khi nào; lấy phần thay đổi thế nào; thứ tự khi phân trang | #45054 | Một phần | = | L393 cảnh báo lệch trang; L1242 không có ngoại lệ tin tự động (QA-5) | Bổ sung điều kiện cập nhật `last_message_date` |
| CQ-11 | Hội thoại đã ẩn / friend đã chặn có lấy được không | #45054 | **Đủ** | ↑ từ Một phần | L453: `/friends` gồm friend chặn OA, bị LME chặn, hội thoại ẩn; L1222 `display_status=all`; L1359–L1360 detail trả `display_status` / `block_status` | — |
| CQ-12 | URL file đính kèm hết hạn khi nào, có cần xác thực không | #45054 | **Không** | = | L1494 chỉ nói "luôn dùng nguyên URL được trả về". Câu trả lời 20–21/11 đã nói: không có thời hạn, không cần đăng nhập, sắp có API download | Ghi thời hạn / điều kiện truy cập URL media (theo câu đã trả lời) |
| CQ-13 | Idempotency: thời hạn, request đồng thời, khác nội dung, retry sau timeout / 429 / 5xx, request lỗi có bị coi là đã dùng | #43645, #43646, **#46575** | **Đủ** | = (bỏ bảng retry nhưng vẫn đủ ý) | L396–L417 · L328 · L360. #46575 (23/11) nói "không tìm thấy mô tả" → nhiều khả năng khách đang đọc bản đang public (cũ), chưa có mục 2.9 | Public bản mới |
| CQ-14 | Gửi lại cùng key, phân biệt "đã xong / đang chạy / thất bại một phần" | #43646 | Một phần | = | Phân biệt được replay (L414) và `in_progress` (L416). "Thất bại một phần" của do_action không biết được (response chỉ có `success` + `request_id`, L1685) nhưng docs không nói thẳng | Ghi rõ: do_action không báo kết quả từng friend / action |
| CQ-15 | Action giữa chừng lỗi có rollback không; có cập nhật có điều kiện (CAS) không; có bị thao tác tay xen vào không | #42671 | Một phần | = | L1649 validate trước; L1654 không rollback **friend khác**; L1648 thứ tự áp action. Không nói rollback giữa các action của cùng friend, không có CAS, không khoá | Bổ sung 3 ý ở "Cách hoạt động" |
| CQ-16 | Cập nhật friend info: bỏ field / chuỗi rỗng / `null` / xoá; chọn nhiều; thay toàn bộ tag | #43646 | Một phần | ↑ một ý | Có `clear`; L1947 "set thiếu / rỗng value" → 422. Thiếu: `value: null`; 選択肢 chọn 1 hay nhiều; không có thao tác "thay toàn bộ tag" | Thêm hành vi `null`; ghi rõ 1 option / lần `set`; không có thay toàn bộ tag |
| CQ-17 | Cập nhật thuộc tính / tag mà **không** kích hoạt action | #43646 | Một phần | ↑ từ Không | L1658 · L1660: action luôn chạy theo cài đặt trên LME. Không nói thẳng "không có tuỳ chọn tắt" (ghi chú dev: không có) | Ghi 1 câu "không có tuỳ chọn tắt action" ở Tác dụng phụ |
| CQ-18 | Bắt đầu scenario từ 1 tin cụ thể trong ngày, giữ thời điểm gửi cũ | #43646 | Một phần | = (rõ hơn) | L1968: `start_from` so với 「N日後」, start_from > 0 thì bỏ step gửi ngay / hẹn giờ không có ngày. Không nói thẳng "không chọn được step trong cùng ngày" | Ghi giới hạn này ở L1968 |
| CQ-19 | Nhiều key cùng lúc, tối đa bao nhiêu, hết hạn lúc mấy giờ, gia hạn được không | #45318 | **Đủ** | ↑ từ Một phần | L236: tối đa 10 key / bot, hết hạn 23:59:59 JST, không gia hạn; L257: xoay key | — (lưu ý QA-11) |
| CQ-20 | Lỗi khi phát hành key, cần kiểm tra gì | #42842 | Một phần | ↑ từ Không | L236 có tối đa 10 key. Thiếu: tên ≤ 50 ký tự, không trùng tên trong bot (spec `logic-spec.md` BR-02, BR-03), thông báo lỗi khi phát hành | Thêm bảng lỗi phát hành key ở §2.2 |
| CQ-21 | Request bị 429 có hiện ở 「送信エラー」 trên màn hình không; tag bị 429 có xem được không | #46091 | **Không** | = | L360 chỉ nói không thực thi. Câu trả lời 18/11: cả gửi tin và gắn / gỡ tag bị 429 đều không hiện trên màn hình, phía khách tự ghi lại | Ghi: không hiện ở màn hình, client tự ghi lại |
| CQ-22 | Tag ID xem ở đâu | #44351 | **Đủ** | = | `GET /tags` (L740+) | — |
| CQ-23 | `tag_ids[]` có nhiều tag: một phần tag xử lý thất bại thì response thế nào | **#46575** | Một phần | Mới | Có: 1 tag ID không tồn tại → 404, cả request không chạy (L1649, L1915, L1919); gắn tag đã có / gỡ tag chưa gắn không lỗi (L1914); tag đạt 人数上限 → không gắn, vẫn 200 (L1659); lỗi riêng lẻ sau validate không làm request thất bại (L1654); response chỉ có `success` + `request_id` (L1685). Thiếu: 1 câu tổng hợp trả lời thẳng "thất bại một phần thì response ra sao" | Thêm 1 đoạn "Thất bại một phần" ở /do_action |
| CQ-24 | Có giới hạn số request theo tháng / số request đồng thời không | #45054 (E5-3) | **Không** | Mới | Docs chỉ có hạn mức theo phút (L353–L354). Câu trả lời 21/11: không có giới hạn nào khác | Ghi 1 câu ở §2.7 |
| CQ-25 | Thay đổi spec API được báo thế nào | #45054 (E9-4) | **Không** | Mới · ↓ (bản 22/11 bỏ "CHÍNH SÁCH TƯƠNG THÍCH" — bản 16/11 L237) | Câu trả lời 20–21/11: báo qua お知らせ trên màn quản lý + LINE. Docs không còn nói | Khôi phục chính sách tương thích + kênh thông báo |
| CQ-26 | Tin gửi qua API có hiện ở chat 1:1 không | #46297 | **Đủ** | Mới | L955 "Message gửi đi xuất hiện trong lịch sử chat 1:1 của LME" | — |

Tổng: **Đủ 6** (CQ-6, 11, 13, 19, 22, 26) · **Một phần 14** · **Không 6** (CQ-1, 9, 12, 21, 24, 25).

> Ngoài phạm vi docs API (không tính): Webhook — chữ ký, gửi lại, định dạng chuyển tiếp (#42161, #42669, #43645, #45054 E4, #42670, #46297 ①) · giá gói, số nhân viên, quyền nhân viên, app mobile, chuyển đổi từ LINE OA, xử lý dữ liệu khi huỷ kết nối, lưu dữ liệu ra ngoài / dùng AI (#42669, #45054 E6-3, E7–E9). Môi trường test (#45054 E9-2) xét ở QA-12.
> Chưa xét được: **#46545** (chưa đọc được nội dung).

---

## 4. Câu 3 — Param / trạng thái chưa được định nghĩa rõ

| # | Param / trạng thái | Docs 22/11 ghi | Chưa rõ ở đâu | Phát hiện từ | Trạng thái so với 16/11 | Đề xuất ghi vào docs |
|---|---|---|---|---|---|---|
| P1 | `block_status` | **L1360**, **L2085** · 3 giá trị `normal` / `blocked` / `block` | Không nói khi **cả hai bên cùng chặn** thì trả gì | #43646 (khách hỏi; trả lời: `block`) | Còn | Thêm: cả hai cùng chặn → `block` |
| P2 | `last_message_date`, `last_message` | **L1241–L1242** · "Nội dung tóm tắt / thời điểm tin nhắn cuối" | Tin nào làm cập nhật (theo câu trả lời: tin gửi tự động không cập nhật) | #45054 | Còn | Liệt kê loại tin có / không cập nhật |
| P3 | Giới hạn 100 tin của `/conversations/detail` | **L1342** · "Tối đa 100 message gần nhất" | Đơn vị đếm: dòng hay bong bóng; dòng log hệ thống có chiếm chỗ không; tin trước khi bật API. L1070 + live TPL-03 cho thấy template nhóm = nhiều dòng | #45054 | Còn (rõ hơn một ý) | Thêm cách đếm (QA-9 phải chốt trước) |
| P4 | `friend_info.value` | **L1927** · bắt buộc với `set` (trừ SELECT), được trim · **L1947** · thiếu / rỗng → 422 "set requires value" | `value: null` trả gì (ghi chú dev: `null` → 422) | #43646 | Rõ một phần | Thêm trường hợp `null` vào bảng lỗi L1947 |
| P5 | Field 選択肢 (`SELECT`) | **L1928** · `option_id` (1 giá trị) | Không nói field có cho chọn nhiều không, không có cách gán nhiều option | #43646 | Còn | Ghi rõ 1 option / lần `set` |
| P6 | Thời gian lưu Idempotency-Key | **L405** · "ít nhất 24 giờ", dọn không cố định | Sau 24 giờ không xác định được kết quả; câu trả lời gửi khách lại nói đúng 24 giờ (QA-8); #46575 vừa hỏi lại | #43645, #43646, #46575 | Còn | Chốt 1 cách nói cho docs và câu trả lời |
| P7 | Rate limit — loại request bị trừ, đơn vị đếm | **L357** "theo bot" · **L359** · 401 / 403 / 400-Content-Type không bị trừ | Không nói 404 / 422 / replay idempotency có bị trừ (ghi chú dev: 422 và replay bị trừ; live: 422 bị trừ). Live: đếm theo node, không theo bot (F-03) | #43645, #46091 | Còn | Liệt kê đủ; sửa "theo bot" nếu server giữ cách đếm theo node |
| P8 | API key: hạn dùng, số lượng, tên | **L236** · 4 lựa chọn hạn dùng, mặc định 30日, hết hạn 23:59:59 JST, tối đa 10 key / bot (tính cả key hết hạn chưa xoá), không gia hạn | Còn thiếu: tên ≤ 50 ký tự, không trùng tên trong bot | #45318, #42842 · spec `logic-spec.md` L189, L215, L355–L356 | Phần lớn đã rõ | Thêm quy tắc tên key |
| P9 | URL media trong `data` | **L1494** · "luôn dùng nguyên URL được trả về" | Thời hạn hiệu lực, có cần xác thực không (câu trả lời 20/11: không hạn, không cần đăng nhập) | #45054 | Còn | Ghi thời hạn / điều kiện truy cập |
| P10 | `scenario.resume` · `start_from` | **L1968** · so với 「N日後」 · **L1973** · lớn hơn step cuối → không gửi gì, chuyển `completed`, chạy 終了後シナリオ | — | #43646 | **Đã rõ** | — |
| P11 | Kết quả từng friend / action của `/do_action` | **L1653–L1654** · **L1685** | Response chỉ có `success` + `request_id`; không có trường nào cho biết action lỗi riêng lẻ / tag bị bỏ qua do 人数上限. L1653 chỉ hướng dẫn kiểm tra friend ID, chưa hướng dẫn kiểm tra kết quả action | #43645, #43646, #46575 | Còn | Thêm cách kiểm tra khuyến nghị (gọi `/friends/detail` sau request) |
| P12 | Request bị 429 | **L360** · không được thực thi | Không xuất hiện ở 「送信エラー」 trên màn hình (theo câu trả lời #46091) | #46091 | Còn | Ghi 1 câu ở §2.7 |
| P13 | URL tương đối trong `data` | **L1594** · bản ghi cũ có thể bắt đầu bằng `/msg_template/…`, ghép `https://p.lmes.jp` | Live: prefix thực tế là `/ext-media-step/…`, `/ext-media/…`, `/ext-media-bak/…` (không gặp `/msg_template/`); `/friends/detail` (field IMAGE / FILE) cũng có URL tương đối nhưng L1594 chỉ nói ở `/conversations/detail` | #45054 (E6) · live F-11, F-13 | **Mới** | Nói chung "mọi đường dẫn bắt đầu bằng `/`", áp cho cả `/friends/detail` |

> Ngoài 13 điểm trên, report 02 (`../v1.3.0_2026-11-21/02-api-docs-review.md`) và report 03 live verify đã liệt kê thêm các param thiếu thông tin hoặc lệch server nhưng chưa có khách hỏi (vd F-01 IMAGE / FILE ghi được qua API, F-04 TEXT > 500 không lưu, F-05 tràn số `point_plus`).

---

## 5. Việc nên làm

### Đính chính / trả lời khách (ưu tiên)

- [ ] **#45054** — khách chờ trả lời câu hỏi 21/11, **hạn 27/11**. Trong câu trả lời tới nên gộp:
  - QA-4: nói rõ những gì phân biệt được qua `message_type` (auto reply = `template`, nhân viên gõ = `text`, broadcast / step / nhắc lịch / action có loại riêng) và những gì không phân biệt được — chỉ phần "không phân biệt được" mới cần cải tiến.
  - QA-12: môi trường test — Leader chốt bên đúng trước khi trả lời.
  - QA-13: lọc `confirm_status` dùng `0` / `1`.
  - QA-14: URL file đính kèm có thể là đường dẫn tương đối.
  - QA-9: cách đếm 100 tin.
  - QA-5: tuỳ Leader chốt.
- [ ] **#43646**: QA-1 (gửi lại cùng key sau khi xong → 200 replay, không phải 409; live 22/11 đã xác nhận) · QA-2 (`type: "friend_info"` + `action: "point_clear"`).
- [ ] **#45318**: QA-11 (10 key tính cả key hết hạn chưa xoá) — nếu Leader thấy cần.
- [ ] **#43645**: QA-7 (rate limit tính theo bot, không theo tài khoản) — nếu Leader thấy cần; chờ kết luận F-03.

### Ticket mới (23/11)

| Ticket | Việc | Gợi ý trả lời theo docs 22/11 |
|---|---|---|
| #46575 | Trả lời 2 câu | **①** Toàn bộ request được kiểm tra trước: chỉ cần 1 tag ID trong `tag_ids` không tồn tại / đã xoá / thuộc bot khác → 404, **không action nào chạy** (L1649 · L1919). Sau khi qua kiểm tra: gắn tag đã có / gỡ tag chưa gắn không lỗi (L1914); tag đã đạt 人数上限 thì không được gắn nhưng không báo lỗi (L1659); lỗi riêng lẻ không làm request thất bại (L1654). Response luôn chỉ có `success` + `request_id`, không liệt kê tag / friend lỗi (L1685) → muốn chắc thì đọc lại `/friends/detail`. **②** Kết quả thành công lưu **ít nhất 24 giờ**, thời điểm dọn không cố định → không dùng lại key (L405, tránh lặp QA-8); cùng key mà body / path khác → 409 `conflict` (L415) |
| #46561 | Trùng lần gửi form với #46575 | Gộp vào #46575 / đóng trùng |
| #46545 | Chưa đọc được nội dung | Cần human mở file CSV khách gửi (link Drive trong ticket) rồi phân tích lại |

### Bổ sung docs (gửi WSSJ cùng câu hỏi ở report 02)

- [ ] Gói / phí API (CQ-1) — bị hỏi 5 lần.
- [ ] Bỏ staging khỏi bản đưa khách, hoặc nói rõ cách dùng staging (QA-12).
- [ ] Khôi phục chính sách tương thích + kênh thông báo thay đổi (CQ-25) và đầu mối hỗ trợ (CQ-3) — 2 mục bị bỏ ở bản 22/11.
- [ ] Điều kiện cập nhật `last_message_date` (QA-5, P2) và cách đếm 100 tin (QA-9, P3).
- [ ] Bảng "nguồn gửi → message_type" + "không có ID tin nhắn" (QA-4, CQ-8).
- [ ] Đoạn "thất bại một phần" của /do_action (CQ-23, P11).
- [ ] Quy tắc tên key + lỗi phát hành key (P8, CQ-20).
- [ ] `block_status` khi cả hai cùng chặn (P1); `value: null` (P4); request bị trừ rate limit (P7); URL media tương đối + thời hạn (P9, P13); 429 không hiện ở 送信エラー (P12, CQ-21); GET không đổi trạng thái (CQ-9).
- [ ] Ví dụ `point_clear` (QA-2); giữ anchor cũ `#secX-Y` (QA-10).

### Theo dõi

- **#46186** (Closed 19/11): khách mô tả tag **vẫn hiện ở chi tiết friend** nhưng タグ管理 = 0; câu trả lời gửi khách là "gắn rồi gỡ cùng tag trong 1 request nên tag bị xoá". Hai ý này chưa khớp nhau (nếu tag đã bị gỡ thì chi tiết friend cũng không còn tag). Ticket đã đóng nhưng chưa giải thích phần này — nếu khách hỏi lại thì cần điều tra tiếp (vd số người ở タグ管理 có bị cache / tính theo lịch sử hay không).
- **#45054**: theo dõi hạn 27/11.
