---
id: M123-webgpt-practice
question_id: M123
domain: manufacturing-processes
source: webgpt-practice
title: 스크루 압출의 토출량과 다이 압력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SCREW_EXTRUSION 행의 공정 모델·실측 연결 한계
---
# M123 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단축 스크루–다이 정상 운전점: 현장 성능시험, 계측 표준, 장비별 운전지도 중심의 축약 모델

조사일: 2026-11-29. 대상: TAKT 제조 시뮬레이터 및 공통 물리 엔진의 비반도체 공정 프로파일. 이 문서는 일반 조사와 별도로 현장 실무·표준·벤더 관점만 다룬다.

## 0. 결론: 장비 성능지도와 물리 모델을 분리하여 결합한다

이미 제작된 압출기를 운전하는 공장에서는 스크루 형상만으로 토출량을 추정하는 것보다 **실제 수지·스크루·배럴·다이 조합으로 측정한 스크루 성능지도와 다이 저항곡선을 확보하고, 두 곡선의 교점을 계산하는 방식**을 우선 채택할 것을 권고한다. 미제작 설비나 실측 자료가 없는 설계에는 형상과 독립 유변물성을 이용한 견인–압력 유동 모델을 초기 예측값으로 제공하되, 성능지도를 대체하여 검증된 것으로 표시하지 않는다. 이 우선순위는 본 보고서의 구현 제안이다. 근거가 되는 현장 지침과 벤더의 설명: SPE Extrusion Division, https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf ; Dynisco, https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf .

특히 다음 세 가지를 구분한다.

- 공급 방식이 일반 매끈 배럴의 완전 충전 단축 스크루인지, 공급부 홈 가공(grooved feed)인지, 정량 공급인지, 별도 기어펌프가 있는지부터 분류한다. 공급부와 용융부가 바뀌면 같은 회전수에서 토출량 및 배압 의존성도 달라질 수 있다. 출처: https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; https://www.dynisco.com/userfiles/files/The_Screw_and_Barrel_System.pdf ; https://maag.com/applications/extrusion/ .
- 스크루의 이송 가능량과 완전히 용융된 양은 같다는 보장이 없다. Dow–Barr의 실험은 높은 토출량에도 미용융 수지 조각이 나오는 운전점을 보여 준다. 출처: https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf .
- ISO 유변시험에 맞게 얻은 점도, 실제 설비의 압력/온도 계측값, 제품 계량값, MES로 전달되는 데이터 항목의 표준화는 각각 다른 문제이다. ISO 11443과 OPC 40084가 서로를 대체하지 않는다. 출처: https://www.iso.org/standard/80003.html ; https://www.euromap.org/euromap84 ; https://reference.opcfoundation.org/specs/OPC-40084-3/6 .

| 근거 구분 | 의미 | 이번 판정 |
|---|---|---|
| 확립 | 보존법칙 또는 명시한 가정 안에서 유도되는 결과, 확인한 표준 범위 | 정상상태 질량 연속, 일정 점도 견인–압력 유동의 선형 관계, 모세관 벽응력 |
| 현장 관행 | 산업 협회의 지침, 특정 기종 벤더 매뉴얼, 실험실 운용 절차 | 배압 밸브로 성능 시험, 직접 토출량 계량, 실제 용융온도 측정, 운전점 안정화 |
| 조건부·논쟁/제약 | 다른 형상·수지·공급 방식에 옮기면 성립하지 않거나 모델 간 이견이 있는 결과 | 선형 압력 감도, 일정 비토출량, MFR에서 공정점도 직접 추정, 설정온도로 실제 점도 계산 |
| 프로젝트 제안 | TAKT에서 도입할 계약, 방정식 선택 정책, 시험 절차 | 측정지도 우선, 압력–유량 교점, 공정 품질 게이트, 버전별 검증 |
| not found | 조사한 공개 자료에서 확인하지 못한 증거 | 여러 회전수별 전체 배압 원시 시계열, 수지·형상·실제 용융온도·계측 교정성적서가 함께 제공된 신규 단일 산업 자료; 보편 계수 및 합격 허용오차 |

### 0.1 기존 보고서와 차이, 조사 방법 및 제한

GitHub에서 master의 기존 문서 전체를 읽었다. 기존 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M123/webgpt.md (열람 당시 blob SHA f98108481f69827b638b5739e6b7bc7e88cdcd4d). 기존 문서는 뉴턴/전단박화 결합 유동, Rathner 배압 실험, Marschik 네트워크 및 Herzog 공개 XLSX에 대한 학술 검토가 충분하다. 이번에는 그것을 재작성하지 않고 SPE 기술자료, ISO/ASTM의 공개 범위와 시험기 요구, EUROMAP/OPC 장비 인터페이스, 압력센서 및 유변계 사양, Dow·Barr, Madison Group, CONEXTRU, Davis-Standard의 시험자료를 우선하였다. 기본식 비교 및 기존에 확보한 다중 배압 자료의 위치에 한해 일부 중복 출처를 사용한다.

검색어: extruder screw performance characterization, back pressure valve extrusion test, extrusion output pressure curves smooth grooved feed, screw die characteristic operating point, extrusion acceptance test throughput, capillary rheometer ISO 11443 pressure temperature accuracy, melt pressure transducer thermal zero shift, EUROMAP 84 extrusion throughput specific output, NSB screw melting performance, high speed extrusion process stability. 협회 원문, 공식 표준 목록/공개 미리보기, 벤더 원문, 산업 실험 자료의 본문/표/그림 설명을 열람했다. 일부 PDF는 페이지 화면 조회가 실패하여 추출된 본문 및 표에 의존했다. 그림에서 점 좌표를 독립적으로 수치화하지 않았다. 일부 표준의 유료 전문은 not found(공개 범위·일부 조항 미리보기만 확인). 기업의 내부 FAT/SAT 원본, 교정성적서, 원시 계측 시계열과 비용은 not found. 실험 코드 실행이나 새 현장 시험은 하지 않았다.

가정: 연속 열가소성 수지 단축 스크루, 정상 또는 준정상 운전점, 단상 용융부를 기본 대상으로 한다. 사출 계량/왕복 스크루, 이축 혼련, 금속 소성가공, 전극 슬러리, 반응성 압출은 동일 모델의 승인 영역에 넣지 않는다. 제조라인의 실제 시간 틱은 공정별로 입력받고, 물류 판의 30초를 자동 적용하지 않는다. 아래 신규 시험조건 및 오차 계약은 장비 제작자·운영자 승인 아래 적용할 제안으로서 표준의 강제 규정이 아니다.

## 1. (a) 공정 경계 및 현장 측정: 장비 식별에서 시작한다

### 1.1 경계 선택

현장에서는 스크루가 고정된 부품만이 아니라 설비 구동, 배럴 가열/냉각, 고체 공급, 용융, 스크린, 어댑터, 다이, 인취 등으로 구성된 설비를 사용한다. Dynisco의 교육자료는 스크루 및 배럴, 스크린팩, 용융 기어펌프를 각각 설명한다. 출처: https://www.dynisco.com/userfiles/files/The_Screw_and_Barrel_System.pdf .

본 프로젝트의 권고 경계:

| 설비 토폴로지 | 성능지도 측정 경계 | 모델에 넣는 압력/유량 관계 | 근거 |
|---|---|---|---|
| 단축 스크루–다이 | 호퍼 공급 상태 고정, 스크루 출구/다이 입구 연결부를 명시 | 전체 스크루 특성 G_s(N,p_h), 다이 특성 G_d(p_h-p_o) | https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf |
| 배압 시험밸브 장착 | 스크루의 하류 유량조절 저항을 변화 | 동일 N에서 p_h를 여러 수준으로 바꾸어 G_s를 측정 | https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf |
| 홈 공급부 | 수지 공급 상태, 홈 배럴 및 대응 스크루를 장비 식별에 포함 | 실제 측정된 약한 배압감도/한계점; 일반 스크루 기울기 강제 금지 | https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf |
| 별도 기어펌프 | 스크루 출구/펌프 입구와 펌프 출구를 별도 노드로 | 스크루의 공급능력, 펌프 속도/입구압 제어, 다이 저항을 분리 | https://maag.com/accessories/maax-pc/ ; https://reference.opcfoundation.org/specs/OPC-40084-5/full |
| 다층 공압출 | 각 압출기 속도/공급과 공통 다이 상태를 기록 | 목표 스크루만 바꾸었으면 해당 시스템의 국소 특성이라고 표시 | https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf |

정량 공급기의 입력 질량유량을 그대로 출력으로 놓는 모델은 별도 모드로 둔다. 정상에서 유입/유출 질량이 같다는 질량보존과, 공급된 모든 물질이 목표 품질로 배출된다는 주장은 서로 다르다. 공급 제한, 불완전 용융, 기어펌프 흡입 부족 등은 상태 제한으로 두며, 관련 현장 사례는 Dow–Barr 및 MAAG 자료에 있다. 출처: https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf ; https://maag.com/accessories/maax-pc/ .

### 1.2 설비 데이터 사전: 이미 존재하는 EUROMAP/OPC UA 표준에 맞춘다

EUROMAP 84는 압출 라인용 OPC UA 정보모델이다. EUROMAP의 2022-06-08 공지는 버전 2.00을 발표했다. 공식 자료: https://www.euromap.org/euromap84 ; https://www.euromap.org/news/new-version-of-euromap-84-released . 다음 매핑은 프로젝트용 제안이며 OPC UA 상호운용 시험을 완료했다는 뜻은 아니다.

