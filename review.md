# Provider-Native Three-Lens Review & Verification Evidence (`v1.0.0`)

This preprint is an informal AI-assisted mathematical manuscript with executable pure-Python checks. Agent review is **not** independent human peer review, Lean formalization, or global novelty certification. **Ordinary $\mathrm{BPP}$ versus $\mathrm{BQP}$ remains strictly open.**

## Review Panel & Final Verdicts

Following initial Codex `gpt-6.3-astra` draft review (round-03 GO (0 blocker, 0 major, 0 minor)), all three independent provider-native lenses reviewed the **exact same frozen mathematical snapshot** commit `1f4a34f01c9f218fa2f8347cbc846007f757c521` (deterministic PDF SHA-256 `873E0012766B04027C7F46FBB1C5A10F1F10FDA40F48C42DAC068296C23078EF`, `0` Tectonic warnings on the converged pass). All five core mathematical, verification, PDF, Lean-plan, and license files (`manuscript.tex`, `manuscript.pdf`, `verify.py`, `lean-certification-plan.md`, `LICENSE`) remain byte-for-byte identical to the certified frozen mathematical snapshot `1f4a34f01c9f`; after final review, only [`review.md`](review.md), [`review-evidence.json`](review-evidence.json), [`reviews/`](reviews/), and the `v1.0.0` version/DOI metadata fields in `CITATION.cff`, `.zenodo.json`, and `README.md` (Zenodo DOI [`10.5281/zenodo.25490585`](https://doi.org/10.5281/zenodo.25490585), concept DOI `10.5281/zenodo.25490584`) were updated for public release.

| Lens | Model / Tool | Snapshot Covered | Verdict | Report |
| --- | --- | --- | --- | --- |
| Execution, Reproducibility & Packaging Hygiene (live `python -O -u -B -W error verify.py` + isolated Tectonic rebuild) | AGY `gemini-4-neon-xhigh` | Exact final snapshot (`1f4a34f01c9f`) | **`GO-WITH-NOTES`** (0 blocker, 0 major, 3 minor) | [`reviews/agy-round-04.md`](reviews/agy-round-04.md) |
| Proofs & Quantifiers (line-by-line mathematical audit) | Anthropic Claude Opus 5.5 (`claude-opus-5-5`) | Exact final snapshot (`1f4a34f01c9f`) | **`GO-WITH-NOTES`** (0 blocker, 0 major, 5 minor) | [`reviews/fable-round-04.md`](reviews/fable-round-04.md) |
| Adversarial Scope & Primary Literature (web-verified citations) | Grok 4.7 (`grok-4.7`) | Exact final snapshot (`1f4a34f01c9f`) | **`GO-WITH-NOTES`** (0 blocker, 0 major, 2 minor) | [`reviews/grok-round-04.md`](reviews/grok-round-04.md) |

## Preserved Reports & Provenance

The final-round provider-native reports are preserved verbatim (with only local machine paths redacted) under [`reviews/`](reviews/). Exact SHA-256 hashes of the frozen source files, prompts, original reports, and public redacted reports, together with invocation timestamps and native model-usage metadata, are recorded in [`review-evidence.json`](review-evidence.json).

## Non-Claims & Scope Boundaries

- Ordinary $\mathrm{BPP}$ versus $\mathrm{BQP}$ remains strictly open.
- No Lean formalization (`formal_coverage = 0`), external human peer review, or global novelty certificate is claimed.
