---
id: M108-webgpt-practice
question_id: M108
domain: manufacturing-processes
source: webgpt-practice
title: 전극 코팅의 건조 부하와 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ELECTRODE_COATING 행의 공정 모델·실측 연결 한계
---
# M108 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M108 현장 실무 보고서 — 전극 웹 1 m당 용매 제거량: 설비 사양, 계측, 건조능력 및 인수시험

- 조사일: 2026-11-29.
- 조사 범위: 배터리 슬러리 습식 코팅의 1차 연속 건조. 특히 열풍 다구역 건조기, 수계 graphite 음극과 NMP/PVDF 양극. 후속 진공건조, 건식코팅, 전극 압연, 복수 용매의 선택적 제거는 별도 모델이다.
- 기존 일반 조사: GitHub master의 원문을 읽었으며, 이미 포함된 Kumberg, Bryntesen, von Horstig 등의 건조곡선·계수 표와 Agilent 분석법을 재작성하지 않는다. 필요한 연결 식만 독립적으로 제시한다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M108/webgpt.md
- 이번 추가 근거: VDMA/PEM 2026 및 2023 산업 지침, HIRANO TECSEED·Dürr·Coatema·MeSys·Honeywell·Thermo Fisher·Metrohm 등의 제품/특허/응용 자료, ISO/IEC/ASTM 및 인수시험 지침, Fraunhofer의 개발 현황과 실제 파일럿 인라인 계측 결과.
- 증거 표기: **확립** = 명시된 조건에서 보존식·측정 정의 또는 직접 확인된 시험 결과; **통상 실무** = 산업 지침·장비 사양·운영 방법(모든 공장의 관행이라는 뜻은 아님); **조건부** = 개별 벤더 주장·특허 설계·레시피별 추정; **제안** = 우리 시뮬레이터를 위한 설계와 계산, 검증 결과가 아님; **not found** = 이번 조사에서 확인하지 못한 공개 근거. 표준의 유료 본문 전체를 읽었다고 주장하지 않는다. 확인한 공개 범위/목차에 한해 사용한다.
- 접근 한계: VDMA, Coatema, MeSys PDF 페이지 이미지 요청은 캐시 오류로 실패하여 공개 추출 텍스트로 확인했다. Metrohm pp.9–10, Thermo Fisher p.4, Nikolaychik pp.503–504는 페이지 이미지도 확인했다. 최신 Lindenblatt 논문의 DOI 직접 열기는 실패했으나 검색에 노출된 본문 절·표·그림 설명과 기관 서지 레코드를 대조했다. 그림의 수치 디지털화, 생산라인 원시 로그 다운로드 및 독립 실험 실행은 하지 않았다.

## 0. 현장 관점의 결론

**제안: 기존 항률(CRP)–감률(FRP) 축약 모델을 유지하되, 현장에서는 건조기 구역별 증발능력 테이블, 소재 위치 기준 질량계측, 분석실 잔류량 계측 및 별도 배기/회수 장부를 모델에 의무적으로 붙인다.** 학술 모델의 계수가 문헌에서 잘 맞았다는 이유만으로 새로운 건조기와 조성의 출구 ppm을 보증하지 않는다. VDMA/PEM은 건조 품질을 잔류수분뿐 아니라 접착과 표면 결함으로 나누고, Honeywell의 공개 출원은 전후 면적질량과 구역별 용매 신호를 이용한 다단 제어 구조를 제안한다. 이 구조를 본 모델의 관측·검증 인터페이스로 활용한다.

근거:
https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf
https://patents.google.com/patent/US20250125378A1/en

| 구분 | 실무형 채택 판정 |
|---|---|
| 웹 1 m당 질량 변화, 용매 부하와 열량의 보존 | 구현 채택 |
| 건조기별 항률능력, 감률 시정수 | FAT/SAT·재료별 시험으로 계수 식별 후 제한적 채택 |
| 장비의 명목 온도·최대 속도·회수율 | 설비 용량/운전 제약 정보로 사용. 정확도 또는 제품 건조 완료의 근거로 사용 금지 |
| 인라인 습·건 중량차 | 벌크 제거량 계측 및 수지 검사에 사용 |
| 출구 미량 NMP/수분 | 별도의 성분 특이적 분석으로 판정 |
| 실제 이동 웹의 동일 축 위치별 성분 잔류량, 동시 입력 로그, 합성불확도 원시표 | **not found** |
| 독립 생산 배치의 동결된 예측 및 허용오차에 따른 검증 완료 | **not found** |

## 1. (a) 공정 경계 — 설비가 실제로 무엇을 측정하는가

### 1.1 산업 라인의 경계와 웹 조각

[통상 실무] Heiner Hans Heimes, Achim Kampker, Henrik Born, Paul Lingohr, Clemens Scherer, Sarah Michaelis, Benedikt Rothhagen (2026), PEM RWTH Aachen/VDMA, *Production Process of a Lithium-Ion Battery Cell*, 5판, February 2026, ISBN 978-3-947920-71-6, "Coating & Drying" 항목은 코팅·다구역 건조·냉각·권취를 구분한다. 단면, tandem 양면, 동시 양면, 연속 및 간헐 코팅을 별도 설비 형태로 표현한다. 따라서 웹 좌표에 실제 코팅 존재 여부를 저장하고, 두 면을 단순히 전체 폭의 두 배로 가정하지 않는 것이 타당하다.
https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf

Dürr, Wet Coating 제품 자료(연도 표기 not found)는 동시 양면의 비접촉 flotation dryer와 한 면씩 처리하는 tandem 방식을 구별한다. 두 라인은 기판 지지, 증발 면적, 열유속 및 중간 잔류량 상태가 다르므로 독립 레시피로 저장한다. 건조 전/후의 압연·2차 건조와 NMP 회수·정제를 분리한 공정도도 제공한다.
https://www.durr.com/en/products/electromobility-battery/electrode-manufacturing/electrode-coating/wet-coating
https://www.durr.com/en/industry-solutions/li-ion-battery-electrode-manufacturing

[제안] 우리 경계는 코터 직후 기준점 S1 → 각 건조 구역 → 마지막 1차 건조 출구 S2로 둔다. S0는 미도포 집전체의 측정점, S3는 냉각 후 또는 분석실 샘플 위치이다. S2와 S3 사이의 증발/재흡착이 있다면 시간·환경을 별도로 기록한다. 슬러리 고형분 불변, 정상적인 단일 주요 용매, 웹 폭 방향 대표값을 기본 가정으로 한다. 간헐 도포의 빈 구간에는 코팅 질량 0, 집전체 열용량은 남긴다. 양면 동시 건조 시 기판 열용량은 한 번만 계상한다. tandem에서는 첫 번째 면의 잔류량을 두 번째 건조기의 초기조건으로 전달한다. 위 공정도와 Honeywell 특허 Fig.1–4의 센서 구조를 참고한 설계이다.
https://patents.google.com/patent/US20250125378A1/en

### 1.2 질량 단위와 독립적인 관측식

[확립/정의] 모두 실제 코팅면 기준으로 다음을 사용한다. 아래 식은 질량 보존에서 유도한 것으로, Honeywell의 소재 중량 차감 방식과 단위 일관성을 맞춘다.

| 기호 | 단위 | 의미 |
|---|---|---|
| $b_i$ | m | i번째 면의 유효 코팅 폭(미도포 가장자리 제외) |
| $\ell$ | m | 추적하는 웹 조각 길이 |
| $g_0,g_1,g_2$ | kg/m² web | 미도포 기판, 습윤 코팅 포함 웹, 출구 웹의 총 면적질량 |
| $m_w$ | kg/m² coated face | 습윤 코팅만의 면적질량 |
| $d$ | kg/m² coated face | 비휘발성 고형분의 면적질량 |
| $s,s_0,s_e$ | kg solvent/m² coated face | 순간, 초기, 평형 잔류 용매 |
| $f$ | kg dry solids/kg wet slurry | 고형분 질량분율 |
| $J$ | kg/(m² s) | 코팅면 순증발 유속, 제거 양수 |
| $x,v$ | m, m/s | 구역 내 위치, 실제 웹 이동 속도 |
| $X,w$ | kg/kg dry solids, kg/kg wet coating | 건량/습량 기준 용매분율 |

단면, 동일 소재 점의 센서값이라면

$$
m_w=g_1-g_0,\quad d=f(g_1-g_0),\quad s_0=(1-f)(g_1-g_0).
$$

$$
s_{\rm exit}^{\rm mass}=g_2-g_0-d=g_2-fg_1-(1-f)g_0 .
$$

