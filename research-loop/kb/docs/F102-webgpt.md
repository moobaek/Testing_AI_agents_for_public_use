---
id: F102-webgpt
question_id: F102
domain: factory-sim
source: webgpt
title: 대표 센서를 고른 뒤 고장 신호가 사라지는 조건
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — PCA 대표 센서 단계
---
# F102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F102 연구보고서 — 주성분에서 물리 센서를 선택할 근거와 고장 민감도 보존 검증

조사일: 2026-11-28. 대상: TAKT 공장 시뮬레이터의 AMS 중 대표 센서 선정 단계. 일반 웹 검색, 출판사·학술 저장소·데이터 제공기관 원문 조회, 논문 표 재계산 및 독립적인 합성 데이터 실험으로 작성. 딥리서치 미사용.

## 0. 요약 및 판정

**결론: 조건부 채택. PCA는 후보 센서의 정보 중복을 찾고 정상 상태의 저차원 구조를 표현하기에는 근거가 충분하다. 그러나 정상 분산을 많이 설명하는 센서가 고장 검출, 고장 설비 식별 또는 레버 선택에도 최적이라는 결론은 성립하지 않는다.** 대표 센서 선택을 정상 분산 보존과 고장 민감도 보존이라는 서로 다른 목적의 최적화로 설계해야 한다. 근거: Jolliffe (1972, 1973), JRSS C: https://doi.org/10.2307/2346488 , https://doi.org/10.2307/2346300 ; Qin (2003), Journal of Chemometrics: https://doi.org/10.1002/cem.800 ; Ghosh, Ramteke & Srinivasan (2014), Computers & Chemical Engineering: https://doi.org/10.1016/j.compchemeng.2013.09.014 .

특히 직접적인 반도체 근거가 있다. Wise, Gallagher, Butler, White Jr. & Barna (1997), IFAC Proceedings Volumes 30(18), 35–42, LAM 9600 금속 에칭 장비 연구에서 세 센서 계통을 단독 및 조합으로 비교했다. 전체 19개 비교 가능 고장에 대해 전역 웨이퍼 평균 PCA에서 전체 계통 11/19, 장비 상태+RF 계통 15/19였다. 해당 조합의 성능은 데이터 전처리와 정상 학습 범위에 따라 달라졌다. 이 결과는 계통 제거가 유효할 수 있다는 증거이며, 특정 로딩 순위 규칙의 검증은 아니다. 원문 표 2·3: https://eigenvector.com/Docs/Sensitivity.pdf ; 출판 기록: https://doi.org/10.1016/S1474-6670(17)42377-9 .

AMS 권고:

- PCA 대표 센서를 폐기하지 말고 부호 불변 점수·부분공간 안정성·중복 제어를 추가한다.
- 정상 상태를 설명하는 대표 센서와 고장별 잔차·차분·물리적 증상을 감시하는 보존 센서를 분리한다.
- 대표 센서 선택의 판정은 누적 설명분산이 아니라 같은 오경보 조건에서 보존된 사건 검출 및 설비 식별 민감도로 한다. 정답 사건 수, 채널 수, 검출 시간, 오경보, 불확실성을 함께 기록한다.
- 선택기가 제외한 전체 센서는 초기에는 로그에서 계속 수집한다. 감시 경로를 축소하는 실험과 실제 센서 철거를 분리한다.
- 신규 고장·새 레시피·다른 시드·정비 이후 상태에서 검증 실패하면 축소를 보류하고 전체 감시 또는 대체 센서로 복귀한다.

위 다섯 항목은 이 보고서의 설계 제안이며 문헌에서 보장된 AMS 성능이 아니다. 설비 식별 개선량, 실제 시간 절감량, 12공정 공통 적정 센서 보존율: not found.

### 0.1 근거 구분 및 조사 범위

| 구분 | 이 문서에서의 의미 |
|---|---|
| 확립 | 수학적 성질, 정식 정의, 또는 원 논문·공식 데이터에서 직접 확인한 결과 |
| 관행·방법 후보 | 연구에서 쓰였거나 적용 가능하지만 AMS에 그대로 성립한다는 보장은 없는 방법 |
| 조건부·미검증 | 정상 복원과 고장 진단 사이의 전이, 다른 장비·미지 고장에 대한 일반화 등 |
| 제안·자체 계산 | 본 보고서의 설계, 예시 수치, 논문 표 산술 또는 직접 실행한 합성 실험 |
| not found | 조사 범위에서 근거, 수치, 원시 파일, 명시적 사용 조건 또는 재현 결과를 확인하지 못함 |

검색은 PCA 변수 제거, 부호·회전 불확실성, sparse sensor placement, process monitoring variable selection, semiconductor etch measurement selection, SECOM, Tennessee Eastman의 조합으로 수행했다. 체계적 문헌고찰의 완전한 검색·선정 프로토콜을 수행한 것은 아니다. 일부 출판사 및 PMC 페이지는 열기 시 403/보안 확인으로 제한되어 검색에 제공된 초록·본문 일부와 대체 공개 기록을 사용했다. 특히 에칭 1997년 원문은 전문 텍스트와 표를 열어 읽었으나 PDF 페이지 스크린샷은 캐시 오류로 실패했다. 아래 표는 텍스트 추출의 합계 행과 열 설명을 대조한 것이며 도형 기호의 개별 재판독은 하지 않았다.

## 1. (a) 결정 대상, 관측 단위와 결정 시 정보

### 1.1 TAKT의 실제 병목과 연구 질문의 경계

사용자가 제공한 내부 상황(외부 논문으로 검증되지 않은 프로젝트 측정, 내부 프로젝트 자료 01-FACTORY-SIM-BRIEF.md 6–31행):

| 단계 | 현재 분자/분모 | 해석 |
|---|---:|---|
| 고장 검출 | 59/65 | 사건 검출 평가 모집단 |
| 올바른 설비 | 14/71 | 단일 설비 선택 |
| 복수 설비 허용 | 42/71 | 단일 선택과 동일한 정책은 아님 |
| 올바른 원인 | 8/71 | 원인 후보 평가 |
| 레버 연결 | 7/71 | 레버 연결 평가 |
| 실제 해결 | 0/81 | 최종 해결 평가 |
| 상위 의심 설비가 실제 설비 | 16/92 | 별도 집계 |
| 정답 설비 직접 정비 시 물리적 해소 | 5/5 | 제한된 개입 실험 |

고정 지점 62개, 평가 가능 사건 81개, 후보 개입 모의 약 79초, 의사결정 시간 예산 120초는 동일한 내부 맥락이다. 분모가 서로 다르므로 이 비율을 곱해 단일 퍼널 전환확률을 만들지 않는다. 내부 자료의 공개 URL: not found (사용자 제공 자료). 센서 선택으로 설비 정답률이 얼마나 개선되는지, 후보 모의 횟수가 늘어나는지는 현재 실측 자료가 없어 not found.

PCA 대표 센서의 역할은 **어떤 센서의 관측을 유지하면 현재 의사결정에 필요한 고장 정보를 최대한 잃지 않는가**로 제한한다. 고장 원인의 인과식별, 정비 가능 여부, 레버의 실제 물리·경제 효과는 후속 단계에서 따로 검증한다. 변수 기여도와 고장 재구성·식별 가능성의 구분은 Qin (2003), Journal of Chemometrics 17, 480–502, https://doi.org/10.1002/cem.800 참조. 실제 상태감시 프로그램의 상위 기준으로 ISO 17359:2018(3판, 기계 상태감시·진단 일반 지침), https://www.iso.org/standard/71194.html 를 참조하되, 이 규격이 PCA 로딩 임계치나 센서 선택 수를 정한다고 주장하지 않는다.

### 1.2 관측 단위 및 계약

다음은 AMS 적용을 위한 제안이다.

| 항목 | 정의 |
|---|---|
| 물리 센서 j | 자산 ID, 측정 지점, 센서 ID, 물리량, 단위가 있는 실제 측정원. 동일 센서의 평균·차분·주파수 요약을 여러 센서로 세지 않음 |
| 관측 채널 | 결정 시점에 별도로 읽을 수 있는 원시 신호. 스펙트럼 피크나 제어기 태그는 물리 센서 한 개와 반드시 일대일이 아님 |
| 특징 | 한 채널 또는 복수 채널에서 계산한 값. 평균, 기울기, 잔차, 지연항 등. 특징 축소와 물리 채널 축소를 따로 기록 |
| 기본 행 i | (실행 ID, 설비, 레시피 단계, 운전 상태, 결정 시각 t)에서 과거 창으로 얻은 특징 벡터 |
| 독립 평가 단위 | 고장 주입 사건 e 또는 정상 평가 창/웨이퍼/독립 실행. 동일 사건의 수백 샘플을 수백 사건으로 세지 않음 |
| 선택 결정 | 상태 s, 장비 유형, 사용 가능한 채널 집합 J에 대해 유지할 실제 채널 집합 S와 특징 집합을 산출 |
| 입력 단위 | 원래 센서 단위(예: Pa, °C, W, A, s); PCA 입력은 학습 정상 자료로 표준화한 무차원 값 |
| 결과 | 선택 ID, 정상 설명분산, 부분공간 안정성, 사건 민감도, 미지 고장 평가, 설비 귀속, 오경보 및 시간 비용 |

