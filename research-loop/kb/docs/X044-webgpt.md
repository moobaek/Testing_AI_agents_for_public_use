---
id: X044-webgpt
question_id: X044
domain: semiconductor-processes
source: webgpt
title: 최종검사 합격품의 잠재 수명 불량
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #21 — 최종검사 합격률과 출하 이후 신뢰성을 분리해야 공정 선택의 장기 비용을 평가할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X044 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X044 연구보고서 — 조립 손상과 잠재 신뢰성: 전기검사 합격품의 조건부 수명 모델

조사일: 2026-11-28. 대상: 반도체 후공정(다이싱 → 다이 부착 → 와이어 본딩 → 몰딩 → 최종 전기검사 → 마킹·포장)과 출하 후 신뢰성. 조사 방식: 일반 웹 검색, 원논문 및 NASA 기술보고서의 공개 본문/표/그림, 표준 문서, NIST 통계 지침을 대조. 딥리서치 미사용.

## 0. 결론 및 판정

**최종 전기검사 PASS는 출하 시점의 관측 결과이지, 잠재 손상 0 또는 사용기간 고장확률 0이라는 뜻이 아니다.** 출하품에는 공정에서 생긴 잠재 손상 상태와 그 불확실성을 보존해야 한다. 신뢰성은 명시된 사용 환경과 시간에 대해 별도 계산한다.

직접적인 실험 근거가 있다. Ramesham (2012, SPIE Photonics West)의 CCGA 시험에서는 596회의 극한 열사이클까지 전기적 간헐 고장이 관측되지 않았음에도 CCGA1152의 코너 접합부에 뚜렷한 물리적 손상이 나타났다. Hodson 등 (2023, NASA/TM-20230014536)은 환경 시험 중 뚜렷한 전기적 고장이 없었지만 특정 와이어 본드의 피로 손상과 인장강도 저하를 확인했다. 두 사례는 검사에서 보이는 전기적 기능과 내부 구조 건전성을 구별해야 할 직접 근거이다. 다만 어느 사례도 특정 TAKT 출하품의 잠재 불량률을 제공하지 않는다.

- Ramesham 원문: https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf ; NASA 서지: https://ntrs.nasa.gov/citations/20130010581
- Hodson 등 원문(§7.3, Appendix C): https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf

**권장 최소 모델:** 공정 손상 벡터 + 전기검사 관측 모델 + 합격 조건부 Weibull 생존함수 + 고장기구별 가속계수 + 누적 노출량 + 검열자료 우도. 고장기구 간 상호작용이 중요한 경우 독립 경쟁위험 가정을 해제한다. 절대 수명은 재료·패키지·검사 조건이 일치하는 독립 실험이 있을 때만 채택한다. NIST의 경쟁위험/가속수명 지침: https://www.itl.nist.gov/div898/handbook/apr/section1/apr181.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm

판정 수준:

| 항목 | 판정 | 근거 |
|---|---|---|
| 전기 합격과 잠재 손상의 분리 | 확립된 실험적 근거; 즉시 상태모델에 반영 | https://ntrs.nasa.gov/citations/20130010581 ; https://ntrs.nasa.gov/citations/20230014536 |
| Weibull·검열우도·조건부 생존 | 확립된 통계적 도구; 분포 선택 자체는 검증 대상 | https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm |
| Coffin–Manson 계열 | 관행적이고 특정 피로기구에서 실험적으로 지지됨; 범용 법칙 아님 | https://doi.org/10.1016/j.microrel.2003.08.015 ; https://ntrs.nasa.gov/citations/20000060832 |
| 공정 손상량 → 출하 후 수명에 대한 제품별 함수 | not found (일치하는 공개 연계자료 미확보) | 위 NASA 자료는 검증용 대리자료일 뿐 |
| 한 스트레스에서 보정한 보편적 가속식 | 채택 보류. 본 보고서의 공개 자료 대조에서 과대예측 사례 확인 | https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf |
| TAKT 실제 패키지 절대 수명/필드 DPPM | not found; 제품·임무조건·검사 민감도 미제공 | 신규 계측 및 검증 필요 |

범례: [확립] 정의, 통계적 관계 또는 해당 실험에서 실제 관측된 결과. [관행] 사용되는 모델/시험 절차로서 적용 범위를 확인해야 함. [논쟁/한계] 재료·구조·조건에 따라 결론이 달라지거나 외삽 검증이 부족함. [제안] 본 보고서가 시뮬레이터에 제시하는 설계, 아직 독립 검증된 제품 모델이 아님. not found는 이번 조사에서 확보하지 못했다는 뜻이며 존재하지 않는다는 뜻이 아니다.

가정: 사용자가 구체적인 패키지 재료, 치수, 다이 접합법, 와이어 재질, 테스트 사양 및 임무 열이력을 주지 않았으므로 이를 추정하여 고정하지 않는다. NASA의 CCGA/CBGA는 주로 기판에 실장된 2차 수준 접합부 자료이고, TAKT의 내부 다이 부착/본딩/몰딩과 동일한 대상이 아니다. 시험 표본의 데이지체인 연속성 합격은 완성 IC의 전체 기능시험 합격과도 구분한다. 통계 모형의 형태와 데이터 처리만 우선 이식하고 수치는 원래 시험품의 회귀시험에 한정한다.

## 1. 공정 경계와 무엇을 측정할 것인가

### 1.1. 상태와 관측의 분리

[제안] 물질 개체(package_id)가 공정을 지나면서 다음 세 가지 층을 가진다.

1. 물리적 참 상태: 기구별 손상 d_j, 결함 크기/위치, 잔류강도, 전기적 연결 상태, 재료·구조·로트.
2. 생산 검사 관측: 측정 시각, 시험 레시피와 온도, 측정값, 허용한계, 합격/불합격, 측정하지 않은 값의 결측표시.
3. 신뢰성 상태: 사용조건별 잠재 고장 확률, 모형/계수 버전과 유효범위, 신뢰구간, 근거 수준.

공정 손상을 새로 생성하거나 누적하는 사건과, 기존 손상을 관측하는 검사 사건을 구분한다. 검사가 실제 열·전기 스트레스를 가했다면 그 노출은 별도 누적하고 검사 판정으로 손상을 초기화하지 않는다. 다음 단계로 넘어가는 자격과 물리적 상태가 같은 필드여서는 안 된다.

근거: NASA PEM 가이드라인은 전기시험 외에 와이어 스윕, 박리, 다이 부착, X-ray 및 음향검사를 다룬다. https://nepp.nasa.gov/docuploads/60D55BD0-1181-4F21-8A05C944A924AB88/COTS%20PEMs%20Guidelines-NASA%20Flight%20HW9-14-04P.pdf ; NASA NESC 구리 본드 실험: https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf

### 1.2. 입력/출력 계측 계약

아래는 실제 장비에 독립적으로 달아야 할 계측에 대한 제안이다. 제품별 임계값은 not found. 괄호 안은 단위이다.

| 공정 | 입력 및 상태 후보 | 독립 확인량/출력 | 적용상 한계 및 근거 |
|---|---|---|---|
| 다이싱 | 다이 두께(µm), 공정 조건, 에지 손상 후보, 크랙 위치/길이(µm) | 에지 광학/단면 검사, 크랙 크기, 파괴강도(N 또는 MPa, 시험 형상 명시) | 실제 TAKT 다이싱 손상-수명 계수 not found. 별도 검증 필요; 검사 설계 제안 |
| 다이 부착 | 부착재, 본드라인 두께(µm), 온도 이력(°C/s), 경화/리플로우 조건 | void 면적비(%), 박리 면적비(%), 열저항(K/W), 접합 전단력(N) | 검출 방법 및 위치·재료를 구별. NASA PEM DPA: https://nepp.nasa.gov/docuploads/f2ed9134-5d10-48ae-a953eac31069a797/pemqual.pdf ; IGBT 다이 부착 열화 연구: https://data.nasa.gov/dataset/precursor-parameter-identification-for-insulated-gate-bipolar-transistor-igbt-prognostics |
| 와이어 본딩 | Cu/Au/Al, 직경(µm), 본드/루프 형상, 장비 설정 | 본드 pull/shear(N; gf로 기록 시 변환), 파단 위치, 본드 저항(Ω) | 파괴 pull/shear는 출하되는 동일 부품에서 모두 측정할 수 없으므로 표본/로트 근거로 사용. https://ntrs.nasa.gov/citations/20230014536 |
| 몰딩 | EMC 재료, 금형 및 경화 이력, 수분/온도, 와이어 스윕 후보 | SAM/C-SAM 박리 면적, X-ray, 단면의 와이어 간격·크랙 | 박리/와이어 스윕 위험에 관한 NASA 위탁 가이드: https://nepp.nasa.gov/docuploads/60D55BD0-1181-4F21-8A05C944A924AB88/COTS%20PEMs%20Guidelines-NASA%20Flight%20HW9-14-04P.pdf |
| 최종 전기검사 | 테스트 커버리지, 시험 온도/전압/시간, 사용 핀, 측정 한계 | parametric/functional 측정값, PASS/FAIL, 재검 이력, 미측정 표시 | 시험 당시의 결과이다. 시험별 잠재손상 검출확률 not found. 스트레스 전후 전기검사와 환경시험을 분리하는 AEC-Q100 예: https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf |
| 마킹·포장/출하 | 합격 기록, 실제 스크리닝 노출, 로트 계보, 재작업 여부 | shipment_id, PASS 시각, 위험 예측·불확실성, 검사 버전 | 미래의 실제 고장 결과는 출하 당시에 알 수 없음. 설계 제안; https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm |
| 신뢰성 시험 및 사용 | 실제 패키지/PCB 온도 프로파일, 주기, 유지시간, 상승·하강률, 습도·전류·전압 | 최초 정의된 고장까지 주기/시간, 중도 제거/시험 종료, 기구 판정, 손상 진행 | 관측 방식·고장 정의·검열의 구분: https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf |

void 면적비 = 관찰한 void 투영면적 / 명시한 접합 투영면적. 박리 면적비 = 박리로 분류된 면적 / 검사 대상 인터페이스 면적. 둘 다 무차원이며 %로 보고할 때 100을 곱한다. 2D 투영 면적과 3D 체적률은 동일 변수로 사용하지 않는다(계측 정의 제안). 열저항 R_th = ΔT/P [K/W], 정의된 정상상태 열경로에서만 비교한다. pull/shear 파괴강도는 측정 형상 및 파단모드와 함께 기록한다. NASA의 환경 전후 본드강도와 파단코드 자료는 이 설계에 적합한 근거: https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf

### 1.3. 출하 시점에 알 수 있는 것과 미래 정보

[제안] 시점 t_s에서 사용 가능한 정보 I_s는 공정 이력·그 시점까지 실제로 실시한 검사·당시 이용 가능한 로트 신뢰성 데이터·사전에 명시한 임무조건이다. 시뮬레이터 내부의 숨은 참 손상이나 미리 난수로 뽑아 둔 미래 고장시점은 정책/AMS에 제공하지 않는다. 연구용 진실 레이어에만 보존한다. 나중에 얻은 수명시험 결과로 과거 출하 결정의 입력을 덮어쓰지 않는다.

출하 수율 Y = n_pass / n_tested. 초도 합격률 FPY = 최초 검사에 합격한 고유 개체 수 / 최초 검사한 고유 개체 수. 재검 후 합격률과 분리한다. 출하품의 임무기한 H까지 조건부 고장확률 F_ship(H) = P(T ≤ H | PASS,I_s, mission). 예상 필드 DPPM = 10^6 F_ship(H), 분모는 같은 출하 모집단이며 특정 임무기간을 반드시 명시한다. 실측 필드 DPPM은 충분한 추적/검열 보정 없이 관측 실패 건수만 전체 출하 건수로 나누어 추정하지 않는다. 출하 당시의 양품 비율과 H까지의 사용 가능 비율 Y·(1−F_ship(H))을 별도 지표로 사용한다. 정의/설계의 통계 근거: https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm

## 2. 지배식: 물리적 피로, 잠재 손상, 경쟁위험 및 조건부 생존

### 2.1. Coffin–Manson의 변형률 기반 형태

[관행] 저주기 피로의 소성 변형률 기반 관계를 다음처럼 사용한다(기호 충돌을 피하기 위해 문헌 지수를 본 보고서에서 b로 통일).

$$N_f(\Delta\varepsilon_p)^b=C,\qquad N_f=C(\Delta\varepsilon_p)^{-b}.$$

- N_f: 정해진 고장기준까지의 사이클 수 [cycle].
- Δε_p: 1사이클 소성 변형률 범위 [무차원, % 사용 시 상수 재정의].
- b>0: 피로수명 지수 [무차원], C: 사용한 변형률 정의에서의 수명 상수 [cycle].
- 단순 leadless 열팽창 불일치에서 변형률 구동량의 근사: Δγ≈K_g (L/h)|α_pkg−α_board|ΔT. L은 중립점부터 접합부까지 거리[m], h는 접합 높이[m], α는 열팽창계수[K^-1], ΔT는 최고-최저 온도 차[K], K_g는 형상/구속 보정[무차원]. 이 식은 실제 소성 변형률을 직접 측정한 값이 아니다. 국부 응력·리드 유연성·온도 구배가 중요할 경우 다른 모델을 사용해야 한다.

출처: Norris & Landzberg (1969), IBM Journal of Research and Development 13(3), 266–271, 원논문 https://doi.org/10.1147/rd.133.0266 ; 공개 사본 https://www.bitsavers.org/pdf/ibm/IBM_Journal_of_Research_and_Development/133/ibmrd1303E.pdf ; Vasudevan & Fan (2008), IEEE ECTC, 식 1, 7–9 https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_13%20ECTC_3.pdf

### 2.2. 열사이클 가속식과 단위

[관행] 참조 시험 H(high stress)와 목표 L(lower stress)의 동일 기구/동일 모집단에서 수명의 비를 정의한다.

$$AF_{L/H}=\frac{N_L}{N_H}=\left(\frac{\Delta T_H}{\Delta T_L}\right)^b\left(\frac{f_L}{f_H}\right)^q\exp\left[B\left(\frac1{T_{\max,L}}-\frac1{T_{\max,H}}\right)\right].$$

이는 주파수 항을 양의 q로 명시한 Norris–Landzberg 형태이다. f는 cycle/hour 등 동일 단위의 주파수, T_max는 절대온도[K], B=E_a/k_B [K] 또는 Q/R [K], E_a는 eV/particle, k_B는 eV/K, Q는 J/mol, R은 J/(mol·K). b,q는 무차원. 온도 차에는 °C 또는 K의 차를 사용해도 같지만 역온도에는 K만 사용한다. AF>1이면 목표 조건의 사이클 수명이 더 길다. 시간 단위 가속계수는 AF_time=AF_cycle·f_H/f_L이며 주기 수와 사용시간을 혼동하지 않는다. 일정 주기가 아닌 임무에서 시간-사이클 변환은 실제 프로파일에 의존한다.

단순 온도 범위식 AF=(ΔT_H/ΔT_L)^b는 q=B=0이라는 별도 가설이다. 별도의 dwell 식에서는 주파수 대신 고온 유지시간 t_d [min]으로 AF=(ΔT_H/ΔT_L)^b(t_d,H/t_d,L)^q_d exp[B(1/T_L−1/T_H)]를 사용한다. 동일 현상을 나타내는 주파수 항과 유지시간 항을 근거 없이 함께 곱하지 않는다.

출처: Ghaffarian (2000), NASA/JPL, Fatigue Equation 절 https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf ; NIST https://itl.nist.gov/div898/handbook/apr/section1/apr153.htm ; Fan, Raiser & Vasudevan (2005), IEEE ECTC, https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2005-and-before/Fan%202005_02%20ECTC.pdf ; Mi 등 (2014) 식 11 https://doi.org/10.1155/2014/807693

주의: 문헌별 지수 기호/부호가 다르고 일부 웹 변환 수식은 설명과 불일치한다. 본 보고서는 가속비의 방향과 주파수·유지시간 정의를 위와 같이 고정한다. 가속식 단위시험에서 AF(H,H)=1, AF(L,H)AF(H,L)=1을 검사한다. 실제 수명 단조성은 같은 파괴기구 범위에서만 기대한다.

### 2.3. 출하 조건부 잠재 손상 모델

[제안] 개체의 숨은 초기 손상 벡터 d=(d_1,...,d_K), 공정 이력 x, 관측 검사 결과 y를 둔다. 검사 민감도 모델 g(d,x)=P(PASS|d,x). 이때 출하품 잠재상태의 사후분포는 Bayes 관계:

$$p(d|PASS,x)=\frac{g(d,x)p(d|x)}{\int g(v,x)p(v|x)\,dv}.$$

검사 합격 후에도 p(d|PASS,x)에 손상 상태가 남는다. 연속 상태가 아직 검증되지 않은 경우 각 기구별 두 클래스(정상/잠재손상) 혼합으로 시작할 수 있다. 잠재손상 사전확률 π, 정상 합격확률 a, 잠재손상 합격확률 b_p라 하면

$$\pi_{pass}=\frac{\pi b_p}{(1-\pi)a+\pi b_p},\qquad S_{ship}(N)=(1-\pi_{pass})S_0(N)+\pi_{pass}S_1(N).$$

