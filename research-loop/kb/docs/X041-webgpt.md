---
id: X041-webgpt
question_id: X041
domain: semiconductor-processes
source: webgpt
title: 세정 후 자연산화와 공정 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #18 — 공정 사이 대기가 표면 상태를 변화시키므로 세정 완료 여부만으로 후속 공정 적합성을 판단할 수 없다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X041 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X041 연구보고서 — 세정 후 웨이퍼 자연산화막 및 표면 종단의 시간 의존 상태 모델

조사일: 2026-11-28. 대상: 제조 시뮬레이터의 세정 종료 → 린스/건조 → 보관·운반·대기 → 다음 공정의 실제 표면 상태 인계. 조사 방식: 일반 웹 검색, 논문 원문·공개 저자본·공식 초록·표준 확인, 공개 그래프 근사 판독 및 수치 적합. Deep Research 미사용.

## 0. 요약 및 채택 판정

**권고: '세정됨'이라는 영구 Boolean을 물리 상태로 사용하지 말고 웨이퍼의 표면별 자연산화막 등가두께 x, 수소 종단 잔존량 h, 초기 표면 준비 조건, 현재 분위기 및 물리 시각을 보존한다.** 세정 후라도 보관 중 물과 산소의 작용으로 산화가 진행되고, 수소 종단은 이를 지연시키지만 영구적으로 막지는 못한다. 실온 공기에서 초기 산화 속도는 습도 및 준비법에 따라 달라지며, 초기 급증·지연·계단·포화 또는 제한된 구간의 로그 성장 모두 관측된다. 근거: Miura et al. (1996), https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; Morita et al. (1990), https://doi.org/10.1063/1.347181 ; Henrion et al. (2002), https://doi.org/10.1016/S0169-4332(02)00923-6 .

- **구조 채택 권고:** 표면 상태 인계, 공정별 초기화, 노출 세그먼트 적분, 저장·복원 및 디스패치 시점의 예상 두께/불확실성.
- **우선 물리 후보:** Miura의 두 단계 1차 반응 모델. H 종단 소실과 산화막 형성을 각각 상태로 둔다. Si(100)/(111), 실온 공기, 논문과 유사한 HF-last 표면의 초기 산화에 한정한다.
- **저비용 기준 후보:** 로그 성장 + 환경별 유효 노출시계. 아래에서 공개 그림의 한 조건을 직접 적합하고 건조 분위기 끝점을 예측한다. 환경 독립형 로그 모델은 탈락한다. 환경 의존형 후보는 제한된 끝점 검사만 통과한다.
- **별도 모델:** 액상 UPW에서의 성장·용해, 산화성 세정의 화학산화막, UV/오존 및 고온 열산화. 공기 모델의 시간이나 RH를 그대로 적용하지 않는다.
- **현재 판정:** 구현 후보 채택, 정량 물리 검증 보류. 원시 두께-시간 CSV, 독립 측정한 미시 반응속도 계수, 생산라인별 허용 큐타임과 온도 활성화에너지: not found. 논문별 적합 상수를 보편적인 재료상수로 승격하지 않는다.

이 보고서의 수식 중 논문 식, 논문 결과로부터의 수학적 유도, 시뮬레이터 설계 제안을 명시적으로 구분한다. 제안한 모델의 수치 허용오차는 연구용 가정이며 공정 규격이 아니다.

## 1. 범위와 조사 방법

### 1.1 가정 및 경계

대상은 표면에 노출된 단결정 Si 웨이퍼이다. HF-last/DHF 후 H-terminated Si, 또는 SC1 등 산화성 세정 뒤 화학산화막을 가진 Si를 구별한다. SiN, 금속, 포토레지스트, SiGe, 화합물 반도체, 이미 두꺼운 열산화막을 가진 구조의 노화에는 별도 프로파일이 필요하다. 표면 전체에 단일 평균값을 사용하는 것은 초기 구현 가정이다. 앞면/뒷면 및 서로 다른 노출 재료 영역의 분리 모델로 확장한다. 후공정 패키지 전체를 Si native oxide 모델로 대체하지 않는다.

입력은 세정 레시피와 실제 린스/건조 결과, 종료 시각, 결정면 및 도핑, 구간별 온도·습도·분위기·압력, 필요한 경우 산소 및 용존산소 농도이다. 출력은 다음 공정 시작/실제 분위기 전환 시점에서의 산화막 등가두께, H 잔존량, 노출 이력, 유효범위 및 불확실성이다. 세정이 입자를 제거했는지, 금속이 제거됐는지, 산화막이 제거됐는지는 별개 상태로 관리하는 것이 설계 권고이다. 산화막 및 수소 종단의 직접 관측 근거는 https://doi.org/10.1063/1.362670 ; https://doi.org/10.1149/1.1946487 .

### 1.2 시드 문헌 확인

| 번호 | 저자·연도·학술지·내용 | 확인 수준 및 URL |
|---|---|---|
| S1 | T. Yasaka, M. Takakura, K. Sawara, S. Uenaga, H. Yasutake, S. Miyazaki, M. Hirose, 1992, IEICE Transactions on Electronics E75-C(7), 764–769. Native Oxide Growth on Hydrogen-Terminated Silicon Surfaces | 공식 초록 확인. 전문 유료; 전문 내 그래프 수치 및 계수 not found. https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng ; https://globals.ieice.org/en_transactions/electronics/10.1587/e75-c_7_764/_p |
| S2 | W. Henrion, M. Rebien, H. Angermann, A. Röseler, 2002, Applied Surface Science 202(3–4), 199–205. Spectroscopic investigations of hydrogen termination, oxide coverage, roughness, and surface state density of silicon during native oxidation in air | 출판사 초록/방법 및 결론 발췌 확인. 직접 URL 열기 403, 검색 인덱스에 공개된 출판사 본문 일부 확인; 전문 및 원시 수치 not found. https://www.sciencedirect.com/science/article/pii/S0169433202009236 ; https://doi.org/10.1016/S0169-4332(02)00923-6 |
| S3 | T.-a. Miura, M. Niwano, D. Shoji, N. Miyamoto, 1996, Journal of Applied Physics 79(8), 4373–4380. Kinetics of oxidation on hydrogen-terminated Si(100) and (111) surfaces stored in air | 대학 저장소 원문 텍스트 및 그림 설명, 저자 공개본 확인. 직접 요청 초기 429 및 그림 스크린샷 cache miss; 원문 인덱스를 통해 식·그림의 계수·실험 방법 확인. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://doi.org/10.1063/1.362670 ; https://www.researchgate.net/publication/224486407_Kinetics_of_oxidation_on_hydrogen-terminated_Si100_and_111_surfaces_stored_in_air |

### 1.3 추가 1차 연구 및 권위 자료

