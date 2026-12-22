# Provider-Native Three-Lens Review & Verification Evidence (`v2.0.0`)

This preprint is an informal AI-assisted mathematical manuscript with executable pure-Python checks. Agent review is **not** independent human peer review, Lean formalization, or global novelty certification. **Ordinary $\mathrm{BPP}$ versus $\mathrm{BQP}$ remains strictly open.**

## Review Panel & Final Verdicts

Following initial Codex `gpt-6.3-astra` draft review (round-07 GO-WITH-NOTES (0 blocker, 0 major, 8 minor)), all three independent provider-native lenses reviewed the **exact same frozen mathematical snapshot** commit `ead4167794dcec1199db3e9990004a3ca07050f0` (deterministic PDF SHA-256 `4F45F6B237FE12AA96395CA9C16AAE5E095F09E59ADE2851362B15433402BC76`, `0` Tectonic warnings on the converged pass). All five core mathematical, verification, PDF, Lean-plan, and license files (`manuscript.tex`, `manuscript.pdf`, `verify.py`, `lean-certification-plan.md`, `LICENSE`) remain byte-for-byte identical to the certified frozen mathematical snapshot `ead4167794dc`; after final review, only [`review.md`](review.md), [`review-evidence.json`](review-evidence.json), [`reviews/`](reviews/), and the `v2.0.0` version/DOI metadata fields in `CITATION.cff`, `.zenodo.json`, and `README.md` (Zenodo DOI [`10.5281/zenodo.25531502`](https://doi.org/10.5281/zenodo.25531502), concept DOI `10.5281/zenodo.25490584`) were updated for public release. This `v2.0.0` release supersedes `v1.0.0` (DOI `10.5281/zenodo.25490585`) under Concept DOI `10.5281/zenodo.25490584`.

| Lens | Model / Tool | Snapshot Covered | Verdict | Report |
| --- | --- | --- | --- | --- |
| Execution, Reproducibility & Packaging Hygiene (live `python -O -u -B -W error verify.py` + isolated Tectonic rebuild) | AGY `gemini-4-neon-xhigh` | Exact final snapshot (`ead4167794dc`) | **`GO-WITH-NOTES`** (0 blocker, 0 major, 1 minor) | [`reviews/agy-round-01.md`](reviews/agy-round-01.md) |
| Proofs & Quantifiers (line-by-line mathematical audit) | Anthropic Claude Opus 5.5 (`claude-opus-5-5`) | Exact final snapshot (`ead4167794dc`) | **`GO-WITH-NOTES`** (0 blocker, 0 major, 9 minor) | [`reviews/fable-round-01.md`](reviews/fable-round-01.md) |
| Adversarial Scope & Primary Literature (web-verified citations) | Grok 4.7 (`grok-4.7`) | Exact final snapshot (`ead4167794dc`) | **`GO-WITH-NOTES`** (0 blocker, 0 major, 2 minor) | [`reviews/grok-round-01.md`](reviews/grok-round-01.md) |

## Preserved Reports & Provenance

The final-round provider-native reports are preserved verbatim (with only local machine paths redacted) under [`reviews/`](reviews/). Exact SHA-256 hashes of the frozen source files, prompts, original reports, and public redacted reports, together with invocation timestamps and native model-usage metadata, are recorded in [`review-evidence.json`](review-evidence.json).

## Non-Claims & Scope Boundaries

- Ordinary $\mathrm{BPP}$ versus $\mathrm{BQP}$ remains strictly open.
- No Lean formalization (`formal_coverage = 0`), external human peer review, or global novelty certificate is claimed.
