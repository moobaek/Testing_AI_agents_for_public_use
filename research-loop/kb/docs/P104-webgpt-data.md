---
id: P104-webgpt-data
question_id: P104
domain: common-engine
source: webgpt-data
title: 석고 가습 뒤 탈착 시 수분 이력의 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 첫 가습 종료점 이외 탈착·열결합 미검증
---
# P104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P104 보완 연구 보고서 — 습도 반전 이후 석고 탈습: 공개 데이터, 벤치마크, 오픈소스 및 재현 계약

조사일: 2026-11-29 (한국시간). Deep Research 미사용. 일반 웹 검색과 GitHub 플러그인으로 조사하였다.

## 0. 결론: 어떤 증거를 재사용할 수 있는가

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md (열람 blob SHA f9c8b49af5f4a7a0bccbbcf426fbb80f547f31df)를 먼저 확인했다. 그 보고서에는 Saskatchewan의 Michael 학위논문과 James 등의 공동시험, NORDTEST, Cascione 등의 주기 실험, 이력 접선식 및 단일 주기 Python 비교가 이미 포함되어 있다. 여기서는 그 설명과 계산을 되풀이하지 않고, 새 데이터 원문, 파일 목록, 권리, 독립적인 재현 대상 및 검증 도구에 집중한다. 기존 보고서가 발견한 데이터는 새로운 증거를 대체하지 못할 경우에만 참조한다.

**가장 중요한 새로운 자료는 세 가지이다.**

1. **NRC의 서로 다른 탈습 시작 RH를 가진 정량 표**: Kumaran, Mukhopadhyaya, Normandin (2006), Journal of ASTM International 3(10), 1–9, Table 5. 동일 33% RH에서 시작 이력이 다른 세 집단의 평형 함수율이 0.0120, 0.00548, 0.00465 kg/kg이다. 이력 없는 단일 상태식이 놓치는 차이를 독립적으로 시험할 수 있다. https://doi.org/10.1520/JAI100265 ; NRC 원고 공개 사본 https://web.mit.edu/parmstr/Public/NRCan/nrcc48382.pdf
2. **KU Leuven의 실제 XLSX 실험 자료**: Dang, Janssen, Roels (2024), Building Simulation 17, 1893–1907; Zenodo v1, 두 XLSX, 총 2.4 MB. 재료 물성, 경계·표면전달계수, 온도·RH·열유속·수분 질량을 제공한다고 명시한다. 석고가 아닌 벽체이므로 석고 이력 검증은 불가능하지만 공통 엔진의 연성 전달과 자료 처리 검증에 유용하다. https://doi.org/10.1007/s12273-024-1176-8 ; https://zenodo.org/records/10998834
3. **실행 가능한 참조 해석기·시험 입력**: OpenHAM(C++, GPL-3.0), hamopy(Python, LGPL-3.0). 각각 EN 15026 및 HAMSTAD 계열의 수치 검증에 쓸 수 있는 자료가 코드 저장소에 있다. 실험 정답이 아니라 독립 수치 구현이다. https://github.com/ghorwin/OpenHAM ; https://github.com/srouchier/hamopy

**최종 판정:** 경화 석고의 다회 RH 반전 실험에서 시편 질량, 실제 공기 T/RH, 제품 내부 T를 동일 시간 기준으로 제공하며 재사용권까지 확인된 기계판독 원자료는 이번 추가 조사에서도 **not found**. 공개 PDF 표, 공개 그림, 다른 다공질 재료의 XLSX, 수치 벤치마크를 구분하여 등록해야 한다. 서로 다른 자료의 질량과 온도를 결합하여 하나의 동일 시편 실측이라고 주장하지 않는다. 공개자료에 맞는 일부 물성·코드의 단위시험을 확보할 수는 있지만 독립적인 석고 다주기 열·수분 예측 정확도 합격으로 승격하지 않는다.

| 증거 유형 | 이번 조사 판정 | 검증할 수 있는 것 | 검증할 수 없는 것 |
|---|---|---|---|
| 독립 평형 반전 표 | NRC 2006: 확인 | 시작 이력에 따른 최종 함수율, 건량 정의 민감도 | 실제 주기 질량 드리프트·제품 온도 극값 |
| 석고의 2주기 실험 | Lim & Maskell 2021: 그림/요약표 확인 | 공기 T/RH와 질량 응답·시간 지연 | 동기화된 제품 내부 온도 원자료 |
| 석고 단일 주기 실험 | 기존 Saskatchewan Appendix B: 표 확인 | 질량과 내부 온도 같은 시험의 단일 주기 | 장기 중첩 반전 및 다주기 드리프트 |
| 다변량 실험 파일 | KU Leuven 2024: 파일 목록 확인 | 일반 열·수분 전달과 센서 데이터 파이프라인 | 석고 고유 흡탈습 계수 |
| 수치 벤치마크/코드 | HAMSTAD, OpenHAM, hamopy: 확인 | 보존·경계·수치 수렴·다른 구현과 일치 | 실제 물성의 정확성, 공정 예측 인증 |
| 직접 해당하는 공개 대회 | not found | — | — |

프로젝트 내부 상태는 제공된 02-COMMON-ENGINE-BRIEF.md의 2026-11-23 감사와 11-28 정리 기준을 따른다. 내부 37점 석고 비교와 65/100, 불확도 4/10, 독립 실험 정확도 인정 없음은 외부 연구 결과가 아니다. 37점 원자료의 정확한 DOI, 제품 로트, NRC 자료와의 중복 여부, 생산 엔진 코드의 동일성은 not found. 따라서 기존 점수를 변경하지 않는다.

## 1. 관측량과 데이터 사용 계약

### 1.1 예측 문제

대상은 경화된 석고판/플라스터의 수증기 흡탈습이다. 초기 슬러리 건조, 소성, 석고 결정수 탈수, 재수화, 물에 젖은 시료, 첨가제 반응은 별개의 모델 영역으로 본다. NRC 2006은 건조 방법과 초기 상태가 실측 평형 함수율에 영향을 미치는 문제 및 일부 석고판의 포화 과정에서 손상되는 문제를 직접 보고했다. https://doi.org/10.1520/JAI100265 ; https://web.mit.edu/parmstr/Public/NRCan/nrcc48382.pdf

다음은 공통 엔진의 데이터 계약으로 제안하는 정의이다. 평형 함수율 기준은 ISO 12571:2021 (제3판), §3 및 NRC 2006의 건량 기준과 맞춘다. https://www.iso.org/standard/79595.html ; https://doi.org/10.1520/JAI100265

$$
u(t)=\frac{m(t)-m_d}{m_d}, \qquad
w(\mathbf x,t)=\rho_d u(\mathbf x,t), \qquad
\Delta m_A(t)=\frac{m(t)-m(t_0)}{A}.
$$

- m: 시편 총 질량(kg), m_d: 합의된 건조 기준 질량(kg), u: 건량 기준 수분율(kg/kg), w: 겉보기 체적당 교환 수분(kg/m³), ρ_d: 건조 겉보기 밀도(kg/m³), A: 노출 면적(m²).
- Δm_A는 kg/m²이며 g/m²로 표시할 때 1000을 곱한다. 총 질량 변화와 건량 기준 수분율, 면적당 질량을 섞지 않는다.
- φ=RH/100은 분율(0–1), p_v=φ p_sat(T)는 수증기 분압(Pa), T는 K, 표시 온도는 °C. 포화압 정의와 식은 ASHRAE Handbook—Fundamentals 2017, SI, Chapter 1 Psychrometrics를 사용한다. https://handbook.ashrae.org/handbooks/f17/si/F17_Ch01/f17_ch01_si.aspx

의사결정 시각 t_r에서 사용할 수 있는 데이터는 그때까지의 실제 관측, 확인된 물성, 초기·이전 반전 이력 및 계획된 공급 T/RH/유량이다. 반전 뒤의 시편 질량 및 온도는 결과 채점에만 사용한다. 실제 반전 후 경계를 사후 입력한 계산은 전달 모델 평가이고, 계획된 경계만 입력한 계산은 제어 예측 평가이다. 두 점수를 합치지 않는 것은 본 보고서의 설계 결정이다.

### 1.2 최소 데이터 스키마와 독립 단위

| 항목 | 원자료와 단위 | 결측 시 조치 |
|---|---|---|
| specimen_id, lot_id, run_id | 실제 시편/로트/시험 ID | 집단 평균만 있을 때 평균 자료로 명시 |
| cycle_id, timestamp_s | 장치 공통 시간(s), RH 반전 시각 | 비동기 기록 원시간 보존, 무리한 동기화 금지 |
| dry_mass_kg, dry_protocol | 건량 kg, 건조 온도·시간·처리 이력 | 절대 u 검증 제외; Δm만 사용 |
| exposed_area_m2, thickness_m | CAD/실측 노출면적과 두께 | 면적 환산 또는 1D 가정 판정 보류 |
| air_T_K, air_RH_frac, p_amb_Pa | 실제 공급·챔버 경계 | 설정값뿐이면 boundary_nominal 플래그 |
| mass_kg | 저울 관측 | 표/그림/원시 파일 구분 |
| solid_T_K, sensor_depth_m | 제품 내부/표면 온도와 좌표 | 공기 온도로 대체 금지, thermal_timing not scorable |
| vapor_permeability, conductivity, cp | 독립 물성 및 단위 | 추정값·보정값 분리, 계수 신뢰도 기록 |
| quality_flag, uncertainty | 이상, 누락, 센서 교정 및 시각 불확도 | 삭제 대신 사전 규칙으로 처리 |

