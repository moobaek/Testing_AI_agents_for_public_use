---
id: T106-webgpt-data
question_id: T106
domain: quality-metrology-maintenance
source: webgpt-data
title: 도막 두께 측정의 바탕재·곡률 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_THICKNESS 행의 공정 모델·실측 연결 한계
---
# T106 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 생산 부품 건조 도막 두께(DFT) 계측 불확도: 재사용 가능한 실측 증거와 검증 자산

조사일: 2026-11-29. 이 보고서는 일반론의 재작성 대신 공개 데이터, 기준물, 정량 실험, 코드 및 재현 계약의 관점에 집중한다. Deep Research를 사용하지 않았다. 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T106/webgpt.md 를 master에서 읽었으며, ISO 2178의 Annex D/G, Fischer 등의 프로브 사양, ISO 19840의 보정값, NIST SRM 1359b, Mihaljević 등의 단면 측정, Dong 등의 자동차 다층 도막, Careri 등의 게이지–SEM 비교, Hudomalj 등의 열용사 사례 및 일반 Gage R&R 설명은 이미 조사되어 있어 반복하지 않는다. 다만 동일한 측정량·표준을 연결하는 데 필요한 최소한의 교차 참조는 유지한다.

## 0. 판정 요약: 확보 가능한 것과 확보하지 못한 것

**추천: 실제 두께와 계측기 상태를 분리한 조건부 국소 보정 모델을 채택하되, 계수를 공개 자료의 숫자로 일괄 채우지 않는다. 공개 자료를 각각 다른 종류의 검증 계약으로 등록한다.** 특히 기재가 바뀌어도 평판에서 맞춘 조정값을 그대로 쓸 수 있다는 가정은 공개 실험으로 반증 후보를 구성할 수 있다. 아래 Sekatskii 등의 실험은 조정 방식과 기재 두께를 구분한 관측 사례다. https://doi.org/10.1088/1757-899X/537/3/032068

| 필요한 증거 | 확보한 신규 후보 | 현재 사용 가능 범위 |
|---|---|---|
| 동일 기준 두께에 대한 조정 방식·기재 변화 | Sekatskii et al. 2019, Fig. 2–3 | 조건 변경의 실패/개선 방향 검증, 원시 반복값에 의한 계수 적합 불가 |
| 포일 실제 표시값 및 기준판 인증 불확도 | INSIZE 9503 예시 라벨, NIST SRM 1363b 인증서 | 단위·참조값·불확도 데이터 계약, 실물 구매·개별 인증서 필요 |
| 독립 단면 측정 | Knarreborg et al. 2022, Guterres 2021 공개 데이터 | 단면 및 다른 측정 방식의 부분 검증, 자력식의 직접 검증 아님 |
| 위치 이동·지그 영향 | Jaśniok et al. 2021 | 표면 위치 선택과 금속 지그 영향의 재현 설계 |
| 반복성·재현성·수치 알고리즘 | NIST MPC441/MPC61/MPC536, StRD Pontius | 통계 모듈·자료 처리 테스트, 도막 물리 계수와 단위 전이 불가 |
| 불확도 전파·영상 분석 | GTC, NIST Uncertainty Machine, NASA AQUAMI-TGO | 모듈별 계산 및 영상 분석의 재현성 |
| 시각 검사·공정 데이터 | CoatingVision, Molefe et al. | 검사 분류 및 도막 형성 관련 모듈, DFT 참값 아님 |
| 동일 위치의 생산 부품·기준 포일·게이지 반복·단면 참값·정비 개입 및 소요시간을 통합한 공개 벤치마크 | not found | 실물 시험 필요 |
| 위 문제를 독립 참값으로 평가하는 공개 경진대회 및 고정 홀드아웃 리더보드 | not found | 자체 검증 계약 필요 |

출처(표의 각 행 순서): https://doi.org/10.1088/1757-899X/537/3/032068 ; https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf ; https://tsapps.nist.gov/srmext/certificates/archives/1363b.pdf ; https://doi.org/10.3390/app122312397 ; https://doi.org/10.17632/mpyytj2pzk.1 ; https://doi.org/10.3390/ma14143959 ; https://www.itl.nist.gov/div898/handbook/datasets.htm ; https://www.itl.nist.gov/div898/strd/lls/data/Pontius.shtml ; https://github.com/MSLNZ/GTC ; https://uncertainty.nist.gov/ ; https://github.com/nasa/AQUAMI-TGO ; https://doi.org/10.1038/s41597-025-06419-1 ; https://zenodo.org/records/14527370 .

### 0.1 증거 등급과 조사 범위

[확립]은 표준의 적용 범위 또는 공개 실험에서 직접 관찰된 결과라는 뜻이다. [조건부]는 특정 장비, 기재, 두께, 환경에서만 확인되었다는 뜻이다. [통상 실무]는 측정 절차와 교정 관행을 의미한다. [제안]은 이 보고서에서 선택한 시뮬레이터 설계·시험 계약이다. [미확립/논쟁]은 서로 다른 측정량의 등가성이나 계수 전이 등 검증되지 않은 주장이다. 직접 반대되는 연구가 발견되지 않은 경우 이를 학계의 확립된 논쟁이라고 부르지 않는다. not found는 이번 조사에서 확인하지 못한 것이며, 존재하지 않는다는 단정이 아니다.

공개 논문, 공식 표준 페이지, 국가 계측기관 자료, 연구 저장소, 공개 코드 및 공급사 자료를 검색했다. 논문 본문과 데이터 저장소 메타데이터를 대조했지만 모든 ZIP/원본 사진을 다운로드하여 실행하지는 않았다. 일부 PDF 페이지 이미지 호출은 실패했으므로 해당 자료는 읽을 수 있는 본문·표·캡션까지만 사용했다. 그래프에서 보이지 않는 숫자를 만들어 내거나 선의 좌표를 임의로 읽지 않았다. 자료 라이선스와 논문 라이선스, 코드 라이선스, 실물 표준 구매를 분리한다.

가정: 경화된 금속 기재 위 유기 도막의 전자식 자력/와전류 측정이 주 대상이다. Fe와 NFe 프로브, 다층 도막에서 총 두께와 개별 층 두께, 표면 법선 국소 두께와 프로브 감응 면적 평균은 별도 측정량이다. 틱 길이 Δt [s]는 구성값이며 물류판의 30초를 제조 공정에 그대로 적용하지 않는다. 실제 TAKT 공장의 도장 기재·프로브 형번·규격·검사시간·정비시간·원시 참값은 not found(제공되지 않음). 따라서 구체 수치의 합격선은 사용자 확정값이 아니라 사전 계약 예시로만 제안한다.

## 1. (a) 어떤 실험 자료가 공정 경계와 측정량을 고정하는가

### 1.1 재현성 있는 실험의 최소 입력

[제안] 시뮬레이터의 공정 모듈은 실제 도막을 생성하고, 검사 모듈은 실제 도막에 대한 관측값을 생성한다. 실물 실험에서는 실제 상태 H를 직접 알 수 없으므로 인증 기준 또는 독립 단면 z와 비교한다. 측정량 정의의 근거는 ISO 2178:2016, ISO 2360:2017, ISO 1463:2021 및 JCGM 100:2008이다. https://committee.iso.org/standard/63004.html?browse=ics ; https://www.iso.org/standard/69943.html ; https://www.iso.org/standard/78374.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

| 입력·참조 | 단위·측정 방법 | 공개 재현 증거와 추가로 필요한 입력 |
|---|---|---|
| 재료 및 기재 두께 m | 재료/lot ID, 미크로미터 mm; 필요시 상대 투자율 무차원 또는 전도도 S/m | Sekatskii의 동일 조정 기준에서 기재 두께 변경. 실제 투자율·전도도 개별 측정값 not found. https://doi.org/10.1088/1757-899X/537/3/032068 |
| 곡률 κ, 모서리 e | 부호 있는 주곡률 mm⁻¹ 또는 R [mm], e [mm]; CAD/형상 측정 | 프로브별 허용 반경·모서리 거리와 조건부 실험. 실제 형상별 원시 편향 표 not found. https://doi.org/10.1088/1757-899X/537/3/032068 ; https://committee.iso.org/standard/63004.html?browse=ics |
| 표면 조도 | Ra/Rz 또는 별도 정의된 RMS [µm], 평가 길이·방향·필터 포함 | Ketelsen의 다층 시편 조도 조건. 서로 다른 조도 정의를 임의 환산하지 않음. https://doi.org/10.3390/app12083744 |
| 기준 포일 f | 인증 실제 두께 µm, U [µm]·k·serial·유효성, 중심/접촉면 | INSIZE 라벨, 개별 인증서 확보 필요. https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf |
| 프로브 | 방식·serial·기재 조정 모드·접촉 위치·재접촉 횟수·운영자·방향 | Sekatskii의 영점/두 점 조정과 Jaśniok의 지그. 프로브 힘의 원시 측정 not found. https://doi.org/10.1088/1757-899X/537/3/032068 ; https://doi.org/10.3390/ma14143959 |
| 독립 단면 z | µm, 이미지 스케일 µm/pixel, 단면 법선·좌표·층 경계 및 기준 불확도 | Knarreborg, Guterres. 자력식과 위치 대응된 생산 부품 단면 원시 자료 not found. https://doi.org/10.3390/app122312397 ; https://doi.org/10.17632/mpyytj2pzk.1 |
| 검사·정비 사건 | 시각 s, 자원 ID, 시작/종료, 조정 전후 상태 및 부품 ID | 조정 방식의 라벨은 Sekatskii에 존재. 소요시간 및 실제 생산 손실의 독립 측정 not found. https://doi.org/10.1088/1757-899X/537/3/032068 |