π,a,b_p 모두 [0,1]의 확률이다. 시험 거짓음성은 이진 불량정의 아래 P(PASS|손상)이며 단순 전기검사 전체 불량률과 다르다. S_0,S_1은 각각 정상/잠재손상 합격품의 조건부 생존함수이다. 설명용 가정(실측 아님): π=0.02,a=0.999,b_p=0.90이라면 π_pass≈1.81%이다. 합격률이 높더라도 잠재 손상은 남을 수 있다. 이 값들을 TAKT 기본계수로 쓰지 않는다. 직접 측정 가능한 초기 손상/검사 민감도/장기 고장 연결계수: not found.

실험적 근거는 NASA의 전기적 연속성과 물리적 손상의 분리: https://ntrs.nasa.gov/citations/20130010581 ; https://ntrs.nasa.gov/citations/20230014536 . 식 자체는 조건부 확률로부터 유도한 설계식이지 해당 보고서의 실측 회귀식은 아니다.

### 2.4. Weibull 수명 및 누적 노출

[확립] 2모수 Weibull 생존/누적고장/순간위험:

$$S(N)=\exp[-(N/\eta)^\beta],\quad F(N)=1-S(N),\quad h(N)=\frac{\beta}{\eta}(N/\eta)^{\beta-1}.$$

η>0: 특성수명[cycle], F(η)=1−e^-1≈0.63212. β>0: 형상모수[무차원], h: cycle^-1. B_p 또는 N_p=η[-ln(1−p)]^(1/β), p는 누적고장 비율(예: B10은 p=0.10). N_50=η(ln2)^(1/β). β>1에서 Weibull 위험률이 증가하지만 β만으로 고장기구를 확인할 수 없다. 고장기구 또는 손상집단 혼합도 분포 형태를 바꿀 수 있다. 출처: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; 여러 기구가 혼재하는 실제 사례: https://www.ipc.org/system/files/technical_resource/E7%26S23_01.pdf

[제안] 기구 j마다 참조 스트레스 H에서의 Weibull 특성수명 η_j,H와 β_j를 저장한다. 초기 등가 소모수명 A_j,0≥0[참조 cycle]을 따로 보존한다. 임무 구간 r에서 n_r회의 완결 열사이클에 대해:

$$A_{j,r+1}=A_{j,r}+\frac{n_r}{AF_{j,r/H}},\quad D_j=A_j/\eta_{j,H}.$$

D_j는 무차원 노출 지수이며 균열 면적의 물리적 비율은 아니다. 재료의 임계 파손수명이 확률적이라고 두므로 D_j=1을 모든 개체의 고장점으로 취급하지 않는다. 출하 때까지 생존했다는 정보가 있고, 하나의 등가연령 모형이 타당하며 고장기구가 변하지 않을 때 잔여 생존함수는

$$S_j(N|A_{j,0})=\frac{S_{j,H}(A_{j,0}+A_{j,mission}(N))}{S_{j,H}(A_{j,0})}=\exp\left[-\left(\frac{A_{j,0}+A_{j,mission}}{\eta_{j,H}}\right)^{\beta_j}+\left(\frac{A_{j,0}}{\eta_{j,H}}\right)^{\beta_j}\right].$$

조건부 손상 혼합으로 계산할 때는 출하 모집단의 사후분포로 적분한다. A_j,0를 실제 검사 생존으로 이미 조건화한 모델이라면 다시 같은 생존을 조건화하지 않는다. 또는 d를 시간 0의 공변량으로 두고 η_j(d)=η_j,0 exp(−θ_j·d)로 표현할 수 있다. d 및 θ의 곱은 무차원. 초기 연령과 η의 손상감소를 동시에 임의 적용하면 이중 반영되므로 하나를 먼저 식별한다.

이는 누적 등가노출 가정으로서 Miner형 선형 누적의 축약 구현이다. 순서효과, 치유, 크리프·열화 상호작용이 있으면 유효하지 않을 수 있다. 물리 근거와 한계: Mi 등 (2014) §3 https://www.relialab.org/Upload/files/SWJ2014_J%20Mi-807693.pdf ; Fan 등 (2005) dwell/ramp 상충 효과 https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2005-and-before/Fan%202005_02%20ECTC.pdf

### 2.5. 경쟁위험과 고장 원인

[확립, 조건부] 기구별 독립 잠재 고장시간 T_j, 최초 기구의 고장이 패키지 고장이라면 T=min_j T_j. 조건부 독립과 주어진 상태 d에서

$$S_{all}(N|d)=\prod_j S_j(N|d)=\exp[-\sum_j H_j(N|d)],\qquad h_{all}=\sum_j h_j.$$

H_j=−ln S_j는 무차원 누적위험, h_j는 사이클당 위험률이다. 기구별 실제 누적발생확률(CIF):

$$F_j^{CIF}(N|d)=\int_0^N S_{all}(u|d)h_j(u|d)\,du,\quad \sum_jF_j^{CIF}=1-S_{all}.$$

1−S_j는 다른 기구가 제거된 가상 세계에서의 고장확률이지, 실제 원인별 CIF가 아니다. 공통 로트나 박리·수분·부식 등 공유 상태가 있으면 d로 조건화한 후 적분: S_ship(N)=∫S_all(N|d)p(d|PASS,I_s)dd. 일반적으로 주변분포의 S_j를 단순 곱하는 것은 옳지 않다. 독립 잠재 고장시간은 경쟁위험 관측만으로 식별되지 않으므로 원인별 데이터와 물리 근거를 요구한다.

출처: NIST competing risk model https://www.itl.nist.gov/div898/handbook/apr/section1/apr181.htm ; NIST 고장기구별 외삽 https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm

[제안] solder fatigue, wire heel/bond lift, die-attach degradation, mold/interface delamination 또는 corrosion을 기구 후보로 보존한다. 실제 기능 고장으로 연결되는 경우만 경쟁위험에 포함하고, 단순 미세 박리는 다른 기구의 원인/공변량으로 둘 수 있다. 와이어 부식에는 전기적 바이어스·수분 등 별도 환경모델이 필요하며 솔더 피로 지수를 그대로 복사하지 않는다. 기구 후보 근거: NASA Cu bond BOK https://ntrs.nasa.gov/citations/20180006901 ; NASA NESC https://ntrs.nasa.gov/citations/20230014536 ; AEC-Q100 Rev J Appendix 7 https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf

## 3. 공개 계수와 실측 고장주기: 적용범위 및 논쟁

### 3.1. 문헌별 가속지수

| 연구/발행처 | 재료·대상·시험 범위 | 계수(기호는 §2로 정규화) | 근거 및 기구 한계 |
|---|---|---|---|
| Norris & Landzberg, 1969, IBM J. Res. Dev. 13(3) 266–271 | 고Pb 계열 controlled-collapse chip interconnect; 원래 접합 구조에 유의 | 후대의 통상 NL 표기 b=1.9,q≈1/3,B=1414 K | 원래 모델과 후대 eutectic 적용의 계수 출처를 구분. https://doi.org/10.1147/rd.133.0266 ; https://www.bitsavers.org/pdf/ibm/IBM_Journal_of_Research_and_Development/133/ibmrd1303E.pdf ; https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf |
| Ghaffarian, 2000, NASA/JPL | CBGA625, 90Pb/10Sn 고융점 볼, 63Sn/37Pb 접합, FR4/폴리이미드, −30/100, −55/100, −55/125°C | 가정 b=1.9, q 범위 0–1, 관행 1/3, B=1414 K | q 범위는 보편 실측 신뢰구간이 아님; 실제 시험 중 주파수 영향이 작다고 판단한 별도 설명 존재. https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf |
| Shohji, Mori & Orii, 2004, Microelectronics Reliability 44(2), 269–274 | Sn–37mass%Pb CSP, polyimide carrier 12×12 mm, 176 pads, 0.5 mm pitch, 0.3 mm balls, 0.75 mm FR4; 최고 온도 약 100°C인 일반 TC | m=0.33, 온도범위 지수 −1.9(수명식) 즉 b=1.9, Q=15.5 kJ/mol → B≈1864 K | 실측 적합. 상온 최고온도 및 좁은 온도범위에서는 미세조직 조대화 없이 파괴되어 식이 맞지 않음. 상세 온도 하한/각 조건의 수명 원표 및 계수 CI: not found(출판사 미리보기만 확보). https://www.sciencedirect.com/science/article/pii/S0026271403004268 ; https://doi.org/10.1016/j.microrel.2003.08.015 |
| Pan 등, 원연구는 후속 문헌 인용으로 확인(원문 직접 확보 not found), SAC CBGA/CSP/TSOP | SnAgCu; 후속 문헌에서 고온 dwell 기반 식으로 기술 | b=2.65,q_d=0.136,B=2185 K | 주파수로 바꾸어 쓸 수 없음. 원연구의 모든 온도 셀과 CI not found. 근거는 후속 원논문 Mi 등(2014), Vasudevan & Fan(2008)에서 인용한 값. https://doi.org/10.1155/2014/807693 ; https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_13%20ECTC_3.pdf |
| Vasudevan & Fan, 2008, IEEE ECTC pp.139–144 | SAC, 여러 패키지(FCBGA/CBGA/CSP/QFP/socket 등), 17개 시험조건 쌍, 광범위 온도와 주기 길이 | b=1.9,q=0.33,B=1414 K; 보고한 평균 편차 5.8% | 동일 자료로 적합/비교한 값; 독립 holdout 오차 보장 아님. 논문 식의 부호 표기와 양의 주파수 지수 관행을 대조하여 적용. https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_13%20ECTC_3.pdf |
| AEC-Q100 Rev J, 2023 Appendix 7 | 자동차 IC의 예시 임무-가속시험 변환; ΔT_use=76°C, 시험 −55/150°C | 단순 CM 예시 b=4(경질 합금 균열), 예시 설명의 기구별 1–9 | 특정 패키지에 대한 추정치가 아닌 시험계획용 표준 예시. 표준 최신판 확인 미완료; Rev J1 원문 접근 실패. https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf |
| ECSS-Q-HB-30-02A 디지털 초안, §3.4.5 | 다양한 재료/고장기구 문헌 집계 | SnPb의 예시 b=1.9, 2.27 등; Cu wire 전체 3.5, Au4Al 파괴 4.0, Au downbond heel 5.1 등 | 초안의 문헌 재인용이며 동일 제품/온도 범위의 독립 계측치가 아님. 각 원시험의 조건/CI not found. https://handbook.reliability.space/en/stable/eee/handbook/reliability_prediction/wear_out_failures.html |

