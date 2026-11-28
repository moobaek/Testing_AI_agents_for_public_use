---
id: X051-webgpt-data
question_id: X051
domain: quality-metrology-maintenance
source: webgpt-data
title: 자기상관이 있는 공정의 관리도
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #28 — 센서가 연속적으로 비슷한 값을 내는 공정에서 허위 경보가 늘어나는 원인을 분리하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X051 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X051 심화 연구보고서 — 자기상관 공정 감시의 공개 검증 자산과 독립 재현 시험

조사일: 2026-11-28. 관점: 공개 데이터, 벤치마크 인스턴스, 공개 구현, 재현 패키지 및 경쟁대회. 딥리서치 미사용. 이 문서는 관리도 이론 전체를 다시 정리하는 대신 **무엇을 입수하고 어떤 시험에 써야 하며, 어떤 검증 주장을 할 수 없는가**를 판단한다.

## 0. 선행 보고서와 범위

선행 문서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md (읽은 blob SHA: 109287185f44189e7142ddbd8587b35eff31173f)를 GitHub에서 읽었다. 그 문서의 AR(1), I–MR, EWMAST, ARL/검열, OLS 추정오차 몬테카를로 및 Tennessee Eastman(Rieth/Reinartz) 자료 조사는 반복하지 않는다. 필요한 이론은 아래 자산의 입출력 및 시험 명세 수준으로만 사용한다. NIST와 ISO는 지정 출처이므로 재확인하였다.

**핵심 결론:** 단일 데이터셋에서 정상 오경보, 이상 검출, 계측 오류와 제품 변화의 분리, 정비 개입의 물리 효과, 생산능력 손실까지 모두 입증할 수 있는 공개 자산은 **not found**. 대신 독립적인 수치 적분 기준, NIST 실제 웨이퍼 반복계측, 센서와 공정 개입이 구별된 엔진 실험, 산업용 유압/밸브 시험, 반도체 CMP의 별도 품질 결과를 층별로 연결한다. 이 연결은 동일 제품이나 동일 설비의 데이터를 합쳐 하나의 관측으로 만드는 것이 아니라 서로 다른 검증 계약을 통과시키는 방식이다.

- **확립(조건부 수학):** 정상 Gaussian AR(1)의 참 주변분산을 쓰는 원신호 Shewhart는 각 시점의 초과확률이 같아도 최초 경보의 분포가 달라진다. 독립 기준의 EWMA, CUSUM 및 이동범위 추정도 상관과 모수 오차에 민감하다. 출처: https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50809 ; https://doi.org/10.1198/004017003000000014
- **일반 실무/표준:** 정상 기준으로 모델을 적합하고 감시 중에는 당시 알 수 있었던 값만 입력한다. 자기상관을 고려한 관리도는 ISO 7870-9:2020의 범위다. 별도의 반복 측정 및 기준 표준물을 이용한 측정 과정 평가가 NIST 사례에 있다. 출처: https://www.iso.org/standard/69641.html ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc621.htm ; https://itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm
- **조건부/논쟁적 선택:** 잔차 관리도를 쓰면 항상 더 빠르다는 주장은 받아들일 수 없다. 높은 자기상관과 작은 지속 평균 변화에서 잔차에 남는 신호가 약해지고, 모델 추정오차는 정상 ARL을 무너뜨릴 수 있다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50809 ; https://doi.org/10.1198/004017003000000014 . 어느 자산도 TAKT의 자동 정비 경제성을 보증하지 않는다.
- **본 보고서의 결정:** 공개 자료는 단위 시험, 통계 엔진 교차 검증, 독립 제품/계측/고장 개입 검증으로 분리한다. 감지 지연의 순위보다 정상 보정 통과를 앞에 놓는다. 아래 수치 적분만 이번에 직접 계산하였다. 외부 데이터 전량 다운로드, R 패키지 실행, 산업 경쟁대회 재참가 및 실공장 재현은 수행하지 않았다. 'not found'는 이번 조사에서 확인되지 않았음을 의미하며 존재하지 않는다는 단정이 아니다.

## 1. 재사용 자산 목록과 입수 우선순위

P0: 즉시 만들 수 있는 독립 단위시험. P1: 작은 공개 자료부터 별도 검증. P2: 추가 산업 벤치마크 및 현장 전이. 아래 등급은 연구자의 제안이며 출처의 공인 등급이 아니다. 공개 열람 가능성과 재배포/상용 사용 허가는 분리한다.

| ID / 우선 | 자산 및 원문 | 입수 방식·규모·라이선스 | 검증 가능한 항목 / 주요 한계 |
|---|---|---|---|
| B01 P0 | Sven Knoth, R spc, https://cran.r-project.org/web/packages/spc/index.html ; https://cran.r-project.org/web/packages/spc/refman/spc.html | CRAN source/binary, 조사한 버전 0.7.2 (2025-09-24), GPL >= 2; 바이트 크기 not found | ARL 수치 적분, Shewhart AR1, IID EWMA/CUSUM 및 일부 추정 한계. 범용 자기상관 CUSUM/칼만/정비 시뮬레이터 아님. |
| B02 P0 | P. Winkel, N. F. Zhang (2004), Scandinavian Journal of Clinical and Laboratory Investigation 64, 195–204, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50809 | NIST 호스팅 논문 원문, Table I; 34개 임상 QC 계열 사례. 원시 계열, 난수 시드, 실행 패키지, 데이터 라이선스 not found | 상관 강도·이동 크기별 공개 ARL 기준점; 각 차트의 ARL0가 다르므로 공정한 최종 순위가 아님. |
| B03 P0 | D. W. Apley, H. C. Lee (2003), Technometrics 45(3), https://doi.org/10.1198/004017003000000014 ; https://users.iems.northwestern.edu/~apley/papers/2003%20Design%20of%20EWMA%20Control%20Charts%20for%20Autocorrelated%20Processes%20with%20Model%20Uncertainty.pdf | 저자 공개 논문; 모형 추정오차 예제. 원 코드, seed, 파일 용량, 별도 이용허락 not found | 추정모형으로 보정한 명목 ARL과 실제 ARL의 불일치 재현; 저자 불확실성 모형이 우리 현장에도 성립한다는 보증 없음. |
| B04 P0 | Golosnoy, Hildebrandt, Köhler, Schmid, Seifert (2023), AStA Advances in Statistical Analysis 107, 693–712 (온라인 2022), https://link.springer.com/article/10.1007/s10182-022-00462-8 | 공개 논문 및 수식·표; 표의 모의 실험 10^6회. 실행 코드/seed/데이터 파일·그 라이선스 not found | 계측 오차가 유발하는 MA(1) 구조를 감시하는 별도 시험. 금융 자료 사례를 반도체 게이지 검증으로 일반화 금지. |
| B05 P1 | NIST/SEMATECH 측정 프로세스 사례, https://www.itl.nist.gov/div898/handbook/datasets.htm | ASCII DAT 및 일괄 다운로드 안내. MPC62/MPC61/MPC5312 등. 미국 정부 자료 일반 이용안내 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications ; 파일별 라이선스 not found | 동일 웨이퍼 반복·프로브 간 차이·환경·시간으로 계측 분산 검증. 독립 제품 참값과 라벨 정비 개입 동시 존재 not found. |
| B06 P1 | Helwig, Pignanelli, Schütze, Condition monitoring of hydraulic systems (UCI, 2018 공개), https://doi.org/10.24432/C5CW21 ; https://archive.ics.uci.edu/dataset/447/condition%20monitoring%20of%20hydraulic%20systems | ZIP 73.1 MB, 2,205개 60초 부하 사이클, CC BY 4.0 | 여러 고장 강도와 샘플링 속도, 부하 상태; 주기 내 정확한 고장 발생시각·제품 품질·수리 비용 없음. |
| B07 P1 | LiU-ICE, Jung/Frisk/Krysander 연구진의 DX 진단 벤치마크, https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index ; https://arxiv.org/abs/2408.13269 | 2025 DX 벤치마크, 2024 사전공개 논문, 26개 훈련 데이터셋, CSV 및 모델/평가 코드 링크, 20 Hz. 총 바이트·데이터/모델 라이선스 not found | 실제 누설과 ECU 입력 배율 오류를 구분하는 인과적 온라인 진단 시험. 웨이퍼 품질·정비 후 용량 자료 아님. |
| B08 P1 | Frisk, Krysander, Jung (2017), IFAC-PapersOnLine 50, 3287–3293, Fault Diagnosis Toolbox, https://doi.org/10.1016/j.ifacol.2017.08.504 ; https://github.com/faultdiagnosistoolbox/pyfaultdiagnosistoolbox | MIT, PyPI 소스 배포 0.12.5 약 3.5 MB, https://pypi.org/project/faultdiagnosistoolbox/ ; https://faultdiagnosistoolbox.github.io/download/ | 구조적 고장 검출/격리 가능성 및 잔차식 생성. 통계 정상 한계나 실제 고장 개입의 효과를 대신 검증하지 않음. |
| B09 P2 | Bartyś, Patton, Syfert, de las Heras, Quevedo (2006), Control Engineering Practice 14(6), 577–596, DAMADICS, https://doi.org/10.1016/j.conengprac.2005.06.015 ; https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics | 공식 일별 ZIP 4개 총 83.34 MB (표시 크기 합계); 2001-10-27~11-23; DABLib 모델 별도. 데이터/코드 라이선스 not found | 실제 산업 밸브 정상/자연/인위 고장 실험, 모델 기반 비교. MATLAB/Simulink 의존 및 노후 형식, 개입 분 단위 정확도·생산량 검증 필요. |
| B10 P1 | PHM Society 2016 CMP Data Challenge, https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf | 공식 training/test/validation 결과 안내; 25개 필드, 원 출제 문서와 후속 분석 참고. 총 187 MB(후속 논문 보고값), 데이터 라이선스 not found | 센서 시계열과 별도 웨이퍼 재료 제거율(MRR) 결과 연결. 비공개 스케일, 게이지 교정 참값/무작위 정비 개입 없음. |
| B11 P2 | SKAB (Skoltech Anomaly Benchmark) 팀, https://github.com/waico/SKAB ; https://github.com/waico/SKAB/blob/master/data/README.md ; https://doi.org/10.34740/KAGGLE/DSV/1693952 | 공개 저장소, 35개 파일(정상 1개, 이상 실험 34개), 저장소 GPL-3.0; 데이터만의 재배포 라이선스·총 바이트 not found | 물 순환 시험대의 다변량 이상 및 변화점, 사건 라벨. 정상 독립 장기 반복이 부족, 정비 및 실제 제품 검사 자료 아님. |

