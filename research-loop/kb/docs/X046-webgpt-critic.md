---
id: X046-webgpt-critic
question_id: X046
domain: manufacturing-processes
source: webgpt-critic
title: 식품 열처리 냉점과 누적 치사율
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #23 — 안전 한계가 있는 제조 공정에서 평균 온도만으로 충분한 처리가 됐다고 판단하는 오류를 검증하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X046 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X046 비판적 연구보고서 — 식품 열처리에서 온도 모델이 맞아도 치사량과 안전 판정은 틀릴 수 있다

- 조사일: 2026-11-28
- 대상: TAKT 공장 시뮬레이터의 비반도체 공정 라이브러리 및 공통 물리 엔진.
- 관점: 반증, 실패 사례, 방법론 의존성, 영가설 결과, 숨은 가정, 반대 결론이 성립하는 조건.
- 선행 조사: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X046/webgpt.md (읽은 blob SHA: 6aefe9272c4b12b831e122546e8fa2f4b903d146). 선행 보고서의 열전도/대류 모델, Ball 계열, D/z/F 정의, 센서 계약과 검증 기본안을 전제로 한다. 동일한 설명을 다시 늘리기보다 새로운 반례 및 기존 검증안의 결함을 검토한다.
- 가정: 밀폐 용기 배치식 열처리를 중심으로 하되, 햄버거·저수분 식품 연구는 열모델/사멸모델의 일반화 실패를 시험하는 독립 사례로만 사용한다. 미국 FDA 관할 저산성 밀폐 식품의 규정을 예시로 사용한다. 제품의 실제 배합·설비·미생물·예정공정은 주어지지 않았다.
- 표기: [확립] 보존법칙, 수학적 결과, 규정의 명시적 요구. [관행] 기술 지침과 일반적인 모델링 방법. [조건부 반증] 연구자가 해당 실험에서 관측한 실패나 차이. [미결] 해석의 대안이 있거나 독립 재현이 확인되지 않음. [제안] 본 보고서의 공학 시험/구현 계약. 수치는 해당 연구의 관측 또는 모델 추정치이지 TAKT의 설정값이나 허용 공정이 아니다. 'not found'는 이번 검색에서 확인하지 못했다는 뜻이며 부존재의 증명이 아니다.

**안전 경계:** 이 보고서는 모델 실패를 탐지하는 공학 연구이다. 실제 제품의 예정공정 설정, 공정 변경, 이탈 후 출하, 상업적 무균성의 인증을 제공하지 않는다. FDA 규정은 적격 전문가, 실제 생산 변동과 중요 인자의 검토 및 인정된 방법을 요구한다. 모델 성능 점수가 공정 승인으로 전환되어서는 안 된다. https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83

## 1. 반대 증거의 핵심 결론

| 통상적인 가정 | 반례 또는 부정적 결과 | 이 관점에서의 판정 |
|---|---|---|
| 용기 중앙이 항상 냉점이다 | 잔류 기체가 있는 파우치 및 반강성 용기에서 최소 누적 치사량 위치가 상부로 이동했다. Campbell & Ramaswamy (1992), Ramaswamy & Grabowski (1996). https://doi.org/10.1111/j.1365-2621.1992.tb05522.x ; https://doi.org/10.1006/fstl.1996.0011 | 일반 기본값으로 기각. 조건부 후보로만 유지 |
| 교정된 열전대는 참온도를 측정한다 | 열전대 축 방향 전도에 의한 가열기 온도 과대 측정; Kanellopoulos & Povey (1991). https://doi.org/10.1111/j.1365-2621.1991.tb01984.x | 센서 교정과 설치 상태에서의 계측 검증을 분리 |
| 온도 예측의 높은 적합도는 F의 정확도를 보장한다 | 김치찌개에서 정지식 레토르트의 F₀ 예측 불만족, 회전식에서도 총 F₀ 차이 존재; Cho et al. (2015). https://doi.org/10.3746/pnf.2015.20.1.60 | 온도와 F의 오차를 독립적으로 판정 |
| 등온 D/z를 알면 비등온 공정도 예측된다 | 가열 속도 및 pH에 따라 생존수 과소예측; Hassani et al. (2005, 2007). https://doi.org/10.4315/0362-028X-68.4.736 ; https://doi.org/10.4315/0362-028X-70.6.1457 | 동적 이력 독립 시험 없이는 생존수 예측 불가 |
| D/z는 측정 대상이 같으면 재현된다 | 실험실 절차와 회귀법에 따라 추정치 및 오차가 달라짐; Hildebrandt et al. (2016, 2020). https://doi.org/10.4315/0362-028X.JFP-15-496 ; https://doi.org/10.4315/0362-028X.JFP-19-343 | 계수와 시험 방법의 provenance 결합 |
| 더 내열성인 대체균은 모든 식품에서 보수적이다 | 밀가루에서 일반적 대체균의 D값이 대상균보다 작았음; Ahmad et al. (2022). https://doi.org/10.4315/JFP-22-054 | 제품·온도범위 및 z까지 검토 |
| 고해상도·확률 모델은 항상 더 정확하다 | 3D 열모델 결합 후에도 일부 생존수 과소예측; Yabe et al. (2024). https://doi.org/10.1128/aem.00789-24 | 복잡도 자체를 성능 근거로 인정하지 않음 |
| 설비가 정상으로 표시되고 공정이 등록되면 실제 로트도 안전하다 | 2007년 상업 통조림 사고에서 밸브·경보·온도계·기록 문제가 발견되었고 정확한 원인은 확정하지 못했음. https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5630a4.htm ; https://doi.org/10.1093/cid/cis901 | 정상 모델·정상 생산·출하를 별개 상태로 유지 |

이 보고서의 결론은 D/z/F 모델 또는 열전도 방정식을 폐기하자는 것이 아니다. 검증 단위를 '공정 종류'가 아니라 '제품 × 포장 × 설비 × 운전 범위 × 계측 구성 × 대상 미생물 × 이력 × 의도된 사용'으로 좁혀야 한다는 것이다. 반례는 범용성 주장을 기각하는 근거이지, 모든 조건에서 기존 모델이 실패한다는 증거가 아니다.

## 2. 열침투 모델에 대한 직접 반증

### 2.1 잔류 기체와 두께: 형상만 정확한 CAD가 틀리는 경우

[조건부 반증] Berry Jr. & Kohnhorst (1983), *Journal of Food Protection* 46(6), 487–489, FDA Food Engineering Branch의 실험. 큰 파우치의 옥수수와 크림 셀러리 수프에서 포장 잔류 기체, 두께, 충전량 및 물 순환의 영향을 비교했다. 수프 사례에서는 잔류 기체 증가 시 온도 이력에서 산출한 F₀가 11.5분에서 2.5분으로 감소했으며, 파우치 사이 열매체 순환을 없앤 별도 비교에서 F₀가 0.6분이었다. 잔류 기체가 증가할 때 가열 지표 f_h는 거의 두 배가 되었다. 이것은 안전한 조건의 수치가 아니라 경계 변화가 열침투를 크게 바꾼 실패 사례이다. 원시 온도 이력 및 오차막대의 직접 확인: not found. https://pubmed.ncbi.nlm.nih.gov/30917469/ ; https://doi.org/10.4315/0362-028X-46.6.487

[조건부 반증] Campbell & Ramaswamy (1992), *Journal of Food Science* 57(2), 485–489. 10 × 14.5 × 2 cm 실리콘 모사체와 중앙부터 상부까지 다섯 열전대를 사용했다. 논문은 잔류 기체가 많은 조건에서 중앙이 아닌 표면 가까운 위치가 최소 치사량 위치가 될 수 있다고 보고한다. 다만 가장 높은 과압 조건은 보고된 일반적인 변화의 예외였다. 따라서 '기체가 있으면 반드시 동일한 방향/크기로 악화된다' 역시 지나친 단순화다. 실리콘 모사체이며 실제 식품 미생물 사멸의 확인이 아니다. https://doi.org/10.1111/j.1365-2621.1992.tb05522.x ; https://agris.fao.org/search/en/providers/122535/records/65dfef7b0f3e94b9e5ddbf24

