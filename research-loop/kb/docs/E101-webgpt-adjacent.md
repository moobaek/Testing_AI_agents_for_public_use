---
id: E101-webgpt-adjacent
question_id: E101
domain: simulation-evaluation
source: webgpt-adjacent
title: 원인별 균등 표본을 운영 분포로 환산하기
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 62핀의 원인 비율이 전체와 다름
---
# E101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E101 보완 연구 보고서 — 의료 진단, 교통 안전, 풍력 설비, 경제학, 강화학습 및 통계적 능동 평가에서 배우는 원인 균등 표본의 종단 간 평가

조사 기준일: 2026-11-29. 이 보고서는 E101의 여러 시각 중 **이웃 분야 · 최근 동향(2021–2026)** 에 한정한다.

## 0. 결론과 기존 보고서에 대한 차별점

기존 원문을 GitHub master 브랜치에서 읽었다. 읽은 blob SHA: 379c0b8005dd22e961b3346c2f8fd17b3bb8341e. URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md . 기존 보고서는 HT/Hájek, 다중 표집틀, 공통난수, 군집 분산, TEP, RCAEval, SECOM, MetroPT와 원인 균등 평균의 순위 역전을 충분히 다룬다. 따라서 여기서는 그것을 재조사하는 대신 다음의 새로운 근거와 설계를 보완한다.

**핵심 결론: 원인 균등 평가를 없애지 말고, (1) 진단 범위를 확인하는 스트레스 시험, (2) 독립적인 배포 모집단 발생률 원장, (3) 확률적으로 선정한 고비용 정답 검증, (4) 미사용 판과 운전 모드에서의 전이 확인을 하나의 평가 체계로 연결해야 한다.** 특히 원인별 재가중만으로는 심각도·동시 고장·운전상태가 달라지는 현장의 스펙트럼 효과를 제거할 수 없다. 최근 통계적 예측 보정 추론(PPI)은 실제 정답 검증 비용이 높을 때 저비용 대리판정을 사용하되 그 편향을 교정하는 방법을 제공한다. AMS에서 값비싼 what-if 물리 실행을 줄일 수 있는 연구 방향이지만, 검증 없이 대리판정 성공률을 실제 해결률로 승격하면 안 된다.

| 이웃 분야 | 새롭게 얻는 원칙 | TAKT/AMS에 대한 판정 |
|---|---|---|
| 임상 진단·외부 평가 | 질병 스펙트럼이 바뀌면 민감도 자체도 달라질 수 있음; 검사 대상 및 독립 기관을 명시 | 원인 비율 보정만으로 끝내지 말고 심각도·모드·동시 원인도 검증 |
| 국가 교통사고 조사 | 실제 대표 표본은 사고 사건의 정의, 지역 표집, 사건 식별자, 가중치의 결합 | 스트레스 시험과 발생률 모집단 원장을 분리 |
| 자동차 자율주행 시험 | 자연 발생 분포와 희귀 위험 가속 분포를 분리하고 우도비를 사용 | 희귀 원인 탐색용 생성기를 평가 확률 생성기와 구별 |
| 풍력 예지정비 | 설비별 다수 시계열·사건·정상 구간을 구별하고 데이터 라벨 버전 관리 | 핀 수나 센서 행 수를 독립 건수로 사용 금지 |
| 전자상거래/제어 | 관찰된 조치의 선택 확률과 사건 표집확률은 다른 확률 | 이미 승인된 정비와 AMS의 추가 효과를 분리 |
| 경제학·강화학습 | 적은 반복 실행·공유 기준·군집 영향력이 추론을 지배 | 시드/부모판 단위 짝차이, 군집 삭제 민감도, 반복 선택 통제 |
| 능동 시험·PPI | 비싼 정답을 전수 평가하지 않고도 확률표집과 편향 보정으로 추정 | 먼저 고정 표집 검증, 이후 능동 표집은 별도 검증 |

위 표는 본 보고서의 전이 제안이다. 근거: Murad et al. (2023), CMAJ, https://doi.org/10.1503/cmaj.221802 ; NHTSA CRSS, https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system ; Feng et al. (2023), Nature, https://www.nature.com/articles/s41586-023-05732-2 ; Gück et al. (2024), Data, https://doi.org/10.3390/data9120138 ; Saito et al. (2021), NeurIPS Datasets and Benchmarks, https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; MacKinnon et al. (2023), Journal of Econometrics, https://doi.org/10.1016/j.jeconom.2022.04.001 ; Fisch et al. (2024), NeurIPS, https://proceedings.neurips.cc/paper_files/paper/2024/hash/c9fcd02e6445c7dfbad6986abee53d0d-Abstract-Conference.html .

### 0.1 근거의 등급과 조사 범위

- **확립:** 조건부 기대값을 목표 모집단으로 표준화하는 산술, 알려진 양의 포함확률을 이용한 확률표집 추정, 고정된 유한 표집틀에서 확률표본으로 대리값의 평균 오차를 보정하는 차이 추정량의 불편성, 서로 독립인 군집을 단위로 하는 분산 계산. 구체 조건은 2–5절에 명시한다.
- **일반적 실무/보고 권고:** 임상 분야의 TRIPOD-Cluster(2023)와 TRIPOD+AI(2024), 공공 통계 조사 설계 문서, 고장 사건별 정상/이상 구간 분리, 숨겨진 평가 기관/데이터 및 명시된 기준판. 이들은 AMS를 인증하는 산업 표준이 아니라 방법 설계의 참고 사례이다. https://www.bmj.com/content/380/bmj-2022-071058.full ; https://www.bmj.com/content/385/bmj-2023-078378 ; https://rosap.ntl.bts.gov/view/dot/89796
- **조건부·논쟁/검증 필요:** 원인 비율만 보정했을 때 실제 운영에 전이되는 정도, 작은 군집 수에서 점근 신뢰구간의 신뢰성, 대리 물리 판정의 효율성, 희귀 조합의 양의 확률을 보장하는 방법, 적응형 후보 선택과 조기 종료의 추론. 2026년 신규 방법 중 프리프린트는 별도 표시한다.
- **not found:** TAKT와 동일한 사건 생성 및 다중 원인 구성, 자동 탐지–정확한 진단–실행 레버–물리적 해결–경제성까지의 결과와 실제 배포 발생률, 사건별 포함확률, 독립 실행 ID, 모든 비교 팔의 원시 결과를 함께 제공하는 공개 검증 세트. 현장 AMS에 대한 효율 향상 배수나 독립 표본 수의 보편적 임계치도 not found.

일반 웹 검색으로 논문 출판처, 저자 공개본, 공공기관 페이지, 데이터 원 등록처를 우선 확인했다. NeurIPS, PMLR, Nature Communications, arXiv HTML 원문, PhysioNet, Zenodo, NHTSA 공개 등록처 등을 열었다. 일부 출판처의 403/429/재인증, 미 국립교통도서관 PDF 접근 실패, 경제학 보충 자료 페이지 502가 있었다. 이런 경우 확인 가능한 원 출판처의 검색 반환 내용, 초록 또는 저자 공개본으로 제한했다. 모든 원문 PDF 및 데이터 파일을 다운로드·전수 재실행한 연구는 아니다. 수치 예제는 아래에 명시한 합성 기록을 Python으로 직접 계산한 것이다. Deep Research는 사용하지 않았다. 문헌 선정은 목적 중심 탐색이며 2021–2026 문헌의 체계적 전수 검토를 의미하지 않는다.

프로젝트 맥락의 출처는 내부 첨부 01-FACTORY-SIM-BRIEF.md(2026-11-28)와 기존 E101 원문이다. 내부 원시 기록의 공개 URL: not found. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md . 아래 내부 수치는 잠정값이며 외부 문헌의 결과가 아니다.

## 1. (a) 의료 진단과 제어의 관점: 무엇을 판단하고 누구에 대한 수치인가?

### 1.1 임상 검사의 대상 집단과 조건부 성능

미국 FDA의 진단 검사 통계 보고 지침은 의도된 사용 대상 중 조건 유무 모두를 대표하는 대상에서 참조 표준과 비교하는 설계를 권한다. 동일 환자에게서 여러 표본을 얻은 경우 일반 단일 환자 독립성 가정을 그대로 적용하지 말라고 주의한다. 이는 오래된 기초 지침이며 AMS에 적용할 법적 규정이 아니다. 출처: FDA (2007), Statistical Guidance on Reporting Results from Studies Evaluating Diagnostic Tests, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

새로운 관점은 임상 진단에서의 **스펙트럼 효과**다. Murad, Lin, Chu, Hasan, Alsibai, Abbas, Mustafa & Wang (2023), CMAJ 195:E925–E931은 Cochrane 진단 연구들을 분석하여 유병률과 조건부 민감도·특이도의 연관성을 보고했다. 이는 단순히 양성/음성의 비율이 바뀌면 전체 정확도가 달라진다는 자명한 사실보다 강한 경고이다. 출처: https://doi.org/10.1503/cmaj.221802 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10356012/ .

예컨대 참조 표준으로 확정한 고장 존재를 B, 정해진 시점에 검출을 D라고 하면 다음과 같이 정의한다.

$$
Se=P(D=1\mid B=1),\quad Sp=P(D=0\mid B=0),\quad p=P(B=1).
$$

$$
Acc=pSe+(1-p)Sp,\qquad PPV=\frac{pSe}{pSe+(1-p)(1-Sp)}.
$$

분모: Se는 실제 고장 기회 수, Sp는 정상 기회 수, Acc는 전체 적격 기회 수, PPV는 양성 경보 수. 각 값은 0~1의 무차원 비율이며 백분율은 100배. PPV는 분모가 양수일 때 정의된다. 근거: FDA 위 지침의 2×2 표 및 조건부확률에서 직접 유도, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

합성 예: Se=0.9, Sp=0.95를 그대로 유지한다고 가정하면 p=0.5인 시험의 PPV=0.9/0.95=94.74%, p=0.01인 배포 기회의 PPV=0.009/(0.009+0.0495)=15.38%이다. 이 숫자는 설명용 산술값이지 실제 AMS나 임상 장치의 실측값이 아니다. 실제 AMS의 정상 기회에 대한 발생확률 p, 오경보 특이도: not found. 또한 p의 정의는 '고장이 존재하는 의사결정 기회의 비율'이고, 고장 원인 내부의 비율 p_h와 다르다.

### 1.2 프로젝트의 결정 계약: 진단과 제어를 분리하고 함께 채점

다음 정의는 AMS에 대한 제안이며, 기존 E101의 관측 단위 계약을 확장한다. 임상 TRIPOD-Cluster의 대상 및 군집별 이질성 보고, PhysioNet ECG의 다중 정답 및 숨겨진 검증, OPE의 정책 가치 개념에서 착안하였다. https://www.bmj.com/content/380/bmj-2022-071058.full ; https://moody-challenge.physionet.org/2021/ ; https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html .

| 정의 | 단위 및 분모 | 결정 당시 알 수 있는 것 | 채점 때만 사용하는 것 |
|---|---|---|---|
| incident/episode | 중복 제거한 하나의 고장 에피소드 또는 사전 정의한 다중 원인 사건 묶음 | 그 시점까지의 관측·센서·레시피·작업 승인 상태 | 실제 발생 시작·원인 집합·종료 |
| pin | 관측/조치 결정 기회; 여러 사건 또는 하나의 사건의 반복 관측 포함 가능 | 당시 시간, 계산 잔여 시간, 상태 스냅샷 | 미래 이력, 실제 조치 결과 |
| primary sampling unit(PSU) | 독립적으로 생성된 상위 실행/외생 시드 묶음 | 실행 초기 상태, 난수 스트림 역할 | 전체 실행의 결과 |
| 정책 비교 | 같은 외생 사건·부모 상태에 대한 동결된 기준과 후보 | 각 정책이 실제로 사용할 수 있는 동일 정보 규칙 | 동일 조건의 결과 차이 |
| 운영 효과 | 대표 노출 기간의 적격 모든 기회(정상 포함) 또는 독립 실행 | 조치 가능 목록과 비용/안전 제약 | 물리 결과, 경제적 손실, 오조치 |

결정 시각 t_i, 고정 허용 시한 H_i(초 또는 틱), 실제 장비·원인 정답 집합 G_i, 실제 제어 선택 a_i를 정의한다. 정책 m의 결정은 다음과 같이 표현한다.

