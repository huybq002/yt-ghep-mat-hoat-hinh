---
name: ghep-mat-hoat-hinh
description: Ghép mặt hoạt hình lên ảnh thật — làm video dọc cho YouTube Shorts, Reels, TikTok (1080×1920, 30 khung hình/giây). Người và thú là ảnh thật, mặt, mắt, miệng vẽ 2D phẳng viền đen dán lên trên, chuyển cảnh nhanh 1,5–3,5 giây, lời đọc tiếng Việt khoảng 240 âm tiết/phút, phụ đề tiếng Việt mỗi lần một từ (1–3 âm tiết) in hoa trắng viền đen, hiệu ứng âm thanh bụp, vút, bíp. Chỉ có giọng đọc, KHÔNG có người dẫn mặc áo hoodie. Dựng hoàn toàn bằng code (Canvas/SVG, Chrome chạy ngầm, ffmpeg). Dùng khi người dùng đưa chủ đề và thời lượng, muốn video kiểu ghép mặt hoạt hình, mắt tròn lồi trên động vật, đầu hoạt hình trên người thật, cảnh cắt lớp hang đất hoặc dưới nước, hoặc nhắc tới "ghép mặt hoạt hình", "Hoodie Guy", "collage face".
---

# Ghép Mặt Hoạt Hình

Quy chuẩn đầy đủ nằm ở `HUONG_DAN_PHONG_CACH.md` trong thư mục skill này. **Đọc hết file đó trước khi làm bất cứ việc gì**, rồi làm đúng quy trình ở mục 1 của file.

## Thông tin cần có
- **Chủ đề** và **thời lượng** (số giây). Thiếu thì hỏi người dùng.
- Ngôn ngữ: mặc định **tiếng Việt** cho lời đọc, phụ đề và mọi chữ trên hình. Chỉ đổi khi người dùng yêu cầu rõ.
- Giọng: mặc định giọng nam `vi-VN-NamMinhNeural`; người dùng muốn giọng nữ thì dùng `vi-VN-HoaiMyNeural`.

## Tài nguyên trong skill
- `HUONG_DAN_PHONG_CACH.md` — quy chuẩn 1:1: mặt người, mắt thú, chuyển động, phụ đề, âm thanh, 10 điều kiện kiểm tra.
- `tap-lenh/giong_doc.py` — tạo giọng đọc tiếng Việt, kèm `phu_de.json` (mốc từng cụm phụ đề, đã in hoa) và `am_tiet.json` (mốc từng âm tiết).
- `anh-mau/` — 47 ảnh mẫu đánh số `01`–`47` (file hướng dẫn gọi ảnh theo số). Mở và xem ảnh liên quan trước khi code từng loại mặt, mắt, cảnh. Bỏ qua người mặc áo hoodie ở nền.

## Công cụ trên máy
- Node.js, Python 3, ffmpeg/ffprobe, Google Chrome. Chụp khung hình bằng `puppeteer-core` trỏ tới `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`, không cần tải thêm Chromium.
- Giọng đọc và mốc thời gian: viết lời vào `loi_doc.txt`, nối các âm tiết của cùng một cụm phụ đề bằng `_` (`bạch_tuộc`, `kẻ_săn_mồi`), rồi chạy `python3 ~/.claude/skills/ghep-mat-hoat-hinh/tap-lenh/giong_doc.py loi_doc.txt am_thanh/ [--giong vi-VN-HoaiMyNeural] [--toc-do +18%]`. Cần thư viện `edge-tts` (đã cài; nếu thiếu thì chạy `python3 -m pip install --user edge-tts`). Tập lệnh in ra số âm tiết/phút để chỉnh độ dài lời đọc.
- Font phụ đề: `Montserrat` Bold/ExtraBold (đủ dấu tiếng Việt) hoặc `Be Vietnam Pro` Bold. Tải file `.ttf` vào thư mục dự án, nạp bằng `@font-face`, chờ `document.fonts.ready` trước khung hình đầu tiên. Không dùng Poppins hay Rubik vì lỗi dấu.

