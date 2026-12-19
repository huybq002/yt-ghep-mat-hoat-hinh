# Shorts Ghép Ảnh Thật + Mặt Hoạt Hình — Đặc Tả Dựng Lại 1:1 Bằng Code

> **File hướng dẫn dành cho Claude.** Khi nhận file này, thư mục `anh-mau/` đi kèm (47 khung hình mẫu và dải thời gian trích từ bốn video Shorts gốc), cùng một **Chủ đề** và **Thời lượng mong muốn**, hãy dựng và xuất một file MP4 dọc hoàn chỉnh `1080x1920 @ 30fps`, tái tạo đúng phong cách dựng **mặt hoạt hình 2D cách điệu dán lên ảnh/đoạn phim thật** này bằng **100% code tất định (chạy lại luôn ra đúng một kết quả)**.
>
> **QUY TẮC GHI ĐÈ BẮT BUỘC — CHỈ DÙNG GIỌNG ĐỌC (KHÔNG CÓ NGƯỜI DẪN MẶC HOODIE):** Một số khung hình mẫu có người làm video gốc mặc áo hoodie xám đứng ở nền. **TUYỆT ĐỐI LOẠI BỎ MỌI NGƯỜI DẪN QUAY THẬT / NHÂN VẬT MẶC HOODIE.** Định dạng của chúng ta **100% dẫn dắt bằng giọng đọc**, dành trọn khung hình cho người có mặt hoạt hình, động vật có mắt biểu cảm, cảnh cắt lớp và các miếng hài bằng hình.
>
> **NGÔN NGỮ MẶC ĐỊNH — TIẾNG VIỆT:** Lời đọc, phụ đề, thanh tiêu đề móc, bong bóng thoại và mọi chữ trên đạo cụ đều bằng **tiếng Việt** (trừ khi người dùng yêu cầu ngôn ngữ khác). Các video mẫu gốc là tiếng Anh: chỉ học hình ảnh, nhịp và bố cục; các quy tắc riêng cho tiếng Việt bên dưới (nhịp đọc theo âm tiết, cụm phụ đề, font có dấu) được ưu tiên hơn số liệu gốc.

---

## 1. Quy Trình Thực Hiện (Chủ đề + Thời lượng → MP4 hoàn chỉnh)

Khi người dùng đưa **chủ đề** và **thời lượng** (ví dụ `"Bạch tuộc qua mặt kẻ săn mồi thế nào", 60 giây` hoặc `"Đồ ăn nhanh thời La Mã cổ đại kỳ quặc ra sao", 90 giây`), làm lần lượt các bước sau:

1. **Xem ảnh mẫu trước tiên**: Mở các ảnh PNG và dải thời gian liên quan trong `./anh-mau/` trước khi code bất kỳ mặt nhân vật, bộ mắt, cảnh cắt lớp hay thành phần phụ đề nào. Không bao giờ vẽ phỏng đoán theo trí nhớ.
2. **Kịch bản & ngân sách nhịp độ**:
   - Tốc độ đọc tiếng Việt (đo bằng Edge TTS `vi-VN-NamMinhNeural` ở `+15–20%`): **235–245 âm tiết/phút**, tương đương nhịp 185–200 từ/phút của bản tiếng Anh gốc. Đếm theo âm tiết: `so_am_tiet = round(so_giay / 60 * 240)` (60 giây ≈ 240 âm tiết). Câu ngắn, khẩu ngữ tự nhiên như kể chuyện với bạn, có chút hài, không văn viết, không lan man.
   - Viết số bằng chữ khi muốn phụ đề hiện thành cụm (`bốn_trăm năm`); viết bằng chữ số (`400`) thì phụ đề hiện đúng con số đó.
   - Cấu trúc:
     - **Giây 0–3, móc hình ảnh**: Ngay nhịp đầu tiên cho thấy đối tượng phi lý/biểu cảm nhất (ví dụ cận mặt con vật buồn chán, đám đông đầu hoạt hình hoảng loạn, hoặc cảnh hành động ghép dồn dập) — **không có màn hình tiêu đề, không mở đầu chậm**.
     - **Nhịp chuyển cảnh**: Cứ mỗi **1,5–3,5 giây** phải có đổi cảnh, phóng to giật vào, đổi biểu cảm hoặc miếng hài bằng đạo cụ (`~18–25` lần cắt hình mỗi 60 giây).
3. **Tạo giọng đọc & mốc thời gian từng chữ trước**:
   - Tổng hợp giọng đọc tiếng Việt rõ ràng, nhiều năng lượng, giọng trò chuyện: mặc định Edge TTS `vi-VN-NamMinhNeural` (nam), hoặc `vi-VN-HoaiMyNeural` (nữ), tốc độ `+15–20%` (mặc định `+18%`); có thể thay bằng giọng Việt của ElevenLabs/MiniMax nếu người dùng có.
   - Dùng tập lệnh có sẵn `tap-lenh/giong_doc.py` (trong thư mục skill): viết lời đọc vào `loi_doc.txt`, **nối các âm tiết của cùng một cụm phụ đề bằng `_`** (`bạch_tuộc`, `kẻ_săn_mồi`, `màu_xanh`), rồi chạy `python3 <thư mục skill>/tap-lenh/giong_doc.py loi_doc.txt am_thanh/`. Kết quả: `giong_doc.mp3`, `am_tiet.json` (mốc từng âm tiết) và `phu_de.json` (mốc từng cụm, đã IN HOA). Tập lệnh tự thử lại khi dịch vụ Edge TTS ngắt kết nối tạm thời.
   - Lấy **mốc thời gian từng âm tiết/cụm từ** (ms bắt đầu/kết thúc chính xác) để điều khiển: (a) phụ đề từng chữ, (b) nhép môi bằng bộ hình miệng rời cho nhân vật đang nói, và (c) hiệu ứng âm thanh hài khớp chính xác theo khung hình.
