---
id: S108-webgpt-adjacent
question_id: S108
domain: semiconductor-processes
source: webgpt-adjacent
title: 원자층 증착의 사이클별 전구체·퍼지 가스 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ALD 행의 공정 모델·실측 연결 한계
---
# S108 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# ALD 사이클당 공장 측 물질 사용량 — 이웃 분야의 계측·제어·검증 방법과 2021–2026년 동향

조사일: 2026-11-29. 일반 채팅과 자체 웹 검색으로 조사했으며 Deep Research는 사용하지 않았다. 기존 일반 조사 원문을 GitHub master에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S108/webgpt.md). 읽은 원문 blob SHA: 71cf31f87066e6bfaa0010cfea7f16a16bd50ce7. 일반 조사에서 이미 다룬 George, Puurunen, Larrabee, Maslar, Arts, Vandalon, Travis, Yuan–Dornfeld, Kangas-Riikonen 등의 ALD 화학·기본 수지·대표 레시피는 재조사 본문에서 반복하지 않는다. 이 보고서는 그 결론에 무엇을 추가하거나 변경하는지가 목적이다.

## 0. 결론 — 물질 장부에서 검증 가능한 계측 시스템으로

**채택 권고:** 기존 공급 적분 + 원소 수지 + 반응 상태 모델을 유지하되, 그 앞에 계측 동특성 및 비반응 기준 실험, 뒤에 데이터 정합화와 사용 목적별 검증 등급을 추가한다. 특히 GPC만 맞는 모델을 원료 구매량·배기량 예측에 사용하지 않는다.

서로 다른 분야에서 발견한 핵심 전이 원리는 다음과 같다.

| 분야 | 해결 방법 | 우리에게 추가되는 것 | 직접 전이 불가 |
|---|---|---|---|
| 탄소 포집·흡착 분리 | blank/bypass 대조와 독립 정적 흡착량 | 계측기 응답과 실제 반응량 분리 | CO₂ 흡착 용량·시간상수를 TMA에 사용 |
| 유량 계측학 | 교정된 체적의 압력·온도·시간 측정 및 종별 보정 | 명령값/실제 몰 유량/불확도 분리 | 표준기 정확도를 ALD 펄스 정확도로 간주 |
| 제약 연속 생산 | 체류시간 분포(RTD)로 물질 추적·운전 상태별 판정 | 사이클 사이의 carry-over와 공급관·배기선 지연 모델 | 분말 혼합기 RTD 수치 자체 |
| 화학 플랜트 OR | 제약 데이터 정합화, 큰 계측 오류 검출 | 원소수지 잔차의 통계 검정, 관측 가능성 표시 | 정합화 결과를 독립 실측으로 인정 |
| 시스템 생물학·제어 | 구조·실용 식별성, 독립 실험 설계 | 추정 불가능한 계수를 제거하고 관측 채널 선택 | 생물학 계수 자체 |
| 전기화학 | 전하 대비 생성물 효율을 직접 확인 | 분모와 화학종별 출구 흐름의 독립 계측 | 전하 수지를 ALD의 실제 화학량으로 치환 |
| 공정 ML | 화학양론을 내장한 보존적 surrogate | 학습 모델도 동일 보존 제약 통과 | 다른 공정 학습 성능이 ALD 성능을 보장 |
| 환경관리·원가회계 | MFCA의 물리량–비용 대응 | 병 소비, 비제품 재료, 재작업 비용 구분 | 환경 배출량을 구매량 차이로 확정 |
| 의료기기 V&V | 사용 목적과 오판 위험별 증거 요건 | 장부용·제어용·배출용 모델 각각 별도 적합성 판정 | 의료 규제 또는 합격 한계 직접 적용 |

근거(위 순서): https://doi.org/10.1021/acs.iecr.2c04050 ; https://doi.org/10.1016/j.flowmeasinst.2025.102831 ; https://www.fda.gov/media/165775/download ; https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.1038/s41467-023-36880-8 ; https://doi.org/10.1016/j.cej.2024.149863 ; https://www.iso.org/standard/73338.html ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

범위 및 가정: 시간 분리형 열 ALD를 대표로 두되, 모델 인터페이스는 화학종·반응기·장비 독립적으로 설계한다. 실제 생산 장비의 유량·온도·압력·면적·조성·구매단가·허용오차는 주어지지 않았다. 이웃 산업 수치는 해당 실험에서만 유효하다. TAKT의 고정 틱과 ALD 물리 적분 간격은 다를 수 있다고 가정하되 실제 틱 크기는 여기서 정하지 않는다.

근거 표시: **확립** = 정의·보존·수학적 귀결; **관행/지침** = 산업 계측·검증 관행 또는 공식 지침; **조건부 실측/연구** = 논문의 해당 조건에서만 확인; **미확정/논쟁** = 적용 가능성이나 경쟁 가정의 비교가 필요; **제안/유도** = 본 보고서의 모델 설계 및 수학적 전개; **not found** = 이번 공개 검색에서 요구 증거를 찾지 못함. 제안에는 방법의 근거 URL을 달되 해당 문헌이 ALD에 같은 결과를 보였다고 주장하지 않는다.

## 1. 2021–2026년의 새 문헌 지도

| 연도 | 저자·기관 / 출처 | 새로 확인한 방법과 근거 URL |
|---|---|---|
| 2021 | ISO 14053:2021 | MFCA 단계적 도입과 물질 손실 절감. 공식 초록. https://www.iso.org/standard/73338.html |
| 2021 | Ting Zhang, Martin Gräbner, Shenqi Xu, Computers & Chemical Engineering 155, 107503 | 석탄 가스화 플랜트 측정 정합화 및 큰 오류 검출. 초록·서지 확인, 전문 제한. https://doi.org/10.1016/j.compchemeng.2021.107503 |
| 2021 온라인/2022 권호 | A. F. Villaverde, D. Pathirana, F. Fröhlich, J. Hasenauer, J. R. Banga, Briefings in Bioinformatics 23(1), bbab387 | 동적 모델 교정 절차와 재현 코드. https://doi.org/10.1093/bib/bbab387 ; https://github.com/ICB-DCM/model_calibration_protocol |
| 2022 | A. Sánchez-Paternina, P. Martínez-Cartagena, J. Li, J. Scicolone, R. Singh, Y. C. Lugo, R. J. Romañach, F. J. Muzzio, A. D. Román-Ospino, International Journal of Pharmaceutics 611, 121313 | 제약 원료 전환 단계 실험과 RTD. 공개 초록. https://doi.org/10.1016/j.ijpharm.2021.121313 ; https://pubmed.ncbi.nlm.nih.gov/34822965/ |
| 2022 | Adam Ward, Ronny Pini, Adsorption 28, 161–183 | 독립 등온선, 동적 breakthrough, 베이지안 UQ와 Sobol 분석. 공개 본문. https://doi.org/10.1007/s10450-022-00361-z |
| 2022 채택/2023 FDA | ICH Q13 | 제약 연속 생산의 RTD·물질 추적·공정 모델 지침. https://www.fda.gov/media/165775/download ; https://www.ema.europa.eu/en/scientific-guidelines/ich-guideline-q13-continuous-manufacturing-drug-substances-drug-products |
| 2023 | W. Sean McGivern, Huong Giang T. Nguyen, Jeffrey A. Manion, Industrial & Engineering Chemistry Research 62(21) | 흡착 기체 blank와 시료 breakthrough, 독립 정적 측정, 불확도. https://doi.org/10.1021/acs.iecr.2c04050 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10941306/ |
| 2023 | Paul A. Kempler, Adam C. Nielander, Nature Communications 14, 1158 | 전기화학 생성물 효율 계측 권고(Comment, 실험 데이터 논문 아님). https://doi.org/10.1038/s41467-023-36880-8 |
| 2023 | FDA, CDRH | 의료기기 계산 모델의 위험 기반 신뢰성 평가 최종 가이드. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 2023 | Carlos Morales, A. Mahmoodinezhad, R. Tschammer, J. Kosto, C. Alvarado Chavarin, M. A. Schubert, C. Wenger, K. Henkel, J. I. Flege, Inorganics 11, 477 | QMS·엘립소미터·XPS 복합 관측을 ALD 자체에서 확인한 연결 사례. https://doi.org/10.3390/inorganics11120477 ; https://www.mdpi.com/2304-6740/11/12/477 |
| 2024 | T. Martagan, M. Baaijens, C. Dirckx, J. Holman, R. Meyer, O. Repping, B. van Ravenstein, Manufacturing & Service Operations Management | MSD 연속 제약 생산의 대규모 공정 데이터 도전 과제. https://doi.org/10.1287/msom.2024.0860 |
| 2024 | Tim Kircher, Felix A. Döppel, Martin Votsmeier, Chemical Engineering Journal 485, 149863 | 화학양론·열역학 내장 반응 신경망. https://doi.org/10.1016/j.cej.2024.149863 |
| 2024 | Angan Mukherjee, Debangsu Bhattacharyya, Computers & Chemical Engineering 187, 108722 | 잡음 있는 과도 데이터의 질량 보존 제약 학습. https://doi.org/10.1016/j.compchemeng.2024.108722 |
| 2025 | Alejandro F. Villaverde, Bulletin of Mathematical Biology 87, 39 | 사전 실험 조건을 고려하는 관측성 rank 분석의 적용 범위. https://doi.org/10.1007/s11538-025-01415-3 |
| 2025 | Jodie Gail Pope, Keith A. Gillis, Aaron Johnson, Joey Boyd, John Wright, Flow Measurement and Instrumentation 102, 102831 | NIST SLowFlowS 저유량 표준. https://doi.org/10.1016/j.flowmeasinst.2025.102831 |
| 2025 | Guiting Hu, Luping Xu, Zhengjiang Zhang, Antonios Armaou, Zhihui Hong, Xianglu Ni, Computers & Chemical Engineering 202, 109319 | 복수 모델 기반 동적 데이터 정합화. 초록 확인. https://doi.org/10.1016/j.compchemeng.2025.109319 |
| 2026 | Aaron Johnson, Jodie Pope, Keith Gillis, John Wright, Christopher Crowley, FLOMEKO 2026 | RoR 표준의 비침습적 온도 분석 모델. NIST 공식 초록. https://www.nist.gov/publications/non-intrusive-analytic-temperature-model-rate-rise-based-gas-flow-standards |
| 2026 | Ae Rim Choi, Joo-Hyeon Lee, Dong-Hyun Lim, Kyung-Won Park, Il-Kwon Oh, Applied Surface Science 724, 165604 | Ga₂O₃ ALD에서 겉보기 GPC 포화와 실제 반응 완결의 차이. 출판사 공개 preview. https://doi.org/10.1016/j.apsusc.2025.165604 |

