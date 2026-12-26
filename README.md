# Hermes Labs research on AI reliability

**Your agent allowed a request. Did it finish checking it?** [Compare two
decisions that both say `allow`](papers/behavioral-canarying/), then decide which request you would admit.
Or choose a different question below.

| Question | Try it in your browser | Paper and citation |
| --- | --- | --- |
| Would you weigh a null result differently? | [Compare matched claims](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/hermes-labs-ai/research-playground/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/asymmetric.ipynb) · [Output](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/replay/expected/asymmetric.txt) | [The Asymmetric Burden of Proof](papers/asymmetric-burden-of-proof/) |
| Which failures get overcounted? | [Recount the appendix](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/hermes-labs-ai/research-playground/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/taxonomy.ipynb) · [Output](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/replay/expected/taxonomy.txt) | [Epistemic Failure Modes](papers/epistemic-failure-taxonomy/) |
| How long did the agent work? | [Cap the gaps between events](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/hermes-labs-ai/research-playground/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/telemetry.ipynb) · [Output](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/replay/expected/telemetry.txt) | [Precise Records, Unstable Meanings](papers/precise-records-unstable-meanings/) |
| Can you still act on a summary? | [Trace a claim into memory](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/hermes-labs-ai/research-playground/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/horizon.ipynb) · [Output](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/replay/expected/horizon.txt) | [The Generative Horizon](papers/generative-horizon/) |
| Was every allowed request checked? | [Audit a routing decision](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/hermes-labs-ai/research-playground/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/canary.ipynb) · [Output](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/replay/expected/canary.txt) | [Behavioral Canarying](papers/behavioral-canarying/) |
| Could an agent pick the right tool? | [Rewrite two library tools](https://jupyter.org/try-jupyter/lab/index.html?fromURL=https://raw.githubusercontent.com/hermes-labs-ai/research-playground/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/differentia.ipynb) · [Output](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/replay/expected/differentia.txt) | [Tool Differentia](papers/tool-differentia/) |

**No login or model key needed.** In JupyterLite choose **Python (Pyodide)**,
wait for **Idle**, then select **Run → Run All Cells**. Each **Output** link
opens a saved run. The exercises use published summaries or teaching examples.
They do not repeat the original model experiments.

**Teaching a class or giving a talk?** Ask whether a claim still warrants action
after a summary drops its source. The [lesson and printable worksheet](https://hermes-labs.ai/research/the-generative-horizon/lesson)
take 15 minutes. The [Research Playground](https://github.com/hermes-labs-ai/research-playground/#teaching-materials)
also offers Colab and local replay instructions.

**Applying this at work?** Try [Little Canary’s admission policy](https://github.com/hermes-labs-ai/little-canary/tree/main/examples/adoption)
for partially checked requests, [LintLang](https://github.com/hermes-labs-ai/lintlang) for overlapping
tool descriptions, or the [claim worksheet](https://github.com/hermes-labs-ai/precise-records-unstable-meanings/blob/e2b3502a0b9e345e4599114dfbf5767471be157b/supplementary/telemetry-to-claim-public-v1.0.0/operator-kit/CLAIM-WORKSHEET.md) before reporting a duration from event logs.

[Read the collection](https://hermes-labs.ai/research) · [How to cite](#how-to-cite) · [Challenge a result](#feedback-replication-and-corrections) · [Machine-readable exports](#machine-readable-reuse)

## Publications

### 1. The Asymmetric Burden of Proof
**LLMs Show a Null-Result Asymmetry in a Matched-Vignette Benchmark**
Bosch, R. (2026). Concept DOI: [10.5281/zenodo.18867693](https://doi.org/10.5281/zenodo.18867693) · Current version DOI: [10.5281/zenodo.18867694](https://doi.org/10.5281/zenodo.18867694)

Matched-pair experiments testing whether three frontier LLMs (GPT-4o, GPT-5.2 Thinking, Claude Haiku 4.5) apply symmetric evidential standards to positive and null scientific claims. Across all six model-format conditions, models allocated less conclusion-consistent probability mass to null claims than to matched positive claims (gaps of 19.6–56.7 percentage points; all bootstrap 95% CIs excluding zero). Directionally consistent in 23 of 24 pair-condition cells. The asymmetry persists even when categorical labels collapse, surfacing through probability allocation. Implications for evidence synthesis, safety assessment, and decision-support pipelines that rely on LLM-generated confidence scores.

[Read online](https://hermes-labs.ai/research/the-asymmetric-burden-of-proof) · [Notebook](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/asymmetric.ipynb) · [Summary and citation](papers/asymmetric-burden-of-proof/) · [Resumen en español](papers/asymmetric-burden-of-proof/README.md#resumen-en-español) · [Archive](https://github.com/hermes-labs-ai/the-asymmetric-burden-of-proof)

### 2. A Taxonomy of Epistemic Failure Modes in Large Language Models
Bosch, R. (2026). Concept DOI: [10.5281/zenodo.19042468](https://doi.org/10.5281/zenodo.19042468) · Current version DOI: [10.5281/zenodo.19042469](https://doi.org/10.5281/zenodo.19042469)

Bottom-up analysis of 1,461 controlled experiments identifies seven structural failure modes distinct from hallucination: (1) Null-Result Asymmetry, (2) Source-Status Credibility Bias, (3) Agency Dissolution, (4) Performative Hedging, (5) Constraint Evasion, (6) Silent Instruction Relaxation, and (7) Controversy-Truth Conflation. Each mode is defined mechanistically, illustrated with experimental evidence, and assessed for downstream consequences. A common pattern emerges: models track surface-level signals — prestige markers, hedging vocabulary, controversy language, banned word lists — rather than the semantic content those signals are supposed to index.

[Read online](https://hermes-labs.ai/research/taxonomy-of-epistemic-failure-modes) · [Notebook](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/taxonomy.ipynb) · [Summary and citation](papers/epistemic-failure-taxonomy/) · [Resumen en español](papers/epistemic-failure-taxonomy/README.md#resumen-en-español) · [Archive](https://github.com/hermes-labs-ai/taxonomy-of-epistemic-failure-modes)

### 3. Precise Records, Unstable Meanings
**Measurement Validity and Unsupported Claims Derived from AI Agent Telemetry**
Bosch, R. (2026). Concept DOI: [10.5281/zenodo.21652316](https://doi.org/10.5281/zenodo.21652316) · Current version DOI: [10.5281/zenodo.21652317](https://doi.org/10.5281/zenodo.21652317)

A naturalistic twelve-week audit asks what operational telemetry can actually
support us in claiming about sessions, tasks, outcomes, behavior, and failure.
The paper separates valid record-level measurements from unsupported
construct-level interpretations and introduces a Telemetry-to-Claim Gate for
provenance, analytical unit, construct, population, window, denominator,
validation, and sensitivity. It does not turn file spans, ledger entries, or
detector-positive rates into task duration, successful outcomes, or failure
prevalence without independent evidence.

[Read online](https://hermes-labs.ai/research/precise-records-unstable-meanings) · [Notebook](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/telemetry.ipynb) · [Summary and citation](papers/precise-records-unstable-meanings/) · [Resumen en español](papers/precise-records-unstable-meanings/README.md#resumen-en-español) · [Archive](https://github.com/hermes-labs-ai/precise-records-unstable-meanings)

### 4. The Generative Horizon
**Applied Hermeneutics, Linguistic Attractors, and the Limits of Model Self-Report**
Bosch, R. (2026). Concept DOI: [10.5281/zenodo.21659633](https://doi.org/10.5281/zenodo.21659633) · Current version DOI: [10.5281/zenodo.21659634](https://doi.org/10.5281/zenodo.21659634)

A conceptual paper on how a represented linguistic situation becomes operative
in the same computation that produces a language model's next representation.
It distinguishes the present generative horizon from recursive interpretive
conditioning across retained outputs, and translates applied hermeneutics into
requirements for provenance, status, revision, and authority. It does not
attribute an inner observer, privileged access, or phenomenal awareness to
language models.

[Read online](https://hermes-labs.ai/research/the-generative-horizon) · [Notebook](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/horizon.ipynb) · [Summary and citation](papers/generative-horizon/) · [Resumen en español](papers/generative-horizon/README.md#resumen-en-español) · [Archive](https://github.com/hermes-labs-ai/the-generative-horizon)

### 5. Behavioral Canarying for Prompt Injection
**Powerless Model Probes with Explicit Coverage Semantics**
Bosch, R. (2026). Concept DOI: [10.5281/zenodo.21818564](https://doi.org/10.5281/zenodo.21818564) · Current version DOI: [10.5281/zenodo.21820059](https://doi.org/10.5281/zenodo.21820059)

A technical note describing behavioral canarying: deliberately exposing a
powerless language model to untrusted input and treating its response as
pre-execution evidence, with routing disposition kept explicitly separate
from inspection coverage so a fail-open route can never be read as a clean
measurement. Reports no aggregate detection or false-positive rate for the
current release.

[Read online](https://hermes-labs.ai/research/behavioral-canarying) · [Notebook](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/canary.ipynb) · [Summary and citation](papers/behavioral-canarying/) · [Resumen en español](papers/behavioral-canarying/README.md#resumen-en-español) · [Archive](https://github.com/hermes-labs-ai/behavioral-canarying)

### 6. Tool Differentia
**Relational Static Analysis for AI Agent Tool Descriptions**
Bosch, R. (2026). Concept DOI: [10.5281/zenodo.21817243](https://doi.org/10.5281/zenodo.21817243) · Current version DOI: [10.5281/zenodo.21820025](https://doi.org/10.5281/zenodo.21820025)

A deterministic, pre-runtime static analysis (LintLang H1.6) that flags when
two individually valid tool definitions jointly fail to provide distinguishing
information for an agent to select between them. Makes no model or network
calls; a clean result does not establish runtime selection correctness.

[Read online](https://hermes-labs.ai/research/tool-differentia) · [Notebook](https://github.com/hermes-labs-ai/research-playground/blob/22a00128633538ecdbf8b2bd55e046de1e836013/notebooks/differentia.ipynb) · [Summary and citation](papers/tool-differentia/) · [Resumen en español](papers/tool-differentia/README.md#resumen-en-español) · [Archive](https://github.com/hermes-labs-ai/tool-differentia)

## How to cite

Cite the **version DOI** for the edition you used. Each summary links to the
archive’s version-specific BibTeX. For the work across versions, use the
**concept DOI** in [CITATION.bib](CITATION.bib) or the paper folder’s
`CITATION.cff`. Cite the notebook separately if you adapt an exercise.

## Feedback, replication, and corrections

Falsifiable critiques, replications, counterexamples, and source-backed
metadata corrections are welcome. Use the
[research feedback form](https://github.com/hermes-labs-ai/hermes-publications/issues/new?template=research-feedback.yml)
and include the paper DOI, the page or section at issue, the relevant model or
artifact version, and the smallest reproducible observation. If the paper entry
links an operationalizing tool repository, report product defects there.
Otherwise use this form and include the affected paper or artifact plus
reproduction details. Corrections to a paper's content belong in that paper's
archival repository.

The summaries in this index are bounded by the published papers. Feedback does
not need to accept their framing, but it should identify the claim or evidence
being challenged so the record can be checked.

## Machine-readable reuse

- [`publications.json`](publications.json) is the single structured identity
  source for the publication program: title, DOI, date, evidence role, license,
  citation key, folder slug, archival repository and worked example.
- [`publications.jsonld`](publications.jsonld) exposes the same identities as a
  Schema.org `ItemList` of `ScholarlyArticle` records for search and answer
  engines. Each article links to its teaching notebook via `subjectOf`.
- [`CITATION.bib`](CITATION.bib) is the generated aggregate BibTeX export.
- [`atom.xml`](atom.xml) is the deterministic Atom 1.0 publication feed,
  ordered newest-first with a related notebook link on each entry.

Regenerate the derived exports with `python3 scripts/render_exports.py`; CI
fails when any generated file is stale.

Before a release-facing update, run `python3 scripts/verify_zenodo.py` for a
bounded live comparison of every manifest title, DOI, date, license, and author
ORCID against the canonical Zenodo API records.

## Why these questions belong together

A model can give too little weight to a null result. A summary can retain
the words of a claim while losing the evidence that made it credible.
Hermes Labs studies how agents weigh evidence (applied epistemology) and
how meaning survives handoffs (hermeneutics). We call the work of building
and testing these checks **Epistemic Engineering**.

## Author

Rolando (Roli) Bosch · Hermes Labs · [hermes-labs.ai](https://hermes-labs.ai) · roli@hermes-labs.ai

## License

Paper texts are governed by the Zenodo deposit license for each work (CC-BY 4.0). Repository scaffolding (this README, llms.txt, AGENTS.md, per-paper READMEs) is MIT.
