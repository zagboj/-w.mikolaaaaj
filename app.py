from io import BytesIO
import streamlit as st
from PIL import Image, ImageDraw, ImageFont

st.set_page_config(
    page_title="Interaktywna Kartka Świąteczna",
    page_icon="🎅",
    layout="centered",
)

st.title("🎅 Interaktywna Kartka Świąteczna z Mikołajem")
st.write("Dostosuj swoją kartkę świąteczną za pomocą panelu bocznego!")

with st.sidebar:
  st.header("Ustawienia Kartki")
  hat_color = st.color_picker("Kolor czapki Mikołaja", "#D2232D")
  show_snowflakes = st.checkbox("Płatki śniegu w tle", value=True)
  snow_shift = st.slider(
      "Ruch śniegu (przesunięcie)",
      min_value=0,
      max_value=200,
      value=0,
      step=5,
      disabled=not show_snowflakes,
  )
  greeting = st.text_input("Napis na obrazku", "Wesolych Swiat!")

SCALE = 4
BASE_W, BASE_H = 800, 600
W, H = BASE_W * SCALE, BASE_H * SCALE


def s(val):
  return int(round(val * SCALE))


def s_box(box):
  return [s(x) for x in box]


def s_pts(pts):
  return [(s(x), s(y)) for x, y in pts]


def shade(rgb, factor):
  return tuple(max(0, min(255, int(c * factor))) for c in rgb)


