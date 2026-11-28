---
id: M114-webgpt-practice
question_id: M114
domain: manufacturing-processes
source: webgpt-practice
title: 사출 성형의 냉각 시간과 잔류 변형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — INJECTION_MOLDING 행의 공정 모델·실측 연결 한계
---
# M114 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M114 현장 실무·표준·벤더 조사 — 사출성형품의 냉각 제한 취출시간

조사일: 2026-11-29. 딥리서치 미사용. 일반 웹 검색으로 금형 부품 공급사, 수지 제조사, CAE 문서, EUROMAP/OPC Foundation, ISO/IEC, 계측기 공급사, 산업 연계 실험 및 공개 데이터 저장소를 조사했다.

선행 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M114/webgpt.md (master, 읽은 blob bcf2832a73078d463a79e21ed21619a52b31419a). 선행 보고서의 BASF 평판 해석, NRC 계면계수 실험, PP/ABS 뒤틀림 논문, 일반 수치해석 및 검증 논의를 반복하는 대신, 아래에서는 **제품 설계·사이클 견적·현장 셋업·설비 연동·품질 판정의 차이**를 중심으로 새로운 출처를 채택한다.

## 0. 요약 및 채택 판정

**권고: 하나의 냉각 타이머가 아니라 (1) 구역별 열상태, (2) 재료 등급 및 온도 기준, (3) 안전한 취출 가능성, (4) 품질 판정, (5) 실제 설비 이벤트를 각각 보존한다.** 얇고 균일한 벽에는 두께 방향 전도 해석해를 사용하되, 양면 냉각이 다르거나 두꺼운 보스·리브·러너·접촉 변화가 있는 부품에는 경계조건이 독립적인 소형 열회로로 전환한다. 실제 물·전력 계측은 열회로와 공정 장부를 연결한다.

이 결론은 현장 공급사 MISUMI의 평균 온도 기반 견적식(2009), TORAY의 중심 온도 및 두꺼운 부품의 국소 기준(연도 미표기), Autodesk Moldflow의 결과별 상이한 판정 정의, EUROMAP의 설비 데이터 계약을 종합한 **우리 시스템 설계 권고**이다. 근거:
- https://www.misumi-techcentral.com/tt/en/mold/2009/11/019-molding-cycle-and-cooling-time.html
- https://www.plastics.toray/technical/amilan/tec_012.html
- https://help.autodesk.com/cloudhelp/2019/ENU/MoldflowComm-Results/files/GUID-9512F3FC-2BFA-4476-BFAB-AAE963D45691.htm
- https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Result-time-to-reach-ejection-temperature.html
- https://reference.opcfoundation.org/specs/OPC-40082-1/10

| 구분 | 판단 | 현장 적용 |
|---|---|---|
| 확립된 물리 | 채택 | 전도, 열수지, 경계가 고정된 평판의 시간-두께 제곱 관계 |
| 공통 실무/벤더 관행 | 조건부 채택 | 등급별 공정 온도, 국소 고화율, 사출·보압·냉각 타이머, 계측 회로 |
| 표준 | 적용 범위 내 채택 | 물성 시험, 계측기 규격, 설비 통신, 제품 도면 공차 및 안전 |
| 벤더 디폴트 | 초기 추정에 한정 | HTC·재료 대체값·자동 종료 조건은 실측값이나 보편 합격 기준이 아님 |
| 미확립/논쟁적 | 일반화 금지 | 일정 HTC, 모든 국소 영역의 고화가 필요하다는 주장과 반대로 일부만 고화해도 안전하다는 주장 모두 제품별 검증 필요 |
| 독립 정확도 | 미검증 | 아래의 보류 시험은 설계안이다. 시행 결과 not found |

가정: 일반 열가소성 수지 사출성형, 다수 캐비티 또는 단일 캐비티, 기계 또는 사람이 금형에서 제품을 꺼내는 공정. 반응 사출, 열경화, 발포, 가스 보조, 수지 유동의 상세 해석 및 금형 안전 설계는 별도 영역이다. 구체적인 제품의 도면·로트·금형·요구 공차가 없으므로 본문의 제안 수치로 안전한 실제 취출을 보증하지 않는다. 모든 출처의 사용 범위를 표기하며, 표준 공개 범위는 전문 열람과 구분한다.

## 1. (a) 현장에서 실제 무엇을 냉각시간이라고 부르는가

### 1.1 시간 원점의 불일치

이 문제는 단순한 용어 차이가 아니라 시뮬레이터의 계산 오류를 유발한다. 아래의 정의들은 **같은 수치 필드로 합칠 수 없다.**

| 자료/작성 기관 | 냉각시간의 정의 또는 결과 | 출처 |
|---|---|---|
| EUROMAP 60.1 v3.0(2013), p.8 Table 1 각주 3 | 보압 종료부터 형판 개방 시작까지. 기계 에너지 등급 측정용 시험 사이클 | https://www.euromap.org/media/recommendations/60/2013/EU_60.1_Jan_2013.pdf |
| LANXESS, Processing data for the injection molder, §3.5 pp.26–28 | 보압 시작부터 탈형까지의 시간. 도표는 계산된 평판 냉각시간 | https://techcenter.lanxess.com/scp/emea/en/docguard/LXS-SCP-006EN_-_Processing_data_for_the_injection_molder.pdf?docId=62381 |
| Autodesk, Inventor glossary 2026 | net cooling은 holding 종료부터, gross cooling은 velocity 단계 종료부터 | https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-Help/files/GUID-63A5DCE8-2B43-494F-8F56-7A7CBBAD41FC.htm |
| Autodesk Moldflow Fill+Pack, 2019 도움말 | 충전 시작 기준의 취출온도 도달시간; 설정 사이클 내 미도달이면 외삽된 예측도 표시 | https://help.autodesk.com/cloudhelp/2019/ENU/MoldflowComm-Results/files/GUID-9512F3FC-2BFA-4476-BFAB-AAE963D45691.htm |
| Autodesk Moldflow Cool, 2017 도움말 | 사이클 시작에 용융 수지가 즉시 가득 찼다고 가정한 결과 | https://help.autodesk.com/cloudhelp/2017/ENU/MoldflowInsight/files/GUID-34915C5B-CBDC-4BB4-B976-A8C940BB312A.htm |
| MISUMI(2009), 금형 견적 | 사출(보압 포함), 냉각, 제거, 개폐 시간을 합산하는 사이클 견적 | https://www.misumi-techcentral.com/tt/en/mold/2009/11/019-molding-cycle-and-cooling-time.html |

EUROMAP 60.1의 시험에서는 일반 기계에 5 s 보압과 최소 냉각시간 $2+0.2d$ s, 빠른 기계에 0.5 s 보압과 최소 0.5 s 냉각시간을 적용한다. 여기서 $d$는 제품 두께가 아니라 **스크루 직경(mm)** 이다. 에너지 등급 시험을 위한 조건이고 제품의 냉각 물리식이 아니다. 같은 페이지에는 동작 중첩 가능성도 명시되어 있다. 출처: EUROMAP Technical Commission(2013), §4.5 Table 1 p.8 (PDF 해당 페이지 화면 확인), https://www.euromap.org/media/recommendations/60/2013/EU_60.1_Jan_2013.pdf .

[구현 계약] 충전 시작 $t_0$, 구역별 용융수지 도착 $t_{a,j}$, 충전/속도 단계 종료 $t_f$, 보압 종료 $t_p$, 개방 시작 $t_o$, 실제 취출 $t_e$, 후속 측정 $t_m$을 공통 절대 물리시간(s)으로 기록한다.

$$
t_{\rm net}=t_o-t_p,\quad t_{\rm gross}=t_o-t_f,\quad
t_{{\rm thermal},j}=t-t_{a,j}.
$$

실제 기계 타이머 매핑에는 해당 모델·펌웨어·레시피의 시작/종료 이벤트를 등록한다. 물리 적분은 보압 중에도 계속하고, 냉각 타이머를 열적 초기조건으로 다시 시작하지 않는다. 장비 사이클은 연속 두 사이클의 동일 이벤트 사이의 시간 $t_{\rm cyc}=t_{0,n+1}-t_{0,n}$, s/cycle로 정의한다. 병행 가소화 또는 로봇 동작을 중복 합산하지 않는다. 예를 들어 보압과 열조건, 병행 작업이 모두 선행조건이면 각각의 종료시각 중 가장 늦은 것이 다음 이벤트의 시작을 제한한다. 이는 EUROMAP 및 벤더의 시간 정의를 이용한 스케줄러 설계안이다.

### 1.2 벽 두께·온도·물성·제품 결과의 측정 계약

