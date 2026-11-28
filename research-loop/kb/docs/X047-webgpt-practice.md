---
id: X047-webgpt-practice
question_id: X047
domain: manufacturing-processes
source: webgpt-practice
title: 전지 초기 활성화와 후속 수명
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #24 — 전극 제조 이후 활성화 공정의 생산능력과 제품 수명이 서로 연결되도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X047 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X047 실무 심층 보고서 — 배터리 화성 시간·초기 품질·수명의 생산 승인 계약

- 조사 기준일: 2026-11-28
- 대상: TAKT의 배터리 셀 제조 공정 어댑터, 설비 자원·유틸리티 장부 및 품질 분석
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X047/webgpt.md (master에서 읽음, blob 98c0b40de71db439fd6b386ff9e17beba08ba751). 일반 보고서의 전기화학 모델·학술 논문 비교·기본 검증 절차는 되풀이하지 않고 생산시설, 산업 시험, 벤더 계측 및 출하 승인에 집중한다. 질문에서 지정한 세 자료와 모델 근거는 필요한 범위에서 다시 확인했다.
- 판정: **조건부 채택. 전기화학적 화성만 최적화하지 말고, 검사 결과가 확정된 합격 셀당 설비 점유·에너지·비용과 실제 사용 가능 수명을 최적화한다.**
- 표기: [확립] 정의·측정 절차·조건이 명시된 결과, [관행] 산업 가이드/장비 사용법(의무 표준 아님), [벤더] 공급사 사양·사례(독립 검증 아님), [제안] TAKT 구현·판정 규칙, [논쟁/한계] 일반화할 수 없는 해석, not found = 이번 조사에서 확인하지 못한 근거(없다는 증명 아님).
- 가정: 액체 전해질 리튬이온 풀셀, 우선 흑연계 음극의 NMC 파우치. 양산 프로파일의 정확한 화학계, 치수, 상하한 전압, 압력, 온도, 품질 허용치, 설비 BOM 및 전력단가는 미제공. 따라서 아래 산업 예시를 실제 설비의 운전 지시 또는 기본 허용값으로 쓰지 않는다. 실제 생산 적용에는 제조사 승인·안전 검증이 선행되어야 한다.

## 0. 실무 시각에서 달라지는 결론

일반 연구에서 유망한 화성 레시피를 찾아도 생산에서는 (a) 채널·챔버·압착 트레이·숙성 랙의 점유를 줄였는가, (b) 계측기와 접촉부의 오차가 품질 신호를 왜곡하지 않았는가, (c) 동일 출하 규격과 독립 안전시험을 통과했는가, (d) 후속 사용 가능 에너지·출력이 실제 요구치를 만족하는 기간을 연장했는가를 각각 확인해야 한다.

새 근거의 핵심은 다음과 같다.

- PEM/RWTH Aachen–VDMA의 2026년 제조 공정 가이드는 흑연계 화성의 전기적 단계에 최대 15시간, 후속 숙성에 최대 3주라는 별개의 규모를 제시한다. 생산 장비의 병목을 두 단계로 분리한다. 출처: https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf
- Keysight BT2200 장비 매뉴얼은 충전 전력 변환 효율 80% 이상, 방전 75% 이상, 섀시 고정 손실 약 450 W를 명시한다. 공장 AC 계량값을 셀 단자 Wh와 동일시할 수 없다. 출처: https://www.keysight.com/bh/en/assets/9924-01609/user-manuals/BT2200-Series-Operating-and-Service-Guide.pdf
- DOE/USABC 2025년 시험 매뉴얼 Rev.4는 사용 가능 에너지·출력 및 기타 성능 목표를 만족하지 못하는 시점을 수명 종료로 평가한다. 시험 중단 시점과 EOL을 구분한다. 출처: https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf
- Stock 등(2024)의 생산공정 연구는 4 Ah NMC622/흑연 셀에서 53.3→2.4 h의 화성 단축 및 평균 수명 +6.6%를 보고하지만 별도 72 h 숙성과 다수 진단을 거쳤다. 빠른 화성의 다른 방식인 5.3 h는 평균 수명이 감소했다. 상업 공장 합격률과 안전시험까지 검증한 사례는 아니다. 출처: https://doi.org/10.1016/j.jpowsour.2024.234858
- Hioki의 생산용 AC-IR/OCV 선별과 Keysight의 정전위 자기방전 전류 측정은 실제 장비로 가능한 관측이다. 그러나 생산 선별 신호만으로 수명 및 안전을 확정할 수 없다. 출처: https://www.hioki.com/us-en/industries-solutions/manufacturing/liion-internal-test.html ; https://www.keysight.com/my/en/use-cases/reduce-battery-aging-time.html

따라서 기존 화성 모델을 없애는 것이 아니라 실제 설비·시험 계층을 전후에 추가한다. 승인된 레시피 근방에서 시간/전력/초기 특성 재현을 먼저 검증하고 장기 수명은 별도 증거가 있는 확률 모델로 운영한다.

## 1. 양산 현장이 정의하는 공정과 자원

### 1.1 제조사·협회·국가연구소가 제시하는 시간과 범위

| 발행자/연도/자료 종류 | 보고된 시간 또는 조건 | 해석 및 출처 |
|---|---|---|
| PEM RWTH Aachen·VDMA, 2026, Production Process of a Lithium-Ion Battery Cell, 5판 | 첫 충전 약 0.1–0.5 C, 이후 단계적으로 C-rate 증가; 화성 최대 15 h | 제조사와 셀 설계에 의존하는 산업 가이드이지 보편 안전 한계가 아님. https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf |
| 같은 2026 가이드, aging | 시작 SOC 30–80%, 실온 약 20–25°C, 고온 약 30–50°C, 최대 3주 | 별도 품질 결정 공정. 이 범위 전체가 임의로 조합 가능한 승인 운전창은 아님. 위와 동일 URL: https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf |
| Sarah Michaelis 등, VDMA/PEM/Fraunhofer ISI, 2023, Roadmap Battery Production Equipment 2030, Update 2023 | 시나리오 가정: 함침 6 h, 화성 24 h, 숙성 2.5주; 화성·숙성·EOL 시험 전체 약 1.5–3주 및 셀 비용 약 1/3(로드맵의 문헌 인용 추정) | 시나리오 및 로드맵 수치, 개별 공장 실측 아님. pp. 28–29, 113–117. https://vdma-branchenfuehrer.de/fileadmin/battprod/downloads/VDMA_Batterieproduktion_Roadmap_2023_EN__1_.pdf |
| K. W. Knehr, J. J. Kubal, P. A. Nelson, S. Ahmed, 2022, Argonne National Laboratory, BatPaC v5.0, ANL/CSE-22/1 §9.3.3 | 상온 숙성 1–2일, 예비 화성·탈기·최종 밀봉을 거쳐 제어 환경에서 화성 사이클 및 숙성 1–2주 | 비용 모델의 설계 가정. 실제 레시피는 독점 정보여서 개별 세부 공정 비용 분할을 제공하지 않음. https://doi.org/10.2172/1877590 ; https://static.nhtsa.gov/nhtsa/downloads/CAFE/2023-NPRM-LD-2b3-2027-2035/Argonne-Databases/Documentation/BatPaC%20v5%20Manual-July%202022.pdf |
| Infineon, Battery formation and testing, 웹 기술자료(발행연도 not found) | 활성화 충전 사이클 최대 20 h | 전력전자 장비 설계 맥락의 설명이며 숙성·전수 등급 검사 포함 시간 아님. https://www.infineon.com/applications/industrial/battery-formation |

15 h, 20 h, 24 h, 1–2주가 서로 다른 자료에 등장한다고 해서 성능이 매년 정량적으로 개선됐다는 시계열을 만들 수 없다. 공정 경계와 자료의 성격이 다르다. 연도별 동일 셀의 실제 공장 시간 변화 자료: not found.

### 1.2 공정 자원 모형 — [제안]

아래 연결은 2026 VDMA 가이드의 화성 트레이·압착, 탈기, 숙성 및 Argonne BatPaC의 선별·검사·운반 설비 구분을 모델로 옮긴 것이다. 실제 제품에서 순서 및 반복 횟수는 달라질 수 있다.

| 단계 | 점유 자원 | 셀에 남기는 관측/상태 | 주요 실패/재작업 |
|---|---|---|---|
| 주입 후 함침 | 온도 조절 랙, 트레이 | 주입량, 시간, 온도, upstream lot, 함침 완료 여부 | 누액, 함침 미완료 |
| 예비 화성 | 독립 전기 채널, 온도·압력 제어 트레이 | 초기 V/I/T, 전하량, 접촉 점검, 첫 충전 곡선 | 접촉 불량, 이상 전압·온도 |
| 화성 | 채널, 전원 변환기, 공통 DC 링크, 압착 장치 | 충방전량, CE, 에너지, 단계 완료·중단 | 레시피 중단, 불균일 상태 |
| 탈기·밀봉 | 진공 탈기/배기처리, 절단·밀봉, 필요 시 2차 주입 | 탈기 전후 질량/두께, 검사 결과 | 가스 잔존, 밀봉 불량 |
| 숙성 | 랙 위치·챔버, OCV 계측기 또는 정전위 계측기 | 자기방전, OCV 이력, T, 검사 상태 | 이상 방전, 재검 필요 |
| 최종 성능·외관 검사/등급 | 테스터·운반·분류 장치 | 절대 Ah·Wh·IR, 치수·질량, bin, 합불 | 불합격·격리·재작업 |
| 출하/후속 조립 | 합격 재고 | 승인된 등급, 이력, 사용조건별 수명분포 | 불합격/미결 출하 금지 |

