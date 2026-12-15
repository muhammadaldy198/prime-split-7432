[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/muhammadaldy198/prime-split-7432/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/muhammadaldy198/prime-split-7432/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
Bounty: https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb

# Prime Split

Fastest Python factorer for up to 128 integers below 2^62.

Mechanism: small factors below 1000 are stripped in bulk with two
C-level gcd calls against primorial halves instead of a Python loop
over 168 primes; primality is the deterministic seven-base
Miller-Rabin test for n < 2^64 (so strong pseudoprimes and Carmichael
numbers are judged correctly); squares and cubes of large primes are
caught in O(1); the rest falls to Pollard-Brent with a gcd every 128
steps. Duplicate inputs are cached.

Run: `python3 -P -s main.py` reads the single file in `/input` and
writes prime factors, non-decreasing, one line per number, to
`/output/<id>.out`. Pure standard library, deterministic.
