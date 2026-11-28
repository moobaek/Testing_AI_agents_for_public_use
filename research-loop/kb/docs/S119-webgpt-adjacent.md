---
id: S119-webgpt-adjacent
question_id: S119
domain: semiconductor-processes
source: webgpt-adjacent
title: 웨이퍼 프로빙의 접촉 불량과 재검 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_PROBE 행의 공정 모델·실측 연결 한계
---
# S119 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 간헐 접촉에 의한 웨이퍼 프로브 가성 불량 — 인접 분야의 측정·진단·의사결정과 2021–2026년 동향

조사일: 2026-11-29. 대상: 전공정 완료 후 다이싱 전 wafer sort/probe, 후속 조립 및 최종 전기 시험과 연결되는 이산시간 제조 시뮬레이터. 기존 일반 조사 원문을 GitHub master에서 확인하였다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S119/webgpt.md (읽은 blob SHA: 1a6b84e04a8b68bee3faf8c6545468566d60cdde). 기존 원문의 Holm 저항식, 두 상태 HMM, 웨이퍼 실측 표, TD 계수 정의, 기준 검증안을 다시 조사하여 나열하지 않는다. 이번에는 그 모형이 인접 산업의 방법론을 받아 무엇을 달리해야 하는지에 집중한다.

**근거 표기**: [확립] 수학적 정의·명시된 가정 아래의 정리 또는 표준 범위, [실측] 특정 실험의 관측, [관행] 해당 분야의 운영·검증 지침, [연구] 논문이 제안하거나 시뮬레이션으로 평가한 방법, [미확정] 인과·외삽·계수의 검증이 불충분, [제안] 본 프로젝트를 위한 설계/유도, not found = 이번 공개 검색 및 접근 범위에서 발견하지 못함(부존재 증명 아님). 문헌에서 빌린 방법은 웨이퍼 인증 규정이 아니며, 수치 예시에는 명시적으로 출처 또는 합성 가정을 표시한다. 별도 요청 없이 선택한 모델 단계와 검증 계약은 연구자 제안이며 승인된 제품 규격이 아니다.

## 0. 결론: 두 상태 접촉 모델은 유지하되, 네 가지 검증 축을 추가한다

| 인접 문제 | 이웃 분야의 해결 방식 | TAKT에 추가할 것 | 직접 전용 금지 |
|---|---|---|---|
| 항공 전장·산업용 커넥터의 간헐 단선 | 시간 지속 조건을 갖춘 이벤트 검출, 온도·진동·이력 계측 | TD 내부 단선 관측 창/대역폭과 실제 검출률 | 커넥터의 단선 저항·진동 허용치 |
| 반복 진단검사 | 조건부 의존성과 불완전 참조 모델, 무작위 검증 표본 | 독립 다이 참조 + PASS 감사 + 재검 상관 추정 | 임상 민감도·특이도 수치 |
| 공정제어 및 신뢰성 | 정상/고장 혼합분포, 시간 의존적 관측, 상태 추정 | 공용 site 상태와 열화 상태, 지속시간 기반 경보 | 무조건적인 딥러닝 모델 및 다른 설비 전이율 |
| 운영연구·보건경제 | 부분관측 의사결정 및 추가 검사의 가치 | 재접촉·다른 site·청소·보류의 기대 손실과 안전 제약 | 교량/배터리/환자 비용, 무한수평선 최적 정책 |
| 통계적 ML | 별도 보정 집합에서 위험 통제 | 출하 보류 영역, 다중 정책 비교, OOD 시 기권 | 개별 die 무오류 보장, 분포이탈 자동 보장 |

근거(각 행 순서): IEC 60512-2-5 https://webstore.iec.ch/en/publication/2368 ; Ni 외 2021 https://doi.org/10.1177/1687814021998829 ; Fanshawe 외 2024 https://doi.org/10.1186/s41512-024-00175-3 ; Asaadi 외 2022 https://doi.org/10.1016/j.jprocont.2022.04.002 ; Deep 외 2023 https://www.sciencedirect.com/science/article/abs/pii/S0377221723003867 ; Guo·Liang 2022 https://doi.org/10.1016/j.ress.2022.108683 ; Xie 외 2022 https://doi.org/10.1177/0272989X221089268 ; Angelopoulos 외 2024 https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

**채택 판정** [제안]: 최초 버전의 TD 단위 G/B 모델에 검출기 모델, 조건부 의존성 및 참조 감사, 관측과 행동의 구분을 반드시 붙인다. 두 번째 단계에서 필요성이 데이터로 입증되면 TD 내부의 빠른 이벤트 또는 비가역 wear 상태를 추가한다. 재검 최적화는 계수 적합 및 독립 검증과 분리한다. 2021–2026년 연구는 이 구조와 검증 설계의 근거를 강화하지만, 생산 웨이퍼의 정량 가성 불량률을 대신 제공하지 않는다. 요청한 반복 TD 원시행, 독립 최종 다이 라벨, 기기 불확도를 모두 갖춘 공개 웨이퍼 자료: **not found**. 따라서 아직 물리 정확도 검증 완료로 승격할 수 없다.

## 1. (a) 공정 경계: 항공·전기 커넥터가 알려주는 '고장이 있었는가'와 '검출되었는가'의 분리

### 1.1 재현불가 고장의 교훈

[확립/표준 범위] IEC 60512-2-5:2003 Test 2e는 지정된 동적 조건에서 전기기계 접점의 접촉 교란을 검출하는 시험법이다. 이는 단순히 정지 상태에서 평균 저항을 읽는 것과 구분된다. 공식 범위: https://webstore.iec.ch/en/publication/2368 . [관행/사례] 2019년 한국항공운항학회지의 백플레인 항전장비 연구는 온도·진동 가속시험과 래칭 연속성 시험기를 이용하여 간헐결함 검출 요구도를 개발했다. https://www.jksaa.org/archive/view_article?pid=jksaa-27-3-15 . 오래된 출처는 새로운 연구의 기준점으로만 사용한다.

[연구] Shi, He, Wang, 2021, Measurement 173, 108653은 충격시험에서 발생한 커넥터의 간헐 단선 파형에서 저항 RMS 편차를 특징으로 삼고 FFT/LSTM을 이용하여 느슨함의 심각도를 평가했다. 해당 학술 출판사 초록 범위를 확인했으며 원시 파형과 독립 라벨 표는 확보하지 못했다. https://doi.org/10.1016/j.measurement.2020.108653 . Cheng 외, 2024, Proceedings of the Institution of Mechanical Engineers Part G: Journal of Aerospace Engineering 238(11), 1068–1081은 충격으로 유발한 접속부 결함에서 짧은 아크 파형 특징을 사용해 원인 분류를 연구했다. 원문 초록에서 납땜·핀 연결·전선 연결·마모 커넥터의 구별을 확인했으나 전체 원시 데이터와 보정 오차는 not found. https://doi.org/10.1177/09544100241253317 .

[제안] 이 결과의 전용 대상은 검출 경계와 인과 진단 방법이다. 웨이퍼에는 활선 분리나 아크를 의도적으로 만들지 않는다. 검사 전원/패드/프로브의 안전 승인 범위에서만 known resistor, known open, 전기적 fault emulator 또는 검증된 reference coupon으로 검출기 응답을 측정한다. 항공 장비의 지상 재현 실패처럼, wafer 재검 PASS는 앞선 FAIL이 프로브 때문에 발생했다는 충분조건이 아니다. 실제 다이 자체의 온도 의존 결함이나 간헐 결함 가능성이 있다(위 연구의 유추이며 wafer 내 빈도는 not found).

### 1.2 공통 엔진용 측정 데이터 계약 — 기존 S119에 추가할 필드

기존 원문의 CRES/OD/척온도/TD 및 재검 카운터를 유지한다. 아래 표의 정의·구현은 이번 제안이다. 전기 이벤트를 감지하는 IEC 시험 범위 및 Ni 외의 독립적인 힘/저항 실험을 참고하였다.