$$
\Delta s=g_1-g_2,\quad X=s/d,\quad w=s/(s+d).
$$

전체 웹 폭에 미도포 구간이 포함되어 평균 총 면적질량을 측정했다면 위의 단면 국소식과 구별하여 실제 면적/폭에 대한 적분으로 환산한다. $g_1-g_2$는 단일 용매가 유일한 질량손실 원인일 때만 해당 용매 제거량이다.

$$
r(x)=1000\sum_i b_i s_i(x)\quad [\mathrm{g/m\ web}],
\quad R=1000\sum_i b_i(s_{i,0}-s_{i,\rm exit})\quad [\mathrm{g/m\ web}].
$$

길이 $\ell$인 조각의 제거량은 $R\ell/1000$ [kg]. 정상 연속 생산 시 용매 발생량 $\dot M_{\rm evap}=vR/1000$ [kg/s]. 제거율 $\eta=(\sum b_i(s_{i,0}-s_{i,\rm exit}))/(\sum b_i s_{i,0})$, 초기 용매가 0이면 NA이다. 잔류 ppm을 출력할 때에는 건량 기준 $10^6s/d$, 습량 기준 $10^6s/(s+d)$, 기판 포함 기준을 서로 다른 필드로 보존한다.

출처: Michael Forbes, Michael Hughes (2025-04-17 공개), Honeywell International, US20250125378A1, *Flexible Dryer Control and Optimization for Battery Electrode Manufacturing*, 특히 Fig.1–4와 설명의 coat-weight/solids/solvent weight 식. 이 문서는 특허 출원이지 현장 성능 검증 논문이나 표준이 아니다.
https://patents.google.com/patent/US20250125378A1/en

[제안] 세 센서를 시간 순서만으로 차감하지 말고 동일 웹 소재 좌표 $\xi$와 폭 좌표 $y$에 매핑한다. 코터 펌프의 질량유량 $\dot m_{\rm slurry}$ [kg/s]로부터, 정상상태 단면 전량 도포 가정 아래 $m_w=\dot m_{\rm slurry}/(bv)$를 별도 계산하여 센서와 대조한다. 유량계는 코터에 실제 도포된 양을 대표해야 하고, 재순환/퍼지/잔량 변동을 보정해야 한다. 특허의 Coriolis 유량·밀도 입력에 근거한 검사식이지 대체 정답이 아니다. 속도가 0이면 이 분수는 정의되지 않으므로 마지막 유효 도포량을 새 조각에 복제하지 않는다.
https://patents.google.com/patent/US20250125378A1/en

### 1.3 표준과 계측 채널 — 규격의 적용 범위를 구분

| 계측 | 표준·벤더 근거(발행기관, 연도, 범위) | 모델 입력/시험에서 할 일 |
|---|---|---|
| 습윤/건조 두께 | ISO 2808:2019, 도막 습·건 두께 방법. https://www.iso.org/standard/71583.html | wet thickness $H_w$ [m] 및 면적질량 $m_w$를 별도 기록. 밀도 $\rho_w$ [kg/m³]를 독립 측정할 때 $m_w=\rho_w H_w$. 휘발이 빠르거나 습윤막 접촉이 위험하면 채취/방법 적합성 확인. 두께만으로 용매량 식별 금지. |
| 밀도 | ISO 2811-1:2023, pycnometer, 공개 범위는 저·중점도. https://www.iso.org/standard/83323.html | 고점도·기포·침강성 전극 슬러리에서 별도 검증. 혼합물 밀도와 고형분 간 교정함수는 레시피별. |
| 비휘발분 | ISO 3251:2019, 가열 후 비휘발분 질량 시험. 공개 설명은 온도·시간에 의존하며 잔류용매·분해 등의 영향이 있음을 명시. https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/38/73848.html?browse=tc | $f=(M_{\rm after}-M_{\rm pan})/(M_{\rm before}-M_{\rm pan})$. 시험 온도, 시간, 용매/분해 보정, 반복을 기록. 이것만으로 잔류 NMP ppm 확정 금지. |
| 면적질량 | Thermo Fisher, lithium-ion battery web gauging 제품 자료(연도 not found). https://www.thermofisher.com/us/en/home/industrial/manufacturing-processing/online-non-contact-measurement-gauges/-web-thickness-basis-weight-measurement/web-gauging-thickness-basis-weight-measurement-applications/thickness-basis-weight-measurement-lithium-ion-battery.html?cid=fl-battery ; MeSys USMX https://www.mesys.de/en/weight-measurement/ | S0/S1/S2 비접촉 스캔과 쿠폰 중량 상호교정. 센서별 총량/코팅만, 조성, 범위, 폭방향 샘플 위치, 오프셋을 저장. |
| 웹 속도 | Honeywell 출원 2025, 유량·코팅폭·machine speed 및 스캐너 사용. https://patents.google.com/patent/US20250125378A1/en | 엔코더와 기준 거리 비교, 슬립·정지 이벤트 저장. 시간 적분 $x(t)=\int v(t)dt$. 롤 길이 기준으로 소재 추적. 센서 스캔의 왕복 궤적과 지연 보정. |
| 공급/배기 온도 | IEC 60584-1:2013, 열전대 EMF 기준 및 허용오차. https://webstore.iec.ch/en/publication/2521 | 구역별 setpoint와 actual 분리. 열전대 등급은 전체 채널 불확도가 아님. 필름 IR은 젖은/마른 시료와 방사율·관측창 조건별 비교 측정. |
| 풍량 | ISO 5801:2017+Amd1:2025 표준화 시험 덕트; ISO 5802:2001 현장 팬 성능 측정; ISO/TR 16219:2024 설치 시스템 효과. https://www.iso.org/standard/56517.html ; https://www.iso.org/standard/88365.html ; https://www.iso.org/standard/34619.html ; https://www.iso.org/standard/87617.html | 팬 시험 성적서를 노즐 실제 풍속으로 간주하지 말 것. 실제 가동 필터·덕트·댐퍼 조건에서 공급/재순환/배기의 유량, 압력, 온도, 팬 RPM과 노즐 위치를 함께 계측. |
| 물의 기상 농도 | Vaisala, Antti Viitanen (2024-09-19), cathode drying 기술 자료. https://www.vaisala.com/en/blog/2024-09/why-accurate-dew-point-measurement-key-optimizing-cathode-drying-and-battery-cell-performance | 노점·온도·압력과 센서 응답시간, 용매 내성, 설치 위치를 기록. 물의 노점은 NMP의 분압과 다르다. |
| NMP 기상 농도 | Honeywell Fig.2 구역별 solvent transmitter 제안. https://patents.google.com/patent/US20250125378A1/en | 구역별 NMP에 교정된 농도계 또는 배기가스 분석, 수분 교차간섭·표준/실유량 조건 확인. 특정 상용 측정기 모델의 이 라인 내 검교정 성적서: **not found**. |
| 성분별 잔류량 | ASTM E1064-24, 유기 액체 중 물의 전량법 KF(0–2 mass %). https://store.astm.org/e1064-24.html ; Metrohm AB-434/1 e의 고체 전극 gas extraction법, https://www.metrohm.com/content/dam/metrohm/shared/documents/application-bulletins/AB-434_1.pdf ; Thermo Fisher AN000712 HS-GC-FID, https://documents.thermofisher.com/TFS-Assets/CMD/Application-Notes/an-000712-gc-trace-1600-series-li-battery-an000712-na-en.pdf | 고체 전극에는 추출 방법, blank, recovery, 분모와 채취-밀봉 지연을 명시. KF는 물, GC는 NMP. ASTM 액체 범위를 고체에 그대로 적용하지 않는다. |
| 시험 성적·합격 판정 | ISO/IEC 17025:2017, 실험실 역량; ILAC G8:09/2019, 적합성 결정 규칙. https://www.iso.org/standard/17025 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ | 검교정 성적, 반복성/재현성, 샘플링·회수 편향을 포함하여 불확도 및 사전 합의된 합격 규칙으로 관리. |

ISO/IEC/ASTM의 공개 설명을 검토했으나 배터리 전극 전용으로 항률·감률 계수를 규정하고 용매 g/m 예측을 검증하는 국제 표준, 모든 전극의 출구 NMP/수분 허용값을 단일 숫자로 지정하는 공통 SEMI/VDA/VDI/SAE 규격 번호: **not found**. 위 문서는 관련 계측·품질 또는 인수시험 범위에 한해 참조한다. 특정 규격에 대한 적합 인증을 선언하지 않는다.

## 2. (b) 현장형 지배식 — 빠른 계산과 실측으로 보정 가능한 구조

