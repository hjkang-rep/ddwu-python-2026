# 1단계: 연도 시트 다섯 장을 반복문으로 읽어, 해마다 한 업종의 숫자 세 개를 출력 (금액 단위는 백만 원)
import pandas as pd

FILE = "../data/상장사_재무_2021_2025.xlsx"
INDUSTRY = "의약품 제조업"
YEARS = ["2021", "2022", "2023", "2024", "2025"]   # 시트 이름 다섯 개

info = pd.read_excel(FILE, sheet_name="회사정보", dtype={"종목코드": str})

print("연도 회사수 매출액합계(조원) 영업이익률중앙값(%)")
for year in YEARS:
    df = pd.read_excel(FILE, sheet_name=year, dtype={"종목코드": str})   # 그해 시트 하나
    df["영업이익률"] = df["영업이익"] / df["매출액"] * 100
    ok = df[(df["매출액"] > 0) & df["영업이익"].notna()]
    ok = ok.merge(info[["종목코드", "업종"]], on="종목코드")
    mine = ok[ok["업종"] == INDUSTRY]
    n = len(mine)
    total = round(mine["매출액"].sum() / 1_000_000, 1)    # 백만 원 -> 조 원
    median = round(mine["영업이익률"].median(), 1)
    print(year, n, total, median)