[통상 실무] 교정·검증·조정의 의미를 구별하고, 무도장 대표 기재에서 조정 및 확인을 실시한다. 매 측정이 공인 교정이라는 기록은 부적절하다. ASTM D7091-22의 적용 범위와 기존 보고서 참조. https://store.astm.org/d7091-22.html

### 1.2 위치를 변경한 반복은 순수 반복성이 아니다

Jaśniok 등의 2021년 연구(Materials 14(14), 3959)는 자력식/전자식 두께 측정의 공간 배치와 지그 영향을 다룬다. 36개의 격자 영역, 영역마다 서로 다른 5개 측정 위치, 20 mm 간격으로 구성한 실험 설계를 확인할 수 있다. 36×5=180개의 위치 측정이라는 설계 수는 동일 위치 180회 반복을 뜻하지 않는다. Testan DT25 FN 프로브와 지그의 자석 영향에 따른 측정 위치 변경을 설명한다. 위치·도막 변동·자석 교란이 포함된 관측 분산을 모두 게이지 반복성으로 사용하면 안 된다. 근거: https://doi.org/10.3390/ma14143959 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8303710/ (본문 §4.3, §5.3, Fig. 6, 9, 10).

[조건부] 이 사례는 생산 부품 검사 지그의 간섭·샘플링 계획 검증 후보이다. 입수: PMC의 공개 본문/그림 또는 출판사 https://www.mdpi.com/1996-1944/14/14/3959 . 완전한 180개 위치별 원시값·동일 점 반복·단면 참값·지그 자장의 수치·기재별 계수: not found. 논문 공개 열람 가능 여부와 재배포 라이선스는 별개이며 이번에 데이터셋 별도 허가를 확인하지 못했다. 저자에게 위치별 수치 및 지그 도면을 요청하는 것을 권고한다.

## 2. (b) 데이터로 식별 가능한 축약 모델과 불확도 식

### 2.1 관측 모형을 증거 단위로 분리

[제안] 일반론의 물리식을 다시 유도하는 대신 실제 보정 실험과 맞물리는 다음 형태를 사용한다.

$$
y_{ijrok}=\mathcal{Q}_{d}\left[H_{ij}+b_k+g_k(H_{ij}-f_0)+B_c(H_{ij})+a_o+\epsilon_{ijrok}\right].
$$

i는 부품, j는 위치, r은 동일 위치에서 다시 접촉한 반복 번호, o는 운영자/지그, k는 틱, c는 기재·형상·프로브·접촉 조건의 조합이다. H와 y [µm]는 실제 및 표시 두께, b [µm]는 기준 두께 f0에서의 계측 편향, g는 무차원 감도 편차, B [µm]는 기준 조건 대비 기재 효과, a [µm]는 운영자/지그 효과, ε [µm]는 평균 0인 단기 반복 잔차, d [µm]는 표시 양자화 간격이다. Q_d(x)=d round(x/d). 조건부 정규성이나 독립성은 현장 잔차 검사로 판정하며 보편 법칙으로 가정하지 않는다. 모델의 식별 구조는 ISO 2178/2360, GUM 및 조정 실험의 재현 목적에서 제안했다. https://committee.iso.org/standard/63004.html?browse=ics ; https://www.iso.org/standard/69943.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1088/1757-899X/537/3/032068

기준 조건 c0에 대해 B_c0(f)=0으로 고정하고, 알려진 실제 포일 f에서 다음 잔차를 얻는다.

$$
q_{cfr}=y_{cfr}-f,\qquad \bar q_{cf}=\frac{1}{n_{cf}}\sum_{r=1}^{n_{cf}}q_{cfr},
\quad B_c(f)=\bar q_{cf}-\bar q_{c_0f}.
$$

같은 기기의 같은 조정 상태, 동일 포일, 가능한 한 동일 온도·프로브 기법에서 비교한다. q, B [µm], n은 유효 반복 수이다. f0를 포함한 기준 조건 두께별 잔차로 b,g를 추정한 뒤 조건별 편향을 따로 식별한다. 동일 데이터로 b와 B의 상수항을 제약 없이 중복 적합하면 식별되지 않는다. [제안] 두께 구간 f1,f2 사이에서 선형 보간을 쓰되 측정 범위를 넘지 않게 한다.

$$
B_c(H)=(1-w)B_c(f_1)+wB_c(f_2),\quad w=\frac{H-f_1}{f_2-f_1},\quad f_1\le H\le f_2.
$$

독립 기준 없는 생산 판독값 y만으로 H와 b를 동시에 알아낼 수 없다. 예컨대 H에 δ를 더하고 b에서 (1+g)δ를 빼면 B가 일정한 구간에서는 동일한 관측값을 만들 수 있다. 이 비식별성은 모형의 대수적 성질이다. 기준 포일과 독립 단면을 분리해야 하는 이유다.

[제안] 국소 민감도는 필요할 때만 산출한다.

$$
\beta_m=\frac{B(m_2,f)-B(m_1,f)}{m_2-m_1},
\qquad \beta_\kappa=\frac{B(\kappa_2,f)-B(\kappa_1,f)}{\kappa_2-\kappa_1},
\qquad\beta_R=\frac{B(R_{z2},f)-B(R_{z1},f)}{R_{z2}-R_{z1}}.
$$

각 단위는 µm/mm, µm·mm, 무차원이다. 한 변수만 바꾸거나 교차 설계로 교란을 통제한 경우에만 민감도로 해석한다. 두 점의 기재 차이를 모든 두께·모든 재질의 상수로 전이하지 않는다. 공개 조정 실험은 이러한 교차 실험을 설계하는 근거이지 기울기 원시 데이터가 아니다. https://doi.org/10.1088/1757-899X/537/3/032068 ; https://www.iso.org/standard/69943.html

### 2.2 반복성과 보정 효과를 별도로 검증

동일 위치/조건을 고정한 그룹 h=1,…,G에서 표본 수 n_h, 전체 유효 관측 N=Σn_h인 경우 pooled within-group variance의 계산은 다음과 같다.

$$
s_h^2=\frac{\sum_r(y_{hr}-\bar y_h)^2}{n_h-1},
\quad s_{\rm rep}^2=\frac{\sum_h(n_h-1)s_h^2}{N-G}.
$$

s [µm], 분산 [µm²], 자유도 N−G. n_h≥2이고 그룹별 독립 반복이며 동일 분산을 가정하는 경우의 추정식이다. 이분산이면 두께·기재별로 분리한다. 같은 부품의 위치를 바꾸는 그룹은 별도의 spatial variance로 취급한다. 동일 점을 n회 독립 재접촉해 평균할 때에만 표준 불확도 s_rep/√n을 쓴다. 날짜·운영자·부품 효과 또는 공유 포일 오차는 n으로 나누지 않는다. NIST 원시 예제와 방법: https://www.itl.nist.gov/div898/handbook/datasets/MPC441.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

$$
u^2(\hat H)=J\Sigma J^{\mathsf T},\qquad U=k_u u(\hat H).
$$

J는 보정된 두께 추정량의 입력별 감도, Σ는 입력 공분산, u와 U [µm]는 표준 및 확장 불확도, k_u는 커버리지 계수다. 상관된 동일 포일·보정계수·기준판 오차는 공분산을 포함한다. k_u=2라고 모든 분포에서 정확히 95%를 보장하는 것은 아니다. 제조사 최대 허용오차 MPE를 반복성 표준편차로 치환하지 않는다. 직사각형 분포를 가정하여 제한값 a를 u=a/√3으로 환산할 때에는 해당 분포 가정을 별도로 기록한다. 이미 조정/반복성/분해능을 포함한 수치에 같은 항을 또 더하지 않는다. 근거: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://uncertainty.nist.gov/

### 2.3 독립 단면의 측정식과 단위 테스트

[확립] 단면을 수직으로 절단·관찰하지 않으면 두께 측정이 달라진다. ISO 1463:2021은 단면 기울기 영향 등을 다룬다. https://www.iso.org/standard/78374.html ; https://www.iteh.fr/catalog/standards/iso/6bb71ba1-e895-49a9-a11d-80c491851b92/iso-1463-2021

[제안] 단순 평행 경계 및 투영 조건에서, 스케일 s [µm/pixel], 영상상의 거리 p [pixel], 이상적인 정상 단면에서 벗어난 각도 θ [rad]를 정의하고 z=sp cosθ [µm]를 사용한다. 각도 정의와 실제 광학 기하가 이 식과 일치하는지 먼저 확인해야 하며, 거친 표면의 평균 두께 문제를 이 식 하나로 해결하지 못한다. 감도는 ∂z/∂s=p cosθ, ∂z/∂p=s cosθ, ∂z/∂θ=−sp sinθ이며 각각의 단위에 맞춘 공분산 전파를 적용한다. 예시로 θ=10°인 단순 투영에서 각도를 무시할 때 상대 과대 추정 secθ−1≈0.0154, 즉 약 1.54%이다(수식으로 계산한 예시). 거친 표면의 절단 방향, 스케일 및 경계 분할의 불확도를 기록해야 한다.

[미확립] 단면의 몇 개 수직선 평균이 실제 프로브의 공간 가중 평균과 언제나 같다는 근거는 not found. 위치 일치와 감응 면적, 기재 조도에 따른 기준면 정의의 차이를 별도 모델 오차로 평가한다. 단면 위치가 알려져 있지 않으면 해당 데이터는 집단 평균 검증까지만 허용한다. https://doi.org/10.3390/app122312397 ; https://doi.org/10.3390/app12083744

