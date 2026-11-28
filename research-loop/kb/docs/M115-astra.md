---
id: M115-astra
question_id: M115
domain: manufacturing-processes
source: astra
title: 고로 축소 모델의 쇳물·슬래그·가스 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — IRON_BLAST_FURNACE 행의 공정 모델·실측 연결 한계
---
# M115 · 고로 축소 모델의 쇳물·슬래그·가스 수지
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:58:30 KST
- 질문 문서: queue/M115-blast-furnace.md

## 요약

- **확립**. 쇳물(hot metal) 생산량은 투입 철에서 슬래그·분진으로 간 철과 노내 철 재고 증가분을 빼고, 쇳물의 철 질량분율로 나누어 구한다. [1][2]
- **관행·제안**. 배합이 안정적인 기간의 누적 출선량을 예측하고, 가스 조성과 열수지를 함께 검사한다. 문헌의 쇳물 1 t 기준 표는 환산 시험에 쓸 수 있지만 개별 출선 시각을 알려주지는 않는다. [1][2][3]

## (a) 공정 경계와 측정

**관행·제안**. 경계는 장입구·송풍구에서 출선구·슬래그 배출구·노정가스(top gas) 출구까지로 정한다. 열풍로를 경계 밖에 두고 열풍의 엔탈피만 들여온다. 원료 로트와 출선 회차에 시각을 붙이고 원자료를 아래 단위로 보존한다. [1][2][3]

| 위치·기록 | 관측 방법과 분모 |
|---|---|
| 광석·소결광·펠릿 | 장입 저울의 로트별 순질량(kg)에 건량 환산계수를 곱한다. 대표 시료는 ISO 3082 절차로 준비하고 총철은 ISO 2597-2 적정법으로 분석한다. 이 방법의 적용 범위는 Fe 질량분율 30–72%다(2019년). [4][5] |
| 코크스·미분탄·융제(flux) | 별도 계량한 kg, 수분, 건량당 탄소·회분, 융제의 CaO·MgO 등 분석값을 저장한다. 탄산염으로 넣으면 분해되어 나가는 탄소와 산소도 장부에 포함한다. [1][2] |
| 열풍·산소·가스 | 유량, 온도, 압력, 산소 부화율, 수분을 같은 구간으로 적분한다. 표준부피에는 기준 온도·압력 및 건식/습식을 붙이고, 노정가스 분석의 CO·CO₂·H₂와 유량을 짝짓는다. [1][3] |
| 출선·출재 | 용기 총중량에서 빈 용기 질량을 빼고 쇳물 Fe·C·Si·Mn 및 슬래그 산화물 조성을 회차별로 연결한다. 분진·슬러지 회수량과 재순환 경계를 따로 표시한다. [1][2] |

## (b) 환원, 열수지와 부산물

**확립**. 철 원소에 대해 한 시간 구간의 장부는 `m_H=(Σ m_i w_Fe,i − m_S w_Fe,S − m_D w_Fe,D − ΔI_Fe)/w_Fe,H`이다. m은 구간 질량(kg), w는 해당 흐름 중 원소의 질량분율(kg/kg), H·S·D는 쇳물·슬래그·회수 분진 등 기타 출구, I는 노내 재고(kg Fe)다. 산화철로 보고된 슬래그 값은 원소 Fe 기준으로 환산한다. 한 구간의 유입과 출선을 바로 대응시키려면 ΔI가 무시될 만큼 긴 창이라는 가정이 필요하다. [1][2][3]

**확립**. 간접환원의 총괄 반응은 Fe₂O₃ + 3CO → 2Fe + 3CO₂, 수소 환원은 Fe₂O₃ + 3H₂ → 2Fe + 3H₂O다. 직접환원의 단순 항 FeO + C → Fe + CO도 두고 반응진행량 ξ(kmol)에 화학양론계수를 곱해 각 성분의 몰수를 갱신한다. 건식 가스의 이용 지표 η_CO = n_CO₂/(n_CO+n_CO₂)는 무차원이며 탄산염 분해 등 다른 CO₂ 발생원을 분리해야 광석 환원량과 연결된다. [1][2][3]

**확립·제안**. 같은 기준온도와 생성엔탈피를 쓰면 `ΔU = Σ_in n_j h_j(T) − Σ_out n_j h_j(T) − Q_loss + W_in`이다. n은 구간 kmol, h는 생성·현열·필요한 상변화를 포함한 MJ/kmol, U는 노내 에너지(MJ), Q_loss는 외부로 빠진 열(MJ), W_in은 외부에서 한 일(MJ)이다. 정상창에서는 ΔU≈0으로 둔다. 생성엔탈피에 포함한 반응열을 다시 더하면 같은 열을 두 번 센다. 열손실과 환원 분담률을 모두 미지수로 두려면 독립된 가스 조성·온도 관측이 필요하다. [1][3]

**관행·논쟁**. 공정 장부에는 슬래그 질량, 가스량과 회수 가능한 화학에너지를 각각 출력한다. 환경부하 귀속은 별도 결정이다. worldsteel은 대체 제품 생산을 회피한 양만큼 공제하는 시스템 확장(system expansion)을 적용한다. 이를 쓰려면 실제 수출량과 대체 공정을 지정한다. 질량 배분을 선택하면 제품 j의 몫은 m_j/Σm_product이며, 어느 배분법을 쓰든 물질수지 자체는 같다. [1][6]

## (c) 계수와 적용 범위

