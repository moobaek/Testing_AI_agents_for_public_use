---
id: M103-webgpt-adjacent
question_id: M103
domain: manufacturing-processes
source: webgpt-adjacent
title: 구동계 탑재의 정렬 오차와 조립 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_POWERTRAIN_FIT 행의 공정 모델·실측 연결 한계
---
# M103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M103 보완 연구 보고서 — 이웃 산업의 접촉 제어, 계측, 공정시간 확률모델과 2021–2026년의 발전

조사일: 2026-11-29 (한국시간). 대상: 배터리·금속가공·코팅·조립·운반을 지원하는 이산시간 제조 시뮬레이터의 정렬 제한형 파워트레인 결합. 관점: 이웃 분야 · 최근 동향. 일반 웹 검색으로 조사했으며 Deep Research는 사용하지 않았다.

## 0. 결론: 접촉 물리를 교체하지 말고 '관측-제어-종료시간' 계층을 보강한다

기존 M103 일반 조사 원문을 GitHub master에서 읽었다. 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M103/webgpt.md (읽은 blob SHA: 9c24eaec1ee48e91d48ff4b317af16768ab2a16a). 기존 보고서는 공차 누적, Whitney의 준정적 접촉, RCC, 스플라인 위상, NIST 2018 원형 핀 실험, 검증 H1–H3를 다룬다. 그 내용을 다시 조사하지 않고 아래 신규 문헌에 집중했다. 핵심은 기존 혼성 접촉 모델에 세 가지를 추가하는 것이다.

1. **기하 편차와 물리적 유연성 외에 '보이는 정도'를 독립 레버로 둔다.** 센서로 무엇을 관측할 수 있고 그 정보로 어떤 탐색을 선택하는지가 결합시간을 좌우한다. 동일 수동 유연 기구에 변형 관측을 추가한 2026년 실험과 자동차 전기 커넥터의 탐색 프로그램 최적화가 대표적인 근거다. https://doi.org/10.3390/machines14101184 ; https://arxiv.org/html/2503.09409v2
2. **공정시간은 물리 접촉 상태와 종료 사건의 결합분포로 모델링한다.** 성공시간만 추출하면 막힘·안전 정지·후퇴·재작업의 점유시간을 잃는다. 의료통계의 경쟁위험 분석을 생산 단계의 종료에 적용하되 공정 인과나 마찰물리의 증거로 혼동하지 않는다. https://doi.org/10.1146/annurev-statistics-040522-094556
3. **정밀 접촉 계산기는 오프라인 검증/학습용, 공장 틱에는 작은 상태와 확률 전이를 사용한다.** Factory(2022), IndustReal(2023), AutoMate(2024)의 실험은 복잡한 CAD 접촉과 정책 전이가 가능해졌음을 보여주지만 실제 파워트레인의 힘과 시간까지 보장하지는 않는다. https://doi.org/10.15607/RSS.2022.XVIII.035 ; https://roboticsproceedings.org/rss19/p039.pdf ; https://arxiv.org/abs/2407.08028

**채택 권고: M103 기존의 기하·접촉 물리 코어 + 관측 가능한 컴플라이언스 + 조건부 준마르코프/경쟁위험 공정시간 어댑터 + 독립 검증 계약.** 복잡한 신경망은 선택 사항이다. 우선 계측 가능한 작은 모형을 사용하고, 물리 잔차가 크거나 미확인 접촉형상이 나타날 때만 대리모형 또는 고충실 계산으로 승격한다. 양산 파워트레인 실측 계수와 현장 검증: not found.

### 0.1 범위, 판정 언어와 가정

- 대상은 엔진-변속기, 모터-감속기처럼 정렬/각위상에 의해 결합 완료시간이 달라지는 양의 간극 결합이라고 가정한다. 실제 제품의 무게·CAD·허용힘·PLC 프로그램은 제공되지 않았다. 음의 간극 압입, 체결, 열수축 끼워맞춤, 윤활 열화 및 결합 후 주행 진동은 다른 모델의 책임이다.
- **확립**은 명시된 가정하의 수학적 정의, 공인 계측지침, 보고된 특정 실험의 관측값을 의미한다. **실무/보고 사례**는 특정 로봇·제품·정책에서 사용한 설계이며 보편적 공장 표준은 아니다. **조건부/제한**은 결과의 타 공정 전이 또는 계수의 일반화를 말한다. **제안**은 이번 보고서가 새로 설계한 축약식·검증 및 구현 결정이다. not found는 조사 범위 내 근거 미발견이지 자료가 세상에 없음을 뜻하지 않는다.
- 원문 HTML, 저자·학회 공개 자료, 제조사 매뉴얼, 데이터 저장소의 설명과 스키마를 우선했다. 일부 출판사 직접 페이지는 403/429/cache miss였으므로 공개 검색 색인에 노출된 본문 또는 초록과 다른 공식 원문을 구분해 사용했다. RSS 2022/2023 PDF는 본문을 열어 확인했지만 페이지 스크린샷은 cache miss였다. PDF 그림에서 읽은 미확인 숫자를 만들지 않았다. 공개 데이터 ZIP/H5는 실제 다운로드 및 행 단위 재집계하지 않았다. 2026년 preprint는 심사 완료로 간주하지 않았다. 이 보고서는 실험의 독립 재현이 아니라 문헌 조사와 검증 설계이다.
- 본문의 수식은 원문 그대로의 공식인지, 물리/수학적 유도인지, 우리 시스템 구현 제안인지 표시한다. 공차/실측 변동/계측 불확도/모델 잔차/성공률의 분모는 서로 다른 양이다.

## 1. 분야별 발전: 무엇이 M103의 질문을 바꾸는가

| 분야 | 신규 자료(저자·연도·학술지/학회) | 관찰된 해결법 | 전용 가능성 및 한계 | 원문 URL |
|---|---|---|---|---|
| 상용 로봇 솔루션 | Lian, Kelch, Holz, Norton, Schaal (2021), IEEE/RSJ IROS | 산업용 기성 센서·힘/운동 제어의 조립 과제 평가 | 정책별 기준선과 오류 복구 평가; 장비 간 상호운용성 문제가 있으므로 성능 상수 전용 금지 | https://doi.org/10.1109/IROS51168.2021.9636586 |
| 전자제품 조립 | 김용건·나민우·송재복 (2022), Journal of Korea Robotics Society 17(4), 455–462 | 힘/토크에 따른 탐색 및 가변 임피던스 | 관측 가능한 접촉과 축별 강성을 분리; 소형 PC 전원 커넥터 계수는 전용 금지 | https://doi.org/10.7746/jkros.2022.17.4.455 |
| 로봇 시뮬레이션 | Narang 외 (2022), RSS XVIII, Factory | 복잡 형상의 고속 접촉 계산 | CAD 기반 대리시험 생성; 시뮬레이터 속도가 실제 정확도를 입증하지 않음 | https://doi.org/10.15607/RSS.2022.XVIII.035 |
| 제조 벤치마크 | Kimble, Albrecht, Zimmerman, Falco (2022), Frontiers in Robotics and AI 9:999348 | 강체와 변형물의 공통 시험 보드·시간/작업 평가 | 작업 정의와 난이도 축의 재사용; 실제 구동계 부품은 별도 시험 | https://doi.org/10.3389/frobt.2022.999348 |
| 로봇 제어와 시뮬레이션 전이 | Tang, Lin, Akinola, Handa, Sukhatme, Ramos, Fox, Narang (2023), RSS XIX, IndustReal | 관통 오차에 민감한 정책학습 및 실제 전이 | 접촉 관통 오류, 초기화 및 정책 검증을 분리 | https://roboticsproceedings.org/rss19/p039.pdf |
| 항공기 복합재 조립 | Yang, Li, Zhai, Wang, Xue, Yang (2024), Chinese Journal of Aeronautics 37(10), 471–482 | 다접촉 힘 분포의 GP 대리모형 | 국부 하중 추정·불확도; 유연 복합재의 강성은 강체 금속 결합과 다름 | https://doi.org/10.1016/j.cja.2024.03.022 |
| 다품종 조립 | Tang, Akinola, Xu, Wen, Handa, Van Wyk, Fox, Sukhatme, Ramos, Narang (2024), RSS XX, AutoMate | 100개 형상 데이터셋과 전문/공통 정책 | 형상별 계수와 공통 로직 분리; 공통 정책이 미지 형상에 대한 보편 성능은 아님 | https://arxiv.org/abs/2407.08028 |
| 의료통계 | Geskus (2024), Annual Review of Statistics and Its Application 11:227–254 | 경쟁 종료 사건의 누적발생률과 위험함수 | 안착/불량/안전정지와 검열을 구분한 시간분포 | https://doi.org/10.1146/annurev-statistics-040522-094556 |
| 자동차 배선 조립 | Kienle, Alt, Schneider, Pertlwieser, Jäkel, Rayyes (2025 공개 preprint v2) | 로봇 프로그램의 힘·시간·성공 예측 및 파라미터 최적화 | 탐색 횟수·정책 효과를 실측 검증, 예측 점수와 실제 성과 분리 | https://arxiv.org/html/2503.09409v2 |
| 로봇 멀티모달 공개 데이터 | Sliwowski, Jadav, Stanovcic, Orbik, Heidersberger, Lee (2025), RSS | REASSEMBLE, 조립/분해의 시간·힘·자세·실패 기록 | 접촉 구간 검증용 실제 H5; 폐루프 명령과 독립 치구계측이 모두 있는 것은 아님 | https://arxiv.org/html/2502.05086 ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 |
| 통계/ML | Gibbs, Cherian, Candès (2025), JRSS Series B 87(4), 1100–1126 | 그룹별·공변량 변화별 예측구간 | 공차 경계/치구별 오류 보정; 임의의 새 물리조건에 대한 보장 아님 | https://doi.org/10.1093/jrsssb/qkaf008 |
| 자동차 전기 커넥터 | Kernbach, Bargmann, Kraus, Huber (2026-02, arXiv preprint) | 실제 시연의 시각·힘 기반 행동 모방 | 제어 정책 계층과 성공 정의의 분리 | https://arxiv.org/html/2602.22100 |
| 수동 유연 기구·정밀 제어 | Dianjin Zhang, Houde Liu, Mingda Zhang, Michael Yu Wang (2026-10-12), Machines 14(10), 1184 | 물리적 유연성 및 변형 관측을 분리한 비교 | 기구 강성·응답시간·관측 레버와 실험 설계 전용 | https://doi.org/10.3390/machines14101184 |
| 대형 구조물 비동축 이중 홀 | Su, Q. Zhao, Wang, S. Zhao, Wen, Zheng (2026), Journal of Manufacturing Systems 89, 640–658 | 여러 로봇, 힘제어와 계측의 단계별 위치결정 핀 삽입 | 복수 위치결정 조건의 시간·힘 자료; 12월호로 표기되나 11월 29일 공개 검색 색인에서 확인, 본문 직접 열기 실패 | https://doi.org/10.1016/j.jmsy.2026.09.024 ; https://www.sciencedirect.com/science/article/pii/S0278612526002633 |