공개 자료를 내려받을 때 원본 URL, 취득일, 파일명, SHA-256, 라이선스 원문, 파서 버전, 다운로드 성공 여부, 데이터 스키마 및 변환 로그를 manifest에 보존한다(제안). 미확인 라이선스 자산을 게임 배포물에 묶지 말고 검증용 외부 참조와 구분한다.

## 2. 직접 사용 가능한 표준·논문 비교 인스턴스

### 2.1 지정 NIST/ISO의 재현 가능 범위

Nien F. Zhang (1999), Comparisons of Control Charts for Autocorrelated Data, NIST 등록 페이지: https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data . 잔차 EWMA/CUSUM, 원관측 X 관리도, EWMAST의 ARL을 비교한다. NIST의 공개 초록으로 주제와 저자/연도를 확인했다. 해당 발표의 원시 실험 배열, 시드, 프로그램, 상세 수치표·권호·DOI, 코드 라이선스 **not found**. NIST에 공개된 비교 연구라는 사실과 재현 패키지가 공개되었다는 사실을 혼동하지 않는다.

ISO 7870-9:2020, Control charts — Part 9: Control charts for stationary processes, ISO 공식 카탈로그(21페이지, 유료 PDF/ePub): https://www.iso.org/standard/69641.html . 사용자가 준 iTeh 링크 https://www.iteh.us/catalog/standards/iso/464070b6-00be-4159-8463-705bc35a9d50/iso-7870-9-2020 는 이번 직접 열람에서 접근 실패. 전문의 수치 벤치마크 및 원본 CSV, 독립 실행 코드는 **not found**. 선행 보고서의 냉각액 점도 사례를 새 공개 파일을 확보한 것처럼 다시 보고하지 않는다. 표준은 정상 자기상관 관리도 적용의 근거로 이용하고, 정량 구현 검증에는 아래 B02/B03 및 B01을 사용한다.

### 2.2 새로 확보한 NIST 호스팅 원문 표: Winkel & Zhang (2004)

원문: P. Winkel, N. F. Zhang, Serial correlation of QC data — on the use of proper control charts, Scandinavian Journal of Clinical and Laboratory Investigation 64 (2004), 195–204. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50809 . 공개 PDF에서 Table I의 수치 추출 텍스트를 확인하였다(페이지 이미지 접근 실패, 그로 인해 의심스러운 셀은 채택하지 않았다).

다음은 원문의 비교표에서 골라 옮긴 정량 기준점이다. AR(1) 자기상관 계수 φ, 평균 이동 크기 δ(주변 표준편차 σ_X의 배수), λ=0.2 EWMA 비교. 단위는 첫 경보까지 관측 횟수의 평균(ARL). δ=0은 ARL0, δ>0은 이동 후 ARL이다. 각 방법의 원문 설계 그대로이며 ARL0가 같은 실험이 아니다.

| φ | δ | 원관측 X | 잔차 X | 독립 가정 EWMA | 상관 보정 EWMAST |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 370.4 | 370.4 | 547.7 | 547.7 |
| 0 | 0.5 | 155.2 | 155.2 | 44.6 | 44.6 |
| 0.25 | 0 | 381.6 | 370.4 | 139.6 | 664.6 |
| 0.25 | 0.5 | 166.5 | 206.0 | 32.8 | 74.2 |
| 0.5 | 0 | 400.7 | 370.4 | 56.0 | 829.5 |
| 0.5 | 1 | 56.4 | 123.8 | 10.8 | 31.9 |
| 0.75 | 0 | 496.0 | 370.4 | 30.4 | 1135.2 |
| 0.75 | 0.5 | 236.0 | 311.2 | 21.6 | 333.8 |
| 0.75 | 1 | 74.3 | 197.7 | 11.6 | 82.0 |
| 0.95 | 0 | 1382.2 | 370.4 | 30.8 | 2653.1 |
| 0.95 | 1 | 286.1 | 138.8 | 16.8 | 446.3 |

출처: 위 논문 Table I, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50809 .

**해석:** φ=0.75에서 독립 가정 EWMA의 정상 ARL0가 30.4인 상태로 δ=0.5의 ARL 21.6을 얻었다는 것은 빠른 검출만으로 관리도를 채택하면 안 된다는 실제 수치 근거다. 원문 EWMAST의 1135.2 또한 목표 정상 ARL을 정확히 맞췄다는 뜻이 아니다. 동일 정상 위험으로 재보정한 비교는 별도 수행한다. 높은 상관에서 잔차 방식의 성능은 이동 크기·초기 혁신에 따라 달라져 단조로운 우월성 주장이 성립하지 않는다. 원문 실제 QC 34개 시계열 중 13개가 독립 또는 백색잡음 적합으로 분류되고, 55점 넘는 11개 계열에서 앞 50개를 기준으로 차트를 조사하였다. 이 검토는 완전히 독립된 holdout이 아니며 임상 실험 결과를 공장 센서의 운영값으로 옮기지 않는다. 원시 CSV, 정확한 정상/고장 라벨, 실험 실행 파일 **not found**. 출처: 같은 원문.

### 2.3 추정오차에 대한 강제 실패 인스턴스

D. W. Apley & H. C. Lee (2003), Design of EWMA Control Charts for Autocorrelated Processes with Model Uncertainty, Technometrics 45(3). https://doi.org/10.1198/004017003000000014 ; 저자 원문 https://users.iems.northwestern.edu/~apley/papers/2003%20Design%20of%20EWMA%20Control%20Charts%20for%20Autocorrelated%20Processes%20with%20Model%20Uncertainty.pdf . 공개 본문의 예제 수치(이미지 확인 실패, 텍스트에서 확인):

| 항목 | 예제 값 |
|---|---:|
| 실제 AR(1) φ | 0.90 |
| 추정 φ-hat | 0.85 |
| 혁신 분산(실제·가정) | 1 |
| EWMA λ | 0.1 |
| 목표 정상 ARL | 500 관측 |
| 한계 계산에 사용한 분산 | 약 0.053 |
| 실제 EWMA 분산 | 약 0.084 |
| 설계 L | 2.814 |
| 원문 한계 | 약 ±0.647 (혁신 단위) |
| 모의실험 정상 ARL | 165 관측 |

출처: Apley & Lee (2003) 위 원문. 이는 φ 추정오차 0.05가 모든 공장에서 같은 효과를 낸다는 결과가 아니다. 추정모형에 기반한 한계를 봉인한 뒤 **다른 정상 스트림에서 정상 ARL 목표에 실패하는 것을 실제로 검출할 수 있는가**라는 회귀시험의 사례다. 원문 실행 코드와 난수 시드 **not found**. 제안하는 회귀 시험은 위 AR(1) 생성기와 φ-hat=0.85를 고정하고 동일 λ, 고정 한계를 적용하여 정상 초과/최초 경보 분포를 새로 계산한다. 표의 165를 정확한 기대값으로 hard-code하지 않고 초기화와 시뮬레이션 조건을 병기한다.

관련 독립 연구: H. Kramer & W. Schmid (2000), The influence of parameter estimation on the control of stationary time series, Statistical Papers 41(2), 173–196, https://doi.org/10.1007/BF02926102 . 원문 전체 수치표 **not found**이나 R spc 공식 매뉴얼의 AR(1) Shewhart 함수 예제는 이 논문 Table 1의 일부 재현을 명시한다: https://cran.r-project.org/web/packages/spc/refman/spc.html . 즉 논문 인용에서 끝나지 않고 실행 가능한 별도 기준 구현을 얻는다.

### 2.4 측정 오차를 자기상관 구조로 찾는 별도 인스턴스

Golosnoy, Hildebrandt, Köhler, Schmid, Seifert, Monitoring changes in the measurement error of a time series (온라인 2022, AStA Advances in Statistical Analysis 107, 693–712, 2023), https://link.springer.com/article/10.1007/s10182-022-00462-8 . 제품 또는 실제 상태 q와 계측 잡음 u가 독립이고 정상 Gaussian이라는 제한된 가정에서,

$$
q_t=\phi q_{t-1}+\epsilon_t,\quad y_t=q_t+u_t,\quad
x_t=y_t-\phi y_{t-1}=\epsilon_t+u_t-\phi u_{t-1}.
$$