[조건부 반증] Ramaswamy & Grabowski (1996), *LWT - Food Science and Technology* 29(1–2), 82–93. 반강성 트레이의 모사 식품에서 기체 부피 10–50 mL(식품 부피 대비 약 3.3–17%)를 비교했다. 기체량이 늘수록 가열 및 냉각 지표와 지연이 커지고 F₀가 감소했으며, 최소 F 위치는 중앙에서 상부 표면 방향으로 이동했다. 과압에 따라 기체 영향이 달라졌다. 이 범위는 연구의 비교 범위이지 산업 적용 허용치가 아니다. https://doi.org/10.1006/fstl.1996.0011 ; https://www.sciencedirect.com/science/article/pii/S0023643896900110

[조건부] MacNaughton, Whiteside, Rieck & Thomas (2018), *Journal of Food Science* 83(4), 922–928. 유연 파우치 모사 식품의 점도 3수준, 잔류 기체 3수준, 정지와 진동 2방식의 비교에서 기체가 많아질수록 가열이 느려지는 방향이 보고되었다. 그러나 점도가 커지면 잔류 기체 영향은 약해졌고 진동의 효과도 해당 시험 조건에 종속되었다. 기체, 점도, 운동을 하나의 독립적 보정 상수로 통합하면 상호작용을 잃는다. https://doi.org/10.1111/1750-3841.13963

[관행] 캐나다 CFIA의 IFTPS 합의 기반 열침투 기술 안내서는 두께·잔류 기체·포장의 겹침을 따로 다루며, 고형 전도형 원통 용기의 중앙 가정에도 작은 헤드스페이스라는 조건을 붙인다. 복합 가열이나 제품 물성이 변하는 경우 냉점 이동을 검토한다. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies

[수학적 도출/제안] 기존 공통 엔진의 열네트워크를 쓰더라도 경계저항과 열확산 길이는 독립 상태로 둔다. 전도 지배 시 대표 시간척도는

$$
\tau_{\mathrm{diff}}\sim L_c^2/\alpha,\qquad \alpha=k/(\rho c_p).
$$

L_c [m]는 해당 구역의 특성길이, α [m²/s]는 열확산율, k [W/(m K)], ρ [kg/m³], c_p [J/(kg K)]는 각각 열전도율, 밀도, 비열이다. 동일 물성이라면 특성길이 두 배는 이 시간척도를 네 배로 바꾼다. 이는 확산 방정식의 스케일 관계이지 실제 레토르트 처리시간을 계산하는 규칙이 아니다.

다구역 보존 모델:

$$
C_i\dot T_i=\sum_jG_{ij}(T_j-T_i)+G_{i,b}(T_{b,i}-T_i)+\sum_{j\to i}\dot m_{ji}h_j-\sum_{i\to j}\dot m_{ij}h_i+P_i.
$$

C_i [J/K], T_i, T_b [°C], G [W/K], 질량유량 \(\dot m\) [kg/s], 비엔탈피 h [J/kg], P_i [W], 시간 t [s]. 이 형태는 고정 구역 질량, 적절한 열용량 표현을 가정한다. 상변화 또는 변동 질량에서는 내부에너지/엔탈피 보존식을 직접 사용한다. 외부 매체의 여러 위치 온도와 기체층의 경계저항은 제품별로 다르게 연결한다. 자연대류에서 유동장의 폐쇄식이 검증되지 않았다면 유동량을 임의 추정해 최소 F를 선언하지 않는다.

보존에 기반한 연속체식(고정 조성, 비압축성 근사)은

$$
\rho c_p(\partial_t T+\mathbf v\cdot\nabla T)=\nabla\cdot(k\nabla T)+q''',\quad -k\nabla T\cdot\mathbf n=h_c(T_s-T_b).
$$

v [m/s], q''' [W/m³], n 외향 법선, h_c [W/(m² K)]는 대류계수, T_s 표면온도. 고형 전도에서는 v=0. 식 자체가 틀렸다기보다 실제 경계조건, 물성, 폐쇄식과 유동 가정이 틀릴 수 있다. 근거가 되는 실제 모델과 경계 영향은 Cho et al. (2015)의 Table 2–3 및 실험, Berry et al. (1983)에 있다. https://doi.org/10.3746/pnf.2015.20.1.60 ; https://doi.org/10.4315/0362-028X-46.6.487

[제안] 총전력이나 증기 유량으로 모든 구역의 국소 경계온도를 추정할 수 있다고 가정하지 않는다. 내부 열교환은 전체 에너지 수지의 합에서 상쇄된다. 예컨대 동일 열용량 두 구역이 평균 T를 가지더라도 내부 온도는 T+δ, T−δ일 수 있다. 총 에너지 장부만 보면 δ를 식별하지 못한다. 이 비식별성은 센서 배치와 실험으로 제한해야 한다. 미계측 부분의 오차가 한정되지 않으면 냉점 예측은 UNKNOWN이다. 실제 제품별 독립 k, h_c, 유동 및 포장 기체층 저항의 공동 측정 자료: not found.

### 2.2 Ball 계열 단순화의 반대 증거와 반대 방향 오차

[관행] 일정 열매체 온도에서 직선 가열 구간을

$$
\log_{10}\left(\frac{T_r-T_p(t)}{T_r-T_{p,0}}\right)=\log_{10}j_h-t/f_h
$$

로 나타낸다. t [min], T_r 매체온도, T_p 제품의 지정 위치온도 [°C], T_p,0 초기온도, j_h 무차원 지연계수, f_h [min]는 온도차가 1/10이 되는 시간이다. 경계가 시간에 따라 변하거나 냉점이 이동하거나 제품 물성이 변하면 한 직선으로 외삽하는 가정은 별도 검증이 필요하다. CFIA는 기울기가 바뀌는 가열형을 명시한다. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies

[조건부 반증 및 상반 결과] Smith & Tung (1982), *Journal of Food Science* 47(2), 626–630. 전도형 식품의 다섯 공식 기반 방법을 수치적 일반법과 비교했다. 유한차분으로 만든 온도 이력에서 용기의 높이/직경 비가 1에 가까울 때와 가열 종료 시 미도달 온도차 g가 클 때 오차가 컸다. 오차는 대체로 보수적인 방향이었으나 에너지 비용에 영향을 줄 수 있다고 보고했다. 실물 실험으로 다섯 방법을 검증한 논문은 아니며, 원문 표의 최대 오차는 not found. https://doi.org/10.1111/j.1365-2621.1982.tb10137.x

[제안] 따라서 작은 축약 모델을 무조건 배제할 필요는 없다. 다만 전도형, 알려진 형상, 일정한 경계, 단일 가열형에서 경험식을 후보로 유지하고, 검증 범위 밖에서는 더 복잡한 모델로 전환하거나 미판정한다. 보수적인 결과라도 에너지·품질·처리능력 예측까지 정당화되는 것은 아니다.

### 2.3 핵심 실패 벤치마크: 한국의 김치찌개 정지/회전 레토르트

[조건부 반증] Cho Won-Il, Park Eun-Ji, Cheon Hee Soon, Chung Myong-Soo (2015), *Preventive Nutrition and Food Science* 20(1), 60–66. https://doi.org/10.3746/pnf.2015.20.1.60 ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC4391542/ ; 원 논문의 공개 PDF 사본 https://pdfs.semanticscholar.org/be5b/ef003a3222cf29a668dc976893f96147c5bd.pdf

