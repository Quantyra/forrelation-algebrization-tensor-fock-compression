I'll start with targeted citation searches only, then check what those papers actually prove against the manuscript's attributions.

**Verdict: `GO-WITH-NOTES`**

**BLOCKER: 0 | MAJOR: 0 | MINOR: 2**

Ordinary total-language BPP versus BQP is stated as open in `manuscript.tex` (abstract and §1.3), `README.md`, `CITATION.cff`, and `lean-certification-plan.md`. The same places say `formal_coverage = 0`, AI-assisted, not Lean-checked, and not externally peer-reviewed. The superseded v1.0.0 DOI `10.5281/zenodo.25490585` (Concept DOI `10.5281/zenodo.25490584`) is the only Zenodo DOI claimed; a fresh v2.0.0 version DOI is marked pending. I found no confirmed false attribution of the 2025–2026 anchor theorems.

## Findings

1. **MINOR.** Aaronson–Wigderson “algebrizing separation” is the wrong quantifier for Theorem 5.11(v).  
   Locations: abstract; §1.3 item 3; Table 1 caption; the scope paragraphs after Theorems 7 and 11; `README.md`; `CITATION.cff`; `lean-certification-plan.md`.  
   What the citation actually is: in the standard numbering (Toronto lecture notes quoting the paper, aligned with Theorems 5.1 and 5.6 in `https://www.scottaaronson.com/papers/alg.pdf`), Theorem 5.11 says there exist oracles \(A,\widetilde{A}\) such that (i) \(\mathsf{NP}^A\not\subseteq\mathsf{BPP}^{\widetilde{A}}\), (ii) \(\mathsf{coNP}^A\not\subseteq\mathsf{MA}^{\widetilde{A}}\), (iii) \(\mathsf{P}^{\mathsf{NP}^A}\not\subseteq\mathsf{PP}^{\widetilde{A}}\), (iv) \(\mathsf{NP}^A\not\subseteq\mathsf{BQP}^{\widetilde{A}}\), **(v) \(\mathsf{BQP}^A\not\subseteq\mathsf{BPP}^{\widetilde{A}}\)**, (vi) \(\mathsf{QMA}^A\not\subseteq\mathsf{MA}^{\widetilde{A}}\). Aaronson–Wigderson’s own definition is different: an inclusion \(\mathcal{C}\subseteq\mathcal{D}\) algebrizes only if \(\mathcal{C}^A\subseteq\mathcal{D}^{\widetilde{A}}\) for every \(A,\widetilde{A}\), and a separation \(\mathcal{C}\not\subseteq\mathcal{D}\) algebrizes only if \(\mathcal{C}^{\widetilde{A}}\not\subseteq\mathcal{D}^A\) for every \(A,\widetilde{A}\). Part (v) is the existential witness that \(\mathsf{BQP}\subseteq\mathsf{BPP}\) does **not** algebrize. It is not a universal canonical-multilinear lower bound, and the extension sits on the BPP side.  
   The displayed formula \(\mathsf{BQP}^O\not\subseteq\mathsf{BPP}^{\widetilde{O}}\) matches part (v). Calling that fact the already-settled “general algebrizing separation,” in the abstract and in every front-matter file, overstates the quantifiers. The paper does correctly leave directly supplied fixed-prime 2-fold Gap-Forrelation open.  
   Fix: replace that phrase with “Theorem 5.11(v): there exist an oracle \(A\) and a multilinear extension \(\widetilde{A}\) with \(\mathsf{BQP}^A\not\subseteq\mathsf{BPP}^{\widetilde{A}}\), so any proof of \(\mathsf{BQP}\subseteq\mathsf{BPP}\) is non-algebrizing.”