4. **Kiến trúc xuất hình thuần code**:
   - **Bộ công cụ khuyên dùng**: **HTML5 Canvas 2D / SVG + Remotion hoặc Puppeteer** chụp từng khung hình tất định (`1080x1920 @ 30fps`, `window.__renderFrame(frame)`), đẩy sang **FFmpeg** (`libx264 -crf 17 -pix_fmt yuv420p -r 30`).
   - **Ảnh/đoạn phim thật + mặt vẽ bằng thuật toán**:
     - **Phông nền & thân người/động vật như thật**: Dùng ảnh/đoạn phim có sẵn từ kho ảnh, thật và sạch (ảnh trong máy/Pexels/Wikimedia/ảnh tạo sinh như thật, kèm mặt nạ tách nền trong suốt cho động vật và thân người ở tiền cảnh — **thân và động vật trông 100% như ảnh chụp thật**).
     - **Mặt cách điệu, mắt, đạo cụ, phụ đề, lớp cảnh cắt lớp**: Vẽ **100% bằng code SVG/Canvas sắc nét**, ghép thẳng lên toạ độ đầu/mắt đã neo/theo dõi của thân người và động vật thật.
   - **Không dùng `Math.random()`**: Mọi cái chớp mắt, đảo mắt, chu kỳ bước đi và hạt bụi PHẢI dùng bộ sinh số ngẫu nhiên có giá trị khởi tạo cố định (`mulberry32`) đánh chỉ số theo `frame`.
5. **Bắt buộc tự kiểm tra trước khi giao**:
   - Xuất bảng ảnh thu nhỏ dọc `2fps` từ MP4 hoàn chỉnh (`scale=270:480,tile=6x3`), so trực quan với `./anh-mau/`, sửa mọi lỗi mắt lệch, hình tách nền lơ lửng, phụ đề chồng lấn hay chuyển động cứng đờ trước khi giao.

---

## 2. Hai Hệ Thống Dán Mặt Cốt Lõi (Bản vẽ giải phẫu 1:1)

Toàn bộ cái hài đến từ **sự tương phản cố ý, sắc lẹm** giữa **thân người/động vật/môi trường 100% ảnh thật** và **mặt/mắt hoạt hình 2D phẳng, đậm nét, vẽ tay** dán gọn lên trên.

### Hệ A — Đầu hoạt hình 2D cách điệu trên thân người thật (`01`–`16`)

**KHÔNG** cố hoà trộn hay đổ bóng như thật đầu hoạt hình vào cổ trong ảnh. Giữ đầu tô màu phẳng 2D đè lên quần áo/bàn tay ảnh thật.

| Thuộc tính | Thông số hình ảnh chính xác |
|---|---|
| **Tỉ lệ đầu** | **To hơn một chút, 1,25x–1,40x** so với vai trong ảnh thật (đầu to kiểu búp bê lắc đầu, vừa phải, để gây cười; xem `01`, `12`, `16`) |
| **Hình khối đầu** | Cằm tròn hình trứng/bầu dục (rộng `220–340px` ở khung `1080x1920`), **viền mực ngoài màu than mờ, dày (`6–8px`, `#1B1917`, `lineJoin: round`)** |
| **Màu da** | **Tô phẳng đặc 100%** — tuyệt đối không chuyển màu phun mềm! Bảng màu: sáng `#E6BE98`, ngăm `#BE9874`, ô-liu `#B88E68`, nâu `#A67B5B`, đậm `#5B4030`. Tuỳ chọn một dải bóng mũi phẳng tối hơn (độ sáng `-12%`) |
| **Nét mực vẽ tay trên mặt (`2.5–3.5px` `#1B1917`)** | 2–3 nếp nhăn trán ngang hơi lượn sóng; hai nét sống mũi xiên + 2 chấm lỗ mũi hình giọt nước + cánh mũi cong; bọng mắt cong mảnh; nếp má dọc cho nhân vật lớn tuổi (`12`) |
| **Mắt hoạt hình** | Lòng trắng hình hạnh nhân/bầu dục kéo ngang rộng, **trắng tinh `#FFFFFF`**, viền `5–6px` `#1B1917`; **con ngươi chấm đặc nhỏ `#0F0F0F` (đường kính `14–20px`)** giật/đảo nhanh để nhìn vào đồ vật; 3 vạch mi nhỏ ở đuôi mắt cho nhân vật nữ (`12` bên trái); mí trên hạ ngang phẳng cho vẻ nghi ngờ/chán chường (`03`) |
| **Tóc & râu** | **Một màu đặc phẳng duy nhất** (`#3E2E0B`, `#523009`, `#959799`, `#1E1C1A`) với đường viền gồ ghề/lượn sóng tự nhiên, tuỳ chọn vài nét mực lơ thơ `1.5px` (`01`) |
| **3 góc đầu bắt buộc** | (1) **Chính diện** (`01`, `12`), (2) **Nghiêng** với mũi hoạt hình nhô ra + liếc ngang (`06`, `09`), (3) **Sau gáy** = hình tròn màu da phẳng + mũ tóc + viền đen, không có nét mặt (`07`) |
| **6 trạng thái miệng rời (đổi giật cục 8–10 lần/giây, xem `44`)** | 1. `binh_thuong`: nét mực phẳng/hơi trễ xuống (`16`)<br>2. `cau_may`: cung cong xuống lo lắng + nét môi dưới ngắn (`02`, `12` giữa)<br>3. `chu_O`: hình bầu dục tối nhỏ `#1E1E1E` (`01`/`44` giữa âm tiết)<br>4. `het_to`: khoang miệng tối lớn hình chữ nhật bo tròn `#1E1E1E` + thanh răng trên trắng tinh `#FFFFFF` + gò lưỡi đỏ thắm `#E31E24` + dải răng dưới trắng mảnh (`01`, `12`)<br>5. `nham_ngu`: mí mắt nhắm cong xuống + chữ `"Z"` trắng bay lên (`08`)<br>6. `che_den`: thanh chữ nhật đen đặc `#000000` đóng lên miệng lúc có tiếng bíp kiểm duyệt (`04`) |
| **Tông cảm xúc & hiệu ứng** | Phủ dần màu xanh băng nhạt kiểu nhân màu (`#8EB8FF`) + rung ngang `±3px` khi lạnh cóng (`15`); giọt nước bọt xanh lơ bay ra (`#35A7FF`) khi hét (`05`); dấu `?` đỏ thẫm lơ lửng (`#B81D1D`) khi bối rối (`09`); bong bóng thoại bầu dục trắng nhỏ (`#FFFFFF` + viền đen `3px`) cho câu ra lệnh hét lên (`11`) |