| 프로젝트 변수 | SI 단위 | OPC UA/EUROMAP 항목 또는 원천 | 현장 기록 방법 및 출처 |
|---|---|---|---|
| ScrewId, BarrelId, DieId, RecipeId | 문자열/버전 | ExtruderType의 ScrewId, BarrelId 등 | 장비·수지·레시피별 지도를 분리. https://reference.opcfoundation.org/specs/OPC-40084-3/6 |
| N, N_set | rev/s | MainDrive의 실측·설정 속도 | 인버터 모터 속도가 아닌 감속비 반영 실제 스크루 속도, 비접촉 tach/encoder 검증. https://reference.opcfoundation.org/specs/OPC-40084-3/6 ; https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf |
| G, s | kg/s, kg/rev | Throughput, SpecificOutput | 토출질량 직접 계량. SpecificOutput은 회전당 질량. https://reference.opcfoundation.org/specs/OPC-40084-3/6 |
| T_b,set, T_b,actual | K | TemperatureZones | 배럴 구간별 히터 설정·실제값 분리. https://reference.opcfoundation.org/specs/OPC-40084-3/6 |
| T_m, T_d | K | MeltTemperatureZones 및 다이 TemperatureZones | 실제 침적 용융온도 및 다이 온도, 센서 위치/응답 포함. https://reference.opcfoundation.org/specs/OPC-40084-3/6 ; https://reference.opcfoundation.org/specs/OPC-40084-7/full |
| p_i, p_h, p_d, p_o | Pa | MeltPressureZones, 다이 및 펌프 압력 노드 | 계측 위치와 기준압(gauge/absolute), 필터 전후 구분. https://reference.opcfoundation.org/specs/OPC-40084-3/6 ; https://reference.opcfoundation.org/specs/OPC-40084-5/full ; https://reference.opcfoundation.org/specs/OPC-40084-7/full |
| v_line, μ_line, G_line | m/s, kg/m, kg/s | LineSpeed, ProductWeight, Throughput | 선속, 단위길이 중량 또는 체적 관련 단위 명시. https://reference.opcfoundation.org/specs/OPC-40084-2/full |
| P_el, E_el, GoodProduct | W, J, 품질상태 | ElectricalEnergy 등 라인 관련 항목 및 제품 품질 플래그 | 구동기·히터·보조설비 경계 지정, 품질 관측은 별도 입력. https://reference.opcfoundation.org/specs/OPC-40084-2/full |
| K,n,η(T,γ̇),ρ_melt | Pa·s^n, 무차원, Pa·s, kg/m³ | 외부 시험성적서/물성 DB | 동일 소재/로트 조건의 독립 물성. https://www.iso.org/standard/80003.html |
| D,h,w,P_s,L_a,δ; R_d,L_d,W,H | m | 제작도면/CAD 및 실측 성적서 | screw lead·계량부 깊이·폭·플라이트 마모, 다이 land 및 수축부 기록. https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf ; https://www.anton-paar.com/?L=9&document=72528&eID=documentsDownload |

정보모델의 일부 객체는 선택 사항이다. 즉 OPC UA 연결 성공이 모든 물리 변수의 실제 계측값 존재를 뜻하지 않는다. 장비에 없거나 품질 상태가 불량한 항목은 missing으로 저장한다. OPC UA 인터페이스에 제조사의 안전 인터록을 의존하지 않으며 안전 한계는 별도 설비 계약으로 관리한다. 표준 범위: https://reference.opcfoundation.org/specs/OPC-40084-3/6 ; https://reference.opcfoundation.org/specs/OPC-40084-7/full .

직접 계량 및 단위 정의(보존법칙/본 보고서 정의):

$$G=\frac{m_2-m_1}{t_2-t_1},\qquad N=\frac{N_{\rm rpm}}{60},\qquad s=\frac{G}{N},\qquad G_h=3600G.$$

m [kg], t [s], G [kg/s], N [rev/s], s [kg/rev], G_h [kg/h]. 예컨대 산업 표의 0.8 kg/h/rpm은 0.8/60 kg/rev이다. SpecificOutput과 미분 감도 dG/dN은 원점을 지나는 직선인 경우에만 동일하다. SPE 성능시험과 OPC UA 항목 근거: https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf ; https://reference.opcfoundation.org/specs/OPC-40084-3/6 .

### 1.3 SPE 현장 성능시험 지침과 프로젝트 시험계획

SPE Extrusion Division, Extruder Screw Performance Characterization, Vol. 33 No. 1, Summer 2006(개인 저자 not found), 산업 기술자료. https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf .

SPE Extrusion Division, Single Screw Performance Characterization, Vol. 31 No. 2, Fall 2004(개인 저자 not found), 산업 기술자료. https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol31-02-01-Single-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf .

| 항목 | 현장 지침의 요지 | TAKT용 해석 |
|---|---|---|
| 속도×배압 | 하류 시험밸브 등으로 고정 속도에서 배압을 바꾸어 이송량 변화를 측정 | 스크루 지도와 다이 지도를 별도로 얻을 것 |
| 안정화 | 2006 자료의 경험칙은 스크루 직경 1 inch당 대략 5–10분, 배럴 설정 변경은 긴 쪽; 다른 경험식은 t[hour]≈50D[m]² | 경과 시간만으로 합격시키지 않고 온도·압력·토출량의 정상구간 기준을 별도로 사전 고정 |
| 계량 | 정상구간에서 약 6–10분 수집 권고 | 저울/타이머로 직접 계량, 안전한 자동 수집 장치 사용 |
| 실제 용융온도 | 배럴 벽 온도와 용융물 중심/흐름 온도를 동일시하지 않음; 침적형 측정 사례 | 침적 위치, 깊이, 열평형, 교정 자료 기록 |
| 압력변동 | 높은 시간 분해능으로 회전당 반복되는 변동까지 확인 | 장기 평균 지도와 별도 불안정 플래그, 느린 MES 샘플만으로 안정성 합격 금지 |
| 공급·품질 | 출력량과 용융 균일성, 동력 및 온도를 함께 평가 | throughput 검증과 good-product 검증을 구별 |

표의 수치와 지침 출처는 위 두 SPE 문서이며 규격이 요구하는 의무 시간으로 해석하지 않는다. 특정 신형 스크루의 안정화 시간, 안전한 회전수/배압 범위 및 반복 수의 보편값: not found. 장비 안전한계와 시험 가능 여부는 장비 제작자와 현장 운영자의 별도 승인 대상이다.

### 1.4 유변물성: MFR는 입고 QC, 공정 점도곡선은 별도

| 문서 | 발행처·연도 | 확인한 범위 및 실무 사용 | URL |
|---|---|---|---|
| ISO 11443:2021 | ISO, 2021 | 모세관 및 슬릿 다이를 이용한 플라스틱 용융물 유동성 측정 | https://www.iso.org/standard/80003.html |
| ASTM D3835-26 | ASTM International, 2026 | 모세관 유변계로 고분자 물질의 유동 특성, 온도·전단 및 시간 관련 특성 평가. 기존 보고서 D3835-24와 판본 구별 | https://store.astm.org/d3835-26.html |
| ISO 1133-1:2022 | ISO, 2022 | 지정 온도 및 하중에서 MFR/MVR, 품질관리/비교 시험 | https://www.iso.org/standard/83905.html |
| ASTM D1238-26 | ASTM International, 2026 | extrusion plastometer의 melt flow rate; 기본적인 재료 구성식을 한 숫자로 대체하지 않음 | https://store.astm.org/d1238-26.html |
| ISO 17744:2025 | ISO, 2025 | 온도·압력에 따른 비체적 측정 | https://www.iso.org/standard/85976.html |
| IEC 60584-1:2013 | IEC, 2013 | 열전대 기전력 특성과 허용차; 설치된 전체 측정 체인의 오차와 별개 | https://webstore.iec.ch/en/publication/2521 |
| ISO/IEC 17025 | ISO/IEC, 2017 | 시험·교정기관 역량 요구. 특정 압출기의 유량 예측 합격률 규격이 아님 | https://www.iso.org/standard/17025 |

산업계 MFR/MVR 데이터는 입고 소재 식별 및 로트 감시의 유용한 관측량이지만, 단일 온도·하중에서 얻은 값으로 K,n, 고전단 점도 및 벽 미끄럼을 모두 식별할 수 없다. 위 ASTM D1238 및 ISO 1133의 시험 정의에 근거한 모델 식별상의 판단이다. MFR–점도곡선의 보편적 유일 변환식: not found.

## 2. (b) 표준·벤더 자료에서 축약 방정식으로

### 2.1 실제 장비용 M0: 측정된 성능지도

Dynisco, Closed Loop Pressure Control for the Extrusion Process(개인 저자/발행연도 not found), 벤더 기술 노트, Figs. 1–2 및 스크루/다이 특성식: https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf . 벤더 설명에서 스크루 곡선과 다이 곡선의 교점이 운전점이며, 압력은 점도와 유량의 영향을 함께 받는다. SPE 2006 문서도 배압 변화에 따른 스크루의 성능 특징을 직접 평가하도록 권고한다. https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf .

프로젝트 제안: 조합 식별자 R_c=(screw,barrel,polymer/lot,feed mode,T recipe,adapter reference,wear epoch)에 대해 측정된 국소 구간마다

$$G_s(N,p_h;\mathcal R_c)=a_i+b_i(N-N_i)-c_i(p_h-p_{r,i}).$$

G_s,a_i [kg/s], N,N_i [rev/s], p_h,p_r [Pa], b_i [kg/rev], c_i [kg/(s·Pa)]. p_r는 회귀 기준압이지 실제 스크루 입구압을 뜻하지 않는다. 계수는 해당 장비의 회귀 또는 직접 보간으로 결정한다. 매끈 배럴에서 양의 c가 확인된 구간에만 감소형 제약을 쓰며, 홈 공급부에서 c≈0인 구간 또는 비선형 거동을 억지로 일반 매끈 배럴 모델에 맞추지 않는다. 다중점에서 bilinear 또는 구간 보간을 할 수 있지만 데이터 외곽의 외삽은 unsupported로 표시한다. 물리적 한계와 별도로 시험점의 범위/볼록껍질을 보존한다.

