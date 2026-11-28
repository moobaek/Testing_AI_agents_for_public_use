---
id: T104-webgpt-data
question_id: T104
domain: quality-metrology-maintenance
source: webgpt-data
title: 비접촉 외경 측정의 정렬·형상 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T104 추가 연구: 레이저 마이크로미터 보고 직경을 검증할 수 있는 재사용 증거

조사일: 2026-11-29. 대상: 이동하는 불투명 봉재·선재의 비접촉 외경 계측 및 이산시간 제조 시뮬레이터. 이 보고서는 기하·광학 일반론보다 공개 데이터의 취득 가능성, 데이터 구조, 독립 참조의 성격, 소프트웨어 재현성, 라이선스, 판정 가능 범위를 우선한다. 일반 채팅에서 직접 검색하였으며 Deep Research는 사용하지 않았다.

## 0. 결론 및 기존 보고서와의 경계

기존 일반 조사 원문을 GitHub master에서 읽었다(검토한 blob SHA 0db95e1f68552a0f64bda51c9dcf49567785adc5). 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T104/webgpt.md . 이미 다룬 ISO 2971, CORESTA, Mitutoyo, Keyence, EURAMET.L-K4.2015, METAS, Chursin, Li, Valiño, Khodier 등의 설명과 사양표를 반복하지 않고, 본편의 모델을 어떤 데이터로 시험할 수 있는지 조사한다.

**핵심 결론: 독립 참조가 있는 공개 증거를 최소 네 층으로 나누어야 한다.** APMP의 교정 비교값은 기준 직경과 불확도·이상 기관 처리, NIST 알고리즘 테스트는 수치 기하, Aalto의 회전 계측 자료는 실제 형상/운동 분리, NIST 선폭 데이터는 계측기의 교정 후 안정성을 각각 검증할 수 있다. 이 네 층을 합쳐도 실제 이동 중 레이저 외경 센서의 종단간 물리 정확도를 검증한 것은 아니다. 출처: https://www.bipm.org/kcdb/comparison?id=595 ; https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; https://doi.org/10.5281/zenodo.7004548 ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm .

독립적으로 교정된 타원 표준의 장·단축, 회전 각도별 참조 폭과 불확도, 원시 레이저 마이크로미터 관측, 이동 이력, 검사/정비 라벨, 다운타임이 하나로 결합된 공개 벤치마크: **not found**. 따라서 권고 모델은 형상 계산기 + 계측 전방 모델 + 표본화/보고 연산 + 계측 상태 및 개입 원장이다. 계측 편향을 제품 치수로 되먹임하여 참값을 변경하지 않는다.

### 증거 판정 규칙

- E(확립): 수학적 항등식, 계량기관의 명시된 참조값 또는 표준의 적용 범위. E라도 해당 데이터의 사용 목적을 넘어 외삽하지 않는다.
- P(공개 실험): 특정 장비/물체/조건의 실험 또는 참조 데이터. P가 모든 장비의 성능을 보증하지 않는다.
- M(제조사): 시험 조건이 포함된 사양 또는 기능 설명. 정규분포의 σ나 계측불확도로 임의 환산하지 않는다.
- C(관행): 데이터의 교정·통제·측정시스템 분석 절차. 보편적인 물리 계수의 증거는 아니다.
- R(권고/유도): 우리 구현의 판정 계약, 알고리즘, 수학적 도출 또는 예시. 예시의 숫자는 측정값이 아니다.
- N: not found. 검색에서 확인되지 않은 항목; 부존재 증명은 아니다.

가정(R): 불투명 단면, 단일 소재의 국소적으로 곧은 stock, 길이 mm, 잔차 µm, 물리 시간 s, 각도 rad. 타원은 첫 번째 축약 형상이며 다엽 단면은 별도 경계점 모델로 보존한다. 제조사·정렬·제품 공차·운동 속도·보전 시간은 현재 미지다. 광학 주사형과 카메라/LED 그림자형은 별도 장비 프로파일로 관리한다. 데이터 파일의 다운로드 링크·메타데이터·논문을 조사했으며 모든 ZIP을 실제로 내려받아 해시를 계산하거나 실행한 것은 아니다. PDF 페이지 이미지 확인은 일부 원문에서 성공했으나 BIPM 비교와 NIST 참조쌍 지침, Aalto 팩트시트는 이미지 조회 캐시 오류로 텍스트 추출에 의존했다. 실제 등록 시 원문 표·단위와 다운로드한 바이트를 다시 확인해야 한다. 아래의 라이선스는 공개 접근 여부와 분리했으며 미확인 라이선스를 오픈소스로 취급하지 않는다.

## 1. 증거 등록표 — 먼저 무엇을 얻을 수 있는가

| ID / 증거 | 획득 경로·크기 | 이용 조건 | 검증 가능한 층 / 불가능한 층 |
|---|---|---|---|
| D1 APMP.L-K4 | KCDB 보고서 PDF, 42쪽, 14기관, 3개 플러그·2개 링 | BIPM 사이트의 일반 CC BY 4.0 조건 및 제3자 자료 예외를 확인; 실물 배포 아님 | 직경 참조·불확도·이상값 처리 / 광학 시간 이력 아님 |
| D2 Aalto Roundness Measurement Dataset | DOI/Zenodo 아카이브, 5개 참조 프로파일, 2개 물체의 6개 다중 프로브 CSV; 바이트 크기 not found | 메타데이터 CC BY 4.0; 코드 자체 라이선스 별도 확인 | 실제 회전 형상·운동 분리·테이프 개입 / 광학 외경과 절대 직경 교정 아님 |
| D3 NIST Algorithm Testing Practice Data | NIST 사이트 다운로드, 240개 합성 참조쌍, 각 점 집합 최대 500점 | NIST 저작권 고지 및 개별 파일 확인; ZIP 자체 명시 라이선스 not found | 수치 피팅·좌표/단위 / 실물 정확도 아님 |
| D4 NIST LINEWID.DAT | 텍스트 DAT 직접 열람, 3 기준폭 × 6일 = 18개 후속 관측, 별도 초기 교정 40관측 | NIST 저작권 고지; 파일 내 별도 라이선스 not found | 편향·스케일·교정 안정성·이상 탐지 / 레이저 외경이나 정비 인과효과 아님 |
| D5 Petsiuk & Pearce | 공개 논문, arXiv 25쪽; OSF 프로젝트 링크, 원자료 바이트/행 수 not found | OSF 개별 코드·데이터 라이선스 not found, 접근 오류 | 다방향 영상 측정 및 인쇄 선재 사례 / 추적 가능한 외경 교정, 독립 동기화 원시자료 미확인 |
| S1 FilamentDiameterSensor | GitHub 코드·회로·광학 시뮬레이터; 릴리스/바이트 not found | LICENSE not found; 공개 저장소 ≠ 오픈소스 재사용 허가 | 참고 구조·합성 그림자 실험 / 계량학적으로 검증된 펌웨어 아님 |
| S2 Shapely | 패키지 및 저장소, 설치 가능; 고정 버전/크기 not found | BSD 3-Clause, 의존 GEOS 라이선스 별도 | 볼록껍질·경계 투영 테스트 / 광학·샘플링·불확도 제공 안 함 |
| B1 TraCIM | 신청/주문형 독립 알고리즘 시험 서비스; 고정 공개 인스턴스 크기 not found | 논문 공개 CC BY 4.0, 시험 데이터/서비스 조건 별도 | 피팅 소프트웨어 제3자 시험 / 공장 레이저 계측 경쟁 데이터 아님 |

행별 원문 URL: D1 https://www.bipm.org/kcdb/comparison?id=595 ; https://www.bipm.org/en/copyright ; D2 https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ ; https://doi.org/10.5281/zenodo.7004548 ; D3 https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; D4 https://www.itl.nist.gov/div898/handbook/datasets/LINEWID.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm ; D3/D4 이용 조건 https://www.nist.gov/copyrights-disclaimers ; D5 https://doi.org/10.1115/1.4050762 ; https://arxiv.org/pdf/2012.00191 ; https://osf.io/qdvu8 ; S1 https://github.com/scottlawsonbc/FilamentDiameterSensor ; S2 https://shapely.readthedocs.io/en/stable/ ; https://github.com/shapely/shapely ; B1 https://jsss.copernicus.org/articles/10/289/2021/ . 크기는 메타데이터/논문이 밝힌 논리적 데이터 수이며 파일 다운로드 후 계산한 값이 아니다.

## 2. (d) 독립 교정 핀 및 원형도·회전 표준

### 2.1 D1 — APMP.L-K4, 다른 계량기관 비교 자료의 재사용

Chin 외(2014), Metrologia 51, Technical Supplement, 04004, APMP Key Comparison of Diameter Standards. DOI https://doi.org/10.1088/0026-1394/51/1A/04004 . 비교 기간 2008–2010, 14개 계량기관, 명목 3.465, 24, 50 mm 플러그 게이지와 11.95, 50 mm 링 게이지. KCDB 설명 및 보고서 전체: https://www.bipm.org/kcdb/comparison?id=595 ; https://www.bipm.org/documents/20126/45451527/APMP.L-K4.pdf/0ad660b7-77f3-e5da-c64b-b2b01d9cf540 .

취득: KCDB comparison record에서 Final report 열기. 표로 공개된 값이며 기관별 원시 측정 로그나 참조물의 구매·대여 안내, 다운로드 가능한 형상 파일은 not found. 사이트의 일반 콘텐츠 이용 정책은 CC BY 4.0 및 제3자 예외: https://www.bipm.org/en/copyright . 라이브러리에 표를 재사용할 때 출처·비교 ID·표번호·추출일·재배포 조건을 저장한다.

