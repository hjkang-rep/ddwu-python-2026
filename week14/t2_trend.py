# 2단계: 1단계의 반복문을 함수 trend 로 묶음. 업종 이름을 받아 다섯 해의 추이 표(5행 4열)를 돌려줌
import pandas as pd

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.float_format", "{:,.1f}".format)
FILE = "../data/상장사_재무_2021_2025.xlsx"
YEARS = ["2021", "2022", "2023", "2024", "2025"]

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


tr = trend("의약품 제조업")      # 함수 부르기: 돌려준 표를 tr 에 담음
print(tr.to_string(index=False))
