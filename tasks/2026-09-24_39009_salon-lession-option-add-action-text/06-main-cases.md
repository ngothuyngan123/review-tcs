<!-- generated: /pick-maincase 2026-11-26 · pool: 04-tc-list.md (MCP LME TEST STUDIO — task_id=325, ticket 39009, 69 TC, fetch 2026-09-24) + §7 05-review-report.md (22 TC) -->
# 06 — Main cases · #39009 [Salon][Lesson] Option 予約後のキャンセル不可 thêm action text + multi-action

## 0. Tóm tắt

| Mục | Giá trị |
|---|---|
| Loại task | Spec change — ticket SpecImprove, Studio `type=spec-change`: admin hủy ở option 予約後のキャンセル不可 trước **im lặng** → nay gửi tin + chạy エルメアクション (cả Salon và Lesson) → áp bộ slot F1–F8 |
| Bộ TC | 91 TC (04-tc-list.md: 69 · §7 chưa trên tool: 22 · 04-tc-write chưa push: 0) |
| Main case | 18 TC (19,8% bộ TC) · Bắt buộc sau release: 3 |
| Slot chưa có main case | 1 |
| Input thiếu | Không |
| Chuẩn expected | Spec/CR + quyết định Leader 2026-09-24 ở `01-bug-task.md` (hiện đủ 3 control · tin + action + cờ **lưu riêng** · app test phần action cả 2 hệ). Ưu tiên hơn Studio REQ-003 / REQ-020 và diff round 1 |
| Studio | Task #325 — đã đọc `dev_impact` + `requirements` (2026-11-26). Task hiện ở **round 4** (cập nhật 2026-10-02), còn file 04 là snapshot **round 1** (2026-09-24) → nội dung / kết quả TC có thể đã đổi (NEW-7, NEW-26 đã lên v2). 22 TC §7 có thể đã push ở round sau → đối chiếu ID trên Studio trước khi chạy |
| Số lượng | 18 > 15 → đã rà lại, giữ vì mỗi case có slot riêng. Chỉ tách Salon / Lesson khi logic **mới** nằm ở service / controller riêng của từng hệ (hủy có gửi tin, cờ 「利用しない」, lưu riêng, data tồn đọng W1). Logic **có sẵn / không đổi** thì lấy 1 hệ đại diện, hệ kia ghi là TC dự phòng |
| Trước deploy prd | Chạy audit SQL read-only ở journal ■8 (bot mode 3 còn `message_send_end` / `setting_action_id`). Không phải TC, nhưng là điều kiện để slot §2 F4·prd có ý nghĩa |

## 1. Main cases (18)

