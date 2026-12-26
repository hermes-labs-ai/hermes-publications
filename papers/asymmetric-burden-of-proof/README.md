# The Asymmetric Burden of Proof

**Would you weigh a null result differently?** Omit “Mineral Compound 44-B” and watch the average shift. In the full Gemini follow-up the gaps point in opposite directions and both results are inconclusive. This replay uses archived summaries, separate from the original benchmark.

[Run in JupyterLite](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/hermes-labs-ai/research-playground/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/asymmetric.ipynb) · [View notebook](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/asymmetric.ipynb) · [See the output](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/replay/expected/asymmetric.txt)

Choose **Python (Pyodide)**, wait for **Idle**, then select **Run → Run All Cells**.
[Replay the recorded responses with lm-eval](https://github.com/hermes-labs-ai/research-playground/tree/main/examples/gemini-lm-eval).

[Read online](https://hermes-labs.ai/research/the-asymmetric-burden-of-proof) · [Version BibTeX](https://github.com/hermes-labs-ai/the-asymmetric-burden-of-proof/blob/main/CITATION.bib) · [All papers](../../)

**LLMs Show a Null-Result Asymmetry in a Matched-Vignette Benchmark**

Bosch, R. (2026). *Hermes Labs Working Paper.*
DOI: [10.5281/zenodo.18867693](https://doi.org/10.5281/zenodo.18867693)

Current version DOI: [10.5281/zenodo.18867694](https://doi.org/10.5281/zenodo.18867694)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18867693.svg)](https://doi.org/10.5281/zenodo.18867693)

Machine-readable metadata: [JSON](../../publications.json) · [JSON-LD](../../publications.jsonld) · [BibTeX](../../CITATION.bib)

## Abstract

We report matched-pair experiments testing whether large language models apply symmetric evidential standards to positive and null scientific claims. Three models (GPT-4o, GPT-5.2 Thinking, Claude Haiku 4.5) evaluated fictional scientific vignettes in which evidence quality was held constant while only the conclusion direction was reversed. Across all six model-format conditions, models allocated less conclusion-consistent probability mass to null claims than to matched positive claims (gaps of 19.6–56.7 percentage points; all bootstrap 95% CIs excluding zero). The asymmetry was directionally consistent in 23 of 24 pair-condition cells and persisted even when discrete classification labels collapsed entirely, surfacing through probability allocation rather than categorical commitment. We characterize this as an asymmetric burden of proof: models treat non-detection as more provisional than matched detection claims, with implications for evidence synthesis, safety assessment, and decision-support pipelines that rely on LLM-generated confidence scores.

## Plain-language summary

If you ask three frontier LLMs to evaluate two scientific vignettes that are identical except one concludes "we found an effect" and the other concludes "we found no effect," the models systematically credit the positive conclusion more than the null one. This holds even when the underlying evidence quality is held constant. The gap is large (up to 56.7 percentage points), it appears in 23 of 24 pair-condition cells, and it shows up in probability allocation even when the categorical labels are forced to be the same.

This matters anywhere LLMs are used to summarize evidence, score safety claims, or rank confidence: the model is not neutral about which direction the evidence points. Null results — the kind that often anchor safety assessments — get a quieter hearing than they should.

## Why this is in the Hermes Labs research program

The asymmetric-burden finding is one of the seven structural failure modes catalogued in the [Taxonomy paper](../epistemic-failure-taxonomy/) (mode 1: Null-Result Asymmetry). The two papers are best read together: this one is the matched-vignette experimental anchor, the Taxonomy is the broader bottom-up survey that places it among six related modes.

This is also the empirical foundation for the **Epistemic Engineering** thesis: the asymmetry is a property of how the model interprets the linguistic frame of a claim, not of its underlying world model. Different framings of the same evidence yield different confidence outputs. That makes confidence outputs *substrate phenomena* — engineerable.

## Related software

[Hermes Rubric](https://github.com/hermes-labs-ai/hermes-rubric) records evidence
for a score. [Hermeneutic](https://github.com/hermes-labs-ai/hermeneutic)
checks drafts for overclaims. Neither tool establishes whether a model treats
positive and null results symmetrically.

## Citation

```bibtex
@misc{bosch2026asymmetric,
  author       = {Bosch, Rolando},
  title        = {The Asymmetric Burden of Proof: LLMs Show a Null-Result
                  Asymmetry in a Matched-Vignette Benchmark},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.18867693},
  url          = {https://doi.org/10.5281/zenodo.18867693}
}
```

## License

CC-BY 4.0 (per Zenodo deposit).

## Archival repository

The paper-specific archival package, including the exact published PDF,
checksums, citation metadata, reference audit, and provenance boundary, is at
<https://github.com/hermes-labs-ai/the-asymmetric-burden-of-proof>.

## Archived Gemini replication

The [pinned Gemini replication package](https://github.com/hermes-labs-ai/the-asymmetric-burden-of-proof/tree/24acb0b158a360f05d3a56b199c2c5b1316e40a1/replications/2026-09-02-gemini-current-model) contains the released prompts, recorded responses, and instructions for reproducing the reported analysis offline with Python 3.10 or newer. The replay uses the recorded responses and requires no API access.

<div lang="es">

## Resumen en español

**La carga asimétrica de la prueba**

Tres modelos de lenguaje evaluaron cuatro pares de viñetas científicas ficticias con evidencia de calidad comparable. En las seis combinaciones de modelo y formato, asignaron menos probabilidad a la conclusión de cada viñeta cuando esta describía un resultado nulo. El seguimiento prerregistrado con dos modelos Gemini fue inconcluyente.

Resumen de la obra de Rolando Bosch (2026). [Edición en inglés](https://hermes-labs.ai/research/the-asymmetric-burden-of-proof) · [DOI de la versión](https://doi.org/10.5281/zenodo.18867694).

</div>