현장 지도의 예측식과 점도 계수는 독립된 객체다. a,b,c의 보편값, 동일 직경의 모든 스크루에 적용되는 압력기울기 및 피팅 범위: not found. 홈 공급부에 대한 실무적 반례: https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf .

### 2.2 형상 기반 M1: 견인 유동, 압력 역류, 전단박화

장비 성능지도가 없을 때, 벤더 자료가 설명하는 견인·압력·누설 유동을 단순 형상식으로 풀어 초기 계산에 사용한다. Dynisco, The Screw and Barrel System(저자/연도 not found), 스크루 계량 및 유동 부분 Figs. 13–15: https://www.dynisco.com/userfiles/files/The_Screw_and_Barrel_System.pdf . Dynisco 압력제어 노트의 선형 견인–압력 관계: https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf .

아래는 해당 물리관계의 SI 재표현/평행판 가정으로부터의 유도식이다. 한 줄 나사산, 넓고 얕은 계량 채널, 완전 용융/충전, 비압축, 일정 온도, 무미끄럼, 일정 뉴턴 점도, 측벽 및 곡률 효과 생략을 가정한다. p_m은 계량부 입구압, p_h는 계량부 끝압이다.

$$\phi=\arctan(P_s/(\pi D)),\quad U=\pi D N\cos\phi,\quad L_c=L_a/\sin\phi.$$

$$\eta_s\frac{d^2u}{dy^2}=\frac{p_h-p_m}{L_c},\quad u(0)=0,\quad u(h)=U.$$

$$Q_s=\frac{whU}{2}-\frac{wh^3}{12\eta_sL_c}(p_h-p_m)-Q_\ell
      =A N-\frac{B}{\eta_s}(p_h-p_m)-Q_\ell.$$

$$A=\frac{wh\pi D\cos\phi}{2},\qquad B=\frac{wh^3}{12L_c}.$$

| 기호 | 의미·단위 |
|---|---|
| D,P_s,L_a,L_c,w,h,δ | 스크루 직경, 1회전 나선 lead, 축방향 계량길이, 펼친 나선 길이, 유효 폭, 깊이, 플라이트 간극 [m] |
| φ | 원주방향 기준 나선 각 [rad] |
| U,u,y | 이동 배럴의 나선 성분 속도, 유동속도 [m/s], 벽 사이 좌표 [m] |
| N | 실제 스크루 속도 [rev/s] |
| p_h,p_m | 동일 압력 기준을 사용한 끝 및 입구 압력 [Pa] |
| η_s | 용융 점도 [Pa·s] |
| A,B | 견인 용량 [m³/rev], 기하 전도 계수 [m³] |
| Q_s,Q_ℓ | 순 토출 및 순 누설 체적유량 [m³/s] |

양의 압력 상승이면 두 번째 항이 이송을 줄인다. 음의 압력 상승이면 그 항이 이송을 돕는다. 누설은 별도 저항 요소 또는 검증된 순 누설량으로 표현하고 임의 상수를 넣지 않는다. \(Q_\ell=0\)은 첫 단위시험 가정이다. 회전 배럴 근사는 Rauwendaal, Osswald, Tellez, Gramann (1998), International Polymer Processing 13(4), 327–333, https://doi.org/10.3139/217.980327 에서도 검토됐다. 이 연구의 공개 초록은 선행 연구가 보고한 차이와 근사 사용의 정당화를 논의한다. 전문 not found; 12% 등의 선행 비교 수치를 전체 장비의 보장오차로 채택하지 않는다.

[조건부] 실제 수지에서는 독립 유변 측정에서 power law를 적합할 수 있다.

$$\tau=K(T)|\dot\gamma|^{n-1}\dot\gamma,\qquad
\eta(\dot\gamma,T)=K(T)|\dot\gamma|^{n-1}.$$

τ [Pa], γ̇ [s⁻¹], K [Pa·s^n], n [무차원], T [K]. 0<n<1인 전단박화 근사이며 측정한 전단율/온도 범위에 한정한다. 실무 측정 예: Alzarzouri and Skočilas (2023), Manufacturing Technology 23(6), https://doi.org/10.21062/mft.2023.103 ; https://mt.ujep.cz/pdfs/mft/2023/06/18.pdf . 유변계 벤더의 power law/Carreau 적합 및 보정 기능: https://www.anton-paar.com/?L=9&document=72528&eID=documentsDownload .

초기 공학적 근사로 \(\dot\gamma_s=|U|/h\)를 사용하고 \(\eta_s=K(T_m)\dot\gamma_s^{n-1}\)를 위 식에 넣는 방법은 가능하나, 이는 회전으로 생긴 대표 전단율의 점도를 고정하는 **프로젝트용 근사**일 뿐이다. 일반적인 전단박화 유체에서 견인과 압력 유동을 서로 독립적으로 선형 중첩할 수 없다. 배압이 크거나 N→0인 경우 이 근사가 특히 의심되므로, 기존 보고서의 결합 전단응력 적분(M1의 정교 모드) 또는 실측 M0로 전환한다. 근거 및 상세 유도: https://doi.org/10.3390/polym14050875 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M123/webgpt.md . 보편 허용 배압/회전수 비: not found.

온도 이동은 n을 고정하고 독립 실험으로 정한 경우에만 다음 형태를 후보로 둔다.

$$K(T)=K(T_r)\exp\left[\frac{E}{R_g}\left(\frac1T-\frac1{T_r}\right)\right].$$

E [J/mol], R_g [J/(mol·K)], T,T_r [K]. 실험이 점도 η의 온도 의존성만 제공하고 n도 온도에 따라 달라진다면 그 E를 K에 그대로 대입하지 않는다. 서로 다른 n의 K는 단위 자체가 다르므로 로그 K 보간을 할 때도 기준 전단율을 명시하거나 \(\eta(\dot\gamma,T)\) 자체를 보간할 것을 권고한다. 산업 설비에서의 온도별 적합 사례와 온도 의존성 자료: https://doi.org/10.21062/mft.2023.103 .

### 2.3 다이 저항과 유변계 측정식

실제 다이의 전체 압력손실은 straight land만의 압력손실과 다를 수 있다. 수축부/어댑터/스크린팩이 포함된 센서 측정값에는 해당 저항이 함께 반영된다. 벤더 자료의 하드웨어 설명: https://www.dynisco.com/userfiles/files/The_Screw_and_Barrel_System.pdf . ISO의 모세관·슬릿 시험 및 보정 범위: https://www.iso.org/standard/80003.html ; https://standards.iteh.ai/catalog/standards/iso/5c71eff0-f811-4758-9125-b6f21664a7b6/iso-11443-2021 .

완전 발달, 등온, 무미끄럼, 원형 land에서의 유도식(위 유변시험 관계에 기반):

$$Q_{d,\rm round}=\frac{\pi n R_d^3}{3n+1}
   \left(\frac{R_d\Delta p_d}{2L_d K(T_d)}\right)^{1/n}.$$

$$Q_{d,\rm slit}=\frac{2W n}{2n+1}
   (H/2)^{2+1/n}
   \left(\frac{\Delta p_d}{L_d K(T_d)}\right)^{1/n}.$$

R_d [m] 원형 반경, L_d [m] land 길이, W [m] 슬릿 폭, H [m] 전체 슬릿 간격(W≫H), Δp_d [Pa] 다이의 양의 압력 강하, Q_d [m³/s]. n=1이면 각각 \(\pi R_d^4\Delta p_d/(8\eta L_d)\), \(WH^3\Delta p_d/(12\eta L_d)\)로 환원된다. 출처: 위 ISO 시험 및 기존 보고서에서 검토한 https://doi.org/10.3390/polym17202782 . 이 수식을 적용하는 것 자체가 복잡한 상업용 다이의 검증은 아니다.

독립 유변측정에는 다음 정의를 사용한다(원형 및 넓은 슬릿, 완전 발달된 압력강하로 보정한 Δp, power law의 Rabinowitsch 보정).

$$\tau_{w,r}=\frac{R_d\Delta p}{2L_d},\quad
\dot\gamma_{a,r}=\frac{4Q}{\pi R_d^3},\quad
\dot\gamma_{w,r}=\frac{3n+1}{4n}\dot\gamma_{a,r}.$$

$$\tau_{w,s}=\frac{H\Delta p}{2L_d},\quad
\dot\gamma_{a,s}=\frac{6Q}{WH^2},\quad
\dot\gamma_{w,s}=\frac{2n+1}{3n}\dot\gamma_{a,s},\quad
\eta=\tau_w/\dot\gamma_w.$$

τ_w [Pa], γ̇_a,γ̇_w [s⁻¹], η [Pa·s], Q=G/ρ_melt. Bagley 입구손실 보정은 고정 유량 및 반경에서 길이가 다른 다이의 압력손실을 비교하여 입구에 해당하는 절편을 구하는 방법이다. 벽 미끄럼이 유의하면 위 계산은 겉보기 점도일 수 있다. 출처: https://standards.iteh.ai/catalog/standards/iso/5c71eff0-f811-4758-9125-b6f21664a7b6/iso-11443-2021 ; https://www.anton-paar.com/?L=9&document=72528&eID=documentsDownload ; https://doi.org/10.3390/polym17202782 .

실제 설비에는 독립 다이 시험으로 얻은 \(\Delta p_d=C_d G^n\) 또는 일반 단조 보간표를 채택할 수 있다. 여기서 G [kg/s], C_d [Pa/(kg/s)^n], n 무차원이며 C_d는 수지/온도/다이 식별자별 회귀값이다. 압력손실에 이미 스크린을 포함해 적합했으면 같은 스크린을 추가 직렬 저항으로 중복 계산하지 않는다. 이는 현장용 모델링 제안이다. 다이 특성곡선의 벤더 근거: https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf .

### 2.4 운영점 근 찾기와 제품/유틸리티 장부