2. **MINOR.** Girish–Raz–Tal does not itself state a fixed-prime canonical-MLE oracle separation.  
   Locations: §1.3 item 3; the paragraph after Theorem 7; bibliography item `grt22`.  
   The bibliography entry is accurate: Uma Girish, Ran Raz, and Avishay Tal, *Quantum versus randomized communication complexity, with efficient players*, Comput. Complexity **31** (2022), Article 17; arXiv:1911.02218; ITCS 2021. What that paper proves is a partial XOR-lift of Forrelation: quantum simultaneous messages with entanglement and \(\mathrm{polylog}(N)\) communication, against classical randomized communication \(\widetilde{\Omega}(N^{1/4})\), for a gap of order \(1/\log N\).  
   The slice encoding \(O(0,i)=x_i\), \(O(1,i)=y_i\), hence \(\widetilde{O}(t,z)=(1-t)\widetilde{x}(z)+t\widetilde{y}(z)\), is the right shape for an Aaronson–Wigderson communication-to-algebraic-query transfer, and a fixed prime costs \(O(1)\) bits per field element. It is still a sketch: public-coin bit cost, the vanishing promise gap, entanglement in the quantum protocol, and passage from a partial function to a relativized language are not proved as a numbered theorem. “Follows directly” is too strong.  
   Fix: label it a corollary sketch, state one \(\mathbb{F}_q\)-element each way, and say the resulting separation is for that XOR-lifted partial function, not for directly supplied constant-gap Gap-Forrelation.

3. **NOTE.** Rosser–Schoenfeld internal label.  
   `manuscript.tex` around the Chebyshev argument in Theorem 3 (the \(\theta\) paragraph beginning “By Rosser and Schoenfeld, Theorem 9”) attributes \(\theta(x)<1.01624\,x\) for \(x>0\) to Theorem 9, and \(\theta(x)>x(1-1/\ln x)\) for \(x\ge 41\) to a companion bound in the same paper. Illinois J. Math. **6** (1962), 64–94, is the right paper, and \(1+1.624\times 10^{-2}\) is the constant secondary sources attach to Rosser–Schoenfeld 1962. Snippets did not show the words “Theorem 9” on that inequality. A thesis that quotes the same constant cites other bounds in that paper as Theorems 19 and 24. That does not contradict Theorem 9. I am not upgrading a missing locator.  
   Fix: if a primary copy is checked later, cite the printed theorem number next to the inequality actually used.

4. **NOTE.** Zhandry’s Theorem 4.1 is the right statistic, and the noisy-parity formula is not his.  
   arXiv:1812.09428 states “Theorem 7.1 (Zhandry, Theorem 4.1)”: the optimal success probability of a \(t\)-query algorithm for abelian coset identification is governed by the largest set of characters in \(V^{\otimes t}\) with the same restriction to the subgroup. That matches “largest-coset-intersection.” The manuscript’s \(\epsilon(1-1/s)\) advantage is explicitly an independent spectral argument (`manuscript.tex`, harmonic-mean discussion and the related-work paragraph). No misattribution on the snippets seen. arXiv:1510.08352 (October 2015) is the right paper; I did not open the PDF.

5. **NOTE.** Parallel repetition is close to a 2026 published confirmation of Goldreich’s conjecture.  
   Goldreich, *On parallel repetition of interactive proof systems* (7 February 2025; the bibliography’s Springer 2025 / 1999-appendix pointer matches the note I found) treats conjunction and reduces majority to it, and leaves a conjecture that independent play is optimal for monotone aggregation. A CIC paper (Weizmann; Conrad-Frenkiel and coauthors) proves that conjecture for every monotone Boolean rule, including asynchronous repetition. Lemma 2’s real-valued coordinatewise-monotone payoffs \(f:\{0,1\}^R\to[0,1]\) may be strictly broader. The writeup should cite that Boolean case or say how the real-valued statement differs. I did not treat overlap of the Boolean case as a confirmed plagiarism of the lemma.

6. **NOTE.** `dgmt22` does not own the Boolean-Parity point-query bound.  
   Dall’Agnol, Gur, Roy Moulik, and Thaler, *Quantum proofs of proximity*, Quantum **6** (2022), 834, arXiv:2105.03697, is the right paper. The \(\Omega(N/(w+1))\) bound is proved in the manuscript from Marriott–Watrous in-place amplification plus the fact that a degree-\(<N\) multilinear polynomial has the same expectation on even- and odd-parity Boolean strings (Theorem on Boolean Parity, proof paragraph). The table’s “cf. dgmt22” should stay a comparison, not a source attribution.