**원자료 위치:** 보고서 인쇄 p.25 Table 12, Plug gauge 3.465 mm — middle. 일부 행을 다음과 같이 발췌한다. $x_i$는 각 기관의 명목 직경 대비 편차, $u_i$는 표준불확도, $U_i$는 보고된 확장불확도(모두 µm). 반올림은 표의 자릿수를 유지한다.

| 기관 | $x_i$ [µm] | $u_i$ [µm] | $U_i$ [µm] |
|---|---:|---:|---:|
| CMS | +0.10 | 0.112 | 0.3 |
| NMIJ | −0.30 | 0.0850 | 0.17 |
| NMIA | +0.16 | 0.06 | 0.12 |
| KRISS | −0.04 | 0.067 | 0.13 |
| NSCL | −0.55 | 0.30 | 0.60 |

출처: 위 APMP 보고서 Table 12. $U_i$는 원문 보고값이므로 반올림된 $u_i$에 2를 곱한 값으로 덮어쓰지 않는다. 전체 14기관 값의 가중평균은 −0.101 µm, 내부 표준불확도 0.028 µm, 외부 0.050 µm, Birge ratio 1.83(보고서의 판단 경계 1.34 초과). NMIA 제외 후 13개 결과의 가중평균 −0.170 µm, 내부 0.031 µm, 외부 0.040 µm, Birge ratio 1.284(경계 1.35). NMIA의 해당 최종 정규화 오차 $E_n^*$는 2.44. 출처: 동일 Table 12 및 pp.16–17의 처리 절차. 이 한 사례가 모든 NMIA 측정의 불량 또는 어떤 장비의 고장을 뜻하지 않는다.

독립 입력을 가정한 재현식(R, 보고서의 가중 처리와 비교할 목적으로 사용):

$$
w_i=u_i^{-2},\quad \bar x=\frac{\sum_i w_i x_i}{\sum_i w_i},\quad
u_{\rm int}=(\sum_iw_i)^{-1/2},\quad
R_B=\sqrt{\frac{\sum_i w_i(x_i-\bar x)^2}{n-1}},
\quad u_{\rm ext}=R_Bu_{\rm int}.
$$

$x_i,\bar x,u_i$ [µm], $w_i$ [µm⁻²], $n$은 포함된 기관 수, $R_B$ 무차원. 상관된 입력과 기관별 불확도 정의를 고려해야 하며 실제 비교의 제외 기준 및 정규화 오차 계산은 해당 보고서와 일치시킨다. 기준이 자기 자신의 값으로 구성되면 해당 기관 잔차에 공분산이 있다. 예컨대 두 결과 차의 표준불확도는

$$
u_\Delta=\sqrt{u_i^2+u_{\rm ref}^2-2\operatorname{Cov}(x_i,x_{\rm ref})}.
$$

독립 결과의 확장불확도 정규화 오차 예는 $E_n=(x_i-x_{\rm ref})/\sqrt{U_i^2+U_{\rm ref}^2}$이며, 독립성 및 동일한 포함 확률 등 조건을 확인한다. 참조: APMP 원문 pp.16–17, https://doi.org/10.59161/JCGM100-2008E .

위 필터링 평균에서 조건부 기준 직경을 계산하면 $3.465-0.170/1000=3.464830$ mm이다(R). 이 계산은 보고서의 가중평균을 mm로 표현한 것일 뿐, 새로운 기준 핀의 독립 교정성적서 또는 새로운 광학 측정값이 아니다.

**재사용 계약:** 표 12 전체를 추출하여 14행·13행 재계산, 이상기관 처리 및 불확도 전파 단위 시험을 한다. 그 다음 다른 위치의 표를 holdout fixture로 묶는다. 각 보고서의 선택 절차가 다를 수 있으므로 제외 전후 모두 기록한다. 링 게이지 값은 외측 그림자로 직접 측정되는 플러그 직경과 다른 측정량이다. 이 차이를 소프트웨어 자료형에서 강제한다. 원시 환경·회전·레이저 주사·장비 고장 레이블, 실제 해당 표준물의 취득 가능성: **not found**.

추가로 KCDB의 CCL-K4.b는 2–98.5 mm 범위의 5개 강제 플러그 기준물을 안내한다. 이는 추가 치수 범위의 후보이지 이 보고서가 개별 표의 수치를 확인한 데이터셋은 아니다. https://www.bipm.org/kcdb/comparison?id=1329 . 새 실험에 물리적인 기준물이 필요하면 국가계량기관 또는 공인 교정기관의 성적서가 붙은 별도의 핀·프로파일을 확보해야 한다. 예를 들어 NIST의 roundness 교정 서비스 11014C는 특정 직경 범위 원통의 단면 트레이스 교정을 제공하는 서비스다. 실제 실험용 물체의 교정 견적·결과·불확도는 별도 요청 사항이다. https://shop.nist.gov/ccrz__ProductDetails?cclcl=en_US&sku=11014C&store=DefaultStore . 공개 비교 보고서의 다운로드와 실제 표준물을 얻는 일을 구별한다.

### 2.2 D2 — Aalto 회전 데이터: 타원/다엽 프로파일과 실제 운동 분리

Tuomas Tiainen (2022), Roundness Measurement Dataset, Zenodo/Aalto University, DOI https://doi.org/10.5281/zenodo.7004548 . 공식 메타데이터 및 다운로드 페이지: https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ ; https://zenodo.org/records/7004548 . 라이선스 CC BY 4.0(메타데이터). 아카이브 경로 https://zenodo.org/api/records/7004548/files-archive ; 보조 색인 https://data.niaid.nih.gov/resources?id=zenodo_7004547 . Zenodo 원페이지/아카이브는 이번 조회에서 캐시 문제가 있었으므로 실제 ZIP 바이트, 체크섬 및 각 파일의 헤더를 확인한 상태는 아니다. 메타데이터로부터 아래 파일 구조를 파악했다.

| 경로/파일군 | 관측 및 예상 논리적 크기 | 물리 의미 |
|---|---|---|
| talyrond/TK1.PLN … TK5.PLN 및 변환 CSV | 5개 물체, 회전당 3600점, 총 18000점 예상 | Talyrond TR31c 원형도 측정기 참조 프로파일; 변위 µm |
| multiprobe/TK1_threeprobe_1.csv, TK1_threeprobe_2.csv, TK1_tapes.csv 및 TK2의 동일 유형 | 2물체 × 3파일, 10회전 × 2500 엔코더 펄스, 파일당 25000관측 예상, 총 150000관측 예상 | 실제 다중 변위 프로브와 중심 운동 |
| pydpack/ | PLN 변환 코드, 바이트/코드별 라이선스 not found | 형상 참조 자료의 포맷 변환 |

공식 Aalto 메타데이터 출처: https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ . 원형도 프로파일 산출에는 15 UPR Gaussian 필터가 사용되었다고 설명한다. 이 값은 원주당 파동 수의 필터 설정이지 센서의 시간 샘플율 Hz가 아니다. 원시 PLN과 변환 CSV 및 그림의 필터 적용 단계가 동일한지는 파일 헤더/처리 코드로 대조해야 한다. 메타데이터의 S1–S3 수치는 409.6으로 나누어 µm로 변환하고 S4는 사용하지 않는다. 프로브의 명목 배치 각도는 0°, 49.75°, 88.75°. 각 관측의 위상 방향과 원점은 실제 포맷을 확인해야 한다. 파일 크기는 설명된 표본수에서 산술적으로 예상한 값이며 실제 줄 수를 세지 않았다.

계량기관 PTB의 Met4Wind Aalto ROMES 팩트시트 https://www.ptb.de/empir2020/fileadmin/documents/empir-2020/Met4Wind/Aalto_ROMES.pdf 의 Fig. 2, p.2에는 비교 예가 있다. 원형에 가까운 물체 1의 RONt는 ROMES 2.58 µm, Talyrond 1.77 µm; 물체 2는 2차 및 12차 성분을 포함하고 ROMES 53.39 µm, Talyrond 54.05 µm이다. 각각 비교 차 +0.81 µm, −0.66 µm는 본 보고서의 계산이다. 해당 PDF는 텍스트 추출을 확인했으나 그림 픽셀 조회가 실패했으므로 실제 Fig. 2 원문과 재대조가 필요하다. RONt [µm]는 지정한 기준원과 필터 조건에서의 최대/최소 반경 편차 차이며 레이저 외경 폭 차 또는 $A-B$와 동일하지 않다. 정의 범위: https://www.iso.org/standard/53620.html .

방법론 참고: Tiainen & Viitala (2020), Mechanical Systems and Signal Processing 144, 106883, https://doi.org/10.1016/j.ymssp.2020.106883 ; Tiainen & Viitala (2021), Measurement 168, 108146, https://doi.org/10.1016/j.measurement.2020.108146 . 다중 프로브 배치의 위치오차·위상·조화성분 복원 문제를 다룬다. 모든 조화성분을 임의의 센서 배치에서 잘 복원할 수 있다는 주장을 피한다.

**왜 중요한가:** 회전하는 물체의 실제 형상 변화와 회전 중심 운동을 분리하는, 시계열 원시자료가 있는 독립적인 계측 사례다. 2차 성분이 있더라도 완전한 타원은 아니며, 12차 성분은 타원 축약의 실패를 검출하는 데 사용할 수 있다. 테이프를 부착한 파일은 알려진 제품 표면 개입이다. 테이프 두께, 참조 장비로 동일 테이프 상태를 교정한 절대 폭 및 그 불확도: not found. 이것을 레이저 센서의 창 청소·수리로 해석하거나 테이프 부착 전 참조 프로파일을 부착 후의 참값으로 사용하면 안 된다.

