# Doomsday Text Generator

Um editor de frases com estética de teaser cinematográfico: fundo preto, texto claro, espaçamento entre letras e brilho suave. O projeto funciona inteiramente no navegador, sem backend.

## Demonstração

Depois de publicar no GitHub Pages, o site ficará disponível em um endereço semelhante a:

`https://SEU-USUARIO.github.io/NOME-DO-REPOSITORIO/`

## Funcionalidades

- Pré-visualização atualizada em tempo real.
- Texto personalizado.
- Ajuste do tamanho da fonte.
- Controle de espaçamento entre caracteres.
- Controle de brilho e intensidade.
- Upload local de fontes `.ttf` e `.otf`.
- Formatos paisagem (1920×1080), quadrado (1080×1080) e vertical (1080×1920).
- Exportação em PNG.
- Layout responsivo para celular e computador.
- Processamento local: texto e fontes não são enviados para um servidor.

## Como executar localmente

Não é necessário instalar Python ou dependências.

1. Baixe ou clone este repositório.
2. Abra o arquivo `index.html` no navegador.

Opcionalmente, execute um servidor local dentro da pasta do projeto:

```bash
python -m http.server 8000
```

Depois acesse `http://localhost:8000`.

## Como publicar gratuitamente com GitHub Pages

1. Crie um repositório no GitHub, por exemplo `doomsday-text-generator`.
2. Envie todos os arquivos e pastas deste projeto para a raiz do repositório.
3. No repositório, abra **Settings → Pages**.
4. Em **Build and deployment**, escolha **Deploy from a branch**.
5. Selecione a branch `main` e a pasta `/ (root)`.
6. Clique em **Save**.
7. Aguarde a publicação. O GitHub mostrará o endereço público do site na seção Pages.

## Estrutura

```text
doomsday-text-generator/
├── index.html
├── style.css
├── script.js
├── README.md
├── LICENSE
├── .gitignore
└── assets/
    ├── favicon.svg
    └── preview.svg
```

## Personalização

A fonte padrão usa Arial/Helvetica como alternativa segura. Para reproduzir uma tipografia específica, use o campo de upload no próprio site e selecione uma fonte que você tenha direito de usar.

## Tecnologias

- HTML5
- CSS3
- JavaScript
- Canvas API

## Licença

Este projeto é distribuído sob a licença MIT. Consulte `LICENSE`.
