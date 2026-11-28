---
id: P101-webgpt-practice
question_id: P101
domain: common-engine
source: webgpt-practice
title: 진공 펌프의 유동 영역 전환과 배기 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — VACUUM_PUMP 행의 공정 모델·실측 연결 한계
---
# P101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P101 연구 보고서 — 유동 영역을 가로지르는 진공 용기 배기: 현장 실무·표준·벤더 관점

조사일: 2026-11-29. 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P101/webgpt.md 를 GitHub 플러그인으로 먼저 읽었다. 이 보고서는 일반 조사에서 이미 정리한 희박기체 이론과 공개 미세채널 자료를 반복하기보다, 실제 장비 구매·설계·설치·시운전·계측·인수 검증에 쓸 수 있는 자료를 우선한다. Deep Research는 사용하지 않았다. 표준은 공식 소개와 확인 가능한 공개 절, 논문·기술보고서는 접근 가능한 원문을 이용했다. 미확인 정보는 not found로 표시한다.

## 0. 결론 — 공통 엔진에 필요한 것은 진공펌프 모델 하나가 아니라 시험 가능한 장치 조합이다

**권고: 보존형 용기 모델 + 연결 요소별 압력 의존 컨덕턴스 + 실제 펌프 흡입 성능맵 + 밸브/펌프 제어 상태 + 독립 gas-load 모델 + 진공계 관측 모델을 표준 조합으로 채택한다.**

이 구조가 단지 학술적 제안이 아닌 이유는 현업 진공 설계 소프트웨어 VacTran이 펌프 속도–압력 데이터, 컨덕턴스–압력 데이터, 가스 부하–시간 데이터, 직·병렬 연결, 펌프 스테이션 및 가스 물성을 별도의 모델로 다루기 때문이다. 제조사·공급사인 Kurt J. Lesker는 이런 계산을 실제 장치 설계와 개조에 사용한다고 설명한다. 단, 그 회사의 사용 경험은 독립 성능시험 결과가 아니다. 출처: PEC, VacTran 3, Help version 3.48.1 (2016), §5.6–5.7 https://www.vactran.com/uploads/1/0/1/8/10181625/vactran_3_manual.pdf ; 모델 정의 https://www.vactran.com/models.html ; Lesker 기술 안내 https://www.lesker.com/newweb/technical_info/vacuumtech/pumps_03_pumpdowntimes.cfm .

이번 조사에서 새로 발견한 중요한 구분은 **세 가지 전이가 서로 다르다**는 점이다.

1. Knudsen 수에 따른 기체 유동 물리의 전이.
2. 같은 점성유동 안에서도 펌프 지배에서 연결관 지배로 넘어가는 성능 전이. 스미토모전공의 Senda(2010)가 제시하고 Yokogawa 등(2018)이 실측한 분기압력이 그 예다.
3. 밸브 개도 변경·Roots 증압기 투입·터보펌프 운전 전환 등 장치 제어의 전이. 이를 물리적 Knudsen 전이로 해석하면 안 된다.

근거: Yasuhiko Senda, SEI Technical Review 176, 1–7 (2010), https://sumitomoelectric.com/jp/sites/japan/files/2021-07/download_documents/sei10607.pdf ; Keiichi Yokogawa, Kohei Seto, Tsuneo Fukuda, Vacuum and Surface Science 61(5), 292–295 (2018), https://doi.org/10.1380/vss.61.292 ; MKS, Creating a Vacuum, https://www.mks.com/n/creating-a-vacuum .

| 증거 종류 | 본 보고서 판정 |
|---|---|
| 표준으로 확립된 사항 | 펌프 시험방법·측정 조건, 진공계 교정, 누설 검사의 분리 |
| 제조사 공학 관행 | 압력별 펌프맵, 배관 컨덕턴스, 구간별 적분, 카탈로그 밸브값, 설계 여유 |
| 실제 장치 실험으로 확인 | 반도체 공장 스크루 펌프의 성능곡선과 불확도, 질소 긴 관의 배기곡선, 산업 용기의 제어 밸브 영향, 오리피스 제한 방출가스 사례 |
| 제한적·쟁점 | 벤더의 간이 보정계수, 형상별 근사, 실측곡선에서 기체 부하를 역추정한 모델의 외삽 |
| not found | 모든 입력·교정불확도·원시 시계열·독립 S(p)를 제공하고 점성→전이→분자유동 모두를 재현 가능한 단일 현장 장치 데이터세트 |
| 프로젝트 적용 판단 | 신규 실험을 통과하기 전까지 공통 엔진의 독립 실험 정확도 합격으로 승격하지 않는다 |

프로젝트 현황(사용자 제공): CAD/STEP에서 용기·포트·펌프 연결 모델은 실행 가능하나 유동 영역 식별과 압력 목표 연계는 미완성이고, 불확도 및 실측 피드백이 4/10이며 독립 실험 정확도 승인은 없다. 이 숫자들은 공개 문헌의 통계가 아니다.

## 1. 표준과 지침: 무엇을 표준이 보장하는가

기존 보고서에서 ISO 21360-1/-2의 일반 펌프 시험을 이미 상세하게 분석했다. 이번에는 인수시험과 센서 선택, 누설, 판정 규칙의 계약으로 확장한다.

| 표준·발행기관·판 | 확인한 범위와 현장 적용 | 우리 시스템에서 잘못 해석하면 안 되는 것 | URL |
|---|---|---|---|
| ISO 21360-1:2020, 2판, §5.1–5.3 | 정상 기체 유입법, 오리피스법, pump-down법의 펌프 속도 시험; 시험돔, 유입·계측 위치 및 냉각 영향 | 완제품 챔버의 모든 압력에 대한 예측 정확도 표준이 아니다 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 |
| ISO 21360-2:2020, 2판, §5.1.2–5.1.4 및 §5.2 | 용적식 펌프 시험, 정상 운전온도, 회전수 및 gas ballast 조건 | 다른 펌프 종류 또는 실제 장치의 과도 운전에 그대로 적용하지 않는다 | https://www.iso.org/standard/79941.html ; https://www.iteh.us/catalog/standards/iso/e7852ece-5e87-400f-9408-26c99511695c/iso-21360-2-2020 |
| ISO 21360-5:2023, 1판, Scope | NEG 펌프에서 흡착량 의존 속도·흡착 용량·부착확률 시험 | NEG를 상태 없는 상수 S로 대체하지 않는다 | https://www.iso.org/standard/80496.html |
| ISO 20146:2019, 1판, 공식 Scope | capacitance diaphragm gauge(CDG) 사양·교정·측정불확도; ISO 3567, ISO 27893 보완 | 센서의 읽기 정밀도와 압력 참값 정확도를 혼동하지 않는다 | https://www.iso.org/standard/67152.html |
| ISO 20485:2017, 1판, Scope | 추적기체와 전용 검출기에 의한 누설 시험 | 압력상승 전체를 실누설이라고 해석하지 않는다 | https://www.iso.org/standard/68190.html |
| SEMI F1-0521, 현행 표준 목록, Scope | 반도체 고순도 가스 배관·부품의 누설 건전성 및 인수/인증 시험 | 챔버 pump-down 정확도나 전이 컨덕턴스 계수를 정하는 표준은 아니다. 구체 누설 허용값은 공개 본문에서 not found | https://store-us.semi.org/products/f00100-semi-f1-specification-for-leak-integrity-of-high-purity-gas-piping-systems-and-components |
| ASME V&V 20-2009 (R2021), 공식 Scope | 실제 실험 조건에서 지정 관측량·지점의 해와 데이터 차이 및 불확도 평가 | CFD/열전달 표준의 방법론을 참고하는 것이지 축약 진공 모델의 공식 인증은 아니다 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| ILAC G8:09/2019, §§4–5, ISO/IEC 17025:2017 관련 지침 | 측정 결과의 적합성 판정 규칙과 가드밴드의 사전 합의 | 모델 허용오차 수치를 정해 주지는 않는다 | https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf |

ISO/SEMI/ASME 유료 전문을 모두 구매해 읽은 것이 아니며, 공개 Scope와 확인된 절 이외의 조항·표는 not found로 남긴다. VDA·VDI·SAE·ASTM에서 이 특정 축약 모델의 전이 계수 및 보편적인 pump-down 예측 인수 오차를 규정한 적용 가능 문서는 이번 조사에서 not found. 적절하지 않은 표준을 숫자를 채우기 위해 끌어오지 않는다.

## 2. (a) 공정 경계·입력·현장 계측 계약

### 2.1 설비 경계를 CAD 형상이 아니라 배기 상태로 확정

