# 01 — Bug Task từ khách hàng

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#47653 — [CSV管理] 書き出し名（管理用）: chặn ký tự đặc biệt chưa đúng + lỗ command injection & trùng file zip khi export` |
| Module / Màn hình | CSV管理 (tạo / sửa / sao chép CSV) — ô `書き出し名（管理用）` (`csv_name`); job export `php artisan handle:export_csv` (`HandleExportCsv.php`, `HandleExportCsv2.php`) |

## Mô tả bug (bản dịch tiếng Việt)

> Ticket do **AI Reader** tự phát hiện qua rà code (không phải khách hàng báo lỗi cụ thể) — không có "Tái hiện bug" theo nghĩa 1 ca lỗi khách gặp. Mô tả dưới đây là nguyên văn mục "1. Hiện trạng" từ Redmine (đã là tiếng Việt, giữ nguyên thuật ngữ JP + đường dẫn code).

Trường 書き出し名（管理用） (`csv_name`) ở màn tạo / sửa / sao chép CSV có các lỗi sau:

1. **FE chặn quá rộng:** cấm 32 ký tự ASCII đặc biệt, kể cả `-` `_` `(` `)`. Do đó người dùng không đặt được các tên thông dụng như `list_2026`, `A-B`.
   Code: `public/js/csv_management/create_download_file.js:347`
2. **BE không validate ký tự:** `CsvManagementController@saveFilter` không kiểm tra ký tự, nên gọi API trực tiếp vẫn lưu được tên có ký tự nguy hiểm.
3. **`cleanString` sót ký tự:** hàm này sót `\` `;` `` ` `` `'` và ký tự điều khiển (xuống dòng, tab).
   Code: `HandleExportCsv.php:436`, `HandleExportCsv2.php`
4. **Command injection:** nhánh zip chạy `exec('chmod -R 0777 ' . $zip_file)` mà không escape (`HandleExportCsv.php:387`). Tên chứa `` ` `` hoặc `;` có thể chạy lệnh tuỳ ý trên server.
5. **Trùng file zip:** tên zip là `{tên đã clean}.zip`, không kèm id (`HandleExportCsv.php:386, 404`). Hai CSV có tên khác nhau nhưng giống nhau sau khi clean (ví dụ `売上 2026` và `売上_2026`) sẽ ghi đè lên nhau, và người dùng tải nhầm dữ liệu của CSV khác.

> Nội dung "2. Nội dung sửa" (quy tắc regex mới, cách sửa `cleanString`/`exec`/tên zip), "3. Test case" (9 case gợi ý của AI Reader), "4. Ảnh hưởng", "5. Cần kiểm tra thêm" (đường tạo CSV qua MCP) của Redmine — đã gộp vào `03-dev-impact.md` (phần Nguyên nhân / Cách fix / Đánh giá ảnh hưởng, lấy từ journal Dev Studio mới nhất).

## Steps to reproduce

<!-- Không có — lỗi phát hiện qua rà code, không phải 1 ca cụ thể khách gặp. Xem 5 điểm "Hiện trạng" ở trên để tái hiện bằng cách nhập ký tự tương ứng vào ô 書き出し名（管理用）. -->

1.
2.
3.

## Expected result

- Ô `書き出し名（管理用）` chỉ cấm đúng 15 ký tự: `\ / : * ? " < > | ; ` ' $ & .` — không cấm `- _ ( ) ! @ # % ^ { } [ ] , = + ~` và ký tự toàn độ rộng.
- `CsvManagementController@saveFilter` validate cùng quy tắc, vi phạm trả **422** kèm message cấm ký tự (không chỉ chặn ở FE).
- `cleanString` (cả 2 command `HandleExportCsv` / `HandleExportCsv2`) loại đủ 15 ký tự cấm + `#` `%` + ký tự điều khiển; khoảng trắng (kể cả toàn độ rộng) đổi thành `_`.
- Không còn gọi `exec()` khi chmod file zip (dùng `chmod()` PHP thuần, sau khi đã tạo file) → chặn command injection.
- Tên file zip có hậu tố `_{id}` → 2 CSV cùng bot có tên giống nhau sau khi clean không ghi đè nhau.

## Actual result

- FE cấm 32 ký tự (quá rộng, chặn cả `-` `_` `(` `)`).
- BE `saveFilter` không validate ký tự → gọi API trực tiếp vẫn lưu được tên nguy hiểm.
- `cleanString` sót `\` `;` `` ` `` `'` + ký tự điều khiển.
- `exec('chmod -R 0777 ' . $zip_file)` không escape tên file → command injection.
- Tên zip không có id → 2 CSV cùng bot trùng tên sau khi clean ghi đè file zip của nhau.

