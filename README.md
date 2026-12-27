# Erdős #1050 — digits and continued fraction of S = Σ_{n>=1} 1/(2^n − 3) to 100,050 digits

Finite numerical data. It does not touch the open transcendence question (irrationality is Borwein's theorem).
S = 0.34367343318176901854…  Prior work: David Balsa (erdosproblemaday submission w6qyw5, 26 Dec 2026): 5005 digits and 4755 partial quotients; OEIS A331372: 87 digits.

## Result
- data/digits.txt: the first 100,050 decimal digits of S (after "0."), certified by ball arithmetic (below).
- data/continued_fraction.txt: the first 97,398 terms [a0; a1, …] = [0; 2, 1, 10, 12, 1, 1, 1, 17, …] (comma separated), certified: the continued fractions of both ends of the ball agree on those terms.
- Statistics of the certified prefix (descriptive only): largest partial quotient 136,196 at index 93,436 (0-based, a0 = 0); 13,315 quotients >= 10; 1,383 >= 100; 130 >= 1000. Digit counts (0..9): 10151, 10078, 9939, 9968, 9981, 9835, 10105, 9923, 9986, 10084. Longest run of one digit: 5 (digit 6, from position 6,282).
- Balsa's values agree: his 4755 quotients and 5005 digits are a prefix of ours; his largest quotient 9312 at index 4112 is also the largest within his prefix.

## Method
review/arb_sum.py (python-flint, ball arithmetic): precision 332,500 bits, S = Σ_{n=1}^{N} 1/(2^n − 3) with N = 332,500 terms plus the tail bound [0, 2^(1−N)]; ball radius 6.1·10^-100095.
src/floor_sum.py (second, independent method, exact integers, gmpy2): lo = Σ_{n<=N} floor(10^(D+10)/(2^n − 3)), hi = lo + N + 2, digits and CF common to lo and hi. With D = 100000 it certifies 100,002 digits and 97,297 quotients, all identical to the ball result (review/digits_floor_sum_method.txt, review/cf_floor_sum_method.txt).

## Second check before publishing
A second Claude session wrote review/check2_1050.py (plain Python integers, no gmpy2 or flint, run as `python check2_1050.py . 20000` from the repository root). It brackets S·10^K between an exact floor sum and that sum plus the floor and tail errors. It certified the first 20,025 digits and the first 19,423 partial quotients on its own, and both agree with data/. It also recounted the statistics above from the data files: digit counts, the largest quotient 136,196 at index 93,436, and the counts of quotients >= 10, 100 and 1000. All agree. It uses the same floor-sum idea as src/floor_sum.py, so it is a re-implementation, not a different method.