## 3. (c) 조정 개입과 기재 영향의 공개 실험: 수치 범위의 출처와 한계

### 3.1 Sekatskii et al. (2019): 조정 전후와 기재 두께가 달라지는 실험

V. S. Sekatskii, O. A. Gavrilova, N. V. Merzlikina, Yu. A. Pikalov, Ya. Yu. Pikalov, I. A. Kaposhko, 2019, IOP Conference Series: Materials Science and Engineering 537, 032068. DOI: https://doi.org/10.1088/1757-899X/537/3/032068 . 공개 PDF: https://elib.sfu-kras.ru/bitstream/handle/2311/128753/sekatskii_2019_iop_conf._ser.-_mater._sci._eng._537_032068_3.pdf?sequence=1 . 논문 첫 페이지의 CC BY 3.0 표시를 확인했다. 별도의 raw CSV 또는 교정 기록 재현 패키지는 not found.

| 조건 | 논문에서 보고한 값/방법 | 검증 활용 |
|---|---|---|
| 조정 방식 | 영점 조정 대 두 점 조정 | gauge.adjust 개입 라벨 |
| 기준 기재 | 두께 13 mm, 직경 50 mm | 기준 조건 c0 |
| 바뀐 기재 | 두께 1 mm | 기존 조정값의 전이 실패 조건 |
| 두께 기준 수와 반복 | 10 수준, 수준마다 5회 판독 | 명목상 완전 교차 2×2×10×5=200 판독 설계, 실제 원시 200행 존재 여부는 not found |
| 명시 허용오차 식 | ±(1+0.03h) µm, h [µm] | 기기별 사양, σ 아님 |
| 기재 관련 명시 조건 | 최소 두께 0.4 mm, 모서리까지 24.5 mm 이상, 곡률반경 40 mm 이상 | 사양과 실제 조정 조건의 교집합이 필요 |
| 보고 위치 | PDF의 실험 방법·오차 계산식 및 Fig. 2–3 | 절대 오차 경향, 조건 변경에 따른 실패 |

위 수치는 전부 해당 논문에 국한된다. https://doi.org/10.1088/1757-899X/537/3/032068 ; https://elib.sfu-kras.ru/bitstream/handle/2311/128753/sekatskii_2019_iop_conf._ser.-_mater._sci._eng._537_032068_3.pdf?sequence=1

논문의 계산 구조를 재현하면, 기준 두께 f와 n회 평균 \bar h [µm]에 대한 체계 오차 Δ_c=\bar h−f, 반복으로 추정한 신뢰구간 반폭 Δ_o=t s/√n [µm]이다. n=5, 자유도 4의 양측 95% t값은 논문에서 2.78로 사용한다. s는 개별 판독의 표본 표준편차 [µm]이다. 이 구간은 기준 자체의 인증 불확도까지 자동 포함하지 않는다. 절대 오차나 반폭만으로는 편향의 부호 및 분산을 고유하게 복원할 수 없다. 근거: 위 논문 실험 계산식.

[조건부 관측] 저자들의 결과 설명에서는 13 mm의 일치 기재에서 영점만으로 조정한 경우 처음 세 기준에서 허용오차 초과가 있었으며 두 점 조정이 개선한다. 반면 13 mm 기재에서 조정하고 1 mm에서 측정할 경우 두 방식 모두 도표의 범위에서 허용오차를 초과했다고 보고한다. 이는 조정 모드와 기재 두께를 분리한 방향성 반례이다. 최소 기재 두께라는 사양을 만족한다는 것만으로 다른 기재에서 조정값을 재사용해도 된다는 결론이 나오지 않는다. Fig. 2–3, https://doi.org/10.1088/1757-899X/537/3/032068 .

**알려진 결함과 채택 제한**:

- 본문에서 장비 측정 상한을 200 µm라고 기술하면서 표준 두께 열거와 그래프에는 1876 µm 부근까지 나타나며 일부 끝점 표기도 서로 일치하지 않는다. 18, 48.6, 101.6 µm 등 명시 범위 안에 드는 세 기준은 후보로 볼 수 있으나 그 밖의 범위를 장비의 유효 측정 범위로 해석할 수 없다. 기재 최소 두께에 관한 일부 문장 표현도 일관되지 않는다.
- 그래프의 절대 오차와 허용오차 식의 관계, 실제 기기 모델·범위에 대한 해석이 불명확한 부분은 원저자/실험 기록 확인 전까지 보류한다.
- 각 기준의 실제 인증서, 보정점 정확한 두께 및 5회 개별 판독, 서명 있는 평균 잔차, 온도, 개입 지속시간: not found.
- 공개 PDF 페이지 이미지 호출 일부 실패로 그래프 좌표를 정밀 추출하지 않았다. 본문이 보고한 방향성만 사용한다.
- 이 실험은 독립 생산 도막 단면이 아니다. 범용 β_m의 하한·상한을 이 논문에서 얻었다고 주장하지 않는다.

출처: https://elib.sfu-kras.ru/bitstream/handle/2311/128753/sekatskii_2019_iop_conf._ser.-_mater._sci._eng._537_032068_3.pdf?sequence=1 .

[제안] 벤치마크 ID DFT-ADJ-2019를 만들고 각 데이터의 원래 범위와 출처의 모순을 메타데이터에 남긴다. 우선 정성적 검증 대상으로 (i) 일치 기재에서 조정 모드에 따라 오차가 달라질 수 있는가, (ii) 기재가 바뀌었을 때 해당 조정 상태를 그대로 합격으로 판정하지 않는가를 확인한다. 실험 수치가 공개되지 않은 부분에는 정량적 pass/fail을 만들지 않는다. 모델 개발자가 이미 본 결과이므로 이 재현은 블라인드 홀드아웃이 아니다.

### 3.2 비철 기재에 대한 표준 부속서 및 비교 측정

ISO 2360:2017의 공식 범위는 비자성 도전 기재 위 비전도 도막의 진폭 감응 와전류법이다. https://www.iso.org/standard/69943.html . 공개된 미리보기 및 부속서 사본에서 반복 측정, 조정, 영향 인자와 실험실 간 비교 내용을 확인할 수 있다. https://www.standards.iteh.ai/catalog/standards/iso/5d8d94ea-01fd-4e01-b0b0-c564077dd14e/iso-2360-2017 ; https://www.scribd.com/document/890850375/ISO-2360-2017

[조건부] 접근 가능한 Annex G 사본의 비교 설계에는 12개 시험실, 6개 알루미늄 시편, 시편의 다섯 측정 위치, 약 9–120 µm의 대상 도막, 12/25/125 µm 포일 및 두 종류의 기준 기재 조정 조건이 나타난다. 이는 제3자 공개 사본을 통해 읽은 조건이므로 정식 ISO 관리본 대조가 필요하다. 시험실별 원시값과 포일 인증서, 기재 전도도별 민감도 계수, 독립 단면 대응표: not found. ISO 표준은 원칙적으로 별도 저작권 자료이므로 이를 자유 배포 가능한 데이터셋으로 등록하지 않는다. 원문 구매 또는 기관 보유 관리본을 통한 재현을 권고한다. 출처: 위 ISO 공식 페이지와 Annex G 사본.

### 3.3 수치 범위 등록표: 계수와 제한의 혼동 방지

| 항목 | 이번 자료에서 확보한 조건부 수치 | 전용 계수로 채택 여부 |
|---|---|---|
| 기재 두께 영향 | 13 mm에서 조정, 1 mm에서 불일치; 장비 사양 최소 0.4 mm | β_m [µm/mm]의 실제 값·범위 not found |
| 모서리/곡률 | 거리 ≥24.5 mm, R≥40 mm로 명시된 한 장비 | β_κ 및 모서리 민감도 not found; 다른 형번 전이 금지 |
| 반복성 | n=5, t=2.78이라는 실험 계산 조건 | 절대 σ_rep 범위 not found |
| 조정 방식 | 영점/두 점 | 전후 signed drift, 감도 변화량의 원시값 not found |
| 다층 예시 조도 | Ketelsen 시편 E 0.4, BC 0.5, CC 0.1 µm RMS | 다른 광학 방식의 특정 시편, β_R 아님 |
| 와전류 비교 | ISO 2360 Annex G 사본 약 9–120 µm, 12 시험실 | 별도 NFe 조건으로 시험; 원시값 not found |
| 정비 점유 | 공개 조정 효과는 존재, 시작/종료 시각 not found | 가상 또는 현장 로그로만 제공, 문헌값으로 가장하지 않음 |

출처: https://doi.org/10.1088/1757-899X/537/3/032068 ; https://doi.org/10.3390/app12083744 ; https://www.iso.org/standard/69943.html ; https://www.scribd.com/document/890850375/ISO-2360-2017 .

[제안] 모델의 envelope는 {방식·형번, 기재 재료/두께, 곡률·모서리, 조도 정의, 온도, 두께 구간, 조정 모드, 지그}별 실제 관측 구간의 교집합으로 등록한다. 장비 카탈로그의 사양은 hard capability check이며 실제 보정 시험의 범위가 validation envelope이다. 둘은 같은 범위가 아니다. 경계 밖이나 필요한 입력 누락 시 out_of_envelope 또는 unknown을 반환한다. 조건 외측에서 계수를 외삽하거나 σ를 키워 자동 합격시키지 않는다.

## 4. (d) 공개 포일·인증 기준판·독립 단면: 실제로 얻을 수 있는 자산

### 4.1 기준 포일: 실제 표시값과 인증 불확도는 다르다

#### F01 INSIZE 9503 calibration foils