| 항목 | 단위 | 현장 수집 및 본 시스템의 권고 | 근거 |
|---|---|---|---|
| 구역 전체 두께 $s_j$ | mm | 금형 CAD의 상대 성형면과 성형품 CAD를 비교하고, 절단한 대표 제품의 실제 두께를 교정된 접촉식/광학식 치수 계측기로 확인. 보스, 리브 뿌리, 모서리, 러너의 국소 두께와 구역 면적을 따로 기록. 검사 후 수축된 두께를 금형 캐비티 두께와 혼동하지 않음 | ISO 20457:2026 공개 범위 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/09/03/90304.html?browse=tc ; TORAY https://www.plastics.toray/technical/amilan/tec_012.html |
| $\alpha,k,\rho,c_p$ | m²/s, W/(m·K), kg/m³, J/(kg·K) | 로트·수분·충전재·배향·온도·압력·측정법과 원래 물성 시험 성적서를 함께 등록. 문헌의 수지군 평균은 견적 전용 | ISO 22007-1:2024 https://www.iso.org/standard/85974.html ; ISO 22007-2:2022 https://www.iso.org/standard/81836.html |
| 용융수지 초기 온도 $T_0$ | °C | 장비 실린더/노즐 설정과 측정 위치에서의 실제 용융 온도를 분리. 보압 중 계속 들어오는 수지를 고려하는 모드와 무시하는 모드를 구분 | Autodesk material dialog https://help.autodesk.com/cloudhelp/2024/ENU/MoldflowInsight-CLC-Materials/files/materials-for-inj-molding/part-materials/thermoplastics-materials/MoldflowInsight_CLC_Materials_materials_for_inj_molding_part_materials_thermoplastics_materials_Thermoplastics_Material_dialog_1_html.html |
| 양쪽 금형 벽 $T_{w,+},T_{w,-}$ | °C | 코어·캐비티별 계측 위치와 매설 깊이. 금속 매설 열전대, 직접 접촉 센서, 수온을 구별 | Kistler 6192B https://www.kistler.com/INT/en/cp/temperature-sensors-for-injection-molding-6192b/P0000433 ; https://www.kistler.com/EN/sensors-for-monitoring-of-the-injection-molding-process/sensors-for-monitoring-of-the-injection-molding-process/C00000060 |
| 수지-금형 접촉 온도/압력 | °C, Pa | 동위치 압력·온도 센서; 금형 내 위치와 신호 지연 기록. 이 온도를 수지 중심온도라고 기록하지 않음 | Kistler 6190C https://www.kistler.com/US/en/cp/cavity-pressure-and-temperature-sensors-6190c/P0000432 |
| 취출 표면온도 | °C | 동일한 개방/취출 후 지연, 동일 ROI, 방사율 설정의 IR 이미지. 중심과 평균을 대신하지 않음 | Papadakis et al.(2020), §3.2.1 https://www.mdpi.com/2504-4494/4/4/100 |
| 기계적 취출 | N, mm, pass/fail | 이젝터 힘, 스트로크, 파손, 핀 자국, 걸림, 잔류변형을 별도 판정. 힘은 직접 또는 기계/금형에 설치한 센서에서 측정하되 기구 마찰 포함 여부를 명시 | Kistler mold monitoring https://www.kistler.com/TR/en/predictive-maintenance-and-mold-monitoring-in-injection-molding/C00000573 ; TORAY https://www.plastics.toray/technical/amilan/tec_012.html |
| 후속 품질 | mm, °, kg | 도면 기준, 정렬 방식, 지그 구속, 측정 시각 및 조건화 환경을 고정. 수축과 뒤틀림, 최대 편차를 별도 기록 | ISO 20457:2026 https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A20457%3Aed-2%3Av1%3Aen ; ISO 291:2008 https://www.iso.org/standard/50572.html ; Hopmann et al.(2024) https://doi.org/10.1002/mawe.202300142 |

ISO 22007-1(2024)는 물성 측정 방법의 선택을 설명하고, ISO 22007-2(2022)는 transient plane heat source(hot disc) 시험에 관한 표준이다. 후자의 공개 범위는 $\alpha=5\times10^{-8}$~$10^{-4}$ m²/s 사이, $k=0.010$~500 W/(m·K) 사이 및 대략 50~1000 K 사이를 대상으로 한다(엄밀히는 공개 초록의 열린 부등호). 균질·등방 또는 단축 이방성 시험의 조건을 따져야 한다. **이는 시험법의 적용 범위이지 수지 물성의 권장 범위가 아니다.** https://www.iso.org/standard/81836.html

열전대: IEC 60584-1:2013은 문자 종류별 열기전력과 허용차의 기준을 규정한다. K/J 종류의 Class 1 허용차는 해당 온도 범위에서 $\max(1.5,0.004|T_{\rm ^\circ C}|)$ °C라는 제조사 표가 공개되어 있다. K는 −40~1000°C, J는 −40~750°C의 Class 1 표를 사용한다. 단, 이것은 새 열전대의 규격 허용차이지 설치된 센서·증폭기·냉접점·응답 지연·열구배를 모두 포함한 불확도가 아니다. 근거: IEC https://webstore.iec.ch/en/publication/2521 ; GHI 제조사 허용차 표 https://ghi-gmbh.de/en/Technology/Thermocouple-types/ .

Kistler 6192B/6193B의 제조사 사양은 K형 접촉 온도 센서 0~450°C, 6190C 복합 센서는 0~200°C 및 0~2000 bar이다. 실제 허용 측정 범위와 센서 형식을 레시피마다 확인해야 한다. 6190C 범위만으로 240°C의 벌크 용융 수지를 정확히 계측한다고 가정할 수 없다. 설치 시스템의 응답시간 및 교정 불확도: 이 제품 소개 페이지에서는 not found. 출처: https://www.kistler.com/INT/en/cp/temperature-sensors-for-injection-molding-6192b/P0000433 ; https://www.kistler.com/KR/en/cp/temperature-sensors-for-injection-molding-6193b/P0000434 ; https://www.kistler.com/US/en/cp/cavity-pressure-and-temperature-sensors-6190c/P0000432 .

## 2. (b) 실제 공급사와 CAE가 사용하는 축약식 및 종료 규칙

### 2.1 MISUMI의 평균식과 TORAY의 중심식

MISUMI(2009), Technical Tutorial #019, 원전으로 三谷景造(Keizo Mitani), 『射出成形金型』, Sigma Publications(1997)을 인용한다. 평판의 평균 온도 기준 견적식:

$$
t_{\rm avg}=\frac{s^2}{\pi^2\alpha}
\ln\left[\frac{8}{\pi^2}\frac{T_0-T_w}{T_e-T_w}\right].
$$

TORAY AMILAN 기술정보, Formula 20 및 Table 6.1은 중심 온도를 이용한다. 같은 고정 경계의 전도식에서 얻는 중심 첫 항은

$$
t_{\rm center}=\frac{s^2}{\pi^2\alpha}
\ln\left[\frac{4}{\pi}\frac{T_0-T_w}{T_e-T_w}\right].
$$

평판 전도에 관한 이 두 식은 관측량이 다르다. 전체 두께 $s$가 mm이면 $\alpha$는 mm²/s; m이면 m²/s로 통일. $T_0$ 초기 수지 온도, $T_w$ 금형 표면온도, $T_e$ 지정된 취출온도(평균식이면 평균 기준, 중심식이면 중심 기준). 모든 시간은 s. $T_w<T_e<T_0$, 균일 초기 상태·양면 동일 일정 온도·물성 일정·측면 영향 무시라는 가정 하에서 적용. 초기 시간이 짧아 로그식의 첫 항 근사가 불충분하면 전체 급수 또는 열회로를 사용한다.

출처: MISUMI https://www.misumi-techcentral.com/tt/en/mold/2009/11/019-molding-cycle-and-cooling-time.html ; TORAY https://www.plastics.toray/technical/amilan/tec_012.html ; 일반 해석식은 선행 M114 보고서 §2 참고 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M114/webgpt.md .

같은 숫자의 $T_e$를 사용하면 중심식과 평균식의 차이는 본 보고서의 대수 유도에 따라

$$
t_{\rm center}-t_{\rm avg}=\frac{s^2}{\pi^2\alpha}\ln\frac{\pi}{2}.
$$

이는 서로 다른 온도 관측량의 차이이며 공정에서 고정적으로 더해야 할 여유시간이 아니다. 예를 들어 $s=3$ mm, $\alpha=0.075$ mm²/s이면 이 차이는 약 5.49 s이다(가정 예제). 1 mm의 두께 오차도 두께 제곱에 의해 커질 수 있으므로 부품의 면적 평균 두께만 저장하지 않는다.

### 2.2 두꺼운 부분: 중앙이 뜨겁지만 취출하는 실제 설계 관행

TORAY는 일반 부품에 최대 두께의 평판 중심식을 쓰되, 3 mm 초과의 경우에는 제품 표면에서 일정 깊이의 온도 도달시간으로 견적하는 방식을 소개한다. 이때 이젝터 위치 및 형상이 중요하다고 명시한다. 따라서 중앙 온도를 기준으로 삼는 것은 보수적 열 기준일 수 있으나, 언제나 실제 취출시간을 정확히 예측하는 것은 아니다. 반대로 국소 표층이 굳었다고 안전을 보장할 수도 없다.

특히 TORAY 연습문제 3은 CM1017(PA6), 직경 60 mm, 두께 6 mm 원판, 용융 250°C, 금형 70°C에 대해 표면 아래 1.5 mm 위치 기준 냉각 견적 13.4 s, 그때 중심 약 237°C, 중심 185°C 도달 33.6 s를 제시한다. Figure 6.1, 6.2 및 Exercise 3 참조. **계산 도표의 예제이며 실제 온도 센서 측정이 아니다.** https://www.plastics.toray/technical/amilan/tec_012.html

이 예제로 재현 가능한 계산(본 보고서 유도): $s=6$ mm, $\alpha=0.075$ mm²/s일 때 중심 첫 모드는 $t_{\rm center}=36/(0.075\pi^2)\ln[(4/\pi)180/115]\approx33.6$ s. 13.4 s의 중심은 첫 모드만 쓰면 약 244°C, 두 번째 모드까지 포함하면 약 238°C로 업체 예제에 가깝다. 초기 시간에 첫 모드 하나만으로 국소 온도나 고화 깊이를 계산하기 곤란함을 보여준다. 업체의 표층 13.4 s 판정을 재현하는 정확한 임계/도표 계산 절차 및 실험 오차: not found. 13.4 s를 그대로 안전 취출시간으로 채택하지 않는다.

LANXESS의 수지 가공 가이드 §3.5, Fig.17–18(계산 도표)은 비강화 PA6, GF30 PA6 및 GF30 PBT를 분리한다. 예를 들어 PA6 GF30의 금형/수지 온도 조합은 80/260, 100/270, 120/280°C이고 비강화 PA6은 70/240, 80/255, 90/270°C, GF30 PBT는 80/250, 90/260, 100/270°C이다. 모두 문서 도표 조건이지 보편적인 생산 허용창이 아니다. 도표 화면 재열람은 캐시 오류가 발생했으므로 본문의 추출된 라벨만 사용했으며 시간값을 임의 판독하지 않았다. 출처: https://techcenter.lanxess.com/scp/emea/en/docguard/LXS-SCP-006EN_-_Processing_data_for_the_injection_molder.pdf?docId=62381 .

