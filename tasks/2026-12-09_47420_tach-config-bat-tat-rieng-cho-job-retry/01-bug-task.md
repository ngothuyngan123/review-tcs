# 01 — Bug Task từ khách hàng

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#47420 — [JOB] Tách config bật/tắt riêng cho job retry webhook relay (HandleRetryWebhookRelayManager)` |
| Module / Màn hình | Job nền `linect-service` — `HandleRetryWebhookRelayManager` (job retry webhook relay), config `config.properties`, `AppMain.java`, `ConfigFile.java` |

## Mô tả bug (bản dịch tiếng Việt)

> Đây là ticket **Improve nội bộ** (không phải bug khách hàng báo), nên không có "Tái hiện bug" theo nghĩa khách gặp lỗi — mô tả dưới đây là nguyên văn "Hiện trạng" + "Yêu cầu" dịch sát từ Redmine.

**Hiện trạng**
- `retryWebhookRelayManager` đang khởi động khi `ENABLE_FORWARD_WEBHOOK_CALLBACK || ENABLE_FORWARD_WEBHOOK_LME` (AppMain.java:325-330). Cấu hình duy nhất của riêng job này là `NUMBER_THREAD_RETRY_FORWARD_WEBHOOK`.
- Cách làm này khiến không tắt/bật được job retry tách khỏi 2 kênh forward. Ví dụ: không chạy được kênh forward trên nhiều server mà chỉ cho 1 server chạy retry.
- Job retry quét toàn bộ `webhook_relay_queue`, không lọc theo kênh. Khi khởi động, `resumeStuckRow()` reset **toàn bộ** row `SENDING → WAITING`. Nếu nhiều server cùng chạy retry thì 1 server restart sẽ reset cả row server khác đang gửi, dẫn tới **gửi trùng**.

**Yêu cầu**
1. Thêm config mới `ENABLE_RETRY_FORWARD_WEBHOOK` (0/1) (default = 0)
2. Thêm key mới vào `config.properties` mẫu và ghi chú deploy.

## Steps to reproduce

<!-- Không có — ticket improve nội bộ, không phải bug tái hiện từ hành vi hiện tại. -->

1.
2.
3.

## Expected result

<!-- Xem "Yêu cầu" ở trên: thêm cờ ENABLE_RETRY_FORWARD_WEBHOOK (0/1, default 0) điều khiển riêng job retry; config.properties mẫu có key mới + comment. -->

-

## Actual result

<!-- Hành vi hiện tại (trước fix): job retry tự chạy theo 2 cờ forward CALLBACK/LME, không có cờ riêng; resumeStuckRow() reset toàn bộ webhook_relay_queue khi khởi động, có rủi ro gửi trùng khi chạy nhiều server. -->

-

## Ảnh / video / log đính kèm

- [ ] Có screenshot
- [ ] Có video
- [ ] Có log / request-response

<!-- Attachments (0) — Redmine #47420 không có file đính kèm. -->

## Ghi chú thêm của Leader

- Đây là **job nền** (`linect-service`, không phải web admin) — môi trường test chủ yếu `local`/`dev`/`staging`, verify `prd` cần config đúng 1 server (xem cảnh báo deploy ở mục dưới).
- ⚠️ **Rủi ro chính khi deploy** (Dev tự nêu): default `ENABLE_RETRY_FORWARD_WEBHOOK=0` → server đang chạy retry nhờ cờ forward cũ sẽ **tắt retry mà không báo lỗi**. Phải set `=1` ở **đúng 1 server**, nếu không row trong `webhook_relay_queue` nằm lại không ai gửi lại (backlog). Bật `=1` ở ≥ 2 server thì vẫn còn nguy cơ gửi trùng như hiện nay (chưa fix `resumeStuckRow`/claim theo server — nằm ngoài phạm vi ticket này).
- Build repo `java-job` hiện thiếu dependency `com.squareup.retrofit2:converter-jackson` cho `RequestHelper.java` (lỗi có sẵn ở base `release-t11-2026`, không phải do fix này gây ra) — Dev ghi chưa verify runtime đầy đủ vì lỗi build này.
- Liên quan ticket cũ `#40475` (khối init `AppMain` theo các cờ forward) — Dev có sửa comment nhắc key thiếu của `#40475`, không bổ sung key đó.
- Automation Studio đã dừng chờ người (`blockedReason`) — giao tester trên Redmine, không chờ automation đạt thêm.

