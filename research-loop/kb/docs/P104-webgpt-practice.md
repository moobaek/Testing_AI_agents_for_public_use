---
id: P104-webgpt-practice
question_id: P104
domain: common-engine
source: webgpt-practice
title: 석고 가습 뒤 탈착 시 수분 이력의 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 첫 가습 종료점 이외 탈착·열결합 미검증
---
# P104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P104 보완 연구 — 습도 반전 후 석고 탈습의 산업 시험·계측·상용 해석기 관점

조사일: 2026-11-29. Deep Research 미사용. 기존 총론을 GitHub에서 읽고, 중복되는 학술 이력 모델 비교와 Saskatchewan 단일 주기 계산을 반복하지 않았다. 기존 보고서의 접근 경로: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md. 이번에는 시험기관의 실제 물성 발주 항목, 국가·산업 표준, 공개 핸드북 물성, 상용 프로그램의 입력 및 검증 계약, 벤더 장비 자료와 실용 시험사례에 집중한다. 정량 수치는 출처별 조건과 함께 적으며, 별도의 산술 계산과 구현 제안은 구분한다.

## 0. 실무 판정 — 모델보다 먼저 시험 기준량과 물성의 출처를 고정한다

**권고: 흡습 단일 곡선을 갖는 상용 HAM(heat, air, moisture) 방식의 기준 모델을 유지하되, 석고 제품별 건량의 정의·피복의 투습 저항·습도 의존 투과성·스캐닝 상태를 각각 독립된 재료 계약으로 관리한다. 실제 제품 온도와 질량을 동시에 검증하기 전 자동 설정값 탐색의 정확도 승격은 보류한다.**

| 판단 항목 | 실무 근거와 결론 |
|---|---|
| 이력은 반드시 모든 산업 해석기에 들어가는가 | 아니다. WUFI의 공개 저장함수 문서는 대표 단일 곡선 근사를 설명한다. DELPHIN 6.0 파일 명세는 주 흡·탈습 함수를 구분한다. 어느 쪽도 특정 석고 시편의 반복 탈습 정확도를 자동 보증하지 않는다. https://wufi-wiki.com/mediawiki/index.php/Details:MoistureStorageFunction ; https://tud.qucosa.de/en/api/qucosa%3A27249/attachment/ATT-0/ |
| 가장 큰 계측 위험 | ORNL의 석고 시험에서 건조 프로토콜에 따른 구조수 손실과 불충분한 건조가 모두 발생했다. 습도·온도·건조시간·화학상 기록 없이는 절대 잔류수분을 비교할 수 없다. https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf |
| 설계에 쓸 수 있는 실무 수치 | ASHRAE Fundamentals 2025 Ch.26 §4.5 Table 6의 무도장, 프라이머, 라텍스 피복 석고판의 RH별 투습도. 범용 물성이지 제품 보증치가 아니다. https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch26/F25_Ch26_si.aspx |
| 표준이 주는 것 | ASTM C1498 평형 저장함수, ISO 12572·ASTM E96/E96M 투습성, JIS A 1470-1 반복 흡·탈습의 시험 체계. 모델 계수의 정확도 또는 임의 반전에 대한 합격 오차는 별개다. https://store.astm.org/standards/c1498 ; https://www.iso.org/standard/64988.html ; https://store.astm.org/e0096_e0096m-24a.html ; https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+A+1470-1%3A2014 |
| 새로운 공개 검증 단서 | Lim & Maskell(2021)의 석고 플라스터 2주기 시험과 온도/RH 독립 변화 결과. 논문은 CC BY. 그러나 질량과 **제품 자체 온도**의 동기화 원시 시계열은 not found. https://doi.org/10.1177/01436244211025431 ; https://researchportal.bath.ac.uk/en/publications/development-of-methods-to-measure-the-potential-of-a-plaster-to-r/ |

프로젝트 내부의 37점 가습 비교와 65/100 성숙도, 독립 실험 정확도 인정 0건은 제공된 프로젝트 설명에 따른다. 외부 검증 성과로 환산하지 않는다. 기존 총론에서 단일 주기 H1의 질량 개선이 아크릴 피복 대조 사례로 전이되지 않았고 온도 극값 시각도 개선되지 않았다는 결과를 출발점으로 삼는다. 기존 총론의 코드 자체를 이번에 재실행하지 않았다. 기존 파일 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md

범위: 경화된 이수석고 기반 보드·플라스터가 공기와 교환하는 수증기 영역. 소성, 결정수 탈수, 액상 침수, 표면 응축, 경화 중 수화는 별도 물리 모델이다. 특히 건량 측정 중의 화학상 변화를 단순 수분 탈습으로 취급하지 않는다. 이는 ORNL 시험과 DVS 벤더의 별도 탈수 실험이 직접 뒷받침한다. https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf ; https://surfacemeasurementsystems.com/downloads/application-note-112/

## 1. (a) 현장이 발주하고 측정하는 양의 정의

### 1.1 출하/공정 의사결정과 관측 단위

건조기의 다음 공급 온도·습도·유량 및 종료 시점을 결정하는 단위는 제품/시편 하나(또는 동질 로트)이다. CAD의 면이나 메시 셀은 물리 계산 단위이지 독립 실험 표본이 아니다. 비교시험 단위는 specimen_id, lot_id, run_id, coating_id, cycle_id를 포함한 시편 시험이다. 이 정의는 P104 구현 제안이며, 물성 측정과 제품 조건별 투습 시험을 분리하는 ISO 12572의 목적과 맞는다. https://www.iso.org/standard/64988.html

$$
u=\frac{m-m_d}{m_d},\qquad w=\rho_d u,\qquad
p_v=\phi p_{\rm sat}(T),\qquad \phi=\frac{RH[\%]}{100}.
$$

m, m_d: kg, m_d는 결정수가 보존된 약정 건량; u: kg 교환수/kg 건조재; w: kg 교환수/m³ 제품 겉보기 체적; rho_d: kg/m³; p_v: Pa; T: K; phi: 무차원. ISO 12570은 건조법에 의한 함수율 측정, ASTM C1498은 습도별 평형 함수량 측정의 근거다. 포화 수증기압 정의의 참고는 ASHRAE Fundamentals 2017 SI Ch.1. https://www.iso.org/standard/2444.html ; https://store.astm.org/standards/c1498 ; https://handbook.ashrae.org/handbooks/f17/si/F17_Ch01/f17_ch01_si.aspx

| 기록 | 관측/결정 시점의 정보 | 사용 금지 또는 분리할 정보 |
|---|---|---|
| 재료 | 제품명, 제조사/로트, 코어/종이/도장, 건량 절차, 시험 성적서, 노출 두께·면적, 초기 함수율 | CAD 이름만 보고 다른 석고의 물성을 자동 대체 |
| 공기 경계 | 현재까지 T_air, RH_air, p, 속도; 이후 예정 레시피 | 제어 평가에서 미래 실측치를 미리 제공 |
| 제품 관측 | 시편 질량, 표면 T, 지정 깊이 T, 선택적으로 내부 RH | 챔버 T를 제품 T로 표기 |
| 결정 | 허용 최대/평균 잔류 수분과 최대 온도, 도달시간 및 소비에너지 | 시험 후 허용치를 성능에 맞춰 조정 |
| 보존 상태 | 각 셀 수분과 온도, 흡·탈습 방향, 반전 기억, 시계와 외부 결합상태 | 외부 RH가 뒤집혔다는 이유로 전 셀 이력을 동시에 초기화 |

표의 구분은 구현 설계다. 실제 측정법의 근거: Fraunhofer IBP의 흡착/탈착 물성 시험 및 투습 시험 서비스, 실용 챔버 시험 Lim & Maskell(2021). https://www.ibp.fraunhofer.de/en/building-physics-testing/moisture-storage-sorption.html ; https://www.ibp.fraunhofer.de/en/building-physics-testing/water-vapor-transmission-properties.html ; https://doi.org/10.1177/01436244211025431

