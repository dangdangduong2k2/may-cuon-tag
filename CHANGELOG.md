# Lịch sử thay đổi

Các ngày dưới đây theo mốc lưu bản thiết kế. [Bản phát hành ngày 26/12/2026](https://github.com/dangdangduong2k2/may-cuon-tag/releases/tag/v2026.12.26) tập hợp toàn bộ 279 tệp gốc. Số gói tương ứng với cột đầu của [danh mục](DANH-MUC.csv).

## 27/12/2026 · [R3.27 · Trụ 200 mm và cảm biến EE-SX671](08-lap-rap-R3.27/)

- Trục chính Ø12 × 240 mm, trục phụ Ø10 mm dùng một ổ 6900. Cảm biến quang EE-SX671 đọc cung che 40°.
- So với R3.26, hạ trụ A02 và nóc vỏ 20 mm. Vỏ thép dày 2 mm, rộng 135 mm, cao 211 mm. Khe giữa dây đai và nóc còn 3 mm.
- Rút khoảng cách hai tâm tay nối F09 từ 138 xuống 130 mm. Trên CAD, tay nối cách đế 2,18 mm ở 25° và trục Ø8 cách vành mica 3,33 mm ở 110°.
- Thêm mô hình HTML, 8 STEP, 8 DXF, 7 STL, bảng chi tiết và kết quả kiểm tra hành trình. Các gói 01–08 của đợt lưu trữ ngày 26/12 vẫn giữ nguyên.

## 26/12/2026 · Vành mica Ø230 · Gói 08

- Tăng đường kính ngoài từ 170 lên 230 mm. Giữ lỗ tâm Ø13 và 4 lỗ Ø3,2 trên vòng chia Ø48 để dùng cùng đĩa 4 cánh.
- Từ bản kín, khoét 8 ô đối xứng bo R7, chừa nan và vành rộng 12 mm cùng vùng tâm Ø90. Diện tích mica còn 20.306,48 mm², giảm 50,93% với cùng độ dày.
- Xuất [DXF, SVG, PDF A3 và mô hình lắp](01-vanh-mica/). Kiểm tra đủ 14 đường kín. Bổ sung mã Python để tái tạo bản cắt.

## 25/12/2026 · Tách đĩa giữ lõi và vành · Gói 08

- Thay đĩa in liền 10 cánh bằng [đĩa nhỏ 4 cánh](02-dia-4-canh/) kết hợp vành mica rời. Đế Ø74 × 5, bầu Ø24 cao 30, lỗ Ø12,4 và lỗ khóa ngang Ø3.
- Tăng chiều dày thân cánh từ 1,7 lên 2,2 mm về phía trong, giữ Ø77 khi thả tự do và bỏ gân đỡ. Bố trí 4 lỗ Ø3,2 trong vùng lõi.
- Các gói đĩa ngày 25/12 chứa bản cắt mica Ø170. Chọn bản ngày 26/12 nếu cần vành Ø230.

## 23–24/12/2026 · Tay đè, trục nam châm và puly · Gói 08

- Tạo trục Ø8 có lỗ mồi cho ren M3 sâu 10. Chọn bậc Ø15 dài 7 để còn đáy dày 2 mm dưới hốc nam châm sâu 5 mm.
- Đổi cách đặt trục từ đứng sang nằm ngang. Tăng thân Ø8 từ 33 lên 38 mm, tổng dài từ 40 lên 45 mm và mở hốc Ø10 thành Ø11,5.
- Kéo dài [tay đè](04-tay-don/) từ 105 lên 150 mm. Khoảng tâm tăng từ 93 lên 138 mm, giữ tiết diện 12 × 8 và hai đầu R6. Đầu trục có ổ Ø8,2 sâu 3 và lỗ Ø3,4. Đầu con lăn có lỗ Ø5.
- Bổ sung [dự án in riêng puly lớn](05-truyen-dong/Puly-72-truc-12-PETG.3mf) để thay thế.

## 19–22/12/2026 · Đế in và đĩa Ø170 · Gói 07

- Đổi lỗ tâm đĩa sang Ø12,4 cho trục Ø12. Thêm bầu khóa 20 mm, chuyển bầu về phía lõi để đáy phẳng, chỉnh lỗ ngang về Ø3 rồi tăng chiều cao bầu lên 30 mm. Lưu mẫu 10 cánh với tên `new_10canh`.
- Cắt lớp trụ V10 cho PETG. Từ tấm thép 250 × 150 × 5, tạo hai phương án đế in 180 × 180 và [175 × 175](03-tru-va-de/De-V10-175x175x5.step). Giữ 4 lỗ Ø6,6 và bước tâm 40 × 44 mm.

## 18/12/2026 · Lõi và puly · Gói 06

- Xuất cặp puly cho động cơ Step 42 cốt Ø5 và đầu trục chính Ø12, dây tròn Ø4. Đường kính tại tâm dây lần lượt là 24 và 72 mm.
- Thử đĩa Ø170 cho lõi Ø60 rồi chuyển sang lõi Ø75 với 10 cánh đàn hồi. Bổ sung ống dẫn trục, bỏ bậc Ø85 và giữ Ø77 qua gờ cánh ở trạng thái tự do.

## 18/12/2026 · Cần đè giấy và trụ AS5600 · Gói 02–05

- **Gói 02** — Từ phương án hai cảm biến quang chữ U, chuyển sang AS5600 đọc góc ở trục tay đè. Đặt tâm xoay dưới trục chính. Các bản V2–V5 thu gọn bộ gá và mở cửa để lắp bo.
- **Gói 03** — V6–V7 bổ sung góc xem tháo vỏ, hoạt cảnh lắp từng phần và chỉnh khoảng trống đi dây.
- **Gói 04** — V8–V9 tăng chiều dày phần trên cửa bo, thêm trụ chống liền thân.
- **Gói 05** — [V10](07-lap-rap-V10/) thu cửa luồn dây phía trước còn 4 × 12 mm, giữ cửa bên để lắp bo. Có mô hình STEP, hướng dẫn, [mô phỏng lắp theo bước](07-lap-rap-V10/Lap-rap-may-cuon-tag-V10.html) và video.

## 15–16/12/2026 · Kết cấu ban đầu · Gói 01

- Tạo [bản vẽ trục có thể chỉnh kích thước](06-truc-chinh-tham-khao/Truc-may-cuon-tag.html), thêm côn chuyển Ø15 sang Ø12, chọn ren M15 × 1,5 và xuất bản tiện L237 cho phôi nhôm.
- Dựng chân đỡ dùng hai bạc 6002, đế thép 250 × 150 × 5 và 4 điểm bắt vít. Hạ tâm trục từ 200 xuống 153 mm cho phương án in trên A1 mini.
- Bổ sung gá động cơ Step 42, truyền động giảm tốc 3:1, hai đĩa chặn Ø170, tán siết và mô phỏng cuộn tag.