## Cách làm
- Mỗi video làm trong một thư mục dự án riêng, không ghi vào thư mục skill.
- Ảnh, đoạn phim nền và thân người, thú: ưu tiên ảnh của người dùng hoặc ảnh có giấy phép tự do (Pexels, Wikimedia); tách nền sạch, không để viền trắng.
- Cuối cùng luôn xuất bảng ảnh thu nhỏ 2 khung hình/giây và tự kiểm tra như mục 7.10 của file hướng dẫn, sửa lỗi rồi mới giao file MP4.

## Deliverables: long video + Short teaser + publish kit (mandatory)

Every video produced with this skill ships as FOUR things, never just the long video:

1. `<topic>-long.mp4` - the full video.
2. `<topic>-short.mp4` - a 9:16, 20-40 s teaser whose only job is to make people want the long video.
3. `<topic>-publish.txt` - plain-text publish kit for YouTube (format below).
4. `<topic>-sources.md` - the source sheet (format below). Factual videos: mandatory. Pure fiction (lore, Roblox stories): one line saying the story is original fiction, plus credits for any real-world inspirations.

Build all three in the same run, from the same research dossier / script, so facts and credits stay consistent. Do the Short AFTER the long video is approved (it reuses its voice, look and assets), then the kit.

### Explainer craft rules (adopted from studying Kurzgesagt, Vox and Fern; see docs/research-vox-kurzgesagt-fern.md)
1. Claim table first. Before writing the script, list every factual claim (date, number, name, causal statement) with its source and a status: VERIFIED (read in the source text), SECONDARY (only in a summary or encyclopedia), DISPUTED, or LEGEND. Recompute every derived number (days between dates, ratios, percentages) instead of copying it.
2. Beat table before building: one row per script line or group: line -> what the viewer sees -> source of the visual. No beat without a visual that explains it.
3. Voice first, then time every graphic to the aligned words (already our method).
4. Default visual vocabulary for factual videos: map or diagram overlays, archival images with credits, primary-source quotes on screen, one data graphic per key number. No expert footage unless the user supplies it with rights.
5. One visual identity per series (palette, type, motion rules), written down in the skill; change world/structure per episode so the channel does not look templated.
6. Handmade feel is allowed: stepped (about 12 fps) motion for ink, stamps and cut-outs; smooth motion only for camera moves.
7. Reconstructions of real events are labelled "reconstruction" on screen; sensitive subjects (deaths, atrocities, living people) get a sources and dignity pass, no graphic imagery.
8. Corrections: keep a short changelog in the sources file and pin a correction comment if an error is found after publishing.

### Source sheet file (`<topic>-sources.md`)
```
# Sources - <title>
Status date: <date>. Method: <how claims were checked, and what was NOT checked>.
## Claim table
| # | Claim as spoken | Source (URL or document) | Status | How checked |
## Not verified / caveats
## Image, music and voice credits
## Changelog / corrections
```
Rules: a claim marked VERIFIED must have been read in the cited text, not recalled from memory; put the honest limits (for example "primary text not read") in the caveats; the description's SOURCES section links to this sheet's main sources.

### Short teaser rules
- Length 20-40 s (target 25-32 s), 1080x1920, 30 fps, same voice and visual identity as the long video so it reads as the same series. If the long video is already 9:16 short-form, make the teaser a different 20-40 s cut with its own hook instead of a trimmed copy.
- Structure: (1) hook in the first 2 s: a claim people believe or a number that surprises; (2) one correction / twist ("that's only half true"); (3) two or three hard facts shown as big on-screen graphics (counter, stamp, comparison bar, photo); (4) an OPEN LOOP: pose the real question and stop before answering it; (5) end card: full-video title + "Link below" + arrow.
- Never give the answer. The teaser must raise a question that only the long video answers.
- Facts in the Short must come from the same dossier as the long video (no new claims), and every number on screen must be spoken or labelled.
- Keep captions and key graphics inside the Shorts safe zone: nothing important in the top ~150 px, the bottom ~350 px or the right ~120 px (platform UI covers them). Word-by-word captions, large (about 60-70 px at 1080 wide).
- Own audio: voice + original music bed ducked under the voice + a few short hit/thump effects on stamps. Loudness about -15 to -16 LUFS.
- Review before delivery like the long video: render 12-16 stills across the timeline, check overlaps and the safe zone, run the flicker check, measure loudness, and say honestly what was and was not checked (you cannot hear audio).

