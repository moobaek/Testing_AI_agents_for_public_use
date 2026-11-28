---
id: M129-astra
question_id: M129
domain: manufacturing-processes
source: astra
title: 임시 건조와 본 건조의 경화도 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_DRY_A,SENSOR_PAINT_DRY_B,SENSOR_PAINT_MAIN_DRY 행의 공정 모델·실측 연결 한계
---
# M129 · 임시 건조와 본 건조의 경화도 판정
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:10 KST
- 질문 문서: queue/M129-paint-cure.md

## 요약

[관행·모델 제안] 임시 건조, 대기, 본 건조, 출구 냉각을 연속된 제품 온도 이력으로 읽고 배합별 반응 전환율(degree of cure, α)을 누적한다.[1–4] 액상 도료의 잔류 휘발분은 독립 상태로 넘긴다.[1–4]
[확립] 미경화 시료 대비 잔류 반응열은 열량 기준 전환율을 준다.[3,5,6] 용매 왕복 문지름(solvent double rub)은 별도의 도막 성능 시험이며, ASTM D5402의 공개 설명에는 모든 도료에 적용되는 합격 횟수가 없다.[3,5,6]
[관행] 판정은 실제 경로에서 가장 덜 경화된 위치의 열량 결과와 제품별 요구 성능을 함께 사용한다.[3,5–7]

## (a) 공정 경계와 계측

| 항목 | 필요한 입력과 채취 방법 |
|---|---|
| 온도와 시간 | [관행] 얇은 면과 열용량이 큰 보강부 등 대표 위치의 금속 표면에 열전대(thermocouple)를 부착하고 공기 채널도 따로 기록한다. 분사 후 초기 상태, 각 존 진입·퇴장, 중간 대기와 냉각을 같은 시계로 기록한다. 최고 금속 온도(peak metal temperature, PMT)는 이력의 최댓값이고 체류시간(s)은 두 이벤트의 시각 차이다.[3,6,7] |
| 배합 | [관행] 수지·가교제·촉매·안료·로트, 혼합 시각, 보관과 선행 가열을 명시한다. 미경화 기준 시료는 같은 조성으로 확보한다. 다른 반응계의 속도 계수와 단위 질량당 반응열을 섞으면 전환율의 분모가 달라진다.[1–3,6] |
| 두께와 시편 | [관행] 측정 좌표마다 도장층과 기재를 기록하고 금속 기재의 건조도막 두께(µm)는 적용 재질에 맞는 비파괴식 두께계로 측정한다. 임시·본 건조 출구에서 각각 동반 시편을 채취해 열량 측정 시각까지 추가 가열·냉각 이력을 남긴다.[3,7,8] |
| 증발 여부 | [관행] 액상 배합은 도장 질량·기준 건조 고형분으로 휘발분을 확인한다. 무용매 분체라면 배합 증빙을 근거로 초기 용매량을 0으로 둘 수 있다. 분체의 용융 및 흐름과 화학반응 시작은 별도 사건이다.[1,3,4] |

## (b) 질량 감소와 화학반응의 방정식

[확립·수지] 단위 도장면적당 용매량 s(kg/m²)는 ds/dt=−Jv로 감소한다.[3,4] Jv는 외부로 나가는 순질량 플럭스(kg/(m²·s))이다.[3,4] ASTM D2369 휘발분 시험은 주어진 가열 후의 질량차를 측정한다.[3,4] 가교(cross-linking)는 열을 방출하면서 질량 변화가 작을 수 있어 이 차만으로 α를 추정할 수 없다.[3,4]

[확립] ASTM E2160-04(2012) §5.2는 시험 전까지 진행된 반응 분율을 열경화성 수지의 경화도 지표로 사용할 수 있다고 설명한다.[9]

[확립·정의] 시차주사열량계(differential scanning calorimeter, DSC)에서 기준선을 보정한 동일 반응의 미경화 총발열량 H₀, 부분경화 시료의 잔류발열량 Hr을 같은 건조 배합 질량 기준 양의 크기(J/g)로 두면 α측정=1−Hr/H₀이다.[1,3,4] 열유속 q̇(W/g)를 적분하는 방식에서는 α(t)=α입구+∫q̇dt/H₀이다.[1,3,4] 용매 증발, 용융 피크, 분해가 반응 피크와 겹치면 이 등식으로 얻은 값의 반응 선택성이 약해진다.[1,3,4]

[관행·축약식] 단일 반응 배합의 출발 모델은 dα/dt=A exp[−E/(R·Tp)](1−α)ⁿ이다.[1–3] A(s⁻¹)는 빈도인자, E(J/mol)는 겉보기 활성화 에너지, R은 기체상수(J/(mol·K)), Tp(K)는 그 위치의 제품 온도, n과 α는 무차원이다.[1–3] 각 스텝에서 I=∫A exp[−E/(R·Tp(t))]dt를 구한다.[1–3] n=1이면 미반응분 r=1−α에 대해 r다음=r현재 exp(−I), n≠1이면 r다음=[r현재^(1−n)−(1−n)I]^(1/(1−n))이다.[1–3] n<1에서 괄호가 0에 도달하면 r=0으로 정지한다.[1–3] 다음 존은 직전 존의 α로 시작한다.[1–3]