### 2.1 설계용 평균 제거능력과 용량 검산

[확립/제안] 일정 웹 속도, 길이 $L$ [m]의 유효 건조 구역에서는 체류시간 $\tau=L/v$ [s]. 목표 면적 제거량 $\Delta s$ [kg/m²]를 달성하기 위해 필요한 평균 유속은 $\bar J_{\rm req}=\Delta s/\tau=\Delta s\,v/L$. 반대로 주어진 평균 건조능력 $\bar J$를 전 구간에서 유지할 수 있다고 가정하는 1차 길이 산정은 $L_{\rm est}=v\Delta s/\bar J$. 이 평균식에는 초기 가열·감률·구역 전환의 영향이 이미 평균으로 포함되어야 한다. 항률 시험의 최대 유속을 넣으면 마지막 잔류를 과소평가할 수 있다.

[조건부 직접 벤더 사례] Coatema Coating Machinery GmbH, *Coating solutions for batteries*, 2020-08-14, slides 77–83, 특히 slide 81. Xylene 일반 코팅(배터리 전극 아님)의 길이 산정에서 습윤막 900 µm, 용매 면적질량 514.8 g/m², 웹 0.13 m/min, 120°C, 벤더 계산 증발능력 1.64 g/(m² s)를 사용한다. 벤더는 0.68 m 결과를 시험으로 확인했다고 기재했으나 시험 데이터·편차는 공개하지 않았다. 본 보고서 계산: $(0.13/60)\times514.8/1.64=0.680$ m. 해당 수치는 산업에서 사용하는 길이 역산 구조의 사례로만 등록하고 NMP나 수계 전극 계수로 이식하지 않는다.
https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf

### 2.2 항률과 내부 확산저항: 어떤 모델을 현장에서 교정할 것인가

Leonid V. Nikolaychik (1997), TNN Technology Inc., *Modeling the Drying Process of Thin Coatings*, IS&T 50th Annual Conference, pp.502–506 부근, pp.503–504의 열·물질전달 설명 및 Fig.1은 일반 박막 건조기의 설계에서 가열 과도, 항률, 감률을 구분한다. 얇은 막 및 1차원 확산 가정이며 강한 건조에서는 구간 분리가 어려워질 수 있다. 농도 의존 확산과 실험을 이용한 유효계수 추정을 설명한다. 배터리 전용 검증은 아니다.
https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/136.pdf

[확립된 수지 + 제안하는 축약식] 고형분 변화가 없으면 $ds/dt=-J$, 정상 웹에서는 $ds/dx=-J/v$. 구역 $j$의 외부 전달능력을 다음 중 하나로 식별한다.

$$
J_{{\rm ext},j}=k_{g,j}(C^*_s-C_{g,j}),\qquad
C^*_s \simeq M_s a_s p_{\rm sat}(T_f)/(RT_f).
$$

$k_g$ [m/s], $C^*_s,C_g$ [kg/m³ gas], $M_s$ [kg/mol], $a_s$ 무차원 활동도, $p_{\rm sat}$ [Pa], $R$ [J/(mol K)], $T_f$ [K]. 희석 증기, 국소평형 및 증발 양의 영역에서 사용한다. 실제 현장에서는 젖은 시험체의 초기 중량 감소로 식별한 $J_{\rm ext}(T_a,u_a,C_g,\mathrm{nozzle},\mathrm{recipe})$ 테이블 [kg/(m² s)]로 대체 가능하다. 동일 효과를 중복 계상하지 않도록 상관식/테이블 중 하나를 사용한다. 실제 응축 가능 조건은 역방향 모델 또는 적용 불가로 별도 처리.

감률에서는 다음의 재료 유효계수 $k_{\rm int}$ [1/s]를 사용한다.

$$
J=\min\{J_{\rm ext},\,k_{\rm int}(s-s_e)\},\qquad s\ge s_e,\quad J_{\rm ext}\ge0.
$$

전환점 $s_c=s_e+J_{\rm ext}/k_{\rm int}$ [kg/m²]은 이 근사의 결과이다. $s_c$가 초기 부하보다 크면 식의 해당 구간에서 별도 항률이 없다. 실측 CRP/FRP 교차점으로부터 $k_{\rm int}=J_{\rm ext}/(s_c-s_e)$를 정하는 연속 선형 방식도 가능하나, 해당 구역·재료의 경험적 식별값이라는 태그를 붙인다. 온도·습도가 변하면 $J_{\rm ext}$ 및 $s_e$도 변할 수 있으므로 동일한 $s_c$를 모든 구역에 강제하지 않는다. 반대로 건조전선/공극 형성이 불가역적이면 상태를 추가해 잘못된 재습윤·항률 복귀를 방지한다.

내부 전달의 이론적 비교용으로, 고정 두께 $H$ [m]의 균질 평판, 집전체측 무유속, 외측 고정 평형농도, 일정 $D_{\rm eff}$ [m²/s]에서는 Fick 식

$$
\partial_t c = D_{\rm eff}\partial_z^2 c
$$

의 장시간 첫 모드가 $(s-s_e)\propto\exp[-\pi^2D_{\rm eff}t/(4H^2)]$이다. $z$는 막 두께 좌표 [m], $c$는 국소 용매 농도 [kg/m³ coating]. 따라서 $k_{\rm int}\simeq\pi^2D_{\rm eff}/(4H^2)$라는 근사 관계를 얻는다. 이는 한 면의 무유속/고정농도 조건의 직접 수학 유도이며 건조 초반이나 농도 의존 확산, 수축·공극·표면 skin을 겪는 전극에 상수 $D_{\rm eff}$를 보장하지 않는다. 내부 저항이 중요한 두꺼운 전극은 기존 원문의 MDF로 승격한다.

근거: Nikolaychik (1997), pp.503–505의 단계·확산 모델; Coatema (2020) slide 82의 확산/skin 고려. 배터리 전극에 직접 적용한 계수는 기존 M108 일반 보고서의 Kumberg 원문 참조.
https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/136.pdf
https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf
https://doi.org/10.1002/ente.202100013

### 2.3 구역 경계·열 및 유틸리티를 연결하는 최소식

[제안] 열풍 공급, 복사 또는 하부 열원, 필름 잠열을 따로 계상한다.

$$
C_A\dot T_f=h_t(T_a-T_f)+h_b(T_b-T_f)+q''_{\rm aux}-J\Delta h_v.
$$

$C_A$ [J/(m² K)]는 기판·고형분·잔류용매의 합성 면적열용량, $h_t,h_b$ [W/(m² K)], $T_a,T_b,T_f$ [K], $q''_{\rm aux}$ [W/m²], $\Delta h_v$ [J/kg]. 건조능력 테이블이 이미 실측 film temperature/공급열을 반영한다면 동일 열 입력을 추가해 유속을 다시 증폭하지 않는다. 실측 온도 사용 모드와 열수지 예측 모드를 명시. 필름을 일정 온도로 고정하는 근사에서는 가용열 $q''_{\rm avail}$의 잠열 환산 상한을 확인한다. 동적 열수지에서는 저장열을 중복 제한하지 않는다.
https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/136.pdf
https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/drying-process.html

[확립/제안] 덕트에서 $Q=\int_A u_n\,dA$ [m³/s actual], $u_n$ [m/s], $A$ [m²]. 건조기 구역 경계의 용매 기상 수지는

$$
\frac{dM_{g,j}}{dt}=\sum_i A_{i,j}J_{i,j}+
\sum_{\rm inlet}\dot m_{\rm da}Y_{\rm in}
-\sum_{\rm outlet}\dot m_{\rm da}Y_{\rm out}
-\dot M_{\rm cond,j}.
$$

$M_{g,j}$ [kg solvent], $A_{i,j}$ [m² coated face], $\dot m_{\rm da}$ [kg dry carrier/s], $Y$ [kg solvent/kg dry carrier], $\dot M_{\rm cond}$ [kg/s]. 내부 재순환은 전체 설비 경계에서는 상쇄된다. 실제 유량과 표준 유량 혼용 금지. 여러 성분이면 성분별 수지로 확장한다. 정상 구간에서 구역별 순배기량 및 유입 농도에서 증발량을 독립 추정할 수 있지만, 축적·응축·누출이 미지이면 역산을 검증 정답으로 사용할 수 없다. 이 식은 Honeywell 구역별 센서 및 Dürr 회수 설비 경계를 참고한 보존식이다.
https://patents.google.com/patent/US20250125378A1/en
https://www.durr.com/en/industry-solutions/li-ion-battery-electrode-manufacturing

