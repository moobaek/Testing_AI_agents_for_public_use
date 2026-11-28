---
id: S110-webgpt-data
question_id: S110
domain: semiconductor-processes
source: webgpt-data
title: 열처리 이력에 따른 불순물 확산 깊이
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIFFUSION 행의 공정 모델·실측 연결 한계
---
# S110 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S110 — 열처리 도펀트 접합 깊이: 다시 사용할 수 있는 실측 증거와 재현 자산

조사일: 2026-11-29. 대상: Si 웨이퍼의 도펀트 농도 프로파일이 열 이력에 의해 변화하는 단위 공정. 이번 보고서의 관점은 공개 데이터, 벤치마크 인스턴스, 코드, 재현 패키지, 계측 기준물질에 한정한다. 일반 물리 조사 보고서를 대체하지 않는다.

## 0. 결론 및 증거 등급

기존 일반 보고서(열람 확인, blob SHA 948b6ab38cc6beef088e3cd093638e6c88beb574): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S110/webgpt.md . Naganawa, Haddara, Ural, Stolk, Lee의 기존 전후 프로파일과 Fick 해 및 계수표는 그대로 참조하고, 새로운 재현 자산을 우선한다. Christensen의 기존 초록과 연결되는 학위논문은 독립적인 두 번째 실험으로 중복 계수하지 않는다.

**채택 권고:** 1차원 Fick 확산 + 실제 열 이력 적분을 compact model로 유지하되, 검증 장부를 네 종류로 분리한다. (1) 해석해 정답, (2) 독립 수치 솔버, (3) 계측 기준물질 및 계수 실험, (4) 별도 연구의 실제 전후 관측. (1)과 (2)의 합격은 구현 검증이지 공정 실측 합격이 아니다.

이번 검색에서 특히 가치 있는 신규 자산은 2025년 EPFL 연구의 Zenodo 원자료 등록, 2024년 Holmes 등의 P/F 전후 SIMS 그림, NIST P·As 이온주입 선량 표준물질 인증서, Christensen의 공개 학위논문, NIST FiPy 1D 확산 예제다. 다만 공개 아카이브 등록과 실제 파일 내부의 완전성 확인은 구별한다.

| 등급 | 재사용 대상 | 이번 조사에서 가능한 판단 |
|---|---|---|
| E0 | 해석해 및 합성 입력 | 코드 정답을 수학적으로 구성 가능. |
| E1 | FiPy, 교육용 코드, 수치 PDE 데이터 | 독립 계산 경로 및 회귀시험 후보. 실행 결과는 not found (이번 조사에서 실행하지 않음). |
| E2 | NIST P/As 선량 표준물질, SIMS 교정 비교 | 농도 적분값의 소급성 검토. 접합 깊이 정답이나 열처리 검증 자체는 아님. |
| E3 | 공개 논문 전후 그림, 독립 확산계수 | 물리 검증 후보. 그림만 있으면 원시 프로파일·오차·열 이력 결손을 기록. |
| E4 | 초기 및 최종 원시 배열, 실제 T(t), 경계조건, 독립 계수, 계측 불확도, 분리된 평가 계약을 모두 갖춘 세트 | 이번 조사에서 완전히 확인된 공개 데이터는 not found. Zenodo 등록은 찾았으나 내부를 확인하지 못했음. |

등급 자체는 본 프로젝트 제안이다. 공식 소스: https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html ; https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf ; https://zenodo.org/records/15279416 ; https://doi.org/10.1002/qute.202300316 .

표기 원칙: [확립] 수학적 법칙이나 공식 인증서가 직접 지지하는 내용, [실측] 특정 논문이 실제 관측한 결과, [관행] 그 자료를 재사용하는 계측·수치 절차, [제안] 우리 프로젝트의 시험 설계, [한계/논쟁] 조건 의존성 또는 자료 부족. not found는 이번 조사 범위에서 찾거나 확인하지 못했다는 의미다. 숫자 없는 공백은 임의 추정으로 메우지 않는다. 공개 읽기 가능 여부와 원자료 재배포 허용 여부는 서로 다르다.

검색 방법: 기존 보고서의 인용 목록과 데이터 후보를 확인한 뒤 Zenodo, 대학 기관 저장소, NIST 인증서, 논문 출판사, GitHub 코드와 공식 문서를 교차 검색하였다. 인증서 일부는 페이지 이미지까지 확인하였다. 일부 PDF의 페이지 이미지, 출판사 직접 열람 및 Zenodo 다운로드는 접근 제한으로 실패했다. 그 경우 검색 색인·공개 요약에서 확인된 항목만 기록하고, 파일 내부 내용·원시 수치·라이선스를 확인했다고 주장하지 않는다. 코드 실행, 그림 디지타이징, 신규 실험, 실제 blind hold-out 점수 계산은 하지 않았다.

## 1. (a) 검증 데이터의 입력·출력 계약

[제안] 기존 모델의 공정 경계는 바꾸지 않는다. 다만 실험 자산을 받아들이는 기준을 엄격히 한다. 시작은 주입·성장 또는 predeposition이 완료된 Si의 초기 상태이며, 종료는 정의된 열처리 및 냉각 이후의 상태다. 동일 웨이퍼의 SIMS 전후 계측이라고 쉽게 기록하지 않는다. 파괴 계측인 SIMS에서는 매칭된 별도 시편의 이력과 측정 위치가 중요하다. 계측에 대한 기본 자료: https://www.diva-portal.org/smash/get/diva2%3A9552/fulltext01.pdf (Christensen, 2004, Ch. 3); https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://doi.org/10.1002/qute.202300316 .

| 필드 | 수치·단위 | 실제 검증을 위해 제공해야 하는 데이터 |
|---|---|---|
| 시편 및 로트 | sample_id, pair_id, wafer_id, location | 전후 대응 관계, 재료·결정·방향, 주입·성장·선행 열처리의 이력, 반복 시편과 동일 시편 여부 |
| 초기 화학 프로파일 | 깊이 x [cm 또는 nm], 종별 C(x,0) [atoms/cm³] | SIMS 원시 카운트 또는 교정된 깊이-농도 배열, 검출한계, 측정법·표면 좌표 원점·불확도 |
| 배경과 활성 농도 | N_D, N_A [cm⁻³] | 반대형 배경 도핑과 활성·이온화 농도, 계측 방법. 총 원자 농도와 활성 캐리어 분리 |
| 외부 공급 | C_s(t) [atoms/cm³], J_s(t) [atoms/(cm² s)], Q [atoms/cm²] | 공급원·산화막·막의 두께 및 제거 시각, 소스가 계속 있는지, 차단되는지, 표면 손실이 있는지 |
| 열 이력 | 시간 t [s], 실제 웨이퍼 T(t) [K] | 시간 동기화된 측정 배열과 센서 교정, ramp-up/dwell/ramp-down, 분위기 및 공간 비균일성 |
| 최종 관측 | C(x,t_f), Q_f, x_C*, x_j [nm] | 초기와 같은 단위·깊이 기준, 독립 측정·반복, 교정 계수와 오차, 사전 고정 관측 지표 |

이 표는 데이터 수집 계약이다. SIMS 실제 시편·계측 예: https://doi.org/10.1002/qute.202300316 . 온도 계측의 별도 기존 NIST 근거(일반 보고서와 중복되므로 한 번만 인용): https://www.nist.gov/publications/calibration-radiation-thermometers-rapid-thermal-processing-tools-using-si-wafers-thin . 표면 공급과 산화에 따른 복합 경계 예: https://doi.org/10.1109/JPHOTOV.2020.3038331 .

### 1.1 인증 선량을 통한 농도축 검토

[확립/유도] 깊이축이 교정된 농도 프로파일의 면적당 도펀트 양은

$$Q=\int_0^L C_{\mathrm{excess}}(x)\,dx,$$

단위 atoms/cm², L은 분석 깊이 [cm], C_excess는 동일 종의 배경을 차감한 농도 [atoms/cm³]다. 차감할 배경의 정의를 저장한다. 주입 초과량이 아닌 전체 종의 선량이면 차감하지 않는다.

[제안] SIMS 신호비 r=I_d/I_m (무차원, 분석 이온/매트릭스 이온의 교정된 신호비)를 사용한 단순 선형 농도 환산의 경우, 인증 표준물질의 Q_ref를 이용한 유효 감도계수는

$$K=\frac{Q_{\mathrm{ref}}}{\int_0^L r(x)\,dx},\qquad C(x)=Kr(x).$$

K 단위 atoms/cm³. 실제 실험실에서 쓰는 RSF의 정의·매트릭스·동위원소·검출기 보정이 위 단순 모델과 일치하는지 확인해야 한다. 표준의 선량은 농도축 전체의 교정에 기여하지만 깊이축 자체를 인증하지 않는다. 균일한 sputter rate v [nm/s]의 경우에만 x=v t_s로 쓸 수 있으며, t_s는 SIMS sputter 시간으로 공정 열처리 시간이 아니다. 막이 바뀌면 구간별 깊이 교정이 필요하다. 관련 실험 근거: https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf ; https://www.nist.gov/publications/quantitative-measurement-arsenic-implant-dose-sims .

