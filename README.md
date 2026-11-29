# 파이썬을 활용한 프로그래밍 기초 실습 저장소

동덕여자대학교 2026학년도 2학기 「파이썬을 활용한 프로그래밍 기초」 실습용 저장소입니다.

## 여는 법 (GitHub Codespaces)

1. GitHub에 로그인합니다.
2. 이 페이지 위쪽의 초록색 **Code** 단추 → **Codespaces** 탭 → **Create codespace on main**을 누릅니다.
3. 2~3분 기다리면 브라우저 안에 VS Code가 열립니다. 파이썬 3.13과 pandas · openpyxl · matplotlib · pillow가 설치되어 있습니다.
4. 다음 수업부터는 <https://github.com/codespaces> 에서 만들어 둔 codespace를 눌러 엽니다. 새로 만들지 않습니다.

## 폴더

| 경로 | 내용 |
|---|---|
| `data/상장사_재무_2021_2025.xlsx` | 상장사 재무 엑셀 (시트 7개: 설명 · 회사정보 · 2021~2025, 금액은 백만 원) |
| `data/상장사_재무_원자료_2025.xlsx` | 공시 원자료 (시트 2개: 설명 · 원자료, 유가증권시장 821곳, 금액은 쉼표가 있는 원 단위 문자열) |
| `data/fonts/` | 그래프의 한글 표시에 쓰는 나눔고딕 폰트와 라이선스 안내(`OFL.txt`) |
| `week09/` | 9주차 실습 파일 (`매출대장_9월.xlsx`, 예제 코드 `p01`~`p11`, `practice.py`) |
| `week10/` | 10주차 예제 코드 (`p01_read.py` ~ `p16_years.py`) |
| `week11/` | 11주차 예제 코드 (`p01_read_raw.py` ~ `p09_compare.py`: 원자료 정리, `p10_first_line.py` ~ `p21_holding.py`: 그래프) |
| `week12/` | 12주차 수업 코드 `m1_calc.py`(영업이익률 열 만들기) · `m2_filter.py`(나눗셈이 이상한 행 거르기) · `m3_rank.py`(내 업종 영업이익률 상위 5개를 `내작업/w12_내업종.xlsx`로 저장) · `find_industry.py`(회사 이름으로 업종 이름 찾기). 더 볼 예제: `p01_new_column.py` ~ `p11_rank.py`(재무 지표 계산), `p12_to_excel.py` ~ `p21_check_report.py`(openpyxl 엑셀 보고서) |
| `week13/` | 13주차 수업 코드 `f1_function.py`(함수 top5 정의와 부르기) · `f2_three.py`(함수를 세 번 불러 시트 세 장짜리 `내작업/w13_세업종.xlsx` 저장) · `s1_summary.py`(업종 요약 함수 summary) · `report.py`(함수 두 개로 시트 두 장짜리 `내작업/w13_보고서.xlsx` 저장) |
| `week14/` | 14주차 수업 코드 `t1_years.py`(연도 시트 다섯 장을 반복문으로 읽어 해마다 회사 수 · 매출액 합계 · 영업이익률 중앙값 출력) · `t2_trend.py`(같은 계산을 함수 trend로, 5행 추이 표를 돌려줌) · `t3_chart.py`(추이 꺾은선 그림 `내작업/w14_추이.png` 저장) · `report.py`(함수 세 개로 시트 세 장짜리 `내작업/w14_보고서.xlsx`와 추이 그림 저장) |
| `내작업/` | 여러분이 만든 파일을 두는 곳 |

## 실행

파일을 열고 오른쪽 위 실행 단추(▷)를 누르거나, 터미널에서 `cd week09` 뒤 `python p01_read.py`를 실행합니다.

그래프 예제는 그림을 `내작업/` 폴더에 PNG 파일로 저장합니다. 실행 단추로 돌리면 `plt.show()`의 창은 뜨지 않으므로, 탐색기에서 저장된 파일을 눌러 봅니다.

