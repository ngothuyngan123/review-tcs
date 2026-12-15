# 01 — Bug Task từ khách hàng

> 2 cách điền file này:
> 1. **Auto-fill từ Redmine** — chạy `/new-task <redmine-id>` → Claude fetch issue qua Redmine REST API (`scripts/redmine_fetch.py`), tạo folder mới + fill các section bên dưới (cùng với `03-dev-impact.md`).
> 2. **Paste tay** — nếu không có Redmine link, member paste nội dung task bug.
>
> File này **chỉ giữ thông tin cần để viết/review TC**. Metadata Redmine (ngày báo cáo, người báo, priority, URL, môi trường phát hiện) tra thẳng trên Redmine khi cần, KHÔNG chép lại vào đây.

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#47617 — [JOB][Import CSV] Chạy tiếp từ dòng đã xử lý khi job restart, không import lại từ đầu` |
| Module / Màn hình | `CSV管理 (csv-management) — Job xử lý file nhập CSV (HandleImportCsvTask), liên quan màn quản lý Import CSV (SCR-CSV-01, module web)` |

## Mô tả bug (bản dịch tiếng Việt)

<!-- Mô tả gốc trên Redmine đã viết bằng tiếng Việt — giữ nguyên văn, không diễn giải lại. -->

**Hiện trạng**
- Khi khởi động, job đưa lại vào hàng đợi các file `csv_filter_upload_history` có `upload_status` là `RUNNING` hoặc `IN_QUEUE` và import lại **từ dòng đầu**.
- Hệ quả:
  - File lớn tốn thời gian chạy lại toàn bộ.
  - **Memo `CSV追加 (...)` bị insert trùng** cho những khách đã import trước khi restart. Tag, friend info, action và status_message chạy lại không bị ghi trùng vì đã có check giá trị cũ.

