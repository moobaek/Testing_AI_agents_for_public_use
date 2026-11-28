---
id: S116-webgpt-data
question_id: S116
domain: semiconductor-processes
source: webgpt-data
title: 봉지재 충전과 경화 중 유동 정지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MOLD 행의 공정 모델·실측 연결 한계
---
# S116 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S116 연구 보고서 — 몰딩 충전–젤화 경쟁 모델의 재사용 가능한 검증 자산

조사일: 2026-11-29. 범위: 반도체 후공정 봉지재의 트랜스퍼 몰딩. 기존 일반 조사본은 GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S116/webgpt.md (읽은 blob SHA: 8784151df22e90dbe86965800c8c7085f7cb8d93). 이번에는 새로운 물리식의 일반 서베이를 반복하지 않고, 그 식을 실제로 시험할 수 있는 데이터·코드·사례와 재현성에 집중했다. Deep Research는 사용하지 않았다.

## 0. 결론: 데이터가 검증하는 물리량에 따라 승격을 나눈다

**기존의 경화 ODE + 경화·온도·전단 의존 점도 + 압력 제한 이동전면 모델은 구현 후보로 유지한다. 단, 단일 공개 자료로 전체 모델을 승인하지 않는다.** 새롭게 발견한 핵심 자산은 다음과 같다.

| ID | 새 자산 | 검증할 수 있는 대상 | 우선순위 | 원 출처 |
|---|---|---|---|---|
| D1 | NIST 2025 패키징 봉지재 물성 묶음, mds2-3698 | DSC, 시간별 유변물성, 액체–고체 전이 | 1 | https://doi.org/10.18434/mds2-3698 |
| D2 | NIST 2025 액상 봉지재 경화, mds2-3702 | 반응열·잔류열·분광학적 반응도·rheo-Raman | 1 | https://doi.org/10.18434/mds2-3702 |
| D3 | NIST 2025 필러별 젤점 OWCh, mds2-3634 및 2023 mds2-2918 | 젤 판정 알고리즘의 반례, 시간–경화 중첩 | 1 | https://data.nist.gov/od/id/mds2-3634 ; https://doi.org/10.18434/mds2-2918 |
| D4 | Taddei, 2025, Zenodo 물성·모델 자료 | 열/경화/젤/데이터 전처리 재현 | 2 | https://doi.org/10.5281/zenodo.15630144 |
| D5 | Jørgensen & Mikkelsen, 2023 DSC | 승온 및 등온 이력의 독립 홀드아웃 | 2 | https://doi.org/10.5281/zenodo.8113838 |
| D6 | Sandia 828/DEA 경화 | 경화 ODE 외삽 및 젤 전환율 재료 의존성 | 2 | https://www.sandia.gov/polymer-properties/828-dea-gelation-reaction-kinetics/ |
| F1 | Tamil et al., 2011 flip-chip MUF short-shot | 복수 전면, 협소 유로, 기포 위험 | 1 (정성) | https://doi.org/10.4071/isom-2011-WP1-Paper4 |
| C1 | KIT of-rtm-6 | 반응 유동, 경화점도, 수치 유동/재시작 | 1 (코드) | https://doi.org/10.5281/zenodo.15023782 |
| C2 | RTMsim, Julia | 유동 전면·분기·압력망 수치 비교 | 2 (코드) | https://doi.org/10.21105/joss.04763 |
| C3 | openInjMoldSim | 비등온 비뉴턴 자유표면 유동 수치 비교 | 2 (코드) | https://github.com/krebeljk/openInjMoldSim |

기존 문헌에서 이미 찾은 NIST 2023 EMC DSC(mds2-2948)는 D0로 유지하고, 이번 보고서에서는 추가 자산과 차이를 명시할 때만 인용한다. https://data.nist.gov/od/id/mds2-2948 .

이번에 새롭게 찾은 데이터도 상용 액상 봉지재, 연구용 에폭시, 섬유복합재 RTM, 열가소성 사출이라는 서로 다른 적용 영역을 가진다. **실제 고충전 고형 EMC의 동일 lot에서 독립적으로 측정한 온도·경화도·전단 점도·젤점, 실제 금형 CAD와 압력/이송 이력, 각 short-shot 전면 및 충전 완료시각까지 모두 묶인 공개 기계판독 데이터: not found.** 그러므로 이들 데이터를 서로 다른 재료끼리 섞어 가상의 검증 정답을 만들면 안 된다.

증거 등급(본 보고서 제안): A = 공개 수치 파일과 조건 및 측정법을 확보할 수 있는 실험; B = 공개 논문의 표/그림이나 조건 일부가 없는 실험; C = 공개 수치 해법/해석해 비교; D = 이종 공정 및 데이터 처리 도구. A라도 이번 조사에서 실제 다운로드·파싱·실행하지 못했으면 후보 등록만 하고 검증 통과로 표기하지 않는다. 표기 [확립]은 출처의 실측 또는 공식 명세, [관행]은 출처에서 사용된 방법, [한계]는 조건부 결과/불일치, [제안]은 프로젝트 판단이다. not found는 이번 검색 범위 내 미확보이지 존재하지 않음의 증명이 아니다.

## 1. (a) 공정 경계와 데이터가 실제로 갖춰야 하는 입력

[제안] t=0을 실제 이송 시작으로 정하고 예열의 음수 시간부터 저장한다. 데이터 구조의 핵심은 금형 장비 설정값, 수지 실제 상태, 모델 출력, 관측값을 분리하는 것이다. 예열→포트/러너/게이트→제품 캐비티→충전/유동차단→보압/경화→이형으로 분할한다. 별도 경화 시편의 시간 원점은 장비 이송 시간과 섞지 않는다. 이 구분의 공정 사례는 Tamil et al.의 Fig.1, 6, 8 및 Centellas et al.의 §II–III에서 볼 수 있다. https://doi.org/10.4071/isom-2011-WP1-Paper4 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 .

| 필요한 값 | 단위·경계 | 공개 데이터의 실례 | 현재 결측 및 보완 |
|---|---|---|---|
| 금형 벽 온도 T_w(x,t) | K, 실제 측정 위치별 시계열 | D1은 DSC/레오미터 온도; 실제 금형 아님 | 동일 lot 실제 금형 온도 지도 not found; 교정 열전대 위치/응답 기록 |
| 초기 수지온도 T_0 및 이송 중 T(x,t) | K | D1–D3는 재료 열이력 | 포트-게이트-말단 실제 온도 동시 로그 not found |
| 자유 체적 V_c, 유로 길이 L, 폭 w, 간격 h | m³, m | F1 Fig.6/12/13의 단면 치수 | 원 STEP, 실측 치수 공차, 게이트 전체 형상 not found |
| 차압 Δp=p_in−p_front | Pa | F1은 전송압을 공정 인자로 열거; C1은 수치 경계 조건 | F1 압력 시계열 not found; 포트/게이트/캐비티 압력 각각 교정 |
| 플런저 이동·속도 s_p(t), v_p(t) | m, m/s | F1 DOE에서 속도 프로파일 사용 | 수치 프로파일 not found; 엔코더/유효 단면적 저장 |
| 총 반응열 H_tot, 열유속 q | J/kg, W/kg | D0/D1/D2/D5, DSC | 각 데이터의 정규화와 baseline 확인 |
| 경화도 α, 점도 η, G′, G″ | 1, Pa·s, Pa | D1–D4; F1 계수표 | 전단 점도와 진동 복소점도 구분, 시편 초기 상태와 lot |
| 젤 시간 t_g, 유동 차단 t_b | s | D1 액체–고체 전이, D3 화학적 젤 | 실제 금형의 t_b와 동일하다는 증거 not found |
| 충전율 f, 전면 위치 x, 완료시각 t_f | 1, m, s | F1 실제 short-shot 사진; C1–C3 계산 | F1 T1/T2/T3 실제 초 단위 값과 원 사진 not found |