이 표의 발표 연도와 실험은 논문 출처 기준이다. 방법을 한데 섞는 것이 목적이 아니라 각 분야가 **다른 결핍**을 해결하도록 설계하는 것이 목적이다.

## 2. (a) 공정 경계와 계측 — 로봇 조립과 정밀계측 분야로부터

### 2.1 기존 물리 경계에 관측/명령/판정 경계를 추가한다

기존 보고서의 READY–SEARCH–INSERT–VERIFY–RETRY 상태를 유지한다. Kienle 등의 커넥터 프로그램은 탐색 후보 하나가 접근–접촉–이탈 동작을 수행하는 구조다(그림 4, §III–IV). REASSEMBLE은 상위 작업과 하위 기술의 구간을 별도 기록한다. 이 방식의 전용을 권한다. https://arxiv.org/html/2503.09409v2 ; https://arxiv.org/html/2502.05086

| 추가 계측(본 보고서 제안) | 방법 및 단위 | 실험에서 분리해야 하는 것 | 근거 |
|---|---|---|---|
| 치구 설치 공차와 실제 재장착 오차 | 독립 데이텀 기준의 CMM/레이저 추적 측정, 평행이동 mm, 회전 rad; 탈착·클램프·하중 변화마다 다시 측정 | 도면 허용 공차는 실제 편차 분포가 아님 | https://www.iso.org/standard/87855.html ; https://doi.org/10.1016/j.cja.2024.03.022 |
| 실제 간극 | 동일 조립쌍의 내경/외경, 다핀 위치와 맞물림 위상; mm, rad | 조립 전의 형상 오차와 접촉 후 변형 | https://www.iso.org/standard/45975.html ; https://doi.org/10.1016/j.jmsy.2026.09.024 |
| 반복 정밀도 | 동일 하중/속도/접근방향의 여러 반복 자세에서 평균과 공분산 측정 | 로봇 TCP 반복과 치구 반복, 파지 이동, 좌표 바이어스 | https://www.iso.org/standard/22244.html ; https://arxiv.org/html/2503.09409v2 |
| 관측 편차 | 카메라 자세 추정 및 보정 후 잔차, 접촉 위치 추정, 변형 관측, 관측 누락/지연 | 실측 상대 자세와 제어기가 알고 있는 자세는 다름 | https://doi.org/10.3390/machines14101184 ; https://arxiv.org/html/2602.22100 |
| 명령 이력 | 위치/속도/힘/회전 설정, 탐색 후보와 가압-이탈, 제어 모드, 타임스탬프 | 실제 움직임과 입력 명령을 분리 | https://arxiv.org/html/2503.09409v2 |
| 물리 변화 | 실제 결합 깊이 mm, 잔류 틈새 mm, 각위상 rad, 힘 N, 토크 Nm, 독립 안착 검증 | 탐색 성공과 완제품 기능 합격은 별개 | https://arxiv.org/html/2602.22100 ; https://roboticsproceedings.org/rss19/p039.pdf |
| 지지기구 하중과 변위 | 수동 컴플라이언스의 6축 변형/힘·제하 및 방향별 가용 이동, 중력에 따른 초기 변형 | 낮은 접촉력과 충분한 가용 변위가 동일한 것은 아님 | https://doi.org/10.3390/machines14101184 |
| 유틸리티 | 동기 전력 W, 전류 A, 구동 압력 Pa/유량 m³/s, 축력 N, 축속도 m/s | 전기 입력과 유효 기계 출력 사이의 손실·제어 상태 | https://arxiv.org/html/2503.09409v2 (힘·동작의 동기 기록 사례; 유틸리티 동시자료는 not found) |

반복 실험은 동일 부품을 재장착한 측정과 서로 다른 부품 로트를 섞은 측정을 분리한다. 권고 계층모형은 아래와 같다(본 보고서 제안).

$$
q_{ilrk}=q_{\rm nom}+J_p b_i+J_l b_l+J_f b_r+b_{\rm TCP}+\epsilon_{ilrk},
\quad y_{ilrk}=Hq_{ilrk}+\nu_{ilrk}.
$$

$q$는 실제 상대 결합 자세(병진 mm, 각 rad), $i$ 부품, $l$ 로트, $r$ 치구 장착/측정 세션, $k$ 반복; $b_i,b_l,b_r$는 각각의 고정/계층 편차, $J$는 단위가 맞는 기하 감도, $b_{\rm TCP}$는 좌표 교정 바이어스, $\epsilon$은 반복 동작 변동, $H$는 관측 연산자, $\nu$는 계측 잡음이다. 동일 부품의 재시도에서 $b_i$를 다시 뽑지 않는다. 원형 핀의 간극은 기존처럼 $c=(D_h-d_p)/2$ mm로 구하지만, 다핀은 각 핀과 실제 기준면에 대한 상대 변환을 구한다. 이 식은 계측 설계를 위한 구조이며 해당 논문들이 직접 이 회귀모형을 검증한 것은 아니다. 근거: https://doi.org/10.1016/j.cja.2024.03.022 ; https://www.iso.org/standard/22244.html ; https://doi.org/10.3390/machines14101184 ; https://doi.org/10.59161/JCGM101-2008

### 2.2 최근 계측 지침: 작은 간극 경계에서 분포 자체를 전달

JCGM GUM-1:2023(측정불확도 안내), JCGM 100:2008/Amd.1:2026(비선형 측정모형), JCGM GUM-5:2026(예시)이 BIPM 공식 목록에 게시돼 있다. 기존 선형 공분산 전파를 폐기하라는 뜻은 아니다. 다핀 제약의 min, 절댓값, 판정 임계값은 비선형이므로 본 보고서는 보완 수단으로 JCGM 101:2008의 Monte Carlo 분포전파를 권한다. 2026년 개정의 세부 전문 비교는 not found(공식 목록에서 제목·DOI 확인). https://www.bipm.org/en/committees/jc/jcgm/publications ; https://doi.org/10.59161/PPDI3267 ; https://doi.org/10.59161/JCGMGUM-1-2023 ; https://doi.org/10.59161/YNLY8209 ; https://doi.org/10.59161/JCGM101-2008

예를 들어 각 핀의 잔류 유효 간극 함수 $g_j(q,\xi)$ mm를 계산하고

$$
G=\min_j g_j,\qquad
\widehat P_{\rm free}=\frac{1}{M}\sum_{m=1}^M \mathbf1\{G(q^{(m)},\xi^{(m)})\ge0\}.
$$

$M$은 제조 편차를 표본화한 횟수(무차원), $G$는 그 자세에서의 최소 기하 여유(mm), $P_{\rm free}$는 해당 자세/구성의 무접촉 통과 가능성이다. 힘으로 보정한 최종 성공확률과 다르다. 실측값의 불확도와 제조변동을 별도 표본화하고, 각 샘플에 어떤 분포를 가정했는지 저장한다. 큰 각도에는 회전행렬을 쓰며 선형 $J$를 그대로 쓰지 않는다. 근거/유도: 위 JCGM 101 및 기존 보고서의 기하 누적 구조. 양산 파워트레인 다핀·스플라인의 동시 실측 분포는 not found.

## 3. (b) 제어공학/기계학습: 컴플라이언스와 정보를 분리한 축약 지배식

### 3.1 세 개의 상태를 구별한다

기존 M103의 준정적 접촉 평형에, 실제 자세 $q$와 추정 자세 $\hat q$의 차이, 제어기의 가상 위치 수정 $x_c$를 추가한다. 김용건 외(2022)의 임피던스 제어와 Zhang 외(2026)의 관측 수동 컴플라이언스 비교에서 가져온 원리다. 아래는 SI 단위로 표현한 본 보고서의 단일 방향 admittance(힘에 따른 위치 보정) 축약식이다.

$$
M_v\ddot x_c+B_v\dot x_c+K_v x_c=F_{\rm ref}-F_{\rm meas},\qquad
x_{\rm cmd}=x_{\rm plan}+x_c.
$$

$M_v$ kg는 가상 질량, $B_v$ N·s/m는 가상 감쇠, $K_v$ N/m는 가상 강성, $x_c,x_{\rm cmd},x_{\rm plan}$ m, $F_{\rm ref},F_{\rm meas}$ N. 축의 양의 방향은 삽입 방향으로 두고, 힘 부호를 동일하게 맞춘다. 회전축은 kg·m², N·m·s/rad, N·m/rad, rad 및 N·m을 사용한다. 물리 기구의 강성 $K_{\rm mech}$와 제어기가 만든 가상 강성 $K_v$는 서로 다른 파라미터다. 물리 접촉/관성·제어 루프를 구분하지 않은 채 합산하는 것을 금지한다. 근거: https://doi.org/10.7746/jkros.2022.17.4.455 ; https://doi.org/10.3390/machines14101184 ; https://arxiv.org/html/2602.22100

느린 단일 선형 접촉, 관성·감쇠가 무시될 수 있고 직렬 하중 전달이 성립할 때만:

$$
K_{\rm eq}^{-1}=K_{\rm fixture}^{-1}+K_{\rm wrist}^{-1}+K_{\rm part}^{-1},
\quad
F_n\simeq K_{\rm eq}[-g(q)]_+.
$$

$K$ N/m, $g$ m (양수면 간격), $F_n$ N. 실제로 고정면에 접근한 로봇 전체에서 측정한 등가 접촉 기울기는 이처럼 여러 원인의 결합 결과이며, 부품 재료의 탄성계수나 접촉점 하나의 국부강성이라고 할 수 없다. 분포접촉·슬립·큰 변형에서는 단일 직렬식이 유효하지 않다. 접촉 고충실 모형은 비관통 제약과 마찰을 계산하고, 축약기는 해석 가능한 영역만 이용한다. 근거: https://doi.org/10.3390/machines14101184 ; https://doi.org/10.15607/RSS.2022.XVIII.035

### 3.2 센서의 정보와 탐색: 상태 공간의 추정 문제

힘 하나로 여러 접촉 위치를 구별할 수 없는 경우가 있다. Zhang 외의 연구는 수동 기구의 변형을 6차원 관측으로 추가하여 이 문제의 한 측면을 시험했다. 김용건 외는 접촉 토크의 부호를 탐색 방향 결정에 이용했다. Kienle 외는 저수준 probe의 응답과 탐색 전체의 종료를 다른 학습 수준으로 분리했다. https://doi.org/10.3390/machines14101184 ; https://doi.org/10.7746/jkros.2022.17.4.455 ; https://arxiv.org/html/2503.09409v2

본 보고서 제안: 실제 접촉 모드 $s_k$를 자유, 가이드접촉, 다점접촉, 안착 가능, jam 의심 등으로 정의한다. 입력 $u_k$는 탐색/회전/힘 명령, 관측 $y_k$는 힘·토크·자세·유연기구 변형. 실제 셀과 가상 셀에서 동일한 추정기를 사용한다면 다음 베이지안 필터의 작은 형태를 쓸 수 있다.