입수: 공급사/유통사 PDF https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf . 1페이지 카탈로그이며 구매용 제품 정보다. 표시된 12개 형번의 명목 두께 범위는 11.5–7650 µm이다. 2000 µm 이하의 표기 포일 치수는 45×30 mm, 그 초과는 50×30 mm이다. 균일도 항목은 두께 50 µm 이하 ±0.3 µm, 초과 ±0.6%로 기술되어 있다. 예시 사진의 FL6 라벨(표시 serial 222310007)은 508.8 µm, ±0.6%이며 카탈로그의 해당 명목값은 495 µm로 제시된다. 명목값 대신 사진에 나타난 실제 두께 표시를 사용했을 때의 차이는 13.8 µm이다(단순 뺄셈). PDF 표와 예시 사진을 확인했다.

[조건부] 이 라벨은 실제/명목/균일도 필드의 구분을 위한 데이터 입력 테스트로 적절하다. ±0.6%가 실제 인증값의 확장 불확도 U와 동일하다고 볼 수 없다. 개별 포일의 추적성 체인, 측정 방법, U와 k, 온도 조건 및 서명된 인증서 원본은 not found. 제품의 검사 성적서 제공과 국가 계측기관 교정은 별개다. 구입한 개체의 실제 증명서를 받아야 한다. 라이선스: 카탈로그 열람은 가능하지만 재배포용 오픈 데이터 허가 not found. 실물의 가격·현재 재고 not found. 출처: 위 PDF.

#### F02 Paint Test Equipment calibration foils

공급사 자료 https://www.polytechinstruments.com/products/calibration-foils . 제시된 명목 수준은 25, 50, 75, 125, 175, 250, 500, 750 µm(8개)이며 중심 실제 두께 표시와 ±2% 설명, 선택 가능한 UKAS 추적 교정 관련 설명을 확인할 수 있다. 실물은 공급사에서 주문하는 방식이다. 데이터셋 다운로드가 아니다. 실제 개별 인증서, 원시 판독값, 해당 ±2%의 포함인자 및 불확도 세부 예산은 not found. 라이선스: 공급사 자료의 별도 공개 데이터 라이선스 not found.

[제안] 공급사 간 같은 nominal을 동일한 실물 참값으로 간주하지 않는다. 최소·중간·최대 조정 수준 외에 학습에 쓰지 않은 독립 serial의 포일을 추가 확보한다. 유효 범위를 확인하는 foil ID와 계수 보정에 쓰는 foil ID를 분리한다.

### 4.2 NIST SRM 1363b — 기준판의 불확도 데이터 계약

NIST, Certificate of Analysis, SRM 1363b, 공개 보관 인증서(2021-02-18 발급 표기, 3페이지). https://tsapps.nist.gov/srmext/certificates/archives/1363b.pdf . 기존 보고서의 1359b와 다른 자산이다.

문서의 Table 1(p.2)에는 예시용 serial 및 인증값이 표시된다. 표의 예시값은 다음과 같다(µm, 확장 불확도 U, k=2).

| 인증서 예시 수준 | 예시 인증값 | 예시 U | U/2로 계산한 표준 불확도 |
|---|---:|---:|---:|
| 1 | 237.4 | 3.6 | 1.8 |
| 2 | 351.7 | 5.3 | 2.65 |
| 3 | 467.6 | 4.7 | 2.35 |
| 4 | 599 | 6 | 3 |

위 숫자는 예시 serial을 가진 인증서 표를 읽은 결과이며, 구매자가 받은 실제 세트의 값이 아니다. 해당 문서의 포함확률 설명을 적용하고 실제 serial별 증명서와 대조해야 한다. 45×45 mm의 AISI 1010 강재 기재, 무도장 기준판 1장과 코팅 기준판 4장이 설명되며, Cu/Cr 코팅과 표준 인증에 사용한 비교 측정 절차가 기술된다. 인증값 결정에 자기 유도 비교 측정이 관여하므로, 동일 자력식 변환 방식의 독립적인 단면 참값이라고 취급하지 않는다. 표준판과 실제 유기 도막의 동등성도 확립된 것이 아니다. 출처: https://tsapps.nist.gov/srmext/certificates/archives/1363b.pdf .

[조건부] 검증 가능: 인증값·U·k 수신, µm와 기타 단위 간 환산, 보정 수준 및 독립 확인 수준 선택, 보정 불확도 전파. 불가능: 실제 도장 부품의 곡률·조도·기재 편향, 개별 판독 반복성, 정비 전후 품질 변화. 표준판 표면 훼손이나 연마는 인증 상태를 무효화할 수 있으며 표준판의 판독 표준편차와 인증 U를 혼동하지 않는다. 실제 원시 인증 측정 기록: not found. PDF 페이지 이미지 호출 실패로 문서 텍스트 및 표를 사용했다. 문서의 다른 SRM 번호가 등장하는 단종 관련 표기는 현재 1363b 공급 상태의 확실한 근거가 아니므로 실물 공급 여부는 별도로 확인해야 한다.

입수: NIST SRM 사이트 https://www.nist.gov/srm 및 archive https://shop.nist.gov/ccrz__CCPage?cclcl=en_US&pageKey=SRMArchive . archive의 존재는 판매 가능성을 뜻하지 않는다. 재고/가격/유효 serial 확인 not found. 라이선스: NIST의 일반 공개·저작권 안내 https://www.nist.gov/copyrights-disclaimers ; https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications . 모든 SRD·타인 저작물·실물에 무조건 자유 라이선스를 적용하지 않는다.

### 4.3 독립 단면 수치 A — 건조/물 환경에서 다른 측정 방식

Knarreborg, Hjortshøj-Nielsen, Mølvig, Bæk, Jepsen, Lange (2022), Applied Sciences 12, 12397. DOI https://doi.org/10.3390/app122312397 ; 공개 본문 https://www.mdpi.com/2076-3417/12/23/12397 . Table 1에서 실제 건조 도막에 대해 독립 3D 광학 단면과 THz 계측 추정값을 비교할 수 있다.

| 측정 방식 | 논문 Table 1의 두께 [µm] | 오차 표현의 의미 |
|---|---:|---|
| Alicona 3D 광학 단면 | 230 ± 9.4 | 단면 측정의 표준편차로 보고, 인증 확장 불확도와 동일하지 않음 |
| 건조 환경 THz-CCS | 235 ± 0.2 | 논문이 보고한 추정 및 변동, 독립 단면 불확도 아님 |
| 물 환경 THz | 232.8, −3.1/+6.3 | 논문이 제시한 68% 구간의 비대칭 표현 |
| 도포량에서 추정 | 200 | 단면 참값 대신 사용할 수 없음 |

출처: 위 논문 Table 1. 단면 평균을 단순 비교 기준으로 삼으면 건조 추정 평균 차이는 +5 µm, 물 환경은 +2.8 µm이다(원문 수치의 뺄셈). 이것은 동일 위치 개별 오차 RMSE가 아니다. 표의 오차 표현이 서로 다르므로 기계적으로 같은 분산으로 합치지 않는다.

입수 및 크기: 본문 Table 1, 해당 방법 및 파형 분석 그림, DTU 저장소 사본 https://orbit.dtu.dk/files/299788134/applsci_12_12397_v2.pdf . 공개 본문 외 파형별 CSV, 위치 대응표, 단면 장비 교정 불확도의 완전한 예산, 실제 raw 파일 수·바이트 수: not found. 데이터는 요청 경로가 필요한 것으로 판단되며 다운로드 가능한 공개 재현 패키지를 찾지 못했다. 논문 라이선스와 원시 실험 데이터의 재사용 권리는 분리 확인해야 한다(별도 데이터 라이선스 not found).

[조건부] 검증 가능: 독립 단면과 관측 평균의 분리 저장, 비대칭 불확도 처리, 건조/물 환경 라벨의 적용. 불가능: 자력식 및 와전류식 반복성·곡률·기재 계수, 개별 위치의 참 오차, 정비 효과. 모델에 이미 알려진 Table 1 수치를 넣는 것은 산술 재현이지 실제 홀드아웃이 아니다.

### 4.4 독립 참조 수치 B — 자동차 다층 도막에서 측정량 차이

Ketelsen et al. (2022), Applied Sciences 12, 3744. https://doi.org/10.3390/app12083744 ; TU Berlin 저장소 공개본 https://api-depositonce.tu-berlin.de/server/api/core/bitstreams/7af72d7b-fde0-4b95-9081-dad412a8037c/content . 논문 CC BY 4.0. Table 1에서 금속 기재 위 세 층(투명층 CC, 베이스 BC, 전착층 E)의 측정 방법별 수치를 제공한다.

| 층 | Ellipsometry [µm] | Reflectometry [µm] | Confocal [µm] |
|---|---:|---:|---:|
| CC | 39.5 ± 0.2 | 39.6 ± 0.1 | 40 ± 0.9 |
| BC | 44.9 ± 0.4 | 42.8 ± 0.1 | not found(Table 1에서 수치 없음) |
| E | 17.1 ± 0.5 | 18.1 ± 0.1 | not found(Table 1에서 수치 없음) |
| 합(계산값) | 101.5 | 100.5 | not found |

논문은 동일 점 반복에서 유래한 변동을 언급한다. 표의 모든 ±를 같은 k의 확장 불확도로 간주할 수 없다. 시편의 RMS roughness는 E 0.4, BC 0.5, CC 0.1 µm로 기술되며 측정 spot은 약 1 mm 규모의 조건이다. 출처: 위 논문 Table 1 및 실험 조건. 합의 분산은 층별 공분산 없이는 계산할 수 없다. CC에서만 독립 confocal 수치와 직접 비교 후보가 존재한다. BC/E의 개별 독립 단면 참값·불확도와 위치 대응 원시값은 not found. 페이지 이미지 호출 실패로 표의 텍스트를 이용했다.