근거: https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf ; https://doi.org/10.2172/1877590 ; https://www.chromausa.com/product/battery-cell-formation-turnkey-solution/

공장 가동시간을 h, 셀 투입률을 \(\lambda\) [cell/h], 단계 평균 체류시간을 \(W_s\) [h]라고 정의하면 정상상태의 평균 재공은 Little 관계에 의해 \(L_s=\lambda W_s\) [cell]이다(유량 보존에서 유도). 유효 사용률 \(u_s\)인 동시 점유 자리 \(M_s\)에 대해 이상적인 계획 용량은

$$
\lambda_{\max,s}\simeq\frac{M_s u_s}{\mathbb E[W_{\mathrm{occupancy},s}]},\qquad
\lambda_{\max,line}\le\min_s \lambda_{\max,s}.
$$

\(W_{\mathrm{occupancy},s}\)는 셀 한 개가 점유한 시간으로 로딩, 유지, 지연, 검사가 자원을 해제하지 않으면 포함한다. \(u_s\)는 0–1, 설비 손실을 체류시간과 사용률에 중복 반영하지 않는다. 병렬 배치의 트레이 단위·공유 자원 제약에서는 이 근사 대신 이산사건으로 계산한다. 공식은 본 보고서의 자원 장부 정의이며 산업적 자원 구조의 근거는 위 VDMA 및 BatPaC 자료이다.

**산술 예시(실측 아님).** VDMA 2023 시나리오의 24 h 화성과 2.5주 숙성을 사용하고 하루 1,000셀 투입, 24시간 연속, 대기·불량 없음으로 가정하면 화성 채널 1,000개, 숙성 공간 17,500개가 평균 필요하다. 화성만 12 h로 절반 줄여도 숙성 공간 수요는 그대로다. 화성과 숙성의 경과시간 합은 18.5일에서 18일로 감소(약 2.7%); 화성 채널 필요량은 500개로 감소(50%). 현장 최적화 목표가 리드타임인지 CAPEX인지 명시해야 한다. 근거가 된 시간: https://vdma-branchenfuehrer.de/fileadmin/battprod/downloads/VDMA_Batterieproduktion_Roadmap_2023_EN__1_.pdf ; 나머지 수치는 명시한 예시 가정과 산술.

### 1.3 비용의 실무 기준

[관행/계획 사례] VDMA 2026 가이드의 10 GWh/년, 약 3천만 개/년, 80 Ah 파우치 시나리오는 화성 장비 투자 €65–95m, 숙성 장비 €15–45m을 제시한다. 해당 가정의 범위로만 보존하며, TAKT의 실공장 견적이나 현재 구매가로 사용하지 않는다. 출처: https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf

[계획 사례] Argonne BatPaC 기준 공장은 NMC811/흑연 68 Ah 셀, 연간 500,000개의 100 kWh 팩, 팩당 400셀, 연 320일의 3교대 운전을 전제로 한다. 보고된 95% 셀 수율 역시 계획 모델 가정이지 화성 개선의 효과량이 아니다. 출처: https://doi.org/10.2172/1877590 ; https://static.nhtsa.gov/nhtsa/downloads/CAFE/2023-NPRM-LD-2b3-2027-2035/Argonne-Databases/Documentation/BatPaC%20v5%20Manual-July%202022.pdf

[제안] CAPEX 비교 시 기준 설비의 감가상각과 후보 설비 추가 투자, 계량 전력, 온도 조절·안전·환기, 트레이, 검사·재검, 폐기, 소모품 및 공간 비용을 분리한다. 생산 공장의 개별 레시피별 실제 비용과 독립 회계자료: not found.

## 2. 표준을 레시피가 아니라 측정 및 승인 계약으로 사용

### 2.1 적용 층위

| 표준/가이드, 발행기관·연도 | 공개 범위 확인 결과 | TAKT 적용과 금지 사항 | URL |
|---|---|---|---|
| IEC 62660-1:2018, IEC TC21 | 자동차 구동 셀 성능 및 수명 시험 | 용량, 에너지, 출력, 저장·사이클 수명에 시험 ID 부여. 화성 레시피 표준으로 오해 금지 | https://webstore.iec.ch/en/publication/28965 |
| IEC 62660-3:2022, IEC TC21 | 자동차 구동 셀 및 셀 블록의 안전 시험 및 합격 기준. 제조사 지정 전압·전류·온도 운전 범위가 전제 | 제품 운전 범위를 프로파일에 저장. 수명 모델로 안전 시험 면제 금지 | https://webstore.iec.ch/en/publication/65084 |
| ISO 12405-4:2018, ISO TC22/SC37 | 자동차 구동용 팩·시스템 성능 및 신뢰성·전기 기능 시험. 셀 시험은 IEC 62660 참조 | 셀 등급 결과와 팩 성능을 구분 | https://www.iso.org/standard/71407.html |
| IEC 62619:2022, IEC TC21/SC21A | 산업·정치형(ESS 등) 및 산업 이동용 리튬 셀·배터리 안전; 충돌 시 특별 용도 IEC 표준 우선 | 자동차 셀의 시험 계약을 AGV/ESS에 그대로 옮기지 않음 | https://webstore.iec.ch/en/publication/64073 |
| SAE J2464_202108, SAE International, 2021 | 차량용 RESS 셀/모듈/팩의 비정상 조건 대응 평가 지침; 자체 합불 기준은 정하지 않음 | 별도 abuse 시험 결과 기록, J2464 시행만으로 합격 판정하지 않음 | https://doi.org/10.4271/J2464_202108 |
| UN Manual of Tests and Criteria Rev.8(2023), Amendment 1(2025), UNECE | 위험물 운송 시험, 리튬 셀/배터리 subsection 38.3 포함 | 운송 적합 상태를 별도 관리; 운전수명/화성 품질과 대체 불가 | https://unece.org/transport/dangerous-goods/rev8-files |
| DOE/USABC, Lee Walker 주저자, INL/MIS-25-83864, Battery Test Manual for Electric Vehicles Rev.4, 2025-10 | 셀 단위 성능과 수명 특성화, 정기 RPT, 에너지·출력·자기방전 목표 | 실제 사용조건에 연결된 평가법; 80% 용량 EOL과 구별 | https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf |
| AIAG Quality Core Tools, AIAG/VDA FMEA, AIAG 공식 설명(웹, 발행연도 not found) | APQP, Control Plan, PPAP, FMEA, SPC, MSA 등 제조품질 관리 도구 | 레시피 변경·장비 교정·실패 모드·변경 승인 계약의 틀 | https://www.aiag.org/expertise-areas/quality/quality-core-tools |

유료 IEC/ISO/SAE 전체 조항 및 제품별 세부 합격값: not found(공개 개요만 확인). SEMI, ASTM, VDI, VDA의 화학계별 보편 화성 레시피 시간·최대 허용 C-rate·수명 회귀 계수 규격: not found. 해당 표준 체계에 관련 문서가 전혀 없다는 주장은 하지 않는다. UN 38.3도 공개 개정 목록 수준으로 참조하며 상세 시험 절차를 이 보고서에서 재현하지 않는다.

### 2.2 USABC Rev.4의 실제 시험 계약

2025년 11월 19일 게시된 공식 최신 확인 매뉴얼의 작성 월은 2025년 10월이다. Lee Walker(INL), DOE/USABC 기술자문위원회(포드·Stellantis·GM 연락 담당자) 참여. 이전 2015판을 최신으로 사용하지 않는다. 출처: https://uscar.org/usabc/manuals-models/ ; https://uscar.org/wpfd_file/electric-vehicle-test-manual/ ; https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf

[확립: 매뉴얼 정의] §4.2의 기준 성능시험(RPT) 시점 t0는 사용수명 시험 직전이다. t1에서 같은 시험의 용량·에너지 손실률은

$$
f_Q(t_1)=100(1-Q(t_1)/Q(t_0)),\qquad
f_E(t_1)=100(1-E(t_1)/E(t_0)).
$$

\(Q\)는 Ah/cell, \(E\)는 Wh/cell, 두 결과는 %. 분모는 출하 명목용량이나 첫 화성 충전량이 아닌 RPT0 실측량이다. §3.4.2는 명목용량과 실제 사용 전압창의 용량을 구분하며 HPPC 펄스가 제거한 전하를 SOC 구간 계산에 포함한다. 근거: https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf

[확립: 매뉴얼 기준] §3.6 및 §4.6 자기방전 시험은 30°C에서 명목 30일의 휴지와 C/3 방전 에너지 평가를 사용한다. 사전 C/3 완전 방전 에너지를 \(E_b\), 휴지 전후 부분 방전 에너지를 \(E_1,E_2\)라 정의하면

$$
SD_E=100\frac{E_b-(E_1+E_2)}{E_b}\quad[\%/\text{시험기간}].
$$

\(E_b,E_1,E_2\)는 Wh, 동일 전압·전류 시험법. 매뉴얼의 비교 목표는 월 1% 미만이다. 이는 EV 개발 목표이고 모든 공장 출하 선별에 적용되는 보편 합격값이 아니다. 휴지 후 재충전·재시험에서 확인한 비가역 손실과 위 임시 사용 가능 에너지 감소를 구별한다. 출처: https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf (pp.19,38, Table 1).

[확립: 매뉴얼 §4.8] 수명 시험은 반복 RPT의 출력/에너지 등을 평가하여 제품 목표 미달을 확인한다. 단지 시험이 종료됐다는 사실과 수명 종료는 같지 않다. 목표 달성 후 비용상 중단하면 여전히 EOL에 도달하지 않았을 수 있다. 목표 미달 원인을 기록한다. 출처: https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf (pp.22,39).

