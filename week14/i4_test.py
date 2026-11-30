# 함수를 답을 아는 작은 표로 시험함. assert 줄의 조건이 False면 그 줄에서 멈춤
import pandas as pd


def loss_rate(table):
    """표를 받아 영업이익이 0보다 작은 회사의 비율(%)을 돌려줌. 회사가 없으면 0.0"""
    n = len(table)
    if n == 0:
        return 0.0
    loss = (table["영업이익"] < 0).sum()
    return round(loss / n * 100, 1)


# 손으로 답을 알 수 있는 작은 표 세 개 (가상의 숫자)
t1 = pd.DataFrame({"영업이익": [10, -5, 3, -2]})   # 4곳 중 2곳이 적자 -> 50.0
t2 = pd.DataFrame({"영업이익": [7, 0, 1]})         # 0은 적자가 아님 -> 0.0
t3 = pd.DataFrame({"영업이익": []})                # 회사가 없음 -> 0.0

print("t1:", loss_rate(t1))
assert loss_rate(t1) == 50.0
print("t2:", loss_rate(t2))
assert loss_rate(t2) == 0.0
print("t3:", loss_rate(t3))
assert loss_rate(t3) == 0.0
print("시험 세 개 모두 통과")