## Dữ liệu định danh ca lỗi

<!-- Không có ca lỗi cụ thể (bot_id / friend / thời điểm) — ticket improve nội bộ ở tầng job/config, không gắn với 1 case khách hàng. Bỏ qua bảng theo quy tắc "bỏ section nếu không có ca lỗi cụ thể". -->

## Journal / note từ Redmine (nguyên văn)

**Journal #163453 — Dev Studio — 2026-12-07:**
```
Dev Studio · Nội dung thực hiện

**Bản nháp hiện tại** (tab Thiết kế) đã sẵn sàng để thực thi.

- **Yêu cầu:** thêm cờ mới `ENABLE_RETRY_FORWARD_WEBHOOK` (giá trị 0/1, mặc định 0) để bật/tắt job retry webhook relay riêng. Hiện job này tự chạy theo 2 cờ forward.
- **Cách làm:**
  - `ConfigFile`: thêm field, đọc giá trị và dòng log khởi động cho cờ mới.
  - `AppMain`: job retry chỉ start khi `ENABLE_RETRY_FORWARD_WEBHOOK=1`. Cache `WebhookRelaySettingManager` vẫn được nạp khi bất kỳ cờ nào trong 3 cờ bật, vì job retry cần cache này, không có nó thì job đứng chờ mãi. Khi forward bật mà retry tắt, chỉ ghi 1 dòng log nhắc, không báo Chatwork (đây là cấu hình hợp lệ khi chạy nhiều server).
  - `config.properties` mẫu: chèn đúng 1 dòng key `=0` kèm comment.
- **Rủi ro chính khi deploy:** mặc định 0 nên server đang chạy retry nhờ cờ forward sẽ tắt retry mà không báo lỗi. Phải set `=1` ở đúng 1 server, nếu không các row trong `webhook_relay_queue` nằm lại không ai gửi lại. Nếu bật ở từ 2 server trở lên thì vẫn có thể gửi trùng như hiện nay.
- **Giả định:**
  - Không sửa `resumeStuckRow`, ticket không yêu cầu; việc chống gửi trùng dựa vào vận hành (chỉ 1 server bật cờ).
  - Không bổ sung các key #40475 đang thiếu trong file mẫu.
  - Ghi chú deploy nằm trong thiết kế và note bàn giao, không commit thành file trong repo.
- **Tự trả lời:**
  - Có được sửa `config.properties` (file có credential) không → Được, chỉ chèn dòng, không in hay đổi dòng khác (nguồn: ticket #47420 yêu cầu rõ; CLAUDE.md của repo chỉ cấm commit tha[...]

Hướng sửa:
- D-1 ConfigFile: thêm field/parse/log ENABLE_RETRY_FORWARD_WEBHOOK (default 0), sửa comment #40475
- D-2 AppMain: start retryWebhookRelayManager theo cờ riêng; init WebhookRelaySettingManager khi CALLBACK||LME||RETRY; log nhắc khi forward bật mà retry tắt
- D-3 config.properties mẫu: chèn dòng ENABLE_RETRY_FORWARD_WEBHOOK=0 kèm comment, không đổi dòng khác
- D-4 Verify: compileJava, grep key ở 3 file, diff chỉ 3 file; ghi chưa verify runtime
```

