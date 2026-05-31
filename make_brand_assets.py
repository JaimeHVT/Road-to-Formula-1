from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
import shutil

ROOT = Path(r"C:\Users\jtane\Documents\Codex\2026-05-31\quero-criar-o-seguinte-jogo-road")
SRC = Path(r"C:\Users\jtane\.codex\generated_images\019e7ee5-ea86-7950-b42f-40642b1fd980\ig_0735ed321353fdd5016a1c7f3abaf48191b52c1a6af88c2c48.png")
OUT = ROOT / "outputs"
FONT_BOLD = Path(r"C:\Windows\Fonts\arialbd.ttf")
FONT_REG = Path(r"C:\Windows\Fonts\arial.ttf")


def font(size, bold=True):
    return ImageFont.truetype(str(FONT_BOLD if bold else FONT_REG), size=size)


def fit_text(draw, text, max_width, start_size, min_size=24, bold=True):
    size = start_size
    while size >= min_size:
        fnt = font(size, bold)
        box = draw.textbbox((0, 0), text, font=fnt)
        if box[2] - box[0] <= max_width:
            return fnt
        size -= 2
    return font(min_size, bold)


def draw_shadowed(draw, xy, text, fnt, fill, shadow=(0, 0, 0, 210), stroke=0):
    x, y = xy
    for dx, dy, alpha in [(6, 8, 150), (2, 3, 210)]:
        draw.text((x + dx, y + dy), text, font=fnt, fill=shadow[:3] + (alpha,), stroke_width=stroke, stroke_fill=(0, 0, 0, alpha))
    draw.text((x, y), text, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=(8, 10, 13, 220))


def make_cover():
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC, OUT / "cover-art-background.png")
    img = Image.open(SRC).convert("RGBA")
    w, h = img.size
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    # Keep the title area legible while preserving the generated cover art.
    od.rectangle((0, 0, w, int(h * .43)), fill=(0, 0, 0, 108))
    for i in range(int(h * .52)):
        alpha = int(155 * (1 - i / (h * .52)))
        od.line((0, i, w, i), fill=(2, 4, 7, max(0, alpha)))
    od.rectangle((0, int(h * .81), w, h), fill=(0, 0, 0, 76))
    img = Image.alpha_composite(img, overlay)

    d = ImageDraw.Draw(img)
    title_font = fit_text(d, "ROAD TO", int(w * .82), 116)
    title_font_2 = fit_text(d, "FORMULA 1", int(w * .88), 116)
    sub_font = fit_text(d, "FROM KARTING TO THE PINNACLE", int(w * .70), 32, 20, False)

    x = int(w * .07)
    y = int(h * .055)
    draw_shadowed(d, (x, y), "ROAD TO", title_font, (246, 249, 255, 255), stroke=1)
    y2 = y + int(title_font.size * .88)
    draw_shadowed(d, (x, y2), "FORMULA 1", title_font_2, (246, 249, 255, 255), stroke=1)
    d.rectangle((x, y2 + title_font_2.size + 18, x + int(w * .54), y2 + title_font_2.size + 24), fill=(228, 72, 69, 255))
    d.text((x, y2 + title_font_2.size + 38), "FROM KARTING TO THE PINNACLE", font=sub_font, fill=(226, 232, 242, 235))

    # Small badge to make it read like a game cover.
    badge_x, badge_y = int(w * .07), int(h * .84)
    d.rounded_rectangle((badge_x, badge_y, badge_x + 220, badge_y + 62), radius=10, fill=(12, 16, 21, 210), outline=(244, 185, 66, 230), width=2)
    d.text((badge_x + 20, badge_y + 16), "CAREER MODE", font=font(25), fill=(244, 185, 66, 255))

    img.convert("RGB").save(OUT / "cover.png", quality=96)


def make_icon_base(size=1024):
    img = Image.new("RGBA", (size, size), (13, 16, 20, 255))
    d = ImageDraw.Draw(img)

    # Background speed stripes.
    for x in range(-size, size * 2, 84):
        d.polygon([(x, size), (x + 34, size), (x + size + 34, 0), (x + size, 0)], fill=(27, 34, 42, 255))

    # Circular helmet-like mark.
    cx, cy = size // 2, size // 2
    r = int(size * .37)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(240, 244, 250, 255))
    inner = r - int(size * .035)
    d.ellipse((cx - inner, cy - inner, cx + inner, cy + inner), fill=(228, 72, 69, 255))
    d.pieslice((cx - inner, cy - inner, cx + inner, cy + inner), start=210, end=40, fill=(244, 185, 66, 255))
    d.pieslice((cx - inner, cy - inner, cx + inner, cy + inner), start=30, end=160, fill=(72, 184, 216, 255))
    visor = (cx - int(size * .20), cy - int(size * .12), cx + int(size * .28), cy + int(size * .05))
    d.rounded_rectangle(visor, radius=int(size * .06), fill=(8, 10, 13, 255))
    d.rounded_rectangle((visor[0] + 16, visor[1] + 14, visor[2] - 28, visor[3] - 16), radius=int(size * .035), fill=(230, 247, 255, 235))

    # Open-wheel car hint under the helmet.
    car_y = int(size * .68)
    d.polygon([(int(size*.22), car_y), (int(size*.47), car_y-int(size*.11)), (int(size*.77), car_y-int(size*.02)), (int(size*.60), car_y+int(size*.07))], fill=(246, 249, 255, 255))
    d.polygon([(int(size*.22), car_y), (int(size*.49), car_y-int(size*.10)), (int(size*.42), car_y+int(size*.05))], fill=(228, 72, 69, 255))
    for wx in [int(size * .33), int(size * .66)]:
        d.ellipse((wx - 54, car_y + 18, wx + 54, car_y + 126), fill=(5, 6, 8, 255))
        d.ellipse((wx - 30, car_y + 42, wx + 30, car_y + 102), fill=(238, 244, 252, 255))
        d.ellipse((wx - 18, car_y + 54, wx + 18, car_y + 90), fill=(5, 6, 8, 255))

    # Subtle vignette.
    vignette = Image.new("L", (size, size), 0)
    vd = ImageDraw.Draw(vignette)
    for i in range(120):
        alpha = int(120 * (i / 119))
        vd.rectangle((i, i, size - i, size - i), outline=alpha)
    img.putalpha(Image.composite(Image.new("L", (size, size), 255), Image.new("L", (size, size), 220), vignette))
    return img


def make_icons():
    icon = make_icon_base()
    icon.save(OUT / "favicon.png")
    icon.resize((512, 512), Image.Resampling.LANCZOS).save(OUT / "app-icon.png")
    sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    icon.save(OUT / "favicon.ico", sizes=sizes)
    icon.save(OUT / "road-to-f1.ico", sizes=sizes)


if __name__ == "__main__":
    make_cover()
    make_icons()
    print("created cover.png, cover-art-background.png, favicon.png, app-icon.png, favicon.ico, road-to-f1.ico")