| 번호 | 저자·연도·학술지·자료 | 원문/URL |
|---|---|---|
| S4 | M. Morita, T. Ohmi, E. Hasegawa, M. Kawakami, M. Ohwada, 1990, Journal of Applied Physics 68(3), 1272–1281. Growth of native oxide on a silicon surface | 원문 PDF와 Fig. 1–4/Table I 화면 확인. https://doi.org/10.1063/1.347181 ; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 |
| S5 | F. Li, M. K. Balazs, S. Anderson, 2005, Journal of The Electrochemical Society 152(8). Effects of Ambient and Dissolved Oxygen Concentration in Ultrapure Water on Initial Growth of Native Oxide on a Silicon (100) Surface | 저자 소속 기관 공개 교정본 전문, Fig. 6–7 화면 확인. https://doi.org/10.1149/1.1946487 ; https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf |
| S6 | K. Tsunoda, E. Ohashi, S. Adachi, 2003, Journal of Applied Physics 94(9), 5613–5616. Spectroscopic characterization of naturally and chemically oxidized silicon surfaces | 대학 공개 PDF 텍스트 및 식 확인; 페이지 화면 요청 cache miss. https://doi.org/10.1063/1.1613792 ; https://gunma-u.repo.nii.ac.jp/record/3533/files/JApplPhys_94_5613.pdf |
| S7 | M. Niwano, J.-I. Kageyama, K. Kurita, K. Kinashi, I. Takahashi, N. Miyamoto, 1994, Journal of Applied Physics 76(4), 2157–2163. Infrared spectroscopy study of initial stages of oxidation of hydrogen-terminated Si surfaces stored in air | 기관 초록 및 저자본 발췌. https://doi.org/10.1063/1.357627 ; https://kyushu-u.elsevierpure.com/en/publications/infrared-spectroscopy-study-of-initial-stages-of-oxidation-of-hyd/ |
| S8 | G. S. Higashi, Y. J. Chabal, G. W. Trucks, K. Raghavachari, 1990, Applied Physics Letters 56, 656–658. Ideal hydrogen termination of the Si (111) surface | 서지·초록 확인. https://doi.org/10.1063/1.102728 ; https://cir.nii.ac.jp/crid/1360292618830976384 |
| S9 | M. Morita, T. Ohmi, E. Hasegawa, A. Teramoto, 1990, Japanese Journal of Applied Physics 29, L2392–L2394. Native Oxide Growth on Silicon Surface in Ultrapure Water and Hydrogen Peroxide | 서지·초록 확인. https://doi.org/10.1143/JJAP.29.L2392 ; https://cir.nii.ac.jp/crid/1360847871770611072 |
| S10 | S. Gonda, M. Tanaka, T. Kurosawa, I. Kojima, 1998, Japanese Journal of Applied Physics 37, L1418–L1420. Sub-Nanometer Scale Measurements of Silicon Oxide Thickness by Spectroscopic Ellipsometry | 서지·초록 확인. https://doi.org/10.1143/JJAP.37.L1418 ; https://cir.nii.ac.jp/crid/1390282681224743808 |
| S11 | ISO 14701:2018, Surface chemical analysis — X-ray photoelectron spectroscopy — Measurement of silicon oxide thickness | ISO 공식 범위 확인; 유료 표준 전문 not found. https://www.iso.org/standard/74818.html |
| S12 | B. E. Deal, A. S. Grove, 1965, Journal of Applied Physics 36, 3770–3778. General Relationship for the Thermal Oxidation of Silicon | 출판사 초록 확인. https://doi.org/10.1063/1.1713945 |
| S13 | M. Niwano, J.-I. Kageyama, K. Kinashi, N. Miyamoto, K. Honma, 1994, Journal of Vacuum Science & Technology A 12, 465–470. Infrared spectroscopic study of initial stages of ultraviolet ozone oxidation of Si(100) and (111) surfaces | 서지·초록 확인. https://doi.org/10.1116/1.579264 ; https://www.scilit.com/publications/9c68c40b06f459dec3e6a112f7ed3fb6 |

검색어: silicon native oxide growth HF hydrogen terminated humidity, ambient temperature, oxide thickness-time ellipsometry XPS, Miura kinetics, dissolved oxygen UPW, native oxide wafer storage nitrogen, oxide thickness dataset GitHub, ISO XPS thickness, seed PII 및 논문 제목 역검색. 데이터 공개 여부는 확인 가능한 웹 범위에 한정된다.

## 2. 물리량과 계측: 디스패치 시 무엇을 알아야 하는가

### 2.1 상태 계약 (제안)

| 필드 | 단위 / 분모 / 의미 | 디스패치 시 알 수 있는 값 |
|---|---|---|
| wafer_id, surface_id, exposed_material, orientation | ID, Si(100)/(111)/(110) 등 | 제품/공정·재료 명세 |
| dopant_type, dopant_concentration | n/p, cm^-3 | 웨이퍼 명세; 모르면 unknown |
| prep_recipe_id, preparation_class | HF-last, SC1-last, oxide-present, unknown 등 | 실제 수행한 레시피 및 장비 이력 |
| x_ox_nm | nm, 해당 표면의 SiO2 등가두께; 면적 평균 또는 측정 지점 평균을 함께 표기 | 마지막 실측 또는 모델 추정 |
| x_ref_nm, oxide_metrology_method | nm, 모델 초기 두께와 XPS/PES/SE/ICP 구분 | 레시피별 초기 분포·측정법; 서로 다른 등가두께를 동일한 진실값으로 취급하지 않음 |
| h, q | 무차원; h는 초기 참조 수소 종단 신호 대비 남은 비율, q는 초기 반응 모델의 산화 영역 분율 | 직접 계측 가능할 때 측정, 보통 상태 추정; h=1은 규격상 기준신호이지 모든 Si 원자가 H라는 뜻이 아님 |
| termination_class | H-rich, oxidized/OH-related, oxide-present, mixed, unknown | h·q 및 준비법으로 판정하는 관측/분류 값 |
| surface_roughness, interface_state_density | RMS nm; 계면 상태 밀도 cm^-2 eV^-1 또는 논문의 정의 그대로 | 교정 때 측정; 생산 시 대리값/unknown |
| t_HF_end, t_rinse_end, t_dry_end, t_clean_end | s, 단조 증가 시뮬레이션 시계 | 이미 발생한 작업 기록 |
| t_last_update, t_dispatch, t_next_actual_start | s, 동일 시간 기준 | dispatch 때 마지막 실제 시각까지; 미래 actual_start는 아직 미지 |
| ambient_phase, T_K, RH_frac, p_H2O_Pa, p_O2_Pa, P_Pa | 기상/액상/진공, K, RH/100, Pa | 실측 장비 또는 보관공간 센서의 알려진 이력 |
| dissolved_O2_mg_L, residual_wetness, UV_O3_flag | 액상 DO 질량농도, 습윤 분류, 별도 반응성 노출 표시 | 린스 계측, 건조 레시피, 장비 상태 |
| segments, param_version, evidence_id, covariance, status | 노출 구간·모델 버전·출처·불확실성·범위 플래그 | 로그와 상태 스냅숏 |
| x_pred_at_start, risk_upper | nm, 예정 시작 시각의 조건부 예측 및 상한 | 미래 일정/분위기 가정으로 예측, 실제 상태와 분리 |

상태를 세정 장비에만 저장하면 다음 장비에서 소실된다. 웨이퍼가 주 소유자이고 장비는 경계조건을 제공하도록 제안한다. 근거: H 종단·산화막 동시 변화 https://doi.org/10.1063/1.362670 ; 거칠기/표면준비 의존성 https://doi.org/10.1016/S0169-4332(02)00923-6 ; UPW·건조의 영향 https://doi.org/10.1149/1.1946487 .

### 2.2 두께와 수소 신호의 관측 정의

- XPS/PES: Si 2p 산화 상태 및 기판 신호를 피팅한다. 단순 평탄 균일막, 동일한 유효 감쇠길이와 기하 가정에서 관측 모델 예시는 아래와 같다. ISO 전문 수식을 인용한 것이 아니라 감쇠 근사의 유도이다. 실제 표준의 보정, 감쇠길이, 산화 상태별 피크 처리와 각도 조건을 따른다.

$$R=I_{ox}/I_{Si}=K\left[\exp(x/(\lambda\cos\alpha))-1\right]$$

$$x=\lambda\cos\alpha\,\ln(1+R/K)$$

I_ox 및 I_Si는 배경 제거한 피크 면적(같은 카운트 단위), R은 무차원, K는 무한 두께막/기판의 신호비를 반영하는 무차원 보정값, lambda는 유효 감쇠길이(nm), alpha는 표면 법선 기준 방출각, x는 nm. S3에서 PES Si 2p 피크비로 두께를 산출하고 S4에서는 XPS와 SE를 교정 결합했다. ISO 14701:2018의 공개 범위는 평탄 연마 (100)/(111) Si, Al/Mg X선 및 지정 각도 기하이며, 열산화막 1–8 nm에서 최선 방법의 전형적 95% 불확실도 약 2%, 최적 약 1%이다. 이 수치를 0.1 nm native oxide에 그대로 부여할 수 없다. https://www.iso.org/standard/74818.html ; https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://doi.org/10.1063/1.347181 .

- 분광 타원측정(SE): 복소 반사비 rho=r_p/r_s=tan(Psi) exp(i Delta)를 관측하고 광학 적층 모델로 x를 추정한다. r_p, r_s는 무차원 반사계수, Psi와 Delta는 각도. 초박막에서는 광학상수·계면층·거칠기와 두께가 교란된다. S6은 화학산화막의 광학상수가 확인되지 않아 SiO2 광학상수를 쓴 유효 두께라고 명시하였다. S10에서도 H 종단 중 XPS와 SE의 초기 해석 차이가 보고된다. https://gunma-u.repo.nii.ac.jp/record/3533/files/JApplPhys_94_5613.pdf ; https://doi.org/10.1143/JJAP.37.L1418 .