| 층 | 물리량/키 | 어떻게 관측하는가 | 왜 기존의 평균값 외에 필요한가 / 출처 |
|---|---|---|---|
| 전기 접촉 | R(t) [Ω], V(t) [V], I(t) [A], sense_boundary, compliance | 기준 저항/short/open 교정 후, 접촉면을 포함한 진단 경로의 파형. 리드 및 coupon 기여 명시. | 전류와 실제 전압 제한을 보존. https://webstore.iec.ch/en/publication/2368 ; https://doi.org/10.1177/1687814021998829 |
| 검출기 | sample_interval [s], aperture [s], bandwidth [Hz], filter, threshold [Ω 또는 V], latch, min_duration [s] | known pulse 폭/진폭을 변화시켜 검출 여부와 지연을 측정; 파형과 ATE 시험 시각을 동기화. | 평균 CRES가 같아도 단선 지속시간이 다른 조건 구분. https://webstore.iec.ch/en/publication/2368 ; https://doi.org/10.1016/j.measurement.2020.108653 |
| 기계적 접촉 | 실제 OD o [µm], F [N], z_zero [µm], 접촉 접근 속도 [µm/s], dwell [s] | encoder/힘 센서 독립 교정, 동일 landing과 lift/recontact의 시각 차이를 구분. OD는 팁 접촉 후 수직 변위이며 커넥터 닫힘 변위와 동일하지 않음. | 기계 입력을 ATE FAIL률에 맞춰 역산하지 않는다. https://doi.org/10.1177/1687814021998829 ; https://doi.org/10.3390/electronics12112469 |
| 열 환경 | T_set,T_chuck,T_wafer [°C], dT/dt [K/s], soak [s], 위치 | 실제 척/독립 wafer 온도 센서로 동기화하고 상승·하강 구분. | 같은 온도라도 이력 차이를 검증할 수 있게 한다. https://doi.org/10.1109/HLM51652.2025.11278243 |
| 행동 이력 | card/site/pin/TD ID, die ID, attempt ID, action, reason, elapsed [s] | 동일 landing 전기 반복, lift/recontact, 다른 site/card, 청소를 별개 action으로 저장. | 각 action은 다른 정보량·비용·상태 변화를 갖는다. https://doi.org/10.1186/s41512-024-00175-3 ; https://doi.org/10.1016/j.ress.2022.108683 |
| 판정/참조 | P/F/invalid, D* ∈ {good,bad,unknown}, reference_method, uncertainty, audit inclusion probability π | 최초 검사에서 PASS인 die도 무작위 감사, 별도 경로에서 참조 판정; 실제 손상 확인. | 확인 표본 선택 편향과 자기참조 제거. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda |
| 열화/상태 | n_since_clean [TD], n_lifetime [TD], wear proxy [지표별 단위], clean epoch | 스크럽/팁 표면·힘/저항 표준 구조 등 검증 가능한 proxy를 독립 저장. | 회복 가능한 오염과 비가역 마모 분리. https://doi.org/10.1177/1687814021998829 ; https://doi.org/10.3390/electronics12112469 |

제품 간 연결에서 wafer-probe disposition은 다이의 관측값이다. 조립 후 final test에는 조립 결함이 들어갈 수 있으므로 최종 PASS/FAIL을 그대로 wafer 단계의 진실로 소급하지 않는 것을 전제로 한다. [제안] final test와의 비교는 동일 die genealogy와 동일 검출 대상에 대한 독립 확인, 그리고 중간 공정의 상태변화가 구별될 때만 허용한다. 참조 판정과 검사 대상의 독립성에 대한 권위 지침: FDA 2007, 위 URL.

## 2. (b) 지배식: 접촉 이벤트, 반복 검사 의존성, 참조 판정

### 2.1 빠른 이벤트와 느린 TD 상태는 다른 시간축이다

[제안/정의] 기존 두 상태 TD 모형의 C_k ∈ {G,B}는 k번째 실제 touchdown에서의 상태다. 그 상태에서 시험 구간 W=[t_start,t_end] 안에 임계저항을 넘는 연속 구간 J_j가 발생한다고 가정한다.

$$
B(t)=\mathbf1\{R(t)>R_{\rm th}\},\qquad
d_j=|J_j|,\qquad
N_\tau(W)=\sum_{J_j\subseteq W}\mathbf1\{d_j\ge\tau\}.
$$

R_th [Ω]은 제품의 측정 경로 기준, d_j, τ [s]는 실제 단선/교란 지속시간 및 승인 검출 조건, N_τ [건/시험창]. 경계에서 잘린 이벤트는 사전에 정의한 관측 규칙에 따라 검열 처리한다. IEC의 동적 접촉 교란 시험에서 차용한 정의이며 wafer 수치 기준은 아니다. https://webstore.iec.ch/en/publication/2368 .

실제 기기 검출 확률 g(d,A,u) = P(latched | 실제 이벤트의 폭 d, 진폭 A, 조건 u)로 둔다. d [s], A [Ω 또는 V], u는 계측 range, aperture, phase, filter 등의 조건이다. 이 확률은 별도 알려진 파형 주입 실험으로 측정해야 한다. 이상적인 순간 샘플링 주기 Δ [s], 이벤트 시작 위상이 균일, 이벤트 하나만 있고 임계값 이상이라는 가정에서는 단순히

$$
g_{\rm ideal}(d)=\min(1,d/\Delta).
$$

이는 주기 내 샘플에 겹치는 위상의 비율을 계산한 대수적 예일 뿐 실제 latch/filter의 공식이 아니다. 예컨대 합성 예에서 d=10 µs, Δ=100 µs이면 0.1이다. 10번에 한 번밖에 보지 못하는 검출기를 가지고 측정된 이벤트 수를 참값이라 부르면 안 된다. 실제 wafer-probe g, τ, 대역폭, 위상 분포: not found. 기기 사양의 단위와 독립 측정법은 §1.2 참조.

[제안] 독립 Poisson 이벤트 수가 평균 λ_evt W_s이고 폭/진폭이 독립이며 검출 평균이 g_bar라고 가정할 때, 시험 중 한 번 이상 감지할 확률은

$$
P(A_{\rm flag}=1\mid C_k,u)=1-\exp[-\lambda_{\rm evt}(C_k,u)W_s\bar g].
$$

λ_evt [s⁻¹], W_s [s], g_bar [무차원], P [무차원]. Poisson thinning 및 zero-count 확률로부터 유도했다. 실제 파형에서 burst, 서로 겹친 이벤트, 긴 연속 단선 또는 주기적인 위상 동기화가 확인되면 이 식은 적용 금지. 이 때 실제 event-duration histogram 또는 semi-Markov duration model을 사용한다. 해당 필요성의 동적 접촉 근거: Ren, Zhang, Lan, 2025, Applied Sciences 15(6), 3328, https://doi.org/10.3390/app15063328 . 연구는 주로 모사이며 웨이퍼의 λ_evt/g를 측정하지 않았다.

이 항은 TD 사이의 G↔B 전이확률이 아니라 TD 내부의 관측 모형이다. 공통 엔진은 필요한 이벤트 시간을 보존하고, 단지 공장 tick 끝에서 저항을 한 번 읽거나 평균화해서 동작을 결정하지 않는다. 해당 세부 이벤트를 독립적으로 보정할 수 없으면 처음에는 TD별 P/F/invalid likelihood만 쓰고 fast-event submodel은 off로 유지한다.

### 2.2 의료 진단검사의 상관식: 2회 검사하면 오류가 제곱되는가?

[연구] Fanshawe, Nicholson, Perera, Oke, 2024, Diagnostic and Prognostic Research 8:8은 여러 순차 검사와 조건부 의존성, 불완전 참조를 분석하는 방법을 정리한다. 특히 OR/AND 조합과 조건부 검사 설계가 다르다는 점을 설명하며 실제 반복 FIT 자료를 예시로 썼다. https://doi.org/10.1186/s41512-024-00175-3 (본문 Combining two index tests, Appendix, Table 2). 이웃 분야의 중요한 추가점은 단순 G/B HMM 적합 여부뿐 아니라 **재검 정책 전체의 정확도가 조건부 상관에 의해 결정된다는 것**이다.

[확립/유도] D=0은 참조 양품, D=1은 참조 불량. Y_j=1이면 j번째 검사 FAIL, 0이면 PASS. 동일 대상·조건의 두 완결 검사에서 f_j=P(Y_j=1|D=0), e_j=P(Y_j=0|D=1) [모두 무차원]. c_G=Cov(Y_1,Y_2|D=0), c_D=Cov(1-Y_1,1-Y_2|D=1) [무차원]. 아래는 두 관측을 모두 할 수 있는 고정 설계 또는 그 반사실적 공동분포에 대한 항등식이다.

$$
P(\mathrm{FF}\mid D=0)=f_1f_2+c_G,\qquad
c_G=\rho_G\sqrt{f_1(1-f_1)f_2(1-f_2)}.
$$

$$
P(\mathrm{PP}\mid D=1)=e_1e_2+c_D,\qquad
P(\mathrm{any\ PASS}\mid D=1)=e_1+e_2-e_1e_2-c_D .
$$