결정 시점 정보 집합을 $\mathcal I_t=\{x_j(u):u\le t,\; j\in J,\;s(u),\text{당시 공개된 레시피·설비·정비 상태}\}$로 정의한다. 특징 창 길이 $W_s$와 샘플 간격 $\Delta_s$의 단위는 초 또는 시뮬레이터 틱(실제 공장 맵의 틱-초 변환: not found). $x_j$의 미래값, 사후 확정된 고장 시작·종료·정답 설비, 미래 수율, 조치 이후의 결과를 실시간 선택기에 넣지 않는다. 훈련용 정답은 과거 실행에만 사용한다. 배치 종료 후 전체 파형을 이용하는 오프라인 분석과 진행 중 경보를 구분한다. Nomikos & MacGregor (1995), Technometrics 37(1), 41–59, https://doi.org/10.1080/00401706.1995.10485888 ; 실제 반도체 예제의 웨이퍼 평균/정렬 방식: https://eigenvector.com/Docs/Sensitivity.pdf .

상태 분리: AMS의 off/idle/full power/ramp-up 및 필요 시 레시피 단계별 정상 기준을 사용하되 데이터가 희소한 상태는 전체 모델에서 무조건 분리하지 않는다. 상태 추정 불확실성·전이 구간을 기록한다. 공통 및 상태별 모델을 독립 검증하는 설계는 본 보고서 제안이다. 에칭 실험에서 서로 다른 시기의 평균·공분산 변화 및 국소 모델의 유리함이 보고된 것은 이를 뒷받침하는 사례이지 모든 상태에 대한 일반 법칙은 아니다. 출처: https://eigenvector.com/Docs/Sensitivity.pdf .

## 2. (b) 수학적 정의와 선택 방법

### 2.1 PCA와 물리 변수 선택은 다른 문제

정상 훈련 데이터 $X\in\mathbb R^{n\times p}$, 행은 관측, 열은 물리 채널로 먼저 가정한다. $n$은 관측 수, $p$는 후보 채널 수, $\mu_j,\sigma_j$는 정상 훈련 평균 및 표준편차(원래 물리 단위). 표준화 행렬 $Z_{ij}=(X_{ij}-\mu_j)/\sigma_j$는 무차원이다. $\sigma_j=0$이면 일반 표준화에서 제외하되 센서가 정상에서 상수이고 고장에서만 변화하는지 별도 규칙으로 검사한다. 임의로 제거하면 안 된다는 것은 이 연구의 안전 설계 제안이다.

$$
R=\frac{Z^\top Z}{n-1}=P\Lambda P^\top,\quad
\Lambda=\mathrm{diag}(\lambda_1,\ldots,\lambda_p),\quad
\lambda_1\ge\cdots\ge\lambda_p\ge 0,\quad P^\top P=I.
$$

$P=[v_1,\ldots,v_p]$의 열은 단위 고유벡터, $\lambda_\ell$은 표준화된 정상 분산이며 무차원이다. 정상 PCA의 처음 $r$개 축으로 $P_r=[v_1,\ldots,v_r]$라 할 때:

$$
t=P_r^\top z,\qquad
\widehat z=P_rt,\qquad
\mathrm{CPV}(r)=\frac{\sum_{\ell=1}^{r}\lambda_\ell}{\sum_{\ell=1}^{p}\lambda_\ell}.
$$

$t$는 PC score 벡터이며 물리 센서가 아니다. 공분산 PCA는 센서 단위·스케일의 영향을 받으므로 이기종 물리량을 섞을 경우 정상 훈련 표준화 또는 사전에 정의한 계측 노이즈 가중치를 명시한다. 확립 근거: Jolliffe & Cadima (2016), Philosophical Transactions of the Royal Society A 374, 20150202, https://doi.org/10.1098/rsta.2015.0202 , https://pmc.ncbi.nlm.nih.gov/articles/PMC4792409/ ; Wise et al. (1997), 식 1–6, https://eigenvector.com/Docs/Sensitivity.pdf .

PCA는 고정 차원에서 선형 정상 데이터 복원 오차를 최소화하고 설명분산을 최대화한다. 실제 센서 일부를 남기는 문제는 센서 행 선택 행렬 $C_S\in\{0,1\}^{m\times p}$를 찾는 별도 문제이다. $m=|S|$이며 관측은 $y=C_Sz$. 모든 변수를 사용해 PC만 $r$개 남기면 물리 입력은 여전히 $p$개다. 실제 변수 제거 연구의 근거: Jolliffe (1972), JRSS C 21(2), 160–173, https://doi.org/10.2307/2346488 ; Jolliffe (1973), JRSS C 22(1), 21–31, https://doi.org/10.2307/2346300 ; Manohar, B. W. Brunton, Kutz & S. L. Brunton (2018), IEEE Control Systems Magazine 38(3), 63–86, https://doi.org/10.1109/MCS.2018.2810460 , https://arxiv.org/abs/1701.07569 .

### 2.2 부호 불변 로딩 점수

고유벡터 $v_\ell$ 및 $-v_\ell$는 동일한 PCA 해를 준다. 부호가 바뀌어도 복원값과 설명분산은 변하지 않는다. 따라서 signed loading의 합이나 양수 로딩만 고르는 방법은 부호 반전으로 다른 센서를 선정할 수 있다.

다음 세 점수를 구분한다.

$$
a_j=\max_{\ell\le r}|v_{j\ell}|,\quad
h_j=\sum_{\ell=1}^{r}v_{j\ell}^{2}=[P_rP_r^\top]_{jj},\quad
c_j=\sum_{\ell=1}^{r}\lambda_\ell v_{j\ell}^{2}.
$$

$a_j$는 축별 최대 절대 계수, $h_j$는 부분공간 leverage(0~1, 전체 합 $r$), $c_j$는 표준화된 변수 j의 retained-PC 설명분산(정상 상관행렬 PCA에서는 0~1, 전체 합은 retained 고유값 합)이다. 문헌에 따라 loading이 고유벡터 계수 또는 $\sqrt{\lambda_\ell}v_{j\ell}$ 상관 로딩을 뜻할 수 있으므로 구현에 반드시 정의를 저장한다. $\operatorname{corr}(Z_j,t_\ell)=\sqrt{\lambda_\ell}v_{j\ell}$, $\lambda_\ell>0$인 표준화 PCA에서 성립한다. $a,h,c$는 모두 부호 불변이며, $h$는 동일한 부분공간 안의 임의 직교 회전에도 불변이다. $c$는 고유값까지 함께 변환한 retained covariance의 대각으로 보면 기저 독립적이다. 고유값이 동일한 블록은 그대로 회전해도 불변이다. 이 수식은 PCA 정의로부터의 유도이며, 고장 민감도 점수라는 주장은 아니다. 근거: https://doi.org/10.1098/rsta.2015.0202 ; Fisher et al. (2016), Journal of the American Statistical Association, https://doi.org/10.1080/01621459.2015.1062383 .

### 2.3 부호보다 어려운 문제: 가까운 고유값과 재학습 안정성

인접 고유값이 가까울수록 축 순서와 방향이 작은 교란에 민감해질 수 있다. 완전히 같은 고유값에서는 개별 축을 식별할 수 없고 해당 부분공간만 식별할 수 있다. Yu, Wang & Samworth (2015), Biometrika 102(2), 315–323, https://doi.org/10.1093/biomet/asv008 , https://arxiv.org/abs/1405.0680 의 Davis–Kahan 계열 정리는 고유값 간격과 공분산 교란의 비율로 부분공간 오차를 제어한다. 간단한 경계 분리의 경우 오차의 규모는 $\|\widehat R-R\|/\mathrm{gap}$에 의존한다(정확한 정리의 차원·노름·상수는 원문 조건 참조).

단일 축이 잘 분리된 경우 bootstrap 축의 부호를 다음처럼 맞출 수 있다.

$$
\widetilde v_\ell^{(b)}=\operatorname{sign}((v_\ell^{ref})^\top v_\ell^{(b)})v_\ell^{(b)}.
$$

내적이 0 또는 매우 작으면 부호가 식별되지 않는다. PC 교차가 발생하면 축별 정렬만으로 해결하지 말고 근접한 고유값 블록의 투영행렬을 비교한다. $G=P_rP_r^\top$, $G^{(b)}=P_r^{(b)}(P_r^{(b)})^\top$라 하면 $\|G-G^{(b)}\|_F/\sqrt{2r}$은 0~1의 부분공간 불일치 척도다(동일 rank 가정). 후보 센서의 경험적 선택 빈도:

$$
\widehat\pi_j=\frac{1}{B}\sum_{b=1}^{B}\mathbf1\{j\in S^{(b)}\}.
$$

$B$는 재표본 수, $\widehat\pi_j$는 무차원 확률 추정값이다. 동일 장비의 인접 샘플을 개별 독립 표본처럼 재표본화하지 않고 실행·웨이퍼·정비주기 단위의 block 또는 cluster resampling을 제안한다. 선택 집합 자체가 다른데도 같은 정보군을 대표하는지 별도 확인하기 위해 그룹 선택률도 산출한다. 특정 빈도 기준은 우리 데이터로 정해야 한다. Fisher, Caffo, Schwartz & Zipunnikov (2016), JASA 111(514), 846–860, 축 반전과 bootstrap, https://pmc.ncbi.nlm.nih.gov/articles/PMC5014451/ ; Meinshausen & Bühlmann (2010), JRSS B 72(4), 417–473, 안정성 선택 및 별도 이론 가정, https://doi.org/10.1111/j.1467-9868.2010.00740.x . 이 문서의 재표본 규칙에는 원 안정성 선택의 IID·교환가능성 등 가정이 자동 충족되지 않으므로 이론적 false-discovery bound를 그대로 부여하지 않는다.