**Journal #163506 — Dev Studio — 2026-12-08:**
```
Dev handoff — 08/12 09:18 · nhánh ai_studio_implement_47420

Tóm tắt:
Job retry webhook relay (HandleRetryWebhookRelayManager) giờ bật/tắt bằng cờ riêng ENABLE_RETRY_FORWARD_WEBHOOK (mặc định 0), không còn tự chạy theo cờ forward CALLBACK/LME. Khi test cần chú ý: server chỉ bật forward sẽ không gửi lại row RETRY; phải có đúng 1 server bật cờ retry.

Nội dung thay đổi:
- Job (linect-service): thêm cấu hình ENABLE_RETRY_FORWARD_WEBHOOK (0/1, mặc định 0) điều khiển riêng job retry webhook relay; log khởi động đổi thành 'Config enable: ENABLE_RETRY_FORWARD_WEBHOOK - thread N'.
- Job: cache setting webhook relay được nạp cả khi server chỉ bật cờ retry (không bật forward).
- Job: khi bật forward mà tắt retry, log info nhắc row RETRY chỉ được gửi lại nếu server khác bật cờ.
- config.properties mẫu: thêm key ENABLE_RETRY_FORWARD_WEBHOOK=0 kèm comment.

File đã sửa (java-job):
  config.properties                      |  2 ++
  src/main/java/sns/line/AppMain.java    | 12 +++++++++---
  src/main/java/sns/line/ConfigFile.java | 11 +++++++----
  3 files changed, 18 insertions(+), 7 deletions(-)

Đánh giá ảnh hưởng — Rủi ro trung bình: Code thay đổi nhỏ, nhưng default 0 làm tắt retry trên server hiện tại nếu quên thêm cờ khi deploy, khiến row RETRY tồn đọng.
- Khởi động AppMain khối #40475: thứ tự init cache setting → retry → forward CALLBACK/LME; kiểm 2 kênh forward vẫn chạy bình thường.
- Shutdown AppMain (requestStop/isStopped của retryWebhookRelayManager) khi retry không start.
- Bảng webhook_relay_queue: row WAITING/SENDING chỉ được xử lý lại ở server bật cờ retry.
- Cấu hình các server job đang chạy forward: cần cập nhật config khi deploy.

Migration / thay đổi dữ liệu:
- [Config · Khi deploy] Thêm ENABLE_RETRY_FORWARD_WEBHOOK=1 vào config.properties của đúng 1 server job: Trên 1 server job được chọn: thêm dòng ENABLE_RETRY_FORWARD_WEBHOOK=1 vào config.properties, rồi restart job khi lên jar mới. Server khác: không thêm hoặc để =0.

Lưu ý khi deploy:
- Trước/khi deploy jar mới: thêm ENABLE_RETRY_FORWARD_WEBHOOK=1 vào config.properties của ĐÚNG 1 server job (thường là server đang bật forward); các server khác để 0 hoặc không khai báo.
- Không bật =1 trên nhiều server: resumeStuckRow reset toàn bảng sẽ gây gửi trùng.

Việc cần người làm thêm (ngoài phạm vi task):
- Deploy: thêm ENABLE_RETRY_FORWARD_WEBHOOK=1 vào config.properties của đúng 1 server job (server đang chạy forward webhook) trước khi lên jar mới; các server khác để 0. Thiếu bước này retry webhook relay sẽ dừng im lặng.
- Sau deploy theo dõi số row WAITING trong webhook_relay_queue để chắc retry vẫn chạy.
- Cải tiến riêng (nếu muốn chạy retry trên nhiều server): resumeStuckRow/claim row theo server để tránh reset row của server khác.
- Build repo java-job đang thiếu dependency com.squareup.retrofit2:converter-jackson cho RequestHelper.java (lỗi có sẵn ở base release-t11-2026) — cần đội phụ trách bổ sung build.gradle hoặc libs/.
- Nếu cần chạy retry an toàn trên nhiều server: mở ticket riêng sửa resumeStuckRow/claim row theo server.

Điểm cần test:
- Không khai báo key hoặc =0, forward bật: log không có 'Config enable: ENABLE_RETRY_FORWARD_WEBHOOK' và '#startTask START' của HandleRetryWebhookRelayManager; forward vẫn chạy, row lỗi lần 1 nằm WAITING trong webhook_relay_queue.
- ENABLE_RETRY_FORWARD_WEBHOOK=1, hai cờ forward tắt: cache setting được init, job retry chạy và gửi lại row WAITING tới hạn.
- ENABLE_RETRY_FORWARD_WEBHOOK=1 cùng cờ forward bật: hành vi như trước ticket.
- Cả 3 cờ tắt: không init cache setting, không job webhook nào chạy.
- Dừng/restart app khi retry tắt: shutdown không treo chờ retryWebhookRelayManager.
- NUMBER_THREAD_RETRY_FORWARD_WEBHOOK vẫn quyết định số thread khi retry bật.
- config.properties mẫu có key ENABLE_RETRY_FORWARD_WEBHOOK=0.

Branch: ai_studio_implement_47420
- linect-service: ai_studio_implement_47420 (nhánh gốc release-t11-2026 @b80993ec893e, commit 4d23d137d5eb993120a6484f345958597a824169)
```

**Journal #163532 — Dev Studio — 2026-12-08:**
```
Automation Test Studio dừng chờ người (automation bị chặn, cần người — task Test Studio đang bị chặn): giao tester trên Redmine, không chờ automation đạt. Lần bàn giao 08/12 09:18 @4d23d137d5eb chuyển sang chờ test.
```
