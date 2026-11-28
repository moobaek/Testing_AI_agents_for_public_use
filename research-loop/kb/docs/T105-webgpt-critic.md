---
id: T105-webgpt-critic
question_id: T105
domain: quality-metrology-maintenance
source: webgpt-critic
title: 표면·도장 외관 검사의 결함 크기별 검출률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SURFACE_VISION_INSPECTION,SENSOR_PAINT_APPEARANCE 행의 공정 모델·실측 연결 한계
---
# T105 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 표면 결함 검사 축약모델의 반증 보고서 — 크기 의존 POD, 오검출 면적률, 독립 계측 및 정비 개입은 언제 실패하는가

조사일: 2026-11-29. 조사 범위: 자동 광학 검사(AOI)를 중심으로 하되 사람의 리뷰가 결합된 검사 및 유사 비파괴검사(NDE)의 반례를 이용한다. 기존 일반 조사 webgpt.md를 GitHub master에서 읽었다(읽은 blob SHA 67a141af6c8aa30a4c4f252e9ce8b8f2e6bd9dd6, 원문 위치: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T105/webgpt.md 를 사용). 기존 문서의 PNNL 원격 시각 검사, NIST 웨이퍼 광학 검사, CrackQuant, krkCMd, MVTec AD 1, KolektorSDD2 일반론과 기존 수치 표를 재작성하지 않는다. 신규 반증 출처를 우선하고, 표준은 실패 조건을 해석할 때만 겹쳐 인용한다.

## 0. 요약 및 판단

**기본 logistic POD + Poisson 오검출 모형을 폐기할 필요는 없지만, 그것을 검증된 표면검사 물리법칙으로 승인해서는 안 된다.** 표준 곡선이 포착하지 못하는 사각지대, 클래스·재질·조명에 따른 비단조성, 검사자/알고리즘의 탐색과 판정 분리, 검사기 불합격 표본만 검증하는 선택 편향, 참 결함 크기 자체의 계측 오차가 더 중요한 실패 원인일 수 있다. 실제 반례: Virkkunen et al. (2019)의 두 NDE 방식 비교, Spencer (1996)의 FAA 검사 실험, Heckler-Kram et al. (2026)의 산업 영상 조명 이동 실험, Pfab et al. (2024)의 생산 AOI 선택 표본 데이터. https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.21949/1403546 ; https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2024.110110

이번 관점에서 권고하는 최소 변경은 네 가지다.

1. 기존 POD 앞에 기하학적 가시성/검사 포함/탐색의 게이트를 두고, 큰 결함도 놓치는 확률을 허용한다. 단일 크기 대신 폭·길이·깊이·방향·외관·검사 상태의 조건부 함수로 제한한다.
2. 정상 표면의 위치 기반 허위 지적과 전체 면적, 제품 불합격, 결함 중 미검출, 검증되지 않은 불량 후보를 별도로 셈한다. Poisson은 검증해야 할 귀무 모형이다.
3. 독립 계측을 받은 양성과 음성, 시간 및 개입 라벨이 없는 데이터는 관측모형 보정 데이터로 제한하거나 제외한다. 픽셀 마스크와 기준 치수를 혼동하지 않는다.
4. 반증 시험이 실패하면 더 복잡한 모델을 자동 도입하기보다 유효 범위를 좁히고, 해당 시나리오의 정책 우열을 미판정 처리한다. 검출 개선과 정비 다운타임의 경제적 효과를 각각 검증한다.

