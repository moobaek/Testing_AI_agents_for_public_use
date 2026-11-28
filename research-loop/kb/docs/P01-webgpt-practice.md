---
id: P01-webgpt-practice
question_id: P01
domain: common-engine
source: webgpt-practice
title: 독립 실측 검증 — 쓸 수 있는 공개 측정 자료와 허용오차를 미리 정하는 법
origin: 공통 엔진 현황(11-23) — 독립 실측 정확도 인정 0건 · 불확실성/실측 피드백 4/10
---
# P01 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공통 물리 엔진의 독립 실험 검증: 시험 표준, 실측 데이터, 벤더의 합격 판정 관행

조사 기준일: 2026-11-29. 관점: 현장 실무 · 표준 · 벤더. 일반 조사와 달리 시험 장치의 계측 정의, 계수의 적용 범위, 시험성적서, 모델 납품·승인 절차, 사용권을 중심으로 검토한다.

## 1. 결론 및 기존 보고서 대비 신규 발견

기존 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P01/webgpt.md, master에서 읽음)는 NIST TN 2342, NASA 펌프다운, Oummadi의 세라믹, Saskatchewan 석고, 동적 목재 습도, Dryad 열저항, PillarHall, HAMSTAD, ASHRAE 140, ASME V&V 등을 이미 조사했다. 이 보고서는 동일한 문헌의 재요약을 피하고, 그 자료들을 실제 시험 계약으로 만드는 추가 근거에 집중한다. 중복 자료는 검증 사다리의 연결에 필요한 경우만 인용한다.

**결론: 엔진의 65/100 기능 성숙도와 독립 실험 정확도 승인을 분리해야 한다.** 현재 프로젝트에서 확인한 1,202점 온도 제어 데이터와 37점 석고 흡습 데이터는 프로젝트 자체 설명에 따른 것이며 승인된 독립 실험 정확도는 아직 없다는 전제를 유지한다. 여기서는 어떤 새 모델도 실행하지 않았고 합격을 선언하지 않는다.

실무 관점에서 새로 얻은 가장 큰 변화는 다음과 같다.

| 현장 관행에서 얻은 신규 근거 | 우리에게 중요한 이유 | 출처 |
|---|---|---|
| ASHRAE RP-1682의 연속 엘보 손실계수 실측표와 95% 불확도 | 단일 엘보 K의 합산이 연속 엘보 검증을 대신하지 못함 | https://doi.org/10.1080/23744731.2016.1268904 |
| Bettis/DOE의 1997·1999년 상대 회전 방향과 이격거리 변화 실험 | 3차원 배관 중 연속 엘보라는 구체적 실패 위험을 분리 가능 | https://digital.library.unt.edu/ark:/67531/metadc685433/ ; https://digital.library.unt.edu/ark:/67531/metadc715556/ |
| TU Wien의 점토 건조·흡탈착 원자료 및 분석 파일 | 질량·길이·흡탈착을 동일한 시험 체계로 확인 가능. 알루미나 자체의 대체 증거는 아님 | https://doi.org/10.48436/36gn8-rxn02 ; https://doi.org/10.48436/zq53b-my375 |
| ISO 21360의 펌프 성능 측정 절차 및 NIST 동일 형상 7개 용기의 탈기율 | 펌프 성능과 표면 기체 부하를 분리해 검증 | https://www.iso.org/standard/79940.html ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 |
| ASTM D5470의 적용 제한 및 생산 장비용 계측 웨이퍼 | 접촉저항의 정상상태 측정과 실제 웨이퍼 가열 과도를 구분 | https://store.astm.org/d5470-17r24.html ; https://ask.kla-tencor.com/products/wafer-manufacturing/wafer-in-situ-process-management |
| ASHRAE 140-2023 사용자 지침은 실험 케이스가 없음을 명시; 별도로 진행되는 ETNA 실험 | 표준 통과와 실험 정확도를 혼동하지 않는 산업계 사례 | https://data.ashrae.org/standard140/ ; https://publications.ibpsa.org/conference/paper/?id=bs2025_1269 |
| NASA-STD-7009B, FDA 2023, JCGM 106 및 ILAC G8 | 승인 기준을 결과를 보기 전에 합의하고 불확도를 반영하는 판정 계약 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |

본 보고서에서 [표준]은 공개된 표준 범위 또는 확인 가능한 조항, [실측]은 원 실험의 계측 또는 저자가 제시한 수치, [벤더]는 제품 문서 및 적용 예, [권고]는 TAKT를 위한 설계 판단을 뜻한다. 공개 열람, 원자료 다운로드, 상업적 재배포 권한은 별개이다. 확인하지 못한 값은 not found로 기재했다. 일부 출판사 페이지는 직접 열기에서 403/429, 일부 저장소는 cache miss가 발생했다. 검색 색인에 나타난 원문 발췌 또는 기관 메타데이터까지 확인한 항목은 그 수준에서만 주장한다. ZIP/CSV 전체 다운로드 후의 데이터 품질 검사나 모든 유료 표준 조항 대조는 수행하지 않았다.

## 2. 배관: 단일 엘보를 넘어 연속 엘보, 분기와 매니폴드

### 2.1 표준과 현장에서 실제 쓰는 계수

NIST TN 2206(2022), *State-of-the-art Review on Measurement of Pressure Losses of Fluid Flow through Pipe Fittings*은 피팅에 대한 계수를 얻는 관행과 그 한계를 정리한다. 액체용 일반 피팅에 대해서는 통일 시험법 부족으로 설계자가 ASHRAE, Crane, Idelchik, Miller 등 핸드북을 이용하며, 상당수 원 데이터가 오래되었다고 지적한다. 이는 2022년 조사 당시의 진술이며 HVAC 덕트의 시험 표준이 없다는 의미가 아니다. 원문: https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2206.pdf .

ASHRAE Duct Fitting Database는 설계자가 형상과 유량을 입력해 손실계수와 압력손실을 얻는 연간 구독 상품이며, 200개 이상의 원형·직사각형·납작한 타원형 덕트 피팅 표를 제공한다. ASHRAE Standard 120-2017은 HVAC 덕트 및 피팅의 공기 저항 시험방법을 규정한다. 데이터베이스에 수록된 K를 읽을 수 있다는 사실과 원 측정치·불확도를 공개 재배포할 수 있다는 것은 동일하지 않다. 출처: https://www.ashrae.org/technical-resources/bookstore/duct-fitting-database .

정상·단상, 밀도 변화가 작고 평균속도 기준이 정의된 배관의 에너지 손실식:

$$
\Delta p_{\rm loss}=\left(f_D\frac{L}{D}+\sum_j K_j\right)\frac{\rho v^2}{2},\quad
v=\frac{\dot m}{\rho A},\quad Re=\frac{\rho |v|D}{\mu}.
$$

여기서 압력손실은 Pa, $f_D$는 Darcy 마찰계수(무차원, Fanning 계수와 구별), $L,D$는 m, $K_j$는 무차원, $\rho$는 kg/m³, $v$는 m/s, $\mu$는 Pa·s, $A$는 m², $\dot m$은 kg/s. 높이 및 속도수두 차이가 있으면 정압 차를 곧바로 비가역 손실로 두지 않는다. 손실계수의 속도 기준이 서로 다른 피팅은 같은 분모로 환산해야 한다. 위 식의 출처 및 시험 관행: https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2206.pdf ; https://doi.org/10.1080/23744731.2016.1268904 .

연속 엘보에는 다음의 별도 응답량을 정의하는 것을 권고한다.

$$
K_{\rm pair}=\frac{\Delta p_{t,\rm measured}-\Delta p_{\rm tare}}{\rho v_{\rm ref}^2/2},\quad
I_K=K_{\rm pair}-(K_1+K_2).
$$

$\Delta p_t$는 전압 손실, tare는 시험 정의에 따른 직관 마찰 손실, $I_K$는 상호작용 오차(무차원). 동일한 두 단일 엘보를 전제로 $I_K=0$은 시험해야 하는 가설이다. 기준면 및 기준속도 통일 후 이격거리 $s/D$, 상대 회전각 $\theta$, 곡률비 $r/D$ 및 $Re$의 함수로 평가한다. 정의의 근거: Salehi 등의 RP-1682 손실계수 환산법 https://doi.org/10.1080/23744731.2016.1268904 ; Coffield 등의 상대 각도 실험 https://digital.library.unt.edu/ark:/67531/metadc685433/ .

### 2.2 가장 중요한 신규 계측 데이터