### Hệ B — Mắt hoạt hình biểu cảm & đạo cụ trên động vật thật (`17`–`33`)

**Động vật LUÔN giữ nguyên đầu và thân ảnh thật.** CHỈ thay mắt thật của chúng (và thêm lông mày/miệng/đạo cụ khi diễn miếng hài).

| Trạng thái biểu cảm | Thông số SVG/Canvas vẽ bằng thuật toán chính xác | Ảnh mẫu |
|---|---|---|
| **Nhìn chằm chằm mặc định / Mắt tròn lồi** | Lòng trắng bầu dục/tròn trắng tinh phẳng sắc nét `#FFFFFF` (không viền ngoài dày trên lông — mép sạch) + con ngươi chấm nhỏ `#0F0F0F` (`30–38%` bề rộng mắt), giật nhanh về phía đối tượng/người đang nói | `19`, `27`, `34` |
| **Giận dữ / Săn mồi** | Lòng trắng bị cắt gọn ngang phía trên bởi lông mày giận dày, xiên, màu tối/màu lông (nghiêng vào trong về sống mũi `±15–22°`) + hàm há (ảnh thật/hình tách nền) | `17`, `34` (sói đồng cỏ & lửng) |
| **Cún năn nỉ / khóc** | Viền ngoài xám đậm (`#3A3A3A`), lòng trắng màu kem (`#FAF2DC`), **con ngươi tròn bóng `#0F0F0F` cỡ lớn** với **2 chấm phản quang trắng**, **vũng nước mắt hình trăng khuyết xanh lơ sáng (`#19A2FF`)** dọc mí dưới + giọt nước mắt xanh chạy xuống có hoạt ảnh (`45`), lông mày buồn nâu xếch lên (`#4E443B`) | `18`, `45` |
| **Chán nản / Kiệt sức** | Lòng trắng bầu dục bị che 45% phía trên bởi mí mắt phẳng màu da/màu lông, nặng trĩu (sụp ra ngoài `-12°`) + con ngươi tối bị che một nửa | `21`, `26` |
| **Cam chịu / Bình thản chấp nhận** | Cận cực sát: mắt nhắm dần thành một nét mí cong ngang bình thản + lông mày cong (`33`) | `33` |
| **Con mồi hoảng loạn** | Lòng trắng mở to + **con ngươi chỉ là chấm đen li ti** (`18%` bề rộng) + phủ nhẹ tông xanh nhạt sợ hãi (`29`) | `29` |
| **Chết (mắt `X`)** | Chữ `X` đen mờ đặc, đậm (`#111111`, nét dày bo tròn) đóng thẳng lên từng mắt + tuỳ chọn lưỡi hồng thè ra (`#F08A9B`) + vệt máu truyện tranh đỏ tươi phẳng, thô (`#E51414`) | `25`, `30`, `37` |
| **Đạo cụ tách nền gây cười** | Dán đạo cụ PNG thật/hoạt hình thẳng lên động vật, không hoà trộn cầu kỳ: băng cá nhân + nhiệt kế điện tử `102.5°` + râu xám bông xù (`22`); miệng người hoạt hình to đang hét dán lên con nhện (`24`); ô che kiểm duyệt dạng ô vuông khảm (lưới 6x6 `#FFFFFF`/`#888888`) đè lên chi tiết nhạy cảm; tâm ngắm bắn tỉa đỏ (`#E52828`) khoá vào con mồi (`28`); vòng xoáy năng lượng kiểu hoạt hình Nhật xanh trong suốt khi tăng sức mạnh (`31`, `46`); vệt mây khói/bụi hoạt hình khi chạy nước rút (`32`) | `22`, `24`, `28`, `31`, `32`, `46` |

---

## 3. Vật Lý Rối Cắt Giấy & Ngữ Pháp Chuyển Động (Không cần dựng khung xương 3D)

