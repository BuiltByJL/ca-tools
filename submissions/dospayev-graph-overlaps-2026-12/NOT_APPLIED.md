# Not added to the table

Checked again on main at 10c95ba0; it did not pass. Delete this file to try again (deleting it also starts the sharded exact checks of certificate-check.yml again).

```
claim 1: https://zenodo.org/records/25703222/files/CA_12256_3_470_16.zip::CA_12256_3_470_16.txt
note: sharded exact check on main: ca_verify c6bb97b7c946, every one of the 17193540 column sets checked, in 1 shard merged by tools/ca_shard_merge.py, and by the second check, ca_crosscheck 708c27a63edd, every one of the 17193540 column sets checked, in 1 shard merged by tools/ca_shard_merge.py
  PASS verified exceeds_table (previous best 12285)
claim 2: https://zenodo.org/records/25703222/files/CA_12271_3_514_16.zip::CA_12271_3_514_16.txt
note: sharded exact check on main: ca_verify c6bb97b7c946, every one of the 22500864 column sets checked, in 1 shard merged by tools/ca_shard_merge.py, and by the second check, ca_crosscheck 708c27a63edd, every one of the 22500864 column sets checked, in 1 shard merged by tools/ca_shard_merge.py
  PASS verified exceeds_table (previous best 12285)
claim 3: https://zenodo.org/records/25703222/files/CA_2042_3_352_8.zip::CA_2042_3_352_8.txt
  FAIL not an improvement: N = 2042 ties an array the table already holds (CA(2042; 3, 353, 8), VERIFIED, dospayev-joint-extensions-2026-12). A tie enters only where the best known size has no array in the table yet (submissions/README.md)
claim 4: https://zenodo.org/records/25703222/files/CA_2043_3_357_8.zip::CA_2043_3_357_8.txt
note: second check (ca_crosscheck) agrees: every tuple covered, 7.6 s
  PASS verified exceeds_table (previous best 2044)
claim 5: https://zenodo.org/records/25703222/files/CA_20539_3_449_19.zip::CA_20539_3_449_19.txt
note: sharded exact check on main: ca_verify c6bb97b7c946, every one of the 14985824 column sets checked, in 1 shard merged by tools/ca_shard_merge.py, and by the second check, ca_crosscheck 708c27a63edd, every one of the 14985824 column sets checked, in 1 shard merged by tools/ca_shard_merge.py
  FAIL not an improvement: N = 20539 ties an array the table already holds (CA(20539; 3, 456, 19), VERIFIED, dospayev-joint-extensions-2026-12). A tie enters only where the best known size has no array in the table yet (submissions/README.md)
claim 6: https://zenodo.org/records/25703222/files/CA_20557_3_472_19.zip::CA_20557_3_472_19.txt
note: sharded exact check on main: ca_verify c6bb97b7c946, every one of the 17414440 column sets checked, in 1 shard merged by tools/ca_shard_merge.py, and by the second check, ca_crosscheck 708c27a63edd, every one of the 17414440 column sets checked, in 1 shard merged by tools/ca_shard_merge.py
  PASS verified exceeds_table (previous best 20574)
claim 7: https://zenodo.org/records/25703222/files/CA_2910_3_442_9.zip::CA_2910_3_442_9.txt
  FAIL not an improvement: N = 2910 ties an array the table already holds (CA(2910; 3, 445, 9), VERIFIED, dospayev-joint-extensions-2026-12). A tie enters only where the best known size has no array in the table yet (submissions/README.md)
claim 8: https://zenodo.org/records/25703222/files/CA_2911_3_448_9.zip::CA_2911_3_448_9.txt
  FAIL not an improvement: N = 2911 ties an array the table already holds (CA(2911; 3, 450, 9), VERIFIED, dospayev-joint-extensions-2026-12). A tie enters only where the best known size has no array in the table yet (submissions/README.md)
Not every claim passed; nothing applied.
```