- FTIR/MIR-IRAS: Si(100)은 주로 SiH2, Si(111)은 SiH 신호를 추적한다. 제안 관측식:

$$h_{\rm obs}(t)=\frac{I_{\rm hydride}(t)}{I_{\rm hydride}(t_{\rm ref})}$$

같은 시편 준비·동일 광학기하·동일 밴드 정의에서 얻은 피크 세기 비율이다. 단순 단일종 근사이며, 다른 수소 결합종, 배향, 거칠기와 신호 세기의 관계를 확인해야 한다. 실제 원자 면밀도와 혼동하지 않는다. S3 Fig. 2, 5, 9, 10. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf .

- 화학추출/HR-ICP-MS: S5의 SiO2 등가두께를 질량보존으로 재현하는 식:

$$x_{\rm eq}[{\rm nm}]=10^7\frac{m_{Si}}{A\rho_{SiO_2}}\frac{M_{SiO_2}}{M_{Si}}$$

m_Si는 blank 및 기판 공격 보정 후 추출된 Si 질량(g), A는 실제 추출된 노출 면적(cm²; 양면이면 양면 합), rho는 논문 가정 2.20 g/cm³, M은 몰질량(g/mol)이다. 10^7은 cm→nm 환산. 추출 용액 질량농도 C(g/L)와 부피 V(L)를 사용하면 m=C V. 이 값은 밀도/화학양론 가정에 따른 등가값이며 물리적인 균일막 높이와 다를 수 있다. S5에서 가능한 해상도 약 0.1 Å(0.01 nm)를 보고했지만 전체 실험 불확실도와 동일하지 않다. https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf .

### 2.3 시간 경계

t_air = 최초 실제 기상 노출 시각. HF 종료부터 이미 물에 노출된다면 린스는 별도 액상 구간으로 계산하고 x0를 건조 종료의 측정/예측 결과로 인계한다. 논문마다 t=0이 HF 직후, 린스 후 또는 건조 후이므로 이를 표기 없이 합치지 않는다. S4의 초깃값은 린스·건조에서 성장한 부분과 H 관련 측정 신호가 포함될 수 있다고 저자가 주의한다. S5도 시편 잔류수분으로 산업 건조 상태와 성장률 차이가 날 가능성을 명시한다. https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 .

## 3. 지배방정식과 상태 갱신

### 3.1 초기 성장: H 소실 후 산화막 생성 (우선 후보 M1)

Miura et al. 1996의 식 (3)–(4) 및 Fig. 7–10은 산소 관련 결합으로 전환된 표면 면적 분율 theta1과 초기 약 0.6 nm 산화막의 면적 분율 theta2를 구별하는 두 단계 모델이다. 원문은 Si–H와 수분의 반응, Si–OH를 거쳐 Si–O–Si로 진행하는 가능성을 제시한다. 원자 경로를 완전히 규명했다고 주장하지 않는다. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf .

$$\frac{d\theta_1}{dt}=k_1(1-\theta_1),\qquad\frac{d\theta_2}{dt}=k_2(\theta_1-\theta_2)$$

$$h=1-\theta_1,\quad q=\theta_2,\quad \dot h=-k_1h,\quad \dot q=k_2(1-h-q).$$

t는 h(시간 단위), k1,k2는 h^-1, h,q는 무차원이다. 0<=q<=1-h<=1의 조건에서 (h, 1-h-q, q)를 순차 전환의 상태분율로 해석할 수 있다. 논문에서 x≈0.6q nm, 초기 theta1=theta2=0이다. 시뮬레이터용 확장(제안):

$$x=x_b+(x_s-x_b)q$$

x_b는 린스/건조 직후 독립 측정한 등가두께 오프셋(nm), x_s는 초기 모드 포화 등가두께(nm), x_s>=x_b. x_b는 독립적인 잔여 초기 산화 기여를 근사할 때만 사용한다. 이미 x_s 이상의 산화막이 있으면 이 초기 모드로 강제 환원하지 않고 다른 상태/모델로 전환한다. 논문의 포화값과 초기 등가두께 보정은 별도로 식별해야 한다.

정확한 구간 갱신식 (이 보고서의 수학적 유도). k1,k2 일정인 노출 구간 Δt(h), e_i=exp(-k_i Δt), z=1-q:

$$h'=he_1$$

$$z'=ze_2+k_2h\frac{e_1-e_2}{k_2-k_1},\qquad q'=1-z'$$

k1=k2=k인 극한에는 z'=e^(-kΔt)(z+k h Δt). k_i=0도 허용된다. 초깃값 h=1,q=0이면 초기 q≈k1 k2 t²/2이고, h≈0이고 q가 작을 때 q 증가율은 약 k2이다. 이는 초기 H 억제와 이후 빠른 산화 및 포화를 재현한다. Δt가 30초인 예에서는 30/3600 h를 넣는다. 시간 스텝을 고정할 필요는 없으며 경계 변경 시 정확히 나누어 계산하면 된다.

같은 조건에서 구간을 여러 번 나누거나 한 번에 진행해도 반올림 외에는 같은 결과가 나와야 한다. h와 q를 보관하지 않고 x만 저장하면 같은 x라도 다른 수소 잔량에 따라 미래 증가율이 달라지는 상태를 구별하지 못한다. 이는 위 미분식으로부터의 직접 결과이다.

**한계:** S3 저자도 초기 저노출 시간의 두께 불일치, Si(100) 40% RH의 다른 성장 양상, 0.6 nm 전후 기구 변화 가능성을 지적했다. S4 및 S5에서 더 두꺼운 등가막 및 계단형 성장도 관측되므로 0.6 nm는 보편 상한이 아니다. 장기·고습·다른 표면의 실패를 0.6 nm clamp로 은폐하지 않는다. https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 .

### 3.2 로그 모델 M0 및 환경별 유효 노출 모델 M0e

S6의 식 (1): d_ox=d0 log(t/t0), d0 약 3.5 Å/decade. decade는 시간의 10배 증가 한 번당 두께 변화이다. S10은 다른 SE 실험에서 0.7 nm/decade의 성장 추세(100시간까지)를 기술하였다. 이 차이는 로그 기울기 자체가 보편값이 아님을 보여준다. https://doi.org/10.1063/1.1613792 ; https://doi.org/10.1143/JJAP.37.L1418 .

제안하는 초기 특이점 제거형:

$$x=x_0+a\ln(1+u/\tau),\qquad\dot u=g(E)\ge0.$$

x,x0,a는 nm, u,tau는 같은 시간단위, g(E)는 기준 환경에 상대적인 무차원 노출 강도. g=1이면 고정 분위기에서 u=t, log10 기울기 A=a ln 10이다. 구간별 u'=u+g(E)Δt로 적분한다. x만 저장하는 경우 동일 프로파일에서 다음 식을 쓸 수 있다.

$$x'=x+a\ln\left[1+\frac{g(E)\Delta t}{\tau}\exp\left(-\frac{x-x_0}{a}\right)\right].$$

이 식은 동일 a,tau,x0를 쓰고 성장만 있는 상황에서 위 식과 동치이다. 프로파일 변경 시 u의 의미가 바뀌므로 무조건 같은 clock을 재사용하지 않는다. 로그 모델은 무한 시간에 포화하지 않는다는 점, H 변화를 예측하지 못한다는 점, 계단 성장의 구조를 놓친다는 점을 명시한다. 측정 범위 내의 기준 비교 또는 보간용이다.

환경 함수 예시(미검증 설계):

$$g(E)=\frac{p_{H_2O}}{p_{H_2O,ref}}\frac{p_{O_2}}{p_{O_2,ref}}$$