기초 문헌이 오래되었더라도 최근 공식 확인 또는 새 적용 사례가 있는 경우 포함했다. 예: ISO 14051:2011은 ISO 안내에서 2025년 재확인, ISO 14053:2021은 2026년 재확인 상태이다. https://www.iso.org/standard/50986.html ; https://www.iso.org/standard/73338.html . 최신 발표를 모두 포괄한 체계적 문헌고찰은 아니다.

## 2. (a) 경계와 측정 — 표준기, 제약 공정, 탄소 포집의 교훈

### 2.1 계량기 모델을 공정 모델과 분리

**조건부 실측.** Pope et al. (2025)의 SLowFlowS는 273.15 K, 101.325 kPa 기준 0.01–1000 표준 cm³/min에서 유량의 확장불확도 0.056–0.098%를 보고했다. 불활성 기체 및 잘 알려진 열물성에서 표준기 설계와 검증을 수행했으며, 위험한 반도체 가스에 대한 계량기 종 효과 모델 개발을 가능하게 하려는 목적이다. https://www.nist.gov/publications/slowflows-novel-flow-standard-semiconductor-process-gases ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11894916/ . 2026년 Johnson et al.은 Xe, SF₆, CO₂, N₂, Ar에 대해 압력·벽 온도 기반 평균 기체 온도 모델의 표준불확도 37.5 mK를 보고했다. 압축 가열을 무시하지 않은 RoR 계측 연구이며 ALD 유량 센서의 응답 정확도가 아니다. https://www.nist.gov/publications/non-intrusive-analytic-temperature-model-rate-rise-based-gas-flow-standards .

RoR 원리에 따른 질량 산출(유도):

$$\dot m=V\frac{d\rho(P,T,\mathbf{y})}{dt},\qquad n=\frac{PV}{ZRT},\quad m=Mn.$$

V [m³] 교정 용기 부피, ρ [kg/m³] 기체 밀도, P [Pa] 절대압, T [K] 기체 온도, y 화학종 몰분율, Z 압축성 인자, R [J/(mol K)] 기체 상수, M [kg/mol] 단일 화학종 또는 정의된 혼합물 몰질량. 일정 V, 누설·출구 없는 포집 경계에서 유효하다. 실제 비균일 온도 또는 기상 회합이 있으면 상태식/종 정의가 추가 필요하다. 근거: https://doi.org/10.1016/j.flowmeasinst.2025.102831 ; https://www.nist.gov/publications/non-intrusive-analytic-temperature-model-rate-rise-based-gas-flow-standards .

**제안.** 명령 흐름 u, 실제 유량 q, 관측값 y를 분리한다. 표준기는 q의 추적 가능한 교정 기준이지 명령 u의 추적 성능 보증이 아니다. 1차 계측기 모델의 예:

$$\tau_s\dot z(t)=q(t-d)-z(t),\qquad y(t)=a z(t)+b+\epsilon(t).$$

q,z,y [mol/s], a 무차원 감도, b [mol/s] 영점편향, d와 τ_s [s] 지연 및 센서 시간상수, ε [mol/s] 잡음. 일정 계수·정상 선형 범위에서만 사용. 유량 제어기의 전달함수는 별도로 교정한다. 센서 응답, 기체 수송, 표면 반응을 같은 τ로 맞추지 않는다. ALD 실제 종별 펄스 응답 및 교정된 a,b,d,τ_s 값: **not found**. 정상 유량 표준을 짧은 펄스로 확장하려면 독립 포집 적분 실험이 필요하다.

### 2.2 제약의 RTD를 공급관·배기선에 전이

**관행/지침.** ICH Q13 §3.1.4–3.1.7은 장비 연결, 시간에 따른 물질 전파, 교란 대응, 시동·정지 및 부적합 물질 분리 전략에서 RTD와 공정 동역학을 사용한다. https://www.fda.gov/media/165775/download . Sánchez-Paternina et al. (2022)은 연속 고형제 생산에서 원료 전환 단계의 in-line NIR과 PCA/PLS를 이용해 전환 구간을 분석했다. https://doi.org/10.1016/j.ijpharm.2021.121313 .

**제안/유도.** 비반응 추적 기체의 일정 유량 펄스가 공급선 또는 배기선에 통과할 때 실제 유출 몰 유량 q_tr(t)을 측정한다. baseline 차감 후 총 추적량 n_tr,out가 양수일 때

$$E(t)=\frac{q_{\rm tr}(t)}{\int_0^\infty q_{\rm tr}(s)ds},\quad \int_0^\infty E(t)dt=1,\quad \mu=\int_0^\infty tE(t)dt,\quad \sigma^2=\int_0^\infty(t-\mu)^2E(t)dt.$$

E [s⁻¹]는 회수된 추적 기체의 시간 확률밀도, μ [s], σ² [s²]. 농도만 쓸 때는 총 유출 유량이 일정해야 한다. 입력 펄스 폭 및 분석기 응답이 무시되지 않으면 이를 따로 추정한다. 회수율 R_tr=n_tr,out/n_tr,in(무차원)을 별도 기록하고 E를 정규화했다는 이유로 R_tr=1을 선언하지 않는다.

선형 시불변, 보존적, 단일 통과 구획에서의 전이(유도):