여기서 y,q,u,ε,x는 센서와 같은 물리 단위, φ 무차원, 혁신 ε와 측정 잡음 u의 분산은 각각 σ²_ε, σ²_u(물리 단위 제곱). x를 MA(1) 형태 $x_t=a_t+\theta a_{t-1}$로 놓으면,

$$
\gamma_x(0)=\sigma_a^2(1+\theta^2),\qquad
\gamma_x(1)=\theta\sigma_a^2=-\phi\sigma_u^2.
$$

σ²_a는 MA 혁신분산, θ 무차원. 알려진 σ²_a로 표준화한 $v_t=x_tx_{t-1}/\sigma_a^2$는 무차원이고, $E[v_t]=\theta$, $Var(v_t)=1+3\theta^2+\theta^4$, $Cov(v_t,v_{t-1})=\theta^2$이다(정상 정규 MA(1) 조건). 출처: 위 원문 및 그 정규 모형에서의 곱의 모멘트 계산. 이 식은 y의 변화가 반드시 계측 오류라는 뜻이 아니다. φ 자체, 제품 혁신분산, 실제 계측의 상관구조가 변하면 식별 가정이 깨진다.

원문의 모의 시험 중 σ_a=1, 목표 ARL0=100, 반복 수 10^6, zero-state 조건의 θ 변화 두 가지를 선별하였다. 아래는 검출까지 평균 관측 횟수이다. k=0.25 CUSUM, EWMA 평활계수 λ를 병기한다.

| 감시기 | θ: -0.5→0 | θ: 0→-0.5 |
|---|---:|---:|
| CUSUM | 12.83 | 14.60 |
| Shewhart | 36.96 | 22.39 |
| EWMA λ=0.1 | 13.69 | 13.38 |
| EWMA λ=0.01 | 7.06 | 6.77 |

출처: https://link.springer.com/article/10.1007/s10182-022-00462-8 . 동일 정상 목표를 놓고 MA 자기상관 구조를 감시하는 별도의 재현 문제로 가치가 있다. 여기서 θ의 변화는 위 가정에서 계측 잡음 변화와 연결되지만 실제 공장 제품 참값을 관측한 실험은 아니다. 금융 응용도 포함한 연구이며 웨이퍼 데이터 검증은 B05/B10으로 별도 해야 한다. 별도 실행 패키지/시드/원자료 이용허락 **not found**.

## 3. 공개 도구와 독립 수치 오라클

### 3.1 R spc: 몬테카를로와 별도의 계산 경로

Sven Knoth의 spc R 패키지: https://cran.r-project.org/web/packages/spc/index.html ; 매뉴얼 https://cran.r-project.org/web/packages/spc/refman/spc.html . GPL >=2, CRAN에서 설치/소스 확보 가능. 매뉴얼에는 원관측 AR(1) Shewhart의 평균 run length 계산과 독립 정규 EWMA/CUSUM의 평균·한계 계산 및 추정 Phase I 분산 효과를 포함한 여러 수치법이 있다. 매뉴얼이 제시하는 문헌은 W. Schmid (1995), Statistical Papers 36(1), 111–130 및 Kramer & Schmid (2000), 위 DOI 등이다. 수치 적분의 세부 구현은 해당 버전 소스와 함수 도움말을 함께 보존하여 고정한다.

| 함수(공식 매뉴얼) | 입력과 결과 | 검증 범위 |
|---|---|---|
| xshewhart.ar1.arl(alpha,cS,delta=0,N1=50,N2=30) | AR1 상관, 한계, 평균 이동 및 적분 차수 → ARL(관측수) | 알려진 AR1의 원신호 차트, 시작 조건/σ 정규화 일치 필요 |
| xewma.arl(l,cE,mu,...) / xewma.crit | λ, 한계, 평균 이동 또는 목표 ARL → ARL/한계 | 독립 정규 혁신을 넣는 EWMA 단위시험; 임의 AR 잔차의 의존을 자동 보정하는 함수 아님 |
| xcusum.arl / xcusum.crit | 참조값, 결정한계 등 → ARL/한계 | IID 혁신 CUSUM 기준; 양측/초기값·척도 확인 |
| xewma.arl.prerun / xewma.crit.prerun | 기준 추정 조건 포함 → ARL/한계 | IID 사전 표본 모수 추정. AR 계수의 임의 추정오차 모형 전체를 대체하지 않음 |

출처: https://cran.r-project.org/web/packages/spc/refman/spc.html . 매뉴얼의 Kramer–Schmid Table 1 예제 설정을 이용할 수 있다. 다음은 공식 매뉴얼의 함수로 작성한 재현 호출 예(이번 실행 환경에는 R이 없어 실제 실행하지 않음).

~~~r
install.packages("spc", repos="https://cloud.r-project.org")
library(spc)
packageVersion("spc")
for (a in c(.4, .2, -.2)) {
  print(vapply(seq(0, 4, .5),
    function(d) xshewhart.ar1.arl(alpha=a,cS=3.09023,delta=d),
    numeric(1)))
}
# 독립 정규 혁신 EWMA: 함수 기본값/척도를 도움말로 확인
?xewma.arl
?xcusum.arl
?xewma.arl.prerun
sessionInfo()
~~~

이 패키지는 생산 시뮬레이터 코드와 독립적으로 결과를 검증하기 위한 외부 시험 도구로 추천한다. GPL 의무의 적용 범위는 배포 형태에 따라 검토하며 본 조사에서 법률 판단하지 않는다. 소스 크기 및 실제 실행 로그 **not found**.

### 3.2 직접 실행한 독립 Gauss–Legendre 적분 검증

선행 보고서의 몬테카를로와 다른 경로로, 정상 Gaussian AR(1)의 원관측 Shewhart 첫 경보 ARL을 적분방정식으로 계산했다. 이는 출판 논문의 표를 재인용한 것이 아니라 본 보고서에서 실제로 계산한 재현 가능한 수치 인스턴스이다. 방법적 근거: https://cran.r-project.org/web/packages/spc/refman/spc.html ; https://doi.org/10.1007/BF02926102 . 계산에 NumPy 2.3.5, SciPy 1.17.0 사용.

**정의와 초기화:** 주변 표준편차 σ_X를 1로 고정하여 모두 무차원으로 표준화한다. 기준 평균 0, |φ|<1, 독립 ε_t~N(0,1). t=1에서 정상 과정에 일정 수준 이동 d를 더한다. 첫 관측 X_1~N(d,1). 이후

$$
X_t=d+\phi(X_{t-1}-d)+\sqrt{1-\phi^2}\epsilon_t,\quad t\ge2,
\quad T=\inf\{t\ge1: |X_t|>c\}.
$$

c는 양측 관리한계의 절댓값(주변 σ_X 단위), d도 주변 σ_X 단위. T의 단위는 관측 개수. g(x)는 아직 경보하지 않은 현재 값 x에서 다음 관측부터의 기대 잔여 횟수이다. 정상/이동 후의 조건부 밀도 f를 놓고,

$$
g(x)=1+\int_{-c}^{c}g(y)f(y\mid x)\,dy,\qquad
ARL(\phi,d,c)=1+\int_{-c}^{c}g(x)\varphi_N(x-d)\,dx,
$$

$$
f(y\mid x)=\frac{1}{\sqrt{1-\phi^2}}
\varphi_N\left(\frac{y-\phi x-(1-\phi)d}{\sqrt{1-\phi^2}}\right).
$$

φ_N는 표준정규 밀도(AR 계수 φ와 구분). 적분 밖의 영역은 다음 관측에서 종료되므로 잔여시간 0. 첫 관측을 반드시 한 번 계산하기 때문에 외부 1이 필요하다. 이는 첫 관측의 주변분포를 적분하는 초기화이고, X_0를 0으로 고정한 시험과는 다르다. Gauss–Legendre 80개 적분점으로 선형 방정식을 풀고, 명목 c=3의 결과를 160개 적분점으로도 확인하였다.

정확한 AR(1) 잔차를 표준화하는 별도 대조군은 기준 X_0가 이동 전 정상 관측이고 t=1에 수준 d가 갑자기 더해진 경우 첫 혁신의 평균 $m_1=d/\sqrt{1-\phi^2}$, 이후 $m_2=d(1-\phi)/\sqrt{1-\phi^2}$를 갖는다. 혁신 표준편차는 1. 독립 혁신에서

$$
p(m)=\Phi(-3-m)+\Phi(m-3),\qquad
ARL_{res}=1+\frac{1-p(m_1)}{p(m_2)}.
$$

Φ는 표준정규 누적확률이다. t=1에 이미 경보하면 남은 지연 0, 그렇지 않으면 기하분포의 평균을 더한다. 잔차의 정상 c=3은 $A_*=1/[2\Phi(-3)]\simeq370.398$이다. 원신호는 각각 c를 수치적으로 조정하여 같은 A_*로 맞췄다.

**실제 계산 결과(이번 보고서, 외부 발표치가 아님).** 명목 ARL0는 원신호 ±3 주변σ의 최초 경보 평균. c*는 정상 ARL0를 370.398로 맞춘 새 한계. 이후 세 열은 원신호 c*의 이동 ARL, 마지막 세 열은 정확한 AR 잔차 ±3 혁신σ의 이동 ARL이다.