**소프트웨어 재현 모델(R):**

$$
m_j(\phi)=r(\phi+\alpha_j)+c_x(\phi)\cos\alpha_j+c_y(\phi)\sin\alpha_j+b_j+\epsilon_j .
$$

$m_j$ [µm]는 센서 j의 읽기, $r$ [µm]는 기준 반경에서의 프로파일 편차, $\alpha_j$ [rad]는 프로브 위치각, $\phi$ [rad]는 회전각, $c_x,c_y$ [µm]는 중심 운동 성분, $b_j,\epsilon_j$ [µm]는 센서 오프셋과 잔차다. 실제 프로브의 방향/부호 관례에 따라 식을 변환한다. Fourier 변환 후 주파수별 복소 선형계의 랭크와 조건수를 확인하고 불능 조화성분을 NA로 남긴다. 이 식을 광학 주사센서의 직접 관측식으로 사용하지 않는다. 방법의 근거: 위 두 Tiainen & Viitala 논문.

반경 프로파일에서 실제 광학 폭의 후보 참조를 생성하는 절차(R):

$$
\mathbf p_l=\left(R+\frac{r_l}{1000}\right)(\cos\theta_l,\sin\theta_l),\qquad
w(\theta)=\max_l(\mathbf n_\theta\cdot\mathbf p_l)-\min_l(\mathbf n_\theta\cdot\mathbf p_l).
$$

$R$ [mm]는 독립적으로 알려진 기준 반경, $r_l$ [µm]는 반경편차, $\theta_l$ [rad]는 표본각, $\mathbf p_l$ [mm], $\mathbf n_\theta=(\cos\theta,\sin\theta)$, $w$ [mm]다. 절대 $R$과 위상 정합이 데이터에 없다면 절대 폭 결과를 만들지 않고 정규화 형상 또는 명시적 합성 $R$ 조건부 결과만 저장한다. 작은 반경편차와 작은 경사, 매끄러운 볼록 단면을 가정하면 1차 근사 $w(\theta)\simeq2R+[r(\theta)+r(\theta+\pi)]/1000$이므로 홀수 조화성분이 1차에서 소거된다. 그러나 이 식을 다엽·급경사 단면의 정확한 광학 폭이라 부르지 않는다. 실제 지지점은 해당 반경 방향과 일치하지 않을 수 있다. 기준 원형의 균등 각도 N점 내접 다각형에서 폭 이산화 오차의 상한은 $2R[1-\cos(\pi/N)]$ [mm]이다(기하 유도). 임의 실물의 경계에서 같은 상한을 주장할 수 없으므로 조밀한 참조 프로파일과 다운샘플 결과를 비교한다.

**증거 한계(N):** A,B의 독립 절대 교정값·포함인자, 시간 동기화 레이저 주사 원자료, 이동 속도 이력, 교정성적서 시리얼과 불확도 예산, 타원 장축 각도에 대한 물리적 원점: not found. 공개 원형도 데이터는 실제 회전 기준을 갖춘 희소한 자료이지만, 교정된 타원 표준의 광학 외경 정답과 동치가 아니다.

### 2.3 독립 교정 타원 표준의 공개 자료 탐색 결과

| 필요 항목 | 판정 |
|---|---|
| 복수의 독립 교정 원통 플러그의 실제 참조 직경 및 u | D1에 있음(공개 표); 해당 장비의 읽기 아님 |
| 의도적 비원형 회전체의 반경 프로파일 및 동기 회전 프로브 값 | D2에 있음(메타데이터에 따라 원시파일 후보); 절대 폭 및 교정 U는 not found |
| 타원 표준 A,B, 각도별 방향 폭, 독립 U, 레이저 측정 원시 쌍 | not found |
| 알려진 각속도·이송속도·센터 이동·기울기와 광학 출력의 완전한 이력 | not found |
| 동일 교정 기준물을 정비 전후에 측정하고 작업 소요시간 및 라인 차단이 붙은 자료 | not found |
| 공개 레이저 직경 대회용 기준 데이터·성능 순위·시험 규칙 | not found |

D1/D2 링크는 위와 같다. 기존 일반 조사에서 찾은 교정·회전·액막 자료도 위 공백을 해소하지 못한다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T104/webgpt.md . 탐색 범위는 laser micrometer diameter calibration dataset, pin gauge key comparison, roundness measurement dataset multiprobe, ovality reference standard rotating shadow gauge, optical diameter open-source filament sensor, dimensional metrology algorithm testing 및 해당 기관 데이터 페이지·논문이다. 공개 무료 실물 표준 배포를 찾았다는 뜻이 아니다.

## 3. (a)·(b) 기하·계측 경계 및 검증 가능한 최소 모델

이 절은 기존 일반론의 반복 대신 각 상태를 어떤 공개 증거/신규 시험으로 분리 검증하는지 명시한다.

| 경계 상태 | 입력과 독립 측정(R) | 이용할 자료/미확인 |
|---|---|---|
| 실제 제품 단면 | 물질좌표 s [mm], 장·단축 A,B [mm], 위상 φ [rad], 또는 전체 경계점; CMM/원형도 트레이스와 교정성적서 | D1 직경값; D2 원형도 및 회전 프로브; 절대 타원 표준 not found |
| 설치/중심 이동 | X,Y [mm], 광축·주사축·제품축; 독립 지그와 격자 위치/각도, 기준 핀 | D2 중심 운동 복원 참고; 레이저 위치 교정맵 원시파일 not found |
| 광학 빔 | 빔 프로파일·파장·유효 측정창·깊이; 교정된 위치 스테이지와 광파워/빔 프로파일러, 제조사 허용 절차 | ISO 11146-1 적용 범위; 제품 외경 raw calibration not found |
| 이송과 회전 | v [mm/s], ω [rad/s], 공통 시계의 엔코더 위치와 위상 | D2는 펄스/회전 자료; 독립 광학 동기화 이력 not found |
| 검사계획 | 원시 주사 및 출력 시각, 평균/최대/최소 모드, 누락 원인, 표본 개수 | D3는 정적 수학, D4는 교정 후 날짜별 확인; 레이저 주사-보고 쌍 not found |
| 센서 상태 | 편향·스케일·정렬·오염·교정 버전·정비 상태 | D4 교정 관리; 정비 인과효과·수리 시간 not found |
| 라인 상태 | 검사기 및 가공기 사용 불가 구간, 우회·버퍼·실제 생산량 | 결합 공개 데이터 not found |

참조 URL: D1 https://www.bipm.org/kcdb/comparison?id=595 ; D2 https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ ; D3 https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; D4 https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm ; ISO 빔 폭 https://www.iso.org/standard/77769.html . ISO 2971:2013은 담배/필터봉의 광학 직경·타원도 표준으로 일반 금속 봉재의 직접 인증 규격은 아니다(https://www.iso.org/standard/54738.html). ISO 12181-1 원형도(https://www.iso.org/standard/53620.html)와 측정불확도 GUM(https://doi.org/10.59161/JCGM100-2008E)을 서로 다른 측정량 및 검증에 적용한다.

### 3.1 형상과 관측의 인터페이스(R; 수식은 직접 유도)

타원 전체 장·단축 $A\ge B>0$ [mm], 장축의 단면 위상 $\phi$ [rad], 센서의 폭 측정 방향 $\theta$ [rad]를 정의한다.

$$
w_{\rm true}(\theta)=\sqrt{A^2\cos^2(\theta-\phi)+B^2\sin^2(\theta-\phi)},\qquad
D_{\rm area}=\sqrt{AB}.
$$

$w_{\rm true},D_{\rm area}$ [mm]. 첫째는 단면의 두 지지선 사이 거리, 둘째는 동일 면적의 원 직경이다. 절대 타원도 $A-B$ [mm]는 이상 타원에 한정한다. 방향별 실제 폭을 센서가 보고한 직경이나 면적 등가 직경으로 덮어쓰지 않는다. 표준 원리의 배경 https://www.iso.org/standard/54738.html ; https://www.coresta.org/sites/default/files/technical_documents/main/Guide-No10-Diameter-Measurement-TobProd-FitlerRods_March20.pdf .

자세 변화가 있는 국소 직선 프리즘에서 측정 광선 $\mathbf k$, 소재축 $\mathbf u$, 센서 주사축 $\mathbf n$은 단위벡터라고 하자. $\mathbf m=(\mathbf k\times\mathbf u)/\|\mathbf k\times\mathbf u\|$이고 $\mathbf m\cdot\mathbf n\ne0$인 경우 $w_{\rm geom}=w_{\rm true}(\mathbf m)/|\mathbf m\cdot\mathbf n|$ [mm]. $\mathbf k\parallel\mathbf u$, 유한 끝단, 큰 기울기·만곡 등은 별도 판정한다. 원형 원통의 특수한 주사면 내 기울기에서만 $D/\cos\gamma$ [mm]로 축약한다. 이상 투영은 단면 평행이동에 불변이지만 실제 센서 위치오차는 별개다. 이 기하를 D3 합성 참조 피팅 및 D2 반경 프로파일 파생 폭으로 시험하며 이들이 직접 광학 측정값인 것처럼 표현하지 않는다.