## 2. (b) 해석해와 공개 수치 자산의 연결

기존 일반 보고서와 중복되는 방정식은 비교용 정답의 정의로만 간결하게 정리한다. 확산법칙 근거: https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; C. F. Gibbon (1970), NBS SP 337, 확산 장. 독립 수치 구현 및 erfc 비교 예제: https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html .

[확립] 균일 온도와 희박 평형 확산에서 종별로

$$J=-D\partial_x C,\quad
\partial_t C=-\partial_x J,\quad
D(T)=D_0\exp[-E_a/(k_BT)],\quad
\Theta(t)=\int_0^tD(T(s))ds.$$

여기서 x [cm], t [s], C [atoms/cm³], J [atoms/(cm²·s)], D와 D_0 [cm²/s], E_a [eV], T [K], \Theta [cm²]. k_B=8.617333262×10⁻⁵ eV/K(반올림), T[K]=T[°C]+273.15. 상수 근거: https://pml.nist.gov/cuu/pdf/wallet_2022.pdf . D가 농도와 공간에 독립일 때 열 예산의 시간 변수 치환은 수학적 유도다.

반무한 매질, 초기 공급 종 초과농도 0, 일정 표면 공급 C_s [atoms/cm³]:

$$C(x,t)=C_s\operatorname{erfc}(x/(2\sqrt{\Theta})),\quad Q=2C_s\sqrt{\Theta/\pi}.$$

$$x_{C^*}=2\sqrt{\Theta}\operatorname{erfc}^{-1}(C^*/C_s).$$

초기에 Si 안의 매우 얇은 표면층에 유한 선량 Q [atoms/cm²]가 모두 있고 이후 표면·후면 유출입이 없는 경우:

$$C(x,t)=\frac{Q}{\sqrt{\pi\Theta}}\exp(-x^2/(4\Theta)),\quad
x_{C^*}=2\sqrt{\Theta}\sqrt{\ln[Q/(C^*\sqrt{\pi\Theta})]}.$$

두 식의 로그·역함수 인자는 무차원이며, 양의 깊이 교차가 존재하는 범위에서만 유효하다. C*는 사전 고정 농도 [atoms/cm³]. 반대형 활성 배경 농도와 같고 도펀트의 활성화·이온화 조건이 충족되는 경우에만 전기적 접합 깊이와 동일시할 수 있다. 일반적으로

$$x_j:\ N_D^+(x_j)-N_A^-(x_j)=0\quad\text{이며 순 도핑의 부호 변화}.$$

SIMS만으로 얻은 x_C*를 전기적 x_j로 이름 바꾸지 않는다. 활성 농도와 SIMS 구별의 신규 사례: https://doi.org/10.1016/j.solmat.2025.113808 ; https://doi.org/10.1002/qute.202300316 .

[유도/제안] 임의 초기 배열과 닫힌 표면은 반사 Green 함수 혹은 보존형 유한체적을 사용한다.

$$G(z;\Theta)=\frac{\exp[-z^2/(4\Theta)]}{\sqrt{4\pi\Theta}},\qquad
C(x,t)=\int_0^\infty [G(x-y;\Theta)+G(x+y;\Theta)]C(y,0)dy.$$

$$C_j^{n+1}=C_j^n+\frac{\Delta t_n}{\Delta x_j}(J_{j-1/2}^n-J_{j+1/2}^n).$$

G [cm⁻¹], y [cm], C_j는 셀 평균 농도, Δx_j [cm], Δt_n [s]. 균일격자의 선형 명시법에서는 D Δt/Δx²≤1/2를 기준으로 삼고(이 경우의 안정성 기준), 비균일·변계수일 때는 해당 행렬에 대한 조건을 따로 확인한다. 암시법 역시 정확도 수렴시험이 필요하다. 외부 제조 이벤트가 한 번 진행되어도 실제 물리 시간으로 열 예산을 적분하며, ramp와 공급 변화에서 내부 스텝을 나눈다. 로그에 기기 설정 온도만 있을 경우 실제 T(t) 확보로 판정하지 않는다. 참조: https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html ; https://www.diva-portal.org/smash/get/diva2%3A9552/fulltext01.pdf .

검증용 보존 잔차:

$$R_Q=Q_f-Q_0-\int_0^{t_f}(J_{\mathrm{left}}-J_{\mathrm{right}})dt.$$

R_Q [atoms/cm²], 양쪽 flux는 +x 방향이다. Q_0=0인 constant-source 사례는 Q_0로 나눈 상대 오차를 쓰지 않는다. 별도로 해석해 공급량 Q_exact>0을 분모로 사용할 수 있다. 반응·격자 내 클러스터 등 추가 상태가 있으면 전체 종의 질량수지 정의를 변경해야 한다.

## 3. (c) 독립 계수 및 재현용 수치표

### 3.1 Christensen 학위논문 — 계수의 출처를 실험 조건에 결박

Jens S. Christensen (2004), *Dopant diffusion in Si and SiGe*, KTH 박사학위논문. 공개 전문: https://www.diva-portal.org/smash/get/diva2%3A9552/fulltext01.pdf . 기존 일반 보고서가 인용한 2003 논문의 계수와 관련된 연구이므로 새로운 독립 표본으로 이중 계산하지 않는다. 이번 추가 가치: 장비 조건, 비교 그림, 온도 ramp 논의와 실험 절차를 같은 공개 문서에서 찾아갈 수 있다.

| 종 | 보고된 Arrhenius 계수 D_0 [cm²/s] | E_a [eV] | 위치/조건 |
|---|---:|---:|---|
| P | (8±5)×10⁻⁴ | 2.74±0.07 | Ch. 4 p.35 식 4.1, Fig.4.1 p.36; 평형 조건에 대한 저자의 측정·문헌 비교 |
| B | 0.06±0.02 | 3.12±0.04 | Ch. 4 p.41 식 4.4, Fig.4.7 p.42; B 그림의 Fermi-level 보정 심벌을 원관측과 구분 |

수치와 그림 위치: 위 학위논문 URL. 저자가 제시한 ±를 임의로 독립 1σ 정규분포로 치환하지 않는다. 계수 공분산, 이 표의 신뢰수준, 원시 시편별 D 수치 배열 및 각 측정의 온도 불확도: not found. 따라서 D_0와 E_a의 극단값을 독립적으로 조합해 보증 범위를 만들지 않는다. 실제 해당 적합에 포함된 온도별 시편 목록과 정확한 적용 구간 끝점은 이번 조사에서 not found.

[실측/관행] Ch.3.3에는 Cameca ims 4f, 3–15 keV 1차 이온 및 통상 200×200 µm² raster 등의 분석 조건이 제시된다. Ch.4에서는 점결함의 느린 평형 접근, 주입 후 손상 및 전처리의 중요성을 논의한다. Appendix A.1.1은 온도 ramp 논의 위치다. Fig.4.2의 고농도 P 표면 공급 예는 별도 출처에서 가져온 사례이므로 이 학위논문의 독립 계측 건수로 세지 않는다. 그림 PDF 페이지 이미지 접근 실패로 여기서는 검색 가능한 본문·그림 번호 확인 수준이다. 원시 파일, 데이터 라이선스, 정확한 다운로드 바이트수: not found. PDF의 무료 열람과 그림 원본 재배포 권리는 별도다.

### 3.2 대학 교육용 표 — 온도 단위·보간·계수 버전 테스트

University of Illinois Urbana-Champaign, ECE fabweb, GT10 Diffusion: https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx . 저자/발행일, 독립 계측 장비, 원시 표본 및 오차, 데이터 재배포 라이선스: not found. 무료 웹 표이며 B/P에 대해 다음 10개 행의 D를 제공한다. 다운로드는 해당 HTML을 보관하고 표의 행/열을 그대로 CSV로 추출하는 방식이다. 이 표는 교육용 참조값이지 모든 주입 및 열처리에 보증되는 물리 계수가 아니다.

| T [°C] | B/P 참조 D [cm²/s] |
|---:|---:|
| 900 | 1.5×10⁻¹⁵ |
| 950 | 6.6×10⁻¹⁵ |
| 1000 | 2.6×10⁻¹⁴ |
| 1050 | 9.3×10⁻¹⁴ |
| 1100 | 3.0×10⁻¹³ |
| 1150 | 9.1×10⁻¹³ |
| 1200 | 2.5×10⁻¹² |
| 1250 | 6.5×10⁻¹² |
| 1300 | 1.6×10⁻¹¹ |
| 1350 | 3.7×10⁻¹¹ |