$$a_i^{(m)}=f_m({\cal I}_{t_i},B_i),\qquad {\cal I}_{t_i}=\sigma(X_u:u\le t_i;\text{ 당시 이용 가능한 정비·승인·제약 정보}).$$

B_i는 시간 예산(초) 또는 허용 후보 수(개), sigma는 이용 가능한 정보가 생성하는 정보 집합이다. 고장 주입 원인, 미래 센서나 물리 결과는 채점용으로만 허용한다. 고장을 미리 알고 생성된 oracle 핀만 평가한 경우에는 고장 존재가 주어진 조건부 진단이라고 명시한다. 실제 탐지 능력은 별도 일반 운영 호출로 평가한다. TRIPOD+AI의 평가 시 사용 가능한 변수·결과 정의와 독립 평가 기록의 관점에서 제안한다. https://www.bmj.com/content/385/bmj-2023-078378 .

적격 사건 i의 엄격 성공 Y_i^m은 기한 내 탐지, 장비·원인 정답, 실행 가능한 레버, 물리 회복, 경제성/안전 판정이 모두 충족되었을 때 1, 아니면 0으로 고정한다. 단순히 추천이 맞았거나 자연 회복이 관측된 것을 성공으로 세지 않는다. 특정 조치의 순수 물리 효과는 같은 외생 난수의 무조치 또는 현재 승인된 정비를 포함하는 실제 기준 정책 대비 별도로 판정한다. 미탐지·무응답·기한 초과는 적격 사건이라면 실패, 정답 기록 손실은 결측으로 구분한다. 모든 비교 팔에서 동일한 평가 기회와 기한 계약을 사용한다. 이는 프로젝트용 정의이지 FDA나 PhysioNet의 공식 성공 기준이 아니다. 방법 근거: https://www.bmj.com/content/385/bmj-2023-078378 ; https://arxiv.org/abs/2008.07146 ; 기존 E101 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md .

고정된 외생 고장 집합에서의 진단 성공률과 정책 시행 후 변화된 발생 과정에서의 운영 가치는 서로 다른 estimand다. 후자는 예를 들어 실행 시간 T_g(장비시간) 동안의 적격 고장 수, 해결 수, 누적 비용을 기록한다. 성공 건수/T_g는 건/장비시간, 성공 건수/고장 수는 사건당 성공 확률, 비용/T_g는 비용단위/장비시간이다. 고장을 예방한 정책에는 남은 고장만 비교하는 조건부 성공률이 오히려 불리할 수 있으므로 두 값을 병기한다. 제안 근거: https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system ; https://arxiv.org/abs/2008.07146 .

### 1.3 다중 원인은 실제로 하나의 판단 기회일 수 있다

2021 PhysioNet/Computing in Cardiology Challenge는 하나의 ECG 기록에 여러 질환 라벨을 허용하고, 잘못된 진단도 치료 결과나 위험이 비슷하다면 차등 점수를 부여하는 방식을 운영했다. Reyna et al. (2022), Physiological Measurement 43(8), https://doi.org/10.1088/1361-6579/ac79fd ; 공식 점수 규칙 https://moody-challenge.physionet.org/2021/ .

이 사례에서 배울 것은 정확도·부분 일치·운영 효용을 섞지 않는 것이다. 다음은 AMS에서 제안하는 서로 다른 세 지표이다.

$$
A_{\rm exact}=E_P[{\bf1}\{\widehat G_i=G_i\}],\qquad
R_{\rm cause}=\frac{E_P[|\widehat G_i\cap G_i|]}{E_P[|G_i|]},
\qquad
U=E_P[u(G_i,a_i)].
$$

A_exact는 에피소드당 원인 집합 완전 일치 확률, R_cause는 모집단 전체 정답 원인 건수 대비 맞힌 원인 건수의 micro 재현율이다. 둘은 분모가 다르다. u는 원인/조치 조합의 사전 정의한 경제·안전 효용(비용단위 또는 명시한 무차원 점수). 실제 물리 회복과 정답 집합의 완전 일치는 별도 필드로 유지한다.

PhysioNet의 공식 개념을 일반화하면 혼동행렬 A와 위험/치료 유사도 점수 행렬 W에 대해 s=sum_{ij} W_ij A_ij, 정규화 점수 (s-s_inactive)/(s_perfect-s_inactive)이다. 실제 구현은 다중 라벨 기여도와 클래스 동등성 처리를 포함하므로 공식 채점 코드와 규칙을 사용해야 한다. 이러한 효용 가중 W는 대표성 가중 p_h와 다르다. AMS에 적용할 합의된 원인별 대체 레버 효용 행렬 및 가해 조치 비용: not found. 비슷한 이름의 장비나 센서라는 이유만으로 오진에 부분 점수를 주면 안 된다. 출처: https://moody-challenge.physionet.org/2021/ ; https://doi.org/10.1088/1361-6579/ac79fd .

## 2. (b) 통계·교통 안전·OR: 표집 분포와 발생 분포를 분리한다

### 2.1 실제 배포 스펙트럼과 재가중의 조건

P는 명시된 기간·판·운전 모드에서의 목표 사건 분포, Q는 원인별 균등 또는 능동 과대표집 시험 분포. H는 상호 배타적인 원인 조합 층, Z는 고장 심각도·레시피·운전상태·지속시간·승인 상태·동시 발생 등 결과를 바꿀 수 있는 맥락이다. p_h=P(H=h), q_h=Q(H=h), r_Q(h,z)=E_Q[Y\mid H=h,Z=z]이다.

원인만 표준화한 추정 목표와 실제 배포 성공률은 다음과 같다.

$$
A_{Q\to P}=\sum_h p_h E_Q[Y\mid H=h],\qquad
A_P=\sum_h p_h\int r_P(h,z)\,dP(z\mid h).
$$

같은 원인과 맥락에서 결과 조건부 평균이 같다는 전이 가정 r_P(h,z)=r_Q(h,z)=r(h,z) 아래,

$$
A_P-A_{Q\to P}
=\sum_h p_h\int r(h,z)\{dP(z\mid h)-dQ(z\mid h)\}.
$$

이는 본 보고서의 기대값 분해다. 같은 원인에서도 Q의 심각도·동시 원인 구성이 다르면 편향이 남는다. r_P 자체가 다르면 이 항 외에 조건부 성능 차이도 남는다. 단순 원인 재가중의 전이 조건은 층내 평균이 같은 것이며, 이는 충분조건이지 자동 보장이 아니다. Q에서 전혀 시험되지 않은 배포 맥락은 가중치만으로 추정할 수 없다. 임상 실증 및 기관별 성능 이질성 근거: https://doi.org/10.1503/cmaj.221802 ; https://www.bmj.com/content/380/bmj-2022-071058.full .

**채택 권고:** 원인 그룹은 가능한 한 배타적인 조합으로 기록하되 조합 폭발을 피하기 위해 사전에 결정한 심각도/모드/동시성 수준을 포함한다. 표본이 너무 적은 조합은 억지로 층을 합치지 말고 결과를 '미검증'으로 표시하거나 별도 연구의 계층적 모델링 대상으로 삼는다. 원인 비율만 다른 배포와 원인 내부 조건까지 다른 배포를 각각 시험한다.

다중 원인 A, B의 실제 에피소드 집합에서 A-only, B-only, A+B는 서로 배타적이다. P(A)+P(B)=P(A∪B)+P(A∩B)이고, 두 한계 발생률만으로는 A+B의 비율을 알 수 없다. 실제 동시 발생 빈도: not found. A만, B만의 개별 주입을 여러 번 하였다고 해서 동시 고장 상태에서의 성공률을 입증하지 않는다. 의료 다중 라벨 참고: https://moody-challenge.physionet.org/2021/ ; 기존 표집틀 논의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md .

### 2.2 국가 사고 통계: 대표성은 데이터의 이름이 아니라 표집 설계다

NHTSA Crash Report Sampling System(CRSS)은 경찰에 신고된 교통사고에 대한 미국의 확률표본 조사다. 차량·사람·사고에 대한 여러 기록이 한 사고에 속할 수 있다. 공식 설명은 연간 약 600만~700만 건의 경찰 신고 사고를 대상으로 60개 지역을 선정하고, 표집된 기록을 공통 형태로 코딩한다고 설명한다. FHWA는 약 5만 건/년의 표집 경찰 사고보고서라고 소개한다(특정 연도의 확정 표본 수가 아니라 개략적 규모). https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system ; https://highways.dot.gov/safety/data-analysis-tools/rsdp/rsdp-tools/crash-report-sampling-system-crss .

2026년 4월 1일에는 2016–2024 자료를 다루는 개정 CRSS 분석 매뉴얼(DOT HS 813 796)이 등록되었다. NHTSA/NCSA (2026), Crash Report Sampling System Analytical User's Manual, 2016–2024, https://doi.org/10.21949/krxa-cb93 ; 등록 페이지 https://rosap.ntl.bts.gov/view/dot/89796 ; 연도별 공개 파일 디렉터리 https://www.nhtsa.gov/file-downloads?p=nhtsa%2Fdownloads%2FCRSS%2F . 본 조사에서 최신 매뉴얼 PDF와 2024년 하위 디렉터리 직접 열기는 실패했다. 따라서 2024년 실제 표본 수, 개별 가중치 변수의 정확한 이름·코딩 및 최신 매뉴얼의 세부 층 할당은 not found(이번 조사 확인 범위).

AMS로의 전이는 다음과 같다.

| CRSS와 같은 조사 관점 | AMS에 요구하는 데이터 |
|---|---|
| 모집단은 경찰 신고 적격 사고 | 감시 범위 및 기간 내 모든 적격 고장/정상 기회; 알려지지 않은 사건은 모집단 한계에 표시 |
| 여러 지역에서 사고보고서 표집 | 독립 판·외생 실행·시간 블록에서 사건을 확률적으로 선택 |
| 한 사고에 여러 차량/인물/요인 | 한 pin에 여러 event, 한 event에 여러 센서/원인/레버; 고유 ID로 결합 |
| 비식별 공개 파일·코딩 문서 | 평가 원장·라벨 버전·분모·선택확률·독립성 기록 |
| 대표 사고 수와 인명/차량 수 분리 | 사건 정확도와 원인 건수·장비시간당 효과 분리 |

이는 공공 교통 조사로부터의 설계 차용이다. 대표 교통사고 표본의 수치가 반도체 고장 빈도를 대표하는 것은 아니다. 미신고 사고를 포함한 모든 사고도 CRSS의 직접 모집단이 아니다. 마찬가지로 진단된 고장만 포함하는 현장 기록의 가중치를 모든 실제 고장으로 외삽하려면 미탐지 사건 확인 절차가 필요하다. 출처: https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system ; https://highways.dot.gov/safety/data-analysis-tools/rsdp/rsdp-tools/crash-report-sampling-system-crss .

### 2.3 자율주행의 희귀 사건 가속 시험: importance sampling은 언제 전이되는가?

Feng et al. (2023), Nature, Dense reinforcement learning for safety validation of autonomous vehicles는 자연주행 기반 위험 시나리오의 생성과 위험 상황 중심의 가속 평가를 결합한 사례이다. 실험은 실제 차량과 가상 배경 차량을 결합한 환경에서 이루어졌으며, 논문은 시험 가속을 10^3–10^5배로 보고했다. 이는 해당 주행 시험 설정의 저자 보고값이며 AMS의 시간 단축 배수가 아니다. 출처: https://www.nature.com/articles/s41586-023-05732-2 ; 초록 https://pubmed.ncbi.nlm.nih.gov/36949337/ .

관련 2023년 연구 Yan, Zou, Feng et al., Nature Communications 14:2037은 시뮬레이션의 안전 중요 상황이 실제 분포 수준에서 현실적이어야 한다는 문제를 다룬다. https://doi.org/10.1038/s41467-023-37677-5 . Feng, Zhu, Sun et al. (2026), Nature Communications 17:3163은 안전 관련 학습에서 실패만 강조하지 않고 정보가 있는 성공과 실패 및 노출 빈도를 고려하는 dense learning을 연구했으며 해당 모델의 안전 성능 개선을 한두 자릿수 차수(10–100배)로 보고했다. 학습의 개선이지 검증의 가속 배수와 같은 지표가 아니다. https://doi.org/10.1038/s41467-026-69761-x .

