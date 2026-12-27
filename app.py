from __future__ import annotations

import io
import textwrap
from typing import Optional

import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# ------------------------------------------------------------
# CONFIGURAÇÃO DA PÁGINA
# ------------------------------------------------------------

st.set_page_config(
    page_title="Estúdio de Textos Cinematográficos",
    page_icon="🎬",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background: #050505;
            color: #f4f4f4;
        }
        [data-testid="stHeader"] {
            background: rgba(0, 0, 0, 0);
        }
        .cabecalho {
            text-align: center;
            padding: 1.5rem 0 1rem;
        }
        .cabecalho .sobretitulo {
            color: #999;
            font-size: .72rem;
            letter-spacing: .28em;
        }
        .cabecalho h1 {
            color: #f5f5f5;
            font-size: clamp(1.8rem, 4vw, 3.2rem);
            letter-spacing: .12em;
            font-weight: 500;
        }
        .cabecalho .descricao {
            color: #888;
            letter-spacing: .08em;
            font-size: .82rem;
        }
        h2, h3, label, p {
            color: #ededed;
        }
        div[data-testid="stDownloadButton"] button {
            background: #eeeeee;
            color: #080808;
            border: 0;
            border-radius: 3px;
            font-weight: 700;
            min-height: 3rem;
        }
        div[data-testid="stDownloadButton"] button:hover {
            background: #cccccc;
            color: #080808;
        }
        .ajuda {
            color: #888;
            font-size: .78rem;
            line-height: 1.6;
        }
        .rodape {
            text-align: center;
            color: #777;
            font-size: .72rem;
            letter-spacing: .16em;
            padding: 1.5rem 0;
        }
        hr {
            border-color: #292929;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="cabecalho">
        <p class="sobretitulo">ESTÚDIO CRIATIVO • EDIÇÃO DE TEXTO</p>
        <h1>GERADOR CINEMATOGRÁFICO</h1>
        <p class="descricao">UMA FRASE. UM GRANDE ANÚNCIO.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# FUNÇÕES PARA CRIAR A IMAGEM
# ------------------------------------------------------------

def carregar_fonte(fonte_enviada, tamanho: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Carrega a fonte enviada ou procura uma fonte comum no computador."""
    if fonte_enviada is not None:
        try:
            return ImageFont.truetype(io.BytesIO(fonte_enviada.getvalue()), tamanho)
        except Exception:
            st.warning("Não foi possível abrir essa fonte. Uma fonte padrão será usada.")

    caminhos_de_fontes = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ]

    for caminho in caminhos_de_fontes:
        try:
            return ImageFont.truetype(caminho, tamanho)
        except OSError:
            continue

    return ImageFont.load_default()


def medir_texto_com_espacamento(
    desenho: ImageDraw.ImageDraw,
    texto: str,
    fonte,
    espacamento: int,
) -> float:
    """Calcula a largura total de uma linha considerando o espaço entre letras."""
    larguras = [desenho.textlength(letra, font=fonte) for letra in texto]
    return sum(larguras) + max(0, len(texto) - 1) * espacamento


def desenhar_linha(
    desenho: ImageDraw.ImageDraw,
    texto: str,
    centro_x: float,
    centro_y: float,
    fonte,
    espacamento: int,
    cor: tuple[int, int, int, int],
) -> None:
    """Desenha uma linha centralizada, letra por letra."""
    largura_total = medir_texto_com_espacamento(
        desenho, texto, fonte, espacamento
    )
    posicao_x = centro_x - largura_total / 2

    for letra in texto:
        desenho.text(
            (posicao_x, centro_y),
            letra,
            font=fonte,
            fill=cor,
            anchor="lm",
        )
        posicao_x += desenho.textlength(letra, font=fonte) + espacamento


def dividir_texto_em_linhas(
    texto: str,
    fonte,
    largura_maxima: int,
    espacamento: int,
) -> list[str]:
    """Quebra frases grandes em linhas para caber no formato escolhido."""
    palavras = texto.split()
    if not palavras:
        return [""]

    linhas: list[str] = []
    linha_atual = ""

    imagem_temporaria = Image.new("RGB", (1, 1))
    medidor = ImageDraw.Draw(imagem_temporaria)

    for palavra in palavras:
        tentativa = f"{linha_atual} {palavra}".strip()
        largura = medir_texto_com_espacamento(
            medidor, tentativa, fonte, espacamento
        )

        if linha_atual and largura > largura_maxima:
            linhas.append(linha_atual)
            linha_atual = palavra
        else:
            linha_atual = tentativa

    if linha_atual:
        linhas.append(linha_atual)

    return linhas


def criar_arte(
    texto: str,
    largura: int,
    altura: int,
    tamanho_fonte: int,
    espacamento: int,
    intensidade_brilho: int,
    intensidade_texto: int,
    cor_texto: tuple[int, int, int],
    cor_fundo: tuple[int, int, int],
    fonte_enviada,
    alinhamento_vertical: str,
) -> Image.Image:
    """Gera a arte final em alta resolução."""
    imagem_base = Image.new(
        "RGBA", (largura, altura), (*cor_fundo, 255)
    )

    camada_texto = Image.new(
        "RGBA", (largura, altura), (0, 0, 0, 0)
    )
    desenho = ImageDraw.Draw(camada_texto)

    fonte = carregar_fonte(fonte_enviada, tamanho_fonte)
    cor_com_alpha = (*cor_texto, intensidade_texto)

    linhas = dividir_texto_em_linhas(
        texto,
        fonte,
        int(largura * 0.88),
        espacamento,
    )

    altura_linha = int(tamanho_fonte * 1.65)
    altura_total = altura_linha * len(linhas)

    if alinhamento_vertical == "Mais acima":
        centro_y = altura * 0.38 - altura_total / 2
    elif alinhamento_vertical == "Mais abaixo":
        centro_y = altura * 0.62 - altura_total / 2
    else:
        centro_y = altura / 2 - altura_total / 2

    for indice, linha in enumerate(linhas):
        desenhar_linha(
            desenho=desenho,
            texto=linha,
            centro_x=largura / 2,
            centro_y=centro_y + indice * altura_linha,
            fonte=fonte,
            espacamento=espacamento,
            cor=cor_com_alpha,
        )

    if intensidade_brilho > 0:
        camada_brilho = camada_texto.filter(
            ImageFilter.GaussianBlur(radius=intensidade_brilho)
        )
        imagem_base = Image.alpha_composite(imagem_base, camada_brilho)

    imagem_final = Image.alpha_composite(imagem_base, camada_texto)
    return imagem_final.convert("RGB")


# ------------------------------------------------------------
# CONTROLES DO EDITOR
# ------------------------------------------------------------

coluna_edicao, coluna_visualizacao = st.columns(
    [0.9, 1.1],
    gap="large",
)

with coluna_edicao:
    st.subheader("01 — Personalize sua arte")

    frase = st.text_area(
        "Escreva sua frase",
        value="AS ARTES DE BRAWL STARS VOLTAM EM 2027",
        max_chars=240,
        height=110,
        help="Digite a frase que aparecerá no centro da imagem.",
    )

    coluna_a, coluna_b = st.columns(2)

    with coluna_a:
        tamanho_fonte = st.slider(
            "Tamanho das letras",
            min_value=18,
            max_value=110,
            value=42,
            step=1,
        )
        espacamento = st.slider(
            "Espaço entre letras",
            min_value=0,
            max_value=24,
            value=8,
            step=1,
        )
        intensidade_brilho = st.slider(
            "Brilho ao redor do texto",
            min_value=0,
            max_value=35,
            value=8,
            step=1,
        )

    with coluna_b:
        intensidade_texto = st.slider(
            "Opacidade do texto",
            min_value=60,
            max_value=255,
            value=230,
            step=5,
        )
        alinhamento_vertical = st.selectbox(
            "Posição do texto",
            ["Centralizado", "Mais acima", "Mais abaixo"],
        )
        formato = st.selectbox(
            "Formato da imagem",
            [
                "Paisagem — 1920 × 1080",
                "Quadrado — 1080 × 1080",
                "Vertical — 1080 × 1920",
            ],
        )

    dimensoes = {
        "Paisagem — 1920 × 1080": (1920, 1080),
        "Quadrado — 1080 × 1080": (1080, 1080),
        "Vertical — 1080 × 1920": (1080, 1920),
    }
    largura, altura = dimensoes[formato]

    st.markdown("#### Cores")
    coluna_cor_a, coluna_cor_b = st.columns(2)

    with coluna_cor_a:
        cor_texto_hex = st.color_picker("Cor das letras", "#F2F2F2")

    with coluna_cor_b:
        cor_fundo_hex = st.color_picker("Cor do fundo", "#000000")

    cor_texto = tuple(
        int(cor_texto_hex[indice:indice + 2], 16)
        for indice in (1, 3, 5)
    )
    cor_fundo = tuple(
        int(cor_fundo_hex[indice:indice + 2], 16)
        for indice in (1, 3, 5)
    )

    fonte_enviada = st.file_uploader(
        "Enviar uma fonte personalizada (opcional)",
        type=["ttf", "otf"],
        help="Você pode enviar arquivos de fonte TTF ou OTF que tenha autorização para usar.",
    )

    st.markdown(
        '<p class="ajuda">A fonte enviada é usada apenas para gerar sua imagem nesta sessão.</p>',
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------
# PRÉ-VISUALIZAÇÃO E DOWNLOAD
# ------------------------------------------------------------

with coluna_visualizacao:
    st.subheader("02 — Pré-visualização")

    if frase.strip():
        imagem_gerada = criar_arte(
            texto=frase.strip(),
            largura=largura,
            altura=altura,
            tamanho_fonte=tamanho_fonte,
            espacamento=espacamento,
            intensidade_brilho=intensidade_brilho,
            intensidade_texto=intensidade_texto,
            cor_texto=cor_texto,
            cor_fundo=cor_fundo,
            fonte_enviada=fonte_enviada,
            alinhamento_vertical=alinhamento_vertical,
        )

        st.image(imagem_gerada, use_container_width=True)

        arquivo_png = io.BytesIO()
        imagem_gerada.save(arquivo_png, format="PNG")
        arquivo_png.seek(0)

        st.download_button(
            label="BAIXAR MINHA ARTE EM PNG ↓",
            data=arquivo_png,
            file_name="minha-arte-cinematografica.png",
            mime="image/png",
            use_container_width=True,
        )

        st.caption(
            f"Imagem em alta resolução: {largura} × {altura} pixels."
        )
    else:
        st.info("Digite uma frase para visualizar sua criação.")

st.divider()

st.markdown(
    """
    <div class="rodape">
        ESTÚDIO DE TEXTOS CINEMATOGRÁFICOS<br>
        CRIADO EM PYTHON • STREAMLIT • PILLOW
    </div>
    """,
    unsafe_allow_html=True,
)



