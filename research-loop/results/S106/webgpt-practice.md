# S106 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S106 · CVD 전구체 공급량당 막 성장량 — 현장 실무 · 표준 · 벤더 관점

## 0. 조사 범위와 판정 기준

이 보고서는 CVD(chemical vapor deposition)의 막 성장량을 전구체 공급량과 연결하는 축약 모델을 제조 시뮬레이터에 넣기 위한 실무 자료를 정리한다. 기존 일반 조사와 중복되는 학술 모델 목록을 반복하기보다, 다음 자료를 우선했다.

- SEMI·ASTM 표준 카탈로그의 표준 번호·명칭·상태
- VDI/VDE 및 VDA의 계측·측정능력 지침
- Brooks, MKS, INFICON, LayTec 등 장비·계측 벤더의 공개 사양서
- OECD 산업 배출 시나리오 문서
- 공개 공정 매뉴얼과 공정 사례 논문에서 실제로 공개한 온도·압력·유량·증착속도

**중요한 라이선스 범위:** SEMI 표준은 공개 카탈로그의 번호·제목·개정 상태만 참고했다. 유료 표준 본문을 인용하거나 재현하지 않았다. 표준 본문이 제공하는 상세 절차와 허용오차는 해당 표준의 정식 사본으로 확인해야 한다.

### 0.1 가정

1. 대표 화학계는 공개 실무 데이터가 비교적 있는 SiH4/NH3 기반 SiNx 또는 Si3N4 증착으로 둔다.
2. CVD는 단일 공정이 아니다. Thermal LPCVD, PECVD, Cat-CVD, MOCVD는 에너지 전달, 활성종, 기상반응, 압력, 성장률이 다르므로 계수를 서로 옮겨 쓰지 않는다.
3. 한 시뮬레이션 스텝 안에서는 입력 온도·압력·유량을 평균값으로 취급할 수 있다고 가정한다. 실제 가스 체류시간이나 장비 응답이 스텝보다 길면 가스 재고 상태를 별도로 적분한다.
4. 첫 모델은 단일 막 형성 전구체, 일정한 막 조성, 증착 중 식각 없음, 웨이퍼 표면의 평균 성장률을 가정한다. 조성 변화·핵생성 지연·플라즈마 이온 손상·분말 생성은 확장 항목이다.
5. 'not found'는 이번에 검토한 공개 자료에서 해당 항목을 확인하지 못했다는 뜻이다. 전 세계 모든 사내·유료 자료에 해당 내용이 없다는 뜻은 아니다.

### 0.2 먼저 내리는 결론

추천 모델은 **전구체 기체수지 + 표면반응/기체측 물질전달 직렬저항 + 웨이퍼 포집 효율**의 하이브리드다.

- 계측이 부족한 초기 버전은 레시피별 실측 포집 효율 \(\eta_w\) 또는 두께/전구체 공급량 계수를 룩업 테이블로 사용한다.
- 실제 기체 조성·부분압·기하가 확보되면 표면반응속도 \(k_s(T)\)와 기체측 전달계수 \(k_g\)를 분리한다.
- 전구체가 챔버에서 소비된 비율과 웨이퍼 막에 실제 편입된 비율은 분리한다. OECD 산업 문서의 'precursor utilization'을 곧바로 웨이퍼 수율로 쓰면 안 된다.
- 공개 자료만으로 범용 \(k_0\), \(E_a\), \(k_g\), \(\eta_w\)의 보편적 수치 범위를 정할 수는 없다. 공정별로 측정·보정해야 한다.

---

## 1. 공정 경계와 실제 측정량

### 1.1 모델의 경계

권장 경계는 전구체 저장·기화부터 배기까지다.

전구체 실린더 또는 액체 소스 → 버블러/직접액체주입(DLI)/기화기 → MFC와 캐리어 가스 → 가열 공급 배관 → 혼합 매니폴드·샤워헤드 → 반응기 기체 공간 → 웨이퍼·서셉터·챔버 벽 → 배기·펌프·스크러버.

OECD의 반도체 CVD 배출 시나리오 문서는 CVD 설비를 진공 챔버, 가스 공급, 에너지원, 기판 적재 장치, 배기 계통, 공정 제어 장치로 설명한다. 액체 전구체는 에어로졸 또는 기화 챔버를 통해 공급될 수 있다. [R02]

따라서 웨이퍼 막 성장만 계산하더라도 다음 싱크를 구분해야 한다.

- 웨이퍼 표면 증착
- 서셉터·챔버 벽 증착
- 기상 반응 및 부산물 생성
- 배기로 나가는 미반응 전구체
- 기체 공간 및 배관 안의 일시적 재고

Westinghouse의 NASA 공정 매뉴얼은 웨이퍼뿐 아니라 서셉터에도 막이 형성되는 공정을 기술한다. 즉, 반응기 안에서 사라진 전구체 전량이 웨이퍼 막이 되는 것은 아니다. [R01]

### 1.2 필수 입력과 출력

| 구분 | 시뮬레이터 입력·출력 | 단위 | 현장 계측 또는 산출 방법 | 주의점 |
|---|---|---:|---|---|
| 기판 온도 | 웨이퍼 표면 \(T_s\) | K 또는 °C | 방사 온도계/다파장 반사율, 검증된 웨이퍼 온도계측 | 서셉터 온도와 웨이퍼 표면 온도를 동일시하지 않는다 |
| 총압 | \(P_{tot}\) | Pa 또는 Torr | 정전용량식 다이어프램 게이지(CDG) | 게이지 풀스케일과 실제 운전압력의 비율을 기록한다 |
| 전구체 유량 | \(\dot n_{P,in}\) | mol/s | 전구체별 교정 MFC, 기화기/버블러 공급량 | sccm 기준 온도·압력을 저장한다 |
| 반응가스 유량 | \(\dot n_{B,in}\) | mol/s | NH3 등 각 가스의 MFC | 반응가스/전구체 비율도 보존한다 |
| 부분압 | \(p_P,p_B\) | Pa 또는 Torr | RGA/QMS 또는 유량·총압·가스수지로 추정 | MFC 설정값은 챔버 부분압의 직접 측정값이 아니다 |
| RF/플라즈마 | \(W_{RF}\), 전력밀도 | W, W/cm² | RF generator와 매칭 네트워크 로그 | PECVD에만 필요한 공정 입력 |
| 기하·부하 | 웨이퍼 면적, 장수, 간격, 샤워헤드, 유로 | m, m², 개수 | CAD/장비 도면/레시피 | \(k_g\)와 웨이퍼 포집률에 영향 |
| 막 두께 | \(h(x,y)\), 평균 두께 | nm 또는 Å | 엘립소미터, 반사율, 프로파일러 등 | 막의 광학상수·조성·표면 상태를 함께 기록 |
| 막 품질 | 조성, 밀도, 굴절률, 응력, 식각률 | 조성비, g/cm³, 무차원, Pa 등 | XPS/RBS/XRR/타원편광/웨이퍼 곡률/습식 식각 | 두께만 맞아도 조성이 틀리면 모델 검증이 불완전 |

### 1.3 기판 온도: 실제 웨이퍼 온도를 측정해야 한다

실무적으로 중요한 구분은 **웨이퍼 표면 온도와 서셉터·척 설정온도**다.

- VDI/VDE 3511 Blatt 4:2023-07은 산업용 방사 온도계측 지침이다. 방사율과 주변 복사온도가 비접촉 온도측정 오차의 중요한 원인으로 다뤄진다. [__TMP___TMP___TMP___TMP___TMP___TMP_R10____________]
- VDI/VDE 3511 Blatt 4.4:2025-05는 방사 온도계 교정을 다룬다. Blatt 4.6:2025-04는 교정용 복사체의 구성과 사용을 다룬다. [__TMP___TMP___TMP___TMP___TMP___TMP_R10____________]
- LayTec EpiCurve TT는 웨이퍼 선택형 true-temperature 측정, 방사율 보정, 공인 흑체를 이용한 공장 교정, 현장 시스템 교정을 제품 기능으로 제시한다. [R09]
- LayTec EpiCurve TT 데이터시트의 온도 범위는 대형 관측창 구성에서 450~약 1300°C, 좁은 관측창 구성에서 500~약 1400°C이며, 제조사 표기 정확도는 두 구성 모두 ±1 K보다 좋다. 이는 해당 제품·광학 구성의 제조사 사양이지 모든 CVD 장비에서 보장되는 값은 아니다. [R09]
- Westinghouse 매뉴얼은 광학 고온계로 온도를 측정하고, 균일 온도 구간에서 ±5°C 제어를 언급한다. [R01]
- Kim et al.의 VHF-PECVD 사례는 기판 홀더를 80°C로 설정해 기판 표면이 80°C보다 낮게 유지되도록 했다고 기술한다. 따라서 논문 표의 80°C를 직접 측정한 웨이퍼 표면 온도로 해석하면 안 된다. [R03]

**권장 계측 계약**