각도/시간 입력의 독립 검증(R): $s_{i+1}=s_i+v_i\Delta t_i$, $\phi_{i+1}=\phi_i+\omega_i\Delta t_i$, $\Delta t_i$ [s]. 원시 샘플 $n\ge2$의 실측 샘플율 $f_s=(n-1)/(t_n-t_1)$ [Hz]; 일정 속도에서 공간 샘플 간격 $\Delta s=|v|/f_s$ [mm]. 명목 샘플율과 보고율, 누락률을 분리한다. 타원 방향 폭은 회전주기마다 두 번 반복되므로 저차 조화 근사에서 회전 기본주파수의 두 배를 측정한다. 타원도가 크거나 비타원이면 고차 성분까지 검증한다. 공정 틱 내 광학 데이터는 별도 시간축 및 집계창으로 재생한다.

빔 기하의 독립 시험(R): 측정 깊이 z마다 빔 단면의 강도 $I_z(x)$ [동일 강도 단위] 및 교정된 x [mm]를 기록한다. $\bar x_z=\int xI_z(x)dx/\int I_z(x)dx$ 및 $D_{4\sigma,z}=4\sqrt{\int(x-\bar x_z)^2 I_z(x)dx/\int I_z(x)dx}$ [mm]. 중심의 깊이 변화로 광축 방향, 폭의 깊이 변화를 발산/유효 영역 검토에 사용한다. ISO 11146-1의 빔 폭 측정량에 관한 근거: https://www.iso.org/standard/77769.html . 빔 폭과 실제 계측 폭의 상관식은 독립 캘리브레이션 없이는 not found. 레이저 주사 자체의 위치-시간 맵은 알려진 핀 에지와 공통 시계로 검사하고, 순수 광학 빔과 신호 에지 임계값을 구별한다.

### 3.2 계측 및 검사 계획의 최소 방정식(R)

$$
z_i=(1+g)w_{{\rm geom},i}+b+p(X_i,Y_i,w_i)+\beta(T_i-T_0)+e_{{\rm dyn},i}+\epsilon_i,
$$
$$
\hat y_k=Q_q\!\left(\frac{\sum_{i\in I_k}a_i z_i}{\sum_{i\in I_k}a_i}\right),\qquad Q_q(x)=q\,\operatorname{round}(x/q).
$$

$z_i,\hat y_k$ [mm]는 유효 원시 폭과 예측 보고값. $g$ 무차원 잔여 스케일 오차, $b,p,e_{\rm dyn},\epsilon$ [mm], $\beta$ [mm/K], $T_i-T_0$ [K], $a_i$ [무차원]는 유효 샘플 가중치, $I_k$는 보고창, $q$ [mm]는 표시 양자화 간격. $\sum a_i=0$이면 invalid. 제품 팽창은 실제 형상 상태에서 별도 계산한다. 액막이나 투광률 저하는 계측 상태/제품 상태를 구분해 별도 항 또는 invalid로 처리한다. 장비의 관측/정비를 바꿨더라도 독립 참값은 고정한다. 모델은 GUM 측정모델의 원칙(https://doi.org/10.59161/JCGM100-2008E)과 D4의 선형 교정 구조(https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm)를 이용한 제안이지 검증된 범용 레이저 계수 세트가 아니다.

변화가 빠른 스캐닝 사례에서는 두 에지의 시간이 동일하지 않다. 일정 주사속도 $v_{\rm scan}$ [mm/s], 중심의 주사 방향 속도 $u_x$ [mm/s], 주사 중 일정 폭 w를 가정하면 $w_{\rm app}=w v_{\rm scan}/(v_{\rm scan}-u_x)$ [mm]이다(교차 시각식 직접 유도; $v_{\rm scan}>u_x$인 해당 방향). 이 값은 동시 영상 에지 관측에 그대로 적용할 수 없다. 기존 기하식에서 계산한 오차를 $e_{\rm dyn}$에 다시 더하지 않는다. 속도/가속도·광학 footprint·회전·샘플링을 함께 바꾼 독립 실험 원시자료: not found.

교정 계수의 구분(R): 다수의 독립 참조 직경 $d_j$와 관측 $m_{jr}$로 $m_{jr}=a+b_L d_j+\epsilon_{jr}$를 적합한다. $a$ [mm], $b_L$ [무차원], 역교정 $\tilde d=(m-a)/b_L$ [mm]. 잔여 $g,b$는 역교정 적용 뒤의 계수이므로 동일 선형 오차를 중복 보정하지 않는다. NIST/SEMATECH의 선형성 실험 절차 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc452.htm . 참조 직경에도 불확도가 있으면 단순 OLS로 모든 입력 오차가 없다고 가정하는 것은 부적절할 수 있다. 불확도 모델과 공분산을 별도 저장한다: https://doi.org/10.59161/JCGM100-2008E .

## 4. (c) 공개 계수와 검증 조건: D4의 실제 후속 점검 데이터

### 4.1 NIST LINEWID.DAT — 초기 교정과 이후 관측의 분리

Carroll Croarkin, NIST/SEMATECH Engineering Statistics Handbook, Measurement Process Characterization, 2003판 계열 §2.3.7, §2.3.7.1 사례. 공개 원문과 원자료:
- https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc37.htm
- https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm
- https://www.itl.nist.gov/div898/handbook/datasets/LINEWID.DAT
- https://www.itl.nist.gov/div898/handbook/datasets.htm

원자료 DAT는 실제 텍스트로 조회했다. 초기 교정의 10개 참조물 및 40개 관측에서 얻은 계수와 3개 점검 표준의 6일간 후속 읽기가 공개되어 있다. 이 사례는 광학 선폭(line width) 교정이지 레이저 마이크로미터로 이동 원통을 읽은 데이터가 아니다. 초기 40개 관측 원자료 전체를 이번 조사에서 재적합한 것은 아니며 후속 파일을 이용한다. NIST 저작권 고지 https://www.nist.gov/copyrights-disclaimers ; 데이터 자체의 별도 라이선스 not found. 원문의 R/Dataplot 재현 절차는 링크되어 있으나 본 조사에서 스크립트를 실행하지 않았다(R 스크립트 직접 조회 캐시 오류). 수치의 증거 수준 P/C는 해당 계측 절차에만 적용한다.

초기 교정식 $Y=a+b_L X+\epsilon$, 선폭 X,Y [µm], 공개 계수 $a=0.2357$ µm, $b_L=0.9870$ 무차원, 잔차 표준편차 $s=0.06203$ µm, 자유도 $38$. 원문 §2.3.7.1. 이 값으로 초기 교정 이후의 관측을 수정한다.

$$
\widehat X_{jd}=(Y_{jd}-a)/b_L,\quad W_{jd}=X_j^*-\widehat X_{jd},\quad
L=\frac{s}{b_L}t_{1-\alpha/(2m),\,\nu}.
$$

$j$는 점검 기준물, $d$는 날짜, $X_j^*$ [µm]는 알려진 기준 선폭, $Y_{jd}$ [µm]는 원시 읽기, $W_{jd}$ [µm]는 부호를 참조-보정 관측으로 정한 잔차, $m=3$, $\alpha=0.05$, $\nu=38$, $t$ 분위수는 무차원. 원문 방식의 $t\simeq2.497575$를 적용하면 $L\simeq0.157$ µm(R 산술). 이는 해당 선폭 교정 프로세스의 통제경계이지 제품 도면 공차 또는 레이저 직경 오차 허용량이 아니다. 출처: https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc37.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm .

원자료의 18개 관측을 날짜×기준물로 배열(단위 µm):

| day | $X_1^*=0.76$의 $Y$ | $X_2^*=3.29$의 $Y$ | $X_3^*=8.89$의 $Y$ |
|---|---:|---:|---:|
| 1 | 1.12 | 3.49 | 9.11 |
| 2 | 0.99 | 3.53 | 8.89 |
| 3 | 1.05 | 3.46 | 9.02 |
| 4 | 0.76 | 3.75 | 9.30 |
| 5 | 0.96 | 3.53 | 9.05 |
| 6 | 1.03 | 3.52 | 9.02 |

표 출처: https://www.itl.nist.gov/div898/handbook/datasets/LINEWID.DAT ; 설명 https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm . 초기 계수로 예측하는 원시 읽기는 각각 $0.98582,3.48293,9.01013$ µm(본 보고서 계산). Day 4 보정 잔차 W는 각각 약 +0.229, −0.271, −0.294 µm(동일 식 직접 계산). 세 점 모두 ±0.157 µm 경계를 넘는다. 나머지 날짜는 원문 사례의 통제경계 내부다. 4일차 이상을 소프트웨어가 그대로 재현하도록 하고, 이 날의 자료를 학습에 넣어 경계를 완화하지 않는다.

알려진 결함/한계: 관측값이 이상인 원인(영점, 오염, 열, 교정 작업, 운영자 등), 실제 장비의 정비 여부·시간, 독립 참조물의 개별 확장불확도·원시 광학 이미지·분초 시각은 not found. 즉 day 4는 관측된 계측 관리 이상이지 특정 정비 원인의 라벨이 아니다. 이 사례를 우리 레이저 장비의 $g,b,\epsilon$ 계수로 복사하면 안 된다. 의미는 **교정과 이후 관측의 분리 및 복수 참조를 통한 이상 탐지**의 재현이다.

### 4.2 새 장비 후보의 공개 사양과 범위 — M, P와 구별

Marposs, Bench Top Laser Micrometer, WIRELAB 시리즈 https://www.marposs.com/eng/product/bench-top-laser-micrometer . 제조사 모델별 페이지의 사양(열람 시점 기준; 공개 raw calibration 아님):

| 모델 | 측정창 [mm] | 직경 범위 [mm] | 반복성 제조사 표기 [µm] |
|---|---|---|---|
| WIRELAB XY13 | 13×13 | 0.03–10 | 최대 ±0.03 수준 |
| WIRELAB XY35 | 35×35 | 0.2–32 | 최대 ±0.2 수준 |
| WIRELAB SUPER XY13 | 4×4 | 0.02–1.5 또는 0.05–3 구성 | 최대 ±0.02 수준 |

출처: 동일 제조사 페이지의 모델 설명. SUPER 계열은 회전 각도와 PC 연결 등 시험에 활용할 기능을 안내한다. 다만 제조사 페이지의 상단 요약 직경 범위와 일부 모델별 하한 표현에 차이가 있어, 구매/실험 전에 개별 최신 사양서를 확인한다. 위 반복성의 포함인자, 평균수, 해당 속도 및 실제 참조 U, 다운로드 가능한 원시 PC 측정파일, 데이터 재배포 라이선스: **not found**. 이 자료는 특정 벤치 장비의 적용 후보 범위를 고르는 용도이며 M 등급, moving stock의 연속 이송속도 보증치나 확률오차 표준편차가 아니다.

직접 레이저 주사 장비의 상세 사양은 이미 T104 일반 보고서가 조사했다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T104/webgpt.md). 그 사양과 위의 벤치 장비 반복성을 합쳐 새로운 가상 장비의 오차 분포를 만들지 않는다.

