# Three-lens prepublication review: Proofs and Quantifiers lens (fable, round-04)

**Paper:** `forrelation-algebrization-tensor-fock-compression` v1.0.0, frozen candidate `1f4a34f01c9f218fa2f8347cbc846007f757c521`
**Reviewer:** Claude Opus 5.5, high reasoning effort, read-only review of the supplied files

## 1. Verdict

**GO-WITH-NOTES**

I re-derived all 15 theorems, 2 corollaries, 2 propositions and 3 lemmas line by line. None has a mathematical error that changes the stated result. All remaining findings fall into three groups:
- one quantifier gap in how a verifier is described;
- vacuous-range and implicit-assumption statements that need to be made explicit;
- places where the manuscript describes `verify.py` more strongly than the code actually asserts.

Ordinary BPP vs. BQP is untouched and correctly labelled STRICTLY OPEN throughout.

## 2. Severity tally

**BLOCKER: 0 | MAJOR: 0 | MINOR: 5** (plus 11 NOTEs)

## 3. Verification scope, operations and limitations

**Performed (static and by hand only):**
- Re-derived every proof step, quantifier, sign, phase, normalization and constant in `manuscript.tex`, including:
  - the Möbius identities;
  - the forward-difference and Lagrange formulas;
  - the Wilson specialization;
  - the 4ℤ-injectivity argument;
  - the Rosser–Schoenfeld arithmetic: 0.6411·34 − 1.7094 > 0;
  - the Razborov–Smolensky degree count and the KL bound 19/36 < 2/3 ⇒ 23/96;
  - the purity bound (3/4)^M;
  - the Audenaert–Fannes, Nayak–Salzman chain (13/45 > 1/4; 648 and 81 constants);
  - the subspace spectrum 2^{t−(n−d_W)} with multiplicity 2^{d_U−t};
  - the inversion inequality M(2^k−2) > 8^k−8;
  - the Dual-Rail difference-of-squares identity;
  - the coset formula;
  - the backward induction in Lemma 2;
  - the bisection width recurrence.
- Hand-checked small cases:
  - purity 11/32 at m = 1 (full enumeration of all 9 δ values);
  - χ₁₁ = L₍₂,₂₎ + L₍₀,₁₎ + L₍₁,₀₎ and the 5-term χ₁₁₁ decomposition over 𝔽₃;
  - the Gr(2, 𝔽₂⁴) gap 1/400 (7 of 35 subspaces contain e₄, and e₄ ∉ V ∩ V^⊥);
  - the wraparound values −1/4 and −3/4;
  - the Φ_NO fractions 47/128, 191/1024, 767/8192 and −11/16;
  - the CRT tuples for n = 4, 8, 20, 40;
  - the k-selection results (4, 6, 12, 11);
  - the 32-distinct-pair structure of the bent orbit.
- Checked the binomial tail constants approximately:
  - ε₈₁ ≈ 9.73·10⁻⁴;
  - Pr[Bin(27, 11/24) ≥ 14] ≈ 0.3308;
  - Pr[Bin(39, 1/3) ≥ 20] ≈ 0.01550 < 1/64 = 0.015625. This holds, but only by a margin of about 1%.
- Reconstructed the `verify.py` accounting statically, and it **matches exactly**:
  - by module: M0 37, M1 35, M2 34, M3 45, M4 28, M5 16, M6 45, M7 21, M8 16, total **277**;
  - by category: 37 primitive self-audit, 220 theorem witness, 20 structural probe;
  - inner evaluations: 2918 + 7986 + 3852 + 4639 + 3648 + 165 + 12086 + 143 = **35,437**.
- Compared each manuscript "Executable certification" paragraph against the corresponding code path.
- Checked the four wrapper files (`README.md`, `CITATION.cff`, `.zenodo.json`, `lean-certification-plan.md`) against the manuscript.