Mọi chuyển động là **rối cắt giấy 2D cứng, giật gọn** (cảm giác ghép ảnh kiểu South Park / Monty Python). **Không bao giờ** dùng kiểu chuyển động chậm–nhanh–chậm của CSS lề mề, bồng bềnh cho các động tác gây cười.

| Động tác | Công thức / thời gian theo khung hình chính xác (`30fps`) | Ảnh mẫu |
|---|---|---|
| **Đi / Chạy / Bò nhanh** | Hình tách nền cứng tịnh tiến theo trục `x`, kèm nảy dọc `y -= abs(sin(t * 14)) * 18` + lắc kiểu con lắc `rot = sin(t * 14) * 6°` | `32`, `40`, `46` |
| **Nhép môi & gật đầu** | Đổi hình miệng tất định theo đường bao RMS của âm thanh (`ngam` < `0.08`, `chu_O` `0.08–0.22`, `het_to` > `0.22`, giữ tối thiểu `3 khung hình = 0.10s` để không nhấp nháy) + nhún đầu dọc nhẹ `2–4px` | `44` |
| **Quay người** | Lật ngang tức thì trong **1 khung hình** (`scaleX: 1 → -1`) HOẶC đổi hình đầu trong 1 khung hình từ `chinh_dien` → `nghieng` → `sau_gay` | `06`, `07` |
| **Đảo mắt & chớp mắt** | Con ngươi nhảy tức thì (`1–2 khung hình`, `easeOutExpo`) để nhìn người nói hoặc đạo cụ tiếp theo; chớp mắt tất định (nhắm `3 khung hình`) mỗi `2.5–4.5s` | `19`, `29` |
| **Phóng to giật gây cười** | Cắt cứng nhanh HOẶC phóng to gọn `0.20–0.35s` (`6–10 khung hình`, `easeOutCubic`) thẳng vào mặt nhân vật đang đơ/khóc (`tỉ lệ 1.0 → 1.45` hoặc `1.0 → 2.2`) | `05`, `18`, `24`, `33`, `45` |
| **Rơi / Lao / Lộn nhào** | Hình tách nền cứng đi theo cung parabol `(x + vx*t, y + vy*t + 0.5*g*t²)` với xoay tuyến tính `rot += 240°/s` (ví dụ lao xuống hang, rơi khỏi con tàu đang nghiêng) | `10`, `41` |
| **Chuyển tiêu cự** | Ảnh nền nhoè gọn (`filter: blur(8px–14px)`) khi cận cảnh tiền cảnh (`01`, `18`, `27`) và hết nhoè (`0px`) ở cảnh rộng; vai tiền cảnh trong khung qua vai nhoè `10–14px` (`20`) | `01`, `20`, `27` |
| **Lớp phủ thời gian trôi & chu kỳ** | (a) Mặt đồng hồ kim trắng mờ trong suốt (`độ mờ 0.14–0.22`) quay nhanh sau lưng đối tượng (`26`); (b) mũi tên tái chế vòng tròn mờ (`độ mờ 0.22`) quay chậm sau đối tượng đang lặp lại (`23`); (c) **đổi mùa** nhanh phía trên cảnh cắt lớp mỗi `0.75s` (Hè xanh → Đông tuyết → Thu cam → Xuân, `35`, `47`) | `23`, `26`, `35`, `47` |

---

## 4. Các Kiểu Cảnh Đặc Trưng & Bố Cục

1. **Sân khấu nhân vật/động vật tiêu chuẩn (`01`, `12`, `16`, `19`)**: Phông nền như ảnh thật, sạch (bầu trời/lãnh nguyên/rừng/biển/boong tàu) với hình tách nền sắc nét đứng vững ở trung cảnh (`y = 45–85%`), bóng đổ tiếp xúc hình elip nhẹ (`rgba(0,0,0,0.32)`, `nhoè 6px`) dưới chân/bàn chân thú, và tuỳ chọn mặt nạ cắt theo mặt nước (`16`) khi đứng dưới nước.
2. **Chia đôi màn hình kiểu cắt lớp ngang (`34`, `35`, `36`, `47`)**:
   - **Cắt lớp đất / hang (`34`, `35`)**: `40–45%` phía trên là môi trường mặt đất có nắng; mép cỏ/đất lởm chởm có vân chia khung theo chiều ngang; `55–60%` phía dưới là vân đất nâu đậm dưới lòng đất (`#2B180B`) với buồng hang tối rỗng (`#120803`), nơi các nhân vật dưới đất diễn cùng lúc với kẻ săn mồi trên mặt đất!
   - **Cắt lớp dưới nước (`36`)**: Dải chuyển màu nước xanh mòng két đậm (`#18666D` → `#071F24`) với tia nắng mờ phía trên, đáy biển đá, đàn cá tách nền đang bơi, và đạo cụ trên mặt nước (chân/ủng/lưới) thả xuống từ mép trên khung hình!
3. **Góc máy nghiêng chéo / đường chân trời xiên (`14`)**: Nghiêng toàn bộ môi trường + lan can `25–38°` trong khi nhân vật đầu hoạt hình bám nghiêng và đồ vật phía sau trượt xuống dốc.
4. **Ghép cảnh hành động hỗn loạn (`37`, `39`, `40`, `41`)**: Chồng 5–12 hình tách nền sắc nét cùng lúc — động vật lao tới, mảnh vỡ bay, dải nước lũ có hoạt ảnh ghép chạy dọc sàn hành lang (`40`), nốt nhạc `♪ ♫` lơ lửng trên dàn nhạc tách nền (`39`), hoặc người sống sót bị đóng băng trong một khối đá trong suốt theo nghĩa đen (`41`).
5. **Miếng hài so sánh kích thước theo nghĩa đen & bàn tay góc nhìn thứ nhất (`38`, `42`, `43`)**: Bàn tay người thật đã tách nền thò vào từ mép dưới/mép bên — bắt tay với chân thú (`38`), đỡ hai sinh vật tí hon trên lòng bàn tay mở để thấy ngay chênh lệch kích thước (`43`), hoặc hai bàn tay nhoè góc nhìn thứ nhất rẽ qua đám đông đầu hoạt hình (`42`).