동일 페이지의 Arrhenius 표는 B/P D_0=10.5 cm²/s, E_a/k_B=4.28×10⁴ K, As D_0=0.058 cm²/s, E_a/k_B=3.83×10⁴ K, Sb D_0=3.94 cm²/s, E_a/k_B=4.49×10⁴ K를 제공한다. 일부 종의 계수에는 강한 도핑 의존성에 대한 주석이 있으므로 그대로 희박 평형 상수로 채택하지 않는다. 표에 있는 고체 용해도는 실제 표면 공급농도를 직접 계측한 값이 아니다. 위 URL이 표 전체의 출처다.

[논쟁/한계] 학위논문과 교육용 표는 추정 계수값이 다르다. 수학적으로 상관된 D_0와 E_a의 조합은 특정 온도에서 비슷한 D를 만들 수도 있으므로 D_0만 비교해서 물리 차이를 판정하지 않는다. 출처별 계수 세트를 섞거나 평균하지 않고 온도별 D(T), 조건, 실험 독립성을 관리한다. 신규 근거와 기존 독립 계수 후보의 비교는 https://www.diva-portal.org/smash/get/diva2%3A9552/fulltext01.pdf ; https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S110/webgpt.md .

### 3.3 적용범위 밖을 분류할 공개 사례

| 사례 | 출판/조건 및 관측 | 재사용 판단 |
|---|---|---|
| Predeposition → drive-in의 계수 이전 문제 | *Applicability of phosphorus and boron diffusion parameters extracted from predeposition to drive-in diffusion for bulk silicon and silicon-on-insulator* (2003), JJAP 42, 1503–1510. 공개 초록에서 870 및 970°C의 bulk/SOI, inert/oxidizing drive-in 비교, predeposition 보정의 계산이 실험보다 얕은 결과를 보고. https://doi.org/10.1143/jjap.42.1503 ; https://pure.nitech.ac.jp/en/publications/applicability-of-phosphorus-and-boron-diffusion-parameters-extrac/ | 같은 종·온도라도 공급 경계와 산화·SOI 구조에 따라 계수 이전이 실패할 수 있다는 challenge. 이번 열람은 초록 수준이며 저자 목록·원시 표·크기·라이선스·점별 불확도는 not found. |
| POCl₃ 인 확산 | Jäger, Mertens, Baumann, Dullweber (2021), IEEE Journal of Photovoltaics, *A Detailed Chemical Model for the Diffusion of Phosphorus Into the Silicon Wafer During POCl3 Diffusion*, https://doi.org/10.1109/JPHOTOV.2020.3038331 ; https://isfh.de/publikationen/a-detailed-chemical-model-for-the-diffusion-of-phosphorus-into-the-silicon-wafer-during-pocl3-diffusion . 저자 조건에서 O₂ drive-in 0–120 min, R_sheet=485±30 Ω/□ 및 SiO₂ 두께 2–10 nm 등의 관측. | 표면 공급과 막 반응의 별도 상태를 요구하는 사례. 면저항은 깊이 프로파일이나 C_s의 대체값이 아님. 원시 파일·파일 크기·라이선스·직접 계측된 시간별 C_s/J_s: not found. |
| 고농도 co-anneal | Schaller 등(2025), Solar Energy Materials and Solar Cells 293, 113808, https://doi.org/10.1016/j.solmat.2025.113808 . O₂ drive-in에 따른 active B 분포와 표면 농도 변화, poly-Si blistering 및 균일도 문제를 논의. | 산화, poly-Si, 활성농도, 계면 효과의 범위 외 검증 후보. 희박 bulk Fick으로 모든 활성 분포를 재현한다고 보증하지 않음. 자료 접근은 4절. |
| P/F 분자 주입 | Holmes 등(2024), Advanced Quantum Technologies 7, 2300316, https://doi.org/10.1002/qute.202300316 . PF₂⁺ 주입 후 단시간 RTA의 P/F 프로파일. | 분자 주입 및 결함·F 동반 주입으로 인한 범위 외 사례. 평형 P 계수의 단순 적용 결과가 실패하더라도 같은 데이터에 D를 다시 맞추고 합격으로 처리하지 않음. |

[제안] 운영창은 온도만으로 표현하지 않는다. 재료·단결정 여부, 희박/고농도, 평형/비평형, 막/계면, 표면 경계, 결함 이력, 열 이력 측정 수준을 함께 조건으로 둔다. 각 조합에 대한 검증된 절대 농도 한계 및 온도·시간 보증 범위: not found. UIUC 표의 900–1350°C는 표의 행 범위일 뿐 보증 운영창이 아니며, 위 특정 연구의 관측값을 모든 레시피에 외삽하지 않는다.

## 4. (d) 신규 공개 프로파일 및 원자료 저장소

### 4.1 D1 — EPFL 공동 열처리 연구의 원자료 등록: 최우선 확보 후보

Franz-Josef Haug (2025), Zenodo 연구 데이터 등록. https://zenodo.org/records/15279416 ; 영구 식별자 https://doi.org/10.5281/zenodo.15279416 . 연결 연구: Schaller, Genç, Hurni 등 (2025), *Solar Energy Materials and Solar Cells* 293, 113808. https://doi.org/10.1016/j.solmat.2025.113808 ; 출판사 https://www.sciencedirect.com/science/article/pii/S092702482500409X ; EPFL 기관 저장소 https://infoscience.epfl.ch/entities/publication/a5cf614b-9291-4cb2-86cf-cba811d8cb31 .

| 확인 항목 | 상태 |
|---|---|
| 공개 위치 | Zenodo record 15279416, 공개 색인에서 open_access_data.zip 확인 |
| 크기와 체크섬 | 9.6 MB, MD5 5b6cb1234cbbedd433509f866bd0012d (등록 메타데이터의 표시값; 직접 다운로드 검증하지 않음) |
| 라이선스 | EPFL에 올라온 논문 사본(표시 크기 약 1.35 MB)의 CC BY 표기는 확인. Zenodo ZIP의 데이터 자체 라이선스는 not found. 논문 권리를 데이터 파일에 전이 금지. |
| 어떤 측정인가 | 연결 논문이 underlying raw data의 저장소 등록을 명시하며, co-anneal 및 O₂ drive-in에 따른 active boron 분포를 연구 |
| 원시 테이블/그림 위치 | ZIP 이름과 DOI 확보. ZIP 내부 경로·파일 헤더·열 정의·정확한 그림 번호 매핑은 not found |
| 시편 수/측정점 수 | not found |
| 실제 전후 대응 | 같은 공정 분기의 전후 대응 시편 ID와 쌍의 존재 여부는 ZIP 미열람으로 not found |
| 실제 T(t)/supply/오차 | not found |
| 접근 결함 | record 직접 열람 제한(429), API 및 ZIP 다운로드 접근 실패. 검색 색인과 논문 데이터 가용성 문구를 넘는 내용은 확인하지 못함. |
| 검증 가능한 것 | 다운로드 후 활성 B 프로파일 및 공정 변화가 명확히 매핑되는 경우, 활성화·산화 경계의 별도 모델 및 공정 분기별 검증 |
| 검증 불가능한 것 | 현 단계에서는 초기 총 농도→최종 총 농도의 희박 평형 D 검증 또는 전기적 p-n 접합 합격 판정. 활성농도만으로 화학 농도 대체 불가. |

모든 항목의 근거: 위 Zenodo record, DOI 및 논문/기관 저장소 링크. 문헌에 보고된 poly-Si blistering·균일도 문제도 해당 실험에 한정된다. archive를 얻는 즉시 체크섬 일치, ZIP manifest, license 파일, 농도 단위, 실제 온도/분위기, 파일-논문 그림 매핑을 확인해야 한다. 공개 저장소에 파일이 올라왔다는 사실과 평가 가능한 완전한 입력-출력 페어라는 사실은 다른 명제다.

### 4.2 D2 — 관련 Genç 연구 데이터

Genç 등 (2025), Solar Energy Materials and Solar Cells 292, 113713. https://doi.org/10.1016/j.solmat.2025.113713 ; https://www.sciencedirect.com/science/article/pii/S0927024825003149 ; 논문이 지시하는 데이터 DOI https://doi.org/10.5281/zenodo.14967307 .

[실측 보고] 저자의 연구 결과에 표면 농도 3×10¹⁹–1×10²⁰ cm⁻³와 깊이 100–600 nm의 범위가 등장한다. 이는 해당 연구의 범위이며 본 프로젝트의 희박 모델 운영창도 아니고 전기적 접합 정의가 확인된 값도 아니다. DOI 연결 데이터의 직접 접근에 실패하여 파일 이름·크기·라이선스·원시 배열·전후 대응·온도 로그·깊이 정의와 점별 불확도는 not found. 연결 연구실 및 소재 계통이 D1과 겹칠 가능성이 있으므로 독립 표본 수를 합산하지 않는다. 높은 농도에서 활성화·계면 조건을 확인해야 하며 단순 희박 B 계수의 직접 보정 자료로 추천하지 않는다.