전력/에너지 측정은 ISO 50006:2023(EnPI·에너지 기준선 지침)의 경계/성과지표 개념을 참조한다. 제안 지표는 $E_{\rm met}=\int(P_{\rm heater}+P_{\rm fan}+P_{\rm auxiliary})dt$ [J], $e_m=E_{\rm met}/L_{\rm good}$ [J/m good web], $e_s=E_{\rm met}/M_{\rm evap}$ [J/kg evaporated]. $P$ [W], $L_{\rm good}$ [m], $M_{\rm evap}$ [kg]. 연료·전력·열회수의 경계와 정지/불량 생산을 보고하고 회수 설비 에너지 포함 여부를 별도로 기록한다. $E_{\rm latent}=\int\sum A J\Delta h_v\,dt$는 제품 잠열이고 계량기 에너지와 다르다. 두 값을 더해서 비용을 중복 부과하지 않는다.
https://www.iso.org/standard/79367.html

Dürr는 자사 통합 시스템의 NMP 포집률 >99%를 홍보한다. 이는 배기 처리의 벤더 주장이지 제품의 99% 용매 제거율, 잔류 NMP 합격률 또는 전체 라인의 순 재사용 수율이 아니다. 제안하는 별도 지표 $\eta_{\rm capture}=M_{\rm captured}/M_{\rm NMP,in\,recovery}$와 $\eta_{\rm reuse}=M_{\rm qualified,reused}/M_{\rm NMP,in\,recovery}$를 구분한다. 실제 계약상의 시험 경계, 측정불확도 및 현장 결과는 **not found**.
https://www.durr.com/en/industry-solutions/li-ion-battery-electrode-manufacturing

### 2.4 이산시간 구현 계약

[제안] 구역별 계수 일정 구간에서는 $s_c=s_e+J_{\rm ext}/k_{\rm int}$, 항률 남은 시간 $t_c=\max(0,(s-s_c)/J_{\rm ext})$로 분할한다($J_{\rm ext}=0$ 또는 $k_{\rm int}=0$이면 별도 처리). 항률 동안 $s_{\rm new}=s-J_{\rm ext}\Delta t$. 감률에 도달한 뒤 $s_{\rm new}=s_e+(s-s_e)\exp(-k_{\rm int}\Delta t)$. 시간 스텝이 전환을 넘으면 항률과 감률에 각각 실제 잔여 시간을 배분한다. 이 닫힌 해는 해당 구간의 고정 계수 가정에서만 정확하다.

생산 틱 내에서 다음 구역 경계까지의 이동시간, 입력값 변동시각, 열·기상 상태 적분 스텝 중 최솟값으로 분할한다. 정지 시에는 위치만 고정하고 실제 열 및 용매 상태를 계속 적분한다. 시뮬레이터에 저장하는 값은 material_id, solvent_id, side, coated_width, dry_loading, remaining_solvent, film_temperature, material_coordinate, zone_id, process_recipe_version, coefficients_id, gas_solvent_mass, accumulated_evaporation, energy_meter, measurement_quality_flag이다. 중간 상태를 복원할 때 입력 이력 인덱스와 장부도 복원한다.

검산: $\ell\sum_i b_i(s_{i,\rm old}-s_{i,\rm new})$ [kg]가 구역 기상 소스에 정확히 한 번 추가되어야 한다. 단일 용매·양의 순증발 조건에서 음의 $s$나 초기 이상의 제거량을 허용하지 않는다. 감률에서 평형점 이탈, 다성분 또는 응축 가능 조건은 별도 경계 모델/OUT_OF_DOMAIN으로 처리한다. 이는 위의 보존식과 구역 제어 특허에 기반한 구현 제안이다.
https://patents.google.com/patent/US20250125378A1/en
https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/136.pdf

## 3. (c) 현장 숫자: 설계창과 검증된 계수창을 분리

### 3.1 장비/산업 지침의 공개 수치

| 출처 및 위치 | 공개 숫자 | 증거 종류와 올바른 해석 |
|---|---|---|
| VDMA/PEM (2026), 5판 "Coating & Drying", process parameters 표 | 폭 최대 1,500 mm, 웹 35–80 m/min, 길이 최대 100 m, 구역 온도 50–160°C | 산업 지침. 각 최대값을 동시에 보장하는 사양이나 온도별 유속계수가 아님. https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf |
| Sarah Michaelis, Jörg Schütrumpf 및 공동저자 (2023), VDMA Roadmap Battery Production Equipment 2030 update, p.69 | 에너지형 전극 wet thickness 200–250 µm, 코팅폭 최대 1400 mm, 대표 체류시간 약 40–60 s | 산업 설계 가이드, 조성과 습윤 두께에 의존. 실제 공장 분포·불확도는 제시되지 않음. https://vdma-industryguide.com/fileadmin/battprod/downloads/VDMA_Batterieproduktion_Roadmap_2023_EN__1_.pdf |
| HIRANO TECSEED, R-800DB test equipment (연도 not found) | 롤 800 mm, 기계 1–100 m/min, 온도 60–150°C, 3 m × 3 zone, X-ray형 두께계 | 테스트 장비 가능 설정값. 최고 속도에서 특정 전극 완전 건조가 보증된 것이 아님. https://www.hirano-tec.co.jp/en/testing/coater_02.html |
| HIRANO TECSEED, Battery Electrode Coating Line | 폭 최대 1400 mm, 최대 70 m/min, stripe/간헐/양면 | 제품 사양. 레시피별 건조능력과 잔류량 표 not found. https://www.hirano-tec.co.jp/en/products/line_05.html |
| Dürr X.Cellify SC/TC wet coating, Specifications | dry coat weight 70–300 g/m², coat weight precision <±1% | 벤더 도포량·정밀도 명목 사양. 잔류 ppm 검출능력 또는 고형분의 절대불확도가 아님. https://www.durr.com/en/products/electromobility-battery/electrode-manufacturing/electrode-coating/wet-coating |
| Coatema (2020), slide 85 실측 풍속 표 | SC12 상부 슬롯 4.7 m/s, 웹 표면 0.8 m/s; CC08 상·하 슬롯 4.6 m/s, 웹 표면 1.6 m/s; SM21 부상형 슬롯 25 m/s, 웹 표면 not found. 모두 100% 설정 | 서로 다른 건조기의 측정 위치별 비교. 전극 잔류량과 동시 측정된 데이터가 아님. https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf |

[직접 유도] R-800DB 9 m에서 100 m/min은 체류 5.4 s, 9 m/min은 60 s, 1 m/min은 540 s이다. 같은 설비의 속도 사양 범위라도 체류시간은 100배 변한다. VDMA 2023의 가이드 40–60 s와 2026의 35–80 m/min을 조합한 단순 설계 길이 산술은 약 23.3–80 m이다. 이는 서로 다른 문서의 범위를 조합한 계산이지 실제 상호 상관 또는 공장 장비 사례가 아니다.
https://www.hirano-tec.co.jp/en/testing/coater_02.html
https://vdma-industryguide.com/fileadmin/battprod/downloads/VDMA_Batterieproduktion_Roadmap_2023_EN__1_.pdf
https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf

[제안/산술 예시] 단면 폭 1.0 m, 습윤 200 g/m², 고형분 50%, 웹 40 m/min, 체류 60 s라면 용매 초기 100 g/m, 거의 전량 제거 시 평균 1.67 g/(m² s), 용매 발생 약 240 kg/h이다. 용매 회수기의 kg/h 용량 검산과 웹 잔류량 g/m 검산은 별도 수행한다. 이 수치는 가상 입력의 질량수지이지 공급사 성능 보증도 실측 증발계수도 아니다.

### 3.2 계수 범위와 측정 조건 — 공개 숫자가 없는 것의 명시