---

## 5. Hệ Thống Phụ Đề & Xử Lý Hình Ảnh Chính Xác

Khác với phim tài liệu điện ảnh tông tối, **phong cách này SÁNG, SẮC NÉT, SẠCH VÀ DỨT KHOÁT**:
- **KHÔNG** quang sai màu, **KHÔNG** làm tối đậm các góc ảnh, **KHÔNG** hạt phim cổ điển! Giữ màu tươi và mép thật sắc.

### Quy chuẩn phụ đề khớp từng chữ (định dạng giọng đọc — `12`, `21`, `27`, `34`, `46`)
- **Chế độ**: **Mỗi lần 1 từ tiếng Việt** = một cụm `1–3` âm tiết (`BẠCH TUỘC`, `KẺ SĂN MỒI`, `2 GIỜ SÁNG`, `400 NĂM`). **Không bao giờ tách đôi một từ ghép** (sai: `BẠCH` rồi `TUỘC`). Hư từ ngắn đứng một mình (`có`, `và`, `thì`, `là`) được phép hiện riêng hoặc gộp vào cụm kế bên nếu nó hiện dưới `0.15s`. Khớp chặt với mốc thời gian lấy từ `phu_de.json`; mỗi cụm hiện từ lúc âm tiết đầu bắt đầu đến khi cụm sau bắt đầu.
- **Font**: Kiểu chữ không chân dạng hình học đậm, sạch, **có đủ dấu tiếng Việt**: `Montserrat Bold/ExtraBold` (khuyên dùng) hoặc `Be Vietnam Pro Bold`, nạp file `.ttf` từ thư mục dự án qua `@font-face` và `await document.fonts.ready`. **Không dùng** `Poppins` / `Rubik` (thiếu hoặc lỗi dấu tiếng Việt).
- **Kiểu chữ**: Thống nhất **IN HOA TOÀN BỘ** (khuyên dùng, giống các video gốc mã `jEceHkA4ZgU` & `Ubc27oraXSI`) HOẶC toàn chữ thường (như video gốc mã `GMNw3SjJCg0`) — mỗi video chọn một kiểu, không bao giờ trộn. Dùng `toUpperCase()` (xử lý đúng `đ → Đ`, `ữ → Ữ`).
- **Dấu tiếng Việt khi in hoa**: Chữ hoa có dấu chồng (`Ể`, `Ỗ`, `Ữ`, `Ầ`) cao hơn chữ thường khoảng `0.25em` — chừa khoảng trống phía trên khi tính vị trí, căn giữa theo khung chữ thực đo được (`measureText` → `actualBoundingBoxAscent/Descent`), bảo đảm dấu không bị cắt và không chạm mép vùng an toàn. Cụm dài quá `860px` thì giảm cỡ chữ cho vừa, không xuống dòng.
- **Cỡ chữ & viền**: `72–84px` ở khung `1080x1920`; tô trắng tinh `#FFFFFF` + viền ngoài đen đặc dày `#000000` (`12px`, `paint-order: stroke fill`, `lineJoin: round`) + bóng đổ mềm (`0 4px 10px rgba(0,0,0,0.55)`). **Không** tô chữ nhiều màu cầu vồng, **không** ô vàng kiểu karaoke!
- **Thời gian hiện chữ**: Hiện mờ dần gọn `0.10s` (`3 khung hình`) (độ hiện `0 → 1`) + phóng nhẹ (`0.90 → 1.0`, `easeOutQuad`) đúng lúc chữ bắt đầu được đọc (`46`).
- **Vị trí an toàn (tránh giao diện Shorts)**:
  - **Vùng an toàn trên** (mặc định): `x = 540px`, `y = 260–340px` (cách mép trên `14–18%` — tránh thanh trạng thái phía trên, không bao giờ che mắt nhân vật ở giữa!).
  - **Vùng an toàn dưới** (thay thế): `x = 540px`, `y = 1460–1540px` (cách mép trên `76–80%` — tránh lớp tiêu đề/mô tả ở đáy YouTube Shorts!) mỗi khi nửa trên khung hình có hành động chính (`27`, `32`).
- **Thanh tiêu đề móc dạng viên thuốc (chỉ 4–5s đầu, tuỳ chọn)**: Viên thuốc đen bo tròn (`rgba(0,0,0,0.88)`, `border-radius: 16px`, `padding: 12px 24px`) tại `y = 140px`, chứa tiêu đề móc tiếng Việt chữ trắng đậm 1–2 dòng (xem phần mở đầu của video gốc mã `5Q9tiox6n1M`) — bỏ qua nếu phụ đề từng chữ bắt đầu ngay từ `0.0s`.

---

## 6. Âm Thanh, Nhịp Độ & Đồng Bộ Hiệu Ứng Âm Thanh Hài