[제안] 양산용 예측 대상 두 종류를 동시에 둔다.

$$
N_{80}=\inf\{n:Q_n/Q_0<0.8\},\quad
N_{\rm req}=\inf\{n:E_{\rm use,n}<E_{\min}\ \lor\ P_{\rm dis,n}<P_{\min}\ \lor\ P_{\rm regen,n}<P_{\rm regen,min}\ \lor\ SD_n>SD_{\max}\}.
$$

\(n\)은 고정된 사용시험 프로파일 완료 횟수, \(Q_n\) Ah, \(E_{\rm use,n}\) Wh(목표 출력/전압창에서 사용 가능한 에너지), \(P\) W, \(SD\) %/정해진 기간. 0.8은 비교용 수명 지표의 정의이며 USABC의 공통 EOL 기준이라고 주장하지 않는다. \(N_{\rm req}\)의 한계값은 제품별 계약에서 설정하고 안전 불합격은 별도 강제 차단한다. 시험 RPT 사이 발생한 종료를 관측했다면 구간 검열로, 무사히 시험 중단한 셀은 우측 검열로 표현한다. USABC가 권고하는 보고 방식과 모델 학습 레이블의 구간 검열은 별개로 기록한다.

2025 USABC EV 셀 개발 목표(30°C EOL)의 예시: 30 s 방전 출력밀도 1500 W/L, 사용 가능 에너지밀도 700 Wh/L, DST 1000 사이클(100% fast charge), 달력 수명 15년, 자기방전 <1%/월. 이 값은 해당 목표 열(일반 EV cell level)에서 읽은 것이며 제조 화성 레시피의 목표치가 아니다. 고에너지/저비용 열은 별도 목표를 가진다. 출처: https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf (Table 1).

## 3. 화성 전·등급 전 실제로 얻을 수 있는 값

### 3.1 벤더·장비 사양

| 공급사/문서 | 공개 사양 또는 기능 | 시뮬레이터 해석 및 근거 |
|---|---|---|
| Keysight BT2200 Operating and Service Guide, 2018–2024 저작권 표기, p.12 | BT2204A/B 장착 섀시 256채널(6 A 정격), BT2205A 장착 섀시 16채널(100 A 정격), 구성 조정 가능 | 채널 정격 및 물리 채널 수는 구성별로 저장. 실제 셀 허용 전류와 다름. https://www.keysight.com/bh/en/assets/9924-01609/user-manuals/BT2200-Series-Operating-and-Service-Guide.pdf |
| Digatron MCFT-BD, Formation & Grading, 연도 not found | 작은 셀의 2 A·6 V급 장치, 전류 범위 변경 옵션, 공통 DC 링크, 모듈화 | 채널별 전류 범위와 회생 전력 공유 자원을 모델화. https://www.digatron.com/en-us/Products/Production/Lithium/Formation-Grading |
| Chroma 17000 turnkey solution, 연도 not found | 바코드 연결부터 최종 binning까지의 시험·운반·생산관리 통합 | 전 공정 셀 ID와 채널 ID를 보존. 17000 전체 시스템/다른 제품의 팩용 수치를 셀 사양으로 차용하지 않음. https://www.chromausa.com/product/battery-cell-formation-turnkey-solution/ |
| Hioki BT6065/BT6075, 연도 not found | OCV/AC-IR 인라인·등급 검사; 최대 DCV 표시 분해능 각각 10 µV/1 µV, AC-IR 분해능 0.01 µΩ | 분해능 ≠ 정확도 ≠ 반복성. 장비 모델·교정·측정 범위·오차 저장. https://www.hioki.com/global/products/resistance-meters/battery/id_1266730 |
| Hioki, Lithium-ion Battery Internal Resistance Testing, 연도 not found | 생산라인에서 AC-IR 측정, 알려진 정상 셀과 비교해 이상 검출 | AC-IR 값은 특정 펄스의 DCIR과 다른 관측. https://www.hioki.com/us-en/industries-solutions/manufacturing/liion-internal-test.html |
| Keysight, self-discharge application notes, 연도 not found | 기존 ΔOCV 방식과 정전위 미소 전류 방식, 노이즈 제거·채널별 응답 시간·선별 한계 설정 기술자료 | 검사 방법을 교체하면 관측 모형과 합격 규칙을 재교정. https://www.keysight.com/us/en/assets/3121-1020/application-notes/Defining-Self-Discharge-Screening-Limits-for-Lithium-Ion-Battery-Cells.pdf ; https://www.keysight.com/us/en/assets/7018-06971/application-notes/5992-3979.pdf |

벤더 사양은 가능 범위 또는 제품 설명이고, 공장 설치 후의 유효 불확도·고장률·실제 속도·셀 수명 향상 보증이 아니다.

### 3.2 계측 계약 및 측정 오류 — [제안]

| 단계 | 데이터 필드 및 단위 | 생산상 의미 |
|---|---|---|
| 투입 | cell_id, lot_id, chemistry, electrode batch, coating mass loading [mg/cm²], electrolyte fill [g 또는 mL], wetting dwell [h], fixture_id | 원인 추적. 초기 품질을 모두 화성 레시피 영향으로 간주하지 않음 |
| 화성 | recipe revision, step_id, I_set/I_meas [A], V_set/V_meas [V], t [s], chamber T_set/T_actual, cell surface T [°C], pressure [Pa], channel_id, calibration_id | 실제와 설정값, 셀과 공정 환경의 온도 분리. K 변환은 물리 계산 시 |
| 첫 사이클 종료 | Q_ch1, Q_dis1 [Ah], Q_irr1 [Ah], ICE [%] | 초기 손실의 관측 대리지표 |
| 숙성/검사 | OCV_before/after [V], rest time [h], I_sd [A], ACIR [Ω], AC frequency [Hz], DCIR [Ω], pulse amplitude [A], pulse length [s], SOC, absolute Q0 [Ah], E0 [Wh], thickness [mm], mass [g], leak/insulation flags | 어느 시험을 언제 완료했는지와 불확도 기록 |
| 등급 직전 | measurement timestamp, available_at, pass/reject/unknown, bin_spec revision, missing reason | 미래 시험 정보 누수 차단 |
| 사용수명 시험 | usage_protocol, RPT0, RPT_n, elapsed day, cycles, Ah, Wh, power, failure_type, censor flag | 학습 목표로만 사용(등급 전 입력 금지) |

근거: 제조 단계와 관측 https://doi.org/10.2172/1877590 ; 장비 통합 https://www.chromausa.com/product/battery-cell-formation-turnkey-solution/ ; ACIR https://www.hioki.com/us-en/industries-solutions/manufacturing/liion-internal-test.html ; 측정 방법 및 RPT https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf ; 업스트림 추적 사례 https://www.voltaiq.com/blog/erratic-capacity-traced-to-slurry

[제안: 오차 모형] 충전 양의 부호로 채널 전압과 셀 단자 전압을 분리한다.

$$
V_{\rm ch}=V_{\rm cell}+I R_{\rm contact}+b_V+\epsilon_V,\qquad
I_m=I+b_I+g_I I+\epsilon_I.
$$

\(R_{\rm contact}\)는 리드·접촉 저항의 유효 합 [Ω], \(b_V,b_I\)는 영점 바이어스 [V,A], \(g_I\)는 무차원 이득 오차, \(\epsilon\)은 반복 측정 잔차. 실제 4선식 센싱이 셀 탭에서 이루어져 전압 측정에서 해당 접촉강하가 제거되면 관측 모형에서 항을 제외하고 전력 및 열 장부에는 실제 접촉 손실을 기록한다. 접촉부 발열은 \(I^2R_{\rm contact}\) [W]. 셀 자체 발열로 가산하지 않는다. 장비가 온도·전류 제어를 벗어나면 데이터를 정상 화성으로 분류하지 않는다. 접촉 핀 요구 및 계측기 근거: https://www.digatron.com/en-us/Products/Production/Lithium/Formation-Grading ; https://www.keysight.com/bh/en/assets/9924-01609/user-manuals/BT2200-Series-Operating-and-Service-Guide.pdf

MSA 제안: 동일 셀/표준저항으로 반복·채널·날짜·온도·치구 효과를 분해한다. 편향 \(b=\overline{y_m-y_{\rm ref}}\), 반복 표준편차 \(s_r=\sqrt{\sum (y_j-\bar y)^2/(m-1)}\)로 정의한다. \(m\)은 반복 수, 두 수치는 측정량과 같은 단위. 규격과 비교할 수 있는 불확도 \(U\)가 있을 때 상한 규격 \(L_{\max}\)에 대해 \(y+U\le L_{\max}\)이면 통과 후보, \(y-U>L_{\max}\)이면 불합격, 나머지는 재검/판정 유보로 두는 보수적 규칙을 제안한다. 이를 AIAG의 강제 수치 규칙이라고 주장하지 않는다. 기준값·허용 불확도는 고객/공정별 계약 사항. MSA/Control Plan의 산업적 근거: https://www.aiag.org/expertise-areas/quality/quality-core-tools

### 3.3 저항과 자기방전 — 실무가 필요한 두 모델

[확립: 정의] 펄스 저항은 \(R_{\rm dc}(\tau)=|\Delta V(\tau)|/|\Delta I|\) [Ω]. \(\tau\)는 펄스 시작 후 경과시간 [s]. AC 저항은 계측 주파수의 복소 임피던스 \(Z(\omega)=\tilde V/\tilde I\) [Ω]에서 해당 계측기가 정의하는 성분을 취한다. \(\omega=2\pi f\), \(f\) Hz. AC의 위상·실수부 또는 장치 보고 정의를 보존한다. DCIR과 ACIR의 수치 일치를 가정하지 않는다. 출처: https://www.hioki.com/us-en/industries-solutions/manufacturing/liion-internal-test.html ; https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf (§4.4.2).

