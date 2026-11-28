---
id: T105-webgpt-adjacent
question_id: T105
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 표면·도장 외관 검사의 결함 크기별 검출률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SURFACE_VISION_INSPECTION,SENSOR_PAINT_APPEARANCE 행의 공정 모델·실측 연결 한계
---
# T105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T105 추가 연구 — 이웃 분야에서 배우는 표면 결함 검출확률, 관측 편향과 정비 의사결정 (2021–2026)

조사 기준일: 2026-11-29. 대상: TAKT 제조 시뮬레이터의 표면 검사 관측 모듈과 독립 검증 라이브러리.

## 0. 결론과 조사 범위

**기존 POD+면적당 오검출 모형을 교체하지 말고, 계층화된 관측 커널, 불완전 관측 상태 추정, 독립 표본 감사, 위험 제약을 갖는 검사·정비 의사결정으로 확장한다.** 기존 모형은 결함 클래스와 크기별 검출을 표현하는 데 적절하다. 그러나 그 모형의 계수만 바꿔서는 새로운 조명, 측정 오차, 같은 결함의 반복 검사, 잘못된 정답 및 정비의 생산능력 손실을 식별할 수 없다. 이것은 아래 이웃 분야 연구들을 TAKT에 결합한 설계 권고이며, 특정 AOI에서 이미 합격한 실험 모형이라는 주장이 아니다.

선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T105/webgpt.md (읽은 master 파일 blob SHA 67a141af6c8aa30a4c4f252e9ce8b8f2e6bd9dd6). 기존 조사에 있던 ASTM/NASA/ISO, PNNL 원격시각 검사, NIST 웨이퍼 광학검사, CrackQuant, krkCMd, 기존 MVTec AD 등은 재조사하지 않고 전제로 삼았다. 이번에는 강교 검사, CT 의료영상, 적층제조 XCT 계측, 토목 표면의 사진-좌표측정 비교, 분포 이동 하의 ML, 통계적 위험 제한, 인프라 정비의 OR/제어와 의료 진단의 선택적 확인 편향을 조사했다. MVTec AD 2는 기존 MVTec AD와 다른 신규 자료다.

| 판단 | 뜻 |
|---|---|
| 확립 | 정의·수학적 도출, 공개된 원문이 명시한 특정 실험 또는 학술 방법. 특정 사례의 결과가 보편적이라는 뜻이 아님. |
| 통상/권고 | 검증 관례 또는 이 연구의 TAKT용 구체적 설계 제안. 양자는 구분해 서술. |
| 조건부/논쟁 | 단순화 가정이나 이전 가능성이 제한적이거나 반례가 있는 주장. |
| not found | 이번 공개 검색에서 해당 조건을 갖춘 증거를 찾지 못함. 미실행과 자료 부재를 구분한다. |

가정: 물리 표면을 대상으로 하며 실제 불량과 검사기 검출은 분리한다. 기준 검사도 유한 불확도를 갖는다. 제조 시간 간격은 Δt[s]로 기호화한다(물류 30초 틱을 자동 적용하지 않음). 정책은 제품 내부의 실제 결함을 볼 수 없으며, 평가자는 독립 기준 측정으로 확인한다. 임계값·조명·배율·정비는 서로 다른 레버다. 실제 검사 속도, 수율 목표, 손실 단가, 정비 복구 분포, 목표 검사기 및 검사 규격은 미제공이므로 숫자를 확정하지 않는다.

이웃 분야에서 바뀌는 핵심은 다음과 같다.

| 이웃 분야 | 최근 증거 | 우리 모형의 변경 |
|---|---|---|
| 교량·피로 균열 | Kompanets et al. (2023), ce/papers 6(3–4), 814–824: 허위 분할을 포함한 POD와 제외한 POD가 크게 달라짐. https://doi.org/10.1002/cepa.2585 | 결함 위치별 정답 매칭, 점수 크기만으로 hit 선언 금지 |
| 계측·적층제조 XCT | Kim et al. (2021), NDT & E International 119, 102416: 실제 기준 체적의 불확도를 포함한 실험·시뮬레이션 결합. https://doi.org/10.1016/j.ndteint.2021.102416 | 오차포함 회귀, 계층별 모델 불일치 |
| 의료영상 | Ma et al. (2024), Journal of Imaging Informatics in Medicine 37, 196–208: 크기 층별 민감도와 지적 수 비교. https://doi.org/10.1007/s10278-023-00904-y | 임계값별 클래스 민감도-면적률 전선 |
| 통계·의료 진단 | Kohn (2022), Journal of Clinical Epidemiology 145, 179–182: 양성 위주 기준검사의 확인 편향. https://doi.org/10.1016/j.jclinepi.2022.01.022 | 음성·미검사 표본도 확률 감사 |
| 구조물 계측 | Blair et al. (2024), Data in Brief 53, 110164: CMM과 photometric stereo의 독립 비교. https://doi.org/10.1016/j.dib.2024.110164 | 물리 시편 ID와 다중 조명의 개입 이력 연결 |
| ML·분포 이동 | Heckler-Kram et al. (2026), IJCV 134, 175: 동일 장면의 조명 이동과 비공개 테스트. https://doi.org/10.1007/s11263-026-02743-0 | 외관 변화의 별도 홀드아웃 |
| 통계적 위험 제한 | Angelopoulos et al. (2025), Annals of Applied Statistics 19(2), 1641–1662. https://doi.org/10.1214/24-AOAS1998 | 임계값 탐색·다중 위험을 사전 제한 |
| OR·제어 | Morato et al. (2022), Structural Safety 94, 102140. https://doi.org/10.1016/j.strusafe.2021.102140 | 관측이 불완전한 상태에서 정비·검사 선택 |

## 1. (a) 다른 산업의 공정 경계: 물리 결함, 관측 가능성, 검사 결정, 기준값

### 1.1 관측 모델의 경계

[권고] 기존 제품 truth와 검사기 상태 사이에 명시적인 acquisition layer를 둔다. 검사가 아예 이루어지지 않은 경우, 가려진 경우, 영상을 얻었지만 점수가 낮은 경우, 기준에 미달한 경우를 별개의 이벤트로 보관한다.

| 계층 | 입력과 단위 | 관측·기록 방법 | 이전 근거 |
|---|---|---|---|
| 실제 표면 | 클래스 c, 길이 a[µm], 폭 w[µm], 깊이 h[µm], 면적 S[mm²], 방향 φ[rad], 물리 텍스처 Rq[µm] | 별도 교정 장비의 좌표·치수·불확도; 기준 결함과 자연결함 구분 | XCT 실측·참조 짝 https://doi.org/10.1016/j.ndteint.2021.102416 ; CMM https://doi.org/10.1016/j.dib.2024.110164 |
| 영상 획득 | 조도 E[lx], 복사조도[W/m²], 스펙트럼, 조명 방위각/고도[rad], 노출 e[s], 초점, g[µm/px], 촬영 속도[mm/s] | 작업면 광도계 또는 복사계, 조명별 ID, 원시 영상, 교정 격자로 국소 g; g와 MTF(공간 주파수별 응답)는 별도 저장 | 다조명 동일 시편 https://doi.org/10.1016/j.dib.2024.110164 ; 실제 조명 장비 및 설정 표 https://link.springer.com/article/10.1007/s11263-026-02743-0 |
| 영상 외관 | 배경/결함 평균 μb,μd[DN], 배경 산포 σb[DN], 포화율, 그림자, 영상 텍스처 | 선형화된 원시영상의 독립 기준 ROI에서 산출; 질감과 조명 반사 변화를 구분 | 반사·질감·가림·조명 이동 사례 https://link.springer.com/article/10.1007/s11263-026-02743-0 |
| 알고리즘 | s, τ[동일 점수 단위], 분할 문턱, 객체 연결, 최소 면적[px²], 후처리 버전 | 임계값 전 응답 및 후보 좌표, 스캔·중복 제거 규칙 저장 | 강교 사례 §2–3 https://publications.tno.nl/publication/34641752/nP9wyy/kompanets-2023-probability.pdf |
| 감사 계측 | a_ref[µm], u_ref[µm], reference_id, 독립 정답 위치, 감사 확률 q | 동일 검사기 자신의 판정을 정답에 포함하지 않음; 음성까지 확률 추출 | FDA 지침 §4 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; Kohn https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| 처리능력 | A[mm²], t_acq,t_review,t_maint[s], 큐 대기[s], 생산량[개] | 측정이 실제 점유한 자원, 완료 시각, 재검사 및 정비 시작/종료, 계획 대비 가동 이력 | 구조물 상태와 관측 행동 분리 https://doi.org/10.1016/j.strusafe.2021.102140 ; https://doi.org/10.1016/j.ress.2022.108683 |

