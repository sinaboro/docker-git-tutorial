"""annotate.py - 교안 화면 캡처에 개인 정보 가림 + "여기를 보세요" 분홍 상자를 그린다.

    python tools/annotate.py           # tools/annot_base/* (원본) → docs/images/scr_*.png (가리고 상자 그린 것)
    python tools/annotate.py --sheet   # 확인용 미리보기(tools/annot_preview/sheetN.jpg)도 만든다

원본(annot_base)은 고치지 않는다 (공개 저장소에 올리지 않는다: .gitignore).
위치를 바꾸려면 아래 CROP · MASKS · BOXES 의 좌표만 고치고 다시 실행한다.
좌표는 원본 그림의 픽셀 (왼쪽, 위, 오른쪽, 아래).

원본 만드는 법
  - Docker Desktop · VS Code 창:  powershell -File tools/capture_window.ps1 -Title "Docker Desktop" -Out tools/annot_base/dk_x.png
  - localhost 웹 페이지:          chrome --headless=new --window-size=1000,300 --screenshot=tools/annot_base/br_x.png http://localhost:8080
                                  (주소창이 없으므로 URLBAR 에 적은 주소로 주소창 모양 띠를 그려 붙인다)
  - GitHub 웹(로그인 필요):        Claude in Chrome 화면 캡처(1536x756). 계정 이름은 화면에서 예시 아이디 hong 으로 바꿔 찍었다.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "tools" / "annot_base"
OUT = ROOT / "docs" / "images"
PINK = (255, 32, 140)
MASK_FILL = (214, 218, 224)

FONT = "C:/Windows/Fonts/malgunbd.ttf" if Path("C:/Windows/Fonts/malgunbd.ttf").exists() else None
FONT_R = "C:/Windows/Fonts/malgun.ttf" if Path("C:/Windows/Fonts/malgun.ttf").exists() else None

DK_AVATAR = (1151, 6, 1201, 56)  # Docker Desktop 오른쪽 위 계정 동그라미(이름 첫 글자)
DK_CROP = (0, 0, 1359, 540)      # 아래쪽 빈 공간은 잘라 낸다
GH_TOP = (1474, 12, 1512, 52)    # GitHub 오른쪽 위 프로필 그림

# 잘라 낼 영역 (가림·상자 좌표는 자르기 전 원본 기준)
CROP = {
    "dk_containers.png": DK_CROP, "dk_images.png": DK_CROP, "dk_compose.png": DK_CROP,
    "dk_bindmount.png": (0, 0, 1359, 420), "dk_volume.png": (0, 0, 1359, 420),
    "vs_terminal_menu.png": (0, 0, 1486, 400), "vs_terminal_profile.png": (0, 0, 1486, 560),
    "vs_terminal_ps.png": (0, 0, 1486, 560), "vs_diff.png": (0, 0, 1486, 300),
    "vs_commit_msg.png": (0, 0, 1486, 340), "vs_conflict.png": (0, 0, 1486, 400),
    "vs_conflict_done.png": (0, 0, 1486, 260),
    "br_nginx.png": (0, 0, 1000, 290), "br_bind.png": (0, 0, 1000, 130),
    "br_flask.png": (0, 0, 1000, 130), "br_compose.png": (0, 0, 1000, 130),
}

# 브라우저 헤드리스 캡처 위에 붙일 주소창 띠
URLBAR = {
    "br_nginx.png": "localhost:8080", "br_bind.png": "localhost:8080",
    "br_flask.png": "localhost:5000", "br_compose.png": "localhost:8000",
}

MASKS = {
    **{n: [DK_AVATAR] for n in ["dk_engine.png", "dk_containers.png", "dk_images.png", "dk_logs.png",
                                "dk_compose.png", "dk_bindmount.png", "dk_volume.png"]},
    "gh_new_repo.jpg": [(420, 50, 448, 84)],       # Owner 옆 프로필 그림
    "gh_code_zip.jpg": [(1474, 12, 1512, 52)],     # 오른쪽 위 프로필 그림
    # 5장 연습용 저장소(my-diary, 비공개) 화면: 프로필 그림 · noreply 메일 주소(숫자 ID)
    "gh_quick_setup.jpg": [GH_TOP, (136, 120, 164, 150)],
    "gh_pushed.jpg": [GH_TOP, (152, 120, 180, 150)],
    "gh_compare_banner.jpg": [GH_TOP, (152, 120, 180, 150)],
    "gh_pr_form.jpg": [GH_TOP, (152, 264, 198, 310)],
    "gh_pr_open.jpg": [GH_TOP, (150, 274, 198, 322), (150, 698, 198, 746)],
    "gh_pr_files.jpg": [GH_TOP],
    "gh_pr_confirm.jpg": [(150, 30, 198, 78), (150, 696, 198, 744), (226, 562, 706, 588), (1046, 716, 1080, 750)],
    "gh_pr_merged.jpg": [(150, 358, 198, 406), (1046, 643, 1080, 679), (249, 197, 273, 221)],
}

BOXES = {
    # Docker
    "dk_engine.png": [(12, 790, 132, 816), (17, 112, 241, 143)],
    "dk_containers.png": [(289, 220, 546, 260), (855, 320, 940, 345)],
    "dk_images.png": [(17, 144, 241, 175), (290, 338, 1320, 376)],
    "dk_logs.png": [(290, 220, 350, 250), (288, 532, 1282, 572)],
    "dk_bindmount.png": [(453, 220, 565, 258), (300, 340, 1190, 372)],
    "dk_volume.png": [(17, 208, 241, 239), (300, 140, 432, 192), (300, 310, 1320, 342)],
    "dk_compose.png": [(290, 312, 1110, 432), (856, 400, 952, 424)],
    "br_nginx.png": [(215, 18, 525, 64)],
    # VS Code
    "vs_explorer.png": [(256, 72, 276, 92), (366, 40, 484, 64), (8, 132, 46, 162), (46, 828, 102, 850)],
    "vs_terminal_menu.png": [(294, 6, 354, 30), (296, 36, 624, 60)],
    "vs_terminal_profile.png": [(1252, 444, 1300, 464), (1320, 444, 1338, 464), (1018, 178, 1332, 200)],
    "vs_terminal_ps.png": [(376, 476, 532, 497), (1236, 494, 1476, 514)],
    "vs_diff.png": [(8, 132, 46, 162), (62, 189, 348, 209), (986, 198, 1452, 224)],
    "vs_commit_msg.png": [(575, 40, 736, 64), (440, 92, 1200, 116)],
    "vs_conflict.png": [(444, 145, 1194, 169), (62, 168, 348, 208)],
    "vs_conflict_done.png": [(556, 40, 678, 64), (444, 145, 680, 170)],
    # GitHub
    "gh_new_repo.jpg": [(543, 50, 1114, 82), (989, 307, 1098, 340), (1022, 390, 1098, 422), (978, 595, 1114, 628)],
    "gh_code_zip.jpg": [(951, 193, 1058, 225), (674, 366, 1008, 398), (672, 518, 800, 547)],
    "gh_quick_setup.jpg": [(259, 124, 312, 145), (386, 496, 1360, 527)],
    "gh_pushed.jpg": [(155, 296, 1058, 416), (955, 256, 1042, 280)],
    "gh_compare_banner.jpg": [(155, 194, 1058, 242)],
    "gh_pr_form.jpg": [(203, 214, 500, 244), (210, 296, 1050, 327), (219, 423, 1042, 465), (855, 728, 1050, 756)],
    "gh_pr_open.jpg": [(577, 226, 712, 258), (227, 605, 404, 637)],
    "gh_pr_files.jpg": [(444, 224, 602, 260), (346, 378, 1492, 571)],
    "gh_pr_confirm.jpg": [(227, 310, 1010, 342), (227, 601, 348, 633)],
    "gh_pr_merged.jpg": [(154, 14, 250, 46), (895, 284, 1010, 316)],
}


def mask(im, rect):
    """개인 정보 자리를 회색으로 덮는다 (흐림은 다시 읽힐 수 있어 칠한다)."""
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = rect
    d.rounded_rectangle(rect, radius=6, fill=MASK_FILL)
    if FONT and y1 - y0 >= 18 and x1 - x0 >= 40:
        f = ImageFont.truetype(FONT, max(11, min(16, y1 - y0 - 10)))
        tw = d.textlength("가림", font=f)
        d.text(((x0 + x1 - tw) / 2, (y0 + y1) / 2), "가림", fill=(110, 116, 125), font=f, anchor="lm")


def add_urlbar(im, url):
    """헤드리스 캡처에는 주소창이 없어서, 위쪽에 주소창 모양 띠를 그려 붙인다."""
    bar_h = 46
    new = Image.new("RGB", (im.width, im.height + bar_h), (255, 255, 255))
    new.paste(im, (0, bar_h))
    d = ImageDraw.Draw(new)
    d.rectangle((0, 0, im.width, bar_h - 1), fill=(222, 225, 230))
    d.line((0, bar_h - 1, im.width, bar_h - 1), fill=(190, 194, 200))
    d.rounded_rectangle((70, 8, im.width - 20, bar_h - 9), radius=14, fill=(255, 255, 255))
    if FONT_R:
        f = ImageFont.truetype(FONT_R, 16)
        d.text((22, bar_h / 2), "←  →", fill=(95, 99, 104), font=f, anchor="lm")
        d.text((90, bar_h / 2), url, fill=(32, 33, 36), font=f, anchor="lm")
    return new, bar_h


def draw(name):
    im = Image.open(BASE / name).convert("RGB")
    for rect in MASKS.get(name, []):
        mask(im, rect)
    d = ImageDraw.Draw(im)
    # 선 굵기: PDF 에 줄어 들어갈 비율을 계산해서 종이 위에서 약 2.4pt 가 되게 한다
    cx0, cy0, cx1, cy1 = CROP.get(name, (0, 0, im.width, im.height))
    shown = min(482, (cx1 - cx0) * 0.6)
    w = max(3, round(2.4 * (cx1 - cx0) / shown))
    for x0, y0, x1, y1 in BOXES.get(name, []):
        g = w // 2 + 3
        d.rounded_rectangle((x0 - g, y0 - g, x1 + g, y1 + g), radius=w * 3, outline=PINK, width=w)
    im = im.crop((cx0, cy0, cx1, cy1))
    if name in URLBAR:
        im, _ = add_urlbar(im, URLBAR[name])
    # 테두리 한 줄 (흰 바탕 화면이 종이와 섞이지 않게)
    ImageDraw.Draw(im).rectangle((0, 0, im.width - 1, im.height - 1), outline=(176, 182, 190), width=2)
    out = OUT / ("scr_" + Path(name).stem + ".png")
    im.save(out, optimize=True)
    return im


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    made = []
    for src in sorted(p for p in BASE.iterdir() if p.suffix.lower() in (".png", ".jpg")):
        made.append((src.name, draw(src.name)))
    for name in set(BOXES) | set(MASKS) | set(CROP):
        if not (BASE / name).exists():
            print("원본 없음:", name)
    print(f"그림 {len(made)}장")
    if "--sheet" in sys.argv:
        sheet_dir = ROOT / "tools" / "annot_preview"
        sheet_dir.mkdir(exist_ok=True)
        for k in range(0, len(made), 4):
            group = made[k:k + 4]
            sheet = Image.new("RGB", (1540, 2 * 470), "white")
            for i, (_, im) in enumerate(group):
                t = im.copy()
                t.thumbnail((760, 460))
                sheet.paste(t, ((i % 2) * 770, (i // 2) * 470))
            sheet.save(sheet_dir / f"sheet{k // 4}.jpg", quality=85)


if __name__ == "__main__":
    main()