## Ảnh / video / log đính kèm

- [ ] Có screenshot
- [ ] Có video
- [ ] Có log / request-response

<!-- Attachments (0) — Redmine #47653 không có file đính kèm. -->

## Ghi chú thêm của Leader

- Ticket loại **Bug tester production** do **AI Reader** tự phát hiện qua rà code (không phải khách hàng report) — mức độ nghiêm trọng cao nhất là **command injection** (mục 4), cần test kỹ nhánh zip.
- Môi trường: không ghi rõ môi trường phát hiện cụ thể (đây là code review, áp dụng mọi môi trường có code cũ: dev/local/staging/prd).
- Trạng thái Redmine hiện tại: **Đang fix**, có 2 lần Dev handoff (11/12 14:06 và 11/12 17:08) trên branch `ai_studio_fixbug_47653`.
- ⚠️ **Bug con phát sinh trong lúc test**: **#47687** — job Java `java-job HandleExportCsvTask.cleanString` (:519-523) bỏ cả `! @ ^ ( ) { } ,` (ký tự ticket này cho phép), khác với `cleanString` PHP đã sửa đúng. Dev **không sửa** trong ticket #47653 (TungKS 11/12 quyết không thêm module job) → Leader cần quyết tách/liên kết #47687 sang ticket riêng của module job. **Không fail ticket #47653 vì #47687.**
- ⚠️ **Nghi vấn phạm vi chưa khớp mô tả**: Redmine mục 2 "Nội dung sửa" + mục 4 "Ảnh hưởng" đều nói sửa **cả `HandleExportCsv` và `HandleExportCsv2`**, nhưng `diffStat` (Studio `task_get_context`) + "File đã sửa" ở mọi journal Dev **chỉ liệt kê `HandleExportCsv.php`**, KHÔNG có `HandleExportCsv2.php`. Cần hỏi lại Dev trước khi chốt TC cho `HandleExportCsv2`.
- Mục "5. Cần kiểm tra thêm" của Redmine nêu: đường tạo CSV qua **MCP** (`create_csv`) — nếu không đi qua `saveFilter` thì cần thêm validate riêng. Chưa thấy Dev xác nhận đã kiểm hoặc sửa nhánh này trong các journal.
- Task **đã có bộ TC trên MCP LME TEST STUDIO** (task #721, round 1, 40 TC — 34 do AI viết, 6 do `haodtb@mcp`) — xem `04-tc-list.md` (fetch từ Studio vì Redmine không có "Link TCs"). Trạng thái hiện tại: 32 pass / 1 fail (`NEW-1`, gắn ticket bug con #47687) / 3 skip / 4 chưa chạy, toàn bộ chạy ở env `local` (0 TC ở `prd`/`staging`) → **RULE-08**: không kết luận được hành vi liên quan job/media/file-system chỉ từ local.
- Automation Studio đã dừng chờ người (2 lần bàn giao) — giao tester trên Redmine.

## Dữ liệu định danh ca lỗi

<!-- Không có ca lỗi cụ thể (bot_id / friend / thời điểm) — lỗi phát hiện qua rà code tĩnh, không gắn với 1 case khách hàng. -->

## Journal / note từ Redmine (nguyên văn)

**Journal #168562 — Dev Studio — 2026-12-11:**
```
Dev Studio · Nguyên nhân & hướng sửa

Nguyên nhân:
Tên 書き出し名（管理用） chỉ được validate ở FE, và regex FE cấm quá rộng (create_download_file.js:347). saveFilter không kiểm ký tự. cleanString của HandleExportCsv sót `\ ; ` '` và ký tự điều khiển, rồi tên được ghép thẳng vào exec('chmod -R 0777 ' . $zip_file) (HandleExportCsv.php:387) gây command injection. Tên zip `{tên}.zip` không có id (:386, :404) nên các CSV cùng bot có tên giống nhau sau khi clean sẽ ghi đè file zip của nhau.

Hướng sửa:
- D-1 FE create_download_file.js: regex isValidInput chỉ cấm 15 ký tự, giữ nguyên message; bump ?v r2→r3 ở blade
- D-2 CsvManagementController@saveFilter: validate csv_name bằng cùng regex, trả 422 {success:false,msg,message} với message FE hiện tại
- D-3 HandleExportCsv::cleanString: \s+ thành _, bỏ 15 ký tự cấm, # % và ký tự điều khiển
- D-4 HandleExportCsv nhánh zip: bỏ exec, chmod() sau close có file_exists, tên zip và file_name_new thêm _{id}
```

**Journal #168585 — Dev Studio — 2026-12-11:**
```
Dev handoff — 11/12 14:06 · nhánh ai_studio_fixbug_47653

Nguyên nhân:
Tên 書き出し名（管理用） chỉ được validate ở FE, và regex FE cấm quá rộng (create_download_file.js:347). saveFilter không kiểm ký tự. cleanString của HandleExportCsv sót `\ ; ` '` và ký tự điều khiển, rồi tên được ghép thẳng vào exec('chmod -R 0777 ' . $zip_file) (HandleExportCsv.php:387) gây command injection. Tên zip `{tên}.zip` không có id (:386, :404) nên các CSV cùng bot có tên giống nhau sau khi clean sẽ ghi đè file zip của nhau.

Nội dung thay đổi:
- Màn CSV管理 tạo / sửa / sao chép: tên quản lý được dùng `- _ ( ) ! @` v.v.; chỉ cấm `\ / : * ? " < > | ; ` ' $ & .` (alert giữ message cũ).
- API POST /ajax/csv-management/save-filter: tên chứa ký tự cấm hoặc không phải chuỗi → 422 kèm message, không lưu.
- Job handle:export_csv: tên file csv/zip bỏ thêm `\ ; ` '`, `#`, `%` và ký tự điều khiển; mọi khoảng trắng (cả toàn độ rộng) đổi thành `_`.
- Job handle:export_csv: file zip (export nhiều trang) đặt tên `{tên}_{id}.zip`; bỏ lệnh shell chmod, thay bằng chmod của PHP chạy sau khi zip đã được tạo.

File đã sửa (php-web):
  app/Console/Commands/HandleExportCsv.php           |  16 ++-
  app/Http/Controllers/CsvManagementController.php   |   9 ++
  public/js/csv_management/create_download_file.js   |   3 +-
  .../csv_management/create_download_file.blade.php  |   2 +-
  tests/Feature/CsvManagementNameCharTest.php        | 144 +++++++++++++++++++++
  5 files changed, 167 insertions(+), 7 deletions(-)

Đánh giá ảnh hưởng — Rủi ro thấp: Thay đổi nhỏ, khoanh trong màn CSV管理 và job export CSV, đã có test feature. Chỉ tên file sinh ra là thay đổi và file sẽ được tạo lại ở lần export kế tiếp.
- Chống trùng tên #33333 trong saveFilter: kiểm tra ký tự mới chạy trước bước chống trùng — cần test hồi quy cả tạo, sửa và sao chép.
- Bản ghi CSV cũ có tên chứa ký tự cấm: export và 最新情報に更新 vẫn chạy; sửa hoặc sao chép thì phải đổi tên.
- Tải CSV (downloadCsv, link ở màn danh sách): file_name_new của zip đổi sang dạng có _{id}; kiểm tải được cả từ server media.
- Tên file csv lẻ cũng đổi theo cleanString mới (dùng chung hàm).
- Job Java HandleExportCsvTask (nếu đang bật) vẫn dùng cleanString cũ — không đổi trong bản này.

Migration / thay đổi dữ liệu: không có (đã kiểm diff).

Recover dữ liệu: Không cần recover — Lỗi không làm hỏng cột nghiệp vụ nào. File csv/zip là dữ liệu dẫn xuất, tạo lại được bằng 最新情報に更新. Trên DB bản sao (tới 2026-06-08) không có cặp CSV nào dùng chung zip và không có tên chứa ký tự shell ASCII (5 dòng khớp đều là ký tự toàn độ rộng).

Lưu ý khi deploy:
- JS create_download_file.js đã bump ?v=r3, không cần xoá cache thủ công.
- Restart tiến trình supervisor `php artisan handle:export_csv` để nạp code mới.

Việc cần người làm thêm (ngoài phạm vi task):
- Chạy câu SQL chỉ đọc trong thiết kế (mục Dữ liệu đã hỏng/recover) trên production để tìm các CSV cùng bot dùng chung một zip; nếu có thì sau deploy bấm 最新情報に更新 cho các CSV đó.
- Báo CS: bản ghi CSV cũ có tên chứa ký tự cấm (vd `.`) phải đổi tên khi sửa hoặc sao chép.
- Module job (java-job HandleExportCsvTask): cập nhật cleanString cho giống bản PHP mới.
- Dọn các file zip cũ (tên không có _{id}) bị mồ côi trên đĩa media (tuỳ chọn).

Điểm cần test:
- Tạo CSV tên `list_2026`, `A-B`, `売上(新)`, `売上!2026`, `．／：` → lưu được, export và tải về OK.
- Tên chứa từng ký tự `\ / : * ? " < > | ; ` ' $ & .` (cả `v1.2`, `.abc`) → hiện alert, không lưu; kiểm ở cả màn tạo, sửa và sao chép.
- Gọi thẳng `POST /ajax/csv-management/save-filter` với `csv_name` chứa `/`, `` ` ``, `;`, `.` → 422, `msg` là message cấm ký tự, không ghi DB; `csv_name[]=x` → 422, không ra 500.
- Tên có dấu cách (`売上 2026`, cả dấu cách toàn độ rộng) → file `売上_2026_{id}_{ngày}.csv` tải được.
- 2 CSV cùng bot `売上 2026` và `売上_2026`, đủ người để ra zip (nhiều trang) → 2 zip riêng `売上_2026_{id1}.zip` và `売上_2026_{id2}.zip`, mỗi CSV tải đúng dữ liệu của mình; lần export đầu (chưa có zip) không lỗi, trạng thái về 30.
- Bản ghi cũ có tên chứa `.`, `/`, `"` → bấm 最新情報に更新 → export OK, các ký tự đó bị bỏ khỏi tên file.
- Mở sửa hoặc sao chép bản ghi cũ có tên chứa `.` → lưu bị alert; đổi tên thì lưu được.
- Tên có `#`, `%`, `!`, `(` → lưu OK; file export bỏ `#` `%`, giữ `!` `(`; nút tải mở đúng file (cả khi file nằm ở server media).
- Hồi quy chống trùng tên #33333: tạo trùng tên trong cùng bot vẫn bị chặn; sửa bản ghi giữ nguyên tên vẫn lưu được.

Branch: ai_studio_fixbug_47653
- sns-line: ai_studio_fixbug_47653 (nhánh gốc release_step_20261209 @a9a568307363, commit b5d3d0b08044b6ddd77ee5b86bd30354f8c89157)
```

**Journal #168702 — Dev Studio — 2026-12-11:**
```
Automation Test Studio dừng chờ người (automation bị chặn, cần người — đề xuất sửa testcase chờ người duyệt trên Test Studio áp hoặc bác): giao tester trên Redmine, không chờ automation đạt. Lần bàn giao 11/12 14:06 @b5d3d0b08044 chuyển sang chờ test.
```

**Journal #168848 — Dev Studio — 2026-12-11:**
```
Dev Studio · Nguyên nhân & hướng sửa

Nguyên nhân:
Bug #47687: trên lme2-dev, CSV do job Java java-job HandleExportCsvTask.cleanString (:519-523) tạo. Regex [!/@#$%^&*(),.?":{}|<>] của hàm này bỏ cả ! @ ^ ( ) { } , là những ký tự ticket cho phép. cleanString của php-web (D-3) đã giữ đúng các ký tự này. Phần job nằm ngoài phạm vi task (TungKS 11/12 không thêm module job).

Hướng sửa:
- D-1 Regex FE tên CSV theo ticket (đã làm ở b5d3d0b080, giữ nguyên)
- D-2 Validate BE saveFilter trả 422 (đã làm ở b5d3d0b080, giữ nguyên)
- D-3 Sửa cleanString HandleExportCsv (đã làm ở b5d3d0b080, giữ nguyên)
- D-4 Zip bỏ exec, chmod sau close, tên zip kèm _{id} (đã làm ở b5d3d0b080, giữ nguyên)
```

**Journal #168851 — Dev Studio — 2026-12-11:**
```
Dev handoff — 11/12 17:08 · nhánh ai_studio_fixbug_47653

Nguyên nhân:
Bug #47687: trên lme2-dev, CSV do job Java java-job HandleExportCsvTask.cleanString (:519-523) tạo. Regex [!/@#$%^&*(),.?":{}|<>] của hàm này bỏ cả ! @ ^ ( ) { } , là những ký tự ticket cho phép. cleanString của php-web (D-3) đã giữ đúng các ký tự này. Phần job nằm ngoài phạm vi task (TungKS 11/12 không thêm module job).

Không có commit mới so với lần bàn giao trước (11/12 14:06): nhánh giữ nguyên commit đã bàn giao.

Nội dung thay đổi:
- CSV管理 → tạo/sửa/sao chép: ô 書き出し名（管理用）cho phép thêm ! @ # % ^ ( ) { } [ ] , - _ = + ~ và khoảng trắng; chỉ cấm \ / : * ? " < > | ; ` ' $ & .
- API POST /ajax/csv-management/save-filter: tên chứa ký tự cấm (hoặc không phải chuỗi / UTF-8 hỏng) trả 422 với thông báo ký tự đặc biệt.
- Job php artisan handle:export_csv: tên file csv/zip đổi khoảng trắng thành _, bỏ ký tự cấm, # % và ký tự điều khiển; tên zip có hậu tố _{id}; chmod chạy bằng PHP sau khi tạo zip.

Bug QA con:
- #47687 không đổi code — Cần leader quyết: Lỗi do job Java java-job HandleExportCsvTask.cleanString (module job) bỏ ! @ ^ ( ) { } ,; bản sửa web giữ đúng các ký tự này khi export bằng PHP. TungKS (11/12) không thêm module job vào #47653 ⇒ leader chuyển/liên kết bug này sang ticket riêng của module job.

File đã sửa (php-web):
  app/Console/Commands/HandleExportCsv.php           |  16 ++-
  app/Http/Controllers/CsvManagementController.php   |   9 ++
  public/js/csv_management/create_download_file.js   |   3 +-
  .../csv_management/create_download_file.blade.php  |   2 +-
  tests/Feature/CsvManagementNameCharTest.php        | 144 +++++++++++++++++++++
  5 files changed, 167 insertions(+), 7 deletions(-)

Đánh giá ảnh hưởng — Rủi ro thấp: Thay đổi gói trong màn CSV管理 và exporter PHP, có test hồi quy 34 ca. Phần quy tắc tên ở job Java chưa đồng bộ là hạn chế đã biết.
- CsvManagementController@saveFilter dùng chung cho tạo, sửa và sao chép: kiểm tra 3 luồng và kiểm trùng tên #33333.
- create_download_file.js (đổi cache bust thành ?v=r3): cần kiểm các validate khác trên màn tạo CSV.
- Link tải CSV (downloadCsv) đọc file_name_new: bản export mới có đường dẫn zip _{id}; bản cũ giữ đường dẫn cũ.
- Job Java HandleExportCsvTask (module job) không đổi: tên file ở môi trường dùng job Java vẫn theo quy tắc cũ.

Migration / thay đổi dữ liệu: không có (đã kiểm diff).

Recover dữ liệu: Không cần recover — Chỉ tên file export bị thiếu ký tự; nội dung CSV và csv_management.csv_name vẫn đúng. Lần export kế tiếp sẽ tạo lại file theo cleanString lúc đó.

Lưu ý khi deploy:
- File JS đã đổi cache bust sang ?v=r3, không cần thao tác thêm.

Việc cần người làm thêm (ngoài phạm vi task):
- Mở ticket riêng cho module job (java-job HandleExportCsvTask.cleanString :519-523) để đồng bộ regex với PHP; liên kết/chuyển #47687 sang ticket đó.
- Dọn zip cũ mồ côi (tên không có _{id}) trong thư mục media csv/{bot_id}/ nếu cần dung lượng.
- Chạy SQL kiểm production: các csv_management có name chứa ký tự cấm mới, để báo khách đổi tên khi sửa/sao chép.

Điểm cần test:
- Tạo mới CSV với tên chứa ký tự được phép (! @ # % ^ ( ) { } [ ] , - _ = + ~ khoảng trắng, tiếng Nhật): lưu thành công, mở lại thấy đúng nguyên văn.
- Tạo/sửa/sao chép CSV với tên chứa một trong \ / : * ? " < > | ; ` ' $ & . : FE báo lỗi, không lưu.
- Gọi thẳng POST /ajax/csv-management/save-filter với tên chứa ký tự cấm: trả 422, message ký tự đặc biệt, không tạo bản ghi.
- Tên trùng trong cùng bot vẫn bị chặn như #33333 (sau bước kiểm ký tự).
- Môi trường export bằng PHP (php artisan handle:export_csv): tên file csv/zip giữ ký tự được phép, khoảng trắng (kể cả toàn độ rộng) thành _, bỏ # % và ký tự cấm; zip có hậu tố _{id}; tải về được.
- Hai CSV cùng bot có tên giống nhau sau làm sạch: hai zip khác nhau, không ghi đè.
- Lần export đầu (zip chưa tồn tại) không lỗi; quyền file zip 0777.
- Bản ghi cũ có tên chứa ký tự cấm: vẫn hiển thị/tải được; khi sửa/sao chép phải đổi tên.
- Môi trường dùng job Java: tên file vẫn mất ! @ ^ ( ) { } , — hạn chế đã biết (#47687), không fail ticket này.

Branch: ai_studio_fixbug_47653
- sns-line: ai_studio_fixbug_47653 (nhánh gốc release_step_20261209 @a9a568307363, commit b5d3d0b08044b6ddd77ee5b86bd30354f8c89157)
```
