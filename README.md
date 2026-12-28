# Teaching material for the DHARMa package

Workshops and lectures on residual diagnostics for generalized linear (mixed) models with the R package [DHARMa](https://github.com/florianhartig/DHARMa).

- `workshops/`: one folder per workshop with program, slides and exercises
- `lectures/`: talks and lectures
- `images/`: drawings used in the slides

The website is built with [Quarto](https://quarto.org). To build it locally, install the R packages listed in `.github/workflows/website.yml` and run `quarto preview`. Rendered files are not committed.

To add a workshop, create its folder with an `index.qmd` and add it in `_quarto.yml` twice: to the menu "Workshops" and with a sidebar of its own (copy an existing one). The lists of workshops are made automatically, except the next workshop on the start page, which is set in `index.qmd` (in two places). Colours and fonts are in `theme.scss`, the other layout rules in `website.scss`.

The older workshops and lectures are not run again: their results are stored in `_freeze/`, calculated with the DHARMa version of their time (2025: 0.4.7, 2026: 0.5.0). To update one of them, also if only the text changes, install the packages it uses and run `quarto render` on this file. The workshops of 2025 also need the data described on their pages.

License: texts and slides [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), code MIT, see [LICENSE.md](LICENSE.md).