| 항목 | 논문의 보고 | 비판적 해석 |
|---|---|---|
| 비교 대상 | 돼지고기와 두부가 있는 파우치, 정지식/회전식, 각각 적어도 다섯 번 반복 | 고액 혼합물의 공학적 비교 사례이며 일반 공정의 증명이 아님 |
| 냉점 후보 | 예비 실험에서 두부 중심보다 돼지고기 중심의 온도 상승이 늦었음 | 전 공간의 최소 F 경로가 측정된 것은 아님 |
| 정지식 온도 | 평균 deviation 2.68%, R²=0.975 | 온도 적합도가 높은데도 F₀ 예측은 불만족 |
| 회전식 온도 | 평균 deviation 2.24%, R²=0.974 | 모드에 따라 성능 달라짐 |
| 회전식 F₀ | 전체 이력 상관에 대해 R²=0.995, 총 치사량 deviation 17.57% | 높은 상관도와 적은 치사량 편향은 동일하지 않음. 오차 부호와 분모를 별도 확인 |
| 원인 후보 | 정지식 헤드스페이스 기포, 초기 온도 오차, 센서 배치, 고기 치수 변화, 열매체 순환 | 원인 가설이며 각각의 인과효과가 독립 입증된 것은 아님 |
| 자료 | Fig. 3, 4의 실측/예측 중심온도 및 F₀ 곡선, Table 2–3의 물성 및 상관식 기반 계수 | 실패 재현 후보. 원시 CSV, 온도 센서 위치의 총 불확실성, 독립 테스트 분리: not found |

표 출처: 원 논문 pp. 61–64, 특히 Discussion의 정지/회전 비교. https://doi.org/10.3746/pnf.2015.20.1.60 ; https://pdfs.semanticscholar.org/be5b/ef003a3222cf29a668dc976893f96147c5bd.pdf

여기서 논문의 deviation은 원문 명칭과 보고값을 그대로 구별한다. 본 보고서의 RMSE나 상대 F 오차로 바꾸어 부르지 않는다. Fig. 3의 추출 텍스트에는 후기 정지식 F₀ 예측이 실측보다 높게 그려져 있다. 그림의 시각적 스크린샷 확인에는 실패했으므로 좌표나 구체적인 과대평가 비율을 수치화하지 않는다. 원문 저자가 정지식 결과의 불만족을 직접 보고했다는 점은 본문 텍스트로 확인했다. 해당 F₀는 시간-온도 이력에 근거한 지표이지 실제 균 생존수를 직접 계수한 독립 자료로 간주하지 않는다.

[제안] 이 자료를 일반 조사에서 제안한 성공 사례 기반의 열모델 시험에 추가한다. 정지식 결과를 일부러 제외하고 회전식만 맞추어 '검증됨'으로 승격하는 것을 금지한다. 모델이 F₀ 예측을 과대평가하는지 개별 시간별 적산 결과 및 공정 종료 비교를 사전 지정한다. 높은 R²나 작은 온도 오차로 실패를 취소하지 않는다.

## 3. 계측에서부터 실패할 수 있다: 측정값은 정답 그 자체가 아니다

### 3.1 열전대의 열교란과 냉각 편향

[조건부 반증] Kanellopoulos & Povey (1991), *International Journal of Food Science and Technology* 26(4), 409–421. 유한요소 열전달 모델을 실리콘 엘라스토머 실험으로 검증한 연구이다. 전도형 용기 중심부 온도를 측정할 때 직경 0.56 mm Type T 열전대에서도 가열 중 2°C를 넘는 양의 오차가 발생할 수 있다고 평가했으며, 더 굵은 열전대는 더 큰 오차를 보였다. 가열 치사량의 과대평가와 냉각 치사량의 과소평가가 동시에 가능하며, 단순 지연 보정으로 충분하지 않다고 지적했다. 이 수치는 해당 모델 및 실험의 결과이며 모든 열전대 오차의 한계가 아니다. https://doi.org/10.1111/j.1365-2621.1991.tb01984.x ; https://academic.oup.com/ijfst/article/26/4/409/7867471

[제안] 설치된 센서의 1차 응답을 다음과 같이 확장해 실패 주입을 시험한다.

$$
\tau_j\dot y_j+y_j=T(\mathbf x_j+\Delta\mathbf x_j,t)+b_j+b_{j,\mathrm{stem}}(t)+\epsilon_j.
$$

τ_j [s]는 유효 응답시간, y_j [°C] 표시값, 위치 x_j와 설치 편차 Δx_j [m], 교정 편향 b_j [K], 열전대 축 전도에 의한 등가 오차 b_stem [K], ε_j [K]는 잡음이다. 실제 열전대가 제품 열장을 교란하면 위 식의 가산항만으로 정확한 보정이 보장되지 않는다. 독립 센서 비교나 열교란 모델 검증이 없으면 참온도 복원으로 사용하지 않는다.

설비 제어 센서의 정상 교정 여부와 제품 프로브의 설치오차는 다르다. CFIA 지침은 시간축 교정, 프로브 위치, 온도매체 센서, 다중 프로브가 제품 가열에 영향을 줄 수 있다는 문제를 다룬다. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies

### 3.2 평균 온도와 소수 지점의 최소 온도가 갖는 편향

[확립: 정의의 수학적 결과] 온도장 T와 양의 z, 동일한 대상 균의 동일 계수를 가정한다. 관측된 위치 집합 M이 실제 제품 영역 Ω의 부분집합이라면

$$
\min_{\mathbf x\in M}T(\mathbf x,t)\ge \min_{\mathbf x\in\Omega}T(\mathbf x,t).
$$

센서의 최소값은 참 최저온도보다 높을 수 있다. 아래의 순간 최소 치사량 하한은 **참 온도장** 또는 그 입증된 하한에 대해 성립한다.

$$
\int_0^{t_f}\min_{\mathbf x\in\Omega}10^{(T(\mathbf x,t)-T_\mathrm{ref})/z}\,dt
\le
\inf_{p\in\mathcal P}\int_0^{t_f}10^{(T(\mathbf x_p(t),t)-T_\mathrm{ref})/z}\,dt.
$$

p는 물질 경로, P는 물리적으로 가능한 경로 집합이다. dt [min], F [min]. 전 구역의 순간 최저를 결합한 가상 경로가 실제 존재할 필요는 없다. 반면 센서 최소를 결합하면 보수적이라는 보장이 사라진다. 출처가 되는 치사량 정의: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f

추가 함정: 온도 평균의 F는 평균 F와 다르고, 어느 것도 최저 F를 보증하지 않는다. 또 초기 미생물 농도가 균일하다는 조건에서 서로 다른 구역의 생존분율 S_i=10^{-L_i}를 합치면

$$
S_{\mathrm{mix}}=\sum_i w_i10^{-L_i},\quad L_{\mathrm{mix}}=-\log_{10}S_{\mathrm{mix}}\le\sum_i w_iL_i,\quad \sum_iw_i=1.
$$

w_i는 초기 생존 가능 개체 수 비중(농도가 동일하면 질량 비중), L_i는 무차원 log 감소량. 지수의 볼록성으로부터 성립하는 부등식이다. 균이 집중된 위치가 온도 최저점과 다르면 위험도 순위도 달라질 수 있다. 총 시료의 생존농도와 최소 경로 사멸량은 서로 다른 평가량이다. 연구에서 전체 시료의 산술 생존농도를 공간적으로 통합한 사례: Yabe et al. (2024), https://doi.org/10.1128/aem.00789-24 .

[제안] 평균온도/최소 센서/모델 공간 최소/물질경로 최소를 각각 다른 필드로 반환한다. 마지막 필드의 도메인 완전성을 입증하지 못하면 실제 냉점 검증이라고 표시하지 않는다.

### 3.3 의사결정 시점의 정보 부족과 유사 관측의 반례

[제안] 시각 t까지 실제 도착한 관측 집합을

$$
\mathcal I_t=\{(y_j,s,a_j):a_j\le t,\ s\le a_j\}\cup\{\text{확인된 명령, 로트, 센서 건강 상태}\}
$$

로 둔다. s는 계측 발생시각, a_j 도착시각. 사후 실측 냉점, 예정된 미래 경계, 수리 후 확정한 고장 라벨은 입력이 아니다. 모델이 실험 전체의 경계온도를 사용하면 오프라인 열침투 재현 시험으로 분류한다. 설정과 유틸리티만으로 미래 제품 온도를 맞추는 시험과 구분한다.

