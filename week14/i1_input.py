# 업종 이름을 키보드로 받아 2025년의 회사 수와 영업이익률 중앙값을 출력함
import pandas as pd

FILE = "../data/상장사_재무_2021_2025.xlsx"
df = pd.read_excel(FILE, sheet_name="2025", dtype={"종목코드": str})
info = pd.read_excel(FILE, sheet_name="회사정보", dtype={"종목코드": str})
df["영업이익률"] = df["영업이익"] / df["매출액"] * 100
ok = df[(df["매출액"] > 0) & df["영업이익"].notna()]
ok = ok.merge(info[["종목코드", "업종"]], on="종목코드")

industry = input("업종 이름: ")
print("받은 글자: [" + industry + "]", len(industry), "글자")
mine = ok[ok["업종"] == industry]
print("회사 수:", len(mine))
print("영업이익률 중앙값:", round(mine["영업이익률"].median(), 1))
