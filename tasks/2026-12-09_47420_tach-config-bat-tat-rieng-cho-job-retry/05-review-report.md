# 05 — Review Report

> Draft cho Leader verify. Ticket #47420 — `[JOB] Tách config bật/tắt riêng cho job retry webhook relay (HandleRetryWebhookRelayManager)`.
> Report chỉ ghi phần THIẾU + việc phải làm.

## 0. Nguồn TC

| Trường | Giá trị |
|---|---|
| Nguồn đã dùng | `(1) Studio task #684` (round 1, branch `ai_studio_implement_47420`) |
| Tổng số TC review | `29` |

---

## 1. Coverage — đánh giá ảnh hưởng Dev + diff code

**Trả lời**:

| Chiều | Kết quả |
|---|---|
| **(a) dev-impact** — `03-dev-impact.md` mục 4 (BUG + F1–F7 + D1–D2 + T1–T4) | `11/14 mục có TC` — **CHƯA ĐỦ** (thiếu F2, D1, T4) |
| **(b) diff code** — Studio `spec_delta.diffAvailable=false` → fallback file 03 mục 2–3 (3 file: `ConfigFile.java`, `AppMain.java`, `config.properties`) + 7 dòng `dev_impact` của Studio | `9/12 điểm có TC` — **CHƯA ĐỦ** |

**Kết luận**: `20/26 mục đủ TC (đếm theo nội dung TC; TC mang mã quan điểm lạ xử lý ở §2) · 6 mục chưa đủ gộp thành 4 vùng · 2 GAP · 2 RISK`

| # | Vùng thiếu | Chiều | TC hiện có | Thiếu gì | Severity |
|---|---|---|---|---|---|
| G1 | F2 — `AppMain` init cache `WebhookRelaySettingManager` khi `CALLBACK‖LME‖RETRY`, gồm luồng nạp lại 60 giây | `dev-impact` + `diff code` | `NEW-2` (chỉ kiểm nạp lần đầu) · `NEW-6` (tắt kênh **trước** khi khởi động) | RISK — chưa TC nào đổi cấu hình bot trong lúc server chỉ bật retry đang chạy. Nếu luồng nạp lại không chạy ở chế độ này, server retry gửi lại tới URL / secret cũ mãi (BR-47: URL + secret lấy theo cấu hình hiện tại) | `[MAJOR]` |
| G2 | Request gửi lại do server chỉ bật retry gửi: `X-Lme-Signature` · `X-Lme-Delivery-Id` · body | `diff code` (dev_impact: "output receiver") | `NEW-2` · `NEW-16` · `NEW-25` · `NEW-26` (chỉ đếm request tới stub) | RISK — không TC nào so header + body của lần gửi lại với lần gửi đầu khi 2 lần do 2 server khác nhau gửi. Cảnh báo thiếu `LARAVEL_APP_KEY` hiện chỉ nằm ở job forward kênh LME (job-spec L236) → server chỉ retry thiếu key sẽ gửi lại không chữ ký mà không ai biết | `[MAJOR]` |
| G3 | T4 + dev_impact "deploy phải duy trì đúng 1 retry instance, **tính cả jar cũ tự bật theo forward**" | `dev-impact` + `diff code` | `NEW-17` · `NEW-18` (2 tiến trình đều là jar mới) | GAP — 0 TC có tiến trình jar cũ (tự chạy retry theo cờ forward) chạy cùng tiến trình jar mới bật cờ retry, là tình huống có thật khi rolling deploy | `[BLOCKER]` |
| G4 | D1 — khoá `ENABLE_RETRY_FORWARD_WEBHOOK` trong config **thật** của từng server job | `dev-impact` | `NEW-19` (chỉ đọc file mẫu trong repo) | GAP — 0 TC kiểm config + log khởi động trên server thật sau deploy. Quên thêm cờ = retry dừng im lặng, row tồn trong `webhook_relay_queue` (rủi ro chính Dev tự nêu) | `[BLOCKER]` |

---

## 2. Thiếu so với quan điểm test

**Kết luận**: `9 quan điểm Trigger khớp task · 9 chưa cover đủ theo mã` — 3 quan điểm chỉ cần đổi mã TC (FUNC-001, REG-RUN-001, REG-SHARED-001); 19/29 TC đang mang mã Studio lạ hoặc không có mã.