### 1.2 결정수 손실과 수분 기준량의 오류 — 실제 현장에서 더 중요한 반례

Wilkes, K. E.; Atchley, J. A.; Childs, P. W. (2004), Effect of Drying Protocols on Measurement of Sorption Isotherms of Gypsum Building Materials, ASHRAE Buildings IX, ORNL 공개 회의논문, Table 1, 3, 4 및 Drying Experiments 절. https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf

ORNL 실험의 건조 감량은 다음과 같다(분모는 해당 건조 전 시편 질량; 함수율 표의 건량 기준 분모와 혼동하지 말 것). 일부 전처리 조건은 다르므로 서로 동일한 시편의 통제 반복 시험은 아니다.

| 건조 조건 | 석고판 코어 감량(%) | 완성 wallboard 감량(%) | 외장 sheathing board 감량(%) |
|---|---:|---:|---:|
| 40°C, 약 0.2% RH | 16.8 | not found (표 공란) | 15.2 |
| 23°C, 약 0.5% RH | 0.25 | 0.57–0.64 | 0.68 |
| 40°C, 11–12% RH | 0.09–0.13 | 0.21 | not found (표 공란) |

출처: 위 Wilkes et al.(2004) Table 1. 40°C 저습 조건에서는 결정수 손실이 나타났고, 40°C 비교적 높은 RH 조건은 흡습수 제거가 부족했다. 저자들은 해당 석고 재료군의 기준량을 위한 23°C 저습 건조를 권고한다. 이는 현행 모든 석고의 절대 안전 조건이나 모든 표준의 대체 절차라는 뜻이 아니다. 장기 극건조 역시 해당 재료의 화학상 변화를 확인해야 한다. 동일 논문에서는 30°C 건조에서도 장기 결정수 손실을 관찰했다. https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf

**정량적 오류 구조**(자체 유도). 실제 결정수가 보존된 m_d에서 부적절한 건조로 구조수 비율 f가 사라졌는데 이를 새 건량 m'_d=(1-f)m_d로 사용하면, 화학상이 변하지 않은 원래 제품의 질량 m=m_d(1+u)를 비교할 때

