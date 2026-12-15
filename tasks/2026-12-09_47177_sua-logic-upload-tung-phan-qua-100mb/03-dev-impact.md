# 03 — Đánh giá ảnh hưởng từ Dev

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | Dev Studio (AI) — tác giả ticket Do Van Tu TuDV, reviewer/trả lời câu hỏi thiết kế: Nga Vũ Thị (NgaVT, assignee) |
| Commit / Pull Request | `67ef10353655f4527c832ed3dcb8f1d08e7d20f9` (bàn giao cuối, vòng 10 — KHÔNG đổi code so với vòng 9 `67ef10353655...` cùng hash) — không có link PR, chỉ có commit hash trên Redmine |
| Branch | `ai_studio_implement_47177` (nhánh gốc `release_step_20261125` @`dba6b425d705`) |
| Ngày submit đánh giá | 2026-12-08 (Dev handoff vòng cuối 08/12 16:11, journal #163771) |
| Auto-filled | 2026-12-09 by /new-task |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — chỉ tick khi đã đọc lại Section "Đánh giá ảnh hưởng" từ Redmine và xác nhận đầy đủ 4 mục (nguyên nhân, cách fix, caller đã check, mục 4.1/4.2/4.3 không sót impact).

> ⚠️ Ticket có **10 vòng Dev handoff** (03/12 → 08/12/2026), diff tăng dần từ 101 → 103 file. Nội dung dưới đây **tổng hợp từ vòng cuối cùng đã bàn giao** (journal #163771, 08/12 16:11, commit `67ef10353655...` — là code hiện tại, không đổi so với vòng 9) **+ gộp các fix/quyết định quan trọng của 9 vòng trước** (journal #161900 → #163679) vì mỗi vòng chỉ sửa một phần nhỏ trên cùng 1 feature lớn. Chi tiết từng vòng xem nguyên văn trên Redmine #47177 hoặc [01-bug-task.md](01-bug-task.md) (đã chép 3 journal quan trọng nhất).

---

## 1. Nguyên nhân

Upload file media (video, audio, ...) trực tiếp (multipart) bị **chặn ở ngưỡng 100MB** do giới hạn hạ tầng (Cloudflare). File lớn hơn 100MB (ví dụ video dài, audio chất lượng cao) không upload được, dù giới hạn nghiệp vụ hiện có của LME cho các màn này đang ở mức cao hơn (vd 200MB cho video ở hầu hết màn, 25MB cho audio chat — xem RULE liên quan ở catalog E).

## 2. Cách fix

Theo thiết kế **Phương án B** (2 file đính kèm `design.md` + `upload-100mb-chunk-plan.html`, gọi tắt `evidence/redmine/47177/44665-design.md`): đổi sang **upload theo từng phần (chunk upload)** cho file > 5MiB.

**Luồng chung:**
1. FE chọn file video/audio > 5MiB → JS (`lme-chunk-uploader.js` + mixin Vue, dùng chung ở 8 màn) tự **upload từng phần 5MiB** lên **B2 tạm** (bucket dùng chung với media thật, nhưng **chỉ ghi trong prefix `chunk-upload-tmp/`** — có guard chặn mọi path khác), có hiển thị %, tạm dừng/resume khi mất mạng, auto-retry.
2. Đủ phần → gọi `complete` → tạo phiên `ChunkUpload` ở DB, trạng thái chuyển dần `UPLOADING → PROCESSING` (đẩy job) `→ READY` kèm `upload_token`, hoặc `FAILED` nếu convert lỗi.
3. **Job `ProcessChunkUploadJob`** (queue riêng `media-upload`, connection `database_media_upload`, **chỉ chạy trên server 1** — nơi lưu file local/đồng bộ B2/backup) tải file ghép từ B2 về, **convert** (ffmpeg: audio → m4a, video giữ nguyên + tạo thumbnail/đo duration), **đẩy Dropbox** đúng như luồng cũ của từng màn (2 tài khoản Dropbox video/default).
4. Màn lưu tin (chat/template/step/scenario/broadcast/event/form answer) nhận thêm `upload_token` thay cho file multipart → khi lưu, **consume** phiên (`READY → CONSUMED`); nếu `markConsumed` trả `false`/ném exception thì **tin vẫn lưu thành công**, chỉ ghi log + gửi Chatwork (fix ở vòng 8, bug `#47447`).
5. Lệnh **`chunk-upload:cleanup`** chạy mỗi giờ (Laravel scheduler, `withoutOverlapping`): phiên hết hạn/huỷ/xử lý quá 30 phút → `EXPIRED`/`FAILED`, xoá file tạm B2 (`chunk-upload-tmp/`), file local và file Dropbox **chưa dùng** (có 2 guard riêng: `isDeletableLocalPath` cho local, `isDeletableDropboxPath` cho Dropbox — chỉ xoá trong `FOLDER_MEDIA/media/`, chặn `..`, NUL, `\`, hoạt động đúng với cả `FOLDER_MEDIA` dạng tương đối và tuyệt đối — sửa qua nhiều vòng 3/4/5/6).
6. **Fallback**: màn chưa bật (`CHUNK_UPLOAD_ENABLED_PURPOSES` không chứa purpose đó) hoặc file ≤ 5MiB → **đi luồng cũ y nguyên**, không tạo phiên chunk, không alert (fix ở vòng 3, bug `#7214`).
7. **API mobile mới** `/api/mobile/chunk-upload` (init/part/status/complete/reprocess/abort + `DELETE /{upload_id}`): ban đầu trả `HTTP 200 + {result, error_message, http_status}` giống override riêng của mobile; **vòng 8–9 đổi sang HTTP status thật** (`201/202/4xx/5xx`) + lỗi `{status:false, msg, code}`, thành công `{status:true, ...}` theo đúng ĐK §4 của `design.md` (yêu cầu của NgaVT 08/12) — **breaking change so với contract ban đầu mà automation Test Studio đang test**. App Flutter thật **chưa gọi API này** (Dev đã kiểm repo) — phần app tách sang ticket riêng (giai đoạn 4).
8. **Form answer** (người dùng cuối, form v2/v3): endpoint riêng `/ajax/render/chunk-upload/*`, có **quota riêng theo form** (10 phiên / 2GiB) + giới hạn số lần `init` theo IP.

**Các bug/sửa đáng chú ý qua các vòng (đã fix, có unit test):**
- Vòng 3 (`#7214,#7215,#7216,#7217`): lỗi `LEGACY` (purpose tắt/file nhỏ) không còn alert mà tự gửi luồng cũ; Scenario/Broadcast/Event huỷ (abort, `fetch keepalive`) phiên không dùng trước khi chuyển trang; `requireProducedFile` chặn file convert 0 byte (job → `FAILED`); `isDeletableLocalPath` nhận `FOLDER_MEDIA` tuyệt đối.
- Vòng 4–5 (`#7308`, must_fix review v4): path Dropbox khi `FOLDER_MEDIA` tương đối thiếu `/` đầu → không đẩy được / không xoá được → thêm `isDeletableDropboxPath` xử lý riêng.
- Vòng 6 (`#7312,#7314`): file convert 0 byte bị xoá khi `FAILED`; path Dropbox bắt đầu `//` bị từ chối xoá (có log refuse).
- Vòng 7 (`#7338`): nhánh audio của chat processor kiểm file convert (kể cả `.m4a` 0 byte) trước khi đo duration bằng FFProbe.
- Vòng 8 (`#47447`): `consumeAfterSave` gửi Chatwork khi `markConsumed` ném exception (trước đó chỉ log, không Chatwork).
- Vòng 9–10 (`#7666/#7667/#7668/#7669`): **không sửa code** — 3/4 bug automation xác nhận `not_a_bug` (do kịch bản test sai hoặc do hành vi base), 1 bug (`#7668` — step message `テスト配信` 404) **deferred, tách ticket riêng** vì lỗi có sẵn trên base, ngoài phạm vi.

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | `ChatService::sendMedia` / `sendMediaChatV2` (chat 1:1) | Tách `ChatMediaFileService::finalizeVoice` → `convertVoice`/`voiceDuration`; bọc vòng gửi try/finally | Chat 1:1 vừa dùng luồng chunk mới vừa giữ luồng cũ (file ≤5MiB) qua cùng service — phải test cả 2 nhánh |
| 2 | `MessageTemplateController::store/save`, `StepMessageController::store/save` | Nhận `upload_token`, nhánh voice/video sửa duration/unlink | Lưu template/step với file nhỏ (luồng cũ) và file thư viện không được đổi hành vi |
| 3 | `TemplateV2Controller::saveTemplate` | Resolve token + consume | Dùng chung cho template v2, scenario, event |
| 4 | `ScenarioController` (setting tin chào kết bạn), `BroadcastController`, `EventController` | Thêm `consume`/`abortIfUnused` từng slot | Lưu 1–3 tin/slot, phải huỷ phiên của slot không dùng (đổi loại tin, chọn file thư viện) |
| 5 | JS dùng chung: `common.js`, `carousel.js`, `step_message/detail.js`, `events/create_template.js`, `scenario/setting_message.js`, `chats/chat-v2.js`, `media_chunk_upload.js` | Callback success/error của nút lưu đổi | Nhiều màn dùng chung hàm JS này — đổi 1 nơi ảnh hưởng cả cụm màn |
| 6 | `ChunkUploadService::deleteFiles` / `isDeletableLocalPath` / `isDeletableDropboxPath` | Thêm guard riêng cho Dropbox path (vòng 5/6) | Cleanup/abort phải xoá đúng file của phiên, không đụng media thật, hoạt động đúng cả 2 dạng `FOLDER_MEDIA` |
| 7 | `ChunkUploadMobileController` | Bỏ override `success()/error()` riêng, dùng HTTP status thật + `{status,msg,code}` | Đồng bộ format với web theo ĐK §4; test lại toàn bộ response mobile |
| 8 | `routes/api.php`, `routes/web.php` | Thêm route group `/api/mobile/chunk-upload`, `/ajax/chunk-upload`, `/ajax/render/chunk-upload` + `DELETE /{upload_id}` | Giữ `POST /abort` cũ song song với `DELETE` mới |

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | Controller lưu media (Broadcast/Event/Scenario/StepMessage/MessageTemplate/TemplateV2/Chat/FormAnswer) | tương ứng từng controller | Direct | Nhận thêm `upload_id`/`upload_token`; luồng multipart cũ phải giữ nguyên khi tắt purpose/file nhỏ |
| F2 | `ChatService` + `ChatMediaFileService` (convert voice, thumbnail video) | `app/Services/Chat*` | Direct + Indirect | Dùng chung với luồng chat **cũ** (không chunk) — vòng 7 tách hàm `finalizeVoice`, rủi ro hồi quy gửi audio/video chat thường |
| F3 | JS dùng chung (`common.js`, `carousel.js`, `step_message/detail.js`, `events/create_template.js`, `scenario/setting_message.js`, `chats/chat-v2.js`, `form_render.js`/`form_render_v3.js`, `media_chunk_upload.js`) | `public/js/**` | Indirect | Đổi callback success/error nút lưu — ảnh hưởng mọi thao tác lưu/gửi thử của các màn này, kể cả không liên quan media lớn |
| F4 | `ChunkUploadService` (`deleteFiles`, `isDeletableLocalPath`, `isDeletableDropboxPath`, `consumeAfterSave`) | `app/Services/ChunkUpload*` | Direct | Guard xoá file — sai guard có thể xoá nhầm media thật hoặc không xoá được file rác |
| F5 | `ProcessChunkUploadJob` + 5 processor theo purpose (chat / template+step / template_v2 / scenario / broadcast+event) + form_answer processor | `app/Jobs/ChunkUpload/**` | Direct | Convert lỗi (ffmpeg không ra file / ra file 0 byte) phải chuyển `FAILED` + dọn file + Chatwork |
| F6 | `ChunkUploadMobileController` (format response) | `app/Http/Controllers/Api/Mobile/ChunkUploadController.php` | Direct — **breaking change** | Đổi từ HTTP 200 luôn + `result/error_message/http_status` sang HTTP status thật + `{status,msg,code}` — TC automation cũ của API mobile cần viết lại |
| F7 | `routes/api.php`, `routes/web.php` (nhóm chunk-upload) | `routes/*.php` | Direct | Thêm route mới, **không đổi** route cũ (trừ việc route `send-media-chat` khai trùng đã có từ base — không do ticket) |
| F8 | Màn `message_setting` (Template cũ, route `line_id`) — JS `renewIfConsumed` | `public/js/message_setting/*` | Direct (layer mới) | Vì `createUpdateAndSendMsg` base luôn trả `success:false` (`#43866`, lỗi base), JS tự upload lại file ngầm cho lần lưu sau — hành vi mới chồng lên bug base có sẵn |
| F9 | Helper global `app/Helpers/functions.php` — `getImageThumbnail` (thêm param tuỳ chọn bot/user) | `app/Helpers/functions.php` | Indirect | Dùng ở mọi nơi tạo thumbnail video, không riêng chunk upload |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | Bảng mới `chunk_uploads` (phiên upload chia phần — unique `upload_id`, index bot/user/fingerprint/status) | CREATE (migration `2026_12_03_000000_...`) | `php artisan migrate --force` trước deploy |
| D2 | Bảng mới `chunk_upload_parts` (part đã nhận, FK `chunk_upload_id`, unique `chunk_upload_id+part_number`) | CREATE (migration `2026_12_03_000001_...`) | `php artisan migrate --force` trước deploy |
| D3 | Bảng `jobs` (queue, dùng chung có sẵn) | UPDATE (dùng chung) | Thêm connection `database_media_upload` / queue `media-upload`; worker mặc định **không** xử lý queue này — cần worker riêng server 1 |
| D4 | `config/sns-line.php` (khối `chunk_upload`, thêm mime video `x-m4v`/`3gpp`) | UPDATE (config) | |
| D5 | `config/queue.php` (connection `database_media_upload`) | UPDATE (config) | |
| D6 | Env `CHUNK_UPLOAD_ENABLED_PURPOSES` (mới) | CREATE (env, deploy) | Danh sách purpose cách nhau dấu phẩy: `chat,template_v2,template,step_message,scenario,broadcast,event,form_answer`; rỗng = tắt hết |
| D7 | B2 bucket (`B2_BUCKET_ID`, dùng chung với media thật) — file tạm trong prefix `chunk-upload-tmp/` | CREATE + DELETE (runtime) | Guard chặn mọi thao tác ngoài prefix này |
| D8 | File local (`FOLDER_MEDIA/media/...`) + Dropbox (2 tài khoản) | CREATE + DELETE (runtime, qua job + cleanup) | Phải test cả `FOLDER_MEDIA` tương đối và tuyệt đối; cleanup **không được** xoá file của phiên đã `CONSUMED` hoặc media thật ngoài phạm vi phiên |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | Chat 1:1 — gửi media (ảnh/video/âm thanh), kể cả file nhỏ luồng cũ | F2, F3, D1 | High — core chat flow, tách hàm `finalizeVoice`, có nhánh chạm hạn mức gói (402) + push LINE lỗi |
| T2 | Template v2 — tạo/lưu mẫu tin | F1, F3, D1 | Medium |
| T3 | Template cũ (`message_setting`) — tạo/gửi thử/lưu | F1, F3, F8 | Medium (đã có bug base `#43866` không do ticket — chỉ regression-check, không đẻ TC fix bug base) |
| T4 | Step message — tạo/lưu/gửi thử | F1, F3 | Medium |
| T5 | Scenario — tin chào kết bạn (setting message) | F1, F3, D1 | Medium — nhiều slot, phải check huỷ phiên slot không dùng |
| T6 | Broadcast — tạo tin | F1, F3, D1 | Medium |
| T7 | Event — tạo tin | F1, F3, D1 | Medium |
| T8 | Form answer (form trả lời v2/v3, người dùng cuối) — upload file lớn | F1, F3, D1 | Medium — có quota riêng theo form + rate limit theo IP, path test riêng không qua admin |
| T9 | API mobile `/api/mobile/chunk-upload` (init/part/complete/status/reprocess/abort/DELETE) | F6 | High — breaking contract change, TC automation cũ cần viết lại theo ĐK §4; chưa có client thật (Flutter) dùng |
| T10 | Job nền `ProcessChunkUploadJob` + lệnh `chunk-upload:cleanup` (hourly) | F5, D1, D2, D7, D8 | High — chạy trên server riêng (server 1), cần worker + scheduler đúng, sai guard có thể xoá nhầm media thật hoặc để rác B2/Dropbox vô thời hạn |

---

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót)
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