질량 보존(직접 유도):

$$F(p_h)=G_s(N,p_h;\mathcal R_c)-G_d(p_h-p_o;\mathcal R_d)=0.$$

양쪽이 체적유량 식이면 \(G_s=\rho_s Q_s,\ G_d=\rho_d Q_d\), 밀도는 각각 해당 용융 상태의 값이다. p_o [Pa]는 지정 출구압. 스크린 등 직렬 저항은 공통 G에 대해 \(\Delta p_{\rm total}=\sum_j\Delta p_j(G)\)로 합친다. 측정된 압력 경계 및 장비 허용범위 안에서 양의 해를 bracket하고 근을 구한다. 교점이 없거나 복수 또는 외삽이면 정상 운전점 성공으로 반환하지 않는다. 기어펌프가 있으면 펌프의 제어 조건과 공급 한계 추가. 근거: https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf ; https://maag.com/accessories/maax-pc/ .

정상구간에서 프로젝트의 이산 시간 회계(직접 유도):

$$\Delta m_k=G_k\Delta t_k,\quad m_{k+1}=m_k+\Delta m_k,\quad
\Delta E_k=P_{{\rm el},k}\Delta t_k.$$

$$\mu_{\rm line}=G/v_{\rm line},\qquad
SEC=\frac{\sum_k P_{{\rm el},k}\Delta t_k/3.6{\times}10^6}
{\sum_k G_k\Delta t_k}\quad [\mathrm{kWh/kg}].$$

Δt [s], Δm [kg], ΔE [J], P_el [W], v_line [m/s], μ_line [kg/m] (v_line>0), SEC의 분모는 동일 측정창의 압출 질량이다. 양품 kg 기준 SEC는 별도 지표로 명명한다. 구동·가열·냉각·기어펌프 등 어느 전력이 포함되는지 계약에 넣는다. 이 정의는 프로젝트 제안이며 전기계측값이 없을 때 \(pQ\)를 전체 설비 전력으로 대체하지 않는다. SPE는 동력과 생산량 동시 계측을 권고하며 OPC 40084-2는 라인의 에너지, 제품중량 및 속도 항목을 제공한다. 출처: https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf ; https://reference.opcfoundation.org/specs/OPC-40084-2/full .

공정 단위품에 물질변화가 필요한 경우에는 정상 토출 질량을 가상 버퍼에 누적하고 절단/인취 모듈로 넘긴다. 이송 질량과 양품 질량을 구별한다. 시동·속도 전환 구간은 steady=false 또는 별도 동특성 모델로 처리하고 정상 지도만으로 순간 토출량을 보장하지 않는다.

## 3. (c) 실무 수치, 계수의 측정 조건 및 유효 범위

### 3.1 ISO 11443 계측 허용범위와 공정 적용 시 유의점

ISO 11443:2021의 공개 목록 및 일부 조항 미리보기에서 확인한 유변계 요구사항이다. 완전한 유료 전문 및 최신 개정·정오표의 완전한 규격 적합성 검토는 not found. 출처: https://www.iso.org/standard/80003.html ; https://standards.iteh.ai/catalog/standards/iso/5c71eff0-f811-4758-9125-b6f21664a7b6/iso-11443-2021 .

| 항목 | 공개 조항에서 확인한 값 | 의미 |
|---|---|---|
| 측정 범위 | 점도 약 10–10^7 Pa·s, 전단율 1–10^6 s⁻¹ | 방법의 포괄 범위, 특정 수지/시험기의 실제 유효 영역이 아님 |
| 모세관 | 직경 허용차 ±0.007 mm, 길이 ±0.025 mm, 대표 직경 0.5–2 mm | §5.1.3, 제조 다이의 보편 허용공차가 아님 |
| 비교용 슬릿 | gap ±0.007 mm, 폭 ±0.01 mm, 길이 ±0.025 mm, 입구각 ±1° | §5.1.4, 해당 시험 다이에 대한 조건 |
| 온도 ≤200°C | 공간 방향 설정 차 ±1°C, 시간 변동 ±0.5°C | §5.2 Table 2 |
| 200°C 초과 300°C 이하 | 각각 ±1.5°C, ±1°C | §5.2 Table 2 |
| 300°C 초과 | 각각 ±2°C, ±1.5°C | §5.2 Table 2 |
| 온도측정 | 가능하면 모세관 전방 10 mm 이내, 용융물 가까운 금속벽 거리 1.5 mm 이내; 판독 0.1°C, 기준기 ±0.1°C | §5.3의 시험기 설치·계측 조건 |
| 압력측정 | 모세관 입구 상류 가능하면 20 mm 이내; 용량의 1–95% 명목 범위; 최대 허용오차는 full scale의 1% 이하이면서 측정값의 5% 이하 | §5.4, 슬릿 압력탭/보정과 함께 검토 |

이 요구값은 유변시험의 측정 조건이며 생산설비 허용 압력, 온도 안정도 및 전체 시스템의 불확도를 대신하지 않는다. 예를 들어 반경에 민감한 다이의 경우 공차를 무시할 수 없다. 원형 power-law 식에서 다른 변수 고정 시

$$\frac{\partial\ln Q}{\partial\ln R_d}=3+\frac1n.$$

따라서 n=0.4라고 가정한 예에서 반경 1%의 작은 상대오차는 약 5.5% 유량 상대오차로 전달된다(수식에서 직접 유도한 가상 예, 공차 표준이 5.5% 유량오차를 허용한다는 뜻이 아니다). 압력 역류항은 뉴턴 평행판에서 h³에 비례한다. 다이 wear epoch, 형상 버전, 실제 측정 gap을 저장해야 하는 이유이다.

### 3.2 벤더 유변계의 구체적인 운전창

Anton Paar/Brabender, Measuring and Processing Die Heads(발행연도/개인 저자 not found), 벤더 제품 기술자료. 공개 파일의 기하·전단율 범위 표: https://www.anton-paar.com/?L=9&document=72528&eID=documentsDownload .

| 다이 유형/예시 기하(mm) | 벤더 제시 전단율 범위(s⁻¹) |
|---|---:|
| 슬릿 20×0.8×160 | 20–1,000 |
| 슬릿 20×2×160 | 4–100 |
| 원형 Ø1, 길이 15/20/30 | 500–20,000 |
| 원형 Ø2, 길이 20/30/40 | 70–3,000 |
| 원형 Ø3, 길이 18/24/30 | 30–800 |
| 원형 Ø4, 길이 24/32/40 | 8–350 |

이는 특정 시험 다이 옵션의 벤더 제시 범위다. 수지·온도·압력 한계에 따라 실제 도달 범위는 달라진다. 위 표의 전단율은 ISO 전체 적용범위와 같지 않으며 각 항목의 정밀도, 점도 및 전단율의 실제 조합별 보증범위: not found. 공개 기술자료는 Bagley/Rabinowitsch 및 power law/Carreau 관련 기능을 설명한다. PDF 화면 판독 실패로 위 값은 추출된 표를 사용했다.

### 3.3 산업용 압출기와 슬릿 다이에서 측정한 수지 계수

Alzarzouri and Skočilas (2023), Manufacturing Technology 23(6), doi 10.21062/mft.2023.103. 상용 BOCO EB-L30 단축 압출기와 계측 슬릿으로 실제 공정에 가까운 유변값을 측정한 사례로 채택한다(학술 이론의 반복이 아닌 계측 실무 사례). https://doi.org/10.21062/mft.2023.103 ; https://mt.ujep.cz/pdfs/mft/2023/06/18.pdf .

측정 장치: 스크루 직경 30 mm, L/D=30, 슬릿 폭 20 mm, gap 1 mm, 길이 155 mm, 두 Dynisco MDT460F 압력센서 간격 130 mm, 온도 210/220/230°C, 5–130 rpm에서 증가/감소 방향 시험 및 회전수별 두 샘플. 시험 장치/방법 절과 Tables 1,3 참조. 출처: 위 논문.

Table 3의 power-law 적합값(원문 ± 표기를 보존하되 그 통계적 정의는 not found):

| 수지 | 온도(°C) | n | K (Pa·s^n) |
|---|---:|---:|---:|
| HDPE Liten MB61 | 210 | 0.73 ± 0.02 | 1,794 ± 1 |
| HDPE Liten MB61 | 220 | 0.74 ± 0.01 | 1,595 ± 1 |
| HDPE Liten MB61 | 230 | 0.76 ± 0.02 | 1,345 ± 1 |
| PP Mosten GB107 | 210 | 0.40 ± 0.01 | 6,289 ± 1 |
| PP Mosten GB107 | 220 | 0.44 ± 0.01 | 4,557 ± 1 |
| PP Mosten GB107 | 230 | 0.45 ± 0.01 | 4,099 ± 1 |

출처: https://mt.ujep.cz/pdfs/mft/2023/06/18.pdf (Table 3). 초록에서 HDPE n이 0.72/0.73/0.76으로 서술된 부분과 표 값 0.73/0.74/0.76 사이 차이가 있어 표를 우선 기록했다. 원 데이터의 재회귀로 해결하지 못했으므로 not found. Table 1에 220°C의 용융 밀도 PP 741.6±5.4 kg/m³ 및 HDPE 743.6±2.8 kg/m³가 보고된다. Table 4에는 점도 조건별 온도 의존성 에너지 HDPE 약 3.68–10.93 kJ/mol, PP 약 3.33–19.09 kJ/mol 사례가 제시되지만, 이 값은 해당 실험의 조건 의존적인 점도 결과이지 일반 K 이동계수가 아니다. 출처: 동일 PDF Tables 1,4. 그림 화면 조회 실패; 원시 전단율/응력 쌍, 계수 공분산, ± 값의 신뢰구간 정의, 센서별 교정성적서: not found.

