# 3단계: trend 가 돌려준 표의 세 열을 꺾은선 그림 세 칸으로 그려 PNG 파일로 저장
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

font_manager.fontManager.addfont("../data/fonts/NanumGothic.ttf")
plt.rcParams["font.family"] = "NanumGothic"
plt.rcParams["axes.unicode_minus"] = False        # 음수 부호가 네모로 나오지 않게
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.float_format", "{:,.1f}".format)
FILE = "../data/상장사_재무_2021_2025.xlsx"
YEARS = ["2021", "2022", "2023", "2024", "2025"]
INDUSTRY = "의약품 제조업"

info = pd.read_excel(FILE, sheet_name="회사정보", dtype={"종목코드": str})


def trend(industry):
    """업종 이름을 받아 연도마다 회사 수 · 매출액 합계 · 영업이익률 중앙값을 표로 돌려줌"""
    counts = []     # 빈 리스트 세 개. 한 바퀴마다 값이 하나씩 늘어남
    totals = []
    medians = []
    for year in YEARS:
        df = pd.read_excel(FILE, sheet_name=year, dtype={"종목코드": str})
        df["영업이익률"] = df["영업이익"] / df["매출액"] * 100
        ok = df[(df["매출액"] > 0) & df["영업이익"].notna()]
        ok = ok.merge(info[["종목코드", "업종"]], on="종목코드")
        mine = ok[ok["업종"] == industry]
        counts.append(len(mine))
        totals.append(round(mine["매출액"].sum() / 1_000_000, 1))
        medians.append(round(mine["영업이익률"].median(), 1))
    return pd.DataFrame({
        "연도": YEARS,
        "회사 수": counts,
        "매출액 합계(조 원)": totals,
        "영업이익률 중앙값(%)": medians,
    })


tr = trend(INDUSTRY)
print(tr.to_string(index=False))

fig, axes = plt.subplots(1, 3, figsize=(10, 3))      # 가로로 그림 세 칸
axes[0].plot(tr["연도"], tr["회사 수"], marker="o", color="#2a78d6")
axes[0].set_title("회사 수")
axes[0].set_ylim(bottom=0)                           # 세로축을 0에서 시작
axes[1].plot(tr["연도"], tr["매출액 합계(조 원)"], marker="o", color="#2a78d6")
axes[1].set_title("매출액 합계 (조 원)")
axes[1].set_ylim(bottom=0)
axes[2].plot(tr["연도"], tr["영업이익률 중앙값(%)"], marker="o", color="#eb6834")
axes[2].set_title("영업이익률 중앙값 (%)")
axes[2].axhline(0, color="gray", linewidth=0.8)      # 0 위치에 가로선
fig.suptitle(INDUSTRY + " 2021~2025")
plt.tight_layout()
plt.savefig("../내작업/w14_추이.png", dpi=150, bbox_inches="tight")
print("저장 완료: 내작업/w14_추이.png")