### 4.3 계수 채택/보류 표

| 계수 | 확인한 수치/측정조건 | 우리 계측 모델의 채택 |
|---|---|---|
| 선형 교정 $a,b_L,s$ | D4의 0.2357 µm, 0.9870, 0.06203 µm; 40회 초기 선폭 교정의 사례 | 해당 fixture 재현용만; 레이저 전용 금지 |
| 기하 피팅 수치 참조 | D3 합성 치수 1–500 mm 범위, 다음 절 참조 | 피팅 소프트웨어 테스트만 |
| 원형도/조화 성분 | D2에서 보고된 두 회전체 RONt와 실제 다중 프로브 측정 | 회전 형상/운동 분리 후보; 장비 스케일 아님 |
| 레이저 반복성 사양 | 위 Marposs 모델별 명시값 | 제조사 사양 필드만; 확률모델 계수 not found |
| 광학 위치 잔차 p(X,Y,w), 빔 에지 계수 | 다른 장비에 대한 이식 가능한 독립 원시 교정 범위 not found | 선택한 장비와 교정 핀으로 신규 식별 |
| 온도/표면/창 오염 계수 β, 드리프트율·상관시간 | 독립 raw 및 개입 데이터 not found | 미식별로 저장; 시나리오 가정과 관측값 분리 |
| 동적 적용 한계 | 이송·회전·기울기·샘플링을 결합한 독립 검증 범위 not found | 검증된 구간 밖은 out_of_envelope/invalid |

출처: https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm ; https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ ; https://www.ptb.de/empir2020/fileadmin/documents/empir-2020/Met4Wind/Aalto_ROMES.pdf ; https://www.marposs.com/eng/product/bench-top-laser-micrometer . 기하가 비볼록·끝단·급격한 테이퍼이거나 빔이 불투명 그림자를 형성하지 않는 조건, 장비가 유효한 측정창 밖, 샘플링 대역 밖, 기준물 교정 범위를 외삽하는 조건은 축약 모델의 별도 실패 플래그로 분류한다(R). 실험 없이는 특정 속도 수치가 물리적 보증 상한이라고 판정하지 않는다.

## 5. 소프트웨어/재현 패키지 및 벤치마크

### 5.1 D3 — NIST Algorithm Testing Practice Data

NIST Sensor Science Division, Dimensional Metrology, Algorithm Testing 페이지: https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing . Rosenfeld (1995), NISTIR 5722, NIST algorithm testing 관련 기초 보고서, https://doi.org/10.6028/NIST.IR.5722 . 참고 표준 ASME B89.4.10-2000 및 2002년 관련 정정/제한 조건은 NIST의 테스트 설명을 따른다.

취득: Algorithm Testing 페이지의 Practice Data 다운로드, 데이터 파일과 참조 해를 한 쌍으로 읽는다. 원자료 포맷 설명: https://www.nist.gov/system/files/documents/pml/div683/grp01/instructionsfornist-l2-reference-pairs.pdf . 문서의 공개 텍스트는 확인했지만 페이지 이미지 조회 실패 및 ZIP 미다운로드. 크기 240개 합성 데이터/참조 피팅쌍; 각 데이터 최대 500점, 합성 치수 범위 1–500 mm, 위치 범위 최대 1000 mm, 입력은 소수점 이하 다섯 자리. 참조해는 고정밀 계산에 의해 생성되었고 해당 합성 입력에 대한 거리 불확도(포함인자 2)는 10⁻¹⁴ m보다 훨씬 작고 각도 불확도는 10⁻¹⁵ rad보다 훨씬 작다고 지침이 설명한다. 이 수치를 실제 좌표 측정기나 광학 계측기의 정확도로 해석하지 않는다. ZIP의 바이트와 버전별 manifest는 not found. NIST 이용 조건 https://www.nist.gov/copyrights-disclaimers ; 개별 아카이브의 별도 라이선스 고지는 등록 시 확인.

원자료 위치/형식: .ds의 첫 행은 점 수, 이후 x,y,z 좌표; 원/원통 참조 .fit은 중심 또는 축 위 점, 방향 단위벡터와 직경의 7수 구조(지침에서 종류별 확인). 원/원통 직경은 반경이 아니다. 2D 원의 측정평면이 반드시 xy평면이라고 가정하지 않는다. 3D 원은 참조 피팅 정의에 따라 적합평면으로 투영하여 원을 맞추므로, 다른 3차원 목적함수로 계산한 결과를 동일 기준과 비교하면 안 된다. 부분적으로 주어진 표면점으로 전체 볼록껍질의 실제 폭을 얻었다고 주장하지 않는다.

우리 구현에 적용할 지표(R):

$$
e_D=1000(D_{\rm calc}-D_{\rm ref}),\quad
e_\alpha=\arccos(\operatorname{clip}(|\mathbf u_{\rm calc}\cdot\mathbf u_{\rm ref}|,0,1)).
$$

$e_D$ [µm], D [mm], $e_\alpha$ [rad], $\mathbf u$는 정규화한 축 벡터. 축 방향 부호 ±는 동일한 축을 나타낼 수 있다. 원통 축의 특정 점 표현은 임의이므로 축 위 점 좌표의 3축 단순 차가 아니라 동일한 기준평면에서의 축 위치 차 또는 적절한 선간 거리 및 각도를 비교한다. 최소제곱과 최소영역/Chebyshev 등의 목적함수는 서로 다른 연산자다. 표준과 알고리즘 유형의 비교 참고: https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; https://jsss.copernicus.org/articles/10/289/2021/ .

권고: 지원하는 원/원통 유형 전부를 기준 단위, 점 순열, 좌표 변환 및 퇴화 조건별로 검증한다. 단, 참조쌍은 학습 데이터가 아니며 동일한 참조를 열어보고 작성한 회귀는 신규 블라인드 평가가 아니다. 벤치마크 파일을 실제 내려받은 이후 ID 목록을 고정하고, 기하 피팅에 대한 수치 허용오차와 알고리즘 타입을 선언한다. 레이저 측정 기하를 위한 합성 단면으로 변환할 때 새로운 데이터가 합성이라는 라벨을 보존한다. 240개 모두 통과 여부: **not found / 미실행**. NIST 인증으로 표기하지 않는다.

### 5.2 D5 — 다방향 카메라 방식, 공개 재현 설계 후보

A. L. Petsiuk, J. M. Pearce (2021), Open Source 3-D Filament Diameter Sensor for Recycling, J. Manufacturing Science and Engineering 143(10), 105001, https://doi.org/10.1115/1.4050762 ; 2020 공개 프리프린트 https://arxiv.org/pdf/2012.00191 ; 연구의 OSF 링크 https://osf.io/qdvu8 .

취득: 프리프린트의 표 및 그림, OSF 프로젝트의 코드/설계 파일을 확인하는 경로. 이번 조사에서는 OSF 접근이 실패(403 등)했으므로 실제 첨부파일의 라이선스, 데이터 행수, 버전, 소프트웨어 실행 결과: not found. 논문의 제목에 open source가 있어도 실제 코드와 CAD의 라이선스를 열어보기 전에는 우리 제품에 복제 가능한 것으로 승인하지 않는다.

논문의 Table 1(인쇄 p.5 부근)은 카메라·미러 등 부품 목록, 인접 본문은 MicroPython 및 Python 후처리 구조를 설명한다. Fig. 11은 카메라 스케일/물체 거리 관계 및 보정, Figs. 12–13은 감긴 필라멘트 측정의 다방향 관측, Fig. 14는 다른 측정 방식과의 분포 비교, Fig. 15는 타원도 사례다. 출처: https://arxiv.org/pdf/2012.00191 . 이미지로 확인한 페이지가 있으나 OSF raw 재현은 못했다. 그림의 샘플 인덱스 축은 실제 독립 반복수 또는 동기 시각 파일의 행수를 뜻하지 않는다.

**계측량과 계수 해석:** 픽셀 폭 d [px]에 대해 선형 스케일 s [mm/px]를 사용하면 D=ds [mm]이다. 반대로 픽셀 밀도 z [px/mm]를 쓰면 D=d/z. 본문에서 스케일/거리 관계의 표현과 단위가 다를 수 있으므로 상호 역수라는 조건을 명시해 구현한다(R). 카메라와 물체 거리의 변화에 따라 스케일을 보정하는 실험은 실제 위치 편향의 원인을 보여주는 사례지만 레이저 주사속도 보정과 같은 항은 아니다.