여기서 실제 결함 폭의 영상 샘플링 수는 w/g (px), 영상 대비의 간단한 입력은 CNR=|μd−μb|/σb (무차원, σb>0)로 정의할 수 있다. 이는 본 설계의 특징량 정의이며 특정 장비에서 CNR만으로 POD를 보장한다는 주장과 다르다. 조도 수치가 같아도 조명의 방향, 반사 조건, 노출, 센서 응답이 다르면 해당 영상 특징은 달라질 수 있다는 실험적 근거는 Blair의 Fig. 5 및 MVTec AD 2의 §3.3–3.5이다. https://doi.org/10.1016/j.dib.2024.110164 ; https://doi.org/10.1007/s11263-026-02743-0

### 1.2 다중 조명 계측의 교훈 — 관측 기회를 무작정 복제하지 않는다

[확립된 이상화] Photometric stereo의 단순한 Lambertian 관측식을 빌리면

$$
I_k=\rho E_k\max(0,\mathbf n^\top\mathbf l_k)+\epsilon_k.
$$

I_k는 선형화된 채널 신호[DN], E_k는 보정한 조명 강도(예: 상대 강도 무차원), ρ는 그 단위 선택에 맞는 반사/카메라 응답 계수[DN], n과 l_k는 표면 법선과 조명 방향의 단위벡터, ε_k는 잔차[DN]. 이 식은 여기서 사용한 이상적 축약 표현이지 금속, 박막, 반투명재의 정확한 BRDF 모델이 아니다. Blair et al. (2024) §3–6은 조명·반사 가정 위반, 초점 깊이, 정합 및 가상 렌더링 한계를 명시한다. https://doi.org/10.1016/j.dib.2024.110164 ; 공개 원문 https://pure.strath.ac.uk/ws/portalfiles/portal/187107427/Blair-etal-DB-2023-Photometric-stereo-data-for-the-validation-of-a-structural-health-monitoring-test-rig.pdf

[권고] 동일 결함의 여러 조명은 반복적인 독립 양성 표본이 아니다. 결함별 외관 난이도 η_j를 고정하고, 광원과 검사기 상태에 의해 변하는 점수/지적을 관측한다. 다중 시야의 최종 미검출확률은 조건부 독립이 검증된 경우에만

$$
P(\mathrm{miss\ all})=\mathbb E_{\eta_j}\left[\prod_{k=1}^{K}(1-p_{jk}(\eta_j))\right].
$$

K는 획득 기회 수, p_jk는 j번 결함의 k번째 시야에서 조건부 검출확률, η는 공유 난이도(무차원 랜덤효과). 일반적으로 한 개의 marginal POD를 그대로 곱하지 않는다. 재촬영·조명 추가에 따른 시간 및 실제 가시영역 증가도 기록한다. 근거가 되는 동일 장면 조명 실험은 https://doi.org/10.1007/s11263-026-02743-0 이고 위 식은 본 연구의 조건부 독립 가정에서 유도한 식이다.

## 2. (b) 지배식: POD에서 관측 커널 및 위험 제약으로

### 2.1 계층 오차포함 모형 — 실험과 가상 결과를 같은 데이터로 착각하지 않기

Kim, Pintar, Obaton, Fox, Tarr, Donmez (2021), NDT & E International 119, 102416. 적층제조 lack-of-fusion 형상의 모의 시편을 독립 광학 측정으로 계측하고 XCT 응답을 연결했다. 실측과 다른 위치/방향의 가상 실험을 계층 베이지안 모형에 결합했다. 원문 Eq. (1)–(2), Tables 1–4, Figs. 6–7: https://doi.org/10.1016/j.ndteint.2021.102416 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931109

[확립: 해당 연구의 모형] 실측 계층을 기호만 정리하면

$$
\hat a_{ij}\sim\mathrm{NB}(\lambda_{ij},\phi),\quad
\log\lambda_{ij}=\beta_0+\beta_1\log a_i+\beta_2(\log a_i)^2+\gamma_i T_j,
$$

$$
\gamma_i\sim N(\mu_\gamma,\sigma_\gamma^2),\qquad
\log a_i\sim N(\log\tilde a_i,(u_i/\tilde a_i)^2).
$$

a_i는 잠재 참 체적, tilde a_i는 광학 기준 체적, u_i는 표준불확도(모두 mm³; 수치의 로그는 1 mm³ 기준), hat a_ij는 XCT 응답 voxel 개수, λ_ij는 평균 voxel 개수, φ>0는 과산포 모수(NB 분산 λ+λ²/φ), T_j는 −1,0,+1로 스케일한 영상 국소 문턱, β·γ는 해당 단위 및 로그 변환의 회귀계수. 별도 결정 기준 V_c[voxel]에 대해 POD=P(hat a>V_c)로 계산한다. 원문이 사용하는 로그 기준값 분포는 상대 불확도에 대한 근사이며 다른 측정 모델을 자동 정당화하지 않는다.

[권고: TAKT 축약형] 이 연구를 카메라 모델에 적용할 때 XCT의 voxel 카운트 계수를 복사하지 않고, 다음과 같이 실측 참조 오차와 물리/계측/개입을 분리한다.

$$
\begin{aligned}
a_{\mathrm{ref},j}&=a_j+b_{\mathrm{ref}}+\epsilon_{\mathrm{ref},j},\\
\mu_{jkt}&=\alpha_c+\beta_c\log(a_j/a_*)+
\boldsymbol\theta_c^\top\mathbf x_{jkt}+b_{\mathrm{device},t}+b_{\mathrm{lot}}+\eta_j,\\
s_{jkt}&=\mu_{jkt}+\sigma_c(\mathbf x_{jkt})\epsilon_{jkt},\\
p_{jkt}&=P(s_{jkt}>\tau_t\mid a_j,c,\mathbf x_{jkt},z_t).
\end{aligned}
$$

a_*=1 µm 등 사전 고정한 기준 단위(크기 특징의 정의에 맞춤), a_j와 a_ref, b_ref 및 ε_ref는 길이[µm]; s, μ, σ, τ 및 절편/랜덤효과는 같은 score 단위; x는 기준값으로 정규화한 조명, 해상도, 텍스처, 방향, 속도 특징 벡터, z_t는 검사기 상태; β,θ는 정규화된 입력에 대한 점수 단위 계수. ε_jkt는 표준화된 오차. 정규잔차가 적합하면 p=1−Φ((τ−μ)/σ), 그렇지 않으면 경험적 CDF 또는 Bernoulli GLMM을 쓴다. 크기 불확도가 크면 p를 기준 계측 자료에 대한 a_j의 조건부 분포로 적분한다. 한 방향의 반사나 결함 유형별 변화는 상호작용 또는 도메인 분리로 표현한다. x의 영상 특징은 실제 검사에 제공되거나 별도로 생성되어야 하며, 불량 마스크를 정답으로 미리 알려주는 방식으로 생성해서는 안 된다.

가상 데이터 s_sim에 대해서는 s_real=s_sim+δ(x)+ε로 별도의 모델 불일치 δ를 추정하는 것이 본 연구의 권고이다. 실측과 가상 결과의 독립 표본수와 불확도, 공통 교정 및 별도 holdout 여부를 기록한다. 동일한 모델로 만든 synthetic truth를 실물 정확도의 증거로 승격시키지 않는다. 근거: Kim et al.의 계층 모델 및 Blair et al.의 실물/가상 두 검증 경로 https://doi.org/10.1016/j.ndteint.2021.102416 ; https://doi.org/10.1016/j.dib.2024.110164

