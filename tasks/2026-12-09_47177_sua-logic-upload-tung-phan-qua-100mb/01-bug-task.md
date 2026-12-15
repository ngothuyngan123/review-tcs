# 01 — Bug Task từ khách hàng

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#47177 — Sửa logic thành upload theo từng phần đối với các trường hợp upload quá 100MB ví dụ như video, audio, ... => để ko quá 100MB` |
| Module / Màn hình | Upload media (chunk upload) — chạm 8 màn: chat 1:1 (`send-media-v2`), template v2, template cũ (message_setting), step message, scenario (tin chào kết bạn), broadcast, event, form answer (form trả lời v2/v3) + API mobile `/api/mobile/chunk-upload` |

## Mô tả bug (bản dịch tiếng Việt)

<!-- issue.description (Redmine) để trống — ticket thuộc tracker SpecImprove, không có nội dung report bug gốc. -->

_(Description Redmine để trống — toàn bộ bối cảnh lấy từ các journal "Dev handoff" bên dưới.)_

Tóm tắt theo tiêu đề ticket: hiện tại upload file media (video, audio, ...) quá 100MB bị chặn (do giới hạn Cloudflare ở mức 100MB). Yêu cầu: sửa logic upload thành **upload theo từng phần (chunk upload)** để các file lớn (ví dụ video, audio) không còn bị chặn ở ngưỡng 100MB — mỗi phần (part) tối đa 5MiB, upload lên B2 (tạm, prefix `chunk-upload-tmp/`), job queue `media-upload` xử lý (ghép file, convert, đẩy Dropbox) rồi trả về đúng luồng lưu cũ bằng `upload_token`.

Tính năng bật/tắt theo từng màn qua biến env `CHUNK_UPLOAD_ENABLED_PURPOSES` — để trống thì mọi màn dùng luồng upload cũ (không đổi hành vi).

## Steps to reproduce

<!-- Không có — ticket không phải bug report, không có Section "Tái hiện bug"/"再現手順" trong Redmine. -->

1.
2.
3.

## Expected result

-

## Actual result

-

## Ảnh / video / log đính kèm

- [ ] Có screenshot
- [ ] Có video
- [x] Có log / request-response — 2 file thiết kế đính kèm (không phải log lỗi)