두 번 중 하나라도 PASS이면 release하는 정책의 잔류 false reject는 첫 식, true-bad false pass는 마지막 식이다. 두 번 모두 PASS해야 release하면 true-bad false pass는 P(PP|D=1), 양품 거절률은 f_1+f_2-f_1 f_2-c_G. 실제 최초 FAIL만 재검하는 경우 any-PASS 정책과 수학적으로 같은 최종 판정이 될 수 있으나, 최초 PASS자의 두 번째 결과는 관측되지 않으므로 공동분포를 로그만으로 추정할 수 없다. 상관 계수는 각 Bernoulli 주변확률에 따른 허용 범위 내에서만 가능하고 분산 0이면 상관은 정의되지 않는다.

합성 예(문헌값이 아님): f_1=f_2=0.02, ρ_G=0.5이면 c_G=0.0098, 두 번 실패 확률=0.0102(1.02%). 독립 가정에서는 0.0004(0.04%). 같은 단일 검사 성능에서 25.5배 차이다. 이 계산의 근거는 위 조건부 공분산 정의와 Fanshawe 외 2024 Appendix다. 0.02나 0.5를 실제 웨이퍼 기본값으로 저장하지 않는다.

[연구] Keddie, Baerenbold, Keogh, Bradley, 2023, BMC Medical Research Methodology 23:58은 진단 잠재계층 모형에서 의존구조를 달리한 시뮬레이션과 실제 사례 재분석으로 독립 및 완전 참조 가정의 편향을 비교했다. https://doi.org/10.1186/s12874-023-01873-0 . Okkaoglu, Welton, Jones, 2024, 동 학술지 24:299의 시뮬레이션은 잔차 상관/카이제곱 진단법으로 어떤 검사 쌍이 의존적인지 판별하기 어려울 수 있음을 보여준다. 504 조건 조합에서 각각 1000 데이터셋을 생성했으며 연구에서 사용한 세 검정은 참 의존 쌍을 각각 12.1%, 10.3%, 10.3% 정도 식별했다. 이는 해당 시뮬레이션 설계의 결과이고 모든 진단 검정의 검출력이 아니다. https://doi.org/10.1186/s12874-024-02432-x .

[제안] 같은 site/pin, die, 카드, thermal epoch 내 반복을 모두 독립으로 처리하지 않는다. 별도 site 교차와 독립 reference를 측정 설계에 넣는다. HMM이 설명하고 남은 조건부 잔차 상관을 확인하고, 잔차 검정이 유의하지 않다는 이유만으로 독립 가정을 확정하지 않는다. 제품별 ρ_G,ρ_D 및 반복 관측 의존성: not found.

### 2.3 의료검사 EP12(2023)의 C5–C95 개념으로 판정 경계의 폭을 측정한다

[관행/표준] CLSI EP12, 3판(2023), Budd 외 위원회, Evaluation of Qualitative, Binary Output Examination Performance는 이진 검사의 imprecision 및 C5/C95, 임상 성능, 안정성과 간섭을 다룬다. FDA는 2023-05-29 해당 표준의 인정을 등재했다. 공개 샘플 pp.4 부근의 imprecision 논의, p.19의 표 3·4를 참고(전체 유료 규격 미열람). https://clsi.org/media/2ekp1cp5/ep12ed3e_sample.pdf ; https://www.accessdata.fda.gov/scrIpts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=44491 . 의료기기 적용 범위이며 wafer 품질 규격이 아니다.

[제안/유도] 참조 양품을 고정하고 검증용 직렬 저항 r [Ω]를 독립적으로 변화시켜 특정 continuity test의 실패 확률을 구한다. 승인된 회로 구성이 선형/단조라는 가정에서

$$
P(F\mid r,D=0,u)=\Phi((r-r_{50})/s_r),\quad
r_p=r_{50}+s_r\Phi^{-1}(p).
$$

Φ는 표준정규 CDF, r_50 [Ω]은 50% 실패점, s_r [Ω]은 프로빗 곡선 폭. 그러면

$$
r_{95}-r_5=2\Phi^{-1}(0.95)s_r \simeq 3.2897s_r .
$$

3.2897은 정규 분위수의 대수적 계산이며 산업 계수 범위가 아니다. 이 폭은 정의한 측정 조건에서의 이진 판정 재현성 지표다. 고정 landing 내 전기 반복으로 구한 s_r와 재접촉 포함 s_r는 다를 수 있다. 이 모델을 실제 die의 물리 저항 분포로 오인하지 않는다. 제품 기능 시험이 비단조이면 이 식을 적용하지 않고 조건별 경험 곡선 또는 회로 모델을 쓴다. 해당 제품 r_5,r_95,s_r 및 실제 교정 불확도: not found.

### 2.4 참조 라벨의 부분 검증 편향: 최초 PASS도 감사해야 한다

[권위 지침] FDA 2007, Statistical Guidance on Reporting Results from Studies Evaluating Diagnostic Tests는 평가 중인 검사 결과 자체를 참조 판정에 넣지 말고, 참조가 부재하면 민감도·특이도 대신 일치도를 보고하며, 결과 불일치 사례만 추가 확인하는 방식으로 정확도를 계산해서는 안 된다고 설명한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda . Walter, 2021, Statistics in Medicine 40(22), 4815–4829는 gold standard가 없는 반복검사에서 특정 조건에 따른 잠재계층 식별 가능성을 연구했다. https://doi.org/10.1002/sim.9097 . 이는 모든 3회 재검이 독립 라벨을 대체한다는 의미가 아니다.

[연구] Arifin, Yusof, 2025, PLOS ONE 20(9):e0321440은 MAR 가정에서 부분 검증 편향을 교정하는 scaled inverse probability resampling을 제안하고 모사 및 임상 데이터를 비교했다. 원문 공개 및 코드·자료 링크 확인: https://doi.org/10.1371/journal.pone.0321440 ; https://github.com/wnarifin/sipw_in_pvb . 본 보고서는 그 알고리즘을 그대로 구현한다고 주장하지 않는다.

[제안] 생산 로그의 전체 N die 각각에 대해 A_i=1이면 독립 참조 감사 선택, H_i는 감사 이전에 알려진 층(최초 P/F, site, 제품, 온도 epoch 등), π_i=P(A_i=1|H_i)>0. D_i*는 독립 참조. 승인된 설계에서 각 층의 π_i를 로그에 남기고 무작위 선택한다. 다음은 설계 기반 역확률 가중 비율의 예다.

$$
\widehat f_{\rm final}=
\frac{\sum_{i:A_i=1,D_i^*=0}\pi_i^{-1}\mathbf1\{Y_{i,\rm final}=F\}}
{\sum_{i:A_i=1,D_i^*=0}\pi_i^{-1}},\quad
\widehat e_{\rm final}=
\frac{\sum_{i:A_i=1,D_i^*=1}\pi_i^{-1}\mathbf1\{Y_{i,\rm final}=P\}}
{\sum_{i:A_i=1,D_i^*=1}\pi_i^{-1}}.
$$

두 비율 [무차원]; 각각 참조 양품 및 불량에 대한 추정치. %는 100을, ppm은 10⁶을 곱하되 분모를 바꾸지 않는다. 비율 추정량은 유한 표본에서 일반적으로 정확히 불편하지 않다. 독립 참조가 맞고 π가 정확하며 관측된 H 조건에서 선택이 참 상태에 독립이라는 가정 또는 설계가 필요하다. 일부 층 π=0이면 해당 층은 식별되지 않는다. unknown, invalid, 미검사 및 중간 hold는 따로 보존하고 unknown을 단순 폐기한 전체 모집단 추정에는 별도 누락 가정이 필요하다. site/card/lot 클러스터 단위 분산을 계산한다. 근거: FDA 위 지침, Arifin·Yusof 2025.

[제안] 합성 예: 첫 PASS가 980, FAIL이 20인 1000 die 모집단에서 FAIL 전수 검사와 PASS 10% 무작위 검사 시 π_F=1, π_P=0.1이다. PASS 참조 관측 하나는 추정 총량에서 10 die에 해당한다. PASS를 아예 참조하지 않는 정책에는 escape 분모의 정보를 얻을 방법이 없다. 이 숫자는 실측 비율이 아니다. 실제 audit 비용, 다이 참조 오류율 및 π는 not found.

### 2.5 공정제어: TD 수준과 시간에 따른 관측 편차

[연구] Asaadi, Izadi, Hassanzadeh, Yang, 2022, Journal of Process Control 114, 120–130은 간헐고장이 있는 공정의 경보 성능 평가에 시간변화 혼합모형을 연구했다. https://doi.org/10.1016/j.jprocont.2022.04.002 (출판사 초록/소개). Deep, Zhou, Veeramani, Chen, 2023, European Journal of Operational Research 311(2), 533–544는 time-dependent emission을 이용한 부분관측 유지보수 최적화 및 배터리 데이터 사례를 연구했다. https://www.sciencedirect.com/science/article/abs/pii/S0377221723003867 (초록/서지). 결과의 직접 전용은 금지하되, 관측 모델이 일정하지 않을 수 있다는 문제 설정을 취한다.

