# 03 — Đánh giá ảnh hưởng từ Dev

> ⚠️ Redmine **không có** section "Đánh giá ảnh hưởng" theo format chuẩn (Description để trống) — nội dung dưới đây được **tổng hợp (compile) từ 10 journal "Dev Studio"** (13 journal, 10 có nội dung — các journal thuần đổi status bị bỏ), tích luỹ qua 6 vòng bàn giao (v1 → v6, 25/11 → 26/11). Mỗi vòng sau giữ nguyên các mục D-x của vòng trước (ghi "giữ nguyên") và chỉ thêm/thay mục mới — bảng dưới đây là **trạng thái CUỐI CÙNG** (sau vòng v6, commit `4f1953359748f221e47944f845cbe40dffd7a160`), không phải bản dịch 1 journal đơn lẻ.

## Thông tin

| Trường | Giá trị |
|---|---|
| Dev phụ trách | `Nga Vũ Thị (NgaVT)` — assignee Redmine + assignee task Studio #622 |
| Commit / Pull Request | `<không có link PR>` — chỉ có commit hash trên nhánh (xem Branch) |
| Branch | `ai_studio_implement_46666` (gốc `release_step_20261106 @4f76031af4d8`, commit cuối `4f1953359748f221e47944f845cbe40dffd7a160`) |
| Ngày submit đánh giá | `2026-11-26` (vòng cuối 13:14, journal #158746) |
| Auto-filled | `2026-11-27 by /new-task` |

## Tester verify (chỉ khi auto-fill từ Redmine)

- [ ] **Tester verify auto-fill chính xác** — ⚠️ nội dung này được AI **tổng hợp/compile** từ 10 journal rải qua 6 vòng, KHÔNG phải 1 section "Đánh giá ảnh hưởng" viết sẵn — Tester/Leader bắt buộc đọc lại journal gốc (xem `01-bug-task.md`, hoặc toàn bộ 13 journal trên Redmine #46666) trước khi tick.

---

## 1. Nguyên nhân

**Mục tiêu chính (không phải bug):** giảm traffic MySQL giữa web PHP trên contapo và MySQL primary ở Leaseweb (đã vượt ngưỡng 24 TB/tháng) bằng cách bật nén giao thức zlib cho connection DB **mặc định** (qua biến `DB_COMPRESS`, mặc định tắt).

**Bug phụ phát sinh khi test trên 友だちリスト** (không liên quan tới nén DB, đa số là lỗi có sẵn trên base từ 2022):

| Bug | Nguyên nhân | Kết luận |
|---|---|---|
| #6600 | `searchSimple` gọi `searchFormAll` nhưng không đưa biến `page` về 1 → tìm/lọc mới khi đang ở trang ≥2 vẫn gửi `page` cũ, kết quả ít hơn 1 trang → trang rỗng. Lỗi có từ 2022–2023. | **Đã sửa** (v3) |
| #6601 | Nút `#exportCsv` trên 友だちリスト bị comment từ commit 207c36bdae (22/11/2022). | **Không phải bug** — CSV bạn bè xuất qua CSV管理 (job Java tạo file, không phụ thuộc DB_COMPRESS) |
| #6636 | Cờ `is_searching` (mở nút クリア) chỉ được set khi có điều kiện `絞込み` — hàm `searchFormAll` không set cờ khi chỉ có từ khoá. | **Đã sửa** (v4) |
| #6637 | Hệ quả của quy định dự án: fix bug/task nhỏ không bump version JS trong `config/sns-line.php`. | **Không phải bug** |
| #6638 | Chỉ có title, chưa có bước tái hiện; code chọn bạn (checkbox/全選択/theo điều kiện) không bị task sửa. | **Không tái hiện được** — giữ nguyên hành vi base |
| #6643 | Cờ `is_searching` chỉ được BẬT THÊM (không bao giờ tính lại từ đầu) → xoá từ khoá/bỏ hết điều kiện rồi tìm lại thì nút vẫn mở. Nhóm "hoặc" còn ghi đè kết quả nhóm "và". | **Đã sửa** (v5) |
| #6644 | Hệ quả #6643 — từ khoá chỉ có khoảng trắng (kể cả toàn góc) cũng không khoá được nút. | **Đã sửa** (v5, cùng fix #6643) |
| #6662 | Ô「…全員を選択」nằm trong khối `v-if` nên được tạo SAU khi list load xong; event binding lúc DOM ready không bám được. Lỗi có từ 11/2022. | **Không sửa** — NgaVT quyết định không sửa trong ticket này |
| #6670 | CSV管理 cố ý cấm ký tự đặc biệt (gồm `_`) trong tên quản lý (`isValidInput`, từ commit 4f5d37faaa 23/12/2025); task không chạm phần này. | **Không phải bug** |

## 2. Cách fix

| Mã | Nội dung | Vòng |
|---|---|---|
| D-1 | Thêm option nén cho connection `mysql` mặc định trong `config/database.php`: `(PHP_VERSION_ID >= 80400 ? \Pdo\Mysql::ATTR_COMPRESS : \PDO::MYSQL_ATTR_COMPRESS) => (bool) env('DB_COMPRESS', false)`, bọc trong `array_filter(...)`. | v1 |
| D-2 | Test unit `tests/Unit/DatabaseMysqlCompressOptionTest.php` (106 dòng, mới) — kiểm options khi `DB_COMPRESS` không đặt/`false`/`true` + không có deprecated warning. | v1 |
| D-3 | Không sửa code — chỉ ghi kết luận #6601 "không phải bug". | v2 |
| D-4 | `public/js/friendlist/modal_filter_v2.js` — đặt `modal.page = 1` khi bắt đầu tìm/lọc mới trong `searchSimple` (fix #6600). | v3 |
| D-5 | Đồng bộ ô phân trang (vuejs-paginate) theo `current_page` server trả về. | v3 |
| D-6 | (Bản đầu, **đã bị D-9 thay thế**) chỉ BẬT THÊM cờ `is_searching` khi có từ khoá — còn lỗi #6643/#6644. | v4 (superseded) |
| D-7 | Không sửa code — trả lời #6637 "không bump version theo quy định dự án". | v4 |
| D-8 | Không sửa code — trả lời #6638 "không tái hiện được". | v4 |
| D-9 | **Thay D-6** — Tính lại cờ "đang tìm" (mở/khoá nút クリア + dòng mô tả điều kiện) **mỗi lần** tìm/lọc mới: mở khi có từ khoá hoặc điều kiện (AND/OR/cả hai), khoá khi không còn gì. Sửa cả bug nhóm "hoặc" ghi đè nhóm "và". | v5 (fix #6643, #6644) |
| D-10 | Không sửa code — trả lời bug Test Studio sau khi sửa D-9 (#6636 re-verify). | v5 |
| D-12 | Không sửa code — trả lời #6662 (không sửa), #6636 (xác nhận đã sửa), #6670 (không phải bug). | v6 |

**File đã sửa — trạng thái cuối cùng (cumulative, nhánh `ai_studio_implement_46666`):**

```
config/database.php                              |   4 +
public/js/friendlist/modal_filter_v2.js          |  11 ++-
resources/views/basic/friendlist/index.blade.php |   2 +-
tests/Unit/DatabaseMysqlCompressOptionTest.php   | 106 +++++++++++++++++++++++
4 files changed, 121 insertions(+), 2 deletions(-)
```

## 3. Đã check và sửa các function sử dụng đến function/data vừa sửa

| # | Function / File | Thay đổi (nếu có) | Lý do |
|---|---|---|---|
| 1 | Connection `mysql` mặc định (`config/database.php`) — dùng bởi toàn app (web, API, ajax, command, queue) | Thêm option nén (điều kiện `DB_COMPRESS`) | Connection dùng chung toàn app — Dev xác nhận không đổi kết quả query, chỉ thêm option PDO |
| 2 | Connection `DB_REPLICATE_*` / `DB_PACKAGE_*` (ProxySQL local) / `DB_OVH_*` | Không đổi | Ngoài phạm vi (không qua Internet tới Leaseweb) |
| 3 | `modal_filter_v2.js` — dùng chung ở **62 màn** (gửi hàng loạt, template, rich menu...) | Chỉ hành vi reset `page=1` khi `検索`; cờ nút クリア CHỈ hiển thị ở 友だちリスト | Dev đã check: các màn khác dùng chung file JS này không bị đổi hành vi — "cần thử nhanh một hai màn khác" (Dev tự ghi là follow-up, chưa verify hết 62 màn) |
| 4 | Shorten `CollectController` (`/l`, `/s`, `/sl`) | Không đổi code | Phần lớn truy vấn qua connection `mysql_url` → KHÔNG được nén; chỉ model khác (Buttons, ImageMapItems) dùng connection mặc định mới được nén khi bật |
| 5 | Queue worker / Artisan command dùng connection mặc định | Không đổi code, nhưng cần `php artisan queue:restart` sau khi đổi `.env` | Worker/command chạy lâu chỉ nhận cấu hình mới sau khi restart |

---

## 4. Đánh giá ảnh hưởng

### 4.1. List function bị ảnh hưởng

| # | Function / API / Module | File | Mức độ ảnh hưởng | Ghi chú |
|---|---|---|---|---|
| F1 | Connection `mysql` mặc định (toàn app — web/API/ajax/command/queue trên contapo) | `config/database.php` | Direct | Chỉ có hiệu lực khi `DB_COMPRESS=true`; mặc định tắt → deploy không đổi hành vi |
| F2 | `searchSimple()` / `searchFormAll()` — tìm từ khoá & lọc `絞込み` trên 友だちリスト | `public/js/friendlist/script.js`, `modal_filter_v2.js` | Direct | Fix #6600: reset `page=1` khi tìm/lọc mới |
| F3 | Pagination component (vuejs-paginate) trên 友だちリスト | `modal_filter_v2.js`, `index.blade.php` | Direct | Đồng bộ `current_page` server trả về |
| F4 | Cờ `is_searching` → trạng thái nút 「クリア」 + dòng mô tả điều kiện trên 友だちリスト | `modal_filter_v2.js` | Direct | Fix #6636/#6643/#6644: tính lại mỗi lần tìm/lọc (không chỉ bật thêm) |
| F5 | File JS bộ lọc `絞込み` dùng chung ở 62 màn khác (gửi hàng loạt, template, rich menu...) | `modal_filter_v2.js` | Indirect | Logic `検索→page=1` áp dụng chung; cờ nút クリア chỉ hiển thị ở 友だちリスト. Dev chưa verify hết 62 màn |
| F6 | Shorten redirect (`/l`, `/s`, `/sl` qua `CollectController`) | — | Indirect | Phần lớn qua `mysql_url` → KHÔNG được nén; model khác (Buttons, ImageMapItems) dùng connection mặc định → ĐƯỢC nén khi bật |
| F7 | Queue worker / Artisan command dùng connection mặc định (vd `revenue:aggregate_*`) | — | Direct (khi bật nén) | Cần `php artisan queue:restart` sau khi đổi `.env`, không thì vẫn chạy connection cũ (không nén) mà không báo lỗi |
| F8 | Chọn bạn qua nhiều trang / 全選択 / chọn theo điều kiện (`use_query`) — #38892 | `modal_filter_v2.js` | Indirect | Dev xác nhận harness cho kết quả giống base: giữ lựa chọn khi chuyển trang/sắp xếp, xoá khi tìm mới — KHÔNG bị task sửa |

### 4.2. List data bị update khi fix bug

| # | Data (table.column / key / collection) | Thao tác | Ghi chú |
|---|---|---|---|
| D1 | `config/database.php` → `connections.mysql.options` | UPDATE (code, thêm 1 option điều kiện) | Option chỉ xuất hiện khi `DB_COMPRESS=true` (do `array_filter`) |
| D2 | `.env` của 2 app trên contapo (`DB_COMPRESS=true`) | UPDATE (vận hành, **sau deploy**, do Infra/Ops làm — không phải code) | Leaseweb không đặt hoặc đặt `false`. Thứ tự: shorten trước, theo dõi 1–2h, rồi step |
| D3 | Không có migration DB / schema change | — | Dev xác nhận "kết quả query không đổi" |
| D4 | Log Laravel kênh `deprecations` | Không được phép có entry mới liên quan `MYSQL_ATTR_COMPRESS` | Điều kiện Đạt/Không đạt khi test trên PHP 8.5 |

### 4.3. List tính năng bị ảnh hưởng (dựa vào 4.1 + 4.2)

| # | Tính năng / Màn hình | Suy ra từ | Nguy cơ regression |
|---|---|---|---|
| T1 | Mọi request/API/ajax/command/queue dùng connection DB mặc định trên contapo | F1, D1, D2 | Medium — rủi ro chính là vận hành (quên `queue:restart`, MySQL không cho `zlib` → nén bị bỏ qua **không báo lỗi**) |
| T2 | 友だちリスト (danh sách bạn bè): phân trang, tìm từ khoá, lọc `絞込み`, nút 「クリア」, chọn bạn qua nhiều trang/全選択/theo điều kiện, mở màn từ CSV管理/trả lời/lịch hẹn/rich menu/phân tích chéo kèm bộ lọc có sẵn | F2, F3, F4, F8 | High — nhiều TC regression cần verify (A7–A21 theo điểm cần test của Dev) |
| T3 | 62 màn khác dùng chung `modal_filter_v2.js` (gửi hàng loạt, template, rich menu...) | F5 | Low — Dev tự nhận "cần thử nhanh một hai màn", CHƯA verify hết |
| T4 | Shorten redirect `/l`, `/s`, `/sl` | F6 | Low — không được nén (qua `mysql_url`) nhưng vẫn cần verify route hoạt động bình thường khi `DB_COMPRESS=true` |
| T5 | Xuất CSV bạn bè qua CSV管理 (thay thế nút `#exportCsv` đã comment — #6601) | D (liên quan #6601) | Low — không phụ thuộc `DB_COMPRESS`, dùng để kiểm thay |
| T6 | Queue worker / command tổng hợp (vd `revenue:aggregate_*`) | F7 | Medium — nếu quên `queue:restart`, worker chạy connection cũ (không nén) mà không có lỗi — cần TC kiểm sau khi đổi `.env` |

---

## Leader xác nhận trước khi giao TCs

- [ ] Mục 1 (nguyên nhân) rõ ràng, đủ chi tiết để viết TC verify fix
- [ ] Mục 2 (cách fix) có thể trace về code
- [ ] Mục 3 đã check đủ caller (hỏi Dev nếu nghi ngờ sót — đặc biệt 62 màn dùng chung `modal_filter_v2.js` Dev CHƯA verify hết)
- [ ] Mục 4.1 không thiếu function (so với mục 3)
- [ ] Mục 4.2 không thiếu data (đặc biệt: cache, log, export file)
- [ ] Mục 4.3 cover được cả **happy path lẫn edge case** của tính năng
- [ ] Nếu có điểm nghi vấn → đã hỏi lại Dev trước khi member viết TC
