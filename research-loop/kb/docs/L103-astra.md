---
id: L103-astra
question_id: L103
domain: dispatch-loading
source: astra
title: 고박에 필요한 마찰·가속도 가정
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 고박 레버의 물리 근거
---
# L103 · 고박에 필요한 마찰·가속도 가정

- 조사: gpt-6.2-astra(high) · 2026-11-28 10:53 KST
- 질문 문서: queue/L103-load-restraint.md

## 요약

- **확립**. 제동 때 앞으로 미끄러지는 조건은 힘(N), 받침 모서리를 중심으로 넘어지는 조건은 모멘트(N·m)로 검사한다. 두 값 중 하나만으로 적재물의 안정성을 판정할 수 없다. [1]
- **확립**. 도로 설계 가속도, 실제 시험에서 측정한 가속도, 접촉면의 정지·운동 마찰계수는 서로 다른 입력이다. 사용한 트레일러 바닥에서 같은 연구가 측정한 네 팔레트 재질조차 계수가 달랐다. [1][2]
- **관행·제안**. 정적 여유로 움직임 시작 여부를 판정하고, 실제 변위(mm)가 필요할 때만 가속도 이력과 고박 장력 변화를 시간 적분한다. 제지력 여유만으로 이동거리가 정해지지 않는다. [1][3]

## (a) 한 행이 뜻하는 것

**관행·제안**. 관측 단위는 ‘한 적재 단위 또는 함께 움직이는 묶음 × 하차 후의 현재 고박 상태 × 앞·뒤·좌·우 한 방향’이다. 판정 전에 질량 m(kg), 무게중심 높이 h(m)와 바닥 투영점, 받침 면, 방향별 모서리까지 거리 b(m), 바닥과 화물 밑면의 재료·수분·오염, 스트랩 방향·초기 장력·허용력, 막음재 접촉·간극을 기록한다. 하차로 옆 화물이 없어지면 그 접촉 지지를 지운다. [1]–[3]

**확립**. 하중을 위에서 눌러 마찰력을 추가하는 덮어 고박(top-over lashing)과, 화물이 움직이려는 방향을 직접 잡는 직접 고박(direct lashing)은 작동 방식이 다르다. 장력계의 사전 장력(pre-tension), 고박 기구의 허용력, 이동 후 실제 인장력은 다른 값이다. [1][3]

## (b) 미끄럼과 전도의 식

**확립·강체 근사**. 방향 d의 설계 가속도계수를 c_d, 유효 하향 계수를 c_z, 중력가속도를 g(m/s²)라 하면 수평 관성 수요 F_d=m g c_d(N)이고, 외부 누름력이 없을 때 바닥 수직 반력은 N₀=m g c_z이다. 제동 시 차체 기준 화물은 전방으로 움직이려 한다. [1]

| 검사 | 방향별 여유와 변수 |
|---|---|
| 미끄럼(sliding) | S_d=μ(N₀+P)+B_d+T_d−F_d (N). P는 작동 중인 고박의 추가 하향 성분, B_d는 접촉한 막음재가 제공할 수 있는 반력, T_d는 직접 고박의 반대 방향 유효 성분이다. 모두 N이며 마찰 기여를 중복하지 않는다. 간극이 열린 막음재의 초기 B_d=0이다. [1][3] |
| 전도(tipping) | M_d=N₀b+M_고박+M_막음−F_d h (N·m). b는 넘어갈 모서리에서 무게중심 수직선까지의 거리다. 가운데 정렬한 직사각형에서만 방향별 바닥 길이의 절반이다. 각 추가 모멘트는 해당 모서리에 대한 실제 힘의 작용선으로 구한다. [1] |
| 판정 | S_d<0이면 가정한 저항으로 미끄럼 수요를 채울 수 없고 M_d<0이면 전도 평형을 유지할 수 없다. 0은 이상화한 임계 경계다. 단위가 달라 두 값을 곧바로 크기 비교하지 않는다. [1] |