스키마는 제안이며 NRC 2006의 건량/이력 문제, Saskatchewan 2009의 제품 내부 센서와 전체 질량 측정, Dang 2024의 물성·경계·응답 자료 분리 구조를 근거로 한다. https://doi.org/10.1520/JAI100265 ; https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://doi.org/10.1007/s12273-024-1176-8

독립 비교 단위는 시편 또는 로트/실험이다. 같은 시편의 1분 측정점 수를 독립 실험 표본 수로 세지 않는다. 서로 다른 출판물이 동일 실험을 인용하면 같은 evidence_family로 관리한다.

## 2. 새로운 직접 증거: 공개 석고 데이터

### 2.1 G01 — NRC 평형 반전 경로 표: 최우선

**Kumaran, M. K.; Mukhopadhyaya, P.; Normandin, N. (2006)**, Determination of Equilibrium Moisture Contents of Building Materials: Some Practical Difficulties, Journal of ASTM International, 3(10), pp. 1–9, DOI https://doi.org/10.1520/JAI100265 . NRC 원고 번호 NRCC-48382, MIT 공개 사본 https://web.mit.edu/parmstr/Public/NRCan/nrcc48382.pdf .

획득 방법: 공개 PDF의 'Starting moisture content for desorption measurements', Table 5 및 Figure 2를 읽는다. 웹 PDF 텍스트에서 표·본문을 확인했다. 페이지 스크린샷 요청은 캐시 오류로 실패했으며 원본 이미지 대조는 미완료이다. 수치 표가 PDF에 공개된 것과 개별 관측 CSV가 공개된 것은 다르다. 개별 시료 원시 기록, 파일 전체 바이트 수, 별도 데이터 라이선스 및 재배포 허가: not found. PDF 공개 열람 자체를 자유 라이선스로 해석하지 않는다. 사실 수치와 자체 계산만 기록하고, 원고 파일 전체를 저장소에 복제하지 않는다.

실험은 제품명 interior gypsum board B, 60×60 mm, 명목 1/2 in(12.7 mm) 두께, 50°C에서 항량까지 건조한 3집단 × 6시편(18시편)이다. 시작 평형 RH 94%, 79.5%, 53%에서 서로 다른 탈습 경로를 진행했다. 표의 괄호 값은 표준편차이며 개별 시편 오차나 표준오차가 아니다. 출처: 위 원고 Table 5 및 직전 문단.

| 시작 RH(%) | 79.5% RH, 23°C | 53% RH, 23.2°C | 33% RH, 23°C |
|---:|---:|---:|---:|
| 94 | 0.0166 (0.0001) | 0.0133 (0.0001) | 0.0120 (0.0001) |
| 79.5 | — | 0.00924 (0.00006) | 0.00548 (0.00003) |
| 53 | — | — | 0.00465 (0.00008) |

단위 모두 kg/kg 건량 기준. —는 해당 탈습 단계 없음. 출처 https://web.mit.edu/parmstr/Public/NRCan/nrcc48382.pdf , Table 5.

33% RH의 최종 수분량 범위는 4.65–12.0 g/kg이고, 최대 집단과 최소 집단 차이는 7.35 g/kg이다(위 표에서 계산). 이것은 동일 재료·정해진 전처리에서 나타난 이력 효과이지 모든 석고의 일반 통계 범위가 아니다.

추가로 같은 원고 Tables 1–2는 건량 정의에 민감함을 보인다. 23°C, 33% RH 처리 시 오븐 건량으로 계산한 u는 0.00320±0.00007 kg/kg, 건조제 건량으로 계산한 u는 0.0037±0.0002 kg/kg으로 보고된다. 80% RH 처리에서는 각각 0.0096±0.0012와 0.0088±0.0012 kg/kg으로 차이가 반대 방향이다. 저자는 후자의 건조제 결과가 부적합하며 원인이 명확하지 않다고 설명했다. 이 차이를 무조건 저울 편차로 보정하거나 건조제 절차를 정답으로 두지 않는다. 출처 https://web.mit.edu/parmstr/Public/NRCan/nrcc48382.pdf , Tables 1–2.

**사용 가능:** H1/H2의 초기 반전 상태별 평형 끝점; 동일 φ에 대한 이력 없는 모델의 오류; 건량 규약 민감도. **사용 불가:** 동적 확산계수, 시간별 탈습 속도, 주기 질량 드리프트, 제품 온도 극값 및 다중 중첩 이력. 별도 순환 원시 기록·온도 시계열은 not found. 50°C라는 건조 조건은 해당 연구의 절차이지 모든 석고의 결정수 보존 보증 온도가 아니다.

### 2.2 G02 — NRC 흡탈습 속도 벤치마크 후보

**Kumaran, M. K.; Normandin, N. (2004)**, Kinetics of Sorption and Desorption by Building Materials, IEA Annex 41 자료 A41-T2-C-04-11. 원문 https://bwk.kuleuven.be/bwf/projects/annex41/protected/data/NRC%20May%202004%20Paper%20A41-T2-C-04-11.pdf .

본문의 가설과 Figure A5는 1/2 in 석고판, 측면을 microcrystalline wax로 봉한 조건에서 68.5% RH 흡습을 보고한다. 흡습 속도계수 S=2.22 h⁻¹, 평형 함수율 u_e=0.0079 kg/kg, 그림의 시각 범위 약 0–20 h이다. 본문 식 (1)의 경험식은

$$
u(t)=\frac{u_e S t}{1+S t}
$$

이며, 해당 식은 u(0)=0의 정의에 대응한다. t의 단위를 h로 두면 S는 h⁻¹이고, 초 기반 엔진에는 S/3600 s⁻¹로 환산한다. 이 식의 절반 도달시간은 1/S=0.450 h(약 27.0 min)이다(식에서 계산). 저자는 탈습에 대해서는 1차 반응과 유사한 경험 가설을 제시한다. 하지만 Figure A5의 석고 사례는 **흡습**이며 여기의 S를 그대로 석고 탈습계수나 국소 확산계수 D(m²/s)로 쓰는 것은 부적절하다. 석고 탈습에 대한 독립적인 해당 경험식 계수 범위는 not found.

획득: Annex 41 PDF 공개 열람, 그림/요약 숫자만. 석고의 원시 balance CSV, 개별 시편 수, 표준편차, 시편 T 기록, 별도 명시적 데이터 라이선스, 파일 바이트 수: not found. PDF 페이지 이미지 요청은 캐시 오류로 실패했다. 전체 재배포 금지 방향으로 보수적으로 처리한다. 이 자료는 컴팩트 경험 모델의 단위 환산 및 1개 흡습 조건의 sanity test 용도이다. 국소평형 가정이 모든 짧은 시간 단계에서도 적합하다는 증거가 아니며 논문 자체가 그 가정을 질문한다. 위 원문 Introduction 및 Appendix A 참조.

### 2.3 G03 — 반복 RH/T 실험의 새로운 자료: Lim & Maskell

**Lim, Kiyomi D.; Maskell, Daniel (2021)**, Development of methods to measure the potential of a plaster to regulate indoor humidity, Building Services Engineering Research & Technology, 42(5), 559–566. https://doi.org/10.1177/01436244211025431 ; 공개 원문 https://journals.sagepub.com/doi/10.1177/01436244211025431 ; 대학 서지 및 CC BY 표시 https://researchportal.bath.ac.uk/en/publications/development-of-methods-to-measure-the-potential-of-a-plaster-to-r/ .

원문 Materials and methods: 석고 플라스터와 점토, 각 시편 150×150×20 mm, 뒷면과 측면 알루미늄 테이프 봉함, 노출면적 0.0225 m²(치수에서 계산). 24 h/주기, 분 단위 기록, 조건별 두 주기, 각 재료 세 시편. 완전 연속 기록이라고 가정할 때 명목상 48×60=2,880개 1분 구간/시편·시험이며, 실제 유효 행수와 파일 용량은 not found. RH 33–75%, 공기 T 18–28°C 범위의 단계 및 사인 조건. 장비 정적 정확도 ±0.1 K, ±1% RH; 동적 정확도 별도 검증 필요. 원문은 유속 0.02–0.3 m/s를 유지하려고 했지만 유속 변동을 분석에 포함하지 않았다고 명시한다. 출처 위 원문 Methods.