7. **NOTE.** Counts and constructions I did not find as prior theorems.  
   No snippet certified or contradicted the 280 normalized \((16,6,2)\) supports, the \(78{,}400=280^2\) ordered-pair split \(2800+42000+33600\), the eigenvalues \(8\), \(6\), \(3+\sqrt{5}\), or the \(10!=3{,}628{,}800\) subset-DP. Rothaus, J. Combin. Theory Ser. A **20** (1976), 300–305, is the right bent-function citation and does not state those counts. Olson, J. Number Theory **1** (1969), 8–10, is the right citation for the Davenport constant of a \(p\)-group; the bound \(R_q(d(q-2)+1)\le(q-1)^d+1\) is this paper’s application. Absence of search hits is not a novelty certificate.

## What the anchor citations actually prove

Checked against abstracts and, where noted, a theorem extract. These match the manuscript.

| Key | Source found | What it proves | Manuscript use |
|---|---|---|---|
| `bhnst26` | Bouland, Andrew Huang, Natarajan, Shalit, Tal, arXiv:2609.25680, 22 Sep 2026 | An oracle with \(\mathsf{BQP}^O\not\subseteq\mathsf{IP}^O\) via Forrelation, by approximating Avg-Max circuits by smooth convex functions | Matched. With `antv26`, this is an oracle separation of IP and MIP. Efficient-prover \(\mathsf{dIP}\) is then also non-relativizing, since \(\mathsf{dIP}^O\subseteq\mathsf{IP}^O\). |
| `antv26` | Aaronson, Natarajan, Tal, Villanyi, arXiv:2604.11952, v2, 5 Oct 2026 | \(\mathsf{BQP}^O\subseteq\mathsf{MIP}^O\) for every classical oracle, by a polynomial-query PCP of an exponential proof | Matched. Provers are not claimed to be in BQP. The v2 abstract still says “whether \(\mathsf{BQP}\subseteq\mathsf{IP}\) relativizes remains open,” which is stale after `bhnst26`. The manuscript does not copy that sentence. |
| `bhnz25` | Bostanci, Haferkamp, Nirkhe, Zhandry, arXiv:2511.09551, Nov 2025 (v2, 17 Jan 2026) | A classical oracle with \(\mathsf{QMA}^O\neq\mathsf{QCMA}^O\) by Spectral Forrelation and a bosonic compressed oracle | Matched, including the split from Aaronson–Kuperberg’s quantum oracle. |
| `ak07` | Aaronson and Kuperberg, Theory Comput. **3** (2007), 129–157; arXiv:quant-ph/0604056 | Quantum-oracle \(\mathsf{QMA}\neq\mathsf{QCMA}\); query bound \(\Omega(\sqrt{2^n/(m+1)})\) for a marked state | Matched. Not cited as a classical-oracle separation. |
| `aw09` | Aaronson and Wigderson, ACM Trans. Comput. Theory **1** (2009), no. 1, Article 2 | Algebrization barrier. See Finding 1 for 5.11(v). | Formula matched; the adjective “algebrizing” is the defect. |
| `grt22` | See Finding 2 | XOR-lifted Forrelation communication | Sketch, not a theorem of that paper. |
| `zhandry15` / `zhandry19` | arXiv:1510.08352; CRYPTO 2019, LNCS 11693, 239–268 | Group-structured oracle classification; compressed oracle | Theorem 4.1 pointer is supported by arXiv:1812.09428. Compressed-oracle citation matches. |
| `mw05` | Marriott and Watrous, Comput. Complexity **14** (2005), 122–152; arXiv:cs/0506068 | In-place QMA amplification without lengthening the witness; public-coin quantum Arthur–Merlin | The in-place use is right. Abbreviating \(\mathsf{AM}_{\mathrm{cl}}^{\mathrm{final}}[2,\mathsf{BQP}]\) as \(\mathsf{QCAM}\) and separating it from Marriott–Watrous \(\mathsf{QAM}\) is explicit and correct. |
| `adleman78` | Adleman, FOCS 1978, 75–83, *Two theorems on random polynomial time* | \(\mathsf{BPP}/\mathrm{poly}=\mathsf{P}/\mathrm{poly}\) | Right sole citation for that equality. |
| `aa15`, `rt22`, `mahadev18` | SICOMP **47** (2018) from STOC 2015; J. ACM **69** (2022) from STOC 2019; FOCS 2018, journal SICOMP 2022, arXiv:1804.01082 | Forrelation; \(\mathsf{BQP}\not\subseteq\mathsf{PH}\) oracle; LWE computational delegation | Matched, including that Mahadev is not unconditional \(\mathsf{dIP}\). |
| `rothaus76`, `olson69`, `rs62` | JCTA 1976; J. Number Theory 1969; Illinois J. Math. 1962 | Bent functions; Davenport constant; explicit \(\theta\) bounds | Papers are right. Theorem 9’s number is unverified (Finding 3). |