**Đề xuất** (đã điều chỉnh theo trả lời của Duy NT ở Journal #165417: "Sẽ tự migrate khi release" — phần migration PHP + module web **đã bỏ khỏi phạm vi code của task**, chỉ còn DDL tham chiếu)
1. **DB (DDL tham chiếu, Duy NT tự migrate khi release, KHÔNG thuộc code task):**
   ```sql
   ALTER TABLE csv_filter_upload_history
     ADD COLUMN processed_row INT NOT NULL DEFAULT 0 COMMENT 'Index dòng CSV đã xử lý xong gần nhất (tính cả 2 dòng header), job dùng để chạy tiếp khi restart';
   ```
2. **Job (`HandleImportCsvTask`):**
   - Luôn parse lại 2 dòng header. Dòng dữ liệu có index `<= processed_row` thì bỏ qua.
   - Xử lý xong mỗi lô (100 dòng, kể cả dòng bị skip vì lỗi validate) thì `UPDATE processed_row` theo id; phần lẻ ghi khi xong file.
   - Khi `DONE` thì giữ nguyên `processed_row` để tra cứu sau.
   - Log `#resume csvId=.. từ row ..` khi chạy tiếp.

**Lưu ý release**
- **Phải chạy migration trước khi deploy job, kể cả môi trường test.** Entity có thêm field mà DB chưa có cột thì Hibernate báo lỗi khi load bản ghi → thread lấy hàng đợi chết, toàn bộ import đứng.

## Steps to reproduce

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
- [ ] Có log / request-response

<!-- Redmine #47617 không có attachment. -->

## Ghi chú thêm của Leader

- ⚠️ Ticket tracker là **"Improve nội bộ"**, không phải bug user report — đây là vấn đề kỹ thuật Dev tự phát hiện (restart job gây duplicate memo), nên **không có Steps to reproduce / Expected / Actual** theo khuôn bug report thông thường. TCs nên tập trung verify cách fix (resume đúng vị trí) + regression toàn luồng import CSV, bám theo 4 mục ở `03-dev-impact.md`.
- Status hiện tại: **"Fix done - Đợi test"**. Đã có 1 lượt chạy AI trên MCP LME TEST STUDIO (task #711, Automation Test Studio, lượt #9464, kết quả `pass`, 26/27 TC Đạt, 1 TC `skip`) — xem chi tiết ở `04-tc-list.md`.
- **Rủi ro deploy quan trọng nhất**: cột `processed_row` phải có trên DB (mọi môi trường, kể cả test) **trước khi** deploy module job — nếu thiếu, câu query lấy hàng đợi lúc khởi động lỗi `Unknown column`, toàn bộ import đứng.
- Branch: `ai_studio_implement_47617` (linect-service, nhánh gốc `release-t12-2026` @`b61bd7dfe301`, commit `a57f18cece98ab29e168221929aa1d64ac1ae8ad`).

## Journal / note từ Redmine (nguyên văn)

**Journal #165417 — Dev Studio — 2026-12-10:**

```
Dev Studio · Nội dung thực hiện

Đã cập nhật **bản nháp hiện tại** (tab Thiết kế) theo câu trả lời của Duy NT: 「Sẽ tự migrate khi release」.

**Thay đổi trong bản nháp:**
- Bỏ phần migration PHP khỏi task và không thêm module web. Task chỉ sửa module job.
- Ghi sẵn DDL tham chiếu để người làm migration dùng: `ALTER TABLE csv_filter_upload_history ADD COLUMN processed_row INT NOT NULL DEFAULT 0`.
- Phần rủi ro ghi rõ: cột `processed_row` phải có trên DB trước khi deploy job, kể cả trên môi trường test.

**Phần job giữ nguyên, đủ để thực thi:**
- Entity thêm `processedRow`, đặt `insertable/updatable=false`.
- Repository thêm `updateProcessedRowById`.
- Trong `readFileCSVV2`: thêm biến `rowIndex`, bỏ qua các dòng ≤ processed_row, ghi vị trí sau mỗi dòng và ghi log `#resume`.
- Thêm unit test theo khuôn Proxy repository.

**Rủi ro chính:** nếu job được deploy khi DB chưa có cột, Hibernate lỗi lúc load bản ghi và hàng đợi import đứng lại.

Hướng sửa:
- D-1 Entity CsvFilterUploadHistory thêm processedRow (insertable/updatable=false) và repository updateProcessedRowById
- D-2 readFileCSVV2: rowIndex, bỏ qua dòng ≤ processed_row, markProcessedRow sau mỗi dòng, log #resume, notify Chatwork 1 lần/file khi lỗi
- D-3 Unit test HandleImportCsvTaskResumeTest theo khuôn Proxy repository, lưu log vào evidence/
```

**Journal #165458 — Dev Studio — 2026-12-10:**

```
Dev handoff — 10/12 18:08 · nhánh ai_studio_implement_47617

Tóm tắt:
Job import CSV lưu vị trí dòng đã xử lý vào cột mới `csv_filter_upload_history.processed_row`: cứ 100 dòng ghi 1 lần, phần lẻ ghi khi xong file. Khi job restart, import chạy tiếp từ sau vị trí đã lưu thay vì từ đầu, nên memo `CSV追加` trùng chỉ còn tối đa 100 khách. Điều cần chú ý nhất khi test: kill job giữa file (file > 100 dòng) rồi khởi động lại, kiểm tra log `#resume`, giá trị processed_row và số memo trùng. Cột processed_row phải có trong DB trước khi deploy job.

Nội dung thay đổi:
- Job import CSV (module job): cứ xử lý xong 100 dòng dữ liệu (kể cả dòng thiếu cột hoặc lỗi validate) thì lưu vị trí dòng cuối vào `processed_row`; phần lẻ được lưu khi xong file.
- Job import CSV: khi restart và lấy lại file RUNNING, bỏ qua các dòng có vị trí ≤ processed_row, ghi log `#resume`; nếu processed_row vượt số dòng của file thì gửi Chatwork (room LOW).
- Job import CSV: nếu ghi processed_row bị lỗi thì import vẫn tiếp tục, Chatwork báo 1 lần cho mỗi file.

File đã sửa (java-job):
  .../linedb/entities/CsvFilterUploadHistory.java    |  13 ++
  .../CsvFilterUploadHistoryRepository.java          |   8 +
  .../sns/line/threads/csv/HandleImportCsvTask.java  |  58 +++++
  .../threads/csv/HandleImportCsvTaskResumeTest.java | 235 +++++++++++++++++++++
  4 files changed, 314 insertions(+)

Đánh giá ảnh hưởng — Rủi ro thấp: Thay đổi chỉ nằm trong luồng job import CSV; bản ghi cũ có processed_row=0 thì chạy như trước. Rủi ro chính là deploy job khi DB chưa có cột.
- HandleImportCsvManager (lấy hàng đợi, saveAll khi restart): entity có thêm cột mới, nếu DB chưa có cột thì job không lấy được file import.
- Trạng thái RUNNING/DONE khi startImport save: cột để updatable=false nên không bị đè; cần kiểm tra lại trạng thái file sau import.
- Logic import từng dòng (tag, friend info, memo, status message) và count_user_unconfirm cuối file: không đổi nhưng nằm trong vòng lặp vừa sửa, cần test hồi quy.
- Web màn quản lý import CSV (ajaxInitImportCsvManagement trả toàn bộ bản ghi): response có thêm field processed_row.

Migration / thay đổi dữ liệu:
- [Schema · Trước deploy] Thêm cột processed_row vào bảng csv_filter_upload_history (module web): ALTER TABLE csv_filter_upload_history ADD COLUMN processed_row INT NOT NULL DEFAULT 0;

Lưu ý khi deploy:
- Thêm cột processed_row vào DB trước khi deploy module job (Duy NT tự migrate khi release).

Việc cần người làm thêm (ngoài phạm vi task):
- Trước khi deploy job (cả môi trường test): chạy `ALTER TABLE csv_filter_upload_history ADD COLUMN processed_row INT NOT NULL DEFAULT 0;` (Duy NT tự migrate khi release).

Điểm cần test:
- File > 100 dòng dữ liệu: processed_row trên DB tăng theo bước 100 dòng (101, 201, …); xong file thì processed_row = vị trí dòng cuối.
- File ≤ 100 dòng: chỉ 1 lần UPDATE processed_row khi kết thúc file.
- Kill job giữa một lô rồi khởi động lại: log có `#resume`; chỉ chạy lại các dòng sau lần ghi gần nhất (tối đa 100 dòng), memo `CSV追加` trùng tối đa 100 khách.
- File IN_QUEUE chưa chạy khi restart: chạy từ dòng đầu.
- Dòng thiếu cột / thiếu line_id vẫn được tính vào lô và vào processed_row.
- Lỗi DB khi ghi processed_row: import vẫn chạy hết file, chỉ 1 tin Chatwork cho mỗi file.
- Set RUNNING/DONE và đưa lại vào hàng đợi khi restart không đè processed_row.
- File có cột ステータスメッセージ: count_user_unconfirm vẫn được đếm lại 1 lần cuối file, kể cả khi chạy tiếp.

Branch: ai_studio_implement_47617
- linect-service: ai_studio_implement_47617 (nhánh gốc release-t12-2026 @b61bd7dfe301, commit a57f18cece98ab29e168221929aa1d64ac1ae8ad)
```

<!-- Journal #166113 (chỉ báo "pass ở lượt #9464", không có nội dung điều tra mới) đã bỏ qua theo quy tắc. -->