### 4.3 D3 — Holmes 등의 P/F 주입 전후 SIMS: 독립 challenge 후보

Holmes 등 (2024), Advanced Quantum Technologies 7, 2300316. DOI https://doi.org/10.1002/qute.202300316 ; 논문 공개 위치 https://advanced.onlinelibrary.wiley.com/doi/abs/10.1002/qute.202300316?af=R ; https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/qute.202300316 ; preprint https://arxiv.org/abs/2308.04117 . Table 1, §2, Fig.3(a,b)에서 확인할 수 있는 시험 시편을 구분한다.

| 항목 | 초기 A | 열처리 B | 별도 소자 C (혼동 금지) |
|---|---|---|---|
| 주입 | PF₂⁺, 20 keV, 3×10¹⁴ molecules/cm² | A와 같은 명목 주입 | 19.5 keV, 2×10¹¹ cm⁻² |
| 열처리 | 없음 | Ar, 1050°C, 5 s | N₂, 1000°C, 5 s |
| 주요 비교 | 초기 P/F SIMS | 열처리 후 P/F SIMS | 별도 장치의 ESR 등, 동일 SIMS 페어 아님 |

위 표의 수치·시편 정의 출처: https://doi.org/10.1002/qute.202300316 ; https://arxiv.org/abs/2308.04117 . 색인에 나타난 Table 1 및 본문 내용을 확인했으나 출판사 전문 페이지의 접근 제한 및 PDF 이미지 열람 실패로 개별 데이터 점을 직접 추출하지 못했다.

- 자연 Si, 본질적(intrinsic) 기판과 native oxide를 사용하는 사례다. SIMS 분석의 Pt cap 50 nm, ToF-SIMS의 30 keV Bi⁺ 분석 이온과 500 eV Cs⁺ sputter, 음이온 모드가 기술된다. Pt cap을 열처리 중 유지했다고 추정하지 않는다. 해당 정보 및 연구 방법의 출처: 위 DOI/preprint.
- 저자 관측: P는 주입 부근에 비교적 남고 F는 이동한다. 두 종의 농도 분포 비교는 가능하지만 전기적 p-n 접합 관측은 아니다. 출처: 위 DOI.
- raw table/figure: Fig.3(a,b)의 A/B P/F 깊이 프로파일; 원시 CSV 및 데이터 파일 not found. 데이터 가용성은 합리적 요청에 의한 제공으로 안내되는 자료이며 공개 파일 접근과 다르다. 공개 논문/프리프린트, 개별 데이터 재사용 라이선스, 논문 파일의 정확한 바이트수와 그림 점 수는 not found.
- nominal fluence를 종별 초기 실제 retained dose로 대체하지 않는다. 분자 주입의 초기 P/F 각 분포와 loss, cap 적용 시점, 온도 전체 파형, 농도·깊이 표준불확도, 시편 간 편차는 not found.

[제안] 이 사례는 평형 희박 P 모델에 대한 **범위 외 challenge**로 등록한다. 분자 주입, 고선량, 결함, F 동반 확산을 포함하므로 동일 실험에서 D를 재적합한 결과를 평형 독립검증으로 세지 않는다. 해당 논문에서 열처리 nominal 5 s만 확인되므로 ramp까지 포함한 실제 hold-out 검증은 보류한다.

### 4.4 D4 — 막/활성화 관련 공개 그림 (보조 탐색 후보)

| 출처 | 위치·내용 | 재사용의 한계 |
|---|---|---|
| Crystals 13(12), 1665 (2023), https://doi.org/10.3390/cryst13121665 ; https://www.mdpi.com/2073-4352/13/12/1665 | Fig.4의 plasma doping, cleaning, annealing 뒤 B 분포; Fig.5 O 및 Fig.6 Si. | 산화막·손상층·poly-Si 및 계면 침투가 포함되어 bulk 단일 영역 실험과 다르다. 공개 그림 후보. 출판사 직접 접근 제한, 저자 명단·원시 파일·라이선스·크기·온도 이력·점별 오차는 이번 확인 범위에서 not found. |
| *Three-Step Process for Efficient Solar Cells with Boron-Doped Passivated Contacts*, Energies 17(6), 1319 (2024), https://www.mdpi.com/1996-1073/17/6/1319 | Fig.3b ECV, Fig.4a ToF-SIMS, laser activation과 900°C anneal 뒤 B 관련 분포. | SIMS 신호를 절대 농도로 환산하려면 독립 교정 필요; ECV와 총 B의 차이 자체가 관측 대상. 접근 제한으로 저자 명단·전체 열 이력·원시 표·파일 크기·데이터 라이선스·점별 오차 not found. |

위 두 후보의 확인 수준은 검색 색인 및 그림 설명이다. 직접 열어 읽은 원시 배열로 판정하지 않는다. 표의 신규 사례와 기존 보고서의 DS1–5는 모두 별개 원본을 유지하고, 실제 데이터셋에 변환할 때 원본 그림의 좌표·심벌(실측/계산)·캡션을 대조한다.

### 4.5 기존 DS1–5와의 중복·독립성

기존 S110 보고서의 Naganawa Fig.1, Ural Fig.1, Haddara Fig.1, Lee Fig.1–2 및 Stolk Fig.1은 유용하지만 이번 보고서의 신규 발견 건수로 세지 않는다. 기존 후보 및 구체적인 조건·불확도는 다음 원문에 이미 정리돼 있다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S110/webgpt.md . D1–4를 추가해도 전체 raw input/target, sample pairing, 실제 ramp, 점별 불확도까지 완전한 E4 데이터가 확보된 것은 아니다. 정량 전기적 접합 깊이용으로 검증 완료된 공개 전후 활성농도 배열: not found.

### 4.6 그림을 데이터로 승격시키는 절차

[제안] (i) PDF 그림 및 DOI·버전을 보존하고, 그림 번호/페이지/축 단위와 선형·로그 좌표를 기록한다. (ii) 실측 심벌과 적합선·계산선이 분리된 경우 실측만 추출한다. (iii) 두 평가자가 독립 디지타이징하여 재현성을 추정한다. (iv) 표면 원점 이동, 단위 변환, 검출한계, 잘린 꼬리를 명시한다. (v) 공개 재배포 권리가 확인되지 않으면 원본·추출 숫자를 저장소에 배포하지 않고 위치와 변환 스크립트만 남긴다.

디지타이징 오차는 장비 오차와 다르다. 예를 들어 y축 log10 C의 추출 불확도 u_log [decade]를 이용하면 작은 오차에서 u_lnC=ln(10)u_log이며, 교차점 농도 기울기가 충분한 경우 u_x≈u_lnC/|d ln C/dx|. x를 nm로 쓰면 u_x [nm]다. 이는 1차 전파의 유도이며, 축 교정과 시편 편차를 포함한 전체 불확도는 아니다. 불확도 전파 기준: https://doi.org/10.59161/JCGM100-2008E . 실제 위 그림의 픽셀 추출 및 불확도 측정은 이번 조사에서 수행하지 않았으므로 not found.

## 5. 계측 기준물질 및 교정 benchmark

### 5.1 NIST SRM 2133, 2134 — 신규로 확인한 P/As 인증서

NIST, 2010년 인증서, https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf . 각각 4페이지 공개 인증서, 1×1 cm Si 이온주입 기준물질, 명목 implant energy 100 keV. 명목 에너지를 인증값으로 오해하지 않는다. 인증서 1페이지의 선량과 불확도를 확인하고 As 그림 페이지를 이미지로 확인했다. P 그림 페이지 이미지 열람은 실패하여 그림 위치는 본문 기준이다.

| 자산 | 인증 면적당 선량 | 확장불확도 | 재사용 가능 |
|---|---:|---:|---|
| SRM 2133 P | (9.58±0.16)×10¹⁴ atoms/cm², RNAA | k=2, 상대 약 1.67% (계산) | SIMS P 감도·면적 적분 비교 |
| SRM 2134 As | (7.330±0.028)×10¹⁴ atoms/cm², INAA | k=2.04, 상대 약 0.382% (계산) | SIMS As 감도·면적 적분 비교 |

두 인증서의 상대값은 확장불확도를 인증 중심값으로 나눈 계산이다. k는 커버리지 계수이며 인증서의 조건 아래 대략 95% 수준을 의미한다. 이 값은 점별 농도나 x_j의 1σ 오차가 아니다.

인증서 Fig.1, p.3에 있는 SIMS profile은 **비인증 참고 프로파일**이다. Cs⁺ 3 keV, 법선 기준 60°의 sputter 조건과 P/As 관련 검출 이온을 구별한다. P의 면저항 81개 위치 RSD 0.43%, As의 49개 위치 RSD 0.17%는 인증서 내 균일도 정보이며 깊이별 농도 오차의 대체값이 아니다. As 인증서의 표면 부근 10 nm 내 소량의 선량(약 2% 미만)을 포함하는 설명을 참고하여 임의 표면 제거 규칙을 적용하지 않는다. 모든 조건 출처: 각 SRM 인증서 URL.