위 네 가지는 연구자가 제안한 TAKT 모델 계약이며 출판 논문의 직접 구현 성과는 아니다. 근거는 아래 절의 각 반증 결과 및 ASTM E2862의 적용 전제(https://store.astm.org/e2862-23.html), NASA DOEPOD(https://ntrs.nasa.gov/citations/20090026530)이다.

| 표기 | 해석 |
|---|---|
| 확립(정의/관측) | 수학적 항등식, 공식 표준의 적용 전제, 해당 원문에서 직접 관측된 결과. 한 장비의 실측이 타 장비의 보편 계수는 아니다. |
| 통상/제안 | 모형 선택, 계측 및 시뮬레이션 계약, 검증 절차. 본 보고서가 선택한 구조·예시값은 실험으로 입증되지 않았다. |
| 조건부/반증 | 특정 조건에 대해 일반화가 틀리거나, 통상 방법의 가정이 충족되지 않은 관찰. 통계적 비유의 결과는 효과가 정확히 0이라는 증거가 아니다. |
| not found | 이번 검색에서 원하는 형식과 독립성을 동시에 충족하는 원시 자료·불확도·계수·재현 결과를 확인하지 못함. 존재하지 않는다고 단정하지 않는다. |

가정: 제품은 실제 표면 결함 상태를 유지할 수 있고, 검사기 내부의 알고리즘 점수와 생산처분을 분리할 수 있으며, 장비/제품/로트/검사 패스 ID가 있다. 시간 단위는 s, 면적은 mm², 치수는 µm 또는 mm를 명시한다. 광학적으로 노출되지 않는 결함, 내부 결함 및 전기적 기능 이상은 별도 관측 경계다. 개입 비교에서 같은 제품 참 상태를 재사용할 수 있는 비파괴 검사부터 대상으로 한다. 시뮬레이터의 틱 Δt[s]을 임의로 30 s로 고정하지 않는다. 고정된 실제 제조 장비, 고객 불량 한도, 생산 사이클 및 정비 원가는 사용자에게 제공되지 않았으므로 임의의 산업 허용치를 확정하지 않는다.

## 1. (a) 공정 경계가 실패하는 방식: 실제 결함과 보이는 결함은 다르다

### 1.1 크기-외관-가시성의 반례

Spencer, Floyd W. (1996), *Visual Inspection Research Project Report on Benchmark Inspections*, FAA/Sandia, DOT/FAA/AR-96/65, §5.2.1, Fig. 1, Tables 2–3, §6.1. 실제 항공기 검사와 피로 균열이 있는 리벳 패널을 이용한 연구이다. 패널에서 균열 길이를 리벳 축에서 측정했으므로 0.050 inch(1.27 mm) 미만은 리벳 머리에 가려 시각적으로 검출 불가능한 영역이었다. 구조물 전체의 다양한 검사 과제를 섞으면 길이만으로 검출 편차를 잘 설명하지 못했다. 이 값은 해당 리벳 기하에 종속되며 AOI의 해상도 한계가 아니다. https://rosap.ntl.bts.gov/view/dot/12923/dot_12923_DS1.pdf ; https://doi.org/10.21949/1403546

광학 부품에서도 실제 치수와 육안 가시성을 동일 등급으로 취급하면 안 된다. ISO/TR 21477:2017은 ISO 10110-7 및 ISO 14997에서 사용하는 치수 기반과 가시성 기반의 표면 흠집 명세를 서로 다른 체계로 설명한다. 대략적 수율 손실의 대응표가 있다는 것이 크기와 외관의 일대일 환산을 뜻하지 않는다. NIST의 Vorburger (2001), Conference on Optics Manufacturing for Dual-Use는 표면 마감과 국소 흠집의 문서/실물 표준을 구별한다. https://www.iso.org/standard/70820.html ; https://www.nist.gov/publications/documentary-and-physical-standards-surface-finish-and-imperfections

[반증 설계] 실제 결함은 (물리 크기, 외관 클래스, 기능 영향)이라는 서로 다른 축으로 저장한다. 광학 대비가 낮아 보이지 않는 큰 긁힘과 높은 대비의 작은 입자를 같은 logistic curve에 넣으면 계수가 제품 믹스에 따라 달라지는 구조적 위험이 있다. 아래의 기하 가림 및 조건부 POD는 FAA와 광학 명세의 반례를 반영한 설계 제안이다. 실제 TAKT 공정에서 그러한 비단조 크기 반응이 발생하는 빈도와 크기는 not found. https://doi.org/10.21949/1403546 ; https://www.iso.org/standard/70820.html

### 1.2 반증을 위해 반드시 계측할 것

기존 보고서의 일반 계측 계약을 유지하되 다음 항목을 추가하거나 엄격하게 구별한다. 단위와 측정 계획은 제안이며 표의 근거 문헌은 해당 실패 메커니즘을 뒷받침한다.

| 입력/관측량 | 반증용 측정 계약 | 실패하거나 사용을 금지할 상황 / 근거 |
|---|---|---|
| 조명 E_v[lx], E_e[W/m²], 입사·관측각[°], 노출 t_exp[s], 광원 ID, gain | 작업 표면에서 교정 광도계/복사계로 측정. 국소 조명 지도와 입사 방향, 명/암시야, 정상·포화·그림자 영역 및 실제 원시 프레임을 보관한다. | 주변 조도만 높여도 국소 광원에 압도되거나 반사 패턴이 바뀐다. 평균 lx만으로 개선 효과를 정하지 않는다. FAA Table 6 https://rosap.ntl.bts.gov/view/dot/12923/dot_12923_DS1.pdf ; MVTec AD 2 §3.5 https://doi.org/10.1007/s11263-026-02743-0 |
| 해상도 g_x,g_y[µm/px], MTF[무차원] vs f[cycles/mm], resize 비율 r_x,r_y[무차원] | 교정 표적, 실제 초점/작업 거리에서 측정. 원래 이미지에서 알고리즘에 투입될 때까지 축소·크롭·타일 경계·왜곡과 유효 관측 면적을 기록. | 픽셀 수 증가, PPI 메타데이터, 센서 샘플링이 물체면 광학 분해능과 같지 않다. 작은 결함이 전처리에서 사라질 수 있다. MVTec AD 2 §4.1, §4.3.3 https://doi.org/10.1007/s11263-026-02743-0 |
| 참 결함 a=(w,L,h)[µm], S[µm²], 방향 φ[°] | 각 결함 ID의 별도 계측법(예: SEM/AFM/프로파일러/교정 현미경), 좌표, 불확도 u_ref[µm], 확대불확도 U_ref[µm], 포함인자 및 기준 계측의 검출 한계를 저장. | 이미지 마스크의 폭은 독립 계측값이 아니다. 점 위치의 캘리퍼 폭도 전체 균열 폭 프로파일이 아니다. Pradhan & Sarlo (2026) https://doi.org/10.3390/s26185853 |
| 텍스처: 물리 Rq[µm], 영상 배경 σ_b[DN], 대비 C[무차원] | 물리 거칠기와 영상 밝기 변동을 분리, 방향성·공간 주파수·색/반사·표면 오염·재질/로트 ID를 함께 기록. | 같은 깊은 긁힘도 조명/시야 내 위치에 따라 영상상의 위치가 달라 보일 수 있다는 NIST DIC stitching 데이터 설명. https://catalog.data.gov/dataset/data-publication-differential-interference-contrast-microscopy-from-a-cross-section-of-a-f |
| 후보 탐색과 판정: s_raw, τ[동일 점수 단위], 후보 알고리즘/버전, reviewer_id | 참 위치의 응답을 미지적 위치까지 별도로 측정하되, 생산의 실제 후보 목록과 구별. 재촬영·수동판정·NMS·크기 필터·점수 정규화와 적용 순서 기록. | 리뷰가 개입하면 score 하나의 임계값으로 실제 의사결정을 복원할 수 없다. test 전체 통계로 정규화하면 운영 방식과 달라진다. https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.1007/s11263-026-02743-0 |
| 노출 면적 A_eligible,A_scan,A_0[mm²] 및 정상 기회 | 가려진 면적·미검사 면적·확인된 정상 영역·재검 노출을 구별. 후보 주변뿐 아니라 무지적 영역도 무작위 독립 검증. | 불합격품만 후속 확인하면 정상 분모/실제 miss가 사라진다. https://doi.org/10.1016/j.dib.2024.110110 ; https://pubmed.ncbi.nlm.nih.gov/6871349/ |
| 시간 및 개입 | acquisition/compute/review/대기/정비 시작 종료 각각 s, 장비 ID, 개입 전후 점검, 투입품 로트, 정상 작업 교대와 생산 속도 기록. | 해상도 개선이 계산시간과 메모리 증가를 동반할 수 있음. 정비 효과와 제품 믹스 변화가 혼재하면 인과 판정 불가. https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2024.110110 |

광학 측정의 추가 정의(설계):

$$
n_w=\frac{w}{g_\perp},\qquad n'_w=r_\perp n_w,\qquad C=\frac{\mu_d-\mu_b}{\mu_b},\qquad \mathrm{CNR}=\frac{|\mu_d-\mu_b|}{\sigma_b}.
$$

w[µm]은 실제 균열 폭, g_perp[µm/px]는 폭에 수직인 국소 물체면 픽셀 간격, n_w와 n'_w[px]는 원본 및 축소 후 폭, r_perp는 해당 방향 영상 축소 비율. μ_d, μ_b[DN]은 결함과 배경의 선형화된 응답, σ_b[DN]은 정상 배경의 표준편차. 분모 0, 포화, 기준 위치 불명확인 경우 해당 대비는 NA. 이 값들은 원인 후보이지 보편적인 임계 픽셀 수나 POD 계수는 아니다. 작은 결함이 해상도 축소에서 영향을 받는 실제 근거: https://doi.org/10.1007/s11263-026-02743-0

추가 실패: 생산 검출기에 실제 결함 ROI를 전달해서 계산한 대비와 탐색 없이 위치를 찾아야 하는 검출 성능을 동일시하면, 실제 검사에 없던 위치 정보를 모델에 준다. 위치를 알고 측정하는 width task와 전면 검사 detection task를 분리하는 것은 Pradhan & Sarlo 논문이 명시한 제한을 적용한 권고다. https://doi.org/10.3390/s26185853

### 1.3 조명 개선이 도움이 되지 않은 실험(귀무 결과)

Spencer (1996), FAA 보고서 §5.2.3 Table 6. 24명의 참가자, 주변 조명 두 조건 및 일반/확산 렌즈 조합을 비교한 리벳 균열 탐색. 원문 평균값을 아래와 같이 정리한다(분모는 균열 또는 리벳 기회이지 면적이 아니다). https://rosap.ntl.bts.gov/view/dot/12923/dot_12923_DS1.pdf

| 주변 조도[lx] | 손전등 렌즈 | 균열 검출[%] | 리벳 단위 검출[%] | 균열 단위 허위 지적[%] | 리벳 단위 허위 지적[%] |
|---:|---|---:|---:|---:|---:|
| 90 | 기존 | 45 | 45 | 5 | 9 |
| 90 | 확산형 | 48 | 51 | 5 | 9 |
| 900 | 기존 | 49 | 48 | 6 | 10 |
| 900 | 확산형 | 49 | 51 | 6 | 11 |

[확립: 이 실험의 결과] 원문은 렌즈, 주변 조명 및 둘의 상호작용에서 통계적으로 유의한 효과를 검출하지 못했다. 검사자 간 차이는 유의했다. 저자는 가까운 위치의 손전등이 주변 조도를 압도했다는 설명과, 도장·부식·오염 표면 등에서는 효과가 다를 수 있다는 제한을 명시했다. 이 실험은 조명 효과의 정확한 0이나 모든 AOI에서 효과 없음의 증거가 아니다. 표 6 값으로 계산한 900 lx의 렌즈 교체 균열 검출 차이는 0 pp이고 허위 지적률 차이도 0 pp지만 반올림된 평균이다. 원문 §5.2.3. https://rosap.ntl.bts.gov/view/dot/12923/dot_12923_DS1.pdf

**TAKT에서 바뀌는 결론:** 광원 교체·조도 상승을 무조건 POD 증가 레버로 연결하지 말고, 초점·방향·대비·가림 게이트가 바뀌는지 기준 표적에서 확인한 뒤 연결한다. 무효 개입도 허용한다. 유의하지 않은 결과의 신뢰구간이 충분히 좁은지 별도 검증 전에는 '효과 없음 확정'으로 등록하지 않는다.

## 2. (b) POD와 면적률: 표준 회귀를 반증 가능한 최소 모형으로 바꾸기

### 2.1 표준의 조건과 실제 방법 불일치

| 신규 근거 | 확인된 제한 | 출처 |
|---|---|---|
| ASTM International E2862-23 (2023), hit/miss 표준 | 주어진 검사 조건 및 알려진 크기 범위, 정확하게 계측된 설명 변수, 적합한 이항 모형, 비편향 실험과 수렴이 전제. 다른 모형이 정당화되면 가능. | https://store.astm.org/e2862-23.html ; https://www.iteh.us/catalog/standards/astm/71a75bfd-50ee-449f-87c8-d944db4e4f6d/astm-e2862-23 |
| Virkkunen, Koskinen, Papula, Sarikka, Hänninen (2019), Journal of Nondestructive Evaluation 38:89 | 실제 검사자 판단이 단일 신호 문턱으로 작동하지 않아 신호응답과 hit/miss의 결과가 불일치. 표준 회귀가 무리한 외삽을 낳음. | https://doi.org/10.1007/s10921-019-0628-z |
| E. R. Generazio (2008), NASA Langley, DOEPOD preprint LF99-5655; (2015), NASA/TM-2015-218696 | 정해진 함수형으로 POD를 강제하지 않고 비슷한 결함군의 관측 hit 수와 신뢰한계를 평가하는 방법. 목표 크기 구간 전체를 시험해야 한다. NASA 자격시험을 AOI 규격으로 전용하지 않음. | https://ntrs.nasa.gov/citations/20090026530 ; https://ntrs.nasa.gov/citations/20150013987 |
| E. R. Generazio (2011), NASA/TP-2011-217176 | 특정 크기 및 그 이상에서의 binomial POD 검증을 위한 순차 절차. 절차에 필요한 조건을 확인하지 않고 무한 범위의 단조성을 보장한다고 해석하지 않는다. | https://ntrs.nasa.gov/citations/20110015149 |
| Begg & Greenes (1983), Biometrics 39(1):207–215 | 확정 검증 여부가 선별된 경우 sensitivity/specificity가 편향됨. 보정하려면 선택 기전에 대한 가정이 필요. 의료 검사 방법을 제조 AOI에 수학적으로 적용하는 것. | https://pubmed.ncbi.nlm.nih.gov/6871349/ |

Virkkunen et al.의 중요한 반증: 수동 와전류(EC) 시험에서 실제 검사자는 신호 크기 외의 정보를 사용했다. Fig. 7에서 두 방법의 a90/95 대응 선형회귀 R²=0.36. 초음파(UT) 사례에서는 제한된 실제 균열로 만든 변형 신호 자료에 대한 검사자 판정과 물리 모사 결과를 비교했으며, 고정 신호 문턱만 적용한 모형보다 검사자가 더 잘할 수도 있었지만, 어떤 검사자는 잡음보다 큰 신호를 놓쳤다. 모사로 생성한 신호의 분산과 문턱 선택에 따라 model-assisted POD가 과도하게 낙관적이었다. EC/UT는 AOI가 아니며 절대 크기 계수 전용 금지. Fig. 3–7, Table 2 및 §4–5. https://doi.org/10.1007/s10921-019-0628-z

특히 표준 회귀가 한 방향으로만 틀리는 것이 아니다. 신호 회귀는 큰 결함 miss를 과소 반영할 수도 있고, 실제 검사자의 적응적 판정을 단순화해 성능을 과소 추정할 수도 있다. 저자의 결론은 고정 문턱이 실제 강제되는 자동화 시스템에서는 신호응답 방식을 사용할 수 있다는 조건부 권고다. 따라서 모든 검사에 hit/miss만 쓰거나, 모든 검사에 신호응답을 쓰는 것이 모두 지나친 일반화다. https://doi.org/10.1007/s10921-019-0628-z

### 2.2 최소 수정 모형: 기회/탐색/판정/공통 실패 분리

[설계 제안] 결함 j, 검사 패스 r, 클래스 c, 관측 상태 z_r, 검사계획 u_r, 결함의 실제 특성 x_j에 대해

$$
q_{jr}=\Pr(I_{jr}=1\mid x_j,u_r),\quad
v_{jr}=\Pr(V_{jr}=1\mid I_{jr}=1,x_j,z_r,u_r),
$$

$$
p_{jr}=\Pr(H_{jr}=1\mid I_{jr}=1,x_j,z_r,u_r)
=v_{jr}\,(1-\ell_{c,z_r})\,g_c(x_j,z_r,u_r),
\quad
\Pr(\text{발견})=q_{jr}p_{jr}.
$$

I는 검사 포함, V는 가시성/탐색 가능, H는 매칭된 hit의 이항 지표, q,v,p,g,ℓ은 모두 무차원 확률. ℓ은 가시성이 있어도 발생하는 조건부 공통 실패/판정 lapse 비율(큰 결함에서 상한이 1보다 낮아질 수 있게 한다). g는 가시하고 해당 실패 상태가 아닐 때의 검출 확률. 엄밀히 이는 확률의 조건부 분해이며, v와 ℓ의 독립성을 가정할 필요가 없도록 ℓ을 V=1 조건으로 정의한다. v가 구조적 가림 0/1이면 해당 값을 직접 적용한다. 근거가 없다면 ℓ을 양수로 임의 고정하지 말고 [0,1] 범위의 미보정 파라미터/시나리오로 남긴다.

안정된 조건에서 기존 단순 모형을 nested baseline으로 둔다.

$$
g_c=\operatorname{logistic}(\eta_c),\quad
\eta_c=\beta_{0,c}+\beta_{w,c}\log(w/w_*)+\beta_{L,c}\log(L/L_*)
+\beta_{C,c}C+\beta_{T,c}T+\beta_{\phi,c}h(\phi,\theta)+b_{\rm lot}+b_{\rm instrument}.
$$

logistic(x)=1/(1+exp(-x)). w_*,L_*는 동일 단위의 양수 기준값, T는 미리 정의하고 정규화한 텍스처 특징, h는 방향·입사각 θ의 무차원 특징(예: 사전에 지정한 각도 구간 또는 cos(2(φ−θ)), rad 사용), 각 β 및 랜덤효과 b는 log-odds 단위(무차원). β>0인 크기 항, v=1, ℓ=0을 사용하는 기본 모형과 ℓ>0/구간별 모형을 비교한다. 조건부 크기 특성과 외관이 완전히 혼재돼 있으면 모든 β를 식별할 수 없으므로 독립 변화시킨 교정 표적과 자연 결함을 함께 사용한다. a=0은 무결함이므로 결함 모델에서 log(0)를 만들지 않고 정상 모형에 둔다.

큰 결함 miss나 비단조성이 실제로 확인되면 대안으로 크기 bin b와 조건 z에서

$$
\hat p_{c,b,z}=\frac{H_{c,b,z}}{N_{c,b,z}},\qquad
M_{c,b,z}=N_{c,b,z}-H_{c,b,z}.
$$

N은 독립 참 결함 기회 수, H는 실제 hit 수, M은 miss 수. exact binomial 구간(독립 표본 전제) 또는 시편/로트 군집 단위 구간을 함께 저장한다. 표본 없는 bin은 not found/NA. 전이곡선을 부드럽게 만들기 위해 원래의 큰 miss를 삭제하지 않는다. DOEPOD의 관측형 접근은 bin별 검증을 생각하는 근거지만 위 모델을 NASA DOEPOD 구현이라고 부르지는 않는다. https://ntrs.nasa.gov/citations/20150013987 ; https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.21949/1403546

[중요 식별성] hit만 관찰하면 v(1−ℓ)g의 곱만 식별된다. 별도 기하 가시성 측정, 고정된 참 위치의 원시 점수, 실제 탐색 후보, 최종 판단을 구분하지 않으면 모형을 분리해도 개별 계수는 추정되지 않는다. 따라서 v,ℓ,g가 각각 맞다고 주장하지 않는다. 이 식은 수학적 곱 분해이며 근거 실험의 관측은 FAA Table 4 탐색/판정 분리와 Virkkunen의 신호·판정 불일치다. https://rosap.ntl.bts.gov/view/dot/12923/dot_12923_DS1.pdf ; https://doi.org/10.1007/s10921-019-0628-z

### 2.3 단일 문턱, 반복 검사 및 혼동의 실패

고정 score에 대해서는 s≥τ이면 hit 후보라는 단조 관계가 성립한다. 그러나 candidate generation, 재촬영, NMS, 사람의 최종 판정, 정상화와 크기 필터가 함께 바뀌면 그런 단조성이 최종 제품 처분까지 보장되지 않는다. 근거: Virkkunen et al. §3–5 및 Heckler-Kram et al. §4.3.2. https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.1007/s11263-026-02743-0

[확립: 조건부 확률 도출] 같은 결함을 두 번 검사할 때 Y1,Y2∈{0,1}, p_r=E[Y_r], Cov는 무차원 공분산이면

$$
\Pr(Y_1=0,Y_2=0)=(1-p_1)(1-p_2)+\operatorname{Cov}(Y_1,Y_2).
$$

같은 p=0.8인 두 검사라는 합성 예에서 독립이면 miss=0.04, 완전히 같은 결과면 miss=0.20이다. 독립이라고 가정한 96% 검출률이 실제로 80%일 수도 있다. 이것은 실측 숫자가 아니라 경계 반례다. 같은 가림·결함 외관·장비 조건을 공유하는 재검사에 대해서는 random effect 또는 persistent blind state를 유지한다. 두 검출기가 서로 다른 조명과 표면 관측 방향을 제공하면 공통 실패율이 달라질 수 있지만 실측 없이 독립을 선언하지 않는다. 현장 반복 검사의 상관계수 범위는 not found. 참고: https://doi.org/10.1007/s10921-019-0628-z

### 2.4 오검출 분모의 오류와 실제 정상 면적의 정의

정상 제품 여부, 표면의 정상 영역, 결함 분류 실패는 서로 다르다. 생산 시뮬레이터의 독립 참 상태와 일대일 위치 매칭을 먼저 수행한다. 같은 결함을 중복 지적했으면 중복 목록을 별도 보관한다. 확인되지 않은 미매칭 후보를 확정 허위 지적으로 자동 등록하지 않는다.

$$
\widehat{\mathrm{FNR}}_c=\frac{M_c}{N^{\rm scan}_c},
\qquad
\hat\lambda_{FA}=\frac{\sum_r F_r}{\sum_r A_{0,r}}\ [\mathrm{calls/mm^2}].
$$

M_c는 위치 또는 올바른 클래스 검출 중 사전에 지정한 정의에 따른 miss[건], N_scan,c는 실제 검사에 포함된 클래스 c 참 결함[건]. F_r는 독립 정상으로 확인된 유효 면적 A_0,r[mm²]에서 생긴 deduplicated 허위 지적[건]. 재검사 노출 면적과 고유 면적을 혼용하지 않는다. 정상 영역을 독립 확인할 수 없는 경우 λ_FA는 NA이며 영상 전체의 후보 수를 분모로 사용하지 않는다. 검출 후 review 단계의 miss는 별도 조건부 지표로 기록한다. 관련 근거: https://doi.org/10.21949/1403546 ; https://doi.org/10.1016/j.dib.2024.110110

POD와 양성 예측값(PPV), 픽셀 FPR, 제품 불합격률은 다음처럼 다르다(수학적 정의).

$$
PPV=\frac{TP}{TP+FP},\quad
FPR_{\rm opp}=\frac{FP}{FP+TN},\quad
FPR_{\rm pix}=\frac{\#(\text{정상 픽셀 중 양성})}{\#(\text{정상 픽셀})}.
$$

TP,FP,TN은 지정된 동일 기회의 계수[건], 모든 비율은 무차원. 픽셀 FPR은 양성 픽셀 영역의 비율일 뿐 연결된 허위 지적 건수가 아니다. 합성 예: 정상 영상의 100개 양성 픽셀이 연결된 덩어리 1개이거나 고립된 100개 후보이면 같은 픽셀 FPR이지만 리뷰 부하는 다르다. 이 예에서 후보 병합 규칙은 고정한 것으로 가정한다. 두 모델의 비교에서 MVTec AD 2가 작은 결함에 대한 pixel ROC/PRO의 차이를 보인 것이 동기의 근거다. https://doi.org/10.1007/s11263-026-02743-0

정상 영역의 균질·독립 Poisson 모형을 M0로 두되 후보 발생이 겹치거나 광학 상태가 공유되는 경우 M1을 검토한다.

$$
F_r\mid A_{0,r},z_r\sim \mathrm{Poisson}(\mu_r),\qquad
\mu_r=A_{0,r}\lambda(z_r,u_r),
$$

$$
F_r\sim \mathrm{NB}(\mu_r,k),\quad
\operatorname{Var}(F_r\mid A,z)=\mu_r+\mu_r^2/k,\quad k>0.
$$

F_r[건], μ_r[기대 건수], λ[calls/mm²], k[무차원]은 과산포 형태 파라미터. NB는 gamma-Poisson 혼합으로서 제안하는 대안이지, 실제 AOI가 반드시 NB라는 주장이 아니다. Poisson의 조건부 평균=분산을 면적이 같은 정상 ROI/로트별로 확인하고, 면적이 다른 경우에는 μ_r를 사용한 잔차를 비교한다. 군집화(반사 경계, 텍스처 반복, 같은 장비 상태), NMS에 따른 과소산포, 무오류가 많은 상태와 고장 상태 혼합은 각각 별도로 진단한다. 적합한 계수 범위 k 및 타일 간 공간상관 길이의 공개 표면검사 독립 측정은 not found. Poisson의 출발점: https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; 조명 조건별 후보 변동 근거: https://doi.org/10.1007/s11263-026-02743-0

[수학적 반례] 동일 면적에 허위 지적 0건 또는 10건이 각각 확률 0.9/0.1로 나온다면 평균은 1건, 분산은 9건²이다. 평균 1인 Poisson보다 리뷰 대기열의 부하 피크가 다르다. 예시는 실제 생산 실험이 아니다. 평균 λ만 일치하면 검사 대기시간까지 맞는다는 주장은 이 반례에서 성립하지 않는다.

### 2.5 선택 편향: AOI가 양성이라 판단한 표본에서 POD를 구할 수 없다

Pfab, Eichler, Mallandur, Rothering (2024), *Data of automated optical inspection of surface-mounted technology electronic production*, Data in Brief 53:110110. 실제 Siemens 생산라인에서 132일간 440,274개의 데이터 포인트를 공개했지만 AOI에서 정상으로 판정한 PCB는 포함되지 않는다. 수치 특징은 익명화를 위해 0–1로 변환되었다. 수동 리뷰 라벨 오류율은 미상이며 저자들은 데이터 분포 이동의 가능성을 명시한다. 원문 Specifications Table 및 데이터 저장소. https://doi.org/10.1016/j.dib.2024.110110 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10847760/ ; https://data.mendeley.com/datasets/99jzmh9658/1

이 데이터를 이용해 초기 AOI의 전체 FNR이나 실제 정상 면적당 허위 지적률을 보정하는 것은 불가능하다. 이 자료의 강점은 양성 후보에 조건부인 재검사·수동 리뷰 분류 및 시간 드리프트의 연구다. 선별된 검증의 통계적 한계에 대한 일반 방법론: Begg & Greenes (1983), Biometrics, https://pubmed.ncbi.nlm.nih.gov/6871349/

[수학적 식별 불가능 반례] 실제 참 결함 여부 D∈{0,1}, AOI 양성 R∈{0,1}, 후속 기준 검증 V∈{0,1}. 양성 표본만 검증(V=R)하면 P(D=1|R=1)는 추정할 수 있지만 P(R=1|D=1)를 복원하려면 R=0 집단의 참 결함 수가 필요하다. 합성 예에서 TP=90, FP=910이 관측되었다고 하자. 미검증 정상 판정 집단에서 FN=10이면 POD=90%, FN=810이면 POD=10%. 공개 양성 표본은 동일하다. 두 수치는 합성 사례이지 Siemens 데이터 실측치가 아니다.

대안(제안): 정상 판정 층도 알려진 확률 π_i>0으로 무작위 기준검사한다. 선택 확률이 관측 층화 변수로 알려지고 참조 측정이 충분히 타당하다는 가정하에 inverse probability weighting을 사용한다.

$$
\widehat{\mathrm{POD}}_{\rm IPW}=
\frac{\sum_{i:V_i=1} D_i R_i/\pi_i}
{\sum_{i:V_i=1} D_i/\pi_i}.
$$

i는 정의된 독립 검사 기회(예: 부품 또는 사전 등록한 결함 위치, 혼용 금지), D_i는 독립 기준검사에서 참 양성으로 판정된 지표, R_i는 기존 검사 양성 지표, π_i는 그 기회의 기준검증 포함확률. 이 비율은 Horvitz–Thompson형 합계의 비이며 유한 표본에서 정확히 불편이라고 주장하지 않는다. π_i=0인 층은 추정 불가, 기준 라벨 오류와 비무작위 비응답을 별도로 평가한다. 근거: https://pubmed.ncbi.nlm.nih.gov/6871349/ ; 제조 반례: https://doi.org/10.1016/j.dib.2024.110110

### 2.6 희소 불량과 점수 기반 성능의 함정

Wolfe, Horowitz, Kenner (2005), Nature 435:439–440, 인공 시각 탐색 실험에서 목표 출현률이 낮을 때 사람의 놓침이 커졌다. 후속의 공간/시간 분할 실험에서도 저빈도 효과가 사라지지 않았다(2010년대 논문 *Spatial and temporal separation fails to counteract the effects of low prevalence in visual search*; https://pmc.ncbi.nlm.nih.gov/articles/PMC3064483/). 이는 고정 자동 검출기의 POD가 prevalence에 의해 반드시 바뀐다는 증거가 아니다. 사람이 리뷰하거나 문턱을 운영 중 자동 보정하는 경우에 특히 따로 확인할 가설이다. https://doi.org/10.1038/435439a

고정 검출기의 이항 기회 단위로 prevalence π=P(D=1), sensitivity p, false positive probability f를 가정하면 Bayes 항등식은

$$
PPV=\frac{\pi p}{\pi p+(1-\pi)f}.
$$

합성 입력 p=0.99, f=0.01, π=0.001이면 PPV≈0.0902, 즉 양성 판정 중 약 9.0%만 실제 양성이다. 검사 정확도 또는 AUROC가 높다는 이유로 리뷰 부하가 작다고 결론내릴 수 없다. 이 계산은 제품/기회 단위이지 calls/mm²와 직접 변환할 수 없으며 실측 범위가 아니다.

## 3. (c) 반대 증거의 정량 범위 및 운영 한계

### 3.1 동일 과제에서조차 크게 달라지는 검출 계수

Spencer (1996) FAA Table 3, Fig. 1은 개별 검사자의 probit 적합에서 얻은 50%와 90% 균열 길이를 보고한다. 원문은 같은 리벳에 함께 위치한 다른 균열을 지적한 경우 미지적 균열을 miss로 포함하는지에 따라 결과가 달라지는 사례를 보여 준다. 아래는 Table 3의 대표 세 검사자 행을 필요한 수치만 재정리한 것이다. https://rosap.ntl.bts.gov/view/dot/12923/dot_12923_DS1.pdf

| 검사자 ID | a50[inch], 모든 균열 | a90[inch], 모든 균열 | a90[inch], 동소 미검출 제외 | 반증 |
|---|---:|---:|---:|---|
| 2 | 0.32 | 0.95 | 0.91 | 큰 결함도 놓치는 검사자 |
| 8 | 0.15 | 0.46 | 0.26 | 동소 균열 두 개의 큰 miss가 곡선에 큰 영향 |
| 9 | 0.09 | 0.18 | 0.16 | 같은 과제에서 양호한 검출 |

12명 전체의 동소 미검출 제외 a90 범위는 0.16–0.91 inch(4.064–23.114 mm, 단위 환산)이며 같은 보고서 Table 2의 허위 지적은 382개의 정상 리벳 기회에 대해 검사자별 2–40건이었다. 이 기회당 비율은 2/382≈0.52%부터 40/382≈10.47%로 계산된다. 서로 다른 검사자에게 귀속된 수치이고 면적률로 전환할 수 없다. 이 범위의 근거는 해당 표이며 일반 제조 표면검사 계수로 이전할 수 없다. https://rosap.ntl.bts.gov/view/dot/12923/dot_12923_DS1.pdf

원문의 a90은 신뢰하한을 반영한 a90/95와 동일하지 않다. 또한 원문 probit이 어떤 크기 변환을 사용했는지 이 조사에서 완전히 재구성하지 않았으므로 두 점에서 임의의 logistic β를 계산해 발표 계수라고 부르지 않는다. 계수 원문, 원시 개별 균열 크기/판정과 기준 계측 불확도 일괄 공개는 not found. 이 사례의 전용 가능한 것은 값이 아니라 클래스/과제/검사자 층화와 동소 결함 매칭 규칙을 고정하는 시험 설계다.

### 3.2 기존 고성능 벤치마크의 실패: 산업 데이터와 조명 이동

Carvalho, Lafou, Durupt, Leblanc, Grandvalet (2024), Computers in Industry 163:104151, *Detecting visual anomalies in an industrial environment: Unsupervised methods put to the test on the AutoVI dataset*. 저자들의 비교에서 AutoVI 최고 평균 이미지 AUROC는 PatchCore 88.4%; 기존 MVTec AD 최고치 99.1%, VisA 98.1%는 EfficientAD의 결과였다. 단, 서로 다른 데이터셋과 일부 다른 모델을 비교한 것이어서 동일 시스템의 정확도 감소량으로 해석하지 않는다. AutoVI의 underbody_screw에서는 PatchCore가 TNR 99%에서 TPR 98% 초과를 보였다는 성공 예외도 있어 전 과제 실패로 일반화할 수 없다. 원문 Table 2, Table 6 및 §7. https://doi.org/10.1016/j.compind.2024.104151

AutoVI는 실제 움직이는 조립 라인에서 촬영했지만 데이터 제작 목적으로 의도적으로 결함을 만들고 촬영 후 수정했다. 즉 획득 조건의 현실성과 결함 발생 분포의 현실성은 구분해야 한다. 원시 데이터의 변경 이력은 중복 제거 및 일부 라벨 수정도 명시한다. https://zenodo.org/records/10459003

Heckler-Kram, Neudeck, Scheler, König, Steger (2026), International Journal of Computer Vision 134:175, *The MVTec AD 2 Dataset: Advanced Scenarios for Unsupervised Anomaly Detection*, Tables 7–9, Fig. 6. 작은 저대비 결함, 조명 변화 등의 설정에서 다음 실패를 보고했다. https://doi.org/10.1007/s11263-026-02743-0

| 관측 | 조건 및 수치 | 의미 |
|---|---|---|
| 엄격한 localization 지표 | TEST_priv 정규 조명에서 최고 평균 AU-PRO_0.05 31.6%(INP-Former) | 새 분포에서 기존 모델 점수 포화가 운영 신뢰성을 보장하지 않음 |
| 조명 이동 | MSFlow AU-PRO_0.05 24.3%→11.9%; RD 감소 1.4 pp | 조명 민감도는 알고리즘마다 다름; 공통 조명 계수 불가 |
| 고정 문턱 지표 | 정규 조명 TEST_priv에서 최고 픽셀 F1 22.2%(INP-Former) | 임계값 없는 순위 지표가 실제 합격 판정 성능을 보장하지 않음 |
| 해상도–자원 상충 | Rice 예에서 해상도 증가 시 일부 모델 AU-PRO가 대략 두 배; RTX 2080 Ti에서 고해상도 INP-Former 약 400 ms, PatchCore 약 2 s/이미지 | 처리량 제약으로 높은 해상도 정책이 오히려 경제적으로 열등할 수 있음 |

모두 논문의 해당 모델·설정에 대한 결과다. AU-PRO_0.05는 정상 픽셀 FPR 0~0.05 범위에서 각 이상 영역의 픽셀 중첩률을 평균하고 적분하는 정규화 성능 지표이지, 크기별 독립 결함 POD 또는 면적당 지적 수가 아니다. Fig. 5의 사례가 보여 주는 수학적 문제: 5 MP 영상에 실제 10 px 결함만 있을 때 FPR=0.05이면 약 250,000 px 정상 영역의 잘못된 표시를 허용할 수 있다. 따라서 FPR 제한 자체도 생산 규격에 맞는지 확인해야 한다. 출처: https://doi.org/10.1007/s11263-026-02743-0

이 논문은 정상 자료만으로 문턱을 정하는 설정에서 PatchCore의 전체 데이터 점수 정규화가 특히 문제임을 분석했다. test 데이터에 양성/음성 결과를 함께 이용해 정규화하고 운영 시에는 정상만 이용해 문턱을 정하면 점수 척도 자체가 다를 수 있다. test로 하이퍼파라미터를 고르는 관행 역시 비지도 설정의 정의와 충돌한다고 저자들이 지적했다. https://doi.org/10.1007/s11263-026-02743-0

별도 후속 평가: Vo, Pham, Pham, Nguyen (2026), IEEE Access 14:145972–145991, *Beyond Benchmark Scores: An Analysis of Resolution, Spatial Structure, Illumination, and Seed Sensitivity in Training-Free Industrial Anomaly Localization on MVTec AD 2*. 초록에서 세 표현 계열에 대해 Can의 극소 결함 localization이 매우 낮았고, 비공개 조명 이동에서 교정된 판단의 30.9–46.1%가 바뀌었다고 보고한다. 같은 벤치마크에 대한 독립적인 후속 분석이지 2026 IJCV의 모든 구현·수치를 동일 조건으로 재현한 실패라고 주장하지 않는다. https://ieeexplore.ieee.org/abstract/document/11701006 ; https://doi.org/10.1109/ACCESS.2026.3735579

**실제 동일 장비·동일 독립 계측 원자료·동일 POD 모형을 이용한 정식 replication failure:** not found. 이번에 확인된 것은 조건부 방법 불일치, 공개 벤치마크의 일반화 실패 및 별도 후속 벤치마크 분석이다.

### 3.3 분할 성능이 물리 폭의 정확도를 보장하지 않는 반례

Ishan Hrishikesh Pradhan & Rodrigo Sarlo (2026), Sensors 26(18):5853, *A Calibrated Post-Processing Layer for Tolerance-Compliant Crack-Width Measurement*. 15개의 콘크리트 균열에서 75개 물리 ROI를 3개 촬영 거리에서 관측하여 225개 영상-ROI 쌍을 얻었다. 각 ROI를 디지털 캘리퍼로 세 번 계측해 평균을 기준으로 했다. 논문은 기준의 반복성 자체가 허용오차를 넘는 경우 및 과분할을 수정하는 후처리의 반대 사례를 제시한다. https://doi.org/10.3390/s26185853 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13611813/ ; https://pubmed.ncbi.nlm.nih.gov/42817427/

| 지표/계수 | 이 연구의 관측 조건과 값 | 전용 제한 |
|---|---|---|
| 기준 캘리퍼 분해능 및 반복성 명시 | 분해능 0.03 mm, 반복성 0.01 mm로 원문 기재 | 기기 명시값이지 전체 기준 불확도 아님 |
| 단일 작업자 반복 표준편차 | 75 ROI의 풀링 결과 0.057 mm, 세 번 평균에 대한 확대불확도 ±0.064 mm | 단일 작업자의 반복만 반영; 계통·작업자 간 편차와 기하 오차는 별개 |
| 폭에 따라 변화하는 반복 불확도 | 2 mm 미만에서 ±0.030 mm, 4 mm 초과에서 ±0.119 mm로 보고; 75 ROI 중 8개는 기준 자체가 ±0.10 mm 시험 허용차 초과 | 이 표준은 콘크리트 폭 측정에 대한 시험이며 제조 AOI 허용차 아님 |
| 후처리 효과의 예외 | 과분할을 줄이는 PCF가 10개 모델 중 9개에서 tolerance-compliance 개선, 과소분할 모델 DeepCrack은 외부 자료에서 악화 | 경계 수정이 모든 종류의 결함 검출에 이롭지 않음 |

위 수치의 위치는 원문 Region of Interest Selection and Ground Truth Collection, External Validation Dataset, Discussion, Conclusions이며 같은 결함의 세 거리 영상은 독립 225개 결함이 아니다. 외부 검증 자료 krkCMd의 19,098 ROI도 36개 물리 이미지 stack의 단일 재질에서 얻었다. 이 연구 자체는 알려진 위치에서 폭을 반환하는 성능을 검증했지 전체 장면에 존재하는 결함의 발견/미발견을 모두 조사하지 않았다. https://pmc.ncbi.nlm.nih.gov/articles/PMC13611813/ ; https://doi.org/10.3390/s26185853

[수학적 반례] 실제 폭 w이고 길이가 같은 직사각형 마스크가 중앙 정렬된 채 폭을 1.1w로 과대 추정하면 IoU=1/1.1≈0.909이지만 치수 오차는 +10%이다. 작은 상대오차처럼 보이는 좋은 overlap이 규격 경계에서 불합격을 바꿀 수 있다. 반대로 작은 진짜 결함 한 개를 놓쳐도 큰 결함의 픽셀 수가 압도하면 픽셀 TPR은 높을 수 있다. 이 계산은 합성 기하이며 관측 근거는 Pradhan & Sarlo와 MVTec AD 2 Fig. 4다. https://doi.org/10.3390/s26185853 ; https://doi.org/10.1007/s11263-026-02743-0

### 3.4 대상 모델의 공개 계수와 envelope 판정

| 요청 항목 | 확보한 반증용 근거 | TAKT 채택 판정 |
|---|---|---|
| β_w, β_L, β_C, β_T, β_φ의 공통 발표 범위 | not found. FAA 크기 분위수 및 조명 실험, Virkkunen NDE 비교는 범위 비전용 | 실제 클래스·광학 설정별 교정까지 미보정 |
| 큰 결함의 잔존 miss ℓ, 탐색 게이트 v의 직접 독립 측정 범위 | not found. 큰 miss 및 가림 반례는 존재 | 구조만 채택, 0 또는 1을 자동 배정하지 않음 |
| 면적당 λ_FA와 NB k, 공간상관 범위 | not found. FAA 정상 기회당 비율, Siemens 선택된 후보 자료는 분모가 다름 | 정상 면적이 있는 실제 실험 전 미보정 |
| 적정 조도 범위[lx], 해상도 범위[µm/px], 대비 임계값 | 보편 범위 not found. FAA는 90/900 lx의 제한된 실험, AD2는 조명 방향/노출의 질적 변경 | 광원/센서/표면별 구간과 상호작용 기록 |
| 기준 계측 불확도 | 콘크리트 폭 캘리퍼 실험의 수치 및 제한 확인 | 제조 전용 금지; 기준 계측 개선의 반증 예제로만 |
| 실제 정비 후 회복 계수, 다운타임 및 검출 개선의 공개 인과 자료 | not found | 현장 paired 개입 필요 |

근거: https://doi.org/10.21949/1403546 ; https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2024.110110 ; https://doi.org/10.3390/s26185853

모형의 적용 경계는 단순 수치 min/max가 아니라 관측 조건의 조합으로 등록한다. 예: 광원 종류×각도×표면 재질×기하×알고리즘 버전×해상도×검사/리뷰 방법. 보정 자료에 없는 클래스와 미관측 조합은 OOD. 결함 크기 전체에서 단조 증가라고 강제하기 전에는 다음의 반증이 없거나, 있어도 업무상 영향이 허용 범위 안인지 확인한다: 큰 결함 miss, 포화/가림, 새 표면 텍스처, 겹친 결함, 후보 병합, 점수 분포 이동, 기준계측 불확도, 처리량 부족. https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.21949/1403546

## 4. (d) 공개 데이터의 반증 감사: 라벨을 믿기 전에 데이터가 측정한 것을 확인

기존 T105가 제시한 CrackQuant/NIST 후보를 재열거하지 않고 새로운 자료를 확인했다. 아래 표의 '원시 위치'는 공개 저장소 또는 논문의 정확한 절/표 위치다. 원자료를 내려받아 전 행을 분석하지 않았고 접근 실패한 파일은 명기한다.

| 자료와 저자/연도 | 원시 위치/획득 조건 | 참조 측정과 불확도 | 어떤 검증에 실패하는가 / 사용 판정 |
|---|---|---|---|
| Pradhan & Sarlo (2026), Sensors 26:5853, 현장 crack width | 논문 Data Availability의 공개 현장 세트 DOI https://doi.org/10.7294/29361029 ; 원문 Fig. 3, Region of Interest Selection and Ground Truth Collection. 15 균열, 75 ROI, 45 영상, 225 영상-ROI 관측. | 별도 캘리퍼 기준, 단일 작업자 반복 불확도 §3.3 참조. | 저장소 DOI 연결은 이번 환경에서 열리지 않아 원시 파일명/행/좌표 검증 not found. 논문은 전체 장면의 모든 결함을 라벨하지 않았다고 밝힘. 폭 검증 후보, POD·면적률 검증 불가. https://doi.org/10.3390/s26185853 |
| MVTec AD 2, Heckler-Kram et al. (2026), IJCV | https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; TEST_pub의 영상과 픽셀 마스크, TEST_priv 라벨은 평가 서버 https://benchmark.mvtec.com/ 에서만 사용. 논문 §3.4–3.5 및 Tables 4–6, Sheet Metal 조명 조건. | 사람이 주석한 시각적 마스크; 조명별 외관 변화에 따라 일부 주석 조정. 독립 물리 결함 크기, 기기 확대불확도, 정상 물리 면적 not found. | 조명·해상도 stress test 및 픽셀 localization 검증만. 마스크가 조명 조건마다 달라지면 동일 물리 결함의 라벨 자체가 이동한 것인지 분리 필요. https://doi.org/10.1007/s11263-026-02743-0 |
| AutoVI, Carvalho et al. (2024), Zenodo v1.0.0 | https://zenodo.org/records/10459003 ; 3950개 이미지, 1530 train/2420 test. engine_wiring.zip, pipe_clip.zip, pipe_staple.zip, tank_screw.zip, underbody_pipes.zip, underbody_screw.zip 및 changelog.txt, readme.md. | Renault 전문가의 라벨, 실제 조립라인 의도 결함, 별도 치수 계측과 그 불확도 not found. | 실제 획득 변동 확인용. 자연결함 prevalence나 크기 POD를 검증하지 않음. 중복 및 라벨 수정 이력 고려. https://doi.org/10.1016/j.compind.2024.104151 |
| Pfab et al. (2024), Data in Brief 53:110110 | https://data.mendeley.com/datasets/99jzmh9658/1 ; 논문 Specifications Table. 132일/440,274행의 양성 전달 후보 데이터. | AOI에서 얻은 수치가 익명화되어 있고 후속 수동 리뷰 오류율 미상. 독립 치수, 이미지, 정상 면적 not found. | 첫 단계 POD 검증에 사용 금지. 조건부 리뷰·시간 이동 시험용. 원시 파일 목록은 저장소 페이지에서 확인되지 않음. https://doi.org/10.1016/j.dib.2024.110110 |
| NIST (2025 dataset update), DIC microscopy of fractured ASTM 1008 steel cross-section | https://catalog.data.gov/dataset/data-publication-differential-interference-contrast-microscopy-from-a-cross-section-of-a-f ; Resource 목록 TIFF 및 text; 동일 시편의 42 영상. | 조명/영상 위치에 따라 긁힘의 영상상 위치가 바뀌어 보일 수 있다는 데이터 설명. 독립 긁힘별 폭·깊이·불확도 및 전수 결함 마스크 not found. | 좌표 정합과 광학 이미지 stitch stress test 전용. 물리 참값 POD 아님. |
| Vennikas (2026), MetroDef3D Simple Concrete Crack Dataset v2, Zenodo | https://zenodo.org/records/24326086 ; 공개 설명상 10,000개의 합성 seed, 수정 reference_values.csv, reference_loader.py, v2 update archive. | 렌더링 생성 기하 참값으로 실제 계측기가 아님. 설명은 가시 영역 출입이 반복되는 142개 관측의 길이 기준 수정 및 총 41개 실패 샘플 제외를 명시. | 수학적/기하 코드 검증용. 공개 설명은 검색에서 확인했으나 저장소 직접 열기 실패, 파일과 수정 결과 미확인. 실제 검사 정확도 근거 금지. |
| Workpieces image dataset (2025), Data in Brief 63:112253 | https://doi.org/10.1016/j.dib.2025.112253 ; https://zenodo.org/records/16361102 ; 논문 Specifications Table과 Fig. 1, 가공품 내·외부 593 RGB 영상, 2592×1944 px, 명시된 300 ppi. | 전문가의 시각 라벨, LED/보어스코프. 물체면 µm/px의 독립 교정 및 결함별 크기·불확도 not found. | 파일의 ppi 메타데이터만으로 물리 결함 크기 환산 금지. 정상 허용 마모와 결함 분류 stress test 후보. |

권리 제한: AutoVI 및 MVTec AD 2의 자료는 CC BY-NC-SA 4.0, Siemens 데이터는 저장소에 비상업 테스트로 제한하는 별도 고지가 있다. 공개 접근과 상업용 시뮬레이터 사용 허가는 동일하지 않다. 원시 이미지를 제품에 번들링하기 전에 라이선스 검토를 한다. https://zenodo.org/records/10459003 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://data.mendeley.com/datasets/99jzmh9658/1

### 4.1 참 크기가 있어도 참 검출 기회가 없으면 불완전하다

필요한 가장 강한 데이터 계약(제안)은 다음의 동시 존재다: 참 결함 ID·좌표·클래스·물리 크기·기준 불확도, 전체 정상 참조 면적, 동일 표면의 원시 영상과 조명/초점/노출/처리 이력, 검출기의 미지적을 포함한 후보/판정 결과, 정비나 검사계획 개입의 시간 이력, 참값을 보는 독립 계측자의 블라인드 절차. 논문에서 보고한 제한을 종합한 계약이다. https://doi.org/10.3390/s26185853 ; https://doi.org/10.1016/j.dib.2024.110110 ; https://doi.org/10.1007/s11263-026-02743-0

새 검색에서 이 모든 요건을 충족하는 **공개 제조 AOI의 라벨 이미지 + 독립 물리 치수 + 기준 불확도 + 전체 정상 면적 + 실제 miss + 정비 개입** 일괄 데이터는 not found. 크기 참조 자료의 부분 성공을 전체 POD 검증 성공으로 확대하지 않는다.

기준 참조 자체가 흔들리는 문제의 보수적 판정(제안): 참조 a_ref, 확대불확도 U_ref, 허용폭 경계 a_spec[동일 길이 단위]이면 [a_ref−U_ref,a_ref+U_ref]가 규격 경계를 가로지를 때는 '불명확'으로 별도 집계한다. [a_ref−U_ref,a_ref+U_ref]는 불확도 표현이지 실제값의 절대적 보증 구간이 아니다. reference uncertainty가 validation tolerance에 비견되는 구간은 합/불 강제 분류 대신 추가 계측 또는 적절한 불확도 포함 판정을 사용한다. 근거: Pradhan & Sarlo의 허용폭보다 큰 기준 반복 불확도 사례, GUM. https://doi.org/10.3390/s26185853 ; https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e

## 5. (e) 홀드아웃 반증 시험 — 무엇을 입력하고 무엇을 사전에 봉인할 것인가

### 5.1 H-critic-1: AD2 Sheet Metal의 조명 변경 홀드아웃(공개 자료의 부분 검증)

선정 이유: 동일 종류의 금속 표면 검사에서 조명 입사각과 노출을 변경하는 데이터가 있으며 학습 세트에 없는 조건과 비공개 평가 세트를 구분한다. 원문 §3.5.5, Tables 4–6에 두 ring light와 노출 조건, §4.3에 벤치마크 결과가 있다. https://doi.org/10.1007/s11263-026-02743-0 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2

| 절차 | 입력 이력 및 봉인 사항 |
|---|---|
| 모형 교정 | Sheet Metal의 train/validation 정상 자료에서 고정 검사기와 점수 스케일·문턱을 교정한다. POD에 대한 양성 보정이 필요하면 TEST_pub에서 관리자가 선택한 calibration 시편/scene만 사용하고 그 이후 모두 봉인한다. 정상 학습만으로 크기 POD를 추정했다고 하지 않는다. |
| 홀드아웃 분할 | TEST_pub에서 같은 물체/scene의 모든 조명 조건을 한 그룹으로 묶어 calibration과 겹치지 않는 그룹을 별도로 지정. 공개 비공개 자료 혼용 금지. 비공개 평가 서버는 제공 지표만 사용한다. 실제 물체 ID/조명 그룹 매핑을 원시 파일에서 검증하기 전에는 분할 실행하지 않는다. |
| 입력 이력 | 장비/모델 버전, scene_id, 조명 ring ID·노출 조건(논문 Tables 5–6과 메타데이터), 원래 및 resize 크기, 표면 클래스, reference mask(별도 평가 관리자가 취급), 정상 픽셀/ROI, τ, 후보 매칭/NMS 규칙, 실제 처리 시간. 이미지의 공개 조건 순서를 시간 로그가 있는 실제 생산 이력으로 오인하지 않는다. |
| 예측 | 각 조명 조건의 결함 영역 검출확률, 사전 정의한 영역 매칭 기준에 따른 miss 수, 정상 픽셀 FPR, 이미지 reject 확률, 장비별 계산시간. 같은 scene에서 조명 차이의 방향과 크기를 예측하고 모델/입력 hash 및 예상 결과 파일을 봉인. |
| 평가 | 공개 mask로 독립 평가자가 실제 검출기 결과를 산출해 freeze된 예측과 대조한다. 비공개 서버 AU-PRO만으로 객체별 POD나 λ_FA를 검증하지 않는다. 조건별 hit/miss 및 정상 영역 허위 후보 건수가 가능하면 별도 기록한다. |
| 제한 | 크기[µm], 독립 metrology, 기준 불확도 및 정상 면적[mm²] not found이므로 물리 치수 POD와 calls/mm²의 승인에는 사용하지 않는다. 원문의 조명별 mask 보정 특성 때문에 물리 참값 고정 개입으로 간주하지 않는다. |

실제 해당 archive 다운로드, scene-ID 확인, calibration, inference, 비공개 평가 제출 및 봉인된 결과 비교는 미실행/not found. 원문 Table 7–9 수치를 본 뒤 설계한 시험이므로 해당 집계값에 대한 진정한 사전 블라인드 검증은 아니다. 새로운 결과는 별도 독립 평가자가 숨긴 상태에서 예측을 확정해야 한다.

### 5.2 H-critic-2: 별도 캘리퍼 기준의 폭 측정(크기 계측만; 조건부 공개 후보)

대상: Pradhan & Sarlo (2026)의 현장 데이터 DOI https://doi.org/10.7294/29361029 및 논문 https://doi.org/10.3390/s26185853. 동일 물리 균열 15개에 각 5 ROI, 서로 다른 세 촬영거리. 원문의 캘리퍼 3회 평균을 reference로 사용한다. 데이터 접근이 실패했으므로 실제 파일명과 행/ID/거리 숫자는 not found; 알려진 세 거리 조건을 실제 파일의 수치 이력에서 확인해야 한다.

[프로토콜 제안] 원시 자료 접근이 가능해진 후, 균열 ID별로 분할하여 동일 균열의 모든 ROI와 세 거리 영상이 한쪽에만 들어가도록 한다. 관리자가 ID와 파일 hash를 먼저 고정한다. 보정 자료에서 width model을 맞추고 test의 거리/이미지 해상도/기준 위치/기기 불확도 등의 입력을 사용해 폭 예측과 측정 반환 여부를 봉인한다. 실제 기준 폭은 예측기의 입력이 아니라 평가자가 보관한다(크기 조건부 검출 모델을 시험하는 경우에는 독립 기준 크기를 입력으로 제공하되, 검출 결과를 숨긴다). 참 위치가 주어진 시험이므로 전체 장면의 POD를 주장하지 않는다.

$$
\mathrm{Coverage}=\frac{\sum_i B_i}{n},\qquad
\mathrm{WTR}_{\delta_a}=\frac{\sum_i B_i\,1(|\hat a_i-a_{{ref},i}|\le\delta_a)}{n},
$$

$$
e_a=\frac{1}{n_m}\sum_{i:B_i=1}(\hat a_i-a_{{ref},i}),\quad
\mathrm{MAE}_a=\frac{1}{n_m}\sum_{i:B_i=1}|\hat a_i-a_{{ref},i}|.
$$

n은 모든 사전 지정 ROI 관측 수, B_i=1은 폭을 반환한 경우, n_m=ΣB_i, a[mm], δ_a[mm], e_a와 MAE[mm], 두 비율은 무차원. n_m=0은 오류 통계 NA, WTR=0이며 미반환 ROI를 성공 분모에서 제외하지 않는다. 논문의 주요 tolerance compliance 지표를 재현하도록 한 정의다. https://doi.org/10.3390/s26185853

허용 폭의 예: 논문이 선택한 ±0.10 mm는 이 콘크리트 문제의 재현 후보로만 사용할 수 있고, 이미 공개된 결과이므로 새 사전 판정 기준이라고 주장하지 않는다. TAKT의 별도 기준은 고객 규격과 reference uncertainty에 따라 결정한다. 논문에서 8개 ROI의 기준 자체가 tolerance를 초과한 점 때문에, 예측의 실패뿐 아니라 기준계측 부적합을 별도 출력한다. 225 관측을 독립 225 결함으로 부풀리지 않고 균열 ID 단위 재표본 추출을 한다. 원시 데이터 확인/실행/검증 결과 not found.

### 5.3 H-critic-3: 정비와 검사계획이 경제적으로 반대 결론을 내는지(자체 실험 제안)

공개 연구들은 조명 이동, 검사 시간 및 선택 편향을 확인했지만 독립 계측된 동일 생산라인의 정비 전후·다운타임·실제 불량 발생 이력을 모두 주지 않는다. https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2024.110110 ; 실제 해당 자료 not found.

제안하는 실험 arm은 (A) 변경 없음, (B) 임계값만 조정, (C) 광원/해상도/검사속도 개입, (D) 검사기 정비, (E) 제품을 만드는 공정 장비 정비를 분리한다. 모든 조합을 한 번에 시험해야 한다는 뜻이 아니라 개입 의미를 교락하지 않는 최소 설계다. A/B는 동일 raw score로 paired 재판정 가능 여부 확인, C/D는 실제로 재촬영/기준 재확인한다. E는 실제 제품 결함 발생이 바뀔 수 있으므로 같은 참 결함 목록을 강제하지 않고, 같은 외생 입력과 독립 품질 기준을 이용한다.

입력 이력: (t[s], product_id, lot_id, defect_id, 참조법, a_ref[µm], U_ref[µm], 표면과 좌표, 검사 대상 면적, 광학 설정, raw score/threshold/version, 정비 대상/조치, 정비 점유 자원 및 시작·종료, 처리량·대기). 검사 정책에는 실제 시뮬레이터 내부 truth를 노출하지 않는다. 참값 관리자는 정상 판정품 중 무작위 표본도 검사한다. 검사기 정비와 제품 공정 정비를 같은 레버로 두지 않는다.

실험 설계: 동일 기준 시편에 대한 before/after 외에도 동시에 변경하지 않은 비교 검사기/기간을 마련하며, 재측정 순서와 시간 드리프트, 작업자 및 lot 효과를 블록으로 기록한다. 실제 물리 조치가 불가역이면 순서를 무작위로 바꾸는 대신 별도 matched block을 사용하고 인과추정의 한계를 밝힌다. 시뮬레이터에서는 product truth와 observation 난수 스트림을 분리하여 이벤트 순서 변화가 외생 결함 생성에 영향을 주지 않도록 한다. 관련 반증 근거: https://doi.org/10.21949/1403546 ; https://doi.org/10.1016/j.dib.2024.110110 ; https://doi.org/10.1007/s10921-019-0628-z

단순 before-after 검출 건수 차이를 정비 효과로 삼지 않는다. 사전 지정한 클래스/크기/조명 조건에 대해 예를 들어 difference-in-differences 형식으로

$$
\Delta p=(p_{\rm after,D}-p_{\rm before,D})-(p_{\rm after,A}-p_{\rm before,A})
$$

각 p는 해당 기간 동일 정의의 참 결함 중 조건부 POD[무차원]. Δp×100[pp]. 평행 추세 등의 식별 전제가 성립할 때의 비교량이지, 이 식을 썼다는 사실만으로 인과 효과가 입증되는 것은 아니다. 실제 무작위 개입을 할 수 있으면 paired/blocked design을 우선한다. 조명·정비로 reference measurement 자체가 변화하는지도 따로 점검한다.

### 5.4 사전 판정 계약: 검출, 오검출, 정비 시간, 실질 유출을 함께 검증

[제안, 수학적 정의] 독립 평가 결과 y_j∈{0,1}와 봉인 예측 p_j를 비교한다. 동일 크기/클래스/조건 층 s의 실제 참 결함 n_s>0에 대해

$$
e_{P,s}=100\left(\frac{\sum_{j\in s}p_j-\sum_{j\in s}y_j}{n_s}\right)\ [\mathrm{pp}],\quad
e_{FA}=\frac{\sum_r A_{0,r}\hat\lambda_r-\sum_r F_r}{\sum_r A_{0,r}}\ [\mathrm{calls/mm^2}],
$$

$$
e_{\Delta P,s}=100(\Delta\hat p_s-\Delta p^{obs}_s)\ [\mathrm{pp}],
\quad e_T=\hat T-T^{obs}\ [\mathrm{s}],\quad
e_Q=\hat Q-Q^{obs}\ [\mathrm{pieces/period}].
$$

n_s는 해당 층에서 참값이 독립 확인된 검사 결함 수. p_j는 동일한 정의의 조건부 확률, A_0,r[mm²] 정상 검증 면적, F_r[건], λ_hat[calls/mm²], T는 실제 자원 점유 시간, Q는 기간 내 기준 품질을 만족하며 완성된 제품 수. 분모 0이면 NA/미판정. 공개 AD2처럼 A_0의 물리 치수가 없을 경우 픽셀 FPR의 차이를 pp로만 검증한다. 위 지표는 본 시험의 계약이며 근거는 각각 방법론의 한계와 원래 표본의 결핍이다. https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2024.110110

면적률은 평균 오차뿐 아니라 분산/상위 리뷰 부하/로트별 편차를 점검한다. POD 평균이 맞아도 중요 클래스의 오류가 상쇄되면 실패다. acceptance tolerance는 결과 공개 전에 다음 방식으로 정한다(산업 수치가 아닌 의사결정 기반 제안).

| 게이트 | 사전 선택 방법 |
|---|---|
| POD/유출 | 클래스별 허용 추가 유출 L_budget[건/기간], 예상 실제 결함 수 N_s[건/기간]를 정하고 허용 calibration 차이 δ_P,s≤100L_budget/N_s[pp]로 역산. 모든 클래스가 별도 기준 만족. |
| 오검출 | 리뷰가 감당할 추가 허위 건수 F_budget[건/기간]와 검사 정상 면적 A_period[mm²]로 δ_FA=F_budget/A_period[calls/mm²] 산정. 리뷰 부하 분포의 허용 상위 분위수는 생산계획에서 별도 정의. |
| 폭 | 공정 허용 규격, 해당 결함 클래스의 결정 위험, 기준 U_ref와 기하/정합 오차에 맞추어 δ_a 설정. reference uncertainty가 크면 시험 불능 또는 불확도 포함 판정. |
| 처리 시간/생산능력 | 실제 병목의 사이클 시간, buffer, 필요한 양품 산출에 따라 δ_T[s] 및 δ_Q[pieces/period] 지정. |
| 판정의 불확도 | 사전 지정한 신뢰수준 및 다중 클래스 판정 규칙, 시편/로트/장비 군집 단위 구간. 차이 구간이 허용 밴드 안에 완전히 포함될 때 동등성 통과; 경계와 중첩하면 보류, 완전히 벗어나면 실패. 개선 판정은 별도 방향성·비용 기준 사용. |

실제 고객 기준, δ_P/δ_FA/δ_T, 허용 유출량, 정비 회복계수는 not found. 예시로 5 pp를 보고 결과에 맞추어 확정하는 식으로 허용치를 정하지 않는다. 구간 기반 검증 근거 및 reference tolerance 반례: https://ntrs.nasa.gov/citations/20110015149 ; https://doi.org/10.3390/s26185853

## 6. 정비가 검출을 개선해도 생산 성과가 나빠지는 조건

이 절은 제조 시뮬레이터 의사결정의 반례를 구성한 수학적 설계이며, 해당 정비 실험의 실측 인과 계수를 찾았다는 의미가 아니다. 공개 자료는 정비가 아닌 검출 해상도/처리시간 상충을 보여 준다. https://doi.org/10.1007/s11263-026-02743-0

정비는 자원 점유 사건으로 표현하고, 검사기에 대한 정비와 생산 장비 정비는 상태 소유자를 구별한다. 검사 자원이 정비 중이면 그 자원에서 검사 처리량은 0이지만 우회 검사나 다른 장비가 가능한 생산라인 전체의 출력이 반드시 0이라고 가정하지 않는다.

$$
A^{\rm resource}_{avail}=\frac{T_{\rm scheduled}-T_{\rm down}}{T_{\rm scheduled}},
\qquad
C=C_{\rm maint}+C_{\rm queue}+C_{\rm review}+C_{\rm rework}+C_{\rm escape}+C_{\rm lost\,output}.
$$

T_scheduled[s]는 비교 기간의 계획 자원 시간, T_down[s]는 그 중 다운타임의 합집합; 가용률은 무차원. 비용 항목들은 같은 화폐 또는 게임 비용 단위를 사용하고, 이미 lost output의 가치에 포함된 시간 비용을 중복 가산하지 않는다. C_escape는 미검출/최종 유출의 비용이지 후보 검출 실패 그 자체와 반드시 동일하지 않다. 목표는 총 검사 건수가 아니라 최종 양품 산출 및 실제 유출을 동일 기간의 대조 정책과 비교하는 것이다.

[합성 반례 1] 정상 상태에서 1000개의 실제 결함 기회 중 80% 검출, 정비 후 90% 검출이라는 가정에서 기회가 동일하면 miss 200→100이다. 그러나 정비로 검사 가능량이 800개로 감소하고 나머지 200개 실제 결함 기회를 검사하지 않은 채 출하한다고 가정하면 정비 정책의 실제 전체 유출은 800×0.1+200=280건이다. 조건부 POD는 개선되었지만 실제 유출은 악화된다. 우회로를 보류/폐기한다면 유출이 아니라 생산량/납기 손실로 계산해야 한다. 이 수치는 게임 반례이며 실측 범위가 아니다.

[합성 반례 2] 기대 회피 비용이 줄어들어도 병목 정비 시간 비용이 더 크면 경제적 순효과가 반대다. 정책 1의 추가 회피 유출 ΔE_esc[건], 추가 허위 리뷰 ΔF[건], 정비 증가 ΔT[s]를 정의하면 단순화한 비교량은

$$
\Delta C=C_m+c_t\Delta T+c_r\Delta F-c_e\Delta E_{\rm esc}.
$$

C_m[비용]은 추가 정비 자체 비용, c_t[비용/s]는 독립적으로 추정한 생산능력/시간의 한계가치, c_r[비용/건]은 추가 리뷰 단가, c_e[비용/건]은 유출의 기대 단가. c_t가 시간과 WIP에 따라 바뀌는 실제 라인에서는 위 선형화가 근사에 불과하며 전체 시뮬레이션 장부로 계산한다. ΔC>0이면 검출이 개선돼도 비용 기준 악화. 개입 효과를 검출과 경제로 분리 판정한다. 실제 c_t,c_e,c_r 및 정비 후 회복 함수의 측정은 not found.

한정된 검사 시간에서 더 큰 이미지 또는 다중 조명은 검출 성능을 높일 가능성이 있으나 부하 제약을 위반할 수 있다는 근거는 MVTec AD 2 Fig. 6이다. 이 자료의 GPU latency를 TAKT의 현장 검사 장비 시간으로 복사하지 않는다. https://doi.org/10.1007/s11263-026-02743-0

## 7. 구현 채택/기각 규칙 및 조사 한계

[제안] 기존 SurfaceInspectionPOD.v1에 counter-evidence test gate를 추가한다. 구조만 adopted-method, 계수는 calibration-pending, 독립 검증은 independent-validation-pending. M0→M1의 복잡도 증가 자체를 진보로 채점하지 않는다.

| 반증 시험 | 실패 시 조치 |
|---|---|
| 독립 실제 결함 크기 구간에서 monotonic POD 잔차/큰 결함 miss 확인 | logistic 외삽 제한, 가림/ℓ 식별 시험, bin별 검증 |
| 동일 장비 조명 개입 후 표준화한 조건부 POD 및 λ가 달라짐 | 단일 곡선/단일 λ 폐기, 조건층을 늘리거나 OOD 보류 |
| 단일 score 문턱이 실제 최종 hit/miss를 충분히 설명하지 못함 | 후보 탐색→판정의 관측 모형으로 전환, 실제 score 로그 재수집 |
| 정상 면적 기준 Poisson 잔차 과산포/군집 또는 과소산포 | 조건부 강도·대안 계수모형 또는 경험 분포. 데이터 없이 임의 k로 수치 맞추지 않음 |
| 참값 검증이 양성 후보에만 존재 | 전체 POD와 λ 미판정, 정상 판정품 포함 확률 표본검사 |
| 라벨 치수와 독립 계측 차이가 허용폭보다 큼 | 크기 회귀 보정 중단, 기준 개선 또는 불확도 포함 모델 |
| 같은 참 결함 반복 검사에서 miss 상관이 큼 | 독립 재검사 이득 가정 제거, 공통 실패 state |
| 정비 후 조건부 POD 개선에도 유출/양품/비용 게이트 실패 | 정비 권고 기각 또는 제약된 대안 평가 |
| 공개 벤치마크 성능은 높지만 실제 고정 문턱 검증/처리시간 실패 | 랭킹 점수로 출시/물리 검증 승인 금지 |

직접 근거: https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.21949/1403546 ; https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2024.110110 ; https://doi.org/10.3390/s26185853 ; https://pubmed.ncbi.nlm.nih.gov/6871349/

조사 한계 및 의사결정 공개:
- 기존 webgpt.md를 GitHub plugin으로 읽었고, 주요 신규 출처 및 일반 조사와 겹치는 표준을 구분했다. 논문/보고서, 공식 데이터 저장소와 표준 공개 범위를 중심으로 웹 검색했다. 유료 표준 전문 전체와 원시 이미지 아카이브를 확보하지 않았다.
- FAA PDF 텍스트의 Tables 2–3, 5–6 및 관련 절을 읽었으나 페이지 화면 확인 요청은 cache miss로 실패했다. NASA DOEPOD 일부 문서는 검색된 공식 NTRS 설명을 확인했으며 직접 페이지 열기 제한(403)이 있었다. 표준의 완전한 조항 검증이나 NASA 자격시험 구현 검증으로 확대하지 않는다.
- Pradhan & Sarlo 논문의 공개 검색 본문/초록에서 측정 조건, 불확도 및 데이터 DOI를 확인했으나 PMC/출판사 직접 페이지 및 DOI 데이터 연결 열기에 실패했다. 원시 파일/행 확인, 전체 데이터 재실행 not found. Siemens 논문의 공개 검색 본문과 공식 데이터 레코드를 확인했지만 PMC/ScienceDirect 직접 페이지 접근 제한 및 파일 목록 확인 실패. AutoVI 논문의 직접 DOI 열기 제한이 있었으나 검색 본문에서 표/결론, Zenodo 공개 설명과 파일 목록을 확인했다. Vo et al.은 IEEE 공개 초록 범위에서만 사용했다.
- 실제 대상 검사기의 published transferable logistic coefficient, λ_FA, 반복 검사 상관 및 정비 전후 독립 데이터: not found. 공개 실험으로 실제 TAKT 예측을 봉인하고 오차/합격을 확인한 사례: not found/미실행.
- ℓ을 포함하는 조건부 모형, NB 후보, IPW, 세 개 홀드아웃 및 다중 경제 판정 게이트는 이번 연구자가 선택한 설계다. 이들에 대한 현장 교정 데이터는 없다. 모든 합성 계산은 원문 실측과 명확히 분리하였다.
- 정식 재현 실패와 보편적 무효 효과를 증명한 것으로 과장하지 않았다. NDE와 콘크리트, 사람의 시각 탐색, 실제 생산 AOI, 산업 AI 벤치마크의 증거를 각각의 도메인에 한정한다. 특히 null result의 효과 한계, 대조군, 신뢰구간 및 검정력을 확인해야 한다.

## 8. 이 관점이 우리 경우에 바꾸는 것 → 출처

| ID | 권고/변경 및 판정 | 직접 근거 URL |
|---|---|---|
| C01 | 크기만의 POD를 기본 비교모형으로 강등. 기하 가림·큰 결함 miss·외관 조건을 검증하고 필요 시 제한상한/구간별 POD. | https://doi.org/10.21949/1403546 ; https://doi.org/10.1007/s10921-019-0628-z ; https://ntrs.nasa.gov/citations/20090026530 |
| C02 | 치수 명세와 가시성 명세 분리. 평균 lux/ppi/픽셀 라벨을 실제 계측으로 오인하지 않음. 조명 정비 효과 0 또는 악화도 허용. | https://www.iso.org/standard/70820.html ; https://rosap.ntl.bts.gov/view/dot/12923/dot_12923_DS1.pdf ; https://doi.org/10.1007/s11263-026-02743-0 |
| C03 | score threshold와 탐색·최종 판단 분리. 반복 검사 공통 실패와 test 정규화 누수 방지. | https://doi.org/10.1007/s10921-019-0628-z ; https://doi.org/10.1007/s11263-026-02743-0 |
| C04 | 정상 판정품 확률표본 독립 검증 없이는 POD 및 전체 λ 승인 금지. 양성 조건부 데이터는 리뷰 모형만. | https://doi.org/10.1016/j.dib.2024.110110 ; https://data.mendeley.com/datasets/99jzmh9658/1 ; https://pubmed.ncbi.nlm.nih.gov/6871349/ |
| C05 | 픽셀 FPR/지역 overlap과 calls/mm²·결함 hit를 분리. Poisson은 잔차·군집 검증 후 제한 채택. | https://doi.org/10.1007/s11263-026-02743-0 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm |
| C06 | 기존 benchmark 1위의 운영 신뢰성 추정 금지. AutoVI 및 AD2 조명 이동을 별도 stress test에 편입. | https://doi.org/10.1016/j.compind.2024.104151 ; https://zenodo.org/records/10459003 ; https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1109/ACCESS.2026.3735579 |
| C07 | 물리 폭 계측·기준 불확도·반환률을 독립 검증. 과분할 보정의 과소분할 실패를 별도 시험. | https://doi.org/10.3390/s26185853 ; https://doi.org/10.7294/29361029 ; https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e |
| C08 | 희소 실제 불량 환경에서 사람 리뷰의 별도 성능을 시험. 고정 자동검출기에는 사람의 prevalence 효과를 무단 전용하지 않음. | https://doi.org/10.1038/435439a ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3064483/ |
| C09 | 정비·해상도·검사 처리시간에 생산능력과 유출을 함께 반영. 실측 없는 회복계수 미채택. | https://doi.org/10.1007/s11263-026-02743-0 ; https://doi.org/10.1016/j.dib.2024.110110 |
| C10 | scene/균열/로트 단위 홀드아웃, 사전 허용차, 독립 참조·불확도, 비용 계약을 모두 충족할 때만 검증 완료. 현재 미실행. | https://ntrs.nasa.gov/citations/20110015149 ; https://doi.org/10.3390/s26185853 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 |