다음은 표 2에서 선별한 석고 플라스터의 사인형 RH 실험 요약이다. 원문의 amplitude는 각 구간 국소 극값의 절댓값이고 offset은 설정 경계 극값과 질량 응답 극값의 시간 차이이다.

| 일정 공기 T(°C) | 탈습 amplitude (g/m²) | 흡습 amplitude (g/m²) | 탈습 offset(h) | 흡습 offset(h) |
|---:|---:|---:|---:|---:|
| 19 | 28.7 | 21.0 | 4.0 | 3.0 |
| 23 | 29.3 | 23.2 | 3.5 | 3.0 |
| 28 | 46.7 | 34.5 | 3.8 | 3.0 |

같은 논문 Table 3의 일정 RH/사인 T 조건에서 석고의 탈습 amplitude는 RH 33%, 50%, 75%일 때 5.0, 5.5, 14.7 g/m²이며, 흡습 amplitude는 7.0, 6.5, 15.7 g/m²이다. 이는 특정 시편 및 경계의 결과이다. 해당 수치의 원문은 https://journals.sagepub.com/doi/10.1177/01436244211025431 , Tables 2–3.

**알려진 데이터/기술상의 제약을 중요하게 기록한다.**

- 원문 Methods 중 NORDTEST 고습/저습 지속시간 문장과 뒤의 사인 프로파일 설명이 서로 다르게 적혀 있다. 또 시편 전처리 온도를 Methods에서는 23°C, discussion에서는 20°C라고 적었다. 이를 임의로 일치시키지 말고 그림, 실제 프로파일 및 원자료로 확인할 항목으로 둔다.
- 동시에 RH와 T를 변동한 조합의 Figure 7은 두 독립 실험 결과를 평균하여 얻은 **수치 조합**이다. 해당 그림을 실제로 동시에 변화시킨 실험 정답으로 채점하지 않는다.
- Table 2의 offset은 질량 극값의 지연이지 제품 내부 T의 극값 시각이 아니다. 표의 amplitude 차이를 주기 시작-종료 질량 드리프트로 변환할 수 있다는 근거도 not found.
- 대학 기록의 CC BY는 논문의 권리이다. 분 단위 개별 시편 원시 파일의 다운로드, raw license, 동일 시편 내부 열전대 값, 실제 파일 용량은 not found. Bath 자료 저장소 https://researchdata.bath.ac.uk/ 에서 plaster, Lim, Maskell, Cascione 관련 검색 결과를 확인했으나 해당 시계열 저장 레코드를 특정하지 못했다. 저장소의 자료 이용 조건은 https://researchdata.bath.ac.uk/information.html 에 따른다. CC BY 논문 그림을 수치화할 때도 그림 출처, 처리 과정, 축 보정 및 오차를 기록하고 원자료로 명명하지 않는다.

**활용:** 비등온 영향의 방향, 일정 T별 질량 진폭과 질량 응답 지연의 held-out 평가. 별도 raw data를 저자에게 요청할 가치가 있다. **불가:** 표만으로 다회 질량 드리프트 및 제품 내부 온도 극값을 동시에 검증.

### 2.4 G04 — 표준 물성 참고표 및 정부 데이터베이스

**ASHRAE Handbook—Fundamentals, 2021, SI, Chapter 26, Table 7**: Kumaran (2002) 자료를 인용한 물성 표. https://handbook.ashrae.org/Handbooks/F21/SI/f21_ch26/f21_ch26_si.aspx .

표의 gypsum wall board는 13 mm, 625 kg/m³로 명시된다. 흡습 50.5, 70.5, 90.8% RH의 함수율은 각각 0.4, 0.65, 1.8 mass %이고, 탈습 50.4, 71.5, 84.8%에서는 0.99, 1.32, 1.69 mass %이다. 0.4%는 0.004 kg/kg이며 RH 분율과 혼동하지 않는다. 이 표의 흡습과 탈습 RH 격자가 다르므로 같은 φ의 차이를 구하려면 격자 내에서만 보간하고 그 방법을 명시한다. 100% 부근의 capillary/vacuum saturation 표는 비응축 공정의 평형 곡선과 혼용하지 않는다. 해당 출판물의 데이터 재배포 라이선스, 원시 시편 파일, 물성의 온도별 불확도: not found. 단행 표는 파라미터 사전값 후보이며 독립 동적 validation이 아니다. NRC 2006과 제품/시험계 공유 여부가 확정되지 않았으므로 독립 횟수로 중복 계상하지 않는다.

**National Research Council Canada, HygDbM** (2021 공개 안내): https://www.nrc.canada.ca/en/research-development/products-services/software-applications/hygrothermal-database-building-materials-hygdbm . 캐나다 기후 조건에 대한 34개 건축재료, 5개 물성(열전도율, 수분 저장함수, 물 흡수계수, 수증기 투과성, 공기 투과성)을 조사한 웹 애플리케이션이다. 이용 전 라이선스 동의가 필요하다고 명시한다. 이번에는 내부 재료 목록·석고판의 정확한 수치·다운로드 파일 형식·바이트 크기·상업 재사용 조건 전문을 확보하지 못했다(not found). 이용 조건 확인 전 엔진에 묶어 배포하지 않는다. 등록 물성이 해당 제품·온도·단위와 맞는지 확인하는 자료 탐색용이며, 반복 제품 T/질량 정답은 아니다.

### 2.5 기존 자료의 재사용 경계와 새 검색의 제외 결과

| 기존/추가 탐색 자료 | 입수/권리/크기 | 남겨야 할 한계 |
|---|---|---|
| Michael (2009), Saskatchewan MSc thesis, Appendix B; James et al. (2010), IJHMT 53, 3638–3654 | https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf ; https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; PDF 공개 표, 별도 CSV/공개 데이터 라이선스/바이트 크기 not found | 실제 단일 가습-탈습 주기, 질량과 제품 내부 온도 표의 시각이 다름. 기존 보고서 Case1/4 비교를 다시 수행하지 않음. |
| Cascione et al. (2021), Journal of Building Engineering 34, 101890 | https://doi.org/10.1016/j.jobe.2020.101890 ; https://researchportal.bath.ac.uk/en/publications/the-moisture-buffering-performance-of-plasters-when-exposed-to-si/ ; 공개 저자 원고, 원시자료 라이선스/용량 not found | 환경 공기 T와 질량 그림. 내부 온도 원자료 not found. 기존 보고서와 같은 자료임. |
| Ramos & de Freitas (2004), Buildings IX, Table 4 | https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/028_Ramos.pdf ; 공개 회의 PDF, ASHRAE 저작권, raw license/용량 not found | 일간 6주기 잔류/질량 요약; 개별 cycle endpoint 원시 데이터 및 내부 온도 not found. |
| Xie et al. (2025), Construction and Building Materials 495, 143221 | https://doi.org/10.1016/j.conbuildmat.2025.143221 ; https://www.sciencedirect.com/science/article/pii/S0950061825033720 ; 초록/일부 본문 확인, 전체 수치 원자료·라이선스·크기 not found | 석고 기반 규조토·제올라이트·마그네슘 알루미늄 실리케이트 복합 재료; 순수 석고판의 보편값 아님. |
| Dams (2023), University of Bath dataset 10.15125/BATH-01213 | https://researchdata.bath.ac.uk/1213/ ; 공개 레코드. 정확한 파일 용량/데이터 라이선스 이번에 확인하지 못함 | 석고 섬유 플라스터의 수분/곰팡이 열화 후 굽힘 및 FTIR 측정. RH 반전 후 동일 시편 질량·제품 T 검증 자료가 아님. 제외. |
| Gentile et al. (2026), Journal of Building Engineering 118, 114983 | https://doi.org/10.1016/j.jobe.2025.114983 ; 논문 공개, 데이터는 요청 시 제공, 파일 용량 및 데이터 재사용권 not found | 석회 플라스터·칼슘 알지네이트 복합체. 보고된 유효 D는 해당 물질의 피팅값이지 석고 계수가 아님. 제외. |

새 검색은 NRC/MIT, ASTM, ASHRAE, Bath repository 및 출판사, Zenodo/DataCite, TU Dresden/GitHub, HAMSTAD, KU Leuven/IEA Annex 41, 일반 검색의 figshare·Mendeley Data·OSF 후보로 진행했다. 자료가 검색되지 않았다고 존재하지 않는다고 결론 내리지 않는다. 특히 공개 시계열 파일에 대한 미확인은 데이터 제공 요청 또는 파일 목록의 추가 검증이 필요한 상태다.

## 3. 새로운 공통 엔진용 실제 실험 벤치마크

### 3.1 X01 — KU Leuven HB-CB 실제 측정 패키지: 도입 우선순위 높음

**Dang, Xinyuan; Janssen, Hans; Roels, Staf (2024)**, A comprehensive benchmark dataset for the validation of building component heat, air, and moisture (HAM) models, Building Simulation 17(11), 1893–1907. https://doi.org/10.1007/s12273-024-1176-8 ; 출판사 https://www.sciopen.com/article/10.1007/s12273-024-1176-8 .