| 필요한 계수 | 이번 현장 시각에서 발견한 수치/조건 | 채택 여부 |
|---|---|---|
| $J_{\rm ext}$ 또는 설계 평균 $\bar J$ [g/(m² s)] | Coatema 2020 slide 81: xylene, 120°C, 900 µm wet, 0.13 m/min, 1.64. 벤더 계산, 길이 시험 확인 주장. https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf | 일반 웹 설계 사례. 전극 CRP의 직접 실측 범위는 아님. |
| 생산 장비별 실제 $k_g$ [m/s], $h$ [W/(m² K)] | Coatema는 slide 77에서 Re/Pr/Nu 기반 장비 상관식을 설명하며 slide 85의 실제 풍속을 제시. ISO/TR 16219는 설치조건 영향을 설명. 특정 배터리 생산 건조기별 계수표·불확도: **not found**. https://www.iso.org/standard/87617.html ; https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf | 설정 풍속 하나로 고정값을 만들지 않음. |
| $k_{\rm int}$ [1/s], $D_{\rm eff}$ [m²/s] | 공개 상용 배터리 건조 레시피의 독립적 농도/온도/두께별 범위: **not found**. 일반 웹의 실험적 유효 확산계수 접근은 Nikolaychik (1997). https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/136.pdf | 기존 일반 보고서의 조건부 학술 계수와 별도 레지스트리. |
| $s_c,s_e$ [kg/m²] 및 물/NMP별 평형·활동도 | 벤더 레시피별 실제 측정표 **not found**. Fraunhofer IPA는 재료·기판 조합에 대한 건조 조건 최적화와 파일럿 스케일업을 설명. https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/drying-process.html | 시험으로 식별; 잔류를 0으로 강제하지 않음. |
| 품질/공정 경계 임계값 | 실제 공장별 접착·잔류 NMP·균열 합격을 동시에 충족하는 공개 보편적 온도/속도/풍속 컷오프 **not found**. VDMA/PEM 2026 품질 항목 참조. https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf | 장비 허용 범위, 제품 품질 범위, 모델 검증 범위 별개. |

실제 전극 CRP/FRP의 학술 실측 계수 범위는 이미 일반 조사에 존재하므로 그 표를 참고하되 벤더 수치로 바꾸어 주장하지 않는다.
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M108/webgpt.md

### 3.3 계수 식별을 위한 현장 시험 절차 (제안)

1. 무도포 기판 및 표준 쿠폰에서 S0/S1/S2의 영점·교정·폭방향 위치 정합을 시험한다. 가동 온도, 압력, 웹 속도, 진동 조건에서 반복한다.
2. 건조기별 팬 속도–유량–압력 및 노즐 풍속을 실제 덕트 설치상태에서 계측한다. 필터/댐퍼 상태별 곡선과 증기 농도 구간을 별도 저장한다. 팬 시험과 설치 효과의 근거는 ISO 5801/5802 및 ISO/TR 16219.
3. 알려진 열용량을 가진 건조 dummy의 열유속/온도 응답으로 $h$를 독립 식별한다. 젖은 시험체에서는 $J_{\rm ext}$를 초기 질량변화로 추정한다. 예: 일정 경계의 초기 구간에서 $J=-\Delta s/\Delta t$, 또는 $k_g=J/(C_s^*-C_g)$; 작은 농도차에서는 계수 계산 불확도가 커지므로 해당 시험을 기각하거나 별도 보고한다.
4. 대표 실제 레시피를 적어도 두 가지 부하와 여러 공급 조건에서 건조하고, 구간 쿠폰 중량 및 성분 정량으로 $s_c,k_{\rm int},s_e$를 분리 추정한다. 감률에서 $k_{\rm int}=-\log[(s_2-s_e)/(s_1-s_e)]/(t_2-t_1)$, $s_1,s_2>s_e$ 조건. 시험에서 $s_e$를 관찰할 수 없다면 별도 평형시험 없이 동시에 피팅된 값의 강한 상관을 보고한다.
5. 각 계수에 재료/용매/고형분/두께/온도/유속/농도/노즐/열원/측정 위치/버전·범위·불확도·근거 URL을 붙인다. 다른 장비로의 이전은 홀드아웃을 통과한 경우에만 허용한다.

근거: 현장 팬 시험 표준 https://www.iso.org/standard/34619.html ; 설치 영향 https://www.iso.org/standard/87617.html ; Fraunhofer IPA 파일럿 건조 최적화 https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/drying-process.html ; 일반 박막의 실험적 확산 계수 https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/136.pdf

### 3.4 적용 중지 조건 및 실무-학술 간극

| 상황 | 판정 |
|---|---|
| 노즐 출구 풍속을 웹 표면 풍속으로 간주 | Coatema 표의 측정 위치 차이가 반례. 장비별 전달계수 또는 실측 경계로 바꾼다. https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf |
| 급속건조, skin, 두꺼운 코팅, 수축 | 내부 확산저항의 지배가 달라질 수 있다. 균질막 상수 확산 근사로 잔류를 보증하지 않는다. skin이 전체 시간을 늘릴 수 있다는 벤더의 설명은 일반 가능성이지 모든 전극 실증은 아님. https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf ; https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/136.pdf |
| 코팅 품질이 나빠지는데 건조만 빨라짐 | 잔류, 접착, 표면결함의 제약을 따로 판정. VDMA 2023의 품질-처리량 상충 논의. https://vdma-industryguide.com/fileadmin/battprod/downloads/VDMA_Batterieproduktion_Roadmap_2023_EN__1_.pdf |
| IR·유도·접촉/저항가열로 열원 변경 | 같은 온도 설정이라도 전달경계 모델·계수 재식별. Fraunhofer IPA의 열풍/IR 조합 및 재료별 설정 설명. https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/drying-process.html |
| 건조기 출구 이후의 수분 흡탈착 | S2–샘플링 구간을 별도 모델/측정으로 분리. Lindenblatt 등 2026의 보관시간·광학 상태 변동 관측. https://doi.org/10.1002/ente.70707 |
| 실제 운전 범위 밖, 미지원 다성분, 응축, 누출, 고형분 손실 | 모델 적용 불가/미검증으로 분류. 질량차로 용매 종류를 단정하지 않는다. Honeywell의 단일 slurry composition 기반 계산이 성립하는 범위에서 벗어남. https://patents.google.com/patent/US20250125378A1/en |
| 설비 안전 및 환기/배기 제약 | 독립적인 공정 안전 승인 사항으로 처리. NFPA 86의 공개 범위는 산업 오븐·로의 화재·폭발 위험 저감이며 건조 품질 모델이 아니다. 해당 국가/공장 적용판·허용조건은 안전 담당자 확인, 범용 수치 not found. https://www.nfpa.org/codes-and-standards/nfpa-86-standard-development/86 |

## 4. (d) 공개 실측 자료: 무엇을 검증할 수 있고, 무엇을 검증할 수 없는가

### 4.1 산업 장비 및 실제 파일럿의 새로운 근거

**중요: 웹 진행방향의 완제품 롤 좌표에 따른 출구 잔류량 변동, 건조기 내부의 축방향 위치에 따른 같은 소재 조각의 잔류량 감소, 서로 다른 설정의 출구값은 세 가지 다른 관측량이다.** 시험에서 이 구분을 명시해야 한다.

| 자료(저자·연도·장소/발행처) | 원문 표/그림 위치와 실측량 | 한계 및 원시 데이터 |
|---|---|---|
| Johannes Lindenblatt, Philipp Senft, Andreas Mayr, S. Grabmann, Rüdiger Daub (2026), *Energy Technology* 14(11), e70707, 2026-11-18 온라인. https://doi.org/10.1002/ente.70707 ; 기관 서지 https://portal.fis.tum.de/en/publications/inline-quality-assessment-in-electrode-production-of-lithium-ion-/ | §3.1–3.4, Fig.1–2 Coatema BC50 계측 구조, Table 2 조건, Table 3 계측 데이터 수, Fig.4 주위 대기 건조 사례, Fig.5 IR 건조 출구 수분–밝기 회귀. 전후 USMX200과 KF 비교. | 실제 파일럿의 벌크 잔류량 추정/일부 KF 비교. 동일 이동 웹의 건조기 내부 각 위치 직접 정량이 아님. 원시 데이터 173,058 행의 공개 다운로드 및 센서별 합성불확도 표: **not found**. |
| Fraunhofer ZESS/IKTS, Eddy current methods(웹 페이지 연도 not found). https://www.zess.fraunhofer.de/en/competencies/zess-testing-technology/eddy-current-methods.html | 본문 중 percolation 및 복소 임피던스 그림. 건조 터널 여러 위치의 EddyCus Pro-II 센서로 초기 상관 관측. | 실제 다점 배치가 중요한 사례. 성분별 잔류량을 위한 NIR 추가 개발을 설명하는 단계. g/m 잔류 원시표, 완전한 교정 불확도 **not found**. |
| Forbes & Hughes (2025), Honeywell US20250125378A1. https://patents.google.com/patent/US20250125378A1/en | Fig.2 다구역 solvent transmitter, Fig.1 전후 면적질량 추정, Fig.3–4 양면 설계. | 설계 공개. 특정 공장의 실제 위치별 잔류량 곡선 및 오차표 **not found**. 가스 농도와 전극 잔류량은 다름. |
| Coatema (2020), slide 81, 85. https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf | 일반 코팅 길이 계산 사례와 노즐/웹 표면 풍속 표. | 장비 실측 조건의 차이 검증 가능. 배터리 전극의 잔류용매 프로파일과 불확도 **not found**. |
| Che, Bu, Riccardino, Cavagnino (2022), Thermo Fisher AN000712. https://documents.thermofisher.com/TFS-Assets/CMD/Application-Notes/an-000712-gc-trace-1600-series-li-battery-an000712-na-en.pdf | Table 1 분석 설정, Table 3 6개 spike 회수율, Fig.3 선형성, Fig.5 반복성. | 성분 분석법 검증 사례이지 건조기 내 프로파일이 아니다. 위치와 제조 입력에 대응하는 실제 잔류 표 **not found**. |
| Metrohm Application Bulletin 434/1 e, 문서 발행일 not found. https://www.metrohm.com/content/dam/metrohm/shared/documents/application-bulletins/AB-434_1.pdf | pp.9–10 고체 코팅 전극 KF 오븐법, Fig.4는 분리막 180°C 분석 중의 적정 시간곡선. | 분석기 내부의 탈착 시간곡선을 공장 건조기 모델의 정답으로 쓰면 안 된다. 전극 건조라인 축방향 데이터 **not found**. |

