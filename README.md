# Gerador de Textos Cinematográficos

Aplicativo web em Python para criar imagens minimalistas com frases, fundo escuro, letras espaçadas e brilho suave.

## Funcionalidades

- Escrever e editar frases em português.
- Pré-visualização automática.
- Ajustar tamanho e espaçamento das letras.
- Controlar brilho e opacidade.
- Escolher cor do texto e do fundo.
- Posicionar o texto mais acima, no centro ou mais abaixo.
- Enviar fonte própria nos formatos TTF e OTF.
- Criar imagens nos formatos paisagem, quadrado e vertical.
- Baixar a arte final em PNG de alta resolução.

## Tecnologias

- Python
- Streamlit
- Pillow

## Como executar no computador

É necessário ter Python 3.9 ou superior instalado.

1. Abra o terminal na pasta do projeto.
2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

3. Inicie o aplicativo:

   ```bash
   streamlit run app.py
   ```

4. O navegador abrirá o gerador.

## Como publicar gratuitamente na internet

O GitHub guarda o código. Para deixar o aplicativo Python funcionando como site, use o Streamlit Community Cloud:

1. Crie ou entre em uma conta no GitHub.
2. Crie um repositório público.
3. Envie `app.py`, `requirements.txt`, `README.md`, `LICENSE` e `.gitignore`.
4. Acesse https://share.streamlit.io/ e entre com GitHub.
5. Clique em **Create app**.
6. Escolha o repositório e a branch `main`.
7. Em **Main file path**, informe `app.py`.
8. Clique em **Deploy**.

O Streamlit instalará as bibliotecas listadas em `requirements.txt` e fornecerá um endereço público.

## Estrutura dos arquivos

```text
gerador-textos-cinematograficos/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Licença

Este projeto está disponível sob a licença MIT. Consulte o arquivo `LICENSE`.