논문은 명목 3.0 mm/1.75 mm 등 필라멘트 제품 및 디지털 캘리퍼 비교를 다룬다. Fig. 14 비교에 사용된 Mitutoyo 500-196-30의 표시 분해능 0.01 mm(10 µm)는 확장불확도가 아니며, 논문에 언급한 ±0.05 mm 제품 치수 허용량은 센서의 계량학적 U가 아니다. 원문 그림/본문 참조: https://arxiv.org/pdf/2012.00191 . 색/표면 반사, 물체의 카메라 거리, 실제 지그 제약과 검사 방식 차이를 고려해야 하며 일부 재료에서는 인쇄 시험이 완료되지 않았다(원문 사례). 절대 직경 독립 성적서, 시간 정합된 3축 폭의 raw, 각도별 타원 표준 및 참조 U: not found.

재사용 판단: 이동 소재에서 둘 이상의 방향을 관측하는 설계, 영상과 제품 공간 위치의 연계 구조, 표시량과 오프라인 측정 비교의 실험 설계에 유용. 직접 스캔형 레이저 마이크로미터 오차모델의 검증 자료로 승격하지 않는다. 공개 논문 본문은 출처 표시하여 참고하고 코드 파일은 라이선스 확인 후 별도 도입 심사를 한다.

### 5.3 S1 — FilamentDiameterSensor, 공개 코드의 라이선스 공백

https://github.com/scottlawsonbc/FilamentDiameterSensor . README의 학생 설계 프로젝트(ENPH459), 두 레이저 다이오드 및 광센서 배열에 관한 설계와 shadow-simulator, firmware, PCB 설계, MATLAB/SolidWorks 등의 자료를 제공한다. 연도·정식 릴리스·다운로드 크기는 not found. 취득은 공개 저장소에서 소스 탐색 또는 Git 복제, 실제 활용 시 고정 commit 및 파일별 이용 조건을 확인한다. 루트에서 명시 LICENSE를 확인하지 못했다. GitHub의 라이선스 설명 https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository 에 따라 공개 열람 가능성만으로 복제·배포의 일반 허락을 전제하지 않는다.

README의 MCU 표기 STM32F4/F3가 일관되지 않은 부분도 있어 실제 보드/펌웨어 버전을 일치시켜야 한다. 독립 교정 참조 및 성능 불확도, 실제 원시 교정 시간 이력, 버그 재현 여부: not found. 성능 개선 자체 보고가 계량기관 검증을 대체하지 않는다.

재사용 판단: 구조를 참고할 후보이며 오픈소스 의존성으로 확정하지 않는다. 시뮬레이션용 광학 shadow fixture의 개념을 독자 구현하고, 프로젝트 코드의 복사·수정·배포는 라이선스 확보 전 금지하는 것이 좋다(R).

### 5.4 S2 — Shapely: 허용 가능한 기하 보조 라이브러리

프로젝트 https://github.com/shapely/shapely ; 문서 https://shapely.readthedocs.io/en/stable/ . BSD 3-Clause 라이선스의 Python 기하 처리 라이브러리이며, 의존하는 GEOS 등의 라이선스·배포 형태는 별도로 확인한다. 설치 예는 pip install shapely. 특정 버전의 wheel 바이트, 모든 알려진 버그 검토 결과: not found. 버전·플랫폼을 고정한 후 채택한다.

활용(R): 독립 경계점 프로파일에 대해 convex_hull을 구하고 꼭짓점의 주사축 내적의 max-min을 계산한다. 원래 형상과 볼록껍질을 모두 보존한다. 2차원 기하의 폭에 대한 단위/좌표 변환 및 회전 불변성 시험을 수행한다. 내적을 별도로 계산해야 하며 라이브러리가 임의 각도의 지지 폭, 실제 광학계, 보정계수 또는 불확도까지 직접 계산한다고 주장하지 않는다. 한정된 표본점과 비볼록 형상의 정보 손실, 퇴화 경계·수치 정밀도는 우리 테스트에서 처리해야 한다. D3 참조쌍과 D2 실제 프로파일을 입력으로 이용 가능하나 D3의 부분 표면 포인트를 완전한 물체 단면으로 간주하면 안 된다.

### 5.5 B1 — TraCIM: 공개 대회 대신 독립적인 계산 검증 서비스

Hutzschenreuter, Müller, Loewe, Klobucar 외 관련 TraCIM 연구 (2021), Journal of Sensors and Sensor Systems 10, 289–295, https://doi.org/10.5194/jsss-10-289-2021 ; https://jsss.copernicus.org/articles/10/289/2021/ . 논문은 2015년부터 제공된 Gauss/Chebyshev 계열 기하 피팅 시험, 당시 21개국에서 90건 이상의 인증 등 서비스 이용 사례를 보고한다. 이것은 논문 발행 당시 보고치이며 현재 운영 규모나 우리 제품의 인증을 뜻하지 않는다.

획득 방법: TraCIM 시험 서비스의 계정·시험 주문·데이터 생성 및 결과 제출 절차를 이용하고, 대상 유형의 테스트 설명을 확인한다. 관련 사용자 문서 링크(논문 참고문헌): https://tracim.ptb.de/tracim/resources/downloads/ptb_math_gauss/ptb_math_gauss_manual.pdf ; https://tracim.ptb.de/tracim/resources/downloads/ptbwhz_math_chebyshev/ptbwhz_math_chebyshev_manual.pdf . 본 조사에서 실제 시험 주문 또는 실행은 하지 않았다. 구체적인 현재 가격, 다운로드되는 시험별 인스턴스 개수, 시험 파일의 별도 재배포 라이선스: not found. 논문 CC BY 4.0이 모든 서비스 결과의 자유 재배포를 허락한다는 뜻은 아니다.

검증 가능한 것은 기하 소프트웨어가 선언된 참조 계산을 정확히 수행하는지다. 실물 레이저 마이크로미터의 광학 정밀도, 속도별 보정 및 정비 효과는 별도의 물리 시험이 필요하다. BIPM 비교, NIST practice data, TraCIM을 인위적인 통합 순위표로 만들지 않는다. 직접 외경 레이저 계측과 개입 라벨을 모두 가진 공개 경쟁 데이터셋, 공인 대회 평가 규칙 및 순위: **not found**.

## 6. (e) 사전 등록하는 홀드아웃 — 관측량과 판정 계약

이미 조회한 공개 결과로 회귀 테스트를 만들 수 있지만 현재의 연구가 신규 블라인드 시험을 완료했다는 주장은 하지 않는다. 다음은 실행 가능한 공개 회귀와 신규 실측 검증을 분리한 판정 구조(R).

### 6.1 H0 — 기하와 자료 변환: 합성 및 계산 검증

NIST D3의 .ds/.fit 쌍을 그대로 사용하여 단위와 형상 연산자를 고정한다. 추가로 본 연구가 설정하는 합성 타원 A=10.2 mm, B=9.8 mm, φ=0 rad를 입력하면 예상 폭은 θ=0에서 10.2 mm, θ=π/2에서 9.8 mm, θ=π/4에서 $\sqrt{(10.2^2+9.8^2)/2}\simeq10.002$ mm, 면적 등가 직경 $\sqrt{99.96}\simeq9.998$ mm. 이 수치는 수학적 정답이지 공개 실험 결과가 아니다. 동일 타원을 두 방향만 관측하고 위상이 미지인 일반 상황에서 A,B,φ를 유일하게 식별할 수 있다고 가정하지 않는다.

합성 시험 오차는 폭/직경 [µm], 각도 [rad]. 허용차는 코드의 수치 오차 예산에서 사전 결정한다. 예를 들어 double precision 기반 간단한 타원 해석식의 구현 비교에 10⁻⁶ µm 절대 허용오차를 사전 선택하는 것은 가능하나(본 연구의 제안), 피팅 데이터의 목적함수·조건수·참조해의 단위 및 해석식과 다각형 근사의 오차를 고려하여 별도 설정한다. 이를 센서 정확도 요구로 사용하지 않는다. D3: https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing .

### 6.2 H1 — 실제 회전체 자료의 참조 분리 및 공개 holdout replay

D2의 TK1의 별도 반복 자료로 프로브 부호·위상·푸리에 복원 방식을 결정한 후 해당 모델과 설정을 고정한다. TK2 threeprobe 자료를 묶음 단위 holdout으로 설정한다. TK2의 Talyrond 참조는 평가 단계의 별도 파일로 사용한다. TK3–5의 참조만으로도 형상 투영 및 샘플 다운샘플링을 시험할 수 있으나 다중 프로브 관측이 없는 경우 동적 계측 비교를 주장하지 않는다. 동일 물체의 인접 회전을 섞어 train/test로 분리하지 않는다. 테이프 상태는 독립 개입 군으로 유지한다. 공개 집계 결과 일부를 본 보고서에서 읽었으므로 이 split은 공개 데이터 재생에 대한 권고이지 신규 이중 맹검이 아니다.

입력 이력: 원시 엔코더 펄스 p, 파일 내 회전 번호 r, 명목 각도 $\phi=2\pi p/2500$ [rad](회전별 p 인덱스를 실제 포맷으로 확인). 반경/중심 운동 프로브 원시값, 프로브 위치, 독립 참조 프로파일, 필터 설정, 결측 및 개입 태그. 실제 시간 시각이 확보되지 않으면 각도축에서 비교한다. 임의로 $f_{\rm rot}=1$ Hz를 놓고 시간축 테스트를 만들 수 있으나 그 때 $t=(r+p/2500)/f_{\rm rot}$ [s]는 합성 시각이며 실측 회전속도가 아니다. 실제 레이저 보고값은 입력/정답에 포함되지 않는다.

