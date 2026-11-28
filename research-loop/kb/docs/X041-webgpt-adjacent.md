---
id: X041-webgpt-adjacent
question_id: X041
domain: semiconductor-processes
source: webgpt-adjacent
title: 세정 후 자연산화와 공정 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #18 — 공정 사이 대기가 표면 상태를 변화시키므로 세정 완료 여부만으로 후속 공정 적합성을 판단할 수 없다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X041 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X041 연구보고서 — 세정 후 표면의 시간 의존 상태: 이웃 분야에서 가져올 수 있는 모델·검증·의사결정 (2021–2026)

조사일: 2026-11-28. 범위: 세정 종료 후 다음 공정까지의 실리콘 표면 상태를 보존하는 제조 시뮬레이터. 시각: 다른 산업의 표면 패시베이션, 고분자 표면 개질, 배터리 저장 열화, 의약품 안정성, 공정 간 제한시간에 관한 운영연구, 제어와 통계·기계학습의 전이 검증. Deep Research 미사용.

## 0. 이번 시각의 결론

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X041/webgpt.md 는 세정 후 Si 자연산화막과 H 종단의 측정 정의, Miura의 두 단계 초기 산화 ODE, 환경별 로그 모델, 공개 그림의 근사 판독 및 건조 분위기 끝점 검사를 이미 제시했다. 그 결론과 수치를 반복하는 대신 다음의 네 층을 보강한다.

1. **물리 상태와 환경 상태의 분리.** FOUP의 수분·산소는 웨이퍼와 별개의 동적 경계조건이다. '질소 보관'이라는 분류만으로 순간적으로 무산소·무수분 상태를 가정하지 않는다. 2022년 FOUP 퍼지 계측과 2026년 개방 FOUP의 더미 웨이퍼 센서 검증이 이를 구체화한다. https://doi.org/10.1109/TSM.2021.3128588 ; https://doi.org/10.1109/TSM.2025.3622489
2. **두께만으로는 숨은 화학 상태와 반응계수를 식별할 수 없다.** 고분자에서 표면 화학과 젖음성의 시간 변화가 서로 다르고, Al에서는 수산화물층과 산화물층이 다르게 진화한다. 2023년 Si 연구에서도 도핑과 산화막 화학·두께·젖음성이 단순한 일대일 관계가 아니다. 이 결과에서 가져올 것은 상태 분리와 다중 관측이지 타 재료의 속도상수가 아니다. https://doi.org/10.1126/sciadv.adh5565 ; https://doi.org/10.1038/s41598-024-72573-y ; https://doi.org/10.1021/acs.langmuir.3c01652
3. **단일 환경에서 적합한 성장 법칙의 다른 환경 전이는 가설이다.** 배터리 저장 열화의 장기 공개 데이터와 의약품 안정성 연구가 보여주는 검증 체계를 채택한다. 특히 한 조건에서 온도 활성화에너지와 수분 반응차수를 동시에 추정하는 것은 불가능하다(아래 식별성 증명). https://doi.org/10.1016/j.joule.2024.11.013 ; https://doi.org/10.3390/pharmaceutics16111400 ; https://doi.org/10.1016/j.coisb.2021.03.005
4. **고정 큐타임은 생산운영의 기준선이고, 실제 상태 초과 확률은 별도의 새로운 정책 후보다.** 공정 간 이동시간의 불확실성을 반영한 생산제어가 2024년 실제 팹 데이터에서 연구되었다. 시뮬레이터는 이와 유사한 미래 대기 예측을 물리 모델과 연결하되, 실측 검증 전에는 기존 제한시간을 완화하지 않는다. https://doi.org/10.1007/s10845-024-02472-6

판정: 상태 인계·환경 이력·식별성 및 홀드아웃 계약은 **구조 채택 권고**. 경로 의존성 검증과 상태 기반 디스패치는 **실험 후보**. 새로 발견한 타 산업 데이터는 알고리즘 시험과 실험 설계에 사용하고 Si 모델의 물리 인증에 사용하지 않는다. 독립 계측한 Si 환경별 속도계수, 최신 원시 두께-시간 측정 CSV, 보편적인 산화막 허용량과 공정별 품질 함수: **not found**.

## 1. 조사 범위 및 근거 수준

### 1.1 가정과 원문 확인

가정: 단결정 Si의 노출 표면을 우선 대상으로 하며, HF-last 표면과 산화성 세정 뒤 화학산화막 표면을 구별한다. 제조 시뮬레이터에서 물리 시간은 초(s)로 저장한다고 제안한다. 아래 시간 예시는 모델 계산용이지 공장 규격이 아니다. 앞면·뒷면·노출 재료의 상태를 독립적으로 관리할 수 있지만, 이번 조사에서 실제 제품 코드나 실험 장비를 변경하지 않았다. 후공정의 금속 패드나 폴리머 표면에는 별도 상태·계수·관측식이 필요하다.

기존 보고서를 GitHub 플러그인으로 master의 지정 경로에서 읽었다(읽은 blob SHA d90aa19ca7d3c83a8c06956b4a155999e1c4ba51). 기존 조사와 겹치는 시드는 기준점으로만 재확인했다.

| 시드 | 저자·연도·출판처 | 이번 확인 및 용도 |
|---|---|---|
| S1 | Yasaka et al., 1992, IEICE Transactions on Electronics E75-C, 764–769 | 공식 초록 재열람. 결정면과 도핑에 따른 수중 산화 차이 보고. 전문 및 원시 측정값 not found. https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng |
| S2 | Henrion, Rebien, Angermann, Röseler, 2002, Applied Surface Science 202, 199–205 | 출판사 직접 열기 403. 검색 색인에서 출판사 초록·방법·결론 발췌 확인. 준비에 따른 거칠기/표면 상태 밀도 의존성을 교차 확인; 전문 not found. https://www.sciencedirect.com/science/article/pii/S0169433202009236 ; https://doi.org/10.1016/S0169-4332(02)00923-6 |
| S3 | Miura, Niwano, Shoji, Miyamoto, 1996, Journal of Applied Physics 79, 4373–4380 | 대학 PDF 원문 텍스트, Fig. 2, 7, 9, 10 설명 및 수식 재열람. 스크린샷 요청 cache miss. 실제 그래프 점의 새로운 정밀 판독은 수행하지 않음. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://doi.org/10.1063/1.362670 |

### 1.2 이번 편의 추가 근거 지도

검색은 native silicon oxide doping, room-temperature water-induced passivation, plasma hydrophobic recovery, battery calendar aging public dataset, accelerated stability humidity, FOUP humidity purge, semiconductor queue-time control, structural identifiability, distribution shift, adaptive conformal inference 등의 영문 조합으로 수행했다. 최신의 의미는 2021–2026년 출판 논문·공개 규제 문서로 제한한다. 아래는 이번 편의 중심 자료이며 기존 일반 조사에 등장한 옛 산화 문헌을 대체하지 않는다.