### 2.3 상용 CAE의 자동 냉각과 국소 취출온도 결과는 동일하지 않다

| 구분 | 벤더 문서에서의 판정 | 우리 시스템에 필요한 구분 |
|---|---|---|
| Cool 해석 | 초기 캐비티가 용융수지로 즉시 충전됐다고 가정. 벽온도 및 국소 형상으로 hot spot 평가 | 초기조건의 종류: instant_fill |
| Fill+Pack 해석 | 보압 중 유입 및 열 이력을 고려; 국소 두께 전체에 취출온도 도달하는 결과(해석 기술별 표현 차이) | 초기조건의 종류: fill_pack_history |
| Flow 자동 냉각 | Autodesk Support가 설명하는 특정 판정은 사용자 지정 국소 두께 고화율 X를 넘는 구역이 전체 체적의 80% 초과일 때 종료 | 자동 목표와 최대 국소 도달시간 분리 |
| Cool 자동 냉각 | Midplane/Dual Domain의 요소별 기준, 3D의 전체 체적 기준 등 방식에 따라 다름 | mode 및 solver_version 별도 보존 |
| Frozen layer percentage at ejection | Transition temperature $T_{\rm trans}$ 아래의 두께 비율로 표시하는 별도 결과 | $T_e$ 기준 비율과 혼용 금지 |

출처: Autodesk Support, 2023-10-08 https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Considerations-regarding-the-Time-To-Reach-Ejection-Temperature-result-with-Autodesk-Simulation-Moldflow.html ; Autodesk Support, 2025-12-08 https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Result-time-to-reach-ejection-temperature.html ; 2026-07-09 지원 문서 https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Moldflow-Part-not-fully-frozen-when-automatic-cooling-time-ejection-criteria-set-to-100.html ; 2027 Cool dialog https://help.autodesk.com/cloudhelp/2027/ENU/MoldflowInsight-CLC-Analyses/files/analysis-sequences/Cool-analysis-products/Cool-analysis-for-part/MoldflowInsight_CLC_Analyses_analysis_sequences_Cool_analysis_products_Cool_analysis_for_part_Target_Part_Ejection_Criteria_html.html ; 2024 Frozen layer 결과 https://help.autodesk.com/cloudhelp/2024/ENU/MoldflowComm-CLC-Results/files/Fill-or-flow-results/MFLO-FRZN-LYR-PERCENT-EJCN-CPT.html .

일부 Autodesk Support URL은 직접 열 때 읽을 수 있는 본문이 0줄이었고 검색 색인에 노출된 공식 본문과 직접 열람 가능한 도움말을 대조했다. 현재 모든 버전 및 모든 해석 기술에 80%가 공통 적용된다고 해석하지 않는다. **80%는 위 특정 Flow 자동 알고리즘의 고정값으로 보고된 것이며 ISO 규격 또는 보편 취출 기준이 아니다.** 부피가 작지만 기능적으로 중요한 두꺼운 부분이 제외될 수 있다는 점이 이번 조사에서의 핵심이다.

[설계 제안] 구역 $j$의 체적 $V_j$ (m³), 두께 $s_j$ (m), 두께 좌표 $z$ (m)에서 아래의 독립적 지표를 계산한다.

$$
f_j(t;T_*)=\frac{1}{s_j}\int_0^{s_j}{\bf1}[T_j(z,t)\le T_*]\,dz,
\quad
F_X(t;T_*)=\frac{\sum_j V_j{\bf1}[f_j(t;T_*)>X]}{\sum_j V_j}.
$$

$f_j$는 무차원 국소 두께 비율, $F_X$는 무차원 전체 체적 가중 구역 비율, $X$는 사용자 설정 비율(0~1; 벤더 조건의 엄밀한 경계 및 100% 처리 방식은 실제 구현 문서/실행으로 별도 확인). $T_*$는 $T_e$ 또는 $T_{\rm trans}$ 중 명시된 하나. 단면적이 달라지는 복잡 형상에서는 해당 요소의 셀 체적 기준으로 계산한다. 전체 실제 고화 체적비 $F_{\rm vol}=\sum_j V_j f_j/\sum_j V_j$는 $F_X$와 다른 양이다. 이 정의는 상용 결과의 의미를 설명하기 위한 우리 쪽 수학적 모델이지 벤더 소스 코드와 일치한다고 주장하지 않는다.

예를 들어 큰 평판 85 vol%가 국소 기준을 통과하고 보스/이젝터 주변 15 vol%가 통과하지 않으면 $F_X=0.85$. 80% 계열 자동 종료는 통과할 수 있으나 이젝터 위치가 보스라면 제품 기준은 아직 통과하지 않았을 수 있다(가상 예). 따라서 우리 엔진의 기본은 모든 필수 구역의 개별 기준 및 실제 취출 가능 조건을 확인한다. 부품별 검증 없이 용량 가중 80%를 안전 게이트로 채택하지 않는다.

### 2.4 열회로 승격과 양면 비대칭 냉각

실제 금형 CAE가 단계별 및 위치별 HTC를 지원하는 것은 단일 경계계수가 만능이 아님을 뜻한다. Autodesk 2017 HTC Settings/Profile은 충전·보압·접촉 해제 및 코어/캐비티, 시간별 프로필을 설정할 수 있다. https://help.autodesk.com/cloudhelp/2017/ENU/MoldflowInsight/files/GUID-937B5084-4A2D-4DB9-A890-52D294F11A94.htm ; https://help.autodesk.com/cloudhelp/2017/ENU/MoldflowInsight/files/GUID-B23C0926-1D27-4153-89BB-AB9C07FF6193.htm .

[설계 유도] 각 구역에서 두께 방향 제어체적 $i$에 열용량 $C_i=\rho_i c_{p,i}V_i$ (J/K)를 두고, 인접 셀 간 $G_{il}$ (W/K)를 사용한다.

$$
C_i\frac{T_i^{n+1}-T_i^n}{\Delta t}
=\sum_l G_{il}(T_l^{n+1}-T_i^{n+1})
+\sum_{b\in\{+,-\}}G_{ib}(T_{w,b}^{n+1}-T_i^{n+1}) .
$$

$\rho$ kg/m³, $c_p$ J/(kg·K), $V_i$ m³, $\Delta t$ s, $T$ °C 또는 K. 서로 다른 재료의 반셀 간 전도 conductance는 $G_{il}=A_{il}/(\ell_i/k_i+\ell_l/k_l)$, $A$ m², $\ell$ m, $k$ W/(m·K). 표면 인접 셀은 $G_{ib}=A_b/(\ell_i/k_i+1/h_b)$, $h_b$ W/(m²·K)로 놓는다. 금형 표면 온도가 아니라 냉각 유체 온도를 입력할 경우 금형 및 냉각관 열저항과 축열 상태를 별도 노드로 추가해야 한다. 유효 접촉계수에 금형 또는 유체 열저항을 이미 포함했다면 다시 더하지 않는다.

중심에서 표면으로의 전도와 금형 내 냉각이 지배적이라는 구조는 TORAY와 Autodesk 가이드에 근거한다. 위 이산식은 보존형 열수지의 구현 제안이다. https://www.plastics.toray/technical/amilan/tec_012.html ; https://help.autodesk.com/cloudhelp/2019/ENU/MoldflowComm-Modelprep/files/GUID-D834CEC1-E1A5-498A-8D13-7045F2A079D2.htm .

평판과 두꺼운 부분이 연결된 곳은 구역별 최대 두께 식을 나열하는 것만으로 열 유출 경로가 해결되지 않는다. 보스/핀 주변, 코어의 단부, 좁은 강재 경로, 러너는 별도의 노드 연결 또는 2D/3D CAE 결과로 승격한다. Autodesk의 견적 가이드에서는 최대 벽 두께의 제곱과 최대 러너 직경의 1.6승을 이용한 관계를 소개한다. 러너의 경험적 지수를 평판의 물리 지수와 혼합하지 않으며 보정된 비례상수가 없으면 절대 시간식으로 사용하지 않는다. 출처: https://help.autodesk.com/cloudhelp/2019/ENU/MoldflowComm-Modelprep/files/GUID-2EF9ABA6-392E-412E-8EBC-2C9FCAE10226.htm .

결정성 수지는 상변화 열이 중요하면 엔탈피 상태를 추가한다. $H$ (J/kg), $\dot H_i = \sum_lG_{il}(T_l-T_i)/m_i+\sum_bG_{ib}(T_{w,b}-T_i)/m_i$; $m_i=\rho_i V_i$ kg, $T(H)$는 독립 측정 물성에서 얻는다. 냉각 중 결정화 정도가 이력에 의존하면 평형 $H(T)$만으로 충분한지 따로 검증해야 한다. 현장 계측과의 관련성은 Chen et al.(2023), Applied Sciences 13(17), 9884, https://doi.org/10.3390/app13179884 및 ISO 22007-1:2024 https://www.iso.org/standard/85974.html 참조. 모든 냉각속도에 유효한 결정화 모델 계수: not found.

## 3. (c) 공개 계수·실제 사용 숫자·운전 범위

### 3.1 수지군/등급별 물성의 증거 수준

MISUMI Technical Tutorial #135 (2012-12-21, Mitani 1997 인용) Table 1의 범위를 재정리했다. 단위는 mm²/s이고 독립 측정 온도가 아니라 **표에 명시된 캐비티 표면온도**를 인덱스로 사용한 값이다.