$$q_{\rm out}(t)=R_{\rm tr}\int_0^\infty E(s)q_{\rm in}(t-s)ds.$$

퍼지 완료 후 꼬리의 누적 비율 f_tail(t_p)=∫_{t_p}^∞ E(s)ds. 단일 순간 펄스·완전혼합 용기라면 E=e^{-t/τ}/τ, f_tail=e^{-t_p/τ}. 예를 들어 설계자가 허용하는 추적기 잔류 비율 α=0.01이면 t_p≥−τ ln α≈4.605τ; 이것은 수학적 예시일 뿐 ALD 반응 허용 공존 기준이 아니다. 다중 구획이 필요한 경우 평균과 분산을 맞추는 직렬 혼합조 후보 N≈μ²/σ²(양의 정수로 모델 선택, 지연은 분리)를 고려한다. 이상적 동일 혼합조의 감마 분포가 근거인 수학적 근사이며 제약 논문의 실측 계수를 ALD로 가져오는 것이 아니다.

유동이 밸브마다 변하거나 기체가 반응/응축하거나 펌핑속도가 상태 의존이면 하나의 E를 전체 주기에 적용할 수 없다. 구간별 상태 전이 모델로 바꾸고 추적기와 실제 화학종 차이를 표시한다. 근거: https://www.fda.gov/media/165775/download ; https://doi.org/10.1016/j.ijpharm.2021.121313 ; https://doi.org/10.1021/acs.iecr.2c04050 .

### 2.3 실험에서 꼭 추가할 관측값

| 채널 | 측정/기록 방법(제안) | 단위 | 이웃 분야 근거 |
|---|---|---|---|
| 전구체와 퍼지·캐리어 | 채널별 actual/command, 종별 교정식, 기준 상태 P/T, 교정 버전과 기체 성분 | mol/s, standard cm³/min, mol/cycle | https://doi.org/10.1016/j.flowmeasinst.2025.102831 |
| 시간 | 명령 이벤트, 밸브 실제 상태, 센서 취득 타임스탬프, 지연 보정 전후 모두 저장 | s, cycle ID | https://doi.org/10.1021/acs.iecr.2c04050 |
| 공급·배기선의 대조 | 독립 blank/bypass 및 비반응 tracer, 실제 출구 총 유량과 분석기 응답 | mol/s, 회수율 | https://doi.org/10.1021/acs.iecr.2c04050 ; https://doi.org/10.1038/s41467-023-36880-8 |
| 제품 면적 | 실제 wafer 수·직경·edge 제외, 앞/뒤·패턴, 제품/벽 ID; 평탄 앞면 A=Σπ(D/2−e)² | m²/batch | ALD 복합관측 및 기판 의존성 https://doi.org/10.3390/inorganics11120477 ; MFCA 경계 https://www.iso.org/standard/50986.html |
| 독립 제품 관측 | 두께 전후 차이/사이클 수, 면적별 두께, 막 밀도·조성 및 독립 QCM 쿠폰 | Å/cycle, kg/m³, kg/m²/cycle | https://doi.org/10.3390/inorganics11120477 |
| 공정 상태 | warm-up, steady, pulse A/purge A/pulse B/purge B, pause, restart, clean, invalid | 상태·시각 | https://www.fda.gov/media/165775/download |
| 구매/비제품 | 원료 병 보충·반출·순계량, 폐기물·트랩·벽 세정 별도, 비용 단가 | kg/run, kg/batch-cycle, 원/kg | https://www.iso.org/standard/73338.html |

센서 타임스탬프가 부족하거나 결측이면 추정값 태그를 붙이고 원시 관측을 덮어쓰지 않는다. 원료병 경계와 챔버 경계의 차이는 별도 저장/우회/누설 항으로 관리한다.

## 3. (b) 축약 모델의 새로운 구성 — 대조 실험, 반응량과 관측값, 정합화

### 3.1 탄소 포집의 blank-difference

McGivern et al. (2023)은 CO₂–He 유동에서 흡착 컬럼과 bypass의 MS 응답을 비교해 누적 흡착량을 구하고 독립 manometric 등온선과 대조했다. https://doi.org/10.1021/acs.iecr.2c04050 . 이 구조를 ALD에서 반응·수송·계측기 분리 실험으로 활용할 수 있다.

일반화한 제어체적 보존식(제안/유도; 논문 인쇄 식의 재인용이 아님):

$$D_i=\int_{t_0}^{t_f}[q_{i,\mathrm{out}}^{\rm blank}(t)-q_{i,\mathrm{out}}^{\rm loaded}(t)]dt.$$

q [mol/s]는 실제 총 유량과 종별 농도로 환산된 출구 화학종 유량, D_i [mol/test]. 두 런의 유입 적분 차이 Δn_in 및 가스·벽·누설 축적 차이를 보정한다.

$$\Delta n_{i,\rm net\,sink}=\Delta n_{i,\rm in}+D_i-\Delta n_{i,\rm gas}-\Delta n_{i,\rm other}.$$

여기서 Δ는 loaded−blank이며 n_other [mol]는 비교할 반응량에 귀속하지 않은 기타 순손실·저장 항이다. TMA가 다른 화학종으로 변환되면 TMA의 소모량이지 제품 Al 편입량과 같지 않다. 제품과 벽의 경쟁 흡착 및 부산물 때문에 반드시 원소별 수지와 독립 제품 측정이 필요하다. 동일 기체 공급·압력·온도·초기 상태, matched bypass 전달 특성, 분석기 검출 선형성이 가정이다. blank와 loaded의 벽 표면 상태가 달라지면 차이를 순수 웨이퍼 반응으로 해석할 수 없다.

전기화학의 유사한 반례: Kempler & Nielander (2023)은 총 전류만으로 생성물별 반응을 확인할 수 없으므로 직접 생성물 계측, 출구 유량 및 채취 손실 확인을 권고했다. https://doi.org/10.1038/s41467-023-36880-8 . 전기화학에서 생성물 i의 Faradaic efficiency는 FE_i=z_i F n_i/Q(무차원; z_i [mol electron/mol product], F [C/mol electron], n_i [mol product], Q [C] 통과 전하)이다. ALD에는 Q를 적용하지 않고 금속 원소 공급량을 분모로 한다. **효율 분모·경계 고정과 직접 제품 관측이라는 방법만 전이**한다.

### 3.2 상태/포트 표준형과 원소 불변량