| # | TC ID | Slot | Tên case | Surface | Môi trường chạy | Sau release | Tiêu chí đạt | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| 1 | NEW-24 | F1·a, F3·c | Salon — đổi qua lại 全承認制にする ↔ 予約後のキャンセル不可, lưu: mỗi chế độ giữ đúng cặp tin + action của nó sau khi tải lại | web | đề xuất: dev, local, prd, staging (đã chạy: local) | Không — trên prd, cấu hình được dựng lúc chạy NEW-29 | C1 REQ-006 · Leader chốt 2 (lưu riêng) · F2 · F7 · D1 · C2 REG-SHARED-001 Cao · RULE-12(3): round 1 Không đạt | Có bước tải lại màn → kiểm tới tầng lưu |
| 2 | NEW-25 | F1·a, F3·c | Lesson — đổi qua lại 全承認制にする ↔ 予約後のキャンセル不可: dữ liệu 2 chế độ không lẫn nhau | web | đề xuất: dev, local, prd, staging (đã chạy: local) | Không — như #1 | C1 REQ-006 · Leader chốt 2 · F1 · F6 · D1 · RULE-12(3) | ⚠️ thiếu bước tải lại màn → §4 |
| 3 | NEW-29 | F1·b, F3·a, F3·b, F6, F7 | Salon — admin hủy trên web, chọn gửi tin (実行する): khách nhận tin đã thay 「LINE名」, tag 「TC39009-TAG」 được gắn | web, line-friend | đề xuất: dev, local, prd, staging (đã chạy: local) | **Bắt buộc** — happy path chính, gửi tin LINE thật | C1 REQ-007 · CR mục 3 · F4 · D1 · C4 bản ghi tin gửi + tag của friend · C2 FUNC-001 Cao | Sau release: mở thêm LINE app thật của friend để đối chiếu tin (RULE-06), vì NEW-30 chưa tự đầy đủ (§4). F6 = 「利用しない」 mặc định bỏ tick. ⚠️ CONF-SPEC C3 chưa chốt (spec-features BR-46 cũ hơn CR; TC đúng theo CR) |
| 4 | NEW-31 | F1·b, F3·a, F3·b, F7 | Lesson — admin hủy trên web, chọn gửi tin: khách nhận tin 「TC39009-LESSON-CANCEL」, tag 「TC39009-TAG-LS」 được gắn | web, line-friend | đề xuất: dev, local, prd, staging (đã chạy: local) | **Bắt buộc** — happy path chính, service Lesson riêng | C1 REQ-007 · F3 (CalendarCourseBookingService adminCancel) · D1 · C4 tin + tag · C2 FUNC-001 Cao | ⚠️ CONF-SPEC C3 + CONF-KHO C4 (TC-LSN-222) chưa chốt — TC đúng theo CR |
| 5 | NEW-61 | F1·c, F7 | Salon — admin hủy trên app mobile admin, chọn gửi tin: kết quả giống hệt hủy trên web (tin, action, trạng thái, lịch sử) | mobile-app, line-friend, web | dev, local, prd, staging (Studio: all) · manual | Không — app gọi chung service với web (journal ■3), web đã kiểm sau release | C1 Leader chốt 3 · caller Api/CalendarSalonController:323 · C2 SYNC-APP-001 → Cao (gửi tin cho khách) | ⚠️ hiện chỉ 1 action gắn tag → đổi sang multi-action (§4). ⚠️ CONF-SPEC C3 |
| 6 | TC-SYNCAPP001-01 (chưa trên tool) | F1·c, F7 | Lesson — admin hủy trên app, chọn 実行する: gửi tin + chạy đủ multi-action (gắn / gỡ tag, シナリオ, 友だち情報) | mobile-app, line-friend | dev, local, prd, staging · manual | Không — như #5 | C1 Leader chốt 3 · caller Api/CalendarLessonController:433,465 · C4 LINE + màn chi tiết bạn bè · multi-action (tiêu đề ticket) | Case duy nhất phủ multi-action đã có dữ liệu cụ thể |
| 7 | TC-UIFIELD001-01 (chưa trên tool) | F1·d | Lesson — nút 「戻る」 về màn 予約・キャンセル時のメッセージと各種設定, không lưu thay đổi chưa bấm 保存 | web | dev, local, prd, staging | Không — UI, không phụ thuộc prd | C1 CR mục 4 · C4 điều hướng + dữ liệu khi mở lại | Chọn thay NEW-67 (chỉ kiểm hiển thị) và NEW-68 (chưa tự đầy đủ). Salon cùng expected |
| 8 | NEW-57 | F1·e | Sau deploy, màn cài đặt tải bản JS/CSS mới (tham số version đổi), không cần xóa cache | web | đề xuất: staging, prd (chỉ nghiệm thu được sau deploy thật) | **Bắt buộc** — DEPLOY-ASSET | C1 REQ-018 · F5 bump `sns-line.version` · C2 DEPLOY-ASSET-001 Cao | Kèm xác nhận đã chạy `config:clear` / `config:cache` (W9b) |
| 9 | NEW-32 | F2·a | Salon — admin hủy, **không** chọn gửi tin (実行しない): không gửi tin, không chạy action, đơn vẫn hủy | web, line-friend | đề xuất: dev, local, prd, staging (đã chạy: local) | Không — abnormal, kiểm ở staging là đủ | C1 REQ-008 · W1 (action phải chịu cổng doAction) · C4 bản ghi tin + tag | Cổng doAction có sẵn → lấy 1 hệ đại diện. Lesson dự phòng: TC-FUNC001-01 (chưa trên tool) |
| 10 | NEW-34 | F2·b | Salon — tick 「利用しない」 ở option 予約後のキャンセル不可: hủy không gửi tin nhưng vẫn gắn tag 「TC39009-TAG2」 | web, line-friend | đề xuất: dev, local, prd, staging (đã chạy: local) | Không | C1 REQ-008 · Leader chốt 1 + 2 · F4 (cờ chỉ chặn tin) · C2 FUNC-001 Cao · RULE-12(3) | ⚠️ bước hủy chưa ghi chọn 実行する → §4. ⚠️ CONF-SPEC C3 |
| 11 | NEW-63 | F2·b | Lesson — tick 「利用しない」: hủy không gửi tin nhưng vẫn gắn tag 「TC39009-TAG-LS2」 | web, line-friend | đề xuất: dev, local, prd, staging (đã chạy: local) | Không | C1 REQ-008 · Leader chốt 1 + 2 · F3 · RULE-12(3) | ⚠️ như #10 → §4. ⚠️ CONF-SPEC C3 |
| 12 | TC-LIFFENTRY001-01 (chưa trên tool) | F2·c, F7 | Lesson — lịch ở 予約後のキャンセル不可 đã có tin + action: LINE user vẫn không thấy nút hủy ở 予約履歴 | line-friend | dev, local, prd, staging | Không | C1 CR mục 2 (khách không được hủy) · C2 LIFF-ENTRY-001 Cao · C4 màn LIFF | Case bị chặn của option. Salon: kho TC-SLN-300/303. Không chọn NEW-43 (tầng API): lỗi có sẵn L1, tách ticket (05 §6 X5) |
| 13 | NEW-50 | F2·d | Lesson — nội dung 5.000 ký tự lưu được, 5.001 bị chặn và DB giữ nguyên bản 5.000 | web | đề xuất: dev, local, prd, staging (đã chạy: local) | Không — validate, không phụ thuộc prd | C1 REQ-010 · F1 validate mới phía server · C2 FUNC-004 Cao · RULE-12(3) | 1 TC phủ cả đúng ngưỡng + vượt 1. Salon dự phòng: NEW-44 + NEW-45 |
| 14 | NEW-41 | F3·c, F6 | Salon — hủy ở 全承認制にする vẫn gửi đúng tin 「TIN-MODE1-REG」 + tag 「TAG-MODE1-REG」 của chế độ đó | web, line-friend | đề xuất: dev, local, prd, staging (đã chạy: local) | Không | C1 REQ-012 · rủi ro hồi quy Studio (=1/=2 dùng chung màn + cột) · T4 · C2 REG-SHARED-001 Cao · C4 tin + tag | Chế độ hay dùng nhất. Mode 2 dự phòng: NEW-42 |
| 15 | NEW-26 | F3·c | Salon — 全承認制にする đang tick 「利用しない」; lưu option 予約後のキャンセル不可 với ô bỏ tick → cờ của 全承認制 vẫn tick sau khi tải lại | web | đề xuất: dev, local, prd, staging (đã chạy: local) | Không | C1 W2 (rủi ro dữ liệu Studio) · D2 · Leader chốt 2 (cờ lưu riêng) · RULE-12(3) | Ứng viên duy nhất bắt được W2 (NEW-53 bắt đầu với ô bỏ tick). ⚠️ snapshot v1 có expected sai → chạy bản v2 trên Studio (§4) |
| 16 | NEW-38 | F3·c | Salon — hủy ở mode 3: xóa remind chưa gửi, xóa event Google Calendar, ghi lịch sử + số liệu như trước | web | đề xuất: dev, local, prd, staging (đã chạy: local) | Không | C1 REQ-013 · phạm vi test Leader · C2 STATE-CLEAN-001 Cao · C4 Google Calendar | Đại diện cho side effect giữ nguyên (Studio `dev_impact`: code side effect không đổi). TC dự phòng, không xếp main: Lesson remind TC-STATEDEP001-01 · Sheet TC-INTGSHEET001-01/02 · lịch sử action TC-DATAAUDIT001-01 · chat 1:1 TC-FUNC001-03 · notify TC-FUNC001-04/05 |
| 17 | NEW-36 | F4 | Salon — lịch ở mode 3 còn tin + action tồn đọng của 全承認制, cột riêng rỗng: hủy không gửi 「TIN-CU-MODE1」, không gắn 「TAG-CU-MODE1」 | web, line-friend | đề xuất: dev, local, staging (dựng data bằng DB, Studio: local-only) | Không — phải ghi thẳng DB; bản chạy trên data thật ở §2 | C1 W1 (rủi ro rollout nặng nhất) · REQ-009 · D1 · C2 FUNC-001 Cao · RULE-12(3) | |
| 18 | NEW-37 | F4 | Lesson — như #17 với 「TIN-CU-LS」 / 「TAG-CU-LS」 | web, line-friend | đề xuất: dev, local, staging (dựng data bằng DB) | Không — như #17 | C1 W1 · REQ-009 · D1 · RULE-12(3) | |