검증 가능: 총 두께와 층별 두께가 다른 측정량이라는 계약, 합계 산술, 다른 광학 장치간 비교. 불가능: 자력식 게이지의 BC/E별 계수나 조도 기울기 추정, 총 두께에 대한 독립 참값 선언. 원시 파일 수 및 코드 라이선스 not found.

### 4.5 공개 다운로드 가능 후보 — Guterres의 SEM 단면 데이터

Guterres (2021), Mendeley Data, version 1. DOI https://doi.org/10.17632/mpyytj2pzk.1 ; 다운로드 https://data.mendeley.com/datasets/mpyytj2pzk/1 . 표시 라이선스 CC BY 4.0. 데이터 설명에서 SEM 단면 이미지 및 측정값, 관련 연구 링크 https://doi.org/10.1016/j.wear.2019.04.005 를 제공한다. 연계 논문의 저자 목록·연도와 데이터 게시자의 이름이 일치한다고 추정하지 않는다.

SEM JEOL JSM-6510LA, 20 kV, working distance 16 mm와 ImageJ 사용이 설명되며, 4개 시편에서 각각 10개 두께 측정(명목상 40개 측정)을 기술한다. 데이터 페이지의 Fig. 7(a–d) 관련 설명에 따른 평균은 다음과 같다.

| 시편/사전 열처리 조건 | 보고 평균 [mm] | µm 환산 |
|---|---:|---:|
| S4 사전 예열 없음 | 0.011 | 11 |
| S1 500°C | 0.012 | 12 |
| S2 700°C | 0.015 | 15 |
| S3 900°C | 0.020 | 20 |

출처: https://data.mendeley.com/datasets/mpyytj2pzk/1 . 이 자료는 확산층 관련 단면이며 자동차 유기 도막의 DFT 그 자체가 아니다. 온도 라벨은 공정 변화이며 게이지 유지보수가 아니다.

**결함/격리 필요**: 설명에 S4의 편차가 1.72 mm, S2의 편차가 1.165 mm로 기재되어 평균 두께 0.011/0.015 mm에 비해 지나치게 크다. S1/S3에는 0.001 mm로 표시되는 편차도 있다. 원자료 및 단위를 대조하기 전까지 오류인지 다른 정의인지 판정할 수 없으며, 임의로 µm로 고쳐 사용하지 않는다. 단면 스케일의 추적성 및 장비별 확장 불확도 not found. Download All로 입수 가능하나 실제 파일 목록·바이트 수와 40개 개별 수치를 이번 조사에서 다운로드하여 검증하지 못했다. 따라서 원시 데이터 완전성은 미확인이다.

[제안] 단위 변환 테스트 및 영상 처리 모듈의 후보 자산으로 등록한다. 이상 분산은 quarantined로 표시하며 분포 학습·오차 한계 추정에서는 제외한다. 정량적 도막 물리 모델의 적합 데이터로 채택하지 않는다.

### 4.6 공개 실측 증거 수준

| 자산 | 실제 독립 참조 | 원시 판독 | 라이선스/입수 상태 |
|---|---|---|---|
| Sekatskii 2019 | 두께 기준, 실제 인증 불확도 not found | not found | CC BY 3.0 논문 |
| INSIZE | 사진의 실제 포일 표기, 인증서 not found | not found | 제품 구매, 데이터 허가 not found |
| NIST 1363b | 인증값과 U의 예시, 실제 serial 별도 | not found | 공개 보관 인증서, 실물 별도 |
| Knarreborg 2022 | 광학 단면 평균 | not found | 공개 논문, 별도 데이터 허가 not found |
| Ketelsen 2022 | CC confocal 수치 | not found | 논문 CC BY 4.0 |
| Guterres 2021 | SEM 단면 데이터 설명 | 다운로드 후보, 개별 판독 미확인 | CC BY 4.0 |

출처: https://doi.org/10.1088/1757-899X/537/3/032068 ; https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf ; https://tsapps.nist.gov/srmext/certificates/archives/1363b.pdf ; https://doi.org/10.3390/app122312397 ; https://doi.org/10.3390/app12083744 ; https://doi.org/10.17632/mpyytj2pzk.1 .

## 5. 통계 벤치마크: 공개 원자료로 구현을 먼저 검증

DFT의 모든 입력을 만족하는 원자료가 없다고 해서 계측 통계 모듈까지 검증 불가능한 것은 아니다. NIST의 공개 수치 자료는 계산 엔진, 반복성의 분모, 데이터 파싱, 검증 분할의 테스트를 제공한다. 그 결과를 물리 계수로 복사하지 않는다.

### 5.1 NIST MPC441 — 동일 측정계 반복성의 요약 자료

NIST/SEMATECH e-Handbook, Measurement Process Characterization, 공개 ASCII 자료 https://www.itl.nist.gov/div898/handbook/datasets/MPC441.DAT ; 목록 https://www.itl.nist.gov/div898/handbook/datasets.htm ; 분석 절 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm .

자료는 저항률 측정 시스템의 wafer 140, probe 2362에 대해 2 run, 각 6개 날짜/일련의 결과(12행), 각 행에서 여섯 반복의 평균·표준편차 및 자유도를 다룬다. 명목 반복은 72회지만 공개된 것은 요약 행이지 72회 개별 판독 목록이 아니다. run/day/operator/temperature 등 헤더를 읽어야 한다. 측정 단위는 원래 저항률 단위(Ω·cm), µm가 아니다.

원자료의 첫 run에서 표준편차 0.1024, 0.0943, 0.0622, 0.0702, 0.0627, 0.0622를 동일 자유도 5로 합성하면:

$$
s_{\rm pool}=\sqrt{\frac{\sum_{h=1}^{6}5s_h^2}{30}}\simeq0.0774.
$$

자유도 30이다. 표준편차의 단위는 원 데이터와 같다. 이 산술값은 위 공개 ASCII 행에서 유도한 구현 테스트 예상값이며 이번에 소프트웨어를 실행해 통과시켰다는 뜻은 아니다. 개별 6회 판독을 평균과 표준편차로부터 복원하여 실제 데이터로 사용하면 안 된다.

입수: URL로 ASCII 저장. 크기 12개 요약행(헤더 별도), 정확한 다운로드 바이트 수 not found. 별도 데이터 라이선스 고지는 not found; NIST 공개 자료 재사용 안내 https://www.nist.gov/copyrights-disclaimers 및 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications 적용 여부를 확인한다. 계수 전이 금지.

### 5.2 NIST MPC61, MPC536 — 교차 조건과 쌍 비교

MPC61: https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT . 2 run, 5 probe, 5 wafer, 날짜·운영자·온도·평균 및 표준편차를 포함한 교차 측정 설계. 6일씩 완전한 설계라면 2×5×5×6=300개의 요약행이 예상되지만 실제 파일의 전체 행 수를 다운로드하여 세지 않았으므로 확인된 크기로 표시하지 않는다. 동일 probe/wafer/run 키로 정렬하고 중복·결측 검사를 먼저 수행한다. 개별 반복 판독 및 도막 단면 not found. 라이선스 정책은 NIST 상기 안내를 따른다.

MPC536: https://www.itl.nist.gov/div898/handbook/datasets/MPC536.DAT . 서로 다른 구성의 비교값과 반복 run을 제공한다. 파일 설명의 wafer 수와 웹에서 읽을 수 있었던 실제 ID 수가 일치하지 않을 가능성이 있다(헤더에는 여섯 시편을 설명하지만 확인된 표시에서는 17,39,63,103,125의 다섯 ID와 29행). 전송·원본의 실제 상태를 확인하기 전까지 전체 원시 행 수를 확정하지 않는다. 차이 열을 개별 장비의 원 판독값으로 해석하지 않는다. 정비 라벨이나 절단 참값은 not found. 관련 방법 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm .

[제안] MPC61의 run 단위 분할로 같은 probe/wafer의 반복 요약과 장기 변동을 구분하고, MPC536으로 짝 비교의 키 매칭 및 결측 처리를 단위 테스트한다. 실제 저항률 측정과 도막 두께의 기재 영향이 같다는 뜻이 아니다. 이미 열람한 run의 결과는 진정한 blind holdout이 아니다. 별도 미열람 자료 또는 신규 실험을 외부 보관자가 봉인해야 한다.

### 5.3 NIST StRD Pontius — 적합 엔진의 정량 정답

NIST Statistical Reference Datasets(StRD), Pontius 자료 및 인증 계산값: https://www.itl.nist.gov/div898/strd/lls/data/Pontius.shtml ; 원시 텍스트 https://www.itl.nist.gov/div898/strd/lls/data/LINKS/DATA/Pontius.dat ; 프로그램 개요 https://www.nist.gov/itl/sed/products-services/statistical-reference-data-sets-strd .

40개 관측, 20개의 하중 수준에 대한 반복을 포함하며 다음 2차 최소제곱 모형의 인증 계산값을 제공한다.

$$
y=B_0+B_1x+B_2x^2+\epsilon,\qquad
s=\sqrt{\frac{\sum_{i=1}^{40}(y_i-\hat y_i)^2}{37}}.
$$

x와 y는 원 자료의 하중 및 편차 관측이며 헤더에서 세부 단위 확인이 되지 않으면 원 단위를 그대로 표기한다. B0의 단위는 y, B1은 y/x, B2는 y/x², s는 y 단위이다. 자유도 40−3=37.

