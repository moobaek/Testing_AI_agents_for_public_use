---
id: M117-webgpt
question_id: M117
domain: manufacturing-processes
source: webgpt
title: 정량 충전의 차단 지연과 충전량 분산
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LIQUID_FILLING 행의 공정 모델·실측 연결 한계
---
# M117 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M117 연구 보고서 — 밸브 폐쇄 후 잔류 충전에 의한 충전 질량 편차의 축약 물리 모델

조사일: 2026-11-28. 일반 웹 검색으로 국제표준, 국가 계량기관 자료, 공개 실험 논문, 대학 학위논문 및 산업계 기술 자료를 교차 조사했다. Deep Research 미사용.

## 0. 결론 및 판정

**권고: 단순 고정 차단 보정량을 기준 모델(M0)로 두고, 폐쇄 직전 질량유량 × 유효 잔류시간 + 하류 배액 질량을 사용하는 모델(M1)을 기본 물리 모델로 채택한다. 압력·점도·개도 변화가 중요한 경우에는 과도 유량 적분과 하류 액체 재고 상태를 가진 모델(M2)로 승격한다.**

$$
\widehat m_f=m_c+\widehat{\Delta m}_{\rm tail},\qquad
\widehat{\Delta m}_{\rm tail}=q_c t_{\rm eff}+m_d.
$$

여기서 $m_f$는 최종 순충전 질량 [kg], $m_c$는 폐쇄 명령 순간의 실제 수용부 순질량 [kg], $q_c$는 폐쇄 직전 질량유량 [kg/s], $t_{\rm eff}$는 유량 적분을 직전 유량으로 나눈 유효 시간 [s], $m_d$는 위 적분에 포함되지 않은 하류 잔류액 및 비행 중 액체가 해당 제품에 추가되는 질량 [kg]이다. 이 식은 아래의 질량수지로부터 본 보고서가 제안하는 축약식이지, 특정 표준에 그대로 실린 보편 경험식은 아니다.