[관행·선택] 등온 DSC에서 속도가 먼저 올라갔다가 내려가면 자기촉매(autocatalytic) 후보 (k₁+k₂αᵐ)(1−α)ⁿ를 비교한다.[3] kj=Aj exp(−Ej/RTp), m은 무차원이다.[3] 저온 유지와 후기 확산 제한에서 오차가 커지면 단일식을 계속 외삽하지 말고 해당 단계의 DSC 데이터를 추가한다.[3] 이 식도 배합별 경험 모델이다.[3]

## (c) 문헌 계수와 실패 조건

| 출처와 배합 | 발표값과 해석 |
|---|---|
| Liu 등(2012), 폴리에스터/트리글리시딜 이소시아누레이트(TGIC) 분체 | [확립·비등온 DSC 적합] E=65.71 kJ/mol, A=8.50×10⁶ min⁻¹(초 단위 환산 1.42×10⁵ s⁻¹), n=0.95가 한 세트다. 승온률 외삽에서 겔화·피크·후경화는 113, 146, 195 °C였다. 세 온도는 임의의 제품에 대한 등온 유지시간을 주지 않는다.[1] |
| Wang 등(2019), EWA1113 분체 | [확립·비등온 DSC 적합] E=92.14 kJ/mol, n=0.93, 승온률 외삽 피크 159.6 °C이다. 같은 논문의 이론 경화 온도 구간은 EWA1113 133.2–232.2 °C, PWA1221 151.6–232.2 °C로 구분된다. 두 논문의 E 범위 65.71–92.14 kJ/mol은 배합 간 관측 폭으로만 사용한다.[1,2] |
| GRN 918 에폭시 분말 | [확립·측정] Maguire 등의 표 2에서 총반응열은 184 J/g, 비교 분말 HZH01R은 138 J/g이다. GRN 918은 등온과 비등온 DSC를 함께 맞추고 저온 반응항을 추가했다. 이 재료는 복합재용이어서 코일 도료의 반응열·계수로 전용할 수 없다.[3] |

[관행·한계] α는 정의상 반응 진행만 나타내므로 과열에 따른 손상까지 설명하지 않는다.[1,3,4,7] 제품의 온도 이탈은 별도 상태로 표시한다.[1,3,4,7] 유리화·후기 확산 제한, 잔류 용매, 막과 기재 사이의 온도차가 큰 조건에서는 하나의 위치·반응식으로 전 도막을 판정하기 어렵다.[1,3,4,7]

## (d) 제품 온도와 짝지은 공개 결과

| 위치 | 검증에 읽을 값 |
|---|---|
| Daraskevich 등 미국 특허 표 1·2 | [확립·출원인 시험] 표 1이 배합, 표 2가 PMT·체류·메틸에틸케톤(methyl ethyl ketone, MEK) 왕복 파괴 횟수를 짝짓는다. PMT 450 °F(232.2 °C), 7 s에서 대조군/실시예 1은 40/92회, 같은 PMT 25 s에서는 100/135회였다. 표의 체류는 PMT에 노출한 시간이다. 각 값은 해당 배합에서의 마찰 종말점이다.[6] |
| Maguire 등 그림 4–8, 표 2·3 | [확립·저자 검증] 그림 5는 등온 DSC 신호, 그림 6·7은 전환율 비교, 그림 8은 120 °C까지 승온·대기, 냉각, 120 °C 재가열, 180 °C 최종 경화의 이력이다. 저자가 DSC에서 재현한 3단계 말 Hr=142 J/g이므로 1−142/184=0.228이었다. 모델 0.240과의 차이는 약 +1.2%p이다. 이는 저자의 재현 시험 결과다.[3] |
| 온도·종말점의 불확도 | [확립·기기 사양] 현장 계측 후보 Elcometer 215 본체는 0–500 °C에서 정확도 ±0.5 °C, 분해능 0.1 °C이다. 여기에 열전대·부착 위치·접촉 지연 오차를 따로 평가한다. 표 2 특허 시험의 온도 교정 불확도와 rub 횟수의 반복 표준편차는 찾지 못함. 이 현대 기기 사양을 과거 특허 시험에 소급 배정할 수 없다.[5–7] |

[관행·불확도] 잔류열과 총열이 독립이면 u²(α)≈[u(Hr)/H₀]²+[Hr·u(H₀)/H₀²]²이다.[3] 같은 베이스라인·교정에 의한 공분산이 있으면 −2Hr·cov(Hr,H₀)/H₀³ 항을 더한다.[3] 실제 시편의 질량·기준선·반복 측정으로 u를 평가한다.[3] 그림 8의 22.8% 값에 대응하는 합성 확장불확도는 찾지 못함.[3]