[제안: 평형 근사] \(z\)를 0–1 SOC, \(Q_r\)를 해당 셀 기준 Ah, 휴지시간을 \(h\) [hour], 자기방전전류 \(I_{\rm sd}\ge0\) [A]라 놓으면

$$
dz/dh=-I_{\rm sd}/Q_r,\quad
\Delta V_{\rm obs}=U(z_1,T_1)-U(z_0,T_0)+\Delta v_{\rm relax}+b_{\Delta V}+\epsilon.
$$

\(U\) [V]는 평형 OCV, \(T\)는 K. 충분한 휴지, 등온, 작은 변화, 알려진 비영 OCV 기울기 \(U_z=\partial U/\partial z\) [V/SOC]에서

$$
I_{\rm sd}\approx\frac{Q_r}{U_z}\frac{V_0-V_1}{\Delta h}.
$$

단위 A. \(U_z\)가 작거나 전압 완화가 계속되면 역산의 불확도가 커지므로 직접 정전위 전류법 등 별도 시험으로 넘긴다. 정전위법은 외부 공급 전류가 초기 과도현상을 지나 손실 전류에 접근한다는 가정이 필요하다. 측정 노이즈·온도·SOC·채널 안정화 조건을 모델로 둔다. Keysight 기술 근거: https://www.keysight.com/se/en/use-cases/characterizing-self-discharge-current.html ; https://www.keysight.com/zz/en/use-cases/measure-lithium-ion-cell-self-discharge-current.html ; https://www.keysight.com/us/en/assets/7018-06971/application-notes/5992-3979.pdf

VDMA 2026 aging 가이드는 주당 5 mV 초과 전압 손실을 내부 단락 가능성의 예로 든다. 특정 SOC·온도·화학계의 정상 분포나 합격 한계가 제공된 것이 아니므로 이 숫자를 모든 셀에 적용하지 않는다. 출처: https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf

Keysight는 정전위 방식으로 숙성 검사 시간을 수일에서 수시간으로 줄일 수 있다고 제시한다. 다른 문서는 일부 계측에서 수분을 언급하나 노이즈 및 분류 신뢰성도 논한다. 이 시간은 장비의 관측 시간이며 모든 화학계의 안정화·신뢰성 승인·숙성 전체 제거의 증거가 아니다. 출처: https://www.keysight.com/my/en/use-cases/reduce-battery-aging-time.html ; https://www.keysight.com/us/en/assets/7018-06971/application-notes/5992-3979.pdf

**운영 판정:** 기존 ΔOCV 검사와 새로운 직접 전류 검사에서 정상/의심 셀을 함께 시험해 거짓 합격·거짓 불합격을 비교한 뒤에만 대체한다. 시험값의 상관계수만으로는 충분하지 않다.

## 4. 전하·에너지·SEI 및 수명: 계측 가능한 축약식

### 4.1 전하·단자 에너지 적분 — [확립: 정의]

충전 I>0, 시간 t [s], \(I_+=\max(I,0), I_-=\max(-I,0)\). 단자 전압 V [V].

$$
Q_c={1\over3600}\int I_+dt,\quad Q_d={1\over3600}\int I_-dt\quad[\mathrm{Ah/cell}],
$$
$$
E_c={1\over3600}\int VI_+dt,\quad E_d={1\over3600}\int VI_-dt\quad[\mathrm{Wh/cell}].
$$
$$
Q_{\rm irr,1}^{obs}=Q_{c,1}-Q_{d,1},\quad ICE=100Q_{d,1}/Q_{c,1},\quad EE=100E_d/E_c.
$$

같은 시작·종료 상태와 완결된 주기를 비교한다. 분모가 0이면 미정의. \(Q_{\rm irr,1}^{obs}\)는 첫 충전 후 회수되지 않은 전하량이지 SEI 두께나 순수 활성 리튬 손실의 독립 실측은 아니다. 전압창·충전 종료 전류·온도·SOC 차이를 포함할 수 있다. 단자 순에너지 \(E_c-E_d\)도 SOC 불일치가 있으면 전부 열로 해석할 수 없다. 근거: USABC 성능시험 및 효율 보고 §4.2 https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf ; 초기 손실/후속 수명 해석 https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1016/j.joule.2021.09.015

[제안] 실제 기록 간격으로 사다리꼴 적분하고, CC/CV 전환과 전류 방향 변경을 보간/이벤트 분할한다. 누락 구간을 임의로 0 A로 채우지 않는다. 사이클러 자체 Ah/Wh와 독립 계산값을 대조하며 계측계 바이어스를 별도 보존한다.

### 4.2 전원 변환기·공유 DC 링크와 실제 전력 — 새 근거

Keysight BT2200 Series Guide(2018–2024), p.12의 장비 설명은 충전 변환 효율 80% 이상, 방전 효율 75% 이상 및 약 450 W의 섀시/인터페이스 고정 손실을 제시한다. 방전에너지는 다른 충전 셀로 공급하거나 AC 선로로 회생된다. 출처: https://www.keysight.com/bh/en/assets/9924-01609/user-manuals/BT2200-Series-Operating-and-Service-Guide.pdf

[제안] 섀시 전체 \(m\)개 채널에 대해 순간 유효 전력을 모델링한다.

$$
P_{\rm bus,c}=\sum_{i=1}^{m}V_i I_{i,+}/\eta_{c,i},
\quad
P_{\rm bus,d}=\sum_{i=1}^{m}\eta_{d,i} V_i I_{i,-}.
$$
$$
P_{\rm net}=P_{\rm bus,c}-P_{\rm bus,d}+P_{\rm idle}+P_{\rm aux}+P_{\rm HVAC}.
$$
$$
E_{\rm import}={1\over3600}\int\max(P_{\rm net},0)dt,\quad
E_{\rm export}={1\over3600}\int\max(-P_{\rm net},0)dt.
$$

전력 W, 효율 무차원, 에너지 Wh/섀시 또는 공장 계량 경계. 위 식은 변환효율을 해당 측정 경계까지 포함한 등가 장부다. DC–DC와 AC–DC 효율을 따로 쓸 경우 버스 순전력에 후단 효율을 따로 적용한다. 효율 사양에 이미 포함된 고정 손실을 중복 합산하지 않고 동일 장비 운전점에서 재교정한다. AC 수출이 불가한 설비는 잉여 전력 제한·소산 경로를 명시하며 음의 전력량을 임의로 수익 처리하지 않는다. 소비·회생 시점이 다른 채널은 동시점에서 합산해 중복 절감 방지. 실제 계량값이 있으면 우선 사용한다. Digatron 공통 DC 링크의 근거: https://www.digatron.com/en-us/Products/Production/Lithium/Formation-Grading

**가상 산술 예시:** 한 셀 주기에서 단자 충전 100 Wh, 방전 85 Wh, \(\eta_c=0.80,\eta_d=0.75\), 보조·고정 손실 제외, 모든 회생 에너지 사용 가능 가정이면 환산 순전력 에너지는 \(100/0.8-85(0.75)=61.25\) Wh. 회생을 못 쓰면 충전분 125 Wh(별도 방전 처리 및 HVAC 제외)이다. 단자 순에너지 15 Wh와 다르다. 100/85는 예시, 효율은 위 Keysight 장비의 예시 사양 경계에서 택한 값이며 공장의 절감 실측이 아니다.

[벤더 실제 적용 사례] Keysight의 e-bike/ESS용 6 Ah·25 Ah 셀 제조업체 사례는 기존 장비 교체 후 순에너지 소비 30% 및 제조 면적 60% 감소를 보고한다. 기존 치구 재사용·회생 장비 도입 사례로, 독립 전력계 자료·동일 화학계의 수명 검증·절대 비용 및 합격률 분모는 not found. 출처: https://www.keysight.com/us/en/assets/7018-06642/case-studies/5992-4009.pdf

효율은 부하·채널 수·온도·변환 모드별로 측정한다. 장비 사양의 효율 최솟값을 전체 라인/HVAC 효율로 확대하지 않는다. 벤더별 효율 맵 및 AC 계측과 셀 장기수명이 연결된 공개 원시 자료: not found.

### 4.3 생산 지표로 교정하는 SEI 축약 상태 — [제안/논쟁적 적용]

일반 보고서의 상세 SEI 식을 전부 재수록하지 않는다. 실무 최소 상태는 (1) 전하당량으로 표현한 비가역 소모 \(L\) [Ah], (2) 계면의 유효 두께 \(\delta\) [m], (3) 측정된 초기 Q0/R/자기방전 및 별도 결함 위험이다. PyBaMM v26.3.0의 SEI 구현은 solvent-diffusion limited 및 ec reaction limited 등 서로 다른 선택지를 제공한다. 여기서 산업 설비에 연결할 후보를 다음처럼 양수 반응량으로 정의한다.

$$
j_{\rm sei}={F c_s\over 1/k_s+\delta/D_s},\quad
{d\delta\over dt}={\bar V_{\rm sei} j_{\rm sei}\over n_e F},\quad
{dL\over dt}={A_{\rm eff}j_{\rm sei}\over3600}.
$$