| 재료 | 캐비티 표면온도(°C) | 표의 최소~최대 $\alpha$ (mm²/s) | 50°C 값 |
|---|---:|---:|---:|
| PS | 30–80 | 0.0755–0.0851 | 0.0813 |
| ABS | 30–70 | 0.0818–0.0835 | 0.0827 |
| PP | 30–80 | 0.0611–0.0664 | 0.0643 |
| PMMA | 30–80 | 0.0686–0.0766 | 0.0734 |
| PA66 | 30–80 | 0.0860–0.0885 | 0.0875 |
| POM | 30–80 | 0.0571–0.0762 | 0.0685 |
| PC | 30–80 | 0.1074–0.1096 | 0.1083 |

출처(원표 Table 1, 직접 열람): https://www.misumi-techcentral.com/tt/en/mold/2012/12/135-thermal-diffusion-coefficient-of-major-plastics.html . ABS 80°C는 공란. 수지 등급·시편 상태·시험 방법·독립 계측 불확도: not found. 따라서 family_estimate로 표시하고 실험적으로 확보한 $\alpha(T)$와 분리한다.

TORAY AMILAN의 Table 6.1/6.2는 다른 추정 자료를 제공한다.

| 재료/등급 | $\alpha$ (mm²/s) | 견적 기준 온도(°C) |
|---|---:|---:|
| PA6 CM1017 | 0.075 | 185 (중심 냉각온도) |
| PA66 CM3001-N | 0.060 | 182 (중심 냉각온도) |
| PS | 0.077 | 87 |
| ABS | 0.075 | 98 |
| AS | 0.075 | 98 |
| PMMA | 0.065 | 90 |
| PVC | 0.068 | 60 |
| HDPE | 0.102 | 76 |
| PC | 0.098 | 148 |

출처: https://www.plastics.toray/technical/amilan/tec_012.html . 원표 6.1은 제목에 25°C가 들어가지만 열확산율 각 값의 계측 온도/시험법을 충분히 설명하지 않으므로 모든 계수가 25°C에서 직접 측정됐다고 단정하지 않는다. TORAY는 형상과 이젝터 배치를 보고 온도를 결정하며 통상 저하중(0.45 MPa) 열변형 온도를 참조하는 방식을 소개한다. 이것은 설계 견적용 접근이지 제품 안전 판정 규격이 아니다.

동일 재료군 PA66에 MISUMI 50°C 0.0875, TORAY 특정 등급 0.060 mm²/s가 있다. 다른 물성 및 온도 기준을 모두 고정한 가상 계산에서는 시간의 비율이 $0.0875/0.060\approx1.46$으로 달라진다. 이 차이를 어느 한 쪽의 오차라고 단정할 수 없다(등급 및 조건이 다름). 출처 위 두 표; 비율은 본 보고서 계산. 결론: **등급 미상에는 범위를 보여주되 물성 교정 완료라고 하지 말 것.**

Autodesk 2024 재료 설정 도움말은 해당 등급을 시험하지 못해 유사 일반 등급의 값을 대입한 항목을 표시하고, 시험 출처·일자·방법 조회를 제공한다. 우리 재료 DB에도 provenance=tested_grade / proxy_grade / family_estimate / fitted를 강제한다. https://help.autodesk.com/cloudhelp/2024/ENU/MoldflowInsight-CLC-Materials/files/materials-for-inj-molding/part-materials/thermoplastics-materials/MoldflowInsight_CLC_Materials_materials_for_inj_molding_part_materials_thermoplastics_materials_Thermoplastics_Material_dialog_1_html.html .

### 3.2 실제 CAE의 접촉 열전달계수

| 출처와 구분 | 충전 | 보압 | 접촉 해제/잔여 냉각 | 비고 |
|---|---:|---:|---:|---|
| Mendible & Johnston, Autodesk University 2013, solver 설정 화면 | 5000 | 2500 | 1250 | W/(m²·K), 3D 설정 화면의 예 |
| 동일 발표 HTC #1 high | 20000 | 10000 | 5000 | 민감도 계산용 가정 |
| 동일 발표 HTC #3 low | 3000 | 2500 | 1250 | 민감도 계산용 가정 |
| 2021 Polymers 논문(아래 URL)의 기본값 | 5000 | 2500 | 1250 | 독립 측정이 없어 기본값 이용 |
| 2023 Results in Engineering, Table 4, 1/5 default | 1000 | 500 | 250 | 알루미늄 금형 인서트 해석 민감도 |

출처: G. Mendible, S. Johnston(2013), Autodesk University, Correlation of Experimental Data with Autodesk Simulation Moldflow Insight Transient Cooling Results, 자료의 마지막 Material Properties/HTC 슬라이드 https://static.au-uw2-stg.autodesk.com/SM2868-P_additional_2868_sm2868-p_transient_cooling.pdf ; Influence of the Mold Material on the Injection Molding Cycle Time and Warpage Depending on the Polymer Processed, Polymers 2021, 13(18), 3196, https://pmc.ncbi.nlm.nih.gov/articles/PMC8472572/ ; Monitoring and modelling the deformation of an aluminium prototype mould insert under different injection moulding and clamping conditions, Results in Engineering(2023), Table 4 https://www.sciencedirect.com/science/article/pii/S2590123023006837 . 후자의 두 논문은 이번 검색에서 해당 방법/표의 원문 색인 확인, 저자 상세는 not found로 남긴다.

위 AU 발표의 설정 화면과 뒤의 HTC #2 비교표는 보압 숫자 2500과 2000으로 다르게 표기된다(추출된 자료 기준). 원본 PDF 화면 조회는 캐시 실패했다. 이를 임의로 고치지 않으며 최신 Moldflow 버전 전체의 기본값이라고 선언하지 않는다. 전체 원자료 및 계수의 독립 실측 조건 not found. 이는 **실무 CAE가 사용한 값/탐색 범위**이지 실제 계면에서 측정된 통계 범위가 아니다. 실제 계면 물성의 독립 측정 연구는 선행 M114 §3에 정리되어 있다.

계수 저장 계약: coefficient_role=polymer_mold_interface, stage=fill/pack/detached, location, solver_version, method, value, uncertainty, valid_range. 냉각수 대류계수에는 동일 숫자를 복사하지 않는다. 접촉 불확도가 큰 구역은 위 숫자를 민감도 후보로만 두고, 독립 계면계측 또는 시간 이력으로 보정한다.

### 3.3 수지별 가공창은 열식의 적용창과 다르다

Covestro의 COV-202(2022-08), thermally conductive Makrolon TC polycarbonate 안내는 TC629의 용융온도를 300–350°C(권장 중심 범위 310–330°C), 금형 온도를 65–100°C(붙음 방지에는 65–82°C)로 소개한다. 리브 등의 최소 두께 1.5 mm 및 이형 기구의 고려도 권한다. 이는 고열전도 특정 등급 안내로 다른 PC의 $\alpha$나 $T_e$를 대입할 근거가 아니다. 출처: https://i4ptoeu.covestro.com/caps/HeatsinkScreenerUsingMakrolon/pdf/COV-202%20Processing%20Information%20for%20Makrolon%20TC%20Grades%20081922.pdf (검색에서 원문 일부 확인, 수치표 전문/그림의 직접 화면 확인은 미완료).

| 적용 한계 | 판정/조치 | 근거 URL |
|---|---|---|
| $T_w\ge T_e$인 일정 벽 | 평판 전체가 임계보다 낮아지는 해가 없거나 점근적. 장비 대기시간 임의 상한 대신 infeasible/timeout 처리. 벤더도 해당 요소를 경고 | https://help.autodesk.com/cloudhelp/2017/ENU/MoldflowInsight/files/GUID-34915C5B-CBDC-4BB4-B976-A8C940BB312A.htm |
| 두꺼운 중심이 아직 뜨거움 | 표층/중심/이젝터 위치를 구분하고 기계시험 필요. 3 mm는 TORAY 견적 관행, 보편 수학적 경계 아님 | https://www.plastics.toray/technical/amilan/tec_012.html |
| 전단발열·보압 유입 | 즉시 충전 가정을 중단하거나 초기조건을 전달 | https://help.autodesk.com/cloudhelp/2019/ENU/MoldflowComm-Results/files/GUID-9512F3FC-2BFA-4476-BFAB-AAE963D45691.htm |
| 양면 열 불균일 | 코어/캐비티 경계 독립 계측, 국소 열회로 및 필요시 3D | https://doi.org/10.1002/mawe.202300142 |
| 재료의 전이·결정화 | 엔탈피/결정화 상태 및 온도 이력의 적용성 평가 | https://doi.org/10.3390/app13179884 |
| 유량 변화, 침전, 회로 부분 막힘 | 유량 및 금형온도 관측으로 경계 상태 갱신. 평균 총 유량만으로는 부족 | https://www.hb-therm.com/en/news/artikel/flow-meters-ensure-parallel-mould-temperature-control/ ; https://www.kistler.com/TR/en/predictive-maintenance-and-mold-monitoring-in-injection-molding/C00000573 |
| 전체 등급·형상에 공통인 최대 오차, 최대 두께 및 HTC 유효창 | not found | 위 공급사/벤더 자료에는 보편 검증된 수치 없음 |

## 4. 설비 유틸리티와 냉각 모델의 연결 — EUROMAP/OPC UA

### 4.1 통신 계약

EUROMAP 77/OPC 40077 release 1.01(2020-06-01)은 사출성형기와 MES 간 데이터 교환을 표준화한다. EUROMAP 82.1/OPC 40082-1 release 1.01(2020-06-01)은 온도조절기와의 연결을 표준화한다. 통신 명세의 노드가 있다는 것과 현장의 모든 장비가 해당 노드를 구현·정확히 측정한다는 것은 다르다. 명세 버전과 옵션 지원 여부를 확인한다. 출처: https://euromap.org/en/euromap77/ ; https://www.euromap.org/euromap82-1 ; https://reference.opcfoundation.org/specs/OPC-40082-1/10 .