| ID | 분야 / 저자·연도·출판처 | 확인한 자료와 URL |
|---|---|---|
| A1 | Della Ciana, Kovtun, Summonte, Candini, Cavalcoli, Gentili, Nipoti, Albonetti, 2023, Langmuir 39, 12430–12451 | 저자 최종 수락본 및 출판사 초록·보충자료 안내. https://doi.org/10.1021/acs.langmuir.3c01652 ; https://cris.unibo.it/retrieve/handle/11585/951609/2c889e0e-7a6e-4930-ac93-5e798011ae1e/Della_Ciana_Native_Oxide_Revised-2-26.pdf |
| A2 | Chen et al., 2023, Science Advances 9(44), eadh5565 | Al 수증기 패시베이션, 시간별 TEM, AP-XPS. PMC 검색 색인 원문·그림 설명 확인(직접 페이지 CAPTCHA). https://doi.org/10.1126/sciadv.adh5565 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10619940/ ; https://pubmed.ncbi.nlm.nih.gov/37910618/ |
| A3 | Aromaa, Kekkonen, Mousapour, Jokilaakso, Lundström, 2021, Corrosion and Materials Degradation 2, 625–640 | Cu 저온 산화, 출판사 초록 확인(직접 열기 429). https://doi.org/10.3390/cmd2040033 |
| A4 | Vámos, Füredi, Hórvölgyi, Krafcsik, Kiss, Bárány, Marosfői, 2024, Scientific Reports 14, 23715 | 원문 및 Table 2–4, Fig. 2–3, 보충자료·데이터 정책. https://www.nature.com/articles/s41598-024-72573-y ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11467171/ |
| A5 | Lam et al., 2025, Joule 9(1), 101796 (2024-12 온라인) | 장기 저장 열화, 출판사 DOI 경유 검색 색인 본문·방법·데이터 안내. https://doi.org/10.1016/j.joule.2024.11.013 ; https://osf.io/ju325/ |
| A6 | Stroebl, Petersohn, Schricker, Schaeufl, Bohlen, Palm, 2024, Scientific Data 11, 1020 | 데이터 설명 논문 전문, 데이터·메타데이터·코드 안내. https://www.nature.com/articles/s41597-024-03859-z ; https://doi.org/10.6084/m9.figshare.25975315 ; https://github.com/fst2112/Multi-Stage-Lithium-Ion-Battery-Aging-Dataset-Analysis |
| A7 | PyBaMM 공식 기술 문서, 2021년판 및 2026년 개발판 | SEI 열화 메커니즘의 선택형 하위 모델. https://docs.pybamm.org/en/v21.11/source/models/base_models/base_battery_model.html ; https://docs.pybamm.org/en/latest/source/api/models/base_models/base_battery_model.html ; https://github.com/pybamm-team/PyBaMM |
| A8 | Modhave, Vrielynck, Roeleveld, 2024, Pharmaceutics 16(11), 1400 | 온습도 가속 안정성 연구, 식(1), 포장 및 실시간 비교. 출판사 및 PMC 검색 색인 원문. https://doi.org/10.3390/pharmaceutics16111400 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11597223/ |
| A9 | Chau et al., 2023, AAPS PharmSciTech 24, 250 | 베이지안 가속 안정성 모델. 공식 초록. https://doi.org/10.1208/s12249-023-02695-5 ; https://pubmed.ncbi.nlm.nih.gov/38036798/ |
| A10 | ICH Q1, 2025-04-11 Step 2 초안, Annex 2 | 원문과 표지 화면 확인, A2-2.4/2.5. FDA·EMA 상태 확인. 최종 규정이 아님. https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q1-stability-testing-drug-substances-and-drug-products ; https://www.ema.europa.eu/en/scientific-guidelines/ich-q1-guideline-stability-testing-drug-substances-drug-products |
| A11 | Lin, Zargar, Chen, Huang, Hu, Leggett, 2022, IEEE Transactions on Semiconductor Manufacturing 35(1), 110–117 | FOUP 퍼지의 RH/O2/유동 실측, 대학 공식 초록 및 서지. https://doi.org/10.1109/TSM.2021.3128588 ; https://ntut.elsevierpure.com/en/publications/a-comparative-study-on-velocity-fields-humidity-and-oxygen-concen/ |
| A12 | Xavier Andrade, Ali Zargar, Shih, Leggett, Hu, 2026, IEEE Transactions on Semiconductor Manufacturing 39(1), 46–52 | 개방 FOUP의 습도 센서 검증, 대학 공식 초록 및 서지. https://doi.org/10.1109/TSM.2025.3622489 ; https://ntut.elsevierpure.com/en/publications/three-dimensional-flow-analysis-and-humidity-level-evaluation-for/ |
| A13 | Han, Lee, 2023, Engineering Optimization 55(10), 1742–1759 (2022 온라인) | 대기시간 제한과 공정 생략이 있는 flow shop, 출판사 색인 초록·서론. https://doi.org/10.1080/0305215X.2022.2124406 |
| A14 | May, Oberst, Lanza, 2024, Journal of Intelligent Manufacturing 35, 4259–4276 | 실제 팹 데이터 기반 시간제약 제어, 공개 전문 및 식(1)–(7). https://doi.org/10.1007/s10845-024-02472-6 |
| A15 | Wieland, Hauber, Rosenblatt, Tönsing, Timmer, 2021, Current Opinion in Systems Biology 25, 60–69 | 구조적·실용적 식별성, 저자 공개본 검색 색인 식(7) 및 초록. https://doi.org/10.1016/j.coisb.2021.03.005 ; https://arxiv.org/abs/2102.05100 ; https://jeti.uni-freiburg.de/papers/1-s2.0-S245231002100007X-main.pdf |
| A16 | Koh et al., 2021, ICML, PMLR 139, 5637–5664 | 환경 분리형 OOD 평가 벤치마크 WILDS, 공식 학회 초록·코드 안내. https://proceedings.mlr.press/v139/koh21a.html ; https://wilds.stanford.edu/ |
| A17 | Gibbs, Candès, 2021, NeurIPS 34; 2024, JMLR 25(162), 1–36 | 분포 변화하의 온라인 예측구간 갱신과 적응적 보정. 공식 학회·학술지 초록. https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html |

근거 표시 원칙: **확립/실측**은 해당 실험 조건의 직접 관측 또는 수학적 항등식, **실무/관행**은 특정 산업의 실제 도입 또는 연구에서의 운용법, **논쟁/미확립**은 기구 해석·보편화·외삽의 불확실성, **제안**은 이번 보고서가 X041에 적용하도록 구성한 방법이다. 논문 내 피팅 계수와 독립 계측 계수를 혼동하지 않는다. DOI에 접근 제한이 있으면 위의 접근 수준을 넘어서 전문을 읽었다고 주장하지 않는다.

## 2. 가까운 물리 이웃: 표면의 보호층은 상태이며 시간은 경계조건의 이력이다

### 2.1 2023년 Al 패시베이션 — 한 두께로 뭉개지 않는 두 종류 층

Chen et al. (2023)은 깨끗한 Al 단결정 표면을 수증기에 노출시키고 환경 TEM으로 성장 과정을 관찰했으며 AP-XPS로 화학 상태를 교차 확인했다. Al(111)의 실험은 298 K, 수증기 분압 약 3.5×10^-5 torr, Al(100)은 같은 온도에서 약 8.5×10^-5 torr이다. Al(111)에서 약 60초 이후 관찰 영역을 덮는 Al(OH)3 상층은 약 5 Å(0.5 nm)로 유지되는 반면 내부 Al2O3가 제한 두께까지 성장했다(Fig. 1I, 2I). 이 값은 Al 표면의 특수한 실험 조건에서 얻은 값이다. https://doi.org/10.1126/sciadv.adh5565 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10619940/

- **실측:** 층별 두께-시간의 구별, 국소 구조와 화학 상태의 별도 관측. 그림에 영상 내 여러 측정의 표준편차가 제시된다.
- **전이:** Si 표면도 x_ox와 H/OH 관련 상태를 별도 관측하고, 층/표면 반응 및 성장 모드를 분리하는 설계가 합리적이다.
- **전이 불가:** Al의 0.5 nm를 Si의 포화값으로 쓰거나 위 수증기 분압을 일반 클린룸의 RH로 간주할 수 없다. Al(111)/(100) 실험은 수증기 분압도 다르므로 두 곡선의 차이를 결정면 효과만으로 귀속하지 않는다.
- **미확립:** Si에서 동일한 물질 이동 방향, 수산화물의 두께, 반응 활성화에너지가 성립하는지는 not found. Al 원시 두께별 측정 CSV 및 저자 성장 적합 코드 not found. 공개 본문의 Fig. 1I/2I와 보충 영상은 참고할 수 있으나 이번에 원시 영상 수치 추출은 하지 않았다.

근거: 위 A2와 S3의 초기 H 종단 및 산화막 형성. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf

### 2.2 2021년 Cu 산화 — 관측량의 의미와 유효범위가 다르다

Aromaa et al.은 공기 60–100°C의 Cu 산화를 TGA(질량변화)와 QCM(박막 질량변화) 등으로 연구했다. QCM으로 추정한 막은 60–80°C에서 10일에 40 nm 미만, 90–100°C에서 하루에 약 40 nm, 일주일에 100 nm 초과였다. 벌크 시편의 TGA는 박리 때문에 질량이 감소하는 구간도 나타났다. 저자 초록에 근거하며 서로 다른 시편·계측의 결과다. https://doi.org/10.3390/cmd2040033

**전이:** 비가역 성장 단조성은 실제로 그 반응 모드에 한해서만 불변식으로 사용한다. 용해·박리·재세정이 있다면 별도 전이 및 물질수지로 표현한다. TGA 질량이나 QCM 질량을 높이로 바꾸려면 밀도, 화학양론, 면적 가정이 필요하다. 이는 다음과 같은 차원식으로 표현할 수 있다(보고서 유도).

$$x_{eq}=\frac{\Delta m_{oxide}}{\rho_{oxide} A}$$

x_eq[m], Δm_oxide[kg], ρ_oxide[kg/m³], A[m²]. 산소 흡수 질량만 측정한 경우에는 산소 질량분율과 기판 산화 기여를 별도 반영해야 한다. 박리나 복합 산화물이 있는 경우 위 식은 균일막의 물리 두께가 아니다. **전이 불가:** Cu의 수십 nm 성장률·고온 실험을 Si 실온 native oxide의 성장률에 사용하지 않는다. 이 사례는 후공정 금속 패드와도 관련될 수 있지만 실제 패드 재료/도금/플럭스 조건의 동일성 증거는 not found.

### 2.3 2024년 고분자 플라즈마 개질 — 겉보기 젖음성만으로 표면 화학을 추론할 수 없다

Vámos et al. (2024)은 표면 거칠기를 달리한 polypropylene(PP)을 플라즈마로 처리한 후 XPS 및 물방울 접촉각·퍼짐시간을 측정했다. SHPP_LP300의 초기 및 7일째 O/C 원자비(표에서는 백분율 수치)가 28.9에서 18.3으로 감소하지만 전진 접촉각은 0°로 유지됐다. 반면 smooth PP_LP300은 27.9에서 16.2, 접촉각 20°에서 52°였다(Table 3). 거칠기와 다공성 구조가 젖음성을 바꿀 수 있다. 별도 SHPP_MP600의 열 노출 시험에서는 70°C 및 150°C에서 각각 1시간 노출 후 접촉각 140±1°, 145±1°가 보고됐다. 이것은 이 고분자의 개질 효과 회복이지 Si 산화 kinetics가 아니다. https://www.nature.com/articles/s41598-024-72573-y ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11467171/

**전이:** 한 종류 관측치(접촉각, 또는 단일 광학 두께)로 화학적 표면 상태를 판정하지 말 것. 젖음·코팅·접착에 필요한 출력은 화학 상태와 기하를 함께 사용해야 한다. 상온 노출과 고온 공정 사이에 새 모델을 선택할 필요가 있는지 검증한다. **전이 불가:** PP의 O/C 감소를 H 종단의 소실과 동일한 반응으로 보는 것, 접촉각 0°를 청정의 보편 정의로 쓰는 것. Si의 산화막 두께-접착 품질 환산식은 not found.