- [design.md](https://redmine.melonglobal.net/attachments/download/44665/design.md) — thiết kế gốc (Phương án B), gọi tắt ở các journal là `evidence/redmine/47177/44665-design.md`.
- [upload-100mb-chunk-plan.html](https://redmine.melonglobal.net/attachments/download/44666/upload-100mb-chunk-plan.html) — bản HTML kế hoạch chunk upload.

## Ghi chú thêm của Leader

⚠️ Đây là ticket **SpecImprove** (cải tiến/feature mới), **KHÔNG phải bug report tái hiện được** — không có Section A "Tái hiện bug" trong Redmine. Toàn bộ input coverage phải dựa vào các journal "Dev handoff" ở file [03-dev-impact.md](03-dev-impact.md) (10 vòng bàn giao, 03/12 → 08/12/2026).

- Diff **rất lớn** (101 → 103 file thay đổi qua các vòng), chạm luồng lưu/gửi media của **8 màn**: chat 1:1, template v2, template cũ, step message, scenario, broadcast, event, form answer + thêm API mobile mới.
- Nhánh: `ai_studio_implement_47177` (gốc `release_step_20261125` @`dba6b425d705`). Commit cuối cùng đã bàn giao (vòng 10, 08/12 16:11): `67ef10353655f4527c832ed3dcb8f1d08e7d20f9` — **không đổi code** so với vòng 9 (08/12 14:16), chỉ trả lời 4 bug automation.
- Status hiện tại: **Fix done - Đợi test**.
- Feature flag: `CHUNK_UPLOAD_ENABLED_PURPOSES` (env, danh sách purpose cách nhau dấu phẩy: `chat,template_v2,template,step_message,scenario,broadcast,event,form_answer`) — để trống = tắt hết, mọi màn dùng luồng cũ. **Phải kiểm env này đã bật đúng purpose đang test trước khi chạy TC**, nếu không TC sẽ chạy nhầm luồng cũ.
- Hạ tầng cần có khi test: **worker queue riêng** `php artisan queue:work database_media_upload --queue=media-upload --timeout=600` (chỉ chạy trên server 1 — nơi lưu file local) + **scheduler** chạy lệnh `chunk-upload:cleanup` mỗi giờ. Thiếu worker → phiên dừng ở `PROCESSING` rồi `FAILED PROCESS_TIMEOUT`.
- 4 bug automation Test Studio cuối (lượt #9248, journal #163766/#163771) đều **không phải lỗi do code của ticket** (`not_a_bug` #7666/#7667/#7669, `deferred` #7668 — lỗi có sẵn trên base, tách ticket riêng). Dev đề nghị **sửa testcase automation** theo verdict — Leader/tester cần đọc kỹ 4 kết luận này trước khi review TC vì có thể TC automation hiện tại đang expect sai.
- Có **nhiều lỗi base (ngoài phạm vi ticket)** được Dev phát hiện khi làm ticket này, cần tách ticket riêng (xem mục "Việc cần người làm thêm" ở file 03):
  - `message_setting` (Template cũ route `line_id`) `配signal登録` luôn trả `success:false` dù lưu thành công (`#43866`, lỗi base — `ArgumentCountError`).
  - Màn danh sách Step message `テスト配信` luôn trả 404 (`public/js/step_message/index.js` gửi `step_id`, service đọc `step_ids` — lỗi base, liên quan `#41512`).
  - Route `POST /api/mobile/chat/send-media-chat` bị khai báo trùng 2 lần (`mobile-auth` + `api-job-auth`), route sau đè route trước → JWT mobile luôn 401 (có từ base, commit `1ad9e868e0`).
  - Luồng upload cũ (không chunk) ở base cũng lỗi path Dropbox khi `FOLDER_MEDIA` là đường dẫn tương đối (helper `uploadFileDropbox` global không đổi trong ticket này).
  - **KHÔNG tự đẻ TC fix các lỗi base này** trong phạm vi task #47177 — chỉ regression-check rằng ticket không làm chúng tệ hơn.
- API mobile `/api/mobile/chunk-upload` đổi contract ở vòng 9/10: chuyển từ `HTTP 200 + {result, error_message, http_status}` sang **HTTP status thật** (`201/202/4xx/5xx`) + lỗi dạng `{status:false, msg, code}`; thành công `{status:true, ...}` (không còn `result:'success'`, phiên READY `result` là object). ⚠️ **Testcase automation cũ của API mobile đang kỳ vọng format cũ — phải viết/sửa theo format mới (ĐK §4 trong `design.md`)**.
- App Flutter **chưa gọi** API mobile này (đã Dev kiểm repo) — phần app thật tách sang ticket khác (giai đoạn 4), **KHÔNG thuộc phạm vi review TC của ticket #47177** (chỉ review API `/api/mobile/chunk-upload` phía server).
- Môi trường: tester cần ffmpeg/ffprobe (convert audio, thumbnail video), B2, Dropbox hoạt động thật để test các nhánh convert/upload thật — nhiều điểm test ghi rõ "chưa test trình duyệt/Dropbox/ffmpeg thật" ở các vòng đầu.

## Dữ liệu định danh ca lỗi

<!-- Không có ca lỗi cụ thể (feature mới, không phải bug với 1 case cụ thể) — bỏ section. -->

## Journal / note từ Redmine (nguyên văn)

> Ticket có **19 journal**, trong đó có **10 "Dev handoff"** (bàn giao vòng code) + các journal "Automation Test Studio dừng chờ người" (chỉ đổi trạng thái, không có nội dung điều tra — đã bỏ qua theo quy tắc BƯỚC 4). Nội dung đầy đủ của 4 journal **quan trọng nhất** (vòng 1, vòng cuối cùng đã bàn giao, và 2 journal trả lời bug automation gần nhất) được chép nguyên văn dưới đây. **8 journal Dev handoff còn lại (vòng 2–9) không chép lại ở đây để tránh phình file — đọc trực tiếp từ Redmine #47177 khi cần trace từng vòng.**

**Journal #161900 — Dev Studio — 2026-12-03 (vòng 1, câu trả lời của NgaVT + hướng sửa D-1..D-9):**

```
Dev Studio · Nội dung thực hiện

**Kết quả:** NgaVT đã trả lời 2 câu hỏi. Mình đã đưa câu trả lời vào `docs/design/v1.md`. Thiết kế giữ nguyên (Phương án B theo 2 file đính kèm) và có thể thực thi.

- **Câu 1 – hạ tầng:** NgaVT xác nhận cả 3 điều kiện đều đúng:
  - File media lưu ở server 1 được phục vụ và đồng bộ B2/backup giống web server.
  - Hai server dùng chung DB queue và chung lịch chạy (schedule).
  - Giới hạn upload trên PHP production từ 6MB trở lên.

  Mình đã ghi vào mục 6 (rủi ro). Việc còn lại là lúc deploy phải chạy worker `media-upload` trên server 1.
- **Câu 2 – app điện thoại:** phần app Flutter (giai đoạn 4) tách sang ticket khác. Ticket này chỉ làm API `/api/mobile/chunk-upload` và tài liệu `docs/chunk-upload/mobile-api.md` (mục D-9). Việc tạo ticket mới mình ghi ở follow_ups.

Hai quyết định đã ghi vào `memory/decisions.md`. Không còn câu hỏi nào đang chờ. Các mục D-1 đến D-9 không đổi.

**Rủi ro chính (như bản trước):**
- Phải tách phần xử lý file ở 8 endpoint thành hàm dùng chung, nên có thể làm hỏng luồng cũ từng màn. Mỗi màn có công tắc riêng, mặc định tắt, để tắt nhanh khi có lỗi.
- Code đụng vào bucket B2 dùng chung với media thật, nên bắt buộc có lớp chặn: chỉ được thao tác trong prefix `chunk-upload-tmp/`.

Hướng sửa:
- D-1 Config chunk_upload + migration bảng upload session + model/repository
- D-2 B2LargeFileService (large-file API) kèm guard prefix chunk-upload-tmp/ và test
- D-3 Service/controller/route admin chunk-upload (init, part, complete, status, abort)
- D-4 Job queue media-upload + processor interface theo purpose + queue connection retry_after 900 + lệnh cleanup
- D-5 FE lme-chunk-uploader.js + mixin Vue + trang test nội bộ
- D-6 Gắn chunk upload vào chat v2 và template v2
- D-7 Gắn chunk upload vào template cũ, step, scenario, broadcast, event
- D-8 Gắn chunk upload vào form answer (v3 + cũ) với xác thực form và rate limit
- D-9 API /api/mobile/chunk-upload + tài liệu docs/chunk-upload/mobile-api.md (app Flutter tách ticket khác)
```

**Journal #163766 — Dev Studio — 2026-12-08 (trả lời 4 bug automation lượt #9248, không sửa code):**

```
Dev Studio · Nội dung thực hiện

Mình đã mở lại task theo yêu cầu của NgaVT, điều tra xong 4 bug của lượt #9248 và đã có bản nháp hiện tại. **Không bug nào do code của ticket gây ra, nên lần này không sửa code.** Bản nháp chỉ có một mục: D-50, ghi câu trả lời và bằng chứng cho từng bug.

**Kết luận từng bug:**
- **#7666 — không phải lỗi:** luồng chat cũ trên base vốn không đẩy file lên Dropbox (`result.dropbox` rỗng), nên không có gì để xoá. DELETE vẫn trả canceled và xoá đủ file local, đúng ĐK §6. Testcase chỉ nên kỳ vọng request xoá Dropbox khi `result.dropbox` có dữ liệu.
- **#7667 — không phải lỗi (do kịch bản test):** automation chạy trên màn message_setting chứ không phải màn Template cũ.
  - Màn này không có ô nhập tên template (tên mặc định), nên tìm theo tên của test ra 0 kết quả.
  - Từ base, bước gửi luôn trả false (#43866), nên màn hiện 「登録しました」 rồi ở lại trang. Lúc đó file được upload lại ngầm cho lần lưu sau.
  - Phần upload này lấn sang ca sau thành các part «đến muộn», và hộp thoại rỗng `""` là cảnh báo rời trang khi test reload giữa lúc đang upload.
  - Biên chặn 200MB vẫn đúng: 0 init, thông báo giống base.
- **#7668 — để lại, tách ticket riêng:** lỗi có thật nhưng có sẵn trên base. Ở màn danh sách step, JS gửi `step_id` trong khi service đọc `step_ids`, nên luôn trả 404. Ticket không đụng các file này. Phần lưu video chunk và phát video của testcase đều đạt.
- **#7669 — không phải lỗi:** route `send-media-chat` bị khai báo 2 lần, nhóm xác thực `api-job-auth` đè nhóm JWT, nên JWT luôn bị 401.

Hướng sửa:
- D-50 Ghi evidence/automation/v10-answers.md (verdict #7666/#7667/#7669 not_a_bug, #7668 deferred) và v10-checks.txt với các lệnh kiểm; không sửa source
```

**Journal #163771 — Dev Studio — 2026-12-08 (Dev handoff vòng cuối cùng, 08/12 16:11 — commit bàn giao hiện tại, KHÔNG đổi code so với vòng 9):**

```
Dev handoff — 08/12 16:11 · nhánh ai_studio_implement_47177

Tóm tắt:
Giao tính năng upload chia phần (chunk 5MiB qua B2 tạm, job queue media-upload xử lý) cho video/âm thanh lớn ở các màn chat, template v2, template cũ, step, scenario, broadcast, event, form answer và API mobile. Tính năng chỉ bật theo màn qua CHUNK_UPLOAD_ENABLED_PURPOSES; khi tắt, các màn dùng luồng upload cũ. Vòng cuối không đổi code, chỉ trả lời 4 bug automation (#7666/#7667/#7669 not_a_bug, #7668 deferred). Khi test cần chú ý: worker media-upload phải chạy trên server 1; API chunk-upload trả HTTP status thật kèm lỗi {status:false,msg,code} theo ĐK §4.

Không có commit mới so với lần bàn giao trước (08/12 14:16): nhánh giữ nguyên commit đã bàn giao.

Bug automation Test Studio (lượt #9248):
- Bug #7666 không phải bug: NEW-186 bước 7/9: kỳ vọng xoá Dropbox không áp dụng cho purpose chat. Luồng chat cũ không đẩy Dropbox (ChatService ở base dba6b425d7 và HEAD: 0 dòng dropbox). ChatChunkUploadProcessor bám luồng cũ (ĐK §8.3). ĐK §6 chỉ yêu cầu xoá Dropbox «đã tạo», mà ở đây result.dropbox=[]. Hành vi đúng hiện nay: DELETE trả 200 canceled, status 7, xoá đủ local_paths, 0 request Dropbox.
- Bug #7667 không phải bug: NEW-27 đang chạy trên /basic/message_setting/{line_id}/template, không phải màn Template cũ. Ở màn này template_name là input ẩn = default_tmp_name, nên tìm theo tên ra tpls=0. createUpdateAndSendMsg luôn ném lỗi (#43866, có từ base), nên response là success:false + 「登録しました」; JS renewIfConsumed upload lại file, gây 2 init, part đến muộn và dialog beforeunload "".
- Bug #7668 để sau: lỗi có sẵn trên base, ngoài phạm vi chunk upload. public/js/step_message/index.js:116 gửi step_id, còn StepMessageService::sendTestStepMessageV3 đọc step_ids, nên trả 404. Ticket không đổi các file này (git diff dba6b425d7..HEAD rỗng). NgaVT chốt ngày 08/12 rằng API cũ ngoài phạm vi thì để nguyên. Phần chunk của NEW-30 đạt (lưu, phát được, CONSUMED).
- Bug #7669 không phải bug: routes/api.php khai báo POST /api/mobile/chat/send-media-chat hai lần: nhóm mobile-auth (HEAD dòng 139) và nhóm api-job-auth (dòng 345). Base cũng vậy. Route khai báo sau thắng, nên JWT nhận 401 trên cả HEAD lẫn base.

Branch: ai_studio_implement_47177
- sns-line: ai_studio_implement_47177 (nhánh gốc release_step_20261125 @dba6b425d705, commit 67ef10353655f4527c832ed3dcb8f1d08e7d20f9)
```

> Nội dung đầy đủ (8 vòng Dev handoff #2–#9: journal `#162050`, `#162385`, `#162444`, `#162445`, `#162463`, `#162534`, `#163673`, `#163675`, `#163679`) — xem trực tiếp trên Redmine #47177, phần tóm tắt tổng hợp đã đưa vào [03-dev-impact.md](03-dev-impact.md).