| φ | 명목 원 ARL0 | c* | 원 d=.5 | 원 d=1 | 원 d=2 | 잔차 d=.5 | 잔차 d=1 | 잔차 d=2 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| -0.5 | 396.281 | 2.97884 | 151.17 | 42.74 | 5.73 | 61.21 | 10.45 | 2.11 |
| 0 | 370.398 | 3.00000 | 155.22 | 43.89 | 6.30 | 155.22 | 43.89 | 6.30 |
| 0.25 | 374.202 | 2.99687 | 158.35 | 46.30 | 7.11 | 206.04 | 75.42 | 12.24 |
| 0.5 | 396.281 | 2.97884 | 166.46 | 51.88 | 8.62 | 258.42 | 123.82 | 24.22 |
| 0.75 | 499.362 | 2.90116 | 185.95 | 65.23 | 12.00 | 311.23 | 197.74 | 40.24 |
| 0.9 | 831.783 | 2.71123 | 216.90 | 88.59 | 17.86 | 337.60 | 223.31 | 10.68 |

80/160 적분점 명목 ARL은 위 세 자리 표시에서 일치했다. d와 φ는 임의로 정한 시험 격자이며 공장 측정값이 아니다. 원문 B02의 일부 정상 ARL과 동일하지 않다(원문의 완전한 계산 초기화/난수 등 not found). 그 수치의 정확한 재현이라고 주장하지 않는다.

**검증에서 얻는 새 차이:** 같은 주변 꼬리확률 0.27%라도 |φ|=0.9의 양의 상관에서 첫 경보 평균은 831.783이다. 원신호의 명목 3σ가 정상 위험을 과대 또는 과소 평가하는 방향은 위험 지표·σ 추정법에 따라 다르다. 이 표는 참 주변σ를 쓰므로 이동범위로 σ를 과소추정하는 양의 상관의 I–MR 오경보 문제와 반대 방향의 예를 보여준다. 보정 뒤에도 φ=.75, d=.5의 잔차 지연이 원신호보다 길고, φ=.9, d=2의 첫 혁신이 강한 경우에는 잔차가 오히려 유리하다. 정확한 AR 모델의 통계적 백색화 자체로 검출 정책의 우위를 확정할 수 없다. 동일 ARL0는 동일 유한기간 최초 경보 위험까지 보증하지 않으므로 §6에서 별도 확인한다.

**재현 코드(Python, 실행한 수치법의 완전한 짧은 구현).**

~~~python
# numpy==2.3.5 scipy==1.17.0
# 예: OPENBLAS_NUM_THREADS=1 python x051_oracle.py
import numpy as np
from scipy.special import ndtr, roots_legendre
from scipy.stats import norm
from scipy.optimize import brentq

def arl(phi, d, c, n=80):
    x, w = roots_legendre(n)
    x, w = c*x, c*w
    s = np.sqrt(1-phi**2)
    K = norm.pdf((x[None,:]-phi*x[:,None]-(1-phi)*d)/s)/s
    K = K*w[None,:]
    g = np.linalg.solve(np.eye(n)-K, np.ones(n))
    return 1+np.sum(w*norm.pdf(x-d)*g)

def p(m):
    return ndtr(-3-m)+ndtr(m-3)

def residual_arl(phi,d):
    s=np.sqrt(1-phi**2)
    return 1+(1-p(d/s))/p(d*(1-phi)/s)

target=1/p(0)
for phi in [-.5,0,.25,.5,.75,.9]:
    c=brentq(lambda z:arl(phi,0,z)-target,1,4)
    a80=arl(phi,0,3,80)
    a160=arl(phi,0,3,160)
    raw=[arl(phi,d,c) for d in [.5,1,2]]
    res=[residual_arl(phi,d) for d in [.5,1,2]]
    print(phi, a80, a160, c, raw, res)
~~~

수치법의 제한: φ가 단위근에 매우 가까워 전이 밀도가 좁아지면 적분점 수와 조건수를 별도로 검사해야 한다. 이 구현은 유한 정밀도, 정상 Gaussian AR(1), 참 모수, 단일 양측 관리도, 일정 샘플 간격 및 위에서 정의한 초기화를 전제로 한다. 추정오차, 비정규, ARMA, 상태공간, 실제 리셋, 다중 센서에는 자동으로 적용되지 않는다. 더 복잡한 경우에는 B01 및 독립 시뮬레이션 검증을 병행한다.

## 4. 실제 계측 데이터: 제품 변동과 계측 변동을 분리하는 기준

### 4.1 NIST 웨이퍼 저항률 check standard — MPC62

NIST/SEMATECH e-Handbook, Measurement Process Characterization, Chapter 2, C. M. Croarkin (2003) 등: https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process . 사례 설명 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc621.htm ; 데이터 해설 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm ; 원자료 https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT .

- 내용: 명목 100 ohm·cm, 130개 웨이퍼 중 선택한 wafer #137의 반복 계측. 25일 동안 측정한 자료이며 측정 기회별 6회 반복의 평균과 표준편차(자유도 5)를 보존한다. 원자료는 월·일·시·분, 작업자, 습도, 프로브, 온도, 평균·표준편차·자유도 등 13열 형식이다. 출처: 위 설명 및 DAT.
- 입수: ASCII DAT, 공식 데이터 인덱스 https://www.itl.nist.gov/div898/handbook/datasets.htm . 레코드 전체의 SHA-256, 정확한 행 수/바이트는 이번에 재다운로드하여 확인하지 못해 **not found**. 데이터 단독 라이선스 표시는 **not found**; NIST의 일반 자료 이용안내 https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications 를 확인하고 제3자 저작권 예외를 검사한다.
- 데이터 결함/주의: 파일 열람에서 날짜가 단순 증가하지 않는 부분(3월 30일 뒤에 3월 25일 등장)을 확인하였다. 레코드 행 순번을 무조건 시간으로 보지 않는다. 다만 offline 정렬만으로 측정 결과가 경보에 실제 언제 도착했는지 알 수 없다. 당시 available_time은 **not found**. 불규칙 측정 시각이므로 연속 행의 lag를 고정 물리시간으로 해석하지 않는다.
- 검증 가능: 동일 표준물의 프로브별 안정성, 측정 반복오차, 장기간 변동 및 환경/프로브 조건 분리. 프로브를 교환했을 때 새로운 모델이 필요한지 관측적 시험.
- 불가능: 웨이퍼의 절대 참 저항률 오차 없이 독립 확인, 프로브 인위 고장 정확 발생시각 및 수리 후 실제 생산량. 기준 표준물도 불확도를 갖는다. 실제 고장 라벨 없이 관측 초과를 정답 오경보로 모두 선언하지 않는다.

### 4.2 NIST 다중 프로브 × 다중 웨이퍼 및 측정 배선 구성

설계 원문 https://itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm ; 자료 설명 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; 원자료 https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT . 5 probe × 5 wafer × 2 run × 6 day × 6 repeat의 설계는 1,800회 기초 측정에 해당하고, 6회씩 요약하면 300개 측정군이다(설계로부터 계산). 두 run 사이 약 한 달, 측정군 평균/표준편차를 활용할 수 있다. 개별 1,800회 raw repeat 데이터는 **not found**. 작업자 효과를 모든 공정에 일반화할 수 없다.

별도 NIST 표는 5×5의 프로브–웨이퍼 평균과 프로브간 표준편차를 계산한다: https://www.itl.nist.gov/div898/handbook/mpc/section5/mpc5312.htm ; https://www.itl.nist.gov/div898/handbook/datasets/MPC5312.DAT . I=5 프로브, Q=5 웨이퍼, Y_iq 측정 평균(ohm·cm), Y_.q는 q 웨이퍼의 프로브 평균. 교차 측정 차이의 pooled 표준편차:

$$
s_{\rm probe}=
\sqrt{\frac{\sum_{q=1}^{Q}\sum_{i=1}^{I}(Y_{iq}-\bar Y_{.q})^2}
{Q(I-1)}}.
$$

해당 예제 s_probe=0.02770 ohm·cm, 자유도 20. 출처: 위 NIST 계산 사례. MPC5312 파일 설명의 집계 반복 횟수와 MPC61의 실험 설계는 동일하다고 단정하지 않는다(요약 방식·provenance 확인 없이 join 금지). 이 수치는 이 표본 설계의 프로브 차이이며 전체 생산 웨이퍼 변동이나 총 Gauge R&R 분산과 동일하지 않다.

배선 구성 A/B 사례는 probe 2362에서 같은 5 웨이퍼를 2 run에 걸쳐 측정한 비교다. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6312.htm ; 데이터 인덱스 https://www.itl.nist.gov/div898/handbook/datasets.htm ; 배선 자료 파일로 안내된 https://www.itl.nist.gov/div898/handbook/datasets/MPC536.DAT (이번 파일 전체 직접 검증 not found). 이를 실제 계측 설정 변경의 사례로 활용하되 동일 샘플의 paired 비교에서만 구성 효과를 계산한다.

$$
\widehat{\Delta}_{B-A}=\frac1N\sum_{j=1}^{N}(Y_{j,B}-Y_{j,A}).
$$

N은 서로 짝지을 수 있는 동일 웨이퍼·측정 조건의 쌍 수, Δ는 ohm·cm. 신뢰구간은 run/wafer 등의 반복 구조를 고려한다. 배선 변경이 공정 품질을 물리적으로 바꿨다는 주장에는 근거가 없다. 이들 NIST 자료의 개별 라이선스 및 완전한 시간·개입 로그는 **not found**.