계수 환산: 15.5×1000/8.314≈1864 K, 1414 K≈11.76 kJ/mol, 2185 K≈18.17 kJ/mol. 서로 다른 계수의 차이를 통계적인 공통 오차범위로 만들지 않는다. 해당 합금·패키지의 원문과 가속식 정의를 같이 저장한다. 정확한 출하 PASS 조건부 초기손상 θ_j, 와이어/다이부착/몰딩에 대한 제품별 가속계수 및 공분산은 not found.

[논쟁/한계] SAC가 SnPb보다 항상 오래 간다는 단정은 불가능하다. Ma, Ahmad & Liu (2011, IEEE TCPMT 1(12), 1965–1974)는 0/100, −40/125, −55/125, −60/150°C의 네 조건에서 극한 조건의 파손기구 변화를 보고했다. Fan 등(2005)은 −55/125°C FCBGA에서 dwell 증가와 빠른 ramp의 영향이 서로 상충하므로 주파수 하나로 모두 표현하기 어렵다고 보였다. https://doi.org/10.1109/TCPMT.2011.2171054 ; https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2005-and-before/Fan%202005_02%20ECTC.pdf

### 3.2. NASA Ghaffarian의 CBGA 625 고장시간 자료

출처: Reza Ghaffarian (2000, NASA/JPL NTRS 20000060832), Accelerated Thermal Cycling and Failure Mechanisms for BGA and CSP Assemblies, Fig. 5, Table 2 및 실험조건 절. 표 이미지와 본문을 확인했다. https://ntrs.nasa.gov/citations/20000060832 ; https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf

| 조건 | Tmin/Tmax(°C) | ΔT(K) | ramp(°C/min) | dwell | 주기(min) | 표본 TV 수 | η(cycle) | β | N50(cycle, 논문 표) |
|---|---|---:|---|---|---:|---:|---:|---:|---:|
| A | −30/100 | 130 | 2–5 | 고온 약 20 min | 82 | 23 | 424 | 9.1 | 407 |
| B | −55/100 | 155 | 2–5 | 양극 45 min 설정 | 246 | 11 | 391 | 8.4 | 373 |
| C | −55/125 | 180 | 2–5 | 양극 최소 10 min | 159 | 11 | 307 | 11.7 | 298 |
| D | −55/125 | 180 | 10–15, 비선형·준열충격 | 양극 약 20 min | 68 | 7 | 205 | 4.0 | 189 |

같은 625 I/O 구조이지만 A는 FR4/폴리이미드와 3가지 솔더량, B는 FR4/폴리이미드, C는 다른 조립업체, D는 소수 혼합 표본이다. 고장 판정은 데이지체인 전기적 interruption 기준을 사용한다. D의 최초 간헐 단선 예시는 129, 205, 267 cycle(Fig. 3)이다. 전체 개인별 고장/검열 원장 파일 not found; Fig. 5에서 plotting position으로 일부 개별 점을 판독할 수 있으나 표 2는 적합 결과이다. 파손 위치는 A와 D에서 달라졌다. 논문은 소형 CSP 내부 연결부로 약한 고장기구가 이동하면서 잘못된 피로 모델 예측이 실험보다 크게 길어지는 사례도 제시한다. 원문 위 URL의 Fig. 1, Table 1, Fig. 4 및 결론 참조.

### 3.3. 시드 NASA CCGA 연구 및 실제 내부 본드 사례

Rajeshuni Ramesham (2012), SPIE Photonics West, Proceedings of SPIE 8250, 82500A, Reliability of High I/O High Density CCGA Interconnect Electronic Packages under Extreme Thermal Environments, DOI 10.1117/12.913558. NTRS: https://ntrs.nasa.gov/citations/20130010581 ; 공개 저자 원고 사본: https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf ; https://doi.org/10.1117/12.913558

| 계측 | CCGA1152/CCGA1272 시험 결과 |
|---|---|
| 소재·구조 | 80Pb/20Sn 컬럼, Cu ribbon, 폴리이미드 PWB; 1 mm pitch |
| 환경 | −185~125°C, ΔT=310 K, ramp 약 5°C/min |
| 초기 검사 | X-ray와 연속성/저항 측정 |
| 시험 중 관측 | 데이지체인 저항의 온도 의존성, 258/596 cycle 검사 |
| 전기적 고장 | 596 cycle까지 간헐 고장 없음; 시험 계속 중 |
| 구조적 손상 | 596 cycle CCGA1152 코너 접합부 손상, CCGA1272는 관찰된 피로징후 없음 |
| 통계 판정 | 596 cycle의 미고장은 우측검열; 영구 생존·양품 수명 확정 아님. 충분한 독립 표본 수 및 상세 고장 원장 not found |

추가로 Hodson, Del Castillo, Chen, Ghaffarian, Ochs, Galloway (2023), NASA/TM-20230014536, Assessment of Electrical, Electronic, and Electromechanical (EEE) Parts Copper Wire Bonds for Space Programs: 환경 시험 중 뚜렷한 전기 고장 없이도 특정 Cu/Au stitch bond heel cracking과 낮은 pull strength가 관측되었다. 환경 전후 파괴강도 분포·파단코드·사진·일부 원강도 값이 §7.3/Appendix C에 있다. M5-MCK-VSSOP8-01 등의 post-1000/2000 TC 결과는 내부 와이어 기구 검증에 적합하다. 탈캡슐 공정 자체가 강도측정에 영향을 줄 수 있다는 보고서의 한계를 보존한다. 접합 강도 분포와 전기 고장시간 분포를 동일 취급하지 않는다. https://ntrs.nasa.gov/citations/20230014536 ; https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf

### 3.4. 최초 전기 연속성 합격 후 실제 고장 사례: Pb-free CBGA

Smetana, Coyle, Read, Koshmeider, Love, Kolenik, Nguyen, Thermal Cycling Reliability Screening of Multiple Pb-free Solder Ball Alloys, IPC 기술논문(원문에서 정확한 발표연도는 not found). 모든 데이지체인 net이 실장 후 연속성 시험을 통과했으나 후속 TC에서 고장이 발생했다. 0~100°C, 10분 ramp, 양극 30분 dwell, SAC305 페이스트, 27 mm CBGA, full array는 합금당 16개, depopulated array는 8개. Table 5의 일부 적합치:

| 볼 재료 | Full η(cycle), β | Perimeter η(cycle), β |
|---|---|---|
| SAC405 | 1019, 3.0 | 1169, 26.4 |
| Sn3.5Ag | 1196, 9.2 | 1110, 6.8 |
| SAC105 | 1225, 3.5 | 332, 2.8 |
| SAC108 | 787, 1.7 | 400, 6.6 |

