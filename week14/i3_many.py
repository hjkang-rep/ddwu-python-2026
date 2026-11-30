# 업종 여러 개를 반복문으로 요약해 한 표로 모으고 엑셀로 저장함
import pandas as pd

FILE = "../data/상장사_재무_2021_2025.xlsx"
df = pd.read_excel(FILE, sheet_name="2025", dtype={"종목코드": str})
info = pd.read_excel(FILE, sheet_name="회사정보", dtype={"종목코드": str})
df["영업이익률"] = df["영업이익"] / df["매출액"] * 100
ok = df[(df["매출액"] > 0) & df["영업이익"].notna()]
ok = ok.merge(info[["종목코드", "업종"]], on="종목코드")
pd.set_option("display.unicode.east_asian_width", True)


def summary(industry):
    """업종 이름을 받아 회사 수 · 영업이익률 중앙값 · 적자 회사 비율을 1행 표로 돌려줌 (2025년)"""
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


my_list = ["의약품 제조업", "반도체 제조업", "자동차 신품 부품 제조업"]
rows = []                            # 1행 표를 모을 빈 리스트
for industry in my_list:
    rows.append(summary(industry))   # 한 바퀴에 1행 표 하나가 붙음
print("모은 표의 개수:", len(rows))
table = pd.concat(rows, ignore_index=True)
table = table.sort_values("영업이익률 중앙값(%)", ascending=False)
print(table.to_string(index=False))
table.to_excel("../내작업/w14_비교.xlsx", index=False)
print("저장 완료: 내작업/w14_비교.xlsx")