## (e) 독립 단계 이력으로 검증

[관행·제안] 같은 배합의 미경화·중간 경화 DSC로 계수를 식별하고 고정한다.[1,3,4,7] 별도 생산일의 ‘임시 건조→대기 중 냉각→본 건조’ 한 부품 이력 전체를 보류한다.[1,3,4,7] 입력은 입구 α와 s, 위치별 실제 Tp(t), 두께, 로트와 채취 시각이다.[1,3,4,7] 검증일에는 두 출구의 α와 Hr(J/g)을 먼저 예측해 두고 채취 시편의 DSC 결과를 나중에 연다.[1,3,4,7]

[관행·사전 판정] 주 지표는 위치·단계별 e=100(α예측−α측정), 단위 %p이다.[3,5–7] 양의 오차는 실제보다 더 경화되었다는 판정이므로 따로 보고한다.[3,5–7] 검증 전에 별도의 제품 승인 시험으로 정한 최소 α와 목표 α의 차이에서 DSC 및 온도 이력에 따른 불확도를 빼서 허용 오차를 고정한다.[3,5–7] 양의 여유가 없으면 데이터가 적합 판정을 지지하지 못한다.[3,5–7]

[관행·제품 판정] MEK 시험은 배합별 용매, 천, 왕복 정의와 요구 횟수를 먼저 고정한다.[5,6] 임시 건조는 재도장 요구조건, 본 건조는 최종 사용 요구조건과 비교한다.[5,6] 공개 시험의 92회 또는 135회를 우리 제품 문턱으로 삼을 근거는 찾지 못함.[5,6]

## 출처

1. H. Liu, G. Shan, P. Pan · Curing behavior of powder coating of polyester resin · 2012 · <https://hgxb.cip.com.cn/EN/abstract/abstract12253.shtml>
2. Wang Wenxue 외 · Curing Kinetics Analysis of Polyester/TGIC Powder Coatings · 2019 · <https://www.cn-pci.com/EN/10.12020/j.issn.0253-4312.2019.12.41>
3. J. M. Maguire 외 · Characterisation of Epoxy Powders for Processing Thick-Section Composite Structures · 2018 · <https://www.research.ed.ac.uk/files/45797019/Final_Manuscript_JMAD_Maguire_et_al_.pdf>
4. ASTM International · D2369-24, Standard Test Method for Volatile Content of Coatings · 2024 · <https://store.astm.org/standards/d2369>
5. ASTM International · D5402-19(2024), Assessing the Solvent Resistance of Organic Coatings Using Solvent Rubs · 2024 · <https://store.astm.org/standards/d5402>
6. Daraskevich 외 · Low Temperature Cure Coating Composition and Method Therefore, US6602552B1 · 2003 · <https://patentimages.storage.googleapis.com/af/35/5c/159e9be8c03cbe/US6602552.pdf>
7. Elcometer · Elcometer 215 Oven Temperature Profiling System, Technical Specification · 발행연도 확인 못 함 · <https://www.elcometer.com/en/elcometer-215-oven-temperature-profiling-system.html>
8. ASTM International · D7091-22, Nondestructive Measurement of Dry Film Thickness · 2022 · <https://store.astm.org/standards/d7091>
9. ASTM International · E2160-04(2012), Standard Test Method for Heat of Reaction of Thermally Reactive Materials by Differential Scanning Calorimetry · 2012판 §5.2 · <https://store.astm.org/e2160-04r12.html>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| [관행] 실제 제품 온도 이력을 부품 위치별로 적분하고 임시 건조의 α를 본 건조에 넘긴다. | [1](https://hgxb.cip.com.cn/EN/abstract/abstract12253.shtml), [3](https://www.research.ed.ac.uk/files/45797019/Final_Manuscript_JMAD_Maguire_et_al_.pdf), [7](https://www.elcometer.com/en/elcometer-215-oven-temperature-profiling-system.html) |
| [관행] 배합별 미경화 기준열과 두 출구의 잔류열을 같은 건조질량 기준으로 비교한다. | [1](https://hgxb.cip.com.cn/EN/abstract/abstract12253.shtml), [3](https://www.research.ed.ac.uk/files/45797019/Final_Manuscript_JMAD_Maguire_et_al_.pdf), [4](https://store.astm.org/standards/d2369) |
| [관행] 사용 성능 판정은 배합별 왕복 시험과 독립 열량 검증을 함께 쓴다. | [3](https://www.research.ed.ac.uk/files/45797019/Final_Manuscript_JMAD_Maguire_et_al_.pdf), [5](https://store.astm.org/standards/d5402), [6](https://patentimages.storage.googleapis.com/af/35/5c/159e9be8c03cbe/US6602552.pdf) |