아래 6절에서는 이 논문의 공개 표로 한 준비조건에서 적합한 간단한 모델을 다른 준비조건에 이전하는 수치 예를 제시한다. 실리콘 성능 검증과 분리한다.

### 2.4 Si 직접 연결: 2023년 도핑과 표면화학 연구

Della Ciana et al. (2023)은 약 10^13–10^19 cm^-3 도핑 농도의 Si 위 자연산화막을 SE, XPS, AFM, 접촉각, Kelvin probe 등으로 비교했다. 약 2.1×10^15 cm^-3 전후의 여러 표면특성 변화가 보고됐으며, 화학적으로 기존 막을 제거한 후 클린룸에서 재성장시켜도 도핑 의존성이 재현됐다. 저자본 §3.1의 재성장 조건은 21일, RH=(80±7)%, 평균 온도 약 16°C, ISO 7 클린룸이다. 이 21일은 시간별 성장곡선이 아니라 재성장 조건의 기록이다. https://doi.org/10.1021/acs.langmuir.3c01652 ; https://cris.unibo.it/retrieve/handle/11585/951609/2c889e0e-7a6e-4930-ac93-5e798011ae1e/Della_Ciana_Native_Oxide_Revised-2-26.pdf

- **실측:** 도핑 농도에 따라 막의 두께와 화학 상태 등이 달라짐. 저자본 §3.5–3.6에서는 SE 해석 모델과 XPS 두께의 차이도 논의한다.
- **미확립:** 임계 도핑값의 미시기구·결정면 및 제조법의 기여는 추가 실험 대상으로 명시됐다. 임계값을 모든 Si 제품의 분기 상수로 승격하지 않는다.
- **전이:** preparation_class, dopant_type, dopant_density_cm3, orientation, metrology_model_id는 라이브러리의 검증 범위 키다. 새로운 자료의 도핑별 막 두께·표면화학을 기존 모델의 장기/표면 준비 전이 검증 후보로 사용할 수 있지만 초기 x(t) 곡선 또는 RH/온도 속도계수의 독립 계측으로 사용할 수 없다.
- **측정 자료:** 공개 저자본 Fig. 10/12와 도핑별 표, 출판사 무료 Supporting Information의 두께-도핑 그래프 및 XPS 스펙트럼 안내. PDF 스크린샷 요청 cache miss였으므로 그림에서 점을 정밀 수치화하지 않았다. 도핑별 HF-last 초기 두께-시간 원시 CSV, RH 전환 실험, 활성화에너지, 작성 코드 not found.

출처: 위 A1의 본문과 보충자료 안내 https://pubs.acs.org/doi/full/10.1021/acs.langmuir.3c01652 .

## 3. 배터리 저장 열화 및 의약품 유효기간: 노출시계, 경로 의존성, 검증 수명주기

### 3.1 사용하지 않을 때도 열화되는 배터리

Lam et al. (2025)은 5개 제조사의 8개 셀 유형, 232개 상용 셀을 최장 13년 저장하면서 용량·저항 변화를 분석했다. 저장 조건은 24, 45, 60, 85°C와 SOC 50%, 100%였으며 각 저장 조건의 복제 측정이 있었다. 일부 경우 Arrhenius 또는 시간 거듭제곱 법칙이 관측 경향을 충분히 설명하지 못했다. https://doi.org/10.1016/j.joule.2024.11.013

해당 연구의 정규화 용량·저항 정의:

$$Q_{rel}(t)=100Q(t)/Q(0),\quad R_{rel}(t)=100R(t)/R(0).$$

Q는 동일한 진단조건에서의 용량(Ah), R은 해당 측정 절차의 저항(Ω), 상대값은 초기값을 분모로 한 %. Si에는 이 두 출력 자체를 가져오는 것이 아니라 초기값·측정절차·반복 단위·환경별 분리를 가져온다.

전형적인 경험식의 일반형(비교 후보):

$$D(t;u)=a(u)t^n,\quad a(T)=a_{ref}\exp[-E_a/R_g(1/T-1/T_{ref})].$$

D는 선택한 열화량(예: 용량 감소 분율), t는 h, n 무차원, a의 단위는 D/h^n, T 및 T_ref[K], E_a[J/mol], R_g[J/(mol·K)]. SOC 의존성을 추가할 수 있으나 동일 형태가 모든 셀에 맞는다는 뜻은 아니다. 위 논문의 장기 반증 사례가 근거다. https://doi.org/10.1016/j.joule.2024.11.013

PyBaMM은 2021년판부터 constant, reaction-limited, solvent-diffusion-limited, electron-migration-limited 등의 SEI 모델 선택지를 문서화했다. 2026년 개발 문서에는 tunnelling-limited 등 추가 선택지가 보인다. 이는 코드 수준의 선택형 하위 물리 사례이지 Si 성장계수를 제공하는 도구가 아니다. https://docs.pybamm.org/en/v21.11/source/models/base_models/base_battery_model.html ; https://docs.pybamm.org/en/latest/source/api/models/base_models/base_battery_model.html

**시뮬레이터 전이:** common engine에는 AgingModel 인터페이스를 만들고, wafer-Si-air, wafer-Si-UPW, polymer-activation, metal-oxide 등 개별 프로파일이 상태/법칙/계수를 제공하게 한다. 상태를 적분하는 공통 기능만 재사용한다. 제품별 저장조건을 모르면 전이 가능 범위를 추정하지 않고 unknown을 표시한다.

### 3.2 하나의 유효 노출시계가 성립하는 필요 조건

[제안 및 수학적 유도] 저장 열화 경험식을 이벤트로 이식할 때 단일 누적시계 u(t)가 충분하려면 최소한 고려하는 모델에 대해 환경 효과가 동일 스칼라 g로 분리되는 가정을 확인해야 한다.

$$\dot{\mathbf{s}}=g(\mathbf{e}(t))F(\mathbf{s}),\qquad u(t)=\int_{t_0}^{t}g(\mathbf{e}(\xi))d\xi.$$

s는 표면 상태벡터(x[nm], h[무차원] 등), e는 환경 벡터, g는 무차원 상대속도, u는 s 또는 h 단위의 등가 노출시간이다. 그러면 ds/du=F(s)이며 같은 초기 상태·u에 같은 최종 상태를 예측한다. 구간별 g가 일정하면 u'=u+gΔt. 서로 다른 반응의 환경 감도가 독립적이거나 모델 모드가 바뀌면 이러한 단일 g는 보장되지 않는다.

M1 두 단계 모델(기존 보고서의 Miura 모델)에서 k1(e)/k2(e)가 모든 환경에서 일정해야 두 속도를 동일 g로 나타낼 수 있다. 아래는 원 논문 Fig. 9–10의 적합 계수 비율을 다시 계산한 값이다.

| Si 준비·환경 | k1 [h^-1] | k2 [h^-1] | k1/k2 |
|---|---:|---:|---:|
| Si(100), RH 10% | 0.015 | 0.006 | 2.50 |
| Si(100), RH 20% | 0.022 | 0.008 | 2.75 |
| Si(100), RH 40% | 0.12 | 0.06 | 2.00 |
| Si(111), RH 10% | 0.025 | 0.004 | 6.25 |
| Si(111), RH 20% | 0.045 | 0.010 | 4.50 |
| Si(111), RH 40% | 0.5 | 0.007 | 약 71.43 |

출처: Miura et al. 1996, Fig. 9, Fig. 10. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf . k는 저자 피팅값이고 비율은 본 보고서의 계산이다. 측정 오차에 대한 공분산이 없어 일정비율 가설의 통계적 기각을 뜻하지는 않으나 일반적인 단일 노출시계 가정의 근거는 충분하지 않다. 특히 Si(111)의 수분에 따른 두 속도의 서로 다른 변화가 경고다.

### 3.3 노출 순서를 보존해야 하는지 실제 계산

두 환경 A(10% RH), B(40% RH)에서 각각 24시간을 보낸다고 가정한다. Si(100), 초기 h=1, q=0, x=0.6q nm, S3의 적합값을 이용한다. 실제 혼합 환경 실험은 아니다. 계산 목적은 순서에 따른 모델 구조상의 차이를 확인하는 것이다.

$$\dot h=-k_1h,\qquad \dot q=k_2(1-h-q),\qquad x=0.6q.$$

h: 초기 수소 신호 대비 남은 비율, q: 초기 산화막 영역 분율, k_i[h^-1], 시간[h]. 초기 상태에서 구간 A→B 및 B→A의 정확 적분을 비교했다.

| 노출 순서 | 최종 h | 최종 q | 최종 모델 x [nm] |
|---|---:|---:|---:|
| 10% RH 24h → 40% RH 24h | 0.039164 | 0.642143 | 0.385286 |
| 40% RH 24h → 10% RH 24h | 0.039164 | 0.632006 | 0.379203 |
| 차이 A→B − B→A | 0 | 0.010137 | 0.006082 |

계수 출처: https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf . 나머지는 이 보고서의 계산. 이 특정 예제의 차이는 작으며 검출 가능하거나 생산상 유의하다고 단정할 수 없다. 중요한 것은 단일 누적시계로는 두 결과를 구별할 수 없다는 수학적 사실이다. 초기 h가 있는 상태에서 짧은 두 구간의 q 차이는 선도항으로 h(k1,A k2,B−k1,B k2,A)Δt_AΔt_B에 비례한다. 실제 Si에서 전환 경로가 얼마나 중요한지 정량화한 공개 검증 데이터는 not found. 다음 연구에서 순서 역전 실험을 실시한다.

### 3.4 의약품 안정성에서 가져올 가속 실험 및 포장 내 환경