또는 같은 압력·온도에서 기상 수분 몰분율 비를 사용한다. 산소와 수분 모두에 의존하는 저차 함수라는 가설이며 반응차수가 1이라는 독립 증거는 not found. 6절의 예제는 건조 O2 혼합기체에서 p_O2 비를 1로 놓고, 건조 N2에서도 상한 계산용으로 1을 사용한다. 임의 환경에서 외삽하여 자동 합격시켜서는 안 된다. 물/산소 의존의 방향 근거는 S4/S5. https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 .

### 3.3 다른 후보와 경계

| 후보 | 갱신 또는 지배식 | 선택/기각 기준 |
|---|---|---|
| 영구 clean / x=x0 | 변화 없음 | 습윤 공기 실험의 증가를 설명하지 못해 대조군으로만 사용. https://doi.org/10.1063/1.347181 |
| 선형 | x'=x+r Δt, r[nm/h] | 매우 짧은 지정 구간 외에는 기각 후보; 초기 지연/가속/포화 반영 불가. https://doi.org/10.1063/1.362670 |
| 단일 포화 | x'=xs-(xs-x)exp(-kΔt), k[h^-1] | 빠른 초기 성장 후 감속의 축약 대안; H-종단 뒤 지연 가속 재현 불가. https://doi.org/10.1063/1.362670 |
| M1 순차 전환 | 위 두 상태 정확 갱신 | HF-last 공기 초기 산화, H 및 두께 동시 검증. https://doi.org/10.1063/1.362670 |
| M0e 로그 | u'=u+gΔt, x=x0+a ln(1+u/tau) | 제한 구간의 경험적 두께 예측, H는 별도 측정/모델. https://doi.org/10.1063/1.1613792 |
| UPW 포물선 | x'^2=x²+B(E)Δt, B[nm²/h] | S4 저농도 n-Si 수중 성장에 대응하는 제안; n+ 포화 및 Si 용해에는 불충분. https://doi.org/10.1063/1.347181 |
| 다층 전환 | 층별 피복 분율 q_j, 0<=q_j<=q_(j-1)<=1; x=x_b+sum(d_j q_j) | 반복 계단이 실제 합격 기준을 위반할 때 추가 상태·계수 필요. 보편 층별 속도 not found. https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 |
| Deal–Grove | x²+Ax=B(t+tau_DG), A[nm], B[nm²/h], tau_DG[h] | 원 논문 검증은 700–1300°C, 0.1–1 atm, 300–20000 Å 범위; 실온 sub-nm HF-last 보관의 기본식으로 채택하지 않음. https://doi.org/10.1063/1.1713945 |

### 3.4 온도·습도·분위기의 입력과 계수 식별

RH_frac=RH_percent/100, p_H2O=RH_frac p_sat(T); p_sat은 해당 온도에서 물의 포화증기압(Pa). p_O2=y_O2 P에서 y는 기상 몰분율, P는 총압(Pa). 온도가 바뀌면 같은 RH라도 수증기 분압이 달라지므로 RH·온도를 모두 남긴다. 기체 ppmv는 몰분율 10^-6이며 액체 DO의 ppm 질량농도와 서로 교환하지 않는다. 용액 mg/L 등 단위는 계측기의 기준으로 환산한다.

향후 M1에 쓸 후보(제안, 현재 계수 미식별):

$$k_i(E)=k_{i,ref}\left(\frac{p_{H_2O}}{p_{H_2O,ref}}\right)^{m_i}\left(\frac{p_{O_2}}{p_{O_2,ref}}\right)^{n_i}\exp\left[-\frac{E_{a,i}}{R_g}\left(\frac1T-\frac1{T_{ref}}\right)\right]$$

R_g는 기체상수(J mol^-1 K^-1), E_a는 J/mol, T는 K, m_i,n_i는 무차원 반응차수. k_i 단위는 h^-1. H 종단의 물 주도 반응에는 n1=0을 후보로 비교할 수 있지만 전체 산화막의 O2 요구와 동일하지 않다. 물이 주로 Si–H 반응을 지배한다는 실험은 S3/S7, 건조 공기에서 막 증가 억제는 S4/S5가 지지한다. 그러나 반응차수와 실온 E_a의 독립 측정은 not found. 따라서 하나의 곡선으로 m,n,E_a까지 동시에 피팅하지 않고 미측정 온도·산소 조건은 모델 범위 밖으로 표시한다. https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.357627 ; https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 .

## 4. 측정된 성장량, 속도 및 운영 범위

### 4.1 공기 노출의 두 단계 계수

S3의 Fig. 9, Fig. 10에 표시된 적합 상수. n형 P 도핑 Si(100)/(111), RCA 후 dilute HF, 실온 공기 및 10% RH 데시케이터; PES 및 IRAS. 초기 산화 모드의 기준 두께 약 0.6 nm. 다음 수치는 서로 다른 RH에 대해 저자가 맞춘 값이지 독립 반응 실험에서 결정한 보편 상수가 아니다. 출처 전체: https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://doi.org/10.1063/1.362670 .

| Si 결정면 | RH (%) | k1 (h^-1) | k2 (h^-1) | H 신호 반감기 ln(2)/k1 (h), 계산값 |
|---|---:|---:|---:|---:|
| (100) | 10 | 0.015 | 0.006 | 46.2 |
| (100) | 20 | 0.022 | 0.008 | 31.5 |
| (100) | 40 | 0.12 | 0.06 | 5.78 |
| (111) | 10 | 0.025 | 0.004 | 27.7 |
| (111) | 20 | 0.045 | 0.010 | 15.4 |
| (111) | 40 | 0.5 | 0.007 | 1.39 |

주의: Fig. 8의 0.5, 0.05, 0.005, 0.0005 h^-1 등은 모델 예시값이며 실험 범위로 쓰지 않는다. Fig. 9의 40%는 다른 단일 단계 설명도 가능하다고 저자가 밝힌다. Fig. 10의 40% k2=0.007은 20%의 0.010보다 작다. 따라서 모든 미시 적합계수의 RH 단조증가를 법칙처럼 강제하지 않는다. 대체로 관찰된 H 소실 및 두께 증가 방향을 직접 검증해야 한다. 해당 PDF의 시각 스크린샷이 실패했으므로 위 계수는 원문 그림의 인덱스 설명에 기반하며 운영 채택 전 원본 그림을 다시 대조할 것. 정확한 시편 온도 수치, 계수 표준오차 및 반복수는 not found(해당 확인 범위). https://doi.org/10.1063/1.362670 .

### 4.2 비교 가능한 실험 수치와 비교하면 안 되는 수치

