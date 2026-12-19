#!/usr/bin/env python3
"""Tạo giọng đọc tiếng Việt bằng Edge TTS + mốc thời gian theo cụm từ cho phụ đề.

Cách viết lời đọc (loi_doc.txt): nối các âm tiết của MỘT cụm phụ đề bằng dấu gạch dưới,
ví dụ:  "Bạn có biết bạch_tuộc có ba quả_tim và máu màu_xanh không?"
Mỗi cụm (cách nhau bởi khoảng trắng) = một lần hiện phụ đề (1–3 âm tiết).
Dấu "_" bị bỏ đi trước khi đọc, nên không ảnh hưởng giọng.

Dùng:
  python3 giong_doc.py loi_doc.txt thu_muc_ra [--giong vi-VN-NamMinhNeural] [--toc-do +18%]
Kết quả:
  thu_muc_ra/giong_doc.mp3  giọng đọc
  thu_muc_ra/am_tiet.json   mốc từng âm tiết [{chu, bat_dau, ket_thuc}] (giây)
  thu_muc_ra/phu_de.json    mốc từng cụm phụ đề [{chu, bat_dau, ket_thuc}] (chữ đã IN HOA)
"""
import argparse, asyncio, json, os, re, sys, time

import edge_tts


def bo_dau_cau(cum):
    cum = re.sub(r"^[\"'“”‘’(\[«…]+", "", cum)
    cum = re.sub(r"[\"'“”‘’)\]»…,.!?;:]+$", "", cum)
    return cum


async def tong_hop(van_ban, giong, toc_do, duong_dan_mp3):
    c = edge_tts.Communicate(van_ban, giong, rate=toc_do, boundary="WordBoundary")
    am_tiet = []
    with open(duong_dan_mp3, "wb") as f:
        async for goi in c.stream():
            if goi["type"] == "audio":
                f.write(goi["data"])
            elif goi["type"] == "WordBoundary":
                bd = goi["offset"] / 1e7
                am_tiet.append({"chu": goi["text"], "bat_dau": round(bd, 3),
                                "ket_thuc": round(bd + goi["duration"] / 1e7, 3)})
    return am_tiet


def gop_cum(loi_doc, am_tiet):
    cac_cum = []
    for cum in loi_doc.split():
        c = bo_dau_cau(cum)
        if not c:
            continue
        phan = [p for p in c.split("_") if p]
        cac_cum.append((" ".join(phan), phan))
    can = sum(len(p) for _, p in cac_cum)
    if can != len(am_tiet):
        print(f"CẢNH BÁO: lời đọc có {can} âm tiết nhưng Edge TTS trả {len(am_tiet)} mốc "
              f"(thường do số/ký hiệu bị đọc khác). Phụ đề sẽ hiện theo từng âm tiết; "
              f"nên viết số bằng chữ (vd 'bốn_trăm năm').", file=sys.stderr)
        return [{"chu": a["chu"].upper(), "bat_dau": a["bat_dau"], "ket_thuc": a["ket_thuc"]}
                for a in am_tiet]
    phu_de, i = [], 0
    for chu, phan in cac_cum:
        doan = am_tiet[i:i + len(phan)]
        i += len(phan)
        phu_de.append({"chu": chu.upper(), "bat_dau": doan[0]["bat_dau"],
                       "ket_thuc": doan[-1]["ket_thuc"]})
    return phu_de


def main():
    ap = argparse.ArgumentParser(description="Tạo giọng đọc tiếng Việt + mốc phụ đề.")
    ap.add_argument("loi_doc", help="file lời đọc .txt")
    ap.add_argument("thu_muc_ra", help="thư mục chứa kết quả")
    ap.add_argument("--giong", default="vi-VN-NamMinhNeural",
                    help="vi-VN-NamMinhNeural (nam) hoặc vi-VN-HoaiMyNeural (nữ)")
    ap.add_argument("--toc-do", default="+18%", help="tốc độ đọc, vd +15%%, +20%%")
    a = ap.parse_args()
    loi_doc = open(a.loi_doc, encoding="utf-8").read().strip()
    os.makedirs(a.thu_muc_ra, exist_ok=True)
    mp3 = os.path.join(a.thu_muc_ra, "giong_doc.mp3")
    for lan in range(4):  # dịch vụ Edge TTS thỉnh thoảng ngắt kết nối tạm thời
        try:
            am_tiet = asyncio.run(tong_hop(loi_doc.replace("_", " "), a.giong, a.toc_do, mp3))
            break
        except edge_tts.exceptions.EdgeTTSException as loi:
            if lan == 3:
                raise
            print(f"Lỗi tạm thời từ Edge TTS ({type(loi).__name__}), thử lại...", file=sys.stderr)
            time.sleep(2 + lan * 3)
    phu_de = gop_cum(loi_doc, am_tiet)
    for ten, du_lieu in (("am_tiet.json", am_tiet), ("phu_de.json", phu_de)):
        with open(os.path.join(a.thu_muc_ra, ten), "w", encoding="utf-8") as f:
            json.dump(du_lieu, f, ensure_ascii=False, indent=1)
    dai = am_tiet[-1]["ket_thuc"] if am_tiet else 0
    nhip = round(len(am_tiet) / dai * 60) if dai else 0
    print(f"XONG: {len(am_tiet)} âm tiết, {len(phu_de)} cụm phụ đề, ~{dai:.1f} giây, "
          f"~{nhip} âm tiết/phút")


if __name__ == "__main__":
    main()