데이터: **Empirical validation of HAM-models based on a dedicated HB-CB experiment_datasets**, Zenodo, 2024 v1. https://doi.org/10.5281/zenodo.10998834 ; https://zenodo.org/records/10998834 . 공개 파일 목록에서 다음을 확인했다.

| 파일명 | 공개 크기 | 레코드 MD5 |
|---|---:|---|
| dataset 1_material properties_240607.xlsx | 172.7 kB | d9b501b597fd966cb222a9e2a094d021 |
| dataset 2_boundary conditions+surface transport coefficients+hygrothermal responses_240607.xlsx | 2.3 MB | e769c1426068e1b0f1bc1076e7249f95 |

총 크기는 레코드 표시 2.4 MB이다. MD5는 다운로드 오류 검출용 원문 표기이며 우리 보관용 SHA256도 별도로 계산한다. 입수 방법: 위 Zenodo 레코드의 두 Download 버튼 또는 Download all. 검색 인덱스에서 파일과 크기·MD5를 읽었지만 실제 레코드 열기 시 429, DOI/DataCite API 접근도 실패하였다. 따라서 **실제 XLSX를 다운로드하거나 워크시트/행 개수/MD5를 재검산하지 못했다.** 명시적인 데이터 라이선스 전문도 확인하지 못했다(not found); Dataset Open이라는 메타데이터만 확인했으므로 CC BY라고 추정하지 않는다. 파일 취득과 라이선스 확인 후 실제 도입한다.

논문은 네 가지 벽체 조합을 연구했다. 구성 재료는 calcium silicate board, mineral wool, wood fiber board, vapor barrier이다. 동일 배치 재료의 물성 및 표면전달계수를 별도 측정하고 hot box-cold box의 준정상 경계에서 온도·상대습도·열유속·수분 질량 응답을 계측했다고 보고한다. 정확한 센서별 시간 간격과 측정 오차, 질량이 벽체 전체인지 특정 층인지에 대한 개별 워크시트 정의는 파일을 확보하기 전 not found로 둔다. 출처: https://doi.org/10.1007/s12273-024-1176-8 .

**추천 용도:** 재료 카드/경계 어댑터의 입력 분리, 열/수분 보존, 시간에 따라 달라지는 경계, 서로 다른 층의 전도와 투과 저항, 실험계측 불확도 시험. **금지 용도:** 석고의 주·부분 이력 법칙 계수 추정, 석고의 다주기 열 신호 승인, 임의 3D 형상이나 실제 공장 환경의 일반화. 준정상 경계 시험은 중첩 RH reversal 시험과 동일하지 않다.

### 3.2 X02 — 실제 국제 공동시험: 대회에 가장 가까운 자료

**Dang, X. et al. (2025)**, A state-of-the-art empirical round robin validation of heat, air and moisture (HAM) models, Building and Environment, article 112867. https://doi.org/10.1016/j.buildenv.2025.112867 ; https://www.sciencedirect.com/science/article/pii/S036013232500349X .

2023–2024년, 19개국 38개 그룹의 공동 비교이며 X01을 실험 정답으로 사용했다. 논문은 열 전달 예측보다 수분 전달이 어렵고, 실제 측정된 물성 입력이 오차를 줄이는 데 중요하다고 보고한다. 성능 지표에는 NRMSE와 Pearson r 등이 사용되었다. 참가자 전부의 기계판독 예측 파일, 완전 재현 스크립트, 파일 용량, 라이선스 및 경쟁 순위 데이터: not found. 실험 원자료는 X01의 두 파일이므로 이 둘을 독립 실험 두 건으로 세지 않는다. 이 자료는 동일 입력에 대한 수치 모델 차이와 실제 실험에 대한 차이를 별도로 평가해야 한다는 근거이며, 상금 경쟁/리더보드 데이터라는 의미는 아니다.

### 3.3 X03 — 단계적으로 복잡해지는 실험: 접근 요청 후보

**Rafidiarison, H.; Rémond, R.; Mougel, E. (2015)**, Dataset for validating 1-D heat and mass transfer models within building walls with hygroscopic materials, Building and Environment 89, 356–368. https://doi.org/10.1016/j.buildenv.2015.03.008 ; https://www.sciencedirect.com/science/article/pii/S0360132315001158 .

두 기후 챔버에서 등온부터 중간 계절 모사 진동 경계까지 단계적으로 복잡도를 증가시키고, 벽 내부 온도/RH 및 수분 프로파일 계측을 기술한다. 저자가 실험 데이터를 제공한다고 명시하지만 다운로드 위치를 직접 열려고 했을 때 출판사 접근 제한이 있었고 독립 raw 파일의 URI, 라이선스, 크기, 동일 시편 질량 추적의 구체적 스키마는 not found. 출판사/저자에 데이터와 이용 조건을 요청할 후보로 둔다. 목질재료·복합 벽체 시험의 일반 전달 모형 평가이며 석고판 이력·다주기 제품 T와 질량의 완전한 정답으로 분류하지 않는다.

## 4. 수치 벤치마크 및 오픈소스: 실험과 별개인 코드 검증 자산

### 4.1 V01 — HAMSTAD WP2 다섯 벤치마크

**Hagentoft, C.-E.; Sasic Kalagasidis, A.; Adl-Zarrabi, B.; Roels, S.; Carmeliet, J.; Hens, H.; Grunewald, J.; Funk, M.; Becker, R.; Shamir, D.; Adan, O.; Brocken, H.; Kumaran, K.; Djebbar, R. (2004)**, Assessment Method of Numerical Prediction Models for Combined Heat, Air and Moisture Transfer in Building Components: Benchmarks for One-dimensional Cases, Journal of Thermal Envelope and Building Science 27(4), 327–352. https://doi.org/10.1177/1097196304042436 ; TNO 서지 https://repository.tno.nl/SingleDoc?find=UID+039cd736-b295-4f3b-b877-02daf79c0779 .

1D 수치 사례 5개, 그중 하나(2번)는 해석해, 나머지는 복수 해석기 합의해이다. 다음 사례 분류는 HAMSTAD 원 논문 및 Sontag, Nicolai, Vogelsang (2013), TU Dresden, Validation of the solver implementation of the hygrothermal simulation program DELPHIN, urn:nbn:de:bsz:14-qucosa-128968 와 사례별 공개 비교 페이지를 근거로 한다. https://bauklimatik-dresden.de/en/software/delphin/documentation/validation-of-calculation-algorithms-with-the-hamstad-benchmarks/ ; https://tud.qucosa.de/en/landing-page/https%3A%2F%2Ftud.qucosa.de%2Fapi%2Fqucosa%253A27315%2Fmets/

| 사례 | 목적 | P104와의 관계 |
|---|---|---|
| BM1 | 층 사이 응축 | 수증기 전용 모델의 적용 제외/응축 전환 테스트 |
| BM2 | 등온 수분 확산(해석해) | 단위, 시간/공간 수렴, 경계 반전 없는 기준 확산 |
| BM3 | 공기 대류를 포함한 HAM | 공통 공기-다공질 연결 테스트, 단일 석고 흡탈습과 다름 |
| BM4 | 벽의 연속 습윤 및 건조 | 변하는 경계와 열·수분 연성 |
| BM5 | 모세관 활성 재료의 수분 재분포 | 액상 전달 모델 확장 시 사용; 비응축 석고와 구분 |

획득 경로: 논문/TNO(파일 요청 안내), DELPHIN 공식 페이지의 사례별 그래프, 아래 hamopy의 BM3/4/5 예제·재료 함수. 원 논문의 전체 전자 입력 번들과 합의 수치 파일의 명시적 자유 재배포 라이선스 및 전체 파일 크기: not found. 원 저작물과 오픈소스 저장소에 포함된 입력 파일의 권리를 별개로 확인한다. 수치 합의가 실험 진실을 대신하지 못하며 공통 가정 오류는 모든 해석기에서 일치할 수 있다.

BM2와 연결할 간단한 추가 자체 단위시험: 일정 D, 1D 0<x<L, 초기 균일 w_i, 양쪽 Dirichlet 경계 w_b. 이 시험은 HAMSTAD 공식 수치를 전사한 것이 아닌 선형 확산 해석해를 이용한 자체 검증 제안이다.

$$
\frac{\partial w}{\partial t}=D\frac{\partial^2 w}{\partial x^2},\qquad
\frac{\overline w(t)-w_b}{w_i-w_b}
=\frac{8}{\pi^2}\sum_{n=1,3,5,\dots}\frac{1}{n^2}
\exp\left(-\frac{n^2\pi^2Dt}{L^2}\right).
$$