### 2.4 상관 센서와 중복 제거: QR, 조건수, 그룹 보호

정상 복원 목적에서는 $z\approx P_rt$일 때

$$
y=C_SP_rt+\epsilon,\quad
A_S=C_SP_r,\quad
\widehat t=A_S^\dagger y,\quad
\widehat z=P_r\widehat t.
$$

$A_S$는 $m\times r$, $\epsilon$은 표준화 측정 노이즈, $\dagger$는 Moore–Penrose 역행렬. $m\ge r$, $\operatorname{rank}(A_S)=r$이면 노이즈가 없고 모델이 정확할 때 저차원 상태를 복원한다. 센서 오차의 독립·동분산 $\sigma_\epsilon^2$ 가정 아래 $\operatorname{Cov}(\widehat t-t)=\sigma_\epsilon^2(A_S^\top A_S)^{-1}$이고, 작은 최소 특이값은 노이즈 증폭 위험을 뜻한다. 이분산이면 $\Omega_S$를 선택 채널의 양의 정부호 노이즈 공분산으로 하여 가중 최소제곱을 사용한다.

$$
\widehat t=(A_S^\top\Omega_S^{-1}A_S)^{-1}A_S^\top\Omega_S^{-1}y .
$$

$P_r^\top\Pi=QR$ 형태의 column-pivoted QR을 수행하면 $\Pi$가 순서화한 열이 원래 센서 번호에 대응한다. 초기에 큰 로딩을 한 그룹에서 중복 선택하는 문제를 피하고 다른 축을 관측하는 후보를 선택하는 방법이다. $m=r$일 때의 pivot 선택 및 $m>r$일 때의 oversampling/추가 선택은 구분한다. 추가 센서에는 다음 D-optimal 형태를 후보로 쓸 수 있다.

$$
\max_{S:|S|=m}\log\det(A_S^\top\Omega_S^{-1}A_S+\eta I_r),\quad \eta>0.
$$

$\eta$는 역행렬 불안정을 줄이는 설계 정규화이며 고정 문헌 상수는 아니다. 이는 상태 복원에 유리한 설계이지 고장 진단 최적화가 아니다. Manohar et al. (2018), IEEE Control Systems Magazine, https://doi.org/10.1109/MCS.2018.2810460 ; 저자 공개본 https://arxiv.org/abs/1701.07569 .

단순히 $|\rho_{ij}|$가 높은 채널 하나만 남기는 방법은 관행적 후보일 뿐이다. 예를 들어 두 센서가 공통 정상변동을 가지면서 한 센서만 드리프트하면 두 센서 차분이 이상 진단에 유용하다. 높은 상관이 고장 모드에서의 상호 대체성을 보장하지 않는다는 것은 아래 2.5의 수학과 5.3의 합성 실험으로 확인한다. 실제 감시에는 위치, 설비 소속, 물리량, 서로 다른 고장 응답, 독립 전원 및 대체 가능성을 구분하는 그룹 규칙을 제안한다. 특히 고장 분리용 차분에 필요한 채널과 독립 보호 채널을 중복으로 분류해 제거하지 않는다. 보편적인 상관 절단점(예: 0.9)은 not found.

Sparse PCA도 대안이다. Zou, Hastie & Tibshirani (2006), Journal of Computational and Graphical Statistics 15(2), 265–286, https://doi.org/10.1198/106186006X113430 은 회귀형 PCA에 희소화 제약을 도입했다. 예시 목적함수:

$$
\min_{A,B:\ A^\top A=I}\|Z-ZBA^\top\|_F^2+
\gamma\sum_{\ell}\|b_\ell\|_2^2+\sum_{\ell}\gamma_{1,\ell}\|b_\ell\|_1.
$$

$A,B\in\mathbb R^{p\times r}$, $b_\ell$은 $B$의 열, $\gamma,\gamma_{1,\ell}$은 비음수 정규화 계수. 여러 축의 비영 계수 합집합이 실제 필요한 센서 집합이다. 희소한 축 하나가 곧 희소한 전체 센서 집합이 되지는 않는다. 정상 복원 기준에서 희소화하는 것과 고장 식별에 맞추는 것도 다르다.

### 2.5 저분산 고장: T²와 Q/SPE를 같이 보존

PCA의 점수 공간 이상과 잔차 공간 이상을 따로 계산한다.

$$
T^2=z^\top P_r\Lambda_r^{-1}P_r^\top z,\qquad
Q=\mathrm{SPE}=\|(I-P_rP_r^\top)z\|_2^2.
$$

$\Lambda_r$은 양의 retained 고유값 대각행렬, $T^2$는 정상 retained 분산으로 정규화된 거리, $Q$는 모델 외 제곱 잔차다. 표준화 입력이면 둘 다 무차원이다. Jackson & Mudholkar (1979), Technometrics 21(3), 341–349, https://doi.org/10.1080/00401706.1979.10489779 ; Qin (2003), https://doi.org/10.1002/cem.800 ; Wise et al. (1997), 식 5·6, https://eigenvector.com/Docs/Sensitivity.pdf .

대표적인 단순화 예(자체 수학 유도): 두 정상 표준화 채널의 상관이 $\rho>0$일 때 정상 공분산 $R=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$, 고유축은 $v_+=(1,1)^\top/\sqrt2$, $v_-=(1,-1)^\top/\sqrt2$, 고유값은 $1+\rho$와 $1-\rho$이다. 고장 이동 $\delta=(a,-a)$는 주축으로 투영되지 않으며 $v_-^\top\delta=\sqrt2 a$. 정상 분산이 작은 차분에서 고장 대비 잡음 비가 커질 수 있다. $\rho=0.99$이면 정상 PC1의 CPV는 99.5%지만 고장 방향은 전부 잔차다. 숫자는 문헌 측정치가 아닌 예시이다. 한 채널을 버리면 두 센서 간 차분은 복원 불가능할 수 있다. 관련 이론과 에칭 측정 근거: Wise, Ricker, Veltkamp & Kowalski (1990), Process Control and Quality 1, 41–51, https://eigenvector.com/Docs/PCA_Monitoring_Theoretical_Basis.pdf ; https://eigenvector.com/Docs/Sensitivity.pdf .

알려진 평균 이동 $\delta_f$에 대해 이상 지수의 추가 기대값은 동일 공분산의 가산 평균 이동 모델 하에서

$$
\Delta E[T^2]=\sum_{\ell\le r}\frac{(v_\ell^\top\delta_f)^2}{\lambda_\ell},\qquad
\Delta E[Q]=\|(I-P_rP_r^\top)\delta_f\|^2.
$$

여기서 $\delta_f$는 정상 대비 무차원 평균 이동이다. 공분산 변화, 비선형, 시변 또는 지속시간이 짧은 고장은 이 단순 평균 모델에서 벗어난다. $Q$가 큰 정상 잔차 방향과 작은 고장 잔차 방향을 한꺼번에 합산하면 고장 신호가 희석될 수 있다. 저분산 방향을 무조건 역분산 가중하는 것도 측정 해상도·수치 오차를 증폭할 수 있으므로 regularization과 독립 검증이 필요하다. 원리 출처: https://doi.org/10.1002/cem.800 ; 실증 및 조건부 선택: https://doi.org/10.1016/j.compchemeng.2013.09.014 .

경보의 임계치를 훈련 데이터에서 확정하고 평가 데이터를 보지 않는다. 예를 들면 정상 검증 자료에서 한 개의 결합 점수 $u=\max(T^2/q_T,Q/q_Q)$의 경험적 $(1-\alpha)$ 분위수를 $h$로 설정하고 $u>h$를 경보로 한다. $q_T,q_Q$는 훈련 정상 자료의 양의 기준 분위수, $\alpha$는 설계 오경보 수준(0~1)이다. 이는 본 보고서의 간단한 결합 제안으로서 T²와 Q 각각의 99% 임계치 두 개를 적용했을 때 전체 오경보가 정확히 1%라는 잘못된 가정을 피하기 위한 것이다. 샘플 단위 경보율과 웨이퍼·사건 단위 경보율은 분리한다.

### 2.6 고장 민감도 직접 최적화와 설비 귀속

훈련용 고장 자료가 있으면 정상 축에만 의존하지 않고 다음 후보를 이용할 수 있다.

$$
d_f(S)^2=\delta_{f,S}^\top(R_{0,SS}+\eta I)^{-1}\delta_{f,S}.
$$