이 시험의 failure detector는 300 Ω 이상의 짧은 resistance event와 후속 event를 조합하여 고장으로 표시하였다(원문 Thermal Cycling 절: 0.2 µs event 및 최초 event 사이클 수의 10% 안에서 추가 9회). 일반 IC 기능검사 고장 기준과 다르다. 원논문은 비정상적인 초기 고장/복수 파손기구와 time-zero 파괴검사 보존표본 부재를 인정한다. 초기 합격 → 후속 고장이라는 직접 자료이지만, 초기 결함의 개체별 정도가 동일 수명과 연결된 데이터는 아니다. 모든 수치 출처: https://www.ipc.org/system/files/technical_resource/E7%26S23_01.pdf

### 3.5. SAC305 구간/파괴검사 관측 자료

Jinhua Mi, Yan-Feng Li, Yuan-Jian Yang, Weiwen Peng, Hong-Zhong Huang (2014), The Scientific World Journal, Article 807693, Thermal Cycling Life Prediction of Sn-3.0Ag-0.5Cu Solder Joint Using Type-I Censored Data. DOI 및 공개 저자 사본: https://doi.org/10.1155/2014/807693 ; https://www.relialab.org/Upload/files/SWJ2014_J%20Mi-807693.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4121147/

시험: SAC305 BGA/FBGA, −40/125°C, 1시간/cycle, 고저온 dwell 각 15분, 각 ramp 15분. 서로 다른 사이클 시점에 표본을 제거해 dye-and-pry와 단면 검사. 접합부 손상 판정(염색 면적 및 실패 접합부 비율 기준)은 전기적 기능 고장 판정과 다르다. Table 3의 빈도 열을 아래처럼 병기한다(원문의 누적확률 열은 그대로 신뢰하지 않고 검증이 필요한 항목으로 분리).

| BGA 원문 구간(cycle) | 빈도 | FBGA 원문 구간(cycle) | 빈도 |
|---|---:|---|---:|
| (0,250] | 0 | (0,300] | 0 |
| (250,500] | 5 | (300,600] | 5 |
| (500,750] | 71 | (600,800] | 9 |
| (750,1000] | 129 | (800,1000] | 4 |
| (1000,1500] | 168 | (1000,1400] | 10 |
| (1500,2000] | 74 | (1400,1800] | 17 |
| (2000,2500] | 123 | (1800,2200] | 14 |
| (2500,*) | 556 | (2200,2500] | 8 |
| — | — | (2500,*) | 69 |

출처: 위 논문 Table 2–3, §2 및 §4.2.2. '*'는 원문의 우측 열린 종료 표기. 빈도 합계는 BGA 1126, FBGA 136이다(본 보고서 산술). 실제 서로 독립인 패키지 표본 수로 해석하지 않는다. 각 시점에서 파괴적으로 제거한 표본이며 접합부의 군집 및 개체-시간 연결이 불명확하다. BGA 빈도 누적과 원문의 cumulative failure prob. 일부가 단순 합산으로 일치하지 않으며 표의 정확한 구성·개별 연결기록은 not found. 따라서 원표 재현 및 검열 처리용 후보로 보관하되 제품 단위 생존 우도를 무비판적으로 재적합하지 않는다.

원문 적합치(방법에 따라 차이):
- 논문 제안법 BGA η=3104.5 cycle, β=1.1; FBGA η=3185, β=1.44.
- Minitab BGA η=3002.4, β=1.7113; FBGA η=3052, β=1.8617.
- Matlab Table 4 BGA η=2919, β=1.658; FBGA η=3073, β=1.769.

원문은 Pan 식을 통해 사용환경을 외삽했으나 실제 낮은 스트레스의 생존시험을 독립 holdout으로 제시하지 않는다. Table 5의 field dwell 360 min 및 cycles/hour 0.25는 한 주기 길이 240 min과 동시에 만족하기 어렵고, 식 14에서 사용한 비도 dwell 열과 불일치한다. 따라서 보고된 AF≈35.5를 TAKT 계수로 채택하지 않는다. 출처: 동일 논문 Table 4–5 및 식 14. 원문 PDF 텍스트는 접근했으나 표 페이지의 스크린샷 요청은 캐시 오류였으므로 추후 표 이미지 원본 대조를 권장한다.

## 4. 공개 보고서 및 데이터셋 카탈로그

| 자료 | 저자/연도/발행처 | 공개 형태/보유 변수 | 신뢰성 검증 활용 및 결측 | URL |
|---|---|---|---|---|
| NASA seed 20130010581 | Ramesham, 2012 SPIE | 연구 원고 공개 사본, 저항 및 cycle, 광학 검사 | 무고장-손상 공존 및 596 cycle 검열; 전수 CSV not found | https://ntrs.nasa.gov/citations/20130010581 ; https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf |
| NASA CBGA 625 | Ghaffarian, 2000 NASA/JPL | Table 2, Weibull 그림, 일부 개별 interruption | 다중 스트레스 비교, 원시 전수 failure-time CSV not found | https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf |
| CGA/LGA/HDI Rev A | Ghaffarian, 2013 JPL Publication 12-3 | NASA 기술보고서, −55/100 및 −55/125°C, 약 15분 dwell, 약 3°C/min, 200 cycle까지 손상 관찰 | 광학·SEM·X-ray 손상모델 검증; 전수 고장시간 not found | https://ntrs.nasa.gov/citations/20140000666 |
| CCGA1752 시험 | Ramesham, 2017 JPL preprint | 초록: 80Pb/20Sn 컬럼, 최초 고장 1479 cycle, 약 2500 cycle 시험 | 원문 다운로드 미제공; 정확한 온도 범위/개별 failure table not found. 첫 고장을 특성수명으로 사용 금지 | https://ntrs.nasa.gov/citations/20210007889 |
| NASA Cu wire bond | Hodson 등, 2023 NASA TM | 환경 전후 pull/shear, 파단코드, 원강도·사진, Appendix C | TAKT 내부 본드 손상 계측의 가장 직접적인 참고; 개인별 출하-사용 수명연계 not found | https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf |
| SAC305 censored data | Mi 등, 2014 SWJ | 공개 논문 Table 2–3의 검사/빈도 | 파괴검사 관측, 위 §3.5 한계; 패키지별 전기 고장 CSV not found | https://doi.org/10.1155/2014/807693 ; https://www.relialab.org/Upload/files/SWJ2014_J%20Mi-807693.pdf |
| IPC Pb-free TC | Smetana 등, IPC 기술논문, 발표연도 not found | Weibull plots/표 5, 재료, 초기 연속성 검사, 파괴분석 | 초기 pass 후 고장 및 기구 혼합 검증. 전체 개별 초기손상-수명 대응 not found | https://www.ipc.org/system/files/technical_resource/E7%26S23_01.pdf |
| NASA IGBT accelerated aging | NASA PCoE, 공개 데이터 카탈로그 | 6개 IGBT의 열과부하 열화, 전압/전류, 일부 고속 측정; ZIP | 파워 반도체 대리 자료. 수동 TC와 내부 일반 패키지의 보정 자료로 사용하지 않음. ZIP 내부 직접 검토 not found | https://data.nasa.gov/dataset/insulated-gate-bipolar-transistor-igbt-accelerated-aging ; https://data.nasa.gov/docs/legacy/IGBTAgingData_04022009.zip |
| Si IGBT power cycling | Perez-Farre, Paredes Camacho, López Torres, Garcia Espinosa, 2026, CORA dataset v1.1 | 전류, Vce, 접합부/케이스/주변 온도, 고장까지 power cycling; 데이터 카탈로그 | 다른 물리 프로파일. 원시 파일 다운로드·내용 확인 not found | https://doi.org/10.34810/DATA3204 ; https://dataverse.csuc.cat/dataset.xhtml?persistentId=doi%3A10.34810%2FDATA3204 |
| 저주기 솔더 피로 데이터 | Xu Long, Changheng Lu, Yutai Su, Yecheng Dai, 2023 Engineering Failure Analysis 논문 관련 저자 GitHub | 저장소 설명: 236개 문헌 실험점과 1387개 공식 생성점 | 공식 생성값은 독립 검증자료 아님. 재료 피로와 완성패키지 생존을 분리. 파일 내용/라이선스 상세 not found | https://github.com/zhanqi-syt/solder_joints_fatigue_data |
| TCSJR 연구 집계 | Qasaimeh, Li, Hamasha, Liu, 2025 Journal of Electronic Materials 54, 7586–7608 | Auburn 2012–2018 연구 논문/학위논문 기반 집계 | 데이터/코드는 요청 시 제공한다고 명시; 직접 공개 원시 파일 not found | https://link.springer.com/article/10.1007/s11664-025-12101-4 |
| Auburn 학위논문 | Thomas Edward Sanders, 2016, Auburn University | SnPb/SAC305 등과 저장노화, −40/125°C, 120분 프로파일 | 노화와 초기조립의 효과 분리 연구 후보; 낮은 stress TC holdout 자체는 아님 | https://etd.auburn.edu/handle/10415/5203 |