Modhave et al. (2024)은 캡슐의 분해물 생성률을 온도·습도가 다른 개방 저장 조건에서 5주 동안 시험하여 수분 보정 Arrhenius 식을 적합하고 포장 조건의 안정성을 예측한 뒤 12개월 실시간 자료와 확인했다. https://doi.org/10.3390/pharmaceutics16111400 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11597223/

논문 식(1):

$$\ln k=\ln A-\frac{E_a}{R_g T}+B\,RH_{pct}.$$

여기서 k는 분해물 생성률(%/day), A는 k와 동일 단위의 전지수 계수, E_a는 활성화에너지(논문 단위 cal/mol이면 R_g도 cal/(mol·K)), T[K], RH_pct[%], B는 %RH의 역수. 엄밀히 차원 없는 로그를 취하려면 동일한 기준단위 k_ref로 나누어 ln(k/k_ref)로 쓴다.

[제안] Si의 서로 다른 반응 i에 대해 우선 검토할 참조점 형태:

$$k_i(T,p_w,p_o)=k_{i,ref}\exp\left[-\frac{E_i}{R_g}\left(\frac1T-\frac1{T_{ref}}\right)\right]g_{w,i}(p_w)g_{o,i}(p_o).$$

k_i[s^-1 또는 h^-1, 프로파일 내 통일], p_w,p_o[Pa]는 수증기·산소 분압, g는 무차원이고 기준점에서 1. 예를 들어 검증 대상으로만 g_w=(p_w/p_w,ref)^m_i를 둔다(m_i 무차원). 영농도가 가능한 경우 0^0 등 경계 처리를 별도 명시하고, 흡착포화나 별도 반응경로가 있다면 거듭제곱식을 바꾼다. 이는 의약품의 식을 문자 그대로 복제하지 않고 상대속도 함수 설계를 차용한 것이다. Si 공기 초기 산화에 대한 독립적인 E_i, m_i, g_o 및 보편적 습도계수: not found. RH 수치만 사용할 경우 온도에 따라 같은 RH에서도 수증기 분압이 달라지는 문제를 피할 수 없다.

Chau et al. (2023)은 온습도 속도·포장조건을 반영한 비선형 베이지안 안정성 모델을 제안했다. 희소 자료에서 사전정보 및 오차구조를 사용할 수 있지만, 다른 재료의 사전분포를 그대로 적용할 근거는 없다. https://doi.org/10.1208/s12249-023-02695-5 ; https://pubmed.ncbi.nlm.nih.gov/38036798/

**최근 규제 동향(타 분야):** 2025-04-11 ICH Q1 Step 2 초안 Annex 2는 의도한 목적에 맞춘 검증, 장기 확인자료의 계속 수집, 외삽과 유사 물질로부터의 전이에 따른 위험 관리를 제안한다. FDA는 2025년 6월 문서를 실행용 최종 지침이 아닌 초안으로 분류하고, EMA 페이지도 Step 2b 초안 및 의견수렴 종료로 표시한다. 반도체 법적 요구사항이 아니며, 안정성 모델의 버전·유효범위·계속 검증 방식만 차용한다. https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q1-stability-testing-drug-substances-and-drug-products ; https://www.ema.europa.eu/en/scientific-guidelines/ich-q1-guideline-stability-testing-drug-substances-drug-products

## 4. 제어/이송 환경: 실제 분위기를 별도 상태로 모델링

### 4.1 최근 FOUP 연구의 메시지

Lin et al. (2022)은 FOUP 퍼지에 대해 유동 가시화, PIV, RH, 산소 농도를 시험했다. 비교 유량은 130, 200, 300 L/min이며 해당 장치에서 200 L/min이 퍼지 효율과 유동 안정성을 고려한 적절한 조건이라고 보고했다. 이 값은 본 시뮬레이터의 보편적 최적 유량이 아니다. https://doi.org/10.1109/TSM.2021.3128588 ; https://ntut.elsevierpure.com/en/publications/a-comparative-study-on-velocity-fields-humidity-and-oxygen-concen/

Xavier Andrade et al. (2026)은 FOUP 문이 열린 상태의 diffuser purge 및 diffuser+laminar air curtain을 CFD(LES)와 더미 웨이퍼 내 습도센서로 비교했다. 결합 방식이 저습 유지에 효과적이라고 보고했다. 공식 대학 초록까지 확인했으며 위치별 시간곡선의 원시 자료 및 전체 계수는 not found. https://doi.org/10.1109/TSM.2025.3622489 ; https://ntut.elsevierpure.com/en/publications/three-dimensional-flow-analysis-and-humidity-level-evaluation-for/

**전이:** 이송/보관 객체가 시간별 실제 국소 환경을 제공한다. 문 개폐, 퍼지 ON/OFF, FOUP 로드율 또는 슬롯 위치, 클린룸 배경과의 교환이 다르면 별도 경계조건 프로파일이 필요할 수 있다. 전체 공간의 RH 평균을 모든 웨이퍼의 실제 노출로 간주하지 않는다. FOUP 연구는 분위기 제어의 근거이며 Si 막 성장률의 직접 검증은 아니다.

### 4.2 최소 환경 질량수지(제안, 완전혼합 근사)

하나의 기상 구획이 이상적으로 혼합되고 부피가 일정하며 체적 유량을 동일 온도·압력 기준으로 환산했다는 가정 아래, 종 j(수증기, 산소)에 대한 농도 수지:

$$V\dot c_j=Q_p(c_{j,in}-c_j)+Q_\ell(c_{j,room}-c_j)+S_j.$$

c_j[mol/m³], V[m³], Q_p[퍼지 m³/s], Q_l[외부 공기와의 유효 교환 m³/s], S_j[mol/s, 벽 탈착 또는 흡착의 순 공급, 부호 포함]. Q_p+Q_l>0이고 구간 내 상수인 경우

$$c_{j,*}=(Q_pc_{j,in}+Q_\ell c_{j,room}+S_j)/(Q_p+Q_\ell),$$
$$c_j'=c_{j,*}+(c_j-c_{j,*})e^{-(Q_p+Q_\ell)\Delta t/V}.$$

분압 p_j=R_gTc_j[Pa]는 이상기체 근사, RH_pct=100 p_w/p_sat(T), p_sat(T)[Pa]. 이 식은 제시한 제어체적의 몰수지 및 해석해이며 Lin 또는 Andrade의 논문에 나온 실측 식을 복제한 것이 아니다. 모델의 필요성 근거는 A11, A12; 교정은 실측 RH/O2 응답을 써야 한다. https://doi.org/10.1109/TSM.2021.3128588 ; https://doi.org/10.1109/TSM.2025.3622489

Q_l=0, S=0, 일정 입구농도인 경우에 한해 시간상수 τ=V/Q_p[s]; 농도차가 exp(-1)로 감소하는 시간이다. V, Q를 명세 및 유량계로 독립 확인하고, 센서 시간상수·누설·벽 흡착을 별도 실험에서 식별한다. Q=0이면 현재 상태 유지 또는 S/V로 증가·감소하는 별도 경우를 사용한다. 비음수 조건, 압력·유량 기준 및 실제 결로 모드를 검사한다. 다구획이 필요할 경우 구획 사이 몰수지로 확장한다. 실제 FOUP 장치별 V, 유효 교환량, 지연, 흡착률의 독립 데이터: not found.

### 4.3 물리 엔진 및 디스패치 사이의 상태 계약

| 구분 | 최소 입력·상태 | 단위/관측 출처 | 시각 계약 |
|---|---|---|---|
| 재료·표면 | wafer_id, surface_id, material, orientation, dopant type/density, prep_id | ID, cm^-3, 공정 명세 | 이미 알려진 준비 조건 |
| 물리 상태 | x_ox, h, q(두 단계 모델), 필요시 별도의 흡착/오염 상태 | nm, 무차원; SE/XPS/FTIR 등의 관측과 구분 | 초기 실제 상태 및 last_updated_at |
| 환경 상태 | container_id/slot, T, c_H2O, c_O2, ambient mode, purge Q, door status | K, mol/m³, m³/s; 보관공간 센서 | 발생한 구간의 실제 노출 |
| 사건 기록 | HF_end, rinse_end, dry_end, storage_enter, door_open/close, purge_changed, transfer, dispatch, actual_next_start | s, 단조 물리 시각 | dispatch 이후 actual_next_start는 아직 모름 |
| 예측 상태 | predicted_start distribution, x_pred, h_pred, risk_upper, support_flag | s, nm, 무차원 | 실제 상태를 변경하지 않는 별도 분기 |
| 검증 정보 | parameter_set_id, evidence_id, training envelope, measurement method, covariance, model version | ID, 범위, 공분산 | 저장/복원 가능한 버전 정보 |

이 표는 기존 보고서의 기본 상태 인계를 확장하여 경계조건 소유자와 예측/실제 시간을 구별하는 제안이다. 근거: https://doi.org/10.1109/TSM.2025.3622489 ; https://doi.org/10.1021/acs.langmuir.3c01652 ; https://doi.org/10.1007/s10845-024-02472-6 .

실행 계약: 물리 시계에서 경계조건 전환마다 이전 구간을 완료하고 다음 구간을 시작한다. 공통 물리 엔진은 복원 시 h, q, x와 환경 농도, 모델 버전, 시간 및 이벤트 순서를 함께 복원한다. 명시되지 않은 환경값을 0으로 초기화하지 않는다. 알려지지 않은 입력은 unknown 또는 검증된 범위 내 시나리오 집합으로 표시한다. 실측 또는 보정된 표면 상태의 reset은 실제 재세정/새 반응을 수행한 때에만 허용한다.

## 5. 통계·시스템 식별: 무엇을 측정하지 않으면 계수를 알 수 없는가