1. \(T_s\)는 웨이퍼 표면 측정값, \(T_{sus}\)는 서셉터 센서값으로 별도 저장한다.
2. 방사율, 관측창 오염·투과율, 측정 위치, 교정일, 교정 흑체, 측정 파장 수를 함께 기록한다.
3. 광학적으로 측정하기 어려운 조건에서는 계측 웨이퍼 또는 접촉식 기준 센서로 서셉터-웨이퍼 온도 차이를 보정한다.
4. 온도 계측 불확도가 \(E_a\) 추정에 미치는 영향을 별도 전파한다.

### 1.4 부분압: 총압과 MFC 유량만으로 충분하지 않다

MFC가 주는 것은 보통 특정 기준상태에서의 가스 유량 설정값 또는 측정값이다. 챔버 안의 국소 부분압은 기체 혼합, 공급 배관 손실, 기화, 응축, 표면 반응, 기상 반응, 배기 속도에 따라 달라진다.

Brooks 9861 데이터시트는 표준 유량 기준을 0°C와 760 mmHg로 명시하고, 질소 등가 유량 범위와 MFC 성능을 제시한다. 따라서 시뮬레이터는 sccm 숫자만 저장하지 말고 각 MFC의 기준 온도·압력과 가스 보정계수를 저장해야 한다. [R06]

총압은 CDG로 측정한다. MKS 627H 20 Torr 풀스케일 모델의 제조사 사양은 ±0.12% of reading이며 45°C 가열형이다. 저압 측정에는 해당 압력대에 맞는 풀스케일 모델을 선택해야 하며, 실제 적용 정확도는 모델과 교정 조건에 따라 달라진다. [R07]

부분압은 다음 중 하나로 얻는다.

- **직접 계측:** RGA/QMS의 질량 스펙트럼을 가스별 감도계수와 분해 패턴으로 보정한다.
- **간접 추정:** MFC별 몰유량과 총압으로 혼합 몰분율을 추정하고, 챔버 가스수지로 소비·배기·재고를 보정한다.

INFICON Transpector MPH 매뉴얼은 센서가 5×10⁻⁴ Torr(6.7×10⁻² Pa) 미만의 고진공에서 동작한다고 명시한다. 더 높은 공정압력의 기체를 분석하려면 제어 누설 또는 별도 가스 유입 장치를 사용해 샘플 압력을 낮춘다. 센서 출력은 질량 피크의 상대량을 제공하며, 정량 부분압은 가스별 감도와 보정이 필요하다. [R08]

따라서 200 mTorr PECVD 챔버에 RGA 센서를 그대로 연결해 챔버 압력에서 직접 읽는 것으로 모델을 보정하면 안 된다. 샘플링 압력, 감도계수, 질량 간섭, 조각 이온 패턴, 총압 게이지 교정 상태를 같이 기록해야 한다. [R08]

### 1.5 막 두께: 두께 측정 방법과 막 종류를 함께 저장한다

- 엘립소미터는 절연막/Si 기판 등 적합한 광학 조건에서 두께와 굴절률을 함께 추정할 수 있다. 적용 가능한 막·기판 조합과 광학 모델을 확인하고, 정식 표준 본문은 사용 조직이 적법하게 확보한 사본으로 확인한다. [R10]
- SEMI MF576의 현재 카탈로그 명칭은 Si 기판 위 절연막의 두께와 굴절률을 엘립소미터로 측정하는 방법이다. 현재 카탈로그 상태는 MF576-0812, 재승인 1023으로 표시된다. 표준 본문은 이 보고서에서 재현하지 않는다. [R10]
- 엘립소미터 결과는 막의 굴절률 \(n\), 흡수계수 \(k\), 기판 광학상수, 측정 파장, 모델 층 구조에 의존한다. 따라서 SiNx 조성이 변하는 공정에서는 \(n,k\)를 고정한 채 두께만 맞추는 것이 위험하다. Kim et al.은 NH3/SiH4 비율 변화에 따라 N/Si 조성비가 변한다고 보고한다. [R03]
- LayTec EpiCurve TT는 다파장 반사율로 성장률을 분석하고, 여러 위치에서 웨이퍼 내 온도·반사율 균일성을 확인하는 제품 기능을 제시한다. 제조사 표기 성장률 정확도는 ±1%보다 좋고 반사율 노이즈는 통상 ±0.5%보다 좋다. 제조사 사양이며 독립적인 CVD 실험실 검증값은 아니다. [R09]
- NIST의 SiO2/Si 엘립소미터 기준물질 보고서는 54.9 nm, 98.9 nm, 203.3 nm 산화막 두께 수준에 대해 각각 약 ±0.5 nm, ±0.5 nm, ±0.6 nm의 1표준편차 수준 한계를 제시한다. 이는 SiO2/Si 기준물질 결과이지 SiNx 막 두께의 불확도가 아니다. [__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10__________________]

**권장 측정 출력**

- 평균 두께 \(\bar h\)
- 웨이퍼 내 표준편차와 최대-최소 범위
- 중심·중간·가장자리 위치별 두께
- 측정법, 광학 모델, \(n,k\), 파장, spot size, 교정 웨이퍼, 측정 반복 수
- 가능하면 독립적인 step-height 프로파일러 또는 XRR/단면 측정으로 엘립소미터 모델 편향을 점검

---

## 2. 표준·지침이 실제로 다루는 범위

### 2.1 확인한 표준과 실무 지침

| 기관 | 문서 | 공개 카탈로그에서 확인한 상태/범위 | CVD 모델에 주는 의미 |
|---|---|---|---|
| SEMI | E56 | Thermal MFC의 정확도·선형성·반복성 관련 시험법 제목으로 현행 카탈로그에 등재 | MFC 정확도 메타데이터를 확보할 때 참조. 막 성장 반응계수 표준은 아님 |
| SEMI | E17 | MFC 과도특성 시험 관련 문서 | 유량 설정값 변경 후 응답시간을 시뮬레이터에 반영할 때 참조 |
| SEMI | E16 | MFC 누설률 관련 문서 | 전구체 공급 경계의 누설·손실 관리 |
| SEMI | F113 | 가스 공급 시스템에 사용되는 압력 변환기 시험법 제목으로 등재 | 압력 계측기 사양·검증 문서 연결 |
| SEMI | MF576-0812, 재승인 1023 | Si 기판 위 절연막의 엘립소미터 두께·굴절률 측정법, 현행 카탈로그 | SiNx 같은 절연막 두께 계측의 출발점. 모든 막 재료에 자동 적용되지는 않음 |
| SEMI | MF1618-1110, 재승인 0322 | 반도체 웨이퍼 위 박막 균일도 측정법 제목으로 현행 카탈로그에 등재 | 웨이퍼 맵과 균일도 기록의 표준 참조 |
| SEMI | MF399-00a | 헤테로에피택시 또는 폴리실리콘 층 두께 측정법, 2010년 철회된 역사 문서 | 폴리실리콘 두께의 현행 대체 SEMI 방법은 공개 카탈로그 검색에서 not found |
| ASTM | CVD 성장률·전구체 편입률의 표준 시험법 | 이번에 검토한 공개 자료에서 not found | CVD 전구체당 막 성장 계수의 표준 번호는 확인하지 못함 |
| VDI/VDE | 3511 Blatt 4:2023-07 | 산업 방사 온도계측 | 웨이퍼 온도계측의 방사율·환경복사·계측오차 관리 |
| VDI/VDE | 3511 Blatt 4.4:2025-05 | 방사 온도계 교정 | pyrometer 교정·추적성 확보 |
| VDI/VDE | 3511 Blatt 4.6:2025-04 | 교정용 복사체 구성·사용 | 비접촉 온도계 교정 인프라 |

| VDA | VDA 5.3(2024) | 광학 센서 및 이미지 처리 시스템의 측정능력 | 광학 계측의 교차 산업 참고자료. CVD 반응계수 표준은 아님 |
| ISO/IEC 관련 | ISO/IEC 17025, ILAC P10/P14/G8 | 시험·교정 역량, 측정소급성, 교정 불확도, 의사결정 규칙을 다루는 체계 | 측정값의 추적성과 적합판정 규칙에 사용. CVD 반응속도 상수를 정의하지 않음 |

표준 카탈로그 링크: SEMI E56 [__TMP___TMP_R10____], E17 [__TMP___TMP___TMP_R10______], E16 [__TMP___TMP___TMP___TMP_R10________], F113 [__TMP___TMP___TMP___TMP___TMP_R10__________], MF576 [R10], MF1618 [__TMP_R10__], MF399 [__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10______________________]; ASTM F576 [R10]; VDI/VDE 3511 [__TMP___TMP___TMP___TMP___TMP___TMP_R10____________]; VDA 5.3 [__TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10______________]; ILAC P10/P14/G8 [__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10________________].

**표준화의 공백:** 이번에 검토한 공개 표준 카탈로그에서 CVD의 전구체 투입량당 막 성장량, 웨이퍼 포집 효율 \(\eta_w\), 표면반응 \(k_0,E_a\), 기체측 전달계수 \(k_g\)를 정해 주는 범용 시험법 또는 계수 표준은 not found. 확인된 표준은 주로 유량계·압력계·온도계·막 두께·균일도·측정능력의 관리에 초점을 둔다.