출처: D1 공식 물성 데이터 사전 https://www.nist.gov/metis/products ; D2 https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant-39a5e ; D3 https://catalog.data.gov/dataset/identifying-the-chemical-gel-point-of-thermoset-composites-using-optimally-windowed-chirp- ; F1 https://www.moldex3d.com/assets/2011/09/Molding-Flow-Modeling-and-Experimental-Study-on-Void-Control-for-Flip-Chip-Package-Panel-Molding-with-Molded-Underfill-Technology.pdf ; C1 https://github.com/FAST-LB/of-rtm-6 .

[제안] 독립 계수란 다른 회사 자료에서 가져온 숫자가 아니라, 검증하는 충전 시험의 결과를 사용하지 않고 같은 재료를 별도 DSC/레오미터/밀도 시험에서 얻은 계수를 뜻한다. 실제 장비 계측의 원시 데이터는 시각, 단위, 센서 위치, 계측기 모델/교정, 분해능, 표준불확도, 반복 시편 ID가 필요하다. 불확도 표기의 기준: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E .

## 2. (b) 데이터와 검증 방정식의 대응

다음은 기존 일반 조사본 모델을 검증하기 위한 최소 수식과 관측량 매핑이다. 일반적인 역사 서술이나 타 물질 계수의 나열은 하지 않는다.

### 2.1 DSC와 경화 ODE

열유속을 발열 양의 부호로 통일한다. 완전 미반응 기준 EMC 전체 질량당 총 반응열 H_tot [J/kg] 및 baseline 보정 열유속 q(t) [W/kg]에 대해

$$
\alpha(t)=\alpha_0+\frac{1}{H_{\mathrm{tot}}}\int_0^t q(s)\,ds,\quad
\dot\alpha=q/H_{\mathrm{tot}}.
$$

승온률 β=dT/dt [K/s]인 경우 α(T)−α_0=∫q(T)dT/(βH_tot). 서로 다른 필러 함량에서 수지 질량 기준과 시편 질량 기준을 섞지 않는다. 경화 ODE 후보는

$$
\dot\alpha=(A_1e^{-E_1/(RT)}+A_2e^{-E_2/(RT)}\alpha^m)(1-\alpha)^n.
$$

A_i [s⁻¹], E_i [J/mol], R [J/(mol K)], T [K], m,n,α 무차원. D1 Fig.2, D2 Fig.1–3 및 D5를 이용해 열유속·반응률·누적열을 비교한다. 총 반응열을 홀드아웃에서 읽어 정규화하면 누설이 되므로 훈련 또는 독립 측정에서 고정한다. 다단 반응은 α_heat=Σw_jα_j, Σw_j=1로 정의하되 각 w_j는 동일 질량 기준 열량 비율이고 화학적 젤 전환율이 이 합산 전환율과 같다고 가정하지 않는다.

근거: ISO 11357-5:2025 공개 설명 https://www.iso.org/standard/88107.html ; Kamal & Sourour (1973), Polymer Engineering & Science 13, 59–64, https://doi.org/10.1002/pen.760130110 ; Centellas et al. 2025 ECTC Fig.2 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 .

### 2.2 유변학과 젤점은 같은 관측량이 아니다

Cross–Castro–Macosko 후보(기존 모델, F1 표와 직접 대응):

$$
\eta_0=B_\eta e^{T_b/T},\qquad
\eta(T,\alpha,\dot\gamma)=\frac{\eta_0}{1+(\eta_0|\dot\gamma|/\tau_*)^{1-n_s}}
\left(\frac{\alpha_g}{\alpha_g-\alpha}\right)^{c_1+c_2\alpha}.
$$

η,η_0,B_η [Pa·s], T_b [K], γ̇ [s⁻¹], τ_* [Pa], n_s,c_1,c_2,α_g 무차원, α<α_g. F1에서 실제 인쇄된 식은 분모에 η_0를 쓰며 c_1+c_2α의 부호를 따른다. 출처: Tamil et al. PDF 3번째 페이지의 Table 2/식, https://www.moldex3d.com/assets/2011/09/Molding-Flow-Modeling-and-Experimental-Study-on-Void-Control-for-Flip-Chip-Package-Panel-Molding-with-Molded-Underfill-Technology.pdf .

진동 시험 관측량은

$$
\tan\delta=G''/G',\quad |G^*|=\sqrt{G'^2+G''^2},\quad
|\eta^*|=|G^*|/\omega.
$$

G′,G″ [Pa], ω [rad/s], |η*| [Pa·s], tanδ 무차원. 단위가 같다고 진동 복소점도를 실제 사출의 정상전단 점도로 치환하지 않는다. D1/D3의 역할은 점도 증가 시점과 화학적 젤 판정을 시험하는 것이지 Cross 전단계수 전체를 독립 식별하는 것이 아니다. [확립된 사례 및 한계] 필러 물리망으로 인해 tanδ의 주파수 독립성이 관측되지 않는 경우가 있다. 단일 G′=G″ 교차도 보편적인 화학적 젤 기준이 아니다. Romberg et al. (2025), Rheologica Acta 64, https://doi.org/10.1007/s00397-025-01526-7 ; Winter & Chambon (1986), Journal of Rheology 30, 367–382, https://doi.org/10.1122/1.549853 ; ISO 3219-2:2021 https://www.iso.org/standard/76033.html .

### 2.3 압력 제한 충전과 수치 비교의 경계

[제안, 평행판 뉴턴 극한의 해석 유도] h≪w, 층류, 비압축성, 균일 점도, 벽면 무슬립, 고정 차압의 단일 슬릿에서 Q=w h³ Δp/(12ηx), dx/dt=Q/(wh). Q [m³/s], x,h,w [m], Δp [Pa]. 따라서

$$
x^2(t)-x_0^2=\frac{h^2\Delta p}{6\eta}t,\quad
t_f=\frac{6\eta(L^2-x_0^2)}{h^2\Delta p}.
$$

실제 Cross 점도에서는 Q와 γ̇를 함께 계산한다. 유동망의 각 경로에 대해 물질수지, 온도/경화의 이력을 적분하고 사건 교차를 틱 내부에서 검출한다. 이 식은 평행판 해석 검증용이지 복잡한 패키지의 실험 정답이 아니다. 기존 관련 연구: Castro & Macosko (1982), AIChE Journal 28, 250–260, https://doi.org/10.1002/aic.690280213 ; 추가 공개 수치 사례 https://github.com/FAST-LB/of-rtm-6 .

RTM 코드(C1/C2)는 섬유 전성형체 내부의 Darcy 흐름이다. 단일 1D 포화 구간의 Darcy 속도 u_D=−K∇p/η [m/s], 투과율 K [m²], 다공체 빈 공간율 φ [1]일 때 이동전면 속도는 u_D/φ이고 x²−x_0²=2KΔpt/(φη)이다. 이 관계를 단순 슬릿 해석해와 비교하면 형식상 K=h²/12, φ=1이 대응하지만, 이를 섬유 투과율 측정값을 EMC 물성으로 옮기는 근거로 쓰지 않는다. Darcy 모델 사용의 사례: Aktas et al. (2016), NPL MAT82, https://eprintspublications.npl.co.uk/7091/ ; RTMsim https://doi.org/10.21105/joss.04763 .

경쟁 출력은 f=V_filled/V_c (러너 제외 실제 충전가능 체적), t_f=inf{t:f(t)≥f_req}, t_b=압력 상한/배기/젤 등으로 필요한 경로가 실제 유동 불가가 되는 첫 시각(원인 별도), M=t_b−t_f [s]로 정의한다. 젤이 관측된 국소 시각 t_g와 t_b는 일반적으로 동일하다고 두지 않는다. M이 양수이고 투입량·경로별 도달 조건이 충족되면 충전 성공 후보, 허용 오차가 걸치면 미판정. 미충전 체적 (1−f)V_c [m³]. t_f 또는 t_b가 관측구간 밖이면 censored/unknown을 유지한다. F1의 다중 전면 및 SAT 관측은 이러한 상태 구분의 근거다. https://doi.org/10.4071/isom-2011-WP1-Paper4 .