| OPC 40082-1 §10의 변수 | 의미/단위 | 엔진 필드 제안 |
|---|---|---|
| Temperature, InternalMeasuringPoint | 제어 온도와 전진/복귀 계측점 구분, °C/°F | tcd_setpoint, control_point |
| TemperatureMainLine / TemperatureReturnLine | 공급/복귀 실제 온도 | coolant_supply_T, coolant_return_T |
| TemperatureDifference | 복귀 − 공급이면 양수 | coolant_delta_T |
| FlowRate | L/min, gal/min 또는 ft³/min | measured_flow_m3_s |
| PressureMainLine/ReturnLine, PressureDifference | bar 또는 psi 계열 | pressure_supply_Pa, pressure_return_Pa, dp_Pa |
| ActualProcessPower / ActualPumpPower | 열조절기 과정 출력 및 펌프 출력 노드 | 단위와 부호 확인 후 별도 power 로그 |
| ExternalChannelsType / ExternalChannelType | 외부 개별 채널 온도·유량·압력, 선택 지원 | circuit_id, measured_values |

출처: https://reference.opcfoundation.org/specs/OPC-40082-1/10 ; https://reference.opcfoundation.org/specs/OPC-40082-1/10.25 . 각 값의 예시 숫자는 규정된 운전 범위가 아니다. 실제 OPC 장치의 필수/옵션 구현, 데이터 갱신 주기, source timestamp, 품질 코드와 누락을 별도로 검증한다. 엔진 내부 이름은 본 연구 제안이다.

### 4.2 회로별 실제 열량과 에너지 장부

[확립된 열수지; 아래 구현식은 본 보고서 유도] 회로 $r$에 대해 질량유량 $\dot m_r=\rho_f\dot V_r$ kg/s. 입출구 온도가 가깝고 단상 물/유체로 $c_{p,f}$가 일정하다고 근사하면

$$
\dot Q_r=\dot m_r c_{p,f}(T_{\rm return,r}-T_{\rm supply,r}),\qquad
Q_{\rm cyc}=\sum_r\int_{t_{0,n}}^{t_{0,n+1}}\dot Q_r\,dt .
$$

$\dot V_r$ m³/s, $\rho_f$ kg/m³, $c_{p,f}$ J/(kg·K), $\dot Q$ W, $Q_{\rm cyc}$ J/cycle. $1$ L/min $=10^{-3}/60$ m³/s. 양수는 금형 쪽에서 유체로 빠져나가는 열. 물 또는 유체의 속성 변화가 중요하면 $\dot Q_r=\dot m_r(h_{\rm return}-h_{\rm supply})$, $h$ J/kg, 유체의 입출구 엔탈피 차를 쓴다. 유체 및 강재의 축열, 주변 방열, 다음 사이클 초기 상태를 잔차에 포함한다. $\dot Q$는 냉각수로 이동한 열이며 냉각기 전력과 동일하지 않다. 출처: Autodesk 회로 설계 https://help.autodesk.com/cloudhelp/2019/ENU/MoldflowComm-Modelprep/files/GUID-D834CEC1-E1A5-498A-8D13-7045F2A079D2.htm ; OPC 변수 정의 https://reference.opcfoundation.org/specs/OPC-40082-1/10 .

가상 예제(계산 설명용 가정, 특정 설비 성적 아님): 물 6 L/min, $\rho_f=1000$ kg/m³, $c_{p,f}=4180$ J/(kg·K), 복귀가 공급보다 2 K 높으면 약 836 W. 20 s 동안 일정하면 16.72 kJ. 이 값의 전부가 부품에서만 나온 열이라고 단정할 수 없다. 순환하는 물 6 L/min을 공정의 소비수량으로 계상하지 말고 보충수/배수의 실제 계측으로 물 소비를 분리한다.

전기 에너지는 별도 계량기로

$$
E_{\rm el,cyc}=\int P_{\rm el}(t)\,dt,\quad
e_{\rm el,good}=\frac{\sum E_{\rm el,cyc}}{3.6\times10^6 N_{\rm good}}
$$

으로 계산한다. $P_{\rm el}$ W, $E_{\rm el,cyc}$ J, $e_{\rm el,good}$ kWh/합격품, $N_{\rm good}$는 평가 구간의 합격 부품 개수(0이면 지표 미정의). 다수 캐비티의 각 부품과 불량을 함께 기록. 펌프/냉동기/온조기/성형기 장부의 경계를 사전 선언해 중복 합산을 방지한다. 설비 비교 기준의 배경: EUROMAP 60.1 및 60.2(2013), 기계 에너지 등급과 제품 관련 소비 시험을 별도로 둔 산업 권고 목록 https://www.euromap.org/en/technical-issues/technical-recommendations . 위 kWh/합격품 지표는 우리 제안이지 EUROMAP의 공식 계산식을 전재한 것이 아니다.

### 4.3 유량과 열전달을 연결하는 실제 운전 규칙

원형 냉각관에서 $\bar v=4\dot V/(\pi D^2)$ (m/s), $Re=\rho_f\bar v D/\mu_f$ (무차원), $D$ m, $\mu_f$ Pa·s. Autodesk의 실무 도움말은 $Re>10000$을 난류, 2300–10000을 전이, 100–2300을 층류, 100 미만을 정체로 분류한다. 이 분류는 해당 CAE의 실무 판단 표이며 일반 유체역학에서 난류 시작점이 보편적으로 10000이라는 주장과는 다르다. 회로 굴곡, 유동 발달 길이, 물성, 오염 등을 별도 고려한다. 열교환식 $h_f=Nu\,k_f/D$ (W/(m²·K))에서 $Nu$는 적절한 경계/유동의 상관식으로 정하되, 우리 모델의 검증된 전체 회로 상관식 및 계수는 not found. 출처: https://help.autodesk.com/cloudhelp/2019/ENU/MoldflowComm-Modelprep/files/GUID-2EF9ABA6-392E-412E-8EBC-2C9FCAE10226.htm .

HB-Therm Flow-5 및 Flow-6 제조사 자료는 회로별 초음파 유량 측정, 개별 온도 계측을 소개하며 Flow-5/6의 계측 범위는 0.4–40 L/min/회로로 제시된다. 이는 계측기 사양이지 모든 사출 금형의 권장 유량이 아니다. Flow-5는 물 180°C, 오일 200°C까지의 변형을 소개하고 Flow-6의 유량 제어 기능은 제조사 발표에서 2027년 3월 예정으로 구분된다. 출처: https://www.hb-therm.com/en/news/artikel/flow-meters-ensure-parallel-mould-temperature-control/ ; https://www.hb-therm.com/en/news/artikel/flow-6-available-now/ . 해당 소개 페이지에서 모든 유량별 정량 불확도 및 온도 응답시간은 not found.

[실무적 함정] 총 유량이 정상이어도 병렬 회로 하나가 막히면 열적 병목이 달라진다. 회로별 센서와 금형 온도 측정이 필요하다. HB-Therm은 온조기 교체 시 공정온도 편차가 최대 6°C에 이르는 사례 가능성을 교정의 필요성과 함께 언급한다. 이는 공급사 설명이고 보편 발생 빈도/독립 재현 자료는 not found. https://www.hb-therm.com/en/news/artikel/the-true-values-unit-calibration-ex-works/ . 검증에서는 장비 교체, 물/오일 종류 변경, 펌프 속도, 회로 막힘 및 금형 정비를 별도 도메인으로 관리한다.

## 5. (d) 실제 공개 자료 — 무엇이 온도 이력이며 무엇이 품질인가

기존 M114가 수록한 Bendada, Kleinsorge, Kastelic, Akçay 등의 자료를 주된 근거로 재사용하지 않았다. 이번 조사의 신규 후보는 산업 연구기관의 실험, 실생산 금형 사례, 수지 공급사의 도표 및 공개 공정 데이터다. 각 자료의 실험/해석/공급사 보고를 구별한다.

### 5.1 산업 금형 인서트 — 온도 및 부품 치수의 실제 비교

L. Papadakis, S. Avraam, D. Photiou, S. Masurtschak, J. C. Pereira Falcón(2020), Journal of Manufacturing and Materials Processing 4(4), 100. Simlead Ltd. 등이 참여한 사출 금형 인서트 연구. https://doi.org/10.3390/jmmp4040100 ; https://www.mdpi.com/2504-4494/4/4/100 .

| 관측 | 일반 냉각 | 형상적응 냉각 | 원자료 위치/한계 |
|---|---:|---:|---|
| 실제 취출 직후 캡 IR 표면 평균온도 | 121.4°C | 110.1°C | §3.2.1, Fig.11, 13 |
| 실제 전체 공정 사이클 | 47 s | 32 s | §3.2.2; net cooling timer와 동치 아님 |
| 형상적응 냉각의 제품 외표면 형상 편차 | 비교 수치 not found | −0.12~+0.04 mm | Fig.14, 3D scan; FEA 비교 −0.13~+0.03 mm |
| 요구 생산 공차 | colspan 없음 | ±0.2 mm(연구의 제품 조건) | §3.2.2 |

계측 조건: FLIR 휴대형 IR 카메라, 주변 10~35°C에서 판독값의 ±2%라는 명시 오차, 방사율 0.8 설정. 캡은 인서트 종류별 매 5사이클 12회 측정, 캐비티는 매 10사이클 5회 측정. 이는 방사율·설치·ROI·열측정 지연을 합한 완전한 불확도가 아니다. 3D 스캐너의 교정 불확도 및 원시 좌표: 이번 조회에서 not found. Fig.12는 개방 후 캐비티 IR와 FEA, Fig.13은 제품 IR와 FEA, Fig.14는 CAD 대비 형상 편차의 위치이다. 수지 중심의 연속 시간열이나 각 시점의 금형 양면 원시 CSV: not found. 출처 위 논문 §3.2.1–2(출판사 원문 색인 확인).

실무 의미: 냉각관 구조를 바꾸면 전체 사이클을 줄여도 제품 표면이 더 낮은 온도일 수 있다. 이 비교에는 냉각 회로 형상이 변하므로 냉각시간만의 단일 인과 효과 또는 물성 하나를 추정하는 짝 실험이 아니다. 숫자 15 s 단축 및 표면 편차는 해당 사례에 한정한다.