### 4.3 NIST 인덱스의 품질 문제도 benchmark에 포함

NIST 자료 목록 https://www.itl.nist.gov/div898/handbook/datasets.htm 의 NEGIZ4 설명과 원자료 헤더 https://www.itl.nist.gov/div898/handbook/datasets/NEGIZ4.DAT 가 서로 맞지 않는 부분을 발견했다. 목록의 lithography 설명과 달리 원자료 헤더는 aerosol mini-spray dryer의 등간격 particle-size 관측(세 번째 열)을 설명한다. 표본 수, 샘플링 초, 입자 크기 단위, 독립 라벨은 **not found**. 원문 데이터 사전과 실험 조건 확인 전에는 이를 반도체 lithography 실측으로 분류하지 않는다. 이 사례는 열 이름/인덱스 태그만 믿지 않고 장비·단위·시간·원 실험 제목을 맞춰야 한다는 구체적인 ingestion 회귀시험으로 채택한다(제안).

## 5. 고장 개입과 제품 결과를 갖는 산업 벤치마크

### 5.1 유압 장치: 여러 센서 간격과 강도별 라벨

N. Helwig, E. Pignanelli, A. Schütze, 2015 연구를 기반으로 공개된 UCI Condition monitoring of hydraulic systems, 2018 dataset, DOI https://doi.org/10.24432/C5CW21 . 공식 다운로드/변수 설명 https://archive.ics.uci.edu/dataset/447/condition%20monitoring%20of%20hydraulic%20systems . 73.1 MB ZIP, CC BY 4.0. 2,205개의 60초 부하 사이클이며 43,680개의 펼친 특징값으로 설명된다. 각 센서 파일은 행마다 동일 사이클, 열마다 시간 샘플로 읽는다.

| 관측/라벨 | 공식 자료의 단위·샘플링 |
|---|---|
| 압력 6채널, 모터 power | 100 Hz → 0.01초 |
| 유량 2채널 | 10 Hz → 0.1초 |
| 온도 4채널, 진동 및 가상 효율 등 | 1 Hz → 1초 |
| 냉각기 상태 | 3/20/100% |
| 밸브 상태 | 73/80/90/100% |
| 펌프 내부 누설 | 0/1/2 단계 |
| 어큐뮬레이터 압력 | 90/100/115/130 bar |
| 안정화 flag | 0 안정, 1 과도구간일 수 있음 |

출처: UCI 위 데이터 사전. Δs는 Hz의 역수로 계산한 값. profile.txt로 사이클 상태를 결합한다. 공식 메타데이터상 결측 없음이나 실제 파일 무결성을 재검사한다. 정확한 사이클 내 고장 시작/종료시각, 고장 발생 전 무고장 지속시간, 독립 제품 결과, 수리 개입 및 생산 손실은 **not found**.

권장 활용(설계): 사이클 위상과 부하가 같을 때의 정상 기준을 시간순으로 묶고 안정 flag 및 정상 구성으로 기준을 따로 정의한다. 무작위 행 shuffle 대신 인접 사이클 블록을 분리하고, 압력 100 Hz를 1 Hz에 단순 맞춘 경우와 원 주기 보존 경우를 다른 정책으로 평가한다. 고장 상태별 정상 대비 감지율은 구할 수 있으나 사이클 라벨만으로 최초 실제 고장 시각 기준 초 단위 delay를 만들어내지 않는다. 같은 사이클을 학습과 시험에 나누지 않는다. 일부 정규 상태에도 라벨 불확실성이 있을 수 있으므로 검증 범위는 라벨로 확인된 주기 상태에 제한한다.

### 5.2 LiU-ICE: 물리 고장과 계측 입력 오류를 구별하는 진단대회

Linköping University, Daniel Jung, Erik Frisk, Mattias Krysander 연구진의 공개 벤치마크, 사전공개(2024) https://arxiv.org/abs/2408.13269 ; DX 2025 벤치마크 페이지 https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index . 공식 페이지에 훈련 데이터(26개), 모델 및 평가 인터페이스 링크가 있다. 20 Hz(0.05초), 2개 actuator 입력과 8개 sensor signal, WLTP 운전 조건, 대략 120초부터 고장 주입이 지속되는 실험을 포함한다. 출처: 위 공식 벤치마크. 데이터/모델/평가코드의 각각 재배포 허가와 전체 바이트는 **not found**; 대회 test가 공개 훈련 데이터와 같지 않다. 2024 대회 안내 https://vehsys.gitlab-pages.liu.se/diagnostic_competition/en/index_competition_24.html 는 이번 직접 재열람 실패로 해당 연도의 시험 데이터 전체 취득 여부는 **not found**.

특히 실물 흡기 누설(밸브 개방)과 ECU 센서 입력에 가한 배율 변경이 별개 개입이다. 센서 배율 오류는

$$
y_t=(1+f_s)x_t
$$

로 표현한다. x,y는 동일 센서 물리 단위, f_s는 무차원 고장 배율(파일명 090/110의 예는 -10%/+10%). 누설은 물리 공정의 교란을 발생시키고 센서 입력 오류 역시 폐루프 제어를 통해 실제 상태에 영향을 줄 수 있다. 그러므로 두 고장을 단순히 "제품 정상 vs 제품 불량"으로 자동 분류하면 안 된다. 출처: 위 벤치마크 및 사전공개 논문. 입력 이벤트 자체는 잘 정의된 독립 고장 주입 라벨로 사용할 수 있다.

온라인 진단 규약은 초기화와 sample 입력 시점에서 상태를 갱신하는 구조이다. 향후 관측 없이 현재까지의 자료로 감지·격리 순위를 낸다는 점이 AMS 감지기 API 검증에 유용하다. 공식 평가의 개념은 다음과 같다(평균은 라벨 범위에 따른다).

$$
FAR=\frac{N_{\rm normal,alarm}}{N_{\rm normal}},
\quad TDR=\frac{N_{\rm faulty,alarm}}{N_{\rm faulty}},
$$

$$
FIA=\mathrm{mean}(\text{정확히 감지한 시점의 실제 고장에 부여한 격리 확률}),
\qquad score=\frac{(1-FAR)+TDR+FIA}{3}.
$$

FAR/TDR/FIA/score 무차원. FIA의 감지 0건 시 처리 및 전체 채점 세부 코드는 이번에 실행하여 확인하지 못해 **not found**. 출처: https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index . 이 FAR은 정상 **샘플** 분모이며 §6 장비시간당 경보와 다르다. 대회 score가 최초 경보 지연이나 유지보수 경제성을 직접 평가하지 않는다. 같은 온라인 API로 정상 위험, 최초 지연, 원인 격리, 참값 기반 결과의 네 계약을 분리한다(제안).

### 5.3 Fault Diagnosis Toolbox: 통계 시험 전에 식별 가능한지 검증

E. Frisk, M. Krysander, D. Jung (2017), A Toolbox for Design of Diagnosis Systems, IFAC-PapersOnLine 50(1), 3287–3293, https://doi.org/10.1016/j.ifacol.2017.08.504 . 공개 Python 소스 https://github.com/faultdiagnosistoolbox/pyfaultdiagnosistoolbox ; 설치 https://faultdiagnosistoolbox.github.io/download/ ; PyPI https://pypi.org/project/faultdiagnosistoolbox/ . MIT 라이선스, 조사한 0.12.5 sdist 3.5 MB. 패키지 배포 상태와 설치 환경을 고정하고 hash 검증을 권한다. 이번에 실행하지 않았다.

이 도구는 모델 방정식의 구조적 잉여성, 고장 검출·격리 가능성, 최소 과결정 방정식 집합 및 잔차 생성에 쓰인다. 예를 들어 다음 두 구성의 구조적 차이를 검사할 수 있다(아래는 제안 모델).

$$
y_1=q+b_1+\eta_1,\quad y_2=q+b_2+\eta_2,\quad
y_r=q+\eta_r,\qquad
r_1=y_1-y_r,\quad r_2=y_2-y_r .
$$

q는 제품 상태, b_i는 계측 편향, y_r는 독립 기준계측, η는 잡음; 모두 같은 물리 단위. y_1만 있을 때 q와 b_1은 일반적으로 식별되지 않는다. y_r 추가 시 참조가 독립적이고 불확도가 관리된다는 조건에서 r_1,r_2로 계측 불일치 정보를 얻을 수 있다. 도구의 구조적 가능성은 실제 관측 노이즈, 파라미터 오차, 수치적으로 미약한 효과 및 관리한계의 정상 교정까지 보증하지 않는다. B07처럼 실측 개입 라벨과 B05의 반복계측을 후속 시험으로 사용한다. 센서 추가나 검사 변경의 실제 비용은 별도 장부에 넣는다.

### 5.4 DAMADICS: 현장 액추에이터 개입과 오래된 데이터의 재사용 조건

M. Bartyś, R. Patton, M. Syfert, S. de las Heras, J. Quevedo (2006), Introduction to the DAMADICS actuator FDI benchmark study, Control Engineering Practice 14(6), 577–596, https://doi.org/10.1016/j.conengprac.2005.06.015 . 공식 프로젝트 다운로드 https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics . 현장 액추에이터 데이터 및 정상/자연/인위 고장 자료, 고장 정의 및 모델을 제공한다. 표시된 일별 자료 범위 2001-10-27~11-23(달력으로 28일), 4개 ZIP 22.53+23.77+20.55+16.49=83.34 MB; 설명 ZIP 1.41 MB, 고장 정의 515.98 kB, DABLib v1.22(2002-04-26) 838.98 kB 및 4개 예제. 출처: 공식 페이지. MATLAB/Simulink 기반 과거 모델이라는 환경 의존성을 감안한다. 실행 환경의 현재 호환성, 데이터/라이브러리 라이선스, 정확한 전체 행 수 **not found**.