### 2.2 표준을 모델에 연결하는 방법

표준 번호만 저장하지 말고 계측값에 다음 메타데이터를 붙인다.

- 교정기관, 교정일, 다음 교정일, 교정 범위
- 측정기 모델·일련번호·펌웨어·센서 범위
- 가스 종류, 가스 보정계수, sccm 기준 온도·압력
- 총압 게이지 풀스케일, 측정점, 정확도, warm-up
- pyrometer 파장·방사율 모델·관측창 상태·교정 기준
- 엘립소미터 층 모델·\(n,k\)·파장·spot size·기준 웨이퍼
- 반복 측정 수, 웨이퍼 위치, 원시 측정값, 평균·표준편차

Brooks 9861 데이터시트는 MFC 정확도와 반복성을 SEMI E56-96에, settling time을 SEMI E17-91에 연결하고, 유량 기준상태를 0°C·760 mmHg로 명시한다. 이 문서는 구판 SEMI 번호를 인용하므로, 구매·교정 계약에서는 해당 장비 문서의 판본과 현행 표준 카탈로그를 따로 확인해야 한다. [R06]

---

## 3. 권장 축약 모델과 지배 방정식

### 3.1 공급량에서 막 두께까지의 두 가지 효율

서로 다른 두 비율을 분리한다.

**챔버 전구체 소비율(공정 이용률)**

정상상태에서 단일 전구체 P에 대해

\[
U_{proc} = 1 - \frac{\dot n_{P,out}}{\dot n_{P,in}}
\]

- \(\dot n_{P,in}\): 반응기 입구 전구체 몰유량, mol/s
- \(\dot n_{P,out}\): 배기로 빠져나가는 미반응 전구체 몰유량, mol/s

이 값은 웨이퍼뿐 아니라 서셉터·챔버 벽·기상반응에서 소비된 전구체를 포함할 수 있다.

**웨이퍼 포집 효율**

막 화학식 단위 1 mol을 만드는 데 전구체 P가 \(\alpha_P\) mol 필요하다고 정의하면,

\[
\eta_w =
\frac{\alpha_P n_{film,wafer}}{n_{P,in}}
=
\frac{\alpha_P \rho_f A_w h}{M_f n_{P,in}}
\]

- \(n_{film,wafer}\): 웨이퍼에 형성된 막의 몰수, mol
- \(\rho_f\): 막 밀도, kg/m³
- \(A_w\): 증착된 웨이퍼 표면적, m²
- \(h\): 평균 막 두께, m
- \(M_f\): 막 화학식 단위의 몰질량, kg/mol
- \(\alpha_P\): 막 1 mol당 소비되는 전구체 P의 몰수, mol/mol
- \(n_{P,in}\): 증착 구간에 공급된 전구체 P 총 몰수, mol

웨이퍼가 여러 장이면 분자에 모든 웨이퍼의 막 질량을 합산한다. 한 장만 모델링할 때는 그 웨이퍼의 실제 증착 면적을 사용한다.

일반적으로 \(0 \le \eta_w \le U_{proc} \le 1\)로 둘 수 있는 것은 전구체가 한 종류이고, 다른 Si 공급원이 없으며, 기체·벽 재고 변화가 없거나 보정되었을 때다. 재고 변화가 있으면 순간 구간에서 이 부등식이 깨져 보일 수 있으므로 누적 수지로 계산한다.

Si3N4를 SiH4와 NH3로 만든다고 가정하면 대표 화학량론은

\[
3SiH_4 + 4NH_3 \rightarrow Si_3N_4 + 12H_2
\]

따라서 SiH4를 막 형성 전구체로 볼 때 \(\alpha_{SiH4}=3\)이다. 실제 SiNx 조성이 바뀌면 \(M_f\), \(\rho_f\), \(\alpha_P\)도 함께 갱신해야 한다. Kim et al.은 NH3/SiH4 비율에 따라 N/Si가 변한다고 보고했으므로, 모든 레시피에 고정된 Si3N4 조성을 적용하면 안 된다. [R03]

### 3.2 MFC 유량을 몰유량으로 변환

MFC가 표준 체적유량 \(Q_{std}\)를 보고하면,

\[
\dot n_i = \frac{P_{std} Q_{std,i}}{R T_{std}}
\]

- \(\dot n_i\): 성분 i의 몰유량, mol/s
- \(P_{std}\): MFC가 사용하는 기준압력, Pa
- \(Q_{std,i}\): 기준상태 체적유량, m³/s
- \(T_{std}\): MFC 기준온도, K
- \(R\): 기체상수, Pa·m³/(mol·K)

Brooks 9861 예시는 \(T_{std}=273.15\) K, \(P_{std}=760\) mmHg를 명시한다. 이 값은 그 제품의 기준이다. 다른 MFC에 같은 기준을 자동 적용하지 않는다. [R06]

혼합가스가 반응기 입구까지 반응·응축 없이 도달한다고 가정하면,

\[
y_P = \frac{\dot n_{P,in}}{\sum_i \dot n_{i,in}},
\qquad
p_{P,in}=y_P P_{tot}
\]

이는 반응기 입구의 추정 부분압이다. 챔버 내부의 국소 \(p_P\)는 반응·표면소비·배기·혼합 때문에 달라질 수 있다. 실제 측정 또는 가스수지가 없으면 \(p_{P,in}\)을 \(p_{P,surface}\)로 부르면 안 된다.

### 3.3 기체 공간의 전구체 수지

가스 재고를 상태변수로 유지하면,

\[
\frac{d n_{P,g}}{dt}
=
\dot n_{P,in}
-
\dot n_{P,out}
-
A_w J_{P,w}
-
A_{wall}J_{P,wall}
-
V_g r_{P,gas}
\]

- \(n_{P,g}\): 기체 공간 안 전구체 P의 몰수, mol
- \(A_w\): 웨이퍼 증착 면적, m²
- \(J_{P,w}\): 웨이퍼 표면 전구체 소비 플럭스, mol/(m²·s)
- \(A_{wall}\): 챔버 벽·서셉터의 유효 증착 면적, m²
- \(J_{P,wall}\): 벽면 전구체 소비 플럭스, mol/(m²·s)
- \(V_g\): 기체 공간 부피, m³
- \(r_{P,gas}\): 기상 전구체 소비율, mol/(m³·s)

첫 구현에서 벽면·기상 항을 직접 풀지 못하면 하나의 유효 손실계수로 묶되, 그 값이 웨이퍼 포집 효율과 혼동되지 않도록 한다.

### 3.4 표면반응과 기체측 물질전달

표면반응이 1차라고 놓으면,

\[
J_{P,s}=k_s(T_s) C_{P,s}
\]

\[
k_s(T_s)=k_0\exp\left(-\frac{E_a}{R T_s}\right)
\]

- \(J_{P,s}\): 표면에서 전구체 소비 플럭스, mol/(m²·s)
- \(k_s\): 표면반응 속도계수, m/s
- \(C_{P,s}\): 표면 근처 전구체 농도, mol/m³
- \(k_0\): 전지수 인자, m/s
- \(E_a\): 활성화에너지, J/mol
- \(T_s\): 실제 웨이퍼 표면온도, K

기체측 전달은,

\[
J_{P,g}=k_g(C_{P,b}-C_{P,s})
\]

\[
k_g=\frac{Sh\,D_{P,g}}{L_c}
\]

- \(k_g\): 기체측 물질전달계수, m/s
- \(C_{P,b}\): 경계층 바깥 벌크 기체 농도, mol/m³
- \(D_{P,g}\): 기체 내 전구체 확산계수, m²/s
- \(Sh\): Sherwood 수, 무차원
- \(L_c\): 특성길이, m

기체가 이상기체에 가깝다면 \(C_{P,b}=p_{P,b}/(RT_g)\)로 둔다. \(Sh\)는 유동·기하·Reynolds 수·Schmidt 수에 의존한다. 기하가 없으면 \(k_g\)를 레시피별 유효계수로 식별하되, 다른 반응기 형상에 옮겨 쓰지 않는다. ANSYS Fluent의 CVD 관련 이론 문서는 기체종 수송과 벽면 표면반응을 별도 모델링하는 접근을 제공한다. [R05]

정상상태에서 표면반응 플럭스와 기체측 전달 플럭스가 같다고 놓으면,

\[
J_P =
\frac{k_g k_s}{k_g+k_s}C_{P,b}
=
\frac{C_{P,b}}{1/k_g+1/k_s}
\]

이 식이 추천하는 직렬저항 축약식이다.

- \(k_s \ll k_g\): 표면반응 지배. 온도 변화에 민감하고 유량 변화에는 상대적으로 둔감하다.
- \(k_g \ll k_s\): 기체측 전달 지배. 유량·압력·유로·경계층에 민감하고 온도에 대한 표면반응 민감도는 약해진다.
- \(k_s \approx k_g\): 혼합 지배. 두 계수를 모두 유지해야 한다.

