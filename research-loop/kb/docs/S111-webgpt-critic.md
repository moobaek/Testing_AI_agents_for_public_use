---
id: S111-webgpt-critic
question_id: S111
domain: semiconductor-processes
source: webgpt-critic
title: 평탄화 제거율과 슬러리 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CMP 행의 공정 모델·실측 연결 한계
---
# S111 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S111 비판 연구보고서 — CMP 제거량 및 슬러리 사용량 축약모델은 어디서 실패하는가

조사일: 2026-11-29. 일반 채팅과 웹 검색만 사용. Deep Research 미사용.

## 0. 범위, 증거 등급, 결론

기존 일반 조사 원문을 GitHub master에서 읽었다(파일 blob SHA 38364ee977cf7732ed065b29e7afc8ed721d5727): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md . 기존 보고서는 Preston식, 저유량 포화식, 공급 이력의 일차 상태모델, Cu 유량 스윕, 원표와 검증 계약을 이미 제시한다. 이 보고서는 그 내용을 재작성하지 않고 **그 후보를 틀렸다고 판정할 증거와 반증 시험**을 추가한다. 신규 자료로 Park(2009), Scarfo(2005), Zhao(2017), Mueller(2009), Lawing(2002), Vasilev(2013), Jeong(2024), Ozbek(2017), Stine(1997), Lee(2026), Zhang(2026), JCGM 106(2012)을 우선 검토했다. 기존 보고서의 문헌은 비교에 필요한 경우에만 재사용한다.

판정은 다음과 같다.

- [확립] 수학·물질수지 정의, 또는 특정 실험에서 관찰된 사실. 특정 실험의 결과를 다른 CMP에 일반화하지 않는다.
- [관행] 검증 후보로 쓰이는 경험식과 계측 방법. 보편적 지배법칙과 구분한다.
- [조건부/논쟁] 상반된 관찰, 기작의 해석, 서로 다른 실험체제 간 전이 가능성.
- [제안/계산] 이 보고서가 도출한 수학적 반례, 계산, 실험·판정 계약. 논문 자체의 결과인 것처럼 인용하지 않는다.
- not found = 이번 검색에서 요청 수준의 자료를 찾지 못함. 부재의 증명은 아니다.

전제: 회전식 단일 웨이퍼의 blanket film에 대한 모델을 먼저 시험한다. 실제 TAKT 현장 레시피, 허용 두께·균일도, pad 및 슬러리 조성, 계측 이력은 제공되지 않았으므로 선정하지 않는다. 프로젝트 내부 공통 물리 엔진 설명은 단위·물리시간·상태 소유권·복원·결과 검증의 공통 처리 및 공정별 어댑터를 요구하며 독립 실험 정확도의 합격 사례는 아직 없다고 보고한다(프로젝트 첨부 02-COMMON-ENGINE-BRIEF.md, 2026-11-28, 비공개 내부 자료; 공개 URL not found). 대표 12단계 맵에 CMP가 명시된 것은 아니므로 새로운 프로파일 후보로 취급한다.

**결론: 총 슬러리 공급량의 적분은 채택하되, 제거 모델은 단일 보편식으로 채택하지 않는다.** Preston×단조 포화는 조건부 기준모델이다. 저유량이 부족하다는 가정을 잘못하면 유량을 줄여도 평균 제거량이 유지되는 경우를 놓친다. 반대로 평균 제거량만 맞추고 공급을 줄이면 공간 균일도나 열 상태를 놓친다. 압력을 같게 해도 고체 접촉 하중이 같지 않을 수 있고, 같은 P,V,Q,시간에서도 노즐 및 패드 상태가 다르면 결과가 달라질 수 있다. 각각의 반례는 https://doi.org/10.1143/JJAP.48.116505 ; https://doi.org/10.1016/j.triboint.2016.09.019 ; https://doi.org/10.26599/FRICT.2025.9441185 ; https://doi.org/10.3390/ma17081817 에 근거한다. 따라서 우리 엔진에 필요한 것은 복잡한 단일 공식이 아니라 **조건부 후보 모델 + 실측 입력 계약 + 기각 규칙**이다.

## 1. 가장 중요한 반대 증거: 어느 가정이 깨지는가

| 가정 | 독립적인 반례 또는 부정적 결과 | 근거와 범위 |
|---|---|---|
| 유량 증가가 제거율 증가로 이어진다 | Si 기판 CMP에서 유량 100→1000 mL/min에도 MRR 약 0.55 μm/min으로 거의 일정; 균일도와 열 상태는 달라짐 | Park et al., 2009, JJAP Fig.7: https://doi.org/10.1143/JJAP.48.116505 |
| 포화 이후 적어도 감소하지 않는다 | GaN CMP에서 20, 50, 100 mL/min을 비교할 때 100에서 오히려 MRR 감소; 하중 역시 최적점이 존재 | Ozbek et al., 2017, ECS JSS Fig.8: https://doi.org/10.1149/2.0201711jss |
| 유체압은 항상 하중의 일부를 떠받친다 | 웨이퍼 곡률에 따라 유체 지지력은 음수도 양수도 됨 | Scarfo et al., 2005, JES: https://doi.org/10.1149/1.1904923 |
| 실험용 단단한 디스크의 유체압 분포를 실제 웨이퍼에 적용 가능 | 동일 계측 시스템에서 두꺼운 Cu 디스크와 다중 존 웨이퍼가 지배적인 유체압 부호 및 기울기에서 다름 | Zhao et al., 2017, Tribology International: https://doi.org/10.1016/j.triboint.2016.09.019 |
| 일정 레시피에서 Kp는 시간 불변 | 컨디셔닝 없이 연마한 실험에서 MRR 저하 및 접촉 돌기 형상 변화; 높이만 고려한 모델도 초기·후기 경향을 충분히 표현하지 못함 | Lawing, 2002, ECS 초록 Fig.2: https://www.electrochem.org/dl/ma/201/pdfs/0376.pdf ; Jeong et al., 2024, Materials: https://doi.org/10.3390/ma17081817 |
| 총 유량만 알면 공급의 효과를 표현 가능 | 같은 장비·연마시간·회전 조건에서 노즐 위치 변화만으로 평균 MRR 및 WIWNU가 크게 달라짐 | Zhang et al., 2026, Friction Fig.7: https://doi.org/10.26599/FRICT.2025.9441185 |
| 웨이퍼 하중이 일정하면 에지 균일도도 일정 | 웨이퍼 압력 5 psi 유지, 링 압력 5→6 psi에서 NU 4.5→6.1% | Lee et al., 2026, 한국정밀공학회지 Tables 2–4, Fig.4: https://doi.org/10.7736/JKSPE.025.132 |
| blanket의 평균 제거율을 die 두께 변화에 그대로 사용 가능 | 패턴 민감성 때문에 서로 다른 국소 두께가 나타나며 패턴 밀도 정의와 장거리 패드 변형을 고려해야 함 | Stine et al., 1997, CMP-MIC: https://boning.mit.edu/wp-content/uploads/2022/11/PMIC97.stine-1.pdf |

위 표의 논문은 일부가 서로 다른 재료를 다룬다. 따라서 같은 레시피로 실시한 재현 시험이 실패했다는 뜻이 아니다. 이들 결과가 기각하는 것은 재료와 조건을 무시한 **보편화 주장**이다. 같은 조건을 의도적으로 비교하여 장비 모사 방식에 따른 부호 역전을 확인한 Zhao(2017)가 전이 실패에 특히 직접적인 증거이다. 공식 철회 논문이나 동일 레시피·동일 장비의 다기관 블라인드 재현 실패 보고: not found.

## 2. (a) 공정 경계와 계측: nominal 입력과 실제 접촉·사용량은 다르다

### 2.1 하중의 숨은 가정 — 유체압의 부호 반전

[확립/실험] A. M. Scarfo, V. P. Manno, C. B. Rogers, S. P. Anjur, M. Moinpour (2005), In Situ Measurement of Pressure and Friction during CMP of Contoured Wafers, Journal of The Electrochemical Society 152(6), G477–G481, https://doi.org/10.1149/1.1904923 ; 원문 재게시 https://www.academia.edu/15631808/In_Situ_Measurement_of_Pressure_and_Friction_during_CMP_of_Contoured_Wafers . 연구용 모사 웨이퍼에 대한 동적 압력 계측에서 다음 범위를 보고한다.