\(j_{\rm sei}\) [A/m²], \(F\) [C/mol], \(c_s\) [mol/m³], \(k_s\) [m/s], \(D_s\) [m²/s], \(\bar V_{\rm sei}\) [m³/mol], \(n_e\) 생성물 mol당 전자 mol수, \(A_{\rm eff}\) 내부 반응 면적 [m²]. 첫 식은 1전자 용매 반응의 직렬 제한 형태이고 다른 화학양론은 일관되게 수정한다. 온도 영향 후보로 \(D_s(T)=D_{s,r}\exp[-E_a/R_g(1/T-1/T_r)]\), \(E_a\) [J/mol], \(R_g\) [J/(mol·K)], T,K 사용. 유효 반응계수도 독립적으로 교정한다. \(k_s\)의 전위 의존성은 음극 국소 전위에 의해 결정되는 모델이므로 풀셀 단자전압만으로 확인되지 않는다.

확산 제한, 일정 온도·농도·면적일 때 \(\delta^2(t)-\delta_0^2=2Kt\), \(K=\bar V_{\rm sei}c_s D_s/n_e\) [m²/s]. 상태 전환의 후보이지 초기 화성 전체에 이 근사가 맞는다는 뜻이 아니다. 근거: Manmi, Tuchel, Kendrick, Brosa Planella (2024), Journal of the Electrochemical Society 171, 100530 https://doi.org/10.1149/1945-7111/ad8548 ; PyBaMM 버전 고정 구현 https://docs.pybamm.org/en/v26.3.0/_modules/pybamm/models/submodels/interface/sei/sei_growth.html

[생산 교정] 완성 셀의 ACIR이나 단일 펄스 저항이 SEI 저항과 같다고 놓지 않는다. Stock 등은 전극별 SEI 추적을 위해 금 와이어 기준 전극·임피던스 모델과 가스 계측을 사용했다. 일반 풀셀 라인의 전수 검사와 동일하지 않다. 출처: https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/f4fe1e44-6d29-441a-b707-677de535cf3b/content

온도를 한 점으로 대표할 경우 \(C_{\rm th}\dot T=P_{\rm cell,heat}-G(T-T_{\rm env})\), \(C_{\rm th}\) [J/K], \(G\) [W/K], \(P_{\rm cell,heat}\) [W]. 별도 온도 측정 및 냉각 시험으로 \(C_{\rm th},G\)를 맞춘다. 접촉 발열과 공장 HVAC 전력을 셀 내부 열원에 넣지 않는다. 가스·내부 단락·불균일 온도에서는 모델에 정상 상태 보장이 없다. 에너지 수지 물리 근거: Bernardi, Pawlikowski & Newman (1985), JES 132, 5–12, https://doi.org/10.1149/1.2113792 ; 공정별 압착/환경 조건 https://doi.org/10.1016/j.jpowsour.2024.234858

[한계] 산업 공급사 매뉴얼에서 이 화학계의 독립 측정 \(A_{\rm eff}, k_s,D_s,\delta_0,E_a,\bar V_{\rm sei}\)의 조합 및 유효 운전창: not found. 첫 충전 CE만 맞추면서 모든 계수를 독립적으로 알아냈다고 주장하지 않는다. SEI 저항의 변화와 총 저항의 변화도 별도 상태이다. 제조사에서 승인된 최대 온도·전류·압력·전압을 제공하지 않으면 추천은 보류한다.

### 4.4 사용수명 모델 — 최소 상태와 산업 평가량을 분리

[제안] 사용 프로파일 \(\pi\)별로 독립 RPT에서 측정된 용량과 저항을 다음의 경험적 상태로 근사한다.

$$
Q(n,t)=Q_0-a(\boldsymbol{x},\pi)(\sqrt{t+t_s}-\sqrt{t_s})-b(\boldsymbol{x},\pi)n,
$$
$$
R(n,t)=R_0+c(\boldsymbol{x},\pi)(\sqrt{t+t_s}-\sqrt{t_s})+d(\boldsymbol{x},\pi)n.
$$

t는 화성 후 경과일, \(t_s>0\)는 수치적 시프트 [day], n은 고정 시험 사이클수. \(a,b\)는 Ah/day^0.5, Ah/cycle, \(c,d\)는 Ω/day^0.5, Ω/cycle. \(\boldsymbol x\)는 승인 전 관측과 소재/레시피 상태. 양의 열화계수는 첫 기준 모델을 위한 제약; 회복·knee를 설명하지 못하면 잔차와 실패를 기록하고 필요 시 모델을 확장한다. 단일 연속 시험에서는 t와 n이 공선성이 커 독립 식별이 어려우므로 저장 시험 및 다른 사용률 자료 없이는 항을 줄인다. 같은 품질 조건에서 다른 제조 레시피를 비교하는 보조 모델이며 화성 시간 하나의 함수로 두지 않는다. 근거: SEI 모델의 한계 https://doi.org/10.1149/1945-7111/ad8548 ; DOE/USABC 달력·사이클 수명 시험 및 RPT 정의 https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf

출력·사용 가능 에너지를 포함한 \(N_{\rm req}\)는 §2의 시험조건에서 관측하는 별도 목표다. USABC 출력·에너지 요구치와 모델 \(Q,R\)만으로 실제 수명을 입증할 수 없다. 안전 실패를 SEI 손실항에 합치지 않는다. 승인된 실무 열화 계수의 보편 범위 및 등급전 데이터로 안전 불합격까지 검증한 양산 모델: not found.

## 5. 실무에 가까운 사례: 시간 단축과 실제 후속 품질

### 5.1 새로 찾은 제조공정 연구

Sandro Stock, Jonas Böhm, Manuel Ank, Philipp Rath, Markus Lienkamp, Rüdiger Daub (2024), Journal of Power Sources 613, 234858, *Data-driven approaches for the fast formation of lithium-ion pouch cells using operando gassing analysis*. 독일 TUM/생산공정 연구 기반; Fraunhofer 공개 원문. 이는 생산 관련 연구이지 실제 양산 공장 전수 성능 감사는 아니다. DOI https://doi.org/10.1016/j.jpowsour.2024.234858 ; 공개 PDF https://publica-rest.fraunhofer.de/server/api/core/bitstreams/f4fe1e44-6d29-441a-b707-677de535cf3b/content

| 비교 | 화성 시간 | 평균 수명(80% 용량 기준) | 실무 판정 |
|---|---:|---:|---|
| 3사이클 기준 | 53.3 h | 574 cycles | 기준 |
| 전류 변형 | 5.3 h | 508 cycles (초록 -11.5%) | 속도만으로 승인 불가 |
| 전압 변형 | 2.4 h | 612 cycles (초록 +6.6%) | 유망, 분산 및 절대 초기 용량·안전 검증 필요 |

위 수치는 같은 연구 §4.3, Fig.8 및 초록. 5.3 h 군의 감소율은 초록 11.5%, 결론부는 약 12.5%로 기재되어 있어 일치하지 않는다. 표는 본문 평균 574/508/612와 초록 수치를 그대로 사용한다. 평균에서 재계산한 508/574−1은 약 -11.5%. 유의미한 개선을 입증했다고 확대하지 않는다. 출처: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/f4fe1e44-6d29-441a-b707-677de535cf3b/content

실험 경계: 4 Ah NMC622/천연 흑연, 해당 전해액 조성 및 셀 구조, 화성 챔버 25°C, 압착 2 bar, 후속 챔버 25.0±0.2°C, 1C 충방전 수명시험, 50사이클마다 검사, 80% 용량 EOL. 별도의 72 h 숙성, C/3 용량·다중 SOC의 EIS/DCIR 검사를 시행했다. 원문 §2–3과 Appendix B 참고. 위 조건은 실험 재현용 비교 범위이고 양산 처방이 아니다. 출처: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/f4fe1e44-6d29-441a-b707-677de535cf3b/content

화성 시간 + 72 h 숙성만 합한 하한 경과시간은 125.3→74.4 h, 약 40.6% 감소에 그친다(나머지 함침, 운반 및 검사 제외, 산술 예시). 전기 화성 자체의 95.5% 감소를 전체 생산 리드타임 감소율로 표시하면 과장이다. 저자들은 수명 예측 시 기준군 8개와 이전 생산 캠페인의 유사 셀 16개를 학습에 사용하고 두 변경 레시피를 평가했다. 그러나 사용수명 첫 50사이클도 특징에 넣었으므로 등급 직전만 사용한 예측으로 간주하면 누수다. 데이터는 요청 시 제공으로 기재되어 공개 자유 이용 데이터는 not found. 출처: https://doi.org/10.1016/j.jpowsour.2024.234858

### 5.2 지정 시드 실험의 생산적 해석(기존 보고서와의 접점)

| 직접 실험(저자/연도/학술지) | 조건과 관측 | 현장 적용 제한 |
|---|---|---|
| Cui et al., 2024, Joule 8, 3072–3087, Toyota Research Institute 관련 공개 데이터 | NMC532/인조 흑연, 62 레시피·186셀 설계. 빠른 첫 충전의 평균 약 50%, 최대 70% 수명 개선 보고. 후속 시험 30°C, 80% 용량 EOL | 완성 셀의 절대 에너지/출력·실제 생산 합격률·안전까지 동등한 양산 시험은 not found. https://doi.org/10.1016/j.joule.2024.07.024 ; https://www.sciencedirect.com/science/article/pii/S2542435124003532 ; https://data.matr.io/8/ |
| Weng et al., 2021, Joule 5, 2971–2992, University of Michigan | NMC111/흑연 2.36 Ah, 실온 화성 56→14 h(진단 제외), 후속 실온/45°C 시험. 빠른 군에서 수명 이점, 고온 후 팽창 사례 | 고온 안전·팽창은 낮은 SOC 저항만으로 승인할 수 없음. https://doi.org/10.1016/j.joule.2021.09.015 ; https://batterycontrolgroup.engin.umich.edu/software-data ; https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf |
| Mao et al., 2018, Journal of Power Sources 402, 107–115, ORNL | NMC811/흑연 10–86 h의 화성 비교, 최단 조건에서 석출/열화 | 가장 빠른 값이 최적이라는 단조식의 반례. 실제 운영 허용 조건은 해당 실험 범위를 넘어 일반화 금지. https://doi.org/10.1016/j.jpowsour.2018.09.019 ; https://www.ornl.gov/publication/balancing-formation-time-and-electrochemical-performance-high-energy-lithium-ion |

