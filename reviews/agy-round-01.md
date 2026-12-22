# Independent Prepublication Review Report — AGY Lens (Resources & Reproducibility)

- **Paper slug:** `forrelation-algebrization-tensor-fock-compression` (`v2.0.0`, superseding `v1.0.0` DOI `10.5281/zenodo.25490585` under Concept DOI `10.5281/zenodo.25490584`)
- **Frozen candidate commit:** `ead4167794dcec1199db3e9990004a3ca07050f0`
- **Immutable frozen copy audited:** `<FROZEN_SNAPSHOT>`
- **Assigned lens / round:** `agy` — Resources and Reproducibility (`round-01`)
- **Epistemic baseline:** Informal AI-assisted mathematical preprint (`formal_coverage = 0`, not Lean-formalized or externally human peer-reviewed). Ordinary unrelativized $\mathsf{BPP}$ vs. $\mathsf{BQP}$, unconditional $\mathsf{BQP} \subseteq \mathsf{dIP}$, the residual linear-rank prime window $\Omega(n/\log n) \le q = o(n)$, adaptive canonical-MLE complexity of directly supplied fixed-prime $2$-fold and large-field $3$-fold Gap-Forrelation, and algebrizing $\mathsf{QMA}^O \not\subseteq \mathsf{QCMA}^{\widetilde{O}}$ remain strictly open and are accurately scoped as such throughout.

---

## 1. Verdict & Severity Tally

- **Verdict:** `GO-WITH-NOTES`
- **Severity Tally:** `BLOCKER: 0 | MAJOR: 0 | MINOR: 1` *(plus 3 informational `NOTE`s)*

All 22 theorems, 3 corollaries, 3 propositions, 3 lemmas, 3 definitions, 4 remarks, 14 tables, 36 bibliography entries, and all 13 verification modules (`M0`–`M12`) in [verify.py](../verify.py) were audited in full. Live exact pure-stdlib zero-float execution reproduced the canonical digest, assertion count (`355`), and inner evaluation count (`268,737`) bit-for-bit across all four `(Python 3.14.10, Python 3.13.7) × (-O, non--O)` runs with exit code `0` and `0` warnings. Isolated Tectonic `0.17.0` PDF rebuild with `SOURCE_DATE_EPOCH=1797811200` reproduced [manuscript.pdf](../manuscript.pdf) bit-for-bit (`SHA-256 4f45f6b237fe12aa96395ca9c16aae5e095f09e59ade2851362b15433402bc76`) with `0` TeX warnings/overfulls/underfulls in `manuscript.log`. All tracked text files pass UTF-8 no-BOM / LF-only / trailing-newline hygiene, and raw + FlateDecode-decompressed PDF stream scans found zero path/username/prompt/secret leaks.

Only one minor typesetting issue (a single-word orphan page 77 in the compiled PDF) and three non-blocking informational notes were identified.

---

## 2. Numbered Findings