### 5.1 초기 성장, 로그, 포화 모델의 경쟁

[제안] 기존 M1 모델과 다음의 저비용 모델을 경쟁시킨다. 식은 본 보고서의 수학적 모델화이며 특정 이웃 분야에서 얻은 상수를 이식한 것이 아니다. 기존 Si 근거: https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://doi.org/10.1063/1.1613792 ; 장기 단일 법칙의 위험에 대한 이웃 사례 https://doi.org/10.1016/j.joule.2024.11.013 .

| 후보 | 식 및 해석 | 제한 |
|---|---|---|
| B0 영구 청정 | x'=x0, h'=h0 | 음성 대조군. Si에서 이미 시간 변화 관측되어 일반 모델로 기각 |
| B1 자기 제한 1차 | dx/dt=k_s(e)(x_inf−x), x'=x_inf−(x_inf−x)exp(−k_sΔt) | k_s[h^-1], x_inf[nm]. 포화값·초기값 고정된 모드에서만; x>x_inf인 경우 제거를 자동 생성하지 말 것 |
| B2 로그 성장 | dx/dt=v(e)exp(−(x−x_ref)/ell), x'=x_ref+ell ln(exp((x−x_ref)/ell)+vΔt/ell) | v[nm/h], ell>0[nm], x_ref[nm]. 일정한 v,ell,x_ref의 구간 해; 무한시간 진정한 포화가 아님 |
| B3 두 상태 순차 반응(M1) | hdot=−k1 h; qdot=k2(1−h−q); x=x_b+(x_s−x_b)q | h,q 무차원; k_i[h^-1]; x_b,x_s[nm]. 초기 공기 모드 및 독립 종단 계측 요구 |

시간[h], 두께[nm]의 선택은 비교 계산에서 사용하며 엔진은 s에서 명시적으로 환산한다. B2의 초기 x=x_ref, 일정 v의 경우 x−x_ref=ell ln(1+v t/ell)로 로그 성장을 얻는다. B1은 포화에 접근하지만 B2는 계속 완만하게 증가한다. 장기 데이터 없이는 둘을 구별하기 어려울 수 있으므로 초기 학습 오차만으로 채택하지 않는다.

### 5.2 두께만 관측할 때의 구조적 비식별성: 원 모델에서 직접 증명

Wieland et al. (2021)은 부분 관측 ODE에서 구조적 식별성과 실제 유한·잡음 자료의 실용적 식별성을 구분한다. 프로파일 우도는 비선형 모형의 비대칭·열린 구간을 탐지하는 방법으로 제시됐다. https://doi.org/10.1016/j.coisb.2021.03.005 ; https://arxiv.org/abs/2102.05100

기존 Miura M1의 초기 h=1,q=0, 일정 환경 k1≠k2 해는 다음과 같다(S3 식(3)–(4)의 적분 결과).

$$h(t)=e^{-k_1t},\quad q(t)=1-\frac{k_2e^{-k_1t}-k_1e^{-k_2t}}{k_2-k_1}.$$

q는 k1과 k2를 바꾸어도 동일하다. 따라서 x=x_b+(x_s−x_b)q만 관측하는 경우 두 속도가 서로 다르면 어떤 속도가 H 소실이고 어떤 속도가 막 형성인지를 두께만으로 식별할 수 없다. 이 결론은 데이터가 무한히 정밀해도 성립하는 수학적 대칭성이다. h(t)는 속도를 교환하면 달라진다. 또한 t가 짧을 때

$$q(t)=\tfrac12 k_1k_2t^2+O(t^3)$$

이므로 초기 두께만으로는 두 속도의 곱만 잘 식별될 수 있다. 독립 FTIR의 h(t)와 막 두께 동시 계측이 필요한 이유다. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf

**제안:** k1의 독립 정보는 동일 표면 준비·환경에서 h의 시간 감소로 얻고, k2는 h와 x(t), x_b 및 초기 모드의 x_s를 이용해 추정한다. x_b와 x_s도 독립 계측하거나 명시적으로 추정 불확실성을 포함한다. 두께 적합만으로 k1,k2를 둘 다 측정된 물리계수라고 저장하지 않는다.

### 5.3 한 환경에서는 수분 반응차수·활성화에너지 식별 불가

3.4절의 상대속도 함수에서 한 참조 환경 e_ref만 사용하면 (1/T−1/T_ref)=0, ln(p_w/p_w,ref)=0이 된다. 이 데이터의 민감도 행렬에서 E_i와 m_i에 대한 열은 모두 0이다. e_ref에서 k_ref를 정확하게 구해도 다른 조건에서의 E_i와 m_i는 추정할 수 없다. 이 수학적 결과는 A8의 다중 온습도 시험 및 A15의 식별성 관점에 부합한다. https://doi.org/10.3390/pharmaceutics16111400 ; https://doi.org/10.1016/j.coisb.2021.03.005

따라서 '한 환경 적합 → 다른 환경 예측'에는 다음 중 하나가 전제되어야 한다: 독립 계측한 환경 반응식, 별도 연구의 호환되는 계수, 또는 사전 선언한 검증 가능한 가설. 세 번째의 결과는 물리 인증이 아니라 가설 시험이다. 특히 서로 다른 온도·수증기·산소가 동시에 바뀐 두 점만으로 각 효과를 분리하지 않는다.

### 5.4 계수 식별·불확실성 및 실험 선정

[제안] 관측 모델 y_ij=H_j(s(t_i),e_i,φ_j)+ε_ij. H_j는 관측 장비별 함수, φ_j는 장비 보정 파라미터. x 관측의 단위 nm, h 관측은 기준 신호 대비 비율. 독립 정규 오차라는 가정 아래 목적함수:

$$\chi^2(\theta)=\sum_{i,j}[(y_{ij}-\hat y_{ij}(\theta))/\sigma_{ij}]^2,$$
$$PL_\ell(v)=\min_{\theta:\theta_\ell=v}\chi^2(\theta),$$
$$CI_\ell=\{v:PL_\ell(v)-\chi^2(\hat\theta)\le\chi^2_{1,1-\alpha}\}.$$

σ_ij는 각 관측의 표준불확실도(해당 관측과 같은 단위), χ²와 프로파일은 무차원. 마지막 신뢰구간 근사는 통상적인 우도비 정규성 조건 및 χ² 자유도 1을 전제로 한다. 조건 불충족 또는 경계·표본 부족에서는 부트스트랩·시뮬레이션 등으로 별도 검증한다. 프로파일 방법의 출처: Wieland et al., 2021, https://doi.org/10.1016/j.coisb.2021.03.005 ; https://jeti.uni-freiburg.de/papers/1-s2.0-S245231002100007X-main.pdf .

국소 실험선정 기준(제안):

$$J_{i\ell}=\partial \hat y_i/\partial\theta_\ell,\quad F=J^TWJ,\quad W=\mathrm{diag}(1/\sigma_i^2).$$

F는 파라미터 민감도에 따른 정보 근사, 혼합 단위가 있으므로 log parameter 등 적절히 스케일링한다. D-optimal 설계는 후보 중 log det(F)가 큰 실험을 찾는 예시다. F가 특이하면 해당 설계의 국소 식별성이 부족하다. 비선형 모델에서는 이 국소 근사를 충분조건으로 여기지 않고 PL과 홀드아웃으로 확인한다. 실험 설계의 최근 사례: Stroebl et al. 2024의 factorial/LHS 후 parameter-individual optimal design, https://www.nature.com/articles/s41597-024-03859-z ; Palm, Stroebl, Palm, 2022, IEEE Access 10, 112515–112528(해당 데이터 논문의 참고문헌), https://doi.org/10.1109/ACCESS.2022.3216364 .

계수 라이브러리에 provenance를 둔다: measured_independently / fitted_to_training / literature_prior / assumption / not_identified. 독립 계측과 동일 데이터로 한 적합을 동일한 등급으로 만들지 않는다. 베이지안 모형을 쓰더라도 사전분포가 계수 불확실성을 작게 만드는 경우 이를 계측 성과라고 표현하지 않는다. 근거: https://doi.org/10.1208/s12249-023-02695-5 ; https://doi.org/10.1016/j.coisb.2021.03.005 .

## 6. 정량 전이 예제 — 무엇이 실측이고 무엇이 모델 비교인가

### 6.1 이웃 분야의 실제 공개 표로 전이 실패를 보이는 작은 예

출처: Vámos et al. (2024), Scientific Reports 14, 23715, Table 3, https://www.nature.com/articles/s41598-024-72573-y ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11467171/ . 두 조건은 같은 공기 저장의 smooth/roughened PP이며 **서로 다른 표면 준비**이지 RH나 온도 홀드아웃이 아니다. 논문 표의 O/C 원자비 백분율(100×O/C, atomic fraction의 비율)을 이용한다. 미처리 smooth PP 기준 2.0, roughened 기준 2.1. 처리 직후 각각 27.9, 28.9. 이 수치를 산화막 nm로 바꾸지 않는다.

[가설] 초기값 및 미처리 기준이 다르더라도 하나의 공통 회복 속도 k로 두 표면을 설명할 수 있다.

$$r(t)=r_b+(r_0-r_b)e^{-kt}.$$

r(t), r_b, r_0는 O/C 백분율 수치, t[day], k[day^-1]. r_b를 미처리 측정값으로 고정하는 것은 본 보고서의 가설이지 저자의 모델이 아니다. 실제 장기 평형값이라는 근거도 없다.

smooth의 1,2,3,7일을 비가중 최소제곱으로 적합(k≥0). 0일은 초기값으로 고정하며 평가 분모에서 제외. roughened의 초기값과 미처리 기준만 제공하고 k는 동결했다.