자료의 개방 여부를 구별한다. 공개 PDF의 곡선/표는 사용 가능하지만 독립 기계 판독 데이터와 다르다. 요청하면 제공한다는 문구는 바로 다운로드 가능한 공개 데이터가 아니다. 공개 NASA ZIP 등의 존재는 확인하였으나 본 조사에서 실제 바이너리 원자료를 분석한 것은 아니다. 목표 TAKT 패키지에 대해 serial별 (초기 기능 PASS, 물리적 손상 측정, 동일 개체의 시간별 스트레스, 원인별 고장시간, 검열)와 최소 두 스트레스가 함께 공개된 완전한 데이터셋은 not found.

## 5. 검열의 올바른 처리와 독립 계수 식별

### 5.1. 실패와 검열

[확립] 수명 T는 정의된 전기적 혹은 구조적 종점까지의 시간/cycle이다. 종점은 모델별로 별도 정의한다.

| 상황 | 데이터 필드 | 우도 기여 |
|---|---|---|
| 연속 모니터에서 고장 시간 n 기록 | L=R=n, event=1, cause=j | f_T(n) 또는 S(n)h_j(n) |
| 순차 검사에서 마지막 정상 L, 첫 고장 R | (L,R], event=1 | S(L)−S(R) |
| 종료 C까지 정상 | C, event=0 | S(C) |
| 파괴검사에서 처음이자 유일한 시점 C에 이미 손상 기준 초과 | current-status, failure by C | 1−S(C) |
| 파괴검사에서 C까지 손상 기준 미달 | current-status, survivor at C | S(C) |
| 검사 장비 중단/추적 소실 | 마지막 유효 관측, 이유·정보성 | 독립 검열인지 먼저 평가 |

출처: NIST censoring https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; MLE https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm . 구간 실패 원인이 특정 j이면 독립 경쟁위험 조건 아래 해당 구간에서 ∫_L^R S_all(u)h_j(u)du를 사용한다. 일별 열사이클처럼 이산 관측이면 고장 확률 질량 S(n−1)−S(n)을 사용할 수 있다. 입장 시점 E가 다른 지연 입장 표본은 해당 생존조건에 따라 S(E)로 나누어 조건화한다. 중도 제거가 실제 손상 정도에 의존하면 단순 무정보 검열을 가정해서는 안 된다.

정확 고장과 우측검열 혼합의 Weibull 로그우도는

$$\ell(\eta,\beta)=\sum_i\delta_i[\ln\beta-\ln\eta+(\beta-1)\ln(n_i/\eta)]-\sum_i(n_i/\eta)^\beta.$$

δ_i=1 고장, 0 우측검열; n_i는 관측 cycle. n_i=0에서 발생한 최초 검사 실패는 초기 합격 모집단의 사용 중 Weibull 고장으로 넣지 않고 별도의 생산 불량/시간 0 관측 모형으로 처리한다. 파괴검사나 구간검열에는 위 표의 우도를 사용해야 한다. 출처: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm

Kaplan–Meier (정확 고장시간 및 우측검열 조건): S_hat(n)=∏_{n_l≤n}(1−d_l/r_l). r_l은 시점 직전 위험집단 수, d_l은 그 시점 고장 수. 동시간 검열 처리규칙을 고정한다. 구간검열이면 구간검열 NPMLE(예: Turnbull 방식) 또는 구간우도를 사용하고 정확 고장처럼 관측 상한에 넣지 않는다. 원인별 CIF는 원인별 고장빈도와 전체 생존을 결합한다. NIST KM: https://www.itl.nist.gov/div898/handbook/apr/section2/apr215.htm ; 검열: https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm

[제안] 표본이 0 failures인 경우에도 생존율 100%를 모수로 고정하지 않는다. 동일 시간에 독립 n개 모두 생존이라면 one-sided 95% 생존 하한은 0.05^(1/n) (이항식 P(all survive)=S^n을 역산); n=10이면 약 0.741, n=77이면 약 0.962. 이는 예시 산술, 해당 제품의 실측 신뢰구간 아님. 서로 다른 종료나 군집이 있으면 그대로 적용하지 않는다.

### 5.2. 어떤 계수를 독립 계측으로 얻어야 하는가

| 파라미터 | 식별에 필요한 자료 | 현 상태 |
|---|---|---|
| p(d|x) | 공정 조건 및 무작위로 뽑은 출하 전 파괴/비파괴 계측, 정상과 손상 조건 포함 | TAKT not found |
| g(d,x) | 물리적 판정과 전기검사 짝지은 결과; 검사 스크리닝 민감도·특이도, 미측정 항목 | not found |
| η_H, β_H | 초기 PASS 모집단의 정의된 종점까지의 실패/검열 자료, 표본/로트 | 공개 대리 CBGA 등 존재; 제품별 not found |
| b,q,B | 최소 독립 스트레스 변동, 온도/주파수/최고온도 효과 분리, 기구 일치 판정 | 문헌 후보 있음; 제품별 not found |
| θ 또는 A_0(d) | 통제된 초기 손상 수준과 후속 생존; 동일 재료/구조·사용프로파일 | not found |
| 공유 frailty/기구 의존성 | 다수 로트·보드·기구 식별, 조건별 원인자료 | not found |
| 물성/변형률 구동량 | CTE(1/K), 접합 치수(m), 온도별 인장/크리프 및 실제 변형률 측정, 또는 검증된 FEA | 해당 제품 자료 not found |

가속식 지수 3개와 절편은 한 스트레스 셀만으로 식별되지 않는다. 예컨대 log η=log C−b log ΔT+q log f+B/T_max에서 고정된 하나의 프로파일은 상수 조합 하나만 제공한다. 따라서 계수는 독립 문헌·다중 셀에서 미리 정하거나 불확실성 분포로 제시한다. NIST는 다중 스트레스 셀과 고장기구 통제를 권고한다. https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm

## 6. 고스트레스 보정 → 낮은 스트레스 holdout 검증

### 6.1. 실제 공개 자료를 사용한 수치 반증

본 절은 §3.2 NASA 표 2의 C 조건을 보정용, A 조건을 주 holdout, B를 보조 대조, D를 기구변화/열충격 반증용으로 사용한 사후적 재계산이다. 문헌에 이미 공개된 자료이므로 진정한 블라인드 시험은 아니다. 원시 실패시간으로 새 MLE를 수행한 것이 아니라 C의 공개 η=307, β=11.7을 보정치로 채택한다. b=1.9,q=1/3,B=1414 K는 논문에 제시된 외부 후보를 고정하였다. 모든 값 출처: https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf (Fig. 5, Table 2, fatigue equation). 계산 및 가설 판정은 본 보고서의 결과이다.

A 조건에 대해:

$$AF_{A/C}=(180/130)^{1.9}(159/82)^{1/3}\exp[1414(1/373.15-1/398.15)]\approx2.936.$$

$$\widehat{\eta_A}=307\,AF\approx901.3,\qquad \widehat{S_A}(N)=\exp[-(N/901.3)^{11.7}].$$

모형은 β가 스트레스와 무관하다는 단순 AFT 가설을 포함한다. 관측 A의 η는 424, β=9.1. 단순 범위식 및 NL을 같은 C 자료에서 비교한다.

| 검증 조건 | 관측 η | 관측 β | 단순 CM 예측 η | NL AF | NL 예측 η | NL 상대오차 |
|---|---:|---:|---:|---:|---:|---:|
| B: −55/100°C | 391 | 8.4 | 407.9 | 1.457 | 447.4 | +14.4% |
| A: −30/100°C | 424 | 9.1 | 569.7 | 2.936 | 901.3 | +112.6% |
| D: −55/125°C shock | 205 | 4.0 | 307.0 | 1.327 | 407.5 | +98.8% |

상대오차=(예측 η−관측 η)/관측 η. D는 같은 온도범위이나 열충격이므로 낮은 스트레스 holdout으로 해석하지 않는다. 더 짧은 주기의 NL 식은 수명을 더 길게 예측하지만 실제 열충격에서 감소한다. 파손 위치가 달라질 수 있으므로 단순 가속식의 기구 일치 조건을 통과하지 못한다.

450 cycle에서 A의 관측 Weibull 적합 생존율은 약 0.1793. 단순 CM 예측은 약 0.9387, NL 예측은 약 0.9997. 논문의 Fig. 5 실제 A plotting points를 시각 확인했으며 450 cycle 이전에 적어도 10/23개의 실패가 있다는 보수적 판독이 가능하다(정확 원자료 count는 not found). 독립 TV, 모두 450 cycle까지 관찰, 고장 검출 동일이라는 가정하에 관측 생존율의 보수적인 단측 95% 이항 상한을 계산한다. 10개 이상 고장인 관측에 대해

