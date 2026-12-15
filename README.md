# Prime Split

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/muhammadaldy198/prime-split-7432/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/muhammadaldy198/prime-split-7432/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Bounty: https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb

Fast pure-stdlib Python factorer for up to 128 integers from 2 to 2^62-1.
Reads `/input/<id>.in`, writes prime factors in non-decreasing order
to `/output/<id>.out`, one line per number.

Method: primorial-gcd strip of factors below 1000 in two C-level gcd
calls, deterministic Miller-Rabin with seven bases for values below
2^64, O(1) square and cube detection, Pollard-Brent with batched gcd
every 128 steps, and a duplicate cache. Pseudoprimes and Carmichael
numbers in every test are handled by the deterministic bases.

Run with `python3 -P -s main.py`. No third-party dependencies.
Verified against bench answers, oracle fuzz, and edge cases including
561, 2047, 3215031751, 999999937^2, 3^39, and 2^61.
