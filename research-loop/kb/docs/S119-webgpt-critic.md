---
id: S119-webgpt-critic
question_id: S119
domain: semiconductor-processes
source: webgpt-critic
title: 웨이퍼 프로빙의 접촉 불량과 재검 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_PROBE 행의 공정 모델·실측 연결 한계
---
# S119 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S119 비판 연구 — 웨이퍼 프로브 간헐 접촉 모델은 언제 틀리는가?

- 조사일: 2026-11-29
- 대상: wafer sort의 간헐 접촉 때문에 양품이 불합격하는 현상을 이산시간 제조 시뮬레이터로 재현하는 방법. 이 보고서는 일반론이나 기존 모델의 재설명이 아니라 반례, 무효 결과, 숨은 가정, 식별 불가능성 및 기각 기준을 조사한다.
- 선행 보고서: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S119/webgpt.md (읽은 blob SHA: 1a6b84e04a8b68bee3faf8c6545468566d60cdde). 기존 보고서는 고정 die truth + G/B 접촉 Markov 상태, Holm 저항, 독립 참조와 사전 검증 계약을 제안했다. 이 결론을 출발점으로 삼되 가능한 한 새로운 출처를 사용한다.
- 증거 구분: **[확립]** 정의·수학적 결과, **[실측]** 특정 연구의 관측, **[관행]** 산업/계측 지침, **[미확정]** 일반화·인과·재현성 미확인, **[제안]** 이 보고서의 설계/가상 예제. not found는 이번 공개 검색 범위에서 확인하지 못했다는 뜻이며 존재하지 않음의 증명이 아니다.
- 가정: 동일 제품의 승인된 시험 조건과 spec을 기준으로 하고, 서로 다른 온도 또는 test program을 무조건 동일한 참조 판정으로 취급하지 않는다. 웨이퍼 프로브는 dicing 전, 패키지 최종 전기 검사는 조립 후로 구별한다. 시험은 기본적으로 관측 행위지만 probe-induced damage가 생기면 물리 상태 전이도 발생한다. 프로젝트의 실제 계측 자료와 승인된 제품별 허용값은 제공되지 않았다.

## 0. 비판 결론: 접촉 모델로 보이는 것은 접촉의 증거가 아니다

**판정: 기존 G/B 모델은 제한된 장비·제품 조건에서의 후보 모델로 유지하되, 그것만으로 원인을 식별하거나 재검 정책을 최적화하는 것은 보류한다.** 대안 가설을 최소 네 가지로 분리해야 한다: (1) 외부 접촉, (2) 다이 자체의 간헐 전기 상태, (3) 검사기/시험 순서 또는 마진에 의한 관측 오류, (4) 실제 프로빙 손상. [실측] Intel의 90 nm SRAM 연구는 소자 내 soft breakdown과 RTS에 의한 Vmin 변동을, Berkeley/Renesas의 45 nm 연구는 Kelvin 계측에도 관찰되는 소자 변동을 보고했다. 접촉 문제 없이도 반복 시험이 다른 결과를 낼 수 있다는 실물 반례이다. https://doi.org/10.1109/IEDM.2005.1609436 ; https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf

[실측] NXP/FEINMETALL은 패드 균열의 초기 qualification 실패, 일부 조건에서 무효인 속도 조절, 그리고 구동부 변경 뒤 균열이 관측되지 않은 재qualification을 공개했다. 또 bare Al 위 접촉 저항의 안정성과 패드 균열의 억제가 서로 다른 목적임을 보여주었다. https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=6 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=21 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=25

| 기존의 편리한 가정 | 반대 증거 또는 기각 조건 | 판정 |
|---|---|---|
| FAIL→PASS는 접촉 회복이다 | 소자 RTS/마진 변동 및 독립 참조 부재 | 인과 라벨 금지 |
| 접촉 횟수가 늘면 반드시 저항이 증가한다 | JEM의 다른 팁 형상에서 무세정 안정화, AMST의 비증가 사례 | 단조 제약 금지 |
| OD 설정값은 실제 핀 압축량이다 | 다핀 full-wafer에서 실제/명령 OD 비율 약 44% 사례 | 실측 강제 |
| 척 온도만 알면 열 상태가 정해진다 | 카드의 장시간 열평형 및 XY/Z 이동 | 이력 또는 범위 제한 |
| 균열 없는 접촉은 전기적으로도 양호하다 | 낮은 힘에서 CRES 산포 증가 | 목적 별도 판정 |
| 재검이 수율과 품질을 동시에 높인다 | any-pass 규칙에서 escape 증가의 수학적 반례 | 수율 단독 최적화 금지 |
| 공개 CRES 그림으로 전체 모델 검증 가능 | 독립 die truth와 uncertainty 및 같은 단위 연결 불가 | 부분 검증만 허용 |

표의 출처는 §2~§7의 개별 사례에 명기한다. 이상의 판단은 특정 방법의 보편적 실패율을 보고하는 것이 아니라, 보편화가 틀릴 수 있는 조건을 제시한 것이다.

## 1. (a) 공정 경계에서부터 생기는 오판

### 1.1 시험 결과와 재료 변화는 서로 다른 것

[제안] 상태 경계는 wafer/die/pad의 시험 전 전기 상태, 카드/프로버/ATE 및 시험 프로그램과 접촉 이력, 시험 후 die/pad의 물리 상태, 그리고 관측 bin으로 분리한다. 실제 재료의 상태는 시험 전에 이미 불량일 수도 있고 시험 때문에 손상될 수도 있다. 반대로 bin만 바뀐 것은 재료 복구가 아니다. 별개의 downstream wirebonding에서 접촉 흔적이 품질에 영향을 주는 사례는 Hunter, Brown, Wynder, 2016, SW Test Workshop, Effects of Probe Marks on Wirebonding, pp. 2, 11에 설명된다. https://www.swtest.org/swtw_library/2016proc/PDF/T01_01_Hunter_SWTW2016.pdf#page=2 ; https://www.swtest.org/swtw_library/2016proc/PDF/T01_01_Hunter_SWTW2016.pdf#page=11

물리 상태를 기록하는 최소 계약(본 보고서 제안):

| 관측값 | 단위 및 분모 | 잘못 쓰는 경우 | 교차 확인 및 근거 |
|---|---|---|---|
| 경로 CRES | Ω / 지정 force-sense 경로 | PCB·리턴 핀·DUT 내부 저항을 단일 핀 값으로 해석 | 독립 Kelvin/short 구조, 전류 반전 전후 상태 확인. https://www.tek.com/en/documents/whitepaper/probe-card-tutorial ; https://account.cmc.ca/en/WhatWeOffer/Support/Documents/UserGuides/HiSpeedTestGuide/2_PlanningConducting/2_5_WaferProbing/WaferProbing_ChapterHolder/2_5_5_ProbingIssues.aspx |
| 명령 및 실제 OD, 최초 접촉 z | µm / pin 또는 array, 기준점 포함 | command를 실제 압축과 동일시 | 실제 힘-변위, array load, 변위 센서. https://www.swtest.org/library/2022proc/pdf/M03_03_Dastmalchi_SWTest_2022F.pdf#page=19 |
| 온도 및 열이력 | K 또는 °C, s | 척 setpoint만 기록, soak/idle/이동 누락 | 실제 표면·카드 온도, Z drift 및 XY 정렬. https://www.swtest.org/library/2021proc/pdf/w03_03_bertarelli_swtest_2021.pdf#page=3 |
| 전기적 attempt | 회/die, 시험 ID/버전 포함 | 같은 접촉 중 재실행과 재접촉 혼동 | ATE 원본 시도별 보존, 물리 TD ID 연계. https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html |
| 실제 touchdown | 회/card, 회/pin, 회/die를 구분 | multisite에서 다이 수를 접촉수로 계산 | Z-event, site 매핑, clean strokes 별도. https://patents.google.com/patent/US9347979B2/en |
| 스크럽·균열 | µm, µm², 검사된 pad 중 균열 비율 | 표면 사진 합격을 내부 무손상으로 간주 | 독립 etch/microscopy 등 표본 검증. https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=12 |
| 참조 라벨 | good/bad/unknown / 고유 die | 마지막 PASS를 truth로 재사용 | 다른 승인된 카드·경로, 기준 측정, 필요한 FA 및 uncertainty. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |

