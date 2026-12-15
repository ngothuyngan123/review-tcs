# 01 — Bug Task từ khách hàng

## Thông tin cơ bản

| Trường | Giá trị |
|---|---|
| Bug ID / Ticket | `#46666 — Bật nén giao thức MySQL cho web PHP trên contapo` |
| Module / Màn hình | `Cấu hình kết nối DB mặc định (config/database.php) — web PHP step + shorten trên contapo` + phụ: `友だちリスト (Danh sách bạn bè)` — nơi phát sinh các bug phụ khi test |

## Mô tả bug (bản dịch tiếng Việt)

> ⚠️ Redmine Description **để trống** — nội dung yêu cầu gốc nằm trong attachment đính kèm `mysql-compression-php-web.md` (đã tải kèm task, xem đường dẫn ở mục "Ảnh / video / log đính kèm"). Đây **không phải bug cổ điển** mà là **yêu cầu infra/feature** từ team Ops gửi team dev PHP web, ngày 25/11/2026.

Đề nghị team dev thêm tuỳ chọn nén giao thức MySQL (zlib), bật bằng biến môi trường, cho connection DB mặc định của `sns-line-php85` (step) và `lme_shorten/sns-line-php85` (shorten) khi chạy trên contapo-prd. Mục tiêu là giảm 50–70% byte DB đi qua Internet sang primary ở Leaseweb, để traffic tháng của server Leaseweb xuống dưới ngưỡng 24 TB.

**Bối cảnh:** Server Leaseweb (lme-product-leaseweb, 23.81.45.160) đã vượt ngưỡng 24 TB traffic tháng 11 vào ngày 22/11/2026. Nguồn traffic lớn nhất còn lại là app PHP 8.5 chạy trên contapo-prd (109.123.231.152) truy vấn MySQL primary ở Leaseweb qua Internet (`.env` trên contapo đặt `DB_HOST=23.81.45.160`, mỗi request mở kết nối thẳng vào primary, không qua ProxySQL).

**Phạm vi:** Chỉ bật nén cho connection mặc định (`DB_HOST`, đi qua Internet tới Leaseweb primary) trên **contapo**. Các connection `DB_REPLICATE_*`, `DB_PACKAGE_*` (qua ProxySQL local), `DB_OVH_*` — KHÔNG đổi. Cùng mã nguồn chạy trên Leaseweb — KHÔNG đổi (DB local). Áp dụng 2 app: `/var/www/html/sns-line-php85` (step) và `/var/www/html/lme_shorten/sns-line-php85` (shorten). App PHP 7.2 cũ — ngoài phạm vi.

**Cơ chế:** thêm option vào connection `mysql` trong `config/database.php`, điều khiển bằng biến `DB_COMPRESS` (mặc định tắt/false). PHP ≥ 8.4 dùng `\Pdo\Mysql::ATTR_COMPRESS` thay cho `\PDO::MYSQL_ATTR_COMPRESS` (đã deprecated, có thể sinh cảnh báo trong log `deprecations` của Laravel). `.env` trên contapo đặt `DB_COMPRESS=true`; trên Leaseweb không đặt hoặc `false`.

> 📌 **Trong lúc test tính năng nén, Automation Test Studio phát hiện thêm một số bug KHÔNG liên quan tới nén DB nhưng có sẵn trên code base của 友だちリスト (danh sách bạn bè)** — được xử lý luôn trong ticket này (xem chi tiết ở `03-dev-impact.md` mục 1 + Journal cuối dưới đây):
> - **#6600** (đã sửa) — tìm/lọc mới khi đang ở trang ≥2 vẫn gửi `page` cũ → ra trang rỗng.
> - **#6636, #6643, #6644** (đã sửa) — nút 「クリア」 trên 友だちリスト không mở/khoá đúng theo trạng thái tìm kiếm/lọc.
> - **#6601, #6637, #6670** — không phải bug (giải trình ở Journal).
> - **#6638, #6662** — không sửa trong ticket này (#6638 chưa tái hiện được; #6662 Leader NgaVT quyết định không sửa, lỗi có sẵn từ 2022).

## Steps to reproduce

**Tính năng nén DB** — không phải "bug" để tái hiện, mà là cấu hình cần verify theo 2 trạng thái (xem chi tiết điểm cần test ở `03-dev-impact.md`):
1. `DB_COMPRESS` không đặt hoặc `false` → hành vi/log phải giống hệt trước khi có task.
2. `DB_COMPRESS=true` + reload php-fpm → `SHOW SESSION STATUS LIKE 'Compression'` trên connection mặc định phải trả `ON`; kết quả query/màn hình không đổi; log không có cảnh báo deprecated.

**Bug phụ #6600 (đã sửa)** — để tester đối chứng regression:
1. Bot có > 200 bạn bè, mở 友だちリスト, chuyển sang trang 2.
2. Tìm bằng từ khoá (vd `圧縮友だちテスト`) hoặc lọc bằng `絞込み` → bấm `検索`.

## Expected result

