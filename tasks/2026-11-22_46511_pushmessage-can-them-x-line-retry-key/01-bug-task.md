# 01 — Bug Task từ khách hàng

> Auto-fill từ Redmine #46511 qua `/new-task` (`scripts/redmine_fetch.py`, REST API) — 2026-11-22.

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#46511 — [JOB] pushMessage cần thêm "X-Line-Retry-Key" để retry tránh gửi trùng tin` |
| Module / Màn hình | Job gửi tin LINE qua `ILineService.pushMessage` / `SentMessageHelper` — áp dụng cho mọi luồng gửi dùng push: Broadcast, Kịch bản (scenario), Sending schedule, Event, Action, Postback, và Reply chuyển sang push khi reply token sai. (Studio gắn feature `broadcast`.) |

## Mô tả bug (bản dịch tiếng Việt)

<!-- Ticket "Bug tự detect" — không có section "Tái hiện bug" riêng, nội dung Description là mô tả kỹ thuật trực tiếp (giữ nguyên văn, đã là tiếng Việt). -->

Ngày: 2026-11-22
Bối cảnh: từ 18/11, push tới LINE thường bị `stream was reset: CANCEL` (xem file đính kèm `46496_line_push_cancel_server_23.81.45.160.md`). Code retry mà không có retry key nên user nhận tin trùng, còn Elme chỉ lưu 1 tin.

=================================================================
`ILineService.pushMessage` cần thêm `"X-Line-Retry-Key"`
- Mỗi lần gọi push dùng một UUID ngẫu nhiên, và giữ nguyên key đó qua mọi lần retry. Các lần retry gồm: OkHttp tự retry (tự động giữ header), vòng retry trong `sendPushMessageV2`, retry khi bị rate limit, retry sau refresh token.
- Coi 409 là gửi thành công. Với push, body 409 có `sentMessages` nên vẫn lưu được `quoteToken`. Code hiện tại xử lý sai: message không rỗng nên bị tính là lỗi và ghi vào `message_error` (`SentMessageHelper.java:504`).
- Log `x-line-request-id`, `x-line-accepted-request-id` và retry key, để có dữ liệu khi cần làm việc với LINE support.

Nguồn tài liệu:
https://developers.line.biz/en/docs/messaging-api/retrying-api-request/
https://developers.line.biz/en/reference/messaging-api/

## Steps to reproduce

<!-- Không có trong Redmine — ticket mô tả vấn đề kỹ thuật (thiếu retry key) trực tiếp, không có bước tái hiện cụ thể. -->

## Expected result

-

## Actual result

-

⚠️ Bug không tái hiện được bằng steps cụ thể trong Redmine — root cause + cách fix đã được Dev confirm qua "Đánh giá ảnh hưởng" (xem file `03-dev-impact.md`). TCs nên tập trung verify cách fix (retry key giữ nguyên qua các vòng retry, xử lý 409) + regression trên toàn bộ luồng gửi push.

## Ảnh / video / log đính kèm

- [ ] Có screenshot
- [ ] Có video
- [x] Có log / request-response

- `46496_line_push_cancel_server_23.81.45.160.md` — https://redmine.melonglobal.net/attachments/download/42433/46496_line_push_cancel_server_23.81.45.160.md

## Ghi chú thêm của Leader

- Môi trường phát hiện: **Production** — lỗi xảy ra trên server job thật khi push tới LINE (kết nối HTTP/2 bị đóng `stream was reset: CANCEL`, xảy ra từ ngày 18/11/2026).
- Ticket liên quan: **#46496** — ghi nhận tin trùng đã gửi tới khách hàng thực tế do lỗi này (các tin trùng này **không thu hồi được**, theo note của Dev ở mục Recover dữ liệu trong file 03).
- Dev xác nhận "Rủi ro thấp": chỉ thêm 1 header (`X-Line-Retry-Key`) + 1 nhánh xử lý 409 cho push, không đổi DB / cấu hình, không có migration.
- Ngoài phạm vi task (Dev note, Leader cân nhắc mở ticket riêng):
  - Module **callback** (nhánh `release-callback-*`) cũng gọi push LINE mà **không có** `X-Line-Retry-Key` — chưa gặp lỗi CANCEL nhưng cùng rủi ro gửi trùng.
  - Lỗi kết nối gốc (server job bị LINE đóng kết nối từ 18/11) **chưa được xử lý** — retry key chỉ chặn gửi trùng, không chặn lỗi kết nối.
  - Bug đã biết, không fix trong task này: nếu chunk đầu gửi thành công bằng reply rồi chunk sau bị 429 → lượt chạy lại từ hàng đợi vẫn log `'success after retry'` cho chunk đã gửi — hành vi đã biết (theo Dev), không phải lỗi.
