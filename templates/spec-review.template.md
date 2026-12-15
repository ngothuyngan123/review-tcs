<!--
Template report /review-spec — review spec 1 task trên Spec Studio.
File thật: review-spec/sprint-<yyyy-mm>/<task_id>/spec-review-<id>.md
Format bám report #39196 (sprint-2027-01) Leader đã duyệt 15/12/2026.
Xoá mọi comment <!-- … --> khi ghi file thật.
-->
# Review spec — task <id> 「<feature trên Spec Studio>」 (bản <dd/mm>)

- **Đối tượng**: Spec Studio · project `lme` · sprint `sprint-<yyyy-mm>` · task `<task_id>` · spec_mode `<CHANGE|FULL>`
- **Ngày review**: <YYYY-MM-DD> · draft cho Leader verify
- **3 câu hỏi**: (1) bất hợp lý / chưa rõ ràng · (2) tự mâu thuẫn trong bộ tài liệu của task · (3) trái spec hiện tại (`spec-features/`) — câu 3 **chỉ** so hạng mục MODIFY / REMOVE, các câu "không đổi / giữ baseline / giữ như production" và cột Before; hạng mục thêm mới hoàn toàn chỉ so phần dùng lại cái đang có.
<!-- spec_mode FULL: thay câu 3 bằng "chỉ so phần chạm tính năng đang có (bảng / API / màn / luồng dùng chung)". -->

**Nguồn đã đọc** (Spec Studio, git `<git_commit 10 ký tự>`)

| Tài liệu | Path | Dòng | Cập nhật |
|---|---|---|---|
| Spec | `specs/<file>.md` | <n> | <YYYY-MM-DD> |
| Technical spec | `dev/<file>.md` | <n> | <YYYY-MM-DD> |
| Danh sách SCR | `screens/SCR-01…SCR-<nn>` (<số> màn) | — | <ngày mới nhất> |
| Q&A | `qa/<file>.md` · `qa/<file>.md` | <n> · <n> | <YYYY-MM-DD> |
| Phụ | `request.md` · `change-request/<…>` · `task_status.md` | — | — |
<!-- Thiếu spec / technical spec / Q&A → ghi "Input thiếu: …" ngay dưới bảng, vẫn review phần có. -->

**Danh sách SCR** (<số> màn)

| SCR | Màn | Change liên quan |
|---|---|---|
| SCR-01 | <tiêu đề H1 của file, giữ JP> | C-<n> · C-<n> |
<!-- Lấy từ dòng H1 + dòng "**Change liên quan**" của từng screens/SCR-*.md. -->

**Quy ước trích dẫn**
- `spec L<n>` = `specs/<file>.md` bản live <dd/mm> (<n> dòng) · `tech L<n>` = `dev/<file>.md` bản live <dd/mm> (<n> dòng) · `qa-spec L<n>` / `qa-tech L<n>` = file Q&A tương ứng.
- `SCR-xx §…` = tài liệu màn trên Spec Studio (dẫn theo mục; cần dòng thì `SCR-xx L<n>`).
- `<feature>/<file>:<n>` = `spec-features/admin/<feature>/<file>` trong repo (spec reverse từ code production, **không phải oracle** — dòng chỉ dựa vào nguồn này có ghi 「cần kiểm chéo」).
- `kho <file> L<n>` = `kho-tcs/<file>` (bảng MT-xx = điểm Leader đã chốt).
<!-- Task dẫn baseline theo tên thư mục canonical khác repo (vd `chat-1on1` ↔ `chat-11`) → ghi 1 dòng ánh xạ ở đây. -->
- Mức: `[BLOCKER]` làm theo spec sẽ mất chức năng đang chạy / sai dữ liệu / lộ dữ liệu · `[MAJOR]` hành vi sai hoặc bỏ ngỏ có hậu quả · `[MINOR]` chưa rõ, ít hậu quả · `[NIT]` chữ · **✅ Đã đóng** = Leader đã chốt (dòng đã viết lại theo quyết định, không cần xử lý thêm).
- Mâu thuẫn không tự chọn bên: cột (A) / (B) là 2 hướng sửa.

**Từ ngữ dùng trong report**

| Từ | Nghĩa |
|---|---|
| <thuật ngữ dùng ≥ 2 lần trong report> | <nghĩa bằng lời thường> |
| prd | production — hệ thống đang chạy cho khách |
| spec reverse | `spec-features/admin/…` — viết lại từ code prd, không phải oracle; dòng dựa vào nó ghi 「cần kiểm chéo」 |