D(m²/s), L(m), t(s), w(kg/m³), 평균은 L에 대한 공간 평균이다. 해석해는 sine 급수에서 적분하여 유도한 것이다. 고정 경계 및 상수 D의 제한 조건이며 이력이나 열 연성의 정답은 아니다. 공식 BM2의 실제 입력·허용범위와 혼동하지 않는다. BM2 설명: https://www.comsol.it/model/hamstad-benchmark-2-moisture-transport-in-a-homogeneous-wall-86381 .

### 4.2 V02 — OpenHAM: C++ 참조 솔버

- 저자/프로젝트: Andreas Nicolai 등이 개발한 OpenHAM. GitHub https://github.com/ghorwin/OpenHAM ; 원 저장소 API https://api.github.com/repos/ghorwin/OpenHAM ; 위키 https://github.com/ghorwin/OpenHAM/wiki .
- 획득: git clone https://github.com/ghorwin/OpenHAM.git ; LICENSE, README, CMakeLists, OpenHAMSolver, data 디렉터리. 코드 라이선스 GPL-3.0, 원문 https://github.com/ghorwin/OpenHAM/blob/master/LICENSE . 2026-11-29 GitHub API 조회 size=1679(저장소 크기 메타데이터, 다운로드 ZIP 바이트 수 아님), pushed_at=2026-01-08, 공개 이슈 6개. 해당 값은 조사 시점 스냅샷이다.
- 직접 확인한 재사용 자료: https://github.com/ghorwin/OpenHAM/tree/master/data/validation 의 EN15026, EN15026-2019, block_climate_condensation_test; https://github.com/ghorwin/OpenHAM/tree/master/data/tests 의 EN15026, boundary_conditions, test01_steady_state, testresults.p2 및 update_refresults.sh. 즉 회귀 시험 입력/비교 구조를 확인할 수 있다. 실제 빌드 및 테스트는 이번에 실행하지 않았다.
- 능력: 1D 다공질 HAM의 독립 수치 참조; EN 15026 계열, DELPHIN 형식 호환을 지향한다. 문서의 범위는 https://github.com/ghorwin/OpenHAM/wiki 및 저장소 README 참조. 석고 전용 스캐닝 곡선과 중첩 반전 상태, 검증된 FMI exporter, 실제 석고 다주기 원자료는 not found.
- 알려진 공개 이슈: 공기층에서 층간 응축 시 crash 수정 요청 https://github.com/ghorwin/OpenHAM/issues/13 ; 공기 대류 경계 입력 및 플럭스 출력 추가 https://github.com/ghorwin/OpenHAM/issues/23 및 https://github.com/ghorwin/OpenHAM/issues/24 ; solar radiation interface https://github.com/ghorwin/OpenHAM/issues/18 . 이슈 제목 및 open 상태를 확인했지만 문제를 직접 재현하지 않았으며 모든 버전에 존재한다고 단정하지 않는다. 반응열, 복잡한 대류·응축까지 완성된 솔버로 간주하지 않는다.
- 도입 결정: 공통 엔진과 별도 프로세스에서 동일 입력으로 결과를 비교할 연구용 참조부터 사용한다. GPL의 배포 및 결합 조건은 https://www.gnu.org/licenses/gpl-3.0.html 에 따라 실제 통합 방식에 대해 검토한다. 별도 프로세스라는 사실만으로 모든 법적 의무가 해소된다고 주장하지 않는다.

### 4.3 V03 — hamopy: Python 유한요소 해석기와 HAMSTAD 재현 입력

- S. Rouchier, hamopy, Python package, release 0.4.0 (2019-12-17). PyPI https://pypi.org/project/hamopy/ ; 공식 문서 https://hamopy.readthedocs.io/en/latest/ ; GitHub https://github.com/srouchier/hamopy . 코드 라이선스 LGPL-3.0, https://github.com/srouchier/hamopy/blob/master/LICENSE.txt . 저장소 API https://api.github.com/repos/srouchier/hamopy 에서 size=2313, pushed_at=2019-12-18, 공개 open issues=0을 조사일에 확인했다. 이슈 0개가 결함 부재를 증명하는 것은 아니다.
- 획득: pip install hamopy==0.4.0 또는 git clone https://github.com/srouchier/hamopy.git . PyPI wheel 31.3 kB, SHA256 aba7dd6f4583d757f5a7c41c48667a0169e775b07d590ab858d85cbc5aa8f102; PyPI에는 이 release의 source distribution이 없다고 표시된다. 코드 저장소의 예제 파일까지 확보하려면 GitHub 경로를 쓴다.
- 1D porous HAM 유한요소, SciPy, 재료 정의·시간변화 경계·열 단독/연성 해석을 지원한다. 문서의 호출 형태: from hamopy.algorithm import calcul; results = calcul(mesh, clim, init, time). https://hamopy.readthedocs.io/en/latest/
- 재현 가능 파일을 GitHub API로 확인했다. https://github.com/srouchier/hamopy/tree/master/hamopy/examples ; https://github.com/srouchier/hamopy/blob/master/hamopy/materials/hamstad.py .

| 파일 | 확인된 바이트 크기 | 용도 |
|---|---:|---|
| BM 1 Exterior.dat | 1,847,430 | 경계 예제 |
| BM 1 Interior.dat | 602,119 | 경계 예제 |
| BM3 climate.txt | 1,491 | BM3 경계 |
| BM3_simul.py | 2,509 | BM3 실행 예 |
| BM4 Climate.txt | 5,388 | BM4 경계 |
| BM4 Perm.txt | 1,137 | BM4 입력 |
| BM4_simul.py | 3,305 | BM4 실행 예 |
| BM5_simul.py | 2,212 | BM5 실행 예 |

출처: 위 examples 경로의 GitHub Contents API https://api.github.com/repos/srouchier/hamopy/contents/hamopy/examples . 예제 그래프도 포함되어 있으나 원 실험 자료가 아니다. 제3자 HAMSTAD 파일의 별도 라이선스는 not found.

- 공개 0.4.0 이후 release가 PyPI 조회에서 확인되지 않았다. 최신 Python/SciPy 조합 호환성과 해석 안정성은 이번에 실행 검증하지 않았다. 석고 스캐닝 이력과 반전 이벤트 저장·복원, 명시적인 FMI 지원: not found. 외부 해석기와의 차분시험에 사용하되 이력이 없는 경우 H1 대신 기본 모델 B의 참고해로만 사용한다. LGPL 적용·변경 배포 조건은 https://www.gnu.org/licenses/lgpl-3.0.html 참조.

### 4.4 V04 — 상용 솔버의 공개 모델 예제(오픈소스 아님)

COMSOL, HAMSTAD Benchmark 2: Moisture Transport in a homogeneous wall, application ID 86381. https://www.comsol.it/model/hamstad-benchmark-2-moisture-transport-in-a-homogeneous-wall-86381 . 등온 1D 확산, 해석해 비교 및 모델 파일 다운로드 안내가 있다. COMSOL 및 해당 모듈을 요구하므로 공개 예제와 무료 오픈소스 솔버를 혼동하지 않는다. 모델 파일 바이트, 구체적 이용권/재배포 조건, 실제 실행 결과: not found. 도입 우선순위는 OpenHAM/hamopy/자체 해석해보다 낮다.

## 5. 모델과 재사용 물성의 연결: 데이터가 실제로 구속하는 항

일반 보고서의 전체 유한체적 도출은 생략하고 새 자료로 검사할 수 있는 항만 정리한다. 기준 식의 근거는 Künzel (1995), Simultaneous Heat and Moisture Transport in Building Components, Fraunhofer IRB, §§2.2–2.5 및 식 51–52, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; Goossens (2003), TU Eindhoven thesis §6.6, https://doi.org/10.6100/IR571306 ; EN 15026:2023 https://www.sis.se/en/produkter/construction-materials-and-building/structures-of-buildings/general/ss-en-150262023/ .

### 5.1 B/H 후보의 공통 보존식

$$
\frac{\partial w}{\partial t}=-\nabla\cdot(\mathbf j_v+\mathbf j_l),
\quad \mathbf j_v=-\delta_p(w,T)\nabla[\phi p_{\rm sat}(T)],
\quad \mathbf j_l=-D_w(w,T)\nabla w .
$$

$$
C_{\rm eff}\frac{\partial T}{\partial t}
=\nabla\cdot(\lambda\nabla T)-L_v\nabla\cdot\mathbf j_v.
$$

w kg/m³, j_v 및 j_l kg/(m²·s), δ_p kg/(m·s·Pa), D_w m²/s, C_eff J/(m³·K), λ W/(m·K), L_v J/kg. 마지막 식은 수증기 잠열이 국소 축적/손실에 대응하는 감열 근사이다. 완전 엔탈피식과 섞어 잠열을 중복하지 않는다. 비응축 수증기 시험에서는 j_l=0으로 두고 그 조건이 깨지면 검증 범위를 벗어난 것으로 처리한다.