- (#6600) Kết quả hiện từ trang 1, ô phân trang đánh dấu đúng trang 1 — không ra trang rỗng.
- (#6636/#6643/#6644) Nút 「クリア」 mở khi vừa tìm/lọc có từ khoá hoặc điều kiện; khoá lại khi xoá hết từ khoá/điều kiện rồi tìm lại.

## Actual result (trước khi fix)

- (#6600) Request vẫn gửi `page=2`; nếu tổng kết quả < 1 trang thì hiện trang rỗng.
- (#6636) Tìm chỉ bằng từ khoá → nút 「クリア」 vẫn khoá (không mở).
- (#6643/#6644) Xoá từ khoá/bỏ hết điều kiện rồi tìm lại → nút 「クリア」 vẫn giữ trạng thái mở cũ (không tự khoá lại); từ khoá chỉ có khoảng trắng cũng không khoá được nút.

## Ảnh / video / log đính kèm

- [x] Có log / request-response (trong journal) — không có screenshot/video đính kèm trên Redmine.

Attachment:
- mysql-compression-php-web.md (8472 bytes) — https://redmine.melonglobal.net/attachments/download/42753/mysql-compression-php-web.md (nội dung chính đã chép vào mục "Mô tả bug" ở trên; bản đầy đủ tải lại từ link này)

## Ghi chú thêm của Leader

- **Môi trường phát hiện / áp dụng**: thay đổi chỉ có tác dụng trên **contapo** (step + shorten); **Leaseweb KHÔNG đổi** (DB local tại đó) — đây là điều kiện tiên quyết quan trọng khi dựng env test, KHÔNG test nén trên Leaseweb.
- Ticket có **6 lượt bàn giao "Dev handoff"** trên Redmine (Studio đếm `handoffs=4`) từ Dev Studio (AI), tích luỵ fix qua các vòng; nhánh `ai_studio_implement_46666` (gốc `release_step_20261106 @4f76031af4d8`), **commit cuối `4f1953359748f221e47944f845cbe40dffd7a160`**.
- Task đã có sẵn **task Studio #622** (type `fix-bug`, pipeline `done-ai`, `aiResult=pass`) với **32 TC AI sinh**: 30 pass / 2 skip (chưa có kết luận) — xem `04-tc-list.md` (fetch từ Studio, BƯỚC 6b vì Redmine không có "Link TCs"). Môi trường đã chạy: `local` (15 TC) + `staging` (17 TC) — **0 TC trên `prd`** → cần lưu ý RULE-08 (bill tiền/media/domain/job không kết luận từ local-staging) khi review.
- Theo quy định dự án (`project-context/rules/5dc009e3.md` mục 1), fix bug/task nhỏ **không bump version JS** trong `config/sns-line.php` — đội release tự bump khi deploy. Tester cần **hard-reload (Ctrl+Shift+R)** trước khi test lại các bug JS trên 友だちリスト.
- Bug **#6662** và **#6638** KHÔNG được sửa trong ticket này (để lỗi có sẵn / chưa đủ bước tái hiện) — không đề xuất TC fail cho 2 case này, chỉ TC xác nhận "không tái hiện / giữ hành vi base" nếu cần.
- Phần vận hành (bật `DB_COMPRESS=true` trên `.env` contapo, kiểm `zlib` trên MySQL primary, đo traffic) là việc của **Infra/Ops**, ngoài phạm vi code — Dev chỉ chịu trách nhiệm phần code + test cấu hình.

## Journal / note từ Redmine (nguyên văn)

> Ticket có 13 journal (toàn bộ từ `Dev Studio`, các bản bàn giao tích luỵ v1 → v6). Chỉ chép 2 journal cuối (đại diện trạng thái cuối cùng — các bản trước đã được gộp/thay thế, nội dung tổng hợp xem `03-dev-impact.md`). Journal các vòng trước: #158172, #158177, #158241, #158268, #158358, #158367, #158422, #158427, #158656, #158670 — tóm tắt tiến trình: v1 nén DB → v2 kết luận #6600/#6601 → v3 fix #6600 (page reset) → v4 fix #6636 (nút クリア) + kết luận #6637/#6638 → v5 fix #6643/#6644 (tính lại cờ クリア) → v6 (dưới) kết luận #6662/#6670 + xác nhận #6636.

**Journal #158746 — Dev Studio — 2026-11-26:**

```
Dev handoff — 26/11 13:14 · nhánh ai_studio_implement_46666

Nguyên nhân:
#6662: ô 「…全員を選択」 nằm trong khối v-if nên được tạo sau khi danh sách tải xong. Sự kiện đổi chữ gắn lúc DOM ready không bám được vào ô (lỗi có từ 11/2022), và NgaVT quyết định không sửa. #6636 đã sửa; bằng chứng lấy từ code cũ. #6670 là kiểm tra tên cố ý của CSV管理.

Không có commit mới so với lần bàn giao trước (26/11 11:16): nhánh giữ nguyên commit đã bàn giao.

Nội dung thay đổi:
- Cấu hình DB (module web): connection mysql mặc định dùng nén giao thức khi DB_COMPRESS=true; khi không đặt hoặc false thì giữ nguyên như hiện tại.
- 友だちリスト: khi đang ở trang 2 trở đi mà tìm bằng ô từ khoá hoặc lọc bằng 絞込み → 検索, kết quả hiện từ trang 1 và ô phân trang đánh dấu đúng trang.
- 友だちリスト: sau khi tìm bằng một từ khoá không rỗng, nút クリア bấm được.

Bug automation Test Studio:
- Bug #6636 đã sửa (commit sns-line@c412dc27fa2b, sns-line@4f1953359748): Bằng chứng của bug lấy từ lượt #8355, chạy trên b9aa2f316b (trước khi sửa). Từ 4f19533597, tìm bằng từ khoá khác rỗng thì nút クリア mở, và cờ được tính lại sau mỗi lần tìm. Nhờ chạy lại trên bàn giao mới, có hard-reload.
- Bug #6670 không phải bug: CSV管理 cố ý cấm ký tự đặc biệt, gồm dấu _, trong tên quản lý (isValidInput, có từ commit 4f5d37faaa ngày 23/12/2025); task không chạm phần này. Hãy dùng tên không có ký tự đặc biệt, ví dụ QA圧縮CSVOFF.

File đã sửa (php-web):
  config/database.php                              |   4 +
  public/js/friendlist/modal_filter_v2.js          |  11 ++-
  resources/views/basic/friendlist/index.blade.php |   2 +-
  tests/Unit/DatabaseMysqlCompressOptionTest.php   | 106 +++++++++++++++++++++++
  4 files changed, 121 insertions(+), 2 deletions(-)

Đánh giá ảnh hưởng — Rủi ro thấp: Nén mặc định tắt và bật/tắt bằng biến môi trường. Hai sửa JS chỉ vài dòng, chỉ ảnh hưởng 友だちリスト; vòng này không có code mới.
- Mọi request, command và job queue dùng connection mặc định (chỉ khi bật nén): kết quả query không đổi, tốn thêm một chút CPU.
- 友だちリスト: phân trang, sắp xếp cột, chọn bạn qua nhiều trang (#38892), 全選択, chọn tất cả theo điều kiện, nút クリア, và việc vào màn từ CSV管理 / trả lời / lịch hẹn với bộ lọc có sẵn.
- File JS bộ lọc 絞込み được nạp ở 62 màn: nút 検索 vẫn gửi page=1; cờ của nút クリア chỉ hiển thị ở 友だちリスト.
- Shorten: phần lớn truy vấn đi qua mysql_url nên không được nén.

Migration / thay đổi dữ liệu:
- [Config · Sau deploy] Bật DB_COMPRESS=true trong .env của hai app trên contapo (step và shorten); trên Leaseweb không đặt hoặc đặt false.

Lưu ý khi deploy:
- Đội release tăng sns-line.version để trình duyệt nạp bản modal_filter_v2.js mới.
- Deploy code khi DB_COMPRESS chưa đặt. Việc bật trên contapo do infra/Ops Studio làm: shorten trước, rồi tới step. Sau khi đổi .env: reload php-fpm, chạy php artisan queue:restart, và chạy lại config:cache nếu có bootstrap/cache/config.php.
- Trước khi bật: kiểm MySQL primary có zlib trong protocol_compression_algorithms, và mysqlnd trong container có 'Compression => supported'.

Điểm cần test:
- Mở 友だちリスト, tìm 圧縮友だちテスト: nút クリア bấm được; bấm thì màn về danh sách đầy đủ và nút khoá lại.
- CSV管理: tên quản lý QA圧縮CSVOFF lưu được; tên có dấu gạch dưới vẫn bị từ chối như hiện tại.
- NEW-27: chỉ kiểm lựa chọn bị xoá khi tìm hoặc lọc mới, không kiểm dòng 「…人が選択されています。」 (lỗi có sẵn, đã bị reject).
- Nén DB: khi không đặt DB_COMPRESS thì Compression=OFF; khi đặt DB_COMPRESS=true và reload php-fpm thì trên tinker SHOW SESSION STATUS LIKE 'Compression' trả ON. Màn chính, /ajax/get-bot-data, /l/{key} và việc tải file ở CSV管理 phải cho kết quả giống khi tắt; log không có cảnh báo deprecated.

Branch: ai_studio_implement_46666
- sns-line: ai_studio_implement_46666 (nhánh gốc release_step_20261106 @4f76031af4d8, commit 4f1953359748f221e47944f845cbe40dffd7a160)
```

**Journal #159643 — Dev Studio — 2026-11-27:**

```
Automation Test Studio dừng chờ người (chờ tester xem phản hồi bug — bug còn mở mà lượt chạy đúng code của bàn giao không tái hiện hoặc chưa chạy lại — tester xác nhận đóng hoặc chạy lại, dev không sửa lại): giao tester trên Redmine, không chờ automation đạt. Lần bàn giao 26/11 13:14 @4f1953359748 chuyển sang chờ test.
```