| 출처 | 준비·환경 | 관측량 | 적용 해석 |
|---|---|---|---|
| S4 Morita 1990 Fig.1, Table I | Si(100), 평균 23.7°C, 42% RH(기상 수분 약 1.2%) | n형 초기 등가 1.9 Å; n+ 4.4 Å; p+ 2.3 Å. n형 성장 중 5.4 Å, 7.6 Å 단계. 7일 공기 6.7 Å | 0.19/0.44/0.23 nm 초기값은 측정 신호 포함 등가값이지 모두 실제 산화층 두께라는 뜻이 아니다. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 |
| S4 Table I | 같은 7일, O2/N2=1/4, 수분 <0.1 ppm | 1.7 Å=0.17 nm | 산소 존재해도 건조하면 성장 억제. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 |
| S4 Table I | 같은 7일, N2, 수분 <0.1 ppm | 1.9 Å=0.19 nm | 0으로 리셋하는 것이 아니라 기존 표면 상태 유지에 가깝다. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 |
| S4 Fig.2–4 | 실온 UPW, n형 (100), DO 0.04/0.6/9 ppm; n+ 비교 | n형 9 ppm에서 16 Å 부근까지 증가; n+ 9 ppm에서 10 Å 부근 포화. n+ 0.6 ppm의 2→60분 린스 2.6→3.3 Å | n형 물속 포물선형과 n+ 포화를 구별. 2–60분 평균 증분 약 0.00121 nm/min(계산값). https://doi.org/10.1063/1.347181 ; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 |
| S5 Li 2005 Fig.4 | HF-last Si(100), 10분 UPW | DO 6–7 ppm 약 1.3 Å, 1 ppm 약 0.7 Å(그림 근사), <0.5 ppm <0.1 Å | 평균 등가두께/10분은 각각 약 0.013, 0.007, <0.001 nm/min; 초기 x=0 가정의 겉보기 값이지 독립 미분 속도가 아님. https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf |
| S5 Fig.5 | 짧은 UPW 린스 뒤 공기 23°C, 약 40% RH vs 상대적으로 건조 N2, 10분 | 공기 <0.6 Å=0.06 nm, N2 거의 0; 비교 UPW 약 1.3 Å | 질소 glove box O2 0.5%, N2 수분 <0.1%라는 저자 조건을 기록. 완전 무산소라고 가정하지 않음. https://doi.org/10.1149/1.1946487 |
| S5 Fig.7 | Si(100) p/n, 19°C, 38% RH, 16시간 | 초기 ~2 Å 후 느려지고 다시 증가; 16 h p형 ~7.1 Å, n형 ~7.5 Å(그림 판독) | 평균 증가에 불과한 값: 시작을 0으로 근사 시 p 0.044, n 0.047 nm/h. 잔류수분/초기막 교란 있음. https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf |
| S6 Tsunoda 2003 Fig.2 | n-Si(110), 저항률 0.010–0.018 Ω cm, ND 약 3×10^18 cm^-3, 1.5% HF, DI 린스, 실온 공기, SE | 3.5±0.5 Å/decade =0.35±0.05 nm/decade | ln 기반 a=0.152±0.022 nm로 환산. RH의 수치 not found. https://gunma-u.repo.nii.ac.jp/record/3533/files/JApplPhys_94_5613.pdf |
| S6 Fig.1 | SC1, NH4OH:H2O2:H2O=1:1:5, 80°C | 약 6 Å=0.6 nm 화학산화막, 빠른 형성/포화 | SC1-last는 HF-last의 x0=0과 구분. 화학산화막 SE 등가값. https://doi.org/10.1063/1.1613792 |
| S10 Gonda 1998 | H-terminated Si 공기, SE와 XPS 비교 | 100 h까지 0.7 nm/decade의 SE 성장 추세; 초기 4h XPS 산화 억제 중 SE 약 0.3 nm | 두께 측정법 간 초기 오프셋 경고. 전문 수치계열 not found. https://cir.nii.ac.jp/crid/1390282681224743808 |
| S9 Morita 1990 | P/As n+ 약 10^20 cm^-3, UPW; H2O2/Pt 등 산화종 비교 | 물의 온도가 증가하면 산화속도 증가; n+ UPW 및 n형 H2O2 조건 포화 | 공개 초록에서 구체 온도별 계수·활성화에너지 not found. https://doi.org/10.1143/JJAP.29.L2392 |

1 Å=0.1 nm. 표의 평균 성장률 및 단위 환산은 본 보고서 계산이며 원문의 국소 반응속도 상수가 아니다. 초기 측정법의 차이를 없애지 않고 출처별 관측 모델과 같이 사용한다.

### 4.3 변수별 근거의 강도 및 논쟁점

| 변수 | 확인된 사실/해당 실험 | 불확실 또는 논쟁 |
|---|---|---|
| 세정법/종단 | HF 처리 후 수소 종단, SC1의 화학산화막 생성. S8은 pH 9–10의 Si(111)에서 단일수소 종단의 매우 낮은 결함 밀도(<0.5%)를 보고. https://doi.org/10.1063/1.102728 ; https://doi.org/10.1063/1.1613792 | 모든 HF-last 레시피에 동일한 h0, x0가 성립한다는 근거 not found |
| 습도 | S3의 10%,20%,40% 조건에서 H 및 막 생성 시간변화, S4 건조 분위기 억제. https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.347181 | RH 전 범위 함수, 응축 근처 모델, 역습도 효과의 보편 반응차수 not found |
| 산소/물 | S4와 S5의 실온 실험에서 공동 존재 및 DO 변화 영향. https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 | 산소가 Si–H를 직접 제거하는 정도, 수분의 세부 원자 경로 및 활성화에너지 미확정. S3/S7은 수분의 H 결합 산화에 대한 중요성을 강조. https://doi.org/10.1063/1.357627 |
| 결정면/도핑 | S1: 수중 Si(100)이 (110)/(111)보다 빠르고 n+가 p+보다 빠른 조건; S5 p/n 초기 차이 후 장기 유사. https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng ; https://doi.org/10.1149/1.1946487 | 액상 순위를 공기 또는 다른 도핑 범위로 일반화할 수 없음 |
| 거칠기/결함 | S2는 준비 유도 거칠기와 계면 상태 밀도에 따라 초기 산화 패시베이션 안정성 변화 보고. https://doi.org/10.1016/S0169-4332(02)00923-6 | S7은 해당 시편과 IR 관측에서 미세거칠기 영향이 크지 않다고 해석. S1은 step edge에서 시작 가능성, S3은 표면 전역 반응 근사 제안. 관측량/준비법이 달라 보편적인 거칠기-속도 계수 not found. https://doi.org/10.1063/1.357627 ; https://doi.org/10.1587/e75-c_7_764 ; https://doi.org/10.1063/1.362670 |
| 온도 | S9의 수중 온도 증가에 따른 성장 가속. S4 23.7°C, S5 19/23°C 등 서로 다른 조건의 직접 결과. https://doi.org/10.1143/JJAP.29.L2392 ; https://doi.org/10.1149/1.1946487 | 동일 HF 표면·동일 pH2O·pO2에서 실온 근방 여러 온도의 분리된 성장곡선·E_a not found. 서로 다른 실험을 Arrhenius fit하지 않음 |
| 화학 분위기 | UV 오존에서는 다른 산화 경로와 결정면 영향. S1은 n+ UPW에서 HCl 첨가에 따른 억제 보고; 공개 초록의 농도 문자열이 불명확하여 숫자 미채택. https://doi.org/10.1116/1.579264 ; https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng | UV/O3, 플라즈마, 환원성 가스, HF 증기, 유기오염이 있는 상태의 일반 매개변수 not found |

정리: 확립된 것은 특정 실험에서 물/산소, 준비법, 시간의 영향이 반복 관측되었다는 점이다. 산업 관행은 필요한 표면 준비와 불필요 산화 억제, 수분·DO 제어이다(S3/S5). 아직 모델 선택 및 미시 성장기구, 포화 두께의 보편성, 온도/습도 함수가 확정된 것은 아니다.

## 5. 공개 데이터와 코드의 가용성

| 자료 | 공개 관측 데이터 | 원시값 및 코드 |
|---|---|---|
| S3 Miura 1996 | Fig.2/5 절대 두께(nm)와 수소 신호 vs 시간(h), 10/40% RH; Fig.9/10 10/20/40%의 정규화 측정점/모델/계수 | raw CSV, 원 저자의 fitting code not found. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf |
| S4 Morita 1990 | Fig.1 공기, Fig.2–4 UPW, Table I 7일 기체 수분 및 두께 직접 수치; XPS/SE 등가두께 | 그래프 페이지와 표 원문 확인; raw CSV 및 피팅 코드 not found. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 |
| S5 Li 2005 | Fig.4 DO별 10분, Fig.5 분위기별 10분, Fig.6 도핑·린스 비교, Fig.7 0–16 h 두께 시간곡선 | PDF 교정본 및 그림. 원시 반복별 데이터, 분석 코드 not found. https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf |
| S6 Tsunoda 2003 | Fig.1 SC1 시간, Fig.2 HF-etched Si(110) 자연산화 로그곡선 | 대학 저장소 PDF, 원시 CSV·광학 역산 코드 not found. https://gunma-u.repo.nii.ac.jp/record/3533/files/JApplPhys_94_5613.pdf |
| S1/S2 | 공식 초록/발췌의 방향성 및 방법 | 무료 전문 내 원래 그래프, 원시 데이터 및 코드 not found. https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng ; https://www.sciencedirect.com/science/article/pii/S0169433202009236 |

공개 GitHub 등에서 해당 HF-last 상온 분위기별 두께-시간 원시값과 검증된 동일 물리 모델을 재현하는 유지관리 코드를 찾았으나 이 조사 범위에서는 not found. 열산화 코드를 그대로 대체 구현으로 추천하지 않는다. 본 보고서의 6절 코드는 자체 작성한 재현 코드이며 원 논문의 코드가 아니다.