$$
u'=\frac{m-m'_d}{m'_d}=\frac{u+f}{1-f},
\qquad u'-u=\frac{f(1+u)}{1-f}.
$$

f, u 무차원이다. 이는 잘못된 기준량만으로 양의 수분 편향이 생기는 산술 관계다. 실제 화학상까지 달라져 재흡수·재수화가 일어나면 이 간단한 변환만으로 복원할 수 없다. 그래서 m_d_protocol, phase_before, phase_after, mass_basis를 재료 카드에 강제한다. ORNL의 시험은 문제 발생의 근거이지 f를 모든 로트에서 고정하라는 근거가 아니다. https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf

관련 산업 응용: Schwotzer, M.; Ahmed, S. J.; Iacomi, P.; Weidler, P. G., KIT/Surface Measurement Systems, DVS Application Note 112, Influence of humidity and temperature on the drying kinetics, phase composition and morphology of gypsum (원문 발행연도 명시 확인 not found). 25–60°C 저습 탈수 시험에서 질량 변화와 XRD/SEM의 상·형태 정보를 함께 조사한다. 공정의 화학상 변화 판단에는 유용하나 일반적인 상온 흡·탈습의 스캐닝 계수로 사용할 수 없다. https://surfacemeasurementsystems.com/downloads/application-note-112/ ; https://surfacemeasurementsystems.com/wp-content/uploads/2026/03/DVS-Application-Note-112.pdf

## 2. (b) 실무 표준과 벤더가 실제로 제공하는 모델 구성

### 2.1 시험표준을 역할별로 분리

| 표준/지침, 판본 | 실제 필요한 산출물 | 해당 자료로 확정할 수 없는 것 |
|---|---|---|
| ASTM C1498-04a(2023), ASTM C16.33, 공개 서지/범위 | 일정 온도에서 평형 흡습·탈습 자료, 시험 조건 및 건량 | 반전별 과도 응답, 스캐닝 법칙의 고유 계수. https://store.astm.org/standards/c1498 |
| ISO 12570:2000, 제1판, 개정사항 포함 확인 필요 | 건조법에 의한 수분함량의 기준 | 해당 석고에서 결정수 보존이 자동 보장된다는 주장. https://www.iso.org/standard/2444.html |
| ISO 12571:2021, 제3판 | 흡습성 저장함수의 물성시험 | 온도 극값과 반복주기 예측의 합격 오차. https://www.iso.org/standard/79595.html |
| ISO 12572:2016, 제2판 및 Amd 1:2024 | 등온 cup 시험, 투습도·투습계수, 표면층 포함 가능, 제품 사양/생산관리 | 시험 RH와 다른 범위의 투습성, 액상 확산, 순간 표면전달계수. https://www.iso.org/standard/64988.html |
| ASTM E96/E96M-24a, ASTM C16.33, 공개 서지/범위 | 중량법 수증기 전달률, dry/wet cup의 선택 | 서로 다른 시험조건의 측정값이 같은 값이어야 한다는 가정. https://store.astm.org/e0096_e0096m-24a.html |
| JIS A 1470-1:2014, 2024 재확인, §7–9 및 Annex JA | 12h 흡습+12h 탈습 일주기 시험, 표면저항 및 보고, 주기시험 | 임의 공장 시간 프로파일의 모델 계수 및 제품 T 검증. https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+A+1470-1%3A2014 ; https://www.intertekinform.com/en-us/standards/jis-a-1470-1-2014-625121_saig_jsa_jsa_1435474/ |
| ISO 24353:2008 및 Amd 1:2021; NORDTEST 2005 DTU R-127 | 등온 습도 변화 성능, 서로 다른 반복 프로토콜의 결과 | 다른 RH 진폭·시간·유속에 대한 MBV 직접 전이. https://www.iso.org/standard/42167.html ; https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ |
| ANSI/ASHRAE 160-2021, 공개 목적·범위 및 2024 addendum | 건물 습해 관련 해석절차·입력·출력 평가의 계약 | 공장 석고 건조 종료·내부 T의 제품 허용치. https://resourcecenter.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes ; https://www.ashrae.org/technical-resources/standards-and-guidelines/standards-addenda |
| JCGM 100:2008, GUM; JCGM 106:2012 | 측정불확도 산정, 적합성 판정의 불확도·오판 위험 구분 | P104의 숫자 허용오차 자체. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |

표준의 저작권이 있는 전문은 구매/정식 접근 대상이다. 공개 서지와 기술 설명을 이용했으며, 유료 전문의 조항 전체를 읽었다거나 표준 적합성을 인증한 것이 아니다. 특히 ASTM의 상세 조건은 원문 구매 및 시험기관 확인이 필요하다. SEMI, VDA, SAE, VDI에 이 특정 경화석고의 스캐닝/주기별 제품 T 합격기준을 직접 제공하는 규격: not found. 관련 없는 자동차/반도체 표준을 끼워 넣지 않는다.

### 2.2 실제 시험기관의 물성 발주 단위

Fraunhofer IBP Hygrothermics 시험서비스(공개 서비스 페이지, 발행연도 not found)는 DIN EN ISO 12571에 따라 23°C, 50/65/80/93/97% RH 등의 조건에서 흡·탈습 평형을 측정하고 WUFI용 재료별 저장함수를 산출한다. 더 많은 시험 조건도 협의할 수 있다. 같은 기관의 ISO 12572 투습시험 예시는 23°C에서 dry cup 0↔50% RH, wet cup 50↔93% RH; 원형 직경 90/100/200 mm 등의 시편을 취급한다. 두 페이지 모두 DAkkS 유연 인정 DIN EN ISO/IEC 17025를 표시한다. 이는 서비스 제공 조건이지 임의 제품의 정확도 보증값이 아니다. https://www.ibp.fraunhofer.de/en/building-physics-testing/moisture-storage-sorption.html ; https://www.ibp.fraunhofer.de/en/building-physics-testing/water-vapor-transmission-properties.html

권고 발주서(우리의 설계): (1) 결정수 보존 건량 및 화학상 확인, (2) 온도별 주 곡선 2개, (3) 중간 RH에서 뒤집는 부분 곡선 및 중첩 반전, (4) 피복 전후 RH별 투습, (5) 열전도율·비열의 수분 의존성, (6) 동일 시편 시험기에서 동기화된 질량/제품 T 데이터, (7) 측정불확도와 반복수, 원자료의 재사용 조건. 기존 표준 시험으로 1–4 중 일부를 발주할 수 있지만 스캐닝과 내부 온도까지 포함하는 일괄 표준 서비스 또는 가격은 not found. 근거: 위 두 서비스, ASTM C1498, ISO 12572, Lim & Maskell(2021). https://store.astm.org/standards/c1498 ; https://www.iso.org/standard/64988.html ; https://doi.org/10.1177/01436244211025431

### 2.3 상용 HAM 프로그램에서 관찰되는 단순화와 차이

| 솔루션·문서 | 실제 공개 입력/기능 | P104 해석 |
|---|---|---|
| Fraunhofer WUFI, Wufiwiki Details:MoistureStorageFunction | RH-수분함량 표와 구간 선형보간. 대표 흡습 곡선 또는 평균 곡선으로 이력을 근사하고 저장함수의 온도 의존성은 생략한다고 설명 | 단일 곡선을 실무 기준으로 삼을 근거. 해당 문서의 일반적 단순화가 석고의 반전 예측에 충분하다는 증거는 아님. https://wufi-wiki.com/mediawiki/index.php/Details:MoistureStorageFunction |
| DELPHIN 6.0 Material File Specification, Vogelsang, S.; Fechner, H.; Nicolai, A., TU Dresden 기술보고서, §5.7 Table 8, §5.8 | Theta_l(RH)_ad와 _de 및 모세관압 표현을 구분; 저장과 전달 함수를 다른 항목으로 취급. 비이력은 _de 항목 사용 | 주 가지를 재료 카드에 독립 저장하는 산업 도구 사례. 현재 사용 버전이 어떤 부분 스캐닝 방정식을 실행하는지와 석고의 검증 계수는 not found. https://tud.qucosa.de/en/api/qucosa%3A27249/attachment/ATT-0/ |
| COMSOL Multiphysics 6.4, Moisture Transport > Building Material, 식 (7-1),(7-2); 6.3 Heat Transfer > Building Material 식 (6-3),(6-4) | 사용자 정의 w(phi), 함수율 의존 D_w, 증기 투과계수 또는 저항계수, 온도 입력; 열전도·수분 열용량·잠열 전달 | 일반 비등온 전달 템플릿의 근거. 기본 w(phi) 입력만으로 반전 기억을 제공한다는 증거는 not found. https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_mt_features.10.03.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.008.html |
| COMSOL 6.3 Theory for Moisture Transport in Porous Media | 평형과 비평형 기체/액체 수분 전달을 구분 | 국소 평형이 실패할 때 별도의 상태/전달 모델로 전환한다. https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.076.html |

실무와 학술 모델의 간극은 명확하다. 공개 WUFI 문서는 계산을 위한 단일값 저장함수의 장점을, DELPHIN 명세는 복수 주 가지의 데이터 표현을, COMSOL은 사용자 재료함수와 열연성의 확장 경로를 보여준다. 이들은 제품별 스캐닝 실험, 독립적 열량 측정 또는 설정값 최적화 성능을 대체하지 않는다. 이 해석은 위 제품 문서 범위에 한정한다. 최신 모든 버전의 기능 유무를 단정하지 않는다.

### 2.4 공통 엔진 인터페이스 — 보존량과 실무 시험값으로 연결

기존 총론의 스캐닝 수분용량 모델 H1의 구체식은 반복하지 않는다. 상용 도구에서 공통으로 보이는 저장/전달 분리를 이용해 다음 계약을 제안한다.

$$
w=W(\phi,T,H),\quad \xi_H=\left.\frac{\partial W}{\partial\phi}\right|_{T,H},
\quad p_v=\phi p_{\rm sat}(T).
$$

H: 반전 상태/기억(모델별 구조), xi_H: kg/m³ per RH fraction. 주 곡선 W_a, W_d와 중간 반전에서 측정된 국소 접선 또는 별도의 이력 연산자를 저장한다. 주 곡선 사이 범위를 보존하면서 반전 때 w,T를 연속적으로 유지하는 것은 구현 제약이다. 부분 곡선이 없으면 H1을 연구 후보 상태로 표시하고, 단일 곡선 B를 보존한다. DELPHIN 명세 및 기존 총론의 Goossens(2003), TU Eindhoven 학위논문 §6.6 참고: https://tud.qucosa.de/en/api/qucosa%3A27249/attachment/ATT-0/ ; https://doi.org/10.6100/IR571306

투습 실측을 전달 모델로 변환하는 실무 핵심은 cup의 정상상태 기울기다. 아래는 ISO 12572와 ASHRAE Fundamentals Ch.26 §4.5, Table 6의 물리량을 SI 단위로 정리한 관계다.

$$
j=\frac{1}{A}\left|\frac{dm}{dt}\right|,\qquad
P=\frac{j}{|p_{v,1}-p_{v,2}|},\qquad
\delta_p=P L,\quad \mu=\frac{\delta_{\rm air}}{\delta_p},
\quad s_d=\mu L.
$$

| 기호 | 단위·의미 |
|---|---|
| j | kg/(m² s), 정상 수증기 전달 플럭스 크기 |
| A | m², 유효 시험 면적 |
| P | kg/(m² s Pa), 제품/층 투습도(permeance) |
| L | m, 균질층 두께 |
| delta_p | kg/(m s Pa), 투습계수(permeability); SI 차원은 s와 동등 |
| mu | 무차원, 정체 공기 대비 확산저항 |
| s_d | m, 등가 공기층 두께 |

delta_p=P L은 균질층에서만 그대로 쓴다. paper/paint 포함 완성판은 제품 P를 사용하거나 별도 피복층 저항을 역산할 수 있다. cup 시험의 공기층·가장자리·표면저항 보정 여부를 확인해야 한다. 출처: https://www.iso.org/standard/64988.html ; https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch26/F25_Ch26_si.aspx ; https://www.ibp.fraunhofer.de/en/building-physics-testing/water-vapor-transmission-properties.html

1차원 유한체적 근사(이 보고서의 설계; 단일 셀 사이의 직렬저항으로 유도):

$$
R_f=\frac{1}{\beta_p}+R_{\rm coat}+\frac{\Delta x}{2\delta_p},
\quad
j_{\rm in}=\frac{p_{v,\infty}-p_{v,i}}{R_f},
\qquad R_{\rm coat}=\frac{1}{P_{\rm coat}}.
$$

$$
\dot w_i=\frac{j_{i-1/2}-j_{i+1/2}}{\Delta x},\qquad
C_i\dot T_i=\frac{q_{i-1/2}-q_{i+1/2}}{\Delta x}+L_v\dot w_{v,i}.
$$

beta_p: kg/(m² s Pa), R_f: m² s Pa/kg, dx: m, j_in: kg/(m² s), q: W/m²의 감열전도 플럭스, C_i: J/(m³ K), L_v: J/kg, w_v는 순수증기 교환으로 증가한 저장수량(kg/m³). 마지막 열수지 식은 상변화 없는 고체와 수증기 흡·탈습 지배 구간의 감열·잠열 근사다. 액상 이동과 기체 엔탈피까지 명시적으로 풀면 엔탈피 보존으로 확장하고 잠열을 중복 계산하지 않는다. 열전도 q=-lambda grad T, lambda(W/(m K)), 열용량 C_i≈rho_d c_d + w_i c_w, 비열 c(J/(kg K)). 온도 의존 포화압 때문에 같은 RH라도 공급온도가 다르면 p_v가 다르다. 저장함수 자체의 온도 의존성 dW/dT 및 흡착열 보정은 별도 물성이다. 근거: COMSOL Heat Transfer in Building Materials 및 Moisture Transport, ASHRAE Ch.26. https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.008.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_mt_features.10.03.html ; https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch26/F25_Ch26_si.aspx

표준의 cup 투습도 P는 **재료를 가로지르는 저항**을 나타내고, 경계막 beta_p는 **공기-표면 교환 저항**을 나타낸다. 두 계수는 단위가 같아도 동일한 물성이 아니다. P에 이미 포함된 코팅/표면 보정을 다시 더하지 않는다. 이 구분은 수식의 저항 합성에서 나온다. 시편의 풍속·피복·노출 형상이 달라지면 beta_p를 별도 계측한다. 일반화된 석고 beta_p 범위: not found (기존 총론의 특정 시험장치 값 이외). 온도·반전별 과잉 흡착열, 재료별 함수율 의존 액상 D_w의 실무 표준 보증 범위: not found.

## 3. (c) 실무에서 얻을 수 있는 숫자와 전이의 한계

### 3.1 ASHRAE 산업 핸드북에서 독립적으로 확인한 RH별 투습도

ASHRAE Handbook—Fundamentals (2025), SI, Chapter 26, §4.5 Table 6. 해당 표의 원 시험 출처는 Kumaran, M. K. (2002), A thermal and moisture transport database for common building and insulating materials, ASHRAE RP-1018 final report, National Research Council Canada. Table 6 및 시험조건 설명을 함께 확인했다. 원보고서의 상세 원측정 파일은 not found; 이 표는 공식 핸드북을 통해 확인한 수치다. https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch26/F25_Ch26_si.aspx

아래는 두께 12.5 mm, 무도장 기본판 건조 밀도 625 kg/m³에 관한 표의 값이다. P의 단위는 ng/(Pa s m²)이고 1 ng=10⁻¹² kg이다. RH는 cup 양쪽의 평균 RH이다. 10/30/50/70/90% 값은 보고서에서 직접 각각 독립 시험한 값이 아니라 핸드북이 설명하는 보간/외삽 결과다. Kumaran 측정 조건은 23°C, 평균 25% dry cup, 평균 75%, 85% wet cup.

| 12.5 mm 판 피복 | RH 10% | 30% | 50% | 70% | 90% |
|---|---:|---:|---:|---:|---:|
| 무도장 wallboard | 2340 | 2720 | 3190 | 3760 | 4470 |
| 프라이머 1회 | 680 | 1490 | 2200 | 2890 | 3590 |
| 프라이머 1회+라텍스 2회 | 110 | 210 | 400 | 800 | 1650 |

출처: 위 ASHRAE 2025 Table 6, Kumaran(2002). ASHRAE 자체가 일반 물성표는 제조사 제품값을 대신하지 않는다고 주의한다. 수치의 활용은 조건별 초기 민감도 시험이다. 10%와 90% RH에서 무도장/프라이머+라텍스의 P 비는 각각 약 21.27 및 2.71; 50%에서 7.975이다(위 값의 자체 나눗셈). 동일한 상수 코팅 보정비를 전체 RH에 적용하면 적어도 이 자료를 재현하지 못한다.

무도장 제품 P를 균질 등가층으로 변환한 예(자체 계산, 실제 코어 고유값이 아님):

$$
\delta_{\rm eff}(10\%)=2340(10^{-12})(0.0125)=2.925\times10^{-11},
$$

$$
\delta_{\rm eff}(90\%)=4470(10^{-12})(0.0125)=5.5875\times10^{-11}
\ {\rm kg/(m\,s\,Pa)}.
$$

50% RH 라텍스 피복의 초과 등가 저항을 무도장 대비로 추정하면(피복 외 다른 저항이 같다는 가정)

$$
R_{\rm coat,eff}=(400\cdot10^{-12})^{-1}-(3190\cdot10^{-12})^{-1}
\approx2.19\times10^9\ {\rm m^2\,s\,Pa/kg}.
$$

이 값은 이 제품의 예시 역산이다. 독립 측정한 코팅 물성이나 실제 스캐닝 모델에서의 beta_p가 아니다. 재료 수분 저장용량, 두께, 내부 RH 분포, 공기측 저항이 다르면 동일한 P 비가 건조시간의 비가 되지도 않는다. 위 관계는 §2.4의 직렬저항 유도와 ASHRAE 표에서 계산했다.

### 3.2 기준량과 표면층에 따른 저장함수 차이

ORNL Wilkes et al.(2004) Table 3에서 23°C, 약 0.5% RH로 전처리한 wallboard core와 완성판의 평형 흡습 함수율을 다음처럼 필요한 일부 조건만 비교했다.

| 시험 RH | 코어 건량 기준 % | 완성판 건량 기준 % |
|---|---:|---:|
| 32.9% | 0.18 | 0.51 |
| 75.4% | 0.34 | 1.02 |
| 97.4% | 1.43 | 3.39 |

출처: https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf . 이 표는 흡습 곡선이지 탈습/부분 반전 곡선이 아니다. 코어를 종이 피복 완성판과 동일 재료로 취급하면 저장량도 크게 달라질 수 있다. 두 번째 예로 40°C, 11–12% RH 건조 후 완성판의 32.9% RH 함수율은 0.18%, 75.4% RH는 0.61%였다(Table 4). 건량 프로토콜을 반드시 함께 기록한다. 이 숫자는 고습 평형 특성이 급해지는 이유를 점검하는 후보 자료이며 P104 제품으로 전이할 공통 탈습 계수가 아니다.

### 3.3 계측 장비 선택: 마이크로 재료 특성과 실제 제품을 구분

| 장비/시험 | 공개 수치와 운용 | 한계 |
|---|---|---|
| Surface Measurement Systems DVS Adventure | 벤더 웹 사양: 5–85°C, 0–98% RH, low/high mass balance 분해능 0.01/0.1 µg, 최대 하중 1/5 g, 6h 온도 안정성 ±0.2°C | 사양은 제품 온도 센서 정확도나 시편 전체의 측정불확도가 아니다. https://surfacemeasurementsystems.com/products/dvs-adventure/ |
| proUmid/MT 다중 시료 DVS | Mettler Toledo 소개: 3 mg–220 g 시료, 최대 23개 병렬, 프로그램식 RH 변화 및 실시간 중량, 데이터 export 기능 | 같은 측정기 전체 환경 오차는 시료 수를 늘린다고 독립이 되지 않는다. 구체 제품 구성 확인 필요. https://www.mt.com/us/en/home/perm-lp/market-organizations/usa/DynamicVaporSorption.html ; https://proumid.com/products/dynamic-vapor-sorption/ |
| Fraunhofer 시험실 | 23°C 다단계 RH 및 cup 환경, 시험성적서 발급 | 주문별 계수 불확도·비용 not found. https://www.ibp.fraunhofer.de/en/building-physics-testing/moisture-storage-sorption.html ; https://www.ibp.fraunhofer.de/en/building-physics-testing/water-vapor-transmission-properties.html |
| 실제 판 챔버+저울+제품 센서 | Lim & Maskell(2021)의 챔버 사례는 150×150×20 mm 시편, 1분 데이터 취득, 정적 챔버 정확도 ±0.1 K 및 ±1 RH 퍼센트포인트 | 동적 정확도와 실제 제품 내부 온도는 별도 검증해야 함. https://doi.org/10.1177/01436244211025431 |

장비 사양은 공급업체 주장으로 표기한다. 최대 하중, 표시 분해능, 안정성, 교정 불확도, 시편 실제 온도 정확도를 구별한다. DVS로 작은 시료의 평형 함수/부분 반전을 확인하고, 별도의 제품 형상 시험으로 면전달과 내부 열지연을 측정하는 조합을 추천한다. 수분 이동 길이가 달라지므로 분쇄 시료의 속도계수를 판 전체에 그대로 전이하지 않는다. DVS의 평형/시간응답 역할은 https://proumid.com/products/dynamic-vapor-sorption/ ; COMSOL의 공간 수분전달 설명은 https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.076.html .

실무상 허용 영역: 재료 종류, 피복, 건조 프로토콜, 실제 측정 RH/T의 볼록 범위만 1차 예측 범위로 사용하고 외삽은 별도 표시한다는 제안이다. RH 90% 또는 95%라는 한 숫자를 모든 석고의 액상 전환 기준으로 쓰지 않는다. 결로/액상 접촉 또는 결정수 손실 위험이 있으면 추가 물성·화학상 검사로 보낸다. 상용 프로그램의 흡습/모세관 구간 구분: https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.076.html ; 석고 탈수 위험: https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf

## 4. (d) 공개 실험·산업 데이터: 무엇이 실제로 이용 가능한가

기존 총론의 Saskatchewan, Cascione, Ramos 등 자료는 이미 검토되었으므로 신규 자료와 실무용 참고값 위주로 분류했다. 다음에서 공개 읽기 가능, 기계판독 수치, 실측과 모사, 라이선스는 서로 다른 판정이다.

| 자료 | RH 반복·질량·온도 포함 여부 | 접근/권리/한계 | 권장 사용 |
|---|---|---|---|
| Lim, K. D.; Maskell, D. (2021), Building Services Engineering Research & Technology 42(5), 559–566. https://doi.org/10.1177/01436244211025431 | 석고 및 점토 플라스터, RH 또는 온도를 독립적으로 변화, 시험당 24h×2주기, 3시편; 질량 응답 그림 및 집계 표 2/3 | Bath 기관 서지에 논문 CC BY 명시. 동기화 raw CSV, 실제 챔버 전 구간 수치 로그, 제품 내부 T 로그의 별도 공개 여부는 not found. 동시 RH/T 변화의 일부 결과는 수치 조합이며 동일 물리 실험이 아니다. https://researchportal.bath.ac.uk/en/publications/development-of-methods-to-measure-the-potential-of-a-plaster-to-r/ | 외기 온도·RH별 질량 진폭/위상 검증; 제품 T timing에는 사용 금지 |
| Wilkes, Atchley, Childs(2004), Buildings IX, ORNL. https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf | 건조조건별 질량 변화, 평형 함수율 표 및 건조시간 그래프. 다주기 RH 반전+제품 T 원자료는 아님 | 무료 열람 PDF, © ASHRAE 2004, raw CSV/재배포 허가 not found | 건량 및 화학상 오류 검사, 흡습 평형 물성 보조 |
| NRC Canada, HygDbM, Codification of Material Properties for Building Adaptation to Climate Change. https://nrc.canada.ca/en/research-development/products-services/software-applications/hygrothermal-database-building-materials-hygdbm | 34종 건축재료에 5종 물성(열전도, 저장함수, 흡수, 수증기/공기 투과); 공통 입력 확보 경로 | 서비스 사용 전에 라이선스 동의 요구. 실제 석고 개별 레코드, 원시 반복 기록, 재배포 권리 not found; 서비스 페이지 본문 재열기 오류로 검색에서 확인된 공개 소개 범위만 이용 | 물성 발주/등록 후보; 원시 실험 검증 자료로 세지 않음 |
| ASHRAE 2025 Ch.26 §4.5, Kumaran(2002) RP-1018. https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch26/F25_Ch26_si.aspx | 피복 및 RH별 투습 표, 정리된 물성 | 웹 핸드북 열람 가능. 독립 시편의 cyclic raw traces 아님. 공개 읽기와 재배포 권한 구별 | 독립 물성 민감도 |
| Schwotzer et al., DVS Application Note 112. https://surfacemeasurementsystems.com/downloads/application-note-112/ | 저습·온도별 화학상 탈수, 질량 및 XRD/SEM | 공개 벤더 설명/PDF; 원시 자료 및 별도 재사용 조건 not found | 결정수 손실 탐지용 제외/전환 조건 |
| Sontag, L.; Nicolai, A.; Vogelsang, S. (2013), Qucosa, Validation of the solver implementation of the hygrothermal simulation program DELPHIN, urn:nbn:de:bsz:14-qucosa-128968. https://bauklimatik-dresden.de/en/software/delphin/documentation/validation-of-calculation-algorithms-with-the-hamstad-benchmarks/ | HAMSTAD 1–5 수치 검증; 열/수분 분포와 해석기 비교 | 업체 공개 결과 그림; 석고 제품 실측이 아니다. | solver 수치 검증 |
| Michael, J. C. (2009), University of Saskatchewan MSc thesis Appendix B; James, Simonson, Talukdar, Roels(2010), Int. J. Heat Mass Transfer 53, 3638–3654. https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 | 기존 총론에서 확인한 1회의 가습+탈습과 깊이별 온도 및 질량 수치 | 기관 PDF 열람 가능. 단일 주기 표이며 동기화된 다주기 raw CSV/별도 권리 not found. | 기존 총론의 단일 주기 참고 비교에 한정 |

신규 검색은 JIS/ASTM/ISO/ASHRAE, NRC, ORNL, Fraunhofer, COMSOL, DELPHIN, SMS, proUmid, Bath 기관 자료 및 Zenodo/Mendeley/Data repository 키워드로 수행했다. 이번에 새롭게 확인한 반복 시험 자료도 요구한 **동일 시편에서 반복 습도 반전의 수치 질량과 실제 제품 T를 함께 제공하는 파일**에는 미달한다. 그 파일과 명시적 기계 처리/재배포 라이선스: **not found**. 존재하지 않는다는 뜻은 아니다. 표·그림을 무단 원자료로 재배포하지 않으며, 그림을 추출할 때는 라이선스와 추출 오차를 함께 기록한다. 일부 PDF의 페이지 화면 확인 요청이 오류로 실패하여 ORNL 및 DELPHIN 등은 검색/공개 텍스트 표를 확인했다. 벤더 소프트웨어를 직접 실행하거나 실험실에 문의하지 않았다.

## 5. (e) 재현 비교와 사전 판정 계약

### 5.1 신규 공개 실용시험의 제한적 실제 수치 비교

Lim & Maskell(2021), BSERT 42(5), pp.559–566, Methods, Tables 2–3. https://doi.org/10.1177/01436244211025431

시험 조건: 한 면 노출 150×150 mm, 20 mm 두께, 23°C/50% RH 전처리 후 챔버, RH 33–75% 조건의 사인형 습도 변화, 일정 온도 레벨 19/23/28°C. 24h 주기, 2주기씩, 3시편. 논문 Methods에서 대조용 NORD 시간배치 서술과 사인파 설명의 고습/저습 시간 배치가 일치하지 않는 부분이 있으므로 실제 프로그램/기록을 얻기 전 고정 스텝 프로파일을 원문 대신 재구성하지 않는다. 출처 위 논문. 실제 관측 프로그램이 미래에 주어지면 시간축을 잠근다.

논문의 표 2는 질량 응답의 진폭과 **프로그램된 습도 극값에 대한 질량 극값 시각 차**를 제공한다. 이 수치를 이용해 온도 고정 기준 B0와 간단한 온도 보정 B1의 전이 가능성을 시험한다. 이는 온도 극값 자체의 평가가 아니다. 19,23°C 수치로 B1의 선형 온도 기울기를 정하고 28°C를 미조정 외삽 대조로 쓴다. B0는 23°C 값을 고정한다. 이미 공개된 표를 읽은 뒤 지정한 pseudo-holdout이며 맹검·독립 로트가 아니다. B1은 스캐닝 모델 H1을 대체하는 것이 아니라 온도 보정을 단순 회귀로 처리할 때의 위험을 드러내는 실무 대조다.

$$
\widehat y_{B0}(T)=y_{23},\qquad
\widehat y_{B1}(T)=y_{23}+(T-23)\frac{y_{23}-y_{19}}{23-19}.
$$

y의 성분: 탈습/흡습 질량 진폭(g/m²), 각 응답 시각 offset(h). B0/B1의 수치는 본 보고서 산술이며 학술 연구의 모델 예측값이 아니다.

| 지표 | 19°C 관측 | 23°C 관측 | 28°C 관측(대조) | B0 @28°C | B1 @28°C | B0 오차 | B1 오차 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 탈습 진폭(g/m²) | 28.7 | 29.3 | 46.7 | 29.3 | 30.05 | -17.4 | -16.65 |
| 흡습 진폭(g/m²) | 21.0 | 23.2 | 34.5 | 23.2 | 25.95 | -11.3 | -8.55 |
| 탈습 질량 offset(h) | 4.0 | 3.5 | 3.8 | 3.5 | 2.875 | -0.3 | -0.925 |
| 흡습 질량 offset(h) | 3.0 | 3.0 | 3.0 | 3.0 | 3.0 | 0 | 0 |

관측 출처: https://doi.org/10.1177/01436244211025431 Table 2. 산술 재현: 각 행에서 28°C 예측 B1=23°C 값+5/4×(23°C 값−19°C 값); 오차=예측−관측. 진폭의 두 성분 평균 절대오차는 B0 14.35, B1 12.60 g/m²; offset의 평균 절대오차는 각각 0.15, 0.4625 h. 단순 온도 보정이 진폭을 조금 개선해도 위상을 악화할 수 있다. 이 사례만으로 유의성을 주장하지 않는다. 온도 변화에 대한 진폭/시간의 공동 검증이 필요하다는 근거이며 28°C에서의 비선형성은 재료와 시험에 한정된다.

같은 논문 Table 3의 18–28°C 사인형 온도변화와 일정 RH 시험에서 석고의 탈습 질량 진폭은 RH 33%에서 5.0, RH 75%에서 14.7 g/m²다. 온도 공급 변동만으로도 관측 질량이 변한다는 직접 실용 시험이다. 온도 보정 하나로 이 결과까지 맞출 수 있는지는 not found. https://doi.org/10.1177/01436244211025431

**중요:** 표 2의 양/음 진폭은 기준값에 대한 국소 극값이다. 두 값을 빼서 주기 시작과 종료의 질량 드리프트로 보고하면 안 된다. 논문에서의 온도 offset도 제품 내부 온도 극값 시각이 아니다. 요구된 실제 다주기 질량 드리프트와 제품 T timing을 이 표만으로 재현한 수치: not found. 기존 총론의 단일주기 실제 계산은 재실행하지 않고 링크를 남긴다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md

### 5.2 새 시편 시험에서 어떤 순서로 채택 여부를 가릴 것인가

다음은 표준 자체의 강제 요구가 아닌 P104 사전 시험 설계다.

| 단계 | 실험/계산 | 기준군과 후보군 | 판정 가능 영역 |
|---|---|---|---|
| V0 수치 검증 | DELPHIN 공개 HAMSTAD 및 COMSOL 반무한 벽 benchmark | 알려진 방정식/입력과 우리 solver | 열·수분 수치 구현 |
| V1 독립 물성 | 같은 로트의 별도 시편, 두 주 곡선, 중간 반전, RH별 투습 및 열물성 | B/H 모두 같은 독립 계수 | 단위·재료·표면 조건 |
| V2 개발 시험 | NORDTEST형 23°C 33↔75%, 고습 8h/저습16h; 시편 세 개 이상, 초기 과도와 후반 반복 모두 기록 | B0 단일 흡습곡선; B1 RH별 투습 및 피복 독립; H1 B1+스캐닝; H2 필요 시 비등온 저장함수 및 열 보정 | 추가 물성, 스캐닝, 온도 보정 효과 분리 |
| V3 봉인 대조 | 같은 제품의 새로운 시편/가능하면 새 로트에서 JIS형 12h+12h 및 다른 반전 수준; 별도 18–28°C 온도 변화, 중간 반전 및 재반전 | V2에서 파라미터 잠금, 동일한 실제 공급 이력으로 비교 | 전이·반전 기억·T timing |
| V4 실장 | 실제 건조 장비의 유량/온습도 프로파일과 새로운 제품 로트 | 현재 생산 레시피 및 제안 레시피 | 목표 잔류량, 최대 T, 종료시간 및 비용 |

V2의 고습/저습 구간은 NORDTEST 2005 R-127에, V3의 12h+12h는 JIS A 1470-1:2014 공식 서지에, 온도 변화 범위는 Lim & Maskell의 시험에 근거한 설정이다. 표 전체의 결합 순서 및 시편 수, 봉인 조건은 제안이다. https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ ; https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+A+1470-1%3A2014 ; https://doi.org/10.1177/01436244211025431

DELPHIN 업체가 수치 알고리즘 시험과 실제 측정 재현을 별도로 설명하는 것이 V0/V2 구분의 근거이다. COMSOL 6.4의 EN 15026 반무한 벽 예시는 초기 20°C/50% RH, 경계 30°C/95% RH에서 7,30,365일 공간 분포를 확인한다. 콘크리트형 재료의 수치 벤치마크이지 석고 반복 탈습의 독립 실험이 아니다. https://bauklimatik-dresden.de/en/software/delphin/documentation/ ; https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.semi_infinite_wall/semi_infinite_wall.html

### 5.3 주기별 잔류 드리프트 및 온도 극값 타이밍 계산

시험의 핵심은 후반 반복 구간에서의 오차뿐 아니라 초기 과도 구간을 숨기지 않는 것이다. 저습 종료/고습 종료/다음 저습 종료를 (a_k,b_k,c_k), 질량 g, 면적 A m²로 정의한다. 다음은 P104에서 쓸 평가량이다.

$$
U_k=m(b_k)-m(a_k),\quad R_k=m(b_k)-m(c_k),\quad
D_k=U_k-R_k=m(c_k)-m(a_k).
$$

$$
D_{A,k}=D_k/A\ [{\rm g/(m^2\,cycle)}],\quad
D_{\rm cum}=\sum_k D_k,\quad
E_D=\frac{1}{K}\sum_{k=1}^{K}|\widehat D_k-D_k|.
$$

D_k(g/cycle)는 흡습 후 남은 질량; D_cum(g)는 같은 시편 연속 주기의 누적 잔류; K는 유효 주기 수. 종료 시각의 측정값은 관측 시간축에 맞춘 보간을 사용하되 허용 시간 간격을 미리 정한다. 두 모형의 질량 차이를 직접 비교하기 전에 실제 측정 오차를 분리한다. NORDTEST와 JIS의 단계별 흡·탈습량을 참고한 자체 지표다. https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ ; https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+A+1470-1%3A2014

$$
t^+_{k,z}=\arg\max_{a_k\leq t<b_k}T_z(t),\qquad
t^-_{k,z}=\arg\min_{b_k\leq t<c_k}T_z(t),
\quad
E_t=\frac{\sum_{k,z,\pm}|\widehat t^\pm_{k,z}-t^\pm_{k,z}|}{N_{\rm resolved}}.
$$

z: 제품 T 센서 깊이(m), t: 초(s), N_resolved는 극값의 실측 위치와 시간 분해능이 판정 가능한 경우의 수이다. 단계 전환 때 실제 내부 극값이 늦게 생기는 경우를 위한 별도의 미리 정한 관측 창도 둘 수 있다. 예측을 실측 T 시간축으로 맞추고 실제 관측의 동점/불확도 내 평탄한 구간은 unresolved로 남긴다. 극값 진폭 오차도 함께 판정하고, T_air와 T_product의 구분을 강제한다. 근거가 되는 실제 장치 구분은 Saskatchewan의 깊이별 센서 및 Lim & Maskell의 공기 경계 실험이다. https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; https://doi.org/10.1177/01436244211025431

아래는 데이터가 확보되면 같은 함수로 기준 B와 후보 H를 채점하기 위한 자체 Python/NumPy 예제다. 질량/제품 T 관측이 동일한 규칙으로 시간정렬되어 있고, 예측은 관측시간으로 보간된 상태라는 전제다. 합성 예제에 실제 물성 또는 실제 실험 결과는 없다. 누락된 자료를 채우기 위한 것이 아니라 지표의 단위·부호·주기 구간을 시험하기 위한 fixture다. 본 채팅의 Python 실행 환경이 세션 부족으로 열리지 않아 아래 전체 코드의 실제 실행은 미실시, 출력 예상값은 직접 산술 확인했다.

~~~python
import numpy as np

def compare(t_m, m_obs, m_pred, t_T, T_obs, T_pred,
            cycles, area, u_T, max_gap):
    t_m, m_obs, m_pred = map(lambda v: np.asarray(v, float),
                              (t_m, m_obs, m_pred))
    t_T, T_obs, T_pred = map(lambda v: np.asarray(v, float),
                              (t_T, T_obs, T_pred))
    assert area > 0 and u_T >= 0 and max_gap > 0
    for t, x, y in [(t_m,m_obs,m_pred),(t_T,T_obs,T_pred)]:
        assert t.ndim == x.ndim == y.ndim == 1
        assert len(t) == len(x) == len(y) and len(t) >= 2
        assert np.all(np.diff(t)>0)
        assert np.all(np.isfinite(t))
        assert np.all(np.isfinite(x)) and np.all(np.isfinite(y))
    assert all(a < b < c for a,b,c in cycles)
    assert all(cycles[i][2]==cycles[i+1][0]
               for i in range(len(cycles)-1))
    records = []
    for a,b,c in cycles:
        assert t_m[0] <= a < c <= t_m[-1]
        assert t_T[0] <= a < c <= t_T[-1]
        for z in (a,b,c):
            ix = np.searchsorted(t_m,z)
            if ix == len(t_m) or t_m[ix] != z:
                assert 0 < ix < len(t_m)
                assert t_m[ix]-t_m[ix-1] <= max_gap
        mo = np.interp([a,b,c],t_m,m_obs)
        mp = np.interp([a,b,c],t_m,m_pred)
        U,R,D = mo[1]-mo[0],mo[1]-mo[2],mo[2]-mo[0]
        Dp = mp[2]-mp[0]
        row = dict(a=a,b=b,c=c,U=U,R=R,D=D,Dp=Dp,
                   D_error=Dp-D,D_area_error=(Dp-D)/area)
        for tag,lo,hi,sign in [('high',a,b,1),('low',b,c,-1)]:
            select = (t_T >= lo)&(t_T < hi)
            tt = t_T[select]
            yo = sign*T_obs[select]
            yp = sign*T_pred[select]
            if (len(tt)<3 or
                np.max(np.diff(np.r_[lo,tt,hi]))>max_gap or
                np.ptp(yo)<=2*u_T):
                row[tag+'_status']='unresolved_observation'
                continue
            # Multiple observation times within uncertainty:
            hits = np.flatnonzero(yo.max()-yo <= 2*u_T)
            oi,pi = int(np.argmax(yo)),int(np.argmax(yp))
            if len(hits)!=1 or oi in (0,len(tt)-1):
                row[tag+'_status']='unresolved_extremum'
                continue
            if np.ptp(yp)<=2*u_T or pi in (0,len(tt)-1):
                row[tag+'_status']='prediction_extremum_failure'
                continue
            row[tag+'_status']='resolved'
            row[tag+'_timing_error_s']=float(tt[pi]-tt[oi])
            row[tag+'_amplitude_error_K']=float(sign*(yp[pi]-yo[oi]))
        records.append(row)
    return records

# Synthetic fixture: seconds, grams, degrees Celsius; no material claim.
# Two complete 8 h cycles. T peaks and troughs are one hour early in B.
tm = 3600*np.array([0,4,8,12,16])
tt = 3600*np.arange(17)
mo = [100,106,101,107,102]
mb = [100,106,100,106,100]
mh = [100,106,101,107,102]
to = np.resize([23,23.4,24,23.4,23,22.6,22,22.6],17)
tb = np.resize([23,24,23.4,23,23,22,22.6,23],17)
cycles = [(0,14400,28800),(28800,43200,57600)]
for tag,m,T in [('B',mb,tb),('H',mh,to)]:
    rows=compare(tm,mo,m,tt,to,T,cycles,0.02,0.1,3600)
    print(tag,rows)
~~~

예상 출력의 핵심: 관측 D는 각 1 g, 누적 2 g. B D=0,0 g; H D=1,1 g. B E_D=1 g/cycle, 면적당 50 g/(m² cycle), H=0. 각 주기의 제품 최고/최저 온도 시각은 관측 2/6h 및 10/14h, B는 1/5h 및 9/13h, H는 관측과 같다. 4개 모두 식별 가능하다는 합성 조건에서 B E_t=3600s, H E_t=0s. 실제 적용에서는 prediction_extremum_failure의 개수를 별도 필수 실패 항목으로 집계하고 timing 평균의 분모에서 조용히 지워서 좋은 점수를 만들지 않는다. unresolved_observation은 계측 불충분으로 분리한다. 각 깊이 센서마다 함수를 적용하고 전체 시편과 주기에 대해 집계한다. 코드·합성 입력·예상 출력은 자체 작성이며 외부 실험 수치가 아니다.

### 5.4 실무 계측 불확도와 판정 계약

JCGM 100:2008, GUM, §5.2 및 §7, JCGM 106:2012 적합성 판단 지침을 참고한다. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 . 주기 잔류량 D=m_end−m_start의 표준불확도는 차의 전파로

$$
u^2(D)=u^2(m_e)+u^2(m_s)-2\,{\rm Cov}(m_e,m_s).
$$

u(D), u(m): g, Cov: g². 면적당량은 추가 면적 불확도를 함께 전파한다. 저울에 일정한 영점편차가 있으면 차에서 상쇄될 수 있으나, 습도에 따라 변하는 영점이나 공기 밀도에 의한 부력은 상쇄된다고 가정하지 않는다. 압력, 공기 온도, 습도, 동일 빈 시편대의 블랭크 계측을 보관하고 저울 방식에 맞는 보정을 적용한다. NIST SOP 2 (2019), Applying Air Buoyancy Corrections, §2.3, §8–9: https://www.nist.gov/system/files/documents/2019/05/13/sop-2-applying-air-buoyancy-20190506.pdf . P104 장비의 부력 보정 수치, 저울 불확도 및 시간 동기 오차: not found.

다음 필드를 의무로 기록한다(자체 제안). raw timestamp, calibrated clock offset, specimen_id, lot_id, coating_id, dry_mass_protocol, chamber_T, chamber_RH, chamber_pressure, near_surface_velocity, balance_mass, surface_T, depth_T, sensor_positions, balance_blank, flags, calibration_id, coverage_factor, source_licence, boundary_recipe_hash. 제품 온도 센서의 접촉/매립 방식도 보관한다. 1분 기록은 Lim & Maskell의 실제 사례지만 P104 목표 시각 허용차에 따라 더 세분화할 수 있다. https://doi.org/10.1177/01436244211025431

합격을 위한 제품 절대 오차 한계 e_D,max(g 또는 g/m²), e_t,max(s), e_T,max(K), e_m,max(g)는 실제 제품/공정 사양 및 계측불확도에서 별도로 정하고 검증 전 잠근다. 숫자 자체는 not found. JCGM의 적합성 판정 원칙을 참고한 보수적 사내 규칙의 예는 추정 절대오차와 합성 확장불확도 U가 허용 한계보다 작은 경우에만 합격하도록 하는 것이다. 단순한 예:

$$
|e_D|+U(e_D)\leq e_{D,\max},\quad
|e_t|+U(e_t)\leq e_{t,\max}.
$$

측정과 모델 오차의 확률구조를 확인한 뒤 정한다. 이 규칙이 JCGM의 모든 경우에 적용되는 강제 판정식이라는 주장은 하지 않는다. 출처: https://doi.org/10.59161/JCGM106-2012

반증 조건(사전 고정할 우리 판정):

- H1이 B1보다 봉인 주기별 드리프트 또는 누적 드리프트에서 실용적으로 악화되거나, 모델만 반복 경계에서 비정상 누적을 보이는 경우.
- H1이 질량을 개선해도 제품 온도 극값 시각·진폭의 비열등 한계를 넘는 경우; 열과 수분의 과오차를 서로 상쇄하여 합격시키지 않는다.
- 피복이 변한 holdout마다 투습성/표면저항/이력계수를 다시 맞춰야 하는 경우. 이미 독립 cup 시험과 모순되면 해당 전이 가정을 반증한다.
- 관측된 온도 극값을 모델이 재현하지 못하거나 이력 저장·복원 후 결과가 달라지는 경우.
- 온도/질량 신호가 관측 한계 이하이면 합격이나 불합격이 아니라 관측 불충분. 신규 시험이 필요하다.

공통 물리 엔진에 대한 실제 V0–V4 실행 점수, 독립 다주기 D와 제품 T timing score는 not found. 기존 총론에 있는 H1 단일 주기 결과를 새로운 실험 횟수로 중복 가산하지 않는다.

## 6. 엔진 구조에 반영할 실무 변경

다음은 자료 스키마 제안이다. DELPHIN의 저장/전달 구분, Fraunhofer의 재료 시험, ASHRAE의 generic 데이터 경고를 구체적으로 반영했다. https://tud.qucosa.de/en/api/qucosa%3A27249/attachment/ATT-0/ ; https://www.ibp.fraunhofer.de/en/building-physics-testing/moisture-storage-sorption.html ; https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch26/F25_Ch26_si.aspx

~~~yaml
material_record:
  product_id: required
  manufacturer_lot: required_for_acceptance
  gypsum_phase: verified_or_unknown
  dry_mass_protocol:
    temperature_C: required
    RH_pct: required
    duration_s: required
    endpoint_rule: required
    phase_check: required_if_risk
  storage:
    basis: kg_per_m3
    main_adsorption_curve: measured
    main_desorption_curve: measured_or_not_found
    scanning_curves: measured_or_not_found
    temperature_levels_K: recorded
    history_model: B0_or_H1_or_H2
  transport:
    permeance_table: RH_and_temperature_tagged
    permeability_conversion: homogeneous_layer_only
    coating_layers: separate_or_effective_not_both
    liquid_transport: measured_or_not_found
  thermal:
    conductivity: measured_or_not_found
    heat_capacity: measured_or_not_found
    excess_sorption_heat: measured_or_not_found
  provenance:
    source_URL: required
    table_or_test_report_id: required
    status: generic_prior_or_measured_or_validated
    licence: recorded_or_not_found
    uncertainty: recorded_or_not_found
    validity_domain: explicit
runtime_state:
  water_content_per_cell: required
  temperature_per_cell: required
  history_per_cell: required_for_H
  boundary_history: required
  solver_checkpoint: required
~~~

CAD가 기하(두께·면적·피복면의 역할·센서 위치)를 정하지만 제품의 화학상, 건량 기준, 스캐닝 곡선 및 실측 투습성은 독립 재료 입력이다. Modelica/FMI 공급 회로와 제품 해석기의 사이에서 T, p_v, 열/수분 플럭스 및 이력을 명시적으로 관리하고, 복원 시 H까지 재생되게 한다. FMI 3.0.2 §2.2.7.4의 상태 저장/복원 기능은 capability에 의존한다. 이 연결은 구현 제안이며 현재 엔진이 해당 기능을 지원하는지 직접 확인하지 못했다. https://fmi-standard.org/docs/3.0.2/

## 7. 판정의 등급과 조사 한계

**확립된 범위:** 지정 시편의 평형 물성 시험 및 cup 시험은 표준화되어 있다. 석고 기준 건량이 잘못되면 큰 질량 오류가 발생한다는 직접 자료가 있다. 특정 제품의 RH별 투습도와 피복 효과에 산업 핸드북 자료가 존재한다. 근거: https://www.iso.org/standard/64988.html ; https://store.astm.org/standards/c1498 ; https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf ; https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch26/F25_Ch26_si.aspx

**관행/벤더 선택:** 단일 저장곡선 근사, 표로 입력된 수분 의존 전달, 표준 챔버 단계 시험, 재료 DVS와 제품 형상의 구분. 이는 실제 공개 문서에서 확인된 방식이며 업계 전체의 사용률 조사는 not found. https://wufi-wiki.com/mediawiki/index.php/Details:MoistureStorageFunction ; https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_mt_features.10.03.html ; https://proumid.com/products/dynamic-vapor-sorption/

**미확인/조건 의존:** 특정 스캐닝 곡선의 범용 계수, 독립 측정한 온도 의존 이력·과잉 흡착열, P104의 제품별 기준량과 오차한계, 실제 다주기 mass+제품 T raw 파일의 공개 라이선스, 제품별 beta_p/D_w 범위, DELPHIN 현재 solver 내부의 세부 스캐닝 법칙, DVS 장비의 해당 제품 적합성 및 가격, 실제 반복 독립 holdout의 합격 결과는 not found. 기존 총론의 수치 예제는 이번에 재실행하지 않았다. 새로 수행한 비교는 공개 집계 표의 간단한 산술 대조이고, 전체 코드 실행은 Python 환경 오류로 수행하지 못했다. 일부 웹 PDF 화면 및 NRC/MDPI 본문 재열기도 오류가 있었다. 그 결과를 실측 accuracy 합격 또는 보고된 industry-wide 성능으로 바꾸지 않는다.

## 8. 이 시각에서 바뀌는 권고 → 근거

| 우리 사례에 대한 변경 | 지지하는 원문 URL |
|---|---|
| 결정수를 보존하는 건량·화학상·전처리 프로토콜을 먼저 고정 | https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf ; https://surfacemeasurementsystems.com/downloads/application-note-112/ |
| 저장함수와 투습함수를 독립 시험, 습도·피복 의존 물성 필수 | https://www.iso.org/standard/64988.html ; https://www.ibp.fraunhofer.de/en/building-physics-testing/moisture-storage-sorption.html ; https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch26/F25_Ch26_si.aspx |
| 단일 곡선 B를 기준으로 유지하고 H를 별도 모듈로 등록 | https://wufi-wiki.com/mediawiki/index.php/Details:MoistureStorageFunction ; https://tud.qucosa.de/en/api/qucosa%3A27249/attachment/ATT-0/ ; https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_mt_features.10.03.html |
| DVS 물성 시험과 실제 형상 챔버 질량+제품 T 검증을 분리 | https://surfacemeasurementsystems.com/products/dvs-adventure/ ; https://proumid.com/products/dynamic-vapor-sorption/ ; https://doi.org/10.1177/01436244211025431 |
| JIS 12+12h 및 다른 온도/반전 조건을 봉인 검증에 추가 | https://webdesk.jsa.or.jp/books/W11M0090/index/?bunsyo_id=JIS+A+1470-1%3A2014 ; https://doi.org/10.1177/01436244211025431 |
| HAMSTAD/EN solver 검사와 제품의 실측 적합성 판정을 구분 | https://bauklimatik-dresden.de/en/software/delphin/documentation/ ; https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.semi_infinite_wall/semi_infinite_wall.html |
| 부력·저울·온도·시간 불확도와 사전 허용치, 관측 불충분 상태를 등록 | https://www.nist.gov/system/files/documents/2019/05/13/sop-2-applying-air-buoyancy-20190506.pdf ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
| 새로운 다주기 실측 원자료 확보 전 독립 정확도 승격 보류 | https://doi.org/10.1177/01436244211025431 ; https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md |