[제안] retest 횟수는 최초 시도를 제외한 전기 시도 수, 기계 TD 수는 실제 landing 이벤트 수로 별도 저장한다. stop-on-pass이면 그 이후의 전기 관측이 사라지는 것은 정책으로 인한 결측이며 0회 실패가 아니다. 모든 정책은 시도 수, 고유 다이 수, 접촉 수, abort, hold를 함께 보고해야 한다. 이는 계측·판정 설계의 권고이며 보편적인 STDF 필드 존재를 주장하지 않는다.

### 1.2 Kelvin을 사용해도 관측량의 정의가 틀릴 수 있다

[확립/회로의 단순화] 선형 저항성 직렬 경로에서

$$
R_{\rm path}=\frac{V_{\rm sense}}{I_{\rm actual}}
=R_{\rm lead,in}+R_{c1}+R_{\rm DUT,in}+R_{c2}.
$$

$R$ [Ω], $V_{\rm sense}$ [V], $I_{\rm actual}$ [A], in은 감지 경계 내부의 기여이다. 실제 회로가 이런 직렬 구조일 때만 적용한다. Kelvin 구조가 DUT 고유 저항을 정확히 측정하도록 접촉 전압 강하를 감지 경계 밖으로 옮기면 그 결과는 접촉 저항 자체가 아니다. 반대로 감지 경계 내부의 저항을 보정하지 않으면 접촉에 과도하게 귀속된다. 측정 경로를 고정하고 공통 리턴의 공유 여부를 확인해야 한다. 계측 원리: Keithley Low Level Measurements Handbook 7th edition, https://download.tek.com/document/LowLevelHandbook_7Ed.pdf ; CMC Microsystems, Probing Issues, https://account.cmc.ca/en/WhatWeOffer/Support/Documents/UserGuides/HiSpeedTestGuide/2_PlanningConducting/2_5_WaferProbing/WaferProbing_ChapterHolder/2_5_5_ProbingIssues.aspx

[실측/미확정] Dong Il Kim(AMST), 2003, SW Test Workshop, Large Area and Fine Pitch testing using Silicon Micro-cantilever의 §5-3에서 보고한 경로는 PCB–I/O pin–Al pad–ground pins–PCB다. 이는 핀 하나의 저항과 동일하지 않다. 아래 §3의 AMST 수치를 단일 핀 $R_c$ prior로 쓰면 측정량부터 틀린다. https://www.swtest.org/swtw_library/2003proc/PDF/S05_04_Kim.pdf

[제안] 저항의 측정 표준불확도는 일차 근사에서

$$
u_R^2=\frac{u_V^2}{I^2}+\frac{V^2u_I^2}{I^4}-\frac{2V}{I^3}\operatorname{cov}(V,I)+u_{\rm corr}^2
$$

이다. $u_R$ [Ω], $u_V$ [V], $u_I$ [A], $u_{\rm corr}$ [Ω]는 독립이라고 가정한 보정 잔차이다. 보정과 측정에 상관이 있다면 추가 공분산이 필요하다. 미분 가능한 $R=V/I$와 안정된 접촉을 가정한 GUM 전파식이며, compliance 상태나 순간 open에는 유효하지 않다. 측정 구간 중 접촉이 바뀐 경우 시간 해상도와 파형을 별도 취급해야 한다. 계측 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E . 이하 공개 CRES 그래프들의 실제 $u_R$, calibration traceability, sample interval, 측정 bandwidth는 not found. 관측 표준편차 또는 error bar가 $u_R$와 같다고 대입하지 않는다.

## 2. (b) 반복성의 치명적인 식별 문제

### 2.1 독립적인 반례: 다이 자체가 간헐적으로 실패한다

[실측] M. Agostinelli et al., Erratic Fluctuations of SRAM Cache Vmin at the 90nm Process Technology Node, IEEE IEDM 2005, Fig. 1, 2, 7, 8. 초기 공정 개발의 90 nm SRAM에서 반복 관측 수가 늘수록 Vmin 변동 분포의 꼬리가 늘었고, 단일 cell에서도 계측 잡음을 넘어서는 변동을 보고했다. 저자들은 NMOS pull-down의 soft-breakdown 관련 RTS를 원인으로 제시했다. Vmin은 SRAM이 기능하는 최소 전압 [V]이다. 반복 PASS/FAIL이 곧 probe 접촉이라는 주장의 반례다. https://doi.org/10.1109/IEDM.2005.1609436 ; 공개 원문 사본 https://scispace.com/pdf/erratic-fluctuations-of-sram-cache-vmin-at-the-90nm-process-9pm6d5nvy3.pdf

[실측] S. O. Toh, Y. Tsukamoto, Z. Guo, L. Jones, T.-J. King Liu, B. Nikolić, IEDM 2009, pp. 767–770, Impact of Random Telegraph Signals on Vmin in 45nm SRAM. 45 nm 6T test chip, 64 kb array 및 160개 내부 노드 접근 cell, Kelvin source-meter, 60 Hz RTS 샘플링을 사용했다. Fig. 3–5의 비교는 일반적인 일정 바이어스 측정이 제한된 시간에 RTS 변동을 과소추정함을 보였고 교대 바이어스 기법으로 유사 변동 관찰 시간을 약 10배 단축했다. 논문의 통계적 추정은 해당 조건의 write Vmin 열화가 50 mV 미만이라는 것이지, 모든 소자의 defect 또는 contact 모델 허용값이 아니다. https://doi.org/10.1109/IEDM.2009.5424228 ; 저자 기관 공개 원문 https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf

[실측/교차 근거] Y. Mamy Randriamihaja et al., IEEE IRPS 2015, Assessing Intrinsic and Extrinsic End-of-Life Risk Using Functional SRAM Wafer Level Testing, Fig. 3–7. 패드에서 array까지의 전압 강하와 소자 변동을 구분해야 함을 논의하며, 동일 Vmin 측정을 연속 10회 수행한 변동 자료에서 RTN, soft error, tester 관련 체계적 요인 등을 구별한다. 별도 내부 전압 센서와 nano-probing을 사용한 breakdown 검증 사례도 제시한다. 단, 이 연구의 repeat measurement는 기계적 lift/recontact 로그가 아니며 wafer sort 전체 참조 라벨이 아니다. https://doi.org/10.1109/IRPS.2015.7112759 ; 공개 원문 사본 https://www.academia.edu/28195807/Assessing_intrinsic_and_extrinsic_end_of_life_risk_using_functional_SRAM_wafer_level_testing

결론: 이러한 연구는 contact 원인이 없다는 일반론이 아니라 **다이 고정 truth가 모든 시간에 항상 동일한 전기 측정값을 내고, 나머지 변동은 contact라는 모델의 emission 가정이 틀릴 수 있다는 증거**이다. 일반 SRAM 외 제품에 대한 수치 전이는 not found.

### 2.2 구조적으로 식별되지 않는 확률식

[확립/수학적 유도] 독립 참조 양품 $D=G$의 조건에서도 접촉 문제 $C=1$과 contact 이외의 시험 오류 $E=1$을 각각 확률 $c,e$로 두고, 둘 중 하나만 있으면 FAIL이며 조건부 독립이라고 단순화하면

$$
f=P(Y=F|D=G)=1-(1-c)(1-e).
$$

$c,e,f$는 무차원, 1 attempt당 조건부 확률이다. $f=0.1$이라는 가상의 관측에는 $(c,e)=(0.1,0),(0,0.1)$ 및 그 사이의 무한한 해가 있다. 접촉/소자 변동의 배타적 원인 표지를 관측하지 않으면 둘을 동시에 추정할 수 없다. 더욱이 실제 latent bad fraction $\pi=P(D=B)$와 bad에서의 false-pass 확률 $s=P(Y=P|D=B)$까지 모르면 최초 불합격률은

$$
P(Y=F)=(1-\pi)f+\pi(1-s).
$$

따라서 관측 FAIL rate만으로 intrinsic yield와 contact false reject를 분해하는 것은 불가능하다. 위 식은 조건부 확률의 합 규칙에서 직접 유도했으며 수치는 합성 예제다. 대안 원인이 실제 존재하는 근거: https://doi.org/10.1109/IEDM.2005.1609436 ; https://doi.org/10.1109/IRPS.2015.7112759 .