데이터 레코드 권고: source_url, DOI, figure, panel, specimen, prep, orientation, doping, initial_state_definition, T, RH, O2, DO, pressure, t_value, t_unit, thickness_value, thickness_unit, method, measurement_uncertainty, digitization_uncertainty, replicate_id, digitized=true/false, extraction_revision, train/holdout 역할. 그림 점만 판독할 때 선(저자 모델)을 관측점으로 등록하지 않고 로그축을 선형축으로 착각하지 않는다. 확인 못한 데이터는 null + not found, 임의 생성 금지.

## 6. 수치 실험: 한 분위기에서 적합하고 다른 분위기에 동결 예측

### 6.1 실험 설계와 출처

S4 원문 p.1273 Fig.1의 n-Si(100) 약 10^15 cm^-3 공기 곡선(빈 원)을 화면에서 근사 판독했다. 평균 23.7°C, RH 42%, 공기 수분 약 1.2%. Fig.1에서 초기값 1.9 Å(0.19 nm)를 저자가 본문에 명시했으므로 고정한다. 그래프 축의 시간은 분(log10), 두께는 Å. 비교용 Table I은 p.1274의 7일 조건으로, 원문 표의 수치 자체를 사용한다. 데이터 출처: https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 ; https://doi.org/10.1063/1.347181 .

가정: Fig.1 n형 초기값과 Table I의 조건을 비교 가능한 초기 표면으로 간주한다. 동일 시편·반복으로 보장된 것은 아니다. Table I의 도핑 상세/반복/오차 not found. 7일 공기 끝점은 같은 논문에서 나온 교차확인용이며 독립 실험실 검증이 아니다. 아래 수동 판독값은 원시측정치가 아니고 수십 분 단위 근사 및 최대 약 0.05 nm 판독 허용을 가정한 탐색용 수치이다. 특히 계단 부분은 보간 오차 가능성이 있다.

| 학습 t (min), 근사 | 관측 x (nm), 근사 | M0e 예측 x (nm), 계산 |
|---:|---:|---:|
| 60 | 0.20 | 0.248 |
| 170 | 0.23 | 0.305 |
| 650 | 0.46 | 0.406 |
| 1500 | 0.54 | 0.478 |
| 2800 | 0.52 | 0.533 |
| 5700 | 0.56 | 0.596 |
| 17000 | 0.76 | 0.695 |
| 35000 | 0.76 | 0.761 |
| 100000 | 0.81 | 0.857 |

모든 학습점은 같은 공기 조건. 모형 x=0.19+a ln(1+t/tau)에서 양의 a,tau를 최소제곱으로 적합했다. 비가중 적합은 원 논문 원시 오차가 없기 때문에 선택한 가정이다. 별도 RH 혹은 DO 점은 피팅하지 않았다. 실제 Python SciPy least_squares 계산:

- a = 0.091166 nm
- tau = 66.826 min
- A=a ln(10)=약 0.210 nm/decade(장시간 유효 기울기)
- 학습 RMSE = 0.05015 nm, 최대 절대오차 = 0.07535 nm.

다른 표면의 S6 기울기와 같다고 가정하지 않는다.

### 6.2 홀드아웃 예측 (7일 = 10080 min)

환경을 무시하는 로그 기준 M0는 위 동일 식을 모든 분위기에 사용한다. 환경 후보 M0e는 g=수분 몰분율/0.012를 적용한다. 건조 N2에 대해서도 산소 감소 효과를 별도로 넣지 않고 수분 효과만 사용한 성장 상한이다. 건조 수분 <0.1 ppm이므로 g<0.1/12000=8.333×10^-6, 유효 노출 u<0.084 min. 이 수분 1차 비례는 독립 측정 계수가 아닌 가설이며 본문에서 건조 억제를 알고 선택했으므로 엄격한 사전 블라인드 모델 검증은 아니다. 단, 숫자 적합에는 건조 두께 수치를 넣지 않았다.

| 조건 (S4 Table I) | 관측 x nm | M0 환경 무시 | M0e 환경 의존 예측 | M0e 절대오차 (근사) |
|---|---:|---:|---:|---:|
| 실내공기 수분 ~1.2%, 7d | 0.67 | 0.64791 | 0.64791 | 0.02209 |
| 건조 O2/N2=1/4, H2O<0.1 ppm, 7d | 0.17 | 0.64791 | 0.19000–0.19012 | 0.02000–0.02012 |
| 건조 N2, H2O<0.1 ppm, 7d | 0.19 | 0.64791 | 0.19000–0.19012 | 0–0.00012 |

표 관측값: https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 (Table I). 모델 예측 수치는 본 보고서 계산.

판정: 공기 대비 건조 O2/N2와 건조 N2의 관측 두께 차이는 각각 0.50, 0.48 nm이다. M0는 차이 0으로 환경 방향을 놓치고 건조 두 조건을 각각 약 0.478, 0.458 nm 과대평가한다. **환경 독립 M0 기각.** M0e는 건조에서 산화 억제 방향 및 끝점 두께가 맞는다. 단, 건조 O2/N2의 0.17 nm가 초기 가정 0.19 nm보다 작다는 점을 실제 막 제거로 해석하지 않는다. 초기 측정 오프셋/시편 차이/오차에 관한 원시 정보는 not found. 건조 두 분위기 상호 차이의 정확한 순위는 검증하지 못했다.

제안 탐색용 합격 한계: 학습 및 홀드아웃 최대오차 <=0.10 nm, RMSE <=0.10 nm, 관측 차이가 0.10 nm를 초과하는 분위기 쌍은 증가 방향 일치. 이 수치는 제품 물리 허용오차에서 정한 것이 아니라 이번 예제에서 명시적으로 선택한 연구 스크리닝 허용치이다. 결과를 보고 설계한 예이므로 사전등록된 검증 기준으로 소급하지 않는다. 이 기준의 M0e 끝점 통과를 **후보 생존**으로만 기록한다. 독립 실험, RH 중간 조건, 초기 H 신호, 온도, 장기 포화 검증이 없으므로 M0e를 운영 모델로 승인할 수 없다.

### 6.3 계산 재현 코드 (Python 3, NumPy/SciPy; 본 보고서 작성)

~~~python
import numpy as np
from scipy.optimize import least_squares

# Morita 1990 Fig. 1, n-Si(100), manual approximate read-off
# URL: https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032
t = np.array([60, 170, 650, 1500, 2800, 5700, 17000, 35000, 100000], dtype=float)
y = np.array([.20, .23, .46, .54, .52, .56, .76, .76, .81])
x0 = .19  # nm, text's initial normalized thickness
def model(p, u):
    a, tau_min = p
    return x0 + a * np.log1p(np.asarray(u) / tau_min)

fit = least_squares(lambda p: model(p, t) - y,
                    x0=[.1, 60.],
                    bounds=([0., .001], [10., 1e7]))
p = fit.x
pred = model(p, t)
print(p, pred)
print("train RMSE nm", np.sqrt(np.mean((pred-y)**2)))
print("train max abs nm", np.max(np.abs(pred-y)))
week = 7*24*60
wet = float(model(p, week))
dry_hi = float(model(p, week * .1 / 12000.))
print("wet", wet, "dry upper", dry_hi)
obs = np.array([.67, .17, .19])  # Table I, not used in fit
m0 = np.full(3, wet)
m0e_upper = np.array([wet, dry_hi, dry_hi])
print("M0 errors", m0-obs, "M0e errors", m0e_upper-obs)
~~~

원시 그래프의 좌표 정밀 추출, 반복별 오차 가중 및 정식 통계 신뢰구간은 수행하지 않았다. 실제 계산은 위 데이터로 수행했고, 출력 반올림은 보고서 표와 일치한다. 사용자의 독립 계측 요구를 만족하는 데이터셋은 아직 not found.

## 7. 정식 검증 계획 (다음 연구 루프)

### 7.1 물리 계수의 독립 측정 및 교차 검증

