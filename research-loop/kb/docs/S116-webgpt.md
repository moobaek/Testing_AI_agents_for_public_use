---
id: S116-webgpt
question_id: S116
domain: semiconductor-processes
source: webgpt
title: 봉지재 충전과 경화 중 유동 정지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MOLD 행의 공정 모델·실측 연결 한계
---
# S116 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S116 연구 보고서 — 봉지재 젤화 전 금형 충전 완료를 판정하는 축약 물리 모델

조사일: 2026-11-28. 범위: 반도체 후공정의 열경화성 에폭시 몰딩 컴파운드(epoxy molding compound, EMC) 트랜스퍼 몰딩. 일반 웹 검색으로 논문 발행처, NIST 원문 및 데이터 카탈로그, 학위논문, 표준기관 공개 페이지, 제조사 자료를 확인하였다. Deep Research는 사용하지 않았다. 논문 원문이 공개되지 않거나 접근 오류가 있으면 확인한 초록·표·본문의 범위를 구분한다. 아래의 **확립**, **관행**, **제안**, **한계/논쟁**, **not found** 표기는 각각 문헌에 의해 뒷받침되는 물리·실험 결과, 사용되는 시험·설계 방식, 본 연구의 구현 선택, 적용 조건에 따른 불확실성, 이번 조사에서 확보하지 못한 증거를 뜻한다. 제안값은 실측값으로 취급하지 않는다.

## 0. 결론 및 채택 판정

**추천: 비등온 Kamal–Sourour 경화 ODE + Cross–Castro–Macosko 점도 + 압력 제한형 저차원 유동저항망 + 충전/유동 차단 경쟁 사건 모델.** 직선의 얇은 단일 캐비티에서는 이동 유동 전면의 위치 하나로 축약하고, 여러 게이트·러너·다이 상하 경로가 있을 때에는 동일한 구성식을 경로별로 적용한다. 정해진 충전 시간과 정해진 젤 시간만 비교하는 고정 타이머는 기준 모델에만 사용한다. 핵심 출력은 충전율, 마지막 유효 경로의 충전 완료 시각, 젤 또는 압력 한계까지 남은 여유, 부족 충전 부피이다. 이 조합의 구성식 자체는 문헌에 근거하지만, 제안한 저차원 결합 모델의 실측 정확도가 이미 입증되었다는 뜻은 아니다.

근거: Kamal & Sourour (1973), Polymer Engineering & Science, 13, 59–64, https://doi.org/10.1002/pen.760130110 ; Castro & Macosko (1982), AIChE Journal, 28, 250–260, https://doi.org/10.1002/aic.690280213 ; Lin et al. (2023), International Journal of Advanced Manufacturing Technology 124, 1017–1039, https://link.springer.com/article/10.1007/s00170-022-10436-4 ; Kocher, Hofmann & Guillon (2025), COMSOL Conference Amsterdam, https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

| 판정 대상 | 결론 | 근거 URL |
|---|---|---|
| 경화 반응의 상태변수화 | 채택 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ |
| 점도와 온도·전단·경화도 결합 | 채택, 재료별 계수 필요 | https://link.springer.com/article/10.1007/s00170-022-10436-4 |
| 압력 제한을 포함한 축약 유동망 | 조건부 구현 제안, 독립 검증 미완료 | https://doi.org/10.1002/aic.690280213 ; https://doi.org/10.1299/jsmeb1988.33.3_486 |
| 공개 경화 데이터 | 확보 가능: NIST 수치 파일 | https://catalog.data.gov/dataset/cure-kinetics-of-advanced-epoxy-molding-compound-using-dynamic-heating-scan |
| 공개 short-shot 이미지 | 확보 가능: 실제 사진과 계산 비교 | https://doi.org/10.1016/j.microrel.2010.10.008 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |
| 완전한 동일 EMC의 독립 물성+시계열+충전/젤 동시 검증 | not found | 위 공개 자료들의 제한에 따름 |
| 실제 공정 자동 승인 | 보류: 실측 허용오차 사전등록 및 홀드아웃 통과 필요 | https://doi.org/10.59161/JCGM100-2008E |

## 1. (a) 공정 경계와 계측

### 1.1 공정 경계

[확립/관행] 트랜스퍼 몰딩에서는 봉지할 다이·기판·리드프레임 등이 금형에 위치하고, 가열된 EMC가 포트/러너/게이트를 지나 캐비티로 이동하며, 충전 후 압력을 유지하고 경화·이형한다. 전자 패키지의 수지 경화 및 응력은 별도 후경화(post-mold cure, PMC)와도 관련된다. 출처: Lin et al., 2023, §1, https://link.springer.com/article/10.1007/s00170-022-10436-4 ; Kocher et al., 2025, Fig.1–2, https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

[제안] 경계는 펠릿이 가열되기 시작하는 시점부터 금형이 열리는 시점까지로 한다. 단, 충전 판정은 충전/차단 사건 시점에서 확정한다. \(t=0\)은 플런저의 실제 이송 시작, 예열은 음의 시간으로 저장한다. 공급사 보관 이력에 의한 초기 경화도 \(\alpha_0\)도 기록한다. 온도는 절대온도 K로 계산하고 화면에서만 °C로 표시한다. 공정 상태 전이는 다음과 같다.

~~~text
charge_loaded -> preheat -> transfer/fill
  -> filled -> packing -> in_mold_cure -> demold
  -> blocked/short_shot -> reject_or_rework
~~~

캐비티가 덜 찼으나 젤화가 없는 경우에도 부족 투입량·압력 한계·시간 한계·배기 막힘으로 실패할 수 있다. 반대로 전체 캐비티에서 젤이 시작되지 않았다는 사실만으로 내부 기포가 없다는 결론을 내릴 수 없다. 이 구분을 위한 근거: Kim (2007), 고려대학교 석사학위논문, Fig.4-6/7, https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf ; Schreier-Alt et al. (2011), Microelectronics Reliability, 51, 668–675, https://doi.org/10.1016/j.microrel.2010.10.008 .

압축 몰딩(compression molding)은 이동 경계와 가압 방식이 다르므로 동일한 경화·점도 재료 모델은 쓸 수 있어도 유동저항망을 그대로 검증했다고 간주하지 않는다. 비교: Lee et al. (2025), Polymers 17, 1301, https://doi.org/10.3390/polym17101301 .

### 1.2 입력·출력 계측 명세

다음은 계측 설계 제안이다. 실제 기기 정확도는 기기 사양서·교정성적서로 등록하며, 확인되지 않은 문헌 수치를 공통 기본값으로 설정하지 않는다. 실물 센서 사례: Franieck et al. (2021), §2.2–2.3, https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ ; Schreier-Alt et al. (2011), §4, https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf ; 계측 불확도 체계: https://doi.org/10.59161/JCGM100-2008E .

