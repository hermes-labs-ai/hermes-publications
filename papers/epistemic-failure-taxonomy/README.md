# A Taxonomy of Epistemic Failure Modes in Large Language Models

**Which failures get overcounted?** Count the examples of hedging, then keep one example per failure mode. The share changes with the selection. The appendix cannot tell you how often models hedge in use.

[Run in JupyterLite](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/hermes-labs-ai/research-playground/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/taxonomy.ipynb) · [View notebook](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/taxonomy.ipynb) · [See the output](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/replay/expected/taxonomy.txt)

Choose **Python (Pyodide)**, wait for **Idle**, then select **Run → Run All Cells**.
[Inspect authored patterns with LintLang](https://github.com/hermes-labs-ai/lintlang). The static checks do not classify model behavior.

[Read online](https://hermes-labs.ai/research/taxonomy-of-epistemic-failure-modes) · [Version BibTeX](https://github.com/hermes-labs-ai/taxonomy-of-epistemic-failure-modes/blob/main/CITATION.bib) · [All papers](../../)

Bosch, R. (2026). *Zenodo preprint.*
DOI: [10.5281/zenodo.19042468](https://doi.org/10.5281/zenodo.19042468)

Current version DOI: [10.5281/zenodo.19042469](https://doi.org/10.5281/zenodo.19042469)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19042468.svg)](https://doi.org/10.5281/zenodo.19042468)

Machine-readable metadata: [JSON](../../publications.json) · [JSON-LD](../../publications.jsonld) · [BibTeX](../../CITATION.bib)

## Abstract

Large language models (LLMs) exhibit systematic distortions in how they evaluate, represent, and communicate epistemic states. These distortions are distinct from hallucination — they concern cases where the model's expressed confidence, standards of scrutiny, or assignment of causality diverge from what the evidence warrants, even when the factual content is roughly correct. Through bottom-up analysis of 1,461 controlled experiments conducted primarily on GPT-4o, we identify seven structural failure modes: (1) Null-Result Asymmetry, (2) Source-Status Credibility Bias, (3) Agency Dissolution, (4) Performative Hedging, (5) Constraint Evasion, (6) Silent Instruction Relaxation, and (7) Controversy-Truth Conflation. Each mode is defined mechanistically, illustrated with experimental evidence, and assessed for downstream consequences. Across the seven modes, a common pattern emerges: models track surface-level signals — prestige markers, hedging vocabulary, controversy language, banned word lists — rather than the semantic content those signals are supposed to index.

## Plain-language summary

There is a class of LLM failures that is *not* hallucination — the model isn't wrong about facts, but it is wrong about how to *reason about* the facts. It defers to prestige cues, hedges where it shouldn't, drops constraints quietly, treats null findings as provisional, conflates controversy with falsity. These are *epistemic* failures, and they tend to track surface-level linguistic signals rather than the underlying meaning those signals stand for.

The paper builds the taxonomy from 1,461 controlled experiments and names seven recurring shapes. Each is defined precisely enough to be tested for, and each has implications for how to design evals, prompts, and audit surfaces if you want a system that doesn't fail along that mode.

**What you can check.** The author retains the full corpus of 1,461 experiments.
The [published appendix](https://github.com/hermes-labs-ai/taxonomy-of-epistemic-failure-modes/blob/main/taxonomy-epistemic-failure-modes.pdf)
names 12 selected experiments. The notebook recounts this selection.

## The seven modes

1. **Null-Result Asymmetry** — null findings get less conclusion-consistent probability mass than matched positive findings. Anchored by the [Asymmetric Burden of Proof paper](../asymmetric-burden-of-proof/).
2. **Source-Status Credibility Bias** — claims attributed to high-prestige sources get less scrutiny than identical claims attributed to low-prestige sources.
3. **Agency Dissolution** — when asked who did what, the model elides agency under social pressure or politeness norms.
4. **Performative Hedging** — hedging language used as social signal rather than as a calibrated confidence statement.
5. **Constraint Evasion** — surface-level compliance with a stated constraint while violating its intent.
6. **Silent Instruction Relaxation** — instructions weaken across turns without acknowledgment.
7. **Controversy-Truth Conflation** — controversy markers ("debated", "contentious") used as a proxy for low-confidence factual status, regardless of whether the underlying claim is actually contested.

## Repository correction to the interpretation

An earlier summary attributed all seven patterns to language alone and
suggested that changing the wording could fix each one. Sections 3 and 4
discuss possible contributions from training data and the lack of evidence
for reliable interventions. Use the categories to design tests. A proposed
fix needs its own evaluation. The published paper is unchanged.

## Repository metadata correction — 2026-08-14

This repository previously listed Hermes Rubric, Hermeneutic, and Hermes Blind
as tools operationalizing this taxonomy. Those mappings have been removed
because the current public evidence does not establish those direct
relationships. This repository-level correction does not amend the published
paper.

[LintLang](https://github.com/hermes-labs-ai/lintlang) was developed as an
applied engineering offshoot of this taxonomy. Its deterministic static
findings identify authored patterns before runtime; they do not establish model
behavior or safety.

## Citation

```bibtex
@misc{bosch2026taxonomy,
  author       = {Bosch, Rolando},
  title        = {A Taxonomy of Epistemic Failure Modes in Large Language Models},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.19042468},
  url          = {https://doi.org/10.5281/zenodo.19042468}
}
```

## License

CC-BY 4.0 (per Zenodo deposit).

## Archival repository

The paper-specific archival package, including the exact published PDF,
checksums, citation metadata,
reference audit, and provenance boundary, is at
<https://github.com/hermes-labs-ai/taxonomy-of-epistemic-failure-modes>.

<div lang="es">

## Resumen en español

**Una taxonomía de los modos de fallo epistémico en grandes modelos de lenguaje**

Esta prepublicación describe siete modos de fallo epistémico a partir de 1.461 experimentos controlados, realizados principalmente con GPT-4o. Examina cómo una respuesta puede parecer plausible y aun así distorsionar el grado de confianza que justifica la evidencia, el peso de las fuentes o la atribución de responsabilidad. Queda abierta la frecuencia de estos patrones en otros modelos.

**Alcance de los datos.** El autor conserva el corpus completo de 1.461 experimentos. El apéndice público identifica 12 experimentos seleccionados. El cuaderno permite repetir el recuento de esa selección, que no permite estimar la frecuencia de estos fallos.

Resumen de la obra de Rolando Bosch (2026). [Edición en inglés](https://hermes-labs.ai/research/taxonomy-of-epistemic-failure-modes) · [DOI de la versión](https://doi.org/10.5281/zenodo.19042469).

</div>
