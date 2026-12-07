from io import BytesIO
import streamlit as st
from PIL import Image, ImageDraw

st.set_page_config(page_title="Św. Mikołaj nocą", page_icon="🎅")
st.title("🎅 Generator Św. Mikołaja nocą")
st.write("Dostosuj kartkę i pobierz gotowy obrazek.")

with st.sidebar:
  st.header("Ustawienia kartki")
  hat_color = st.color_picker("Kolor czapki Mikołaja", "#D2232D")
  greeting = st.text_input("Napis na obrazku", "Wesołych Świąt!")
  show_snow = st.checkbox("Pokaż śnieg na ziemi", value=True)

WIDTH, HEIGHT = 800, 600
BG_COLOR = (12, 20, 45)
STAR_COLOR = (255, 250, 210)
SNOW_COLOR = (225, 235, 250)
TREE_DARK = (15, 55, 35)
TREE_LIGHT = (25, 80, 50)
REINDEER_COLOR = (75, 45, 25)
REINDEER_DARK = (55, 30, 18)
SKIN = (255, 215, 185)
BEARD = (250, 250, 250)
BLACK = (25, 25, 30)
GOLD = (245, 195, 40)
SACK_COLOR = (165, 115, 65)
GREEN = (35, 150, 75)
BLUE = (55, 120, 215)

img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
draw = ImageDraw.Draw(img)

# Gwiazdy na niebie
stars = [
    (35, 45, 2),
    (130, 90, 3),
    (210, 40, 2),
    (310, 75, 3),
    (420, 50, 2),
    (515, 95, 3),
    (605, 45, 2),
    (690, 85, 3),
    (755, 55, 2),
    (95, 155, 2),
    (265, 130, 2),
    (480, 145, 2),
    (645, 150, 2),
    (735, 135, 2),
]
for x, y, r in stars:
  draw.ellipse([x - r, y - r, x + r, y + r], fill=STAR_COLOR)

# Śnieg / ziemia
if show_snow:
  draw.rectangle([0, 470, WIDTH, HEIGHT], fill=SNOW_COLOR)

# Choinki i renifer
draw.polygon([(90, 320), (45, 470), (135, 470)], fill=TREE_DARK)
draw.polygon([(700, 310), (650, 470), (750, 470)], fill=TREE_LIGHT)
draw.ellipse([160, 405, 230, 445], fill=REINDEER_COLOR)
draw.ellipse([215, 385, 250, 420], fill=REINDEER_DARK)

# Worek i prezenty
draw.ellipse([505, 355, 615, 475], fill=SACK_COLOR, outline=BLACK, width=2)
draw.rectangle([585, 420, 625, 460], fill=GREEN, outline=BLACK, width=2)
draw.rectangle([620, 430, 655, 465], fill=BLUE, outline=BLACK, width=2)

# Św. Mikołaj
draw.rectangle([380, 315, 495, 455], fill=hat_color, outline=BLACK, width=2)
draw.rectangle([380, 395, 495, 415], fill=BLACK)
draw.rectangle([422, 392, 452, 418], fill=GOLD, outline=BLACK, width=2)
draw.ellipse([392, 225, 482, 315], fill=SKIN, outline=BLACK, width=2)
draw.ellipse([397, 265, 477, 330], fill=BEARD, outline=BLACK, width=2)
draw.ellipse([418, 252, 426, 260], fill=BLACK)
draw.ellipse([448, 252, 456, 260], fill=BLACK)
draw.polygon([(392, 235), (437, 165), (482, 235)], fill=hat_color, outline=BLACK)
draw.ellipse([472, 185, 502, 215], fill=BEARD, outline=BLACK, width=2)

if greeting:
  text_color = BLACK if show_snow else STAR_COLOR
  draw.text((330, 510), greeting, fill=text_color)

st.image(img, use_container_width=True)

buf = BytesIO()
img.save(buf, format="PNG")
st.download_button(
    label="Pobierz obrazek (PNG)",
    data=buf.getvalue(),
    file_name="sw_mikolaj.png",
    mime="image/png",
)
