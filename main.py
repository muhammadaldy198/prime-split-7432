import os
from math import gcd, isqrt

# Product of the primes below 1000, split in two halves so each gcd
# stays a fast C-level operation.  A single gcd against a half tells
# us whether any small prime divides n, without a Python-level loop
# over 168 primes for every input.
_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
          59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113,
          127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181,
          191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251,
          257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317,
          331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397,
          401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463,
          467, 479, 487, 491, 499, 503, 509, 521, 523, 541, 547, 557,
          563, 569, 571, 577, 587, 593, 599, 601, 607, 613, 617, 619,
          631, 641, 643, 647, 653, 659, 661, 673, 677, 683, 691, 701,
          709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787,
          797, 809, 811, 821, 823, 827, 829, 839, 853, 857, 859, 863,
          877, 881, 883, 887, 907, 911, 919, 929, 937, 941, 947, 953,
          967, 971, 977, 983, 991, 997)
_P1 = 1
for _p in _SMALL[:84]:
    _P1 *= _p
_P2 = 1
for _p in _SMALL[84:]:
    _P2 *= _p

# Deterministic Miller-Rabin bases for n < 2^64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    # Caller has already stripped every prime factor below 1000.
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Pollard-Brent; n composite, no factor below 1000."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 128
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    # Strip small factors in bulk via gcd against primorial halves.
    while n > 1:
        g = gcd(n, _P1)
        if g == 1:
            g = gcd(n, _P2)
            if g == 1:
                break
            primes = _SMALL[84:]
        else:
            primes = _SMALL[:84]
        for p in primes:
            if g % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    return
        # loop again: repeated small factors may remain
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out)
        factor(r, out)
        return
    # Cube of a large prime: rho would need ~p^(1/2) steps, this is O(1).
    r = round(n ** (1 / 3))
    for cand in (r - 1, r, r + 1):
        if cand > 1 and cand * cand * cand == n:
            factor(cand, out)
            factor(cand, out)
            factor(cand, out)
            return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read().split()
    nums = [int(x) for x in data[1:]]
    cache = {}
    lines = []
    for n in nums:
        line = cache.get(n)
        if line is None:
            out = []
            factor(n, out)
            out.sort()
            line = ' '.join(map(str, out))
            cache[n] = line
        lines.append(line)
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