정해진 평가 정책 m 아래 외생 궤적 X(고장 발생 시각·심각도·배경 상태·난수)를 목표 밀도 P와 시험 밀도 Q에서 생성하고, Y_m(X)를 0/1 결과 또는 손실이라고 하자.

$$
A_m^P=E_P[Y_m(X)]
=E_Q[L(X)Y_m(X)],\qquad
L(X)=\frac{dP}{dQ}(X).
$$

$$
\widehat\Delta=\frac1G\sum_{g=1}^G L(X_g)\bigl(Y_1(X_g)-Y_0(X_g)\bigr).
$$

X_g가 독립 실행 단위이고 동일 X에 대한 기준·후보를 모두 관측할 때의 단순 예다. L은 무차원 우도비, G는 독립 궤적 수, Delta는 사건별 Y라면 성공 확률 차이, 실행당 손실 Y라면 손실 단위 차이. 궤적에 여러 사건이 있으며 사건당 비율을 원한다면 분자·분모를 각각 가중한 비율 추정을 사용해야 한다. 실행별 비율의 산술평균과 동일하지 않을 수 있다. 양의 지원집합 조건 P<<Q, 정확한 L, 정해진 평가 정책과 결과 정의가 필요하다. 위 식은 측도 변환 및 짝차이의 직접 유도이며 가속 평가 연구를 AMS에 옮긴 제안이다. https://www.nature.com/articles/s41586-023-05732-2 ; 기존 E101 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md .

시계열 전체의 외생 경로 확률을 계산할 수 있고 각 시점 조건부 밀도가 알려져 있다면

$$
L(X_{0:T})=\frac{p_0(X_0)}{q_0(X_0)}
\prod_{t=1}^{T}\frac{p_t(X_t\mid X_{0:t-1})}{q_t(X_t\mid X_{0:t-1})}.
$$

단위는 없음. T는 이산 결정 단계 수. 모든 항이 정의되어야 한다. 정책이 상태를 내생적으로 바꾸는 폐루프에서 이 식을 사용하려면 외생 생성 경로와 실제 실행 경로의 적절한 확률모형을 구별해야 한다. 동일 난수를 사용한다고 해서 실제 관측 상태가 동일하게 유지되지는 않는다. 임의로 고장 시각이나 원인을 고정한 수동 테스트에 대해 L을 사후 추정 없이 붙이는 것은 불가능할 수 있다.

**전이되는 것:** 희귀 상황을 찾는 시험 생성기와 대표성을 추정하는 확률 생성기를 분리하고, 각 실행의 생성 확률과 양의 지원집합을 기록한다. **전이되지 않는 것:** 차량 충돌 확률·자연주행 모델의 정확도·주행 가속 배수 및 dense learning의 성능 개선을 그대로 TAKT에 적용하는 것. 프로젝트 외생 고장 생성 확률 및 목표 경로 분포: not found.

### 2.4 능동 시험과 표집확률: 비용이 높은 판정을 무작위화한다

Kossen, Farquhar, Gal & Rainforth (2021), ICML, PMLR 139:5753–5763, Active Testing은 시험 레이블의 비용을 고려해 평가할 대상을 선택하고 선택에 따른 편향을 교정하는 접근이다. 훈련 데이터를 효율적으로 선정하는 active learning과 목적이 다르다. 저자들은 영상 분류 등에서 방법을 실증했다. https://proceedings.mlr.press/v139/kossen21a.html .

AMS의 예로, 평가틀 내 고장에 대해 저비용 점수·원인 후보·예상 영향이 이미 존재하지만 실제 고비용 물리 실행 결과는 아직 모른다고 하자. 본 보고서는 우선 고정된 확률 표집을 권고하며, 적응형 시험은 다음과 같은 확률 기록이 있을 때만 실험한다.

고정된 독립 실행틀 U, 크기 M에서 복원 추출의 t번째 실행 I_t를 이전 추출 이력 F_{t-1}에 따라 q_t(g|F_{t-1})>0로 선택한다. 각 실행의 고정 paired 결과를 d_g라 한다. 실행당 평균 개선을 목표로 하는 단순 추정은

$$
Z_t=\frac{d_{I_t}}{M q_t(I_t\mid{\cal F}_{t-1})},
\qquad E[Z_t\mid{\cal F}_{t-1}]=\frac1M\sum_{g\in U} d_g.
$$

미리 정한 m회의 평균은 조건부 기대값의 성질에 의해 불편이다. q_t는 매회 추출 확률(무차원), M은 실행 수, Z_t는 개선 단위. 복원 추출의 draw estimator이므로 중복 실행의 캐시 결과를 사용할 수 있지만 중복을 삭제한 표본에 같은 식을 사용하면 안 된다. 사전 설정한 고정 횟수에서의 결과이고 선택 확률이 변하는 경우 단순 i.i.d. t 구간을 보장하지 않는다. 비복원 또는 고장 층 quota 선택은 해당 설계의 포함확률/분산 또는 Active Testing의 비복원 보정이 필요하다. 이는 간단한 조건부 기대값 예시로, 해당 논문의 고유 추정량 전부를 구현한 것이 아니다. https://proceedings.mlr.press/v139/kossen21a.html .

실무 제안: q_t=(1-epsilon)q_t^{informative}+epsilon q^{explore}, 0<epsilon≤1, 모든 적격 실행에 탐색 확률 q^{explore}>0. epsilon의 보편 권장값: not found. 선택 점수나 AI의 의심 순위는 확률이 아니다. 실제 무작위 추출 RNG와 q_t를 저장한다. 동시 고장의 여러 원인 목록에서 독립 Bernoulli 포함을 설계했다면 사건의 합집합 포함확률은 1-prod_j(1-pi_j)이다. 서로 의존하는 선택이면 조건부 또는 합집합 확률을 별도로 계산하며 단순 합을 쓰지 않는다. 선택 경로의 중복을 event/episode ID에서 제거한다. 기본 표집 원리는 기존 E101과 연결된다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md ; https://proceedings.mlr.press/v139/kossen21a.html .

## 3. (b 계속) 경제학과 제어: 군집 추론, 공통 기준, 선택 편향

### 3.1 군집 수보다 어느 군집이 결론을 결정하는가

MacKinnon, Nielsen & Webb (2023), Journal of Econometrics 232(2):272–299, Cluster-robust inference: A guide to empirical practice는 경제학의 군집 추론에서 군집 크기뿐 아니라 leverage, partial leverage, influence 및 유효 군집 수를 보고할 것을 권한다. 독립 군집 사이의 이질성이 크면 큰 관측 행 수와 점근적 분산 추정에 의존한 결과도 불안정할 수 있다. https://doi.org/10.1016/j.jeconom.2022.04.001 ; 저자 공개 등록 https://arxiv.org/abs/2205.03285 . 동일 저자들의 2023년 Journal of Applied Econometrics 38(5):671–694 연구는 jackknife 기반 군집 분산과 bootstrap 계산을 다룬다. https://doi.org/10.1002/jae.2969 .

기존 E101은 군집 표준오차의 필요성을 정리했다. 이 관점은 **군집 영향력 점검**을 추가한다. 고정 가중치 w_i>0 및 짝차이 d_i=Y_i^1-Y_i^0에 대해 독립 실행 g의 가중 합 S_g=sum_{i in g}w_i d_i, W_g=sum_{i in g}w_i를 정의한다. 단위는 각각 가중 사건 수×성공 차이 및 가중 사건 수다.

$$
\widehat\Delta=\frac{\sum_g S_g}{\sum_g W_g},\qquad
\widehat\Delta_{(-g)}=\frac{\sum_{k\ne g}S_k}{\sum_{k\ne g}W_k},\qquad
I_g=\widehat\Delta-\widehat\Delta_{(-g)}.
$$

I_g는 g를 제외할 때의 변화(비율, 100배 하면 %p)다. 간단한 가중 절편만의 크기 기반 진단으로

$$\ell_g=W_g/\sum_k W_k,\quad G_{\rm mass}=1/\sum_g\ell_g^2.$$

이는 총 가중치의 집중 정도를 나타내는 프로젝트용 기술 지표로서 일반 회귀모형의 유효 군집 수나 실제 분산 자유도와 동일하지 않다. 가중치 분산 외에 결과의 영향력이 중요하다. 원인별 정규화나 층별 할당이 있는 경우 삭제할 때 적절히 다시 정규화하며, 층 전체가 사라지면 해당 계산 불가능을 표시한다. 근거: https://doi.org/10.1016/j.jeconom.2022.04.001 .

단순 독립·동일 분포 실행을 가정할 수 있는 비율 추정의 군집 sandwich 선형화 예는

$$
\widehat V(\widehat\Delta)=
\frac{G}{G-1}\frac{\sum_g(S_g-\widehat\Delta W_g)^2}{(\sum_g W_g)^2}.
$$

G는 독립 군집 수, V는 비율 제곱 단위. 위 식은 전체 비율, 독립 군집, 고정 가중치 및 단순 군집 표집의 근사로 한정된다. 다단계 확률조사, 추정된 가중치, 층화 군집, 서로 교차하는 군집 구조에는 실제 설계를 반영해야 한다. 표본에서 일부 군집의 가중치나 잔차가 집중되면 해당 군집의 삭제 민감도와 분산 방법을 함께 제시한다. https://doi.org/10.1016/j.jeconom.2022.04.001 ; https://arxiv.org/html/2606.03656 .

2026년 6월 3일 v2 프리프린트 Hong, Lim & Bae, Beyond Point Estimates: Reliable Evaluation of Prediction Performance Metrics under Clustered Data는 혼동행렬 확률의 매끄러운 함수로 정확도·F1 등 성능 지표를 표현하고 군집 sandwich 및 짝지은 비교에 연결한다. 이는 정식 동료평가 게재처가 이번 검색에서 확인되지 않은 프리프린트다. https://arxiv.org/abs/2606.03656 ; 본문 https://arxiv.org/html/2606.03656 .

그 관점을 AMS에 적용하면 각 실행에서 두 팔의 가중 TP, FP, FN, TN 등 벡터를 한꺼번에 집계하여 공분산을 보존하고, F1=2TP/(2TP+FP+FN)처럼 비선형인 지표의 표준오차를 delta method 또는 적합한 군집 재표집으로 얻는다. 분모가 0이면 지표 미정의로 표시한다. 일반적으로

$$\widehat{\operatorname{Var}}(f(\widehat{\boldsymbol\theta}))
\approx\nabla f(\widehat{\boldsymbol\theta})^\top
\widehat\Sigma_{\rm cluster}\nabla f(\widehat{\boldsymbol\theta}).$$

theta는 가중 혼동행렬 확률 벡터, Sigma는 해당 벡터의 공동 군집 공분산(비율 제곱), f는 성능 지표. 서로 다른 팔의 별도 신뢰구간을 뺄 것이 아니라 결합 theta와 gradient로 차이를 계산한다. 단, 희귀층의 분모가 0에 가깝고 G가 적을 때 매끄러운 함수의 점근 근사가 실패할 수 있다. https://arxiv.org/html/2606.03656 .

### 3.2 강화학습 벤치마크의 적은 시드 문제

Agarwal, Schwarzer, Castro, Courville & Bellemare (2021), NeurIPS 34, Deep Reinforcement Learning at the Edge of the Statistical Precipice는 계산 비용 때문에 반복 실행이 적은 RL 벤치마크에서 점추정만으로 알고리즘 우열을 판단하는 것을 경계한다. 층화 bootstrap 구간, 성능 분포, IQM(interquartile mean) 등을 제안했다. https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; 구현 https://github.com/google-research/rliable .

AMS의 스트레스 점수 분포를 보여주는 보조 지표로 IQM이나 성능 프로파일을 고려할 수 있다. 단, IQM은 중앙 50%의 분포를 평균하는 견고한 요약치이므로 발생률 가중 성공확률의 대체가 아니다. 희귀 치명 고장이 분포 끝에 위치한다면 제거 효과를 발생률 보정이나 안전성 보존이라고 주장할 수 없다. 원인과 판을 고정 과제로 취급할지 새로운 판을 모집단에서 표집한 것으로 취급할지도 분리한다. rliable의 task별 독립 실행 재표집을 같은 부모판 공유 팔에 무비판적으로 적용하면 짝 공분산이 깨질 수 있다. https://github.com/google-research/rliable ; https://doi.org/10.1016/j.jeconom.2022.04.001 .

### 3.3 제어·경제학에서의 정책 선택 확률은 사건 포함확률과 다르다