[제안] 기존 접촉 상태 C_k에 느린 wear proxy w_k [정규화 무차원]와 관측된 환경 u_k를 추가한다. w는 청소 가능 오염과 동일 변수가 아니다. 필요할 때만

$$
w_{k+1}=\min(1,w_k+\eta\,h(o_k,F_k,T_k,I_k)),
\qquad
P(C_{k+1}=B|C_k,w_k,u_k)=p_{C_k}(w_k,u_k)
$$

를 후보로 둔다. η [정규화 wear/TD], h [무차원]는 독립 마모 지표에 맞춰 정한 응력 함수, w∈[0,1]의 정의도 교정에 포함된다. 청소가 w를 회복시키지 않는다는 가정은 실험으로 검증한다. 카드 교체는 새 w 분포로 초기화. 이 식은 Ni 외 2021의 이력 실험과 Deep 외 2023의 시간의존 관측 구조를 본 과제에 변환한 것으로, 독립 wafer η 및 h: not found. 온도 상승/하강 또는 누적 이력 별 잔차 차이가 없고 held-out 정확도 향상도 없으면 새 상태를 추가하지 않는다.

[제안] 정상/불량 잠재 상태의 지속시간이 기하분포에서 체계적으로 벗어나면 semi-Markov 후보: d≥1 TD일 때 S_B(d)=P(B 지속 길이≥d), q_B(d)=1−S_B(d+1)/S_B(d). 분모 S_B(d)>0인 조건. q_B(d) [무차원/TD]. 청소·교체·관측 종료를 우측 검열 또는 개입으로 분리한다. 이는 생존확률 정의의 대수식이다. 기존의 고정 q라면 S_B(d)=(1−q)^(d−1); q_B(d) 일정. wafer별 S_B 및 열화 파라미터는 not found. 간헐 공정의 mixture 연구 근거: https://doi.org/10.1016/j.jprocont.2022.04.002 .

## 3. (c) 2021–2026 수치 근거와 운전 영역: 전용할 계수와 전용하지 않을 숫자

### 3.1 인접 접촉 실험의 근거 앵커

| 연구·원문 위치 | 재료/시험 조건 | 보고값(단위) | 계수로서의 판정·한계 |
|---|---|---|---|
| Jing Ni, Lidong Han, Jianfeng Pan, Junqiang Zheng, Yu Shi, Zhi Cui, Jun Cai, 2021, Advances in Mechanical Engineering 13(2), 1–12; Table 1, Fig.2(a,b), p.4–5 | 산업용 핀/소켓 반복 삽입 및 인출; 온도 20/40/60°C, 속도 9/18/27 mm/s, 최대 10,000 cycle; 9 그룹×8 접속쌍 | 9 mm/s, 20°C: 저항 0.35→0.51 mΩ; 60°C: 0.34→0.57 mΩ; Kelvin tester 0.1–3 mΩ, 정확도 0.02% full scale | 직접 측정된 저항 이력과 기기 사양. wafer OD·CRES 범위 및 불량확률은 아님. https://doi.org/10.1177/1687814021998829 |
| Baohua Wen, Jun Pan, Ping Qian, Libin Zhang, Wenhua Chen, Jun Zhang, 2023, Electronics 12(11), 2469; Fig.8, Tables 1–4, Eq.32 | 4개 reed 병렬 접촉의 커넥터; 무작위 60 docking contacts; 제조사 closing 0.14–0.18 mm; 진동시험 설계 200 h, ECR 측정 매 1 h, reed 치수와 표면 분석 매 40 h | 초기 ECR 관측 0.3521–0.4763 mΩ. 모델을 이용한 closing 역산 0.141–0.1768 mm. 제조사 초기 기준 0.5 mΩ 미만 | 초기 힘/기하와 저항을 따로 계측해야 하는 이유. 역산 closure는 독립 계측값 아님; four reed의 mΩ를 probe pin의 Ω에 이식 금지. https://doi.org/10.3390/electronics12112469 |
| Xin Lei, Chenzefang Feng, Weishan Lv, Yuqi Zhou, Chuanguo Xiong, Yuhan Gao, Fulong Zhu, 2024, Microelectronics Reliability 162, 115510; Fig.7 시험장치 및 초록 | 고속 커넥터, fretting 마모·진동, 접촉 표면 코팅 | 마모에 따른 힘-변위 이력 변화와 계산·실험 비교; 독립 수치 wear coefficient 원표 not found | 힘/변위 이력 측정 구조만 전용. https://doi.org/10.1016/j.microrel.2024.115510 |
| Libing Ren, Xiaofei Zhang, Xuke Lan, 2025, Applied Sciences 15(6), 3328; Table 1, Figs.10–16 | Greenwood–Williamson 형식의 접촉 동역학을 수치 모사; 대표 a-spot 반경 1.45 µm, N_c=7, plowing radius 10 µm, 진동 변위 16 µm 및 100 Hz | 계산 기준 R_th=0.8 Ω, t_c=10 µs, Δt=0.001 µs; 주파수 100–1000 Hz 모사 | **실측 전이계수 아님**. 보고된 Table 1은 문헌에서 취한 시뮬레이션 설정. 이벤트 횟수·지속시간의 출력 형태만 차용. https://doi.org/10.3390/app15063328 |
| 2025 IEEE 70th Holm Conference on Electrical Contacts, Analysis of Relative Motion and Contact Resistance of an Automotive Electrical Connector by Coupling Vibrations and Temperature; 초록 | 정지 단자 온도 100°C/180°C, 하루 8 h, 6일; 별도 상대운동 측정 100–1000 Hz, 20G, 실온/120°C; 10 A, 16 VDC fretting 조건 | 열 상승·하강 이력 차이와 전류 부하 하의 아크 관련 마모 보고 | 해당 고전류 자동차 접점의 메커니즘을 저전류 wafer probe에 일반화 금지. 저자 전체와 원도표/불확도: not found(이번 공개 초록 확인 범위). https://doi.org/10.1109/HLM51652.2025.11278243 |

Ni 논문의 숫자는 해당 조건에서 접촉 반복에 따른 측정 범위를 제시한 것이다. 온도 20→60°C 구간의 서로 다른 누적 저항 변화는 같은 제품에서도 history를 고려할 필요성을 보여주나, Arrhenius 활성화 에너지를 독립 측정한 결과가 아니다. 끝점 간 차이만으로 활성화 에너지를 fit하지 않는다. Wen의 저항→closing 역산은 입력–출력의 정합성 점검이지 독립 계수 검증의 증명은 아니다. Ren의 Table 1을 실측 계수 테이블로 가져오지 않는 것이 중요하다.

### 3.2 측정 오차와 모델 계수의 구별

[유도] Ni의 저항 측정기가 full-scale 3 mΩ라고 해석하는 경우 정확도 표기 0.02% FS의 산술 환산값은 0.0006 mΩ=0.6 µΩ=6×10⁻⁷ Ω이다. 이것은 **표기된 기기 사양의 조건부 환산**이며 교정성적서의 standard uncertainty도, 접촉 반복 표준편차도 아니다. 실제 full-scale 정의, 정확도 포함 항목, 저항계 전류, 교정 추적성, 시험 중 온도 영향, expanded uncertainty 및 coverage factor: not found. 출처: Ni 외 2021 p.4, https://journals.sagepub.com/doi/pdf/10.1177/1687814021998829 . 해당 정확도를 DUT나 ATE에 전용하지 않는다.

| 새 파라미터 | 차원/의미 | 독립 측정 방법 | 수치 채택 |
|---|---|---|---|
| g(d,A,u), detector latency | 무차원, s | known pulse injection; 검출 누락·잘못된 검출을 별도 계산 | wafer not found |
| λ_evt, duration distribution | s⁻¹, s | 동일 landing 고속 관측 및 검출 편향 평가 | wafer not found |
| η 및 h, S_B(d) | wear/TD, 무차원, 생존확률 | tip 마모, force/OD 및 조건별 실제 상태 추적; 검열/청소 개입 기록 | wafer not found; Ni/Wen 구조만 |
| ρ_G, ρ_D 및 공용 site 분산 | 무차원 또는 저항 분산 Ω² | 참조 라벨 포함 강제 반복 표본 및 교차 site | wafer not found; 임상 값 전용 금지 |
| r50,s_r | Ω | 독립 저항 step과 반복 P/F 경계 | wafer not found; EP12 방법 차용 |
| π_i 및 참조 민감도/특이도 | 무차원 | 무작위 감사 설계 기록, 독립 known-good/known-bad 확인 | 설계값/실측 필요 |
| action 전이/소요시간/비용 | 무차원, s, 비용단위 | 동일 card/제품 조건에서 paired intervention 및 이벤트 계측 | wafer not found |