| 자료·측정 항목 | 수치 및 시험 조건 | 불확도 | 접근·권리·분류 |
|---|---|---|---|
| Mohammad Salehi, Ahmad Sleiti, Stephen Idem, 2017, *Science and Technology for the Built Environment*, RP-1682: 직관·단일·연속 엘보 압력손실 | 공기, 공칭 305 mm, 5-gore 엘보, r/D=1.5, Z/U 배치 및 거리 변화. 단일 C=0.12 실측, 당시 DFDB 값 0.18 | 논문 Table 1, Tables 2–5에 95% 수준 불확도 제시. 이번 조사에서 각 셀 수치 재확인 not found | 논문 Tables 2–5의 CSV 기능이 색인에 나타남. 데이터의 별도 재사용 라이선스 not found; 원 논문 직접 열기는 403. 표 기반 실험 후보. https://doi.org/10.1080/23744731.2016.1268904 |
| Sleiti, Salehi, Idem, 2017, 같은 저널 23(8), 1212–1223: 연속 엘보 속도장 | 305 mm, r/D=1.5; 엘보 전후 및 중간 단면 속도분포. x/D 약 9에서 상류 완전발달 형태에 가까워짐(이 실험의 조건) | 저자들은 단면 평균속도 및 질량 보존 비교가 약 ±4% 정확도를 시사한다고 보고; 전체 PIV/프로브 점별 불확도와 동일하지 않음 | Tables 3, 4 CSV 링크가 색인에서 확인. 전체 속도장 RAW 및 별도 데이터 라이선스 not found. https://doi.org/10.1080/23744731.2017.1285176 |
| R. D. Coffield, P. T. McKeown, R. B. Hammond, 1997, ASME Fluids Engineering Division Summer Meeting, WAPD-T--3117 | 90° 엘보 두 개의 상대 방향 3종, 간격 7종, 단일 엘보에 대한 상대 비가역 손실 | 전체 수치 불확도 not found | DOE 지원 기술보고서, UNT에서 PDF 및 페이지 이미지 열람. 별도 RAW·재사용 라이선스 not found. https://digital.library.unt.edu/ark:/67531/metadc685433/ |
| Coffield, Hammond, McKeown, 1999, DOE 기술보고서: out-of-plane 연속 엘보 | 두 엘보의 평면 상대각 90°, 높은 Re. 단일 엘보 Re=40×10⁶에서 당시 상관식의 약 절반인 계수라는 결과를 보고 | 점별 불확도 not found | PDF 공개 기록; RAW, 라이선스 not found. 저 Re의 공장 배관에 그대로 전이 금지. https://digital.library.unt.edu/ark:/67531/metadc715556/ |
| Oka, Nozaki, Ito, 1996, *JSME International Journal Series B* 39(3), 489–498 | sharp-edged 합류 티의 손실과 동력손실, 두 면적비(11.44, 17.72), 접합 모서리 형상 영향 | not found | J-STAGE 무료 열람 PDF, JSME 저작권. 별도 RAW 및 개방 라이선스 not found. https://doi.org/10.1299/jsmeb.39.489 |
| Quintanar, Nguyen, Vaghetto, Hassan, 2019, *International Journal of Heat and Mass Transfer* 135, 1–15 | 9개 출구 자연순환 매니폴드 PIV. 특정 높이에서 분기관 속도 차이 6.68–12.63%, 수직 난류강도 차이 8.7–17.5%; 주 채널에서 역류 영역 관찰 | 수치는 관찰된 분기간 차이이지 계측 불확도가 아님. 점별 불확도 not found | 기관 메타데이터 및 논문 접근 링크, 저자가 완전한 통계 데이터 생성 명시. 공개 원자료 다운로드 및 개방 라이선스 not found. https://doi.org/10.1016/j.ijheatmasstransfer.2019.01.102 ; https://impact.ornl.gov/en/publications/natural-circulation-flow-distribution-within-a-multi-branch-manif/ |
| Chakrabarti, 2020, *Air water flow through horizontal Tee junction*, Mendeley Data | PVC/유리 티, 공기-물 2상 분배 | not found | CC BY 4.0, 데이터 저장소 https://data.mendeley.com/datasets/hhkc2bghvj ; 권리 확인 https://datasetcatalog.nlm.nih.gov/dataset?q=0001353433 . 단상 엔진에는 검증 범위 밖 |
| Lin, Milesi-Ferretti, Glaeser, Kim, 2025, NIST TN 2342(기존 보고서) | 물, 0.6–4.6 m/s, Re 약 10⁴–10⁵, push-to-connect 엘보와 커플링 | 부록 및 불확도 분석, 개별 검증점 값 사용 | 공개 보고서. NIST 권리 규정 확인 후 표 추출. https://doi.org/10.6028/NIST.TN.2342 ; https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications |
| Dittrich, NASA 매니폴드 실험(기존 보고서) | 분기관 유량과 압력손실, 서로 다른 오리피스와 매니폴드 형상 | 완전한 점별 예산 not found | 공개 PDF; 원자료 CSV 및 명시적 데이터 라이선스 not found. https://ntrs.nasa.gov/citations/19720011305 |

RP-1682의 C=0.12 대 0.18은 실측값을 분모로 하면 50% 차이이다. 이는 이 특정 덕트에 대한 계산이며 일반 핸드북의 오차율이 50%라는 뜻은 아니다. 동일 프로젝트 속도장 연구에서 Reynolds stress 모델 최대 오차 15%가 보고되었으나 특정 LES 설정은 경향도 맞추지 못했다. 따라서 15%는 해당 결과의 기록이지 TAKT 합격 기준이 아니다. 출처: https://doi.org/10.1080/23744731.2016.1268904 ; https://doi.org/10.1080/23744731.2017.1285176 .

### 2.3 벤더가 실제로 구현한 분기 모델

MathWorks Simscape Fluids의 T-Junction (TL, thermal liquid)은 Crane·Rennels·사용자 정의·상수계수 방식을 구분한다. 합류/분류 및 주·측면 분기별 계수를 따로 입력할 수 있다. 기본 사용자 정의 K=1.12, 저유량 판정 Re=10, 층류 경계 Re=150 및 전환 완화 시간 0.0001 s 등은 해당 구현의 설정값이며 보편적인 실측 물리상수가 아니다. 상수 계수 모델은 공칭 운전점에서 높은 정밀도가 요구되지 않을 때 사용하라고 설명한다. https://www.mathworks.com/help/hydro/ref/tjunctiontl.html ; 등온액체 버전 https://www.mathworks.com/help/hydro/ref/tjunctionil.html ; 습공기 버전 https://www.mathworks.com/help/hydro/ref/tjunctionma.html .

정상 분류에서 유량 분율을 $\beta_j=\dot m_j/\dot m_{\rm in}$ (무차원), $\sum_j\beta_j=1$로 정의한다. 유출 부호를 일관되게 지정하고, 유량 역전이 있으면 유입/유출 역할을 재분류한다. 권고 판정량은 각각의 $\beta_j$ 절대오차, 전체 입출구 질량 유량 불일치(kg/s), 주관 및 분기관 전압손실(Pa)이다. 분기별 계수 검증과 유량 분배 검증은 별도 시험으로 두고, 압력손실을 보정한 실험의 분배 결과만으로 독립성을 주장하지 않는다.

Modelica Standard Library 4.0.0의 Fluid.Dissipation 굽은 관 상관식 문서는 Idelchik *Handbook of Hydraulic Resistance*, 3판(2006), p.357, diagram 6-1을 근거로 원형 단면, 단상 비압축성, $0.5\le r/D\le3$, 문서상 곡선 축 길이/직경 ≥10 및 굽힘각 ≤180°의 제한을 적는다. 이 길이 제한의 정의가 일반적인 짧은 90° 엘보의 호 길이인지 연결 구간을 포함하는지 프로젝트가 원전과 대조해야 하며, CAD에서 임의 재해석하면 안 된다. 난류 상관식 중 한 구간은 Re 4×10⁴–3×10⁵이다. MSL의 날카로운 엘보 식도 동일한 문서에서 별도 제한과 문헌 간 차이를 설명한다. 출처: https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.Dissipation.Utilities.SharedDocumentation.PressureLoss.Bend.dp_curvedOverall.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpDymola/Modelica_Fluid_Dissipation_Utilities_SharedDocumentation_PressureLoss_Bend.html .

[권고] 엔진에는 K만 저장하지 말고 source, reference velocity/area, flow direction, Reynolds range, phase, roughness, geometry ratio, uncertainty, calibration role을 저장한다. 유량 10 g/s의 기존 성공 사례를 다른 점도·직경·온도의 사례로 확대하려면 Re와 유동 상태의 유사성을 먼저 확인한다. 임의 3D 네트워크는 단품 및 연속 엘보, 분기 및 실제 네트워크 시험을 통과한 범위만 승인한다. 특히 현대 단상 티/매니폴드의 완전한 RAW, 경계조건, 계측 불확도, 명확한 재배포 라이선스를 한 번에 만족하는 데이터는 이번 조사에서도 not found이다. 두상 자료로 이 공백을 메우지 않는다.

## 3. 다공질 건조: 시험기관의 측정 프로토콜에서 출발

### 3.1 물성 시험과 공정 검증은 다르다

| 표준·기관 | 실무 측정 | 공통 엔진에서의 역할 |
|---|---|---|
| ISO 12571:2021, 3판, §§4–10 | 다공질 건축 재료의 평형 흡습·탈습, 데시케이터 또는 기후 챔버. 전자가 기준 방법 | $X_{\rm eq}(T,RH)$ 물성 입력 또는 별도 평형곡선 검증. 과도 확산·증발의 검증 아님. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A12571%3Aed-3%3Av1%3Aen |
| ISO 12570:2000 및 2013·2018 개정 | 고온 건조로 수분 함량 결정 | 건조 기준 질량 정의, 재료의 열분해 등은 별도 적합성 확인. https://www.iso.org/standard/2444.html |
| ISO 12572:2016, 2판 | 등온 cup test에 의한 수증기 투과성 | 기체 수분 수송 계수의 독립 입력. 액상 모세관 수송계수와 구분. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A12572%3Aed-2%3Av1%3Aen |
| Fraunhofer IBP 시험 서비스 | 23°C, RH 50/65/80/93/97%, 흡습·탈습 각각의 평형 수분. ISO 12571, ISO/IEC 17025 인정 범위 | 현장 발주 가능한 시험 매트릭스의 예. 기관이 발행하는 실제 성적서가 필요하며 웹 페이지의 조건은 데이터 자체가 아님. https://www.ibp.fraunhofer.de/en/building-physics-testing/moisture-storage-sorption.html |
| NRC Canada HygDbM | 34개 재료의 열전도율, 수분 저장함수, 흡수계수, 수증기 및 공기 투과성 | 물성 입력 데이터. 사용 전에 라이선스 계약 동의 필요. 정확한 계수별 범위·불확도·일괄 다운로드/재배포 권리 not found. https://www.nrc.canada.ca/en/research-development/products-services/software-applications/hygrothermal-database-building-materials-hygdbm |