def build_santa_card(hat_hex, show_snowflakes, snow_shift, greeting):
  BG_TOP = (210, 232, 255)
  BG_BOTTOM = (238, 247, 255)
  SNOW_COLOR = (255, 255, 255)
  SNOW_SHADOW = (214, 229, 245)
  RED = tuple(int(hat_hex.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4))
  DARK_RED = shade(RED, 0.72)
  SKIN = (255, 216, 186)
  CHEEK = (247, 175, 165)
  NOSE = (232, 138, 122)
  BEARD = (252, 252, 255)
  BEARD_SHADOW = (228, 234, 244)
  BLACK = (28, 28, 34)
  GOLD = (245, 195, 40)
  GOLD_DARK = (195, 145, 20)
  SACK_COLOR = (168, 118, 68)
  SACK_DARK = (122, 80, 40)
  GREEN = (36, 152, 78)
  BLUE = (56, 122, 218)

  img_hi = Image.new("RGB", (W, H), BG_TOP)
  draw = ImageDraw.Draw(img_hi)

  for y in range(H):
    t = y / max(1, H - 1)
    row_color = tuple(
        int(BG_TOP[c] * (1 - t) + BG_BOTTOM[c] * t) for c in range(3)
    )
    draw.line([(0, y), (W, y)], fill=row_color)

  draw.rectangle(s_box([0, 460, BASE_W, BASE_H]), fill=SNOW_COLOR)
  draw.ellipse(s_box([-100, 420, 450, 540]), fill=SNOW_COLOR)
  draw.ellipse(s_box([350, 425, 900, 540]), fill=SNOW_COLOR)

  draw.ellipse(s_box([235, 488, 430, 516]), fill=SNOW_SHADOW)
  draw.ellipse(s_box([435, 484, 675, 514]), fill=SNOW_SHADOW)

  if show_snowflakes:
    snowflakes = [
        (80, 70, 4),
        (170, 130, 6),
        (260, 60, 3),
        (380, 110, 5),
        (520, 75, 4),
        (650, 140, 6),
        (730, 65, 3),
        (120, 220, 5),
        (690, 230, 4),
        (450, 180, 3),
    ]
    sky_h = 445
    for x, y, r in snowflakes:
      nx = (x + snow_shift * 0.45) % BASE_W
      ny = (y + snow_shift) % sky_h
      draw.ellipse(
          s_box([nx - r, ny - r, nx + r, ny + r]),
          fill=SNOW_COLOR,
          outline=SNOW_SHADOW,
          width=1,
      )

  draw.rectangle(
      s_box([505, 235, 555, 285]), fill=GREEN, outline=BLACK, width=2
  )
  draw.rectangle(s_box([525, 235, 535, 285]), fill=RED)
  draw.rectangle(s_box([505, 255, 555, 265]), fill=RED)

  draw.rectangle(
      s_box([555, 225, 605, 275]), fill=BLUE, outline=BLACK, width=2
  )
  draw.rectangle(s_box([575, 225, 585, 275]), fill=GOLD)
  draw.rectangle(s_box([555, 245, 605, 255]), fill=GOLD)

  sack_pts = s_pts([(475, 290), (635, 290), (665, 495), (445, 495)])
  draw.polygon(sack_pts, fill=SACK_COLOR, outline=BLACK)
  draw.polygon(
      s_pts([(565, 290), (635, 290), (665, 495), (565, 495)]), fill=SACK_DARK
  )
  draw.line(
      s_pts([(475, 290), (635, 290), (665, 495), (445, 495), (475, 290)]),
      fill=BLACK,
      width=3,
  )

  draw.ellipse(s_box([495, 275, 615, 305]), fill=SACK_DARK, outline=BLACK, width=3)
  draw.rectangle(
      s_box([535, 282, 575, 298]), fill=RED, outline=BLACK, width=2
  )

  draw.rectangle(
      s_box([265, 415, 315, 480]), fill=RED, outline=BLACK, width=3
  )
  draw.rectangle(
      s_box([345, 415, 395, 480]), fill=DARK_RED, outline=BLACK, width=3
  )

  draw.rounded_rectangle(s_box([250, 470, 320, 505]), radius=s(12), fill=BLACK)
  draw.rounded_rectangle(s_box([345, 470, 415, 505]), radius=s(12), fill=BLACK)
  draw.ellipse(s_box([262, 476, 282, 484]), fill=(75, 75, 85))
  draw.ellipse(s_box([357, 476, 377, 484]), fill=(75, 75, 85))

  draw.rounded_rectangle(
      s_box([240, 265, 420, 425]), radius=s(45), fill=RED, outline=BLACK, width=3
  )
  draw.rounded_rectangle(
      s_box([345, 265, 420, 425]), radius=s(45), fill=DARK_RED
  )
  draw.rounded_rectangle(
      s_box([240, 265, 420, 425]), radius=s(45), outline=BLACK, width=3
  )

  draw.rectangle(s_box([322, 265, 338, 425]), fill=BEARD)

  draw.rectangle(s_box([243, 365, 417, 395]), fill=BLACK)
  draw.rectangle(
      s_box([305, 360, 355, 400]), fill=GOLD, outline=BLACK, width=3
  )
  draw.rectangle(
      s_box([317, 370, 343, 390]), fill=BLACK, outline=GOLD_DARK, width=1
  )

  draw.polygon(
      s_pts([(245, 285), (185, 235), (205, 215), (260, 265)]),
      fill=RED,
      outline=BLACK,
  )
  draw.line(
      s_pts([(245, 285), (185, 235), (205, 215), (260, 265), (245, 285)]),
      fill=BLACK,
      width=3,
  )
  draw.ellipse(
      s_box([165, 195, 210, 240]), fill=RED, outline=BLACK, width=3
  )

  draw.polygon(
      s_pts([(415, 285), (485, 320), (475, 345), (400, 315)]),
      fill=DARK_RED,
      outline=BLACK,
  )
  draw.line(
      s_pts([(415, 285), (485, 320), (475, 345), (400, 315), (415, 285)]),
      fill=BLACK,
      width=3,
  )
  draw.ellipse(
      s_box([465, 315, 505, 355]), fill=DARK_RED, outline=BLACK, width=3
  )

  draw.ellipse(
      s_box([280, 165, 380, 265]), fill=SKIN, outline=BLACK, width=3
  )
  draw.ellipse(s_box([292, 210, 312, 224]), fill=CHEEK)
  draw.ellipse(s_box([348, 210, 368, 224]), fill=CHEEK)

  draw.ellipse(s_box([305, 200, 317, 212]), fill=BLACK)
  draw.ellipse(s_box([343, 200, 355, 212]), fill=BLACK)
  draw.ellipse(s_box([307, 202, 311, 206]), fill=SNOW_COLOR)
  draw.ellipse(s_box([345, 202, 349, 206]), fill=SNOW_COLOR)
  draw.ellipse(
      s_box([321, 212, 339, 226]), fill=NOSE, outline=BLACK, width=2
  )

  draw.ellipse(s_box([270, 219, 390, 309]), fill=BEARD_SHADOW)
  draw.ellipse(
      s_box([270, 215, 390, 305]), fill=BEARD, outline=BLACK, width=2
  )
  draw.ellipse(
      s_box([285, 222, 330, 244]), fill=BEARD, outline=BLACK, width=2
  )
  draw.ellipse(
      s_box([330, 222, 375, 244]), fill=BEARD, outline=BLACK, width=2
  )

  draw.polygon(s_pts([(275, 180), (330, 95), (390, 180)]), fill=RED)
  draw.polygon(s_pts([(330, 95), (390, 180), (345, 180)]), fill=DARK_RED)
  draw.line(
      s_pts([(275, 180), (330, 95), (390, 180)]), fill=BLACK, width=3
  )

  draw.polygon(
      s_pts([(330, 95), (425, 130), (415, 155), (345, 120)]), fill=RED
  )
  draw.line(
      s_pts([(330, 95), (425, 130), (415, 155), (345, 120)]),
      fill=BLACK,
      width=3,
  )

  draw.rounded_rectangle(
      s_box([268, 165, 392, 192]), radius=s(12), fill=BEARD, outline=BLACK, width=3
  )
  draw.ellipse(
      s_box([408, 125, 444, 161]), fill=BEARD, outline=BLACK, width=3
  )

  if greeting:
    font = ImageFont.load_default(size=s(28))
    bbox = draw.textbbox((0, 0), greeting, font=font)
    text_w = bbox[2] - bbox[0]
    draw.text(
        ((W - text_w) // 2, s(520)), greeting, fill=BLACK, font=font
    )

  return img_hi.resize((BASE_W, BASE_H), resample=Image.Resampling.LANCZOS)


img = build_santa_card(hat_color, show_snowflakes, snow_shift, greeting)
st.image(img, use_container_width=True)

buf = BytesIO()
img.save(buf, format="PNG")
st.download_button(
    label="Pobierz kartkę (PNG)",
    data=buf.getvalue(),
    file_name="sw_mikolaj.png",
    mime="image/png",
)
