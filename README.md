# NOM Technologies

Site de portfólio e identidade visual da NOM Technologies, consultoria e desenvolvimento de software de Natanael Oliveira Martins.

Site estático, sem etapa de build: abra `index.html` no navegador ou sirva a pasta em qualquer hospedagem de arquivos estáticos.

## Estrutura

- `index.html`: o site (serviços, casos, método, sobre, contato).
- `marca.html`: guia de identidade visual (logo, cores, tipografia, regras de uso).
- `css/site.css`: estilos e tokens de cor e tipografia, usados pelas duas páginas.
- `assets/logo/`: arquivos SVG do logo (assinaturas vertical e horizontal, versões negativas, uma cor, símbolo e favicon).
- `variacoes.html`: estudo com sete variações do logo (arquivos em `assets/logo/variacoes/`).
- `tools/gerar-logo.py`: script que gera os SVGs do logo.
- `tools/gerar-variacoes.py`: script que gera as variações.

## Regerar o logo

O script precisa do `fonttools` e da fonte variável Archivo (Google Fonts) em `fonts/Archivo.ttf`, na pasta de onde for executado:

```bash
pip install fonttools
```

```bash
python3 tools/gerar-logo.py assets/logo
```
