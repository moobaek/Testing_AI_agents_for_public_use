---
id: M110-webgpt-practice
question_id: M110
domain: manufacturing-processes
source: webgpt-practice
title: 기어 호빙의 절삭 시간과 칩 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GEAR_HOBBING 행의 공정 모델·실측 연결 한계
---
# M110 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M110 — 기어 호빙 1패스의 시간·절삭부하 축약 모델: 현장 실무, 표준, 벤더 관점

조사일: 2026-11-29. 대상: TAKT의 금속가공 공정 프로파일 및 공통 물리 엔진. 목적은 생산계획에 필요한 가공시간과 전력, 공구 및 설비 부하, 공작물 형상 변화를 각각 검증 가능한 입력·관측으로 연결하는 것이다.

## 0. 요약과 이번 관점의 차별점

기존 일반 조사 원문을 GitHub에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M110/webgpt.md, 확인한 blob SHA da0453516f3e5d8a7d9bd1bbccfdfcf4c8482b1e). 기존 조사에서 이미 다룬 ISO 기어 기하 정의, Endoy의 가공시간, Svahn·Azvar 등의 절삭날 힘 모델, Klocke의 2012년 직접 토크 비교, Soares 및 MHI 2006년 시간 자료는 반복 소개하지 않는다. 아래에서는 해당 모델을 현장에서 실제로 선택하고 계측하며 승인할 때 추가되는 조건을 중심으로 조사했다. 본문에서 필요한 최소 기초식만 다시 정의한다.

**결론: 시간은 CNC의 실제 축 이송을 기준으로 계산하고, 부하는 공구 토크와 드라이브 관측 신호를 구별한 2단 모델로 계산하는 것이 실무에 적합하다.** 제조사 카탈로그의 칩 두께, 줄 수, 이송과 정밀도 제약은 레시피 후보 생성에 쓰고, 절삭력 계수는 해당 공구·소재 조합에 대한 독립 측정이 있어야 승인한다. 모터 전력이나 토크 표시를 공구 절삭 토크의 직접 정답으로 사용해서는 안 된다. Nidec 공구 가이드 https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/ ; FETTE 기술 카탈로그 pp. 22, 158–161 https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf ; Klocke, Döbbeler, Goetz, Chandra (2017), Procedia Manufacturing 14, 136–142, https://doi.org/10.1016/j.promfg.2017.11.016

| 판정 | 실무 관점에서의 의미 |
|---|---|
| 확립/표준 | 창성 동기, 이송거리, 가공시간의 기구학적 관계는 기본 모델로 채택. 기계의 운동 전달 정확도, 개별 축 정확도, 공급 에너지, 공작물 및 호브 검사에 별도의 표준이 존재한다. https://www.iso.org/standard/12939.html ; https://www.iso.org/standard/55295.html ; https://www.iso.org/standard/66354.html ; https://members.agma.org/MyAGMA/MyAGMA/Store/Item_Detail.aspx?Category=STANDARDS&iProductCode=1102_C19 |
| 실무 관행 | 호브 줄 수와 홈 수, 최대 칩 두께, 이송 자국, 장비 한계를 함께 선정한다. 여러 줄이 무조건 빠른 것은 아니다. https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/ ; https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf |
| 조건부 결과 | 산업용 CNC 호빙기의 토크 기반 적응 이송 실험에서 전체 사이클과 에너지 개선이 관측되었지만, 같은 결과를 모든 기어에 적용할 수 없다. Liu, Zhao, Mei (2017), IEEE AIM, pp. 1725–1730, https://doi.org/10.1109/AIM.2017.8014267 |
| 논쟁 또는 가정 의존 | 카탈로그 절삭계수의 호빙 직접 전용, 모터 전력에서 공구 토크 피크 복원, 한 종류의 칩 두께 제한을 모든 장비에 적용하는 것은 미확립. https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf ; https://doi.org/10.1016/j.promfg.2017.11.016 |
| not found | 공구별 독립 호빙 절삭계수의 범용 수치 범위, 완전한 축 이력과 공구 토크 원시 시계열 및 교정성적서가 함께 공개된 신규 검증 세트, 모든 공장에 적용할 시간·부하 오차 허용기준: not found. |