| # | Mã quan điểm | Ưu tiên | Thiếu gì | Severity |
|---|---|---|---|---|
| Q1 | `ENV-003` ★ | Cao | GAP — job nền + cấu hình theo từng server, nhưng 0 TC chạy hoặc lên kế hoạch ở staging/prd (28/29 TC `env_scope = local`) | `[BLOCKER]` |
| Q2 | `SEC-002` | Cao | GAP — không TC kiểm chữ ký `X-Lme-Signature` (secret) của lần gửi lại khi server chỉ bật retry (gộp với G2) | `[BLOCKER]` |
| Q3 | `CONC-001` | Cao | RISK — chỉ có `NEW-17` (Abnormal). Thiếu: (a) ≥ 2 tiến trình cùng bật forward 1 kênh (topology ticket nhắm tới — job-spec §3.7: scanner không giành row nguyên tử); (b) jar cũ + jar mới chồng nhau (G3). Normal = 1 tiến trình (`NEW-1`, mã REG-SHARED-001) | `[MAJOR]` |
| Q4 | `JOB-001` ★ | Cao | RISK — 0 TC mang mã. Nội dung retry có ở `NEW-11/12/13/20/23/24` (mã khác / không mã). Thiếu Boundary: backlog > 50 delivery (job quét tối đa 50 delivery/lượt) khi bật lại server retry sau thời gian không có server retry | `[MAJOR]` |
| Q5 | `DATA-CACHE-001` | Trung bình → Cao (output gửi ra hệ thống khách) | RISK — `NEW-2` (mã lạ) chỉ kiểm nạp cache lần đầu ở chế độ chỉ retry; nạp lại chưa kiểm (gộp với G1) | `[MAJOR]` |
| Q6 | `COMPAT-LEGACY-001` ★ | Cao | RISK — chỉ `NEW-19` (Normal, đọc file mẫu). `NEW-4` (file config cũ không có khoá) mang mã lạ `TOOL-AXIS-001` → đổi mã. Boundary (khoá có nhưng rỗng / `2` / `-1` / `true` / có khoảng trắng): **chưa đề xuất TC** vì expected chưa chốt → §8 #3 | `[MAJOR]` |
| Q7 | `FUNC-001` | Cao | RISK — 0 TC mang mã; nội dung đủ ở `NEW-2/5/6/7/8/9/10` (mã lạ) → chỉ cần đổi mã. Boundary: cờ 0/1 không có biên trong miền; biên ngoài miền ở Q6 | `[MAJOR]` |
| Q8 | `REG-RUN-001` | Cao | RISK — có `NEW-14` (Normal), `NEW-15` (Abnormal); Boundary chỉ ở `NEW-18` (mã lạ `TOOL-PAIRWISE-001`), backlog trước deploy ở `NEW-16` (mã lạ `TOOL-OLDREC-001`) → đổi mã, không cần TC mới | `[MAJOR]` |
| Q9 | `REG-SHARED-001` | Cao | RISK — có Normal (`NEW-1`, `NEW-11`), Abnormal (`NEW-12`); Boundary chỉ ở `NEW-13` (mã lạ `TOOL-AXIS-001`) → đổi mã | `[MAJOR]` |

**Đề xuất đổi mã quan điểm trên Studio** (`testcase_update`, không cần TC mới):

| TC | Mã hiện tại | Đổi sang | Loại case |
|---|---|---|---|
| `NEW-2` · `NEW-7` | `STATE-MATRIX-001` · `RULE-TOOL-029` | `FUNC-001` | Normal |
| `NEW-5` · `NEW-6` · `NEW-8` · `NEW-9` · `NEW-10` | `STATE-MATRIX-001` · `TOOL-NEGCTRL-001` · `TOOL-KNOW-002` · `TOOL-KNOW-002` · `TOOL-AXIS-001` | `FUNC-001` | Abnormal |
| `NEW-3` | `OBS-001` | `REG-SHARED-001` | Normal |
| `NEW-13` | `TOOL-AXIS-001` | `REG-SHARED-001` | Boundary |
| `NEW-27` · `NEW-28` | (không có) | `REG-SHARED-001` | Abnormal |
| `NEW-4` | `TOOL-AXIS-001` | `COMPAT-LEGACY-001` | Abnormal |
| `NEW-16` | `TOOL-OLDREC-001` | `REG-RUN-001` | Normal |
| `NEW-18` | `TOOL-PAIRWISE-001` | `REG-RUN-001` | Boundary |
| `NEW-25` · `NEW-26` | (không có) | `REG-RUN-001` | Abnormal |
| `NEW-29` | (không có) | `JOB-001` | Normal |
| `NEW-20` · `NEW-23` · `NEW-24` | (không có) | `JOB-001` | Abnormal |

**Đã loại khỏi phạm vi** (Trigger gần nhưng không khớp):
- `STATE-001` — diff không thêm chuỗi ghi dữ liệu nhiều bước; thứ tự khởi động cache → retry → forward đã kiểm ở `NEW-1`.
- `DATA-DB-001` — diff không thêm câu UPDATE/DELETE; `resumeStuckRow` reset toàn bảng là thiết kế có sẵn (feature-spec L1121), ticket chỉ đổi server nào chạy nó.
- `INTG-HOOK-001` — phần nhận webhook LINE không đổi; trùng / dedupe phía gửi ra xét ở CONC-001 + G2.
- `DEPLOY-LIVE-001` — không đổi payload / API / form, không có client cũ gọi server mới.
- `ENV-002` — chỉ thêm 1 khoá config job, không phải CDN / security rule; phần cấu hình từng server xét ở ENV-003 (Q1).

---

## 3. TC trùng lặp nội dung

| Nhóm trùng | TC giữ lại | TC đề nghị xóa / gộp | Loại trùng | 4 yếu tố trùng nhau | Severity |
|---|---|---|---|---|---|
| DUP-1 | `NEW-9` | `NEW-21` | `DUP-SUBSET` | Mã: `NEW-21` chưa có mã, cùng ý định với `NEW-9` · Abnormal · server chỉ forward kênh LINE, lần gửi đầu gặp lỗi có retry · cờ retry tắt (thiếu khoá = 0) → 1 request, row `WAITING` `attempt_count=1`, không gửi lại, không ghi lỗi. 408 và 500 đều là lỗi có retry (feature-spec §3.8.5) nên kết quả như nhau | `[MINOR]` |
| DUP-2 | `NEW-10` | `NEW-22` | `DUP-SUBSET` | Như DUP-1, ở kênh LME | `[MINOR]` |