## 3. (c), (d) 새로 발견한 재료 물성 공개 데이터

### D1. NIST: 패키징 봉지재의 통합 물성 측정, 최우선

Centellas, P.; Romberg, S.; Tao, R.; Landauer, A.K.; Schoch, K.F.; Nguyen, H.G.; Holmes, G.; Stafford, G.; Soles, C. (2025), 75th IEEE ECTC, Advanced Metrology Suite for Linking Residual Stress to Fundamental Properties of Thermoset Packaging Materials, https://doi.org/10.1109/ECTC51687.2025.00078 .

- 데이터 DOI/취득: https://doi.org/10.18434/mds2-3698 ; https://data.nist.gov/od/id/mds2-3698 ; https://catalog.data.gov/dataset/data-for-advanced-metrology-suite-for-linking-residual-stress-to-fundamentalproperties-of- .
- 원문: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 . 공개 카탈로그가 수치 데이터·그림·체크섬을 열거한다. 전체 약 2.5 GB, 대부분 DIC 영상; 카탈로그 항목 122개는 체크섬과 _hold 중복 경로 등을 포함하므로 독립 실험 수가 아니다. 실제 레코드 수 및 파일별 행 수: not found.
- 라이선스: 카탈로그는 NIST 공개 라이선스 https://www.nist.gov/open/license 를 명시한다. 개별 자료의 제3자 저작권/표시 및 동봉 license 확인 후 재배포; IEEE 논문 PDF와 데이터의 이용조건은 구분한다.
- 시료: 상용 액체 봉지재, Table I SDS의 silica 61–70 mass%, 여러 에폭시 및 잠재성 경화제. -40 °C 보관 후 실온 해동. 고체 EMC pellet의 물성과 동일하지 않다.
- DSC 조건: §III.A, 미경화 시편 약 10–15 mg, 40 μL 밀봉 팬, 질소, -40~300 °C, 0.5/1/5/10 °C/min. 온도 표준불확도 약 ±1%, 열유속 약 ±3%로 저자 명시(온도 % 기준을 임의로 °C 절대 오차로 환산하지 말 것). 권장 경화 이력 100 °C 60 min + 165 °C 60 min.
- Fig.2a에는 10 °C/min 실측과 4단계 반응 피팅(R²=0.9994), Fig.2b의 열유속은 실측/예측, 표시된 전환율은 모델 예측이다. 본문은 1차 유지 종료 시 예측 경화도 20% 미만, 최종 약 87%라고 설명한다. 이를 독립 실측 전환율로 사용하면 순환 검증이다. 수치 모델 전체 계수와 공분산, 모든 속도의 원시 파일 행 수: not found.
- Fig.3 유변물성의 저자 보고 불확도 최대 ±7%, G″ 최소 부근 70–80 °C 최대 ±20%. Fig.4a 100 °C의 OWCh 액체–고체 전이 약 67 min(참고 관찰; 다른 시료의 생산 몰딩 젤 시간 아님). 비경화 유사 재료로 OWCh와 기존 주파수 스윕을 비교한 오차 약 ±10%는 각 젤 시간의 교정불확도가 아니다. DIC 영상은 상관관계 손실에 따른 결측도 존재한다. 근거: 위 논문 §II–IV, Fig.3–4.
- 데이터 위치(카탈로그 distribution에서 확인; 파일 내용은 미파싱):

| 파일/그림 | 얻는 값/사용 | 다운로드 URL |
|---|---|---|
| DSC Fig.2a inset | α(T), 실측/피팅 구별 | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/DSC_data/Figure%202a%20inset-conversion%20rate%2010_MIDAS.xlsx |
| DSC Fig.2a sum | 반응률과 피팅 분해 | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/DSC_data/Figure%202a-sum%20pf%20peaks%20rate%2010_MIDAS.xlsx |
| DSC Fig.2b | 이중 등온 경화 스케줄 열유속 홀드아웃 | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/DSC_data/Figure%202b-schedule%201_MIDAS.xlsx |
| rheology Fig.3 | 램프/유지/냉각 moduli | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/Rheology_data/Fig%203%20-%20Moduli%20during%20ramp%2C%20hold%2C%20and%20cool.csv |
| rheology Fig.4a | tanδ(t,ω) | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/Rheology_data/Fig%204%20-%20OWCh%20-%20TanDelta%2C%20time%2C%20frequency.csv |
| rheology Fig.4 | 10 rad/s에서 modulus | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/Rheology_data/Fig%204%20-%20OWCh%20-%20moduli%20at%2010%20rad%20per%20s.csv |
| 메타데이터 | 열·단위·실험 이력 확인 | https://data.nist.gov/od/ds/ark:/88434/mds2-3698/README.txt ; https://data.nist.gov/od/ds/ark:/88434/mds2-3698/Rheology_data/rheology_data_notes.txt |

[제안] 2.5 GB 전량을 처음부터 받지 말고 README, DSC Fig.2, rheology Fig.3/4와 체크섬을 먼저 수집한다. _hold 하위 복제 파일은 이름이 다르더라도 해시 기준 중복을 제거한다. 파일별 열의 물리 단위, 측정/예측 라벨은 NIST 공식 데이터 사전 https://www.nist.gov/metis/products 와 대조한다. W/mg, W/g, W/kg 및 %/min, 1/s가 혼재할 수 있으므로 파일 실제 단위로 변환한다. README 다운로드는 이번 웹 도구에서 cache miss였으며, 원시 CSV/XLSX 파싱·수치 재현은 미실행이다. **판정 A 후보(재료 하위모델), 전체 충전 검증은 불가.**

### D2. NIST: 액상 봉지재 DSC·FTIR·Raman·rheo-Raman

Kotula, A.P.; Tao, R.; Tu, J.; Lee, Y.; Holmes, G. (2025), 75th IEEE ECTC, https://doi.org/10.1109/ECTC51687.2025.00303 ; NIST 원문 링크 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959539 ; 서지·초록 https://www.nist.gov/publications/advanced-characterization-cure-kinetics-liquid-encapsulant .

취득: https://doi.org/10.18434/mds2-3702 ; https://data.nist.gov/od/id/mds2-3702 ; https://catalog.data.gov/dataset/advanced-characterization-of-the-cure-kinetics-of-a-liquid-encapsulant-39a5e . 2025-05-15 공개, 카탈로그 항목 11개(파일·설명·탐색기 포함), 공개 라이선스 https://www.nist.gov/open/license . 전체 바이트, 반복 횟수, 개별 계측불확도 및 행 수: not found. 원문 PDF 접근 실패로 상세 실험 조건은 확인한 메타데이터와 기관 초록에 한정한다.

| 직접 얻을 파일 | 검증 역할 | URL |
|---|---|---|
| Figure 1 Conversion rate | 승온 속도별 반응속도 | https://data.nist.gov/od/ds/mds2-3702/Figure%201-Conversion%20rate.xlsx |
| Figure 2 Conversion | 누적 전환율 | https://data.nist.gov/od/ds/mds2-3702/Figure%202-Conversion.xlsx |
| Figure 3 Residue heat | 잔류반응열, 경화 미완료 | https://data.nist.gov/od/ds/mds2-3702/Figure%203-Residue%20heat.xlsx |
| Figure 4 FTIR spectra | 시간별 화학 반응 성분 | https://data.nist.gov/od/ds/mds2-3702/Figure%204-FTIR%20spectra.xlsx |
| Figure 6 Raman spectra | 시간별 Raman 스펙트럼 | https://data.nist.gov/od/ds/mds2-3702/Figure%206-Raman%20spectra.xlsx |
| Figure 7 Rheo-Raman data | 화학 반응 및 유변물성 대응 | https://data.nist.gov/od/ds/mds2-3702/Figure%207-Rheo-Raman%20data.xlsx |

