# Chim cánh cụt thi bằng phi công — nguồn & ghi chú
Truyện hài **sáng tác**, không chứa khẳng định thực tế (chim cánh cụt không bay được là kiến thức phổ thông, không dùng làm số liệu).

## Cấu trúc kịch bản (bản làm lại theo góp ý "sáng tạo hơn, dài hơn, có điểm strike")
- **Strike mở đầu (0–3,7 s)**: còi báo động đỏ + "CẢNH BÁO! Chim cánh cụt này vừa xin bằng phi công!" — đặt kết quả vô lý lên trước.
- **Một trò đùa, leo thang ba lần**: cất cánh (chạy 200 m, ngã sấp mặt) → nhảy vách đá 100 m ("bay xuống cũng là bay") → bị đẩy (kéo theo đồng nghiệp ngã).
- **Strike cuối**: bảng điểm 0/10, 0/10, rồi hạ cánh 10/10 "vì anh chưa từng cất cánh" → "Anh đậu!" + pháo giấy → "Hạ cánh là sở trường của tôi."
- Cảnh dựng mới: còi báo động, đường băng, vách đá, rơi tự do, bảng điểm, pháo giấy, mũ phi công vẽ 2D (vẽ bằng code); ảnh động vật là ảnh thật mới tải.

## Ảnh (Wikimedia Commons; tác giả/giấy phép lấy từ API, chưa mở từng trang)
| Ảnh | Tập tin | Tác giả / giấy phép |
|---|---|---|
| peng.jpg | Aptenodytes patagonicus.jpg | Pismire (theo API; kiểm tra lại trên trang) / CC BY-SA 3.0 |
| owl.jpg | Cape Eagle Owl R1 1328.jpg | xem trang tập tin / CC BY-SA 4.0 |
Giọng: N (HoaiMy +12%), O giám khảo (NamMinh -8%), P cánh cụt (NamMinh +32%) — giọng tổng hợp AI. Âm thanh tạo bằng code.

## Cắt nền (bản v2)
Ảnh động vật được tách nền bằng rembg (mô hình BiRefNet-general, chạy cục bộ) → `anh/peng.png`, `anh/owl.png`; ảnh gốc `.jpg` vẫn giữ. Nhân vật được dán lên nền vẽ bằng code (còi báo động, bầu trời, băng, bảng điểm) với viền trắng kiểu hình dán. Ảnh gốc của mỗi nhân vật vẫn là ảnh trên Wikimedia Commons, giấy phép như bảng trên.