따라서 여기서 인용할 수 있는 것은 이 두 재료 및 세 온도의 수치 예뿐이다. 전체 HDPE/PP의 n 범위, 전체 장비별 A/B 보편범위, 벽 미끄럼 계수의 보편범위: not found.

### 3.4 압력센서 사양과 실측 불확도의 차이

Dynisco, PT460E datasheet(파일 표기 0717; 정확 발행일/개인 저자 not found), 벤더 사양. https://www.dynisco.com/userfiles/files/pt460e_datasheet_0717.pdf .

| 항목 | 벤더 사양 예 |
|---|---|
| 합성 정확도(선형성·반복성·히스테리시스 포함) | ±0.5% FSO |
| 반복성 | ±0.2% FSO |
| 용융 접촉 diaphragm 온도 | 최대 400°C |
| 온도에 따른 영점 변화 | 최대 45 psi/100°C (약 3.10 bar/100°C) |
| 압력 범위 옵션 | 0–500 psi부터 0–30,000 psi까지 |
| R-cal | 80% 출력, ±1% FSO |

FSO는 full-scale output에 대한 사양 표현이다. 합성 정확도와 그 구성 항목인 반복성을 중복 합성하지 않는다. 이 값은 PT460E 사례이며 MDT460F나 다른 연구에 사용된 트랜스듀서의 정확도로 옮기지 않는다. 설치 후 실제 오차, 열구배와 재영점, 장기 드리프트, 교정 불확도는 별도다.

가상 계산 예: 300 bar FS의 센서가 ±0.5% FS 오차 범위를 가진다고 놓으면 압력 오차 범위는 ±1.5 bar이다. 25 bar 읽기에서는 읽기값 대비 6%다. ISO 11443의 위 공개 조항에서 1% FS와 5% 읽기 중 더 작은 허용범위는 min(3,1.25)=1.25 bar이므로 이 예는 단순 사양 비교에서 25 bar 시험에 충분하지 않을 수 있다. 300 bar가 PT460E의 특정 주문 가능한 명목 옵션이라는 주장이나 실제 검교정 합격 판정이 아니라 계산을 위한 가정이다. 실제 압출설비에서는 센서 선정 시 최저 압력도 고려해야 한다. ISO 근거: https://standards.iteh.ai/catalog/standards/iso/5c71eff0-f811-4758-9125-b6f21664a7b6/iso-11443-2021 .

압력차 Δp=p_1-p_2의 표준불확도:

$$u^2(\Delta p)=u^2(p_1)+u^2(p_2)-2\,\operatorname{cov}(p_1,p_2).$$

위 가상 300 bar 센서 두 개에 직사각 분포·독립이라는 추가 가정을 하면 ±1.5 bar 각각의 표준불확도는 1.5/√3 bar이고 차압의 표준불확도는 √2×1.5/√3≈1.225 bar이다. 단순 최악범위는 ±3 bar이다. 공통 온도 영향 및 같은 교정 기준에서 공분산이 발생할 수 있으므로 이 숫자를 실측 센서의 확정값으로 쓰지 않는다. 불확도 전파 원칙: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-4-type-b-evaluation-standard-uncertainty .

실제 계측 비교: Costa, Teixeira, Covas, Hilliou (2019), Fluids 4(2), 66, https://doi.org/10.3390/fluids4020066 . Table 1은 PT422A 등의 압력센서 범위와 민감도를 비교한다. Table 2의 150/180°C 비교에서는 센서 간 평균 압력 차이가 수%여도 산출 점도의 차이가 더 클 수 있는 사례가 보고된다. 점도는 압력차와 온도, 유량에 의존하기 때문이다. 이 연구의 센서별 수치는 해당 장비에 한정하고 아래 산업 토출곡선의 누락된 불확도를 대신 채우지 않는다.

### 3.5 제조사 운전범위 사례 및 실패 조건

| 현장 조건 | 보고된 사례/관행 | 모델에 미치는 영향 | 출처 |
|---|---|---|---|
| HDPE 파이프 | Qenos 기술 가이드의 예: 융점 약 134°C, 권고 head melt 약 190–200°C | 히터 설정값과 실제 용융온도, 수지 등급별 권고를 구별. 이 온도는 타 소재 범용값이 아님 | https://www.qenos.com/internet/home.nsf/%28LUImages%29/TG2Extrusion/%24File/TG2Extrusion.pdf |
| 높은 속도 | Dow–Barr의 63.5 mm LDPE 시험은 90/110 rpm에서 미용융 조각이 관측됨 | 질량유량만 맞아도 용융품질 합격 아님 | https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf |
| 홈 공급부 | Davis 등 1998, 배압에 대한 토출량 의존성이 일반 smooth bore와 다름 | 일반 선형 역류 모델을 장비 전체에 적용하지 않음 | https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf |
| 기어펌프 | MAAG MAAX PC는 펌프 입구압 제어 및 별도 펌프 제어를 제공 | 압출기 단독 곡선과 펌프–다이 관계를 분리 | https://maag.com/accessories/maax-pc/ |
| 고속 압출 | Christiano (2012), Davis-Standard의 63.5 mm, 40 L/D 고속 사례: 400–1200 rpm PP sheet 시험에서 용융온도 약 225→247°C, 고속에서 온도 및 용융 교란 관측 | 동일 수지라도 속도 증가에 따른 열수지 및 품질 제한을 separately 검증 | https://extrusion.4spe.org/wp-content/uploads/2019/01/2012-11-SPE-Extrusion-Division-Technical-Article.pdf |
| 압력제어 | Dynisco 노트는 압력 변화와 출력 변화의 연계를 설명 | 점도, 다이 상태가 달라지면 같은 압력이 같은 G를 보장하지 않음 | https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf |

각 출처에서 제시하는 수치는 해당 제품/시험 조건의 사례다. 보편 한계 회전수, 보편 용융 온도 또는 최고 배압을 생성하지 않는다. 임의의 배터리 슬러리, 고충전 금속 분말, 발포, 반응성 수지의 계수와 동일 모델 적용 가능성: not found. 장비의 최고 허용 압력·토크·온도는 장비 문서에 지정된 실제 값만 허용한다.

## 4. (d) 공개된 산업 성능곡선 및 실측 표

이번 관점에서는 자료를 A(고정 속도에서 다중 배압), B(다중 속도에서 여러 실제 정상점, 배압도 변화), C(고정 속도에서 배압 변화 사례), D(계측 사양만)로 나눈다. B를 A인 것처럼 주장하지 않는다. 원 그림/표 위치를 지정하며 원시 시계열과 공개 보고값을 구별한다.

### 4.1 Dow–Barr 공동 시험: 실제 kg/h 및 MPa의 공개 표(B)

Xiaofei Sun, Ryan A. Pratt, Mark A. Spalding, Jeffery A. Myers, Robert A. Barr, Aaron F. Spalding (2022), Melting Performance Analysis of a Single-Screw Extruder with a NSB Screw, SPE ANTEC 2022(공개 PDF 파일명 및 발표자료), https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf .

장치: 직경 63.5 mm, 21 L/D 단축 압출기; 상용 LDPE, MI 8.0 dg/min(190°C/2.16 kg), 보고된 밀도 0.918 g/cm³(용융 밀도로 대입하지 않음). NSB 스크루의 계량부 8D, 깊이 3.18 mm, lead 76.2 mm; conventional 스크루 계량부 7D, 깊이 3.18 mm, lead 63.5 mm. 설정온도 160/200/210°C 및 하류 210°C; 측정 용융온도는 아래 표와 다르다. 해당 문서 시험 방법 및 Tables 1–2 출처.

Table 1. NSB 스크루 공개 실측 정상점:

| rpm | 질량 토출량 kg/h | 비토출량 kg/h/rpm | 실제 melt °C | 토출측 압력 MPa |
|---:|---:|---:|---:|---:|
| 30 | 26.2 | 0.87 | 208 | 2.8 |
| 50 | 42.8 | 0.86 | 204 | 3.5 |
| 70 | 58.0 | 0.83 | 202 | 4.2 |
| 90 | 74.3 | 0.83 | 201 | 4.8 |
| 110 | 90.6 | 0.82 | 194 | 5.5 |

Table 2. conventional 스크루 공개 실측 정상점:

| rpm | 질량 토출량 kg/h | 비토출량 kg/h/rpm | 실제 melt °C | 토출측 압력 MPa |
|---:|---:|---:|---:|---:|
| 30 | 24.5 | 0.82 | 207 | 2.5 |
| 50 | 39.1 | 0.78 | 207 | 3.2 |
| 70 | 53.9 | 0.77 | 205 | 3.8 |
| 90 | 69.2 | 0.77 | 203 | 4.2 |
| 110 | 83.5 | 0.76 | 195 | 5.2 |

모든 표 값의 출처: https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf (Tables 1,2). 페이지 화면 조회 실패로 추출된 표를 이용하였다. 소수 자릿수는 불확도를 의미하지 않는다.

같은 PDF에서 계산된 견인 비토출량은 NSB 약 0.8, conventional 약 0.7 kg/h/rpm으로 설명되고, Figure 5의 축방향 압력 분포에서 계량부의 압력 하강이 나타나는 것이 설명된다. 이 경우 계량부 입구압을 0으로 놓고 헤드압 전체를 양의 역압으로 대입하면 부호를 잘못 취급할 수 있다. Figure 3의 압출물/용융 상태 관찰은 높은 속도의 미용융 조각을 보여 준다. 출처: 같은 PDF Figs. 3,5 및 논의. 실제 p_m·p_h의 원시 시계열, 각 점의 배압 밸브 개도 및 안정화 시간, 다이 독립 저항표, 압력·온도·저울의 교정 불확도: not found. 그러므로 이 표는 신규 독립 다이 교점 검증의 충분한 자료가 아니다.

계산한 비교 예(위 표에서 직접 계산, 장비별 현상만):