| day | smooth 관측 | smooth 적합 | roughened 관측 | roughened 예측 |
|---:|---:|---:|---:|---:|
| 0 | 27.9 | 27.900 | 28.9 | 28.900 |
| 1 | 23.8 | 25.200 | 25.5 | 26.107 |
| 2 | 21.4 | 22.782 | 22.6 | 23.604 |
| 3 | 18.9 | 20.616 | 20.7 | 21.363 |
| 7 | 16.2 | 13.986 | 18.3 | 14.502 |

실제 Python/SciPy 계산: k=0.110074 day^-1. 학습 RMSE 1.711625 percentage points, 홀드아웃 RMSE 2.014846 pp, 홀드아웃 최대 절대오차 3.797689 pp. 7일째 rough−smooth 관측 차이 +2.1 pp이나 예측 차이 +0.5165 pp. 방향은 맞더라도 크기 예측은 약하다. 비교용 허용치 RMSE≤2 pp 및 max≤3 pp를 **사후 예시**로 적용하면 홀드아웃에서 탈락한다. 이 허용치는 PP 공정 규격이 아니다. 정식 사전등록 검증이라 주장하지 않는다. 반복별 분산 및 원시 XPS 스펙트럼 수치 파일은 not found.

재현 코드(자체 작성, NumPy/SciPy):

~~~python
import numpy as np
from scipy.optimize import least_squares

t = np.array([0, 1, 2, 3, 7.])
smooth = np.array([27.9, 23.8, 21.4, 18.9, 16.2])
rough = np.array([28.9, 25.5, 22.6, 20.7, 18.3])

def f(k, baseline, initial, t):
    return baseline + (initial-baseline)*np.exp(-k*t)

k = least_squares(
    lambda p: f(p[0], 2., smooth[0], t[1:])-smooth[1:],
    [.1], bounds=(0, np.inf)
).x[0]
a = f(k, 2., smooth[0], t)
b = f(k, 2.1, rough[0], t)
rmse = lambda pred, y: np.sqrt(np.mean((pred[1:]-y[1:])**2))
print(k, a, b, rmse(a, smooth), rmse(b, rough))
print(np.max(np.abs(b[1:]-rough[1:])))
~~~

이 예제에서 이전 가능한 것은 홀드아웃 조건을 통째로 봉인하고 초기조건만 입력한 뒤 예측오차를 평가하는 방식이다. PP의 회복 상수, O/C 비율 및 허용치를 Si 산화에 사용하지 않는다.

### 6.2 Si 습도 전이의 추가 반증 후보 — 원 논문 적합 곡선끼리의 비교

기존 보고서는 Morita 공기 곡선으로 로그 모델을 적합한 다음 건조 조건의 끝점을 비교했다. 그 작업을 되풀이하지 않고 이번에는 단일 환경에서 다른 RH로 속도상수의 비례 전이가 얼마나 취약한지 정량화한다.

Miura Si(100), RH 10%의 저자 적합 k1=0.015, k2=0.006 h^-1를 참조한다. k_i(RH)=k_i(10%)×RH/10%라는 가설을 선언하고, 20%, 40% 조건의 저자 적합 k_i를 전혀 사용하지 않고 예측한다. x=0.6q nm, 초기 h=1,q=0. 참조 곡선은 홀드아웃 환경의 원 논문 적합 k_i로 해석해를 계산한 값이지 관측점이 아니다. 근거: Miura et al., 1996, Fig. 9. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf

| t[h] | RH20% 비례 예측 nm | RH20% 저자 곡선 nm | RH40% 비례 예측 nm | RH40% 저자 곡선 nm |
|---:|---:|---:|---:|---:|
| 10 | 0.0094 | 0.0048 | 0.0329 | 0.1221 |
| 24 | 0.0449 | 0.0241 | 0.1326 | 0.3494 |
| 48 | 0.1326 | 0.0771 | 0.3064 | 0.5345 |
| 72 | 0.2247 | 0.1403 | 0.4277 | 0.5841 |
| 168 | 0.4694 | 0.3626 | 0.5823 | 0.5999 |

위 표는 실제 계산했다. 40% RH에서 48 h 차이는 약 −0.2281 nm, 24 h 차이는 −0.2167 nm. 저자 모델의 40%와 20%에서 성장률 차이가 두 배의 공통 스케일만으로 설명된다는 가설은 설득력이 낮다. 0.10 nm 탐색 허용치를 가정하면 곡선 비교 수준에서 부적합하지만, 그림 원시 측정점에 대한 오차가 아니므로 **실제 물리 기각을 완료했다고 쓰지 않는다**. 습도 증가에 따른 큰 방향은 맞아도, 중간시간에서 필요한 두께의 크기를 놓칠 수 있음을 보여주는 사전 시험이다. 실제 논문 Fig. 9/10의 측정점을 원시 자료로 확보하여 별도 검증해야 한다. 원시 데이터와 이번 그림 스크린샷은 not found/cache miss.

~~~python
from math import exp

def q_const(a, b, t):
    if a == b:
        return 1-exp(-a*t)*(1+a*t)
    return 1-(b*exp(-a*t)-a*exp(-b*t))/(b-a)

for t in (10,24,48,72,168):
    print(t, *[0.6*q_const(a,b,t) for a,b in
               [(.03,.012),(.022,.008),(.06,.024),(.12,.06)]])

def advance(h,q,a,b,dt):
    ea,eb=exp(-a*dt),exp(-b*dt)
    phi=dt*ea if a==b else (ea-eb)/(b-a)
    return h*ea, 1-((1-q)*eb+b*h*phi)

A=(.015,.006,24.)
B=(.12,.06,24.)
print(advance(*advance(1.,0.,*A),*B))
print(advance(*advance(1.,0.,*B),*A))
~~~

이 코드는 위 표 및 3.3절 순서 비교를 재현하는 보고서 참조 코드다. 실제 제품 엔진으로 통합하지 않았다. 정식 구현은 거의 같은 두 속도에서 expm1을 이용하는 안정적인 수식을 쓰고, 기존 일반 보고서의 구현을 참조한다.

## 7. 운영연구 및 ML: 고정 시간 제한에서 상태 위험을 인식하는 디스패치로

### 7.1 대기시간 제한은 기준선이지 산화 법칙이 아니다

Han and Lee (2023), Engineering Optimization 55(10), 1742–1759는 연속 공정 간 대기시간 상한 및 일부 공정 생략이 있는 flow shop의 수리계획과 휴리스틱을 연구했다. 한국 반도체 생산 환경의 제한시간 사례도 서론에서 논의했다. https://doi.org/10.1080/0305215X.2022.2124406

스케줄러의 일반 표현(제안, 해당 문헌의 문제 구조를 차용):

$$0\le s_{i,j+1}-c_{ij}\le L_{ij},\quad c_{ij}=s_{ij}+p_{ij}.$$

s: 공정 시작[s], c: 완료[s], p: 처리시간[s], L: 제품·공정 조합의 허용 대기[s], i: lot/wafer, j: 해당 제품 경로에서 실제 연속 공정. transport, 린스/건조, 환경 변화 등은 실제 공정 경계에 맞게 포함한다. 이 제약은 공정별 승인 규칙을 나타낼 뿐 L을 산화 상수로 바꾸어 주지 않는다. 실제 제품별 L, x_limit, h_limit 및 재세정 가능 횟수: not found.

### 7.2 2024년 실제 팹 연구: 미래 전이시간의 불확실성으로 release gate

May, Oberst, Lanza (2024), Journal of Intelligent Manufacturing 35, 4259–4276은 실제 팹의 전이시간 데이터를 사용하여 resource/transition 기반 예측, 순환 신경망, MC dropout 기반 예측구간을 적용해 제한시간 위반 위험이 큰 lot의 출발을 보류하는 제어를 연구했다. 연구에서 선택한 신뢰수준은 90%와 95%이며, 높은 위반 탐지와 오경보 사이의 trade-off가 논의됐다. 이것이 Si 산화막의 합격률을 증명하거나 모든 팹에 동일 수준을 요구하는 것은 아니다. https://doi.org/10.1007/s10845-024-02472-6

TAKT의 물리 상태 제약으로 확장(제안): dispatch 시각 t_d에 알려진 이력 I_d를 조건으로 미래 actual_start의 분포 및 환경 시나리오를 계산한다. a는 허용 후보 조치(지금 보내기, 건조 보관, 재세정, 다음 공정 슬롯 확보 등)다.

$$P_{safe}(a)=P(x(t_{start};a)\le x_{lim},\,h(t_{start};a)\ge h_{lim}\mid I_d,a).$$

x_lim[nm], h_lim[무차원]은 후속 공정의 별도 품질 실험으로 정한 제품별 한계. 조건부 확률은 미래 일정·환경·모델 파라미터·초기상태 불확실성에 관한 것이다. K개 동일 가중치 시나리오의 추정치:

$$\hat P_{safe}=\frac1K\sum_{r=1}^K\mathbf{1}[x_r\le x_{lim}\land h_r\ge h_{lim}].$$

분모 K는 유효 시나리오 수이며 unsupported scenario를 임의로 안전으로 처리하지 않는다. 별도로 전체 시나리오 수, 미검증 수, 그 비율을 출력한다. 검증된 보수적 모델과 정책 한계가 있을 때만 P_safe≥1−α를 안전 후보로 판단할 수 있다. 기존 제품 시간 규격 L은 동시에 적용한다. α는 비용과 품질 위험에 따라 정해야 할 정책 값이며 추천 고정값: not found.