## 2. Slot chưa có main case (1)

| # | Slot | Case cần có | Surface | Expected cốt lõi | Môi trường |
|---|---|---|---|---|---|
| 1 | F4·prd — cấu hình tạo **trước release** trên data thật (NEW-36/37 chỉ dựng bằng DB trên local) | Bot test (không phải bot khách). **Trước deploy (bản cũ)**: tạo lịch salon 「TC39009-PRE-SL」 và lịch lesson 「TC39009-PRE-LS」. Ở mỗi lịch: chọn 全承認制にする, nhập tin 「PRE-MODE1-MSG」, đăng ký action gắn tag 「PRE-MODE1-TAG」, ô 「利用しない」 bỏ tick → 保存; sau đó chọn 予約後のキャンセル不可 → 保存. Friend F01 (đã liên kết LINE, chưa có tag 「PRE-MODE1-TAG」) có 1 booking 予約確定 ở mỗi lịch, giờ hẹn ở tương lai. **Sau deploy**: (1) mở 予約キャンセル時の各種設定 của từng lịch; (2) hủy booking của F01 ở mỗi lịch, chọn 実行する; (3) mở LINE của F01 và màn chi tiết bạn bè F01 (tab タグ, アクション履歴); (4) chọn lại radio 全承認制にする, quan sát nhưng không lưu. Recover data: gỡ tag 「PRE-MODE1-TAG」 khỏi F01 (nếu có), xóa 2 lịch test | web, line-friend | (1) Khối của 予約後のキャンセル不可 rỗng: không hiện 「PRE-MODE1-MSG」, không có action. (2) Hủy thành công, không lỗi, đơn chuyển sang trạng thái admin đã hủy. (3) F01 **không** nhận 「PRE-MODE1-MSG」, **không** có tag 「PRE-MODE1-TAG」, アクション履歴 không có dòng mới. (4) 全承認制にする vẫn hiện đúng 「PRE-MODE1-MSG」 + tag 「PRE-MODE1-TAG」 | staging, prd · **Bắt buộc sau release** (data tạo trước release chỉ có thật ở môi trường đã chạy bản cũ) |