표면 흡착 포화나 반응가스 경쟁흡착이 관찰되면 단순 1차식 대신 Langmuir형 항을 추가할 수 있다.

\[
J_{P,s}
=
k_s(T_s)
\frac{K_P p_P}
{1+K_P p_P+\sum_j K_jp_j}
\]

여기서 \(K_P,K_j\)는 흡착 평형계수이며, 압력 단위가 Pa이면 \(K\) 단위는 Pa⁻¹이다. 이 항은 초기 기본 모델의 필수항이 아니라, 유량비 변화에 따른 포화·경쟁흡착 데이터가 확인될 때 넣는 확장항이다. [R05]

### 3.5 막 두께 성장률과 이산시간 갱신

막 1 mol을 만드는 데 전구체 P가 \(\alpha_P\) mol 필요하면,

\[
\frac{dh}{dt}
=
\frac{M_f}{\rho_f \alpha_P}J_P
\]

- \(M_f\): 막 화학식 단위의 몰질량, kg/mol
- \(\rho_f\): 막 밀도, kg/m³
- \(\alpha_P\): mol P/mol film
- \(J_P\): mol P/(m²·s)
- \(dh/dt\): m/s

이산시간 스텝 k에서 입력이 거의 일정하면,

\[
h_{k+1}
=
h_k+
\Delta t
\frac{M_f}{\rho_f \alpha_P}
\bar J_{P,k}
\]

가스 재고를 유지할 때는,

\[
n_{P,g,k+1}
=
n_{P,g,k}
+
\Delta t
\left(
\dot n_{P,in,k}
-
\dot n_{P,out,k}
-
A_wJ_{P,w,k}
-
A_{wall}J_{P,wall,k}
-
V_g r_{P,gas,k}
\right)
\]

스텝 안에 MFC 설정이 바뀌거나 플라즈마 점화·퍼지·온도 램프가 있으면 한 스텝 평균값 하나로 뭉개지 말고 내부 서브스텝 또는 구간별 입력 이력을 사용한다. Brooks 9861의 settling time은 2% 이내 기준 Fast Start ≤1.0 s로 명시되어 있지만, 이 값은 MFC 응답이며 챔버 가스 체류시간이나 표면 반응의 안정화 시간을 대신하지 않는다. [R06]

### 3.6 가장 단순한 '공급량당 막 성장' 지표

데이터가 적을 때 레시피별 실측 지표로 다음을 저장한다.

\[
Y_{h/P}
=
\frac{\Delta h}{\int_{t_0}^{t_1}\dot n_{P,in}(t)\,dt}
\]

단위는 m/mol per wafer다. MFC 표준상태를 몰유량으로 변환할 수 없으면 임시로 nm/(sccm·min) 지표를 쓸 수 있지만, 이를 물리적 몰수율이라고 부르면 안 된다.

\[
\eta_w =
\frac{\alpha_P \rho_f A_w \Delta h}
{M_f\int_{t_0}^{t_1}\dot n_{P,in}(t)\,dt}
\]

이 \(\eta_w\)가 실제로 원하는 웨이퍼 포집 효율이다. 반면 배기 전후 유량 차이로 계산한 \(U_{proc}\)는 벽면·서셉터·기상반응 소비를 포함한다.

---

## 4. 공개된 공정 데이터와 실무 계수 범위

### 4.1 공개 공정 곡선 요약

| 자료 | 공정 조건 | 공개된 성장률·계수 | 원자료 위치 | 계측 불확도 및 한계 |
|---|---|---|---|---|
| Westinghouse, NASA CR 108332 (1970) | Pyrolytic Si3N4, 775~975°C, 3.5% SiH4/N2 혼합가스 37 또는 90 mL/min, NH3 12.4 또는 20.4 L/min, N2 0 또는 8 L/min, 총 유량 20~30 L/min | 서로 다른 SiH4 혼합가스 유량에 대해 온도별 성장률 곡선 2개를 공개 | PDF Fig. 2, 인쇄 쪽수 7 | 광학 고온계 온도 제어 ±5°C. 1.3 inch 웨이퍼의 막 두께 편차 약 ±150 Å 언급. Talysurf/Tolansky 두께 측정. 두께계·유량계의 측정 불확도, 총압·부분압은 not found. 개별 곡선 원시 수치표는 not found |
| Kim et al., Scientific Reports (2017) | VHF-PECVD SiNx, 홀더 80°C, 200 mTorr, RF 전력밀도 1500 mW/cm², SiH4 100 sccm, NH3 100~350 sccm | NH3/SiH4 = 1.0~3.5에서 335~443 nm/min; 본문은 3.0:1에서 430 nm/min을 별도로 보고 | 본문 표와 Fig. 4, PDF 쪽수 4~5 | 웨이퍼별 5점 평균, 챔버 내 6개 위치의 웨이퍼 측정. 두께 측정 장비·정확도·불확도는 not found. 80°C는 홀더 설정이고 표면은 그보다 낮다고 기술 |
| Kang et al., Crystals (2020) | Cat-CVD SiNx, 척/기판 온도 150~400°C, 촉매 와이어 1600~1730°C, 압력 2~8 Pa, NH3/SiH4 유량비 약 5~50 | 표 1의 개별 조건에서 0.30~1.20 Å/s, 즉 1.8~7.2 nm/min | Table 1, PDF 쪽수 2; Fig. 2, 쪽수 3 | 절대 sccm, 막 두께 측정기, 계측 불확도는 not found. 여러 조건이 함께 바뀌어 단일 인자 효과를 분리하기 어려움 |
| OECD ESD No. 35 (2015) | 반도체 CVD 전구체 사용·배출 시나리오 | 일반 CVD 공정 이용률의 대략적 추정 30~50%; PECVD silane 이용률은 문헌에서 6~94%로 넓게 인용 | 본문 CVD utilization 설명, PDF 쪽수 30대 | 공정 이용률이며 웨이퍼 포집 효율이 아님. 30~50%는 공학적 추정치, 6~94%는 인용 문헌의 광범위한 값 |
| LayTec EpiCurve TT 제조사 자료 | 에피택시/MOCVD 계열의 광학 in-situ 성장률·온도 모니터 | 성장률 정확도 better than ±1%; 온도 정확도 better than ±1 K; 반사율 노이즈 typically better than ±0.5% | 2024 데이터시트 표, 2쪽 | 제조사 사양. 모든 thermal LPCVD/PECVD 반응기에 대한 독립 검증값은 아님 |

출처: NASA 매뉴얼 [R01], OECD [R02], Kim et al. [R03], Kang et al. [R04], LayTec [R09].

### 4.2 NASA Westinghouse 공정 매뉴얼: 온도와 전구체 유량을 함께 바꾼 공개 곡선

Westinghouse Electric Corporation의 NASA CR 108332는 pyrolytic silicon nitride 공정 매뉴얼이다. 3.5% SiH4/N2 혼합가스의 두 공급 유량(37, 90 mL/min)을 사용해 775~975°C 온도 범위의 증착속도 곡선을 Fig. 2에 제시한다. NH3 유량, 질소 유량, 총 유량 등도 별도로 기술한다. [R01]

실무적으로 유용한 점:

- 온도만이 아니라 전구체 혼합가스 유량을 별도 조건으로 제시한다.
- 온도는 광학 고온계로 측정하고 균일 구간의 제어 편차를 ±5°C로 기술한다.
- 두께는 Talysurf/Tolansky 방식으로 측정한다고 기술한다.
- 웨이퍼뿐 아니라 서셉터 표면에도 막이 형성된다.
- 매뉴얼은 테스트한 NH3/N2 조건 범위에서 이들 유량 변화가 증착률에 미치는 영향이 작았다고 기술한다. 이는 이 장비·화학계의 관찰이지 일반적인 CVD 법칙은 아니다.

**not found:** Fig. 2의 원시 수치표, 유량계 교정 불확도, 총압, SiH4 부분압, 두께 측정기의 절대 정확도는 공개 문서에서 확인하지 못했다. 따라서 이 자료는 온도·유량 의존성의 실무 사례로는 쓸 수 있지만, 독립적인 \(k_s\), \(k_g\), \(\eta_w\) 식별 자료로 쓰기에는 부족하다. [R01]

### 4.3 VHF-PECVD SiNx: co-reactant 유량비가 막 성장률과 조성을 함께 바꾼다

Kim et al. (2017), Scientific Reports 7, 13585는 VHF-PECVD SiNx 공정의 공개 사례다. SiH4는 100 sccm으로 고정하고 NH3를 100~350 sccm으로 바꾸며, 홀더 80°C, 200 mTorr, RF 전력밀도 1500 mW/cm² 조건을 제시한다. [R03]

| NH3/SiH4 | NH3 유량 (sccm) | SiH4 유량 (sccm) | 성장률 (nm/min) | 100 sccm SiH4 기준 레시피 계수 |
|---:|---:|---:|---:|---:|
| 1.0 | 100 | 100 | 335 | 3.35 nm/min per 100 sccm |
| 3.0 | 300 | 100 | 430 | 4.30 nm/min per 100 sccm |
| 3.5 | 350 | 100 | 443 | 4.43 nm/min per 100 sccm |

