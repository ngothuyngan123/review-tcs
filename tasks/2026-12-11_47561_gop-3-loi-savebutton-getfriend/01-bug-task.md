# 01 — Bug Task từ khách hàng

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#47561 — [AI][Bug Exception] Gộp 3 lỗi: TemplateV2Service saveButton() (dòng 673, 851) + ConversationService getFriend() (dòng 211)` |
| Module / Màn hình | Message Template (テンプレート) — lưu template form có nút/panel ảnh (ボタン・カルーセル, qua web `/ajax/template-v2/save-template` và MCP `create-template`/`update-template`/`save-template`); Chat 1:1 (1:1チャット) — danh sách bạn bè `/basic/chat/get-friends` |

## Mô tả bug (bản dịch tiếng Việt)

*Ticket gộp 3 lỗi exception phát hiện ngày 2026-12-10 (gộp từ #47561, #47562, #47563 — do AI Reader tự động phát hiện qua exception log, KHÔNG phải khách hàng báo).*

| # | Chỗ lỗi | Số lần hôm nay |
|---|---|---|
| 1 | TemplateV2Service.php:673 | 11 (hôm qua 1) |
| 2 | TemplateV2Service.php:851 | 7 (bot 234783: 7 template trong 2 giây) |
| 3 | ConversationService.php:211 | 4 |

### 1. TemplateV2Service.php:673 — Save template error khi ảnh bill-item chưa đồng bộ + image_server rỗng

*Phân loại:* php_code_error — *Rủi ro:* high. *Số lần:* hôm nay 11 lần (hôm qua 1 lần) — đang tăng.
*Vị trí:* `app/Services/Templates/TemplateV2Service.php` dòng 672-673, hàm `saveButton()` (branch `release_staging_20261127`).

**Hiện tượng:** MCP lưu template button có ảnh panel (bill-item) → lỗi "Save template error".

**Nguyên nhân:**
- Ảnh vừa upload nằm ở server A, request lưu template lại vào server B trong cùng giây, khi file chưa kịp đồng bộ → `TemplateMediaPath::localImageFile()` trả về `null`.
- Code rẽ sang nhánh dự phòng:
  ```php
  $imageServerPanel = $panel['image_server'] ?? env('URL_SERVER_MEDIA');
  $infoImage = getimagesize($imageServerPanel . $panel['img_path']);
  ```
- `??` chỉ bắt `null`, không bắt chuỗi rỗng. MCP gửi `image_server = ""` → gọi `getimagesize("/ext-media-step/…")` (đường dẫn tương đối, không phải URL) → `false` → throw `width and height empty path` → "Save template error".

**Đề xuất fix (gốc):** đổi thành `!empty($panel['image_server']) ? $panel['image_server'] : env('URL_SERVER_MEDIA')`; rà các chỗ dùng `image_server ?? ...` tương tự (dòng ~535, 706, 713); cân nhắc retry ngắn / lấy ảnh từ media server khi file local chưa có.

**Tái hiện:** Gọi lưu template button có panel ảnh, truyền `image_server: ""` và `img_path` không tồn tại trên server đang xử lý request.

### 2. TemplateV2Service.php:851 — Undefined index flag_open_url_in_browser → 500, để lại template mồ côi

*Phân loại:* php_code_error — *Rủi ro:* high. *Số lần:* hôm nay 7 lần — bot 234783 tạo 7 template trong 2 giây (có vẻ chạy tự động).
*Vị trí:* `app/Services/Templates/TemplateV2Service.php` dòng 851, hàm `saveButton()`.

**Hiện tượng:**
- Client gửi button thiếu key `flag_open_url_in_browser` → lỗi 500 (Undefined index).
- Bản ghi template dạng form đã insert trước đó không được rollback → còn lại template "mồ côi" không có button.

**Nguyên nhân:**
- Dòng 851 đọc `$button['flag_open_url_in_browser']` không có default (các chỗ khác trong file đã dùng `?? null`: dòng 1920, 2163, 2197).
- `DB::beginTransaction()` trong `saveButton()` đang bị comment (dòng 521) → phần ghi template và button không nằm trong transaction.

**Đề xuất fix (gốc):** `$button['flag_open_url_in_browser'] ?? null` (+ rà thêm key cùng khối không có default: `is_setting_url_expired_date`, `date_url_expired_date`, `type_url_schema`, `data_url_schema`, `label_color`, `label_bg`, `bill_type`); bọc ghi template + button trong `DB::transaction`; dọn template mồ côi đã phát sinh; kiểm tra bot 234783 có đang gọi API tự động/spam không.

### 3. ConversationService.php:211 — /basic/chat/get-friends thiếu page → 500

*Phân loại:* php_code_error — *Rủi ro:* medium. *Số lần:* hôm nay 4 lần.
*Vị trí:* `app/Services/ConversationService.php` dòng 211, hàm `getFriend()` — route `GET /chat/get-friends` → `Basic\ChatController@getFriends`.

**Hiện tượng:** Request `get-friends` không có tham số `page` → lỗi 500.

**Nguyên nhân:** Dùng trực tiếp `($request['page'] - 1) * 20`, không có default, không validate.

**Đề xuất fix (gốc):** `$page = max(1, (int) ($request['page'] ?? 1));` hoặc validate `page` là `integer|min:1`, trả 422.

**Liên quan (khác nguyên nhân, KHÔNG thuộc phạm vi fix):** #46933 (lỗi JS phía client cùng endpoint), #45186 (Undefined index filterFriendOrAnd).

## Steps to reproduce

1. (Bug 1) Gọi lưu template button có panel ảnh (bill-item), truyền `image_server: ""`, với `img_path` chưa đồng bộ trên server đang xử lý request (vừa upload ảnh ở server khác trong cùng giây).
2. (Bug 2) Gọi lưu template button, request thiếu key `flag_open_url_in_browser` trong payload button.
3. (Bug 3) Gọi `GET /basic/chat/get-friends` không kèm tham số `page`.

## Expected result

- Bug 1: Lưu thành công nếu ảnh có trên media server (`URL_SERVER_MEDIA`); nếu ảnh không có ở cả local lẫn media server → trả lỗi rõ nghĩa `width and height empty path: <img_path>`, không ném ErrorException thô.
- Bug 2: Lưu thành công, cột `flag_open_url_in_browser` lưu `null` (coi như không bật ブラウザで開く), không mất transaction / không để lại template mồ côi.
- Bug 3: Trả HTTP 200, danh sách trang 1 (20 bạn đầu) thay vì lỗi 500; `page` không hợp lệ (`0`, `abc`) vẫn bị validate chặn như trước.

## Actual result

- Bug 1: "Save template error" (exception `width and height empty path`, ném thô dạng ErrorException thay vì message rõ nghĩa trước khi fix).
- Bug 2: HTTP 500 (Undefined index `flag_open_url_in_browser`); template form đã insert trước đó không rollback → để lại bản ghi "mồ côi" (không name/category_id, không thuộc nhóm nào).
- Bug 3: HTTP 500 khi thiếu `page`.

## Ảnh / video / log đính kèm

- [ ] Có screenshot
- [ ] Có video
- [x] Có log / request-response (log exception + tần suất lỗi/ngày do AI Reader ghi lại trong description; evidence tái hiện JS ở `evidence/repro-47585` theo Dev Studio)

*Không có attachment file trên Redmine (0 attachments).*

## Ghi chú thêm của Leader

- Ticket **gộp 3 lỗi exception tự động phát hiện** (AI Reader, không phải khách hàng báo), tracker "AI detect exception", status hiện tại **Fix done - Đợi test**.
- Quá trình fix trải qua **4 vòng dev handoff** (10/12 11:00 → 14:30 → 15:49 → 17:03), cùng branch `ai_studio_fixbug_47561` (gốc `release_step_20261209 @f619a7600a01`). Mỗi vòng do QA/automation Test Studio phát hiện thêm vấn đề mới, Dev fix tiếp trong CÙNG task — xem đầy đủ ở `03-dev-impact.md` (đã dùng bản handoff cuối cùng, cumulative, làm chuẩn).
- **Phát sinh 2 bug con ngoài 3 lỗi gốc, được Dev tự phát hiện & fix luôn trong task này** (không phải khách báo, do QA Test Studio phản hồi automation):
  - **#47585** — màn chat 1:1, đổi bộ lọc khi đang cuộn tới đáy danh sách → tự tải trang 2 song song với trang 1, trộn dữ liệu bộ lọc cũ vào danh sách mới (lỗi JS có sẵn trên base `release_step_20261209`, KHÔNG do 3 lỗi gốc gây ra, nhưng Dev sửa chung branch này).
  - **#47606** — màn chat 1:1, đổi bộ lọc liên tục trong lúc đang tải → response của lượt tải cũ về muộn vẫn bị nối vào danh sách (cùng nhóm lỗi JS với #47585, lỗi có sẵn trên base).
- **⚠️ Điểm cần Leader xác nhận — #47582 (ambiguous):** ở vòng handoff 14:30 (journal #165062), Dev kết luận #47582 "không đổi code — lỗi có sẵn trên base, #47561 không sửa file này, cần Leader quyết tách ticket riêng". Nhưng ở các vòng SAU (15:49, 17:03) Dev đã sửa chính `chat-v2.js` để fix #47585 + #47606 — cùng triệu chứng "nối response bộ lọc cũ" mô tả ở #47582. **Cần Leader xác nhận #47582 đã được fix gộp qua #47585/#47606 trong task này hay vẫn cần theo dõi riêng.**
- **⚠️ Bug automation #7843 (Test Studio)** — ở vòng 14:30, Dev đánh giá "không thuộc #47561, để sau" (NEW-37/NEW-39 kiểm `chat-v2.js loadFriend()`, lúc đó file ticket chưa sửa). Tuy nhiên ở vòng sau Dev ĐÃ sửa `chat-v2.js` (D-10, D-12). Theo digest Studio (file `04-tc-list.md`), NEW-37 hiện `pass` (gắn ticket #47585) nhưng **NEW-39 hiện `fail`** (gắn ticket #47606) — cần verify lại, có thể do run cũ trước fix D-12/D-13 hoặc do flake.
- 2 bug con khác đã Dev tự sửa & đóng trong cùng task (xem journal, theo Studio là NEW-3/NEW-4 pass): **#47580** (ảnh panel không lấy được ở cả 2 nơi → trả `success=false` kèm message rõ thay ErrorException thô), **#47581** (lưu `tmp_button.image_server = URL_SERVER_MEDIA` thay vì chuỗi rỗng khi ảnh chỉ có trên media server).
- Tần suất lỗi gốc: Bug 1 risk **high** (11 lần/ngày, tăng từ 1 hôm qua); Bug 2 risk **high** (7 lần — bot 234783 nghi chạy script tự động, cần kiểm riêng); Bug 3 risk **medium** (4 lần/ngày).
- Môi trường phát hiện: log exception tự động (Test Studio / AI Reader), KHÔNG phải PRD khách hàng báo.
- **Dọn dữ liệu:** theo Dev, KHÔNG cần recover — các case lỗi đều fail trước khi lưu xong (không có tin gửi sai); riêng template "mồ côi" do Bug 2 (thiếu transaction) cần dọn tay, Dev để lại thành "Việc cần người làm thêm" (xem file 03), chưa làm trong task.

## Dữ liệu định danh ca lỗi

| Mục | Giá trị |
|---|---|
| bot_id | `234783` (Bug 2 — 7 template tạo trong 2 giây, nghi script tự động, Dev đề nghị kiểm riêng) |
| Friend | `<không có — lỗi xảy ra ở bước lưu template / lấy danh sách bạn, chưa gắn friend cụ thể>` |
| Đối tượng cấu hình | Template form (button/panel ảnh — Bug 1 & 2); Danh sách bạn bè màn chat (Bug 3, #47585, #47606) |
| Thời điểm lỗi | `2026-12-10` (exception log rải trong ngày, xem bảng tần suất ở trên) |
| Đối chứng | `<không có — ticket không kèm case chạy đúng cụ thể để so sánh>` |

## Journal / note từ Redmine (nguyên văn)

**Journal #164489 — AI Reader AI Reader — 2026-12-10:**
```
Gộp nội dung #47562, #47563 vào ticket này.
```

**Journal #164544 — Dev Studio — 2026-12-10 (Dev handoff 11:00, nhánh ai_studio_fixbug_47561):**
```
Nguyên nhân:
(1) TemplateV2Service::saveButton dòng 672 dùng `$panel['image_server'] ?? env('URL_SERVER_MEDIA')`; MCP luôn gửi image_server = "" nên khi ảnh panel chưa có trên máy xử lý request, getimagesize() nhận đường dẫn tương đối và ném exception (cùng lỗi ở bản sao ApiTemplateService:1272). (2) Dòng 851 đọc $button['flag_open_url_in_browser'] không có mặc định nên request thiếu khoá bị Undefined array key → 500 (bản sao ApiTemplateService:1428). (3) ConversationService::getFriend dòng 211 đọc thẳng $request['page'] trong khi controller cho phép thiếu page.

Nội dung thay đổi:
- Lưu template form (ボタン/カルーセル) qua web và MCP: khi ảnh panel chưa có trên máy xử lý request và image_server gửi rỗng, hệ thống lấy ảnh qua media server (URL_SERVER_MEDIA) để đo kích thước; trước đây báo lỗi và không lưu được.
- Lưu template form qua MCP broadcast/kịch bản (/api/mobile/save-template): sửa giống mục trên.
- Lưu template form có nút thiếu khoá flag_open_url_in_browser (web và MCP): không còn lỗi 500 / status=false; nút được lưu với flag null (coi như không bật ブラウザで開く).
- Danh sách bạn bè màn chat (/basic/chat/get-friends): request không có page trả trang đầu thay vì lỗi 500.

Đánh giá ảnh hưởng — Rủi ro thấp: Mỗi thay đổi chỉ có tác dụng khi đầu vào rỗng hoặc thiếu khoá (trước đây các trường hợp này đều lỗi); request hợp lệ chạy y như cũ; có test hồi quy, đã kiểm chứng ngược.
- Màn template v2 web /ajax/template-v2/save-template, mọi actionType (template, scenario, sendAll, event, schedule_send): cùng dùng TemplateV2Service::saveButton.
- MCP /api/mobile/create-template, /api/mobile/update-template (TemplateMobileController → TemplateV2Service) và /api/mobile/save-template (ApiTemplateService::saveButton).
- Bảng tmp_button (image_server vẫn lưu như cũ, kể cả chuỗi rỗng) và buttons (flag_open_url_in_browser có thể là null): job gửi tin đọc null an toàn.
- ConversationService::getFriend: chỉ được gọi từ Basic\ChatController::getFriends (màn chat, cuộn tải thêm trang và lọc/tìm kiếm).

Migration / thay đổi dữ liệu: không có (đã kiểm diff).
Recover dữ liệu: Không cần recover — Exception xảy ra trước khi lưu xong nên không có tin nào bị gửi sai.

Việc cần người làm thêm (ngoài phạm vi task):
- Dọn các template form lưu dở (không có name/category_id, không thuộc nhóm nào, kèm tmp_button đầu tiên) do các exception trước đây để lại — làm riêng, cần người duyệt câu lệnh xoá.
- Tìm client đã gọi endpoint web lưu template thiếu khoá flag_open_url_in_browser (bot 234783 tạo 7 template trong 2 giây) để biết client đó còn thiếu khoá nào khác.

Branch: ai_studio_fixbug_47561 (nhánh gốc release_step_20261209 @f619a7600a01, commit 4804dd20a90602b93afa91719484d4b0fe1dd066)
```

**Journal #165062 — Dev Studio — 2026-12-10 (Dev handoff 14:30, nhánh ai_studio_fixbug_47561):**
```
Nguyên nhân:
Bản sửa D-1/D-2 đo ảnh panel qua URL_SERVER_MEDIA khi image_server rỗng, nhưng nhánh ảnh không có trên máy (TemplateV2Service:713, ApiTemplateService:1308) vẫn lưu image_server = "". Màn sửa step và job vì thế lấy ảnh từ host web (#7844). Ngoài ra getimagesize(URL) bị 404 thì Laravel ném ErrorException, nên nhánh báo lỗi 'width and height empty path' không bao giờ chạy (#7845).

Nội dung thay đổi:
- API MCP save-template, create-template, update-template và web save-template (tin パネル・ボタン): panel gửi image_server rỗng thì đo ảnh và lưu image_server theo URL_SERVER_MEDIA, ảnh hiển thị và gửi từ media server.
- Cùng các API đó: ảnh panel không có cả trên máy lẫn media server thì báo lỗi 'width and height empty path: <img_path>' thay cho lỗi PHP thô.
- Lưu template có nút thiếu khoá flag_open_url_in_browser không còn lỗi 500, cột lưu null.
- Màn 1:1チャット, API get-friends: request thiếu page trả trang đầu thay vì lỗi 500.

Bug QA con:
- #47580 đã sửa: create-template: ảnh panel không lấy được thì giờ trả success=false với thông báo 'width and height empty path: …', không còn ErrorException thô.
- #47581 đã sửa: Lưu qua API với image_server rỗng giờ lưu tmp_button.image_server = URL_SERVER_MEDIA (host đã dùng để đo ảnh), nên ảnh panel hiện ở màn sửa ステップ配信 và khi gửi.
- #47582 không đổi code — Cần leader quyết: Lỗi ở frontend chat-v2.js loadFriend(): client nối response của bộ lọc cũ. Server trả đúng từng bộ lọc. Lỗi có sẵn trên base release_step_20261209, ticket #47561 không sửa file này. Leader cần quyết có tách thành ticket riêng hay không.

Bug automation Test Studio:
- Bug #7843 để sau: Không thuộc #47561. NEW-37/NEW-39 kiểm chat-v2.js loadFriend(), file ticket không sửa. Màn chat luôn gửi page, còn D-5 chỉ thêm mặc định page=1 khi thiếu. Server trả đúng từng bộ lọc (all/unconfirm/confirm, 20 dòng mỗi lần); client nối các response cũ (guard #45228). Lỗi có sẵn trên base, cần ticket riêng.
- Bug #7844 đã sửa: Nhánh ảnh không có trên máy giờ lưu image_server = URL_SERVER_MEDIA khi client gửi rỗng, nên ảnh hiện ở màn sửa step.
- Bug #7845 đã sửa: Đo ảnh qua URL bằng @getimagesize: ảnh không tải được thì ném 'width and height empty path: …', create-template trả success=false với thông báo này. NEW-4 giữ nguyên kỳ vọng.

Recover dữ liệu: Không cần recover — Bản sửa gây ra trạng thái này chưa phát hành (chỉ có trên nhánh task).

Việc cần người làm thêm (ngoài phạm vi task):
- Mở ticket riêng cho lỗi frontend 1:1チャット (chat-v2.js loadFriend): đổi bộ lọc nhanh khi đang tải thì danh sách nối response cũ (guard #45228 không chặn) — lỗi có sẵn trên base (#7843/#47582).
- Dọn template dở do các lần lưu lỗi trước bản sửa (saveButton không có transaction, rule F35) nếu cần.

Branch: ai_studio_fixbug_47561 (nhánh gốc release_step_20261209 @f619a7600a01, commit 4848861eff7dac5fc8c9e63aac44710b129c3c6a)
```

**Journal #165209 — Dev Studio — 2026-12-10 (Dev handoff 15:49, nhánh ai_studio_fixbug_47561):**
```
Nguyên nhân:
Lỗi có sẵn trên base ở chat-v2.js. Handler cuộn #list_friend2 (:1102-1109) không kiểm isFetching, nên khi đổi bộ lọc trong lúc danh sách đang cuộn ở đáy, list bị xoá kéo theo sự kiện cuộn. is_more_friend vẫn là true của bộ lọc cũ nên trang 2 được tải song song với trang 1 và có thể đứng đầu danh sách. Đã tái hiện trên Chromium bằng đúng đoạn code này (evidence/repro-47585).

Nội dung thay đổi:
- Màn 1:1チャット (danh sách bạn bè): đổi bộ lọc nhanh, lọc tag, xoá lọc hoặc tìm kiếm khi đang ở đáy danh sách không còn tự tải trang 2 song song, nên danh sách luôn bắt đầu từ trang 1. Trong lúc đang tải, cuộn tới đáy sẽ bị bỏ qua.
- Lưu template form (web /ajax/template-v2/save-template và MCP create/update/save-template): panel có ảnh không nằm trên máy mà image_server rỗng giờ lưu image_server = URL_SERVER_MEDIA thay vì lỗi 500.
- Lưu template form: nút thiếu khoá flag_open_url_in_browser được lưu với giá trị null thay vì lỗi 500.
- Lưu template form: ảnh panel không có ở mọi nơi thì báo lỗi 'width and height empty path' thay cho ErrorException.
- API /basic/chat/get-friends: request thiếu page trả về trang 1 thay vì lỗi 500.

Bug QA con:
- #47585 đã sửa: Handler cuộn của danh sách bạn bè ở màn chat giờ bỏ qua sự kiện cuộn khi danh sách đang tải (!isFetching). Vì vậy, đổi bộ lọc khi đang ở đáy không còn tải trang 2 song song, và danh sách về 「全ての友だち」 bắt đầu lại từ 20 bạn đầu. Đã đổi cache-buster chat-v2.js; nhờ re-test theo đúng các bước.

Đánh giá ảnh hưởng — Rủi ro thấp: Mỗi thay đổi nhỏ và có điều kiện hẹp. Phần JS chỉ thêm một điều kiện vào handler cuộn của một màn, đã kiểm bằng tái hiện trên trình duyệt headless. Phần PHP có test hồi quy và kiểm chứng ngược.
- Mọi lối vào làm mới danh sách bạn bè ở màn chat (filterFriend, filterFriendTag, clearFilter, closeFilterModal, tìm kiếm) và cuộn tải thêm, vì handler cuộn giờ phụ thuộc cờ isFetching.
- Các template đọc buttons/tmp_button.image_server (màn step, job gửi tin Java) với dữ liệu mới URL_SERVER_MEDIA.
- Bảng buttons, cột flag_open_url_in_browser nhận null; job Java coi null là false.
- Template broadcast qua MCP dùng ApiTemplateService (bản sao logic saveButton).

Recover dữ liệu: Không cần recover — Lỗi chỉ ở hiển thị danh sách phía client, không ghi hay làm hỏng dữ liệu.

Lưu ý khi deploy: chat-v2.js đã đổi cache-buster (-47585) nên trình duyệt tự nạp file mới; không cần xoá cache thủ công.

Việc cần người làm thêm (ngoài phạm vi task):
- Template form đã lưu dở do lỗi 500 trước đây (template hoặc nút thiếu dữ liệu) cần được dọn nếu có, theo quyết định ở thiết kế đầu.
- Tester cập nhật testcase NEW-3 của Test Studio (#7854): tmp_button.image_server giờ được lưu bằng URL_SERVER_MEDIA thay cho chuỗi rỗng.

Branch: ai_studio_fixbug_47561 (nhánh gốc release_step_20261209 @f619a7600a01, commit 782e1995fa09b4a21dbdb7cddcee12df12f76210)
```

**Journal #165368 — Dev Studio — 2026-12-10 (Dev handoff 17:03 — bản cuối cùng, nhánh ai_studio_fixbug_47561):**
```
Nguyên nhân:
Trong public/js/chats/chat-v2.js, mỗi lần đổi bộ lọc filterFriend() xoá danh sách rồi gửi request mới mà không huỷ request cũ. loadFriend() nối mọi response vào listFriend mà không kiểm response có thuộc lượt tải hiện tại không. Vì vậy khi đổi bộ lọc liên tục lúc đang tải, response của bộ lọc cũ và response trùng lặp đều vào danh sách. Server trả đúng từng bộ lọc; lỗi có sẵn trên base release_step_20261209.

Nội dung thay đổi:
- Lưu template form (web và MCP): panel có image_server rỗng giờ lấy URL_SERVER_MEDIA để đo và lưu ảnh, không còn lỗi 500
- Lưu template form: nút thiếu flag_open_url_in_browser vẫn lưu được (giá trị null), không còn lỗi 500
- Lưu template form: ảnh không có ở cả local lẫn media server báo lỗi 'width and height empty path' thay cho ErrorException
- API get-friends của màn chat: request thiếu page trả trang 1
- Màn chat: cuộn danh sách bạn bị bỏ qua khi danh sách đang tải, tránh tải trang 2 song song với trang 1 (#47585)
- Màn chat: response của lượt tải cũ về muộn sau khi đã đổi bộ lọc hoặc từ khoá bị bỏ, spinner giữ đến khi request mới nhất về (#47606)
- Màn chat: cache-buster chat-v2.js đổi thành -47606

Bug QA con:
- #47606 đã sửa: chat-v2.js giờ bỏ response và lỗi của lượt tải cũ về muộn (bộ đếm friendListGen tăng khi tải trang 1), và filterFriend giữ spinner khi còn request mới đang tải. Đổi bộ lọc liên tục thì danh sách cuối chỉ có bạn của bộ lọc cuối, không lặp.

Đánh giá ảnh hưởng — Rủi ro thấp: Thay đổi hẹp, có bằng chứng tái hiện trước và sau khi sửa. Phần JS chỉ thêm điều kiện bỏ response cũ, các luồng tải hiện tại vẫn đi qua như cũ.
- TemplateV2Service và ApiTemplateService saveButton: mọi luồng lưu template form/carousel (web, MCP mobile, MCP broadcast)
- Job Java gửi tin đọc tmp_button.image_server/flag_open_url_in_browser: null hoặc URL_SERVER_MEDIA được đọc an toàn
- ConversationService getFriend: mọi nơi gọi /basic/chat/get-friends
- chat-v2.js loadFriend: tất cả lối vào tải danh sách bạn (mở màn, lọc nhanh, lọc tag, xoá lọc, modal lọc, tìm kiếm/pendingTerm, deep link friend_id, cuộn tải thêm)
- Nhánh lỗi loadFriend: báo Chatwork và việc lùi trang khi lỗi tải thêm

Migration / thay đổi dữ liệu: không có (đã kiểm diff).
Recover dữ liệu: Không cần recover — Lỗi chỉ làm sai danh sách hiển thị phía client, không ghi dữ liệu nào; tải lại trang là hết.

Lưu ý khi deploy: Không cần thao tác riêng; cache-buster -47606 bắt trình duyệt tải chat-v2.js mới.

Việc cần người làm thêm (ngoài phạm vi task):
- Dọn các template/nút lưu dở do lỗi 500 trước bản sửa nếu cần (không có nguồn dữ liệu đúng để tự khôi phục).

File đã sửa (php-web):
  app/Services/ConversationService.php               |   4 +-
  app/Services/Templates/ApiTemplateService.php      |   8 +-
  app/Services/Templates/TemplateV2Service.php       |   8 +-
  public/js/chats/chat-v2.js                         |  41 ++++++---
  resources/views/basic/chat/index.blade.php         |   2 +-
  .../ConversationGetFriendDefaultParamsTest.php     |  19 +++-
  tests/Feature/T17BaseHttpTimeoutF62Test.php        |   3 +-
  tests/Feature/TemplateLocalImagePath45251Test.php  | 100 +++++++++++++++++++++
  8 files changed, 162 insertions(+), 23 deletions(-)

Branch: ai_studio_fixbug_47561 (nhánh gốc release_step_20261209 @f619a7600a01, commit daade23b27deaea150e8992ee878497a09f72fb1)
```