| 인증 계산값 | NIST 자료 수치 |
|---|---:|
| B0 | 0.673565789473684E−03 |
| B1 | 0.732059160401003E−06 |
| B2 | −0.316081871345029E−14 |
| residual standard deviation | 0.205177424076185E−03 |

출처: https://www.itl.nist.gov/div898/strd/lls/data/Pontius.shtml . 원 데이터 파일이 제공되므로 수치 회귀의 독립적인 정답 비교가 가능하다. 단, 이는 물리적으로 올바른 DFT 보정식이라는 보증이 아니다. 고차항의 작은 계수, 스케일링, 수치 정밀도, 자유도 계산을 검증한다. [제안] 인증계수와 상대 오차 10⁻⁸ 이내 등 수치 정확도 계약을 사전에 정할 수 있다. 이는 NIST가 도막에 요구하는 허용치가 아니라 소프트웨어 테스트의 예시다. 계수가 0이면 상대오차 대신 사전 정한 절대 기준을 사용한다. 라이선스는 NIST의 공개 정책을 확인하되 자료 페이지에서 별도 SPDX 라이선스 표기 not found.

## 6. 오픈소스와 재현 패키지 및 경쟁 벤치마크

### 6.1 GTC (GUM Tree Calculator)

Measurement Standards Laboratory of New Zealand의 GTC, https://github.com/MSLNZ/GTC ; https://pypi.org/project/GTC/ . PyPI에서 버전 1.5.1(2024-06-24 게시), MIT 라이선스 표기를 확인했다. 소스 및 예제·시험 코드가 제공된다. 입수: PyPI 또는 저장소의 해당 릴리스를 고정하고 설치한다. 예시 명령은 python -m pip install GTC==1.5.1. 저장소 전체 바이트·파일 수는 not found.

검증 가능: 상관관계가 있는 불확도 입력의 계산, 민감도와 자유도 처리, 보정된 H의 불확도 구성. 불가능: 실제 프로브의 B, g, σ를 알려주거나 생산 도막의 정확도를 검증하는 것. [제안] 설치 버전 및 수치 예제 입력을 고정하고 자체 JΣJᵀ 계산과 비교한다. 분포가 비선형이고 범위를 벗어나는 경우 별도 Monte Carlo 검증이 필요하다. 원시 실험 데이터 또는 DFT 전용 모델이 포함되어 있다는 증거 not found. 이번에는 설치·실행하지 않았다.

### 6.2 NIST Uncertainty Machine

https://uncertainty.nist.gov/ (열람 화면 버전 1.6.4); 소스 https://github.com/usnistgov/NIST-Uncertainty-Machine ; Possolo and Lafarge, 2013, NIST 사용자 매뉴얼 https://www.nist.gov/publications/uncertainty-machine-users-manual . 입력 확률변수 및 상관, 측정 함수의 계산 결과를 평가하는 GUM 관련 계산 도구로, 웹 계산기와 소스의 접근 경로가 있다.

검증 가능: 선형 불확도 전파와 Monte Carlo 결과 비교, 입력 분포·상관에 대한 민감도, 단일 측정량의 확장/포함구간 검증. 불가능: 입력으로 준 DFT 편향이 실제인지 판단, 부품 위치 불일치 해결, 유지보수 소요시간 실측. 입수: 공개 웹 계산기 및 저장소, 테스트 입력·버전·난수 설정을 고정한다. 전체 파일 수/크기 및 저장소별 명시적 오픈소스 라이선스는 not found; NIST 소프트웨어 정책 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications 을 확인하며 별도 조건을 검토한다. 이번에 실제 계산기를 실행해 수치 비교하지 않았다.

### 6.3 NASA AQUAMI-TGO — 단면 분석 도구의 전용 후보

소스 https://github.com/nasa/AQUAMI-TGO ; NASA Software Catalog https://software.nasa.gov/software/LEW-20492-1 . 저장소의 MIT 라이선스, notebook/requirements 및 외부 모델 가중치 입수 경로를 확인했다. 문서상 열성장 산화물(TGO) 등 코팅 관련 영상 분석 도구이며 DFT 자기식 물리 모델이 아니다. 크기: 코드 및 가중치의 정확한 바이트 수, 학습 데이터 규모·원시 라벨, 가중치의 별도 라이선스, 완성된 사용자 설명서와 공식 릴리스: not found.

[제안] 원본 SEM/광학 단면 영상과 함께 scale metadata를 고정하고, 독립 수동 경계 라벨 및 합성 평행 경계로 영상 분석을 검증한다. 예를 들어 0.5 µm/pixel의 합성 영상에서 평행 경계가 100 pixel 떨어져 있으면 수직 두께 50 µm라는 산술 참값을 설정할 수 있다. 이는 합성 검사이며 실물 오차를 뜻하지 않는다. 거리변환에 의한 국소 두께와 지정 법선 방향 절단 두께가 같지 않을 수 있어 거칠고 굴곡진 경계의 측정량을 따로 선언한다. 독립 측정 표준이나 실제 산업 도막에서의 확장 불확도는 not found. NASA 코드의 범용 적용 가능 여부는 실제 이미지로 별도 검증한다.

### 6.4 공개 공정 데이터 — Molefe et al. (2024)

Molefe et al., 2024, Journal of Fluid Mechanics 1001, A59, https://doi.org/10.1017/jfm.2024.1015 . 재현 패키지 Zenodo v2 https://zenodo.org/records/14527370 . 레코드에 표시된 전체 규모 28.9 MB, 코드 약 14.5 MB, 데이터 약 11.6 MB, 그림 약 2.8 MB, README 약 7.9 kB. 소스는 Python 거시 모델과 미세 파라미터 관련 COMSOL 경로를 포함한다. 해당 레코드의 명시적 재사용 라이선스는 열람 정보에서 확정하지 못했으므로 not found로 기록하고 다운로드 전에 확인한다.

실리콘 오일의 젖은 막 형성에 관한 연구로 경화된 산업 유기 도막의 전자식 DFT 계측이 아니다. 검증 가능: 공정 물리에서 생성하는 두께 변동을 별도 상태로 관리하는 접근 및 해당 습윤 도막 모델의 재현 후보. 불가능: 건조 수축, 자력식 편향, 단면 참값 및 정비 개입 효과의 전이. COMSOL 의존 부분은 무료 오픈소스 실행으로 보장되지 않는다. 전체 ZIP 실행과 재현 결과는 not found(미실행).

### 6.5 공개 산업 시각 검사 벤치마크 — CoatingVision

Sampath et al., Scientific Data (2026), https://doi.org/10.1038/s41597-025-06419-1 . 데이터 https://doi.org/10.6084/m9.figshare.29260121.v1 ; Figshare 항목 https://figshare.com/articles/dataset/29260121 ; 코드 https://github.com/vigsam-coder/CoatingVision . 논문은 2,200개를 넘는 슬롯다이 코팅 영상 및 결함 라벨을 제공한다고 보고한다. 균열, 박리, 핀홀 등 영상 결함 검출을 다룬다.

입수: DOI와 Figshare 및 공개 코드 저장소. Figshare 직접 접근에서 403이 발생하여 원시 이미지의 개별 파일·정확한 바이트 수를 확인하지 못했다. 논문 CC BY-NC-ND 4.0 표시와 데이터/코드의 별도 이용조건을 혼동하지 않는다. 논문이 코드 공개를 기술하지만 저장소 별도 LICENSE는 이번에 확인하지 못했다(not found); 데이터 라이선스도 확인하지 못했다. 라이선스 확인 전 배포·상용 내장은 보류한다.

검증 가능: 영상 검사 알고리즘의 라벨 분류와 실제 결함 검출 평가 후보. 불가능: 영상 결함의 존재를 µm 단위 참 두께로 치환, 같은 부품에 대한 게이지 오차 및 정비 효과 추정. 재현 패키지 실행과 학습/시험 분할별 완전성 검증은 미실행. **경진대회**: 이 자료는 연구 벤치마크이며 DFT의 독립 단면, 포일, 정비 이력을 갖춘 공개 경쟁/리더보드라는 증거 not found. 검색 결과의 일반 표면 결함 경진대회를 DFT 검증 대회라고 바꾸어 부르지 않는다.

### 6.6 도구의 채택·보류

| 도구/패키지 | 입수·라이선스 | 규모 | 채택 범위 및 제한 |
|---|---|---|---|
| GTC | https://pypi.org/project/GTC/ ; MIT | 1.5.1, 전체 크기 not found | 불확도 전파 교차검증; 물리 계수 없음 |
| NIST Uncertainty Machine | https://uncertainty.nist.gov/ ; 소스 https://github.com/usnistgov/NIST-Uncertainty-Machine ; repo 명시 라이선스 not found | 웹 1.6.4, 소스 크기 not found | 비선형·상관 불확도; 입력의 실측 타당성은 별도 |
| AQUAMI-TGO | https://github.com/nasa/AQUAMI-TGO ; MIT(코드) | 가중치/데이터 크기 not found | 단면 추출 모듈 후보; 가중치 조건 및 영상 검증 필요 |
| Molefe | https://zenodo.org/records/14527370 ; 라이선스 not found | 28.9 MB | 습윤 형성 공정; DFT 게이지와 분리 |
| CoatingVision | https://doi.org/10.6084/m9.figshare.29260121.v1 ; 데이터/코드 별도 라이선스 not found | >2200 영상(논문 보고) | 시각 결함 검사; 두께 정답 없음 |

모든 코드·자료의 현재 안전성, 최신 버전 호환성, 의존성 설치 가능 여부는 별도로 확인해야 한다. 이번 조사에서 레포를 빌드하거나 성능을 실측하지 않았다.