- **Giọng đọc**: `-14 LUFS`, cân bằng âm giọng trong và sáng, cắt khoảng lặng gọn (`<= 0.15s` giữa các câu, trừ quãng nghỉ hài cố ý `0.4s` trước cú phóng to phản ứng của câu chốt).
- **Nhạc nền**: Vòng lặp mộc cầm (marimba)/vĩ cầm gảy dây vui nhộn, nhẹ (cho chuyện động vật/hài) HOẶC piano/đàn dây tối giản, u ám, căng thẳng (cho chuyện sinh tồn rùng rợn/lịch sử), trộn nhỏ ở `-24 LUFS` để giọng đọc và hiệu ứng âm thanh nổi rõ.
- **Hiệu ứng âm thanh hài khớp theo khung hình (thiết yếu cho phong cách này!)**:
  - Tiếng `bụp` giòn nhẹ (`120Hz → 480Hz`, `45ms`) mỗi khi một con vật, hình tách nền hay đạo cụ hài mới xuất hiện.
  - Tiếng `vút` ngắn (`0.20s`) khi phóng to giật nhanh, hình tách nền lao xuống và chạy tung bụi.
  - Tiếng `bíp` (sóng sin `1000Hz`) khớp chính xác với thanh đen kiểm duyệt trên miệng (`04`).
  - Âm chốt hài / tiếng `tưng`, `rắc`, `tõm`, `xước đĩa` ngắn, hoặc vĩ cầm buồn dâng lên khi có mắt cún khóc (`18`), mắt `X` chết (`30`) và đạo cụ gây cười theo nghĩa đen (`22`, `38`).

---

## 7. Hàng Rào Chống Lỗi & Chất Lượng (Quy tắc không lỗi)

Mọi khung hình xuất ra PHẢI đạt cả 10 kiểm tra:

1. **Không hoodie / không người dẫn quay thật**: Không bao giờ đưa người dẫn nói chuyện vào bất kỳ đâu ở tiền cảnh hay hậu cảnh.
2. **Không trôi mắt/đầu**: Neo mọi đầu hoạt hình vào khớp cổ của thân `(coX, coY)` và mọi cặp mắt động vật vào toạ độ neo riêng của từng tài nguyên `(matTrai, matPhai, goc, tiLe)` trong cùng một nhóm biến đổi, để mặt KHÔNG BAO GIỜ trượt khỏi thân đang di chuyển!
3. **Không viền hình tách nền bẩn**: Bảo đảm mọi hình tách nền (động vật, thân người, bàn tay, đạo cụ) có mép trong suốt sạch với khử viền `1px` (`alphaPremultiply`) — **không bao giờ** để sót điểm ảnh viền trắng/xanh lởm chởm kiểu MS Paint quanh hình tách nền!
4. **Không viền chữ phụ đề bị nhọn**: Luôn đặt `ctx.lineJoin = "round"` và `ctx.miterLimit = 2` (hoặc CSS `paint-order: stroke fill`) để viền đen đậm không bị nhô gai ở các chữ có góc nhọn (`A`, `M`, `V`, `W`).
5. **Không đè giao diện Shorts**: Giữ mọi khuôn mặt, đạo cụ và phụ đề ngoài vùng bị che của YouTube Shorts: trên cùng `0–130px`, cột biểu tượng mép phải `x > 940px & y > 980px`, và dưới cùng `y > 1620px`.
6. **Không để phụ đề che mặt**: Tự động chuyển Y của phụ đề giữa vùng trên (`y = 300px`) và vùng dưới (`y = 1480px`) theo từng cảnh để phụ đề KHÔNG BAO GIỜ che mắt hoạt hình của nhân vật!
7. **Không biến hình khuôn mặt mượt rợn người**: Giữ nhép môi và đổi biểu cảm **giật gọn và rời rạc** (mỗi trạng thái miệng giữ tối thiểu `3 khung hình`) — biến hình đường cong dẻo quẹo giết chết cú hài.
8. **Không hình tách nền lơ lửng không chạm đất**: Mọi nhân vật/động vật đứng trên mặt đất PHẢI có bóng tiếp xúc hình elip nhẹ dưới chân/bàn chân; nhân vật dưới nước/lội nước PHẢI được cắt gọn tại đường mặt nước (`16`).
9. **Không font dự phòng, không lỗi dấu & không sinh số ngẫu nhiên thiếu giá trị khởi tạo**: `await document.fonts.ready` trước khung hình `0`; soi kỹ phụ đề tiếng Việt trong bảng ảnh thu nhỏ — không hiện ô vuông thay chữ, không dấu rơi lệch, không dấu bị viền đen nuốt; dùng `mulberry32(seed)` tất định cho mọi cái chớp mắt, hạt và độ nảy.
10. **Bắt buộc tự kiểm tra hình ảnh**: Xuất bảng ảnh thu nhỏ `2fps` từ MP4 hoàn chỉnh (`ffmpeg -i video.mp4 -vf "fps=2,scale=270:480,tile=6x3" bang_anh_%02d.jpg`), soi từng ô so với `./anh-mau/`, và sửa mọi lỗi trước khi giao bản cuối.

---

## 8. Danh Mục Khung Hình Mẫu (`./anh-mau/`)

> Ghi chú: Các khung đánh dấu *(bỏ qua hoodie ở nền)* có người làm video gốc ở phía sau — chỉ học mặt cách điệu, động vật, bố cục, ánh sáng và phụ đề; loại bỏ hoàn toàn người dẫn mặc hoodie.