Saito, Aihara, Matsutani & Narita (2021), NeurIPS Datasets and Benchmarks, Open Bandit Dataset and Pipeline은 패션 전자상거래에서 실제 서로 다른 정책의 로그를 공개해 off-policy evaluation(OPE) 방법을 비교하게 했다. 약 2,600만 건의 노출 행에는 행동 확률과 클릭 결과가 기록된다. https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; 원 데이터 등록 https://huggingface.co/datasets/zozonext/open-bandit .

핵심은 실제로 선택한 조치의 결과만 관측될 때 선택되지 않은 조치의 결과가 없다는 것이다. 맥락 X, 실제 조치 A, 결과 R, 로그 정책 b(a|x), 평가 정책 pi(a|x)를 정의하면 한 번의 결정에서의 정책 가치 추정 예는

$$
\widehat V_{\rm IPS}(\pi)=\frac1n\sum_{i=1}^n
\frac{\pi(A_i\mid X_i)}{b(A_i\mid X_i)}R_i .
$$

$$
\widehat V_{\rm DR}(\pi)=\frac1n\sum_{i=1}^n
\left[\sum_a\pi(a\mid X_i)\widehat m(X_i,a)
+\frac{\pi(A_i\mid X_i)}{b(A_i\mid X_i)}
(R_i-\widehat m(X_i,A_i))\right].
$$

n은 적격 기록의 수, R은 해결 성공(0/1) 또는 명시한 보상/비용 단위, m_hat은 조치별 기대 결과의 추정, b와 pi는 조건부 행동확률(무차원). 유효한 overlap, 일관성, 충분한 맥락 및 실제 정책 로그가 필요하다. 이 단일 단계 식은 상태가 장기적으로 바뀌는 전체 공장 궤적에는 그대로 적용되지 않는다. 출처: https://arxiv.org/abs/2008.07146 ; https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html .

위 식의 행동 확률 b는 고장 평가 표본에 들어갈 확률 pi_i와 전혀 다르다. 둘 다 불균등하면 실제 확률 설계 및 목표량에 맞게 결합한 분석이 필요하다. 진단 정확도에는 참조 정답만 있으면 되는 경우가 있으나 해결 효과는 조치의 잠재 결과 비교를 요구한다. 결정론적으로 항상 한 레버만 평가한 로그에는 다른 레버의 결과가 결측이다. b=0인 조치의 효과를 보통의 IPS로 복원할 수 없다. 다행히 시뮬레이터는 고정 부모 상태와 난수 아래 두 정책을 직접 실행하는 짝 비교를 설계할 수 있다. 실제 시뮬레이터의 재현 가능한 부모 복원과 외생 난수 계약을 검증한 후에는 로그 OPE보다 그 직접 검증이 우선이다. 프로젝트의 행동 확률 원장 및 로그 기반 대안 조치의 식별 가능성: not found.

내부 잠정 자료에 따르면 20건 표적 고장 중 소모품 5건의 4건에서 정비가 이미 승인되어 있었고, 사람·사건·차량 원인은 자연 종료할 수 있었다. 또한 60회 물리 평가는 20개의 고장에 대한 하위 평가다. 이들은 내부 자료이며 공개 원시 URL: not found. 기존 E101: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md . 따라서 다음 네 칸을 원장에 분리하는 것이 좋다: 진단 맞힘, 조치 가능, 조치 후 관측 회복, 동일 기준 대비 추가적 회복. 실제 정비 승인 상태는 t_i 시점에서 이용 가능한 입력이어야 하며 미래의 회복 정보는 아니다.

### 3.4 반복해서 후보를 시도하고 결과를 보며 멈출 때

Waudby-Smith, Wu, Ramdas, Karampatziakis & Mineiro (2024), ACM/IMS Journal of Data Science 1(3), Anytime-valid off-policy inference for contextual bandits는 적응적으로 변화하는 로그 정책과 정해지지 않은 종료 시점을 고려한 confidence sequence를 다룬다. https://doi.org/10.1145/3643693 ; https://jds.acm.org/files/JDS_Issue3_Paper1.pdf .

개념 정의: 모든 적격 시점 t에서 관심 정책가치 V_t에 대해

$$P\{\forall t\ge1:V_t\in C_t\}\ge1-\alpha.$$

C_t는 시간균일 신뢰 집합, alpha는 허용 오류확률. 이것은 고정 시점의 95% CI를 매번 계산하는 것과 다르다. AMS에서 중간 결과를 계속 확인하고 가장 유리한 후보 또는 시점을 선택하면 기존 고정 표본 신뢰구간을 그대로 승격해서는 안 된다. 위 연구의 구체 confidence sequence는 contextual bandit의 가정에 기초하며 시간 상관이 있는 핀·공유 부모판·다중 조치 공장에 직접 적용 가능한 공식은 not found. 우선 탐색 후보 선정과 최종 동결 비교를 분리하고, 공통 기준을 공유하는 모든 팔의 벡터를 같은 군집에서 함께 재표집하며, 확증 가족/최종 분석 횟수를 고정한다. https://doi.org/10.1145/3643693 ; https://doi.org/10.1016/j.jeconom.2022.04.001 .

## 4. (b 계속) 2021–2026 능동 평가와 예측 보정 추론: 비싼 물리 판정의 예산을 절약할 가능성

### 4.1 PPI와 층화 PPI

Angelopoulos, Bates, Fannjiang, Jordan & Zrnic (2023), Science 382:669–674, Prediction-powered inference는 다수의 저비용 예측과 소수의 정답 관측을 결합하여 추론하는 틀을 제시했다. https://doi.org/10.1126/science.adi6000 ; https://arxiv.org/abs/2301.09633 .

Fisch, Maynez, Hofer, Dhingra, Globerson & Cohen (2024), NeurIPS 37, Stratified Prediction-Powered Inference for Effective Hybrid Evaluation of Language Models는 자동 평가자의 오류 특성이 층별로 달라질 때 층화와 예산 배분이 구간을 더 좁힐 수 있음을 연구했다. Seahorse 예제에서 약 300개의 인간 판정으로 600개의 고전적 인간 판정과 비슷한 구간 정밀도를 얻는 사례를 제시했다. 이 수치는 특정 데이터와 방법의 사례이지 일반 2배 개선 보장이 아니다. https://proceedings.neurips.cc/paper_files/paper/2024/hash/c9fcd02e6445c7dfbad6986abee53d0d-Abstract-Conference.html ; 원문 4–5절 https://arxiv.org/html/2406.04291 .

AMS에 적용할 때 f_i^m(저비용 대리판정)과 Y_i^m(정식 물리·경제 정답)을 분리한다. f는 실제 정답의 근사로 0/1 또는 [0,1] 점수, Y는 엄격 성공 0/1. D_i=Y_i^1-Y_i^0, F_i=f_i^1-f_i^0는 짝지은 개선값으로 각각 [-1,1]. 저비용 모델이 정답과 편향이 같아야 한다는 가정은 필요하지 않지만 **표집한 정답 표본이 대상 모집단의 오류를 대표**해야 한다.

아래는 출판 논문의 i.i.d. 두 표본 PPI를 그대로 복제한 것이 아니라, AMS의 고정 유한 실행틀에 맞춘 층화 차이 추정량이다. 층 h마다 전체 고정 실행틀 U_h가 M_h개의 실행을 포함하고, 각 실행에 정확히 k_h개의 적격 에피소드가 있다고 가정한다. 전체 사건 수 N=sum_h M_h k_h, p_h=M_h k_h/N이다. 실행별 paired 평균을 d_g=(sum_i D_i)/k_h, f_g=(sum_i F_i)/k_h로 놓는다. 전수 저비용 대리값의 평균 mu_fh를 알고, 각 층에서 n_h개의 실행을 단순무작위 비복원으로 정답 검증한다.

$$
\widehat\Delta_{\rm diff}=
\sum_h p_h\left[\mu_{fh}+
\frac{1}{n_h}\sum_{g\in S_h}(d_g-f_g)\right],
\qquad
\mu_{fh}=\frac{1}{M_h}\sum_{g\in U_h}f_g .
$$

정답을 직접 재가중한 추정은

$$
\widehat\Delta_{\rm gold}=\sum_h p_h\bar d_{S_h}.
$$

모든 수치는 비율 단위이다. 알려진 고정 프레임에서 E_design[mean_S(d-f)]=mean_U(d-f)이므로 차이 추정량의 설계 기대값은 목표 개선량 sum_h p_h mean_U(d)이다. 이는 대리값이 완벽해야 한다는 가정이 없음을 직접 보인다. 다만 고정 전체 모집단 평균에 대한 불편성이지 미지의 다른 공장/미래 배포의 불편성을 보장하지 않는다. mu_fh가 전수가 아닌 추정이면 그 분산과 표본 중첩 공분산을 더해야 한다. 층 내 실행별 사건 수가 다르면 동일 실행 평균의 산술 평균은 사건당 평균이 아니므로 가중 실행 총계 또는 총계 비율로 바꾼다. 정답을 고를 때 이미 같은 평가 표본에 맞추어 대리값을 학습·수정하였다면 동결/교차적합 또는 별도 설계 검증이 필요하다. 관련 원리: https://doi.org/10.1126/science.adi6000 ; https://arxiv.org/html/2406.04291 ; 기본 확률표집 근거는 기존 E101 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md .

각 층에서 독립 무작위 비복원 실행 표집을 했고 전수 대리 평균 및 p_h가 고정된 경우, r_g=d_g-f_g에 대한 분산 추정은 다음과 같다.

$$
\widehat V_{\rm diff}
=\sum_h p_h^2(1-n_h/M_h)\frac{s_{rh}^2}{n_h},
\qquad
s_{rh}^2=\frac{\sum_{g\in S_h}(r_g-\bar r_h)^2}{n_h-1}.
$$

직접 정답 추정량의 분산은 r_g를 d_g로 대체한다. 분산 단위는 비율 제곱. n_h≥2이고 각 층에서 실제 설계가 위 가정과 일치해야 한다. FPC=(1-n_h/M_h)는 유한 모집단 수정; 장래 무한 배포를 목표로 할 때 임의로 붙이면 안 된다. n_h=M_h이면 그 층의 고정 프레임 표집분산은 0이나 외부 전이 오차는 여전히 존재한다.

분산 감소 조건은 층 내에서

$$
\operatorname{Var}(d-f)
=\operatorname{Var}(d)+\operatorname{Var}(f)-2\operatorname{Cov}(d,f)
<\operatorname{Var}(d).
$$

즉 2Cov(d,f)>Var(f)일 때 단위 계수의 대리 보정이 효율적이다. 이 조건은 산술 항등식으로부터 얻는다. 정확도 높은 대리 모델이라고 해도 기준/후보 차이와의 공분산이 낮으면 개선량의 정밀도가 나빠질 수 있다. 레버 후보의 순위 정확도가 높은 것과 최종 성공 여부 대리값이 좋은 것은 다르다.

### 4.2 예산 배분: 원인별 동일 할당에서 정답 오차 분산 중심으로

한 실행의 정답 검증 비용을 c_h(초/실행 또는 화폐단위/실행), 층 h의 residual 표준편차를 sigma_rh(비율)라 하자. 고정 비용 B에서 충분히 큰 층·연속 할당을 가정하고 sum_h p_h² sigma_rh²/n_h를 최소화하는 단순 설계의 해는

$$
n_h=
\frac{B\,p_h\sigma_{rh}/\sqrt{c_h}}
{\sum_j p_j\sigma_{rj}\sqrt{c_j}} .
$$

이는 Lagrange 승수를 이용한 도출이다. sum_h c_h n_h=B, 층별 n_h 단위는 실행 수. 유한 모집단 상한, 최소 희귀층 표본, 정수 할당, 두 팔 실행 비용, 고장 안전성 검증용 최소 할당을 별도로 반영한다. 최적화 대상은 배포 가중 추정량의 정밀도이며 모든 희귀 원인의 최저 성능을 보장하는 스트레스 시험 목적과 다르다. StratPPI의 예산 배분 연구: https://arxiv.org/html/2406.04291 (4.3절).

프로젝트의 실제 sigma_rh와 c_h 분포는 not found. 내부 브리프에 따르면 한 후보 what-if는 약 79초, 한 판단 예산은 약 2분으로 관측됐으나 이 한 수치로 독립 실행 전체의 정답 비용이나 PPI 절감 비율을 결정할 수 없다. 먼저 고정 예산의 파일럿 군집에서 이 값을 측정하고, 이후 별도의 확증 추정 계획을 정한다. 내부 원시 URL: not found.