| 관측량 | 원문 수치 | 해석 제한 |
|---|---:|---|
| 명목 인가 압력 | 27.6–41.4 kPa(4–6 psi) | 스윕 범위, 안전 기준 아님 |
| 상대속도 | 0.35–0.58 m/s | 모사 장비 조건 |
| 오목형의 유체 하중 분담률 | −6%~37% | 음수는 흡착 방향 |
| 볼록형의 유체 하중 분담률 | 36~64% | 완전 유체윤활은 관찰하지 않음 |
| 압력 계측 불확도 | ±2.1 kPa | 해당 계측계에 한정; coverage factor 별도 확정 not found |
| 계산된 하중 불확도 | 20% | 두께 계측 불확도 아님 |
| 마찰 데이터 반복성 | 약 10% | 계측 정확도와 동일하지 않음 |

원문 G477–G481, Fig.1–3의 웨이퍼 곡률 분류와 압력계 구성 및 결과 부분. 실물 생산용 실리콘 박막 웨이퍼 전체에 대한 보편적인 보정계수라고 쓰면 안 된다. 재게시 원문은 모사체로 가공된 Plexiglas를 설명하며 센서 동시 측정 수 제한으로 나누어 계측했음을 밝힌다. 출처 위와 같음.

[확립/실험] Dewen Zhao, Yongyong He, Tongqing Wang, Xinchun Lu (2017), Comparative study of the lubricating behavior between 12-in. copper disk and wafer during chemical mechanical polishing, Tribology International 105, 37–41, https://doi.org/10.1016/j.triboint.2016.09.019 ; https://www.sciencedirect.com/science/article/abs/pii/S0301679X16303292 . 같은 계측 장비를 사용해 디스크와 다중 존 웨이퍼를 비교한다. 디스크는 진행 선단 쪽으로 기울어 음압 지배, 웨이퍼 계면은 양압 지배의 결과를 보인다. 기존 연구와의 차이를 carrier 구조와 workpiece의 변형 차이를 통해 시험한 것이다. 이를 불량 데이터나 논문 오류로 단정할 수 없고, 오히려 실험 장치의 경계조건이 결과의 부호까지 바꾼다는 증거다. 자세한 원시 압력 맵과 수치 불확도: not found(공개 초록 및 본문 일부만 확인).

[제안/계산] 준정적 수직 하중 평형을 단순한 면적 평균으로 쓰면

$$
P_{\rm nom}=F_{\rm ext}/A,\quad
\phi={F_{\rm fluid}\over F_{\rm ext}},\quad
F_{\rm fluid}=\int_A(p_{\rm fluid}-p_{\rm amb})\,dA,\quad
\bar p_{\rm solid}=P_{\rm nom}(1-\phi).
$$

A [m²]는 정의된 웨이퍼 면적, F [N]은 외부 정상력 및 signed gauge fluid force, p [Pa], φ [-]이다. 링·기타 힘을 포함한 실제 경계의 평형을 먼저 검증해야 하며, 이 식은 국소 분포를 복원하지 않는다. Scarfo의 관측 φ를 대입하면 모사 오목형의 고체 부담은 명목 하중의 0.63–1.06배, 볼록형은 0.36–0.64배이다(위 원문 수치로부터 계산). 단일 Kp에 이 차이를 숨기면 새로운 곡률 조건에서 잘못된 제거율이 나온다. 음압 자체를 음의 제거량으로 해석하거나 φ를 무조건 [0,1]로 자르는 것도 잘못이다. 해당 범위를 다른 장비에 복사하지 않는다.

### 2.2 속도: 슬라이딩 속도, 유체 속도, 회전수는 다른 양

[관행/정의] Preston의 V는 고체 표면 사이의 상대 미끄럼 속도이다. 두 회전중심과 이동을 알아야 하며 각속도 n [rpm]은 2πn/60 [rad/s]로 바꾼다. 위치 x의 상대속도는

$$
v(x,t)=\|\omega_p\hat z\times(x-C_p)-\omega_w\hat z\times(x-C_w)-\dot C_w\|.
$$

x,Cp,Cw [m], v [m/s]. 일반적인 정의와 기존 보고서의 운동학: https://files.core.ac.uk/download/pdf/4397691.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md .

[확립/실험] N. Mueller, C. Rogers, V. P. Manno, R. White, M. Moinpour (2009), In Situ Investigation of Slurry Flow Fields during CMP, JES 156(12), H908–H912, https://doi.org/10.1149/1.3223562 ; https://bpb-us-e1.wpmucdn.com/sites.tufts.edu/dist/e/7128/files/2022/02/Braun_JECS2009.pdf . 75 mm 투명 BK-7 유리 모사체와 여러 홈 패드를 사용하고 하중 0.3–2.5 psi, wafer 0/33 rpm 등에서 tracer를 관찰했다. 노즐 위치 및 패드 종류가 유동 변화에 특히 영향을 미쳤다. Fig.6의 측정 구간에서 유체 속도는 platen 속도의 최대 약 35%였다. 그러나 빠른 영역에서 PIV 정밀도가 저하되고 일부 근접 영역은 측정하지 못했다. 표면 tracer가 실제 슬러리 전체의 3차원 속도를 재현한다는 독립 보증은 not found. **35%는 전이 가능한 보정상수가 아니다.** 패드 속도를 유체 속도로 대입하거나 PIV를 완전한 참값으로 취급하지 말아야 한다.

### 2.3 네 입력의 계측 계약 — 반증할 수 있게 저장

| 입력/출력 | 측정 또는 분리할 변수 | 오용을 검출하는 절차·출처 |
|---|---|---|
| P(t), Pa | 힘 센서의 영점·실측 F, nominal 면적, 존/링 설정압, carrier 종류, wafer 곡률, 실제 유체압 | 접촉하중과 공압 구분; 정적/동적·대기압 기준 명시. https://doi.org/10.1149/1.1904923 ; https://doi.org/10.1016/j.triboint.2016.09.019 |
| v(x,t), m/s | platen/head encoder, 방향, 중심 위치, 실제 sweep; tracer 유체속도는 별도 | rpm 두 값만 저장하여 추정하는 경우 미확인 geometry flag. https://doi.org/10.1149/1.3223562 |
| q(t), mL/min | 노즐 실측 유량, 유량 명령, 주입 위치, 분배 노즐, 조성 및 공급액 배치 | 공급량과 계면 가용도 분리; 유량 교정은 독립 채취 질량·밀도·시간. https://doi.org/10.26599/FRICT.2025.9441185 ; https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-liquid-flow |
| t, s | 실제 접촉, 회전, 노즐 on/off, conditioning, rinse, load/unload의 각 이력 | 접촉 전 공급과 접촉 후 잔류 반응을 같은 polish time으로 합산 금지. https://doi.org/10.1143/JJAP.48.116505 ; https://doi.org/10.3390/ma17081817 |
| hpre,hpost [nm] | 동일 좌표 및 막 스택의 전후 두께, 측정 마스크, 방식, 초기 두께 | 금속 4-probe/광학/질량 proxy를 무조건 동등 취급 금지. https://doi.org/10.26599/FRICT.2025.9441185 ; https://doi.org/10.1143/JJAP.48.116505 |
| 상태 | pad_id, conditioner_id, break-in·연마·휴지 이력, 온도 센서, 액체 잔류 상태 | 서로 다른 초기 상태의 데이터를 하나의 계수로 섞지 않는다. https://doi.org/10.1016/j.mee.2013.04.027 ; https://doi.org/10.3390/ma17081817 |

표의 저장 및 판정 방법은 본 연구의 제안이다. 실제 현장 센서별 교정서, 유량·속도·시간 측정 불확도: not found.

### 2.4 슬러리 장부 자체를 반증하는 방법

[정의/제안] Q [m³/s]는 노즐 총 공급, q=60×10⁶Q [mL/min], χ [-]는 접촉 단계 표시. 총공급 B와 연마 중 공급 Bp는

$$
B=10^6\int_{t_0}^{t_1}Q(t)dt\ [\mathrm{mL/wafer}],\qquad
B_p={1\over60}\int\chi(t)q(t)dt .
$$

η는 총 공급 중 접촉부 유입 비율이므로 ηQ는 소비 장부의 총 공급량이 아니다. 공급량과 구매량도 공정 경계가 다를 수 있다. 공용 탱크를 경계로 하는 경우 다음 수지를 별도로 맞춘다(제안):

$$
\Delta V_{\rm tank}=B_{\rm fresh}+B_{\rm return}-B_{\rm nozzle}-B_{\rm drain}
$$

각 B와 ΔV의 단위 mL, 동일 관측기간. 리턴 유량을 신선 구매량으로 중복 계상하지 않는다. wafer_id별 분배, prime·rinse·conditioning 등 비접촉 소비량을 별도 기록한다. 유효 유입비에 관한 기존 연구: https://doi.org/10.1557/PROC-767-F1.4 ; 신규 노즐 반례: https://doi.org/10.26599/FRICT.2025.9441185 . 실제 노즐 소비량·구매량을 동일 wafer별로 독립 교정하여 비교한 공개 데이터: not found.