같은 설비 표시값과 총전력을 내는 두 가상 상태 중 하나에는 검증 범위 내에서 허용되는 국소 경계 이상이나 계측 누락을 배치한다. 이 두 상태를 같은 의사결정 시점의 정보로 구별할 수 없다면 '실측된 냉점이 정상'이라는 출력을 금지한다. 실증 근거: FDA 열분포/열침투의 구분과 실제 사고의 기록 부재. https://www.fda.gov/guide-inspections-low-acid-canned-food-22 ; https://doi.org/10.1093/cid/cis901

## 4. 미생물 사멸 모델의 부정적 결과와 재현성

### 4.1 최소 식과 숨은 가정

[확립: 조건부 수학] 등온 로그선형 모델에서는 동일 계수 단위의 생존농도 N(t), N₀ [CFU/g 또는 CFU/mL]에 대해

$$
L(t)=-\log_{10}(N(t)/N_0)=t/D(T),\quad D(T)=D_\mathrm{ref}10^{(T_\mathrm{ref}-T)/z}.
$$

$$
F=\int_0^{t_f}10^{(T_p(t)-T_\mathrm{ref})/z}dt,\quad L=F/D_\mathrm{ref}.
$$

D, D_ref, F 및 t [min], T_p, T_ref [°C], z [K 또는 °C 차이]. D는 해당 온도에서 1 log 감소시간, z는 D가 한 자릿수 변하는 온도차이다. N₀=0인 자료에서는 log 비를 계산하지 않는다. F₀의 관례적 기준온도와 z는 일반 F의 메타데이터와 구분한다. FDA의 1972년 기술문서는 포자 사멸의 1차 반응을 근사라고 설명한다. 또한 동등한 F는 특정 대상균의 사멸 효과가 동등하다는 조건에 의존한다. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f

이 적산식이 실제 사멸량을 나타내려면 적어도 다음이 필요하다. (i) 동일 대상과 기질, (ii) 등온 관계의 유효범위, (iii) 온도 외 상태가 현재 사멸률에 영향을 주지 않는다는 근사, (iv) 계수 추정 및 관측오차의 관리, (v) 실제 제품 경로의 온도 이력. FDA 의뢰 IFT 보고서의 Background는 제품의 pH, 수분활성, 미생물의 생장 이력과 식품 기질 등 변수 및 측정 필요성을 논의한다. https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf

### 4.2 등온에서 잘 맞았는데 비등온에서는 생존수를 과소예측

[조건부 반증] Hassani, Mañas, Raso, Condón & Pagán (2005), *Journal of Food Protection* 68(4), 736–743. L. monocytogenes ATCC 15313의 등온 생존곡선은 거의 선형이었지만, 일정 가열 속도 0.5–9°C/min의 비등온 시험에서 등온 계수의 예측 성능이 pH에 따라 달랐다. pH 4.0에서는 관측값과 적절하게 일치했지만 pH 5.5와 7.4에서는 실제 생존수가 더 많았다. 느린 가열에서 차이가 커졌다. 이는 적산 모델을 반증하는 동시에 특정 조건에서는 표준 접근이 작동했다는 대조군이다. 실험 배지 조건이며 산업 제품으로 직접 전이할 수 없다. https://pubmed.ncbi.nlm.nih.gov/15830664/ ; https://doi.org/10.4315/0362-028X-68.4.736

[조건부 반증] Hassani, Condón & Pagán (2007), *Journal of Food Protection* 70(6), 1457–1467. 여러 세균 종의 일정 상승 가열 속도 0.5–5°C/min, pH 4.0/7.4 비교에서 적응 또는 감수성 변화가 있을 때 등온 자료로 생존수를 잘 예측하지 못했다. 저자들은 연구 범위에서 생존수 과소예측이 15 log CFU를 넘을 수 있다고 보고한다. 이는 검출한계 아래까지 외삽된 예측과 실측 비교를 포함할 수 있는 모델 오차의 진술이지 15 log의 실제 사멸량을 직접 측정했다는 의미가 아니다. https://pubmed.ncbi.nlm.nih.gov/17612077/ ; https://doi.org/10.4315/0362-028X-70.6.1457

[조건부] Garre, González-Tejedor, Aznar, Fernández & Egea (2019), *Food Microbiology* 84, 103238. 등온 실험 및 하나의 동적 프로파일로 온도와 스트레스 적응을 구분하는 모델을 적합한 후, 추가 일곱 가열 이력에서 평가했고 우유에서의 비교도 보고했다. 이력 의존 모델의 검증 설계가 가능함을 보여주지만 모든 제품에 동일 계수를 적용할 수 있다는 뜻은 아니다. https://doi.org/10.1016/j.fm.2019.06.002 ; https://pubmed.ncbi.nlm.nih.gov/31421752/

[제안] 비등온 외삽을 위한 단순한 대안 모델의 형태를

$$
\dot L=r(T,\xi,\text{matrix}),\qquad \dot\xi=g(T,\xi)
$$

로 둔다. 시간 [min], r [log10 감소/min], ξ는 무차원 적응 상태의 예시이며 g [1/min]. 위는 본 보고서의 상태 계약이고 Garre 논문의 특정 수식이라고 주장하지 않는다. 독립 동적 실험을 통해 g와 r을 제한할 수 없다면 생존량을 계산 가능한 확정 상태로 승격하지 않는다. 등온 Weibull 식 \(\log_{10} S=-(t/\delta)^p\)에서 δ [min], p 무차원은 등온 모양/척도이며, 각각을 매 틱에 그대로 다시 적용하는 방식은 이력 적분과 다르다. 비등온 연장은 별도 검증 필요. https://doi.org/10.1128/aem.00789-24

### 4.3 실험실 간 재현성, 회귀법과 계수의 조건부 수치 범위

| 연구(연도·학술지) | 비교 조건과 보고된 결과 | 실패 또는 제한 |
|---|---|---|
| Hildebrandt, Marks, Juneja, Osoria, Hall, Ryser (2016), Journal of Food Protection 79(7), 1097–1106 | 다진 쇠고기 Salmonella 등온 55, 60, 62°C, 두 실험실과 두 절차 비교. 한 절차의 D₆₀ 및 z 추정치가 다른 절차보다 약 25% 크게 나타났고, 2단계 회귀 RMSE는 1단계 회귀보다 평균 약 40% 컸다. https://doi.org/10.4315/0362-028X.JFP-15-496 ; https://pubmed.ncbi.nlm.nih.gov/27357028/ | 동일 기질/대상 명칭이 같아도 시험 및 회귀 방법에 의존. 이 비교에서 방법이 원인이라는 근거이며 모든 실험실 편향의 고정 계수는 아님 |
| Hildebrandt, Marks, Anderson, Grasso-Kelley (2020), Journal of Food Protection 83(4), 609–614 | 귀리 가루, a_w=0.45, Salmonella Agona, 80°C 등온, 6개 실험실. 의심되는 절차 이탈을 제외한 D값은 30.2±3 min. 일부 시료 준비 및 온도 편차와 연관된 유의하게 낮은 D가 보고됨. https://doi.org/10.4315/0362-028X.JFP-19-343 ; https://pubmed.ncbi.nlm.nih.gov/32221564/ | 표준화하면 재현 가능한 반대 증거도 있음. ±3의 불확실성 종류는 이번 초록 열람만으로 확정하지 않음. 배제된 자료가 포함된 전체 D 범위: not found |
| Garre et al. (2019), Food Microbiology 84, 103238 | L. monocytogenes TSB 기반 적응 모델의 D₅₅=12.87±0.82 min, z=4.58±0.04°C. https://doi.org/10.1016/j.fm.2019.06.002 ; https://pubmed.ncbi.nlm.nih.gov/31421752/ | 동적 적응 상태를 포함한 적합값; 실제 기질별 독립 측정계수로 간주하지 않음. ± 정의는 원표 확인 필요 |
| Ahmad et al. (2022), Journal of Food Protection 85(11), 1538–1552 | 다섯 실험실의 저수분 식품 비교. 밀가루 D₈₀에서 E. faecium 9.4±0.1 min, Salmonella 10.1±0.2 min; 비지방 분유에서는 각각 100.2±5.8, 28.9±1.0 min. https://doi.org/10.4315/JFP-22-054 ; https://pubmed.ncbi.nlm.nih.gov/35723555/ | 동일 대체균이 모든 제품에서 더 내열성이 높다는 가정의 반례. ± 통계의 의미는 원표 확인 필요 |

