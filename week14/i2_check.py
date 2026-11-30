# 업종 이름이 목록에 없으면 보고서를 만들지 않고, 그 글자가 들어간 업종 이름을 보여 줌
import pandas as pd

FILE = "../data/상장사_재무_2021_2025.xlsx"
df = pd.read_excel(FILE, sheet_name="2025", dtype={"종목코드": str})
info = pd.read_excel(FILE, sheet_name="회사정보", dtype={"종목코드": str})
df["영업이익률"] = df["영업이익"] / df["매출액"] * 100
ok = df[(df["매출액"] > 0) & df["영업이익"].notna()]
ok = ok.merge(info[["종목코드", "업종"]], on="종목코드")
names = sorted(ok["업종"].unique())   # 업종 이름의 리스트 (가나다순)


def similar(word):
    """글자 word가 들어간 업종 이름을 리스트로 돌려줌"""
    found = []
    for name in names:
        if word in name:
            found.append(name)
    return found


industry = input("업종 이름: ").strip()
if industry in names:
    mine = ok[ok["업종"] == industry]
    print(industry, "회사 수:", len(mine))
else:
    print("목록에 없는 이름:", industry)
    print("이 글자가 들어간 업종:", similar(industry))