**Not performed:**
- **I did not run `verify.py`.** No shell commands were executed, no Python interpreter was used, and no Tectonic build was run.
- The canonical digest, source SHA-256, observed AST and bytecode counts, run times, PDF hash and the 50-page count were not checked; they are taken as stated.
- No web or literature lookup was done; that belongs to the Grok lens. arXiv:2604.11952, 2609.25680 and 2511.09551 are near or past my training cutoff, and I cannot confirm their content. The older bibliographic entries look correct from memory.
- No files were edited, no git commands run, nothing was sent to external services, and no subagents were used.

## 4. Findings

### F1. MINOR: Thm 2 Part 2 verifier assumes the verifier knows B_n
**Location:** `manuscript.tex`, Thm `thm:two-query-sumcheck` Part 2 ("rejects any claimed integer Z₀ ∉ [−B_n, B_n]"); repeated in the abstract and Table `tab:proof-obligations`.

**Issue:** The decoding statements in Parts 1(b) and 1(c) are correct. The problem is that for odd n ≥ 5 the quantity B_n = max_g ‖W_g‖₁ has no known closed form, and computing it means searching over all 2^{2^n} functions. A uniform verifier only has the bound U_n := ⌊2^{3n/2}⌋.
- If the verifier rejects claims outside [−U_n, U_n] and 2B_n < q ≤ 2U_n (balanced), or B_n/2 < q ≤ U_n/2 (4ℤ-aware), a cheating prover can claim Z₀ = Z ± q or Z₀ = Z ± 4q inside [−U_n, U_n].
- That claim has the correct residue, passes the sumcheck with probability 1, and can flip the threshold test.

So the stated soundness, for "odd q > B_n/2" in particular, needs B_n to be known. That is fine for even n (B_n = 2^{3n/2}) and for n = 3 (found by enumeration), but not uniformly in n.

**Fix:** In Part 2, state the verifier's rejection window as [−U_n, U_n] and require q > 2U_n (balanced) or q > U_n/2 (4ℤ-aware, n ≥ 2). Alternatively, state explicitly that B_n is supplied as advice or is known. Theorem 4 does not have this problem, because there the lift happens inside an information-theoretic reduction.

### F2. MINOR: Thm 14 never says where its bound becomes non-vacuous
**Location:** Thm `thm:dual-rail`, eq. `eq:dual-rail-lb`, stated for all n ≥ 3.

**Issue:** The numerator 2^{n−1}/648 − (2n+3)/162 is positive only when 2^{n−1} > 8n + 12, which means **n ≥ 8**. At n = 7: 64/648 = 0.0988 < 17/162 = 0.105. For 3 ≤ n ≤ 7 the bound is vacuous, and unlike Theorem 4 ("strictly positive whenever n−k ≥ 4"), the paper never says so.

**Fix:** Add "(strictly positive for n ≥ 8, vacuous for 3 ≤ n ≤ 7)", or restrict the hypothesis to n ≥ 8.

### F3. MINOR: one step in the proofs of Thms 4 and 14 relies on an unstated assumption
**Location:** Thm `thm:prover-wall` Step 4, in the claim Re⟨Φ^ideal_α | Φ^actual_α⟩ ≥ 1 − (3/2)ε₈₁. Theorem 14 reuses the same step.

**Issue:** The per-basis-state fidelity calculation, Σ_y ω^{y−F}‖φ_y‖² with real part ≥ 1 − ε − ε/2, is correct for each computational basis state (α, b). Lifting it to the superposition 2^{−M/2} Σ_b needs the cross terms ⟨α, b′, 0| U†·U_ph·U |α, b, 0⟩ with b′ ≠ b to vanish. That holds only if Bob's data register B is used purely as a control throughout U: oracle answers are applied controlled on b, and B is never written to. The simulation does behave this way, but the proof never says it.

**Fix:** Add one sentence saying that B, and Alice's classical register A, are control-only, so U is block-diagonal in (α, b). That is why the bound passes to the superposition.

### F4. MINOR: Live CRT recovery at n = 8 tests 32 of 256 masks
**Location:** The "Executable certification" paragraph after Cor `cor:block-product`, which reads "(verified for all n ∈ {4,6,8} on bent YES and pseudorandom NO)". Code: `run_module_3_small_field_crt_and_rs_bound`, the `test_masks` branch.