### 2.2 의료영상의 위치 검출 지표에서 면적당 지적률로

Ma, Li, Feng, Fan, Liu (2024), Journal of Imaging Informatics in Medicine 37, 196–208, TiCNet. 공개된 Table 3은 같은 검출기에서 threshold가 바뀔 때 크기별 민감도와 scan당 FP가 달라지는 것을 보여준다. https://doi.org/10.1007/s10278-023-00904-y ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10976926/

[확립된 정의를 응용] 진짜 결함 클래스 c의 검사된 결함 집합 I_c를 위치·정합 기준으로 매칭하고 y_j=1(hit) 또는 0(miss)로 둔다. 같은 영상의 여러 지적이 하나의 실제 결함을 찾아냈다고 반복 집계하지 않는다.

$$
POD_c(\tau)=\frac{\sum_{j\in I_c}y_j(\tau)}{n_c},\quad
FNR_c(\tau)=1-POD_c(\tau),\quad n_c=|I_c|.
$$

n_c[결함 수]가 0이면 NA. 미검사·가림은 노출 성공의 분모에서 제외하되 생산물 전체 escape 평가에서는 별도로 포함한다. 위치 hit/클래스 정확도/규격 판정을 분리한다.

$$
\lambda_{FA}(\tau)=\frac{\sum_r F_r(\tau)}{\sum_r A_{0r}}
\quad[\mathrm{calls/mm^2}].
$$

F_r는 r번째 노출에서 기준 정상 영역의 unmatched call 수[건], A_0r은 독립 확인한 유효 정상 표면 노출 면적[mm²]. 전체 면적 또는 이미지 수와 혼동하지 않는다. 의료 분야의 FP/scan은 노출 단위가 scan이며 이 수치가 제조 면적률로 변환되는 것은 아니다. 근거: TiCNet Table 3 및 기존 T105의 면적 모델 https://pmc.ncbi.nlm.nih.gov/articles/PMC10976926/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T105/webgpt.md

[조건부 확장] 정상 표면에서 검출 후보 점의 기본 밀도를 κ_z[candidates/mm²], 배경 후보 점수 CDF를 G_0(s|z)라 하면, 고정 후보 집합을 점수로 독립 thinning 하는 모형에서는

$$
\lambda_{FA}(\tau,z)=\kappa_z[1-G_0(\tau|z)],\qquad
F_r\sim\mathrm{Poisson}(A_{0r}\lambda_{FA}).
$$

정상 배경의 구역/lot/기기 상태별 변동이 크면 감마 혼합 포아송(NB)을 우선 검토한다. μ=Aλ, Var(F)=μ+μ²/φ_FA로 놓고 φ_FA는 정상 ROI의 반복 계수로 추정한다. 이 식은 기존 T105 면적률에 threshold-dependent point process를 결합한 제안이다. 실제 후보 생성이나 NMS가 threshold에 의존한다면 κ 고정 가정이 실패하므로 전체 검출 파이프라인을 임계값별 실행해 직접 보정해야 한다. 고정 픽셀 집합을 분류한 false-positive pixel rate는 지적 건수/면적과 다르다. 방법 근거 및 반례: Kim et al.의 과산포 계수 모형 https://doi.org/10.1016/j.ndteint.2021.102416 ; Kompanets et al.의 허위 분할 문제 https://doi.org/10.1002/cepa.2585

### 2.3 의료 진단과 경제학의 선택적 관측 — 정답이 없는 음성은 음성으로 확정하지 않기

FDA의 진단검사 통계 지침(2007, 오래된 방법론의 공식 근거)과 Michael A. Kohn (2022), Journal of Clinical Epidemiology 145, 179–182는 불완전한 기준검사와 양성 위주의 검사 의뢰에서 verification bias가 생기는 문제를 다룬다. 기준검사가 전수 불가능하면 양성과 음성의 확률 표본에 적용하고 표본율 차이를 보정한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://pubmed.ncbi.nlm.nih.gov/35124189/

[도출/권고] 참조 계측을 받은 확률 q_i=P(R_i=1|사전 정의된 표본층), R_i∈{0,1}; 제품 i의 기준 클래스 결함 수 N_ic, 실제 매칭 hit 수 H_ic를 관측했다고 할 때

$$
\widehat{POD}_c^{IPW}=
\frac{\sum_{i:R_i=1}H_{ic}/q_i}{\sum_{i:R_i=1}N_{ic}/q_i},\qquad
\widehat\lambda_{FA}^{IPW}=
\frac{\sum_{i:R_i=1}F_i/q_i}{\sum_{i:R_i=1}A_{0i}/q_i}.
$$

이는 포함확률이 알려진 확률표본에서 총계의 역확률 가중 후 비율을 만드는 제안이다. 유한 표본 비율 자체가 정확히 불편하다고 주장하지 않는다. q_i>0, 정상/불량과 감사 계층의 관계가 설계상 통제되어야 하고 제품 단위 군집과 층화 표본분산을 반영한다. 검사 계획의 선택확률과 감사 선택확률은 다른 변수다. 감사하지 않는 음성의 q=0이면 그 영역의 미검출률은 식별되지 않는다. 확인 오류나 독립 기준의 누락까지 있는 경우 추가 불확도 분석이 필요하다.

합성 예(실험값 아님): 100개 검사양성 제품을 전수 감사하고 900개 검사음성 제품 중 무작위 90개(포함확률 0.1)를 감사했다. 양성에서 실제 결함 제품 80개, 감사 음성에서 실제 결함 제품 9개라면, 제품 단위 감도는 단순 확인 자료 80/(80+9)=89.9%가 아니라 가중 총계 추정 80/(80+90)=47.1%이다. 이는 같은 검사기의 성능이 달라진 것이 아니라 분모가 보정된 것이다. 이 예는 한 제품의 이진 진실을 대상으로 했으며 여러 결함의 위치 POD와 혼용하지 않는다. 방법의 근거는 위 FDA/Kohn 자료, 수치는 본 보고서의 구성 예다.

실제 TAKT에는 audit_probability, audit_stratum, audit_selection_reason, reference_outcome, reference_uncertainty, observation_only/physical_action 플래그를 저장한다. 감사와 생산 개입을 구분한다. 독립 정답 없음은 unknown이지 0 defects가 아니다.

## 3. (c) 실제 발표 수치, 계수의 이전 한계

### 3.1 강교 자동 균열검사 — 허위 지적이 POD를 끌어올리는 실증

Kompanets, Leonetti, Duits, Maljaars, Snijder (2023), ce/papers 6(3–4), 814–824, DOI https://doi.org/10.1002/cepa.2585 ; 원문 https://publications.tno.nl/publication/34641752/nP9wyy/kompanets-2023-probability.pdf

원문 §2–4의 관측 조건: 교량 검사자가 촬영한 사진에서 학습/평가용 데이터를 골랐다. 대다수 원본 해상도 4608×3456 px; 촬영거리는 육안 추정 1 m 미만~10 m; 신경망 입력은 512×512 px 패치, 분할 문턱 0.5; POD 분석에 균열 사진 100장. 응답의 산포가 균열 길이에 따라 달라져 일정 분산 신호응답 회귀 대신 hit/miss 로지스틱을 채택했다. 실제 현장 UAV 검사나 반도체 검사 환경의 검증 자료는 아니다.

| 원문 Table 1, Fig. 7 | a50 [mm] | a90 [mm] | a90/95 [mm] |
|---|---:|---:|---:|
| 자동검사, 허위 분할 영향 포함 | 33.2 | 182.8 | 427.9 |
| 자동검사, 허위 분할 영향 제외 | 78.9 | 427.9 | 1254.5 |

a50, a90은 추정 POD가 각각 0.5, 0.9인 크기이며 a90/95는 하측 신뢰한계와 0.9의 교점(95% 신뢰수준). 원문이 보고한 값이지 TAKT 목표가 아니다. 두 POD의 차이는 100 mm 균열에서 거의 25%p에 이른다고 저자가 설명한다. 허위 분할이 포함된 hit를 독립적으로 매칭하지 않으면 성능을 과대평가할 수 있다는 직접적인 교량 분야 사례다.

[계수 재구성: 출판 표에서 계산한 근사, 출판 저자의 원계수와 구별] 원문 Eq. (3)을 자연로그와 a*=1 mm 기준으로 쓰면 logit p=θ0+θ1 ln(a/a*). a50과 a90으로부터

$$
\theta_1=\ln(9)/\ln(a_{90}/a_{50}),\qquad
\theta_0=-\theta_1\ln(a_{50}/a_*).
$$

| 조건 | θ0 (무차원) | θ1 (무차원) |
|---|---:|---:|
| 허위 분할 포함 | 약 −4.51 | 약 1.29 |
| 허위 분할 제외 | 약 −5.68 | 약 1.30 |

반올림된 표 값에서 유도했으므로 계수 공분산이나 원 논문의 최대우도 계산을 재현한 결과는 아니다. 해당 두 시나리오의 계수 범위는 대략 θ0 −5.68~−4.51, θ1 1.29~1.30이나, 이를 모든 결함/카메라의 prior로 해석하면 안 된다. 기준 길이와 log base가 바뀌면 절편/기울기의 의미도 변한다. 이 연구의 FPR은 정상 검사 기회 기반 이항 상한(Eq. 6)이며 면적당 지적률은 not found. 개별 참 치수의 독립 계측 불확도 및 100장 전체의 원시 짝 표 공개 위치도 not found. 출처는 동일 원문 Table 1, Eq. 3,6 및 §4.

### 3.2 적층제조 XCT — 측정 불확도와 영상 문턱의 정량 사례

Kim et al. (2021), 원문 Table 1,2,4 및 Eq. 1: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931109

| 조건 | 실제 연구 값 |
|---|---|
| XCT 물체면 voxel 크기 | 18.7 µm |
| 획득 시간 | 시편당 약 60 min |
| 국소 영상 contrast 문턱 Th1/Th2/Th3 | 4185 / 5580 / 6975 (원문의 영상 강도 단위) |
| 가상 실험 직사각 결함 | 길이 1 mm, 폭 0.005–1 mm, 깊이 0.04 mm; 위치/회전 조건을 변화 |
| 반복 측정 | 명목 폭 40,90,900 µm에 대해 반복 |

Table 4의 일부 실제 기준값과 응답(명목 가공 폭은 참 체적과 동일하지 않음):

| 명목 폭 [µm] | 참조 체적 [mm³] | 표준불확도 [mm³] | Th1 [voxel] | Th2 | Th3 |
|---:|---:|---:|---:|---:|---:|
| 40 | 0.0005780 | 0.00007119 | 226 | 131 | 85 |
| 40 반복 | 0.0005780 | 0.00007119 | 240 | 138 | 78 |
| 50 | 0.005032 | 0.0003382 | 1975 | 1556 | 1196 |
| 900 | 0.1401 | 0.004587 | 31823 | 26790 | 23343 |

위 표로부터 직접 계산한 40 µm 시편의 상대 참조 표준불확도는 약 12.3%, 900 µm 시편은 약 3.27%이다. 문턱 조정만으로 같은 결함의 voxel 응답이 달라짐을 확인할 수 있다. 원 논문의 신호응답 계층 및 Fig. 6의 POD를 참고하되 voxel 응답의 계수를 광학 표면 검사에 이전하지 않는다. 원시 XCT 이미지·광학 표면 사진 전체를 함께 제공하는 공개 아카이브는 이번 조사에서 not found. 표의 수치와 불확도는 해당 NIST 실험의 공개 원문에서 확인했고 원문 PDF 화면 렌더 요청은 실패했으므로 추출된 원문 텍스트 기준이다.

### 3.3 의료 CT — 작은 결함과 엄격한 문턱의 상충

Ma et al. (2024) TiCNet, Table 3, LUNA16의 ALL 모델 값 일부: https://pmc.ncbi.nlm.nih.gov/articles/PMC10976926/ ; https://doi.org/10.1007/s10278-023-00904-y

| th | 3–10 mm 민감도 | 10–20 mm 민감도 | >20 mm 민감도 | 전체 민감도 | FP/scan |
|---:|---:|---:|---:|---:|---:|
| 0.1 | 96.69% | 97.84% | 100% | 97.05% | 16.09 |
| 0.5 | 95.14% | 96.97% | 100% | 95.70% | 4.09 |
| 0.7 | 86.85% | 93.94% | 100% | 88.79% | 0.54 |

이는 CT 결절 탐지 연구의 이산 operating points이며 카메라 조도·해상도에 대한 계수가 아니다. LUNA16 데이터 https://luna16.grand-challenge.org/ 는 의료 영상이며 표면 AOI의 독립 물리 치수 기준이 아니다. 같은 scan 내 다수 결절의 의존성, 참조 판독 오류, 임상적 중요도 차이 때문에 이 민감도를 일반 표면 결함에 복사하지 않는다. 이전할 것은 클래스별 제약과 threshold sweep 평가 방법뿐이다.

### 3.4 2025–2026 ML의 진전 — 조명 이동, 작은 결함, 외관이 복잡한 정상 표면

Heckler-Kram, Neudeck, Scheler, König, Steger (2026), International Journal of Computer Vision 134, article 175 (2025 preprint). 원문 §3–4, Tables 1,3,5–9: https://link.springer.com/article/10.1007/s11263-026-02743-0 ; https://arxiv.org/abs/2503.21622

MVTec AD 2는 8개 물체 범주의 고해상도 8,004장 영상과 범주별 최소 네 가지 조명 조건을 제시한다. Table 7에서 MSFlow의 AU-PRO_0.05는 정규 조명 TEST_priv 24.3%에서 혼합 조명 TEST_priv,mix 11.9%로 떨어졌다(−12.4%p). RD는 해당 지표에서 1.4%p 하락으로 더 작은 차이를 보였다. Table 1의 기존 벤치마크에서 90% 이상인 방법들도 AD 2에서는 AU-PRO_0.30 최고 58.7%였다. AU-PRO는 픽셀 false-positive rate를 독립변수로 하는 영역별 평균 겹침 곡선의 면적이며 임계값별 결함 검출확률 또는 면적당 FP 개수와 동치가 아니다. 특히 0.05와 0.30 적분 구간의 값을 직접 비교하면 안 된다. 이러한 실험에서 학습 조건과 다른 조명으로 외관이 변할 때 성능 이동을 별도로 시험하는 것이 중요하다는 근거를 얻는다.

[권고] 현재 공개 벤치마크의 점수 하락을 우리 카메라의 drift coefficient로 복사하지 말고 동일 물리 표면/여러 조명 쌍을 사용해 x·z의 영향을 검증한다. 알고리즘의 threshold-independent 지표만으로 현장 운영점을 결정하지 않는다(원문 §4.3.2). 물리 조명 변화와 노출시간이 함께 바뀐 조건은 복합 개입으로 표시하고 조도만의 인과 효과라고 하지 않는다.

### 3.5 운용 한계와 계수 채택 수준

| 필요한 값 | 현 상태 | 운용 범위 밖에서 처리 |
|---|---|---|
| 길이별 logistic 계수 | 강교 사례의 두 근사값 있음, AOI 실측 보편값 not found | 재질·표면·기기·크기 정의가 바뀌면 외삽 금지 |
| 조도 lx에 대한 민감도 기울기, MTF별 변화, 텍스처별 계수 | 이웃 연구에서 대상 AOI로 이전할 수 있는 수치 not found | 미교정 광학 조건에 OOD 표시 |
| 정상 표면 calls/mm² 및 과산포 | 대상 AOI의 독립 정상 면적과 건수의 공개 짝 not found | 면적 변환 없는 영상 FP를 가져오지 않음 |
| 기준 치수의 측정 오차 | XCT Table 4는 해당 광학 기준 체적 불확도 공개 | 다른 광학/표면/길이 단위 불확도에 복사 금지 |
| 장비 drift/정비 복구분포와 정비 소요시간 | 대상 장비 실측 not found | 회복률을 상수 100%로 고정하지 않음 |
| 조명·결함·기기의 상호작용 | MVTec AD 2와 토목 다조명 실험에서 차이 확인 | 훈련에 없던 조명/재료에는 보수적 보류 또는 추가 계측 |