더 강한 반례: 두 상태 G/B가 각각 PASS/FAIL을 방출하는 HMM에서 같은 초기 확률과 전이 행렬을 가진 (가) 접촉 상태, (나) 다이 내부 margin 상태는 PASS/FAIL 열의 분포가 완전히 같다. 관측 likelihood의 향상은 상태의 물리적 의미를 증명하지 못한다. Rabiner, Proceedings of IEEE 1989, HMM의 likelihood 계산 원리(기존 보고서와 겹치는 수학적 근거): https://doi.org/10.1109/5.18626 . contact CRES를 함께 넣어도 측정량이 DUT 내부 저항에 의존하거나 같은 온도가 CRES와 전기 margin을 동시에 움직이면 원인 독립성이 보장되지 않는다.

### 2.3 재검으로 수율은 상승해도 실제 품질은 하락할 수 있다

[관행] S. C. Horng, S. Y. Lin, M. H. Cheng, F. Y. Yang, C. H. Liu, W. Y. Lee, C. H. Tsai, 2003 IEEE/SEMI Advanced Manufacturing Conference, Reducing the Overkills and Retests in Wafer Testing Process, p. 286 이하. 대만 반도체사의 검사 절차 사례에서 두 번 검사 중 한 번만 양호여도 양호로 처리하는 규칙과 retest 비용 최적화가 논의된다. 연구 적용은 실제 제품 bin의 평균에 기반한 최적화이고, 독립 FA로 개별 die를 검증한 접촉 실험은 아니다. https://ir.lib.nycu.edu.tw/bitstream/11536/18433/1/000182993100049.pdf ; 저자 서지 https://pure.lib.cgu.edu.tw/en/publications/reducing-the-overkills-and-retests-in-wafer-testing-process-2/

[확립/수학적 반례] 동일 조건에서 시도 간 조건부 독립이며 최대 $m$회 시도 중 한 번이라도 PASS하면 release하는 경우, 참조 양품의 최초 false-fail 확률 $f$와 참조 불량의 최초 false-pass 확률 $s$에 대하여

$$
FR_m=f^m,\qquad FP_m=1-(1-s)^m,
$$
$$
Y_{\rm obs,m}=(1-\pi)(1-f^m)+\pi FP_m,
\quad
DL_{\rm out,m}=\frac{\pi FP_m}{Y_{\rm obs,m}}.
$$

$FR_m$은 전체 참조 양품 중 최종 reject, $FP_m$은 전체 참조 불량 중 release, $Y_{\rm obs,m}$은 전체 투입 다이 중 release, $DL_{\rm out,m}$은 전체 release 다이 중 실제 불량 비율이다. 모두 무차원이며 ppm은 $10^6$을 곱한다. 위 관계는 이항 독립 가정으로부터 직접 유도된다. 완전한 시험에서는 $s=0$이므로 재검에 따른 escape 증가가 없지만 $s>0$이면 $FP_m$은 증가한다. $DL_{\rm out,m}$의 방향은 분자와 분모 모두의 변화에 따르므로 보편적으로 단정하지 않는다.

**합성 스트레스 테스트**: $\pi=0.02,f=0.10,s=0.005$를 임의로 놓는다(실측 또는 산업 평균이 아님).

| 최대 검사 횟수 $m$ | 양품 reject (FR) | 불량 release (FP) | 관측 release yield | release 중 실제 불량 (DL) |
|---:|---:|---:|---:|---:|
| 1 | 10% | 0.5% | 88.21% | 약 113 ppm |
| 2 | 1% | 0.9975% | 97.03995% | 약 206 ppm |
| 3 | 0.1% | 1.4925125% | 97.93185025% | 약 305 ppm |

즉 시뮬레이터가 관측 수율만 최적화하면 나쁜 출하 정책을 선택할 수 있다. 표는 위 정의로 계산했다. 반대로 모든 시도가 동일한 결과로 완전 상관되어 있으면 $FR_m=f,FP_m=s$이고 추가 검사로 얻는 분류 개선은 없다. 어느 경우도 실제 wafer 값으로 전이하지 않는다.

[제안] retest recovery metric $N_{F\to P}/N_{F,\rm retested}$는 재검한 최초 fail을 분모로 한다. 이것을 $P(D=G|F\to P)$ 또는 전체 true-good false reject와 등치하지 않는다. 최초 pass의 참조 표본도 반드시 포함한다. 회복율 향상만 보고하는 정책 연구에는 선택편향이 있음을 검사한다. 근거: 위 Horng et al.의 정책 구조와 JCGM 106:2012 적합 판정 위험 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

### 2.4 상관이 존재할 때 iid/1차 Markov 모델의 실패

[확립/수학적 유도] good die에서 fail이 직전 contact-bad 상태와 일치한다고 가정하고 $b=P(C_1=B),q=P(C_{k+1}=G|C_k=B)$라면 모든 $m$회 실패 확률은 $b(1-q)^{m-1}$이다. $q$가 실제 접촉마다 바뀌는 경우에는 조건부 전이 확률들의 곱이며, 청소·soak·die 교체가 전이를 바꾸므로 고정 $q$가 아닐 수 있다. $b=0.1,q=0.1,m=3$인 가상의 경우 8.1%가 남지만 iid $f=0.1$ 모델은 0.1%를 예측한다. 이 차이는 81배이며 문헌 측정값이 아니다.

카드 집단별 회복확률 $q_g$가 다른 경우 $E[b_g(1-q_g)^{m-1}]$를 사용해야 한다. 예를 들어 동일한 $b$와 $m\ge3$라면 볼록성에 의해 $E[(1-q_g)^{m-1}]\ge(1-E[q_g])^{m-1}$이므로 평균 회복률만으로 장기 불량 꼬리를 축소할 수 있다. 이는 Jensen 부등식의 직접 적용이다. 실제 이질성에 대한 근거는 아래 JEM의 팁 비교 및 imec의 분포 차이이며 특정 Markov 계수의 측정 자료는 아니다. https://www.swtest.org/swtw_library/1999proc/PDF/S26_JEM.pdf ; https://www.swtestasia.org/2024proc/pdf/F04_03_GAVRILOV_SWTestAsia2024.pdf

[제안] $C$ 상태별 run length가 기하 분포를 따르는지, 잔차가 TD 수/soak/pin/site와 연관되는지 검정한다. 독립 contact 라벨이 없는 상태에서 state duration 자체를 물리 dwell time으로 해석하지 않는다. 검증 결과에 따라 duration-dependent hazard 또는 card random effect를 넣되 단순 기준모델보다 개선하지 못하면 복잡도를 늘리지 않는다. 보편적인 $p,q$ 범위와 분해에 충분한 공개 joint dataset: not found.

## 3. (c) 접촉 물리의 반례와 계수 전이의 위험

### 3.1 반대 사례: TD가 증가해도 CRES가 늘지 않을 수 있다

[실측, 기업 워크숍] Joe Mai(JEM America), J-probe System, SWTW 1999, slides 7–9. Al-Cu wafer 88°C, OD 50 µm, force current 50 mA, probe 지름 250 µm, beam 4.5 mm, no cleaning 조건에서 flat tip과 full-radius tip을 비교했다. flat tip의 산포와 높은 저항이 증가하는 모습과 달리 full-radius tip의 약 10,000 TD 비교 그림 및 50,000 TD까지의 그림은 저항이 낮게 유지되는 모습을 보인다. 팁 형상·재료가 함께 바뀐 사례이므로 형상 하나만의 인과 추정은 불가하다. 수치 곡선의 원본 데이터·시험기 uncertainty·독립 양품 라벨 not found. https://www.swtest.org/swtw_library/1999proc/PDF/S26_JEM.pdf#page=7 ; https://www.swtest.org/swtw_library/1999proc/PDF/S26_JEM.pdf#page=8 ; https://www.swtest.org/swtw_library/1999proc/PDF/S26_JEM.pdf#page=9

[실측/저자 해석] Dong Il Kim(AMST), 2003 SWTW, §5-3. Al pad 같은 위치에 열 번씩 닿으며 20,000 TD 및 청소 이후 추가 반복을 조사했다. 저자는 TD와 CRES 사이 뚜렷한 관계가 없다고 해석했다. 청소 주기가 고정되지 않았으므로 이것은 무세정 wear 실험이나 정식 통계적 등가성 시험이 아니다. https://www.swtest.org/swtw_library/2003proc/PDF/S05_04_Kim.pdf

| 추가 TD | 0 | 500 | 1000 | 1500 |
|---:|---:|---:|---:|---:|
| mean 경로 저항 (Ω로 해석, 원 슬라이드 §5-3 표의 단위 표기 불명확) | 3.31 | 3.12 | 3.14 | 3.13 |

최초와 마지막 보고 평균의 차이는 -0.18(약 -5.4%)이다. 이는 측정 순서에 따른 관측 차이일 뿐 청소 효과의 무편향 추정이 아니다. 데이터의 정확한 단위 및 uncertainty 확인은 not found. 보편적 계수로 쓰지 않는다.

[실측] Koelmans, Lin, Wang, Huang, Hepp, Colangelo, Schürch, 2023 SWTest Asia, 3D microprinted probes for testing at sub 20 µm pitch, slides 11–13. Au-sputtered wafer를 사용한 다른 probe에서 반복 후 force-OD와 R-OD 관계를 비교했고, 평균 CRES의 비단조적 변동과 마모를 함께 보고했다. slide 12는 12개 probe 평균(OD 30 µm)을 그렸으며 error bar의 계측 불확도 정의는 not found. prototype을 기존 대면적 Al pad 제품에 옮겨 쓰지 않는다. https://www.swtestasia.org/SWTestAsia_2023_eProceedings/PDF/F04_01_KOELMANS_SWTestAsia2023.pdf#page=11 ; https://www.swtestasia.org/SWTestAsia_2023_eProceedings/PDF/F04_01_KOELMANS_SWTestAsia2023.pdf#page=12