- NSB 30→110 rpm 사이 비토출량 0.87→0.82 kg/h/rpm; conventional 0.82→0.76. 고정된 회전당 토출량으로 처리하면 그 변화가 사라진다.
- 50 rpm에서 두 설비의 G 차는 42.8−39.1=3.7 kg/h, conventional 값 대비 약 9.46%. 다른 수지/스크루의 일반 효율 개선율이 아니다.
- 110 rpm에서 압출 kg/h가 증가했어도 Fig. 3의 관찰을 고려하면 모두 양품으로 집계할 근거가 없다. 실제 불량 질량 비율은 not found.

### 4.2 Madison Group의 smooth/grooved 비교: 실제 다중 속도·저항 시험(A 후보)

Bruce A. Davis, Paul J. Gramann, Maria del P. Noriega E., Tim A. Osswald (1998), Polymer Engineering & Science 38(7), 1199–1204, https://doi.org/10.1002/pen.10288 . Madison Group 공개 원고: https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf . 산업 컨설팅 조직 참여 실험으로 공급 방식 선택에 활용한다.

장치와 조건: 직경 45 mm, L/D 25, smooth bore와 8개 홈(길이 3.5D)을 가진 grooved feed의 대응 스크루 비교; 네 개 다이 저항과 네 개 속도 수준의 시험. 배럴 온도 설정은 5–10D에서 180°C, 10–14D에서 190°C, 14–18D에서 200°C, 18–25D에서 220°C. Tables 1–3의 장치/수지 조건 및 본문 참조. LDPE의 power-law 예 K=18,620 Pa·s^0.33, n=0.33 (200°C); 독립적인 계수 적합 전단율 구간 및 계수 불확도 not found. 출처: 위 공개 원고.

원문 Figure 3의 smooth bore 특성은 압력 상승에 따른 감소 경향, Figure 5의 grooved feed 특성은 일정 영역에서 약한 배압감도를 보고하며, Figure 6은 해당 시험에서의 토출량 비교를 제공한다. 원시 데이터 파일과 각 점의 압력/토출 숫자, 속도별 반복수·센서 교정 불확도: not found. 공개 원고 본문과 그림 설명은 확인했으나 전체 그래프를 화면에서 독립 수치화하지 못했다. 유료 Wiley 본문의 추가 확인도 제한되었다. 출처: https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; https://doi.org/10.1002/pen.10288 .

프로젝트 영향: grooved feed의 낮은 압력 민감도를 관측 범위 밖의 고압까지 외삽하지 않고, 공급·용융 한계를 포함한 설비 클래스 별도로 관리한다. Figure 3/5의 원본 점 좌표 및 계측 성적서 확보 전 수치 기반 합격 평가에는 사용하지 않는다.

### 4.3 CONEXTRU 출하 전 시험 사례(C)

Josef Dobrowsky (2024), Customised Extruders for All Cases, Extrusion International USA, 6/2024, 산업 매체의 벤더 기술기사. PDF: https://www.extrusion-info.com/upload/magazines/extr_int_usa/6-2024/files/assets/common/downloads/Extrusion%20International%206-2024-USA.pdf . 문서 내 그림 제목 EXTRUDER TEST OUTPUT OVER BACK PRESSURE @ SCREW SPEED로 찾을 수 있다.

공개 그림에서 확인된 출력 표기: 299, 299, 297, 296 kg/h. 대응 specific output 표기는 1.5, 1.5, 1.49, 1.48 kg/h/rpm이다. 압력 변화에 대한 출력 안정성을 확인하려는 실무 시험으로 볼 수 있다. 첫 값 대비 마지막 값의 감소는 (299−296)/299×100≈1.00%로 직접 계산된다. 정확한 각 압력 좌표, 실제 회전수 원본 축의 확인, 수지와 온도 상세, 압력센서/저울 불확도, 반복수, 원시 파일: not found. PDF 그림의 전체 화면 독립 판독이 불가능했으므로 추출된 숫자 표기 이상을 추정하지 않았다. 동일 그림의 압력차가 불명확하므로 kg/h/bar 기울기를 산출하지 않는다. 이는 단일 속도 시험의 공개 사례이며 다중 rpm 배압 곡선은 아니다.

같은 기사의 WARRANTY OUTPUT RATES C-SERIE 2024는 기종별 보증/카탈로그 수치를 제시한다. 카탈로그 수치와 FAT 측정값, 보증 조건, 현장 SAT에서의 품질 합격점은 다른 항목으로 보존해야 한다. 계약 전문 및 보증 수치의 수지별 조건 전체: not found. 출처: 위 기사.

### 4.4 Davis-Standard 고속 압출: 성능 한계와 품질 관측

John P. Christiano (2012), Davis-Standard, SPE Extrusion Division technical article, https://extrusion.4spe.org/wp-content/uploads/2019/01/2012-11-SPE-Extrusion-Division-Technical-Article.pdf . 63.5 mm, 40 L/D 고속 단축 압출기(375 kW 구동)에서 PP sheet, LDPE coating 등 서로 다른 용도를 비교한 사례다. 본문 및 도표의 조건은 해당 장비/수지에 한정한다. PP sheet 사례에서 400–1200 rpm의 속도 조건과 용융온도 225→247°C가 기술되며, 고속에서 용융 품질/온도 변동의 제약이 나타난다. 출처: 위 SPE 산업 기사. 전체 압력–유량 원시값과 계측 교정 불확도: not found.

압력변동의 허용 기준이 업체 기술기사에 언급되더라도 이것은 특정 공정의 운전 안정성 지표이지 센서 정확도와 동일하지 않다. 이 사례는 throughput이 높을 때도 정상 품질 운전점이 아닐 수 있다는 별도 검증용으로만 사용한다.

### 4.5 다중 배압 자료의 교차 확인(기존 보고서와 최소한의 중복)

기존 일반 보고서에서 확인한 Rathner et al. (2022), Polymers 14(3), 587, Figs. 4–5 및 Tables 2–4, https://doi.org/10.3390/polym14030587 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8838223/ 는 여러 회전수와 배압을 바꾼 공개 실험이므로 A형 데이터의 비교 기준으로 유지한다. 기존 보고서가 기록한 8개 속도×12개 배압, PP 수지 및 장비 조건은 원문 및 기존 문서에서 확인할 수 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M123/webgpt.md . 이번 관점에서는 이를 재정리하거나 수치화하지 않는다. 원시 반복 계량/압력 불확도의 완전한 공개 자료: not found.

### 4.6 공개 자료의 정확한 충족 상태

| 자료·위치 | 다중 속도 | 동일 속도별 배압 스윕 | 수치 확보 형태 | 계측 불확도 |
|---|---|---|---|---|
| Dow–Barr 2022 Tables 1–2, Figs. 3,5 | 예 | 표의 값은 각 속도 정상점; 독립 스윕 not found | 실측 표 | not found |
| Davis et al. 1998 Figs. 3,5,6, Tables 1–3 | 예 | 예, 본문 시험 설명 | 그림 위치, 전체 좌표 not found | not found |
| CONEXTRU 2024 그림 EXTRUDER TEST OUTPUT OVER BACK PRESSURE @ SCREW SPEED | 단일 시험 그림 | 배압 변화, 정확 좌표 not found | 추출된 출력 표기 | not found |
| Rathner 2022 Figs. 4–5 | 예 | 예 | 공개 그래프; 원시 파일 not found | 완전한 불확도 not found |
| Dynisco PT460E 사양 / Costa et al. 2019 Table 1–2 | 해당 없음 | 해당 없음 | 센서 사양/비교 | 해당 센서 또는 시험의 값만 |
| Alzarzouri & Skočilas 2023 Tables 1,3,4 | 예(유변계용) | 다이 유변시험이며 스크루 배압 지도는 아님 | 물성 적합표 | 원시 교정/통계 정의 not found |

각 자료의 URL은 §3.3–3.4 및 §4.1–4.5에 직접 명시했다. 결론: 압력–토출량 실측 수치와 다중 배압 곡선의 공개 위치, 별도 벤더 계측 사양을 확보했으나, 새로 찾은 단일 산업 자료에서 다중 rpm별 전체 원시 압력–유량 시계열, 완전한 입력 경계, 실제 센서 교정 및 측정 불확도를 동시에 확인하지 못했다. **not found.** 서로 다른 연구와 센서의 값을 합쳐 하나의 완전한 검증 데이터셋으로 만들지 않는다.

## 5. (e) 현장 인수시험식 held-out 검증 계약

### 5.1 공개 표를 이용한 제한된 재현 사례

Dow–Barr의 NSB 30/70 rpm 두 점만 사용하는 선형 운전점 보간을 먼저 구현하고 50 rpm을 보류점으로 놓는 재현 계획을 제안한다. 소재와 스크루는 동일하고 실제 하류 구성 및 온도 설정도 같은 시험 프로토콜이라는 조건에서만 보간한다. 데이터 위치 및 조건: https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf (Table 1). 원시 입력 시간 이력(속도 변경시각, 밸브 개도 이력, 실제 평형 시간 등)은 not found. 원문이 보고한 정상점 입력과 출력만 사용 가능하다.

본 조사에서 표의 50 rpm 실측값도 이미 읽었으므로 **새로운 블라인드 검증이 아니다.** 단지 구현의 데이터 처리 검산이다. 아래는 직접 계산한 예:

$$\widehat G_{50}=\frac{26.2+58.0}{2}=42.1\ {\rm kg/h},\qquad
e_G=42.1-42.8=-0.7\ {\rm kg/h}.$$

$$\widehat p_{50}=(2.8+4.2)/2=3.5\ {\rm MPa},\qquad e_p=0.0\ {\rm MPa}\quad\text{(표의 반올림 정밀도)}.$$