등록할 출처: Ni/Wen/Ren 및 IEC 위 URL, EP12 https://clsi.org/media/2ekp1cp5/ep12ed3e_sample.pdf ; Fanshawe 2024 https://doi.org/10.1186/s41512-024-00175-3 ; Arifin 2025 https://doi.org/10.1371/journal.pone.0321440 ; Guo 2022 https://doi.org/10.1016/j.ress.2022.108683 .

### 3.3 운전 영역의 종료 조건

[제안] 단순 두 상태/단조 판정/Poisson 후보의 valid_domain에는 카드·팁·패드 조합, 실제 OD와 힘, T_w 및 열 안정화, 계측 전류·전압·대역폭, lifetime TD, 청소 epoch, 시험 규격과 판정 기준, 참조 coverage를 명시한다. 다른 접촉 메커니즘을 일으키는 조건(절연막 파괴, 실제 손상, 큰 self-heating, 비저항성 신호무결성 문제, 고속 burst, 실제 다이의 간헐 결함)은 별도 모델 또는 OOD로 보낸다. 인접 커넥터 조건에서 압력/재료/전류/진동에 따른 접촉 변화를 연구한 사례: https://doi.org/10.3390/electronics12112469 ; https://doi.org/10.1016/j.microrel.2024.115510 ; https://doi.org/10.1109/HLM51652.2025.11278243 . 제품별 승인 경계 수치 및 완전한 직교 조건 실측: not found. 문헌의 특정 온도나 변위를 공정 기본값으로 복사하지 않는다.

## 4. (d) 공개 자료 감사: 무엇을 검증할 수 있고 무엇은 불가능한가

### 4.1 실제 반복 접촉 자료 A — 2021 산업용 커넥터

Ni 외, 위 논문, Table 1(시험 설계), Fig.2(a)(CRES), Fig.2(b)(힘), p.4(계측 사양)에서 반복 삽입의 집계값 및 독립 기계/전기 측정 방법 확인. PDF: https://journals.sagepub.com/doi/pdf/10.1177/1687814021998829 . 시작점/끝점은 §3.1의 본문 보고 수치다. 20°C의 끝점 차이는 0.16 mΩ, 60°C는 0.23 mΩ. 단순 10,000 cycle 끝점 secant는 각각 1.6×10⁻⁸ Ω/cycle과 2.3×10⁻⁸ Ω/cycle(초기 시점을 cycle 0으로 간주한 계산). 중간 변화가 비선형이라 이 값은 순간 wear coefficient가 아니다. 원문 Fig.2는 선택된 시점별 평균 곡선이지 접촉 10,000회의 원시 데이터가 아니다.

독립 최종 제품 양품/불량 라벨: not found. Kelvin 기기 정확도 사양: 있음, 전체 불확도 예산: not found. 개별 시편/접촉 cycle별 raw waveform: not found. 검증 가능한 항목은 특정 커넥터 조건에서의 평균 열화 곡선 하위 검증이며, wafer false-reject 분류가 아니다. 본문과 도표 설명을 확인했고, PDF 스크린샷 호출은 cache miss로 실패했다. 그래프에서 직접 읽은 추가 값을 보고하지 않는다.

### 4.2 실제 커넥터 자료 B — 2023 초기 분포 및 시간 분해 관측 설계

Wen 외 2023, Fig.8의 초기 저항 분포(60 접속쌍) 및 Table 4의 시간별 시험 계획. https://www.mdpi.com/2079-9292/12/11/2469 . 초기 분포 범위는 §3.1 참조. 독립 기계 치수/현미경 측정과 전기 관측을 함께 계획했다는 점이 전용 대상이다. 독립 최종 전기 양품/불량 다이 라벨: not found. 각 contact의 raw table, 판정기의 총 불확도: not found. 논문의 Fig.8 closing 역산을 독립 reference로 사용하지 않는다. 2025 Ren 외 Table 1/Figs.10–16은 시뮬레이션의 검증/비교 자료이지 반복 접촉의 실측 자료가 아니므로 위 두 실험과 분리한다. https://doi.org/10.3390/app15063328 .

### 4.3 진단검사 자료 C — 2024 실제 반복검사와 별도 참조

Fanshawe 외 2024, Table 2, Direct estimation from a sequence of test results, Availability of data and materials. Oxford FIT 코호트는 2017년 3월–2020년 3월의 자료에서 반복 검사 및 병원 기록(검사실·내시경·조직병리)으로 구성된 참조 판정을 사용했다. FIT 양성 기준은 대변 g당 Hb 10 µg 초과. 참조의 오류 가능성을 저자들이 인정한다. 논문의 공개 Table 2에 결과 재현에 필요한 집계가 있으며 patient별 원시 신호나 분석 기기 불확도는 not found. https://link.springer.com/article/10.1186/s41512-024-00175-3 .

| 관측량 | 값 | 분모/주의 |
|---|---:|---|
| 최초 검사에서 참조 양성 중 양성 | 9/10 | 참조 양성 10명 |
| 최초 검사에서 참조 음성 중 양성 | 129/1299 | 참조 음성 1299명 |
| 두 번 모두 음성인 참조 음성 | 1122/1299 | 참조 음성 1299명 |
| 두 번 중 하나라도 양성: 실제 민감도 | 0.900 | 참조 양성 10명, 논문 95% CI 0.596–0.982 |
| 두 번 중 하나라도 양성: 실제 특이도 | 0.864 | 참조 음성 1299명, 논문 95% CI 0.844–0.881 |
| 저자가 계산한 반복검사 조건부 상관 | 0.667 / 0.479 | 참조 양성 / 음성 |
| 두 검사 독립 가정 및 첫 검사 성능 동일 가정의 OR 민감도/특이도 | 0.990 / 0.811 | 계산된 반사실적 값, 실제 측정 아님 |

출처: Fanshawe 외 2024, 위 DOI, Table 2–3 및 해당 절. 이 표는 원문의 수치를 목적에 맞게 재정리했으며 공개 환자 개인 데이터는 아니다. 독립 가정에 비해 실제 반복검사 민감도는 −9.0 pp, 특이도는 +5.3 pp(보고된 소수 반올림 기준, 계산). 참조 양성 수가 작아서 정확한 성능 차이 추정에는 불확실성이 크다. 즉 이 예시는 가성 불량률을 보정하는 자료가 아니라 **반복 의존성을 무시한 성능 계산의 오류를 확인하는 소프트웨어 회귀 테스트 자료**다.

### 4.4 통계 모형·선택 편향 공개 코드 자료 D

Keddie 외 2023, Availability of data and materials: 원 논문의 supplementary data를 사용하고 모사 및 모델 코드 공개. https://doi.org/10.1186/s12874-023-01873-0 ; https://github.com/shk313/Evaluating-sensitivity-and-specificity-from-LCM-a-simulation-study . Arifin·Yusof 2025, Data Availability: https://github.com/wnarifin/sipw_in_pvb , 논문 Tables 1–3 및 Figs.1–2: https://doi.org/10.1371/journal.pone.0321440 . 이 조사에서 공개 위치를 확인했으나 저장소 데이터의 각 파일 및 실행 결과는 별도 검증하지 않았다. 이 코드는 참조 라벨 없는 확률 모델, 부분검증 교정의 구현 검증에 후보가 된다. 실제 wafer의 true-good/true-bad, resistance, TD 이력은 포함한다는 증거 없음.

NASA Open Data Portal의 On-line intermittent connector anomaly detection은 2011년 Ginart 외 논문 PDF를 자료로 제공한다. 2025 포털 갱신일을 새로운 실험 연구 날짜로 간주하면 안 된다. https://data.nasa.gov/dataset/on-line-intermittent-connector-anomaly-detection . 데이터셋 명칭에도 불구하고 포털에 열거된 자원은 논문 PDF다. 원시 파형 테이블: not found. 단순 아카이브의 명칭만으로 검증 자료라고 세지 않는다.

### 4.5 증거 요건 행렬