경계의 전달은 j_in=β_p(p_v,air−p_v,surface), q_in=h(T_air−T_surface), β_p kg/(m²·s·Pa), h W/(m²·K)이다. μ=δ_air/δ_p는 무차원이다. 등온 국소 선형화의 D_eff=δ_p p_sat/(∂w/∂φ)+D_w 이므로 유효 D가 저장 곡선·투과·수분 상태에 종속된다. 동일 RH라도 온도가 바뀌면 p_v가 변한다. 소스: Künzel 위 원문 및 EnergyPlus 25.2 HAMT engineering reference https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/combined-heat-and-moisture-transfer-hamt.html .

B: 현재 저장함수/주 흡습곡선 하나만 유지(실제 생산 코드 미확인, 비교용 명시). H1: 주 흡습/탈습 및 부분 곡선을 국소 상태에 추가하고 저장량 보존. H2: 필요할 경우 중첩 반전 기억을 가진 이력 모델. 모든 후보에서 공통 경계와 투과 함수 및 열전도를 동일하게 유지한다. H1의 접선 예로 Goossens의 형태를 사용한다.

$$
s=\frac{w-w_a(\phi)}{w_d(\phi)-w_a(\phi)},\quad
\xi_{\rm down}=s^2\xi_d+\gamma_d(1-s)^2\xi_a,\quad
\xi_{\rm up}=(1-s)^2\xi_a+\gamma_a s^2\xi_d,\quad
\xi_{a,d}=\frac{dw_{a,d}}{d\phi}.
$$

ξ는 kg/m³ per RH fraction, s와 γ는 무차원, 해당 모델의 γ∈[0,1]은 수식 매개변수의 범위이지 석고 독립 실측 범위가 아니다. w_d=w_a에서 분모 처리, 함수율 보존, 국소 반전 및 복원 상태를 명시한다. NRC G01은 특정 φ와 시작 이력에서 w의 끝점을 구속하지만 H1/H2의 시간 응답·흡착열을 구속하지 않는다. H1의 석고 고유 γ와 온도 의존 이력 계수, 과잉 흡착열, 새로운 제품의 D_w(w,T) 독립 실측 범위는 not found.

### 5.2 새 자료의 수치 범위와 전이 한계

| 항목 | 보고 수치/단위 | 조건 | 근거 / 전이 제한 |
|---|---|---|---|
| 최종 평형 u at 33% | 0.00465–0.0120 kg/kg | 23°C, 53/79.5/94% 시작, NRC board B | https://doi.org/10.1520/JAI100265 ; 동일 시험 내 경로 범위, 재료 분포 아님 |
| 흡습 경험 S | 2.22 h⁻¹ | 68.5% RH, 1/2 in board, 봉한 측면 | https://bwk.kuleuven.be/bwf/projects/annex41/protected/data/NRC%20May%202004%20Paper%20A41-T2-C-04-11.pdf ; 탈습/확산 계수 아님 |
| 사인 RH 탈습 질량 극값 | 28.7–46.7 g/m² | 19–28°C, Lim 석고 플라스터 | https://doi.org/10.1177/01436244211025431 ; 진폭이지 누적 drift 아님 |
| 사인 RH 탈습 질량 지연 | 3.5–4.0 h | 위 조건 | https://doi.org/10.1177/01436244211025431 ; 제품 T 지연 아님 |
| 명목 밀도/두께 | 625 kg/m³ / 13 mm | ASHRAE gypsum wall board | https://handbook.ashrae.org/Handbooks/F21/SI/f21_ch26/f21_ch26_si.aspx ; 기존 690 kg/m³와 동일 제품으로 간주하지 않음 |
| 상온 석고 비등온 H1 계수/추가 흡착열 | not found | — | 임의 보정값 생성 금지 |
| 다른 시편으로의 적용 허용오차/보편 범위 | not found | — | 제품 용도·계측 불확도로 사전 정의 |

특히 서로 다른 50°C 건량 규약을 섞으면 같은 u 값이 다른 실제 m을 뜻할 수 있다. D, h, β, 이력 용량 및 T 의존성의 식별은 서로 보상할 수 있으므로 각각 독립 물성 자료에 근거하도록 한다. 근거: NRC G01의 건량 실험 및 Dang X01/X02의 물성 입력 분리 실험. 이 자료만으로 실제 생산 공정의 온도·수분 허용범위를 추정하지 않는다.

## 6. 재현 비교: 실제 공개 표에서 가능한 비교와 아직 불가능한 비교

### 6.1 새 정량 비교 1: NRC 시작 이력 held-out 모사

이는 **실제 공개 표를 사용한 새로운 산술 비교**이다. 주기 열·수분 솔버의 검증이 아니라, 33% RH의 최종 평형량을 맞추는 단순 저장함수의 스트레스 테스트이다. 문헌을 이미 읽었으므로 진정한 사전 봉인 검증이 아닌 pseudo-holdout이며 집단 평균 3개만 사용한다. 원문 Table 5 https://web.mit.edu/parmstr/Public/NRCan/nrcc48382.pdf .

개발 집단: 시작 RH=53%,94%의 최종 u=4.65,12.0 g/kg. 숨긴 사례로 취급: 시작 RH=79.5%, 최종 33% RH에서 관측 u=5.48 g/kg.

B_mean: 시작 RH를 무시하고 개발 집단 평균 하나를 쓴다. B_main: 94% 시작 주 탈습 끝점만 쓴다. H_linear: 두 개발 집단으로부터 시작 RH에 따른 선형 보간을 한다. H_linear는 편의적인 endpoint 대조군이며 Goossens H1 또는 실제 열·수분 솔버가 아니다.

$$
\widehat u_B=(4.65+12.00)/2,\qquad
\widehat u_H(r)=4.65+\frac{r-53}{94-53}(12.00-4.65).
$$

r은 RH 퍼센트 수치(53, 79.5, 94), u는 g/kg 건량 기준. 결과는 원문 수치에서 아래 식으로 계산하였다.

| 후보 | 예측 g/kg | 관측 g/kg | 부호 오차 g/kg | 절대 오차 g/kg |
|---|---:|---:|---:|---:|
| B_mean | 8.325 | 5.480 | +2.845 | 2.845 |
| B_main | 12.000 | 5.480 | +6.520 | 6.520 |
| H_linear | 9.401 | 5.480 | +3.921 | 3.921 |

H_linear는 주 탈습 고정 대비 개선되지만, 더 공정한 평균 기준 B_mean보다 악화된다. 따라서 **이력이 존재한다는 사실만으로 단순 선형 이력 모델이 좋은 예측기가 되는 것은 아니다.** 실제 부분 곡선이나 중첩 이력 모델이 개선되는지 확인해야 한다. 모집단·실험실 간 전이 또는 시료 수준 유의성은 이 3개 집단 평균에서 판정할 수 없다. 33%를 제외한 다른 RH, 내부 T 및 cycle drift 점수는 not found.

### 6.2 새 정량 비교 2: Lim의 온도별 질량 진폭 holdout 모사

Lim & Maskell (2021) Table 2 https://doi.org/10.1177/01436244211025431 을 사용한다. 사인 RH, 일정 공기 T 19/28°C의 측정값만 개발용으로 취하고 23°C 조건을 비교한다. 앞 비교와 마찬가지로 이미 공개된 표이므로 pseudo-holdout이다. T에 따른 단순 선형 보간은 가설이며 열수지 해석이 아니다.

- B19: 19°C의 응답값 그대로 전이.
- T_linear: 19/28°C 사이에서 선형 보간, weight=(23−19)/(28−19)=4/9.
- 탈습 진폭 관측 29.3 g/m²; B19 28.7(절대오차 0.6), T_linear 36.7(절대오차 7.4).
- 탈습 질량 offset 관측 3.5 h; B19 4.0 h(절대오차 0.5), T_linear 약 3.911 h(절대오차 0.411).
- 흡습 진폭 관측 23.2 g/m²; B19 21.0(오차 2.2), T_linear 27.0(오차 3.8).
- 이 값은 표의 집계 수치만 사용한 산술 결과이며 실제 주기 drift나 내부 온도 extrema 점수는 아니다.

단순 온도 보간이 모든 평가량에서 우세하지 않다는 예이다. 열수지, 실제 p_v, 투과 및 열전도 데이터를 분리하여 평가해야 한다. 같은 재료의 새 로트 예측 정확도나 통계적 유의성, 온도 극값 시간 검증은 not found.

### 6.3 실제 다주기 채점에 사용할 정의

아래는 기존 보고서의 채점 정의를 실데이터 스키마에 연결한 구현 제안이다. NORDTEST의 면적당 질량 개념은 Rode et al. (2005), DTU BYG R-127, https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ 에 근거한다.

주기 k를 시작 a_k, 고습 종료 b_k, 다음 시작 a_(k+1)로 정하고 mass_g를 사용한다.

$$
U_k=m(b_k)-m(a_k),\quad
R_k=m(b_k)-m(a_{k+1}),\quad
D_k=U_k-R_k=m(a_{k+1})-m(a_k).
$$

