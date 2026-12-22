#!/usr/bin/env python3
"""Exact Zero-Float Verifier for:
Exact Algebrization Boundaries of Gap-Forrelation and Bosonic Tensor-Fock
Rank Compression for Adaptive Quantum Queries (Version 2.0.0).

Pure Python 3 standard-library verifier running 100% in exact int and Fraction
arithmetic (with exact finite-field F_q, extension-field F_9 = F_3[i]/(i^2+1),
prime cyclotomic ring Z[zeta_q] = Z[X]/(1 + X + ... + X^{q-1}), cyclotomic
field Q(zeta_3), rational LDL^T, Faddeev-LeVerrier, Walsh-Hadamard, and CRT
primitives). Zero external packages, zero float or complex literals or calls,
zero ast.Div (/), zero ast.Pow (**) or pow(), and zero bare assert statements.
Module M0 performs a source-specific AST and recursive dis bytecode self-audit
across optimize=0 and optimize=1 alongside synthetic positive controls and
algebraic core controls.

Module Map (mirroring manuscript Sections 2--5):
  - M0: Source AST + recursive bytecode self-audit & exact algebraic primitives
  - M1: Exact Mobius-Walsh collapse, k-pole interpolation, balanced vs. 4Z-aware
        lifting, Bertrand-compatible primes, & n-round 2-query IP^{O~} sumcheck
  - M2: Party-symmetric exact-sumcheck prover query wall, 1-query truth-table
        packing control, large-field BPP^{O~} collapse, Rademacher BPP^cc,
        3-fold single-coordinate variance, & finite Avg-Max / L_4 audit
  - M3: Linear-prime CRT collapse, leading-coefficient q >= k + 1 interpolation,
        block-product upper bound (q = Omega(n)), F_9 extension rescue,
        single-prime mod-q blindness, & symmetric-pair Razborov-Smolensky bound
  - M4: 3-fold Partial-Parseval subtree-mass collapse (spiked, sparse, flat,
        pure-subspace X(y)), Maiorana-McFarland fixed-prefix obstruction,
        degree-3 3-fold sumcheck, & universal 4-fold second-moment identity
  - M5: Bosonic Tensor-Fock rank compression (Z[zeta_q] dual shift, point-Fock
        jump 0 -> 2^n, rank-ball hierarchy incl. |S_4^ML| = 6559 at (3, 3),
        adaptive quantum exact zero trace distance, & T = ceil(R/2) sharpness)
  - M6: Spectral Forrelation exact degree-3 kn-round 2k-query IP^{O~} sumcheck,
        exact rational moment selection, general-n (n >= 2k + 5) Schatten-2k
        inversion, fixed zero-prefix Dual-Rail prover wall, & deg-<=2 blindness
  - M7: Coset product-character formula, midpoint blindness universe, 14/14
        classical Boolean vs. non-Boolean TVDs, coherent 2-quantum-point-query
        counterexamples, non-affine witness, & 2-witness QCMA counterexample /
        amplified-witness contradiction witnesses
  - M8: 27-class SCC-condensation inclusion graph, unpromised-witness
        substitution control, amplified Hoeffding threshold-bisection estimator,
        R_par = 27 parallel repetition, & coordinated 3-copy private-coin DP
  - M9: Harmonic-mean eigenvalue & operator-norm Tensor-Fock compression
        (Q(zeta_3) Pauli-Y transpose audit, coset-block tightening, rank-11
        sparse & 18x18 bipartite dense controls, disjoint-support QCMA), plus
        Boolean-prior {0,1}^N Gram kernel, dual-certified character-span dims,
        disjoint (Y_24, N_24) zero-TD pair, & Boolean Parity amplified-QCMA LB
  - M10: 6-line Pigeonhole-Projection recurrence & piecewise/universal bounds
         collapsing the sublinear-prime linear-query frontier to Omega(n/log n)
         <= q = o(n), Davenport minimal-zero-sum upper bounds, & exhaustive
         deterministic nonlinear/adaptive single-prime dichotomy at q = 3
  - M11: Non-affine (16, 6, 2) Hadamard difference-set (bent) Spectral
         Forrelation (universal reversible (1, 1)-quantum-point zero TD,
         GL(4, F_2) transitivity + Hadamard intertwining across all 78,400
         pairs on 6-dim compression, & Isotropic-2-Plane non-Boolean leakage)
  - M12: Exponential failure of coordinate-order randomization on block-product
         Maiorana-McFarland (4/4/4/4 contingency table, S_8 exact 9/70, sharper
         (1/2)^r tails, r=4 boundary witness) & finite 0/n! easy-order single
         functions including exhaustive 10! = 3,628,800 subset-DP at n = 10

Epistemic Scope:
  - formal_coverage = 0 (informal AI-assisted mathematical preprint backed by
    exact zero-float finite executable assertions; no Lean/Coq kernel proof).
  - Ordinary total-language BPP vs. BQP remains strictly open.
  - Unconditional BQP <= dIP remains strictly open.
  - General algebrizing separation BQP^O not<= BPP^{O~} (with multilinear
    extensions) is ALREADY ESTABLISHED by Aaronson-Wigderson (2009, Thm 5.11(v);
    cf. Girish-Raz-Tal 2022 for fixed-prime lifted communication inputs).
  - Narrower problem-specific questions that remain open: the residual
    linear-rank prime window Omega(n/log n) <= q = o(n); the bounded-error
    adaptive canonical-MLE query complexity of directly supplied 2-fold
    Gap-Forrelation over a fixed odd prime; the exact minimum worst-case
    randomized adaptive query depths at n = q = 3 (with error <= 1/3) for the
    four Walsh targets in Theorem 7(3); and adaptive canonical-MLE query
    complexity of directly supplied 3-fold Forrelation over large fields.
  - Unconditional algebrizing QMA^O not<= QCMA^{O~} remains strictly open.
"""

import ast
import dis
import itertools
import sys
import types
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from os.path import abspath
from time import monotonic_ns


PREPRINT_METADATA = {
    "title": (
        "Exact Algebrization Boundaries of Gap-Forrelation and Bosonic "
        "Tensor-Fock Rank Compression for Adaptive Quantum Queries"
    ),
    "version": "2.0.0",
    "formal_coverage": 0,
    "ordinary_bpp_vs_bqp": "STRICTLY_OPEN",
    "unconditional_bqp_in_dip": "STRICTLY_OPEN",
    "linear_prime_residual_window": "Omega(n/log n) <= q = o(n) STRICTLY_OPEN",
    "direct_2fold_forrelation_fixed_prime_adaptive_mle": "OPEN (general BQP^O not<= BPP^{O~} proved in AW09 Thm 5.11(v))",
    "direct_3fold_forrelation_large_field_adaptive_mle": "OPEN (general BQP^O not<= BPP^{O~} proved in AW09 Thm 5.11(v))",
    "algebrizing_qma_vs_qcma_status": "STRICTLY_OPEN",
}

ALLOWED_PLAIN_IMPORTS = frozenset((
    "ast",
    "dis",
    "fractions",
    "hashlib",
    "itertools",
    "os.path",
    "sys",
    "time",
    "types",
))

ALLOWED_FROM_IMPORTS = ALLOWED_PLAIN_IMPORTS | frozenset(("math",))

ALLOWED_MATH_NAMES = frozenset(("gcd", "isqrt"))

FORBIDDEN_CALL_NAMES = frozenset((
    "float",
    "complex",
    "pow",
    "eval",
    "exec",
    "__import__",
))

# ---------------------------------------------------------------------------
# Fail-Closed Check & Categorized Accounting (ZERO bare assert)
# ---------------------------------------------------------------------------

VALID_CATEGORIES = frozenset((
    "primitive_self_audit",
    "theorem_witness",
    "structural_probe",
))

_CHECK_COUNT = 0
_CURRENT_SECTION = "INIT"
_SECTION_COUNTS = {"INIT": 0}
_CATEGORY_COUNTS = {
    "primitive_self_audit": 0,
    "theorem_witness": 0,
    "structural_probe": 0,
}
_INNER_WITNESS_EVALS = 0


def set_section(name):
    global _CURRENT_SECTION
    _CURRENT_SECTION = name
    if name not in _SECTION_COUNTS:
        _SECTION_COUNTS[name] = 0


def record_inner_witness(count=1):
    """Record completed iteration counts of substantive fail-closed inner verification loops."""
    global _INNER_WITNESS_EVALS
    _INNER_WITNESS_EVALS += count


def check(cond, label, category="theorem_witness"):
    global _CHECK_COUNT
    if category not in VALID_CATEGORIES:
        raise RuntimeError("INVALID_CHECK_CATEGORY: " + str(category))
    if type(cond) is not bool:
        raise RuntimeError(
            "CHECK_NON_BOOL [" + _CURRENT_SECTION + "::" + label
            + "]: got " + type(cond).__name__
        )
    if not cond:
        raise RuntimeError(
            "CHECK_FAILED [" + _CURRENT_SECTION + "::" + label + "]"
        )
    _CHECK_COUNT += 1
    _SECTION_COUNTS[_CURRENT_SECTION] = _SECTION_COUNTS.get(_CURRENT_SECTION, 0) + 1
    _CATEGORY_COUNTS[category] += 1


def _bootstrap_fail_closed_guard():
    """Verify check(False, ...) raises RuntimeError even under python -O."""
    raised = False
    saved_count = _CHECK_COUNT
    saved_cat = _CATEGORY_COUNTS["primitive_self_audit"]
    try:
        check(False, "bootstrap_sentinel", category="primitive_self_audit")
    except RuntimeError:
        raised = True
    if not raised or _CHECK_COUNT != saved_count or _CATEGORY_COUNTS["primitive_self_audit"] != saved_cat:
        raise RuntimeError("BOOTSTRAP_GUARD_FAILURE: check() did not fail closed")


# ---------------------------------------------------------------------------
# Exact Zero-Float, Zero-Div, Zero-Pow Arithmetic Primitives
# ---------------------------------------------------------------------------

F0 = Fraction(0, 1)
F1 = Fraction(1, 1)
FM1 = Fraction(-1, 1)
FHALF = Fraction(1, 2)


def fdiv(a, b):
    """Exact rational division a / b without ast.Div."""
    fa = a if type(a) is Fraction else Fraction(a, 1)
    fb = b if type(b) is Fraction else Fraction(b, 1)
    if fb.numerator == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def frac_to_exact_int(fr):
    """Fail-closed exact integer extraction from a Fraction (requires denominator == 1)."""
    if type(fr) is not Fraction or fr.denominator != 1:
        raise RuntimeError("NON_INTEGER_FRACTION_CONVERSION")
    return fr.numerator


def int_pow(base, exp):
    """Exact integer power base^exp (exp >= 0) without ast.Pow or pow()."""
    if exp < 0:
        raise ValueError("int_pow requires exp >= 0")
    res = 1
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * cur
        e >>= 1
        if e > 0:
            cur = cur * cur
    return res


def fpow(x, exp):
    """Exact integer power of a Fraction without ast.Pow, ast.Div, or pow()."""
    fx = x if type(x) is Fraction else Fraction(x, 1)
    if exp == 0:
        return F1
    if exp < 0:
        if fx.numerator == 0:
            raise ZeroDivisionError("negative power of zero")
        fx = Fraction(fx.denominator, fx.numerator)
        exp = -exp
    return Fraction(int_pow(fx.numerator, exp), int_pow(fx.denominator, exp))


def mod_pow(base, exp, mod):
    """Exact modular exponentiation base^exp mod mod without pow() or **."""
    if mod <= 0 or exp < 0:
        raise ValueError("mod_pow requires mod > 0 and exp >= 0")
    res = 1 % mod
    cur = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * cur) % mod
        e >>= 1
        if e > 0:
            cur = (cur * cur) % mod
    return res


def mod_inv(a, mod):
    """Exact modular inverse a^{-1} mod mod via extended Euclidean algorithm."""
    a_mod = a % mod
    if a_mod == 0:
        raise ZeroDivisionError("mod_inv of zero modulo " + str(mod))
    t, new_t = 0, 1
    r, new_r = mod, a_mod
    while new_r != 0:
        quot = r // new_r
        t, new_t = new_t, t - quot * new_t
        r, new_r = new_r, r - quot * new_r
    if r != 1:
        raise ValueError("mod_inv does not exist: gcd != 1")
    return t % mod


def is_prime_int(n):
    """Exact deterministic primality test."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if (n & 1) == 0 or (n % 3) == 0:
        return False
    d = 5
    lim = isqrt(n)
    while d <= lim:
        if (n % d) == 0 or (n % (d + 2)) == 0:
            return False
        d += 6
    return True


def binom_int(n, k):
    """Exact binomial coefficient C(n, k) in pure integer arithmetic."""
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = (res * (n - k + i)) // i
    return res


def balanced_lift(val, mod):
    """Unique signed balanced residue in [-(mod-1)//2, (mod-1)//2] for odd mod."""
    v = val % mod
    half = (mod - 1) >> 1
    if v > half:
        return v - mod
    return v


def parity_aware_even_lift(val, mod):
    """Unique even integer lift in 2Z cap [-mod+1, mod-1] for odd mod."""
    if (mod & 1) == 0:
        raise ValueError("parity_aware_even_lift requires odd modulus")
    r = val % mod
    if (r & 1) == 0:
        return r
    return r - mod


def crt_combine(residues, moduli):
    """Exact Chinese Remainder Theorem reconstruction returning (x_mod_M, M)."""
    if len(residues) != len(moduli) or not moduli:
        raise ValueError("CRT input length mismatch")
    M = 1
    for m in moduli:
        if gcd(M, m) != 1:
            raise ValueError("CRT moduli not pairwise coprime")
        M *= m
    acc = 0
    for r_i, m_i in zip(residues, moduli):
        M_i = M // m_i
        inv_i = mod_inv(M_i % m_i, m_i)
        acc = (acc + (r_i % m_i) * M_i * inv_i) % M
    return (acc, M)


def mult_order_mod(a, q):
    """Exact multiplicative order of a mod prime q."""
    if gcd(a, q) != 1:
        raise ValueError("mult_order_mod requires gcd == 1")
    cur = a % q
    k = 1
    while cur != 1:
        cur = (cur * a) % q
        k += 1
        if k > q:
            raise RuntimeError("MULT_ORDER_EXCEEDED_Q")
    return k


def fmt_ms(elapsed_ns):
    """Exact millisecond formatting from integer nanoseconds."""
    whole_ms = elapsed_ns // 1_000_000
    frac_us = (elapsed_ns % 1_000_000) // 1_000
    return f"{whole_ms}.{frac_us:03d} ms"


def popcount(x):
    """Exact integer Hamming weight (bit_count)."""
    return x.bit_count()


def bit_parity(x):
    """Exact popcount mod 2."""
    return x.bit_count() & 1


def walsh_hadamard_int(vec):
    """Exact integer Walsh-Hadamard transform W_v(x) = sum_y (-1)^{x.y} v(y)."""
    out = list(vec)
    size = len(out)
    step = 1
    while step < size:
        stride = step << 1
        for start in range(0, size, stride):
            for idx in range(start, start + step):
                u = out[idx]
                v = out[idx + step]
                out[idx] = u + v
                out[idx + step] = u - v
        step = stride
    return out


def ldl_check_psd_or_spd(mat, strict_spd=True):
    """Exact rational LDL^T certificate for symmetric matrix over Fraction."""
    n = len(mat)
    A = [
        [mat[i][j] if type(mat[i][j]) is Fraction else Fraction(mat[i][j], 1) for j in range(n)]
        for i in range(n)
    ]
    for i in range(n):
        for j in range(i + 1, n):
            if A[i][j] != A[j][i]:
                return (False, ())
    L = [[F0] * n for _ in range(n)]
    D = [F0] * n
    for i in range(n):
        s_diag = F0
        for k in range(i):
            if L[i][k] != F0 and D[k] != F0:
                s_diag += L[i][k] * L[i][k] * D[k]
        piv = A[i][i] - s_diag
        if strict_spd:
            if piv <= F0:
                return (False, tuple(D[:i] + [piv]))
        else:
            if piv < F0:
                return (False, tuple(D[:i] + [piv]))
        D[i] = piv
        L[i][i] = F1
        for j in range(i + 1, n):
            s_off = F0
            for k in range(i):
                if L[j][k] != F0 and L[i][k] != F0 and D[k] != F0:
                    s_off += L[j][k] * L[i][k] * D[k]
            rem = A[j][i] - s_off
            if piv == F0:
                if rem != F0:
                    return (False, tuple(D[: i + 1]))
                L[j][i] = F0
            else:
                L[j][i] = fdiv(rem, piv)
    return (True, tuple(D))


def mat_mul_frac(A, B):
    """Exact Fraction matrix product A * B."""
    m = len(A)
    k = len(B)
    p = len(B[0])
    out = [[F0] * p for _ in range(m)]
    for i in range(m):
        row_a = A[i]
        row_out = out[i]
        for t in range(k):
            at = row_a[t]
            if at == F0:
                continue
            row_b = B[t]
            for j in range(p):
                if row_b[j] != F0:
                    row_out[j] += at * row_b[j]
    return out


def mat_trace_frac(A):
    """Exact Fraction matrix trace."""
    acc = F0
    for i in range(len(A)):
        acc += A[i][i]
    return acc


def gen_permutations(items):
    """Exact pure-stdlib recursive permutation generator."""
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return [tuple(arr)]
    out = []
    for i in range(n):
        head = arr[i]
        rest = arr[:i] + arr[i + 1 :]
        for tail in gen_permutations(rest):
            out.append((head,) + tail)
    return out


def gen_cartesian_pow(alphabet, length):
    """Exact pure-stdlib Cartesian power alphabet^length."""
    out = [()]
    for _ in range(length):
        nxt = []
        for pref in out:
            for ch in alphabet:
                nxt.append(pref + (ch,))
        out = nxt
    return out


def int_to_bits_msb(x, n):
    """Bit tuple (x_0, ..., x_{n-1}) with x_0 most significant."""
    return tuple((x >> (n - 1 - j)) & 1 for j in range(n))


def bits_msb_to_int(bits):
    """Inverse of int_to_bits_msb."""
    val = 0
    for b in bits:
        val = (val << 1) | (b & 1)
    return val


def make_canonical_bent_pm1(n):
    """Canonical quadratic bent function (-1)^{x_0 x_1 + x_2 x_3 + ...} for even n."""
    if (n & 1) != 0:
        raise ValueError("Canonical quadratic bent requires even n")
    size = 1 << n
    out = []
    for x in range(size):
        bits = int_to_bits_msb(x, n)
        acc = 0
        for j in range(0, n, 2):
            acc ^= (bits[j] & bits[j + 1])
        out.append(-1 if acc else 1)
    return tuple(out)


def make_deterministic_pm1(n, seed):
    """Deterministic pseudorandom Boolean function {0,1}^n -> {+1, -1}."""
    size = 1 << n
    out = []
    state = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
    for _ in range(size):
        state = (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        out.append(1 if ((state >> 33) & 1) == 0 else -1)
    return tuple(out)


def exact_forrelation_sum_int(f_tbl, g_tbl):
    """Exact integer unnormalized 2-fold Forrelation sum Z(f, g)."""
    w_g = walsh_hadamard_int(g_tbl)
    return sum(fx * wgx for fx, wgx in zip(f_tbl, w_g))


# ---------------------------------------------------------------------------
# Exact F_q Multilinear Extension, Mobius-Walsh, F_9, & Z[zeta_q] Primitives
# ---------------------------------------------------------------------------

def eval_mle_mod_q(table, pt, q):
    """Evaluate multilinear extension f~(pt_0, ..., pt_{n-1}) mod q in O(2^n) field ops."""
    cur = [v % q for v in table]
    for r_j in pt:
        r_m = r_j % q
        one_m_r = (1 - r_m) % q
        half = len(cur) >> 1
        nxt = [0] * half
        for idx in range(half):
            nxt[idx] = (one_m_r * cur[idx] + r_m * cur[idx + half]) % q
        cur = nxt
    if len(cur) != 1:
        raise RuntimeError("EVAL_MLE_SIZE_MISMATCH")
    return cur[0]


def eval_walsh_mle_direct_mod_q(table, pt, q):
    """Direct 2^n-term evaluation of S_g(pt) = sum_y g(y) prod_j (1 - 2*pt_j*y_j) mod q."""
    cur = [v % q for v in table]
    for r_j in pt:
        factor_1 = (1 - 2 * r_j) % q
        half = len(cur) >> 1
        nxt = [0] * half
        for idx in range(half):
            nxt[idx] = (cur[idx] + factor_1 * cur[idx + half]) % q
        cur = nxt
    if len(cur) != 1:
        raise RuntimeError("EVAL_WALSH_MLE_SIZE_MISMATCH")
    return cur[0]


def ml_tensor_vec(z_pt, q):
    """Exact rank-1 product tensor L_z in F_q^{2^n} in MSB-first bit order."""
    out = [1]
    for z_j in reversed(z_pt):
        zm = z_j % q
        omz = (1 - zm) % q
        out = [(v * omz) % q for v in out] + [(v * zm) % q for v in out]
    return tuple(out)


def mobius_map_fq(r_j, q):
    """Exact Mobius involution mu(r) = (1 - 2r) / (2 - 2r) mod q for r != 1 mod q."""
    r_m = r_j % q
    if r_m == 1:
        raise ZeroDivisionError("Mobius pole at r == 1 mod q")
    num = (1 - 2 * r_m) % q
    den = (2 - 2 * r_m) % q
    return (num * mod_inv(den, q)) % q


class TrackedMLEOracle:
    """Metered multilinear-extension oracle over F_q counting exact query volume."""

    def __init__(self, table, n, q, name=""):
        self.table = tuple(v % q for v in table)
        self.n = n
        self.q = q
        self.name = name
        self.query_count = 0
        self.queries = []

    def query(self, pt):
        if len(pt) != self.n:
            raise RuntimeError("ORACLE_QUERY_DIM_MISMATCH")
        zt = tuple(v % self.q for v in pt)
        self.query_count += 1
        self.queries.append(zt)
        return eval_mle_mod_q(self.table, zt, self.q)


def eval_sg_via_mobius_oracle(g_oracle, pt):
    """Evaluate S_g(pt) mod q at pole-free pt in (F_q \\ {1})^n in 1 query to g~."""
    q = g_oracle.q
    scale = 1
    mu_pt = []
    for r_j in pt:
        r_m = r_j % q
        if r_m == 1:
            raise ZeroDivisionError("eval_sg_via_mobius_oracle requires r_j != 1")
        scale = (scale * ((2 - 2 * r_m) % q)) % q
        mu_pt.append(mobius_map_fq(r_m, q))
    val_g = g_oracle.query(tuple(mu_pt))
    return (scale * val_g) % q


def eval_sg_at_poles_hypercube(g_oracle, pt):
    """Exact 2^k-query hypercube expansion of S_g(pt) at a point with k poles."""
    q = g_oracle.q
    n = g_oracle.n
    pole_idxs = [j for j in range(n) if (pt[j] % q) == 1]
    k = len(pole_idxs)
    nonpole_scale = 1
    base_z = [0] * n
    for j in range(n):
        r_m = pt[j] % q
        if r_m != 1:
            nonpole_scale = (nonpole_scale * ((2 - 2 * r_m) % q)) % q
            base_z[j] = mobius_map_fq(r_m, q)
    acc = 0
    for u_mask in range(1 << k):
        z = list(base_z)
        for bit_pos, j in enumerate(pole_idxs):
            z[j] = (u_mask >> bit_pos) & 1
        val = g_oracle.query(tuple(z))
        if bit_parity(u_mask):
            acc = (acc - val) % q
        else:
            acc = (acc + val) % q
    return (nonpole_scale * acc) % q


def eval_sg_at_poles_diagonal_lagrange(g_oracle, pt):
    """Exact (k + 1)-query alternating-binomial Diagonal Lagrange Interpolation for S_g(pt)
    at a point pt with k coordinates equal to 1 (requires prime q >= k + 2)."""
    q = g_oracle.q
    n = g_oracle.n
    pole_idxs = [j for j in range(n) if (pt[j] % q) == 1]
    k = len(pole_idxs)
    if k == 0:
        return eval_sg_via_mobius_oracle(g_oracle, pt)
    if q < k + 2:
        raise ValueError("Diagonal Lagrange interpolation requires q >= k + 2")
    acc = 0
    for step_m in range(1, k + 2):
        shifted = list(pt)
        for j in pole_idxs:
            shifted[j] = (1 - step_m) % q
        h_m = eval_sg_via_mobius_oracle(g_oracle, tuple(shifted))
        coeff = binom_int(k + 1, step_m) % q
        if (step_m & 1) == 1:
            acc = (acc + coeff * h_m) % q
        else:
            acc = (acc - coeff * h_m) % q
    return acc


def eval_walsh_leading_coeff_interpolation(f_oracle, mask_bits):
    """Exact (k + 1)-query leading-coefficient diagonal interpolation recovering W_f(mask) mod q
    for any mask of Hamming weight k whenever odd prime q >= k + 1."""
    q = f_oracle.q
    n = f_oracle.n
    active = [j for j in range(n) if (mask_bits[j] & 1) == 1]
    k = len(active)
    if q < k + 1:
        raise ValueError("Leading-coefficient interpolation requires q >= k + 1")
    inv2 = mod_inv(2, q)
    nodes = tuple(range(k + 1))
    lead = 0
    for m in range(k + 1):
        t_m = nodes[m]
        pt = [inv2] * n
        for j in active:
            pt[j] = t_m
        val_m = f_oracle.query(tuple(pt))
        den = 1
        for j in range(k + 1):
            if j != m:
                den = (den * ((t_m - nodes[j]) % q)) % q
        lead = (lead + val_m * mod_inv(den, q)) % q
    scale = mod_pow(2, n - k, q)
    if (k & 1) == 1:
        scale = (-scale) % q
    return (scale * lead) % q


def eval_partial_walsh_via_mle_oracle(f_oracle, y_prefix_bits, x_suffix_bits):
    """Evaluate W_{f(., x_suffix)}(y_prefix) mod q in at most |y_prefix| + 1 queries."""
    q = f_oracle.q
    n = f_oracle.n
    j = len(y_prefix_bits)
    if j + len(x_suffix_bits) != n:
        raise RuntimeError("PARTIAL_WALSH_DIM_MISMATCH")
    if j == 0:
        return f_oracle.query(tuple(b % q for b in x_suffix_bits))
    pole_idxs = [idx for idx in range(j) if (y_prefix_bits[idx] & 1) == 1]
    k = len(pole_idxs)
    suf = tuple(b % q for b in x_suffix_bits)

    def _eval_j_pole_free(r_pref):
        scale = 1
        z_pref = []
        for r_c in r_pref:
            r_m = r_c % q
            if r_m == 1:
                raise ZeroDivisionError("partial_walsh pole hit")
            scale = (scale * ((2 - 2 * r_m) % q)) % q
            z_pref.append(mobius_map_fq(r_m, q))
        val = f_oracle.query(tuple(z_pref) + suf)
        return (scale * val) % q

    if k == 0:
        return _eval_j_pole_free(y_prefix_bits)
    if q < k + 2:
        raise ValueError("Partial Diagonal Lagrange requires q >= k + 2")
    acc = 0
    for step_m in range(1, k + 2):
        shifted = list(y_prefix_bits)
        for idx in pole_idxs:
            shifted[idx] = (1 - step_m) % q
        h_m = _eval_j_pole_free(shifted)
        coeff = binom_int(k + 1, step_m) % q
        if (step_m & 1) == 1:
            acc = (acc + coeff * h_m) % q
        else:
            acc = (acc - coeff * h_m) % q
    return acc


def eval_univariate_poly_fq(coeffs, x, q):
    """Horner evaluation of sum_d coeffs[d] * x^d mod q."""
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * (x % q) + (c % q)) % q
    return acc


def interp_deg3_from_0123_fq(vals_0123, q):
    """Exact Lagrange interpolation of degree-<=3 univariate polynomial over F_q at X=0,1,2,3."""
    y0, y1, y2, y3 = [v % q for v in vals_0123]
    d1 = (y1 - y0) % q
    d2 = (y2 - 2 * y1 + y0) % q
    d3 = (y3 - 3 * y2 + 3 * y1 - y0) % q
    inv2 = mod_inv(2, q)
    inv6 = mod_inv(6, q)
    a2 = (d2 * inv2) % q
    a3 = (d3 * inv6) % q
    c0 = y0
    c1 = (d1 - a2 + 2 * a3) % q
    c2 = (a2 - 3 * a3) % q
    c3 = a3
    return (c0, c1, c2, c3)


# --- Exact Extension Field F_9 = F_3[i] / (i^2 + 1) ---

F9_ZERO = (0, 0)
F9_ONE = (1, 0)
F9_TWO = (2, 0)
F9_ALL = tuple((a, b) for a in range(3) for b in range(3))
F9_NONZERO = tuple(el for el in F9_ALL if el != F9_ZERO)


def f9_add(u, v):
    return ((u[0] + v[0]) % 3, (u[1] + v[1]) % 3)


def f9_sub(u, v):
    return ((u[0] - v[0]) % 3, (u[1] - v[1]) % 3)


def f9_mul(u, v):
    return ((u[0] * v[0] - u[1] * v[1]) % 3, (u[0] * v[1] + u[1] * v[0]) % 3)


def f9_inv(u):
    if u == F9_ZERO:
        raise ZeroDivisionError("f9_inv of zero")
    norm = (u[0] * u[0] + u[1] * u[1]) % 3
    inv_n = mod_inv(norm, 3)
    return ((u[0] * inv_n) % 3, ((-u[1]) * inv_n) % 3)


def eval_mle_f9(table, pt_f9):
    """Exact multilinear extension over F_9 = F_3[i]/(i^2 + 1)."""
    cur = [(v % 3, 0) for v in table]
    for r_j in pt_f9:
        omr = f9_sub(F9_ONE, r_j)
        half = len(cur) >> 1
        nxt = [F9_ZERO] * half
        for idx in range(half):
            nxt[idx] = f9_add(f9_mul(omr, cur[idx]), f9_mul(r_j, cur[idx + half]))
        cur = nxt
    return cur[0]


def eval_walsh_f9_non_equispaced_lagrange(table, mask_bits):
    """Exact (k + 1)-query non-equispaced Diagonal Lagrange Interpolation over F_9
    recovering W_f(mask) mod 3 for any Hamming weight k <= 7."""
    n = len(mask_bits)
    pole_idxs = [j for j in range(n) if (mask_bits[j] & 1) == 1]
    k = len(pole_idxs)
    if k > 7:
        raise ValueError("F_9 non-equispaced Lagrange supports k <= 7")
    queries_used = 0

    def _eval_sf9_pole_free(r_vec):
        nonlocal queries_used
        scale = F9_ONE
        z_vec = []
        for r_j in r_vec:
            if r_j == F9_ONE:
                raise ZeroDivisionError("F_9 Mobius pole hit")
            den = f9_sub(F9_TWO, f9_mul(F9_TWO, r_j))
            num = f9_sub(F9_ONE, f9_mul(F9_TWO, r_j))
            scale = f9_mul(scale, den)
            z_vec.append(f9_mul(num, f9_inv(den)))
        queries_used += 1
        return f9_mul(scale, eval_mle_f9(table, tuple(z_vec)))

    base_r = tuple(F9_ONE if b == 1 else F9_ZERO for b in mask_bits)
    if k == 0:
        return (_eval_sf9_pole_free(base_r), queries_used)
    nodes = F9_NONZERO[: k + 1]
    vals = []
    for t_m in nodes:
        shifted = list(base_r)
        for j in pole_idxs:
            shifted[j] = f9_sub(F9_ONE, t_m)
        vals.append(_eval_sf9_pole_free(tuple(shifted)))
    acc = F9_ZERO
    for m in range(k + 1):
        num = F9_ONE
        den = F9_ONE
        for j in range(k + 1):
            if j == m:
                continue
            num = f9_mul(num, f9_sub(F9_ZERO, nodes[j]))
            den = f9_mul(den, f9_sub(nodes[m], nodes[j]))
        weight = f9_mul(num, f9_inv(den))
        acc = f9_add(acc, f9_mul(vals[m], weight))
    return (acc, queries_used)


# --- Exact Prime Cyclotomic Ring Z[zeta_q] = Z[X] / (1 + X + ... + X^{q-1}) ---

def cyc_zero(q):
    return (0,) * (q - 1)


def cyc_int(val, q):
    return (val,) + (0,) * (q - 2)


def cyc_zeta_pow(e, q):
    """Exact element zeta_q^e in Z[zeta_q] reduced mod Phi_q(X)."""
    r = e % q
    if r < q - 1:
        arr = [0] * (q - 1)
        arr[r] = 1
        return tuple(arr)
    return (-1,) * (q - 1)


def cyc_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def cyc_sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cyc_scale(a, k):
    return tuple(x * k for x in a)


def cyc_mul(a, b, q):
    """Exact multiplication in Z[zeta_q] = Z[X] / (1 + X + ... + X^{q-1})."""
    deg = q - 1
    tmp = [0] * q
    for i in range(deg):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(deg):
            bj = b[j]
            if bj == 0:
                continue
            tmp[(i + j) % q] += ai * bj
    c_top = tmp[deg]
    return tuple(tmp[i] - c_top for i in range(deg))


def cyc_conj(a, q):
    """Exact complex conjugation in Z[zeta_q]: zeta_q^j -> zeta_q^{-j}."""
    deg = q - 1
    tmp = [0] * q
    for j in range(deg):
        if a[j] != 0:
            tmp[(-j) % q] += a[j]
    c_top = tmp[deg]
    return tuple(tmp[i] - c_top for i in range(deg))


# --- Exact Cyclotomic Field Q(zeta_3) = Q[w] / (w^2 + w + 1) over Fraction pairs ---

QZ3_ZERO = (F0, F0)
QZ3_ONE = (F1, F0)


def qz3_from_frac(f):
    return (f if type(f) is Fraction else Fraction(f, 1), F0)


def qz3_pow_w(e):
    r = e % 3
    if r == 0:
        return (F1, F0)
    if r == 1:
        return (F0, F1)
    return (FM1, FM1)


def qz3_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qz3_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qz3_mul(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def qz3_conj(x):
    a, b = x
    return (a - b, -b)


def qz3_norm_sq(x):
    a, b = x
    return a * a - a * b + b * b


def qz3_inv(x):
    a, b = x
    n2 = a * a - a * b + b * b
    if n2 == F0:
        raise ZeroDivisionError("qz3_inv of zero")
    return (fdiv(a - b, n2), fdiv(-b, n2))


def qz3_scale_frac(x, f):
    return (x[0] * f, x[1] * f)


def build_rank_balls_fq(n, q, max_rank):
    """Exact BFS enumeration of Tensor-Fock rank balls S_0^ML .. S_{max_rank}^ML in F_q^{2^n}."""
    n_len = 1 << n
    zero = (0,) * n_len
    r1_set = set()
    for z in itertools.product(range(q), repeat=n):
        lv = ml_tensor_vec(z, q)
        for c in range(1, q):
            r1_set.add(tuple((c * v) % q for v in lv))
    balls = [frozenset((zero,))]
    cur = {zero}
    for _ in range(1, max_rank + 1):
        nxt = set(cur)
        for d in cur:
            for e in r1_set:
                nxt.add(tuple((d[i] + e[i]) % q for i in range(n_len)))
        balls.append(frozenset(nxt))
        cur = nxt
    return balls


def char_poly_faddeev_int(mat):
    """Exact integer characteristic polynomial det(lam*I - M) = sum_{k=0}^m c_k lam^{m-k}."""
    m = len(mat)
    c = [1]
    B = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    for k in range(1, m + 1):
        MB = [[sum(mat[i][t] * B[t][j] for t in range(m)) for j in range(m)] for i in range(m)]
        tr = sum(MB[i][i] for i in range(m))
        if tr % k != 0:
            raise RuntimeError("Faddeev-LeVerrier divisibility invariant violated")
        ck = -(tr // k)
        c.append(ck)
        B = [[MB[i][j] + (ck if i == j else 0) for j in range(m)] for i in range(m)]
    return tuple(c)


def poly_mul_int(a, b):
    """Exact integer univariate polynomial product."""
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return tuple(res)


def linear_subspace_from_basis(basis_vecs):
    """Generate the F_2 linear span of basis_vecs."""
    span = [0]
    for b in basis_vecs:
        span = span + [v ^ b for v in span]
    return frozenset(span)


def orthogonal_complement_f2(subspace_set, n):
    """Exact orthogonal complement V^perp in F_2^n."""
    N = 1 << n
    out = []
    for y in range(N):
        ok = True
        for x in subspace_set:
            if bit_parity(x & y):
                ok = False
                break
        if ok:
            out.append(y)
    return frozenset(out)


# ===========================================================================
# MODULE 0: AST + BYTECODE (`dis`) ZERO-FLOAT / ZERO-DIV / ZERO-POW / ZERO-ASSERT AUDIT
# ===========================================================================

def _scan_const_no_float(c_obj):
    if type(c_obj) is float or type(c_obj) is complex:
        return 1
    if type(c_obj) is tuple or type(c_obj) is frozenset:
        return sum(_scan_const_no_float(el) for el in c_obj)
    return 0


def _is_assert_opcode(instr):
    return (
        instr.opname == "LOAD_ASSERTION_ERROR"
        or (instr.opname == "LOAD_COMMON_CONSTANT" and instr.argrepr == "AssertionError")
    )


def _is_forbidden_div_or_pow_opcode(instr):
    if instr.opname == "BINARY_OP" and instr.argrepr in ("/", "/=", "**", "**="):
        return True
    if instr.opname in (
        "BINARY_TRUE_DIVIDE",
        "INPLACE_TRUE_DIVIDE",
        "BINARY_POWER",
        "INPLACE_POWER",
    ):
        return True
    return False


def _audit_ast_tree(tree):
    """Count AST nodes and every forbidden syntactic construct in a parsed AST."""
    counts = {
        "ast_nodes": 0,
        "bad_assert": 0,
        "bad_div": 0,
        "bad_pow": 0,
        "bad_const": 0,
        "bad_import": 0,
        "bad_call": 0,
    }
    for node in ast.walk(tree):
        counts["ast_nodes"] += 1
        if isinstance(node, ast.Assert):
            counts["bad_assert"] += 1
        elif isinstance(node, ast.Div):
            counts["bad_div"] += 1
        elif isinstance(node, ast.Pow):
            counts["bad_pow"] += 1
        elif isinstance(node, ast.Constant):
            if type(node.value) is float or type(node.value) is complex:
                counts["bad_const"] += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_PLAIN_IMPORTS:
                    counts["bad_import"] += 1
        elif isinstance(node, ast.ImportFrom):
            mod_name = node.module or ""
            if mod_name not in ALLOWED_FROM_IMPORTS:
                counts["bad_import"] += 1
            elif mod_name == "math":
                for alias in node.names:
                    if alias.name not in ALLOWED_MATH_NAMES:
                        counts["bad_import"] += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALL_NAMES:
                counts["bad_call"] += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr in (
                "pow", "float", "complex",
            ):
                counts["bad_call"] += 1
    return counts


def run_module_0_self_audit():
    """Source-specific AST + recursive bytecode self-audit at optimize=0, 1 + positive controls."""
    set_section("M0_CONTRACT_AND_SELF_AUDIT")
    _bootstrap_fail_closed_guard()

    src_path = abspath(__file__)
    with open(src_path, "rb") as fh:
        raw_bytes = fh.read()
    src_sha256 = sha256(raw_bytes).hexdigest()
    src_text = raw_bytes.decode("utf-8")
    tree = ast.parse(src_text, filename=src_path)

    ast_c = _audit_ast_tree(tree)
    cat0 = "primitive_self_audit"
    check(ast_c["ast_nodes"] >= 1000, "ast_walk_nontrivial", cat0)
    check(ast_c["bad_assert"] == 0, "ast_zero_bare_assert", cat0)
    check(ast_c["bad_div"] == 0, "ast_zero_true_div", cat0)
    check(ast_c["bad_pow"] == 0, "ast_zero_pow_operator", cat0)
    check(ast_c["bad_const"] == 0, "ast_zero_float_or_complex_literal", cat0)
    check(ast_c["bad_import"] == 0, "ast_import_allowlist_clean", cat0)
    check(ast_c["bad_call"] == 0, "ast_zero_forbidden_calls_incl_pow", cat0)

    bc_code_objs = 0
    bc_instrs = 0
    bc_bad_binop = 0
    bc_bad_const = 0
    bc_bad_assert = 0

    for opt_level in (0, 1):
        top_co = compile(tree, src_path, "exec", optimize=opt_level)
        stack = [top_co]
        while stack:
            co = stack.pop()
            bc_code_objs += 1
            for cst in co.co_consts:
                if isinstance(cst, types.CodeType):
                    stack.append(cst)
                else:
                    bc_bad_const += _scan_const_no_float(cst)
            for instr in dis.get_instructions(co):
                bc_instrs += 1
                if _is_forbidden_div_or_pow_opcode(instr):
                    bc_bad_binop += 1
                if _is_assert_opcode(instr):
                    bc_bad_assert += 1

    check(bc_code_objs >= 30 and bc_instrs >= 1000, "bytecode_audit_nontrivial", cat0)
    check(bc_bad_binop == 0, "bytecode_zero_div_or_pow_ops", cat0)
    check(bc_bad_const == 0, "bytecode_zero_float_or_complex_consts", cat0)
    check(bc_bad_assert == 0, "bytecode_zero_assert_ops", cat0)

    # Synthetic positive controls covering every forbidden construct (AST + bytecode)
    ctrl_assert_src = "assert False"
    check(_audit_ast_tree(ast.parse(ctrl_assert_src))["bad_assert"] == 1, "ast_pos_ctrl_assert", cat0)
    ctrl_assert_co = compile(ctrl_assert_src, "<audit_ctrl_assert>", "exec", optimize=0)
    check(
        sum(1 for ins in dis.get_instructions(ctrl_assert_co) if _is_assert_opcode(ins)) >= 1,
        "bc_pos_ctrl_assert",
        cat0,
    )

    ctrl_div_src = "def _f(a, b): return a / b"
    check(_audit_ast_tree(ast.parse(ctrl_div_src))["bad_div"] == 1, "ast_pos_ctrl_div", cat0)
    ctrl_div_co = compile(ctrl_div_src, "<audit_ctrl_div>", "exec", optimize=0)
    ctrl_div_fn = next(c for c in ctrl_div_co.co_consts if isinstance(c, types.CodeType))
    check(
        sum(1 for ins in dis.get_instructions(ctrl_div_fn) if _is_forbidden_div_or_pow_opcode(ins)) >= 1,
        "bc_pos_ctrl_div",
        cat0,
    )

    ctrl_pow_src = "def _g(a, b): return a ** b"
    check(_audit_ast_tree(ast.parse(ctrl_pow_src))["bad_pow"] == 1, "ast_pos_ctrl_pow", cat0)
    ctrl_pow_co = compile(ctrl_pow_src, "<audit_ctrl_pow>", "exec", optimize=0)
    ctrl_pow_fn = next(c for c in ctrl_pow_co.co_consts if isinstance(c, types.CodeType))
    check(
        sum(1 for ins in dis.get_instructions(ctrl_pow_fn) if _is_forbidden_div_or_pow_opcode(ins)) >= 1,
        "bc_pos_ctrl_pow",
        cat0,
    )

    ctrl_flt_src = "def _h(): return 1.5"
    check(_audit_ast_tree(ast.parse(ctrl_flt_src))["bad_const"] == 1, "ast_pos_ctrl_float", cat0)
    ctrl_flt_co = compile(ctrl_flt_src, "<audit_ctrl_flt>", "exec", optimize=0)
    ctrl_flt_fn = next(c for c in ctrl_flt_co.co_consts if isinstance(c, types.CodeType))
    check(
        sum(_scan_const_no_float(c) for c in ctrl_flt_fn.co_consts) >= 1,
        "bc_pos_ctrl_float",
        cat0,
    )

    ctrl_cpx_src = "def _k(): return 1j"
    check(_audit_ast_tree(ast.parse(ctrl_cpx_src))["bad_const"] == 1, "ast_pos_ctrl_complex", cat0)
    ctrl_cpx_co = compile(ctrl_cpx_src, "<audit_ctrl_cpx>", "exec", optimize=0)
    ctrl_cpx_fn = next(c for c in ctrl_cpx_co.co_consts if isinstance(c, types.CodeType))
    check(
        sum(_scan_const_no_float(c) for c in ctrl_cpx_fn.co_consts) >= 1,
        "bc_pos_ctrl_complex",
        cat0,
    )

    ctrl_call_src = "x = pow(2, 3)"
    check(_audit_ast_tree(ast.parse(ctrl_call_src))["bad_call"] == 1, "ast_pos_ctrl_pow_call", cat0)

    ctrl_plain_math_src = "import math"
    check(_audit_ast_tree(ast.parse(ctrl_plain_math_src))["bad_import"] == 1, "ast_pos_ctrl_plain_math_import", cat0)

    for leg_op in (
        "BINARY_TRUE_DIVIDE",
        "INPLACE_TRUE_DIVIDE",
        "BINARY_POWER",
        "INPLACE_POWER",
    ):
        mock_ins = types.SimpleNamespace(opname=leg_op, argrepr="")
        check(_is_forbidden_div_or_pow_opcode(mock_ins), f"legacy_opcode_ctrl_{leg_op}", cat0)

    # Exact arithmetic, LDL^T, CRT, F_9, and Z[zeta_q] primitive self-checks
    check((17 * mod_inv(17, 1031)) % 1031 == 1, "prim_mod_inv_exact", cat0)
    check(mod_pow(3, 1030, 1031) == 1 and int_pow(3, 8) == 6561, "prim_mod_pow_int_pow_exact", cat0)
    check(fdiv(Fraction(3, 5), Fraction(9, 10)) == Fraction(2, 3), "prim_fdiv_exact", cat0)
    check(fpow(Fraction(2, 3), -2) == Fraction(9, 4), "prim_fpow_neg_exact", cat0)
    check(is_prime_int(11) and is_prime_int(67) and is_prime_int(131) and is_prime_int(1031), "prim_primes_exact", cat0)
    ok_spd, piv_spd = ldl_check_psd_or_spd([[2, 1], [1, 2]], strict_spd=True)
    ok_indef, _ = ldl_check_psd_or_spd([[1, 2], [2, 1]], strict_spd=True)
    check(ok_spd and piv_spd == (Fraction(2, 1), Fraction(3, 2)) and (not ok_indef), "prim_ldl_spd_exact", cat0)
    crt_val, crt_mod = crt_combine((3, 5, 11), (11, 13, 17))
    check(
        crt_mod == 2431 and crt_val % 11 == 3 and crt_val % 13 == 5 and crt_val % 17 == 11,
        "prim_crt_combine_exact",
        cat0,
    )
    f9_inv_ok = all(f9_mul(el, f9_inv(el)) == F9_ONE for el in F9_NONZERO)
    check(len(F9_NONZERO) == 8 and f9_inv_ok, "prim_f9_field_inverses_exact", cat0)
    for q_c in (3, 5):
        s_cyc = cyc_zero(q_c)
        unit_ok = True
        for e in range(q_c):
            ze = cyc_zeta_pow(e, q_c)
            s_cyc = cyc_add(s_cyc, ze)
            if cyc_mul(ze, cyc_conj(ze, q_c), q_c) != cyc_int(1, q_c):
                unit_ok = False
        check(s_cyc == cyc_zero(q_c) and unit_ok, f"prim_cyclotomic_Z_zeta_{q_c}_exact", cat0)
    check(
        qz3_mul((Fraction(2, 1), Fraction(3, 1)), qz3_inv((Fraction(2, 1), Fraction(3, 1)))) == QZ3_ONE
        and qz3_norm_sq(qz3_pow_w(1)) == F1,
        "prim_qz3_field_exact",
        cat0,
    )
    cp_j3 = char_poly_faddeev_int([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    check(cp_j3 == (1, 0, -3, -2), "prim_faddeev_j3_minus_i3_exact", cat0)
    nonint_rejected = False
    try:
        frac_to_exact_int(Fraction(3, 2))
    except RuntimeError:
        nonint_rejected = True
    check(
        frac_to_exact_int(Fraction(7, 1)) == 7 and nonint_rejected,
        "prim_frac_to_exact_int_guard",
        cat0,
    )

    return {
        "source_sha256": src_sha256,
        "ast_nodes_diag": ast_c["ast_nodes"],
        "bc_code_objs_diag": bc_code_objs,
        "bc_instrs_diag": bc_instrs,
    }


# ===========================================================================
# MODULE 1: EXACT MOBIUS-WALSH COLLAPSE & n-ROUND 2-QUERY IP^{O~} SUMCHECK
# ===========================================================================

def run_forrelation_sumcheck_protocol(f_tbl, g_tbl, n, q, claimed_c, challenges, cheat_plan=None):
    """Execute the n-round, 2-query IP^{O~} sumcheck protocol for Z(f, g) mod q."""
    f_orc = TrackedMLEOracle(f_tbl, n, q, "f~")
    g_orc = TrackedMLEOracle(g_tbl, n, q, "g~")
    if len(challenges) != n:
        raise RuntimeError("SUMCHECK_CHALLENGE_LEN_MISMATCH")
    for r_k in challenges:
        if (r_k % q) == 1:
            raise RuntimeError("SUMCHECK_CHALLENGE_HIT_POLE_1")

    cur_f = [v % q for v in f_tbl]
    cur_sg = [v % q for v in walsh_hadamard_int(g_tbl)]
    cur_claim = claimed_c % q

    for rnd in range(1, n + 1):
        half = len(cur_f) >> 1
        c0 = 0
        c1 = 0
        c2 = 0
        for idx in range(half):
            f0 = cur_f[idx]
            f1 = cur_f[idx + half]
            s0 = cur_sg[idx]
            s1 = cur_sg[idx + half]
            df = (f1 - f0) % q
            ds = (s1 - s0) % q
            c0 = (c0 + f0 * s0) % q
            c1 = (c1 + f0 * ds + df * s0) % q
            c2 = (c2 + df * ds) % q
        honest_poly = (c0, c1, c2)

        if cheat_plan is not None and rnd in cheat_plan:
            spec = cheat_plan[rnd]
            kind = spec[0]
            if kind == "shift_keep_sum":
                delta = spec[1] % q
                poly = ((c0 + delta) % q, (c1 - 2 * delta) % q, c2)
            elif kind == "match_claim_roots":
                a1 = spec[1] % q
                a2 = spec[2] % q
                honest_sum = (2 * c0 + c1 + c2) % q
                gap = (cur_claim - honest_sum) % q
                d0_b = (a1 * a2) % q
                d1_b = (-(a1 + a2)) % q
                d2_b = 1
                base_sum = (2 * d0_b + d1_b + d2_b) % q
                if base_sum == 0:
                    raise RuntimeError("CHEAT_ROOTS_SINGULAR_SUM")
                alpha = (gap * mod_inv(base_sum, q)) % q
                poly = (
                    (c0 + alpha * d0_b) % q,
                    (c1 + alpha * d1_b) % q,
                    (c2 + alpha * d2_b) % q,
                )
            else:
                raise RuntimeError("UNKNOWN_CHEAT_KIND")
        else:
            poly = honest_poly

        p0 = eval_univariate_poly_fq(poly, 0, q)
        p1 = eval_univariate_poly_fq(poly, 1, q)
        if (p0 + p1) % q != cur_claim:
            return {
                "accepted": False,
                "failed_round": rnd,
                "f_queries": f_orc.query_count,
                "g_queries": g_orc.query_count,
                "rounds_completed": rnd,
            }

        r_k = challenges[rnd - 1] % q
        cur_claim = eval_univariate_poly_fq(poly, r_k, q)

        one_m_r = (1 - r_k) % q
        nxt_f = [0] * half
        nxt_sg = [0] * half
        for idx in range(half):
            nxt_f[idx] = (one_m_r * cur_f[idx] + r_k * cur_f[idx + half]) % q
            nxt_sg[idx] = (one_m_r * cur_sg[idx] + r_k * cur_sg[idx + half]) % q
        cur_f = nxt_f
        cur_sg = nxt_sg

    v_f = f_orc.query(tuple(challenges))
    v_sg = eval_sg_via_mobius_oracle(g_orc, tuple(challenges))
    rhs = (v_f * v_sg) % q
    accepted = (cur_claim == rhs)
    return {
        "accepted": accepted,
        "failed_round": None if accepted else n + 1,
        "f_queries": f_orc.query_count,
        "g_queries": g_orc.query_count,
        "rounds_completed": n,
        "final_claim": cur_claim,
        "final_rhs": rhs,
    }


def uniform_un_verifier_decode_and_check_claim(n, q, claimed_c, mode="balanced"):
    """Verifier-only polynomial-time Theorem 2(2) claim decoding and envelope check using U_n = floor(2^{3n/2}).

    Precondition (Definition 3): q is supplied by the oracle specification as an odd prime.
    Every arithmetic operation here runs in polynomial time in (n, bit_length(q)) without trial division."""
    if not ((q & 1) == 1 and q > 2 * n + 1):
        raise RuntimeError("UNIFORM_VERIFIER_Q_LE_2N_PLUS_1")
    u_n = isqrt(1 << (3 * n))
    if mode == "balanced":
        if not (q > 2 * u_n):
            raise RuntimeError("UNIFORM_VERIFIER_Q_TOO_SMALL_BALANCED")
        z0 = balanced_lift(claimed_c % q, q)
    elif mode == "div4":
        if not (n >= 2 and q > (u_n >> 1)):
            raise RuntimeError("UNIFORM_VERIFIER_Q_TOO_SMALL_DIV4")
        z0 = 4 * balanced_lift((claimed_c * mod_inv(4, q)) % q, q)
    else:
        raise RuntimeError("UNKNOWN_UNIFORM_DECODE_MODE")
    valid = (abs(z0) <= u_n) and (n < 2 or (z0 % 4) == 0)
    return (valid, z0, u_n)


def uniform_un_verifier_decide_threshold(z0, n, tau_yes_frac, signed=False):
    """Verifier-only polynomial-time exact rational squared threshold test for Theorem 2(2)."""
    lhs_sq = Fraction(z0 * z0, 1)
    rhs_sq = tau_yes_frac * tau_yes_frac * Fraction(1 << (3 * n), 1)
    if signed:
        if tau_yes_frac >= F0:
            return (z0 >= 0) and (lhs_sq >= rhs_sq)
        return (z0 >= 0) or (lhs_sq <= rhs_sq)
    return lhs_sq >= rhs_sq


def simulate_uniform_un_forrelation_protocol(
    f_tbl, g_tbl, n, q, claimed_c, challenges, tau_yes_frac, mode="balanced", signed=False, cheat_plan=None
):
    """End-to-end simulation of the uniform polynomial-time Theorem 2(2) verifier paired with an
    exhaustive reference prover transcript generator (primality validation of finite test fixtures
    and prover work live here; the verifier helpers themselves run strictly in polynomial time)."""
    if not is_prime_int(q):
        raise RuntimeError("FIXTURE_Q_NOT_PRIME")
    valid_claim, z0, u_n = uniform_un_verifier_decode_and_check_claim(n, q, claimed_c, mode=mode)
    if not valid_claim:
        return {"accepted": False, "reason": "invalid_decoded_claim", "z0": z0, "u_n": u_n}

    sc = run_forrelation_sumcheck_protocol(f_tbl, g_tbl, n, q, claimed_c, challenges, cheat_plan=cheat_plan)
    if not sc["accepted"]:
        return {"accepted": False, "reason": "sumcheck_rejected", "z0": z0, "u_n": u_n}

    ok_thr = uniform_un_verifier_decide_threshold(z0, n, tau_yes_frac, signed=signed)
    return {
        "accepted": ok_thr,
        "reason": "accepted" if ok_thr else "threshold_rejected",
        "z0": z0,
        "u_n": u_n,
        "f_queries": sc["f_queries"],
        "g_queries": sc["g_queries"],
        "rounds_completed": sc["rounds_completed"],
    }


def run_module_1_mobius_walsh_sumcheck():
    set_section("M1_MOBIUS_WALSH_AND_SUMCHECK")
    records = []

    inv_checked = 0
    for q_test in (11, 131, 1031):
        for r_val in range(q_test):
            if r_val == 1:
                continue
            m1 = mobius_map_fq(r_val, q_test)
            m2 = mobius_map_fq(m1, q_test)
            if m2 != r_val:
                raise RuntimeError("MOBIUS_INVOLUTION_FAILED")
            inv_checked += 1
    record_inner_witness(inv_checked)
    check(inv_checked == 10 + 130 + 1030, "thm1_mobius_involution_all_nonpoles_q11_131_1031")

    g4 = make_deterministic_pm1(4, 101)
    g6 = make_deterministic_pm1(6, 202)
    q4 = 131
    q6 = 1031

    pf_ok = 0
    for idx in range(16):
        pt4 = tuple(((idx * 7 + j * 13 + 2) % (q4 - 1)) for j in range(4))
        pt4 = tuple(v + 1 if v >= 1 else v for v in pt4)
        g_orc4 = TrackedMLEOracle(g4, 4, q4, "g4")
        v_mob = eval_sg_via_mobius_oracle(g_orc4, pt4)
        v_dir = eval_walsh_mle_direct_mod_q(g4, pt4, q4)
        if v_mob != v_dir or g_orc4.query_count != 1:
            raise RuntimeError("MOBIUS_COLLAPSE_N4_MISMATCH")
        pt6 = tuple(((idx * 19 + j * 37 + 3) % (q6 - 1)) for j in range(6))
        pt6 = tuple(v + 1 if v >= 1 else v for v in pt6)
        g_orc6 = TrackedMLEOracle(g6, 6, q6, "g6")
        v_mob6 = eval_sg_via_mobius_oracle(g_orc6, pt6)
        v_dir6 = eval_walsh_mle_direct_mod_q(g6, pt6, q6)
        if v_mob6 != v_dir6 or g_orc6.query_count != 1:
            raise RuntimeError("MOBIUS_COLLAPSE_N6_MISMATCH")
        pf_ok += 1
    record_inner_witness(2 * pf_ok)
    check(pf_ok == 16, "thm1_mobius_collapse_exact_1query_n4_and_n6")

    pole_query_table = {}
    for k_poles in range(5):
        pt_p = tuple(1 if j < k_poles else (3 + 5 * j) for j in range(4))
        v_dir = eval_walsh_mle_direct_mod_q(g4, pt_p, q4)
        orc_hyp = TrackedMLEOracle(g4, 4, q4, "hyp")
        v_hyp = eval_sg_at_poles_hypercube(orc_hyp, pt_p)
        orc_lag = TrackedMLEOracle(g4, 4, q4, "lag")
        v_lag = eval_sg_at_poles_diagonal_lagrange(orc_lag, pt_p)
        check(
            v_hyp == v_dir and v_lag == v_dir
            and orc_hyp.query_count == (1 << k_poles)
            and orc_lag.query_count == (k_poles + 1),
            f"thm1_pole_k{k_poles}_hypercube_2powk_vs_lagrange_kplus1_exact",
        )
        pole_query_table[k_poles] = (orc_hyp.query_count, orc_lag.query_count)

    pt6_all1 = (1, 1, 1, 1, 1, 1)
    v_dir6_all1 = eval_walsh_mle_direct_mod_q(g6, pt6_all1, q6)
    orc6_hyp = TrackedMLEOracle(g6, 6, q6, "hyp6")
    orc6_lag = TrackedMLEOracle(g6, 6, q6, "lag6")
    check(
        eval_sg_at_poles_hypercube(orc6_hyp, pt6_all1) == v_dir6_all1
        and eval_sg_at_poles_diagonal_lagrange(orc6_lag, pt6_all1) == v_dir6_all1
        and orc6_hyp.query_count == 64
        and orc6_lag.query_count == 7,
        "thm1_n6_all1_pole_64_vs_7_diagonal_lagrange_exact",
    )

    b3_max = 0
    b3_div4_ok = True
    for g_mask in range(256):
        g3_tbl = tuple(-1 if ((g_mask >> idx) & 1) else 1 for idx in range(8))
        w_g3 = walsh_hadamard_int(g3_tbl)
        l1_val = sum(abs(v) for v in w_g3)
        if (l1_val % 4) != 0:
            b3_div4_ok = False
        if l1_val > b3_max:
            b3_max = l1_val
    record_inner_witness(256)
    check(
        b3_max == 20 and b3_max < isqrt(1 << 9) and b3_div4_ok,
        "thm2_exhaustive_n3_B3_eq_20_lt_22_and_div4",
    )
    q41_all_lift = True
    for z_att in range(-20, 21, 4):
        if balanced_lift(z_att % 41, 41) != z_att:
            q41_all_lift = False
    check(
        is_prime_int(41) and 2 * b3_max < 41 < 2 * isqrt(1 << 9) and q41_all_lift,
        "thm2_n3_q41_balanced_lifts_all_attainable",
    )

    bent4 = make_canonical_bent_pm1(4)
    bent6 = make_canonical_bent_pm1(6)
    z_bent4 = exact_forrelation_sum_int(bent4, bent4)
    z_bent6 = exact_forrelation_sum_int(bent6, bent6)
    check(z_bent4 == 64 and z_bent6 == 512, "thm2_bent_attains_exact_2pow_3n_over_2_even_n")
    lifted_bad_67 = balanced_lift(z_bent4 % 67, 67)
    lifted_good_131 = balanced_lift(z_bent4 % 131, 131)
    div4_cands_67 = [z_c for z_c in range(-64, 65, 4) if (z_c % 67) == (z_bent4 % 67)]
    check(
        67 > (1 << 6) and lifted_bad_67 == -3 and (lifted_bad_67 % 4) != 0
        and abs(lifted_bad_67) * 4 < 64
        and div4_cands_67 == [64]
        and lifted_good_131 == 64,
        "thm2_q67_balanced_wraps_while_4Z_aware_unique_and_q131_balanced_lifts",
    )

    guard_raised_q5 = False
    try:
        orc_q5 = TrackedMLEOracle(bent4, 4, 5, "g_q5")
        eval_sg_at_poles_diagonal_lagrange(orc_q5, (1, 1, 1, 1))
    except ValueError:
        guard_raised_q5 = True
    check(guard_raised_q5, "thm1_diagonal_lagrange_rejects_q_lt_k_plus_2")

    bertrand_witnesses = {}
    for n_b in range(1, 7):
        lo_b = 2 * isqrt(1 << (3 * n_b))
        hi_b = 2 * lo_b
        q_found = None
        for cand_q in range(lo_b + 1, hi_b):
            if is_prime_int(cand_q):
                q_found = cand_q
                break
        if q_found is None:
            raise RuntimeError(f"BERTRAND_INTERVAL_EMPTY_n{n_b}")
        bertrand_witnesses[n_b] = q_found
    check(
        len(bertrand_witnesses) == 6 and bertrand_witnesses[3] == 47,
        "thm4_bertrand_compatible_prime_interval_all_n1_to_6",
    )

    f4_nonbent = list(bent4)
    f4_nonbent[0] = -f4_nonbent[0]
    f4_nonbent[5] = -f4_nonbent[5]
    f4_nonbent = tuple(f4_nonbent)
    z_nb4 = exact_forrelation_sum_int(f4_nonbent, bent4)
    f4_no = make_deterministic_pm1(4, 303)
    g4_no = make_deterministic_pm1(4, 404)
    z_no4 = exact_forrelation_sum_int(f4_no, g4_no)
    check(z_nb4 == 48 and abs(z_no4) * 4 <= 64, "thm2_n4_nonbent_yes_3_4_and_no_le_1_4")

    f6_nonbent = list(bent6)
    for idx_fl in range(8):
        f6_nonbent[idx_fl] = -f6_nonbent[idx_fl]
    f6_nonbent = tuple(f6_nonbent)
    z_nb6 = exact_forrelation_sum_int(f6_nonbent, bent6)
    f6_no = make_deterministic_pm1(6, 505)
    g6_no = make_deterministic_pm1(6, 606)
    z_no6 = exact_forrelation_sum_int(f6_no, g6_no)
    check(z_nb6 == 384 and abs(z_no6) * 4 <= 512, "thm2_n6_nonbent_yes_3_4_and_no_le_1_4")

    ch4 = (7, 29, 83, 114)
    ch6 = (5, 41, 199, 402, 717, 998)
    for lbl, f_t, g_t, n_i, q_i, z_true, ch_i in (
        ("n4_bent_yes", bent4, bent4, 4, 131, z_bent4, ch4),
        ("n4_nonbent_yes", f4_nonbent, bent4, 4, 131, z_nb4, ch4),
        ("n4_no", f4_no, g4_no, 4, 131, z_no4, ch4),
        ("n6_bent_yes", bent6, bent6, 6, 1031, z_bent6, ch6),
        ("n6_nonbent_yes", f6_nonbent, bent6, 6, 1031, z_nb6, ch6),
        ("n6_no", f6_no, g6_no, 6, 1031, z_no6, ch6),
    ):
        res_h = run_forrelation_sumcheck_protocol(f_t, g_t, n_i, q_i, z_true % q_i, ch_i)
        check(
            res_h["accepted"]
            and res_h["rounds_completed"] == n_i
            and res_h["f_queries"] == 1
            and res_h["g_queries"] == 1
            and balanced_lift(z_true % q_i, q_i) == z_true,
            f"thm2_honest_sumcheck_{lbl}_n_rounds_2_queries",
        )

    f2 = (1, -1, 1, 1)
    g2 = (1, 1, -1, 1)
    z2_true = exact_forrelation_sum_int(f2, g2)
    q2 = 11
    false_claim2 = (z2_true + 1) % q2
    nonpoles_11 = tuple(r for r in range(q2) if r != 1)

    c_r1_acc = 0
    c_2r_acc = 0
    c_pole_acc = 0
    plan_r1 = {1: ("match_claim_roots", 2, 3)}
    plan_2r = {1: ("match_claim_roots", 2, 3), 2: ("match_claim_roots", 4, 5)}
    plan_pole = {1: ("match_claim_roots", 1, 2)}
    for r1 in nonpoles_11:
        for r2 in nonpoles_11:
            if run_forrelation_sumcheck_protocol(f2, g2, 2, q2, false_claim2, (r1, r2), plan_r1)["accepted"]:
                c_r1_acc += 1
            if run_forrelation_sumcheck_protocol(f2, g2, 2, q2, false_claim2, (r1, r2), plan_2r)["accepted"]:
                c_2r_acc += 1
            if run_forrelation_sumcheck_protocol(f2, g2, 2, q2, false_claim2, (r1, r2), plan_pole)["accepted"]:
                c_pole_acc += 1
    record_inner_witness(300)
    check(
        c_r1_acc == 20 and c_2r_acc == 36 and c_pole_acc == 10
        and Fraction(c_2r_acc, 100) <= Fraction(2 * 2, q2 - 1),
        "thm2_exhaustive_n2_q11_soundness_20_36_10_exact_vs_sz_bound",
    )

    for n_i, q_i, f_t, g_t, z_t, ch_i in (
        (4, 131, bent4, bent4, z_bent4, ch4),
        (6, 1031, bent6, bent6, z_bent6, ch6),
    ):
        for k_rnd in range(1, n_i + 1):
            inv2 = (q_i + 1) >> 1
            ch_use = list(ch_i)
            if ch_use[k_rnd - 1] == inv2:
                ch_use[k_rnd - 1] = (inv2 + 1) % q_i
                if ch_use[k_rnd - 1] == 1:
                    ch_use[k_rnd - 1] = 2
            res_c = run_forrelation_sumcheck_protocol(
                f_t, g_t, n_i, q_i, z_t % q_i, tuple(ch_use),
                cheat_plan={k_rnd: ("shift_keep_sum", 7)},
            )
            check(not res_c["accepted"], f"thm2_cheat_rejected_n{n_i}_round_{k_rnd}")
        bad_hits_r1 = 0
        for r1_try in range(q_i):
            if r1_try == 1:
                continue
            ch_try = (r1_try,) + ch_i[1:]
            res_b = run_forrelation_sumcheck_protocol(
                f_t, g_t, n_i, q_i, (z_t + 5) % q_i, ch_try,
                cheat_plan={1: ("match_claim_roots", 2, 3)},
            )
            if res_b["accepted"]:
                bad_hits_r1 += 1
        record_inner_witness(q_i - 1)
        check(bad_hits_r1 == 2, f"thm2_false_claim_exact_2_roots_in_Fq_minus_1_n{n_i}")

    # End-to-end simulation of the uniform U_n = floor(2^{3n/2}) verifier paired with exhaustive reference prover
    neg_bent4 = tuple(-v for v in bent4)
    ch4_67 = (3, 17, 29, 53)
    tau_half = FHALF
    u_bal_yes = simulate_uniform_un_forrelation_protocol(bent4, bent4, 4, 131, z_bent4 % 131, ch4, tau_half, "balanced", False)
    u_bal_nb = simulate_uniform_un_forrelation_protocol(f4_nonbent, bent4, 4, 131, z_nb4 % 131, ch4, tau_half, "balanced", False)
    u_bal_no = simulate_uniform_un_forrelation_protocol(f4_no, g4_no, 4, 131, z_no4 % 131, ch4, tau_half, "balanced", False)
    u_bal_neg_mag = simulate_uniform_un_forrelation_protocol(neg_bent4, bent4, 4, 131, (-z_bent4) % 131, ch4, tau_half, "balanced", False)
    u_bal_neg_sgn = simulate_uniform_un_forrelation_protocol(neg_bent4, bent4, 4, 131, (-z_bent4) % 131, ch4, tau_half, "balanced", True)
    u_bal_out_env = simulate_uniform_un_forrelation_protocol(bent4, bent4, 4, 131, 65 % 131, ch4, tau_half, "balanced", False)
    u_bal_nondiv4 = simulate_uniform_un_forrelation_protocol(bent4, bent4, 4, 131, 63 % 131, ch4, tau_half, "balanced", False)
    u_bal_cheat = simulate_uniform_un_forrelation_protocol(
        f4_no, g4_no, 4, 131, z_bent4 % 131, ch4, tau_half, "balanced", False, cheat_plan={1: ("shift_keep_sum", 3)}
    )
    u_d4_yes = simulate_uniform_un_forrelation_protocol(bent4, bent4, 4, 67, z_bent4 % 67, ch4_67, tau_half, "div4", True)
    u_d4_no = simulate_uniform_un_forrelation_protocol(f4_no, g4_no, 4, 67, z_no4 % 67, ch4_67, tau_half, "div4", True)
    u_d4_out_env = simulate_uniform_un_forrelation_protocol(bent4, bent4, 4, 67, 68 % 67, ch4_67, tau_half, "div4", True)
    # Small-n prime boundary regression: n=2, q=5 violates q > 2n+1 = 5 despite q > U_2/2 = 4; q=7 is valid
    n2_q5_rejected = False
    try:
        uniform_un_verifier_decode_and_check_claim(2, 5, 0, "div4")
    except RuntimeError:
        n2_q5_rejected = True
    n2_q7_ok, n2_q7_z0, n2_q7_u2 = uniform_un_verifier_decode_and_check_claim(2, 7, 8 % 7, "div4")
    check(
        u_bal_yes["accepted"] and u_bal_yes["z0"] == 64 and u_bal_yes["u_n"] == 64
        and u_bal_nb["accepted"] and u_bal_nb["z0"] == 48
        and (not u_bal_no["accepted"]) and u_bal_no["reason"] == "threshold_rejected"
        and u_bal_neg_mag["accepted"] and (not u_bal_neg_sgn["accepted"])
        and (not u_bal_out_env["accepted"]) and u_bal_out_env["reason"] == "invalid_decoded_claim"
        and (not u_bal_nondiv4["accepted"]) and u_bal_nondiv4["reason"] == "invalid_decoded_claim"
        and (not u_bal_cheat["accepted"]) and u_bal_cheat["reason"] == "sumcheck_rejected"
        and u_d4_yes["accepted"] and u_d4_yes["z0"] == 64
        and (not u_d4_no["accepted"]) and u_d4_no["reason"] == "threshold_rejected"
        and (not u_d4_out_env["accepted"]) and u_d4_out_env["reason"] == "invalid_decoded_claim"
        and n2_q5_rejected and n2_q7_ok and n2_q7_z0 == 8 and n2_q7_u2 == 8,
        "thm2_uniform_Un_protocol_simulation_balanced_div4_and_q_gt_2n1_boundary",
    )

    # Large-prime verifier-only polynomial-time regression at n = 80, q = M_127 = 2^127 - 1 (no truth table, no trial division)
    n_big = 80
    q_m127 = (1 << 127) - 1
    u_80 = 1 << 120
    z_big_yes = u_80
    z_big_neg = -u_80
    z_big_no = 1 << 118
    z_big_out = u_80 + 4
    z_big_bad4 = u_80 - 1
    v_b_yes, z_b_yes, u_b_chk = uniform_un_verifier_decode_and_check_claim(n_big, q_m127, z_big_yes % q_m127, "balanced")
    v_b_neg, z_b_neg, _ = uniform_un_verifier_decode_and_check_claim(n_big, q_m127, z_big_neg % q_m127, "balanced")
    v_b_no, z_b_no, _ = uniform_un_verifier_decode_and_check_claim(n_big, q_m127, z_big_no % q_m127, "balanced")
    v_b_out, _, _ = uniform_un_verifier_decode_and_check_claim(n_big, q_m127, z_big_out % q_m127, "balanced")
    v_b_bad4, _, _ = uniform_un_verifier_decode_and_check_claim(n_big, q_m127, z_big_bad4 % q_m127, "balanced")
    v_d_yes, z_d_yes, _ = uniform_un_verifier_decode_and_check_claim(n_big, q_m127, z_big_yes % q_m127, "div4")
    v_d_neg, z_d_neg, _ = uniform_un_verifier_decode_and_check_claim(n_big, q_m127, z_big_neg % q_m127, "div4")
    even_q_rejected = False
    try:
        uniform_un_verifier_decode_and_check_claim(n_big, q_m127 + 1, 0, "balanced")
    except RuntimeError:
        even_q_rejected = True
    record_inner_witness(8)
    check(
        u_b_chk == u_80
        and v_b_yes and z_b_yes == z_big_yes and uniform_un_verifier_decide_threshold(z_b_yes, n_big, tau_half, signed=False)
        and v_b_neg and z_b_neg == z_big_neg
        and uniform_un_verifier_decide_threshold(z_b_neg, n_big, tau_half, signed=False)
        and (not uniform_un_verifier_decide_threshold(z_b_neg, n_big, tau_half, signed=True))
        and v_b_no and z_b_no == z_big_no and (not uniform_un_verifier_decide_threshold(z_b_no, n_big, tau_half, signed=False))
        and (not v_b_out) and (not v_b_bad4)
        and v_d_yes and z_d_yes == z_big_yes
        and v_d_neg and z_d_neg == z_big_neg
        and even_q_rejected,
        "thm2_uniform_un_verifier_large_prime_n80_mersenne127_polytime",
    )

    records.append(
        f"M1|POLE:{pole_query_table}|B3:{b3_max},Q41_OK|BENT_WRAP_Q67:{lifted_bad_67}|EXH_N2_Q11:{c_r1_acc},{c_2r_acc},{c_pole_acc}"
    )
    return {
        "mobius_involution_checked": inv_checked,
        "pole_queries_n4_hyp_vs_lag": pole_query_table,
        "n6_all1_pole_hyp_vs_lag": (64, 7),
        "n3_exact_B3_and_q41_lift_ok": (b3_max, q41_all_lift),
        "bent_n4_z": z_bent4,
        "bent_n4_q67_balanced_wrap_vs_4Z_lift": (lifted_bad_67, div4_cands_67[0]),
        "bent_n4_q131_lift": lifted_good_131,
        "bent_n6_z": z_bent6,
        "n2_q11_exhaustive_cheat_counts": {
            "r1_two_roots_20_of_100": c_r1_acc,
            "two_round_optimal_36_of_100": c_2r_acc,
            "pole_root_weak_10_of_100": c_pole_acc,
        },
        "sumcheck_verifier_queries_per_run": (1, 1),
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 2: PROVER-COMPLEXITY WALL, LARGE-FIELD BPP^{O~} COLLAPSE & AVG-MAX AUDIT
# ===========================================================================

def _honest_round_k_p0_direct(f_tbl, g_tbl, n, q, r_prefix):
    """Exact honest sumcheck message P_k(0) = sum_{z in {0,1}^{n-k}} f~(r_{<k}, 0, z) S_g(r_{<k}, 0, z) mod q."""
    k = len(r_prefix) + 1
    m = n - k
    w_g = walsh_hadamard_int(g_tbl)
    cur_f = [v % q for v in f_tbl]
    cur_sg = [v % q for v in w_g]
    for r_j in r_prefix:
        r_m = r_j % q
        one_m_r = (1 - r_m) % q
        half = len(cur_f) >> 1
        cur_f = [(one_m_r * cur_f[i] + r_m * cur_f[i + half]) % q for i in range(half)]
        cur_sg = [(one_m_r * cur_sg[i] + r_m * cur_sg[i + half]) % q for i in range(half)]
    half_k = len(cur_f) >> 1
    if half_k != (1 << m):
        raise RuntimeError("P_K_0_SIZE_MISMATCH")
    acc = 0
    for z in range(half_k):
        acc = (acc + cur_f[z] * cur_sg[z]) % q
    return acc


def _wt3_mod3(vec):
    """Number of coordinates != 0 mod 3."""
    cnt = 0
    for v in vec:
        if (v % 3) != 0:
            cnt += 1
    return cnt


def _exact_rho3_matrix_and_dual_purity(m):
    """Compute exact 3^M-term dual purity Tr(rho_3^2) and explicit 2^M x 2^M matrix for m <= 2."""
    M = 1 << m
    total_3m = int_pow(3, M)
    num_acc = 0
    for code in range(total_3m):
        tmp = code
        delta = [0] * M
        wt_d = 0
        for idx in range(M):
            digit = tmp % 3
            tmp //= 3
            if digit == 1:
                delta[idx] = 1
                wt_d += 1
            elif digit == 2:
                delta[idx] = -1
                wt_d += 1
        hd = walsh_hadamard_int(delta)
        wt3 = _wt3_mod3(hd)
        shift = 3 * M - wt_d - 2 * wt3
        num_acc += (1 << shift)
    dual_purity = Fraction(num_acc, 1 << (4 * M))
    record_inner_witness(total_3m)

    direct_info = None
    if m <= 2:
        dim = 1 << M
        rho = [[F0] * dim for _ in range(dim)]
        for b_int in range(dim):
            b_vec = [(b_int >> j) & 1 for j in range(M)]
            for bp_int in range(dim):
                bp_vec = [(bp_int >> j) & 1 for j in range(M)]
                diff = [b_vec[j] - bp_vec[j] for j in range(M)]
                hd = walsh_hadamard_int(diff)
                wt3 = _wt3_mod3(hd)
                sign = -1 if (wt3 & 1) == 1 else 1
                rho[b_int][bp_int] = Fraction(sign, 1 << (M + wt3))
        tr_rho = mat_trace_frac(rho)
        dir_purity = F0
        for i in range(dim):
            for j in range(dim):
                dir_purity += rho[i][j] * rho[i][j]
        psd_ok, pivs = ldl_check_psd_or_spd(rho, strict_spd=False)
        direct_info = {
            "dim": dim,
            "trace": tr_rho,
            "direct_purity": dir_purity,
            "psd_ok": psd_ok,
            "rank_nonzero_pivots": sum(1 for p in pivs if p > F0),
        }
    return dual_purity, direct_info


def _build_bent_orbit_forrelation_ensemble_n4():
    """Exact 512-parameter bent-orbit Forrelation multiset on n = 4 (32 distinct pairs, mult 16)."""
    g0 = make_canonical_bent_pm1(4)
    ensemble = []
    for s in (1, -1):
        for a in range(16):
            for b in range(16):
                g_tbl = tuple(
                    s * (-1 if bit_parity(b & y) else 1) * g0[y ^ a]
                    for y in range(16)
                )
                f_tbl = tuple(
                    s * (-1 if bit_parity(a & (x ^ b)) else 1) * g0[x ^ b]
                    for x in range(16)
                )
                ensemble.append((f_tbl, g_tbl))
    return tuple(ensemble)


def run_module_2_prover_wall_bpp_collapse_avgmax():
    set_section("M2_LARGE_FIELD_BPP_PROVER_WALL_AVGMAX")
    records = []

    n_c = 4
    q_c = 131
    f_arb = make_deterministic_pm1(n_c, 777)
    r_pref = (5, 19)

    g_ones = (1,) * (1 << n_c)
    p3_0_dir_ones = _honest_round_k_p0_direct(f_arb, g_ones, n_c, q_c, r_pref)
    f_orc_c1 = TrackedMLEOracle(f_arb, n_c, q_c, "f~_ctrl1")
    scale_ones = (1 << (n_c - 3 + 1)) % q_c
    for r_j in r_pref:
        scale_ones = (scale_ones * ((2 - 2 * r_j) % q_c)) % q_c
    p3_0_1q_ones = (scale_ones * f_orc_c1.query(r_pref + (0, 0))) % q_c
    check(
        p3_0_1q_ones == p3_0_dir_ones and f_orc_c1.query_count == 1,
        "thm4_neg_ctrl_fixed_g_equiv_1_collapses_to_1_query",
    )

    a_char = 0b0101
    g_char = tuple(-1 if bit_parity(a_char & y) else 1 for y in range(1 << n_c))
    p3_0_dir_char = _honest_round_k_p0_direct(f_arb, g_char, n_c, q_c, r_pref)
    f_orc_c2 = TrackedMLEOracle(f_arb, n_c, q_c, "f~_ctrl2")
    a_bits = int_to_bits_msb(a_char, n_c)
    scale_char = 1
    for j in range(2):
        fac = (2 * r_pref[j]) % q_c if a_bits[j] == 1 else (2 - 2 * r_pref[j]) % q_c
        scale_char = (scale_char * fac) % q_c
    scale_char = (scale_char * 4) % q_c
    p3_0_1q_char = (scale_char * f_orc_c2.query(r_pref + (0, a_bits[3]))) % q_c
    check(
        p3_0_1q_char == p3_0_dir_char and f_orc_c2.query_count == 1,
        "thm4_neg_ctrl_fixed_character_g_collapses_to_1_query",
    )

    embed_ok = 0
    for n_e, q_e in ((4, 131), (5, 521)):
        for k_e in range(1, n_e):
            m_e = n_e - k_e
            alpha = make_deterministic_pm1(m_e, 1000 + 17 * n_e + k_e)
            beta = make_deterministic_pm1(m_e, 2000 + 31 * n_e + k_e)
            f_ext = tuple(alpha[x & ((1 << m_e) - 1)] for x in range(1 << n_e))
            g_ext = tuple(beta[y & ((1 << m_e) - 1)] for y in range(1 << n_e))
            r_pre = tuple((3 + 7 * j) % q_e for j in range(k_e - 1))
            p_k_0 = _honest_round_k_p0_direct(f_ext, g_ext, n_e, q_e, r_pre)
            c_scale = 2
            for r_j in r_pre:
                c_scale = (c_scale * ((2 - 2 * r_j) % q_e)) % q_e
            rec_z_mod = (p_k_0 * mod_inv(c_scale, q_e)) % q_e
            rec_z_int = balanced_lift(rec_z_mod, q_e)
            true_z = exact_forrelation_sum_int(alpha, beta)
            if rec_z_int != true_z or (rec_z_int % 3) != (true_z % 3):
                raise RuntimeError("BILINEAR_EMBEDDING_MISMATCH")
            embed_ok += 1
    record_inner_witness(embed_ok)
    check(embed_ok == 7, "thm4_bilinear_embedding_exact_all_rounds_n4_and_n5")

    pur_m1, info_m1 = _exact_rho3_matrix_and_dual_purity(1)
    pur_m2, info_m2 = _exact_rho3_matrix_and_dual_purity(2)
    pur_m3, _ = _exact_rho3_matrix_and_dual_purity(3)
    check(
        info_m1["trace"] == F1 and info_m1["psd_ok"]
        and info_m1["direct_purity"] == pur_m1
        and pur_m1 == Fraction(11, 32) and pur_m1 < fpow(Fraction(3, 4), 2),
        "thm4_rho3_m1_exact_4x4_psd_purity_11_32_lt_9_16",
    )
    check(
        info_m2["trace"] == F1 and info_m2["psd_ok"]
        and info_m2["direct_purity"] == pur_m2
        and pur_m2 < fpow(Fraction(3, 4), 4),
        "thm4_rho3_m2_exact_16x16_psd_purity_lt_81_256",
    )
    check(
        pur_m3 < fpow(Fraction(3, 4), 8),
        "thm4_rho3_m3_exact_6561term_dual_purity_lt_3_4_pow8",
    )

    r_amp = 81
    tail_num = 0
    for j in range(41, 82):
        tail_num += binom_int(r_amp, j) * (1 << (r_amp - j))
    eps_81 = Fraction(tail_num, int_pow(3, r_amp))
    check(eps_81 < Fraction(1, 1000), "thm4_exact_binomial_R81_tail_lt_1_1000")
    check(fpow(Fraction(4, 3), 5) > Fraction(4, 1), "thm4_exact_log2_4_3_gt_2_5")
    check(3 * 324 * eps_81 < F1, "thm4_exact_trace_dist_delta_lt_1_18")
    check(
        Fraction(2, 5) - Fraction(1, 9) == Fraction(13, 45)
        and Fraction(13, 45) > Fraction(1, 4),
        "thm4_exact_entropy_margin_gt_1_4",
    )

    # Sharp Negative Control 1: One-query truth-table packing over oversized prime q = 521 > 2^8
    q_pack = 521
    check(is_prime_int(q_pack) and q_pack > 256, "thm4_packing_prime_521_gt_256")
    t_pack = tuple(1 << (1 << (2 - j)) for j in range(3))
    z_pack = tuple((t_j * mod_inv((1 + t_j) % q_pack, q_pack)) % q_pack for t_j in t_pack)
    scale_pack = 1
    for t_j in t_pack:
        scale_pack = (scale_pack * ((1 + t_j) % q_pack)) % q_pack
    packed_outputs = set()
    pack_exact_ok = True
    for tt_int in range(256):
        o_tbl = tuple((tt_int >> x) & 1 for x in range(8))
        orc_pk = TrackedMLEOracle(o_tbl, 3, q_pack, "O~_pack")
        v_pk = (orc_pk.query(z_pack) * scale_pack) % q_pack
        if orc_pk.query_count != 1 or v_pk != tt_int:
            pack_exact_ok = False
            break
        packed_outputs.add(v_pk)
    record_inner_witness(256)
    check(
        pack_exact_ok and len(packed_outputs) == 256,
        "thm4_neg_ctrl_1query_truth_table_packing_all_256_tables_n3_q521",
    )

    # Exhaustive Diagonal Mobius-Walsh recovery for large primes q > 2^{n+1}
    diag_total_pts = 0
    diag_max_q = {}
    for n_d, q_d in ((4, 37), (5, 67), (6, 131)):
        f_d = make_deterministic_pm1(n_d, 800 + n_d)
        w_f_true = walsh_hadamard_int(f_d)
        max_q_seen = 0
        for a_int in range(1 << n_d):
            a_bits = int_to_bits_msb(a_int, n_d)
            orc_d = TrackedMLEOracle(f_d, n_d, q_d, "f~_diag")
            w_mod = eval_sg_at_poles_diagonal_lagrange(orc_d, a_bits)
            w_lift = balanced_lift(w_mod, q_d)
            if w_lift != w_f_true[a_int]:
                raise RuntimeError(f"DIAG_WALSH_MISMATCH_n{n_d}_a{a_int}")
            expected_q = 1 if a_int == 0 else (a_int.bit_count() + 1)
            if orc_d.query_count != expected_q:
                raise RuntimeError("DIAG_WALSH_QUERY_COUNT_MISMATCH")
            if orc_d.query_count > max_q_seen:
                max_q_seen = orc_d.query_count
            diag_total_pts += 1
        diag_max_q[n_d] = max_q_seen
    record_inner_witness(diag_total_pts)
    check(
        diag_total_pts == 16 + 32 + 64
        and diag_max_q == {4: 5, 5: 6, 6: 7},
        "thm3_exhaustive_diagonal_mobius_walsh_all_2pown_n4_5_6",
    )

    bent4 = make_canonical_bent_pm1(4)
    bent6 = make_canonical_bent_pm1(6)
    f4_no = make_deterministic_pm1(4, 303)
    g4_no = make_deterministic_pm1(4, 404)
    for lbl, n_v, f_v, g_v in (
        ("n4_bent_yes", 4, bent4, bent4),
        ("n4_no", 4, f4_no, g4_no),
        ("n6_bent_yes", 6, bent6, bent6),
    ):
        N_v = 1 << n_v
        w_f = walsh_hadamard_int(f_v)
        z_samples = [w_f[a] * g_v[a] for a in range(N_v)]
        mean_z = Fraction(sum(z_samples), N_v)
        sec_mom_z = Fraction(sum(v * v for v in z_samples), N_v)
        phi_sq = fdiv(mean_z * mean_z, N_v)
        e_y_sq = fdiv(sec_mom_z, N_v)
        var_y = e_y_sq - phi_sq
        true_z = exact_forrelation_sum_int(f_v, g_v)
        check(
            mean_z == Fraction(true_z, N_v)
            and e_y_sq == F1
            and var_y == F1 - phi_sq
            and var_y <= F1,
            f"thm3_bpp_estimator_exact_parseval_var_{lbl}",
        )

    for q_small, want_wrapped_mean in ((5, Fraction(-1, 4)), (7, Fraction(-3, 4))):
        w_b4 = walsh_hadamard_int(bent4)
        wrapped_vals = [balanced_lift(w_b4[a] % q_small, q_small) * bent4[a] for a in range(16)]
        wrapped_phi = Fraction(sum(wrapped_vals), 64)
        check(
            wrapped_phi == want_wrapped_mean and wrapped_phi < F0,
            f"thm3_small_field_q{q_small}_modular_wraparound_flips_bent_yes",
        )

    f3_no = make_deterministic_pm1(3, 901)
    g3_no = make_deterministic_pm1(3, 902)
    f3_yes = (1, -1, -1, -1, -1, -1, -1, -1)
    g3_yes = (-1, 1, 1, 1, 1, 1, 1, 1)
    rad_summary = {}
    for r_lbl, f3_cur, g3_cur in (("no", f3_no, g3_no), ("yes_B3_20", f3_yes, g3_yes)):
        wg3 = walsh_hadamard_int(g3_cur)
        sum_r = 0
        sum_r2 = 0
        sum_x4_num = 0
        sum_y4_num = 0
        sum_clip_err_num = 0
        sum_quant2_err_num = 0
        sum_quant3_err_num = 0
        sum_q2_total_err_num = 0
        sum_q2_est_num = 0
        sum_q3_est_num = 0
        for s_mask in range(256):
            ip_f = 0
            ip_wg = 0
            for x in range(8):
                sx = -1 if ((s_mask >> x) & 1) else 1
                ip_f += f3_cur[x] * sx
                ip_wg += wg3[x] * sx
            r_val = ip_f * ip_wg
            sum_r += r_val
            sum_r2 += r_val * r_val
            sum_x4_num += int_pow(ip_f, 4)
            sum_y4_num += int_pow(ip_wg, 4)
            xb = 6 if ip_f > 6 else (-6 if ip_f < -6 else ip_f)
            # Illustrative finite quantizer rounds ties at +/-2 away from 0 to {-4, 0, +4}
            # (distinct from Theorem 3(3b)'s theoretical tie-toward-0 convention).
            if xb >= 2:
                xq2 = 4
            elif xb <= -2:
                xq2 = -4
            else:
                xq2 = 0
            xq3 = xb
            sum_clip_err_num += (ip_f - xb) * ip_wg
            sum_quant2_err_num += (xq2 - xb) * ip_wg
            sum_quant3_err_num += (xq3 - xb) * ip_wg
            sum_q2_total_err_num += (xq2 - ip_f) * ip_wg
            sum_q2_est_num += xq2 * ip_wg
            sum_q3_est_num += xq3 * ip_wg
        record_inner_witness(256)
        z3_true = exact_forrelation_sum_int(f3_cur, g3_cur)
        phi3_sq = Fraction(z3_true * z3_true, 512)
        e_rad_sq = Fraction(sum_r2, 256 * 512)
        var_rad_cur = e_rad_sq - phi3_sq
        e_x4_cur = Fraction(sum_x4_num, 256 * 64)
        e_y4_cur = Fraction(sum_y4_num, 256 * 4096)
        clip_bias_sq_cur = Fraction(sum_clip_err_num * sum_clip_err_num, 256 * 256 * 512)
        q2_bias_sq_cur = Fraction(sum_quant2_err_num * sum_quant2_err_num, 256 * 256 * 512)
        q2_total_bias_sq_cur = Fraction(sum_q2_total_err_num * sum_q2_total_err_num, 256 * 256 * 512)
        q3_bias_sq_cur = Fraction(sum_quant3_err_num * sum_quant3_err_num, 256 * 256 * 512)
        q2_mean_sq_cur = Fraction(sum_q2_est_num * sum_q2_est_num, 256 * 256 * 512)
        q3_mean_sq_cur = Fraction(sum_q3_est_num * sum_q3_est_num, 256 * 256 * 512)
        check(
            Fraction(sum_r, 256) == Fraction(z3_true, 1)
            and var_rad_cur <= F1 + phi3_sq
            and e_x4_cur <= Fraction(3, 1) and e_y4_cur <= Fraction(3, 1)
            and clip_bias_sq_cur <= Fraction(2, 3)
            and q2_bias_sq_cur <= FHALF
            and q2_total_bias_sq_cur <= FHALF
            and q3_bias_sq_cur == F0,
            f"thm3_exhaustive_256_clipped_quantized_rademacher_{r_lbl}",
        )
        rad_summary[r_lbl] = {
            "z": z3_true,
            "sum_orig": sum_r,
            "sum_clip": sum_r - sum_clip_err_num,
            "sum_q2": sum_q2_est_num,
            "var": str(var_rad_cur),
            "e_x4": str(e_x4_cur),
            "e_y4": str(e_y4_cur),
            "clip_bias_sq": str(clip_bias_sq_cur),
            "q2_inc_bias_sq_vs_clip": str(q2_bias_sq_cur),
            "q2_total_bias_sq_vs_orig": str(q2_total_bias_sq_cur),
            "q2_mean_sq": str(q2_mean_sq_cur),
            "q3_mean_sq": str(q3_mean_sq_cur),
        }
    check(
        rad_summary["no"]["z"] == 0
        and rad_summary["no"]["var"] == "3/4"
        and rad_summary["no"]["e_x4"] == "11/4"
        and rad_summary["no"]["e_y4"] == "5/2"
        and rad_summary["no"]["clip_bias_sq"] == "0"
        and rad_summary["no"]["q2_inc_bias_sq_vs_clip"] == "0"
        and rad_summary["no"]["q2_total_bias_sq_vs_orig"] == "0"
        and rad_summary["no"]["q2_mean_sq"] == "0"
        and rad_summary["yes_B3_20"]["z"] == 20
        and rad_summary["yes_B3_20"]["sum_orig"] == 5120
        and rad_summary["yes_B3_20"]["sum_clip"] == 5040
        and rad_summary["yes_B3_20"]["sum_q2"] == 5600
        and rad_summary["yes_B3_20"]["var"] == "49/32"
        and rad_summary["yes_B3_20"]["e_x4"] == "11/4"
        and rad_summary["yes_B3_20"]["e_y4"] == "37/16"
        and rad_summary["yes_B3_20"]["clip_bias_sq"] == "25/131072"
        and rad_summary["yes_B3_20"]["q2_inc_bias_sq_vs_clip"] == "1225/131072"
        and rad_summary["yes_B3_20"]["q2_total_bias_sq_vs_orig"] == "225/32768"
        and rad_summary["yes_B3_20"]["q2_mean_sq"] == "30625/32768",
        "thm3_exact_rademacher_table_receipts_and_yes_vs_no_gap",
    )
    var_rad = rad_summary["no"]["var"]
    clip_bias_sq = rad_summary["yes_B3_20"]["clip_bias_sq"]
    q2_bias_sq = rad_summary["yes_B3_20"]["q2_inc_bias_sq_vs_clip"]
    q2_total_bias_sq = rad_summary["yes_B3_20"]["q2_total_bias_sq_vs_orig"]

    var_3fold = {}
    for n_3f in (4, 5, 6):
        N_3f = 1 << n_3f
        f_one = (1,) * N_3f
        f_mid = make_deterministic_pm1(n_3f, 950 + n_3f)
        w1 = walsh_hadamard_int(f_one)
        y3_vals = [Fraction(w1[y] * f_mid[y] * w1[y], N_3f) for y in range(N_3f)]
        mean_y3 = fdiv(sum(y3_vals, F0), N_3f)
        sec_y3 = fdiv(sum((v * v for v in y3_vals), F0), N_3f)
        v_y3 = sec_y3 - mean_y3 * mean_y3
        check(
            mean_y3 == Fraction(f_mid[0], 1) and v_y3 == Fraction(N_3f - 1, 1),
            f"thm3_3fold_single_coord_var_2pown_minus_1_n{n_3f}",
        )
        var_3fold[n_3f] = frac_to_exact_int(v_y3)

    # Finite Avg-Max & Smooth-Convex L_4 Sandwich Audit (Proposition 1)
    ens_bent = _build_bent_orbit_forrelation_ensemble_n4()
    mult_map = {}
    for pair_fg in ens_bent:
        mult_map[pair_fg] = mult_map.get(pair_fg, 0) + 1
    unique_bent = tuple(mult_map.keys())
    check(
        len(ens_bent) == 512
        and len(unique_bent) == 32
        and all(cnt == 16 for cnt in mult_map.values()),
        "prop1_bent_orbit_512_param_multiset_on_32_distinct_pairs_mult_16",
    )

    all_phi_1 = True
    for f_e, g_e in unique_bent:
        if exact_forrelation_sum_int(f_e, g_e) != 64:
            all_phi_1 = False
            break
    record_inner_witness(32)
    check(all_phi_1, "prop1_bent_orbit_exact_phi_eq_1_all_32_distinct_pairs")

    cov_ok = True
    for x in range(16):
        if sum(f_e[x] for f_e, _ in unique_bent) != 0:
            cov_ok = False
        if sum(g_e[x] for _, g_e in unique_bent) != 0:
            cov_ok = False
        for xp in range(16):
            ff = sum(f_e[x] * f_e[xp] for f_e, _ in unique_bent)
            gg = sum(g_e[x] * g_e[xp] for _, g_e in unique_bent)
            fg = sum(f_e[x] * g_e[xp] for f_e, g_e in unique_bent)
            want_diag = 32 if x == xp else 0
            want_fg = -8 if bit_parity(x & xp) else 8
            if ff != want_diag or gg != want_diag or fg != want_fg:
                cov_ok = False
    record_inner_witness(256)
    check(cov_ok, "prop1_bent_orbit_exact_ideal_forrelation_covariance_all_256_pairs")

    avgmax_stats = {}
    for M_br in (1, 2, 3, 4):
        acc_bent_num = 0
        sum_quad_bent = 0
        for f_e, g_e in unique_bent:
            for grp in range(4):
                bits_m = []
                for m_idx in range(M_br):
                    x_p = grp * 4 + m_idx
                    y_p = grp * 4 + m_idx
                    sign_xy = -1 if bit_parity(x_p & y_p) else 1
                    bits_m.append(1 if (f_e[x_p] * g_e[y_p] == sign_xy) else 0)
                if 1 in bits_m:
                    acc_bent_num += 1
                s1 = sum(bits_m)
                sum_quad_bent += s1 * s1
        record_inner_witness(32)
        p_bent = Fraction(acc_bent_num, 32 * 4)
        # Enumerate all 2^M_br uniform bit tuples to certify uniform baseline 1 - 2^{-M_br}
        unif_hits_m = 0
        for bm in range(1 << M_br):
            if bm != 0:
                unif_hits_m += 1
        p_unif = Fraction(unif_hits_m, 1 << M_br)
        adv_exact = p_bent - p_unif
        s2_bent = Fraction(sum_quad_bent, 32 * 4 * M_br)
        s2_unif = Fraction(M_br + 1, 4)
        s2_gap = s2_bent - s2_unif
        avgmax_stats[M_br] = {
            "p_bent": p_bent,
            "p_unif": p_unif,
            "adv_exact": adv_exact,
            "s2_gap": s2_gap,
        }
        check(
            p_unif == F1 - Fraction(1, 1 << M_br)
            and abs(adv_exact) <= Fraction(1, 8)
            and abs(adv_exact) < FHALF,
            f"prop1_avgmax_M{M_br}_abs_adv_le_1_8_below_1q_bqp_half",
            "structural_probe",
        )
    check(
        avgmax_stats[1]["adv_exact"] == Fraction(1, 8)
        and avgmax_stats[2]["adv_exact"] == Fraction(1, 8)
        and avgmax_stats[3]["adv_exact"] == F0
        and avgmax_stats[4]["adv_exact"] == Fraction(-1, 16),
        "prop1_avgmax_exact_table_M1_to_M4",
    )

    ama_bent_sum = F0
    phi4_bent_sum = F0
    sandwich_ok = True
    for f_e, g_e in unique_bent:
        for grp in range(4):
            v_br = []
            for br in (0, 1):
                hits = 0
                for j_loc in (0, 1):
                    idx_p = grp * 4 + br * 2 + j_loc
                    sign_p = -1 if bit_parity(idx_p & idx_p) else 1
                    if f_e[idx_p] * g_e[idx_p] == sign_p:
                        hits += 1
                v_br.append(Fraction(hits, 2))
            mx = v_br[0] if v_br[0] >= v_br[1] else v_br[1]
            phi4 = fdiv(fpow(v_br[0], 4) + fpow(v_br[1], 4), 2)
            mx4 = fpow(mx, 4)
            if not (phi4 <= mx4 and mx4 <= 2 * phi4):
                sandwich_ok = False
            ama_bent_sum += mx
            phi4_bent_sum += phi4
    record_inner_witness(32)
    ama_bent = fdiv(ama_bent_sum, 32 * 4)
    # Genuine exhaustive enumeration of all 16 uniform 4-bit group tuples for depth-3 baseline
    ama_unif_sum = F0
    for bits4 in range(16):
        v0_u = Fraction(((bits4 >> 0) & 1) + ((bits4 >> 1) & 1), 2)
        v1_u = Fraction(((bits4 >> 2) & 1) + ((bits4 >> 3) & 1), 2)
        ama_unif_sum += v0_u if v0_u >= v1_u else v1_u
    ama_unif = fdiv(ama_unif_sum, 16)
    ama_adv = ama_bent - ama_unif
    check(
        sandwich_ok
        and ama_unif == Fraction(11, 16)
        and ama_bent == Fraction(5, 8)
        and ama_adv == Fraction(-1, 16)
        and abs(ama_adv) < Fraction(1, 4)
        and abs(ama_adv) < FHALF,
        "prop1_depth3_avgmaxavg_smooth_convex_L4_sandwich_and_adv_below_bqp",
    )

    # Direct exact rational 32-amplitude statevector simulation of Proposition 1's tagged 1-query quantum circuit:
    # Initial state |+>|+^4> -> 1 call to U_{f,g} -> ctrl-1 H^4 (transforming g) -> H on tag -> measure tag == |0>
    # Exact amplitudes on |0, y> and |1, y>: (4*f(y) +/- W_g(y)) / 32 (verbatim matching Proposition 1; also cross-checked
    # against the tag-0-controlled H^4 circuit (W_f(y) +/- 4*g(y)) / 32 differing by a final data-register Hadamard).
    def _eval_tagged_1q_forrelation_circuit_n4(f_t, g_t, ctrl_tag=1):
        p_acc = F0
        p_rej = F0
        if ctrl_tag == 1:
            wg_t = walsh_hadamard_int(g_t)
            for y_idx in range(16):
                amp0 = Fraction(4 * f_t[y_idx] + wg_t[y_idx], 32)
                amp1 = Fraction(4 * f_t[y_idx] - wg_t[y_idx], 32)
                p_acc += amp0 * amp0
                p_rej += amp1 * amp1
        else:
            wf_t = walsh_hadamard_int(f_t)
            for y_idx in range(16):
                amp0 = Fraction(wf_t[y_idx] + 4 * g_t[y_idx], 32)
                amp1 = Fraction(wf_t[y_idx] - 4 * g_t[y_idx], 32)
                p_acc += amp0 * amp0
                p_rej += amp1 * amp1
        return (p_acc, p_rej)

    bqp_circuit_ok = True
    bqp_bent_acc_sum = F0
    bqp_unif_acc_sum = F0
    for f_e, g_e in unique_bent:
        p0_y, p1_y = _eval_tagged_1q_forrelation_circuit_n4(f_e, g_e, ctrl_tag=1)
        p0_y_t0, p1_y_t0 = _eval_tagged_1q_forrelation_circuit_n4(f_e, g_e, ctrl_tag=0)
        neg_g_e = tuple(-v for v in g_e)
        p0_neg, p1_neg = _eval_tagged_1q_forrelation_circuit_n4(f_e, neg_g_e, ctrl_tag=1)
        p0_neg_t0, p1_neg_t0 = _eval_tagged_1q_forrelation_circuit_n4(f_e, neg_g_e, ctrl_tag=0)
        # Exact uniform average over independent g in {+-1}^16 for fixed f_e:
        # E_g[(4*f(y) + W_g(y))^2 / 1024] = (16*f(y)^2 + E_g[W_g(y)^2]) / 1024 = (16 + 16)/1024
        p_unif_f = sum((Fraction(16 * f_e[y_i] * f_e[y_i] + 16, 1024) for y_i in range(16)), F0)
        if not (
            p0_y + p1_y == F1
            and p0_neg + p1_neg == F1
            and p0_y == F1
            and p0_neg == F0
            and p0_y == p0_y_t0 and p1_y == p1_y_t0
            and p0_neg == p0_neg_t0 and p1_neg == p1_neg_t0
            and fdiv(p0_y + p0_neg, 2) == FHALF
            and p_unif_f == FHALF
        ):
            bqp_circuit_ok = False
            break
        bqp_bent_acc_sum += p0_y
        bqp_unif_acc_sum += p_unif_f
    record_inner_witness(32)
    bqp_1q_bent_acc = fdiv(bqp_bent_acc_sum, 32)
    bqp_1q_unif_acc = fdiv(bqp_unif_acc_sum, 32)
    bqp_1q_adv_exact = bqp_1q_bent_acc - bqp_1q_unif_acc
    check(
        bqp_circuit_ok and bqp_1q_bent_acc == F1 and bqp_1q_unif_acc == FHALF and bqp_1q_adv_exact == FHALF,
        "prop1_tagged_1query_quantum_circuit_tag1_exact_statevector_and_tag0_equiv_adv_half",
    )

    p1q_bent = Fraction(sum(1 for f_e, _ in unique_bent if f_e[0] == 1), 32)
    check(p1q_bent == FHALF, "prop1_1query_classical_boolean_point_zero_advantage")

    # Canonical-MLE scope regression: 1 query at midpoint z = (19,19,19,19) mod 37 yields adv 3095/4096 > 1/2
    inv2_37 = mod_inv(2, 37)
    z_mid_37 = (inv2_37, inv2_37, inv2_37, inv2_37)
    mle_mid_ok = True
    for f_e, _ in unique_bent:
        orc_mid = TrackedMLEOracle(f_e, 4, 37, "bent_mid")
        val_mid = orc_mid.query(z_mid_37)
        lifted_sum = balanced_lift((16 * val_mid) % 37, 37)
        if orc_mid.query_count != 1 or lifted_sum != sum(f_e) or abs(lifted_sum) != 4:
            mle_mid_ok = False
            break
    unif_sum_pm4_cnt = sum(1 for m16 in range(65536) if popcount(m16) in (6, 10))
    p_unif_pm4 = Fraction(unif_sum_pm4_cnt, 65536)
    adv_mle_mid = F1 - p_unif_pm4
    record_inner_witness(32)
    check(
        inv2_37 == 19
        and mle_mid_ok
        and unif_sum_pm4_cnt == 2 * binom_int(16, 6)
        and p_unif_pm4 == Fraction(1001, 4096)
        and adv_mle_mid == Fraction(3095, 4096)
        and adv_mle_mid > FHALF,
        "prop1_canonical_mle_midpoint_1query_adv_3095_4096_exceeds_bqp_half",
        "structural_probe",
    )

    records.append(
        f"M2|PUR:{pur_m1},{pur_m2},{pur_m3}|PACK256_OK|RAD:{var_rad},{clip_bias_sq},{q2_bias_sq},{q2_total_bias_sq}|3FOLD:{var_3fold}|BENT32:{avgmax_stats[1]['adv_exact']},{avgmax_stats[2]['adv_exact']},{avgmax_stats[3]['adv_exact']},{avgmax_stats[4]['adv_exact']}|AMA:{ama_adv}|BQP1Q:{bqp_1q_adv_exact}|MLEMID:{adv_mle_mid}"
    )
    return {
        "single_oracle_collapse_queries": (1, 1),
        "bilinear_embeddings_verified": embed_ok,
        "rho3_exact_purities": {
            "m1_M2": str(pur_m1),
            "m2_M4": str(pur_m2),
            "m3_M8": str(pur_m3),
        },
        "r81_binomial_tail_lt_1_1000": True,
        "packing_1query_n3_q521_tables": len(packed_outputs),
        "diagonal_mobius_walsh_max_queries": diag_max_q,
        "small_field_wrap_neg_ctrl_q5_q7": True,
        "rademacher_bpp_cc_n3": rad_summary,
        "three_fold_worst_case_variances": var_3fold,
        "bent_orbit_multiset_vs_distinct": {"param_evals": 512, "distinct_pairs": 32, "uniform_mult": 16},
        "avgmax_n4_bent_orbit_advantages": {
            f"M={m_k}": str(avgmax_stats[m_k]["adv_exact"]) for m_k in (1, 2, 3, 4)
        },
        "depth3_avgmaxavg_adv_exact": str(ama_adv),
        "bqp_1query_advantage_n4": str(bqp_1q_adv_exact),
        "canonical_mle_midpoint_1query_adv_n4_q37": str(adv_mle_mid),
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 3: SMALL-FIELD CRT, BLOCK-PRODUCT BOUND, & RAZBOROV-SMOLENSKY LOWER BOUND
# ===========================================================================

def _first_crt_primes_above(min_prime, target_product):
    """Select the first r primes >= min_prime whose product strictly exceeds target_product."""
    primes = []
    prod = 1
    cand = min_prime
    while prod <= target_product:
        if is_prime_int(cand):
            primes.append(cand)
            prod *= cand
        cand += 1
    return (tuple(primes), prod)


def _exact_walsh_via_crt_oracles(f_oracles, mask_bits, parity_aware=False):
    """Recover exact signed integer W_f(mask) via small-prime Diagonal Mobius-Walsh + CRT."""
    residues = []
    moduli = []
    for orc in f_oracles:
        residues.append(eval_sg_at_poles_diagonal_lagrange(orc, mask_bits))
        moduli.append(orc.q)
    res_Q, Q = crt_combine(residues, moduli)
    if parity_aware:
        return parity_aware_even_lift(res_Q, Q)
    return balanced_lift(res_Q, Q)


def run_module_3_small_field_crt_and_rs_bound():
    set_section("M3_SMALL_FIELD_CRT_AND_RS_LOWER_BOUND")
    records = []

    crt_scaling = {}
    all_linear_bound = True
    # Check small-dimension balanced (Q > 2^{n+1}) vs parity-aware (Q > 2^n) stopping primes at n = 1, 2
    bal_n1_ps, bal_n1_prod = _first_crt_primes_above(3, 1 << 2)
    bal_n2_ps, bal_n2_prod = _first_crt_primes_above(4, 1 << 3)
    par_n1_ps, par_n1_prod = _first_crt_primes_above(3, 1 << 1)
    par_n2_ps, par_n2_prod = _first_crt_primes_above(4, 1 << 2)
    small_n_both_ok = (
        bal_n1_ps == (3, 5) and bal_n1_prod == 15 > 4 and bal_n1_ps[-1] <= 6
        and bal_n2_ps == (5, 7) and bal_n2_prod == 35 > 8 and bal_n2_ps[-1] <= 9
        and par_n1_ps == (3,) and par_n1_prod == 3 > 2 and par_n1_ps[-1] <= 6
        and par_n2_ps == (5,) and par_n2_prod == 5 > 4 and par_n2_ps[-1] <= 9
    )
    for n_s in range(3, 121):
        ps_s, prod_s = _first_crt_primes_above(n_s + 2, 1 << (n_s + 1))
        ps_p, prod_p = _first_crt_primes_above(n_s + 2, 1 << n_s)
        if (
            ps_s[-1] > 3 * n_s or prod_s <= (1 << (n_s + 1))
            or ps_p[-1] > 3 * n_s or prod_p <= (1 << n_s)
        ):
            all_linear_bound = False
            break
        if n_s in (4, 6, 8, 10, 20, 40, 80, 120):
            crt_scaling[n_s] = (len(ps_s), ps_s[0], ps_s[-1])
    record_inner_witness(4 + 118)
    check(
        small_n_both_ok
        and all_linear_bound
        and crt_scaling[4] == (2, 7, 11)
        and crt_scaling[6] == (2, 11, 13)
        and crt_scaling[8] == (3, 11, 17)
        and crt_scaling[10] == (3, 13, 19)
        and crt_scaling[20] == (5, 23, 41)
        and crt_scaling[40] == (8, 43, 73)
        and crt_scaling[80] == (12, 83, 139)
        and crt_scaling[120] == (17, 127, 211),
        "thm3_crt_linear_prime_ceiling_le_3n_all_n_3_to_120_and_n1_n2_bal_vs_par",
    )

    crt_live = {}
    for n_c, primes_c in ((4, (7, 11)), (6, (11, 13)), (8, (11, 13, 17))):
        N_c = 1 << n_c
        Q_c = 1
        for p in primes_c:
            check(is_prime_int(p) and p >= n_c + 2, f"thm3_crt_prime_{p}_valid_for_n{n_c}")
            Q_c *= p
        check(Q_c > (1 << (n_c + 1)), f"thm3_crt_prod_exceeds_2pown1_n{n_c}")

        f_bent = make_canonical_bent_pm1(n_c)
        w_bent_true = walsh_hadamard_int(f_bent)
        g_bent = tuple(1 if v > 0 else -1 for v in w_bent_true)

        f_rand = make_deterministic_pm1(n_c, 700 + n_c)
        g_rand = make_deterministic_pm1(n_c, 800 + n_c)
        w_rand_true = walsh_hadamard_int(f_rand)

        for tag, f_t, g_t, w_t in (
            ("bent_yes", f_bent, g_bent, w_bent_true),
            ("pseudorand", f_rand, g_rand, w_rand_true),
        ):
            orcs_bal = [TrackedMLEOracle(f_t, n_c, p, f"f~_{p}") for p in primes_c]
            if n_c <= 6:
                test_masks = list(range(N_c))
                expected_mask_cnt = N_c
            else:
                test_masks = sorted(
                    {0, N_c - 1}
                    | {1 << b for b in range(n_c)}
                    | {(N_c - 1) ^ (1 << b) for b in range(n_c)}
                    | {idx * 17 % N_c for idx in range(16)}
                )
                expected_mask_cnt = 32
            exact_ok = (len(test_masks) == expected_mask_cnt and len(set(test_masks)) == expected_mask_cnt)
            max_q_per_mask = 0
            for a_int in test_masks:
                a_bits = int_to_bits_msb(a_int, n_c)
                before_q = sum(o.query_count for o in orcs_bal)
                w_bal = _exact_walsh_via_crt_oracles(orcs_bal, a_bits, parity_aware=False)
                after_q = sum(o.query_count for o in orcs_bal)
                used_q = after_q - before_q
                if used_q > max_q_per_mask:
                    max_q_per_mask = used_q
                if w_bal != w_t[a_int] or used_q != len(primes_c) * (a_int.bit_count() + 1):
                    exact_ok = False
                    break
            record_inner_witness(len(test_masks))
            check(
                exact_ok and max_q_per_mask == len(primes_c) * (n_c + 1),
                f"thm3_crt_live_exact_walsh_recovery_n{n_c}_{tag}",
            )

            z_true = exact_forrelation_sum_int(f_t, g_t)
            phi_sq = Fraction(z_true * z_true, int_pow(N_c, 3))
            e_y_sq = Fraction(sum(w_t[a] * w_t[a] for a in range(N_c)), N_c * N_c)
            var_y = e_y_sq - phi_sq
            check(
                e_y_sq == F1 and var_y == F1 - phi_sq and (tag != "bent_yes" or var_y == F0),
                f"thm3_crt_parseval_variance_exact_n{n_c}_{tag}",
            )
            crt_live[f"n{n_c}_{tag}"] = (primes_c, Q_c, max_q_per_mask, str(var_y))

    pa_ok = True
    for n_pa, q_pa in ((4, 17), (5, 35), (6, 77)):
        lim_pa = 1 << n_pa
        for w_even in range(-lim_pa, lim_pa + 1, 2):
            if parity_aware_even_lift(w_even % q_pa, q_pa) != w_even:
                pa_ok = False
                break
    record_inner_witness(17 + 33 + 65)
    check(pa_ok, "thm3_parity_aware_crt_even_lift_exact_for_Q_gt_2pown")

    def _signed_forrelation_accept(sum_z_int, t_trials, tau_mid_fr, n_size):
        lhs_sq = Fraction(sum_z_int * sum_z_int, 1)
        rhs_sq = Fraction(t_trials * t_trials * n_size, 1) * tau_mid_fr * tau_mid_fr
        if tau_mid_fr >= F0:
            return (sum_z_int >= 0) and (lhs_sq >= rhs_sq)
        return (sum_z_int >= 0) or (lhs_sq <= rhs_sq)

    f4_bent = make_canonical_bent_pm1(4)
    w4_bent = walsh_hadamard_int(f4_bent)
    g4_neg = tuple(-1 if v > 0 else 1 for v in w4_bent)
    z4_neg = exact_forrelation_sum_int(f4_bent, g4_neg)
    naive_sq_accepts_neg = Fraction(z4_neg * z4_neg, 1) >= Fraction(16 * 16 * 16, 1) * FHALF * FHALF
    signed_pos_rejects_neg = not _signed_forrelation_accept(z4_neg, 16, FHALF, 16)
    signed_neg_rejects_neg1 = not _signed_forrelation_accept(z4_neg, 16, Fraction(-1, 2), 16)
    signed_neg_accepts_negq = _signed_forrelation_accept(-16, 16, Fraction(-1, 2), 16)
    check(
        z4_neg == -64
        and naive_sq_accepts_neg
        and signed_pos_rejects_neg
        and signed_neg_rejects_neg1
        and signed_neg_accepts_negq,
        "thm3_magnitude_vs_signed_promise_exact_rational_decision_rules",
    )

    orc_q5_fail = TrackedMLEOracle(f4_bent, 4, 5, "f~_5")
    raised_q5 = False
    try:
        eval_sg_at_poles_diagonal_lagrange(orc_q5_fail, (1, 1, 1, 1))
    except ValueError:
        raised_q5 = True
    check(raised_q5, "thm1_nonzero_node_method_rejects_q5_at_n4_weight4")

    # Leading-coefficient diagonal interpolation for q >= k + 1 at (n=4, q=5): all 256 basis-mask pairs
    lc_256_ok = True
    lc_wilson_ok = True
    for basis_x in range(16):
        e_tbl = tuple(1 if idx == basis_x else 0 for idx in range(16))
        w_e = walsh_hadamard_int(e_tbl)
        orc_lc = TrackedMLEOracle(e_tbl, 4, 5, f"e{basis_x}_q5")
        for a_int in range(16):
            a_bits = int_to_bits_msb(a_int, 4)
            q_before = orc_lc.query_count
            got_w = eval_walsh_leading_coeff_interpolation(orc_lc, a_bits)
            q_used = orc_lc.query_count - q_before
            if got_w != (w_e[a_int] % 5) or q_used != a_int.bit_count() + 1:
                lc_256_ok = False
                break
        wilson_rhs = (-sum(eval_mle_mod_q(e_tbl, (t, t, t, t), 5) for t in range(5))) % 5
        if wilson_rhs != (w_e[15] % 5):
            lc_wilson_ok = False
        if not lc_256_ok:
            break
    record_inner_witness(256)
    check(
        lc_256_ok and lc_wilson_ok,
        "thm1_leading_coeff_interp_q5_n4_all_256_basis_mask_pairs_and_wilson_1111",
    )

    # Corollary 1: Block-product upper bound at (n=8, q=5) in 25 metered queries across all 256 basis tables
    bp_256_ok = True
    uv_pts_n8 = tuple((u, u, u, u, v, v, v, v) for u in range(5) for v in range(5))
    for basis_x in range(256):
        e8_tbl = tuple(1 if idx == basis_x else 0 for idx in range(256))
        orc_bp = TrackedMLEOracle(e8_tbl, 8, 5, f"bp8_e{basis_x}")
        got_bp = sum(orc_bp.query(pt_uv) for pt_uv in uv_pts_n8) % 5
        want_bp = (4 if bit_parity(basis_x) else 1)
        if got_bp != want_bp or orc_bp.query_count != 25:
            bp_256_ok = False
            break
    record_inner_witness(256)
    f8_bent_bp = make_canonical_bent_pm1(8)
    w8_bent_bp = walsh_hadamard_int(f8_bent_bp)
    orc_bp_bent = TrackedMLEOracle(f8_bent_bp, 8, 5, "bp8_bent")
    got_bp_bent = sum(orc_bp_bent.query(pt_uv) for pt_uv in uv_pts_n8) % 5
    check(
        bp_256_ok and got_bp_bent == (w8_bent_bp[255] % 5) and orc_bp_bent.query_count == 25,
        "cor1_block_product_below_n1_n8_q5_25queries_all_256_basis_tables",
    )

    # Extension-field F_9 rescue across all 256 basis-mask pairs
    f9_all_ok = True
    f9_max_q = 0
    for basis_x in range(16):
        e_tbl = tuple(1 if idx == basis_x else 0 for idx in range(16))
        w_e = walsh_hadamard_int(e_tbl)
        for a_int in range(16):
            a_bits = int_to_bits_msb(a_int, 4)
            val_f9, q_used = eval_walsh_f9_non_equispaced_lagrange(e_tbl, a_bits)
            if q_used > f9_max_q:
                f9_max_q = q_used
            if val_f9 != (w_e[a_int] % 3, 0) or q_used != a_int.bit_count() + 1:
                f9_all_ok = False
                break
        if not f9_all_ok:
            break
    record_inner_witness(256)
    check(
        f9_all_ok and f9_max_q == 5,
        "thm1_f9_degree_extension_rescues_non_equispaced_lagrange_mod3_all_256_basis_pairs",
    )

    # Theorem 5: Single-fixed-prime injectivity, universal mod-q blindness, & Razborov-Smolensky bound
    f4_flip0 = (-f4_bent[0],) + f4_bent[1:]
    for q_inj in (3, 5, 7):
        diff_pt = eval_mle_mod_q(f4_bent, (0, 0, 0, 0), q_inj) != eval_mle_mod_q(f4_flip0, (0, 0, 0, 0), q_inj)
        check(diff_pt, f"thm5_honest_mle_injectivity_q{q_inj}")

    blind_summary = {}
    f_no_4 = (-1,) + (1,) * 15
    g_no_4 = (-1,) + (1,) * 15
    w_no_4 = walsh_hadamard_int(f_no_4)
    g_yes_4 = tuple(1 if v > 0 else -1 for v in w4_bent)
    all16_mod3 = all(
        (w4_bent[a] * g_yes_4[a]) % 3 == 1 and (w_no_4[a] * g_no_4[a]) % 3 == 1
        for a in range(16)
    )
    z_no_4 = exact_forrelation_sum_int(f_no_4, g_no_4)
    z_yes_4 = exact_forrelation_sum_int(f4_bent, g_yes_4)
    check(
        all16_mod3 and z_yes_4 == 64 and z_no_4 == -44 and (z_yes_4 % 3) == (z_no_4 % 3),
        "thm5_mod3_n4_pointwise_walsh_product_blindness_phi_1_vs_neg_11_16",
    )
    blind_summary["q3_n4"] = (str(Fraction(z_yes_4, 64)), str(Fraction(z_no_4, 64)))

    for q_b, m_b in ((3, 3), (7, 4), (5, 5)):
        d_q = mult_order_mod(2, q_b)
        n_b = 2 * m_b
        N_b = 1 << n_b
        check((m_b - 1) % d_q == 0 and mod_pow(2, m_b, q_b) == 2, f"thm5_order_cond_q{q_b}_n{n_b}")
        f_y = make_canonical_bent_pm1(n_b)
        w_y = walsh_hadamard_int(f_y)
        g_y = tuple(1 if v > 0 else -1 for v in w_y)
        f_n = (-1,) + (1,) * (N_b - 1)
        g_n = (1,) + (-1,) * (N_b - 1)
        w_n = walsh_hadamard_int(f_n)
        match_all = True
        for a_int in range(N_b):
            if (w_y[a_int] * g_y[a_int]) % q_b != 2 or (w_n[a_int] * g_n[a_int]) % q_b != 2:
                match_all = False
                break
        record_inner_witness(N_b)
        z_y = exact_forrelation_sum_int(f_y, g_y)
        z_n = exact_forrelation_sum_int(f_n, g_n)
        phi_y = Fraction(z_y, 1 << (3 * m_b))
        phi_n = Fraction(z_n, 1 << (3 * m_b))
        check(
            match_all
            and phi_y == F1
            and z_n == 3 * N_b - 4
            and phi_n == Fraction(3 * N_b - 4, 1 << (3 * m_b))
            and (z_y % q_b) == (z_n % q_b)
            and (z_y % q_b) == (8 % q_b),
            f"thm5_universal_mod{q_b}_n{n_b}_pointwise_blind_all_{N_b}_masks",
        )
        blind_summary[f"q{q_b}_n{n_b}"] = (str(phi_y), str(phi_n))

    for q_id in (3, 5):
        id_ok = True
        pts_3 = gen_cartesian_pow(range(q_id), 3)
        for z_pt in pts_3:
            vec = ml_tensor_vec(z_pt, q_id)
            w_vec = [v % q_id for v in walsh_hadamard_int(vec)]
            for y_int in range(8):
                y_bits = int_to_bits_msb(y_int, 3)
                rhs = 1
                for j in range(3):
                    rhs = (rhs * ((1 - 2 * z_pt[j] * y_bits[j]) % q_id)) % q_id
                if w_vec[y_int] != rhs:
                    id_ok = False
                    break
            if not id_ok:
                break
        record_inner_witness(len(pts_3) * 8)
        check(id_ok, f"thm5_exact_walsh_of_Lz_identity_n3_q{q_id}")

    def _exact_lin_query_lb_ceil(n_val, q_val):
        row = [1] * (n_val + 1)
        for j in range(n_val):
            row[j + 1] = (row[j] * (n_val - j)) // (j + 1)
        suf = [0] * (n_val + 2)
        for j in range(n_val, -1, -1):
            suf[j] = suf[j + 1] + row[j]
        best_num = 0
        best_den = 1
        best_k = 0
        pow2_n = 1 << n_val
        p_num = q_val - 1
        p_den = q_val - 2
        for k_try in range(n_val):
            d_lim = (n_val + k_try) >> 1
            tail = suf[d_lim + 1]
            num = p_num * tail
            den = p_den * pow2_n
            if num * best_den > best_num * den:
                best_num, best_den, best_k = num, den, k_try
            p_num *= (q_val - 1)
            p_den *= (q_val - 2)
        lb_ceil = (best_num + best_den - 1) // best_den
        return (lb_ceil, best_k, Fraction(best_num, best_den))

    lb_table = {}
    for q_lb in (3, 5, 7):
        for n_lb in (20, 40, 80, 120):
            lb_val, best_k, _ = _exact_lin_query_lb_ceil(n_lb, q_lb)
            lb_table[f"q{q_lb}_n{n_lb}"] = (lb_val, best_k)
    check(
        lb_table["q3_n20"][0] == 25
        and lb_table["q3_n40"][0] == 1529
        and lb_table["q3_n80"][0] == 8263163
        and lb_table["q3_n120"][0] == 51054169252
        and lb_table["q5_n80"][0] == 6
        and lb_table["q5_n120"][0] == 23
        and lb_table["q7_n120"][0] == 2,
        "thm5_exact_fq_linear_query_exponential_lower_bounds_q3_q5_q7",
    )
    lb_q5_250, _, _ = _exact_lin_query_lb_ceil(250, 5)
    lb_q7_400, _, _ = _exact_lin_query_lb_ceil(400, 7)
    lb_large_40, _, _ = _exact_lin_query_lb_ceil(40, 43)
    check(
        lb_q5_250 == 3173 and lb_q7_400 == 96 and lb_large_40 == 1 and lb_large_40 < 41,
        "thm5_superpoly_growth_q5_q7_and_consistency_with_diag_lagrange_q_ge_n2",
    )

    bin_lb_ok = True
    for n_bl in (10, 20, 40):
        for m_bl in range(1, n_bl):
            lhs_b = Fraction(binom_int(n_bl, m_bl), 1)
            rhs_b = fdiv(fpow(Fraction(n_bl, m_bl), m_bl) * fpow(Fraction(n_bl, n_bl - m_bl), n_bl - m_bl), n_bl + 1)
            if lhs_b < rhs_b:
                bin_lb_ok = False
                break
    record_inner_witness(9 + 19 + 39)
    check(bin_lb_ok, "thm5_elementary_max_binomial_term_lower_bound_exact")

    base3_pts = ((2, 2), (0, 1), (1, 0))
    acc9 = [0] * 16
    for p1 in base3_pts:
        for p2 in base3_pts:
            lv = ml_tensor_vec(p1 + p2, 3)
            for idx in range(16):
                acc9[idx] = (acc9[idx] + lv[idx]) % 3
    par4 = tuple(1 if bit_parity(x) == 0 else 2 for x in range(16))
    check(tuple(acc9) == par4, "thm5_explicit_9term_tensor_square_upper_bound_n4_q3")

    records.append(
        f"M3|CRT:{crt_scaling[4]},{crt_scaling[6]},{crt_scaling[8]}|LC256:OK|BP8Q5_25:OK|F9_256:OK|BLIND:{blind_summary}|LB:{lb_table['q3_n120']},{lb_q5_250},{lb_q7_400}"
    )
    return {
        "crt_linear_prime_scaling": crt_scaling,
        "crt_live_exact_n4_n6_n8": crt_live,
        "leading_coeff_q5_n4_basis_mask_pairs": 256,
        "block_product_n8_q5_basis_tables": 256,
        "block_product_n8_q5_queries": 25,
        "f9_degree_extension_n4_basis_mask_pairs": 256,
        "f9_degree_extension_rescue_n4_max_queries": f9_max_q,
        "single_prime_pointwise_blindness": blind_summary,
        "fq_linear_query_lb_q3_n120": lb_table["q3_n120"][0],
        "fq_linear_query_lb_q5_n250": lb_q5_250,
        "fq_linear_query_lb_q7_n400": lb_q7_400,
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 4: 3-FOLD & 4-FOLD FORRELATION OVER LARGE FIELDS (q > 2^{n+1})
# ===========================================================================

def _exact_partial_parseval_mass(w_full, n, y_prefix_int, j):
    """Exact subtree Fourier mass M_f(y_{<=j}) = 2^{-2n} * sum_{y_{>j}} W_f(y_{<=j}, y_{>j})^2."""
    rem = n - j
    base = y_prefix_int << rem
    acc = 0
    for suf in range(1 << rem):
        val = w_full[base | suf]
        acc += val * val
    return Fraction(acc, 1 << (2 * n))


def _exact_slice_Z_samples(f_tbl, n, y_prefix_int, j):
    """Exact distribution of Z_f(y_{<=j}; x_{>j}) = (2^{-j} W_{f(., x_{>j})}(y_{<=j}))^2."""
    rem = n - j
    den = 1 << (2 * j)
    out = []
    for x_suf in range(1 << rem):
        sl = [f_tbl[(x_pre << rem) | x_suf] for x_pre in range(1 << j)]
        w_sl = walsh_hadamard_int(sl)
        w_val = w_sl[y_prefix_int]
        out.append(Fraction(w_val * w_val, den))
    return tuple(out)


def _build_subspace_semispiked_pm1(r):
    """f(x_L, x_R) = b_m(x_L ^ x_R) on n = 4r variables (m = 2r, |supp(W_f)| = 2^{n/2})."""
    m = 2 * r
    n = 4 * r
    M = 1 << m
    N = 1 << n
    bent_m = make_canonical_bent_pm1(m)
    return tuple(bent_m[(x >> m) ^ (x & (M - 1))] for x in range(N))


def _build_maiorana_mcfarland_semispiked_pm1(r):
    """f(x_L, u, v) = (-1)^{x_L . (u, tau(u)) + c(u) . v} on n = 4r variables."""
    n = 4 * r
    N = 1 << n
    R = 1 << r
    mask_r = R - 1
    out = []
    for x in range(N):
        x_L = x >> (2 * r)
        u = (x >> r) & mask_r
        v = x & mask_r
        tau_u = u ^ mask_r
        sig_u = (u << r) | tau_u
        phase = bit_parity(x_L & sig_u) ^ bit_parity(u & v)
        out.append(-1 if phase else 1)
    return tuple(out)


def run_3fold_forrelation_sumcheck(f_tbl, g_tbl, h_tbl, n, q, claimed_c, challenges, cheat_round=None):
    """Live n-round IP^{O~} sumcheck for Z_3(f,g,h) = sum_y W_f(y) g(y) W_h(y) mod q.
    Integrand Q_3(y) = S_f(y) * g~(y) * S_h(y) has individual degree <= 3 in every y_j.
    Verifier samples r in (F_q \\ {1})^n and makes 3 oracle queries (1 each to f~(mu(r)),
    g~(r), h~(mu(r))) on completed transcripts; early rejection terminates with (0, 0, 0) queries."""
    f_orc = TrackedMLEOracle(f_tbl, n, q, "f~")
    g_orc = TrackedMLEOracle(g_tbl, n, q, "g~")
    h_orc = TrackedMLEOracle(h_tbl, n, q, "h~")
    w_f = walsh_hadamard_int(f_tbl)
    w_h = walsh_hadamard_int(h_tbl)

    if len(challenges) != n:
        raise RuntimeError("3FOLD_SUMCHECK_CHALLENGE_LEN_MISMATCH")
    for r_j in challenges:
        if (r_j % q) == 1:
            raise RuntimeError("3FOLD_SUMCHECK_POLE_HIT")

    cur_claim = claimed_c % q
    fixed = []
    for rnd in range(1, n + 1):
        rem = n - rnd
        vals_0123 = []
        for x_try in (0, 1, 2, 3):
            acc = 0
            for mask in range(1 << rem):
                pt = tuple(fixed) + (x_try,) + int_to_bits_msb(mask, rem)
                sf_v = eval_mle_mod_q(w_f, pt, q)
                g_v = eval_mle_mod_q(g_tbl, pt, q)
                sh_v = eval_mle_mod_q(w_h, pt, q)
                acc = (acc + sf_v * g_v * sh_v) % q
            vals_0123.append(acc)
        poly = interp_deg3_from_0123_fq(vals_0123, q)
        if cheat_round is not None and rnd == cheat_round:
            delta = 7 % q
            poly = ((poly[0] + delta) % q, (poly[1] - 2 * delta) % q, poly[2], poly[3])
        p0 = eval_univariate_poly_fq(poly, 0, q)
        p1 = eval_univariate_poly_fq(poly, 1, q)
        if (p0 + p1) % q != cur_claim:
            return {
                "accepted": False,
                "rounds_completed": rnd,
                "queries": (f_orc.query_count, g_orc.query_count, h_orc.query_count),
            }
        r_j = challenges[rnd - 1] % q
        cur_claim = eval_univariate_poly_fq(poly, r_j, q)
        fixed.append(r_j)

    r_pt = tuple(c % q for c in challenges)
    sf_end = eval_sg_via_mobius_oracle(f_orc, r_pt)
    g_end = g_orc.query(r_pt)
    sh_end = eval_sg_via_mobius_oracle(h_orc, r_pt)
    rhs = (sf_end * g_end * sh_end) % q
    return {
        "accepted": (cur_claim == rhs),
        "rounds_completed": n,
        "queries": (f_orc.query_count, g_orc.query_count, h_orc.query_count),
    }


def run_module_4_three_and_four_fold_forrelation():
    set_section("M4_THREE_AND_FOUR_FOLD_FORRELATION")
    records = []

    f4_rand = make_deterministic_pm1(4, 1234)
    w4_rand = walsh_hadamard_int(f4_rand)
    orc_f4 = TrackedMLEOracle(f4_rand, 4, 37, "f4~")
    pp_nodes_ok = 0
    for j in range(5):
        rem = 4 - j
        for y_pre in range(1 << j):
            y_bits = int_to_bits_msb(y_pre, j)
            acc_z = F0
            for x_suf in range(1 << rem):
                x_bits = int_to_bits_msb(x_suf, rem)
                w_mod = eval_partial_walsh_via_mle_oracle(orc_f4, y_bits, x_bits)
                w_int = balanced_lift(w_mod, 37)
                z_val = Fraction(w_int * w_int, 1 << (2 * j))
                if not (F0 <= z_val <= F1):
                    raise RuntimeError("Z_OUT_OF_UNIT_INTERVAL")
                acc_z += z_val
            est_m = fdiv(acc_z, 1 << rem)
            true_m = _exact_partial_parseval_mass(w4_rand, 4, y_pre, j)
            if est_m != true_m:
                raise RuntimeError("PARTIAL_PARSEVAL_IDENTITY_MISMATCH")
            pp_nodes_ok += 1
    record_inner_witness(pp_nodes_ok)
    check(pp_nodes_ok == 31, "thm8_partial_parseval_identity_metered_exact_all_31_nodes_n4")

    spike_crush = {}
    for n_sp, q_sp in ((4, 37), (6, 131), (8, 521)):
        N_sp = 1 << n_sp
        f_one = (1,) * N_sp
        g_mid = make_deterministic_pm1(n_sp, 950 + n_sp)
        w_one = walsh_hadamard_int(f_one)
        y3_unif = [Fraction(w_one[y] * g_mid[y] * w_one[y], N_sp) for y in range(N_sp)]
        mean_sp = fdiv(sum(y3_unif, F0), N_sp)
        var_unif = fdiv(sum((v * v for v in y3_unif), F0), N_sp) - mean_sp * mean_sp
        orc_sp = TrackedMLEOracle(f_one, n_sp, q_sp, f"f1_n{n_sp}")
        orc_g_sp = TrackedMLEOracle(g_mid, n_sp, q_sp, f"g_mid_n{n_sp}")
        active = [()]
        max_visited_node_var = F0
        suffix_evals_sp = 0
        for j_step in range(1, n_sp + 1):
            nxt_active = []
            suf_zero = (0,) * (n_sp - j_step)
            for pref in active:
                for bit in (0, 1):
                    cand = pref + (bit,)
                    cand_int = sum(b << (j_step - 1 - pos) for pos, b in enumerate(cand))
                    z_all_suf = _exact_slice_Z_samples(f_one, n_sp, cand_int, j_step)
                    m_suf = fdiv(sum(z_all_suf, F0), len(z_all_suf))
                    v_suf = fdiv(sum((val * val for val in z_all_suf), F0), len(z_all_suf)) - m_suf * m_suf
                    if v_suf > max_visited_node_var:
                        max_visited_node_var = v_suf
                    suffix_evals_sp += len(z_all_suf)
                    w_val = balanced_lift(eval_partial_walsh_via_mle_oracle(orc_sp, cand, suf_zero), q_sp)
                    if w_val != 0:
                        nxt_active.append(cand)
            active = nxt_active
        record_inner_witness(suffix_evals_sp)
        phi_heavy = F0
        for y_bits in active:
            wf_v = balanced_lift(eval_sg_at_poles_diagonal_lagrange(orc_sp, y_bits), q_sp)
            g_v = balanced_lift(orc_g_sp.query(y_bits), q_sp)
            phi_heavy += Fraction(wf_v * g_v * wf_v, N_sp * N_sp)
        tot_sp_q = orc_sp.query_count + orc_g_sp.query_count
        check(
            var_unif == Fraction(N_sp - 1, 1)
            and max_visited_node_var == F0
            and active == [(0,) * n_sp]
            and phi_heavy == mean_sp
            and orc_sp.query_count == 3 * n_sp + 1
            and orc_g_sp.query_count == 1
            and tot_sp_q == 3 * n_sp + 2
            and tot_sp_q <= 4 * n_sp,
            f"thm8_hybrid_km_crushes_single_spike_var_{N_sp - 1}_to_0_n{n_sp}",
        )
        spike_crush[n_sp] = (
            frac_to_exact_int(var_unif),
            frac_to_exact_int(max_visited_node_var),
            orc_sp.query_count,
            orc_g_sp.query_count,
            tot_sp_q,
        )

    f6_4sp = tuple(
        -1 if (((x >> 5) & 1) & ((x >> 4) & 1)) ^ bit_parity(x & 0b001011) else 1
        for x in range(64)
    )
    w6_4sp = walsh_hadamard_int(f6_4sp)
    nz_4sp = [y for y in range(64) if w6_4sp[y] != 0]
    g6_4sp = make_deterministic_pm1(6, 2026)
    orc_4sp = TrackedMLEOracle(f6_4sp, 6, 131, "f6_4sp")
    active_4 = [()]
    for j_step in range(1, 7):
        nxt_4 = []
        rem_4 = 6 - j_step
        den_z = 1 << (2 * j_step)
        for pref in active_4:
            for bit in (0, 1):
                cand = pref + (bit,)
                acc_m = F0
                for x_suf in range(1 << rem_4):
                    w_v = balanced_lift(
                        eval_partial_walsh_via_mle_oracle(orc_4sp, cand, int_to_bits_msb(x_suf, rem_4)),
                        131,
                    )
                    acc_m += Fraction(w_v * w_v, den_z)
                m_est = fdiv(acc_m, 1 << rem_4)
                if m_est >= Fraction(1, 8):
                    nxt_4.append(cand)
        active_4 = nxt_4
    found_4 = sorted(sum(b << (5 - i) for i, b in enumerate(bits)) for bits in active_4)
    phi3_4sp_true = Fraction(sum(w6_4sp[y] * g6_4sp[y] * w6_4sp[y] for y in range(64)), 64 * 64)
    phi3_4sp_rec = F0
    for y_bits in active_4:
        y_int = sum(b << (5 - i) for i, b in enumerate(y_bits))
        wf_rec = balanced_lift(eval_sg_at_poles_diagonal_lagrange(orc_4sp, y_bits), 131)
        phi3_4sp_rec += Fraction(wf_rec * g6_4sp[y_int] * wf_rec, 64 * 64)
    check(
        len(nz_4sp) == 4 and found_4 == nz_4sp and phi3_4sp_rec == phi3_4sp_true,
        "thm8_4sparse_n6_exact_km_heavy_hitter_recovery_zero_residual_error",
    )

    for n_fl in (4, 6, 8):
        N_fl = 1 << n_fl
        fb = make_canonical_bent_pm1(n_fl)
        hb = make_deterministic_pm1(n_fl, 1400 + n_fl)
        gb = make_deterministic_pm1(n_fl, 1500 + n_fl)
        wfb = walsh_hadamard_int(fb)
        whb = walsh_hadamard_int(hb)
        y3_fl = [Fraction(wfb[y] * gb[y] * whb[y], N_fl) for y in range(N_fl)]
        m_fl = fdiv(sum(y3_fl, F0), N_fl)
        s2_fl = fdiv(sum((v * v for v in y3_fl), F0), N_fl)
        check(
            s2_fl == F1 and (s2_fl - m_fl * m_fl) == F1 - m_fl * m_fl,
            f"thm8_flat_bent_3fold_universal_var_le_1_n{n_fl}",
        )

    sub_semispiked = {}
    for r_s in (1, 2):
        n_s = 4 * r_s
        m_s = 2 * r_s
        N_s = 1 << n_s
        M_s = 1 << m_s
        f_sub = _build_subspace_semispiked_pm1(r_s)
        w_sub = walsh_hadamard_int(f_sub)
        supp_sub = [y for y in range(N_s) if w_sub[y] != 0]
        supp_set = set(supp_sub)
        g_one_sub = (1,) * N_s
        y3_sub = [Fraction(w_sub[y] * w_sub[y], N_s) for y in range(N_s)]
        mean_sub = fdiv(sum(y3_sub, F0), N_s)
        var_sub = fdiv(sum((v * v for v in y3_sub), F0), N_s) - mean_sub * mean_sub
        h_out = tuple(-1 if (x & 1) else 1 for x in range(N_s))
        w_hout = walsh_hadamard_int(h_out)
        y3_out = [Fraction(w_sub[y] * w_hout[y], N_s) for y in range(N_s)]
        var_out = fdiv(sum((v * v for v in y3_out), F0), N_s) - fpow(fdiv(sum(y3_out, F0), N_s), 2)
        g_bal = tuple(-1 if ((y >> (n_s - 1)) & 1) else 1 for y in range(N_s))
        y3_bal = [Fraction(w_sub[y] * g_bal[y] * w_sub[y], N_s) for y in range(N_s)]
        mean_bal = fdiv(sum(y3_bal, F0), N_s)
        var_bal = fdiv(sum((v * v for v in y3_bal), F0), N_s) - mean_bal * mean_bal
        g_gen = make_deterministic_pm1(n_s, 1810 + n_s)
        h_gen = make_deterministic_pm1(n_s, 1820 + n_s)
        w_hgen = walsh_hadamard_int(h_gen)
        phi3_gen_true = Fraction(sum(w_sub[y] * g_gen[y] * w_hgen[y] for y in range(N_s)), N_s * N_s)
        h_mass_on_V = Fraction(sum(w_hgen[y] * w_hgen[y] for y in supp_sub), N_s * N_s)
        y3_gen = [Fraction(w_sub[y] * g_gen[y] * w_hgen[y], N_s) for y in range(N_s)]
        var_y3_gen = fdiv(sum((v * v for v in y3_gen), F0), N_s) - phi3_gen_true * phi3_gen_true

        x_cases_ok = True
        x_case_moments = {}
        for x_lbl, g_c, w_hc in (
            ("yes", g_one_sub, w_sub),
            ("out_char", g_one_sub, w_hout),
            ("bal_no", g_bal, w_sub),
            ("gen", g_gen, w_hgen),
        ):
            phi_c = Fraction(sum(w_sub[y] * g_c[y] * w_hc[y] for y in range(N_s)), N_s * N_s)
            mass_c = Fraction(sum(w_hc[y] * w_hc[y] for y in supp_sub), N_s * N_s)
            x_vals_c = [Fraction(g_c[y] * w_hc[y], w_sub[y]) for y in supp_sub]
            e_x_c = fdiv(sum(x_vals_c, F0), M_s)
            e_x2_c = fdiv(sum((v * v for v in x_vals_c), F0), M_s)
            if not (e_x_c == phi_c and e_x2_c == mass_c and e_x2_c <= F1):
                x_cases_ok = False
                break
            x_case_moments[x_lbl] = (str(e_x_c), str(e_x2_c))
        record_inner_witness(4 * M_s)

        want_mass = Fraction(1, M_s)
        all_pref_zero_var = True
        for j_d in range(m_s + 1, n_s + 1):
            d_j = j_d - m_s
            for y_L in range(M_s):
                alive_r = y_L >> (m_s - d_j)
                z_al = _exact_slice_Z_samples(f_sub, n_s, (y_L << d_j) | alive_r, j_d)
                z_dd = _exact_slice_Z_samples(f_sub, n_s, (y_L << d_j) | (alive_r ^ 1), j_d)
                if set(z_al) != {want_mass} or set(z_dd) != {F0}:
                    all_pref_zero_var = False
                    break
            if not all_pref_zero_var:
                break
        record_inner_witness(m_s * M_s)
        want_gen_moments = ("1/8", "3/16") if n_s == 4 else ("1/16", "43/1024")
        check(
            len(supp_sub) == M_s
            and (1 not in supp_set)
            and mean_sub == F1
            and var_sub == Fraction(M_s - 1, 1)
            and var_out == F0
            and mean_bal == F0
            and var_bal == Fraction(M_s, 1)
            and var_y3_gen == M_s * h_mass_on_V - phi3_gen_true * phi3_gen_true
            and x_cases_ok
            and x_case_moments["yes"] == ("1", "1")
            and x_case_moments["out_char"] == ("0", "0")
            and x_case_moments["bal_no"] == ("0", "1")
            and x_case_moments["gen"] == want_gen_moments
            and all_pref_zero_var,
            f"thm8_subspace_semispiked_n{n_s}_general_var_all_depths_and_X_all_4_cases",
        )
        sub_semispiked[n_s] = (frac_to_exact_int(var_sub), str(want_mass), x_case_moments)

    # Non-identity invertible matrix A in GL_m(F_2) across all depths j in (m, 2m] at n in {4, 8}
    non_id_sub_ok = True
    for r_s in (1, 2):
        n_s = 4 * r_s
        m_s = 2 * r_s
        N_s = 1 << n_s
        M_s = 1 << m_s
        bent_m = make_canonical_bent_pm1(m_s)
        lsb_mask = 0b01 if r_s == 1 else 0b0101
        msb_mask = 0b10 if r_s == 1 else 0b1010
        f_sub_A = tuple(
            bent_m[(x >> m_s) ^ ((x & (M_s - 1)) ^ (((x & (M_s - 1)) & msb_mask) >> 1))]
            for x in range(N_s)
        )
        w_sub_A = walsh_hadamard_int(f_sub_A)
        supp_A = [y for y in range(N_s) if w_sub_A[y] != 0]
        exp_supp_A = sorted((y_L << m_s) | (y_L ^ ((y_L & lsb_mask) << 1)) for y_L in range(M_s))
        if supp_A != exp_supp_A:
            non_id_sub_ok = False
        want_mass_A = Fraction(1, M_s)
        for j_d in range(m_s + 1, n_s + 1):
            d_j = j_d - m_s
            for y_L in range(M_s):
                Ay_L = y_L ^ ((y_L & lsb_mask) << 1)
                alive_r = Ay_L >> (m_s - d_j)
                z_al = _exact_slice_Z_samples(f_sub_A, n_s, (y_L << d_j) | alive_r, j_d)
                z_dd = _exact_slice_Z_samples(f_sub_A, n_s, (y_L << d_j) | (alive_r ^ 1), j_d)
                if set(z_al) != {want_mass_A} or set(z_dd) != {F0}:
                    non_id_sub_ok = False
                    break
            if not non_id_sub_ok:
                break
        g_A = make_deterministic_pm1(n_s, 1850 + n_s)
        h_A = make_deterministic_pm1(n_s, 1860 + n_s)
        w_hA = walsh_hadamard_int(h_A)
        phi_A = Fraction(sum(w_sub_A[y] * g_A[y] * w_hA[y] for y in range(N_s)), N_s * N_s)
        mass_A = Fraction(sum(w_hA[y] * w_hA[y] for y in supp_A), N_s * N_s)
        x_vals_A = [Fraction(g_A[y] * w_hA[y], w_sub_A[y]) for y in supp_A]
        if not (
            fdiv(sum(x_vals_A, F0), M_s) == phi_A
            and fdiv(sum((v * v for v in x_vals_A), F0), M_s) == mass_A
            and mass_A <= F1
        ):
            non_id_sub_ok = False
        record_inner_witness(m_s * M_s)
    check(non_id_sub_ok, "thm8_subspace_semispiked_non_identity_A_all_depths_n4_n8")

    # Theorem 9: Maiorana-McFarland fixed-prefix independent-uniform-suffix obstruction
    mm_summary = {}
    for r_m in (1, 2, 3):
        n_m = 4 * r_m
        N_m = 1 << n_m
        R_m = 1 << r_m
        mask_r = R_m - 1
        f_mm = _build_maiorana_mcfarland_semispiked_pm1(r_m)
        w_mm = walsh_hadamard_int(f_mm)
        supp_mm = [y for y in range(N_m) if w_mm[y] != 0]
        mags_mm = {abs(w_mm[y]) for y in supp_mm}
        y3_yes = [Fraction(w_mm[y] * w_mm[y], N_m) for y in range(N_m)]
        mean_y = fdiv(sum(y3_yes, F0), N_m)
        var_y = fdiv(sum((v * v for v in y3_yes), F0), N_m) - mean_y * mean_y
        g_no_mm = tuple(-1 if ((y >> (2 * r_m - 1)) & 1) else 1 for y in range(N_m))
        y3_no = [Fraction(w_mm[y] * g_no_mm[y] * w_mm[y], N_m) for y in range(N_m)]
        mean_n = fdiv(sum(y3_no, F0), N_m)
        var_n = fdiv(sum((v * v for v in y3_no), F0), N_m) - mean_n * mean_n

        j_crit = r_m + 1
        all_u_ok = True
        for u_star in range(R_m):
            tau_u = u_star ^ mask_r
            alive_bit = (tau_u >> (r_m - 1)) & 1
            y_alive = (u_star << 1) | alive_bit
            y_dead = (u_star << 1) | (1 - alive_bit)
            zs_alive = _exact_slice_Z_samples(f_mm, n_m, y_alive, j_crit)
            zs_dead = _exact_slice_Z_samples(f_mm, n_m, y_dead, j_crit)
            m_al = fdiv(sum(zs_alive, F0), len(zs_alive))
            v_al = fdiv(sum(((z - m_al) * (z - m_al) for z in zs_alive), F0), len(zs_alive))
            rv_al = fdiv(v_al, m_al * m_al)
            zf_al = Fraction(sum(1 for z in zs_alive if z == F0), len(zs_alive))
            if not (
                set(zs_alive) == {F0, F1}
                and set(zs_dead) == {F0}
                and m_al == Fraction(1, R_m)
                and zf_al == F1 - Fraction(1, R_m)
                and rv_al == Fraction(R_m - 1, 1)
            ):
                all_u_ok = False
                break

        check(
            len(supp_mm) == (1 << (2 * r_m))
            and mags_mm == {1 << (3 * r_m)}
            and mean_y == F1
            and var_y == Fraction((1 << (2 * r_m)) - 1, 1)
            and mean_n == F0
            and var_n == Fraction(1 << (2 * r_m), 1)
            and all_u_ok,
            f"thm9_maiorana_mcfarland_obstruction_all_{R_m}_prefixes_n{n_m}_r{r_m}",
        )
        record_inner_witness(N_m)
        mm_summary[n_m] = {
            "supp": len(supp_mm),
            "prefixes_checked": R_m,
            "var_yes": frac_to_exact_int(var_y),
            "var_no": frac_to_exact_int(var_n),
            "m_alive": str(Fraction(1, R_m)),
            "rel_var": R_m - 1,
        }

    f8_mm = _build_maiorana_mcfarland_semispiked_pm1(2)
    f8_mm_rev = [0] * 256
    for x in range(256):
        x_L = x >> 4
        u = (x >> 2) & 3
        v = x & 3
        x_new = (v << 6) | (u << 4) | x_L
        f8_mm_rev[x_new] = f8_mm[x]
    f8_mm_rev_t = tuple(f8_mm_rev)
    all16_rev_ok = all(
        set(_exact_slice_Z_samples(f8_mm_rev_t, 8, y_vu, 4)) == {Fraction(1, 16)}
        for y_vu in range(16)
    )
    record_inner_witness(16)
    check(
        all16_rev_ok,
        "thm9_scope_ctrl_reversed_coord_order_zero_var_all_16_prefixes_n8",
        "structural_probe",
    )

    # Theorem 11: 3-fold degree-3 IP^{O~} sumcheck & universal 4-fold second-moment identity
    check(is_prime_int(521) and 521 > 512, "thm11_prime_521_valid_for_3fold_n4")
    f4_mm = _build_maiorana_mcfarland_semispiked_pm1(1)
    g4_yes = (1,) * 16
    g4_no = tuple(-1 if ((y >> 1) & 1) else 1 for y in range(16))
    w4_mm = walsh_hadamard_int(f4_mm)
    z3_yes = sum(w4_mm[y] * g4_yes[y] * w4_mm[y] for y in range(16))
    z3_no = sum(w4_mm[y] * g4_no[y] * w4_mm[y] for y in range(16))
    ch4 = (3, 7, 11, 19)
    for lbl3, g_cur, z_cur in (("yes", g4_yes, z3_yes), ("no", g4_no, z3_no)):
        res_h = run_3fold_forrelation_sumcheck(f4_mm, g_cur, f4_mm, 4, 521, z_cur % 521, ch4)
        check(
            res_h["accepted"] and res_h["rounds_completed"] == 4 and res_h["queries"] == (1, 1, 1),
            f"thm11_3fold_sumcheck_honest_{lbl3}_4rounds_3queries",
        )
        for bad_r in (1, 2, 3, 4):
            res_c = run_3fold_forrelation_sumcheck(f4_mm, g_cur, f4_mm, 4, 521, z_cur % 521, ch4, cheat_round=bad_r)
            want_rnd = bad_r + 1 if bad_r < 4 else 4
            want_q = (0, 0, 0) if bad_r < 4 else (1, 1, 1)
            check(
                (not res_c["accepted"])
                and res_c["rounds_completed"] == want_rnd
                and res_c["queries"] == want_q,
                f"thm11_3fold_sumcheck_cheat_{lbl3}_r{bad_r}_rejected_with_exact_queries",
            )

    var_4fold = {}
    for n_4f in (4, 6):
        N_4f = 1 << n_4f
        b_fn = make_canonical_bent_pm1(n_4f)
        wb = walsh_hadamard_int(b_fn)
        f2_4 = make_deterministic_pm1(n_4f, 1600 + n_4f)
        f3_4 = make_deterministic_pm1(n_4f, 1700 + n_4f)
        u_vec = [wb[x] * f2_4[x] for x in range(N_4f)]
        v_vec = [wb[y] * f3_4[y] for y in range(N_4f)]
        wv = walsh_hadamard_int(v_vec)
        z4_int = sum(u_vec[x] * wv[x] for x in range(N_4f))
        phi4_sq = Fraction(z4_int * z4_int, int_pow(N_4f, 5))
        e_y4_sq = Fraction(
            sum(wb[x] * wb[x] for x in range(N_4f)) * sum(wb[y] * wb[y] for y in range(N_4f)),
            int_pow(N_4f, 3),
        )
        v4_exact = e_y4_sq - phi4_sq
        f1_nb = make_deterministic_pm1(n_4f, 1750 + n_4f)
        f4_nb = make_deterministic_pm1(n_4f, 1760 + n_4f)
        wf1_nb = walsh_hadamard_int(f1_nb)
        wf4_nb = walsh_hadamard_int(f4_nb)
        e_y4_nb_sq = Fraction(
            sum(wf1_nb[x] * wf1_nb[x] for x in range(N_4f)) * sum(wf4_nb[y] * wf4_nb[y] for y in range(N_4f)),
            int_pow(N_4f, 3),
        )
        check(
            e_y4_sq == Fraction(N_4f, 1)
            and e_y4_nb_sq == Fraction(N_4f, 1)
            and v4_exact == Fraction(N_4f, 1) - phi4_sq
            and v4_exact >= Fraction(N_4f - 1, 1),
            f"thm11_4fold_universal_second_moment_2pown_bent_and_nonbent_n{n_4f}",
        )
        var_4fold[n_4f] = str(v4_exact)

    records.append(
        f"M4|SPIKE:{spike_crush}|SUB:{sub_semispiked}|MM:{mm_summary}|4F:{var_4fold}"
    )
    return {
        "partial_parseval_metered_nodes_n4": pp_nodes_ok,
        "single_spike_crushed": spike_crush,
        "subspace_semispiked_zero_var_collapse": sub_semispiked,
        "maiorana_mcfarland_triple_obstruction": mm_summary,
        "three_fold_sumcheck_n4_queries": (1, 1, 1),
        "four_fold_flat_bent_variances": var_4fold,
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 5: BOSONIC TENSOR-FOCK RANK COMPRESSION FOR ADAPTIVE QUANTUM QUERIES
# ===========================================================================

def run_module_5_bosonic_tensor_fock():
    set_section("M5_BOSONIC_TENSOR_FOCK_COMPRESSION")
    records = []

    all_A_n2_q3 = gen_cartesian_pow((0, 1, 2), 4)
    check(len(all_A_n2_q3) == 81, "thm12_n2_q3_oracle_space_81")

    def _verify_dual_shift_cyc(n_v, q_v, test_triples):
        N_v = 1 << n_v
        all_A = gen_cartesian_pow(range(q_v), N_v)
        for z_pt, gamma, D_vec in test_triples:
            L_z = ml_tensor_vec(z_pt, q_v)
            D_next = tuple((D_vec[i] + gamma * L_z[i]) % q_v for i in range(N_v))
            for A in all_A:
                o_val = sum(L_z[i] * A[i] for i in range(N_v)) % q_v
                dot_D = sum(D_vec[i] * A[i] for i in range(N_v)) % q_v
                dot_next = sum(D_next[i] * A[i] for i in range(N_v)) % q_v
                amp_lhs = cyc_mul(
                    cyc_zeta_pow((gamma * (-o_val)) % q_v, q_v),
                    cyc_zeta_pow((-dot_D) % q_v, q_v),
                    q_v,
                )
                amp_rhs = cyc_zeta_pow((-dot_next) % q_v, q_v)
                if amp_lhs != amp_rhs:
                    return False
        return True

    triples_q3 = (
        ((2, 2), 1, (0, 0, 0, 0)),
        ((2, 2), 2, (1, 0, 2, 1)),
        ((0, 2), 1, (2, 1, 0, 2)),
        ((1, 0), 2, (1, 2, 2, 0)),
    )
    check(_verify_dual_shift_cyc(2, 3, triples_q3), "thm12_exact_Z_zeta3_dual_shift_identity_all_81_oracles")
    record_inner_witness(len(triples_q3) * 81)

    triples_q5 = (
        ((2, 3), 2, (0, 0, 0, 0)),
        ((4, 2), 3, (1, 2, 3, 4)),
    )
    check(_verify_dual_shift_cyc(2, 5, triples_q5), "thm12_exact_Z_zeta5_dual_shift_identity_all_625_oracles")
    record_inner_witness(len(triples_q5) * 625)

    supp_ok = True
    for n_sp, q_sp in ((2, 3), (3, 3), (4, 3), (2, 5), (3, 5)):
        pts_sp = gen_cartesian_pow(range(q_sp), n_sp)
        for z_pt in pts_sp:
            k_nonbool = sum(1 for z_j in z_pt if z_j not in (0, 1))
            L_z = ml_tensor_vec(z_pt, q_sp)
            supp_sz = sum(1 for v in L_z if v != 0)
            if supp_sz != (1 << k_nonbool) or (sum(L_z) % q_sp) != 1:
                supp_ok = False
                break
        if not supp_ok:
            break
    record_inner_witness(9 + 27 + 81 + 25 + 125)
    check(supp_ok, "thm12_exact_point_fock_occupation_2powk_and_unit_sum_n2_3_4")

    rank_stats = {}
    for n_r, q_r in ((1, 3), (2, 3), (3, 3), (2, 5)):
        N_r = 1 << n_r
        L_all = [ml_tensor_vec(z_pt, q_r) for z_pt in gen_cartesian_pow(range(q_r), n_r)]
        S1 = {(0,) * N_r}
        for vec in L_all:
            for c_sc in range(1, q_r):
                S1.add(tuple((c_sc * x) % q_r for x in vec))
        want_s1 = 1 + (q_r - 1) * int_pow(q_r, n_r)
        check(len(S1) == want_s1, f"thm13_exact_S1_size_formula_n{n_r}_q{q_r}")
        rank_stats[f"n{n_r}_q{q_r}"] = {"S1": len(S1), "ambient": int_pow(q_r, N_r)}

        if q_r == 3:
            par_vec = tuple(1 if bit_parity(x) == 0 else 2 for x in range(N_r))
            S2 = set(S1)
            for v1 in S1:
                for v2 in L_all:
                    for c_sc in (1, 2):
                        S2.add(tuple((v1[i] + c_sc * v2[i]) % 3 for i in range(N_r)))
            rank_stats[f"n{n_r}_q3"]["S2"] = len(S2)
            if n_r == 1:
                check(
                    len(S2) == 9 and (par_vec not in S1) and (par_vec in S2),
                    "thm13_n1_q3_exact_rank_ML_parity_eq_2",
                )
            elif n_r == 2:
                l22 = ml_tensor_vec((2, 2), 3)
                l01 = ml_tensor_vec((0, 1), 3)
                l10 = ml_tensor_vec((1, 0), 3)
                sum3 = tuple((l22[i] + l01[i] + l10[i]) % 3 for i in range(4))
                outside_s2 = {v for v in all_A_n2_q3 if v not in S2}
                neg_par = tuple((2 * x) % 3 for x in par_vec)
                check(
                    len(S2) == 79
                    and outside_s2 == {par_vec, neg_par}
                    and sum3 == par_vec,
                    "thm13_n2_q3_exact_S2_79_and_rank_ML_parity_eq_3",
                )
            elif n_r == 3:
                S3 = set(S2)
                for v1 in S2:
                    for v2 in L_all:
                        for c_sc in (1, 2):
                            S3.add(tuple((v1[i] + c_sc * v2[i]) % 3 for i in range(8)))
                in_s4 = any(
                    tuple((par_vec[i] - c_sc * v2[i]) % 3 for i in range(8)) in S3
                    for v2 in L_all
                    for c_sc in (1, 2)
                )
                all_n3_q3 = gen_cartesian_pow((0, 1, 2), 8)
                outside_s4 = []
                for vec_c in all_n3_q3:
                    if vec_c in S3:
                        continue
                    reached = any(
                        tuple((vec_c[i] - c_sc * v2[i]) % 3 for i in range(8)) in S3
                        for v2 in L_all
                        for c_sc in (1, 2)
                    )
                    if not reached:
                        outside_s4.append(vec_c)
                neg_par3 = tuple((2 * x) % 3 for x in par_vec)
                s4_size_n3 = 6561 - len(outside_s4)
                l222 = ml_tensor_vec((2, 2, 2), 3)
                odd_pts = ((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1))
                acc5 = [(-v) % 3 for v in l222]
                for pt_o in odd_pts:
                    lo = ml_tensor_vec(pt_o, 3)
                    acc5 = [(acc5[i] + lo[i]) % 3 for i in range(8)]
                check(
                    len(S2) == 973
                    and len(S3) == 4795
                    and s4_size_n3 == 6559
                    and set(outside_s4) == {par_vec, neg_par3}
                    and (par_vec not in S3)
                    and (not in_s4)
                    and tuple(acc5) == par_vec,
                    "thm13_n3_q3_exact_S4_6559_and_rank_ML_parity_eq_5_exceeds_2T_for_T2",
                )
                rank_stats["n3_q3"]["S3"] = len(S3)
                rank_stats["n3_q3"]["S4"] = s4_size_n3

    par2 = (1, 2, 2, 1)
    D_par0 = tuple(A for A in all_A_n2_q3 if (sum(par2[i] * A[i] for i in range(4)) % 3) == 0)
    check(len(D_par0) == 27, "cor2_D_parity0_size_27_of_81")

    branches_t1 = (
        (ml_tensor_vec((2, 2), 3), 1),
        (ml_tensor_vec((0, 1), 3), 1),
        (ml_tensor_vec((1, 0), 3), 2),
        (ml_tensor_vec((2, 1), 3), 2),
    )

    def _compute_rho_scaled_cyc3(oracle_list, branch_Ds):
        m = len(branch_Ds)
        mat = [[cyc_zero(3) for _ in range(m)] for _ in range(m)]
        for A in oracle_list:
            phases = [sum(D_b[i] * A[i] for i in range(4)) % 3 for D_b in branch_Ds]
            for r_i in range(m):
                for c_j in range(m):
                    e = (phases[c_j] - phases[r_i]) % 3
                    mat[r_i][c_j] = cyc_add(mat[r_i][c_j], cyc_zeta_pow(e, 3))
        return mat

    Ds_t1 = tuple(tuple((gam * L_v[i]) % 3 for i in range(4)) for L_v, gam in branches_t1)
    rho_t1_par0 = _compute_rho_scaled_cyc3(D_par0, Ds_t1)
    rho_t1_unif = _compute_rho_scaled_cyc3(all_A_n2_q3, Ds_t1)
    t1_exact_eq = all(
        cyc_scale(rho_t1_par0[i][j], 3) == rho_t1_unif[i][j]
        for i in range(4)
        for j in range(4)
    )
    record_inner_witness(16 * (27 + 81))
    check(t1_exact_eq, "cor2_T1_quantum_rho_exact_equal_Z_zeta3_zero_trace_dist")

    s2_n2 = {(0, 0, 0, 0)}
    L_n2_q3 = [ml_tensor_vec(z_pt, 3) for z_pt in gen_cartesian_pow((0, 1, 2), 2)]
    for v1 in L_n2_q3:
        for c1 in (1, 2):
            u1 = tuple((c1 * x) % 3 for x in v1)
            s2_n2.add(u1)
            for v2 in L_n2_q3:
                for c2 in (1, 2):
                    s2_n2.add(tuple((u1[i] + c2 * v2[i]) % 3 for i in range(4)))
    char_match_79 = True
    for E_vec in s2_n2:
        c_p0 = cyc_zero(3)
        for A in D_par0:
            c_p0 = cyc_add(c_p0, cyc_zeta_pow((-sum(E_vec[i] * A[i] for i in range(4))) % 3, 3))
        c_un = cyc_zero(3)
        for A in all_A_n2_q3:
            c_un = cyc_add(c_un, cyc_zeta_pow((-sum(E_vec[i] * A[i] for i in range(4))) % 3, 3))
        if cyc_scale(c_p0, 3) != c_un:
            char_match_79 = False
            break
    record_inner_witness(len(s2_n2))
    check(len(s2_n2) == 79 and char_match_79, "thm14_characteristic_fn_matches_all_79_rank_le2_modes")

    l22 = ml_tensor_vec((2, 2), 3)
    l01 = ml_tensor_vec((0, 1), 3)
    l10 = ml_tensor_vec((1, 0), 3)
    D_br0 = tuple((l22[i] + l01[i]) % 3 for i in range(4))
    D_br1 = tuple((-l10[i]) % 3 for i in range(4))
    rho_t2_par0 = _compute_rho_scaled_cyc3(D_par0, (D_br0, D_br1))
    rho_t2_unif = _compute_rho_scaled_cyc3(all_A_n2_q3, (D_br0, D_br1))
    acc_num_par0 = cyc_add(
        cyc_add(rho_t2_par0[0][0], rho_t2_par0[0][1]),
        cyc_add(rho_t2_par0[1][0], rho_t2_par0[1][1]),
    )
    acc_num_unif = cyc_add(
        cyc_add(rho_t2_unif[0][0], rho_t2_unif[0][1]),
        cyc_add(rho_t2_unif[1][0], rho_t2_unif[1][1]),
    )
    check(acc_num_par0[1] == 0 and acc_num_unif[1] == 0, "cor2_T2_accept_probs_exact_real_Z_zeta3")
    p_acc_par0 = Fraction(acc_num_par0[0], 4 * len(D_par0))
    p_acc_unif = Fraction(acc_num_unif[0], 4 * len(all_A_n2_q3))
    check(
        p_acc_par0 == F1 and p_acc_unif == FHALF and (p_acc_par0 - p_acc_unif) == FHALF,
        "cor2_T2_quantum_interference_sharpness_prob_1_vs_half",
    )

    records.append(
        f"M5|S_STATS:{rank_stats}|T1_EQ:{t1_exact_eq}|T2_ACC:{p_acc_par0},{p_acc_unif}"
    )
    return {
        "dual_shift_verified_Z_zeta3_and_Z_zeta5": True,
        "tensor_fock_rank_stats": rank_stats,
        "cp_vs_ml_rank_separation_F3": {"n1": (1, 2), "n2": (1, 3), "n3": (1, 5)},
        "t1_quantum_zero_trace_dist_n2_q3": t1_exact_eq,
        "t2_quantum_interference_probs_n2_q3": (str(p_acc_par0), str(p_acc_unif)),
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 6: SPECTRAL FORRELATION SUMCHECK, INVERSION, & DUAL-RAIL PROVER WALL
# ===========================================================================

def build_spectral_forrelation_restricted_K(A_set, B_set, n):
    """Exact rational |A| x |A| support block of K_{A,B} = Pi_A H_n Pi_B H_n Pi_A."""
    N = 1 << n
    o_b = [1 if y in B_set else 0 for y in range(N)]
    w_b = walsh_hadamard_int(o_b)
    A_sorted = sorted(A_set)
    sz = len(A_sorted)
    K = [[Fraction(w_b[A_sorted[i] ^ A_sorted[j]], N) for j in range(sz)] for i in range(sz)]
    return K, A_sorted


def is_affine_subspace_f2(subset):
    """Exact check whether a non-empty subset S of {0,1}^n is an affine subspace over F_2."""
    if not subset:
        return False
    sz = len(subset)
    if (sz & (sz - 1)) != 0:
        return False
    s_set = set(subset)
    anchor = next(iter(s_set))
    shifted = {x ^ anchor for x in s_set}
    for x in shifted:
        for y in shifted:
            if (x ^ y) not in shifted:
                return False
    return True


def schatten_traces_K(K, max_k):
    """Exact Fraction traces Tr(K^1), ..., Tr(K^{max_k})."""
    out = []
    cur = K
    for _ in range(max_k):
        out.append(mat_trace_frac(cur))
        cur = mat_mul_frac(cur, K)
    return tuple(out)


def rayleigh_quotient_frac(K, vec):
    """Exact rational Rayleigh quotient (v^T K v) / (v^T v)."""
    sz = len(vec)
    num = F0
    den = F0
    for i in range(sz):
        vi = vec[i]
        den += vi * vi
        if vi == F0:
            continue
        row = K[i]
        for j in range(sz):
            if vec[j] != F0 and row[j] != F0:
                num += vi * row[j] * vec[j]
    return fdiv(num, den)


def certify_lambda_max_lt(K, lam_ub):
    """Exact zero-float LDL^T certificate that lambda_max(K) < lam_ub strictly."""
    sz = len(K)
    mat = [
        [(lam_ub - K[i][j]) if i == j else (-K[i][j]) for j in range(sz)]
        for i in range(sz)
    ]
    ok, _ = ldl_check_psd_or_spd(mat, strict_spd=True)
    return ok


def phi_xor_fq(u, v, q):
    """Multilinear XOR map phi(u, v) = u + v - 2*u*v mod q."""
    return (u + v - 2 * u * v) % q


def _eval_qk_point_via_oracles(o_a_orc, o_b_orc, r_blocks):
    """Evaluate Q_k(r^{(1)}, ..., r^{(k)}) using k queries to O~_A and k queries to O~_B."""
    q = o_a_orc.q
    k = len(r_blocks)
    n = o_a_orc.n
    prod_val = 1
    for j in range(k):
        v_a = o_a_orc.query(r_blocks[j])
        prod_val = (prod_val * v_a) % q
    for j in range(k):
        r_cur = r_blocks[j]
        r_nxt = r_blocks[(j + 1) % k]
        phi_vec = tuple(phi_xor_fq(r_cur[i], r_nxt[i], q) for i in range(n))
        v_sb = eval_sg_via_mobius_oracle(o_b_orc, phi_vec)
        prod_val = (prod_val * v_sb) % q
    return prod_val


def _eval_qk_direct_table(o_a_tbl, w_b_tbl, n, q, r_blocks):
    """Direct evaluation of Q_k(r^{(1)}, ..., r^{(k)}) mod q."""
    k = len(r_blocks)
    prod_val = 1
    for j in range(k):
        prod_val = (prod_val * eval_mle_mod_q(o_a_tbl, r_blocks[j], q)) % q
    for j in range(k):
        r_cur = r_blocks[j]
        r_nxt = r_blocks[(j + 1) % k]
        phi_vec = tuple(phi_xor_fq(r_cur[i], r_nxt[i], q) for i in range(n))
        prod_val = (prod_val * eval_mle_mod_q(w_b_tbl, phi_vec, q)) % q
    return prod_val


def run_schatten_2k_sumcheck_protocol(A_set, B_set, n, k, q, claimed_c, challenges_kn, cheat_round=None):
    """Live execution of the kn-round, 2k-query IP^{O~} sumcheck for N^k * Tr(K_{A,B}^k) mod q."""
    N = 1 << n
    o_a_tbl = tuple(1 if x in A_set else 0 for x in range(N))
    o_b_tbl = tuple(1 if y in B_set else 0 for y in range(N))
    w_b_tbl = tuple(walsh_hadamard_int(o_b_tbl))

    o_a_orc = TrackedMLEOracle(o_a_tbl, n, q, "O~_A")
    o_b_orc = TrackedMLEOracle(o_b_tbl, n, q, "O~_B")

    total_vars = k * n
    if len(challenges_kn) != total_vars:
        raise RuntimeError("SCHATTEN_SUMCHECK_CHALLENGE_LEN_MISMATCH")

    r_blocks_all = tuple(tuple(challenges_kn[j * n : (j + 1) * n]) for j in range(k))
    for j in range(k):
        rc = r_blocks_all[j]
        rn = r_blocks_all[(j + 1) % k]
        for i in range(n):
            if phi_xor_fq(rc[i], rn[i], q) == 1:
                raise RuntimeError("SCHATTEN_CHALLENGE_HIT_POLE_1")

    cur_claim = claimed_c % q
    fixed_vals = []
    deg3_5th_point_checks = 0
    max_observed_deg = 0

    for rnd in range(1, total_vars + 1):
        rem_vars = total_vars - rnd
        n_tail = 1 << rem_vars
        vals_01234 = []
        for x_try in (0, 1, 2, 3, 4):
            acc = 0
            for mask in range(n_tail):
                full_vec = list(fixed_vals) + [x_try] + [
                    (mask >> (rem_vars - 1 - pos)) & 1 for pos in range(rem_vars)
                ]
                blocks = tuple(tuple(full_vec[j * n : (j + 1) * n]) for j in range(k))
                acc = (acc + _eval_qk_direct_table(o_a_tbl, w_b_tbl, n, q, blocks)) % q
            vals_01234.append(acc)
        poly = interp_deg3_from_0123_fq(vals_01234[:4], q)
        if eval_univariate_poly_fq(poly, 4, q) != vals_01234[4]:
            raise RuntimeError("SCHATTEN_DEGREE_EXCEEDS_3_AT_5TH_POINT")
        deg3_5th_point_checks += 1
        cur_deg = 0
        for d_idx in (3, 2, 1):
            if poly[d_idx] != 0:
                cur_deg = d_idx
                break
        if cur_deg > max_observed_deg:
            max_observed_deg = cur_deg

        if cheat_round is not None and rnd == cheat_round:
            delta = 11 % q
            poly = ((poly[0] + delta) % q, (poly[1] - 2 * delta) % q, poly[2], poly[3])

        p0 = eval_univariate_poly_fq(poly, 0, q)
        p1 = eval_univariate_poly_fq(poly, 1, q)
        if (p0 + p1) % q != cur_claim:
            return {
                "accepted": False,
                "failed_round": rnd,
                "a_queries": o_a_orc.query_count,
                "b_queries": o_b_orc.query_count,
                "rounds_completed": rnd,
                "deg3_5th_point_checks": deg3_5th_point_checks,
                "max_observed_deg": max_observed_deg,
            }
        r_t = challenges_kn[rnd - 1] % q
        cur_claim = eval_univariate_poly_fq(poly, r_t, q)
        fixed_vals.append(r_t)

    rhs = _eval_qk_point_via_oracles(o_a_orc, o_b_orc, r_blocks_all)
    accepted = (cur_claim == rhs)
    return {
        "accepted": accepted,
        "failed_round": None if accepted else total_vars + 1,
        "a_queries": o_a_orc.query_count,
        "b_queries": o_b_orc.query_count,
        "rounds_completed": total_vars,
        "final_claim": cur_claim,
        "final_rhs": rhs,
        "deg3_5th_point_checks": deg3_5th_point_checks,
        "max_observed_deg": max_observed_deg,
    }


def run_module_6_spectral_forrelation_sumcheck_and_inversion():
    set_section("M6_SPECTRAL_FORRELATION_SUMCHECK_AND_INVERSION")
    records = []

    V4 = linear_subspace_from_basis([0b1100, 0b0011])
    V4_perp = orthogonal_complement_f2(V4, 4)
    B4_no = {0b0000, 0b0001, 0b0100, 0b1010}
    K4_yes, _ = build_spectral_forrelation_restricted_K(V4, V4_perp, 4)
    K4_no, _ = build_spectral_forrelation_restricted_K(V4, B4_no, 4)
    tr4_yes = schatten_traces_K(K4_yes, 4)
    tr4_no = schatten_traces_K(K4_no, 4)
    check(
        len(V4) == 4 and len(V4_perp) == 4 and len(B4_no) == 4
        and tr4_yes == (F1, F1, F1, F1)
        and tr4_no[0] == F1
        and certify_lambda_max_lt(K4_no, Fraction(11, 20))
        and tr4_no[3] < fpow(Fraction(3, 5), 4),
        "thm18_n4_yes_eq1_vs_sizematched_no_ldl_and_schatten4",
    )

    V5 = linear_subspace_from_basis([0b10000, 0b01000, 0b00100])
    V5_perp = orthogonal_complement_f2(V5, 5)
    B5_no = {0b00000, 0b00101, 0b01010, 0b10011}
    K5_yes, _ = build_spectral_forrelation_restricted_K(V5, V5_perp, 5)
    K5_no, _ = build_spectral_forrelation_restricted_K(V5, B5_no, 5)
    tr5_yes = schatten_traces_K(K5_yes, 4)
    tr5_no = schatten_traces_K(K5_no, 4)
    check(
        len(V5) == 8 and len(V5_perp) == 4 and len(B5_no) == 4
        and tr5_yes == (F1, F1, F1, F1)
        and tr5_no[0] == F1
        and certify_lambda_max_lt(K5_no, Fraction(1, 2))
        and tr5_no[3] < fpow(Fraction(1, 2), 4) * 4,
        "thm18_n5_yes_eq1_vs_sizematched_no_ldl_lt_half",
    )

    V6 = linear_subspace_from_basis([0b100000, 0b010000, 0b001000])
    V6_perp = orthogonal_complement_f2(V6, 6)
    A6_ns8 = (V6 - {0}) | {0b000001}
    B6_ns8 = (V6_perp - {0}) | {0b001000}
    A6_ns9 = A6_ns8 | {0b000010}
    B6_ns9 = B6_ns8 | {0b010000}
    check(
        (not is_affine_subspace_f2(A6_ns8)) and (not is_affine_subspace_f2(B6_ns8))
        and (not is_affine_subspace_f2(A6_ns9)) and (not is_affine_subspace_f2(B6_ns9)),
        "thm18_n6_perturbed_yes_pairs_certified_non_affine",
    )
    K6_ns8, A6_ns8_ord = build_spectral_forrelation_restricted_K(A6_ns8, B6_ns8, 6)
    vec_ns8 = [F1 if x in V6 else F0 for x in A6_ns8_ord]
    ray_ns8 = rayleigh_quotient_frac(K6_ns8, vec_ns8)
    check(
        ray_ns8 == Fraction(43, 56)
        and ray_ns8 > Fraction(49, 64)
        and ray_ns8 > Fraction(3, 4)
        and certify_lambda_max_lt(K6_ns8, F1),
        "thm18_n6_nonsubgroup_delocalized_yes8_rayleigh_43_56_gt_3_4_and_lt_1",
    )
    K6_ns9, A6_ns9_ord = build_spectral_forrelation_restricted_K(A6_ns9, B6_ns9, 6)
    vec_ns9 = [F1 if x in V6 else F0 for x in A6_ns9_ord]
    ray_ns9 = rayleigh_quotient_frac(K6_ns9, vec_ns9)
    check(
        len(A6_ns9) == 9
        and ray_ns9 == Fraction(345, 448)
        and ray_ns9 >= Fraction(49, 64)
        and certify_lambda_max_lt(K6_ns9, F1),
        "thm18_n6_nonsubgroup_delocalized_yes9_non_pow2_size_rayleigh_345_448",
    )

    C6_code = linear_subspace_from_basis([0b110100, 0b101010, 0b011001])
    C6_perp = orthogonal_complement_f2(C6_code, 6)

    def _rot_r1_6(x):
        return ((x & 1) << 5) | (x >> 1)

    C6_perp_rot = {_rot_r1_6(y) for y in C6_perp}
    check(
        len(C6_code) == 8 and len(C6_perp) == 8 and len(C6_perp_rot) == 8
        and (C6_perp & C6_perp_rot) == {0},
        "prop2_n6_633_code_disjoint_rotated_dual",
    )
    K6_c_yes, _ = build_spectral_forrelation_restricted_K(C6_code, C6_perp, 6)
    K6_c_no, _ = build_spectral_forrelation_restricted_K(C6_code, C6_perp_rot, 6)
    tr6_c_yes = schatten_traces_K(K6_c_yes, 4)
    tr6_c_no = schatten_traces_K(K6_c_no, 4)
    check(
        tr6_c_yes == (F1, F1, F1, F1)
        and tr6_c_no == (F1, Fraction(1, 8), Fraction(1, 64), Fraction(1, 512))
        and certify_lambda_max_lt(K6_c_no, Fraction(1, 7)),
        "prop2_n6_633_exact_8x_spectral_gap_1_vs_1_8_and_schatten_table",
    )

    # Theorem 19: General-n (n >= 2k + 5) Schatten-2k inversion family
    W6_no = linear_subspace_from_basis([0b100000, 0b010000, 0b001000, 0b000100])
    U6_no = linear_subspace_from_basis([0b100000, 0b010000, 0b001000, 0b000010])
    K6_inv_no, _ = build_spectral_forrelation_restricted_K(W6_no, U6_no, 6)
    tr6_inv_no = schatten_traces_K(K6_inv_no, 4)

    V6_s = linear_subspace_from_basis([0b000010, 0b000001])
    B6_inv_yes = orthogonal_complement_f2(V6_s, 6)
    A6_inv_yes = set(V6_s) | {(c << 2) for c in range(1, 13)}
    K6_inv_yes, A6_inv_yes_ord = build_spectral_forrelation_restricted_K(A6_inv_yes, B6_inv_yes, 6)
    tr6_inv_yes = schatten_traces_K(K6_inv_yes, 4)
    vec_inv_yes = [F1 if x in V6_s else F0 for x in A6_inv_yes_ord]
    check(
        len(W6_no) == 16 and len(U6_no) == 16 and len(A6_inv_yes) == 16 and len(B6_inv_yes) == 16
        and rayleigh_quotient_frac(K6_inv_yes, vec_inv_yes) == F1
        and certify_lambda_max_lt(K6_inv_no, Fraction(51, 100))
        and tr6_inv_yes == (Fraction(4, 1), Fraction(7, 4), Fraction(19, 16), Fraction(67, 64))
        and tr6_inv_no == (Fraction(4, 1), Fraction(2, 1), Fraction(1, 1), Fraction(1, 2))
        and tr6_inv_yes[0] == tr6_inv_no[0]
        and tr6_inv_no[1] > tr6_inv_yes[1]
        and tr6_inv_yes[2] > tr6_inv_no[2],
        "aux_n6_restricted_16x16_k2_schatten_inversion_1_vs_1_2_NO_2_gt_YES_7_4",
    )

    coset_occ_verified = {}
    for n_c in (9, 10):
        W_c = linear_subspace_from_basis([1 << (n_c - 1 - j) for j in range(n_c - 3)])
        U_c = linear_subspace_from_basis(
            [1 << (n_c - 1 - j) for j in range(n_c - 4)] + [1 << 2]
        )
        sz_ab = len(W_c)
        W_c_perp = orthogonal_complement_f2(W_c, n_c)
        inter_c = W_c_perp & U_c
        mult_no_derived = len(U_c) // len(inter_c)
        eig_no_derived = Fraction(len(inter_c) * len(W_c), 1 << n_c)
        V_c = linear_subspace_from_basis([1 << 2, 1 << 1, 1])
        B_c_yes = orthogonal_complement_f2(V_c, n_c)
        single_cosets_derived = sz_ab - len(V_c)
        A_c_yes = set(V_c) | {(cos_id << 3) for cos_id in range(1, single_cosets_derived + 1)}
        occ_hist = {}
        for cos_id in range(sz_ab):
            cnt_here = sum(1 for x in A_c_yes if (x >> 3) == cos_id)
            occ_hist[cnt_here] = occ_hist.get(cnt_here, 0) + 1
        tr_yes_c = tuple(
            sum(
                Fraction(occ_cnt * int_pow(sz_here, kk), int_pow(len(V_c), kk))
                for sz_here, occ_cnt in occ_hist.items()
                if sz_here > 0
            )
            for kk in (1, 2, 3, 4)
        )
        tr_no_c = tuple(Fraction(mult_no_derived, 1) * fpow(eig_no_derived, kk) for kk in (1, 2, 3, 4))
        check(
            len(W_c) == (1 << (n_c - 3)) and len(U_c) == sz_ab and len(W_c_perp) == 8 and len(inter_c) == 2
            and mult_no_derived == (1 << (n_c - 4)) and eig_no_derived == Fraction(1, 4)
            and len(A_c_yes) == sz_ab and len(B_c_yes) == sz_ab
            and occ_hist == {8: 1, 1: single_cosets_derived, 0: 7}
            and tr_yes_c[0] == tr_no_c[0]
            and tr_no_c[1] > tr_yes_c[1]
            and tr_yes_c[2] > tr_no_c[2],
            f"thm19_n{n_c}_literal_coset_occupancy_and_full_gap_1_vs_1_4_k2_inversion",
        )
        coset_occ_verified[n_c] = (str(tr_yes_c[1]), str(tr_no_c[1]))

    quant_k_ok = 0
    for k_q in range(2, 51):
        n_q = 2 * k_q + 5
        M_q = 1 << (n_q - 4)
        d_q = n_q - 3
        avail_other_cosets = (1 << (n_q - 3)) - 1
        needed_singletons = (1 << d_q) - 8
        tr_no_q = Fraction(M_q, int_pow(4, k_q))
        tr_yes_q = F1 + Fraction(needed_singletons, int_pow(8, k_q))
        if not (
            n_q >= 5
            and M_q == 2 * int_pow(4, k_q)
            and needed_singletons <= avail_other_cosets
            and M_q * ((1 << k_q) - 2) > int_pow(8, k_q) - 8
            and tr_no_q == Fraction(2, 1)
            and tr_yes_q < tr_no_q
        ):
            raise RuntimeError(f"QUANT_SCHATTEN_INV_FAILED_k{k_q}")
        quant_k_ok += 1
    record_inner_witness(quant_k_ok)
    check(quant_k_ok == 49, "thm19_quantitative_schatten_inversion_diag_n_2k_plus_5_k2_to_50")

    nondiag_ok = 0
    for k_nd in range(2, 13):
        for n_nd in (2 * k_nd + 6, 2 * k_nd + 10, 35):
            if n_nd < 2 * k_nd + 5:
                continue
            M_nd = 1 << (n_nd - 4)
            avail_nd = (1 << (n_nd - 3)) - 1
            needed_nd = 2 * M_nd - 8
            tr_no_nd = Fraction(M_nd, int_pow(4, k_nd))
            tr_yes_nd = F1 + Fraction(needed_nd, int_pow(8, k_nd))
            if not (
                M_nd >= 2 * int_pow(4, k_nd)
                and needed_nd <= avail_nd
                and M_nd * ((1 << k_nd) - 2) > int_pow(8, k_nd) - 8
                and tr_no_nd > tr_yes_nd
            ):
                raise RuntimeError(f"NONDIAG_SCHATTEN_INV_FAILED_n{n_nd}_k{k_nd}")
            nondiag_ok += 1
    k1_eq_ok = 0
    for n_k1 in range(9, 36):
        M_k1 = 1 << (n_k1 - 4)
        tr_no_k1 = Fraction(M_k1, 4)
        tr_yes_k1 = F1 + Fraction(2 * M_k1 - 8, 8)
        if tr_no_k1 != tr_yes_k1:
            raise RuntimeError(f"K1_EQUAL_FIRST_MOMENT_FAILED_n{n_k1}")
        k1_eq_ok += 1
    record_inner_witness(nondiag_ok + k1_eq_ok)
    check(
        nondiag_ok == 33 and k1_eq_ok == 27,
        "thm19_nondiagonal_all_n_ge_2k_plus_5_and_k1_equal_first_moments",
    )

    def _select_spectral_k_exact(c_fr, s_fr, n_val):
        pow2 = 1 << (n_val + 1)
        k_cur = 2
        while True:
            if fpow(c_fr, k_cur) >= pow2 * fpow(s_fr, k_cur):
                return k_cur
            k_cur += 1

    k_sel_cases = {}
    for c_fr, s_fr, n_val, want_k in (
        (F1, Fraction(1, 4), 6, 4),
        (F1, Fraction(1, 4), 10, 6),
        (Fraction(3, 4), FHALF, 6, 12),
        (Fraction(2, 3), Fraction(1, 3), 10, 11),
    ):
        k_sel = _select_spectral_k_exact(c_fr, s_fr, n_val)
        check(
            k_sel == want_k
            and fpow(c_fr, k_sel) >= (1 << (n_val + 1)) * fpow(s_fr, k_sel)
            and (k_sel == 2 or fpow(c_fr, k_sel - 1) < (1 << (n_val + 1)) * fpow(s_fr, k_sel - 1)),
            f"thm18_exact_rational_k_select_n{n_val}_k{want_k}",
        )
        k_sel_cases[f"{c_fr}_vs_{s_fr}_n{n_val}"] = k_sel

    V3 = linear_subspace_from_basis([0b100, 0b010])
    V3_perp = orthogonal_complement_f2(V3, 3)
    B3_no = {0b000, 0b111}
    K3_yes, _ = build_spectral_forrelation_restricted_K(V3, V3_perp, 3)
    K3_no, _ = build_spectral_forrelation_restricted_K(V3, B3_no, 3)
    tr3_yes = schatten_traces_K(K3_yes, 3)
    tr3_no = schatten_traces_K(K3_no, 3)

    check(is_prime_int(4099) and 4099 > 4096, "thm18_prime_4099_exceeds_2pow12")

    sc_runs = (
        ("k2_n3_yes", V3, V3_perp, 3, 2, 1031, frac_to_exact_int(tr3_yes[1] * 64), (3, 7, 11, 17, 23, 29)),
        ("k2_n3_no", V3, B3_no, 3, 2, 1031, frac_to_exact_int(tr3_no[1] * 64), (3, 7, 11, 17, 23, 29)),
        ("k3_n3_yes", V3, V3_perp, 3, 3, 4099, frac_to_exact_int(tr3_yes[2] * 512), (2, 5, 9, 13, 19, 27, 31, 41, 53)),
        ("k3_n3_no", V3, B3_no, 3, 3, 4099, frac_to_exact_int(tr3_no[2] * 512), (2, 5, 9, 13, 19, 27, 31, 41, 53)),
        ("k2_n4_yes", V4, V4_perp, 4, 2, 4099, frac_to_exact_int(tr4_yes[1] * 256), (3, 5, 11, 17, 23, 29, 37, 43)),
        ("k2_n4_no", V4, B4_no, 4, 2, 4099, frac_to_exact_int(tr4_no[1] * 256), (3, 5, 11, 17, 23, 29, 37, 43)),
    )
    total_deg3_5th_pt_checks = 0
    max_schatten_deg_obs = 0
    for lbl, As, Bs, n_i, k_i, q_i, exact_int_val, ch_i in sc_runs:
        res_h = run_schatten_2k_sumcheck_protocol(As, Bs, n_i, k_i, q_i, exact_int_val % q_i, ch_i)
        total_deg3_5th_pt_checks += res_h["deg3_5th_point_checks"]
        if res_h["max_observed_deg"] > max_schatten_deg_obs:
            max_schatten_deg_obs = res_h["max_observed_deg"]
        check(
            res_h["accepted"]
            and res_h["rounds_completed"] == k_i * n_i
            and res_h["deg3_5th_point_checks"] == k_i * n_i
            and res_h["max_observed_deg"] <= 3
            and res_h["a_queries"] == k_i
            and res_h["b_queries"] == k_i,
            f"thm18_schatten_sumcheck_honest_{lbl}_kn_rounds_2k_queries",
        )
        for bad_r in (1, (k_i * n_i) >> 1, k_i * n_i):
            res_c = run_schatten_2k_sumcheck_protocol(
                As, Bs, n_i, k_i, q_i, exact_int_val % q_i, ch_i, cheat_round=bad_r
            )
            check(not res_c["accepted"], f"thm18_schatten_sumcheck_cheat_{lbl}_r{bad_r}_rejected")
    record_inner_witness(total_deg3_5th_pt_checks)
    check(
        total_deg3_5th_pt_checks == 46 and max_schatten_deg_obs == 3,
        "thm18_schatten_sumcheck_all_46_rounds_5th_point_cubic_consistency",
    )

    # Theorem 18(2) rank-based bounded-coin rejection-sampling regressions at q = 17, 257 (Fermat primes 2^m + 1)
    # plus exact reproduction of why the naive ceil(log2 q)-bit sampler fails at (n=1, k=3, q=17, eps=3/128, L=7)
    def _rank_map_skip_forbidden(rank_idx, sorted_forb):
        val = rank_idx
        for f_el in sorted_forb:
            if val >= f_el:
                val += 1
            else:
                break
        return val

    def _forbidden_phi_partner(u_val, q_mod):
        den = (1 - 2 * u_val) % q_mod
        if den == 0:
            return None
        return ((1 + mod_inv(den, q_mod)) * mod_inv(2, q_mod)) % q_mod

    rank_sampler_ok = True
    rank_bijection_evals = 0
    for q_rb in (17, 257):
        # Test zero, one, two distinct, and coincident forbidden sets
        forb_cases = (
            (),
            (1,),
            (1, 6),
            tuple(sorted({1, 1})),
        )
        for forb_t in forb_cases:
            d_adm = q_rb - len(forb_t)
            b_bits = (d_adm - 1).bit_length()
            if Fraction(d_adm, 1 << b_bits) < FHALF:
                rank_sampler_ok = False
            mapped = [_rank_map_skip_forbidden(r_idx, forb_t) for r_idx in range(d_adm)]
            want_set = set(range(q_rb)) - set(forb_t)
            if len(mapped) != d_adm or set(mapped) != want_set:
                rank_sampler_ok = False
            rank_bijection_evals += d_adm

    # Exact history enumeration at n=1, k=3, q=17, eps=3/128, L=7
    q_ce = 17
    eps_ce = Fraction(3, 128)
    L_ce = 7

    def _succ_old_5bit(d_adm):
        return F1 - fpow(Fraction(32 - d_adm, 32), L_ce)

    def _succ_new_rank(d_adm):
        b_adm = (d_adm - 1).bit_length()
        return F1 - fpow(Fraction((1 << b_adm) - d_adm, 1 << b_adm), L_ce)

    p_succ_old = F0
    p_succ_new = F0
    hist_cnt_ce = 0
    d3_hist_ce = {}
    for r1 in range(q_ce):
        f2 = _forbidden_phi_partner(r1, q_ce)
        forb2 = () if f2 is None else (f2,)
        d2 = q_ce - len(forb2)
        for r2 in range(q_ce):
            if r2 in forb2:
                continue
            f3a = _forbidden_phi_partner(r2, q_ce)
            f3b = _forbidden_phi_partner(r1, q_ce)
            forb3 = tuple(sorted({v for v in (f3a, f3b) if v is not None}))
            d3 = q_ce - len(forb3)
            d3_hist_ce[d3] = d3_hist_ce.get(d3, 0) + 1
            hist_cnt_ce += 1
            wt_h = Fraction(1, q_ce * d2)
            p_succ_old += wt_h * _succ_old_5bit(q_ce) * _succ_old_5bit(d2) * _succ_old_5bit(d3)
            p_succ_new += wt_h * _succ_new_rank(q_ce) * _succ_new_rank(d2) * _succ_new_rank(d3)
    p_abort_old = F1 - p_succ_old
    p_abort_new = F1 - p_succ_new
    old_excess = p_abort_old - eps_ce
    want_old_excess = Fraction(9525782292960275890419044975, 40564819207303340847894502572032)
    record_inner_witness(rank_bijection_evals + hist_cnt_ce)
    check(
        rank_sampler_ok
        and _forbidden_phi_partner(0, 17) == 1
        and _forbidden_phi_partner(2, 17) == 6
        and d3_hist_ce == {17: 1, 16: 46, 15: 226}
        and old_excess == want_old_excess and p_abort_old > eps_ce
        and p_abort_new < eps_ce
        and (3 * fpow(FHALF, L_ce) == eps_ce),
        "thm18_rank_based_bounded_coin_sampler_q17_q257_and_old_5bit_counterexample",
    )

    # Theorem 20: Dual-Rail difference-of-squares fixed all-zero-prefix prover wall
    dr_ok = 0
    for m_dr in (2, 3):
        M_dr = 1 << m_dr
        n_dr = m_dr + 1
        N_dr = 1 << n_dr
        for seed_dr in range(6):
            a_pm = list(make_deterministic_pm1(m_dr, 3000 + 20 * m_dr + seed_dr))
            a_pm[0] = 1
            b_pm = make_deterministic_pm1(m_dr, 4000 + 20 * m_dr + seed_dr)
            a_bits = [1 if v == 1 else 0 for v in a_pm]
            b_bits = [0 if v == 1 else 1 for v in b_pm]
            o_a = [a_bits[z] for z in range(M_dr)] + [1 - a_bits[z] for z in range(M_dr)]
            o_b = [b_bits[w] for w in range(M_dr)] + [1 if w == 0 else 0 for w in range(M_dr)]
            w_b = walsh_hadamard_int(o_b)
            lhs_sum = sum(o_a[x] * w_b[x] * w_b[x] for x in range(N_dr))
            rhs_exact = M_dr * (sum(b_bits) + 1) + M_dr - exact_forrelation_sum_int(tuple(a_pm), b_pm)
            if lhs_sum != rhs_exact or o_a[0] != 1:
                raise RuntimeError("DUAL_RAIL_DIFF_SQUARES_MISMATCH")
            b_card = sum(o_b)
            c_block_k3 = sum(o_a[0] * o_a[0] * o_a[x] * w_b[0] * w_b[x] * w_b[x] for x in range(N_dr))
            if c_block_k3 != b_card * lhs_sum:
                raise RuntimeError("DUAL_RAIL_K3_BOUNDARY_MISMATCH")
            dr_ok += 1
    record_inner_witness(dr_ok)
    check(dr_ok == 12, "thm20_dual_rail_diff_squares_prover_wall_exact_m2_and_m3")

    # Proposition 2 (part): 44/44 degree-<=2 Walsh blindness on [6, 3, 3] code pair
    o_a_633 = [1 if x in C6_code else 0 for x in range(64)]
    o_b_yes_633 = [1 if y in C6_perp else 0 for y in range(64)]
    o_b_no_633 = [1 if y in C6_perp_rot else 0 for y in range(64)]
    w_a_633 = walsh_hadamard_int(o_a_633)
    w_by_633 = walsh_hadamard_int(o_b_yes_633)
    w_bn_633 = walsh_hadamard_int(o_b_no_633)

    deg_le2_masks = [u for u in range(64) if u.bit_count() <= 2]
    check(len(deg_le2_masks) == 22, "prop2_deg_le2_mask_count_22")
    all_deg2_match = True
    for u in deg_le2_masks:
        want_val = 8 if u == 0 else 0
        if w_a_633[u] != want_val or w_by_633[u] != want_val or w_bn_633[u] != want_val:
            all_deg2_match = False
            break
    record_inner_witness(44)
    check(all_deg2_match, "prop2_633_all_44_deg_le2_multilinear_moments_bit_for_bit_blind")

    deg3_diff = sum(1 for u in range(64) if u.bit_count() == 3 and w_by_633[u] != w_bn_633[u])
    check(deg3_diff == 8, "prop2_633_first_distinguishing_walsh_degree_is_3_8_modes")

    records.append(
        f"M6|NS8:{ray_ns8}|INV6:{tr6_inv_yes[1]}<{tr6_inv_no[1]}|COSET:{coset_occ_verified}|Q50:{quant_k_ok}|ND:{nondiag_ok}|KSEL:{k_sel_cases}|RANK17_257_OK|BLIND44:DEG3={deg3_diff}"
    )
    return {
        "n6_nonsubgroup_yes8_rayleigh": str(ray_ns8),
        "n6_nonsubgroup_yes9_rayleigh": str(ray_ns9),
        "n6_633_spectral_gap": "1 vs 1/8",
        "n6_restricted_16x16_k2_inversion": (str(tr6_inv_yes[1]), str(tr6_inv_no[1])),
        "literal_coset_occupancy_k2_inversions": coset_occ_verified,
        "quantitative_diag_n_2k_plus_5_k2_to_50": quant_k_ok,
        "quantitative_nondiag_n_ge_2k_plus_5_cases": nondiag_ok,
        "k1_equal_first_moments_n9_to_35": k1_eq_ok,
        "exact_rational_k_selection": k_sel_cases,
        "schatten_sumcheck_runs_verified": len(sc_runs),
        "schatten_sumcheck_individual_deg_verified": max_schatten_deg_obs,
        "schatten_sumcheck_5th_point_checks": total_deg3_5th_pt_checks,
        "rank_based_sampler_q17_q257_and_old_5bit_ce_verified": True,
        "dual_rail_fixed_zero_prefix_cases": dr_ok,
        "code_633_deg_le2_blind_moments": 2 * len(deg_le2_masks),
        "code_633_deg3_distinguishing_modes": deg3_diff,
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 7: AUDITED AFFINE SPECTRAL ENSEMBLES & QCMA CONDITIONING WITNESSES
# ===========================================================================

def eval_coset_product_character_formula(C_perp, card_C, shift_a, z_pt, n, q):
    """Evaluate exact coset product-character formula for O~_{C + a}(z) mod q."""
    inv_N = mod_inv((1 << n) % q, q)
    scale = (card_C * inv_N) % q
    w = [(1 - 2 * z_j) % q for z_j in z_pt]
    acc = 0
    for u in C_perp:
        term = 1
        for j in range(n):
            if (u >> (n - 1 - j)) & 1:
                term = (term * w[j]) % q
        if bit_parity(u & shift_a):
            acc = (acc - term) % q
        else:
            acc = (acc + term) % q
    return (scale * acc) % q


def _coset_mle_histogram(C_perp, card_C, z_pt, n, q):
    """Exact count histogram over all 2^n coset shifts a in F_2^n of O~_{C + a}(z_pt) mod q."""
    inv_N = mod_inv((1 << n) % q, q)
    scale = (card_C * inv_N) % q
    w = [(1 - 2 * z_j) % q for z_j in z_pt]
    terms = []
    for u in C_perp:
        val = 1
        for j in range(n):
            if (u >> (n - 1 - j)) & 1:
                val = (val * w[j]) % q
        terms.append((u, val))
    hist = [0] * q
    for a in range(1 << n):
        acc = 0
        for u, val in terms:
            if bit_parity(u & a):
                acc = (acc - val) % q
            else:
                acc = (acc + val) % q
        hist[(acc * scale) % q] += 1
    return tuple(hist)


def _apply_coord_perm_subset(S, perm, n):
    out = set()
    for x in S:
        y = 0
        for j in range(n):
            bit = (x >> (n - 1 - perm[j])) & 1
            y = (y << 1) | bit
        out.add(y)
    return frozenset(out)


def _weight_enumerator(S, n):
    return tuple(sum(1 for x in S if x.bit_count() == w) for w in range(n + 1))


def run_module_7_audited_ensembles_and_qcma_conditioning():
    set_section("M7_AUDITED_ENSEMBLES_AND_QCMA_CONDITIONING")
    records = []

    subs_n4_set = set()
    for a in range(1, 16):
        for b in range(1, 16):
            if b != a:
                subs_n4_set.add(frozenset((0, a, b, a ^ b)))
    subs_n4 = tuple(sorted(subs_n4_set, key=lambda s: tuple(sorted(s))))
    check(len(subs_n4) == 35, "prop2_grassmannian_Gr2_F2_4_exact_size_35")
    subs_n4_perp = {V: orthogonal_complement_f2(V, 4) for V in subs_n4}

    formula_n4_ok = True
    for q_f in (3, 5):
        for V in subs_n4[:5]:
            Vp = subs_n4_perp[V]
            for a_sh in (0, 3, 9, 14):
                coset = {x ^ a_sh for x in V}
                tbl = tuple(1 if x in coset else 0 for x in range(16))
                for pt_f in ((0, 0, 0, 0), (2, 2, 2, 2), (2, 2, 0, 0), (1, 2, 0, 2)):
                    lhs = eval_mle_mod_q(tbl, pt_f, q_f)
                    rhs = eval_coset_product_character_formula(Vp, 4, a_sh, pt_f, 4, q_f)
                    if lhs != rhs:
                        formula_n4_ok = False
                        break
    record_inner_witness(2 * 5 * 4 * 4)
    check(formula_n4_ok, "prop2_coset_product_character_formula_exact_n4_q3_q5")

    C6 = linear_subspace_from_basis([0b110100, 0b101010, 0b011001])
    C6_perp = orthogonal_complement_f2(C6, 6)

    def _rot_r1_6(x):
        return ((x & 1) << 5) | (x >> 1)

    C6_perp_rot = frozenset(_rot_r1_6(y) for y in C6_perp)
    C6_rot_dual = orthogonal_complement_f2(C6_perp_rot, 6)
    we_c6 = _weight_enumerator(C6, 6)
    check(
        len(C6) == 8 and len(C6_perp) == 8 and len(C6_perp_rot) == 8
        and (C6_perp & C6_perp_rot) == frozenset((0,))
        and we_c6 == (1, 0, 0, 4, 3, 0, 0)
        and _weight_enumerator(C6_perp, 6) == we_c6
        and _weight_enumerator(C6_perp_rot, 6) == we_c6,
        "prop2_633_code_identical_weight_enumerator_1_0_0_4_3_0_0",
    )

    formula_n6_ok = True
    for q_f6 in (5, 7):
        for S_c, S_p in ((C6, C6_perp), (C6_perp, C6), (C6_perp_rot, C6_rot_dual)):
            for a_sh in (0, 5, 27, 63):
                coset = {x ^ a_sh for x in S_c}
                tbl = tuple(1 if x in coset else 0 for x in range(64))
                for pt_6 in ((2, 2, 2, 2, 2, 2), (2, 2, 2, 0, 0, 0), (0, 1, 2, 3, 4, 2)):
                    lhs = eval_mle_mod_q(tbl, pt_6, q_f6)
                    rhs = eval_coset_product_character_formula(S_p, 8, a_sh, pt_6, 6, q_f6)
                    if lhs != rhs:
                        formula_n6_ok = False
                        break
    record_inner_witness(2 * 3 * 4 * 3)
    check(formula_n6_ok, "prop2_coset_product_character_formula_exact_n6_633_q5_q7")

    inv2_7 = mod_inv(2, 7)
    inv8_7 = mod_inv(8, 7)
    mid_7 = (inv2_7,) * 6
    mid_blind_ok = (
        eval_coset_product_character_formula(C6, 8, 0, mid_7, 6, 7) == inv8_7
        and eval_coset_product_character_formula(C6_rot_dual, 8, 0, mid_7, 6, 7) == inv8_7
    )
    mid_supports_checked = 1
    for j1 in range(6):
        for j2 in range(j1, 6):
            mid_supports_checked += 1
            pt_p = list(mid_7)
            pt_p[j1] = 2
            pt_p[j2] = 5
            v_y = eval_coset_product_character_formula(C6, 8, 0, tuple(pt_p), 6, 7)
            v_n = eval_coset_product_character_formula(C6_rot_dual, 8, 0, tuple(pt_p), 6, 7)
            if v_y != inv8_7 or v_n != inv8_7:
                mid_blind_ok = False
                break
    pt_3d = list(mid_7)
    for j_c in (0, 1, 3):
        pt_3d[j_c] = 0
    v_y3 = eval_coset_product_character_formula(C6, 8, 0, tuple(pt_3d), 6, 7)
    v_n3 = eval_coset_product_character_formula(C6_rot_dual, 8, 0, tuple(pt_3d), 6, 7)
    record_inner_witness(mid_supports_checked * 2)
    check(
        mid_supports_checked == 22 and mid_blind_ok and v_y3 != v_n3,
        "prop2_midpoint_22_supports_44_evals_order_le2_blind_and_order3_distinguish_633_q7",
    )

    n4_tvds = {}
    for q_4 in (3, 5):
        for lbl4, pt4 in (
            ("point_0000", (0, 0, 0, 0)),
            ("diag_2222", (2, 2, 2, 2)),
            ("subcube_2200", (2, 2, 0, 0)),
        ):
            hA = {V: _coset_mle_histogram(subs_n4_perp[V], 4, pt4, 4, q_4) for V in subs_n4}
            hB = {V: _coset_mle_histogram(V, 4, pt4, 4, q_4) for V in subs_n4}
            avgA = [Fraction(sum(hA[V][r] for V in subs_n4), 35 * 16) for r in range(q_4)]
            avgB = [Fraction(sum(hB[V][r] for V in subs_n4), 35 * 16) for r in range(q_4)]
            check(sum(avgA, F0) == F1 and sum(avgB, F0) == F1, f"prop2_n4_q{q_4}_{lbl4}_marginals_sum_1", "structural_probe")
            tvd_acc = F0
            for rA in range(q_4):
                for rB in range(q_4):
                    p_y = Fraction(sum(hA[V][rA] * hB[V][rB] for V in subs_n4), 35 * 256)
                    p_n = avgA[rA] * avgB[rB]
                    tvd_acc += abs(p_y - p_n)
            tvd = fdiv(tvd_acc, 2)
            n4_tvds[f"q{q_4}_{lbl4}"] = str(tvd)
            record_inner_witness(35)
    check(
        n4_tvds["q3_point_0000"] == "0"
        and n4_tvds["q3_diag_2222"] == "0"
        and n4_tvds["q3_subcube_2200"] == "117/1960"
        and n4_tvds["q5_point_0000"] == "0"
        and n4_tvds["q5_diag_2222"] == "13/50"
        and n4_tvds["q5_subcube_2200"] == "41/700",
        "prop2_n4_grassmannian_exact_T2_point_blind_vs_macwilliams_multilinear_leak",
    )

    perms_6 = gen_permutations(range(6))
    check(len(perms_6) == 720, "prop2_S6_size_720")
    perm_triples = []
    unique_codes = set()
    for pm in perms_6:
        c_i = _apply_coord_perm_subset(C6, pm, 6)
        cp_i = _apply_coord_perm_subset(C6_perp, pm, 6)
        cpr_i = _apply_coord_perm_subset(C6_perp_rot, pm, 6)
        perm_triples.append((c_i, cp_i, cpr_i))
        unique_codes.add(c_i)
        unique_codes.add(cp_i)
        unique_codes.add(cpr_i)
    code_duals = {S: orthogonal_complement_f2(S, 6) for S in unique_codes}
    check(len(unique_codes) == 30, "prop2_633_S6_orbit_exact_30_distinct_codes")

    cnt_yes_B = {}
    cnt_no_B = {}
    for _, cp_i, cpr_i in perm_triples:
        cnt_yes_B[cp_i] = cnt_yes_B.get(cp_i, 0) + 1
        cnt_no_B[cpr_i] = cnt_no_B.get(cpr_i, 0) + 1
    check(cnt_yes_B == cnt_no_B, "prop2_633_S6_orbit_exact_identical_T1_marginals")

    n6_tvds = {}
    for q_6 in (5, 7):
        for lbl6, pt6 in (
            ("point_000000", (0, 0, 0, 0, 0, 0)),
            ("sym_222222", (2, 2, 2, 2, 2, 2)),
            ("asym_222000", (2, 2, 2, 0, 0, 0)),
            ("asym_012342", (0, 1, 2, 3, 4, 2)),
        ):
            h_cache = {S: _coset_mle_histogram(code_duals[S], 8, pt6, 6, q_6) for S in unique_codes}
            yes_j = [[0] * q_6 for _ in range(q_6)]
            no_j = [[0] * q_6 for _ in range(q_6)]
            for c_i, cp_i, cpr_i in perm_triples:
                hA = h_cache[c_i]
                hBy = h_cache[cp_i]
                hBn = h_cache[cpr_i]
                for rA in range(q_6):
                    va = hA[rA]
                    if va == 0:
                        continue
                    for rB in range(q_6):
                        yes_j[rA][rB] += va * hBy[rB]
                        no_j[rA][rB] += va * hBn[rB]
            den6 = 720 * 64 * 64
            tvd6 = Fraction(
                sum(abs(yes_j[rA][rB] - no_j[rA][rB]) for rA in range(q_6) for rB in range(q_6)),
                2 * den6,
            )
            n6_tvds[f"q{q_6}_{lbl6}"] = str(tvd6)
            record_inner_witness(720)
    check(
        n6_tvds["q5_point_000000"] == "0"
        and n6_tvds["q5_sym_222222"] == "0"
        and n6_tvds["q5_asym_222000"] == "9/160"
        and n6_tvds["q5_asym_012342"] == "9/160"
        and n6_tvds["q7_point_000000"] == "0"
        and n6_tvds["q7_sym_222222"] == "0"
        and n6_tvds["q7_asym_222000"] == "1/10"
        and n6_tvds["q7_asym_012342"] == "33/320",
        "prop2_n6_633_S6_orbit_exact_sym_blind_vs_asym_subcube_leak",
    )

    def _exact_coset_avg_antisym_prob(C_sub, d_int, n_bits):
        N_b = 1 << n_bits
        hits = 0
        for a_sh in range(N_b):
            in0 = a_sh in C_sub
            ind = (a_sh ^ d_int) in C_sub
            if in0 != ind:
                hits += 1
        return Fraction(hits, 2 * N_b)

    d4_q = 0b0001
    p_avg_n4 = {V: _exact_coset_avg_antisym_prob(V, d4_q, 4) for V in subs_n4}
    id_n4_ok = all(
        p_avg_n4[V] == (F0 if d4_q in V else Fraction(1, 4))
        for V in subs_n4
    )
    p_yes_n4_q = fdiv(sum((p_avg_n4[V] * p_avg_n4[subs_n4_perp[V]] for V in subs_n4), F0), 35)
    mean_pA_n4 = fdiv(sum(p_avg_n4.values(), F0), 35)
    p_no_n4_q = mean_pA_n4 * mean_pA_n4
    gap_n4_q = abs(p_yes_n4_q - p_no_n4_q)
    yes_joint_n4 = Fraction(sum(1 for V in subs_n4 if (d4_q in V and d4_q in subs_n4_perp[V])), 35)
    no_joint_n4 = fpow(Fraction(sum(1 for V in subs_n4 if d4_q in V), 35), 2)
    overlap_n4 = Fraction(sum(1 for V in subs_n4 for W in subs_n4 if W == subs_n4_perp[V]), 35 * 35)
    record_inner_witness(35 * 16)
    check(
        id_n4_ok
        and yes_joint_n4 == F0
        and no_joint_n4 == Fraction(1, 25)
        and gap_n4_q == Fraction(1, 400)
        and overlap_n4 == Fraction(1, 35),
        "prop2_n4_coherent_2q_point_gap_1_400_and_1_35_no_overlap",
    )

    q2_n6_gaps = {}
    for d_lbl, d6_q, want_yj, want_nj, want_gap in (
        ("d000111", 0b000111, F0, Fraction(1, 20), Fraction(1, 1280)),
        ("d001111", 0b001111, Fraction(1, 5), F0, Fraction(1, 320)),
    ):
        p_cache_6 = {S: _exact_coset_avg_antisym_prob(S, d6_q, 6) for S in unique_codes}
        id_n6_ok = all(
            p_cache_6[S] == (F0 if d6_q in S else Fraction(1, 8))
            for S in unique_codes
        )
        p_yes_6 = fdiv(sum((p_cache_6[c_i] * p_cache_6[cp_i] for c_i, cp_i, _ in perm_triples), F0), 720)
        p_no_6 = fdiv(sum((p_cache_6[c_i] * p_cache_6[cpr_i] for c_i, _, cpr_i in perm_triples), F0), 720)
        gap_6 = abs(p_yes_6 - p_no_6)
        yj_6 = Fraction(sum(1 for c_i, cp_i, _ in perm_triples if (d6_q in c_i and d6_q in cp_i)), 720)
        nj_6 = Fraction(sum(1 for c_i, _, cpr_i in perm_triples if (d6_q in c_i and d6_q in cpr_i)), 720)
        record_inner_witness(30 * 64 + 720)
        check(
            id_n6_ok and yj_6 == want_yj and nj_6 == want_nj and gap_6 == want_gap,
            f"prop2_n6_633_coherent_2q_point_{d_lbl}_gap_{want_gap.numerator}_{want_gap.denominator}",
        )
        q2_n6_gaps[d_lbl] = str(gap_6)

    V6 = linear_subspace_from_basis([0b100000, 0b010000, 0b001000])
    V6_perp = orthogonal_complement_f2(V6, 6)
    A6_ns8 = (V6 - {0}) | {0b000001}
    B6_ns8 = (V6_perp - {0}) | {0b001000}
    o_a_ns = tuple(1 if x in A6_ns8 else 0 for x in range(64))
    o_b_ns = tuple(1 if y in B6_ns8 else 0 for y in range(64))
    w_b_ns = walsh_hadamard_int(o_b_ns)
    A_ord = sorted(A6_ns8)
    K_ns = [[Fraction(w_b_ns[A_ord[i] ^ A_ord[j]], 64) for j in range(8)] for i in range(8)]
    vec_ns = [F1 if x in V6 else F0 for x in A_ord]
    num_rq = sum(vec_ns[i] * K_ns[i][j] * vec_ns[j] for i in range(8) for j in range(8))
    den_rq = sum(v * v for v in vec_ns)
    ray_ns = fdiv(num_rq, den_rq)
    ok_lt1, _ = ldl_check_psd_or_spd(
        [[(F1 - K_ns[i][j]) if i == j else (-K_ns[i][j]) for j in range(8)] for i in range(8)],
        strict_spd=True,
    )
    pt_ns = (2, 3, 4, 2, 5, 6)
    L_ns = ml_tensor_vec(pt_ns, 7)
    ip_a = sum(L_ns[x] * o_a_ns[x] for x in range(64)) % 7
    ip_b = sum(L_ns[x] * o_b_ns[x] for x in range(64)) % 7
    check(
        ray_ns == Fraction(43, 56)
        and ok_lt1
        and ip_a == eval_mle_mod_q(o_a_ns, pt_ns, 7)
        and ip_b == eval_mle_mod_q(o_b_ns, pt_ns, 7)
        and sum(1 for v in L_ns if v != 0) == 64,
        "prop2_nonaffine_delocalized_n6_rayleigh_43_56_and_rank1_tensor_inner_product",
    )

    # Lemma 1: 1-witness-bit (1/2 soundness) AND stronger 2-witness-bit (1/4 < 1/3 standard QCMA soundness)
    # quantifier-order counterexamples & 10 numerical contradiction witnesses
    yes_2w = ((F1, F0), (F0, F1))
    no_2w = (FHALF, FHALF)
    fixed_disc_0 = fdiv(yes_2w[0][0] + yes_2w[1][0], 2) - no_2w[0]
    fixed_disc_1 = fdiv(yes_2w[0][1] + yes_2w[1][1], 2) - no_2w[1]
    ey_max_2w = fdiv(max(yes_2w[0]) + max(yes_2w[1]), 2)
    en_max_2w = max(no_2w)

    yes_4w = (
        (F1, F0, F0, F0),
        (F0, F1, F0, F0),
        (F0, F0, F1, F0),
        (F0, F0, F0, F1),
    )
    no_4w = (Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4))
    fixed_discs_4w = tuple(
        fdiv(sum((yes_4w[inst][w_i] for inst in range(4)), F0), 4) - no_4w[w_i]
        for w_i in range(4)
    )
    ey_pt_min_max_4w = min(max(row) for row in yes_4w)
    en_pt_max_4w = max(no_4w)

    amp_ok = True
    for m_w in range(1, 11):
        pow_w = 1 << m_w
        eta_w = Fraction(1, 4 * pow_w)
        delta_w = Fraction(1, 4 * pow_w)
        lhs_comp = F1 - eta_w
        rhs_union = pow_w * (eta_w + delta_w)
        if not (rhs_union == FHALF and lhs_comp > rhs_union):
            amp_ok = False
            break
    check(
        fixed_disc_0 == F0
        and fixed_disc_1 == F0
        and ey_max_2w == F1
        and en_max_2w == FHALF
        and fixed_discs_4w == (F0, F0, F0, F0)
        and ey_pt_min_max_4w == F1
        and en_pt_max_4w == Fraction(1, 4)
        and en_pt_max_4w < Fraction(1, 3)
        and amp_ok,
        "lem1_1bit_and_2bit_quantifier_counterexamples_and_10_contradiction_witnesses",
    )

    records.append(f"M7|N4:{n4_tvds}|N6:{n6_tvds}|Q2:{gap_n4_q},{q2_n6_gaps}|MID22|LEM1:OK|NS8:{ray_ns},{ip_a},{ip_b}")
    return {
        "n4_grassmannian_T2_classical_tvds": n4_tvds,
        "n4_grassmannian_no_yes_overlap": str(overlap_n4),
        "n4_coherent_2q_point_gap_d0001": str(gap_n4_q),
        "n6_633_S6_orbit_T2_classical_tvds": n6_tvds,
        "n6_633_coherent_2q_point_gaps": q2_n6_gaps,
        "n6_633_midpoint_supports_le2": mid_supports_checked,
        "n6_nonaffine_ns8_rayleigh": str(ray_ns),
        "n6_nonaffine_rank1_full_support_64": True,
        "qcma_2witness_counterexample_and_10_contradiction_witnesses_verified": True,
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 8: INTERACTIVE-PROOF COLLAPSE, PARALLEL REPETITION, & 27-CLASS GRAPH
# ===========================================================================

def _compute_transitive_closure(nodes, directed_edges):
    """Exact Floyd-Warshall reachability closure on finite directed inclusion graph."""
    adj = {u: {u} for u in nodes}
    for u, v in directed_edges:
        adj[u].add(v)
    changed = True
    while changed:
        changed = False
        for u in nodes:
            add_set = set()
            for mid in adj[u]:
                add_set.update(adj[mid])
            if not add_set.issubset(adj[u]):
                adj[u].update(add_set)
                changed = True
    return adj


def _is_equiv(reach, a, b):
    return (b in reach[a]) and (a in reach[b])


def _compute_scc_condensation(nodes, directed_edges):
    """Compute exact SCCs and verify acyclicity of the SCC-quotiented condensation DAG."""
    reach = _compute_transitive_closure(nodes, directed_edges)
    seen = set()
    sccs = []
    node_to_scc = {}
    for u in nodes:
        if u in seen:
            continue
        comp = tuple(sorted(v for v in nodes if _is_equiv(reach, u, v)))
        cid = len(sccs)
        sccs.append(comp)
        for v in comp:
            seen.add(v)
            node_to_scc[v] = cid
    cond_edges = set()
    for u, v in directed_edges:
        cu = node_to_scc[u]
        cv = node_to_scc[v]
        if cu != cv:
            cond_edges.add((cu, cv))
    n_c = len(sccs)
    indeg = [0] * n_c
    out_adj = [[] for _ in range(n_c)]
    for cu, cv in cond_edges:
        out_adj[cu].append(cv)
        indeg[cv] += 1
    queue = [i for i in range(n_c) if indeg[i] == 0]
    visited = 0
    while queue:
        cur = queue.pop()
        visited += 1
        for nxt in out_adj[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)
    return {
        "reach": reach,
        "sccs": tuple(sccs),
        "nontrivial_sccs": tuple(c for c in sccs if len(c) > 1),
        "condensation_is_dag": (visited == n_c),
    }


def _exact_binomial_ge_threshold(m, p_frac, thresh_frac):
    """Exact rational Pr[Bin(m, p) >= m * thresh] in pure Fraction arithmetic."""
    one_m_p = F1 - p_frac
    acc = F0
    for k in range(m + 1):
        if Fraction(k, m) >= thresh_frac:
            acc += Fraction(binom_int(m, k), 1) * fpow(p_frac, k) * fpow(one_m_p, m - k)
    return acc


def _exact_binomial_strict_majority_err(r_odd, p_err):
    """Exact rational Pr[Bin(r_odd, p_err) >= (r_odd + 1) // 2] for odd r_odd."""
    need = (r_odd + 1) >> 1
    one_m_p = F1 - p_err
    acc = F0
    for k in range(need, r_odd + 1):
        acc += Fraction(binom_int(r_odd, k), 1) * fpow(p_err, k) * fpow(one_m_p, r_odd - k)
    return acc


def run_threshold_bisection_estimator(p_true, s_steps, eta, in_gap_mode):
    """Exact rational execution of the amplified Threshold-Bisection Estimator on the good event."""
    a = F0
    b = F1
    for step in range(s_steps):
        t = fdiv(a + b, 2)
        if p_true >= t + eta:
            ans = 1
        elif p_true <= t - eta:
            ans = 0
        else:
            if in_gap_mode == "always_yes":
                ans = 1
            elif in_gap_mode == "always_no":
                ans = 0
            elif in_gap_mode == "alt":
                ans = step & 1
            else:
                raise RuntimeError("UNKNOWN_IN_GAP_MODE")
        if ans == 1:
            cand = t - eta
            if cand > a:
                a = cand
        else:
            cand = t + eta
            if cand < b:
                b = cand
    mid = fdiv(a + b, 2)
    if mid < F0:
        mid = F0
    elif mid > F1:
        mid = F1
    return (a, b, mid)


def _verify_coordinated_3copy_private_coin_game():
    """Live exact backward-induction DP verifying Lemma 2 (Product Optimality for Monotone
    Threshold Parallel Repetition of Classical Single-Prover Private-Coin Interactive Proofs):
      - Single-copy 2-round private-coin game on 5 uniform private tapes omega in {0, 1, 2, 3, 4}:
          * Round 1 Verifier -> Prover: c1(0)=c1(1)=c1(2)=0, c1(3)=c1(4)=1
          * Round 1 Prover -> Verifier: a1 in {0, 1}
          * Round 2 Verifier -> Prover: c2(0,a1)=0, c2(1,a1)=a1, c2(2,a1)=1, c2(3,a1)=1-a1, c2(4,a1)=a1
          * Round 2 Prover -> Verifier: a2 in {0, 1}
          * Acceptance bit acc(omega, a1, a2):
              omega=0: 1[a2==0], omega=1: 1[(a1^a2)==1], omega=2: 1[a1==1 and a2==1], omega in {3,4}: 0
      - Computes:
          (1) Exact single-copy optimal soundness s = 2/5 via backward DP over private-coin posteriors,
          (2) Exact 3-copy coordinated-prover maximum probability of >= 2 accepting copies via
              FULL JOINT MAXIMIZATION over all coordinated prover choices (a1_1,a1_2,a1_3) and
              (a2_1,a2_2,a2_3) (without assuming a product prover), while computing verifier
              transition and terminal majority probabilities via the coordinatewise posterior
              factorization of independent verifier private coins proved in Lemma 2.
      - Certifies exact rational equality V_coord == 3*s^2*(1-s) + s^3 == 44/125 < 2/5.
    """
    def _c1(om):
        return 0 if om < 3 else 1

    def _c2(om, a1):
        if om == 0:
            return 0
        if om == 1 or om == 4:
            return a1
        if om == 2:
            return 1
        return 1 - a1

    def _acc(om, a1, a2):
        if om == 0:
            return 1 if a2 == 0 else 0
        if om == 1:
            return 1 if ((a1 ^ a2) == 1) else 0
        if om == 2:
            return 1 if (a1 == 1 and a2 == 1) else 0
        return 0

    surv_c1 = {c1: tuple(om for om in range(5) if _c1(om) == c1) for c1 in (0, 1)}
    pr_c1 = {c1: Fraction(len(surv_c1[c1]), 5) for c1 in (0, 1)}

    pr_c2_given = {}
    pr_acc_given = {}
    for c1 in (0, 1):
        oms1 = surv_c1[c1]
        for a1 in (0, 1):
            for c2 in (0, 1):
                oms2 = tuple(om for om in oms1 if _c2(om, a1) == c2)
                pr_c2_given[(c1, a1, c2)] = Fraction(len(oms2), len(oms1))
                if oms2:
                    for a2 in (0, 1):
                        wins = sum(_acc(om, a1, a2) for om in oms2)
                        pr_acc_given[(c1, a1, c2, a2)] = Fraction(wins, len(oms2))

    s_opt = F0
    for c1 in (0, 1):
        best_a1 = F0
        for a1 in (0, 1):
            ev_a1 = F0
            for c2 in (0, 1):
                p2 = pr_c2_given[(c1, a1, c2)]
                if p2 == F0:
                    continue
                best_a2 = max(pr_acc_given[(c1, a1, c2, a2)] for a2 in (0, 1))
                ev_a1 += p2 * best_a2
            if ev_a1 > best_a1:
                best_a1 = ev_a1
        s_opt += pr_c1[c1] * best_a1

    v_coord = F0
    for c1_0 in (0, 1):
        for c1_1 in (0, 1):
            for c1_2 in (0, 1):
                p_c1_vec = pr_c1[c1_0] * pr_c1[c1_1] * pr_c1[c1_2]
                best_a1_vec = F0
                for a1_0 in (0, 1):
                    for a1_1 in (0, 1):
                        for a1_2 in (0, 1):
                            ev_c2_vec = F0
                            for c2_0 in (0, 1):
                                p20 = pr_c2_given[(c1_0, a1_0, c2_0)]
                                if p20 == F0:
                                    continue
                                for c2_1 in (0, 1):
                                    p21 = pr_c2_given[(c1_1, a1_1, c2_1)]
                                    if p21 == F0:
                                        continue
                                    for c2_2 in (0, 1):
                                        p22 = pr_c2_given[(c1_2, a1_2, c2_2)]
                                        if p22 == F0:
                                            continue
                                        best_a2_vec = F0
                                        for a2_0 in (0, 1):
                                            q0 = pr_acc_given[(c1_0, a1_0, c2_0, a2_0)]
                                            for a2_1 in (0, 1):
                                                q1 = pr_acc_given[(c1_1, a1_1, c2_1, a2_1)]
                                                for a2_2 in (0, 1):
                                                    q2 = pr_acc_given[(c1_2, a1_2, c2_2, a2_2)]
                                                    val_maj = (
                                                        q0 * q1 * (F1 - q2)
                                                        + q0 * (F1 - q1) * q2
                                                        + (F1 - q0) * q1 * q2
                                                        + q0 * q1 * q2
                                                    )
                                                    if val_maj > best_a2_vec:
                                                        best_a2_vec = val_maj
                                        ev_c2_vec += p20 * p21 * p22 * best_a2_vec
                            if ev_c2_vec > best_a1_vec:
                                best_a1_vec = ev_c2_vec
                v_coord += p_c1_vec * best_a1_vec
    v_indep = 3 * s_opt * s_opt * (F1 - s_opt) + s_opt * s_opt * s_opt

    # Independent non-circular brute-force check over all 5^3 = 125 joint tapes
    # (zero posterior-factorization assumption: direct maximization over all
    # deterministic coordinated strategies a1_vec(c1_vec), a2_vec(c1_vec, c2_vec)).
    c1_buckets = {}
    for om0 in range(5):
        for om1 in range(5):
            for om2 in range(5):
                key1 = (_c1(om0), _c1(om1), _c1(om2))
                c1_buckets.setdefault(key1, []).append((om0, om1, om2))
    brute_wins = 0
    for key1 in sorted(c1_buckets):
        tapes1 = c1_buckets[key1]
        best_w1 = 0
        for a1_0 in (0, 1):
            for a1_1 in (0, 1):
                for a1_2 in (0, 1):
                    c2_buckets = {}
                    for om0, om1, om2 in tapes1:
                        key2 = (_c2(om0, a1_0), _c2(om1, a1_1), _c2(om2, a1_2))
                        c2_buckets.setdefault(key2, []).append((om0, om1, om2))
                    w_a1 = 0
                    for key2 in sorted(c2_buckets):
                        tapes2 = c2_buckets[key2]
                        best_w2 = 0
                        for a2_0 in (0, 1):
                            for a2_1 in (0, 1):
                                for a2_2 in (0, 1):
                                    cnt = 0
                                    for om0, om1, om2 in tapes2:
                                        if (
                                            _acc(om0, a1_0, a2_0)
                                            + _acc(om1, a1_1, a2_1)
                                            + _acc(om2, a1_2, a2_2)
                                        ) >= 2:
                                            cnt += 1
                                    if cnt > best_w2:
                                        best_w2 = cnt
                        w_a1 += best_w2
                    if w_a1 > best_w1:
                        best_w1 = w_a1
        brute_wins += best_w1
    record_inner_witness(125)
    v_brute = Fraction(brute_wins, 125)
    return (s_opt, v_coord, v_indep, v_brute)


def run_module_8_interactive_proof_collapse_and_lattice():
    set_section("M8_INTERACTIVE_PROOF_COLLAPSE_AND_LATTICE")
    records = []

    classes = (
        "P", "BPP", "PromiseBPP", "BQP", "PromiseBQP",
        "EQP", "DQC1", "BQL", "dIP",
        "MA", "PromiseMA", "QCMA", "PromiseQCMA",
        "AM", "QCAM", "AM_cl^final[2,BQP]", "IP[O(1)]", "IP_cl^final[O(1),BQP]",
        "IP", "QMA", "QIP(3)", "QIP", "MIP", "PSPACE",
        "P/poly", "BPP/poly", "BQP/poly",
    )
    base_edges = [
        ("P", "BPP"),
        ("BPP", "PromiseBPP"),
        ("BPP", "BQP"),
        ("PromiseBPP", "PromiseBQP"),
        ("BQP", "PromiseBQP"),
        ("EQP", "BQP"),
        ("DQC1", "BQP"),
        ("BQL", "BQP"),
        ("BPP", "dIP"),
        ("dIP", "IP"),
        ("BPP", "MA"),
        ("MA", "PromiseMA"),
        ("MA", "QCMA"),
        ("BQP", "QCMA"),
        ("PromiseBQP", "PromiseQCMA"),
        ("PromiseMA", "PromiseQCMA"),
        ("QCMA", "PromiseQCMA"),
        ("MA", "AM"),
        ("QCMA", "QCAM"),
        ("AM", "QCAM"),
        ("QCAM", "AM_cl^final[2,BQP]"),
        ("AM_cl^final[2,BQP]", "QCAM"),
        ("AM", "IP[O(1)]"),
        ("IP[O(1)]", "AM"),
        ("AM_cl^final[2,BQP]", "IP_cl^final[O(1),BQP]"),
        ("IP[O(1)]", "IP_cl^final[O(1),BQP]"),
        ("IP_cl^final[O(1),BQP]", "IP"),
        ("IP", "PSPACE"),
        ("PSPACE", "IP"),
        ("QMA", "PSPACE"),
        ("QCMA", "QMA"),
        ("QIP(3)", "QIP"),
        ("QIP", "QIP(3)"),
        ("QIP", "PSPACE"),
        ("PSPACE", "QIP"),
        ("PSPACE", "MIP"),
        ("P", "P/poly"),
        ("BPP", "BPP/poly"),
        ("P/poly", "BPP/poly"),
        ("BPP/poly", "P/poly"),
        ("BQP", "BQP/poly"),
        ("BPP/poly", "BQP/poly"),
    ]

    scc_base = _compute_scc_condensation(classes, base_edges)
    r_base = scc_base["reach"]
    check(
        scc_base["condensation_is_dag"]
        and ("AM_cl^final[2,BQP]", "QCAM") in scc_base["nontrivial_sccs"]
        and ("IP", "PSPACE", "QIP", "QIP(3)") in scc_base["nontrivial_sccs"]
        and ("AM", "IP[O(1)]") in scc_base["nontrivial_sccs"]
        and ("BPP/poly", "P/poly") in scc_base["nontrivial_sccs"]
        and (not _is_equiv(r_base, "BQP", "BPP"))
        and (not _is_equiv(r_base, "IP_cl^final[O(1),BQP]", "IP[O(1)]")),
        "thm22_baseline_27class_inclusion_graph_and_acyclic_scc_condensation",
        "structural_probe",
    )

    edges_total = list(base_edges) + [("BQP", "BPP")]
    scc_total = _compute_scc_condensation(classes, edges_total)
    r_total = scc_total["reach"]
    check(
        scc_total["condensation_is_dag"]
        and _is_equiv(r_total, "BQP", "BPP")
        and ("dIP" in r_total["BQP"])
        and ("BPP" in r_total["EQP"])
        and ("BPP" in r_total["DQC1"])
        and ("BPP" in r_total["BQL"])
        and (not _is_equiv(r_total, "QCMA", "MA"))
        and (not _is_equiv(r_total, "QCAM", "AM"))
        and (not _is_equiv(r_total, "IP_cl^final[O(1),BQP]", "IP[O(1)]"))
        and (not _is_equiv(r_total, "BQP/poly", "P/poly")),
        "thm22_total_bqp_eq_bpp_listed_edges_established_vs_unestablished",
        "structural_probe",
    )

    edges_promise = list(base_edges) + [
        ("PromiseBQP", "PromiseBPP"),
        ("BQP", "BPP"),
        ("PromiseQCMA", "PromiseMA"),
        ("QCMA", "MA"),
        ("BQP/poly", "BPP/poly"),
        ("AM_cl^final[2,BQP]", "AM"),
        ("IP_cl^final[O(1),BQP]", "IP[O(1)]"),
    ]
    scc_prom = _compute_scc_condensation(classes, edges_promise)
    r_prom = scc_prom["reach"]
    check(
        scc_prom["condensation_is_dag"]
        and _is_equiv(r_prom, "PromiseBQP", "PromiseBPP")
        and _is_equiv(r_prom, "BQP", "BPP")
        and ("dIP" in r_prom["BQP"])
        and _is_equiv(r_prom, "PromiseQCMA", "PromiseMA")
        and _is_equiv(r_prom, "QCMA", "MA")
        and _is_equiv(r_prom, "QCAM", "AM")
        and _is_equiv(r_prom, "AM_cl^final[2,BQP]", "AM")
        and _is_equiv(r_prom, "IP_cl^final[O(1),BQP]", "IP[O(1)]")
        and _is_equiv(r_prom, "BQP/poly", "P/poly")
        and ("BPP" in r_prom["EQP"])
        and ("BPP" in r_prom["DQC1"])
        and ("BPP" in r_prom["BQL"]),
        "thm22_promise_bqp_eq_bpp_established_collapses_public_qcam_and_complete_view_ip",
        "structural_probe",
    )
    check(
        (not ("MA" in r_prom["QMA"]))
        and (not ("AM" in r_prom["QMA"]))
        and (not ("P" in r_prom["BQP"]))
        and (not ("AM" in r_prom["QIP(3)"])),
        "thm22_promise_collapse_graph_unestablished_boundaries_qma_p_qip3",
        "structural_probe",
    )

    edges_prom_qma = list(edges_promise) + [("QMA", "QCMA")]
    r_prom_qma = _compute_transitive_closure(classes, edges_prom_qma)
    check(
        _is_equiv(r_prom_qma, "QMA", "MA") and _is_equiv(r_prom_qma, "QMA", "QCMA"),
        "thm22_promise_bqp_eq_bpp_plus_qma_eq_qcma_establishes_qma_eq_ma",
        "structural_probe",
    )

    v_probs = {
        (1, 0): F1,
        (1, 1): FHALF,
        (1, 2): F0,
        (1, 3): FHALF,
        (0, 0): Fraction(1, 4),
        (0, 1): Fraction(1, 4),
        (0, 2): Fraction(1, 4),
        (0, 3): Fraction(1, 4),
    }
    yes_max = max(v_probs[(1, w)] for w in range(4))
    no_max = max(v_probs[(0, w)] for w in range(4))
    unpromised_pairs = [
        (x, w) for (x, w), p in v_probs.items()
        if Fraction(1, 3) < p < Fraction(2, 3)
    ]
    check(
        yes_max >= Fraction(2, 3) and no_max <= Fraction(1, 3)
        and len(unpromised_pairs) == 2,
        "thm22_unpromised_witness_substitution_control_has_2_unpromised_pairs",
    )
    ma_sim_all_valid = True
    for unprom_assignment in range(4):
        sim_p = {}
        for (x, w), p in v_probs.items():
            if p >= Fraction(2, 3):
                sim_p[(x, w)] = Fraction(3, 4)
            elif p <= Fraction(1, 3):
                sim_p[(x, w)] = Fraction(1, 4)
            else:
                bit_idx = 0 if w == 1 else 1
                sim_p[(x, w)] = F1 if ((unprom_assignment >> bit_idx) & 1) else F0
        if max(sim_p[(1, w)] for w in range(4)) < Fraction(2, 3) or max(sim_p[(0, w)] for w in range(4)) > Fraction(1, 3):
            ma_sim_all_valid = False
    check(ma_sim_all_valid, "thm22_promise_bpp_decider_preserves_ma_completeness_and_soundness_all_4_unprom_fills")

    m_bin = 64
    eta_bin = Fraction(1, 8)
    bin_ok = 0
    for t_val in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        acc_hi = _exact_binomial_ge_threshold(m_bin, t_val + eta_bin, t_val)
        acc_lo = _exact_binomial_ge_threshold(m_bin, t_val - eta_bin, t_val)
        if acc_hi < Fraction(2, 3) or acc_lo > Fraction(1, 3):
            raise RuntimeError("EXACT_BINOMIAL_THRESHOLD_GAP_FAILED")
        bin_ok += 1
    record_inner_witness(bin_ok * 2)
    check(bin_ok == 3, "thm22_exact_binomial_m64_eta1_8_certifies_2_3_vs_1_3_promise")

    s_steps = 4
    eps_target = Fraction(1, 16)
    delta_budget = Fraction(1, 16)
    eta_bis = Fraction(1, 64)
    r_amp_bis = 39
    per_call_err = _exact_binomial_strict_majority_err(r_amp_bis, Fraction(1, 3))
    union_err_bound = s_steps * per_call_err
    check(
        per_call_err < fdiv(delta_budget, s_steps) and union_err_bound < delta_budget,
        "thm22_exact_binomial_R39_amplifies_per_call_lt_1_64_and_adaptive_union_lt_1_16",
    )

    max_width_bound = Fraction(1, 1 << s_steps) + 2 * eta_bis
    max_mid_err = fdiv(max_width_bound, 2)
    dyadic_den_lim = 1 << (2 * s_steps + 3)
    unprom_ps = (Fraction(1, 2), Fraction(5, 12), Fraction(7, 13), Fraction(3, 7))
    bis_ok = 0
    for p_c in unprom_ps:
        check(
            Fraction(1, 3) < p_c < Fraction(2, 3),
            f"thm22_bisect_target_unpromised_{p_c.numerator}_{p_c.denominator}",
            "structural_probe",
        )
        for mode in ("always_yes", "always_no", "alt"):
            lo, hi, mid = run_threshold_bisection_estimator(p_c, s_steps, eta_bis, mode)
            comb_dev = (F1 - union_err_bound) * abs(mid - p_c) + union_err_bound
            if not (
                lo <= p_c <= hi
                and F0 <= mid <= F1
                and (dyadic_den_lim % mid.denominator) == 0
                and (hi - lo) <= max_width_bound
                and abs(mid - p_c) <= max_mid_err
                and abs(mid - p_c) < eps_target
                and comb_dev < Fraction(1, 8)
            ):
                raise RuntimeError("THRESHOLD_BISECTION_CONTAINMENT_FAILED")
            bis_ok += 1
    record_inner_witness(bis_ok)
    check(bis_ok == 12, "thm22_amplified_bisection_dyadic_midpoint_randomized_acc_dev_lt_1_8")

    r_par = 27
    sound_after_par = _exact_binomial_strict_majority_err(r_par, Fraction(11, 24))
    comp_after_par = F1 - sound_after_par
    check(
        sound_after_par < Fraction(1, 3) and comp_after_par > Fraction(2, 3),
        "thm22_exact_parallel_rep_R27_restores_13_24_vs_11_24_strictly_beyond_2_3_vs_1_3",
    )

    s_game, v_coord_3, v_indep_3, v_brute_3 = _verify_coordinated_3copy_private_coin_game()
    check(
        s_game == Fraction(2, 5)
        and v_coord_3 == v_indep_3
        and v_brute_3 == v_indep_3
        and v_brute_3 == Fraction(44, 125)
        and v_brute_3 < s_game,
        "lem2_coordinated_3copy_private_coin_dp_and_125tape_bruteforce_44_125",
    )

    records.append(
        f"M8|CLASSES:{len(classes)}|SCCS:{len(scc_base['sccs'])}|RAMP:{r_amp_bis}|RPAR:{r_par}|LEM2:{s_game},{v_coord_3}|BIS:{bis_ok}"
    )
    return {
        "inclusion_graph_classes": len(classes),
        "baseline_nontrivial_sccs": scc_base["nontrivial_sccs"],
        "condensation_dag_verified": True,
        "established_total_only_collapses": ("BQP=BPP", "BQP<=dIP", "EQP<=BPP", "DQC1<=BPP", "BQL<=BPP"),
        "established_promise_additional_collapses": (
            "PromiseQCMA=PromiseMA", "QCMA=MA", "QCAM=AM_cl^final[2,BQP]=AM",
            "IP_cl^final[O(1),BQP]=IP[O(1)]", "BQP/poly=P/poly",
        ),
        "not_established_by_listed_proofs": ("QMA_vs_MA_AM", "BQP_vs_P", "QIP3_vs_AM", "general_IP_cl[BQP]_round_pres"),
        "naive_qcma_substitution_unpromised_pairs": len(unpromised_pairs),
        "amplified_estimator": {
            "s_steps": s_steps,
            "r_amp_per_call": r_amp_bis,
            "r_par_restore": r_par,
            "bisection_runs_exact": bis_ok,
            "max_midpoint_err": str(max_mid_err),
            "combined_acc_dev_lt": "1/8",
        },
        "coordinated_3copy_private_coin_game": {
            "single_copy_soundness": str(s_game),
            "coordinated_3copy_maj_exact": str(v_coord_3),
            "indep_binomial_3copy_maj": str(v_indep_3),
        },
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 9: HARMONIC-MEAN OPERATOR-NORM COMPRESSION & BOOLEAN-PRIOR TENSOR-FOCK
# ===========================================================================

def _exact_dual_span_dim_q3(rank_ball, n_vars, prime_mod=1000000007):
    """Certify exact complex dimension of span{w_3^{-<D, .>}|_{0,1}^N : D in rank_ball}
    using a rigorous dual certificate:
      (1) Lower bound: exact rank over F_p of the real/imag integer character matrix >= r;
      (2) Upper bound: 2^N - r linearly independent exact integer vectors (diagonal on free
          columns) verified orthogonal in exact Z[zeta_3] to every D in rank_ball => dim <= r.
    Returns (dim_exact, nullspace_int_vectors, free_cols)."""
    n_len = 1 << n_vars
    bool_tables = list(itertools.product((0, 1), repeat=n_len))
    n_cols = len(bool_tables)

    seen = set()
    pairs = []
    for D in sorted(rank_ball):
        neg_d = tuple((-v) % 3 for v in D)
        if D not in seen:
            seen.add(D)
            seen.add(neg_d)
            pairs.append((D, D == neg_d))

    basis_p = []
    for D, is_zero in pairs:
        ips = [sum(D[i] * A[i] for i in range(n_len)) % 3 for A in bool_tables]
        rows = [[2 if ip == 0 else (prime_mod - 1) for ip in ips]]
        if not is_zero:
            rows.append([0 if ip == 0 else ((prime_mod - 1) if ip == 1 else 1) for ip in ips])
        for row in rows:
            for pcol, brow in basis_p:
                fac = row[pcol]
                if fac:
                    for c in range(pcol, n_cols):
                        if brow[c]:
                            row[c] = (row[c] - fac * brow[c]) % prime_mod
            pcol = None
            for c in range(n_cols):
                if row[c]:
                    pcol = c
                    break
            if pcol is not None:
                inv_p = mod_inv(row[pcol], prime_mod)
                basis_p.append((pcol, [(v * inv_p) % prime_mod for v in row]))
                if len(basis_p) == n_cols:
                    break
        if len(basis_p) == n_cols:
            break

    rank_lb = len(basis_p)
    if rank_lb == n_cols:
        return (n_cols, [], [])

    basis_p.sort(key=lambda item: item[0])
    for i in range(rank_lb - 1, -1, -1):
        pcol, prow = basis_p[i]
        for j in range(i):
            _, jrow = basis_p[j]
            fac = jrow[pcol]
            if fac:
                for c in range(pcol, n_cols):
                    if prow[c]:
                        jrow[c] = (jrow[c] - fac * prow[c]) % prime_mod

    piv_set = {pc for pc, _ in basis_p}
    free_cols = [c for c in range(n_cols) if c not in piv_set]
    half_p = prime_mod >> 1
    null_vecs = []
    for fc in free_cols:
        vm = [0] * n_cols
        vm[fc] = 1
        for pc, prow in basis_p:
            vm[pc] = (-prow[fc]) % prime_mod
        scaled_ok = None
        for sc in (1, 2, 3, 4, 6, 8, 12, 24):
            cand = []
            max_a = 0
            for x in vm:
                val = (x * sc) % prime_mod
                if val > half_p:
                    val -= prime_mod
                av = -val if val < 0 else val
                if av > max_a:
                    max_a = av
                cand.append(val)
            if max_a <= 500:
                scaled_ok = tuple(cand)
                break
        if scaled_ok is None:
            raise RuntimeError("Failed to reconstruct small integer nullspace vector")
        null_vecs.append(scaled_ok)

    indep_ok = True
    for a_idx, vec in enumerate(null_vecs):
        for b_idx, fc in enumerate(free_cols):
            if a_idx == b_idx:
                if vec[fc] == 0:
                    indep_ok = False
            else:
                if vec[fc] != 0:
                    indep_ok = False
    if not indep_ok:
        raise RuntimeError("Nullspace basis failed diagonal independence certificate")

    supp_lists = [
        [(idx, bool_tables[idx], val) for idx, val in enumerate(vec) if val != 0]
        for vec in null_vecs
    ]
    sorted_ball = sorted(rank_ball)
    for vec_supp in supp_lists:
        for D in sorted_ball:
            c0 = 0
            c1 = 0
            c2 = 0
            for _, A, val in vec_supp:
                ip = sum(D[i] * A[i] for i in range(n_len)) % 3
                if ip == 0:
                    c0 += val
                elif ip == 1:
                    c1 += val
                else:
                    c2 += val
            if not (c0 == c1 and c1 == c2):
                raise RuntimeError("Nullspace vector failed exact Z[zeta_3] orthogonality")
    record_inner_witness(len(null_vecs) * len(sorted_ball))

    return (rank_lb, null_vecs, free_cols)


def run_module_9_harmonic_mean_and_boolean_tensor_fock():
    set_section("M9_HARMONIC_MEAN_AND_BOOLEAN_TENSOR_FOCK")
    records = []
    balls_2_3 = build_rank_balls_fq(2, 3, 2)
    s1_23 = sorted(balls_2_3[1])
    s2_23 = sorted(balls_2_3[2])
    chi_11 = (1, 2, 2, 1)

    # Theorem 15: Harmonic-mean eigenvalue & operator-norm compression + Corollary 3
    d0 = (1, 0, 0, 1)
    d1 = (2, 2, 2, 2)
    diff_d = tuple((d0[i] - d1[i]) % 3 for i in range(4))
    check(
        d0 in balls_2_3[2] and d1 in balls_2_3[1] and diff_d == (2, 1, 1, 2),
        "thm15_interference_branch_ranks_and_chi11_diff",
    )
    all_f3_4 = list(itertools.product(range(3), repeat=4))
    par0_f3_4 = [A for A in all_f3_4 if (sum(chi_11[i] * A[i] for i in range(4)) % 3) == 0]
    par1_f3_4 = [A for A in all_f3_4 if (sum(chi_11[i] * A[i] for i in range(4)) % 3) == 1]
    check(
        len(all_f3_4) == 81 and len(par0_f3_4) == 27 and len(par1_f3_4) == 27,
        "thm15_f3_4_par0_and_par1_cardinalities",
    )

    def _avg_phase_qz3(oracles, E_vec):
        acc = QZ3_ZERO
        for A in oracles:
            ip = sum(E_vec[i] * A[i] for i in range(4)) % 3
            acc = qz3_add(acc, qz3_pow_w(-ip))
        return qz3_scale_frac(acc, Fraction(1, len(oracles)))

    def _avg_2branch_rho_qz3(oracles, branch_ds):
        rho = [[QZ3_ZERO, QZ3_ZERO], [QZ3_ZERO, QZ3_ZERO]]
        inv_2m = Fraction(1, 2 * len(oracles))
        for A in oracles:
            amp = [
                qz3_pow_w(-(sum(branch_ds[b][i] * A[i] for i in range(4)) % 3))
                for b in (0, 1)
            ]
            for r in (0, 1):
                for c in (0, 1):
                    rho[r][c] = qz3_add(rho[r][c], qz3_mul(amp[r], qz3_conj(amp[c])))
        return [[qz3_scale_frac(rho[r][c], inv_2m) for c in (0, 1)] for r in (0, 1)]

    def _mat_trace_prod_2x2_qz3(op_e, mat_x):
        acc = QZ3_ZERO
        for i in (0, 1):
            for j in (0, 1):
                acc = qz3_add(acc, qz3_mul(op_e[i][j], mat_x[j][i]))
        return acc

    def _lifted_expect_4d_qz3(mat_m, op_e):
        A4 = [[QZ3_ZERO] * 4 for _ in range(4)]
        for r1 in (0, 1):
            for c1 in (0, 1):
                for r2 in (0, 1):
                    for c2 in (0, 1):
                        A4[(r1 << 1) | r2][(c1 << 1) | c2] = qz3_mul(mat_m[r1][c1], op_e[r2][c2])
        s4 = qz3_add(qz3_add(A4[0][0], A4[0][3]), qz3_add(A4[3][0], A4[3][3]))
        return qz3_scale_frac(s4, FHALF)

    branches_2 = (d0, d1)
    branches_2_rev = (d1, d0)
    rho_par0 = _avg_2branch_rho_qz3(par0_f3_4, branches_2)
    rho_par0_rev = _avg_2branch_rho_qz3(par0_f3_4, branches_2_rev)
    rho_par1 = _avg_2branch_rho_qz3(par1_f3_4, branches_2)
    rho_unif = _avg_2branch_rho_qz3(all_f3_4, branches_2)
    rho_par1_rev = _avg_2branch_rho_qz3(par1_f3_4, branches_2_rev)
    rho_unif_rev = _avg_2branch_rho_qz3(all_f3_4, branches_2_rev)
    drho_par0 = [[qz3_sub(rho_par0[r][c], rho_unif[r][c]) for c in (0, 1)] for r in (0, 1)]
    drho_par0_rev = [[qz3_sub(rho_par0_rev[r][c], rho_unif_rev[r][c]) for c in (0, 1)] for r in (0, 1)]
    drho_par1 = [[qz3_sub(rho_par1[r][c], rho_unif[r][c]) for c in (0, 1)] for r in (0, 1)]
    drho_par1_rev = [[qz3_sub(rho_par1_rev[r][c], rho_unif_rev[r][c]) for c in (0, 1)] for r in (0, 1)]

    def _build_mdelta_2x2(oracles_y, oracles_n, branch_ds):
        M2 = [[QZ3_ZERO, QZ3_ZERO], [QZ3_ZERO, QZ3_ZERO]]
        for r in (0, 1):
            for c in (0, 1):
                d_rc = tuple((branch_ds[r][i] - branch_ds[c][i]) % 3 for i in range(4))
                M2[r][c] = qz3_sub(_avg_phase_qz3(oracles_y, d_rc), _avg_phase_qz3(oracles_n, d_rc))
        return M2

    M_par0 = _build_mdelta_2x2(par0_f3_4, all_f3_4, branches_2)
    M_par0_rev = _build_mdelta_2x2(par0_f3_4, all_f3_4, branches_2_rev)
    M_par1 = _build_mdelta_2x2(par1_f3_4, all_f3_4, branches_2)
    M_par1_rev = _build_mdelta_2x2(par1_f3_4, all_f3_4, branches_2_rev)
    M_par0_T = [[M_par0[c][r] for c in (0, 1)] for r in (0, 1)]
    M_par0_rev_T = [[M_par0_rev[c][r] for c in (0, 1)] for r in (0, 1)]
    M_par1_T = [[M_par1[c][r] for c in (0, 1)] for r in (0, 1)]
    M_par1_rev_T = [[M_par1_rev[c][r] for c in (0, 1)] for r in (0, 1)]

    op_X = [[QZ3_ZERO, QZ3_ONE], [QZ3_ONE, QZ3_ZERO]]
    tr_X_dir = _mat_trace_prod_2x2_qz3(op_X, drho_par0)
    tr_X_lift = _lifted_expect_4d_qz3(M_par0_T, op_X)
    tr_X_dir_rev = _mat_trace_prod_2x2_qz3(op_X, drho_par0_rev)
    tr_X_lift_rev = _lifted_expect_4d_qz3(M_par0_rev_T, op_X)
    iw3 = qz3_sub(qz3_pow_w(1), qz3_pow_w(2))
    neg_iw3 = qz3_sub(QZ3_ZERO, iw3)
    op_Y_skew = [[QZ3_ZERO, neg_iw3], [iw3, QZ3_ZERO]]
    tr_Y_dir = _mat_trace_prod_2x2_qz3(op_Y_skew, drho_par1)
    tr_Y_lift_transposed = _lifted_expect_4d_qz3(M_par1_T, op_Y_skew)
    tr_Y_lift_wrong_untransposed = _lifted_expect_4d_qz3(M_par1, op_Y_skew)
    tr_Y_dir_rev = _mat_trace_prod_2x2_qz3(op_Y_skew, drho_par1_rev)
    tr_Y_lift_rev_transposed = _lifted_expect_4d_qz3(M_par1_rev_T, op_Y_skew)
    tr_Y_lift_rev_wrong_untransposed = _lifted_expect_4d_qz3(M_par1_rev, op_Y_skew)
    record_inner_witness(27 + 27 + 27 + 81 + 27 + 81)
    check(
        M_par0[1][0] == qz3_conj(M_par0[0][1])
        and M_par0_rev[1][0] == qz3_conj(M_par0_rev[0][1])
        and M_par1[1][0] == qz3_conj(M_par1[0][1])
        and M_par1[0][1] != M_par1[1][0]
        and drho_par1[0][1] == qz3_scale_frac(qz3_pow_w(1), FHALF)
        and drho_par1_rev[0][1] == qz3_scale_frac(qz3_pow_w(2), FHALF)
        and tr_X_dir == QZ3_ONE
        and tr_X_lift == tr_X_dir
        and tr_X_dir_rev == QZ3_ONE
        and tr_X_lift_rev == tr_X_dir_rev
        and tr_Y_dir == (Fraction(-3, 2), F0)
        and tr_Y_lift_transposed == tr_Y_dir
        and tr_Y_lift_wrong_untransposed == (Fraction(3, 2), F0)
        and tr_Y_lift_wrong_untransposed != tr_Y_dir
        and tr_Y_dir_rev == (Fraction(3, 2), F0)
        and tr_Y_lift_rev_transposed == tr_Y_dir_rev
        and tr_Y_lift_rev_wrong_untransposed == (Fraction(-3, 2), F0),
        "thm15_exact_pauli_X_and_complex_pauli_Y_trace_lifting_both_branch_orderings_in_Q_zeta3",
    )

    coset_hist = {}
    for r_idx, s_ball in ((1, balls_2_3[1]), (2, balls_2_3[2])):
        visited = set()
        hist = {}
        for D in sorted(s_ball):
            if D in visited:
                continue
            sz = 0
            for c in range(3):
                Dc = tuple((D[i] + c * chi_11[i]) % 3 for i in range(4))
                if Dc in s_ball:
                    visited.add(Dc)
                    sz += 1
            hist[sz] = hist.get(sz, 0) + 1
        coset_hist[r_idx] = hist
    check(
        len(s1_23) == 19
        and len(s2_23) == 79
        and coset_hist[1] == {1: 19}
        and coset_hist[2] == {1: 1, 3: 26},
        "thm15_exact_coset_block_decomposition_S1_19_and_S2_79",
    )

    def _coset_ball_spectral_bounds(hist_dict, eps_fr):
        s_max = max(hist_dict.keys())
        a_max = Fraction(s_max - 1, 1) * eps_fr
        b_min_abs = eps_fr if s_max >= 2 else F0
        hm_val = F0 if (a_max + b_min_abs) == F0 else fdiv(a_max * b_min_abs, a_max + b_min_abs)
        half_op = fdiv(a_max if a_max >= b_min_abs else b_min_abs, 2)
        return (s_max, a_max, b_min_abs, hm_val, half_op)

    eps = Fraction(1, 100)
    smax_s1, _, _, comp_s1_hm, _ = _coset_ball_spectral_bounds(coset_hist[1], eps)
    smax_s2, lam_max_s2, lam_min_abs_s2, harm_mean_bound, op_norm_bound = _coset_ball_spectral_bounds(coset_hist[2], eps)
    # Also derive hypothetical s=2 coset block from the same formula
    _, _, _, comp_s2_hm_hyp, _ = _coset_ball_spectral_bounds({2: 1}, eps)
    # Exact support-sensitive bound Lambda_{2T}/2 over actual frequency differences D - D' (D, D' in S_2^{ML}):
    # nonzero Fourier diffs lie strictly on {+chi_11, -chi_11} (rank 3 <= 2T = 4)
    neg_chi_11 = tuple((-v) % 3 for v in chi_11)
    diffs_s2 = {tuple((da[i] - db[i]) % 3 for i in range(4)) for da in s2_23 for db in s2_23}
    supp_nz_s2 = sum(1 for E in diffs_s2 if E == chi_11 or E == neg_chi_11)
    lambda_2t_half_s2 = fdiv(eps * supp_nz_s2, 2)
    old_vol_bound = fdiv(eps * len(s2_23), 2)
    exact_tvd_noisy = Fraction(2, 3) * eps
    ratio_vol_vs_op = fdiv(old_vol_bound, op_norm_bound)
    ratio_vol_vs_hm = fdiv(old_vol_bound, harm_mean_bound)
    ratio_supp_vs_hm = fdiv(lambda_2t_half_s2, harm_mean_bound)
    ratio_op_vs_hm = fdiv(op_norm_bound, harm_mean_bound)
    check(
        smax_s1 == 1 and smax_s2 == 3
        and old_vol_bound == Fraction(79, 200)
        and supp_nz_s2 == 2 and lambda_2t_half_s2 == eps
        and op_norm_bound == Fraction(1, 100)
        and harm_mean_bound == Fraction(1, 150)
        and harm_mean_bound == exact_tvd_noisy
        and comp_s1_hm == F0 and comp_s1_hm < exact_tvd_noisy
        and comp_s2_hm_hyp == Fraction(1, 2) * eps
        and ratio_vol_vs_op == Fraction(79, 2)
        and ratio_vol_vs_hm == Fraction(237, 4)
        and ratio_supp_vs_hm == Fraction(3, 2)
        and ratio_op_vs_hm == Fraction(3, 2),
        "thm15_compressed_coset_bounds_39p5_59p25_vs_coarse_vol_and_1p5_vs_support_opnorm",
    )

    hm_q_ok = True
    for q_test in (3, 5, 7, 11, 13):
        lmax = Fraction(q_test - 1, 1)
        lmin_abs = F1
        hm = fdiv(lmax * lmin_abs, lmax + lmin_abs)
        half_op = fdiv(lmax, 2)
        tvd_q = Fraction(q_test - 1, q_test)
        if not (hm == tvd_q and hm < F1 and (q_test < 5 or half_op > F1)):
            hm_q_ok = False
    for alpha_t in (Fraction(3, 4), Fraction(2, 3), Fraction(1, 5)):
        lmax_a = fdiv(F1, alpha_t) - F1
        lmin_a = F1
        hm_a = fdiv(lmax_a * lmin_a, lmax_a + lmin_a)
        hop_a = fdiv(lmax_a if lmax_a >= lmin_a else lmin_a, 2)
        if not (hm_a == F1 - alpha_t and hop_a >= hm_a):
            hm_q_ok = False
    check(hm_q_ok, "thm15_full_group_harmonic_mean_vs_half_opnorm_hyperplane_and_general_alpha")

    def _certify_exact_extrema_and_harmonic_mean(mat, vec_max, vec_min, want_lmax, want_lmin):
        """Certify exact spectral extrema via coordinatewise eigenvector attainment + LDL enclosure,
        and derive the reduced harmonic mean strictly from the observed exact Rayleigh quotients."""
        dim = len(mat)
        mv_max = [sum((mat[i][j] * vec_max[j] for j in range(dim)), F0) for i in range(dim)]
        mv_min = [sum((mat[i][j] * vec_min[j] for j in range(dim)), F0) for i in range(dim)]
        norm2_max = sum((v * v for v in vec_max), F0)
        norm2_min = sum((v * v for v in vec_min), F0)
        if norm2_max == F0 or norm2_min == F0:
            raise RuntimeError("ZERO_EIGENVECTOR_INPUT")
        lmax_obs = fdiv(sum((vec_max[i] * mv_max[i] for i in range(dim)), F0), norm2_max)
        lmin_obs = fdiv(sum((vec_min[i] * mv_min[i] for i in range(dim)), F0), norm2_min)
        for i in range(dim):
            if mv_max[i] != lmax_obs * vec_max[i]:
                raise RuntimeError("EIGENVECTOR_MAX_ATTAINMENT_FAILED")
            if mv_min[i] != lmin_obs * vec_min[i]:
                raise RuntimeError("EIGENVECTOR_MIN_ATTAINMENT_FAILED")
        psd_top, _ = ldl_check_psd_or_spd(
            [[(lmax_obs - mat[i][j]) if i == j else (-mat[i][j]) for j in range(dim)] for i in range(dim)],
            strict_spd=False,
        )
        psd_bot, _ = ldl_check_psd_or_spd(
            [[(mat[i][j] - lmin_obs) if i == j else mat[i][j] for j in range(dim)] for i in range(dim)],
            strict_spd=False,
        )
        if not (psd_top and psd_bot):
            raise RuntimeError("LDL_SPECTRAL_ENCLOSURE_FAILED")
        if not (lmax_obs > F0 and lmin_obs < F0):
            raise RuntimeError("NONSTRICT_SPECTRAL_EXTREMA")
        if lmax_obs != want_lmax or lmin_obs != want_lmin:
            raise RuntimeError("SPECTRAL_EXTREMA_MISMATCH")
        a_obs = lmax_obs
        b_obs = -lmin_obs
        hm_obs = fdiv(a_obs * b_obs, a_obs + b_obs)
        return (lmax_obs, lmin_obs, hm_obs)

    def _exact_rational_matrix_rank(mat):
        """Exact Gaussian-elimination rank over Q using Fraction and fdiv (zero-float)."""
        nrows = len(mat)
        ncols = len(mat[0]) if nrows > 0 else 0
        work = [[mat[r][c] for c in range(ncols)] for r in range(nrows)]
        rk = 0
        for col in range(ncols):
            piv = -1
            for r in range(rk, nrows):
                if work[r][col] != F0:
                    piv = r
                    break
            if piv == -1:
                continue
            if piv != rk:
                work[rk], work[piv] = work[piv], work[rk]
            piv_val = work[rk][col]
            for r in range(rk + 1, nrows):
                if work[r][col] != F0:
                    fac = fdiv(work[r][col], piv_val)
                    work[r][col] = F0
                    for c in range(col + 1, ncols):
                        work[r][c] = work[r][c] - fac * work[rk][c]
            rk += 1
        return rk

    m_dense_19 = [[F0 if i == j else eps for j in range(19)] for i in range(19)]
    v_dense_max = tuple(F1 for _ in range(19))
    v_dense_min = (F1, FM1) + tuple(F0 for _ in range(17))
    lmax_dense_obs, lmin_dense_obs, hm_dense_19 = _certify_exact_extrema_and_harmonic_mean(
        m_dense_19, v_dense_max, v_dense_min, 18 * eps, -eps
    )

    m_bip_18 = [[eps if ((i < 9) != (j < 9)) else F0 for j in range(18)] for i in range(18)]
    v_bip_max = tuple(F1 for _ in range(18))
    v_bip_min = tuple(F1 if i < 9 else FM1 for i in range(18))
    lmax_bip_obs, lmin_bip_obs, hm_bip_18 = _certify_exact_extrema_and_harmonic_mean(
        m_bip_18, v_bip_max, v_bip_min, 9 * eps, -9 * eps
    )

    g_shift = (1, 1, 0, 0)
    neg_g_shift = (2, 2, 0, 0)
    two_L_02 = tuple((2 * v) % 3 for v in ml_tensor_vec((0, 2), 3))
    d_to_idx = {D: idx for idx, D in enumerate(s1_23)}
    sp_coset_hist = {}
    sp_cosets = []
    sp_vis_idx = set()
    for idx_d, D in enumerate(s1_23):
        if idx_d in sp_vis_idx:
            continue
        cur_coset = []
        for c in range(3):
            Dc = tuple((D[t] + c * g_shift[t]) % 3 for t in range(4))
            if Dc in d_to_idx:
                j_idx = d_to_idx[Dc]
                sp_vis_idx.add(j_idx)
                cur_coset.append(j_idx)
        cur_coset.sort()
        sp_cosets.append(tuple(cur_coset))
        sp_coset_hist[len(cur_coset)] = sp_coset_hist.get(len(cur_coset), 0) + 1
    sp_rank_hist = sp_coset_hist.get(2, 0) * 2 + sp_coset_hist.get(3, 0) * 3

    coset_id_of = {}
    for cid, c_members in enumerate(sp_cosets):
        for idx_m in c_members:
            coset_id_of[idx_m] = cid
    m_sparse_expected = [
        [eps if (i != j and coset_id_of[i] == coset_id_of[j]) else F0 for j in range(19)]
        for i in range(19)
    ]

    m_sparse_19 = []
    for di in s1_23:
        row_s = []
        for dj in s1_23:
            diff_ij = tuple((di[t] - dj[t]) % 3 for t in range(4))
            if diff_ij == g_shift or diff_ij == neg_g_shift:
                row_s.append(eps)
            else:
                row_s.append(F0)
        m_sparse_19.append(row_s)

    sp_entrywise_ok = (
        len(m_sparse_19) == 19
        and all(m_sparse_19[i][j] == m_sparse_expected[i][j] for i in range(19) for j in range(19))
    )
    sp_rank_computed = _exact_rational_matrix_rank(m_sparse_19)
    c3_cosets = [c for c in sp_cosets if len(c) == 3]
    if len(c3_cosets) != 1:
        raise RuntimeError("EXPECTED_UNIQUE_SIZE3_COSET_IN_SPARSE19")
    c3_0, c3_1, c3_2 = c3_cosets[0]
    v_sp_max = tuple(F1 if i in (c3_0, c3_1, c3_2) else F0 for i in range(19))
    v_sp_min = tuple(F1 if i == c3_0 else (FM1 if i == c3_1 else F0) for i in range(19))
    lmax_sp_obs, lmin_sp_obs, hm_sp_19 = _certify_exact_extrema_and_harmonic_mean(
        m_sparse_19, v_sp_max, v_sp_min, 2 * eps, -eps
    )
    nnz_sp = sum(1 for i in range(19) for j in range(19) if m_sparse_19[i][j] != F0)

    # Mandatory fail-closed zero-matrix & rank-2 K_{1,7} star mutation negative controls
    zero_bip_rejected = False
    try:
        _certify_exact_extrema_and_harmonic_mean(
            [[F0 for _ in range(18)] for _ in range(18)], v_bip_max, v_bip_min, 9 * eps, -9 * eps
        )
    except RuntimeError:
        zero_bip_rejected = True

    zero_dense_rejected = False
    try:
        _certify_exact_extrema_and_harmonic_mean(
            [[F0 for _ in range(19)] for _ in range(19)], v_dense_max, v_dense_min, 18 * eps, -eps
        )
    except RuntimeError:
        zero_dense_rejected = True

    m_sparse_zero = [[F0 for _ in range(19)] for _ in range(19)]
    zero_sp_rank = _exact_rational_matrix_rank(m_sparse_zero)
    zero_sp_extrema_rejected = False
    try:
        _certify_exact_extrema_and_harmonic_mean(
            m_sparse_zero, v_sp_max, v_sp_min, 2 * eps, -eps
        )
    except RuntimeError:
        zero_sp_extrema_rejected = True
    zero_sp_rejected = (zero_sp_rank == 0 and m_sparse_zero != m_sparse_expected and zero_sp_extrema_rejected)

    # Rank-2 star mutation K_{1,7} (+) 0_11 with edge weight eps/2 (14 nonzeros, rank 2, +-sqrt(7)*eps/2)
    half_eps = fdiv(eps, 2)
    m_sparse_star = [
        [half_eps if ((i == 0 and 1 <= j <= 7) or (j == 0 and 1 <= i <= 7)) else F0 for j in range(19)]
        for i in range(19)
    ]
    nnz_star = sum(1 for i in range(19) for j in range(19) if m_sparse_star[i][j] != F0)
    star_sp_rank = _exact_rational_matrix_rank(m_sparse_star)
    star_sp_extrema_rejected = False
    try:
        _certify_exact_extrema_and_harmonic_mean(
            m_sparse_star, v_sp_max, v_sp_min, 2 * eps, -eps
        )
    except RuntimeError:
        star_sp_extrema_rejected = True
    star_sp_rejected = (
        nnz_star == 14
        and star_sp_rank == 2
        and m_sparse_star != m_sparse_expected
        and star_sp_extrema_rejected
    )

    mutation_controls_ok = (
        zero_bip_rejected and zero_dense_rejected and zero_sp_rejected and star_sp_rejected
    )
    record_inner_witness(19 * 19 + 19 + 19 + 19 + 19 + 18 + 18)
    check(
        mutation_controls_ok,
        "thm15_zero_and_star_mutation_negative_controls_fail_closed_sparse11_dense19_bip18",
        "structural_probe",
    )

    sparse11_and_controls_ok = (
        two_L_02 == g_shift
        and sp_coset_hist == {1: 8, 2: 4, 3: 1}
        and sp_entrywise_ok
        and sp_rank_computed == 11
        and sp_rank_computed == sp_rank_hist
        and nnz_sp == 14
        and lmax_sp_obs == 2 * eps and lmin_sp_obs == -eps and hm_sp_19 == Fraction(2, 3) * eps
        and lmax_dense_obs == 18 * eps and lmin_dense_obs == -eps and hm_dense_19 == Fraction(18, 19) * eps
        and lmax_bip_obs == 9 * eps and lmin_bip_obs == -9 * eps and hm_bip_18 == Fraction(9, 2) * eps
    )
    check(
        sparse11_and_controls_ok,
        "thm15_ldl_and_eigenvector_attainment_sparse11_dense19_bipartite18_controls",
    )

    par0_strictly_contained_in_unif_supp = (
        len(par0_f3_4) == 27
        and len(all_f3_4) == 81
        and set(par0_f3_4).issubset(set(all_f3_4))
        and len(set(par0_f3_4) & set(all_f3_4)) == 27
    )
    qcma_hm_ok = True
    for m_w in range(1, 11):
        pow_w = 1 << m_w
        eta_w = Fraction(1, 4 * pow_w)
        delta_w = Fraction(1, 4 * pow_w)
        if not (pow_w * (eta_w + delta_w) == FHALF and (F1 - eta_w) > FHALF):
            qcma_hm_ok = False
    check(
        par0_strictly_contained_in_unif_supp and qcma_hm_ok,
        "cor3_par0_strict_containment_and_abstract_disjoint_qcma_thresholds_mw_1_to_10",
    )

    # Theorem 16: Boolean-prior {0,1}^N obstructions, span dims, and (Y_24, N_24)
    kern_univ_ok = True
    for q_k in (3, 5):
        w1 = cyc_zeta_pow(1, q_k)
        wm1 = cyc_zeta_pow(-1, q_k)
        c0 = cyc_sub(w1, wm1)
        c1 = cyc_sub(wm1, cyc_int(1, q_k))
        c2 = cyc_sub(cyc_int(1, q_k), w1)
        for bit_b in (0, 1):
            tot_b = cyc_add(
                c0,
                cyc_add(
                    cyc_mul(c1, cyc_zeta_pow(bit_b, q_k), q_k),
                    cyc_mul(c2, cyc_zeta_pow(-bit_b, q_k), q_k),
                ),
            )
            if tot_b != cyc_zero(q_k):
                kern_univ_ok = False
        if c0 == cyc_zero(q_k) or c1 == cyc_zero(q_k) or c2 == cyc_zero(q_k):
            kern_univ_ok = False

    c0_q3 = qz3_sub(qz3_pow_w(1), qz3_pow_w(2))
    c1_q3 = qz3_sub(qz3_pow_w(2), QZ3_ONE)
    c2_q3 = qz3_sub(QZ3_ONE, qz3_pow_w(1))
    bool4 = list(itertools.product((0, 1), repeat=4))
    blowup_ok = True
    for mult_m in (1, 10, 100):
        f_m = Fraction(mult_m, 1)
        phi_0 = qz3_add(QZ3_ONE, qz3_scale_frac(c0_q3, f_m))
        phi_p = qz3_scale_frac(c1_q3, f_m)
        phi_m = qz3_scale_frac(c2_q3, f_m)
        parseval_sum = qz3_norm_sq(phi_0) + qz3_norm_sq(phi_p) + qz3_norm_sq(phi_m)
        if parseval_sum != Fraction(1 + 9 * mult_m * mult_m, 1):
            blowup_ok = False
        for A in bool4:
            val_a = qz3_add(
                phi_0,
                qz3_add(
                    qz3_mul(phi_p, qz3_pow_w(A[0])),
                    qz3_mul(phi_m, qz3_pow_w(-A[0])),
                ),
            )
            if val_a != QZ3_ONE:
                blowup_ok = False
    check(kern_univ_ok and blowup_ok, "thm16_universal_3term_boolean_gram_kernel_and_parseval_blowup_1_plus_9M2")

    par0_bool4 = [A for A in bool4 if (sum(chi_11[i] * A[i] for i in range(4)) % 3) == 0]
    L_22 = ml_tensor_vec((2, 2), 3)
    hist_par0 = [0, 0, 0]
    for A in par0_bool4:
        hist_par0[sum(L_22[i] * A[i] for i in range(4)) % 3] += 1
    hist_unif = [0, 0, 0]
    for A in bool4:
        hist_unif[sum(L_22[i] * A[i] for i in range(4)) % 3] += 1
    tvd_par0_bool = fdiv(
        sum((abs(Fraction(hist_par0[r], len(par0_bool4)) - Fraction(hist_unif[r], 16)) for r in range(3)), F0),
        2,
    )
    check(
        len(par0_bool4) == 6
        and tuple(hist_par0) == (1, 1, 4)
        and tuple(hist_unif) == (5, 5, 6)
        and tvd_par0_bool == Fraction(7, 24),
        "thm16_boolean_prior_par0_T1_failure_exact_tvd_7_24",
    )

    deg_exp_ok = True
    for n_ex in (2, 3):
        n_len_ex = 1 << n_ex
        L_all = ml_tensor_vec((2,) * n_ex, 3)
        vals_re = []
        vals_w = []
        for idx_a in range(1 << n_len_ex):
            ip = 0
            for bit_x in range(n_len_ex):
                if (idx_a >> bit_x) & 1:
                    ip += L_all[bit_x]
            zw = qz3_pow_w(-(ip % 3))
            vals_re.append(frac_to_exact_int(zw[0]))
            vals_w.append(frac_to_exact_int(zw[1]))
        W_re = walsh_hadamard_int(vals_re)
        W_w = walsh_hadamard_int(vals_w)
        all_nz = all((W_re[s] != 0 or W_w[s] != 0) for s in range(1 << n_len_ex))
        top_mask = (1 << n_len_ex) - 1
        top_coeff = (Fraction(W_re[top_mask], 1 << n_len_ex), Fraction(W_w[top_mask], 1 << n_len_ex))
        top_n2 = qz3_norm_sq(top_coeff)
        if not (all_nz and top_n2 == fpow(Fraction(3, 4), n_len_ex)):
            deg_exp_ok = False
        record_inner_witness(1 << n_len_ex)
    check(deg_exp_ok, "thm16_single_query_boolean_fourier_degree_2n_explosion_all_16_and_256_subsets_nonzero")

    dim_23_r0, _, _ = _exact_dual_span_dim_q3(balls_2_3[0], 2)
    dim_23_r1, null_23_r1, _ = _exact_dual_span_dim_q3(balls_2_3[1], 2)
    dim_23_r2, _, _ = _exact_dual_span_dim_q3(balls_2_3[2], 2)
    check(
        dim_23_r0 == 1 and dim_23_r1 == 11 and len(null_23_r1) == 5 and dim_23_r2 == 16,
        "thm16_exact_boolean_span_dims_n2_q3_1_11_16",
    )

    balls_3_3 = build_rank_balls_fq(3, 3, 2)
    check(
        len(balls_3_3[0]) == 1 and len(balls_3_3[1]) == 55 and len(balls_3_3[2]) == 973,
        "thm16_rank_balls_n3_q3_1_55_973",
    )
    dim_33_r0, null_33_r0, _ = _exact_dual_span_dim_q3(balls_3_3[0], 3)
    dim_33_r1, null_33_r1, _ = _exact_dual_span_dim_q3(balls_3_3[1], 3)
    dim_33_r2, null_33_r2, _ = _exact_dual_span_dim_q3(balls_3_3[2], 3)
    check(
        dim_33_r0 == 1 and len(null_33_r0) == 255
        and dim_33_r1 == 35 and len(null_33_r1) == 221
        and dim_33_r2 == 233 and len(null_33_r2) == 23,
        "thm16_exact_dual_certified_boolean_span_dims_n3_q3_1_35_and_233_of_256",
    )

    v0_bool8 = null_33_r2[0]
    bool8 = list(itertools.product((0, 1), repeat=8))
    y24 = [bool8[i] for i in range(256) if v0_bool8[i] == 1]
    n24 = [bool8[i] for i in range(256) if v0_bool8[i] == -1]
    other_vals = [v for v in v0_bool8 if v not in (-1, 0, 1)]
    w_v0 = walsh_hadamard_int(v0_bool8)
    deg_hist_v0 = {}
    for mask_m, wv in enumerate(w_v0):
        if wv != 0:
            wt = popcount(mask_m)
            deg_hist_v0[wt] = deg_hist_v0.get(wt, 0) + 1
    y24_coord_sums = tuple(sum(A[j] for A in y24) for j in range(8))
    n24_coord_sums = tuple(sum(A[j] for A in n24) for j in range(8))
    le4_marginals_match = True
    le4_subsets_checked = 0
    for k_sub in range(1, 5):
        for cols_sub in itertools.combinations(range(8), k_sub):
            le4_subsets_checked += 1
            hy = {}
            hn = {}
            for A in y24:
                key_s = tuple(A[c] for c in cols_sub)
                hy[key_s] = hy.get(key_s, 0) + 1
            for A in n24:
                key_s = tuple(A[c] for c in cols_sub)
                hn[key_s] = hn.get(key_s, 0) + 1
            if hy != hn:
                le4_marginals_match = False
                break
        if not le4_marginals_match:
            break
    record_inner_witness(le4_subsets_checked)
    check(
        y24_coord_sums == (0, 12, 12, 12, 12, 12, 12, 12)
        and n24_coord_sums == (0, 12, 12, 12, 12, 12, 12, 12)
        and (24 % 16 != 0)
        and le4_subsets_checked == 162
        and le4_marginals_match,
        "thm16_y24_n24_identical_le4_marginals_and_fixed_first_bit_A0_zero",
    )

    y24_n24_zero_td = True
    for D in sorted(balls_3_3[2]):
        acc_y = cyc_zero(3)
        for A in y24:
            acc_y = cyc_add(acc_y, cyc_zeta_pow(-(sum(D[i] * A[i] for i in range(8)) % 3), 3))
        acc_n = cyc_zero(3)
        for A in n24:
            acc_n = cyc_add(acc_n, cyc_zeta_pow(-(sum(D[i] * A[i] for i in range(8)) % 3), 3))
        if acc_y != acc_n:
            y24_n24_zero_td = False
            break
    record_inner_witness(973)
    check(
        len(other_vals) == 0
        and len(y24) == 24
        and len(n24) == 24
        and len(set(y24) & set(n24)) == 0
        and deg_hist_v0 == {5: 6, 6: 6}
        and y24_n24_zero_td,
        "thm16_explicit_disjoint_boolean_Y24_N24_exact_zero_T1_quantum_td_on_973_chars",
    )

    # Theorem 17: Unconditional Boolean-prior adaptive quantum & amplified-QCMA lower bound for Parity
    even_bool4 = [A for A in bool4 if (sum(A) & 1) == 0]
    odd_bool4 = [A for A in bool4 if (sum(A) & 1) == 1]
    parity_id_ok = True
    full_supp_count = 0
    zero_part_supp_count = 0
    for E in all_f3_4:
        lhs_e = qz3_sub(_avg_phase_qz3(even_bool4, E), _avg_phase_qz3(odd_bool4, E))
        rhs_e = (Fraction(2, 1), F0)
        for ex in E:
            fac = qz3_scale_frac(qz3_sub(QZ3_ONE, qz3_pow_w(-ex)), FHALF)
            rhs_e = qz3_mul(rhs_e, fac)
        if lhs_e != rhs_e:
            parity_id_ok = False
        if all(ex != 0 for ex in E):
            full_supp_count += 1
            if qz3_norm_sq(lhs_e) != Fraction(81, 64):
                parity_id_ok = False
        else:
            zero_part_supp_count += 1
            if lhs_e != QZ3_ZERO:
                parity_id_ok = False
    record_inner_witness(81)
    check(
        parity_id_ok and full_supp_count == 16 and zero_part_supp_count == 65,
        "thm17_boolean_parity_exact_fourier_product_identity_all_81_chars_F3_4",
    )

    hist_ev_22 = [0, 0, 0]
    for A in even_bool4:
        hist_ev_22[sum(L_22[i] * A[i] for i in range(4)) % 3] += 1
    hist_od_22 = [0, 0, 0]
    for A in odd_bool4:
        hist_od_22[sum(L_22[i] * A[i] for i in range(4)) % 3] += 1
    tvd_parity_n2_q3 = fdiv(
        sum((abs(Fraction(hist_ev_22[r], 8) - Fraction(hist_od_22[r], 8)) for r in range(3)), F0),
        2,
    )
    check(
        tuple(hist_ev_22) == (1, 1, 6)
        and tuple(hist_od_22) == (4, 4, 0)
        and tvd_parity_n2_q3 == Fraction(3, 4),
        "thm17_boolean_parity_small_n2_q3_T1_contrast_tvd_3_4",
        category="structural_probe",
    )

    b_q3_n6 = (1 + 2 * int_pow(3, 6)) * fpow(Fraction(3, 4), 32)
    b_q3_n8_t3 = int_pow(3, 27) * fpow(Fraction(3, 4), 128)
    b_q5_n14_t5 = int_pow(5, 5 * 15) * fpow(Fraction(24, 25), 1 << 13)
    b_q11_n17_t10 = int_pow(11, 10 * 18) * fpow(Fraction(120, 121), 1 << 16)
    qcma_thresh_mw10 = Fraction(1, 3 * (1 << 10))
    vac_ratio = Fraction(1 << 19, 53 * 53)
    vac_mw_half = Fraction(int_pow(20, 3), 2)
    check(
        b_q3_n6 < Fraction(1, 6)
        and b_q3_n8_t3 < Fraction(1, 1000)
        and b_q5_n14_t5 < qcma_thresh_mw10
        and b_q11_n17_t10 < qcma_thresh_mw10
        and vac_ratio < vac_mw_half,
        "thm17_exact_rational_boolean_parity_quantum_qcma_and_vacuity_boundary",
    )

    # Counterexample A algorithmic witness + Counterexample B bound-weakness check + nonvacuous n=18 QCMA certificate
    ceA_prod = 53 * 53 * 1
    ceA_bound_ub = Fraction(1 << 19, 53 * 53 * 2 * 21 * 3)
    mw_ceB = (1 << 20) // (20 * 20)
    ceB_prod = 9 * mw_ceB
    ceB_bound_ub = Fraction(1 << 19, 9 * (mw_ceB + 1) * 21)

    # Exact zero-float bounds on ln 2 via 2 * sum_{k=0}^5 1/((2k+1) 3^(2k+1))
    ln2_lo = F0
    for k_ln in range(6):
        ln2_lo += Fraction(2, (2 * k_ln + 1) * int_pow(3, 2 * k_ln + 1))
    ln2_tail = Fraction(2, 13 * int_pow(3, 13)) * Fraction(9, 8)
    ln2_hi = ln2_lo + ln2_tail
    mw_cert = 10
    n_cert = 18
    q_cert = 5
    t_orig_cert = 1
    ceil_arg_lo = 9 * (mw_cert + 2) * ln2_lo
    ceil_arg_hi = 9 * (mw_cert + 2) * ln2_hi
    ceil_val = 75
    r_amp_cert = 2 * ceil_val + 1
    t_amp_cert = r_amp_cert * t_orig_cert
    exp_margin_delta_1_4_ok = (
        int_pow(q_cert * q_cert * (mw_cert + 1), 2) <= (1 << ((3 * n_cert) >> 1))
    )
    exp_margin_td_ok = (
        3 * (1 << mw_cert) * int_pow(q_cert, t_amp_cert * (n_cert + 1)) * int_pow(q_cert * q_cert - 1, 1 << (n_cert - 1))
        < int_pow(q_cert * q_cert, 1 << (n_cert - 1))
    )
    check(
        ceA_prod < (1 << 12) and ceA_bound_ub < Fraction(2, 1)
        and mw_ceB == 2621 and ceB_prod < (1 << 15) and ceB_bound_ub < Fraction(2, 1)
        and ceil_arg_lo > Fraction(ceil_val - 1, 1) and ceil_arg_hi <= Fraction(ceil_val, 1)
        and r_amp_cert == 151 and Fraction(r_amp_cert, 18) > (mw_cert + 2) * ln2_hi
        and t_orig_cert >= 1 and t_amp_cert == r_amp_cert * t_orig_cert
        and exp_margin_delta_1_4_ok and exp_margin_td_ok,
        "thm17_ceA_ceB_bound_weakness_and_nonvacuous_n18_T1_R151_qcma_certificate",
    )

    # Genuine zero-shortcut executable verification of witness-free randomized block-parity algorithm (Counterexample A):
    # n=6 (N=64) queried strictly through the original 6-variable oracle over prime q=17 (4 blocks of B=16; 4*B/q^2 = 64/289 < 1/4).
    class _PrefixFixedMLEOracleView:
        def __init__(self, parent_orc, prefix_bits):
            self.parent = parent_orc
            self.prefix_bits = prefix_bits
            self.q = parent_orc.q
            self.n = parent_orc.n - len(prefix_bits)

        def query(self, z_sub):
            return self.parent.query(self.prefix_bits + tuple(z_sub))

    q_bp = 17
    bp_tables = (
        ("all_ones_even", (1,) * 64),
        ("wt1_odd", tuple(1 if x == 19 else 0 for x in range(64))),
        ("balanced_even", tuple(1 if (x & 1) == 0 else 0 for x in range(64))),
        ("pseudo_odd", tuple(1 if (((x * 13 + 5) % 17) < 8) ^ (x == 0) else 0 for x in range(64))),
    )
    bp_alg_ok = True
    bp_total_evals = 0
    bp_uncond_correct_votes = 0
    bp_cond_total = 0
    bp_cond_correct = 0
    bp_total_bad_masks = 0
    bp_correct_blk_majs = 0
    bp_correct_global_pars = 0
    for _, tbl_bp in bp_tables:
        # Algorithm path: strictly queries the original 6-variable oracle with NO access to tbl_bp or true parities
        orc_6 = TrackedMLEOracle(tbl_bp, 6, q_bp, "bp_6var")
        alg_block_pars = []
        alg_blk_votes = []
        for blk_id in range(4):
            pref_bits = int_to_bits_msb(blk_id, 2)
            blk_view = _PrefixFixedMLEOracleView(orc_6, pref_bits)
            blk_votes_cur = []
            ones_votes = 0
            for mask_a in range(16):
                a_bits = int_to_bits_msb(mask_a, 4)
                q_before = orc_6.query_count
                w_mod = eval_sg_at_poles_diagonal_lagrange(blk_view, a_bits)
                q_used = orc_6.query_count - q_before
                if q_used > popcount(mask_a) + 1:
                    bp_alg_ok = False
                lifted_w = balanced_lift(w_mod, q_bp)
                vote_par = lifted_w & 1
                ones_votes += vote_par
                blk_votes_cur.append((w_mod, lifted_w, vote_par))
                bp_total_evals += 1
            if ones_votes * 2 > 16:
                alg_blk_par = 1
            elif ones_votes * 2 < 16:
                alg_blk_par = 0
            else:
                alg_blk_par = -1
                bp_alg_ok = False
            alg_block_pars.append(alg_blk_par)
            alg_blk_votes.append(blk_votes_cur)
        alg_global_par = sum(alg_block_pars) & 1

        # Independent validation path against exact truth table
        true_global_par = sum(tbl_bp) & 1
        if alg_global_par == true_global_par:
            bp_correct_global_pars += 1
        else:
            bp_alg_ok = False
        for blk_id in range(4):
            sub_tbl = tbl_bp[blk_id * 16 : (blk_id + 1) * 16]
            true_blk_par = sum(sub_tbl) & 1
            if alg_block_pars[blk_id] == true_blk_par:
                bp_correct_blk_majs += 1
            else:
                bp_alg_ok = False
            sum_w2 = 0
            bad_masks_blk = 0
            for mask_a in range(16):
                w_mod, lifted_w, vote_par = alg_blk_votes[blk_id][mask_a]
                w_true = sum((-1 if bit_parity(mask_a & xv) else 1) * sub_tbl[xv] for xv in range(16))
                if (w_true % q_bp) != w_mod:
                    bp_alg_ok = False
                sum_w2 += w_true * w_true
                if vote_par == true_blk_par:
                    bp_uncond_correct_votes += 1
                if 2 * abs(w_true) >= q_bp:
                    bad_masks_blk += 1
                    bp_total_bad_masks += 1
                else:
                    bp_cond_total += 1
                    if lifted_w == w_true and vote_par == true_blk_par:
                        bp_cond_correct += 1
                    else:
                        bp_alg_ok = False
            if sum_w2 != 16 * sum(sub_tbl) or Fraction(bad_masks_blk, 16) > Fraction(4 * 16, q_bp * q_bp):
                bp_alg_ok = False
    # Exact zero-float binomial tail for odd repetition count r_rep = 9 under worst-case single-mask error p = 64/289
    p_bp_max = Fraction(64, 289)
    q_bp_min = F1 - p_bp_max
    r_bp_rep = 9
    blk_err_r9 = sum(
        (Fraction(binom_int(r_bp_rep, j_e), 1) * fpow(p_bp_max, j_e) * fpow(q_bp_min, r_bp_rep - j_e) for j_e in range(5, r_bp_rep + 1)),
        F0,
    )
    union_err_4blk_r9 = 4 * blk_err_r9
    record_inner_witness(bp_total_evals)
    check(
        bp_alg_ok
        and bp_total_evals == 256
        and bp_uncond_correct_votes == 252
        and bp_total_bad_masks == 4
        and bp_cond_total == 252
        and bp_cond_correct == 252
        and bp_correct_blk_majs == 16
        and bp_correct_global_pars == 4
        and p_bp_max < Fraction(1, 4)
        and blk_err_r9 < Fraction(1, 30)
        and union_err_4blk_r9 < Fraction(1, 6),
        "thm17_ceA_zero_shortcut_block_parity_n6_q17_252_256_uncond_16_16_majs_and_r9_tail",
    )

    records.append(
        f"M9|COSET:{coset_hist}|TIGHT:79/2,237/4|SP11:{sp_rank_computed},{lmax_sp_obs},{lmin_sp_obs},{hm_sp_19}|DENSE:{lmax_dense_obs},{lmin_dense_obs},{hm_dense_19}|BIP18:{lmax_bip_obs},{lmin_bip_obs},{hm_bip_18}|PAR0_BOOL:7/24|DIMS:1,11,16,{dim_33_r0},35,233|Y24N24:OK|PARITY:3/4,N18R151,BP252_256_16_16"
    )
    return {
        "n2_q3_coset_blocks_S1_S2": {1: coset_hist[1], 2: coset_hist[2]},
        "noisy_par0_tightening_opnorm_vs_coarse_vol": str(ratio_vol_vs_op),
        "noisy_par0_tightening_harmonic_vs_coarse_vol": str(ratio_vol_vs_hm),
        "noisy_par0_tightening_harmonic_vs_support_and_opnorm": (str(ratio_supp_vs_hm), str(ratio_op_vs_hm)),
        "pauli_Y_asymmetric_trace_lifting_both_orderings_caught": True,
        "sparse11_computed_rank": sp_rank_computed,
        "sparse11_observed_extrema_and_hm": (str(lmax_sp_obs), str(lmin_sp_obs), str(hm_sp_19)),
        "dense19_observed_extrema_and_hm": (str(lmax_dense_obs), str(lmin_dense_obs), str(hm_dense_19)),
        "bipartite18_observed_extrema_and_hm": (str(lmax_bip_obs), str(lmin_bip_obs), str(hm_bip_18)),
        "sparse11_entrywise_coset_and_zero_star_mutation_controls_ok": (sparse11_and_controls_ok and mutation_controls_ok),
        "boolean_par0_T1_tvd_n2_q3": str(tvd_par0_bool),
        "boolean_parity_T1_tvd_n2_q3": str(tvd_parity_n2_q3),
        "boolean_span_dims_q3_n2": (dim_23_r0, dim_23_r1, dim_23_r2),
        "boolean_span_dims_q3_n3": (dim_33_r0, dim_33_r1, dim_33_r2),
        "boolean_y24_n24_A0_fixed_zero_and_162_le4_marginals_match": True,
        "boolean_y24_n24_zero_T1_td_on_973_chars_verified": True,
        "boolean_parity_nonvacuous_n18_R151_verified": True,
        "ceA_block_parity_n6_q17_votes_uncond_cond_majs_globals": (
            bp_uncond_correct_votes,
            bp_total_evals,
            bp_cond_correct,
            bp_correct_blk_majs,
            bp_correct_global_pars,
        ),
        "ceA_r9_union_err_lt_1_6": True,
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 10: PIGEONHOLE-PROJECTION SUBLINEAR-PRIME BREAKTHROUGH, DAVENPORT
#            UPPER BOUNDS, & NONLINEAR ADAPTIVE SINGLE-PRIME DICHOTOMY
# ===========================================================================

def _pigeonhole_recurrence_lb(q, n):
    """Exact integer lower bound from Theorem 6:
    R_q(0) = 1, R_q(k) >= R_q(k-1) + ceil(R_q(k-1)/(q-1)) for k = 1..n."""
    r_val = 1
    m = q - 1
    for _ in range(n):
        r_val = r_val + ((r_val + m - 1) // m)
    return r_val


def _sympair_exact_binom_lb(q, n):
    """Exact integer ceiling of Theorem 5 symmetric-pair bound for quantitative comparison."""
    best = 1
    two_n = 1 << n
    comb = [binom_int(n, j) for j in range(n + 1)]
    for k in range(n):
        d = (n + k) >> 1
        tail = sum(comb[d + 1:])
        num = int_pow(q - 1, k + 1) * tail
        den = int_pow(q - 2, k + 1) * two_n
        ceil_val = (num + den - 1) // den
        if ceil_val > best:
            best = ceil_val
    return best


def _exact_block_product_ub(q, n):
    """Exact Corollary 1 block-product upper bound prod_i (k_i + 1) with k_i <= q-1."""
    rem = n
    m = q - 1
    prod = 1
    while rem > 0:
        b = m if rem >= m else rem
        prod *= (b + 1)
        rem -= b
    return prod


def run_module_10_sublinear_prime_pigeonhole_and_nonlinear():
    set_section("M10_SUBLINEAR_PRIME_PIGEONHOLE_AND_NONLINEAR_DICHOTOMY")
    records = []

    # Theorem 6: Exact R_q(k) = k + 1 (k < q) & Pigeonhole-Projection Recurrence
    r3_seq = tuple(_pigeonhole_recurrence_lb(3, k) for k in range(11))
    r5_seq = tuple(_pigeonhole_recurrence_lb(5, k) for k in range(11))
    r7_seq = tuple(_pigeonhole_recurrence_lb(7, k) for k in range(11))
    check(
        r3_seq == (1, 2, 3, 5, 8, 12, 18, 27, 41, 62, 93)
        and r5_seq == (1, 2, 3, 4, 5, 7, 9, 12, 15, 19, 24)
        and r7_seq == (1, 2, 3, 4, 5, 6, 7, 9, 11, 13, 16),
        "thm6_exact_pigeonhole_recurrence_sequences_q3_q5_q7",
    )

    cf_ok = True
    for q_cf in (3, 5, 7, 11):
        ratio = Fraction(q_cf, q_cf - 1)
        for n_cf in range(1, 61):
            rec_v = Fraction(_pigeonhole_recurrence_lb(q_cf, n_cf), 1)
            geom_v = fpow(ratio, n_cf)
            piecewise_v = (
                Fraction(n_cf + 1, 1)
                if n_cf <= q_cf - 1
                else Fraction(q_cf, 1) * fpow(ratio, n_cf - (q_cf - 1))
            )
            if rec_v < piecewise_v or piecewise_v < geom_v:
                cf_ok = False
                break
        record_inner_witness(60)
    check(cf_ok, "thm6_piecewise_and_universal_geom_bounds_all_q3_5_7_11_n1_to_60")

    low_n_cases = (
        (5, 1, 2, Fraction(64, 25), Fraction(5, 4)),
        (5, 2, 3, Fraction(16, 5), Fraction(25, 16)),
        (7, 4, 5, Fraction(36, 7), Fraction(2401, 1296)),
    )
    low_n_ok = True
    for q_f, n_f, exact_r, bad_unguarded, valid_geom in low_n_cases:
        rec_f = _pigeonhole_recurrence_lb(q_f, n_f)
        unguarded_f = Fraction(q_f, 1) * fpow(Fraction(q_f, q_f - 1), n_f - (q_f - 1))
        geom_f = fpow(Fraction(q_f, q_f - 1), n_f)
        if not (
            rec_f == exact_r
            and unguarded_f == bad_unguarded
            and unguarded_f > Fraction(exact_r, 1)
            and geom_f == valid_geom
            and Fraction(exact_r, 1) > geom_f
        ):
            low_n_ok = False
    check(low_n_ok, "thm6_piecewise_equality_vs_unguarded_violation_and_geom_strictness_5_1_5_2_7_4")

    balls_2_5 = build_rank_balls_fq(2, 5, 2)
    chi_11_q5 = (1, 4, 4, 1)
    # Explicit 3-term canonical-MLE upper-bound witness for chi_11 in F_5^4: 3*L_(0,0) + 4*L_(1,1) + 3*L_(2,2) == (1,4,4,1) mod 5
    r5_2_terms = (((0, 0), 3), ((1, 1), 4), ((2, 2), 3))
    r5_2_comb = tuple(
        sum(coeff * ml_tensor_vec(z_pt, 5)[idx] for z_pt, coeff in r5_2_terms) % 5
        for idx in range(4)
    )
    r5_2_metered_ok = True
    for x_b in range(4):
        e_tbl = tuple(1 if j == x_b else 0 for j in range(4))
        orc_52 = TrackedMLEOracle(e_tbl, 2, 5, "r5_2")
        val_52 = sum(coeff * orc_52.query(z_pt) for z_pt, coeff in r5_2_terms) % 5
        if orc_52.query_count != 3 or val_52 != chi_11_q5[x_b]:
            r5_2_metered_ok = False
            break
    r5_2_exact = len(r5_2_terms)
    check(
        len(balls_2_5[1]) == 101
        and (chi_11_q5 not in balls_2_5[2])
        and r5_2_comb == chi_11_q5
        and r5_2_metered_ok
        and r5_2_exact == 3,
        "thm6_exact_R5_2_equals_3_via_complete_S2_ball_and_explicit_3term_witness_in_F5_4",
    )
    record_inner_witness(len(balls_2_5[1]) * (len(balls_2_5[1]) - 1) + 4 * len(r5_2_terms))

    rs_3_120 = _sympair_exact_binom_lb(3, 120)
    new_3_120 = _pigeonhole_recurrence_lb(3, 120)
    rs_5_250 = _sympair_exact_binom_lb(5, 250)
    new_5_250 = _pigeonhole_recurrence_lb(5, 250)
    rs_7_400 = _sympair_exact_binom_lb(7, 400)
    new_7_400 = _pigeonhole_recurrence_lb(7, 400)
    rs_11_200 = _sympair_exact_binom_lb(11, 200)
    new_11_200 = _pigeonhole_recurrence_lb(11, 200)
    check(
        rs_3_120 == 51054169252
        and new_3_120 == 2193180411619173533387
        and 10 * new_3_120 > 42 * int_pow(10, 10) * rs_3_120
        and rs_5_250 == 3173
        and new_5_250 == 4537411688566950663892360
        and 10 * new_5_250 > 14 * int_pow(10, 21) * rs_5_250
        and rs_7_400 == 96
        and new_7_400 == 2425412360943321949319808792
        and 10 * new_7_400 > 25 * int_pow(10, 25) * rs_7_400
        and rs_11_200 == 1
        and new_11_200 == 1175941594
        and new_11_200 > int_pow(10, 9),
        "thm6_exact_benchmark_equalities_and_cross_multiplied_domination_factors",
    )

    # Theorem 7 (Part 1): Minimal-Zero-Sum / Davenport Upper Bound R_q(d(q-2)+1) <= (q-1)^d + 1
    pts_2_3 = (((0, 0), 2), ((1, 1), 2), ((2, 2), 2))
    pts_3_3 = (((1, 1, 1), 2), ((1, 2, 2), 2), ((2, 1, 2), 2), ((2, 2, 1), 2), ((0, 0, 0), 1))
    dav_summary = {}
    for q_d, d_d in ((3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)):
        m_d = q_d - 1
        vecs = []
        for i in range(d_d):
            e_i = tuple(1 if j == i else 0 for j in range(d_d))
            for _ in range(m_d - 1):
                vecs.append(e_i)
        vecs.append((1,) * d_d)
        n_d = len(vecs)
        min_zs_ok = True
        for mask_s in range(1, (1 << n_d) - 1):
            tot = [0] * d_d
            for j in range(n_d):
                if (mask_s >> j) & 1:
                    for i in range(d_d):
                        tot[i] = (tot[i] + vecs[j][i]) % m_d
            if all(t == 0 for t in tot):
                min_zs_ok = False
                break
        full_zero = all((sum(v[i] for v in vecs) % m_d) == 0 for i in range(d_d))
        q_cnt = int_pow(m_d, d_d) + 1
        bp_ub = _exact_block_product_ub(q_d, n_d)
        extra_ok = True
        if q_d == 3 and d_d == 4:
            # At (q=3, d=4, n=5): Davenport gives 17 < 18 (block-product); construct and meter
            # the genuine 15-term 5-variable tensor decomposition (3+2) across all 32 basis tables
            pts_5_3 = tuple((z1 + z2, (c1 * c2) % 3) for z1, c1 in pts_3_3 for z2, c2 in pts_2_3)
            distinct_pts_5_3 = len({z for z, _ in pts_5_3})
            chi_5 = tuple(1 if (popcount(x) & 1) == 0 else -1 for x in range(32))
            dav5_ok = (len(pts_5_3) == 15 and distinct_pts_5_3 == 15)
            if dav5_ok:
                for x_b in range(32):
                    tbl_5 = tuple(1 if i == x_b else 0 for i in range(32))
                    orc_5 = TrackedMLEOracle(tbl_5, 5, 3)
                    est_5 = sum(c * orc_5.query(z) for z, c in pts_5_3) % 3
                    if len(orc_5.queries) != 15 or est_5 != (chi_5[x_b] % 3):
                        dav5_ok = False
                        break
            record_inner_witness(32 * 15)
            extra_ok = (q_cnt == 17 and bp_ub == 18 and dav5_ok and len(pts_5_3) < q_cnt < bp_ub)
        check(
            n_d == d_d * (q_d - 2) + 1 and min_zs_ok and full_zero and q_cnt <= bp_ub
            and (d_d != 2 or q_cnt < bp_ub) and extra_ok,
            f"thm7_davenport_minimal_zero_sum_q{q_d}_d{d_d}_n{n_d}_{q_cnt}_vs_bp{bp_ub}",
        )
        # Executed subset evaluations: (2^n_d - 2) proper nonempty subsets in loop + 1 full subset check
        record_inner_witness((1 << n_d) - 1)
        dav_summary[f"q{q_d}_d{d_d}_n{n_d}"] = (q_cnt, bp_ub)

    pts_6_3 = tuple((z1 + z2, (c1 * c2) % 3) for z1, c1 in pts_3_3 for z2, c2 in pts_3_3)
    chi_6 = tuple(1 if (popcount(x) & 1) == 0 else -1 for x in range(64))
    dav6_ok = True
    for x_b in range(64):
        tbl = tuple(1 if i == x_b else 0 for i in range(64))
        orc = TrackedMLEOracle(tbl, 6, 3)
        est = sum(c * orc.query(z) for z, c in pts_6_3) % 3
        if len(orc.queries) != 25 or est != (chi_6[x_b] % 3):
            dav6_ok = False
            break
    bent6 = tuple(
        1 if ((((x >> 5) & 1) & ((x >> 4) & 1)) ^ (((x >> 3) & 1) & ((x >> 2) & 1)) ^ (((x >> 1) & 1) & (x & 1))) == 0 else -1
        for x in range(64)
    )
    orc_b6 = TrackedMLEOracle(bent6, 6, 3)
    est_b6 = sum(c * orc_b6.query(z) for z, c in pts_6_3) % 3
    w_b6_true = sum(bent6[x] * chi_6[x] for x in range(64))
    record_inner_witness(65 * 25)
    check(
        len(pts_6_3) == 25 and 25 < _exact_block_product_ub(3, 6)
        and int_pow(5, 2) < int_pow(3, 3)
        and dav6_ok
        and len(orc_b6.queries) == 25
        and est_b6 == (w_b6_true % 3),
        "thm7_live_metered_davenport_3plus3_n6_q3_25q_beats_27q_all_64_basis_and_bent",
    )

    vecs_7_5 = ((1, 0), (1, 0), (1, 0), (0, 1), (0, 1), (0, 1), (1, 1))
    pts_7_5 = []
    for x0 in range(4):
        for x1 in range(4):
            z_pt = tuple((2 * mod_pow(2, (x0 * v0 + x1 * v1) % 4, 5)) % 5 for v0, v1 in vecs_7_5)
            pts_7_5.append((z_pt, 3))
    pts_7_5.append(((0,) * 7, 2))
    pts_7_5 = tuple(pts_7_5)
    chi_7 = tuple(1 if (popcount(x) & 1) == 0 else -1 for x in range(128))
    dav7_ok = True
    for x_b in range(128):
        tbl = tuple(1 if i == x_b else 0 for i in range(128))
        orc = TrackedMLEOracle(tbl, 7, 5)
        est = sum(c * orc.query(z) for z, c in pts_7_5) % 5
        if len(orc.queries) != 17 or est != (chi_7[x_b] % 5):
            dav7_ok = False
            break
    record_inner_witness(128 * 17)
    check(
        len(pts_7_5) == 17 and 17 < _exact_block_product_ub(5, 7) and dav7_ok,
        "thm7_live_metered_davenport_n7_q5_17q_beats_20q_all_128_basis_tables",
    )

    # Theorem 7 (Parts 2--4): Exhaustive Deterministic Nonlinear & Adaptive Single-Prime Dichotomy
    def _adaptive_tree_exists(resp_rows, tvals, idx_subset, max_d):
        n_q = len(resp_rows)
        memo = {}

        def solve(idxs, d):
            t0 = tvals[idxs[0]]
            if all(tvals[i] == t0 for i in idxs):
                return True
            if d == 0:
                return False
            key = (idxs, d)
            if key in memo:
                return memo[key]
            for zi in range(n_q):
                b0, b1, b2 = [], [], []
                row = resp_rows[zi]
                for i in idxs:
                    rv = row[i]
                    if rv == 0:
                        b0.append(i)
                    elif rv == 1:
                        b1.append(i)
                    else:
                        b2.append(i)
                ne = [tuple(b) for b in (b0, b1, b2) if b]
                if len(ne) <= 1:
                    continue
                ne.sort(key=len)
                if all(solve(sub, d - 1) for sub in ne):
                    memo[key] = True
                    return True
            memo[key] = False
            return False

        return solve(idx_subset, max_d)

    tbls2 = list(itertools.product((1, -1), repeat=4))
    chi2_pm = (1, -1, -1, 1)
    w2_mod3 = tuple(sum(f[x] * chi2_pm[x] for x in range(4)) % 3 for f in tbls2)
    qpts2 = list(itertools.product(range(3), repeat=2))
    resp2 = [tuple(sum(ml_tensor_vec(z, 3)[x] * f[x] for x in range(4)) % 3 for f in tbls2) for z in qpts2]
    all2 = tuple(range(16))
    check(
        (not _adaptive_tree_exists(resp2, w2_mod3, all2, 2))
        and _adaptive_tree_exists(resp2, w2_mod3, all2, 3),
        "thm7_n2_q3_exact_adaptive_boolean_depth_equals_3",
    )

    tbls3 = list(itertools.product((1, -1), repeat=8))
    chi3_pm = tuple(1 if (popcount(x) & 1) == 0 else -1 for x in range(8))
    w3_int = tuple(sum(f[x] * chi3_pm[x] for x in range(8)) for f in tbls3)
    w3_mod3 = tuple(v % 3 for v in w3_int)
    w3_is0_mod3 = tuple(1 if (v % 3 == 0) else 0 for v in w3_int)
    w3_gap4_t = tuple(1 if abs(v) >= 4 else 0 for v in w3_int)
    w3_sign_t = tuple(1 if v > 0 else 0 for v in w3_int)
    w3_gap8_t = tuple(1 if abs(v) == 8 else 0 for v in w3_int)

    qpts3 = list(itertools.product(range(3), repeat=3))
    resp3 = [tuple(sum(ml_tensor_vec(z, 3)[x] * f[x] for x in range(8)) % 3 for f in tbls3) for z in qpts3]
    all3 = tuple(range(256))
    gap4_idx = tuple(i for i in range(256) if abs(w3_int[i]) >= 4 or w3_int[i] == 0)
    sign_idx = tuple(i for i in range(256) if w3_int[i] != 0)
    gap8_idx = tuple(i for i in range(256) if abs(w3_int[i]) == 8 or w3_int[i] == 0)

    check(
        not _adaptive_tree_exists(resp3, w3_mod3, all3, 4),
        "thm7_n3_q3_exact_mod3_impossible_adaptive_depth_4",
    )
    check(
        not _adaptive_tree_exists(resp3, w3_is0_mod3, all3, 4),
        "thm7_n3_q3_binary_mod3_zero_impossible_adaptive_depth_4",
    )
    check(
        len(gap4_idx) == 144 and (not _adaptive_tree_exists(resp3, w3_gap4_t, gap4_idx, 4)),
        "thm7_n3_q3_gap_half_impossible_adaptive_depth_4",
    )
    check(
        len(sign_idx) == 186 and (not _adaptive_tree_exists(resp3, w3_sign_t, sign_idx, 4)),
        "thm7_n3_q3_sign_impossible_adaptive_depth_4",
    )
    # Matching positive depth-5 certificates for all four harder targets plus explicit 5-query nonadaptive Gap-1/2 witness
    na5_gap4_pts = ((0, 0, 2), (0, 2, 0), (1, 1, 2), (2, 1, 0), (2, 2, 1))
    na5_gap4_z = tuple(qpts3.index(p) for p in na5_gap4_pts)
    na5_seen = {}
    na5_gap4_ok = True
    for idx_g4 in gap4_idx:
        sig_g4 = tuple(resp3[zi][idx_g4] for zi in na5_gap4_z)
        if sig_g4 in na5_seen and na5_seen[sig_g4] != w3_gap4_t[idx_g4]:
            na5_gap4_ok = False
            break
        na5_seen[sig_g4] = w3_gap4_t[idx_g4]
    check(
        _adaptive_tree_exists(resp3, w3_mod3, all3, 5)
        and _adaptive_tree_exists(resp3, w3_is0_mod3, all3, 5)
        and _adaptive_tree_exists(resp3, w3_gap4_t, gap4_idx, 5)
        and _adaptive_tree_exists(resp3, w3_sign_t, sign_idx, 5)
        and na5_gap4_ok,
        "thm7_n3_q3_all_four_harder_targets_exact_adaptive_depth_5_and_na5_gap_half",
    )
    record_inner_witness(2 * (len(all3) + len(all3) + len(gap4_idx) + len(sign_idx)) + len(gap4_idx))

    # Four-query Booleanity-forcing conjunction of three quadratic zero tests (total degree 6 over F_3)
    # plus exact F_3 degree-bound rank audit on the 72 promise tables and genuine degree-2 indicator 1 - L(f)^2
    gap8_depth3_imp = not _adaptive_tree_exists(resp3, w3_gap8_t, gap8_idx, 3)
    nl_q4 = ((0, 0, 0), (0, 0, 1), (1, 1, 0), (2, 2, 0))
    nl_ok = True
    yes_cnt = 0
    no_cnt = 0
    gap8_replies = []
    gap8_targets = []
    for idx_t in gap8_idx:
        f_t = tbls3[idx_t]
        orc = TrackedMLEOracle(f_t, 3, 3)
        r1, r2, r3, r4 = (orc.query(z) for z in nl_q4)
        p1 = (1 - (r1 + r2) * (r1 + r2)) % 3
        p2 = (1 - (r1 - r3) * (r1 - r3)) % 3
        p3 = (1 - r4 * r4) % 3
        pred = (p1 * p2 * p3) % 3
        want = w3_gap8_t[idx_t]
        gap8_replies.append((r1, r2, r3, r4))
        gap8_targets.append(want)
        if len(orc.queries) != 4 or pred != want:
            nl_ok = False
            break
        if want == 1:
            yes_cnt += 1
        else:
            no_cnt += 1

    # Verify exact reduced monomial expansion of P over F_3[r1,r2,r3,r4]/(r_i^3 - r_i): coeff of r2^2 r3^2 r4^2 is -1 === 2 (mod 3)
    def _poly_mul_mod3_reduced(p_a, p_b):
        res = {}
        for ea, ca in p_a.items():
            for eb, cb in p_b.items():
                e_new = []
                for idx_c in range(4):
                    s_e = ea[idx_c] + eb[idx_c]
                    while s_e >= 3:
                        s_e -= 2
                    e_new.append(s_e)
                t_e = tuple(e_new)
                res[t_e] = (res.get(t_e, 0) + ca * cb) % 3
        return {k: v for k, v in res.items() if v != 0}

    fac1 = {(0, 0, 0, 0): 1, (2, 0, 0, 0): 2, (1, 1, 0, 0): 1, (0, 2, 0, 0): 2}
    fac2 = {(0, 0, 0, 0): 1, (2, 0, 0, 0): 2, (1, 0, 1, 0): 2, (0, 0, 2, 0): 2}
    fac3 = {(0, 0, 0, 0): 1, (0, 0, 0, 2): 2}
    p_expanded = _poly_mul_mod3_reduced(_poly_mul_mod3_reduced(fac1, fac2), fac3)
    p_total_deg = max(sum(e) for e in p_expanded)
    p_coeff_r22r32r42 = p_expanded.get((0, 2, 2, 2), 0)

    def _f3_rank_cols(col_vecs):
        if not col_vecs:
            return 0
        n_rows = len(col_vecs[0])
        rows = [[col[r] % 3 for col in col_vecs] for r in range(n_rows)]
        n_cols = len(col_vecs)
        rank = 0
        for c in range(n_cols):
            piv = None
            for r in range(rank, n_rows):
                if rows[r][c] != 0:
                    piv = r
                    break
            if piv is None:
                continue
            rows[rank], rows[piv] = rows[piv], rows[rank]
            inv_p = 1 if rows[rank][c] == 1 else 2
            for j in range(c, n_cols):
                rows[rank][j] = (rows[rank][j] * inv_p) % 3
            for r in range(n_rows):
                if r != rank and rows[r][c] != 0:
                    fac = rows[r][c]
                    for j in range(c, n_cols):
                        rows[r][j] = (rows[r][j] - fac * rows[rank][j]) % 3
            rank += 1
            if rank == n_rows:
                break
        return rank

    deg_ranks_f3 = {}
    for max_deg_check in (2, 3, 4):
        monoms = [
            e for e in itertools.product((0, 1, 2), repeat=4)
            if sum(e) <= max_deg_check
        ]
        cols_m = []
        for e in monoms:
            col_e = []
            for rep in gap8_replies:
                val = 1
                for idx_c in range(4):
                    if e[idx_c] == 1:
                        val = (val * rep[idx_c]) % 3
                    elif e[idx_c] == 2:
                        val = (val * rep[idx_c] * rep[idx_c]) % 3
                col_e.append(val)
            cols_m.append(col_e)
        r_base = _f3_rank_cols(cols_m)
        r_aug = _f3_rank_cols(cols_m + [gap8_targets])
        deg_ranks_f3[max_deg_check] = (r_base, r_aug)

    # Alternative 4-query linear statistic L(f) = f(010) + f(001) + f(100) + 2*f~(222) === W_f(111) + 2*f(111) (mod 3),
    # whose zero test 1 - L(f)^2 (mod 3) is genuinely a degree-2 indicator on all 72/72 promise tables
    lin_q4 = ((0, 1, 0), (0, 0, 1), (1, 0, 0), (2, 2, 2))
    lin_ok = True
    for idx_t in gap8_idx:
        f_t = tbls3[idx_t]
        orc_l = TrackedMLEOracle(f_t, 3, 3)
        l1, l2, l3, l4 = (orc_l.query(z) for z in lin_q4)
        lin_stat = (l1 + l2 + l3 + 2 * l4) % 3
        want_lin = (w3_int[idx_t] + 2 * f_t[7]) % 3
        pred_lin_deg2 = (1 - lin_stat * lin_stat) % 3
        if len(orc_l.queries) != 4 or lin_stat != want_lin or pred_lin_deg2 != w3_gap8_t[idx_t]:
            lin_ok = False
            break

    f_chi3_fq = tuple(v % 3 for v in chi3_pm)
    # Boolean sign-table collision outside the integer Gap-1 promise (flips x=111 from -1 to +1, W_int = 6 === 0 mod 3)
    f_bool_outside_promise = tuple((f_chi3_fq[x] + (2 if x == 7 else 0)) % 3 for x in range(8))
    # Genuinely non-Boolean field-valued control in F_3^8 \ {+-1}^8: zero out untouched entries 011 (idx 3) and 111 (idx 7)
    f_nonbool_zero_w = tuple(0 if x in (3, 7) else f_chi3_fq[x] for x in range(8))
    sigs_chi = tuple(eval_mle_mod_q(f_chi3_fq, z, 3) for z in nl_q4)
    sigs_bool_col = tuple(eval_mle_mod_q(f_bool_outside_promise, z, 3) for z in nl_q4)
    sigs_nonbool_col = tuple(eval_mle_mod_q(f_nonbool_zero_w, z, 3) for z in nl_q4)
    w_bool_col_int = sum((1 if v == 1 else -1) * chi3_pm[x] for x, v in enumerate(f_bool_outside_promise))
    w_nonbool_mod3 = sum(f_nonbool_zero_w[x] * chi3_pm[x] for x in range(8)) % 3
    record_inner_witness(72 * 4 + 72 * 4)
    check(
        gap8_depth3_imp
        and nl_ok
        and p_total_deg == 6
        and p_coeff_r22r32r42 == 2
        and deg_ranks_f3 == {2: (12, 13), 3: (19, 20), 4: (23, 23)}
        and lin_ok
        and yes_cnt == 2
        and no_cnt == 70
        and sigs_chi == (1, 2, 1, 0)
        and sigs_bool_col == sigs_chi
        and set(f_bool_outside_promise) == {1, 2} and w_bool_col_int == 6 and (w_bool_col_int % 3) == 0
        and sigs_nonbool_col == sigs_chi
        and (0 in f_nonbool_zero_w) and w_nonbool_mod3 == 0,
        "thm7_gap1_4q_deg6_conjunction_and_deg2_linear_L_72_72_vs_boolean_and_nonboolean_collisions",
    )

    records.append(
        f"M10|REC:{r3_seq[:6]},{r5_seq[:6]}|DOM:{new_3_120},{new_5_250},{new_7_400},{new_11_200}|DAV:{dav_summary}|NL4:DEG6_L2"
    )
    return {
        "pigeonhole_R3_0_to_10": r3_seq,
        "pigeonhole_R5_0_to_10": r5_seq,
        "piecewise_low_n_5_1_5_2_7_4_verified": True,
        "R5_2_exact_verified": r5_2_exact,
        "pigeonhole_exact_benchmarks": {
            "q3_n120": new_3_120,
            "q5_n250": new_5_250,
            "q7_n400": new_7_400,
            "q11_n200": new_11_200,
        },
        "davenport_gadgets_vs_block_product": dav_summary,
        "davenport_n6_q3_25q_beats_27q_64_basis_verified": True,
        "davenport_n7_q5_17q_beats_20q_128_basis_verified": True,
        "n3_q3_exact_adaptive_depth_5_4_targets_verified": True,
        "n3_q3_gap1_4q_deg6_conjunction_and_deg2_linear_L_72_tables_verified": True,
        "n3_q3_gap1_f3_degree_ranks": deg_ranks_f3,
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 11: NON-AFFINE HADAMARD DIFFERENCE-SET (BENT) SPECTRAL FORRELATION
# ===========================================================================

def run_module_11_nonaffine_bent_spectral_forrelation():
    set_section("M11_NONAFFINE_BENT_SPECTRAL_FORRELATION")
    records = []

    pairs4 = tuple((i, j) for i in range(4) for j in range(i + 1, 4))
    bent_list = []
    for qm in range(64):
        for lm in range(16):
            f_vals = []
            for x in range(16):
                b0, b1, b2, b3 = (x & 1), ((x >> 1) & 1), ((x >> 2) & 1), ((x >> 3) & 1)
                bits = (b0, b1, b2, b3)
                d2 = 0
                for idx, (i, j) in enumerate(pairs4):
                    if (qm >> idx) & 1:
                        d2 ^= (bits[i] & bits[j])
                d1 = 0
                for k in range(4):
                    if (lm >> k) & 1:
                        d1 ^= bits[k]
                f_vals.append(1 if (d2 ^ d1) == 0 else -1)
            W = walsh_hadamard_int(f_vals)
            if W[0] == 4 and all((w == 4 or w == -4) for w in W):
                dual = tuple(w // 4 for w in W)
                S_f = tuple(1 if v == -1 else 0 for v in f_vals)
                S_d = tuple(1 if v == -1 else 0 for v in dual)
                bent_list.append((tuple(f_vals), dual, S_f, S_d))

    M = len(bent_list)
    sf_set = {S_f for _, _, S_f, _ in bent_list}
    dual_closed = all(S_d in sf_set for _, _, _, S_d in bent_list)
    check(M == 280 and dual_closed, "thm21_280_n4_bent_supports_closed_under_duality")

    diffset_ok = True
    joint_2pt_const_ok = True
    antisym_prob_ok = True
    for _, _, S_f, _ in bent_list:
        if sum(S_f) != 6:
            diffset_ok = False
        for d in range(1, 16):
            c00 = 0
            c01 = 0
            c10 = 0
            c11 = 0
            for a in range(16):
                v0 = S_f[a]
                vd = S_f[a ^ d]
                if v0 == 0 and vd == 0:
                    c00 += 1
                elif v0 == 0 and vd == 1:
                    c01 += 1
                elif v0 == 1 and vd == 0:
                    c10 += 1
                else:
                    c11 += 1
            if c11 != 2:
                diffset_ok = False
            if (c00, c01, c10, c11) != (6, 4, 4, 2):
                joint_2pt_const_ok = False
            if Fraction(c01 + c10, 32) != Fraction(1, 4):
                antisym_prob_ok = False
    record_inner_witness(M * 15)
    check(
        diffset_ok and joint_2pt_const_ok and antisym_prob_ok,
        "thm21_all_280_hadamard_16_6_2_diffsets_exact_0_gap_all_15_coherent_2q_directions",
    )

    W_supports = [walsh_hadamard_int(S_f) for _, _, S_f, _ in bent_list]
    xs_supports = [tuple(x for x in range(16) if S_f[x] == 1) for _, _, S_f, _ in bent_list]
    sf_to_idx = {S_f: i for i, (_, _, S_f, _) in enumerate(bent_list)}
    dual_idx = [sf_to_idx[S_d] for _, _, _, S_d in bent_list]

    def _spec_8k_mat(i_a, i_b):
        xs = xs_supports[i_a]
        wb = W_supports[i_b]
        return [[wb[xi ^ xj] // 2 for xj in xs] for xi in xs]

    p_yes_want = poly_mul_int((1, -8), poly_mul_int(poly_mul_int((1, -2), (1, -2)), poly_mul_int(poly_mul_int((1, -2), (1, -2)), (1, -2))))
    p_no150_want = poly_mul_int((1, 0), poly_mul_int(poly_mul_int((1, -6), (1, -6)), poly_mul_int(poly_mul_int((1, -2), (1, -2)), (1, -2))))
    p_no120_want = poly_mul_int((1, -6, 4), poly_mul_int((1, -6, 4), (1, -6, 4)))

    yes_cp_ok = True
    yes_witness_ok = True
    for i in range(M):
        j = dual_idx[i]
        m8 = _spec_8k_mat(i, j)
        if char_poly_faddeev_int(m8) != p_yes_want:
            yes_cp_ok = False
            break
        v_sig = [1] + [m8[0][k] for k in range(1, 6)]
        psi_16 = [0] * 16
        for k, xk in enumerate(xs_supports[i]):
            psi_16[xk] = v_sig[k]
        h_psi = walsh_hadamard_int(psi_16)
        S_B = bent_list[j][2]
        if any(h_psi[y] != 0 for y in range(16) if S_B[y] == 0):
            yes_witness_ok = False
            break
        if sum(h_psi[y] * h_psi[y] for y in range(16) if S_B[y] == 1) != 96:
            yes_witness_ok = False
            break
    record_inner_witness(M)
    check(yes_cp_ok and yes_witness_ok, "thm21_all_280_yes_pairs_exact_lam_max_1_and_100pct_hadamard_witness")

    # Classify all 280 pairs in row 0 on the 6-dim support compression 8K|_{im Pi_{S_A}}
    # (ambient 16x16 operator 8K multiplies each degree-6 char poly by lam^{10}).
    no_class_counts = {"yes_like_1": 0, "no_3_4": 0, "no_quad_3_plus_sqrt5_over_8": 0}
    sample_no150_m8 = None
    sample_no120_m8 = None
    for j in range(M):
        m8 = _spec_8k_mat(0, j)
        cp = char_poly_faddeev_int(m8)
        if cp == p_yes_want:
            no_class_counts["yes_like_1"] += 1
        elif cp == p_no150_want:
            no_class_counts["no_3_4"] += 1
            if sample_no150_m8 is None:
                sample_no150_m8 = m8
        elif cp == p_no120_want:
            no_class_counts["no_quad_3_plus_sqrt5_over_8"] += 1
            if sample_no120_m8 is None:
                sample_no120_m8 = m8
        else:
            raise RuntimeError("Unexpected NO bent characteristic polynomial")
    psd_150, _ = ldl_check_psd_or_spd(
        [[Fraction(6 - sample_no150_m8[a][b], 1) if a == b else Fraction(-sample_no150_m8[a][b], 1) for b in range(6)] for a in range(6)],
        strict_spd=False,
    )
    spd_120, _ = ldl_check_psd_or_spd(
        [[Fraction(6 - sample_no120_m8[a][b], 1) if a == b else Fraction(-sample_no120_m8[a][b], 1) for b in range(6)] for a in range(6)],
        strict_spd=True,
    )

    # GL(4, F_2) transitivity + contragredient Hadamard intertwining across all 78,400 pairs
    elem_pairs_12 = tuple((i, j) for i in range(4) for j in range(4) if i != j)
    intertwine_ok = True
    for i_t, j_t in elem_pairs_12:
        for x_t in range(16):
            ex = x_t ^ (((x_t >> j_t) & 1) << i_t)
            for y_t in range(16):
                ey = y_t ^ (((y_t >> i_t) & 1) << j_t)
                if (popcount(ex & ey) & 1) != (popcount(x_t & y_t) & 1):
                    intertwine_ok = False
                    break
            if not intertwine_ok:
                break
        if not intertwine_ok:
            break
    record_inner_witness(12 * 16 * 16)

    bent_fset_all = {frozenset(xs) for xs in xs_supports}
    stab_ok = True
    for i_t, j_t in elem_pairs_12:
        for S_fs in bent_fset_all:
            img = frozenset((x ^ (((x >> j_t) & 1) << i_t)) for x in S_fs)
            if img not in bent_fset_all:
                stab_ok = False
                break
        if not stab_ok:
            break
    record_inner_witness(12 * M)

    S0_fs = frozenset(xs_supports[0])
    gl_orbit = {S0_fs}
    worklist = [S0_fs]
    while worklist:
        cur_fs = worklist.pop()
        for i_t, j_t in elem_pairs_12:
            nxt_fs = frozenset((x ^ (((x >> j_t) & 1) << i_t)) for x in cur_fs)
            if nxt_fs not in gl_orbit:
                gl_orbit.add(nxt_fs)
                worklist.append(nxt_fs)
    check(
        intertwine_ok and stab_ok and gl_orbit == bent_fset_all and len(gl_orbit) == 280,
        "thm21_gl4_f2_transitivity_and_hadamard_intertwining_certifies_all_78400_char_polys",
    )

    high_pairs = [set() for _ in range(M)]
    for i in range(M):
        xs = xs_supports[i]
        for j in range(M):
            wb = W_supports[j]
            v = (1, wb[xs[0] ^ xs[1]] // 2, wb[xs[0] ^ xs[2]] // 2, wb[xs[0] ^ xs[3]] // 2, wb[xs[0] ^ xs[4]] // 2, wb[xs[0] ^ xs[5]] // 2)
            ok_r1 = True
            for a in range(1, 6):
                va = v[a]
                xa = xs[a]
                for b in range(a + 1, 6):
                    if (wb[xa ^ xs[b]] // 2) != va * v[b]:
                        ok_r1 = False
                        break
                if not ok_r1:
                    break
            if ok_r1:
                high_pairs[i].add(j)
    record_inner_witness(M * M)
    all_high_10 = all(len(hp) == 10 and (dual_idx[i] in hp) for i, hp in enumerate(high_pairs))
    check(
        no_class_counts == {"yes_like_1": 10, "no_3_4": 150, "no_quad_3_plus_sqrt5_over_8": 120}
        and psd_150 and spd_120 and all_high_10,
        "thm21_strict_spectral_gap_1_vs_3_4_and_exact_1_28_overlap_all_78400_pairs",
    )

    expected_probes = (
        (3, (0, 0, 0, 0), F0, F0, "bool_pt"),
        (3, (2, 0, 0, 0), F0, F0, "nonbool_supp2"),
        (3, (2, 2, 0, 0), Fraction(27, 784), Fraction(1, 28), "nonbool_supp4_2plane"),
        (3, (2, 2, 2, 0), F0, F0, "nonbool_supp8"),
        (3, (2, 2, 2, 2), F0, F0, "nonbool_supp16_sym"),
        (5, (0, 0, 0, 0), F0, F0, "bool_pt"),
        (5, (2, 2, 0, 0), Fraction(243, 12544), Fraction(9, 448), "nonbool_supp4_2plane"),
        (5, (2, 2, 2, 2), Fraction(9243, 50176), Fraction(1027, 5376), "nonbool_supp16_sym"),
        (7, (2, 2, 2, 2), Fraction(5433, 50176), Fraction(1811, 16128), "nonbool_supp16_sym"),
    )
    tvd_report = {}
    for q_p, z_p, want_indep, want_strict, p_lbl in expected_probes:
        L_p = ml_tensor_vec(z_p, q_p)
        hA = []
        for _, _, S_f, _ in bent_list:
            cnt = [0] * q_p
            for sh in range(16):
                cnt[sum(L_p[x] * S_f[x ^ sh] for x in range(16)) % q_p] += 1
            hA.append(tuple(cnt))
        totA = [sum(h[r] for h in hA) for r in range(q_p)]
        indep_num = 0
        strict_num = 0
        for rA in range(q_p):
            for rB in range(q_p):
                yes_sum = sum(hA[i][rA] * hA[dual_idx[i]][rB] for i in range(M))
                indep_num += abs(M * yes_sum - totA[rA] * totA[rB])
                n_strict = 0
                for i in range(M):
                    excl = sum(hA[j][rB] for j in high_pairs[i])
                    n_strict += hA[i][rA] * (totA[rB] - excl)
                strict_num += abs(270 * yes_sum - n_strict)
        tvd_indep = Fraction(indep_num, 2 * M * M * 256)
        tvd_strict = Fraction(strict_num, 2 * M * 270 * 256)
        record_inner_witness(M * 16)
        check(
            tvd_indep == want_indep and tvd_strict == want_strict,
            f"thm21_bent_tvd_q{q_p}_{p_lbl}_indep_{want_indep.numerator}_{want_indep.denominator}",
        )
        tvd_report[f"q{q_p}_{z_p}"] = (str(tvd_indep), str(tvd_strict))

    L_2200 = ml_tensor_vec((2, 2, 0, 0), 3)
    iso_hists = {True: set(), False: set()}
    joint_iso = {(True, True): 0, (True, False): 0, (False, True): 0, (False, False): 0}
    for f_vals, dual, S_f, _ in bent_list:
        iso_a = (f_vals[0] * f_vals[4] * f_vals[8] * f_vals[12] == 1)
        iso_b = (dual[0] * dual[4] * dual[8] * dual[12] == 1)
        joint_iso[(iso_a, iso_b)] += 1
        cnt = [0, 0, 0]
        for sh in range(16):
            cnt[sum(L_2200[x] * S_f[x ^ sh] for x in range(16)) % 3] += 1
        iso_hists[iso_a].add(tuple(cnt))
    analytic_tvd = Fraction(1, 2) * 4 * (Fraction(60, 280) - fpow(Fraction(120, 280), 2)) * fpow(Fraction(12, 16), 2)
    check(
        iso_hists[True] == {(4, 0, 12)}
        and iso_hists[False] == {(4, 12, 0)}
        and joint_iso == {(True, True): 60, (True, False): 60, (False, True): 60, (False, False): 100}
        and analytic_tvd == Fraction(27, 784),
        "thm21_exact_isotropic_2plane_mechanism_reproduces_27_784",
    )

    total_cls_counts = (
        M * no_class_counts["yes_like_1"],
        M * no_class_counts["no_3_4"],
        M * no_class_counts["no_quad_3_plus_sqrt5_over_8"],
    )
    indep_overlap_fr = Fraction(no_class_counts["yes_like_1"], M)
    records.append(f"M11|BENT280|CLS:{total_cls_counts}|OVL:{indep_overlap_fr}|Q2PT:0|ISO:60,60,60,100|TVD:{tvd_report}")
    return {
        "n4_bent_hadamard_16_6_2_count": M,
        "yes_vs_strict_no_spectral_gap": ("1", "3/4"),
        "gl4_f2_transitivity_all_78400_char_polys_certified": total_cls_counts,
        "indep_no_yes_overlap": str(indep_overlap_fr),
        "reversible_1_1_quantum_point_gap_all_15_dirs": "0",
        "classical_tvds_indep_vs_strict": tvd_report,
        "isotropic_2plane_joint_counts": {f"{k[0]}_{k[1]}": v for k, v in sorted(joint_iso.items())},
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# MODULE 12: RANDOM-ORDER & UNIVERSAL-PERMUTATION 3-FOLD FORRELATION
# ===========================================================================

def _partial_parseval_bottleneck(f, n, perm):
    """For coordinate ordering perm, return (max whole-prefix nonuniformity statistic A(S)
    over depths j = 1..n-1 where the entire prefix-mass vector (M_S(y))_y is nonconstant,
    and maximizing depth j)."""
    n_len = 1 << n
    f_perm = [0] * n_len
    for u in range(n_len):
        x = 0
        for k in range(n):
            if (u >> k) & 1:
                x |= (1 << perm[k])
        f_perm[u] = f[x]
    best_rv = F0
    best_j = -1
    for j in range(1, n):
        n_pre = 1 << j
        n_suf = 1 << (n - j)
        sum_z = [0] * n_pre
        sum_z2 = [0] * n_pre
        for s in range(n_suf):
            sl = [f_perm[(s << j) | p] for p in range(n_pre)]
            ws = walsh_hadamard_int(sl)
            for y in range(n_pre):
                zv = ws[y] * ws[y]
                sum_z[y] += zv
                sum_z2[y] += zv * zv
        if len(set(sum_z)) > 1:
            tot_m = sum(sum_z)
            avg_rv = F0
            for y in range(n_pre):
                sz = sum_z[y]
                if sz > 0:
                    rv_y = Fraction(n_suf * sum_z2[y], sz * sz) - F1
                    avg_rv = avg_rv + Fraction(sz, tot_m) * rv_y
            if avg_rv > best_rv:
                best_rv = avg_rv
                best_j = j
    return (best_rv, best_j)


def run_module_12_random_and_universal_perm_3fold():
    set_section("M12_RANDOM_AND_UNIVERSAL_PERM_3FOLD")
    records = []

    # Theorem 10 (Part 1): Exponential failure of coordinate-order randomization on block-product MM
    f_mm4 = tuple(
        1 if ((((x >> 0) & 1) & ((x >> 2) & 1)) ^ (((x >> 1) & 1) & (((x >> 2) & 1) ^ 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1))) == 0 else -1
        for x in range(16)
    )
    subset_table = {}
    factor2_count = 0
    branch_and_f2_count = 0
    all_mm4_subsets_const_and_exact = True
    bernoulli_half_support_ok = True
    for mask in range(16):
        pre = [i for i in range(4) if (mask >> i) & 1]
        suf = [i for i in range(4) if not ((mask >> i) & 1)]
        j = len(pre)
        n_pre = 1 << j
        n_suf = 1 << (4 - j)
        sum_z = [0] * n_pre
        sum_z2 = [0] * n_pre
        z_samples_by_y = [[] for _ in range(n_pre)]
        for s in range(n_suf):
            sl = []
            for p in range(n_pre):
                xv = 0
                for idx, bp in enumerate(pre):
                    if (p >> idx) & 1:
                        xv |= (1 << bp)
                for idx, bp in enumerate(suf):
                    if (s >> idx) & 1:
                        xv |= (1 << bp)
                sl.append(f_mm4[xv])
            ws = walsh_hadamard_int(sl)
            for y in range(n_pre):
                zv = ws[y] * ws[y]
                sum_z[y] += zv
                sum_z2[y] += zv * zv
                z_samples_by_y[y].append(zv)
        is_unif = (len(set(sum_z)) == 1)
        r2_vals = {Fraction(n_suf * sum_z2[y], sum_z[y] * sum_z[y]) for y in range(n_pre) if sum_z[y] > 0}
        if len(r2_vals) != 1:
            all_mm4_subsets_const_and_exact = False
            break
        r2 = next(iter(r2_vals))
        u_in_pre = bool((mask >> 2) & 1)
        want_r2 = Fraction(2, 1) if (j == 1 or ((not u_in_pre) and j >= 2)) else F1
        if r2 != want_r2:
            all_mm4_subsets_const_and_exact = False
            break
        if r2 == Fraction(2, 1):
            factor2_count += 1
            if not is_unif:
                branch_and_f2_count += 1
            for y in range(n_pre):
                if sum_z[y] > 0:
                    zs = z_samples_by_y[y]
                    zeros_y = sum(1 for v_z in zs if v_z == 0)
                    pos_vals = {v_z for v_z in zs if v_z > 0}
                    if zeros_y * 2 != n_suf or len(pos_vals) != 1:
                        bernoulli_half_support_ok = False
        subset_table[mask] = (is_unif, r2)

    c_u1 = sum(1 for m_k in range(16) if subset_table[m_k][0] and subset_table[m_k][1] == F1)
    c_u2 = sum(1 for m_k in range(16) if subset_table[m_k][0] and subset_table[m_k][1] == Fraction(2, 1))
    c_n1 = sum(1 for m_k in range(16) if (not subset_table[m_k][0]) and subset_table[m_k][1] == F1)
    c_n2 = sum(1 for m_k in range(16) if (not subset_table[m_k][0]) and subset_table[m_k][1] == Fraction(2, 1))
    nonunif_masks = frozenset(m_k for m_k in range(16) if not subset_table[m_k][0])
    record_inner_witness(16)
    check(
        all_mm4_subsets_const_and_exact
        and bernoulli_half_support_ok
        and (c_u1, c_u2, c_n1, c_n2) == (4, 4, 4, 4)
        and factor2_count == 8
        and branch_and_f2_count == 4
        and nonunif_masks == frozenset((3, 7, 9, 10, 11, 13, 14, 15)),
        "thm10_mm4_complete_16_subset_4_4_4_4_table_and_exact_half_bernoulli_support",
    )

    mm4_zero = 0
    for perm in itertools.permutations(range(4)):
        rv, _ = _partial_parseval_bottleneck(f_mm4, 4, perm)
        if rv == F0:
            mm4_zero += 1
    record_inner_witness(24)
    check(mm4_zero == 12, "thm10_mm4_exact_12_of_24_zero_var_permutations")

    f_mm8 = tuple(
        1 if (
            ((((x >> 0) & 1) & ((x >> 2) & 1)) ^ (((x >> 1) & 1) & (((x >> 2) & 1) ^ 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1)))
            ^ ((((x >> 4) & 1) & ((x >> 6) & 1)) ^ (((x >> 5) & 1) & (((x >> 6) & 1) ^ 1)) ^ (((x >> 6) & 1) & ((x >> 7) & 1)))
        ) == 0 else -1
        for x in range(256)
    )

    def _mm8_product_bottleneck(perm):
        m0 = 0
        m1 = 0
        worst_r2 = F1
        for step in range(7):
            bit = perm[step]
            if bit < 4:
                m0 |= (1 << bit)
            else:
                m1 |= (1 << (bit - 4))
            u0, r0 = subset_table[m0]
            u1, r1 = subset_table[m1]
            if not (u0 and u1):
                pr = r0 * r1
                if pr > worst_r2:
                    worst_r2 = pr
        return worst_r2 - F1

    cross_perms_8 = (
        (0, 1, 2, 3, 4, 5, 6, 7),
        (3, 2, 0, 1, 7, 6, 4, 5),
        (2, 6, 0, 1, 3, 4, 5, 7),
        (0, 4, 1, 5, 2, 6, 3, 7),
        (0, 1, 3, 2, 6, 4, 5, 7),
    )
    cross_ok = True
    for cp in cross_perms_8:
        direct_rv, _ = _partial_parseval_bottleneck(f_mm8, 8, cp)
        prod_rv = _mm8_product_bottleneck(cp)
        if direct_rv != prod_rv:
            cross_ok = False
    check(cross_ok, "thm10_mm8_block_factorization_matches_direct_walsh_5_perms")

    mm8_dist = {}
    for perm in itertools.permutations(range(8)):
        rv = _mm8_product_bottleneck(perm)
        mm8_dist[rv] = mm8_dist.get(rv, 0) + 1
    record_inner_witness(40320)
    check(
        mm8_dist == {F0: 5184, F1: 16704, Fraction(3, 1): 18432}
        and Fraction(mm8_dist[F0], 40320) == Fraction(9, 70)
        and Fraction(9, 70) < Fraction(1, 4),
        "thm10_mm8_exact_all_40320_perms_zero_var_fraction_9_70",
    )

    def _rand_perm_exact_tail(r_val):
        term1 = fpow(FHALF, r_val)
        bin_sum = sum(binom_int(r_val, k) for k in range((r_val >> 2) + 1))
        term2 = Fraction(bin_sum, 1 << r_val)
        return Fraction(4 * r_val + 1, 1) * (term1 + term2)

    def _rand_perm_weaker_34_tail(r_val):
        term1 = fpow(Fraction(3, 4), r_val)
        bin_sum = sum(binom_int(r_val, k) for k in range((r_val >> 2) + 1))
        term2 = Fraction(bin_sum, 1 << r_val)
        return Fraction(4 * r_val + 1, 1) * (term1 + term2)

    w_r4_masks = (3, 5, 5, 5)
    w_r4_card = sum(popcount(m_w) for m_w in w_r4_masks)
    w_r4_nonunif = any(not subset_table[m_w][0] for m_w in w_r4_masks)
    w_r4_K = sum(1 for m_w in w_r4_masks if subset_table[m_w][1] == Fraction(2, 1))
    w_r4_relvar = int_pow(2, w_r4_K) - 1

    tail_r32 = _rand_perm_exact_tail(32)
    tail_r64 = _rand_perm_exact_tail(64)
    tail_r128 = _rand_perm_exact_tail(128)
    check(
        tail_r32 < _rand_perm_weaker_34_tail(32)
        and tail_r32 < Fraction(1, 2)
        and tail_r64 < Fraction(1, 100)
        and tail_r128 < Fraction(1, 250000)
        and w_r4_card == 8
        and w_r4_nonunif
        and w_r4_K == 1
        and w_r4_relvar == 1,
        "thm10_random_perm_mm_sharper_half_r_tail_and_r4_boundary_witness_3_5_5_5",
    )

    # Theorem 10 (Part 2): Finite single-function universal-permutation obstructions (0/n! easy orders)
    sym_specs = (
        (4, 0b10, F1, Fraction(5, 2), Fraction(1, 4)),
        (6, 0b101, Fraction(15, 13), Fraction(287, 32), Fraction(1, 4)),
        (8, 0b11010, Fraction(331, 265), Fraction(1583, 512), Fraction(25, 1024)),
    )
    sym_out = {}
    for n_s, m_s, want_rv, want_ey3, want_mfh2 in sym_specs:
        n_len_s = 1 << n_s
        f_s = tuple(1 if ((m_s >> popcount(x)) & 1) == 0 else -1 for x in range(n_len_s))
        w_s = walsh_hadamard_int(f_s)
        ey3 = Fraction(sum(int_pow(w, 4) for w in w_s), int_pow(n_len_s, 3))
        mfh2 = Fraction(max(w * w for w in w_s), n_len_s * n_len_s)
        rv_id, _ = _partial_parseval_bottleneck(f_s, n_s, tuple(range(n_s)))
        perm_check_ok = True
        test_ps = list(itertools.permutations(range(4))) if n_s == 4 else [
            tuple(reversed(range(n_s))),
            tuple((i + 1) % n_s for i in range(n_s)),
        ]
        for tp in test_ps:
            rv_t, _ = _partial_parseval_bottleneck(f_s, n_s, tp)
            if rv_t != rv_id:
                perm_check_ok = False
        check(
            rv_id == want_rv and ey3 == want_ey3 and mfh2 == want_mfh2 and perm_check_ok,
            f"thm10_Sn_invariant_single_fn_n{n_s}_universal_rv_{want_rv.numerator}_{want_rv.denominator}",
        )
        sym_out[f"n{n_s}"] = (str(rv_id), str(ey3), str(mfh2))

    f_4role_6 = []
    for x in range(64):
        s = x & 3
        b = ((x >> 2) & 1, (x >> 3) & 1, (x >> 4) & 1, (x >> 5) & 1)
        u = b[s]
        x1 = b[(s + 1) & 3]
        x2 = b[(s + 2) & 3]
        v = b[(s + 3) & 3]
        val = (x1 & u) ^ (x2 & (u ^ 1)) ^ (v & u)
        f_4role_6.append(1 if val == 0 else -1)
    f_4role_6 = tuple(f_4role_6)
    w_4r6 = walsh_hadamard_int(f_4role_6)
    ey3_4r6 = Fraction(sum(int_pow(w, 4) for w in w_4r6), int_pow(64, 3))
    mfh2_4r6 = Fraction(max(w * w for w in w_4r6), 4096)
    min_rv_4r6 = None
    max_rv_4r6 = FM1
    zero_4r6 = 0
    for perm in itertools.permutations(range(6)):
        rv, _ = _partial_parseval_bottleneck(f_4role_6, 6, perm)
        if rv == F0:
            zero_4r6 += 1
        if min_rv_4r6 is None or rv < min_rv_4r6:
            min_rv_4r6 = rv
        if rv > max_rv_4r6:
            max_rv_4r6 = rv
    record_inner_witness(720)
    check(
        ey3_4r6 == Fraction(17, 2)
        and mfh2_4r6 == Fraction(1, 4)
        and zero_4r6 == 0
        and min_rv_4r6 == F1
        and max_rv_4r6 == Fraction(8, 5),
        "thm10_4role_mm_n6_all_720_perms_zero_easy_min_rv_1_max_8_5",
    )

    f_4role_10 = []
    for x in range(1024):
        s = x & 3
        blks = ((x >> 2) & 3, (x >> 4) & 3, (x >> 6) & 3, (x >> 8) & 3)
        u = blks[s]
        x1 = blks[(s + 1) & 3]
        x2 = blks[(s + 2) & 3]
        v = blks[(s + 3) & 3]
        tau_u = (((u << 1) | (u >> 1)) & 3) ^ 3
        c_u = u ^ (u >> 1)
        ip = (popcount(x1 & u) + popcount(x2 & tau_u) + popcount(v & c_u)) & 1
        f_4role_10.append(1 if ip == 0 else -1)
    f_4role_10 = tuple(f_4role_10)
    w_4r10 = walsh_hadamard_int(f_4role_10)
    ey3_4r10 = Fraction(sum(int_pow(w, 4) for w in w_4r10), int_pow(1024, 3))
    mfh2_4r10 = Fraction(max(w * w for w in w_4r10), 1024 * 1024)
    adv_perms_10 = (
        ("id_s_first", (0, 1, 2, 3, 4, 5, 6, 7, 8, 9), Fraction(66, 35)),
        ("s_last", (2, 3, 4, 5, 6, 7, 8, 9, 0, 1), Fraction(4, 1)),
        ("interleaved_s_first", (0, 1, 2, 4, 6, 8, 3, 5, 7, 9), Fraction(43459, 26880)),
        ("interleaved_s_last", (2, 4, 6, 8, 3, 5, 7, 9, 0, 1), Fraction(499, 160)),
        ("s_middle", (2, 3, 4, 5, 0, 1, 6, 7, 8, 9), Fraction(4, 1)),
        ("alt_blocks", (2, 4, 0, 3, 5, 6, 8, 1, 7, 9), Fraction(1353, 448)),
    )
    adv10_ok = True
    adv10_map = {}
    for pname, perm, want_rv in adv_perms_10:
        rv, _ = _partial_parseval_bottleneck(f_4role_10, 10, perm)
        if rv != want_rv or rv <= Fraction(8, 5):
            adv10_ok = False
        adv10_map[pname] = str(rv)
    # Explicit negative control: alternate maps (componentwise complement tau(u) = u ^ 3, identity c(u) = u) give E[Y_3^2] = 19 != 23/2
    f_4role_10_alt = []
    for x in range(1024):
        s = x & 3
        blks = ((x >> 2) & 3, (x >> 4) & 3, (x >> 6) & 3, (x >> 8) & 3)
        u = blks[s]
        x1 = blks[(s + 1) & 3]
        x2 = blks[(s + 2) & 3]
        v = blks[(s + 3) & 3]
        tau_alt = u ^ 3
        c_alt = u
        ip_alt = (popcount(x1 & u) + popcount(x2 & tau_alt) + popcount(v & c_alt)) & 1
        f_4role_10_alt.append(1 if ip_alt == 0 else -1)
    w_4r10_alt = walsh_hadamard_int(tuple(f_4role_10_alt))
    ey3_4r10_alt = Fraction(sum(int_pow(w, 4) for w in w_4r10_alt), int_pow(1024, 3))
    record_inner_witness(1024)
    check(
        ey3_4r10 == Fraction(23, 2)
        and ey3_4r10_alt == Fraction(19, 1)
        and ey3_4r10_alt != ey3_4r10
        and mfh2_4r10 == Fraction(1, 16)
        and adv10_ok,
        "thm10_4role_mm_n10_6_adversarial_perms_and_alt_map_ey3_19_neg_control",
        category="structural_probe",
    )

    # Exact subset-DP over all 1,022 proper nonempty subsets covering ALL 10! = 3,628,800 permutations
    mask_rv_10 = [F0] * 1024
    for mask in range(1, 1023):
        pre = [i for i in range(10) if (mask >> i) & 1]
        suf = [i for i in range(10) if not ((mask >> i) & 1)]
        j = len(pre)
        n_pre = 1 << j
        n_suf = 1 << (10 - j)
        p_map = [0] * n_pre
        for idx, bp in enumerate(pre):
            step = 1 << idx
            val = 1 << bp
            for k in range(step):
                p_map[k + step] = p_map[k] | val
        s_map = [0] * n_suf
        for idx, bp in enumerate(suf):
            step = 1 << idx
            val = 1 << bp
            for k in range(step):
                s_map[k + step] = s_map[k] | val
        sum_z = [0] * n_pre
        sum_z2 = [0] * n_pre
        for sv in s_map:
            sl = [f_4role_10[sv | pv] for pv in p_map]
            h = 1
            while h < n_pre:
                st = h << 1
                for i in range(0, n_pre, st):
                    for k in range(i, i + h):
                        a_v = sl[k]
                        b_v = sl[k + h]
                        sl[k] = a_v + b_v
                        sl[k + h] = a_v - b_v
                h = st
            for y in range(n_pre):
                zv = sl[y] * sl[y]
                sum_z[y] += zv
                sum_z2[y] += zv * zv
        z0 = sum_z[0]
        if any(zv != z0 for zv in sum_z):
            tot_m = sum(sum_z)
            avg_rv = F0
            for y in range(n_pre):
                sz = sum_z[y]
                if sz > 0:
                    avg_rv = avg_rv + Fraction(sz, tot_m) * (Fraction(n_suf * sum_z2[y], sz * sz) - F1)
            mask_rv_10[mask] = avg_rv
    dp_min_10 = [None] * 1024
    dp_max_10 = [None] * 1024
    dp_zero_10 = [0] * 1024
    dp_cnt_10 = [0] * 1024
    dp_min_10[0] = F0
    dp_max_10[0] = F0
    dp_zero_10[0] = 1
    dp_cnt_10[0] = 1
    for mask in range(1, 1024):
        cur_rv = mask_rv_10[mask] if mask != 1023 else F0
        mn = None
        mx = None
        zc = 0
        pc = 0
        m_rem = mask
        while m_rem:
            lsb = m_rem & -m_rem
            prev = mask ^ lsb
            c_min = dp_min_10[prev] if dp_min_10[prev] >= cur_rv else cur_rv
            c_max = dp_max_10[prev] if dp_max_10[prev] >= cur_rv else cur_rv
            if mn is None or c_min < mn:
                mn = c_min
            if mx is None or c_max > mx:
                mx = c_max
            if cur_rv == F0:
                zc += dp_zero_10[prev]
            pc += dp_cnt_10[prev]
            m_rem ^= lsb
        dp_min_10[mask] = mn
        dp_max_10[mask] = mx
        dp_zero_10[mask] = zc
        dp_cnt_10[mask] = pc
    record_inner_witness(1022)
    check(
        dp_cnt_10[1023] == 3628800
        and dp_zero_10[1023] == 0
        and dp_min_10[1023] == Fraction(31, 21)
        and dp_max_10[1023] == Fraction(5, 1),
        "thm10_4role_mm_n10_exhaustive_all_10_fact_perms_subset_dp",
    )

    f_cyc3 = tuple(
        1 if (sum(((x >> i) & 1) & ((x >> ((i + 1) % 6)) & 1) & ((x >> ((i + 2) % 6)) & 1) for i in range(6)) & 1) == 0 else -1
        for x in range(64)
    )
    min_cyc = None
    max_cyc = FM1
    zero_cyc = 0
    for perm in itertools.permutations(range(6)):
        rv, _ = _partial_parseval_bottleneck(f_cyc3, 6, perm)
        if rv == F0:
            zero_cyc += 1
        if min_cyc is None or rv < min_cyc:
            min_cyc = rv
        if rv > max_cyc:
            max_cyc = rv
    record_inner_witness(720)
    check(
        zero_cyc == 0 and min_cyc == Fraction(9, 7) and max_cyc == Fraction(3, 1),
        "thm10_cyclic_cubic_n6_all_720_perms_zero_easy_min_9_7_max_3",
        category="structural_probe",
    )

    records.append(f"M12|MM8:9/70|SYM:{sym_out}|4R6:0/720,1,8/5|4R10:DP_0_31/21_5,{adv10_map}|CYC6:0/720,9/7,3")
    return {
        "mm4_zero_var_perm_frac": "12/24",
        "mm8_zero_var_perm_frac_all_40320": "9/70",
        "Sn_invariant_single_fns_n4_n6_n8": sym_out,
        "four_role_mm_n6_all_720_perms_zero_min_max": (zero_4r6, str(min_rv_4r6), str(max_rv_4r6)),
        "four_role_mm_n10_all_10_fact_perms_zero_min_max": (dp_zero_10[1023], str(dp_min_10[1023]), str(dp_max_10[1023])),
        "four_role_mm_n10_6_adv_perms": adv10_map,
        "cyclic_cubic_n6_all_720_perms_zero_min_max": (zero_cyc, str(min_cyc), str(max_cyc)),
        "digest": sha256("|".join(records).encode("utf-8")).hexdigest()[:16],
    }


# ===========================================================================
# Main Entrypoint
# ===========================================================================

def main():
    t0 = monotonic_ns()
    r0 = run_module_0_self_audit()
    r1 = run_module_1_mobius_walsh_sumcheck()
    r2 = run_module_2_prover_wall_bpp_collapse_avgmax()
    r3 = run_module_3_small_field_crt_and_rs_bound()
    r4 = run_module_4_three_and_four_fold_forrelation()
    r5 = run_module_5_bosonic_tensor_fock()
    r6 = run_module_6_spectral_forrelation_sumcheck_and_inversion()
    r7 = run_module_7_audited_ensembles_and_qcma_conditioning()
    r8 = run_module_8_interactive_proof_collapse_and_lattice()
    r9 = run_module_9_harmonic_mean_and_boolean_tensor_fock()
    r10 = run_module_10_sublinear_prime_pigeonhole_and_nonlinear()
    r11 = run_module_11_nonaffine_bent_spectral_forrelation()
    r12 = run_module_12_random_and_universal_perm_3fold()
    elapsed_ns = monotonic_ns() - t0

    canonical_payload = (
        f"SRC={r0['source_sha256']}|M1={r1}|M2={r2}|M3={r3}|M4={r4}"
        f"|M5={r5}|M6={r6}|M7={r7}|M8={r8}|M9={r9}|M10={r10}|M11={r11}|M12={r12}"
        f"|CHECKS={_CHECK_COUNT}|SECTIONS={sorted(_SECTION_COUNTS.items())}"
        f"|CATS={sorted(_CATEGORY_COUNTS.items())}|INNER={_INNER_WITNESS_EVALS}"
    )
    payload_digest = sha256(canonical_payload.encode("utf-8")).hexdigest()

    print("=== EXACT ZERO-FLOAT VERIFIER: FORRELATION ALGEBRIZATION & BOSONIC TENSOR-FOCK COMPRESSION (v2.0.0) ===")
    print(f"python_version               : {sys.version.split()[0]}")
    print(f"source_sha256                : {r0['source_sha256']}")
    print(f"formal_coverage              : {PREPRINT_METADATA['formal_coverage']}")
    print(f"ordinary_bpp_vs_bqp          : {PREPRINT_METADATA['ordinary_bpp_vs_bqp']}")
    print(f"uncond_bqp_in_dip            : {PREPRINT_METADATA['unconditional_bqp_in_dip']}")
    print(f"linear_prime_window          : {PREPRINT_METADATA['linear_prime_residual_window']}")
    print(f"direct_2fold_fixed_prime     : {PREPRINT_METADATA['direct_2fold_forrelation_fixed_prime_adaptive_mle']}")
    print(f"direct_3fold_large_field     : {PREPRINT_METADATA['direct_3fold_forrelation_large_field_adaptive_mle']}")
    print(f"algebrizing_qma_vs_qcma      : {PREPRINT_METADATA['algebrizing_qma_vs_qcma_status']}")
    print(f"m0_diag_counts               : ast={r0['ast_nodes_diag']}, bc_objs={r0['bc_code_objs_diag']}, bc_instrs={r0['bc_instrs_diag']}")
    print(f"m1_mobius_sumcheck           : {r1}")
    print(f"m2_large_field_bpp_prover    : {r2}")
    print(f"m3_small_field_crt_rs_lb     : {r3}")
    print(f"m4_three_four_fold_forrel    : {r4}")
    print(f"m5_bosonic_tensor_fock       : {r5}")
    print(f"m6_spectral_sumcheck_inv     : {r6}")
    print(f"m7_audited_ensembles_qcma    : {r7}")
    print(f"m8_ip_collapse_and_lattice   : {r8}")
    print(f"m9_harmonic_bool_fock        : {r9}")
    print(f"m10_sublinear_pigeonhole_nl  : {r10}")
    print(f"m11_nonaffine_bent_spectral  : {r11}")
    print(f"m12_random_univ_perm_3fold   : {r12}")
    print(f"section_checks               : {sorted(_SECTION_COUNTS.items())}")
    print(f"category_checks              : {sorted(_CATEGORY_COUNTS.items())}")
    print(f"inner_witness_evals          : {_INNER_WITNESS_EVALS}")
    print(f"total_checks_passed          : {_CHECK_COUNT}")
    print(f"canonical_digest             : {payload_digest}")
    print(f"elapsed                      : {fmt_ms(elapsed_ns)}")
    print("STATUS                       : PASS")


if __name__ == "__main__":
    main()