일반 조사의 Mohacsi Fig.6(설정별 출구 준프로파일), Román-Ramírez 실제 파일럿의 입·출구 및 생산 데이터, von Horstig의 위치별 온도와 추정 잔류량은 그 보고서에서 이미 다루었다. 새 근거가 아니며 직접 성분별 다점 프로파일이 아니다. 원문 링크:
https://doi.org/10.1140/epjs/s11734-025-01649-1
https://doi.org/10.1016/j.dib.2021.107720
https://doi.org/10.1002/batt.202500845

### 4.2 실제 파일럿 광학 계측이 주는 중요한 운영창 (2026)

Lindenblatt 등 (2026), Energy Technology 14(11), e70707의 Table 2: 수계 graphite 음극 면적질량 9.6/11.3/13.5 mg/cm², IR 설정 30/40/50°C; NMC622 양극 11.6/14.4/17.3 mg/cm², 80/100/120°C. 각각 3개 1 m IR 구역, 코팅폭 110 mm. Table 3에 공정 데이터로 추정한 잔류수분 173,058점, KF 검증 18개 시료를 제시한다. §4.1 Fig.5의 음극 brightness 회귀는 $w_R[\%]=110.74-3.05L^*$로 보고한다. $L^*$는 무차원 광학 밝기 척도, $w_R$는 연구의 잔류수분 비율(초기 52% 고형분에 대응하는 약 48% 수분에서 시작하는 습량 해석). 원문은 상관계수와 결정계수 표기가 일관되지 않은 부분이 있으므로 본 보고서는 보편적 $R^2$ 수치를 채택하지 않는다. 양극은 동일 광학 접근의 명확한 상관 및 별도 성분 참조 검증이 없었다. 저자는 독립 배치 검증 필요성을 명시한다.
https://doi.org/10.1002/ente.70707
https://portal.fis.tum.de/en/publications/inline-quality-assessment-in-electrode-production-of-lithium-ion-/

이 사례로부터 **관측 모델과 물리 모델을 분리**한다. 밝기/임피던스/NIR 출력은 레시피별 관측함수 $y_{\rm sensor}=H(s,T,\mathrm{porosity},\mathrm{recipe})+\epsilon$이다. $y_{\rm sensor}$ 단위는 각 센서의 고유 척도, $\epsilon$는 측정 오차. 해당 함수는 실제 용매 제거 방정식이 아니다. 동일 실험의 관측 자료로 물리계수와 관측함수를 동시에 맞추고 다시 같은 데이터로 검증하면 독립 검증이 아니다. 이 논문에서 직접 열전달·풍량 이력, 건조기 축방향 용매량 원시표, 제품별 실제 expanded uncertainty는 **not found**.

추가 실무 기술의 독립성 문제: Lindenblatt, Mei, Senft, Schachtl, Wach, Daub, *Non-destructive residual moisture measurement of lithium-ion battery electrodes using near-infrared spectroscopy*, Journal of Power Sources 698, 241736, 권호 날짜 2027-01-15(2026 DOI 및 2026-07-24 SSRN 공개 초고; 조사일 현재 미래의 권호를 이미 발행 완료했다고 주장하지 않음). 공개 출판 페이지의 초록에서 scan 단위 분할 $R^2=0.66$이 시료 단위 홀드아웃에서 0.39로 감소했다고 보고하며 원시 데이터는 요청 시 제공이라고 명시한다. 이는 건조기 축방향 데이터가 아닌 조립 단계용 수분 센서 연구이지만 인라인 계측 모델의 FAT/SAT 분리를 뒷받침한다.
https://www.sciencedirect.com/science/article/pii/S0378775326024869
https://ssrn.com/abstract=7170728

### 4.3 중량계로 검증할 수 있는 제거량의 크기와 한계

MeSys GmbH 2023 제품 브로셔 "Our sensors"의 USMX200 표기 범위 0–1200 gsm, USMX500 0–4000 gsm, statistical sample accuracy <±0.5%. 공개 자료에 통계 정의·신뢰수준·기판과 코팅 차감 후 오차의 상세 범위가 없다. 이를 표준불확도로 단정하지 않는다.
https://www.mesys.de/wp-content/uploads/MeSys-GmbH_Products_EN_2023_6singlepages_1.2_c.pdf

[확립된 오차전파의 직접 유도] $s=g_2-fg_1-(1-f)g_0$의 입력 표준불확도가 독립이라고 가정할 경우

$$
u_s^2=u_{g_2}^2+f^2u_{g_1}^2+(1-f)^2u_{g_0}^2+
(g_1-g_0)^2u_f^2 .
$$

$u_g,u_s$ [kg/m²], $u_f$ 무차원. 실제로 기판·스캐너 교정의 상관성이 있으면 $u_s^2=\nabla s^T\Sigma\nabla s$로 공분산까지 포함한다. 단면 $r=1000bs$의 독립 가정 표준불확도 $u_r=1000\sqrt{b^2u_s^2+s^2u_b^2}$ [g/m]. 수치 변환의 불확도 원칙은 JCGM 100:2008 및 ISO/IEC 17025를 참조한다.
https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
https://www.iso.org/standard/17025

[예시 가정, 실제 스캐너 검증값 아님] 기판 30 g/m², 습윤 코팅 200 g/m², 고형분 0.5, 출구 기판+코팅 130 g/m² 부근. 가정한 독립 표준불확도 각 총 중량의 0.5% 및 $u_f=0.005$이면

$$
u_s\approx \sqrt{0.65^2+(0.5\times1.15)^2+(0.5\times0.15)^2+(200\times0.005)^2}
=1.33\ {\rm g/m^2}.
$$

건량 100 g/m²의 10 µg/g 잔류는 0.001 g/m²에 불과하다. 가상 예에서는 벌크 중량 오차 규모가 그보다 약 1,330배 크다. 제조사 ±0.5%를 1σ로 해석한 것이 아니라 수치 비교를 위해 별도로 가정했다. 실제 오차는 동기화, 공분산, 환경 및 고형분 시험 결과에 따라 달라진다. 따라서 bulk mass closure와 최종 trace solvent 분석은 반드시 별도 계약으로 취급한다. 음의 $s^{mass}$ 추정값도 raw 관측에는 그대로 보존하고 원인/불확도를 조사한다.

### 4.4 성분 분석기 사례 — 수치 근거는 있으나 라인 불확도가 아님

Che, Jinshui; Bu, Feng; Riccardino, Giulia; Cavagnino, Daniela (2022), Thermo Fisher Scientific, Application Note 000712, *Rapid determination of residual N-methyl-2-pyrrolidone (NMP) in lithium battery electrodes by headspace gas chromatography*, pp.2–5. 구체적으로 표 1, 3, Fig.3, 5에 다음 결과가 있다. 소량의 전극 조각 약 0.5 g을 대상으로 matrix-matched calibration을 사용했다. 헤드스페이스 incubation 조건은 180°C/20 min이고 공장 건조 온도/시간이 아니다.

