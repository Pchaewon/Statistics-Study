"""가상 카페 대기 시간의 정규성 검정과 Q-Q 그래프."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

rng = np.random.default_rng(42)
n = 40
# 두 모형 모두 모집단 평균은 10분이다.
samples = {
    "A": rng.normal(loc=10, scale=1.5, size=n),
    "B": 6 + rng.exponential(scale=4, size=n),
}

plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "day03"})
fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharey=True, layout="constrained")
for ax, (label, x), color in zip(axes, samples.items(), ["#00796b", "#bb4924"]):
    w, p = stats.shapiro(x)
    print(f"{label}  평균 {x.mean():.2f}  중앙값 {np.median(x):.2f}  "
          f"W={w:.4f}  p={p:.6g}  최댓값 {x.max():.2f}")

    # i번째 관측값에 대응하는 표준정규분포의 분위수
    z = stats.norm.ppf((np.arange(1, n + 1) - 0.5) / n)
    ax.axline((0, x.mean()), slope=x.std(ddof=1), color="#64748b", ls="--")
    ax.scatter(z, np.sort(x), s=26, color=color, zorder=3)
    ax.set_title(f"{label}   /   n = {n}   /   p = {p:.3g}", color=color)
    ax.set_xlabel("Standard normal quantile")
    ax.grid(axis="y", alpha=0.2)
    ax.spines[["right", "top"]].set_visible(False)

axes[0].set_ylabel("Wait time (minutes)")
fig.savefig(Path(__file__).with_name("day03.svg"), metadata={"Date": None})

# 표본 추정치와 구분하기 위해 처음 설정한 모집단 모수를 사용한다.
print(f"A 15분 초과 확률 {stats.norm.sf(15, loc=10, scale=1.5):.3%}")
print(f"B 15분 초과 확률 {stats.expon.sf(15, loc=6, scale=4):.2%}")
