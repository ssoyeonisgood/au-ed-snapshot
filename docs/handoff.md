# Handoff — Australian ED Snapshot

**Date:** 2026-07-02  
**Repo:** `/home/soyeon/au-ed-snapshot` (이전 이름 `wa-ed-demand`)  
**User intent:** 직접 구현하며 진행; 가이드 + 기본 세팅만 에이전트가 제공.

---

## 한 줄 요약

호주 AIHW **Emergency department care 2024–25** Excel 5테이블로 **지리·시간·인구·결과** ED 스냅샷을 만들 프로젝트. 기본 폴더·스크립트 스켈레톤·가이드는 준비됨. **다음 작업은 `extract_ahs_tables.py` 구현 (GETTING_STARTED Step 2).**

---

## 프로젝트 방향 변경 (중요)

| 단계 | 스코프 |
|------|--------|
| **초기** | WA metro vs regional, MyHospitals 병원×FY API, `hospital_metro_regional.csv` |
| **최종 (현재)** | **Australian ED Snapshot** — AHS Excel 5테이블, 전국 remoteness + 주별 WA 하이라이트 |

**한 줄 스토리:**  
*Emergency department demand and performance vary significantly across geography, time, and patient demographics in Australia.*

상세 계획: [`/home/soyeon/.cursor/plans/wa_ed_demand_snapshot_8ea8e515.plan.md`](/home/soyeon/.cursor/plans/wa_ed_demand_snapshot_8ea8e515.plan.md) (frontmatter·본문 모두 Australian ED Snapshot으로 갱신됨)

---

## 핵심 테이블 (사용자·에이전트 합의)

| table_id | 시트 | 산출 CSV | scope | 역할 |
|----------|------|----------|-------|------|
| 3.3 | Table 3.3 | `demand_by_remoteness_triage.csv` | national | triage × remoteness (수요·격차) |
| 5.4 | Table 5.4 | `wait_by_remoteness_triage.csv` | national | median wait × remoteness (성능) |
| 4.4 | Table 4.4 | `demand_by_dow_time.csv` | national | 요일 × 시간대 (운영 패턴) |
| 3.1 | Table 3.1 | `demand_by_age_sex_state.csv` | states | age × sex × 주 (WA 열 있음) |
| 4.13 | Table 4.13 | `outcome_by_status_state.csv` | states | episode end status × 주 |

설정 파일: `data/reference/ahs_tables.csv`

**데이터 한계 (memo·README에 명시):**
- 단일 FY **2024–25**
- 3.3 / 5.4 / 4.4는 **전국** 집계 (WA만 분리 불가); remoteness는 **환자 거주지** 기준
- 병원 단위·월별 grain 없음

---

## 완료된 작업

- [x] 프로젝트 기본 세팅 (venv는 사용자 환경에서 `python3-venv` 필요할 수 있음)
- [x] 방향 전환 후 README, GETTING_STARTED, executive_memo 스켈레톤 갱신
- [x] 스크립트 교체: `extract_ahs_tables.py`, `reshape_for_powerbi.py` (TODO 스켈레톤)
- [x] 구 스크립트·`hospital_metro_regional.csv` 삭제
- [x] Raw Excel 복사: `data/raw/emergency-department-care-2024-25.xlsx`
- [x] Step 1 가이드 제공 (Excel grain, 테이블별 전국 vs 주별)
- [x] (탐색만) MyHospitals API — WA 28병원, FY×triage; **현재 스코프에서는 미사용**

## 미완료 (다음 세션)

- [ ] `extract_ahs_tables.py` — 5시트 wide → long, `data/processed/*.csv` 5개
- [ ] `reshape_for_powerbi.py` — 검증 통과
- [ ] Power BI tracer bullet → `powerbi/au_ed_snapshot.pbix`
- [ ] 탐색 분석 + `docs/executive_memo.md` 작성
- [ ] Plan todos 전부 `pending`

---

## 저장소 구조

```
au-ed-snapshot/
  data/raw/emergency-department-care-2024-25.xlsx   # 있음
  data/reference/ahs_tables.csv
  data/processed/                                   # .gitkeep만 (CSV 없음)
  src/extract_ahs_tables.py                         # 스켈레톤
  src/reshape_for_powerbi.py
  docs/executive_memo.md                            # 스켈레톤
  GETTING_STARTED.md                                # Step 0~6
  README.md
  requirements.txt                                  # pandas, openpyxl
  powerbi/                                          # .pbix 없음
```

---

## 사용자 환경 메모

- OS: WSL2 Linux
- `python3` 사용 (`python` 명령 없을 수 있음)
- venv: `python3.10-venv` 패키지 없으면 `apt install python3.10-venv`
- Excel 원본 경로 (Windows): `c:\Users\rnstk\Downloads\Emergency-department-care-2024-25.xlsx` — 이미 `data/raw/`에 복사됨

---

## 다음 세션 권장 순서

1. **GETTING_STARTED.md Step 2** — `extract_ahs_tables.py` 구현  
   - 시트별 헤더 행 수동 확인 (`header=None`, 상위 15행 출력)  
   - Table 3.3: `Presentations` measure 블록만 먼저 추출해도 됨  
2. Step 3 — Power BI에 `demand_by_remoteness_triage.csv` 연결, remoteness 막대 1개 (tracer bullet)  
3. Step 4~6 — 분석, 2페이지 대시보드, memo

**사용자 선호:** 스스로 구현; 막히면 **스텝 번호 + 에러**만 주고 힌트 요청. 코드 전면 대행 지양.

---

## 참고 문서 (중복 없이 경로만)

| 문서 | 경로 |
|------|------|
| 실행 가이드 | `GETTING_STARTED.md` |
| 프로젝트 개요 | `README.md` |
| 계획 (todos) | `/home/soyeon/.cursor/plans/wa_ed_demand_snapshot_8ea8e515.plan.md` |
| Memo 템플릿 | `docs/executive_memo.md` |
| 테이블 매핑 | `data/reference/ahs_tables.csv` |

---

## Suggested skills

다음 에이전트가 invoke 하면 좋은 스킬:

| 스킬 | 용도 |
|------|------|
| **tdd** (`/home/soyeon/.claude/skills/tdd/SKILL.md`) | `extract_ahs_tables.py` 시트별 파서를 테스트 먼저 작성할 때 |
| **diagnosing-bugs** (`/home/soyeon/.claude/skills/diagnosing-bugs/SKILL.md`) | Excel 헤더·pandas 파싱 오류 디버깅 |
| **canvas** (`/home/soyeon/.cursor/skills-cursor/canvas/SKILL.md`) | 탐색 결과·Power BI용 인사이트를 표/차트로 정리해 보여줄 때 |
| **frontend-design** (`/home/soyeon/.cursor/skills/frontend-design/SKILL.md`) | Power BI 대시보드 레이아웃·시각 스토리텔링 참고 (웹 UI 아님) |

**invoke 비권장 (이번 스코프):** `sdk`, MyHospitals API fetch, `split-to-prs` (아직 커밋/PR 단계 아님)

---

## 대화에서 버려진 맥락 (참고만)

- **MyHospitals API** (`MYH-ED`): WA 28병원, FY×triage 5행, pagination ~23회; 서버 WA 필터 없음 → 클라이언트 필터 필요. **현재 프로젝트 스코프 밖.**
- **AHS Excel 전체** 57시트 — 주 단위 집계 다수; 병원명 없음. 사용자가 고른 5테이블 조합으로 스토리 확정.