획득: 공개 PDF를 내려받고 실제 표준 시편은 NIST SRM 카탈로그에서 해당 번호의 유통/재고/인증서 버전을 별도로 확인한다. 공식 품목표: https://tsapps.nist.gov/srmext/tables/207.3.pdf . 조사 당시 실제 구매 가능 여부·가격은 not found. 공개 인증서의 크기는 4페이지씩 확인했으나 바이트수·데이터 재배포 라이선스 및 원시 프로파일 배열은 not found. 기준물질의 인증은 면적당 총량에 관한 것이고 해당 인증서에는 열처리 전후 쌍, 실제 T(t), 활성농도, 접합 깊이 인증값이 없다. 기존 보고서의 SRM 2137 B와 함께 농도 교정 증거로 관리하되 열 확산 검증 수에는 넣지 않는다.

### 5.2 Round-robin과 신규 SIMS 교정 비교

| 자산 | 확인된 내용·취득 | 검증 용도와 제약 |
|---|---|---|
| Chi 등 (2002), JVST A 20(3), NIST 공개 논문 정보 | 최적화된 SIMS 조건에서 As/P 주입 선량의 5% 차이를 구별하는 연구. https://www.nist.gov/publications/high-precision-measurements-arsenic-and-phosphorous-implantation-dose-silicon-secondary | 선량 판별 성능의 참고 사례이며 깊이 5% 오차 보증 아님. 원시 반복 배열·데이터 라이선스·파일 크기 not found. |
| Simons 등 (2005), Surface and Interface Analysis | As SIMS dose 정량의 매트릭스 참조, 카운트 손실 보정 및 비교 시험. https://www.nist.gov/publications/quantitative-measurement-arsenic-implant-dose-sims | 교정 절차·실험실 간 차이를 조사할 근거. raw round-robin 참가별 프로파일·오차 공분산·라이선스·크기 not found. |
| Morris, Bai, Merkulov, Meersschaut (2026), JVST A | NIST ¹⁰B 및 IMEC ¹¹B 기준을 두 SIMS 플랫폼에서 비교, 350 eV O₂⁺ 및 Cs⁺ 관련 조건; 기관 저장소 공개 사본 약 1.17 MB. https://imec-publications.be/entities/publication/df28afdd-9874-4f38-8ba6-ff694e4e8cac ; https://doi.org/10.1116/6.0005611 | 얕은 프로파일의 교정 개선 검토용 신규 문헌. 정확한 불확도 수치·기준 시편 취득 조건·원시 배열·데이터 라이선스 not found. 열처리 전후 검증이 아님. |

## 6. 공개 코드·벤치마크·재현 패키지

### 6.1 C1 — NIST FiPy: 가장 적합한 독립 수치 참조

J. E. Guyer, D. Wheeler, J. A. Warren (2009), *FiPy: Partial Differential Equations with Python*, Computing in Science & Engineering 11(3), 6–15. https://doi.org/10.1109/MCSE.2009.52 ; https://www.nist.gov/programs-projects/fipy ; 1D 예제 https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html ; 라이선스 https://pages.nist.gov/fipy/en/latest/LICENSE.html .

- 취득: 공식 문서에 따라 Python 환경에서 pip install fipy, 문서의 mesh1D 예제를 그대로 버전 고정하여 실행한다. 정확한 릴리스 및 다운로드 크기는 이번 조사에서 not found.
- 라이선스: NIST 저작물의 미국 내 public domain 지위와 외국 이용에 대한 허용 문구, 고지 보존 및 면책을 포함한 공식 LICENSE를 확인한다. 사용한 배포판과 의존 패키지의 별도 조건도 확인한다.
- 인스턴스: 공식 예제의 균일 1D 50 cells, Δx=1, D=1, 경계 1/0, 명시적 Δt=0.9 Δx²/(2D), 100 steps 및 erfc 해와의 비교. 예제의 allclose 절대 허용값 7×10⁻⁴, 더 큰 step의 암시법 및 Crank–Nicolson 예에서 2×10⁻² 및 3×10⁻³을 사용한다. 이들은 문서의 정규화 변수 테스트 허용값이지 실제 nm 접합 깊이 오차나 표준 공정 허용차가 아니다. 위 예제 URL 출처.
- 검증 가능: 일정 공급, 공간격자·시간 적분, flux 및 경계 처리, 농도 보존, 별도 확산 라이브러리와의 차이. 자신의 compact model과 독립된 일반 PDE 코드라는 점이 장점이다.
- 검증 불가/결함: 정규화 예제는 Si 계수, 활성화, 열 이력 계측, 손상·segregation을 검증하지 않는다. 기본 no-flux 경계를 Dirichlet로 착각하면 결과가 달라지며, 유한 영역 예제를 반무한 해와 비교할 때 후면 영향 확인이 필요하다. 프로그램 실행 성공/실패 및 실행시간: not found (실행하지 않음). 물리적 시험은 별도 E3/E4에서 수행한다.

### 6.2 C2 — 도펀트 열 예산의 교육용 공개 구현

https://github.com/Atabrahim/dopant-diffusion-thermal-budget . 공개 README의 설명 기준이며 파일별 직접 접근은 제한되었다. 저자 학술 논문/venue, 연도, 검토된 commit SHA, 저장소 전체 바이트 수는 not found. MIT 라이선스로 표시되며, AI-assisted 교육용 Python 3.11 및 NumPy/SciPy 기반 코드다. 개별 데이터와 의존성 조건은 실제 clone 후 확인해야 한다.

획득 및 저자 안내 실행 절차: git clone 후 pip install -e '.[dev,plots]', python examples/reproduce.py, python -m pytest -q. examples/boron_ramp_hold.json, docs/VALIDATION.md, reports/ 경로가 README에 나타난다. 90 s 선형 ramp와 20 min 유지부의 1000°C/950°C 합성 비교, 2 µm/800 cells, threshold 10¹⁷ cm⁻³ 사례가 소개된다. 저자 출력 thermal budget 약 1.845357×10⁻¹⁵ m² 및 5.083152×10⁻¹⁶ m², crossing 57.19/341.72 및 84.21/315.79 nm가 제시된다. 1 m²=10⁴ cm² 변환이 필수다. 모든 수치의 출처는 위 저장소 README이고 이번 조사의 독립 실행 결과가 아니다.

README의 반사 Gaussian, erfc 관련 상대 L2 오차 보고값은 각각 약 1.3647×10⁻⁴ 및 1.8656×10⁻⁴이다. 해당 코드 내 분모 구현, 점 개수, 독립 재실행 결과는 not found. 저자 설명에 해석 benchmark의 영역을 2 µm에서 4 µm로 조정한 이력이 있으며 합성 레시피의 2 µm 설정과 혼동하면 안 된다. 표준 예제의 D_0=0.76 cm²/s, E_a=3.46 eV 등의 입력은 실험으로 독립 검증된 계수로 취급하지 않는다.

[제안] 우리 테스트 후보는 FiPy 및 자체 독립 해석해를 먼저 사용하고 C2는 경계·단위·ramp·교차 탐지에 대한 재현용 예제를 추가하는 데 한정한다. 소프트웨어 코드가 AI-assisted라는 사실만으로 오류를 단정하지도, 정확도를 보증하지도 않는다. 수치 시험을 함께 검토할 뿐 실측 정확도 근거로 채택하지 않는다.

### 6.3 C3 — Stanford SUPREM-IV 계열: 소스 공개와 오픈소스의 구별

https://github.com/cogenda/Suprem4 . README에 Stanford 1994 저작권과 연구·사용·복제·변경·배포 허용 조건이 기술되지만 상업적 resale/lease/license 및 기타 상업 거래 제한이 있다. 따라서 일반적인 OSI 의미의 무제한 오픈소스로 표시하지 말고 source-available로 관리한다. 저자 지원과 무보증 조건도 명시된다.

- 획득: 소스 clone, README/라이선스 확인, Makefile 및 system header를 해당 환경에서 검토. C/Fortran 혼합의 역사적 코드와 examples/doc/src/Bugs 등 디렉터리가 있다. 검증된 빌드 환경, 예제 개수, 파일 크기, 현재 프로젝트에서 동작 확인: not found.
- 용도: 물리 고도화 후보를 조사하거나 외부 연구 참조로 사용할 수 있으나 실제 측정과 대조되지 않은 시뮬레이션 결과는 ground truth가 아니다.
- 결함/위험: 오래된 코드 및 상업적 이용 제한, 보증·지원 부재. 게임 겸 공정 도구의 배포에 통합하기 전 명시적인 라이선스 검토가 필요하다. 원래 검증 실험 원시 데이터와 오차 패키지: not found.

출처: 위 저장소 README/라이선스. 이번 조사는 상업 이용 법적 판단이나 실제 컴파일 테스트가 아니다.