| 계측량 | 기호·SI 단위 | 권고 방법·경계 | 출처 URL |
|---|---|---|---|
| 금형 표면 온도 | \(T_w(t,\mathbf x)\), K | 포트·게이트·말단·상하 금형의 교정 열전대 또는 RTD. 설정값과 실측값 구분. 위치·접촉·응답 지연 기록 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ |
| EMC 온도 | \(T(t)\), K | 투입/예열 조건, 게이트 근처 열전대, 캐비티 온도 또는 독립 가열 시험. 금형 온도와 동일하다고 가정할 경우 별도 표시 | https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |
| 캐비티 빈 공간 | \(V_c\), m³; \(h,w,L\), m | CAD/STEP에서 금형 내부와 고정 다이·기판·리드프레임의 차집합; CMM/광학 단면으로 최소 간격·게이트·러너 확인. 러너와 제품 체적 별도 | https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf ; https://doi.org/10.1016/j.microrel.2010.10.008 |
| 압력 | \(p_\mathrm{in},p_c,p_\mathrm{air}\), Pa | 플런저 하중·위치와 포트/게이트/말단 캐비티 압력 센서. 절대압과 게이지압 구분. 진공·배기 압력도 기록 | https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf |
| 플런저 이력 | \(s_p(t)\), m; \(v_p\), m/s; \(A_p\), m² | 엔코더와 실제 유효 단면적, 누설·압축성·장비 모드 기록. 압력 제어/속도 제어 전환 시각 저장 | https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |
| 수지 질량·밀도 | \(m\), kg; \(\rho\), kg/m³ | 투입 펠릿과 캐비티 내 EMC, 러너, 플래시의 질량 분리; 밀도와 온도 조건 기록 | https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf |
| 경화도·열유속 | \(\alpha\), 1; \(\dot q\), W/kg | 독립 DSC 시험: 미반응 총 반응열, 시간·온도·열유속·잔류열 | https://www.iso.org/standard/88107.html ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 |
| 기계적 점도·젤 | \(\eta\), Pa·s; \(G',G''\), Pa; \(t_g\), s | 회전/진동 레오미터에서 등온·승온·여러 전단률 및 주파수 시험. 시편 가열 지연과 슬립 확인 | https://www.iso.org/standard/76033.html ; https://doi.org/10.1122/1.549853 |
| 충전 완료·부족 | \(f\), 1; \(t_f\), s; \(V_\mathrm{short}\), m³ | 중단 충전 사진/질량·캐비티 말단 도달 센서·필요시 CT. 시험마다 실제 중단 시각과 압력 해제 후 경화 조건 기록 | https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; https://doi.org/10.1016/j.microrel.2010.10.008 |
| 금형 내 경화 시간 | \(t_\mathrm{demold}-t_f\), s | 충전 종료 및 이형 신호 시간차; 예열·이송·보압·PMC 각각의 시간 저장. 경화 시간과 젤 시간 구분 | https://link.springer.com/article/10.1007/s00170-022-10436-4 |

[제안] 플런저 하중이 \(F_p\) [N]이고 유효 면적이 \(A_p\) [m²]일 때 \(F_p/A_p\) [Pa]는 명목 포트 압력 추정치일 뿐이다. 기계 마찰, 게이트·러너 손실, 전달기구의 비를 반영해야 캐비티 압력과 비교할 수 있다. \(Q_\mathrm{cmd}=A_p v_p\) [m³/s]는 비압축성·무누설일 때의 명목 유량이다. 압력과 유량을 서로 독립인 강제 경계로 동시에 지정하지 않는다. 참고: Kocher et al., 2025, Boundary Conditions, https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

실측 참고: Franieck et al.은 K형 열전대와 4/3RC 유전센서를 슬릿 캐비티 입구에 설치하였다. 슬릿 치수 135.0 × 15.0 × 1.0 mm이다. 장비 온도 교정성적서와 응답 지연의 수치: not found. https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ .

Schreier-Alt et al.은 감압 필름과 Kistler 압전(PZT) 센서를 비교하였다. 약 175 °C에서 최대 압력 5.7–12.5 MPa의 비교 결과를 아래에 재표현하였다. 이는 두 측정법의 상대 차이이지 센서의 절대 표준불확도가 아니다. PZT 교정 불확도 및 시계열 원자료: not found. https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf (Table 1).

| PZT 압력 MPa | 근거리 필름/PZT % | 원거리 필름/PZT % |
|---:|---:|---:|
| 5.7 | 100 | 102 |
| 7.5 | 97 | 104 |
| 8.5 | 105 | 102 |
| 9.0 | 90 | 98 |
| 12.5 | 98 | 98 |

### 1.3 산출 지표 정의

[제안; 차원·분모 정의] \(f(t)=V_\mathrm{filled}(t)/V_c\), 여기서 \(V_c>0\)는 고정 부품 제외 제품 캐비티의 충전 가능 체적, 러너는 제외한다. \(V_\mathrm{short}=(1-f)V_c\). 제품 캐비티 기준 질량 측정의 단순 대체식은 \(f_m=(m_\mathrm{encap}/\rho)/V_c\)이며 플래시·러너·수축·기포를 보정하지 않으면 \(f\)와 같지 않다. 관찰 단면 또는 투영 사진의 면적 비율 \(f_A=A_\mathrm{EMC}/A_\mathrm{cavity}\)는 일정 두께의 평면 문제에서만 체적비에 대응한다. 3D 패키지에는 층별로 분리한다. 근거가 되는 실험 형식: https://doi.org/10.1016/j.microrel.2010.10.008 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

목표 충전율 \(f_\mathrm{req}=1-\epsilon_f\)는 제품의 허용 미충전 체적으로부터 정한다. 범용 \(\epsilon_f\): not found. \(\epsilon_f\)와 수치 적분 오차는 서로 다른 값이다. 런 단위 성공률은 \(N_\mathrm{pass}/N_\mathrm{eligible}\)이며 판정 가능한 모든 시도(미충전, 중단 포함)를 분모에 둔다. 센서 결측 및 모델 유효범위 이탈 건수는 따로 보고하고 분모에서 제외한 이유를 기록한다. 이는 프로젝트 지표 정의 제안이지 표준 OTIF/수율 정의가 아니다.

## 2. (b) 표준과 지배방정식

### 2.1 표준 및 원 논문

| 표준 또는 논문 | 확인한 적용 범위·역할 | URL |
|---|---|---|
| ASTM D3123-25, Spiral Flow of Low-Pressure Thermosetting Molding Compounds | 특정 시험에서 유동·용융·젤화가 합쳐진 품질관리 지표. 실제 금형 충전성을 단독으로 결정하지 않음. 공개 설명 확인, 유료 시험 전문은 not found | https://store.astm.org/d3123-25.html |
| ASTM D3123-09(2017) | 이전 판 공개 설명의 시험 명목 조건은 150 ± 3 °C, 6.9 MPa. 최신판의 세부 절차 확인: not found. 이 조건을 생산 금형 일반 사양으로 해석하지 않음 | https://store.astm.org/d3123-09r17.html |
| ISO 11357-5:2025 | DSC 반응온도·시간·반응엔탈피·전환율. 필러 포함 재료 적용 가능, fast DSC 제외. 공개 초록 확인 | https://www.iso.org/standard/88107.html |
| ASTM E2160-23 | DSC 반응열 측정 표준. 정식 시험 전문 not found | https://store.astm.org/e2160-23.html |
| ISO 3219-2:2021 | 회전 및 진동 레오메트리 일반 원리 | https://www.iso.org/standard/76033.html |
| ASTM D4473-08(2021) | 열경화성 재료의 동적 기계적 경화 거동 시험. 지지재·주파수·조건에 따른 차이 유의. 전문 not found | https://store.astm.org/d4473-08r21.html |
| Kamal & Sourour (1973), Polymer Engineering & Science 13, 59–64 | 열경화 반응 속도 모델의 원 연구; 원문 초록 확인 | https://doi.org/10.1002/pen.760130110 |
| Castro & Macosko (1982), AIChE Journal 28, 250–260 | 얇은 직사각 금형의 반응 사출, 압력·반응·온도 결합. 원 연구는 폴리우레탄 계열로 EMC 계수의 출처가 아님 | https://doi.org/10.1002/aic.690280213 |
| Winter & Chambon (1986), Journal of Rheology 30, 367–382; Winter (1987), Polymer Engineering & Science 27, 1698–1702 | 동적 점탄성으로 젤점 판정; 단일 주파수 교차와 일반 젤점 구분 | https://doi.org/10.1122/1.549853 ; https://doi.org/10.1002/pen.760272209 |
| Saeki & Kaneda (1990), JSME International Journal Series II 33, 486–493 | 상용 에폭시의 시간·온도 점도 모델과 원형 채널 유동 계산/실험 | https://doi.org/10.1299/jsmeb1988.33.3_486 |
| JCGM 100:2008, GUM | 측정불확도 평가 및 표현 | https://doi.org/10.59161/JCGM100-2008E |

### 2.2 DSC 경화도와 반응 속도

[확립/모델] DSC에서 발열을 양으로 통일하고 baseline을 제거한 질량당 발열률을 \(\dot q(t)\) [W/kg], 완전 미반응 시편의 총 반응열을 \(H_\mathrm{tot}\) [J/kg]라 놓는다. 이미 부분 경화된 시편에서는 초기 경화도 \(\alpha_0=1-H_\mathrm{res,0}/H_\mathrm{tot}\)를 같은 재료의 기준 반응열로 평가한다.

$$
\alpha(t)=\alpha_0+\frac{\int_{0}^{t}\dot q(s)\,ds}{H_\mathrm{tot}},
\qquad
\dot\alpha=\frac{\dot q}{H_\mathrm{tot}}.
$$

분모는 충전된 캐비티 양이 아니라 완전히 미반응한 동일 EMC의 단위질량당 총 반응열이다. 필러 포함 전체 질량 기준인지 수지 질량 기준인지 통일한다. 단위 J/g에서 J/kg으로는 1000배. 승온 속도 \(\beta=dT/dt\) [K/s]가 일정할 때 적분은 \(\alpha(T)-\alpha_0=\int_{T_0}^T\dot q(\theta)d\theta/(\beta H_\mathrm{tot})\)이다. 반응열이 여러 경로로 나뉘거나 승온 속도에 따라 총 반응열이 달라지면 이 단일 정규화의 물리 해석을 검토한다. 근거: ISO 11357-5:2025, https://www.iso.org/standard/88107.html ; Franieck et al., 2021, Eq.1, https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ ; Tao et al., 2023, Eq.2 및 Table II, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 .

경화 ODE의 기본형은 다음과 같다.

$$
r_\alpha(T,\alpha)=\frac{d\alpha}{dt}
=(k_1(T)+k_2(T)\alpha^{m_c})(1-\alpha)^{n_c},
\qquad
k_i(T)=A_i\exp[-E_i/(RT)].
$$

| 기호 | 단위 | 정의 |
|---|---|---|
| \(t\) | s | 물리 시간 |
| \(\alpha\) | 1 | 반응열 기준 경화도, 0–1 |
| \(k_i,A_i\) | s⁻¹ | 반응속도 상수 및 전지수 인자 |
| \(E_i\) | J/mol | 겉보기 활성화 에너지 |
| \(m_c,n_c\) | 1 | 반응차수, 유변학의 전단지수와 다름 |
| \(R\) | J/(mol·K) | 기체상수 약 8.314 |
| \(T\) | K | 수지 온도, 금형 설정온도가 아님 |

근거: Kamal & Sourour, 1973, https://doi.org/10.1002/pen.760130110 ; Franieck et al., 2021, Eq.11, https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ ; Lin et al., 2023, Eq.21–22, https://link.springer.com/article/10.1007/s00170-022-10436-4 ; Tao et al., 2023, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 .

[한계] 단일 KS는 확산제어·유리화·다중 반응에 의한 경화 정체를 자동 표현하지 않는다. 필요한 경우 독립 측정 기반 \(0\le F_d(T,\alpha)\le1\)를 곱하거나 다중 전환율 상태를 쓴다. 두 반응의 열량 분율을 \(w_1+w_2=1\)로 두면 \(\alpha_\mathrm{heat}=w_1\alpha_1+w_2\alpha_2\). 다만 젤 기준은 그 열량 합산 경화도와 동일 정의로 재측정해야 한다. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 .

### 2.3 Cross–Castro–Macosko 점도

[확립된 구성식 계열, 재료별 경험식] 다음은 Lin et al. (2023) Eq.19–20와 Kocher et al. (2025) Rheology 절의 기호를 통일한 것이다.

$$
\eta_b(T)=B_\eta\exp(T_b/T),
$$

$$
\eta(T,\alpha,\dot\gamma)
=\frac{\eta_b(T)}{1+[\eta_b(T)|\dot\gamma|/\tau_*]^{1-n_s}}
\left(\frac{\alpha_g}{\alpha_g-\alpha}\right)^{c_1+c_2\alpha},
\qquad 0\le\alpha<\alpha_g.
$$

| 기호 | 단위 | 정의 |
|---|---|---|
| \(\eta,\eta_b,B_\eta\) | Pa·s | 겉보기 점도, 미경화 영전단 점도, 점도 전지수 인자 |
| \(T_b=E_\eta/R\) | K | 점도 활성화 온도 |
| \(E_\eta\) | J/mol | 점도 활성화 에너지 |
| \(\dot\gamma\) | s⁻¹ | 대표 전단률 |
| \(\tau_*\) | Pa | Cross 전단응력 척도 |
| \(n_s\) | 1 | 전단 박화 지수, 경화차수와 분리 |
| \(c_1,c_2\) | 1 | 경화-점도 결합 피팅계수 |
| \(\alpha_g\) | 1 | 동일 전환율 정의에 대한 젤 전환율 |

출처: https://link.springer.com/article/10.1007/s00170-022-10436-4 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; 원 계열 Castro & Macosko, 1982, https://doi.org/10.1002/aic.690280213 .

\(0<n_s<1\)이고 양의 젤 발산 지수 조건에서 전단 증가 시 점도가 감소하며, 경화가 젤에 접근하면 점도가 증가한다. 이는 위 식으로부터의 수학적 결과이다. 출처의 부호 관례가 다를 수 있다. 예를 들어 Lee et al. (2025) Eq.8은 지수를 \(b_1-b_2\alpha\)로 표기한다. 그러므로 그 계수는 \(c_1=b_1,\ c_2=-b_2\)로 변환한다. 다른 재료의 부호 또는 단위를 추정해서 붙이지 않는다. https://pmc.ncbi.nlm.nih.gov/articles/PMC12114953/ .

[제안] 레오미터에서 미경화·낮은 경화도의 다온도·다전단 데이터를 이용해 \(B_\eta,T_b,n_s,\tau_*\)를 먼저 식별하고, 다음으로 DSC와 대응한 시간별 경화도 및 점도 상승 자료를 이용해 \(c_1,c_2\)를 구한다. \(\alpha_g\)는 별도 젤 시험으로 구속한다. 점도 데이터와 유동 시험을 따로 적합시켜, 압력 오차를 임의 점도계수로 흡수하지 않게 한다. 단일 승온 곡선만으로 모든 계수가 유일하게 식별된다는 증거: not found. 시험 원리 및 적용 근거: https://www.iso.org/standard/76033.html ; https://doi.org/10.1122/1.549853 ; https://doi.org/10.1002/pen.11175 .

### 2.4 젤화와 유동 상실

[확립] 임계 젤의 선형 점탄성 기준은 여러 주파수에서 \(G'\propto \omega^{z}\), \(G''\propto \omega^{z}\), \(\tan\delta=G''/G'=\tan(\pi z/2)\)가 주파수에 독립인 상태이다(\(G',G''\): Pa; \(\omega\): rad/s; \(z\): 무차원 임계 지수; \(\delta\): 위상각). \(G'=G''\)는 \(z=1/2\)의 특별한 조건이며 임의 재료의 단일 주파수 교차를 보편 젤점으로 삼지 않는다. Winter & Chambon (1986), https://doi.org/10.1122/1.549853 ; Winter (1987), https://doi.org/10.1002/pen.760272209 .

[관행] 뜨거운 판에서 교반하여 유동성/실 끌림 상실을 관찰하는 시험도 산업 자료에서 볼 수 있다. 예를 들어 EP2258772A1 [0055]는 175 °C, 약 200–500 mg, 지름 1.5 mm 유리봉 조건을 명시한다. 이 조작적 젤 시간과 다주파수 레오미터 젤점이 일치한다고 가정하지 않는다. 특허의 실시예는 독립 학술검증이 아니다. https://patentimages.storage.googleapis.com/4e/fa/ce/500c489ff3a412/EP2258772A1.pdf .

[제안] 일정 온도에서 젤에 이르는 시간은 다음과 같다.

$$
t_g(T,\alpha_0)=\int_{\alpha_0}^{\alpha_g}\frac{d\alpha}{(k_1+k_2\alpha^{m_c})(1-\alpha)^{n_c}}.
$$

가변 온도에서는 시간축 ODE를 적분해 \(\alpha(t)=\alpha_g\)의 최초 통과 시각을 찾는다. 전환율이 임계값에 도달하지 않는 범위이면 관찰기간 내 right-censored로 남긴다. 초기 재료가 이미 젤에 도달했으면 \(t_g=0\). 식은 위 구성식의 분리변수 적분이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ ; https://link.springer.com/article/10.1007/s00170-022-10436-4 .

실제 유동 차단은 젤점보다 먼저 발생할 수 있다. 장비 최대 압력에서 요구 유량을 낼 수 없는 경우, 게이트 주변 고점도 층 또는 좁은 간격에 의한 병목이 발생하는 경우를 별도로 추적한다. 근거: Kocher et al., 2025, Fig.4–6, https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; Schreier-Alt et al., 2011, Fig.11–14, https://doi.org/10.1016/j.microrel.2010.10.008 .

### 2.5 축약 유동 및 충전 완료

[확립 방정식에서 유도한 제안] 일반적인 얇은 평행판 유동을 가정한다. 길이 \(x\) [m]만큼 충전된 폭 \(w\) [m], 전체 간격 \(h\) [m]의 직선 채널에서, 압력구배·점성 응력 균형 \(\eta d^2u/dz^2=dp/dx\), 벽면 no-slip을 적용하고 속도를 두께 방향 적분하면 다음의 뉴턴 유동 식을 얻는다.

$$
Q=\frac{w h^3}{12\eta x}\Delta p,\qquad
\frac{dx}{dt}=\frac{Q}{wh}
=\frac{h^2\Delta p}{12\eta x}.
$$

\(Q\) [m³/s], \(u\) [m/s], \(z\) [m], \(\Delta p\) [Pa], \(x\)는 게이트에서 이동 전면까지의 거리, \(L\) [m]은 전체 유동 길이. \(\eta\)가 일정하고, 러너 손실이 없으며 \(\Delta p>0\) 일정이고 \(x(0)=0\)이면

$$
x^2(t)=\frac{h^2\Delta p}{6\eta}t,\qquad
t_f=\frac{6\eta L^2}{h^2\Delta p}.
$$

동일한 공간 균일 점도·가변 압력이라면

$$
x^2(t)-x^2(0)=\frac{h^2}{6}\int_0^t\frac{\Delta p(s)}{\eta(s)}ds.
$$

이는 확정된 수치가 아니라 검증용 해석해이다. \(x=0\)에서 유량이 발산하는 문제는 실제 게이트·러너 저항을 추가하여 해결한다. 전단 박화에 대해 대표 전단률을 \(|\dot\gamma_\mathrm{app}|=6|Q|/(wh^2)\)로 잡는 것은 뉴턴 평행판의 벽전단률에서 유도한 근사이며, 비뉴턴계의 정확한 전단 분포가 아니다. 벽면 전단 적분이나 독립 슬릿 시험을 통해 근사오차를 확인해야 한다. 원형 러너는 길이 \(l\) 및 반지름 \(a\)를 사용해 \(Q=\pi a^4\Delta p/(8\eta l)\)의 뉴턴 극한을 사용한다. 이 유도에 대한 관련 근거: Castro & Macosko, 1982, https://doi.org/10.1002/aic.690280213 ; Kim, 2007, §2-2-2 Hele–Shaw approximation, https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf ; Saeki & Kaneda, 1990, https://doi.org/10.1299/jsmeb1988.33.3_486 .

[제안] 실물에서는 캐비티를 여러 직렬/병렬 유동 구간으로 변환한다. 단면이 일정한 슬릿 구간의 기하학 저항 \(R_{G,j}=12l_j/(w_jh_j^3)\) [m⁻³]이며 압력 손실은 \(\Delta p_j=\eta_j R_{G,j}Q_j\). 직렬 합산, 병렬 노드에서는 체적 유량 보존 \(\sum Q_\mathrm{in}=\sum Q_\mathrm{out}\). 입구 압력-전면 기체 압력-기타 입구손실의 차를 사용한다. 진공 또는 배기 저항을 생략하면 별도 가정으로 표시한다. 각 구간의 움직이는 길이와 충전 체적을 갱신하고 \(\eta_j(Q_j)\)가 전단에 의존하므로 압력 제한 아래 암시적 스칼라 방정식 또는 노드 압력망을 푼다. 압력 제어에서 \(Q_\mathrm{actual}\)는 유동망 해, 속도 제어에서는 \(Q_\mathrm{cmd}\)가 요구하는 압력이 \(p_\mathrm{max}\) 이하이면 이를 따르고 초과 시 \(p_\mathrm{max}\)에서 가능한 유량으로 전환한다. 펠릿 부족·플런저 끝단도 별도 제한. 근거가 되는 유동/압력 경계 및 병목 관측: https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; https://doi.org/10.1016/j.microrel.2010.10.008 .

### 2.6 비등온 상태와 반응열

[제안] 수지 구간을 등온으로 가정할 수 없는 경우, 질량 \(M\) [kg]의 잘 혼합된 제어체적 또는 이동 재료 패킷의 열수지에 다음 형태를 사용한다.

$$
M c_p\frac{dT}{dt}=UA(T_w-T)+M H_\mathrm{tot}r_\alpha+\Phi
+\dot m_\mathrm{in}c_p(T_\mathrm{in}-T).
$$

\(c_p\) [J/(kg·K)], \(UA\) [W/K], \(H_\mathrm{tot}\) [J/kg], \(\Phi\) [W]는 선택적으로 계산하는 점성 소산, \(\dot m_\mathrm{in}\) [kg/s]은 유입 질량유량. 위 식은 일정 질량 또는 유입과 유출의 일관된 질량수지를 가진 완전 혼합 셀의 근사이다. 이동 패킷은 마지막 혼합항이 없다. 질량 변화가 큰 셀은 \(d(Mc_pT)/dt\)와 유입/유출 엔탈피의 보존형 식을 적용한다. \(UA\)와 \(c_p\)는 독립 열응답·열물성 시험에서 측정하고, 채우기 결과와 동시에 임의 조정하지 않는다. \(\Phi\)는 필요 시 압력손실×유량과 에너지 수지를 검토하여 부여한다. 실제 EMC의 보편 \(UA\) 또는 반응열에 의한 온도 상승 한계: not found. 근거: https://doi.org/10.1299/jsmeb1988.33.3_486 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

온도와 경화도가 유동 중 공간적으로 달라질 경우, \(\partial_t\alpha+\mathbf u\cdot\nabla\alpha=r_\alpha(T,\alpha)\)라는 물질수송 식을 이동 패킷 또는 보존형 셀로 축약한다. 전체 캐비티 평균 경화도만으로 러너의 젤을 판단하지 않는다. 근거: Kocher et al., 2025, governing equations 및 Fig.5, https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

### 2.7 시간 경쟁 지표와 구현

[제안] \(t_f=\inf\{t\ge0:f(t)\ge f_\mathrm{req}\text{ 및 모든 필수 구간 충전}\}\). \(t_\mathrm{block}\)은 필수 미충전 구역으로 이어지는 모든 공급 경로가 젤 또는 지속적 압력·공급 한계로 차단되는 최초 시각이다. 단순 단일 경로에서 \(t_\mathrm{block}\approx t_g\)일 수 있으나 다경로에서는 최초 벽면 젤이 곧 전체 유동 차단은 아니다. \(t_\mathrm{stop}\)은 예정 이송 중단 또는 재료 소진. \(\Delta t_\mathrm{margin}=\min(t_\mathrm{block},t_\mathrm{stop})-t_f\) [s]는 두 시간이 동일 입력 이력의 유효한 경쟁 시간으로 평가될 때 사용한다. 완전 충전 후 흐름 경계를 바꾸어 계산한 젤 시간과 그대로 뺄셈한 값은 반사실적 지표이며 관찰된 여유시간이 아님을 명시한다. 단일 균일 조건의 계획 지표로 \(Da_\mathrm{fill}=t_f^{(0)}/t_g\) (분모는 같은 초기 열이력의 젤 시간; 분자는 젤 이전 뉴턴 또는 참조 저항 충전 시간)를 보조 표시한다. \(Da_\mathrm{fill}<1\)은 충분조건이 아니다. 모든 지표는 본 연구의 정의이다. 관련 근거: https://doi.org/10.1002/aic.690280213 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

~~~text
for each material lot:
  initialise preheat, mass, T, alpha, material coefficient set
  while event not reached:
    choose physics substep from change in alpha, T, front position
    update reaction and heat for existing parcels
    solve admissible Q from pressure/velocity mode and current eta
    advance front and advect material T, alpha conservatively
    enforce mass balance including runners and available shot mass
    locate crossing of gel/blocked/fill/transfer-stop within substep
    if simultaneous within numerical+measurement uncertainty: indeterminate
    save state and observable history
  if filled: continue in-mold cure separately; do not reset alpha
  if blocked before fill: short-shot event + reason
~~~

구현 권고: 명시적 Euler 단독보다 적응형 ODE 또는 예측-보정 적분, 동일 사건 구간 내 보간/근 찾기, 시간간격 반감에 따른 수렴성 확인. \(\alpha\ge\alpha_g\)에서는 점도 발산 식을 평가하지 않고 유동 가능 상태에서 제외한다. 작은 양수로 분모를 무조건 clamp한 다음 계속 유량을 허용하면 젤을 통과하는 가짜 충전이 발생한다. 단, 국소 젤 셀을 제외해도 우회로가 남으면 전체 실패로 판정하지 않는다. 상위 생산 시뮬레이션의 시간간격이 충전 사건보다 길면 내부 적분과 사건 timestamp를 분리한다. 시간간격 보편 수치: not found. 본 연구의 수치설계 제안이며 근거가 되는 연속식과 실제 공정 이벤트는 https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; https://link.springer.com/article/10.1007/s00170-022-10436-4 .

## 3. (c) 계수, 측정 조건, 적용 범위

### 3.1 독립 경화 계수: Franieck et al. (2021)

Erick Franieck, Martin Fleischmann, Ole Hölck, Larysa Kutuzova, Andreas Kandelbauer, Polymers 13(11), 1734, https://doi.org/10.3390/polym13111734 ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ . Table 2는 DSC 기반, Table 3은 유전센서(DEA) 기반이다. 이들은 동일 상용 고 Tg 에폭시-페놀 EMC의 다른 관측량에서 얻은 계수이며 범용 재료 모집단 범위가 아니다.

| 계수 | DSC, Table 2 | DEA, Table 3 | 단위/주의 |
|---|---:|---:|---|
| E1 | 67.91 | 69.34 | kJ/mol |
| E2 | 67.34 | 69.12 | kJ/mol |
| log(A1) | 5.65 | 5.83 | 원문 log 표기 |
| log(A2) | 6.48 | 6.87 | 원문 log 표기 |
| m_c | 1.09 | 1.07 | 1 |
| n_c | 1.06 | 0.74 | 1 |

계수는 원문 값을 그대로 기록하였다. 원문 Table 2/3의 log에 대한 밑과 전지수 인자의 명시 단위는 해당 표에서 직접 확인되지 않으므로, 코드에 넣기 전 원 데이터/소프트웨어 convention을 확인한다. \(\log_{10}(A/\mathrm{s}^{-1})\)이라고 가정하면 \(A=10^\mathrm{logA}\) s⁻¹이지만 이번 보고서는 그 가정을 확정하지 않는다. 계수 공분산과 신뢰구간: not found. 위 두 열의 최소·최대는 모델 관측 차이의 범위이지 재료별 변동범위 또는 독립 샘플 범위가 아니다.

측정 조건: DSC 시편 20.2 ± 0.6 mg, 알루미늄 밀폐 팬, 20–220 °C의 승온(분석 설명에서는 시작 25 °C도 등장), 2·5·10·15·20 °C/min, 3회 반복. DEA는 165·170·175·180·185 °C 등온, 360 s, 10/100 Hz 측정 중 10 Hz를 경화 분석에 사용, 각 3회 반복. 20.2 ± 0.6 mg는 논문 시편 질량 기술이며 저울 표준불확도는 아니다. DSC 열유속 교정 오차 및 DEA 계측기 정확도: not found. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ (§2.2–2.3).

[한계/논쟁] DEA 정규화 지수는 \((\log\rho_t-\log\rho_\min)/(\log\rho_\max-\log\rho_\min)\)이며 \(\rho\)는 이온 저항률(Ω·cm), 기계적 점도 Pa·s와 동일하지 않다. 이 연구에서 DEA와 DSC 모델의 경화 종점 예측은 서로 달랐다(175 °C의 경우 각각 약 105 s, 210 s). DEA의 고전환율 plateau는 유리화에 따른 유효 경화 종료를 나타낼 수 있고 절대 화학 전환율 1 또는 젤점이 아니다. 이는 관측량과 조건에 의존하는 실험 결과이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ (§3.3–3.4, Fig.9).

### 3.2 점도 계수의 공개 사례 및 변환 주의

Ting-Yu Lee, Yu-Li Chen, Sheng-Jye Hwang, Wei-Lun Cheng, Chun-Yu Ko (2025), Polymers 17, 1301, https://doi.org/10.3390/polym17101301 ; Table 1 및 Eq.8–10: https://pmc.ncbi.nlm.nih.gov/articles/PMC12114953/ . 이 연구는 압축 몰딩이므로 **EMC 구성식 구현 예시**로 사용하며 트랜스퍼 몰딩 전체 검증 자료는 아니다. Anton Paar MCR 502 평행판 레오미터 기반 피팅이며 Fig.2에 서로 다른 승온 속도의 점도 곡선이 있다. 공개 본문에서 재료의 모든 전단률·주파수·변형률·시편 간격·기기 교정·공분산을 확보하지 못함: not found.

| 계수 | 원문 Table 1 값 | SI/본 보고서 변환 |
|---|---:|---:|
| \(\alpha_g\) | 0.4 | 0.4 |
| \(b_1\) | 15 | \(c_1=15\) |
| \(b_2\) | 0.1 | \(c_2=-0.1\), 원문 식의 마이너스 부호 반영 |
| \(A\) | \(1.5\times10^{-22}\) g/(cm·s) | \(B_\eta=1.5\times10^{-23}\) Pa·s |
| \(T_b\) | \(2.5\times10^4\) K | 동일 |
| \(n_s\) | 0.4 | 동일 |
| \(\tau_*\) | 100 dyn/cm² | 10 Pa |

단위변환은 \(1\,\mathrm{g/(cm\,s)}=0.1\) Pa·s, \(1\,\mathrm{dyn/cm^2}=0.1\) Pa에서 유도하였다. \(\alpha_g=0.4\)는 이 논문의 피팅값으로, 독립 다주파수 젤 측정의 신뢰구간 확인: not found. 논문의 공개 표/본문 검색은 가능했으나 후속 전문 페이지 재열기에는 접근 제한이 발생했다.

김희열(Kim, 2007년 12월), 고려대학교 공학 석사학위논문, 「TSOP Package의 Mold void 개선을 위한 최적 Lead Frame Design 연구」, https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf . Table 2-1(인쇄 p.19 부근) Starcom SV-7500-SL의 modified Cross 계수: \(n_s=0.7104\), \(\tau=0.0001\) Pa, \(B=0.0085\) Pa·s, \(T_b=6332.22\) K, \(\rho=1.71\) g/cm³. 이는 원문의 특정 모델 매개변수이며 Lee의 완전한 CCM 계수와 같은 모집단으로 합쳐서는 안 된다. \(\alpha_g,c_1,c_2\)의 호환 가능한 독립 측정값: not found. Fig.4-1 및 Fig.4-2에서 DSC 경화 및 온도/시간별 점도를 제시한다. 원본 장비 교정치, 다온도·다전단 데이터 파일: not found.

서로 다른 재료와 구성식에서 공개된 \(n_s\)의 사례 값은 0.4 및 0.7104이고 \(T_b\) 사례는 6332.22 K 및 25000 K이다. 이는 단순 두 사례의 수치 폭이지 물리적으로 보증된 보편 범위가 아니다. \(\tau_*\) 역시 원문 정의와 시험조건 확인 없이는 병합 금지. 각 URL은 위 두 출처.

[직접 점도 그림] Schreier-Alt, Rehme, Ansorge, Reichl (2011), Microelectronics Reliability 51, 668–675, Fig.13은 ShinEtsu KMC-184, 경화도 0에서 150/170/185 °C의 점도-전단률 그림을 제공한다. 이 재료의 그림에서는 약 5 s⁻¹를 기준으로 뉴턴/비뉴턴 영역을 표시한다. 그림의 데이터 점을 직접 정밀 디지털화하지 않았으므로 점도 범위를 정확한 표 수치로 제시하지 않는다. 시편 불확도·원 데이터: not found. https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf .

[상용 QC 참고] Kyocera Europe, 2020, XKE-G8393 데이터시트 General Properties: 175 °C에서 spiral flow 165 cm, gel time 38 s, flow viscosity 10 Pa·s. 단, 온도가 명시된 것은 spiral-flow 행이며 gel/viscosity의 상세 시험온도·전단률·시험법·오차는 not found. 제조사 자료이고 독립 검증값은 아니다. https://europe.kyocera.com/products/uploads/eu/Data%20sheet_SC_Epoxy%20Molding%20Compound_202004.pdf .

다온도·다전단·다경화도 조건의 EMC 전체 CCM 계수에 대한 상호 호환 가능한 통계적 범위와 재료 간 공분산: **not found**. 따라서 서로 다른 출처의 \(\alpha_g\), KS 계수, Cross 계수를 섞어 실물 정답으로 승인하지 않는다.

### 3.3 NIST 다중반응 경화 계측

Ran Tao, Sukrut Prashant Phansalkar, Aaron M. Forster, Bongtae Han (2023), IEEE 73rd Electronic Components and Technology Conference (ECTC), pp.1319–1326, https://doi.org/10.1109/ECTC51909.2023.00225 ; 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 .

Table I의 TGA 기준 필러 질량분율: transfer용 EMC-1 87%, EMC-2 88%, compression용 EMC-3 92%. EMC-2의 첫·둘째 발열에 대한 Kissinger 겉보기 활성화 에너지는 각각 74.3 ± 0.8 및 53.4 ± 5.6 kJ/mol(Fig.4); 첫 반응 종료시 전체 반응열 기준 전환율은 Table II에서 0.78–0.84. 이 두 활성화 에너지는 KS의 \(E_1,E_2\) 두 항과 동일 개념이 아니라 서로 다른 발열 반응에 대한 값이다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 .

[한계] 하나의 DSC 발열이 지배적인 재료에는 단일 경화 상태가 유용할 수 있으나, 이 자료의 두 번째 반응은 무시하면 PMC와 고경화도 예측이 왜곡될 수 있다. 반대로 충전 직전/젤 이전 구간에 두 번째 반응이 항상 중요하다는 일반적 증거는 not found. 재료별로 반응 개시 시점과 젤점의 관계를 확인한다. 동일 논문 Fig.3–7 및 https://www.nist.gov/publications/investigation-cure-kinetics-advanced-epoxy-molding-compound-using-dynamic-heating-scan .

### 3.4 공정 조건의 사례와 모델 유효범위

| 공개 사례 | 조건 | 해석·주의 | URL |
|---|---|---|---|
| ASTM D3123-09(2017) | 150 ± 3 °C, 6.9 MPa | 표준화된 QC 시험 조건, 실제 캐비티와 동일 아님 | https://store.astm.org/d3123-09r17.html |
| 김희열, 2007, Table 2-2 | 180 °C, 이송 10 s, 금형 경화 45 s, transfer pressure라고 표기된 1.5 ton | 1.5 ton은 원문의 하중 단위이며 유효 면적/전달비가 없어 MPa로 변환 불가. 실측 충전 종료 시각과 이송 설정시간도 구분 | https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf |
| Franieck et al., 2021 | 165–185 °C, DEA 360 s; DSC 2–20 °C/min | 해당 EMC 및 해당 시험의 데이터 범위 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ |
| Schreier-Alt et al., 2011 | 약 175 °C, 5.7–12.5 MPa 압력 비교, 100 × 100 mm 캐비티, 높이 0.45/0.55 mm, 중앙 pin gate 2 mm | 압력 비교와 형상 실험은 구분해야 하며 각각의 완전한 동시 이력은 not found | https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf |
| Kocher et al., 2025 | 금형 설정 175 °C, 펠릿 처음 실온, 완전 충전 약 25 s | 공개 그림과 해석 사례; 플런저·온도·압력 원시 로그와 재료 계수 표는 not found | https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |

[제안] 모델 사용 가능 범위는 위 표의 모든 온도·압력을 합친 직육면체가 아니라 동일 재료별 시험의 실제 입력 공간이다. 도입 시 시험 범위의 \(T,\alpha,\dot\gamma,p,h\), 예열시간, 필러와 재료 lot, 게이트 형상 범위를 데이터로 명시한다. 외삽 결과는 실측 기반 판정에서 제외하거나 별도 불확도와 경고를 붙인다. 수치적 가정은 저관성·좁은 간격·균질 연속체·벽 no-slip이다. \(Re=\rho U h/\eta\), \(h/L\), \(d_\mathrm{filler,max}/h\)를 무차원 진단값으로 기록한다. 보편 적용 임계값: not found.

| 실패 모드 | 관측·근거 및 대응 |
|---|---|
| 국소 고점도 러너 벽 및 두 유입의 충돌 | Kocher et al. Fig.4–6은 실제와 비교한 러너 병목을 논의. 평균 점도 모델에 갇히면 경로 분할/CFD 필요. https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |
| 좁은 간격, filler migration/agglomeration, fingering | Schreier-Alt et al.에서 500 µm 미만 캐비티의 비균질 전면 사례; 이는 모든 EMC의 임계두께가 아니다. Fig.12의 45/53 µm filler cut, 90 wt% 비교는 재료 특이 사례. https://doi.org/10.1016/j.microrel.2010.10.008 |
| 기판 변형에 의한 비대칭 흐름 | Schreier-Alt et al. Fig.9–10의 FR-4 buckling 사례; 열-구조 연성 필요. https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf |
| 다이 상하 분기와 공기 포획 | 김희열 Fig.4-6/7; 단일 체적 상태로 void 위치를 예측하지 않음. https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf |
| 확산 제어/유리화/다중 반응 | 단일 KS의 고경화도 오차 및 DSC/DEA 정의 차이. https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 |
| 보압·수축·이형·PMC·응력 및 신뢰성 | 충전 성공과 별도 모델/판정. Lin et al.의 PMC 해석은 충전율만으로 응력·warpage를 보증할 수 없음을 보여주는 관련 실험이다. https://link.springer.com/article/10.1007/s00170-022-10436-4 |

## 4. (d) 공개 short-shot 및 열경화 데이터

### 4.1 실제 충전 이미지와 조건

| ID / 자료 | 원시 관측 위치 및 형식 | 입력·조건 | 불확도 및 사용 가능성 | URL |
|---|---|---|---|---|
| F1 Kocher, Hofmann, Guillon (2025), COMSOL Conference Amsterdam | PDF p.4 Fig.3(a–c) 실험 사진, (d–f) 계산; 그림의 시간 표기는 10, 14, 18 s, 본문 완전 충전 약 25 s | 175 °C 금형, 펠릿 실온 시작; 속도 제어에서 보압으로 전환 | 보압 생략 후 경화 및 전면 발포 때문에 실제 이동전면과 차이. 사진 scale·원본 mask·압력/위치 로그·젤 실측·카메라 교정 not found. 시각/정성 비교용 | https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |
| F2 Schreier-Alt, Rehme, Ansorge, Reichl (2011), Microelectronics Reliability 51, 668–675 | PDF Fig.9 A–F, Fig.10–12 실제 short-shot, Fig.14 실제/계산, Table 2 캐비티 치수, Table 1 압력 비교, Fig.13 점도 | Fig.9의 25 mm 변 FR-4, Fig.12 45/53 µm filler cut, 90 wt%; Table 2의 100 mm 정방형 높이 0.45/0.55 mm | 압력 해제 후 모양 변형 가능. 압력계 비교는 앞 표. 사진 중단시간·투입량 시계열·화소 및 치수 불확도 not found. 형상/모델 실패 경계용 | https://doi.org/10.1016/j.microrel.2010.10.008 ; https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf |
| F3 김희열 (2007), 고려대 석사 | Fig.4-6 현재 리드프레임, Fig.4-7 최적 리드프레임 실제와 시뮬레이션 short-shot; Fig.4-3 spiral 비교(실험 35 inch, 계산 34 inch); Fig.4-1/2 DSC·점도 | 66TSOP II LOC, 22.22 × 10.16 × 1.00 mm, 리드프레임 두께 0.125 mm, SV-7500-SL, Table 2-1/2-2 | 실제 short-shot 정밀 시각 및 주입압력 시간 이력, 실측 장비 불확도 not found. 동일 패키지 사례이나 저차원 모델의 정확도 보증 불가 | https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf |
| F4 Saeki & Kono, Hitachi, Three-Dimensional Flow Analysis of a Thermosetting Compound during Mold Filling | Fig.8(b) short-shot 실제 사진, Fig.8(a) 6.15 s 계산과 비교, Fig.7 시계열은 계산 그림 | Table 1: EMC 예열 80 °C, 금형·삽입물 180 °C, transfer time 7 s | 실제 촬영/중단시간의 독립 로그·계측 불확도·압력 이력 not found. 공개 사본에서 출판년도·학회명 확정 not found; 1990 원 연구와 혼동 금지 | https://www.flow3d.com/wp-content/uploads/2014/08/Three-Dimensional-Flow-Analysis-of-a-Thermosetting-Compound-during-Mold-Filling.pdf |
| F5 Saeki & Kaneda (1990), JSME International Journal Series II 33, 486–493 | 원형 채널의 점도 변화 실험 비교(발행처 초록 확인) | 상용 에폭시, 비등온 원형 유로 | 이번 조사에서 전문 수치 표/기기 불확도를 직접 확인하지 못함: not found. 유동망의 추가 검증 후보 | https://www.jstage.jst.go.jp/article/jsmeb1988/33/3/33_3_486/_article/-char/en |

F1의 PDF p.4 그림은 직접 스크린샷으로 확인하였다. F2–F4의 PDF 그림은 공개 본문/캡션·텍스트는 확인했으나 웹 PDF 스크린샷 호출은 캐시 오류로 실패하였다. 디지털화 완료 또는 원본 화소에 대한 정확한 측량을 수행했다는 주장은 하지 않는다. Short-shot을 일부러 중단한 시각 이후에도 재료가 움직이거나 발포할 수 있으므로, 정량 검증에서 보압 없는 중단 조건을 모사하거나 이 편향을 별도 평가한다. https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf .

### 4.2 공개 열경화 수치 데이터: NIST (최우선)

논문: Tao et al., 2023 IEEE ECTC, https://doi.org/10.1109/ECTC51909.2023.00225 .
공개 데이터 레코드: https://data.nist.gov/od/id/mds2-2948 ; 카탈로그 메타데이터 및 전체 다운로드 링크: https://catalog.data.gov/dataset/cure-kinetics-of-advanced-epoxy-molding-compound-using-dynamic-heating-scan . 식별자 ark:/88434/mds2-2948. 카탈로그는 그림 1–8 XLSX와 각각의 sha256 파일, README를 공개 배포 항목으로 명시한다.

| 위치 | 데이터의 용도 | 직접 공개 URL |
|---|---|---|
| Fig.2 ECTC.xlsx | EMC-2 비등온 DSC 열유속 vs 온도, 여러 승온 속도 | https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%202%20ECTC.xlsx |
| Fig.3 ECTC.xlsx | 두 번째 발열 식별을 위한 스케일 조정된 열유속; 원 단위로 환원 필요 | https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%203%20ECTC.xlsx |
| Fig.4 ECTC.xlsx | Kissinger 적합 비교용 | https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%204%20ECTC.xlsx |
| Fig.5 ECTC.xlsx | 첫 반응 속도 관측과 적합 결과 | https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%205%20ECTC.xlsx |
| Fig.6 ECTC.xlsx | 두 번째 반응 속도 관측과 적합 결과 | https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%206%20ECTC.xlsx |
| Fig.7 ECTC.xlsx | 총 전환율 실험과 계산, 측정/모델 계열 구분 | https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%207%20ECTC.xlsx |
| Fig.8 ECTC.xlsx | 완전 경화 후 DSC 두 번째 승온 결과 | https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%208%20ECTC.xlsx |
| README | 데이터 설명 | https://data.nist.gov/od/ds/mds2-2948/2948_README.txt |
| Fig.5 체크섬 예 | 데이터 수집시 파일 검증 | https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%205%20ECTC.xlsx.sha256 |

XLSX 위치는 카탈로그에서 확인하였다. 각 XLSX의 내부 sheet/column명, 기기의 acquisition-level 원시 전압 또는 파일 내부의 실제 수치 전체, README의 텍스트는 이번 웹 접근에서 직접 확인하지 못했다(not found; README 접근 캐시 오류). 따라서 이 자료는 논문 그림을 구성한 공개 수치 데이터로 분류하며 미가공 장비 raw file이라고 부르지 않는다. 논문 그림과 표는 원문을 직접 확인했다.

NIST 시험은 질소 50 mL/min, 밀봉 40 µL 알루미늄 팬, 미경화 EMC의 -40 °C부터 250 °C까지 1–30 °C/min 동적 DSC; 일부 측정은 더 높은 최종온도. 연구의 §II.B는 온도 및 열유속 표준불확도를 각각 ±1%, ±3%로 추정한다. Table II 각주에는 \(u(\Delta H)=0.1\) J/g, \(u(T)=0.1\) °C로 표기된다. 이 표의 불확도와 전체 측정 시스템의 ±1%/±3% 기술은 다른 맥락이므로 임의로 합치거나 작은 값만 고르지 않는다. 온도 %의 기준값 등 상세 불확도 예산: not found. 근거: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 (인쇄 pp.1321–1322, PDF p.3–4; 스크린샷 확인).

Table II의 수치를 재정리하면 다음과 같다. \(\Delta H_1\) 및 \(\Delta H_T\)는 EMC 전체 시편 질량 기준 J/g, \(\alpha_1=\Delta H_1/\Delta H_T\), \(T_{p1},T_{p2}\)는 각 발열 피크 온도. not found는 원문 N/A.

| 승온 °C/min | 첫 반응열 J/g | 총 반응열 J/g | 첫 반응 종료 전환율 | 첫 피크 °C | 둘째 피크 °C |
|---:|---:|---:|---:|---:|---:|
| 1 | 20.2 | 25.9 | 0.78 | 118.2 | 185.5 |
| 3 | 20.0 | 24.9 | 0.80 | 135.0 | 211.4 |
| 6 | 19.8 | 24.4 | 0.82 | 147.9 | 247.4 |
| 10 | 20.0 | 23.9 | 0.84 | 158.1 | 257.3 |
| 20 | 20.1 | not found | not found | 170.9 | not found |
| 30 | 20.1 | not found | not found | 179.4 | not found |

출처: Tao et al. (2023), Table II, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 . 반응열 범위는 해당 EMC-2와 해당 가열 시험에 국한된다. 6/10 °C/min에서는 Fig.3에 더 높은 온도까지 연장된 시험이 있으므로 둘째 피크가 250 °C 초과일 수 있다. 첫 반응열 정규화는 전체 경화도의 분모로 대체하면 안 된다.

### 4.3 추가 경화 데이터와 관측량 구분

Franieck et al. (2021), Polymers, Fig.3–4 DSC 측정과 모델, Fig.5 DEA 실측, Fig.6–7 추가 등온 조건과 예측, Fig.8 TMA, Fig.9 계산 비교, Table 2–3 경화 계수. 164·174·183 °C의 추가 등온 측정이 모델 구축에 사용하지 않은 검증 조건이라고 본문에 명시되어 있다. DEA의 원시 수치 파일 및 기기 불확도: not found. https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ .

Hsieh, Wang, Ho, Wang (2000), Polymer Engineering & Science 40, 418–429, Chemorheological analysis of an epoxy-novolac molding compound, https://doi.org/10.1002/pen.11175 . DSC와 동적 유변학을 함께 사용한 원 연구로 초록에서 약 \(\alpha<0.05\)의 초기 상태와 더 높은 경화도의 점도 거동 차이를 보고한다. 이 수치는 특정 시료에 대한 결과이고 모든 EMC의 임계값으로 쓰지 않는다. 공개 전문 계수 표·데이터 파일: not found.

### 4.4 결측 자료 정리

| 요청 자료 | 확보 판정 |
|---|---|
| 같은 EMC 배치의 DSC, 다전단 점도, 독립 젤점, 전체 압력 및 재료 온도 시계열, 시간별 3D fill fraction | not found |
| short-shot 사진의 원본 mask, scale 및 카메라 측량 불확도 | not found |
| F1–F4의 실제 시점별 압력/플런저 위치/온도 raw logs | not found |
| 각 EMC의 젤점 \(\alpha_g\) 실측 표준불확도와 열·유동 계수 공분산 | not found |
| NIST의 논문 그림 수치 파일 링크 | 확보(파일 내부는 미검사) |
| NIST DSC 논문 Table II와 표 각주 불확도 | 확보 |
| 현장 생산용 공통 fill fraction 허용오차 및 gel margin | not found |

## 5. (e) 홀드아웃 검증 설계와 사전 판정 계약

### 5.1 검증 V1: 해석해 코드 검증(verification)

[제안] 물성 상태를 고정하고 \(\alpha_0=0\), 반응속도=0, \(\eta=\eta_\mathrm{const}\), 평행판 \(h,w,L>0\), 게이트 저항 없음, \(\Delta p\) 일정인 인공 시험을 사용한다. 임의의 양의 SI 입력 세트를 테스트 코드에 명시하고 \(x^2=x_0^2+h^2\Delta p t/(6\eta)\) 및 \(t_f=6\eta(L^2-x_0^2)/(h^2\Delta p)\)와 비교한다. 검증 항목: 질량 보존, 상수점도 극한, 압력이 0일 때 정지, gel event에서 차단, 다분기 질량수지, 저장/복원 동일성, 시간간격 반감시 오차 감소. 이 시험은 실험 검증(validation)이 아니다. 참고 모델: https://doi.org/10.1002/aic.690280213 ; https://doi.org/10.1299/jsmeb1988.33.3_486 .

### 5.2 검증 V2: 실제 공개 데이터의 경화 홀드아웃

**실행 가능한 공개 검증 후보**: NIST EMC-2 첫 반응의 승온 속도 6 °C/min을 통째로 홀드아웃하고, 1·3·10 °C/min 계열만 적합에 사용한다. Fig.5 XLSX의 실험 계열을 선택하고, Fig.2/3은 baseline/온도 확인용, Table II의 홀드아웃 행은 실제 비교값이다. 이 보고서가 해당 수치를 이미 보았으므로 현재 연구자에게 완전한 블라인드라고 주장하지 않는다. 미래 구현 담당자의 예측을 먼저 봉인한 다음 별도 담당자가 6 °C/min 계열을 공개하는 방식으로 실행한다. 발표 논문의 계수는 전체 시험을 이용해 추정했을 가능성이 있으므로, 진정한 홀드아웃에서는 논문 피팅선을 사용하지 않고 훈련 계열로 다시 식별한다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 ; https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%205%20ECTC.xlsx .

| 항목 | 사전 고정 사양 |
|---|---|
| 시료 | NIST EMC-2, 동일 재료 첫 반응 |
| 입력 이력 | \(T(t)=233.15+0.1t\) K, t는 -40 °C부터의 s. 6 °C/min을 K/s로 변환. 관측 첫 반응 구간은 훈련 데이터에서 정의한 공통 baseline/분리 규칙으로 결정 |
| 초기 상태 | DSC 미경화 시편, KS 기본형 \(\alpha_1(0)=0\). 순수 자기촉매형 \(\dot\alpha_1=k\alpha_1^m(1-\alpha_1)^n\)은 정확한 0에서 멈출 수 있으므로 작은 초기값을 결과를 보며 고르지 않음. 비자기촉매항 또는 훈련 자료에서 고정한 초기 조건 사용 |
| 예측 출력 | 첫 반응 열량 \(H_1\) [J/g], 첫 피크 온도 \(T_{p1}\) [°C], 반응속도 \(r_1(T)\) [s⁻¹] 또는 Fig.5 정의에 일치하는 값, 정규화 경화도 [1] |
| 기준 | Fig.5 실측 계열 및 Table II. 전체 \(\alpha\)와 첫 반응 내부 \(\alpha_1\)의 분모 구분. 원 파일 확인 후 데이터 정의 동결 |
| 오차 | \(e_H=\hat H_1-H_1\) J/g; \(e_T=\hat T_p-T_p\) °C; \(RMSE_r=\sqrt{\sum_i(\hat r_i-r_i)^2/N}\) s⁻¹; 경화도 RMSE는 무차원 또는 100배 percentage points |
| 허용오차 | 테스트 열람 전 제조상 의사결정에 필요한 최대 허용 편차, 측정 불확도 및 수치오차를 등록. 구체적인 범용 산업 허용치 not found |
| 결과 | 실행하지 않았음; held-out score / pass 여부: not found |

첫 반응 모델의 오류를 평가하는 것이며 이 조건은 생산 몰딩에서의 비등온 수지 열이력과 같다고 주장하지 않는다. Fig.5의 반응속도 정규화에 필요한 \(H_1\)을 검증 데이터에서 가져와 예측을 보정하면 누설이므로 훈련 데이터에서 고정하거나 사전에 독립 열량 시험으로 측정한다. 필요하면 Fig.2/3의 열유속 자체를 W/g로 예측하여 정규화 누설을 피한다. 참고: NIST Fig.2–7, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936408 .

대안 V2b: Franieck의 165,170,175,180,185 °C 등온 DEA로만 모델을 보정한 뒤 174 °C (447.15 K) 일정 등온을 홀드아웃. 원 논문 Fig.6/7의 검증점 중 하나다. 예측은 \(a(t)\)와 \(t_{a=0.5}, t_{a=0.9}\) [s]이며 \(\alpha_g\)나 기계적 젤 시간으로 대체하지 않는다. Figure 6/7의 실제 점을 원 수치 파일 또는 블라인드 디지털화로 확보한다. 계측 시각 정의와 센서 지연, 실측 곡선의 수치 불확도는 not found; 확보 전에는 정성 후보. https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ .

### 5.3 검증 V3: 공개 short-shot 홀드아웃의 제한

Kocher et al. F1의 18 s 실험 short-shot Fig.3(c)를 미리 정해 홀드아웃으로 삼고 앞선 10/14 s도 정량 적합이 아닌 별도 진단에 쓸 수 있다. 금형 175 °C, 초기 실온 펠릿, 속도 제어 이송을 입력 이력의 알려진 부분으로 설정한다. 그러나 정확한 CAD, 플런저 속도 이력, 수지 예열 시간과 온도, 압력 상한, 점도 계수, 실측 젤 시간이 모두 공개되지 않았으므로 완전한 재현 계산은 불가능하다. 18 s 이미지를 이용해 저항을 보정한 뒤 그 이미지와 비교하는 것은 검증이 아니다. 그 그림을 보고 작성한 본 보고서 또한 블라인드 결과를 제공하지 않는다. **정성 benchmark만 가능**, 수치 성능과 허용오차 판정 not found. https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

김희열 F3의 Table 2-1/2-2는 알려진 실제 재료, 치수, 이송 및 경화 조건을 갖고 있으나 하중을 압력으로 바꿀 유효 면적, 상세 유로 및 실제 시간 이력, 독립 젤값이 없다. Fig.4-7을 최적 리드프레임 홀드아웃 후보로 사용할 수 있지만 현 상태에서는 정성 비교에 그친다. https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf .

### 5.4 검증 V4: 충전과 젤의 경쟁을 검증하는 신규 실험 계약

[제안] 공개 논문의 결측을 보완하기 위해 동일 EMC lot의 독립 재료 시험을 먼저 끝낸 후, 생산용 금형 또는 계측 가능한 단순 슬릿 금형에서 한 레시피를 통째로 블라인드 검증한다. 다음은 구체적 **제안 시험 입력**이지 이미 공개된 실험 결과가 아니다. Franieck의 슬릿 크기와 시험 온도는 설계의 참고값일 뿐 해당 연구가 아래 압력 실험을 했다는 뜻이 아니다.

| 항목 | 제안 입력 이력/평가 |
|---|---|
| 형상 | 단일 film gate의 직사각 슬릿 \(L=135\) mm, \(w=15\) mm, \(h=1\) mm, 실제 측량 결과와 gate/runner 치수 첨부. 기하 선택 참고 https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ |
| 예열 및 온도 | t=-10 s에서 펠릿 초기 실측 25 °C 목표, 금형 벽 175 °C 설정, t=-10~0 s 예열, t=0~20 s 전송 시도. 수지 초기온도와 실제 온도 시간기록 제공. 온도 참고 https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; -10/20 s는 실험 설계 예시 |
| 압력 모드 | t=0~2 s에 게이지 차압 0→6 MPa 선형 상승, t=2~20 s에 6 MPa 유지(실제 장비/금형 허용 범위 내에서만 적용). 완전 충전 또는 중단 발생 시 이송 종료. 6 MPa는 연구 제안값이며 사례 압력은 https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf |
| 관측 | 실제 \(p_\mathrm{in}(t),p_c(t),p_\mathrm{air}(t),s_p(t),T_w(t)\), 단면 및 재료 lot ID, 초기·유입 \(\alpha\)의 독립 추정, 투입 질량 |
| short-shot | 별도 반복 샷을 5, 10, 15 s에 중단해 사진 및 질량 기록(제안 시간). 중단 뒤 보압과 경화 조건을 동일하게 통제 |
| 독립 젤 | 동일 lot, 실제 수지 열이력으로 반복 다주파수 레오미터 시험, DSC 병행하여 \(\alpha_g\) 환산. https://doi.org/10.1122/1.549853 ; https://www.iso.org/standard/76033.html |
| 예측 | \(x(t)\) mm, \(100 f(t)\) %, \(t_f,t_\mathrm{block},t_g\) s, \(V_\mathrm{short}\) mm³, gate/runner 압력 MPa; 완전충전 실패 시 원인 코드 |
| 분리 | 물성 시험·훈련용 다른 금형/온도 조건으로만 적합; 이 레시피의 사진, 실제 충전 결과, 말단 센서 결과는 봉인. 실제 입력 센서 이력은 모델 입력으로 제공하되 출력에 해당하는 채널은 봉인 |
| 실행 여부 | 신규 제안이며 미실행. 관측값 및 오차 not found |

실제 물성에 비해 압력이 너무 낮거나 시간이 길어 실패할 수도 있다. 이것도 유효한 결과이다. 온도와 압력 조건을 현장 안전·장비 한계 및 독립 실험으로 승인받고 나서 실시하며 위 수치는 생산 최적값이 아니다. 가능하면 블라인드 조건을 두 갈래(충전 성공 및 경계/실패)로 늘리되 해당 레시피의 결과를 보고 조건을 바꾸지 않는다. 반복 샷은 샷 단위 분리이며 한 샷의 인접 시점들을 랜덤으로 훈련/검증에 나누지 않는다.

### 5.5 관측량, 오차 단위 및 사전 허용오차

각 관측량의 오차를 동일한 측정 기준에 대해 계산한다. 아래 식은 제안 판정 계약이며 유효성 기준은 실제 공정 요구로 고정한다.

$$
e_{t_f}=\hat t_f-t_f\quad[\mathrm{s}],\qquad
e_{t_g}=\hat t_g-t_g\quad[\mathrm{s}],
$$

$$
RMSE_x=\sqrt{\frac1N\sum_{i=1}^{N}(\hat x(t_i)-x_\mathrm{obs}(t_i))^2}\quad[\mathrm{mm}],
$$

$$
RMSE_f=100\sqrt{\frac1N\sum_{i=1}^{N}(\hat f(t_i)-f_\mathrm{obs}(t_i))^2}\quad[\mathrm{percentage\ points}].
$$

\(N\)은 같은 시간에서 비교 가능한 사전 정의 관측점 개수. 시계열 밀도가 조건마다 다른 경우 샷별 metric을 먼저 계산한다. 2D 그림의 정량화가 가능하면 \(IoU=|M_\mathrm{pred}\cap M_\mathrm{obs}|/|M_\mathrm{pred}\cup M_\mathrm{obs}|\), mask 영역 단위는 pixel 또는 물리 면적, 분모는 두 충전영역의 합집합. 합집합이 비어 있으면 사전 규칙으로 제외 또는 별도 처리. 3D 전체 체적률과 동일 지표가 아니다. \(e_p=\hat p-p_\mathrm{obs}\) MPa를 압력 제어 입력 자체가 아닌 독립 캐비티 위치의 압력 관측에 대해 평가한다. 성공 분류에서는 \(FP/N_\mathrm{fail,obs}\)를 실제 실패를 성공으로 분류한 위험률로 보고한다(실제 실패가 0이면 undefined). 측정 방식 참고: https://doi.org/10.1016/j.microrel.2010.10.008 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf .

불확도 예산: 계측기 calibration, 위치·두께, 압력 offset, 온도 지연, 샷간 반복성, 이미지 디지털화, 모델 입력의 불확도 전파 및 적분 오차를 구분한다. 표준불확도 \(u\)는 측정량과 같은 단위, 독립 항에 대해 \(u_c=\sqrt{\sum_j u_j^2}\), 상관된 입력이면 \(u_c^2=\mathbf J\mathbf\Sigma\mathbf J^\top\) (민감도 \(\mathbf J\), 공분산 \(\mathbf\Sigma\)). 예측-측정 차이의 \(u_e\)는 양쪽의 불확도와 공분산을 반영하며 미지의 모델 구조오차를 측정불확도에 임의로 흡수하지 않는다. \(U=k u_e\), \(k\)는 사전에 정의한 coverage factor; 정규 근사에서 \(k\approx2\)는 약 95%에 대응하나 항상 그런 것은 아니다. 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E .

[사전 판정 제안] 공정상의 허용오차 \(\delta_\mathrm{req}\)를 데이터 확인 전에 결정하고, 선택한 확장불확도 \(U\)로 guard-band를 둔다. \(|e|+U\le\delta_\mathrm{req}\)이면 pass, \(|e|-U>\delta_\mathrm{req}\)이면 fail, 그 사이면 indeterminate. 이 규칙은 본 연구의 보수적 결정 방식이지 GUM이 모든 상황에 강제한 규칙이 아니다. \(U>\delta_\mathrm{req}\)이면 계측/모델 입력의 정밀도가 부족하므로 기준을 사후 완화하지 않고 판정을 보류한다. \(\delta_\mathrm{req}\)는 제품상 허용 미충전량, cycle time 및 불량 비용과 허용 가능한 잘못된 성공판정 위험으로 결정한다. 보편적인 5%, 10% 등의 제품 승인 값: not found.

예시로 프로젝트가 충전시각 요구오차 1.0 s를 사전에 채택하고 시간 측정 및 예측 입력의 합성 확장불확도가 0.3 s이면 절대 오차 0.7 s 이하는 pass라는 계산이 된다. 이는 순수 산술 예시이고 실제 산업 요구 또는 측정 결과가 아니다. 젤 여유의 판정은 \(\hat t_\mathrm{block}-\hat t_f\)의 불확도 및 필요한 안전 여유를 사전 설정하며 여유가 오차 범위 안에 들어오면 indeterminate로 처리한다.

사전등록 문서에는 모델 버전/hash, 자료 DOI와 파일 체크섬, 훈련/홀드아웃 분리, 물성 단위와 초기 상태, 온도·압력 이력, 실패 정의, 정확도·오류율 한계, 결측 처리, 시간보간 방법, 계측기 불확도, 수치 허용오차를 저장한다. 실제 결과에 맞춰 변경한 기준은 새로운 시험 버전으로 기록하고 기존 시험에 소급 적용하지 않는다. 측정 불확도의 근거: https://doi.org/10.59161/JCGM100-2008E ; 공개 홀드아웃 데이터의 근거: https://catalog.data.gov/dataset/cure-kinetics-of-advanced-epoxy-molding-compound-using-dynamic-heating-scan .

## 6. TAKT 공정 모델로 구현할 때의 인터페이스 제안

[제안] 공통 엔진은 경화·열·압력망의 상태를 소유하고 반도체 몰딩 어댑터는 재료와 경계 역할을 바인딩한다. 이 구성이 기존 프로젝트에 이미 구현되어 있음을 의미하지 않는다.

~~~yaml
model_id: emc_transfer_fill_gel_v1
scope: transfer_molding
geometry:
  regions: [pot, runner, gate, cavity, vent]
  required: [free_volume, path_length, gap, width, gate_cross_section]
material:
  required: [density, cp, total_reaction_enthalpy, cure_model,
             viscosity_model, gel_conversion, valid_domain]
  provenance: [material_lot, measurement_method, source_url,
               units, fit_covariance, data_hash]
boundary:
  required: [mold_temperature_history, initial_resin_temperature,
             initial_conversion, plunger_mode_history,
             pressure_limit, vent_pressure_history, shot_mass]
state:
  per_parcel: [mass, temperature, conversion, age, position]
  per_path: [fill_front, flow_rate, pressure, gel_or_block_state]
outputs:
  [fill_fraction, fill_time_s, gel_time_s, blocking_time_s,
   short_volume_m3, fill_margin_s, pressure_history,
   status, model_domain_flags]
status:
  [filled, short_shot_gel, pressure_limited, shot_mass_limited,
   transfer_timeout, vent_limited, indeterminate, out_of_domain]
validation:
  [analytic_verification, independent_thermal_holdout,
   independent_rheology_holdout, independent_coupled_holdout]
~~~

권고 단계: (1) 먼저 해석해와 단위 검증; (2) NIST 데이터에서 경화 모델 홀드아웃; (3) 동일 lot의 별도 레오미터와 젤시험; (4) 단순 슬릿에서 압력/전면 동시 검증; (5) 실제 분기·박형 패키지로 승격. 공개 그림과 잘 맞는 CFD가 존재한다는 사실만으로 이 축약 모델을 자동 승인하지 않는다. 참고: https://doi.org/10.1002/aic.690280213 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; https://catalog.data.gov/dataset/cure-kinetics-of-advanced-epoxy-molding-compound-using-dynamic-heating-scan .

## 7. 조사 제한 및 최종 판정

- 공개 원문/그림을 가능한 범위에서 열어 확인했지만 일부 발행처와 PDF 스크린샷 접근 오류가 있었다. 유료 표준의 전문, 일부 원 논문 전문, NIST XLSX 내부 열·행 및 README는 확인하지 못했다. 따라서 원문 표에서 검증된 값과 메타데이터에서 확인된 링크를 구분했다.
- DSC 및 DEA 계수는 독립 물성 시험의 피팅 결과이지 유일한 보편 계수가 아니다. \(\alpha_g=0.4\)의 독립 젤 측정 및 같은 재료에 대한 완전한 물성-공정 데이터는 not found.
- 실측 홀드아웃 계산을 실행하지 않았다. NIST의 6 °C/min 조건과 신규 슬릿 실험 계약을 사전 지정하였지만, 이 보고서에는 이미 공개된 관측표도 포함되어 있어 본 보고서 작성자는 블라인드가 아니다. 실제 수치 검증과 통과 판정은 미완료이다.
- 저차원 이동 전면·유동망 구조와 신규 실험 이력 및 허용오차 결정 규칙은 사용자의 별도 지정이 없으므로 연구 제안으로 선택하였다. 압축 몰딩 사례는 구성식 참고에만 사용하였다.
- 판정: **구현 후보 채택 / 독립 실측 정확도 승인 보류.** 지배방정식의 계열과 공개 경화 데이터는 확보했고, 실제 전면 그림도 확보했으나, 동일 EMC의 전체 충전-젤 경쟁을 정량 재현하는 완전한 공개 자료는 not found.

## 8. 권고–출처 추적 표

| ID | 권고 | 근거·출처 URL |
|---|---|---|
| R01 | 예열부터 이형까지 경계를 정의하고 충전과 보압/경화·PMC를 분리 | https://link.springer.com/article/10.1007/s00170-022-10436-4 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |
| R02 | 금형·수지 온도와 게이트/캐비티 압력 및 실측 형상을 동기 계측 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ ; https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf |
| R03 | DSC 반응열 기준 경화도와 Kamal–Sourour ODE 채택 | https://www.iso.org/standard/88107.html ; https://doi.org/10.1002/pen.760130110 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ |
| R04 | Cross–Castro–Macosko 점도, 계수 단위·지수 부호를 재료별로 고정 | https://doi.org/10.1002/aic.690280213 ; https://link.springer.com/article/10.1007/s00170-022-10436-4 ; https://doi.org/10.3390/polym17101301 |
| R05 | 독립 젤점과 유동 한계를 분리, 단일 G'–G'' 교차만 사용하지 않음 | https://doi.org/10.1122/1.549853 ; https://doi.org/10.1002/pen.760272209 ; https://www.iso.org/standard/76033.html |
| R06 | 압력 제한형 슬릿/러너 저항망과 이동 전면, 재료 열이력 및 경화 이송 결합 | https://doi.org/10.1299/jsmeb1988.33.3_486 ; https://doi.org/10.1002/aic.690280213 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |
| R07 | spiral flow는 QC 참고값으로만 사용하고 실제 충전성/젤점을 독립 평가 | https://store.astm.org/d3123-25.html ; https://store.astm.org/d3123-09r17.html |
| R08 | 다중 반응 및 유리화가 나타나면 단일 KS의 적용범위를 제한 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812/ ; https://doi.org/10.1109/ECTC51909.2023.00225 |
| R09 | 박형·복잡·공기포획 형상은 2D/3D 상위 모델로 전환하고 별도 검증 | https://doi.org/10.1016/j.microrel.2010.10.008 ; https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf |
| R10 | 공개 short-shot F1–F4를 정성 검증/형상 한계 판정에 활용하되 압력·시간 로그 없이는 정량 승인 금지 | https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf ; https://www.sensorprod.com/wp-content/uploads/2023/09/wp_sea-2010-10.pdf ; https://dcollection.korea.ac.kr/public_resource/pdf/000000018502_20260316170654.pdf ; https://www.flow3d.com/wp-content/uploads/2014/08/Three-Dimensional-Flow-Analysis-of-a-Thermosetting-Compound-during-Mold-Filling.pdf |
| R11 | NIST 공개 그림 수치 데이터에서 승온 이력 전체를 홀드아웃하여 경화 모델 검증 | https://data.nist.gov/od/id/mds2-2948 ; https://catalog.data.gov/dataset/cure-kinetics-of-advanced-epoxy-molding-compound-using-dynamic-heating-scan ; https://data.nist.gov/od/ds/ark:/88434/mds2-2948/Figure%205%20ECTC.xlsx |
| R12 | 허용오차와 불확도 및 실패/미판정 규칙을 결과 확인 전 동결 | https://doi.org/10.59161/JCGM100-2008E |
| R13 | 충전 완료와 젤/유동 차단 사건을 분리하고 압력 및 재료 한계까지 기록 | https://doi.org/10.1002/aic.690280213 ; https://www.comsol.jp/paper/download/1612771/FINAL_TransferMolding_COMSOL_Amsterdam-2025.pdf |
| R14 | 동일 재료의 독립 DSC·점도·젤 및 신규 충전 실험이 확보될 때까지 공정 자동 승인은 보류 | https://www.iso.org/standard/88107.html ; https://www.iso.org/standard/76033.html ; https://doi.org/10.1122/1.549853 ; https://doi.org/10.59161/JCGM100-2008E |