$$
b_{k+1}(s')=\frac{p(y_{k+1}\mid s',u_k)\sum_s P(s'\mid s,u_k)b_k(s)}
{\sum_r p(y_{k+1}\mid r,u_k)\sum_s P(r\mid s,u_k)b_k(s)}.
$$

$b_k$는 접촉 모드 확률, $P$는 무차원 전이확률, $p(y|s)$는 관측 조건부 밀도/질량함수이다. 연속 관측의 밀도 단위는 각 센서 단위의 역수의 곱이고 정규화 시 소거된다. 이 식은 위 논문들의 구현이라고 주장하지 않고 센서 불확실성을 시뮬레이터에 전달하는 소형 상태 추정식으로 제안한다. 후보 모드의 수가 늘거나 관측이 모호할 때는 단일 MAP 모드를 강제하지 않고 안전정지/추가 관측으로 분기한다.

탐색 후보 $j$의 비용은 다음과 같이 정의할 수 있다.

$$
t_j=\frac{L_j}{v_j}+t_{{\rm probe},j}+t_{{\rm settle},j}+t_{{\rm retract},j},
\quad T_{\rm search}=\sum_{j=1}^{N_{\rm probe}}t_j .
$$

$L$ m, $v$ m/s, 각 $t$ s, $N_{\rm probe}$는 실제 수행한 후보 수. $L/v$는 등속 구간에서만 성립하고 실제 가속/감속은 명령 이력 적분으로 대체한다. 연속 스파이럴인 경우 후보 대신 경로 진행 이벤트로 바꾼다. 센서가 추가됐다고 가상으로 탐색시간에 일정 비율을 곱하지 말고 경로/후퇴/판정시간을 바꾼다. Kienle 외 §III–V의 실측 탐색 횟수와 시간의 대응이 근거이며, 식 자체는 우리 공정 어댑터 제안이다. https://arxiv.org/html/2503.09409v2

### 3.3 항공기 조립과 다접촉: 총 힘과 국부 힘의 구별

Yang 외(2024)는 항공기 복합재 프레임을 조립할 때 전체 로봇 출력과 여러 접촉 위치의 법선력을 연결하는 GP 대리모형을 실험했다. 실험 구성에는 KUKA KR210, ATI Omega160, Leica AT960 및 접촉면의 FlexiForce A201 센서가 포함된다. 해당 논문은 여러 접촉면의 힘 분포 문제를 다룬다. 원문은 출판사 검색 색인 본문과 SciOpen 저자/초록을 확인했다. https://doi.org/10.1016/j.cja.2024.03.022 ; https://www.sciopen.com/article/10.1016/j.cja.2024.03.022

M103에 옮길 것은 하중 분배/관측 방식이다. 강체 근사에서 국부 하중 $\mathbf f_j$ N와 위치 $\mathbf r_j$ m를 사용하면

$$
\mathbf F_{\rm total}=\sum_j\mathbf f_j,\qquad
\mathbf M_{\rm total}=\sum_j\mathbf r_j\times\mathbf f_j .
$$

$\mathbf M$ N·m. 이는 정해진 기준점에 대한 힘/모멘트의 합이다. 전체 6축 센서만으로 임의 개수 접촉점의 모든 힘을 유일하게 복원할 수 있는 것은 아니다. 추가 형상 구속, 변형센서 또는 독립 하중계가 필요하다. 본 보고서는 물리 잔차의 GP를 다음처럼 정의한다.

$$
F_j^{\rm meas}=F_j^{\rm phys}(x)+r_j(x)+\epsilon_j,\qquad r_j\sim GP(0,k_\theta).
$$

여기서 $r_j$는 위 위치벡터와 다른 의미의 스칼라 잔차(N; 구현 명칭 residual_force), $x$는 상대 자세·위상·클램프/속도 등 정규화된 입력, $k_\theta$는 N² 단위 커널 공분산, $\epsilon_j$는 계측오차(N). 양의 법선력·전체 힘 평형·하중한계를 위반하는 잔차는 제약하거나 지원영역 밖으로 표시한다. 이 물리+잔차 구성은 본 보고서 제안이며 Yang 등의 원 모델과 동일하다고 보지 않는다. GP 평균과 분산의 현장 검증 및 파워트레인 실제 마찰계수: not found.

### 3.4 고충실 접촉 연구(2022–2024): 계산 비용을 어떻게 줄였는가

Factory의 핵심은 복잡한 형상의 접촉 계산을 가속하는 방법과 학습 도구다. IndustReal은 물리적으로 허용되지 않는 관통을 정책학습에서 배제/낮게 가중하고 형상 거리 기반 보상, 초기상태 학습 범위, 행동 적분을 개선했다. AutoMate는 다양한 형상에 전문 정책과 공통 정책을 비교했다. https://doi.org/10.15607/RSS.2022.XVIII.035 ; https://roboticsproceedings.org/rss19/p039.pdf ; https://arxiv.org/abs/2407.08028

다음의 간단한 물리 일관성 검사(본 보고서 제안)는 그 발전과 양립한다. CAD의 signed distance를 $d_j(q)$ m(양수 바깥)로 정하고

$$
d_{\rm pen}^{\max}=\max_{j,k}[-d_j(q_k)]_+,\qquad
\varepsilon_{\rm geom}=d_{\rm pen}^{\max}/c_{\rm ref}.
$$

$c_{\rm ref}>0$ m는 해당 결합부의 실제 양의 대표 간극이고, 두 번째 식은 무차원. 물리적인 탄성변형과 수치 관통을 구별한다. 관통 허용량은 메쉬/계측 불확도, 실제 간극과 하중-변위 시험으로 정할 것이며 IndustReal의 학습 시 사용한 임계값을 OEM 공차 허용량으로 복사하지 않는다. 작은 간극에서 수치 오류가 상대적으로 커지면 결과를 승격한다. Factory의 1000개 동시 nut–bolt 계산은 연구 플랫폼의 계산 성능이지 우리 엔진 또는 현장 설비 처리량이 아니다. AutoMate의 100개 조립 형상은 데이터셋 범위이지 임의 CAD에 대해 검증된 모델 수가 아니다.

### 3.5 유틸리티와 부품 변화의 연결

유틸리티를 제어기 입력/가용 한계에 연결하고, 관측 힘과 안착 검증을 물리 출력으로 둔다. 아래는 에너지·역학 관계를 이용한 별도 식별 대상(본 보고서 제안).

$$
P_{\rm mech}=\mathbf F^T\mathbf v+\mathbf M^T\boldsymbol\omega,\quad
W_{\rm mech}=\int P_{\rm mech}\,dt,\quad E_{\rm el}=\int P_{\rm meter}(t)\,dt .
$$

$\mathbf F$ N, $\mathbf v$ m/s, $\mathbf M$ N·m, $\boldsymbol\omega$ rad/s, $P$ W, $W,E$ J. 부호는 구동기가 하는 일을 양으로 기록하고 회생·대기 소비는 별도. 이상적 정압 액추에이터의 힘/유량 관계는 $F_{\rm avail}\simeq A(p_1-p_2)-F_{\rm loss}$, $Q\simeq A v$ ($A$ m², $p$ Pa, $Q$ m³/s, $F$ N, $v$ m/s)로 둘 수 있지만 마찰·누설·압축성·밸브 제한을 독립 교정해야 한다. 전동 구동이라면 실제 토크-전류-속도/효율 지도가 필요하다. 힘/운동의 실제 계측을 보여주는 근거: https://arxiv.org/html/2503.09409v2 ; https://doi.org/10.3390/machines14101184 . 이들 자료는 파워트레인 공압/전력-실제 축력의 독립 전달계수 근거가 아니다. 양산 압력·유량·전력과 결합 깊이/힘/시간의 동기 원자료: not found. 유틸리티를 평균 전력에 임의 보정계수를 곱해 물리시간으로 환산하지 않는다.

## 4. (c) 독립 계수와 수치 작동영역 — 이웃 분야의 실제 측정치

### 4.1 2026년 수동 컴플라이언스 실험: 강성이 낮다고 모든 시간이 줄지는 않는다

Zhang 외 (2026), Machines 14(10), 1184. 동일 위치 명령으로 고정면에 접근·전진·유지한 controlled probe 시험. 원문 §2.3, §2.5, §3.1, Table 1, Figure 5. 아래 값은 시험장치 전체의 응답을 요약한 논문 발표값이다. https://www.mdpi.com/2075-1702/14/10/1184 ; https://doi.org/10.3390/machines14101184

| 관측 지표 | 강체 손목 | 수동 유연 손목 | 단위 및 해석 |
|---|---:|---:|---|
| 등가 접촉 기울기 | 12.1667 | 1.2589 | N/mm, 해당 하중-변위 응답의 기울기 |
| 최대 하중 상승률 | 226.54 | 155.06 | N/s |
| 힘 10–90% 상승시간 | 0.130 | 1.269 | s |
| 정착시간 | 0.160 | 1.392 | s |
| 상승구간 변위 | 1.60 | 13.97 | mm |

제어 구성의 보고 설정은 가상 질량 2 kg, 감쇠 15 N·s/m, 가상강성 30 N/m, 최대 보정속도 15 mm/s, 힘 안전한계 24 N, 토크 6 N·m이다(§2.3). 이는 물리 손목의 실측 강성과 다른 종류의 값이다. 등가 강성 1.2589–12.1667 N/mm는 두 시험구성의 측정점이 만드는 **예시 범위**이고 파워트레인 권장 구간/모집단 분포가 아니다.

중요한 제한: 방향·중량에 따른 중력 보상과 가용 변형 여유가 미해결로 보고됐다(§4). 시험의 초기 위치/각도 변동은 각각 ±10 mm/±10°이며 여러 소형 삽입 작업의 시도 제한은 30 s, 나사 결합은 100 s였다(§2.5). 범위를 넘는 경우, 중력으로 유연 기구가 이미 한계까지 변형된 경우, 큰 충돌 또는 소성변형이 있는 경우에 동일 계수 외삽 금지. 이 시험의 개별 센서 교정성적서 및 강성 추정 확대불확도: not found. CAD·변형경계 자료와 모델 코드: https://github.com/DuoInRobot/Stewart_WorkSpace_Measurement/ ; 보충자료 https://www.mdpi.com/article/10.3390/machines14101184/s1 .

### 4.2 조건별 수치 지도: 값의 단위와 증거의 종류를 고정

| 근거 및 조건 | 정량값 | 종류 | 이식/한계 |
|---|---|---|---|
| 김용건 외(2022), UR5/ATI Gamma, PC 전원 커넥터 §4 | x,y 오프셋 ±4 mm, x,y 각도 ±6°, z 각도 ±15°에서 무작위; 각 축 접촉력 50 N 초과 실패 | 시험 입력 범위·정지 설정 | 설정값은 안전 보장 아님; 전체 각도 범위에서 실패 발생 |
| 동 연구 Fig.12 | 모든 관측 실패가 x,y 각 ±3.5° 및 z 각 ±7°로 기술한 제한영역 밖에서 발생 | 조건부 성공 영역의 관찰, 제한영역 표본수 명시 확인 못함 | 보편 허용각 아님; 회전 오차 범위별 검증 필수 |
| Kienle 외(2025) §IV | 센터 콘솔 위치 변동 ±2 mm(B는 ±1.5 mm), 접근 명령 ±2 mm, 후보 탐색 2 mm 범위 | 샘플 생성/프로그램 설정 | 부품 실제 치수 공차와 구별; 개조 파지 돌기 조건 |
| Zhang 외(2026) Table 1 | 1.2589/12.1667 N/mm 및 0.130/1.269 s | 독립 고정면 응답 실측 | 실제 강성행렬·스플라인 마찰의 대체값 아님 |
| Yang 외(2024) §5 | 복합재 동체 시험 패널 길이 3100 mm, 높이 2041 mm, 곡률반경 2960 mm | 시험체 조건 | 다면 힘 추정 구조만 전용 |
| Su 외(2026), 논문 초록/공개 본문 색인 | 22 μm 간극 조건 대형 arm-joint의 비동축 이중 홀 | 해당 결합 간극 보고값 | 반경/직경 기준의 상세 정의는 원문 전문 미확인; 임의로 반경 간극으로 바꾸지 않음 |
| Kernbach 외(2026) preprint Table IV | 네 커넥터별 병진 허용 실험 범위 지표 10,10,8,4 mm | 데이터 생성/평가 범위 | 내경-외경 간극과 다름 |

행별 원문: https://jkros.org/_PR/view/?aidx=34732&bidx=3119 ; https://arxiv.org/html/2503.09409v2 ; https://doi.org/10.3390/machines14101184 ; https://doi.org/10.1016/j.cja.2024.03.022 ; https://doi.org/10.1016/j.jmsy.2026.09.024 ; https://arxiv.org/html/2602.22100 .

**not found:** 최근 이웃 산업 문헌에서 확인한 값 중 양산 엔진-변속기용 실제 지지 6×6 강성·감쇠·교차결합, 마찰계수의 윤활/온도/표면압력별 독립 실측 구간, 스플라인 허용 각위상, 토크/축력과 유틸리티 전달효율을 그대로 전용할 자료는 없었다. 무차원 마찰계수 $\mu_s,\mu_k$는 동일 소재/표면/윤활과 하중에서 정지 직전 $F_t/F_n$ 및 일정 미끄럼 구간 $F_t/F_n$으로 별도 추정하도록 권고한다. $F_t,F_n$은 N, $\mu$ 무차원이며, 센서 영점/접촉 기하/다중 하중 전달을 제거한 조건에서만 이 식별이 의미가 있다. 기존 M103의 독립 마찰 시험 절차를 보존한다. 최근 friction-aware peg-in-hole 연구의 공개 초록도 마찰이 힘/토크 기반 자세 추정에 중요하다는 점을 강조하나 공개 독립 계수 표는 확인하지 못했다. https://www.sciencedirect.com/science/article/pii/S0263224125021402 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M103/webgpt.md

### 4.3 작동영역을 수학적으로 기록하는 제안

단일 원형·작은 각·느린 삽입에 한정해 $\Pi_e=\|e_\perp\|/c$, $\Pi_\theta=L|\theta|/c$, $\Pi_v=v\tau_c/c$, $\Pi_F=F_{\rm peak}/F_{\rm limit}$, $\Pi_g=\|\delta_{\rm gravity}\|/\delta_{\rm travel}$를 기록한다. $e_\perp,c,L$ m, $\theta$ rad, $v$ m/s, $\tau_c$ s(관측/제어 지연 또는 독립 시험에서 정의한 응답시간), $F$ N, $\delta$ m. 각각 무차원이며 $\Pi_\theta$는 작은 각의 횡방향 편차 근사다. 실제 다접촉은 각 접촉부별 유효 간극과 각위상으로 나눈다. 이 지표들은 문헌이 정한 보편 상사법칙이 아닌 공정별 검증 영역을 표현하기 위한 후보이다. 보편 임계값은 not found. 지원 영역은 실제 시험으로 정의하고, 제어 지연·부품 변형·마찰상태가 관측 범위를 벗어나면 검증되지 않음으로 출력한다. 근거: https://doi.org/10.3390/machines14101184 ; https://doi.org/10.15607/RSS.2022.XVIII.035 ; https://doi.org/10.1016/j.jmsy.2026.09.024

## 5. (d) 공개 실측 힘, 성공률, 시간 및 데이터 위치

### 5.1 한국 전원 커넥터 사례 — 단순 정책이 아니라 접촉 상태에 따른 정책의 효과

김용건·나민우·송재복(2022) 원문 §4, Fig.10–12 및 Table 1–2. UR5, ATI Gamma, PC용 전원 커넥터. 전체 평가 200회 중 27회 실패로 전체 관측 성공률은 173/200=86.5%(본문 숫자로 산술 유도). 논문 초록의 100%는 지정 오차 범위 이내의 결과이다. 해당 제한 영역의 정확한 분모는 not found. Fig.11은 실제 힘/토크 및 조절된 강성 시간 이력, Fig.12는 성공/실패 위치. 회전오차가 없는 ±4 mm 비교의 8개 시작점에서 1회씩 시험하였다. blind search 평균 5.77 s(7개 성공 사례, 1개 실패 제외), 제안 탐색 평균 1.07 s(8개 성공). 평균 탐색시간 감소는 성공 조건부 값의 비교이며 전체 점유시간/실패비용은 추가 측정해야 한다. 초록에 제안 조립시간 약 2.3 s가 보고됐지만 모든 시작조건의 보편 평균으로 전용하지 않는다. 원시 행별 CSV 및 Fig.11을 수치화한 힘 배열: not found. https://doi.org/10.7746/jkros.2022.17.4.455 ; https://jkros.org/_PR/view/?aidx=34732&bidx=3119

계측 불확도: Gamma의 실제 시험 교정 설정과 인증서가 not found. 제조사 현행 예시 페이지에는 교정별 측정범위·분해능 및 축별 full-scale 정확도 범위 0.75–1.25%가 제시된다. 이는 해당 2022년 장비의 개별 확대불확도가 아니며 50 N 설정값을 센서 정확도로 오해하지 않는다. https://ati.novanta.com/product/gamma-force-torque-sensor/

### 5.2 자동차 센터 콘솔 배선 커넥터 — 모델의 예측과 정책의 실제 성능을 구분

Kienle 외 (2025) preprint v2, Table I–IV 및 Fig.6. 센터 콘솔의 5종 커넥터, 실제 위치 변동과 탐색 프로그램을 무작위 변화시킨 자료. 표 I은 측정 말단 z힘의 평균·표준편차, 표 II는 모델 힘·자세·궤적 길이 예측 MAE, 표 III은 동일 분포에서 훈련에 미사용한 100개 환경의 최적화 시험 결과를 제시한다. https://arxiv.org/html/2503.09409v2

| 커넥터 | 표 I z힘 평균(SD), N | 표 II 힘 MAE, N | 표 III 시간 전→후, s | probe 평균 전→후, 회 | 성공률 전→후, % |
|---|---:|---:|---:|---:|---:|
| A | 0.9 (0.8) | 0.98 | 17→11 | 10.2→4.9 | 75→94 |
| B | 1.3 (1.4) | 1.63 | 18→11 | 13.8→5.7 | 49→88 |
| C | 1.2 (1.1) | 1.09 | 17→10 | 11.7→3.0 | 50→95 |
| D | 1.0 (0.6) | 0.92 | 13→9 | 6.8→3.2 | 93→98 |
| E | 1.1 (1.1) | 1.03 | 15→10 | 9.7→4.5 | 72→90 |

원문 Table I–III: https://arxiv.org/html/2503.09409v2 . 시간은 논문의 보고 CT이고 공장 전체 스테이션 점유시간이라고 확장하지 않는다. z힘은 말단 방향 힘의 자료 집계이며 최고 삽입력이나 국부 접촉력과 다르다. 힘 MAE는 모델 오차이며 센서 교정불확도가 아니다. Table II의 F1 범위는 94.2–99.4%로, 본문 서술과 달리 모든 형상에서 99% 초과로 해석할 수 없다.

표 IV는 더 직접적인 교훈을 준다. 200개 학습 표본에서는 F1=98.4%인데 정책 적용 후 성공률 93→80%, CT 12.6→13.4 s로 악화됐다. 2000개 표본에서는 F1=96.2%로 낮지만 성공률 93→98%, CT 12.6→8.6 s로 개선됐다. 우리 엔진은 모델 F1/MAE를 정책 채택 판정의 대리 지표 하나로 쓰지 않는다. 비용/시간/실제 안착을 별도로 검증해야 한다. 탐색 프로그램 기반 모델은 레버 변화에 유용하지만 그 결과는 동일 분포 내 시험이며, 다른 제품/치구/마찰에 대한 전이를 입증하지 않는다. Figure 6(커넥터 E)의 측정/예측 위치·힘 궤적이 공개 그림이다. 센서 자체의 교정 불확도, 원시 훈련 파일 다운로드 경로, 실제 파워트레인 동기 이력: not found. 원문: https://arxiv.org/html/2503.09409v2

### 5.3 항공기와 대형 부품 — 단일 핀을 넘어서는 증거

Yang 외(2024), Table 2의 테스트 집계: 불확도 고려 GP 최대 절대 힘 오차 2.79 N, 평균 상대오차 5.58%; 비교 일반 GP 3.33 N, 7.04%; 선형회귀 4.23 N, 9.93%. 이는 동일 항공기 프레임의 국부 법선력 대리예측이며 파워트레인 힘 오차가 아니다. 상대오차 평균의 상세 분모 및 영값 처리, 원시 접촉면 힘 배열과 개별 교정성적서는 이번 공개 범위에서 not found. https://doi.org/10.1016/j.cja.2024.03.022

Su 외(2026), Journal of Manufacturing Systems 89, 640–658, 온라인 공개 검색 색인의 초록은 비동축 이중 홀 위치결정 삽입에서 22 μm 간극, 대표 사례 70.2 s, 최대 접촉력 8.96 N, 반복 성공률 87.5%, 성공 사례 평균시간 76.34±13.74 s 및 평균 최대 접촉력 7.99±1.49 N을 보고한다. Fig.24는 6 m 복합재 arm-joint 적용 장면으로 색인에서 확인했다. ±의 통계적 정의(표준편차/신뢰구간), 정확한 반복 횟수, 센서 개별 불확도, 원시 표/힘 시계열 위치는 전문 직접 열기 실패로 not found. 2026-12호 배정(조사일보다 뒤)이며 조사 시점의 공개 초록으로만 사용한다. 단일 핀보다 더 가까운 대형 다위치 결정 사례이나 파워트레인 실측값은 아니다. https://doi.org/10.1016/j.jmsy.2026.09.024 ; https://www.sciencedirect.com/science/article/pii/S0278612526002633

### 5.4 실제 로봇의 부분 결합/최종 안착 구분과 최근 정책 연구

IndustReal(Tang 외, RSS 2023) Table III: 실제 Insert의 완전 성공 100/120, 부분 이상 engagement 110/120; 별도 Pick-Place-Insert 실험의 성공 107/120, engagement 113/120. 각 형상별 10회 시도(표의 해당 작업군). 예를 들어 NEMA 3-prong의 Insert는 완전 성공 7/10인데 engagement는 10/10이다. 서로 다른 실험에서 얻은 PPI와 Insert 결과를 동일 사건의 조건부확률로 나누지 않는다. 실제 힘·계측 불확도 공개 원표 not found. 이 자료의 강점은 성공 정의와 분모 구분이며, 저자 제공 CAD·배치 환경·실험 코드는 https://research.nvidia.com/publication/2023-05_industreal-transferring-contact-rich-assembly-tasks-simulation-reality 에 연결된다. 논문: https://roboticsproceedings.org/rss19/p039.pdf

Kernbach 외(2026 preprint), §III 및 Table II, IV: 전기 연결과 래치 잠금을 명시적으로 검증하지 않고 완전 기능 연결 이전의 거리 임계값에서 삽입 성공을 판정했다. 본문에서 다섯 형상 평균 92.8%를 보고한다. Table IV의 네 형상(추가 평가) 성공 사례 시간은 사람 6.40/9.45/7.30/7.20 s, 행동모방 7.45/9.55/8.10/7.90 s. 이 시간은 성공 조건부이고 실패를 포함하지 않는다. Table II에서는 센서 backbone LSTM의 예측 MSE=0.0333, 성공률 80.0%, feedforward는 MSE=0.0342, 성공률 96.7%였다. MSE의 정규화 단위는 본 보고서가 현장 힘 N²로 재해석하지 않는다. 복잡한 모델이 더 낮은 학습오차를 내도 실제 성공을 보장하지 못한다. 실제 계측 힘의 원자료 및 전체 불확도: not found. https://arxiv.org/html/2602.22100

Zhang 외(2026) §3.2, Fig.6, Table 2, 보충 S11/S12: 동일 수동기구에 변형 관측을 붙인 Com-Ob와 관측하지 않은 Com-NoOb의 비교. 시연 50개로 훈련한 정책 하나당 물리 평가 25회. 보드 삽입 25/25 대 11/25, USB 25/25 대 15/25; 원형 핀 25/25 대 23/25이고 원형 핀 비교는 다중비교 보정 후 유의하지 않았다. 25/25에 대해서도 논문은 95% Wilson CI 86.7–100.0%를 보고한다. 시드 하나로 훈련한 정책 반복이므로 정책간 학습 변동에 대한 CI가 아니다. §3.3 Figure 7 및 보충 Table S13–S15는 성공 사례 10개의 시간(예: USB Com-Ob 8.03 s, F-AC 22.30 s) 및 개별 시간 관측 위치를 제시한다. 실패 포함 전체 점유시간의 원표 및 힘 교정 불확도는 not found. https://doi.org/10.3390/machines14101184 ; https://www.mdpi.com/article/10.3390/machines14101184/s1

### 5.5 REASSEMBLE 공개 HDF5 — 실제 힘/자세/라벨 시계열의 검증 자산

Sliwowski 외(2025), RSS. https://tuwien-asl.github.io/REASSEMBLE_page/ ; https://arxiv.org/html/2502.05086 . 17개 물체의 pick/insert/remove/place 등 4개 작업에 대해 4551개 시연, 성공 4035개가 보고된다. 전체 성공 분율은 4035/4551(모든 작업의 시연, 삽입 전용 성공률이 아님). 삽입은 실패가 상대적으로 많은 작업이다. 프로젝트 페이지의 DMP gear 실험에서는 삽입 7/10 성공(별도 정책 실행). 시연 분포를 양산 현장의 확률분포로 해석하지 않는다.

공개 데이터 실제 위치: https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 (data.zip 54.8 GiB, poses.zip, splits.zip, README). 코드 https://github.com/TUWIEN-ASL/REASSEMBLE . 각 trial별 H5와 센서별 timestamp. 데이터 저장소 스키마에 따르면 robot_state/measured_force, measured_torque, compensated_base_force, compenseted_base_torque(원 스키마 표기), pose, velocity와 timestamps의 대응 필드, segments_info/각 구간/start,end,success 및 low_level 주석이 있다. 저장소 설명의 일부 차원 표기가 서로 맞지 않으므로 실제 H5 shape·단위·좌표·시계 정의를 내려받아 검사해야 한다. 원시 파일의 값은 여기에서 다시 계산하지 않았다.

Figure 7(§IV-D)은 시간 대신 작업 진행률을 정규화해 500개 지점에 보간한 힘/토크 평균과 표준편차를 공개한다. Waterproof 삽입에서 초반 자유운동, 중간 정렬, 후반 가압이 구별된다. 이는 힘 피크의 평균곡선이며 개별 시도의 절대 초 단위 시간 정보는 H5에서 다시 읽어야 한다. 공개 그림의 픽셀 값을 임의로 읽어 N 단위 수치로 만들지 않았다. https://arxiv.org/html/2502.05086

계측기: 손목 AIDIN AFT200-D80-C 6축 센서. 제조사 2026-04-28 개정 온라인 매뉴얼 §1.3에 정격 힘 200 N·토크 15 N·m, 힘 분해능 0.15 N, 토크 분해능 0.015 N·m, 무부하 noise STD 0.4 N/0.025 N·m, 최대 sample rate 1000 Hz가 나와 있다. 이는 2025년 특정 기기의 보정 성적서가 아니라 현재 제조사 모델 사양이다. 실제 파일의 유효 측정주기/필터링 및 부하에서의 불확도는 확인 전이며 not found. https://emanual.oopy.io/aft-200-d80-c-eng ; https://support.aidinrobotics.co.kr/en/faq

## 6. 의료통계·운영연구·경제 관점: 시간 모델을 종료 사건 모델로 전환

### 6.1 경쟁위험의 이산시간 변환(확립된 통계 개념의 공정 적용 제안)

Geskus (2024)의 의료 경쟁위험 방법은 서로 다른 종료 사건의 누적발생률을 구별한다. 그 개념을 제조 단계의 안착/불량/안전중단/시간제한에 옮긴다. 공식 문헌: https://doi.org/10.1146/annurev-statistics-040522-094556 . 안전중단은 실제 사건이고 관측 종료는 우측 검열이다. 공정의 규정상 타임아웃이 부품을 실패로 처분한다면 terminal timeout으로 세고, 시뮬레이션 관측창만 끝났다면 검열로 남긴다.

틱 $\Delta t$ s에서 $x_k$가 기하·제어 입력 및 상태체류시간을 포함할 때 종료 사건 $j$의 조건부 확률을

$$
h_j(k,x_k)=P(K=k,J=j\mid K\ge k,x_k),\quad
\sum_jh_j\le1.
$$

$K$ 종료 틱(정수), $J$ 종료 원인(안착, 실패, 안전중단, 정책 타임아웃 등), $h_j$ 무차원. 고정 또는 주어진 외생 입력 경로 조건에서 시작 생존 $S(0)=1$:

$$
S(k)=S(k-1)\left(1-\sum_jh_j(k,x_k)\right),\quad
C_j(n)=\sum_{k=1}^{n}S(k-1)h_j(k,x_k).
$$

$S(k)$는 k틱 후 종료하지 않은 비율, $C_j(n)$은 처음 시작한 단위 중 n틱 안에 사건 j로 끝날 확률. 동적/폐루프 상태가 확률적이면 전체 상태경로에 대해 평균화하거나 시뮬레이션으로 적분한다. 시간 기대값(관측 horizon n에서 제한 평균)은

$$
E[\min(T,n\Delta t)]=\Delta t\sum_{k=0}^{n-1} S(k).
$$

단위 s. 성공시간의 조건부 평균은 별도로

$$
E[T\mid J={\rm seat},K\le n]=
\frac{\sum_{k=1}^n k\Delta t\,S(k-1)h_{\rm seat}(k,x_k)}
{C_{\rm seat}(n)}.
$$

분모가 0이면 정의되지 않는다. 실패를 제외하고 성공시간만 보고하는 논문들(위 Zhang·Kernbach)을 공장 점유시간으로 전용할 때 생기는 문제를 해결하는 수학적 구조다. 문헌이 이 M103 어댑터를 실험한 것은 아니다. https://doi.org/10.3390/machines14101184 ; https://arxiv.org/html/2602.22100

### 6.2 준마르코프 상태, 재시도, 시간당 양품

제안: 외부 틱에는 상태 $s_k$와 체류시간 $a_k$ s, 시도 번호, 초기 공차와 고정 편차, 탐색 경로 및 위상, 남은 가용 컴플라이언스, 종료 사유를 유지한다. $h_j$ 또는 상태전이 확률은 상태 체류시간에 따라 달라질 수 있으므로 memoryless 지수분포를 기본 가정으로 강제하지 않는다. 각 접촉/후퇴 상태의 물리 solver가 결정적인 경우에는 그 전이를 결정식으로 두고, 계측 가능한 미모델 변동에만 확률 전이를 둔다.

운영연구의 갱신 보상 관점으로 독립적이고 동일 분포인 재생 주기에서 양품 처리율 후보를

$$
X_{\rm good}=\frac{E[Y_{\rm good}]}{E[T_{\rm occupied}]}\quad[{\rm pieces/s}]
$$

로 정의한다. 1회 주기가 부품 하나인 경우 $Y_{\rm good}$은 최종 합격 여부(0/1), $T_{\rm occupied}$는 실패·복구까지의 설비 점유시간 s. 일반 배치에서는 양품 수를 쓴다. 독립 재생·장기 평균 가정의 계산식이며 설비 간 블로킹, 작업자 공동자원, 다른 라인 대기열은 별도 이산사건 모형으로 처리해야 한다. 근거는 경쟁위험의 종료·시간 구분과 실제 탐색 CT/성공 동시 평가 구조이며 공장 정책으로의 수학적 유도는 본 보고서 제안이다. https://doi.org/10.1146/annurev-statistics-040522-094556 ; https://arxiv.org/html/2503.09409v2

예시(가상의 단위시험, 실제 연구 수치 아님): 정책 A가 성공 0.9, 성공시간 10 s, 실패 점유 30 s라면 평균 점유 12 s, 양품률 0.075 piece/s. 정책 B가 성공 0.8, 성공시간 8 s, 실패 점유 50 s라면 평균 점유 16.4 s, 양품률 약 0.0488 piece/s. 성공시간 8 s만으로 B를 우선하면 잘못된 결론이 난다. 단순한 무한 독립 반복이 아닌 실제 고정 치구 오차에 의해 재시도가 상관될 수 있다. 각 시도 $p_r=P(Y_r=1\mid Y_{1:r-1}=0,x)$를 써서 $P_{\rm final}=1-\prod_{r=1}^{R}(1-p_r)$로 계산한다($R$ 최대 허용 시도 수). 치구 오차를 유지하고 조건부 $p_r$를 계산해야 하며 단순 $1-(1-p)^R$는 고정 조건부 성공확률을 가정한 특수한 경우다.

경제 레버 탐색의 제안 목적함수(실제 금액 미제공):

$$
J(u)=c_t E[T_{\rm occupied}]+c_E E[E_{\rm el}]
+c_{\rm reject}P(J={\rm reject})+c_{\rm rework}E[N_{\rm rework}],
$$

$c_t$ 비용/s, $c_E$ 비용/J, $c_{\rm reject}$ 비용/불량부품, $c_{\rm rework}$ 비용/재작업 회, $u$는 레시피. 안전/제품품질 한계는 비용과 교환하지 않고 별도 제약으로 고정한다. 재작업 비용과 점유시간을 중복 장부에 넣지 않도록 비용 경계를 선언한다. Kienle의 시간·성공 공동 최적화에서 목적의 분리를 참고했지만 실제 OEM 비용은 not found. https://arxiv.org/html/2503.09409v2 ; https://doi.org/10.1146/annurev-statistics-040522-094556

## 7. (e) 독립 보류 검증: 공개 대리시험과 실제 파워트레인 블라인드 시험

기존 보고서의 H1–H3는 유지한다. 이웃 분야의 신규 데이터로 A1–A4를 제안한다. 이 시험들은 이번 조사에서 수행하지 않았다. 공개 문헌의 집계값은 이미 보았으므로 그 숫자에 맞춘 결과를 진정한 블라인드 실험이라고 부르지 않는다.

### 7.1 보류 시험 A1: 독립 하중-변위 응답과 관측성

Zhang 외 controlled probe(Table 1, Fig.5)로 소형 동역학 모델의 구조/단위 시험을 한다. 실제 현장 치구의 반복 probe 실험은 별도로 수행한다.

| 항목 | 사전 동결 규격 |
|---|---|
| 교정 입력 | 훈련 부품 없는 고정 시험면, 치구·손목 방향·하중; 독립 변위/힘 교정; 여러 속도의 가압 및 제하 이력 |
| 보류 입력 이력 | 동일 기구의 미사용 방향과 하중(가용 영역 안)을 통째로 보류; t=0부터 접근, 일정 전진속도, 목표 변위, 유지, 제하의 명령 시계열 |
| 독립 출력 | 힘 시계열 N, 등가강성 N/mm, 상승/정착시간 s, 최대 dF/dt N/s, 잔류변위 mm |
| 오차 | 힘 RMSE N, 힘 최대 과소예측 N, 강성 오차 N/mm, 상승시간 절대오차 s |
| 판정 | §7.4의 목적별 오차 예산을 힘과 시간에 배분. 원문 공개 Figure 5의 집계는 구조 확인; 진정한 보류 입력 이력과 결과는 신규 계측으로 생성 |
| 실패 시 | 비선형·방향 의존·히스테리시스, 중력 초기 변형 또는 동특성의 누락을 점검; 계수를 평가 데이터에 다시 맞추면 새 시험군 필요 |

근거: https://doi.org/10.3390/machines14101184 ; https://doi.org/10.59161/JCGM101-2008 . 원문 명령 시계열의 전체 기계 판독 파일과 실제 입력 속도 이력: 이번 조사 not found.

### 7.2 보류 시험 A2: REASSEMBLE의 실제 접촉 구간 예측/재생

- 데이터 보관 담당자가 insert gear, insert waterproof 또는 나사 계열 중 모델을 적용할 한 작업을 미리 지정하고 H5 trial ID를 보관한다. 제품/세션별 분할이 원래 splits.zip의 훈련/검증 구분과 일치하는지 확인하고 필요하면 별도 held-out 세션을 만든다. 동일 시연의 일부 구간을 양쪽에 나누는 누출을 피한다.
- t=0 기준을 세그먼트 시작으로 정하고 힘/자세 원시 신호 및 하위 구간 시각을 정렬한다. 예상 입력은 부품/보드 CAD 좌표, 시작 상대 자세, 독립 계측 강성과 실제 명령 이력이다. 공개 H5에 실제 명령/치구 강성/초기 간극 등이 없다면 해당 입력은 not found로 기록한다.
- 입력이 실제 측정 pose/velocity 이력뿐인 경우는 **open-loop 궤적 재생의 힘 예측**으로 한정한다. 예측 힘 및 모멘트, 접촉 시작/종료 위치와 안착 후보를 실제 힘/구간 라벨과 비교할 수 있지만 완전 폐루프 결합시간을 사전에 예측한 것으로 채점하지 않는다. 실측 힘을 제어기 입력으로 주입하면 또 다른 제어기 재생 시험이다.
- 힘 N, 토크 Nm, 시간 s, 깊이 mm, 성공 라벨, 동기화 오차 s를 비교한다. 사전에 센서 좌표와 부품 삽입축의 변환을 동결한다. 시간 정규화된 Figure 7만으로 힘-시간 RMSE를 계산하지 않는다.

원시 데이터/코드: https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 ; https://github.com/TUWIEN-ASL/REASSEMBLE ; https://arxiv.org/html/2502.05086 . 이번에는 원시 H5 다운로드 및 실행을 수행하지 않았고, 확정된 보류 파일 ID와 입력별 결과는 not found.

### 7.3 보류 시험 A3: 제어 정책 전용이 정말 되는지 검사

실제 파워트레인에 맞춘 시험을 다음처럼 계획한다. Kienle 2025의 탐색 레버 비교 및 Zhang 2026의 기구/관측 분리 비교가 설계 근거이다. 두 논문의 원시 정책·계수를 직접 이식하지 않는다. https://arxiv.org/html/2503.09409v2 ; https://doi.org/10.3390/machines14101184

1. 사전 계측: 실물 대응쌍의 CAD/직경·위상·치구 바이어스·반복 분포·하중·윤활/온도, 독립 강성/감쇠/마찰 및 센서 교정본을 확보한다. 부품/로트/설비 세션을 통째로 분리해 평가한다.
2. 3개 비교 팔 제안: 기존 정렬 프로그램 P0, 동일 하드웨어에 관측을 개선한 P1, 동일 관측에 물리적 지지/컴플라이언스만 변경한 P2. 안전 승인된 범위 안에서만 비교한다. 기구 변화와 정책 변화가 동시에 이루어지면 효과를 분리할 수 없음을 보고한다.
3. 각 보류 run의 입력 이력: 시작 상대 자세/위상, 접근 깊이 명령과 속도, 최초 접촉 후 각 탐색 후보의 좌표·속도·힘 참조/한계, 회전 명령, 감쇠/강성·인터록, 후퇴·최대 시도 및 타임아웃, 압력/전력 명령 및 사용 가능한 유틸리티. 시계열 t 단위 s, 위치 m 또는 mm 선언, 각 rad, 힘 N, 토크 Nm, 전력 W, 압력 Pa, 유량 m³/s. 입력 이력은 규정 레시피이고 실제 센서 응답·실제 움직임은 평가 담당자가 보관한다.
4. 입력 범위: 중심·경계·허용오차 초과의 사전 설계된 경우, 유연기구 가용 이동의 중심/한계, 상관된 다핀·스플라인 위상. 양산에 불허되는 경우는 물리 설비 실험 대신 승인된 대리 지그/고충실 계산을 사용하고 별도 표시한다. 실제 도면값이 없으므로 이 범위의 mm/rad/힘 수치 not found; 임의로 다른 논문 값으로 채우지 않는다.
5. 결과: 안착 시각, 모든 종료/실패 사유와 점유시간, 첫 시도/최종 합격, 잔류 틈새, 최대 힘/토크, 실제 에너지, 시도 횟수를 예측한다. 보류 결과는 예측 파일·모델 버전·검증 계약 해시 등록 후 공개한다. 안전 제어를 가상 모델로 대체하지 않는다.
6. 계측 가능한 모든 시도에서 타임아웃/실패시간도 기록한다. 치구 변경·제품 변경·레시피 변경은 다른 평가 그룹으로 기록한다. 입력이 누락되면 실험이 평가한 물리 수준을 축소한다.

A4(보조): 2026 Su 등의 비동축 이중 홀 사례를 다접촉 승격의 별도 benchmark 후보로 등록한다. 공개 초록만 확인했으므로 독립 시험의 명령 시간 이력·회차별 force/position 파일·센서 교정이 확보되기 전에는 정량 보류 검증으로 등록하지 않는다. https://doi.org/10.1016/j.jmsy.2026.09.024

### 7.4 사전 허용오차와 계측 불확도, 통계적 판정

기존 M103의 사용 목적별 오차 예산과 가드밴드를 강화한다. JCGM 106:2012는 측정불확도에 따라 판정한계와 규격한계를 분리하고 소비자/생산자 위험을 고려하는 근거다. https://doi.org/10.59161/JCGM106-2012 . 아래는 당사 검증 계약 제안이며 공인 표준의 강제 합격수치가 아니다.

측정오차 모델: $y_m=y+\eta$, $u_m^2=u_{\rm cal}^2+u_{\rm zero}^2+u_{\rm thermal}^2+u_{\rm cross}^2+u_{\rm timing}^2+\cdots$ (독립 항 가정, 모두 해당 관측량의 제곱 단위). 상관이 있으면 공분산 포함. 힘 센서의 분해능과 반복 SD, 실제 보정 불확도는 다른 필드로 보관한다. 시간 동기 지연 $u_t$ s의 1차 힘 불확도 기여는 $u_{\rm timing,F}\simeq|dF/dt|u_t$ N. 단위와 유효한 대역폭을 선언한다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://emanual.oopy.io/aft-200-d80-c-eng

허용 오차 예산(사전 결정):
- $\varepsilon_T$ s: 작업 분배/takt의 허용 병목 시간 오류에서 외부 틱 양자화, 타임스탬프 불확도, 내부 적분오차 및 물리모델 오류로 배분.
- $\varepsilon_F$ N, $\varepsilon_M$ Nm: 제품/설비 하중 한계 대비 허용되는 최대 과소예측을 별도 설정한다. 모델 평균오차가 작아도 위험한 힘 피크를 놓치면 합격 금지.
- $\varepsilon_z$ mm 및 $\varepsilon_\phi$ rad: 안착의 도면/기능 허용치에서 계측·변동·모형 예산을 배분.
- $\varepsilon_p$ pp: 실제 허용 불량·재작업 위험에서 성공률 추정/정책 차이의 허용폭을 고정한다. 비용·안전 규격 미제공이므로 수치 not found.

검증 오류의 예:

$$
{\rm MAE}_T=\frac{1}{n_{\rm comparable}}\sum_i |\widehat T_i-T_i|\quad[{\rm s}],
\quad {\rm RMSE}_F=\sqrt{\frac{1}{N}\sum_{k=1}^N(\widehat F_k-F_k)^2}\quad[{\rm N}].
$$

$n_{\rm comparable}$은 동일 정의의 비교 가능한 종료 시도 수, $N$은 해당 trial의 동기화한 힘 샘플 수. 실패/검열에 대해 성공시간 MAE를 억지 정의하지 말고 제한 평균점유시간, 종료 사건 확률 등을 평가한다. 길이가 다른 시도의 RMSE를 풀링하면 긴 trial이 더 큰 가중치를 받으므로 일차 평가는 trial별 집계 평균을 사용하도록 제안한다.

$$
p_{\rm first}=\frac{n_{\rm first\ pass}}{n_{\rm started}},\qquad
p_{\rm final}=\frac{n_{\rm final\ pass}}{n_{\rm started}},\qquad
\Delta_p=100(\widehat p-p)\ {\rm pp}.
$$

완전 관측 cohort의 분모 정의. 검열이 있으면 직접 단순 비율과 경쟁위험 누적발생 추정량을 구분한다. 정책 비교는 가능하면 같은 실측 부품 조건과 난이도에서 짝을 이루게 하며 치구와 시간대 등의 군집을 고려한 구간을 산출한다. 25/25의 성공이 불량 위험 0을 입증하지 않는다는 실제 사례는 https://doi.org/10.3390/machines14101184 에서 확인했다.

안착 힘 한계의 guard band 예시: 제품 한계 $F_{\max}$, 확대불확도 $U_F$ N, 별도 검증으로 얻은 과소예측 오차 상한 $b_F$ N을 합의했다면 $\widehat F_{\rm peak}+b_F+U_F\le F_{\max}$를 모델 지원영역 내 후보 조건으로 쓴다. $b_F$에 이미 포함된 계측오차를 다시 더하지 않는다. 공정의 실제 보호 인터록은 독립적으로 유지한다. 모델 오차 검증은 사전 지정한 MAE·최대 과소예측·확률 차이의 상한을 각각 허용폭과 비교해 PASS/FAIL/INCONCLUSIVE로 판정한다. 실제 허용한계 및 오차 분포: not found.

### 7.5 2025년 예측구간 연구를 적용하되, 보편 보장을 하지 않는다

Gibbs, Cherian, Candès(2025), JRSS B 87(4), 1100–1126는 미리 정한 그룹/공변량 변화 클래스에 대한 예측구간의 커버리지 문제를 다룬다. 모든 개별 조건에 대해 분포 무관한 정확한 조건부 보장을 일반적으로 요구할 수 없음을 설명한다. https://doi.org/10.1093/jrsssb/qkaf008 .

본 보고서 제안의 최소 버전: 같은 설비/제품 분포에서 보류 calibration 데이터 $n_g$개에 대해 $r_i=|T_i-\widehat T_i|$ s, 사전 설정 $\alpha$에 따른 순위 $\lceil(n_g+1)(1-\alpha)\rceil$의 residual quantile $q_g$ s를 사용해

$$
C_g(x)=[\max(0,\widehat T(x)-q_g),\widehat T(x)+q_g].
$$

이는 표준 split conformal 아이디어를 사전 지정한 서로 겹치지 않는 그룹에 적용한 단순 설계다(논문의 일반화 방법과 동일 구현이라고 주장하지 않는다). 그룹 안에서 calibration과 미래 평가가 교환가능하고 적절한 비교대상일 때 의미가 있다. 필요한 순위가 표본수보다 크면 유한구간을 주장하지 않고 미결로 둔다. 시간 검열의 경우 이 단순 잔차 방식을 그대로 쓰지 않는다. 겹치는 그룹이나 복잡한 분포 변화는 위 연구의 별도 방법을 검토한다. 새 설비/다른 스플라인/큰 중량으로 조건부 출력관계 자체가 바뀌면 covariate shift 가정이 깨지고 재검증해야 한다. 공정 예측구간은 물리 계측 불확도·설계 허용 공차와 다른 것이다.

## 8. 공통 물리 엔진 구현: 공정 어댑터, 물리 코어, 정책·검증의 분리

내부 공통 엔진 브리프(2026-11-28, 프로젝트 파일 02-COMMON-ENGINE-BRIEF.md)에 따르면 시스템은 공정별 어댑터가 재료·치수·경계조건을 공급하고 공통 엔진이 좌표·단위·시간·상태·저장/복구를 관리하려 한다. 아래는 그 설계에 대한 신규 제안이며 실제 구현 확인은 하지 않았다.

| 모듈 | 최소 필드와 책임 | 이웃 분야의 근거 |
|---|---|---|
| geometry | datum_frames, fit_clearance, locator_pair[], phase_window, relative_pose_distribution | https://doi.org/10.1016/j.jmsy.2026.09.024 |
| mechanics | compliance_matrix, damping, gravity_bias, contact_mode, usable_travel, friction calibration | https://doi.org/10.3390/machines14101184 |
| observation | sensor_frame, resolution, calibration_id, bias_cov, latency, observed_deflection, contact_belief | https://doi.org/10.3390/machines14101184 ; https://arxiv.org/html/2502.05086 |
| controller | mode, approach_cmd, probe_plan, force_ref/limit, rotation_cmd, timeout, retry | https://arxiv.org/html/2503.09409v2 |
| timing | per-stage duration, elapsed age, cause-specific hazard, retry state, terminal status/censoring | https://doi.org/10.1146/annurev-statistics-040522-094556 |
| fidelity | reduced model vs local high-fidelity contacts, numerical penetration diagnostic, domain tag | https://doi.org/10.15607/RSS.2022.XVIII.035 ; https://roboticsproceedings.org/rss19/p039.pdf |
| utility | actual meter samples, actuator map, mechanical work, standby consumption | https://arxiv.org/html/2503.09409v2 (운동·힘 계측의 방법적 근거; 실사용 지도는 신규 측정 필요) |
| evidence | source_url, coefficient_kind, unit, measurement_condition, uncertainty, validity range, raw_data pointer, training/test split hash | https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 ; https://doi.org/10.59161/JCGM106-2012 |

### 8.1 세 종류의 실행기

- Level A(우선): 기존 준정적 기하-접촉 축약기와 명시된 탐색 이벤트. 독립 계측한 강성/지연/시도분포를 넣고 물리 시간과 공장 점유 이벤트를 반환한다. 실제 입력과 결과의 변화가 연결되도록 한다.
- Level B(선택): 동일 형상/제어기에서 데이터가 충분할 때 확률 전이 및 GP/테이블 잔차 대리기. 물리 제약, 그룹별 검증, 불확도 및 out-of-domain 표식을 유지한다.
- Level C(별도 실행): 고충실 CAD 접촉·다물체 solver 및 실제 실험. 접촉 solver의 작은 내부 시간 간격과 공장 외부 이벤트를 분리한다. Factory/IndustReal을 비교·시험 환경 후보로 삼되 공통 엔진의 실시간 내장이나 FMI 연결의 실현 가능성은 별도 기술 평가 필요. 직접 FMI 접촉 어댑터의 작동 근거: not found.

근거: https://doi.org/10.15607/RSS.2022.XVIII.035 ; https://roboticsproceedings.org/rss19/p039.pdf ; https://arxiv.org/abs/2407.08028

### 8.2 동일 조건 재실행과 레버 검증

난수의 제조편차와 관측잡음 스트림을 분리한다. 상태 저장에는 현재 접촉 모드, 추정 확률, 실제/명령 자세, 가상 제어기 내부상태, 구간 체류시간, 재시도 횟수, 고정 편차, 각위상, 유틸리티 누계, RNG 상태 및 모델 버전을 넣는다. 외부 일정 계산에서 완료/실패 이벤트를 잃지 않는다. 기구/센서/프로그램의 레버 변화 시 동일 실측 초기 조건의 비교를 우선하며, 정책이 의존하는 관측 데이터와 가상 상태의 특권 접근을 분리한다. 이 설계는 구현 제안이며 근거는 Kienle의 명령 기반 모델, Zhang의 관측 분리 비교, IndustReal의 시뮬레이션 전이이다. https://arxiv.org/html/2503.09409v2 ; https://doi.org/10.3390/machines14101184 ; https://roboticsproceedings.org/rss19/p039.pdf

### 8.3 연구 라이브러리 판정과 남은 증거

| 요구 | 이번 조사에서 확보한 것 | 확보하지 못한 것 |
|---|---|---|
| 공정 경계/측정 | 탐색 후보 이력, 계측 가능한 변형, 위치·힘·시간의 분리 | 실제 파워트레인 fixture 재장착·로봇 pose repeatability 원표 not found |
| 지배식 | 기하 여유와 컴플라이언스, 관측 필터/종료 위험, 다접촉 힘 합, 에너지 관계의 축약 제안 | 구체 양산 레시피 및 공급압력·전력 전달 실측 not found |
| 계수 범위 | 2026 Zhang 독립 probe의 등가 기울기/상승시간, 제어 설정과 실험 영역 | 양산 독립 마찰·강성행렬·감쇠·스플라인 위상 범위 not found |
| 공개 힘·성공 | Kienle Table I–IV, 김용건 Fig.11–12, Zhang Table 1–2, IndustReal Table III, Su 초록 | 모든 시험의 개별 교정성적서/전체 불확도 및 파워트레인 원시 힘·시간·성공 동기 행 not found |
| 공개 원자료 | REASSEMBLE H5, 데이터 스키마 및 코드; Zhang 변형경계 저장소 및 보충자료 위치 | 직접 원시 다운로드/재집계/실제 holdout 실행 미수행 |
| 검증 | 보류 시험 A1–A4, 시간/힘/성공/검열·안착 분리, 가드밴드/그룹 예측구간 | 현장 허용오차 및 실제 독립 시험 결과 not found |
| 최근 동향 | 2021–2026년 로봇 제어, 고속 접촉, ML, 계측 및 통계 연구 | 동일 파워트레인에 대한 제3자 독립 재현 not found |

참조: 각 절 원문 URL. 승인 상태는 구조 채택 후보 / 소형 실험 근거 있음 / 실제 파워트레인 물리 및 시간 예측은 미검증. 자료 부족을 시뮬레이터의 기본 계수로 조용히 메우지 않는다.

## 9. 최종 표 — 이 관점이 우리 사례에서 바꾸는 것 ↔ 근거 URL

| ID | 이번 관점에서 바꾸는 것 / 전용 판정 | 근거 원문 URL |
|---|---|---|
| M103-A01 | 관측 자세와 실제 자세, 물리강성과 가상강성을 각각 상태로 분리. 구조 채택 | https://doi.org/10.7746/jkros.2022.17.4.455 ; https://doi.org/10.3390/machines14101184 |
| M103-A02 | 치구/부품/로봇 편차의 계층 측정 및 비선형 경계에서 분포 전달. 계측 후 채택 | https://www.iso.org/standard/22244.html ; https://doi.org/10.59161/JCGM101-2008 ; https://doi.org/10.59161/PPDI3267 |
| M103-A03 | 탐색 후보별 접근·접촉·후퇴와 횟수를 시간 레버로 사용. 구조 채택 | https://arxiv.org/html/2503.09409v2 |
| M103-A04 | 독립 고정면 probe로 등가강성·힘 상승시간·가용 변형을 측정. 실측 필요, 타 산업 계수 전용 금지 | https://doi.org/10.3390/machines14101184 ; https://github.com/DuoInRobot/Stewart_WorkSpace_Measurement/ |
| M103-A05 | 다핀/스플라인의 국부 힘 및 비동축 복수 위치결정을 단일 총힘으로 대체하지 않음. 복잡한 조건 승격 | https://doi.org/10.1016/j.cja.2024.03.022 ; https://doi.org/10.1016/j.jmsy.2026.09.024 |
| M103-A06 | 고충실 CAD 접촉은 오프라인 대리시험·정합성 검증에 선택적 사용. 수치 관통·시뮬레이션 전이 별도 평가 | https://doi.org/10.15607/RSS.2022.XVIII.035 ; https://roboticsproceedings.org/rss19/p039.pdf ; https://arxiv.org/abs/2407.08028 |
| M103-A07 | F1/MSE와 실제 시간·안착 성공의 정책 성과를 분리. 성공 정의 및 분모를 동결 | https://arxiv.org/html/2503.09409v2 ; https://arxiv.org/html/2602.22100 |
| M103-A08 | 종료 원인별 위험과 체류시간, 실패 포함 설비 점유, 재시도 고정 편차를 보존. 확률 어댑터 채택 후보 | https://doi.org/10.1146/annurev-statistics-040522-094556 ; https://doi.org/10.3390/machines14101184 |
| M103-A09 | REASSEMBLE H5로 힘·구간·성공 라벨을 재생 검증하고 실제 명령 없는 시간 예측은 미검증으로 남김 | https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 ; https://arxiv.org/html/2502.05086 |
| M103-A10 | 센서 분해능과 무부하 잡음·교정불확도를 구분하고 한계 근처 가드밴드를 사용 | https://emanual.oopy.io/aft-200-d80-c-eng ; https://ati.novanta.com/product/gamma-force-torque-sensor/ ; https://doi.org/10.59161/JCGM106-2012 |
| M103-A11 | 그룹별 예측구간을 도입하되 새 제품·부하·치구의 분포 변화에서 자동 보장 금지 | https://doi.org/10.1093/jrsssb/qkaf008 |
| M103-A12 | 현장 유틸리티-힘-깊이-시간의 동기 측정을 신규 과제로 지정, 양산 계수 not found | https://arxiv.org/html/2503.09409v2 ; https://doi.org/10.3390/machines14101184 |
| M103-A13 | 부품/로트/세션 보류 및 입력·출력 분리, 사용 목적별 허용오차를 사전에 확정. 현장 검증 미수행 | https://doi.org/10.59161/JCGM106-2012 ; https://researchdata.tuwien.ac.at/records/0ewrv-8cb44 ; https://arxiv.org/html/2503.09409v2 |
