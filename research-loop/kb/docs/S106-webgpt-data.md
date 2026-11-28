---
id: S106-webgpt-data
question_id: S106
domain: semiconductor-processes
source: webgpt-data
title: 기상 증착의 반응·수송 지배 영역과 전구체 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CVD 행의 공정 모델·실측 연결 한계
---
# S106 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S106 보완 연구보고서 — CVD 전구체 공급당 박막 성장: 재사용 가능한 검증 증거와 재현 패키지

조사일: 2026-11-29. 일반 채팅에서 웹 검색 및 원문 확인. Deep Research 미사용.

## 0. 조사 범위와 결론

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S106/webgpt.md (확인한 blob SHA: 0071ee31c828cb75995c36099b18d549a4a4660d)를 읽었다. 기존 문서에서 이미 정리한 UMD RTCVD의 온도–유량 원표(D1), Weerts의 LPCVD 미량저울/QMS 자료(D2), Holleman의 반응 경로 식별(D3), MIT의 직렬저항 식 및 회고적 분리검증 결과는 다시 전재하지 않는다. 본 보고서는 그 결과에 추가할 **공개 증거의 재사용 가능성**, 독립성, 라이선스, 정확한 데이터 위치, 재현 방법, 검증 실패 조건에만 집중한다.

결론은 CVD-M1(단일 전구체 기상 재고 + 표면반응/물질전달 직렬저항)을 첫 구현 대상으로 유지하되, 아래의 서로 다른 검증층을 별도 관리하자는 것이다.

| 층 | 추가 증거 | 검증되는 것 | 검증되지 않는 것 |
|---|---|---|---|
| 실측 외부 검증 | Zhou et al. 2024, 1,200장 배치 polysilicon LPCVD의 9개 위치 비교 | 실란 계열의 배치 위치별 평균 성장률 | 개별 공급 효율, 기기 불확도, 시간 응답 |
| 반례 및 식별 | Liu et al. 2024, SiC macrocavity 및 관형 반응기 | 기상 생성–표면 소모의 분리 식별과 비단조 공간 성장 | SiH₄→Si의 수치 계수 |
| 교차 온도·유량 | Dong et al. 2026, MTS/H₂의 5개 온도×2개 유량 | 온도·희석 의존성과 단조 성장 가정의 파손 | 순수 실란 장치의 k_s, k_m |
| 코드/재현 | ViennaPS/ViennaChem 2026 공개 아카이브; Cantera PFR 예제 | 화학종·표면상태 인터페이스, 기구 코드, 계산 결과 재현 | 독립 실측 성장률 또는 공장 정확도 |
| 반응기 수치 벤치마크 | Kleijn 2000 및 Sandia PLUG | 수치해석 간 비교 | 실제 설비 계측 검증 |
| 축약/최적화 데이터 | Dryad GaN-MOCVD, Mendeley CVD surrogate | CFD 결과 재현, 대리모델 검증 | 새로운 실험 정답 |

근거 URL: https://doi.org/10.3390/ma17235952 ; https://doi.org/10.1021/acs.iecr.4c02017 ; https://doi.org/10.1021/acsomega.6c00614 ; https://doi.org/10.48436/azegw-xq879 ; https://cantera.org/stable/examples/python/reactors/1D_pfr_surfchem.html ; https://doi.org/10.1016/S0040-6090(99)01060-3 ; https://doi.org/10.2172/204257 ; https://doi.org/10.5061/dryad.63821 ; https://doi.org/10.17632/9p8jb3zrnb.1 .

**가장 중요한 판단:** 공개 코드가 있다는 것과 실험에 의해 모형이 검증됐다는 것은 다른 상태다. 특히 이 조사에서 확인한 Cantera의 SiF₄/NH₃ 표면 기구는 한 온도에서의 예비 해석을 바탕으로 하며 활성화 에너지를 제공하지 않는다는 경고가 파일 자체에 있다. 반면 ViennaPS 재현 패키지는 실란 polysilicon 등 여러 공정을 한 표면 모델에서 계산할 수 있는 실질적인 코드·데이터 자산이다. 두 자료 모두 동일 공장의 계측 진실값을 대체하지 않는다. 출처: https://github.com/Cantera/cantera/blob/main/data/SiF4_NH3_mec.yaml ; https://researchdata.tuwien.ac.at/records/azegw-xq879 ; https://arxiv.org/abs/2611.03707 .

### 0.1 증거 등급과 가정

본 보고서에서 제안하는 분류: E = 실제 실험(논문 수치/그림), P = 실험으로부터 식별한 파라미터, N = 계산·수치 기준해, S = 계산의 대리모델, M = 재료 물성 참고값, T = 시험 코드/교육 코드, H = 실행하지 않은 검증 계획. P가 E와 다른 별도 원자료라는 뜻은 아니며, 어느 실험으로 적합했는지 provenance에 남긴다. 공개 접속 가능성, 재배포 라이선스, 기계가독성, 독립성, 계측 불확도, 실행 성공은 독립 필드다.

[가정] 첫 장치 프로파일은 기존 보고서가 선택한 열 CVD SiH₄→Si이다. SiC, SiBN, Si₃N₄, GaN, diamond는 같은 단위·보존 인터페이스의 시험 및 반례일 뿐 화학계수 공유 대상이 아니다. 실제 장치의 기준 상태, CAD 면 역할, 성장 양면 여부, 벽 성장, 공급 및 배출 시계열은 별도로 확보해야 한다. 공통 엔진의 시뮬레이션 시간과 가스 체류시간을 구분한다. 아래에 나오는 제조 조건은 공개 실험 재현을 위한 모델 입력 기록이지 설비 운전 절차가 아니다.

검색 범위: 학술 논문/기관 기술보고서, NASA NTRS, TU Wien Research Data/B2FIND, Dryad, Mendeley Data, Cantera 및 ViennaTools 공식 소스, NIST SRD, 관련 데이터 저장소·공개 경진대회 검색. 'not found'는 이번 조사에서 해당 증거를 확인하지 못했다는 뜻이다. 공개 데이터 파일을 직접 다운로드하여 실행하거나 실제 장비를 운전한 연구는 아니다.

## 1. 추가 공개 실측 자산 (a, c, d)

### 1.1 E04 — 배치 polysilicon LPCVD: 위치별 실측에 대한 외부 검증 후보

Jicheng Zhou, Jianyong Zhan, Bowen Lv, Yan Guo, Bingchun Jiang (2024), Deposition Contribution Rates and Simulation Model Refinement for Polysilicon Films Deposited by Large-Sized Tubular Low-Pressure Chemical Vapor Deposition Reactors, Materials 17(23), 5952. DOI https://doi.org/10.3390/ma17235952 . 원문 https://www.mdpi.com/1996-1944/17/23/5952 ; PDF https://www.mdpi.com/1996-1944/17/23/5952/pdf?version=1733387322 ; 공개 전문 대안 https://pmc.ncbi.nlm.nih.gov/articles/PMC11643910/ .

| 항목 | 확인 내용 | 위치 |
|---|---|---|
| 취득 | 논문 및 PDF 공개, DOI 경유 | 위 URL |
| 라이선스 | 논문 CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ ; 별도 COMSOL 파일/코드 재배포 라이선스: not found | 첫 페이지, Data Availability |
| 크기 | 논문 13쪽; 물리 장치 1,200장, Fig.3 비교 9개 위치군, 위치 측정 5점 평균 방법 | §2–3, Figs.1–3 |
| 형상 | 내경 420 mm 관형로, 182×182 mm² Si 웨이퍼, 두께 175 μm, 간극 2 mm | §2 |
| 입력 | 논문에서 설정한 5개 영역 온도 885,885,884,883,882 K; 순수 SiH₄ 590 sccm; 출구압 26 Pa; 증착 약 1,650 s | §2–3 |
| 측정 | n형 단결정 Si 위 poly-Si 두께의 타원편광 측정, 두께/시간으로 성장률 산출 | §3 |
| 원 실측 위치 | Fig.3의 실측 막대(논문 p.7), 그룹 기준 위치 1,120,240,481,600,720,961,1080,1200번째 | Fig.2–3 |
| 부가 수치 결과 | 저자 모델의 최대 오차 약 4%, 평균 약 1.5%; 압력·온도별 중간체 기여도는 계산값 | §3–4 |
| 원시 자료 | 개별 위치의 원 두께, 웨이퍼별 산포, MFC·온도 이력, 타원편광기 교정 불확도, COMSOL 실행 파일: not found | Data Availability: 논문에 포함, 문의 가능 |

위 표의 수치 근거: https://www.mdpi.com/1996-1944/17/23/5952/pdf?version=1733387322 . Fig.3은 장치 전체 웨이퍼의 독립 1,200개 성장률 표가 아니다. 실제 관측 단위는 보고된 샘플 위치군이다. 온도·압력 sweep(Figs.4–6 등)은 수치해석에 의해 생성한 것과 실측을 구분해야 한다. 저자의 적합·검증 오차를 우리 엔진의 오차로 옮기지 않는다.

