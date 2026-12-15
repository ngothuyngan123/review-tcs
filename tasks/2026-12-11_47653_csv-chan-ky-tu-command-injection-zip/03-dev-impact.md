# 03 — Đánh giá ảnh hưởng từ Dev

> ⚠️ Redmine #47653 **không có section "Đánh giá ảnh hưởng" đúng khung 4 mục** (1./2./3./4.1/4.2/4.3) trong Description — Description chỉ có "1. Hiện trạng" + "2. Nội dung sửa" + "3. Test case" + "4. Ảnh hưởng" + "5. Cần kiểm tra thêm" (do **AI Reader** viết, không phải Dev). Nội dung dưới đây được **ghép từ journal Dev Studio mới nhất** (#168585 "Dev handoff" 14:06 + #168851 "Dev handoff" 17:08, không có commit mới giữa 2 lần) + `dev_impact`/`spec_delta`/`requirements` đọc từ **MCP LME TEST STUDIO** (`task_get_context`, task #721) để bổ sung.
> Diff code thật **CÓ** (`spec_delta.diffAvailable=true`, `diffStrategy=stat` — chỉ có diffstat, không có nội dung diff dòng).
> ⚠️ **Nghi vấn chưa chốt**: Redmine mục 2/4 nói sửa cả `HandleExportCsv` **và** `HandleExportCsv2`, nhưng `diffStat` + "File đã sửa" ở mọi journal chỉ liệt kê `HandleExportCsv.php` — **không có** `HandleExportCsv2.php`. Studio tự ghi nhận nghi vấn này ở `REQ-010` (risk High). Cần hỏi lại Dev trước khi chốt TC cho `HandleExportCsv2`.
> ⚠️ **Bug con #47687** (job Java `HandleExportCsvTask.cleanString` chưa đồng bộ regex) — Dev xác nhận **không sửa** trong ticket này, Leader cần quyết tách ticket riêng. Không tính vào impact 4.1-4.3 của #47653.

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | Dev Studio (assignee Redmine: `-`, không gán cụ thể) |
| Commit / Pull Request | `<chưa có link PR>` — branch `ai_studio_fixbug_47653` (gốc `release_step_20261209` @`a9a568307363`, commit `b5d3d0b08044b6ddd77ee5b86bd30354f8c89157`) |
| Branch | `ai_studio_fixbug_47653` |
| Ngày submit đánh giá | 2026-12-11 (journal #168851, 17:08 — bản mới nhất) |
| Auto-filled | 2026-12-11 by `/new-task` (nguồn: journal Redmine #168562/#168585/#168848/#168851 + MCP LME TEST STUDIO task #721 `task_get_context`, KHÔNG phải Section B chuẩn) |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — đọc lại 4 journal Dev Studio ở `01-bug-task.md` + xác nhận nội dung ghép dưới đây đủ 4 mục, không sót impact, đặc biệt nghi vấn `HandleExportCsv2.php` và bug con #47687.

---

## 1. Nguyên nhân

Từ journal #168562/#168585 (giữ nguyên qua #168851):

Tên `書き出し名（管理用）` chỉ được validate ở FE, và regex FE cấm quá rộng (`create_download_file.js:347`, cấm 32 ký tự ASCII kể cả `-` `_` `(` `)`). `CsvManagementController@saveFilter` không kiểm ký tự → gọi API trực tiếp vẫn lưu được tên nguy hiểm. `cleanString` của `HandleExportCsv` sót `\` `;` `` ` `` `'` và ký tự điều khiển, rồi tên được ghép thẳng vào `exec('chmod -R 0777 ' . $zip_file)` (`HandleExportCsv.php:387`) gây **command injection**. Tên zip `{tên}.zip` không có id (`:386, :404`) nên các CSV cùng bot có tên giống nhau sau khi clean sẽ ghi đè file zip của nhau.

Nguyên nhân bug con **#47687** (không thuộc phạm vi fix của #47653): trên lme2-dev, CSV do job Java `java-job HandleExportCsvTask.cleanString` (`:519-523`) tạo. Regex `[!/@#$%^&*(),.?":{}|<>]` của hàm này bỏ cả `! @ ^ ( ) { } ,` — là những ký tự ticket #47653 cho phép. `cleanString` của php-web (D-3) đã giữ đúng các ký tự này, nhưng job Java không được sửa trong ticket này.

## 2. Cách fix

Từ journal #168851 (bản mới nhất, không đổi commit so với #168585):

- **D-1 — FE `create_download_file.js`**: regex `isValidInput` chỉ cấm đúng **15 ký tự**: `\ / : * ? " < > | ; `` '` `$` `&` `.`; cho phép thêm `! @ # % ^ ( ) { } [ ] , - _ = + ~` và khoảng trắng (kể cả toàn độ rộng). Giữ nguyên message alert hiện tại. Bump cache-bust `?v=r2→r3` ở blade (`create_download_file.blade.php`).
- **D-2 — BE `CsvManagementController@saveFilter`**: validate `csv_name` bằng cùng regex D-1 (hoặc tên không phải chuỗi / UTF-8 hỏng) → trả **422** `{success:false, msg, message}` với message giống FE, **không lưu DB**. Validate chạy **trước** bước chống trùng tên #33333.
- **D-3 — `HandleExportCsv::cleanString`** (chỉ sửa 1 command, xem cảnh báo `HandleExportCsv2` ở trên): `\s+` → `_`; bỏ 15 ký tự cấm (D-1) + `#` `%` + ký tự điều khiển (`\x00-\x1F`). Dùng chung cho tên file csv lẻ và tên file nền của zip.
- **D-4 — nhánh zip của `HandleExportCsv`**: bỏ `exec('chmod -R 0777 ...')`; thay bằng `chmod($zip_file, 0777)` (PHP thuần) chạy **sau khi** đóng file zip + check `file_exists`. Tên zip và `file_name_new` thêm hậu tố `_{id}` → `{tên đã clean}_{id}.zip`.

**Việc KHÔNG làm (ngoài phạm vi, Dev tự nêu)**:
- Không sửa job Java `HandleExportCsvTask.cleanString` (bug con #47687).
- Không có migration / đổi schema DB.
- Không cần recover dữ liệu — file csv/zip là dữ liệu dẫn xuất, tạo lại được bằng "最新情報に更新"; `csv_management.csv_name` không đổi giá trị đã lưu.

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | `public/js/csv_management/create_download_file.js:347` | Regex `isValidInput` 32→15 ký tự cấm, cache-bust `?v=r3` | FE là nơi chặn đầu tiên khi user nhập tên |
| 2 | `resources/views/csv_management/create_download_file.blade.php` | Bump `?v=r2→r3` | Nạp JS mới sau deploy, không cần xoá cache tay |
| 3 | `app/Http/Controllers/CsvManagementController@saveFilter` | Thêm validate 15 ký tự, trả 422, chạy **trước** check trùng tên #33333 | Dùng chung cho cả 3 luồng tạo/sửa/sao chép — lớp bảo vệ khi gọi API trực tiếp |
| 4 | `app/Console/Commands/HandleExportCsv.php` (`cleanString` + nhánh zip) | `cleanString` đổi quy tắc loại ký tự; bỏ `exec()`, dùng `chmod()` PHP; tên zip thêm `_{id}` | Chặn command injection + chống đè file zip |
| 5 | `tests/Feature/CsvManagementNameCharTest.php` (mới, 144 dòng) | Test feature cho D-1→D-4 | Dev tự viết test hồi quy kèm bản sửa |

**Chưa xác nhận đã check**: `HandleExportCsv2.php` (Redmine mục 2/4 nói có sửa, nhưng không xuất hiện trong `diffStat` của mọi journal) · job Java `HandleExportCsvTask.cleanString` (xác nhận **không sửa**, bug con #47687) · đường tạo CSV qua MCP `create_csv` (Redmine mục 5 nêu cần kiểm, Dev chưa xác nhận trong journal nào).

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | Validate ký tự tên CSV ở FE (`isValidInput`) | `public/js/csv_management/create_download_file.js` | Direct | Dùng chung cho form tạo/sửa/sao chép (cùng 1 blade/JS) |
| F2 | Validate ký tự tên CSV ở BE (`saveFilter`) | `app/Http/Controllers/CsvManagementController.php` | Direct | Lớp bảo vệ khi gọi API trực tiếp (bỏ qua FE); chạy trước check trùng tên #33333 |
| F3 | Làm sạch tên file csv/zip (`cleanString`) | `app/Console/Commands/HandleExportCsv.php` | Direct | Quy tắc loại ký tự đổi: thêm `#` `%` + ký tự điều khiển, bỏ ít ký tự ASCII hơn so với bản cũ |
| F4 | Tạo quyền file zip (chmod) | `app/Console/Commands/HandleExportCsv.php` (nhánh zip) | Direct | Từ `exec()` sang `chmod()` PHP — chặn command injection |
| F5 | Đặt tên file zip / `file_name_new` | `app/Console/Commands/HandleExportCsv.php` | Direct | Thêm hậu tố `_{id}` — thay đổi hình dạng tên file |
| F6 | Tải CSV/ZIP (`downloadCsv`, link màn danh sách) | (đọc `file_name_new`) | Indirect | Đọc đường dẫn mới có `_{id}`; bản export cũ (trước fix) vẫn giữ đường dẫn cũ |
| F7 | Chống trùng tên CSV trong cùng bot (#33333) | `CsvManagementController@saveFilter` | Indirect | Thứ tự chạy đổi: validate ký tự (F2) chạy **trước** F7 |
| F8 | `HandleExportCsv2.php` (command export thứ 2) | `app/Console/Commands/HandleExportCsv2.php` | **Chưa xác nhận** | Redmine nói có sửa, diffStat không liệt kê — cần hỏi Dev |
| F9 | Job Java `HandleExportCsvTask.cleanString` | (java-job, module khác) | **Không sửa** (xác nhận) | Giữ quy tắc cũ, thiếu `! @ ^ ( ) { } ,` — bug con #47687, ngoài phạm vi |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | `csv_management.csv_name` | Không đổi schema/giá trị đã lưu | Chỉ đổi **quy tắc validate** khi tạo/sửa/sao chép mới; bản ghi cũ giữ nguyên tên (có thể chứa ký tự cấm mới) |
| D2 | File vật lý: file csv lẻ + file zip trên disk/media (`csv/{bot_id}/...`) | File **sinh lại** ở lần export kế tiếp theo quy tắc `cleanString` mới + tên zip có `_{id}` | File export cũ (trước fix) giữ tên cũ trên disk — không convert/migrate; file zip cũ không có `_{id}` sẽ "mồ côi" (Dev đề xuất dọn, tuỳ chọn, ngoài phạm vi) |
| D3 | Quyền file zip (filesystem permission) | UPDATE — từ `exec('chmod -R 0777 ...')` sang `chmod($zip_file, 0777)` PHP, chạy sau khi file đã tồn tại (`file_exists`) | Không còn shell subprocess — chặn command injection |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | CSV管理 — tạo CSV mới (`SCR-CSV-02`) | F1, F2 | High — nếu regex FE/BE lệch nhau thì 1 bên chặn 1 bên không, dữ liệu vào được DB qua API trực tiếp |
| T2 | CSV管理 — sửa CSV đã có | F1, F2, F7 | High — bản ghi cũ có tên chứa ký tự cấm mới: sửa phải đổi tên mới lưu được (behavior change) |
| T3 | CSV管理 — sao chép CSV | F1, F2, F7 | High — validate phải áp dụng y hệt luồng tạo mới, không được bỏ sót |
| T4 | Job export CSV (`php artisan handle:export_csv`) — sinh file csv/zip | F3, F4, F5, D2, D3 | High — đổi cả quy tắc tên file **và** cách set quyền file; ảnh hưởng mọi CSV export sau deploy, kể cả bản ghi cũ |
| T5 | Tải CSV/ZIP (nút tải màn danh sách, `downloadCsv`) | F6, D2 | Medium — phải đọc đúng `file_name_new` mới (`_{id}`); file cũ (trước deploy) vẫn phải tải được bằng đường dẫn cũ |
| T6 | Chống trùng tên CSV cùng bot (#33333) | F2, F7 | Medium — hồi quy: đổi thứ tự check (ký tự trước, trùng tên sau) có thể lộ edge case (vd tên vừa trùng vừa có ký tự cấm → message nào hiện trước?) |
| T7 | `HandleExportCsv2.php` (nếu có đường chạy riêng) | F8 (chưa xác nhận) | **Chưa rõ** — Dev chưa confirm có sửa hay không, Leader cần quyết trước khi viết TC cho command này |
| T8 | Đường tạo CSV qua MCP (`create_csv`) | Redmine mục 5 "Cần kiểm tra thêm" | **Chưa rõ** — chưa có xác nhận của Dev là đã kiểm/sửa validate ở nhánh MCP |
| T9 | Export CSV qua job Java (`HandleExportCsvTask`, môi trường dùng job Java) | F9 | Low (với #47653) / biết trước là bug — tên file vẫn mất `! @ ^ ( ) { } ,` do #47687, **không** regression mới do #47653 |

---

## Ghi chú thêm — `dev_impact` & `requirements` từ MCP LME TEST STUDIO (task #721)

> Bổ sung tham khảo (không thay thế mục 1-4 trên; Studio đã có `diffAvailable=true` nhưng `diffStrategy=stat` nên chỉ có diffstat, không có nội dung diff dòng).

**10 `requirements` Studio đã rút ra** (REQ-001 → REQ-010, dùng làm trục đối chiếu coverage ở BƯỚC 2 của `/review-tc`):

| Req | Tiêu đề | Category | Risk |
|---|---|---|---|
| REQ-001 | Tên quản lý được kiểm đúng trên ba cách lưu (tạo/sửa/sao chép) | ui | High |
| REQ-002 | Server từ chối tên cấm độc lập với trình duyệt (422, check trước trùng tên) | api | High |
| REQ-003 | Các kiểm tra liền kề vẫn giữ đúng hành vi (bắt buộc tên, ≥1 cột, giới hạn 50 ký tự, chống trùng #33333) | validation | Medium |
| REQ-004 | Tên file được làm sạch riêng với tên quản lý (`cleanString` mới, bổ sung `#` `%`) | job | High |
| REQ-005 | Hai định nghĩa cùng tên sau làm sạch có ZIP độc lập (`_{id}`) | job | High |
| REQ-006 | Bản ghi và file cũ tiếp tục sử dụng được (tên cũ có ký tự cấm vẫn tải/export được; sửa/sao chép phải đổi tên) | ui | High |
| REQ-007 | Các đường tải trả đúng file đã xuất (nút tải danh sách + endpoint theo ID, cả khi file đã chuyển sang media) | api | High |
| REQ-008 | Nhánh xuất ZIP dùng thao tác file không qua shell (không `exec`) | job | High |
| REQ-009 | Trình duyệt nhận quy tắc tên mới sau triển khai (cache-bust `?v=r3`, daemon nạp bản mới trước khi nghiệm thu) | ui | Medium |
| REQ-010 | Quy tắc làm sạch áp dụng cả exporter PHP thứ hai (`HandleExportCsv2.php`) — **chưa rõ đã sửa hay chưa, cần Leader quyết** | job | High |

**Trạng thái bộ TC Studio** (task #721, round 1, feature `csv-management`): 40 TC (34 AI viết, 6 `haodtb@mcp`) — 32 pass / 1 fail (`NEW-1`, gắn ticket #47687) / 3 skip / 4 chưa chạy; toàn bộ chạy ở env `local` (0 ở `dev`/`staging`/`prd`) → xem `04-tc-list.md`.

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót) — **đặc biệt hỏi về `HandleExportCsv2.php` và MCP `create_csv`**
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