[확립된 출처의 결론] 정해진 경화 레시피가 모든 반응의 완료를 보장하지 않는다. [제안] 경화 ODE가 DSC 적분은 잘 맞지만 스펙트럼별 반응 순서를 놓치는지 점검한다. 다단 반응 모형의 필요성을 평가할 수 있다. D1과 D2를 동일 lot/같은 조성의 독립 반복으로 간주할 수 있는 증거: not found. 동일한 연구진·자료 공유가 있을 수 있으므로 원료와 시험 ID를 확인해 별도 증거로 중복 계수하지 않는다. 실제 금형의 압력/충전 데이터는 없다. **A 후보(화학–유변 매핑).**

### D3. NIST: 젤점 판정의 필러 반례와 연결된 수치 데이터

Romberg, S.K.; Lehrman, S.; Seppala, J.; Kotula, A.P. (2025), Rheologica Acta 64, https://doi.org/10.1007/s00397-025-01526-7 ; 기관 원문 https://www.nist.gov/publications/identifying-chemical-gel-point-epoxy-fumed-silica-composites-using-optimally-windowed .

취득: https://data.nist.gov/od/id/mds2-3634 ; ZIP https://data.nist.gov/od/ds/mds2-3634/ALL%20DATA.zip ; README https://data.nist.gov/od/ds/mds2-3634/README.txt . 카탈로그 https://catalog.data.gov/dataset/identifying-the-chemical-gel-point-of-thermoset-composites-using-optimally-windowed-chirp- . 2개 공개 리소스, 크기/시편별 샘플수/정량 계측불확도 not found. 라이선스 https://www.nist.gov/open/license . 연결 선행 데이터 mds2-2918: https://doi.org/10.18434/mds2-2918 ; ZIP https://data.nist.gov/od/ds/mds2-2918/ALL%20DATA.zip ; README https://data.nist.gov/od/ds/mds2-2918/README.txt . 카탈로그 https://catalog.data.gov/dataset/simultaneous-rheology-and-cure-kinetics-dictate-thermal-post-curing-of-thermoset-composite .

[확립된 실험 조건] Epon 826 (DGEBA)+Jeffamine D-230, fumed silica 질량비 0%, 2.5%, 5%, 10%, 70 °C 등온 경화. mds2-3634에는 네 조성의 OWCh가 포함되지만 유변물성–전환율 관계는 2.5%만 포함한다. 나머지 세 조성 관계는 mds2-2918에 있다. 이는 연결된 데이터이므로 서로 완전히 독립인 네 종류의 검증이라고 과장하지 않는다.

[한계/조건부] 약한 필러 망에서는 주파수 독립 tanδ 등 여러 기준이 나타나지만 강한 물리망에서는 해당 교차가 사라질 수 있다. 논문은 relaxation time 발산과 tanδ 피크가 비교 지표가 될 수 있음을 보인다. 관련 독립 비교 연구 Romberg, Roberts, Snyder & Kotula (2024), ACS Applied Polymer Materials 6, https://doi.org/10.1021/acsapm.4c00607 ; https://www.nist.gov/publications/evaluating-models-predict-epoxy-conversion-using-rheological-properties 는 점도 발산 모델의 젤 이후 한계와 GEM 모델을 논의한다.

[제안] 각 시간 창에서 tanδ의 log-frequency 기울기 또는 시간–경화 중첩의 상대 relaxation time을 구하고, 기준이 충돌하면 chemical_gel_unknown으로 기록한다. D3의 70 °C, 낮은 필러 비율과 실제 EMC 고온·고충전 상태는 별개다. D3로부터 α_g를 EMC 상수로 복사하거나 화학적 젤이 금형 압력 한계와 같다고 선언하지 않는다. ZIP 내부 파일 및 그림별 수치표 위치와 기기 오차 상세는 README 취득 후 확인해야 하며 이번에는 not found. **A 후보(젤 판정 반례).**

### D4–D6. 이종 에폭시에서 재현성·코드 시험용 자산

| ID 및 서지 | 취득·크기·라이선스 | 재사용 가능성 | 결함/한계 |
|---|---|---|---|
| D4 Francesco Taddei (2025), Zenodo v1, 관련 논문 https://doi.org/10.1002/pc.70613 ; https://doi.org/10.1016/j.compositesa.2025.109283 | https://zenodo.org/records/15630144 ; 120.6 MB, 개별 파일 MD5 제공; 라이선스 표기 및 전체 파일 수 not found(429로 직접 페이지 재접근 실패) | DSC 처리, 열물성 모델, 젤 시험 파일, 재료 모델 코드의 상호 비교 | 반도체 EMC인지 입증 not found. 원 README, 계수 범위, 기기 정확도, 원시 데이터 행 수 not found. MATLAB/Excel 코드 실행 필요 |
| D5 J.K. Jørgensen, L.P. Mikkelsen (2023), Zenodo v1, Jørgensen, Mikkelsen & Andersen, IOP Conf. Ser. Mater. Sci. Eng. 1293, 012015, https://doi.org/10.1088/1757-899X/1293/1/012015 | https://zenodo.org/records/8113838 ; 32.6 MB; 공개 데이터. 구체적 라이선스 not found | 동적 2–20 K/min, 등온 40–100 °C, 등온 후 Tg 60/80/100 °C. 열이력 외삽 검증 | 풍력 블레이드용 에폭시. 충전·압력·젤 및 점도 자료가 아님; 계측기 불확도/원시 열 파일 구조 not found |
| D6 Sandia National Laboratories, Polymer Properties, 828/DEA Gelation Reaction Kinetics (저자·연도 not found) | https://www.sandia.gov/polymer-properties/828-dea-gelation-reaction-kinetics/ ; 65/75/85/95 °C 다운로드 표, 총 파일 크기·데이터 라이선스 not found | Q2000 DSC 시간(s), 반응진행도; 4개 등온 시험 중 한 온도 홀드아웃 | 사전 반응 이후 자료, 반응열 약 260 J/g 및 젤 전환율 약 2/3은 이 재료의 값; 온도에 따라 반응 경로가 변화함. 실제 EMC 계수로 사용 금지 |

D4 공개 레코드의 구체적인 재현 시작점은 ExpDat_Gelation_iso100_oscillation.txt, Analyzer_dynamic.m, Analyzer_isothermal_120_140.m, Analyzer_isothermal_90_100.m, Analyzer_isothermal_90_100_spike_correction.m, Cp_model.xlsm 이다. 파일명이 spike correction을 나타내므로 원시 신호와 보정 결과를 구분해야 한다. 실제 어떤 스파이크가 발생했으며 보정이 정당한지는 파일 미열람으로 not found. 출처 https://zenodo.org/records/15630144 .

D5의 파일명 예: Dynamic_1_D10_enthalpy_2kmin.csv, Dynamic_2_D11_enthalpy_5kmin.csv, Dynamic_3_E1_enthalpy_10kmin.csv, Dynamic_4_D12_enthalpy_15kmin.csv. 메타데이터 https://orbit.dtu.dk/en/datasets/isothermal-and-dynamic-dsc-dataset-for-an-epoxy-resin-system-for-/ . DSC 모델의 일반성 시험은 가능하지만 생산 EMC 검증 등급은 아니다. 이종 물질 데이터는 각각 별도 material_id로 저장한다.

## 4. (a), (c), (d) 신규 실제 short-shot 및 물성표: F1

Jonathan Tamil, Siew Hoon Ore, Kian Yeow Gan, Yang Yong Bo, Geraldine Ng, Park Teck Wah, Nathapong Suthiwongsunthorn, Surasit Chungpaiboonpatana (2011), 44th International Symposium on Microelectronics, IMAPSource Proceedings 2011(1), 673–682, https://doi.org/10.4071/isom-2011-WP1-Paper4 .