논문은 전체 곡선의 성장률 범위와 3.0:1의 값을 본문에 보고하지만, 모든 유량비의 원시 숫자표는 제공하지 않는다. 위 표는 본문에 명시된 양 끝값과 3.0:1 값만 옮겼다. [R03]

이 표의 마지막 열은 물리적인 molar yield가 아니라, 논문에 보고된 고정 SiH4 유량에서 계산한 레시피별 정규화 지표다. 논문에서 sccm 기준상태를 확인하지 못했으므로 mol/s로 변환하지 않았다. [R03]

이 사례의 핵심은 다음과 같다.

- SiH4 공급량이 일정해도 NH3/SiH4 비율에 따라 성장률이 335~443 nm/min으로 변한다.
- 논문은 N/Si 조성비가 NH3/SiH4 비율에 따라 변하며, 3:1 조건에서 N/Si 약 1.33의 Si3N4 조성에 도달한다고 보고한다.
- 따라서 막 조성·밀도·몰질량을 고정한 단일 전구체-두께 계수는 유량비 전 구간에 적용할 수 없다.
- 300 mTorr 이상에서 입자 생성이 관찰되어 200 mTorr 조건을 선택했다고 보고한다. 이 300 mTorr는 이 장비·레시피의 관찰 경계이지 PECVD 전체의 보편적 한계는 아니다.
- 웨이퍼별 5점 평균과 6개 위치 측정을 사용했지만, 두께 측정 장비·교정·반복성·불확도는 not found. [R03]

### 4.4 Cat-CVD: 온도·압력·유량비가 함께 움직이는 공정창

Kang et al. (2020), Crystals 10(9), 842는 AlGaN/GaN-on-Si HEMT용 catalytic-CVD SiNx passivation 공정 사례다. Table 1은 척/기판 온도, 촉매 와이어 온도, 압력, NH3/SiH4 비율과 증착률을 함께 제시한다. [R04]

논문은 0.7 mm 텅스텐 촉매 와이어를 기판에서 약 70 mm 떨어뜨린 장치 구성을 설명하고, 와이어 온도는 저항으로 모니터링한다. 공개 표의 범위는 다음과 같다.

- 척/기판 온도: 150~400°C
- 촉매 와이어 온도: 1600~1730°C
- 압력: 2~8 Pa
- NH3/SiH4 유량비: 약 5~50
- 증착률: 0.30~1.20 Å/s(1.8~7.2 nm/min)

이 숫자는 연속적으로 검증된 직사각형 운전창이 아니라, 논문 표에 기록된 개별 실험점의 범위다. 절대 sccm 유량, 전구체 몰유량, 웨이퍼 표면 온도 계측 불확도, 막 두께 계측기의 교정 정보는 not found. 여러 조건이 동시에 변하므로 이 표만으로 단일 \(k_s\) 또는 \(k_g\)를 역산하면 안 된다. [R04]

### 4.5 OECD 전구체 이용률: 웨이퍼 수율로 오해하지 말 것

OECD의 2015년 반도체 CVD 배출 시나리오 문서는 일반 CVD 공정의 전구체 이용률을 30~50% 정도로 추정하고, PECVD silane 이용률은 문헌에서 6~94%의 넓은 범위를 인용한다. 이 문서는 배출량 산정을 위한 공정 이용률 자료이지, 웨이퍼 막에 편입되는 전구체 비율을 직접 측정한 자료가 아니다. [R02]

따라서 다음과 같이 사용한다.

- 배기 전후 전구체 소비율 \(U_{proc}\)의 초기 범위 또는 시나리오 민감도에는 참고할 수 있다.
- 웨이퍼 포집 효율 \(\eta_w\)의 기본값으로 사용하면 안 된다.
- 공정·장비·화학계별 실측이 없으면 넓은 불확실성 범위를 유지한다.

### 4.6 계측기 사양에서 얻을 수 있는 실무 수치

| 장비 | 공개 제조사 사양 | 시뮬레이터 반영 |
|---|---|---|
| Brooks 9861 고온 MFC | 35~100% FS에서 ±1% setpoint, 35% FS 미만에서 ±0.35% FS; 반복성 ±0.15% FS; Fast Start settling time ≤1.0 s; 표준유량 기준 0°C·760 mmHg | 유량 입력에 장비 정확도·기준상태·settling time을 보존 |
| MKS 627H Baratron | 20 Torr 풀스케일 모델 ±0.12% reading; 45°C 가열형. 저압 측정은 압력대에 맞는 풀스케일 모델을 별도 선택 | 압력 입력의 풀스케일·온도·warm-up·교정 정보를 보존 |
| INFICON Transpector MPH | 센서 동작 압력 <5×10⁻⁴ Torr; controlled leak/별도 가스 유입으로 더 높은 공정압력 시료 분석 가능; EM 구성에서 100 AMU 센서의 최소 검출 부분압 사양 2×10⁻¹⁵ Torr | 부분압 분석은 샘플 압력과 가스별 감도 보정이 갖춰진 경우에만 정량값으로 인정 |
| LayTec EpiCurve TT | 성장률 정확도 better than ±1%; 온도 정확도 better than ±1 K; 반사율 노이즈 typically better than ±0.5% | in-situ 성장률·온도 계측의 벤더 기준선으로 사용하되, 해당 반응기에서 별도 검증 |

출처: Brooks [R06], MKS [R07], INFICON [R08], LayTec [R09].

---

## 5. 계수 범위와 모델이 실패하는 운전영역

### 5.1 공개 자료로 정할 수 있는 계수

| 계수/지표 | 공개 자료에서 확인한 범위 | 조건 | 해석 |
|---|---:|---|---|
| VHF-PECVD SiNx의 레시피 성장률 | 335~443 nm/min | 80°C 홀더, 200 mTorr, 1500 mW/cm², SiH4 100 sccm, NH3 100~350 sccm | co-reactant 비율 의존성을 보여 주는 레시피 데이터 |
| VHF-PECVD 정규화 계수 | 3.35~4.43 nm/min per 100 sccm SiH4 | 위 조건, SiH4 고정 | molar yield가 아닌 sccm 기준 경험계수 |
| Cat-CVD SiNx 성장률 | 0.30~1.20 Å/s | 척 150~400°C, 와이어 1600~1730°C, 압력 2~8 Pa, 유량비 5~50 | 서로 다른 Cat-CVD 조건의 개별 실험점 범위 |
| CVD 공정 전구체 이용률 | 30~50% 추정 | OECD 배출 시나리오의 일반 CVD 추정 | 웨이퍼 편입률이 아닌 공정 소비율 |
| PECVD silane 이용률 | 6~94% 인용 범위 | OECD가 인용한 문헌 범위 | 공정별 편차가 매우 크며 범용 기본값으로 부적절 |
| MFC 정확도 예 | ±1% setpoint 또는 ±0.35% FS | Brooks 9861, FS 구간별 | 장비 사양이지 전구체 몰유량의 전체 불확도는 아님 |
| 총압 게이지 정확도 예 | ±0.12% reading | MKS 627H, 1 Torr 이상 범위 | 게이지 정확도이지 부분압 정확도는 아님 |
| in-situ 성장률 계측 예 | better than ±1% | LayTec EpiCurve TT 제조사 사양 | 벤더 사양이며 공정별 독립 검증 필요 |

출처: [R02][R03][R04][R06][R07][R09].

### 5.2 공개되지 않은 물리 계수

다음 계수의 범용 공개 범위는 not found.

- SiH4/NH3 공정의 장비 독립적인 표면반응 \(k_0\)
- 장비·압력·기하와 분리된 범용 활성화에너지 \(E_a\)
- 웨이퍼 경계층의 범용 \(k_g\)
- 웨이퍼에 실제 편입되는 전구체 비율 \(\eta_w\)
- 챔버 벽·서셉터·배기 손실을 분리한 독립 수지 계수

논문이 성장률을 보고했다고 해서 이 계수들이 식별되는 것은 아니다. 부분압·실제 웨이퍼 온도·반응기 기하·유량 기준상태·막 조성·밀도·두께 측정 불확도가 함께 있어야 분리 추정이 가능하다.

### 5.3 모델이 실패하거나 재보정이 필요한 조건