**관행·동적 확장**. 횡방향 한 축으로 운동을 제한하면 m·ü=F_d(t)−F_마찰(t)−F_직접(t)−F_막음(t)이다. u는 차체에 대한 화물 변위(m)다. 정지 중 마찰은 미끄럼 한도 안에서 필요한 만큼만 작용한다. 미끄럼 중에는 운동 마찰이 상대속도의 반대 방향을 향한다. 간극이 닫히거나 끈이 늘어나면 저항을 다시 계산한다. 전도 시에는 이 1축 병진식의 적용을 끝낸다. [1]–[3]

## (c) 수치와 적용 조건

| 근거 | 값·단위 | 적용 범위 |
|---|---|---|
| 확립·지침 | 2014 CTU Code 제5장 도로 표는 전방 0.8 g, 후방 0.5 g, 횡방향 0.5 g, 각 표 조합의 최소 하향 성분 1.0 g를 제시한다. | 방향별 설계 하중이다. 실제 도로의 시간별 가속도 분포나 제동 지속시간으로 해석할 수 없다. [1] |
| 확립·권장 마찰값 | 같은 판 부속서 7 부록 2는 청소된 제재목/목재 팔레트와 직물계 적층판/합판의 정지 마찰 0.45(무차원)를 건조·습윤 열 모두에 제시한다. 직접 고박의 설계에는 해당 정지값의 75%를 사용한다. | 특정 지침의 설계값이다. 오염·결빙·다른 재료 조합의 실측값을 대신하지 않는다. [1] |
| 확립·실측 추정치 | Strauss 등(2002), 사용한 밴형 세미트레일러의 경목 바닥에서 팔레트별 (정지, 운동) 추정치는 HDPE (0.31, 0.20), LLDPE (0.29, 0.24), 히코리 (0.32, 0.21), 참나무 (0.35, 0.25)다. | 종·횡 이동과 서로 다른 적재량에서 얻은 모형 추정치다. 개별 측정치의 최솟값이나 모든 바닥의 보증값으로 쓰지 않는다. [2] |
| 논쟁·적용 범위 | VERIFY 저자들은 종이 롤 제동 시험 결과로 덮어 고박에서 움직이기 전 정지 마찰을 쓰는 해석을 지지했다. | 2004년 시험이 비교한 당시 지침, 덮어 고박, 움직이기 시작하는 순간에 한정한다. Kaps는 적은 시험 횟수, 한 차종·한 화물의 한계를 들어 이 해석의 일반화에 반대했다. [1][3][4] |

## (d) 공개 시험과 계측 범위

**확립**. MariTerm 보고서 §3.1의 ‘Drag tests’ 표에서 600 kg 신문용지 롤을 대상으로 한 세 번의 인장 시험 계수는 0.54, 0.53, 0.55였다. 이어지는 ‘Retardation tests’ 표에는 속도, 양쪽 초기·최종 장력과 이동(mm)이 있고, 그림 3-1에는 제6회 제동의 수평·수직 가속도가 있다. 그 그림에 적힌 수평 평균 감속은 7.27 m/s²이다. [3]

**확립·열람 한계**. 제1–5회 이동 열은 0 mm이고 제6회는 본문에서 짧은 미끄럼을 명시한다. 원 보고서의 텍스트 추출에서 마지막 수치에 쪽수가 붙지만 Kaps의 독립 재분석 표(40쪽)는 같은 제6회 시험에서 45 mm를 명시한다. [3][4] ‘0 mm’는 시험 표의 기록값이며 검출한계가 0이라는 뜻은 아니다. 이 시험의 동기화된 원시 가속도·장력·변위 파일과 변위계 불확도는 찾지 못함. [3]

**확립·접근**. CTU Code와 VERIFY 보고서는 기관·시험기관 PDF를 로그인 없이 열 수 있다. SAE 공개 초록은 표면별 추정치와 시험 방향을 명시하지만 개별 반복 시험표는 확인 못 함. 공개 열람과 별도로 VERIFY 원자료 재배포 허락은 확인 못 함. [1]–[3]

## (e) 기준선·보류 시험·반증