### 6.4 C4 — ProcessTwin: 합성 데이터 surrogate의 착시를 점검

https://github.com/HarshSaand/processtwin-semiconductor-ai . README의 설명 기준으로 코드 MIT, 데이터 파일 별도 라이선스 not found, 저자 학술 발표/venue와 버전 SHA, 바이트 크기 not found.

| 확인 사항 | 값 |
|---|---|
| 데이터 경로 | data/simulated.npz |
| 총 규모 | 합성 레시피 6000개, 깊이 격자 121 points |
| split | train 4105, validation 458, test 477, OOD 960 (합계 6000) |
| OOD | 25°C bin에 의한 분리 및 1055–1150°C 고온 범위 |
| 저자 보고 모델 성능 | junction-depth R² 약 0.9985 |
| 원시 실험 | not found |

모두 위 저장소의 공개 설명에 근거한 저자 보고값이며, 코드를 실행하거나 데이터 배열을 검증한 것이 아니다. R²의 일반 정의는 1−Σ(y_i−ŷ_i)²/Σ(y_i−ȳ)², y와 ŷ는 해당 평가 샘플의 정답 및 예측 접합 깊이, ȳ는 평가 샘플 정답 평균이다. 분모가 0이면 미정의. 실제 구현이 어떤 split/가중치에 대한 R²인지 코드로 독립 검증하지 못했다. 합성 학습/시험 데이터의 정답을 만든 물리 모델의 편향과 별개이므로 R²가 높아도 실제 웨이퍼의 접합 깊이 오차가 작다는 증거가 아니다.

[제안] surrogate 학습, 프로파일 스키마, 온도 구간 hold-out 방법을 참고할 수 있다. 특히 손상, TED, clustering, segregation이 빠진 합성 생성기는 해당 현상을 검증할 수 없다. 저장소 설명에 joblib/pickle 관련 경고가 있는 만큼 신뢰하지 않는 직렬화 모델을 로드하지 말고 필요한 배열만 안전하게 확인한다. 다운로드 후 라이선스와 데이터 provenance를 따로 확인해야 한다.

### 6.5 C5 — PDEBench: 수치 PDE 재현성 (실리콘 공정 아님)

M. Takamoto 등 (2022), *PDEBench: An Extensive Benchmark for Scientific Machine Learning*, NeurIPS Datasets and Benchmarks. 데이터: https://doi.org/10.18419/DARUS-2986 ; 코드: https://github.com/pdebench/PDEBench ; 라이선스: https://github.com/pdebench/PDEBench/blob/main/LICENSE.txt .

- 데이터 v8의 CC BY 4.0, 코드 MIT(별도 주석 및 의존성 확인). HDF5 형식, 예시 텐서 구조 [b,t,x1,...,xd,v]. record의 다운로드는 필요한 개별 파일을 선택하도록 하고 ZIP 제약 약 1.9 GB를 안내한다. 관심 1D diffusion 계열의 정확한 샘플/바이트 수는 not found.
- 일반 reaction-diffusion, diffusion-sorption 계열의 수치 데이터는 확산 학습 코드, 데이터 loader 및 상대 오차 계산의 참고용이다. 단위와 경계·계수가 실제 Si 도펀트와 다르므로 wafer validation data로 분류하지 않는다.
- 수정 이력에 advection 및 Burgers 데이터 문제에 관한 기록이 있어 버전/파일 해시 고정이 필요하다. 이 문제가 1D 도펀트 모델의 특정 오류라는 뜻은 아니다. 데이터 카탈로그: https://b2find.eudat.eu/dataset/6a45c732-d26f-55c3-aa1e-2925ced5768a .
- 본 공개 데이터는 과학적 ML benchmark이지 본 질문의 측정 기반 접합 깊이 대회가 아니다. 같은 수치 solver에서 생성한 학습/검증은 모델 형태의 현실 적합성 검증이 아니다. 실제 실행 및 재현 오차 not found.

### 6.6 C6 — 반도체 역문제 공개 패키지: 크기는 크지만 다른 관측

Piani, Farrell, Lei, Rotundo, Heltai (2024), https://doi.org/10.1080/27690911.2024.2323626 ; 기관 저장소 https://arpi.unipi.it/handle/11568/1229007 ; 2022 Zenodo 데이터 https://zenodo.org/records/7294848 .

공개 메타데이터의 전체 약 6.3 GB: clean 576.3 MB, validation 252.1 MB, noisy 5.2 GB, code 762.4 kB, test 252.1 MB, models 2.6 MB 등. 표시 크기는 반올림이며 파일 단위 원본과 정확한 바이트/해시는 다운로드 시 확인. 해당 메타데이터에서 데이터 자체 라이선스 및 코드별 라이선스는 이번 조사에서 not found. 논문과 연결된 데이터 다운로드가 제공된다.

이는 레이저 유도 전압 등으로부터 도핑을 추정하는 수치 역문제의 합성 재현 패키지이지 열처리 전후 SIMS 측정 쌍이 아니다. noisy/clean/test 구분과 별도 평가 패키지의 구성 사례는 참고하되 물리적 열 확산 계수나 실험 깊이 오차를 검증하지 않는다. 다운로드·실행·수치 재현 결과 not found.

### 6.7 C7 — PACE-SIMS: 계측 QA와 평가 봉인 구조의 교차 도메인 참고

2026년 preprint/연구 패키지: https://arxiv.org/abs/2608.12277 ; https://zenodo.org/records/22166463 . 이번 조사에서 저자 목록 및 확정 학술 venue는 not found. 따라서 심사 완료된 확립 결과로 인용하지 않는다.

공개 기록의 CC BY 4.0, 전체 약 173.7 MB, 재현 패키지 약 4.7 MB, 35 calibrated profiles(무효 처리 사례 포함), 24 scan-indexed profiles, QC 기록, AFM/XRR 참조, sealed_truth 및 Envelopes C/M 구조가 검색 가능한 기록에 나타난다. 원래 vendor 4D 자료가 아니라 축약 자료이며 전체 원시 자료는 요청 경로를 구별해야 한다. 위 Zenodo와 preprint가 근거다. 실제 archive manifest와 재현 실행은 이번 조사에서 확인하지 않았다.

WOx 등의 다른 소재 계측 연구이므로 Si B/P/As 열 확산의 물리 검증에 사용할 수 없다. 대신 무효 시편을 삭제하지 않고 보존하는 QC 레코드, 평가 정답 봉인, 독립 두께 교정, 계측 데이터와 scoring code의 패키지화 구조를 참고한다.

### 6.8 C8 — ViennaPS: 공정 솔버의 경계

Reiter, Filipovic (2025), SoftwareX 32, 102453, https://doi.org/10.1016/j.softx.2025.102453 ; https://github.com/ViennaTools/ViennaPS . GPL-3.0, C++/Python, pip install ViennaPS 등의 접근. 식각·증착·산화 등 공정 형상/표면 진화의 모델을 제공한다. 정확한 배포 파일 크기, 이 질문에 해당하는 dopant thermal-cycle 데이터/benchmark, 실제 실행 결과는 not found. 도펀트 확산 상태를 연결하는 별도 모델 및 검증 없이 산화 형상 진화 코드 자체를 접합 깊이 검증기로 채택하지 않는다. GPL 조건은 배포 방식에 대해 별도 검토한다.

### 6.9 공개 대회 탐색 결과

[not found] 실제 Si 웨이퍼의 dopant junction depth after thermal cycle에 대해 초기/최종 원시 프로파일, 전체 실측 T(t), 공급 상태, 독립 계수 및 관측 불확도와 숨긴 정답을 제공하는 공개 경쟁형 benchmark는 이번 검색에서 찾지 못했다. PDEBench, ProcessTwin, 반도체 역문제 및 공개 일반 PDE 예제의 존재는 이 빈칸을 메우지 못한다. 검색 범위의 근거 후보: https://doi.org/10.18419/DARUS-2986 ; https://github.com/HarshSaand/processtwin-semiconductor-ai ; https://zenodo.org/records/7294848 ; https://zenodo.org/records/15279416 . 존재하지 않는다고 단정하지 않는다.

## 7. (e) Held-out 검증 설계

다음은 평가 계약 제안이다. 공개 논문을 조사하는 사람이 이미 관측 내용을 읽은 상태이므로 이 보고서를 진정한 맹검 실행이라고 부르지 않는다. 별도 모델 개발자와 평가자가 이후 역할을 분리한다. 실제 검증 점수는 not found.

### 7.1 H0 — 합성 데이터로 정답을 갖는 열 이력 시험

[제안/유도] UIUC 표의 정확히 두 행을 이산적인 외부 계수 lookup fixture로 사용한다. 이 예제는 Arrhenius 적합이 아니라 데이터 테이블의 단위 및 적분 테스트다. 출처: https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx .

| 입력 | 값 |
|---|---|
| 종 | B/P 교육 표 |
| t=0–1000 s | 900°C, D=1.5×10⁻¹⁵ cm²/s |
| t=1000–1500 s | 1000°C, D=2.6×10⁻¹⁴ cm²/s |
| 전환 | 이상적인 순간 온도 변화(합성 입력), 실제 ramp 모사 아님 |
| 공급 | 초기 0, C_s=10¹⁷ atoms/cm³ 일정; 합성값 |
| 깊이 관측 | C*=C_s erfc(1), 합성 사전 정의 |
| 비교 솔버 | 해석해, FiPy, 프로젝트 compact model(아직 실행 안 함) |

계산:

$$\Theta=1.5\times10^{-15}\cdot1000+2.6\times10^{-14}\cdot500
=1.45\times10^{-11}\ \mathrm{cm^2},$$

$$x_{C^*}=2\sqrt{\Theta}=7.615773\times10^{-6}\ \mathrm{cm}
=76.15773\ \mathrm{nm}.$$

C*≈1.572992×10¹⁶ atoms/cm³. 위 기대값은 합성 해석 정답이다. 유한량 표면 시트의 별도 테스트는 Q=10¹² atoms/cm²를 제안하고 C*=Q exp(−1)/sqrt(πΘ)를 시험 전에 고정하면 같은 76.15773 nm를 얻는다. 초기 Q와 C*는 설계자가 의도적으로 구성한 수치이며 실제 실험값이 아니다.

수치 검증 예시 기준: 격자를 절반으로 두 차례 이상 줄였을 때 깊이 차이가 1 nm 미만이고 해석해에 대한 절대 깊이 오차 1 nm 이하, 공급량/잔류량의 상대 잔차 10⁻³ 이하. 모두 본 보고서의 사전 제안값이며 산업 표준이 아니다. 실제 무한매질 해와 유한 영역을 비교할 때 후면의 영향이 오차 예산보다 작도록 도메인 수렴을 포함한다. 초기 시트 특이점은 보존형 초기 셀 질량으로 정규화한다. 음의 농도, 경계 변경, 틱 분할, 중간 복원에서 동일 결과를 검사한다. 독립 코드 참조: https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html .

### 7.2 H1 — 실제 P/F 전후 관측의 범위 외 challenge

[제안] 신규 D3의 sample A를 입력, sample B를 평가로 분리한다. 출처: https://doi.org/10.1002/qute.202300316 ; https://arxiv.org/abs/2308.04117 . 기존 일반 보고서의 Naganawa/Ural 사례와 중복되지 않는 추가 challenge다.

| 계약 항목 | 명세 |
|---|---|
| 입력 시편 | A: PF₂⁺ 20 keV, 명목 3×10¹⁴ molecules/cm², 열처리 없음, 초기 P 총 농도 배열 Fig.3에서 확보 필요 |
| 열 이력 | B의 명목 Ar 1050°C 5 s, T=1323.15 K 유지부. 실제 ramp-up/down과 웨이퍼 온도 기록 not found |
| 표면 조건 | 의도적인 지속 공급 없음으로 가정하는 닫힌 경계 시험을 별도 실시. 실제 cap 적용 시점 및 P flux/loss는 not found; 가정을 실측이라고 쓰지 않음 |
| 독립 계수 | Christensen (2004) P D_0=8×10⁻⁴ cm²/s, E_a=2.74 eV, https://www.diva-portal.org/smash/get/diva2%3A9552/fulltext01.pdf . 동일 Holmes B로 재적합 금지 |
| 평가 대상 | Fig.3의 B 최종 P 총 농도. F는 별도 상태이며 본 시험의 P 정답에 섞지 않음. |
| 예측 관측 | 화학 임계깊이 x_(10¹⁸ cm⁻³) [nm] (제안), P 프로파일 형상 및 관측 구간 잔류량. 평가 전 독립 담당자가 해당 농도가 유효하고 깊은 하강 교차가 있는지 확인. 아니면 not applicable로 사전 지정. |
| 전기적 접합 | intrinsic 기판과 활성농도 결측 때문에 실제 x_j를 이번 시편의 주지표로 선택하지 않음. |
| 격리 | A 및 T 입력·계수·경계·버전·수치 허용오차만 개발 담당에게 제공. B의 수치 배열/그림을 평가 담당이 보관. 예측 해시 고정 후 공개. |
| 결과 | 아직 미실행. 초기 및 최종 원시 배열·완전한 온도 이력·오차·배경/활성 상태 not found. E4 불충족 및 물리 합격 보류. |

명목 유지부만 계산하려면 Θ_dwell=5·(8×10⁻⁴) exp[−2.74/(k_B·1323.15)] cm²로 고정한다. 이는 실제 열 이력의 Θ가 아니다. sqrt(2Θ_dwell)는 Gaussian의 추가 폭 척도일 뿐 깊이 변화가 아니며 임의 초기 프로파일에 더해서 접합으로 출력하지 않는다.

이 사례는 고선량 분자 주입의 범위 밖 여부가 중요한 시험이다. 예상 결과를 맞추기 위한 계수 조정은 challenge의 의미를 잃는다. fail이어도 해당 적용창 밖임을 보여주는 근거로 보존한다. 이 사례를 이용해 기존 모델의 희박 영역 실측 검증이 통과했다고 선언해서는 안 된다.

### 7.3 H2 — 공개 원자료가 실제로 입수될 때의 검증

[제안] D1 archive를 입수하면 다음을 확인하는 데 성공했을 때에만 held-out으로 승격한다. 출처 https://zenodo.org/records/15279416 ; https://doi.org/10.1016/j.solmat.2025.113808 .

1. manifest와 논문의 그림을 연결하고, 같은 초기 조건을 가진 co-anneal/drive-in 분기와 매칭된 독립 시편을 식별한다.
2. 측정 값이 total B인지 active B인지 확인하고 표면/막 좌표를 분리한다. active B뿐이라면 별도 activation model 없이 총량 확산 모델의 검증으로 사용하지 않는다.
3. 실제 T(t), 분위기와 막의 공급·산화 여부, 독립 계수의 해당 소재·경계 유효성, 측정 불확도를 확보한다.
4. recipe/wafer/lot 단위로 train/calibration과 held-out을 분리한다. 같은 웨이퍼 profile의 랜덤 depth points를 나누는 것은 독립 공정 검증으로 인정하지 않는다.
5. 예측 배열과 코드/계수 버전/허용오차를 봉인한 뒤 평가한다. 산화가 있는 경우 공급·결함이 평형 모델의 가정을 위배하면 범위 외로 분류한다.

현재 case ID, 온도 파형, 정확한 입력 프로파일, 출력값, license와 uncertainty not found. 따라서 H2를 가상의 검증 완료 케이스로 작성하지 않는다. 기존 보고서의 H1/H2(평형 논문 간 교차 평가)와 별개의 신규 자료 확보 경로다.

### 7.4 오차와 사전 판정 계약

[정의] 화학 임계깊이와 전기적 접합 깊이는 각각 동일 정의로 비교한다. 실제 실험에서 예측을 평가할 식:

| 지표 | 정의 | 단위·분모 |
|---|---|---|
| 깊이 서명 오차 | e_x=x_pred−x_obs | nm, 양수 과대/음수 과소 |
| 절대 깊이 오차 | |e_x| | nm |
| 상대 깊이 오차 | 100e_x/x_obs | %, 관측 깊이가 분모, 0 또는 결측이면 미정의 |
| 독립 시편 RMSE | sqrt(Σ e_x,i²/m) | nm; m=사전 적합성 조건을 충족한 독립 시편 수. 깊이 측정점 개수 아님 |
| 프로파일 오차 | sqrt(Σ[log10(C_pred,j/C_obs,j)]²/N) | decade, N=사전 고정 격자 및 검출 조건에서 유효한 비교점 수, 양 농도 모두 양수 |
| 선량 오차 | 100(Q_pred−Q_obs)/Q_obs | %, 동일 깊이구간의 관측 선량 분모, 0이면 미정의 |
| 보존 오차 | R_Q (2절) | atoms/cm². 상대 오차는 nonzero 기준량과 분모를 별도 기록 |

정의는 프로젝트의 평가 제안이며 출처에서 실제 점수를 가져온 것이 아니다. 측정 불확도 전파 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; 일반 비교 검증 원칙의 차용: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 후자는 반도체 공정 전용 인증 규격이라는 뜻이 아니다.

측정·입력·수치 오차가 독립인 가정에서

$$u_{\mathrm{val}}^2=u_{\mathrm{exp}}^2+u_{\mathrm{input}}^2+u_{\mathrm{num}}^2,\qquad U=k\,u_{\mathrm{val}}.$$

모든 u와 U는 nm, k는 근거를 명시할 커버리지 계수. 상관된 깊이축, 동일 기준물질 교정 또는 동일 계수 적합에 대해서는 공분산을 포함한다. 온도·초기 프로파일·계수 불확도가 깊이에 주는 영향은 고정 모델을 반복 계산하여 전파한다. Arrhenius 온도 민감도는 미분으로