원자료의 첫 열은 자정 이후 초 값으로 설명된다. 날짜별 파일을 결합해 물리시간을 복원하고 실제 연속 시각차·결측·정비/운전 상태를 검증한다. 실측 정상·고장 사건 라벨이 있는 구간을 우선한다. 고장 격리의 구조적 한계 관련 연구: https://doi.org/10.1016/j.conengprac.2005.04.008 . 고장 정의와 인위 개입 기록을 해제하고 나서 훈련/시험 그룹을 설계하며, 단순 분류표를 완전한 고장 시각으로 취급하지 않는다. 이번에는 ZIP 전체를 풀어 검사하거나 모델을 실행하지 않았다. 정비 시점의 실제 재가동·생산량·독립 완제품 품질·계측기 교정 기록을 연결한 자료는 **not found**.

### 5.5 PHM 2016 CMP: 실제 센서와 웨이퍼 결과의 연결

PHM Society 2016 Data Challenge, 출제팀 Propes/Rosca, 화학기계연마(CMP) 공정의 material removal rate 예측. 공식 대회 https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; 공개 출제문서 https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf (페이지 2–3 확인). 공식 사이트의 데이터와 평가용 결과 파일 안내를 이용한다. 과거 Dropbox 링크 https://www.dropbox.com/s/1ihr7wkmrj7nfyw/2016%20PHM%20DATA%20CHALLENGE%20CMP%20DATA%20SET.zip?dl=0 는 이번 전체 ZIP 다운로드 성공/해시 **not found**. 출제문서 25개 필드, timestamp, machine/chamber, wafer stage, pad/dresser usage, 압력·회전 등의 센서 변수 및 공정 전후 두께 측정에서 얻은 wafer-stage 단위 평균 MRR. 후속 연구 T. Yu 등 (2019), Wear 426–427, 1430–1438, https://www.sciencedirect.com/science/article/abs/pii/S0043164819303229 은 총 187 MB, training 1,981, test 424, validation 424 wafer를 보고한다(wafer-stage 키와 고유 wafer ID 개수는 원본으로 대조해야 한다). 데이터 자체의 이용허락 **not found**.

제품 결과의 물리 정의(데이터의 숨겨진 척도와 구분):

$$
MRR_i=\frac{h_{i,\mathrm{pre}}-h_{i,\mathrm{post}}}{t_{i,\mathrm{polish}}},
\qquad
MSE=\frac{1}{N}\sum_{i=1}^N(\widehat{MRR}_i-MRR_i)^2.
$$

h는 두께(예: nm), t는 연마시간(예: s), MRR은 nm/s, MSE는 그 제곱, N은 독립 웨이퍼-공정단계 결과 수. 출처: 위 출제문서의 MRR 정의 및 별도 결과 제공, 식은 그 물리 정의에 맞춘 일반 예시. 대회는 MSE 기반 예측 성과 90%와 물리적 방법 10%의 평가를 안내한다. 관리도 ARL 경쟁대회는 아니다.

이 자산이 특히 중요한 이유는 센서의 높은 변화량이나 모델 잔차 자체를 정답으로 쓰지 않고 **별도로 측정된 제품 결과를 평가기에 둘 수 있기 때문**이다. 단, 데이터가 독점 정보 보호를 위해 스케일 조정되었다는 점을 출제문서가 명시한다. 실제 물리 단위의 정확한 변환, 두께 계측의 Gauge R&R, 기준 표준물·교정 로그, 결과가 관리도 경보 당시 이미 사용 가능했는지, 정비 전후 무작위 paired intervention은 **not found**. 따라서 단위가 숨겨진 값에 실제 공장 허용 nm/s를 적용하지 않는다. 누적 pad/dresser usage는 상태 변수 후보이지 무작위 수리 효과 라벨이 아니다.

제안 시험: 동일 웨이퍼-단계의 센서 변화와 MRR을 별도 연결하고 센서 모형은 training에서만 적합한다. 시간·장비·웨이퍼 단위가 공유되는 인접 데이터는 그룹으로 분할한다. MRR을 alarm-time feature가 아닌 이후 평가 자료로 둔다. MRR drift 검출률 및 MRR 예측오차가 줄었더라도 정비 생산성이 개선되었다는 주장은 하지 않는다. 누락/중복/타임스탬프 역전·동일 ID/단계 중복을 실제 다운로드 후 검사하고 그 전에는 발견되지 않은 오류를 있다고 단정하지 않는다.

### 5.6 SKAB와 이벤트 지표의 결함

SKAB 팀 저장소 https://github.com/waico/SKAB ; 데이터 사전 https://github.com/waico/SKAB/blob/master/data/README.md ; 데이터 DOI https://doi.org/10.34740/KAGGLE/DSV/1693952 . 공개 물 순환 실험 데이터 35개 파일(정상 1, 이상 실험 34), timestamp, 8개 센서와 anomaly/changepoint 라벨. inlet/outlet 밸브 등을 조작하는 시험대 사례. 저장소 GPL-3.0, 별도 데이터 라이선스는 **not found**. 실제 샘플 간격과 총 바이트는 원파일 전체를 읽어 확정하지 못했다. 저장소의 정상 파일/실험 확대 계획을 현재 제공된 독립 정상 복제 수와 혼동하지 않는다. 대회/leaderboard와 공개 노트북으로 비교 가능하나 개별 판정 규칙과 버전 고정 필요.

한 번의 긴 이상 구간 내 단 한 점을 발견하면 해당 구간 전부를 정답 처리하는 point adjustment는 사용하지 않는다. Kim, Choi, Choi, Lee, Yoon (2022), Towards a Rigorous Evaluation of Time-Series Anomaly Detection, AAAI 36(7), 7194–7201, https://ojs.aaai.org/index.php/AAAI/article/view/20680 은 이러한 보정에 의한 과대평가 위험을 보여준다. 이 문제는 AMS의 실제 발생시점에서 지연 없이 검출했는가와 별개다. 구간 뒤늦은 경보를 과거 시점에 소급하지 않고 고장별 최초 경보와 미검출, 정상 exposure를 별도로 저장한다. SKAB에 독립 기준 제품 측정 및 실제 생산용량 변화는 **not found**.

## 6. 벤치마크를 TAKT/AMS 회귀 시험으로 만드는 명세

이 절의 수치/단계는 별도 표시가 없으면 프로젝트 설계 제안이다. 선행 X051의 코드와 설계 계약을 폐기하지 않고 독립 검증 자원을 덧붙인다.

### 6.1 시간, 정상 기준, alarm-time 정보

시뮬레이터 시간 step Δ_sim(초), 센서 실제 샘플 Δ_s(초), 관측의 event_time과 available_time, 검사 결과 반환시간을 별개 필드로 둔다. 각 센서마다 Δ_s와 상태별 ACF를 기록한다. 등간격 AR1에서 매 m번째를 사용하면 새 lag-1 상관은 φ^m이다(AR1 정의에서의 계산). 불규칙 NIST check-standard와 서로 다른 주기를 가진 유압 센서를 동일 시계열로 임의 보간하여 표본을 늘리지 않는다. 샘플 간격과 과정 정상성 근거: https://www.iso.org/standard/69641.html ; 유압 샘플링 근거 https://archive.ics.uci.edu/dataset/447/condition%20monitoring%20of%20hydraulic%20systems ; check-standard 데이터 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm .

$$
\widehat y_{t|t^-}=E_0[y_t\mid\mathcal F_{t^-}],\quad
\mathcal F_{t^-}=\sigma(\text{경보 계산 직전까지 실제 도착한 값 및 이미 알려진 입력}).
$$

상태공간 구현 참고: https://www.statsmodels.org/stable/statespace.html . 추정·평활과 입력 데이터 시점 누출을 구별한다. 경보 모듈은 y_t 도착 후만 계산하고 미래의 reference result, fault truth, repair log, 이후 샘플은 오프라인 평가기만 본다. 정상 자료의 시간 순서를 유지하고 운전모드, 레시피, 장비, 제품, 센서, 검사 정책으로 묶는다. 상태 분류·센서 선택 알고리즘도 Phase I에 고정하거나 별도 인과적 온라인 정책으로 선언해야 한다.

### 6.2 최소 관리도 구현: 각 재귀식의 시험을 분리

아래는 공개 비교 실험을 실행할 최소 수식 명세. 이미 선행 문서에 정식 유도가 있으므로 이곳에서는 입력/출력과 대조 오라클에 집중한다.

