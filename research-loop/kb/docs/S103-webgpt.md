---
id: S103-webgpt
question_id: S103
domain: semiconductor-processes
source: webgpt
title: 노광량과 초점 오차에 따른 선폭 허용창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DUV_LITHOGRAPHY 행의 공정 모델·실측 연결 한계
---
# S103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S103 연구 보고서 — 초점–노광량 행렬(FEM)에서 인쇄 선폭을 예측하는 축약 모델

조사일: 2026-11-28. 범위: 광학 투영 리소그래피, 특히 DUV 노광 및 현상 후 레지스트 선폭(ADI CD). EUV는 전이 가능성과 공정창 계측 방법의 비교 사례로만 사용한다. Deep Research는 사용하지 않았다. 일반 웹 검색으로 논문 원문, 제조사 설명, 국제표준 공개 초록, NIST 자료를 조사했다.

## 0. 결론 및 근거 등급

**채택 권고: 피치·마스크·광학계·레지스트 레시피별로 교정한, 역노광량과 초점의 교차항을 포함한 저차 Bossung 응답면.** 별도로 실제 FEM의 공정창, 모델 교정 영역, 계측 불확도를 관리한다. Rayleigh 식은 광학 스케일 및 타당성 점검에만 쓰며, 개별 패턴의 실제 인쇄 선폭을 직접 계산하는 함수로 쓰지 않는다.

- [확립] 노광량과 초점을 함께 변화시켜 측정하는 FEM과 Bossung 곡선은 리소그래피 공정창 분석의 기반이다. 출처: John W. Bossung, 1977, Proc. SPIE 100, “Projection Printing Characterization”, https://doi.org/10.1117/12.955357 (원문 전문 접근 not found, 후속 원문에서 인용 확인); Chris A. Mack, Jeffrey D. Byers, 2003, Proc. SPIE 5038, 396–405, https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf
- [통상 실무] FEM에 응답면을 적합하고 CD 등 규격의 등고선을 이용한다. 여러 피치의 공통 창과 EL–DOF 절충이 중요하다. 출처: Mack, Dale A. Legband, Sven Jug, 1999, Microelectronic Engineering 46, 65–68, https://www.lithoguru.com/scientist/litho_papers/1998_78_Data%20Analysis%20for%20Photolithography.pdf
- [방법론상 논쟁] 임의 다항식의 차수, 이상치 제거, 기하학적 공정창으로 확률적 양산 수율을 대체하는 방식의 적절성은 별도 검증 대상이다. Chris A. Mack, Jonathan Yannuzzi, Gian Lorusso, Mohamed Zidan, Danilo De Simone, Ataklti Weldeslassie, Nadia Vandenbroeck, Philippe Foubert, Christophe Beral, Anne-Laure Charley, 2022, Proc. SPIE 12053, “Probabilistic Process Window: A new approach to focus-exposure analysis”, https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf
- [본 보고서의 설계 제안] 아래 6계수 국소 모델, 상태 인터페이스, 판정 계약 및 합성 검산 예시는 시뮬레이터 구현안이지 문헌에서 이미 검증된 제품 모델이 아니다.
- [증거 제한] DUV의 수치 FEM 그림, 레시피, 일부 독립 광량 교정 및 별도의 치수 계측 불확도 예시는 확보했다. 동일한 DUV 장비/레시피에서 완전한 (실제 dose, 실제 focus, pitch, NA, ADI CD, 개별 표준불확도, 독립 교정계수) 원시 테이블과 미공개 독립 검증 웨이퍼: **not found**. 따라서 현 단계 판정은 모델 후보 채택, 정확도 승인 보류이다.

## 1. (a) 공정 경계와 계측 가능한 입출력

### 1.1 경계 정의

입력은 코팅 및 소프트베이크를 마친 웨이퍼, 마스크 패턴 및 노광 레시피이다. 출력을 노광 직후의 잠상(latent image)과 현상 후 레지스트 CD로 구분한다. 현상 후 CD를 예측하는 축약 모델은 고정된 PEB(노광 후 베이크) 및 현상 조건을 포함하여 교정한다. 식각 후 CD(AEI)는 다른 관측량이므로 혼용하지 않는다. 근거: Stewart A. Robertson, Doris Kang, Steven D. Tye, Steven G. Hansen, Anita Fumar-Pici, Tsann-Bim Chiou, Jeffery D. Byers, Chris A. Mack, Mark D. Smith, 2002, Advances in Resist Technology and Processing XIX, Proc. SPIE 4690, 952–962, 특히 §2/Table 1 및 PEB 실험, https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf

TAKT 공정 어댑터 설계안: 코팅 → 노광 → PEB/현상 → 후속 식각 순서에서 노광 장비가 필드별 누적 dose, 초점, 레시피 키를 잠상 상태로 기록하고 현상 종료 시 ADI CD 모델을 한 번 평가한다. PEB를 별도 열 모델로 구현했다면 열 이력은 상태로 전달하되, 현재 CD 응답면에 보정 근거 없는 온도 민감도를 추가하지 않는다. 현상 전 CD를 실측 형상으로 확정하거나 노광 모델과 현상 모델 양쪽에서 동일 선폭 편차를 중복 발생시키지 않는다. 이는 프로젝트용 설계 결정이다.

### 1.2 측정 항목 및 단위

| 기호/기록 | 정의·단위 | 독립 측정 또는 확인 방법과 근거 URL |
|---|---|---|
| E_cmd, E | 설정 노광량, 실제 웨이퍼 면 입사 노광량; mJ/cm² | 파장과 펄스 조건을 맞춘 에너지 밀도계 및 교정된 aperture/transfer standard. Laabs et al., 2002, NEWRAD, https://www.nist.gov/publications/dose-meter-calibration-system-193-nm |
| q(t), Δt | 입사 조도 mW/cm², 시간 s | 센서·펄스 에너지와 유효 조사 면적/스캐너 로그에서 적산. 원리: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=30760 |
| F_cmd, F | 설정 초점, 실제 초점 위치; nm 또는 µm | 장비 leveling/height 로그와 독립 focus monitor로 비교. 초점 양의 방향, 참조면과 오프셋 정의를 별도 기록. 실제 초점 검증 예: Kritsun et al., 2007, Proc. SPIE 6520, Fig. 6, https://doi.org/10.1117/12.715971 |
| F_0 | 교정 응답면의 중심 또는 지정 공정창 최적 초점, nm | FEM에서 추정한 참조점. 광학 원점 F=0과 동일하다고 가정하지 않음. https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf |
| p, w_m, s_m | 웨이퍼 스케일 피치, 설계/실측 환산 마스크 선폭, 공간폭; nm. p=w_m+s_m | 마스크 CD-SEM 및 마스크 축소배율 확인, 독립 pitch 표준으로 축척 교정. Robertson Table 2: https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf ; NIST https://www.nist.gov/publications/reference-metrology-using-next-generation-cd-afm |
| λ | 진공 파장, nm | 광원/장비 레시피와 광원 파장 교정 확인. KrF 248 nm, ArF 193 nm, EUV 13.5 nm. https://www.asml.com/en/technology/lithography-principles/light-and-lasers |
| NA, n, θ | 수치개구(무차원), 이미지측 매질 굴절률(무차원), 최대 광선 반각(rad) | NA=n sin θ. 장비의 pupil 설정/광학 교정 성적서로 확인. 가능하면 pupil의 각 범위와 n을 독립 확인. https://www.lithoguru.com/scientist/litho_tutor/Tutor44%20%28Feb%2004%29.pdf ; 실제 대상 노광기 NA의 독립 계측값 및 불확도: not found |
| σ, source_id | 부분결맞음 지표(무차원), 조명 pupil 형상/편광 식별자 | 설정값과 장비 pupil 측정 기록. 원형, dipole, annular 등을 동일 변수 하나로 취급하지 않는다. https://doi.org/10.1117/12.715971 |
| C, C_top, C_mid, C_bot | 현상 후 레지스트 선폭, 상부/중앙/하부 CD; nm | CD-SEM 또는 OCD scatterometry; 동일 높이와 경계 추출 규칙을 명시. ISO 21466:2019 공개 범위 https://www.iso.org/standard/70944.html ; https://doi.org/10.1117/12.715971 |
| H, SWA, LWR | 레지스트 잔존 높이 nm, 측벽각 °, 선폭 거칠기 nm (예: 3σ) | 단면 SEM/프로파일 계측 또는 scatterometry, LWR는 검증된 SEM 영상 분석으로 별도 평가. https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf |
| R, T(t), developer | 레지스트/BARC/마스크/장비 레시피 키, PEB 온도 이력 °C 또는 K, 현상액/시간 | 레지스트 두께, 온도 및 타이머 등 실측 로그. https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf |

정의식:
$$
E=\frac{U}{A}=\int_{t_s}^{t_e}q(t)\,dt,\qquad
E_{j,k+1}=E_{j,k}+q_{j,k}\Delta t_k
$$

U: 해당 면에 입사한 에너지(mJ); A: 해당 조사 면적(cm²); q: 면적당 입사 전력(mW/cm²); t_s,t_e: 해당 필드/위치 노광 시작과 종료(s); j: 필드 또는 패턴 위치; k: 시간 구간. 1 mJ/cm² = 10 J/m². 공간적으로 균일할 때 U/A를 해당 필드의 대표 dose로 사용한다. 스캐너에서는 위치별 실제 조사 시간을 적분해야 하며, 램프 총 출력이나 마스크 투과 이후 국소 에너지와 혼동하지 않는다. 물리 정의 근거: Holger Laabs, Richard D. Jones, Marla L. Dowell, 2002, NEWRAD, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=30760

초점 변수는 설계안으로 다음처럼 저장한다.
$$
F_{\rm rel}=F-F_0,\qquad F=F_{\rm cmd}+\delta_{\rm leveling}+\delta_{\rm stage}+\delta_{\rm optics}
$$
각 δ는 동일 부호·단위의 실측 또는 교정 오차이다. 이는 원인 분해용 제안이며 항들의 독립성은 가정하지 않는다. CD 한 값만 역으로 풀어 실제 초점과 dose를 동시에 추정하지 않는다. 상·하부 CD를 함께 사용한 독립 focus monitor 비교의 실험 근거: Oleg Kritsun et al., 2007, Optical Microlithography XX, Proc. SPIE 6520, Fig. 4–6, https://work.tbadigital.com/content/flash/210/source/6520-21%20Evaluating%20the%20Performance%20of%20a%20193nm%20HyperNA%20Immersion%20Scanner%20Using%20Scatterometry.pdf

### 1.3 측정량과 분모

동일 높이에서 좌우 에지 위치 x_L,x_R(nm)의 차가 CD이다. N개의 동일 종류 라인 또는 미리 지정한 샘플 단위에 대하여 다음을 정의한다.
$$
C_i=x_{R,i}-x_{L,i},\quad
\bar C=\frac{1}{N}\sum_{i=1}^{N}C_i,\quad
s_C=\sqrt{\frac{\sum_i(C_i-\bar C)^2}{N-1}},\quad
SE_{\bar C}=s_C/\sqrt{N}
$$
독립이고 동일 분포인 반복에 한해 마지막 식을 적용한다. 같은 SEM 이미지 안의 상관된 픽셀을 모두 독립 라인으로 세면 안 된다. LWR와 필드 간 CDU, 같은 위치 반복 계측의 repeatability, CD 평균의 SE, 교정 bias와 절대 측정 불확도를 구별한다. SEM 경계 결정의 표준 참조는 ISO 21466:2019, https://www.iso.org/standard/70944.html ; 평균 CD의 SE를 이용한 공정창 사례는 Mack et al. (2022), §III, https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf

## 2. (b) 광학 스케일식과 실제 공정창

### 2.1 Rayleigh 분해능·초점심도

[확립된 스케일 관계]
$$
R=k_1\frac{\lambda}{NA},\qquad DOF_{\rm parax}=k_2\frac{\lambda}{NA^2}.
$$
R: 해당 해상도 기준의 한계 길이(nm); λ: 진공 파장(nm); NA: 무차원; k1,k2: 무차원 공정/기준 계수. DOF: 본 보고서에서는 허용 초점 구간의 **전체 폭**(nm); 대칭일 때 허용 오프셋은 ±DOF/2. R을 최소 해상도 또는 반피치로 사용할 때 어느 정의를 택했는지 명시한다. 일반 1:1이 아닌 패턴의 실제 CD를 R과 동일시하지 않는다. 출처: ASML, https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion ; Chris A. Mack, 2004, The Lithography Expert, https://www.lithoguru.com/scientist/litho_tutor/Tutor44%20%28Feb%2004%29.pdf

비근축 확장(해상도 부근, 단순한 line/space에 대한 스케일):
$$
OPD=n\,\delta(1-\cos\theta),\qquad
DOF_{\rm highNA}=\frac{k_2\lambda}{2n(1-\cos\theta)},\qquad
\sin\theta=NA/n.
$$
OPD: 광경로차(nm), δ: 초점 이탈(nm). 허용 OPD를 k2 λ/4로 두었을 때 전체 폭은 2|δ_max|이다. 공기 중 n≈1인 작은 각도에서 앞의 근축식으로 환원된다. 침지에서는 n을 보존해야 한다. 특정 피치의 회절각은 n sinθ_m=mλ/p이며 m은 회절차수이다. 이 각도와 최대 pupil 각도를 언제 동일시하는지 주의한다. 고NA·침지·특정 조명에서는 스케일식을 단순 외삽하지 않는다. 출처: Mack (2004), 식 (8)–(12), https://www.lithoguru.com/scientist/litho_tutor/Tutor44%20%28Feb%2004%29.pdf ; Mack의 University of Texas 강의자료, https://www.lithoguru.com/scientist/CHE323/Formulas%2038-60.pdf

[해석상의 주의] 고정된 feature pitch를 대상으로 NA를 바꿀 때 실제 DOF가 항상 1/NA²으로 감소한다고 결론 내릴 수 없다. 다른 해상도 한계끼리의 스케일 비교와 고정된 피치에서의 실험적 공정창은 다르다. 근거: Chris A. Mack, 1988, “Understanding Focus Effects in Submicron Optical Lithography”, Fig. 5, https://www.lithoguru.com/scientist/litho_papers/1988_11_Understanding%20Focus%20Effects%20in%20Submicron%20Optical%20Lithography.pdf ; Mack, 1996, https://www.lithoguru.com/scientist/litho_tutor/TUTOR12%20%28Winter%2096%29.pdf

### 2.2 실제 FEM에서 공정창 측정

[통상 실무] FEM은 E_i, F_j의 조합으로 노광한 후, 지정된 레지스트/현상 조건에서 CD 등을 측정하는 실험이다. Bossung 곡선은 각 E_i의 CD–F 곡선이고 CD 등고선은 2차원 공정창을 표시한다. 근거: Mack, Legband, Jug (1999), Microelectronic Engineering 46, 65–68, https://www.lithoguru.com/scientist/litho_papers/1998_78_Data%20Analysis%20for%20Photolithography.pdf