$R_{0,SS}$는 선택 채널의 정상 표준화 공분산, $\delta_{f,S}=C_S\delta_f$, $\eta>0$는 정규화. 동일 공분산의 평균 이동에 대한 squared Mahalanobis separation의 정규화형으로, 무차원이다. 다른 고장 형태는 실제 검출 지표로 평가한다. 두 원인을 분리하기 위해 $\delta_f$ 대신 $\delta_f-\delta_g$도 평가한다. 센서 선택은 관측 가능한 원인 쌍에 대해서만 식별을 개선할 수 있으며 원인 간 관측 분포가 동일하면 이 점수만으로 구분하지 못한다. 과거 고장에 과적합되는지 미지 고장과 다른 시드에서 평가한다. 참고: Ghosh et al. (2014), https://doi.org/10.1016/j.compchemeng.2013.09.014 ; Brunton, Brunton, Proctor & Kutz (2016), SIAM Journal on Applied Dynamical Systems, 분류 목적 sparse sensing, https://doi.org/10.1137/15M1036713 ; Qin (2003), https://doi.org/10.1002/cem.800 . 위 $d_f$는 이 보고서의 후보 목적함수이며 세 논문의 동일한 알고리즘을 재현했다고 주장하지 않는다.

경보 이후 개별 센서의 기여도 역시 단순 로딩과 다르다. $M$이 $T^2$, SPE 또는 정규화된 결합 지수의 대칭 양의 준정부호 행렬일 때 지수 $I_M(z)=z^\top Mz$. 하나의 센서 방향 $e_j$에서 재구성해 지수를 줄이는 양은

$$
\mathrm{RBC}_j=z^\top Mz-\min_a (z-ae_j)^\top M(z-ae_j)
=\frac{(e_j^\top Mz)^2}{e_j^\top Me_j}
$$

($e_j^\top Me_j>0$, $e_j$는 j번째 단위벡터). $a$는 표준화된 센서 보정 크기, RBC는 지수와 같은 단위. 분모가 0이면 해당 방향으로 그 지수를 줄일 수 없는 경우이며 순위에 유효값을 부여하지 않는다. Alcala & Qin (2009), Automatica 45(7), 1593–1600, https://doi.org/10.1016/j.automatica.2009.02.027 의 reconstruction-based contribution이 전통 기여도의 진단 한계를 분석한다. 단일 센서 큰 고장에 대한 이론적 조건을 다중 물리 고장·복합 설비 원인에 확대해 보장하지 않는다.

AMS에서는 RBC, 고장별 검출률, 물리 설비 매핑을 따로 보관한 뒤 설비 순위를 구성하는 것을 권고한다. 원인과 결과 방향은 자산·공정 연결 관계 및 별도 개입 검증이 필요하다. 5/5 정답 설비 정비 사례는 개입의 물리적 유효성 증거(내부)이고 PCA 기여도의 인과성 증거가 아니다.

### 2.7 선택 목적함수 및 방법 비교

권장 설계는 다음처럼 예산과 고장 제약이 있는 선택 문제이다.

$$
\min_{S\subseteq J}\sum_{j\in S} c_j^{cost}
\quad\text{s.t.}\quad
D_f(S)\ge D_f(J)-\varepsilon_f,\quad
FAR(S)\le FAR(J)+\varepsilon_A,\quad
L_f(S)\le L_f(J)+\varepsilon_L,\quad S\supseteq M_s.
$$

$D_f$는 사건 단위 민감도, FAR은 합의한 단위의 오경보율, $L_f$는 검출 지연(초/틱), $c_j^{cost}$는 채널당 측정·전송·처리 비용 또는 동일 단가, $M_s$는 해당 상태에서 물리적으로 보호해야 할 채널 집합, $\varepsilon$는 사전 합의한 허용 손실. 실제 비용·허용치는 현재 not found. $c_j^{cost}$와 2.2의 설명분산 점수 $c_j$를 혼동하지 않는다. 작은 문제는 전수 조합, 큰 문제는 상관/QR 후보 생성 후 forward/backward ablation, 알려진 고장 부족 시 정상 복원 + 물리적 보호 규칙을 제안한다. 고정 top-N을 생산 정책으로 쓰지 않고 예산 곡선에서 선택한다.

| 방식 | 목적/장점 | 결정적 한계 | 대표 근거 |
|---|---|---|---|
| 절대/제곱 로딩 | 정상 대표 변수 후보, 부호 불변 | 고장 민감도·상호 보완성 보장 없음 | https://doi.org/10.1098/rsta.2015.0202 |
| Jolliffe 변수 제거 | PCA 구조를 크게 바꾸지 않는 원 변수 축소 | 원인 식별이나 고장 유형별 보존 아님 | https://doi.org/10.2307/2346300 |
| PCA+QR | 실제 변수 subset으로 저차원 복원 | 저분산 고장, 노이즈 및 모델오차 | https://doi.org/10.1109/MCS.2018.2810460 |
| Sparse PCA | 희소 로딩으로 해석 | 정상 목적 및 PC별 support 합집합 | https://doi.org/10.1198/106186006X113430 |
| T²+SPE/RBC | 정상 모델 내·외 이상 감시 및 기여 | 경보·설비·원인·레버는 별개 | https://doi.org/10.1002/cem.800 ; https://doi.org/10.1016/j.automatica.2009.02.027 |
| 고장 목표 기반 subset 탐색 | 같은 경보 기준에서 검출 손실 직접 평가 | 알려진 고장에 과적합, 데이터 비용 | https://doi.org/10.1016/j.compchemeng.2013.09.014 ; https://doi.org/10.1002/aic.16497 |

## 3. (c) 공개 수치, 분모·단위, 전이 조건

### 3.1 가장 관련도가 높은 실증: 실제 반도체 금속 에칭

Wise, B. M., Gallagher, N. B., Butler, S. W., White, D. D. Jr., Barna, G. G. (1997). Development and Benchmarking of Multivariate Statistical Process Control Tools for a Semiconductor Etch Process: Impact of Measurement Selection and Data Treatment on Sensitivity. IFAC Proceedings Volumes 30(18), 35–42. 원문: https://eigenvector.com/Docs/Sensitivity.pdf ; https://doi.org/10.1016/S1474-6670(17)42377-9 . 후속 논문(동일 데이터 계열, 독립 공장 복제 아님): Wise et al. (1999), Journal of Chemometrics 13(3–4), 379–396, https://doi.org/10.1002/%28SICI%291099-128X%28199905%2F08%2913%3A3%2F4%3C379%3A%3AAID-CEM556%3E3.0.CO%3B2-N .

원문 1997년 §3, §6–7 및 표 2–3에서 확인한 조건: 장비 상태 후보 40개 태그 중 분석 변수 19개(1초 간격), RFM 70변수(3초 간격), OES 245–800 nm, 세 위치 각 2,042 스펙트럼 채널을 40피크로 요약(분석 특징 120개). RFM 기본주파수 13.56 MHz. 1996년 2·3·4월 세 실험 29·31·33, 129 웨이퍼, 주입 고장 21개 중 전 계통 자료가 있는 19개로 표 비교. 고장은 일부 제어변수의 설정을 의도적으로 바꾸고 해당 측정치를 정상처럼 보이게 재설정한 설계다. 이 사례에서 고장 신호가 정상 변동에 묻힐 수 있으며, 전역 모델과 국소 모델은 정상 학습 범위가 다르다. 출처: https://eigenvector.com/Docs/Sensitivity.pdf .

아래 표는 논문의 합계 행에서 **같은 전처리(웨이퍼 평균)와 PCA**를 사용한 두 종류 모델을 재정리했다. 국소·전역 각각 비교 분모는 19개 고장이다. %는 본 보고서 계산(검출 건수/19); 채널 수는 원문의 분석 특징 수 합이며 실제 하드웨어 개수가 아니다.

| 센서 계통 | 명목 분석 채널 m | 전역 평균 PCA 검출 | 국소 평균 PCA 검출 |
|---|---:|---:|---:|
| 장비 상태 | 19 | 10/19 = 52.63% | 16/19 = 84.21% |
| RF monitoring | 70 | 9/19 = 47.37% | 12/19 = 63.16% |
| OES | 120 | 5/19 = 26.32% | 13/19 = 68.42% |
| 장비 상태 + RF + OES | 209 | 11/19 = 57.89% | 17/19 = 89.47% |
| 장비 상태 + RF | 89 | 15/19 = 78.95% | 16/19 = 84.21% |
| 장비 상태 + OES | 139 | 5/19 = 26.32% | 16/19 = 84.21% |

자료 출처: Wise et al. (1997), Table 2 (단독), Table 3 (조합), 첫 두 전처리 열 그룹 및 각 합계 행. https://eigenvector.com/Docs/Sensitivity.pdf . 원문은 평균/MPCA 결과에서 99% 한계 초과를 고장 검출로 분류하고, 원시 시계열에는 다른 기준을 썼으므로 이 표에 섞지 않았다. 전체 정상 오경보의 동일성·독립 hold-out의 검출율·각 채널 개별 제거 결과: not found.

전역 모델에서는 RF 포함 조합의 15/19가 전체 11/19보다 4건 많고, 국소 모델에서는 반대로 16/19가 전체 17/19보다 1건 적다. 따라서 전체 제거 효과와 최적 계통은 정상 변동 범위 및 전처리에 의존한다. 이러한 현상은 에칭 사례에 대한 것이며 12공정 공통 효과는 not found. 또한 국소 모델은 해당 실험 정상 웨이퍼를 사용했으므로 새 시기 완전 hold-out과 같지 않다. 전역 모델 역시 세 실험의 정상 데이터를 학습했다. 독립적인 다른 장비로의 이전 검증: not found.

### 3.2 기타 제조·공정 근거와 수치의 의미