근거: https://doi.org/10.1002/cepa.2585 ; https://doi.org/10.1016/j.ndteint.2021.102416 ; https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2024.110164. 특히 표면 반사/가림/시야 제한, 초점 깊이, 위치 정합 실패, 영상에서 보이지 않는 결함, 심한 분포 이동은 해당 조건을 직접 검증해야 한다. 모든 크기에서 크기 증가에 따라 POD가 단조 증가한다는 가정도 클래스·외관·기기가 고정되거나 그 조건을 검증했을 때만 허용한다.

## 4. (d) 공개 자료의 증거 등급 — 새 자료 중심

### 4.1 토목 photometric stereo 실물-가상 비교: 독립 계측에 가장 가까운 신규 후보

Jennifer Blair, Bruce Stephen, Blair Brown, Stephen McArthur, David Gorman, Alistair Forbes, Claire Pottier, Jack McAlorum, Hamish Dow, Marcus Perry (2024), Data in Brief 53, 110164. 논문 https://doi.org/10.1016/j.dib.2024.110164 ; 원문 PDF https://pure.strath.ac.uk/ws/portalfiles/portal/187107427/Blair-etal-DB-2023-Photometric-stereo-data-for-the-validation-of-a-structural-health-monitoring-test-rig.pdf ; 데이터(2023-10-10 공개) https://doi.org/10.15129/b571ee22-1d37-484d-b2fb-5496e5d4315e ; 저장소 https://pureportal.strath.ac.uk/en/datasets/photometric-stereo-data-for-the-validation-of-a-structural-health/

| 요청 자료 | 존재와 위치 |
|---|---|
| 실제 표면 영상 | IntrasystemComparison.zip (19.5 GB), 논문 §2.2 PHOTOMETRIC STEREO – REAL / PSr IMAGES, 원시 jpg와 메타데이터 |
| 독립 형상 | §4.1 Hexagon Absolute Arm 7-Axis + AS1 laser scanner로 취득한 CMM 메쉬(.stl), 동일 비교 아카이브 및 VertexCoordinates.zip(4.39 GB) |
| 계측 반복 | Table 1 CMM: damaged slab 2회/2 방향, sphere 7회(숙련 6, 비숙련 1); Table 2 영상: damaged slab 2회/2 방향, 빈 배경과 자 표준 포함 |
| 조명 | Fig. 5, §4.2의 방향 및 각도 제어; 그림의 예시 고도 10°,30°,50°,70° |
| 가상 결함 치수 | Fig. 6의 가상 slab gap 0.5,1,2 cm; ExperimentVirtualisation.zip(5.13 GB)의 Blender 모델·렌더. 실제 치수 측정과 분리 |
| 면적·결함 클래스 정답 | 실제 개별 결함 ID/클래스/독립 폭 라벨 표 및 정상면적 not found; CMM 메쉬에서 별도 독립 라벨링 필요 |
| 불확도 | 실물 반복 자료와 비교 방법은 공개; 개별 참조 결함 폭의 추적 가능한 표준/확대불확도와 공분산 원시 표 not found |
| 사용권 | 저장소의 파일은 CC BY 4.0로 표시 |

중요: 이는 “독립 3D 형상과 영상”을 연결할 수 있는 자료이지 이미 모든 결함의 정밀 치수와 독립 분류가 주어진 완성 POD 데이터셋이 아니다. 실제 시편 9개, 가상 객체 12개로 서로 다른 자료이며 같은 메쉬의 수많은 정점은 독립 결함 수가 아니다. 논문의 §6은 확산반사 위주 실제 재질, 초점 깊이, 정합, 렌더링 물리의 제약을 명시한다. 실제 금속/웨이퍼에 직접 이전하지 않는다. 대형 파일은 다운로드/실행하지 않았다.

### 4.2 최신 이미지 벤치마크 및 보완 데이터

| 자료, 저자/연도/매체 | 공개 자료의 위치와 사용 범위 | 독립 metrology 판단 |
|---|---|---|
| MVTec AD 2, Heckler-Kram et al., IJCV 2026 | https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; 정규/혼합 조명, TESTpub 마스크, TESTpriv 및 TESTpriv,mix 비공개 정답의 평가 https://benchmark.mvtec.com/ ; 원문 Tables 3,5,6,7 | 픽셀 라벨은 존재; 개별 물리 치수, 독립 계측 u_ref 및 면적률 원시표 not found. CC BY-NC-SA 4.0, 상업적 이용 불가라는 공식 안내에 유의. |
| Blair et al. 2024 CMM-영상 | 앞 절, https://doi.org/10.15129/b571ee22-1d37-484d-b2fb-5496e5d4315e | 실제 독립 기하 참조 있음. 결함별 크기 불확도·라벨 표는 not found. |
| Kim et al. 2021 XCT | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931109 Table 4, Fig. 6–7 | 참조 체적과 표준불확도 및 신호 응답 공개; 전체 라벨 표면 사진 not found. |
| PaveDistress, Data in Brief 2024, 111111 | https://doi.org/10.1016/j.dib.2024.111111 ; 실제 도로 노면 영상의 크랙/보수/포트홀 분류. 3854×2065 px, 차량 라인스캔, 한 영상 약 3.9×2.1 m의 공간 범위라는 자료 설명 https://pmc.ncbi.nlm.nih.gov/articles/PMC11615528/ | 물리 피복 범위는 면적 계산의 후보이나 개별 결함 크기의 독립 계측 u_ref, 정상면적의 독립 감사 not found. 저자명 및 원시 파일 개별 위치는 접근 제한으로 이 조사에서 확인하지 못함. |
| DefectAtlas-20, Buettner, Fischer-Brandies, Pasold, Eisentraut, Data in Brief 2026, 113215 | https://doi.org/10.1016/j.dib.2026.113215 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13571519/ ; 13,233장, 10개 재료의 유무 손상 조합, 이미지 라벨 및 CSV 취득 메타데이터, 논문 Specifications Table 및 Limitations | 저자가 물리 크기·위치 마스크가 없음을 명시. 재료별 외관 이동용이지 POD 계수용 아님. |

**요청 (d)의 모든 조건(공개 사진 + 독립 metrology에 의해 치수가 확인된 개별 결함 라벨 + 계측 불확도 + 정상 영역 면적 + 임계값과 지적/미검출)을 한꺼번에 충족하는 신규 데이터: not found.** 여러 논문의 자료를 합쳐 실제 동일 시편이었던 것처럼 취급하지 않는다. CMM/광학 기준 실험과 ML 마스크 시험을 독립적인 검증 게이트로 두는 것이 합리적이다.

## 5. OR·제어·경제학: 검사기의 건강 상태는 제품 상태와 다르다

### 5.1 POMDP로 관측과 실제 상태를 분리

Morato, Papakonstantinou, Andriotis, Nielsen, Rigo (2022), Structural Safety 94, 102140은 구조물 열화의 동적 베이지안 네트워크와 POMDP를 결합하고 수치 사례에서 휴리스틱과 비교한다. https://doi.org/10.1016/j.strusafe.2021.102140 ; 공개 저자 원고 https://arxiv.org/abs/2009.04547
Andriotis, Papakonstantinou (2021), Reliability Engineering & System Safety 212, 107551은 제약과 불완전 관측에서 검사·정비를 다루는 다중 에이전트 DRL 접근을 제안한다. https://doi.org/10.1016/j.ress.2021.107551
Guo, Liang (2022), Reliability Engineering & System Safety 226, 108683은 주기적 검사의 자원 낭비 문제에서 예측적 검사 시점 선택을 연구한다. https://doi.org/10.1016/j.ress.2022.108683
이들은 구조물과 일반 다중상태 시스템의 연구이며 TAKT에서 동일 비용절감이나 최적 정책을 보장하지 않는다.