[제안] 독립 계측 전에는 $\partial R/\partial n_{\rm TD}>0$을 hard constraint로 넣지 않는다. 후보로 wear/contamination/cleaning 변수를 둘 수 있지만 음·양·0의 관측 변화가 모두 가능하도록 한다. JEM/AMST 사례는 기존 Liu et al. 연구(2007, Microelectronics Reliability, https://doi.org/10.1016/j.microrel.2006.07.091 )를 무효화하는 독립 동일조건 복제가 아니라 **다른 재료·구조·환경에서의 일반화 반례**다.

### 3.2 오버트래블을 높이는 레버는 실제 OD를 보장하지 않는다

[실측] P. Dastmalchi, J. Heitzer, C. Harker, Advancing Probe Card Parallelism for SOC Devices, SWTest 2022, slides 18–19. Full-wafer ~20,000개 probe, Advantest V93K DD, TSK Accretech UF3000 EX-e 구성에서 프로그램 OD 160 µm가 권장 실제 OD 약 70 µm와 대응했다. 비율 약 44%다. 저자들은 해당 지점 부근에서 비율이 선형이라고 보고했지 모든 OD·pin count·장비에 일정하다고 하지 않았다. https://www.swtest.org/library/2022proc/pdf/M03_03_Dastmalchi_SWTest_2022F.pdf#page=19

[제안/기계적 축약] 핀 배열 하중으로 시스템이 변형되는 작은 변위 영역의 후보식:

$$
o_{p,k}=\max(0,o_{\rm cmd,k}-d_z(k)-h_p-\delta_{\rm sys,k}),\quad
F_{p,k}=K_p o_{p,k},\quad
\delta_{\rm sys,k}=C_{\rm sys}\sum_p F_{p,k}.
$$

$o,d_z,h_p,\delta$ [m], $F_p$ [N], $K_p$ [N/m], $C_{\rm sys}$ [m/N]. $h_p$는 기준 접촉 높이 대비 핀별 간극, $d_z$는 열/시간에 따른 간극 변화(증가 방향 양), $\delta_{\rm sys}$는 양의 탄성 변형으로 정의한다. 같은 높이·강성 $K$인 $N$개 핀이 모두 접촉하고 열편차가 0이면 $o_{\rm act}/o_{\rm cmd}=1/(1+C_{\rm sys}NK)$가 된다. 관측 비율 하나는 곱 $C_{\rm sys}NK$만 제한하며 각각의 계수를 식별하지 못한다. nonlinear buckling, plasticity, 히스테리시스, 불균일 platen은 별도 시험 필요. 위 모델은 해당 SWTest 관측을 설명할 가설이며 저자들의 검증된 보편식이 아니다.

### 3.3 척 온도는 열이력이 아니다

[실측] 같은 Dastmalchi et al. slide 18: room→150°C, noncontact soak 50 min와 contact soak 15 min 뒤 Z-height movement 58 µm, chuck을 카드에서 1분 떼어 놓은 뒤 2 µm movement; room→-40°C의 경우 각각 soak 80 min 및 20 min, 31 µm 및 1 µm movement. 이는 해당 prober/card 실험의 보고된 변위 크기이며 부호·동특성 시간상수의 독립값은 not found. https://www.swtest.org/library/2022proc/pdf/M03_03_Dastmalchi_SWTest_2022F.pdf#page=18

[실측] S. Usai, E. Bertarelli, Probe to Pad Alignment Improvement over Wide Temperature Range, SWTest 2021, slides 3–4, 28. wafer와 card 열적응 시계가 다르고 큰 array에서 thermal expansion mismatch가 정렬을 바꾼다. 해당 자동차 제품의 카드 구조 변경으로 +150°C에서 corner DUT 평균 probe-mark shift 개선 8–9 µm(88% 감소), -45°C에서 2–5 µm(70% 감소)를 보고했다. 이는 해당 적용 사례이지 보편적인 온도 보정치가 아니다. https://www.swtest.org/library/2021proc/pdf/w03_03_bertarelli_swtest_2021.pdf#page=3 ; https://www.swtest.org/library/2021proc/pdf/w03_03_bertarelli_swtest_2021.pdf#page=28

[제안] lumped thermal state의 최소 형태는

$$
T_{c,k+1}=T_{\rm eq,k}+(T_{c,k}-T_{\rm eq,k})e^{-\Delta t/\tau_c},\qquad
d_z=d_0+\gamma_z(T_c-T_0),
$$
$$
\Delta x=x[\alpha_w(T_w-T_0)-\alpha_c(T_c-T_0)]+\delta_{x0}.
$$

$T_c$ card 대표온도, $T_w$ wafer 온도, $T_{\rm eq}$ 경계에 따른 평형온도 [K], $\tau_c,\Delta t$ [s], $\gamma_z$ [m/K], $\alpha$ [1/K], $x,\Delta x,d_0,\delta_{x0}$ [m]. 균일한 열팽창/고정 배열 중심 가정 아래의 후보식이다. 같은 척 온도에서도 $T_c$가 다르면 오정렬과 OD가 달라진다. 실제 prober에 대한 $\tau_c,\gamma_z,\alpha_c$ 범위 not found. 복합 stack/비등방성, 국부 열, 움직이는 chuck에 의해 하나의 시간상수로 부족하면 다중 상태를 쓰거나 전이 구간을 OOD 처리한다. 근거: 위 두 열 실험. Tektronix Probe Card Tutorial의 high-temperature section도 긴 soak만으로 모든 열 문제를 제거하지 못함을 지적한다. https://www.tek.com/en/documents/whitepaper/probe-card-tutorial

### 3.4 가장 강한 실패 사례: 패드 균열과 접촉 안정성의 목적 충돌

[실측] Gunther Boehm, Jory Twitchell, Matthias Schnaithmann, A Real Life Pad Crack Study, SW Test Workshop 2018, slide 6. 민감한 test vehicle에 연속 20 TD를 가한 초기 qualification에서 표준 production setting은 20/20 die, soft touch 설정 1은 10/20 die, 설정 2는 18/20 die에 pad cracking이 있었다. 분모는 die이며 패드 개수나 일반 제품의 불량률이 아니다. https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=6

[실측/무효 결과] 후속 factorial 실험(slides 10–20)은 tip shape, head force/scrub, TD 및 speed를 바꿨다. 동일 실험의 12/20 TD 효과는 작았고 속도 설정 차이의 효과가 관찰되지 않았다. 저자는 가속도 센서로 두 prober setting의 Z 움직임이 거의 같았음을 조사했다. 즉 '속도를 조절했으나 실제 원인 변수를 조절하지 못한' null 사례다. 또한 rounded tip의 효과는 head 구조에 따라 달랐다. p-value, effect CI, 독립 반복 연구 not found. https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=18 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=20

[실측] 같은 연구 slide 21의 전기 실험: bare Al wafer, cone tips, TEL full speed, OD 85 µm, 2 V/20 mA 표기, 100 TD 간격 online cleaning, 그림은 0–1,000 TD이다. 2 V를 실제 항상 측정된 contact 전압으로 해석하지 않는다. 원 슬라이드 그림에 표기된 통계는 다음과 같다.

| head | CRES 평균 Ω | 표준편차 Ω | 최대 Ω | 최소 Ω |
|---|---:|---:|---:|---:|
| low force | 3.0 | 0.3 | 6.6 | 2.5 |
| no scrub | 2.6 | 0.1 | 3.2 | 2.4 |
| low scrub | 2.6 | 0.1 | 3.4 | 2.4 |

출처(그림 이미지 직접 확인): https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=21 . 표준편차는 해당 관측 산포이지 instrument uncertainty가 아니다. 원시 pin별 측정 CSV, 각 trace 표본 수와 계측 uncertainty not found. 저하된 힘은 손상 억제에 도움이 될 수 있지만 이 전기 실험에서는 CRES의 평균 및 산포를 악화시켰다. 동일 다이에서 두 결과가 paired된 것은 아니다.

[실측/재시험] slide 24–25: 같은 S-Type low scrub card, TEL P8XL의 Z motor driver를 변경한 재qualification에서 OD 70/85/100 µm × TD 8/12/20의 9조건 모두 검사한 패드의 ILD cracking 비율 0%였다. 슬라이드의 'pads inspected 100%'는 검사 커버리지이며 표본 패드 수 100개라는 뜻이 아니다. 실제 패드 개수 not found. slide 28은 온도·다른 pad·수명 등의 후속 과제를 명시했다. 이 결과는 구동부를 바꾼 **조건부 비재현**이지 원래 실험의 오류나 모든 높은 OD의 안전성을 입증하지 않는다. https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=24 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=25 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=28

[실측/다른 null] R. Robertazzi, IBM Research, Test and Measurement Challenges for 3D IC Development, IEEE SW Test Workshop 2012, slide 16. 특정 full pad stack에서 100 sites, 약 10,000 probe/pad touchdowns, 1 V leakage test를 보고하며 실패 및 조사한 단면의 균열이 관측되지 않았다고 기술한다. 단위 site 및 반복 접촉은 독립 Bernoulli 10,000개가 아니고 leakage 판정은 장기 패키지 신뢰성을 보장하지 않는다. https://www.swtest.org/swtw_library/2012proc/PDF/S07_03_Robertazzi_SWTW2012.pdf#page=16

[확립/통계적 한계] $n$개의 서로 독립이고 동일한 Bernoulli 표본에서 0건이면 단측 95% exact upper bound는 $1-0.05^{1/n}$이다. 이는 $(1-p)^n=0.05$의 역산이다. 이 식에 위 Robertazzi TD 수를 그대로 넣거나 Boehm의 100% coverage를 $n=100$으로 사용하는 것은 금지한다. 독립 표본 단위·개수·clustering이 미확정이기 때문이다.

[제안] probe adapter는 contact recovery와 physical damage를 별개 상태로 보존해야 한다. 현 시점에서 damage hazard의 보편값, 단일 안전 OD 임계, 균열→최종 전기 불량 전이율은 not found. 접촉 개선 레버가 실제 손상을 늘릴 수 있는 경우, 양품 회복으로 얻는 이득보다 새 결함의 비용 및 품질 위험이 클 수 있다.

### 3.5 계수/조건 레지스트리 — 서로 섞으면 안 되는 숫자

아래 범위는 서로 다른 시험의 조건/관측이다. 보편 parameter prior나 허용 운전 범위가 아니다.

| 공개 근거 | 보고 수치 및 조건 | 독립적으로 제한할 수 있는 값 | 금지되는 전이 / 원문 |
|---|---|---|---|
| JEM, 1999 | 88°C, 50 µm, 50 mA, Al-Cu, flat/full-radius tip, 무세정, 비교 약 10k TD 및 장기 50k TD 그림 | 접촉 안정성의 팁별 차이 | 절대 cleaning interval 일반화 금지. https://www.swtest.org/swtw_library/1999proc/PDF/S26_JEM.pdf |
| AMST, 2003 | 0–1500 추가 TD; 경로 저항 평균 3.12–3.31(Ω 추정), 청소 이력 존재 | 해당 경로의 관측 범위 | 핀당 저항·통계적 등가성 계수 아님. https://www.swtest.org/swtw_library/2003proc/PDF/S05_04_Kim.pdf |
| Liu, Shih, Zheng, IEEE Transactions on Components and Packaging Technologies 31(1), 2008, 196–203 | W, ReW, BeCu tensile test 실온–150°C, 하중속도 약 4 mm/min | 재료별 thermomechanical 시험 범위 | 저항·힘·마모 회귀계수 전문 공개 not found(초록만 확인). https://doi.org/10.1109/TCAPT.2008.916856 ; https://researchoutput.ncku.edu.tw/en/publications/an-investigation-of-wafer-probe-needles-mechanical-properties-and/ |
| Koelmans et al., 2023 | Au sputtered wafer, 30 µm OD CRES 12 probe 평균; tip wear 250k TD에서 10 µm 미만 보고 | 특정 prototype의 수명 관측 | 표준편차/계측 uncertainty 구별 필요, Al pad 전이 금지. https://www.swtestasia.org/SWTestAsia_2023_eProceedings/PDF/F04_01_KOELMANS_SWTestAsia2023.pdf#page=12 |
| Dastmalchi et al., 2022 | 실제 OD 70 / 명령 160 µm; 열 실험 -40, 150°C | 시스템 결합 보정점 | pin count/장비 변경 시 재보정. https://www.swtest.org/library/2022proc/pdf/M03_03_Dastmalchi_SWTest_2022F.pdf#page=19 |
| Boehm et al., 2018 | 85 µm OD에서 3.0±0.3 / 2.6±0.1 Ω(평균±관측 SD); 70–100 µm OD 및 8–20 TD 손상 재qualification | 별도 CRES와 손상 조건 | 전체 안전 영역 아님. https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=21 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=25 |
| Toh et al., IEDM 2009 | 45 nm SRAM, 60 Hz, Kelvin, write Vmin RTS 영향 통계 추정 50 mV 미만 | 다이 intrinsic margin 측정 필요성 | CRES 전이확률로 변환 금지. https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf |

[실측/산업 관행] Anton Gavrilov(imec), SWTest Asia 2024, Improvement of Probe-to-Wafer Contact Resistance for Inline Automated Testing for Different Technologies, slide 16. old/new card에 대해 CRES 중앙값 2.06/1.10 Ω, 99.5분위수 51.92/7.48 Ω, N=114,360/630,042 measured points를 보고했다. 관측수와 모집단이 다르며 동일 die의 paired raw data가 아니므로 차이를 순수 card 인과효과나 감소한 false-fail 확률로 바꾸면 안 된다. 저자도 동일 wafer 유형의 충분한 통계 및 여러 BEOL용 청소 전략을 열린 과제로 명시했다(slide 17). https://www.swtestasia.org/2024proc/pdf/F04_03_GAVRILOV_SWTestAsia2024.pdf#page=16 ; https://www.swtestasia.org/2024proc/pdf/F04_03_GAVRILOV_SWTestAsia2024.pdf#page=17

## 4. 표준을 오용하는 사례와 운전 영역의 기각

| 권위 근거 | 올바른 역할 | 이 연구에서 해서는 안 되는 해석 |
|---|---|---|
| Tektronix Probe Card Tutorial, https://www.tek.com/en/documents/whitepaper/probe-card-tutorial | 제조사 실무 설명, OD/planarity/thermal/RF 조건 | 기재된 관행 25–76 µm를 모든 카드의 인증된 안전영역으로 사용 |
| CMC Microsystems Probing Issues, https://account.cmc.ca/en/WhatWeOffer/Support/Documents/UserGuides/HiSpeedTestGuide/2_PlanningConducting/2_5_WaferProbing/WaferProbing_ChapterHolder/2_5_5_ProbingIssues.aspx | probe 연결·재료·repeatability 문제 설명 | clean pad의 접촉 저항 예를 오염된 생산 array의 불변 상수로 사용 |
| ASTM B539, https://store.astm.org/standards/b539 | 정적 electrical connection 저항 시험법의 범위(공개 설명) | dynamic wafer-probe false reject 확률표로 사용 |
| JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012, https://www.bipm.org/en/doi/10.59161/JCGM106-2012 | 계측 불확도 및 적합성 위험 판단 | 표준이 제품의 허용 ppm·OD·모델 오차를 자동 제공한다고 주장 |
| AEC-Q001 Rev-D, 2011, Guidelines for Part Average Testing, §1, https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf | 제품별 전기 관측 분포에 따른 outlier screening 지침, packaged/unpackaged 대상 | outlier = contact 불량 또는 마지막 PASS = known-good이라고 해석 |

AEC 공식 사이트 직접 접근은 timeout, 위 문서는 발행기관 원문 사본의 공개 검색 내용만 확인했다. PAT 적용 자체가 개별 다이의 독립 truth 라벨이 아니다. ASTM 전문 및 wafer-probe 전용 보편 CRES/TD/escape 표준은 not found. 표준과 업체 가이드는 연구용 증거의 질을 구분한다.

[제안] 아래 중 하나라도 위배되면 기본 모델의 자동 제어를 중단하고 OOD 또는 unresolved를 반환한다.

- 실제 OD/힘/온도/정렬이 보정 영역에서 벗어남, 기계 TD와 실제 전기 sampling의 관계가 불명확함.
- contact diagnostic 이전/이후에 전류 또는 전압으로 접촉 상태를 바꿈, compliance/open 관측값을 유효 저항으로 잘못 기록함.
- 재검 후에도 같은 bit/test number가 계속 또는 간헐적으로 실패하고 contact reference는 정상임.
- 제품 및 pad stack, card/needle, site, tip geometry, cleaning media, driver version 또는 test program이 변경됨.
- 저항성 측정으로 설명되지 않는 고주파 신호 또는 thermal/current-induced transient, pad 손상 증거가 등장함.
- 더 높은 CRES와 실제 test error의 관측 관계가 독립 검증에서 유효하지 않음.

근거: https://www.tek.com/en/documents/whitepaper/probe-card-tutorial ; https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf ; https://www.swtest.org/library/2022proc/pdf/M03_03_Dastmalchi_SWTest_2022F.pdf . 각 제품의 구체적 cut-off는 not found.

## 5. (d) 공개 반복 데이터의 증거 감사를 먼저 한다

| 새로운 후보 자료(일반 보고서 A/B/C와 다른 출처) | 원자료 위치·관측 단위 | 독립 판정 및 uncertainty | 가능한 검증 |
|---|---|---|---|
| JEM 1999 | slides 7–9, CRES vs TD 그래프, 팁 비교. https://www.swtest.org/swtw_library/1999proc/PDF/S26_JEM.pdf#page=7 | independent final die classification: not found; CSV·instrument uncertainty not found | 단조 열화 가설의 외부 반례, 그림 수준 |
| AMST 2003 | §5-3 Cleaning (Cres change) 표, 경로 저항 집계. https://www.swtest.org/swtw_library/2003proc/PDF/S05_04_Kim.pdf | 동일 die의 전기 라벨·계측 불확도 not found | 증가 방향의 외부 검토; cleaning confound |
| Boehm 2018 | slide 21, 약 1000 TD CRES traces/요약; slide 6, 25, 별도 etch/ILD 결과. https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=21 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=25 | 손상 판정은 별도의 물리 검사이지만 동일 pin/die의 독립 전기 최종 라벨 아님. 원시 join key, uncertainty not found | 힘과 손상 간의 trade-off 및 Z-driver 반례, 각각의 하위모델 |
| Robertazzi 2012 | slide 16, leakage 및 단면. https://www.swtest.org/swtw_library/2012proc/PDF/S07_03_Robertazzi_SWTW2012.pdf#page=16 | 단면 물리 관찰, die classification not found; 독립 표본 수/uncertainty not found | 특정 stack의 손상 기각 사례 |
| Agostinelli 2005 | Figs. 1, 2, 7, 8, Vmin 변동 및 스펙트럼. https://scispace.com/pdf/erratic-fluctuations-of-sram-cache-vmin-at-the-90nm-process-9pm6d5nvy3.pdf | 소자 메커니즘 연구, 실제 re-touch history 및 CRES 라벨 not found | contact-only 원인 해석 기각 |
| Toh 2009 | Figs. 1–5, RTS, 관측 방식 비교, 이후 Vmin 분석. https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf | Kelvin/60 Hz 조건 명시; per-die repeated TD 및 instrument uncertainty not found | 소자 관측 모델, 시간창 효과의 반증 |
| imec 2024 | slide 16, old/new card 분포 및 분위수. https://www.swtestasia.org/2024proc/pdf/F04_03_GAVRILOV_SWTestAsia2024.pdf#page=16 | 같은 die pairing과 truth 라벨, uncertainty not found | 꼬리 분포 비교, 모집단 혼합 주의 |
| Horng et al. 2003 | pp. 286–, bin 기반 retest procedure와 최적화. https://ir.lib.nycu.edu.tw/bitstream/11536/18433/1/000182993100049.pdf | 개별 die independently labeled repeated touchdown, 장비 uncertainty not found | 정책의 분모·선택편향 확인 |

**요청 (d)의 완전한 충족 여부: not found.** 시간 순서, die ID, 실제 TD, CRES/OD/temperature, 시도별 시험 결과, 다른 방법으로 확정한 최종 die truth, instrument uncertainty가 하나의 공개 연결 자료에 있는 것을 확인하지 못했다. 기존 일반 조사와 일치하는 공백이지만 새 자료의 독립 손상 판정 및 소자 자체 변동은 추가적인 반증 근거다. 직접 이미지 확인은 Boehm 2018의 slides 21, 25, Hunter 2016의 slide 11, Toh 2009의 첫 페이지에서 성공했으며 다른 PDF는 screenshot 요청에 cache miss/오류가 발생한 경우 텍스트/도표 설명을 사용했다. 원시 그림을 보지 못한 경우 세밀한 픽셀 판독이나 계수 추정은 하지 않았다.

독립 학술 그룹의 동일 장비/동일 card/동일 die/동일 조건 재현 실패를 보고한 peer-reviewed 논문: not found. 여기서 '재현 실패'는 Boehm 연구 내 설정/하드웨어를 변경한 조건부 재시험과 동일 물리 설명에 대한 반례를 뜻하며, formal replication failure와는 구별한다. 공개적인 제조사의 부적절한 retest 사례의 유병률·검증된 전체 공정률 역시 not found.

## 6. (e) held-out 검증은 기존 자료의 정답을 다시 맞히는 일이 아니다

### 6.1 공개 반례를 이용한 사전 등록용 과제 (실행 아님)

[제안] Boehm 2018 slide 21의 세 head 중 두 head를 학습에 사용하고 나머지 한 head의 데이터를 독립 담당자가 숨기는 시험을 설계할 수 있다. 하지만 이 보고서는 이미 세 head의 통계를 열람했으므로 해당 그림은 현재 연구자의 blind holdout이 아니다. 공개 숫자를 맞추도록 조정한 뒤 검증 성과라고 기록하지 않는다. 다음 신규 수집에서 동일 조건을 반복하거나 다른 lab/card/lot을 holdout한다. 입력은 cone tip, bare Al, 85 µm OD, 2V/20mA, full speed, 100 TD cleaning 간격, 1,000 TD 순서 및 head 종류이다. 출력은 경로 CRES 평균·산포·tail event 및 실제 손상 검사다. 원자료 위치: https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=21 . force curve, source-sense 경계, trace 수, 실제 시간·온도, 계측 불확도는 추가 확보가 필요하고 not found.

### 6.2 신규 실험 C1: 원인 식별용 교차 반증

[제안] 제품과 spec, 시험 프로그램, wafer/die 참조 계측을 먼저 잠근다. qualification된 OD 및 온도에서만 시험하고, 다이별 최대 touchdown 및 손상 검사 기준은 제품 담당자가 미리 승인한다. 아래 숫자는 실험 구조의 제안이며 장비 허용값이 아니다.

| arm | 입력 이력 | 예측 관측량 | 대안 가설의 예측 |
|---|---|---|---|
| A: contact 유지 | 최초 landing 뒤 동일 시험 3회(전기 재실행, lift 없음) | test별 margin 및 CRES, F/P 시퀀스 | 접촉이 안정되어도 intrinsic/tester 변동이 있으면 결과가 달라질 수 있음 |
| B: 재접촉 | 동일 test를 lift/recontact 3회 | CRES 분포·변화량, 반복 전이확률 | contact 문제라면 독립 contact 진단과 변화가 연결되어야 함 |
| C: 독립 경로 | 다른 승인 카드 또는 다른 계측 경로로 동일 spec 재시험 | 동일 die의 test/bit 재현과 참조 라벨 | 이상이 die를 따라가는지 card/site를 따라가는지 |
| D: 시간 대조 | 동일 실제 경과 시간, 바이어스/온도를 맞춘 sham 대기 후 시험 | margin 및 CRES 변화 | 단순 시간 회복/thermal settling과 물리 lift 효과 분리 |
| E: 손상 대조 | 승인된 반복 TD 범위, 독립 microscopy/전기 참조 | pad damage 및 downstream 불량 변화 | 접촉 개선과 실제 손상 발생을 구별 |

실제 도착순서/설비 온도/청소/TD/force를 동일하게 맞추되 treatment가 변화시키는 경로 자체를 사후 회귀에서 무조건 제거하지 않는다. 가능한 경우 A/B 순서를 무작위화하거나 matched dies를 사용하고, 반복 probing이 비가역적이면 순서 교차만으로 해결되지 않으므로 독립 matched pads/wafer를 배치한다. 참조검사도 불확실하고 자체가 손상을 일으킬 수 있으므로 독립성/시험 커버리지와 시간 순서를 기록한다. 참조 판정에서 discordant/missing은 unknown으로 유지한다. 원인 구분의 실험적 근거: https://doi.org/10.1109/IEDM.2005.1609436 ; https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf . 시험 설계는 이 보고서 제안이다.

반증해야 할 명제: 접촉 경로가 정상인 A에서도 불합격이 변하며 동일 bit가 C의 독립 경로에서도 변하면 contact-only 모델을 기각하거나 그 범위를 축소한다. B에서 CRES만 바뀌고 test outcome이 바뀌지 않으면 CRES→false failure link를 기각한다. E에서 damage가 발생하면 fixed truth 가정의 적용을 중지한다. 효과가 통계적으로 검출되지 않음과 효과가 허용 범위 안에 있음을 구별한다.

### 6.3 신규 실험 C2: 계수·이력을 고정한 외부 검증

[제안] 개발용 card/lot와 holdout card/lot를 물리적으로 구분한다. 같은 wafer의 무작위 die split은 공유 접촉/공정 이력으로 인해 독립성을 과장할 수 있으므로 primary split으로 사용하지 않는다. 모델 식, parameter hash, RNG, initial card age, reference protocol, sampling window, 제외 기준, 제품별 decision limits, 청소와 재검 정책 및 모든 지표의 오차 허용폭을 결과 열람 전에 잠근다. holdout은 신규 카드/wafer의 승인된 운전 범위 안에서 온도 안정화→기준 short→wafer TD→지정 청소→재접촉 및 idle→복귀 순서의 정확한 시간 이력을 입력한다. 해당 숫자와 일정은 실제 장비 qualification에 의해 정하며 공개 보편값은 not found.

후보 모델은 다음과 같이 단계별 경쟁한다(본 연구 제안). M0는 조건별 empirical iid 기준선; M1은 기존 G/B contact HMM; M2는 thermal/age/driver와 card-site random effect를 갖는 모델; M3는 별도 intrinsic marginal state 및 test emission; M4는 손상 상태 전이를 추가한다. M2~M4의 적합성을 입증하지 못하면 단순 M0/M1 또는 unknown을 반환한다. 반증에 충분하지 않은 데이터로 모델 수를 늘리면 latent label만 임의로 정해질 수 있다. HMM 수학 출처: https://doi.org/10.1109/5.18626 ; 물리적 대안 출처: https://www.swtest.org/library/2022proc/pdf/M03_03_Dastmalchi_SWTest_2022F.pdf ; https://doi.org/10.1109/IEDM.2005.1609436 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf .

### 6.4 지표, 허용오차 및 판정 계약

| 예측 대상 | metric / 단위·분모 | 사전 tolerance 설정 방법 |
|---|---|---|
| CRES 평균·tail | $\Delta\bar R$, $\Delta Q_{0.95}$ [Ω], 동일 경로와 유효 paired strata | 회로 전압 budget 또는 경로 저항 한계에서 허용 오차 배정 |
| contact-induced false reject | $100(\hat f_C-f_C)$ [pp], 독립 참조 good 및 원인 판정 가능 die; unknown 별도 | 허용 양품 손실 비용 및 원인 오분류 비용 |
| 전체 false reject | $100(\widehat{FR}-FR)$ [pp], 전체 독립 good | 양품 손실 예산 |
| 전체 false pass | $10^6(\widehat{FP}-FP)$ [ppm], 전체 독립 bad | escape 위험 상한, 출하 DL과 별도 |
| 전이·체류 | run survival 차이, lag correlation [무차원], 관측 조건별 연속 시퀀스 | 재검 정책에 중요한 최대 TD까지 제한 |
| 원인 분류 | $\mathrm{precision}_C=TP_C/(TP_C+FP_C)$; $\mathrm{recall}_C=TP_C/(TP_C+FN_C)$, 독립 원인 라벨 기준 | 잘못된 정비/recipe 변경 비용 |
| 실제 OD / 열이력 | MAE [µm], [K], 해당 관측 시간·pin/위치 | 실제 접촉 margin 및 정렬·계측 예산 |
| 손상 | $N_{\rm damaged}/N_{\rm inspected}$, 관측 대상 pad 또는 die를 고정 | 승인된 qualification 기준; 표본 수 별도 |
| 시험 비용 | $\hat t-t$ [s/wafer], 실제 TD 및 attempts [회/die] | throughput·원가 의사결정 허용폭 |

$Q_{0.95}$는 저항 분포의 95분위수, hats는 frozen 모델 예측, $TP_C$ 등은 contact 원인 분류의 confusion count이다. reference unknown을 양품이나 불량으로 임의 변환하지 않고 비율과 최악/최선 경계도 함께 보고한다. 표는 JCGM의 적합성 원리에 기반한 본 보고서의 판정 제안이다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM100-2008E .

허용오차 예시(가상의 계약이며 실측 표준 아님): 직렬 저항 경로의 허용 voltage error budget을 2 mV, 해당 시험의 worst-case current를 20 mA라고 승인했다면 $\tau_R=0.002/0.020=0.10$ Ω이다. 측정·표본·모델 불확도의 결합 표준값이 $u_\Delta$라면 보수적 등가성 판정 예는

$$
|\hat\theta-\theta_{\rm obs}|+k u_\Delta\le\tau_\theta.
$$

$k$와 신뢰수준, 복수 비교 보정은 사전 합의한다. $\theta$는 primary 지표로서 Ω, pp, ppm 등 단위를 고정한다. 규격 경계와 오차의 불확도가 겹치면 판정 불가로 한다. rare-event 표본이 적으면 escape zero의 상한으로 품질 위험을 판단한다. 개별 die 독립성을 가정할 수 없다면 lot/card cluster 수준의 interval 또는 반복 실험으로 대체한다.

원인별 reference가 없는 경우 대안 가설의 어느 쪽이 맞는지에 대한 accuracy를 보고할 수 없다. **검증 완료, 허용값 승인, 실제 holdout 실행 결과: not found / not executed.** 기존 공개 그림은 이미 관측되었으므로 calibration/sanity check용이다. 새 independent final classification 자료가 확보될 때까지 production policy 모델의 채택을 보류한다.

## 7. 이산시간 엔진에 반대 증거를 반영하는 최소 구조

[제안] 복잡한 contact FEM이나 모든 결함 모델을 구현할 필요는 없다. 다만 단순 contact 모델이 그 밖의 상태를 설명할 수 없음을 명시해야 한다.

$$
D_{i,k}=(D_{i,0},M_{i,k},H_{i,k}),\qquad
C_{p,k}\in\{G,B\},
$$
$$
y_{ij,k}=g_j(D_{i,k},T_w,V_{\rm bias},\text{pattern})+
h_j(R_{c,k},I_{j,k},\text{path})+b_{\rm tester,j,k}+\epsilon_{ij,k}.
$$

$D_{i,0}$는 입력 다이의 persistent defect/reference category, $M$은 intrinsic marginal/RTS 상태, $H$는 실제 손상 상태, $C$는 외부 접촉, $y_{ij,k}$는 die $i$의 test $j$의 관측량, $g_j,h_j,b,\epsilon$은 $y$와 같은 단위(V/A/s 등 test-specific). 이는 선형 가산 근사가 유효한 시험에서만 적용하고 다른 시험은 별도 emission/전기회로를 사용한다. $M$의 실제 전이계수와 damage hazard는 not found. 추정 근거 없이 엔진 기본값으로 삽입하지 않는다.

이산시간에서 physical touchdown·lift, same-contact measurement, 청소, thermal soak, tester restart, program change를 각각 event로 처리한다. 두 시도 사이 벽시계 시간 $\Delta t$가 변할 수 있으므로 TD 확률을 매 공장 tick에 적용하지 않는다. 시간이 원인인 상태는 $1-e^{-\lambda\Delta t}$ (상수 hazard $\lambda$ [s^-1]인 사건의 해당 구간 발생확률)와 같은 시간 기반 전이를 검토하되 $\lambda$ 독립값이 없으면 OOD 또는 sensitivity fixture로 제한한다. 유일한 임계 event가 여러 tick에 걸쳐 반복 과금되거나 카운트되지 않게 한다. 근거: 위 thermal/RTS 시계 차이와 physical TD 구분 자료. https://www.swtest.org/library/2021proc/pdf/w03_03_bertarelli_swtest_2021.pdf ; https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf ; https://patents.google.com/patent/US9347979B2/en

**TAKT/AMS에 대한 반증용 합성 fixture**(공개 실측 아님): 동일한 관측 F,P,F,P를 두 시나리오에서 생성한다. 첫 시나리오는 good die와 나쁜 contact state 교대, 둘째는 정상 contact와 die 내부 margin state 교대다. 별도 contact coupon/독립 참조 정보가 제거된 실험에서 AMS가 두 원인을 정확히 단정하면 오히려 정보 누설 또는 hard-coded 우선순위를 의심한다. 진단 정보가 주어졌을 때만 원인 및 레버가 갈라져야 한다. 세 번째 fixture는 card force를 증가시켜 CRES를 낮추지만 pad damage가 누적되는 상황이고, 네 번째는 동일 OD 명령에도 driver/thermal state가 달라지도록 한다. 실제 물리 자료 검증과 이 합성 테스트는 서로 다른 성숙도 항목이다.

레버 판정은 관측 yield 상승뿐 아니라 independently labeled escape, damage, hold, test time 및 원가를 동시에 점검한다. 정비/clean/recontact가 물리적으로 회복시킨 것은 contact이지 intrinsic defect가 아니다. reference unknown 영역에서는 원인 확정과 생산 제어 최적화를 보류하고 계측/검증 요청을 내보낸다. 출처: https://doi.org/10.1109/IEDM.2005.1609436 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

## 8. 검색·접근 제약 및 최종 판정

검색 경로는 wafer probe intermittent contact, retest escapes/overkill, pad crack qualification, negative/no-effect, contact resistance versus touchdown, thermal soak/probe alignment/AOT-POT, SRAM Vmin RTS, independent reference/uncertainty 등의 조합을 사용했다. IEEE/저자 기관의 논문 원문, SWTest 기업 공동실험 원문, 계측 기관/제조사 설명을 중심으로 확인했다. 일반 보고서와 중복된 문헌은 수학 및 계측 정의/비교가 필요한 소수에 제한했다. 별도 guardband 논문 후보의 MDPI 원문 접근은 429, PMC 접속은 CAPTCHA가 발생해 그 논문들의 수치를 결론에 사용하지 않았다. Liu 2008은 공개 초록 및 기관 서지까지만 확인했다. AEC 공식 접근 timeout 및 일부 PDF screenshot 실패는 앞 절에 기재했다. 이번 검색은 체계적 메타분석 또는 독립 실험의 수행이 아니다.

| 증거 공백 | 판정 및 영향 |
|---|---|
| 독립 그룹의 엄격한 same-condition replication failure | not found; 조건부 반례로만 기술 |
| 완전한 repeated touchdown raw table + independent final electrical truth + uncertainty | not found; 전체 모델 실측 검증 불가 |
| contact-only 원인의 실제 false reject/false pass 계수 범위 | not found; synthetic default만 허용 |
| 측정 대역폭과 실제 intermittent contact dwell time 분포 | not found; tick hazard 외삽 금지 |
| pad damage→장기 패키지 결함의 제품별 전이계수 | not found; 품질 safety gate 별도 |
| 실제 승인 tolerance 및 blind 결과 | not found / not executed; validation 보류 |

종합 판정: 외부 접촉 문제를 모델링하는 것 자체는 타당한 후보지만 반례를 통과하는 원인 추론에는 데이터가 부족하다. 가장 큰 위험은 상태 수의 부족보다 **비독립 라벨, 접촉과 다이 자체의 불식별성, 실제 입력과 명령값의 혼동, 그리고 측정 개선과 실제 재료 손상의 혼동**이다. 소자 RTS와 손상 연구가 이 한계를 뒷받침하고, 조건별 CRES 자료는 보편 열화식을 부정할 수 있다. 모든 신뢰도 숫자는 해당 실험의 모집단과 단위에 묶어 저장한다.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 출처

| ID | 기존 대비 변경 권고 | 근거 URL |
|---|---|---|
| S119-C01 | FAIL→PASS 및 HMM latent state를 contact truth로 자동 승격 금지; intrinsic marginal 상태 또는 unknown 분리 | https://doi.org/10.1109/IEDM.2005.1609436 ; https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf ; https://doi.org/10.1109/IRPS.2015.7112759 |
| S119-C02 | 무세정 TD 증가→CRES 단조 증가 제약 제거, 카드·팁별 보정 | https://www.swtest.org/swtw_library/1999proc/PDF/S26_JEM.pdf ; https://www.swtest.org/swtw_library/2003proc/PDF/S05_04_Kim.pdf |
| S119-C03 | OD 명령과 실변위 분리, 실제 force·array compliance·driver version 기록 | https://www.swtest.org/library/2022proc/pdf/M03_03_Dastmalchi_SWTest_2022F.pdf#page=19 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=26 |
| S119-C04 | 척 setpoint 외에 card soak/idle/XY/Z 열이력 사용 | https://www.swtest.org/library/2022proc/pdf/M03_03_Dastmalchi_SWTest_2022F.pdf#page=18 ; https://www.swtest.org/library/2021proc/pdf/w03_03_bertarelli_swtest_2021.pdf |
| S119-C05 | CRES와 pad damage를 별도 목적 및 상태로 검증, 무균열의 범위 제한 | https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=21 ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf#page=25 ; https://www.swtest.org/swtw_library/2012proc/PDF/S07_03_Robertazzi_SWTW2012.pdf#page=16 |
| S119-C06 | any-pass 재검에 escape·DL·독립 양품/불량 분모 조건 추가 | https://ir.lib.nycu.edu.tw/bitstream/11536/18433/1/000182993100049.pdf ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| S119-C07 | CRES 단일 핀/경로 구분과 tail, unknown, 관측 SD/계측 uncertainty 분리 | https://www.swtest.org/swtw_library/2003proc/PDF/S05_04_Kim.pdf ; https://www.swtestasia.org/2024proc/pdf/F04_03_GAVRILOV_SWTestAsia2024.pdf#page=16 ; https://doi.org/10.59161/JCGM100-2008E |
| S119-C08 | 공개 그림은 반증용; holdout 신규 lot/card·교차 경로·참조 라벨·사전 허용값의 계약 없이는 검증 완료 금지 | https://people.eecs.berkeley.edu/~bora/Conferences/2009/IEDM09.pdf ; https://www.swtest.org/swtw_library/2018proc/PDF/S06_03_Boehm_SWTW2018.pdf ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