$$\partial_T\ln D=E_a/(k_BT^2)$$

이며 단위 K⁻¹이다. 실제 측정 온도 불확도, 계수의 공분산을 임의 생성하지 않는다.

[제안] 제품/연구 용도가 구별해야 하는 실제 접합 차이, 품질 규격까지의 여유로 τ_app [nm]를 정한다. 실제 TAKT 고객·공정 허용차 not found. 예시용으로 τ_app=10 nm, 수치 오차 예산 1 nm를 먼저 정하고 다음 보수적 guard band를 사용한다.

$$
\begin{cases}
\mathrm{pass},& |e_x|+U\le\tau_{\mathrm{app}},\\
\mathrm{fail},& |e_x|-U>\tau_{\mathrm{app}},\\
\mathrm{inconclusive},& \text{그 외 또는 필수 오차 항 결측}.
\end{cases}
$$

10 nm와 1 nm는 본 보고서가 예시로 정한 값이고 논문/산업 표준 수치가 아니다. 실제 적용 전 용도·측정 분해능을 확인해야 한다. 계측 불확도보다 작은 허용차를 정하고 결과를 본 뒤 넓히는 방식은 금지한다. 모델 형태 오차를 사후 불확도에 넣어 합격시키지 않는다. 필수 입력 미확보는 insufficient evidence, 운영창 위반은 out of domain으로 따로 기록한다. 모든 대조와 평가 전 사전등록을 유지한다.

## 8. 연구 라이브러리에 들어갈 최소 메타데이터

[제안] 다음 구조는 공통 엔진의 재료 상태, 실제 물리 시간, 상태 복원 및 출처 장부를 연결하기 위한 것이다. 프로젝트 현황이 실제 검증 완료라고 가정하지 않는다.

| 그룹 | 필드 |
|---|---|
| 출처 | evidence_id, evidence_class, DOI, URL, citation, revision, accessed_date, source_hash, access_status |
| 권리 | paper_license, data_license, code_license, dependency_licenses, redistribution_allowed, rights_review |
| 파일 | archive_name, bytes, upstream_checksum, verified_checksum, internal_path, figure_page, extraction_script, file_hash |
| 독립성 | experiment_id, wafer_id, lot_id, pairing, calibration_family, coefficient_source_id, split_role, exclusion_reason |
| 입력 | material, species, depth_origin, grid_cm, C_initial_cm3, active_initial_cm3_or_null, background, T_history_K_s, ambient, surface_mode, supply_flux, cap_history, damage_state |
| 계수 | D0_cm2_s, Ea_eV, fit_covariance, conditions, valid_temperature, valid_concentration, evidence_url |
| 계측 | instrument, primary_ion, sputter_ion, calibration_ref, detection_limit, depth_calibration, uncertainty, original_signal, digitization_flag |
| 출력 | C_final_cm3, active_final_or_null, x_threshold_nm, x_j_nm_or_null, Q_final_cm2, flags, observation_source |
| 판정 | code_version, mesh/time_step, frozen_prediction_hash, predeclared_tolerance, error_metrics, eligibility, outcome, reviewer |

초기 도입 순서는 FiPy의 수치 참조/합성 해석해와 NIST 기준물질 증거 메타데이터, 기존 DS1–5 원문 포인터, 신규 D3 범위 외 후보, D1/D2 원자료 권한과 내부 확인 순서로 제안한다. 계산 모듈 도입 자체와 물리 정확도 승인 상태를 분리한다.

[제안] 증거 레지스트리에는 데이터 결손 자체를 남긴다. null을 0으로 변환하지 않으며 license unknown은 unrestricted가 아니다. 최소 provenance로 논문 DOI, 표·그림 번호, 코드 commit, artifact checksum, 원본/변환의 구별을 남긴다. 공개 저장소의 날짜나 코드의 성능 수치를 다른 버전에 전이하지 않는다. 패키지 형태의 참고 출처: https://zenodo.org/records/22166463 ; https://doi.org/10.18419/DARUS-2986 ; https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://zenodo.org/records/15279416 .

## 9. 이번 조사에서 확인하지 못한 것과 결정의 범위

| 요구 | 판정 |
|---|---|
| Si 열 확산의 완전한 원시 pre/post + 실측 T(t) + 경계 + 독립 계수 + 측정 불확도 | not found. Zenodo archive 후보는 내부 접근 실패. |
| 신규 독립 논문에서의 구체적인 전후 프로파일 위치 | D3 Fig.3 확인 수준. PDF 이미지/원시 파일 미확인, D4 보조 후보. |
| D1/D2 라이선스 및 정확한 파일·실험 매핑 | not found. 논문 CC BY와 원자료 라이선스 구분. |
| 절대 농도·깊이축 점별 불확도, 전기적 활성 접합의 완전한 데이터 | not found. NIST의 인증 선량은 이 공백을 대체하지 않음. |
| 보편적 C_s/J_s 계수 및 공정 운영창 | not found. 특정 경계와 농도, 결함 조건으로 한정. |
| 기존과 독립된 실측 계수 | 추가 학위논문 맥락 및 교육표 확인. 학위논문은 기존 Christensen 연구와 중복되는 계통이며 교육표는 독립 계측이 아님. |
| 공개 실측 경진대회 | not found. |
| 독립 실행 결과, hold-out 점수, 실제 성능 향상 | not found. 코드를 실행하거나 실제 공정 검증하지 않음. |
| 허용오차 | 실제 용도 기반 수치 not found. 예시 10 nm/1 nm는 제안, 사전등록용. |

이번 조사에서 스스로 결정한 범위는 평면 Si 1D 모델을 유지하는 것, 증거 등급 E0–E4, 화학 임계깊이와 전기적 접합을 분리하는 계약, D3를 challenge로만 사용한다는 것, 합성 fixture와 사전 허용오차 예시다. 산업 표준의 인증 수치나 검증 완료 판정으로 주장하지 않는다. Zenodo 및 일부 PDF·출판사·코드 파일의 접근 실패를 투명하게 남겼다. 추가 자료는 실제 archive 확보 이후 승격하고, 확인되지 않은 데이터로 엔진 정확도를 높였다는 결론을 내리지 않는다.

## 10. 최종 대응표 — 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 권고 | 우리 사례에서 바뀌는 것 | 근거 URL |
|---|---|---|
| R1. 독립 수치해 도입 | 해석해뿐 아니라 FiPy 결과를 대조; 코드 검증과 공정 실측 합격 분리 | https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html ; https://doi.org/10.1109/MCSE.2009.52 |
| R2. 농도축 교정의 별도 승인 | P·As 인증 선량 및 비인증 profile을 구별하고 선량 오차와 깊이 오차 분리 | https://tsapps.nist.gov/srmext/certificates/2133.pdf ; https://tsapps.nist.gov/srmext/certificates/2134.pdf ; https://www.nist.gov/publications/quantitative-measurement-arsenic-implant-dose-sims |
| R3. 원자료 확보 최우선 | EPFL archive를 내부 확인 후에만 E4 후보로 승격, 같은 연구군 중복 방지 | https://doi.org/10.5281/zenodo.15279416 ; https://doi.org/10.1016/j.solmat.2025.113808 ; https://doi.org/10.5281/zenodo.14967307 |
| R4. 계수와 관측 분리 | 논문 기반 P 계수 고정 후 별도 Holmes 전후 프로파일을 범위 외 challenge로 검토 | https://www.diva-portal.org/smash/get/diva2%3A9552/fulltext01.pdf ; https://doi.org/10.1002/qute.202300316 |
| R5. 운영창 확대는 별도 증거 요구 | 산화·공급·SOI·분자 주입의 적용조건 검사; nominal 온도만으로 확장 금지 | https://doi.org/10.1143/jjap.42.1503 ; https://doi.org/10.1109/JPHOTOV.2020.3038331 ; https://doi.org/10.1002/qute.202300316 |
| R6. 합성 surrogate의 평가 분리 | 학습 코드와 split 재현은 가능하지만 합성 R²로 실제 접합 정확도를 승인하지 않음 | https://github.com/HarshSaand/processtwin-semiconductor-ai ; https://doi.org/10.18419/DARUS-2986 ; https://zenodo.org/records/7294848 |
| R7. 코드/데이터 권리와 버전 고정 | MIT·NIST·GPL·상업 제한 source-available 구별, 실제 배포 전 확인 | https://github.com/Atabrahim/dopant-diffusion-thermal-budget ; https://pages.nist.gov/fipy/en/latest/LICENSE.html ; https://github.com/cogenda/Suprem4 ; https://github.com/ViennaTools/ViennaPS |
| R8. 실제 hold-out의 평가 계약 | 입력·계수·측정 오차·정답 봉인, 화학/전기 접합 구분, 필수 불확도 미확보 시 보류 | https://doi.org/10.59161/JCGM100-2008E ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://zenodo.org/records/22166463 |