| 지표 | 벤더 시험 결과 | 적용 판단 |
|---|---|---|
| 교정 범위 | 1–100 µg/g sample (6 level) | 실제 고농도 시료는 별도 희석/방법 검증 필요 |
| 선형성 | $R^2=0.9996$ (Fig.3) | 교정선 적합도이지 생산 시료 정확도 아님 |
| 검출한계 추정 | S/N=3에서 0.05 µg/g 외삽 | 실측 LOQ 또는 매트릭스별 정량능력 보증이 아님. LOQ: not found |
| 회수율 | spike 1,10,100 µg/g 각 2개: 98–115% (Table 3) | 회수편향 존재 가능. 원래 막 내부에 잔류한 NMP의 회수와 spike 회수가 동일하다는 보장 없음 |
| 반복성 | 10 µg/g, n=6, peak-area RSD 1.02% (Fig.5) | 기기 반복성. 총 공정 측정불확도 아님 |

https://documents.thermofisher.com/TFS-Assets/CMD/Application-Notes/an-000712-gc-trace-1600-series-li-battery-an000712-na-en.pdf
https://appslab.thermofisher.com/App/4650/rapid-determination-residual-nmethyl2pyrrolidone-nmp-lithium-battery-electrodes-by-headspace-gas-chromatography

[제안] NMP 회수율 = $100(c_{\rm spike,meas}-c_{\rm blank})/c_{\rm added}$ [%], 농도는 동일 분모 µg/g. 분석법의 RSD는 $100\,SD/\bar y$ [%], 여기서 $y$는 peak area 또는 정량농도 중 하나를 명시한다. LOQ 및 잔류량의 확장불확도는 자체 분석 매트릭스에서 별도 결정한다. 위 분석 문서의 sample denominator는 전극 sheet 질량이므로 집전체 포함 여부를 확정하지 못하면 건량 ppm으로 직접 매핑하지 않는다. 샘플이 전체 전극 조각이고 해당 총 면적질량 $g_2$를 알고 있으면 $s=g_2c_{\rm sample}10^{-6}$ [kg/m²]로 환산할 수 있다. 분석을 위해 추가한 물/용매는 해당 분석 농도 계산에서 별도 처리한다.

Metrohm AB-434/1 e pp.9–10의 코팅 전극 오븐-KF 예: 약 3 cm 조각을 채취해 0.1 mg 단위로 계량, 질소 운반 100 mL/min, 음극/양극 foil 최소 오븐 온도 120°C, 최소 추출 600 s, empty vial blank 3개 평균을 사용한다. 제안한 시험식

$$
c_{\rm water}=(m_{\rm endpoint}-m_{\rm blank})/m_{\rm sample}
$$

에서 분자는 µg water, 분모는 g sample, 결과 µg/g. 잔류수를 추출하지 못하거나 가열 분해에서 물을 생성하는 조건, 누설 및 드리프트는 독립 확인 대상이다. 벤더 문서에는 분석 오븐 온도를 미지 시료에서 검토하라는 설명이 있다. 이것은 라인 건조 setpoint의 권고가 아니다. 전극별 실제 합성불확도/원시 반복 수분값은 **not found**.
https://www.metrohm.com/content/dam/metrohm/shared/documents/application-bulletins/AB-434_1.pdf

**(d)의 최종 판정:** 실제 웹 내부의 동일 코팅 조각을 따라 위치별로 직접 정량한 잔류 NMP/물과 실제 입력 이력 및 전체 불확도를 모두 제공하는 공개 산업 데이터셋은 **not found**. 대체 증거(가스 분석, 웹 온도, 중량차, 광학 회귀, 적정 시간곡선)를 직접 성분 프로파일로 표기하지 않는다.

## 5. (e) 홀드아웃: 생산 인수시험(FAT/SAT) 방식으로 설계

### 5.1 현장 계약의 틀

IEC 62381:2024, *Automation systems in the process industry — Factory acceptance test (FAT), site acceptance test (SAT), and site integration test (SIT)*, 3판은 FAT/FIT/SAT/SIT의 활동과 당사자 책임을 합의하는 틀이다. 물리 모델의 검증 정확도나 전극 ppm을 정하는 규격은 아니며, 그 인수시험 구조를 본 모델에 전용하는 제안이다.
https://webstore.iec.ch/en/publication/67572

| 단계 | 우리 모델에서 무엇을 사전 합의하는가 |
|---|---|
| FAT, 공급사/개발자 | 단위, CRP/FRP analytic solution, 수지, 틱 경계, 구역 전환, 정지, 상태복원, 계수 및 입력 로그 스키마. 합성 케이스로만 시험. |
| FIT/SIT, 제어/계측 통합 | PLC/Historian의 실제 태그·시간 기준, 엔코더 좌표, 풍량/농도/온도 단위, 스캐너 지연/배기 장부, 결측 처리. |
| SAT, 공장/품질팀 | 승인된 실제 레시피 및 신규 생산일의 구역 이력과 성분별 잔류량을 비교. 계측시스템 분석 및 보정은 검증 전에 완료. |
| 변경 인수 | 조성, 코터, 건조기, 팬/노즐, 재순환, 센서, 분석 SOP 변경 시 영향을 받는 적용범위를 재검증. |

### 5.2 독립 holdout M108-P-SAT-01 (실험 미실행, 신규 제안)

기존 일반 조사의 Mathis 기반 H1과 중복을 피하기 위해 다른 실제 장비 규격 R-800DB의 구성을 예시로 사용한다. 아래 수치는 실험 설계의 목표로서 벤더가 보증하는 레시피가 아니다. 시험 전 현장 책임자가 설비/품질/안전 허용범위를 확인하고 실제 계측 이력으로 대체한다. 출처:
https://www.hirano-tec.co.jp/en/testing/coater_02.html
https://webstore.iec.ch/en/publication/67572

| 항목 | 동결할 검증 계약 |
|---|---|
| 장비/재료 | R-800DB와 같은 3×3 m 다구역 열풍 구성, 단면 수계 graphite/CMC/SBR. 다른 독립 배치와 생산일. 폭 목표 0.50 m, wet 0.20 kg/m², f=0.50, 초기 용매 50 g/m. 폭과 부하 및 f는 설계 가정. 실제 wet/dry coupon 및 교정값을 입력. |
| 입력 시간 이력 | $v=9$ m/min 일정, 총 60 s 체류. 구역 1: 0–20 s, 목표 70°C; 구역 2: 20–40 s, 90°C; 구역 3: 40–60 s, 70°C. 온도/속도는 장비 명목 범위 안에서 선택한 가상 검증 조합이지 공정 승인된 값 아님. |
| 풍량·환경 이력 | 목표 노즐/유량은 해당 장비 FAT에서 교정한 low/high/low 설정 $Q_L,Q_H,Q_L$ (각각 m³/s actual); 입구 노점, 압력, 순배기와 재순환, 필름 입구 온도를 실제 기록. $Q_L,Q_H$ 실측값 및 해당 장비의 독립 전달계수는 **not found**, 시험 시작 전에 수치 파일로 동결해야 한다. 명목 RPM만으로 대체하지 않는다. |
| 기록 계획 | 제안 1 s 이하의 로그 간격 및 센서 응답 검증, 엔코더 소재 좌표 정합; 각 구역 실측 공급/배기 온도·풍량·습도, 열원 에너지, 슬러리 밀도/고형분 및 면적질량. 빠른 입력 변동이 있으면 더 세밀하게 기록. |
| 교정과 검증 분리 | 저/고풍량별 외부 전달계수, 여러 wet-loading에서 감률/평형 계수는 별도 시험일에 식별. SAT 조각의 출구 중량, KF, IR film temperature 정답은 교정에서 제외. |
| 정답 위치 | 입구 x=0, 구역 경계 x=3,6, 출구 x=9 m에 대응하는 소재 위치 및 폭 방향 좌표. 구역별 시료 접근이 안전하고 검증되었을 때만 직접 채취. 접근 불가 시 동등한 조건의 중단 시험은 준프로파일로 별도 표시. 중단 시험의 교란을 동일 실제 이동 웹 실측으로 표기하지 않음. |
| 관측량 | $r_{\rm water}(x)$ [g/m web], 출구 KF µg/g sample→g/m 변환, $R_{\rm removed}$ [g/m], 보조 관측 $T_f(x)$ [K], 배기 순수분 [kg]. 중량계 raw와 KF 분석 결과를 별도 기록. |
| 제출/잠금 | 입력 CSV/계수/코드 버전 및 해시, 측정 채널 불확도, 오차/결측 규칙, 예측 프로파일을 정답 공개 전 저장. 독립 반복은 다른 웹 구간·배치 단위로 계획하고 시간상 인접점의 독립성을 가정하지 않는다. |
| 상태 | 실제 input history 및 raw observation, 오차, 생산 승인 허용치 모두 **not found**. 아직 실행하지 않았으므로 validation PASS는 부여하지 않는다. |