$$\sum_{k=10}^{23}\binom{23}{k}(1-S_U)^k S_U^{23-k}=0.05,\qquad S_U\approx0.74176.$$

그림에서 더 많은 고장이 보이더라도 보수적으로 10개만 사용한다. 0.9387 및 0.9997 모두 이 상한보다 크다. 따라서 **고정한 C 기반 두 후보의 A 생존 점예측은 이 근사 검증에서 지나치게 낙관적이며, 운영에 채택하지 않는다.** 수명 점예측뿐 아니라 생존확률을 검증해야 한다는 예다. 다만 보정 파라미터 불확실성, 동일 보드/로트 의존성, A/C 조립 차이, 검열 여부를 원자료로 확인하지 못했으므로 엄밀한 95% 모델 기각 또는 전체 NL 계열의 보편 기각이라고 부르지 않는다. 정식 동등한 로트의 예측구간 대조는 not found. 해당 논문 저자는 주파수 효과를 작게 보아 별도 투영을 하였으므로 본 계산은 그 저자의 전체 적합 재현이 아니라 본 보고서가 명시적으로 고정한 두 모형의 테스트이다.

### 6.2. 더 나은 실험 설계(실제 TAKT용)

[제안] 동일 재료·패키지·조립 레시피의 초기 PASS 개체를 복수 로트에서 수집한다. 조립 스트레스(정상/통제된 손상군)와 후속 환경 스트레스를 교차 배치한다. 스트레스 셀 H 한 곳에서 수명 분포 및 손상 공변량 계수를 적합하고, 가속 지수는 독립 문헌 또는 별도의 사전 다중 셀에서 고정한다. 낮은 스트레스 L1, 더 낮은 L2는 모델 보정·변수 선택에서 제외하고 완전히 봉인한다. 예시 후보 프로파일은 −40/125°C, 0/100°C 같은 공개 TC 프로파일에서 시작할 수 있지만 제품의 임무 및 재료가 허용하는지 확인 후 선정하며 자동 채택하지 않는다. 관련 공개 시험: https://doi.org/10.1109/TCPMT.2011.2171054 ; NIST 실험설계 https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm

동시에 H,L1,L2에서 단면/SEM/파단코드/전기 저항 시계열을 채취한다. 고장 정의, 열사이클 프로파일, 측정 주기, lot randomization, 조기 제거 규칙, 예정 검증 cycle과 통계 허용오차를 데이터 열기 전에 기록한다. 고장하지 않은 표본을 실패로 넣지 않으며 파괴 분석의 희생 표본은 원래부터 별도 계획하거나 적절한 검열로 기록한다.

검증 지표:
- 생존곡선 S_pred(n) vs holdout의 검열보정 S_obs(n), 사전에 정한 n_grid에서 비교. 점별 CI와 동시 신뢰밴드를 구별하고 로트 단위 bootstrap 또는 모형 기반 예측구간을 사용한다.
- B10/B50/η, 추정 가능한 경우 그 신뢰구간. B10이 관측 범위 밖이면 extrapolated로 표시한다.
- 고장 원인별 CIF 및 기구 확인 결과.
- 검열우도 또는 IPCW Brier score를 보조 사용. Brier(n)=평균 (I[T_i>n]−S_i(n))², 단 검열 개체는 독립 검열 가정과 적절한 가중치 없이 0/1 정답으로 처리하지 않는다.
- 초기 PASS의 확률 보정과 장기 생존을 따로 평가. 결과 분모는 초기 합격한 고유 패키지 수이며 개별 와이어/볼/체인 수와 혼합하지 않는다.

통계적 근거: https://www.itl.nist.gov/div898/handbook/apr/section2/apr215.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm . 구체적 점수 허용오차는 사용자가 정해야 하며 이 연구에서 실측 근거 not found.

### 6.3. 기각/보류 규칙

[제안] 다음은 검증 계약이며 문헌의 범용 합격 기준이 아니다.

| 게이트 | 판정 규칙 | 실패 시 |
|---|---|---|
| G1 물리적 기구 | H와 L에서 동일 기구·파괴 위치·미세조직 변화가 지지되고 새로운 기구가 발생하지 않음 | 그 기구의 가속식 즉시 기각. 다른 기구 모델을 분리 후 새 실험 |
| G2 운영범위 | 재료, 패키지, ΔT, Tmax, ramp, dwell, 환경, 종점이 검증된 범위 내 | out_of_domain; 절대수명 미제공 |
| G3 독립 보정 | 보정과 holdout이 로트/표본 수준에서 분리, 계수 provenance와 불확실성 존재 | 미검증 표시. holdout 재적합 금지 |
| G4 생존 구간 | 사전 지정된 핵심 시점에서 예측 생존이 검열보정 관측의 사전 정의한 신뢰밴드와 허용오차를 충족하며 예측구간도 검토 | 불일치 시 해당 외삽 채택 거절; 표본이 적어 폭넓은 경우 판정보류 |
| G5 관측/모델 추적성 | 초기 PASS, 모든 검열 이유, 기구코드, 검사 레시피, 분모가 추적 가능 | 자료 무효 또는 조건부 제한 |
| G6 제품 연결 | 내부 손상 proxy가 실제 기능고장 위험에 독립 holdout으로 연계 | 단순 proxy 수준만 채택, 필드 수명 미검증 |

기구 불일치 사례: Shohji 등 상온/좁은 ΔT에서 조대화 없는 파괴 https://doi.org/10.1016/j.microrel.2003.08.015 ; Ma 등 극한 조건에서 파손기구 변화 https://doi.org/10.1109/TCPMT.2011.2171054 ; NASA CBGA 열충격과 위치 변화 https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf ; NIST 스트레스가 새로운 기구를 유발하지 않도록 하는 지침 https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm

## 7. TAKT의 구현 계약과 회귀시험

### 7.1. 데이터 구조(제안)

~~~yaml
package:
  package_id: stable_id
  die_id: stable_id
  lot_id: stable_id
  process_history: [event_id]
  construction:
    package_type: null
    attach_material: null
    wire_material: null
    mold_compound: null
    board_material: null
    geometry_ref: null
  physical_truth:                 # 검증용, 정책에 비공개
    mechanisms:
      solder_fatigue:
        equivalent_reference_cycles: 0
        damage_proxy: null
        sampled_failure_threshold: null
      wire_bond_fatigue:
        damage_proxy: null
      die_attach:
        damage_proxy: null
      mold_interface:
        damage_proxy: null
  observations:
    final_electrical:
      verdict: untested
      timestamp: null
      recipe_version: null
      measured_values: []
      test_coverage: null
    inspections: []
  reliability_estimate:
    model_id: null
    calibration_id: null
    mechanism_scope: []
    mission_profile_ref: null
    validity: uncalibrated
    conditional_survival: null
    uncertainty: null
    data_as_of: null
  shipment:
    shipped: false
    timestamp: null
    eligibility: null
~~~

0이라는 등가노출은 해당 참조 스트레스에 아직 노출되지 않았음을 의미할 뿐이다. 초기 물리 손상 미측정은 null, not_measured 등으로 보존한다. uncalibrated 상태에서 수명 숫자를 임의 발급하지 않는다. 생산 공정 모델과 신뢰성 추정의 인터페이스는 package_id, mechanism_id, unit, time, exposure, uncertainty, source_url 및 model_version을 계약으로 삼는다.

### 7.2. 이산시간/이산사건 갱신

[제안] 열사이클은 완결된 최고/최저 온도 이력 및 dwell/ramp로부터 식별하고, 생산 틱을 열사이클 수로 동일시하지 않는다. 일정 스트레스라면 구간 Δn (cycle)마다 위험량 차:

$$\Delta H_j=\left(\frac{A_j+\Delta n/AF_j}{\eta_{j,H}}\right)^{\beta_j}-\left(\frac{A_j}{\eta_{j,H}}\right)^{\beta_j}.$$

$$P(\text{다음 구간 내 고장}|alive,d)=1-\exp(-\sum_j\Delta H_j).$$

확률은 무차원이며 안정적인 수치 계산을 위해 −expm1(−ΣΔH_j)를 쓸 수 있다. 동일 개체에서 참조 Weibull 누적위험 임계값 E_j~Exp(1)을 고정 난수로 생성하고, H_j가 임계값에 도달한 첫 사건에서 고장시키면 시간 스텝 및 save/restore 일관성을 유지할 수 있다. 이미 생존한 상태부터 새 표본을 생성하면 누적위험의 남은 임계값을 조건화한다. 중첩된 원인 발생순서가 중요하면 구간 내부 crossing 시점을 풀어 가장 이른 기구를 결정한다. 이는 위 NIST Weibull/경쟁위험 관계에서 유도한 구현 제안: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr181.htm