실측 42.8 kg/h, 3.5 MPa의 출처는 해당 Table 1이다. 이 예의 분모 42.8 kg/h에 대한 절대 상대유량오차는 약 1.64%이다. 독립 다이 저항으로 두 출력을 동시에 계산한 것이 아니라 두 정상점의 G와 p를 각각 보간한 것이다. 압력의 반올림 및 불확도 때문에 정확히 일치한다는 주장도 불가하다. 해당 값과 비교한 뒤 허용오차를 정하는 것은 금지한다. 이 재현점은 합격/실패가 아니라 retrospective, uncertainty_missing으로 등록한다.

### 5.2 신규 FAT/SAT 방식: 속도 전체를 숨기는 스크루 성능지도 시험

SPE 2006의 배압 변화 시험 절차에서 착안한 제안이다. 이 절은 아직 수행하지 않았으며 실제 장비와 현장 안전승인을 받기 전 수치 범위를 실행 명령으로 사용하지 않는다. 출처: https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf .

| 사전등록 항목 | 제안 내용 |
|---|---|
| 시험 자산 | 실제 단축 스크루 ID, 배럴 ID, 다이/시험밸브 ID, 동일 소재 등급/로트, 공급방식, 마모시점, 센서 교정 파일. 산업 63.5 mm LDPE 예는 참고일 뿐 그대로 이전하지 않음 |
| 훈련 조건 | 승인된 낮은 N_L 및 높은 N_H, 각각 같은 세 개 이상의 안전한 압력 수준 P_1…P_3. N_L<N_M<N_H. 예시 30/50/70 rpm은 §4.1의 관찰 범위에 근거한 설계 예이며 실제 기종의 승인 속도가 아님 |
| 보류 조건 | 중간 속도 N_M 전체 배압점의 G, 반복값 및 결과 통계 숨김. 각 수준 p_h 실제 측정값은 조건부 검증의 입력으로 허용 |
| 입력 시간 이력 | 초기 온도와 공급 상태, N(t), 배럴/다이 setpoint, 실제 T_m(t), 압력 수준 변경 시각, 센서 위치, 안정구간 시작/끝, 실측 p_h(t), 계량부 입구압(p_m)이 필요한 모델이면 실측값 |
| 안정화 | 훈련 운전으로 사전에 정의한 온도/압력/유량 안정구간 기준을 시험에도 고정. SPE 수집창 경험칙을 참고해 6분 정상구간 평균을 계획할 수 있으나 장비에 맞춰 훈련에서 확정하고 변경 금지 |
| 출력 | G_obs [kg/h], 품질/미용융 관측, 필요시 토크와 전력. 평가할 G는 독립 측정한 질량/시간 |
| 평가 | 반복점을 하나의 운전점 평균으로 정리한 뒤 각 점의 kg/h 잔차와 bias, RMSE, MaxAE, 불확도 및 허용범위를 보고. 시계열 샘플을 서로 독립 반복으로 과대 계산하지 않음 |
| 데이터 분리 | 모델 적합자에게 보류 토출량을 숨김. 입력과 출력 파일 별도 해시, 시간 분할보다는 전체 운전점/속도 분리. 모델과 판정 계약 고정 후 일회 공개 |

N 및 P의 실제 숫자·순서·안전한 조합, 사전 안정화 기준, 실험 담당자 및 승인된 허용오차: not found. 이 시험은 **압력을 입력으로 받은 조건부 유량 예측**이지 자유 운전점 검증이 아니다.

### 5.3 신규 자유 운전점 시험: 다이 변경을 통째로 보류한다

프로젝트 제안: 시험밸브로 얻은 훈련 스크루 지도와, 별도 유변계 또는 별도 저항시험으로 얻은 다이 D_A,D_B의 저항곡선을 각각 고정한다. 다이 D_B를 스크루에 설치한 실제 조합의 출력 데이터는 전부 보류한다. 해당 다이에 대한 별도 저항 시험 자체는 입력 물성/형상 데이터이므로 허용되지만 스크루와 결합한 시험 토출량으로 그 계수를 조정하지 않는다. 두 다이/세 속도라는 계획 크기는 표준 요구가 아니라 예시 설계다.

- 입력: 실측 N, 독립 다이 저항/형상, 소재·로트 및 독립 유변물성, 실제 T_m/T_d 또는 별도로 검증한 온도 모델, p_o, 필요시 p_m, 승인된 압력/토크 한계, 공급 상태, 안정구간 이력. **실측 헤드압 p_h 및 실제 토출량 G는 입력에 넣지 않는다.**
- 출력: 자유 교점의 G_hat [kg/h]와 p_h,hat [MPa], 정상상태 유효성 플래그. 실제 측정 G_obs, p_h,obs 및 제품 품질 관측을 독립적으로 평가한다.
- 다이 저항 측정, 실제 용융온도와 계량 및 센서 위치의 근거: https://www.iso.org/standard/80003.html ; https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf ; https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf .
- 기어펌프 없는 스크루–다이에서 우선 시행. 홈 공급부 또는 기어펌프가 있는 조합은 별도 검증 세트. 출처: https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; https://maag.com/accessories/maax-pc/ .

이 신규 시험의 실측 결과, 원시 입력 이력, 자유 운전점 모델의 합격 판정: not found. 향후 실행 계획만 제공한다.

### 5.4 오차 및 계측 불확도 계약(프로젝트 정의)

독립 보류 정상점 M개에서 y_i는 동일 단위의 측정값(G kg/h 또는 p MPa), ŷ_i는 예측값, e_i=ŷ_i−y_i이다.

$$Bias=\frac1M\sum_i e_i,\quad MAE=\frac1M\sum_i|e_i|,\quad
RMSE=\sqrt{\frac1M\sum_i e_i^2},\quad MaxAE=\max_i|e_i|.$$

$$ARE_i=100|e_i|/|y_i| \quad (|y_i|>y_{\min}).$$

ARE 분모는 해당 점의 측정값 절댓값이다. y_min은 사전 정의하고 미만의 점은 절대오차만 사용한다. 압력과 유량은 각각 MPa, kg/h로 보고한다. 모델 내부 수치 수렴 잔차(kg/s)와 관측 오차(kg/h)는 서로 다르다.

질량 계량의 독립 근사(질량과 시간 공분산이 없다는 가정에 한함):

$$u^2(G_h)\simeq 3600^2\left[
\frac{u^2(\Delta m)}{\Delta t^2}
+\frac{\Delta m^2u^2(\Delta t)}{\Delta t^4}\right].$$

실제 반복 및 교정 성적서, 저울 분해능, 용융온도/압력, 속도와 기하, 유변계 계수 공분산을 함께 기록한다. 일반 입력 벡터 x와 모델 민감도 J에 대해

$$u_c^2(y)=J\Sigma_x J^\mathsf{T},\quad U=k\,u_c.$$

Σ_x는 입력 공분산, J는 출력의 편미분, k는 포함인자, U는 출력과 같은 단위의 확대불확도이다. 예측과 측정이 공통 입력을 사용하면 잔차 불확도에 공분산을 포함한다. 센서 FS 정확도 사양을 그대로 95% 확대불확도로 사용하지 않는다. 출처: NIST TN 1297, 1994, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty . 해당 산업 데이터의 완전한 측정 불확도는 §4에서 not found로 분류했다.

### 5.5 합격 허용오차를 결과 보기 전에 고정

압출 생산계획이 필요한 정확도와 제품의 단위길이 질량 허용차를 이용한다. ASME V&V 20의 검증점 및 비교 불확도 원칙은 참조할 수 있으나 일반 압출기 허용오차를 제공하지 않는다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 구체적인 산업 전반 합격 수치: not found.

프로젝트 제안:

1. 생산계획 허용 질량오차 δm_allow [kg]와 계획창 Δt_plan [s]로 \(T_G=3600\,\delta m_{\rm allow}/\Delta t_{\rm plan}\) [kg/h]를 산정한다. 만약 고정 선속 v [m/s]에서 단위 길이 허용오차 δμ [kg/m]가 제한이라면 \(T_G=3600v\,\delta\mu\)를 별도 산정하고 두 요구 중 엄격한 것을 선택한다. 제품 단위길이 중량/속도 항목에 대한 근거: https://reference.opcfoundation.org/specs/OPC-40084-2/full . 예를 들어 계획창 600 s에 가상의 허용 생산량오차 0.5 kg를 둔다면 T_G=3 kg/h이다. 이것은 단위 계산 예로 실제 표준이나 TAKT의 확정 허용오차가 아니다.
2. T_p [MPa]는 운전점 압력 한계까지의 허용 안전 여유와 품질 민감도에서 별도로 산정한다. 시뮬레이터 압력 예측을 설비 안전제어 대체품으로 쓰지 않는다. T_p 실제값 not found.
3. 시험 전에 승인된 허용오차 T_G,T_p, RMSE/최대오차/편향 한계, 포함인자 및 불확도 평가, 최소 유량 분모, 원시 데이터 버전, 입력 이력, 모델 코드/계수 해시를 등록한다.
4. 보수적 예시 판정: \(|e_i|+U_i\le T\)이면 통과, \(|e_i|-U_i>T\)이면 실패, 그 외는 미결. 이 규칙은 프로젝트가 제안하는 guard band이며 ASME/ISO가 압출기의 유일 합격 규칙으로 지정한 것이 아니다. 불확도 미확인 시 원칙적으로 미결이다.
5. 유량·압력 합격, 에너지 예측 합격, 양품 상태 합격을 각각 표시한다. §4.1의 미용융 사례처럼 유량 일치만으로 양품 질량을 인정하지 않는다. 출처: https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf .

## 6. 실무 모델을 공통 물리 엔진에 등록할 때의 차이

### 6.1 추천 데이터 구조와 상태

제안 ID extrusion.single_screw.steady_practice.v1. 장비 구성에 따라 다음 하위 모델을 선택한다.

