# Independent Prepublication Review — Resources & Reproducibility Lens (`agy`, `round-04`)

- **Paper slug:** `forrelation-algebrization-tensor-fock-compression` (`v1.0.0`)
- **Frozen candidate commit:** `1f4a34f01c9f218fa2f8347cbc846007f757c521`
- **Immutable frozen snapshot:** `<FROZEN_SNAPSHOT>`
- **Lens:** Resources and Reproducibility (AGY)

---

## 1. Explicit Verdict & Severity Tally

- **Verdict:** `GO-WITH-NOTES`
- **Severity Tally:** `BLOCKER: 0 | MAJOR: 0 | MINOR: 3` (plus `2` informational `NOTE`s)

All 15 theorems, 2 corollaries, 2 propositions, 3 lemmas, 4 remarks, 3 definitions, 10 tables, and 30 bibliography entries in [manuscript.tex](../manuscript.tex) were read and mathematically audited alongside all 4,666 lines of [verify.py](../verify.py) and every companion metadata/documentation file. No mathematical falsehood, broken proof, broken assertion, reproducibility defect, epistemic overclaim, or metadata/PDF leak was found. Three minor non-blocking items (one verifier-uniformity phrasing slip in Theorem 2(2), one garbled parenthetical edit artifact in prose, and two tiny boundary-case specifications) are documented below.

---

## 2. Numbered Findings

