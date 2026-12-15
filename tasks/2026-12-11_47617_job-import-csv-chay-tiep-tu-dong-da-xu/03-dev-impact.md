# 03 — Đánh giá ảnh hưởng từ Dev

> 2 cách điền file này:
> 1. **Auto-fill từ Redmine** — chạy `/new-task <redmine-id>` → Claude fetch issue qua Redmine REST API (`scripts/redmine_fetch.py`) rồi parse section "Đánh giá ảnh hưởng", fill các mục bên dưới. Tester verify rồi tick checkbox "Tester verify auto-fill chính xác".
> 2. **Paste tay** — Dev paste nguyên văn đánh giá theo format 4 mục.
>
> **Đây là input QUAN TRỌNG NHẤT** để xác định coverage TCs.

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | `Thanh Duy Nguyen (Duy NT)` |
| Commit / Pull Request | `a57f18cece98ab29e168221929aa1d64ac1ae8ad` (linect-service, không có link PR riêng — tra trên Redmine/branch) |
| Branch | `ai_studio_implement_47617` (nhánh gốc `release-t12-2026` @`b61bd7dfe301`) |
| Ngày submit đánh giá | `2026-12-10` (Journal #165458 — Dev handoff 18:08) |
| Auto-filled | `2026-12-11 by /new-task` |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — chỉ tick khi đã đọc lại Section "Đánh giá ảnh hưởng" từ Redmine và xác nhận đầy đủ 4 mục (nguyên nhân, cách fix, caller đã check, mục 4.1/4.2/4.3 không sót impact).

> ⚠️ **Input gốc KHÔNG đúng khuôn 4 mục chuẩn** (Redmine #47617 chỉ có "Hiện trạng" / "Đề xuất" / "Lưu ý release" trong description + phần "Đánh giá ảnh hưởng" nằm trong Journal #165458, không phải heading riêng trong description). Nội dung dưới đây được ghép từ description + 2 journal + `task_get_context` (Studio task #711, section `dev_impact` + `requirements`) — Tester **bắt buộc đọc lại** trước khi tick checkbox trên.
> ⚠️ **`spec_delta.diffAvailable = false`** trên Studio (git diff không chạy được: không tìm thấy ref `release-t12-2026`) — mục 4 dưới đây là **narrative Dev tự khai** (journal/description), **KHÔNG phải suy từ diff thật**. `/review-tc` BƯỚC 2 chiều (b) phải dùng fallback mục 1+2+3 của file này, không lấy `dev_impact`/`spec_delta` của Studio làm "diff code".

---

## 1. Nguyên nhân

Khi khởi động, job đưa lại vào hàng đợi các file `csv_filter_upload_history` có `upload_status` là `RUNNING` hoặc `IN_QUEUE` và **import lại từ dòng đầu** (không có cơ chế lưu vị trí đã xử lý). Hệ quả:
- File lớn tốn thời gian chạy lại toàn bộ.
- **Memo `CSV追加 (...)` bị insert trùng** cho những khách đã import trước khi restart (memo không có check giá trị cũ nên insert lại vô điều kiện).
- Tag, friend info, action và status_message **không** bị trùng vì các luồng này đã có check giá trị cũ trước khi ghi/chạy action.

## 2. Cách fix

- **DB**: thêm cột `csv_filter_upload_history.processed_row` (INT NOT NULL DEFAULT 0) — index dòng CSV đã xử lý xong gần nhất (tính cả 2 dòng header). Migration do Duy NT tự chạy khi release, **không** thuộc code task (PHP migration + module web đã bỏ khỏi phạm vi task theo Journal #165417).
- **Job (`HandleImportCsvTask.readFileCSVV2`)**:
  - Luôn parse lại 2 dòng header; dòng dữ liệu có index `<= processed_row` thì bỏ qua.
  - Thêm biến `rowIndex`; cứ xử lý xong **lô 100 dòng** (kể cả dòng thiếu cột / lỗi validate, miễn có đếm vào rowIndex) thì `UPDATE processed_row` theo id qua hàm mới `updateProcessedRowById`; phần lẻ (< 100 dòng cuối) ghi khi xong file.
  - Khi `DONE` giữ nguyên `processed_row` để tra cứu sau (entity field `processedRow` đặt `insertable/updatable=false` nên các lần `save()` đổi status RUNNING/IN_QUEUE/DONE không đè giá trị).
  - Log `#resume csvId=.. từ row ..` khi chạy tiếp (resume).
  - Nếu `processed_row` ≥ số dòng của file → bỏ qua toàn bộ dòng, báo Chatwork room **LOW**, file vẫn `DONE`.
  - Nếu ghi `processed_row` lỗi (lỗi DB) → import vẫn tiếp tục chạy hết file, Chatwork báo **EXCEPTION** 1 lần/file, `finally` thử ghi bù.
- Có unit test mới `HandleImportCsvTaskResumeTest` (235 dòng) theo khuôn Proxy repository.

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | `HandleImportCsvManager` (lấy hàng đợi RUNNING/IN_QUEUE lúc job khởi động, `saveAll` khi restart) | Không sửa code, nhưng phụ thuộc cột `processed_row` tồn tại trên DB | Entity có thêm cột mới — DB chưa có cột thì câu query lấy hàng đợi lỗi `Unknown column`, thread lấy hàng đợi chết, **toàn bộ import đứng** |
| 2 | Entity `CsvFilterUploadHistory` (lưu bản ghi RUNNING/IN_QUEUE/DONE) | Thêm field `processedRow`, `insertable/updatable=false` | Đảm bảo `save()` khi đổi trạng thái (start/done) không ghi đè `processed_row` đã lưu trong vòng lặp |
| 3 | Logic import từng dòng trong vòng lặp (tag, friend info, memo `CSV追加`, status message) | Không đổi logic, nhưng nằm trong cùng vòng lặp vừa thêm `rowIndex` | Cần test hồi quy đầy đủ — rủi ro `rowIndex` tính sai làm lệch dữ liệu dòng đang xử lý |
| 4 | `count_user_unconfirm` (file có cột ステータスメッセージ, tính ở `finally` cuối file) | Không đổi | Vẫn đếm lại 1 lần cuối file, kể cả khi chạy tiếp (resume) — không được đếm trùng/thiếu do resume |
| 5 | Web `ajaxInitImportCsvManagement` (EP-11, `CsvManagementController.php`, màn quản lý Import CSV) | Response trả thêm field `processed_row` | Chỉ thêm field, FE hiện không dùng — nhưng cần verify response không vỡ hợp đồng cũ |

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | `HandleImportCsvTask.readFileCSVV2` (đọc + xử lý từng dòng CSV) | `linect-service/.../threads/csv/HandleImportCsvTask.java:565-699,700-749,757-769` | Direct | Thêm `rowIndex`, bỏ qua dòng ≤ `processed_row`, `markProcessedRow` theo lô 100 + cuối file, log `#resume` |
| F2 | `CsvFilterUploadHistoryRepository.updateProcessedRowById` (hàm mới) | `.../repository/CsvFilterUploadHistoryRepository.java:16-19` | Direct | Hàm mới, dùng để ghi tiến độ theo id — 2 file xử lý xen kẽ phải ghi đúng id của mình (REQ-008) |
| F3 | `HandleImportCsvManager` (lấy hàng đợi RUNNING/IN_QUEUE lúc khởi động job) | `.../threads/csv/HandleImportCsvManager.java:28-68` | Indirect | Phụ thuộc cột `processed_row` tồn tại trên DB — thiếu cột → `Unknown column`, toàn bộ import đứng khi khởi động |
| F4 | `ajaxInitImportCsvManagement` (màn quản lý Import CSV, module web, EP-11) | `sns-line/app/Http/Controllers/CsvManagementController.php:605-618,904-930` | Indirect | Response thêm field `processed_row`; FE hiện không dùng |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | `csv_filter_upload_history.processed_row` | MIGRATE (`ALTER TABLE ... ADD COLUMN ... INT NOT NULL DEFAULT 0`) | **Phải có trước khi deploy job, kể cả môi trường test** (REQ-009); Duy NT tự migrate khi release — DDL chỉ là tham chiếu, không thuộc PHP migration của task này |
| D2 | `csv_filter_upload_history` (status RUNNING/IN_QUEUE/DONE, save khi restart) | UPDATE (hành vi save không đổi) | Cột `processed_row` để `updatable=false` nên các lần đổi status không đè giá trị đã lưu (REQ-004) |
| D3 | Memo bạn bè `CSV追加 (...)` (insert theo từng dòng) | Không đổi logic ghi | Oracle theo bản nháp bàn giao (REQ-002, REQ-003): số lần trùng giảm còn **tối đa < 100 khách/lần restart** (bằng số dòng trong lô chưa kịp lưu) thay vì trùng cả phần đã chạy trước đó. ⚠️ **PO CHƯA xác nhận** oracle "lưu theo lô 100" thay cho yêu cầu gốc "lưu mỗi dòng" (ghi chú trực tiếp từ Studio REQ-002) |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | Job Import CSV toàn luồng (tag, friend info, memo, status message, `count_user_unconfirm`) | F1, D3 | High — nằm trong vòng lặp vừa sửa `rowIndex`, rủi ro hồi quy toàn bộ luồng import nếu tính sai vị trí dòng |
| T2 | Resume import sau khi job bị kill / restart (file RUNNING, IN_QUEUE) | F1, F3, D1 | High — mục tiêu chính của task; rủi ro cao nhất là deploy thiếu migration (D1) làm đứng toàn bộ import, không riêng ticket này |
| T3 | Cảnh báo Chatwork khi `processed_row` vượt số dòng file (room LOW) / khi ghi `processed_row` lỗi (EXCEPTION) | F1 | Medium — cơ chế cảnh báo mới, cần verify đúng room + đúng số lần gửi (1 lần/file, không spam) |
| T4 | Màn quản lý Import CSV — danh sách lịch sử nhập (EP-11, module web) | F4 | Medium — chỉ thêm field hiển thị trong response, cần xác nhận không vỡ hợp đồng field cũ (REQ-011) |

---

## Ghi chú bổ sung (từ MCP LME TEST STUDIO — task #711)

<!-- Không thuộc 4 mục chuẩn, nhưng là context quan trọng AI Studio đã tổng hợp từ journal + source code thật (không phải diff) — giữ lại để Leader/Tester đối chiếu. -->

- **`dev_impact` (Studio, narrative — không phải diff)** bổ sung các điểm chưa nêu rõ trong journal gốc:
  - Kill **trước** khi lô đầu được ghi (dưới 100 dòng): `processed_row=0` nên vẫn chạy lại từ đầu như base (không có gì cải thiện ở trường hợp này).
  - Lỗi giữa file (exception): `finally` vẫn ghi phần lẻ rồi set `DONE`, giống hành vi base; `processed_row` phản ánh vị trí **trước** exception.
  - Trường hợp đã xử lý xong file nhưng bị kill **trước khi set `DONE`**: bỏ qua toàn bộ khi resume, **không** báo Chatwork (khác case `processed_row` vượt số dòng file có báo LOW).
  - Log `Row: N` khi chạy tiếp có thể đánh số khác lần chạy đầu: dòng thiếu cột không tăng index ở bản base, còn dòng bị bỏ qua (resume) có tăng → chỉ ảnh hưởng log, không ảnh hưởng nghiệp vụ.
- **11 `requirements` (REQ-001 → REQ-011)** Studio đã trích từ Redmine + journal + source thật (file/dòng cụ thể) + spec `admin/csv-management` — risk `High` cho các REQ thuộc `job`/`data` (REQ-001→009), `Medium` cho `ui`/`api` (REQ-010, REQ-011). Đáng chú ý:
  - REQ-002, REQ-003: oracle "lưu theo lô 100" là **bản nháp bàn giao, PO chưa xác nhận** thay cho yêu cầu gốc "mỗi dòng" — cần hỏi Leader/PO trước khi chốt expected cho TC liên quan.
  - REQ-006: ngưỡng `processed_row` bằng đúng tổng số dòng + trạng thái kết thúc bất thường **cần Leader xác nhận**.
  - REQ-008: 2 file được xử lý xen kẽ bởi worker thật phải lưu đúng tiến độ theo từng mã file, không lẫn tiến độ của file khác.
- Trạng thái AI run: Studio task #711, Automation Test Studio, lượt #9464 — **27 TC, pass 26, skip 1** (TC `NEW-25` — "Không kích hoạt lại action cho dòng đã nhập nhưng chưa lưu tiến độ" — chưa có kết luận test), toàn bộ chạy ở env **local** (0 TC ở dev/staging/prd) → xem `04-tc-list.md`.

---

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót)
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
- [ ] **Riêng task này**: đã quyết định oracle REQ-002/REQ-003 (lưu theo lô 100 vs mỗi dòng) và ngưỡng REQ-006 trước khi member viết/review TC
