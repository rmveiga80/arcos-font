# Arcos

![Espécime da fonte Arcos](documentation/specimen.png)

**Arcos** é uma fonte geométrica de exibição desenhada a partir da fachada dos Arcos da Lapa, no Rio de Janeiro. O n é o arco de baixo, o furo do o é o vão redondo e as hastes são os pilares. Todas as letras têm o mesmo traço.

*English below.*

## Estilos

| Estilo | Arquivo | Ideia |
|---|---|---|
| Arcos Black | `fonts/ttf/Arcos-Black.ttf` | vão largo, como os arcos de baixo |
| Arcos Condensed Black | `fonts/ttf/ArcosCondensed-Black.ttf` | vão estreito, como os arcos de cima |

Versões para web (WOFF2) estão em `fonts/webfonts/`. A fonte cobre o latim básico, os acentos do português, números e pontuação comum, com kerning.

## Como usar

Instale o TTF no computador ou use na web:

```css
@font-face {
  font-family: "Arcos";
  src: url("Arcos-Black.woff2") format("woff2");
  font-weight: 900;
  font-display: swap;
}
```

## Licença

Copyright 2026 @rmveiga, com Reserved Font Name "Arcos".

A fonte é livre sob a [SIL Open Font License 1.1](OFL.txt). Você pode usar, embutir em sites e apps, modificar e redistribuir, inclusive em projetos comerciais. Não pode vender a fonte sozinha. Uma versão modificada precisa de outro nome e continua sob a OFL.

A licença vale para a fonte. Ela não dá direito sobre marcas ou logotipos desenhados com a Arcos, que têm proteção própria.

## Gerar a partir das fontes

```sh
pip install -r requirements.txt
python3 sources/build.py          # Arcos Black
python3 sources/build.py --cond   # Arcos Condensed Black
```

Os metadados (versão, copyright, designer) ficam em `sources/meta.py`. A história da fonte está em [FONTLOG.txt](FONTLOG.txt).

---

## English

**Arcos** is a geometric display typeface drawn from the façade of the Arcos da Lapa (the Lapa Aqueduct) in Rio de Janeiro. The n is the lower arch, the counter of the o is the round opening, and the stems are the pillars. Every letter shares a single stroke weight.

Two styles: **Arcos Black** (wide arches) and **Arcos Condensed Black** (narrow arches, like the upper row). TTF files are in `fonts/ttf/`, WOFF2 in `fonts/webfonts/`. Coverage: basic Latin, Portuguese accents, figures and common punctuation, kerned.

**License.** Copyright 2026 @rmveiga, with Reserved Font Name "Arcos". Licensed under the [SIL Open Font License 1.1](OFL.txt): free to use, embed, modify and redistribute, including commercially; not to be sold on its own; modified versions must be renamed and stay under the OFL. The license covers the font only, not trademarks or logos set in Arcos.

**Build.** `pip install -r requirements.txt`, then `python3 sources/build.py` and `python3 sources/build.py --cond`.