- I–MR: $MR_t=|y_t-y_{t-1}|$, $\hat\sigma=\overline{MR}/1.128$, 한계 $\hat\mu\pm3\hat\sigma$. 정상 Gaussian AR1의 경우 $\hat\sigma\to\sigma_X\sqrt{1-\phi}$이므로 양의 상관이면 좁아짐(유도 근거는 분산 $2\sigma_X^2(1-\phi)$). 독립 표본을 전제한 계산의 근거: https://itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm . 참 주변σ 한계와 구분하여 §3.2와 비교.
- AR(p) 잔차: $\hat y_{t|t^-}=\hat\mu+\sum_{j=1}^{p}\hat\phi_j(y_{t-j}-\hat\mu)$, $u_t=(y_t-\hat y_{t|t^-})/\hat\sigma_e$. p는 지연 차수(샘플 수), φ_j 무차원, y,μ,σ_e 물리 단위, u 무차원. 모수·스케일은 Phase I에서 봉인한다. 근거 https://doi.org/10.1198/004017003000000014 .
- 선형 상태공간: $s_t=A s_{t-1}+B a_t+w_t$, $y_t=Hs_t+D a_t+v_t$, $\nu_t=y_t-H\hat s^-_t-Da_t$, $S_t=HP^-_tH^\top+R$, $u_t=S_t^{-1/2}\nu_t$. s는 성분별 물리 상태, a는 당시 알려진 입력, A,B,H,D는 대응 단위의 선형 변환, w,v는 과정/측정 잡음, P^-와 R은 각각 상태/측정 공분산, S는 혁신 공분산(관측 단위 제곱), u 무차원. 추정 모수 고정과 필터 내부 상태 갱신은 다른 행위다. 출처 https://www.statsmodels.org/stable/statespace.html .
- EWMA: $Z_t=(1-\lambda)Z_{t-1}+\lambda u_t,\ Z_0=0,\ 0<\lambda\le1$. λ,Z,u 무차원. 독립 단위분산 혁신의 $V_t=\lambda[1-(1-\lambda)^{2t}]/(2-\lambda)$, 한계 $L\sqrt{V_t}$ 또는 장기 한계. L 무차원. 정상 raw AR1 입력의 장기 분산은 주변 단위로 $V_\infty=\sigma_X^2\lambda/(2-\lambda)\,[1+(1-\lambda)\phi]/[1-(1-\lambda)\phi]$ (기하급수 공분산 합에서 유도). 초기 및 장기 한계를 섞지 않는다. 출처 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50809 ; https://cran.r-project.org/web/packages/spc/refman/spc.html .
- 양측 CUSUM: $C_t^+=\max(0,C_{t-1}^++u_t-k)$, $C_t^-=\max(0,C_{t-1}^--u_t-k)$; 초기값 0 또는 사전 지정 headstart. $\max(C_t^+,C_t^-)>h$에서 경보. C,k,h는 표준화 관측 단위. k,h는 고정된 후보/정상 보정 파라미터이며 임의 상수로 합격시키지 않는다. 출처 https://cran.r-project.org/web/packages/spc/refman/spc.html ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/cusumarl.htm .

원신호, 잔차, 상관 보정 관리도를 동일한 sampling policy 아래 경쟁시킨다. 다중 센서 OR 결합, reset, cooldown, 결측 정책도 포함한 완성된 온라인 검출기를 한 단위로 보정한다. 개별 차트의 성능을 합쳐 전체 위험의 보증으로 취급하지 않는다.

### 6.3 독립 보류 데이터 및 지표

각 스트림의 정상 구간에서 $T=\inf\{t\ge1:\mathrm{alarm}_t=1\}$을 정의한다. 단위는 관측수, 고정 Δ_s에서 시간 TΔ_s초. 정상 ARL은

$$
ARL_0=E_0[T]=\sum_{t=0}^{\infty}P_0(T>t),
\quad F_0(H)=P_0(T\le H).
$$

H는 동일 정상 평가 horizon(샘플 수). 독립 일정 확률 p인 경우 ARL=1/p이지만 상관된 최초 경보에는 일반적으로 적용 불가. 방법 근거 https://cran.r-project.org/web/packages/spc/refman/spc.html ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50809 . 유한 H에서 중도검열을 무시하지 말고 $RMST_H=E[\min(T,H)]$ (관측수)와 검열 비율을 보고한다. 마지막까지 미경보인 스트림을 ARL 계산에서 제외하면 편향될 수 있다(조건부 평균과 전체 평균이 다름).

실제 고장 시작 시간 τ, 사건 후 첫 경보 A, 관측 가능한 평가 길이 W초. 다음은 고정된 이벤트 매칭 규칙하의 제안 지표:

| 지표 | 분모 및 단위 | 주의 |
|---|---|---|
| 정상 점 FAR | 정상 경보 플래그 관측수 / 정상 유효 관측수 (무차원) | LiU-ICE 대회와 대응, 시간비용 대리 아님 |
| 정상 episode FAR | 정상 신규 경보 episode 수 / 정상 감시 장비시간 (건/장비시간) | 동일 cooldown/episode 규칙, 미감시시간 별도 |
| 유한 정상 위험 F0(H) | 정상 독립 run 중 H 내 최초 경보 run 수 / 전체 정상 run 수 | 관측 간 의존을 독립 시행으로 간주하지 않음 |
| 적기 감지율 | τ≤A≤τ+W인 고장 수 / 전체 평가 고장 수 | 정상 경보를 고장 발견으로 소급하지 않음 |
| 지연 | A-τ (초); 미검출은 우측 검열 | 검출 성공분만 평균내지 않고 미검출율/RMST_W 병기 |
| 격리 정확도 | 최초 감지에 실제 고장 원인을 맞힌 사건 / 전체 평가 사건; 검출 조건부 값 별도 | 검출 누락을 분모에서 숨기지 않음 |
| 감시 coverage | 실제 감시 장비시간 / 예정 감시 장비시간 | 간격을 늘려 오경보만 감소한 정책 적발 |

지표의 근거 및 구별: https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index ; https://ojs.aaai.org/index.php/AAAI/article/view/20680 ; https://cran.r-project.org/web/packages/spc/refman/spc.html . 첫 경보의 시작 조건, 이전 정상 구간의 선행 오경보, 사건 재발 및 비가동 시간은 판정 계약에 명시한다.

### 6.4 채택/탈락 시험 순서

| 시험 | 입력 | 판정 |
|---|---|---|
| T0 수학·수치 구현 | B01 공식 함수 및 §3.2 독립 적분 | IID 3σ/AR1 raw ARL, λ/k/h/초기화/정규화 일치. 수치 오차 허용폭을 사전에 지정. |
| T1 명목 한계 실패 재현 | B02 및 B03, φ와 이동 강도별 생성기 | 명목 한계의 정상 위험이 목표와 달라지면 이를 탐지할 것. 표에 맞추기 위해 코드의 실수나 잘못된 σ를 고치지 않은 채 파라미터를 역튜닝하지 않음. |
| T2 모형/샘플링 스트레스 | φ<0, φ=0, 양의 φ, 모형 부적합 및 Δ_s 변화, Phase I 추정 | 훈련·교정·시험 시드 분리; 정확한 φ와 추정 φ 두 팔을 모두 시험. 정상 조건별 모델 불확실성 기록. |
| T3 계측 분리 | B05, B04의 MA(1) 생성식 | 반복·교차계측의 분산을 재현하고 제품 변화/센서 오차/식별 불가를 별개 결과로 보고. |
| T4 실제 개입 | B06/B07/B09/B11 | 파일/run/시간 블록 분리, 고장 라벨 있는 범위에서 적기 검출 및 격리; onset이 없으면 delay not found. |
| T5 독립 제품 결과 | B10 | 센서와 별도 결과 연결, 미래 측정값 누출 방지, 제품 품질 예측/감지 결과 평가. |
| T6 생산정책 검증 | 자체 시뮬레이터 외생 시드 짝 및 현장 독립 기준측정 | 정비 후 참 고장 해소 및 생산량/검사비/가동능력 효과, 외부 자료가 없는 부분 표시. |

실험 절차: (a) Phase I 정상 학습 run → (b) 별도 정상 calibration run → (c) 모델/특징/한계/초기화/리셋/cadence를 hash로 봉인 → (d) 보류 정상 및 고장 run을 한 번 최종 평가. 모수 추정 시 각 Phase I 복제별 조건부 정상 위험을 보고하고 평균이 좋아도 나쁜 baseline이 얼마나 있는지 기록한다. B03의 사례가 이 절차의 독립 근거다. 교정 시험만으로 보류 성능을 선언하지 않는다.

예를 들어 정상 위험 허용상한 q_max를 사전에 정하고 독립 run 단위 신뢰구간의 단측 상한이 q_max 이하인 후보만 검출 지연 비교에 들어가도록 한다. 목표 정상 위험의 양측 교정 자체를 요구한다면 사전에 허용 구간을 정의한다. 정상 표본이 부족한 상태를 합격시키지 않고 '검증 부족'으로 표시한다. 정상 오경보를 줄이기 위해 감시 coverage를 잃은 경우 별도 불합격 조건을 둔다. H=370 또는 ARL0≈370은 §3.2에서만 사용하는 수학적 대조 인스턴스이며 실제 생산 현장의 권장 오경보 목표가 아니다. 보편적 반도체 ARL 목표·샘플 초·허용 오경보 단위 **not found**. 현장 검사/정비 비용 및 필요한 이상 지속시간에 맞춰 사전 계약한다.

## 7. 실제 제품과 정비 생산능력: 공개 자료를 넘어서야 하는 범위

프로젝트 브리프의 TAKT/AMS는 운전상태별 기준, 정보량 기반 샘플링/패턴창, 대표 센서 및 원인/조치 단계, 물리적 해소와 경제성 판정을 분리하려는 구조다(내부 브리프 01-FACTORY-SIM-BRIEF.md, §The simulator, §AMS, §How it is scored; 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X051/webgpt.md ). 이 보고서에서는 이 구조를 바꾸기보다 감지 단계의 검증 라이브러리를 추가한다.