The large-field canonical-MLE collapse of 2-fold Gap-Forrelation is correctly scoped as canonical multilinear access only. It does not contradict Theorem 5.11(v), which is a different language, and it does not contradict Bouland–Huang–Natarajan–Shalit–Tal, which is about plain oracles and IP, not \(\mathsf{BPP}^{\widetilde{O}}\).

## Adversarial scope checks that held

- \((q/(q-1))^n>e^{n/q}\) is true because \(\log(q/(q-1))>-\log(1-1/q)>1/q\). The residual window \(\Omega(n/\log n)\le q=o(n)\) is exactly where \(e^{n/q}\) stops being superpolynomial while the block-product upper bound still needs \(q=\Omega(n)\). That window is left open.
- \(280^2=78400\) and \(2800+42000+33600=78400\). The two leak fractions \(27/784\) and \(1/28\) are written as two quantities; \(1/28=28/784\), so they are not the same rational.
- Boolean Parity is hard for point-query \(\mathsf{QMA}\) with \(T(w+1)=o(N)\) by the degree argument above, and easy for large-field canonical MLE in Counterexample A (\(q=\Theta(2^{n/2}/n)\)). Both sides are stated. This is not an algebrizing \(\mathsf{QMA}^O\not\subseteq\mathsf{QCMA}^{\widetilde{O}}\) claim. Proposition 3 says uniform witness-free discrepancy cannot give that full polynomial-witness separation once Marriott–Watrous amplification fits. That limitation is stated, not smuggled in as a separation.
- Canonical MLE versus an arbitrary higher-degree extension \(G\) is stated in Definition 3, the abstract, and the front matter. The collapses are not claimed for the full Aaronson–Wigderson quantifier.

## Verification scope

Searches actually run (snippets only; no URL fetch, no shell, no `verify.py`, no PDF rebuild, no subagents):

- Bouland–Huang–Natarajan–Shalit–Tal, arXiv:2609.25680
- Aaronson–Natarajan–Tal–Villanyi, arXiv:2604.11952
- Bostanci–Haferkamp–Nirkhe–Zhandry, arXiv:2511.09551
- Aaronson–Wigderson Theorem 5.11, including `scottaaronson.com/papers/alg.pdf` and the Toronto extract of parts (i)–(vi)
- Girish–Raz–Tal, arXiv:1911.02218 and Comput. Complexity 2022, Article 17
- Zhandry arXiv:1510.08352 and the Theorem 4.1 extract in arXiv:1812.09428
- Olson 1969 and the Davenport constant
- Rosser–Schoenfeld 1962, the constant 1.01624, and “Theorem 9”
- Aaronson–Kuperberg 2007
- Rothaus 1976 and \((16,6,2)\)
- Goldreich 2025 parallel repetition and the later monotone-rule confirmation
- Marriott–Watrous 2005
- Boolean parity versus QMA point queries (this led to the polynomial-method literature, not a contradiction of the manuscript’s own proof)

Local reading: bibliography; abstract; §1 epistemic list; Theorem 3’s \(\theta\) paragraph; the Boolean-Parity proof paragraph; `README.md`; `CITATION.cff`; the opening of `.zenodo.json`; `lean-certification-plan.md`. I did not re-derive every identity in the 22 theorems, and I did not run the 355 assertions. Arithmetic and decision-tree claims (842 incidences, \(10!\) DP, operator-norm factors \(59.25\times\)) are outside this lens except where a citation or a quantifier was at stake.

Limitation: search snippets sample arXiv HTML and secondary quotations. They can miss an internal theorem number. Where a label was not contradicted, it is a NOTE above, not a MAJOR.
