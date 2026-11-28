---
id: S105-astra
question_id: S105
domain: semiconductor-processes
source: astra
title: 식각 깊이와 패턴 밀도에 따른 속도 변화
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PLASMA_ETCH 행의 공정 모델·실측 연결 한계
---
# S105 · 식각 깊이와 패턴 밀도에 따른 속도 변화
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:36 KST
- 질문 문서: queue/S105-etch-loading.md

## 요약

- **확립** — 폭이 같은 트렌치에서도 주위 개구 면적이 달라지면 깊이가 달라질 수 있다. Si 실험에서는 유량을 바꾸자 밀도 효과의 부호까지 바뀌었다. [1]
- **관행·제안** — 웨이퍼 전체의 반응물 고갈, 셀 주변의 국소 고갈, 홈 입구에서 바닥까지의 수송을 따로 보정하고 순간 바닥 속도를 시간 적분한다. [1–3]
- **관행·검증 한계** — 공개 그림으로 상대 깊이의 밀도 의존성을 검증할 수 있다. 절대 깊이 검증에는 플라스마 인가 시간과 단차계 불확도가 더 필요하다. [1,4]

## (a) 공정 경계와 계측

**관행·제안** — 시작은 마스크가 열린 Si의 초기 단차, 끝은 식각 후 마스크를 제거하고 같은 위치에서 측정한 Si 바닥이다. 유량은 질량유량제어기(mass flow controller)의 가스별 실측 기록과 표준 체적 기준 온도·압력으로, 고주파(radio frequency, RF) 전력은 발생기 순방향·반사 전력(W)과 기록 위치로 남긴다. 시간은 플라스마가 켜진 구간(s)의 합으로 정하고 펄스 공정에서는 식각·보호막 구간을 구분한다. 문헌 재현 시 설정값만 공개된 채널은 설정값으로 표시한다. [1,2]

**확립·정의** — 전체 노출 면적 (A_w)(cm²)은 마스크에서 실제로 Si가 열린 면적의 합이다. 셀 개구율 (f_i=A_{open,i}/A_{window,i})(무차원)은 창의 크기와 중심을 함께 기록해야 재현할 수 있다. 동일 폭·상이한 간격으로 밀도를 바꾸고, 동일 밀도·상이한 폭으로 종횡비 영향을 분리한다. 깊이 (h)는 원래 표면에서 바닥까지, 폭 (w)는 입구에서 잰다. 두 길이의 단위를 같게 둔다. [1–3]

## (b) 고갈과 홈 내부 수송

**관행·문헌식** — Mogab형 전체 부하식은 (R_m=B_0/(1+B_1 A_w))이다. (B_0)는 노출 면적을 0으로 외삽한 평면 속도(µm/min), (B_1)은 면적당 고갈 계수(cm⁻²)이다. 같은 압력·온도·유량에서 (1/R_m) 대 (A_w)의 절편은 (1/B_0), 기울기는 (B_1/B_0)이다. 국소 창의 개구율을 이 식의 전체 면적에 대입하면 셀 크기를 바꿀 때 다른 양을 예측한다. [2]

**관행·문헌식** — Coburn–Winters형 중성종 수송계수는 (T=K/[K+s(1-K)])이다. (K)는 입구에 들어온 중성 입자가 주어진 홈 형상에서 바닥까지 전달될 확률, (s)는 바닥에서의 반응 부착 확률이며 모두 무차원이다. (T)는 바닥 입사 플럭스/입구 플럭스다. 옆벽 소비가 없고 (s)가 일정하며 바닥 속도가 중성종 플럭스에 비례하는 구간에서 속도 승수로 쓸 수 있다. [3]

**관행·모델 제안** — 셀별 한 단계는 (h_{i,k+1}=h_{i,k}+Δt R_m L(f_i)T(h_{i,k}/w_i))로 둔다. 시간(min), 속도(µm/min), 출력(µm)으로 맞춘다. (L)은 같은 레시피의 얕고 같은 폭인 셀에서 잰 상대 속도이며 기준 셀에서 1이다. 전역 부하를 바꾼 판과 폭만 바꾼 판이 따로 있어야 세 인자를 독립적으로 추정할 수 있다. [1–3]

## (c) 계수와 적용 범위

