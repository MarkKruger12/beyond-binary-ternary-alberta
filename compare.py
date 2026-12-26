"""Binary vs ternary: the numbers behind the report. Python 3, standard library only.

Run:  python compare.py > results.txt
"""
import random
from itertools import product
from math import ceil, erfc, log, log2, sqrt

T = log2(3)                      # bits carried by one trit
BT = (-1, 0, 1)


def head(title):
    print(f"\n== {title} ==")


def digits(states, base):
    n, reach = 0, 1
    while reach < states:
        n, reach = n + 1, reach * base
    return n


head("1. Digits needed for the same number of values")
for bits in (8, 16, 32, 64, 128):
    t = digits(2 ** bits, 3)
    print(f"{bits:4} bits -> {t:3} trits   {100 * (1 - t / bits):.1f}% fewer digits")
print(f"limit for long words: {100 * (1 - 1 / T):.1f}% fewer")

head("2. Trits carried on binary hardware")
print(f"2 bits per trit:        {100 * (2 / T - 1):.1f}% more bits than the information needs")
print(f"5 trits in one byte:    {100 * (8 / 5 / T - 1):.2f}% more   (3^5 = {3 ** 5} <= 256)")

head("3. Radix economy (cost per digit assumed proportional to its states)")
for r in (2, 3, 4):
    print(f"radix {r}: r/ln r = {r / log(r):.3f}")
print(f"ternary saves {100 * (1 - (3 / log(3)) / (2 / log(2))):.1f}% under that assumption")
print(f"general rule: a ternary element must cost less than {T:.3f} x a binary one")

head("4. Ideal wire: random data, equal wire capacitance, no standing current")


def wire_energy(levels):
    """Mean energy per symbol, in units of C*V^2, levels spread over 0..1."""
    v = [i / (levels - 1) for i in range(levels)]
    return sum(0.5 * (a - b) ** 2 for a, b in product(v, v)) / levels ** 2


e2, e3 = wire_energy(2), wire_energy(3)
same_v = (e3 / T) / e2
print(f"per symbol: binary {e2:.4f} CV^2, ternary {e3:.4f} CV^2")
print(f"same supply voltage:  ternary uses {same_v:.2f} x binary energy per bit, HALF the noise margin")
print(f"same noise margin:    ternary needs 2 x the voltage, {4 * same_v:.2f} x binary energy per bit")


def q(x):
    return 0.5 * erfc(x / sqrt(2))


head("5. Chance one symbol is read wrong (Gaussian noise, same voltage swing)")
print("swing/noise      binary      ternary")
for r in (8, 10, 12, 14, 16):
    print(f"{r:8}      {q(r / 2):.1e}     {4 / 3 * q(r / 4):.1e}")
print(f"symbols needed per bit sent: ternary {100 / T:.0f}% of binary")

head("6. Arithmetic")


def to_bt(value, n):
    out = []
    for _ in range(n):
        d = (value + 1) % 3 - 1
        out.append(d)
        value = (value - d) // 3
    return out                   # least significant first


def from_bt(d):
    return sum(x * 3 ** i for i, x in enumerate(d))


n = 8
half = (3 ** n - 1) // 2
neg = all(from_bt([-x for x in to_bt(v, n)]) == -v for v in range(-half, half + 1))
rnd = all(from_bt(to_bt(v, n)[k:]) == round(v / 3 ** k)
          for v in range(-half, half + 1) for k in range(1, n))
print(f"negate = swap +1 and -1, all {2 * half + 1} values of 8 trits: {neg}")
print(f"cutting off low trits = round to nearest, every value and cut: {rnd}")
print(f"one-digit product stays one digit: {all(a * b in BT for a, b in product(BT, BT))}")


def carry3(a, b, c):
    s = a + b + c
    return 1 if s >= 2 else -1 if s <= -2 else 0


def carry2(a, b, c):
    return (a + b + c) >> 1