## 3. Slot không áp dụng

| Slot | Lý do |
|---|---|
| B1–B6 | Ticket SpecImprove (Studio `type=spec-change`), không có bug để tái hiện |
| F5 | Task không đổi phân quyền / scope bot. NEW-60 (bot A sửa lịch bot B — W7) là lỗi có sẵn, tách ticket (05 §6 X3) |
| F7 — phần MCP / Public API | backend-mcp-line chỉ đọc `approve_type`; diff không có đường hủy booking qua MCP / Public API (journal ■3). Các điểm vào web / app / LINE user đã có ở #3–#6, #12 |
| F8 | Không có feature flag / toggle |
| C6·job | Job Java (linect-service) không bị chạm: grep bảng / cột = 0 (journal ■3) |

## 4. TC cần sửa trước khi chạy

| TC ID | Vấn đề | Cần sửa |
|---|---|---|
| NEW-34, NEW-63 | Bước 7 chỉ ghi "Admin thực hiện hủy booking thủ công", không nói chọn 実行する hay 実行しない → kết quả phụ thuộc người chạy, không lặp lại được | Bước 7: "Trong hộp xác nhận hủy, chọn 実行する (có gửi tin) rồi xác nhận" |
| NEW-25 | Không có bước tải lại màn → chỉ kiểm trạng thái phía trình duyệt, không kiểm được chỗ lưu riêng | Thêm bước 5: "Tải lại màn, đổi qua lại 2 chế độ thêm 1 vòng"; expected: sau khi tải lại, 全承認制にする vẫn là 「AAA-MODE1-LS」 + 「TAG-A-LS」, 予約後のキャンセル不可 là 「BBB-MODE3-LS」 + 「TAG-B-LS」 |
| NEW-26 | Snapshot file 04 (v1) có expected "ghi nhận, không phán quyết" và cho rằng cờ dùng chung → trái Leader chốt 2. 05 §1 G3 ghi đã sửa lên v2 trên Studio ngày 2026-09-24 | Chạy bản v2 trên Studio. Trước khi chạy, xác nhận expected v2: sau bước 3, quay lại 全承認制にする + tải lại màn → ô 「利用しない」 vẫn **tick**. Refresh file 04 nếu cần |
| NEW-61 | Action chỉ có 1 bước gắn tag; Leader chốt 3 yêu cầu kiểm phần action trên app (05 §5 I4b) | Đổi action thành multi-action: gắn tag 「SL-APP-ADD」, gỡ tag 「SL-APP-OLD」 (friend đang có sẵn), bắt đầu シナリオ 「SL-APP-SC」, ghi 友だち情報 「予約状態 = キャンセル」; expected kiểm từng bước ở màn chi tiết bạn bè, mỗi action chạy đúng 1 lần |
| NEW-30 (không phải main case) | Tiền đề "Như TC gửi tin ở trên" → chưa tự đầy đủ, nên không chọn được cho C4 (LINE thật) | Chép đủ tiền đề: lịch 「TC39009-SALON」 ở 予約後のキャンセル不可, tin có 「＋LINE名」 + 1 mục 予約情報 + 1 mục 友だち情報, action gắn tag 「TC39009-TAG」, ô 「利用しない」 bỏ tick, friend dùng tài khoản LINE thật, 1 booking đã duyệt. Sửa xong có thể dùng làm case LINE thật sau release thay cho bước quan sát thêm ở NEW-29 |
| TC-SYNCAPP001-01, TC-LIFFENTRY001-01, TC-UIFIELD001-01 | Chưa có trên tool; §7 dùng format 14 cột cũ (`Phạm vi ENV` = "Tất cả", không có cột `Surface`) | Push bằng `/sync-review-tc` (nếu chưa push ở round sau). `Phạm vi ENV` = `dev, local, prd, staging`. Surface lấy theo cột `Surface` ở §1 |
| TC-LIFFENTRY001-01 | Tiền đề "đã lưu tin + action" không ghi dữ liệu; bước 2 có "(nếu có)" | Ghi rõ tin 「LS-LIFF-MSG」 + action gắn tag 「LS-LIFF-TAG」, friend F01 đã liên kết LINE. Bước 2: nêu rõ tin xác nhận đặt lịch có URL hủy hay không; không có thì bỏ bước 2 |
| TC-UIFIELD001-01 | Tiền đề không ghi tên lịch. 12 file diff không nhắc tới nút 「戻る」 | Ghi tên lịch 「TC39009-LS-BACK」. Hỏi Dev xác nhận nút 「戻る」 đã có trong bản sửa trước khi chạy |