**Issue:** For n ≤ 6 every mask is tested. For n = 8 the code tests a 32-element subset: {0, 255}, single-bit masks, their complements, and multiples of 17. The manuscript and the coverage table (`tab:coverage-scope`) do not mention this. The sentence is also garbled, apparently missing a phrase like "live CRT Walsh recovery".

**Fix:** Write "all 2^n masks at n ∈ {4, 6} and a 32-mask subset at n = 8", either there or in coverage row 10, and repair the sentence.

### F5. MINOR: Some quoted exact values are pinned only by the digest, not asserted
**Location:**
- M4 spike-crush totals "13+1 = 14, 19+1 = 20, 25+1 = 26" (code asserts only `tot_sp_q <= 4*n_sp` and that g used exactly 1 query);
- M6 "A6_ns9 Rayleigh 345/448" (code asserts only ≥ 49/64);
- `tab:coverage-scope` row 2.

**Issue:** These numbers enter `canonical_payload` and so are fixed by the digest, but no check fails if they change. My hand derivation agrees with the stated totals: three queries per depth plus one gives 3n + 1 = 13, 19, 25. The purities 809/8192 and 61121/8388608 are correctly labelled "observed, digest-pinned". The spike totals and 345/448 are presented as certified without that label.

**Fix:** Either add equality checks (`orc_sp.query_count == 3*n_sp + 1`, `ray_ns9 == Fraction(345, 448)`) or label these values "digest-pinned (observed)" as is done for the purities.

### NOTEs (no change required)

- **N1 (Cor 2 and Thm 5, closed form):** The abstract, intro, README and `.zenodo.json` state the T < (1/(2(n+1)))·exp(23n/(96(q−1)²)) bound without "n ≥ 16(q−1)". The statement is still **true for every n ≥ 1**. When n < 16(q−1), exp(·) < 6.8 < 2(n+1), so the right-hand side is below 1 and only T = 0 qualifies. Likewise rank_ML(χ) ≥ 2 exceeds the closed-form bound there, because the coordinates of χ sum to 0, so χ ∉ 𝒮₁. The authors could drop the restriction, with this one-line justification.
- **N2 (Thm 6 Part 2):** "Variance drops 2^n − 1 → 0" loosely describes a deterministic tree procedure. M4's spike check uses single-suffix zero-pruning, which is valid only because f ≡ 1, not the Hoeffding tree search. Coverage row 10 already discloses this.
- **N3 (tautological checks):**
  - The M4 4-fold check computes Σ W₁² · Σ W₄² / N³ (Parseval) rather than averaging Y₄².
  - The M2 "q3" quantizer is the identity, so its zero-bias assert is trivial.
  - The M2 and M4 checks `var == e2 − φ²` hold by definition.
  - The M7 Lemma 1 "witnesses" are plain arithmetic, which is disclosed.
  - The M8 all-4-fills check only exercises unpromised pairs on YES inputs. That is the only case possible in QCMA, and it is disclosed.
- **N4 (hard-coded values):** M2 Prop 1 baselines 11/16 and 1/2; M6 NO multiplicities 32 and 64; the M5 `cp_vs_ml_rank_separation` dict, where rank_CP = 1 is never computed but is trivially true; the M8 edge set. All are disclosed or trivially justified.
- **N5:** The closed form `eq:rs-exp-closed` is never checked numerically against the exact bound. As a suggestion, assert exact ≥ closed form at (3, 120); the values are about 5.1·10¹⁰ vs about 10.9.
- **N6 (notation):** m, M, r, d and g each carry two or three meanings, for example g as a Gaussian vector in Thm 3(3b) and M as both a mass function and the node ceiling in Thm 6. Editorial only.
- **N7:** Thm 4 says "Fix n ≥ 2" while Part 1 says "for every n ≥ 1". In Thm 10, the hypothesis "log₂ q = poly(n)" is not needed for the volume decay, and 2^{−Ω(2^n)} is better described as exponential in N.
- **N8:** Thm 15 cites Bennett–Gill for BPP/poly = P/poly, where Adleman with amplification is the standard source. BQL ⊆ BQP assumes a polynomial-time-bounded definition of BQL.
- **N9:** Lemma 2 (exact binomial value against coordinated provers for monotone f) is correct, and Module M8's non-circular 125-tape brute force is a good independent check. The statement is essentially known; a textbook-level citation would help.
- **N10:** Thm 5 Part 2's YES and NO pair is trivially separated by Boolean queries. The result is only about the pointwise mod-q product stream, which the intro scopes correctly.
- **N11:** The check label `thm2_bertrand_compatible_prime_interval_all_n1_to_6` refers to Theorem 4 Part 1. The intro phrase "100% zero-float … executable verification" could be misread as "100% of results executably verified"; consider "exact (zero-float) arithmetic".