- 발행처 https://imapsource.org/article/56544-molding-flow-modeling-and-experimental-study-on-void-control-for-flip-chip-package-panel-molding-with-molded-underfill-technology ; 발행처 PDF https://imapsource.org/article/56544.pdf ; 열람한 제조사 호스팅 PDF https://www.moldex3d.com/assets/2011/09/Molding-Flow-Modeling-and-Experimental-Study-on-Void-Control-for-Flip-Chip-Package-Panel-Molding-with-Molded-Underfill-Technology.pdf .
- 크기: 논문 10쪽(서지 673–682), 실제 short-shot 사진 3개(T1/T2/T3), SAT 비교 4개 행(Row 1–4). 원 사진 해상도/파일 크기 및 독립 시편 수 not found. 라이선스: 공개 열람 가능한 논문, 데이터·사진의 별도 재사용 허락 not found. 원 그림의 재배포보다 원 링크 및 자체 추출 수치의 출처 표시를 우선하고 필요시 권리 확인.
- 공정: flip-chip panel molded underfill, 다이 0.15 mm, 하부 간극 0.10 mm, 총 몰드 높이 0.53 mm; 이에 대응하는 상부 간극 0.28 mm(Fig.6/12). 여러 경로를 별도로 표현하는 데 유용. 별도 시뮬레이션 비교 Fig.13의 0.33 mm 다이에서는 위/아래 간극 각각 0.10 mm. 이는 산업계 전체의 허용 형상 범위가 아닌 사례.
- PDF 세 번째 페이지의 Table 1(경화 피팅) 및 Table 2(점도 피팅), Fig.3–5(경화/점도 곡선). §2 본문 DSC 5, 10, 20, 40 °C/min. 점도 시험은 평행판 레오미터, 온도 상승률 10, 20, 40, 60 °C/min; 실제 PDF 문장의 전단률 표기는 "1, 2,5, 5, 10 1/s"로 읽혀 2.5인지 2와 중복 5인지 불명확하다. 원시 실험 레시피 not found. Fig.3 범례는 10/58/105/153/200 °C/min으로 본문의 측정 속도와 다르다. 계산 곡선인지 추가 실험인지를 추정해 실측으로 분류하지 않는다.

### F1.1 새 계수 세트, 단위 교정 시험으로만 채택

PDF 이미지의 표/식을 직접 확인했다. Table 1의 A,B는 두 경화항의 전지수, T_a,T_b는 활성화 온도 E/R이다. Table 2의 B는 별개의 점도 인자다. 계수는 표의 원 단위를 변환한 값이며 신뢰구간이 아니다.

| 모델 계수 | 원 표 또는 SI 변환 | 적용 조건 |
|---|---:|---|
| m, n (경화 차수) | 0.50467, 1.0207 | MUF sample A, DSC 피팅 |
| A_1, A_2 [s⁻¹] | 1.7751×10³, 1.7746×10⁵ | 위와 동일 |
| E_1/R, E_2/R [K] | 7036.9, 7037.2 | E_i=R·(E_i/R) |
| n_s | 0.09683 | Cross 점도 |
| τ_* [Pa] | 200 (원 2000 dyn/cm²) | 전단응력 척도 |
| B_η [Pa·s] | 6.263×10⁻⁴⁴ (원 6.263×10⁻⁴³ g/(cm·s)) | η_0=B_η exp(T_b/T) |
| T_b [K] | 49370 | 점도 온도 척도 |
| c_1, c_2 | 1.818, −5.521 | 지수 c_1+c_2α |
| α_g | 0.25 | 피팅 표 값, 독립 젤 시험 증거 not found |

출처: https://www.moldex3d.com/assets/2011/09/Molding-Flow-Modeling-and-Experimental-Study-on-Void-Control-for-Flip-Chip-Package-Panel-Molding-with-Molded-Underfill-Technology.pdf (PDF 3쪽). 1 dyn/cm²=0.1 Pa; 1 g/(cm·s)=0.1 Pa·s, 이는 차원 변환이다. 물성 계산 시 작은 B와 큰 지수는 log η_0=log B_η+T_b/T 형태가 안정적이다. 피팅 표는 물성 시험으로부터 추정되었지만 독립 젤점, 계수 공분산, 검증용 미사용 레시피와 해당 원시 계측: not found. 위 α_g=0.25와 D6 약 2/3은 다른 화학계와 경화도 정의의 값이다. 그 사이를 보편 EMC α_g 범위로 등록하지 않는다. 실제 운전범위 밖에서는 점도 외삽·필러 분리·유동전면 및 반응 경로 차이로 오류가 날 수 있으므로, 원시 시험 범위를 모르는 상태에서는 production-valid 도메인을 비워 둔다.

### F1.2 그림의 오류 및 원 데이터 복구 계약

PDF 4쪽 Table 2의 실제 사진은 오른쪽, 컬러 시뮬레이션은 왼쪽에 있는데 인쇄된 열 제목은 반대로 되어 있다. PDF 5쪽 SAT 4행 비교 표의 캡션도 Table 2로 반복되지만 본문에서는 Table 3이라 부른다. 이것은 원본을 눈으로 확인한 구체적 결함이다. 파일 자동 추출기가 제목만 믿으면 관측과 예측이 뒤바뀐다. 실험 사진은 T1<T2<T3의 순서만 사용할 수 있다. 실제 T1/T2/T3의 초 단위 수치, 이송 압력 및 온도의 시간 이력, 원시 SAT 데이터와 교정, 사진 축척·광학 왜곡·시편 반복성: not found. Fig.7의 전면 컬러맵과 Fig.15/16/20/21의 유동 그림은 시뮬레이션 출력이지 추가 독립 실측이 아니다.

[제안] 이미지 추출 허락 확인 후 오른쪽 사진을 관측 마스크 M_obs, 왼쪽은 상용 계산 비교 마스크 M_ref로 표기한다. 각 사진의 모서리로 좌표 정합, 광택/다이 경계 때문에 애매한 픽셀은 별도 uncertain mask. 상부 관측만으로 하부 충전 완료를 선언하지 않는다. SAT의 기포 검출이 보완 지표다. 순서·전면 형태·상하 유로 분리 필요성은 평가할 수 있으나 실제 초 단위 모델의 타당성은 확인할 수 없다. **B 등급(정성 또는 제한된 사진 측정).** 출처 동일 PDF, Fig.6–8 및 short-shot/SAT 표.

추가 발굴 후보: A.B. Spoelstra (1992), Eindhoven University of Technology EngD thesis, 4.31 MB, https://research.tue.nl/en/publications/transfer-moulding-of-reactive-materials-application-to-encapsulat ; 공개 PDF https://pure.tue.nl/ws/portalfiles/portal/4271076/389341.pdf . 대학 서지와 본문 검색 색인의 short-shot 시각화 설명은 확인했으나 이번에 원 그림 및 시험 표의 상세를 직접 검토하지 않았으므로 정량 자산으로 등록하지 않는다. 라이선스, 원 그림 데이터 및 계측불확도 not found. 차후 확인 후보이지 이번 검증 결과가 아니다.

## 5. 공개 코드 및 벤치마크 인스턴스

### C1. of-rtm-6 — 경화 유동을 포함한 공개 참조 계산

Bernath, A.; Seuffert, J.; Dietrich, S.; Poppe, N.; Magagnato, D.; Wittemann, F.; Henning, F.; Kärger, L. (2024), KIT software, https://doi.org/10.5281/zenodo.13327698 . 고정 릴리스 v1.0.2(2025-03-14) https://zenodo.org/records/15023782 ; 60.9 MB ZIP, MD5 e8e4017c568b05e8b9fdb3e86535ef21, Software Heritage swh:1:dir:59246e3d940b677d2d50a9b95b53a9ff904f0759. 소스 https://github.com/FAST-LB/of-rtm-6/tree/v1.0.2 ; README https://github.com/FAST-LB/of-rtm-6 . GPL-3.0-or-later (README 명시). OpenFOAM Foundation 6 의존. 외부 솔버 독립 실행을 우선하고 코드 재배포는 GPL 조건 별도 검토.

