#!/usr/bin/env python3
"""스테이양촌 OG 이미지(1200x630) 생성 스크립트."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
PAPER = (251, 248, 241)
INK = (32, 37, 31)
INK2 = (89, 98, 90)
MOSS = (60, 81, 67)
CLAY = (168, 95, 63)
LINE = (224, 216, 200)

SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"
SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# 은은한 배경 원 (해)
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.ellipse([880, -140, 1320, 300], fill=CLAY + (26,))
od.ellipse([880, -140, 1320, 300], outline=CLAY + (60,), width=2)
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

f_kicker = ImageFont.truetype(SANS, 24)
f_title = ImageFont.truetype(SERIF, 126)
f_sub = ImageFont.truetype(SERIF, 36)
f_small = ImageFont.truetype(SANS, 24)
f_tiny = ImageFont.truetype(SANS, 20)


def tracked(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


# 상단 kicker
tracked(d, (92, 84), "STAY YANGCHON", f_kicker, MOSS, 7)
d.text((92, 124), "논산 양촌면 · 농어촌민박 독채", font=f_small, fill=INK2)

# 제목
d.text((86, 186), "스테이양촌", font=f_title, fill=INK)

# 부제
d.text((92, 364), "논산천을 마주한 독채", font=f_sub, fill=INK2)
d.text((92, 410), "핀란드 사우나 · 계절 수영장 · 화덕과 불멍", font=f_sub, fill=INK2)

# 구분선
d.line([(92, 498), (1108, 498)], fill=LINE, width=1)

# 하단 정보
d.text((92, 516), "충청남도 논산시 양촌면 매죽헌로 1684-33", font=f_small, fill=INK)
d.text((92, 556), "0507-1427-5124   ·   최대 8인   ·   체크인 15:00 / 체크아웃 11:00", font=f_small, fill=INK2)
d.text((92, 590), "airbnb.co.kr/rooms/891688816634408695", font=f_tiny, fill=MOSS)

img.save("assets/og-cover.png", "PNG", optimize=True)
print("saved")