- **Gate đã chạy**: giả định xóa `NEW-21`, `NEW-22` → coverage §1 + §2 còn nguyên? **Có** — lỗi 408 có retry vẫn được `NEW-23` / `NEW-24` kiểm (gửi lại đủ 3 lần). Nếu muốn giữ 408 thì gộp làm biến thể dữ liệu vào `NEW-9` / `NEW-10` thay vì giữ 2 TC riêng.
- Không có `DUP-INFLATE`.
- Đã rà 29 TC. Cặp `NEW-25`/`NEW-26` với `NEW-2` gần giống nhưng expected khác (`attempt_count` 3 so với 2, thêm 1 lần lỗi khi gửi lại) → không tính trùng.

---

## 4. Mâu thuẫn trong TCs

| # | Loại | TC liên quan | Nội dung check trùng nhau | Expected A | Expected B / nguồn đối chiếu | Khả năng sai | Severity | Ai chốt |
|---|---|---|---|---|---|---|---|---|
| C1 | `CONF-SPEC` | `NEW-4` · `NEW-7` · `NEW-9` · `NEW-10` | Server bật cờ forward, không bật cờ retry | Job gửi lại **không** khởi động; row lỗi lần đầu nằm `WAITING`, không được gửi lại | feature-spec §7.2 L1057: `HandleRetryWebhookRelayManager` — "Bật khi 1 trong 2 kênh bật"; L121 "tự bật khi một trong hai kênh bật"; job-spec L71: "Job thử lại không có flag riêng" | TC sai / spec cũ hơn bản fix (#47420 đổi chính quy tắc này) → cần update | `[BLOCKER]` (rule thuộc root cause) | `Dev` |
| C2 | `CONF-SPEC` | `NEW-2` · `NEW-3` | Server chỉ bật retry: nạp cache + log khởi động | Cache cấu hình được nạp dù 2 cờ forward tắt; log `Config enable: ENABLE_RETRY_FORWARD_WEBHOOK - thread N`, không còn dòng cũ | feature-spec §7.2 L1054: `WebhookRelaySettingManager` — "Bật khi 1 trong 2 kênh bật"; job-spec L72: log `Config enable: RETRY_FORWARD_WEBHOOK - thread N` | TC sai / spec cũ hơn bản fix → cần update | `[MAJOR]` | `Dev` |
| C3 | `CONF-SPEC` | `NEW-17` · `NEW-18` | 2 tiến trình cùng bật **cả 2 cờ forward** trên cùng DB, coi là cấu hình hợp lệ (chỉ retry giới hạn 1 server) | Chỉ kiểm phần retry; mặc nhiên coi việc gửi lần đầu từ 2 server là an toàn | job-spec §3.7 L266–268: scanner kênh 1/2 "2 instance cùng quét sẽ cùng lấy một row"; khởi động "Chỉ đúng khi 1 instance (đã chốt)"; feature-spec #20 / R-11 | (A) TC + ticket đúng: prd sẽ chạy forward trên nhiều server → spec "chốt 1 instance" cũ, và forward còn rủi ro gửi trùng lần đầu ngoài phạm vi #47420 · (B) spec đúng: mỗi kênh forward chỉ 1 server → `NEW-17` / `NEW-18` phải đổi setup (B không bật forward, hoặc bật kênh khác A) | `[MAJOR]` | `Dev` + `Leader` |

**Đã rà**: 29 TC × `spec-features/admin/webhook-relay/feature-spec.md` (§1 cấu hình job, §2.8.3 retry, §3.8.5 mã lỗi, §7.2–7.3 job) + `job/job-spec.md` (§1.3, §3.1, §3.7). **kho-tcs chưa có FA-047 (Webhook転送)** — không đối chiếu `CONF-KHO` được. Không có `CONF-TC`. Không có tính năng IGNORE (`framework/ignore-features.md` không khớp).

---

## 5. Issues khác

| # | Severity | TC / phạm vi | Vấn đề | Đề xuất fix |
|---|---|---|---|---|
| I1 | `[MAJOR]` | Cả bộ | Chỉ 19/29 TC Đạt (65,5% < 80%). 10 TC `NEW-20` → `NEW-29` (thêm qua MCP bởi `haodtb@mcp`) chưa chạy lần nào | Sửa expected theo I4 rồi chạy 10 TC này |
| I2 | `[MAJOR]` | 28/29 TC (trừ `NEW-19`) | RULE-08 / ENV-003: 19 TC đã chạy đều ở `local`; `env_scope` chỉ có `local`. Task là job nền + cấu hình theo từng server → không kết luận được từ local (1 tiến trình local không chứng minh topology prd) | Mở `env_scope` các TC job chính (`NEW-1`, `NEW-7`, `NEW-9`, `NEW-11`, `NEW-12`) ra `dev, local, prd, staging`; tối thiểu chạy `TC-ENV003-01` (§7) |
| I3 | `[MAJOR]` | `NEW-17` · `NEW-18` | Chạy 2 tiến trình cùng bật forward nhưng expected không đếm số lần gửi **lần đầu** → TC có thể Đạt trong khi stub đã nhận trùng (job-spec §3.7) | Thêm expected "mỗi event đúng 1 request lần đầu", hoặc chỉ bật forward ở A — tuỳ §8 #2 |
| I4 | `[MAJOR]` | `NEW-21` → `NEW-28` | Expected rẽ 2 nhánh "nếu baseline coi 408/400 là retryable … nếu không thì ghi nhận" → không đo lường được, ai chạy cũng có thể chấm Đạt | Bỏ nhánh "nếu", ghi 1 kết quả theo feature-spec §3.8.5: 408 / 504 = `TIMEOUT` **có** retry (gửi tối đa 3 lần, cách 1 phút); 400 = `HTTP_ERROR` **không** retry, ghi 1 dòng `webhook_relay_error` ngay sau lần 1 |
| I5 | `[MAJOR]` | `NEW-2` · `NEW-4` · `NEW-5` · `NEW-18` | Tiền điều kiện trỏ sang TC khác ("Như TC 'Bật cờ gửi lại cùng hai cờ forward…'", "như TC 'Hai server chạy song song…'"); `NEW-2` bước 5 "(như TC trên)". TC lên Studio từng dòng → người chạy không dựng lại được | Chép đủ vào từng TC: ref nhánh + commit, bot W47 bật 2 kênh, URL 2 kênh trỏ stub local, bạn bè test, cách tạo event kênh LINE ở local |
| I6 | `[MINOR]` | `NEW-20` → `NEW-29` | Không có mã quan điểm, `screen` trống → không map được coverage | Gắn mã theo bảng đổi mã ở §2; điền `screen` theo nhóm của 19 TC AI |
| I7 | `[MINOR]` | `NEW-1` | Expected "thread N" khi không khai báo `NUMBER_THREAD_RETRY_FORWARD_WEBHOOK` → không đo được | Ghi rõ `thread 5` (mặc định, feature-spec L121) |
| I8 | `[NIT]` | `NEW-1` · `NEW-2` · `NEW-9` · `NEW-11` · `NEW-12` · `NEW-13` … | Trích "BR-21" cho quy tắc gửi lại. Trong `spec-features/admin/webhook-relay/feature-spec.md`, BR-21 = "Chỉ trả mask" (secret); quy tắc retry là BR-31 + BR-47 | Kiểm lại nguồn đánh số BR (có thể Spec Studio đánh số khác); thống nhất để Leader tra ngược đúng |

---

## 6. TCs thừa / ngoài phạm vi task

Đã rà 29 TC — **không có TC nào ngoài phạm vi task.**

- `NEW-23` / `NEW-24` (408 × 3 lần → FAILED) kiểm phân loại mã HTTP, phần này diff không đổi — nhưng dẫn được từ `dev_impact` "candidate regression: retry thành công / thất bại cuối" → giữ.
- `NEW-8` chạy trên ref base: TC đối chứng tái hiện hạn chế cũ (1 lượt bản cũ) → giữ.

---

## 7. TCs đề xuất bổ sung (6)

**Đã đối chiếu trước khi viết**:

| Mục | Kết quả |
|---|---|
| File kho TCs đã đọc | `kho-tcs chưa có FA-047 (Webhook転送) — không đối chiếu được` |
| Vùng regression phát hiện từ kho | Không có (kho chưa có tính năng) |
| Conflict expected vs kho | Không |
| GAP dùng lại TC kho (không viết mới) | Không |
| Căn cứ TC regression `R<x>` | Không có TC R |
| Xác nhận chống trùng | Đã đối chiếu 29 TC ở BƯỚC 0 — **không TC đề xuất nào trùng** (`NEW-17`/`NEW-18` dùng 2 jar mới và không đếm lần gửi đầu; `NEW-2` không đổi cấu hình khi đang chạy, không so header) |

| ID | Nhóm | Mã quan điểm | Màn hình/chức năng | Loại case | Chạy | Phạm vi ENV | Surface | Tên case | Tiền điều kiện | Các bước thực hiện | Dữ liệu nhập | Kết quả mong đợi | Kết quả thực thi | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TC-ENV003-01 | Job | ENV-003 | Webhook relay 「Webhook転送」 deploy job: Xác nhận server bật cờ retry trên môi trường thật | Normal | auto | staging, prd | job, web | Sau deploy: đúng 1 server job bật ENABLE_RETRY_FORWARD_WEBHOOK, event lỗi lần đầu vẫn được gửi lại, không có backlog quá hạn | - Đã deploy jar nhánh `ai_studio_implement_47420` lên mọi server job đang bật `ENABLE_FORWARD_WEBHOOK_CALLBACK` / `ENABLE_FORWARD_WEBHOOK_LME`, theo lưu ý deploy của Dev (đúng 1 server thêm `ENABLE_RETRY_FORWARD_WEBHOOK=1`).<br>- Có danh sách server job, quyền đọc log khởi động từng server và quyền đọc bảng `webhook_relay_queue` (linedb).<br>- Bot QA `QA47` (bot test, không phải bot khách hàng) bật kênh LME 「L Messageデータ転送」, URL nhận = endpoint QA HTTPS đổi được mã trả về (503 / 200) và ghi lại từng request (thời điểm, header, body).<br>- Bạn bè test システム表示名 `QA47_F01` (gọi tắt F01) đã kết bạn bot QA47.<br>- Tag test `T47` chưa gắn cho F01. | 1. Đọc log khởi động jar mới trên từng server job.<br>2. Ghi lại server có dòng 「Config enable: ENABLE_RETRY_FORWARD_WEBHOOK - thread N」.<br>3. Đếm row `webhook_relay_queue` có `status=0` và `next_attempt_at` sớm hơn hiện tại quá 5 phút.<br>4. Đặt endpoint QA trả 503.<br>5. Mở màn Danh sách bạn bè 友だちリスト của bot QA47, gắn tag T47 cho F01.<br>6. Khi endpoint QA nhận request đầu tiên, đặt endpoint trả 200.<br>7. Chờ 3 phút, xem request ở endpoint QA.<br>8. Mở màn 「Webhook転送」 tab kênh LME của bot QA47, bấm 「最新に更新」, xem card Lỗi chuyển tiếp 「転送エラー」.<br>9. Sau 30 phút, lặp lại bước 3. | Endpoint QA: lần 1 trả 503, từ lần 2 trả 200 | - Đúng 1 server job có dòng 「Config enable: ENABLE_RETRY_FORWARD_WEBHOOK - thread N」, N = `NUMBER_THREAD_RETRY_FORWARD_WEBHOOK` của server đó (mặc định 5).<br>- Mọi server còn lại đang bật cờ forward có dòng 「ENABLE_RETRY_FORWARD_WEBHOOK is off on this server…」.<br>- Endpoint QA nhận lần gửi đầu (503) và đúng 1 lần gửi lại khoảng 1 phút sau (200), 2 request cùng `X-Lme-Delivery-Id`.<br>- Card 「転送エラー」 tab kênh LME không có dòng lỗi mới.<br>- Bước 3 và bước 9: 0 row `status=0` quá hạn 5 phút. | | Lấp G4 · Q1 · chỉ staging+prd vì cần deploy thật (số server + config từng server không tái hiện ở local) · Đánh giá spec: lưu ý deploy Dev (handoff 08/12): đúng 1 server `=1`, theo dõi row WAITING sau deploy; 503 = `UNAVAILABLE` có retry (feature-spec §3.8.5) · Evidence: log khởi động từng server + kết quả query + log endpoint QA + ảnh card 「転送エラー」 |
| TC-SEC002-01 | Job | SEC-002 | Webhook relay 「Webhook転送」 job gửi lại: Lần gửi lại từ server chỉ bật retry giữ chữ ký, delivery id, body | Normal | auto | dev, local, prd, staging | job, web, line-friend | Lần gửi lại do server chỉ bật retry gửi giữ nguyên X-Lme-Delivery-Id + body của lần gửi đầu và gắn X-Lme-Signature đúng secret từng kênh | - 2 tiến trình job cùng build từ nhánh `ai_studio_implement_47420` (@`4d23d137d5eb`), cùng DB, thư mục / cấu hình / log riêng: F (chỉ forward 2 kênh) và R (chỉ retry). Cả 2 có `LARAVEL_APP_KEY` giống `APP_KEY` của web.<br>- Bot test `W47` bật kênh LINE 「LINE公式アカウントデータ転送」 và kênh LME 「L Messageデータ転送」, URL nhận 2 kênh = stub ghi lại header + body từng request, đổi được mã trả về.<br>- Đã ghi secret 2 kênh: màn 「Webhook転送」, bấm icon mắt ở ô Secret ký 「署名シークレット」 từng tab → S1 (kênh LINE), S2 (kênh LME).<br>- Bạn bè test システム表示名 `W47_F01` (gọi tắt F01) đã kết bạn bot W47; tag `T47` chưa gắn cho F01.<br>- R chưa chạy; không tiến trình job nào khác trên cùng DB. | 1. Cấu hình F theo Dữ liệu nhập, khởi động F.<br>2. Đặt stub trả 500 cho cả 2 kênh.<br>3. F01 gửi tin 「G2 sign」 cho bot W47 (local/dev: chèn 1 bản ghi `callback_event` của bot W47, `status` 2, `status_sync` NULL).<br>4. Mở màn 友だちリスト, gắn tag T47 cho F01.<br>5. Chờ stub nhận request đầu tiên của cả 2 kênh; lưu `X-Lme-Signature`, `X-Lme-Delivery-Id`, body của 2 request.<br>6. Đặt stub trả 200 cho cả 2 kênh.<br>7. Cấu hình R theo Dữ liệu nhập, khởi động R.<br>8. Chờ 2 phút, lưu header + body của lần gửi lại 2 kênh. | F: `ENABLE_FORWARD_WEBHOOK_CALLBACK=1`, `ENABLE_FORWARD_WEBHOOK_LME=1`, `ENABLE_RETRY_FORWARD_WEBHOOK=0`<br>R: `ENABLE_FORWARD_WEBHOOK_CALLBACK=0`, `ENABLE_FORWARD_WEBHOOK_LME=0`, `ENABLE_RETRY_FORWARD_WEBHOOK=1` | - Kênh LME: lần gửi lại có `X-Lme-Signature` = S2; `X-Lme-Delivery-Id` trùng lần gửi đầu; body giống từng byte lần gửi đầu.<br>- Kênh LINE: lần gửi lại có `X-Lme-Delivery-Id` trùng lần gửi đầu; body giống từng byte lần gửi đầu (nguyên văn webhook LINE); `X-Lme-Signature` = S1.<br>- Mỗi kênh đúng 1 lần gửi lại (stub: 2 request / kênh).<br>- DB: 2 row `webhook_relay_queue` của 2 event `status=2` (DONE); không có `webhook_relay_error` mới. | | Lấp G2 · Q2 · Đánh giá spec: Spec ghi rõ — feature-spec §2.8.3 bước 3 + BR-47 (cùng `delivery_id`, body giữ nguyên byte, secret hiện tại); kênh LINE có `X-Lme-Signature` = secret riêng (Leader chốt 24/11) · nếu lần gửi **đầu** kênh LINE cũng thiếu `X-Lme-Signature` thì là lỗi có sẵn (code v1 chưa ký kênh 1), báo riêng, không tính cho #47420 · R thiếu `LARAVEL_APP_KEY`: hành vi chưa chốt → §8 #4 · staging/prd: F = server forward, R = server bật retry sau deploy, bỏ bước 1 và 7 · Evidence: header + body 4 request ở stub |
| TC-CONC001-01 | Job | CONC-001 | Webhook relay 「Webhook転送」 deploy job: Jar cũ tự chạy retry chồng với jar mới bật cờ retry | Abnormal | auto | dev, local, prd, staging | job, line-friend | Rolling deploy: server jar cũ (tự chạy retry theo cờ forward) đang gửi lại dở khi server jar mới bật cờ retry khởi động — mỗi delivery chỉ được gửi lại 1 lần | - Tiến trình A: jar bản cũ build từ `release-t11-2026` (@`b80993ec893e`) — bản này tự chạy job gửi lại khi bật cờ forward.<br>- Tiến trình B: jar mới build từ `ai_studio_implement_47420` (@`4d23d137d5eb`).<br>- A, B cùng DB, thư mục / cấu hình / log riêng, `SUB_NAME` khác nhau.<br>- Bot test `W47` bật kênh LINE 「LINE公式アカウントデータ転送」, URL nhận = stub ghi thời điểm + `X-Lme-Delivery-Id` từng request; stub đổi được: trả 500 / giữ kết nối 20 giây rồi trả 200.<br>- Bạn bè test システム表示名 `W47_F01` (gọi tắt F01) đã kết bạn bot W47.<br>- Không tiến trình job nào khác trên cùng DB. | 1. Cấu hình A theo Dữ liệu nhập, khởi động A.<br>2. Đọc log A: có dòng khởi động job gửi lại (bản cũ).<br>3. Đặt stub trả 500.<br>4. F01 gửi tin 「G3 deploy」 cho bot W47 (local/dev: chèn 1 bản ghi `callback_event` của bot W47, `status` 2, `status_sync` NULL).<br>5. Chờ stub nhận request đầu tiên (500).<br>6. Đặt stub: giữ kết nối 20 giây rồi trả 200.<br>7. Chờ tới khi stub nhận lần gửi lại do A gửi (đang bị giữ 20 giây).<br>8. Trong 20 giây đó, cấu hình B theo Dữ liệu nhập và khởi động B.<br>9. Đọc log khởi động B.<br>10. Chờ 2 phút, đếm request của event ở stub theo `X-Lme-Delivery-Id`. | A (jar cũ): `ENABLE_FORWARD_WEBHOOK_CALLBACK=1`, `ENABLE_FORWARD_WEBHOOK_LME=0`, không có dòng `ENABLE_RETRY_FORWARD_WEBHOOK`<br>B (jar mới): `ENABLE_FORWARD_WEBHOOK_CALLBACK=0`, `ENABLE_FORWARD_WEBHOOK_LME=0`, `ENABLE_RETRY_FORWARD_WEBHOOK=1` | - Stub nhận đúng 2 request cho event: lần gửi đầu (500) và đúng 1 lần gửi lại (200); không có lần gửi lại thứ 2 do B gửi.<br>- DB `webhook_relay_queue` của event: `status=2` (DONE); không có `webhook_relay_error` mới. | | Lấp G3 · Q3 · Đánh giá spec: quy tắc "đúng 1 server chạy retry" (lưu ý deploy Dev 08/12) + dev_impact "tính cả jar cũ tự bật theo forward"; job-spec §3.7: B khởi động chạy `resumeStuckRow` reset **mọi** row SENDING, kể cả row A đang gửi → khả năng cao Không đạt (gửi trùng) · Không đạt ⇒ không phải bug code #47420 mà thiếu bước trong lưu ý deploy ("dừng toàn bộ jar cũ trước khi khởi động server bật retry") → §8 #5, Leader quyết · RULE-08: prd = quan sát trong lần deploy thật, không dựng jar cũ trên prd — giữ 4 env, Leader quyết · Evidence: log stub theo delivery id + log A, B |
| TC-CONC001-02 | Job | CONC-001 | Webhook relay 「Webhook転送」 job forward: 2 server cùng bật forward kênh LINE | Abnormal | auto | dev, local, prd, staging | job, line-friend | 2 server cùng bật forward kênh LINE (chỉ server A bật retry): mỗi event chỉ được gửi lần đầu 1 lần, kể cả khi khởi động lại server B | - 2 tiến trình A, B cùng build từ nhánh `ai_studio_implement_47420` (@`4d23d137d5eb`), cùng DB, thư mục / cấu hình / log riêng, `SUB_NAME` khác nhau.<br>- Bot test `W47` bật kênh LINE 「LINE公式アカウントデータ転送」, URL nhận = stub luôn trả 200, ghi `X-Lme-Delivery-Id` + body từng request.<br>- Bạn bè test システム表示名 `W47_F01`, `W47_F02`, `W47_F03` (gọi tắt F01–F03) đã kết bạn bot W47.<br>- Không tiến trình job nào khác trên cùng DB. | 1. Cấu hình A, B theo Dữ liệu nhập.<br>2. Khởi động A rồi B.<br>3. Tạo 30 event kênh LINE trong 10 giây: F01–F03 mỗi người gửi 10 tin 「C2-<số thứ tự>」 (local/dev: chèn 30 bản ghi `callback_event` của bot W47 trong 1 lệnh, `status` 2, `status_sync` NULL).<br>4. Chờ 1 phút, đếm request ở stub theo nội dung tin.<br>5. Tạo thêm 30 event như bước 3, nội dung 「C2b-<số thứ tự>」.<br>6. Ngay sau bước 5, dừng B (kill -TERM) rồi khởi động lại B.<br>7. Chờ 2 phút, đếm request ở stub theo nội dung tin. | A: `ENABLE_FORWARD_WEBHOOK_CALLBACK=1`, `ENABLE_FORWARD_WEBHOOK_LME=0`, `ENABLE_RETRY_FORWARD_WEBHOOK=1`<br>B: `ENABLE_FORWARD_WEBHOOK_CALLBACK=1`, `ENABLE_FORWARD_WEBHOOK_LME=0`, `ENABLE_RETRY_FORWARD_WEBHOOK=0` | - Mỗi tin trong 60 tin tới stub đúng 1 lần (tổng 60 request, không tin nào có 2 request).<br>- DB `callback_event` của 60 event: `status_sync=2`.<br>- `webhook_relay_queue` không có row nào của 60 event. | | Lấp Q3 · Đánh giá spec: quy tắc CONC-001 (1 hành động chỉ xử lý 1 lần); job-spec §3.7: scanner kênh 1/2 không giành row nguyên tử, khởi động reset mọi RUNNING → 2 tiến trình cùng bật flag có thể gửi trùng (R-11) · chỉ cần chạy khi §8 #2 chốt prd có ≥ 2 server cùng bật 1 kênh forward (ví dụ trong ticket "chạy forward trên nhiều server") · Không đạt = lỗi có sẵn ở forward, không do #47420, nhưng chặn topology ticket nhắm tới · RULE-08: prd chạy trên topology thật sau deploy · Evidence: log stub đếm theo nội dung tin + DB |
| TC-JOB001-01 | Job | JOB-001 | Webhook relay 「Webhook転送」 job gửi lại: Xả backlog > 50 delivery khi bật lại server retry | Boundary | auto | dev, local, prd, staging | job, line-friend | Bật cờ retry sau thời gian không có server retry: backlog 60 delivery kênh LINE (vượt 50 delivery/lượt quét) được gửi lại hết, mỗi delivery đúng 1 lần | - Tiến trình job build từ nhánh `ai_studio_implement_47420` (@`4d23d137d5eb`); không tiến trình job nào khác trên cùng DB.<br>- Bot test `W47` bật kênh LINE 「LINE公式アカウントデータ転送」, URL nhận = stub ghi `X-Lme-Delivery-Id` + body từng request, đổi được 500 / 200.<br>- Bạn bè test システム表示名 `W47_F01`, `W47_F02`, `W47_F03` (gọi tắt F01–F03) đã kết bạn bot W47. | 1. Cấu hình job theo bộ 1, khởi động job.<br>2. Đặt stub trả 500.<br>3. Tạo 60 event kênh LINE: F01–F03 mỗi người gửi 20 tin 「J-<số thứ tự>」 (local/dev: chèn 60 bản ghi `callback_event` của bot W47, `status` 2, `status_sync` NULL).<br>4. Chờ stub nhận đủ 60 request đầu tiên.<br>5. Dừng job (kill -TERM).<br>6. Chờ 2 phút để cả 60 delivery quá hạn gửi lại.<br>7. Đếm `webhook_relay_queue` của 60 event theo `status`.<br>8. Đặt stub trả 200.<br>9. Cấu hình job theo bộ 2, khởi động job.<br>10. Chờ 3 phút, đếm request ở stub và `webhook_relay_queue` của 60 event theo `status`. | Bộ 1 (server chỉ forward): `ENABLE_FORWARD_WEBHOOK_CALLBACK=1`, `ENABLE_FORWARD_WEBHOOK_LME=0`, `ENABLE_RETRY_FORWARD_WEBHOOK=0`<br>Bộ 2 (server chỉ retry): `ENABLE_FORWARD_WEBHOOK_CALLBACK=0`, `ENABLE_FORWARD_WEBHOOK_LME=0`, `ENABLE_RETRY_FORWARD_WEBHOOK=1` | - Bước 7: 60 row `status=0` (WAITING), `attempt_count=1`.<br>- Bước 10: stub nhận đúng 60 lần gửi lại, 60 `X-Lme-Delivery-Id` khác nhau, không delivery nào nhận 2 lần gửi lại.<br>- Bước 10: 60 row `status=2` (DONE), 0 row `status=0` / `1`; không có `webhook_relay_error` mới.<br>- Tổng: event vào (60) = DONE (60) + FAILED (0) + còn chờ (0) — không event nào mất. | | Lấp Q4 · Biên: job retry quét tối đa 50 delivery/lượt (feature-spec §7.3 L1069) → 60 delivery phải xả qua ≥ 2 lượt · Đánh giá spec: Spec ghi rõ (LIMIT 50, nghỉ 1 giây khi queue > 50) + REQ-007 (backlog tồn khi không có server retry) · staging/prd: bỏ bước 1, 5, 9 (không restart server), dùng server forward + server retry sau deploy · Recover data sau TC ở local: xoá 60 row queue + 60 `callback_event` test · Evidence: đếm queue theo status trước/sau + log stub |
| TC-DATACACHE001-01 | Job | DATA-CACHE-001 | Webhook relay 「Webhook転送」 job gửi lại: Server chỉ bật retry nạp lại cấu hình bot mỗi 60 giây | Normal | auto | dev, local, prd, staging | job, web, line-friend | Server chỉ bật retry đang chạy vẫn nạp lại cấu hình 「Webhook転送」 sau 60 giây: đổi URL nhận thì lần gửi lại đi tới URL mới | - 2 tiến trình job cùng build từ nhánh `ai_studio_implement_47420` (@`4d23d137d5eb`), cùng DB, thư mục / cấu hình / log riêng: R (chỉ retry) và F (chỉ forward kênh LINE).<br>- Bot test `W47` bật kênh LINE 「LINE公式アカウントデータ転送」, URL nhận = stub A.<br>- Stub A luôn trả 200. Stub B: request đầu tiên trả 500, các request sau trả 200. Cả 2 stub ghi thời điểm + header + body từng request.<br>- Bạn bè test システム表示名 `W47_F01` (gọi tắt F01) đã kết bạn bot W47.<br>- Không tiến trình job nào khác trên cùng DB. | 1. Cấu hình R theo Dữ liệu nhập, khởi động R.<br>2. Đọc log R: có 「Config enable: ENABLE_RETRY_FORWARD_WEBHOOK」 và dòng nạp cấu hình webhook relay.<br>3. Mở màn 「Webhook転送」 của bot W47, tab kênh LINE, đổi URL nhận từ stub A sang stub B, bấm lưu.<br>4. Chờ 70 giây (quá chu kỳ nạp lại 60 giây của R).<br>5. Cấu hình F theo Dữ liệu nhập, khởi động F.<br>6. F01 gửi tin 「G1 reload」 cho bot W47 (local/dev: chèn 1 bản ghi `callback_event` của bot W47, `status` 2, `status_sync` NULL).<br>7. Chờ stub B nhận request đầu tiên (500).<br>8. Chờ 2 phút, xem log stub A và stub B.<br>9. Mở màn 「Webhook転送」 tab kênh LINE, bấm 「最新に更新」, xem card Lỗi chuyển tiếp 「転送エラー」. | R: `ENABLE_FORWARD_WEBHOOK_CALLBACK=0`, `ENABLE_FORWARD_WEBHOOK_LME=0`, `ENABLE_RETRY_FORWARD_WEBHOOK=1`<br>F: `ENABLE_FORWARD_WEBHOOK_CALLBACK=1`, `ENABLE_FORWARD_WEBHOOK_LME=0`, `ENABLE_RETRY_FORWARD_WEBHOOK=0` | - Stub B nhận đúng 2 request cho event: lần đầu (500, do F gửi) và lần gửi lại khoảng 1 phút sau (200, do R gửi) — R đã dùng URL mới dù khởi động lúc URL còn là stub A.<br>- 2 request có cùng `X-Lme-Delivery-Id`.<br>- Stub A không nhận request nào của event này.<br>- Card 「転送エラー」 tab kênh LINE không có dòng lỗi mới.<br>- DB `webhook_relay_queue` của event: `status=2` (DONE); không có `webhook_relay_error` mới. | | Lấp G1 · Q5 · Đánh giá spec: Spec ghi rõ — job-spec §3.6 (đổi kênh / URL / secret áp dụng ≤ 60 giây), feature-spec BR-47 (URL + secret lấy theo cấu hình hiện tại) · staging/prd: R = server bật retry, F = server forward sau deploy; bỏ bước 1, 5; bot QA + endpoint QA thay stub · Evidence: log stub A / B + log R + bản ghi queue |

---

## 8. Spec update needed

| # | Section spec | Nội dung cần update | Nguồn mâu thuẫn | Ai chốt |
|---|---|---|---|---|
| 1 | `spec-features/admin/webhook-relay/feature-spec.md` §0 dòng 5 · §1 bảng cấu hình job (L121) · §7.2 (L1054, L1057) · `job/job-spec.md` §1.3 (L71–72) · §3.1 (L319–324) | Thêm khoá `ENABLE_RETRY_FORWARD_WEBHOOK` (0/1, mặc định 0) điều khiển riêng job gửi lại; cache `WebhookRelaySettingManager` nạp khi `CALLBACK‖LME‖RETRY`; thứ tự cache → retry → forward; log `Config enable: ENABLE_RETRY_FORWARD_WEBHOOK - thread N` + dòng nhắc khi forward bật mà retry tắt; `resumeStuckRow` của queue chỉ chạy ở server bật retry | C1 + C2 `CONF-SPEC` ở §4 | `Dev` |
| 2 | `job/job-spec.md` §3.7 (L266–268) · feature-spec #20 / R-11 | Chốt topology prd: mỗi kênh forward được bật trên **1** hay **nhiều** server? Spec ghi "đã chốt chạy 1 instance"; ticket ghi ví dụ "chạy forward trên nhiều server". Nếu nhiều server → rủi ro gửi trùng lần đầu (scanner không giành row nguyên tử) cần ticket riêng | C3 `CONF-SPEC` ở §4 | `Dev` + `Leader` |
| 3 | `feature-spec.md` §1 bảng cấu hình job | Giá trị `ENABLE_RETRY_FORWARD_WEBHOOK` ngoài miền 0/1 (rỗng, `2`, `-1`, `true`, có khoảng trắng): code `Integer.parseInt(...) > 0` (Studio) → `2` = bật, chuỗi không phải số có thể ném lỗi lúc khởi động. Cần chốt expected (bỏ qua về 0 / dừng khởi động / bật) trước khi viết TC Boundary | Q6 §2 | `Dev` / `Leader` |
| 4 | `job/job-spec.md` §3.4 (L236) · bảng lỗi (L612) | Server chỉ bật retry thiếu `LARAVEL_APP_KEY`: cảnh báo Chatwork 「Kênh 2 forward không có chữ ký!」 hiện chỉ chạy trong `HandleForwardLmeEventManager.startTask()` → server retry-only gửi lại kênh LME không chữ ký mà không cảnh báo. Chốt: thêm cảnh báo cho retry, hoặc ghi "server retry bắt buộc có `LARAVEL_APP_KEY`" vào lưu ý deploy | G2 §1 | `Dev` |
| 5 | Lưu ý deploy #47420 (handoff 08/12) | Ghi rõ thứ tự deploy khi còn jar cũ (tự chạy retry theo cờ forward): dừng / thay toàn bộ jar cũ trước khi khởi động server bật `ENABLE_RETRY_FORWARD_WEBHOOK=1`, để không có 2 tiến trình retry cùng lúc | G3 §1 | `Dev` |