| 원 연구 | 확인된 결과/조건 | 전이의 한계 |
|---|---|---|
| Jolliffe (1972, 1973), JRSS C | 인공 중복변수 데이터 및 실제 PCA 사례 4개를 이용한 변수 제거. 1973년에는 5가지 방법 비교 | 특정 고장 민감도나 반도체 센서 유지 비율 수치: not found. https://doi.org/10.2307/2346488 ; https://doi.org/10.2307/2346300 |
| Ghosh, Ramteke & Srinivasan (2014), Computers & Chemical Engineering | Tennessee Eastman challenge에 대해 reduced PCA로 오류율 7% 감소, 검출 지연 60 samples 감소라는 저자 보고 | 공개 확인한 초록에서 7%가 상대비율인지 percentage point인지, 전체 사건 수 및 선택 채널 수, 시간 변환 조건은 not found. https://doi.org/10.1016/j.compchemeng.2013.09.014 |
| Onel, Kieslich & Pistikopoulos (2019), AIChE Journal 65(3), 992–1005 | 52 공정 변수의 모의 화학 공정. Table 7의 18개 고장별 선택 변수 수는 1–27개(3, 9, 15번 제외); Table 4 Rieth 자료에서 고장 4는 변수 1개·검출률 100.0%, 고장 3은 변수 10개·검출률 0.4% | 고장별 supervised SVM, 시간샘플 검출률. 52 중 제어변수도 있어 물리 센서 수와 다름. 하나의 고정 공통 subset 성능 아님. https://doi.org/10.1002/aic.16497 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7202572/ |
| McCann & Johnston (2008), UCI SECOM | 1,567 생산 엔티티, 데이터 제공자 명시 591 특징, 불량 104건, 40 특징 선택, 10-fold, 여섯 방법의 보고 BER 33.5–40.1%, 불량 검출률 48.3–59.6% | 라벨은 불량 수율 결과이며 실제 고장 원인·시작 시각·고장 설비가 아님. 물리 채널 매핑·샘플 간격·독립 최신 lot 보존 실험 not found. https://archive.ics.uci.edu/dataset/179/secom |
| Manohar et al. (2018), IEEE Control Systems Magazine | SVD/QR로 센서 선택 및 복원 비교 | 연구 예시는 제조 고장별 유지율의 근거가 아님. AMS에 직접 전이할 수치 not found. https://doi.org/10.1109/MCS.2018.2810460 |

SECOM은 데이터 제작자 McCann, Li, Maguire & Johnston (2010), Proceedings of Workshop on Causality: Objectives and Assessment at NIPS 2008, PMLR 6, 277–288, https://proceedings.mlr.press/v6/mccann10a.html 와 관련된다. UCI 설명의 40-feature/10-fold 기준은 제조 특징 축소의 참조 값이지 PCA 로딩 방식의 결과는 아니다. BER은 $(FNR+FPR)/2=1-(TPR+TNR)/2$로 정의되며 각 %의 분모는 실제 불량 또는 정상 생산 엔티티이다. UCI 표의 ±가 어떤 불확실성 척도인지 명시적 정의는 해당 페이지에서 not found. 원 파일의 실제 열 수와 문서 표기의 차이 가능성은 다운로드 후 확인하도록 한다(이번 보고서에서는 파일 열 수 실측 not found).

### 3.3 전이 조건 및 보편 상수에 대한 결론

- 동일 장비 유형, 센서 위치·정밀도, 샘플링, 정상 상태 및 레시피 정의, 고장 메커니즘·강도·지속시간, 임계치 정의가 가능한 한 같아야 비교할 수 있다. 다르면 재검증한다. 근거: 에칭 연구의 국소/전역 및 전처리 차이 https://eigenvector.com/Docs/Sensitivity.pdf ; ISO 상태감시 지침 https://www.iso.org/standard/71194.html .
- 설명분산 80%, 90%, 95% 같은 절단점을 모든 반도체 고장에 적용할 근거: not found. 부호 안정성·상관 절단점·고유값 gap·bootstrap 선정 빈도·최소 채널 수의 산업 공통 채택값: not found.
- 모든 공정에서 40개 변수 또는 10%만 남겨도 된다는 보편적 보존율: not found. 위 관측 범위는 실험별 산술 결과다.
- 정확한 센서 측정 오차(예: Pa, W), 잡음 공분산 및 실제 AMS의 물리 채널 비용: not found. 표준화 가중치는 정밀도 데이터가 확보된 뒤 따로 보정한다.

## 4. (d) 공개 검증 데이터, ablation, 접근 조건과 한계

### 4.1 1순위: Eigenvector Metal Etch — 실제 다중 스트림 + 발표된 제거 비교

데이터 제공처: https://eigenvector.com/resources/data-sets/metal-etch-data-for-fault-detection-evaluation/ .

제공처에 108 정상 및 21 주입 고장 웨이퍼, 실험 29/31/33, MATLAB structure와 calibration/test/이름/fault_names/variables 필드가 명시되어 있다. 세 MAT 파일은 직접 링크로 제공된다.

| 파일 | 배포 페이지 표시 용량 | URL |
|---|---:|---|
| MACHINE_Data.mat | 2.1 MB | https://eigenvector.com/data/Etch/MACHINE_Data.mat |
| OES_DATA.mat | 4.7 MB | https://eigenvector.com/data/Etch/OES_DATA.mat |
| RFM_DATA.mat | 1.9 MB | https://eigenvector.com/data/Etch/RFM_DATA.mat |

실험 결과 ablation은 3.1의 Wise et al. (1997) Table 2–3에 대응한다. 공개 페이지는 machine variables 필드 길이 21이라고 명시하는 반면 논문 분석 변수는 19개다. 파일의 실제 태그/시간 열 및 제외 변수 일치는 로드 후 확인해야 한다. 논문은 세 계통의 시각 비동기 문제를 지적한다. 파형 시간 정렬 및 동일 웨이퍼 키 조인은 필수 검증 대상이다. 출처: https://eigenvector.com/Docs/Sensitivity.pdf ; https://eigenvector.com/resources/data-sets/metal-etch-data-for-fault-detection-evaluation/ .

접근 조건: 제공기관이 공개 다운로드를 안내하고 있다. 이번 웹 환경의 세 바이너리 링크 호출은 Cache miss, 별도 실행 환경의 다운로드는 DNS 제한으로 실패하여 파일을 직접 분석하지 못했다. 별도의 명시적 공개 라이선스·상업 게임에 재배포할 권리·비식별화 세부 계약은 not found. 다운로드 가능 안내가 상업적 재배포 허락과 같다고 해석하지 않는다.

파서 후보: Gopinadhan (2022), Eigenvector Metal Etch Data Parser – Python, Zenodo, https://doi.org/10.5281/zenodo.5919197 ; https://github.com/jaganadhg/egvsemicon (코드 Apache-2.0). 원시 측정 데이터 라이선스는 파서 코드 라이선스와 별개다. 이 파서를 실행해 확인한 결과: not found.

### 4.2 2순위: SECOM — 대규모 실제 제조 특징 축소 검증

McCann & Johnston (2008), UCI Machine Learning Repository, https://doi.org/10.24432/C54305 ; https://archive.ics.uci.edu/dataset/179/secom . CC BY 4.0(저작자 표시, https://creativecommons.org/licenses/by/4.0/). 파일과 클래스·테스트 시각이 공개되며 NaN이 포함된다. 논문의 40-feature baseline과 비교할 수 있다. 그러나 센서별 위치 및 물리 단위, 고장 원인·설비 ID, 원시 고주파 시간 이력 및 결정 시점에 실제로 각 변수가 제공되는지에 대한 정보: not found. AMS의 원인·설비 식별 검증으로 대체하지 않는다. 수율 예측 민감도와 채널 수를 평가하는 보조 자료로 제한한다.

### 4.3 3순위: Tennessee Eastman — 독립 시드 및 모의 고장 검증

Rieth, Amsel, Tran & Cook (2017), Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation, Harvard Dataverse, https://doi.org/10.7910/DVN/6C3JR1 . 데이터 제공 기록: fault-free/faulty train/test RData 파일 4개, 20 고장 유형, 정상 0번, 500 simulationRun 번호, train/test 시드 비중복. 행당 메타 3개와 공정 변수 52개, 3분 간격. 훈련 500 샘플(25시간), 시험 960 샘플(48시간); 고장 주입 시작 각각 1시간/8시간. 공정 측정과 조작 변수를 분리해 channel budget을 정의해야 한다. 공개 도메인 헌정·면책·비보증 및 제공기관의 보증/지지로 표시하지 말라는 조건이 있다. DOI 경로가 직접 열기에서 리디렉션 오류였으나 검색된 데이터 제공기관의 원 기록에서 기술과 조건을 확인했다. 실제 RData 다운로드·재실행: not found. 동일한 화학 공정 시뮬레이션의 고장 재현에는 적절하지만 실제 반도체 물리 센서의 성능 증거는 아니다.

### 4.4 보조: PHM Society 2018 반도체 이온 밀링

PHM Society, 2018 Data Challenge, https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ . 설비·단계·레시피·운전번호·센서 및 소모품 사용량 관련 태그와 고장 종류/시각을 제공하는 과제. 익명화로 물리 단위 미제공, 고장 라벨 시각은 실제 최초 물리 고장 시각이 아닌 유지보수로 정지한 시각임을 공식 설명에서 확인했다. 소모품 연구의 보조 자료이지만 PCA 채널 ablation 발표 수치와 상업 재사용 명시 라이선스는 not found. 현재 다운로드 접근성 및 raw 파일 분석도 not found.