위 값은 서로 다른 기질 및 대상에서 얻은 연구 결과로, 하나의 범용 계수 범위로 합치는 것은 잘못이다. D/z의 전 식품 공통 범위, 이 프로젝트 제품에 대한 독립 D/z 값: not found.

[제안] 계수 레코드에는 식품 조성, 수분활성 및 그 측정온도, pH, 균주 또는 포자/영양세포 구분, 시험 장치·이력, 회귀법, 검출한계, 표본수, 추정 공분산, 출처와 검증 범위를 저장한다. 논문의 초록에 숫자만 있으면 그 숫자만 보관하고, 원표가 없으면 D_ref와 z의 독립 조합을 자동 생성하지 않는다. 두 실험실의 공통 추정치를 서로 독립적인 수많은 데이터점처럼 취급하는 것도 피한다.

### 4.4 대체균의 z 차이는 온도가 바뀌면 결론을 뒤집을 수 있다

[확립: 수학적 도출] 동일 T_ref에서 지표균 s와 대상균 p의 D비는

$$
\log_{10}\frac{D_s(T)}{D_p(T)}
=\log_{10}\frac{D_{s,\mathrm{ref}}}{D_{p,\mathrm{ref}}}
+(T_\mathrm{ref}-T)(1/z_s-1/z_p).
$$

D [min], z [K]. 기준온도에서 D_s>D_p인 사실만으로 모든 온도에서 같은 순서를 보장하지 않는다. FDA 의뢰 IFT 보고서는 온도가 변하는 공정에서 서로 다른 z를 사용한 대체균의 결과를 대상균에 환산하는 문제를 특별히 경고한다. https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf

[조건부 반증] Ahmad et al. (2022)은 대부분 시험한 저수분 식품에서 지표균이 더 내열성이 높았지만 밀가루에서 반대 결과를 보고했다. 일부 실험실 간 z 차이는 유의하지 않았다는 결과도 있다. 이는 '모든 대체균 선택이 잘못'이라는 뜻이 아니라, 특정 조건의 순위를 범용 순위로 승격하는 것이 잘못이라는 뜻이다. https://doi.org/10.4315/JFP-22-054

[제안] 대체균의 결과를 자동으로 실제 대상균의 log 감소량 또는 안전 승인으로 변환하는 기능은 금지한다. 기질·온도·이력별 적합성은 적격 전문가의 외부 근거로 관리한다.

### 4.5 복잡한 모델도 실패한다: 3D 확률 열-사멸 결합과 영가설에 가까운 결과

[조건부/영가설 방향] Yabe, Abe, Muramatsu, Koyama & Koseki (2024), *Applied and Environmental Microbiology* 90(6), e00789-24. 건조 스트레스를 받은 E. coli O157:H7의 다진 쇠고기 실험에서 건조 스트레스가 내열성을 증가시키지 않았다고 보고했다. 일부 등온 비교에서는 스트레스군이 더 빨리 감소했다. 따라서 '사전 스트레스는 언제나 내열성 증가'라는 가정도 기각해야 한다. 해당 스트레스·균·기질 조건의 결과이며 다른 스트레스 이력과 동일시할 수 없다. https://doi.org/10.1128/aem.00789-24 ; https://pubmed.ncbi.nlm.nih.gov/38780259/

[조건부 반증] 같은 논문은 얇은 시료의 2D 모델과 두꺼운 햄버거의 온도 구배를 고려한 3D 모델을 비등온 실험에서 비교했다. log 생존비 RMSE가 각각 0.25–0.53 및 0.32–2.08 범위로 보고되었다(100회의 예측 시뮬레이션). 3D 실험에서는 초기 중심온도 잔차와 일부 직접 오염군 생존수의 과소예측이 있었다. 시료 두께와 실험 구성이 다르므로 RMSE만으로 3D 모델이 2D보다 열등하다는 직접 결론은 낼 수 없다. 또한 100개의 예측은 100개의 독립 식품 실험을 뜻하지 않는다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11218657/ ; https://doi.org/10.1128/aem.00789-24

[제안] 이 논문 Fig. 4의 중심 온도 실측-예측 비교와 Fig. 6의 생존비 실험-예측 비교를 별도 시험으로 취급한다. Fig. 5와 7의 내부 분포는 계산 결과이다. 전체 공간 최소를 측정했다고 보지 않는다. 불검출은 검출한계 미만의 검열자료로 처리한다. 영가설에 가까운 결과도 보존하며, 추정치의 비유의성이 동등성의 증명이라고 기록하지 않는다. 별도의 독립 실험실에서 이 연구를 반복한 직접 재현 결과: not found.

## 5. 실제 산업 사고와 규제적 반증 — 정상 시뮬레이션을 승인으로 착각하지 않기

[확립: 사고 조사] CDC의 2007년 MMWR 및 Juliao et al. (2013), *Clinical Infectious Diseases* 56(3), 376–382 (온라인 2012). 미국 상업 통조림 칠리소스 관련 보툴리눔 사고에서 FDA 조사관은 두 레토르트의 유지보수/운전 결함, 냉각수 밸브 및 경보 표시의 문제, 온도 측정장치 교정 문제를 발견했다. 공정 중 적절한 감시가 있었는지도 불확실해 정확한 과소처리 원인을 확정할 수 없었다. 선택된 팽창 캔 23개 중 20개에서 A형 독소가 확인되었다. 리콜 규모는 칠리소스 약 3,900만 캔, 다른 제품 포함 약 1억 1,100만 캔으로 보고되었다. 검사 대상 캔은 모집단의 무작위 표본이 아니므로 20/23을 전체 출하 오염률로 사용할 수 없다. https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5630a4.htm ; https://doi.org/10.1093/cid/cis901 ; https://stacks.cdc.gov/view/cdc/33883/cdc_33883_DS1.pdf

[미결] 이 사고는 특정 CFD나 D/z 구현에 오류가 있었음을 입증하지 않는다. 명목상 예정공정 및 정상 경계가 실제 설비·개별 캔에서 실현되었는지 알 수 없다는 반례이다. 당시 어떤 시뮬레이션이 사용되었는지, 실제 냉점 시계열, 개별 캔의 치사량 및 정확한 고장 인과경로: not found.

[제안] TAKT에서 정상 모델로 재현되지 않는 공정 이탈(센서 상태 불명, 확인되지 않은 열분포, 제품 추적의 공백, 이탈 로그 누락)을 시뮬레이션 성공과 독립된 실패로 표시한다. 자동 복구 후보를 실제 장비 제어명령이나 출하 승인으로 연결하지 않는다.

| 규정/자료 | 중요한 경계 | TAKT에 대한 비판적 의미 |
|---|---|---|
| FDA LACF 검사 가이드 22 | 레토르트의 열분포 확인을 제한된 제품 열침투 시험으로 대신하는 접근을 인정하지 않는다고 설명 | 제품 모델 정확도만으로 설비 전체를 검증했다고 표시 금지. https://www.fda.gov/guide-inspections-low-acid-canned-food-22 |
| 21 CFR 113.83 | 적격 전문가가 실제 생산 변동과 중요 인자를 반영하여 예정공정을 정하고, 필요할 경우 미생물 자료·열침투 계산·접종 용기 등 인정된 방법을 사용 | 수치 모델은 전문가 검토의 일부일 수 있지만 대체물 아님. https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 |
| 21 CFR 108.35(c)(2) | 공정 신고 자체가 FDA의 승인으로 간주되지 않으며, 적합성에 기본적인 조건을 의도적으로 변경할 때 적격 과학 권한자의 근거가 필요 | filing ID 또는 시뮬레이션 통과 여부를 규제 승인으로 번역하지 않음. https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35 |
| 21 CFR 113.89 | 예정공정 최소요건의 미충족이나 중요 인자 이탈에 대한 별도 평가·기록·제품 처리 절차 | 모델이 사후 추정 F를 높게 계산하더라도 이탈 기록을 삭제하지 않음. https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89 |

