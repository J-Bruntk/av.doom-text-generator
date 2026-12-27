"""Gerador de frases de teaser, feito somente em Python.

Para executar:  streamlit run app.py
Licença do código: MIT (c) 2026, colaboradores do Doomsday Text Generator
"""
import random
from io import BytesIO
from zipfile import ZipFile

import streamlit as st
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from fonte import FONTE_CARLITO

FORMATOS = {"Paisagem": (1920, 1080), "Quadrado": (1080, 1080), "Vertical": (1080, 1920)}

# tamanho, espaçamento, brilho, tom, granulado, cor
ESTILOS = {
    "Igual ao modelo": (54, 0.38, 0, 185, 0, "#FFFFFF"),
    "Roxo sombrio": (54, 0.45, 12, 235, 4, "#B57BFF"),
    "Brilho intenso": (54, 0.45, 14, 235, 0, "#FFFFFF"),
    "Película antiga": (52, 0.38, 3, 190, 18, "#FFFFFF"),
    "Sussurro": (38, 0.80, 1, 130, 6, "#FFFFFF"),
}
EFEITOS = ("Surgir e aproximar", "Abrir do centro", "Ganhar foco")
CONTROLES = ("tamanho", "espacamento", "brilho", "tom", "granulado", "cor")

IDEIAS = [
    "{assunto}: o retorno em {ano}",
    "{assunto}. Em {ano}, tudo muda",
    "{ano}\n{assunto}",
    "Nada será como antes\n{assunto}\n{ano}",
    "Você achou que tinha acabado?\n{assunto}\nEm {ano}",
]
FRASE_INICIAL = "As artes de Brawl Stars voltam em 2027"


def medir_linha(linha, fonte, espaco):
    """Largura da linha somando o espaço entre as letras."""
    return sum(fonte.getlength(letra) for letra in linha) + espaco * max(0, len(linha) - 1)


def quebrar_linhas(frase, fonte, espaco, limite):
    linhas, atual = [], ""
    for palavra in frase.split():
        tentativa = f"{atual} {palavra}".strip()
        if atual and medir_linha(tentativa, fonte, espaco) > limite:
            linhas.append(atual)
            atual = palavra
        else:
            atual = tentativa
    return linhas + [atual]


def criar_imagem(frase, formato, ajustes, cor, arquivo_fonte=None):
    """Desenha a frase centralizada sobre fundo preto."""
    largura, altura = FORMATOS[formato]
    tamanho, proporcao, brilho, tom, forca_grao = ajustes
    limite = largura * 0.88

    # diminui a letra até o texto caber na tela
    while True:
        fonte = ImageFont.truetype(BytesIO(arquivo_fonte or FONTE_CARLITO), int(tamanho))
        espaco = tamanho * proporcao
        linhas = quebrar_linhas(frase, fonte, espaco, limite)
        altura_linha = tamanho * 1.9
        cabe = all(medir_linha(l, fonte, espaco) <= limite for l in linhas)
        if (cabe and len(linhas) * altura_linha <= altura * 0.8) or tamanho <= 8:
            break
        tamanho *= 0.95

    camada = Image.new("L", (largura, altura), 0)
    pincel = ImageDraw.Draw(camada)
    y = altura / 2 - altura_linha * (len(linhas) - 1) / 2
    for linha in linhas:
        x = (largura - medir_linha(linha, fonte, espaco)) / 2
        for letra in linha:
            pincel.text((x, y), letra, font=fonte, fill=tom, anchor="lm")
            x += fonte.getlength(letra) + espaco
        y += altura_linha

    if brilho:
        halo = camada.filter(ImageFilter.GaussianBlur(brilho))
        camada = ImageChops.screen(camada, halo)
    imagem = ImageChops.multiply(camada.convert("RGB"), Image.new("RGB", camada.size, cor))
    if forca_grao:
        ruido = Image.effect_noise(imagem.size, forca_grao).convert("RGB")
        imagem = ImageChops.add(imagem, ruido, offset=-128)
    return imagem


def salvar_png(imagem):
    saida = BytesIO()
    imagem.save(saida, "PNG")
    return saida.getvalue()