def lookback(width, digit_set, carry, carries, samples=100_000, seed=1):
    """Mean over random additions of the longest stretch of digit positions
    whose inputs must be known to settle one carry."""
    rng = random.Random(seed)
    table = {(a, b): tuple(carry(a, b, c) for c in carries)
             for a, b in product(digit_set, repeat=2)}
    index = {c: i for i, c in enumerate(carries)}
    keys = list(table)
    total = 0
    for _ in range(samples):
        word = [table[k] for k in rng.choices(keys, k=width)]
        worst = 0
        for i in range(width):
            f, j = word[i], i
            while len(set(f)) > 1 and j > 0:      # carry into position 0 is known
                j -= 1
                f = tuple(f[index[x]] for x in word[j])
            worst = max(worst, i - j + 1)
        total += worst
    return total / samples


print("mean longest carry look-back per addition (equal range)")
for bits in (16, 32, 64):
    t = digits(2 ** bits, 3)
    b = lookback(bits, (0, 1), carry2, (0, 1))
    s = lookback(t, BT, carry3, BT)
    print(f"  {bits:2} bits: {b:.2f} positions     {t:2} trits: {s:.2f} positions")

head("7. Multiplying two words of equal range")
for bits in (8, 16, 32):
    t = digits(2 ** bits, 3)
    print(f"{bits:2} x {bits:2} bits: {bits * bits:4} one-bit products, {bits * bits / 4:6.1f} nonzero on average")
    print(f"{t:2} x {t:2} trits: {t * t:4} one-trit products, {t * t * 4 / 9:6.1f} nonzero on average")
print("(binary multipliers normally use Booth recoding, which about halves the rows)")

head("8. Logic functions available")
for inputs in (1, 2):
    print(f"{inputs} input(s): binary {2 ** 2 ** inputs:6}, ternary {3 ** 3 ** inputs:6}")

head("9. Huawei approximate multiplier (digits 0,1,2; 2 x 2 gives 2, not 4)")


def approx1(a, b):
    return 2 if a == b == 2 else a * b


def approx2(a, b):
    a1, a0, b1, b0 = a // 3, a % 3, b // 3, b % 3
    return 9 * a1 * b1 + 3 * (approx1(a1, b0) + approx1(a0, b1)) + approx1(a0, b0)


pairs = list(product(range(9), repeat=2))
exact_sum = sum(a * b for a, b in pairs)
diff = [approx2(a, b) - a * b for a, b in pairs]
per_input = [(approx2(a, b) - a * b) / (a * b) for a, b in pairs if a * b]
print(f"2-trit block, all 81 inputs: {sum(d != 0 for d in diff)} wrong")
print(f"  total error / total of exact products: {100 * sum(diff) / exact_sum:.1f}%")
print(f"  mean of each input's own error (nonzero products): {100 * sum(per_input) / len(per_input):.1f}%")

print(f"  mean of each input's own error over all 81 (zeros count as 0): {100 * sum(per_input) / 81:.1f}%"
      "   (Fig. 15a prints -7%)")


def approx2_all(a, b):
    """Same block, but the top digit product is approximated too."""
    a1, a0, b1, b0 = a // 3, a % 3, b // 3, b % 3
    return 9 * approx1(a1, b1) + 3 * (approx1(a1, b0) + approx1(a0, b1)) + approx1(a0, b0)


A, B = int("112001", 3), int("201220", 3)
for name, block in (("top product exact (Fig. 11b block)", approx2),
                    ("all four approximate          ", approx2_all)):
    got = sum(block(A // 9 ** i % 9, B // 9 ** j % 9) * 9 ** (i + j)
              for i in range(3) for j in range(3))
    print(f"patent's example {A} x {B}, {name}: {got} vs exact {A * B}, "
          f"{100 * (got - A * B) / (A * B):.2f}%")
print("Fig. 17 prints", int("100122021220", 3))
