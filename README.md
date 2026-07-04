# Australian ED Snapshot (2024–25)

AIHW **Emergency department care 2024–25** 공개 Excel에서 핵심 테이블 5개를 뽑아, **지리·시간·인구·결과** 관점의 ED 스냅샷을 Power BI와 executive memo로 정리하는 프로젝트입니다.

> **한 줄 스토리:** Emergency department demand and performance vary significantly across geography, time, and patient demographics in Australia.

## 빠른 시작

[`GETTING_STARTED.md`](GETTING_STARTED.md) Step 0부터 순서대로 진행하세요.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Excel을 data/raw/ 에 복사한 뒤 (Step 2~3):
python src/extract_ahs_tables.py
python src/reshape_for_powerbi.py
```

## 폴더 구조

```
au-ed-snapshot/          # 로컬 폴더명 wa-ed-demand → 원하면 rename
  data/
    raw/                 # emergency-department-care-2024-25.xlsx
    reference/           # ahs_tables.csv (추출 대상 정의)
    processed/           # Power BI가 읽는 long-format CSV
  src/
    extract_ahs_tables.py
    reshape_for_powerbi.py
  powerbi/               # au_ed_snapshot.pbix (직접 생성)
  docs/
    executive_memo.md
```

## 핵심 테이블 (AHS Excel)

| table_id | 시트 | 산출 CSV | 분석 축 |
|----------|------|----------|---------|
| 3.3 | Table 3.3 | `demand_by_remoteness_triage.csv` | 지리 (remoteness × triage) |
| 5.4 | Table 5.4 | `wait_by_remoteness_triage.csv` | 성능 (median wait) |
| 4.4 | Table 4.4 | `demand_by_dow_time.csv` | 시간 (요일 × 시간대) |
| 3.1 | Table 3.1 | `demand_by_age_sex_state.csv` | 인구 (연령 × 성별 × 주) |
| 4.13 | Table 4.13 | `outcome_by_status_state.csv` | 결과 (episode end status) |

## 데이터 출처

| 소스 | URL |
|------|-----|
| Emergency department care 2024–25 (Excel) | https://www.aihw.gov.au/reports-data/myhospitals/content/data-downloads |

## 알려진 한계

- **단일 회계연도** (2024–25); 3.3·5.4·4.4는 **전국** 집계 (주별 아님)
- 3.1·4.13만 **주/territory** 열 (WA 등) — 지리 스토리는 **remoteness(환자 거주지)** 기준
- 병원 단위·월별 grain 없음

## 라이선스 / 재현

- 원본은 AIHW 이용약관 준수. `data/raw/` 는 git에 포함하지 않을 수 있음.