예측 관측량: 복원한 반경 프로파일 [µm], 중심 운동 [µm], 지정 필터 후 RONt [µm], 절대 기준 반경이 없으면 조건부 지지 폭 [µm 차이] 또는 형상 조화성분. 기준과 동일한 필터·각도 원점·위상 정합 규칙을 고정한다. 평가 전에 사용하는 물체군·주파수 제외 규칙을 잠근다. 알려진 참조 장비의 불확도 예산이 없으므로 실측 정확도를 통과시키는 수치 허용차는 not found. 보고서의 Fig. 2 수치가 이미 알려져 있어 그 차이로 새로운 합격선을 정하지 않는다. 예를 들어 1 µm의 수치적 회귀 목표를 연구용으로 설정할 수는 있으나 독립 U가 없으면 계량학적 합격은 pending이다. 데이터 출처 https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ ; https://doi.org/10.5281/zenodo.7004548 ; https://www.ptb.de/empir2020/fileadmin/documents/empir-2020/Met4Wind/Aalto_ROMES.pdf .

### 6.3 H2 — 실제 계측기 교정 후 관측 공개 replay (D4)

**이 보고서에서 가장 직접적으로 재사용할 수 있는 계측오차 평가의 공개 fixture.**

입력 이력: 초기 고정 교정 계수 $a,b_L,s,\nu$, 점검용 참조 선폭 0.76, 3.29, 8.89 µm, 6개 날짜(각 날짜에 기준물 3개), 교정 버전 고정. 세 참조의 값은 독립적인 주어진 입력이며 후속 관측값을 파라미터 적합에 쓰지 않는다. 실제 날짜 내 주사 시각 또는 측정 시간은 not found. 시뮬레이션 tick에 등간격으로 배치하는 것은 합성 스케줄로만 허용한다.

예측 관측: 초기 교정식의 원시 읽기와 보정 결과, 표준별 통제 잔차 W. 오차 단위 µm, 분모 18개 유효 관측 또는 날짜별 3개. 원문이 정의한 ±0.157 µm의 경계(반올림)와 day4 전체 경계 초과를 기대 결과로 고정한다. 독립적인 실제 측정으로 주어진 후속 18값을 오차 원장에 사용한다. 초기 교정과 후속의 분리가 물리적 증거이며 단순 합성 오라클과 다르다. 위 §4.1의 계산은 이미 자료를 확인하고 작성한 것이므로 이 보고서에서 새로 실행한 블라인드 성능 점수가 아니다.

합격 조건(R): 코드가 원문 보정식·동일 단위·동일 경계 판정을 재현하는가. 계측 오류의 구체적 원인·정비 효과·실제 레이저 외경 정확도는 검증하지 못한다. 출처: https://www.itl.nist.gov/div898/handbook/datasets/LINEWID.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm .

### 6.4 H3 — 아직 존재하지 않는 목표 데이터: 실제 움직이는 레이저 외경의 봉인 실험

다음은 신규 데이터 취득 프로토콜이며 공개 데이터로 이미 실행한 결과가 아니다. 실제 장비의 지원 범위, 안전한 지그, 물체 길이, 속도·각도 제한을 먼저 확인하고, 설정 가능한 파라미터를 사전에 확정한다. 기본 원칙은 표준의 추적성, 측정불확도 및 판정 규칙: https://www.bipm.org/kcdb/comparison?id=595 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 .

**참조물 구성(R).** 교정 학습용과 별도의 시리얼을 가진 최소 한 개 원형 핀, 두 개 이상의 타원/비원형 시험물, 실제 생산 품목의 독립 교정 단면을 마련한다. 명목치만이 아니라 기준온도·실측 A,B 또는 전체 프로파일·기준 반경·각도 및 축 좌표·참조 U 및 k, 교정기관/일자/성적서 ID를 받는다. 비타원 표준은 전체 경계로 모델 한계를 시험한다. 실제 수량·공차·회전 각도와 이송 속도는 아래 수치를 사용하라는 장비 보증이 아니라 예시 프로토콜이다.

| 독립 run/구간 | 예시 입력 이력(실험 설정 목표, 측정값 아님) | 비교할 관측량 |
|---|---|---|
| R0 | 0–2 s: 홀드아웃 핀 정지, 중심, 0 rad/s | raw 및 보고 폭, 반복성, bias |
| R1 | 0–2 s: 동일 핀 중심; 2–4 s: 독립 지그로 X=+0.5 mm 이동 및 안정화; 4–6 s: 중심으로 복귀 | 위치 의존 잔차, 정착 시간, invalid |
| R2 | 0–2 s: 독립 교정 타원 정지; 2–6 s: 1 rev/s 목표 회전, 축 이송 0 | 각도별 참조 폭, 2차 이상 성분, 위상 지연 |
| R3 | 0–2 s: 정지; 2–6 s: 10 mm/s 목표 이송과 1 rev/s 목표 회전 | 공간-시간 정합 폭, 샘플링 왜곡, 동적 잔차 |
| R4 | R2/R3의 독립 반복, 원시와 별도의 8개 스캔 평균 모드(지원 시), 샘플 스킵 계획 | 보고 연산 정확도, 누락 및 검출 지연 |
| R5 | R0/R1 기준으로 계측기 점검·정렬/청소 개입, 전후 동일 홀드아웃 물체 및 동일 모드 | 개입 전후 잔차, 독립 참값 불변 여부, 점검·라인 차단 시간 |
| R6 | 다른 소재 lot의 실제 가공 공정 개입 전후, 동일 독립 측정 프로토콜 | 실제 형상과 수율 변화, 계측 오차 변화와 분리 |

R3에 필요한 이동 거리는 40 mm(위 가상 이력의 산술)이며 참조 형상은 그 전체 실제 측정 구간에서 확보한다. 시작/정지·교환·가속·안정화의 실제 이력을 엔코더 및 타임스탬프에 기록한다. 가속 중/교환 중 무효 표본을 양품으로 집계하지 않는다. 실제 시각·각도를 저장하고 모델 입력으로 사용한다. 물체 회전/이송 시험을 장비 사양 밖으로 무리하게 강행하지 않는다. 가상 입력과 실측의 경계가 불분명하면 validation status=pending.

**봉인 방법(R).** 물체 시리얼·교정일·운전 이력·검사 계획·개입 팔별로 split한다. 물체 형상 성적서는 모델 입력으로 제공하지만 장비의 실제 출력 관측, 독립 참조값을 이용해 계산한 평가 파일, 판정용 결과는 별도 담당자가 봉인한다. 훈련 중 홀드아웃 관측에 접근하지 않는다. 코드 SHA, 참조 파일 해시, 모델 파라미터와 보정 버전, 파라미터 불확도 및 타임스탬프 정의, 필터와 정합 규칙, 오차 단위, 판정 계약을 관측 열람 전에 고정한다.

### 6.5 오차 및 사전 허용차의 선택

동일 window의 독립 참조 폭 $w_k^*$ [mm], 실제 센서 보고값 $y_k^{\rm obs}$ [mm], 모델 예측 보고값 $\hat y_k$ [mm]를 구분한다.

$$
e_k^{\rm instrument}=1000(y_k^{\rm obs}-w_k^*),\qquad
r_k^{\rm model}=1000(\hat y_k-y_k^{\rm obs}).
$$

두 잔차 모두 [µm]이지만 의미가 다르다. n은 사전 규칙으로 유효하며 시간/공간/각도 정합된 독립 참조-관측 쌍 수다.

$$
{\rm Bias}=\frac{\sum_{k=1}^n r_k}{n},\quad
{\rm MAE}=\frac{\sum_{k=1}^n|r_k|}{n},\quad
{\rm RMSE}=\sqrt{\frac{\sum_{k=1}^n r_k^2}{n}},\quad
E_{\max}=\max_k |r_k|.
$$

모두 µm; 분모 n=0은 NA. 예정된 관측 수 $n_{\rm planned}$ 대비 유효율 $n/n_{\rm planned}$ (정합 성공률 포함)과 invalid 사유를 함께 보고한다. 연속 관측을 독립 실험 반복수로 취급하지 않으며 run/물체 단위 분석을 별도로 한다(R). 시간 축의 지연은 s, 방향 위상차는 rad, 놓친 결함의 수는 개수 및 실제 불량 기준 비율로 보고한다. JCGM 측정량·불확도 원칙 https://doi.org/10.59161/JCGM100-2008E .

허용차는 결과가 아니라 실제 제품 용도, 공차, 독립 참조 U, 오분류 손실에서 선택한다. 예시(가상): 제품의 허용 반폭이 10 µm라고 가정하고 모델에 반폭의 20%인 2 µm를 최대 오차 예산으로 배정한다. 이는 실제 제조 규격이나 문헌의 보증 숫자가 아니다. 사전 설정 예는 $E_{\max}\le2$ µm, RMSE≤1 µm, |Bias|≤0.5 µm이다. 이 예의 배분 자체가 제품별로 적절한지 의사결정 비용을 통해 먼저 검토한다. 불확도까지 보수적으로 고려하는 계약의 예는 $|r_k|+U_{\Delta,k}\le\tau$이다. $U_{\Delta,k}$ [µm]는 정의된 잔차에 관한 확장불확도, $\tau$ [µm]는 사전 모델 오차 예산. 상관이 있을 경우 공분산 포함. 측정불확도 예산이 허용량을 초과하면 실험/참조 체계를 변경해야 하며 결과를 보고 나서 합격 범위를 넓히지 않는다. 적합성 의사결정 근거: https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM100-2008E . H3 실제 오차·통과 결과·보정 계수 및 정비 소요시간: **not found / 미실행**.

## 7. 검사·보전의 labeled intervention 및 생산성 결합