아래는 시뮬레이터에 사용할 명시적인 지표 정의이다.
$$
\mathcal W_{\rm CD}=\{(F,E)\in\mathcal D:\ C_{\min}\le C(F,E)\le C_{\max}\}.
$$
D는 관측·교정 지원 영역; C_min,C_max는 제품 CD 규격(nm). 예시로 CD_target의 ±10%를 쓰는 경우 C_min=0.90 C_target, C_max=1.10 C_target이나 이는 제품 보증 규격이 아니다. 측벽각·잔존 두께·LWR 및 결함 규격이 있을 경우 교집합을 취한다. 서로 다른 패턴의 창 역시 교집합으로 관리한다.
$$
\mathcal W_{\rm common}=\bigcap_r\mathcal W_r.
$$
직사각형 [F_L,F_H]×[E_L,E_H]가 W 안에 들어가면,
$$
DOF=F_H-F_L,\quad EL_{\%}=100\,\frac{E_H-E_L}{E_c},\quad E_c=(E_H+E_L)/2.
$$
DOF 단위 nm(또는 µm, 명시); EL은 중심 dose에 대한 전체 허용 범위의 백분율, E_L/E_H/E_c는 mJ/cm²이다. 요구 EL 이상을 만족하는 최대 DOF를 보고한다. 공정창이 비연결이면 중앙 운영점이 속한 연결 영역만 판정한다. 사각형 방식과 타원 방식은 선택한 오차 가정이 다르다. 출처: Chris A. Mack, 1995, Proc. SPIE 2440, 458 ff., “Focus Effects in Submicron Optical Lithography, Part 4: Metrics for Depth of Focus”, https://www.lithoguru.com/scientist/litho_papers/1995_45_Focus%20Effects%20in%20Submicron%20Optical%20Lithography_Part%204.pdf

[연구 제안/논쟁] 기하학적 창을 대체하는 확률 공정창(PPW)이 계측 불확도와 dose–focus 확률분포를 함께 다룬다. 정규분포를 가정한 CD 평균의 규격 충족 확률은
$$
P_{\rm CD}=\Phi((C_{\max}-\mu_C)/u_C)-\Phi((C_{\min}-\mu_C)/u_C)
$$
(Φ: 표준정규 누적분포, μ_C 및 u_C는 해당 평균의 추정값과 표준불확도, nm). 제품 개별 feature 수율을 예측하려면 평균의 불확도만이 아니라 개별 feature 분산과 결함 분포가 필요하다. 두 규격의 충족 확률 곱은 독립 가정이 성립할 때만 적용한다. 근거: Mack et al. (2022), §III–V, https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf ; 이 방법의 모든 DUV 레시피에 대한 독립 우월성 검증: not found.

## 3. (b 계속) 축약 선폭 모델 선정과 유도

### 3.1 모델 후보 비교

| 후보 | 장점 | 실패 위험/판정 |
|---|---|---|
| Rayleigh R, DOF | 광학 스케일 점검 | dose 의존성 및 실제 CD 형상을 예측하지 못함. 보조 지표 |
| 일반 이변량 다항식 | FEM에 직접 적합, 선형 회귀 가능 | 고차항이 측정 잡음을 흡수할 수 있음. 비교 기준 |
| 역노광량·초점 응답면 | 작은 계수 개수로 dose와 초점의 상호작용을 표현 | 레시피별 교정·영역 제한 필요. 1차 권고 |
| 광학 이미지+threshold resist | 기하 및 조명 변경을 직접 고려할 수 있음 | 실제 PEB, 현상 및 두께 효과를 축약하는 근사. 2차 확장 |
| FEM 격자 보간 | 충분한 측정점이 있으면 모형 형태에 덜 의존 | 격자 밖 외삽 금지, 결측/불량 셀 별도 처리. 비교 기준 |

근거: Mack & Byers (2003), §II, IV–V, https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf ; Mack et al. (2022), https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf . 표의 채택 순서는 본 보고서의 결정이다.

### 3.2 물리적 출발점

Mack & Byers의 2003년 원문 식 (5), (9), (12), (14)–(18) 참고. 주기적인 1차원 패턴의 정규화 aerial image를
$$
I(x;F,p)=\beta_0+\sum_{h\ge1}\beta_h\cos(2\pi hx/p)
$$
로 놓는다. x,p는 같은 길이 단위, β_h는 정규화된 무차원 세기 계수, h는 조화항 번호이다. 대칭 패턴을 가정하며 실제 광학조건에 따라 β_h가 달라진다. 이상적인 threshold resist의 에지는
$$
E I(x_{\rm edge};F,p)=E_{\rm th}
$$
을 만족한다. E_th는 유효 threshold dose(mJ/cm²). 목표 선폭 w를 만드는 dose를 E_s라고 하면 국소 전개는
$$
\frac{C-w}{w}\approx\sum_{n=1}^{N_d} c_n\left(1-\frac{E_s}{E}\right)^n.
$$
c_n은 무차원. 특히
$$
c_1=\left.\frac{\partial\ln C}{\partial\ln E}\right|_{E_s}
$$
이며 대칭 패턴과 이상적 threshold 가정에서 그 절대값은 2/NILS에 대응한다. NILS=w|∂ln I/∂x|_edge (무차원). 잔존 양성 레지스트 line과 개구부의 CD는 dose 응답 부호가 다를 수 있으므로 c1 부호는 실제 관측량 정의와 교정에 맡긴다. 단순 coherent small line/space 예에서 초점에 따른 NILS는 cos(πδλ/p²)에 비례하며, 이것이 국소 초점 제곱항을 도입하는 한 근거이다. 출처: https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf

### 3.3 구현할 최소 응답면(본 연구 제안)

각 레시피 키 r=(λ,NA,p,w_m,source_id,mask_id,resist_id,stack_id,PEB_id,develop_id,feature_type,orientation,CD_definition)마다 다음을 둔다.
$$
d=1-\frac{E_0}{E},\qquad f=\frac{F-F_0}{F_s},\qquad
\boxed{\hat C_r=a_{00}+a_{10}d+a_{20}d^2+a_{01}f+a_{02}f^2+a_{12}df^2}.
$$
E>0에서만 계산한다. E_0: 교정 중심 노광량(mJ/cm²), F_0: 교정 중심 초점(nm), F_s>0: 미리 고정한 초점 스케일(nm), 예를 들면 교정 격자 반폭. d,f는 무차원이고 모든 a는 nm이다. a00은 중심 CD, a10은 중심의 dose 민감도, a20은 dose 비선형성, a01은 초점 비대칭 선형항, a02는 중심 dose에서 초점 곡률, a12는 dose에 따른 초점 곡률 변화이다. a01이 무시 가능하고 잔차가 대칭인 경우에만 5계수로 줄인다. 비대칭 dose–focus tilt가 남으면 a11 df를 후보로 추가하고 홀드아웃으로 검토한다. 원문 모델의 모든 항을 그대로 구현했다는 주장이 아니라, 원문의 역dose 기반 전개를 차용해 선택한 국소 구조이다. 출처(모델 형태의 근거): https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf

국소 민감도:
$$
\frac{\partial\hat C}{\partial E}=(a_{10}+2a_{20}d+a_{12}f^2)\frac{E_0}{E^2},\quad
\frac{\partial\hat C}{\partial F}=\frac{a_{01}+2(a_{02}+a_{12}d)f}{F_s},\quad
\frac{\partial^2\hat C}{\partial F^2}=\frac{2(a_{02}+a_{12}d)}{F_s^2}.
$$
단위는 차례로 nm/(mJ/cm²), nm/nm, nm/nm²이다. 중심에서 상대 dose 1%당 선폭 변화의 국소 선형 근사는 0.01a10 nm이고, 중심 log-dose 민감도는 a10/a00이다. 대칭 모형에서 a02+a12 d=0인 dose가 있다면 그 지점에서 곡률이 사라지는 iso-focal 근사를 얻는다. a12=0이면 그 방식으로 iso-focal dose를 구할 수 없다. d<1 및 유효영역 안에 해가 있어야 한다. iso-focal 조건이 반드시 최적 공정창 중심인 것은 아니며, 본 식의 대수적 귀결이다.

### 3.4 교정 및 독립 계수의 의미

훈련 점 i=1,…,N_train에 대해 가중 최소제곱:
$$
\hat{\boldsymbol a}=\arg\min_{\boldsymbol a}\sum_{i\in train}\frac{[C_i-\hat C(E_i,F_i)]^2}{u_i^2}.
$$
u_i>0은 각 CD 표준불확도(nm); 가중 잔차 제곱은 무차원이다. u_i 미공개이면 동일 가중치를 명시한다. 계측의 입력 오차가 중요하면 입력 오차 모형/교정 로그를 사용한다. 학습 데이터의 설계행렬 순위가 6 미만이면 6개 계수는 식별할 수 없다. 조건수가 과도하면 축소하거나 FEM 측정점을 추가한다. 독립 교정 가능한 광량계 스케일, stage/초점 monitor offset, 마스크 pitch, CD 계측 bias는 별도 교정하고, 응답면 계수는 독립 물성 상수가 아니라 조건부 실험 추정치로 취급한다. Mack & Byers (2003), §III, 가중 적합의 근거: https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf

독립 실험의 국소 중심차분으로 교차점검:
$$
S_E\approx\frac{C(E_0+\Delta E,F_0)-C(E_0-\Delta E,F_0)}{2\Delta E},
$$
$$
K_F\approx\frac{C(E_0,F_0+\Delta F)-2C(E_0,F_0)+C(E_0,F_0-\Delta F)}{\Delta F^2}.
$$
a10≈E0 S_E, a02≈F_s²K_F/2. 서로 다른 dose에서 K_F를 측정해 a12를 식별한다. 이 유도는 제안 모델의 미분에서 얻은 것이며, 해당 계수의 독립 실측은 별도의 웨이퍼에서 시행해야 한다. 같은 FEM에서 산출한 중심차분과 회귀 계수는 독립 검증이 아니다.

## 4. (c) 발표된 계수, 수치 범위 및 조건

### 4.1 발표값과 계산값을 섞지 않는 표

| 항목 | 수치 | 근거 및 조건 |
|---|---:|---|
| k1 광학 해상도의 한계 지표 | 0.25 | ASML이 제시하는 리소그래피 해상도 한계, 단일 광학 패터닝 스케일로 해석; 실제 임의 CD의 계수 하한으로 강제하지 않음. https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion |
| k2 | 0<k2<1 | Mack의 단순 0차/±1차 광학 OPD 기준, 양의 허용 폭 조건. 공정 실측 범위가 아님. https://www.lithoguru.com/scientist/litho_tutor/Tutor44%20%28Feb%2004%29.pdf |
| 근축 적용 참고 | NA<0.5 | Mack UT 강의에서 저NA 기준으로 제시. 유일한 엄밀 경계는 아님. https://www.lithoguru.com/scientist/CHE323/Formulas%2038-60.pdf |
| ArF immersion M1, EUV M1 dose sensitivity(크기) | 0.70, 0.26 nm/% | Eelco van Setten et al., 2010 International Symposium on EUV Lithography, slide 19, 42 nm M1의 평균 응답; ArFi NA 1.35, EUV NA 0.25 (slide 5). https://euvlsymposium.lbl.gov/pdf/2010/pres/DI-05.pdf |
| ArFi/EUV M1 EL | 12% / 32% | 같은 발표 slide 19. 특정 SRAM 비교 조건의 발표치, 일반 공정 규격 아님. https://euvlsymposium.lbl.gov/pdf/2010/pres/DI-05.pdf |
| ArFi/EUV contact hole 민감도(크기) | 0.94 / 0.21 nm/% | 같은 발표의 50 nm CH, 선폭 line과 혼합 금지. https://euvlsymposium.lbl.gov/pdf/2010/pres/DI-05.pdf |
| KrF 130 nm nominal line, NA 0.63 | k1_CD≈0.330 | 보고서 계산 130×0.63/248. 338 nm 피치의 half-pitch 기준은 169×0.63/248≈0.429. 같은 패턴이라도 정의가 다름. 원 조건: https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf |
| EUV 32 nm pitch, NA 0.33 | k1_HP≈0.391 | 보고서 계산 (32/2)×0.33/13.5. 출처: https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf |
| EUV 3-pitch 공통 공정창 | DOF 79 nm, EL 10%, E_best=72.1 mJ/cm², F_best=−19 nm | 위 논문 Fig. 9, PPW 결과이며 단일 CD 창과 구분. 유효 k2=79×0.33²/13.5≈0.637은 본 보고서의 환산치이지 재사용 상수가 아님. 같은 URL |
| 이론 예제 c1, 초점 민감도 길이 Δ | −0.7, 0.17 µm | Kevin Berwick, 2011, Laboratory Manual to accompany Fundamental Principles of Optical Lithography, p.49, C1=100 nm, E1=30 mJ/cm². 교육용 입력값으로 실측 아님. https://www.lithoguru.com/textbook/Lab_Manual.pdf |
| 6계수 응답면 a00…a12의 범용 독립 실측 범위 | not found | 2003 원문의 구조와 비교 실험을 확인했지만, 동일 레시피의 완전 독립 측정된 6계수 표는 확보하지 못함. https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf |

2010 발표의 M1 민감도는 nm/%에서 본 모델 a10의 절대값으로 변환하면 각각 약 70 nm(ArFi), 26 nm(EUV)이다. 이는 중심 미분의 환산 예이며, 발표된 dose sensitivity가 그 중심에서 평가됐는지와 부호/세부 집계 조건은 not found이다. 이 수치를 다른 피치/다른 레지스트의 보편 입력으로 넣지 않는다.

추가로 Yang-Kuao Kuo, Chuen-Guang Chao, Chi-Yuan Lin, 2005, Materials Science in Semiconductor Processing 8(4), 483–490, “Analysis of instability in a critical dimension bar due to focus and exposure”는 여러 레지스트에 대한 focus/linewidth 및 dose/linewidth 계수 추정을 보고한다. 공개 초록은 확인했으나 상세 수치표/조건 전문은 접근 제한으로 not found. 따라서 부호나 수치 범위를 추정하여 채우지 않았다. https://doi.org/10.1016/j.mssp.2004.10.001

### 4.2 논문 내 모델 비교의 성격

Mack & Byers (2003), §V 및 Fig. 2–5는 248 nm, 130 nm dense L/S의 **시뮬레이션 생성** 데이터로 역dose 응답면을 비교했다. 좁은 초점 범위에서 동일 6항의 적합 오차(논문 one-sigma goodness of fit)는 일반식 3.49 nm, 물리 기반식 1.47 nm; 넓은 범위의 비교는 각각 4.26 nm 및 1.90 nm이다. 4.1 nm RMS 합성 잡음을 넣은 경우 각각 4.53 nm 및 4.24 nm이다. 이는 실측 홀드아웃 RMSE가 아니며, 제안 6항의 정확도를 보장하지 않는다. 출처: https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf

### 4.3 적용 영역과 실패 판정

[설계 규칙] 적용 영역은 (i) 해당 레시피/관측량의 동일성, (ii) 유효한 FEM 표본의 dose–focus 지지 영역, (iii) 별도 검증을 통과한 영역을 모두 만족할 때만 true이다. 공정창 밖이면서 모델 검증 영역 안이면 CD를 예측할 수 있지만 불합격으로 기록한다. 둘 다 밖이면 extrapolation이므로 수치 예측을 거절한다.

- E≤0, 결측, 잘못된 단위, pitch≤0, NA≤0 또는 NA>n은 입력 오류 처리한다.
- 동일 레시피라도 line이 사라지거나 space가 닫히는 경우를 다항식에 0이나 p로 강제 clipping하지 않는다. NO_PRINT/BRIDGED/UNRESOLVED 등 상태와 CD=null을 반환한다.
- 크게 벗어난 CD에서 국소 Taylor 근사가 무너질 수 있다. 원문 유도는 상대 선폭 변화 Δw/w≈−0.2…0.2 근방을 관심 영역으로 삼았다. 이것은 검증된 보편 한계가 아니다. https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf
- 조명 형태, pitch, mask bias, PEB, BARC, resist thickness 등이 달라지면 기존 계수의 전이는 미검증으로 처리한다. 근거: Robertson et al. (2002), https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf
- 매우 낮은 dose, 큰 defocus의 인쇄 불능·형상 붕괴, 고NA의 벡터/편광 영향, EUV의 거칠기 및 결함을 평균 CD 단일 모델로 승인하지 않는다. EUV 다중 규격 공정창 사례: https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf ; 고NA 초점 스케일 근거: https://www.lithoguru.com/scientist/litho_tutor/Tutor44%20%28Feb%2004%29.pdf
- 장비별 실제 인쇄 불능 경계, 레지스트 collapse 경계, 공정창 밖 모델 오차 상한의 공개 보편값: not found.

## 5. (d) 공개 계측 FEM과 불확도 조사

### 5.1 데이터 A — KrF 실험: 최우선 DUV 회귀 벤치마크 후보

Robertson et al. (2002), Proc. SPIE 4690, 952–962. §2.1, Figure 1, Table 1–2가 핵심이다. 공개 저자 원문: https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf

| 항목 | 원문 또는 산출값 |
|---|---|
| 장비 | ASML PAS5500/300 KrF, NA 0.63, dipole |
| 웨이퍼 및 막 | 200 mm Si, 60 nm AR2, 400 nm UV113 |
| 열/현상 레시피 | softbake 130°C 90 s, PEB 130°C 90 s, 0.26 N TMAH 60 s |
| 전체 FEM 설계 | 21×25, E0=15.0 mJ/cm², F0=0 µm, ΔE=0.5 mJ/cm², ΔF=0.1 µm. 전체 계획 범위는 계산상 10…20 mJ/cm², −1.2…+1.2 µm |
| 피치 | 260, 286, 312, 338, 390 nm (Table 2) |
| 338 nm 피치 실제 마스크 선폭 | 522.0 nm / 4 = 130.5 nm (wafer scale) |
| 계측 장비 | Hitachi S9200 CD-SEM |
| Fig. 1 | 338 nm 피치, 130 nm nominal line의 실제 Bossung 점; 저자가 보고한 best focus +0.3 µm, correct size dose 15.5 mJ/cm² |
| 원본 전체 525점×5 피치 CD CSV, 각 점의 u_CD | not found |

Table 1–2 및 Fig. 1의 수치이다. 전체 설계 범위와 그림에 표시된 부분집합을 구별한다. 원문 PDF Fig. 1(파일의 세 번째 페이지)의 스크린샷도 열어 눈으로 점과 축을 확인했다.

다음은 그 Fig. 1의 일부 점에 대한 **정수 nm 수준의 육안 판독 예**로, 저자의 raw table은 아니다. 해상도·기호 겹침 때문에 수 nm 오차가 있을 수 있고 정확한 디지털화와 추출 오차 산출은 아직 하지 않았다. 다른 피치 및 표시되지 않은 점은 재구성하지 않는다.

| E (mJ/cm²) | F (µm) | CD 그림 근사 (nm) |
|---:|---:|---:|
| 12.0 | 0.0 | 약 180 |
| 12.0 | +0.3 | 약 175 |
| 12.0 | +0.8 | 약 189 |
| 14.5 | +0.3 | 약 141 |
| 15.5 | +0.3 | 약 130 (본문 nominal 일치) |
| 16.5 | +0.3 | 약 120 |

출처: Figure 1, https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf . 위 근사로 중심 차분 S_E≈(120−141)/(16.5−14.5)=−10.5 nm/(mJ/cm²), a10≈15.5×(−10.5)=−163 nm, c1≈−1.25를 계산할 수 있다. 이는 본 연구의 거친 그림 판독과 파생값이며 출판 계수나 독립 측정값이 아니다. 따라서 제품 기본계수로 채택하지 않는다. 해당 기울기를 제대로 얻으려면 숫자 원본 또는 디지털화 정밀도와 CD 교정 불확도가 필요하다.

### 5.2 데이터 B — 193 nm ArF 침지 실험: TCD/BCD 및 focus monitor 교차 확인

Oleg Kritsun, Bruno La Fontaine, Richard Sandberg, Alden Acheta, Harry J. Levinson, Kevin Lensing, Mircea Dusa, Jan Hauschild, Anita Pici, Chandra Saravanan, Kunie Primak, Rahul Korlalhalli, Srinivasan Nirmalgandhi (2007), Optical Microlithography XX, Proc. SPIE 6520, https://doi.org/10.1117/12.715971 ; 공개 원문 https://work.tbadigital.com/content/flash/210/source/6520-21%20Evaluating%20the%20Performance%20of%20a%20193nm%20HyperNA%20Immersion%20Scanner%20Using%20Scatterometry.pdf

Fig. 5: ASML XT:1700i, 60 nm nominal line / 240 nm pitch, focus 25 nm 간격, dose 1 mJ/cm² 간격의 field-averaged TCD/BCD 실험점과 적합 곡선. Fig. 6: SFDM/PGFM 초점 상호 비교(R²>0.99 보고). Fig. 7–8: 측정된 공간 분포의 focus σ 8.1 nm(SFDM), 12.6 nm(PGFM, 웨이퍼 가장자리 포함), dose σ 0.34 mJ/cm². 이 σ는 장비 반복 계측의 표준불확도가 아니라 웨이퍼 공간 변동이다. Fig. 5 개별 숫자표, 해당 실험 정확한 pupil/NA 설정, 점별 CD 절대 불확도: not found. 원문 Fig. 12의 NA=1.2는 별도 contrast 실험의 조건이므로 Fig. 5에 자동 대입하지 않는다.

적합 용도: TCD/BCD 별도의 응답면과 실제 초점/노광량 monitor 비교. R²를 선폭 절대 오차(nm)나 독립 검증 합격으로 바꾸지 않는다.

### 5.3 데이터 C — EUV의 고밀도 계측 및 공정창

Mack et al. (2022), Proc. SPIE 12053, §II–IV, Fig. 1–2, 5, 8–9. 공개 원문: https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf

| 항목 | 공개 정보 |
|---|---|
| 32 nm pitch 실험 | NA 0.33 EUV, 30 nm chemically amplified resist, organic underlayer |
| 데이터 위치 | Fig. 1(a) Bossung 점과 오차막대, (b) CD 등고선, (c) CD 창 |
| dose | 그림 범례 54.5…86 mJ/cm², 1.5 mJ/cm² 간격 |
| focus | 그림 축 약 −0.10…+0.18 µm; 실제 점/유효 영역과 축의 범위는 동일하지 않음 |
| 계측 | Hitachi CG6300, 2048×2048 pixels, 0.8 nm/pixel, 500 V, 16 frames, MetroLER v3.0.0 |
| 표본 | 277 SEM images(각 dose/focus 조건당 1장) |
| 추가 피치 | 54, 80 nm, 같은 웨이퍼 |
| 점별 표준오차 | Fig. 1에 막대 표시; 정확한 개별 수치 배열 not found |
| raw SEM/CSV·절대 SEM 치수 교정 불확도 | not found |

Fig. 1(b)에 표기된 CD 전체 요약 SE 0.03 nm를 모든 FEM 점의 계측 불확도로 대입하지 않는다. 이 자료는 CD와 LWR가 함께 만드는 창 및 계측 불확도를 반영하는 방식의 검증 후보이며, DUV 파라미터를 직접 교정하는 데이터가 아니다. Figure 9의 수치는 §4.1에 따로 기록했다.

### 5.4 데이터 D — NIST 공개 원시 산란강도 및 치수 역추정

NIST, “Optical scattering measurements and simulation data for one-dimensional (1-D) patterned periodic sub-wavelength features”, 2020 데이터(2021 발행 메타데이터), https://doi.org/10.18434/mds2-2290 ; https://data.nist.gov/od/id/mds2-2290 ; 상세 공개 카탈로그 https://catalog.data.gov/dataset/optical-scattering-measurements-and-simulation-data-for-one-dimensional-1-d-patterned-peri

100 nm nominal line, 300 nm pitch의 FEM으로 달라진 9개 die의 산란 측정 자료이다. 다음 링크는 카탈로그에서 확인한 공식 배포 위치이며 CSV 전체 바이트를 이번 조사에서 내려받아 분석하지는 않았다.

| 파일 | 의미와 URL |
|---|---|
| Imean_L100P300_exp.csv | 9×84 실측 정규화 산란강도, 각 행은 die. https://data.nist.gov/od/ds/mds2-2290/Imean_L100P300_exp.csv |
| labels_L100P300.csv | 3×84 편광/입사면/각도 라벨. https://data.nist.gov/od/ds/mds2-2290/labels_L100P300.csv |
| y_L100P300_Die1_exp.csv | 단일 die의 84개 실측 관측량. https://data.nist.gov/od/ds/mds2-2290/y_L100P300_Die1_exp.csv |
| invV_L100P300_Die1_exp.csv | 단일 die 회귀용 84×84 역행렬. https://data.nist.gov/od/ds/mds2-2290/invV_L100P300_Die1_exp.csv |
| Pi_L100P300_sim_All.csv | 2566×3 시뮬레이션 형상 입력, nm. **실측 CD 표가 아님**. https://data.nist.gov/od/ds/mds2-2290/Pi_L100P300_sim_All.csv |
| Phi_L100P300_sim_All.csv | 2566×84 계산 산란강도. https://data.nist.gov/od/ds/mds2-2290/Phi_L100P300_sim_All.csv |
| scatter1D_readme.txt | 파일 설명. https://data.nist.gov/od/ds/mds2-2290/scatter1D_readme.txt |

관련 연구: Silver et al., 2008, Proc. SPIE 6922, 69221M, “Angle resolved optical metrology”, https://doi.org/10.1117/12.777131 (DOI 전문 접근 실패); 후속 NIST 공개 논문 “Improving optical measurement uncertainty using Bayesian analysis to combining multi-metrology results”, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907847 , §4의 L100P300 사례는 식각된 Si 구조임을 확인했다. 따라서 직접적인 ADI CD 교정 데이터로 쓰지 말고 OCD 계측 모델의 검증 후보로 쓴다. 해당 9개 die에 대한 정확한 실제 dose/focus 라벨, 노광 NA와 ADI CD 원시 쌍: not found.

### 5.5 별도 치수 계측 교정 사례

Thomas A. Germer, Heather J. Patrick, Ronald G. Dixson, 2011, “A Traceable Scatterometry Measurement of a Silicon Line Grating”, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908506 . SAMPLE AND MEASUREMENTS 및 Table 1–3: FEM으로 제조한 nominal 100 nm line/600 nm pitch의 식각 Si 구조, OCD와 CD-AFM의 비교 및 Type A/B 불확도 예산. 예를 들어 중심 die의 적합 pitch는 600.1 nm, top-width model parameter 111.4 nm이다. 노광 dose/focus 값과 현상 직후 CD는 not found이며, 300 nm pitch의 위 원시 자료와도 혼동하지 않는다.

## 6. (d 계속) 측정 불확도와 표준 참조

| 출처 | 확인한 수치 또는 범위 | 사용 한계 |
|---|---|---|
| Laabs, Jones, Dowell, 2002, NEWRAD, https://www.nist.gov/publications/dose-meter-calibration-system-193-nm | 193 nm 에너지 밀도 교정계의 95% 구간 약 ±1.5%; 빔 균일도 1.3% | 그 교정계의 조건에 해당; 실제 scanner delivered dose 불확도와 동일하지 않음 |
| Ronald G. Dixson, Angela Guerry, 2004, “Reference Metrology Using a Next Generation CD-AFM”, https://www.nist.gov/publications/reference-metrology-using-next-generation-cd-afm | 당시 참조계의 표준불확도 추정 pitch 약 0.2%, height 약 0.4%, sub-µm CD 약 5 nm | 별도 CD-AFM 사례, S9200이나 CG6300의 불확도로 대입 금지 |
| ISO 21466:2019, https://www.iso.org/standard/70944.html | model-based library CD-SEM 방법, 공개 범위에서 10 nm까지의 line feature 적용 | 표준 전체와 개별 장비 인증 결과 not found; 10 nm는 불확도가 아님 |
| JCGM 106:2012, https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf | 사전 정의된 의사결정 규칙과 측정 불확도를 고려한 적합성 판정 지침 | 아래 수치 판정 계약 자체는 본 연구 제안 |

본 모델용 불확도 전달식(선형화):
$$
u_{\rm in}^2=J_x\Sigma_xJ_x^T,\qquad
u_{\rm pred}^2=J_a\Sigma_aJ_a^T+u_{\rm in}^2+u_{\rm disc}^2,\qquad
u_{\rm cmp}^2=u_{\rm pred}^2+u_{\rm meas}^2.
$$
x=(E,F,…) 입력 벡터, J_x=∂C/∂x, Σ_x 입력 공분산(각 단위의 곱); J_a=∂C/∂a, Σ_a 계수 공분산(nm²); u_disc는 독립 데이터에서 추정할 모델 불일치(nm); u_meas는 기준 CD 측정의 결합표준불확도(nm). 마지막 합은 예측과 계측 오차가 독립일 때의 제안이고, 공통 교정에 의한 공분산이 있으면 포함한다. 그림에서 추출한 CD의 u_digit도 계측 불확도와 구분해 합성한다. ISO 및 NIST에 따른 교정 기록을 요구하고, 데이터가 없으면 u=0으로 채우지 않는다.

기본 근거: JCGM 106:2012 https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf ; NIST Germer et al. (2011) https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908506 ; 동일 FEM의 u_cmp에 필요한 실제 공분산과 장비별 bias 예산: not found.

## 7. (e) 사전 등록할 홀드아웃 검증 사례

### 7.1 목표 및 두 단계 검증