## 5. Theorem-by-theorem audit summary

| Result | What I checked | Status |
|---|---|---|
| Thm 1 | Involution identities (1−μ = 1/(2−2t), 1−2μ = t/(1−t), 2−2μ = 1/(1−t)); factor identity; 3(a) expansion; (k+1)-st difference valid over any ring, with poles only where m ≡ 0; 𝔽₉ sharpness example; 3(c) Lagrange at 0; 3(d) leading coefficient (−1)^k∏_J(2−2r_j)^{−1}S_g; Wilson case | ✓ |
| Thm 2 | Z = N − 2Na₀ − 2Nb₀ + 4aᵀHb; B_n ≤ ⌊2^{3n/2}⌋; balanced iff q > 2B_n; 4ℤ-injectivity (|z₁−z₂| ≤ 2B_n < 4q); 1−(1−2/(q−1))^n soundness; exhaustive counts 20, 36, 10 out of 100 match the formulas | ✓ except **F1** |
| Thm 3 | Parity-aware lift; E[Y] = Φ, E[Y²] = 1; Chebyshev with T = ⌈12/Δ²⌉; signed decision rule; r ≤ ⌈(n+1)/log₂(n+2)⌉; RS arithmetic for n ≥ 34 plus computed range 3…120; Rademacher clip and quantize bias 0.3415Δ < Δ/2; 3(c) | ✓ |
| Cor 1 | Block tensorization; both cases; residual 2^r ≤ 2^d; q ≤ n in Case 2; masks a | ✓ |
| Thm 4 | Embedding constant C = 2∏(2−2r_j); purity (3/4)^M; Rényi-2 ≤ von Neumann; trace distance √(3ε) < 1/18; Audenaert–Fannes 13/45; 81Q qubits Alice→Bob including U†; 162Q ⇒ M/648 − 1/81; Bertrand ⌈log q⌉ ≤ ⌊3n/2⌋+3; packing; character control (S_g = 0 when a_k = 1, which is still consistent) | ✓, **F3** |
| Prop 1 | 32 distinct pairs × 16 via Q(b ⊕ π(a)) = Q(a)+Q(b)+a·b; W_g = 4f ⇒ Z = 64; baseline 11/16; L₄ sandwich | ✓ |
| Thm 5 | Blindness (2^m ≡ 2, N ≡ 4, Z ≡ 8); counting bound; spanning ⇒ Σc_tL_{z_t} = χ; Walsh identity; sub-grid union bound; Smolensky degree bound ⌈(n+k)/2⌉−1 ≤ d; closed form 1/2 − 25/96 = 23/96 | ✓, N1 |
| Thm 6 | Partial-Parseval scaling 2^{−n−j}ΣW²; Hoeffding and adaptive union; cap K never triggered; omitted mass Δ²/32; Part 3 E[Y₃²] = NΣf̂²ĥ²; Part 4 spectrum, zero-variance slices, E[X] = Φ₃, E[X²] = Σ_Vĥ² | ✓, N2 |
| Thm 7 | Spectrum 2^{3r}, support 2^{2r}; Bern(2^{−r}) alive child, dead child ≡ 0; reversed order uses bijectivity of c | ✓ |
| Thm 8 | Degree 3; 3 queries; Φ₄ = N^{−5/2}Σ; E[Y₄²] = N | ✓ |
| Thms 9–11 | Phase kickback sign; supp = 2^k; c L_z injectivity; rank ball ≤ q^{T(n+1)}; induction D ↦ D + γL_z | ✓ |
| Cor 2 | Characteristic function 1[E ∈ 𝔽_q^*χ]; rank(cχ) = rank χ; ⌈R/2⌉ two-branch sharpness; q = 3 average 1/2 | ✓, N1 |
| Thm 12 | Trace identity; 0 ⪯ K ⪯ I; degree ≤ 3, including k = 2; 1−2φ = (1−2u)(1−2v); sampling-set sizes q, q−1, q−2; k-selection bound | ✓ (q depends on k; model assumption is disclosed) |
| Thm 13 | dim(W ∩ U^⊥) = d_W − d_U + t; NO and YES constructions, size-matched (threshold may even depend on \|A\|, \|B\|); 2·4^k(2^k−2) ≥ 8^k; k = 1 equality | ✓ |
| Thm 14 | W_{O_B} = W_b ± 1; Σ = M(\|b\|+2) − Z_m; \|B\|^{k−2}; restricted-ensemble purity 2(3/4)^M; +2n bits | ✓, **F2**, F3 |
| Prop 2 | Coset formula; midpoint derivatives; [6,3,3] weight enumerator (1,0,0,4,3,0,0) hand-verified; antisymmetric probability α·1[d ∉ C]; 7 positive / 7 zero TVD counts reconciled | ✓ |
| Lemma 1 | Hoeffding exp(−R/18) < η; chain; 7/12 < 2/3; Remark 3 entrywise bound ε\|𝒮\| | ✓ |
| Lemma 2 | Posterior factorization; induction steps at prover and verifier turns | ✓, N9 |
| Lemma 3, Thm 15 | Exact acceptance probability for dyadic p̂; 31/256 < 1/8; 27-copy restoration; width ≤ 2^{−s}+2η; denominator 2^{2s+3}; PromiseQCMA ⊆ PromiseMA (119/192, 73/192); BQP/poly argument; 27 vertices, 42 edges, 21 SCCs (counted by hand) | ✓, N8 |