[권고] 소형 상태공간부터 시작한다. x_t=(제품군 불량 발생 상태, 검사기 상태, 생산기 상태, 정비 잔여시간, 큐 상태). 행동 u_t는 검사 계획/threshold/광학 조건 변경, 독립 감사, 검사기 정비, 생산기 정비, 계속 운전. 숨은 검사기 상태는 예컨대 정상/드리프트/열화/정비중의 이산 상태(상태 수는 설계 제안)와 연속 상태를 필요에 따라 결합한다. 정비는 소요시간이 있고 효과는 상태 전이 확률로 표현한다.

$$
b_{t+1}(x')=
\frac{O(o_{t+1}|x',u_t)\sum_x P(x'|x,u_t)b_t(x)}
{\sum_{\tilde x}O(o_{t+1}|\tilde x,u_t)\sum_x P(\tilde x|x,u_t)b_t(x)}.
$$

b는 현재 이력에 따른 숨은 상태 확률(합 1); P는 상태 전이확률, O는 관측 우도. 이 식은 u_t가 다음 상태 및 다음 관측에 영향을 주는 POMDP 표기다. 결함 POD와 정상 표면 지적률은 O의 성분이지 생산 불량 발생 확률 P와 동일하지 않다. 기준 참조품의 통과/실패와 교정 잔차는 검사기 상태의 별도 관측이다. 독립 정보가 없으면 생산기 불량과 검사기 drift가 관측률만으로 식별되지 않을 수 있다. 예를 들어 제품당 이진 검사 양성률은 prevalence π, sensitivity p, FPR f에 대해 πp+(1−π)f라는 전체확률 식이다. 하나의 수치로 세 변수를 일반적으로 결정할 수 없다. 따라서 AMS에 높은 양성률만 보고 생산기를 정비하게 해서는 안 된다.

### 5.2 비용 및 생산능력: 정비의 이익은 정보가치와 실제 수율 변화에서 계산

다음 식은 위 OR 연구의 비용최적화 사고를 TAKT에 전용한 제안이며 해당 논문에서 측정한 공장 단가가 아니다.

$$
J^\pi=\mathbb E^\pi\left[\sum_{t=0}^{H-1}
(C_{\mathrm{inspect},t}+C_{\mathrm{review},t}+C_{\mathrm{maint},t}
+C_{\mathrm{escape},t}+C_{\mathrm{scrap},t}+C_{\mathrm{delay},t})
+C_{\mathrm{terminal}}\right].
$$

H는 유한 틱 수, C는 비용[원 또는 동일 비용단위/틱], terminal은 남은 backlog/미판정 제품의 사전 선언한 잔존 손실이다. 검사기와 생산기의 자원 점유/대기/완료를 별도로 기록하고, 정비 중 점유 자원의 처리율을 0으로 둔다. 병렬 라인이 있다면 그 라인 전체의 생산량이 항상 0이 되지는 않는다. 예를 들어 동일 외생 이력에서 정비/미정비의 완료 양품수 차이 ΔG=G_no_maint−G_maint [개/기간]를 결과로 관측한다. 이 값은 수율 개선도 포함할 수 있어 항상 양수가 아니다. 지연/유출/스크랩이 이미 장부에 반영된 경우 동일 손실을 기회비용 항으로 이중 청구하지 않는다.

[권고] 제한된 계산 예산에서는 작은 belief 상태의 one-step 또는 짧은 rollout을 쓰고 검증된 완전 시뮬레이션을 후보 평가에 활용한다. 정보가치의 1회 결정 근사는

$$
VOI(m)=\min_u\mathbb E[L(x,u)|b]-
\mathbb E_{o|b,m}\left[\min_u\mathbb E[L(x,u)|b,m,o]\right]
$$

m은 추가 기준 검사/조명 선택과 같은 정보 행동, L은 같은 미래 시점까지의 조건부 손실[비용]. 순 정보가치는 VOI−C_m−C_capacity(m), 단 정보 행동이 제품 상태를 변화시키면 이 식만으로 평가하지 않고 상태전이를 포함한다. 검사 결과가 결정을 바꾸지 않는다면 측정의 총 가치가 비용보다 낮을 수 있다. 실제 두 정책의 성능은 동등한 외생 제품·수요 이력, 랜덤 스트림과 고정 비용 장부에서 비교하고 불확도를 제시한다. 방법 근거: Morato 및 Guo/Liang의 불완전 관측 정비/검사 선택 문제 https://doi.org/10.1016/j.strusafe.2021.102140 ; https://doi.org/10.1016/j.ress.2022.108683

[조건부] POMDP 최적 정책은 상태전이/관측/비용이 적절하고 계산이 가능할 때의 결과다. 실제 공장에서는 lot·장비·수요의 결합 및 정비의 시간 점유가 존재한다. 논문의 최적 정책, DRL의 절감률, 구조물 손상 속도, 정비비를 복사하지 않는다. 실제 AOI 정비 개입 및 생산능력 손실과 독립 flaw metrology를 동시에 제공하는 공개 시계열: not found.

## 6. 최근 통계·ML: 임계값 선택 자체가 실험이다

Angelopoulos, Bates, Candès, Jordan, Lei (2025), Annals of Applied Statistics 19(2), 1641–1662, Learn then Test (LTT; 2021 최초 preprint)는 기존 ML 모델의 위험 제한을 위한 calibration 문제를 다중가설검정으로 다룬다. https://doi.org/10.1214/24-AOAS1998 ; https://arxiv.org/abs/2110.01052 ; 재현 코드 https://github.com/aangelopoulos/ltt/tree/revision
Almeida, Bravo, Bono, Bizarro, Figueiredo (2025), COPA/PMLR 266, 133–152는 동일 분포 가정에 대한 문제를 다루어 covariate shift에서 가중 calibration을 연구한다. https://proceedings.mlr.press/v266/almeida25a.html

[확립/조건부] 여러 임계값 후보를 찾은 뒤 가장 좋아 보이는 결과만 보고하면 그 선택에 따른 오류를 고려해야 한다. LTT의 접근은 위험 한계에 대한 가설을 검정해 허용 후보 집합을 구성한다. 미래 대상과 calibration 자료의 교환가능성/표본 가정, loss 정의 및 검정의 유효성이 필요하며 특정 제품·결함 크기의 모든 개별 확률을 보장하는 것은 아니다. Covariate shift 방법은 라벨 조건부 관계가 그대로라는 등 필요한 가정 및 가중치 추정이 중요하다. 새로운 광원 때문에 관측 조건부 관계까지 바뀌는 경우를 단순 중요도 가중으로 해결했다고 주장하면 안 된다.

[권고: 보수적인 간단 구현] 임계값 후보 M개와 위험 제약 K개를 사전에 선언한다. 예: 결함 클래스별 누락률 상한 ε_c, 기준 정상 노출면적당 허위 지적 한계 Λ, 처리시간 상한. 모든 위험의 유효한 단측 상한 U_mk를 사용한다. 독립 Bernoulli 단위의 누락률에 대한 단순 예로

$$
U_{mc}=\min(1,\bar\ell_{mc}+\sqrt{\log(MK/\alpha)/(2n_c)}).
$$

ℓ=1−y∈[0,1], n_c는 독립 검증 단위 수, α는 허용 familywise 오류확률, U와 ε는 무차원. 이는 Hoeffding과 union bound로 본 보고서에서 유도한 보수적 예시이지 LTT 논문의 알고리즘 그대로가 아니다. 위험항의 단측 검정/상한이 유효할 때 각 상한이 M×K개를 함께 고려하도록 설계한다. 면적당 지적 수는 범위 제한 없는 계수이므로 위 Bernoulli 상한을 무단 적용하지 않는다. 사전 정한 독립 Poisson 노출 또는 충분한 군집 자료에 적합한 count 모델과 단측 상한, 필요시 제품별 고정 면적에서 제한된 리뷰 사건을 별도 loss로 사용한다.

허용 후보 집합에서 비용/처리량을 비교하고 어느 후보도 제약을 충족한다고 입증되지 않으면 보류한다. 그 뒤 새 holdout에서 frozen 정책을 시험한다. 같은 데이터로 후보를 계속 추가하고 신뢰수준만 붙이면 보장이 성립하지 않는다. 위험 한계의 실제 수치·상업적 비용함수는 현장 계약에서 설정해야 하므로 not found.

## 7. (e) 독립 홀드아웃 검증 — 공개 사례 두 가지와 현장 개입의 계약

### 7.1 H-adj-1: Blair의 손상 slab 전체를 가린 물리 표면 검증

근거: Tables 1–2, Fig. 2, Fig. 5 및 §4–6, https://doi.org/10.1016/j.dib.2024.110164 ; 데이터 https://doi.org/10.15129/b571ee22-1d37-484d-b2fb-5496e5d4315e

이것은 실행 가능한 검증 후보 프로토콜이지 수행 결과가 아니다. 이번 조사에서 원시 파일과 결과를 실행하지 않았다.

| 항목 | 사전 계약(제안) |
|---|---|
| Calibration | 손상 slab을 제외한 실물 시편, 별도 참조 교정과 가상 채널 자료를 사용한다. 실물과 가상의 파라미터를 분리하고 CMM 좌표 정합 방법, 길이 단위, 시야 포함 규칙을 먼저 고정. |
| Holdout | damaged slab 전체(두 방향/두 측정) 및 그에 대응하는 이미지. CMM 메쉬는 독립 평가자에게만 보이며 고정된 기준 ROI의 결함 형상·폭·정합 불확도를 추출한다. |
| 입력 이력 | 아카이브의 실제 순서에 따른 시편 방향, 높이, 광원 방향/고도, 촬영 설정, 영상, 명시적 시야. 문서의 10°,30°,50°,70°는 예시이며 slab의 실제 파일을 읽고 입력을 확정한다. 실제 타임스탬프가 없으면 순서 인덱스만 사용하고 임의의 초 단위 이력을 만들지 않는다. |
| 예측 관측 | 고정 detector의 CMM 좌표계 내 결함 위치와 크기별 p_j, 정상 ROI의 예상 F, photometric stereo 표면 재구성. 이미지가 입력인 검출기 자체의 보정에는 기준 mesh label을 노출하지 않는다. |
| 독립 결과 | CMM 기준 메쉬 및 별도 독립 라벨, 고정 detector의 원시 결과. 동일한 물체를 다른 방향에서 봤다는 이유로 독립 시편 수를 두 배로 하지 않는다. |
| 오차 | 정합 후 표면 높이 RMSE [mm], 기준 결함 폭 오차 [mm], 검출 hit/miss 및 평균 calibration 오차 [%p], 가능하면 정상 면적률 오차 [calls/mm²]. |
| 보류 조건 | 독립 폭 불확도와 정상면적 및 라벨을 확보 못하면 해당 POD/FA 검증은 not found/inconclusive. 형상 벤치마크만 수행 가능. |

형상 비교에서 고정 기준 위치 x_m과 높이 참값 z_ref,m을 사용한다.

$$
RMSE_z=\sqrt{\sum_{m=1}^{n_z}(\hat z_m-z_{\mathrm{ref},m})^2/n_z}\ [mm].
$$

n_z는 사전 정의된 대응 위치 수(독립 시편 수 아님), z 및 hat z는 같은 표면 좌표계의 높이. CMM/photometric stereo의 가려진 영역을 제외하는 규칙도 고정한다. 실제 독립 폭과 정합 오차에 대한 허용차를 확보하기 전에는 절대 치수 합격 선언 금지. 원문 Table 1/2 및 자료 경로 확인까지 수행했으며 원시 대용량 데이터는 미실행이다.

### 7.2 H-adj-2: MVTec AD 2 조명 이동의 동결 시험

근거: Heckler-Kram et al. (2026) §3.2–3.5, Table 6–9, https://doi.org/10.1007/s11263-026-02743-0 ; 데이터/공식 평가 https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://benchmark.mvtec.com/

| 항목 | 사전 계약(제안) |
|---|---|
| 입력 | 정상 조명의 학습·validation 자료, TESTpub의 사전 선택한 calibration 그룹; Sheet Metal의 두 ring light와 노출 설정은 Table 6을 기준으로 기록. 물리적으로 같은 장면은 한 그룹으로 유지. |
| 봉인 | 알고리즘 hash, threshold, 최소 연결 영역, 위치 매칭 기준, risk limit, 입력 파일 hash. 공식 private set을 반복 튜닝에 쓰지 않는다. |
| Holdout | 공식 TESTpriv 및 TESTpriv,mix; 같은 장면의 조명 조건 이동을 비교하는 설계. 비공개 ground truth는 공식 서버로만 평가 가능. |
| 예측 관측 | 정상/이상 영상에서 이상 영역의 score, segmentation AU-PRO 및 고정 threshold 결과, regular→mixed 성능 변화. 공개 라벨 부분에서 별도로 픽셀 영역별 매칭 검사 가능. |
| 오차 | AU-PRO_0.05 차이 [%p], 선택한 threshold에서 영역 hit 비율 차이 [%p], 정상 영상당 unmatched calls [건/영상] (공개 라벨과 detector 결과가 있을 때만). |
| 금지 | AU-PRO를 물리 POD로 등치하거나 mm²당 지적률을 데이터셋 공식 score에서 임의 역산하지 않는다. 공식 private 서버가 제공하지 않는 객체단위 결과는 not found. |

논문의 Table 7 수치는 이미 공개되었으므로 이 보고서가 새 블라인드 결과를 확보했다고 주장하지 않는다. 대회 서버 제출 및 raw data 처리 미실행. 이 검증은 조명 이동·성능 지표의 gate이지 물리 치수 POD와 정비효과의 독립 검증이 아니다. 비상업용 라이선스의 제한도 확인한다.

### 7.3 H-adj-3: 현장 표면검사의 독립 기준 및 정비 개입

권고하는 실제 채택 게이트. 요인실험과 선택적 감사의 근거: https://doi.org/10.1016/j.dib.2024.110164 ; https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://doi.org/10.1016/j.strusafe.2021.102140

동일 기준품과 실제 생산 lot에 대한 검사 계획은 다음 팔로 분리한다. A: 현재 검사 설정과 무정비 기준; B: 동일 raw score의 threshold 변경(물리 개입 없음); C: 조명/노출 등 획득 변화; D: 검사기 정비 및 재교정; E: 생산기 정비(제품 결함 발생 변화). 현장 안전과 불량 유출 제한을 우선하고 정비 미실시 대조가 허용되지 않으면 동등 검사기·시간 블록 또는 병렬 기준품 실험으로 대체한다. 정비를 무작위 배치할 수 없는 경우 단순 전후 차이를 인과 효과로 확정하지 않는다.

시계열 입력: (time_s, specimen_id, lot_id, defect reference, uncertainty, A_scan, reference_A0, illumination geometry/strength, g, exposure, focus, speed, threshold, scanner_id, maintenance type, action_start/end, queue, available capacity, audit q). 출력: 클래스별 검출/누락 및 유출, 면적당 허위 지적, 재검사 소요시간, 독립 측정 결함률, 완료 양품수, 처리 비용. 개입 전후 실제 제품 불량률과 기준품 검사 응답을 별도 채널로 측정한다. 기존 제품 이력과 독립 감사 라벨이 없는 상태에서 단순 비교를 검증으로 선언하지 않는다.

### 7.4 수치 판정 계약은 결과 공개 전 정한다

검출 예측과 실제 관측에 대해 다음 오차를 사전 고정한다.

$$
e_c=100(\overline p_c-\overline y_c)\ [\%p],\quad
e_\lambda=\frac{\sum_r A_{0r}\lambda_r-\sum_r F_r}{\sum_r A_{0r}}\ [\mathrm{calls/mm^2}],
$$

$$
e_T=\widehat T-T_{\rm ref}\ [s],\qquad
e_G=\widehat G-G_{\rm ref}\ [\mathrm{pieces}].
$$

평균의 분모는 독립 검사된 클래스 c 결함 수, F_r는 정상 ROI unmatched 건수, A_0r은 해당 노출면적. T는 사전 정의한 작업/정비 점유시간, G는 동일 기간 완료 양품수. 같은 시편의 반복과 같은 lot의 상관을 반영한다. 감사 확률이 불균등하면 §2.3의 가중 총계와 군집분산을 사용한다.

허용차 선정(모두 설계 절차):

- 결함 클래스의 허용 추가 유출건수 B_c[건/기간]와 예상 검사대상 결함수 N_c[건/기간]에서 δ_c≤100 B_c/N_c [%p]를 역산한다. 예시로 N_c=100, B_c=2라면 2%p이나 현장 규격이 아니라 계산 예다.
- 정상면적당 지적 오차 δ_λ=B_FA/A_period; B_FA는 허용 추가 허위 지적[건/기간], A_period는 정상 노출면적[mm²/기간]. 측정/리뷰 비용과 안전 제약을 동시 고려한다.
- δ_a[mm]는 제품 규격의 의사결정 허용폭으로 먼저 설정하고 기준 불확도가 이를 구분하기에 충분한지 평가한다. 기준 계측 오차를 뒤늦게 발견했다고 허용폭을 완화하지 않는다.
- δ_T,δ_G는 예정된 생산능력/납기 계약과 정비 예산에서 결정한다. 시험 결과를 보고 허용차를 조정하지 않는다.
- 사전에 정한 신뢰수준의 오차구간 전체가 허용폭 안에 있을 때 통과, 완전히 밖이면 실패, 교차하면 판정 보류. 다수 클래스·threshold 시험은 §6의 동시 위험 제약 적용. 관측에서 실제 불량 유출 위험이 한계를 넘으면 평균 비용이 개선되어도 안전/품질 위반으로 처리한다.

독립 측정에 필요한 표본 수는 각 클래스·조명 블록, 원하는 precision과 군집 정도에 따라 계획한다. 표본이 없는 경우 not found/NA; 불확실하다고 높은 POD를 기본값으로 설정하지 않는다. 위 식들은 본 보고서의 검증 계약 정의와 계산이다. 방법 근거: https://doi.org/10.1214/24-AOAS1998 ; https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://doi.org/10.1016/j.ndteint.2021.102416

## 8. 통합 및 라이브러리의 채택 단계

[권고] 기존 SurfaceInspectionPOD 구조에 다음 네 가지 기능을 덧붙인다.

| 기능 | 등록할 증거 및 불변조건 |
|---|---|
| ObservationKernel | 실제 결함·기기 상태·조명·계획의 조건부 관측; reference_size/u_ref, model covariance, 영역별 정상 후보 및 클래스별 POD. 같은 물리 결함과 동일 장면 ID 보존. |
| ReferenceAudit | 검사 음성·미검사 구역의 확률 표본; audit q, independent_method, reference_version, coordinate transformation, metrology uncertainty, 라벨 미확인 상태. |
| InterventionHistory | 대상(제품/생산기/검사기), action/condition ID, 물리 변화 여부, 시작/종료, 점유 자원, 기준품 관측, 독립 상태 검증, pre/post lot. |
| RiskAndCapacityContract | 고정 τ 후보, 클래스별 위험 상한, calls/mm² 한계, 신뢰수준, heldout group/hash, 다운타임/양품/비용 장부. 정책에는 참값 비노출. |

시뮬레이터는 검사 완료/부분 노출 이벤트에 따라 한 번씩 검사 결과를 생성하고 틱 분할이나 중복 스캔으로 물리 결함 수가 바뀌지 않게 한다. 동일 제품/결함 ID의 반복 검사 난이도와 장비 상태는 저장 및 복원 시 유지한다. 정비 시작과 종료 사이의 자원 점유는 물리적 시간을 사용한다. 합성 자료에서 truth와 관측을 분리하는 테스트가 성공해도 실측 적합성 검증과는 별도 상태다. 공통 물리 엔진에는 상태·단위·좌표·검증 스키마를 맡기고 이미지 특징 및 관측 커널은 공정 어댑터로 구현하는 것을 제안한다.

채택 단계:
- adopted-method 후보: 클래스별 조건부 POD, 정상 면적률, 계측 오차포함 회귀, 위험 제약, 독립 감사, 관측과 물리 상태의 분리.
- benchmark-only: 강교 Table 1, XCT Table 4, TiCNet Table 3, MVTec AD 2 Table 7. 수치 이전 금지.
- candidate-data: Blair CMM/영상, MVTec AD 2 이동 시험. 라이선스·정합·불확도 검토.
- calibration-pending: 실제 AOI의 조명·해상도·텍스처·문턱·기기 열화 계수, 오검출 밀도, 정비 복구분포.
- independent-validation-pending: 위 H-adj-1~3의 봉인된 실행과 실측 합격 판정은 not found/미실행.

조사 한계: 일반 웹 검색과 논문·공식 데이터 저장소의 접근 가능한 원문으로 조사했다. NIST/Blair/Kompanets PDF의 screenshot 호출은 캐시 오류였으며 접근 가능한 원문 텍스트, 표 및 그림 설명을 읽었다. 의료 PMC 일부와 Elsevier 일부는 접근 제한이 있어 원문 검색 인덱스/출판사 및 공개 원고로 확인했고 해당 제한은 명시했다. 대용량 원본 이미지 및 메쉬 아카이브를 내려받아 재분석하지 않았고, 본 연구에서 제안한 holdout 예측을 실제로 실행하지 않았다. 보편 계수·산업용 면적당 FA·현장 정비 개입의 실제 복구 분포를 확인하지 못했다. 계수 재구성은 공개 표의 반올림된 크기에서 수학적으로 계산한 근사이며 원계수와 공분산은 확인하지 못했다. 조사자가 선택한 기호·상태분해·감사 설계·검증 사례·위험 제약은 설계 권고이며 사용자가 확정한 생산 규격이 아니다.

## 9. 최종 표 — 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| ID | 이웃 분야에서 가져올 변경 (가져오지 않을 것) | 근거 원문 URL |
|---|---|---|
| A01 | 실제 치수의 불확도와 장비·lot·시편 효과를 포함하는 계층 관측 모형. XCT 체적 계수는 복사 금지. | https://doi.org/10.1016/j.ndteint.2021.102416 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931109 |
| A02 | 허위 지적이 실제 결함의 hit로 집계되지 않도록 독립 위치 매칭. 강교의 물리 크기는 벤치마크만. | https://doi.org/10.1002/cepa.2585 ; https://publications.tno.nl/publication/34641752/nP9wyy/kompanets-2023-probability.pdf |
| A03 | 임계값별 클래스·크기 민감도와 정상 면적당 지적률의 전선. CT scan당 FP는 면적률로 복사 금지. | https://doi.org/10.1007/s10278-023-00904-y ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10976926/ |
| A04 | 검사 음성에도 알려진 확률로 독립 기준검사, 역확률 가중. 미확인 제품은 정상으로 판정하지 않음. | https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda |
| A05 | 다중 조명과 독립 CMM 참조의 실제/가상 두 경로 검증. 가상 치수의 정확성을 실측 정확도로 대체 금지. | https://doi.org/10.1016/j.dib.2024.110164 ; https://doi.org/10.15129/b571ee22-1d37-484d-b2fb-5496e5d4315e |
| A06 | 조명 이동의 그룹 단위 별도 holdout 및 고정 운영 threshold. AU-PRO를 POD로 해석 금지. | https://doi.org/10.1007/s11263-026-02743-0 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 |
| A07 | 여러 운영점에 대한 다중 위험 제약과 사전 통과 계약. 대상 분포와 다른 교정자료에 대한 보장 무단 주장 금지. | https://doi.org/10.1214/24-AOAS1998 ; https://proceedings.mlr.press/v266/almeida25a.html |
| A08 | POMDP 관측과 생산 상태 전이 분리, 검사·정비 자원 점유 및 순 정보가치. 인프라 정비 계수/절감률 복사 금지. | https://doi.org/10.1016/j.strusafe.2021.102140 ; https://doi.org/10.1016/j.ress.2021.107551 ; https://doi.org/10.1016/j.ress.2022.108683 |
| A09 | 신규 자료는 물리 metrology·외관 이동·검출 계수 검증을 별개로 등록. 모든 요구를 갖춘 공개 AOI 자료 및 실측 통과 결과 not found. | https://doi.org/10.15129/b571ee22-1d37-484d-b2fb-5496e5d4315e ; https://doi.org/10.1016/j.ndteint.2021.102416 ; https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2026.113215 |