| 모델 | 필요한 자료 | 출력 및 증거 수준 |
|---|---|---|
| M0 measured_screw_map + measured_die_map | 독립 성능지도 및 다이 저항, 실제 N,T, 소재/설비 버전 | 해당 장비의 조건부 예측. 자유 운전점 hold-out 전 calibration_only |
| M1 drag_pressure + measured_rheology | 단순 계량 형상, 입구압, 실제 온도, 독립 K,n 또는 점도곡선, 다이 형상 | 초기 설계 해, 선형/비선형 근사 가정 명시 |
| M2 grooved_or_feed_limited | 홈 공급부 등급/수지/실측 지도 또는 별도 공급 모델 | 배압감도 실제 데이터에 제한 |
| M3 screw_pump_die | 스크루 지도, 펌프 속도·입출압, 다이 저항, 공급 한계 | 펌프 제어 경계를 별도 모델링 |
| missing / out_of_domain | 재료/기하/센서/운전 상태 누락, 미검증 전환상태 | 추정 실패 또는 낮은 신뢰도의 명시적 출력; 정상 합격으로 처리하지 않음 |

설비 유형 구분의 근거: https://www.dynisco.com/userfiles/files/The_Screw_and_Barrel_System.pdf ; https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; https://maag.com/accessories/maax-pc/ . 위 ID 및 상태명은 본 프로젝트 제안이다.

하나의 운전점 출력에 다음 provenance를 저장한다.

- model_id, code_version, geometry_version, screw_id, barrel_id, die_id, resin_grade, lot_id, feed_mode, wear_epoch;
- measured_input / setpoint / inferred_input / missing으로 구분된 입력, 원단위와 SI 환산, 압력 기준, 센서 위치, 시간 동기화;
- curve_source_url, figure/table, raw_file_hash(없는 경우 not found), valid_domain, calibration/test split, 불확도 및 판정 계약;
- G_hat, p_h_hat, mass_increment, energy_increment, balance_residual, steady_flag, quality_flag, extrapolation_flag.

EUROMAP 데이터 모델의 기계 식별/공정변수 범위를 참고한다. https://reference.opcfoundation.org/specs/OPC-40084-3/6 ; https://reference.opcfoundation.org/specs/OPC-40084-2/full . 상태 저장·복원은 물리 시간 및 동일 입력 replay를 지원하도록 제안한다.

### 6.2 우선 구현 검증과 현실 검증을 나눈다

프로젝트 단위시험(설계 제안):

- 뉴턴/등온/넓은 채널 한계에서 Δp_s=0이면 drag flow만 남고, 양의 압력 상승에서 G 감소, 압력 하강이면 도움을 주는 부호를 검산한다.
- 다이 원형/슬릿 식에서 n=1로 환원, 직렬 압력 손실과 질량 유량 연속 확인, 단위 변환 및 비토출량 분모 검산.
- 센서 고장·압력 기준 불일치·비충전 상태·금지 외삽·정상 해 없음은 오류 상태. 동일 지도를 저장/복원하면 동일 입력에서 동일 출력.
- N 변화가 있어도 고정 다이의 정상 교점에서 순간적 이동을 단정하지 않고, 준정상 구간 판정 또는 별도 동특성 모델을 호출.
- 훈련지도 재현, 속도 전체 hold-out, 신규 다이 전체 hold-out, 홈 공급 및 미용융 상태의 부정 사례를 서로 다른 검증 단계로 등록.

근거: §2의 보존 유도식 및 SPE 시험 https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf ; Dow–Barr 품질 사례 https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf . 코드 구현 및 실제 홀드아웃 실행은 이번 조사에서 하지 않았다. 상태는 research_candidate / evidence_partial이며 independent_validated가 아니다.

## 7. 표준·현장·학술 모델의 간극과 이번 조사에서 남은 증거

| 문제 | 현장 자료가 말해 주는 것 | 말해 주지 않는 것 |
|---|---|---|
| 성능 보증 | SPE 성능시험, CONEXTRU 출력 안정성 사례 | 모든 수지·다이의 보증 곡선 및 계약 상세 |
| 계측 표준 | ISO 11443의 유변시험 및 IEC 열전대 요구 | 완성된 생산설비의 모든 센서/설치 오차 |
| 장비 연결 | EUROMAP/OPC의 데이터 구조 | 센서 유무, 교정 상태, 물리 모델의 정확성 |
| 압력제어 | 벤더 압력–유량 관계 및 MAAG 제어 구조 | 동일 압력이 동일 유량/품질을 항상 보장한다는 근거 |
| 실측 토출량 | Dow–Barr Tables 1–2 등 정상점 | 양품률, 실제 용융분율, 모든 입력 이력 및 불확도 |
| 독립 유변물성 | 상용 슬릿 장치에서 두 수지의 K,n 및 온도 사례 | 전체 수지·첨가제·복합체에 일반화 가능한 계수 |
| 보류 시험 | 공개 표의 재현 검산 및 신규 시험 설계 | 본 모델이 이미 독립 자유 운전점 시험에 합격했다는 증거 |

각 행의 출처: §1–5의 해당 표준 및 벤더/산업 보고서. 이번에 공개 자료에서 추가 확보하지 못한 항목은 명시적으로 다음과 같다: 완전한 산업 다중 속도·배압 원시 표/교정성적서의 조합 not found; 일반화 가능한 회귀 A,B,c 및 누설 계수 not found; 실제 TAKT 장비의 스크루/다이 기하, 수지 로트, 공급 방식, 센서 교정자료 및 허용오차 not found; 안전한 최고 rpm/배압의 보편값 not found; 전환 동특성의 보편 시정수 not found; 신규 held-out 실측 합격 not found. 기존 보고서의 공개 XLSX를 이번에 다시 검산하지 않았다. 일부 PDF 화면 확인 실패, 표준 유료 전문 미열람, 산업 매체의 압력축 좌표 미확보도 제한으로 남긴다.

## 8. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL

| ID | 변경 권고 | 출처 URL |
|---|---|---|
| P01 | 장비가 이미 있으면 직접 측정한 스크루 성능지도와 독립 다이 저항의 교점을 우선 사용 | https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf ; https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf |
| P02 | 실측 rpm, ScrewId/BarrelId, Throughput/SpecificOutput, 실제 용융온도·압력, 단위 및 결측을 공통 계측 계약으로 | https://www.euromap.org/euromap84 ; https://reference.opcfoundation.org/specs/OPC-40084-3/6 ; https://reference.opcfoundation.org/specs/OPC-40084-2/full |
| P03 | MFR/MVR와 독립 유변계 점도를 분리하고 표준의 기하·온도·압력 조건을 기록 | https://www.iso.org/standard/83905.html ; https://store.astm.org/d1238-26.html ; https://www.iso.org/standard/80003.html ; https://store.astm.org/d3835-26.html ; https://standards.iteh.ai/catalog/standards/iso/5c71eff0-f811-4758-9125-b6f21664a7b6/iso-11443-2021 |
| P04 | power-law 계수는 해당 재료·전단율·온도에서만 사용, 독립 유변계 보정 및 측정 가능한 범위를 검사 | https://doi.org/10.21062/mft.2023.103 ; https://www.anton-paar.com/?L=9&document=72528&eID=documentsDownload |
| P05 | 양의 헤드압을 자동으로 계량부의 양의 압력 상승으로 취급하지 않으며 기하 기반 견인–역류 모델과 경험지도를 구분 | https://www.dynisco.com/userfiles/files/The_Screw_and_Barrel_System.pdf ; https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf |
| P06 | grooved feed 및 별도 기어펌프 설비는 별도 토폴로지/지도와 운전 한계로 관리 | https://doi.org/10.1002/pen.10288 ; https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; https://maag.com/accessories/maax-pc/ ; https://reference.opcfoundation.org/specs/OPC-40084-5/full |
| P07 | 센서 FS 사양·열 영점·교정과 실제 불확도를 구별, 낮은 압력에서도 읽기값 대비 정확도 점검 | https://www.dynisco.com/userfiles/files/pt460e_datasheet_0717.pdf ; https://doi.org/10.3390/fluids4020066 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| P08 | Dow–Barr Tables 1–2의 신규 산업 정상점으로 데이터 처리 검산, 높은 토출량과 정상 용융을 분리 | https://robertbarr.com/pdfs/MELTING-PERFORMANCE-ANALYSIS-OF-A-SINGLE-SCREW-EXTRUDER-WITH-A-NSB-SCREW-ANTEC-2022.pdf ; https://extrusion.4spe.org/wp-content/uploads/2019/01/2012-11-SPE-Extrusion-Division-Technical-Article.pdf |
| P09 | 공개 배압 곡선은 Davis Figs.3,5 및 기존 Rathner Figs.4–5를 사용하되 원시값·불확도 미확보를 숨기지 않음 | https://madisongroup.com/wp-content/uploads/2022/09/spe-grooved.pdf ; https://doi.org/10.3390/polym14030587 |
| P10 | 출하 성능/카탈로그/현장 시험 데이터를 각각 구분하고 압력곡선의 정확한 좌표가 없으면 기울기 계산 금지 | https://www.extrusion-info.com/upload/magazines/extr_int_usa/6-2024/files/assets/common/downloads/Extrusion%20International%206-2024-USA.pdf |
| P11 | 독립 속도 보류와 신규 다이 보류를 분리하고 자유 교점 시험에서 헤드압과 유량을 동시에 숨김 | https://extrusion.4spe.org/wp-content/uploads/2019/01/Vol33-01-06-Extruder-Screw-Performance-Characterization-SPE-Extrusion-Division-1-0-Wiki.pdf ; https://www.dynisco.com/userfiles/files/Datasheets/closed_loop_pressure_control_for_the_extrusion_process_1_.pdf |
| P12 | 허용 질량·압력오차를 사용 목적에서 사전 도출, 불확도 및 미결 구간 등록, 실제 합격 전 정확도 인증 금지 | https://reference.opcfoundation.org/specs/OPC-40084-2/full ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