### 5.2 결정성 수지의 현장형 온도 신호와 냉각시간별 뒤틀림

S.-C. Chen, B.-L. Tsai, C.-C. Hsieh, N.-T. Cheng, E.-N. Shen, C.-T. Feng(2023), Applied Sciences 13(17), 9884. https://doi.org/10.3390/app13179884 ; https://www.mdpi.com/2076-3417/13/17/9884 ; 대학 저자 메타데이터 https://scholars.lib.cycu.edu.tw/handle/123456789/6892 .

Table 2의 뒤틀림 비교 실험에서 조건은 용융 235°C, 금형 50°C, 사출 속도 20 mm/s, V/P 전환 위치 4 mm, 보압 800 bar(80 MPa), 보압시간 9 s이다. 보압 종료~취출의 냉각 설정은 5, 7.5, 10, 12.5, 15, 17.5, 22.5, 30 s이다. Fig.7–9는 수지 온도 신호, Fig.10–11은 뒤틀림 분포와 냉각시간 관계, Table 6은 위치별 결정화 완료시간의 위치다.

저자들은 냉각시간 약 15 s 이상에서 뒤틀림 변화가 작고, 9 s 보압을 더한 약 24 s가 온도 신호에서 추정한 결정화 완료시간과 일치한다고 설명했다. 이 해석은 센서 신호 기울기의 특징을 결정화 종료와 대응시킨 것이다. 모든 결정성 수지의 공통 임계나 열역학적으로 완전 결정화됐다는 독립 증명으로 채택하지 않는다.

기계의 정확한 충전 이력, 모든 온도 곡선의 기계 판독 원시 샘플, 각 뒤틀림 데이터의 정량 계측 불확도, 독립 로트의 계면계수: not found. 출판사 직접 열람은 429가 발생했으며 검색에서 노출된 원문 섹션·Table 2·Figure 번호와 대학 서지를 확인했다. 그림을 직접 수치화하지 않았다. 위 숫자는 실제 저자 실험의 설정과 보고된 경향이지 본 연구가 재수행한 결과가 아니다.

### 5.3 같은 냉각 타이머에서도 금형 온도 분포를 바꾸면 품질이 변한다

C. Hopmann, C. E. Kahve, D. C. Fritsche, J. Fellerhoff(2024), Materialwissenschaft und Werkstofftechnik 55(1), 21–32. https://doi.org/10.1002/mawe.202300142 .

산업용 WITTMANN BATTENFELD Smart Power 240/1330 성형기와 SABIC PP505P를 사용한 국소 금형 온도제어 시험. Table 1에는 냉각 유체 40°C, hot runner 240°C, 충전 4 s, 보압 450–500 bar/12 s, 냉각 33 s가 제시된다. 열적으로 안정화한 뒤 10개 시편을 제작하고 5사이클의 온도와 뒤틀림을 평가했다. Fig.4의 계측은 GOM ATOS Q 스캐너 및 재현 가능한 지그, 기준 형상에 맞추는 정렬법이다. §6에서 금형 온도 균질성 개선 60%, 평균 뒤틀림 감소 10%를 보고했다. 수치가 전체 냉각시간 감소율이라는 해석은 금지한다. 냉각시간은 같은 설정으로 유지된 비교이기 때문이다.

원문 §3.3/Table 1/Fig.4/§4 및 결론에서 확인. 개별 온도 시간열의 수치 파일, 스캔 원시 STL 및 장착 상태 포함 측정 불확도: not found. 이 연구는 온도 분포를 이용한 품질 모델의 보조 검증용이지 평판 중심 온도 임계시간의 직접 정답은 아니다.

### 5.4 현장 사이클과 품질 제약의 원표

S. M. S. Mukras(2020), Advances in Polymer Technology, 2020, article 1309209. https://doi.org/10.1155/2020/1309209 ; https://onlinelibrary.wiley.com/doi/10.1155/2020/1309209 .

Table 2의 실험 설정 범위는 냉각 10–30 s, 금형 온도 15–45°C, 용융 200–250°C, 보압 3–9 s이다. Table 3에는 79개 제품의 설정·뒤틀림(mm)·체적수축(cm³)·사이클(s)이 정리되어 있다. Fig.3의 연구 사례는 심한 변형과 허용된 제품을 시각적으로 구분한다. 예를 들어 허용 사례로 표시된 제품의 뒤틀림은 2.9 mm이다. 해당 수치가 모든 부품의 허용 공차는 아니다.

Table 3은 공정 변수별 품질 및 생산성을 비교할 수 있는 실험 집계 원표이다. 직접 본문 열기는 403이므로 출판사 검색 색인과 공개 저자 원문 색인 https://www.researchgate.net/publication/339865893_Experimental-Based_Optimization_of_Injection_Molding_Process_Parameters_for_Short_Product_Cycle_Time 를 대조했다. 이력 샘플 및 계측 불확도, 열적 취출온도 관측치: not found. 여러 변수를 동시에 변경한 행을 냉각시간만의 효과라고 처리하지 않는다. 우리 연구의 열 모델 보류 결과로 사용하지 않는다.

### 5.5 산업 공동연구의 기계 판독 가능 데이터

J. Lambers, J. Schüder, J. Krauß(2022-10-25), Injection-Molding Production Data with Quality Labels, v2, EUDAT B2SHARE, SKZ German Plastics Center 및 Fraunhofer IPA, ProBayes 공동연구. https://b2share.eudat.eu/records/k0v7s-jf859 .

KraussMaffei 160-750PX와 주변 온조기·건조기·계량 및 영상 시스템으로 생산한 warpage shell 연구 부품의 데이터. 564개 부품(47 실험점 × 12개), PP와 재생재 70% ABS, 334 feature 및 9개 데이터 출처. 각 행은 MachineCycleID를 갖는다. 공개 원본 위치:
- 설명서 data_description.pdf: http://hdl.handle.net/11304/74545e3b-2d84-43f1-b511-35e28e6f41cc
- dataset_V2.parquet (89.4 MB): http://hdl.handle.net/11304/07cfa042-d9c0-439e-b2f0-5c6522537ed3
- DatasetV2_Report_Minimal.html: http://hdl.handle.net/11304/86647a52-e27d-41b1-a501-46ac730a203b

저장소에 기재된 DoE 조작 변수는 cylinder temperature, mold temperature, injection speed, holding pressure이다. 냉각시간 자체를 독립 변량으로 삼은 설계라고 확인되지 않았다. 이 자료는 샷 식별자 기반 PLC·온조기·영상·품질 결합의 실무형 데이터라는 점에서 유용하다. 단, 이 조사에서 parquet를 다운로드하거나 필드 단위로 검증하지 않았고 설명 PDF는 서버가 octet-stream을 반환해 웹 열람 실패했다. **연속 내부 온도 시계열, 구체적인 냉각시간별 뒤틀림 mm, 개별 센서 불확도, 재료 등급의 독립 열확산율이 포함되어 있는지: not found.** 저장소 설명만으로 열 모델 검증 가능하다고 판정하지 않는다.

다른 공개 산업 데이터로 Data Model for Injection Molding and Blow Molding, Mendeley Data v1(2025), https://data.mendeley.com/datasets/gtnb4j7bfx/1 이 있다. 생산 주문별 PLC/MES 설정, 냉각·취출·사이클 시간과 불량 개수를 기록한다고 설명된다. 주문 단위 집계와 부품 내부 온도 이력은 다르며 실제 파일 미검토, 저자 상세 및 열 모델용 완전 입력 이력 not found. 보조적인 MES 스키마 사례로만 사용한다.

### 5.6 자료별 사용 가능성 판정

| 자료 | 시간 이력 | 냉각시간-뒤틀림 | 계측 불확도 | 활용 |
|---|---|---|---|---|
| TORAY Exercise 3 | 계산값 | 없음 | 해당 없음(계산) | 코드 의미 및 단위 회귀시험 |
| Papadakis 2020 Fig.11–14 | 취출 시점 IR, 사이클 간 측정 | 다른 금형 구조·사이클의 품질 비교 | IR 명시 ±2%, 완전 불확도 not found | 열 유틸리티·표면 관측·공차 검토 |
| Chen 2023 Fig.7–11/Table 2/6 | 공개 곡선 | 8개 냉각 설정 | 정량 불확도 not found | 결정화 모델 적용 여부 및 별도 품질 경향 |
| Hopmann 2024 Table 1/§4/Fig.4 | 온도 제어 및 반복 | 동일 냉각 설정의 제어 비교 | not found | 비대칭 경계 승격, 센서 위치, 반복 |
| Mukras 2020 Table 3 | 설정 및 사이클 | 다인자 79개 집계 | not found | 품질 제약/공정 경제성 |
| ProBayes 2022 | parquet 공개, 내용 미검토 | 냉각시간 독립 변량 여부 not found | not found | 샷/센서/품질 스키마 |

참조 URL은 5.1–5.5에 모두 기재했다. 동일 시편의 독립 열확산율, 실제 양면 벽온도 이력, 내부 온도 이력, 취출력과 뒤틀림 원시 좌표, 개별 교정 불확도가 모두 확보된 산업 공개 데이터: not found. 단일 실험의 누락 항목을 다른 연구의 숫자로 채워 합성 검증을 만들지 않는다.

## 6. (e) 현장형 보류 검증 — 결과 열람 전에 정하는 판정 계약

### 6.1 세 종류의 검증을 혼합하지 말 것

| 계층 | 실제 판정 | 자료 |
|---|---|---|
| A: 수학/단위 구현 | TORAY 6 mm 원판의 중심시간 약 33.6 s 및 13.4 s에서의 중심온도 약 237°C와 비교. 별도의 정확 급수 또는 수치 수렴으로 확인 | https://www.plastics.toray/technical/amilan/tec_012.html |
| B: 설비-제품 매핑 | ProBayes 등에서 샷, 센서, 품질 데이터의 시간 및 ID 연결을 검토 | https://b2share.eudat.eu/records/k0v7s-jf859 |
| C: 독립 실물 시험 | 보정 후 새 두께·다른 회로조건에서 실제 온도/열 임계시간 및 품질 평가. 아래의 신규 실험 | https://www.iso.org/standard/81836.html ; https://doi.org/10.1002/mawe.202300142 ; https://doi.org/10.3390/jmmp4040100 |

