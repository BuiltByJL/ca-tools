# Coset lifts on k = q + 2 columns, q = 7, 11, 13, 19

Construction: coset lift of a short list of representatives over the Bush code. Each of the m representatives (c, d, a, b) over GF(q) is written out as a row of an m x (q+2) table: the q entries c + alpha d for alpha in GF(q), then a, then b. If every two columns of this table contain all q^2 pairs, the lift is a CA(m q^(t-2); t, q+2, q). The lift is the kernel construction of Colbourn, Keri, Rivas Soriano and Schlage-Puchta (2010); the reduction to this strength-2 table is Justus Jeserigk's. The start lists use his skeleton: one heavy line, Redei-type blocking sets packed by an integer program, and a Konig edge colouring. A local search with additive constraint weights (in the style of PAWS, Thornton, Pham, Bain and Ferreira 2004) then removes 1 to 3 representatives. Local search on these models is not new either: Jeserigk used it before us (see Credit).

Built from: N/A (no table array was used as a start; the starting lists are computed by start_lists.py)

Program: lift.py in this folder (Python 3, standard library only) rebuilds the arrays from the lists R_q*.txt:

    python3 lift.py 11 3 R_q11_m168.txt > CA_1848_3_13_11.txt
    python3 lift.py 13 3 R_q13_m237.txt > CA_3081_3_15_13.txt
    python3 lift.py 19 3 R_q19_m502.txt > CA_9538_3_21_19.txt
    python3 lift.py 7 4 R_q7_m67.txt > CA_3283_4_9_7.txt
    python3 lift.py 11 4 R_q11_m168.txt > CA_20328_4_13_11.txt
    python3 lift.py 7 5 R_q7_m67.txt > CA_22981_5_9_7.txt

AI tools used: yes

## How the lists were found

    python3 start_lists.py . 7 11 13 19
    cc -O3 -std=gnu11 -o search search.c
    ./search 7 67 1 60 R_q7_alg2_m68.txt R_q7_m67.txt
    ./search 11 168 6 60 R_q11_alg2_m169.txt R_q11_m168.txt
    ./search 13 237 1 60 R_q13_alg2_m238.txt R_q13_m237.txt

q = 19: the m = 502 list came from an earlier run of the same program from R_q19_alg2_m505.txt; its seed was not logged. 382 of its 502 lines are lines of that start list. The file is sorted; the other three are in the order search writes them.

These commands were run again on 29 December 2026 on an Apple laptop and gave the q = 7, 11 and 13 lists byte for byte. q = 7 needs 10,112,591 steps (19 seconds there); q = 11 needs 28,981 and q = 13 needs 1,277. On a slow computer raise the limit of 60 seconds.

The arguments of search are q, m, seed, seconds, start list, output list. start_lists.py needs numpy and scipy (scipy 1.17.1 was used). lift.py does not need them.

## Sizes

| array | m | smallest size in the table at 2be020df | rows saved |
|---|---|---|---|
| CA(1848; 3, 13, 11) | 168 | 1859 | 11 |
| CA(3081; 3, 15, 13) | 237 | 3094 | 13 |
| CA(9538; 3, 21, 19) | 502 | 9675 | 137 |
| CA(3283; 4, 9, 7) | 67 | 3332 | 49 |
| CA(20328; 4, 13, 11) | 168 | 20570 | 242 |
| CA(22981; 5, 9, 7) | 67 | 23324 | 343 |

## Credit

* Justus Jeserigk (covering-arrays-theory) for most of the method:
  * the reduction to strength 2 (docs/PHASE7_T2_REDUCTION.md, pull request 91);
  * the type I blocking sets (docs/PHASE8_ARGUMENTE.md section 1.2), the skeleton with one heavy line d = 0, pure-a lines and pure-b lines, and the packing condition (section 1.3), and the integer programs that pack them (scripts/phase8/ls_pack.py for his lists at q = 11, 13 and 17, and scripts/phase8/apex.py, with one common point, for his list at q = 19; pull request 113);
  * the completion of the heavy line by vertex splitting and a Konig edge colouring (section 1.3, and scripts/phase8_spec_repro.py);
  * local search on coset-lift models: a tabu search on the same strength-2 model at q = 7 (scripts/phase8_p7_tabu.c); a WalkSAT/PAWS trial on that model at q = 9 (27 November 2026, docs/phase8/SPRINT_BAER3_PRIME_LOG.md); and a tabu search with PAWS weights on his k = q + 3 model (28 November 2026, scripts/phase9_m3_search.c and docs/phase9/M3_DETERMINISTISCH_LOG.md), which starts from a constructed list and removes representatives, as we do here. His log for q = 7 (docs/phase8/SPRINT_BOUNDS_Q16_LOG.md) reports a short try for m = 67 that stopped at one uncovered pair and leaves the question open.
* The six arrays these improve on: four are his (3332 and 23324 rows from pull request 91, 3094 and 20570 rows from pull request 113). The 1859 rows at v = 11 are by Matt Van Horn, with a second array of that size by M. Drake Stapleton, both shortened from Jeserigk's 1870. The 9675 rows at v = 19 are by 김동현 (Sogang University), shortened from Bai XunDi's 9677, which was shortened from Jeserigk's 9747.
* Bai XunDi (2026) developed line-polychromatic constructions and earlier bounds for k = q + 2.
* T. N. Sitjar (2026), new upper bounds for covering arrays of strengths 3 to 6, for the general form: a covering array as a union of cosets of a linear code.
* Colbourn, Keri, Rivas Soriano and Schlage-Puchta (2010) for the kernel lift, and Bush (1952) for the code.
* Added here: a second type of blocking set (type II in start_lists.py: point at infinity at a vertex of the projective triangle; (q + 1)/2 points on one pure-b line and one on each of (q - 1)/2 others, where type I has one point on one pure-b line and two on each of (q - 1)/2 others), its place in the packing next to type I, a step that moves surplus pairs onto the heavy line, and the search runs. The type II sets are used at q = 7, 11 and 19, and the surplus step only at q = 7. At q = 13 the start list uses type I only. It has the same skeleton and length (238) as Jeserigk's list, and his log reports 238 from apex.py too, so only the search step, which removes one representative, goes beyond his method there. We did not find type II sets in the parts of his repository we read; ls_pack.py and apex.py leave out the two directions that would give them.

None of the submitted lists was obtained by starting from one of Jeserigk's lists. Our start lists share lines with some of his because both follow the same skeleton: 147 of the 502 lines at q = 19 are also in his 516-line list data/phase8_repro/R_q19_v19_j1_n7_m516.txt, and 146 of those come straight from start_lists.py. The arrays we improve on at v = 19 go back to another list, data/phase8/R_q19_m513.txt (513 lines); our list has no line in common with that one. The same count against the lists behind the other arrays we improve on gives 5 of 67 at q = 7 (data/phase7/R_q7_m68.txt) and none at q = 11 and 13. These are counts of equal lines. We did not test whether two lists are the same after renaming symbols. An earlier 13-symbol list of ours did start from his m = 238 list; it was thrown away and the search was run again from our own list.

## Checks

Every array was checked over all column sets by ca_verify and by tools/ca_crosscheck.c of this repository. A third checker, written separately, agrees, and with the last row of each array removed it reports missing combinations.

## Limits

We do not claim the method is new or the sizes are optimal. No human expert has checked this work.