| 판정 | 문헌 조건과 수치 | 적용 범위 |
|---|---|---|
| 확립·측정 | STS 장비, SF₆/O₂, 80 mTorr, RF 30 W, 폭 15 µm, 약 2.5 µm 깊이. 10 mm 셀에서 개구율 5→35%일 때 저자는 약 5% 깊이 변화를 보고했다. [1] | 16/4 sccm과 32/8 sccm에서 변화 방향이 반대였다. 두 유량 사이를 단일 양의 고갈 계수로 연결할 근거가 없다. [1] |
| 관행·추정 | 저자가 추정한 국소 효과의 특성 길이는 5–10 mm다. 3 mm 셀의 효과는 식별되지 않았다. [1] | 셀 하나를 독립 반응기로 보는 근사는 창보다 수송 길이가 클 때 부적절할 수 있다. [1,2] |
| 확립·모형 조건 | Huard 등의 Ar/Cl₂ 계산에서 옆벽 재결합 확률 0과 0.08을 비교했다. 이는 바닥의 (s)와 다른 입력이다. [3] | 해당 SF₆/O₂ 장비의 독립 측정 (B_0,B_1,s) 범위는 **찾지 못함**. [1–3] |

**논쟁·기작 해석** — 고유량에서 관측한 역부하의 원인으로 저자는 Si 이온 스퍼터링 증가를 제시했다. 깊이 자료만으로 원인을 특정할 수 없으므로 이 조건에는 별도 경험 곡선을 둔다. 테이퍼와 옆벽 재결합이 큰 홈에는 단일 종횡비 전달계수의 적용도 보류한다. [1,3]

## (d) 공개 측정값의 위치와 불확도

**확립** — Jensen·Hansen 그림 1은 셀 배치, 그림 2와 3은 각각 고유량·저유량의 정규화 평균 깊이 대 국소 부하다. 폭을 15 µm로 고정했고 Tencor 단차계(profilometer)로 측정했다. 그림 3의 중심·가장자리 기호를 따로 판독한다. 그림 2의 오차막대에는 웨이퍼 내 재현성 있는 위치 편차가 들어 있다. [1]

**관행·자료 한계** — 기기 교정 불확도는 **찾지 못함**. 위치별 원시 단차 선형 프로파일·수치표와 정규화 분모의 상세 산식도 **찾지 못함**. 그러므로 원도표를 쓸 때는 동일 위치군에서 두 개구율의 깊이비를 취해 공통 정규화 상수를 소거하고, 그림 판독 오차를 별도로 기록한다. [1,4]

## (e) 독립 검증 설계

**관행·제안** — 16/4 sccm, 80 mTorr, 30 W, 10 mm 가장자리 셀, 15 µm 폭을 고정한다. 별도 보정판에서 (L,K)를 정하고 같은 웨이퍼에 동시에 노출한 35%와 5% 셀의 깊이비 (q=h_{35}/h_5)를 예측한다. 공개 그림 3을 보류할 때는 같은 실행 시간이 두 셀에 공통이며 얕은 홈에서 속도비가 일정하다는 가정을 기록한다. 정확한 플라스마 인가 초 수는 **찾지 못함**. 시간이 알려진 새 웨이퍼에서만 절대 깊이 오차(µm)도 평가한다. [1–3]

**관행·제안** — 보류판을 읽기 전에 허용 깊이비 오차 (δ_q)를 공정 목적에서 고정한다. 정규화 분모 공유에 따른 공분산을 포함해 깊이비 차이의 표준불확도 (u_q)를 구하고, 정규 근사가 타당하면 판정은 (|q_{pred}-q_{obs}|+2u_q≤δ_q)로 예약한다. 기기 불확도가 없으면 효과 방향·비율만 보고하고 절대 정확도의 합격 판정을 유보한다. [1,4]

## 출처

[1] S. Jensen·O. Hansen · Inverse Microloading Effect in Reactive Ion Etching of Silicon · 연도 확인 못 함 · <https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf>
[2] M. A. Gosalvez 외 · Simulation of Microloading and ARDE in DRIE · 2015 · <https://engineering.purdue.edu/oxidemems/conferences/transducers2015/PDFs/Papers/314_2565.pdf>
[3] C. M. Huard 외 · Role of neutral transport in aspect ratio dependent plasma etching · 2017 · <https://cpseg.eecs.umich.edu/pub/articles/JVSTA_35_05C301_2017.pdf>
[4] NIST · Expanded uncertainty and coverage factor · 연도 확인 못 함 · <https://physics.nist.gov/cuu/Uncertainty/coverage.html>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 같은 폭·서로 다른 밀도인 셀로 국소 부하를 보정한다. | [1](https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf), [2](https://engineering.purdue.edu/oxidemems/conferences/transducers2015/PDFs/Papers/314_2565.pdf) |
| 전체 노출 면적과 셀 종횡비를 독립 입력으로 둔다. | [2](https://engineering.purdue.edu/oxidemems/conferences/transducers2015/PDFs/Papers/314_2565.pdf), [3](https://cpseg.eecs.umich.edu/pub/articles/JVSTA_35_05C301_2017.pdf) |
| 저유량의 가장자리 셀 깊이비를 보류하고 오차막대의 성분을 구분한다. | [1](https://www.electrochem.org/dl/ma/201/pdfs/0422.pdf), [4](https://physics.nist.gov/cuu/Uncertainty/coverage.html) |