경제 판정은 제품 가치와 재세정 비용, 자원 점유, 장비 idle, 폐기·수율손실을 함께 비교해야 한다. 예시 목적함수(설계):

$$\min_{a\in\mathcal A}\ E[C_{wait}(a)+C_{purge}(a)+C_{reclean}(a)+C_{scrap}(a)+C_{late}(a)]$$
$$\text{subject to approved Q-time limits, equipment constraints, and }P_{safe}(a)\ge1-\alpha.$$

각 C는 동일 화폐 또는 게임 비용단위로 사전에 정의하고 중복 계상을 피한다. 품질 한계와 비용 함수가 미측정이면 물리 상태를 보여주고 기존 Q-time 기준을 지키되 자동 완화 정책은 승인하지 않는다. May et al.의 기여는 제어 접근 방식이며 위 비용 및 표면 상태 수식은 이번 보고서의 적용 제안이다. https://doi.org/10.1007/s10845-024-02472-6 ; https://doi.org/10.1080/0305215X.2022.2124406

### 7.3 분포 외 검증과 온라인 보정

Koh et al. (2021, ICML)의 WILDS는 의료, 생태 등 실제 데이터의 환경 분포 차이를 벤치마크로 제공하고 학습·시험 도메인을 분리한 일반화를 평가한다. 기존 ML 방법에서 OOD 성능 저하가 확인되었다. https://proceedings.mlr.press/v139/koh21a.html ; https://wilds.stanford.edu/

우리의 도메인 d=(preparation, orientation, doping, RH, T, p_O2, phase, storage device, run/lot). 동일 웨이퍼 시간점을 무작위 섞어 train/test에 넣는 대신, 환경 및 시편/날짜를 독립 단위로 나눈다. 아래는 권고 지표:

$$RMSE_d=\sqrt{\frac1{N_d}\sum_{i\in d}(\hat x_i-x_i)^2},\qquad RMSE_{worst}=\max_d RMSE_d.$$

N_d는 해당 도메인의 실측 두께 점 수, RMSE[nm]. 웨이퍼별 반복 시계열은 독립 wafer 수를 따로 표기하고, bootstrap은 wafer/lot 단위로 실시한다. 점이 많은 도메인의 평균만 보고 가장 위험한 조건의 실패를 숨기지 않는다. 방향 점검도 도메인별 수행:

$$D_{obs}(t)=x_A(t)-x_B(t),\quad D_{pred}(t)=\hat x_A(t)-\hat x_B(t).$$

|D_obs|가 측정 불확실성을 반영한 사전 정의 δ_dir[nm] 이상이면 부호 일치 및 차이 크기 허용오차를 요구한다. 그 미만은 방향 미판정. 관측 시각·초기조건·계측법·대조 분위기를 일치시킨다. 방향만 맞고 절대 두께가 크게 틀려도 기각한다. 이 수식은 WILDS의 도메인별 평가와 X041의 물리 방향 조건을 결합한 자체 계약이다.

Gibbs and Candès (2021 NeurIPS; 2024 JMLR)는 분포가 변하는 온라인 예측에서 conformal 기반 구간의 적응적 보정을 연구했다. 2024년 방법은 국소 시간구간에서 변화에 적응하는 갱신을 보강한다. https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html

**전이 가능:** 실제 다음 공정 입구에서 측정한 두께가 반복적으로 제공된다면 예측구간의 coverage를 추적하고 drift 경보를 붙인다. 간단한 상단 예측구간 U_i[nm]의 점검:

$$\widehat{\mathrm{coverage}}=\frac1N\sum_{i=1}^N\mathbf{1}[x_i\le U_i].$$

N은 유효 실측 홀드아웃 점 수, coverage는 분율. 잘못 허용한 사례율은 별도 정의한다: actual unsafe로 확인된 검증 lot 중 모델이 safe라 승인한 수 / actual unsafe lot 수. 분모가 0이면 미정, not evaluated. 위 지표를 예측구간 폭·미검증 비율과 함께 기록한다.

**전이 불가:** 교환가능성/온라인 보정의 조건이나 충분한 피드백 없이 신규 RH·T·화학 분위기에 대해 개별 웨이퍼의 안전 보장을 주장하지 않는다. 장기간 평균 coverage가 맞아도 특정 제품과 조건별 보장을 의미하지 않는다. 물리 실측 없이 시뮬레이터 자기 생성 데이터만으로 보정하여 검증 성공으로 기록하지 않는다.

## 8. 공개 자료와 재현 가능성: 데이터 자체의 차이를 분리

| 자료 | 공개 관측/코드의 위치 | 활용과 한계 |
|---|---|---|
| Si 1996 S3 | Fig. 2/5, 9/10의 H 신호·막 두께-시간 및 적합 계수. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf | 원문 텍스트·그림 설명, 스크린샷 cache miss. 원시 측정 CSV 및 저자 코드 not found. 직접 Si 검증 후보 |
| Si 2023 A1 | 도핑별 SE/XPS/AFM와 재성장 비교, Fig. 10/12 및 보충자료. https://doi.org/10.1021/acs.langmuir.3c01652 ; https://hdl.handle.net/11585/951609 | 계측 및 도핑별 전이 근거. 초기 두께-시간 paired dataset 아님. 원시 데이터 not found |
| Al 2023 A2 | Fig. 1I/2I 시간 두께·영상 및 AP-XPS. https://pmc.ncbi.nlm.nih.gov/articles/PMC10619940/ | 층별 상태 분리 연구. 원시 두께 CSV와 저자 적합 코드 not found. Si 물리 검증 불가 |
| PP 2024 A4 | Table 2–4, 논문과 보충파일. https://www.nature.com/articles/s41598-024-72573-y | 6.1의 계산 실행. 측정 반복별 원시자료 및 저자 코드 not found. 표면상태 알고리즘 시험 가능 |
| Li-ion 2025 A5 | 저자 데이터 안내: 원시/처리 자료, 적합 결과, 그림 생성 코드 https://osf.io/ju325/ ; https://doi.org/10.1016/j.joule.2024.11.013 | 장기 모델 기각·그룹 분리 검증 설계의 사례. OSF 파일 일괄 다운로드/실행은 미수행 |
| Li-ion 2024 A6 | 공개 데이터와 CSV 형식, 메타데이터, 기술 검증: https://doi.org/10.6084/m9.figshare.25975315 ; https://www.nature.com/articles/s41597-024-03859-z ; https://github.com/fst2112/Multi-Stage-Lithium-Ion-Battery-Aging-Dataset-Analysis | 279개 셀. 원문 초록은 71 distinct aging conditions, usage notes는 93 conditions라 서로 다른 계수/정의 가능성이 있어 합치지 않음. 복제·계측 개입·다단계 실험 설계 참고. 달력 보관 중에는 개방회로이므로 연속 저장 측정 파일이 없다는 명시도 중요. |
| PyBaMM A7 | https://github.com/pybamm-team/PyBaMM ; https://docs.pybamm.org/en/v21.11/source/models/base_models/base_battery_model.html | 모드 분리 및 상태형 엔진 예제. Si 플러그인 또는 산화막 계수로 전이 불가 |
| FOUP 2022/2026 A11/A12 | https://doi.org/10.1109/TSM.2021.3128588 ; https://doi.org/10.1109/TSM.2025.3622489 | 환경 측정 및 센서 배치 사례; 시간별 RH/O2 원시 파일·코드 not found. Si 막 데이터 아님 |
| WILDS A16 | https://proceedings.mlr.press/v139/koh21a.html ; https://wilds.stanford.edu/ | 검증 분할·환경별 성능 벤치마크 개념 및 소프트웨어. Si 데이터는 아님 |

이번에 추가한 연구의 공개 수준은 원문/저자본, 공식 초록 또는 검색 색인 발췌, 표·그림 설명, 데이터 저장소 안내를 구분했다. 배터리·고분자 등의 공개 자료가 존재해도 X041용 원시 실리콘 두께 계측 자료의 공백을 채우지 못한다.

### 8.1 연구 라이브러리의 최소 증거 패키지(제안)

| 테이블/파일 | 필수 내용 | 왜 필요한가 |
|---|---|---|
| specimens | sample_id, wafer/lot, material, surface, prep, doping, orientation, initial measurement | 다른 표면 준비를 같은 모집단으로 합치지 않기 위해 |
| exposures | segment_id, t_start/end[s], T[K], p_H2O/p_O2[Pa], RH, wet/dry, container/slot, sensor source | 시간을 하나의 수로 축약하기 전 경로 차이를 검증 |
| observations | specimen/point, t[s], x[nm], h signal, roughness, metrology model, replicate, uncertainty, blank/correction | 모델의 직접 출력과 장비 관측량의 분리 |
| coefficients | value/unit, method, temperature/ambient range, evidence URL, version, covariance, provenance | 독립 측정·문헌 적합·가설의 구분 |
| splits | train/calibration/validation/test, whole-domain group, seed/hash, freeze time, primary metrics | 데이터 누출 방지, 사후 조정 기록 |
| runs/results | predicted states, actual paired obs, residuals, direction checks, validity and reject reason, code/model hash | 정확한 재현과 승인 범위 |

이 스키마는 배터리 데이터 기술 검증·WILDS 그룹 평가 및 ICH 모델 수명주기 개념을 참조한 설계다. https://www.nature.com/articles/s41597-024-03859-z ; https://proceedings.mlr.press/v139/koh21a.html ; https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf

## 9. 다음 연구의 구체적 검증 계획 및 거절 기준

### 9.1 단계별 실험 설계

다음은 수행한 실험이 아니라 권고 계획이다. 실험점은 S3 조건 및 A11–A12의 환경계측을 참조한 후보이며 실제 생산 운전범위를 확정하지 않는다.

