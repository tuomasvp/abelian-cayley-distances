# Distances in Random Abelian Cayley Graphs

**One Entropy Minimum for Typical Distance and Diameter**

**Author:** Tuomas Peronvuo (Independent Researcher)

This repository contains the publication-ready LaTeX manuscript, compiled PDF, audited Markdown proof draft, and byte-reproducible exact-arithmetic verification archive for our unconditional resolution of **Conjecture 1 (typical distance)** and the **accompanying diameter concentration question** in Section 8 of Hermon and Olesker-Taylor (*Annals of Applied Probability* **33** (2023), no. 5, 3520--3562).

---

## Main Results

Let $G$ be a finite abelian group of order $n$ with minimal generating set size $d(G)$, and let $Z_1, \dots, Z_k$ be independent uniform generators of the random Cayley graph $G_k$. Define $A_q = |G/qG|$ ($q \ge 1$), $A_0 = n$, $B = n^{1/k}$, $s = k - d(G)$, and let $\mathcal{A} = \mathbb{Z}_{\ge 0}$ (directed) or $\mathcal{A} = \mathbb{Z}$ (undirected). Define the simultaneous quotient-entropy minimum
$$a = a(G, k, \mathcal{A}) = \inf_X \left\{\mathbb{E}|X| : X \in \mathcal{A},\ H(X \bmod q) \ge \frac{1}{k}\log A_q \text{ for all } q = 0, 1, 2, \dots\right\}.$$

* **Theorem 1.2 (Typical Distance and Diameter Concentration):** Along every sequence with $n \to \infty$, $k \to \infty$, $k = O(\log n)$, and $s = k - d(G) \to \infty$, for every fixed $0 < \beta \le 1$ in either the directed or undirected metric,
  $$\frac{D_Z(\beta)}{k a} \xrightarrow{\ \mathbb{P}\ } 1.$$
  In particular, typical distances and the diameter $\operatorname{diam}(G_k) = D_Z(1)$ concentrate jointly at the same deterministic scale $k a$.
* **Theorem 1.3 (Group-Independent Sublogarithmic Constants):** If additionally $k = o(\log n)$ and $k - d(G) \asymp k$, then $a \sim B/e$ (directed) and $a \sim B/(2e)$ (undirected).
* **Example 7.1 (Simultaneous Quotient Separation):** All arithmetic quotient constraints must be satisfied by a *single* distribution. For $G_k = (\mathbb{Z}/2\mathbb{Z})^{d-1} \oplus \mathbb{Z}/2^{2k-d+1}\mathbb{Z}$ with $d = k - \lceil\sqrt{k}\rceil$, optimizing each quotient separately yields $\sup_{q \ge 0} a_q \to 1$, whereas the true joint optimum converges to $\frac{1}{2} + 2v \in (1.0876, 1.0878)$ (an 8.76--8.78% gap).

---

## Repository Structure

```text
.
├── README.md
├── LICENSE
├── CITATION.cff
├── HEXAGON_SUBMISSION.md
├── SHA256SUMS.release
├── paper/
│   ├── Distances_in_Random_Abelian_Cayley_Graphs.pdf   (compiled PDF)
│   └── Abelian_Cayley_Distances.tex                    (standalone pdfLaTeX source)
├── hexagon/
│   └── Hexagon_Abelian_Cayley_Distances_Source.zip     (pdfLaTeX-only upload for hexagonmath.org)
├── archive/
│   └── Abelian_Distances_Replay.zip                    (byte-reproducible replay archive)
└── replay/
    ├── Abelian_Distances.md                            (audited Markdown proof draft)
    ├── verify.py                                       (exact integer/rational entropy & Fourier checks)
    ├── coupling.py                                     (exact finite random-root & carry-repair checks)
    ├── replay.py                                       (SHA-256 + isolated replay runner)
    ├── package.py                                      (deterministic archive rebuilder)
    ├── exact.txt                                       (archived expected output of verify.py)
    ├── coupling.txt                                    (archived expected output of coupling.py)
    ├── README.md                                       (replay archive documentation)
    ├── CHECKPOINT.md                                   (research status & external review focus)
    └── SHA256SUMS                                      (payload manifest for replay/)
```

---

## Quick Verification

No theorem in the paper relies on computation. To independently verify all finite algebraic, Fourier, entropy, and random-root coupling checks (requires Python 3.10+ standard library only, zero external packages):

```bash
python3 -I replay/replay.py
```

Expected output:

```text
verified Abelian_Distances.md
verified verify.py
verified coupling.py
verified coupling.txt
verified replay.py
verified package.py
verified exact.txt
verified README.md
verified CHECKPOINT.md
exact.txt matched
coupling.txt matched
All checks passed.
```

To verify the compiled PDF from LaTeX source:

```bash
pdflatex -interaction=nonstopmode paper/Abelian_Cayley_Distances.tex
pdflatex -interaction=nonstopmode paper/Abelian_Cayley_Distances.tex
```

---

## Checksums (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `paper/Distances_in_Random_Abelian_Cayley_Graphs.pdf` | `8ce887290f01be321659aebd5afd53f5f3faf3301a601dbd2ac339c8fc022322` |
| `paper/Abelian_Cayley_Distances.tex` | `dd971a9aae9d48e320222308aa4c2736df40c4f0eced191e2b224f45d4b2c549` |
| `hexagon/Hexagon_Abelian_Cayley_Distances_Source.zip` | `367b28b921939ed24948033fbad00bbb8d98bbbf3f6a46ce2945ae4862cdce57` |
| `archive/Abelian_Distances_Replay.zip` | `5bcde5fe1f7bb642bf48d8086fa8d080b380acd39d44207594d6efc6b593d5e9` |

---

## Citation

```bibtex
@misc{peronvuo2026abeliancayley,
  title  = {Distances in Random Abelian Cayley Graphs: One Entropy Minimum for Typical Distance and Diameter},
  author = {Peronvuo, Tuomas},
  year   = {2026},
  month  = dec,
  note   = {Independent Researcher; preprint and exact-arithmetic verification archive available on GitHub and Hexagon}
}
```

---

## AI-Assistance Disclosure

Proof exploration, manuscript drafting, multi-role internal mathematical auditing, and LaTeX typesetting were conducted with AI assistance (large language models). All theorems and proofs are unconditional and do not rely on computation; the standalone exact-arithmetic verification suite is provided as an independent check on finite identities and examples. Independent human peer review and formal historical priority remain unestablished.