### 4.3 2026년 최신 동향과 채택 제한

Kluger & Bates (2026), arXiv:2602.16933, M-estimation under Two-Phase Multiwave Sampling with Applications to Prediction-Powered Inference는 저비용 정보 이후 여러 회차에 걸쳐 고비용 관측을 적응적으로 수집하는 설계를 연구하고 predict-then-debias 방법의 점근 이론과 효율성을 제안한다. 동료평가 게재 확인: not found. https://arxiv.org/abs/2602.16933 .

Song, Kluger, Parikh & Gu (2026), Harvard Data Science Review 8(4), Demystifying Prediction-Powered Inference는 PPI 변형들의 가정 점검을 정리하고 MOSAIKS 주택가격 사례에서 데이터 재사용에 따른 과도하게 낙관적인 구간 및 비무작위 결측의 위험을 논의했다. https://doi.org/10.1162/99608f92.f95a1dd2 ; 저자 공개 등록 https://arxiv.org/abs/2601.20819 . 구체적으로 표집된 정답과 전체 대리자료의 맥락 차이, 학습/추론 재사용, 결측과 라벨 정의를 감사하는 방향이 AMS에 유용하다.

따라서 **단계별 채택**:
1. 기존 AMS 동결 상태에서 전체 프레임의 대리판정과 확률적으로 뽑은 실행의 실제 판정을 비교한다.
2. 직접 정답 재가중과 차이 추정의 구간 정밀도·반복 포함률을 함께 확인한다.
3. 새 원인·운전 모드에서 대리 오차가 변하는지 검증하고, 실제 물리 정답을 대체하는 단독 대리지표는 허용하지 않는다.
4. 정답 검증 비용이 큰 층에서만 배분 최적화를 파일럿한다.
5. 다회차 적응 설계는 확률 원장과 별도의 검증 이후로 제한한다.

고정 유한 프레임 설계의 불편성은 직접 유도되는 확립된 결과이고, 대리판정 및 능동 표집이 현재 AMS에서 실제 시간/정밀도를 개선한다는 것은 아직 가설이다. 최근 프리프린트의 방법을 곧바로 프로젝트의 확증 평가 기본값으로 채택하지 않는다. https://doi.org/10.1126/science.adi6000 ; https://arxiv.org/html/2406.04291 ; https://doi.org/10.1162/99608f92.f95a1dd2 ; https://arxiv.org/abs/2602.16933 .

## 5. (c) 문헌의 정량 결과와 전이 가능 범위

### 5.1 실제 보고된 수치 — 단위와 분모

| 연구/자료 | 원문에 보고된 수치 | 분모와 조건 | AMS로 전이할 수 없는 것 |
|---|---|---|---|
| Murad et al., 2023, CMAJ | 6,909개 연구의 2×2 표, 552개 메타분석, 92개 체계적 고찰. 환자 수 중앙값 157(IQR 74–404) | Cochrane 자료에 포함된 진단 연구; 1961–2019 원 연구 | 특정 고장 원인별 성공률, 필요 시드 수 |
| 동일 연구 | 유병률 최저 사분위 대비 최고 사분위의 진양성 odds ratio 1.47 [1.37,1.58]; 진음성 OR 0.47 [0.44,0.51] | 혼합효과 회귀의 95% CI; 조건부 확률 자체나 위험비가 아닌 odds ratio | 유병률 변화의 인과 효과 또는 공장 계수 |
| Reyna et al., 2022, Physiological Measurement | 131,149 ECG 기록, 공개 훈련 88,253, 나머지 비공개 검증/시험; 30개 채점 질환, 68팀·1,056 제출 알고리즘 | ECG 기록/제출 수이지 독립 환자 또는 공장 고장 수가 아님 | 기록 수만으로 독립성 주장 |
| Gück et al., 2024, Data | 36기 설비, 3개 풍력단지, 95개 데이터셋, 89년 규모 시계열; 원 논문 이상 44/95, 정상 51/95. 2025 v6 이상 45/95, 정상 50/95 | 선별 구간 수, 라벨 수정 이후 별도 버전 | 45/95를 연간 실제 고장 발생률로 해석 |
| NHTSA CRSS | 연간 경찰 신고 사고 약 600만~700만 건 모집단; 약 5만 건/년 표집 개략 규모, 60개 지역 | 경찰 신고 적격 사고; 연도별 실표집 수는 별도 | 반도체 고장 발생 비중, 미신고 사고 포함률 |
| Feng et al., 2023, Nature | 시험 가속 10^3–10^5배 | 논문의 자율주행 시험 조건 | AMS의 속도 개선 배수 |
| Feng et al., 2026, Nature Communications | 논문 보고 전체 안전 성능 한두 차수 개선 | dense learning의 특정 실험, 학습 성능 | 진단 정확도의 개선 %p |
| Fisch et al., 2024, NeurIPS | Seahorse에서 약 300 인간 판정의 StratPPI가 600 인간 판정 고전 추정과 유사한 정밀도 | 특정 평가 자료 및 예산 배정 | 모든 AMS 검증 비용이 50% 줄어든다는 주장 |
| Hong et al., 2026, arXiv v2 | 강한 군집내 의존 rho=0.8, 균형 이항·50 군집·CS 조건: 민감도 nominal 95% CI의 실제 모의 포함률 군집 94.2%, naive 19.9%; 표준오차 각각 약 5.0%p, 0.6%p | 저자 합성 설정과 반복 실험, rho는 생성 의존 계수 | 50 시드가 보편 충분하다거나 AMS의 실제 포함률이라고 해석 |

위 표 각 행의 근거:
- Murad: https://doi.org/10.1503/cmaj.221802 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10356012/
- Reyna: https://doi.org/10.1088/1361-6579/ac79fd ; https://moody-challenge.physionet.org/2021/
- Gück: https://doi.org/10.3390/data9120138 ; https://zenodo.org/records/15846963
- CRSS: https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system ; https://highways.dot.gov/safety/data-analysis-tools/rsdp/rsdp-tools/crash-report-sampling-system-crss
- Feng: https://www.nature.com/articles/s41586-023-05732-2 ; https://pubmed.ncbi.nlm.nih.gov/36949337/ ; https://doi.org/10.1038/s41467-026-69761-x
- Fisch: https://arxiv.org/html/2406.04291 (5.2절)
- Hong: https://arxiv.org/html/2606.03656 (Table 1). 정식 게재 not found. 표의 SE는 원문 ×100 스케일이며 CI 포함률은 반복 모의실험 중 구간이 참값을 포함한 비율이다. CS는 compound symmetry, AR1과는 다른 생성 의존 구조다.

Murad 연구의 OR은 odds=r/(1-r)의 상대 비율이다. 예를 들어 OR=1.47이라고 민감도가 47%p 증가했다는 뜻이 아니다. 해당 연구는 관찰적 연관성으로 질병 스펙트럼 및 기타 연구 특성이 관계될 수 있으므로 원인 발생비 자체의 조작 효과로 읽지 않는다. https://doi.org/10.1503/cmaj.221802 .

풍력 CARE 원 논문에서 일부 기준 알고리즘 점수는 모두 정상 또는 모두 이상 0, 무작위 약 0.5, 저자 autoencoder 0.66으로 보고되었다. CARE는 사건 단위·정상 인식·조기 검출을 포함한 복합 점수이지 원인 정확도나 실제 해결률이 아니다. 2024 v2의 점수와 2025 v6의 수정 라벨에 재실행한 점수를 혼합하지 않는다. v6에 대해 같은 기준 알고리즘을 이 조사에서 다시 실행한 값: not found. https://doi.org/10.3390/data9120138 ; https://zenodo.org/records/15846963 .

### 5.2 우리 프로젝트의 표본 수를 결정하는 방법

임상 외부 평가의 최근 보고 지침 Riley, Snell, Archer, Ensor, Debray, Van Calster, van Smeden & Collins (2024), BMJ 384:e074821은 목표 모집단에서 특정 성능 지표를 원하는 정밀도로 추정할 수 있도록 표본 크기를 계획하는 방법을 설명한다. https://doi.org/10.1136/bmj-2023-074821 . 원인 종류 수나 고정 고장 건수만으로 표본 크기를 정하는 대신 독립 실행의 짝차이 분산을 사용해 정밀도를 계획하는 것이 본 보고서의 전이 제안이다.

동일 분포의 독립 실행 g마다 비교 가능한 개선량 d_g가 존재하고 그 분산을 sigma_D²라고 한다. 목표 양측 95% CI의 반폭 b(비율; 예: 0.05는 5%p)에 대한 초기 정규근사 계획은

$$
G\approx\left(\frac{z_{0.975}\sigma_D}{b}\right)^2.
$$

이 식은 정규근사 SE=sigma_D/sqrt(G)로부터 직접 유도된다. 예를 들어 파일럿 SD가 0.20이라고 가정하고 반폭 0.05를 요구하면 ceil((1.96×0.20/0.05)^2)=62 독립 실행을 계획한다. 이는 설명용 가정과 계산이다. 실제 AMS의 sigma_D, 목표 b, 필요 G: not found. 불균등 층, 작은 G, 추정 가중치, 다중 비교, 정책별 기준 의존성을 포함한 파일럿 시뮬레이션 기반 검정력/포함률 검토가 추가로 필요하다. https://doi.org/10.1136/bmj-2023-074821 ; https://arxiv.org/html/2606.03656 ; https://doi.org/10.1016/j.jeconom.2022.04.001 .

### 5.3 외부 전이 검증의 보고 지침

TRIPOD-Cluster (2023), BMJ 380:e071058, explanation and elaboration은 기관과 같은 군집의 이질성, 군집을 고려한 모델 평가, 내부–외부 평가 등을 다룬다. TRIPOD+AI (2024), BMJ 385:e078378은 회귀와 ML 예측 모형 보고를 위한 27개 항목 체크리스트를 제시한다. https://www.bmj.com/content/380/bmj-2022-071058.full ; https://www.bmj.com/content/385/bmj-2023-078378 .

**TAKT 전이 권고:** 이전 시드와 무작위로 분리한 사건만으로 새 공장 전이를 주장하지 않는다. 파일럿에서 전혀 사용하지 않은 판·공정·운전 모드·원인 조합을 사전 지정하고 동결된 정책의 성능 및 보정 오차를 검사한다. 고정된 기존 판 안의 새로운 독립 시드 검증과 새로운 판 검증을 서로 다른 근거 수준으로 기록한다. 표집 보정의 설계 타당성과 외부 전이의 타당성은 서로 다른 주장이다. 의료 보고 지침을 반도체나 게임의 규제 적합성 기준으로 인용하지 않는다.

## 6. (d) 공개 검증 자료 — 일반 조사에서 쓰지 않은 자료

### 6.1 풍력 예지정비: CARE to Compare

Gück, Roelofs & Faulstich (2024), Data 9(12):138, CARE to Compare: A Real-World Benchmark Dataset for Early Fault Detection in Wind Turbine Data. 출판본 https://doi.org/10.3390/data9120138 ; 저자 공개본 https://arxiv.org/html/2404.10320 . 2025년 7월 9일 v6 데이터: https://zenodo.org/records/15846963 ; DOI https://doi.org/10.5281/zenodo.15846963 .

원 논문 Table 1의 자료 규모(2024년, 후속 라벨 수정 전):

| 단지 | 터빈(기) | 데이터셋(구간) | 이상 사건 구간 | 정상 구간 | 특성 수 |
|---|---:|---:|---:|---:|---:|
| A | 5 | 22 | 11 | 11 | 86 |
| B | 9 | 15 | 6 | 9 | 257 |
| C | 22 | 58 | 27 | 31 | 957 |
| 합계 | 36 | 95 | 44 | 51 | 서로 다름 |

출처: https://doi.org/10.3390/data9120138 . v6 등록처는 전체 이상 45, 정상 50으로 수정했으며, v5 변경 이력에 A 단지 event 51이 정상에서 기어박스 베어링 손상 이상으로 수정된 것이 명시된다. event_info.csv에 asset_id도 추가되었다. v6은 일부 센서 단위 및 event_description, 날짜 형식도 고쳤다. 해당 ZIP은 등록처에 약 5.5GB로 표시된다. https://zenodo.org/records/15846963 .