## 3. (b) 지배식의 반증 — Preston과 단조 포화의 숨은 제약

### 3.1 기준식은 어떤 가설을 강제하는가

기존 보고서의 기준모델 M1을 단일 상태에서 다시 적으면

$$
r=-dh/dt=K_\infty pv\,f(q),\quad
f(q)={q\over q+q_{50}},\quad
D=10^9\int r(t)dt\ [\mathrm{nm}].
$$

h [m], r [m/s], K∞ [Pa⁻¹], p [Pa], v [m/s], q,q50 [mL/min], q50>0. Preston은 공학적 경험식이며 위 f는 기존 보고서의 제안식, 표준에 의해 규정된 보편법칙이 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md ; https://doi.org/10.1007/s40544-013-0035-x . 실제 비선형을 다룬 종설: https://doi.org/10.1557/s43578-020-00060-x .

[제안/수학적 도출] q에 대한 미분은

$$
{\partial r\over\partial q}
=K_\infty pv\,{q_{50}\over(q+q_{50})^2}>0,\quad
{\partial^2 r\over\partial q^2}
=-2K_\infty pv\,{q_{50}\over(q+q_{50})^3}<0
$$

(양의 p,v,K 및 유한 q에서). 따라서 양의 유량 범위 내 감소, 양의 유량에서의 정확한 평탄 응답, 중간점에서의 극대·극소, 공급 증가에 따른 다른 압력 민감도를 이 식은 표현할 수 없다. 구간선형 포화식은 평탄 응답은 가능하지만 감소는 여전히 불가능하다. 압력과 속도 각각에 대해 log 탄력도 1을 강제한다. 이전 보고서가 제시한 Tseng & Wang(1997), Luo et al.(1998), Li et al.(2004)의 반례와 합치된다: https://doi.org/10.1149/1.1837417 ; https://doi.org/10.1016/S0040-6090(98)00896-7 ; https://doi.org/10.1149/1.1758818 .

검증용 무차원 진단값:

$$
R_{PV}={r(p_2,v_2,q)\over r(p_1,v_1,q)},\quad p_2v_2=p_1v_1;
\qquad
R_Q={r(p,v,q_H)\over r(p,v,q_L)},\quad q_H>q_L.
$$

M1은 RPV=1, RQ>1을 요구한다. 반복 실험의 불확도를 포함하여 1과의 차이를 비교한다. 분모 제거율이 계측 분해능 수준이면 비율 대신 두께 차 [nm]로 검정한다. 위 값은 새 판정 지표이며 논문에서 보고한 규격이 아니다.

### 3.2 무효과 사례 — 유량을 10배 높여도 평균 제거는 거의 일정

[확립/실험] Boumyoung Park, Sukhoon Jeong, Hyunseop Lee, Hyoungjae Kim, Haedo Jeong, David A. Dornfeld (2009), Experimental Investigation of Material Removal Characteristics in Silicon Chemical Mechanical Polishing, Japanese Journal of Applied Physics 48, 116505, https://doi.org/10.1143/JJAP.48.116505 ; 저자 공개 PDF https://escholarship.org/content/qt40n7p86w/qt40n7p86w_noSplash_1c5c9a2a50d9ed62104ff9c50009a165.pdf .

§2.2: 8-inch ground Si, felt-type polyurethane pad, POLI-500, alkali colloidal silica/amine계 slurry, abrasive 2 wt%로 유량 시험. nominal 압력 표기 250 g/cm²(gram-force/cm²로 해석하면 약 24.52 kPa), 회전 70 rpm의 시험 조건이 제시된다. §2.2와 Fig.7에서는 유량 100,300,500,700,1000 cm³/min, ADE 9500 Ultragage 두께 계측, Thermo Tracer TH 9100WL IR 온도 관측을 사용했다. Fig.7의 PDF p.5를 시각적으로 확인했다.

| 유량 [mL/min] | 평균 MRR [nm/min], 그림 근사 | 두께 NU [%, 3 sigma], 그림 근사 |
|---:|---:|---:|
| 100 | 560 | 0.41 |
| 300 | 550 | 0.33 |
| 500 | 550 | 0.32 |
| 700 | 550 | 0.29 |
| 1000 | 540 | 0.28 |

출처: https://escholarship.org/content/qt40n7p86w/qt40n7p86w_noSplash_1c5c9a2a50d9ed62104ff9c50009a165.pdf#page=5 Fig.7(a,b). 수치는 그림의 축과 점을 반올림한 판독이며 원시값이 아니다. 본문 표현은 약 0.55 μm/min의 거의 일정한 제거율이다. Fig.7(c)의 600 s 온도 추적은 저유량에서 약 31°C, 고유량에서 약 30°C에 가까워지는 서로 다른 이력을 보여준다. 3 sigma NU는 이 논문이 표시한 두께 지표이며 일반 CMP 제거율 NU로 바꾸어 해석하지 않는다. 정확한 두께 NU 분모, 점별 데이터, instrument expanded uncertainty, 반복별 원시값 및 유량 차이에 대한 p-value: not found.

[조건부] 저자들은 충분한 amine의 용해작용이 유량·온도 변화에도 평균 제거율을 거의 일정하게 만든다고 해석한다. 이는 Si 기판 제조용 연마로 Cu/oxide patterned CMP의 기작과 구분된다. 통계적 동등성이 입증된 결과라고 과장하지 않는다. 오히려 평균 제거율만 맞추는 모델이 고유량의 균일도 이점을 무시할 수 있다는 반증이다.

[제안/계산] 만일 별도의 반복 시험과 사전 정의된 5% 동등성 마진으로 100→1000 mL/min에서 RQ≤1.05가 확인된다면 M1의 q50은 다음 상한을 갖는다.

$$
{f(1000)\over f(100)}={10(100+q_{50})\over1000+q_{50}}\le1.05
\Rightarrow q_{50}\le5.59\ \mathrm{mL/min}.
$$

이는 가상의 5% 계약을 사용한 수학적 예시이며 Park 논문의 추정 q50이 아니다. 실제 그림의 양 끝값은 오히려 작아지는 방향이며 불확도를 모르면 감소 여부를 확정하지 못한다. 즉 높은 유량만 스윕해 얻은 평탄 그래프는 q50의 독립 식별이 아니라 해당 범위에서 포화 또는 다른 기작일 가능성을 보여준다.

### 3.3 고유량·고하중에서 반대 방향으로 움직이는 사례

[확립/실험] S. Ozbek, W. Akbar, G. B. Basim (2017), Optimized Process and Tool Design for GaN Chemical Mechanical Planarization, ECS Journal of Solid State Science and Technology 6, S3084, https://doi.org/10.1149/2.0201711jss ; 출판사 공개 텍스트 https://doi.org/10.1149/2.0201711jss?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle .

Fig.8(a–c), pH 9: 고형분, 유량, 하중을 변화시켰다. 유량 20/50/100 mL/min 중 20을 넘는 공급에서 MRR 개선이 나타나지 않고 100에서 감소했다는 서술이 있다. 10 wt% slurry, 20 mL/min에서 수행한 하중 시험의 최고 MRR은 시험점 10 N(14.5 psi로 보고), 346 Å/min(34.6 nm/min)이다. 저자들은 큰 하중에서 입자당 하중 증가와 입자 공급·접촉면 감소가 경쟁한다고 해석한다. 이것은 GaN 샘플 홀더 조건의 최적 관측점이지 300 mm Si/Cu의 압력 레시피가 아니다. 실제 상대속도 및 계측 불확도를 포함한 독립 SI Preston 계수 범위, raw thickness map, p-value: not found. 출판사 색인 본문은 확인했으나 DOI 직접 열기는 cache miss로 실패했다.

[조건부] Cu의 고유량 냉각 반례는 기존 문헌 Li, Borucki, Koshiyama, Philipossian (2004), JES 151 G482–G487, https://doi.org/10.1149/1.1758818 에서 이미 다루었다. Park는 다른 재료에서 온도가 달라져도 평균 MRR은 거의 일정한 사례이고 Ozbek은 추가로 압력의 단조성까지 문제 삼는다. 따라서 유량에 대한 기울기의 부호를 재료와 레시피별 실험으로 결정해야 한다.

### 3.4 가장 적은 상태로 어떻게 반례를 허용할 것인가

[제안] 모델을 복잡하게 만드는 것이 목적이 아니다. 동일 상태의 평균 두께용 후보를 다음 순서로 비교한다.