범위는 미국 규정상 해당 저산성 밀폐 식품에 한정된다. 한국 식품 유형별 허가/검사/출하 요구사항의 직접 확인: not found(본 조사의 관할 범위 밖). FDA의 일반적 열모델 RMSE나 F 상대오차 수치 합격선: not found.

## 6. 독립 검증과 기각 계약을 더 강하게 만들기

### 6.1 공개 자료를 실패 중심으로 다시 선정

| 데이터 ID | 출처와 확보 상태 | 평가 가능한 것 | 불가능하거나 아직 확인되지 않은 것 |
|---|---|---|---|
| C-H1 | Cho et al. (2015) Fig. 3–4, Table 2–3. 논문 PDF 텍스트 열람; 스크린샷 실패. https://doi.org/10.3746/pnf.2015.20.1.60 ; https://pdfs.semanticscholar.org/be5b/ef003a3222cf29a668dc976893f96147c5bd.pdf | 정지/회전 중심온도 및 F₀ 곡선의 디지타이즈 후보, 정지식 F 과대예측 반증 | 원시 CSV, 최소 경로 및 독립 생존수 실측: not found |
| C-H2 | Campbell & Ramaswamy (1992), 출판사 초록 및 FAO 서지. https://doi.org/10.1111/j.1365-2621.1992.tb05522.x | 기체 조건 변화에 따른 최저 F 위치 순위 검증 후보 | 전체 곡선/좌표/원시 파일 직접 확인: not found |
| C-H3 | Berry & Kohnhorst (1983), PubMed 원 논문 초록. https://pubmed.ncbi.nlm.nih.gov/30917469/ | 경계 변화의 f_h 및 F 순위 반증, 재현 계획 | 원시 온도 곡선 및 불확실성: not found |
| C-H4/K1 | Yabe et al. (2024), 공개 원문 인덱스 Results 및 Methods, Fig. 4와 6. https://pmc.ncbi.nlm.nih.gov/articles/PMC11218657/ ; https://doi.org/10.1128/aem.00789-24 | 중심온도 잔차, 별개 생존수 비교, 모델 공간 분포와 실제 관측 구분 | 그림 직접 접근 CAPTCHA/캐시 제한. 원시 온도·생존수 데이터 파일 확보: not found |
| C-K2 | Hassani et al. (2005, 2007), PubMed 원 논문 초록. https://pubmed.ncbi.nlm.nih.gov/15830664/ ; https://pubmed.ncbi.nlm.nih.gov/17612077/ | 비등온/등온 모형의 상대 성능과 실패 방향 | 전 실험의 원시 시계열: not found |
| C-K3 | Hildebrandt et al. (2016, 2020), 원 논문 초록 및 USDA ARS 기록. https://www.ars.usda.gov/research/publications/publication/?seqNo115=323221 ; https://pubmed.ncbi.nlm.nih.gov/32221564/ | 실험실/절차/회귀의 계수 차이, 재현성 관리 | 전체 실험실별 원표 및 코드: not found |
| C-K4 | Ahmad et al. (2022), 원 논문 초록. https://pubmed.ncbi.nlm.nih.gov/35723555/ | 대체균 순위 역전과 제품 의존성 | 동일 원료 로트와 동적 이력에 대한 완전 독립 자료: not found |
| C-O1 | CDC MMWR 및 Juliao et al., 사고 조사 보고서. https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5630a4.htm ; https://stacks.cdc.gov/view/cdc/33883/cdc_33883_DS1.pdf | 계측/설비/이탈/로트 상태의 실패 처리 회귀 시험 설계 | 과거 사고의 제품 열침투 이력과 정확한 원인: not found. 물리 모델 수치 교정 데이터로 사용 금지 |

이 표의 공개 그림은 접근 가능한 연구 자료 후보이지 이번 작업에서 수치화하고 실제로 예측 검증을 완료한 데이터가 아니다. 원시자료가 없는 경우 digitized_observation과 raw_observation을 구분하고, 그림에 축 단위/범례/불확실성/반복시험 정보가 부족하면 탐색용으로만 등록한다. 그래프에 나타난 계산선은 독립 실측점이 아니다.

### 6.2 무엇을 동결해야 '독립'인가

[제안] 단순히 시계열의 앞 80%와 뒤 20%를 나누는 것은 동일 런의 경계, 로트, 센서 편향을 공유한다. 다음 계층으로 분리한다.

| 비교 실험 | 사전에 동결할 것 | 기각 신호 |
|---|---|---|
| 수치 검증 | PDE/ODE, 단위, 시간·공간 분해능, 보존 허용차 | 수렴하지 않는 F, 보존 위반 |
| 경계 이력 재현 | 제품별 물성, 열전달 계수, 독립 측정된 경계 입력 | 봉인된 내부 온도 및 F에서 양의 편향 |
| 설정→제품 예측 | 설비 모델, 계측 가능한 입력과 의사결정 시점 | 미래 실제 경계나 냉점 이력을 요구하면 예측 실패 |
| 공간 검증 | 제품/용기의 위치 후보와 독립 프로브 배치 | 한 위치만 맞고 다른 중요 위치를 과대예측 |
| 생존수 검증 | 사멸계수·이력 모델, 대상과 기질, 검출한계 처리 | 별도 비등온 생존수가 과소예측됨 |
| 전이 검증 | 제외할 제품/포장/설비/운전 조건을 사전 등록 | 새 조건에서 F 과대평가 또는 범위 근거 부족 |
| 권한 검증 | 승인 상태의 외부 기록과 사용자 권한 | 모델의 공학 PASS가 승인/출하 상태를 바꾸면 설계 실패 |

CFIA 합의 지침의 §5.9–5.12는 냉점 위치 시험, 적어도 10개의 작동 열전대, 초기 냉점 및 중요 인자 결정 이후 적어도 두 번의 완전 반복과 변동 시 추가 반복을 권고한다. 이는 해당 지침의 시험 설계 관행이며 FDA의 모델 검증 표본수 법정 합격선으로 해석하지 않는다. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies

[수학적 도출/제안] 실패율의 분모는 독립 실험 단위이다. 실패가 0건인 n개의 독립 동일분포 Bernoulli 시험에서 실패확률 p에 대한 단측 상한은

$$
p_U=1-\alpha^{1/n}.
$$

신뢰수준 1−α. 이는 (1−p_U)^n=α의 도출이다. 예를 들어 이론적인 독립 시험 n=20, α=0.05이면 상한은 약 0.139이다. 같은 런의 센서 수천 점을 n으로 세거나 bootstrap 100회 예측을 100개의 실험으로 세면 부당하게 좁아진다. 이 수학 예시는 규제 허용 실패율이 아니다. 제품, 설비, 로트 및 가열 모드별 의존성이 있으면 그룹 단위로 분석하고 그 가정을 밝힌다.

### 6.3 과대평가 기각과 통과의 비대칭성

기존 일반 보고서는 d_F가 비교 불확실성을 넘으면 실패로 정했다. 이는 필수이나 충분하지 않다. 불확실성이 크면 결함을 검출할 수 없는 모델이 쉽게 통과처럼 보이는 역설이 있기 때문이다.

[제안] 독립 런 r, 측정 위치 j, 사전 지정 종료/중간 비교시각 k에 대해

$$
e_T(r,j,t)=\widehat T_{rj}(t)-T^{obs}_{rj}(t),\quad
d_F(r,j,k)=\widehat F_{rj}(t_k)-F^{obs}_{rj}(t_k).
$$

T 오차 [K], d_F [min]. F_obs는 실측 제품 온도에 **동일한** T_ref,z 및 구간을 적용한 파생 지표이며 생물학적 관측치가 아니다. N은 유효하게 시간 동기화된 온도 비교쌍의 개수,

$$
RMSE_T=\sqrt{N^{-1}\sum e_T^2},\quad
E_{T,+}=\max(0,\max e_T),\quad
r_F=d_F/F^{obs}\;(F^{obs}>0).
$$