접근: 공개 Zenodo 다운로드. 원 논문은 데이터 라이선스를 CC BY-SA 4.0으로 명시한다. v6 등록 페이지에서 라이선스 값은 검색 도구가 렌더링하지 못해 원문 명시 라이선스와 실제 v6의 권리 표시를 내려받기 전에 재확인할 것을 권고한다. https://www.mdpi.com/2306-5729/9/12/138 ; https://zenodo.org/records/15846963 . 원시 ZIP의 다운로드 및 내용 검사: 미수행.

검증 가능: asset_id와 event_id를 이용한 군집 분할, 이벤트별/정상 구간별 성능, 원인 조합·단지별 이질성, 라벨 버전 변경 전후의 점수 변화, 행 단위 분할과 장비 단위 분할의 차이. 원 논문은 정상/이상 구간 수와 단지별 층 정보를 제공한다. 공개 등록에는 여러 센서의 Min/Max/Std 통계에 물리적으로 부정확한 값이 있고 특히 B 단지에서 Avg 위주의 사용을 권고한다. https://zenodo.org/records/15846963 .

한계: 선별된 95개 구간이지 전체 가동 모집단의 고장 빈도를 확률표집한 자료라고 할 근거가 없다. 모집단 전체 원인별 포함확률, 모든 사건의 교차 원인 참조표준, 기준·후보의 실제 조치와 경제 결과: not found. 따라서 정확한 현장 발생률 가중 종단 해결의 외부 검증 자료로 사용하는 것은 부적절하다.

### 6.2 의료 다중 라벨 및 숨겨진 기관: PhysioNet 2021 ECG Challenge

Reyna et al. (2021), Computing in Cardiology 48:1–4 및 Reyna et al. (2022), Physiological Measurement 43(8), Issues in the automated classification of multilead ECGs using heterogeneous labels and populations, https://doi.org/10.1088/1361-6579/ac79fd .

데이터 v1.0.3 (2022): https://physionet.org/content/challenge-2021/1.0.3/ ; DOI https://doi.org/10.13026/34va-7q14 . 공개 등록은 CC BY 4.0을 명시하며 파일 총 비압축 크기 약 12.6GB. 대회 공식 페이지 https://moody-challenge.physionet.org/2021/ 는 6,630 검증, 36,266 시험 기록 및 공개 훈련 기록을 설명한다. 2022 연구의 공개 훈련 88,253과 합하면 131,149 기록이다. 일부 원천 DB는 공개 훈련에는 전혀 포함되지 않았다. 공식 시험 자료는 공개하지 않으며 제한된 재평가 요청을 받을 수 있다고 설명한다.

| 평가 자원 | 사용할 목적 | 한계 |
|---|---|---|
| 공개 ECG와 다중 라벨 | 동시 원인 집합 채점·공동 발생 층 계산의 참고 | 의료 정답과 제조 고장 원인은 다름 |
| 공식 점수 행렬·코드·리더보드 | 위험/유사 조치의 부분 점수와 정확도를 분리 | 과거 대회 시험 개별 원시 결과의 완전 재현 불가 |
| 전체 데이터 출처/분할 설명 | 미사용 기관 단위 보류 사례 | 모든 원천의 실제 모집단 포함확률 없음 |

출처: https://moody-challenge.physionet.org/2021/ ; https://physionet.org/content/challenge-2021/1.0.3/ ; https://doi.org/10.1088/1361-6579/ac79fd . 이 조사에서 훈련 원자료의 환자 ID·공동 발생 라벨 빈도를 직접 추출하지 않았다. 환자별 독립 군집 수 및 공개 시험 사건별 평가 기록: not found.

### 6.3 대표적 사건 수·확률표집 기록: 미국 NHTSA CRSS

공식 제도 설명: https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system ; 연도별 파일: https://www.nhtsa.gov/file-downloads?p=nhtsa%2Fdownloads%2FCRSS%2F ; 2026 최신 확인 매뉴얼 등록 https://rosap.ntl.bts.gov/view/dot/89796 ; FHWA 자료 구조 https://highways.dot.gov/safety/data-analysis-tools/rsdp/rsdp-tools/crash-report-sampling-system-crss .

대표적 사고 기록과 하위 차량·인물·사건·요인 테이블을 구별하는 공개 사례다. 공공기관에 의해 비식별 공개되며 상세 원 사고보고서의 개인정보는 공개되지 않는다. 이 자료를 통해 대표 사건 수와 하위 레코드 수가 다른 구조, 복합 표집 설계와 도메인 분모를 학습할 수 있다. 그러나 2026 매뉴얼 전문 및 실제 연도별 파일을 열지 못했으므로 상세 가중치 열·층별 표본 수와 직접 계산된 수치: not found. 연구 목적별 재사용 조건과 별도 데이터 라이선스 문구: not found(공개 접근 가능 여부만 확인). AMS와 같은 진단 정책별 정확도 원시 기록도 아니다.

### 6.4 정책 비교 및 실제 행동확률 기록: Open Bandit Dataset

Saito et al. (2021), NeurIPS Datasets and Benchmarks, https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html . 데이터 https://huggingface.co/datasets/zozonext/open-bandit ; 도구/예시 데이터 https://github.com/st-tech/zr-obp .

약 2,600만 노출 행은 서로 다른 행동 정책에서 실제로 관측한 선택·행동 확률·클릭을 포함한다. 공개 데이터 카드에는 캠페인과 정책별 CSV 구조 및 action_prob, click 등의 필드가 제시되어 있다. 이 자료는 실제 로그 정책과 대안 정책 가치 비교의 구현 및 지원집합 문제 교육에 유용하다. 공개 접근은 확인했으나 이번 조사에서 다운로드 라이선스 전문 및 실제 사용자별 군집 ID의 독립성은 별도 확인하지 못했다: not found. 실제 사고/고장 기록도 아니며, 사용자 노출 2,600만 행을 독립 2,600만 명이라고 해석할 수 없다. https://huggingface.co/datasets/zozonext/open-bandit .

### 6.5 연구 재현 도구와 공개 근거의 역할

| 목적 | 자료/도구 | 직접적으로 검증할 수 없는 것 |
|---|---|---|
| 군집 분산과 영향력 계산 | MacKinnon et al. 보충 코드/자료 등록: https://qed.econ.queensu.ca/pub/faculty/mackinnon/guide/ ; 검색 결과에서 파일 제공 확인, 직접 열기는 502 | AMS의 올바른 PSU와 시드 독립성 |
| 적은 반복 실행의 통계 요약 | rliable: https://github.com/google-research/rliable | 실제 고장 발생률·공통 부모 상태의 군집 의존 |
| 예측 보정 구현 | PPI 저자 코드 https://github.com/aangelopoulos/ppi_py ; 연구 https://arxiv.org/abs/2301.09633 | 물리 대리모델의 정답성, AMS 층별 표집 분산 |
| 실측 고장·정상 구간·설비 군집 | CARE v6 https://zenodo.org/records/15846963 | 엄격 원인/레버/경제 해결 및 대표 발생률 |
| 공동 라벨·비공개 기관 평가 | PhysioNet https://physionet.org/content/challenge-2021/1.0.3/ | 실제 공장 노출 및 조치 효과 |
| 대표성 있는 확률표집 | CRSS https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system | 진단 알고리즘 성능 |

이 자료를 이용한 외부 성능 수치의 독립 재실행: not found. 공개 자료가 있다는 사실과 본 보고서가 그 자료로 실제 AMS를 검증했다는 주장은 다르다. 공개 자료는 데이터 계약, 계산, 군집 구분, 평가 방식의 검증 용도로 사용하고, 실제 AMS 성능의 근거는 독립적인 내부 운영 기록과 동결 시뮬레이션 비교에서 확보해야 한다.

## 7. (e) 재현 가능한 비교 — 원인 조합, 예측 보정, 군집 구간 및 독립 보류판

일반 E101 원문의 90:10 두 원인 예제를 재사용하지 않는다. 이번 예는 다중 원인 에피소드와 저비용 자동 판정의 편향 보정을 추가한다. 모든 입력은 본 보고서가 설계한 합성 데이터이며 실제 AMS나 외부 논문의 성능 결과가 아니다. 소프트웨어: Python, NumPy, SciPy. 실제로 계산해 아래 수치를 확인했다. 수치 출처는 이 절의 공개된 입력과 코드, 외부 방법 근거는 https://arxiv.org/html/2406.04291 ; https://doi.org/10.1016/j.jeconom.2022.04.001 ; https://doi.org/10.1126/science.adi6000 .

### 7.1 목표 모집단 및 표집

기준 팔 0: 현재 기능이 켜져 있는 기준 정책. 후보 팔 1: 개선된 진단 및 실행 레버 정책. 구체 알고리즘은 이 예제에 필요하지 않아 가정하지 않는다. 성공은 1.2절의 엄격 종단 성공으로 정의하고, 동시 A+B 에피소드는 정해진 두 원인 전체와 필요한 조치 및 해결 계약이 충족되어야 1이다. 사건 원인 수는 A+B에서 2이나 에피소드 분모는 1이다.

개발/검증틀 D: 서로 다른 독립 실행 100개로 구성된 고정 유한 합성 모집단. 층 A-only, B-only, A+B별 실행 수 M_h=70,20,10. 각 실행은 10개의 적격 에피소드를 가진다. 각 층에서 6개 독립 실행을 단순무작위 비복원 추출했다고 가정한다. 아래는 가능한 하나의 표본 실현을 임의로 구성한 것이다. 실제 100개 정답 전수를 만들거나 무작위 반복 표집 검증한 것은 아니다. 전체 프레임의 저비용 대리 성공 집계는 이미 알려졌다고 가정한다.

| 층 h | 전체 실행 M_h | 전체 에피소드 | 목표 비중 p_h | 표집 실행 n_h | 표집 에피소드 | 포함확률 n_h/M_h |
|---|---:|---:|---:|---:|---:|---:|
| A-only | 70 | 700 | 0.7 | 6 | 60 | 0.085714 |
| B-only | 20 | 200 | 0.2 | 6 | 60 | 0.30 |
| A+B | 10 | 100 | 0.1 | 6 | 60 | 0.60 |
| 합계 | 100 | 1,000 | 1.0 | 18 | 180 | 층별 다름 |

이는 배타적 **원인 조합 균등 시험**이다. 개별 원인 발생 건수는 D 프레임에서 A가 800, B가 300, 합계 1,100이며 A+B 에피소드가 중복 기여한다. 한계 발생률 0.8, 0.3을 서로 배타적인 층 비중으로 사용하면 합이 1.1이 되어 잘못이다. 위 p_h는 에피소드 분모의 비중이다. q_h=1/3(표집 에피소드 비중), p_h/q_h=2.1,0.6,0.3(정규화 밀도비)이고, 1/pi_i=70/6,20/6,10/6(확률표집 총계 가중치)이다. 같은 설계에서는 두 방법이 정규화 평균에서 일치한다.

프레임 전수의 저비용 대리 판정 평균은 다음과 같이 가정한다. 값은 각각 에피소드당 대리 성공 점수의 평균이다. 여기서는 대리값도 이항이다.

| 층 | 기준 대리 성공 건수/전체 | 후보 대리 성공 건수/전체 | 기준 평균 | 후보 평균 |
|---|---|---|---:|---:|
| A-only | 525/700 | 616/700 | 0.75 | 0.88 |
| B-only | 110/200 | 150/200 | 0.55 | 0.75 |
| A+B | 35/100 | 58/100 | 0.35 | 0.58 |
| 전체 | 670/1,000 | 824/1,000 | 0.670 | 0.824 |

대리판정은 개선 팔에 유리한 오차를 가질 수 있으므로 그 차이 +15.4%p를 실제 성능으로 주장하지 않는다.

### 7.2 직접 계산 가능한 정답 표본 D

각 셀은 한 실행의 적격 에피소드 10개에서 성공한 건수이다. 동일 행 내 기준·후보는 같은 외생 실행의 짝이며, 서로 다른 층의 같은 번호는 다른 실행이다. 표에는 군집 합계를 제공한다. 개별 에피소드의 paired 2×2 전이표 및 실제 핀 공유 관계는 여기서 복원하지 않는다. 이 합계는 이 예의 층화 군집 평균 및 paired 개선을 계산하기에는 충분하지만 개별 사건 수준 McNemar 검정이나 원인별 세부 연결 분석은 불가능하다.