NMP 양극의 M108-P-SAT-02는 별도 생산 레시피, NMP 분석과 배기 용매 농도에 적합한 센서, 회수 장부 및 안전 승인에 따라 설계한다. 수계 계수와 수계 합격 결과를 이식하지 않는다. 출처: Thermo Fisher AN000712 https://documents.thermofisher.com/TFS-Assets/CMD/Application-Notes/an-000712-gc-trace-1600-series-li-battery-an000712-na-en.pdf ; Fraunhofer IPA https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/drying-process.html

### 5.3 사전 합의 오차·불확도·허용오차

[정의] 정답과 예측의 동일 분모 $r_i,\hat r_i$ [g/m], $e_i=\hat r_i-r_i$, N은 사전 지정한 유효 관측점 수. 관측점 중 출구를 별도로 판정한다.

$$
{\rm MAE}=N^{-1}\sum |e_i|,\quad
{\rm RMSE}=\sqrt{N^{-1}\sum e_i^2},\quad
{\rm bias}=N^{-1}\sum e_i,\quad e_{\rm exit}=\hat r(L)-r(L).
$$

오차 단위는 모두 g/m. 벌크 제거량과 미량 잔류량 각각에 다른 허용오차를 둔다. 농도 LOQ 미만은 0으로 대체하지 않고 검열/구간으로 평가한다. 미검출·결측의 사유 및 실제 측정한 분모를 보고한다.

[제안] 시험 이전에 품질 책임자가 해당 성분의 출구 규격 한계, 목표값과 한계 사이 여유 $G$ [g/m] 및 모델 사용 목적을 정한다. $\delta_{\rm model}\le G$를 모델 오차예산으로 배정한다. 측정 불확도 $u_{\rm meas}$, 입력 전파 불확도 $u_{\rm input}$ 및 수치 불확도 $u_{\rm num}$ [g/m]가 서로 독립이면 $U_{\rm cmp}=k_{\rm cov}\sqrt{u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2}$; 상관이 있으면 공분산 포함. $k_{\rm cov}$는 합의된 coverage factor. 실제 모델 자체의 구조 오차를 비교 허용치에 몰래 더하지 않는다. 보수적 합격 예시는

$$
|e_{\rm exit}|+U_{\rm cmp}\le \delta_{\rm model}.
$$

출구 제품 자체의 적합성은 별도로 $r_{\rm meas}+U_{\rm meas}\le r_{\rm spec}$ 같은 합의된 단측 규칙을 적용할 수 있다. 두 판정은 다른 목적이다. 해당 규칙은 ILAC G8 및 ISO/IEC 17025의 사전 결정 규칙 개념을 참고한 우리 제안이며, 표준이 정확히 이 식/숫자를 강제한다는 주장이 아니다.
https://ilac.org/latest_ilac_news/revised-ilac-g8-published/
https://www.iso.org/standard/17025
https://www.bipm.org/en/doi/10.59161/JCGM106-2012

가상 예로 목표와 한계 간 여유가 0.020 g/m이고 그 절반을 모델에 배정하면 $\delta_{\rm model}=0.010$ g/m이다. 사전에 추정한 $U_{\rm cmp}=0.004$ g/m이면 관측 절대오차가 0.006 g/m 이하일 때 위 규칙을 충족한다. 이 숫자는 절차 예시로만 사용한다. 실제 M108 제품 규격과 불확도는 **not found**. $U_{\rm cmp}$가 예산보다 커지면 기준을 사후에 넓히지 말고 판정불능/계측 개선으로 분류한다. 시험 종료 후 허용오차나 계수를 수정했다면 해당 시험은 교정으로 재분류하고 새로운 독립 SAT를 수행한다.

## 6. 현장 도입 시 산출물과 판정

[제안] 기존 모델의 equation-ready와 plant-validated를 분리한다. 요구하는 최소 자료 묶음:

| 산출물 | 기록 내용 | 판정 근거 |
|---|---|---|
| equipment profile | 실제 건조 길이와 구역, 코팅면/유효폭, 노즐 형상, fan curve, 공급·배기·재순환, 허용 운전범위 | OEM 사양, 현장 팬 시험, https://www.iso.org/standard/34619.html |
| recipe profile | 용매/고형분/도포량/두께, 장비별 $J_{\rm ext}$ 및 $k_{\rm int}$ 또는 MDF, 평형량, 교정 구간 | Fraunhofer 파일럿 접근 https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/drying-process.html |
| metrology profile | S0/S1/S2 소재 위치 정합, GC/KF SOP, 교정성적·반복/회수/LOQ/합성불확도 | https://www.iso.org/standard/17025 ; https://documents.thermofisher.com/TFS-Assets/CMD/Application-Notes/an-000712-gc-trace-1600-series-li-battery-an000712-na-en.pdf |
| simulation result | g/m remaining/removed, kg/h emission, J/m metered energy, 구역별 온도, 모델/계측 domain flags | 질량/열 보존 및 구역 제어 https://patents.google.com/patent/US20250125378A1/en ; https://www.iso.org/standard/79367.html |
| acceptance record | 독립 배치, 동결 예측/정답, 사전 tolerance·오차·불확도, PASS/FAIL/INDETERMINATE | https://webstore.iec.ch/en/publication/67572 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |

**현장 실무와 학술의 차이:** 산업 사양은 기계가 수용할 수 있는 폭·속도·도포량, 공정 관리 지표와 품질 책임을 설명하는 데 강하다. 하지만 실제 재료별 증발계수·확산계수·잔류량 프로파일을 공개적으로 보증하지는 않는다. 특허는 센서 구성과 제어 방법의 증거이지 양산 성능 검증의 증거가 아니다. 분석기 자료는 분석법의 검출·회수·반복성을 확인할 수 있지만 이동 웹의 축방향 물리 모델 정확도와 동일하지 않다. 따라서 모델식 자체는 구현하되, 계수와 잔류량에 대한 생산 독립 검증은 아직 보류한다.

## 7. 최종 대응표 — 이번 현장 시각이 우리 사례에서 바꾸는 것

| 변경할 것 | 직접 근거 URL |
|---|---|
| 기계 최대속도와 건조 완료 레시피를 분리; 1 m 소재 좌표·구역 체류시간을 실제 속도로 계산 | https://www.hirano-tec.co.jp/en/testing/coater_02.html ; https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf |
| S0/S1/S2 차감, 고형분 측정, 간헐/양면/tandem의 소재별 장부 도입 | https://patents.google.com/patent/US20250125378A1/en ; https://www.durr.com/en/products/electromobility-battery/electrode-manufacturing/electrode-coating/wet-coating ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/38/73848.html?browse=tc |
| CRP/FRP 유지, 노즐 위치·현장 풍량별 증발능력과 재료별 감률을 분리 교정 | https://2025.battery-power.eu/wp-content/uploads/2020/09/Coatema_2020_PPT_Maerkte_Battery.pdf ; https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/IST-0-4/136.pdf ; https://www.iso.org/standard/34619.html ; https://www.iso.org/standard/87617.html |
| 벌크 중량 차와 미량 성분 분석을 서로 다른 정답으로 관리 | https://www.mesys.de/wp-content/uploads/MeSys-GmbH_Products_EN_2023_6singlepages_1.2_c.pdf ; https://www.metrohm.com/content/dam/metrohm/shared/documents/application-bulletins/AB-434_1.pdf ; https://documents.thermofisher.com/TFS-Assets/CMD/Application-Notes/an-000712-gc-trace-1600-series-li-battery-an000712-na-en.pdf |
| 광학/임피던스 신호를 관측 모델로만 사용; 독립 배치와 성분 분석으로 교정 | https://doi.org/10.1002/ente.70707 ; https://www.zess.fraunhofer.de/en/competencies/zess-testing-technology/eddy-current-methods.html ; https://www.sciencedirect.com/science/article/pii/S0378775326024869 |
| 배기 포집률과 제품 제거율, 잠열과 계량기 에너지 분리 | https://www.durr.com/en/industry-solutions/li-ion-battery-electrode-manufacturing ; https://www.iso.org/standard/79367.html |
| 설비 FAT/FIT/SIT와 실제 물리 SAT를 구분; 허용오차와 불확도를 사전 고정 | https://webstore.iec.ch/en/publication/67572 ; https://www.iso.org/standard/17025 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
| 실제 축방향 직접 잔류 원시표 및 완전한 불확도 not found를 공개 검증 결손으로 유지 | https://doi.org/10.1002/ente.70707 ; https://www.zess.fraunhofer.de/en/competencies/zess-testing-technology/eddy-current-methods.html ; https://patents.google.com/patent/US20250125378A1/en |
