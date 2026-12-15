# 03 — Đánh giá ảnh hưởng từ Dev

> ⚠️ Redmine #47420 **không có section "Đánh giá ảnh hưởng"** theo format chuẩn (4 mục 1./2./3./4.1/4.2/4.3) trong phần Description. Nội dung dưới đây được **ghép từ 2 journal Dev Studio** (#163453 "Hướng sửa" D-1→D-4 + #163506 "Dev handoff" — tóm tắt thay đổi / file sửa / đánh giá rủi ro / điểm cần test), vì ticket là **Improve nội bộ (job/config)**, không phải bug có Dev tự điền đúng khung Section B trong description.
> Diff code thật **KHÔNG lấy được** từ MCP LME TEST STUDIO (`task_get_context` → `spec_delta.diffAvailable=false`, lý do: "git diff không chạy được: không tìm thấy ref origin/release-t11-2026") → coverage chiều "diff code" ở report BƯỚC 2 sẽ dựa vào `dev_impact` tường thuật của Studio (suy từ requirements/spec, không phải diff thật) + nội dung journal Dev, không phải diff thật.

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | Thanh Duy Nguyen (assignee Redmine) / Dev Studio |
| Commit / Pull Request | `<chưa có link PR>` — branch `ai_studio_implement_47420` (gốc `release-t11-2026` @`b80993ec893e`, commit `4d23d137d5eb993120a6484f345958597a824169`) |
| Branch | `ai_studio_implement_47420` |
| Ngày submit đánh giá | 2026-12-08 (journal #163506, 09:18) |
| Auto-filled | 2026-12-09 by `/new-task` (nguồn: journal Redmine #163453 + #163506, KHÔNG phải Section B chuẩn) |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — đọc lại 2 journal Dev Studio ở `01-bug-task.md` và xác nhận nội dung ghép dưới đây đủ 4 mục, không sót impact.

---

## 1. Nguyên nhân

Không phải "nguyên nhân bug" — đây là **cải tiến vận hành**. Hiện trạng trước fix (từ Description #47420):
- `retryWebhookRelayManager` khởi động khi `ENABLE_FORWARD_WEBHOOK_CALLBACK || ENABLE_FORWARD_WEBHOOK_LME` (`AppMain.java:325-330`). Cấu hình riêng duy nhất của job này là `NUMBER_THREAD_RETRY_FORWARD_WEBHOOK` — **không có cờ bật/tắt riêng**.
- Hệ quả: không chạy được kênh forward trên nhiều server mà chỉ 1 server chạy retry (muốn tách vai trò theo server thì không làm được).
- Job retry quét toàn bộ `webhook_relay_queue`, không lọc theo kênh. Khi khởi động, `resumeStuckRow()` reset **toàn bộ** row `SENDING → WAITING` → nếu nhiều server cùng chạy retry, 1 server restart sẽ reset row server khác đang gửi → **gửi trùng**. (Ticket này **không sửa** `resumeStuckRow`, Dev ghi rõ đây là giả định/ngoài phạm vi.)

## 2. Cách fix

Từ journal #163453 (D-1→D-3) + #163506 (Nội dung thay đổi):
- **D-1 — `ConfigFile.java`**: thêm field, parse giá trị và dòng log khởi động cho cờ mới `ENABLE_RETRY_FORWARD_WEBHOOK` (0/1, default = 0; code parse số >0 thành `true` — theo `dev_impact` Studio). Sửa comment liên quan ticket cũ `#40475`.
- **D-2 — `AppMain.java`**: job `retryWebhookRelayManager` chỉ `start` khi `ENABLE_RETRY_FORWARD_WEBHOOK=1` (cờ riêng, tách khỏi 2 cờ forward). Cache `WebhookRelaySettingManager` vẫn được nạp khi **bất kỳ cờ nào trong 3 cờ** (`CALLBACK || LME || RETRY`) bật — vì job retry cần cache này, không có thì đứng chờ mãi. Khi forward bật mà retry tắt → chỉ ghi 1 dòng log nhắc (không báo Chatwork — coi là cấu hình hợp lệ khi chạy nhiều server). Log khởi động đổi thành `'Config enable: ENABLE_RETRY_FORWARD_WEBHOOK - thread N'`.
- **D-3 — `config.properties` mẫu**: chèn đúng 1 dòng `ENABLE_RETRY_FORWARD_WEBHOOK=0` kèm comment, **không đổi dòng khác**.
- **Không sửa**: `resumeStuckRow`, SQL/reset/claim/worker/payload/schema (theo `dev_impact` Studio: "Không đổi SQL/reset/claim/worker/payload/schema").

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | `ConfigFile.java` | Thêm field + parse + log cho `ENABLE_RETRY_FORWARD_WEBHOOK` | Đọc cờ mới từ `config.properties` |
| 2 | `AppMain.java` (startup block, dòng ~325-330 cũ) | Tách điều kiện start `retryWebhookRelayManager` khỏi 2 cờ forward; đổi điều kiện init cache `WebhookRelaySettingManager` thành `CALLBACK\|\|LME\|\|RETRY` | Job retry cần cache riêng dù không bật forward |
| 3 | `AppMain.java` (shutdown) | `requestStop()`/`isStopped()` của `retryWebhookRelayManager` vẫn được gọi dù job chưa `start` | Dev tự ghi "runtime chưa verify" (D-4) — tránh treo shutdown |
| 4 | `config.properties` (mẫu) | Thêm dòng `ENABLE_RETRY_FORWARD_WEBHOOK=0` + comment | Key mới cần có trong file mẫu để deploy không thiếu |

**D-4 Verify (Dev tự làm)**: `compileJava`, grep key ở 3 file, diff chỉ đúng 3 file. **Dev ghi rõ: chưa verify runtime** (do build `java-job` thiếu dependency `com.squareup.retrofit2:converter-jackson` cho `RequestHelper.java` — lỗi có sẵn ở base `release-t11-2026`, không do fix này).

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | Điều kiện start `retryWebhookRelayManager` | `AppMain.java` | Direct | Từ `CALLBACK\|\|LME` → cờ riêng `ENABLE_RETRY_FORWARD_WEBHOOK` |
| F2 | Điều kiện init cache `WebhookRelaySettingManager` | `AppMain.java` | Direct | Mở rộng thành `CALLBACK\|\|LME\|\|RETRY` |
| F3 | Thứ tự khởi động AppMain (cache → retry → forward CALLBACK/LME) | `AppMain.java` | Direct | Dev ghi cần giữ đúng thứ tự, liên quan khối init `#40475` |
| F4 | `requestStop()` / `isStopped()` của `retryWebhookRelayManager` (shutdown) | `AppMain.java` | Indirect | Gọi dù job chưa start — Dev ghi "runtime chưa verify" |
| F5 | Parse + log config mới | `ConfigFile.java` | Direct | Field/parse/log cho `ENABLE_RETRY_FORWARD_WEBHOOK` |
| F6 | 2 kênh forward `ENABLE_FORWARD_WEBHOOK_CALLBACK` / `ENABLE_FORWARD_WEBHOOK_LME` (gửi lần đầu) | `AppMain.java` | Indirect | Không đổi code forward, nhưng không còn kéo theo retry tự động — hành vi runtime đổi |
| F7 | `resumeStuckRow()` (reset `SENDING→WAITING` khi khởi động) | (job retry) | Indirect | KHÔNG sửa trong ticket này, nhưng giờ chỉ chạy ở server bật cờ retry — thay đổi *khi nào* nó chạy, không đổi *cách* nó chạy |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | `config.properties` (key `ENABLE_RETRY_FORWARD_WEBHOOK`) | CREATE (key mới, default `0`) | File mẫu; **mỗi server deploy thật phải tự thêm dòng này** (file mẫu không tự nhân bản ra server) |
| D2 | `webhook_relay_queue` (bảng DB) | Không đổi schema/SQL | Theo `dev_impact` Studio — nhưng **khi nào** row được xử lý lại (gửi lại / reset `SENDING→WAITING`) phụ thuộc server nào bật cờ retry → rủi ro vận hành (backlog / gửi trùng), không phải rủi ro code |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | Job retry webhook relay (`HandleRetryWebhookRelayManager`) — gửi lại row lỗi trong `webhook_relay_queue` | F1, F2, F7, D1, D2 | High — default `0` tắt retry im lặng nếu quên set `=1` khi deploy → backlog tồn đọng, không báo lỗi |
| T2 | Forward webhook 2 kênh (Kênh 1 LINE / Kênh 2 LME — gửi lần đầu) | F3, F6 | Medium — code gửi lần đầu không đổi, nhưng không còn tự kéo theo retry → event lỗi lần đầu có thể không được gửi lại nếu server đó không bật cờ retry |
| T3 | Khởi động / dừng job `linect-service` (AppMain) | F3, F4 | Medium — thứ tự init cache/retry/forward đổi; shutdown gọi `requestStop` cho job chưa start — Dev tự ghi "chưa verify runtime" |
| T4 | Vận hành multi-server (deploy nhiều server job cùng feature webhook relay) | D1, F1, F7 | High — rủi ro vận hành: 0 server bật cờ → backlog; ≥2 server bật cờ → vẫn gửi trùng (chưa fix `resumeStuckRow`, nằm ngoài phạm vi ticket — Dev tự nêu) |

---

## Ghi chú thêm — dev_impact & requirements từ MCP LME TEST STUDIO (task #684)

> Bổ sung tham khảo (KHÔNG thay thế mục 1-4 trên, vì `diffAvailable=false` — Studio tự suy từ spec/requirements, không phải diff code thật):

**`dev_impact` (Studio, task_get_context):**
- Nạp `ENABLE_RETRY_FORWARD_WEBHOOK` default 0; miền yêu cầu là 0/1, code parse số >0 thành `true`.
- Startup retry phụ thuộc cờ riêng; cache setting init khi `CALLBACK || LME || RETRY`; thứ tự cache → retry → hai forward manager.
- Forward-only vẫn gửi lần đầu nhưng không start retry/`resumeStuckRow`; row gửi lỗi lần đầu nằm WAITING chờ retry server khác.
- Retry-only cần cache ready và setting bot bật kênh tương ứng; cờ forward của process khác với trạng thái kênh của bot.
- Shutdown vẫn gọi `requestStop`/`isStopped` cho retry dù chưa start; `StoppableTask` có nhánh IDE → STOPPED, runtime chưa verify.
- Deploy phải duy trì đúng một retry instance, tính cả jar cũ tự bật theo forward; zero instance gây backlog, nhiều instance còn nguy cơ reset SENDING và gửi trùng.
- Không đổi SQL/reset/claim/worker/payload/schema. Candidate regression: backlog hai kênh, retry thành công/thất bại cuối, số thread và output receiver.

**8 requirements Studio đã rút ra** (REQ-001 → REQ-008, risk High/Medium/Low) — dùng làm trục đối chiếu coverage ở BƯỚC 2 của `/review-tc`, xem chi tiết khi review.

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót)
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