| 조건 | 실패 이유 | 최소 대응 |
|---|---|---|
| 다른 CVD 방식으로 이동 | Thermal LPCVD, PECVD, Cat-CVD, MOCVD는 활성종과 에너지 전달이 다름 | 공정군별 어댑터와 계수 분리 |
| 기판 온도 대신 서셉터 온도 사용 | 실제 \(T_s\)와 차이가 나 Arrhenius 항이 틀어짐 | 웨이퍼 표면 온도 측정 또는 차이 보정 |
| MFC sccm을 실제 부분압으로 간주 | 표준상태·가스보정·혼합·반응·배기·응축이 누락 | MFC 기준상태와 기체수지 또는 RGA 보정 |
| co-reactant 비율에 따라 막 조성이 바뀜 | \(M_f,\rho_f,\alpha_P\)가 일정하지 않음 | 조성/밀도 상태를 추가하거나 조성별 계수 테이블 |
| 높은 전구체 농도에서 표면 포화 | 1차 표면반응식이 더 이상 성립하지 않음 | Langmuir형 피복률 항 또는 경험 포화함수 |
| 고온에서 표면반응이 빨라져 전달 제한 발생 | 단일 Arrhenius 식이 성장률을 과대예측할 수 있음 | 직렬저항식으로 \(k_s\)와 \(k_g\) 분리 |
| 저압에서 희박기체 효과가 커짐 | 연속체/no-slip 물질전달 상관식이 부정확 | Knudsen 수를 계산하고 slip/transition 모델 검토 |
| 샤워헤드·웨이퍼 장수·간격 변경 | 유속, 경계층, 체류시간, 유량 분포 변화 | \(k_g\) 재식별 또는 유동 해석 결과 사용 |
| 챔버 벽 상태·seasoning·청소 상태 변화 | 벽면 전구체 소비와 재방출이 바뀜 | 벽면 손실 상태변수 또는 레시피별 재보정 |
| 기상 핵생성·분말·입자 생성 | 단순 표면증착 수지에서 기상 반응·입자 손실 누락 | 기상반응/입자 모델 또는 운전창 제한 |
| 플라즈마 전력·매칭·이온 에너지 변화 | 열적 Arrhenius만으로 플라즈마 활성종 생성과 표면 반응을 설명할 수 없음 | RF/플라즈마 상태를 독립 입력으로 추가 |

ANSYS Fluent 문서는 저압 CVD에서 Knudsen 수에 따라 연속체·slip·희박기체 영역을 구분해야 한다고 설명한다. 일반적인 구분은 Kn < 0.01 연속체, 0.01~0.1 slip, 그보다 큰 영역은 전이/희박기체 효과를 검토하는 방식이다. 실제 임계와 필요한 방정식은 특성길이·기체·온도·압력에 따라 달라진다. [R05]

Kim et al.의 VHF-PECVD 사례에서는 300 mTorr 이상에서 입자 생성이 관찰되었다. 이는 해당 공정 조건의 상한 관찰이지, 다른 PECVD의 공통 압력 한계가 아니다. [R03]

---

## 6. held-out 검증 사례와 사전 허용오차

### 6.1 공개 데이터로 가능한 hold-out

Kim et al.의 VHF-PECVD 자료는 SiH4 100 sccm 고정, 홀더 80°C, 200 mTorr, RF 전력밀도 1500 mW/cm²에서 NH3 유량비를 바꾼 성장률을 공개한다. 2.5:1에서 396 nm/min, 3.5:1에서 443 nm/min이며, 3.0:1에서 보고된 값은 430 nm/min이다. [R03]

다음은 공개 표의 한 점을 가린 뒤 단순 보간으로 예측하는 **문헌 내부 hold-out** 예시다. 동일 논문 실험군에서 나온 점이므로 독립 외부 검증은 아니다.

**학습에 사용하는 입력점**

- NH3/SiH4 = 1.0, 성장률 335 nm/min
- NH3/SiH4 = 3.5, 성장률 443 nm/min

**가리는 입력점**

- NH3/SiH4 = 3.0
- SiH4 = 100 sccm
- NH3 = 300 sccm
- 홀더 = 80°C
- 챔버 압력 = 200 mTorr
- RF 전력밀도 = 1500 mW/cm²
- 증착 시간 = 60 s

**예측 모델**

양 끝점 사이 선형 보간을 사용한다.

\[
\hat r(3.0)
=335+(443-335)\frac{3.0-1.0}{3.5-1.0}
=421.4\ \mathrm{nm/min}
\]

60초 동안의 예측 두께는,

\[
\hat h = 421.4\ \mathrm{nm/min}\times 1\ \mathrm{min}
=421.4\ \mathrm{nm}
\]

논문에 공개된 3.0:1 결과는 430 nm/min이고 1분 증착 결과는 약 430 nm다. 따라서,

\[
e_h = \hat h-h_{meas}
=421.4-430
=-8.6\ \mathrm{nm}
\]

\[
e_{rel}=\frac{-8.6}{430}\times100
\approx -2.0\%
\]

이 결과는 공개된 양 끝점만으로 중간 유량비의 성장률을 보간하는 간단한 레시피 모델의 문헌 내부 hold-out이다. 중간 유량비의 원시 숫자표는 not found이며, 논문에 보고된 3.0:1 값만 hold-out 관측값으로 사용했다. 하지만 \(k_s\)와 \(k_g\)를 독립적으로 검증하지는 않는다. 논문에서 두께 측정기와 불확도가 not found이므로, 이 오차만으로 물리 모델의 적합/부적합 판정을 내릴 수 없다. [R03]

### 6.2 실제 독립 검증을 위한 입력 이력

위의 3.0:1 조건을 새 웨이퍼/새 실험에서 독립적으로 실행한다.

| 구간 | 입력 이력 |
|---|---|
| 준비 | 웨이퍼 로딩, 가스 라인 안정화, 홀더 80°C 설정, 압력 200 mTorr 설정. 안정화 시간은 장비별로 계측하고 고정 |
| 증착 | SiH4 100 sccm, NH3 300 sccm, RF 전력밀도 1500 mW/cm², 60 s |
| 종료 | RF 정지, 전구체 차단, 퍼지. 퍼지 유량·시간은 실제 장비 레시피로 기록 |
| 측정 | 사전 지정한 웨이퍼 위치에서 막 두께를 독립 ex-situ 계측. 중심·중간·가장자리 포함 |
| 예측 관측량 | 60초 후 평균 막 두께 \(\hat h\), 단위 nm |
| 오차 단위 | \(e_h=\hat h-h_{meas}\), 단위 nm. 보조 지표로 nm/min 및 상대오차 % |

새 실험의 실제 측정값은 아직 공개되어 있지 않으므로 not found. 이 계획은 실행 가능한 독립 검증 프로토콜이지, 이미 수행된 외부 검증 결과가 아니다.

### 6.3 허용오차를 결과를 보기 전에 정하는 규칙

논문에는 제품 막 두께 허용차와 두께 측정 불확도가 공개되어 있지 않다. 따라서 이 사례의 숫자 허용오차는 not found이며, 10.5 nm 오차를 사후에 보고 합격으로 선언하면 안 된다.

권장 사전등록 규칙:

1. 먼저 제품/다음 공정의 허용 두께 편차 \(T_{spec}\)을 정한다. 이 값은 모델 결과를 보기 전에 공정 소유자가 승인한다.
2. 전체 허용차 중 모델이 사용할 예산 비율 \(\alpha\)를 정한다. 초기 프로젝트 제안값은 \(\alpha=0.25\)이며, 이는 표준이 정한 CVD 수치가 아니라 모델에 허용할 오차 예산의 제안이다.
3. 모델 허용오차를 \(T_h=\alpha T_{spec}\)로 정한다.
4. 측정 불확도 \(U_{95,meas}\)를 NIST TN 1297 및 ILAC P14의 측정불확도 원칙에 따라 산출하고, ILAC G8의 의사결정 규칙처럼 guard band를 둔다. [__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10________________][__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10____________________]
4.5. 두께 측정의 결합표준불확도는 반복성·교정·광학모델·위치 샘플링·입력 계측의 성분을 포함해 전파한다.

\[
u_c^2(h)=\sum_i\left(\frac{\partial h}{\partial x_i}\right)^2u^2(x_i)+2\sum_{i<j}\frac{\partial h}{\partial x_i}\frac{\partial h}{\partial x_j}u(x_i,x_j),
\qquad U_{95}=k u_c(h)
\]

여기서 (x_i)는 온도·압력·유량·광학상수 등 입력량, (u(x_i))는 표준불확도, 공분산 항은 상관된 입력에 사용한다. (k)는 유효 자유도와 분포에 맞춰 선택하며, (k\approx2)는 충분한 자유도와 근사 정규분포에서만 약 95% 수준의 근사값이다. [R20]

5. 보수적 합격 조건을 다음과 같이 사전등록한다.

\[
|e_h|+U_{95,meas}\le T_h
\]

6. 측정 불확도가 \(T_h\)에 비해 너무 크면 모델을 불합격시키는 대신 계측법이 검증 목적에 부적합하다고 판정한다. 기준물질과 교정 이력이 맞지 않으면 허용오차를 넓혀 합격시키지 않는다.

VDA 5.3은 제목상 광학 센서 및 이미지 처리 시스템을 다루는 교차 산업 참고자료다. ILAC G8은 사양 적합판정의 의사결정 규칙을 다루고, ILAC P10/P14는 측정소급성과 교정 불확도를 다룬다. [__TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10______________][__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10________________]

### 6.4 두께 계측 불확도에 대한 주의