| 자료 | 반복 접촉/검사 | 독립 최종 라벨 | 기기 불확도 | raw 위치/상태 | 허용 판정 |
|---|---|---|---|---|---|
| Ni 2021 | 실제 mating cycle, 집계 | not found | 저항계 사양 있음, 전체 not found | Fig.2 / Table 1, 개별 raw not found | 열화 곡선 하위모델 |
| Wen 2023 | 접촉 분포와 진동 시험 계획 | not found | 총 uncertainty not found | Fig.8 / Tables 1–4, 개별 raw not found | 기하·저항 보정 설계 |
| Ren 2025 | 모사 | 해당 없음 | 실측 불확도 없음 | Table 1 / Figs.10–16 | 계산 모델 참고 |
| Fanshawe 2024 | 실제 반복 임상 검사 | 별도 composite 참조, 불완전 가능 | 개별 장비 uncertainty not found | Table 2, 집계 공개 | 검사 결합/상관 산술 |
| Keddie 2023 / Arifin 2025 | 모사/임상 진단 분석 | 상황별 불완전/부분 참조 | wafer 해당 없음 | 공개 코드·자료 링크 | 추정기 검증 후보 |
| 모든 요구를 만족한 웨이퍼 repeated TD | not found | not found | not found | not found | 제품 수준 검증 보류 |

원문 URL은 §4.1–4.4 각 행 참조. 본 조사에서 공개되지 않은 자료나 원시 표를 만들어 채우지 않았다.

## 5. (e) held-out 검증: 계수, 모델 구조, 정책의 세 단계 검증을 서로 분리

### 5.1 공개 자료에서 할 수 있는 재현 시험(진정한 blind 시험 아님)

[제안] 공개 자료를 이미 읽었으므로 아래를 사후적으로 held-out 성능이라고 부르지 않는다. 새로운 구현의 재현 시험 또는 향후 타 담당자가 봉인해서 시행할 protocol이다.

| ID | 공개 입력 이력 | 예측 관측량 | 오차 단위 | 미리 고정할 조건 |
|---|---|---|---|---|
| A-CRES | Ni Table 1의 20/40/60°C, 9 mm/s, cycle sequence; training은 20/40°C로 제한, 60°C 보류 후보 | 60°C의 선택 cycle 평균 CRES 및 끝점 ΔR | mΩ, 각 curve RMSE | 모델·digitization 방법·curve tolerance 사전 고정. 60°C 결과는 이번 연구자가 이미 봤으므로 실제 blind not executed. https://doi.org/10.1177/1687814021998829 |
| C-CORR | Fanshawe Table 2, 참조층별 두 검사 결과; 첫 검사 통계와 미리 선택한 독립/상관 가정 | OR 정책 sensitivity/specificity 및 observed 대비 | pp | 수식 검산 정확도와 예측 허용차 분리. 결과 이미 공개. https://doi.org/10.1186/s41512-024-00175-3 |
| D-AUDIT | Arifin 코드의 공개 진단 자료 또는 known truth 모사, known π, 최초 P/F별 누락 | naive vs IPW 추정 오차 및 interval coverage | pp, coverage % | simulation seed 목록, missingness design, 허용 편향/coverage를 먼저 고정. 코드는 이번 미실행. https://doi.org/10.1371/journal.pone.0321440 |

A-CRES는 집계 관측이라 원 데이터의 표본수·개별 분산·digitization uncertainty가 부족하면 수치 판정 불가다. B/C 자료에서 도출한 제품 임계값은 없으며, 실제 검증은 다음 새 자료에서 실시해야 한다.

### 5.2 제안하는 신규 wafer blind 케이스 W-ADJ-H1: 반복검사 교차 설계

[제안] 목적: 모델이 단지 전체 수율만 맞추지 않고 알려진 양품의 접촉 회복, 알려진 불량의 누락, 검출기의 짧은 이벤트 성능, 교차 site 효과를 예측하는가. 근거: EP12(검사 경계 고정 후 검증), FDA(독립 참조), Fanshawe(반복 의존성), Ni(접촉 계측), IEC(동적 교란). URL: https://clsi.org/media/2ekp1cp5/ep12ed3e_sample.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://doi.org/10.1186/s41512-024-00175-3 ; https://doi.org/10.1177/1687814021998829 ; https://webstore.iec.ch/en/publication/2368 .

실험은 독립 reference 담당자와 model 담당자를 분리한다. 제품 및 승인된 저온·기준·고온 수준 T_L,T_0,T_H [°C], 승인된 OD 수준 o_L,o_0,o_H [µm], 실제 전류 I, dwell [s], 최대 TD, 허용 손상 한계는 해당 카드/제품 qualification이 정한다. 이 값은 not found이므로 임의 수치를 제품에 적용하지 않는다. 다만 입력 이력의 순서는 아래와 같이 사전에 명시할 수 있다.

| 사건 | input history (승인된 값 사용) | 기대 관측 |
|---|---|---|
| E0 | clean된 카드 A, T_0 안정화, o_0, 독립 표준 저항 검사 | 계측 편향/불확도 및 초기 상태 |
| E1 | 알려진 참조 양품/불량 또는 참조 담당자 봉인 die에 실제 TD; 같은 landing에서 전기측정 2회 | R 분포, P/F/invalid 일치도, fast flag |
| E2 | lift 후 같은 site, o_0,T_0, 재접촉 | 재접촉 회복 및 조건부 공동분포 |
| E3 | 사전 무작위 순서로 다른 검증된 site/card 경로 또는 같은 site | action별 회복차, 공통 site 효과 |
| E4 | 별도 할당된 clean/no-clean 블록; T_L→T_H 또는 역순과 안정화; o_L/o_H 승인 조건 | 시간/온도/청소 이력 및 모델의 전이 |
| E5 | 허용 TD 한도 내 독립 참조 측정; 표면 손상 audit | D* 라벨, unknown, damage, 참조 불확도 |

E1–E4는 모두 수행하는 소규모 qualification cohort를 별도로 두고, 실제 생산 정책처럼 FAIL만 재검하는 관측 cohort와 구분한다. 파괴적이거나 손상이 누적될 수 있는 측정은 별도 동질 시편, 제한 TD, 순서 무작위화로 대체한다. 카드 청소를 die별 독립 조치처럼 무작위화하지 않고 card/clean epoch 수준에서 설계한다. 이 순서는 시험을 강제 수행하는 승인 계획이 아니라 제안이며 실제 장비 안전 검토가 선행된다.

보정용 lot/card/날짜와 검증용 lot/card/날짜를 분리하고 같은 die의 관측을 다른 split에 넣지 않는다. held-out 시작 전에 파라미터, calibration envelope, 참조 algorithm, 검출 threshold/τ, 사전 승인된 acceptance tolerance, primary metric, abort/unknown 처리, 표본수와 통계 분석 스크립트의 hash를 기록한다. 조건에 없는 제품으로 외삽하는 검증은 별도 OOD challenge이며 정규 in-domain pass와 섞지 않는다.

### 5.3 acceptance tolerance를 결과 이전에 선택하는 방법

[제안] 관측별 단위를 분명히 하고 tolerance를 의사결정 및 계측 한계와 연동한다. 실제 사내 손실 비용과 규격은 not found.

| primary/secondary 관측량 | 오차 정의(예측−관측) | 단위, 분모 | tolerance 결정 기준 |
|---|---|---|---|
| R 분포의 95% 분위수 | ΔQ95 | Ω, 유효 경로별/조건별, open 별도 | 할당된 전압 budget과 worst-case 전류/회로 민감도; 사전 승인 |
| 검출 pulse 확률 | Δg(d,A,u) 및 missed-event bound | pp, 실제 주입 pulse 수 | 놓쳐도 되는 펄스 빈도와 시험 보호 요구; ATE 시험 책임자 |
| 참조 양품 초기/최종 거절 | 100( f_hat−f_obs ) | pp, 참조 양품 | 양품 손실 허용량/계획 표본수 |
| 참조 불량 release | 10⁶ e_hat, 10⁶ Δe | ppm, 참조 불량(출하 ppm과 다름) | 고객·제품 품질 위험 상한, 오류율 및 관측 불확도 |
| 동일 site vs 타 site 회복 | Δ(P(P2|F1,D=0,action)) | pp, 해당 조건에서 처음 FAIL인 참조 양품 | 조치 선택이 바뀌지 않을 최소 차이 |
| 재검/청소 소요 | predicted−observed | s/wafer, 회/die | 장비 capacity planning 허용오차 |
| OD/F/온도 실제 측정 | Δo,ΔF,ΔT | µm,N,K | 교정 불확도 및 공정 승인 window |
| 안전 조건 | 실제 손상 또는 한계 초과 | 건수, 물리 단위 | 승인 보호 한계; 비용으로 상쇄 금지 |