**활용:** 기존 UMD 단일 웨이퍼 RTCVD와 다른 반응기이므로, 온도·유량 상수의 단순 이식을 하지 않고 배치 프로파일의 공간 고갈 검증 후보로 이용한다. Fig.3의 성장률은 약 0.10 nm/s 규모이며, 숫자 원표 대신 그림으로 제공된다(원본 PDF 그래프). 전체 9개 값의 재현용 수치화는 이 조사에서 실시하지 않았다. 기기 불확도와 독립 반복 실험 수를 확인하지 못했으므로 정량 합격을 선언할 수 없다.

#### 이 데이터에서 추가로 발견한 검산 항목: 성장면적과 전구체 공급량

[계산 예시, 관측값이 아님] 위 논문의 대표 성장률 0.10 nm/s를 모든 웨이퍼 한 면에 균일 적용한다고 가정해 본다. 치밀 Si 참조 밀도 2329 kg/m³ 및 몰 질량 0.0280855 kg/mol(https://pdg.lbl.gov/2022/AtomicNuclearProperties/HTML/silicon_Si.html ), 표준 기체 273.15 K, 101325 Pa의 이상기체를 임시 기준으로 선택한다.

$$
A_{\rm one}=1200(0.182)^2=39.7488\ {\rm m^2},
\quad F_{\rm SiH4}=590\frac{10^{-6}}{60}\frac{101325}{R(273.15)}
\simeq4.39\times10^{-4}\ {\rm mol/s}.
$$

$$
\dot N_{\rm Si,one}=\frac{\rho_f A_{\rm one}v_h}{M_f}
\simeq3.30\times10^{-4}\ {\rm mol/s},\qquad
\dot N_{\rm Si,one}/F_{\rm SiH4}\simeq0.75.
$$

같은 성장률이 양면 전체에 적용된다고 추가 가정하면 제품량만으로 비율이 약 1.50이 된다. 한 면 가정에서는 막 두께 증가가 약 165 nm(1,650 s×0.10 nm/s) 규모다. 이 계산은 논문이 보존법칙을 어겼다고 단정하는 것이 아니다. 실제 성장면적, 어느 면의 성장률인지, 실제 밀도, 모든 웨이퍼의 면적 가중 평균, 유량 기준 상태, 공급량 기록, 초기 기상 재고 등을 확인하기 전에는 위 가정이 옳은지 알 수 없다. **막 두께만 맞으면 공급 효율도 맞는다는 해석을 금지하는 수지 점검 사례**로 저장한다. 수치 입력 원출처: https://doi.org/10.3390/ma17235952 ; https://www.mdpi.com/1996-1944/17/23/5952/pdf?version=1733387322 . 면적·효율 계산은 이 보고서의 도출이다.

논문의 100 Pa 이하 및 860–900 K 조건에 관한 중간체 기여도 결론도 계산된 경로 분율이지 개별 기상 종의 실측 순증착률은 아니다. 저자 모델은 COMSOL 기반이며, 3D 상세 반응기 계산의 수렴·비용 문제를 보고했다. 이 자료는 M1의 조건부 단순화 근거로 삼되, 독립 k_m·k_s의 측정값으로 등록하지 않는다. https://doi.org/10.3390/ma17235952 .

### 1.2 E05/P05 — SiC의 별도 형상 실험에 의한 기상/표면 경로 식별

Hao-Chen Liu, Guan-Hong Chou, Bo-Sheng Lee, Yu-Hsun Cheng, Jhong-Ren Huang, Lu-Sheng Hong (2024), Stepwise Reaction for Chemical Vapor Deposition of Stoichiometric SiC Films Using Methyltrichlorosilane and Hydrogen as Reactants, Industrial & Engineering Chemistry Research 63(36), 15800–15808. DOI https://doi.org/10.1021/acs.iecr.4c02017 . PDF https://pubs.acs.org/doi/pdf/10.1021/acs.iecr.4c02017?download=true . 라이선스 CC BY 4.0(https://creativecommons.org/licenses/by/4.0/). 논문 9쪽; Fig.6 다섯 간극의 위치별 성장률, Fig.8 다섯 온도의 관축 성장률, Tables 1–2의 계수 표가 있다. 개별 관측 좌표 전체 CSV, 반복/오차 공분산, 실험 코드: not found.

이 연구가 특별히 유용한 이유는 실제로 두 종류의 형상에서 측정하여 동일한 반응 경로를 별도로 분석했기 때문이다. 단순 Arrhenius 적합보다 경로 식별에 더 좋은 시험 구조를 제공한다. 논문이 제안한 기상 중간체의 정확한 정체와 보편적 반응기구는 확정된 것이 아니며, 아래 계수는 직접 독립 분광 계측값이 아니라 두 형상의 성장 자료에 의한 모델 기반 식별값이다. 출처: 위 논문 §§2–3, Figs.6–10.

| 데이터/계측 | 원문 내용 | 재사용 시 주의 |
|---|---|---|
| T | 온도제어 열전대, Fig.1c의 축방향 온도 분포, 1273±10 K의 균일 영역 예시 | ±10 K는 공간 온도 변화의 표현이며 센서 표준불확도와 같지 않음 |
| P | 12.6 Torr, 절대 정전용량식 마노미터 | 교정 불확도 not found |
| 유량 | 22 mm 내경, 1273 K 대표 조건 MTS/H₂/Ar 각각 2.6/17.0/33.4 sccm; 균일 영역 체류시간 0.5 s를 맞추도록 유량 조정 | MTS는 버블러를 사용하므로 carrier 유량과 실제 증기 유량을 구분; 모든 온도의 실측 MFC 이력 not found |
| 두께 | Si strip, 단면 SEM, Fig.2의 대표 50분 증착; Fig.6은 1273 K, 60분 | SEM 길이 교정 및 표준불확도 not found; Fig.8 모든 곡선의 노출시간을 임의로 50분으로 대체하지 않음 |
| 조성 | XPS, XRD, Raman, Fig.5의 C/Si 공간/온도 의존 | 조성의 오차막대를 두께 오차로 이용 금지 |
| 형상 | Fig.6 cavity 폭 50,80,100,160,280 μm; Fig.8 관 내경 22 mm | feature scale과 챔버 scale의 입력을 구분 |

출처: https://pubs.acs.org/doi/pdf/10.1021/acs.iecr.4c02017?download=true ; https://doi.org/10.1021/acs.iecr.4c02017 .

#### 별도 형상에서 식별 가능한 물리량

기호의 충돌을 막기 위해 본 보고서는 원문의 기상 반응 k_g1을 k_r, 물질전달계수는 k_m으로 구별한다. 관형 모델에서 t는 가스 parcel의 반응시간/체류시간 [s]이다. 원문의 Eqs.8–11과 Figs.8–10에 따른 근사(직접 표면 경로 무시, 중간체 기여 우세):

$$
\frac{dC_P}{dt}=-k_r C_P,\qquad
\frac{dC_I}{dt}=k_r C_P-\lambda_I C_I,\quad
\lambda_I=(S/V)k_{s,I}.
$$

$$
C_I(t)=C_{P,0}\frac{k_r}{\lambda_I-k_r}
(e^{-k_rt}-e^{-\lambda_I t}),\qquad
v_h(t)=\bar V_f k_{s,I} C_I(t).
$$

C_P,C_I: MTS와 유효 중간체 농도 [mol/m³]; k_r [1/s]; k_s,I [m/s]; S/V [1/m]; λ_I [1/s]; \bar V_f [m³/mol]은 중간체 1 mol의 표면소모로 생성되는 막의 체적(정확한 양론 및 밀도를 포함); v_h [m/s]. 원통 전체 표면이 작용한다는 근사에서는 S/V=4/d, d는 내경 [m]. 별도 제품/벽면을 가진 우리 모델에서는 각각의 면적을 분리한다. λ_I=k_r일 때는 극한 C_I=C_P,0 k_r t exp(−k_rt)를 구현한다. 이 식은 **Liu 논문의 가스 반응시간을 기준으로 한 공간 성장 곡선**이지 웨이퍼 노출시간 자체에 대한 transient 실험값이 아니다.

동일 논문 macrocavity의 Eqs.4–7:

$$
D_P(\phi_P/L)^2=k_r+(2/W)k_{s,P},\qquad
D_I(\phi_I/L)^2=(2/W)k_{s,I}.
$$

D_P,D_I [m²/s]는 확산계수, L [m]은 중심–입구 확산길이, W [m]는 cavity 간극, φ_P,φ_I는 무차원 식별 파라미터. 따라서 간극을 변화시키면 기상 반응과 표면 소모의 절편·기울기를 구별할 수 있다. D가 독립적으로 확정돼야 계수의 해석도 확정적이다. 이 자료의 D 직접 측정 불확도 및 계수 공분산: not found. 출처 https://doi.org/10.1021/acs.iecr.4c02017 ; PDF pp.15803–15806.

| 구분 | 조건/원표 | k_r [s⁻¹] | k_s,P 또는 k_s,I [m/s] | apparent sticking(무차원) |
|---|---|---:|---:|---:|
| macrocavity 기상 | 1273 K, Fig.7a | 4.23 | — | — |
| macrocavity 직접 MTS | 1273 K, Fig.7a | — | 2.12×10⁻⁴ | 2.1×10⁻⁶ |
| macrocavity 중간체 | 1273 K, Fig.7b | — | 0.12 | 약 10⁻³ |
| 관형 중간체 | 1223–1323 K, Table 2 | 1.22–9.12 | 0.066–0.111 | 5.5×10⁻⁴–8.9×10⁻⁴ |
| 관형 중간체 대표 비교 | 1273 K, Table 2 | 4.68 | 0.086 | 7.1×10⁻⁴ |

위 표는 원문의 적합계수 숫자/범위를 단위와 함께 발췌한 것이며 동일 기구의 독립 직접측정 범위를 뜻하지 않는다. 원표: https://pubs.acs.org/doi/pdf/10.1021/acs.iecr.4c02017?download=true (Table 2, Fig.7). 기상 반응 속도 계수의 4.23과 4.68은 서로 다른 형상 분석에서 나온 값이다. 중간체 sticking 값도 모델 유도량이다. k_r [s⁻¹]를 k_m [m/s]로 등록하는 오류를 단위 스키마에서 막는다.

**활용 및 파손 시험:** Fig.8에서 성장률이 유동방향으로 증가한 뒤 감소한다. 입구에서 단일 원료가 소모되기만 하는, 균일 온도·균일 형상의 일차 전달 모델은 이런 형상을 일반적으로 설명하지 못한다. 최소 한 개의 유효 중간체 상태 또는 다른 검증된 공간 기구가 필요하다는 반례다. SiH₄→Si와 MTS→SiC 사이에 숫자 계수 전이는 금지한다. https://doi.org/10.1021/acs.iecr.4c02017 .

### 1.3 E06 — 다중 온도 및 다중 전구체 유량의 SiC 실측

Peng Dong, Fugang Qi, Tinghua Cao, Qingzhi Ma, Pan Gao, Yunzhou Xue, Shaolong He (2026), Thermodynamics, Kinetics, and Microstructure of SiC by Chemical Vapor Deposition from the MTS-H2 System, ACS Omega 11(20), 29858–29867. DOI https://doi.org/10.1021/acsomega.6c00614 ; 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13216975/ ; 출판사 https://pubs.acs.org/doi/10.1021/acsomega.6c00614 .

| 항목 | 재현에 필요한 내용 |
|---|---|
| 라이선스 | CC BY-NC-ND 4.0 논문, https://creativecommons.org/licenses/by-nc-nd/4.0/ . 상업 엔진에 그림/가공된 자료 재배포 권한이 자동으로 주어지지 않는다. 별도 데이터 라이선스 not found. |
| 입력 | 온도 1503.15,1523.15,1543.15,1603.15,1633.15 K; MTS 0.93 또는 1.38 slm, H₂ 14 slm, Ar 1 slm; α=H₂/MTS 약 15 또는 10 |
| 크기 | 온도 수준 5, 전구체 유량 2 수준의 곡선, 10 조합에 해당하는 설계(독립 반복 wafer 수 not found) |
| 형상 | 수평형 CVD, 흑연 기판, 저자 보고 조건의 총압 16 kPa |
| 관측 | 두께 증가/증착시간; Fig.7의 두 α에 대한 Arrhenius 곡선과 Table 1의 구간별 겉보기 활성화 에너지 |
| 취득 | DOI의 논문 및 공개 전문; supporting information은 부식 후 SEM 자료로 설명되어 있으며 성장률 원시 CSV not found |
| 계측 | flowmeter로 유량 설정, 안정화 후 전구체 유입; SEM, XRD 등 특성 확인. 실제 온도/유량 이력, 기기 교정값, 두께 표준불확도, 면적 가중치 not found |

수치 및 라이선스 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC13216975/ ; https://pubs.acs.org/doi/10.1021/acsomega.6c00614 .

보고된 겉보기 활성화 에너지(반응 지배로 해석한 구간)는 111.41 및 172.02 kJ/mol(α 15 및 10). 다른 구간의 겉보기 E는 12.64–40.99 kJ/mol 및 음의 E 약 −147~−124 kJ/mol을 포함한다. 원자료: Table 1, https://doi.org/10.1021/acsomega.6c00614 . 이들은 독립 k_s나 k_m 값이 아니며, 실험 성장률의 구간별 적합 기울기이다. 논문의 기구 구분은 저자 해석으로 기록한다. 실제 고온에서 성장률이 다시 감소하는 구간은 일정 양의 E를 가진 M1을 무한 외삽할 수 없다는 도전 사례로 사용한다. 원 그래프의 점별 수치 및 측정 불확도는 이번 조사에서 확보하지 못했다. 논문을 직접 open할 때 접근 제한이 있어 검색 인덱스에 제공된 본문·표·출판사 서지의 교차 확인에 한정했다. 그림 digitization 및 데이터 복제 권한 확인을 하지 않았다.

### 1.4 E07 — 전구체 유량을 늘렸을 때 오히려 성장 저하: 별도 재료 반례

Jianping Li, Hailong Qin, Yongsheng Liu, Fang Ye, Zan Li, Laifei Cheng, Litong Zhang (2017), Effect of the SiCl4 Flow Rate on SiBN Deposition Kinetics in SiCl4-BCl3-NH3-H2-Ar Environment, Materials 10(6), 627. DOI https://doi.org/10.3390/ma10060627 ; 원문 https://www.mdpi.com/1996-1944/10/6/627 ; 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC5553535/ .

- 취득: 공개 논문, Table 1 입력, Fig.1 성장률 및 질량 증가율, Table 2 조성. 논문은 10쪽이며 3개 SiCl₄ 유량 조건. 논문의 명시적 재배포 라이선스는 이번 열람 범위에서 not found; 별도 원시 데이터 라이선스와 CSV도 not found.
- 조건: 900 °C, 1 kPa, 7 h, SiCl₄ 10/20/30 mL/min, 탄소직물. SEM 단면 10개 위치 평균. 성장률이 중간 유량에서 최대라는 관측과 유량을 더 높였을 때 저하가 있다. 본문은 10 및 20 mL/min에서 평균 두께 약 10 및 50 μm를 기술한다. 출처: 위 원문 §§2–3 및 Table 1, Fig.1.
- 공급량 증가와 성장량 증가가 항상 일치하지 않는 반례다. 저자가 제안한 기상 핵생성과 반응물 경쟁은 기구 해석이며 그 경로별 직접 정량 검증은 not found. SEM 공간 산포의 원시 기록, 기기 교정, 반복 시료 오차 및 실제 전구체 유량 이력 not found. 버블러 유량 환산은 직접 유량계로 관측한 SiCl₄ 유량과 동일시하지 않는다. 정량 공급 효율 검증에는 기판 전체 유효 표면적과 막 조성이 필요하므로 사용하지 않는다.
- 현 프로젝트에서 이용할 것은 negative test: 여러 원료, 경쟁 반응 또는 입자 손실을 가진 프로파일을 단일 제한종 모델로 무조건 승격하지 않는지 확인한다.

### 1.5 E08 — NASA의 실란 CVD 실험/계산 보고서 (접근 제한 후보)

S.A. Gokoglu, M. Kuczmarski, L. Veitch, P. Tsui, A. Chait (1990), A numerical and experimental analysis of reactor performance and deposition rates for CVD on monofilaments, International Conference on Chemical Vapor Deposition, NASA-TM-103631. NTRS https://ntrs.nasa.gov/citations/19910005187 ; 다운로드 https://ntrs.nasa.gov/api/citations/19910005187/downloads/19910005187.pdf .

NTRS 기록에서 섬유 및 석영벽의 실제 평형 온도 프로파일과 실란 증착률 비교가 존재함을 확인했다. 미국 정부 저작물, public use permitted로 표시된다. 파일은 공개 목록에 있지만 본 조사에서는 PDF 요청이 403으로 실패했다. 정확한 데이터 포인트 수, 페이지 수, 그림 번호, 계측 불확도 및 실험 유량 범위: not found. 원문 수치를 확보하지 않았으므로 데이터셋 후보 목록에만 등록한다. 형상이 웨이퍼가 아니므로 실란 화학계의 외부 반례/축방향 모델 검증에만 적합하고 웨이퍼 제품 수지의 직접 검증에는 부적합하다.

## 2. 실행 가능한 오픈소스 및 재현 패키지 (b, c)

### 2.1 N01/T01 — ViennaPS / ViennaChem 연구 재현 아카이브: 최고 우선순위

Lado Filipovic, Tobias Reiter, Philipp Haslhofer (2026), Surface chemistry as data for level-set simulation of etching and deposition, arXiv:2611.03707 (preprint, 저널 게재 확정 not found). https://arxiv.org/abs/2611.03707 . 연구 데이터 DOI https://doi.org/10.48436/azegw-xq879 ; 저장소 https://researchdata.tuwien.ac.at/records/azegw-xq879 ; 상세 메타데이터 https://b2find.eudat.eu/dataset/596464a6-8487-581c-977d-ef637054dcc1 .

이 아카이브가 추가적인 일반 CVD 이론 문헌보다 우선인 이유: 반응식 파일→표면상태 방정식→수치 실행→저장된 형상/로그→논문 그림이라는 검산 경로를 공개한다. 실제 산업 공정에서 독립 측정한 공급 효율 자료라는 뜻은 아니다.

| 파일 | 게시 크기 | 역할 |
|---|---:|---|
| README.md | 6.0 KiB | 환경 및 설명 |
| ViennaPS.zip | 601.4 KiB | ViennaPS 소스 snapshot, branch cpc-deposit, commit 1a2dabde |
| ViennaChem.zip | 73.4 KiB | 반응 파일 컴파일러 및 Python 평가기, commit 6d64b40 |
| reproduce.zip | 1.7 MiB | run_simulations.sh, REPRODUCE.md, figure/number 스크립트 및 저장 그림 데이터 |
| runs.zip | 9.2 MiB | 저장 simulation output, 시작/중간/종료 VTP와 로그, 일부 VTU |
| 합계 | 11.6 MiB | 저장소 게시 값(반올림) |

위 표와 아래 실행 조건·라이선스 근거: https://researchdata.tuwien.ac.at/records/azegw-xq879 ; https://b2find.eudat.eu/dataset/596464a6-8487-581c-977d-ef637054dcc1 .

라이선스는 단일하지 않다. ViennaPS GPL-3.0-only, ViennaChem 및 재현 실행 스크립트 GPL-3.0-or-later, 저장 결과·그림 데이터·로그 및 지정 문서 CC BY 4.0. 정확한 파일별 조건은 아카이브의 README/LICENSE.md를 확인한다. 공개 저장소의 현재 최신 버전과 보존 snapshot을 섞지 않는다. 라이선스 원문: https://opensource.org/license/gpl-3-0 ; https://spdx.org/licenses/GPL-3.0-or-later ; https://creativecommons.org/licenses/by/4.0/ . 기존 폐쇄형/상용 엔진에의 코드 통합은 라이선스 검토 후 결정하고, 저장 결과만 별도 비교하거나 외부 실행 어댑터부터 검토한다. 실행 프로세스를 분리한다는 사실만으로 GPL 의무가 모두 사라진다고 가정하지 않는다.

공개 데이터 설명에 따르면 여덟 화학계가 대상이다. 이 중 실란 polysilicon, Si/SiGe selective epitaxy, diamond, GaAs MOCVD, 그리고 비교용 sputter/etch/ALD 사례를 포함한다. CMake, C++20, VTK 9, Embree 4, 선택적 CUDA, Python NumPy/Matplotlib/PyYAML/SymPy가 필요하고 의존 버전은 README에 기재되어 있다. 저장된 결과로 그림을 다시 생성할 수 있으며 일부 verification 그림에는 실행 프로그램이 추가로 필요하다. 확률 ray tracer라서 재실행마다 결과가 달라질 수 있고, 논문이 명시한 일부 값은 3회 평균이다. 전체 계산에 laptop GPU 기준 수 시간이 소요된다는 메타데이터 설명은 있으나 우리 하드웨어에서의 시간은 not found. 출처: 위 B2FIND 데이터 설명.

[재현 제안] 버전 고정 → 저장소가 게시한 파일별 체크섬 비교 → 한 폴더에 압축 해제 → REPRODUCE.md 기준 빌드 → 우선 저장 runs와 figure 스크립트를 이용해 그래프 재생성 → 실란 case만 재실행 → 시간 및 시드 기록 → 표면 플럭스/면적/높이 적분 비교. 논문의 재현 패키지 파일을 직접 다운로드하거나 실행하지 않았으므로 실제 재현 성공은 아직 not found.

원래 라이브러리: Tobias Reiter, Lado Filipovic (2025), ViennaPS: A flexible framework for semiconductor process simulation, SoftwareX 32, 102453, https://doi.org/10.1016/j.softx.2025.102453 . 소스 https://github.com/ViennaTools/ViennaPS ; 문서 https://viennatools.github.io/ViennaPS/ ; chemistry compiler https://github.com/ViennaTools/ViennaChem . 공식 문서에 따르면 ViennaPS v4.3.0 이전은 MIT, 이후 GPL-3.0이다. 최신 패키지와 이전 MIT 버전의 기능 동등성 및 재현 패키지와의 호환성은 not found. 따라서 단순히 구 버전 MIT를 가져와 최신 화학 모델까지 MIT로 사용할 수 있다고 주장하지 않는다.

검증되는 범위: 동일 기구에서 표면 site balance, geometry/topography update, 플럭스에 대한 성장면 이동 및 재현성을 비교할 수 있다. 2026 preprint의 손으로 작성된 모델과의 일치 결과는 주로 코드 수준 확인이며, 그 일치 자릿수를 공장 실측 오차로 보지 않는다. 레이 추적의 feature-scale 입사 플럭스와 반응기 MFC의 inlet 몰유량은 서로 다른 변수다. wafer-scale 공급효율은 기체 수송·반응기 경계와 연결해야 한다. 출처 https://arxiv.org/abs/2611.03707 ; https://viennatools.github.io/ViennaPS/ .

### 2.2 N02/T02 — Cantera: 기상/표면 chemistry의 독립 실행 비교기

Cantera 공식 예제(3.2 문서): https://cantera.org/stable/examples/python/reactors/1D_pfr_surfchem.html . 소스 기구 https://github.com/Cantera/cantera/blob/main/data/SiF4_NH3_mec.yaml . 라이선스: Cantera BSD-3-Clause, https://cantera.org/community.html . 설치 및 예제 취득: Cantera의 문서에 첨부된 Python 소스와 mechanism YAML을 이용하고, 사용 release의 SHA와 실제 라이선스/제3자 고지를 고정한다. 참고 원문: R.S. Larson (1996), PLUG: A FORTRAN program for the analysis of PLUG flow reactors with gas-phase and surface chemistry, Sandia Report SAND-96-8211, https://doi.org/10.2172/204257 ; M.E. Coltrin, R.J. Kee, F.M. Rupley (1991), Surface CHEMKIN Version 4.0, Sandia Report SAND-90-8003B, https://doi.org/10.2172/6128661 .

| 항목 | 구체적인 내용 |
|---|---|
| 자산 크기 | SiF4_NH3_mec.yaml은 GitHub 표시 539줄, 16.9 KB(main 열람 시점); Python 예제 1개, 저장 결과 독립 CSV 개수 not found |
| 입력 | 1713 K, 2 Torr, 입구 mole fraction SiF₄ 0.1427 / NH₃ 0.8573 |
| 구조 | 정상 1D 원통형 plug-flow, 일정 온도, 마찰 압력강하 없음 |
| 출력 | 길이 방향 gas composition, 표면 피복, Si/N deposition flux(kmol/m²/s), 온도·유동 등 |
| 파손/결함 | PLUG 원보고서와 압력강하 미포함 등 차이가 있으며, YAML 작성자 주석은 표면 반응 6단계가 한 온도에서의 예비 분석으로 활성화 에너지가 없음을 명시 |
| 판정 | solver-to-solver 비교에 사용; 독립 CVD kinetics DB로 등록 금지 |

근거: https://cantera.org/stable/examples/python/reactors/1D_pfr_surfchem.html ; https://github.com/Cantera/cantera/blob/main/data/SiF4_NH3_mec.yaml .

Si₃N₄의 총괄 화학양론으로 3 SiF₄+4 NH₃→Si₃N₄+12 HF. Cantera 예제는 Si 및 N bulk species의 개별 플럭스를 출력하므로 제품막 화학양론 점검을 별도로 한다. $J_{\rm Si}$, $J_{\rm N}$을 mol/(m²·s)로 변환하면 화학양론적인 경우 $J_f=J_{\rm Si}/3=J_{\rm N}/4$이다. 불일치 시 강제로 같은 성장률로 평균하지 않고 조성/모델 오류를 기록한다. Cantera kmol 단위에서 mol 단위로의 계수는 1000이다. 식은 화학양론에 따른 이 보고서 도출이며, 기구 출처는 위 YAML이다.

추가 예제: Growth of diamond film using CVD, https://cantera.org/stable/examples/python/kinetics/diamond_cvd.html . 하나의 고정 온도와 CH₃ 조건에서 H의 표면 농도를 변화시키며 coverage와 성장률을 계산하여 diamond.csv를 생성한다. gas composition은 고정하며 표면 피복만 풀므로 챔버 고갈과 공급 효율을 검증할 수 없다. mechanism diamond.yaml은 패키지에서 얻고 정확한 원파일 크기 및 별도의 실험 원표는 not found. 두 예제 모두 실행하지 않았고 버그 목록 전체를 감사하지 않았다.

### 2.3 N03 — 공식 CVD 수치 기준해: Kleijn / SPIN

Chris R. Kleijn (2000), Computational modeling of transport phenomena and detailed chemistry in chemical vapor deposition – a benchmark solution, Thin Solid Films 365(2), 294–306. https://doi.org/10.1016/S0040-6090(99)01060-3 ; https://www.sciencedirect.com/science/article/pii/S0040609099010603 .

실란 기반 회전 원판/정체점 반응기의 대기압 Si epitaxy에 대한 2D 다종 수송 및 상세 화학 계산과 축 대칭 위치에서 Sandia 1D SPIN 비교를 제공하는 논문이다. 13쪽(페이지 범위 계산)이며, 벤치마크의 핵심은 속도·온도·농도·증착률 분포 비교이다. 저자는 당시 CVD CFD의 화학 stiffness 및 코드 간 농도 차이를 문제로 지적했다. 단, 이번 조사에서 출판사 전체 논문 open은 403이고 공개 원본 벤치마크 입력 deck, SPIN/CVDMODEL 코드의 재사용 라이선스 및 raw 결과 파일은 not found. 따라서 초록/서지 및 인덱스에 확인된 범위만 기록한다.

우리가 할 일은 일반 조사에 포함된 Delft의 축약 확산 상관을 곧바로 동일 장치의 실측값으로 사용하지 않고, 실제 원문 벤치마크 조건을 확보한 후 동일 형상에서 k_m 계산을 비교하는 것이다. 벤치마크의 수치해 일치는 물리 실험 합격과 구분한다. 기존 보고서의 Delft 자료 https://diamhomes.ewi.tudelft.nl/~kvuik/papers/Vel06cVK.pdf 와 관련 있지만, 이번 항목은 별도의 2000년 benchmark solution이다.

### 2.4 N04 — OpenFOAM 기반 SiC 반응기 축약 논문: 소스 공개 여부에 주의

2023년 논문 CFD simulation of CVD reactors in the CH3SiCl3(MTS)/H2 system using a two-step MTS decomposition and one-step SiC growth models. PubMed https://pubmed.ncbi.nlm.nih.gov/37089368/ ; 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10119579/ . 저자명·정확한 저널 서지의 이번 검색 화면에서 독립 확인: not found. 제목과 PMID로 식별한다.

기상 MTS 분해와 SiC 표면 성장을 나누어 적합·검증하고 OpenFOAM v2006 기반 사내 수정 reactingFoam을 사용했다. 연구가 공개 논문이라고 수정 solver가 오픈소스라는 뜻은 아니다. 수정 소스, 설치 가능한 deck, 직접 다운로드 raw 파일, 데이터/수정 소스 라이선스와 파일 크기는 not found. 공개 본문의 §§3–4와 Figs.19–20, 원 실험 조건을 참조한다.

예시로 논문은 MTS 분해 모델의 적용 조건을 1100–1350 K, H₂/MTS 2.65–14, 101325 Pa로 제시하고 다른 압력에서는 frequency factor를 다시 검토해야 한다고 기술한다. SiC 성장계수는 기판/형상/조건에 의존하며, Fukushima 실험에 맞춘 별도 경험식이다. 이는 논문 모델의 한정된 재현 창이지 본 엔진의 검증 범위가 아니다. 원출처: https://pubmed.ncbi.nlm.nih.gov/37089368/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10119579/ .

이 사례에서 얻는 아키텍처 기준은 MTS gas decomposition과 film deposition에 대한 적합 데이터 ID를 서로 분리하는 것이다. 조건별 재적합이 필요한 모델을 하나의 범용 계수 세트로 선언하지 않는다. 독립 계측 기반의 3단계 모델 검증 전체를 수행할 수 있는 파일 세트는 이번 조사에서 not found.

## 3. 다운로드 가능한 계산 데이터 및 참고 DB (실측으로 오인하지 않기)

### 3.1 S01 — Dryad GaN-MOCVD

Jian Li, Ze-yuan Fei, Yi-feng Xu et al. (2018), Study on the optimization of the deposition rate of planetary GaN-MOCVD films based on CFD simulation and the corresponding surface model, Royal Society Open Science, https://doi.org/10.1098/rsos.171757 . 데이터 DOI https://doi.org/10.5061/dryad.63821 ; https://datadryad.org/dataset/doi%3A10.5061/dryad.63821 .

- 취득: Dryad Jan 16 2018 버전, s-1.docx, 3.90 MB, 전체 다운로드 또는 개별 파일. Table S1은 8개 RSM/CFD 비교, Figures S1–S3는 온도 프로파일, S3–S15는 Ga 함유 질량분율 프로파일로 데이터 설명에 기재되어 있다. 겹치는 S3 번호는 메타데이터 표현을 그대로 기록하며 실제 DOCX 내용을 열어 대조하지 못했다.
- 규모: 일곱 개 6-inch wafer를 포함한 행성형 reactor 계산. 실제 측정 반복 수가 아니다.
- 라이선스: 해당 record의 상세 라이선스 필드를 직접 확인하지 못해 not found. Dryad 일반 정책만으로 해당 파일의 제3자 권리를 확정하지 않는다.
- 검증 범위: 회전 조건 변화에 따른 유동/온도/반응기 공간 예측의 비교와 RSM의 계산 재현. 독립 wafer 실측 및 실제 공급 몰수/성장 질량 검증에는 불충분하다. raw solver input, 논문 전체 실측값, 오차 공분산 및 instrument uncertainty: not found.
- 출처: 위 Dryad 메타데이터 및 논문 DOI. 원 데이터 파일을 다운로드하거나 실행하지 않았다.

### 3.2 S02 — Mendeley CVD surrogate

Raja S (2025-06-25), Surrogate Model-Assisted Machine Learning Optimization of Chemical Vapor Deposition for Enhanced Film Deposition Rate and Uniformity, Mendeley Data v1. https://doi.org/10.17632/9p8jb3zrnb.1 ; https://data.mendeley.com/datasets/9p8jb3zrnb/1 .

이 데이터는 vertical CVD reactor CFD에서 유도한 test case에 대해 학습된 XGBoost의 예측을 저장했다고 데이터 제작자가 설명한다. 입력은 susceptor temperature, inlet gas velocity이고 출력은 예측 deposition rate와 uniformity 및 최적화 자료이다. 공개 다운로드는 페이지의 Download All. CC BY 4.0, CSV/Excel 형식이라고 명시. 정확한 파일 개수·크기·행 수, 원 CFD 파일, 동일 조건의 계측값 및 모델 코드/학습 seed는 페이지에 표시되지 않아 not found. 별도 심사 학술 논문 서지 또한 not found.

용도는 빠른 대리모델 구현과 제약 최적화 파이프라인의 입출력·속도 비교뿐이다. CFD→XGBoost→다항 surrogate라는 여러 층의 근사 오차가 들어간다. 같은 CFD를 학습·시험한 정답을 사용해 물리 정확도 통과를 주장하지 않는다. 정확도 지표 정의와 train/test split을 파일 확인 후 확정한다. 출처: 위 Mendeley record의 Description 및 Licence.

### 3.3 M01 — NIST Chemistry WebBook: 물성의 독립 출처

NIST Standard Reference Database 69, https://doi.org/10.18434/T4D303 ; https://webbook.nist.gov/chemistry/ . 실란의 개별 레코드: https://webbook.nist.gov/cgi/cbook.cgi?ID=C7803625&Mask=1 . 안내 https://webbook.nist.gov/chemistry/guide/ . 데이터베이스 소개에는 7,000개 이상의 화합물 열화학 자료와 8,000개 이상의 반응 열화학 자료가 설명되어 있다(https://webbook.nist.gov/index.html.en-us.en).

실란 몰질량 32.1173 g/mol, 표준 생성 엔탈피 34.31 kJ/mol(Chase, 1998 review)을 해당 페이지에서 확인할 수 있다. 온도·단위·표준 상태와 원 reference를 함께 저장한다. 기상 열용량/열화학 및 일부 분광·질량분석 자료가 공급/화학종 모델의 독립 입력 근거가 될 수 있으나, NIST의 열역학 데이터가 CVD 순증착 k_s, 유동 형상의 k_m 또는 실제 surface temperature를 제공하는 것은 아니다. 데이터 컴파일 저작권 표시가 있으며 전체 DB를 오픈 라이선스로 복제할 수 있다고 가정하지 않는다. 해당 레코드의 대량 재배포 허용 범위, 동일 CVD 장치의 실측 binary diffusivity 및 불확도는 not found. 출처: 위 NIST 개별 레코드와 가이드.

### 3.4 경진대회 및 직접 machine-readable 실측의 탐색 결과

공개 CVD 경쟁 데이터/benchmark competition 중 입력 T_s(t), p_P(t), F_P(t), 웨이퍼 면적/밀도와 독립 실측 성장률/효율 및 사전 허용오차를 동시에 제공하는 공식 challenge: not found.

Zenodo의 실제 반도체 금속막 virtual metrology 후보(https://zenodo.org/records/23442538 )는 AlCu 및 WTi PVD 자료로 설명된다. 증착이라는 이름은 같아도 CVD 공급–표면 반응 검증에 사용할 수 없다. 크기·라이선스는 이 조사에서 추가 확인하지 않았고 직접 관련 자산 목록에서 제외한다. CVD 관련 데이터 검색에 뜨는 PVD, ALD, PECVD, graphene 품질/성공 여부 데이터를 모두 열 CVD 성장률 실측이라고 분류하면 안 된다.

검색한 문구 예시: chemical vapor deposition growth rate dataset temperature flow precursor deposition open data; CVD deposition thickness virtual metrology open dataset competition; site:zenodo.org CVD deposition rate experimental dataset; CVD benchmark open source CFD. 저장소와 원문에서 명시적으로 제공되지 않은 원시 계측 uncertainty와 라이선스는 추정하지 않았다.

## 4. 검증 데이터 인터페이스와 수식: 모델을 교체해도 공통 유지 (a, b)

기존 M1의 직렬저항은 유지한다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S106/webgpt.md). 이번에는 여러 공개 코드와 측정 자산 사이의 단위 및 보존 검증에 필요한 최소 인터페이스를 명확히 한다.

$$
J=k_{\rm eff}C_b,\quad k_{\rm eff}=\frac{k_m k_s}{k_m+k_s},
\quad k_s=A_s\exp[-E_s/(RT_s)],
\quad C_b=p_{P,b}/(RT_g).
$$

J [mol/(m²·s)]는 순소비 전구체 몰 플럭스, k_m과 k_s,A_s [m/s], E_s [J/mol], T_s,T_g [K], p_P,b [Pa]는 성장면 외측 국소 전구체 분압, C_b [mol/m³], R [J/(mol·K)]. 기상 반응 속도계수 k_r [s⁻¹]는 별도 필드다. 직렬저항의 참고 근거 https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf ; 별도 기상 경로의 실험 식별 https://doi.org/10.1021/acs.iecr.4c02017 .

### 4.1 단위 공급량 대비 막 생성량

$$
N_{P,\rm in}=\sum_k F_{P,k}\Delta t_k,\quad
N_{f,w}=\frac{\rho_f}{M_f}\sum_j A_j\Delta h_j,\quad
Y_{h,N}=\frac{\overline{\Delta h}}{N_{P,\rm in}},
\quad \eta_w=\frac{N_{f,w}}{\nu_fN_{P,\rm in}}.
$$

F_P [mol/s], Δt [s], A_j [m²], Δh_j [m], ρ_f [kg/m³], M_f [kg/mol], ν_f [mol film formula/mol precursor]. Y_h,N [m/mol]은 특정 장치·면적의 두께/공급량 지표, η_w는 무차원이며 100η_w [%]로 표시. 평균 두께는 면적 가중치가 있는 경우 $\overline{\Delta h}=\sum_j A_j\Delta h_j/\sum_j A_j$. η_w의 0–1 경계는 제품 생성이 단일 전구체에서만 유래하고 초기 재고 및 기존 고체 재용출 등 별도 공급원이 없을 때의 조건부 보존 결과다. 실제 초기 재고가 있을 때는 이를 장부에 더하고, 단순 구간 비율 1 초과를 자동 오류라고 단정하지 않는다. 공급 0인 구간의 효율은 정의되지 않는다. 화학양론/보존 도출은 본 제안이며, SiH₄와 관련 기존 출처 https://doi.org/10.1149/1.1838458 및 https://doi.org/10.3390/ma17235952 .

다종에서는 원소 e의 몰수(원소 원자 mol)를 추적한다.

$$
r_e=N_{e,0}+N_{e,\rm in}-N_{e,\rm out}-N_{e,w}
-N_{e,\rm wall}-N_{e,\rm particles}-N_{e,\rm remaining}.
$$

모든 N은 동일 원소의 mol; r_e도 mol. 허용오차 ε_e는 수치 테스트 전에 설정한다. 잔차는 단순 전구체 사라짐과 웨이퍼 고정량이 다르다는 사실을 강제한다. Cantera 및 ViennaPS의 출력을 연결할 때 mol/kmol, cm/m, site fraction, 면당 플럭스, 총량을 단위 태그로 변환한다. 원소 단위의 수지 검산과 독립 표면/기체 기구의 참고: https://cantera.org/stable/examples/python/reactors/1D_pfr_surfchem.html ; https://doi.org/10.48436/azegw-xq879 .

### 4.2 수치적 식별 가능성 시험

하나의 평균 성장률로 얻는 것은 $k_{\rm eff}=J/C_b$뿐이다. 모든 $k_m>k_{\rm eff}$에 대해

$$
k_s=\frac{k_{\rm eff}k_m}{k_m-k_{\rm eff}}
$$

이면 동일한 J가 나온다. 따라서 실측 성장률 곡선만으로 두 계수를 모두 독립 결정했다고 주장할 수 없다. 이는 직렬 저항 식에서 직접 도출된다. Liu의 간극 변화에 따른 절편·기울기 식별은 별도 관측을 추가하는 예시다(https://doi.org/10.1021/acs.iecr.4c02017). ViennaPS나 Cantera와 계산이 같아도 독립 계수 식별의 문제가 자동 해결되지 않는다.

### 4.3 기록해야 할 원시 및 파생 자료

[권고 데이터 스키마] 아래는 출처별 공개 범위를 정직하게 유지하기 위한 프로젝트 제안이다.

| 테이블/객체 | 필수 필드 및 단위 |
|---|---|
| source_asset | DOI/URL, 저자/연도/venue, artifact kind, 파일 경로, 라이선스 및 적용 범위, byte size, version/hash, 취득 시점 |
| process_run | reactor_id, film/precursor/substrate, recipe_id, boundary geometry, active faces, run_id, batch/wafer/position, t_start/t_end |
| input_history | t [s], T_s measured/model [K], T_g [K], P [Pa], p_P measured/inferred [Pa], actual molar flow [mol/s], raw q + reference T/P, sensor/calibration ID |
| observation | quantity, value, unit, position, replicate_id, uncertainty, censor bound, denominator, point type raw/digitized/synthetic, figure/table/page |
| coefficients | symbol, unit, chemistry, model equation/version, estimate, independent method/fit_dataset, covariance, T/P/Q range, evidence type |
| balance | elemental input, product, wall, exhaust, particles, inventory, all mol, closure uncertainty, observed/modelled flags |
| validation | training group IDs, holdout group IDs, prediction artifact hash, tolerance spec and time of freeze, error units, outcome, domain status |

그림을 숫자로 바꿀 때 원본 URL/판권·축의 로그 여부·좌표 단위·측정 symbol 대 모델 curve·축 보정 좌표·픽셀 위치·추출자·추출 스크립트 버전·digitization uncertainty를 함께 저장한다. 그림 한 점은 원시 계측 값과 같지 않다. figure digitization은 이번 조사에서 수행하지 않았다. 실험 위치 5점을 독립 run 5건으로 간주하지 않는 등 group ID의 보존이 핵심이다. 근거 사례: https://doi.org/10.3390/ma17235952 ; https://doi.org/10.1021/acs.iecr.4c02017 ; https://doi.org/10.48436/azegw-xq879 .

## 5. 검증 계약 (e): 공개 자료로 할 수 있는 것과 할 수 없는 것

### 5.1 H01 — 실란 배치 외부 holdout, 완전히 별도의 장치 프로파일

Zhou E04를 기존 UMD D1과 섞어 학습하지 않는다. 배치 반응기에 필요한 형상·유동 모델은 독립적으로 결정하거나 별도 보정 데이터를 마련해야 한다. 그렇지 않으면 UMD 상수를 이식하여 실패/성공 여부를 논하는 것은 장치 차이와 모델 오류를 혼동한다.

| 계약 | 고정 입력/출력 |
|---|---|
| ID | S106-E04-batch-external-v1 |
| 조건 | 명목 5개 영역 T=[885,885,884,883,882] K, 순수 SiH₄ 590 sccm, 출구 26 Pa, 약 1650 s 증착, 관 내경 420 mm, 웨이퍼 간극 2 mm 및 1200장 |
| 이력 | t∈[0,1650 s] 일정 명목 입력으로 재구성한 근사; 실측 T_s(t), p_P(t), flow(t) 및 초기 재고 not found |
| 관측 | Fig.3의 아홉 그룹 성장률 [nm/s], 각 그룹의 평균 두께 변화 [nm]는 정확한 해당 노출시간이 확보되면 비교 |
| 보정 금지 | Fig.3 및 같은 그룹의 파생 통계 사용 금지, Fig.3의 저자 CFD 결과를 실측으로 사용 금지 |
| 평가 | 그룹별 e_v=pred−obs [nm/s], MAE/RMSE [nm/s], 최대 절대오차, 그룹별 위치 의존 편향 |
| 보조 시험 | 기체 원소 수지와 예측 η_w 별도 보고; 실제 η_w not found로 물리 검증 미판정 |
| 현재 | 데이터와 계측 불확도 미확보로 H(계획); 실제 예측 생성·합격 평가 미실행 |

원출처 https://www.mdpi.com/1996-1944/17/23/5952/pdf?version=1733387322 ; https://doi.org/10.3390/ma17235952 . 본 조사에서 논문과 그래프 설명을 읽었으므로 결과를 이미 접한 공개 외부 holdout 후보이다. 실제 blind 검증은 데이터 관리자와 모델 담당자를 분리해 신규 실험 또는 모델 담당자가 보지 않은 자료를 봉인해야 한다.

### 5.2 H02 — SiC 교차 형상 holdout으로 기상 중간체 모델 검증

Liu E05의 macrocavity(Figs.6–7, Table 1)만 파라미터 입력으로 허용하고, 관형 Fig.8의 1273 K 전체 공간 곡선은 계수 고정 후 검증 데이터로 사용한다. Table 2의 관형 적합값은 훈련에 금지. 실제 공개 논문 전체를 이번에 읽었으므로 이 분할은 독립 기하 조건의 회고적 검증 설계이지, 실제로 봉인된 blind 시험이 아니다.

명목 입력: 반응기 내경 d=0.022 m, 균일구간 0.30 m, T=1273 K, P=12.6 Torr, MTS/H₂/Ar 2.6/17.0/33.4 sccm, gas residence time 0.5 s. gas parcel 입구는 C_P,0 및 C_I,0=0의 근사. 실제 시간별 MFC/온도 이력과 초기 중간체 농도 not found. 출처: §2 및 Fig.1, https://doi.org/10.1021/acs.iecr.4c02017 . 위 입력은 모델 검증용 공개 조건이다.

macrocavity 식별값을 그대로 쓸 때 $k_r=4.23\,{\rm s^{-1}}$, $k_{s,I}=0.12\,{\rm m/s}$, $\lambda_I=4k_{s,I}/d\simeq21.82\,{\rm s^{-1}}$. 직접 표면 경로 무시 및 등온 plug-flow라는 명시적 가정에서 성장률 최대가 나타나는 체류시간의 해:

$$
t_*=\frac{\ln(\lambda_I/k_r)}{\lambda_I-k_r}\simeq0.093\ {\rm s}.
$$

이 값은 위 두 형상 중 macrocavity 계수만으로 도출한 **계산 예시**이며 Fig.8을 디지타이즈하여 비교/적합하지 않았다. 실제 관형 최고점 위치의 정확한 숫자와 오차는 not found. 기상 유입 중간체, 공간 온도 변화 및 표면 활성 면적 차이로 오차가 날 수 있으므로 이 수치 자체를 물리 합격값으로 선언하지 않는다.

추천 관측량: 전체 공간 프로파일 $v_h(x)$ [nm/s], 최대점의 위치 x* [mm] 또는 parcel t* [s], 정규화 모양 $v_h(x)/\max(v_h)$ [무차원]. 정규화 모양은 scale(막 밀도/양론)이 미확정일 때의 제한적인 시험이며 절대 성장량 검증을 대체하지 않는다. 시간에 따른 실제 wafer 성장량을 확인하려면 노출시간 이력과 원시 두께가 별도 필요하다. Fig.8의 관측 symbol만 추출하고 fitted line은 비교 결과로만 따로 저장한다. 근거: https://pubs.acs.org/doi/pdf/10.1021/acs.iecr.4c02017?download=true .

### 5.3 H03 — 다중 온도/유량 도전 데이터의 group split

Dong E06의 한 유량에서 몇 온도만 적합한 후 다른 유량 전체를 holdout으로 삼는 경우 온도 변화뿐 아니라 희석/화학 의존을 검증할 수 있다. 그러나 단일 유량만으로 유량 지수와 전달계수 모두를 식별할 수 없으므로 외부 독립 k_m이나 조성 모델을 별도로 정해야 한다.

본 제안에서는 α=15의 반응지배 구간을 보정 후보, α=10 전체 및 고온 감소 구간을 도전 대상으로 보존한다. 입력 명목 T 및 유량은 §1.3. 예측량 Fig.7의 성장률(로그 축이면 역변환 후 원 단위), 원 단위 확인 후 nm/s로 통일. 실제 증착시간, 표면 온도 이력, 측정 불확도, 그림에서 추출한 raw 좌표는 not found. 따라서 오류를 수치화하지 않았고 현재 실측 합격 판정도 없다. 논문 라이선스 및 사용 권한에 유의. 출처 https://doi.org/10.1021/acsomega.6c00614 .

### 5.4 N01 및 N02의 코드 검증: 수치 합격과 실측 합격을 분리

공개 연구 패키지의 입력을 그대로 replay하고 stored numerical results와 비교한다. 저장된 결과가 동일 코드로 생성됐으면 회귀시험, 다른 solver라면 solver-to-solver 시험이다. 별도 실험 데이터와 비교할 때만 E-tier 검증으로 승격한다.

예를 들어, M1 inventory의 해석해 unit test를 자체 구성할 수 있다. 아래 값은 실물 계수/문헌 측정값이 아니라 **이 보고서가 선택한 인공 benchmark**이다. $n(0)=0$, 일정 공급 F=1 mol/s, wafer 소비계수 a=0.2 s⁻¹, 배출계수 b=0.3 s⁻¹, 벽손실 c=0.1 s⁻¹, 총 λ=a+b+c=0.6 s⁻¹, 총 10 s. $\dot n=F-\lambda n$.

$$
n(t)=\frac{F}{\lambda}(1-e^{-\lambda t}),\quad
I(t)=\int_0^t n(u)du=\frac{F}{\lambda}\left[t-\frac{1-e^{-\lambda t}}{\lambda}\right].
$$

$$
N_w=aI(t),\quad N_{\rm out}=bI(t),\quad N_{\rm wall}=cI(t).
$$

이 시험의 정답은 수식 자체이며 $\lambda=0$에 대해 n(t)=Ft의 별도 분기, 중간 save/restore, 스텝 세분화, 공급 중단 후 잔여 반응을 별도 테스트한다. 단위는 n,N [mol], I [mol·s], 각 계수 [s⁻¹]이다. 실제 가스–표면 모델의 실험 근거를 대체하지 않는다. 코드 참고: https://cantera.org/stable/examples/python/reactors/1D_pfr_surfchem.html ; https://doi.org/10.48436/azegw-xq879 . 인공 benchmark의 숫자 자체에는 외부 출처가 없고 실측으로 등록하지 않는다.

### 5.5 사전 tolerance와 판정

기존 보고서의 ASME V&V 20 및 GUM 절차(https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://doi.org/10.59161/JCGM100-2008E )를 재사용하되, 이번 관점에서 추가해야 하는 것은 **data provenance gate**다.

$$
e_i=\hat y_i-y_i,\quad
{\rm RMSE}=\sqrt{\sum_{i=1}^n e_i^2/n},\quad
u_c^2=\boldsymbol{g}^{T}\Sigma\boldsymbol{g}+u_{\rm num}^2+u_{\rm dig}^2.
$$

n: 독립 평가 단위 또는 사전 정의된 위치군 수, 측정점과 run 수를 혼합하지 않는다. y [nm, nm/s, mol 또는 기타 사전 정의 단위], e 및 RMSE는 동일 단위. g는 입력 및 파라미터에 대한 민감도, Σ는 측정·입력·계수의 공분산, u_num 및 u_dig는 수치·그림추출 표준불확도. 상관을 모르는 경우 무조건 독립이라고 선언하지 않는다. 결합 표준불확도 u_c에 대해 확장 U=k u_c의 k와 해석을 사전에 정한다.

[제안] 사용자의 의사결정 허용치 T_use를 먼저 정한다. 예를 들어 후속 공정에 전달되는 막 두께의 허용 오차가 얼마인지 사양에서 정하고, 허용 오차 배정 중 CVD 모델에 할당된 분량을 사용한다. 이 값은 이번 자료에서 not found. 아래 구간 판정은 프로젝트 제안이며 표준의 보편적 허용 숫자가 아니다.

- PASS: 모든 주요 점에서 |e_i|+U_i≤T_use,i. 별도의 수지/기구/영역 게이트도 통과.
- FAIL: 한 개 이상의 주요 점에서 |e_i|−U_i>T_use,i.
- INCONCLUSIVE: 불확도 또는 tolerance가 not found이거나 오차구간이 한계와 겹침.
- OUT_OF_DOMAIN: 기구/재료/조건이 보정·검증된 창을 이탈.
- CODE_VERIFIED_ONLY: 공개 수치 벤치마크를 재현했으나 독립 실험 검증을 못함.

측정 불확도가 없는 자료에서 1.5%, 4% 또는 5%를 임의 합격 기준으로 복사하지 않는다. 논문의 오차와 실험기기 불확도, 본 엔진의 수치오차, 사용자의 허용오차는 다르다. 동일 출처에서 파생된 여러 곡선은 반드시 그룹으로 분리해 data leakage를 방지한다.

## 6. 자료 확보 우선순위와 공통 엔진에 넣을 검증 단계

[설계 제안] 다음 순서로 진행한다. 새로운 측정 결과를 요구하는 항목은 아직 수행하지 않았다.

| 우선순위 | 가져올 자료/작업 | 완료 기준 |
|---:|---|---|
| 1 | TU Wien reproducibility dataset, 정확한 snapshot 및 CC/GPL 구분 | 파일 체크섬과 manifest 보존, 저장 그림 재생성, 소수 case 재실행 |
| 2 | Cantera 3.2의 Si-N 및 diamond 예제 | 기상/표면/고체의 종별 단위 변환 및 수지 비교, 예제 계수 illustrative 라벨 |
| 3 | Zhou 배치 poly-Si Fig.3 및 형상 | 실측 9 그룹만 추출, 출처·면적·시간·측정 방법·누락 정보 표시 |
| 4 | Liu 두 형상의 원 실험 및 coefficient table | gas reaction과 mass transfer의 단위 충돌 방지, 교차 형상 예측 |
| 5 | Dong 다중 T/유량 및 Li SiBN 반례 | 비단조 결과나 다경로에서 모델 자동 승격/거부 검증 |
| 6 | Kleijn 수치 입력 원문, NASA 실험 보고서 | 직접 접근·라이선스 확보 후 후보에서 정식 자산으로 승격 |
| 7 | Mendeley 및 Dryad 계산 데이터 | synthetic surrogate로 명확히 구별하여 속도/최적화 시험 |
| 8 | 신규 실측 | 실제 T_s/p/F/두께/성장면/밀도/배출과 불확도 동시 계측, 봉인된 검증 |

이용한 자료 URL: https://doi.org/10.48436/azegw-xq879 ; https://cantera.org/stable/examples/python/reactors/1D_pfr_surfchem.html ; https://doi.org/10.3390/ma17235952 ; https://doi.org/10.1021/acs.iecr.4c02017 ; https://doi.org/10.1021/acsomega.6c00614 ; https://doi.org/10.3390/ma10060627 ; https://doi.org/10.1016/S0040-6090(99)01060-3 ; https://ntrs.nasa.gov/citations/19910005187 ; https://doi.org/10.17632/9p8jb3zrnb.1 ; https://doi.org/10.5061/dryad.63821 .

핵심은 공통 엔진이 material balance, time stepping, save/restore, 단위, 형상 표면 역할, 관측 매핑, 라이선스 및 결과 판정만 공통화하고 chemistry model은 별도 profile로 관리하는 것이다. 1차 M1→기상중간체 M2→다구역 반응기→feature-scale solver로 승격할 때마다 검증 데이터의 의미도 바뀐다. ViennaPS를 공장 이벤트 루프의 매 tick마다 무조건 계산하는 것은 이번 자료가 지지하지 않는다. 비용/성능은 별도 측정하여 compact profile이나 offline surrogate로 교체할 수 있다.

## 7. 확립 / 관행 / 논쟁 및 조사 한계

| 판정 | 주장 또는 한계 | 근거 |
|---|---|---|
| 확립(대수적) | 단일 정상 플럭스로 두 직렬 저항을 독립 결정할 수 없음; 원소 수지를 별도 검산해야 함 | 직렬식에서 도출, https://ocw.mit.edu/courses/6-152j-micro-nano-processing-technology-fall-2005/cvd.pdf |
| 확립(조건부 관측) | 서로 다른 간극/온도에서 SiC 성장 프로파일이 다르며 축방향 최대가 있음 | https://doi.org/10.1021/acs.iecr.4c02017 |
| 확립(공개 자산 확인) | 저장 code/runs/재현 scripts 및 여러 화학계가 제공됨 | https://doi.org/10.48436/azegw-xq879 |
| 통상 관행과 설계 | 측정 기반 성장률, 수치 benchmark, 측정 불확도, 그룹 분리의 관리 | https://doi.org/10.3390/ma17235952 ; https://doi.org/10.59161/JCGM100-2008E |
| 논쟁·조건 의존 | 가스 중간체의 정확한 정체 및 기여율, 고온에서 어떤 제한항이 지배하는가 | https://doi.org/10.1021/acs.iecr.4c02017 ; https://doi.org/10.1021/acsomega.6c00614 ; https://doi.org/10.3390/ma17235952 |
| not found | 동일 SiH₄ 웨이퍼 CVD 장치의 독립 k_m/k_s 전체 표, 정확한 실측 시간 이력 및 계측 불확도·공분산이 함께 있는 공개 원시 자료 | 위 E04–E08 조사 결과 |
| not found | 독립적으로 계측한 웨이퍼 전체 공급 효율과 벽·배출·기체 재고의 폐합 자료, 새로운 blind validation 결과 및 T_use | 위 자료 및 §5 |
| not found | 본 문제를 직접 해결하는 공식 공개 경진대회, 공장 수준의 범용 합격 tolerance | §3.4, §5.5 |

접근과 검증 한계: 기존 보고서의 원문 및 출처 목록을 GitHub로 읽고 신규 출처를 우선했다. Zhou 및 Liu의 PDF 텍스트·원표·그림 설명을 열람했다. PDF 페이지 screenshot 요청은 캐시 오류로 실패하여 원 이미지와 픽셀 수준 대조를 하지 못했다. MDPI/ACS HTML 일부 429/403, PMC 일부 captcha, NASA PDF 403, TU Wien 및 Dryad 상세 페이지 일부 캐시 실패가 있었다. 이 경우 검색 인덱스의 본문/메타데이터와 다른 기관·출판사 기록으로 확인 가능한 항목만 사용하고, 미확인 원자료는 not found로 표시했다. 실행 가능한 아카이브가 발견됐다는 것과 실행 성공은 구별했다. 실제 파일 다운로드/해시 검증/solver 실행/계측 실험/그림 추출 및 held-out 평가 실시는 하지 않았다. 이번 보고서에 제시된 계산은 보존식 sanity check, 모델 해 및 검증 계약이며 실측 정답이 아니다. 사용자가 지정하지 않은 기본 화학계는 기존 보고서와 동일한 실란 열 CVD로 유지하고, SiC 및 다른 화학계는 도전 시험으로 분리했다.

## 8. 이 시각이 우리 사례에 바꾸는 것 — 최종 권고/출처 매핑

| ID | 우리 사례에 추가하거나 바꿀 것 | 출처 URL |
|---|---|---|
| D01 | 일반 문헌 외에 실행 가능한 표면 반응 재현 패키지를 우선 도입, data/code 라이선스를 분리 | https://doi.org/10.48436/azegw-xq879 ; https://arxiv.org/abs/2611.03707 ; https://viennatools.github.io/ViennaPS/ |
| D02 | Cantera의 공개 PFR를 외부 수치 비교기로 사용하되 예제용 계수는 실측 DB에서 제외 | https://cantera.org/stable/examples/python/reactors/1D_pfr_surfchem.html ; https://github.com/Cantera/cantera/blob/main/data/SiF4_NH3_mec.yaml |
| D03 | 배치 위치별 실측 외부 검증과 공급-면적 수지 sanity check 추가 | https://doi.org/10.3390/ma17235952 ; https://pdg.lbl.gov/2022/AtomicNuclearProperties/HTML/silicon_Si.html |
| D04 | 다른 형상을 이용한 k_r/k_s 분리 및 비단조 성장 반례에 대해 M2 승격 | https://doi.org/10.1021/acs.iecr.4c02017 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10119579/ |
| D05 | 다중 온도·유량 및 경쟁 반응의 out-of-domain 시험을 재료별로 보존 | https://doi.org/10.1021/acsomega.6c00614 ; https://doi.org/10.3390/ma10060627 |
| D06 | 수치 benchmark와 실험 정답을 서로 다른 검증층으로 관리 | https://doi.org/10.1016/S0040-6090(99)01060-3 ; https://doi.org/10.2172/204257 |
| D07 | CFD/ML 생성 데이터는 surrogate/최적화 회귀에만 사용 | https://doi.org/10.5061/dryad.63821 ; https://doi.org/10.17632/9p8jb3zrnb.1 |
| D08 | 열화학 물성의 독립 provenance를 기록하고 이를 순성장 계수로 혼동하지 않음 | https://doi.org/10.18434/T4D303 ; https://webbook.nist.gov/cgi/cbook.cgi?ID=C7803625&Mask=1 |
| D09 | 실험 원시값, 그림 수치화값, 보정계수, 수치 결과의 증거 등급 및 실제 불확도를 분리하고 사전 tolerance를 봉인 | https://doi.org/10.59161/JCGM100-2008E ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://doi.org/10.3390/ma17235952 |
| D10 | 실제 공급효율 및 신규 블라인드 실측을 확보하기 전 공장 물리 정확도 승인 보류 | https://doi.org/10.1149/1.1838458 ; https://doi.org/10.1021/acs.iecr.4c02017 ; https://doi.org/10.3390/ma17235952 |