Cui 세부 수치는 선행 보고서의 출판사 색인 확인에 의존하는 부분이 있으며 이번 직접 ScienceDirect 열기는 403이었다. 표의 비교는 일반 보고서의 결과를 생산 검정 문제에 연결한 것으로 새 독립 실험으로 중복 집계하지 않는다.

### 5.3 현장 불량은 레시피만의 문제가 아니다

Jaehan Lee, Min-Ji Yang, Donghyun Lee, Seonbaek Ha, Seokgwang Doo, Sanghun Lee, Jae-Hyun Shim (2025), Journal of Energy Storage 131, 117579: 생산공정의 금속 이물과 전압 강하 선별을 다룬 연구. 입자 종류·크기·위치와 조건에 따른 결함 위험 및 공정 청정도 관리의 중요성을 제시한다. 원문 직접 접근은 제한되어 출판사 색인 및 저자 기록으로 확인. SSRN 저자 정보에는 Ford Motor Company 소속 공동저자가 나타난다. 실제 공장별 수율·누락 결함률·검사 한계의 원자료: not found. 출처: https://doi.org/10.1016/j.est.2025.117579 ; https://www.sciencedirect.com/science/article/pii/S2352152X25022923 ; https://ssrn.com/abstract=5169800

[벤더 사례] Voltaiq, 2026-10-30, *Fluctuating capacity at formation traced back to the slurry*: 형성 초기 전압 특성 및 저용량을 앞단 슬러리 혼합·코팅 이력과 연결한 익명 제조사 사례. 공급사는 생산 6개월 후 90%+ 수율을 보고한다. 기존 수율·분모·원자료·대조군 및 이 변경의 독립 효과는 not found이므로 인과 효과량으로 사용하지 않는다. 출처: https://www.voltaiq.com/blog/erratic-capacity-traced-to-slurry

[벤더/산업 발표] Siemens와 Voltaiq의 2024-01-11 협업 발표는 생산 품질 분석과 데이터 연계 도구를 소개한다. 이는 제품 기능과 도입 의도를 입증하는 자료이지 새로운 화성 시간·수명 개선의 독립 실험이 아니다. 출처: https://news.siemens.com/en-gb/siemens-voltaiq/ ; https://blogs.sw.siemens.com/insights-hub/2024/01/11/siemens-and-voltaiq-collaborate-to-optimize-battery-manufacturing/

[제안] AMS 원인 후보에 레시피 오류뿐 아니라 접촉 불량, 온도 불균일, 함침, 코팅량, 이물, 슬러리 lot, 밀봉·탈기, 계측기 drift를 별개 원인으로 추가한다. 동일 레시피에서 발생한 불량을 화성 시간의 효과로 자동 귀속하지 않는다. 안전 위험을 예측하기 위해 원인별 실측과 품질검사 원장이 필요하다.

## 6. 공개 데이터: 파일·권리·현장 대체 가능성 감사

### 6.1 Battery Data Commons → TRI, bdc_000026

지정 URL https://batterydatacommons.org/find-data/?category=performance 는 직접 열기 cache miss였으나 검색 색인에서 bdc_000026의 186 NMC 파우치 셀, raw formation, interpolated aging 및 cycle summary 설명을 확인했다. 실제 TRI 제공 페이지 https://data.matr.io/8/ 는 직접 열어 제목, 버전, 저자, 데이터 종류, 라이선스 문구를 확인했다.

| 항목 | 확인 결과 |
|---|---|
| 원 논문·버전 | Cui et al., Joule (2024), https://doi.org/10.1016/j.joule.2024.07.024 ; 2024-07-31 최초판, 2025-03-03 공개 갱신판 https://data.matr.io/8/ |
| 파일 종류 | 화성 원시기록, TRI BEEP 가공 노화 사이클 보간자료 및 사이클 요약, 직접 랜딩 확인 |
| 측정 | V/I/시간/용량의 충방전 측정 및 레시피 변수, 논문·코드 설명 기반. 실제 원본 ZIP 모든 열명·단위·셀 표면 T 시계열 존재 여부: not found |
| 레시피 | 초반 두 CC 전류와 전환 전압, 검증 횟수, 화성온도, 휴지 등. 출처 https://github.com/cx26/formation-analysis |
| 데이터 라이선스 | **CC BY-NC 4.0** 원본 명시 https://data.matr.io/8/ ; https://creativecommons.org/licenses/by-nc/4.0/ |
| 제한 | 비상업적 사용 조건. TAKT의 상업용 제품 학습/재배포 허가 자동 추정 금지; 권리 확인 전 제품 훈련에 미사용 |
| 생산 결함 모집단 | 코드 설명에 일부 실패 셀 제외 기록. 모든 투입 셀 분모 및 독립 안전 시험 원장은 not found. https://github.com/cx26/formation-analysis |
| 생산 유틸리티 | 실제 AC, HVAC, 압착 분포, 탈기/밀봉 검사, 최종 등급 합불·재작업·폐기의 셀별 전수 기록: not found |

데이터 제공 페이지 확인은 원시 ZIP 전수 검사가 아니다. DOI 논문의 CC 라이선스와 별도 코드 라이선스·원자료 이용권은 각각 확인한다.

BDC에는 별도로 bdc_000077(3전극 NMC 코인셀 형성), bdc_000095(Panasonic NCR18650B 형성/RPT/반쪽셀 자료), bdc_000078(CALB 125 Ah LFP 능동 냉각 시험) 항목이 색인된다. 원자료·라이선스·형성 레시피와 장기 수명의 짝지음 여부는 이번 조사에서 not found. 각각 계면/온도·계측 보조 검증 후보일 뿐 동일한 화성 시간–수명 학습 데이터로 승인하지 않는다. 출처: https://batterydatacommons.org/find-data/?category=performance

### 6.2 Sandia RAIICE fast formation → University of Michigan

지정 URL https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ 직접 열기는 cache miss. 검색 색인에서 게시일 2026-09-29, 원자료 갱신일 2021-09-24, Michigan 제공, README/코드 포함이라는 설명을 확인했다. 별도의 2026년 실험으로 집계하지 않는다. 원본 DOI https://doi.org/10.7302/pa3f-4w30 와 원본 랜딩 https://deepblue.lib.umich.edu/data/concern/data_sets/b2773w109 를 확인 대상으로 삼았으나 랜딩 직접 열기는 403, DataCite API도 접근 불가였다. 공식 연구실 설명을 대조했다.

| 항목 | 확인 결과 |
|---|---|
| 실험 | 40개 2.36 Ah NMC111/흑연 파우치 설계, 빠른/기준 두 레시피, 상온 및 45°C 사용수명 시험 |
| 제공 파일 | Maccor 사이클러에서 수집하고 Voltaiq에서 CSV로 내보낸 화성·노화 시계열, 추출 특징, 보조 코인셀 자료 |
| 원본 데이터 권리 | **not found**. DOI/랜딩/메타데이터의 라이선스 조항 직접 확인 실패. 논문의 Elsevier user license를 원자료에 전이하지 않음 |
| 독립 확인 출처 | https://batterycontrolgroup.engin.umich.edu/software-data ; https://www.sciencedirect.com/science/article/pii/S2542435121004438 ; https://doi.org/10.1016/j.joule.2021.09.015 |
| 코드/가공 | https://github.com/wengandrew/fast-formation ; https://doi.org/10.5281/zenodo.5525258 ; 별도 코드 라이선스: not found(이번 조사에서 독립 확인 못함) |
| 변수 검증 수준 | 논문과 공식 연구실에서 V/I/t 기반 화성·노화, capacity 및 진단 기록 확인; 원본 파일 header/실측 온도/장비별 분해능/누락 셀/안전 원장 전수 확인 not found |
| 실제 생산 지표 | AC 전력·장비시간·모든 투입 셀 합격·독립 안전시험의 짝지은 전수 기록: not found |

2개 화성 레시피와 2개 사용온도는 다른 화학계의 외부 검증 후보이지만 비선형 레시피 반응면 학습 또는 희귀 안전 실패율 추정에 충분한 근거는 아니다. 권리 확인 전 연구용 검토와 상업 사용을 분리한다. 공개 다운로드와 원자료 이용권의 확인은 별개의 작업이다.

### 6.3 공장 데이터로 보완할 필수 항목

[제안] 연구 데이터에서 확인한 관측과 실제 생산 계약의 차이를 메타데이터로 명시한다. 원본 저장 시 DOI/URL, 버전, 권리 상태, sha256, 파일별 원본 header, 시각대와 단위, 채널/셀/lot ID, 센서 종류와 교정, 누락·고장·제외 사유를 manifest에 기록한다. 측정된 온도와 설정 온도를 구분한다. 설비 OEE/전력/대기, 양품 수율 및 고객 승인 기준을 별도 파일로 연결한다.

원자료 다운로드, 모든 파일 헤더/누락 원장/권리 확인 및 학습 실행은 이번 문헌 조사에서 수행하지 않았다. 공개 데이터를 전수 검증했다고 표시하지 않는다. 실제 양산 승인용 공장 데이터는 not found.

## 7. 프로토콜 블라인드 검증을 양산 변경 관리에 연결

### 7.1 사전 계약 — [제안]