프로젝트에 적용할 경계(제안):

    가스 공급/누설/방출 → 챔버(자유체적, 기체, 온도)
                         → 포트 → 격리/스로틀 밸브 → 배관 → 펌프 흡입
                         → 펌프(운전상태, 가스별 속도맵) → 배압
    챔버 압력계/펌프측 압력계/온도계/제어 로그 → 관측기

진공용기가 실제로 연결되는 부피와 펌프 입구 사이의 경계는 밸브 개폐에 따라 달라진다. 현장에서는 펌프 설치 위치나 연결관으로 인한 속도 손실을 따로 다룬다. 이를 보여 주는 사례가 반도체 공장 설치 스크루 펌프 시험에서 펌프 흡입 바로 근처에 압력·온도를 재도록 시험 배관을 수정한 ITRI의 연구다. 출처: Sheng-Jui Chen, Sheau-Shi Pan, Ta-Chang Yu, Acta IMEKO 7(1), 65–67 (2018), §§2–3, https://acta.imeko.org/index.php/acta-imeko/article/download/IMEKO-ACTA-07%20%282018%29-01-12/pdf .

| 변수 | 단위 | 시운전 때 확보할 원자료와 방법(권고) |
|---|---|---|
| 챔버 V_c, 배관 및 dead volume V_i | m³ | STEP의 내부 유체 영역 체적과 치구·제품 점유량. 원통부 내경·길이로 교차계산. 별도 기준체적 가스 팽창 시험으로 실제 연결 자유체적 확인. 밸브 조합마다 구분. |
| 배관 D, L, A, 엘보 및 포트 | m, m, m² | 실물 내경·중심선 길이·단면, 실제 관종, 피팅 및 밸브 제조번호. DN 또는 외경을 실제 ID로 오인하지 않음. |
| T_c, T_s, T_wall, T_ambient | K | 챔버 기체와 벽, 펌프 흡입 및 주위 온도. 위치와 응답시간·교정 정보 포함. 벽온을 기체온으로 사용할 때 그 가정 표시. |
| 가스 조성 g, 공급유량 | 몰분율, mol/s 또는 기준상태 환산량 | 공기/질소/He/수증기 구분, MFC 설정뿐 아니라 실제 공급 이력 및 기준상태. |
| p_c(t), p_s(t), p_back(t) | Pa 절대압 | 챔버와 흡입측 압력 분리. 센서 교정일·범위·정확도 종류·영점·동기시각·가스 보정·상태전환 기록. |
| S_p(p_s,g,N,T,p_back,b) | m³/s | 펌프 모델·개별 시리얼·회전수 N·ballast 상태 b·운전 온도·배압별 독립 속도 시험/데이터시트. |
| valve actual opening a(t), interlock | 무차원, 상태, s | 명령값과 실제 개도, 위치제어/압력제어 모드, 펌프 기동/정지·보호 상태와 로그. |
| Q_leak,Q_des,Q_process | Pa·m³/s (동일 기준 T) | 차단 압력상승, 독립 추적기체 누설시험, 기체 유입·표면 방출 시험. |