엑셀 보고서 예제(`week12/p12` ~ `p21`)는 결과를 `내작업/` 폴더에 `.xlsx`로 저장합니다. 값은 탐색기에서 파일을 눌러 볼 수 있고, 열 너비 · 색 · 표시 형식 · 그림은 파일을 오른쪽 클릭 → Download로 내려받아 엑셀에서 확인합니다. `p15` · `p16`은 앞 번호 예제가 만든 파일을 열므로 번호 순서대로 실행합니다(`p14` → `p15` → `p16`, `p17` → `p18` → `p19`, `p20` → `p21`). 엑셀 파일에 그림을 넣는 `openpyxl.drawing.image.Image`는 pillow를 씁니다. 예전에 만든 codespace에도 matplotlib과 함께 이미 설치되어 있습니다.

## 설치된 도구 (codespace를 만들 때 자동 설치)

| 확장 | 하는 일 |
|---|---|
| Python · Pylance | 실행 단추, 자동 완성, 함수 설명 |
| Python Debugger | 멈출 곳을 찍고 한 줄씩 실행하며 변수 값 확인 |
| Ruff | 정의하지 않은 이름 같은 실수를 실행 전에 표시 |
| Error Lens | 오류 메시지를 줄 옆에 표시 |
| Jupyter · Data Wrangler | 노트북 실행, 데이터프레임 · CSV를 표로 보고 거르기 · 정렬을 pandas 코드로 |
| Spreadsheet Viewer | `.xlsx` 파일을 VS Code 안에서 보기 |
| Rainbow CSV | CSV 열 색 구분 |
| GitHub Copilot Chat · Codex | AI에게 질문, 코드 설명 · 작성 |

이미 만든 codespace에 새 확장이 없으면 `F1` → **Codespaces: Rebuild Container**를 실행합니다(내 파일은 남음).

## AI 도구

- **GitHub Copilot Chat**: GitHub 로그인만으로 바로 쓸 수 있습니다. 학생 인증을 하면 무료입니다.
- **Codex(OpenAI)**: 확장이 미리 설치되어 있습니다. 화면 **오른쪽 사이드바**(Copilot Chat과 같은 자리)에 Codex 탭으로 뜹니다. 안 보이면 `Ctrl+Shift+P` → **Open Codex Sidebar**를 실행합니다. 처음 한 번 **본인의 ChatGPT 계정**으로 로그인합니다(기기 코드 로그인 권장). 로그인 정보는 내 codespace 안에 남으므로 다음 수업에 다시 로그인하지 않아도 됩니다. 로그인 정보는 다른 사람과 공유하지 않습니다.

## 새 주차 파일 받기

터미널에서 `git pull`을 실행합니다. 여러분의 파일은 `내작업/` 폴더에 두면 새 파일을 받을 때 섞이지 않습니다.

## 데이터

`week09/매출대장_9월.xlsx`는 수업용으로 만든 가상 자료입니다.

`data/상장사_재무_2021_2025.xlsx`는 실제 공시 자료입니다. 재무 항목은 금융감독원 전자공시 OpenDART의 다중회사 주요계정(사업보고서, 2021~2025 사업연도), 회사정보(시장 · 업종 · 주요제품 · 상장일 · 결산월 · 지역)는 한국거래소 KIND 상장법인목록에서 2026년 11월 1일에 받았습니다. 회사 · 연도마다 연결재무제표가 있으면 연결, 없으면 별도 값이며, 금액 단위는 백만 원입니다.

`data/상장사_재무_원자료_2025.xlsx`는 같은 OpenDART 자료의 2025 사업연도 응답을 고치지 않고 이어 붙인 정리 연습용 파일입니다. 유가증권시장 821곳만 들어 있고, 응답에 없는 회사 이름만 한국거래소 상장법인목록에서 `회사명` 열로 붙였습니다. 금액은 쉼표가 있는 원 단위 문자열이고, 금액이 없는 칸은 하이픈(-) 한 글자입니다.

`data/fonts/NanumGothic.ttf`는 SIL Open Font License 1.1로 배포되는 나눔고딕입니다. 라이선스 전문은 같은 폴더의 `OFL.txt`에 있습니다.