- 기준과 후보의 소재·전해액·설계·압력·함침 이력을 동일하거나 차이를 명시하여 블록화한다. lot 및 장비 채널 배정을 무작위화/교차 배치하고 시험 채널의 교정 상태를 확인한다.
- 목표를 사전 고정한다: 절대 Q0/E0, 출력, ACIR 또는 DCIR(정의 일치), 자기방전, 누설·외관·팽창·격리 및 안전 검사, 같은 사용 프로파일의 N80와 Nreq. 두 군에 같은 판정식과 측정 불확도를 적용한다.
- 사전 관측 절단 시점 \(t_{\rm grade^-}\)를 고정한다. 등급 직전까지 존재한 신호만 사용한다. 추가 휴지/진단을 추가하는 경우 자원시간·전력비를 지불한다. 미래 50사이클 등의 데이터를 등급전 모델에 넣지 않는다.
- TRI의 프로토콜 ID 62개 중 사전 고정한 holdout 그룹을 숨기고, 나머지에서만 스케일러·특징·계수·결측 규칙·하이퍼파라미터를 정한다. 예시로 12개 프로토콜 외부 시험, 50개 그룹 학습/내부 group CV. 이는 실험 제안 수치이며 실제 분할·학습은 수행하지 않았다. 셀 반복군은 절대로 양쪽에 흩어지지 않게 한다. 원래 계획한 186셀과 실제 가용 표본 차이를 기록한다.
- 보간과 외삽 시험을 분리한다. 예를 들어 특정 조합의 전류/온도 구간을 통째로 남기거나 별도 lot·설비를 남긴다. 모형의 보간 승인으로 새로운 화학계를 승인하지 않는다. Michigan은 레시피가 두 개이므로 같은 데이터에서 복잡한 정책을 학습하는 대신 도메인 이동·예측 실패 확인에 쓴다. 라이선스 해소 후에만 실시한다.

근거: 레시피 수와 제공 자료 https://data.matr.io/8/ ; https://github.com/cx26/formation-analysis ; Michigan https://batterycontrolgroup.engin.umich.edu/software-data ; 생산 변경·품질 관리 틀 https://www.aiag.org/expertise-areas/quality/quality-core-tools ; USABC 교정된 시험채널, 시험환경 및 RPT https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf

### 7.2 비교 모형

| 후보 | 등급 직전 입력 | 결과/판정 |
|---|---|---|
| M0 | 화학계·고정 사용시험만 | 기준 수명 분포(그룹 평균/분산) |
| M1 | 승인 레시피·실제 전기 시간, T, 압력, Q/E | 정책 자체의 예측력 |
| M2 | M1 + 초기 Q/ICE + 지정 SOC에서 ACIR/DCIR/OCV | 일반 검사로 가능한 개선 |
| M3 | M2 + 정전위 SD, 다중 SOC·곡선 특징 | 추가 검사시간 포함해 비교 |
| M4 | M3 + 축약 SEI/전극 상태와 upstream lot/소재 | 물리 상태가 실제 추가 가치를 주는지 절제시험 |
| M_future | 위 + 미래 사이클 | R&D 조기검증의 별도 모델, 출하 전 판단에 사용 금지 |

모델 구조는 본 보고서 제안. Stock 연구의 미래 50사이클 사용 예 https://doi.org/10.1016/j.jpowsour.2024.234858 ; 저SOC 신호 https://doi.org/10.1016/j.joule.2021.09.015 ; 생산 검사 https://www.hioki.com/global/products/resistance-meters/battery/id_1266730 ; 공정 계보 사례 https://www.voltaiq.com/blog/erratic-capacity-traced-to-slurry

### 7.3 분포, 검열, 선별 정확도의 판정식

[제안] log 수명 회귀나 Weibull AFT를 단순 기준으로 둔다. 예:

$$
\log N_i=\beta^\top\phi(x_i,\pi_i)+u_{{lot}(i)}+\varepsilon_i,\quad
u_l\sim{\cal N}(0,\sigma_l^2),\quad \varepsilon_i\sim{\cal N}(0,\sigma_c^2).
$$

\(N_i\) cycles, \(x_i\) 등급전 특징, \(\pi_i\) 사용 프로파일, \(u_l\) lot 변동, log 척도 표준편차 무차원. 평균·중앙값·하위 p 분위수를 포함한 분포를 예측하고, 검열 표본을 이용한다. \(F\)는 수명 CDF, \(S=1-F\), \(f\) 밀도. 확정 사건은 \(f(N)\), 우측 검열은 \(S(N)\), 구간 검열은 \(F(N_U)-F(N_L)\)를 likelihood에 넣는다. 위험사건은 원인별로 따로 보고한다. 분포 가정은 검증 대상이지 표준이 정한 법칙이 아니다. EOL과 시험 중단의 구별 및 시험조건 근거: https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf

정확한 수명 관측이 있는 셀에 대해

$$
MAE={1\over m}\sum_{i=1}^m|\hat N_i-N_i|,\quad
Coverage={1\over m}\sum_{i=1}^m{\bf1}(L_i\le N_i\le U_i),\quad
Width={1\over m}\sum_i(U_i-L_i).
$$

MAE 및 width는 cycles, coverage는 0–1. 검열 표본에는 별도 likelihood 또는 검열 보정된 점수. 분모 m은 해당 평가에 적합한 실제 셀 수; 시험 제외 사유 공개. 프로토콜과 lot 단위 bootstrap 또는 계층모형으로 오차의 불확도를 평가한다. 프로토콜별 반복 셀이 적으므로 3셀 등의 소수 자료로 희귀 위험 또는 하위 1% 수명을 실측했다고 주장하지 않는다. 90% 예측구간 등을 사전 선택하되 coverage와 폭을 동시에 비교한다. 수치 채택 한계는 품질 담당자가 시험 계획에서 정할 값이며 not found.

[생산 선별] 독립 확인 시험에서 실제 불량인 셀을 D, 정상인 셀을 G, 검사 통과를 A, 불합격을 R로 두면