단위 g/cycle, 면적 정규화 D_k/A는 g/(m²·cycle). D_k가 반드시 0이어야 한다고 가정하지 않는다. 실제 유효 주기 수 K의 분모를 사용한다.

$$
\operatorname{MAE}_D=\frac{1}{K}\sum_k|\widehat D_k-D_k|,\quad
e_{\rm cum}=\sum_k(\widehat D_k-D_k).
$$

$$
t^+_{k,z}=\arg\max_{a_k\le t<b_k}T_z(t),\qquad
t^-_{k,z}=\arg\min_{b_k\le t\le a_{k+1}}T_z(t),
$$

$$
\operatorname{MAE}_t=\frac{\sum_{k,z,\pm}|\widehat t^\pm_{k,z}-t^\pm_{k,z}|}{N_{\rm resolvable}}.
$$

z는 제품 내부/표면 센서 위치, T_z는 그 제품 온도, t는 s(또는 명시된 h), N_resolvable은 식별 가능한 극값의 수이다. 계산 시 실측 기록 시간축에 예측을 평가한다. 평탄한 극값은 측정 불확도를 고려한 시각 집합으로 처리한다. 집합이 지나치게 넓으면 unresolved이고 분모에서 제외하면서 제외 개수를 별도 보고한다. 평가를 유리하게 하기 위한 후행 제외 규칙을 금지한다.

온도 timing과 함께 진폭 오차 및 전체 RMSE도 기록한다. 시편 질량의 누적 드리프트와 주기별 drift MAE를 모두 사용한다. 서로 다른 주기의 부호오차가 상쇄될 수 있기 때문이다(위 식의 성질).

### 6.4 실행 가능한 최소 채점 코드 및 인공 테스트 fixture

다음 Python 3 코드는 외부 패키지 없이 두 표의 산술 결과와 cycle-wise 평가기의 동작을 재현하기 위한 자체 코드이다. **아래 fixture는 인공 배열이고 실험 자료가 아니다.** 실제 엔진이나 다른 해석기를 실행한 결과도 아니다. 시간 스탬프가 서로 다른 실제 파일은 별도의 어댑터에서 정렬/보간하고 원자료를 보존해야 한다. 이 최소 코드는 완전한 품질 플래그·불확도·다중 센서 처리를 포함하지 않는다.

~~~python
from math import isfinite

# G01: NRC 2006 Table 5, all values in g/kg dry mass.
low, high, target = 4.65, 12.0, 5.48
bmean = (low + high)/2
hlinear = low + (79.5-53)/(94-53)*(high-low)
for name, v in [('B_mean', bmean), ('B_main', high),
                ('H_linear', hlinear)]:
    print(name, round(v, 3), round(v-target, 3))

# G03: Lim & Maskell 2021 Table 2.
for name, lo, hi, obs in [
    ('desorption_amplitude_g_m2', 28.7, 46.7, 29.3),
    ('desorption_mass_offset_h', 4.0, 3.8, 3.5),
    ('adsorption_amplitude_g_m2', 21.0, 34.5, 23.2),
]:
    pred = lo + (23-19)/(28-19)*(hi-lo)
    print(name, abs(lo-obs), abs(pred-obs))

def evaluate(t, mass_obs, temp_obs, mass_pred, temp_pred, cycles,
             temperature_resolution=0.0):
    # t: same observation clock for all arrays (seconds or hours, explicit).
    # cycles: tuples of exact observation indices (a,b,c).
    # mass: grams; temp: degrees C.
    n = len(t)
    assert n > 0 and all(t[i] < t[i+1] for i in range(n-1))
    assert all(len(x)==n for x in
               (mass_obs,temp_obs,mass_pred,temp_pred))
    assert all(isfinite(v) for x in
               (t,mass_obs,temp_obs,mass_pred,temp_pred) for v in x)
    assert cycles and all(0<=a<b<c<n for a,b,c in cycles)
    assert all(cycles[i][2]==cycles[i+1][0]
               for i in range(len(cycles)-1))
    assert temperature_resolution >= 0
    dd, dt = [], []
    for a,b,c in cycles:
        dd.append((mass_pred[c]-mass_pred[a]) -
                  (mass_obs[c]-mass_obs[a]))
        for indices, sign in [(range(a,b), 1),
                              (range(b,c+1), -1)]:
            # exact sensor resolution is a caller-supplied threshold.
            io = max(indices, key=lambda i: sign*temp_obs[i])
            candidates = [i for i in indices
                          if abs(temp_obs[i]-temp_obs[io])
                          <= temperature_resolution]
            # conservative minimal fixture rule: unresolved ties.
            # Production evaluator must record the full time interval.
            if len(candidates) != 1 or len(indices) < 2:
                continue
            ip = max(indices, key=lambda i: sign*temp_pred[i])
            dt.append(t[ip]-t[io])
    return dict(drift_errors_g=dd,
                mae_drift_g=sum(map(abs,dd))/len(dd),
                cumulative_drift_error_g=sum(dd),
                extrema_errors_time_units=dt,
                mae_time=sum(map(abs,dt))/len(dt) if dt else None,
                n_extrema=len(dt),
                unresolved_extrema=2*len(cycles)-len(dt))

# Artificial fixture, arbitrary values, NOT gypsum measurements.
# Time unit = h. Two complete cycles. Phase endpoints are exact indices.
t = list(range(13))
cy = [(0,3,6),(6,9,12)]
m = [0,2,4,5,3,2,1,3,5,6,4,3,2]
T = [23,24,23.5,23,22,22.5,23,24,23.5,23,22,22.5,23]
mb = [0,2,4,5,3,1,0,2,4,5,3,1,0]
Tb = [23,23.5,24,22,22.5,23,23,23.5,24,22,22.5,23,23]
mh = [0,2,4,5,3,2,1,3,5,6,4,2.5,1.8]
Th = [23,24,23.5,23,22,22.5,23,24,23.5,23,22.5,22,23]
for label,mm,tt in [('B_fixture',mb,Tb),('H_fixture',mh,Th)]:
    print(label,evaluate(t,m,T,mm,tt,cy))
~~~

기대 결과(위 인공 배열에서 손계산한 단위시험 정답, 독립 실제 실험 결과 아님):

| 항목 | B_fixture | H_fixture |
|---|---:|---:|
| 관측 D_k(g) | 1, 1 | 1, 1 |
| 예측 D_k(g) | 0, 0 | 1, 0.8 |
| MAE_D(g/cycle) | 1 | 0.1 |
| 누적 부호오차(g) | −2 | −0.2 |
| T 극값 시각 MAE(h) | 1.0 | 0.25 |
| 평가 극값 수 | 4 | 4 |

이 계산은 실제 원자료가 도착했을 때 drift 및 timing 채점 구현의 정상/오류 입력을 시험하는 용도이다. 실제 석고 다주기 B/H1/H2 성능 비교 결과는 not found. 생산 엔진/hamopy/OpenHAM 실행, 원시 파일을 읽은 평가기 실행 및 시험 자동화는 이번 작업에서 하지 않았다. 코드와 결과 예는 재현 가능한 산술 및 손계산 기대값으로 제공한다.

### 6.5 실제 비교 설계 및 반증

다음은 새 파일을 확보한 후 실시할 사전등록 제안이다. 기존 보고서의 B vs H1 사례를 중복하지 않고 증거 역할을 분리한다.

| 단계 | 개발 자료 | 독립/held-out 사례 | 판정 |
|---|---|---|---|
| S0 수치 | 자체 선형 확산 | HAMSTAD BM2, 별도 격자와 해석기 | 수렴·보존, 예측 실험 정확도와 별도 |
| S1 일반 연성 | X01 물성/경계/벽체 일부 | X01 다른 벽체 응답 사전 보류 | 실측 일반 전달; 석고로 승격 금지 |
| S2 석고 저장식 | NRC G01 두 시작 이력 | 79.5% 시작 이력의 끝점(공개 pseudo-holdout) | 끝점·경계·이력 순서만 |
| S3 단일 주기 | 기존 Michael Case1 등 | 기존 별도 Case2/3의 시각 자료 확보 시 | 동일 장치 검증, 독립 실험실 아님 |
| S4 다주기 | 새 석고의 33↔75% RH 등온 반복 | 새 로트, 다른 진폭/시간/중첩 반전, 이후 비등온 경계 | 제품 T와 질량 동시 검증; 데이터 not found |
| S5 공장 의사결정 | 위에서 고정한 모델 및 실제 공급 조건 | 별도 실제 공정 로트/설정 | 목표 수분 도달 시간·온도 제약·비용 |

S4의 제안 프로토콜은 NORDTEST의 23°C, 고습 75% RH 8h 및 저습 33% RH 16h를 기본으로 하되 원 표준 절차를 확인한다. https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ ; https://www.iso.org/standard/42167.html . 최소 독립 로트 수와 주기 수, 센서 측정 간격, 합격 허용치는 사용자 공정 요구와 교정 정보로 확정한다(현재 not found). 실측 기록의 온도는 실제 제품/센서 좌표이며 챔버와 구별한다.