| 단계 | 학습·독립 측정 | 홀드아웃 및 목표 |
|---|---|---|
| V0 초기조건 | HF-last 및 산화성 세정 시 각각 x0, 종단 신호, AFM 등 분리 | 새로운 웨이퍼 초기 분포 재현; 임의 x0=0 금지 |
| V1 단일 조건 | Si(100) 동일 로트, 한 RH(예: 10%), T 고정. FTIR h와 XPS/SE x, 초기/포화 관측 | 같은 조건의 새로운 wafer/날짜, 초기 증가·장기 변화. k1/k2 대칭 제거 |
| V2 환경 계수 | 온도, p_H2O, p_O2를 가능한 독립적으로 변화시켜 반응별 속도 민감도 계측 | RH 20 또는 40% 전체 곡선, 온도 조건 통째로 holdout. 한 조건 학습으로 민감도까지 추정하지 않음 |
| V3 전환 경로 | A→B 및 B→A, 건조 N2/공기, FOUP 문 개폐와 센서 응답 | 서로 같은 시간/노출 합을 갖는 경로 비교, 모델 공통 노출시계 반증 |
| V4 재료 범위 | 결정면과 도핑·레시피 그룹별 독립 실험 | 2023 도핑 연구의 그룹별 표면 특성처럼 다른 재료/준비로 무근거 전이하지 않음 |
| V5 실제 공정 품질 | x,h 및 후속 접착/코팅/에피택시 등 해당 공정의 실제 응답 쌍을 측정 | 공정 품질 규격에 연결하고 생산 디스패치의 효용 별도 검증 |

근거: 초기 Si H/산화 모델 https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; 도핑 https://doi.org/10.1021/acs.langmuir.3c01652 ; FOUP https://doi.org/10.1109/TSM.2025.3622489 ; 실험 설계 https://www.nature.com/articles/s41597-024-03859-z ; 검증 분할 https://proceedings.mlr.press/v139/koh21a.html .

표본수는 독립 시편의 분산 및 공정상 중요한 두께 차이 δ[nm]로 정한다. 두 독립 동일 크기 군의 정규·동일분산 평균차 근사에서는 군당 n≈2σ²(z_(1−α/2)+z_(1−β))²/δ², σ[nm]는 군 내 표준편차, α 제1종 오류, 1−β 검정력. 같은 웨이퍼의 반복측정은 독립 군으로 취급하지 않으며 실제 설계에서 짝·계층·시간 상관을 고려한다. 실제 σ와 δ가 없으므로 권장 확정 표본수 not found. 이 식은 계획 근사이며 실험 완료 판정이 아니다.

### 9.2 모델 채택/기각은 목적별로 구분

- **수치 검증:** 같은 조건의 분할 적분, save/restore, 시간 단위 변환, 음수 농도 및 분율 위반 검사. 허용오차는 수치적 요구로 사전 지정. 물리 검증과 분리.
- **물리 검증:** 동결한 모델로 환경 전체를 예측한다. RMSE, bias, 최대오차, 방향 오차, H 신호를 사전 정의한 허용치로 판단. 실제 측정점만 분모에 넣는다. 계측 불확실성 대비 오차도 제시한다.
- **거절:** 사전 지정된 하나의 필수 두께 기준 또는 확인된 ambient effect 방향 기준을 실패하면 그 환경 적용을 기각. 기각 조건을 사후에 완화하지 않는다. h까지 예측하는 모델에서 h 실패도 별도 기각. 비식별 파라미터는 미확립 표시하고, 물리 출력이 정밀하더라도 계수가 독립 식별됐다고 주장하지 않는다.
- **운영 검증:** 기존 Q-time 정책과 새 상태 기반 정책을 같은 조건 및 paired seed에서 비교한다. 물리 기준 미검증이면 정책은 조용히 권고/경보 모드에서만 동작한다. 생산 throughput/비용/위반/재세정 효과 및 실제 품질을 함께 측정하고, 거짓 안전 승인과 불필요한 보류를 구분한다.
- **유효범위 밖:** 새로운 chemistry·도핑·온도/습도·장비로 바뀌면 범위 flag와 증거 ID를 반환한다. 관측 조건을 넘는 값에 정상 clamp를 적용하지 않는다. 장기 자료로 재검증하고 실패한 모델 버전·범위를 철회할 수 있게 한다.

이 판정 계약은 기존 X041의 기준을 강화한 제안이다. 타 분야 근거: https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1016/j.joule.2024.11.013 ; https://proceedings.mlr.press/v139/koh21a.html ; https://doi.org/10.1007/s10845-024-02472-6 ; https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf .

## 10. 결정과 한계

1. 기존 보고서에서 원 논문의 Si 직접 계수 및 그래프 근사 적합을 다뤘으므로 이 편은 타 산업의 모델링 구조, 계측 설계, 검증·제어를 우선했다. 시드 재확인과 2023년 Si 도핑 연구는 전이의 물리적 한계를 점검하기 위한 연결점이다.
2. 2021–2026년 추가 문헌을 조사했지만 전수 체계적 리뷰나 모든 산업의 최신 논문 수집은 아니다. 접근 제한된 출판사 페이지는 명시했고, PDF 화면 요청 실패한 Si 두 문헌은 원문 텍스트 이상을 판독했다고 주장하지 않는다.
3. 실측 수치 적합은 2024년 PP 공개 표를 대상으로 수행했다. Si 습도 교차 계산은 1996년 저자 적합 곡선 사이의 비교이고 실제 혼합 분위기 또는 raw point 검증이 아니다. 0.10 nm 및 PP 2/3 pp의 예시 허용치는 사용자 승인 없는 탐색적 선택이다. 모델의 실제 품질 허용오차로 적용하지 않는다.
4. Si에서 독립 측정된 환경별 k1,k2, E_a, 수분/산소 반응차수, 온도·습도 혼합 경로, 실제 FOUP 전환과 웨이퍼 두께 동시 시계열, 2021–2026 신규 Si raw thickness-time CSV, 직접 재현 코드, 후속 공정 품질 함수 및 승인된 큐타임: **not found**. 데이터가 없음을 계수 0 또는 영구 청정으로 대체하지 않는다.
5. 제안된 환경 질량수지, 계수 식별 등급, 경로 검증, 위험 기반 gate 및 실험 설계는 이번 편의 설계 선택이다. 실제 공장 또는 공통 물리 엔진의 변경·통합시험은 하지 않았다. 다음 의사결정은 구조를 먼저 채택하고 물리·정책 승인을 별도 증거로 제한하는 것이다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고·근거 매핑

| 무엇을 바꾸나 | 판정 | 지원 출처 URL |
|---|---|---|
| X041-A01. wafer 상태와 FOUP/보관 환경 상태 분리, 문·퍼지·실제 타임스탬프 보존 | 구조 채택 권고, 환경 계수 검증 필요 | https://doi.org/10.1109/TSM.2021.3128588 ; https://doi.org/10.1109/TSM.2025.3622489 |
| X041-A02. 막 두께·종단·측정법·도핑·준비를 분리, 타 재료 계수 재사용 금지 | 구조 채택 권고 | https://doi.org/10.1126/sciadv.adh5565 ; https://doi.org/10.1038/s41598-024-72573-y ; https://doi.org/10.1021/acs.langmuir.3c01652 |
| X041-A03. 단일 노출시계에 앞서 반응별 환경 스케일 및 순서 효과 확인 | 경로 전환 실험 후보 | https://doi.org/10.1063/1.362670 ; https://doi.org/10.1016/j.joule.2024.11.013 |
| X041-A04. 로그/포화/순차 반응을 선택형 모델로 보존하고 장기 홀드아웃으로 비교 | 후보 경쟁, 보편 법칙 채택 보류 | https://doi.org/10.1016/j.joule.2024.11.013 ; https://docs.pybamm.org/en/v21.11/source/models/base_models/base_battery_model.html |
| X041-A05. 환경 반응차수와 활성화에너지에 독립 증거 요구, 한 조건 적합과 구별 | 계수 승인 보류 | https://doi.org/10.3390/pharmaceutics16111400 ; https://doi.org/10.1016/j.coisb.2021.03.005 |
| X041-A06. H 관측과 두께 동시 사용, profile likelihood와 식별성 표기 | 검증 계약 채택 권고 | https://doi.org/10.1063/1.362670 ; https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1208/s12249-023-02695-5 |
| X041-A07. 다단계 DoE, 원시자료/조건/반복/코드의 버전 보존 | 실험·라이브러리 설계 채택 권고 | https://www.nature.com/articles/s41597-024-03859-z ; https://doi.org/10.6084/m9.figshare.25975315 ; https://osf.io/ju325/ |
| X041-A08. 도메인 홀드아웃·최악 조건·방향 및 두께 오차의 동시 거절 | 평가 계약 채택 권고 | https://proceedings.mlr.press/v139/koh21a.html ; https://doi.org/10.1063/1.362670 ; https://doi.org/10.1038/s41598-024-72573-y |
| X041-A09. 실제 Q-time 유지, 물리 위험과 미래 전이시간을 결합한 후보 제어 | 정책 실험 후보, 제품 승인 전 자동 완화 금지 | https://doi.org/10.1080/0305215X.2022.2124406 ; https://doi.org/10.1007/s10845-024-02472-6 |
| X041-A10. 실제 피드백의 coverage·drift 및 장기 확인자료에 따라 모델 갱신/철회 | 검증 수명주기 채택 권고 | https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html ; https://database.ich.org/sites/default/files/ICH_Q1EWG_Step2_Draft_Guideline_2025_0411.pdf |