A는 공급사 계산을 재현하는 코드 검증이고 B는 통합 검증이다. C의 실측 비교가 있어야 물리 정확도를 독립 검증했다고 부를 수 있다. 공개 그림을 이미 읽었으므로 그 동일 결과를 눈가림 held-out이라고 부르지 않는다.

### 6.2 신규 실험 H1 — 양면 냉각 변경, 미사용 두께와 로트 내 재현

아래 수치는 실험 계획의 구체화이며, 사용자가 실제 사출성형기나 PP505P 성적서를 제공한 것이 아니므로 공정 설정 추천/안전 보증이 아니다. 실제 작업자는 재료사·금형·기계의 허용 레시피와 안전 조건에 맞추어 설계값을 승인해야 한다. 동기: Hopmann 2024의 금형 분포 제어 https://doi.org/10.1002/mawe.202300142 , TORAY의 두께 효과 https://www.plastics.toray/technical/amilan/tec_012.html , EUROMAP 데이터 모델 https://reference.opcfoundation.org/specs/OPC-40082-1/10 .

| 항목 | 보정군 C0 | 보류군 H1 |
|---|---|---|
| 소재 | 동일 로트의 비충전 PP, 실제 grade 확인. PP505P는 산업 실험에서 사용한 참고 후보 | 동일 로트/수분 조건, 재측정 물성은 온도 범위 안에서만 이용 |
| 형상 | 60×60 mm 평판, 2 mm 두께 | 동일 평면 크기, 4 mm 두께; 독립 측정 |
| 초기조건 | 용융 목표 235°C, 실제 수지 도착시각 및 보압 이력 기록 | 같은 목표, 실제 이력을 입력 파일에만 공개 |
| 양면 경계 | 양면 50°C 목표, 개별 센서 이력 | 캐비티 40°C, 코어 60°C 목표, 실제 금형 표면 이력을 개별 제공 |
| 공정 이벤트 | 충전/보압/개방/취출 시각 및 압력 기록. 보압 9 s 시작 가정 | 동일 목표 보압 이력, actual 사용. 열 임계 통과 후에도 실제 승인된 기계 제한으로 대기 |
| 온조기 | 회로별 입출구·유량·압력·전력 | 양면 회로 데이터를 각각 제공. 6 L/min은 장치 허용 확인 뒤 사용할 가상 초기 설정 |
| 온도 센서 | 중간 두께, 양면 근접 금형 온도, 취출 후 표면 IR | 중앙 및 가능한 경우 두께의 1/4과 3/4 위치, 양면 금형 및 동일 ROI IR |
| 시간 해상도 | 목표 0.1 s 이하 | 동일, 원본 clock와 동기 오차 기록 |
| 출력 | 물성 및 열회로 선택/보정용 | $T_c(t)$, 표층/금형 관측 위치 온도, 양면 온도차, 중심 100°C 도달시간, 취출 후 표면 ROI 평균, 뒤틀림과 취출력 별도 |
| 데이터 분할 | 안정 상태의 승인된 반복 시험 | 다른 날의 독립 반복 시험 목표 12개 샷. 평가군의 온도·품질 결과는 독립 담당자가 봉인 |

100°C는 열 검증용 임의 임계이며 PP의 실제 취출온도라고 부르지 않는다. 냉각 종료 시점에서 임계에 도달하지 못했으면 관측 구간 내 미도달로 기록하고 우측 검열을 남긴다. 임계값 도달만으로 금형을 자동 개방하지 않는다. 실제 도면 공차 및 장비 인터록, 핀 강성/취출력 허용값: not found.

예측팀에는 재료 성적서, 실제 두께, 금형 양면 경계 및 충전/보압 이력만 제공한다. 평가 온도 센서(중심 및 표층), 취출력, 스캔 결과는 봉인한다. **예측하는 대상 센서와 경계조건 센서는 분리**하고, 보류 결과를 피팅 입력으로 다시 쓰지 않는다. 경계조건을 쓰는 조건부 열 예측과, 유량/수온만으로 금형 벽온도까지 추정하는 end-to-end 예측은 별도 시험이다. 실제 이력 제공 후 예측 파일과 모델 hash, 공차 계약을 결과 열람 전에 잠근다. 공개 데이터로 이미 본 값을 사후 선택하여 성능을 부풀리지 않는다.

### 6.3 오차와 허용오차의 단위 및 분모

예측과 관측이 같은 위치 및 같은 시간인지 검증한다. ROI 평균은 동일 픽셀/면적 정의, IR은 실제 개방/취출 후 측정지연까지 일치시킨다. 각 반복 $r$에서 유효 시간표본 $N_r$로

$$
RMSE_{T,r}=\sqrt{\frac{1}{N_r}\sum_{i=1}^{N_r}(T_{{\rm pred},r}(t_i)-T_{{\rm obs},r}(t_i))^2},\qquad
e_{t,r}=t_{{\rm pred},r}^{*}-t_{{\rm obs},r}^{*}.
$$

$RMSE_T$ 단위 K, $e_t$ 단위 s, 음의 $e_t$는 관측보다 이른 임계 도달을 예측했다는 뜻. 시간 임계는 온도 이력에서 동일 보간 규칙으로 처음 하향 통과하는 시점이다. 한 시계열의 수백 표본을 수백 독립 샷으로 계산하지 않는다. $M$ 유효한 독립 반복 샷으로 $MAE_t=\sum_r|e_{t,r}|/M$, bias 및 최악 조기 예측 $\max_r(0,-e_{t,r})$를 함께 보고한다. 미도달/센서 장애 분모를 공개한다.

뒤틀림은 도면/지그 정의에 맞는 각 위치 $i$의 서명 있는 변위 $w_i$ (mm), $e_{w,i}=w_{{\rm pred},i}-w_{{\rm obs},i}$ (mm), 최대 편차 또는 도면에 규정한 특성을 출력한다. 제품의 허용 공차는 ISO 20457의 일반 개념과 계약상 도면, ISO 291의 조건화 환경을 토대로 별도 고정한다. 2026판 ISO 20457은 2018판을 대체했으며 플라스틱 성형품의 치수·기하 공차 및 인수 조건에 관한 것이다. 핀 자국이나 표면 결함까지 이 규격 하나로 판정하지 않는다. 출처: https://www.iso.org/standard/68097.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A20457%3Aed-2%3Av1%3Aen ; https://www.iso.org/standard/50572.html .

허용오차는 사전 사용 목적에서 정한다. 예를 들어 생산 계획에서 허용하는 시각 오차 $\delta_t$를 최대 일정 오차로 정하고, 센서 불확도가 이보다 크면 시험설계를 먼저 개선한다. 교정 증명서/반복 시험/동기/수치 수렴을 이용하여 다음 예산을 구성한다(독립 성분 가정).

$$
u_{T}^2=u_{\rm calibration}^2+u_{\rm placement}^2+u_{\rm response}^2+u_{\rm sync,T}^2+u_{\rm repeat}^2,
\quad
u_{t,T}\approx\frac{u_T}{|dT/dt|}.
$$

모든 $u_T$는 K, $u_{t,T}$는 s, 기울기는 K/s. 예를 들어 가정한 $u_T=1$ K 및 기울기 0.5 K/s이면 온도 측정만으로 약 2 s 시간 불확도가 생긴다. 기울기가 매우 작으면 단순 선형 전파를 중단하고 시간 구간으로 판정한다. 상관된 항목은 공분산 추가. 기준 방법: JCGM 100 공식 간행물 https://www.bipm.org/en/committees/jc/jcgm/publications/ ; IEC 열전대 규격 https://webstore.iec.ch/en/publication/2521 .

| 판정 항목 | 결과 열람 전 초안(제안값) | 결정 절차 |
|---|---|---|
| 물리 적분 수렴 | 시간 0.1 s 이하 차이 및 온도 0.3 K 이하 차이 | 격자·스텝을 세분한 독립 수치 회귀 시험 |
| 중심 온도 | 샷별 RMSE 3 K 이하 후보 | 제품에 필요한 온도 분해능과 독립 계측 예산을 먼저 산정 |
| 열 임계시간 | 개별 샷 절대 오차 2 s 이하 후보 | 설비 스케줄 허용오차 및 계측 기울기 기반 불확도 확인 |
| 조기 예측 | 별도 한쪽 한계 $\delta_{\rm early}$ | 제품 위험/기계 조건이 확인되기 전 수치 not found; 임의 조기 취출 금지 |
| 제품 치수/뒤틀림/취출력 | 사용자 제품의 승인된 도면/검사/설비 한계 | 도면 미제공이므로 숫자 not found |
| 에너지 | 열수지 잔차와 전기 장부를 구별 | 계량기 성적과 열손실 예산으로 사전 결정, 보편 기준 not found |

예시 보수적 합격은 $|e_{t,r}|+U_{t,r}\le\delta_t$이고, $U_{t,r}$는 합의된 포함확률의 확장 불확도이다. 조기 예측은 $-e_{t,r}+U_{t,r}\le\delta_{\rm early}$를 별도 검사한다. 온도 RMSE에도 집계량 자체의 불확도를 적용한다. 예시 숫자 0.1 s, 0.3 K, 3 K, 2 s, 12샷 등은 문헌에서 검증한 허용 기준이 아니라 본 보고서에서 제안한 시작 계약이다. 반복수는 결과를 보기 전 보정군 분산과 필요한 신뢰구간 폭으로 정한다. 불확도 또는 공차가 누락되면 indeterminate로 남긴다. H1은 실제 수행하지 않았으므로 관측 오차 및 독립 합격 결과 not found.