### Finding 1 — `MINOR`: Single-word orphan page 77 (`directions.`) before `\clearpage` and References
- **Location:** [manuscript.tex](../manuscript.tex#L1803-L1808) (Section 6.2, item 3 ending `...offering promising research directions.` followed immediately by `\clearpage`); rendered on page 77 of [manuscript.pdf](../manuscript.pdf).
- **Explanation:** Visual inspection of [manuscript.pdf](../manuscript.pdf) and an automated content-stream scan across all 79 pages show that Table 14 (`tab:dual-python`) floats to the top of page 76, pushing the single final word `directions.` of Section 6.2 item 3 onto page 77 (`13` literal text bytes total: `directions.77`) right before the manual `\clearpage` that begins References on page 78. Every other page in the manuscript contains $\ge 2{,}122$ text bytes.
- **Recommended Fix:** Remove `\clearpage` at [manuscript.tex](../manuscript.tex#L1807) (or slightly tighten spacing/phrasing in Section 6.2 / Table 14 so Section 6.2 finishes cleanly on page 76), rebuild deterministically with `SOURCE_DATE_EPOCH=1797811200`, and update the recorded page count (`79` $\to$ `78`), byte length, and SHA-256 in [README.md](../README.md#L3) and [README.md](../README.md#L44). (Safe to defer to a polish pass if the current frozen PDF bytes must stay untouched.)

### Finding 2 — `NOTE`: One-day offset between `SOURCE_DATE_EPOCH` (`2026-12-21`) and displayed release date (`2026-12-22`)
- **Location:** [manuscript.tex](../manuscript.tex#L61), [README.md](../README.md#L3), [README.md](../README.md#L44), [CITATION.cff](../CITATION.cff#L11), [.zenodo.json](../.zenodo.json#L79), and PDF metadata `/CreationDate(D:20261221000000-00'00')` in [manuscript.pdf](../manuscript.pdf).
- **Explanation:** All user-facing release metadata displays `2026-12-22` / `December 22, 2026`, whereas `SOURCE_DATE_EPOCH=1797811200` corresponds to `2026-12-21T00:00:00Z`. Because [README.md](../README.md#L44) explicitly documents `SOURCE_DATE_EPOCH=1797811200, corresponding to 2026-12-21T00:00:00Z` and the frozen PDF reproduces bit-for-bit under that exact epoch, reproducibility is completely intact.
- **Recommended Fix:** None required. If the PDF is rebuilt for Finding 1, optionally align `SOURCE_DATE_EPOCH` to `1797897600` (`2026-12-22T00:00:00Z`) and update [README.md](../README.md#L44) accordingly.

### Finding 3 — `NOTE`: Host-dependent elapsed wall-clock times in Table 14 and `README.md`
- **Location:** [manuscript.tex](../manuscript.tex#L1791-L1795) (Table 14) and [README.md](../README.md#L24).
- **Explanation:** Live re-execution on this host measured `31.11 s` (`-O`) / `27.30 s` (non-`-O`) on Python `3.14.10` and `22.28 s` (`-O`) / `23.24 s` (non-`-O`) on Python `3.13.7`, compared with `14.39 s` / `16.39 s` / `15.58 s` / `17.99 s` reported in Table 14. As documented in Table 12's caption, elapsed time is an observed-only diagnostic excluded from `canonical_digest`; every deterministic counter (`ast`, `bc_objs`, `bc_instrs`, `355` checks, `268,737` inner evals, `canonical_digest`) reproduced bit-for-bit identically across all four configurations.
- **Recommended Fix:** None required (optional parenthetical note in Table 14 caption that runtimes are host-dependent observed values).

### Finding 4 — `NOTE`: Inline justification without formal `\begin{proof}` wrappers on Proposition 1 and Corollary 3
- **Location:** [manuscript.tex](../manuscript.tex#L495-L507) (`Proposition 1`) and [manuscript.tex](../manuscript.tex#L1177-L1189) (`Corollary 3`).
- **Explanation:** Of the 31 theorem-like statements (`22` theorems, `3` corollaries, `3` propositions, `3` lemmas), `29` have explicit `\begin{proof}...\end{proof}` environments, while Proposition 1 and Corollary 3 embed their derivations inline (and cite Module `M2` / Lemma 1 + Theorem 15(3)). The mathematical reasoning is complete in both cases (Proposition 1's tagged 1-query quantum circuit and `q = 37` canonical-MLE midpoint counterexample, as well as Corollary 3's one-line combination of Lemma 1 and Theorem 15(3), were independently verified).
- **Recommended Fix:** None required; optionally wrap the brief inline justifications in `\begin{proof}...\end{proof}` in a future revision for visual uniformity.

---

## 3. Mathematical & Algorithmic Audit Summary (All Core & v2.0.0 Stage-3 Results)

Every theorem, lemma, proposition, corollary, remark, and verification module was checked line-by-line against [manuscript.tex](../manuscript.tex) and [verify.py](../verify.py):

1. **v2.0.0 Pigeonhole-Projection Breakthrough, Davenport Upper Bound, & $q = 3$ Dichotomy (Theorems 6–7, Corollary 2, Module `M10`):**
   - Verified the 6-line induction $R_q(k) \ge R_q(k-1) + \lceil R_q(k-1)/(q-1)\rceil$ (coefficient extraction on $y_k$ + pigeonhole over $\F_q^*$ + specialization $y_k = -(v^*)^{-1}$), exact piecewise bound ($n+1$ for $0 \le n \le q-1$; $q(q/(q-1))^{n-q+1}$ for $n \ge q-1$), universal zero-threshold bound $R_q(n) \ge (q/(q-1))^n > e^{n/q}$, and the 3-line MGF strict domination over eq. (12) using $a = (q-1)/(q-2)$ (including both parities of $n+k$ in $j \ge \lfloor(n+k)/2\rfloor + 1 \iff 2j - n \ge k + 1$).
   - Verified Olson's minimal-zero-sum construction $R_q(d(q-2)+1) \le (q-1)^d + 1$, the metered 15-term 5-variable witness ($15 < 17 < 18$) across all 32 basis tables at $(3,4,5)$, metered $(6,3)$ ($25 < 27$) and $(7,5)$ ($17 < 20$), and exact $R_5(2) = 3$.
   - Audited `_adaptive_tree_exists` ([verify.py](../verify.py#L6454-L6485)): canonical sorted-tuple memoization over all 27 query points in $\F_3^3$ is sound and complete, certifying exact adaptive depth $5$ across all $842 = 256 + 256 + 144 + 186$ incidences versus 4 non-adaptive queries on all $72/72$ Gap-1 tables (both degree-6 $P$ with reduced expansion and $\F_3$ rank audit $12\to 13, 19\to 20, 23\to 23$, and linear $L(f) \equiv W_f(111) + 2f(111) \pmod 3$ with degree-2 $1 - L(f)^2$, plus both Boolean and non-Boolean collision controls). Scope properly cites Aaronson–Wigderson (2009, Thm. 5.11(v)) and Girish–Raz–Tal (2022) while keeping directly supplied fixed-prime 2-fold adaptive MLE complexity open.

2. **v2.0.0 Harmonic-Mean Operator-Norm Compression & Boolean-Prior $\{0,1\}^N$ Theory (Theorems 15–17, Corollary 3, Proposition 3, Module `M9`):**
   - Verified $\Tr(E(\rho_Y - \rho_N)) = \bra{\Phi}(M_\Delta^\top \otimes E)\ket{\Phi}$ (including necessity of $M_\Delta^\top$ in exact $\Q(\zeta_3)$ on $\sqrt{3}\,\sigma_Y$ for both branch orderings $-3/2$ and $+3/2$), the shifted-POVM parallel-sum inequality $\TD(\rho_Y, \rho_N) \le \frac{ab}{a+b} \le \frac{1}{2}\|M_\Delta\|_{\mathrm{op}} \le \frac{1}{2}\Lambda_{2T}$, full-group character eigenvalues $q^N(\mathcal{D}_Y(A) - \mathcal{D}_N(A))$, tightness $\epsilon(1 - 1/s)$ via uniform coset-intersection superposition (and $59.25\times$ / $1.5\times$ tightening on $(2,3,2)$), and the entrywise coset, exact rational Gaussian-elimination rank (`11`), eigenvector attainment, $LDL^\top$ enclosure, and fail-closed zero-matrix / $K_{1,7}$-star mutation controls.
   - Verified the universal 3-term Boolean Gram kernel ($c^\top v(A) = 0, c^\top G = 0, G\overline{c} = 0$, $1 + 9M^2$ Parseval blowup), rigorous dual-certificate soundness in `_exact_dual_span_dim_q3` ([verify.py](../verify.py#L5222-L5327)) yielding exact dimensions $(1,11,16)/16$ and $(1,35,233)/256$, disjoint $T=1$ zero-TD $(Y_{24}, N_{24})$ ($A_0 = 0$, 162 matching $\le 4$-marginals, $973/973$ characters), unconditional Boolean Parity exponential-margin amplified-$\QCMA^{\widetilde{O}_q}$ lower bound (exact rational $\ln 2$ bracketing and 180k-digit integer check at $n = 18, q = 5, m_w = 10, T = 1, R = 151, T' = 151$), zero-shortcut metered verification of Counterexample A's $O(n^3\log n)$ witness-free block-parity algorithm via `_PrefixFixedMLEOracleView` ($252/256$ unconditional votes, $252/252$ non-wrapping, $16/16$ block majorities, $4/4$ global XORs, $r=9$ binomial union bound $< 1/6$), Counterexample B, and the black-box $\QMA$ lower bound $T = \Omega(N/(w+1))$ alongside Dall'Agnol–Gur–Roy Moulik–Thaler (2022).
   - Verified Proposition 3's Marriott–Watrous maximally mixed witness ($I_{2^w}/2^w$) obstruction proving $\frac{ab}{a+b} \ge \delta_{T'} \ge \frac{1}{2}2^{-w}$ (accounting for $\le 2$ multilinear queries per coherent Boolean XOR call).

3. **v2.0.0 Non-Affine Bent Difference-Set Spectral Classification & $10!$ Permutation DP (Theorems 10 & 21, Modules `M11`–`M12`):**
   - Verified universal even-$n$ autocorrelation $r_{S_b}(d) = |S_b| - 2^{n-2}$ and exact zero trace distance against all reversible $(1,1)$-quantum-point circuits (including adaptive circuits between $O_A$ and $O_B$) via independent shift factorization; independently confirmed the classical count $|\mathcal{B}_4| = \frac{5}{8}\cdot 448 = 280$; verified $\mathrm{GL}(4,\F_2)$ transitivity + Hadamard translation invariance + contragredient intertwining yielding exact $6$-dimensional $8K|_{\operatorname{im}\Pi_{S_A}}$ characteristic polynomials and counts $(2{,}800, 42{,}000, 33{,}600)$ across all $78{,}400$ pairs, plus support-$\ge 4$ Isotropic-$2$-Plane leakage ($27/784$ / $1/28$, MSB-first $\{0,4,8,12\}$ matching `ml_tensor_vec((2,2,0,0), 3)`).
   - Verified Theorem 10's whole-prefix statistic $A(S)$, unconditional product measure + conditioning on $|P| = 2r$ with $(1/2)^r$ uniform-block tail and strictness witness $(3,5,5,5)$ at $r = 4$, exact Bernoulli half-support miss probability $(1 - 2^{-K})^s$, exact $S_8$ fraction $9/70$, exact bit-level formula alignment for $f_{4\text{-}\mathrm{role}, 10}$ between prose and code, and the $1{,}022$-subset DP over all $10! = 3{,}628{,}800$ permutations (`0` easy orders, exact min $31/21$, exact max $5$, alternate-map negative control $\E[Y_3^2] = 19$).

4. **Retained & Hardened v1.0.0 Core (Theorems 1–5, 8–9, 11–14, 18–20, 22, Corollaries 1–2, Propositions 1–2, Lemmas 1–3, Modules `M0`–`M8`):**
   - Verified Möbius–Walsh collapse and all $k$-pole interpolations (Theorem 1), uniform $U_n = \lfloor 2^{3n/2}\rfloor$ verification (including exact equivalence of `q > (u_n >> 1)` and `2*q > u_n` for odd $U_n$ such as $U_5 = 181$) and rank-based $\lceil\log_2 d\rceil$-bit fair-coin rejection sampling with coupling to ideal randomness across Theorems 2(2), 11(1), and 18(2) (including `M6`'s exact Fermat-prime $q = 17, 257$ regressions and history counts `{17: 1, 16: 46, 15: 226}`).
   - Verified Rosser–Schoenfeld (1962) Theorem 9 + $x \ge 41$ lower bound arithmetic ($n \ge 34$), tie-breaking-toward-$0$ grid level bound $2k_{\max} + 1 \le \lceil 2B/h\rceil + 1$ for all $B, h > 0$ (Theorem 3), block-product tensorization (Corollary 1), control-only register block-diagonality and exact large rational fractions in Theorem 4 ($R = 81$) and Theorem 20 (including $\Tr(\rho_3'^2) \le 2(3/4)^M$ and $n \ge 8$ strict positivity), Proposition 1's tagged 1-query quantum circuit and `q = 37` canonical-MLE midpoint break (`3095/4096`), Theorem 19's subspace spectrum and $\Omega(n)$ inversion (independently confirmed by literal $64 \times 64$ exact rational matrix multiplication at $n = 9$: $\Tr(K_{\mathrm{NO}}^k) = (8, 2, 1/2, 1/8)$ vs. $\Tr(K_{\mathrm{YES}}^k) = (8, 15/8, 71/64, 519/512)$), Lemma 2's coordinated-prover parallel repetition (plus 125-tape brute-force cross-check), Lemma 3's exact $R = 27$ fraction, and Theorem 22's dyadic denominator bound ($2^{2s+2} \mid 2^{2s+3}$), Adleman-only $\BPP/\poly = \Pcls/\poly$ proof, and all 42 unconditional baseline edges of the 27-vertex graph.

---

## 4. Verification Scope, Operations Performed, & Limitations

### 4.1 Frozen File Integrity & Text Hygiene (Verified Before and After Audit)
All 8 files in the immutable frozen directory were read completely and verified unchanged at audit end; all 7 tracked text files are valid UTF-8 with **no BOM**, **LF-only** line endings, and **trailing LF**:

| File | Bytes | Lines | SHA-256 (Verified Exact Match) | Hygiene |
|---|---:|---:|---|---|
| [.zenodo.json](../.zenodo.json) | 16,987 | 80 | `24dc974296581ef3fd62b623936d04f2e79d82962aa8ecf1442ff2bb175d2f52` | UTF-8, no BOM, LF, valid JSON & `<p>` HTML |
| [CITATION.cff](../CITATION.cff) | 3,214 | 26 | `329025b31ad3d3ae95e9a33872532b36a02d2566d40df0686cb4689376bdb53e` | UTF-8, no BOM, LF, valid CFF 1.2.0 keys |
| [LICENSE](../LICENSE) | 18,656 | 395 | `9e5f1b3c610b9c2da5c313bf81d577a7d1acec686bdb0384edefa6df0f90cd94` | UTF-8, no BOM, LF (CC BY 4.0) |
| [README.md](../README.md) | 57,294 | 84 | `3fe966366de67cbfbbbab136a775293f4fc9260e61a53b46ffbd655b5463d46c` | UTF-8, no BOM, LF |
| [lean-certification-plan.md](../lean-certification-plan.md) | 24,748 | 33 | `2e7d8626830749dd7d64cd4e3e4e71132bc6de1502e12c3fcdf498a55216157b` | UTF-8, no BOM, LF |
| [manuscript.pdf](../manuscript.pdf) | 746,086 | 79 pp. | `4f45f6b237fe12aa96395ca9c16aae5e095f09e59ade2851362b15433402bc76` | PDF, 152/152 FlateDecode streams clean |
| [manuscript.tex](../manuscript.tex) | 389,540 | 1,951 | `735162ce6482ace6f7174f0ad9fb512cb983d1ef54bca808a23cdbc8b2446879` | UTF-8, no BOM, LF, 0 broken refs/cites |
| [verify.py](../verify.py) | 307,497 | 7,534 | `7b80744308583297661fc0990e87eadbd7248b74edb3651645d431356fa6b189` | UTF-8, no BOM, LF, pure-stdlib zero-float |

### 4.2 Live `verify.py` Execution Receipts (All 4 Dual-Python Configurations)

| Command Executed (inside frozen directory) | Python | Exit | Runtime (script / wall) | Observed `m0_diag_counts` (`ast` / `objs` / `instrs`) | Checks / Inner Evals | `canonical_digest` |
|---|---|---:|---|---|---|---|
| `python -O -u -B -W error verify.py` | `3.14.10` | `0` | `31.114 s` / `31.808 s` | `68393` / `1044` / `121470` | `355` / `268737` | `17e1a4e32388e0c50a6894846944fac60cee2dae6c33f4ee83cbdbf45b9e8583` |
| `python -u -B -W error verify.py` | `3.14.10` | `0` | `27.301 s` / `27.891 s` | `68393` / `1044` / `121470` | `355` / `268737` | `17e1a4e32388e0c50a6894846944fac60cee2dae6c33f4ee83cbdbf45b9e8583` |
| `python3.13 -O -u -B -W error verify.py` | `3.13.7` | `0` | `22.280 s` / `23.177 s` | `68393` / `1044` / `109652` | `355` / `268737` | `17e1a4e32388e0c50a6894846944fac60cee2dae6c33f4ee83cbdbf45b9e8583` |
| `python3.13 -u -B -W error verify.py` | `3.13.7` | `0` | `23.242 s` / `23.758 s` | `68393` / `1044` / `109652` | `355` / `268737` | `17e1a4e32388e0c50a6894846944fac60cee2dae6c33f4ee83cbdbf45b9e8583` |

Key stdout lines confirmed across all four runs:
- `source_sha256 : 7b80744308583297661fc0990e87eadbd7248b74edb3651645d431356fa6b189`
- `category_checks : [('primitive_self_audit', 40), ('structural_probe', 25), ('theorem_witness', 290)]`
- `inner_witness_evals : 268737` (independently verified split: `37,586` in `M1`–`M8` + `231,151` in `M9`–`M12`)
- `total_checks_passed : 355` (`249` in `M0`–`M6` + `106` in `M7`–`M12`)
- `STATUS : PASS`

### 4.3 Isolated Deterministic Tectonic PDF Rebuild & Log Audit
- **Tool version:** `Tectonic 0.17.0` (`tectonic`)
- **Command:** Copied `manuscript.tex` into a fresh temporary directory under `$env:TEMP`, set `$env:SOURCE_DATE_EPOCH="1797811200"`, executed `tectonic.exe --outdir <tmp> <tmp>\manuscript.tex`, verified SHA-256 against frozen `manuscript.pdf`, and deleted `<tmp>`.
- **Result:** Exit code `0`, elapsed `8.689 s`, rebuilt size `746,086` bytes, rebuilt SHA-256 `4f45f6b237fe12aa96395ca9c16aae5e095f09e59ade2851362b15433402bc76` (**exact bit-for-bit match** with frozen `manuscript.pdf`).
- **Full TeX log audit (`--keep-logs` in isolated temp dir):** `445` log lines scanned for `Warning|Overfull|Underfull|Error|Missing character|Undefined|multiply defined` $\to$ **0** TeX/LaTeX warnings, **0** overfull/underfull boxes, **0** undefined references or citations. (The benign Windows `Fontconfig error: Cannot load default config file` stderr notice is a local Fontconfig environment message, not a TeX warning.)

### 4.4 Leak Scan, LaTeX Cross-Reference Audit, & Additional Independent Checks
- **Leak scan:** Scanned all 7 tracked text files plus raw and all `152/152` FlateDecode-decompressed PDF streams for local usernames, Windows/POSIX paths, tool directories, prompt/agent strings, and draft markers $\to$ **0 leaks** (only benign false-positive matches: `WIPO` in `LICENSE`, `TeX USERS GROUPS` in Latin Modern font headers, `attempting` in body text, and binary glyph bytes `RXXX` in stream 114).
- **LaTeX structural audit:** `22` theorems, `3` corollaries, `3` propositions, `3` lemmas, `3` definitions, `4` remarks, `14` tables, `29` proofs, `109` labels (`0` duplicates, `0` missing refs), `36` bibitems (`0` duplicates, `0` missing cites, `0` unused bibitems).
- **Independent cross-checks executed:** Verified Theorem 4's $R = 81$ and Lemma 3's $R = 27$ exact displayed fractions digit-for-digit; verified all 4 Pigeonhole-Projection domination benchmark integers and ratios; verified literal $64 \times 64$ exact rational matrix traces $K^1, \dots, K^4$ for Theorem 19 at $n = 9$; verified zero unguarded `.numerator` rational-to-integer conversions in `verify.py`; visually inspected pages 1–2, 7–12, and 67–79 of `manuscript.pdf` and scanned text lengths of all 79 page streams.

### 4.5 Explicit Limitations
- **Not performed / out of AGY lens scope:** Primary-literature web verification of external arXiv preprints (`arXiv:2609.25680`, `arXiv:2604.11952`, `arXiv:2511.09551`, etc.) was not performed in this lens (allocated to the Grok lens). `PyYAML` is not installed in the system Python environment, so [CITATION.cff](../CITATION.cff) was validated by direct line-by-line inspection and key presence rather than a third-party YAML schema validator. No Lean 4 formalization exists (`formal_coverage = 0`), and no files were modified in the immutable frozen copy.
