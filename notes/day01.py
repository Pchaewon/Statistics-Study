"""가상의 대기 시간(분). 외부 파일이나 네트워크를 사용하지 않는다."""
from statistics import mean, median, quantiles, stdev, variance

queues = {
    "A": [8, 9, 9, 10, 10, 10, 11, 11, 12],
    "B": [2, 4, 6, 8, 10, 12, 14, 16, 18],
    "C": [8, 9, 9, 10, 10, 10, 11, 11, 30],
}

print("줄 | 평균 | 중앙값 | 범위 | 표본분산 | 표본표준편차 | IQR | 12분 초과")
for name, values in queues.items():
    q1, _, q3 = quantiles(values, n=4, method="inclusive")
    stats = (mean(values), median(values), max(values) - min(values),
             variance(values), stdev(values), q3 - q1)
    late = sum(x > 12 for x in values)
    print(name, *(f"{x:.2f}" for x in stats), f"{late}/{len(values)}", sep=" | ")