## 5. (e) 보존 민감도/채널 비교: 산술, 직접 실행한 합성 검증 및 실제 hold-out 계획

### 5.1 metric의 정확한 분모

기준 모집단은 평가 시작 전에 동결한다. $E_f$는 고장 종류 f에 속하며 검출 평가 가능한 전체 주입 사건 집합. $t_e$는 고장 시작 시각, $H_f$는 허용 경보 시간(초 또는 틱), $t^a_e(S)$는 S를 사용할 때 사건에 매칭된 최초 경보 시각. 동일 사건은 한 번만 계수한다.

$$
D_f(S)=\frac{\sum_{e\in E_f}\mathbf1\{t_e\le t^a_e(S)\le t_e+H_f\}}{|E_f|},\quad
D_{\rm macro}(S)=\frac1{|\mathcal F|}\sum_{f\in\mathcal F}D_f(S),\quad
D_{\rm micro}(S)=\frac{\sum_f TP_f(S)}{\sum_f|E_f|}.
$$

조기경보를 허용할 경우 별도 사전 정의하고 위 정의와 섞지 않는다. 짧은 자기 종료 사건은 사라졌다는 이유로 분모에서 빼지 않는다. 관측 불가능하거나 로그 유실로 평가 불가능한 사건의 분모 제외 조건은 모든 팔에 공통으로 고정한다.

정상 창 모집단 $N_0$에 대해 $FAR=\#\{\text{경보가 있었던 정상 창}\}/|N_0|$; 별도로 오경보 건수/정상 설비-시간(h)을 보고한다. 검출 지연 $L_e=t^a_e-t_e$는 초/틱. 미검출을 제외한 지연 통계 외에 미검출 수 및 horizon-censored 결과도 기록한다. 설비 정답률은 동일 평가 사건 분모로 Top-1, Top-k 및 검출된 사건 조건부 결과를 병기한다. 레버 연결 및 실제 개입 해결은 별도 지표. Qin의 검출·식별 구분: https://doi.org/10.1002/cem.800 ; 배치 경보: https://doi.org/10.1080/00401706.1995.10485888 .

이 연구에서 요청한 retained fault sensitivity per retained channel은 표준화된 산업 공식의 단일 출처 not found. 따라서 다음과 같이 새로 정의한다(보고서 제안).

$$
R_D(S)=\frac{D(S)}{D(J)},\qquad
R_C(S)=\frac{|S|}{|J|},\qquad
\mathrm{RFSC}(S)=\frac{R_D(S)}{|S|},\qquad
\mathrm{gain}(S)=\frac{R_D(S)}{R_C(S)} .
$$

$J$는 전체 채널 기준, $D$는 macro 또는 micro 중 사전에 동결한 사건 민감도. $R_D,R_C,\mathrm{gain}$은 무차원이고 RFSC는 channel⁻¹이다. $R_D$가 1을 초과하는 것은 축소가 기준보다 나았음을 나타내며 100%로 자르지 않는다. 기준 민감도 0이면 상대값은 정의되지 않아 NA로 표시한다. 절대 효율 $D(S)/|S|$도 함께 보고한다. 채널 수만 감소시키는 것이 목적이 아니므로 절대 민감도/고장별 민감도/오경보 제약 없이는 이 효율을 최대화하지 않는다. 보존 민감도와 정답 설비 정렬이 별개라는 점을 유지한다.

### 5.2 실제 공개 논문 수치를 이용한 비교(재계산, 재학습 아님)

3.1의 19개 고장·동일 전처리 결과로 절대 효율 및 상대 보존 효율을 계산했다. 전역 및 국소는 각각 독립 기준을 사용한다. 명목 채널 수는 물리 장비 개수와 다르다.

| 모델 | m | 검출 | R_D | R_C | D/m (1/channel) | R_D/R_C |
|---|---:|---:|---:|---:|---:|---:|
| 전역 전체 | 209 | 11/19 | 1.000 | 1.000 | 0.00277 | 1.00 |
| 전역 장비+RF | 89 | 15/19 | 1.364 | 0.426 | 0.00887 | 3.20 |
| 전역 장비만 | 19 | 10/19 | 0.909 | 0.091 | 0.02770 | 10.00 |
| 국소 전체 | 209 | 17/19 | 1.000 | 1.000 | 0.00428 | 1.00 |
| 국소 장비+RF | 89 | 16/19 | 0.941 | 0.426 | 0.00946 | 2.21 |
| 국소 장비만 | 19 | 16/19 | 0.941 | 0.091 | 0.04432 | 10.35 |

산술 근거: Wise et al. (1997), 표 2·3, https://eigenvector.com/Docs/Sensitivity.pdf . 이 표에서 장비 상태 단독은 채널 효율이 커도 국소 전체보다 1개 고장을 놓친다. 기준 오경보가 같다는 근거가 없고, 각 고장 개별 짝 결과 및 공분산 정보를 이 환경에서 추출해 재검증하지 못했으므로 우월성의 통계적 유의성: not found. 연구의 실제 목적은 검출 민감도 보존 제약 하에 효율을 개선하는 것임을 보여주는 재계산이다.

### 5.3 직접 실행한 재현 실험 — 합성 정상 상관과 고장 방향의 반례

다음 실험은 이 보고서가 직접 생성하고 실행한 합성 비교이다. **실제 반도체 데이터도 AMS 성능 측정도 아니다.** 목적은 고장 정보를 고려한 selector가 정상 분산 top-loading 또는 복원용 QR보다 유리할 수 있고 동시에 미학습 고장을 놓칠 수 있다는 가설을 재현·반증 가능한 형태로 만드는 것이다. 방법의 문헌 근거: PCA+QR https://doi.org/10.1109/MCS.2018.2810460 , PCA reduced monitoring https://doi.org/10.1016/j.compchemeng.2013.09.014 , SPE https://doi.org/10.1080/00401706.1979.10489779 . 모든 아래 수치, 난수 및 설정은 자체 실험이고 외부 측정값이 아니다.

설계: 10개 채널, 상관 블록 4/3/2개와 독립 채널 1개. 블록 신호는 각각 독립 표준정규 공통신호 + 독립 잡음 표준편차 0.07. 따라서 그룹 내 이론적 상관은 $1/(1+0.07^2)$ ≈ 0.99512. 고장 유형 A는 8,9번 채널에 반대 방향 이동, B는 5,6번 반대 이동. 개발 이동은 ±0.30, hold-out A/B는 다른 난수 및 ±0.24. C는 개발에 없던 1,2번 반대 이동 ±0.30. 각 유형 1,000 독립 합성 관측(여기서는 한 관측을 한 사건으로 정의), 정상 검증 및 시험 각 4,000 관측. 훈련 및 임계치 calibration도 별도 4,000개씩. 단위는 합성 무차원 값. 전 채널, 상위 4개 제곱 가중 로딩, QR 4개, 개발 고장 민감도 최적 4개를 비교하고 추가로 full PCA의 PC 수를 개발 자료에서 튜닝한다. 채널 budget 4는 예시이며 AMS 생산 정책으로 고정하지 않는다.

공정한 탐지기 비교를 위해 기본 4개 방법에서 r=2, 모든 subset에 정상 PCA를 재학습하고 정상 훈련의 T²/Q 99% 분위수로 각 통계를 나눈 뒤 결합 score의 정상 calibration 99% 분위수를 사용한다. QR은 4개 센서 선택에 rank 4 복원 기저를 사용한다(선택 기저와 감시 모델 rank가 다름을 명시). 고장 기반 방법은 210개 조합 중 개발 두 고장의 최소 검출률, 평균 검출률, 정상 오경보의 역순, 정상 설명분산 합을 사전 순서대로 비교한다. 시험 자료는 후보 결정에 사용하지 않는다. 더 강한 full baseline은 동일 개발 목적과 정상 오경보에 따라 r=1..9를 탐색한다. 합성 예시이므로 독립 평가 단위는 실제 장비 시간 이력이 아니다.

실행 환경: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, OPENBLAS_NUM_THREADS=1, RNG seed 102. 1-based 채널 ID로 표시.

| 방법 | 유지 채널 ID | m | 시험 정상 FAR | hold-out A | hold-out B | 신규 C | A/B 평균 | 전체 macro |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Full, r=2 | 1–10 | 10 | 47/4000 | 17/1000 | 8/1000 | 13/1000 | 0.0125 | 0.01267 |
| 로딩 상위 | 3,5,6,7 | 4 | 36/4000 | 14/1000 | 957/1000 | 12/1000 | 0.4855 | 0.32767 |
| QR | 3,7,9,10 | 4 | 49/4000 | 17/1000 | 7/1000 | 7/1000 | 0.0120 | 0.01033 |
| 고장 민감도 최적 | 5,6,8,9 | 4 | 28/4000 | 957/1000 | 962/1000 | 12/1000 | 0.9595 | 0.64367 |
| Full 튜닝, r=4 | 1–10 | 10 | 41/4000 | 880/1000 | 886/1000 | 988/1000 | 0.8830 | 0.91800 |