**V1: 공개 그림 기반 재현/보간 시험, V2: 독립 실험 정확도 시험.** V1의 합격은 문헌 재현이지 독립 실험 검증이 아니다. Figure 1을 이번 조사에서 이미 열었으므로 본 보고서가 정한 행은 완전히 눈가림된 데이터가 아니다. 아래는 다음 실행자의 사전등록 계획이며 이 보고서에서는 측정값 대비 모델 적합과 홀드아웃 점수 산출을 시행하지 않았다.

| 항목 | V1 공개 DUV 벤치마크 | V2 권고 독립 실험 |
|---|---|---|
| 공정 | 데이터 A 338 nm pitch, 동일 UV113/AR2, 248 nm/NA 0.63, 레시피 동일 | 동일 장비·레시피의 신규 웨이퍼/로트(또는 확보된 미공개 독립 FEM) |
| 훈련/동결 | Fig. 1 실제 표시점에서 E=16.0 mJ/cm² 전 행 및 F=+0.4 µm 전 열을 제외하고 적합. 행·열 교집합 중복 제거 | 훈련 웨이퍼와 검증 웨이퍼의 ID를 사전 분리. 훈련 계수와 규격 동결 후 신규 CD 공개 |
| 홀드아웃 입력 | E=16.0에서 실제로 확인되는 모든 focus 점 및 F=+0.4 µm의 확인 가능한 dose 점. 보간 영역 내만 별도 채점하고 결측은 기록 | 예: E=14.5,15.0,15.5,16.0,16.5 mJ/cm²; F=+0.1,+0.2,+0.3,+0.4,+0.5 µm의 25점. 신규 실험 설계이지 출판된 새 실측 아님 |
| 출력 | 현상 후 동일 SEM CD 정의의 예측 nm | 필드 평균 ADI CD(nm), 별도 패턴 존재/결함 플래그 |
| 고정 조건 | 데이터 A Table 1–2. 광원 세기 시간 이력은 not found | 실측 dose/초점 이력, mask ID, PEB·현상 시간·온도 이력, 계측 장비/알고리즘 버전 동결 |
| 판정 | 그림 디지털화 오차를 기록, 기술 재현용 | 제품 오차 예산과 측정 불확도에 기초한 독립 승인 |

원 실험 조건: Robertson et al. (2002), Fig. 1/Table 1–2, https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf ; 사전 판정 원칙: https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf

입력 이력 예(가정): 필드마다 노광 전 E_acc=0. F는 한 노광 동안 일정하게 유지. 시험용으로 q=10 mW/cm²의 일정 조사로 각 E에 도달하도록 지속 시간을 E/q(s)로 설정한다. 예를 들어 E=16.0이면 1.6 s. 이는 수치 적산을 검산하기 위한 가상의 입력 이력으로, 원문 장비의 실제 조사 세기/스캔 시간은 not found. 실제 장비 이력이 उपलब्ध하면 그대로 대체한다. PEB 및 현상은 Table 1 조건에 따르고, 이 모델은 고정 레시피에서만 endpoint CD를 계산한다.

### 7.2 시간분할 및 저장복원 검산

아래는 실측 정확도와 구별되는 합성 단위 테스트이다. 가상 계수 a=(130,−160,0,0,−4,−20) nm; E0=15.5 mJ/cm²; F0=300 nm; Fs=200 nm. E=16.0, F=400 nm이면 d=0.03125, f=0.5이고
$$
\hat C=130-160(0.03125)-4(0.5)^2-20(0.03125)(0.5)^2
=123.84375\ {\rm nm}.
$$
가상 q=10 mW/cm²를 0.4 s씩 4번 적산하거나 0.8 s에서 저장·복원하고 나머지 0.8 s를 적산해도 E=16.0이므로 동일한 CD가 나와야 한다. 이 값은 수학적 기대값일 뿐 실제 관측 CD, 발표된 계수, 독립 실험 결과가 아니다. 부동소수점 비교 허용치 예 10⁻⁹ nm는 소프트웨어 동일성 검산용이며 실측 오차 허용치가 아니다.

F가 노광 도중 변하면 평균 F를 대입하는 단순화는 비선형성 때문에 보증되지 않는다. 본 축약 모델은 일정 초점의 FEM을 대상으로 한다. 변동 초점/분할 노광의 이력에서 CD를 예측하려면 위치별 aerial image를 적분하고 별도 실험 교정한다. 공개 동적 초점 입력 이력과 ADI CD의 독립 쌍: not found.

### 7.3 오차 정의 및 허용치 동결

$$
e_i=\hat C_i-C_i^{\rm ref},\quad
Bias=\frac1N\sum_i e_i,\quad
MAE=\frac1N\sum_i|e_i|,\quad
RMSE=\sqrt{\frac1N\sum_i e_i^2},\quad
E_{\max}=\max_i|e_i|.
$$
모든 오차는 nm이며 N은 사전 정의한 유효 홀드아웃 비교점 수이다. CD가 물리적으로 정의되지 않는 인쇄 실패는 별도 분류 지표로 기록한다. 계획점 N_plan, 유효 비교점 N, 인쇄 실패 및 계측 누락 수를 함께 보고한다. 실패를 임의 제거하여 N을 줄이지 않는다. 공정창 판정은 실제 통과/실패 레이블과 비교하고 특히 모델의 false-pass를 별도로 집계한다. 공정창 경계 오차는 동일 EL에서 DOF 차이(nm), 동일 DOF에서 EL 차이(percentage point)로 기록한다. RMSE의 데이터 분모 정의는 본 연구 제안이며, 원문 적합 one-sigma 수치와 동일시하지 않는다.

허용치 사전 선택 절차(제안):

1. 제품 기능·후속 식각에 허용되는 CD 범위 [L,U] 및 목표 C_target을 공정 담당자가 정한다. 기준점에서의 제품 half-budget B=min(C_target−L,U−C_target)>0 nm.
2. 그 예산 가운데 모델에 허용하는 몫 α를 사전 결정한다. 예로 α=0.25를 택하면 모델 허용 오차 T_model=αB. 수치 비율은 설계 선택, 산업 표준이 아니다.
3. 예를 들어 가상의 130 nm 목표에 ±10% 규격을 부여하면 B=13 nm, T_model=3.25 nm이다. 검증 결과를 보기 전 정한 예시 RMSE≤3.25 nm, 최대오차의 불확도 포함 기준 |e_i|+2u_cmp,i≤3.25 nm(모든 사전 지정 유효점)를 보수적 후보로 채택한다. 2는 선택한 포함계수이며 정규·독립 등 조건 없이 정확한 95% 보장을 주장하지 않는다. u_cmp의 추정 방식, 기준 SEM, 계수 동결 시점, 최대 허용 결측 수(권고 0), false-pass 허용 수(안전한 창 승인에서는 권고 0)도 함께 등록한다.
4. 기준 계측 불확도가 예산보다 크면 기준을 사후 완화하지 말고 계측 개선/데이터 보강 후 다시 독립 검증한다. 예: U_cmp=2u_cmp≥3.25 nm면 위 guard band를 만족할 여유가 거의 없거나 없다.
5. 가상 제품 규격이 아닌 실제 공정 담당자의 승인 예산, 데이터 A/B의 동일 장비 u_cmp, 독립 웨이퍼 측정 결과: not found. 따라서 위 숫자는 승인된 실험 판정이 아니라 사전등록 템플릿이다.

판정의 근거: JCGM 106:2012, §5 및 의사결정 규칙, https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf . 공정창과 계측 불확도 결합 근거: Mack et al. (2022), https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf

## 8. 공통 물리 엔진 연결 계약과 연구 라이브러리 등록