## 7. (e) 홀드아웃 설계 — 공개 자료가 부족한 부분을 사전에 봉인하여 검증

### 7.1 3종의 시험을 별도 성적표로 둔다

[제안] A는 공개 수치 산술/통계 재현, B는 공개 실험 조건 재현, C는 독립 실물 검증이다. A는 MPC441과 Pontius, B는 Sekatskii 및 기존 보고서의 표준 부속서, C는 실제 기재·포일·독립 단면·개입 기록을 요구한다. A/B 통과를 C 통과로 승격하지 않는다. 근거 자료: https://www.itl.nist.gov/div898/handbook/datasets/MPC441.DAT ; https://www.itl.nist.gov/div898/strd/lls/data/Pontius.shtml ; https://doi.org/10.1088/1757-899X/537/3/032068 .

**현재 상태**: C에 해당하는 완전한 공개 홀드아웃 not found. 아래는 실행 가능한 사전 등록 프로토콜이지 이미 시행한 실험이 아니다.

### 7.2 독립 보관자가 가진 검증 입력과 사건 이력

[제안] 실제 생산에서 선택된 프로브 하나(Fe 또는 NFe)와 기재군을 우선 승인한다. 평면 기준·곡면·조도 변화의 세 조건을 시험 대상으로 하되, 변수의 교락을 막을 수 있는 대응 쿠폰을 확보한다. 학습 lot A와 독립 lot B를 분리한다. lot B의 단면 결과는 보관자가 봉인한다. 최소 두 조정 수준과 그 사이의 보정에 사용하지 않은 확인 포일을 독립 serial로 구성한다. 반복 수 및 부품 수는 아래 허용치와 학습 데이터의 부품 간 분산으로 사전 결정한다.

실제 부품에는 검사 점을 물리적으로 표시하며 단면 절단 전 모든 비파괴 판독을 완료한다. 절단 후 단면의 측정 기준면과 프로브의 감응 면적 차이를 기록한다. 동일 위치의 destructive reference를 전·후 두 번 측정할 수 없으므로, 보존한 부품을 전후 비파괴 측정하고 그 뒤 독립 단면을 얻는 설계와 공정 정비 전후 독립 생산 lot의 대응 설계를 구분한다.

| 시간/단계 | 입력 이력(제안) | 관측과 독립 참조 |
|---|---|---|
| t0 [s] | gauge.verify, 상태·기재·포일 serial 기록 | 확인 포일 y, 참조 f; 보존 부품의 첫 판독 |
| t1>t0 | 무작위 할당한 조정 팔 gauge.adjust 및 무조정 대조 | 전후 같은 부품/위치에서 독립 재접촉 y; f로 기준 확인 |
| t2>t1 | 검사 계획만 변경(위치/반복/표본률) | 동일 보존 부품의 실제 H는 보존; 표시 및 검사 판정 차이 |
| t3>t2 | 실제 공정 설비 정비 및 무정비/지연정비 대조, 실제 시작/종료 기록 | 정비 후 생산 lot 별도 ID; 생산량 및 독립 단면 |
| 마지막 | 비파괴 판독 완료 후 표시 위치 절단, 독립 측정 | z, 영상, 불확도 u_z/U_z, 측정 불능 사유 |
| 결과 공개 전 | 모델 hash·기재 envelope·난수·분할·허용치 동결 | 예측 기록을 해시로 고정한 후 보관자만 결과 공개 |

t0,t1,t2,t3는 관측 순서이고 고정된 초 수가 아니다. 실제 검사 및 정비의 지속시간은 독립 로그로 기록하며 문헌에서 not found. 시간 이력이 없으면 사건 효과 검증은 보류한다. 보존 부품 H가 조정 자체로 변화하지 않는다는 가정은 별도 온도·손상·시간 영향을 통제한 경우에만 적용한다. 무작위 배정과 대조군은 연구 제안이며 표준의 의무로 주장하지 않는다. 출처 구조: https://store.astm.org/d7091-22.html ; https://doi.org/10.1088/1757-899X/537/3/032068 ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

### 7.3 사전 예측 관측량과 오차 단위

| 검증 대상 | 봉인 해제 전에 예측할 값 | 오차/분모 |
|---|---|---|
| Forward foil | 알려진 f와 기재 조건에서 y의 평균/분포 | e_y=ŷ−y [µm], 시험 포일 위치별 집계 |
| Reverse part | 학습된 모델과 원 판독 y에서 추정 H | e_z=Ĥ−z [µm], 독립 단면 대응 위치 N |
| 조정 개입 | 같은 보존 부품의 표시 차이 및 확인 포일 차이 | e_Δ=예측 Δy−실제 Δy [µm], 유효 대응쌍 M |
| 반복성 | 조건별 s_rep | 예측−실측 s [µm], 자유도 함께 보고 |
| 검사 정책 | 독립 참조 기반 합·불·불확정 비율 | false accept/reject 등 무차원, 분모 별도 |
| 정비 점유 | 자원별 사건 지속시간 및 처리량 | 초 [s], 완료 부품 수 [개], 자원별 예정 시간 분모 |

$$
\mathrm{bias}=\frac{1}{N}\sum_i e_i,\quad \mathrm{MAE}=\frac{1}{N}\sum_i |e_i|,
\quad \mathrm{RMSE}=\sqrt{\frac{1}{N}\sum_i e_i^2}.
$$

모두 e의 원 단위(두께면 µm)이다. N은 독립 참조와 매칭된 유효 관측 단위 수이며 0이면 계산 불능이다. 같은 부품 내 여러 위치는 독립 부품 N개라고 주장하지 않고 부품/lot 군집으로 신뢰구간을 계산한다. 참조와 예측의 공유 포일 등의 상관이 있는 경우:

$$
u^2(e)=u^2(\hat H)+u^2(z)-2\,{\rm Cov}(\hat H,z).
$$

[제안] 참조 불확도를 무시한 관측 오차와 참조 불확도 포함 비교를 함께 보고한다. 단면 참조가 너무 불확실하면 시험 불충분이지 모델 합격이 아니다. GUM 및 적합성 평가의 근거: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

### 7.4 허용치 선정을 결과를 보기 전에 고정

[제안] 고객 요구와 공정의 실제 규격 [LSL, USL] [µm]에서 W=USL−LSL [µm]를 산출한다. 예시 계약으로 모델의 RMSE 허용 예산 T_R=W/10, 절대 편향 허용 T_b=W/20을 선택할 수 있다. 독립 참조의 확장 불확도 목표를 T_R/3 이하로 정한다. 이 비율은 산업 표준이나 문헌에서 찾아낸 보편값이 아니다(not found); 현장 품질·의사결정 위험을 반영한 사용자 승인 필요 값이다. 규격이 아직 없다면 절대 µm 허용치를 품질 담당자가 승인하기 전 결과를 합격 처리하지 않는다.

예시로 W=40 µm를 선택하면 T_R=4 µm, T_b=2 µm, 참조 U 목표 약 1.33 µm이다(정책 예시의 산술). 기존 보고서와 다른 예산 선택을 의도적으로 예시로 제시하며 어느 쪽도 실측 검증을 거친 기준은 아니다. 기준판 예시의 U가 이 목표를 초과하면 그 기준판은 그 계약의 독립 검증에 충분하지 않을 수 있다. 인증서만 존재한다는 사실로 엄격한 시험을 통과시킬 수 없다.

- 계수와 데이터 분할, 예상 관측, 지표, 하위군, 최대 허용 누락률 및 confidence procedure를 사전 등록한다.
- 부품/lot 군집 기반 단측 95% RMSE 상한이 T_R 이하여야 하고, signed bias의 사전 정의된 95% 구간 전체가 [−T_b,T_b]에 들어야 한다는 예시 계약을 채택할 수 있다.
- 참조 U, 필수 하위군 및 위치 매칭 기준, 제품·관측 분리 상태전이 검증을 독립 조건으로 둔다. 부족한 표본이나 참조 불확도는 inconclusive이다.
- 샘플 크기는 학습 데이터와 허용오차·필요 위험 수준으로 설계한다. 단순 독립 동일 분산 평균의 계획식 n≥(z_(1−α/2)σ_train/w)²은 편향 구간 반폭 w [µm]를 위한 정규 근사일 뿐이고, RMSE 검정·군집 샘플의 크기를 보장하지 않는다. α는 오류확률, σ_train은 학습 집단의 편차 [µm]이다. 실제 적용은 부품 군집 크기, 상관, 검정력 및 하위군을 반영한 별도 설계로 확정한다.
- 공개 표의 결과나 lot B 봉인을 해제한 후 허용치를 완화해 동일 데이터를 합격시키지 않는다. 변경된 계약은 다음 독립 lot에 적용한다.

참고: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc431.htm . 위 구체 수치·검정 계약은 이 보고서의 제안이다.

### 7.5 검사 계획·정비 비용의 별도 관측

[제안] 자원 r을 점유하는 정비 또는 검사 사건 a의 실측 시간 구간 [s_a,e_a)는 겹침을 합집합으로 처리한다. 틱 k에서:

$$
\tau_{rk}=\left|[k\Delta t,(k+1)\Delta t)\cap\bigcup_{a\in A_r}[s_a,e_a)\right|,\quad
C_r=\sum_k \lambda_{rk}(\Delta t-\tau_{rk}).
$$