정상 10개 고유값(반올림): 3.9936, 2.9832, 1.9958, 0.9984, 0.0052, 0.0050, 0.0049, 0.0047, 0.0047, 0.0045. PC1–2 정상 분산 합은 약 69.77%이지만 이 예시의 고장들은 주로 낮은 분산 차분이다. full r=2 감시의 낮은 성능을 모든 full 방법의 한계로 해석해서는 안 된다. r=4 재튜닝으로 전체 macro가 0.918이 됐다.

강한 full tuned 기준으로 4채널 고장 기반 방법은 A/B에서 0.9595/0.883 ≈ 1.087의 민감도 보존율, RFSC ≈ 0.272/channel, 절대 효율 0.239875/channel, channel fraction 0.4이다. 그러나 미지 C의 민감도 0.012는 full 0.988 대비 약 1.21%만 보존했다. 전체 macro 보존율은 0.643667/0.918 ≈ 0.7012, 절대 효율 0.160917/channel, gain ≈ 1.75다. **효율은 높아져도 신규 고장을 거의 놓치고 전체 민감도는 악화되므로 실제 채택 판정에서는 탈락할 수 있다.** 이는 이 보고서가 의도적으로 포함한 반증 사례다. 어느 선택기가 항상 우수하다는 주장을 하지 않는다.

재현 코드(외부 다운로드 불필요; 버전에 따른 동률 또는 수치 오차로 pivot 순서가 달라질 수 있음):

~~~python
import numpy as np
from itertools import combinations
from scipy.linalg import qr

rng = np.random.default_rng(102)
p, m, r = 10, 4, 2

def normal(n):
    a, b, c = rng.normal(size=(3, n))
    return np.column_stack(
        [a + .07*rng.normal(size=n) for _ in range(4)] +
        [b + .07*rng.normal(size=n) for _ in range(3)] +
        [c + .07*rng.normal(size=n) for _ in range(2)] +
        [rng.normal(size=n)])

def fault(n, changes):
    x = normal(n)
    for i, delta in changes.items():
        x[:, i] += delta
    return x

N = normal(4000)
C = normal(4000)
V0 = normal(4000)
V1 = fault(1000, {7: .30, 8: -.30})
V2 = fault(1000, {4: .30, 5: -.30})
T0 = normal(4000)
T1 = fault(1000, {7: .24, 8: -.24})
T2 = fault(1000, {4: .24, 5: -.24})
T3 = fault(1000, {0: .30, 1: -.30})

def pca(x):
    l, U = np.linalg.eigh(x.T @ x / (len(x)-1))
    return l[::-1], U[:, ::-1]

mu = N.mean(0)
sd = N.std(0, ddof=1)
l, U = pca((N-mu)/sd)
score = (U[:, :r]**2*l[:r]).sum(1)
loading = tuple(sorted(np.argsort(-score)[:m]))
piv = tuple(sorted(qr(U[:, :m].T, pivoting=True,
                      mode="economic")[2][:m]))

def detector(S, rank=r):
    S = list(S)
    A = (N[:, S]-mu[S])/sd[S]
    B = (C[:, S]-mu[S])/sd[S]
    k = min(rank, len(S)-1)
    L, P = pca(A)
    L, P = L[:k], P[:, :k]
    def stat(z):
        y = z @ P
        return np.c_[(y*y/L).sum(1),
                     ((z-y@P.T)**2).sum(1)]
    scale = np.maximum(np.quantile(stat(A), .99, axis=0),
                       1e-12)
    h = np.quantile((stat(B)/scale).max(1), .99)
    def rate(x):
        z = (x[:, S]-mu[S])/sd[S]
        return np.mean((stat(z)/scale).max(1)>h)
    return rate

def criterion(S):
    f = detector(S)
    a, b = f(V1), f(V2)
    return min(a,b), (a+b)/2, -f(V0), sum(score[list(S)])

selected = max(combinations(range(p),m), key=criterion)
full = tuple(range(p))
print("eigenvalues", np.round(l,4))
for name, S in [("full",full), ("loading",loading),
                ("QR",piv), ("fault-aware",selected)]:
    f = detector(S)
    rates = [f(x) for x in (V0,V1,V2,T0,T1,T2,T3)]
    print(name, tuple(i+1 for i in S), rates)

def rank_criterion(k):
    f = detector(full,k)
    a,b = f(V1),f(V2)
    return min(a,b),(a+b)/2,-f(V0)

best_r = max(range(1,p), key=rank_criterion)
f = detector(full,best_r)
print("full tuned",best_r,
      [f(x) for x in (V0,V1,V2,T0,T1,T2,T3)])
~~~

### 5.4 실제 원시 데이터에서 실행할 사전 등록 비교

실험 A: LAM 9600. 제공처 https://eigenvector.com/resources/data-sets/metal-etch-data-for-fault-detection-evaluation/ 및 논문 https://eigenvector.com/Docs/Sensitivity.pdf .

1. 3개 MAT 파일 원본을 확보하고 SHA-256, 배포 조건, 파서 버전, 각 실험별 정상 및 고장 웨이퍼 ID, 채널 단위/시간 정보, 누락 및 중복 키를 저장한다. 웨이퍼 명칭·실험 번호로 조인하고, 원 논문과 동일한 19개 비교 가능 사건을 식별하되 누락 원인을 공개한다. 세 계통의 공통 19개 사건 ID 정확한 재현: not found(미다운로드).
2. 1차 고정 hold-out을 실험 33으로 지정하고 29,31 정상/고장 자료만 사용해 훈련·선택·검증한다. 개발 단계의 29/31 내부에서 웨이퍼 또는 실험 그룹 단위 검증을 수행한다. 실험 33 정상은 threshold 튜닝에 넣지 않는다. 추가 실험으로 실험 번호 leave-one-group-out을 별도 사전등록한다. 시험 결과를 본 후 선택 방식을 바꾸면 새 확인용 시험이 필요하다.
3. 웨이퍼 종료 검출에서는 평균 PCA를 원 논문의 baseline으로 두고, 실시간 검출에서는 t까지 수집한 past-only 창만 사용한다. 결과의 분모·시점·고장당 알람 조건을 구분한다.
4. 전체 계통, 단독 계통, 계통별 leave-one-out, 현행 AMS 로딩 선택, 부호 불변 h/c, QR, 고장 목표 기반 subset, 보호 채널 포함 subset 및 random subset을 동일 채널 budget별로 비교한다. 같은 채널 수에서 두 센서의 특징 수가 크게 달라지면 채널 수와 특징 수를 별도 보고한다.
5. 각 subset마다 훈련 정상 모델을 다시 적합하고 동일 정상 오경보 목표로 임계치를 보정한다. 모든 하이퍼파라미터 선택은 개발 자료에서만 수행한다. 전체 기준 또한 충분히 튜닝한다. 시험 고장별 분자/분모, 미검출, 정상 오경보, 지연, R_D/R_C/RFSC와 처리시간을 기록한다.