NIST의 SiO2/Si 기준물질은 엘립소미터 두께 측정의 기준으로 쓸 수 있지만, SiNx 공정의 직접적인 인증 기준물질은 아니다. NIST 자료에서 보고된 SiO2 기준 두께 불확도 ±0.5~±0.6 nm를 SiNx 측정 불확도로 복사해서는 안 된다. SiNx에 맞는 광학상수와 독립적인 step-height 기준을 확보해야 한다. [__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10__________________]

**진정한 독립 검증의 공개 사례:** 이번에 확인한 공개 자료 중 CVD 입력 이력 전체(실제 웨이퍼 온도·전구체 부분압·유량·압력)와 독립 두께 계측 불확도, 사전등록 허용오차, hold-out 예측값을 모두 공개한 사례는 not found.

---

## 7. 현장 실무와 학술 모델 사이의 차이

### 7.1 현장에서 확인되는 공통 관행

- 레시피는 MFC 설정값, 총압, 온도, RF 전력, 증착시간으로 정의되는 경우가 많다. 실제 기체 부분압과 웨이퍼 표면온도는 별도 계측·보정 문제다. [R03][R06][R07][R08]
- 장비 벤더는 MFC, 압력계, pyrometer, in-situ reflectometry의 계측 성능을 공개하지만, 고객 장비의 전체 레시피와 표면반응 계수는 공개하지 않는 경우가 많다. 공개된 Brooks·MKS·INFICON·LayTec 자료는 계측기 사양을 제공한다. [R06][R07][R08][R09]
- 막 성장률은 온도뿐 아니라 co-reactant 비율, 압력, 플라즈마 전력, 반응기 형상과 부하에 따라 달라진다. [R03][R04]
- 웨이퍼 외의 서셉터·챔버 벽 증착과 배기 손실을 고려해야 한다. [R01][R02]

### 7.2 학술 데이터에서 흔히 빠지는 실무 항목

이번에 확인한 공개 사례에는 다음 결손이 있었다.

| 필요한 데이터 | NASA 매뉴얼 | VHF-PECVD 논문 | Cat-CVD 논문 |
|---|---|---|---|
| 온도 계측 위치·불확도 | 광학 고온계, ±5°C | 홀더 80°C, 웨이퍼 표면은 더 낮다고 기술 | 척·와이어 온도 설정, 웨이퍼 표면 계측 불확도 not found |
| 절대 전구체 유량 | 혼합가스 유량 공개 | SiH4·NH3 sccm 공개 | 절대 sccm not found, 비율만 공개 |
| 총압 | not found | 200 mTorr | 2~8 Pa |
| 부분압 | not found | 직접 측정값 not found | not found |
| 두께 계측법 | Talysurf/Tolansky | not found | not found |
| 계측기 불확도 | 온도 ±5°C 외 대부분 not found | not found | not found |
| 원시 자료 | Figure 2 곡선 | 표와 Figure 4 | Table 1과 Figure 2 |
| 막 조성·밀도 | 제한적 | N/Si 비율 보고 | 굴절률·밀도 등 일부 물성 보고 |

출처: [R01][R03][R04].

### 7.3 논쟁적이거나 잘못 일반화하기 쉬운 주장

1. **“전구체 이용률 30~50%면 웨이퍼 포집 효율도 30~50%다.”** 틀린 등치다. OECD 수치는 공정 이용률 추정이고, 벽면·서셉터·기상반응 소비를 포함할 수 있다. [R02]
2. **“성장률은 온도에 대한 단일 Arrhenius 함수다.”** 온도 외에도 유량비·압력·기체측 전달·막 조성이 바뀐다. VHF-PECVD 표는 SiH4를 고정해도 NH3 유량에 따라 성장률과 조성이 변함을 보여 준다. [R03]
3. **“MFC 설정 유량을 몰유량으로 변환하면 부분압을 알 수 있다.”** 챔버 혼합·소비·배기·기상반응이 빠진다. MFC 기준상태와 부분압 계측을 분리해야 한다. [R06][R08]
4. **“한 공정의 \(k_s\), \(E_a\), \(k_g\)를 다른 CVD 장비에 재사용할 수 있다.”** 공개 사례만으로는 뒷받침되지 않는다. Cat-CVD, VHF-PECVD, 열분해 CVD는 공정 경계와 활성종이 다르다. [R01][R03][R04]
5. **“막 두께만 맞으면 모델이 검증된 것이다.”** 조성·밀도·굴절률·응력·식각률이 달라지면 같은 두께가 같은 물질 상태를 뜻하지 않는다. [R03][R04]

---

## 8. 시뮬레이터 구현 권고

### 8.1 1단계: 데이터가 적을 때

레시피별 테이블 기반 모델을 먼저 구현한다.

입력 키:
- CVD 유형과 화학계
- 웨이퍼 재료·직경·면적·장수
- 웨이퍼 표면온도 또는 보정된 서셉터 온도
- 전구체와 co-reactant의 실제 몰유량 또는 명시적 sccm 기준
- 총압, 가능하면 전구체 부분압
- RF 전력밀도(PECVD)
- 증착시간
- 챔버 벽 상태/세정·seasoning 상태

출력:
- 평균 성장률
- 웨이퍼별 막 두께
- 웨이퍼 내 균일도
- 전구체 투입량, 배기량, 웨이퍼 편입량, 벽면 손실량
- 데이터 출처·계측 불확도·적용 운전창

초기 계수는 \(\eta_w\) 또는 \(Y_{h/P}\)로 저장하되, 화학계·장비·레시피 키를 분리한다.

### 8.2 2단계: 물리 기반 축약식

독립적인 온도·부분압·유량·두께 자료가 확보되면 다음을 식별한다.

- \(k_0,E_a\): 표면반응
- \(k_g\): 기체측 전달
- \(U_{proc}\): 챔버 소비율
- \(f_{wafer}\): 소비 전구체 중 웨이퍼로 편입되는 비율
- \(M_f,\rho_f,\alpha_P\): 막 조성·밀도·화학량론

모든 계수를 동시에 한 번에 맞추지 않는다. 온도만 바꾼 실험, 유량만 바꾼 실험, 압력만 바꾼 실험을 확보해 식별성을 확인한다. \(T_s\), \(p_P\), \(F_P\)가 서로 강하게 공변하면 \(k_s\)와 \(k_g\)를 분리하기 어렵다.

### 8.3 3단계: 검증 계약

공정별 검증 데이터는 다음을 최소한 포함한다.

- 입력 이력 원본: 시간별 MFC, 총압, 온도, RF, 밸브·퍼지 상태
- 실제 계측값: 부분압 또는 RGA 원시 스펙트럼과 보정값
- 막 두께 원시 맵과 측정 위치
- 막 조성·밀도 또는 굴절률
- 계측기 교정·불확도
- 학습·검증·hold-out 분할과 사전등록 허용오차
- 예측 오차: nm, nm/min 또는 Å/s와 상대오차 %
- 검증 결과의 적용 범위: 공정 종류·장비·압력·온도·유량·웨이퍼 부하

### 8.4 최종 권고

- 첫 릴리스: 레시피별 경험계수 \(Y_{h/P}\) + 독립적인 웨이퍼 포집 효율 \(\eta_w\).
- 다음 릴리스: \(k_s(T)\)와 \(k_g\)의 직렬저항 모델, 전구체 기체수지, 벽면 손실 상태.
- 데이터가 쌓인 뒤: 조성·밀도·응력·막 품질까지 연결.
- 범용 CVD 계수 하나를 공정 프로파일 전체에 공통 적용하지 않는다.
- 공개된 수치의 출처·계측 불확도·적용 운전창을 모델 계수와 함께 저장한다.

---

## 9. 추천사항 → 근거 출처 매핑

| 추천사항 | 근거 | 출처 |
|---|---|---|
| 전구체 공급·기화·반응기·웨이퍼·벽면·배기를 하나의 물질수지 경계로 둔다 | OECD의 CVD 장비·공정 경계, NASA 매뉴얼의 웨이퍼·서셉터 증착 | [R01][R02] |
| MFC 설정값과 챔버 부분압을 분리한다 | Brooks의 기준상태·MFC 성능, INFICON RGA의 고진공 요구·controlled leak·부분압 보정 | [R06][R08] |
| 실제 웨이퍼 온도를 사용한다 | VDI/VDE 방사온도계측 지침, LayTec true-temperature 사양, NASA pyrometer 사례 | [R01][R09][__TMP___TMP___TMP___TMP___TMP___TMP_R10____________] |
| 절연막 두께는 엘립소미터와 기준 웨이퍼로 계측한다 | SEMI MF576 카탈로그 메타데이터와 NIST SiO2/Si 기준물질 | [R10][R10][__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10__________________] |
| 막 균일도와 위치별 측정을 보존한다 | SEMI MF1618 카탈로그, Kim et al.의 5점·6위치 측정 | [R03][__TMP_R10__] |
| MFC 동특성과 정확도를 계수화한다 | Brooks 9861 데이터시트와 SEMI E17/E56 카탈로그 | [R06][__TMP___TMP_R10____][__TMP___TMP___TMP_R10______] |
| 총압 센서의 풀스케일별 정확도를 입력 불확도에 반영한다 | MKS 627H 데이터시트와 SEMI F113 카탈로그 | [R07][__TMP___TMP___TMP___TMP___TMP_R10__________] |
| 공정 이용률과 웨이퍼 포집 효율을 분리한다 | OECD 이용률 추정치와 CVD 장비 경계 | [R02] |
| 온도·압력·유량비에 따라 공정별 모델을 나눈다 | VHF-PECVD와 Cat-CVD의 서로 다른 공정 조건·성장률 | [R03][R04] |
| 모델 허용오차를 결과를 보기 전에 고정한다 | VDA 5.3의 측정불확도-허용차 연결, ILAC G8/P10/P14 | [__TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10______________][__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10________________][__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10____________________] |
| 계측 불확도가 없는 공개 성장률 곡선은 물리계수 식별에 제한적으로만 사용한다 | NASA·VHF-PECVD·Cat-CVD 공개자료의 계측 불확도 결손 | [R01][R03][R04] |