### 7.1 데이터의 참값 계층

| truth 종류 | 독립 자료 후보 | 금지할 혼용 |
|---|---|---|
| 정상/이상 주입 truth | B07/B09/B11 및 자체 생성기 | 통계 경보 자체를 고장 라벨로 재사용하지 않음 |
| 계측계 truth | B05 반복·교차·배선 비교, B07 센서 오류 주입 | 프로브 불일치가 곧 제품 불량이라는 판단 금지 |
| 제품 결과 truth | B10 별도 MRR, 자체 기준 검사 | 센서 잔차가 곧 제품 참값이라는 판단 금지 |
| 수리 완료 및 회복 truth | 자체 물리 상태 및 독립 재측정 | 정비 명령 발행이 해결되었다는 판단 금지 |
| 생산능력/비용 truth | 자체 생산 장부와 현장 검증 | 데이터셋 분류 점수를 경제성 대리값으로 삼지 않음 |

최소 레코드 계약(제안): run_id, machine_id, product_id, wafer_stage, sensor_id, event_time, available_time, unit, sample_policy_id, observed_value, model_hash, alarm_id, fault_id/onset/end, reference_result/reference_available_time/reference_uncertainty, intervention_id/type/start/end, equipment_capacity, independently_verified_good_units, cost_ledger_version. 기준 모델과 독립 기준측정 모듈은 서로 다른 버전 및 권한을 가진다. 데이터 출처별로 확보할 수 없는 열은 null 및 missing_reason="not found"로 남기고 합성 참값을 외부 실제 참값으로 대체하지 않는다.

### 7.2 검사 변경과 수리 정책의 짝 비교

같은 외생 시드와 고장 주입 계획으로 기존 정책 A, 새로운 정책 B를 분기한다. 필요한 경우 검사/교정만 바꾸는 팔, 물리 설비 수리만 하는 팔, 무개입 팔을 분리한다. 센서 오류가 실제 제어루프를 교란하는 B07 같은 조건에서는 q까지 바뀔 수 있으므로 독립 결과 q_ref를 동일한 평가 규칙으로 관측한다. 검사 계획 변화로 관측 수가 바뀌어도 평가기는 동일 확률표집 또는 고정된 별도 참조검사 계획을 사용한다. 실물 개입 근거 https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index ; 기준 계측 근거 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc621.htm ; 제품 결과 근거 https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf . 이들 출처는 짝 생산정책의 경제성을 입증한 것이 아니라 필요한 실험의 일부를 제공한다.

설계 지표:

$$
\text{ref bad fraction}=\frac{N_{\rm bad,ref}}{N_{\rm evaluated,ref}},
\qquad
\text{good throughput}=\frac{N_{\rm good,ref}}{T_{\rm scheduled}},
$$

$$
L_{\rm cap}=\int_0^{T_{\rm scheduled}} r_{\rm available}(t)b_{\rm maint}(t)\,dt .
$$

N_bad,ref / N_evaluated,ref는 고정된 독립 평가 계획으로 불량 판정/평가한 제품수, N_good,ref는 독립 판정한 좋은 생산량, T_scheduled는 예정 시간(예: h), r_available는 해당 시간에 정비가 없었다면 가능한 해당 장비 처리율(개/h), b_maint는 정비로 인해 잃는 처리능력 비율(0~1). L_cap는 잠재 처리능력 손실량(개)이며 실제 판매 손실과 동일하지 않다. 병목·수요·재고·다른 장비 가동에 따라 실제 좋은 생산량 손실이 달라지므로 짝 비교 결과를 따로 계산한다.

$$
\Delta J_i=J_{B,i}-J_{A,i},\quad
J=C_{\rm inspection}+C_{\rm repair}+C_{\rm scrap}+C_{\rm rework}
+C_{\rm false\ response}+C_{\rm realized\ lost\ output}.
$$

각 비용의 단위는 프로젝트 통화, i는 짝 시드. 생산 손실을 good_output의 가치로 이미 산정했다면 동일 L_cap를 다시 비용으로 더하지 않는다. 물리 해소율, ΔJ의 짝 분포, 좋은 생산량, 안전 제약을 독립 열로 보고한다. 이 비용식은 설계 제안이다. 외부의 독립적인 공장 단가, 실제 정비시간–기회비용 계수 및 무작위 검사 변경과 수리 결과의 통합 자료 **not found**.

## 8. 증거의 한계, 데이터 취득 시 검사 체크포인트

1. NIST 지정 Zhang 1999의 재현 패키지/상세 수치표 not found; 대신 새로 연 2004 원문 표와 R spc 및 본 보고서의 수치 적분을 독립 검증 인스턴스로 선택하였다. ISO 원문 전체 및 지정 판매처 직접 열람 not found. Winkel 및 Apley PDF의 이미지 확인 실패로 추출 텍스트에서 확실한 셀만 사용.
2. NIST 실제 반복측정 사례는 다수 확보할 수 있지만 완전한 독립 참값/라벨 개입/수리 생산능력 기록은 not found. 데이터 파일별 권리, 원본 SHA/정확한 행 수와 전체 무결성 검사는 이번 범위 밖이다.
3. 외부 프로그램 R spc, Fault Diagnosis Toolbox, DAMADICS, SKAB/LiU 대회 코드 미실행. CMP, 유압 등의 전체 원본 미다운로드. 따라서 데이터셋으로 학습/성능을 이미 재현했다는 주장은 하지 않는다. 실제 실행한 것은 §3.2의 알려진 AR1 수치 적분 및 적분점 수 확인뿐이다.
4. 공개 자료마다 시험 시점·고장 분모·정상 보정 위험과 표본 σ 척도가 다르다. 논문의 ARL을 병합하여 평균내거나 대회 FAR을 시간당 경보 비용으로 변환하려면 실제 exposure와 리셋 계약이 필요하다. 그 변환에 필요한 일부 정보 not found.
5. 현장 정상 모델·감지 성능·검사 단가·경제성은 아직 검증하지 않았다. 본 보고서에서 정한 P0/P1/P2, φ 및 d 격자, 재현 오라클과 검증 단계, 위험 상한의 판정 방식은 연구자의 선택이다. 목표 정상 위험, 허용 오차와 생산정책 채택 기준은 프로젝트 담당자가 사전 승인해야 한다.
6. 입수 후 라이브러리에 포함할 필수 산출물(제안): 원본 manifest 및 권리, 데이터 사전, 원본→시험 변환 함수/버전, 고장과 정상 라벨 매핑, 초기화 및 시간 가용성 계약, 기준 모델 hash, holdout ID, 수치 교차 검증, 정상 교정, 검출 지연·검열, 독립 품질/정비 결과, 최종 판정. 이 보고서 외 다른 저장소 파일은 수정하지 않는다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 출처 (최종)

| 변경 권고 | 도입 근거 및 원천 URL |
|---|---|
| 정상 ARL 교정을 통과해야만 감지 순위 비교; 명목 한계 단독 채택 금지 | https://www.nist.gov/publications/comparisons-control-charts-autocorrelated-data ; https://www.iso.org/standard/69641.html ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=50809 |
| 기존 Monte Carlo와 독립 수치 오라클을 추가하고 동일 초기화/단위로 교차 검증 | https://cran.r-project.org/web/packages/spc/refman/spc.html ; https://doi.org/10.1007/BF02926102 ; 본 보고서 §3.2 |
| Phase I 모수 오차별 정상 실패를 별도 회귀시험하고 봉인된 모형으로 holdout 감시 | https://doi.org/10.1198/004017003000000014 ; https://users.iems.northwestern.edu/~apley/papers/2003%20Design%20of%20EWMA%20Control%20Charts%20for%20Autocorrelated%20Processes%20with%20Model%20Uncertainty.pdf |
| 실제 반복 웨이퍼·프로브 교차 계측에서 계측 오차 분리 검증 | https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT ; https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section5/mpc5312.htm ; https://link.springer.com/article/10.1007/s10182-022-00462-8 |
| 고장 격리의 구조적 가능성부터 확인한 뒤 센서 오류/물리 개입으로 독립 평가 | https://github.com/faultdiagnosistoolbox/pyfaultdiagnosistoolbox ; https://doi.org/10.1016/j.ifacol.2017.08.504 ; https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index |
| 샘플 간격과 정상 상태·고장 강도에 따른 비교, 라벨이 없는 발생시점은 지연 계산 제외 | https://doi.org/10.24432/C5CW21 ; https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics ; https://github.com/waico/SKAB/blob/master/data/README.md |
| 제품 평가를 별도 MRR/독립 검사 결과에 연결하고 미래 정보와 point adjustment를 차단 | https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; https://ojs.aaai.org/index.php/AAAI/article/view/20680 |
| 검사·정비 개입 후 물리 해소와 경제성 분리, 용량 손실 및 고정 참조 검사로 자체 paired 시험 | https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc621.htm ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; 통합 경제성 자료 not found |
| 데이터 manifest·권리·실험 설명 검증을 도입하고 출처 표기 오류까지 확인 | https://www.itl.nist.gov/div898/handbook/datasets.htm ; https://www.itl.nist.gov/div898/handbook/datasets/NEGIZ4.DAT ; https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications |
