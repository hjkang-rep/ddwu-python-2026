# 발견 문장에 쓸 숫자를 한 화면에 출력: 합계와 회사 수, 중앙값과 평균, 적자 비율의 분모
import pandas as pd

FILE = "../data/상장사_재무_2021_2025.xlsx"
INDUSTRY = "의약품 제조업"   # 내 report.py와 같은 업종 이름으로 바꿈

info = pd.read_excel(FILE, sheet_name="회사정보", dtype={"종목코드": str})


def rows(year):
    """연도를 받아 그해 내 업종의 행만 돌려줌 (거르기는 report.py의 trend와 같음)"""
    df = pd.read_excel(FILE, sheet_name=year, dtype={"종목코드": str})
    df["영업이익률"] = df["영업이익"] / df["매출액"] * 100
    ok = df[(df["매출액"] > 0) & df["영업이익"].notna()]
    ok = ok.merge(info[["종목코드", "업종"]], on="종목코드")
    return ok[ok["업종"] == INDUSTRY]


def total(table):
    """표의 매출액 합계를 조 원으로 바꿔 돌려줌 (소수 한 자리)"""
    return round(table["매출액"].sum() / 1_000_000, 1)


old = rows("2021")
new = rows("2025")
same_old = old[old["종목코드"].isin(new["종목코드"])]   # 2021년 행 중 2025년에도 있는 회사
same_new = new[new["종목코드"].isin(old["종목코드"])]   # 2025년 행 중 2021년에도 있는 회사
loss_old = (old["영업이익"] < 0).sum()                 # 적자 회사 수 (True의 개수)
loss_new = (new["영업이익"] < 0).sum()

print(INDUSTRY)
print("[1] 회사 수와 매출액 합계")
print("    2021년:", len(old), "곳,", total(old), "조 원")
print("    2025년:", len(new), "곳,", total(new), "조 원")
print("    두 해 모두 있는", len(same_new), "곳:", total(same_old), "->", total(same_new), "조 원")
print("[2] 2025년 영업이익률")
print("    중앙값:", round(new["영업이익률"].median(), 1), "%")
print("    평균:", round(new["영업이익률"].mean(), 1), "%")
print("[3] 적자 회사(영업이익이 0보다 작은 회사)")
print("    2021년:", len(old), "곳 중", loss_old, "곳 =", round(loss_old / len(old) * 100, 1), "%")
print("    2025년:", len(new), "곳 중", loss_new, "곳 =", round(loss_new / len(new) * 100, 1), "%")