조사 방법: Deep Research를 사용하지 않고 GitHub 연결과 일반 웹 검색을 사용하였다. ISO·AGMA 공식 공개 범위, Nidec·LMT/FETTE·Liebherr·EMAG·MHI·Marposs·Kistler·Ingersoll 등의 기술자료, 산업용 호빙기 계측 논문 및 고객 사례를 대상으로 검색하였다. 주요 검색어는 gear hobbing starts flutes, tip chip thickness, hobbing machine acceptance ISO 6545, ISO 14955, gear hobbing machine effective power torque, hobbing feed adaptive control, gear cutting cycle time, Kienzle cutting force tool manual이다. 유료 표준은 공개 범위만 확인했다. FETTE 구판은 제조사 발행물이 외부 사이트에 보존된 사본이며, 최신 LMT 다운로드 목록과 구별했다(https://www.lmt-tools.com/en/downloads). 일부 PDF 페이지 이미지 조회는 cache miss로 실패하여 추출된 원문 표·본문·그림 설명을 읽었다. Liu 2017은 저자 공개 원문의 검색 결과에 제공된 본문/표를 이용했으나 직접 페이지 재열기는 cache miss였다. Klocke 2018의 발행사 본문 재열기는 429로 실패해 초록까지만 근거로 사용했다. 파형 좌표 디지타이징이나 실기계 시험은 수행하지 않았다.

이 보고서에서 **확립**은 기구학·물리 항등식 또는 표준의 확인된 범위, **관행**은 공급사의 공정 계획·계측 방식, **조건부**는 특정 실험·고객 사례, **제안**은 우리 엔진의 구현/검증 설계다. not found는 이번 조사 범위에서 증거가 확인되지 않았음을 뜻한다.

## 1. (a) 공정 경계: 현장 인수인계 데이터부터 고정

### 1.1 공구–공작물–기계–공장 장부의 경계

가정: 외접 원통 인벌류트 기어의 축방향 호빙, 스퍼 기어를 우선 검증하며 헬리컬은 별도 축 연동 모델로 확장한다. 내부 기어, 셰이핑, 스카이빙, 성형 밀링, 웜휠 특수 공정은 같은 계수로 처리하지 않는다. 1패스는 정해진 반경방향 절입과 축방향 가공 이송의 한 구간이다. 황삭·정삭과 챔퍼·디버링은 별도 상태로 둔다. 산업용 장비에서 가공 방식 및 작업물 형상에 따라 축 구성이 달라지는 사례: Nidec Hobs 제품 기술 설명 https://www.nidec.com/en/products/machine-tools/precision-cutting-tools/hobs/NMTJ-hob/ ; Liebherr LC 60–130 카탈로그 pp. 2–3 https://www-assets.liebherr.com/media/bu-media/lhbu-lvt/broschures/gear-cutting-machines/gear-hobbing-machine-lc-60-130.pdf

| 장부 경계(제안) | 시작과 끝 | 출력, 분모 |
|---|---|---|
| 절삭 이송 | 프로그램의 working-feed 시작→종료 | T_feed, s/pass; 비접촉 이송 포함 여부 명시 |
| 재료 제거 | 공구-소재 최초 접촉→최종 접촉 종료 | V_removed, mm³/pass; T_contact, s/pass |
| 설비 사이클 | 동일한 두 연속 기계 이벤트 사이 | T_cycle, s/cycle; 작업물 교환 포함 여부 기록 |
| 가공 개수 | 동일 사이클에서 가공한 수량 N | s/part = T_cycle/N; 합격품 기준은 양품 N_good으로 별도 집계 |
| 셀 생산량 | 실제 완료 및 반출 | pieces/h; 병렬 챔퍼·검사·이송 자원, 대기 및 버퍼 별도 |
| 유틸리티 | 기계 주전원 계량 경계 또는 명시한 부품 경계 | kWh/cycle, kWh/pass, kWh/good part |
| 품질 | 가공 전후 동일 품질 기준으로 검사 | 치면 편차 µm, 등급, 합격 여부; 시간 종료만으로 합격 판정 금지 |

이 분류는 프로젝트용이며 특정 표준의 상태명은 아니다. 기계의 각 부분 에너지 공급량을 동일한 조건에서 재현 가능하게 측정하는 표준 범위는 ISO 14955-2:2018 https://www.iso.org/standard/66354.html ; 운전 상태와 참조 시나리오 범위는 ISO 14955-3:2020 https://www.iso.org/standard/72179.html ; 병렬 동작 및 교환의 사례는 Liebherr LC 60–130 위 카탈로그와 EMAG HLC 150 H https://www.emag.com/company/news-media/press/single-view/article/gear-hobbing-machine-hlc-150-h-from-emag-koepfer-high-precision-gear-cutting-of-the-e-car-rotor-shaft-in-a-fast-cycle/ 에 근거한다.

### 1.2 표준 지도를 새로 추가

| 표준/지침, 발행 주체 및 연도 | 공식 공개 범위 | 우리 엔진에서 승인하는 것 / 승인하지 않는 것 |
|---|---|---|
| ISO 6545:1992, ISO, Acceptance conditions for gear hobbing machines — Testing of the accuracy | 기하·실가공·운동 전달 정확도 시험. 2024년 확인, 개정 대상으로 표시됨 | 기계 인수검사 기록과 창성 동기 오차를 연결. 토크 또는 절삭 조건의 정확도를 규정하는 것으로 해석하지 않음. https://www.iso.org/standard/12939.html |
| ISO/WD 6545, ISO, 2026 작업 초안 | 2026-08-19 WD 단계 표시 | 현행 발행판과 구별; 초안 기준으로 합격 판정하지 않음. https://www.iso.org/standard/93747.html |
| ISO 230-2:2014, ISO | NC 선형·회전축 위치 정확도 및 반복성의 직접 측정 | 실제 위치/회전 측정의 인수시험 근거. 개별 축 위치검증만으로 결합된 기어 치형이나 고주파 토크를 검증했다고 하지 않음. https://www.iso.org/standard/55295.html |
| ANSI/AGMA 1102-C19, AGMA, 2019, 2025 재확인판 | 호브 명칭, 치수, 허용편차, 검사. 모듈 0.63–40 mm의 범위 | 공구 명세 및 검사증 등록; 이 모듈 범위를 부하 모델의 유효범위로 사용하지 않음. https://members.agma.org/MyAGMA/MyAGMA/Store/Item_Detail.aspx?Category=STANDARDS&iProductCode=1102_C19 ; https://webstore.ansi.org/standards/agma/ansiagma1102c192025 |
| ANSI/AGMA 1012-H23, AGMA, 2023 | 기어 명칭·기호 사전 | 필드와 도면 표기의 대응표. https://members.agma.org/MyAGMA/MyAGMA/Store/AGMA_Store_Standards.aspx |
| ISO 14955-2:2018, ISO | 기계 및 기계 부품으로 공급되는 에너지 측정 방법 | 전체 전력과 주축에 전달된 전력의 경계 분리, 재현 가능 조건 기록. https://www.iso.org/standard/66354.html |
| ISO 14955-3:2020, ISO | 금속절삭기 운전 상태 및 참조 시나리오에 대한 에너지 평가 | 레시피 비교의 운전 상태 고정. https://www.iso.org/standard/72179.html |
| ISO 22514-7, ISO | 측정 시스템/측정 과정의 특정 과업에 대한 능력 평가 | 현장의 측정시스템 적합성(MSA) 계획. 제3판 발행으로 표시되는 검색 결과와 이전 캐시의 발행 중 표기가 공존함; 적용판은 계약 시 다시 확인. https://www.iso.org/standard/89276.html ; 2021판 https://www.iso.org/standard/80624.html |
| ISO 14253-1:2017, ISO | 측정불확도를 고려한 GPS 치수·형상 적합성 판단 | 가드밴드 설계의 참고. 시뮬레이션 시간·토크 모델 자체에 직접 적용되는 오차 표준이라고 주장하지 않음. https://www.iso.org/standard/70137.html |

기존 보고서의 ISO 21771-1, ISO 4468, ISO 1328-1은 계속 필요하다. 신규 표준은 설비, 에너지 계측, 호브 구매 검사, 측정 과정이라는 다른 경계를 보완한다. 공개 전체 표준에서 호빙 절삭력 계수를 규정하는 IEC·SEMI·VDA·VDI·ASTM·SAE의 직접 적용 문서: not found. 모든 제조 분야에 적용되는 표준을 억지로 호빙 계수 근거로 붙이지 않는다.

### 1.3 현장 입력의 계측 계약

| 입력 | 단위·분모 | 현장 측정 또는 등록 방법(제안) |
|---|---|---|
| 법선 모듈 m_n, 정면 모듈 m_t | mm | 제품 도면, CAD/기어 측정 리포트에서 구분; m_t = d/z, m_n = m_t cos β. d는 기준 원 직경, β는 기어 나선각. ISO 기하 공개 정의 https://www.iso.org/standard/84949.html |
| 기어 이 수 z | 정수 | 도면의 목표 수; 완성품 둘레에서 확인; 호브 날 수와 다름. AGMA 명칭 https://members.agma.org/MyAGMA/MyAGMA/Store/AGMA_Store_Standards.aspx |
| 호브 줄 수 s, 홈 수 g | 각각 정수 | 공구 주문번호·검사증에서 독립 나사줄 수와 칩 배출 홈 수 확인, 실물에서 줄 추적 및 홈 계수. Nidec 가이드 https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/ |
| 호브 이끝 직경 D_h | mm | 현 상태 공구 도면 및 실측 직경. 재연마 이력과 마모 상태를 기록. Nidec https://www.nidec.com/en/products/machine-tools/precision-cutting-tools/hobs/NMTJ-hob/ |
| 축방향 이송 f_a | mm/workpiece rev | 실제 축 위치 x_a와 비래핑 work-axis 각도로 계산; 제어기 설정의 분모가 mm/min, mm/hob rev 또는 가상 창성 회전인지 구분. FETTE pp. 158–159 https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf |
| 회전속도 n_h, n_w | rev/min | 명령과 엔코더 실측을 따로 저장. B1 공구 회전, C2 공작물 회전처럼 해당 장비 축명 매핑. Liebherr LC 60–130 p. 3 https://www-assets.liebherr.com/media/bu-media/lhbu-lvt/broschures/gear-cutting-machines/gear-hobbing-machine-lc-60-130.pdf |
| 이송 거리 L, 절입 a, 시프트 x_shift | mm | CNC 프로그램의 시작/종료 및 실제 축좌표, 경로 CAD; 진입·이탈·절입·시프트 방향 구분. FETTE pp. 22, 158–161 위 URL; Hendricks et al. (2022) https://doi.org/10.1007/s10010-022-00593-z |
| 소재 및 호브 상태 | 재료 번호, 경도 HB/HRC 등, 코팅, 공구 ID, 날끝 마모 VB µm | 소재 로트·열처리·경도성적·재연마 및 시프트 이력. Nidec 위 제품 기술 설명; Hendricks et al. (2022), Fig. 10 |
| 공구 토크 M_c, 드라이브 토크 M_d, 전력 P_grid | N·m, N·m 또는 정격 %, W | 서로 다른 측정 채널/위치로 등록. %는 기준 정격과 변환식 필요. Kistler 9170B 매뉴얼 https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf ; Marposs CTM V6.2 https://www.marposs.com/media/18724/d-1/t-file/ARTIS_DB_CTM_V6_2_EN.pdf |
| 전후 공작물 | kg, mm³, µm | 전후 세척·건조된 질량 및 기어 검사 결과, CAD 잔삭 체적; 기어 품질 https://www.iso.org/standard/45309.html ; 에너지 경계 https://www.iso.org/standard/66354.html |

스퍼 기어에서 실제 회전당 이송의 계측 정의는 $f_{a,obs}=2\pi \Delta x_a/|\Delta\theta_w|$ (mm/rev), $v_{a,obs}=60\Delta x_a/\Delta t$ (mm/min)이다. $\Delta\theta_w$는 동일 시간 구간 공작물의 비래핑 회전각(rad), $\Delta t$는 s. 회전이 정지하면 회전당 이송은 정의되지 않으며 속도가 0이라는 뜻과 구별한다. 이 식들은 물리적 분모 정의에서 유도한 구현 계약이다. FETTE p. 158의 회전당 이송 정의 https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf

추가 실무 관측: MHI Ishizu, Takada (2020), Mitsubishi Heavy Industries Technical Review 57(3), pp. 1–6, GE15FRplus 기술보고의 소형 감속기 기어 사례는 저속 공작물 회전에서 모터 코깅 토크와 접촉 실의 저항이 회전 정밀도에 영향을 준다고 설명한다. 따라서 무부하 기계 자체에서 발생한 토크 변동도 절삭 토크와 분리해야 한다. https://www.mhi.com/jp/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e573/e573030.pdf

## 2. (b) 공정 계획식, 칩 제약 및 관측 신호 모델

### 2.1 창성 운동학: 가장 먼저 검증할 식

FETTE 구판 Gear Cutting Tools, p. 22의 제조사 생산시간 식을 우리 단위로 바꾸면 다음과 같다(원문은 min). https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf

$$
n_h=\frac{1000 v_c}{\pi D_h},\quad n_{w,gen}=\frac{s}{z}n_h,\quad v_a=f_a n_{w,gen}.
$$

$$
T_{feed}=\frac{60L}{v_a}=\frac{60zL}{s f_a n_h}=\frac{60\pi z D_h L}{1000s f_a v_c}.
$$

$n_h,n_{w,gen}$: rpm의 크기; $v_c$: m/min; $D_h,L$: mm; $f_a$: mm/workpiece generation rev; $v_a$: mm/min; $T_{feed}$: s/pass; $s,z$: 무차원 정수. $L=l_{entry}+b+l_{exit}$는 이송 경로에 실제로 포함되는 접근, 축방향 치폭 $b$, 이탈 길이의 합이다. 공작물 두 개를 적층하거나 가공을 두 번 하면 각 이동거리와 속도가 다를 수 있으므로 직접 합산한다. 헬리컬의 실제 회전과 가상 창성 회전 분모는 기존 M110의 구분을 유지한다.

가변 이송 및 중단에서의 구현(제안):

$$
q_{k+1}=\min\left(L,q_k+\int_{t_k}^{t_{k+1}}\frac{v_a(t)}{60}dt\right),\qquad
T_{feed}=\inf\{t:q(t)=L\}.
$$

$q$는 누적 정방향 절삭 이송 mm. 후퇴·역주행은 별도 상태에서 처리한다. 마지막 틱은 이벤트 시각까지 적분하고 다음 구간으로 넘긴다. CNC 이송 override, feed hold, 동기 회전 가감속이 있으면 명목 $f_a$의 일정 식으로 예측하지 않는다. 실제 산업용 장비에서 토크 기반의 이송 조절 사례: Liu, Zhao, Mei (2017), IEEE AIM, Fig. 6–11, https://doi.org/10.1109/AIM.2017.8014267 ; 저자 공개 원문 https://www.researchgate.net/publication/319368208_A_fuzzy_adaptive_controller_for_constant_cutting_torque_in_high-performance_gear_hobbing_process

### 2.2 벤더가 실제로 제한하는 값: 줄 수와 칩 두께, 이송 자국

Nidec 공식 공구 설계 팁(발행연도 표기 not found)은 줄 수 및 홈 수에 따른 권고와 상충관계를 제시한다. 예를 들어 $z/s\ge9$를 설계 지침으로 제시하되 실제 기계 부하 및 가공 방식에 따라 달라진다고 한다. 줄 수를 늘릴 때 $s f_a\le8$ (문서 표기 f_a: mm/table rev)도 권고한다. 공작물 이 수가 20 이하일 때 1줄은 10–12홈, 2줄은 12–14홈의 예가 있으며 21 초과에는 1줄 10홈, 2–3줄 12–14홈, 4–5줄 14–17홈의 예를 제시한다. 정삭과 후속 셰이빙용은 구분된다. 이것은 Nidec의 도구 선택 지침이지 국제표준이나 모든 재료에 대한 안전 한계가 아니다. https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/

FETTE 구판 p. 159에서는 최대 호브 끝단 미절삭 칩 두께 $h_{tip,max}$를 공구 스트레스의 지표로 사용한다. 카탈로그 경험값 0.20–0.25 mm, 솔리드 소재 절삭용 초경 호브의 0.12–0.20 mm라는 별도 제안이 제시되며, 냉각·칩 배출 열 조건을 함께 고려한다. 발행시점 및 공구 세대가 오래되었으므로 최신 코팅과 고객 공구 성적서에 의해 대체될 수 있다. 이는 측정 계수의 신뢰구간이 아니고 공급사의 공정 계획 지침이다. https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf

FETTE가 소개하는 Hoffmeister(1970, 학위논문; 원 논문 공개 원문 not found) 경험식은 기어 기하가 일정할 때 다음의 부분 비례식을 제공한다. 각도 단위는 구판 PDF 추출의 식 설명과 예제 표기에서 혼동 가능성이 있어 전체 식을 그대로 복사·구현하지 않는다. 완전한 형상식은 공구 공급사와 원문 단위를 확인한 후 적용한다.

$$
h_{tip,max} \propto (g/s)^{-0.877}(f_a/m_n)^{0.511}(a/m_n)^{0.319}.
$$

$a$: 반경방향 절입 mm, $g/s$: 호브 홈 수/줄 수, 나머지 기어·호브 기하 및 모듈은 동일하다고 가정. 이 경험식은 동일 기하에서 feed 및 starts 민감도를 비교하는 데만 사용한다. FETTE p. 159, Hoffmeister 식: https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf

동일 최대 칩 두께, 동일 $g$ 및 $a$라면 유도상 $f_a\propto s^{-0.877/0.511}\approx s^{-1.716}$이고, 따라서 $s f_a\propto s^{-0.716}$이다. 즉 속도·이송 고정 시 줄 수를 늘려 빨라지는 운동학적 효과와, 최대 칩 두께 고정 시 실제 이송을 낮춰야 하는 효과의 방향이 다르다. 이는 위 경험식의 조건부 유도이지 보편 물리 법칙이 아니다.

추가 품질 스크리닝 식(FETTE pp. 22, 159):

$$
\delta_x\approx\frac{(f_a/\cos\beta)^2\sin\alpha_n}{4D_h},\qquad
\delta_y\approx\frac{\pi^2s^2m_n\sin\alpha_n}{4zg^2}.
$$

$\delta_x$: 축방향 이송 자국의 이론 깊이 mm; $\delta_y$: 창성 포락 근사 편차 mm; $\alpha_n,\beta$: 기어의 압력각·나선각(삼각함수 입력 단위 통일). 이는 카탈로그의 기하학적 계획식이다. 측정된 ISO 치면 편차와 동일하지 않고 열, 축오차, 공구 설치, 마모, 탄성 및 진동을 포함하지 않는다. https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf

**벤더 수치 사례: FETTE p. 160, Table 2**. 모듈 2.5 mm, 이 수 29, 압력각 20°, 나선각 15°, 전위 0.2, 절입 5.63 mm, 공구 직경 110 mm, 24홈, 목표 $h_{tip,max}=0.2$ mm의 계산 사례에서 다음 세 가지 후보를 비교할 수 있다. 표 전체를 복제하는 대신 주요 세 조건을 추출하고 상대시간은 식으로 재계산했다. https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf

| 줄 수 s | 해당 칩 두께에서 이송 mm/work rev | s f_a (계산) | 상대 절삭시간 (1줄 기준) | 카탈로그 이송 자국 깊이 mm |
|---:|---:|---:|---:|---:|
| 1 | 15.71 | 15.71 | 1.00 | 0.206 |
| 2 | 4.78 | 9.56 | 1.64 | 0.019 |
| 3 | 2.38 | 7.14 | 2.20 | 0.005 |

1줄의 15.71 mm/rev는 카탈로그 계산상 칩 두께 제한만을 충족하는 값이지 실제 허용 이송이 아니다. FETTE는 이송 자국 제약 때문에 후속 연삭/셰이빙 전 황삭에는 2줄을 선택할 수 있다고 설명한다. Nidec의 $s f_a\le8$ 권고와 FETTE 예제의 9.56은 동일한 보편 한계가 아님을 드러낸다. 동일 공구·기계 시험 조건에서 어느 가이드가 더 정확한지 독립 대조: not found. 따라서 공급사/제품별 규칙에 버전과 조건을 부여하고 교차 적용하지 않는다.

실무 최적화 계약(제안)은 아래와 같다.

$$
\max_{s,f_a,n_h,D_h} v_a
\quad\text{s.t.}\quad
h_{tip,max}\le h_{lim},\ 
\delta_x\le\delta_{x,lim},\
\delta_y\le\delta_{y,lim},\
(n_h,n_w,M,P)\in \mathcal E_{machine}.
$$

$\mathcal E_{machine}$은 실제 설비의 rpm-토크-출력·가공 기하·클램프 허용 영역이며, 한계는 승인된 공구/기계 문서로 정한다. $h_{lim}$은 공급사 제시값이 있더라도 공구별 승인 전에는 provisional. 목표치는 단일 부품의 시간만이 아니라 품질 및 공구교환 비용을 포함한 생산성이다. 근거: FETTE·Nidec 위 자료; Liebherr LC 60–130 카탈로그 https://www-assets.liebherr.com/media/bu-media/lhbu-lvt/broschures/gear-cutting-machines/gear-hobbing-machine-lc-60-130.pdf

### 2.3 평균 에너지와 간헐 칩 부하: 카탈로그 힘 모델을 어떻게 제한해서 쓸 것인가

Kistler 9170B 회전형 동력계 2025년 매뉴얼(012-021e-06.25), pp. 25–27의 절삭 부하 산정은 Kienzle 형태를 사용한다. Ingersoll Cutting Data & Parameters, p. 7의 밀링 계획 계산도 칩 두께 의존 비절삭저항과 체적 제거량에 의한 동력식을 제시한다. https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf ; https://www.ingersoll-imc.de/fileadmin/user_upload/user_upload/pdfs/Handbuecher/Handbuch_Schnittwerte_F_B_EN.pdf

기본 관계와 이를 호빙 절삭날에 확장한 제안:

$$
k_c(h)=k_{c1.1}(h/h_0)^{-m_c},\quad h_0=1\,\mathrm{mm},\qquad
F_{c,j}\approx k_c(h_j)b_jh_j .
$$

$k_c,k_{c1.1}$: N/mm², $m_c$: 무차원 칩 두께 지수, $h_j$: 날 요소 j의 미절삭 칩 두께(mm), $b_j$: 해당 요소의 절삭폭(mm), $F_{c,j}$: 주절삭력 N. $h_j=0$에는 이 식을 평가하지 않는다. Kistler 설명은 단일 절삭날의 단순화이고 마모·냉각 영향은 제외한다. 호빙으로 확장하려면 CAD swept volume 또는 검증된 칩 형상 계산기로 실제 날별 $b_j,h_j$와 힘 방향을 얻는다. 전체 호브 토크는 각 힘의 모멘트 합으로 구한다.

$$
M_c(\phi,q)=10^{-3}\sum_{j\in\mathrm{engaged}}
(\mathbf r_j\times\mathbf F_j)\cdot\mathbf e_h .
$$

$\phi$: 호브 위상 rad; $q$: 이송 위치 mm; $\mathbf r_j$: 주축 기준 날 위치벡터 mm; $\mathbf F_j$: 날에 작용하는 힘 N; $\mathbf e_h$: 호브 축 단위벡터. $10^{-3}$은 N·mm를 N·m로 변환한다. 부호는 센서 좌표계와 저항 방향에 맞춘다. 단순 주절삭력만 사용할 경우 다른 방향 힘과 실제 모멘트 투영을 근사한 것임을 표시한다. 참고: 기존 M110의 상세 칩 모델, 그리고 실무 기계 SPARTApro 적용 Klocke et al. (2017) https://doi.org/10.1016/j.promfg.2017.11.016

저비용 공장 틱 모델은 실제 잔삭 체적 변화 $\Delta V$ (mm³), 틱 내 제거 시간 $\Delta t$ (s)를 사용한다.

$$
Q=\Delta V/\Delta t\ [\mathrm{mm^3/s}],\quad
P_c=\frac{k_{c,eff}Q}{1000}\ [\mathrm W],\quad
u_c=k_{c,eff}/1000\ [\mathrm{J/mm^3}].
$$

여기서 $k_{c,eff}$는 제거 체적에 가중한 등가 에너지 계수로 보정한 값이며, 모든 날의 단순 산술평균 $k_c$가 아니다. 힘×속도와 체적 제거율의 관계로부터 유도한다. 날별 절삭속도 $v_j$ (m/s)를 사용하면 $P_c\approx\sum_j F_{c,j}v_j$. 호브 외 다른 축의 기계적 일률을 무시하는 준정상 근사에서 $\omega_h=2\pi n_h/60$ (rad/s), $\bar M_c\approx \bar P_c/\omega_h$ (N·m)이다. 다른 축의 동력 기여나 가속이 크면 주축에 배분하는 추가 모델이 필요하다. 일반 밀링의 실무 계산과 단위 환산 근거: Ingersoll p. 7 위 URL.

### 2.4 새로 필요한 층: 기계 드라이브 및 센서의 관측 모델

현장 신호는 절삭력의 원인과 기계의 관측 결과가 섞여 있다. Klocke, Döbbeler, Goetz, Chandra (2017), 산업용 Gleason-Pfauter P400의 동력 계측 연구에서는 공구측 시뮬레이션 토크와 모터측 유효전력 파형의 차이가 관측되었다. Klocke, Döbbeler, Goetz (2018), Procedia Manufacturing 18, 43–49는 주축 강성 감소를 피하기 위해 유효전력을 쓰는 경우 전달 특성 및 필터를 보상하려고 했다(초록 확인). https://doi.org/10.1016/j.promfg.2017.11.016 ; https://doi.org/10.1016/j.promfg.2018.11.006

단일 등가축으로 환산한 회전 운동량 수지(우리 모델 제안):

$$
M_{drive,h}=M_c+M_{loss}(\omega_h,T_{machine})+J_{eq}\dot\omega_h
$$

$$
P_{motor,in}\approx \frac{\omega_hM_{drive,h}}{\eta_{drive}},\qquad
P_{grid}=P_{motor,in}+P_{other\ axes}+P_{aux}.
$$

$M_{drive,h},M_c,M_{loss}$: N·m; $J_{eq}$: kg·m²; $\dot\omega_h$: rad/s²; $\eta_{drive}$: 무차원 효율; $P$: W; $T_{machine}$: 기계 온도(℃ 또는 K, 정의 고정). 기어비가 있으면 축 토크와 관성을 같은 호브축 기준으로 환산한다. 회생·제동과 영속도는 이 단순 전력식을 그대로 사용하지 않으며, 별도의 드라이브 모델 또는 계측값을 사용한다. Kistler·MHI의 계측 및 기계 토크 영향과 ISO 전력 계측 경계 참고: https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf ; https://www.mhi.com/jp/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e573/e573030.pdf ; https://www.iso.org/standard/66354.html

모터측에서 읽는 신호 $y$는 실제 절삭 토크와 구별해서 다음과 같이 둘 수 있다(선형 구간 국소 근사, 제안).

$$
y(t)=b_0+\left[H * M_{drive,h}\right](t)+\epsilon(t),\qquad
H(s_L)=\frac{G e^{-s_L t_d}}{(1+s_L\tau_1)(1+s_L\tau_2)} .
$$

$s_L$은 라플라스 변수 s⁻¹(호브 줄 수 s와 무관), $G$: 센서 단위/N·m의 이득, $b_0$: 영점, $\tau_i,t_d$: s, $\epsilon$: 노이즈. $*$는 합성곱. 실제 축 관성, 드라이브 제어 루프, 센서 필터를 구별해 식별해야 하고 두 실극을 갖는 이 형식은 보편 전달함수가 아니다. 2017 연구의 Fig. 5는 PT1/PT2 전달 특성의 비교 예이며 계수를 수작업 선택했다고 설명한다. 따라서 해당 논문 값도 우리 기계의 고정 기본값으로 쓰지 않는다. 독립 보정 입력이 없으면 $H$는 not found. https://doi.org/10.1016/j.promfg.2017.11.016 ; 공개 회의록 https://edocs.tib.eu/files/e01mv19/1067805044.pdf

전력 장부 정의(제안):

$$
E_{grid,kWh}=\frac{\sum_k P_{grid,k}\Delta t_k}{3.6\times10^6},\qquad
e_{good}=\frac{E_{grid,kWh}}{N_{good}}.
$$

분모는 각각 J/kWh 환산계수와 해당 경계에서 품질 합격한 개수다. $N_{good}=0$일 때 개당 양품 에너지는 정의되지 않는다. 절삭동력, 공작물 축 에너지, 대기·보조기기 에너지를 중복 합산하지 않는다. ISO 14955-2/-3 공개 범위 https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/72179.html

## 3. (c) 공개 계수와 적용 범위: 실제 수치를 쓰되 증거 종류를 분리

### 3.1 절삭저항에 대한 벤더 자료

기존 조사에서 확인한 호빙 전용 절삭날 계수와 별개로 다음 일반 절삭 자료가 실제 센서 부하 선정과 공정 견적에서 사용 가능한 참고치다. **계수의 출처가 호빙 직접시험인지, 일반 밀링/절삭용 표인지 구분한다.**

Kistler Group (2025), 9170B Instruction Manual, p. 27 Table 1은 Degner, Lutze, Smejkal의 Chip Machining에서 인용한 재료별 대표 계수를 수록한다. 공통 측정조건: 절삭속도 100 m/min, 솔리드 초경, 주절삭날 각 70°, 공구 각 90°, 표의 다른 각 $\lambda=0°$, 코너 반경 0.8 mm, 여유각 5°, 강재 경사각 6°. 원 시험의 소재별 경도, 실제 칩 두께 스윕 범위 및 표준불확도: not found. 아래 $m_c$는 표의 $(1-m)$에서 1을 빼는 것이 아니라 $m_c=1-(1-m)$로 변환했다. https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf

| 재료 | k_c1.1 N/mm² | m_c (계산) | 출처/용도 |
|---|---:|---:|---|
| C45E | 2200 | 0.14 | Kistler p.27, 일반 절삭 대표값 |
| 16MnCr5 | 2100 | 0.26 | 동일 |
| 20MnCr5 | 2140 | 0.25 | 동일 |
| 42CrMo4 | 2500 | 0.26 | 동일 |

이 네 재료의 표 수치 범위는 $k_{c1.1}=2100$–$2500$ N/mm², $m_c=0.14$–$0.26$이다. 이는 표에서 선택한 재료의 최소/최대값일 뿐 재료 내부 변동 또는 통계적 신뢰구간이 아니다. 호빙의 날끝이 같은 경사각/절삭속도/절삭조건이라는 보장도 없다.

교차 비교: Ingersoll의 p. 7 밀링 계산 예는 42CrMo4에 $k_{c1.1}=1615$ N/mm² 및 $m_c=0.24$를 사용하며, 해당 예의 절삭속도 200 m/min, 직경 80 mm, 유효 날 9개, 인서트 BOMT130404R, $h_m=0.15$ mm, 효율 0.80(가정)을 명시한다. 계산 예에서 $k_c=2546$ N/mm², 주축 동력 약 7.3 kW를 얻는다. 독립 계수 측정 원자료 및 불확도: not found. 출처 https://www.ingersoll-imc.de/fileadmin/user_upload/user_upload/pdfs/Handbuecher/Handbuch_Schnittwerte_F_B_EN.pdf

같은 42CrMo4라도 카탈로그의 기준값은 1615와 2500 N/mm²로 다르다. $h=0.15$ mm의 동일 가상 조건에서 Kistler 표의 $2500(0.15)^{-0.26}\approx4094$ N/mm²로, Ingersoll 예의 2546 N/mm²보다 약 61% 크다(본 보고서 산술, 두 문서 값에 기반). 이는 카탈로그가 서로 모순된다는 증명이 아니라 조건을 무시한 계수 복사의 위험을 나타낸다. 소재 이름만 같다고 두 값을 평균해 호빙 계수로 승인하지 않는다.

클램핑 공급사 HAINBUCH MANOK 운전/설치 매뉴얼 pp. 38–39 Table 9의 일반 절삭력 산정용 근사 표는 미경화 침탄강 분류(16MnCr5 등)에 이송 0.1/0.5/1.0 mm에서 각각 2920/1840/1500 N/mm²를, 예비 풀림 조질강 분류(C45, 42CrMo4, 34CrNiMo6 등)에 각각 2850/1960/1660 N/mm²를 제시한다. 해당 매뉴얼은 재료 분류가 근사이므로 실제와 큰 차이가 있을 수 있고 한계 부근에서는 직접 값을 확인하도록 한다. 여기서의 이송은 해당 매뉴얼의 일반 가공 입력이지 호빙의 $f_a$ 또는 $h_{tip,max}$와 같지 않다. 원 측정 실험 조건/불확도 not found. https://www.hainbuch.com/fileadmin/Mediendatenbank/English/Service/Downloads/Installation-manuals/Stationary-clamping-devices/MANOK.pdf

### 3.2 계수 증거 등급과 운전 가능 영역

| 값의 종류 | 자료에서 확인한 수치 또는 조건 | 허용하는 사용 |
|---|---|---|
| 최대 칩 두께 경험 목표 | FETTE 구판 0.20–0.25 mm, 초경 솔리드 소재 가공 0.12–0.20 mm; 동일 자료 p.159 | 후보 이송 스크리닝. 호빙 재료별 계수 범위가 아님. https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf |
| 줄 수–이송 제약 | Nidec z/s≥9, s f_a≤8 권고 | 해당 공구 벤더 선택 규칙. https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/ |
| 일반 절삭 Kienzle | 위 선택 강재 2100–2500 N/mm², 지수 0.14–0.26, 100 m/min의 표 조건 | 계측 범위·초기 민감도. 호빙 직접 승인 금지. https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf |
| 일반 밀링 42CrMo4 계산점 | 1615 N/mm², 0.24, 200 m/min 예 | 단위 테스트/견적 예제. https://www.ingersoll-imc.de/fileadmin/user_upload/user_upload/pdfs/Handbuecher/Handbuch_Schnittwerte_F_B_EN.pdf |
| 장비 운동 한계 예 | Liebherr LC 60–130 공구축 최고 7000 rpm, 테이블 최고 1400 rpm, 제조사 제시 절삭속도 최대 1700 m/min | 각 최대치가 동시에 가능한 토크·공구 조건은 별도 확인. https://www-assets.liebherr.com/media/bu-media/lhbu-lvt/broschures/gear-cutting-machines/gear-hobbing-machine-lc-60-130.pdf |
| 호빙 전용 계수와 동적 전달계수 | 재료·호브 코팅·마모·냉각·칩두께별 독립 측정 범위 및 공분산: not found | 미보정 상태로 등록; 프로젝트 외부 기계의 값 복사 금지. |

### 3.3 실패 조건 및 설비 상태

(1) 비절삭저항 식은 매우 얇은 칩에서 $k_c$가 급격히 커지며 $h=0$에서 정의되지 않는다. 미끄럼·날끝 눌림·마찰의 영향이 지배적인 상태를 재현하는 모델로 보지 않는다. Kistler p.26은 단순 계산에서 여러 영향이 제외됨을 명시한다. https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf

(2) 줄 수와 가공 속도만으로 시간을 최적화하면 칩 부하, 품질 및 공구 상태가 누락된다. FETTE와 Nidec의 제한 및 상충 사례는 §2.2 참조. 동일 공급사 안에서도 사용 목적(정삭/황삭)이 다르다. https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf ; https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/

(3) 공구 시프트는 부하의 교란 변수다. Hendricks, Troß, Brimmers, Bergs (2022), Forschung im Ingenieurwesen 86, 807–818, Fig. 9–11의 소량 생산시험에서는 최종 팁 마모폭 약 40 µm, 시프트 간격 3.142 mm이며 주축 전력 최대치의 주기적 변동이 공구 시프트 주기와 관련됨을 보였다. 단순 부하 증가를 마모로만 판단할 수 없다. https://doi.org/10.1007/s10010-022-00593-z

(4) 얇은 공작물, 기계 강성/코깅·실 마찰, 클램프 조건이 달라지면 치형 정확도나 부하 신호가 변한다. Ishizu & Takada (2020)의 소형 감속기 기술보고에 기계 개선 사례가 있다. https://www.mhi.com/jp/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e573/e573030.pdf

(5) 전력·CNC 토크 신호로 공구 절삭 토크의 피크를 복원하려면 센서 전달 모델의 확인이 필요하다. 2017 산업용 호빙기 시험에서 단순 비교 상관이 약했으며, 2018 후속 연구도 전달 특성 보정 문제를 다뤘다. https://doi.org/10.1016/j.promfg.2017.11.016 ; https://doi.org/10.1016/j.promfg.2018.11.006

(6) 추천 운전 한계를 넘거나 공구·소재 이력이 바뀌면 모델은 OUTSIDE_ENVELOPE, 미계측이면 UNCALIBRATED_LOAD로 반환한다. 이 두 상태에서 기본 시간 예측은 여전히 가능할 수 있으나 정확한 부하와 품질 판정은 보류한다. 이는 위 근거에 따른 프로젝트 정책 제안이다.

## 4. (d) 신규 산업용 시험 및 공개 시간 자료

### 4.1 실제 산업용 기계에서 CNC 토크·이송·가공시간을 함께 관측한 사례

**Xing Liu, Fei Zhao, Xuesong Mei (2017), A Fuzzy Adaptive Controller for Constant Cutting Torque in High-Performance Gear Hobbing Process, IEEE International Conference on Advanced Intelligent Mechatronics (AIM), Munich, pp. 1725–1730.** DOI https://doi.org/10.1109/AIM.2017.8014267 ; 저자 공개 사본 https://www.researchgate.net/publication/319368208_A_fuzzy_adaptive_controller_for_constant_cutting_torque_in_high-performance_gear_hobbing_process

장비는 KALIBO YKXM3132CNC3, GNC-1 제어기. 인버터에서 CNC를 거쳐 RS232C(19200 bps)로 취득한 주축 토크 신호의 표본 주기는 16 ms이다. Table II–III, p. 1729의 공정 입력 중 핵심은 스퍼 기어 모듈 6, 19치, 압력각 20°, 45# 강 HB220, 전위 0, 1줄 10홈으로 해석되는 공구 표기(number of origins 1, number of columns 10), 호브 외경 112 mm, 260 rpm, 고정 축방향 이송 5 mm/min, 2회 절입(8.4 및 4.8 mm, 문서 표기), up-cut이다. 치폭, 실제 축 위치 전 이력, 호브 정격 토크 N·m, 신호 필터·동력 교정 및 계측 불확도: not found. 절입은 해당 표의 두 값을 그대로 기록하고 2회 절입의 총형상 깊이 정의가 확인되지 않은 상태에서 임의 합산하지 않는다.

| 관측량 (Table IV, p. 1729) | 일정 이송 | 적응 이송 |
|---|---:|---:|
| 전체 보고 가공 사이클 s | 1364.8 | 951.0 |
| 에너지 kWh | 0.873 | 0.601 |
| 최대 토크 % of rated value | 28.7 | 27.1 |

보고 결과의 차이를 직접 계산하면 시간 절감률 $(1364.8-951.0)/1364.8=30.32\%$, 에너지 절감률 $(0.873-0.601)/0.873=31.16\%$이다. 분모는 고정 이송 실험 결과이며, 각각 1패스가 아니라 문서의 두 번 이송을 포함한 전체 실험 값이다. 이 수치들은 해당 시험의 관측이지 다른 공정의 예상 절감률이 아니다. 출처 위 논문 Table IV.

원문 위치: Fig. 10(p.1729)은 일정 이송 시 토크·전력·이송의 시간 파형, Fig. 11(p.1729)은 적응 이송 시 같은 세 신호; x축 ms, 토크 표시 0.1% of rated, 절삭 전력 W, 이송 mm/min. 적응 제어 목표 25.5% 정격. Table IV는 사이클·에너지·최대 토크 요약. CSV, 센서 정확도, 정격 N·m, 온도/필터 이력: not found. 그래프 파형 디지타이징 미수행.

계측 대역폭 해석(본 보고서의 계산): 호브 260 rpm, 홈 수가 10이라면 홈 통과 기본 주파수 $g n_h/60=43.33$ Hz, 샘플 16 ms에서 $f_s=62.5$ Hz 및 나이퀴스트 주파수 31.25 Hz이다. 최소한 이 조건에서는 그 신호만으로 날 통과 주파수나 고차 순간 피크를 충실히 복원할 수 없다. 따라서 평균/저주파 제어 토크와 가공시간 평가 후보로는 유용하나 L2 공구별 순간 토크의 정답으로는 불충분하다. 이 계산은 위 표의 10홈 해석을 조건으로 한다.

후속 연구 Xing Liu, Fei Zhao, Xuesong Mei, Tao Tao, Jianguang Shen (온라인 2018, 권호 2019), Proceedings of the Institution of Mechanical Engineers Part C 233(10), 3331–3345, https://doi.org/10.1177/0954406218813393 은 스퍼/헬리컬 산업용 NC 호빙에 정적 토크 기반 적응 이송을 적용했으며 두 실험에서 약 40%, 30% 절삭시간 절감을 보고한다(초록 근거). 이 수치는 별도 실험 조건의 보고값이며 일반화하거나 2017 시험과 합산하지 않는다. 독립 현장 반복 시험 및 상세 원시 자료: not found.

### 4.2 주축 전력에서 공구 토크를 추정하는 경우의 실패 근거

F. Klocke, B. Döbbeler, S. Goetz, D. Chandra (2017), Data Synchronization for Model-Based Process Monitoring, Procedia Manufacturing 14, 136–142 (MIC 2017). DOI https://doi.org/10.1016/j.promfg.2017.11.016 ; 공개 회의록 https://edocs.tib.eu/files/e01mv19/1067805044.pdf

Fig. 1 및 §2.1: Gleason-Pfauter P400, SINUMERIK 840 Dsl, 주축 19.5 kW, PM-HSS 호브, (Al,Cr)N 코팅, 직경 120 mm, 15홈, 16MnCr5 미열처리 스퍼 기어, 모듈 3.9 mm, 29치, 절삭속도 160 m/min, 축방향 이송 1.5 mm/rev. Montronix PS200-DGM 유효전력 측정기, 10 kHz 샘플, 증폭 8배, high bandwidth 필터 설정.

Fig. 2(a) p.138은 SPARTApro로 계산한 1회전 토크이고 Fig. 2(b)는 측정 전력을 시뮬레이션 최대 토크에 맞추어 스케일한 값이다. **Fig. 2(b)의 N·m 표시를 독립 토크 센서 실측으로 사용하면 안 된다.** Fig. 3(p.139)은 신호 대조, Fig. 4(p.139)는 13개 구간의 상관 비교, Fig. 5(p.140)는 전달 모델의 예다. 원시 전력 W 및 토크 N·m의 쌍 파일, 교정성적서, 관측 대역폭 수치 및 불확도: not found.

보고 결과: 13개 회전 구간에서 단순 상관계수 0.35–0.55, 평균 0.46. 15개 피크인 시뮬레이션 신호에 대해 관측 전력에서는 14개 피크를 설명한다. 두 신호의 시간 정렬과 스케일링도 개입되므로 정확도 증명으로 해석하지 않는다. §3.2는 전달 특성을 인식해야 하는 이유를 보여 준다. 출처 위 논문 Fig. 2–5.

자료 내부의 일관성 점검: 문서의 15홈 표기와 본문 한 곳의 16 flutes 표현이 다르다. 또한 명목 160 m/min 및 120 mm로 계산하면 약 424.4 rpm이고 회전주기는 약 141.4 ms인데, 원문은 시뮬레이션 비교 구간의 회전주기를 약 121 ms로 기술한다. 실제 엔코더 기록이 없으므로 둘을 강제로 일치시키지 않는다. 따라서 이 사례는 절대 토크나 시간의 검증세트가 아닌 관측모델 분리 및 스케일링 함정의 근거로 사용한다.

### 4.3 벤더·현장 생산시간 자료 — 무엇이 실제 분모인가

| 공급사 및 문서 | 공개 숫자, 위치 | 적절한 사용과 한계 |
|---|---|---|
| EMAG Koepfer, HLC 150 H, 2023년경 공식 보도자료 | 전기차 로터축 가공 사이클 35 s, DIN Q7; High gear quality scores 절 | 셀의 사이클 규모 후보. 실제 모듈·이 수·치폭·호브·이송 이력 및 사이클 경계 세부, 실험 불확도: not found. https://www.emag.com/company/news-media/press/single-view/article/gear-hobbing-machine-hlc-150-h-from-emag-koepfer-high-precision-gear-cutting-of-the-e-car-rotor-shaft-in-a-fast-cycle/ |
| Liebherr, LC 60–130, 제조사 카탈로그 p.3 | Ø60 mm 이하 휠의 고속 로더 장착 시간 1.4 s, chip-to-chip 3 s 미만; 링 로더 chip-to-chip 4.4 s | 보조시간 추정. 절삭시간 또는 전체 사이클로 오인하지 않는다. 조건별 반복수와 계측 불확도 not found. https://www-assets.liebherr.com/media/bu-media/lhbu-lvt/broschures/gear-cutting-machines/gear-hobbing-machine-lc-60-130.pdf |
| Liebherr, HMC Gears 고객사 사례, 2020/2021 | 직경 4 m 더블 헬리컬 기어 1–2일, 일반 헬리컬 기어 약 4 h; Productivity 절 | 대형 특수 기어의 생산 규모 사례. 전체 공정/다패스 포함 가능; 1패스 시간·공정 이력·계측 불확도 not found. https://www.liebherr.com/en-in/gear-technology-and-automation-systems/information-service/customer-magazine/customer-magazine-2020/customer-report-hmc/gear-hobbing-machine-lc4000-4143203 |
| Liu et al., IEEE AIM 2017 | 1364.8/951.0 s, Table IV, §4.1의 조건 | 비교적 상세한 산업용 시험, 2회 절입 사이클. 개별 패스의 분리 시간 원시 표와 uncertainty not found. https://doi.org/10.1109/AIM.2017.8014267 |

여기서 벤더 사례는 생산가능 규모에 대한 보고 또는 홍보 자료이지 독립적으로 검증된 물리 모델 데이터셋이 아니다. 데이터 수집 설계를 만들거나 엔진 출력의 규모를 검토할 때 사용하고, 누락된 경로를 역산해 맞추고 다시 검증하는 용도로 사용하지 않는다.

### 4.4 현장 설비 계측기 선택 및 불확도

Marposs ARTIS CTM V6.2 제품 설명(공개 PDF p.1)은 기계 제어기에서 토크 정보를 얻는 DTA 및 여러 CNC 인터페이스, 구간별 모니터링, 절삭 부하·마모·과부하 검출, 옵션인 N·m 스케일링 및 적응 이송을 제시한다. Gear Solutions의 현장 기사에서는 전송기 제조사와 실제 호빙 설비 데이터를 이용한 감시 사례 및 공정별 기준 신호/허용 띠를 소개한다. 제품 기능 소개 자체가 토크 계측의 독립적인 정확도 보장은 아니다. https://www.marposs.com/media/18724/d-1/t-file/ARTIS_DB_CTM_V6_2_EN.pdf ; https://gearsolutions.com/features/intelligent-process-monitoring-is-advancing-gear-making-productivity/

공구측 기준 측정 후보: Kistler 9170B (2025, 제조사 Instruction Manual, §10, pp.54–55, Annex pp.65–69). 측정 범위별 토크 ±10/20/50/100 N·m, 개별 축 허용 범위는 어댑터와 동시 부하 조건에 좌우된다. 명목 회전수 상한 16000 rpm; 채널 샘플링 2.5/5/10 kHz, 대응 대역폭 약 0.8/1.6/3.2 kHz; 선형성 ±1% FSO 이내, 히스테리시스 1% FSO 이내; 축력 $F_z\to M_z$ 크로스토크 계수 ±1 mN·m/N 이내. 출처 https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf ; 영문 사양서 https://kistler.cdn.celum.cloud/SAPCommerce_Download_original/003-608e.pdf

이 사양은 후보 측정기의 제조사 조건이지 위 Liu 또는 Klocke 시험에 실제 장착된 계측기의 불확도가 아니다. 예를 들어 축력 1000 N이라면 위 크로스토크 한계에 해당하는 토크 성분은 1 N·m이다(산술 예시; 단일 성분만 고려). FSO의 정의 및 선택 범위를 확인하지 않고 읽은 토크의 ±1%로 바꾸지 않는다. 토크 동력계의 축 장착과 공구 강성 변화, 센서 교정, 위상 동기, 노이즈 및 온도, 공구·기계 전달 특성을 함께 평가한다. 적합한 실제 장착 호브용 어댑터, 시험별 교정성적 및 확장불확도: not found.

## 5. (e) 독립 검증: 공구·기계·센서·생산계획을 분리한 인수시험

아래는 실제 시행 전의 검증 설계 제안이며 시험 합격 결과가 아니다. 측정과 모델 검증을 구별하는 근거는 ISO 230-2 https://www.iso.org/standard/55295.html ; ISO 22514-7 https://www.iso.org/standard/89276.html ; ISO 14955-2/-3 https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/72179.html 이다.

### 5.1 공개 자료를 이용한 부분 검증

| 후보 | 사전에 사용할 입력 | 예상 관측과 오차 단위 | 판정 |
|---|---|---|---|
| FETTE Table 2 | 위 고정 기하, 1/2/3줄 및 이송값 | 상대 가공시간 1/1.64/2.20 (무차원) | 계산식의 회귀 테스트. 같은 카탈로그 식의 계산 예라 독립 물리 검증 아님. https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf |
| Liu 2017 고정 이송/적응 이송 | Table II–III, Fig. 10–11 입력 이력 후보; 실제 위치/치폭 not found | 사이클 s, 에너지 kWh, 정격 %의 평균·피크; 정격 N·m not found | 관측 신호/사이클 테스트의 자료 후보. 원본 경로를 확보해야 절대 시간 모델 검증 가능. https://doi.org/10.1109/AIM.2017.8014267 |
| Klocke 2017 | Fig. 1 조건, Fig. 2–4 | 파형 유사도, 시간 지연 s, 피크 개수 | 관측 모델 구조 테스트; 스케일이 시뮬레이션에 맞춰져 있어 독립 토크 정답으로 사용 불가. https://doi.org/10.1016/j.promfg.2017.11.016 |

이들 결과를 이미 읽었으므로 이번 보고서에서 진정한 blind validation을 수행했다고 주장할 수 없다. 전체 입력·출력·불확도가 일치하는 추가 공개 held-out 세트: not found.

### 5.2 현장 봉인 검증 P-HOLD-01

예시 수치는 **새 실험 설계를 위한 합성 설정**이다. 실제 안전 운전 레시피가 아니므로 공구·기계 공급사의 승인 범위로 변경하여 결과 열람 전에 봉인한다. 고정 속도에서 이송이 변화하는 현장 사례의 설계 근거: Liu et al. (2017) https://doi.org/10.1109/AIM.2017.8014267 ; Nidec 설계 지침 https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/

| 필드 | 사전 봉인 입력 |
|---|---|
| 공작물 | 예시 16MnCr5, 미열처리, 실제 HB와 로트 기록, 스퍼 m_n=2 mm, z=30, 치폭 20 mm, 실제 CAD 저장 |
| 공구 | 가상 D_h=80 mm, s=1, g=12, 소재/코팅/날끝/실제 성적서 및 x_shift 기록 |
| 경로 | 독립 CNC 계획에서 확정한 가상 L=45 mm, 절입 깊이는 실제 CAD와 승인된 레시피에 따름; 시작·종료와 접촉 경계 기록 |
| 명령 이력 | n_h=300 rpm 일정, q=0~15 mm에서 f_a=1.0 mm/work rev, 15~30 mm에서 2.0, 30~45 mm에서 1.0; 가감속/정지 없는 수학적 예 |
| 관측 모델 | 독립 무부하/토크 센서 교정 시험과 계수 식별 세트에서 얻은 $M_{loss},H,k_{c1.1},m_c$ 및 공분산을 먼저 봉인; 현 시점 값 not found |
| 실제 기록 | 호브·공작물 각도, 이송 위치, 실제 속도, 공구측 토크 N·m, 드라이브 정격 % 및 변환, 그리드 전력 W, 공구 상태, 전후 CAD/질량 |
| 예측 목표 | passTime_s, removedVolume_mm3, cycleEnergy_kWh, meanToolTorque_Nm, phaseTorque_Nm(지원될 때), 드라이브 표시 및 품질 검사 별도 |
| 독립성 | 이 패스/소재 로트의 관측 토크·전력·실제 시간은 적합이나 모델 선택에 사용 금지; 계수 보정은 다른 패스/별도 시험. 결과 관리자와 모델 작성자를 분리 |

예시 계산: $n_w=10$ rpm, 세 구간의 이송속도는 10, 20, 10 mm/min이고 각 소요시간은 90, 45, 90 s, 따라서 이송시간의 폐형 예측 225 s이다. 홈 통과 주파수는 $12\cdot300/60=60$ Hz이다. 공장 틱이 길더라도 90 s·135 s·225 s에서 이벤트를 정확히 분할하고, 토크 파형은 위상 적분 또는 내부 하위 시간망을 사용한다. 실제 시험은 아직 하지 않았으므로 225 s는 합성 레시피 계산값이지 실기계 확인값이 아니다. 공구와 실제 치형이 적합한지는 현장 확인이 필요하다.

추가 케이스 P-HOLD-02는 동일 기하에서 다른 공구 시프트 위치와 공구 마모 상태로 사전에 정한 공정 조건을 사용한다. P-HOLD-03은 합격된 스퍼 모델을 확장해 헬리컬의 실제 전자기어박스 및 차동 회전 입력을 검증한다. 여러 공구 상태가 부하에 영향을 준다는 실측 근거: Hendricks et al. (2022), Fig. 10–11 https://doi.org/10.1007/s10010-022-00593-z

### 5.3 오차 정의와 acceptance tolerance를 정하는 방법

오차 단위 및 분모(프로젝트 제안)는 다음과 같다. $\hat y_i$는 관측을 열기 전에 봉인한 예측, $y_i$는 해당 센서 및 경계의 실측값, $N$은 독립 검증 패스 수 또는 동일 비교 격자 샘플 수다.

$$
e_{T,i}=\hat T_i-T_i\ [\mathrm s],\quad
e_{E,i}=\hat E_i-E_i\ [\mathrm{kWh}],\quad
e_{V,i}=\hat V_i-V_i\ [\mathrm{mm^3}],\quad
e_{M,i}=\hat M_i-M_i\ [\mathrm{N\,m}].
$$

$$
\mathrm{RMSE}_M=\sqrt{\frac{\sum_i w_i(\hat M_i-M_i)^2}{\sum_i w_i}}
\quad[\mathrm{N\,m}].
$$

$w_i$는 시간 또는 위상 비교 간격의 가중치로 고정하며 균등하면 1. 평균토크, RMS, 최대 또는 사전 지정 분위수는 서로 다른 관측이다. 피크 계산의 센서 대역폭/필터, 주축 위상 원점 및 입력·출력 지연 보정은 봉인 전에 확정한다. 상대 오차를 쓸 경우 $100e/y_{ref}$에서 $y_{ref}>0$을 미리 명시한다. 정격 %와 N·m는 정격이 독립 확인된 경우에만 변환한다. 관측 신호 차이 근거: Klocke et al. (2017) https://doi.org/10.1016/j.promfg.2017.11.016

허용오차의 출처를 생산 목적에 맞게 나눈다.

- 시간: 생산계획에서 허용 가능한 설비 점유 및 시간 예측 오차를 사전 정한다. 예시: 합성 225 s에 5%를 계약상 허용하면 $\tau_T=11.25$ s. 이 5%는 예제 설계값이며 표준 규정이 아니다.
- 에너지: 공정 경제성 비교의 허용 비용 오차 $C_{tol}$과 단가 $p_e$ (원/kWh)를 고정하면 $\tau_E=C_{tol}/p_e$ (kWh). 전기 요금 체계가 복잡하면 실제 장부 목적 함수에서 유도한다.
- 토크: 검증 목적이 공구·기계의 평균 부하 계획인지 동적 과부하인지 먼저 정한다. 정격 여유, 승인된 경보 범위와 독립 측정 불확도를 근거로 $\tau_M$ (N·m)를 정한다. 동적 피크 검증 없이 실장비의 안전 제어 한계를 설정하지 않는다.
- 재료/품질: 전후 체적의 허용오차와 치면 허용편차는 별개. 제품 도면 및 지정 표준에서 품질 공차를 확보한다. ISO 1328-1 https://www.iso.org/standard/45309.html

독립 표준불확도 근사:

$$
u_{val}^2=u_{obs}^2+u_{inputs}^2+u_{coeff}^2+u_{numerical}^2,\qquad U=k u_{val}.
$$

각 항은 동일 관측량 단위의 표준불확도이다. $u_{obs}$는 기준 센서 교정·영점·반복성·크로스토크·필터 및 위상 정렬, $u_{inputs}$는 축·형상·레시피 입력, $u_{coeff}$는 독립 적합 계수의 공분산 전파, $u_{numerical}$은 시간·위상 격자의 오차다. 상관이 있으면 공분산항을 포함한다. $k$는 요구 포함확률 및 분포에 따라 사전 선택한다. 그래프 판독이면 추가 판독 불확도 포함. 참조: JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; Kistler 9170B manual Annex https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf

**판정 계약 제안:** $|e|+U\le\tau$이면 합격, $|e|-U>\tau$이면 불합격, 그 사이면 보류. 측정 불확도 미확보 또는 실사용 한계 미지정이면 보류한다. ISO 14253-1의 GPS 측정 판정 개념을 참고하지만, 이 식은 그 표준을 시뮬레이션에 그대로 적용한 것이 아니라 우리 모델의 보수적 가드밴드 제안이다. https://www.iso.org/standard/70137.html

### 5.4 현장 발주/승인 체크리스트

우리 프로젝트에서 새로 추가할 구매·인수·교정 기록은 다음과 같다.

| 단계 | 봉인 자료/확인사항 | 근거 |
|---|---|---|
| 장비 인수 | 기계 형상, 축 정확도 및 동기 전달 시험, rpm–토크 운전 한계 | ISO 6545, ISO 230-2 https://www.iso.org/standard/12939.html ; https://www.iso.org/standard/55295.html |
| 공구 인수 | 줄/홈·직경·코팅·공구 도면·검사증과 공급사 권장 칩 두께 | ANSI/AGMA 1102-C19 https://members.agma.org/MyAGMA/MyAGMA/Store/Item_Detail.aspx?Category=STANDARDS&iProductCode=1102_C19 ; Nidec https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/ |
| 센서 승인 | 기준 토크, 교정성적, 대역폭, 스케일, 반복성 및 부하 조합 | Kistler manual https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf ; ISO 22514-7 https://www.iso.org/standard/89276.html |
| 레시피 시험 | 무부하 및 동일 공구/소재의 별도 절삭계수 시험; 평균 및 위상 관측 분리 | Klocke et al. 2017 https://doi.org/10.1016/j.promfg.2017.11.016 |
| 에너지 | 기계 전원 계량 경계와 운전 상태, 양품 분모 | ISO 14955-2/-3 https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/72179.html |
| 양산 전 검증 | 사전 봉인된 새 패스에서 시간·체적·평균 부하 검증; 동적 안전 판정은 추가 시험 | ISO 14253-1 개념 https://www.iso.org/standard/70137.html ; Liu 2017 https://doi.org/10.1109/AIM.2017.8014267 |

## 6. 학술 모델과 실제 현장 간의 간극을 메우는 엔진 구조

기존 M110에서 제시한 L0/L1/L2를 유지하면서 다음은 실무 관점의 추가 설계다.

| 요소 | 데이터 필드(제안) | 동작 |
|---|---|---|
| 기계능력 및 인수 | machineId, axisMap, torqueSpeedEnvelope, acceptanceTestId, verifiedAxes, calibrationDate | 레시피가 기계 최대 rpm 하나만 충족하는지 아닌지 확인 |
| 공구 공급사 규칙 | supplierId, catalogEdition, hTipMinMax_mm, feedMarkLimit_mm, generatingDeviationLimit_mm, startsFlutesRule, application, sourceUrl | 후보 생성; 다른 공급사/제품 규칙과 병합 금지 |
| 절삭부하 | chipGeometryMap, kCoefficientSetId, chipThicknessEnvelope, materialGrade, hardness, coating, wearState, shiftPosition_mm | $Q$ 기반 평균 또는 위상별 힘 계산; 미계측 계수면 추정 표시 |
| 관측 변환 | sensorId, measurementLocation, units, ratedTorque_Nm, gain, offset, transferFunctionId, samplePeriod_s, bandwidth_Hz, filterId, uncertaintyId | 공구측과 드라이브측 신호를 분리 출력 |
| 운전 상태 | passId, q_mm, angle_h, angle_w, feedOverride, feedHold, shiftPosition, previousStockRef, cumulativeEnergy | 가변 이송·공구 교환·부분 틱 이벤트 정확 처리 |
| 승인 | kinematicsStatus, coefficientStatus, observationStatus, qualityStatus, heldOutTestId, outsideEnvelopeReason | 한 관측량 합격으로 다른 관측량까지 승인하지 않음 |

각 열의 설계는 자체 제안이다. 근거의 조합은 Nidec/FETTE의 레시피 선정, Klocke의 드라이브 관측, Hendricks의 시프트 영향, ISO의 장비·에너지 측정으로 구성된다. https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/ ; https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf ; https://doi.org/10.1016/j.promfg.2017.11.016 ; https://doi.org/10.1007/s10010-022-00593-z ; https://www.iso.org/standard/66354.html

권고 구현 단계:
1. 축별 명령/실제 좌표 및 시간으로 1패스 진행을 처리. 유한한 공장 틱보다 작은 완료 이벤트까지 정확하게 저장/복원.
2. 공구/기계 제약 카드와 단위·공급사 버전을 추가. 칩 두께·이송 자국의 계산 예를 회귀 시험으로 등록하되 독립 실측으로 승격하지 않음.
3. 전후 CAD·질량의 제거체적과 평균 에너지 모델을 연결. 일반 절삭 Kienzle 계수는 sensitivity-only; 독립 호빙 보정 후에만 수치 승인.
4. 관측 모델을 별도 adapter로 구축. 무부하·전력·토크 동시 계측에 의해 계수와 필터를 보정하고 정격%의 분모를 기록.
5. 봉인한 독립 패스에서 시간·체적·에너지·평균 토크의 기준과 측정시스템을 함께 평가. 동적 토크는 별도 승인한다.

실무의 관행과 학술 모델의 결합은 단순히 학술 모델의 칩 형상을 현장에 들여오는 것이 아니다. 제조사 범위 안의 레시피, 실제 이송 이력, 공구 상태, 계측기 전달함수, 기계별 안전/품질 요건이 있어야 같은 관측량을 비교할 수 있다.

## 7. 한계 및 남은 증거

- 신규 공개 원시 토크 CSV와 개별 패스 시간·전체 축 이력·교정성적서가 동시에 있는 자료: not found.
- 실제 현장 토크 센서 및 인버터 신호의 absolute uncertainty, 시험별 power sensor 주파수 응답 및 정격 토크가 공개된 Liu·Klocke 자료: not found. 제조사 사양을 해당 시험에 대입하지 않았다.
- 독립 호빙 절삭계수의 공구 재료·코팅·마모·냉각·열처리별 보편 범위 및 신뢰구간: not found. 일반 절삭 계수의 최소/최대를 검증 범위라고 주장하지 않았다.
- FETTE 구판의 Hoffmeister 원 논문 및 각도 단위 혼동의 완전한 해소: not found. 전체 경험식 구현 대신 동일 기하의 민감도와 카탈로그 계산 예에 한정했다.
- 모든 실제 설비에 공통인 예측 정확도, 품질·피크 토크 기준 및 줄 수/이송 한계: not found.
- 일부 PDF 화면 조회 실패, Liu 저자 공개본 직접 재열기 실패, Klocke 2018 본문 429. 표·그림 위치는 공개 추출 원문에 근거하고 좌표를 추출하지 않았다. 현장 시험과 모델 실행을 하지 않았으므로 봉인 케이스는 계획이지 검증 완료가 아니다.

## 8. 현장 실무 관점이 우리 사례에서 바꾸는 것 — 최종 권고–근거 매핑

| 변경 ID | 우리 사례에서 바꿀 점 | 근거 URL |
|---|---|---|
| P01 | 기계의 정확도 인수시험과 부품·공구의 품질시험을 독립 상태로 저장 | https://www.iso.org/standard/12939.html ; https://www.iso.org/standard/55295.html ; https://members.agma.org/MyAGMA/MyAGMA/Store/Item_Detail.aspx?Category=STANDARDS&iProductCode=1102_C19 |
| P02 | 실제 CNC 이송/회전 이력을 사용하고 mm/work rev, mm/min, starts, gashes를 구분 | https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf ; https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/ |
| P03 | 줄 수 최대화가 아닌 칩 두께·이송 자국·정밀도 제한 내에서 s×f_a 최적화 | https://intechsystem.ru/wp-content/uploads/2012/09/LMT/Zuboobrabotka-Fette.pdf ; https://www.nidec.com/en/machine-tool/knowledge/column/cutting-tool/cutting-tool-hob-04/ |
| P04 | 일반 Kienzle 수치를 초기 민감도 및 센서 선정으로 한정하고 호빙 계수는 별도 보정 | https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf ; https://www.ingersoll-imc.de/fileadmin/user_upload/user_upload/pdfs/Handbuecher/Handbuch_Schnittwerte_F_B_EN.pdf ; https://www.hainbuch.com/fileadmin/Mediendatenbank/English/Service/Downloads/Installation-manuals/Stationary-clamping-devices/MANOK.pdf |
| P05 | 물리 공구 토크와 드라이브 관측 토크/유효전력을 분리하는 adapter 추가 | https://doi.org/10.1016/j.promfg.2017.11.016 ; https://doi.org/10.1016/j.promfg.2018.11.006 ; https://www.marposs.com/media/18724/d-1/t-file/ARTIS_DB_CTM_V6_2_EN.pdf |
| P06 | 토크 기반 가변 이송을 지원하고 고정 이송과 동일한 1패스 시간식 강제 금지 | https://doi.org/10.1109/AIM.2017.8014267 ; https://doi.org/10.1177/0954406218813393 |
| P07 | 시프트 위치·마모·기계 무부하 토크를 기록하여 불필요한 고장/마모 판정 방지 | https://doi.org/10.1007/s10010-022-00593-z ; https://www.mhi.com/jp/technology/review/sites/g/files/jwhtju2326/files/tr/pdf/e573/e573030.pdf |
| P08 | chip-to-chip 교환시간과 전체 설비 사이클 및 절삭시간을 분리 | https://www-assets.liebherr.com/media/bu-media/lhbu-lvt/broschures/gear-cutting-machines/gear-hobbing-machine-lc-60-130.pdf ; https://www.emag.com/company/news-media/press/single-view/article/gear-hobbing-machine-hlc-150-h-from-emag-koepfer-high-precision-gear-cutting-of-the-e-car-rotor-shaft-in-a-fast-cycle/ |
| P09 | 전력 계측 경계·기계 상태·양품 분모를 고정하고 공구 절삭에너지와 전체 소비전력을 별도 장부로 관리 | https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/72179.html |
| P10 | 정격%와 N·m, 센서 대역폭, 교정·크로스토크를 분리; 미확보 불확도는 not found | https://assets.kistler.com.cn/SAPCommerce_Download_original/012-021e.pdf ; https://doi.org/10.1109/AIM.2017.8014267 ; https://www.iso.org/standard/89276.html |
| P11 | 공개 산업용 시험은 부분 검증으로만 등록하고 별도 봉인 패스에서 오차·단위·허용오차를 사전 결정 | https://doi.org/10.1109/AIM.2017.8014267 ; https://doi.org/10.1016/j.promfg.2017.11.016 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.iso.org/standard/70137.html |