실험 B: 실제 생산 데이터 SECOM에서 테스트 시간으로 그룹을 나눈 시간 순 hold-out을 별도로 수행한다(https://archive.ics.uci.edu/dataset/179/secom). 40 특징 기준은 논문 비교용이지 하드코딩 채택 수가 아니다. 결측·상수열 판단, 표준화, 특징 선택을 훈련 fold 안에서만 수행한다. label 1인 불량의 recall 및 정상 오경보를 계산한다. 물리 센서 mapping은 not found이므로 이 실험에서 '센서 40개'라고 표현하지 않는다.

실험 C: Rieth TE 자료로 훈련/시험 독립 시드 및 일부 고장 유형을 완전히 분리한다(https://doi.org/10.7910/DVN/6C3JR1). 정상 훈련, 알려진 고장 개발, 독립 시험 정상/고장, 완전히 제외된 미지 고장 유형을 나누어 사용하고, 샘플과 독립 실행의 검출률을 모두 기록한다. 제어 조작값을 보조 설명변수로 쓰더라도 물리 센서 budget과 구분한다.

위 세 공개 데이터의 본 보고서에 의한 실제 hold-out 실측 결과: not found. 5.2는 기존 연구 재계산, 5.3만 실제 실행한 합성 실험이며 이 구분을 유지한다.

### 5.5 AMS 내부 paired 검증과 채택/기각 기준

프로젝트 제안: 동일 seed 및 고장 주입 스케줄, 동일 원 센서 로그, 동일 평가 사건 집합에 대해 아래 비교 팔을 유지한다. 대표 센서 외의 AMS 단계(운전 상태 판단, 정보 구간, 패턴 분화, ranking, fishbone, probability tree, 최적 경로·레버 추천)를 최초 비교에서 동결한다. 그래야 센서 선택 효과와 후단 알고리즘 효과가 혼동되지 않는다. 이후 동일 모의 시간 예산으로 통합 비교를 추가한다.

| 팔 | 처리 |
|---|---|
| B0 현행 기준 | 현재 switched-on AMS 선택 규칙 그대로 |
| B1 전체 채널 | 보호 채널 포함 전 채널로 동일 detector 및 ranking 적합 |
| B2 부호 불변 | 현재 budget에 맞춘 절대·제곱 로딩/부분공간 점수 |
| B3 정상 복원 | PCA+QR, 물리 그룹 제약; 필요시 sparse PCA 별도 팔 |
| B4 고장 감시 보존 | B3 후보 + 잔차/차분 + 고장별 validation 기반 subset 및 물리 보호 |
| B5 무작위 | 같은 budget·필수 채널 조건에서 여러 고정 seed로 무작위 subset |

현행 budget과 센서 목록 실측값: not found. 현재 62 pinned moments/81 사건의 어떤 데이터가 선택 규칙 개발에 이미 쓰였는지 not found이므로 이 데이터는 원칙적으로 개발용으로 취급하고 새로운 시드·원인 유형·장비/레시피를 확인용으로 동결한다. 원 자료가 완전히 새 시험 자료임을 입증하면 그때 확인용으로 전환한다.

통계적 비교(설계 제안): 사건 e의 검출 여부 $I_e(S)$, paired 차이 $\Delta_e=I_e(S)-I_e(B0)$. 평균 차이와 seed/실행 그룹 재표본화 CI를 기록한다. 같은 시드·실행의 사건은 독립이라고 가정하지 않는다. 희소 고장에 대해서는 사건 수와 불확실성을 반드시 병기한다. 설비 정답, 레버 연결, 실제 해결도 같은 식으로 각각 분모를 동결한다. 구체적 non-inferiority margin, 확인용 표본 수, 신뢰수준, 지연 한도, 보호 센서 목록은 프로젝트 판정 계약에서 합의해야 하며 공개 근거에서 직접 정할 값은 not found.

**기각/보류 조건**(정량 허용폭은 사전에 결정): (i) 동일 오경보에서 전체 또는 특정 중요 고장 민감도가 현행 및 전체 대비 허용폭 밖으로 감소, (ii) 미지 고장이나 새로운 레시피/장비 hold-out에서의 손실, (iii) 검출은 유지하지만 Top-1/Top-k 설비 식별 악화, (iv) 순위 불안정·센서 고장 시 대체 불가 또는 특정 필수 물리 신호 유실, (v) 채널 수나 실제 처리시간 절감 효과가 없거나 새로운 운영 위험 증가. 증거가 부족해 비열등성을 입증하지 못한 경우도 채택 보류이며, 차이가 통계적으로 유의하지 않다는 사실만으로 비열등성을 주장하지 않는다. 5.3에서 고장 기반 선택은 알려진 고장만 보면 좋아도 신규 C에서 (ii)에 해당한다. 프로젝트의 절대 성능 개선값은 실험 이전에 예측하지 않는다.

## 6. 실제 구현 권고 및 미해결 항목

권장 인터페이스(이 연구의 설계안): per-state SensorSelectionResult는 state/recipe/equipment scope, input channel IDs, selected IDs, required protection IDs, feature-to-source mapping, training run hashes, PC rank, sign/subspace diagnostics, selection stability, normal reconstruction, fault retention table, validation protocol, reason and abstention를 담는다. 현행 정보구간 단계의 창과 샘플 간격을 공유하며 sensor 선택으로 그 기간이 바뀌면 별도의 비교 팔로 다룬다. 선정 시 경보 점수와 cause ranking의 목적을 분리하고 그룹 안 대체 가능성은 정상 상관만으로 결정하지 않는다.

권장 순서: 먼저 센서를 실제로 제거하지 않고 기존 전체 수집 로그에서 counterfactual masking으로 실험한다. 각 mask는 모델 입력뿐 아니라 누락 채널로 계산되는 모든 파생 특징도 제외해야 한다. 실시간 사용 가능 센서만으로 선택 후 ranking을 실행하고, 선택 전 전체 채널로 계산된 테스트 PC나 미래 신호가 우회적으로 들어가는 누출을 막는다. 고장별 residual/contrast 감시 경로와 기본 대표 경로를 별도로 운영한다. 선택 불안정, 상태 불확실, 미등록 레시피, 센서 health 악화 시 기본 전체 또는 검증된 대체 경로를 제안한다. 실제 물리 센서 철거는 이 연구 범위가 아니며 ISO 17359:2018에 따른 독립 상태감시 요구와 별도 안전·품질 검토가 필요하다(https://www.iso.org/standard/71194.html).

AMS의 79초 후보 시뮬레이션은 별도 비용이므로 센서 선택 계산 시간과 what-if 개입 시간으로 분리 계측한다. 센서 축소가 개입 79초를 줄인다는 근거: not found. 소모품 승인 후 레버 부재, 사람이동·사건·차량의 자연 종료 문제는 센서 선택만으로 해결되지 않는다는 것이 내부 조건과 본 보고서의 판단이다. 센서 선택의 우선 판정은 설비 탐지력과 식별력을 잃지 않는 것이며, 실제 레버 후보 탐색 효율 개선은 후속 독립 실험으로 남긴다.

### 6.1 명시적 not found 및 한계

| 요구 항목 | 상태 |
|---|---|
| 모든 12공정에 전이 가능한 고정 PCA 로딩·상관·분산·안정성 수치 | not found |
| AMS의 전체 센서 개수, 물리 장치/채널/특징 매핑, 현행 선택 공식 | not found |
| AMS의 실제 센서 제거 후 고장 유형별 검출 및 정답 설비 변화 | not found |
| 공개 LAM 원시 파일의 이 환경에서 다운로드·해시·실험 33 재실행 | not found; 접근 오류 |
| LAM 데이터 상업적 재배포 명시 라이선스 | not found |
| 원 LAM 논문에서 전체 계통과 축소 계통의 공통 시험 FAR 및 독립 신규 장비 검증 | not found |
| 고장 감지·설비 식별·레버 실행·경제적 해소까지 포함한 공개 제조 채널 ablation | not found |
| 모든 선정법에 대한 고장별 순위 우위 또는 보편적 센서 절감률 | not found |
| 실제 검출 개선과 처리시간 개선의 수치 | not found |

문헌 표 원문 중 PDF 스크린샷 실패 및 일부 전문 접근 차단을 앞서 명시했다. 1997년 논문 표의 검출 건수 재계산과 합성 실험은 현재 얻을 수 있는 수치적 증거이며 원 데이터를 이용한 실측과 혼동하지 않는다. 합성 모델은 선형·가산 이동·독립 관측을 의도적으로 사용했으며 고장의 시간 상관, 비선형 동역학, 실제 레시피와 물리 단위를 재현하지 않는다. 새로운 AMS 검증 팔, RFSC 정의, 합성 파라미터, 실험 33 hold-out은 사용자로부터 별도로 수치를 지정받지 않아 이 보고서에서 제안한 설계다. 근거 없이 성능 수치나 규격 임계치를 추정하지 않았다.

## 7. 최종 권고 → 직접 지원하는 출처

| TAKT/AMS 권고 | 지원 출처(URL 전문) |
|---|---|
| 정상 PCA와 물리 채널 선택을 분리하고 signed loading 대신 부호 불변 점수 사용 | Jolliffe (1972, 1973), JRSS C, https://doi.org/10.2307/2346488 ; https://doi.org/10.2307/2346300 ; Jolliffe & Cadima (2016), Phil. Trans. R. Soc. A, https://doi.org/10.1098/rsta.2015.0202 |
| 재학습 시 부분공간·선택 빈도 비교, 축 근접/회전 확인 | Fisher et al. (2016), JASA, https://doi.org/10.1080/01621459.2015.1062383 ; Yu et al. (2015), Biometrika, https://doi.org/10.1093/biomet/asv008 ; Meinshausen & Bühlmann (2010), JRSS B, https://doi.org/10.1111/j.1467-9868.2010.00740.x |
| 상관 중복은 QR로 비교하되 잔차/차분 감지 센서 보호 | Manohar et al. (2018), IEEE Control Systems Magazine, https://doi.org/10.1109/MCS.2018.2810460 ; Jackson & Mudholkar (1979), Technometrics, https://doi.org/10.1080/00401706.1979.10489779 |
| T² 및 SPE와 고장 유형별 보존율로 실제 subset 선정, full 기준 튜닝 | Qin (2003), Journal of Chemometrics, https://doi.org/10.1002/cem.800 ; Ghosh et al. (2014), Computers & Chemical Engineering, https://doi.org/10.1016/j.compchemeng.2013.09.014 ; Onel et al. (2019), AIChE Journal, https://doi.org/10.1002/aic.16497 |
| 설비 귀속에 RBC와 물리 연결 관계를 별도 검증, 레버 결과로 인과성 확인 | Alcala & Qin (2009), Automatica, https://doi.org/10.1016/j.automatica.2009.02.027 ; ISO 17359:2018, https://www.iso.org/standard/71194.html |
| 에칭에서 계통별 ablation 및 새 실험 시기 hold-out 실시 | Wise et al. (1997), IFAC Proceedings Volumes, https://doi.org/10.1016/S1474-6670(17)42377-9 ; https://eigenvector.com/Docs/Sensitivity.pdf ; 원 데이터 https://eigenvector.com/resources/data-sets/metal-etch-data-for-fault-detection-evaluation/ |
| 수율 관련 특징 축소 보조 검증, 원인 라벨과 구분 | McCann et al. (2010), PMLR 6, https://proceedings.mlr.press/v6/mccann10a.html ; McCann & Johnston (2008), UCI, https://archive.ics.uci.edu/dataset/179/secom |
| 독립 시드·미지 고장 검증과 사건 분모 고정; 효율만으로 채택하지 않음 | Rieth et al. (2017), Harvard Dataverse, https://doi.org/10.7910/DVN/6C3JR1 ; Qin (2003), https://doi.org/10.1002/cem.800 ; 이 보고서 §5.1–5.5의 제안 및 자체 합성 검증 |