**관행·시험 설계**. 기준선은 개발 자료의 단일 μ와 방향별 정적 힘 평형을 쓰고, 후보는 재료별 정지·운동 μ, 양쪽 장력, 막음 간극과 전도 검사를 사용한다. 독립 인장 시험에서 μ를 정한 뒤 VERIFY 제6회 전체를 보류한다. 두 예측에는 동일 질량·기하·초기 장력·가속도 입력을 주고, 보류 변위를 보고 μ를 재조정하지 않는다. 전도 분기는 별도로 부속서 7 부록 5의 경사시험(tilting test) 조건으로 점검한다. [1]–[3]

| 관측량 | 재현 방법과 판정 |
|---|---|
| 힘 잔차 | 독립 측정이 있으면 r_F=mü_관측−(F_d−ΣF_저항,관측)로 정의해 N 및 mg 대비 비율을 함께 낸다. 설계 여유 S_d와 동역학 잔차 r_F는 별도 열이다. 미측정 장력을 역산한 뒤 같은 식으로 검증하면 독립 잔차가 되지 않는다. [1][3] |
| 이동거리 | 차체 표식 대비 최대 절대변위와 종료 순변위를 mm로 기록하고 각각 같은 관측 정의와 비교한다. 정적 기준선은 이동 여부만 채점하고, 변위 예측 비교에는 같은 적분기에 단일 μ를 넣은 동적 기준선을 둔다. [2][3] |
| 기각 조건 | 제6회에 관측된 미끄럼을 안전 정지로 예측하거나, 보류 변위 오차가 시험 전에 정한 계측·운영상 허용 폭을 넘으면 해당 재료와 고박 조합의 모델을 기각한다. 보류 사례의 공개 비교값은 보고된 이동 45 mm다. 이 값의 시점 정의를 맞춘 뒤 거리 오차를 계산하며, 연속 센서 원본이 필요한 시간별 힘 잔차는 미평가로 둔다. [2]–[4] |

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 각 하차 후 네 방향의 힘 여유와 전도 모멘트 여유를 다시 계산한다. | [1](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf) |
| 마찰값에 재질 쌍, 상태, 측정 방법, 정지/운동, 적용한 지침 판을 붙인다. | [1](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf) · [2](https://saemobilus.sae.org/papers/factors-affecting-friction-coefficients-wooden-plastic-pallets-wooden-floor-a-van-type-semi-trailer-2002-01-3104) · [3](https://en.mariterm.se/wp-content/uploads/2016/08/VERIFY-Report-041022.pdf) |
| 표의 이동 여부와 거리 오차를 따로 검증하고 원시 센서가 없는 시험의 힘 잔차는 미평가로 둔다. | [2](https://saemobilus.sae.org/papers/factors-affecting-friction-coefficients-wooden-plastic-pallets-wooden-floor-a-van-type-semi-trailer-2002-01-3104) · [3](https://en.mariterm.se/wp-content/uploads/2016/08/VERIFY-Report-041022.pdf) |

## 출처

[1] IMO, ILO, UNECE. *Code of Practice for Packing of Cargo Transport Units (CTU Code)*, 제5장·부속서 7. 2014. https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

[2] M. G. Strauss, J. V. Carnahan, L. V. Inendino, R. Jayswal, C. A. Senalik, E. J. Southcombe. *Factors Affecting the Friction Coefficients Between Wooden and Plastic Pallets and the Wooden Floor of a Van-Type Semi-Trailer*. SAE International Truck & Bus Meeting & Exhibition, 2002, 2002-01-3104. https://saemobilus.sae.org/papers/factors-affecting-friction-coefficients-wooden-plastic-pallets-wooden-floor-a-van-type-semi-trailer-2002-01-3104

[3] R. Nordström, P. Andersson, S. Sökjer-Petersen. *Verification of level of basic parameters important for the dimensioning of cargo securing arrangements (VERIFY)*. MariTerm AB, Report 2004:6 E, 2004. https://en.mariterm.se/wp-content/uploads/2016/08/VERIFY-Report-041022.pdf

[4] Hermann Kaps. *Securing cargo for the road – the facts*, VERIFY 시험 재분석, 40쪽. GDV Transport Information Service, 2013. https://www.tis-gdv.de/wp-content/uploads/tis_e/ls/ls_im_strassenverkehr_die_fakten/aufsatz_ladungssicherung_fakten.pdf
