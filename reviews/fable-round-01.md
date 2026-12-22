# Prepublication review: `forrelation-algebrization-tensor-fock-compression` v2.0.0, round-01, proofs-and-quantifiers lens (Opus 5.5)

## 1. Verdict

**GO-WITH-NOTES**

I found no error that breaks a theorem. I re-derived the proofs of all 22 theorems, 3 corollaries, 3 propositions and 3 lemmas line by line and they hold as stated. The problems are wording that claims more than the math shows, some descriptions of what `verify.py` does that are stronger than what it does, and one small factual slip.

## 2. Severity tally

**BLOCKER: 0 | MAJOR: 0 | MINOR: 9**

There are also 8 NOTE items in §4. They are not counted in the tally.

## 3. Findings

**F1 (MINOR): "completely closing" and "breakthrough" overstate a narrowing.**
- **Where:** the abstract ("completely closing the previous gap … down to the narrow logarithmic sliver"), §1.1 item 1, Thm 6(4), Rem. 2, and the README heading ("Sublinear-Prime Breakthrough"). §1.1 also says "three major analytical and computational breakthroughs".
- **Math:** Thm 6 gives superpolynomial R_q(n) only for q = o(n/log n), since exp(n/q) is polynomial at q = Θ(n/log n). Cor. 1 is polynomial only for q ≥ cn. So the window Ω(n/log n) ≤ q = o(n) stays open, and the paper itself says so. The gap is narrowed, not closed. "Narrow" is only true on a log scale.
- **Fix:** say "narrows … to". Drop "breakthrough" and "completely closing". Say "6-line" only as an informal description.

**F2 (MINOR): Thm 7(4) says "both untouched entries", but there are three.**
- **Where:** Thm 7(4), the "(b)" clause and the last sentence of its proof. The same wording is in the `verify.py:6674` comment.
- **Math:** The queries (000), (001), (110) and the point (2,2,0) together touch the entries {000, 001, 010, 100, 110}. The untouched entries are {011, 101, 111}. Zeroing 011 and 111 still gives reply tuple (1,2,1,0) and W ≡ 6 ≡ 0, so the conclusion is unaffected.
- **Fix:** write "zeroing two of the three untouched entries {011, 101, 111}".

**F3 (MINOR): "degree-6" is not the minimal degree.**
- **Where:** Thm 7(4), the abstract, Table 1, and the M10 rows of the catalogue tables.
- **Math:** The paper's own rank audit gives 12→13 at degree ≤ 2, 19→20 at ≤ 3, and 23→23 at ≤ 4 (checked at `verify.py:6634–6654, 6687`). So a polynomial of total degree exactly 4 in (r₁..r₄) already represents the Gap-1 indicator on the 72 promise tables. Calling P "a degree-6 polynomial" next to the "degree-2 indicator 1−L²" invites the reading that degree 6 is needed.
- **Fix:** state that the minimal representing degree over these four replies is exactly 4. Describe P as one explicit degree-6 representative.

**F4 (MINOR): the "direct statevector simulation" is a closed-form amplitude evaluation.**
- **Where:** Prop. 1(3), the caption of Table 2 (`tab:crt-rademacher`), the M2 catalogue row, and the README.
- **Code:** `verify.py:2331–2348` computes the amplitudes from the closed form (4f(y) ± W_g(y))/32. It does not apply the gates (|+⟩, U_{f,g}, controlled H⁴, H) one by one. The uniform baseline 1/2 comes from the analytic identity E_g[W_g(y)²] = 16 (`:2361`), not from enumerating g. I re-derived the closed form and it is correct.
- **Fix:** reword to "exact closed-form amplitude evaluation", or implement a gate-level 32-entry simulation.

**F5 (MINOR): the Thm 19 checks are arithmetic, not direct certification.**
- **Where:** the paragraph after Thm 20 ("directly certifies Theorem 19 on literal coset occupancies at n ∈ {9,10} …") and Table 1, row 4.
- **Code:**
  - At n = 9 and 10 (`verify.py:3937–3974`), the NO-side spectrum comes from Thm 19(1)'s own eigenvalue and multiplicity formula. The YES side comes from occupancy histograms. No K matrix is built.
  - The diagonal case k = 2..50, the 33 off-diagonal cases and the 27 k = 1 cases (`:3977–4028`) only evaluate inequality (6) in closed form.
  - Part 1 is tested directly only on the small auxiliary matrices at n ≤ 6.