이 표는 프로젝트 계측 요구사항 제안이다. 근거는 ISO 21360-1 §§5.1–5.3 (https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020), ISO 20146 (https://www.iso.org/standard/67152.html), ISO 20485 (https://www.iso.org/standard/68190.html), 현장 교육용 실험 지침 Learning Activities 8.1–8.5 Table 8.3 (https://milnepublishing.geneseo.edu/intro-to-vacuum-tech-lab/chapter/learning-activities-8-1-8-5-rough-vacuum-system-pump-down-time/) 및 VacTran 모델 계약(https://www.vactran.com/models.html)이다. 개별 기준체적의 측정 불확도 수치는 실제 시험 전 not found.

정온에서 기준체적 V_r, 연결 전 양쪽 절대압 p_r,p_x 및 평형압 p_e로 체적을 구하는 식(질량보존 유도):

$$V_x=V_r\frac{p_r-p_e}{p_e-p_x}.$$

V_x,V_r[m³], p[Pa]. 연결 배관 부피와 누설·흡착 및 온도 변화 보정이 필요하다. 단순 원통은 V=πD²L/4이다. CAD 값의 독립 확인에 쓰며, 실제 장치에 대한 측정 결과는 not found. 원통부 치수 계측 지침: 위 Learning Activities 8.1–8.5 Eq. 8.2; 보존식 근거 Chen et al. 2018 §2, 위 원문.

### 2.2 펌프 속도는 실제 흡입조건 체적유량으로 측정한다

Chen 등은 ISO 21360-1:2012 throughput 방법을 사용해 반도체 FAB에 설치된 스크루 펌프의 성능을 현장 검증했다. 현재 프로젝트에서는 2020판의 해당 시험방법을 사용한다. 논문 Eq.5의 온도·압력 보정을 SI로 옮기면:

$$S_p=\frac{p_F S_F}{p_s-p_b}\frac{T_s}{T_F}.$$

p_F[Pa], S_F[m³/s]는 유량계 위치의 압력 및 그 조건에서의 체적유량, T_F,T_s[K], p_s[Pa]는 펌프 흡입압, p_b[Pa]는 시험에서 측정한 기저압이다. 따라서 sccm이나 표준상태 체적유량을 흡입구의 실제 m³/s와 직접 동일시하지 않는다. 이 식으로 정의한 보정형 S를 사용하는 경우 순 throughput은 (p_s-p_b)S이고, gross throughput 정의를 쓰는 벤더 맵과는 별도 저장한다.

Chen et al. (2018), Acta IMEKO 7(1), 65–67, §2 Eq.5, §3 Table 1, Fig.3: https://acta.imeko.org/index.php/acta-imeko/article/download/IMEKO-ACTA-07%20%282018%29-01-12/pdf .

ISO 21360-2:2020 §5.1.3–5.1.4에서 소형 펌프 예시 최대 0.01 m³/s, 시험돔 부피가 예상 최대 속도×120 s보다 커야 한다는 조건, 정상 운전온도, 공칭 회전수 대비 ±3% 이내, ballast 유무 분리 시험을 확인했다. 예를 들어 기대속도 1 L/s라면 시험돔은 120 L보다 크게 준비한다(계산 예시이지 공장 장치 크기 요구가 아니다). 출처: https://www.iteh.us/catalog/standards/iso/e7852ece-5e87-400f-9408-26c99511695c/iso-21360-2-2020 .

### 2.3 센서 사양을 모델 성능과 분리한다

| 공개 제조사 자료 | 수치와 조건 | 해석 |
|---|---|---|
| Pfeiffer PKR 251, Compact FullRange Gauge, Technical data | air/N₂ 범위 5×10⁻⁹–1000 mbar, 1×10⁻⁸–100 mbar에서 정확도 약 ±30%, 재현성 약 ±5%. p>10⁻⁶ mbar에서 응답 ≤10 ms, p=10⁻⁸ mbar에서 약 1 s | 같은 센서의 반복성으로 절대 정확도를 보증할 수 없다. Pirani/cold cathode 전환 상태를 기록. https://7id.xray.aps.anl.gov/internal/hardware/vacuum/pfeiffer_gauges/compact_fullrange-instructions.pdf |
| MKS Baratron 안내, Accuracy Terminology | Type 622A의 정확도 예시 ±0.25% of reading; 100 Torr full scale에서 10 Torr 읽기 오차 예시 0.025 Torr. 반면 ±0.25% of full scale이면 0.25 Torr | 10 Torr에서 두 사양은 10배 차이. 실제 기기 교정·유효범위 확인 필요. https://www.mks.com/docs/ur/barainfo3.aspx |
| ISO 20146:2019 | CDG 사양, 교정 절차 및 고려할 불확도 | CDG도 영점 및 교정정보가 필요. 실제 조달 기기 교정서 not found. https://www.iso.org/standard/67152.html |

MKS 페이지와 PKR 매뉴얼의 발행연도/판 번호는 해당 공개 열람 결과에서 확정되지 않아 not found. 제조사 수치는 모든 진공계의 공통 성능이 아니며, 표준불확도와도 동일하지 않다. 센서 모델(프로젝트 제안)은 단순히 읽기 오차만이 아니라 필요시 동적 응답을 포함한다.

$$\tau_g\dot y+y=p+b_g+\epsilon_g.$$

y[Pa]는 센서 읽기, p[Pa]는 실제 압력, τ_g[s]는 응답 시정수, b_g 및 ε_g[Pa]는 교정 편향과 잡음. 이는 1차 근사 선택이지 PKR 매뉴얼이 보증하는 전달함수가 아니다. 실제 동특성·정확도 범위 밖은 unsupported. 특히 제조사 응답시간을 아무 변환 없이 시정수로 대입하지 않고 step response 정의를 확인한다.

## 3. (b) 지배식과 실무 계산의 차이

### 3.1 공통 보존 커널 및 부품 그래프

기존 보고서의 기본 모델을 유지하고, 현장 데이터를 넣는 인터페이스를 분리한다. 등온 단일 기체에서는

$$V_c\dot p_c=Q_{\rm load}-Q_{\rm line},\quad Q_{\rm line}=C(p_c,p_s,T,g,a)(p_c-p_s).$$

준정상 연결의 경우

$$Q_{\rm line}=S_p(p_s,g,N,T_s,p_{\rm back},b)(p_s-p_b),$$
$$S_{\rm eff}=\frac{CS_p}{C+S_p}.$$

단, 후자의 속도 합성식은 같은 운전점의 계수를 사용한 관계이며, p_s에 의존하는 C와 S_p를 챔버압만으로 동시에 평가하면 정확한 해가 아니다. p_s를 근 찾기 또는 대수식으로 풀고, 실제 line volume이 무시할 수 없으면 별도 체적 노드를 만든다. 다중 기체·가변온도에서는 각 종 몰수와 필요시 에너지를 상태로 사용한다.

$$p_i V_i=\sum_j n_{ij}RT_i,\qquad
\dot n_{ij}=\sum_k\dot n_{k\to i,j}-\sum_k\dot n_{i\to k,j}+\dot n_{{\rm source},ij}.$$

| 기호 | SI 단위 및 정의 |
|---|---|
| t,h | s, 시간과 적분 간격 |
| p_c,p_s,p_b,p_back,p_i | Pa 절대압; 챔버, 흡입, 정의된 기저압, 배압, 노드 압력 |
| V_i | m³, 자유 기체 체적 |
| Q | Pa·m³/s, 같은 기준온도의 throughput |
| C,S_p,S_eff | m³/s, 연결 컨덕턴스, 펌프 속도, 챔버에서의 유효 속도 |
| n_ij,R,T_i | mol, J/(mol K), K, 노드별 기체 몰수/상수/온도 |
| g,N,a,b | 기체종, 회전수(Hz 또는 rpm을 명시), 밸브 실제 개도, ballast 상태 |
| D,L,A,μ | m,m,m²,Pa·s, 통로 내경·길이·면적·동점도가 아닌 동적점도 |
| λ,Kn,Re,Ma | m, 무차원, 평균자유행로/Knudsen/Reynolds/Mach 수 |

출처: Agilent Vacuum and Leak Detection Reference, training guide 5994-5366EN, pp.4–7, https://www.agilent.com/cs/library/brochures/brochure-vacuum-leak-detection-reference-formulas-properties-glossary-5994-5366en-agilent.pdf ; VacTran 모델 및 계산 https://www.vactran.com/models.html ; https://www.vactran.com/calculations.html ; Chen et al. Eq.1–5, 위 URL. 몰수식과 그래프 결합은 해당 관계를 공통 엔진에 적용한 본 보고서의 보존형 구현 제안이다.

### 3.2 공급사 수치로 독립 교차검사

Agilent 자료 p.6의 공기 20 °C 공학 계산식(원본 페이지 이미지 확인):

$$C_v=137\,\frac{d^4}{l}\bar p,\qquad C_m=12.1\,\frac{d^3}{l},\qquad C_o=11.6 A_o.$$

원 단위 d,l[cm], p[mbar], A_o[cm²], C[L/s]. 각각 점성 긴 관, 분자유동 긴 관, 분자유동 얇은 오리피스이다. SI 변환:

$$C_v=1.37\times10^3\,\frac{D^4}{L}\bar p,\qquad C_m=121\,\frac{D^3}{L},\qquad C_o=116 A_o.$$

각 숫자의 단위는 순서대로 (Pa·s)⁻¹, m/s, m/s이다. SI D,L[m], A[m²], p[Pa], C[m³/s]. 첫 식에서 C_v가 양단 평균압에 비례하는 이유는 등온·점성 층류 관계

$$Q_v=\frac{\pi D^4}{256\mu L}(p_1^2-p_2^2),\quad C_v=\frac{\pi D^4}{128\mu L}\frac{p_1+p_2}{2}$$

에서 도출된다. 실제 차원과 변환을 먼저 검증하고 계수의 끝자리 차이를 실측 오차라고 해석하지 않는다. Agilent 문서는 긴 관 식의 조건을 L>D, 짧은 관 분자유동 근사 C=11.6A/(1+L/D)의 조건을 L<0.7D로 기재한다. 중간 길이 또는 정밀도 요구에서는 별도 투과확률 계산으로 대체해야 한다. 원문에 표기된 L>D를 모든 L/D에서 고정 정확도 보증으로 해석하지 않는다. https://www.agilent.com/cs/library/brochures/brochure-vacuum-leak-detection-reference-formulas-properties-glossary-5994-5366en-agilent.pdf .

기존 일반 보고서의 Leybold 완전 Knudsen 보간은 연속 전이 모델의 기본 후보로 유지한다. 공기 20 °C의 원형 긴 관에서 원 단위 d,l[cm], 평균압 p̄[mbar], C[L/s]로

$$C_K=135\frac{d^4}{l}\bar p+12.1\frac{d^3}{l}\frac{1+192d\bar p}{1+237d\bar p}.$$

135의 단위는 L/(s·cm³·mbar), 12.1은 L/(s·cm²), 192와 237은 (cm·mbar)⁻¹이다. 이 계수는 공학식의 수치상수이지 모든 기체·형상에서 측정한 fitting 계수 범위가 아니다. 적용 경계는 기존 보고서의 d p̄>0.6 mbar·cm, d p̄<0.01 mbar·cm (동일 수치 Pa·m), 사이의 전이영역을 진단용으로 사용한다. 출처: Walter Umrath 편, Leybold, Fundamentals of Vacuum Technology, 2016-12 개정, §§1.5.2–1.5.3, 식 1.26–1.28, https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf . 이번 연구의 신규 근거인 Agilent 수치는 극한 교차시험으로만 활용하며 계수를 평균내서 새 물성으로 만들지 않는다.

분자유동 일반화에서

$$C_m=\frac{A}{4}\sqrt{\frac{8RT}{\pi M}}W,\quad 0\le W\le1,$$

W는 형상과 기체–벽 산란 모형을 포함하는 투과확률. 기존 보고서에 있는 긴 관의 W≈4D/(3L)는 충분히 긴 관·확산반사 조건에서만 사용한다. 전이 영역은 위 보간을 끊어 바꾸지 말고 연속적으로 적용하는 것이 초기 선택이다. 국소 p 및 T, 기체종을 확인할 수 없거나 짧은 관/복합 형상이면 별도 vendor map 또는 kinetic closure로 승격. 근거: Leybold 위 원문; Lesker의 Dushman 컨덕턴스 계산 안내(분자유동에서 최대 약 12% 오차 가능이라는 경고 포함) https://www.lesker.com/newweb/technical_info/conductance_calc.cfm .

### 3.3 새 실무 핵심: 스미토모전공이 제시한 분기압력

Senda, Yasuhiko (千田裕彦), 2010, Theoretical Analysis of Vacuum Evacuation in Viscous Flow and Its Applications, SEI Technical Review No.176, pp.1–7, 특히 §4.4 식(30): https://sumitomoelectric.com/jp/sites/japan/files/2021-07/download_documents/sei10607.pdf ; 서지 https://jglobal.jst.go.jp/en/detail?JGLOBAL_ID=201002244298861037 .

점성 층류에서 C=C_c(p+p_s)/2, C_c=πD⁴/(128μL) [m³/(s Pa)], 고정 S_0 [m³/s], 누설 및 기저압 무시, V 일정이면

$$S_0 p_s=\frac{C_c}{2}(p^2-p_s^2).$$

$$\Pi=\frac{S_0}{C_c}\ [{\rm Pa}],\quad p_s=\sqrt{\Pi^2+p^2}-\Pi.$$

$$\dot p=-\frac{S_0}{V}\left(\sqrt{\Pi^2+p^2}-\Pi\right).$$

위 식에서 안정적인 저압 계산을 위해 p_s=p²/(√(Π²+p²)+Π)를 사용한다(본 보고서 수치 구현 제안).

- p≫Π: p_s≈p, 따라서 p≈p_initial exp(−S_0 t/V).
- p≪Π: p_s≈p²/(2Π), 따라서 \dot p≈−C_c p²/(2V), 충분한 시간이 지나면 p≈2V/(C_c t).

이것은 희박성 전이와 다른 배관 성능의 분기이다. 점성 층류 범위가 끝나기 전에 p≪Π 영역이 존재해야 위 1/t 근사가 관측된다. 물 분자의 탈착이 없어도 같은 모양이 나올 수 있다는 뜻이지, 모든 1/t 곡선에 방출가스가 없다는 뜻은 아니다.

Yokogawa et al. (2018) 실제 실험에서 이를 확인했으나 이론값과 실측 분기압력의 차이도 있었다(§5에 수치와 조건). 따라서 자동 진단에서 세 가지 표시를 따로 둔다: flow_regime, limiting_element, operating_mode. 출처: https://doi.org/10.1380/vss.61.292 .

### 3.4 밸브·엘보·펌프 전환의 실무 계약

VAT의 공식 glossary는 열린 동일지름 관에 장착된 밸브의 분자유동 컨덕턴스 계산에서 게이트 C=12.2d³/l, 앵글 C=12.2d³/(2e+0.7d), 직사각형 C≈40a²b²/((a+b)l)를 안내한다. 원 단위 C[L/s], d,l,e,a,b[cm]; e는 해당 앵글 밸브 기하 길이로 도면 정의를 따른다. 계수 12.2 및 40의 단위는 L/(s·cm²)이다. 근사식은 해당 제조사의 형상 및 열린 분자유동 조건용이며 부분 개도·압축성 고속 유동의 만능식이 아니다. https://www.vatgroup.com/glossary .

밸브는 실제 개도 a(t)를 입력으로 받아 Q=F_valve(p_1,p_2,T,g,a)를 선택하도록 한다. 공급사가 주는 C_m(a)만 확보했다면 분자유동에서만 쓰고 점성·전이 부분 개도 성능은 not found로 분류한다. 개도에 비례해 C를 선형으로 보간한다는 실측 근거도 not found.

펌프 제어는 장치 상태별 S_p map을 교체하는 형태로 모델링한다. MKS Creating a Vacuum Fig.3–4는 단독 기계식 펌프가 저압에서 느려지는 현상과 Roots 증압기 결합의 효과를 보여 준다. 이 곡선은 일반적인 도해이며 특정 장치의 raw p(t) 자료는 아니다. NEG의 경우 ISO 21360-5:2023은 흡착 용량에 따라 속도가 달라지는 장치를 다룬다. 그러므로 흡착 누적량 상태가 없는 S(p) 표 하나로 모든 펌프 종류를 통일하지 않는다. https://www.mks.com/n/creating-a-vacuum ; https://www.iso.org/standard/80496.html .

### 3.5 시간 이산화: 실무 계산을 외부 틱 안의 적응 적분으로 구현

PEC VacTran 3 (2016) §5.6은 전통적인 수계산에서 압력 구간을 잘게 나누고 각 구간의 유동영역, C, 유효속도, 배기시간을 합한다고 설명하며 통상 약 100개 구간을 언급한다. 이것은 경험적 수계산 시작점일 뿐 고정 스텝 수의 정확도 증명은 아니다. https://www.vactran.com/uploads/1/0/1/8/10181625/vactran_3_manual.pdf .

구간별 S 및 Q가 일정한 근사에 대해 다음 식을 본 보고서의 안정적 초기 적분안으로 제안한다.

$$p_{k+1}=p_\infty+(p_k-p_\infty)e^{-S_{\rm eff}h/V},\quad p_\infty=p_b+Q_{\rm load}/S_{\rm eff}.$$

S_eff>0이고 p_b의 정의가 위 보정형 관계와 맞을 때만 사용한다. S_eff=0이면 p_{k+1}=p_k+hQ_load/V. S_eff가 압력에 따라 크게 바뀌면 substep 또는 암시적 보존형 적분으로 반복하고, h와 h/2의 수렴성으로 내부 허용오차를 정한다. 압력 target 또는 밸브 이벤트는 외부 제조 틱 경계로 늦추지 않고 물리 시간의 사건으로 찾는다. 비등온이면 n과 에너지 상태 적분. 해석 기준은 Agilent p.6 및 Senda 2010의 점성유동 분기해(위 URL); 수치 알고리즘 선택은 본 보고서의 제안이며 특정 산업 표준 의무사항은 아니다.

## 4. (c) 실무 수치·계수와 유효범위

### 4.1 수치의 출처 종류를 분리한 등록표

| 대상 | 확인 수치 및 단위 | 조건·출처·한계 |
|---|---|---|
| 점성 원형관 계수 | 135 (Leybold), 137 (Agilent), L/(s·cm³·mbar) | 공기 20 °C, 점성 층류 극한; 숫자 차이는 벤더 근사식 차이, 실험 신뢰구간 not found. https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; https://www.agilent.com/cs/library/brochures/brochure-vacuum-leak-detection-reference-formulas-properties-glossary-5994-5366en-agilent.pdf |
| 분자유동 긴 관 | 12.1 (Agilent/Leybold), 12.2 (VAT 밸브 모델), L/(s·cm²) | 공기 기준 공학 계산식과 해당 밸브 장착 조건. 공통 보편 범위로 피팅하지 않는다. https://www.vatgroup.com/glossary ; https://www.agilent.com/cs/library/brochures/brochure-vacuum-leak-detection-reference-formulas-properties-glossary-5994-5366en-agilent.pdf |
| 분자 오리피스 | 11.6 L/(s·cm²) | 공기 20 °C, 면적 사용. JLab 실험은 지름 2 mm, 두께 0.30 mm 오리피스에 0.36 L/s를 계산 적용하고 치수에 기인한 C 불확도 ±5%를 보고. https://misportal.jlab.org/sti/publications/25336/attachments/20682/Outgassing%20of%20Bare%20and%20Magnetite_Aiman%20Al-Allaq_Final.pdf |
| VAT 61.3 butterfly 제어 밸브 | DN25–320 모델군에서 분자유동 열린 C 22–27000 L/s, 최소 제어 C 0.15–6 L/s, position-only 일반 개폐시간 0.09–0.29 s | 제품군 양끝 예시의 사양 범위. 동일 밸브 개도–C 곡선이나 개별 실측오차가 아님. 사이트 직접 열기 시간 초과, 공개 검색 인덱스의 기술표로 확인; 완전한 맵 not found. https://www.vatgroup.com/series/butterfly-control-vacuum-valve |
| Edwards nXDS10i A73601983 | air/N₂ 펌핑속도 11.4 m³/h=3.167 L/s; 기저압 0.7 Pa, ballast 사용 시 4 Pa; 연속 최대 흡입압 20000 Pa, 주위 운전 278.15–313.15 K | 해당 제품 사양, 모든 압력에서 동일 S 아님. 정확한 S(p) 점별 raw 파일 및 개별 시험 불확도 not found. https://global.my.edwardsvacuum.com/Catalog/Pumps/Dry-Scroll-Pumps/nXDSi-Scroll-Pumps/nXDS10i/p/A73601983 |
| ANEST IWATA ISP-50 | 50 L/min(50 Hz), 60 L/min(60 Hz), 도달압 10 Pa | 제조사 기종표. Yokogawa 장치의 해당 개별 펌프 속도맵과 시험 불확도는 not found. https://www.anest-iwata.co.jp/scroll30th/en/ |
| 실제 반도체 FAB 스크루 펌프 | 9.95 Torr에서 1007±42 m³/h; 19.99 Torr에서 1274±39 m³/h; 최대 보고 1661±45 m³/h | Chen 등 2018 Table 1, Fig.3, base 2.75 Torr, throughput 독립 측정. 해당 실험의 확장불확도 <5%. https://acta.imeko.org/index.php/acta-imeko/article/download/IMEKO-ACTA-07%20%282018%29-01-12/pdf |
| JLab 실측 방출 모델(회귀) | 초기 25 °C에서 p=B t^(−n), bare B=2.12±0.02 Torr·s^n, n=1.15±0.03; magnetite B=0.16±0.01, n=1.07±0.04 | Al-Allaq 등 2025, 저탄소강, Table 2, 분자유동 분석구간. 경험적 곡선계수이지 독립 탈착률 상수가 아니다. https://doi.org/10.1116/6.0004987 ; https://misportal.jlab.org/sti/publications/25336/attachments/20682/Outgassing%20of%20Bare%20and%20Magnetite_Aiman%20Al-Allaq_Final.pdf |

단위 변환: 1 m³/h = 1/3.6 L/s, 1 mbar=100 Pa, 1 Torr≈133.322 Pa. Agilent p.5–6 위 URL의 변환 및 SI 정의로 계산했다. 위 벤더 사양은 측정 분포, 실험 표준편차, 보증 허용오차, 운전 창을 각기 분리해야 한다. 모든 업체의 명목 스펙을 하나의 통계 범위로 묶지 않는다.

### 4.2 카탈로그 간이 계산의 위험

Agilent training guide p.6은 상수 S를 쓴 t=(V/S)ln(p_i/p_f)를 대략 1 mbar까지의 초기 추산으로 설명하고 더 낮은 목표압에 대한 경험적 배수 1.5(0.5 mbar), 2(0.05 mbar), 4(0.001 mbar)를 소개한다. 이 수치의 원 실험 조건·표본 수·불확도는 not found. 이는 설계 초기의 대략적인 시간 산정법이지 순간 압력별 S 보정이나 보편적인 물리 계수가 아니다. https://www.agilent.com/cs/library/brochures/brochure-vacuum-leak-detection-reference-formulas-properties-glossary-5994-5366en-agilent.pdf .

공통 엔진에서 이런 규칙은 sizing_estimate 등급으로만 제공하고 validated 모델과 분리한다. 예를 들어 C/S_p=1이면 S_eff/S_p=0.5, C/S_p=9이면 0.9이다. 따라서 유효속도 90% 이상을 요구할 때만 C≥9S_p라는 해당 운전점의 설계조건을 유도할 수 있다. 이는 수학적 예시이며 산업 의무 여유가 아니다. 근거: Agilent 직렬 속도식 p.6. 실제 모든 pressure decade에서 조건을 재평가한다.

### 4.3 배관 모델 선택 및 거부 조건

Kn=λ/D, Re=ρuD/μ, Ma=u/c_s로 정의(D[m], λ[m], 밀도 ρ[kg/m³], 평균 유속 u[m/s], 음속 c_s[m/s]). 다음은 구현 범위 제안이다. 압력의 크기 하나로 판단하지 않는다.

| 상태 | 기본 모델 | 승격/거부 조건 |
|---|---|---|
| 충분한 길이의 원형 직관, 등온 점성 층류 | 압축성 Poiseuille | 높은 유속·난류·초크·입구 효과에는 별도 검증 |
| 긴 원형관, 공기 20 °C, 전이 | 완전 Knudsen 공학식 | 큰 압력비 및 여러 영역이 한 관 안에 공존하거나 실제 질소/He/혼합기체이면 근거 있는 물성/closure 확인 |
| 충분히 희박한 분자유동 | 오리피스·투과확률 | 짧은 관/3D 굴곡/복수 엘보의 상호작용은 검증된 C 또는 molecular Monte Carlo |
| 밸브 및 펌프 | vendor map+state | 개도·배압·rpm·ballast·연속 운전한계 밖이면 not supported |
| 수분·열·공정 가스부하 | 독립 Q_load(t,T,history), 필요시 종별 상태 | 응축/재흡착/온도 과도 무시 불가 시 결합 모델 필요 |

근거: Leybold §1.5.3 위 URL; VAT glossary 위 URL; VacTran 공식 계산 범위와 CFD/Monte Carlo 한계 https://www.vactran.com/calculations.html ; Yokogawa et al. 2018 §§3–5 https://doi.org/10.1380/vss.61.292 ; JLab 2025 §II https://doi.org/10.1116/6.0004987 . 복잡 배관의 보편 계수와 자동 형상 판정의 정확도, 서로 근접한 엘보 간 상호작용의 검증 범위, 온도변화가 큰 전이 구간의 통일 보정식: not found.

## 5. (d) 신규 공개 현장 데이터 및 사용 가능성 감사

기존 보고서의 Miki, Fermilab CC cryostat, Kunze/Zenodo, Grigorov 후보를 중복 나열하지 않는다. 아래는 새 자료이며 원문 내 위치를 명시한다.

### 5.1 일본 진공학회 질소 배기 벤치 — 신규 우선순위 1

Keiichi Yokogawa, Kohei Seto, Tsuneo Fukuda (2018), An Examination of the Pumpdown Equation in the Low and Medium Vacuum Regions, Vacuum and Surface Science 61(5), 292–295. DOI https://doi.org/10.1380/vss.61.292 ; 공개 PDF https://www.jstage.jst.go.jp/article/vss/61/5/61_20180081/_pdf .

스미토모전공의 점성유동 배기 이론에 대한 실물 비교라는 점이 중요하다. §3 및 Fig.2에서 사전 베이크·탈가스한 30 L SUS304 원통 용기, 질소, 전해연마 SUS316 연결관, ANEST IWATA ISP-50 스크롤 펌프, SENSEZ HAV-100KP 및 Baratron 122AA를 확인했다. Fig.3에 압력 교정 결과가 있다. 1 kPa 아래는 Baratron, 교정은 McLeod 및 U자 진공계. 기체 온도 이력·교정된 절대불확도의 수치·p_s 이력·시험 당시 펌프의 독립 S(p) 파일은 not found.

Fig.5(p.294): 실제 압력–시간 그림; Fig.6(p.294): 초기 반로그 그림; Table 1(p.295): 압력구간 및 분기압력, 기울기의 실험·이론 비교. 원시 시계열 CSV: not found. 아래는 해당 표의 일부 수치를 새로운 열로 재정리한 것이며 압력–시간 원자료 자체가 아니다.

| 실제 관 내경/길이 | 이론 Π [kPa] | 실험 분기압력 [kPa] | 초기 −d ln p/dt [s⁻¹] |
|---|---:|---:|---:|
| 4.50 mm / 1 m | 1.81 | 4.36 | 0.0139 |
| 4.50 mm / 2 m | 3.62 | 5.96 | 0.0127 |
| 4.50 mm / 4 m | 7.23 | 8.91 | 0.0105 |
| 1.83 mm / 1 m | 66.1 | not found (변곡점 불명확) | 0.00269 |
| 1.83 mm / 2 m | 132 | not found (변곡점 불명확) | 0.00206 |

실험/이론 Π는 위 세 관에서 각각 약 2.41, 1.65, 1.23배(표로부터 계산). 연구진은 입구 발달 길이가 누락된 가능성을 언급한다. Fig.1의 4.75 mm는 이론 예제이므로 Fig.2 및 Table 1의 실제 4.50 mm와 구별한다. Fig.2는 60 L/min을 표기하나 Table 1의 S₀/V=0.0267 s⁻¹과 30 L를 곱하면 48.06 L/min이 된다. 이 차이를 해소할 개별 펌프 성능 원자료는 not found. 연구진이 사용한 Re≈1200 및 Kn≈0.01 경계는 해당 장치 가정에 종속된다. 이 논문은 주로 점성→슬립 시작을 다루고 전이 및 분자유동까지의 정량 검증은 후속 연구 대상으로 남겼다. 그러므로 여기서는 관 제한 및 모형 경계 검증에만 활용한다.

### 5.2 반도체 FAB 현장 펌프 시험 — 속도맵의 독립 증거

Chen, Pan, Yu (2018), System for measuring vacuum-pump performance using the standard throughput method, Acta IMEKO 7(1), 65–67, Taiwan ITRI Center for Measurement Standards, https://acta.imeko.org/index.php/acta-imeko/article/download/IMEKO-ACTA-07%20%282018%29-01-12/pdf .

실제 설치된 펌프에 대해 inlet 속도 시험을 실시하고, Fig.2의 시험계통, Fig.3의 벤더 곡선 대비 실측 두 곡선, p.67 Table 1의 속도와 확장불확도를 공개한다. 가스는 air inlet 조건으로 설명되며 p_b=2.75 Torr. 앞서 §4의 수치 외에 49.85 Torr에서 1521±42 m³/h를 보고했다. 이는 9.95 Torr의 속도보다 약 51% 크다(두 실측점의 계산). 가스부하와 배관을 동시에 피팅하는 대신 이러한 독립 성능맵을 먼저 확보할 근거다. 챔버 전체 압력시간 곡선 및 배관 전체 치수: not found. 따라서 full-system pump-down 검증이 아닌 펌프 모듈 검증 자료로 분류한다.

### 5.3 산업 대형 용기 — 제어 밸브 전환의 실제 사례

Paul H. Holloway, David G. Pritchard (2017), Effects of ambient temperature and water vapor on chamber pressure and oxygen level during low atmospheric pressure stunning of poultry, Poultry Science, DOI https://doi.org/10.3382/ps/pex066 ; 공개 PDF https://www.lapsinfo.com/sites/default/files/23_poultry_science_-_holloway_pritchard_-_2017.pdf .

실제 상업 시설의 진공 공정 계측에 대한 자료이며, 이 보고서에서는 빈 용기의 기계적 배기 및 제어에 한정한다. 약 20000 L 용기, 2.13 m 직경, 5.33 m 길이, 15.2 cm ID HDPE 관, Quincy QSVI-50 wet screw pump 공칭 20700 L/min. 관의 등가 길이는 4개 장치에서 16.2–38.2 m로 보고되었다. Fig.2와 p.5 Table 1에는 시간–절대압의 측정치와 계산값이 있다. 빈 챔버 5회 평균의 예로 (t[s],p[Torr])=(0,757),(38,375),(67,248). 압력은 절대압이고 Kaeser P62의 교정에 사용한 기준계 정확도는 0.25%; 실험의 전체 계측 불확도 및 개별 run CSV는 not found. Table 2 및 Fig.4는 4개 장치 비교.

이 사례의 중요한 결과는 스로틀 제어 이전에는 배기곡선 계산이 근사적으로 맞지만 실제 개도 변경 이후 이를 무시한 계산이 측정값에서 벗어났다는 것이다. 논문은 전체 배기를 점성유동 조건으로 분석한다. 즉 전이 컨덕턴스 계수 검증용은 아니고, 입력 이력과 밸브 제어의 누락이 모델을 어떻게 실패시키는지 보여 주는 산업 사례다. 전이 모델이 아니므로 분자유동 테스트에 재사용하지 않는다. 4개 장치의 등가 길이와 내경을 실제 연결 정보로 등록할 수 있지만, 상세 밸브 개도 시간 이력과 압력별 독립 S_p는 not found.

### 5.4 Jefferson Lab 장치 — 분자유동과 표면 부하의 현장 계측

Aiman H. Al-Allaq, Md Abdullah Mamun, Matt Poelker, Abdelmageed Elmustafa (2025), Outgassing Measurements of Bare and Magnetite-Coated Low-Carbon Steel Vacuum Chambers, Journal of Vacuum Science & Technology B 43(6), 064204. DOI https://doi.org/10.1116/6.0004987 ; 기관 공개 원고 https://misportal.jlab.org/sti/publications/25336/attachments/20682/Outgassing%20of%20Bare%20and%20Magnetite_Aiman%20Al-Allaq_Final.pdf ; 데이터 가용성 https://digitalcommons.odu.edu/mae_fac_pubs/196/ .

| 항목 | 공개 내용 및 위치 |
|---|---|
| 용기 | 11.0 L, 표면적 3165 cm², bare/magnetite-coated AISI 1020; §II.A, Fig.1 |
| 제한 요소 | 구리 오리피스 지름 2.00 mm, 두께 0.30 mm, 계산 C=0.36 L/s(공기 20 °C), §II.C Eq.2–3, Fig.2 |
| 가스/온도 | 초기 air-dominated 잔류기체에 질소 환산 게이지 사용; 물 방출 평가. 실험 25 °C 및 가열 조건; 완전 종별 유입 이력 not found |
| 관측 | 양측 CCPG; 압력계 사양 ±30%, SRG 해당 압력대 약 ±10%, C 치수 불확도 ±5%; 물 방출률 불확도 약 30–35%; §II.E.6 Eq.14–15 |
| 곡선 | Fig.4(a,b) 공개 원고 p.19: 25 °C 배기 비교; Fig.6: 가열 포함 사례; Table 2: 회귀 계수 |
| raw 자료 | 기관 기록의 data availability는 합리적 요청을 통한 제공. 직접 다운로드 가능한 원시 시계열 not found |

방출률 식은

$$q_{\rm surf}=\frac{C_o(p_1-p_2)}{A_s},$$

q_surf[Pa·m³/(s·m²)], C_o[m³/s], p[Pa], A_s[m²]; 원 논문은 Torr·L·s⁻¹·cm⁻²이다. 해당 실험에서 압력비 p₁/p₂>30인 조건을 이용했고 분자유동 분석 및 power-law 회귀는 초기 과도 영역을 제외해 수행했다. 기체 종 및 계측 정의를 보존해야 한다. 이 연구는 25 °C, 동일한 형태의 용기에서 펌프 카트를 바꾸는 교차 확인도 설명한다. 따라서 우리 모델에서는 형상만 동일하다고 방출가스 상태가 동일하다고 볼 수 없다는 운영상 근거가 된다. 해당 원고에 있는 Fig.2 및 불확도/온도 보정 내용을 직접 페이지 이미지에서도 확인했다. 전체 전이 검증의 증거로 사용하지 않는다.

### 5.5 LIGO 시운전 기록 — 실험 교정과 다단 배기의 실패 방지

D. Ugolini, S. Vass, A. Weinstein, LIGO Technical Note T000126-00-R, 2000-11-20, Vacuum pressure at the 40 Meter and the new Output Optic Chamber, https://dcc-llo.ligo.org/public/0026/T000126/000/T000126-00.pdf .

§5 Fig.2에서 625 L OOC의 roughing→turbo→ion-pump 단계가 확인된다. 대략 0.5 Torr까지 14 min, 이후 10⁻⁵ Torr까지 75 min이라는 현장 기록이 있다. §6.1 Fig.3은 질소 calibration leak의 방출 후 partial pressure 감쇠 그래프를 보여 준다. 연구진은 RGA 절대압 환산과 질소 기준누설 사이의 약 10배 불일치를 관찰했고 기준누설 값의 오류 가능성을 지적했다. 감쇠 시간으로 속도를 별도로 비교했다. 전체 관 치수·교정 불확도·총압 원시 데이터는 not found. 시운전의 단계별 사건 및 계측 이상 판정용으로만 채택한다. 설비 전체의 정확도 승격 자료로 쓰지 않는다.

### 5.6 데이터 가용성 및 증거 레벨

| 자료 | 공개 관측 위치 | 기하·가스 | 독립 불확도 | P101 적용 |
|---|---|---|---|---|
| Yokogawa 2018 | Fig.5/6, Table 1, Fig.3 교정 | 30 L, 두 내경 및 여러 길이, N₂ | 교정 방법 확인, 수치 not found | 점성/슬립 접근 및 분기압 검증 후보 |
| Chen 2018 | Table 1, Fig.3 | 실제 FAB 펌프, 흡입 시험 | 확장불확도 <5% | 독립 펌프 속도맵 |
| Holloway–Pritchard 2017 | Table 1/2, Fig.2/4 | 대형 용기/배관 및 대기 조건 | 기준계 사양 확인, 전체 not found | 고압 점성 및 제어 입력 |
| Al-Allaq 2025 | Fig.4/6, Table 2 | 11 L, 2 mm 오리피스, 질소환산 압력 | 압력 및 방출률 불확도 보고 | 분자유동/방출 모듈 |
| Ugolini 등 2000 | §5 시간 기록, Fig.2/3 | OOC, N₂ calibration pulse | 불일치 사례, 전체 not found | 펌프 상태 전환·관측기 검증 |

위 각 행의 출처는 해당 절에 기록한 전체 URL이다. 산업 자료에는 그래프와 평균 표가 많지만 충분한 독립 입력과 원자료를 제공한 전체 전이 실험은 not found. 일부 PDF 스크린샷 서버 오류가 발생했다(일본 논문, Senda, LIGO, ITRI, LAPS 및 VacTran). 접근 가능한 텍스트와 표/그림 캡션을 읽어 확인했고 해당 그림을 직접 수치 디지타이징하지 않았다. Agilent p.6과 JLab Fig.2는 이미지로도 확인했다. 숫자를 실제보다 정밀하게 복원하지 않았다.

## 6. (e) 독립 검증 — 장치 인수시험 형식의 사전 판정 계약

### 6.1 기존 자료를 활용한 단계별 시험

공개 자료 중 Yokogawa의 4.50 mm×4 m Fig.5 곡선 전체를 디지타이징 담당자가 따로 보관하고, 1 m/2 m 및 다른 참고자료로 모델을 정한다. 입력은 30 L, N₂, D=4.50 mm, L=4 m, 베이크 후 배기 시작, 실제 S_p map 및 T를 확보할 수 있는 경우 그 이력이다. 예측 출력은 p_c(t)[Pa]와 Π[Pa], 지정 압력 하향통과시간[s]. Table 1의 이론·실측 Π는 이미 읽었으므로 엄밀한 블라인드가 아니며 공개 곡선 회귀시험으로 분류한다. 개별 S_p 및 T, 교정불확도 부족 시 독립 전체 모델 인수시험으로 처리하지 않는다. 출처: https://doi.org/10.1380/vss.61.292 .

Chen의 속도 자료에서는 일부 압력점/독립 시험곡선을 보류하여 펌프맵 보간을 검사할 수 있다. 그러나 이미 공개된 수치를 다시 맞춘 것은 신규 측정이 아니다. JLab Fig.4(b) 등도 다른 모델 계수 및 표면상태를 독립적으로 제공하지 못하면 곡선 재현 검사에 한정한다. 출처: https://acta.imeko.org/index.php/acta-imeko/article/download/IMEKO-ACTA-07%20%282018%29-01-12/pdf ; https://doi.org/10.1116/6.0004987 .

### 6.2 제안하는 실제 현장 held-out 실험 P101-PRACT-H1

이 시험은 앞으로 수행해야 할 설계안이다. 아래 숫자는 실측 문헌에서 찾은 조합이 아니라 범위·목적을 정하기 위한 설계 선택이며 합격 결과는 not found. 기존 H1을 복제하기보다 동일 모델의 독립 부품 데이터와 제어 이력, 센서 오차까지 확인하도록 설계한다.

| 입력/설계 | 사전 고정할 사항 |
|---|---|
| 챔버 | 자유체적 설계값 10 L; 설치 뒤 기준체적 방법으로 독립 측정. 챔버와 펌프측 연결부 체적 별도 측정 |
| 가스 및 T | 건조 공기, 293.15 K 부근의 목표(실제 T(t) 기록). 조성·습도·온도 변화가 모델 범위를 만족하는지 확인 |
| 홀드아웃 배관 | D=4.5 mm, L=0.50 m의 직선 원형관(설계값), ID와 길이·밸브를 독립 측정 |
| 펌프 후보 | Edwards nXDS10i 계열 같은 낮은 기저압의 적합한 펌프 후보를 검토. 해당 실제 일련번호의 S_p(p_s), p_b와 gas ballast 조건을 독립 정상 유입시험으로 먼저 확보 |
| 공급·개도 이력 | 준비된 p_c(0)=1000 Pa(설계값), 안정된 펌프와 알려진 p_s(0), t=0 격리밸브 실제 개방, 공정가스 공급 없음, ballast off 및 고정 운전. 별도 run에서 등록한 개도 단계 사용(독립 밸브맵이 있을 때만) |
| 목표 | p_c 150, 30, 3, 1.8 Pa(설계값); 종료시간은 선정한 실제 장치의 안정성/계측능력에 맞춰 개봉 전에 등록. 목표 미도달은 그대로 기록 |
| 가스부하 | 실제 배기시험과 분리된 누설·pressure-rise·표면 방출 시험. 시간에 따른 T와 준비 이력 기록. 기저압 및 부하로 목표 도달 불가능하면 상태 분류 후 실험계획을 새로 등록 |
| 센서 | 챔버와 펌프 입구에 독립 절대압 센서, 충분한 중첩 CDG 범위 및 교정서, 온도·이벤트 공통 시간축. 샘플 간격은 목표 시간 허용오차 및 센서 동특성에 따라 사전 설정 |
| 학습/보류 | 다른 길이/별도 run에서 closure 확인. 홀드아웃 run 전체 p_c(t), p_s(t), 도달시간은 독립 담당자 보관. 초기 조건·입력 로그·별도 부품 측정만 모델 담당자에게 제공 |
| 반복 | 초기 계획으로 독립 준비 후 3회 이상(제안값). 실제 반복 수와 판정 통계는 시험 능력 및 정밀도 요구로 사전 확정 |

공기 기준 d p̄ 경계를 활용하면 이 설계의 평균압 전이 경계는 약 133.3 Pa(0.6/0.0045), 2.22 Pa(0.01/0.0045)이다. 이는 계산된 경계일 뿐 챔버 압력 목표 자체가 전이를 증명하지 않는다. p_c,p_s로 실제 평균압 및 Kn, Re, Ma를 확인한다. 만일 고압/저압 구간에 각각 유효한 관측점이 충분히 확보되지 않으면 시험은 해당 전이 검증에 부적합으로 분류한다. 선행 독립 펌프맵과 가스부하로 목표 도달 가능성을 확인하고 그 입력만으로 결과를 봉인한다. 출처: Leybold §1.5.3 https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; 펌프 사양 https://global.my.edwardsvacuum.com/Catalog/Pumps/Dry-Scroll-Pumps/nXDSi-Scroll-Pumps/nXDS10i/p/A73601983 ; ISO 21360-1/2 위 표.

### 6.3 지표와 단위

예측값 x_i=p_pred(t_i), 측정값 y_i=p_meas(t_i), i=1,…,N. N은 사전 정한 센서 범위·동기 및 품질 조건에 포함된 점의 수다. 시간원점은 실제 밸브 개방 이벤트로 정한다. 아래는 본 연구의 구체 지표 제안이다.

$$e_i=x_i-y_i\ [{\rm Pa}],\qquad
{\rm RMSE}_p=\sqrt{\frac1N\sum_i e_i^2}\ [{\rm Pa}],$$

$$r_i=\log_{10}(x_i/y_i)\ [{\rm decade}],\qquad
{\rm RMSE}_{\log}=\sqrt{\frac1N\sum_i r_i^2}\ [{\rm decade}].$$

$$e_{\%,i}=100(x_i-y_i)/y_i,\quad
e_t(p^*)=t^*_{\rm pred}-t^*_{\rm meas}\ [{\rm s}].$$

t*(p*)는 사전 정의한 최초 유효한 하향통과 시각(노이즈 지속시간 규칙 포함). 목표 미도달은 누락값으로 숨기지 않는다. p_s를 실측 경계로 입력했다면 p_s를 다시 예측 성공으로 점수화하지 않는다. 실험마다 영역별 RMSE_log, 최대 |r_i|, 압력 목표 도달시간, 별도 펌프맵 오차를 보고한다. 동일 시간격자 또는 압력 decade별 층화 방식을 등록해 특정 구간이 과대표집되지 않도록 한다. 센서 하한 이하는 로그 비교 불가(censored). 수치 검증용 질량 잔차는 등온일 때

$$r_{\rm mass}=\sum_i V_i[p_i(t_1)-p_i(t_0)]-\int_{t_0}^{t_1}(Q_{\rm in}-Q_{\rm out})dt\ [{\rm Pa\,m^3}].$$

일반 비등온에서는 mol 또는 kg 보존 잔차로 변경한다. 수치 수렴, 보존 검사는 독립 물리 검증과 별개. 근거: ASME V&V 20-2009(R2021)의 지정 검증량/지점 및 불확도 비교 원칙 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; 계측 근거 ISO 20146 https://www.iso.org/standard/67152.html .

### 6.4 허용오차를 보고 나서 고르지 않는 방법

실제 공정의 허용 압력 및 배기시간 오차는 not found(사용자 현장 요구가 제공되지 않음). ISO 21360의 펌프 시험 불확도나 벤더 진공계 정확도를 그대로 모델 인수 오차로 채택하지 않는다.

1. 공정 소유자가 공정 진입압, 품질 요구 및 cycle time 예산에서 τ_p(p)[Pa], τ_log[decade], τ_t[s]를 확정한다. 압력을 과소 예측하여 공정을 너무 일찍 시작하는 위험은 별도의 편측 한계로 정할 수 있다.
2. 측정 u_meas, 입력 u_input, 수치 u_num 및 상관을 조사한다. 입력량 x와 공분산 Σ의 민감도 J=∂f/∂x이면 u_input²≈JΣJᵀ. 독립 성분이라는 조건에서 u_val²=u_meas²+u_input²+u_num². 강한 비선형 영역은 별도 표본 전파로 검토한다.
3. ILAC G8 §4.1의 TL(허용한계), AL(인수한계), w=TL−AL 개념을 모델 판정에 차용한다. 예를 들어 사전 합의한 확장불확도 U=k u_val에 대해 양측 절대오차 |e|+U≤τ일 때 합격, |e|−U>τ이면 실패, 사이에는 판정보류(본 연구 제안). k와 동시 판정 위험은 개봉 전에 확정한다. 이것은 ILAC이 규정한 시뮬레이터 공통 의무 판정식은 아니다.
4. u_val이 공정 허용오차와 비슷하거나 더 크면 센서를 개선하거나 사용 목적을 축소한다. τ를 측정 결과에 맞춰 늘리지 않는다. 결과 개봉 전 모델 코드·파라미터/맵 버전, 실제 입력, raw-data 보류 SHA-256, 시간원점, 품질 필터, 지표, 판정 및 solver 설정을 freeze한다. 재보정 후에는 새 독립 run을 지정한다.

근거: ILAC G8:09/2019 §§4–5 https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf ; ASME V&V 20 위 URL; JCGM 100:2008 §§4–6 https://doi.org/10.59161/JCGM100-2008E .

내경 불확도는 우선순위를 높인다. 위 컨덕턴스 식을 미분한 1차 상대 민감도는 점성에서 ∂ln C_v/∂ln D=4, 긴 관 분자유동에서 ∂ln C_m/∂ln D=3. 단 p,T,μ,L은 고정한 결과이다. C/S_p가 작을 때 배관 오차가 유효속도에 크게 전달된다. 직렬식에서 ∂ln S_eff/∂ln C=S_p/(C+S_p), ∂ln S_eff/∂ln S_p=C/(C+S_p). 따라서 계측·보정 예산을 압력과 제한 요소에 따라 나눌 수 있다. 이 값들은 지배식의 민감도 유도이지 실험 합격 오차 수치가 아니다.

## 7. 현장 적용: 학술식과 장비 인수시험 사이의 격차

| 현업에서 확인한 방식 | 학술적 간소화의 위험 | 엔진 변경 제안 |
|---|---|---|
| VacTran 모델 단위로 S(p), C(p), Q(t)를 분리; 펌프곡선 digitizer 제공 | 유량계·펌프 성능 없이 p(t)만 맞추면 원인 혼동 | 맵마다 source, unit, gas, instrument, calibration, valid-range, hash를 보존 |
| ITRI의 실제 설치 펌프 독립 시험 | 공칭 S 하나로 설비 전체를 대표 | 펌프맵, 배관 시험, 조합 시험을 별도 acceptance gates로 분리 |
| VAT의 개도·압력·분자유동 사양 | 밸브를 직관 하나로 치환 | C(p1,p2,a,g,T) 또는 실측맵, valve actual state 및 동작시간 |
| Senda/Yokogawa 배관 제한 및 실제 분기압 차이 | 1/t 감쇠를 무조건 벽면 방출로 설명 | limiting_element와 flow_regime을 분리; 두 압력계·독립 부하 시험 |
| JLab의 표면처리·열이력·계측 불확도 | CAD와 p0만 동일하면 같은 배기라고 가정 | 방출 상태와 열/습도 이력 저장; 검증 조건 밖 경고 |
| ISO·ILAC 인수시험 방식 | 시운전 데이터 보고 임계치 선정 | intended use, tolerance, uncertainty 및 pass/fail/inconclusive 사전 고정 |

근거 URL은 각각 https://www.vactran.com/models.html ; https://www.vactran.com/what-does-vactran-do.html ; https://acta.imeko.org/index.php/acta-imeko/article/download/IMEKO-ACTA-07%20%282018%29-01-12/pdf ; https://www.vatgroup.com/series/butterfly-control-vacuum-valve ; https://sumitomoelectric.com/jp/sites/japan/files/2021-07/download_documents/sei10607.pdf ; https://doi.org/10.1380/vss.61.292 ; https://doi.org/10.1116/6.0004987 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ .

### 7.1 등록 객체와 승격 단계(프로젝트 제안)

구체적으로 geometry_asset에는 자유체적, 포트 역할, line ID/L/단면/피팅과 측정법; conductance_map에는 해당 두 압력, 기체·온도·개도, 계수/단위·유효범위·불확도; pump_map에는 실제 기종/serial/흡입성능/기저압 정의/배압/ballast/회전수·시험 방법; sensor_map에는 교정, 정확도 분모(reading/full scale), 상태, 응답, 중첩 범위; recipe_history에는 실제 입력 타임라인·벤트·가열 및 표면 준비를 둔다. 제조사 데이터가 없는 부분은 inferred, calibrated, measured, unsupported를 구별한다.

저장/복원은 물리시간, n/T, 밸브/펌프 상태, 실제 입력 이벤트 큐, 흡착 부하 상태 및 센서 모델 상태, 외부 솔버 상태와 맵 버전을 포함한다. 시험 전 모델 및 데이터 버전이 동일한지 검사한다. 사용자 제공 엔진의 공통 구조를 적용한 제안이며 실제 구현 여부는 이번 조사에서 확인하지 않았다. FMI capability의 세부 사항은 기존 보고서 및 https://fmi-standard.org/docs/3.0.2/ 참조.

승격은 ① 단위·보존 및 해석해 ② 벤더/독립 부품맵 ③ 점성·분자·전이별 실험 비교 ④ 블라인드 장치 인수 ⑤ 용도·형상·물성 범위 내 최적화의 순서로 제한한다. 관측된 한 장치에서 좋은 결과가 다른 장치에서도 자동으로 보장된다고 주장하지 않는다. 근거: ASME V&V 20 공식 범위 위 URL, Lesker https://www.lesker.com/newweb/technical_info/vacuumtech/pumps_03_pumpdowntimes.cfm .

## 8. 한계 및 판정

- 기존 일반 보고서를 읽고, 새로운 현장 실무 자료를 우선했다. 기본 보존식·Leybold 보간 및 ISO 핵심 측정 정의만 비교를 위해 재사용했다.
- 일부 표준 전문과 벤더 데이터의 원래 시험조건·raw 성능곡선은 not found. VAT 제품 기술표와 MKS 센서 설명 일부는 검색 인덱스로 확인했으며 원 페이지 열기 실패를 표시했다.
- 새로 찾은 공개 자료에는 실제 곡선/표/교정 사례가 있으나 전이 전후의 단일 전체 장치 독립 실험에는 필요한 정보가 모두 갖춰지지 않았다. 논문 그래프의 디지타이징, 엔진 실행, 압력 예측 RMSE, 실제 합격판정은 수행하지 않았다. not found.
- 10 L·4.5 mm·0.50 m·1000 Pa 등의 held-out 설계값과 분기별 지표, 제어 상태 분리, 가드밴드는 본 연구의 선택이다. 실제 공정 오차예산과 시험 준비조건은 공정 소유자의 승인 필요. 공통 엔진의 현재 65/100 및 불확도 4/10에 새 성숙도 점수를 부여하지 않았다.
- 통합 모델을 현장의 안전 인터록이나 펌프 사용 한계의 대체품으로 승인하지 않는다. 운전은 해당 기종 매뉴얼과 설비 운전 절차가 우선한다.

## 9. 최종 권고 — 이번 관점이 우리 경우에 바꾸는 것

| 우리 경우의 권고 | 직접 근거 URL |
|---|---|
| 용기–연결망–펌프–gas-load를 독립 객체 및 맵으로 유지하고 압력별 적분 | https://www.vactran.com/models.html ; https://www.vactran.com/uploads/1/0/1/8/10181625/vactran_3_manual.pdf |
| 기존 Knudsen 모델 유지, Agilent 극한 계수로 단위/차원 교차확인; 복잡 형상은 실측 또는 별도 해법 | https://www.agilent.com/cs/library/brochures/brochure-vacuum-leak-detection-reference-formulas-properties-glossary-5994-5366en-agilent.pdf ; https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; https://www.lesker.com/newweb/technical_info/conductance_calc.cfm |
| 유동 영역, 배관 지배 분기, 장치 제어 전이를 서로 다른 상태로 기록 | https://sumitomoelectric.com/jp/sites/japan/files/2021-07/download_documents/sei10607.pdf ; https://doi.org/10.1380/vss.61.292 ; https://www.mks.com/n/creating-a-vacuum |
| S(p) 독립 측정과 실제 밸브 상태·제한값 저장 | https://www.iso.org/standard/79941.html ; https://acta.imeko.org/index.php/acta-imeko/article/download/IMEKO-ACTA-07%20%282018%29-01-12/pdf ; https://www.vatgroup.com/series/butterfly-control-vacuum-valve |
| 절대압계의 범위·교정·정확도 분모 및 불확도를 별도 계측 계약으로 편입 | https://www.iso.org/standard/67152.html ; https://7id.xray.aps.anl.gov/internal/hardware/vacuum/pfeiffer_gauges/compact_fullrange-instructions.pdf ; https://www.mks.com/docs/ur/barainfo3.aspx |
| 신규 일본 실측곡선, FAB 펌프맵, 산업 대형 용기 제어 자료, JLab 분자영역 자료를 각각 범위 제한된 검증 후보로 등록 | https://doi.org/10.1380/vss.61.292 ; https://acta.imeko.org/index.php/acta-imeko/article/download/IMEKO-ACTA-07%20%282018%29-01-12/pdf ; https://doi.org/10.3382/ps/pex066 ; https://doi.org/10.1116/6.0004987 |
| 누설과 표면방출을 분리하고 실제 열·가스 이력 보존 | https://www.iso.org/standard/68190.html ; https://store-us.semi.org/products/f00100-semi-f1-specification-for-leak-integrity-of-high-purity-gas-piping-systems-and-components ; https://doi.org/10.1116/6.0004987 |
| 신규 held-out 전체 장치 시험에서 사전 오차예산과 가드밴드로 검증; 공개 곡선만으로 독립 합격 처리 금지 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://doi.org/10.59161/JCGM100-2008E |