검사 레시피 결과 변경은 g를 바꾸고 출하 구성비를 바꾸지만 손상 d를 직접 고치지 않는다. 실제 스트레스를 가하는 스크리닝은 d 또는 A_j를 변경할 수 있다. 재작업이 손상을 회복하는 경우는 물리적으로 회복되는 기구와 정도가 검증된 경우에만 갱신한다. 모형이나 근거가 없는 물리량은 unknown으로 남긴다. 계측의 구체적인 공정 효과 크기: not found.

### 7.3. 검증 가능한 구현 회귀시험

1. 동일 physical_truth, 서로 다른 최종 검사 결과를 허용하는 관측 모형. 합격 시 d와 사전 노출량이 리셋되지 않는지 검사.
2. 두 손상집단의 합격률을 같게 하고 서로 다른 η를 설정(합성 테스트). 생산 수율은 같으나 출하 조건부 생존이 다르게 나오는지 검사.
3. 단일 기구, 일정 스트레스, 초기 등가연령 0일 때 구현 생존곡선이 분석 Weibull과 일치하는지 확인.
4. 무손상/미노출과 이미 손상된 초기조건을 분리하고 조건부 생존 S(A+ΔA)/S(A)가 정확한지 확인.
5. 다중 기구 독립 합성자료로 S_all과 CIF 합 보존, 같은 로트의 공유 상태가 있을 때 조건부 적분 사용을 확인.
6. censoring test: 고장하지 않은 개체를 종료 시점에 고장으로 기록하지 않는지, 구간검열·파괴검사를 다르게 처리하는지 검증.
7. 단위 및 저장복원: 0°C=273.15 K 변환, AF의 동일조건/역수 성질, 동일 전체 노출의 스텝분할 전후 결과, 동일 난수 임계값 및 저장복원 전후 상태 일치.
8. 외부 회귀: NASA CBGA C 보정/A holdout §6 수치 재현; NASA CCGA1152에 대해 '전기 합격 또는 정상 연속성 + 잠재 손상'을 표현할 수 있는지 확인; 실제 치수·물성을 대입한 절대수명 검증과는 분리.

이 항목들은 코드 검증과 외부 물리 검증의 서로 다른 단계이다. 수학 회귀시험 통과를 실제 패키지 수명 검증 통과로 표시하지 않는다.

### 7.4. 승인 순서 및 필요한 현장 계측

P0: PASS/손상 분리, 검열 원장, package_id/lot_id 보존, 정보 시점 통제. 현재 공개 연구가 정당화하는 구조적 개선이므로 도입 가능.
P1: NASA/IPC 대리 케이스로 검열·생존 계산을 확인하고 SAC305 Mi 원표는 단위/표본구조 확인 후 검열 회귀자료로 보존한다.
P2: 실제 TAKT 재료/형상에 맞춘 전기검사+NDE+파괴분석 실험, 별도의 초기 손상 수준별 신뢰성 시험. 재료 및 형상별 AF 사전 결정.
P3: 낮은 스트레스 holdout과 고장기구 검증을 통과한 모델만 실제 임무별 위험 점수에 연결. 불확실성과 적용 조건을 레버 추천에도 표시한다.

현장비용과 표본 수는 제공되지 않았다. 손상 class 비율, 측정 오차, 가속 지수의 신뢰구간, 실제 보증수명 DPPM 모두 not found. 설계 제안을 실제 수명보장으로 해석해서는 안 된다.

## 8. 조사 범위와 한계

검색 범위: NASA NTRS/NEPP/NESC, NIST Engineering Statistics Handbook, Elsevier/IEEE, SPIE, Wiley/PMC, 대학 저자 공개 PDF, IPC, ECSS 디지털 핸드북, 공공 데이터 카탈로그 및 저자 GitHub. 두 시드 문헌의 신원과 결과를 확인하였다. NASA 시드는 NTRS의 직접 열기 오류 후 동일 저자 원고 공개 사본으로 본문을 읽었고, Shohji 논문은 출판사 초록/일부 본문 및 DOI까지만 확인했다. 전체 유료 본문에서 상세 온도표와 개별 수명은 not found. PDF 스크린샷을 요청했으나 일부(NASA CCGA, Mi 등, AEC, NASA wire bond, IPC)는 캐시 오류로 이미지 확보에 실패하였고 공개 텍스트를 읽었다. NASA CBGA Table 2/Fig. 5 및 Vasudevan/Fan·Fan 등의 주요 스크린샷은 확인했다. 자료의 판본 및 최신 표준 여부는 사용 전 별도 확인한다.

본 보고서의 수치 대조는 기존 공개 데이터로 한 사후적 검증이며 신규 실험, 원시 전기 로그의 전수 재분석, 보정 모델의 독립 블라인드 검증은 수행하지 않았다. 임무 범위 및 목표 제품 물성이 없으므로 절대 수명과 latent DPPM은 채택하지 않는다. 본 보고서에서 선택한 Weibull, 등가연령 누적, 출하 조건부 혼합, H=C/A holdout 및 보수적 이항 비교는 명시적인 설계·분석 선택이다. 사용자가 지정한 기준이 아니며 실제 적용 전 재검토해야 한다.

## 9. 최종 권고–근거 URL 대응표

| ID | 권고 | 판정 및 수용 조건 | 직접 근거 URL |
|---|---|---|---|
| X044-R01 | 전기 PASS와 물리 손상 분리, 합격 시 위험 상태 유지 | 채택; 실험적으로 전기적 정상과 내부 열화 공존 | https://ntrs.nasa.gov/citations/20130010581 ; https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf ; https://ntrs.nasa.gov/citations/20230014536 |
| X044-R02 | 공정–검사–출하–신뢰성 표본의 개체/로트 계보 보존 | 채택 제안; 동일 패키지 분모·정보 시점 통제 | https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm |
| X044-R03 | 본드 pull/shear, SAM, X-ray, 단면 등 물리 계측 추가 | 채택 제안; 검사 파괴성 및 기구 분리 | https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf ; https://nepp.nasa.gov/docuploads/f2ed9134-5d10-48ae-a953eac31069a797/pemqual.pdf |
| X044-R04 | 합격 조건부 혼합 및 Weibull 생존함수 적용 | 구조 채택; p(d), 검사 민감도 및 수명계수 not found | https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://ntrs.nasa.gov/citations/20130010581 |
| X044-R05 | 기구별 CM/NL 및 독립 측정 AF; K/주기 단위 강제 | 조건부 채택; 재료별 원계수와 모형 범위 필요 | https://doi.org/10.1147/rd.133.0266 ; https://doi.org/10.1016/j.microrel.2003.08.015 ; https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_13%20ECTC_3.pdf |
| X044-R06 | 독립 경쟁위험·공유 손상 조건화·원인별 CIF | 가정 명시 후 채택; 상호작용이 있으면 별도 모형 | https://www.itl.nist.gov/div898/handbook/apr/section1/apr181.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm |
| X044-R07 | 우측/구간/current-status 검열 우도와 생존곡선 | 채택; 종료 생존자를 고장 또는 영구 생존 처리 금지 | https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://doi.org/10.1155/2014/807693 |
| X044-R08 | 초기 연속성 PASS 후 고장 자료를 별도 회귀시험으로 등록 | 채택 제안; 패키지 수준과 체인 수준 구별 | https://www.ipc.org/system/files/technical_resource/E7%26S23_01.pdf |
| X044-R09 | NASA C 보정/A 대조 회귀와 새 독립 낮은 스트레스 holdout | 채택 제안; 본 조사 두 고정 후보는 A에서 과대 예측, 제품 모델 검증 보류 | https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf ; https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm |
| X044-R10 | 고장기구 이동, dwell/ramp 실패, 생존밴드 불일치 시 외삽 거절 | 필수 게이트 | https://doi.org/10.1109/TCPMT.2011.2171054 ; https://doi.org/10.1016/j.microrel.2003.08.015 ; https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2005-and-before/Fan%202005_02%20ECTC.pdf |
| X044-R11 | 공개 IGBT 및 재료 피로 데이터는 보조 시험으로만 사용 | 대상/기구 차이 명시; 실제 내부 패키지 계수 not found | https://data.nasa.gov/dataset/insulated-gate-bipolar-transistor-igbt-accelerated-aging ; https://github.com/zhanqi-syt/solder_joints_fatigue_data ; https://doi.org/10.34810/DATA3204 |
| X044-R12 | 제품별 현장 DPPM 및 공정 손상-수명 링크는 독립 검증 전 미발급 | 보류; 실제 제품 재료 및 일치하는 장기자료 not found | https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm ; https://ntrs.nasa.gov/citations/20230014536 |