예를 들어 참조 양품 N_G개의 false reject 추가 허용 수 L_G [개]를 먼저 제품/품질 담당자가 승인하면 τ_F=100 L_G/N_G [pp]로 정한다. 한 다이의 false reject 손실 C_FR [비용/개]이 일정할 때 승인 총 오차 예산 B_FR [비용]으로부터 τ_F=100 B_FR/(C_FR N_G). 이 식은 본 보고서의 회계적 유도이며 실제 비용은 not found. 실제 데이터에 대한 통계 허용차가 너무 좁아 정밀도가 불충분하면 tolerance를 결과 후 키우지 않고 검증 보류.

오차의 양측 신뢰구간 [l,u]이 사전 허용폭 [−τ,+τ] 안에 완전히 포함되면 해당 양측 동등성 계약을 통과한 것으로 정의한다. 추정 불확도(독립 참조·계측·샘플링·MC 오차)를 계약에서 명시하고 군집단위 신뢰구간으로 평가한다. 단순히 차이가 통계적으로 유의하지 않다는 이유로 통과로 처리하지 않는다. 각 위험에 대한 허용오차를 미리 선언하고, 정책을 선택할 때는 다중검정 통제를 별도로 설계한다. 근거: EP12의 cutoff lock과 별도 성능 연구, https://clsi.org/media/2ekp1cp5/ep12ed3e_sample.pdf ; Angelopoulos 외 2025 https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk .

희귀 false pass의 검증 예: 독립 Bernoulli true-bad n개의 시험에서 0건일 때 단측 신뢰수준 1−α의 상한 1−α^(1/n). 사전 목표 e_max를 입증하려면 n≥ln(α)/ln(1−e_max). 합성 예: 95% 단측, e_max=100 ppm=0.0001이면 n≥29,956 independent bad die가 필요(위 식에서 올림). 이는 **참조 불량 집단**의 error rate이고 출하 ppm이 아니며 실제 공정 요구나 실제 표본수가 아니다. wafer/card 내 상관이 있으면 독립 n 계산을 그대로 쓰지 않는다. 수식은 0건 이항확률 (1−e)^n의 역산이다. 의료 진단에서 참조 및 분모 정확성의 권위 지침: FDA 위 URL.

## 6. 운영연구 및 경제학 관점: 재검이 치료인지 계측인지 구분한다

### 6.1 부분관측 정책

[연구] Guo, Liang, 2022, Reliability Engineering & System Safety 226:108683은 교량 데크 예에서 POMDP에 관측 정보 기반 검사 시점 예측과 모수 갱신을 추가했다. https://doi.org/10.1016/j.ress.2022.108683 . Deep 외 2023 EJOR는 시간의존 관측과 부분관측 유지보수를 결합하였다(§2.5). Xie, Tiggelaar, Guo, Wang, Vandersluis, Ungar, 2022, Medical Decision Making 42(7), 861–871은 여러 진단검사의 경제성 평가에서 검사 간 의존성과 불완전 참조를 고려하지 않으면 추가 검사의 가치가 달라질 수 있음을 사례로 보였다. https://doi.org/10.1177/0272989X221089268 . 위 연구의 산업별 절감률이나 의료비는 전용하지 않는다.

[제안/유도] 상태 s=(D,C,w), belief b(s)=P(s|현재까지 관측), action a ∈ {release, reject, hold, electrical_repeat, recontact, alternative_site, clean}. 관측 O_a(y|s')와 action별 전이 T_a(s'|s), 조건 u를 정의하면

$$
\tilde b_a(s')=\sum_s T_a(s'|s)b(s),\qquad
b'(s')=\frac{O_a(y|s')\tilde b_a(s')}{\sum_v O_a(y|v)\tilde b_a(v)}.
$$

모든 확률은 무차원. 같은 landing 전기 반복은 정보 획득이 주효과인 action, 재접촉은 C를 바꾸는 action, 청소는 카드 공유 상태를 바꾸는 action이다. 참조 경로는 완전하지 않을 수 있다. 실제 damage event 없이 D가 바뀌지 않도록 T_a에 제약. 독립 참조가 없는 상태에서 simulator 내부 truth를 현장 의사결정 입력으로 노출하면 성능을 과대평가하는 oracle 오류다.

다이 단위 한정 재검 예산 h회에서,

$$
V_h(b)=\min\left\{C_{FP}P(D=1|b),
 C_{FR}P(D=0|b), C_{\rm hold}(b),
 \min_{a\in\mathcal A_{\rm safe}}\left[c_a+\sum_y P(y|b,a)V_{h-1}(b_{a,y})\right]\right\}.
$$

V_h [비용/die], C_FP [불량 release 시 비용/die], C_FR [양품 reject 비용/die], C_hold [보류의 기대 비용/die], c_a [추가 검사 시간×장비 시간 단가+소모품+승인된 손상 위험 비용 등], h [회], A_safe는 보호 한도와 품질 위험을 만족하는 feasible action. h=0에서는 terminal action만 허용. release에는 별도 품질 위험 제약을 적용하여 미충족이면 후보에서 제외. 실제 clean action은 여러 die의 상태와 시간에 영향을 주므로 이 단일 die 식에 clean을 독립 최적화하면 안 된다. wafer/epoch 단위 상태 및 전체 장비 점유 원장으로 확대한다.

[제안] 간단한 첫 적용은 기존 정책의 허용된 소수 action에 대한 one-step lookahead와 작은 h를 쓴다. 추가 행동의 순 정보가치 예: 현재 terminal 최소 기대손실 − (행동비용 + 행동 후 terminal 기대손실). 양수이면 후보이지만 품질/손상 제한을 우선한다. 카드 상태의 변화, 실제 검사 시간, 보류된 die의 기말 처리까지 같은 정책 원장에 포함한다. 동일 확률 모형을 기반으로 한 비용 이익이 나오더라도 모델의 실측 정확도 통과를 대신하지 않는다. 현장 비용, retest action별 전이, clean 회복/부작용: not found.

## 7. 머신러닝의 2024–2026 발전: 모델이 맞는지와 안전하게 쓸 수 있는지를 별도 판정

[확립/정리] Angelopoulos, Bates, Fisch, Lei, Schuster, 2024, ICLR, Conformal Risk Control은 교환가능한 loss, 단조 및 적절한 경계조건 아래 기대 손실을 제어한다. 논문 Theorem 1과 식(4): https://openreview.net/pdf/482dcb57a6da0d60fce0a3b533b80bcbe99b03f6.pdf ; 출판 페이지 https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html . [연구] Angelopoulos, Bates, Candès, Jordan, Lei, 2025, Annals of Applied Statistics, Learn then Test(2021 preprint)은 risk calibration을 다중가설검정으로 표현한다. https://arxiv.org/abs/2110.01052 ; https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk . [최근 연구] Angelopoulos, 2026-08-27, Philosophical Transactions of the Royal Society A 384(2327):20250068은 비단조/다차원 loss의 위험 통제와 알고리즘 안정성의 조건을 연구했다. https://doi.org/10.1098/rsta.2025.0068 .

[제안] 독립적으로 검증된 참조 불량만을 대상으로 release 결정의 risk를 통제하는 별도 calibration cohort를 구성한다. 예를 들어 이미 학습된 bad-risk 점수 S_i에서 λ가 커질수록 release 기준이 더 보수적이도록 정의한다. L_i(λ)=1{참조 불량 die i를 release}는 0/1 단조 감소 손실, B=1. 같은 분포의 독립/교환가능한 대표 단위, 사전 고정 점수, L_i(λ_max)=0(모두 보류), right continuity 조건 등 정리의 요건을 만족시키면

$$
\widehat R_n(\lambda)=n^{-1}\sum_{i=1}^n L_i(\lambda),\quad
\widehat\lambda=\inf\left\{\lambda:\frac{n}{n+1}\widehat R_n(\lambda)+\frac{B}{n+1}\le\alpha\right\}.
$$

정리의 결론은 E[L_new(λ_hat)]≤α이며, 기대는 calibration 표본과 새로운 표본의 랜덤성을 포함한다. α [무차원]는 품질 책임자의 사전 목표. 허용하는 λ가 없으면 인증된 all-hold fallback으로 간다. 소수 참조 불량, 분포 이동, 특정 card 고정효과, 불완전 참조, 실제 운영 정책 변화가 있으면 가정이 무너지므로 무조건적인 guarantee를 주장하지 않는다. 같은 wafer/site의 die가 무조건 교환가능하다고 보고 수십만 die를 독립 calibration sample로 세지 않는다. 독립 lot/card 단위 loss 설계는 해당 클러스터 위험을 보장하려는 별도 목적이며 die 위험과 같지 않다.

