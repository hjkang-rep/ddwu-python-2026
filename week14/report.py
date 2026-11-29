# 내 업종 보고서: 함수 세 개(summary, top5, trend)로 시트 세 장짜리 엑셀과 추이 그림을 만듦
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

font_manager.fontManager.addfont("../data/fonts/NanumGothic.ttf")
plt.rcParams["font.family"] = "NanumGothic"
plt.rcParams["axes.unicode_minus"] = False
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.float_format", "{:,.1f}".format)
FILE = "../data/상장사_재무_2021_2025.xlsx"
YEARS = ["2021", "2022", "2023", "2024", "2025"]
INDUSTRY = "의약품 제조업"   # 여기만 바꿈. 정확한 이름은 week12/find_industry.py로 찾음

# 준비: 2025년 표 ok (summary, top5 가 씀)
df = pd.read_excel(FILE, sheet_name="2025", dtype={"종목코드": str})
info = pd.read_excel(FILE, sheet_name="회사정보", dtype={"종목코드": str})
df["영업이익률"] = df["영업이익"] / df["매출액"] * 100
ok = df[(df["매출액"] > 0) & df["영업이익"].notna()]
ok = ok.merge(info[["종목코드", "업종"]], on="종목코드")


def summary(industry):
    """업종 이름을 받아 회사 수 · 영업이익률 중앙값 · 적자 회사 비율을 표로 돌려줌 (2025년)"""
    mine = ok[ok["업종"] == industry]
    n = len(mine)
    median = mine["영업이익률"].median()
    loss = (mine["영업이익"] < 0).sum() / n * 100
    return pd.DataFrame({
        "업종": [industry],
        "회사 수": [n],
        "영업이익률 중앙값(%)": [round(median, 1)],
        "적자 회사 비율(%)": [round(loss, 1)],
    })


def top5(industry):
    """업종 이름을 받아 영업이익률 상위 5개 회사 표를 돌려줌 (2025년)"""
    mine = ok[ok["업종"] == industry]
    top = mine.sort_values("영업이익률", ascending=False).head(5)
    return top[["회사명", "매출액", "영업이익", "영업이익률"]].round(1)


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


s = summary(INDUSTRY)
t = top5(INDUSTRY)
tr = trend(INDUSTRY)
print(INDUSTRY)
print(s.to_string(index=False))
print(t.to_string(index=False))
print(tr.to_string(index=False))

writer = pd.ExcelWriter("../내작업/w14_보고서.xlsx")
s.to_excel(writer, sheet_name="요약", index=False)
t.to_excel(writer, sheet_name="상위5", index=False)
tr.to_excel(writer, sheet_name="추이", index=False)
writer.close()
print("저장 완료: 내작업/w14_보고서.xlsx")

fig, axes = plt.subplots(1, 3, figsize=(10, 3))
axes[0].plot(tr["연도"], tr["회사 수"], marker="o", color="#2a78d6")
axes[0].set_title("회사 수")
axes[0].set_ylim(bottom=0)
axes[1].plot(tr["연도"], tr["매출액 합계(조 원)"], marker="o", color="#2a78d6")
axes[1].set_title("매출액 합계 (조 원)")
axes[1].set_ylim(bottom=0)
axes[2].plot(tr["연도"], tr["영업이익률 중앙값(%)"], marker="o", color="#eb6834")
axes[2].set_title("영업이익률 중앙값 (%)")
axes[2].axhline(0, color="gray", linewidth=0.8)
fig.suptitle(INDUSTRY + " 2021~2025")
plt.tight_layout()
plt.savefig("../내작업/w14_추이.png", dpi=150, bbox_inches="tight")
print("저장 완료: 내작업/w14_추이.png")