| 층 | 독립 실행 | 정답 기준 | 정답 후보 | 대리 기준 | 대리 후보 |
|---|---:|---:|---:|---:|---:|
| A | 1 | 5 | 7 | 6 | 8 |
| A | 2 | 9 | 9 | 10 | 10 |
| A | 3 | 6 | 8 | 7 | 9 |
| A | 4 | 8 | 8 | 8 | 9 |
| A | 5 | 5 | 6 | 6 | 7 |
| A | 6 | 9 | 10 | 10 | 10 |
| B | 1 | 3 | 5 | 4 | 6 |
| B | 2 | 7 | 7 | 8 | 8 |
| B | 3 | 4 | 6 | 5 | 7 |
| B | 4 | 6 | 7 | 6 | 8 |
| B | 5 | 3 | 5 | 4 | 6 |
| B | 6 | 7 | 8 | 8 | 9 |
| A+B | 1 | 1 | 3 | 2 | 5 |
| A+B | 2 | 4 | 6 | 5 | 7 |
| A+B | 3 | 2 | 3 | 3 | 5 |
| A+B | 4 | 5 | 6 | 6 | 8 |
| A+B | 5 | 2 | 4 | 2 | 5 |
| A+B | 6 | 3 | 5 | 4 | 7 |

| 층별 합계 | 정답 기준/60 | 정답 후보/60 | 대리 기준/60 | 대리 후보/60 |
|---|---:|---:|---:|---:|
| A | 42 | 48 | 47 | 53 |
| B | 30 | 38 | 35 | 44 |
| A+B | 17 | 27 | 22 | 37 |

A의 직접 정답 개선 6/60=10.00%p, B 8/60=13.33%p, A+B 10/60=16.67%p. 대리 오차의 짝차이 잔차 평균(d-f)은 A 0, B -1/60, A+B -5/60이다. 이를 목표 비중으로 가중하면 -0.0116667이다. 전수 대리 개선 +0.154에 보정을 더하면 0.1423333이다.

### 7.3 군집 단위 신뢰구간

4.1절의 층화 군집 FPC 분산으로 계산한다. h별 분산 기여도를 v_h=p_h²(1-n_h/M_h)s_h²/n_h라 하면 근사 Welch–Satterthwaite 자유도

$$
\nu=\frac{(\sum_h v_h)^2}{\sum_h v_h^2/(n_h-1)},\qquad
CI_{95}=\widehat\Delta\pm t_{\nu,0.975}\sqrt{\sum_h v_h}.
$$

이는 독립 층의 추정 분산을 조합하는 근사이며, 6개 군집/층의 작은 표본에서 정확한 95% 포함을 보장하지 않는다. 실제 채택 전에 반복 표집 검증이 필요하다. FPC는 고정 합성 프레임 D에만 적용한다. 아래는 반올림한 결과이며 개선 구간은 반드시 같은 실행의 paired 차이로 직접 계산한다.

| 평가 방법 | 기준 성공률 | 후보 성공률 | 개선량 %p | paired SE %p | 개선량 군집 95% CI %p |
|---|---:|---:|---:|---:|---:|
| D 원인 조합 균등 정답 | 49.44% | 62.78% | +13.33 | 별도 미계산 | 별도 미계산 |
| D 배포 70:20:10 직접 정답 | 61.83% | 73.17% | +11.33 | 2.51 | [5.07, 17.60] |
| D 전수 대리만 | 67.00% | 82.40% | +15.40 | 해당 없음(고정 대리 전수) | 실제 정답 CI 아님 |
| D 배포 가중 차이 보정 | 58.67% | 72.90% | +14.23 | 1.75 | [9.80, 18.67] |

직접 정답의 기준 개별 CI [48.54%,75.12%], 후보 [63.26%,83.07%]. 차이 보정 기준 [55.81%,61.53%], 후보 [70.04%,75.76%]. paired 개선의 근사 자유도는 직접 정답 5.55, 차이 보정 5.30이다. 보정의 CI 반폭은 약 4.43%p, 직접 정답 6.27%p. 이 구성된 예에서만 반폭이 약 29% 감소했다. D 모집단 전체 실제 정답을 공개한 것이 아니므로 이 한 표본 실현의 편향이나 경험적 포함률이 실제로 작았다는 증거는 아니다. 보정값이 직접값과 다른 것은 정상적인 표집 변동의 결과일 수도 있다. 단일 사례의 좁은 구간만으로 방법 채택을 결정하지 않는다.

### 7.4 독립 보류판 H — 원인 비중은 같아도 스펙트럼이 달라질 수 있다

새 운영 모드의 독립 실행 12개, 실행당 A 7, B 2, A+B 1개 에피소드, 전체 120개. 목표 비중은 동일 70:20:10으로 고정한다. H는 D와 별개로 구성한 합성 외부 검증 예이며 같은 대상 프레임에서 나온 독립 단순 무작위 표본이라고 주장하지 않는다. 여기서는 새 운전 모드에 대한 독립 실행 표본이라는 가정 아래 실행별 paired t 구간을 계산한다. D는 고정 유한 프레임, H는 새 운전 모드의 실행 모집단이라는 추론 범위가 다르다.

| H 독립 실행 | 기준 A/7 | 후보 A/7 | 기준 B/2 | 후보 B/2 | 기준 A+B/1 | 후보 A+B/1 |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 4 | 1 | 1 | 0 | 1 |
| 2 | 6 | 4 | 1 | 2 | 0 | 0 |
| 3 | 4 | 3 | 1 | 1 | 0 | 0 |
| 4 | 5 | 4 | 2 | 2 | 1 | 1 |
| 5 | 5 | 3 | 1 | 1 | 0 | 1 |
| 6 | 6 | 5 | 1 | 1 | 0 | 1 |
| 7 | 4 | 4 | 1 | 2 | 0 | 0 |
| 8 | 5 | 3 | 1 | 1 | 0 | 1 |
| 9 | 6 | 4 | 2 | 2 | 1 | 1 |
| 10 | 5 | 4 | 1 | 1 | 0 | 0 |
| 11 | 4 | 3 | 1 | 2 | 0 | 0 |
| 12 | 6 | 4 | 2 | 2 | 1 | 1 |
| 합계 | 61 | 45 | 15 | 18 | 3 | 7 |

H 직접 배포 가중 기준=79/120=65.83%, 후보=70/120=58.33%, paired 개선=-7.50%p. 12개 독립 실행에서 SE=2.50%p, t_11 반폭=5.50%p, 95% CI [-13.00,-2.00] %p. 기준 개별 구간 [56.66%,75.00%], 후보 [51.79%,64.88%].

A 층의 변화는 D +10.00%p 대 H -16/84=-19.05%p. B는 H +3/24=12.50%p, A+B는 H +4/12=33.33%p. 원인 조합 비중 p가 동일함에도 조건부 개선이 달라지는 스펙트럼 변화의 구성 예다.

독립 D 보정 추정과 H 직접 추정의 차이 gamma=Delta_H-Delta_Ddiff=-21.733%p. 가정된 독립성 아래 V_gamma=V_H+V_Ddiff를 쓰고 두 분산의 근사 자유도를 결합하면 SE≈3.054%p, 자유도≈16.30, 95% CI [-28.20,-15.27] %p이다. D와 H의 추정 대상이 명시적으로 다르므로 이는 전이 가정에 대한 차이 검토이고 한 모집단의 estimator 편향 검정과 같지 않다. 예를 들어 사전 허용 전이 오차 5%p를 임의로 정하면 이 사례의 구간은 허용 범위를 벗어난다. 실제 AMS 허용 오차 승인값: not found.

### 7.5 실행 가능한 전체 계산 코드

아래 코드는 D와 H의 모든 합계·정답 직접 재가중·대리 보정·군집 신뢰구간 및 전이 차이를 재현한다. NumPy와 SciPy가 필요하다. D/H의 모든 행은 가상의 실행별 합계다.

~~~python
import numpy as np
from scipy.stats import t

# 각 행 [gold baseline, gold candidate, proxy baseline, proxy candidate]
# 각 실행 분모=10 episode. 층 순서 A-only, B-only, A+B
D = np.array([
    [[5,7,6,8],[9,9,10,10],[6,8,7,9],
     [8,8,8,9],[5,6,6,7],[9,10,10,10]],
    [[3,5,4,6],[7,7,8,8],[4,6,5,7],
     [6,7,6,8],[3,5,4,6],[7,8,8,9]],
    [[1,3,2,5],[4,6,5,7],[2,3,3,5],
     [5,6,6,8],[2,4,2,5],[3,5,4,7]]
], dtype=float) / 10

M = np.array([70,20,10])
p = M / M.sum()
n = np.array([6,6,6])
# full finite frame means, columns: baseline, candidate
mu = np.array([[.75,.88],[.55,.75],[.35,.58]])

def strat_se_df(x):
    # x shape: 3 strata x 6 independent run clusters
    v = p*p*(1-n/M)*x.var(axis=1, ddof=1)/n
    se = np.sqrt(v.sum())
    df = v.sum()**2 / np.sum(v*v/(n-1))
    return se, df

def ci(est, se, df):
    half = t.ppf(.975, df)*se
    return np.round(100*np.array([est,se,est-half,est+half]), 2)

for j in (0,1):
    y = D[:,:,j]
    f = D[:,:,j+2]
    r = y-f
    direct = p @ y.mean(axis=1)
    proxy = p @ mu[:,j]
    corrected = proxy + p @ r.mean(axis=1)
    print("arm", j, "macro", 100*y.mean(), "proxy", 100*proxy)
    print("direct", ci(direct, *strat_se_df(y)))
    print("corrected", ci(corrected, *strat_se_df(r)))

d = D[:,:,1]-D[:,:,0]
f = D[:,:,3]-D[:,:,2]
r = d-f
direct_delta = p @ d.mean(axis=1)
proxy_delta = p @ (mu[:,1]-mu[:,0])
corr_delta = proxy_delta + p @ r.mean(axis=1)
print("macro delta", 100*d.mean())
print("direct paired", ci(direct_delta, *strat_se_df(d)))
print("corrected paired", ci(corr_delta, *strat_se_df(r)))

# H columns [A old, A new, B old, B new, AB old, AB new]
H = np.array([
    [5,4,1,1,0,1],[6,4,1,2,0,0],[4,3,1,1,0,0],
    [5,4,2,2,1,1],[5,3,1,1,0,1],[6,5,1,1,0,1],
    [4,4,1,2,0,0],[5,3,1,1,0,1],[6,4,2,2,1,1],
    [5,4,1,1,0,0],[4,3,1,2,0,0],[6,4,2,2,1,1]
], dtype=float)
hb = H[:,::2].sum(axis=1)/10
hc = H[:,1::2].sum(axis=1)/10
hd = hc-hb
G = len(H)

def h_stats(x):
    return ci(x.mean(), x.std(ddof=1)/np.sqrt(G), G-1)

print("H baseline", h_stats(hb))
print("H candidate", h_stats(hc))
print("H paired", h_stats(hd))

# Independent transfer contrast (D fixed frame vs new H population)
s1, df1 = strat_se_df(r)
s2 = hd.std(ddof=1)/np.sqrt(G)
v1,v2 = s1*s1,s2*s2
df_gap = (v1+v2)**2/(v1*v1/df1+v2*v2/(G-1))
gap = hd.mean()-corr_delta
print("H-D", ci(gap,np.sqrt(v1+v2),df_gap))
print("H counts", H.sum(axis=0))
print("D counts", D.sum(axis=1)*10)

# 선택사항: 층 안에서 한 실행을 제거하고 점추정만 다시 계산.
# 여기서는 원래 목표 p 및 full-frame proxy mean은 유지한다.
loo = []
for h in range(len(p)):
    for g in range(n[h]):
        means = r.mean(axis=1).copy()
        means[h] = np.delete(r[h],g).mean()
        loo.append(proxy_delta + p @ means)
print("corrected leave-one-cluster-out %p",
      np.round(100*np.array([min(loo),max(loo)]),2))
~~~

코드에서 CI 출력 순서는 점추정, SE, 하한, 상한(×100 스케일)이다. 본문 표는 군집 합계 기준의 계산이다. 마지막 leave-one-out은 진단을 위한 추가 코드이며 본문에서 외부 실측 결과로 보고하지 않았다.

### 7.6 무엇이 방법을 무효화하는가?