기존 일반 조사의 질량·원소 보존을 본 보고서에서는 학습과 정합화에 모두 적용 가능한 형태로 재표현한다. 아래는 신규 구현 제안이다(방법 근거 https://doi.org/10.1016/j.cej.2024.149863 ; https://doi.org/10.1016/j.compchemeng.2024.108722 ).

$$\mathbf{x}_{k+1}=\mathbf{x}_k+B\mathbf{d}_k-C\mathbf{e}_k+S\boldsymbol{\xi}_k.$$

x [mol]은 공급선, 챔버 기체, 제품 표면 중간체, 완성막, 벽 및 트랩에 있는 화학종 재고 벡터. d,e [mol/step]는 외부 입출구 적분. B,C는 경계 포트와 재고 간 무차원 배치 행렬, S는 반응/교환의 화학양론 행렬 [mol species/mol extent], ξ [mol extent/step]는 반응량. 내부 이동을 S의 두 구획 간 반대 부호 열로 나타낼 수 있다. 원소 조성 행렬 L [mol atoms/mol species]에 대해

$$LS=0,\qquad L(\mathbf{x}_{k+1}-\mathbf{x}_k)=LB\mathbf{d}_k-LC\mathbf{e}_k.$$

외부 포트를 모두 포함하는 물질 수지의 대수적 귀결이다. x 및 물리적으로 비가역인 반응의 extent는 비음수이고 반응량은 가용 재고와 남은 수용량을 초과하지 않아야 한다. 경계마다 한 거래만 기록하며 wall→clean waste는 내부 이동 후 외부 반출이지 이중 구매가 아니다. 부반응의 정체를 모르면 원소 저장량 unknown 상태를 도입하되 임의 화학종을 만들어 배출량이라고 하지 않는다.

제품의 독립 편입량:

$$m_{\rm film,c}=\int_{A_{\rm prod}}\rho_f g_c\,dA,\qquad E_{e,\rm prod,c}=w_{e,c}m_{\rm film,c}/M_e.$$

g [m/cycle], ρ_f [kg/m³], A [m²], w_e 원소 질량분율, M_e [kg/mol atoms], E [mol atoms/batch-cycle]. 공급량 d의 직접 적분과 제품 측정은 별도 관측이다. 배기량 e_i는 교정한 y_i(t) [몰분율]×q_total,out [mol/s]를 적분한다. 이 정의는 원소 보존의 적용이며 근거: https://doi.org/10.3390/inorganics11120477 ; https://doi.org/10.1038/s41467-023-36880-8 . 동일한 레시피의 종별 실제 유량과 모든 비제품 축적을 확보하지 못한 경우 배기는 예측/범위/unknown으로 표기한다.

### 3.3 화학 플랜트의 제약 데이터 정합화

Zhang, Gräbner & Xu (2021)은 산업 석탄 가스화 플랜트에 데이터 정합화와 gross error 검출을 적용했다고 보고했다. https://doi.org/10.1016/j.compchemeng.2021.107503 . Hu et al. (2025)은 복수 모델에 기반한 동적 정합화를 연구했다. https://doi.org/10.1016/j.compchemeng.2025.109319 . 둘은 공개 초록 수준에서 확인했으며 정량 성능 수치와 ALD 적용 실증은 **not found**.

선형 가우스 측정의 가중 최소제곱 정합화(본 보고서의 수학적 유도):

$$\min_{\mathbf{z}}(\mathbf{z}-\mathbf{y})^\top\Sigma^{-1}(\mathbf{z}-\mathbf{y})\quad \text{s.t. }H\mathbf{z}=\mathbf{b}.$$

y는 독립 측정된 통합 물질량 벡터, z는 정합화 추정량(예: 모두 mol atoms/cycle), Σ는 측정 오차 공분산 [mol² atoms/cycle²], H 무차원 보존 제약 행렬, b는 알려진 축적/경계량 [mol atoms/cycle]. H가 독립 행으로 구성되고 Σ가 양의 정부호이면

$$\hat{\mathbf z}=\mathbf y-\Sigma H^\top(H\Sigma H^\top)^{-1}(H\mathbf y-\mathbf b).$$

검정량:

$$J=(H\mathbf y-\mathbf b)^\top(H\Sigma H^\top)^{-1}(H\mathbf y-\mathbf b).$$

정확한 선형 제약, 알려진 공분산, 영평균 가우스 오차 및 b가 확정인 경우 J는 자유도 rank(H)의 카이제곱 분포를 따른다(선형 변환한 정규분포의 제곱합이라는 유도). b에도 독립 측정 오차가 있으면 그 공분산과 상관을 잔차 공분산에 포함한다. α는 검정 전 선택한다. 한계 이상이면 계측 편향·누락 경계·잘못된 화학양론 가정을 조사한다. 비음수 등 부등식 제약이나 비선형 모델에서는 위 닫힌 해/분포를 그대로 쓰지 않는다.

특히 독립 정보가 없어 H의 열들이 종속이면 개별 벽/배기 손실의 배분이 유일하지 않다. 데이터베이스에는 raw, calibrated, reconciled, predicted, missing을 별도 값으로 저장한다. 정합화 자체로 보존 잔차가 0이 된 것은 독립 실험 검증이 아니다. 원시 잔차와 조정량을 함께 표시할 것.

예시(설명용 가상 수치, ALD 실측 아님): Al 기준 입구 10, 제품 2, 출구 5, 벽 2 [µmol atoms/cycle], 순저장 및 누설을 0으로 가정하면 잔차 1 µmol. 네 독립 항의 표준불확도가 각각 0.5 µmol이면 잔차의 표준불확도 1 µmol, J=1. 정합화하면 네 항 모두 0.25 µmol의 부호에 맞는 조정을 받지만, 원래의 불일치를 삭제할 이유가 되지 않는다. 실제 벽 계측이 없다면 이 네 측정 예시를 적용할 수 없고 미지 항은 그대로 남는다.

## 4. (c) 계수·측정 조건·운전 창 — 다른 산업 수치를 옮기지 말고 식별 절차를 옮긴다

### 4.1 독립 자료가 있는 수치와 그 한계

| 대상 | 공개 수치·측정 조건 | ALD 전이 판정 |
|---|---|---|
| SLowFlowS 유량 | 0.01–1000 cm³/min, 273.15 K·101.325 kPa; 유량 확장불확도 0.056–0.098% (약 95% 수준) | 교정 방법만 채택; ALD 실제 동적 오차 not found. https://doi.org/10.1016/j.flowmeasinst.2025.102831 |
| SLowFlowS 상세 예산 | 대형 탱크 16관, V 약 2.54 L, 상대 표준불확도 V 0.021%, P 0.011%, T 0.011%, 상태식 0.010%, 밀도 기울기 0.005%; 대형 탱크 확장불확도 0.056% (NIST Table 1) | 센서 예산 형식 전이; 단순히 모든 펄스에 0.056% 부여 금지. https://www.nist.gov/pml/sensor-science/fluid-metrology/research-updates-gas-flow-semiconductor-manufacturing |
| RoR 온도 모델 | Xe, SF₆, CO₂, N₂, Ar, 평균 온도 표준불확도 37.5 mK | 온도 보정 검증 절차 전이; ALD TMA 온도 오차 not found. https://www.nist.gov/publications/non-intrusive-analytic-temperature-model-rate-rise-based-gas-flow-standards |
| DAC 흡착 | 13X 제올라이트 약 249 mg; CO₂/He 1.00±0.01%, 총 500±3 cm³/min(IUPAC STP); 233.1–323.1 K, 평균압 약 351–1078 hPa; Table 2의 동적 흡착량 0.41–4.18 mol/kg, 상대 표준불확도 5% | 실제 반응 수치 전이 불가; blank·독립 정적 비교 도입. https://pmc.ncbi.nlm.nih.gov/articles/PMC10941306/ |
| DAC 계측 시간 | MS scan 약 250 ms, 밸브 회전 60–80 ms, blank 10–90% rise 약 2.0–4.5 s | 짧은 펄스에서 타이밍 오차를 따로 식별할 필요; 이 수치들은 ALD 퍼지 시간상수가 아님. https://doi.org/10.1021/acs.iecr.2c04050 |
| CO₂/He 활성탄 | 독립 평형 측정 0–1 bar, 293–313 K; 1 bar, 293 K 평형 용량의 모델 95% credible interval 2.24–3.03 mol/kg; 저자 보고 동역학 출력 불확도 약 ±15%, 온도의 등온선 파라미터 관련 약 70%의 출력 변동 | 온도 민감도·불확도 전파 전이, 그 수치 전이 불가. https://doi.org/10.1007/s10450-022-00361-z |
| ALD 연결 사례(2023) | TMA/H₂O, pump-mode, TMA 0.5 s/N₂ 0.5 s/H₂O 0.5 s/N₂ 0.5 s 및 15 s 추가 배기, N₂ 설정 60 sccm; 안정 성장 0.9±0.1 Å/cycle. Si/자연산화막 실온의 초기 10사이클 fit 0.56, 초기 60사이클 fit 0.65, 60사이클 이후 개별 step 약 1.0 Å/cycle. ±값을 교정 표준불확도로 간주하지 않음 | 초기 기판 상태를 독립 프로파일로 두고 정상 모델의 경계 실패로 기록. https://www.mdpi.com/2304-6740/11/12/477 (§2.1, §4.2) |
| ALD 연결 사례(2026) | TMGa/O₃ Ga₂O₃, 210°C; Fig. 1a에서 전구체 3 s부터 GPC 약 1.6 Å/cycle로 포화했어도 QMS에서 잔류 산화제·탈착 등 확인했다고 저자가 보고 | GPC 포화만으로 자가제한 반응이나 퍼지 완결을 판정하지 않는다. 다른 ALD 화학에 관한 연구이며 full raw 및 불확도 not found. https://doi.org/10.1016/j.apsusc.2025.165604 |

### 4.2 계수 식별성과 실험 설계

**확립/연구.** Villaverde et al. (2022)은 동적 모델 교정에서 모델 구조 식별성, 목적함수, 최적화, 불확도 등을 체계화했고, Villaverde (2025)는 관측성 rank 분석에 실험 설정 정보를 고려하는 방법과 한계를 논의했다. https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.1007/s11538-025-01415-3 .

예를 들어 단일 ALD 펄스의 기체 농도 P 관측만으로 다음 축약식을 추정하려 한다고 하자(설명용 제안).

$$\dot n=u-(\lambda_{\rm pump}+\lambda_{\rm wall}+\lambda_{\rm wafer})n.$$

모든 λ [s⁻¹], n [mol], u [mol/s]. 출력 P=nRT/V이면 적합한 실험이라도 합 λ_total만 관측된다. λ_pump를 비반응 tracer/빈 챔버, λ_wall을 벽 조건 대조, λ_wafer를 독립 제품 관측과 면적 변동 실험으로 분리해야 한다. 이 수학적 반례는 높은 적합도가 계수 물리적 타당성과 다르다는 것을 보인다. 실제 ALD는 λ_wafer가 피복률과 온도에 따라 변할 수 있어 이 식은 선형 구간의 예시다.

관측 벡터 f(θ,u), 미지 파라미터 θ_j에 대해 국소 민감도와 Fisher 근사:

$$J_{ij}=\partial f_i/\partial \theta_j,\qquad \mathcal I=J^\top\Sigma^{-1}J.$$

f_i는 각각 관측량의 물리 단위, J_ij는 해당 출력 단위/θ_j 단위, Σ는 관측 공분산, I_jl은 θ_jθ_l 역단위. 비교에는 물리적으로 의미 있는 파라미터 스케일로 무차원화한다. rank 부족은 국소 선형 정보 부족의 지표; 높은 rank는 전역 유일성 보장 아님. 관측 계획이 고정돼 구조적으로 불식별이면 같은 센서의 표본을 단순히 늘려 해결할 수 없다. 실제로는 잡음·한정 구간·상관에 의한 실용 식별성도 검토한다.

**제안 실험 순서:**

| 계수 | 독립 측정 | 창 밖 또는 불식별 시 |
|---|---|---|
| 감도·영점·지연·센서 τ | 기준 유량, blank step/pulse, 공통 clock | 교정되지 않은 flow는 actual 미확정 |
| 공급선/챔버 수송·펌핑 τ와 RTD | 비반응 tracer, 펌프·유량 상태별 대조 | tail 오차가 크면 다중 구획 또는 비선형 상태 |
| 반응 용량 Γ [mol/m²], 반응 속도 | 독립 QCM/표면 분광, pulse dose 변화, 다른 제품 면적 | GPC 한 점으로 Γ, 속도, 이용률 동시 추정 금지 |
| 벽 손실·기상 반응 | 컨디셔닝별 blank, witness coupon, 출구 species | unknown 원소 구획; 배기 확정 금지 |
| 제품 밀도·조성 | 독립 막 계측과 면적 지도 | 제품 질량의 불확도 또는 unknown |
| 회복/잔류 초기 상태 | pause/restart/clean 전후 독립 데이터 | 초기 상태 미확정 표시, 정상 운전 프로파일과 분리 |

근거: https://doi.org/10.1021/acs.iecr.2c04050 ; https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.3390/inorganics11120477 ; https://doi.org/10.1016/j.apsusc.2025.165604 .

실제 TAKT 대상 장비의 a,b,d,τ_s, RTD μ/σ², 유효 Γ, 벽 손실 계수, 종별 기상반응 상수, 보정된 배기선 응답, 신뢰구간: **not found**. 기존 일반 조사에 나온 ALD 자체의 조건부 계수는 해당 원문에 남겨 두고 이번 조사에서 새로운 범용 계수로 재선언하지 않는다.

### 4.3 보존적 ML과 운영 창

**조건부 연구.** Kircher et al. (2024)은 반응 신경망에 화학양론·열역학을 내장했다. Mukherjee & Bhattacharyya (2024)는 질량보존이 정확히 만족되도록 제약 최적화를 다뤘다. https://doi.org/10.1016/j.cej.2024.149863 ; https://doi.org/10.1016/j.compchemeng.2024.108722 . 후자는 출판사 초록·공개 manuscript 안내, 전자는 공개 논문 정보·본문 소개를 확인했다. ALD 해당 장비의 모델 적용 성능: **not found**.

제안: ML이 예측해야 할 것은 전체 입출구량을 각각 회귀하는 것이 아니라 물리 상태의 반응 extent 또는 소수 잔차 계수이다. 예를 들어 ξ_hat,j=min(ξ_max,j, f_θ,j(x,u)Δt)이며 f_θ,j≥0인 비가역 반응의 경우, 모든 반응이 공동 재고 제한을 만족하도록 적분 또는 제약 최적화를 수행한다. LS=0과 x≥0을 하드 제약으로 두고 전구체/부산물 양이 따로 모순되지 않게 한다. 여러 반응의 각각 min만으로 공동 제한이 충족되지는 않는다. 초과를 단순 clipping하여 질량을 제거하지 않는다.

운전 창 W는 장비·화학·기판·정량 유량·T/P·phase 길이·면적/배치·벽 조건·계측 상태의 조합으로 저장한다. 관측된 개별 min/max를 곱한 직사각형 전체가 실측된 창은 아니다. 보수적으로 관측 조건과 동일한 장비·화학·상태, 충분한 주변 증거를 요구하고 나머지는 OOD 또는 검증 필요로 표시한다. 화학 반응의 온도 창, 허용 잔류율, drift 판정 한계 등 범용 임계값: **not found**. FDA의 모델 사용 목적별 위험 접근과 ICH Q13의 설계/공정 동역학 고려는 방법 근거이며 ALD 한계치를 규정하지 않는다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/media/165775/download .

## 5. (d) 공개 자료 — 실제 기체 trace와 독립 물질량을 쌍으로 제공하는가

### 5.1 가장 가까운 이웃 분야의 실제 대조 데이터: NIST DAC

McGivern et al. (2023), Industrial & Engineering Chemistry Research 62(21), 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10941306/ ; DOI https://doi.org/10.1021/acs.iecr.2c04050 ; 보조자료 공개 안내 https://pubs.acs.org/doi/abs/10.1021/acs.iecr.2c04050 .

- Fig. 1–2: 배관, blank 및 sample 전환 구성.
- Fig. 3: 249 mg 13X 제올라이트, CO₂ 1%/He, 500 standard cm³/min, 조건별 m/z 44 sample/blank 곡선. Fig. 4: N₂ 대조. Fig. 5: CO₂ 400 µL/L 조건의 breakthrough와 bypass.
- Table 2: 압력 강하, 평균압, DCB 동적 용량 및 독립 static 용량. Supporting Information Table S1: blank의 10–90% rise time, SI에 전 breakthrough 곡선과 등온선 그림.
- 불확도: 용량 상대 표준불확도 5%; 유량 상대 표준불확도 <1%, CO₂ 농도 1%, 압력 사양 1000 hPa 미만 0.2 hPa 이내·이상 0.01%, 저울 분해능 0.0001 g(보고는 0.001 g 단위), 시각 동기화 및 밸브/분석기 타이밍이 주요 오차원. 분해능·제조사 사양과 실험 표준불확도를 구별해야 한다.
- CSV 원시 시계열과 모든 실험의 센서 교정 공분산: **not found**. 그림·표와 공개 SI의 존재를 확인했다. 이 데이터는 ALD GPC가 아니라 흡착량이다.

Table 2 일부 수치 및 산술 비교(단위 mol/kg sorbent, 분모는 흡착제 질량):

| T K | 평균 압력 hPa | 동적 DCB | 독립 static | 동적−static |
|---:|---:|---:|---:|---:|
| 273.1 | 359.42 | 1.58 | 1.55 | +0.03 |
| 298.1 | 358.7 | 0.88 | 0.87 | +0.01 |
| 298.1 | 729.4 | 1.22 | 1.19 | +0.03 |
| 298.1 | 1077.9 | 1.36 | 1.37 | −0.01 |
| 323.1 | 375.4 | 0.41 | 0.42 | −0.01 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10941306/ Table 2. 마지막 열은 본 보고서 계산. 다섯 점은 전체 데이터의 일부이며 blind holdout이 아니다. ALD로 옮길 것은 동일 조건에서 유량/시간 신호 적분의 편입량 추정과 독립 정적 물질량을 비교하는 시험 설계이다.

### 5.2 Ward–Pini의 계수 및 불확도 자료

Ward & Pini (2022) https://doi.org/10.1007/s10450-022-00361-z . §2의 세 번 adsorption/desorption 실험(6개 데이터셋)에 출구 조성·유량, 내부 온도·흡착 상태가 있고 독립 평형 volumetry를 모델 교정에 사용했다. Fig. 1 평형, Table 2 등온선 계수, Table 7 posterior 범위, Fig. 3–4 파라미터와 평형 예측 불확도, §3.2/Table 3–5 동적 모형, Fig. 15 벽 에너지 모델 축약 비교. Data Availability 절의 코드: https://doi.org/10.14469/hpc/10397 (흡착 등온선 Bayesian/Sobol 예제; ALD 코드 아님). 원 실험의 전체 기계판독 시계열은 이번 조사에서 별도 내려받아 검증하지 않았으며 완전 raw 묶음: **not found**. 연구는 열·흡착 계수의 상관과 모델 축약을 시험하는 방법의 근거이다.

### 5.3 ALD와의 연결 사례(새 출처)

**Morales et al. 2023**, Inorganics 11, 477. https://www.mdpi.com/2304-6740/11/12/477 ; https://doi.org/10.3390/inorganics11120477 . 공개 원고: https://www.ihp-microelectronics.com/php_scripts/publications/full_text_final_files/alvarado_chavarin-morales-inorganics-11-00477-2023-2024.pdf . Fig. 1(a) 시간 대비 엘립소미터 두께, inset에 반사이클 투입 시각, Fig. 1(b,c) XPS 기반 성장 비교. Fig. 9는 가스·펌프·QMS 배관. §4.2의 레시피와 안정 GPC는 §4.1에 정리했다. 엘립소미터의 연속 측정 간격 및 잡음으로 purge의 정상 상태를 충분히 구별하지 못했다는 한계도 저자가 기술했다. Data Availability Statement는 raw data 요청 제공이다. 공개 Fig. 1은 성장 trace이지만 동일 cycle의 절대 순수 전구체 공급/배기 mol/s, QMS 정량 교정 행렬, wafer 전체 면적에 대한 질량 수지, 두께 센서의 추적 가능한 표준불확도 및 직접 다운 가능한 원시 paired table은 **not found**. QMS 장비가 있다는 것과 그 신호가 절대 mol/s로 교정되어 성장 데이터와 동일 실험에서 공개됐다는 것은 다르다.

**Choi et al. 2026**, Applied Surface Science 724, 165604. https://doi.org/10.1016/j.apsusc.2025.165604 ; https://www.sciencedirect.com/science/article/pii/S0169433225033215 . 출판사 preview에서 Fig. 1a의 pulse time–GPC와 in situ QMS 기반 불완전 purge·산화 탈착 분석, multi-shot injection에 의한 신호 분리 방식을 확인했다. 이 연구는 기존 GPC 포화 검증이 화학적으로 불충분할 수 있다는 직접 사례이다. 본문 전체/그림의 절대 QMS 교정, 유량의 수치 원시 시계열, instrument uncertainty, 동일 런 paired data 다운로드는 **not found**. 유료 전문을 읽었다고 주장하지 않는다.

### 5.4 운영 연구 데이터 공개의 형식

Martagan et al. (2024) M&SOM §4와 온라인 부록 https://doi.org/10.1287/msom.2024.0860 에서는 MSD 상업 규모 연속 정제 생산의 약 120시간, 약 75개 공정 파라미터, 약 3억 데이터 포인트를 연구 과제로 설명한다. 이는 입력·시간·공정·품질 변수의 구조화된 배포 사례이며 ALD의 원료-막-배기 paired 실험은 아니다. 다운로드 파일 자체를 받아서 데이터 무결성·조건별 분할을 검증한 것은 아니다. ALD에 대해 동일한 규모·스키마로 이용 가능한 자료: **not found**.

| 자료 | 기체 흐름/신호 | 편입량·제품량 | 독립성 및 실제 한계 |
|---|---|---|---|
| NIST DAC 2023 | Fig. 3–5 MS sample/bypass, 설정 총 유량 | Table 2 동적 및 독립 static | 흡착 검증에는 유용, ALD 성장 아님; CSV not found |
| Ward–Pini 2022 | 동적 출구 조성/유량 | 독립 등온선 및 동적 흡착 | 교정·UQ 방법, 전체 raw not found |
| Morales 2023 ALD | 레시피, 배관, QMS 장비 | Fig. 1 두께, XPS | 직접 반도체 사례; 절대 paired trace raw not found |
| Choi 2026 ALD | in situ QMS와 multi-shot 분석 | Fig. 1a GPC | 공개 preview; 절대량과 전체 계측 불확도 not found |
| MSD 2024 | 연속 생산 데이터 설명 | 공정 변수 및 제품 관련 기록 설명 | ALD 물질 수지와 무관; 파일 자체 미검증 |

**최종 데이터 판정:** 2021–2026년 새 출처에서도 ALD 동일 런의 종별 절대 유입·절대 배기·독립 제품 성장 및 비제품 축적·계측 공분산·원시 시계열을 모두 만족하는 공개 데이터는 **not found**. 이웃 분야의 paired 실험을 ALD 데이터로 표시하지 않는다.

## 6. (e) held-out 검증 — 의료기기 V&V의 사용 목적별 증거, 통계학의 식별성

### 6.1 검증 계층을 분리

FDA CDRH의 2023 최종 지침은 의료기기 제출에서 물리 기반 계산 모델의 신뢰성을 사용 목적·위험과 연결한다. ASME V&V 40-2018의 적용 범위와 원칙은 ASME 공식 안내 및 FDA 인정 페이지에서 확인된다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534 . 이는 ALD에 법적으로 적용되는 규정이 아니라 검증 방법의 전이이다.

| 사용 목적(COU) | 독립 확인 필요 조건 | 해당 목적에서 부족할 경우 |
|---|---|---|
| A. 구매·생산계획 | 병 실제 소비, 퍼지 적분, batch·wafer 수 | 비용 시나리오 범위만 사용 |
| B. 레시피 변화·공정 제어 | 공급/배기 동특성, 성장, 창 밖 검출 | 새 레시피 최적화 권고 보류 |
| C. 종별 배출/저감 추정 | 절대 출구 유량 및 종별 교정, trap/저감 경계 | 배출량·안전 규정 준수 주장 금지 |

수지 코드 검증, 시간 이산화 오차 검증, 독립 물리 데이터 검증은 각각 독립 pass/fail/unknown. 숫자로 산정한 maturity 점수가 실측 정확도 판정을 대체하지 않는다.

### 6.2 신규 ALD holdout 설계: H-A/H-B/H-C

실제 장비·로그 미제공이므로 아래는 **사전등록 가능한 계획이지 실행 결과가 아니다.** 기존 일반 조사 H1/H2와 달리 동일한 누적 공급 명령이더라도 pulse 구조·잔류·계측 동특성이 달라지는 경우를 직접 확인한다. 레시피 설정은 Morales et al. (2023) §4.2의 실험실 장비를 참고한 예시이며 새 장비의 안전·품질 운전 설정으로 권고하는 것이 아니다. https://www.mdpi.com/2304-6740/11/12/477 . 실제 장비의 승인된 창을 먼저 사용한다.

| 항목 | H-A (기준 대조) | H-B (시간구조 변경) | H-C (창 외 탐지) |
|---|---|---|---|
| 대상 | 컨디셔닝 완료된 동일 열 ALD 장비, 동일 기판/면적 | 동일 | 승인된 안전한 범위 내 다른 초기 상태의 검증 전용 런 또는 오프라인 기록 |
| 명령 시간 이력 예 | A 0.5 s, purge 0.5 s, B 0.5 s, purge 0.5 s, 추가 배기 15 s; 17 s/cycle | A 0.25 s, 승인된 간격 0.10 s, A 0.25 s, 나머지 동일, 추가 배기 14.90 s; 17 s/cycle | 시동/재개 또는 초기 기판 상태 등 검증된 학습 창 밖 조건; 실험 승인 필요 |
| 반복 | 예시 100 cycle 및 독립 반복 런 | 동일 | 안전한 시험 계획에 따라 결정 |
| 공급 입력 | 명령, 실제 initial state, 면적, T/P, 밸브·펌프 이력 | 동일 | 동일 |
| 가스 예측 평가 | actual flow와 포집 도즈를 숨김 | actual flow와 포집 도즈를 숨김 | 정상 모델 통과 여부 |
| 성장 예측 평가 | 실측 유량을 외생 입력으로 허용, GPC/막 질량 봉인 | 동일 | 창 외 판정 |
| 배기 예측 평가 | 실제 출구 농도·총유량 및 벽/트랩 계측 봉인 | 동일 | 미확정 출력 처리 |

A의 총 명령 개방 시간 0.5 s가 같더라도 B의 실제 공급량이 같다고 가정하지 않는다. B는 타이밍 구조 변화를 통해 계측 지연·수송·상태 기억 효과를 확인하는 설계 예시이다. 실제 공정에서 split pulse가 승인되지 않으면 안전한 다른 설계로 대체하고 모델과 판정 계약을 결과 공개 전에 고정한다. 제안 시간 및 반복 수는 논문에서 독립 검증된 제조사 조건이 아니다. 근거: https://doi.org/10.1021/acs.iecr.2c04050 ; https://doi.org/10.1016/j.apsusc.2025.165604 ; https://doi.org/10.1093/bib/bbab387 .

훈련에는 별도 빈 챔버·tracer·정량 유량·포화 스윕·독립 막 계측을 사용한다. holdout은 사이클 랜덤 분할이 아니라 런 단위, 가능하면 병·컨디셔닝 주기 단위 분리. 모든 입력/출력의 실제 이력과 모델 버전을 봉인하고 모델 계수·시간 적분·창 판정·비용 분모를 고정한다. H-A/H-B/H-C의 실제 원시 입력 이력과 결과 파일: **not found**. 문헌을 이미 읽은 결과를 blind라고 표시하지 않는다.

### 6.3 판정 지표 및 사전 tolerance

| 관측량 | 오차 정의 | 단위와 분모 |
|---|---|---|
| 실제 도즈 | e_d,j=예측−포집 관측, pulse별 MAE | µmol/pulse, N=실측 펄스 수 |
| 배치 소비 | e_m,j=예측−병 순감소량 | mg/batch 또는 g/run |
| 퍼지/캐리어 | 적분 예측−actual 적분 | standard L/batch-cycle, 기준 상태 명시 |
| 성장 | e_g,j=예측−독립 두께 증가/사이클 수 | Å/cycle, N=독립 런 수 |
| 배기 파형 | 종별 mol/s 잔차 RMS 및 적분 차이, timing residual | mol/s, µmol/cycle, s |
| 원소 수지 | r_e=E_in−E_out−ΔE_product−ΔE_wall−ΔE_other | µmol atoms/batch-cycle, %는 해당 원소 실제 유입 분모 |
| 제품당 재료비 | 예측−실측 병 소비 기준 비용/N_good | 원/good wafer (N_good>0일 때) |

$$\mathrm{MAE}=\frac1N\sum_j|e_j|,\quad \mathrm{RMSE}=\sqrt{\frac1N\sum_j e_j^2},\quad \mathrm{bias}=\frac1N\sum_j e_j.$$

정규 표준화 잔차 r/√Var(r)는 센서간 상관을 포함한다. 시간적으로 상관된 파형 샘플 100개를 100개의 독립 실험으로 계산하지 않는다.

사전 허용오차의 선택(제안/유도):

- 구매 오류가 허용하는 금액 B_mat [원/batch]가 정해지면 화학종별 예산 B_i와 단가 p_i [원/kg]로 δ_m,i=B_i/p_i [kg/batch] 설정, Σ B_i≤B_mat.
- 막 두께 허용오차 δ_h [nm]를 N_cycle으로 나누어 δ_g [nm/cycle] 설정(균일한 평균 GPC를 검증하는 경우). 국소 맵과 불량은 별도 기준.
- 배기·퍼지 허용오차는 공장 사용 목적과 실제 물리적/환경 요구에 맞춰 별도 지정. 구매 오차 한계를 배출의 규격으로 사용 금지.
- 계측 분해능·교정과 예측 불확도를 포함하여 합격 판정이 현실적으로 가능한지 확인.

보수적 오차 등가성 판정 예: 독립 반복 런의 평균 오차 \bar e와 사전 결정된 오차 신뢰구간 [L_e,U_e]에 대해 허용 구간 [−δ,+δ] 내부에 신뢰구간 전체가 포함될 때만 동등성 PASS. 구간이 완전히 밖이면 FAIL; 나머지 INCONCLUSIVE. 이는 사전 허용오차를 정한 뒤 양측 오차 범위를 비교하는 제안이다. 계량·제품·배기에 서로 다른 δ를 사용하고 평균 오차 합격은 최대 편차 합격과 다르므로 필요할 경우 RMSE/최대오차도 별도 제한한다. 기초 JCGM 원칙은 일반 조사에서 이미 다뤘으므로 재논의하지 않는다(https://doi.org/10.59161/JCGM106-2012). 사용 목적과 위험에 따라 허용 기준을 다르게 두는 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

실제 제조사 δ_m, δ_g, δ_exhaust, 반복 표준편차, 원료 가격과 신규 holdout 결과는 **not found**. 값을 보지 않고 정하는 절차만 제안한다. 인접 분야 0.056%, 5%, ±15%를 ALD 합격 허용오차로 가져오는 것은 금지한다.

## 7. 운영 연구·경제학 — 물질 흐름 원가회계(MFCA)와 시뮬레이션 최적화

**관행/지침.** ISO 14051:2011의 물질 흐름 원가회계는 물리 단위와 비용을 대응시키며, ISO 14053:2021은 단계적 이행을 안내한다. https://www.iso.org/standard/50986.html ; https://www.iso.org/standard/73338.html . ISO 전문은 유료이며 공식 초록만 확인했다.

**제안.** 동일 batch의 원료 구매 감소량을 m_i^B0 [kg/batch], 단가 p_i [원/kg], good wafer 수 N_good라 하고 다음 장부를 독립 저장한다.

$$C_{\rm mat}=\sum_i p_i m_i^{B0},\quad C_{\rm total}=C_{\rm mat}+C_{\rm energy}+C_{\rm treatment}+C_{\rm clean}+C_{\rm rework}+C_{\rm time}.$$

$$K_{\rm good}=C_{\rm total}/N_{\rm good}\quad(N_{\rm good}>0).$$

각 C [원/batch], K_good [원/good wafer]. 구매 비용을 계량점에서 한 번 청구한 후 물질이 벽·배기로 흐를 때 원료 구매 비용을 다시 청구하지 않는다. 해당 처리비·재작업·추가 에너지는 별도 원가 항이다. 막에 편입된 제품 원소량과 전구체의 총 구매 질량의 차이는 화학적으로 필요한 리간드·부산물도 포함하므로 전부 절감 가능한 손실로 간주할 수 없다. 원가 배분 방식 및 실제 가격은 **not found**.

의사결정(제안): 검증된 운전창 W 안에서 레시피 u를 고르고

$$\min_{u\in W}\mathrm{E}[C_{\rm total}(u)]\quad\text{s.t. }\Pr(g_{\rm min}\le g(u)\le g_{\rm max},\ \text{기타 품질 제약})\ge 1-\alpha.$$

g [m/cycle 또는 Å/cycle] 단위를 통일; α는 허용 품질 위험으로 공정 책임자가 사전 지정. 실제 확률 모델 및 α 없이는 robust scenario별 결과만 표시하고 확률적 보증을 하지 않는다. 작은 모델로 여러 후보를 탐색하고 독립 평가에 합격한 모델 영역에서만 실제 권고에 반영한다. 방법 근거: MFCA https://www.iso.org/standard/73338.html ; 동적 UQ https://doi.org/10.1007/s10450-022-00361-z ; FDA 사용 목적 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

## 8. 공통 엔진과 TAKT에 반영할 작업 단위

아래는 구현 제안이며 저장소의 실제 소스 수정 또는 모델 실행은 하지 않았다.

| 단계 | 작업 | 출력 및 합격 기준 |
|---|---|---|
| A0 | 센서/유량 포트와 원시 타임스탬프 계약 | command/actual/calibrated 구분, 종·단위·기준 상태 |
| A1 | 실제 이벤트 구간 적분 및 거래 원장 | phase 경계에서 tick 분할, 동일 총 유입/유출의 수치 보존 |
| A2 | blank/tracer 기반 수송 계수 | μ,σ², 회수율, delay 및 불확도; 분리된 센서 응답 |
| A3 | 반응/벽/제품 모듈 | 원소 불변식 LS=0, 비음수 및 공동 재고 한계 |
| A4 | 데이터 정합화/잔차·식별성 | raw와 보정 추정 분리, unknown 구획, rank 및 원시 잔차 |
| A5 | 검증 프로파일과 replay | COU별 승인된 window, holdout ID·입력·오차·판정 기록 |
| A6 | 비용 및 후보 최적화 | 병 구매 비용 중복 금지, good wafer 분모, OOD이면 권고 보류 |

시뮬레이터의 큰 틱 안에 여러 ALD phase 이벤트가 들어오면, 해당 구간의 입력 적분을 이벤트 경계에서 나누고 작은 내부 스텝이나 해석적 업데이트를 적용한다. save/restore에는 공급선·챔버·벽/표면 재고 및 센서 내부상태, 단계 clock, 누적 적분기, 원가 거래 ID를 포함한다. 같은 입력 이력으로 분기 이전과 동일한 state를 얻는 시험 및 dt와 dt/2의 계산 검증을 물리 검증과 분리한다. 보존과 동역학의 근거 https://doi.org/10.1016/j.compchemeng.2024.108722 ; https://www.fda.gov/media/165775/download ; 검증 구분 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

## 9. 채택/보류와 조사 한계

- **확립:** 원소 보존, 단위 일관성, 실제 공급량의 적분, 독립 관측을 통한 비교. 신호 전달함수와 반응이 섞일 때 계수 불식별 가능(§4.2의 수학 반례).
- **관행/공식 지침:** 유량 계측 추적성, RTD 기반 추적 및 위험/사용 목적별 모델 신뢰성, 물리량–원가 연결. 각 산업의 기준을 ALD의 의무 규격으로 선언하지 않는다.
- **조건부 연구:** NIST 저유량 표준, DAC blank 시험, Ward–Pini의 불확도 및 2023/2026 ALD 복합 진단 사례. 조건 및 측정 정의가 서로 다르다.
- **미확정/논쟁:** 단일 RTD로 반응성 전구체까지 설명할 수 있는지, wall/wafer 반응 분해가 실험적으로 식별 가능한지, ML을 추가하면 좁은 검증창 밖 성능이 개선되는지, GPC가 포화해도 실제 화학반응이 완결되는지. 특히 마지막 가정에 대해서는 Choi et al.의 Ga₂O₃ 반례가 있으므로 GPC만으로 일반 판정하지 않는다(https://doi.org/10.1016/j.apsusc.2025.165604).
- **not found:** 대상 ALD 장비의 독립 계수·교정 불확도·운영창, 완전한 절대 gas delivery/exhaust trace와 GPC/벽 축적의 동시 원시자료, 신규 blind holdout, 제조사 허용오차, 절대 배출량 및 실제 가격. 이번 조사에서 구하지 못했다는 뜻이지 그런 자료가 존재하지 않는다는 증명은 아니다.

검색 범위: 2021–2026년 계측학, 탄소 포집·흡착, 화학공정 정합화, 제약 RTD 및 운영 데이터, 시스템 생물학 식별성, 전기화학 및 보존 ML, 원가회계·위험 기반 V&V 및 ALD 연결 논문. 공개 HTML 본문, 공식 기관 초록, DOI/출판사 preview 및 검색에서 확인 가능한 원문·표·그림 설명을 사용했다. FDA Q13 PDF는 본문 및 페이지 이미지를 확인했다. 일부 ScienceDirect 전문, MDPI 직접 열기 및 PMC 직접 열기는 제한/오류가 발생하여 해당 검색 인덱스의 공개 본문 발췌 및 기관 서지에서 확인 가능한 범위로 한정했다. ISO 전문과 논문의 raw 파일 다운로드/수치 재분석은 수행하지 않았다. 보존 상태식, 대조 실험, split-pulse H-A/B/C와 모델별 적합성 등급은 연구자가 제안한 선택이며, 실제 코딩·실험이나 양산 모델 합격 판정은 완료하지 않았다.

## 10. 최종 대응표 — 이 시각이 우리 사례에 바꾸는 것

| 변화 | 근거 URL |
|---|---|
| 01. command와 actual, 센서 동특성 및 화학종별 교정 분리 | https://doi.org/10.1016/j.flowmeasinst.2025.102831 ; https://www.nist.gov/publications/non-intrusive-analytic-temperature-model-rate-rise-based-gas-flow-standards |
| 02. blank/bypass와 독립 제품 측정으로 수송/반응 분리 | https://doi.org/10.1021/acs.iecr.2c04050 ; https://doi.org/10.1038/s41467-023-36880-8 |
| 03. cycle 사이 carry-over·RTD·시동/재개 상태 저장 | https://www.fda.gov/media/165775/download ; https://doi.org/10.1016/j.ijpharm.2021.121313 |
| 04. 원소 제약 정합화, raw와 추정 분리 | https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://doi.org/10.1016/j.compchemeng.2025.109319 |
| 05. rank/식별성 검토 및 독립 계수 실험 순서 고정 | https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.1007/s11538-025-01415-3 ; https://doi.org/10.1007/s10450-022-00361-z |
| 06. GPC 포화만으로 반응·배기를 확정하지 않음 | https://doi.org/10.3390/inorganics11120477 ; https://doi.org/10.1016/j.apsusc.2025.165604 |
| 07. ML은 반응량/계수만 보정, 물질 보존과 창 외 표시 강제 | https://doi.org/10.1016/j.cej.2024.149863 ; https://doi.org/10.1016/j.compchemeng.2024.108722 |
| 08. 구매·비제품·폐기·불량 비용을 물리 장부와 연결, 중복 청구 금지 | https://www.iso.org/standard/50986.html ; https://www.iso.org/standard/73338.html |
| 09. 데이터 라이브러리에 독립 런·교정·phase·관측 채널·원시 위치를 저장 | https://doi.org/10.1021/acs.iecr.2c04050 ; https://doi.org/10.1287/msom.2024.0860 |
| 10. 사용 목적별 검증 및 결과 보기 전 오차/위험 한계, 신규 split-pulse holdout | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.1016/j.apsusc.2025.165604 |