## 7. 구현에 반영할 산업 현장 차이 및 적용 범위

### 7.1 표준·벤더·실물 증거는 역할을 분리한다

ISO 20430:2020(2025 재확인)은 적용 범위 내 사출성형기의 설계·제작 및 안전 사용에 관한 요구를 다루며 금형의 설계 자체는 범위에 포함되지 않는다. 따라서 축약 열 모델이 장비 안전 제어를 대체한다고 주장할 수 없다. 근거: https://www.iso.org/standard/68000.html .

| 증거 종류 | 어떤 결정에 이용 | 이용하면 안 되는 결정 |
|---|---|---|
| ISO/IEC 계측·물성 범위 | 센서 종류, 교정/물성 시험 계약 | 특정 제품의 취출시간 직접 인증 |
| ISO 20457/291 | 제품 치수, 환경 및 인수 계약 | 내부 온도 정답 생성 |
| EUROMAP/OPC UA | 이벤트·회로 정보·데이터 매핑 | 센서 정확도나 물리 정확도의 자동 보증 |
| 공급사 가공 가이드 | 등급별 시작 범위와 견적 기준 | 다른 등급·형상의 무조건 적용 |
| Moldflow/CAE | hot spot, 결과 정의, 상세 해석 비교 | 제조사의 자동 판정을 안전 기준으로 복사 |
| 산업 실물 실험 | 실제 설정·측정 결과와 적용 조건 | 측정되지 않은 중심온도 및 불확도를 추정으로 채워 검증 완료 표시 |

직접적인 냉각 제한 취출시간의 보편식과 계수·오차를 함께 규정하는 SEMI/VDA/VDI/ASTM/SAE 표준 전문: 이번 관점 조사에서 not found. ISO/IEC와 EUROMAP의 관련 공개 규격을 선택한 이유는 본 공정과 직접 연결되는 물성, 계측, 설비 연결 및 제품 품질을 각각 다루기 때문이다. 표준 본문 전체를 열람·준수 인증한 것이 아니다.

### 7.2 공통 엔진 등록 항목과 사건 처리

본 연구의 제안, 이미 구현됐다는 주장이 아니다.

| 구분 | 데이터 필드 |
|---|---|
| asset | mold_id, cavity_id, CAD region_id, cavity/core face role, cooling circuit id, critical/ejector region |
| materials | grade, lot, material_data_source, alpha_type, property_curve, moisture_condition, filler/orientation, validated_ranges |
| clock | event_origin, fill_arrival, fill_end, pack_end, open_start, eject, measurement_delay |
| boundary | supply/return T, flow, pressure, independently observed mold face T, h_contact(stage, side), optional thermal mold state |
| temperature_state | grid or analytic modes, phase/enthalpy, current temperatures, checkpoint time |
| target | criterion_kind=center/average/depth/fraction/critical_region, temperature_ref, threshold, mechanical rule |
| observed_quality | ejection_force, pin_mark, rupture, warpage, datum, inspection_time, quality verdict |
| energy | process_heat, electricity, circulating_volume, make_up_water, per_good_part metric, boundary residual |
| evidence | source URL, location/figure/table, grade and measured/proxy flag, calibration certificate, test split, uncertainty, model version |

권고 상태전이: FILLED/PACKING → COOLING → THERMALLY_ELIGIBLE → MACHINE_ALLOWED → EJECTED → POST_COOL/INSPECT. 열 적분은 이미 충전 시점에 시작할 수 있으며 위 상태 이름은 장비와 제품의 사건 표시에 불과하다. 별도 안전·품질 인터록 미등록 시 실제 취출 가능한 것으로 판정하지 않는다. 미지 형상, 물성 범위 이탈 및 냉각 회로 이상은 fail-closed 또는 insufficient_evidence로 표시한다. 기존 공통 엔진의 시간/단위/저장 복원을 그대로 활용하고 물리 시간 간격과 생산 스케줄러 틱을 구분한다.

## 8. 조사 한계 및 추가 증거 요청

- 기존 일반 보고서를 GitHub에서 확인하고 기존 인용 URL 목록과 주제를 비교했다. 새로운 출처가 있는 실무 영역을 우선했으며 기본 전도식 및 검증 방법론에서 필요한 중복만 유지했다.
- EUROMAP 60.1 p.8은 PDF 화면도 확인했다. LANXESS와 Autodesk University의 공개 PDF는 검색/본문 텍스트 및 그림 설명을 확인했으나 화면 조회 캐시 오류로 정확한 그래프 좌표를 독립 판독하지 않았다. Covestro PDF도 검색 노출 자료 기반이다.
- MDPI/Wiley의 일부 원문 직접 열람은 429/403으로 제한되었다. Chen, Papadakis, Hopmann, Mukras에 대해서는 확인된 공식 원문 색인·표 및 서지정보를 활용했으나 전체 전문/모든 그림의 수치 검토를 완료했다는 뜻이 아니다. 논문의 미확인 저자, 계측 불확도, 원시값은 not found로 남겼다.
- ISO/IEC 유료 규격은 공개 범위 및 일부 공개 자료를 사용했다. VDA/VDI/SEMI/SAE 등에서 동일한 제품 열 임계시간을 표준으로 인증하는 자료는 not found. 특정 장비/금형의 안전 적용 승인도 not found.
- ProBayes의 원시 parquet 및 설명서 존재는 저장소에서 확인했다. 파일 내용 전체, 특히 시간열과 냉각시간별 정량 품질/불확도까지 직접 검증하지 않았다.
- 출처의 견적계수와 실측 물성, 설정온도와 물리 경계온도, CAE auto stop과 안전 취출, 시뮬레이션 결과와 실물 결과를 구분했다. 제안한 H1 시험과 허용오차는 아직 실행하거나 승인받지 않았다. 독립 검증 결과 not found.

## 9. 최종 권고–근거 추적표: 이 시각이 우리 경우에 바꾸는 것

| 우리 시스템에서 바꿀 사항 | 채택/보류 | 출처 URL |
|---|---|---|
| 냉각 타이머를 net/gross/충전 시작/국소 도착 기준으로 분리 | 채택 | https://www.euromap.org/media/recommendations/60/2013/EU_60.1_Jan_2013.pdf ; https://help.autodesk.com/cloudhelp/2026/ENU/Inventor-Help/files/GUID-63A5DCE8-2B43-494F-8F56-7A7CBBAD41FC.htm |
| 평균식과 중심식 및 깊이별 기준을 별도 모드로 등록 | 채택; 깊이 기준은 검증 후 | https://www.misumi-techcentral.com/tt/en/mold/2009/11/019-molding-cycle-and-cooling-time.html ; https://www.plastics.toray/technical/amilan/tec_012.html |
| 등급별 실제 $\alpha(T)$와 추정/대체값 분리 | 채택 | https://www.iso.org/standard/81836.html ; https://www.misumi-techcentral.com/tt/en/mold/2012/12/135-thermal-diffusion-coefficient-of-major-plastics.html ; https://help.autodesk.com/cloudhelp/2024/ENU/MoldflowInsight-CLC-Materials/files/materials-for-inj-molding/part-materials/thermoplastics-materials/MoldflowInsight_CLC_Materials_materials_for_inj_molding_part_materials_thermoplastics_materials_Thermoplastics_Material_dialog_1_html.html |
| 자동 종료와 100% 국소 두께 도달, transition 기준 고화율, 안전 게이트를 분리 | 채택; 80% 규칙은 벤더 비교용 | https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Result-time-to-reach-ejection-temperature.html ; https://help.autodesk.com/cloudhelp/2024/ENU/MoldflowComm-CLC-Results/files/Fill-or-flow-results/MFLO-FRZN-LYR-PERCENT-EJCN-CPT.html |
| 충전/보압/접촉 해제별 HTC, 양면 경계 및 구역별 열상태 | 조건부 채택, 기본 HTC는 추정 | https://help.autodesk.com/cloudhelp/2017/ENU/MoldflowInsight/files/GUID-937B5084-4A2D-4DB9-A890-52D294F11A94.htm ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8472572/ ; https://doi.org/10.1002/mawe.202300142 |
| 회로별 TCD 변수 및 열/전기/소비수량 장부의 분리 | 채택 | https://reference.opcfoundation.org/specs/OPC-40082-1/10 ; https://euromap.org/en/euromap77/ ; https://www.hb-therm.com/en/news/artikel/flow-meters-ensure-parallel-mould-temperature-control/ |
| 센서 위치/종류/교정 범위와 실제 불확도 기록 | 채택 | https://webstore.iec.ch/en/publication/2521 ; https://www.kistler.com/INT/en/cp/temperature-sensors-for-injection-molding-6192b/P0000433 ; https://doi.org/10.3390/jmmp4040100 |
| 결정화 완료·표면온도·뒤틀림을 별도 결과로 검증 | 채택; 계수는 별도 실험 | https://doi.org/10.3390/app13179884 ; https://doi.org/10.3390/jmmp4040100 |
| 형상 및 온도 분포 변화와 사이클/품질 동시 평가 | 채택 | https://doi.org/10.1002/mawe.202300142 ; https://doi.org/10.1155/2020/1309209 |
| 샷 ID 기반 설비/온조기/검사 데이터 통합 | 채택; 공개 파일 상세 확인 보류 | https://b2share.eudat.eu/records/k0v7s-jf859 |
| 도면 공차, 검사 환경, 독립적인 기계 안전 인터록 | 채택 | https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A20457%3Aed-2%3Av1%3Aen ; https://www.iso.org/standard/50572.html ; https://www.iso.org/standard/68000.html |
| 보류군 H1을 결과 열람 전 봉인, 불확도와 수치/시간/품질 기준을 분리 | 시험 설계 채택 후보; 실험 성적 not found | https://www.bipm.org/en/committees/jc/jcgm/publications/ ; https://www.iso.org/standard/81836.html ; https://doi.org/10.1002/mawe.202300142 |