r_F 무차원. F_obs가 검출/수치 분해능 이하일 때 비율 대신 절대차를 사용한다. R²가 높다는 사실이 E_T,+나 d_F의 크기를 제한하지 않는다(Cho et al., 2015). https://doi.org/10.3746/pnf.2015.20.1.60

불확실성은 온도 교정, 축전도, 위치, 시간동기, 수치적분 및 입력 계수에서 발생한다. 공통 교정편향 및 동일 온도계에 의한 상관을 보존한다. 두 F의 차이에서 공분산을 생략하지 않는다.

$$
u^2(d_F)=u^2(\widehat F)+u^2(F^{obs})-2\mathrm{Cov}(\widehat F,F^{obs}).
$$

u [min], Cov [min²]. 선형 전파가 부적절하면 상관을 보존한 불확실성 계산과 별도 모델 불일치를 반영한다. 근거가 되는 측정 불확실성 방법: NIST TN 1297, https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

**중요:** 비교 불확실성 U는 별도 계측·교정·수치 검증을 근거로 평가 전에 지정한다. 테스트 잔차가 크게 나온 다음 이를 U에 넣어서 통과시키는 것은 금지한다. 필요하다면 모델 불일치를 별도 예측 불확실성으로 추정하고 독립 데이터에서 다시 검증한다.

사전 정의한 비교 불확실성 구간 [d_F−U,d_F+U]와 공학적 허용오차 δ_eng≥0 [min]에 대해 아래처럼 상태를 구분한다. U는 필요한 포함확률과 다중 비교를 반영한다. δ_eng는 권한 있는 공학 검증 책임자가 해당 사용 목적에 대해 설정하는 값이지 FDA 안전 기준이 아니다.

| 조건 (중요 위치 및 모든 사전 지정 검증 런) | 모델 판정 |
|---|---|
| d_F−U>0인 지점이 하나라도 존재 | FAIL_OVERLETHALITY: 측정 불확실성을 넘는 양의 치사량 편향. 그 모델/범위는 기각 |
| 어느 지점의 d_F+U>δ_eng이나 위 FAIL 조건은 성립하지 않음 | INCONCLUSIVE: 과대평가를 배제하지 못함 |
| 모든 d_F+U≤δ_eng이며 U가 사전 설정한 분해능/정밀도 기준 이내 | F 비교 항목의 공학적 통과 후보 |
| 측정 위치/경로/기질·온도 범위·중요 인자 근거가 부족 | INSUFFICIENT_EVIDENCE 또는 OUT_OF_DOMAIN. 수치가 좋아도 미판정 |
| 온도/보존/계수/생존수 검증이 실패 | 해당 항목의 FAIL. F만 통과해도 전체 통과 불가 |

첫 번째 행의 실패는 다른 행에 우선한다. 예측 불확실성까지 고려해 비교하는 계약에서도 시험 범위를 넓혀 얻은 임의의 U가 실패를 상쇄하지 못하도록 사전 정밀도 상한을 둔다. 오차 허용치와 유의수준의 일반 FDA 기준: not found. [제안] 안전성에 민감한 비교에서는 δ_eng=0을 별도 엄격 시험으로 사용할 수 있으나 실제 출하 기준은 아니다. 다수 위치 및 시간의 가족 단위 오류는 사전 지정 방식으로 관리하며, 통계적으로 유의한 차이가 없다는 것만으로 동등하다고 보지 않는다.

### 6.4 시간 스텝과 비선형성의 실패

[수학적 도출] 동일 온도에서 일정한 양의 센서 편향 ΔT라면 F의 비는 \(10^{\Delta T/z}\)이다. 따라서 온도 오차의 부호 및 발생 시각이 중요하다. 선행 보고서의 해당 식을 다음 두 가지 반례 시험으로 확장한다.

(1) 오차가 열침투 초기보다 치사량 기여가 큰 구간에 집중되는 가상 이력을 만든다. RMSE가 같은 두 시계열의 d_F가 다를 수 있다. F 자체를 별도로 적분하여 확인한다.

(2) 시간 스텝 끝점만 샘플링하면 경계 변화의 내부 이력을 누락할 수 있다. 시간 t가 초인 계산에서 \(\Delta F=\int_{t_n}^{t_{n+1}}10^{(T(t)-T_\mathrm{ref})/z}dt/60\) [min]이다. 시간 스텝을 줄여 F의 수렴을 따로 확인한다. 중간 상태 저장 시 열상태뿐 아니라 누적 F 및 이력 의존 사멸 상태와 경로 ID를 복구한다. 시간 평균 온도에 지수함수를 적용하는 것과 지수의 시간 평균은 동일하지 않다.

이 두 반례는 특정 식품 처리 조건을 제공하는 것이 아니라 지수 적산 구현의 수학 검증이다. 근거: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f

## 7. TAKT에 추가할 실패 중심 기능과 테스트

[제안] 현재의 공통 물리 엔진이 갖는 열교환 네트워크 및 상태 저장 구조를 재사용하되, 별도의 증거 관문을 추가한다. 기존 열교환 검증 결과를 식품 열침투/미생물 모델의 정확도 검증으로 자동 승격하지 않는다.

| 테스트 ID | 실패 주입/반증 과제 | 기대 결과 |
|---|---|---|
| NEG-01 | 동일 설비 표시온도, 다른 국소 경계 및 포장 특성 | 제품 온도·최소 F를 다르게 계산하거나 불충분 정보로 표시 |
| NEG-02 | 센서 축 전도 및 위치 편향, 가열/냉각 편향의 방향 차이 | 작은 센서 잔차만으로 참온도 검증 금지 |
| NEG-03 | 정지식/회전식 김치찌개 비교 | 온도 적합도와 F 오차를 독립 판정, 정지식 실패를 숨기지 않음 |
| NEG-04 | 기체층·점도·가열 형태 변경 | 검증된 모델 범위를 넘으면 OUT_OF_DOMAIN, 중앙 냉점 기본값 무효화 |
| NEG-05 | 등온 D/z 모델을 별개의 비등온 시험에 적용 | 생존수 과소평가 탐지, 적응 효과의 가정 및 불확실성 표시 |
| NEG-06 | 동일 기질이나 실험실·방법이 다른 계수 등록 | 계수 충돌 경고; 방법의 차이를 삭제하지 않음 |
| NEG-07 | 대체균의 내열성 순위 역전 | 기존 순위로 자동 환산하지 않음 |
| NEG-08 | 같은 평균온도/RMSE, 다른 냉점 및 F | 평균 점수가 중요한 위치의 실패를 상쇄하지 않음 |
| NEG-09 | 큰 U와 양의 F 편향 | INCONCLUSIVE 또는 FAIL. U 확대를 성공 전략으로 사용할 수 없음 |
| NEG-10 | 사후 관측/미래 데이터/누락된 도착 시각 | 예측 모드에서 접근 차단. 재현 모드와 분리 |
| NEG-11 | 동일 런 센서·틱 또는 bootstrap 예측을 독립 시험으로 중복 집계 | 평가 분모 위반으로 기각 |
| NEG-12 | 정상 시뮬레이션과 실제 계측/이탈 기록의 공백을 동시 제공 | 공학 결과를 출하 판단으로 사용하지 않음 |

이 테스트는 문헌의 실패 형태를 번역한 공학 제안이다. 실제 설비 고장 재현 실험이나 미생물 실험을 수행했다는 뜻이 아니다. 증거의 핵심 출처: https://doi.org/10.3746/pnf.2015.20.1.60 ; https://doi.org/10.1111/j.1365-2621.1991.tb01984.x ; https://doi.org/10.4315/0362-028X-70.6.1457 ; https://doi.org/10.4315/0362-028X.JFP-15-496 ; https://doi.org/10.4315/JFP-22-054 ; https://doi.org/10.1093/cid/cis901 .

[제안] 출력 계약의 핵심 필드:

- model_version, product_package_equipment_envelope, intended_use, calibration_data_id, frozen_validation_id
- boundary_measurement_status, decision_time_information_id, sensor_installation_uncertainty
- min_temperature_candidate, least_lethal_path_status, spatial_coverage_status
- F_reference_temperature, F_z, target_organism_and_matrix_id, lethality_model_id, extrapolation_status
- positive_F_error, F_error_uncertainty, engineering_verdict, biological_validation_status
- external_scheduled_process_document_id, deviation_record_status, external_authority_status