근거: OIML은 차단 후 공급량의 보정을 허용한다(2017 R 61-1 §5.5, https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf). 실제 중량 충전기는 밸브를 닫은 뒤 떨어지는 양을 고려하여 차단 시점을 결정한다(Tiboni 외, 2020, Electronics 9, 995, https://doi.org/10.3390/electronics9060995). 미세 분주 장치에서는 차단 지연과 실제 초과 분주량의 연결을 독립적 고속 카메라 관찰과 중량법으로 연구했다(Kartmann, 2021, Freiburg 박사학위논문, §2.7, §5.2, https://freidok.uni-freiburg.de/data/219318 ; 공개 전문 https://www.researchgate.net/publication/353443510_Normally-closed_dispensing_valve_and_in-line_pressure_and_flow_sensor_fabricated_in_low-cost_polymer_technology).

| 항목 | 판정 |
|---|---|
| 질량보존 및 시간 적분 | 확립된 물리. ISO 4185 및 NIST 중량 유량계측과 정합. |
| 차단 이전 선제 종료/잔류량 보정 | 확립된 계량기 기능 및 실무. OIML R 61-1 §5.5. |
| 고정 잔류량의 모든 레시피 적용 | 채택 불가. 압력·밸브·유체·시간 변화에 대한 동일성 증명 필요. |
| M1 유효시간과 배액 질량 분리 | 조건부 제안. 독립 실험이 있어야 식별 가능. |
| M2 1차 유량 꼬리 또는 선형 폐쇄 | 축약 가정. 측정한 응답이 해당 형태를 따르는 경우에만 사용. |
| 공개된 다중 설정점의 반복 중량 실험 | 부분 확보. 미세 분주에서는 여러 설정점별 평균/CV/표준편차 그림이 공개됨. |
| 산업 크기 충전기에서 개별 충전별 동기화 원자료와 계측 불확도까지 완비한 공개 데이터 | not found. |
| 대상 공장의 독립 검증 | 미실시. 실제 장비의 계수와 합격 기준은 아직 제공되지 않았음. |

출처: https://www.iso.org/standard/9959.html ; https://doi.org/10.6028/NIST.SP.250-98 ; https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf ; https://doi.org/10.3390/mi4010009 ; https://doi.org/10.3390/electronics9060995 ; https://freidok.uni-freiburg.de/data/219318 .

### 0.1 적용 가정

하나의 제품/용기에 하나의 노즐이 액체를 공급하고, 공급 유체는 우선 단상·거의 비압축성이라고 가정한다. 기준 검증은 물 또는 특성이 독립적으로 측정된 뉴턴 유체로 한다. 배터리 전해액, 금속 가공유, 코팅액, 접착제 등은 동일 질량수지 구조를 공유할 수 있지만 계수와 유효영역은 각 유체·노즐별로 별도 등록한다. 슬러리, 기포, 반응/증발, 접착제 실 끌림, 흡입 복귀가 지배적인 경우는 별도 모델로 처리한다. 이 분류는 적용 설계 판단이며 해당 제품들의 실측 계수는 not found. IEC 60534-2-1:2011의 뉴턴 비압축성 유체 가정과 비뉴턴/슬러리 제외 범위 참고: https://webstore.iec.ch/en/publication/2461 .

## 1. (a) 공정 경계와 계측

### 1.1 무엇이 제품의 변화인가

공정 입력은 공급 유량 또는 공급 압력, 유체의 온도·밀도·점도, 밸브 명령, 밸브 개도/응답, 노즐 형상, 노즐과 제품의 상대 위치 및 제품의 반출 시점이다. 출력은 제품에 남은 순충전 질량과 목표 대비 편차이다. 용기에 도착하지 않은 액체는 제품 질량으로 세지 않는다.

권장 경계:

공급 탱크/펌프 → 유량계 측정면 → 밸브 시트 → 하류 노즐·관의 보유량 → 비행 중 액체 → 제품/용기.

각 경계의 유량이 순간적으로 동일하다고 가정하지 않는다. NIST는 유량계와 수집부 사이 저장 질량 효과를 다루며, 실제 중량 충전 실험은 용기 하중 및 유체 충격에 의한 계측 변화를 별도로 다룬다. 근거: Pope 외(2021) NIST SP 250-98, https://doi.org/10.6028/NIST.SP.250-98 ; Tiboni 외(2020), §2–3, https://iris.unibs.it/retrieve/ddc633e4-1ccc-4e2e-e053-3705fe0a4c80/electronics-09-00995.pdf .

| 이벤트 | 의미와 관측 |
|---|---|
| $t_0$ | 제품 위치 고정, 공용기 tare, 충전 시작 전 |
| $t_\star$ | 제어기가 목표 차단값에 도달했다고 판단한 시점 |
| $t_c$ | PLC/밸브 드라이버의 실제 폐쇄 명령 전기 신호 하강 시점 |
| $t_s$ | 밸브 시트가 닫혀 유효 통과 유량이 정해 둔 검출한계 아래로 내려간 시점 |
| $t_n$ | 노즐에서 마지막으로 해당 제품에 전달되는 액체가 나오는 시점 |
| $t_r$ | 제품이 노즐 아래에서 제거되는 시점 |
| $t_f$ | 배액 및 계량 안정화 후 독립 저울로 최종 순질량을 읽는 시점 |

위 시간은 모두 초 [s]이다. $t_s$는 기계적 착좌와 유량 차단 기준을 모두 기록하는 것이 좋으며 서로 같다고 전제하지 않는다. $t_f$는 $t_r$ 이후일 수 있다. 제품 반출 후 떨어진 액체는 다음 제품 또는 폐액에 귀속시킨다. 이러한 이벤트 구분은 본 보고서의 권고 계측 계약이며, 실제 병 충전기의 tare–충전–최종 계량–zero reset 순서와 대응한다(Tiboni 외, 2020, Fig. 2, https://doi.org/10.3390/electronics9060995).

### 1.2 입력·출력 측정 방법

| 측정량 | SI 단위 | 권장 측정 및 주의점 | 근거 URL |
|---|---|---|---|
| 순충전 질량 $m_i$ | kg | 독립 교정 저울로 충전 전후 질량 차이. 동일 용기 ID, 안정화 조건, tare와 영점 기록. | https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf |
| 질량유량 $q=\dot m$ | kg/s | 코리올리스 유량계 또는 시간 동기화된 중량 수집 기울기. 동적 응답과 영점 따로 측정. | https://www.iso.org/standard/57407.html ; https://doi.org/10.6028/NIST.SP.250-98 |
| 체적유량 $Q$ | m³/s | 교정 체적유량계 또는 $Q=q/\rho$. 유량계 위치 및 밀도 평가 상태를 기록. | https://www.iso.org/standard/9959.html ; https://www.iso.org/standard/57407.html |
| 밀도 $\rho$ | kg/m³ | 실제 액체를 온도·조성별 채취하여 밀도계 또는 교정 체적의 질량 측정. 코리올리스 밀도계도 가능. 물의 밀도를 임의 대입하지 않음. | https://www.iso.org/standard/57407.html ; https://ised-isde.canada.ca/site/measurement-canada/en/laws-and-requirements/field-inspection-manual-volumetric-measuring-devices/part-4-section-27 |
| $\Delta p=p_{\rm up}-p_{\rm down}$ | Pa | 밸브 양쪽 압력의 동시 측정; 탱크 수두나 압력 조절기 설정값만으로 대체하지 않음. | https://webstore.iec.ch/en/publication/2461 ; https://freidok.uni-freiburg.de/data/219318 |
| 동점도가 아닌 동적 점도 $\mu$ | Pa·s | 공정 온도에서 점도 측정. 비뉴턴액은 전단율별 유동곡선 필요. | https://webstore.iec.ch/en/publication/2461 ; https://doi.org/10.3390/mi4010009 |
| 밸브 지연 $d$ 및 폐쇄 램프 $t_v$ | s | TTL/전류 하강, 고속 변위/영상, 압력 또는 유량 응답을 동일 시계로 수집. 센서 지연과 PLC 지연 분리. | https://freidok.uni-freiburg.de/data/219318 ; https://journals.sagepub.com/doi/10.1016/S1535-5535-04-00099-1 |
| 노즐 배액 $m_d$ | kg | 시트 닫힘 전후 수집부를 분리하거나 동기식 다이버터/수집저울로 배액을 계량. 시트 통과량을 이미 적분했다면 중복 가산 금지. 노즐 반출 후 잔류도 계량. | https://patents.google.com/patent/JP5132810B1/en ; https://doi.org/10.6028/NIST.SP.250-98 |
| 비행 중 질량·폐액 | kg | 수집부 및 트레이를 분리 계량하여 공급량과 제품 유입량 차이를 닫는다. 이는 본 보고서의 권고 실험. | https://doi.org/10.6028/NIST.SP.250-98 ; https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf |

표의 배액 분리 장치에 관한 동일한 표준화된 실험 프로토콜 및 공장별 실제 배액량의 공개 수치: not found. 위 방법은 질량수지와 차단 후 낙하 개념에 기초한 실험 제안이다.

### 1.3 질량 및 유량의 측정 방정식

$$
m_i=m_{i,\rm gross}-m_{i,\rm tare}+C_i,\qquad
\bar q=\frac{m(t_b)-m(t_a)}{t_b-t_a},\qquad Q=\frac{q}{\rho}.
$$

$C_i$ [kg]는 영점, 부력, 교정, 필요한 경우 증발 등 적용 가능한 부호 있는 보정의 합이다. $t_b>t_a$이고, 유량 측정의 분자는 실제 해당 측정 경계에서 수집된 질량 변화이다. 이 측정이 평균 유량을 제공할 뿐, 샘플링 대역보다 빠른 밸브 폐쇄 곡선까지 제공하지는 않는다. 부력 보정은 저울의 교정 방식에 맞추어야 한다. 참고: ISO 4185:1980 https://www.iso.org/standard/9959.html ; NIST SOP 26(2019) https://www.nist.gov/system/files/documents/2023/04/30/sop-26-gravimetric-calibration-dynamic-systems-20190508.pdf ; NIST SP 250-98 https://doi.org/10.6028/NIST.SP.250-98 .

미세 분주에서는 증발 보정을 위해 분주 직전·직후의 질량 추세를 회귀하여 동일 시간에서 두 직선의 차를 구하는 GRM을 고려한다. $m^-(t)=a_-+b_-t$, $m^+(t)=a_++b_+t$에서 $\Delta m_{\rm GRM}=m^+(t_{\rm ref})-m^-(t_{\rm ref})$ [kg]. $a$ [kg], $b$ [kg/s], $t_{\rm ref}$ [s]. 진동이 가라앉은 구간을 회귀에 사용하고, 증발이 비선형이면 회귀 가정을 다시 확인한다. Liang 외, 2013, Measurement Science and Technology 24, 025301, https://doi.org/10.1088/0957-0233/24/2/025301 ; ISO 23783-2:2022 §5.3.2 공개 미리보기 https://standards.iteh.ai/catalog/standards/iso/f79dd62c-9363-4813-87c0-5a4d4864a81d/iso-23783-2-2022 .

### 1.4 진짜 질량과 센서 표시를 분리할 것

권장 관측 모델의 가장 단순한 형태는 $y(t)=\mathcal H[m_p(t)+F_{\rm jet}(t)/g]+b(t)+\epsilon(t)$이다. $y$ [kg]는 저울의 환산 질량 표시, $m_p$ [kg]는 제품의 실제 순질량, $\mathcal H$는 계측기 필터 및 기계 응답, $b$ [kg]는 바이어스, $\epsilon$ [kg]는 잡음, $g$ [m/s²]는 중력가속도, $F_{\rm jet}\approx q_p v_{\rm imp}$ [N], $v_{\rm imp}$ [m/s]는 충돌 유체의 상대속도이다. 이는 유체 충격 항을 포함한 간소화된 관측모델 제안이며, 구조 진동이 크면 질량-스프링-댐퍼 모델을 추가한다. Tiboni, Bussola, Aggogeri, Amici(2020), Electronics 9(6), 995, §3 Fig. 10, https://doi.org/10.3390/electronics9060995 ; 공개 전문 https://iris.unibs.it/retrieve/ddc633e4-1ccc-4e2e-e053-3705fe0a4c80/electronics-09-00995.pdf .

특히 $y(t_c)$로부터 계산한 겉보기 초과량과 $m_p(t_c)$로부터 계산한 물리적 초과량은 다르다. 전자에 센서 지연과 충격이 들어 있으면, 이를 다시 밸브 시간으로 더하지 말아야 한다. 위 논문의 가변 유량 표현 중 $q(t)t$ 형태를 임의의 시간변동 유량에 그대로 사용하는 것도 피하고 본 보고서의 시간 적분을 사용한다. 이는 질량수지에 따른 구현 판단이다.

## 2. (b) 기준 문헌과 지배방정식

### 2.1 표준·공식 기술 자료

| 문헌 및 적용 | 사용 범위와 한계 |
|---|---|
| OIML R 61-1:2017, §4.3, §5.5–5.8. https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf | 자동 중량 충전기의 계량·기술 요건. 최종 차단 후 잔류 공급량 보정 허용. 유체별 동적 계수표는 아님. |
| OIML R 61-2:2017, §8, §12. https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf | 실제 충전 시험 절차, 반복수, 독립 기준 계량, 편차/설정 오차 계산. |
| ISO 4185:1980. https://www.iso.org/standard/9959.html | 폐관 액체 유량의 중량법. 부식성·독성 액체 제외. 새 판 작업은 진행 중(https://www.iso.org/standard/94701.html). 공개 서지·범위 확인, 유료 전문 미열람. |
| ISO 10790:2015. https://www.iso.org/standard/57407.html | 코리올리스 질량유량, 밀도, 체적유량의 설치/교정/사용 지침. 공개 범위 확인. |
| IEC 60534-2-1:2011, 2015 corrigendum. https://webstore.iec.ch/en/publication/2461 ; https://webstore.iec.ch/en/publication/22299 | 제어밸브 설치 상태에서 유량 용량 산정. 뉴턴 유체의 비압축 유동식; 비뉴턴/슬러리 등에 그대로 적용하지 않음. 공개 범위 확인, 전문 미열람. |
| Modelica Standard Library 4.0, ValveIncompressible. https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.Valves.ValveIncompressible.html | 유량계수 및 개도 기반 유동, 선택 가능한 2차 임계감쇠 개도 필터. IEC/ISA의 밸브 용량 개념을 구현. 차단 후 노즐 재고 및 제품 수용은 별도 상태 필요. |
| JCGM 100:2008 및 JCGM 106:2012. https://www.bipm.org/en/committees/jc/jcgm/publications | 계측 불확도 전파 및 적합성 판정. 제품 규격이나 모델 검증 합격한계를 대신 정해 주지 않음. |

### 2.2 확립된 핵심: 질량보존

공급 계측면부터 제품까지 제어체적을 잡는다. $q_v$ [kg/s]는 밸브 시트를 실제로 통과하는 질량유량, $q_n$ [kg/s]는 노즐 출구의 유량, $q_p$ [kg/s]는 제품에 도착하는 유량, $h$ [kg]는 시트 하류에서 노즐까지의 보유 질량, $f$ [kg]는 노즐에서 제품까지 비행 중인 질량, $q_{\ell,h}$ 및 $q_{\ell,f}$ [kg/s]는 해당 제어체적에서 폐액/비산/증발 등으로 나가는 유량, $q_{\rm loss,p}$ [kg/s]는 제품에 이미 도착한 뒤 손실되는 양이다.

$$
\dot h=q_v-q_n-q_{\ell,h},\qquad
\dot f=q_n-q_p-q_{\ell,f},\qquad
\dot m_p=q_p-q_{\rm loss,p}.
$$

따라서 $H=h+f$로 두면,

$$
m_p(t_f)-m_p(t_c)=
\int_{t_c}^{t_f}q_v(t)\,dt
+H(t_c)-H(t_f)
-\int_{t_c}^{t_f}(q_{\ell,h}+q_{\ell,f}+q_{\rm loss,p})\,dt.
$$

유량이 공급 유량계에서만 측정되면 유량계–밸브 사이의 저장 질량도 추가해야 한다. 이 식은 질량보존으로 직접 유도했으며, 유량계와 수집부 사이 재고를 다루는 NIST SP 250-98의 물리적 계측 경계와 일치한다(https://doi.org/10.6028/NIST.SP.250-98). 액체가 노즐 하류에 남아 차단 후에 낙하한다는 실제 기술 문헌: 일본 특허 JP5132810B1, https://patents.google.com/patent/JP5132810B1/en (특허 설명, 독립 검증 결과 아님).

$H(t_f)$가 음수가 되지 않도록 하고, 다음 제품의 초기 상태로 이어지는 잔류량을 무조건 0으로 초기화하지 않는다. $q_p$를 직접 측정 또는 모델링한다면 위와 같은 $H$ 보정을 또 더할 필요가 없다.

### 2.3 M0 — 고정 차단 보정량

$$
\widehat m_f=m_c+b_0,\qquad
m_{\rm cut}=m^\star-b_0,\qquad
b_0=\frac1N\sum_{i=1}^{N}(m_{f,i}-m_{c,i}).
$$

$m^\star$ [kg]는 목표 질량, $m_{\rm cut}$ [kg]는 폐쇄 명령을 내릴 순질량, $b_0$ [kg]는 동일 운전영역에서 학습한 평균 초과량, $N$은 교정 충전 횟수이다. $m_c$가 실제 질량이 아니라 저울 표시이면 $b_0$는 물리적 잔류량이 아닌 제어기 경험 보정값이다.

장점: 스테이지 단위 계산이 가장 싸며, 단일 레시피에서 안정적 평균 오차 보정 가능. 한계: 설정점 변경이 말기 유량·폐쇄 상태·노즐 잔류를 변경하면 보정량 자체가 변할 수 있다. 공통 표준 상수가 아니다. 근거: OIML R 61-1 §5.5 https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf ; JP3520644B2의 이전 낙하량/유량을 이용한 차단 보정 https://patents.google.com/patent/JP3520644B2/en ; Kartmann(2021) §5.2의 일정 압력 결과 https://freidok.uni-freiburg.de/data/219318 .

### 2.4 M1 — 유효 폐쇄시간과 하류 배액

$q_c>0$에서

$$
t_{\rm eff}=\frac{1}{q_c}\int_{t_c}^{t_s}q_v(t)\,dt,\quad
m_d=H(t_c)-H(t_f)-m_{\rm loss},\quad
\Delta m_{\rm tail}=q_c t_{\rm eff}+m_d.
$$

$m_{\rm loss}$ [kg]는 §2.2의 적분 손실이며, 이 정의의 $m_d$는 순재고 변화라서 음수일 수도 있다. 정상적인 무손실 배액 모드에서는 $m_d$를 비음수인 추가 도착 질량으로 단순화할 수 있다.

폐쇄 명령 후 $d$ [s] 동안 유량이 일정하고, 이어서 $t_v$ [s] 동안 유량 자체가 선형으로 감소한다면,

$$
q_v(t_c+s)=
\begin{cases}
q_c,&0\le s<d,\\
q_c(1-(s-d)/t_v),&d\le s<d+t_v,\\
0,&s\ge d+t_v,
\end{cases}
\qquad t_{\rm eff}=d+t_v/2.
$$

이는 유량의 선형 램프에 대한 삼각형 면적의 정확한 적분이다. 밸브 개도 선형 감소만으로 유량 선형 감소를 보장하지 않는다. 다른 선택은 지수 감쇠 $q_v=q_c\exp[-(s-d)/\tau]$ ($s\ge d$)이며, 무한 적분은 $t_{\rm eff}=d+\tau$이다. $\tau$ [s]는 측정된 유량 감쇠 시간상수. 실제 유한 관측 $T>d$에서는 $d+\tau[1-\exp(-(T-d)/\tau)]$로 제한한다. 지수 꼬리의 유한 시트 폐쇄 및 누설은 별도 종료 사건 또는 누설 모델로 다룬다.

위 선형/지수 형태는 본 보고서가 제안한 대안이다. 물리 동특성 근거: Kartmann(2021) Eq. (2.33)–(2.35), Fig. 2.24 및 Fig. 5.3, https://freidok.uni-freiburg.de/data/219318 ; Modelica MSL 개도 필터 https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.Valves.ValveIncompressible.html . 보편적으로 어느 꼬리가 맞는지: not found.

M1의 평균 보정은 다음처럼 운영할 수 있다.

$$
m_{\rm cut}=m^\star-(q_c t_{\rm eff}+m_d).
$$

이때 $q_c$를 차단 이전에 예측할 수 있어야 한다. 폐쇄 이후 측정 결과를 제어 입력으로 되돌리는 미래정보 사용은 금지한다.

### 2.5 M2 — 개도, 압력 및 동적 과도 유량

실제 단상 뉴턴 유체에서 밸브/노즐이 지배적인 경우 다음을 후보로 둔다.

$$
Q_{\rm ss}=C_d A(x)\sqrt{\frac{2\max(\Delta p,0)}{\rho}},\qquad q_{\rm ss}=\rho Q_{\rm ss}.
$$

$C_d$ [-]는 형상·유동 조건 의존 유출계수, $A(x)$ [m²]는 실제 유효 기하 단면적, $x$ [-]는 정규화 개도(0–1), $\Delta p$ [Pa], $\rho$ [kg/m³]. 정방향·비압축·관성 지배 흐름의 간소화된 오리피스 형태다. 역류가 필요하면 부호를 보존한 식으로 바꾸고, 공동/플래싱/초크 및 배관 부속 손실을 고려한다. $C_d A$는 결합 식별될 수 있으므로 면적을 독립 계측하거나 제조자 유량계수를 사용한다. IEC 60534-2-1의 정식 설치 용량식은 이 축약식보다 범위가 넓다. 근거: https://webstore.iec.ch/en/publication/2461 ; Oh, Oh, Min(2019), Applied Sciences 9, 2491, https://doi.org/10.3390/app9122491 .

점성 지배 원형 모세관 대안:

$$
Q_{\rm ss}=\frac{\pi r^4\Delta p}{8\mu L},\quad R_h=\frac{8\mu L}{\pi r^4},\quad
I_h=\frac{\rho L}{\pi r^2},\quad I_h\dot Q+R_h Q=\Delta p.
$$

$r$ [m] 반지름, $L$ [m] 길이, $\mu$ [Pa·s] 동적 점도, $R_h$ [Pa·s/m³] 유체 저항, $I_h$ [Pa·s²/m³] 유체 관성계수. 원형 일정 단면, 발달한 층류, 뉴턴 유체, 강체 관, 노즐이 지배저항이라는 가정이다. $\tau=I_h/R_h$ [s]는 이 선형 네트워크의 시간상수이지 전기 밸브의 응답시간은 아니다. Kartmann(2021), Eq. (2.32)–(2.35), https://www.researchgate.net/publication/353443510_Normally-closed_dispensing_valve_and_in-line_pressure_and_flow_sensor_fabricated_in_low-cost_polymer_technology .

모세관에서 기하·점도 민감도는 $dQ/Q=4\,dr/r+d\Delta p/\Delta p-d\mu/\mu-dL/L$이다(위 식 미분). 따라서 특정 미세 노즐의 계수는 대형 오리피스나 다른 노즐에 이전하지 않는다.

단순한 수치 구현으로 아래의 현상론적 1차 응답도 가능하다.

$$
\tau_q\dot q_v=q_{\rm ss}(x(t),\Delta p(t),\rho(t),\mu(t))-q_v,\quad q_v\ge0.
$$

$\tau_q$ [s]는 유량 응답의 식별 시간상수이다. $x(t)$는 독립 측정 또는 밸브 모델의 상태이며 PLC 명령 자체가 아니다. 시트가 완전 밀폐된 이후에도 이 식이 시트 통과 유량을 계속 생산하지 않도록 실제 차단 사건에서 해당 유량을 종료한다. 관성으로 남은 액체 이동은 하류 재고/노즐 방출 상태에서 처리한다. 유연한 배관에서 압력 저장이 중요하면 $C_h\dot p=Q_{\rm in}-Q_{\rm out}$를 추가한다. $C_h$ [m³/Pa]는 유압 용량, $p$ [Pa]. Kartmann(2021) §3.8의 유압 RC 유사 모델과 같은 물리 개념(https://freidok.uni-freiburg.de/data/219318). 1차 형태가 실제 밸브의 진동, 다중 응답, 압력파를 보편적으로 재현한다는 검증: not found.

## 3. (c) 문헌 계수·조건·유효 운전영역

### 3.1 공개된 수치의 의미와 이전 가능성

| 문헌 및 공개 수치 | 측정/실험 조건 | 모델 사용 시 판정 |
|---|---|---|
| Kartmann(2021), §5.2: 폐쇄 약 4.8 ms; 평균 초과량 0.8 µL | 400 mbar 구동, 폐루프 미세 분주. 고속 카메라로 플런저 동작 확인, GRM으로 최종량 측정. | 동일 장치의 차단 보정 근거. 지연 전체와 유효시간은 다르다. 배액의 독립 분리값 not found. https://freidok.uni-freiburg.de/data/219318 ; https://www.researchgate.net/publication/353443510_Normally-closed_dispensing_valve_and_in-line_pressure_and_flow_sensor_fabricated_in_low-cost_polymer_technology |
| Kartmann(2021), Fig. 2.22: 3.8 ms 착좌까지의 이동, 10.9 ms 운동 감쇠 | 별도 플런저 관찰 시험. 반발이 관찰됨. | 정의 및 시험이 다른 4.8 ms와 합치거나 하나의 분포로 사용하지 않음. https://freidok.uni-freiburg.de/data/219318 |
| Kartmann(2021), Eq. 2.32, Fig. 2.24: 노즐 반지름 111.5±3.2 µm, 길이 5.5±0.5 mm; 정상 유량 28.6 및 91.6 µL/s | 물, 구동압 30 및 80 mbar, 각각의 정상 유량. | 유량 스케일 식별 예시. 400 mbar 폐루프 구성의 유량으로 무단 이전하지 않음. https://www.researchgate.net/publication/353443510_Normally-closed_dispensing_valve_and_in-line_pressure_and_flow_sensor_fabricated_in_low-cost_polymer_technology |
| High-Speed Flow Sensing as a Diagnostic Tool in the Development of Microfluidic Systems: 개방 2 ms 미만, 폐쇄 약 5 ms | 유량센서가 저장부와 솔레노이드 사이에 설치된 미세 분주. | 상류 응답 예시. 출구 잔류량·실험 불확도·저자 서지 전문 직접 재확인 not found(페이지 열기 시간 초과). https://journals.sagepub.com/doi/10.1016/S1535-5535-04-00099-1 |
| Oh, S.-B.; Oh, S.-H.; Min, B.-R.(2019), Applied Sciences 9, 2491: 150 g/s × 30 ms = 4.5 g | 저자들의 설계 계산 예. 2 g 예산에 해당하는 시간 약 13.3 ms. | 실제 측정된 폐쇄 계수 범위가 아님. 말기 유량 낮추는 설계 근거. https://doi.org/10.3390/app9122491 |
| Bürkert Type 6013 자료: 2 mm 오리피스에서 물 $K_v$ 0.12 m³/h, 개방 20 ms, 폐쇄 30 ms | 제조자 스위칭 사양. 별도 미국 카탈로그의 응답 정의는 출구 압력 100→10%, 6 bar, 20 °C. | 명령→질량유량 적분 시간으로 직접 사용 불가. 카탈로그 미러 확인, 해당 장비 실측 아님. https://ld-gmbh.com/ld_files/WWW/Web-Attachments/Burkert/01%20Solenoid%20valves/PDF/DS6013-Standard-EU-EN.pdf ; https://sarandy.com.br/wp-content/uploads/2024/09/Burkert-Catalog.pdf |
| Bammesberger 외(2013), Micromachines 4, 9–21: 노즐 직경 제작 공차 ±10 µm에 따른 이론 유량 변화 -18.6%~+21.6% | 해당 미세 노즐, Eq. 2 및 Table 3. | 기하 공차에 관한 계산값. 실측 밸브간 CV와 별개. https://doi.org/10.3390/mi4010009 |

단위 변환: 1 mbar = 100 Pa, 1 µL = 10⁻⁹ m³, 1 ms = 10⁻³ s. 4.8 ms와 30 ms는 서로 다른 장치와 종료 정의의 수치이며, 이를 범산업 밸브 폐쇄시간의 보편적 범위로 부르는 것은 부적절하다. 유량곡선과 제어 경계에 의존하는 $t_{\rm eff}$의 공개 보편 범위, $C_d(x,Re)$의 대상 충전기별 범위, $m_d$와 배액 시간상수의 독립 실측 범위, 유효 범위 전체의 계수 공분산: **not found**.

제조자 $K_v$는 통상 물 기준의 체적유량 용량 계수이지 $C_d$라는 무차원 계수나 지연 시간과 같지 않다. Modelica 공식 문서의 $A_v$ [m²], $K_v$ [m³/h], $C_v$ [US gal/min] 매개변수 구분 참고: https://www.iea-annex60.org/releases/modelica/msl/Modelica%203.2.2/help/Modelica_Fluid_Valves.html . 실제 노즐/배관과 결합한 유량곡선으로 재교정할 것을 권고한다.

### 3.2 유효영역과 실패 조건

다음은 표준의 적용범위, 공개 실험에서 나타난 실패, 본 보고서의 운영 가드를 구분한 것이다.

| 조건 | 근거의 종류 | 실패 시 처리 |
|---|---|---|
| 단상·뉴턴, 낮은 압축성, 교정한 압력·온도·개도 범위 | 확립된 IEC 적용 가정. https://webstore.iec.ch/en/publication/2461 | M1/M2 적용 가능 후보. 기포·비뉴턴·슬러리는 유체별 모델로 전환. |
| 동일 밸브와 노즐, 동일 말기 유량, 동일 제품 반출/대기 조건 | M0 운전 가드 제안. https://freidok.uni-freiburg.de/data/219318 | $b_0$의 설정점별 잔차와 드리프트가 사전 허용한계를 넘으면 M1. |
| 짧은 명령 펄스에서 정상 개도가 성립하지 않음 | Bammesberger 외(2013)에서 물의 10 ms 미만 구간 선형 회귀 성능 저하. https://doi.org/10.3390/mi4010009 | 정상유량×펄스시간 모델 대신 실제 개도·유량 응답, 최소 펄스 제약. |
| 미세 노즐의 첫 분주 누락 및 액적 미분리 | 동일 논문의 실제 관찰(§5.2). https://doi.org/10.3390/mi4010009 | 무분주 사건·잔류 재고를 유지, 해당 관측을 임의 삭제하지 않음. |
| 점성 지배와 관성 지배 전이 | IEC 비난류 보정 및 모세관 연구. https://webstore.iec.ch/en/publication/2461 ; https://freidok.uni-freiburg.de/data/219318 | $Re=\rho vD/\mu$ [-], $v=Q/A$ [m/s], $D$ [m]로 조건 추적, 유량곡선 재식별. 특정 밸브의 전이 임계값 not found. |
| 빠른 폐쇄, 유연관, 압력 진동 | Kartmann의 동적 유압 회로 연구. https://freidok.uni-freiburg.de/data/219318 | 압력 저장/관성 상태 추가, 측정 곡선에서 진동이 분명하면 1차 꼬리 금지. 장비별 임계 폐쇄속도 not found. |
| 저울 충격 및 구조 진동 | Tiboni 외(2020), §2–4. https://doi.org/10.3390/electronics9060995 | 실제 질량과 저울 응답 분리, 독립 안정 계량 사용. |
| 고압 탄산액 및 배압/가스 탈기 | Oh 외(2019)의 카운터프레셔 충전 연구. https://doi.org/10.3390/app9122491 | 단순 물 모델과 분리, 배압·가스 상태와 실제 수용 질량 계측. |
| 점탄성 코팅액, 흡입 복귀, 액적 젖음/제품 이동 | 범위 제외/확장 제안; 비뉴턴 제외 근거 https://webstore.iec.ch/en/publication/2461 | $q_v$ 부호와 배액/폐액 분기 유지. 해당 재료별 정량 경계 not found. |

선형 폐쇄 모델의 유효성을 판정하는 프로젝트 자체 가드(문헌의 보편 한계가 아님): 실험 범위 안의 압력·온도·점도·목표량·말기 유량·노즐 ID·휴지시간 조합에만 사용한다. 훈련 범위 밖에는 out_of_domain을 표시하고, 단순 각 변수의 최솟값/최댓값 내부라도 실험되지 않은 결합 조건은 별도로 판단한다. 압력/유량의 진동, 역류, 누설, 미분주, 반출 후 배액의 발생 시에는 질량수지 형태만 유지하고 해당 축약 계수 모델을 승격하거나 사용을 중단한다.

## 4. (d) 공개 중량 반복 충전 데이터 조사

### 4.1 가장 직접적인 공개 자료: 다중 목표값 폐루프 분주

**Sabrina Kartmann (2021), Normally-closed dispensing valve and in-line pressure and flow sensor fabricated in low-cost polymer technology, University of Freiburg, 박사학위논문.** 공식 소장처 https://freidok.uni-freiburg.de/data/219318 ; 저자 공개 전문 https://www.researchgate.net/publication/353443510_Normally-closed_dispensing_valve_and_in-line_pressure_and_flow_sensor_fabricated_in_low-cost_polymer_technology .

| 원자료 위치 | 공개 내용 | 사용 |
|---|---|---|
| Fig. 2.20, §2.7 | 중량계 XP2U/M, GRM, DI water 실험 구성 | 계측 재현 |
| Fig. 2.22 | 플런저 위치의 시간 변화 | 기계 응답과 반발 검토 |
| Fig. 2.23 | 30/80 mbar 조건별 명령시간과 분주량, 점당 24회 | 설정점별 평균과 산포 |
| Fig. 2.24 | 유량센서 시간곡선 | 동적 유량 모델 |
| Fig. 5.2–5.3, pp. 125–128 | 폐루프 절차 및 3 µL 목표의 예시 입력/유량 곡선 | 센서 지연과 차단 시점 |
| Fig. 5.4, p. 129 | 400 mbar, 목표량 5개 실험점, 점당 24회 평균 및 표준편차, CV 0.6–2.0% | 평균 초과량과 고정 보정의 국소 비교 |

Fig. 5.4는 5개 설정점, 120회 분주에 대한 집계 데이터(5×24)이다. 평균 초과량 약 0.8 µL가 보고됐다. 논문은 폐쇄시간 보정의 추가 구현을 후속 연구로 남겼으므로, 해당 보정의 성능 검증까지 완료되었다고 간주하지 않는다. 저자 공개 전문의 §2.7은 증발 보정과 계측방법을 명시하나, Fig. 5.4의 개별 120개 질량, 모든 입력 시계열, 각 점의 독립 확장 불확도 및 고정된 배액 분리값은 **not found**. Fig. 5.4의 수치를 시각적으로 디지타이즈하는 것은 가능성이 있으나 본 보고서에서 실제 그림 픽셀을 판독하여 개별 원값으로 복원한 것은 아니다.

GRM의 별도 계측방법 논문: Liang 외(2013), Measurement Science and Technology 24(2), 025301, https://doi.org/10.1088/0957-0233/24/2/025301 . 40 nL–1 µL의 연구 범위에서 표준불확도 약 6 nL를 보고했다. 이를 Fig. 5.4의 모든 더 큰 분주량에 자동 적용하지 않는다. Fig. 5.4 전체의 측정 불확도 예산은 not found.

### 4.2 공개 논문: 압력과 개방시간이 다른 반복 분주

**Stefan Borja Bammesberger, Sabrina Kartmann, Laurent Tanguy, Dong Liang, Klaus Mutschler, Andreas Ernst, Roland Zengerle, Peter Koltay (2013), A Low-Cost, Normally Closed, Solenoid Valve for Non-Contact Dispensing in the Sub-µL Range, Micromachines 4(1), 9–21.** DOI https://doi.org/10.3390/mi4010009 ; 전문 https://www.mdpi.com/2072-666x/4/1/9ag .

§4.1–4.2, Fig. 7–8: 물과 66 wt% 글리세롤 수용액(동적 점도 각각 1.03, 16.98 mPa·s), 물 200–400 mbar 및 글리세롤액 800 mbar, 노즐 길이 5.5 mm. 명령시간 1–100 ms, 설정점당 24회 중량법 측정. 물 0.163–11.4 µL, 글리세롤액 0.123–6.6 µL. 저울 XP2U/M 표시 분해능 0.1 µg, 논문이 인용한 GRM 불확도 13.4 nL 미만(해당 연구의 조건 및 원문 표현, coverage factor 상세는 별도 계측 논문 확인 필요).

Table 3의 공개 집계 수치(물 400 mbar, 5 ms, 동일 조건 4개 밸브):

| 밸브 ID | 24회 평균 체적 [µL] | run 내부 CV [%] |
|---|---:|---:|
| 1 | 1.16 | 1.9 |
| 2 | 1.07 | 2.4 |
| 3 | 0.83 | 5.7 |
| 4 | 1.02 | 2.2 |

출처: Table 3, https://www.mdpi.com/2072-666x/4/1/9ag . 밸브간 평균에 대한 CV는 14.7%로 보고됐다. 이 수치를 동일 밸브 내 반복오차로 사용하지 않는다. Fig. 7–8에서 설정점별 반복 평균과 산포를 얻을 수 있으나 개별 측정 CSV는 not found. 실측은 질량 기반 체적 환산이며 $m=\rho V$로 질량 단위 환산 시 실제 시험 온도 밀도 및 그 불확도를 가져와야 한다. 물의 근사 밀도로 계산한 수치는 원자료 질량과 구별한다.

해당 장치의 전체 시간구간 $R^2$는 물 0.9957, 글리세롤액 0.9917; 짧은 10 ms 미만 구간 물 0.8395, 글리세롤액 0.9977이었다. 일부 첫 분주가 누락됐다. 따라서 전체 회귀계수가 높다는 이유만으로 매우 짧은 펄스의 선형 모델을 승인하면 안 된다(§5.1–5.2, https://doi.org/10.3390/mi4010009).

### 4.3 산업 규모의 보완 자료

**SeBu Oh, SeHoon Oh, ByeongRo Min (2019), Development of High-Efficiency, High-Speed and High-Pressure Ambient Temperature Filling System Using Pulse Volume Measurement, Applied Sciences 9(12), 2491.** https://doi.org/10.3390/app9122491 ; https://www.mdpi.com/2076-3417/9/12/2491 .

Fig. 8–9, Table 1–2 및 §4.2–4.3에서 500 g 목표, 10개 밸브 정확도 비교와 동일 밸브 10회 반복을 보고한다. 3 bar, 분당 350병 이상 운전 사례. 본문 평균 501.4/501.9 g, 다른 요약에는 표준편차 0.57 g; 검색 서비스가 제공한 표 본문은 Table 1과 2 모두 평균 501.9 g, SD 0.38 g로 표시되어 서로 구분이 불명확했다. 출판사 직접 열기는 HTTP 429로 실패했다. 따라서 이 숫자들을 하나의 정제된 원자료로 합치거나 동일 반복 표의 정확한 SD라고 단정하지 않는다. 다중 질량 목표, 개별 반복 질량 파일, 독립 저울 불확도 및 명령시각–최종량 쌍: not found. 이 논문은 대용량 운전 및 말기 유량 감소의 정성/설계 근거로만 사용한다.

**Monica Tiboni, Roberto Bussola, Francesco Aggogeri, Cinzia Amici (2020), Experimental and Model-Based Study of the Vibrations in the Load Cell Response of Automatic Weight Fillers, Electronics 9(6), 995.** https://doi.org/10.3390/electronics9060995 ; 공개 전문 https://iris.unibs.it/retrieve/ddc633e4-1ccc-4e2e-e053-3705fe0a4c80/electronics-09-00995.pdf . §2 Fig. 2–9, §3 Fig. 10 이후의 계량 및 진동 실험은 관측모델에 유용하다. 모델에 맞추어 식별된 유량 곡선을 독립 유량 실측이라고 간주하지 않는다. 여러 목표량의 반복별 최종 순질량 원표와 독립 불확도: not found.

**A. Sahay, M. Brown, F. Muzzio, Paul Takhistov (2013; 온라인 2012), Automated Drop-on-Demand System with Real-Time Gravimetric Control for Precise Dosage Formulation, Journal of Laboratory Automation 18(2).** https://doi.org/10.1177/2211068211433398 ; 전문 https://journals.sagepub.com/doi/10.1177/2211068211433398 . Fig. 6은 5/10/20/30/40 ms 명령시간의 누적 질량, Fig. 7은 100 aliquot 질량, Fig. 8은 조건당 10회 반복 dosage의 RSD를 제공한다. 250 ms 저울 기록 간격. 한 dosage의 반복도이지 단일 밸브 폐쇄당 반복 질량과 같지 않다. 개별 펄스의 ms 급 실제 유량, 완전한 불확도 예산, 원시 질량 CSV: not found.

### 4.4 유량계측의 불확도와 충전 원자료를 혼동하지 말 것

Pope, J. G.; Johnson, A.; Filla, J.; Bean, V. E.; Moldover, M. R.; Boyd, J.; Crowley, C. J.; Shinder, I.; Gillis, K. A.; Wright, J. D. (2021), Liquid Flow Meter Calibrations with NIST's 15 kg/s Water Flow Standard, NIST SP 250-98, https://doi.org/10.6028/NIST.SP.250-98 ; https://www.nist.gov/publications/liquid-flow-meter-calibrations-nists-15-kgs-water-flow-standard . 물 0.22–15 kg/s에서 질량유량 확장불확도 0.022%, 체적유량 0.023%(약 95% 수준)를 제시한다. 이는 국가표준 유량 교정시설의 조건이지 특정 충전기 밸브나 최종 충전 질량의 불확도가 아니다.

NIST 미소유량 표준은 물 0.16 µg/s–16 mg/s와 불확도 $0.1\,\mathrm{\mu g/s}+0.002q$ ($q$를 µg/s로 표시, 95% 수준)를 제시한다. https://www.nist.gov/laboratories/tools-instruments/gravimetric-standard-liquid-micro-flow . 이 자료 역시 충전 펄스 개별 반복 원자료가 아니다.

### 4.5 공개 데이터 확보 현황

| 증거 요구 | 찾은 최선의 자료 | 판정 |
|---|---|---|
| 동일 밸브의 복수 목표량과 반복 | Kartmann Fig. 5.4 | 공개 집계 있음 |
| 복수 압력/명령시간 및 반복 | Kartmann Fig. 2.23; Bammesberger Fig. 7–8 | 공개 집계 있음 |
| 독립 폐쇄 동특성 | Kartmann Fig. 2.22; Fig. 2.24 | 부분 확보, 실험 간 구성 구분 필요 |
| 실제 산업 규모 반복 | Oh 외 Fig. 8–9 | 단일 목표의 공개 요약, 표 재확인 제한 |
| 다중 산업 설정점에서 모든 충전별 실측 질량·명령·압력·유량·배액 동기화 | not found | 독자 실험 필요 |
| 실제 배터리/금속/코팅/조립 공정 유체별 공통 검증표 | not found | 유체·장비별 자료 필요 |

검색은 liquid filling valve shut-off/afterflow/inflight, gravimetric dispensing repeated fills, dynamic weighing, control valve sizing, 日本語 落差量 관련 특허, 중량법 불확도 및 공개 데이터셋에 집중했다. 접근 제한으로 확인하지 못한 부분을 데이터 부재와 동일시하지 않았다. 위 not found는 이번 조사에서 확인된 공개 증거의 한계이며 전 세계적으로 자료가 없다는 뜻이 아니다.

## 5. (e) 독립 보류 검증 및 사전 합격 계약

### 5.1 공개 문헌으로 가능한 보류 시험

Kartmann Fig. 2.23/2.24와 Fig. 5.4(https://freidok.uni-freiburg.de/data/219318 ; https://www.researchgate.net/publication/353443510_Normally-closed_dispensing_valve_and_in-line_pressure_and_flow_sensor_fabricated_in_low-cost_polymer_technology)를 활용할 수 있는 계획:

1. 원문 그림을 원 해상도로 확보하고 도표 좌표·축 단위·오차막대 정의를 등록한다. 추출자 두 명 또는 재디지타이즈를 통해 추출 불확도를 별도 기록한다. 원시 데이터가 아니므로 source_kind=figure_digitized로 표기한다.
2. 같은 하드웨어/액체/제어 레시피임이 확인된 설정점들만 하나의 그룹으로 구성한다. Fig. 5.4의 400 mbar 다섯 목표 중 하나를 결과를 열기 전 고정된 규칙(정렬 후 가운데 목표)으로 보류하고 나머지 네 점에서 M0를 학습할 수 있다. 보류점의 최종 평균 분주량과 산포를 예측한다. 목표값만으로는 실제 폐쇄 직전 유량을 알 수 없으므로 이 시험은 M0의 보간 검증이지 M1/M2 물리계수 독립 검증이 아니다.
3. M1의 독립 검증은 Fig. 2.24 같은 별도 응답 실험의 적분 유효시간, 해당 시험의 독립 배액 측정, 동일 구성의 보류 압력점 입력 이력이 함께 있어야 한다. 현재 필요한 동기화 시계열/배액량의 조합: not found. 특히 §5.4의 평균 초과량 0.8 µL를 이미 열람했으므로 이 보고서 자체를 결과를 보지 않은 진정한 블라인드 시험이라고 주장하지 않는다.
4. 목표점별 평균 오차는 µL 또는 밀도가 확인될 경우 mg로 평가한다. 집계 그림만으로 개별 충전의 RMSE, 미분주율 및 예측구간 커버리지를 복원하지 않는다. 실제 보류 결과는 미계산/미검증이다.

### 5.2 대상 장비에서 실행할 독립 실험 (권고)

OIML R 61-2:2017 §8.2–8.5는 실제 제품 시험, 기준계량 및 최소 반복수를 규정한다(https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf). Table 1의 단일 충전기 기준 최소 횟수는 목표 질량 1 kg 이하 60회, 1–10 kg(1 kg 초과) 30회, 10–25 kg(10 kg 초과) 20회, 25 kg 초과 10회이다. §8.4는 기준계량 오차를 해당 허용편차/설정오차의 1/3 이하로 제한한다. 이는 적용 대상 자동 중량 충전기의 계량 시험 규정이며 모든 실험실 분주기 또는 모델 검증의 법적 요건으로 확대 해석하지 않는다. 본 프로젝트는 1 kg 이하 실험에서 조건당 60회라는 기준을 참고하되 최종 필요 표본수는 허용오차 및 예상 산포를 기반으로 사전 결정한다.

권고 순서:

- 독립 계수 실험 A: 정상 유량을 목표 질량과 분리하여 측정. 압력·개도·온도·점도 범위를 교차 배치하고 유량계 영점 및 반복 교정을 수행한다. $C_dA$ 또는 유량 지도 추정.
- 독립 계수 실험 B: 동일 시계로 밸브 드라이버 하강, 변위, 압력 및 유량 측정. 폐쇄 전 안정 $q_c$와 차단 후 $\int q_v dt$로 $t_{\rm eff}$를 산출한다. 전기/기계/센서 지연을 구분하고 $d$, $t_v$ 또는 $\tau$를 구한다.
- 독립 계수 실험 C: 밸브 하류 잔류량, 반출 전 제품 배액, 반출 후 폐액을 별도 수집해 $H(t_c)-H(t_f)$ 및 손실을 산정한다.
- 반복 충전 실험 D: 목표량·말기 유량·압력·온도·노즐 ID·휴지시간을 블록으로 교차 배치. 같은 밸브의 반복성과 밸브 간 차이를 분리한다. 교정과 검증의 단위를 행이 아닌 설정점/노즐/날짜 그룹으로 구분한다. 보류 그룹의 출력은 별도 담당자가 잠그고, 입력만 공개한다.
- 평가 E: A–C에서 얻은 계수와 학습 그룹만 이용해 동결된 모델을 실행한다. 검증 전 파일 해시, 계수, 코드 버전, 허용오차, 불량 분류 규칙을 기록한다. 개별 시점/충전별 오차를 공개한다. 결과를 보고 재교정하면 새 보류 그룹을 사용한다.

이는 표준에 기반한 본 보고서의 실험 설계 제안이지 해당 장비에서 수행된 시험이 아니다. 유량 교정 방법: https://doi.org/10.6028/NIST.SP.250-98 ; 독립적 중량 계량 기준: https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; 계측 불확도: https://www.bipm.org/en/committees/jc/jcgm/publications .

### 5.3 독립 보류 케이스의 구체 계약 및 계산 예시

다음은 입력·기댓값 단위를 완전히 명시한 **합성 단위시험**으로, 문헌 실측 계수나 실제 보류 측정결과가 아니다. 향후 동일 구조의 실제 실험을 사전 등록하기 위한 예시이다.

| 항목 | 가정 입력(합성) |
|---|---|
| 제품 목표 | 250.0 g |
| 물리 시계 | 초, 충전 시작 0 s |
| 밸브 유량 이력 | 0≤t<1.00 s: 50 g/s; 1.00≤t<2.95 s: 100 g/s |
| 폐쇄 명령 | 2.95 s, 이때 제품 질량 245.0 g |
| 폐쇄 지연 | 0.020 s 동안 100 g/s |
| 선형 감쇠 | 다음 0.040 s 동안 100→0 g/s |
| 별도 잔류 | 초기 하류 재고에서 0.30 g이 제품에 추가 도착. 앞선 적분에 미포함 |
| 관측 | 제품 반출은 3.20 s, 최종 안정계량 3.50 s; 3.20 s 전에 배액이 전부 끝난다고 가정 |
| M0 교정 조건 | 말기 50 g/s, 동일 지연·램프·배액이면 보정량 2.30 g |
| 예측 단위 | g; 유량 g/s; 시간 s. 엔진 내부는 kg, kg/s 사용 |

$$
m_c=50(1)+100(1.95)=245.0\ \mathrm g,\qquad
t_{\rm eff}=0.020+0.040/2=0.040\ \mathrm s.
$$
$$
\Delta m_{\rm M1}=100(0.040)+0.30=4.30\ \mathrm g,\quad
\widehat m_{f,\rm M1}=249.30\ \mathrm g,\quad
\widehat m_{f,\rm M0}=247.30\ \mathrm g.
$$

M1과 M0의 예측차는 2.00 g. M1의 목표 대비 예측오차는 -0.70 g이지만, 관측 대비 검증오차는 관측이 없으므로 not found. 질량수지·선형 램프 적분만 검사하는 단위시험이다. 합성 케이스의 선택 근거는 잔류량 보정 원칙(https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf)과 말기 유량×지연의 설계 계산(https://doi.org/10.3390/app9122491)이며, 표의 숫자들은 본 보고서의 가정이다.

실제 보류 시험에서는 이 입력 형태의 이력과 독립적으로 교정한 계수를 사용하되 위 숫자를 강제로 맞추지 않는다. 예측 알고리즘에는 $m_c$의 독립 관측값을 제공하는 방법과 전체 $m_p(t)$를 자체 예측하는 방법을 구분한다. 전자는 꼬리 모델 검증, 후자는 제어 포함 전체 공정 검증이다.

### 5.4 오차 지표의 정의와 분모

$i=1,\ldots,n$은 한 보류 조건 내 모든 충전, $m_i$ [g]는 독립 계량값, $\widehat m_i$ [g]는 사전에 생성한 예측, $m^\star_i$ [g]는 목표, $e_i=\widehat m_i-m_i$ [g]이다.

$$
\bar m=\frac{\sum_i m_i}{n},\quad
s_m=\sqrt{\frac{\sum_i(m_i-\bar m)^2}{n-1}},\quad
CV=100\frac{s_m}{\bar m}\ [\%].
$$
$$
\operatorname{Bias}=\frac{\sum_i e_i}{n},\quad
MAE=\frac{\sum_i|e_i|}{n},\quad
RMSE=\sqrt{\frac{\sum_i e_i^2}{n}}.
$$

Bias/MAE/RMSE의 단위는 g. 목표 대비 공정 편차 $z_i=m_i-m^\star_i$ [g]와 모델 예측오차 $e_i$를 구분한다. 일정 목표에서 설정 평균 오차 $se=\bar m-m^\star$, 최대 평균 편차 $md_{\max}=\max_i|m_i-\bar m|$이다. OIML R 61-2 §8.7–8.9가 설정오차와 평균편차를 분리한다(https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf). CV 정의의 분주 연구 근거: https://doi.org/10.3390/mi4010009 . 모델 MAE/RMSE는 본 보고서의 평가 지표 정의다.

잔류 충전량의 별도 오차는 $e_{{\rm tail},i}=\widehat{\Delta m}_{{\rm tail},i}-(m_{f,i}-m_{c,i})$ [g]로 정의한다. 실제 $m_c$ 독립계측이 없으면 잔류 오차를 평가할 수 없으므로 not found로 표시한다. 규격 외 비율은 $n^{-1}\sum_i \mathbf 1\{m_i<LSL_i\ {\rm or}\ m_i>USL_i\}$; 분모는 평가 대상으로 사전 지정한 전체 충전 건수이고 미분주를 임의 제외하지 않는다. 결측/센서 오류는 사전에 정한 분리 규칙과 수량을 공개한다.

### 5.5 불확도, 허용한계와 판정 규칙

JCGM 100:2008 및 JCGM 106:2012, https://www.bipm.org/en/committees/jc/jcgm/publications ; https://doi.org/10.59161/JCGM100-2008E 를 참고한다. 측정 불확도, 제품 규격, 모델의 사용 목적상 허용오차는 서로 다른 개념이다.

일차 전파의 예:

$$
u_c^2(y)=J\Sigma J^T,\qquad J_j=\frac{\partial y}{\partial \theta_j}.
$$

$y$ [g]는 질량 예측, $\theta$는 입력 및 계수, $\Sigma$는 해당 단위의 공분산행렬, $J$는 감도 벡터. M1의 계수가 독립이라고 가정한 특수 예:

$$
u^2(\Delta m)=t_{\rm eff}^2u_q^2+q_c^2u_t^2+u_d^2.
$$

여기서 $u_q$ [g/s], $u_t$ [s], $u_d$ [g]. 상관이 있으면 공분산 항을 추가한다. 최종 예측에는 명령 순간 질량의 불확도와 센서/수치적분 오차를 포함하며, 검증 차이의 불확도에는 독립 기준계량을 합친다. 반복 생산 산포는 저울 불확도와 동일하지 않으며, 단일 충전 예측구간과 평균의 신뢰구간도 구별한다.

사전 규칙 제안(보편 기준 아님):

- 먼저 공정 책임자가 모델을 이용해 판단할 레버와 실제 제품 질량 규격을 정한다. 예를 들어 가상의 250 g 제품 규격이 ±3 g이고, 그 중 모델의 허용 오차를 1 g으로 배정한다. 이 수치는 연구자가 정한 예시이며 규제값 또는 실제 제품 사양이 아니다.
- 사전에 기준계량 및 입력/수치오차 예산을 편성하고, 예를 들어 결합 확장불확도 $U_e\le0.25$ g을 요구한다. 이 값 역시 예시. 기준 저울의 표시 분해능만으로 불확도 요건 충족을 선언하지 않는다.
- 보류 설정점별 평균 예측 오차에 대해 $|\bar e|+U_{\bar e}\le T_{\rm bias}$, 단일 건에 대해서는 보수적 규칙 $|e_i|+U_{e,i}\le T_{\rm ind}$를 사전 선택할 수 있다. $T_{\rm bias},T_{\rm ind}$ [g]는 사전 모델 허용오차, $U$ [g]는 정해진 포함 수준에서의 확장불확도. 예시 $T_{\rm ind}=1$ g, $T_{\rm bias}=0.5$ g. 모든 개별 건 기준이 너무 엄격한 용도는 사전에 목표 커버리지 및 그 이항 신뢰한계를 정한다. 결과를 본 뒤 규칙을 바꾸지 않는다.
- $|e|-U_e>T$이면 부적합, $|e|+U_e\le T$이면 적합, 그 사이는 판정 유보로 정의할 수 있다. 불확도가 허용한계보다 커도 합격시키지 말고 계측을 개선한다. 이 가드밴드 예시는 JCGM 106의 불확도 고려 의사결정에 근거한 프로젝트 설계이다.
- M0와 M1/M2는 동일 보류 충전에서 비교하고, 사전 설정된 허용오차 달성과 모델 복잡도를 함께 평가한다. M1이 기준보다 개선됐더라도 사용 목적상 한계를 넘으면 승인하지 않는다. 반대로 M0가 모든 승인 영역에서 충분하면 M2를 강제로 선택하지 않는다.

실제 제품의 허용오차, 대상 저울의 $U_e$, 목표 산포, 필요한 통계 검정력 및 측정 완료된 보류 결과: not found.

## 6. 이산시간 공통 물리 엔진으로 구현

### 6.1 큰 생산 틱과 작은 물리 사건 분리

시뮬레이터의 스테이지가 밸브의 밀리초 사건보다 길다면, 스테이지 틱에서 밸브를 열거나 닫힌 상태로만 판단하여 한 틱 전체에 유량을 곱하지 않는다. 구간을 명령/응답 사건에서 나누거나 해석적 구간 적분을 사용한다. 근거는 NIST의 적분 중량 유량 측정(https://doi.org/10.6028/NIST.SP.250-98)과 밀리초 밸브 실험(https://freidok.uni-freiburg.de/data/219318); 다음 식은 본 보고서의 수치 구현 유도이다.

1차 응답에서 $q_{\rm ss}$와 $\tau$가 한 구간 $[t_k,t_k+\Delta t]$에서 일정하면,

$$
a=\exp(-\Delta t/\tau),\qquad q_{k+1}=q_{\rm ss}+(q_k-q_{\rm ss})a,
$$
$$
\Delta m_{v,k}=q_{\rm ss}\Delta t+(q_k-q_{\rm ss})\tau(1-a).
$$

$q$ [kg/s], $\tau,\Delta t$ [s], $a$ [-], $\Delta m_{v,k}$ [kg]. $\tau=0$인 즉시응답 모드는 별도 $q_{\rm ss}\Delta t$ 분기로 처리한다. 명령이나 압력이 바뀌는 사건에서 구간을 분리하고 하류 보유량의 질량수지와 결합한다. 유량 자체가 선형인 폐쇄 램프는 양끝 유량의 산술평균×구간 길이로 정확히 적분 가능하다. 동일 구간을 더 잘게 나눠도 동일 유량 이력의 총질량이 변하지 않아야 한다.

시간 스텝 선정의 보편적인 실증 한계는 not found. 권고: 센서 응답보다 빠른 사건을 관측할 때 원하는 질량오차 예산 $T_{\rm time}$ [kg]에 대해 시간오차 $|\delta t|\le T_{\rm time}/q_{\max}$ [s]를 사전 검토한다(유량 상한을 이용한 적분 오차 경계). 모델의 수치 허용오차는 스텝 반감 실험으로 검증하고, 실제 허용오차와 분리한다.

### 6.2 상태, 어댑터, 센서, 레버

| 레코드 | 권고 필드 |
|---|---|
| material | 유체 ID, 밀도 함수, 점도 함수, 조성/온도 범위, 계측 출처 |
| equipment | 밸브/노즐 ID, 유량계수 또는 유량맵, 응답 파라미터, 누설/흡입 복귀 옵션, 설치 형상 |
| recipe | 목표 질량, 단계별 유량·압력 명령, coarse/fine 전환, 폐쇄 보정, 반출 시간 |
| physical_state | 현재 시각, 개도, 시트/노즐 유량, 하류 저장 질량, 비행 중 질량, 제품 순질량, 폐액 질량 |
| controller_state | PLC 샘플 시각, 필터 내부 상태, 폐쇄 명령 대기, 보정 추정치 |
| observation | 측정값, 센서 위치, SI 단위, 타임스탬프, 교정·불확도 ID |
| validation | 장치/유체별 교정 범위, 파라미터 출처, 보류 그룹 ID, 사전 합격계약, 실행 결과, out_of_domain 상태 |

이 구조는 본 보고서의 설계 제안이다. Modelica의 비압축 밸브 및 개도 필터를 재사용하되, 제품에 귀속되는 잔류질량 및 이산 사건은 별도 어댑터로 관리한다. Modelica의 leakageOpening 기본값은 문서상 수치 안정화를 위한 최소 개도이므로 실제 물리 누설계수로 오인하거나 장시간 누적 충전에 반영하지 않는다. https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.Valves.ValveIncompressible.html .

유량/압력 모델을 FMI로 실행할지 자체 M1로 실행할지는 실제 검증 정확도와 실행비용에 따라 선택한다. 보정값, 노즐 배액 상태, 직전 제품 상태, 밸브 명령의 미완료 시간, 난수 상태를 저장/복구 대상에 포함한다. 별도 센서 계층에서 모사 잡음을 생성하고, 실제 제품 질량 상태에는 계량 잡음을 직접 더하지 않는다.

### 6.3 변화 원인의 확률 모델

M1에서 충전별 변수 $q_{c,i}$, $t_{{\rm eff},i}$, $m_{d,i}$의 변동이 있으면 초과량 변동은 1차 근사에서

$$
\operatorname{Var}(\Delta m)\approx g_\theta^T\Sigma_\theta g_\theta,\qquad
g_\theta=(t_{\rm eff},q_c,1)^T.
$$

분산 단위 kg²(또는 모두 g 기반이면 g²). 이는 위의 감도 전파에 따른 도출식이다. 공통 밸브/노즐 고정효과, 동일 밸브 내 반복 변동, 압력·온도 공통 원인 및 장기 드리프트를 별도 층으로 식별하는 것을 권고한다. Bammesberger 외 Table 3의 밸브간 CV와 run 내부 CV 구분이 근거(https://doi.org/10.3390/mi4010009); 불확도 전파 근거 https://www.bipm.org/en/committees/jc/jcgm/publications .

하나의 정규분포를 모든 오류에 부여하거나, 음수 질량을 사후 clipping하여 평균이 변하는 문제를 방치하지 않는다. 미분주/막힘/누설이 보이면 별도 이산 사건 모형을 평가한다. 분포 종류 및 모수의 대상 장비별 실측 증거: not found.

## 7. 확립된 것, 실무, 논쟁·미확립 구분 및 최종 채택

| 구분 | 내용 | 출처 |
|---|---|---|
| 확립된 원리 | 질량수지, 유량의 시간적분, 밀도에 따른 질량–체적 변환 | https://www.iso.org/standard/9959.html ; https://doi.org/10.6028/NIST.SP.250-98 |
| 표준화된 실무 | 자동 중량 충전기의 잔류 공급량 보정, 독립 반복 충전 시험 | https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf ; https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf |
| 장비별 실험 사실 | 특정 미세 분주기의 폐쇄 지연 및 초과량, 짧은 펄스의 비선형 및 첫 분주 누락 | https://freidok.uni-freiburg.de/data/219318 ; https://doi.org/10.3390/mi4010009 |
| 통상적 공학 접근 | 말기 유량 감소 및 차단 선행, 이전 낙하량/유량으로 보정 | https://doi.org/10.3390/app9122491 ; https://patents.google.com/patent/JP3520644B2/en |
| 경쟁하는 모델 가정 | 고정 질량 보정 vs 유량 비례 보정 vs 동적 유량/배액 상태. 적용 범위가 넓을수록 반드시 더 정확하다는 증명은 not found. | https://freidok.uni-freiburg.de/data/219318 ; https://doi.org/10.3390/mi4010009 |
| 검증되지 않은 주장 | 모든 산업에 공통인 지연·배액량·유출계수·허용오차, 하나의 전역 지수 꼬리, 공개 실험으로 본 엔진의 정확도 합격 | not found |

최종 판정: 물리 모델 구조는 채택 후보, 수치 계수는 장비별 교정 대기, 독립 실측 검증은 보류. 공장 시뮬레이터 내 시나리오 및 레버 탐색에 사용하는 것은 가능하지만 실제 품질 합격을 예측한다는 승인과는 구별한다. 본 보고서는 폐쇄 지연과 노즐 배액을 한 보정량에 묻지 않고 독립 식별을 우선한다.

조사/작업의 한계: ISO/IEC 유료 표준 전문은 읽지 않았으며 공개 범위 및 공개 구현 문서로 한계를 확인했다. 일부 출판사 원문 요청은 429/403/시간 초과, OIML R 61-2 및 Tiboni 논문 일부 PDF 페이지의 화면 조회는 캐시 오류가 있었으나 본문 텍스트를 읽었다. Freiburg 공식 소장처의 동적 페이지에서 전문 직접 추출이 되지 않아 저자 공개 전문을 사용했다. Oh 외 논문의 표 요약 충돌은 미해결로 남겼다. 원시 데이터의 디지타이즈·보류 시험·대상 장비 독립 계수 측정은 수행하지 않았다. 출처의 범위와 조건을 넘어서는 가정은 합성 예시 또는 권고로 표시했다.

## 8. 권고–근거 URL 대응표

| ID | 권고 | 지지하는 출처 URL | 증거 수준/제한 |
|---|---|---|---|
| R1 | 순충전 질량을 독립 중량법으로 계측 | https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; https://www.iso.org/standard/9959.html | 표준, 적용범위 확인 |
| R2 | 질량유량·밀도를 구분하고 센서와 제품의 제어체적을 구분 | https://www.iso.org/standard/57407.html ; https://doi.org/10.6028/NIST.SP.250-98 | 계량 지침 및 국가표준 |
| R3 | 차단 후 잔류량을 별도 기록하고 M0 기준 보정 유지 | https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf ; https://freidok.uni-freiburg.de/data/219318 | 표준 기능 및 실험 사례 |
| R4 | M1의 $q_c t_{\rm eff}+m_d$를 기본 후보로 사용 | https://doi.org/10.3390/app9122491 ; https://patents.google.com/patent/JP5132810B1/en ; https://doi.org/10.6028/NIST.SP.250-98 | 설계 계산/특허/질량수지에서 도출, 통합 독립 검증 필요 |
| R5 | 폐쇄 지연과 배액을 별도 실험으로 식별 | https://www.researchgate.net/publication/353443510_Normally-closed_dispensing_valve_and_in-line_pressure_and_flow_sensor_fabricated_in_low-cost_polymer_technology ; https://journals.sagepub.com/doi/10.1016/S1535-5535-04-00099-1 ; https://patents.google.com/patent/JP5132810B1/en | 동특성 실험 및 개념, 독립 배액 범위 not found |
| R6 | M2에 유량-개도-압력 관계, 동적 상태 적용 | https://webstore.iec.ch/en/publication/2461 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.Valves.ValveIncompressible.html ; https://freidok.uni-freiburg.de/data/219318 | 표준 범위/공식 구현/학위논문, 축약 형태 자체는 제안 |
| R7 | 장비별 계수만 사용, 미분주 및 짧은 펄스는 별도 처리 | https://doi.org/10.3390/mi4010009 ; https://webstore.iec.ch/en/publication/2461 | 실험과 표준 한계 |
| R8 | 저울 표시와 실제 질량을 분리 | https://doi.org/10.3390/electronics9060995 ; https://doi.org/10.6028/NIST.SP.250-98 | 산업 실험/계량 |
| R9 | 소량 충전은 GRM 및 증발 보정 검토 | https://doi.org/10.1088/0957-0233/24/2/025301 ; https://standards.iteh.ai/catalog/standards/iso/f79dd62c-9363-4813-87c0-5a4d4864a81d/iso-23783-2-2022 | 계측 방법 실험/표준 공개 미리보기 |
| R10 | 공개 다중 설정점 그림을 집계 벤치마크로 등록 | https://freidok.uni-freiburg.de/data/219318 ; https://www.mdpi.com/2072-666x/4/1/9ag ; https://doi.org/10.1177/2211068211433398 | 집계 결과, 개별 원시 동기화 데이터 not found |
| R11 | 산업 규모 500 g 결과를 보조 자료로 제한 | https://doi.org/10.3390/app9122491 | 단일 목표/표 불일치 및 불확도 미확인 |
| R12 | 보류 실험 반복수·독립 저울·판정 한계를 사전 확정 | https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; https://www.bipm.org/en/committees/jc/jcgm/publications | 표준과 불확도 원칙, 제품별 수치는 자체 계약 |
| R13 | 물리 틱과 공장 이벤트 분리, 잔류질량 상태 저장 | https://doi.org/10.6028/NIST.SP.250-98 ; https://freidok.uni-freiburg.de/data/219318 | 적분 유도 및 엔진 설계 제안 |
| R14 | 노즐별/충전별 변동을 분리하고 공분산 전파 | https://doi.org/10.3390/mi4010009 ; https://doi.org/10.59161/JCGM100-2008E | 반복 실험 및 불확도 전파 원칙 |