### Publish kit file (`<topic>-publish.txt`)
One UTF-8 text file, written in the audience's language, with these sections in this order:

```
=== LONG VIDEO ===
TITLE (primary): <=70 chars, curiosity + keyword
TITLE (alternatives): 2-3 more
DESCRIPTION:
<2-3 line hook that repeats the open question>
<what the viewer will learn, 2-3 lines>
CHAPTERS (first at 0:00, at least 3, taken from the real beat timings):
0:00 ...
SOURCES & RESEARCH: <short honest note + list of main sources>
IMAGE / MUSIC / VOICE CREDITS: <licences; mention synthetic voice if used>
<call to action question for comments>
TAGS: comma-separated, <=500 characters total, most specific first
HASHTAGS: 3-5 (the first three show above the title)

=== SHORT ===
TITLE: <=60 chars, ends with a question or a cliff-hanger
DESCRIPTION: 1-2 lines + link to the long video + #Shorts
TAGS / HASHTAGS:
LINK TO LONG VIDEO: <paste the URL after upload; also set it as "Related video" in YouTube Studio>

=== PINNED COMMENT (long video) ===
<a question that invites a specific answer, plus the source list link or the next-topic poll>

=== PINNED COMMENT (Short) ===
<one line + the long-video link>

=== CHECKLIST BEFORE PUBLISHING ===
- [ ] chapter times checked against the final video
- [ ] source sheet attached and every VERIFIED claim really checked
- [ ] image licences/artists verified on the source pages
- [ ] statistics re-checked against primary sources
- [ ] synthetic-voice / altered-content disclosure set in YouTube Studio if it applies
- [ ] Short's "Related video" points to the long video
```

Rules for the kit: never invent facts, numbers or quotes that are not in the dossier; do not put personal data of the user in it; chapter times must come from the real alignment data, not guesses; keep titles honest (no promise the video does not keep).

## Ba giai đoạn: Dựng, Fix, Done

Trạng thái video nằm trong `STATE.md` ở thư mục dự án video: giai đoạn hiện tại, thể loại, quyết định đã chốt, việc tiếp theo, và các bài học chờ ghi. Session mới thì đọc file này trước, nếu có.

`<the-loai>` là tên ngắn không dấu của thể loại video (ví dụ `lich-su`, `dong-vat`, `khoa-hoc`). Bài học của mỗi thể loại nằm trong `references/lessons/<the-loai>.md` của thư mục skill này.

1. **Dựng**: xác định thể loại, đọc đúng file bài học của thể loại đó (nếu đã có), rồi làm theo quy trình của skill.
2. **Fix**: sửa theo phản hồi. Mỗi lần người dùng chê hoặc duyệt một cải tiến, ghi ngay một dòng vào mục bài học chờ trong `STATE.md`.
3. **Done** (chỉ khi người dùng nói đã xong):
   - Gộp các bài học chờ vào `references/lessons/<the-loai>.md`. Mỗi bài 1-2 dòng: triệu chứng, cách làm đúng, lý do. Bài trùng thì sửa bài cũ, bài sai thì xóa. Bài đưa được vào code hoặc template của skill thì sửa ở đó, không ghi chữ.
   - Lỗi kỹ thuật dùng chung mọi thể loại thì ghi vào `references/pitfalls.md`.
   - Commit riêng phần skill nếu thư mục skill nằm trong git.
   - Báo cho người dùng các bài đã ghi. Chỉ sau khi ghi và commit thành công mới bảo người dùng xóa session (`/clear`, hoặc xóa trong app). Không tự xóa file video hay dự án.
