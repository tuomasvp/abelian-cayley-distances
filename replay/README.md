# Distances in random abelian Cayley graphs

Start with **Abelian_Distances.md**. Sections 1–6 give the complete argument. Section 7 explains how the quotient constraints interact. Section 8 identifies the conjecture and prior work. The proof of the two theorems is independent of every computation in this archive.

## Reproduce the checks

Extract the ZIP into an empty directory and run the following command there.

~~~sh
python3 -I replay.py
~~~

Python 3.10 or later suffices, using only the standard library. The replay verifies SHA-256 for each payload file, executes both programs in isolated mode and compares their output to the archived logs after newline normalization. The tests use exact integers, rational numbers and complete finite enumeration. No seeds, downloads or floating-point tolerances are required.

* **verify.py** checks quotient orders, the gcd and lcm identity, order counts and the prefix argument on synthetic weight profiles. It checks entropy comparisons by exponentiating to integers, the §7 family, and the strict numerical enclosure. For six groups it computes the mean squared discrepancy three ways, by direct enumeration of generator tuples, by character orders, and by the gcd of coefficient differences. It also checks the effect of conditioning on uniform projections.
* **coupling.py** checks the random-root permutation, preservation of the uniform law when a branch depends on the reserved generator, and the simultaneous correction of two reserved coordinates. It enumerates the transition to total coverage in cyclic groups of orders 64 and 322. The first example exercises nonzero carries but its subtraction vanishes. The second exercises nonzero subtraction, including directed representations that need the final common translation.
* **exact.txt** and **coupling.txt** record the expected outputs. The counts measure checks on particular finite instances. They are separate from the asymptotic probability bounds.
* **CHECKPOINT.md** describes the research status and scope.

## Rebuild

After verification, run the following command in the extracted directory.

~~~sh
python3 -I package.py
~~~

The builder writes a new manifest and ZIP using fixed entry times and uncompressed data. SHA256SUMS covers the payload except itself. The digest of the complete archive is printed separately. Verify before rebuilding because the builder regenerates the manifest from its input files.