| 후보 | 식과 조건 | 기각 기준 |
|---|---|---|
| C0 | r=Kpv, 고정 상태의 경험식 | 동일 pv의 서로 다른 조합이 허용오차 밖에서 달라짐 |
| C1 | r=Kpv f(q), 저유량에서 단조 포화 | 유량 증가시 감소하는 재현된 관측, 공급 형태에 따른 차이 |
| C2 | r=r₀(p/p₀)^α(v/v₀)^β g(q;recipe_id) | 교정된 구간에서만 piecewise/비단조 표 보간; 상태·이력·상호작용 차이를 설명 못하면 기각 |
| C3 | 아래의 접촉·가용도·열·패드 상태를 필요한 만큼 추가 | 독립 관측과 새 wafer 검증이 없으면 C2보다 우선 채택하지 않음 |

g [-]는 해당 공정 스윕으로 얻은 양의 상대 제거율 함수이며 1에 정규화할 기준 q₀를 기록한다. α,β [-], p₀ [Pa], v₀ [m/s], r₀ [m/s]. C2에서 상호작용이 있으면 p와 q를 독립 보정하는 곱 형태 대신 검증된 결합 격자에서만 보간한다. 근거: https://doi.org/10.1149/2.0201711jss ; https://doi.org/10.1143/JJAP.48.116505 ; https://doi.org/10.1149/1.1758818 . 식의 선택은 이 보고서의 설계 제안이다.

조건부 C3의 예:

$$
r_j=\chi K_{\rm ref}\,s_j\,p_{{\rm solid},j}v_j a_j+r_{c,j}(T,C,{\rm surface}),\qquad
C_{\rm th}\dot T=H_{\rm fric}-G(q)(T-T_{\rm in}).
$$

s_j [-]는 교정된 pad activity 상태, a_j [-]는 실제 공급 가용도에 대응하는 상대 상태, r_c [m/s]는 별도의 검증된 화학 제거 항, χ [-]는 접촉 표시. Cth [J/K], Hfric [W], G [W/K], T [K]. 이 열회로는 가정된 집중정수 에너지 수지이며 CMP에 대한 보편 계수는 없다. 화학항은 침지 시험과 실제 동적 연마의 별도 증거가 없으면 사용하지 않는다. r_c의 접촉·공급 조건을 명시하여 비접촉인데 무조건 용해하거나 층을 음수로 만들지 않는다. 열 및 공급 관측 근거: https://doi.org/10.1143/JJAP.48.116505 ; https://doi.org/10.1149/1.1758818 ; https://doi.org/10.26599/FRICT.2025.9441185 . Cth,G(q), 독립 rc의 레시피별 공개 계수 범위: not found.

**숨은 비식별성**: r=K p v a s에서 제거율만 관측하면 K를 λK, a를 a/λ로 바꾸더라도 (물리 범위를 만족하는 λ에서는) 같은 예측이다. qeff=ηq와 q50을 같이 추정할 때 f=ηq/(ηq+q50)=q/(q+q50/η)라서 두 계수는 분리되지 않는다. 이는 식 자체의 대칭성이다. 따라서 슬러리 tracer, 압력, pad 표면 데이터 등의 독립 관측을 요구하며, 모든 계수를 thickness residual로만 동시에 맞춘 경우 물리 검증이 아니라 경험 보정으로 기록한다. 공급 및 pad 측정의 근거: https://doi.org/10.1149/1.3223562 ; https://doi.org/10.1016/j.mee.2013.04.027 .

## 4. (c) 계수 범위가 실제로 얼마나 움직이는가 — 숨은 상태 및 운전 포락선

### 4.1 패드의 과거가 현재 압력보다 중요할 수 있다

[확립/실험] A. Scott Lawing (2002), Polish Rate, Pad Surface Morphology and Pad Conditioning in Oxide Chemical Mechanical Polishing, 201st ECS Meeting, abstract 376, https://www.electrochem.org/dl/ma/201/pdfs/0376.pdf . Fig.2의 서로 다른 공격성의 conditioner 비교는 압력을 높이더라도 pad glazing을 제어하기 부족하면 Preston형 선형성에서 벗어남을 보여준다. Fig.1은 pad 상태를 표면 interferometry로 비교한다. 학회 초록 자료이지 독립 다기관 정량 재현 자료가 아니며, Fig.2 raw 수치·계측 불확도: not found. PDF 스크린샷 실패로 그래프의 수치를 새로 판독하지 않았다.

[확립/실험] Boris Vasilev, Sascha Bott, Roland Rzehak, Johann W. Bartha (2013), Pad roughness evolution during break-in and its abrasion due to the pad-wafer contact in oxide CMP, Microelectronic Engineering 111, 21–28, https://doi.org/10.1016/j.mee.2013.04.027 ; https://www.sciencedirect.com/science/article/pii/S0167931713004498 . 두 conditioner를 비교하는 DI water break-in 총 2시간 후 blanket Si3N4 coated wafer를 conditioning 없이 60 s 단계로 최대 300 s 연마한 실험이 공개 본문 일부에 기술되어 있다. pad asperity의 높이와 곡률 반경이 변하며 제거율 감쇠를 설명한다. 단일 보편 wear constant나 break-in 시간은 제공되지 않는다. 전문 원표·독립 계측 불확도: not found.

[확립/실험] Seonho Jeong, Yeongil Shin, Jongmin Jeong, Seunghun Jeong, Haedo Jeong (2024), Novel Probability Density Function of Pad Asperity by Wear Effect over Time in Chemical Mechanical Planarization, Materials 17(8), 1817, https://doi.org/10.3390/ma17081817 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11051262/ . §4.1: 200 mm SiO2 wafer, POLI-500, IC1000, colloidal silica, q=150 mL/min, P=2/5 psi, table/head 93/87 rpm, 연마 사이 conditioning 없음. 초기에는 접촉 돌기 마모에도 MRR 감소가 급하지 않고 연속 마모 후 감소가 빨라진다고 보고한다. 높이만으로 설명하는 기존 모델보다 높이와 반경의 공동 분포를 포함한 저자 모델이 더 잘 맞았다. 비교 결과의 다른 장비·pad에 대한 블라인드 검증, 보편적인 감쇠계수 및 CI: not found. 전문 색인 §4와 결론은 확인했으나 PMC/MDPI 직접 열기는 CAPTCHA/429였다.

[제안] 순수 pad 상태 효과의 대조 실험은 노즐 유량이나 압력을 변화시키지 않고 conditioning 이력만 다르게 한다. 한 가지 저차 후보는

$$
\dot s=k_c I_c(1-s)-k_w I_p s,\quad 0\le s\le1 .
$$

kc,kw [s⁻¹]는 각각 회복·마모 유효율, Ic,Ip [-]는 conditioning과 연마 활성 표시. 구간상수 입력이면 λ=kcIc+kwIp, s∞=kcIc/λ, s(t+Δt)=s∞+(s(t)−s∞)exp(−λΔt); λ=0이면 상태 불변. 이는 기존 높이/반경 분포 모델을 대체하는 **가설**이며 Jeong의 초기·후기 감쇠 형태를 반드시 재현하는 식이 아니다. 특히 상수 kw의 단순 지수감쇠가 초기 plateau와 후기 급감 모두를 맞추지 못하면 즉시 기각하거나 측정 표를 사용한다. 별도의 pad profilometry 및 서로 다른 conditioning 조건의 교정 자료로 식별한다. kc,kw 공개 독립 범위: not found. 근거: https://www.electrochem.org/dl/ma/201/pdfs/0376.pdf ; https://doi.org/10.3390/ma17081817 .

### 4.2 유량을 바꾸지 않고도 계수가 바뀌는 정량 반례

[확립/실험] Lifei Zhang, Nanhao Zhao, Hui Ci, Dewen Zhao, Xinchun Lu (2026), Slurry injection schemes based on flow field distribution during chemical mechanical polishing process, Friction 14(9), 9441185, https://doi.org/10.26599/FRICT.2025.9441185 ; 최종 공개 PDF https://www.sciopen.com/article_pdf/10.26599/FRICT.2025.9441185.pdf . §3.1: Hwatsing Universal-300 Dual, 300 mm Cu wafer(15,000 Å film), DuPont 동심 홈 rigid pad, FUJIFILM silica slurry, platen/head 93/87 rpm, 30 s, 각 조건 3회, CDE ResMap 273 four-probe 전후 두께. 세 nozzle 위치를 비교했다.