건조 기준 함수는 다음과 같이 정의한다.

$$
X(t)=\frac{m(t)-m_d}{m_d}\ [\mathrm{kg/kg_{dry}}],\quad
X_{\rm wet}(t)=\frac{m(t)-m_d}{m(t)},\quad
MR=\frac{X(t)-X_{\rm eq}}{X(0)-X_{\rm eq}}.
$$

$m,m_d$는 각각 시편 총 질량 및 기준 건조 질량(kg), MR은 무차원이며 분모가 0에 가까운 평형 시험에서는 사용하지 않는다. $\phi=RH/100$는 무차원 상대습도, $p_v=\phi p_{\rm sat}(T)$는 수증기 분압(Pa)이다. 건축 재료 모델에서 $w$를 단위 부피당 수분질량(kg/m³)으로 쓰면 고정 부피의 건조 밀도 $\rho_d$에 대해 $w=\rho_d X$. 수축체에서는 초기 부피와 현 부피의 정의를 분리한다. ISO 시험 정의 및 재료 모델 참고: https://www.iso.org/standard/2444.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A12571%3Aed-3%3Av1%3Aen ; https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.semi_infinite_wall/semi_infinite_wall.html .

고정 부피의 축약 모델에서 수분과 열의 균형을 다음처럼 작성할 수 있다.

$$
\partial_t w=-\nabla\cdot(j_l+j_v),\quad
j_l=-D_w\nabla w,\quad j_v=-\delta_p\nabla p_v.
$$

$j_l,j_v$는 kg/(m²·s), $D_w$는 m²/s, $\delta_p$는 kg/(m·s·Pa). 증발이 경계에서만 일어나는 간소화 모델은 $j_{\rm evap}=h_m(c_{v,s}-c_{v,\infty})$ (kg/(m²·s), $h_m$ m/s, 농도 kg/m³)와 표면 잠열손실 $q''_{\rm evap}=h_{fg}j_{\rm evap}$ (W/m², $h_{fg}$ J/kg)를 쓸 수 있다. 내부 기화가 있으면 액체·증기 방정식에서 반대 부호의 질량교환 및 에너지 교환으로 처리해야 하며, 전체 수분에서 경계 증발과 체적 증발을 이중 차감하지 않는다. 이것은 TAKT 축약식 제안이며 COMSOL의 구체적인 보존식과 동일하다는 주장이 아니다. 관련 모델 및 단위: https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.semi_infinite_wall/semi_infinite_wall.html .

### 3.2 새 데이터셋: 점토의 건조·흡습·탈습과 수축

Peterková, Zach, Novák, Korjenic, Sulejmanovski, Sesto(2024), *Buildings* 14(12), 3836. 후속 공개 데이터 TU Wien(2026년 저장소 기록): https://doi.org/10.3390/buildings14123836 ; https://doi.org/10.48436/36gn8-rxn02 .

- 5종 점토 혼합물, Bigot 건조 시험(CSN 72 1565-1, 100×50×20 mm 시편, 최종 110°C 건조), 흡탈착(EN ISO 12571, 23°C에서 RH 33/53/75/85/98%), 수분 완충(변형 DIN 18947, RH 35→65%, 12시간 시간별 질량).
- 원자료와 가공자료, 표/그림 재현 파일 및 엑셀을 묶은 ZIP. 저장소에서 I6398_Buildings2024_OptimizingIndoorMicroclimate_data.zip (약 1 MiB)과 README.txt 확인.
- 데이터 및 문서 CC BY 4.0, 코드 MIT로 메타데이터에 표시되어 있다. 권리 근거: https://b2find.eudat.eu/dataset/afd0afdc-b43c-51f0-b62d-954a51f64303 ; 다운로드 위치: https://researchdata.tuwien.at/records/36gn8-rxn02 .
- 실험 시편과 각 출력의 완전한 계측 불확도 수치 및 수분·시편 내부온도의 동시 과도 데이터는 이번 확인에서 not found. ZIP을 직접 내려받아 검증한 것은 아니다.

Peterková, Zach, Novák, Korjenic, Schabauer, Sulejmanovski(2025), *Buildings* 15(23), 4230. 공개 후속 자료: https://doi.org/10.3390/buildings15234230 ; https://doi.org/10.48436/zq53b-my375 .

- 순수 점토와 점토-밀짚 복합체, 부피비 30:70. 23°C 흡탈착 RH 33/53/75/85/98%, 완충 시험 RH 35↔65%, Bigot 건조의 질량 및 길이, 복합체 열전도율 3시편, 상자 실험의 공기 RH와 온도.
- 파일: I6398_Buildings2025_MoistureBehavior_data.zip (4.8 MiB), README.txt. ZIP 내부에 clay_sdb_bigot_shrinkage.csv, clay_mbv_raw_timeseries.csv, clay_sorption_desorption.csv, composite_thermal_conductivity.csv, figure10_rh_temperature_e_aureum.csv, figure11_rh_temperature_c_comosum.csv, metadata/data_dictionary.csv, equipment_list.csv, known_data_anomalies_notes.txt 등. 데이터 및 문서 CC BY 4.0, scripts MIT. https://researchdata.tuwien.ac.at/records/zq53b-my375 .
- 채널별 표준불확도와 교정 이력 전체는 not found. 공기 온도 기록이 내부 세라믹 온도 기록과 같은 것은 아니다. 이 데이터로 공정용 알루미나의 건조 잠열과 내부온도 정확도를 주장할 수 없다.

[권고] 위 두 자료의 서로 다른 물리 응답을 세 단계로 사용한다. 첫째, 흡탈착 곡선을 독립 측정 물성으로 사용하고 완충 과도를 예측. 둘째, 건조 질량과 길이 변화는 동시 검증하되 Bigot 시험의 길이 변화가 비대칭 경계에서의 형상 수축을 모두 설명한다고 주장하지 않음. 셋째, 상자 시험은 가습·벽재·공기 열/수분 교환의 시스템 결합 시험으로 유지. 동일 점토 및 연구팀의 데이터라는 점을 기록하고 실험 ID 또는 혼합물 단위로 보정과 검증을 분할한다.

### 3.3 공장용 점토 벽돌 및 알루미나의 공백

