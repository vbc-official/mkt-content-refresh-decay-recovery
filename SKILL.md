---
name: mkt-content-refresh-decay-recovery
description: >-
  Kích hoạt khi: Các bài viết từng mang lại nhiều traffic nay tụt dần hạng từ Top 1-3 xuống trang 2 trong 3-6 tháng gần đây. Quy trình chẩn đoán nguyên nhân bài viết bị sụt giảm thứ hạng/lưu lượng truy cập theo thời gian (Content Decay), quyết định giữa giữ nguyên, cập nhật làm mới hay hợp nhất (Content Consolidation / Redirect 301) để khôi phục tăng trưởng SEO. Đầu ra: Bảng Content Audit phân loại rõ hành động cho từng URL (Update / Merge + 301 / Keep / Prune).
---

# Làm mới bài viết tụt hạng (Content Decay) và hợp nhất từ khóa

> **Nhóm chuyên môn:** SEO, Nội dung, Social & Thương hiệu | **Repository:** `vbc-official/mkt-content-refresh-decay-recovery`

## 1. Khi nào kích hoạt
- Các bài viết từng mang lại nhiều traffic nay tụt dần hạng từ Top 1-3 xuống trang 2 trong 3-6 tháng gần đây.
- Website tích tụ hàng trăm bài viết cũ lỗi thời, thông tin năm cũ (2022, 2023) hoặc trùng lặp chủ đề gây lãng phí Crawl Budget.
- Doanh nghiệp muốn tăng traffic nhanh với chi phí thấp hơn việc viết bài mới hoàn toàn.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Nguyên lý Google Freshness Algorithm (ưu tiên thông tin cập nhật với các truy vấn thay đổi theo thời gian) và Helpful Content.
- Quy trình Content Audit & Pruning (Keep - Update - Merge - Delete/Redirect).
- Kỹ thuật chuyển hướng 301 bảo toàn liên kết (Link Equity) khi hợp nhất URL.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Dữ liệu Google Search Console** | So sánh Clicks, Impressions, CTR, Average Position của các URL trong 3 tháng gần nhất vs. cùng kỳ trước đó. |
| **Danh sách URL tụt hạng hoặc trùng lặp** | Các bài viết có lượt xem giảm > 20% hoặc nhiều URL cùng xuất hiện cho 1 từ khóa chính. |
| **Thông tin cập nhật mới của ngành** | Quy định pháp luật mới, bảng giá mới, tính năng mới hoặc số liệu năm hiện hành. |
| **Hồ sơ Backlink & Chuyển đổi của URL** | Số lượng backlink đang trỏ về từng URL và vai trò chuyển đổi (Lead/Đơn hàng) để quyết định giữ hay gộp. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Phân loại hiện trạng và Chẩn đoán nguyên nhân tụt hạng
  - Lọc danh sách bài viết giảm Clicks/Impressions trên GSC; loại trừ yếu tố mùa vụ (Seasonality) bằng cách so sánh cùng kỳ năm trước.
  - Kiểm tra 4 nguyên nhân chính: (1) Nội dung lỗi thời, (2) Đối thủ cập nhật bài tốt hơn, (3) Ý định tìm kiếm SERP thay đổi, (4) Bị bài viết khác trên cùng site ăn thịt từ khóa.

### Bước 2: Ra quyết định xử lý theo ma trận 4 hướng (Keep - Update - Merge - Prune)
  - Update (Làm mới): Bài vẫn đúng URL, có backlink/lịch sử tốt nhưng thông tin cũ -> Cập nhật nội dung.
  - Merge (Hợp nhất): Có 2-3 bài cùng nhắm 1 Intent -> Gộp phần tinh túy nhất vào bài mạnh nhất (nhiều traffic/backlink hơn) và đặt Redirect 301 các bài phụ về bài chính.

### Bước 3: Thực thi làm mới nội dung theo dữ liệu GSC
  - Mở báo cáo Queries của chính URL đó trên GSC, tìm các từ khóa đang có nhiều Impressions ở vị trí 6-15 nhưng chưa được nhắc rõ trong bài để bổ sung thành H2/H3 mới.
  - Cập nhật số liệu, ví dụ thực tế mới, làm mới hình ảnh, tối ưu lại Title/Meta tăng CTR và giữ nguyên URL cũ (trừ khi URL chứa năm cũ gây lỗi thời).

### Bước 4: Cập nhật Liên kết nội bộ và Tín hiệu thời gian
  - Bổ sung 2-3 liên kết nội bộ từ các bài viết mới/mạnh trên site trỏ về bài vừa làm mới.
  - Cập nhật ngày sửa đổi (`dateModified` trong Schema Article) khớp với ngày hiển thị trên giao diện và yêu cầu Google thu thập lại (Request Indexing) trên GSC.

### Bước 5: Theo dõi phục hồi sau 14-30 ngày
  - Ghi nhận mốc ngày cập nhật (Annotation) để so sánh hiệu quả trước/sau ở tuần thứ 2 và tuần thứ 4.
  - Nếu bài vẫn không lên hạng dù nội dung đã tốt, kiểm tra lại yếu tố Technical hoặc bổ sung thêm Backlink chất lượng.

## 5. Công thức & Quy tắc kiểm soát
- Quy tắc Giữ URL khi Refresh: Tuyệt đối không đổi URL của bài viết đang có lịch sử xếp hạng và backlink trừ khi bất khả kháng; nếu buộc phải đổi phải có 301 Redirect.
- Quy tắc Đổi ngày xuất bản: Chỉ cập nhật `datePublished` / `dateModified` khi thực sự thay đổi/bổ sung >= 20-30% giá trị nội dung mới, tránh đổi ngày giả tạo.
- Ngưỡng Ưu tiên Striking Distance: Tập trung làm mới trước các bài đang có từ khóa ở vị trí 4-15 với Impressions cao nhưng CTR thấp.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chỉ sửa mỗi con số năm trong tiêu đề (từ 2024 thành 2026) mà không cập nhật nội dung bên trong.
- [!] Xóa thẳng bài viết cũ tạo lỗi 404 làm mất toàn bộ sức mạnh backlink thay vì 301 Redirect về bài liên quan.
- [!] Gộp bài nhưng quên chuyển hướng hoặc quên cập nhật các liên kết nội bộ cũ đang trỏ tới URL đã xóa.

### Checklist đầu ra bắt buộc
- [ ] Bảng Content Audit phân loại rõ hành động cho từng URL (Update / Merge + 301 / Keep / Prune).
- [ ] Bản phân tích từ khóa cơ hội (Impressions cao, hạng 5-15) trích xuất từ GSC cho từng bài cần làm mới.
- [ ] Nội dung bổ sung/cập nhật chi tiết kèm Title/Meta mới tối ưu CTR.
- [ ] Checklist nghiệm thu kỹ thuật (301 Redirect, `dateModified`, Internal Link, Request Indexing).
