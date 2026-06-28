<p align="center">
  <img src="assets/kronaxis-icon.svg" width="64" height="64" alt="Kronaxis">
</p>

<h1 align="center">DYNAMICS-WEB</h1>

<p align="center">
  <strong>A measured model of the character of web content, propagated across the link graph.</strong>
</p>

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.20981883">Paper (DOI)</a> &middot;
  <a href="LICENSE">CC BY 4.0</a> &middot;
  <a href="https://kronaxis.co.uk">Website</a> &middot;
  <a href="https://kronaxis.co.uk/research">Research portfolio</a> &middot;
  <a href="https://github.com/Kronaxis/kc-toolbar">Toolbar</a>
</p>

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.20981883"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.20981883.svg" alt="DOI"></a>
</p>

---

Search measures two properties of a web page: its **authority** and its **topic**. DYNAMICS-WEB measures a third, **character**: how a page reads, across eight dimensions, with its subject and its standing held fixed. It is the content sibling to [DYNAMICS-8](https://github.com/Kronaxis/dynamics-8), our model of human disposition.

## The paper

The full preprint is published openly on Zenodo: **[10.5281/zenodo.20981883](https://doi.org/10.5281/zenodo.20981883)**. The PDF and the source markdown are in this repository (`DYNAMICS-WEB_character_Duke_Kronaxis_2026.pdf`, `paper.md`).

## Five findings

1. **A public measure of topical standing** computed over the whole link graph and served openly.
2. **A public measure of authority** served beside it.
3. **Character is a distinct third axis.** It is not authority (which reconstructs it at a coefficient of determination of 0.030) nor surface text statistics (0.256), and its axes hold across Arabic, Chinese and Swahili read directly.
4. **The link graph carries more than authority.** Character propagates from a domain to its neighbours at about 0.4 per axis against a null of zero, and the same engine reconstructs geographic relevance for forty six countries from links alone. So what else propagates?
5. **The unseen half of character changes behaviour.** In a pre registered, powered experiment (n = 117), matching the sub perceptual axes of a page to a reader raised conversion from 19% to 31% (one sided p = 0.0295), while the loud commercial axes carried none of the lift.

## Cross model validation

Character is not an artefact of one model. Three foundation models from three developers, an internal 27B teacher, Anthropic Opus 4.8 and Mistral Large 123B, independently recover five to six of the eight axes from the same pages and reproduce the population separations. Two axes, stance and originality, remain teacher relative and are reported honestly.

## See it, read it

- **Toolbar** &mdash; read the character of any page on your own device, live: [toolbar.kronaxis.com](https://toolbar.kronaxis.com)
- **Replication kit** &mdash; reproduce the conversion result from the released data and the pre registered analysis: [replication/](replication/)
- **Blog** &mdash; [The half of your web page you cannot see is the half that sells](https://kronaxis.co.uk/blog/content-character-conversion) and [Authority is the degenerate case: what else propagates?](https://kronaxis.co.uk/blog/what-else-propagates)
- **Sibling model** &mdash; [DYNAMICS-8](https://github.com/Kronaxis/dynamics-8), the disposition framework
- **Research stack** &mdash; [awesome-kronaxis-research](https://github.com/Kronaxis/awesome-kronaxis-research)

## What is withheld

The proprietary mapping from a reader's disposition to the content character that suits them is deliberately not published. This repository contains the measurement, the method and the results; the demand side matching matrix stays private.

## Licence

Paper, figures and documentation: Creative Commons Attribution 4.0 International (CC BY 4.0). &copy; Kronaxis Limited.