M1의 h(t)를 FTIR로 직접 계측하여 k1=-ln[h(t2)/h(t1)]/(t2-t1)를 얻는다(정규화 h>0, 1차 반응이 성립할 때). 초기와 경계의 x_b를 별도로 측정한다. q=(x-x_b)/(x_s-x_b)의 정의에서 x_s는 같은 조건의 충분한 장시간 초기 모드 관측으로 따로 결정한다. q와 h(t)를 함께 관측하면 qdot=k2(1-h-q)에서 k2를 적합할 수 있다. 분모가 0에 가까운 점은 정보가 부족하므로 도함수를 직접 나누기보다 전체 구간 적분을 이용한다. 이 수식들은 S3의 모델로부터 유도한 측정 설계이다. https://doi.org/10.1063/1.362670 .

권고 실험 (설계 수치, 공정 산업 표준 아님):

1. 단일 wafer preparation 및 결정면/도핑을 고정하고, 습도 10/20/40% 및 온도 고정, 초기/장시간 측정. S3 조건 재현용. 먼저 10% 조건에서 k1,k2 및 초기/포화 값을 얻되 고습 반응 함수는 별도 실험이나 명시된 가설에서 제공한다. 20% 또는 40%의 실험값은 미리 holdout으로 봉인한다.
2. 10%에서만 얻은 속도로 모든 RH에 대한 반응차수까지 알아낼 수 없다. 동일한 수분비 비례, 예를 들어 k_i(RH)=k_i(10%) RH/10%를 가설로 동결할 수 있다. 이 경우 S3 Si(100) 저자 적합계수를 사용하면 20% 예측 (0.030,0.012), 40% 예측 (0.060,0.024) h^-1로, 논문 해당 조건의 (0.022,0.008), (0.12,0.06)과 다르다. 이는 계수 전이의 경고이고 홀드아웃 두께 RMSE를 실제 계산했다는 뜻이 아니다. 원 Fig.9/10의 측정점 정밀 판독 후 두께 및 FTIR 오차로 판정한다. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf .
3. O2 존재와 수분 효과의 분리: 건조 공기, 가습 공기, 건조 N2, 가능한 가습 불활성 분위기. 동일 준비·온도·이송 방법으로 반복한다. S4 Table I 및 S5의 분위기 비교 근거: https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 .
4. 온도 의존성은 수증기 분압 및 O2 분압을 통제한 독립 온도군으로 구한다. 예시 실험점 19, 23, 30°C는 설계 가정이며 검증 범위로 주장하지 않는다. 고온/액상 효과를 실온 공기 E_a로 이전하지 않는다.
5. 초기막과 H 종단을 별도 측정하면서 1분/10분/1h/4h/8h/24h/72h/7d 등 로그 간격으로 측정한다(실험 설계 예시). 단시간과 긴시간을 모두 포함한다. 레시피별/시편별 반복수를 사전에 정하고 XPS·FTIR·SE의 반복오차를 산정한다. 기초 사례: https://doi.org/10.1063/1.362670 ; https://doi.org/10.1149/1.1946487 .
6. 보관 분위기 전환(습윤 공기→N2→공기 등)을 별도 홀드아웃으로 삼는다. 전환 시 x와 h를 리셋하지 않고 모델로 적분한다. 전환 후의 예측 성능은 공개 paired sequence 데이터 not found이므로 신규 실험이 필요하다.

### 7.2 판정 계약

사전등록할 항목: 데이터셋 해시, 측정법 및 기준 두께, train/validation/holdout 조건 분리(점 무작위 분할 대신 환경 전체 또는 웨이퍼/날짜 그룹 분리), 모델 버전, 파라미터 고정 시점, 스크리닝/제품별 허용오차, 환경 차이 검출 한계. 홀드아웃으로 모델 선택을 했다면 추가 독립 test를 확보한다.

$$e_j=\hat x_j-x_j,\quad RMSE=\sqrt{\frac{1}{N}\sum_{j=1}^{N}e_j^2},\quad MAE=\frac1N\sum_{j=1}^N|e_j|,\quad bias=\frac1N\sum_{j=1}^N e_j.$$

단위 nm, N은 해당 평가 조건의 실제 측정점 수(모델 생성 보간점 제외). 실험 반복의 독립 단위는 시편/로트/날짜이다. 동일 웨이퍼 반복 시간점들을 독립 시편 수로 과대 계산하지 않는다. 가능하면 측정 분산 sigma_j²를 반영하여 가중 잔차를 평가한다. 초기 H의 오차도 h_obs 대비 같은 방식(무차원)으로 따로 계산한다.

같은 초기상태, 동일 시각 t 및 동일 다른 경계조건의 두 분위기 A,B에 대해 D_obs=x_A-x_B, D_pred=xhat_A-xhat_B. |D_obs|가 사전 정의된 검출 한계 delta_dir를 넘으면 sign(D_pred)=sign(D_obs)를 요구하고, |D_pred-D_obs|의 허용치도 고정한다. 차이가 불확실성 이내이면 방향 미판정이지 실패나 성공의 근거가 아니다.

**거절 조건:** 두께 허용치를 초과하거나 확인된 분위기 방향을 뒤집거나 놓치면 모델을 기각한다. h까지 예측한다고 주장하는 모델은 h 기준 실패 시도 기각한다. 실험 범위를 벗어난 조건은 미검증(unsupported)이며 정상 출력으로 강제 clamp하지 않는다. 검증의 절대 허용치 및 다음 공정의 실제 영향 허용치는 제품/장비에서 독립 측정해야 한다. 공정별 보편 x_limit 및 h_limit: not found. 설계 근거: 비교할 실제 두께·H 곡선 https://doi.org/10.1063/1.362670 ; 분위기 방향 https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 ; 측정 범위 https://www.iso.org/standard/74818.html .

## 8. 시뮬레이터 구현 계약

### 8.1 이벤트 처리

- CLEAN_START: 해당 wafer/surface를 잠그고 직전 상태를 보존한다.
- CHEMISTRY_CHANGE / HF_END / RINSE_END / DRY_END: 모델 경계조건을 갱신한다. HF가 산화막을 제거하는 실제 세정 모델과 인계된 초기 등가막의 기준시점을 분리한다. 산화성 세정은 측정한 화학막을 생성하는 변환이다. 청정 Boolean만 true로 쓰지 않는다.
- STORAGE_ENTER / AMBIENT_CHANGE / TRANSFER: 해당 시각까지 이전 환경에서 적분 후 새 환경을 설정한다.
- DISPATCH_QUERY: 마지막 실제 시각까지 갱신한다. 미래 시작은 계획상의 예측으로 별도 계산하고 실제 상태를 미래로 진행시키지 않는다.
- NEXT_PROCESS_START: 실제 시작 시각까지 적분 후 공정 입구 조건(두께, 종단, 허용범위)을 판정한다. 다음 공정은 표면 상태를 바꾸는 물리 변환의 소유자이다.
- SAVE/RESTORE: h,q,x_b,x_s, u(해당 모델만), 모델 파라미터 버전, 시간, 환경 이력 인덱스, 불확실성 및 난수 상태(있다면)를 보존한다.

제안: 물류 대기 제한은 제품/후속공정 레시피가 정한 x_limit와 h_limit를 사용하여 다음 시작 예정 시각에서 상태 초과 위험으로 표현한다. t_max=inf{t>=t_now: x(t)>x_limit 또는 h(t)<h_limit}. 단조 성장 모델에서 임계시간을 탐색할 수 있으며 미래 분위기는 가정 조건으로 표시한다. 모든 웨이퍼에 일괄적인 몇 시간 제한을 하드코딩하지 않는다. 후속 에피택시·초박막 게이트 산화의 민감성 근거 https://doi.org/10.1063/1.347181 ; https://doi.org/10.1016/S0169-4332(02)00923-6 . 구체적인 DUV resist coat 수율/접착/접촉저항 대 x 함수 및 범용 큐타임 not found.

### 8.2 M1 정확 갱신 참조 코드 (자체 작성, 구간 상수)

~~~python
from math import exp, expm1