## 6. Manuscript ↔ `verify.py` correspondence

- Every "Executable certification" paragraph matches a concrete code path, and the check counts in each table match the code exactly. Beyond the hard-coded values already disclosed, I found none that are presented as derived.
- Gaps between claim and test are F4 and F5 above, plus the trivial checks in N3.
- Extrapolations from finite checks to statements for all n are handled correctly: every universal claim has a prose proof. The code is consistently described as finite witnesses. The CRT range 3…120 overlaps the RS range n ≥ 34, so the "q_r ≤ 3n for all n ≥ 3" proof is complete.

## 7. Wrapper consistency

- `README.md`, `CITATION.cff`, `.zenodo.json` and `lean-certification-plan.md` match the manuscript on theorem numbering, constants, counts (277, 35,437, module tallies), scope limits and the open-problem statements.
- I found no overclaim relative to the manuscript. The wrappers repeat the abstract's omission of "n ≥ 16(q−1)" for Cor 2, which is harmless (N1). They also inherit F1's B_n wording.
- The README's PDF facts (50 pages, 521,846 bytes, SHA-256 `873e…78ef`) and the GitHub/Zenodo URLs were not checked here.

## 8. Fixes recommended before release

1. Rewrite the Thm 2 Part 2 verifier in terms of U_n = ⌊2^{3n/2}⌋ (F1).
2. State that Thm 14 is vacuous for n ≤ 7 (F2).
3. Add the control-only-register sentence to Thm 4 Step 4 (F3).
4. Disclose the 32-mask subset at n = 8 and repair the garbled sentence (F4).
5. Assert, or label as digest-pinned, the spike totals and 345/448 (F5).

None of these changes a theorem's conclusion as it applies to the paper's main regimes.
