"""Day 02 | 가상의 카페 대기 시간과 3회 방문 시 지연 횟수."""
from fractions import Fraction
from math import comb
from random import Random

minutes = [2, 4, 6, 8, 10, 12, 14, 16, 18]
limit = 12
visits = 3
trials = 100_000
rng = Random(42)

# 각 방문에서 같은 목록의 항목 하나를 독립적으로 복원추출한다.
p = Fraction(sum(t > limit for t in minutes), len(minutes))
pmf = [comb(visits, k) * p**k * (1 - p)**(visits - k)
       for k in range(visits + 1)]
assert sum(pmf) == 1
assert sum(k * prob for k, prob in enumerate(pmf)) == visits * p

counts = [0] * (visits + 1)
for _ in range(trials):
    delays = sum(rng.choice(minutes) > limit for _ in range(visits))
    counts[delays] += 1

print("지연 횟수 | 이론값 | 모의실험")
for k, prob in enumerate(pmf):
    print(f"{k} | {float(prob):.2%} | {counts[k] / trials:.2%}")
print(f"한 번 이상 지연될 확률 = {1 - pmf[0]} ({float(1 - pmf[0]):.2%})")