- **Fix:** call these "arithmetic instantiations of (6) via Part 1". Optionally build K|_A explicitly at n = 9.

**F6 (MINOR): two small inconsistencies in parameters and notation.**
- Thm 18(3) says single-run soundness holds under "reject-on-abort fair-coin sampling with ε ≤ 1/3". Part 2 restricts ε to (0, 1/6). Make these agree.
- Thm 17(3) writes "TD_{T'} ≥ (1/3)2^{−m_w}" where Cor. 3 and Lemma 1 use δ_{T'}. Use one symbol.

**F7 (MINOR): Prop. 2(2) does not say the quantum test uses two registers.**
- **Math:** The shift-averaged acceptance α²·Pr[d∉C_A ∧ d∉C_B] factorises only if there are two independent probe registers, one per oracle, each prepared as (|0ⁿ⟩+|d⟩)/√2 and both required to be antisymmetric. The text reads as one register given one query to O_A and one to O_B.
- **Fix:** state the two-register circuit explicitly.

**F8 (MINOR): the README states a block-parity bound the manuscript does not.**
- **Where:** README (Thm 17 bullets) says "O(N/√w) block-parity witness + quantum search upper bound".
- **Math:** The manuscript only states w = Θ(n), b = 2^{⌊log₂ n⌋}, giving O(N/√n). O(N/√w) for general w ≤ N is a correct extrapolation, but the paper does not state it.
- **Fix:** either align the README with the manuscript or add the general-w sentence to Thm 17.

**F9 (MINOR): the fixed-prime separation from Girish, Raz and Tal (GRT22) is only sketched.**
- **Where:** §1.3 item 3, Thm 7's scope boundary, and Rem. 2 ("a fixed-prime canonical-MLE separation follows directly from … [grt22] …").
- **Math:** The slice embedding Õ(t,z) = (1−t)x̃(z) + tỹ(z) is fine: each query costs one field element in each direction. But the full chain is not written out anywhere: which GRT communication model is used, the randomized lower-bound exponent, the log q overhead, and the 2-query XOR simulation on the BQP side.
- **Fix:** label it "Remark (sketch)" and give the parameters. Note that it does not affect any theorem.

## 4. NOTE items

- **N1 (statistic A(S)):** A(S) is defined to be 0 whenever the prefix-mass vector is uniform. That happens even for the 4 masks with r₂ = 2, where the sampling variance is positive. So "0 zero-statistic orders" and the 9/70 fraction are relative to this convention. Thm 10(1c)'s (1−2^{−K})^s bound uses K directly and is not affected. This is disclosed, but it deserves a sentence of emphasis.
- **N2 (59.25× headline):** the 59.25× factor is measured against a deliberately loose entrywise bound (79ε/2). The informative comparison is the 1.5× improvement over ½Λ_{2T} and over ½‖M_Δ‖. Lead with that.
- **N3 (Prop. 3 novelty):** Prop. 3 is the standard maximally-mixed-witness guessing argument (Marriott–Watrous; the same idea gives QMA with logarithmic witnesses = BQP). It is correct, but its novelty is modest. Say so.
- **N4 (Thm 1 lead-in):** the text says k+1 queries suffice whenever the field has "≥ k+1 interpolation points". Part 3(d) is stated only for prime fields. Leading-coefficient interpolation works with any k+1 distinct nodes in any field, so either generalise 3(d) or reword the lead-in.
- **N5 (what the executable checks actually run):**
  - M4 runs a deterministic single-suffix descent (`:3008–3024`) and exhaustive suffix averaging with a fixed threshold of 1/8. It does not run Thm 8(2)'s randomized Hoeffding algorithm with the K cap. Thm 8(2) is backed by its proof, not by execution.
  - The S₈ count of 5,184 uses the block-factorisation shortcut (`:7150–7192`), cross-checked against direct Walsh computation on only 5 permutations.
  - M8's unpromised-witness "control" (`:5070–5104`) is close to tautological.
- **N6 (values not asserted):** the purities 809/8192 and 61121/8388608 are only pinned in the digest, not asserted (`:1962–1971`). `verify.py` prints the canonical digest but never compares it (`:7493–7499`), so acceptance depends on an external pin. The 268,737 "inner evaluations" mixes unlike units. I recomputed the m = 1 purity 11/32 by hand and it matches.
- **N7 (citations not checked in this lens):** I did not verify these, and they belong to the web-research lens:
  - AW09 Thm 5.11(v)
  - Zhandry'15 Thm 4.1 (classification probability s/q)
  - the Nayak–Salzman "≤ 2 bits per Alice→Bob qubit" interactive bound
  - the locator for RS62's companion bound (it appears to be Thm 4 / eq. (3.16))
  - arXiv 2604.11952, 2609.25680 and 2511.09551
  - Goldreich 2025 (LNCS 15700)
- **N8 (wrapper claims I could not check):** the README's "79 pages", the PDF SHA-256, "0 TeX warnings" and the timings are outside this lens. The v2 DOI is correctly absent and the v1.0.0 DOI and Concept DOI are cited correctly.

## 5. What I verified (positive results)

- **Thm 1:**
  - the involution (1−2μ = t/(1−t), 2−2μ = 1/(1−t));
  - the coordinate factor identity;
  - the 2^k hypercube expansion;
  - the forward-difference argument, which needs char > k+1;
  - the coefficient [tᵏ]P = (−1)ᵏ Π_J(2−2r_j)⁻¹ S_g(r);
  - the Wilson-sign specialisation.

  The code's Lagrange signs and shifts (`:653–704`) match.
- **Thm 2:**
  - 4 | Z from N − 2Na₀ − 2Nb₀ + 4aᵀHb;
  - B_n ≤ 2^{3n/2}, with equality for bent functions at even n;
  - the "iff" balanced-decoding criterion;
  - 4ℤ-aware injectivity (|z₁−z₂| ≤ 2B < 4q);
  - the decoding Z₀ = 4·lift(4⁻¹C₀) is exact whenever |Z| ≤ U < 2q;
  - s_ideal = 1−(1−2/(q−1))ⁿ;
  - q > 2n+1 guarantees s_ideal ≤ 3/4;
  - the coupling argument;
  - the example values 5/9 and 91/216.
- **Thm 3:**
  - the parity-aware decoder;
  - the Chebyshev bound with T = ⌈12/Δ²⌉;
  - the signed and magnitude decision rules;
  - the RS62 arithmetic (0.6411·34 > 1.71);
  - the r ≤ s argument;
  - the CRT table, which I spot-checked by hand at n = 20, 40, 80 and 120;
  - the clip and quantise bias constants (√3 + 1)/8 < 0.342.
- **Cor. 1:** both cases, including the (d+1)(n+1)^d and 2^d(n+1)^d branches.
- **Thm 4:**
  - the embedding constant C(r) = 2Π(2−2r_j);
  - |⟨ψ_α'|ψ_α⟩|² = 4^{−wt₃(Hδ)};
  - Pr[δ] = 2^{−M−wt δ};
  - Tr ρ² ≤ (3/4)^M;
  - Re⟨Φ_ideal|Φ_actual⟩ ≥ 1−3ε/2;
  - √(3ε) < 1/18;
  - the Audenaert–Fannes step giving 13/45 M − 2;
  - the 162Q accounting;
  - m ≥ 4 is needed for positivity;
  - the m ≤ 3 sign-flip argument;
  - the q > 2^N packing control;
  - the ρ₃ entry formula used in the code.
- **Prop. 1:** Φ = 1 via W_g = 4f; the 1001/4096 and 3095/4096 counts; acceptance (1+Φ)/2.
- **Thm 5:**
  - the numbers in the blindness constructions (8 mod q, 47/128, 191/1024, 767/8192, −11/16);
  - the sub-grid union bound;
  - the degree bound max{d, n+k−d−1} = d;
  - the KL bound of 19/36 and the final constant 23/96;
  - by hand, the (3,20) entry, ⌈24.2⌉ = 25.
- **Thm 6:**
  - Step A gives |I*| ≥ R(k−1);
  - the specialisation y_k = −v⁻¹ kills an entire value class;
  - the recurrence;
  - the piecewise bound, including that the unguarded branch fails for n ≤ q−3;
  - the moment-generating-function domination (a + a⁻¹)/2 = 1 + 1/(2(q−1)(q−2)) < q/(q−1).
- **Thm 7:**
  - Olson's minimal zero-sum construction and the character orthogonality step in F_q;
  - the coefficient values (3 and 2 at (7,5));
  - the kernel argument for adaptive trees on field-valued tables;
  - the forcing argument for P;
  - L ≡ W + 2f(111);
  - the adaptive-tree search code (`:6454–6488`), which is a correct exact search;
  - the 842 count (256+256+144+186).
- **Thms 8–11:**
  - the Partial-Parseval identity;
  - the node cap K is never triggered on the good event;
  - the omitted-mass bound Δ/(4√2);
  - the subspace slice computation and X(y) moments;
  - the MM spectrum, relative variance 2^r − 1, and the reversed-order control;
  - A(P) = 2^K − 1;
  - the conditioning argument with Pr(C) ≥ 1/(4r+1);
  - the (3,5,5,5) witness;
  - the 4-fold identity E[Y₄²] = N.
- **Thms 12–17 and Cors. 2–3:**
  - the sign of the dual shift;
  - |S₁| distinctness and the |S₁| count;
  - the induction for the expansion and the Parseval normalisation;
  - the hyperplane characteristic functions;
  - the two-branch sharpness construction;
  - the lifted trace identity with the transpose, and the shifted-POVM bound ab/(a+b);
  - the full-group spectrum, interlacing, and the coset blocks ε(J−I);
  - that ε(1−1/s) is attained;
  - the Gram kernel and 1 + 9M²;
  - the 7/24 value and the dual-certificate logic (`:5211–5334`, which I checked is sound);
  - the asymptotic zero-TD construction;
  - the parity Fourier product and |sin| ≤ cos(π/2q);
  - the R = 151 arithmetic and the ln 2 series;
  - Counterexample A's Markov and lifting step;
  - the polynomial-method bound 2T' ≥ N.
- **Thms 18–22, Props. 2–3 and Lemmas 1–3:**
  - the trace identity and 1−2φ = (1−2u)(1−2v);
  - the forbidden-value count;
  - the Fermat-prime sampler fix;
  - k = O(n/(c−s));
  - the subspace spectrum 2^{t−(n−d_W)} with multiplicity 2^{d_U−t};
  - M(2^k−2) > 8^k − 8;
  - the Dual-Rail difference of squares and the extra 2n-bit term;
  - the coset product-character formula, midpoint blindness, and the 1/400 gap;
  - the autocorrelation argument and the (1,1)-circuit factorisation;
  - |B₄| = 280 via Arf invariant 0 (which also gives GL(4,F₂) transitivity);
  - the characteristic-polynomial traces of 18;
  - transvection intertwining;
  - Lemma 1's Hoeffding count R and the counterexamples;
  - Lemma 2's posterior factorisation under coordinated provers;
  - the 31/256 deviation and the Bin(27, 11/24) tail;
  - the bisection invariant under adversarial answers inside the gap;
  - the PromiseQCMA ⊆ PromiseMA margins (119/192 and 73/192);
  - 42 edges and 21 strongly connected components in the class graph.
- **Assertion count:** I counted every `check()` call by module: 40/37/36/45/28/16/47/21/16/22/20/15/12, total **355**. By category: 40 primitive self-audit / 290 theorem witness / 25 structural probe. Both match the paper.
- **Wrapper files:** the theorem numbering, open-problem lists, scope statements and DOI handling in `README.md`, `CITATION.cff`, `.zenodo.json` and `lean-certification-plan.md` agree with the manuscript, apart from F1 and F8. "T < ⌈R/2⌉" in the README is equivalent to the manuscript's 2T < R.

## 6. Scope, methods and limitations

- **What I did:** a read-only audit. I read the whole manuscript and all four wrapper files from the packet. I read all 7,534 lines of the frozen `verify.py` with the Read tool.
- **What I did not do:**
  - I did not execute `verify.py`, so the digest, the inner-evaluation count, the timings and the Python-version invariance are unconfirmed.
  - I did not compute any SHA-256 hashes.
  - I did not build the PDF.
  - I did no web or literature research.
  - I made no edits, no git writes and no external calls, and I delegated nothing.
- **Hand checks:** independent checks were limited to symbolic re-derivation and selected hand arithmetic: Bin(20) tails, CRT bit-sums, the ρ₃ purity at m = 1, the sizes of B₄ and S_k^{ML}, and the 4/4/4/4 mask logic.
- **Standing caveats:** this is informal AI-assisted mathematics with `formal_coverage = 0`, and nothing here changes the status of ordinary BPP vs BQP, which remains open.