τ [s], Δt [s], A_r은 동일 생산 자원을 실제로 점유한 사건 집합, λ [부품/s], C_r [부품]은 연속 근사 처리 가능량이다. 실제 이산 완료량은 재시작·중단·정수 배치 규칙의 산출 결과로 별도 측정한다. 정비가 병목 자원을 직접 점유하지 않는 경우 이를 일률적인 라인 중단으로 계산하지 않는다. 정비 전후 실제 생산량과 검사 큐를 독립 로그로 검증한다.

$$
\mathrm{FAR}=\frac{\#(D={\rm pass},G={\rm fail})}{\#(G={\rm fail},\ {\rm paired})},\quad
\mathrm{FRR}=\frac{\#(D={\rm fail},G={\rm pass})}{\#(G={\rm pass},\ {\rm paired})}.
$$

D는 검사 정책 판정, G는 독립 참조의 합부 판정이며 불확정 사례는 별도 보고한다. 분모는 각각 독립 참조와 짝을 이루는 실제 부적합/적합 수이고 0이면 undefined. 관측 합격률은 검사된 부품을 분모로 하고 참 수율은 생산 전체를 분모로 하거나 명시된 확률표본 추정량을 사용한다. 동일한 품질 상태에서 검사 위치나 반복 수만 바뀌어도 D가 변할 수 있는 반면 실제 H는 직접 바뀌지 않는다(후속 재작업 사건은 별도). 서로 다른 검사 확률을 가진 표본으로 전체 생산을 추정할 때에는 사전 지정 확률 및 표본 설계가 필요하다.

위 식과 사건 분리는 구현 제안이다. 적합성 판정의 위험 구조 참고: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 . 조정 모드와 기재 영향의 실험 근거: https://doi.org/10.1088/1757-899X/537/3/032068 . 실제 생산 라인의 정비시간·독립 처리량 및 paired DFT 품질 원자료는 not found.

## 8. 재현 라이브러리 설계와 실행 우선순위

### 8.1 증거 패키지 규격

[제안] 공개 데이터가 없거나 일부만 공개된 경우에도 문헌의 그래프를 원시 데이터로 가장하지 않도록 다음 메타데이터를 모든 asset에 요구한다.

| 메타데이터 | 저장 내용 |
|---|---|
| provenance | DOI, 공식 URL, 판본, 접근일, 논문 표/그림 위치, 다운로드 경로 |
| licence | paper/data/code/weights/physical standard의 별도 라이선스 또는 not found |
| bytes | 실제 다운로드 파일 수·바이트·SHA-256, 미입수는 unknown |
| measurement | 원래 측정량, 단위, 측정 방법 및 참조 유형, 위치 ID |
| conditions | 기재/프로브/곡률/조도/환경/교정·조정 상태, 적용 범위 |
| labels | intervention_type, 대상, 전후 상태, timestamp, resource_id |
| observations | 원시 판독/평균/표준편차/구간/그래프 등 관측 종류 및 각 분모 |
| uncertainty | u, U, k, 분포, 공분산, reference_traceability |
| integrity | 누락·불일치·중복·단위 의심 여부와 quarantine 이유 |
| validation | 검증 가능한 모듈, 불가능한 모듈, 공개 열람 여부, train/holdout, 계약 hash |

예컨대 Guterres의 분산 표기를 변경하지 않고 quarantine하고, MPC441의 12행을 raw readings 72행이라고 기록하지 않으며, INSIZE nominal 및 label을 구분한다. Sekatskii의 측정 범위 모순을 숨기지 않고 정량 계수 학습에서 보류한다. 이 네 가지는 공개 자료를 재사용할 때 바로 실행할 수 있는 검증 자산 관리 정책이다. 출처: https://doi.org/10.17632/mpyytj2pzk.1 ; https://www.itl.nist.gov/div898/handbook/datasets/MPC441.DAT ; https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf ; https://doi.org/10.1088/1757-899X/537/3/032068 .

### 8.2 추천 도입 순서

| 단계 | 재현 산출물 및 채택 조건 |
|---|---|
| P0 | 공개 표·ASCII·코드 버전 및 권리 기록. 원시 자료와 표의 구분, 원본 해시 확보. 미확인 데이터는 외부 파일을 복사하여 저장소에 배포하지 않음 |
| P1 | MPC441 pooled variance, Pontius 회귀, GTC/NIST 불확도 비교, 포일 nominal/actual 분리 산술 테스트 |
| P2 | Sekatskii 조건 변경 방향성의 상태전이 테스트; 실제 사용 게이지의 대표 기재와 독립 serial 포일을 확보하고 조건별 편향 학습 |
| P3 | 독립 단면 이미지를 확보하고 좌표·스케일·참조 불확도 평가; 필요한 경우 AQUAMI-TGO 등 영상 코드의 별도 검증 |
| P4 | 외부 보관자가 봉인한 신규 lot와 개입 전후 독립 측정을 사용해 정량 홀드아웃, 검사 오류 및 자원 점유 검증 |
| P5 | 통과한 방식·기재·형상·정비 범위만 물리 검증 표시. 신규 형상과 프로브 전이는 별도 승인 |

근거: 각 단계의 공개 재현 자료 https://www.itl.nist.gov/div898/handbook/datasets/MPC441.DAT ; https://www.itl.nist.gov/div898/strd/lls/data/Pontius.shtml ; https://github.com/MSLNZ/GTC ; https://uncertainty.nist.gov/ ; https://doi.org/10.1088/1757-899X/537/3/032068 ; https://github.com/nasa/AQUAMI-TGO ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

### 8.3 근거 부족 및 최종 성숙도

보편적 기재·곡률·조도·접촉 기울기 계수의 실제 공개 범위: not found. 동일 위치 반복 게이지 raw y와 추적 가능한 foil f, 독립 단면 z가 동시에 제공되는 생산 부품 자료: not found. 센서 정비 전후 원 판독과 실제 제품 품질, 독립 자원 점유 시간 및 대조군의 공개 자료: not found. 모든 요구를 충족하는 공개 경진대회: not found.

따라서 **현재 공개 증거로 가능한 것은 보정/기재 변화의 조건부 방향성 확인, 단면 참조의 데이터 계약, 계측 통계 및 수치 도구의 부분 검증이다. 생산 부품 DFT 모델의 독립적 정확도 합격은 아직 부여할 수 없다.** 데이터 일부의 접근 오류 및 PDF 페이지 이미지 제한이 있었고 일부 원시 파일의 크기·라이선스를 확정하지 못했다. 파일을 다운로드하고 코드를 실행해 독립 검증을 수행하지 않았다. 표에 열거한 단순 계산은 논문·공개 ASCII 수치에서 유도한 값이지 새로운 실험 결과가 아니다. 특정 기재군·포일·운영자 설계 및 허용치 예시는 본 보고서가 선택한 연구 계약이며 사용자 확정 사양이 아니다.

## 9. 이 시각이 우리 사례를 바꾸는 점 → 출처 (최종)

| 권고 | 근거 URL |
|---|---|
| T106-D01. 조정 모드와 실제 기재를 교차 시험하고, 일치 기재에서 만든 조정 상태가 다른 기재에서 통하는지 따로 검사한다. 조건 외 계수 외삽 금지. | https://doi.org/10.1088/1757-899X/537/3/032068 ; https://www.iso.org/standard/69943.html |
| T106-D02. 명목 포일·실제 라벨·개별 인증 U를 구별하고 별도 serial의 검증 기준을 확보한다. 예시 인증값을 실물 참값으로 사용하지 않는다. | https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf ; https://www.polytechinstruments.com/products/calibration-foils ; https://tsapps.nist.gov/srmext/certificates/archives/1363b.pdf |
| T106-D03. 독립 단면의 위치와 측정량·불확도 종류를 고정하고 다층 합계와 실제 독립 참조를 혼동하지 않는다. | https://doi.org/10.3390/app122312397 ; https://doi.org/10.3390/app12083744 ; https://www.iso.org/standard/78374.html |
| T106-D04. 조도/지그/위치 효과와 동일 점 반복성을 분리하고 의심 단위를 격리한다. | https://doi.org/10.3390/ma14143959 ; https://doi.org/10.17632/mpyytj2pzk.1 ; https://www.itl.nist.gov/div898/handbook/datasets/MPC441.DAT |
| T106-D05. 공개 통계 정답으로 자유도·회귀·짝 비교를 먼저 검증하되 저항률/하중 계수를 DFT에 복사하지 않는다. | https://www.itl.nist.gov/div898/handbook/datasets/MPC441.DAT ; https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/datasets/MPC536.DAT ; https://www.itl.nist.gov/div898/strd/lls/data/Pontius.shtml |
| T106-D06. 상관 불확도 전파 및 단면 영상 분석을 각각 독립적인 도구 테스트로 둔다. | https://github.com/MSLNZ/GTC ; https://uncertainty.nist.gov/ ; https://github.com/nasa/AQUAMI-TGO ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| T106-D07. 습윤 막 형성·시각 결함 데이터는 별도 공정/검사 모듈에만 활용한다. DFT 독립 참값으로 전이하지 않는다. | https://zenodo.org/records/14527370 ; https://doi.org/10.1038/s41597-025-06419-1 |
| T106-D08. 실물 holdout을 보관자 봉인, 독립 단면 및 사전 허용치로 판정하고 공개 자료 재현과 물리 정확도 성적표를 분리한다. | https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc431.htm ; https://doi.org/10.1088/1757-899X/537/3/032068 |
| T106-D09. 검사·게이지 조정·공정 정비를 별도 사건으로 기록하고 생산 자원 점유와 실제 품질의 변화를 각각 측정한다. 실제 소요시간은 공개 근거 not found이므로 실측한다. | https://store.astm.org/d7091-22.html ; https://doi.org/10.1088/1757-899X/537/3/032068 ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
