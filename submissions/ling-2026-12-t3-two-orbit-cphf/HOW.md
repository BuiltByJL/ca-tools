# Two strength-3 families from two Singer orbits, q = 13 and q = 25

Construction: covering perfect hash family CPHF(3; 2(q^2+q+1), q, 3) whose columns are two orbits of a Singer cycle of PG(2, q), in the two-orbit, three-row form of Arhan Canli. By Sherwood, Martirosyan and Colbourn (2006) it gives N = 3(q^3 - 1) + 1. The multipliers and shifts for q = 13 and q = 25 were found by computer search.

Built from: N/A

Program: two_orbit.py in this folder (Python 3, standard library only). No search and no seed are needed to rebuild the files:

    python3 two_orbit.py 13 > CPHF_3_366_13_3.txt
    python3 two_orbit.py 25 > CPHF_3_1302_25_3.txt

AI tools used: yes

## Recipe

Let n = q^2 + q + 1 and h = n/3. Start at P_0 = (1, 0, 0). To get the next point, replace (x, y, z) by (cz, x, y + z) and divide by the first nonzero coordinate. This visits all n points of PG(2, q). For q = 13 take c = 2. For q = 25 take c = X, where GF(25) is GF(5)[X]/(X^2 + 4X + 2). Subscripts are read modulo n. For i = 0, ..., n - 1 the columns are

    A_i = (P_i, P_(-i),     P_(-20i))
    B_i = (P_i, P_(-i + h), P_(-20i + h))

with all A columns before all B columns.

| q | n | h | columns | N | smallest N in the table at e5ee0d82 |
|---|---|---|---|---|---|
| 13 | 183 | 61 | 366 | 6589 | 7969 |
| 25 | 651 | 217 | 1302 | 46873 | 59425 |

## Credit

* Arhan Canli: the two-orbit, three-row form (quantavane-covering-arrays, folder three-row, commit c95ddf7), with a family for q = 4^s and an example at q = 5. His search over arrays of this form found solutions at q = 4 and 5 only, among q up to 11. Partly cyclic covering perfect hash families are the subject of his 2026 preprint (doi:10.5281/zenodo.23839216).
* Raaphorst, Moura and Stevens (2014): Singer orbits as rows.
* Sherwood, Martirosyan and Colbourn (2006): the step from the hash family to a covering array with 3(q^3 - 1) + 1 rows.
* Abylay Dospayev: at q = 13 his CPHF(3; 244, 13, 3), four shorter Singer orbits found by local search, already gives 6589 rows on 244 columns (dospayev-t3-singer-cphf-2026-12), and his overlap method brings that to 6588 (dospayev-cycle-overlap-2026-12). The family here has 366 columns and does not use his arrays.
* The two sizes this improves on, 7969 and 59425, are from the 2-plication construction of Shokri and Moura (2025). Bai XunDi built the array for 7969, and Christopher Smolen built and certified the one for 59425.
* Added here: the working multipliers and shifts at q = 13 and q = 25.

## Checks

tools/cphf/cphfcheck.c, mode full: 8,104,460 column triples at q = 13 and 367,012,100 at q = 25, 0 uncovered. A second program that evaluates the determinants agrees. A copy of the q = 13 file with one column repeated leaves 364 triples uncovered.

## Limits

The same recipe fails at q = 19. A search of this form, over all multipliers and shifts, found nothing at q = 17, 19 and 23. A second, separately written exhaustive search gave the same answer on 29 December 2026; it also finds the known solutions at q = 5 and q = 13. No general statement for odd q is made. We did not find these two families in the places we looked, but we have not read every paper; if one is already published, please tell us and we will cite it.