$$
p_{\rm escape}={\#(D\cap A)\over\#D},\quad
p_{\rm false\ reject}={\#(G\cap R)\over\#G},\quad
p_{\rm shipped\ defect}={\#(D\cap A)\over\#A}.
$$

분모가 서로 다르다. 위험성에 따라 표본 검사 및 전수 검사에서 필요한 신뢰한계를 사전 지정한다. 검사 불확실/미결을 삭제하지 않는다. 불량을 하나도 관측하지 못하더라도 독립 이항 표본 m개에 대한 단측 95% 상한은 \(1-0.05^{1/m}\)이다(정의 \(P(0)=(1-p)^m\)에서 유도). 예컨대 독립 100개에서 불량 0이면 약 2.95% 상한이다. 작은 셀 시험에서 무사고를 양산 안전 보증으로 해석하지 않는다. 시험 표본 의존성이 크면 이 간단한 상한도 부적절하다. 선별의 근거: https://www.keysight.com/us/en/assets/3121-1020/application-notes/Defining-Self-Discharge-Screening-Limits-for-Lithium-Ion-Battery-Cells.pdf ; 제조 이물/전압 선별 사례 https://doi.org/10.1016/j.est.2025.117579

### 7.4 동일 품질·안전의 경제 판정

[제안] 레시피 A 기준, B 후보. 목표와 마진은 사용자/제조 승인 계약에서 사전 등록한다. 필수 합격 사양을 만족하지 못하면 비용 이득과 무관하게 reject. 증거가 부족하면 unknown/hold.

$$
\operatorname{LCB}(Y_B-Y_A)\ge-\Delta_Y,\quad
\operatorname{LCB}(q_{p,N,B}-q_{p,N,A})\ge-\Delta_N,\quad
\operatorname{UCB}(p_{{escape},B}-p_{{escape},A})\le\Delta_f.
$$

Y는 전체 투입 셀 중 승인 완료된 셀의 비율(같은 종료 조건), \(q_{p,N}\)은 동일 사용 시험의 하위 p 수명 분위수[cycles], \(\Delta_Y,\Delta_f\)는 비율 차이, \(\Delta_N\) cycles, LCB/UCB는 사전 정한 단측 신뢰한계. 별도 절대 품질 및 안전 요구가 우선한다. 단순 평균 수명 차이, retention 개선 또는 검사 민감도만으로 통과하지 않는다.

$$
H_{\rm good}={\sum_i h_{{channel},i}\over N_{\rm approved}},\quad
E_{\rm good}={E_{\rm import}-E_{\rm usable\ export}\over N_{\rm approved}},\quad
C_{\rm good}={C_{\rm capital}+C_{\rm energy}+C_{\rm labor}+C_{\rm material}+C_{\rm rework}+C_{\rm disposal}\over N_{\rm approved}}.
$$

각각 channel-h/합격 셀, Wh/합격 셀, 통화/합격 셀. 비용에는 불합격·재검·미결에 투입한 자원도 포함. 사용 가능한 회생량은 실제 계량/계약에서 인정한 범위로, 전력요금은 수입/수출을 따로 계산한다. 분모 0이면 미정의 또는 실패. 실험 종료 시 미결이 많으면 공통 완료조건·검열/종료 정산 장부로 비교한다.

**즉시 거절 조건:** 화성 시간 단축이 진단 생략에서만 발생하거나, 품질 기준을 낮춰 얻은 합격률이거나, 초기 에너지/출력 감소로 상대 retention만 좋아지거나, 안전 검사 실패/미결을 평균 수명 향상으로 상쇄하거나, 표준 범위를 넘은 무검증 외삽에서만 개선이 나오면 도입하지 않는다. 제품별 실제 마진·품질 수치·위험 허용치·경제 판정 수치: not found. 독립 시험 필요. 근거: https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://doi.org/10.1016/j.joule.2021.09.015 ; https://webstore.iec.ch/en/publication/65084 ; https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf ; https://www.aiag.org/expertise-areas/quality/quality-core-tools

## 8. 공통 물리 및 TAKT의 채택 단위

[제안] 기존 물리 엔진의 단위·시간·상태 저장/복구 계층을 이용하되 battery formation을 개별 배터리 제조 셀 상태 및 설비 자원에 바인딩한다. 다음은 구현 설계이며 코드 작성·테스트는 하지 않았다.

| 계약 | 반드시 저장할 값 | 검증 |
|---|---|---|
| recipe execution | 실제 step, 종료 기준, 채널·챔버·트레이 점유, 이벤트 시간 | 측정 레시피 replay, 중단 및 재개 |
| measurement | instrument_id, calibration, uncertainty, measured_at, available_at, test_spec | 채널 오차 및 시간 누수 점검 |
| electrical ledger | 셀 Q/E와 DC 링크·AC 계량기·보조 장부, power limits | 에너지 수지, 회생 중복 계상 금지 |
| part state | Qirr, Q0, SEI 추정, R 관측, T, pressure, genealogy, defect flags | 초기 전하·온도·검사 독립 대조 |
| quality gate | 제품 표준, 합불·미결·격리, 원인, 검사 비용 | 같은 사양·같은 시험의 판정 재현 |
| lifetime | fixed use profile, EOL type, censored interval, predictive distribution, OOD | 블라인드 레시피, lot, 화학계 및 온도 전이 시험 |
| release | approved bin/recipe/quality version | 실제 생산 승인 상태와 모형 검증을 분리 |

기존 공통 물리 목표와 합치되는 점은 셀의 상태 전이를 저장·복구하고 계측/추정·공정 연결을 분리한다는 것이다. 배터리의 특정 물질 계수는 공통 엔진에 하드코딩하지 않는다. 엔진 검증 단계:

1. 시험 장비 로그 replay와 전하/에너지 적분·중단·재개 일치.
2. 기준 셀 및 장비에서 실제 채널·온도·전력 계측의 불확도 검증.
3. 승인 전 지표의 블라인드 예측과 정전위/ΔOCV 교차 검증.
4. 프로토콜 통째로 숨긴 수명 및 하위 분위수의 검증.
5. 실제 양산 품질 및 안전 게이트를 거친 합격 셀당 경제 검정. 미결·외삽·실패를 성공으로 기록하지 않음.

근거: 장비 https://www.keysight.com/bh/en/assets/9924-01609/user-manuals/BT2200-Series-Operating-and-Service-Guide.pdf ; 계측 https://www.hioki.com/global/products/resistance-meters/battery/id_1266730 ; https://www.keysight.com/my/en/use-cases/reduce-battery-aging-time.html ; 제조품질 https://www.aiag.org/expertise-areas/quality/quality-core-tools ; 수명 https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf

## 9. 실무와 학술 방법의 간극 및 출처 감사

| 항목 | 문헌·벤더에서 확인 | 부족한 증거/판정 |
|---|---|---|
| 화성 시간 | 산업 가이드와 공정 연구에서 전기적 화성과 숙성 시간이 다름 | 개별 양산 공장 전체 리드타임 실측 not found |
| 실제 전력 | BT2200 변환효율·회생 기술 및 공급사 사례 | 실제 부하별 효율·전력계/셀 수명 동시 원시자료 not found |
| 초기 지표 | ACIR/OCV 및 정전위 SD 장비 실제 제품 확인 | 동일 화학·SOC·온도에서 장비 간 계량 대체 검증 not found |
| SEI | 축약식과 제조관련 실험에서 한계 확인 | 셀별 독립 화학 계수·안전 운전창 not found |
| 시간/수명 향상 | 동일 조건 실험에서 증가와 감소 모두 보고 | 동일 품질·독립 안전 조건의 상업 양산 대조시험 not found |
| 안전 | 공식 IEC/SAE 등의 공개 범위 확인 | 유료 전체 조항의 적용·제품별 승인 결과 not found |
| 데이터 | TRI 데이터 권리 명시, Michigan의 공개 설명·논문·카탈로그 확인 | Michigan 원자료 라이선스, 파일 전체 열/실측 온도/누락·실패 분모 not found |
| 검증 | 프로토콜 분리의 설계와 제조 시험 매뉴얼의 수명 기준 | TAKT 훈련 실행, 외부 검증 결과, 품질 승인 not found |

위 표의 근거 URL: https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf ; https://www.keysight.com/bh/en/assets/9924-01609/user-manuals/BT2200-Series-Operating-and-Service-Guide.pdf ; https://www.hioki.com/us-en/industries-solutions/manufacturing/liion-internal-test.html ; https://doi.org/10.1149/1945-7111/ad8548 ; https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://webstore.iec.ch/en/publication/65084 ; https://data.matr.io/8/ ; https://batterycontrolgroup.engin.umich.edu/software-data ; https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf

이번 조사는 일반 웹 검색으로 실행했다. 기존 GitHub 보고서의 주요 절과 출처 목록을 읽고 신규 출처를 우선 선정했다. VDMA 2026/2023, BatPaC, Keysight BT2200, Fraunhofer 공개 Stock 원문은 텍스트를 열어 확인했으나 PDF 페이지 이미지 요청은 cache miss였다. USABC Rev.4는 원문 텍스트와 pp.11,17,19,39의 페이지 이미지를 확인했다. ScienceDirect 시드 직접 열기는 403, BDC 필터/Sandia 상세 페이지는 cache miss였으며 검색 색인과 제공 기관 자료로 교차 확인했다. 원자료 ZIP 다운로드·실측 컬럼 전수 검사, 원자료 학습 및 안전 시험은 미수행. 자료의 공개 여부·권리·원시 계측 항목·모델 검증을 구분했다. 벤더 주장은 독립 성능 보증으로 확대하지 않았다. 계산 예시와 모델 ID/수식·마진·분할은 설계 제안이며 제조사 승인 또는 실제 실행 결과가 아니다.

## 10. 이 시각이 우리 사례에서 바꾸는 결정 ↔ 근거 URL

| ID | TAKT에 추가/변경할 결정 | 근거 URL |
|---|---|---|
| P01 | 화성 채널·압착 치구·숙성 랙·탈기/검사 자원을 따로 모델링 | https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf ; https://doi.org/10.2172/1877590 |
| P02 | 셀 Wh, 공유 DC 링크, AC 수입/수출과 냉난방 비용을 분리하고 실제 계량 우선 | https://www.keysight.com/bh/en/assets/9924-01609/user-manuals/BT2200-Series-Operating-and-Service-Guide.pdf ; https://www.digatron.com/en-us/Products/Production/Lithium/Formation-Grading ; https://www.keysight.com/us/en/assets/7018-06642/case-studies/5992-4009.pdf |
| P03 | OCV/ACIR/DCIR/자기방전을 별개 계측으로 기록하고 검사 교체 시 MSA 및 오류 분모를 검증 | https://www.hioki.com/us-en/industries-solutions/manufacturing/liion-internal-test.html ; https://www.keysight.com/us/en/assets/3121-1020/application-notes/Defining-Self-Discharge-Screening-Limits-for-Lithium-Ion-Battery-Cells.pdf ; https://www.aiag.org/expertise-areas/quality/quality-core-tools |
| P04 | 화성 손실/SEI 상태를 조건부 추정으로만 저장; 독립 계수·실제 T 없으면 외삽 거절 | https://doi.org/10.1149/1945-7111/ad8548 ; https://docs.pybamm.org/en/v26.3.0/_modules/pybamm/models/submodels/interface/sei/sei_growth.html ; https://doi.org/10.1016/j.jpowsour.2024.234858 |
| P05 | 사용 가능 에너지·출력 수명 종료를 N80과 분리하고 시험 중단은 검열 | https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf ; https://webstore.iec.ch/en/publication/28965 |
| P06 | 2.4 h 등 단축 수치를 공장 출하시간으로 환산하지 말고 별도 72 h 검사 및 절대 초기 성능·분산 반영 | https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/f4fe1e44-6d29-441a-b707-677de535cf3b/content |
| P07 | AMS의 원인 계보에 upstream 코팅·슬러리·이물과 채널/치구/계측기를 추가 | https://doi.org/10.1016/j.est.2025.117579 ; https://www.voltaiq.com/blog/erratic-capacity-traced-to-slurry ; https://www.chromausa.com/product/battery-cell-formation-turnkey-solution/ |
| P08 | TRI CC BY-NC 및 Michigan 권리 미확인을 데이터 승인 게이트로 설정, 프로토콜별 블라인드 분할 | https://batterydatacommons.org/find-data/?category=performance ; https://data.matr.io/8/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ ; https://doi.org/10.7302/pa3f-4w30 ; https://batterycontrolgroup.engin.umich.edu/software-data |
| P09 | 자동차/산업용/팩/운송 안전 계약을 분리, 별도 독립 검사 미통과 시 시간·수명 이득 거절 | https://webstore.iec.ch/en/publication/65084 ; https://webstore.iec.ch/en/publication/64073 ; https://www.iso.org/standard/71407.html ; https://doi.org/10.4271/J2464_202108 ; https://unece.org/transport/dangerous-goods/rev8-files |
| P10 | 같은 승인 사양에서만 하위 수명·합격 셀당 에너지/채널시간/비용을 비교. 미결과 실패를 분모 밖으로 숨기지 않음 | https://uscar.org/download/247/usabc-manuals/16391/electric-vehicle-test-manual.pdf ; https://www.aiag.org/expertise-areas/quality/quality-core-tools ; https://doi.org/10.1016/j.joule.2021.09.015 |
