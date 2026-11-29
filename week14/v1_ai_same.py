# AI가 준 코드의 예(수업용으로 만듦): 2021년에도 있던 회사만의 2025년 매출액 합계
import pandas as pd

FILE = "../data/상장사_재무_2021_2025.xlsx"
INDUSTRY = "의약품 제조업"

info = pd.read_excel(FILE, sheet_name="회사정보", dtype={"종목코드": str})
df25 = pd.read_excel(FILE, sheet_name="2025", dtype={"종목코드": str})
df21 = pd.read_excel(FILE, sheet_name="2021")

ok25 = df25[(df25["매출액"] > 0) & df25["영업이익"].notna()]
ok21 = df21[(df21["매출액"] > 0) & df21["영업이익"].notna()]
mine = ok25.merge(info[["종목코드", "업종"]], on="종목코드")
mine = mine[mine["업종"] == INDUSTRY]

same = mine[mine["종목코드"].isin(ok21["종목코드"])]
print("2021년에도 있던 회사:", len(same), "곳")
print("그 회사들의 2025년 매출액 합계:", round(same["매출액"].sum() / 1_000_000, 1), "조 원")