### Finding 1 — `MINOR`: Uniform Poly-Time Verifier Range Check Using Exact $B_n$ in Theorem 2(2)
- **Location:** [manuscript.tex](../manuscript.tex#L300) (Theorem 2, Part 2; [manuscript.pdf](../manuscript.pdf) p. 11).
- **Mathematical / Code Explanation:** Theorem 2(2) concludes: *"the verifier rejects any claimed integer $Z_0 \notin [-B_n, B_n]$ (and $4 \nmid Z_0$ when $n \ge 2$), runs the sumcheck on $C_0 := Z_0 \bmod q$, and then tests the Gap-Forrelation threshold directly on $Z_0$, deciding exact $2$-fold Gap-Forrelation in $\mathsf{IP}^{\widetilde{O}}$"*. While $B_n = 2^{3n/2}$ is immediate for even $n$, exact $B_n := \max_{g \in \{\pm 1\}^{2^n}} \|W_g\|_1$ for general odd $n$ is a hard combinatorial quantity not known to be computable in uniform $\operatorname{poly}(n)$ time. Importantly, the uniqueness theorem itself (Part 1(b)–(c)) is exact and the verifier never needs to know $B_n$: since the true integer $Z(f, g)$ always lies in $[-B_n, B_n]$, balanced decoding uniquely recovers $Z(f, g)$ from $C_0$ via $\operatorname{balanced\_lift}(C_0, q) \in [-(q-1)/2, (q-1)/2]$ whenever $q > 2 B_n$, and $4\mathbb{Z}$-aware decoding uniquely recovers $Z(f, g)$ via $4 \cdot \operatorname{balanced\_lift}(4^{-1} C_0 \bmod q, q) \in 4\mathbb{Z} \cap [-2(q-1), 2(q-1)]$ whenever odd $q > B_n/2$ ($n \ge 2$). (Additionally, testing the Gap-Forrelation threshold on $Z_0$ in uniform $\mathsf{IP}^{\widetilde{O}}$ for odd $n$ implicitly uses the exact rational squared inequality $Z_0^2 \ge \tau_{\mathrm{yes}}^2 \cdot 2^{3n}$ with uniformly poly-time computable or input-encoded thresholds, and per-round degree checks $\deg(P_j) \le 2$, as stated explicitly in Theorems 3 and 8.)
- **Recommended Fix:** Replace the check $Z_0 \notin [-B_n, B_n]$ with the polynomial-time range check $|Z_0| \le (q-1)/2$ (balanced) or $4 \mid Z_0 \land |Z_0| \le 2(q-1)$ ($4\mathbb{Z}$-aware)—or equivalently have the prover send $C_0 \in \mathbb{F}_q$ and let the verifier decode $Z_0$ deterministically after sumcheck—and note the rational threshold test and explicit $\deg(P_j) \le 2$ round check.

### Finding 2 — `MINOR`: Garbled Double-Parenthetical Edit Artifact in Executable Certification Prose
- **Location:** [manuscript.tex](../manuscript.tex#L404) (Executable certification paragraph after Corollary 1), cross-checked against [verify.py](../verify.py#L2219-L2225).
- **Mathematical / Code Explanation:** Line 404 reads: `...$q_{17} = 211 \le 240 < 360$), (verified for all $n \in \{4, 6, 8\}$ on bent YES and pseudorandom NO), verifies parity-aware even lifting...`. This is a stray edit artifact missing its governing phrase ("verifies live CRT reconstruction") and producing two consecutive parenthetical clauses separated by a comma. Note also that while `verify.py` tests all $2^n$ masks for live CRT at $n \in \{4, 6\}$, at $n = 8$ it tests a structured $32$-mask subset (`test_masks` at [verify.py](../verify.py#L2219-L2225)); neither `manuscript.tex` nor `README.md` falsely claims $256/256$ exhaustiveness at $n = 8$, but cleaning the clause allows stating the exact scope cleanly.
- **Recommended Fix:** Replace `, (verified for all $n \in \{4, 6, 8\}$ on bent YES and pseudorandom NO),` with `, verifies live CRT reconstruction at $n \in \{4, 6, 8\}$ on bent YES and pseudorandom NO instances (all $2^n$ masks at $n \in \{4, 6\}$ and $32$ structured masks at $n = 8$),`.

### Finding 3 — `MINOR`: Minor Boundary-Case Specifications in Theorem 3(3b) Grid-Level Count & Theorem 12(3) $n = 1$ Soundness
- **Location:** [manuscript.tex](../manuscript.tex#L365-L366) (Theorem 3, Part 3(b) proof) and [manuscript.tex](../manuscript.tex#L963-L967) (Theorem 12, Part 3).
- **Mathematical / Code Explanation:**
  1. In Theorem 3(3b), quantizing $X_B \in [-B, B]$ to the nearest multiple of $h$ produces at most $2\lfloor B/h + 1/2\rfloor + 1$ levels; when $B/h$ is an exact half-integer and ties are broken away from $0$, this can equal $\lceil 2B/h\rceil + 2$ rather than $\lceil 2B/h\rceil + 1$. Breaking ties toward $0$ (or placing $\lceil 2B/h\rceil + 1$ grid points evenly across $[-B, B]$) makes the exact count $\le \lceil 2B/h\rceil + 1$, and the asymptotic $O(\Delta^{-2}\log(2 + 1/\Delta))$ communication bound is completely unaffected.
  2. In Theorem 12(3), for $k \ge 2$ and $q > 2^{(k+1)n}$, the single-run adaptive soundness bound $\frac{3kn}{q-2}$ is strictly below $1/3$ for every $n \ge 2$ (e.g., $n = 2, k = 2, q \ge 67 \implies 12/65 < 1/3$), whereas at the degenerate boundary $n = 1, k = 2, q = 11$ ($11 > 2^3 = 8$), $\frac{3kn}{q-2} = 6/9 = 2/3 > 1/3$ (trivially handled by $O(1)$ repetition or asymptotic $n \ge 2$).
- **Recommended Fix:** Note tie-breaking toward $0$ (or an endpoint-aligned uniform grid on $[-B, B]$) in Theorem 3(3b), and add "(for $n \ge 2$, or after $O(1)$ parallel repetition at $n = 1$)" for single-run $\le 1/3$ soundness in Theorem 12(3).

### Finding 4 — `NOTE`: Exact Four-Way Dual-Python Reproducibility & Observed-Only Diagnostics Confirmed
- **Location:** [verify.py](../verify.py#L997-L1012), [verify.py](../verify.py#L4627-L4661), [README.md](../README.md#L38), [manuscript.tex](../manuscript.tex#L1318-L1324) (Table 10).
- **Explanation:** Live execution across all four combinations of Python `3.14.10` / `3.13.7` and flags `-O -u -B -W error` / `-u -B -W error` matched every deterministic receipt in [README.md](../README.md) and Table 10 bit-for-bit (`277` checks: `37` `primitive_self_audit`, `220` `theorem_witness`, `20` `structural_probe`; `35,437` inner evaluations; `ast=40,542`, `bc_objs=606` across `optimize=0, 1` [`303 × 2`], `bc_instrs=68,292` on `3.14.10` and `62,112` on `3.13.7`; `source_sha256` and `canonical_digest` identical). Live elapsed times (`1.79–2.15 s`) were faster than the benchmark times printed in Table 10 (`3.05–3.67 s`), consistent with wall-clock time being explicitly excluded from `canonical_digest`.
- **Recommended Fix:** None required.

### Finding 5 — `NOTE`: Bit-Identical Isolated Tectonic Rebuild, Clean Hygiene, & Zero Leaks Confirmed
- **Location:** [manuscript.tex](../manuscript.tex), [manuscript.pdf](../manuscript.pdf), [.zenodo.json](../.zenodo.json), [CITATION.cff](../CITATION.cff), [README.md](../README.md), [lean-certification-plan.md](../lean-certification-plan.md), [LICENSE](../LICENSE).
- **Explanation:** Twin isolated builds of `manuscript.tex` in an external `%TEMP%` directory using `Tectonic 0.17.0` with `SOURCE_DATE_EPOCH=1797811200` reproduced the frozen `manuscript.pdf` bit-for-bit (`521,846` bytes, `50` pages, `0` TeX warnings, `0` overfull/underfull boxes on the converged pass). All 7 text files are UTF-8 no-BOM, LF-only, single trailing LF; `.zenodo.json` is valid JSON with well-formed 5-paragraph HTML description; all 30 `\bibitem` entries are cited with 0 undefined references; and raw + FlateDecode-decompressed PDF scans across all 120 streams (including `/ObjStm` metadata) revealed zero leaks. (A benign Windows `Fontconfig error: Cannot load default config file` stderr notice from `tectonic.exe` did not affect exit code `0`, TeX logs, or deterministic PDF output.)
- **Recommended Fix:** None required.

---

## 3. Verification Scope, Operations Performed, & Exact Receipts

### 3.1 Frozen Snapshot Inventory & Immutability Verification (Pre- and Post-Audit)
All 8 files in the frozen directory were read/inspected and confirmed unmodified before and after all commands (no `__pycache__` or temporary artifacts created):

| File | Bytes | SHA-256 (Verified Pre & Post) | Hygiene |
| --- | ---: | --- | --- |
| [.zenodo.json](../.zenodo.json) | 11,228 | `d6c0372cc575e5765dffec7a5c9a2f5813b484974562fc7efd084c802f19c4f1` | UTF-8 no-BOM, LF, 1 trailing LF, ASCII |
| [CITATION.cff](../CITATION.cff) | 2,036 | `9b2a16e985e28fe2f63b37bfed1ac6177627564d60866318243b542bf5d95a7e` | UTF-8 no-BOM, LF, 1 trailing LF, ASCII |
| [LICENSE](../LICENSE) | 18,656 | `9e5f1b3c610b9c2da5c313bf81d577a7d1acec686bdb0384edefa6df0f90cd94` | UTF-8 no-BOM, LF, 1 trailing LF |
| [README.md](../README.md) | 25,229 | `8fa4fc11a2766b4951d5f3634dd98b0bff9fd70d39ebd44c8e5246fb6c8b82f6` | UTF-8 no-BOM, LF, 1 trailing LF |
| [lean-certification-plan.md](../lean-certification-plan.md) | 12,873 | `a080be5e29868f3fc7ee9a5c5a68705b738ed224869423bf21a0458fc739bd4f` | UTF-8 no-BOM, LF, 1 trailing LF |
| [manuscript.pdf](../manuscript.pdf) | 521,846 | `873e0012766b04027c7f46fbb1c5a10f1f10fda40f48c42dac068296c23078ef` | PDF 1.5, 50 pages, 120 FlateDecode streams |
| [manuscript.tex](../manuscript.tex) | 240,853 | `651e155eb8090f5e30928cc76d44e439944b45680877f014c0af9a6df2552a1c` | UTF-8 no-BOM, LF, 1 trailing LF, ASCII |
| [verify.py](../verify.py) | 184,288 | `ad2cd450bde1d11e77d4f864f37b43ad772b6ef85d612a24ee7860090dc63416` | UTF-8 no-BOM, LF, 1 trailing LF, ASCII |

### 3.2 Live Exact Python Verification Receipts (`verify.py`)
Executed directly inside `<FROZEN_SNAPSHOT>`:

| Command | Python | Exit | Warnings | Observed AST / BC | Checks | Inner Evals | Runtime | Canonical Digest |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | --- |
| `python -O -u -B -W error verify.py` | `3.14.10` | `0` | `0` | `ast=40542, bc_objs=606, bc_instrs=68292` | `277` | `35,437` | `1946.496 ms` (`2126 ms` wall) | `daf9742d1c8ad5ce67504c621b878209f6024ac102e82363e3aac759d5ce8630` |
| `python -u -B -W error verify.py` | `3.14.10` | `0` | `0` | `ast=40542, bc_objs=606, bc_instrs=68292` | `277` | `35,437` | `2147.354 ms` (`2318 ms` wall) | `daf9742d1c8ad5ce67504c621b878209f6024ac102e82363e3aac759d5ce8630` |
| `...\Python313\python.exe -O -u -B -W error verify.py` | `3.13.7` | `0` | `0` | `ast=40542, bc_objs=606, bc_instrs=62112` | `277` | `35,437` | `1786.318 ms` | `daf9742d1c8ad5ce67504c621b878209f6024ac102e82363e3aac759d5ce8630` |
| `...\Python313\python.exe -u -B -W error verify.py` | `3.13.7` | `0` | `0` | `ast=40542, bc_objs=606, bc_instrs=62112` | `277` | `35,437` | `2000.338 ms` | `daf9742d1c8ad5ce67504c621b878209f6024ac102e82363e3aac759d5ce8630` |

Key stdout lines (identical across all 4 runs):
- `source_sha256 : ad2cd450bde1d11e77d4f864f37b43ad772b6ef85d612a24ee7860090dc63416`
- `formal_coverage : 0` (plus all 5 `STRICTLY_OPEN` epistemic flags)
- `section_checks : [('INIT', 0), ('M0_CONTRACT_AND_SELF_AUDIT', 37), ('M1_MOBIUS_WALSH_AND_SUMCHECK', 35), ('M2_LARGE_FIELD_BPP_PROVER_WALL_AVGMAX', 34), ('M3_SMALL_FIELD_CRT_AND_RS_LOWER_BOUND', 45), ('M4_THREE_AND_FOUR_FOLD_FORRELATION', 28), ('M5_BOSONIC_TENSOR_FOCK_COMPRESSION', 16), ('M6_SPECTRAL_FORRELATION_SUMCHECK_AND_INVERSION', 45), ('M7_AUDITED_ENSEMBLES_AND_QCMA_CONDITIONING', 21), ('M8_INTERACTIVE_PROOF_COLLAPSE_AND_LATTICE', 16)]`
- `category_checks : [('primitive_self_audit', 37), ('structural_probe', 20), ('theorem_witness', 220)]`
- `inner_witness_evals : 35437` | `total_checks_passed : 277` | `STATUS : PASS`

### 3.3 Isolated Deterministic Tectonic PDF Rebuild Receipts
Copied [manuscript.tex](../manuscript.tex) into two fresh isolated external temp directories under `%TEMP%`, set `SOURCE_DATE_EPOCH=1797811200`, ran `tectonic` (`Tectonic 0.17.0`), and removed temp directories afterward:
- **Build 1 (`--print --keep-logs manuscript.tex`):** Exit `0`, wall `2560 ms`, `521,846` bytes, SHA-256 `873e0012766b04027c7f46fbb1c5a10f1f10fda40f48c42dac068296c23078ef` (**EXACT MATCH** to frozen `manuscript.pdf`). Converged TeX pass log: `0` warnings, `0` errors, `0` overfull/underfull hbox/vbox diagnostics, `50` pages.
- **Build 2 (`manuscript.tex`):** Exit `0`, wall `2139 ms`, `521,846` bytes, SHA-256 `873e0012766b04027c7f46fbb1c5a10f1f10fda40f48c42dac068296c23078ef` (**EXACT MATCH** to Build 1 and frozen `manuscript.pdf`).
- **PDF metadata & visual inspection:** `/CreationDate (D:20261221000000-00'00')`, `/Author` = `Daniel Fredriksen`, `/Title` matches manuscript/Zenodo/CFF, `/Count 50`. Visual page-image inspection performed on pages 1–5, 7–8, 17–20, 27–31, and 37–50 (covering title/abstract, all major tables, proofs, and bibliography).

### 3.4 Additional Independent Checks & Limitations
- **Mathematical audit performed:** Line-by-line verification of Definitions 1–3, Theorems 1–15, Corollaries 1–2, Propositions 1–2, Lemmas 1–3, Remarks 1–4, and independent exact integer verification of the $R = 81$ and $R = 27$ binomial tails printed in Theorem 4 and Lemma 3.
- **Hygiene & leak scan performed:** UTF-8/BOM/LF/ASCII checks across all 7 text files; JSON/HTML well-formedness check on `.zenodo.json`; basic YAML/structure check on `CITATION.cff` (`PyYAML` not installed in Python 3.14 stdlib); regex leak scan across all 7 text files and all 120 raw + FlateDecode-decompressed PDF streams (0 true leaks; only Python `frozenset` keywords and a CFF font glyph byte sequence `RXXX` in stream 83).
- **Explicitly not performed / scope limitations:** No web searches were run (external primary-literature bibliographic verification is assigned to the Grok lens, and recent 2025–2026 arXiv metadata was not externally fetched); no Lean 4 formalization exists (`formal_coverage = 0`); visual PDF inspection sampled 25 of 50 pages rather than every single page (though TeX reported 0 overfull/underfull boxes across all 50 pages); and this review is an AI-assisted technical audit, not external human peer review. Ordinary unrelativized $\mathsf{BPP}$ vs. $\mathsf{BQP}$ remains strictly open.
