# 03 — Đánh giá ảnh hưởng từ Dev

> Auto-fill từ Redmine #46511 (Section "Đánh giá ảnh hưởng" nằm trong các Journal "Dev Studio / Dev handoff", không phải trong Description) qua `/new-task`.
> ⚠️ Có **2 lần handoff** (Journal #157268 → #157270) — lần 2 (#157270) sửa thêm 2 bug Test Studio tự detect (**#6455**, **#6456**) phát sinh từ chính fix lần 1. Nội dung dưới đây đã **hợp nhất cả 2 lần**, ưu tiên bản mới nhất (#157270).

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | Thanh Duy Nguyen (assignee Redmine) — nội dung đánh giá do "Dev Studio" (AI) viết qua 2 lần handoff |
| Commit / Pull Request | `linect-service@bf41e98f8571f8431b027fc57187d2188096879e` (handoff 1) → `linect-service@b59387cced8054f83c22bcf0ed2c06d4e7fc52e2` (handoff 2, bản cuối) |
| Branch | `ai_studio_fixbug_46511` (gốc `release-t09-2026` @ `64df8e4507b5`) |
| Ngày submit đánh giá | 2026-11-22 (Journal #157270, bản mới nhất) |
| Auto-filled | 2026-11-22 by /new-task |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — chỉ tick khi đã đọc lại Section "Đánh giá ảnh hưởng" từ Redmine và xác nhận đầy đủ 4 mục (nguyên nhân, cách fix, caller đã check, mục 4.1/4.2/4.3 không sót impact).

---

## 1. Nguyên nhân

**Root cause gốc (ticket #46511):** Khi gọi LINE push (`ILineService.pushMessage`), job không gửi header `X-Line-Retry-Key`. Từ 18/11/2026, kết nối HTTP/2 tới LINE bị đóng sau khi body đã gửi (`stream was reset: CANCEL`). Job coi đó là lỗi và gửi lại (OkHttp tự retry và vòng retry trong `LineModel.sendPushMessageV2`). Không có key nên LINE thực thi lại request: user nhận tin trùng, còn Elme chỉ lưu 1 tin. Ngoài ra, khi đã có key, response 409 của LINE (nghĩa là "đã nhận, đừng gửi lại") sẽ bị `SentMessageHelper.callSent` tính sai là lỗi vì `message` khác rỗng → ghi nhầm vào `message_error` (`SentMessageHelper.java:504`).

**Bug phát sinh #6455 (Test Studio tự detect, phát hiện trong khi test fix lần 1):** Khi một chunk sau bị 429 (rate limit), `SentMessageHelper.callSentPushMessage` đưa cả request vào hàng đợi, và lần chạy lại gửi lại **từ chunk đầu**. Chunk đầu đã gửi thành công bằng **reply** (reply không có retry key), nên lần chạy lại gặp `'Invalid reply token'` và chuyển sang push với key **chưa từng dùng** → LINE giao lại tin (trùng).

**Bug phát sinh #6456 (Test Studio tự detect):** Log `'success after retry'` chỉ chạy khi retry xảy ra **bên trong một lần gọi** `sendPushMessageV2`. Retry sau refresh token và retry qua hàng đợi đều gọi lại **từ đầu** nên không được log, và 2 dòng log của các nhánh này không in retry key → thiếu dữ liệu để trace khi làm việc với LINE support.

## 2. Cách fix

(Bản cuối — Journal #157270, áp dụng cho: broadcast, kịch bản, sending schedule, event, action, **postback**, reply chuyển sang push)

- Mỗi request push mang header `X-Line-Retry-Key` (UUID), **mỗi nhóm ≤5 tin một key**. Key giữ nguyên khi retry trong job, sau refresh token và **sau hàng đợi rate limit**.
- LINE trả **409** (retry key đã được nhận) → coi là gửi thành công, lưu `quoteToken`/line message id từ `sentMessages`, không ghi `message_error`.
- 409 **thiếu** `sentMessages` → vẫn coi thành công (không có quoteToken), ghi log error + báo Chatwork room LOW (chống lặp 60 giây theo bot).
- **Fix bug #6455** — Request chạy lại sau rate limit: nhóm tin LINE **đã nhận ở lượt trước** (bằng reply hoặc push) **không gửi lại**, vẫn tính thành công và giữ `quoteToken`/capture của lượt trước. Nhóm lỗi thật vẫn gửi lại như cũ.
- **Fix bug #6456** — Log: mọi dòng lỗi/retry của push có `retryKey`. 409 log `x-line-request-id` + `x-line-accepted-request-id`. Thành công sau retry (trong vòng, sau refresh token, **sau hàng đợi**) log `x-line-request-id` kèm key. Dòng `'Retry after refresh token'`, `'#retryPushRequestToQueue->add'`, `'#checkError'` có in key. Gửi thường thành công ngay lần đầu không log thêm.

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | `RequestSentTemplateToUser.java` | +21 dòng — build/giữ retry key theo chunk khi tạo request gửi (broadcast/scenario/schedule/event/action/postback) | Entry point tạo request push, phải gắn key trước khi gọi `ILineService` |
| 2 | `SentMessageHelper.java` | +30/-11 dòng — xử lý 409 thành công, bỏ qua (skip) nhóm đã nhận khi retry từ hàng đợi, ghi log | Nơi quyết định trạng thái gửi + ghi `message_error` + `message_line_capture` |
| 3 | `ILineService.java` (interface) | +3/-0 dòng — thêm tham số/header `X-Line-Retry-Key` cho `pushMessage` | Interface gọi LINE API, caller khác (nếu có) phải truyền key |
| 4 | `MessageResponse.java` | +5 dòng — thêm field đọc `x-line-request-id`, `x-line-accepted-request-id`, `sentMessages` | Model response LINE, cần để code nhánh 409 + log đọc được |
| 5 | `LineModel.java` | +34/-6 dòng — `sendPushMessageV2` giữ cùng key qua mọi vòng retry (lỗi kết nối, rate limit, refresh token, hàng đợi) | Nơi thực thi vòng retry — là function Dev xác nhận caller duy nhất cần sửa để key không đổi giữa các lần gọi lại |

→ Dev xác nhận đã kiểm **mọi luồng gửi tin qua `SentMessageHelper`**: broadcast, scenario, sending schedule, delay, event, action, postback, resend `message_error`; nhánh reply thường **không đổi** hành vi, chỉ nhánh reply token sai mới chuyển sang push có key.

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | `ILineService.pushMessage` (interface) | `models/base/apiservice/ILineService.java` | Direct | Thêm tham số/header `X-Line-Retry-Key` |
| F2 | `LineModel.sendPushMessageV2` + mọi vòng retry (lỗi kết nối, rate limit, refresh token, hàng đợi) | `models/line/LineModel.java` | Direct | Giữ nguyên key qua mọi vòng retry; fix #6455 (bỏ qua nhóm đã nhận khi chạy lại từ hàng đợi) |
| F3 | `SentMessageHelper.callSent` / `callSentPushMessage` / `checkError` | `helper/SentMessageHelper.java` | Direct | Xử lý 409 → thành công; skip chunk đã gửi khi retry; log retryKey (fix #6456) |
| F4 | `RequestSentTemplateToUser` (build request gửi) | `helper/RequestSentTemplateToUser.java` | Direct | Gắn/giữ retry key theo chunk cho broadcast/scenario/schedule/event/action/postback |
| F5 | `MessageResponse` (model response LINE) | `models/base/apiservice/MessageResponse.java` | Direct | Thêm field đọc header + `sentMessages` |
| F6 | Nhánh Reply → Push (khi reply token sai) | `LineModel.java` / `SentMessageHelper.java` | Indirect | Hệ quả của F1–F4: dùng retry key khi chuyển sang push; reply thường không đổi |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | `messages_v2s` (trạng thái gửi, `quoteToken`/line message id) | UPDATE (hành vi ghi — không đổi schema, không migration) | 409 có `sentMessages` giờ vẫn ghi được quoteToken; nhóm bị skip khi retry giữ nguyên capture của lượt trước |
| D2 | `message_error` | UPDATE | 409 có `sentMessages` **không còn** ghi lỗi sai; 409 **thiếu** `sentMessages` vẫn ghi log error |
| D3 | `message_line_capture` | UPDATE | Fix #6455 — không còn phát sinh dòng trùng khi nhóm đã nhận ở lượt trước bị gửi lại |
| D4 | `free_send_count` (bot free plan) | UPDATE (hành vi tính, không đổi schema) | Tin nhận 409 hoặc nhóm bị skip khi retry vẫn tính là đã gửi → **không hoàn** slot free |

→ Dev xác nhận: **Migration / thay đổi dữ liệu: không có** (đã kiểm diff). Không đổi DB schema hay cấu hình.

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | Gửi tin qua push: **Broadcast, Kịch bản (scenario), Sending schedule, Event, Action, Postback** — tới friend LINE | F1, F2, F3, F4, D1, D2, D3 | **High** — mục tiêu chính của fix (chống gửi trùng tin tới khách hàng cuối); mọi lối retry (lỗi kết nối, 429, 401 refresh token, hàng đợi) phải được test |
| T2 | Reply chuyển sang push (khi reply token sai) | F2, F6 | Medium — reply thường phải giữ nguyên hành vi (không đổi), chỉ nhánh lỗi token mới chạm code mới |
| T3 | Đếm số dư slot miễn phí bot (free plan — `free_send_count`) | D4 | Medium — tin nhận 409/bị skip không hoàn slot, ảnh hưởng số liệu hiển thị cho khách |
| T4 | Chatwork room LOW (cảnh báo nội bộ, giám sát vận hành) | F3, D2 | Low — thêm loại cảnh báo mới (`'409 without sentMessages'`, `'skip accepted chunk'`), không ảnh hưởng end-user |
| T5 | ⚠️ **Ngoài phạm vi task** — Module callback (`release-callback-*`) cũng push LINE không có `X-Line-Retry-Key` | Dev note (chưa fix) | Risk tiềm ẩn — cùng lỗ hổng gửi trùng nhưng **chưa áp dụng fix**; Leader cân nhắc mở ticket riêng, không đẻ TC trong task này |

---

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót)
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