D2에서 확인되는 것은 테이프에 의한 제품 표면 개입, D4는 교정 후 이상 관측, D5는 서로 다른 측정 방식의 실험 사례다. 이들은 설비 정비에 의한 센서 성능 복원 및 공장 생산성의 인과 관계를 직접 관측한 데이터가 아니다. 출처: https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm ; https://arxiv.org/pdf/2012.00191 .

우리 원장에는 다음 구분을 권고한다(R).

| 개입 코드 | 독립 참조의 소유권 | 필수 관측 및 제한 |
|---|---|---|
| sensor_check | 실제 형상 유지, 교정계수 미조정 | 참조 핀 결과와 확인 소요시간, day별 점검 이상 |
| sensor_adjust / align / clean | 실제 형상 유지, 센서 상태 변경 | 조정에 사용하지 않은 동일 핀/타원의 전후 잔차, 시작·종료·우회 가능 여부 |
| change_sampling | 실제 형상·센서 물리상태 유지 | raw 동일 입력을 서로 다른 보고 연산으로 재생, 검출 지연 및 invalid |
| stock_surface_change | 실제 단면 또는 광학 표면 변화 가능 | D2 테이프 레이블과 별도 참조, 정비 효과로 집계 금지 |
| tooling_maintenance | 실제 생산 형상 변화 가능, 센서 교정은 별도 | 독립 치수·수율·가공시간 및 정비 시간 |
| unknown | 개입에 의한 변화 미식별 | 참조가 없으면 미확정; D4 day4 이상 원인 추정 금지 |

같은 로트의 공통 외생 이력 또는 독립적으로 확인된 물체를 유지하여 기준/개입 실행을 짝짓고, 센서 개입과 가공설비 개입의 참값 변화를 구분한다. 예를 들어 점검 때문에 true good 수가 바뀌지 않지만 보고된 good 수가 바뀔 수 있다. 측정량 적합성 판정의 위험과 불확도: https://doi.org/10.59161/JCGM106-2012 .

검사·정비 평가량(R):

$$
Y_{\rm true}=\frac{N_{\rm true\ good}}{N_{\rm produced}},\qquad
{\rm FA}=\frac{N_{\rm true\ bad,\ accepted}}{N_{\rm true\ bad,\ audited}},\qquad
{\rm FR}=\frac{N_{\rm true\ good,\ rejected}}{N_{\rm true\ good,\ audited}}.
$$

분모는 독립 감사 표본 기준(첫째 수율은 생산 전체에서 참값을 확인할 수 있거나 명시적 표본 추정 절차를 사용한 경우). FA/FR 분자도 같은 감사 집합에 한정한다. 미검사·invalid는 별도로 집계하고 참값이 없으면 not found, 분모 0은 NA. 보고 합격률은 검사된 유효 관측을 분모로 하는 별도 지표다. 검사 표본의 선별·누락이 정책마다 다르면 공통 독립 감사 표본을 고정한다.

$$
T_{\rm blocked}=\left|\bigcup_j B_j\right|,\quad
A_{\rm line}=1-\frac{T_{\rm blocked}}{T_{\rm scheduled}},\quad
G_{\rm true}=\frac{N_{\rm true\ good}}{T_{\rm scheduled}}.
$$

$B_j$는 예정 생산 구간 안에서 실제 생산을 차단하는 시간 구간, $T$ [s], $A_{\rm line}$ 무차원, $G_{\rm true}$ [개/s]. 센서 다운타임이 라인 다운타임과 같다는 가정은 하지 않는다. 우회·버퍼로 생산 지속 시 별도로 기록하고, 중복 정지의 합집합을 사용한다. 경제적 비교는 센서의 지표 개선뿐 아니라 기준 대비 true good 처리량 및 생산 손실을 짝 비교한다. 실제 정비시간·다운타임 분포·가격·개입 확률·회복 생산량에 대한 이 공장용 공개 실측: **not found**.

## 8. 연구 라이브러리 등록·재현성 계약

다음은 파일 추가 전에 적용할 등록 절차(R)이다. 이 보고서 커밋은 이들 데이터셋을 저장소에 복사하거나 소프트웨어를 설치·실행하는 작업을 포함하지 않는다.

| 필드군 | 필수 내용 |
|---|---|
| 증거 ID/권한 | 원본 DOI/URL, 출처 기관·논문 저자·연도·venue, 라이선스 원문 및 버전, 실제 다운로드일, SHA-256, 파일 크기 |
| 원시 provenance | 파일 경로, 표/그림/페이지, 원본 열 이름·단위·자릿수, 추출 코드 버전, 결측 처리 |
| 측정량 | projected_width / point_pair_distance / fitted_diameter / roundness / beam_width / line_width 등을 별도 타입으로 저장 |
| 참조의 독립성 | artifact_id, certificate_id, reference_method, measured_position, calibration_temperature, reference_value, u/U/k, covariance 및 값이 없으면 not found |
| 관측 | sensor_id, sensor_version, scan_id, time_s, material_coordinate_mm, angle_rad, v_mm_s, ω_rad_s, raw/readout, aggregation window, valid, invalid reason |
| 개입 | intervention_id, type, 실제 시작·종료, sensor state version, product state version, blocked intervals |
| 데이터 분할 | holdout split by artifact/run/date, 봉인 해시, 참조 공개 여부, 사전 acceptance contract ID |
| 증거 상태 | metadata_verified → bytes_verified → replay_passed → independent_dynamic_validated 단계 및 범위. synthetic_verified는 실물 검증과 별도 |

D2 원자료·변환 파일 해시와 라이선스, D3 Practice ZIP, D5 OSF 권리·파일 매니페스트, S1 라이선스, B1 시험 결과를 우선 확인한다. 공개 표와 코드/원자료를 가져오는 권리가 반드시 같지 않다. 미확인 저작권 자료를 그대로 번들하지 말고 URL, 해시, 원문 위치와 자체 추출/변환 스크립트를 기록한다. 권리 참고: https://www.bipm.org/en/copyright ; https://www.nist.gov/copyrights-disclaimers ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository .

**판정:** D4는 읽을 수 있는 공개 raw 텍스트 및 초기 교정 공식이 있으므로 우선 재현 가능한 부분 검증 후보, D1은 표준참조 데이터/불확도 계산의 회귀 후보, D2/D3는 원자료 취득 후 코드 검증 후보, D5/S1은 라이선스와 파일 접근성이 미확인인 참고 후보, B1은 선택적 제3자 알고리즘 시험 후보이다. 어느 것도 단독으로 목표 장비 동적 물리정확도를 승인하지 않는다. 공개 벤치마크의 실제 다운로드·해시 검증·실행 통과 결과, 실제 H3 관측과 정비 효과: not found. 현재 권고 모델은 proposed이며 실제 장비 적용은 pending이다.

## 9. 최종 권고 — 공개 데이터·벤치마크 관점이 우리 사례에 바꾸는 것

| 우리 사례에 바꾸는 것 | 근거 및 원문 URL |
|---|---|
| 기준 핀 참조값·U·위치·시리얼·이상값 처리를 독립 자료형으로 관리 | APMP.L-K4, https://www.bipm.org/kcdb/comparison?id=595 ; Table 12 https://www.bipm.org/documents/20126/45451527/APMP.L-K4.pdf/0ad660b7-77f3-e5da-c64b-b2b01d9cf540 |
| 회전 중심 운동과 실제 비타원 형상을 분리하고 타원 근사 실패를 시험 | Aalto, https://doi.org/10.5281/zenodo.7004548 ; https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ ; https://doi.org/10.1016/j.ymssp.2020.106883 ; https://doi.org/10.1016/j.measurement.2020.108146 |
| 외경 측정량과 원형도/면적을 분리하고 빔 폭의 독립 계측량을 등록 | https://www.iso.org/standard/54738.html ; https://www.iso.org/standard/53620.html ; https://www.iso.org/standard/77769.html |
| 기하 피팅과 광학 오차 모델의 검증을 따로 수행 | NIST 240 참조쌍 https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; TraCIM https://doi.org/10.5194/jsss-10-289-2021 |
| 초기 교정과 이후 관측을 고정 분리하고 관리 이상을 재현 | NIST 선폭 DAT https://www.itl.nist.gov/div898/handbook/datasets/LINEWID.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm |
| 벤치 장비 사양은 모델별 envelope로만 저장, 실측 σ나 이동 속도 상한으로 환산 금지 | https://www.marposs.com/eng/product/bench-top-laser-micrometer ; https://doi.org/10.59161/JCGM100-2008E |
| CAD/코드 후보의 라이선스를 분리 검사하고 공개 여부와 오픈소스를 구별 | https://osf.io/qdvu8 ; https://doi.org/10.1115/1.4050762 ; https://github.com/scottlawsonbc/FilamentDiameterSensor ; https://github.com/shapely/shapely ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository |
| 독립 타원 표준·실제 레이저 출력·운동 이력으로 H3를 사전 등록; 기존 공개 자료를 완전 실측으로 승인하지 않음 | https://www.bipm.org/kcdb/comparison?id=595 ; https://doi.org/10.5281/zenodo.7004548 ; https://doi.org/10.59161/JCGM106-2012 ; 완전한 결합 데이터 not found |
| 센서 개입과 제품 개입, 정비 다운타임 및 참값 품질·보고 품질의 장부를 구분 | 테이프 사례 https://research.aalto.fi/en/datasets/roundness-measurement-dataset/ ; 교정 이상 https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc371.htm ; 적합성 위험 https://doi.org/10.59161/JCGM106-2012 ; 생산능력까지 결합된 공개 자료 not found |