| README의 튜토리얼 | 검증 가능 | 검증 불가 |
|---|---|---|
| Brinkman | 다른 투과율 구간에서 압력 및 속도 | EMC 실제 점도·젤 |
| Bruschke | 다른 섬유 배향을 갖는 분할 평판의 전면 | 반도체 다이·배선 구조의 실측 |
| IRTM_test, CRTM_test | 사각 평판 일정 유량, 50% 충전 상태에서 압축 단계로 연결, pressures.gnu 해석 비교 | 실제 EMC 압축 몰딩 형상/물성 |
| L-Section | L형 경로의 경화 및 경화 의존 점도와 이동 전면의 결합 | 실제 금형 short-shot 정답 |

출처: 위 README 튜토리얼 목록. 고정 버전의 코드를 다운로드하고 OpenFOAM 6 환경에서 실행하는 순서를 재현 명세로 삼는다. 위 튜토리얼의 정확한 메시 셀 수/시간 이력/출력 점 개수: 소스 압축을 열지 않아 not found. 원 연구 실험에 대응하는 EMC 정답 세트도 not found. 알려진 적용 차이: 섬유 배향/함량에 따른 투과율이 주요 물리량이다. 데이터·코드를 동일한 산업 물성으로 취급하지 않는다. **C 등급.**

### C2. RTMsim — 저차원 유동망과 가까운 유한면적 참조

Christof Obertscheider & Ewald Fauster (2023), Journal of Open Source Software 8(84), 4763, https://doi.org/10.21105/joss.04763 ; https://joss.theoj.org/papers/10.21105/joss.04763 . 소스 https://github.com/obertscheiderfhwn/RTMsim , 문서 https://obertscheiderfhwn.github.io/RTMsim/build/ . 코드 GPL-2.0로 저장소 표기, 논문 CC BY 4.0로 JOSS 표기(코드와 논문 라이선스 다름). 소프트웨어 아카이브는 JOSS 링크에서 취득 가능. 압축 크기, mesh 수, 독립 실험 수 not found.

README에 따르면 Julia 1.8에서 개발·시험되었으며 Pkg.add(url="https://github.com/obertscheiderfhwn/RTMsim",rev="1.0.4")로 논문에 대응하는 버전을 설치, Pkg.test("rtmsim")로 테스트. inputfiles, meshfiles, src, test를 보관. 얇은 구조의 중간면 triangular mesh에 두께·투과율·공극률 및 주입 경계를 지정하는 방식은 TAKT CAD 유로 어댑터의 참조 사례다. 코드 확장 가능성을 이미 EMC 경화 모델 구현·검증 완료로 읽지 않는다. 열경화 EMC의 젤/재료 데이터 not found. **C 등급.**

### C3. openInjMoldSim — 열가소성 유동 참조, 경화 검증 제외

João Pedro, Bruno Ramôa, João Miguel Nóbrega, Célio Fernandes (2020), Fluids 5(2), 84, https://doi.org/10.3390/fluids5020084 ; https://www.mdpi.com/2311-5521/5/2/84 . 소스 https://github.com/krebeljk/openInjMoldSim ; README 버전 v7.2, OpenFOAM 7(Foundation). 저장소의 LICENSE.md https://github.com/krebeljk/openInjMoldSim/blob/master/LICENSE.md ; README는 GPU License라고 표기하므로 GPL의 오기 가능성이 있으나 라이선스 원문을 웹에서 가져오지 못했다. 따라서 정확한 라이선스와 배포 조건은 not found로 표시하고 확인 전 통합 배포를 보류한다. ZIP 바이트, 시편 수 및 수치 정답 파일 수 not found.

README의 dogbone 예제는 솔버 Allwmake, 예제 AllMesh/AllRun, paraFoam으로 확인. 비등온 비뉴턴 자유표면, Cross-WLF, 압력·유동 경계 검증에만 사용한다. 열가소성의 냉각/고화와 열경화성의 반응 젤화는 다르며 그 모델을 EMC 젤점 모델로 쓰지 않는다. 산업 사용의 불편함을 README 자체가 인정한다. 논문 전문 접근은 429로 실패하여 논문이 보고한 정량 검증 오차는 이번에 not found. **C/D 등급.**

### B1. 국제 실험실 간 투과율 벤치마크 — 측정계수 불확도 사례

Yong, A.X.H.; Aktas, A.; May, D. et al. (2021), Composites Part A 148, 106480, https://doi.org/10.1016/j.compositesa.2021.106480 ; https://www.sciencedirect.com/science/article/pii/S1359835X21002025 . 26개 기관이 실리콘 오일을 사용해 두 유리섬유 직물, 목표 섬유 체적분율 46/50/54%에서 투과율을 측정했다. 기관 간 결과가 최대 약 두 자릿수 차수에 걸쳐 산포했다. 이 수치를 EMC 압력계수의 불확도로 적용하지 않는다. 공개 초록 및 서지 확인, 원 수치 데이터/라이선스/다운로드 크기 not found. 관련 선행 조사 Aktas, Sims, Lira & Stojkovic (2016), NPL Report MAT82, PDF 314 kB, https://eprintspublications.npl.co.uk/7091/ . [제안] 유동저항을 피팅하기 전 기하·계측·시험 조건을 고정하는 절차의 참고. **D 등급.**

### B2. 경쟁/데이터 대회 검색 결과 및 오용 차단

검색 표현: semiconductor transfer molding short shot dataset, mold fill gel time benchmark, resin transfer molding benchmark open source, epoxy DSC rheology gelation Zenodo, injection molding defect benchmark challenge. 반도체 EMC의 실제 충전 완료와 젤화를 동시에 판정하는 공개 대회/리더보드/표준 검증 인스턴스는 not found. 단순 결함 이미지 분류와 최종 무게 예측은 해당 모델의 물리 검증이 아니다.

예를 들어 OPPIM 열가소성 사출 프로젝트는 공정 파라미터·무게·CAD 및 결함 자료를 열거한다. 프로젝트 허브 https://zenodo.org/records/24156514 에 따르면 영상·COCO 마스크 기록 https://doi.org/10.5281/zenodo.20322729 는 약 66 GB 원영상과 관련 데이터가 있으며 2027-12-31까지 embargo. 열람 당시 원시 영상 공개 취득 불가. 구체 라이선스 not found. 공개 가능 공정 자료 https://doi.org/10.5281/zenodo.20309380 와 별도 PP 정리 자료 https://zenodo.org/records/23684263 는 최종 결함/공정 데이터이지 반응성 EMC의 젤시각·시간별 충전 전면이 아니다. 별도 채택 대상에서는 제외한다.

## 6. (e) 홀드아웃 검증 사례: 기존 NIST 2023 검증과 중복되지 않게

모든 사례는 다음 조건에서만 실행 가능하다. 원 파일 취득 및 열 정의·시편 구분을 검증하고, 훈련 데이터의 SHA256, 모델 버전, 단위, 수치 적분 오차, 판정 계약을 봉인한다. 본 보고서에는 일부 문헌 관측 결과가 공개되어 있어 보고서 작성자에게 블라인드는 아니다. 미래의 독립 실행 담당자/평가 담당자를 분리한다. 실행 결과: not found(미실행).

### H1. DSC의 등온 이력 일반화: D5

| 항목 | 사전 지정 |
|---|---|
| 재료·자료 | Jørgensen & Mikkelsen의 풍력용 에폭시. https://zenodo.org/records/8113838 |
| 훈련 | 동적 2–20 K/min 계열, 등온 중 80 °C 제외 모든 사용 가능한 온도. 데이터 취득 후 동적/등온 시편의 동일 원료와 측정 정의 확인 |
| 홀드아웃 | 80 °C 등온 이력 전체(실제 승온 및 장비 안정화 구간을 input T(t)로 사용), nominal T=353.15 K |
| 초기값 | 원료 초기 상태와 훈련에서 고정한 α_0. holdout 측정 반응열·피크로 초기값 보정 금지 |
| 출력 | q(t) [W/kg], 누적열 H(t) [J/kg], α(t) [1], 사전 정의 α=0.5의 도달시간 [s]; 미도달 시 right-censored |
| 비교 | 원 실험 CSV의 열유속·시간, 실제 시편 온도. 측정 온도 이력 및 80 °C의 등온 DSC 원파일이 실제 존재하는지는 취득 후 확인; Tg 측정만 있고 독립 DSC 열유속이 없으면 미판정, 사후 온도를 임의 선택하지 않고 별도 버전으로 변경 |
| 불확도 | 80 °C 실험 계측기 교정/반복성 not found. 공개 값이 없다면 정량 오차는 기록하되 산업 정확도 승인 금지 |

