# Máy cuộn tag

## R3.27 · Máy cuộn tag dùng cảm biến quang EE-SX671

[**Mô hình 3D HTML**](08-lap-rap-R3.27/May-cuon-tag-R3.27-EE-SX671.html) · [Tổng lắp STEP](08-lap-rap-R3.27/May-R3.27/May-cuon-tag-R3.27-EE-SX671.step) · [Danh sách 98 chi tiết](08-lap-rap-R3.27/May-R3.27/BOM-R3.27.csv) · [STL, STEP và DXF](08-lap-rap-R3.27/May-R3.27/)

**Xem 3D** — Tải tệp HTML bằng nút **Download raw file**, rồi mở trên trình duyệt. Chọn **Toàn máy**, **Bàn A1 mini** hoặc **Tay đè** để xem [hành trình từ 25° đến 110°](08-lap-rap-R3.27/May-R3.27/Kiem-tra-hanh-trinh-R3.27.csv). Để dùng các nút tải chi tiết trong HTML, giữ thư mục `May-R3.27` cạnh tệp HTML sau khi giải nén [bộ thiết kế](https://github.com/dangdangduong2k2/may-cuon-tag/archive/refs/heads/main.zip).

**In 3D** — Dùng 7 STL trong thư mục 08. [Trụ A02 cao 200 mm](08-lap-rap-R3.27/May-R3.27/A02-Tru-H200-A1-mini-45deg.stl) đã đặt nằm chéo 45°, chiếm 173,42 × 173,42 mm. Giữ tỉ lệ 100%, canh giữa và kiểm tra support ở trần khoang, vai ổ bi trong Bambu Studio. [Tay nối F09](08-lap-rap-R3.27/May-R3.27/F09-Tay-noi-130-tan-M3.stl) có khoảng cách hai tâm 130 mm. Bản này đã kiểm tra trên CAD, chưa in và lắp thử.

## Các phiên bản trước · Thư mục 01–07

Các hướng dẫn bên dưới áp dụng cho bản dùng AS5600 và các cụm tham khảo của V10. Máy cuộn giấy dùng động cơ Step 42, bộ truyền dây tròn giảm tốc 3:1 và tay đè có cảm biến góc AS5600. Cụm giữ cuộn ghép **đĩa in 3D 4 cánh** với **vành mica Ø230 khoét 8 ô**, dùng cho lõi giấy có đường kính trong 75 mm.

[Tải kho thiết kế](https://github.com/dangdangduong2k2/may-cuon-tag/archive/refs/heads/main.zip) · [Lịch sử thay đổi](CHANGELOG.md) · [8 gói lưu trữ](https://github.com/dangdangduong2k2/may-cuon-tag/releases/tag/v2026.12.26) · [Tra cứu 279 tệp](DANH-MUC.csv)

![Vành mica Ø230 khoét 8 ô và đĩa 4 cánh](01-vanh-mica/Vanh-mica-D230-8-o.png)

### Cắt và lắp vành

1. Chọn một trong hai bản cắt [DXF](01-vanh-mica/Vanh-mica-D230-8-o.dxf) hoặc [SVG](01-vanh-mica/Vanh-mica-D230-8-o.svg). Đặt đơn vị mm, tỉ lệ 1:1. Kiểm tra đường kính ngoài 230 mm trước khi cắt. File có 14 đường kín trên lớp CUT, chưa bù bề rộng đường cắt.
2. Dùng [bản kiểm tra A3](01-vanh-mica/Vanh-mica-D230-8-o-Kiem-tra-A3.pdf) ở 100% để đối chiếu. Giữa vành có lỗ Ø13 và 4 lỗ Ø3,2 trên vòng chia Ø48. Tám ô bo R7 chừa vùng tâm Ø90, nan rộng 12 và vành ngoài rộng 12. Diện tích mica giảm 50,9% so với bản kín cùng lỗ và độ dày.
3. In [đĩa giữ lõi](02-dia-4-canh/Dia-4-canh-day-2p2.3mf) với mặt phẳng đặt trên bàn. Đặt mặt phẳng này áp vào mica và căn 4 lỗ để bắt vít M3. Cánh và bầu trục hướng về phía lõi. Xem [mô hình 3D của cả cụm](01-vanh-mica/Vanh-mica-D230-8-o-3D.html). Mica dày 3 mm trong mô phỏng là giả định, cần chọn chiều dài vít theo tấm thực tế.

### Chọn tệp theo cụm

Kích thước dưới đây tính bằng mm. Tải các tệp HTML về máy rồi mở bằng trình duyệt để xoay mô hình hoặc xem hoạt cảnh.

| Cụm | Thông số cần đối chiếu | Tệp sử dụng |
| --- | --- | --- |
| [Vành mica](01-vanh-mica/) | Ø230, tâm Ø13, 4 × Ø3,2 trên vòng chia Ø48 | [DXF](01-vanh-mica/Vanh-mica-D230-8-o.dxf) · [SVG](01-vanh-mica/Vanh-mica-D230-8-o.svg) · [PDF](01-vanh-mica/Vanh-mica-D230-8-o-Kiem-tra-A3.pdf) |
| [Đĩa 4 cánh](02-dia-4-canh/) | Đế Ø74 × 5, cánh dày 2,2, Ø77 khi thả tự do. Bầu Ø24 cao 30, lỗ trục Ø12,4, lỗ ngang Ø3 trơn | [STEP](02-dia-4-canh/Dia-4-canh-day-2p2.step) · [STL](02-dia-4-canh/Dia-4-canh-day-2p2.stl) · [3MF](02-dia-4-canh/Dia-4-canh-day-2p2.3mf) |
| [Trụ V10](03-tru-va-de/) | Trụ 60 × 64 × 180, hai bạc 6002 cỡ 15 × 32 × 9, khe dây 4 × 12 | [STEP](03-tru-va-de/Tru-tich-hop-V10.step) · [Mẫu thử gá bo](03-tru-va-de/Mau-thu-tru-vit-V10.stl) · [3MF](03-tru-va-de/Tru-V10-PETG-A1mini.3mf) |
| [Đế in](03-tru-va-de/) | 175 × 175 × 5, 4 lỗ Ø6,6 có miệng côn, khoảng tâm 40 × 44 | [STEP](03-tru-va-de/De-V10-175x175x5.step) · [3MF](03-tru-va-de/De-V10-175x175x5.3mf) |
| [Tay đè](04-tay-don/) | 150 × 12 × 8, hai tâm cách 138. Ổ Ø8,2 sâu 3, lỗ xuyên Ø3,4 và lỗ con lăn Ø5 | [Bản vẽ](04-tay-don/Tay-don-L150-12x8-M3-D5.pdf) · [STEP](04-tay-don/Tay-don-L150-12x8-M3-D5.step) |
| [Trục gắn nam châm](04-tay-don/) | Ø8 × 38, vai Ø15 × 7, tổng dài 45. Hốc Ø11,5 sâu 5. Ren yêu cầu M3 sâu 10, mô hình có lỗ mồi | [Bản vẽ](04-tay-don/Truc-D8-M3-D15-L45.pdf) · [3MF đặt ngang](04-tay-don/Truc-D8-L45-Ngang.3mf) |
| [Bộ truyền](05-truyen-dong/) | Cốt động cơ Ø5, cốt puly lớn Ø12, dây tròn Ø4. Đường kính tại tâm dây Ø24 và Ø72 | [Cặp puly](05-truyen-dong/Puly-1-3-PETG-A1mini.3mf) · [Puly lớn](05-truyen-dong/Puly-72-truc-12-PETG.3mf) · [Mô phỏng](05-truyen-dong/Bo-truyen-Step42.html) |
| [Trục chính L237 tham khảo](06-truc-chinh-tham-khao/) | Bản gốc có ren M15 × 1,5, cổ bạc Ø15 và đầu puly Ø12 | [Chỉnh kích thước](06-truc-chinh-tham-khao/Truc-may-cuon-tag.html) · [Bản tiện cũ](06-truc-chinh-tham-khao/Ban-ve-tien-truc-L237-phoi-nhom.pdf) |
| [Tổng lắp V10](07-lap-rap-V10/) | Mô hình tham khảo ngày 18/12, gồm gá AS5600 và vỏ tháo rời | [STEP](07-lap-rap-V10/CAD/May-cuon-V10-AS5600.step) · [Video 38 bước](07-lap-rap-V10/Lap-rap-may-cuon-tag-V10.mp4) · [Hướng dẫn](07-lap-rap-V10/Huong-dan-V10.txt) |

### Đối chiếu trước khi chế tạo

**Các cụm đã thay đổi sau bản tổng lắp V10.** Chưa có bản tổng lắp xác nhận độ vừa của tất cả các chi tiết mới cùng lúc.

- **Trục chính và đĩa** — Bản tiện L237 có đoạn lắp cuộn Ø15. Đĩa mới yêu cầu đoạn lắp Ø12. Đo lại trục thực tế và giữ riêng kích thước hai cổ bạc Ø15. Lỗ ngang Ø3 của bầu đĩa và lỗ Ø3,3 của puly đều là lỗ trơn. Cần xác định cách giữ ren cho vít khóa.
- **Tay đè** — V10 dùng bạc 6900ZZ lỗ Ø10 ở khớp xoay và cốt con lăn Ø8. Trục nam châm mới Ø8 và lỗ đầu tay đè Ø5 cần bạc, cốt hoặc bạc chuyển phù hợp. Kiểm tra lại vị trí nam châm so với AS5600, khoảng quét của tay dài 150 và khoảng hở tới đế, vành, cuộn giấy.
- **Bản mô phỏng** — Mô hình V10 vẫn có đĩa Ø170, lõi Ø60 và đế thép 250 × 150. Dùng thư mục 01 đến 05 cho các chi tiết cập nhật. Các bản thử 10 cánh và mica kín nằm trong phần phát hành.
- **In 3D** — Dự án 3MF trong các thư mục 02 đến 05 dùng Bambu Lab A1 mini, đầu 0,4 mm, PETG và bàn PEI nhám. Mở tệp đuôi `.3mf` để kiểm tra hướng đặt, vùng in, hỗ trợ và cắt lớp lại. Tệp `.gcode.3mf` lưu kết quả cắt lớp theo cấu hình ban đầu.

## Tạo lại bản cắt mica

[Tệp Python](01-vanh-mica/tao_vanh.py) dựng hình và kiểm tra lại hai bản cắt sau khi xuất. Các phiên bản thư viện đã thử là ezdxf 1.4.4, NumPy 2.4.4 và Shapely 2.2.0. Chạy từ thư mục gốc với thư mục đích mới.

```sh
python -m pip install ezdxf numpy shapely
python 01-vanh-mica/tao_vanh.py ban-cat
```

## Tra cứu bản cũ

Trong [GitHub Releases](https://github.com/dangdangduong2k2/may-cuon-tag/releases/tag/v2026.12.26), chọn gói ZIP theo số thứ tự trong [danh mục](DANH-MUC.csv). Danh mục ghi đường dẫn gốc, ngày sửa, số byte và SHA-256 của từng tệp. Tệp `SHA256SUMS.txt` trên trang phát hành dùng để kiểm tra các gói tải về.
