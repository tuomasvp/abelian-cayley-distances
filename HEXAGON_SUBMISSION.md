# Hexagon (`hexagonmath.org`) Submission Package

Upload file: `hexagon/Hexagon_Abelian_Cayley_Distances_Source.zip`
- Format: **pdfLaTeX source only** (`main.tex`, pure ASCII, verified 3-pass `pdflatex` with 0 errors and 0 warnings; no code files included, per Hexagon policy).
- Author in `main.tex`: `Tuomas Peronvuo (Independent Researcher)`
- AI-Assistance Disclosure: Included at the bottom of the manuscript (end of Section 8, immediately before References).
- SHA-256: `367b28b921939ed24948033fbad00bbb8d98bbbf3f6a46ce2945ae4862cdce57`

---

## 1. Title
```text
Distances in Random Abelian Cayley Graphs: One Entropy Minimum for Typical Distance and Diameter
```

## 2. Contributor
- **Name:** `Tuomas Peronvuo`
- **Affiliation:** `Independent Researcher`
- Link your ORCID iD in the Hexagon submission form.

## 3. Abstract
```text
For a finite abelian group G of order n, let Z_1, ..., Z_k be independent uniform generators of a random Cayley graph G_k. Suppose k -> infinity, k = O(log n), and s = k - d(G) -> infinity, where d(G) denotes the minimum number of generators of G. We establish a single deterministic variational formula k a(G, k, A) governing both the typical graph distance and the diameter, with relative error tending to zero in probability, for both the directed (A = Z_{>=0}) and undirected (A = Z) metrics. In particular, the ratio of diameter to typical distance converges to 1 in probability (defining the ratio arbitrarily off the generation event). The scale a minimizes E|X| over single-coordinate integer distributions X in A simultaneously satisfying the quotient entropy constraints H(X mod q) >= (1/k) log |G/qG| for every q >= 0. In the sublogarithmic proportional-excess regime k = o(log n) and k - d(G) ~ c k, the formula evaluates explicitly to k n^{1/k}/e (directed) and k n^{1/k}/(2e) (undirected). These results resolve Conjecture 1 (typical distance) and the accompanying diameter question in Section 8 of Hermon and Olesker-Taylor (Annals of Applied Probability 33 (2023), 3520--3562).

Three structural mechanisms drive the proof: (i) an exact uniformization construction enforcing exact marginal uniformity at all nearly saturated arithmetic quotients while retaining a uniform entropy surplus elsewhere; (ii) a Fourier-analytic L^2 estimate split by character order that yields an exponentially small uncovered fraction exp(-c_epsilon k) at a rate independent of reserved generator parameters; and (iii) a random-root carry-amplification coupling that converts almost-complete coverage into full coverage of G while preserving the exact i.i.d. uniform generator law, even when discarding a fixed number of generators would alter the leading distance scale. We also construct an explicit family of groups demonstrating that all quotient constraints must be satisfied by a single distribution: separate quotient optimization underestimates the true distance by a limiting factor strictly between 1.0876 and 1.0878. All arguments are unconditional.
```

## 4. Subject Classification
- **Primary Subject:** `math.PR` — Probability
- **Secondary Subjects:** `math.CO` — Combinatorics; `math.GR` — Group Theory

## 5. Tags / Keywords & MSC 2020
- **Tags:** `random Cayley graphs`, `abelian groups`, `diameter`, `typical distance`, `Shannon entropy`, `Fourier analysis`, `AI-assisted mathematics`, `MSC 60B15`, `MSC 05C80`, `MSC 05C12`, `MSC 20K01`, `MSC 60K37`

## 6. License
- **Recommended:** `CC BY 4.0` (or `hexagonmath.org perpetual, non-exclusive license 1.0`)

## 7. AI-Use Disclosure (Hexagon Form)
- **Text origin:** Select the option reflecting your workflow (`Primarily AI-generated` or `Mixed human and AI`).
- **Human understanding:** Select the option reflecting your personal review (`Fully checked and understood`, `Some parts checked and understood`, or `Not checked by a human`).
- **Declared AI tools:** List the models used (e.g., `OpenAI Codex / GPT`, `Google Gemini`).
- **Supplementary disclosure / comments (paste into Hexagon form; add your GitHub URL):**
```text
Proof exploration, drafting, multi-role internal mathematical auditing, and LaTeX typesetting were conducted with AI assistance (large language models). All proofs are unconditional and do not rely on computation. The companion standalone exact-arithmetic verification suite (checking 44,800 modular identities, 79 divisor-cover witnesses, exact Fourier chi-square fractions, 414,736 directed/undirected carry-repair identities, and the big-integer (1.0876, 1.0878) simultaneous-quotient separation enclosure) and byte-reproducible replay archive (SHA-256: 5bcde5fe1f7bb642bf48d8086fa8d080b380acd39d44207594d6efc6b593d5e9) are hosted on GitHub at: <YOUR_GITHUB_REPO_URL>. Independent external peer review is welcome.
```