D5 메타데이터가 40–100 °C 등온과 80 °C 경화 후 Tg를 명시한다. 이 자료를 동일 EMC 검증이라고 간주하지 않는다. 관련 논문 https://doi.org/10.1088/1757-899X/1293/1/012015 .

### H2. 실제 패키징 액상 봉지재의 다단 열이력: D1

훈련: D1에 실제 공개된 독립 승온 실측 계열만 사용. 10 °C/min Fig.2a의 실측과 피팅선을 구별한다. 한 승온 곡선만 확보된다면 여러 반응의 모든 계수 식별을 주장하지 않고 독립 물성 구속 또는 추가 데이터가 확보될 때까지 보류. 홀드아웃: Fig.2b 전 구간, 100 °C 3600 s 및 165 °C 3600 s(명목), 전이 램프는 실제 온도 기록을 입력으로 삼는다. 전이 램프 원 이력 not found이면 순간 점프를 원 실험과 같다고 주장하지 않는다. 목표는 실측 열유속 W/kg, 열량 J/kg 및 피크 시각 s. 논문 예측 α를 실제 정답으로 채택하지 않는다. 열유속 불확도는 원 논문 ±3% 표준불확도를 참고하되 baseline, 적분, 표본 간 변동을 별도 산출한다. 파일: https://data.nist.gov/od/ds/ark:/88434/mds2-3698/DSC_data/Figure%202b-schedule%201_MIDAS.xlsx ; 논문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959548 .

### H3. 필러가 있는 경우의 젤 판정 반례: D3

훈련: 0 및 2.5 wt% 데이터로 사전 결정한 tanδ 주파수 기울기/relaxation time 알고리즘과 기준을 고정. 홀드아웃: 10 wt% fumed silica, Epon 826/Jeffamine D-230, T(t)=343.15 K 명목 70 °C 등온 전체. 시편 반응 시작의 실제 온도/시간 원점과 raw data는 README로 동결. 5 wt%는 별도 최종 시험 후보로 남긴다. 출력: 젤점 추정 t_g [s], α_g [1], tanδ 기울기 [1], 젤 검출 가능/불가/미판정; 실제 α 변환의 calibration은 mds2-2918의 별도 유변–전환 데이터에서 가져올 경우 그 시편 ID를 기록한다. 저자 방법의 relaxation-time 기준과 비교할 수 있지만 동일 신호에서 도출한 추정량끼리의 일치이지 독립 화학 젤 직접 계측은 아니다. 기기별 t_g 불확도 not found. 출처: https://data.nist.gov/od/id/mds2-3634 ; https://doi.org/10.18434/mds2-2918 ; https://doi.org/10.1007/s00397-025-01526-7 .

### H4. 충전 전면 코드 벤치마크: C1 및 별도 해석해

C1은 L-Section 전체를 테스트로 남기고 Brinkman, Bruschke 및 별도 해석해에서 수치 매개변수만 선택한다. 실제 튜토리얼의 입력 mesh, 압력/유량, 반응·점도 계수, 온도, 초기 상태를 파일에서 추출하여 해시로 동결한다. 정확한 이력이 추출되기 전에는 not found. 출력: 총 유입 체적과 충전량 [m³], 전면 x [mm] 및 f [%], 각 경로 압력 [Pa], α [1], t_f [s]. 외부 솔버 결과는 실험이 아닌 참조 계산이고, 그와 일치해도 재료의 실제 정확도를 보증하지 않는다. 출처 https://github.com/FAST-LB/of-rtm-6/tree/v1.0.2 ; https://doi.org/10.5281/zenodo.15023782 .

[제안; 독립 수치 verification 사례, 합성 입력] 단일 슬릿 L=0.1 m, h=0.001 m, w=0.02 m, x_0=0.01 m, Δp=100000 Pa 일정, η=100 Pa·s 일정, α(t)=0 및 젤 없음. 위 §2.3의 해석해에서 t_f=59.4 s. 수치가 이 해석해로 수렴해야 한다. 시간 간격 1, 0.5, 0.25 s로 줄이며 이벤트 교차 시간을 보간, 저장/복원(예: 20 s에서 저장)을 포함한다. 반응 모듈만 독립 합성 입력 α(t)=1−exp(−kt), k=0.02 s⁻¹, α_g=0.25로 시험하면 t_g=−ln(0.75)/0.02 s≈14.384 s. 이는 별도 반응 서브모델 해석해이지 앞 슬릿과 결합된 실제 물성 정답이 아니다. 결합 시험에는 점도와 전면의 독립 고정밀 참조를 새로 계산하여 봉인한다. 모든 숫자는 수학적 유도 및 제안 입력이며 출판된 생산 조건이 아니다.

### H5. 공개 short-shot 홀드아웃: F1, 현재 정성만

F1의 T3 실제 사진을 테스트, T1/T2를 진단용으로 두고 형상은 Fig.6, 물성은 Table 1/2에서 읽는다. T3의 실제 중단시간, 압력·플런저·예열·금형온도 이력 not found이므로 정량 실험을 실행할 수 없다. 실제 시간을 결과 사진에 맞춰 역추정하고 테스트 정답에 맞추는 것을 금지한다. Fig.7 상용 계산이나 T3 마스크를 훈련에 쓰지 않는다. 데이터 취득 전 성공/실패 판정 not found. 사진으로 분기 유로 요구와 순서만 확인한다. 근거 https://doi.org/10.4071/isom-2011-WP1-Paper4 .

### H6. 최종 실제 EMC의 신규 홀드아웃 계약(결측 보완)

[제안, 공개 데이터가 아니고 실험 미실행] 동일 lot DSC·레오미터·밀도 측정으로 계수를 동결한 후, 독립 단일 슬릿 금형에서 하나의 명시적 레시피를 봉인한다. 예시 설계: L=100 mm, w=20 mm, h=1 mm의 측량된 슬릿, t=−10~0 s 예열, 금형 설정 175 °C, t=0~2 s 명목 게이지 차압 0→6 MPa 선형, t=2~20 s 6 MPa 유지. 이 값은 실험 제안이며 장비·재료의 승인된 안전/운전 한계 내에서만 채택하고, 실제 생산 레시피나 문헌에서 검증된 범위가 아니다. 실제 수지/벽 온도 이력, 초기 전환율, 포트/게이트 압력, 실제 질량·배기·전송 종료시각 및 CAD를 저장한다. 별도 반복 샷을 5,10,15 s 중단 후 사진·제품 질량, 완전 충전은 말단 센서 및 질량으로 독립 판정. 후속 경화 시간은 종료 원점과 구분. 같은 lot의 실제 열이력 젤 시험을 별도 시행. 입력 채널과 출력 채널을 분리하여 말단 도달 관측을 모델 입력에 누설하지 않는다. F1의 실제 short-shot/물성 시험 설계와 D1의 독립 측정 방식에서 가져온 제안: https://doi.org/10.4071/isom-2011-WP1-Paper4 ; https://doi.org/10.1109/ECTC51687.2025.00078 .

## 7. 판정 지표, 사전 허용오차 및 자료 수집 명세

[제안] 실측값 y_i와 동시각 예측값 ŷ_i의 오차를 e_i=ŷ_i−y_i로 정의한다. RMSE_y=sqrt(Σe_i²/N), MAE_y=Σ|e_i|/N; N은 미리 정의한 유효 대응 관측 수. 열유속 [W/kg], 전면 [mm], 압력 [MPa], 시간 [s]로 각각 별도 산출. 충전율 오차 100( f̂−f ) [percentage points]. 시계열의 불균일 표본은 미리 정한 보간 격자 또는 시간 가중 RMSE, 샷별 metric을 먼저 계산하고 샷 수 기준으로 집계한다.

사진 마스크 IoU=|M_pred∩M_obs|/|M_pred∪M_obs|. 공통 시야와 고정 물리 좌표로 평가, 합집합이 비어 있으면 미판정 등 사전 규칙. 면적비 f_A=A_filled/A_visible는 일정 두께에서만 체적비와 대응한다. SAT void area와 실제 체적 void fraction도 구분한다. 불량을 성공으로 판정한 비율 FP/N_obs_fail에서 N_obs_fail은 실제 실패 개수이며 0이면 undefined. 완료시각이나 젤시각 미도달을 0초로 기록하지 않는다.

계측 불확도는 표준불확도 u와 확장불확도 U=k u를 구분하고, 상관된 입력에 대해서 u_c²=JΣJᵀ로 전파한다. 측정 반복성/교정, 기하 공차, 신호 시간 동기, 모델 입력의 불확도, 데이터 디지털화, 수치 적분 오차를 분리한다. 근거 JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E . 그림의 한두 픽셀 또는 D1의 ±10% OWCh 비교오차를 젤시간 오차로 기계 변환하지 않는다.

허용오차 δ_req는 결과 열람 전 제품의 허용 미충전 체적, 사이클 시간 요구, false-pass 비용 및 데이터 계측능력으로 결정한다. [제안] 보수적인 guard-band 판정: |e|+U≤δ_req면 pass, |e|−U>δ_req면 fail, 나머지는 indeterminate. 적분 오차의 허용분을 별도 할당한다. 예: 프로젝트가 사전에 시간오차 1 s, 확장불확도 0.3 s를 정한 경우 허용 관측 차이 0.7 s 이하(산술 예시). 산업 보편 허용오차 수치: not found. 측정 불확도가 요구 허용오차보다 크면 더 정확한 측정부터 해야 하며 판정 기준을 사후 완화하지 않는다.

### 7.1 자료의 취득 및 재현성 운영(제안)

~~~yaml
asset_id: D1
material_id: supplier_material_lot_or_unknown
source_doi: https://doi.org/10.18434/mds2-3698
source_url: https://data.nist.gov/od/id/mds2-3698
access_status: catalog_verified_binary_not_parsed
license_url: https://www.nist.gov/open/license
artifact_hash: pending
dataset_role: calibration_or_holdout_or_reference_only
observable: [heat_flow, storage_modulus, loss_modulus, tan_delta]
history: [time_origin, temperature, pressure, geometry, initial_conversion]
provenance: [instrument, calibration, uncertainty, specimen_id, raw_or_fit]
split_unit: entire_specimen_or_recipe
validation_level: material_submodel_only
missing: [actual_mold_pressure, actual_cavity_geometry, fill_front]
~~~

원시 파일과 변환 파일을 별도 저장하고, DOI 버전·원 URL·SHA256·라이선스·입력 열 및 변환식을 보존한다. 발표 그림 데이터의 fitted series와 experimental series, 압축 파일 내 중복 및 예측 결과를 분리한다. 파일을 받지 못했으면 catalog_verified 상태로 유지한다. 시험 결과는 모델 버전, 자산 버전, 판정 계약 ID에 연결한다. 공통 물리 엔진의 save/restore 검증은 C1 및 합성 해석해에서 먼저 실행하고, 실제 물성 시험 통과와 분리 기록한다. 이 절차의 재현 가능한 참조는 https://pages.nist.gov/CHIPS-AWACKSM-data/ ; https://zenodo.org/records/15023782 ; https://joss.theoj.org/papers/10.21105/joss.04763 .

## 8. 조사 한계와 채택 결정

- 일반 조사본을 읽고 그 자료와 출처를 대조했다. 새 데이터 D1–D6, F1, C1–C3 및 관련 벤치마크를 중심으로 조사했다. 검색에서 발견했으나 직접 상세 원문/그림까지 확인하지 못한 Spoelstra 등은 후속 후보로만 표기했다.
- NIST 카탈로그와 D1 논문 본문, F1 PDF 및 주요 페이지 스크린샷을 확인했다. D1 PDF 스크린샷은 도구 오류, D1/D3 README 및 일부 원시 파일은 접근 오류가 났다. D2 PDF와 일부 Zenodo 레코드 재접근·라이선스, openInjMoldSim 라이선스 원문 확인도 실패했다. 메타데이터로 확인한 사실과 바이너리를 파싱해야 하는 사항을 구분했다.
- 실측 데이터 다운로드·전처리·코드 빌드·시뮬레이션·홀드아웃 예측은 실행하지 않았다. 수치 통과·RMSE 결과 not found. 원시 short-shot 사진의 재사용 라이선스와 기기 오차도 not found.
- 기존 연구의 NIST 2023 EMC DSC와 새 NIST 2025 액상 봉지재 및 연구용 저필러 수지는 동일 재료가 아니다. F1 계수는 다른 상용 EMC의 허용 범위가 아니며, 실제 입력이 결측인 상태에서 실측 성공 판정 금지.
- 홀드아웃 선택, 증거 등급, 합성 인스턴스, guard-band는 프로젝트의 명시된 요구를 충족시키기 위해 본 보고서가 제안한 설계이며 사용자가 별도 승인한 수치가 아니다.
- 최종 판정: 공개 물성/젤 검증 자료 등록 우선, 수치 참조코드 확보, F1 정성 benchmark 추가. 전체 실제 몰드 충전–젤 경쟁의 정량 검증 및 공정 자동 승인 보류.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 근거 출처

| 권고 | 우리 사례의 변경 | 근거 URL |
|---|---|---|
| R1 | 기존 DSC 전용 자산에서 봉지재 경화+유변+전이 데이터로 확장, 하위모델 별도 검증 | https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.18434/mds2-3702 |
| R2 | 필러 물리망 때문에 젤 판정 기준 실패 상태와 미판정 추가 | https://doi.org/10.1007/s00397-025-01526-7 ; https://data.nist.gov/od/id/mds2-3634 ; https://doi.org/10.18434/mds2-2918 |
| R3 | F1 계수 SI 변환 및 α_g 단위 시험, 실제 short-shot의 관측/예측 열 오류 수동 교정, 상하 경로 분리 | https://doi.org/10.4071/isom-2011-WP1-Paper4 ; https://www.moldex3d.com/assets/2011/09/Molding-Flow-Modeling-and-Experimental-Study-on-Void-Control-for-Flip-Chip-Package-Panel-Molding-with-Molded-Underfill-Technology.pdf |
| R4 | 이종 재료의 DSC/젤 자료는 독립 material_id로, 온도 이력 홀드아웃 수행 | https://doi.org/10.5281/zenodo.8113838 ; https://doi.org/10.5281/zenodo.15630144 ; https://www.sandia.gov/polymer-properties/828-dea-gelation-reaction-kinetics/ |
| R5 | GPL 참조 CFD를 별도 실행하여 경화 유동/압력망/재시작 비교; 실험과 수치 비교를 구분 | https://doi.org/10.5281/zenodo.15023782 ; https://github.com/FAST-LB/of-rtm-6 ; https://doi.org/10.21105/joss.04763 |
| R6 | 라이선스·원시/피팅 분리·해시·계측불확도 및 사전 허용오차를 자산 계약에 필수화 | https://www.nist.gov/open/license ; https://pages.nist.gov/CHIPS-AWACKSM-data/ ; https://doi.org/10.59161/JCGM100-2008E |
| R7 | 동일 EMC의 신규 계측 short-shot+독립 젤 홀드아웃 전까지 실제 공정 정확도 승인 보류 | https://doi.org/10.4071/isom-2011-WP1-Paper4 ; https://doi.org/10.1109/ECTC51687.2025.00078 ; https://doi.org/10.59161/JCGM100-2008E |