*Convective Drying of Ceramic Bricks by CFD: Transport Phenomena and Process Parameters Analysis*, 2020, *Energies* 13(8), 2073 (DOI https://doi.org/10.3390/en13082073). 산업용 점토 벽돌, 제어된 건조기, 10분마다 질량과 모서리 온도 측정, 건조 질량을 얻기 위해 105°C에서 24시간 처리. 저울 정확도 ±1 g, 풍속계 정확도 ±2%를 실험 방법에서 명시. 적외선 온도계 측정 범위 −50~1000°C는 정확도가 아니며 해당 온도 불확도 not found. RAW 전체·별도 데이터 라이선스 not found; 공개 논문 및 실험 그래프 후보. 출처: https://www.mdpi.com/1996-1073/13/8/2073 . 저자 목록은 이번 검색 결과에서 완전히 재확인하지 못해 not found로 둔다.

Oummadi, Nait-Ali, Alzina, Victor, Launay, Mirdrikvand, Dreher, Rezwan, Smith(2019), *Journal of the European Ceramic Society* 39(10), 3164–3172. 새로 확인한 Bremen 기관 저장소의 저자 원고는 CC BY-NC-ND 4.0이며 공개 PDF가 있다. 무개조·비상업 조건이 붙은 원고의 라이선스를 상업적 데이터 추출/재배포 허가로 간주하지 않는다. 초기 수축 구간에서 수분 구배가 없었던 결과와 후기 구배 자료는 알루미나 및 카올린의 고정형상 확산 근사 적용 범위를 정하는 데 유용하다. https://media.suub.uni-bremen.de/entities/publication/1a49274b-4fe4-4b0c-a0f9-c3d82d87e667 . 기존 보고서의 2020년 *Open Ceramics* 논문은 질량과 직교 방향 수축 동시 측정: https://doi.org/10.1016/j.oceram.2020.100016 . 원료 배합, 내부 온도, 질량, 내부 수분, 시간 변화 경계, 물성 독립 측정과 완전한 불확도 및 상업 재사용 가능 RAW를 모두 갖춘 알루미나 성형체 데이터는 not found. 프로젝트 적용 온도·수분 범위에 공통으로 사용할 $D_w$ 또는 $h_m$의 단일 실측 범위도 not found; 재료/조건별 추정을 보편 상수로 넣지 않는다.

### 3.4 건축재료 자료의 재사용

기존의 목재 cyclic humidity(https://data.mendeley.com/datasets/dbfdm6sy6x/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11372379/)는 동적 수분 및 열 결합 검증에 계속 우선한다. Mikkonen & Vinha(2025)의 56 벽체 자료는 이번에 저장소 파일 목록을 확인했다. 39 MB의 공개 레코드에 materialProperties.zip, wallStructures.zip, src.zip, README.md, 예시 JSON 및 XLSX가 있다. 측정 위치의 온도/RH, 기하, 초기/경계 및 재료 속성이 포함된다. 상세 센서 불확도 및 라이선스 문자열은 공개 페이지에서 확인되지 않았다(not found). 대규모 입력 자동화에 매우 좋은 후보이나, 모든 벽체 케이스가 서로 독립적이라는 보장은 없다. https://zenodo.org/records/17778563 .

## 4. 진공: ISO 시험과 탈기 계수의 독립 측정

### 4.1 ISO 21360-1:2020(2판), §5.3

ISO의 공식 범위는 펌프의 체적 유량 측정, 바닥압, 압축비 및 임계 배압 시험이다. 체적 유량은 throughput, orifice, pump-down 방법으로 측정한다. 2025년 확인 결과 2020판이 유지되었다. 펌프다운은 체적을 알고 압력을 시간에 따라 재는 방법이지만, 누설·탈착·팽창 냉각·연결부 컨덕턴스의 영향을 받는다. 공식 출처 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html .

공개 미리보기의 §5.3.2–5.3.4에 따르면 펌프다운용 test dome 체적은 예상 체적 유량에 120 s를 곱한 값 이상, 3축 길이 비는 최대 10, 밸브 전환 시간은 0.5 s 미만 권장, 측정 간격은 8 s 초과, 밸브와 펌프 사이 연결 공간은 test dome 체적의 1% 미만이다. 교정 소급성과 가스 종류, 연결부, 배킹 펌프, 온도·실링·베이크 조건 등을 문서화한다. 이는 특정 시험 장치 요구이지 TAKT의 시간 스텝을 8 s로 지정하거나 모든 진공용기에 해당 비율을 강제하는 규칙이 아니다. 출처: https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 .

고정 체적·등온이고 펌프 자체 기저압을 별도 표현하는 축약식:

$$
V\frac{dp}{dt}=Q_{\rm des}(t)+Q_{\rm diff}(t)+Q_{\rm leak}+Q_{\rm perm}-S_{\rm eff}(p)(p-p_{\rm base}).
$$

$V$ m³, $p,p_{\rm base}$ Pa, $Q$ Pa·m³/s, $S_{\rm eff}$ m³/s. 선형 컨덕턴스 구간에서 직렬 연결이면 $1/S_{\rm eff}=1/S_{\rm pump}+1/C$이고 $C$ 역시 m³/s. 등온·일정 $S$·무가스부하·무시 가능한 기저압에서 $S=V\ln(p_1/p_2)/(t_2-t_1)$. 가스의 온도 변화가 무시될 수 없으면 고정 체적 이상기체 관계 $pV=nRT$에서 물질수지와 에너지 수지를 결합한다. 이 조건을 벗어나는 경우 등온식의 잔차를 펌프 효율 하나로 보정하지 않는다. 출처: Leybold *Fundamentals of Vacuum Technology* §2.3.1.1 및 §2.3.1.2 관련 설명 https://www.leybold.com/en-us/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size ; Pfeiffer *Vacuum Technology Book*, Vol. II Part 2, §1.3.5 인접 gas-load balance https://www.pfeiffer-vacuum.com/api/empolis/resource/environment/project1_p/documents/pfeifferSharepointProd/10256-vacuum-technology-book-ii-part-2.pdf . 해당 벤더 판본의 공식 발행 연도는 not found.

### 4.2 NIST·벤더·원자력 장비 자료의 검증 역할

Fedchak, Scherschligt, Avdiaj, Barker, Eckel, Bowers, O'Connell, Henderson(2021), *Journal of Vacuum Science & Technology A*, **Outgassing rate comparison of seven geometrically similar vacuum chambers of different materials and heat treatments**. NIST와 실제 제작 벤더 Anderson Dahlen 공동 연구이다. DOI https://doi.org/10.1116/6.0000657 ; 저자 원고(장치, §II, Table III, 그래프) https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 .

- 동일 형상의 304L, 316L, 316LN, Ti Grade 2, 6061 Al 및 진공 열처리 316L/316LN 두 용기. 열처리 약 950°C에서 24시간 이상.
- 물 탈기: throughput 방식, 25°C H₂O 기준 오리피스 컨덕턴스 3.15 L/s, 해당 컨덕턴스의 k=2 불확도 1% 미만. 물 탈기율의 최종 결합 불확도는 약 33%이며 반복성 약 30%가 주요 요인.
- 수소: rate-of-rise 방식, 125–150°C 최소 72시간 베이크 후 시험. 미열처리 스테인리스 수소 비탈기율 4.0×10⁻¹¹–8.0×10⁻¹¹ Pa·L/(s·cm²); Ti, Al 및 진공 열처리 316L/316LN은 1×10⁻¹¹ 미만이라는 결과. 출처: 위 NIST 원고 §§II–III 및 https://www.nist.gov/publications/outgassing-rate-comparison-seven-geometrically-similar-vacuum-chambers-different .
- 데이터는 논문 내에 있다고 저자가 명시. Table III는 실측곡선에 적합한 계수와 그 계수에서 계산된 세 시점의 탈기율이며, 세 시점의 값이 별도 독립 원자료인 것은 아니다. 공개 RAW CSV와 원고 전체의 개방 라이선스는 not found; NIST 저작물·공동 저작권 정책 확인 필요: https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications .

물 비탈기율의 power law:

$$
q(t)=q_r(t/t_r)^{-\alpha},\quad Q(t)=A_s q(t).
$$

$q_r$는 기준시간 $t_r$에서의 Pa·m³/(s·m²), $A_s$는 m², $\alpha$는 무차원. 원 논문 Table III의 시간은 s이며, 보고 단위 Pa·L/(s·cm²)는 SI의 Pa·m³/(s·m²)로 환산 시 10배이다. 기준시점 $10^4$ s에서 저자 표의 계산값 예시는 304L 2.7×10⁻⁷, 316L 반복 6.6×10⁻⁸ 및 7.7×10⁻⁸ Pa·L/(s·cm²); $\alpha$의 시험별 범위 0.83–1.3이다. 이 범위를 모든 폴리머와 초기 rough vacuum에 적용하지 않는다. Table III에 실측곡선 적합 결과의 불확도 약 33%가 표시된다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 .

별도 검증량의 정의: 격리한 일정 체적에서 $Q_{\rm RoR}=V\,dp/dt$ (다른 기체 부하·온도 영향 제거 후), 오리피스 throughput에서 $Q=C(p_{\rm up}-p_{\rm down})$ (같은 기체와 유동 구간에 대한 C). 실험 장치의 배경 탈기와 펌프·오리피스의 역할을 보존한다. NIST의 33%는 물 탈기율 불확도이지 펌프다운 압력이나 합격 허용오차가 아니다. 출처: 같은 NIST 원고 §II.

추가 실제 용기 사례: Khan, Raval, George(2021), *Materials Today: Proceedings*, 512–517, SS304L 공기 베이크 및 pressure-rise 시험. 베이크 전 75 h 펌핑 후 1.1×10⁻⁸ mbar 도달, Fig.4–5 펌핑 및 부분압 곡선. 공개 원자료와 명시적 불확도·라이선스 not found. 출처: https://doi.org/10.1016/j.matpr.2020.10.207 .

기존 보고서의 NASA 전체 펌프다운 실험 및 시료 부가 곡선은 공개 PDF 후보로 유지한다: https://ntrs.nasa.gov/citations/19740014451 ; https://ntrs.nasa.gov/citations/19680006288 . 현대 상업 펌프·용기 조합의 대기압부터 고진공까지 전체 p(t), outgassing 독립 측정, 펌프 S(p), 누설, 온도, 반복 및 RAW 라이선스를 함께 갖춘 자료는 not found.

### 4.3 벤더의 숫자를 어떻게 사용할 것인가

Leybold의 펌프다운 설계 예에서는 5 m³ 용기, 250 m³/h E250 펌프를 Roots WA1001과 조합하고 10 mbar에서 Roots를 작동시키는 시나리오를 계산한다. 예시 조합의 평균 유효속도를 압력구간에 따라 800, 900, 500 m³/h로 나눈다(각각 10–1, 1–0.05, 0.05–0.005 mbar). 이런 계산은 펌프의 압력 의존성과 제어 전환을 구현하는 데 좋지만 원시 계측 펌프다운 시험은 아니다. 출처: https://www.leybold.com/en/knowledge/vacuum-fundamentals/vacuum-generation/calculating-pump-down-time .

[권고] 펌프곡선과 베이크 전력·시간은 공급자 입력/설계 기준, 독립 용기 p(t)는 검증, 탈기율 시험은 표면 부하의 검증으로 분류한다. 목표 압력에 도달하는 시간, 압력 로그 이력, 기체부하를 따로 평가한다. 모델이 압력 목표를 만족한다고 선언하려면 목표 압력의 실제 마진과 압력계의 유효 측정 영역을 사용한다. 정해진 p(t) 하나로 S와 Q를 함께 역추정하면 분리하기 어려우므로 검증 전에 다른 실험으로 각각 고정한다.

## 5. 고체 가열과 접촉 열저항: 시험 방법의 적용 범위

ASTM D5470-17(2024 재승인), §§5.1–5.4는 전기 절연 열전달 재료의 정상상태 열 임피던스를 측정한다. 얇은 시편에 적합하지만 균일하고 평행한 열류라는 이상 조건이 실제 장비와 다르면 결과의 직접 적용이 제한된다. 접촉저항이 시편 열저항에 대해 명목상 1% 미만일 때만 접촉을 무시하고 겉보기 열전도도를 계산할 수 있으며, 다른 두께의 측정에서 기울기 역수와 절편으로 물성 및 양쪽 접촉저항 합을 분리한다. https://store.astm.org/d5470-17r24.html .

$$
Z''=\frac{\Delta T}{q''}=\frac{L}{k_{\rm app}}+R_{c,1}''+R_{c,2}'',\quad
R_c''=1/h_c,\quad \dot Q=h_c A_c(T_1-T_2).
$$

$Z'',R_c''$ m²·K/W, $q''$ W/m², $L$ m, $k_{\rm app}$ W/(m·K), $h_c$ W/(m²·K), $A_c$ m², $\dot Q$ W. 두 접촉의 절편을 개별 계수로 자동 균분하려면 대칭 접촉이라는 추가 가정이 필요하다. 접촉 압력, 표면 상태, 온도와 열경로를 별도로 명시해야 한다. 위 식은 ASTM의 두께-임피던스 방법과 접촉 네트워크 표현에 해당한다. 출처 https://store.astm.org/d5470-17r24.html .

| 원자료·실측 사례 | 수치·범위 | 불확도·접근·라이선스 |
|---|---|---|
| Joshi et al. 2025 Dryad, modified ASTM D5470(기존 보고서) | 열전대 6개, 1 kHz 기록, TIM 유무, graphite/Ti 시편, CAD와 분석 notebook | 정상상태 임피던스 불확도 notebook 포함. 별도의 순간 접촉저항 독립 측정은 not found. CC0 정책 및 자료 https://doi.org/10.5061/dryad.mcvdnckck ; https://datadryad.org/terms |
| Kreider, DeWitt, Fowler, Proctor, Kimes, Ripple, Tsai(2004), SPIE *Data Analysis and Modeling for Process Control* | 생산형 track hot/chill plate에서 센서 웨이퍼: 가열 시정수 4.6–5.0 s, 냉각 5.6–6.4 s. PRT/TFTC 비교 | 상용 센서의 보고된 k=1 온도 불확도 20 mK(15–230°C); 반복 시정수 약 0.3 s. 이는 가열 이력 모든 점의 불확도가 아님. 공개 논문, 원시 CSV/재배포 라이선스 not found. https://www.nist.gov/publications/comparing-transient-response-resistive-type-sensor-thin-film-thermocouple-during-post |
| 1994 SPIE 공개 저자 자료, lithoguru, wafer bake 사례 | 200 mm Si 웨이퍼, SVG Series 90 track, 0.35 s 간격, 진공 접촉 on/off. 적합값 $R_c''=0.00035$ m²·K/W와 상면 $h=10$ W/(m²·K) | 온도 센서 교정 표준과의 차이 0.01°C 이내라는 보고, 동적 합성 불확도 not found. 두 계수는 같은 온도 이력에서 추정하였으므로 독립 계수 아님. 저자 및 proceedings 세부사항 이번 확인에서 not found. 그래프 자료, 상업 재배포 라이선스 not found. https://www.lithoguru.com/scientist/litho_papers/1994_38_Modeling%20of%20Solvent%20Evaporation%20Effects.pdf |

KLA SensArray의 Process Probe 1840/1850은 공정 자격 검증 및 장비 매칭을 위한 실시간 hot-plate 웨이퍼 온도 측정에 사용되며 제품 범위는 각각 0–250°C, 0–350°C이다. HighTemp 제품은 200/300 mm, 20–500°C 공정 온도의 시간·공간 분포 측정을 표방한다. 이는 벤더 제품의 작동 범위로 시험 불확도, 보증 정확도 또는 실험 데이터 공개를 의미하지 않는다. 원자료, 공정별 교정 성적서 및 측정 불확도 not found. https://ask.kla-tencor.com/products/wafer-manufacturing/wafer-in-situ-process-management ; https://ask.kla-tencor.com/products/packaging-manufacturing/packaging-in-situ-process-management .

[권고] ASTM 장치에서 물성 및 정상 저항 측정, wafer 또는 plate의 독립 가열/냉각 시계열 검증, 여러 위치 온도 균일도 및 센서 지연 검증의 세 단계로 진행한다. 집중열용량 근사를 쓰면 $m c_p\,dT/dt=\dot Q_{\rm in}-\dot Q_{\rm loss}$, $m$ kg, $c_p$ J/(kg·K), 단일 선형 열전달 조건에서 $\tau=mc_p/G$, $G$ W/K. 실제 온도 경계와 계측 응답시간을 별도로 고정한다. 1994년 적합 사례의 $h_c=1/R_c''$는 약 2.86×10³ W/(m²·K)라는 환산 예에 지나지 않는다. 다른 압력 및 거칠기·웨이퍼에 사용할 수 있는 보편적 접촉계수 범위와 독립 접촉저항+시계열+불확도+명시적 라이선스의 완전한 wafer 데이터는 not found.

## 6. 좁은 채널 표면 반응·흡착: 실제 공정의 시험 칩과 데이터 분리

VTT의 Utriainen, Korpelainen, Ylivaara, Gao, Ylilammi, Puurunen(2018), *PillarHall LHAR structure for Thin Film Conformality Measurements*, 연구기관 공개 conference abstract는 당시 표준화된 conformality 측정법이 부재하다는 문제에서 출발한다. Prototype 3B의 대표 높이는 500 nm, 선택 높이 100–2000 nm, 채널 길이는 1–5000 μm, 대표 500 nm 높이에서 AR 2:1–10000:1. 실제 측정용 구조의 형상 범위이며 엔진의 보장 범위가 아니다. https://cris.vtt.fi/en/publications/pillarhall-lhar-structure-for-thin-film-conformality-measurements/ .

ISO 9277:2022, 3판은 BET 물리흡착으로 고체 전체 비표면적을 측정한다. ISO 15901-1:2016은 수은 압입에 의한 공극 특성 평가를 정의한다. 둘은 표면적이나 공극 형상을 측정하는 표준이며 좁은 채널에서 ALD 전구체 반응의 시간 이력, sticking coefficient, 반응열을 직접 제공하지 않는다. https://www.iso.org/standard/71014.html ; https://www.iso.org/standard/56005.html . 임의 형상의 ALD 채널에 대해 SEMI 등 업계 표준이 규정한 공통 penetration-depth 합격 허용오차 및 표준화된 공개 실험 패키지는 not found.

| 자료 | 실제 측정/설정 | 접근·불확도 및 판정 |
|---|---|---|
| Puurunen & Ylivaara(2021), Zenodo 3974438 | TMA/H₂O ALD, 300°C, 500 cycles, 500 nm LHAR, 위치별 Al₂O₃ 막 두께 | 기존 보고서의 CC BY 4.0 자료; 이번 직접 재열기는 429, 개별 점 불확도 not found. https://zenodo.org/records/3974438 |
| Yim et al.(2020), *Physical Chemistry Chemical Physics* | Table 1: 채널 높이, pulse/purge, cycle, pillar layout 및 광학 배율을 변화시킨 실측, 성장량/cycle, 50% 침투거리, front slope. ESI의 시편 식별 정보 포함 | 출판 논문 표+보충자료; 각 독립 시편의 원자료 및 점별 불확도 전부 not found. https://doi.org/10.1039/D0CP03358H ; https://pubs.rsc.org/en/content/articlehtml/2020/cp/d0cp03358h |
| Yim, Verkama, Puurunen(2023), Zenodo 6997243 (2022 PCCP 연구의 Fig.4) | 500 nm 채널의 여러 두께 프로파일 **계산값** | Excel은 다른 모델 구현 검증에 사용 가능, 실측이 아님. 라이선스 직접 재확인 not found. https://zenodo.org/records/6997243 ; https://doi.org/10.1039/D1CP04758B |
| 실제 공정의 불규칙 3D 채널, 반응 발열 및 시간별 공급을 동시 계측한 열린 자료 | not found | 측정 불확도·라이선스·다운로드 not found |

고정 단면, 1차원 축약 질량수지 후보:

$$
\partial_t c=D_{\rm eff}\partial_{xx}c-\frac{P_s}{A_g}J_s,\quad
J_s=k_s c(1-\theta),\quad
\Gamma_{\max}\partial_t\theta=J_s.
$$

$c$ mol/m³, $D_{\rm eff}$ m²/s, $P_s/A_g$ m⁻¹(반응 둘레/가스 단면), $J_s$ mol/(m²·s), $k_s$ m/s, $\theta$ 점유율(무차원), $\Gamma_{\max}$ mol/m². 이 식은 비가역 1:1 site 점유 및 일정 단면에서만 쓰는 TAKT 후보이다. ALD의 다단계 반응, 부반응, 성장으로 인한 단면 변화, 가스 공급 결합, 열효과는 별도 모형으로 표현해야 한다. 계수의 독립 실측 범위는 not found; 해당 두께곡선에서 역산한 계수를 그 곡선의 독립 검증용으로 쓰지 않는다. 관련 비교 모델과 실험: https://doi.org/10.1039/D1CP04758B ; https://doi.org/10.1039/D0CP03358H .

[권고] 초기 plateau 두께 $d_0$ (nm), $x_{50}$ (μm; plateau의 50% 두께에 도달한 위치로 시험 정의 통일), 프로파일 $d(x)$ 및 front slope를 독립 응답으로 등록한다. 성장막 두께가 단일 pulse 표면 coverage와 동일하지 않다는 점을 adapter에 기록한다. 공급시간과 purge가 다른 시편 전체를 holdout으로 남겨야 한다. 고정 온도 ALD 사례에서의 성공은 표면 반응열의 검증이 아니다.

## 7. 국제 벤치마크: 표준 통과와 실제 정확도를 어떻게 구별하는가

| 벤치마크 | 현장/벤더의 사용 방법 및 실제 보고 수준 | TAKT 해석 |
|---|---|---|
| HAMSTAD, EU 프로젝트 G6RD-CT-2000-00260, 1D 열·수분 | 기존에 정리된 benchmark suite. 원 프로젝트 및 기준 자료 https://cordis.europa.eu/project/id/G6RD-CT-2000-00260 ; https://repository.tno.nl/SingleDoc?find=UID+039cd736-b295-4f3b-b877-02daf79c0779 | 해석해 및 복수 코드의 참조 분포에 비교. 모든 문제에 대해 좋은 코드의 보편 RMSE not found. 실제 건조 실험을 대체하지 않음 |
| EN 15026:2007 Annex A, WUFI 및 COMSOL | 온도 20→30°C, RH 50→95% 경계 변화, 7/30/365일 분포. WUFI와 COMSOL 6.4가 허용 범위 충족을 제시. WUFI 구판 예시의 허용 편차 2.5%를 참조 해에 대한 해당 벤치마크 기준으로만 사용. https://wufi.de/download/EN15026_en.pdf ; https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.semi_infinite_wall/semi_infinite_wall.html | 규범 시험 해석 결과와 일치하는지 검사. EN 15026:2023의 최신 요구는 별도 확인하며 2007판 허용오차를 무조건 승계하지 않음 |
| EN 15026:2023 | 공개 preview는 Annex B에 수치도구 benchmark를 둔다. 재료 함수, 초기·경계, 시간변화 열·수분 출력을 요구한다. https://standards.iteh.ai/catalog/standards/cen/65e1b928-ca9c-4a7a-ac09-7f9776e3e27b/en-15026-2023 | 2023판의 개별 모든 합격 수치 및 문제별 판정 규칙은 유료 본문 검토 전 not found |
| ASHRAE Standard 140-2023 및 BESTEST | 2025년 사용자 지침 Part I §C는 2023판에 경험적 시험이 없고 해석적/비교 시험이라고 명시. https://data.ashrae.org/standard140/140UsersManual-PartI-Final%20%28050825%29.pdf ; 자원 https://data.ashrae.org/standard140/ | 개별 reference range와 통과 규칙은 해당 버전 그대로. 코드 간 범위가 계측 불확도가 아님 |
| IEA EBC Annex 41 (2003–2007), Whole Building Heat, Air and Moisture | Roels 등 2008년 실험 수분 완충, 공통 모델 비교와 실제 계측 보고서. https://www.iea-ebc.org/projects/project?AnnexID=41 | 함수·계측 정의를 재사용; 모든 실험의 RAW와 라이선스·불확도 단일 패키지 not found |
| IEA EBC Annex 58, Strachan, Svehla, Heusler, Kersken(2016), *Journal of Building Performance Simulation* | 실제 Twin Houses, 일정 온도 및 의사무작위 열 입력, 자유 응답, 약 2개월 1분 데이터, 21팀 예측 비교. 논문 supplementary material에 실험 사양·자료 위치. https://doi.org/10.1080/19401493.2015.1064480 ; https://strathprints.strath.ac.uk/53462/ ; https://www.iea-ebc.org/projects/project?AnnexID=58 | 실제 경계 변화에 대한 시스템 열응답 후보. 전체 RAW/라이선스, 개별 채널 불확도와 정확도 수치 이번 확인에서는 not found; 보고서에서 확보 후 적용 |
| ETNA, Building Simulation 2025, *ETNA empirical validation: initial steady-state cases and simulation trials* | ASHRAE 140에 최초 경험적 사례를 포함하려는 작업. 쌍둥이 16.5 m² test cell, 정상 난방 에너지 측정과 불확도 기반 target range, 실측 UA로 일부 물성 입력 추정. https://doi.org/10.26868/25222708.2025.1269 ; https://publications.ibpsa.org/conference/paper/?id=bs2025_1269 | 실험 기반 표준 추진 사례. 공개 실험 RAW/라이선스 및 최종 표준 채택 여부 not found; 입력 추정에 쓰인 응답과 독립 검증 응답을 명시해야 함 |
| ERCOFTAC Classic Collection / NIST | 실험, DNS/LES 등이 섞인 유동 자료 및 공공 계측 보고서. https://www.ercoftac.com/products_and_services/classic_collection_database/ ; https://cfd.mace.manchester.ac.uk/ercoftac/doku.php ; https://doi.org/10.6028/NIST.TN.2342 | ERCOFTAC 케이스별 출처, 경계조건, 불확도, 권리 확인; 3D 유동장 시험과 배관 네트워크 손실·분기 검증을 별도 관리 |

COMSOL 6.4의 EN 15026:2007 예는 반무한 벽을 유한 길이로 모델링하고, 기준 물성(예: 건조 밀도 2145.88 kg/m³, 비열 850 J/(kg·K), 열전도율 함수 $k=1.5+0.0158w$ W/(m·K), $w$ kg/m³)을 명시한다. 이 숫자는 해당 검증 예의 입력이지 모든 건조 재료의 범위가 아니다. COMSOL의 공개 예제는 온도와 수분 분포 모두 규범 참조 범위 안에 든다고 설명하지만 수치별 최대 편차는 not found. https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.semi_infinite_wall/semi_infinite_wall.html .

Fraunhofer WUFI의 validation 페이지는 필요한 초기/경계·구조·재료 속성을 모두 제공하는 공개 실험이 드물어서 자체 미공개 시험도 사용한다고 설명하고, neutron radiography 건조 및 현장 온습도 비교 연구를 열거한다. 이는 상용 도구의 검증이 항상 공개 원자료로 재현되는 것은 아니라는 직접적인 실무 근거다. https://wufi.de/en/software/validation/ .

## 8. 허용오차의 사전 확정: V&V 20, V&V 40, 시험기관 판정 규칙의 결합

### 8.1 각 표준의 책임

- ASME V&V 20-2009, *Verification and Validation in Computational Fluid Dynamics and Heat Transfer*: 지정 검증 변수와 검증점에서 계산/시험 차이 및 실험·수치·입력 불확도를 평가. 표준 자체는 모든 산업의 pass/fail 허용오차를 정하지 않는다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; Eça 등의 해석 https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .
- ASME V&V 40-2018은 의료기기 모델의 결정 위험과 의존도에 적합한 신뢰도를 판단하는 체계이다. 공장에 법적·규격상 의무 적용한다고 주장하지 않고 목적에 맞게 차용한다. https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices .
- FDA 2023년 최종 지침(§V–VI)은 사용 목적, 질문, 모델 위험 및 필요한 신뢰도 근거를 구체화한다. 공통 물리 엔진에서는 교육용 비교, 공정 레시피 후보 선별, 실제 안전/품질 관련 제어의 사용 목적을 별도 계약으로 둔다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .
- NASA-STD-7009B(2024-03-05)는 프로젝트가 합격 기준을 정하고 권한 있는 기술 책임자가 승인하도록 요구하는 체계다. 제조 모델에 채택할 프로젝트 운영 관행으로 적절하다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .
- JCGM 106:2012 §§5, 9는 계측 불확도를 적합성 판단에 반영하고 허용 한계와 판정 한계를 분리하며 오합격·오불합격 위험을 고려한다. ILAC G8:09/2019는 ISO/IEC 17025:2017 관련 적합성 진술 및 판정 규칙의 실무 지침이다. 두 문서는 시뮬레이션 정확도 자체의 표준이 아니라 그 판정 로직의 참고 근거이다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ .

### 8.2 V&V 20의 오차와 불확도, 계측 판정과의 연결

검증점의 출력값을 $S$ (simulation), $D$ (data)라 할 때:

$$
E=S-D,\quad
u_{\rm val}=\sqrt{u_D^2+u_{\rm num}^2+u_{\rm input}^2}.
$$

모든 항의 단위는 해당 출력과 같다. $u_D$는 계측 표준불확도, $u_{\rm num}$은 시간/공간 이산화 및 반복수렴 등의 표준불확도, $u_{\rm input}$은 입력 및 물성 불확도가 출력에 전파된 결과. 위 제곱합은 독립이라는 가정에서의 단순화이고, 공유 계측·입력 등 상관성이 있으면 covariance를 포함해야 한다. 일반적으로 $u_E^2=u_S^2+u_D^2-2\,\mathrm{Cov}(S,D)$이다. $u_{\rm input}^2 \approx J\Sigma_xJ^T$ (1차 민감도, $J=\partial S/\partial x$) 또는 비선형성이 크면 정해진 입력분포로 표본 전파한다. 수치 불확도·입력 불확도는 모델 오차를 흡수하도록 잔차에서 임의 추정하지 않는다. 근거: ASME V&V 20 위 표준 및 https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

확장불확도 $U_{\rm val}=k u_{\rm val}$에서 $k$는 분포, 자유도, 목표 coverage에 따라 사전에 선택한다. $k=2$가 언제나 정확히 95%는 아니다. 제조 승인 규칙으로 다음의 **TAKT 제안**을 채택한다(ASME가 이 세 상태를 강제한다는 의미 아님).

$$
\begin{array}{ll}
\text{PASS} & |E|+U_{\rm val}\le T_{\rm use}\\
\text{FAIL} & \max(0,|E|-U_{\rm val})> T_{\rm use}\\
\text{INCONCLUSIVE} & \text{otherwise}.
\end{array}
$$

$T_{\rm use}$는 사전 승인된 허용 모델 편차이며 출력과 같은 단위이다. 누락된 불확도는 0으로 놓지 않는다. 판정 근거의 구조는 JCGM 106 §9 guard band 및 ILAC G8; 검증 불확도 정의는 ASME V&V 20이다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

예: 물 탈기율의 NIST 보고 결합 표준불확도 33%를 동일 모델 검증점에 적용할 수 있고 다른 항이 매우 작으며 k=2를 적용할 경우, 계측 불확도만으로 약 66%의 상대 expanded uncertainty가 된다. 이는 가정에 따른 환산 설명이다. 만약 허용오차가 그보다 작다면 잔차가 0이어도 이 보수적 PASS 판정은 불가능하다. 좋은 데이터가 부족하다고 사후 허용폭을 키우지 말고 더 좋은 계측 또는 목적 변경을 검토한다. NIST 근거 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 .

### 8.3 시간 이력, 면적 검증 지표, 분포

단순 RMSE 하나로 순간 과열이나 잘못된 도달 시간을 감추지 않는다. 동일한 시간/공간 좌표의 잔차 $e_i=S_i-D_i$에 대한 제안 지표:

$$
RMSE=\sqrt{\sum_i w_i e_i^2/\sum_i w_i},\quad
MAE=\sum_i w_i|e_i|/\sum_i w_i,\quad
e_{\max}=\max_i|e_i|.
$$

$w_i$는 비음수 고정 가중치(예: 시간간격 s 또는 공간구간 m), 결과 단위는 출력 단위. 시간 이력의 실제 비교 면적은 $A_t=\int_{t_0}^{t_1}|S(t)-D(t)|dt$ (출력 단위×s), 길이 정규화는 $A_t/(t_1-t_0)$. 시간축 오차, 누락 처리, 시간동기, 보간법, 초기화 제외 구간은 데이터 공개 전 고정한다. 열과 수분의 서로 다른 단위는 임의 합산하지 않는다. 곡선 단위의 오차 개념 관련 Oberkampf & Barone(2006), *Journal of Computational Physics*, https://www.sciencedirect.com/science/article/pii/S0021999106001860 . 위 RMSE/MAE 등의 선택은 프로젝트 제안이다.

확률론적 area validation metric은 위 시간곡선 면적과 다른 지표이다. OECD/NEA 보고서 CSNI/R(2020)16은 Ferson 등(2008)에서의 CDF 면적을 소개한다.

$$
A_F=\int_{-\infty}^{+\infty}|F_S(y)-F_D(y)|dy.
$$

$F_S,F_D$는 같은 관심량 $y$에 대한 계산/실험 누적분포. $A_F$는 $y$와 동일 단위, 0이면 두 CDF가 동일하다. 출처 https://oecdnea.org/nsd/docs/2020/csni-r2020-16.pdf . 유한 표본, 시험 반복, 계측 오차 분포 및 가중치가 필요하다. 단순 시간 순서를 무시한 CDF 일치만으로 시간응답 정확도를 주장하면 안 된다. 예컨대 가열과 냉각의 시점이 뒤바뀌어도 전체 온도 분포는 같을 수 있기 때문이다. 반복실험 단위로 분포를 만들며 단일 센서의 자기상관된 1,202개 샘플을 1,202회 독립 반복으로 해석하지 않는다. 면적 지표의 불확도는 데이터·모델 불확도 전파로 별도 산출하며 단일 시점 U를 그대로 붙이지 않는다. 문헌에서 TAKT 전체에 통용되는 $A_F$ 허용 한계는 not found.

### 8.4 intended use에서 수치를 결정하는 절차

[권고: 구현 계약] 허용 오차를 실험 장치의 정밀도가 아니라 실제 의사결정의 남은 여유로 먼저 정한다. 예컨대 최대 허용 온도 $T_{\max}$와 잔류 수분 규격 $X_{\max}$가 있고 예측값 $\hat T,\hat X$를 쓰면, 실제 위험 방향에서 다음을 만족하도록 여유를 확보한다.

$$
\hat T+B_T\le T_{\max},\qquad
\hat X+B_X\le X_{\max}.
$$

$B_T,B_X$는 해당 사용 조건에 대한 보수적인 예측 오차 상계이며 단일 검증점의 $|E|+U_{\rm val}$를 검증 범위 밖에 그대로 사용하지 않는다. 다른 교란(센서 제어오차, 로트·재료변동, 경계 변화, 안전 여유)을 예산에 배정한다. 예컨대 일방향 오차 상계 합으로 총 마진 $\Delta_{\rm decision}$을 나누면 $T_{\rm use}\le \Delta_{\rm decision}-B_{\rm other}$가 필요하다. 두 후보 차이 $g_1-g_2$를 비교할 경우 상계가 각각 $B_1,B_2$이면 $|g_1-g_2|>B_1+B_2$가 보수적인 순위 안정 조건이다(오차의 상관구조가 있으면 차이의 불확도를 직접 평가 가능).

사용 목적 | 계약의 기준 | 현재 공백
---|---|---
가상 장비 조작 및 교육 | 허용할 현상·순서·에너지 질량 보존과 정량 오차 표시 | 실제 제품 규격과 동일한 수치 필요성은 별도 결정
공정 레시피 후보 선별 | 온도 K, 잔류수분 kg/kg, 도달 시간 s, 압력 Pa의 결정 변화 최소 여유 | 실제 공정 허용치 및 센서 불확도 not found
생산 장비의 자동 설정 | 사용 범위의 예측 오차 상계 + 계측/공정변동 + 안전 여유, 불확실하면 실행하지 않음 | 설비 제조사 및 품질 관리 승인 기준 not found

근거는 NASA의 사전 프로젝트 승인, FDA의 COU/risk, JCGM의 판정 위험 원칙이다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . TAKT가 실제 공정 마진을 아직 제공하지 않았으므로 모든 물리에 ±5% 또는 ±10% 같은 절대 합격 기준을 지정하는 근거는 not found. 허용오차 필드를 비워 두고 정량 승인 불가 상태로 표현하는 것이 맞다.

### 8.5 보정·검증 분리 및 판정 기록

다음은 위 표준과 기관 사례를 공통 엔진의 릴리스 과정에 적용한 권고이다.

1. 관심 응답, 운전 구간, 시험의 목표·위험·허용오차·불확도 출처, 성공/실패/유보 규칙을 작성한다. 합격 지표와 참고 지표를 구별하고 필수 지표는 모두 통과하게 한다.
2. 원 데이터의 출처 URL, 버전, 파일 해시, 라이선스, 시험 장치·시편·계측기, 교정 상태, 전처리 및 단위, 제외 조건을 고정한다.
3. 훈련/계수 보정과 검증을 시험 run·시편·geometry·온습도 경계 단위로 나눈다. 한 실험의 인접 시점 무작위 분할은 독립 holdout으로 취급하지 않는다. 물성 독립 측정은 입력으로 허용하지만 검증 응답에서 역산한 계수는 보정으로 표시한다.
4. 코드 commit, FMU 해시/버전·솔버·플랫폼, CAD 및 face role, 초기/경계조건, 시간 스텝 및 보간, 허용오차와 지표 정의를 동결하고 가능한 경우 예측 제출 후 holdout을 공개한다. 공개 데이터의 결과를 개발자가 이미 본 경우 엄밀한 blind validation이라 주장하지 않는다.
5. 데이터 공개 이후 판정을 변경하지 않는다. 실패 후 모델 개선은 새 버전이며 이미 사용한 시험은 회귀/개선 사례로 남긴다. 새로운 독립 증거에서 재승인한다.
6. 비정상, 결측, 계측 분해능 이하, 동결 범위 밖, 원자료의 불확도/라이선스 미확인 시 원인을 기록한다. 결측 uncertainty를 0으로 설정하지 않는다.
7. 시험 증거의 상태를 ANALYTIC, CODE-COMPARE, REGRESSION, CALIBRATION, EXP-RAW, EXP-TABLE, EXP-GRAPH로 구분하고 acceptance 상태를 별도 필드(PASS/FAIL/INCONCLUSIVE/OUT-OF-SCOPE/NOT-TESTED)로 둔다.
8. 현장 데이터가 제공되면 원인 추적 가능한 잔차와 계측 불확도를 저장한다. 모델 수정·재보정은 정식 승인 절차를 거치며 운영 중 온라인 적응을 한다면 적용 시점과 버전을 분리한다.

근거: https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; Annex 58의 복수 팀 사전 예측 사례 https://doi.org/10.1080/19401493.2015.1064480 .

## 9. 상용 및 오픈소스 라이브러리는 실제로 어떻게 검증을 문서화하는가

| 도구 | 문서화된 관행 | 우리에게 필요한 변화 |
|---|---|---|
| Modelica Standard Library 4.0.0 | 압력손실 식, 제한 범위, 문헌의 판/페이지 및 결과 그래프를 함께 문서화. https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.Dissipation.Utilities.SharedDocumentation.PressureLoss.Bend.dp_curvedOverall.html | adapter가 지원하는 형상/유동 범위를 코드로 검사; 호출 성공과 계수 타당성 분리 |
| Modelica Buildings HeatExchangers.Validation | 해석해에 비교한 결과를 라이브러리 변경시 연속 시험할 reference data로 보관. https://build.openmodelica.org/Documentation/Buildings.Fluid.HeatExchangers.Validation.html | reference 출력은 회귀 시험이지 실측 증거가 아님 |
| Buildings PlugFlowULg | 실제 Liège 열 네트워크 실험과 MSL pipe 비교. 초기 온도가 초기화되지 않아 약 10000 s 이전 출구 온도를 고려하지 말라고 설명, 단열/외기 열저항 보정도 명시. https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.FixedResistances.Validation.PlugFlowPipes.PlugFlowULg.html | 실측 포함 여부, 초기화 제외와 보정 근거를 별도 기록. 이번에 직접 페이지 다시 열기는 실패하여 검색 발췌 수준에서 확인 |
| MathWorks Simscape Fluids T-Junction | 여러 상관식 선택과 모드별 계수, 수치 안정 설정 설명. https://www.mathworks.com/help/hydro/ref/tjunctiontl.html | default 값이 실제 장비 계측값인지 수치 설정인지 분리 |
| COMSOL 6.4 application library | EN 15026:2007 benchmark의 물성 함수와 모델링 단계, 검증 시점·참조 범위 제시. https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.semi_infinite_wall/semi_infinite_wall.html | 동일 케이스의 입력·참조·결과·사용 버전까지 재현 가능하게 함 |
| Fraunhofer WUFI | 규범 문제와 실험 및 실제 건물 결과를 혼합하되 정확한 경계·물성 필요와 미공개 실험 사용을 설명. https://wufi.de/en/software/validation/ | 공개 및 사내 evidence를 구분하고 미공개 시험을 공개 재현 가능이라고 표시하지 않음 |
| Siemens Simcenter Amesim TEM, 공식 벤더 글(2026) | 시계열 누적 오차, 절대오차, 최고압력, 안정화 시간 등 KPI를 사전 정의하고 CI/CD에 사용. 예시 온도오차 0.1°C, 최대압력 2.5 bar, 안정화 30 s. 실제 시험 데이터 비교는 모델에 포함시켜야 하며 TEM 단독으로 직접 비교하지 않는다고 설명. https://blogs.sw.siemens.com/simcenter/simulation-model-automated-validation/ | 이 수치는 도구 설명 예이지 규범적 합격 값이 아니다. 검증 판정 계약을 CI에서 실행하고 실험과 회귀 비교 유형을 분리 |
| FMI | 상태 저장/복원·직렬화는 FMU capability flag가 지원할 때 가능, 동일 FMU/플랫폼 기준; 다른 버전/플랫폼 이동은 구현 의존. https://fmi-standard.org/docs/main/ | 공통 엔진의 30→60 s replay 검증과 실험 정확도 분리. FMI 버전, capability, 내부 솔버 상태, 경계 이벤트 및 커플링 step을 저장 |

실무적인 핵심은 검증 문서에 단일 "validated" 플래그를 두지 않는 것이다. 계산 도구가 같아도 모델 정의, 물성, 해상도, 설정, 입력 및 CAD 의미 매핑이 바뀌면 기존 증거의 전이 가능성을 다시 검토한다. 특히 FMU 연결이 정상적으로 수행되는 것, 연속 엘보의 올바른 CAD face 역할 연결, 열/물질 보존, 실측과의 일치, 레시피 결정 안정성은 다른 검증 질문이다. 이 구분은 위 MSL·COMSOL·FMI 문서와 NASA의 모델 수명주기 승인 원칙에 따른 프로젝트 설계 권고이다.

## 10. 구현 우선순위: 사전 계약을 갖춘 검증용 짧은 목록

순위는 이번 실무 관점에서 작성한 제안이다. 기존 일반 보고서의 단일 엘보·PillarHall 등의 가치를 부정하는 것이 아니라 현재 열린 문제와 계측 가능성 및 독립성을 함께 고려했다. 실험 전체를 실행하거나 채택하지 않았다. 표의 $T_i$는 프로젝트 책임자가 데이터 비교 전 정해야 할 허용 모델 편차이며, U는 같은 응답량에 대한 불확도이다. 수치 규격 미확정이면 실험과 비교하고 오차를 기록할 수 있지만 정량 합격을 선언하지 않는다.

| 순위 | 데이터/시험 | 사전 판정 규칙과 단위 | 제한 및 출처 |
|---:|---|---|---|
| 1 | NIST TN 2342 단일 엘보/직관 | Δp Pa 및 K 무차원, 불확도 포함 $|E|+U\le T_i$ | 기존 구현에 가장 직접적이고 계측 예산 존재. https://doi.org/10.6028/NIST.TN.2342 |
| 2 | TU Wien 5종 점토 및 점토-밀짚 원자료 | 평형 X kg/kg, 독립 과도 MAE kg/kg, 수축률 무차원 각각 판정; 시편/실험 전체 holdout | 온도 결합은 공기와 내부 시편 온도 구분, 완전한 uncertainty 확보 전 유보. https://doi.org/10.48436/36gn8-rxn02 ; https://doi.org/10.48436/zq53b-my375 |
| 3 | RP-1682 연속 Z/U 엘보 | K_pair 및 상호작용 I_K 무차원, s/D별 필수 판정; 실험 불확도 적용 | 공기 덕트, 305 mm 5-gore; 액체나 다른 형상에 직접 전이 금지. https://doi.org/10.1080/23744731.2016.1268904 |
| 4 | NIST 7용기 탈기율 | q(t) Pa·m³/(s·m²), 기준 시간/로그 응답 및 불확도; 보정곡선과 holdout 곡선 분리 | 표의 적합치 자체를 RAW 실험으로 분류하지 않음. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 |
| 5 | Dryad D5470 및 Kreider wafer 동특성 | 정상 Z'' m²·K/W, 온도 이력 K, 도달 및 시정수 s 분리; 동일 열이력으로 접촉계수 적합 금지 | 소재와 인터페이스를 한정; 웨이퍼 실측 RAW·권리 미확인. https://doi.org/10.5061/dryad.mcvdnckck ; https://www.nist.gov/publications/comparing-transient-response-resistive-type-sensor-thin-film-thermocouple-during-post |
| 6 | PillarHall의 독립 시편 | 두께 RMSE nm, x50 μm, plateau 편차 nm; pulse/purge 단위 holdout | 일정 단면 ALD 검증 한정. https://zenodo.org/records/3974438 ; https://doi.org/10.1039/D0CP03358H |
| 7 | 동적 목재 습도 시험 | 수분 kg/kg 및 시편 온도 K 모두 필수, 흡탈착 주기별 판정 | 라이선스 및 상세 불확도 확인. https://data.mendeley.com/datasets/dbfdm6sy6x/1 |
| 8 | NASA 전체 펌프다운 + 현대 용기 곡선 후보 | log10(p/1 Pa) 오차 및 목표도달 s, 압력계 구간별 측정/디지타이징 불확도 | 공개 RAW 완전성 제한. https://ntrs.nasa.gov/citations/19680006288 ; https://ntrs.nasa.gov/citations/19740014451 ; https://doi.org/10.1016/j.matpr.2020.10.207 |
| 9 | Bettis out-of-plane, JSME tee, NASA Dittrich manifold | 형상·Re·분류/합류별 K/Pa 및 분기 유량 분율, 불확도 없으면 유보 | 자료 접근·권리 및 점별 U 먼저 확보. https://digital.library.unt.edu/ark:/67531/metadc715556/ ; https://doi.org/10.1299/jsmeb.39.489 ; https://ntrs.nasa.gov/citations/19720011305 |
| 10 | Mikkonen 56벽, IEA Annex 58 | 지정 위치 T K, RH %p, 에너지 J 또는 W 및 시간응답의 필수 지표; 실측 boundary의 입력 uncertainty 포함 | 부품 시험 이후 시스템 결합 검증. https://zenodo.org/records/17778563 ; https://doi.org/10.1080/19401493.2015.1064480 |
| 병행 선행 게이트 | EN 15026/HAMSTAD/BESTEST 및 FMI replay | 각 규범 버전의 고유 기준, 해석 오차, 보존, 시간 수렴, 연속/복원 결과 일치 | EXP 승인으로 계산하지 않음. https://wufi.de/en/software/validation/ ; https://data.ashrae.org/standard140/ ; https://fmi-standard.org/docs/main/ |

위 자료에 대해 공개 데이터 파일을 실제 내려받아 해시와 교정표를 검증한 이후에 manifest를 승인할 것을 권고한다. 특히 연속 엘보 실험의 상세 계수표, 단상 티/매니폴드의 RAW와 불확도, 알루미나 동시 열·수분 RAW, 진공 전체 p(t)와 독립 탈기, 과도 열접촉의 독립 계수, 좁은 채널 발열에 대한 증거는 아직 부족하다. 모든 데이터를 활용한 검증 결과 및 프로젝트 의사결정에 필요한 절대 수치 허용오차는 not found이며, 이번 보고서는 데이터 탐색과 판정 규칙 제안에 한한다.

## 11. 이 시각이 우리 사례에서 바꾸는 것

| 우리 사례 권고 | 직접 지지하는 출처 URL |
|---|---|
| 단일 엘보 성공 후 연속 엘보의 거리·상대 회전각·유동 구간을 독립 검증 항목으로 등록 | https://doi.org/10.1080/23744731.2016.1268904 ; https://digital.library.unt.edu/ark:/67531/metadc715556/ |
| 티 계수의 합류/분류, 속도 기준과 flow split을 별도 관리 | https://www.mathworks.com/help/hydro/ref/tjunctiontl.html ; https://doi.org/10.1299/jsmeb.39.489 |
| 점토 수축 및 흡탈착 원자료부터 보정/검증 분리, 알루미나·열 결합 승인 별도 유지 | https://doi.org/10.48436/36gn8-rxn02 ; https://doi.org/10.48436/zq53b-my375 ; https://media.suub.uni-bremen.de/entities/publication/1a49274b-4fe4-4b0c-a0f9-c3d82d87e667 |
| 진공은 ISO 펌프 성능, 기체부하, 전체 펌프다운이라는 세 시험으로 분리 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 |
| 정상 접촉 임피던스와 과도 온도 이력의 합격 증거 분리 | https://store.astm.org/d5470-17r24.html ; https://www.nist.gov/publications/comparing-transient-response-resistive-type-sensor-thin-film-thermocouple-during-post |
| PillarHall에서 실제 두께 자료와 계산 프로파일을 구분; 3D·반응열은 미검증 | https://zenodo.org/records/3974438 ; https://zenodo.org/records/6997243 ; https://doi.org/10.1039/D0CP03358H |
| 정량 합격 수치는 공정 판단 마진에서 사전 승인하고 guard band와 유보 상태 도입 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| 솔버/벤더 검증, FMI 복원, 물리 실험 및 실제 의사결정 승인을 구분하고 각 버전의 증거 계승 범위를 선언 | https://build.openmodelica.org/Documentation/Buildings.Fluid.HeatExchangers.Validation.html ; https://fmi-standard.org/docs/main/ ; https://blogs.sw.siemens.com/simcenter/simulation-model-automated-validation/ |