마지막 세 상태는 모델 계산의 반환값으로 변경하지 않는다. 실제 공정 검토·운전·출하 절차에 관한 문서와 권한은 외부 전문가 및 사업자가 관리한다. 코드 상태에서 '공학 검증 통과'를 '안전함'과 동일한 enum으로 선언하지 않는다.

## 8. 반대 결론이 성립하는 조건과 조사 한계

### 8.1 비판을 지나치게 일반화하지 않기

- 전도형 단순 가열식은 제품과 형상 및 경계가 충분히 제한되면 유용하다. Smith & Tung의 수치 비교에서는 공식법의 오차가 주로 보수적이었다. https://doi.org/10.1111/j.1365-2621.1982.tb10137.x
- 일정한 특성의 고산성 가정용 병조림에 대한 Etzel, Willmore & Ingham (2015), *Food Science & Nutrition* 3(1), 25–31에서는 가열과 냉각 때 냉/온점이 반전되지만 통합 치사량이 열전대 위치에 크게 의존하지 않았다고 보고했다. 이는 일반 보고서의 기존 출처 중 이번에 반드시 유지해야 할 제한된 영가설 방향 결과이다. 산업 저산성 레토르트에 전이하지 않는다. https://doi.org/10.1002/fsn3.185
- Hassani et al. (2005)의 pH 4.0 조건에서 등온 기반 비등온 예측이 적절했다. 동적 적응 모델이 항상 필요한 것은 아니다. https://doi.org/10.4315/0362-028X-68.4.736
- Hildebrandt et al. (2020)과 Ahmad et al. (2022)은 절차 표준화 후 재현성 또는 일부 실험실 간 비유의적 차이도 보고했다. 따라서 재현 실패는 모든 D값의 무의미함을 입증하지 않는다. https://doi.org/10.4315/0362-028X.JFP-19-343 ; https://doi.org/10.4315/JFP-22-054
- Yabe et al. (2024)의 스트레스 실험은 내열성 증가가 관찰되지 않는 조건을 보여준다. 모든 스트레스 조건을 하나의 가중치로 단조 증가시키지 않는다. https://doi.org/10.1128/aem.00789-24

[미결] 특정 TAKT 제품에 단순 모델이 충분한지, 고해상도 모델이 유의하게 더 좋은지, 같은 물성 범위에서 동일 비용으로 정확도가 얼마나 개선되는지에 대한 독립 비교: not found. 이것이 다음 실험의 질문이다.

### 8.2 시드와 접근 한계

- FDA ITG 7, 1972, Sterilizing Symbols (D, Z, F): 원문 HTML 직접 열람. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f
- FDA/IFT, Kinetics of Microbial Inactivation for Alternative Food Processing Technologies: 제공된 원래 PDF 및 https://www.fda.gov/media/103619/download 모두 용량 제한으로 직접 열기 실패. 검색 인덱스에 수록된 원문의 Background(특히 제품 전체 열전달, 대상균/지표균 및 z 문제)를 확인했다. FDA의 공식 보고서 목록도 확인했다. PDF 전체를 직접 읽거나 그림을 확인했다고 주장하지 않는다. https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf ; https://www.fda.gov/food/chemical-contaminants-pesticides/safe-practices-food-processes
- IFT의 과학·기술 검토 자료와 FDA 법규는 다르다. 위 FDA 공식 목록은 IFT 패널의 역할이 과학·기술 검토이지 정책 결정이 아니라고 설명한다.
- 규제 원문·CFIA 기술 지침·CDC MMWR·출판사 및 PubMed 원 논문 초록을 대조했다. Cho 논문과 Juliao 논문의 PDF 텍스트를 열람했으며 스크린샷은 캐시 문제로 실패했다. Yabe 등의 PMC 및 일부 출판사 원문 직접 요청이 CAPTCHA, 403 또는 캐시 오류였으므로 원문 검색 인덱스와 초록에서 확인한 내용만 사용했다. 그림 원좌표는 추출하지 않았다. 실제 독립 예측 실험, 그래프 디지타이즈, 생산 코드 변경, 현장 승인은 수행하지 않았다.
- 이 보고서는 체계적 문헌고찰이나 모든 실패 논문의 포괄적 목록이 아니다. 유효범위에 대한 반례를 찾는 목적의 일반 웹 검색이다. 논문 간 결과 차이는 대체로 실험 조건 차이 또는 방법 의존성을 보여주며 직접 재현 실패라고 부를 수 있는 것은 교차 실험실 연구에 한정했다.

| 남은 증거 공백 | 결과 |
|---|---|
| 산업 레토르트 전체의 독립 실측 3D 온도장과 이동하는 최저 F 물질경로 원시 이력 | not found |
| C-H1/H4의 원시 센서 시계열·실측 생존수와 모든 교정 및 불확실성 메타데이터의 완전 공개 세트 | not found |
| 지정 TAKT 제품의 독립 열물성 및 대상균 계수 | not found |
| 특정 소형 모델과 다차원 모델의 동일 봉인 실험에서의 비교 결과 | not found / 미실행 |
| 전체 식품에 공통 적용 가능한 냉점 위치, 가열 속도, D/z 또는 허용 F 오차 | not found |
| 모델의 실제 공정 승인이나 출하를 자동으로 정당화한다는 FDA 근거 | not found; 위 규정은 별도 적격 권한자의 근거를 요구 |

## 9. 최종 매핑 — 이 관점이 우리 경우에 바꾸는 것

| 기존 접근에서 바뀌는 것 | 근거 URL |
|---|---|
| 중앙 냉점과 일정 열경계를 기본 확정값이 아닌 검증 대상 후보로 변경 | https://doi.org/10.1111/j.1365-2621.1992.tb05522.x ; https://doi.org/10.1006/fstl.1996.0011 ; https://doi.org/10.4315/0362-028X-46.6.487 |
| 잔류 기체, 두께, 점도, 운동 및 열분포를 독립 중요 인자로 기록하고 도메인 밖 전이 차단 | https://doi.org/10.1111/1750-3841.13963 ; https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| 열전대 교정뿐 아니라 설치·축 전도·응답 및 공간 미측정 오차를 검증 | https://doi.org/10.1111/j.1365-2621.1991.tb01984.x |
| 김치찌개 정지/회전 비교를 실패 벤치마크로 등록하고 높은 온도 R²로 F 오류를 상쇄하지 않음 | https://doi.org/10.3746/pnf.2015.20.1.60 |
| 등온 D/z와 비등온 생존 모델의 검증 분리, 이력 의존 상태의 선택적 도입 | https://doi.org/10.4315/0362-028X-68.4.736 ; https://doi.org/10.4315/0362-028X-70.6.1457 ; https://doi.org/10.1016/j.fm.2019.06.002 |
| 계수 레코드에 실험실·절차·회귀법·기질과 불확실성을 필수로 보존 | https://doi.org/10.4315/0362-028X.JFP-15-496 ; https://doi.org/10.4315/0362-028X.JFP-19-343 |
| 대체균의 범용 순위 가정과 미검증 z 환산을 금지 | https://doi.org/10.4315/JFP-22-054 ; https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf |
| 고해상도 및 확률 모델도 독립 온도/생존수 비교에서 기각 가능하게 함 | https://doi.org/10.1128/aem.00789-24 |
| 불확실성 내 과대평가를 자동 통과가 아닌 별도 미판정으로 처리; 증거 부족을 결과로 허용 | 공학적 제안 및 불확실성 근거: https://www.nist.gov/pml/nist-technical-note-1297 ; https://doi.org/10.3746/pnf.2015.20.1.60 |
| 레토르트 열분포·제품 열침투·공정 이탈·실제 출하 권한을 별개 관문으로 유지 | https://www.fda.gov/guide-inspections-low-acid-canned-food-22 ; https://doi.org/10.1093/cid/cis901 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35 |