주의: CRC의 기대 위험은 calibration data에 조건부인 고신뢰 risk upper bound나 모든 제품/모든 die의 안전 보장이 아니다. 또한 위 loss는 참조 불량 중의 release rate이고, release 집단 내 escape ppm(P(D=1|release))는 다른 분모 및 prevalence에 의존한다. 동시 다중 리스크(escape, overkill, 시간, damage)에서 OD/clean/retest 조합은 일반적으로 단조가 아닐 수 있으므로 단일 CRC 공식 적용을 금지한다. 2025 LTT의 다중검정 또는 사전에 선언한 정책군의 독립 risk bound를 검토한다. 2026 비단조 결과는 연구 후보이며 안정성 확인 없이 적용하지 않는다. 위 논문들의 wafer 산업 자체 실측 검증: not found.

[제안] AMS의 진단 레버는 실제 R 및 reference-labeled 결과를 보정한 뒤에만 사용한다. LSTM/CNN 등의 파형 인식은 충분히 라벨링된 검출 보조 센서로만 검토하며, 기본 상태 모델의 독립 물리 계수·참조 검증을 대체하지 않는다. Shi 2021, Cheng 2024 출처: https://doi.org/10.1016/j.measurement.2020.108653 ; https://doi.org/10.1177/09544100241253317 .

## 8. 연도별 핵심 동향, 검증 우선순위 및 남은 한계

| 연도 | 출처(저자, venue) | 이 관점에서의 진전 |
|---|---|---|
| 2021 | Ni 외, Advances in Mechanical Engineering https://doi.org/10.1177/1687814021998829 ; Shi 외, Measurement https://doi.org/10.1016/j.measurement.2020.108653 ; Walter, Statistics in Medicine https://doi.org/10.1002/sim.9097 | 접촉의 환경·이력 측정, 파형 기반 간헐단선, 반복 검사 식별 문제 |
| 2022 | Asaadi 외, Journal of Process Control https://doi.org/10.1016/j.jprocont.2022.04.002 ; Guo·Liang, RESS https://doi.org/10.1016/j.ress.2022.108683 ; Xie 외, Medical Decision Making https://doi.org/10.1177/0272989X221089268 | 간헐 공정의 혼합 관측, 검사 시점·유지보수, 추가 진단의 경제성 |
| 2023 | Wen 외, Electronics https://doi.org/10.3390/electronics12112469 ; CLSI EP12 Ed3 https://clsi.org/media/2ekp1cp5/ep12ed3e_sample.pdf ; Keddie 외, BMC MRM https://doi.org/10.1186/s12874-023-01873-0 ; Deep 외, EJOR https://www.sciencedirect.com/science/article/abs/pii/S0377221723003867 | 기계 입력/전기 관측 분리, 이진 판정 폭, 불완전 참조와 의존구조, 시간의존 관측 |
| 2024 | Fanshawe 외, Diagn Progn Res https://doi.org/10.1186/s41512-024-00175-3 ; Okkaoglu 외, BMC MRM https://doi.org/10.1186/s12874-024-02432-x ; Angelopoulos 외, ICLR https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | 실제 순차검사 공동분포, 의존구조 검정의 한계, 위험 통제 |
| 2025 | Ren 외, Applied Sciences https://doi.org/10.3390/app15063328 ; Arifin·Yusof, PLOS ONE https://doi.org/10.1371/journal.pone.0321440 ; Angelopoulos 외, Annals of Applied Statistics https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk | 이벤트 지속시간 모사, 선택 편향 보정, 위험 기반 정책 선택 |
| 2026 | Angelopoulos, Phil Trans R Soc A https://doi.org/10.1098/rsta.2025.0068 | 비단조 손실과 안정성 조건; 적용 검증은 별도 |

[제안] 구현 단계 M0: 기존 S119의 TD별 두 상태 구조 + detector metadata, 참조 label/audit probability, action log. M1: known pulse 및 resistance step 검출기 교정; 참조 양품/불량의 site 교차 반복 시험. M2: 상태 지속시간과 wear 후보를 동일한 held-out contract에서 단순 모델과 비교. M3: 독립 참조가 있는 데이터에서 정책 risk calibration과 비용 비교. M4: 제품/카드/환경 이동 시 OOD 확인. M1에서 원시 물리·참조 근거가 확보되지 않으면 M3의 비용 최적 결과를 제품 검증 완료로 기록하지 않는다.

**증거 공백**: 실제 wafer repeated touchdown 원시 행 및 독립 최종 라벨과 기기 전체 불확도 결합 자료 not found; 제품별 within-landing detector ROC/전이계수 not found; OD/척온도와 조건부 false-reject/escape를 동시에 독립 보정한 공개 계수 not found; true intrinsic intermittent die defect vs probe-contact fail의 완전한 공개 분류 데이터 not found; 제품별 승인 retest/OD/손상/비용 한도 not found; 신규 blind lot 실험 not executed. 2026년까지의 위 문헌은 방법을 개선할 근거이지, 이러한 공백을 메우는 실측의 대체가 아니다.

**검색 및 접근의 한계**: 일반 웹 검색으로 electrical connector fretting/mating resistance, intermittent fault detection/NFF, sequential diagnostic testing/conditional dependence/partial verification, qualitative binary test imprecision, POMDP imperfect monitoring, conformal risk control 등을 조사했다. Springer 진단 통계 논문 및 PLOS 원문 HTML, Ni 논문 PDF의 텍스트, EP12 공개 샘플, CRC 논문 PDF 텍스트를 열어 읽었다. Ni/CLSI/CRC의 PDF 이미지 호출은 cache miss로 실패하여 원문 텍스트 및 도표 설명을 사용했다. MDPI·일부 SAGE/Elsevier 원문 재열람은 429/403으로 제한되어 검색에서 노출된 원문 절과 초록에만 근거를 한정했다. 표·수치가 노출되지 않은 논문의 값을 추정하지 않았다. 공개 코드 저장소는 논문에 명시된 위치를 기록했으며 실행·개별 데이터 파일 확인은 하지 않았다. 체계적 문헌고찰 또는 전체 산업 조사로 주장하지 않는다.

## 9. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것 → 출처

| ID | 기존 모델에 추가/변경할 것 | 근거 URL | 전용 제한 |
|---|---|---|---|
| A01 | 접촉 이상과 검출기 관측을 분리하고 τ·대역폭·aperture·g를 독립 계측 | https://webstore.iec.ch/en/publication/2368 ; https://doi.org/10.3390/app15063328 | IEC/커넥터 수치 전용 금지 |
| A02 | OD/힘/온도/속도/TD 이력 및 청소 epoch를 독립 측정, 회복과 wear 분리 | https://doi.org/10.1177/1687814021998829 ; https://doi.org/10.3390/electronics12112469 | 같은 재료·기구에서 보정 |
| A03 | 반복검사 의존성과 교차 site의 효과를 측정, 독립 제곱 공식 기본값 금지 | https://doi.org/10.1186/s41512-024-00175-3 ; https://doi.org/10.1186/s12874-023-01873-0 ; https://doi.org/10.1186/s12874-024-02432-x | 임상 수치 전용 금지 |
| A04 | C5–C95 방식으로 저항–판정 경계 폭을 따로 측정 | https://clsi.org/media/2ekp1cp5/ep12ed3e_sample.pdf ; https://www.accessdata.fda.gov/scrIpts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=44491 | 실제 제품 판정은 제품 규격 |
| A05 | 최초 PASS까지 무작위 독립 감사, π 기록 및 부분검증 보정 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; https://doi.org/10.1371/journal.pone.0321440 | positivity/참조 정확성 확인 |
| A06 | 이력 의존 emission, duration/wear 확장은 단순 모형 대비 독립 검증 후 | https://doi.org/10.1016/j.jprocont.2022.04.002 ; https://www.sciencedirect.com/science/article/abs/pii/S0377221723003867 | 모델 복잡성 자동 증가 금지 |
| A07 | 불완전 정보에서 재검·청소·보류의 정보가치/비용 계산 | https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1177/0272989X221089268 | 실제 비용·품질 제약 별도 |
| A08 | calibration cohort에서 독립 risk 통제, 다중 정책 평가 | https://openreview.net/pdf/482dcb57a6da0d60fce0a3b533b80bcbe99b03f6.pdf ; https://arxiv.org/abs/2110.01052 ; https://doi.org/10.1098/rsta.2025.0068 | exchangeability/안정성 및 참조 분모 확인 |
| A09 | Ni와 FIT의 공개 집계는 부분 재현 테스트로만 쓰고 새 W-ADJ-H1을 봉인 | https://doi.org/10.1177/1687814021998829 ; https://doi.org/10.1186/s41512-024-00175-3 ; https://clsi.org/media/2ekp1cp5/ep12ed3e_sample.pdf | raw TD+독립 다이 라벨+불확도 not found, blind 미실행 |