아래는 구현 권고(신규 설계)이며 실제 엔진 코드에 변경하지 않았다.

| 구분 | 필수 필드 |
|---|---|
| geometry | wafer_scale_pitch_nm, mask_linewidth_nm, feature_type, orientation, mask_reduction, pattern_id |
| optics | wavelength_nm, NA, medium_index, illumination_id, polarization_id, tool_id |
| recipe | resist_id, thickness_nm, BARC_id, prebake_id, PEB_id, develop_id, recipe_version |
| state | accumulated_dose_mJ_cm2, focus_nm, field_id, exposure_start_end_s, latent_state, fixed_recipe_guard |
| compact model | model_version, six coefficients nm, E0, F0, Fs, covariance, training_data_hash, validity_polygon, CD_definition |
| observation | CD_nm 또는 null, top/mid/bottom definition, uncertainty_nm, SEM/OCD algorithm, site_id, measurement_time |
| verdict | INPUT_INVALID / OUTSIDE_MODEL_DOMAIN / NO_PRINT / PREDICTED_IN_SPEC / PREDICTED_OUT_OF_SPEC / NEED_MEASUREMENT |
| replay | state snapshot, parameter hash, time grid, input log hash, deterministic seed(확률 모형 사용 시) |

단계: 입력 단위와 레시피 검증 → 실제 노광량 적산 및 초점 이력 저장 → 현상 끝에서 모델 지지 영역 검사 → CD/불확도 평가 → 공정창/규격 판정 → 후속 식각에 ADI CD 전달. 계수 미확보 시 NEED_MEASUREMENT 상태로 둔다. Rayleigh 기반으로 임의의 CD 결과를 생성해 verified로 표시하지 않는다.

모델 연구 라이브러리의 최소 메타데이터에는 출처 URL, 페이지·그림/표, DOI, 추출 방식(원시표/그림/계산/합성), 적용 레시피, 교정 데이터와 독립 검증 데이터의 ID, 불확도 및 단위, 실패 경계, 판정 계약 버전이 들어가야 한다. 한 번의 교정으로 모든 pitch/NA/마스크로 일반화하는 옵션은 별도 검증 전 비활성화한다.

## 9. 조사 범위, 한계와 다음 판정

- 검색은 광학 Rayleigh/비근축 DOF, FEM/역dose 모델, KrF/ArF 실험, EUV PPW, CD-SEM/OCD/CD-AFM, dose 표준 및 공공 데이터셋을 각각 조사했다. 저자 공개 PDF 원문을 열어 관련 부분을 읽었으며 Robertson Fig. 1은 실제 PDF 스크린샷으로 확인했다. 다른 일부 PDF 스크린샷은 접근 오류로 텍스트와 도표 설명만 확인했다.
- 실제 CD의 완전 원시 테이블 및 장비별 불확도 예산을 하나의 동일 DUV 레시피에서 결합한 자료: not found. NIST 공개 CSV는 원시 산란 측정이며 입력 dose/focus 및 CD의 완전 쌍은 아니다.
- 표준 ISO 21466 본문 전체 및 Kuo et al. 상세 계수표: not found. 데이터 파일의 실측값을 전량 내려받아 회귀하거나 독립 웨이퍼 실험을 수행하지 않았다.
- 보고서가 독자적으로 결정한 사항: 6항의 구조, 조건부 레시피 키, 전체 DOF/EL 폭 정의, V1의 홀드아웃 행·열, V2의 신규 격자 및 가상의 예산 배분, 검증 상태 분리. 이들은 변경 가능한 설계 제안이다.
- 최종 판단: **구조는 구현 가능, 실측 정확도는 아직 미승인.** 먼저 Robertson Fig. 1의 점들을 독립 디지털화하여 후보 모델과 일반 다항식·보간을 비교하고, 실제 데이터 소유자가 CD 교정·dose/focus 로그를 제공하면 독립 웨이퍼 검증에 진입한다.

## 10. 권고–근거 URL 대응표

| ID | 권고 | 뒷받침하는 원문/표준 URL (전체 주소) |
|---|---|---|
| R01 | ADI CD와 latent/AEI 상태를 분리, PEB·현상 레시피 고정 | https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf |
| R02 | dose를 면적당 입사 에너지로 독립 교정하고 시간 적산 | https://www.nist.gov/publications/dose-meter-calibration-system-193-nm ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=30760 |
| R03 | 초점·마스크 피치·NA·조명 조건의 실측/설정 분리 | https://doi.org/10.1117/12.715971 ; https://work.tbadigital.com/content/flash/210/source/6520-21%20Evaluating%20the%20Performance%20of%20a%20193nm%20HyperNA%20Immersion%20Scanner%20Using%20Scatterometry.pdf ; https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf |
| R04 | Rayleigh 식은 스케일 점검으로 제한, 고NA는 비근축 관계 고려 | https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion ; https://www.lithoguru.com/scientist/litho_tutor/Tutor44%20%28Feb%2004%29.pdf ; https://www.lithoguru.com/scientist/litho_tutor/TUTOR12%20%28Winter%2096%29.pdf |
| R05 | 역dose 기반 6항 국소 Bossung 모델과 일반 다항식 비교 | https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf ; https://www.lithoguru.com/scientist/litho_papers/1998_78_Data%20Analysis%20for%20Photolithography.pdf |
| R06 | 계수의 측정 조건 보존 및 범용 계수 미채택 | https://euvlsymposium.lbl.gov/pdf/2010/pres/DI-05.pdf ; https://www.lithoguru.com/textbook/Lab_Manual.pdf ; https://doi.org/10.1016/j.mssp.2004.10.001 |
| R07 | FEM의 실제 공정창과 EL–DOF 절충 및 다중 규격 교집합 | https://www.lithoguru.com/scientist/litho_papers/1995_45_Focus%20Effects%20in%20Submicron%20Optical%20Lithography_Part%204.pdf ; https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf |
| R08 | KrF FEM을 첫 DUV 보간 벤치마크로 사용, Figure 1·Table 1–2 | https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf |
| R09 | ArF의 상·하 CD 및 focus monitor를 별도 비교 | https://doi.org/10.1117/12.715971 ; https://work.tbadigital.com/content/flash/210/source/6520-21%20Evaluating%20the%20Performance%20of%20a%20193nm%20HyperNA%20Immersion%20Scanner%20Using%20Scatterometry.pdf |
| R10 | EUV 자료는 공정창 불확도 및 피치 전이의 비교용 | https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf |
| R11 | NIST 산란 원시값은 별도 계측 역문제용, CD 실측표로 혼용 금지 | https://doi.org/10.18434/mds2-2290 ; https://data.nist.gov/od/ds/mds2-2290/Imean_L100P300_exp.csv ; https://data.nist.gov/od/ds/mds2-2290/scatter1D_readme.txt ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907847 |
| R12 | CD 측정 높이/에지 정의, 추적성 및 불확도 기록 | https://www.iso.org/standard/70944.html ; https://www.nist.gov/publications/reference-metrology-using-next-generation-cd-afm ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908506 |
| R13 | 홀드아웃 예측·오차 허용치를 사전 동결, 불확도 없으면 승인 보류 | https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf ; https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf |
| R14 | 외삽 금지·저장 복원·실측 검증 상태 분리 | https://lithoguru.com/scientist/litho_papers/2003_129_Improved%20Model%20for%20FEM%20Data%20Analysis.pdf ; https://www.lithoguru.com/scientist/litho_papers/2002_121_Calibration%20of%20ESCAP%20Resist%20Simulation.pdf (물리/모델 근거; 상태 API와 저장 복원은 본 연구의 제안) |
