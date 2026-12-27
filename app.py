import io
import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageFilter

st.set_page_config(page_title="Doomsday Text Generator", page_icon="🎬", layout="wide")

st.markdown("""
<style>
.stApp{background:#050505;color:#f2f2f2}
h1,h2,h3,p,label{color:#f2f2f2}
.hero{text-align:center;padding:1.2rem 0}
.hero p{color:#999;letter-spacing:.2em;font-size:.75rem}
.hero h1{letter-spacing:.12em}
.stTextArea textarea{background:#101010;color:white}
div[data-testid="stDownloadButton"] button{background:#eee;color:#080808;font-weight:700}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><p>CINEMATIC TEXT CREATOR</p><h1>DOOMSDAY TEXT GENERATOR</h1><p>UMA FRASE. UM GRANDE ANÚNCIO.</p></div>', unsafe_allow_html=True)

def load_font(upload, size):
    if upload:
        try:
            return ImageFont.truetype(io.BytesIO(upload.getvalue()), size)
        except Exception:
            st.warning("Não foi possível carregar a fonte. Usando a fonte padrão.")
    for path in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    return ImageFont.load_default()

def make_image(text, width, height, size, spacing, glow, opacity, upload):
    base = Image.new("RGBA", (width, height), (0, 0, 0, 255))
    font = load_font(upload, size)
    layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    chars = list(text)
    widths = [draw.textlength(c, font=font) for c in chars]
    total = sum(widths) + max(0, len(chars)-1)*spacing
    scale = min(1.0, width*.90/max(total, 1))
    x = (width-total)/2
    y = height/2
    for char, char_width in zip(chars, widths):
        draw.text((x, y), char, font=font,
                  fill=(opacity, opacity, opacity, 255), anchor="mm")
        x += char_width + spacing
    if scale < 1:
        new_width = max(1, int(width*scale))
        layer = layer.resize((new_width, height), Image.Resampling.LANCZOS)
        centered = Image.new("RGBA", (width, height), (0,0,0,0))
        centered.alpha_composite(layer, ((width-new_width)//2, 0))
        layer = centered
    if glow:
        base = Image.alpha_composite(base, layer.filter(ImageFilter.GaussianBlur(glow)))
    return Image.alpha_composite(base, layer).convert("RGB")

left, right = st.columns([.9, 1.1], gap="large")
with left:
    st.subheader("01 / PERSONALIZE")
    phrase = st.text_area("Sua frase", "AS ARTES DE BRAWL STARS VOLTAM EM 2027", height=100, max_chars=180)
    c1, c2 = st.columns(2)
    with c1:
        size = st.slider("Tamanho da fonte", 18, 100, 42)
        spacing = st.slider("Espaçamento das letras", 0, 22, 8)
    with c2:
        glow = st.slider("Brilho", 0, 30, 8)
        opacity = st.slider("Intensidade do branco", 50, 255, 230)
    fmt = st.selectbox("Formato", ["Paisagem — 1920 × 1080", "Quadrado — 1080 × 1080", "Vertical — 1080 × 1920"])
    dims = {"Paisagem — 1920 × 1080":(1920,1080), "Quadrado — 1080 × 1080":(1080,1080), "Vertical — 1080 × 1920":(1080,1920)}
    upload = st.file_uploader("Fonte personalizada (.TTF ou .OTF) — opcional", type=["ttf","otf"])
    st.caption("O texto e a fonte são processados durante sua sessão.")

with right:
    st.subheader("02 / PRÉ-VISUALIZAÇÃO")
    if phrase.strip():
        w, h = dims[fmt]
        result = make_image(phrase.strip(), w, h, size, spacing, glow, opacity, upload)
        st.image(result, use_container_width=True)
        data = io.BytesIO()
        result.save(data, format="PNG")
        st.download_button("BAIXAR IMAGEM PNG ↓", data=data.getvalue(),
                           file_name="doomsday-text.png", mime="image/png",
                           use_container_width=True)
    else:
        st.info("Digite uma frase para visualizar sua arte.")

st.divider()
st.markdown('<div class="hero"><p>ESCREVA · PERSONALIZE · EXPORTE</p><p>DOOMSDAY TEXT GENERATOR</p></div>', unsafe_allow_html=True)