| File | Nhóm | Cần khớp 1:1 điều gì |
|---|---|---|
| `01_nguoi_chinh_dien_mieng_het.png` | Mặt người | Đầu hoạt hình chính diện đang hét: viền dày `#1B1917`, da ngăm tô phẳng, mắt bầu dục trắng + con ngươi nhỏ, miệng há có răng + lưỡi đỏ, trên thân áo lông thật |
| `02_nguoi_chinh_dien_cau_may.png` | Mặt người | Biểu cảm chính diện cau mày lo lắng/khó chịu + mắt thả lỏng |
| `03_nguoi_chinh_dien_mi_nghi_ngo.png` | Mặt người | Mặt đơ nghi ngờ, mí trên phẳng nhắm hờ |
| `04_nguoi_thanh_den_che_mieng.png` | Mặt người | Thanh kiểm duyệt đen đặc `#000000` đóng lên miệng lúc tiếng bíp *(bỏ qua hoodie nhỏ ở nền)* |
| `05_nguoi_can_mat_het_vang_nuoc_bot.png` | Mặt người | Phóng to giật cận cảnh hét giận dữ + đạo cụ nước bọt văng xanh lơ gây cười |
| `06_nguoi_mat_nghieng_liec.png` | Mặt người | Đầu cách điệu góc nghiêng (mũi hoạt hình nhô ra + liếc ngang) trên thân ảnh thật |
| `07_nguoi_sau_gay_qua_vai.png` | Mặt người | Sau gáy hình tròn phẳng + mũ tóc ló vào hành lang *(bỏ qua hoodie nhỏ ở nền)* |
| `08_nguoi_ngu_nham_mat_zzz.png` | Mặt người | Mí nhắm ngủ + chữ `"Z"` trắng kiểu truyện tranh bay lên *(bỏ qua hoodie ở nền)* |
| `09_nguoi_boi_roi_dau_hoi.png` | Mặt người | Góc nghiêng + ký hiệu phản ứng `?` đỏ thẫm lơ lửng *(bỏ qua hoodie ở nền)* |
| `10_nguoi_kinh_hai_bam_mep.png` | Mặt người | Mặt kinh hãi mắt mở to trên thân thật đang bám mép, bên dưới là vực biển |
| `11_nguoi_bong_bong_thoai.png` | Mặt người | Thân mặc đồng phục thuyền trưởng + đầu cách điệu có râu + bong bóng thoại bầu dục trắng *(bỏ qua hoodie ở nền)* |
| `12_nguoi_dam_dong_nhieu_nhan_vat.png` | Đám đông người | Dàn đầu 2D cách điệu đa dạng (người già, mi dài, lễ phục, áo choàng) + phụ đề một chữ sắc nét ở trên *(bỏ qua hoodie nhỏ ở nền)* |
| `13_nguoi_dam_dong_nhin_tu_tren.png` | Đám đông người | Mặt cách điệu nhân vật chính ngước lên giữa đám đông đội mũ nhìn từ trên xuống bị nhoè |
| `14_nguoi_goc_may_nghieng_cheo.png` | Máy quay / Người | Boong tàu nghiêng chéo `~35°` + hành khách đầu hoạt hình hoảng loạn bám chặt *(bỏ qua hoodie nhỏ ở nền)* |
| `15_nguoi_lanh_coc_tong_xanh.png` | Hiệu ứng người | Mặt hoạt hình phủ dần màu xanh băng hạ thân nhiệt khi tàu chìm |
| `16_nguoi_ngu_dan_va_ca_heo.png` | Người + Động vật | Đầu ngư dân cách điệu trên bộ quần lội nước thật đứng dưới nước cạnh cá heo mắt tròn lồi *(bỏ qua hoodie ở nền)* |
| `17_thu_long_may_gian_ha_ham.png` | Mặt động vật | Ảnh sói thật với mắt hoạt hình trắng sắc nét + lông mày giận nâu xiên + hàm há |
| `18_thu_cun_khoc_nuoc_mat.png` | Mặt động vật | Sói cận cực sát: mắt bóng cỡ lớn có hai đốm phản quang + vũng nước mắt `#19A2FF` & giọt nước mắt + lông mày buồn |
| `19_thu_bo_ba_nhin_cham_cham.png` | Mặt động vật | Ba hình sói tách nền nhân bản với mắt tròn lồi trắng mở to nhìn chằm chằm |
| `20_thu_qua_vai_tien_canh_nhoe.png` | Khung hình / Độ sâu trường ảnh | Khung qua vai: vai tiền cảnh nhoè, đóng khung 3 con sói mắt tròn lồi đang nhìn chằm chằm |
| `21_thu_chan_nan_mi_sup.png` | Mặt động vật | Cá cần câu chính diện với mí sụp nặng nhắm hờ chán nản + phụ đề phía trên *(bỏ qua hoodie nhoè ở nền)* |
| `22_thu_dao_cu_hai_om_gia.png` | Đạo cụ động vật | Sứa dán băng cá nhân, nhiệt kế `102.5°` và râu xám bông xù |
| `23_thu_vong_mui_ten_chu_ky.png` | Thời gian / Chu kỳ | Mũi tên tái chế vòng tròn trong suốt mờ quay sau con vật đang trôi |
| `24_thu_nhen_mieng_het.png` | Mặt động vật | Nhện cận cực sát với mắt trắng tí hon + miệng hoạt hình đang hét được dán lên |
| `25_thu_mat_x_chet_bo_xuong.png` | Mặt động vật | Cá mập Greenland tiến lại gần con hải cẩu chết có mắt `X` đen đậm + bộ xương lộ ra *(bỏ qua hoodie nhỏ ở nền)* |
| `26_thu_dong_ho_thoi_gian_troi.png` | Lớp phủ thời gian | Mặt đồng hồ kim trong suốt mờ sau con cá mập chán nản (dòng chữ `"400 years"` có sẵn trong ảnh gốc; video của mình viết `400 NĂM`) *(bỏ qua hoodie nhỏ ở nền)* |
| `27_thu_ca_sau_chim_can_canh_nhoe.png` | Động vật + Độ sâu trường ảnh | Cận cá sấu & chim choi choi với mắt tròn lồi trắng sắc nét + nền nhoè độ sâu trường ảnh nông + phụ đề phía dưới *(bỏ qua hoodie nhoè ở nền)* |
| `28_thu_tam_ngam_ban_tia.png` | Tâm ngắm gây cười | Tâm ngắm chiến thuật đỏ khoá vào con mồi ở xa từ góc nhìn con quạ |
| `29_thu_con_moi_hoang_loan.png` | Mặt động vật | Hươu với mắt hoảng loạn con ngươi li ti + tông sợ hãi nhạt, bị bầy sói vây quanh *(bỏ qua hoodie nhỏ ở nền)* |
| `30_thu_mat_x_mau_ban.png` | Mặt động vật | Con mồi chết với mắt `X` đen, lưỡi hồng thè ra và vệt máu truyện tranh đỏ phẳng, thô |
| `31_thu_tang_suc_manh_hieu_ung.png` | Hiệu ứng hành động | Cua ẩn sĩ khoác hải quỳ với vòng xoáy năng lượng kiểu hoạt hình Nhật xanh phát sáng *(bỏ qua hoodie nhỏ ở nền)* |
| `32_thu_chay_nuoc_rut_bui.png` | Chuyển động hình tách nền | Hình con cua tách nền chạy nước rút để lại vệt mây bụi hoạt hình + phụ đề vùng an toàn dưới *(bỏ qua hoodie nhỏ ở nền)* |
| `33_thu_cam_chiu_can_mi.png` | Mặt động vật | Sóc đồng cỏ cận cực sát từ từ nhắm mắt cam chịu bình thản |
| `34_cat_lop_hang_dat_chia_doi.png` | Chia đôi cắt lớp | Cắt lớp mặt đất / dưới đất sạch: sói đồng cỏ săn mồi ở trên, lửng & sóc đồng cỏ ở dưới |
| `35_cat_lop_duoi_dat_doi_mua.png` | Cắt lớp thời gian | Mặt cắt dưới lòng đất với cảnh đổi mùa nhanh sang tuyết mùa đông ở trên *(bỏ qua hoodie ở nền)* |
| `36_cat_lop_duoi_nuoc_lua_ca.png` | Cắt lớp nước | Cắt lớp dưới nước: ủng ngư dân thòng xuống từ trên + cá heo mắt tròn lồi lùa đàn cá |
| `37_hanh_dong_san_moi_ghep_canh.png` | Ghép cảnh hành động | Cảnh săn hỗn loạn nhiều hình tách nền: người tiền sử + 3 con sói + tê giác mắt `X` & máu truyện tranh đỏ |
| `38_hanh_dong_bat_tay_chan_soi.png` | Miếng hài nghĩa đen | Cận chân sói tách nền bắt tay với bàn tay người thật |
| `39_hanh_dong_dan_nhac_not_nhac.png` | Ghép cảnh tập thể | Dàn nhạc hình tách nền đầu hoạt hình cách điệu + nốt nhạc `♪ ♫` lơ lửng |
| `40_hanh_dong_hanh_lang_lu_nuoc.png` | Hiệu ứng ghép | Hành khách đầu hoạt hình đang chạy + dải nước chảy xiết có hoạt ảnh ghép dọc hành lang *(bỏ qua hoodie ở nền)* |
| `41_hanh_dong_dong_bang_khoi_da.png` | Miếng hài nghĩa đen | Tàu đang chìm + thuyền cứu sinh chở người đầu hoạt hình + người sống sót bị đóng băng trong khối đá trong suốt theo nghĩa đen |
| `42_hanh_dong_tay_goc_nhin_thu_nhat.png` | Tay góc nhìn thứ nhất | Hai bàn tay ảnh thật nhoè góc nhìn thứ nhất rẽ qua đám đông đầu hoạt hình |
| `43_ti_le_long_ban_tay_so_sanh.png` | Miếng hài kích thước | Lòng bàn tay người thật mở ra đỡ hai hình nhện tách nền khác cỡ để so kích thước ngay lập tức |
| `44_thoi_gian_nhep_moi_doi_mieng.jpg` | **Dải thời gian** | `0.12s`/khung hình: đổi hình miệng rời khi nhép môi (`cau_may` ↔ `chu_O` ↔ `het_to`) |
| `45_thoi_gian_thu_khoc_phong_to.jpg` | **Dải thời gian** | `0.12s`/khung hình: phóng to giật + hoạt ảnh giọt nước mắt xanh rơi trên con sói đang năn nỉ |
| `46_thoi_gian_buoc_di_va_khoac_do.jpg` | **Dải thời gian** | `0.14s`/khung hình: hình tách nền cứng nảy bước + chớp sáng xanh khi khoác đồ + phụ đề khớp chữ hiện mờ dần |
| `47_thoi_gian_doi_mua_tua_nhanh.jpg` | **Dải thời gian** | `0.25s`/khung hình: mặt cắt dưới lòng đất + đổi mùa nhanh Hè → Đông → Thu → Xuân *(bỏ qua hoodie ở nền)* |
