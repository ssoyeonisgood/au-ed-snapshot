# 시작 가이드 — Australian ED Snapshot

목표 한 문장:

> **Emergency department demand and performance vary significantly across geography, time, and patient demographics in Australia (2024–25 public data).**

각 스텝을 **직접** 완료한 뒤 다음으로 넘어가세요.

---

## Step 0 — 환경 세팅 (~15분)

```bash
cd /home/soyeon/wa-ed-demand   # 원하면 폴더명 au-ed-snapshot 으로 rename
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**완료 체크:** `python3 -c "import pandas, openpyxl; print('ok')"`

---

## Step 1 — Excel 확보 + 테이블 이해 (~1시간)

**할 일**

1. [Data downloads](https://www.aihw.gov.au/reports-data/myhospitals/content/data-downloads) → **Emergency department care 2024–25** Excel 다운로드
2. `data/raw/emergency-department-care-2024-25.xlsx` 로 복사
3. Contents 시트에서 **5개 테이블** 열어보기 (`data/reference/ahs_tables.csv` 참고)
4. 각 테이블 grain 메모:
   - 3.3, 5.4 → **전국** × remoteness × triage
   - 4.4 → **전국** × 요일 × 시간대
   - 3.1, 4.13 → **주별** × age/sex 또는 outcome status

**완료 체크**

- [ ] 5개 시트를 직접 열어봄
- [ ] “전국 vs 주별” 차이를 이해함
- [ ] Tier A 질문 3개 메모 (아래 예시 참고)

**Tier A 질문 예시**

1. Remoteness에 따라 presentation **규모·rate** 격차는? (3.3)
2. 같은 triage에서 **median wait**가 remoteness마다 다른가? (5.4)
3. 요일·시간대 **수요 피크**는 언제인가? (4.4)

**Tier B:** WA vs 다른 주 — age/sex (3.1), outcome mix (4.13)

---

## Step 2 — `extract_ahs_tables.py` 구현 (Week 1)

**할 일**

1. 시트별 **헤더 행** 찾기 (`pd.read_excel(..., header=None)` 후 탐색)
2. wide → **long format** (예: `remoteness`, `triage`, `value`, `measure`)
3. `data/processed/*.csv` 5개 출력 (`ahs_tables.csv`의 `output_file` 이름 따르기)

**완료 체크**

```bash
python src/extract_ahs_tables.py
ls data/processed/
# demand_by_remoteness_triage.csv 등 5개
```

**힌트:** Table 3.3은 `Measure`가 Presentations / rate 등 여러 블록 — `Presentations` 행만 먼저 추출해도 됨.

---

## Step 3 — Tracer bullet + Power BI 연결 (Week 1 끝)

**할 일**

1. `python src/reshape_for_powerbi.py` 로 행 수 검증
2. Power BI → `demand_by_remoteness_triage.csv` 연결
3. **막대 차트 1개:** remoteness별 total presentations

**완료 체크:** Power BI에서 차트 1개가 그려지면 end-to-end 완료.

`powerbi/au_ed_snapshot.pbix` 는 Desktop에서 직접 생성.

---

## Step 4 — 탐색 분석 (Week 2)

1. 3.3 + 5.4: demand vs wait **격차** (remoteness, triage)
2. 4.4: heatmap 후보 (요일 × 시간)
3. 3.1 + 4.13: **WA 열** vs NSW/Vic 비교
4. `docs/executive_memo.md` bullet 5~7개 초안

---

## Step 5 — Power BI 1~2페이지 (Week 3)

| 페이지 | 차트 |
|--------|------|
| **Who & Where** | 3.3 stacked bar, 5.4 line/bar, 3.1 WA age (선택) |
| **When & Outcome** | 4.4 heatmap, 4.13 WA outcome % |

슬라이서 2개 이하 (triage, remoteness 또는 state).  
DAX 예: `Total Presentations = SUM(...)`, `WA Share = CALCULATE(..., state="WA")` (3.1/4.13용)

---

## Step 6 — Executive memo + README (Week 4)

1. `docs/executive_memo.md` 1페이지
2. README 한계·재현 명령 보강

**DoD**

- [ ] `python src/extract_ahs_tables.py` 로 processed 5개 재생성
- [ ] Power BI 2페이지에 스토리
- [ ] Executive memo 1페이지

---

## 막힐 때

| 상황 | 대응 |
|------|------|
| 시트 헤더가 애매함 | `header=None`으로 15행 출력 후 눈으로 확인 |
| rate vs count 섞임 | `measure` 컬럼으로 구분 |
| 전국/주 혼동 | CSV에 `scope` 컬럼 추가 (reference 설정 참고) |

질문할 때: **스텝 번호 + 에러 메시지**만 보내주세요.