| 판정 대상 | 무효/보류 조건 | 필요한 후속 증거 |
|---|---|---|
| 원인 균등 재가중의 계산 구현 | 알려진 전체 유한 모집단을 반복 확률표집할 때 추정 평균이 참값과 맞지 않음 | 완전한 합성 모집단과 수천 회 반복 표집으로 설계 편향 및 Monte Carlo 오차 확인 |
| 독립 군집 CI | 실제 설계 재현 모의시험에서 nominal 포함률 미달 또는 희귀층 삭제에 극심하게 민감 | 더 많은 독립 군집, 적합한 설계 분산/반복 가중치, 보수적 판단 |
| PPI 효율성 | 동일 비용에서 직접 정답 추정보다 구간이 좁아지지 않거나 실제 포함률 악화 | 대리 residual 분산, 층별 covariance, 검증 비용 비교; 필요 시 직접 정답 추정으로 회귀 |
| 외부 전이 | H-D 차이가 사전 허용 오차를 벗어나거나 주요 원인별 효과가 바뀜 | 운전 모드/동시성/심각도 층 추가, 외부 정답 재수집 |
| 후보 개선 | 독립 확증 H에서 개선 하한이 계약보다 낮거나 악화가 확인됨 | 현재 기준 유지, 탐색 연구로 환원 |
| 해결의 인과적 귀속 | 자연 회복·승인된 정비·다른 정책 조치가 후보 효과로 채점됨 | 동일 외생 사건의 적절한 기준·무조치 실행과 명시적 개입 기록 |

이 예제에서는 원인 조합 균등 D만 보면 개선으로 보이며 대표성 재가중 및 대리값 보정도 개선을 보인다. 하지만 H에서는 실제 악화가 확인된다. 따라서 **D의 유한 프레임 추정 방법이 잘못됐다는 증거가 아니라 D를 H로 전이할 조건이 실패하는 경우**를 보여준다. 채택 판정은 보류/기각. 실제 AMS 후보의 성능 개선 여부에 대해서는 not found. 방법적 근거: https://arxiv.org/html/2406.04291 ; https://doi.org/10.1503/cmaj.221802 ; https://doi.org/10.1016/j.jeconom.2022.04.001 ; https://www.bmj.com/content/380/bmj-2022-071058.full .

## 8. 프로젝트에 추가할 평가 원장과 연구 승격 계약

기존 E101의 population_frame/inclusion/decision/evaluation/study_claim를 유지하고 아래 사항을 추가한다. 내부 브리프 수치: 62개의 핀과 81개의 채점 가능 사건, 탐지 59/65, 정답 장비 14/71(다수 허용 42/71), 원인 8/71, 연결 레버 7/71, 해결 0/81. 내부 잠정 수치이며 공개 원자료 URL: not found. 기존 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E101/webgpt.md .

62핀·81사건으로 독립 시드/부모 상태 수를 알 수 없고, 서로 다른 분모를 곱해 조건부 종단 성능을 얻을 수 없다. 20건 표적 시험의 원인별 사건 수(설비 6, 소모품 5, 사람 4, 사건 3, 차량 2)를 실제 배포 비중으로 쓰지 않는다. 60번 물리 평가를 60개의 독립 고장으로 세지 않는다. 아래 사항은 제안된 연구 계약이며 실제 원시 원장 검토 결과는 아니다.

| 추가 기록 | 필드 예시 | 이유 |
|---|---|---|
| deployment spectrum | joint_cause_set, severity_band, mode_at_decision, duration_band, eligible_action_at_decision, exposure | 원인 내 분포 차이와 미검증 영역 명시 |
| episode relation | episode_id, event_ids, pin_ids, causal_group, simultaneous_flag, matching_rule_version | 다중 원인 및 반복 핀 중복 제거 |
| cluster structure | independent_parent_id, seed_stream_ids, scenario_id, baseline_hash, arm_ids, overlap_group | 공통 기준 및 여러 군집 차원 |
| probability ledger | frame_id, probability_source, pi_final, draw_q_t, wave_id, selection_rule_hash, rng_seed, candidate_action_propensity | 선택 확률과 행동 확률의 구별 |
| paired gold | policy_0_id, policy_1_id, outcome_0, outcome_1, verified_at, missing_reason, physical_pass, economic_pass | 실제 종단 차이·정답 결측·비용 판정 |
| proxy verification | proxy_version/hash, f0,f1, gold_sample_flag, residual0/1/diff, cost_seconds, calibration_split, support_flag | 차이 보정과 분산/비용 파일럿 |
| evaluation claim | estimand, frame_scope, weights_version, N_event,N_episode,N_pin,G_cluster, CI_method, width, influence_summary, transfer_gap, heldout_id | 지식베이스 증거 범위 |
| confirmatory contract | freeze_time, comparison_family, max_looks, decision_margin, transfer_tolerance, safety_guardrail, resolution_window | 반복 탐색·결과 사후 선택·전이 문제 |

근거와 전이: https://www.bmj.com/content/380/bmj-2022-071058.full ; https://www.bmj.com/content/385/bmj-2023-078378 ; https://doi.org/10.1016/j.jeconom.2022.04.001 ; https://proceedings.mlr.press/v139/kossen21a.html ; https://arxiv.org/html/2406.04291 ; https://doi.org/10.1145/3643693 .

### 8.1 구현 순서 권고

1. 현재 켜진 기준 AMS를 동결하고 모든 적격 사건, 정상 기회와 노출량을 포함하는 표집틀을 만든다. 독립 부모 상태와 외생 시드의 관계를 저장한다.
2. 원인 균등/복합 원인 스트레스 시험을 기존 방식으로 유지하되 결과명에 'challenge' 또는 'stress'를 명시한다. 대표 원인 빈도 원장을 별도 생성한다.
3. 목표 모집단의 비중으로 직접 재가중한 paired 결과와 군집별 영향력 진단을 우선 구현한다. 대표 빈도 없이는 현장 정확도 단정 금지.
4. 저비용 후보 판정 또는 축약 물리 모델을 동결하고 실제 정답을 무작위로 검증한다. residual 분산과 비용을 측정한 뒤 PPI/차이 추정을 실험한다.
5. 보정 방식의 성능을 알려진 합성 전수 모집단에서 반복 표집하여 편향, CI 포함률, 표본 크기 및 효율을 검증한다.
6. 다른 판 및 운전 모드를 독립 보류하고 전이 차이와 가드레일을 평가한다. 고장 원인 빈도, 심각도, 동시성, 정비 승인 상태의 변화도 기록한다.
7. 확률 원장 없는 휴리스틱 선택과 적응형 조기 종료는 탐색으로 남긴다. 확증 연구는 사전에 동결한 평가로 수행한다.

이 순서는 저비용 모형 정확도가 낮을 가능성도 허용한다. 대리 판정의 비용 절감보다 실제 해결의 정답성과 평가 독립성이 우선이다. https://proceedings.mlr.press/v139/kossen21a.html ; https://doi.org/10.1126/science.adi6000 ; https://arxiv.org/html/2406.04291 ; https://doi.org/10.1503/cmaj.221802 ; https://doi.org/10.1145/3643693 .

### 8.2 한계 및 not found 정리

- 실제 TAKT 배포 목표 모집단의 원인별/동시 원인별 발생률, 사건·핀·독립 시드 관계, 현재 포함확률: not found.
- 실제 후보의 물리·경제 기준 대비 paired 사건별 결과 및 승인된 정비를 통제한 조치 효과: not found.
- AMS에 대해 검증된 저비용 대리판정의 residual 분산, 고비용 평가 원가, 절약 배수 및 필요 독립 실행 수: not found.
- 외부 공개 자료에서 대표 발생률과 동일 사건의 기준/후보 진단–조치–해결–경제 결과를 모두 제공하는 자료: not found.
- CRSS 2016–2024 매뉴얼의 세부 변수·최신 2024 실표본 층별 계수, Open Bandit 데이터의 상세 재사용 라이선스, PhysioNet의 전체 비공개 시험 원자료 및 CARE v6 라이선스 값의 직접 렌더링: 이번 조사 범위에서 not found 또는 접근 실패.
- 2026 Hong et al. 및 Kluger–Bates 연구의 동료평가 게재처: not found; 프리프린트로 취급했다.
- 사례의 70:20:10 비중, 18개 정답 검증 군집, 12개 보류 군집, 대리값 평균, 가상의 5%p 전이 허용 한계는 이 보고서가 명시적으로 선택한 예시이다. 프로젝트가 승인한 수치가 아니다. 예제의 실제 계산은 수행했지만 완전 합성 전수 정답 생성 및 반복 포함률 검증, 실제 AMS 정책 재실행, 공개 데이터 원시 파일 다운로드·재평가는 수행하지 않았다.

## 9. 최종 대응표 — 이웃 분야 · 최근 동향이 우리 사례에서 바꾸는 것

| ID | 이 시각에서 바꿀 것 | 적용 수준 | 근거 URL |
|---|---|---|---|
| E101-ADJ-01 | 원인 비중 외에 심각도·모드·동시성의 스펙트럼을 기록하고 층내 전이 검증 | 우선 채택 | https://doi.org/10.1503/cmaj.221802 ; https://www.bmj.com/content/380/bmj-2022-071058.full |
| E101-ADJ-02 | 다중 원인 집합 정확도·원인별 재현율·조치 효용의 분모를 따로 저장 | 우선 채택 | https://doi.org/10.1088/1361-6579/ac79fd ; https://moody-challenge.physionet.org/2021/ |
| E101-ADJ-03 | 실제 대표 모집단의 사건 프레임과 희귀 고장 시험의 확률 설계를 별도 관리 | 우선 채택 | https://www.nhtsa.gov/crash-data-systems/crash-report-sampling-system ; https://doi.org/10.21949/krxa-cb93 ; https://www.nature.com/articles/s41586-023-05732-2 |
| E101-ADJ-04 | 가속 생성기의 위험 점수와 실제 표집/경로 확률을 분리; 양의 지원집합 보장 | 조건부 도입 | https://www.nature.com/articles/s41586-023-05732-2 ; https://doi.org/10.1038/s41467-023-37677-5 ; https://proceedings.mlr.press/v139/kossen21a.html |
| E101-ADJ-05 | 독립 실행의 공동 짝차이, 군집 크기·영향력·삭제 민감도 및 실제 포함률 검사 | 우선 채택 | https://doi.org/10.1016/j.jeconom.2022.04.001 ; https://doi.org/10.1002/jae.2969 ; https://arxiv.org/abs/2606.03656 |
| E101-ADJ-06 | 적은 시드의 분포/구간 보고와 배포 가중 평균 분리; IQM은 보조 지표로만 | 우선 채택 | https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://github.com/google-research/rliable |
| E101-ADJ-07 | 관찰 회복과 개입 효과 분리, 로그 행동확률과 사건 포함확률 분리, 적응형 확증 제한 | 우선 채택 | https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; https://doi.org/10.1145/3643693 |
| E101-ADJ-08 | 전수 저비용 판정+확률적 고비용 검증의 층화 차이 추정; 동일 예산의 구간 폭과 포함률 검증 | 파일럿 후 조건부 채택 | https://doi.org/10.1126/science.adi6000 ; https://arxiv.org/html/2406.04291 ; https://doi.org/10.1162/99608f92.f95a1dd2 |
| E101-ADJ-09 | 다회차 적응형 검증은 별도 연구로 분리 | 최신 연구 후보, 프리프린트 | https://arxiv.org/abs/2602.16933 |
| E101-ADJ-10 | 실제 설비·정상/이상 구간·라벨 버전·미사용 기관 검증을 공개 자료로 교육/검증 | 구현 검증용 | https://doi.org/10.3390/data9120138 ; https://zenodo.org/records/15846963 ; https://physionet.org/content/challenge-2021/1.0.3/ |
| E101-ADJ-11 | 최소 고장 건수가 아니라 원하는 독립 군집 정밀도·전이 허용오차를 사전 계약 | 우선 채택 | https://doi.org/10.1136/bmj-2023-074821 ; https://www.bmj.com/content/385/bmj-2023-078378 |
| E101-ADJ-12 | 동일 원인 비중의 보류판에서도 전이 실패를 반증할 수 있어야 함; 배포 성능은 확증 후만 승격 | 필수 채택 | https://doi.org/10.1503/cmaj.221802 ; https://www.bmj.com/content/380/bmj-2022-071058.full ; https://arxiv.org/html/2406.04291 |