- Branch Dev: `ai_studio_fixbug_46511` (gốc `release-t09-2026` @ `64df8e4507b5`), đã qua 2 lần handoff (commit `bf41e98f8571...` → `b59387cced80...`, fix thêm bug tự detect **#6455** và **#6456** trên Test Studio ở lần handoff thứ 2).

## Journal / note từ Redmine (nguyên văn)

**Journal #157267 — Dev Studio — 2026-11-21:**

```
Dev Studio · Nguyên nhân & hướng sửa

Nguyên nhân:
Khi gọi LINE push (`ILineService.pushMessage`), job không gửi header `X-Line-Retry-Key`. Từ 18/11, kết nối HTTP/2 tới LINE bị đóng sau khi body đã gửi (`stream was reset: CANCEL`). Job coi đó là lỗi và gửi lại (OkHttp tự retry và vòng retry trong `LineModel.sendPushMessageV2`). Không có key nên LINE thực thi lại request: user nhận tin trùng, còn Elme chỉ lưu 1 tin. Ngoài ra, khi đã có key, response 409 của LINE sẽ bị `SentMessageHelper.callSent` tính là lỗi vì `message` khác rỗng.

Hướng sửa:
- D-1 Thêm header X-Line-Retry-Key vào ILineService.pushMessage
- D-2 Mỗi chunk tin của một req dùng một retry key cố định
- D-3 LineModel dùng cùng một key cho mọi vòng retry, kể cả khi reply chuyển sang push
- D-4 Coi 409 của push là gửi thành công
- D-5 Log retry key, x-line-request-id và x-line-accepted-request-id

Ảnh hưởng / rủi ro:
Thay đổi áp dụng cho mọi tin gửi bằng push qua SentMessageHelper: broadcast, kịch bản, sending schedule, event, action và trường hợp reply chuyển sang push; reply bình thường giữ nguyên. Cần test kỹ các lối retry (lỗi kết nối, rate limit, refresh token) và trường hợp 409 để chắc không còn gửi trùng, không ghi message_error sai và vẫn lưu được quoteToken.
```

**Journal #157268 — Dev Studio — 2026-11-21:**

```
Dev handoff — 22/11 06:09 · nhánh ai_studio_fixbug_46511

Nguyên nhân:
Khi gọi LINE push (`ILineService.pushMessage`), job không gửi header `X-Line-Retry-Key`. Từ 18/11, kết nối HTTP/2 tới LINE bị đóng sau khi body đã gửi (`stream was reset: CANCEL`). Job coi đó là lỗi và gửi lại (OkHttp tự retry và vòng retry trong `LineModel.sendPushMessageV2`). Không có key nên LINE thực thi lại request: user nhận tin trùng, còn Elme chỉ lưu 1 tin. Ngoài ra, khi đã có key, response 409 của LINE sẽ bị `SentMessageHelper.callSent` tính là lỗi vì `message` khác rỗng.

Nội dung thay đổi:
- Job gửi tin (broadcast, kịch bản, sending schedule, event, action, reply chuyển sang push): mỗi request push mang header X-Line-Retry-Key (UUID), mỗi nhóm ≤5 tin một key. Key giữ nguyên khi retry trong job, retry sau refresh token và retry rate limit.
- LINE trả 409 (retry key đã được nhận): coi là gửi thành công, lưu quoteToken/line message id từ sentMessages, không ghi lỗi gửi tin.
- 409 thiếu sentMessages: vẫn coi thành công (không có quoteToken), ghi log error và báo Chatwork room LOW (chống lặp 60 giây theo bot).
- Log push: mọi dòng lỗi/retry có retryKey; 409 log x-line-request-id và x-line-accepted-request-id; thành công sau khi đã lỗi thì log x-line-request-id. Thành công ngay lần đầu không log thêm.

File đã sửa (java-job):
  .../sns/line/helper/RequestSentTemplateToUser.java |  8 ++++++
  .../java/sns/line/helper/SentMessageHelper.java    | 14 +++++----
  .../line/models/base/apiservice/ILineService.java  |  3 +-
  .../models/base/apiservice/MessageResponse.java    |  5 ++++
  src/main/java/sns/line/models/line/LineModel.java  | 33 ++++++++++++++++++----
  5 files changed, 51 insertions(+), 12 deletions(-)

Đánh giá ảnh hưởng — Rủi ro thấp: Chỉ thêm 1 header và 1 nhánh xử lý 409 cho push; không đổi DB hay cấu hình. Các nhánh lỗi khác giữ nguyên, đã kiểm bằng harness mock có positive-control.
- Mọi luồng gửi tin của job qua SentMessageHelper (broadcast, scenario, sending schedule, event, action): trạng thái gửi, messages_v2s, quoteToken, message_error.
- Nhánh reply: reply thường không đổi; chỉ khi reply token sai mới chuyển sang push có key.
- Retry rate limit (hàng đợi retry) và retry sau refresh token: dùng lại key cũ, cần kiểm không trùng tin và không mất tin.
- Đếm free plan / success count: 409 giờ là thành công nên tin đã tới không được hoàn slot free_send_count.
- Chatwork room LOW: thêm loại tin '409 without sentMessages' (chỉ khi LINE trả trái tài liệu).

Migration / thay đổi dữ liệu: không có (đã kiểm diff).

Recover dữ liệu: Không cần recover — Tin trùng đã tới user thì không thu hồi được, và Elme không có id của các tin trùng. Bản ghi 1 tin trong Elme đúng với ý định gửi. Lỗi 409 chưa từng xảy ra vì code chưa bao giờ gửi key, nên chưa có dữ liệu sai do 409.

Lưu ý khi deploy:
- Chỉ deploy module job, không có migration hay cấu hình. Sau deploy theo dõi log '#sendPushMessageV2->409' và Chatwork LOW khoá 'push_409_no_sent_*'.

Việc cần người làm thêm (ngoài phạm vi task):
- Module callback (nhánh release-callback-*) cũng gọi push mà không có X-Line-Retry-Key. Server callback chưa gặp lỗi CANCEL, nhưng nên mở ticket riêng để áp dụng cùng cách sửa.
- Ops vẫn cần tìm nguyên nhân kết nối từ server job tới LINE bị đóng từ 18/11 (xem file đính kèm). Retry key chỉ chặn gửi trùng, không làm hết lỗi kết nối.
- Ở #46496 cần trả lời khách về các tin trùng đã gửi; các tin này không thu hồi được.
- Module callback (họ release-callback-*) cũng push LINE không có X-Line-Retry-Key: cần ticket riêng nếu muốn chống trùng ở luồng callback.
- Nhánh release-t09-2026 thiếu dependency com.squareup.retrofit2:converter-jackson trong build.gradle nên compileJava fail trên máy sạch: đội release nên bổ sung chính thức.
- Bộ test của repo có SmsSenderTest gửi SMS Twilio thật (kèm credential hard-code) và LineModelTest đọc DB: nên tách hoặc mock để chạy được gradle test an toàn.
- Tester kiểm trên bot dev các case: kết nối bị cắt sau khi gửi body, 409, 429 ở chunk 2, 401 refresh token, reply token sai.
- Module callback (nhánh release-callback-*) cũng gọi push LINE mà không có X-Line-Retry-Key; cần ticket riêng nếu muốn chống trùng ở callback.
- Retry rate limit gửi lại từ chunk đầu: nếu chunk đầu đã gửi bằng reply thành công thì lần retry chuyển sang push với key mới, user nhận trùng tin (lỗi có từ trước). Đề xuất ticket riêng: khi retry thì bỏ qua các chunk đã gửi thành công.
- Sau deploy, theo dõi log '#sendPushMessageV2->409' và Chatwork LOW khoá 'push_409_no_sent_*' để xác nhận LINE trả 409 đúng tài liệu.

Điểm cần test:
- ./gradlew compileJava pass.
- Bot test: broadcast 1 tin và 6–10 tin (2 chunk). Mỗi tin chỉ tới 1 lần, messages_v2s ở trạng thái thành công và có quoteToken.
- Request push mang X-Line-Retry-Key dạng UUID. Các lần retry của cùng một chunk dùng cùng key, chunk khác thì key khác.
- Giả lập 409 có sentMessages: không ghi message_error, vẫn lưu quoteToken, log có x-line-accepted-request-id.
- Giả lập 409 không có sentMessages: vẫn tính là thành công, có log error và Chatwork LOW (khi test thì mock phần notify).
- Giả lập kết nối bị đóng sau khi gửi body: retry dùng cùng key, user chỉ nhận 1 tin.
- Rate limit 429 ở chunk 2: khi retry, chunk 1 nhận 409 và không bị gửi trùng, chunk 2 gửi được.
- Token hết hạn (401): refresh rồi gửi lại cùng key, tin chỉ tới 1 lần.
- Reply token sai thì chuyển sang push có key; reply bình thường không đổi.
- Broadcast 6–10 tin (2 chunk) tới friend test: log push có 2 retryKey khác nhau, mỗi tin tới đúng 1 lần.
- Giả lập cắt kết nối sau khi gửi body (proxy): request lặp lại cùng X-Line-Retry-Key, user nhận 1 tin, messages_v2s thành công, không có message_error.
- Giả lập 409 kèm sentMessages: messages_v2s có quoteToken/line message id; log '#sendPushMessageV2->409 retry key accepted' có x-line-accepted-request-id.
- 409 không có sentMessages: vẫn thành công, có log error '409 without sentMessages' (môi trường test chặn Chatwork).
- 401 token hết hạn: refresh rồi gửi lại cùng key. 429 ở chunk 2: khi retry, chunk 1 nhận 409, chunk 2 gửi được, không trùng tin.
- Reply token sai: chuyển sang push có key. Reply bình thường không đổi.
- Lỗi thật (body 400, hết hạn mức tháng) vẫn ghi message_error như cũ.
- Bot free plan: tin nhận 409 được tính là đã gửi (không hoàn slot free_send_count).

Branch: ai_studio_fixbug_46511
- linect-service: ai_studio_fixbug_46511 (nhánh gốc release-t09-2026 @64df8e4507b5, commit bf41e98f8571f8431b027fc57187d2188096879e)
```

**Journal #157270 — Dev Studio — 2026-11-22:**

```
Dev handoff — 22/11 08:39 · nhánh ai_studio_fixbug_46511

Nguyên nhân:
Bug #6455: khi một chunk sau bị 429, `SentMessageHelper.callSentPushMessage` đưa cả request vào hàng đợi, và lần chạy lại gửi lại từ chunk đầu. Chunk đầu đã gửi thành công bằng reply (reply không có retry key), nên lần này gặp 'Invalid reply token' và chuyển sang push với key chưa từng dùng; LINE giao lại tin. Bug #6456: log 'success after retry' chỉ chạy khi có retry bên trong một lần gọi `sendPushMessageV2`. Retry sau refresh token và retry qua hàng đợi đều gọi lại từ đầu nên không được log, và hai dòng log của các nhánh này không in retry key.

Nội dung thay đổi:
- Job gửi tin (broadcast, kịch bản, sending schedule, event, action, postback, reply chuyển sang push): mỗi request push mang header X-Line-Retry-Key (UUID), mỗi nhóm ≤5 tin một key. Key giữ nguyên khi retry trong job, sau refresh token và sau hàng đợi rate limit.
- LINE trả 409 (retry key đã được nhận): coi là gửi thành công, lưu quoteToken/line message id từ sentMessages, không ghi lỗi gửi tin. 409 thiếu sentMessages: vẫn thành công, ghi log error và báo Chatwork room LOW (chống lặp 60 giây theo bot).
- Request chạy lại sau rate limit: nhóm tin LINE đã nhận ở lượt trước (bằng reply hoặc push) không gửi lại, vẫn tính là thành công và giữ quoteToken/capture của lượt trước. Nhóm lỗi thật vẫn gửi lại như cũ.
- Log: mọi dòng lỗi/retry của push có retryKey. 409 log x-line-request-id và x-line-accepted-request-id. Thành công sau retry (trong vòng, sau refresh token, sau hàng đợi) log x-line-request-id kèm key. Các dòng 'Retry after refresh token', '#retryPushRequestToQueue->add', '#checkError' có in key. Gửi thường thành công ngay thì không log thêm.

Bug automation Test Studio:
- Bug #6455 đã sửa (commit linect-service@b59387cced80): Request chạy lại sau 429 giờ bỏ qua nhóm LINE đã nhận ở lượt trước (kể cả nhóm gửi bằng reply), nên tin 01..05 không bị push gửi lại. quoteToken và capture của lượt trước được giữ, message_line_capture không còn trùng.
- Bug #6456 đã sửa (commit linect-service@b59387cced80): Lượt 200 sau refresh token và sau hàng đợi 429 giờ log 'success after retry' kèm x-line-request-id và retryKey. Các dòng 'Retry after refresh token' và '#retryPushRequestToQueue->add' có in key.

File đã sửa (java-job):
  .../sns/line/helper/RequestSentTemplateToUser.java | 21 +++++++++++++
  .../java/sns/line/helper/SentMessageHelper.java    | 30 ++++++++++++++-----
  .../line/models/base/apiservice/ILineService.java  |  3 +-
  .../models/base/apiservice/MessageResponse.java    |  5 ++++
  src/main/java/sns/line/models/line/LineModel.java  | 34 ++++++++++++++++++----
  5 files changed, 80 insertions(+), 13 deletions(-)

Đánh giá ảnh hưởng — Rủi ro thấp: Chỉ đổi luồng retry (thêm header, nhánh 409, bỏ qua nhóm đã nhận khi chạy lại) và log; không đổi DB hay cấu hình. Nhánh gửi thường không đổi hành vi; đã kiểm bằng harness mock có kiểm chứng ngược.
- Mọi luồng gửi tin của job qua SentMessageHelper (broadcast, scenario, sending schedule, delay, event, action, postback, resend message_error): trạng thái gửi, messages_v2s, quoteToken, message_line_capture, message_error.
- Nhánh reply: reply thường không đổi; reply token sai thì chuyển sang push có key; nhóm đã reply thành công không bị gửi lại khi request chạy lại.
- Hàng đợi retry rate limit và retry sau refresh token: dùng lại key, bỏ qua nhóm đã nhận. Cần kiểm không trùng tin và không mất tin (nhóm chưa gửi vẫn được gửi).
- Đếm free plan / success count: 409 và nhóm được bỏ qua tính là thành công, nên tin đã tới không được hoàn slot free_send_count.
- Chatwork room LOW: thêm loại tin '409 without sentMessages'; tin 'Retry limit_exceeded MAX TIME' có thêm danh sách key.

Migration / thay đổi dữ liệu: không có (đã kiểm diff).

Recover dữ liệu: Không cần recover — Code bản 1 mới bàn giao để test, chưa lên production, nên chưa có dữ liệu thật nào bị ảnh hưởng. Đường trùng reply + 429 đã có từ trước ticket, và tin đã giao thì không thu hồi được.

Lưu ý khi deploy:
- Chỉ deploy module job, không có migration hay cấu hình. Sau deploy theo dõi log '#sendPushMessageV2->409', 'skip accepted chunk' và Chatwork LOW khoá 'push_409_no_sent_*'.

Việc cần người làm thêm (ngoài phạm vi task):
- Module callback (nhánh release-callback-*) cũng gọi push mà không có X-Line-Retry-Key; nên mở ticket riêng.
- Ops vẫn cần tìm nguyên nhân kết nối từ server job tới LINE bị đóng từ 18/11.
- Ở #46496 cần trả lời khách về các tin trùng đã gửi; các tin này không thu hồi được.
- Tester chạy lại Test Studio bug #6455 và #6456 trên bản mới.
- Module callback (họ release-callback-*) cũng push LINE không có X-Line-Retry-Key: cần ticket riêng nếu muốn chống trùng ở luồng callback.
- Nhánh release-t09-2026 thiếu dependency converter-jackson trong build.gradle nên compileJava fail trên máy sạch: đội release nên bổ sung chính thức.
- Bộ test của repo có SmsSenderTest gửi SMS Twilio thật và LineModelTest đọc DB: nên tách hoặc mock để chạy được gradle test an toàn.
- Module callback (nhánh release-callback-*) cũng gọi push LINE mà không có X-Line-Retry-Key; cần ticket riêng nếu muốn chống trùng ở callback.
- Sau deploy, theo dõi log '#sendPushMessageV2->409', 'skip accepted chunk' và Chatwork LOW khoá 'push_409_no_sent_*' để xác nhận LINE trả 409 đúng tài liệu.

Điểm cần test:
- Kịch bản #6455: postback có reply token, 6 tin; reply 200, push nhóm 2 trả 429 rồi 200. Mỗi tin chỉ được nhận 1 lần, message_line_capture có 6 dòng, tin 01..05 vẫn có quoteToken.
- Broadcast 10 tin (2 nhóm push), nhóm 2 trả 429 rồi 200. Lượt chạy lại không gửi nhóm 1 và có log 'skip accepted chunk'; nhóm 2 dùng lại key cũ.
- Kịch bản #6456: 401 rồi 200 sau refresh token, và 429 rồi 200 sau hàng đợi. Log có request id của lượt 200 kèm đúng retry key; dòng 'Retry after refresh token' và '#retryPushRequestToQueue->add' có key.
- Gửi thường không retry: không có thêm log mới.
- Hồi quy bản 1: 409 có và không có sentMessages, mất kết nối rồi retry cùng key, reply thường.
- compileJava pass.
- #6455: postback có reply token, 6 tin; reply 200, push nhóm 2 trả 429 rồi 200. Mỗi tin LINE nhận 1 lần, message_line_capture có 6 dòng, tin 01..05 vẫn có quoteToken, log có 'skip accepted chunk 0'.
- Broadcast 10–15 tin (2–3 nhóm push), nhóm 2 trả 429 rồi 200. Lượt chạy lại không gửi nhóm 1, nhóm 2 dùng lại key cũ, nhóm 3 gửi bình thường.
- Nhóm 1 lỗi thật (vd 400) và nhóm 2 bị 429: lượt chạy lại vẫn gửi lại nhóm 1 như hành vi cũ.
- #6456: 401 rồi 200 sau refresh token, 429 rồi 200 sau hàng đợi. Log 'success after retry' có x-line-request-id của lượt 200 kèm đúng retryKey; 'Retry after refresh token' và '#retryPushRequestToQueue->add' có key.
- Hồi quy bản 1: 409 có/không sentMessages, cắt kết nối rồi retry cùng key, reply thường; gửi thường không có log mới.
- Bot free plan: tin nhận 409 hoặc nhóm được bỏ qua tính là đã gửi (không hoàn slot free_send_count).
- Ở lượt chạy lại sau 429, nhóm gửi lần đầu cũng có dòng 'success after retry'. Đây là hành vi đã biết, không phải lỗi.

Branch: ai_studio_fixbug_46511
- linect-service: ai_studio_fixbug_46511 (nhánh gốc release-t09-2026 @64df8e4507b5, commit b59387cced8054f83c22bcf0ed2c06d4e7fc52e2)
```