---

## 10. 참고문헌·공개 자료

**[R01]** Westinghouse Electric Corporation. 1970. *Process Manual for Pyrolytic Silicon Nitride Depositions*. NASA CR 108332. NASA Technical Reports Server. Fig. 2, 인쇄 쪽수 7.  
https://ntrs.nasa.gov/api/citations/19700014594/downloads/19700014594.pdf

**[R02]** OECD. 2015. *Emission Scenario Document on Chemical Vapour Deposition for the Semiconductor Industry*. OECD Environment, Health and Safety Publications, Series on Emission Scenario Documents No. 35, ENV/JM/MONO(2015)5.  
https://one.oecd.org/document/ENV/JM/MONO(2015)5/en/pdf

**[R03]** Ki Seok Kim, Ki Hyun Kim, You Jin Ji, Jin Woo Park, Jae Hee Shin, Albert Rogers Ellingboe, and Geun Young Yeom. 2017. *Silicon Nitride Deposition for Flexible Organic Electronic Devices by VHF (162 MHz)-PECVD Using a Multi-Tile Push-Pull Plasma Source*. Scientific Reports, 7, 13585. DOI: 10.1038/s41598-017-14122-4. Fig. 4.  
https://www.nature.com/articles/s41598-017-14122-4

**[R04]** Myoung-Jin Kang, Hyun-Seop Kim, Ho-Young Cha, and Kwang-Seok Seo. 2020. *Development of Catalytic-CVD SiNx Passivation Process for AlGaN/GaN-on-Si HEMTs*. Crystals, 10(9), 842. DOI: 10.3390/cryst10090842. Table 1 및 Fig. 2.  
https://doi.org/10.3390/cryst10090842

**[R05]** ANSYS. *Fluent Theory Guide: Chemical Vapor Deposition and Surface Reactions*. ANSYS Fluent documentation.  
https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/flu_th/flu_th_cvd.html

**[R06]** Brooks Instrument. 2019/2021. *9861 Series Mass Flow Controllers & Meters — Data Sheet*. 고온·응축성 전구체/도펀트 공급용 MFC.  
https://www.brooksinstrument.com/en/~/media/brooks/documentation/products/mass-flow-controllers/high%20temperature%20applications/9861/mass-flow-controller-data-sheet-9861.pdf

**[R07]** MKS Instruments. *627H Heated (45°C) Absolute Baratron Capacitance Manometer*. 제품 사양 및 데이터시트.  
https://www.mks.com/p/627H21TBC2B

**[R08]** INFICON. 2026. *Transpector MPH Operating Manual*. 부분압 분석, 고진공 동작압력, controlled leak, 질량 스펙트럼 보정.  
https://www.inficon.com/media/12810/download/MPH-DE-Operating-Manual.pdf?language=ko&v=1
https://www.inficon.com/en/products/mass-spectrometers/transpector-mph

**[R09]** LayTec. 2024. *EpiCurve TT Product Family — Data Sheet*. in-situ true temperature, reflectance, growth-rate metrology.  
https://laytec.de/media/pages/files/72da49710e-1747912444/laytec-data-sheet-epicurve-tt-2024_screen.pdf



**[R10]** SEMI. *SEMI MF576 — Test Method for Measurement of Insulator Thickness and Refractive Index on Silicon Substrates by Ellipsometry*. 카탈로그 상태: MF576-0812, Reapproved 1023, Current. 본문은 인용하지 않음.  
https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry

**[__TMP_R10__]** SEMI. *SEMI MF1618 — Test Method for Determining the Uniformity of Films on Semiconductor Wafers*. 카탈로그 메타데이터 참조. 본문은 인용하지 않음.  
https://store-us.semi.org/products/mf161800-semi-mf1618-test-method-for-determining-the-uniformity-of-films-on-semiconductor-wafers

**[__TMP___TMP_R10____]** SEMI. *SEMI E56 — Test Method for Determining Accuracy, Linearity, Repeatability, Short-Term Reproducibility, Hysteresis, and Deadband of Thermal Mass Flow Controllers*. 카탈로그 메타데이터 참조. 본문은 인용하지 않음.  
https://store-us.semi.org/products/e05600-semi-e56-test-method-for-determining-accuracy-linearity-repeatability-short-term-reproducibility-hysteresis-and-deadband-of-thermal-mass-flow-controllers

**[__TMP___TMP___TMP_R10______]** SEMI. *SEMI E17 — Guide for Mass Flow Controller Transient Characteristics Tests*. 카탈로그 메타데이터 참조. 본문은 인용하지 않음.  
https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests

**[__TMP___TMP___TMP___TMP_R10________]** SEMI. *SEMI E16 — Guide for Determining and Describing Mass Flow Controller Leak Rates*. 카탈로그 메타데이터 참조. 본문은 인용하지 않음.  
https://store-us.semi.org/products/e01600-semi-e16-guide-for-determining-and-describing-mass-flow-controller-leak-rates

**[__TMP___TMP___TMP___TMP___TMP_R10__________]** SEMI. *SEMI F113 — Test Method for Pressure Transducers Used in Gas Delivery Systems*. 카탈로그 메타데이터 참조. 본문은 인용하지 않음.  
https://store-us.semi.org/products/f11300-semi-f113-test-method-for-pressure-transducers-used-in-gas-delivery-systems

**[__TMP___TMP___TMP___TMP___TMP___TMP_R10____________]** VDI/VDE. 2023–2025. *VDI/VDE 3511 Blatt 4: Temperature Measurement in Industry — Radiation Thermometry*; *Blatt 4.4: Calibration of Radiation Thermometers*; *Blatt 4.6: Set-up and Use of Calibration Radiators*.  
https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-3511-blatt-4-technische-temperaturmessung-strahlungsthermometrie  
https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-3511-blatt-44-technische-temperaturmessung-strahlungsthermometrie-kalibrierung-von-strahlungsthermometern  
https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdivde-3511-blatt-46-technische-temperaturmessung-strahlungsthermometrie-aufbau-und-einsatz-von-kalibrierstrahlern

**[__TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10______________]** VDA QMC. 2024. *VDA Volume 5.3 — Capability of Optical Sensors and Image Processing*. 1st edition, May 2024.  
https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf

**[__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10________________]** International Laboratory Accreditation Cooperation (ILAC). *ILAC P10:07/2020 Policy on Metrological Traceability of Measurement Results; ILAC P14:09/2020 Policy for Measurement Uncertainty in Calibration; ILAC G8:09/2019 Guidelines on Decision Rules and Statements of Conformity*.  
https://ilac.org/publications-and-resources/ilac-policy-series/  
https://ilac.org/latest_ilac_news/revised-ilac-g8-published/

**[__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10__________________]** G. A. Candela, D. Chandler-Horowitz, J. F. Marchiando, D. B. Novotny, B. J. Belzer, and M. C. Croarkin. 1988. *Ellipsometric Measurement of the Thickness and Refractive Index of Silicon Dioxide Films on Silicon Wafers*. NIST Special Publication 260-109.  
https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-109.pdf

**[__TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP___TMP_R10____________________]** Taylor, B. N. and Kuyatt, C. E. 1994. *Guidelines for Evaluating and Expressing the Uncertainty of NIST Measurement Results*. NIST Technical Note 1297.  
https://www.nist.gov/pml/nist-technical-note-1297



## 최종 판단

CVD 막 성장량을 전구체 공급량으로 환산하는 단일 범용 계수는 공개 실무 근거가 부족하다. 시뮬레이터에는 **실제 몰유량을 기준으로 한 물질수지, 표면반응과 기체측 전달의 직렬저항, 웨이퍼 포집 효율을 분리한 축약 모델**을 넣는 것이 가장 안전하다.

첫 구현은 레시피별 경험계수로 시작하되, 계수마다 공정 종류·온도·압력·유량비·장비·웨이퍼 부하·계측 불확도·적용 범위를 함께 저장해야 한다. 특히 전구체가 챔버에서 소비된 비율을 웨이퍼 막 편입률로 오해하지 않는 것이 가장 중요하다.