def animar_quadro(base, preto, efeito, avanco):
    """Aplica o efeito escolhido; `avanco` vai de 0 (início) a 1 (fim)."""
    largura, altura = base.size
    entrada = min(1, avanco / 0.35)
    if efeito == "Abrir do centro":
        metade = max(1, round(largura * entrada / 2))
        area = (largura // 2 - metade, 0, largura // 2 + metade, altura)
        quadro = preto.copy()
        quadro.paste(base.crop(area), area[:2])
        return quadro
    if efeito == "Ganhar foco":
        return base.filter(ImageFilter.GaussianBlur(14 * (1 - entrada)))
    escala = 1 + 0.05 * avanco
    nova = (round(largura * escala), round(altura * escala))
    x, y = (nova[0] - largura) // 2, (nova[1] - altura) // 2
    ampliada = base.resize(nova, Image.Resampling.BICUBIC)
    return ampliada.crop((x, y, x + largura, y + altura))


def criar_animacao(imagens, segundos, efeito):
    """GIF em que cada cena surge do preto e volta para o preto."""
    quadros = []
    total = segundos * 10
    for imagem in imagens:
        base = imagem.copy()
        base.thumbnail((960, 960))
        preto = Image.new("RGB", base.size)
        for i in range(total):
            quadro = animar_quadro(base, preto, efeito, i / (total - 1))
            visibilidade = max(0, min(1, i / 9, (total - 1 - i) / 7))
            quadros.append(Image.blend(preto, quadro, visibilidade))
    saida = BytesIO()
    quadros[0].save(saida, "GIF", save_all=True, append_images=quadros[1:],
                    duration=100, loop=0)
    return saida.getvalue()


def compactar_cenas(imagens):
    """Junta o PNG de todas as cenas em um único arquivo ZIP."""
    saida = BytesIO()
    with ZipFile(saida, "w") as pacote:
        for numero, imagem in enumerate(imagens, 1):
            pacote.writestr(f"cena-{numero}.png", salvar_png(imagem))
    return saida.getvalue()


def aplicar_estilo():
    st.session_state.update(zip(CONTROLES, ESTILOS[st.session_state.estilo]))


def sortear_frase():
    assunto = st.session_state.assunto.strip() or "As lendas"
    st.session_state.roteiro = random.choice(IDEIAS).format(
        assunto=assunto, ano=st.session_state.ano)


st.set_page_config(page_title="Doomsday Text Generator", page_icon="🎬", layout="wide")
st.session_state.setdefault("roteiro", FRASE_INICIAL)
if "tamanho" not in st.session_state:
    st.session_state.estilo = "Igual ao modelo"
    aplicar_estilo()

with st.sidebar:
    st.selectbox("Estilo", list(ESTILOS), key="estilo", on_change=aplicar_estilo)
    st.slider("Tamanho da letra", 24, 160, key="tamanho")
    st.slider("Espaço entre letras", 0.0, 1.2, step=0.01, key="espacamento")
    st.slider("Brilho", 0, 30, key="brilho")
    st.slider("Intensidade", 60, 255, key="tom")
    st.slider("Granulado de filme", 0, 30, key="granulado")
    st.color_picker("Cor do texto", key="cor")
    formato = st.selectbox("Formato", list(FORMATOS))
    maiusculas = st.toggle("Tudo em maiúsculas")
    envio = st.file_uploader("Sua própria fonte", type=["ttf", "otf"])

st.title("Doomsday Text Generator")
previa = st.container()

roteiro = st.text_area("Frases (cada linha é uma cena, até 6)", key="roteiro", max_chars=600)
with st.expander("Sem ideias? Sorteie uma frase"):
    st.text_input("Assunto", "As artes de Brawl Stars", key="assunto", max_chars=60)
    st.number_input("Ano", 2000, 2100, 2027, key="ano")
    st.button("Sortear frase", on_click=sortear_frase)

frases = [linha.strip() for linha in roteiro.splitlines() if linha.strip()][:6]
if not frases:
    previa.info("Escreva uma frase para gerar a imagem.")
    st.stop()
if maiusculas:
    frases = [frase.upper() for frase in frases]

*ajustes, cor = [st.session_state[nome] for nome in CONTROLES]
try:
    imagens = [criar_imagem(frase, formato, ajustes, cor,
                            envio.getvalue() if envio else None) for frase in frases]
except OSError:
    st.error("Não foi possível ler a fonte. Envie outro arquivo .ttf ou .otf.")
    st.stop()

with previa:
    cena = 1
    if len(imagens) > 1:
        cena = st.radio("Cena", range(1, len(imagens) + 1), horizontal=True)
    st.image(imagens[cena - 1], width="stretch")
    st.download_button("Baixar imagem PNG", salvar_png(imagens[cena - 1]),
                       "teaser.png", "image/png", type="primary")
    if len(imagens) > 1:
        st.download_button("Baixar todas as cenas (ZIP)", compactar_cenas(imagens),
                           "cenas.zip", "application/zip")

segundos = st.slider("Duração de cada cena na animação (segundos)", 2, 6, 3)
efeito = st.selectbox("Efeito da animação", EFEITOS)
if st.button("Criar animação"):
    with st.spinner("Montando a animação…"):
        animacao = criar_animacao(imagens, segundos, efeito)
    st.image(animacao)
    st.download_button("Baixar GIF", animacao, "teaser.gif", "image/gif")