판정은 동일 입력·초기 상태에서 B(현재 또는 명시된 기준), H1(스캐닝), H2(중첩 이력 후보) 비교이다. 사전 데이터 분할과 모델/파라미터 hash를 고정한다. 후보가 holdout을 본 뒤 계수를 고치면 새로운 개발 버전으로 재분류한다. 후보별 실제 결과를 시편 단위로 짝지어 비교하고 질량/온도의 서로 다른 단위를 임의 가중해 하나의 점수로 축소하지 않는다.

$$
\Delta_D=\operatorname{MAE}_D(H)-\operatorname{MAE}_D(B),\quad
\Delta_t=\operatorname{MAE}_t(H)-\operatorname{MAE}_t(B).
$$

사전 최소 실용 개선 δ_D, 시각 비열등 허용 δ_t 및 제품 기준을 정한다. 개선 검정은 예를 들어 Δ_D의 불확도 상한이 −δ_D 이하이고 Δ_t 상한이 δ_t 이하이며 개별 절대 허용도 통과하는 조건으로 제안한다. δ_D의 단위는 g/cycle, δ_t는 s 또는 h이다. 수치값은 not found이므로 연구자가 임의 결정하지 않는다.

반증 및 중단 조건: (i) 봉인 시편에서 H가 B보다 drift 또는 누적 잔류량을 악화, (ii) 제품 T 극값 시각·진폭이 비열등 조건 실패, (iii) 같은 초기 상태 복원 후 다른 결과 또는 질량/열 보존 실패, (iv) 독립적으로 측정한 계수와 양립하지 않는 holdout별 재적합, (v) 다중 반전에서 인공적인 순환 질량 증가를 지속적으로 만듦. 관측 해상도로 구분 불가한 T 극값은 실패 또는 합격으로 임의 치환하지 않고 not scorable 처리한다.

## 7. 엔진에 등록할 자료 자산과 한계

### 7.1 증거 자산 manifest (제안)

~~~yaml
evidence_id: X01
evidence_family: KU_Leuven_HBCB_2024
source_doi: https://doi.org/10.5281/zenodo.10998834
source_paper: https://doi.org/10.1007/s12273-024-1176-8
version: v1
retrieved_status: metadata_only
files:
  - name: dataset 1_material properties_240607.xlsx
    md5_source: d9b501b597fd966cb222a9e2a094d021
    sha256_local: not_found
  - name: dataset 2_boundary conditions+surface transport coefficients+hygrothermal responses_240607.xlsx
    md5_source: e769c1426068e1b0f1bc1076e7249f95
    sha256_local: not_found
license: not_found
material_scope: non_gypsum_multilayer_wall
allowed_validation:
  - common_heat_moisture_transport
  - measurement_ingestion
not_allowed_validation:
  - gypsum_hysteresis
  - gypsum_cycle_temperature_extrema
split: to_be_frozen_before_fit
~~~

X01의 레코드 메타데이터는 https://zenodo.org/records/10998834 에서 확인한 값이다. 나머지는 본 보고서의 설계 필드이다. G01의 표 데이터에는 initial_RH_pct, terminal_RH_pct, T_C, u_kgkg, sd_kgkg, specimen_count=6 per batch 및 drying_protocol을 둔다. NRC 원문 https://doi.org/10.1520/JAI100265 . 동일 자료를 두 연구에서 인용했다면 evidence_family를 공유한다.

코드 자산은 repository, commit SHA, LICENSE 원문, 참조 입력/출력 파일, solver options, dependency lock 및 실행 결과의 hash를 기록한다. 이번 조사에서 오픈소스의 commit을 고정하고 실행환경을 검증한 것은 아니므로 SHA는 도입할 때 추가한다. 기록된 repository size나 wheel byte count를 실제 설치 성공으로 해석하지 않는다. FMI 상태 복원은 FMI 3.0.2 표준의 FMU State 기능과 capability에 따라 가능 여부를 확인하며, 내부 스캐닝 상태/이전 반전 기억을 저장해야 한다. https://fmi-standard.org/docs/3.0.2/ . 외부 참조 솔버의 실제 FMU 통합은 not found.

### 7.2 확립된 근거, 실무 제안, 미확인 영역

- **확립된 직접 관측:** NRC 2006의 특정 석고판에서는 이전 RH 이력에 따라 같은 최종 RH의 평형 함수율이 다르며, 건량 절차도 결과에 영향을 준다. Lim & Maskell 2021의 특정 석고 플라스터에는 반복 RH/T에 대한 질량 진폭·질량 지연 측정이 있다. https://doi.org/10.1520/JAI100265 ; https://doi.org/10.1177/01436244211025431
- **실무적 제안:** 물성·수치 코드·실험 응답을 독립 자료로 관리한다. HAMSTAD 해석해/합의해와 KU Leuven 실제 응답을 별도 판정한다. https://doi.org/10.1177/1097196304042436 ; https://doi.org/10.1007/s12273-024-1176-8 ; https://doi.org/10.1016/j.buildenv.2025.112867
- **미확인/논쟁:** H1/H2 중 어떤 모델이 석고판/플라스터의 모든 반전에 우월한지, NRC의 경로 끝점이 공장 제품으로 얼마나 전이하는지, 질량 정확도 개선이 온도 극값 시각까지 개선하는지는 not found. 새 산술 시험에서 단순 시작 RH 또는 T 보간이 모든 기준보다 우수하지 않았다. 실제 이력 모델의 실패를 일반화하지 않는다.

### 7.3 조사 및 실행의 제한

NRC PDF 페이지 이미지 요청은 실패했으며 수치 전사는 웹에서 제공한 원문 텍스트를 이용했다. KU Leuven Zenodo 파일 목록은 확인했으나 레코드 재접속 및 API 요청 실패로 XLSX 파일의 실제 다운로드, 라이선스, 시트 검사, checksum 재검산을 하지 못했다. 일부 출판사 전문에 접근 제한이 있었다. Bath/Zenodo 등 공개 레코드 탐색은 전수조사가 아니며, 찾지 못한 것은 not found로 구분하였다. 두 공개 표의 비교는 이미 알려진 평균값의 pseudo-holdout 산술 시험이고 실제 생산 엔진이나 새 외부 solver를 실행하지 않았다. 다주기 질량+내부 온도 동시 실험 자료 및 실제 점수를 인공적으로 채우지 않았다. 이 때문에 이번 연구는 재사용 자산 후보 등록 및 반증 계획까지이며 공통 엔진의 독립 검증 합격이나 성숙도 상승을 주장하지 않는다.

## 8. 최종 권고: 이 관점이 우리 공통 물리 엔진에 바꾸는 것

| 우리 사례에 대한 권고 | 지지하는 원문/자산 URL |
|---|---|
| 37점 흡습 자료에 더해 NRC의 시작 RH 3경로를 별도 평형 이력 시험으로 등록; 건량 규약 기록 | https://doi.org/10.1520/JAI100265 ; https://web.mit.edu/parmstr/Public/NRCan/nrcc48382.pdf |
| 흡습 속도계수와 탈습/확산계수를 혼동하지 말고 석고 자체의 동적 탈습 물성은 미확인으로 둠 | https://bwk.kuleuven.be/bwf/projects/annex41/protected/data/NRC%20May%202004%20Paper%20A41-T2-C-04-11.pdf |
| Lim의 2주기 질량·offset을 보조 시험으로 확보, 경계 프로파일 불일치와 내부 온도 부재를 명시 | https://doi.org/10.1177/01436244211025431 ; https://researchdata.bath.ac.uk/ |
| KU Leuven 2.4 MB XLSX를 공통 HAM 실험 검증의 첫 추가 파일 후보로 등록하되 라이선스/파일 확인 전 배포·합격 보류 | https://zenodo.org/records/10998834 ; https://doi.org/10.1007/s12273-024-1176-8 |
| 다기관 수치 일치와 실험 정확도를 분리하고 물성 입력 검증을 별도 게이트로 둠 | https://doi.org/10.1016/j.buildenv.2025.112867 ; https://doi.org/10.1177/1097196304042436 |
| OpenHAM과 hamopy의 공개 회귀/벤치마크를 외부 참조로 사용하고 라이선스 및 미지원 기능을 추적 | https://github.com/ghorwin/OpenHAM ; https://github.com/srouchier/hamopy ; https://github.com/ghorwin/OpenHAM/issues/13 ; https://pypi.org/project/hamopy/ |
| 석고 다주기 실제 질량·제품 내부 T 원자료를 확보하거나 새로 측정한 후 봉인 평가; 주기 drift와 온도 극값 시각을 함께 채점 | https://www.iso.org/standard/42167.html ; https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ ; https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 |
| 이력 기억과 물리 상태의 정확한 복원 시험을 추가하고 현재 독립 정확도 합격 보류 | https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.1520/JAI100265 ; 본 보고서 §6의 비교 및 데이터 결손 |