def advance(h, q, k1_per_h, k2_per_h, dt_s):
    if not (0 <= h <= 1 and 0 <= q <= 1-h + 1e-12):
        raise ValueError("invalid sequential-state fractions")
    if min(k1_per_h, k2_per_h, dt_s) < 0:
        raise ValueError("negative rate or interval")
    dt = dt_s/3600.0
    k1, k2 = k1_per_h, k2_per_h
    e1, e2 = exp(-k1*dt), exp(-k2*dt)
    d = k2-k1
    # Numerically stable divided difference of exponentials.
    if d == 0:
        phi = dt*e1
    elif d > 0:
        phi = e1*(-expm1(-d*dt))/d
    else:
        phi = e2*expm1(d*dt)/d
    h_new = h*e1
    q_new = 1-((1-q)*e2 + k2*h*phi)
    if not (-1e-12 <= q_new <= 1-h_new+1e-12):
        raise ArithmeticError("invariant violated")
    return h_new, min(1-h_new, max(0., q_new))

def thickness_nm(q, x_base_nm, x_sat_nm):
    if not (0 <= x_base_nm <= x_sat_nm):
        raise ValueError("outside initial oxidation regime")
    return x_base_nm + (x_sat_nm-x_base_nm)*q

# Example of partition/restart check, not a physical validation:
s0 = (1., 0.)
a = advance(*s0, .015, .006, 7200.)
mid = advance(*s0, .015, .006, 3600.)
b = advance(*mid, .015, .006, 3600.)
assert max(abs(x-y) for x,y in zip(a,b)) < 1e-12
~~~

이 코드는 원문의 순차 ODE를 적분하는 참조 구현이다. 6절 로그 적합은 실행했으나 이 참조 코드에 대한 실제 제품 엔진 통합/회귀 실행은 하지 않았다. 마지막 clamp는 1e-12 부동소수점 오차에만 적용하며 물리 한계를 넘은 경우의 모델 전환을 대신하지 않는다. 원 식 근거: https://doi.org/10.1063/1.362670 .

### 8.3 최소 회귀시험

| 시험 | 기대 결과 |
|---|---|
| 동일 레시피 두 웨이퍼가 서로 다른 대기시간 | 같은 시작 상태에서 실험 범위 내 길게 노출된 웨이퍼의 x가 증가하고 h가 감소하는 모드 재현 |
| 액상→건조→공기 | t 및 상태 연속; 준비 변경 외 reset 없음 |
| 건조 N2 vs 습윤 공기 | 근거 범위에서 후자의 순성장이 크다; 단순 N2 이름만으로 0 성장 확정 금지 |
| 재세정 | 실제 레시피 모델/계측 결과로 초기값과 timestamp 갱신, 이력 보존 |
| 0초 구간 및 k1=k2 | identity 및 해석적 극한 |
| tick 크기 변경/저장 복원 | 동일 경계조건 및 초기값이면 수치 허용오차 내 동일한 결과 |
| 파라미터 미측정/범위 밖 | unknown/unsupported와 근거 ID, 신뢰구간 또는 미지 상태 반환 |
| 다음 공정 늦어진 경우 | 계획 예측과 실제 시작 상태가 구별됨 |
| 측정법 차이 | XPS 등가막, SE 유효막, ICP SiO2 등가막의 구분 유지 |
| 검증 실패 | 상태 모델 구조는 유지 가능하지만 해당 파라미터/예측 모델은 운영 승인되지 않음 |

근거는 실측 방향 S3/S4/S5 및 수학적 해의 불변식이다. https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 .

## 9. 미해결 사항 및 결정 기록

- 시드 3개 중 S1, S2는 전문 열람 불가. S3는 PDF 텍스트 및 그림 설명을 열람했으나 스크린샷 실패. S4 원문 그래프 및 S5 그래프는 화면 확인. S6은 PDF 텍스트를 확인했으나 그림 화면 요청 실패. 확인된 내용 이상을 본문에 보충한 것으로 가장하지 않았다.
- 6절은 실제 수치 적합이지만 그래프 수동 근사, 한 논문 내부 조건 전이, 수분 의존형 함수의 사후 지식 사용 때문에 정식 블라인드 검증이 아니다. 건조 끝점에 대한 수치 통과와 다른 RH/온도/중간 시간 예측의 성공을 동일시하지 않는다.
- 독립적으로 측정한 k1/k2, 반응차수, E_a, 레시피/도핑별 공분산, 원시 두께-시간 CSV, 원 저자 소스코드, FOUP 내 다중 분위기 전환 검증, 공정별 허용 두께·종단 및 품질함수: not found.
- 0.10 nm 스크리닝 허용치, 1차 수분 의존 함수, x_b 오프셋, 저장 상태 필드, M1 정확 갱신과 이벤트 인터페이스는 보고서의 설계 선택으로 사용자가 별도 승인해야 한다. 실측 산업 표준 또는 사용자가 승인한 파라미터가 아니다.
- 실제 공통 물리 엔진 또는 제조 시뮬레이터의 제품 코드를 변경하거나 기존 모델과 통합 실험하지 않았다. 최종 권고는 **상태 구조 채택, M1 초기 공기 모드 검증 후보, M0e 탐색 기준 유지, M0 환경 독립형 기각, 제품 적용 보류**이다.

## 10. 권고-근거 매핑 (최종)

| ID | 권고 | 판정 및 지원 근거 URL |
|---|---|---|
| X041-R01 | clean Boolean 대신 x_ox, h, 초기 준비 및 경계조건 상태 인계 | 구조 채택. H 소실 및 산화막 형성 시간 의존: https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://doi.org/10.1063/1.347181 |
| X041-R02 | HF-last/SC1-last의 초기값 분리 및 린스·건조 계측 | 구조 채택, 초기값 레시피별 측정. https://doi.org/10.1063/1.102728 ; https://gunma-u.repo.nii.ac.jp/record/3533/files/JApplPhys_94_5613.pdf ; https://doi.org/10.1149/1.1946487 |
| X041-R03 | M1 두 상태 초기 산화, 정확 구간 적분 | 구현/검증 후보. 원문의 두 단계 식: https://doi.org/10.1063/1.362670 ; https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf |
| X041-R04 | 로그 성장 M0e와 환경 독립 M0 비교 | M0 기각, M0e 끝점 검사 생존, 정식 검증 보류. https://doi.org/10.1063/1.1613792 ; https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 |
| X041-R05 | 수분/산소/DO/온도를 별도 기록하고 다른 분위기의 계수를 분리 | 구조 채택, 반응차수/E_a 미검증. https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 ; https://doi.org/10.1143/JJAP.29.L2392 |
| X041-R06 | 결정면·도핑·거칠기·준비법 메타데이터 | 구조 채택, 보편 보정계수 보류. https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng ; https://doi.org/10.1016/S0169-4332(02)00923-6 ; https://doi.org/10.1063/1.357627 |
| X041-R07 | 실온 공기/UPW/화학/UV/열산화 프로파일 분리 | 채택. https://doi.org/10.1063/1.347181 ; https://doi.org/10.1063/1.1613792 ; https://doi.org/10.1116/1.579264 ; https://doi.org/10.1063/1.1713945 |
| X041-R08 | XPS/SE/FTIR/ICP 계측 정의 및 불확실성·등가막 구분 | 채택. https://www.iso.org/standard/74818.html ; https://doi.org/10.1143/JJAP.37.L1418 ; https://doi.org/10.1063/1.362670 ; https://doi.org/10.1149/1.1946487 |
| X041-R09 | 공개 그림과 표를 라이브러리화, 원시데이터 없는 근사값은 태그 | 채택, 원시 CSV/저자 코드 not found. https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 ; https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf ; https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://gunma-u.repo.nii.ac.jp/record/3533/files/JApplPhys_94_5613.pdf |
| X041-R10 | 한 환경 학습, 동결 후 홀드아웃 두께 및 방향 검증, 실패 시 기각 | 검증 계약 채택, 추가 독립 실험 필요. https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 |
| X041-R11 | 실제 시간의 상태와 미래 dispatch 예측 분리, 상태 저장 및 복원 | 설계 채택; 미분식 기반 시간적 일관성 근거 https://doi.org/10.1063/1.362670 ; 후속 공정 산화 민감성 https://doi.org/10.1063/1.347181 |
| X041-R12 | 제품별 x_limit/h_limit 및 재세정/보관 정책은 독립 측정 후 승인 | 보류: 보편 큐타임 not found. 후속 공정 민감성 근거 https://doi.org/10.1016/S0169-4332(02)00923-6 ; https://doi.org/10.1063/1.347181 |

