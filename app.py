import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import qrcode
import io

st.set_page_config(page_title="University Poster Generator", layout="wide")

st.sidebar.header("Poster Settings")

# Inputs
title = st.sidebar.text_input("Poster Title", "Welcome to Tech Fest 2025!")
subtitle = st.sidebar.text_input("Subtitle", "Organized by Computer Science Department")
footer = st.sidebar.text_input("Footer", "Contact: cs-dept@university.edu")
qr_data = st.sidebar.text_input("QR Code Data (URL/Info)", "https://university.edu/events")

bg_color = st.sidebar.color_picker("Background Color", "#0A192F")
text_color = st.sidebar.color_picker("Text Color", "#FFFFFF")

logo_file = st.sidebar.file_uploader("Upload University Logo", type=["png", "jpg", "jpeg"])

# Canvas size
poster_width, poster_height = 800, 1000
poster = Image.new("RGB", (poster_width, poster_height), bg_color)
draw = ImageDraw.Draw(poster)

# Load fonts
try:
    title_font = ImageFont.truetype("arialbd.ttf", 50)
    subtitle_font = ImageFont.truetype("arial.ttf", 35)
    footer_font = ImageFont.truetype("arial.ttf", 25)
except:
    title_font = ImageFont.load_default()
    subtitle_font = ImageFont.load_default()
    footer_font = ImageFont.load_default()

# --- Add Logo ---
if logo_file:
    logo = Image.open(logo_file).convert("RGBA")
    logo.thumbnail((150, 150))
    poster.paste(logo, (int((poster_width - logo.width) / 2), 40), logo)

# --- Add Title ---
draw.text((poster_width/2, 220), title, font=title_font, fill=text_color, anchor="mm")

# --- Add Subtitle ---
draw.text((poster_width/2, 300), subtitle, font=subtitle_font, fill=text_color, anchor="mm")

# --- Generate & Add QR Code ---
if qr_data.strip():
    qr_img = qrcode.make(qr_data)
    qr_img = qr_img.resize((200, 200))
    poster.paste(qr_img, (int((poster_width - 200) / 2), 400))

# --- Add Footer ---
draw.text((poster_width/2, 700), footer, font=footer_font, fill=text_color, anchor="mm")

# Show poster
st.subheader("📌 Poster Preview")
st.image(poster, use_container_width=True)

# Download button
buf = io.BytesIO()
poster.save(buf, format="PNG")
byte_im = buf.getvalue()

st.download_button(
    label="⬇️ Download Poster as PNG",
    data=byte_im,
    file_name="university_poster.png",
    mime="image/png"
)