## Tóm tắt

| Câu hỏi | BLOCKER | MAJOR | MINOR | NIT | Tổng |
|---|---|---|---|---|---|
| 1. Bất hợp lý / chưa rõ ràng | 0 | 0 | 0 | 0 | 0 |
| 2. Tự mâu thuẫn | 0 | 0 | 0 | 0 | 0 |
| 3. Trái spec hiện tại | 0 | 0 | 0 | 0 | 0 |
<!-- Chạy lại / Leader đã chốt: cột Tổng ghi "<còn> (+<n> ✅ đã đóng)". -->

**Nên chốt trước** (chặn thiết kế / mất chức năng đang chạy):
1. <Mã> — <1 câu lời thường: vấn đề + hậu quả>.
<!-- Tối đa ~8 mục: mọi BLOCKER + MAJOR chặn thiết kế / chặn release. -->

## 1. Bất hợp lý / chưa rõ ràng (<n>)
<!-- Sau khi Leader chốt: "(còn X / Y — ✅ Z đã đóng dd/mm: HL-…)"; dòng đã chốt: cột Mức = `✅ Đã đóng (Leader dd/mm)`. -->

| Mã | Mức | Change | Chỗ trong spec (L + trích) | Vấn đề là gì | Ví dụ | Hậu quả | Cần BA / Dev chốt |
|---|---|---|---|---|---|---|---|
| HL-01 | [MAJOR] | C-<n> | spec L<n> <mã BR / mục> 「<trích nguyên văn>」; tech L<n> 「…」 | <lời thường, mỗi ô 1 ý> | <dữ liệu cụ thể: friend A, staff Tanaka, ngày giờ…> | <điều gì xảy ra cho staff / khách / dữ liệu> | <các lựa chọn (a) / (b) để BA / Dev chọn> |

## 2. Tự mâu thuẫn (<n>)

| Mã | Mức | Change | Chỗ A | Chỗ B | Mâu thuẫn là gì | Ví dụ | (A) nếu chỗ A đúng → sửa gì | (B) nếu chỗ B đúng → sửa gì |
|---|---|---|---|---|---|---|---|---|
| TM-01 | [MAJOR] | C-<n> | spec L<n> <mục> 「<trích>」 | tech L<n> <mục> 「<trích>」 | <2 chỗ nói khác nhau thế nào> | <1 tình huống cụ thể cho ra 2 kết quả khác nhau> | <sửa chỗ B thế nào> | <sửa chỗ A thế nào> |

## 3. Trái spec hiện tại (<chỉ hạng mục MODIFY / REMOVE / "không đổi"> ) (<n>)

| Mã | Mức | Change | Spec mới (L + trích) | Spec hiện tại (file:dòng + trích) | Khác gì | (A) spec mới sai → sửa gì | (B) cố ý đổi → cần ghi gì |
|---|---|---|---|---|---|---|---|
| SC-01 | [BLOCKER] | C-<n> | spec L<n> 「<trích>」 | `<feature>/<file>:<n>` 「<trích>」 (cần kiểm chéo nếu chỉ dựa spec reverse) | <khác ở đâu + hậu quả trên prd> | <ghi lại hành vi prd vào spec> | <thêm REMOVE / Before-After + migrate + thông báo người dùng> |

## 4. Đã kiểm, không thấy vấn đề
<!-- Chứng minh đã rà đủ: mỗi change 1 dòng, nêu điểm đã đối chiếu + anchor. Nhóm change theo vùng màn (giống nhóm ở §5). -->

### Nhóm <tên nhóm> (C-<n> · C-<n>)

| Change | Đã kiểm |
|--------|---------|
| C-<n> | <rule> (spec L<n>) khớp `<feature>/<file>:<n>` + kho TC-<…>; <…> |

## 5. Đã mở sẵn trên Spec Studio (không tính là finding mới)
<!-- Q&A chưa trả lời (list_open_qa) · decision OPEN · QA_ROLE_CONFLICT · Risk R-n · REQ-n gap đã có trong tài liệu task. Chỉ liệt kê, không tính vào Tóm tắt. -->

### Nhóm <tên nhóm> (C-<n> · C-<n>)

- <QA-spec-xxx / D-xx / RC-xx / R-xx / REQ-xx> — <1 dòng: đang hỏi gì, default đang áp>.