중요한 출처 버전 차이: accepted manuscript §3.1에는 q=300 mL/min이 명시되어 있다(https://file.sciopen.com/sciopen_public/1972833331352965122.pdf , PDF p.12). 최종 본문의 해당 절에서는 그 유량 문장이 확인되지 않으므로 accepted 판에서 가져온 설정임을 표시한다. 절대 P 및 동기화된 유량·접촉 이력의 독립 실측은 not found. Fig.7 최종판의 보고값은 아래와 같다.

| 노즐 위치 (pad 중심에서 mm) | 평균 MRR (Å/min) | WIWNU (%) | 30 s 평균 제거 두께 (nm, 계산) | 명목 B (mL, accepted 유량 사용) |
|---:|---:|---:|---:|---:|
| 45 | 8844 | 3.74 | 442.20 | 150 |
| 105 | 7912 | 3.09 | 395.60 | 150 |
| 165 | 8253 | 12.4 | 412.65 | 150 |

MRR, WIWNU 출처: https://www.sciopen.com/article_pdf/10.26599/FRICT.2025.9441185.pdf#page=8 §4.3 Fig.7(a). D=MRR×0.1×30/60, B=300×30/60은 본 보고서 계산이다. WIWNU의 정확한 공간 분모와 raw 반복별 맵, four-probe calibration 및 실제 유량 불확도: not found. Fig.7(b)는 반경 방향 제거율 프로파일이며 Fig.7(c–e)는 dye 유동 사진이다. 색소·DI water가 실제 slurry를 대신하므로 사진은 실제 연마재 농도/실제 제거 두께와 동일하지 않다(§3.2).

[제안/계산] 다른 공정 입력이 같다고 가정하면 동일 p,v,q만 사용하는 함수는 위 세 조건에서 같은 D를 예측해야 한다. 관측 평균 두께의 최대–최소는 46.60 nm이므로 어떤 단일 예측값도 두 극단에 대해 최대 절대오차 23.30 nm 미만을 달성할 수 없다(삼각부등식). 또한 최대 apparent K와 최소 apparent K의 비는 8844/7912≈1.118로 약 11.8% 차이이다. 절대 접촉압이 없으므로 Pa⁻¹의 독립 계수로 환산하지 않는다. 같은 명목 소비량에서도 NU의 최대–최소는 9.31 percentage points. 실제 실험 불확도가 없는 상태에서 이 차이의 통계적 유의성을 정량 단정하지 않는다.

[조건부] 노즐 위치가 계면 공급과 공간 상태를 변화시킨다는 관측은 같은 q에 대해 다른 g가 필요할 수 있음을 보여준다. CFD의 농도/유동 contour는 계산 결과이지 원시 두께 맵이 아니다. 또 최종판 §4.1에서 주입 거리 증가와 함께 slurry volume fraction 감소라고 기술하지만 accepted 판에는 증가라는 표현이 있다. 버전 차이는 unresolved로 남기며 절대 계수 식별에는 최종 Fig.7 실험만 사용한다. 이는 논문 철회나 부정행위의 근거가 아니라 문서 버전·단위 확인의 필요성이다. 두 PDF URL은 위와 같음.

### 4.3 계수 범위와 신뢰도 감사

| 계수 또는 관측 proxy | 수치와 단위 | 조건/해석 | 출처 |
|---|---|---|---|
| 유체 하중분담 φ | −0.06~0.37 (오목), 0.36~0.64 (볼록), 무차원 | 모사체, 27.6–41.4 kPa, v=0.35–0.58 m/s; 압력 불확도 ±2.1 kPa | https://doi.org/10.1149/1.1904923 |
| 상대 apparent K의 비 | 약 1.118, 무차원 | Zhang 45 mm/105 mm 주입점, 동일 명목 운전 가정; 절대 K가 아님 | https://doi.org/10.26599/FRICT.2025.9441185 |
| MRR의 유량 민감도 | 약 550 nm/min, 100~1000 mL/min 거의 평탄 | Si 기판, 2 wt% abrasive; 유량만의 계수 식별 실패 | https://doi.org/10.1143/JJAP.48.116505 |
| GaN 시험점 최대 MRR | 34.6 nm/min, 10 N, q=20 mL/min, 10 wt% solids, pH 9 | 하중·공급 극대점, 속도 부족으로 K 산출 금지 | https://doi.org/10.1149/2.0201711jss |
| Pad 상태 계수의 시간·압력 전이 | 독립 kc,kw [s⁻¹]: not found | 2/5 psi SiO2 unconditioned experiment 및 높이·반경의 모델 비교 | https://doi.org/10.3390/ma17081817 |
| 노즐·재료·패드에 독립적인 K∞ [Pa⁻¹], q50 [mL/min] | not found | 기존 일반 조사 apparent Kp 범위를 독립 물성으로 인정하지 않음 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md ; https://doi.org/10.26599/FRICT.2025.9441185 |
| 온도 보정, slurry residence, 화학항의 범용 계수 | not found | material, pad, nozzle, chemistry와 결합 | https://doi.org/10.1143/JJAP.48.116505 ; https://doi.org/10.1149/1.3223562 |

서로 다른 논문의 수치 범위를 합쳐 전체 CMP 공정의 정상 범위를 구성하지 않는다. 시험 범위는 안전 운전 범위나 보증 범위가 아니다. 실제 절대 허용 최대 P,V,Q,T, 소재별 독립 계수의 다기관 비교 및 uncertainty budget: not found.

### 4.4 또 하나의 전이 실패: 국소 패턴이 있는 경우

[확립/실험 및 모델] B. Stine, D. Ouma, R. Divecha, D. Boning, J. Chung, D. L. Hetherington, I. Ali, G. Shinn, J. Clark, O. S. Nakagawa, S.-Y. Oh (1997), A Closed-Form Analytic Model for ILD Thickness Variation in CMP Processes, CMP-MIC, Santa Clara, https://boning.mit.edu/wp-content/uploads/2022/11/PMIC97.stine-1.pdf . §II–IV는 여러 기존 모형의 설명·예측 한계, pattern density 정의, 국소 응력의 비균일성을 논의한다. 실제 layout의 유효 밀도는 증착 후 topography에도 의존한다. 이때 전체 웨이퍼의 nominal pressure와 평균 막 두께만으로 die 내부 두께를 얻을 수 없다.

[제안/정의] 유효 패턴밀도 ρeff(x)=∫W(x−y)ρ(y)dy. ρ [-]는 실제 높은 영역 면적분율, W [m⁻²]는 정규화 공간 가중 함수(∫Wdy=1). W의 길이척도는 공정별 시험 구조로 식별해야 한다. CAD geometry를 자동 분류했다고 W를 얻은 것은 아니다. 같은 평균 밀도라도 공간 배치가 다르면 ρeff가 다를 수 있다는 것은 식의 수학적 결과이다. 자세한 모델의 공정별 planarization length 원자료 및 새로운 제품에서의 오차 허용치: not found. 원문의 실제 측정과 모델 예측의 구분을 유지한다. 별도 MIT 학위논문 초록: https://dspace.mit.edu/entities/publication/2c26b2d1-ecc2-43ec-8cf6-78335076c511 .

## 5. (d) 공개 두께 데이터 감사 — load sweep과 flow sweep은 별개이며 map은 사진이 아니다

### 5.1 새로운 하중 방향의 공간 반례

[확립/실험] 이태산(Tae San Lee), 이은호(Eun Ho Lee), 정해도(Hae Do Jeong) (2026), Multi-zone Pressure Control for Improvement of Within Wafer Non-uniformity in CMP, Journal of the Korean Society for Precision Engineering 43(5), 443–448, https://doi.org/10.7736/JKSPE.025.132 ; 공개 HTML https://jkspe.or.kr/journal/view.php?number=7255 .

| 조건 | 관측 NU | 원표 |
|---|---:|---|
| wafer pressure 5 psi, retainer ring 5 psi | 4.5% | Tables 2–3 |
| wafer pressure 5 psi, retainer ring 6 psi | 6.1% | Tables 2,4 |
| single-zone / multi-zone 비교 | 4.5% / 2.5% | Table 5 |

출처: https://jkspe.or.kr/journal/view.php?number=7255 . 논문 표의 edge exclusion은 3 mm이다. Fig.4의 제거율 선 프로파일 및 Figs.5–6의 전후 웨이퍼 사진, Fig.7의 edge 30 mm 확대, Figs.8–11의 존 및 링 하중 변화, Figs.12–13의 공간 프로파일을 참조한다. 본문에 8-inch wafer, Zone 1 95–99 mm, Zone 2 85–95 mm, Zone 3 0–85 mm가 제시된다. 그룹별 존/링 압력을 3.0–4.2 psi로 변화시키는 실험에서 해당 존 경계 바깥에도 제거율 변화가 나타난다. 예를 들어 Zone 2 변경 시 약 70 mm부터 영향이 시작된다. 이는 압력을 독립 존에서만 작용하는 완벽한 대각 전달함수로 가정할 수 없음을 보여준다. 원문 직접 열기는 403/cache miss여서 공개 색인의 표와 본문을 확인했으며 정밀한 그림 판독은 실시하지 않았다.

[제안/계산] 단순한 국소 존 모델은 δr_i=∑_k G_ik δP_k를 교정할 수 있다. G_ik [(nm/min)/Pa]는 존 k의 압력 변화에 대한 위치 i의 MRR 변화, δP [Pa]. 단, 모든 G_ik를 독립적인 상수라고 전제하지 말고 baseline 주변에서의 국소 선형화로 한정한다. 실험에서 얻은 영향 행렬의 수치 및 confidence interval: not found. 누락된 유량·실제 연마시간·전후 두께 좌표·instrument uncertainty가 해결되기 전에는 완전한 held-out 물리 데이터라고 명명하지 않는다.

### 5.2 원표/그림 접근 수준을 구분한 데이터 목록

| 신규 자료 (저자/연도/venue) | 독립 관측 및 스윕 | 원표/그림 위치 | 계측 및 결손 | URL |
|---|---|---|---|---|
| Park et al., 2009, JJAP | 유량 100–1000 mL/min; 평균 제거율·두께 NU, IR 온도 이력 | Fig.7(a–c), PDF p.5; §2.2 | ADE 9500; IR Thermo Tracer. 원시 2D 전후 맵, 두께 불확도, 교차 하중 스윕 not found | https://escholarship.org/content/qt40n7p86w/qt40n7p86w_noSplash_1c5c9a2a50d9ed62104ff9c50009a165.pdf#page=5 |
| Scarfo et al., 2005, JES | 압력·속도·곡률 변화와 계면 유체압, 마찰 | G477–G481; Fig.1–3, 결과절 | Omega 압력계 ±2.1 kPa; 모사 wafer. 제거 두께 map/유량 sweep not found | https://doi.org/10.1149/1.1904923 ; https://www.academia.edu/15631808/In_Situ_Measurement_of_Pressure_and_Friction_during_CMP_of_Contoured_Wafers |
| Mueller et al., 2009, JES | 하중/회전/홈/노즐에 대한 tracer 유동 | Fig.2, Fig.6, H908–H912 | 영상 및 PIV, 빠른 구역 계측 제한. 실제 막 두께 및 계측 불확도 not found | https://bpb-us-e1.wpmucdn.com/sites.tufts.edu/dist/e/7128/files/2022/02/Braun_JECS2009.pdf |
| Lawing, 2002, ECS meeting | conditioner 공격성 및 하중에 따른 제거율 | Fig.1–2, abstract 376 | 표면 profilometry; MRR 원표·두께 map·불확도 not found | https://www.electrochem.org/dl/ma/201/pdfs/0376.pdf |
| Jeong et al., 2024, Materials | 2/5 psi, 일정 유량 150 mL/min, pad wear 대 기존/새 모델 | §4.1–4.2, Results and Discussion | 공개 article의 도표, raw wafer별 공간 파일·불확도 not found | https://doi.org/10.3390/ma17081817 |
| Ozbek et al., 2017, ECS JSS | GaN 유량/하중/고형분 스윕 | Fig.8(a–c) | 절대 SI 상대속도·raw 맵·기기 불확도 not found; 공개 본문 검색 색인 확인 | https://doi.org/10.1149/2.0201711jss |
| Lee et al., 2026, JKSPE | oxide blanket ring/zone 압력 스윕, 공간 제거율 | Tables 2–5; Figs.4,7–13 | 에지 사진 및 프로파일; 교차 유량 스윕·raw x,y 전후 map·기기 불확도 not found | https://jkspe.or.kr/journal/view.php?number=7255 |
| Zhang et al., 2026, Friction | Cu 전후 두께에서 계산한 MRR, 노즐 위치 스윕, 평균·선 프로파일 | Fig.7(a,b) 최종 PDF p.8; accepted §3.1 p.12 | ResMap 273, 3 반복; 압력 값·유량 실측·raw 맵·계측 불확도 not found | https://www.sciopen.com/article_pdf/10.26599/FRICT.2025.9441185.pdf ; https://file.sciopen.com/sciopen_public/1972833331352965122.pdf |
| Stine et al., 1997, CMP-MIC | pattern density 및 die-level 두께 변화, 실험/모델 | §V 실험 및 검증, §VI 한계 | pattern의 별도 검증 자료; load×flow 2D wafer raw map not found | https://boning.mit.edu/wp-content/uploads/2022/11/PMIC97.stine-1.pdf |

**요청 전체를 만족하는 공개 원시 데이터: not found.** 이 판정은 기존 조사와 동일하되, 새 자료의 결손을 별도로 확인한 결과이다. 검색어는 CMP wafer thickness map pressure zones, removal rate radial profile slurry flow, CMP dataset raw wafer map Zenodo/GitHub, pressure/friction contoured wafer, conditioning no conditioning decay 등을 사용했다. 공개 색인·학술 저장소·출판사 원문에서 확인했지만 모든 연구실 원시 저장소를 전수조사한 것은 아니다. 2차원 color contour, 사진, 시뮬레이션 결과, 단일 wafer 평균, 선 프로파일은 서로 다른 증거 타입이다. 원시 지도 없이 그림에서 숫자를 읽어 CSV화한 것은 digitized figure라고 명명하고 원시 실측이라고 하지 않는다.

### 5.3 계측 불확도 누락이 합격을 불가능하게 하는 경우

[제안/정의] 제거 두께 D_j=hpre,j−hpost,j, 단위 nm, 동일 좌표 j. 전후 계측의 불확도는

$$
u^2(D_j)=u^2(h_{pre,j})+u^2(h_{post,j})-2\operatorname{cov}(h_{pre,j},h_{post,j}).
$$

공통 오프셋, 좌표 등록 오차, optical constants 또는 four-probe의 두께 환산 모델의 편차를 구분한다. 두께 차를 측정한 것인지 원래 두께를 측정한 것인지 반드시 기록한다. 분산 전파에 대한 공식 지침 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . JCGM 106:2012, Evaluation of measurement data – The role of measurement uncertainty in conformity assessment, §8.3.2, https://doi.org/10.59161/JCGM106-2012 는 tolerance와 acceptance limit 사이에 guard band를 두어 오판 위험을 관리하는 방법을 설명한다.

예를 들어, 위 Scarfo의 압력 불확도를 독립 두께계 오차라고 옮겨 쓰는 것은 단위부터 다르다. Park §2.1의 저울 resolution 0.1 mg는 침지시험 장비에 대한 값이며 §2.2의 ADE 두께계 uncertainty가 아니다(https://doi.org/10.1143/JJAP.48.116505). Zhang의 3반복은 계측기 calibration uncertainty를 뜻하지 않는다(https://doi.org/10.26599/FRICT.2025.9441185). 그러므로 unknown uncertainty를 0으로 채우지 않는다.

## 6. (e) Held-out — 잘 맞는 실험보다 틀리기 쉬운 실험을 골라야 한다

### 6.1 공개 자료로 하는 반증 연습 (회고적, 독립 블라인드 아님)

[제안/계산] Zhang(2026)의 세 노즐 실험을 이용해 공간 변수를 숨긴 모델이 평균만으로 통과하는 상황을 구성한다. 이미 모두 열람한 자료이므로 **사전 은닉 검증이라고 부르지 않는다.** 45·105 mm 두 조건을 교정 집합으로 지정하고 165 mm를 회고적 평가 집합으로 지정한다. 입력 이력은 §3.1의 명목 Cu 300 mm, 15,000 Å 초기 Cu, 30 s 연마, platen 93 rpm/head 87 rpm, 동일 pad/slurry, accepted 원문의 q=300 mL/min. 0≤t<30 s에서 접촉 및 설정이 일정하다고 가정한다. 실제 pressure, 전환 ramp, nozzle 유량 실측 not found. 출처 https://www.sciopen.com/article_pdf/10.26599/FRICT.2025.9441185.pdf ; https://file.sciopen.com/sciopen_public/1972833331352965122.pdf .

비교 기준선은 평균적인 MRR과 NU를 출력하는 노즐 무시 모델이다. 순수 Preston scalar가 NU를 계산하지 못하므로 NU는 고정 평균을 출력하는 의도적으로 약한 대조모델로 별도 선언한다. 계산:

$$
\widehat r=(8844+7912)/2=8378\ {\rm \AA/min},\quad
\widehat D=418.90\ {\rm nm},\quad
\widehat{NU}=(3.74+3.09)/2=3.415\%.
$$

| 관측량 | holdout 예측 | 공개 보고 관측 | 예측−관측 오차 |
|---|---:|---:|---:|
| 평균 제거량 [nm] | 418.90 | 412.65 | +6.25 nm |
| 평균 MRR [nm/min] | 837.8 | 825.3 | +12.5 nm/min |
| WIWNU [%] | 3.415 | 12.4 | −8.985 percentage points |
| 연마 중 총량 [mL] | 150(명목) | 독립 적산 실측 not found | not found |
| raw thickness map 오차 [nm] | not found | not found | not found |

관측 MRR/NU 출처 최종 Fig.7(a): https://www.sciopen.com/article_pdf/10.26599/FRICT.2025.9441185.pdf#page=8 . 나머지는 직접 계산. 따라서 오차 한계가 예를 들어 평균 두께 10 nm이고 NU 2 percentage points라면 평균 지표만으로는 pass처럼 보이고 공동 지표는 fail이다. 이 두 한계는 결과를 이미 본 뒤에 설명을 위해 만든 가상 값이며 실제 합격 판정이 아니다. 불확도가 없는 공개 자료만으로 통계적인 pass/fail은 선언하지 않는다. 핵심은 평균 제거량의 작은 오차가 전체 공정 정확도를 보증하지 않는다는 것이다.

### 6.2 실제 독립 검증 H-critic: 교정에서 제외한 조건의 미래 시험

[제안] 대상 장비에서 이미 안전 승인을 받은 P,V,Q 수준만 사용하고 레시피 및 소재를 동결한다. 공개 자료의 압력 또는 유량을 그대로 생산 장비에 입력하지 않는다. 아래는 같은 총 nominal PV dose 및 유량 총량을 가지면서 상호작용과 이력을 검출하는 시험 설계이다. p0 [Pa], v0 [m/s], q0 [mL/min], t0 [s]는 공정 소유자가 교정 전에 지정한 검증 가능한 기준값. 실제 숫자와 장비 안전 포락선: not found. 비율 2, 1/2가 운전 포락선 밖이면 사전에 더 작은 α>1로 대체한다. 표는 α=2의 설계 예이며 문헌의 운전 한계가 아니다.

| arm | 0~t0/2 | t0/2~t0 | 별도 초기 조건 | 주로 반증할 가정 |
|---|---|---|---|---|
| A | p0,v0,q0 | p0,v0,q0 | 안정화 pad, 표준 노즐 | 기준선 |
| B | 2p0,v0/2,q0 | 동일 | A와 같은 pad 상태 | 동일 PV ⇒ 동일 D |
| C | p0,v0,q0/2 | p0,v0,3q0/2 | 동일 초기 tracer 및 온도 | 공급 단조/이력 |
| D | p0,v0,3q0/2 | p0,v0,q0/2 | C와 같은 초기 상태 | 순서를 무시할 수 있음 |
| E | p0,v0,q0 | 동일 | 다른 사전 지정 nozzle 위치 | 총 Q만으로 공급 표현 |
| F | p0,v0,q0 | 동일 | 사전 정의한 conditioning history 차이 | K 시간 불변 |

근거가 되는 실패 관측: https://doi.org/10.1149/1.1904923 ; https://doi.org/10.1143/JJAP.48.116505 ; https://doi.org/10.26599/FRICT.2025.9441185 ; https://doi.org/10.3390/ma17081817 . C/D의 두 유량은 순서만 바뀌며 총량 q0t0/60이다. A/B 역시 PV dose=p0v0t0 [Pa·m]로 같다. M1이 정적이면 C/D의 D 예측은

$$
\widehat D_C=\widehat D_D=10^9 K_\infty p_0v_0 {t_0\over2}
[f(q_0/2)+f(3q_0/2)].
$$

A/B는 10⁹K∞p0v0t0 f(q0)이다. A/E/F는 모델에 nozzle·pad 변수가 없다면 동일한 예측이다. 동적 후보의 경우 공급과 pad 상태를 시간순으로 전달해 비교하며 계수를 holdout으로 재적합하지 않는다. C/D의 차이가 0이라고 가정한 정적 모델의 반증이 목적이지 동적 모델이 항상 맞는다는 보증이 아니다.

실제 실험 전에는 0≤t<t0에서 지정한 piecewise history를 기록하고 각 step 경계에서 실측 F(t), encoder, q(t), T(t), conditioning/접촉 및 nozzle 위치를 동기화한다. 시작 전 초기 thickness map, slurry 상태, pad profile, 경계 mask를 동결한다. B/E/F를 독립 시험으로 쓰고 C/D는 전체 recipe 순서를 holdout으로 남긴다. 샘플 수는 교정 자료의 wafer-level 변동과 사전 동등성 마진을 바탕으로 정하며, pad 소모가 순서와 혼동되지 않도록 pad 상태별 block 및 가능하면 순서 교차를 사전에 계획한다. 동일 wafer의 좌표를 train/test로 나누는 것은 independent wafer 검증이 아니다. 실제 신규 실험 결과: not found.

### 6.3 오차 및 사전 허용치 — 무효과와 검출력 부족의 구분

[제안/정의] i는 독립 wafer, j는 사전 지정 공간점. hpre/post [nm], D_i [nm]는 면적 또는 계측점 가중 평균 제거량, B_i [mL]는 독립 적산기로 측정한 소비량.

$$
e_{D,i}=\widehat D_i-D_i\ [\mathrm{nm}],\quad
e_{B,i}=\widehat B_i-B_i\ [\mathrm{mL}],\quad
e_{NU,i}=\widehat{NU}_i-NU_i\ [\mathrm{pp}].
$$

$$
RMSE_D=\sqrt{\sum_{i=1}^{N_w}e_{D,i}^2/N_w},\quad
RMSE_{{map},i}=\sqrt{\sum_{j=1}^{N_i}w_j(\widehat D_{ij}-D_{ij})^2},\quad\sum_j w_j=1.
$$

Nw는 웨이퍼 수, Ni는 유효 공간점 수, wj는 무차원 면적 또는 사전 계측 가중. RMSE 단위 nm. 공간점만 많다고 wafer 반복수가 늘지는 않는다. NU를 계산한다면 한 가지 정의를 명시한다. 예: 동일가중 표본 s_D=√[Σ(D_j−Dbar)²/(N_i−1)], NU_D=100s_D/Dbar [%]; 평균이 0이면 undefined. 문헌이 다른 정의(두께 3 sigma 등)를 쓰면 동일 정의로 비교하거나 비교 불가로 기록한다. 이 선택은 제안이며 모든 논문의 NU 공식이 동일하다는 뜻이 아니다.

상호작용 반증용 paired contrast e_Δ=(D_B−D_A)−(Dhat_B−Dhat_A), C/D 및 A/E, A/F도 같은 정의를 사용한다. 목적별 등가 허용치 δ_D [nm], δ_NU [pp]를 사전에 정한다. 차이의 신뢰구간이 [−δ,+δ] 내부에 들어갈 때만 해당 비교가 실무적으로 동등하다고 판정한다. 신뢰구간이 0을 포함한다는 이유만으로 무효과라고 확정하지 않는다. 차이가 tolerance 바깥이라는 판정, 동등 판정, 불충분 판정을 구분한다. 측정과 예측의 결합 불확도는

$$
u_e^2=u_{\rm pred}^2+u_{\rm obs}^2-2\operatorname{cov}({\rm pred},{\rm obs}),\quad U_e=k u_e .
$$

JCGM 106:2012의 guard band 접근을 응용하여 공정 소유자의 허용치 T_D,T_B,T_NU 등을 결과 열람 전에 결정한다. 각 지표에 대해 |e|+U_e≤T면 pass, |e|−U_e>T면 fail, 그 사이 또는 필요한 계측정보가 없으면 inconclusive로 둔다. 이 3분 판정은 본 연구의 보수적 계약이며 JCGM에서 CMP에 직접 지정한 규격이 아니다. 공정 허용두께 및 비용 결정 단위에서 T를 배정하되 계측 불확도가 T보다 큰 경우 허용치를 사후로 늘리지 않는다. 근거: https://doi.org/10.59161/JCGM106-2012 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 보편 허용오차 수치: not found.

판정 전 동결할 항목: 모델 버전, 코드와 자료 hash, 계수 및 단위, 대상 레시피·웨이퍼 배치·초기 상태, 입력 기록, 좌표/edge mask, 평가 지표 및 분모, 허용오차/coverage/반복수, OOD 규칙 및 실험 종료 조건. 실패 후 수정한 모델의 재평가는 새로운 웨이퍼로 시행한다.

## 7. 이산시간 엔진에서 생길 추가 실패

[제안/계산] 평균 입력을 한 tick에 곱하는 shortcut을 경계한다.

$$
\overline{pv}=\bar p\,\bar v+\operatorname{cov}_t(p,v),\qquad
\overline{pvf(q)}\ne\bar p\,\bar v\,f(\bar q)
$$

일반적으로 두 번째 등호는 성립하지 않는다. 특히 앞의 C/D처럼 전환이 있는 레시피를 평균 q 한 값으로 저장하면 공급 이력 및 상태 상호작용을 소거한다. q에 대해 f가 오목하므로 p,v가 일정하고 동적 상태를 무시한 경우 Jensen 부등식으로 평균 f(q)≤f(평균 q)이다. 따라서 평균 유량 대입은 해당 조건에서 제거량을 과대평가할 수 있다. 비단조 공급 또는 열·압력의 상관이 있으면 이 오차의 방향도 보장되지 않는다. 이는 기존 보고서의 M1에 대한 수학적 도출이다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md .

엔진의 공장 이벤트 tick 길이를 CMP 물리 시간과 동일시하지 않는다. 상태 업데이트는 적어도 접촉·노즐·회전·conditioning이 변하는 시각마다 분리한다. 각 substep Δt에서 h_j(t+Δt)=h_j(t)−∫r_j dt, B(t+Δt)=B(t)+∫Q dt. h_j가 막 경계에 도달하면 잔여 시간의 모델을 전환하거나 미검증으로 중지한다. restore 시 h뿐 아니라 공급/열/pad 상태·장부·event phase까지 복원한다. 사용 목적은 현재 공통 엔진의 물리시간·상태 복원 구조에 맞춘 제안이며 실제 코드 수행 여부: not found.

반증 회귀 목록:

| 테스트 | 반드시 실패를 검출해야 하는 경우 |
|---|---|
| 동등 PV | 입력 곱은 같지만 독립 실험의 D 차이가 허용 마진을 초과 |
| 유량 방향 | 실측 감소 또는 평탄인데 모델이 강제 증가 |
| 동일 총량, 역순 | 동적 교정 범위에서 C/D의 두께 차이를 놓침 |
| nozzle / pad | 같은 P,V,Q,t에서 다른 실제 공간·시간 응답 |
| 상태 복원 | 같은 입력으로 이어서 실행했는데 pad/가용도/온도/장부가 다름 |
| 공간 평균 | 평균 D의 오차는 작으나 국소 두께·NU 오차가 허용치를 초과 |
| 자료 품질 | 미확인 실제 압력, geometry, uncertainty가 있는데 VALIDATED라고 표시 |
| 층 경계 | 다음 소재의 계수가 없는데 기존 K로 남은 시간 계속 적분 |

회귀 관계는 위 수식·반례 기반의 구현 검증 제안이다. 물리 상태가 유효한 조건에서만 r≥0를 사용하며 식의 양수 clipping을 검증된 반응 모델 대신 쓰지 않는다. 포락선은 독립적인 min/max의 직육면체가 아니라 실제 시험한 레시피와 상태의 결합 범위로 관리한다. 상태는 VALIDATED / CALIBRATED_ONLY / INCONCLUSIVE / OUT_OF_DOMAIN 등으로 구별한다(이름은 제안).

## 8. 결손 및 연구상 결정

- 기존 일반 보고서를 실제 읽고 그 내용의 반복을 피했다. 일부 기초식·기존 문헌은 반증 대상을 명시하기 위해 제한적으로 재사용했다.
- 신규 primary PDF는 Park, Mueller, Lawing, Stine, Zhang의 최종 및 accepted 판을 열었다. Park Fig.7 스크린샷 확인 성공. 나머지 해당 PDF의 스크린샷 호출은 cache miss로 실패한 경우가 있어, 그 자료의 그림 수치를 직접 정밀 판독하지 않았다. Zhang의 표 값은 본문에 명시된 수치이다.
- Lee, Zhao, Scarfo, Ozbek, Jeong, Vasilev 등은 원문 검색 색인, 공개 부분, 원문 재게시본 및 학술 서지를 이용했다. 일부 페이지 직접 열기는 403/429/CAPTCHA/cache miss였으며 전문을 전부 읽었다고 주장하지 않는다. 접근 범위를 각 절에 표시했다.
- 공개 raw pre/post 2D thickness maps + 교차 P×Q sweep + 실측 time history + 계측 불확도: not found. 별도 출처에서 하중, 유량, 노즐 변동에 대한 데이터는 있으나 서로 다른 장비·막에서 얻은 점들을 단일 factorial처럼 합치지 않았다.
- 독립적인 보편 K∞, q50, pad wear/conditioning coefficient, thermal/slurry coefficient, 검증된 범용 안전 운전범위: not found.
- 독립된 제3자 블라인드 반복 실험, 논문 철회/동일 조건 다기관 재현 실패의 직접 근거: not found. 장치·레시피 전이 반례는 확인했다.
- 실제 TAKT CMP adapter의 실행 및 미래 H-critic 결과: not found. 모델 C0–C3, 상대 입력 이력과 3분 판정 계약, 회고적 holdout 분할, 가상의 허용치 예시는 연구상 임의 선택이며 현장 승인이나 검증을 대신하지 않는다.
- 일반 보고서와의 차이는 단순히 모델을 확장한다는 것이 아니라 **물리모델을 기각할 수 있는 시험을 먼저 고정하고, 부족한 자료에 대해서는 합격 주장을 보류**하는 데 있다.

## 9. 최종 권고 대응표 — 이 시각이 우리 사례에서 바꾸는 것

| 변경 ID | 우리 사례에 대한 변경 | 출처 URL (전체) |
|---|---|---|
| S111-C01 | 단조 포화 함수를 기본 물리법칙이 아니라 기각 가능한 가설로 낮춘다. 무효과·감소 및 균일도 별도 시험 | https://doi.org/10.1143/JJAP.48.116505 ; https://doi.org/10.1149/2.0201711jss ; https://doi.org/10.1149/1.1758818 |
| S111-C02 | nominal load와 signed fluid load를 분리, 모사 디스크→실제 wafer의 접촉 모델 무검증 전이 금지 | https://doi.org/10.1149/1.1904923 ; https://doi.org/10.1016/j.triboint.2016.09.019 |
| S111-C03 | rpm·표면속도·유체속도를 분리하고 tracer 계측의 실패 구간 명시 | https://doi.org/10.1149/1.3223562 |
| S111-C04 | pad_id, conditioning history 및 wear 상태를 독립 관리; 높이만의 모델도 반증 후보 | https://www.electrochem.org/dl/ma/201/pdfs/0376.pdf ; https://doi.org/10.1016/j.mee.2013.04.027 ; https://doi.org/10.3390/ma17081817 |
| S111-C05 | 같은 총 공급량에서도 nozzle 위치에 따른 평균 제거·NU가 다름. mL 적분과 공급 가용도를 분리 | https://doi.org/10.26599/FRICT.2025.9441185 ; https://file.sciopen.com/sciopen_public/1972833331352965122.pdf |
| S111-C06 | 평균 압력 또는 독립 존이 공간 map을 보증하지 않는다. 링·존 교차 전달을 별도 시험 | https://doi.org/10.7736/JKSPE.025.132 ; https://jkspe.or.kr/journal/view.php?number=7255 |
| S111-C07 | blanket→patterned wafer의 물리 검증 별도; CAD에서 유효 패턴밀도 및 길이척도 자동 가정 금지 | https://boning.mit.edu/wp-content/uploads/2022/11/PMIC97.stine-1.pdf ; https://dspace.mit.edu/entities/publication/2c26b2d1-ecc2-43ec-8cf6-78335076c511 |
| S111-C08 | raw map과 선 프로파일·CFD·dye 사진 구분. 계측 불확도 결손시 정량 합격 보류 | https://doi.org/10.26599/FRICT.2025.9441185 ; https://doi.org/10.1149/1.1904923 ; https://doi.org/10.59161/JCGM106-2012 |
| S111-C09 | 평균 두께만으로 합격 금지. PV 등가, 유량 역순, 노즐, pad 차이를 사전 등록한 새 wafer holdout으로 평가 | https://doi.org/10.1143/JJAP.48.116505 ; https://doi.org/10.26599/FRICT.2025.9441185 ; https://doi.org/10.3390/ma17081817 ; https://doi.org/10.59161/JCGM106-2012 |