| 분류 | 근거가 있는 조건 | 해석 |
|---|---|---|
| 관행·대표 배합 | Harvey(2020) 표 2의 괴광·펠릿·소결광 품위는 각각 61.0, 65.5, 57.8 질량% Fe다. [2] | 원료 종류별 입력 예다. 같은 품위에서도 맥석 조성이 다르면 융제 요구량과 출재량이 달라진다. [2] |
| 관행·산업 검증 영역 | Zhang 등(2025) 표 4의 4,966 m³ 고로에서 열풍 1,200–1,240 °C, 수분 10–20 g/m³, 미분탄 100–180 kg/tHM, 천연가스 0–30 m³/tHM였다. tHM은 쇳물 1 t다. [3] | 표의 범위는 특정 고로의 자료 범위다. [3] |
| 관행·모델 민감도 | 같은 논문의 그림 6에서 미분탄 180 kg/tHM일 때 천연가스를 5 m³/tHM 늘린 계산의 코크스 감소량은 4–5.8 kg/tHM였다. [3] | 이 유한차분을 다른 송풍·산소 조건의 보편 대체율로 쓰지 않는다. [3] |

**관행·한계**. 기동·정지, 배합 급변, 출선 사이 재고 축적에는 정상상태 해만으로 시간 지연을 정할 수 없다. 모형이 음의 재고를 요구하거나 열수지와 가스 조성을 동시에 맞추지 못하면 결과에 적용 범위 이탈을 표시한다. [1][3]

## (d) 공개 수지와 불확도

**확립·표 확인**. Suzuki 등(2015) 표 2의 소결광 1,254, 기타 광석 339, 코크스 385, 미분탄 112는 모두 kg/tHM이다. 표 3(a)의 참조 열에서 쇳물 Fe 945.60 kg/tHM, 전체 슬래그 266.77 kg/tHM, 전체 고로가스 2,171.30 kg/tHM를 읽을 수 있다. 표 3(b)의 참조 엔탈피는 쇳물 9,820, 슬래그 890, 가스 5,277 MJ/tHM이며 화학 성분이 포함된다. [1]

**확립·재계산**. 표 3(b)의 열손실은 모델 900과 참조 744 MJ/tHM로, 참조 대비 편차가 약 +21%다. 논문이 기술한 총괄 일치도를 개별 열 항목의 정밀도로 옮길 수 없다. 표 2–3은 실제 조업 기반 참조치와 계산값의 비교다. **찾지 못함** — 해당 표에 대응하는 개별 저울·유량계·분석기의 교정 불확도와 시각별 원시 기록. [1]

## (e) 미사용 기간 검증

**관행·검증안**. 계수 추정에 쓰지 않은 연속 조업 기간 하나를 출선 결과 열람 전에 지정한다. 앞선 안정 기간에서 철 손실률, 열손실과 재고 초기화 규칙을 고정하고 검증 기간에는 로트별 건량·총철, 송풍·산소·미분탄 이력 및 초기 재고만 입력한다. 목표는 기간 누적 쇳물 t와 슬래그 kg/tHM, 가스 CO 건식 몰분율이며, 실제 쇳물 순질량은 채점에만 사용한다. [1][2][3]

**관행·판정안**. 생산 화면이 구별할 최소 출선량 차이를 T(t)로 사전 선언한다. 교정·반복 계량에서 얻은 차이의 확장불확도 U(t)를 사용해 |예측−실측|+U≤T일 때 통과로 정하고, T와 U를 정할 근거가 없으면 판정을 보류한다. 질량 기준이 이미 쇳물 1 t로 정규화된 표 2–3은 계산 회귀시험에만 쓴다. **찾지 못함** — 위 입력 이력과 독립 출선량 전체를 함께 제공하는 공개 검증 회차. [1][3][7]

## 출처

[1] K. Suzuki 등 · Quantitative Evaluation of CO₂ Emission Reduction of Active Carbon Recycling Energy System for Ironmaking by Modeling with Aspen Plus · 2015 · https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en
[2] L. D. D. Harvey · From Iron Ore to Crude Steel: Mass Flows Associated with Lump, Pellet, Sinter and Scrap Iron Inputs · 2020 · https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_pdf/-char/en
[3] X. Zhang 등 · Operation Window and Carbon Emission of the Blast Furnace with Natural Gas and Pulverized Coal Co-injection · 2025 · https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/ja
[4] ISO/TC 102/SC 1 · ISO 3082, Iron ores — Sampling and sample preparation procedures · 2017 · https://www.iso.org/committee/51024/x/catalogue/
[5] ISO · ISO 2597-2, Iron ores — Determination of total iron content · 2019 · https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/43/74312.html
[6] worldsteel · About life cycle thinking · 2026년 갱신 자료 · https://worldsteel.org/sustainable-steel/life-cycle-thinking/about-lca-lci/
[7] S. Phillips·M. Krystek · Assessment of Conformity, Decision Rules and Risk Analysis · 2014 · https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 철·맥석·가스·열 장부를 같은 기간으로 맞추고 표 2–3으로 단위를 검사한다. | [1](https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en) · [2](https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_pdf/-char/en) · [3](https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/ja) |
| 광석 샘플링과 건량 기준 철 분석 조건을 저장한다. | [4](https://www.iso.org/committee/51024/x/catalogue/) · [5](https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/43/74312.html) |
| 부산물 회수량과 대체배출 공제를 따로 표시한다. | [1](https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en) · [6](https://worldsteel.org/sustainable-steel/life-cycle-thinking/about-lca-lci/) |
| 누적 출선량의 허용오차를 검증 전에 고정한다. | [3](https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/ja) · [7](https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis) |
