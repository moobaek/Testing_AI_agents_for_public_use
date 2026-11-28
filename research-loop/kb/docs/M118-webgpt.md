---
id: M118-webgpt
question_id: M118
domain: manufacturing-processes
source: webgpt
title: 팔레트 직선 이송의 이동 시간과 정지 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PALLET_TRANSFER 행의 공정 모델·실측 연결 한계
---
# M118 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M118 연구 보고서 — 직선 팔레트 이송의 사이클 시간과 정지 위치 오차를 위한 축약 물리 모델

조사일: 2026-11-28. 연구 대상: 배터리, 금속가공, 도포, 조립 및 반송 공정에서 사용하는 공작물 탑재 팔레트의 직선 구간 이송. 목적: 측정 가능한 설비 설정·부하·구동 상태를 개별 공작물의 위치 변화, 이송 완료 시간, 정지 위치 오차와 연결하는 공통 물리 모델의 선정.

## 0. 결론 및 증거 판정

**권고: 1차원 가속도 제한 운동 프로파일(사다리꼴/삼각형) + 팔레트와 구동면의 독립 좌표 + 마찰 기반 부착/미끄러짐 전환 + 정지 이벤트 및 계측 모델.** 정지 방식에 따라 센서 트리거 개루프 제동, 위치 피드백 서보, 기계식 스토퍼/위치결정 장치를 서로 다른 어댑터로 둔다. 설계 근거는 Siemens의 운동 프로파일 설명, OpenStax의 마찰력 관계, Wörner의 팔레트 스토퍼 설계식, Vallance 등의 실제 팔레트 위치결정 시험이다. https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; https://openstax.org/books/university-physics-volume-1/pages/6-2-friction ; https://www.woerner-gmbh.com/en/support/technology ; https://doi.org/10.1016/j.precisioneng.2002.11.003

| 구분 | 판정 | 범위와 근거 |
|---|---|---|
| 일정 가속도·정속·일정 감속의 운동학 | 확립 | 가정이 성립하는 구간에 대한 해석식. Siemens AG, SIMOVERT MASTERDRIVES Compendium Motion Control, §11.2, 2005-06. https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf |
| 정지/운동 마찰에 의한 상대 운동 | 확립된 근사 | 뉴턴 운동 법칙과 경험적 Coulomb 마찰 관계. 모든 표면에서 일정한 마찰계수가 성립한다는 뜻은 아니다. https://openstax.org/books/university-physics-volume-1/pages/6-2-friction |
| 속도·가속도·감속도·저크를 별도 명령하는 제어 | 일반 실무 | PLCopen MC_MoveAbsolute, ABB 구현 문서 및 Siemens 매뉴얼. https://www.plcopen.org/application/files/2617/4246/7731/PLCopen_Motion_Control_Part_1_version_2.0.pdf ; https://help.plc.abb.com/Libraries/AB290/ABB%20-%20AC500/Use%20Cases/Motion/ABB_MotionControl_AC500_Library/01_PLCopen/MC-SingleAxis/MC_MoveAbsolute.html |
| 모든 팔레트에 공통인 슬립률·정지 오차 분포 | not found | 재질·접촉 방식·제동 방식·제어기가 다른 장비에 공통으로 적용할 독립 측정 계수나 분포를 확인하지 못했다. |
| 속도가 정지 오차의 지배 변수라는 일반화 | 조건부/논쟁적 일반화 | Tornai 등의 무부하 타이밍 벨트 축에서는 속도의 영향이 우세했으나 이를 모든 팔레트에 적용할 근거는 없다. https://doi.org/10.3390/act14120613 |
| 공개된 원시 자료로 대상 장비를 끝까지 검증 | 부분적 | 엔코더 궤적 ZIP(다른 직선 축), 팔레트 위치결정 반복 측정 그림, 롤러 토트 이송 반복 정지 그림을 찾았다. 동일한 자유 팔레트 장치의 전체 입력 이력·독립 위치·반복 정지 원시 CSV·불확도 묶음은 not found. https://zenodo.org/records/6399688 ; https://pergatory.mit.edu/kinematiccouplings/documents/Papers/splitgroovecouplings.pdf ; https://danielsprojects.com/portfolio/tote-repeatability-tests |

**채택 수준:** 운동학 구현 및 계측 계약은 채택 권고. 계수의 장비 간 전용과 정지 오차 예측의 물리적 정확도는 아직 채택 보류. 성숙도는 구현 검증과 독립 실험 검증을 별도로 관리한다. 이는 본 보고서의 제안이지 실험 통과 결과가 아니다.

### 0.1 조사 방법과 제약

일반 웹 검색으로 산업용 모션 제어, 팔레트 이송/스토퍼 기술 자료, 마찰 시험, 엔코더 데이터, ISO 위치결정 시험, 공개 위치 오차 논문을 탐색했다. Siemens·Wörner·Bosch Rexroth·ABB·ISO·NIST 공식 자료, MIT 및 Duke 연구자 원문, Zenodo 데이터 기록, 학술지 발행자 자료를 우선했다. 검색어는 pallet transfer stopping position, conveyor friction slip, trapezoidal motion profile, repeated positioning error, encoder trajectory dataset, ISO 230-2 등의 조합이었다. 인용은 접근한 원문 또는 발행자 검색 색인의 확인 가능한 내용에 한정한다.

제한: MDPI/ScienceDirect 일부 상세 페이지와 Zenodo 직접 열기에서 403/429 또는 캐시 오류가 발생했다. 일부 PDF는 본문 텍스트를 읽었으나 페이지 이미지 확인 요청은 캐시 오류로 실패했다. 따라서 확인하지 못한 표의 개별 점 값이나 보충 자료 파일 내부 값은 적지 않았다. Zenodo의 공개 파일명 및 데이터 설명은 확인했으나 ZIP 내부의 개별 신호를 직접 내려받아 재생하거나 채점하지 않았다. ISO 표준의 유료 본문 전체는 확보하지 못했다. not found는 이번 조사에서 확인 가능한 근거를 찾지 못했다는 뜻이지 해당 데이터가 존재하지 않는다는 증명은 아니다.

## 1. (a) 공정 경계, 상태 및 측정 계약

### 1.1 공정 경계

본 보고서의 기본 가정은 수평 직선 경로, 단일 팔레트, 강체에 가까운 공작물 및 지그, 출발과 도착에서 정지, 정상 상태의 구동기, 충돌 없음이다. 대상은 제조 라인의 스테이션 사이의 공간 이동이며 화학적·열적 재료 변환은 모델 외부이다. 공작물의 좌표와 다음 공정 인계 가능 상태가 변화한다. 벨트 또는 롤러의 마찰 이송과 직접 구동 서보의 차이를 구분한다. 실제 팔레트 이송과 위치결정 장치의 구분은 Bosch Rexroth와 Vallance 등의 자료에서도 확인된다. https://www.boschrexroth.com/en/us/rexrothi40/products/ts-2plus/ ; https://doi.org/10.1016/j.precisioneng.2002.11.003

공정 입력 시점 t0 = 출발 승인 및 이송 명령 접수. 출력 시점 t_ready = 목적 스테이션의 수용 조건, 실제 정지 및 필요한 위치결정/클램프 완료가 모두 성립한 최초 시점으로 정의한다. 대기열·차단시간은 라인 이벤트에서 별도 집계한다. 시뮬레이터에 대한 제안이며, PLC의 Done 신호를 그대로 팔레트 인계 완료로 해석하지 않는다. ABB의 명령 완료 신호와 Wörner의 위치결정/정지 구조가 설계 근거이다. https://help.plc.abb.com/Libraries/AB290/ABB%20-%20AC500/Use%20Cases/Motion/ABB_MotionControl_AC500_Library/01_PLCopen/MC-SingleAxis/MC_MoveAbsolute.html ; https://www.woerner-gmbh.com/en/support/glossary

| 어댑터 | 실제 경계 | 정지 시 주요 관측량 |
|---|---|---|
| FREE_FRICTION_TRANSFER | 벨트/롤러 표면이 자유 팔레트를 견인, 근접/광센서 또는 일정 시간 후 제동 | 팔레트 위치와 표면 속도 차이, 감속 지연, 정지 위치 |
| SERVO_POSITIONED_AXIS | 타이밍 벨트 캐리지, 스크루, 리니어 모터 등 위치 제어 구동 | 모터와 부하 위치, 추종오차, 인포지션 이후 잔류 진동 |
| STOPPER_LOCATE | 계속 구동되는 컨베이어와 기계식 감쇠 스토퍼, 필요시 별도 인덱싱/클램핑 | 스토퍼 접촉 속도, 감쇠 행정, 최종 지그 좌표, 해제시간 |

설계 근거: Wörner, Technology 및 Glossary, https://www.woerner-gmbh.com/en/support/technology ; https://www.woerner-gmbh.com/en/support/glossary ; Tornai et al., 2025, https://doi.org/10.3390/act14120613 ; Bosch Rexroth, https://www.boschrexroth.com/en/us/rexrothi40/products/ts-2plus/

### 1.2 입력과 측정 방법

아래는 연구 라이브러리에서 채택할 제안 계측 계약이다. 모든 길이·속도·시간·힘은 내부적으로 SI 단위를 쓰며, 결과 표시에서는 mm·ms·kg을 병기한다. Siemens의 §11.1~11.2는 이동 질량·구동 직경·마찰저항·효율·동적 한계·거리·정확도 등을 구동 설계 입력으로 지정한다. https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf

| 기호/채널 | 단위 | 정의·측정 절차 | 근거 또는 제안의 근거 URL |
|---|---|---|---|
| m | kg | 빈 팔레트, 지그, 공작물 질량을 교정된 저울로 각각 기록하고 합한다. 팔레트 ID별 총질량 사용. 질량 중심과 적재 방향 별도 기록 | https://www.woerner-gmbh.com/en/support/technology ; https://danielsprojects.com/portfolio/tote-repeatability-tests |
| x0, x*, L=x*−x0 | m | 고정 기계 기준계에서 팔레트 기준점과 목표 기준점 사이 거리. CAD 명목값과 실측 길이를 구분. 레이저/외부 선형 스케일로 교정 | https://www.iso.org/standard/55295.html |
| x_b(t), v_b(t) | m, m/s | 구동면 실제 변위와 속도. 모터 엔코더 환산값만이 아니라 벨트 표면 또는 롤러 접선 속도를 별도로 계측. 부하 조건에서 보정 | https://doi.org/10.3390/s20205816 |
| x_p(t), v_p(t) | m, m/s | 팔레트 기준점 실제 위치와 속도. 외부 레이저·선형 엔코더·교정된 카메라. 모터 위치와 동시 기록 | https://doi.org/10.3390/act14120613 ; https://danielsprojects.com/portfolio/tote-repeatability-tests |
| V, A, D, J | m/s, m/s², m/s², m/s³ | 명령 최대속도·양의 가속도·양의 감속도 크기·저크 제한. PLC 명령 로그에서 기록하고 외부 측정 속도의 구간 기울기로 실효치를 식별 | https://docs.tia.siemens.cloud/r/simatic_s7_1500_et_200mp_manual_collection_enus_21/comprehensive-information/technology-function-manuals/s7-1500/s7-1500t-axis-functions-v10.0-as-of-step-7-v21/axis-functions/motion-control-and-dynamic-limits/short-description-of-motion-control-and-dynamic-limits |
| q_b, q_p | m/count | 구동면 환산 해상도와 외부 팔레트 측정 해상도. 1카운트 최소 이동량. 해상도와 정확도/반복도는 별도 | https://www.renishaw.com/en/optical-encoders-frequently-asked-questions--34674 |
| h, tau | s | 제어기 샘플/스캔 간격 h, 센서 트리거부터 물리적 감속 개시까지 지연 tau. 동기화된 디지털 I/O와 속도 이력으로 측정 | https://cpsl.pratt.duke.edu/sites/cpsl.pratt.duke.edu/files/images/lesi_cnc19.pdf ; https://danielsprojects.com/portfolio/tote-repeatability-tests |
| mu_s, mu_k | 무차원 | 실제 팔레트 밑면과 구동재 접촉면에서 최대 정지마찰력/수직하중 및 일정 상대속도 동마찰력/수직하중 | https://openstax.org/books/university-physics-volume-1/pages/6-2-friction ; https://www.mdpi.com/2076-3417/15/18/10204 |
| F_r | N | 이송 방향의 별도 구름/가이드 저항. 견인 시험에서 구동 접촉 마찰과 구분하여 측정 | https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf |
| P_el(t), E_el | W, J | 설비의 전력계로 이송 중 실제 유효전력을 적분. 회생 전력 및 공회전 기준을 명시. 설비 여러 팔레트 공유 시 배분 규칙 기록 | https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf |
| p_air(t), Q_air(t) | Pa, m³/s | 공압 스토퍼 사용 시 압력과 표준상태 환산 유량 또는 실제 상태 유량 구분. 동작 이벤트별 계측 제안. 보편적인 사용량 계수는 not found | https://www.woerner-gmbh.com/en/products/stopper-separating-stops/dbs-18 |

선형 엔코더의 유효 눈금이 q라면 관측식은 다음과 같이 제안한다.

$$
y_k=q\,\mathrm{round}\left(\frac{x(t_k)+b+n_k}{q}\right)
$$

b는 교정 후 남은 계통 오차(m), n_k는 센서 잡음(m), y_k는 출력 위치(m). 반올림 양자화 오차의 절댓값은 q/2 이하이고 균일분포로 가정할 때 표준불확도는 q/sqrt(12)이다(수학적 도출; 분포 가정에 주의). NIST Type B 불확도 설명 및 Renishaw 정의: https://physics.nist.gov/cuu/Uncertainty/typeb.html ; https://www.renishaw.com/en/optical-encoders-frequently-asked-questions--34674

회전 엔코더로 측정하는 경우, 유효 직경 d_e(m), 모터 회전당 실제 카운트 C(count/rev), 모터/구동 롤러 회전수 비 i(무차원)라 하면 미끄러짐 없는 환산 눈금은 q_b=pi*d_e/(i*C)이다. 펄스 수와 쿼드러처 디코딩 후 실제 카운트가 동일하다고 가정하지 않는다. Bortnowski et al.의 측정 휠 환산 절차에 근거한 기하학적 도출이며 팔레트 실제 위치의 정확도가 아니다. https://doi.org/10.3390/s20205816

일정 샘플 간격 h에서 중앙차분 속도/가속도는 v_k=(x_{k+1}−x_{k−1})/(2h), a_k=(x_{k+1}−2x_k+x_{k−1})/h²이다. 수치차분은 잡음을 증폭하므로 가속 구간의 선형 적합 또는 사전 고정된 필터를 권고한다. 시작·제동 시각은 필터 지연을 보정하고 원시 로그를 보존한다. 이 식은 차분의 수학적 정의이며 실제 적합도를 검증해야 한다. 물리적 위치·속도 센서 비교의 근거: https://doi.org/10.3390/s20205816

### 1.3 출력 정의 및 분모

| 출력 | 정의 | 단위/분모 |
|---|---|---|
| T_move | 실제 이동 개시부터 마지막 정지 및 규정된 안정화까지의 시간 | s/이송 1회 |
| T_service | t_ready−t0, 대기열을 제외한 이송 서비스시간. 클램프·안정화·실행 지연 포함 | s/이송 1회 |
| T_wait | 출발 가능 이전 대기/다운스트림 차단을 별도로 합산 | s/이송 1회 |
| e_stop,j | x_p,settled,j−x*; 진행 방향 양(+)이면 초과, 음이면 미달 | mm/이송 1회 (내부 m) |
| e_over,j | max(x_p(t)−x*) over approach/settle; 양수 부분은 max(0,e_over,j) | mm/이송 1회 |
| T_settle | 정지 명령 후 속도·위치 조건을 연속 유지하는 구간 최초 시작까지의 시간 | s/이송 1회 |
| FPY_position | 허용 정지오차와 완료 시간 및 인계 조건을 모두 만족한 이송 횟수 / 시작된 전체 이송 횟수 | 무차원 또는 %, 분모에 실패/타임아웃 포함 |

위 정의는 본 보고서의 설계 계약이다. 정지·오버슈트 분리 계측은 Simpson 사례, 반복 위치 측정은 ISO 230-2와 Tornai 등의 방법을 참조했다. https://danielsprojects.com/portfolio/tote-repeatability-tests ; https://www.iso.org/standard/55295.html ; https://doi.org/10.3390/act14120613

정지 판정은 처음 v=0인 샘플 하나가 아니라, 사전에 합의한 속도 허용치 v_eps를 일정한 확인 시간 T_hold 동안 만족하는 시점으로 한다. 위치 허용조건과 제어기 Done, 실제 정지 여부는 각각 상태로 유지하고, 목표에서 벗어나 정지하면 stop_failed로 보고한다. 확인 시간·허용치의 보편적 수치: not found.

## 2. (b) 표준 및 지배방정식

### 2.1 표준·권위 있는 기술 문서

| 표준/자료 | 확인한 내용 | 적용 한계 |
|---|---|---|
| ISO 230-2:2014, Amd 1:2016. ISO, 2014, Test code for machine tools — Part 2 | 수치제어 공작기계 축의 직접 측정, 위치별 반복 측정으로 정확도·반복도 평가. 2025년 재확인 표시 | 팔레트 컨베이어의 법정 인증 표준이라고 주장하지 않음. 시험 방법 차용. https://www.iso.org/standard/55295.html |
| PLCopen Motion Control Part 1 v2.0, §3.5 MC_MoveAbsolute | 절대 목표 위치, 최대속도, 가속·감속, 저크 명령 | 기능블록 인터페이스이지 물리 정확도 보증이 아님. https://www.plcopen.org/application/files/2617/4246/7731/PLCopen_Motion_Control_Part_1_version_2.0.pdf |
| Siemens AG, 2005, SIMOVERT MASTERDRIVES Compendium Motion Control, §11.2, Fig. 11-1 | 사다리꼴 속도와 이동거리·가감속·정속시간 관계 | 이상적 운동학, 슬립·진동·지연은 별도. https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf |
| Siemens AG, 2017, S7-1200 Motion Control V6.0, §5.4 | 저크 제한 유무에 따른 가속도/속도 곡선 차이 | 저크 제한 축은 사다리꼴 속도 근사 오차를 확인해야 함. https://cache.industry.siemens.com/dl/files/206/109754206/att_937288/v1/s71200_motion_control_function_manual_en-US_en-US.pdf |
| Siemens AG, 2023, LCalcMC for SIMATIC V1.1, §2.1.11, Fig. 2-13 | 저크 포함 프로파일의 부분 시간·거리·속도·가속도 계산 | 실제 부하 추종오차를 검증하지는 않음. https://cache.industry.siemens.com/dl/files/569/109475569/att_1152171/v1/LCalcMC_SIMATIC_V1_1_en.pdf |
| ASTM International, ASTM D1894-24 | 플라스틱 필름/시트의 시작·미끄럼 마찰 측정 시험 범위 | 실제 두꺼운 팔레트-벨트 조립체에 대해 적합성을 자동으로 주장하지 않음. https://store.astm.org/standards/d1894 |
| NIST, Type B uncertainty; NASA-STD-7009B, 2024 | 계측 불확도 평가와 사용 목적에 따른 모델 수락기준의 정의 | 본 공정에 대한 수치 허용치를 직접 주는 문서는 아님. https://physics.nist.gov/cuu/Uncertainty/typeb.html ; https://standards.nasa.gov/node/263 |

### 2.2 M0 — 미끄럼 없는 가속 제한 운동학(기준 모델)

좌표 원점 x(0)=0, 목표거리 L>0, 초기/최종 속도 0, 속도 제한 V>0, 가속 크기 A>0, 감속 크기 D>0. 모두 실제 해당 축에서 달성 가능한 값으로 정의한다. Siemens §11.2에 제시된 사다리꼴 식을 기반으로 삼각형 영역까지 직접 유도했다. https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf

$$
\dot x=v,\quad \dot v=a(t),\quad
L_{\rm crit}=\frac{V^2}{2A}+\frac{V^2}{2D}.
$$

**사다리꼴(L >= L_crit):**

$$
t_a=\frac VA,\quad t_d=\frac VD,\quad
t_c=\frac{L-L_{\rm crit}}{V},\quad
T_{\rm motion}=t_a+t_c+t_d
=\frac LV+\frac V{2A}+\frac V{2D}.
$$

**삼각형(0 < L < L_crit):**

$$
V_p=\sqrt{\frac{2L}{1/A+1/D}},\quad
t_a=\frac{V_p}{A},\quad t_d=\frac{V_p}{D},\quad
t_c=0,\quad T_{\rm motion}=V_p(1/A+1/D).
$$

공통으로 V_p=min(V,sqrt(2L/(1/A+1/D)))이다. L=0은 별도 처리하고 음수 경로는 좌표 방향을 바꾼다. 정속 구간이 존재하지 않을 때 V를 실제 도달 속도로 쓰지 않는다. 위 식에서 L 단위 m, V와 V_p 단위 m/s, A와 D 단위 m/s², 각 시간 단위 s이다.

구간별 위치:

$$
(x,v)=
\begin{cases}
(\frac12 At^2, At), & 0\le t<t_a\\
(\frac12 At_a^2+V_p(t-t_a), V_p), &t_a\le t<t_a+t_c\\
(L-\frac{(V_p-Du)^2}{2D}, V_p-Du), &t_a+t_c\le t\le T_{\rm motion}
\end{cases}
$$

u=t−t_a−t_c. 제동 중 남은 거리는 v²/(2D), 즉 정지거리이다. M0은 정확한 입력 가정 아래 정지 오차가 구조적으로 0이며, 따라서 정지 오차 예측 모델로는 불충분하다. 이 결론은 위 식의 직접 결과이다.

### 2.3 M1 — 구동 속도와 팔레트 미끄럼을 분리한 모델

**저비용 근사: 실효 속도비.** 벨트 표면 속도 v_b와 팔레트 속도 v_p를 동시 관측했을 때, 진행 방향 v_b가 양수이고 충분히 큰 구간에서

$$
s(t)=\frac{v_b(t)-v_p(t)}{v_b(t)},\qquad
v_p=(1-s)v_b,\qquad
L_p=\int v_p(t)dt.
$$

s는 무차원 상대 속도차이다. 정속에서는 구간 평균으로 쓸 수 있으나 제동 때 s<0도 가능하고 v_b=0 근처에서는 정의 불가이다. 분모를 팔레트 속도와 혼용하지 않는다. 차원 있는 슬립거리 Δx_slip=∫(v_b−v_p)dt[m]는 정지 상태에서도 적분할 수 있다. 풀리-벨트 미소 슬립의 측정 필요성은 Bortnowski et al.에서 확인된다. 대상은 팔레트-벨트 슬립과 다른 접촉면이므로 그 계수를 옮겨 쓰지 않는다. https://doi.org/10.3390/s20205816

s가 한 사이클의 전체 이동에서 일정하다는 강한 가정과 0<=s<1 아래, 구동기 위치 명령이 L/(1−s)로 보정되어 있고 팔레트가 동시에 정지하면 위 M0에 L_eff=L/(1−s)를 넣어 시간을 계산할 수 있다. 보정하지 않은 구동 이동거리 L에 대해서는 e_stop=−sL이다. 반대로 팔레트 자체 위치 피드백으로 목표점에 수렴시키는 서보에서는 이 관계를 종단 오차로 강제하지 않는다.

일정 s의 전이 가능한 측정 범위: not found. 정속 슬립률을 무조건 가속·제동에도 적용하면 관성·부착/슬립 전환을 놓칠 수 있다. 이하 M2를 정확도 목적의 기본 구현으로 권고한다.

### 2.4 M2 — 물리적인 부착/슬립 전환

팔레트 좌표 x_p, 속도 v_p, 구동면 좌표 x_b, 속도 v_b, 상대속도 w=v_b−v_p. 수평 단일 접촉으로 가정하면 N=mg이다. N은 수직항력(N), g는 중력가속도(m/s²). 예제에서는 Wörner가 사용하는 g=9.81 m/s²를 쓴다. https://www.woerner-gmbh.com/en/support/technology

$$
m\dot v_p=F_{\rm contact}-F_r(v_p)-F_{\rm stop},\quad
\dot x_p=v_p.
$$

F_r은 진행 방향의 별도 저항으로 양의 진행에서 양수, 역방향에서 부호를 바꾸는 함수(N). F_stop은 전방 정지 장치가 팔레트에 가하는 저항(N). 정상 이송 시 F_stop=0.

부착 상태(w=0)에서 팔레트가 벨트 가속도 a_b를 따르는 데 필요한 접촉력은 F_req=m a_b+F_r+F_stop이다.

$$
|F_{\rm req}|\le\mu_s N \Rightarrow v_p=v_b,\quad
F_{\rm contact}=F_{\rm req}.
$$

부착 한계를 넘거나 이미 미끄러질 때는 Coulomb 마찰 근사:

$$
F_{\rm contact}=\mu_k N\,\operatorname{sgn}(w),\quad
\dot v_p=\frac{\mu_kN\operatorname{sgn}(w)-F_r-F_{\rm stop}}{m}.
$$

w가 0을 통과하는 이벤트에서는 다시 부착 가능성을 검사한다. w=0에 단순히 sign(0)=0을 적용하여 미끄러짐을 계속시키지 않는다. 정지 후 구동면이 멈춘 상태에서 팔레트가 아직 움직이면 마찰은 음의 진행 방향이고 추가 정지거리가 존재한다.

기본 관계는 OpenStax University Physics Volume 1, §6.2의 정지·운동 마찰식을 적용한 모델이며, 부착/슬립을 전환하는 위 알고리즘은 이 관계에서 본 보고서가 유도한 구현안이다. https://openstax.org/books/university-physics-volume-1/pages/6-2-friction

경사 θ인 단일 접촉으로 확장한다면 N=mg cos θ, 진행 상향을 양으로 하여 중력항 −mg sin θ를 힘식에 추가한다. 기본 모델은 θ=0만 검증 대상으로 선언하고 임의 경사는 별도 검증한다. 다중 팔레트 누적, 롤러 사이 처짐, 제품 자체의 미끄러짐·전도·충돌도 별도 모델이다.

구동기의 힘/전력 제한을 적용할 경우 모터축 토크를 M[N·m], 유효 반경을 r[m], 감속비를 i, 전달효율 η[무차원], 등가 이동질량 m_eq[kg]라 하면 F_drive≈η i M/r, a_b≈(F_drive−F_loss)/m_eq이다. 이 식은 이상화한 힘/토크 변환으로, 모터의 속도-토크 곡선, 관성 환산, 연속/순간 정격을 장비별로 입력해야 한다. 모터 축에 묶인 질량과 자유 팔레트를 이중 합산하지 않는다. Siemens 구동 설계 근거: https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf

### 2.5 M3 — 개루프 센서 트리거 정지와 오차

센서의 실제 트리거 좌표 x_tr, 트리거 시 팔레트 속도 v_tr>0, 실효 제동 지연 tau, 실제 감속 크기 D_p>0. 지연 동안 일정 속도, 이후 일정 감속이며 추가 슬립은 이미 D_p로 반영된 단순 모델에서:

$$
x_{\rm stop}=x_{\rm tr}+v_{\rm tr}\tau+\frac{v_{\rm tr}^2}{2D_p},
\quad
T_{\rm brake}=\tau+\frac{v_{\rm tr}}{D_p},
\quad e_{\rm stop}=x_{\rm stop}-x^*.
$$

기본 운동학의 도출식이다. x_tr는 센서의 명목 설치 위치가 아닌 팔레트 기준점의 실제 트리거 위치이며 검출 대상 모서리 길이·설치 오프셋·히스테리시스를 별도로 다룬다. tau는 센서 응답, 제어 스캔, 통신, 구동 지연의 합으로 측정한다. Simpson의 실제 토트 제어·속도 교정 사례, Siemens의 운동학 근거: https://danielsprojects.com/portfolio/tote-repeatability-tests ; https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf

지연 구간에 가속이 지속되거나 구동면이 팔레트보다 먼저 정지한다면 위 식 대신 M2를 적분한다. M2의 슬립거리와 M3의 이미 실측된 제동거리 보정을 중복 합산하지 않는다.

민감도(일차 선형화, 독립 오차 가정은 별도):

$$
\frac{\partial x_{\rm stop}}{\partial \tau}=v_{\rm tr},\quad
\frac{\partial x_{\rm stop}}{\partial v_{\rm tr}}=\tau+\frac{v_{\rm tr}}{D_p},\quad
\frac{\partial x_{\rm stop}}{\partial D_p}=-\frac{v_{\rm tr}^2}{2D_p^2}.
$$

이에 따라 늦은 트리거는 과도 이동, 감속력 감소는 초과 이동, 속도 증가와 센서 지연의 결합은 정지 거리 증가로 연결된다. 수학적으로 위 식에서 도출된다. 일반 설비의 tau 및 D_p 범위는 not found.

### 2.6 M4 — 기계식 스토퍼, 감쇠 및 위치결정

Wörner의 스토퍼 설계 자료에서 이송면이 움직이는 동안 정지된 팔레트의 추진력 F_R=mu*m*g, 감쇠 장치에 필요한 평균적인 제동력은

$$
F_V=\frac{m v^2}{2d_s}+\mu m g
$$

이다. d_s는 실제 감쇠 행정(m), v는 스토퍼에 도달할 때의 팔레트 속도(m/s), F_V와 F_R은 N, mu는 해당 접촉/추진계수(무차원)이다. 여러 팔레트의 누적 추진력은 질량별로 합산할 수 있다. 출처: Wörner, Technology, https://www.woerner-gmbh.com/en/support/technology

첫 항은 운동에너지 m*v²/2[J]를 행정으로 나눈 것이고, 둘째 항은 감쇠 중에도 구동면이 전진 힘을 준다는 근사이다. 이 식으로 충격 순간 최대힘, 반동 또는 최종 위치의 반복성을 직접 예측하지 않는다.

설계 제안: 스토퍼 접촉 시점 x_stopface에서 별도 CONTACT 상태로 전환하고, 제조사 허용 질량-속도 표와 추진력 제한을 동시에 검사한다. 행정·감쇠력이 독립 측정되었다면 F_stop=kδ+cδdot의 선형 Kelvin-Voigt 근사를 선택할 수 있다. k 단위 N/m, c 단위 N·s/m, δ는 압축량(m). 비선형 감쇠, 끝단, 반발 조건은 실제 시험에 따라 식별. 특정 팔레트 스토퍼의 k,c 독립 측정 공개 범위는 not found. Wörner 자료는 행정, 감쇠 용량의 설계 근거이며 Kelvin-Voigt 계수를 제공하지 않는다. https://www.woerner-gmbh.com/en/support/glossary ; https://www.woerner-gmbh.com/en/products/stopper-separating-stops/dbs-18

스토퍼 도달 이후 별도의 위치결정 지그가 있으면 e_locate를 이송 정지 오차와 분리한다. Vallance 등의 연구는 핀-구멍 및 split-groove 기구의 위치 반복성을 비교했으며, 이동 시간/벨트 슬립 계수의 검증 자료는 아니다. https://doi.org/10.1016/j.precisioneng.2002.11.003

### 2.7 서보 축에서 필요한 추가 모델

명령 궤적 x_ref를 그대로 부하의 x_p로 간주하지 않는다. 최초 단계에서는 실측된 추종 지연 및 계통 오차를 식별하고, 필요할 때 저차 동역학을 추가하는 것을 제안한다.

$$
\ddot x_p+2\zeta\omega_n\dot x_p+\omega_n^2x_p
=\omega_n^2 x_{\rm ref}(t-\tau_f).
$$

omega_n은 유효 고유진동수(rad/s), zeta는 감쇠비(무차원), tau_f는 순수 지연(s). 선형 단일 모드 근사로, 대상의 독립 계수나 보편적 범위는 not found. 주파수 응답 또는 별도 스텝 시험에서 추정하고 다른 운동 프로파일로 검증한다. Tornai 등의 엔코더-외부 계측 차이와 기계적 안정화 결과가 추가 상태의 필요성을 뒷받침한다. 이 구체적인 2차 모델을 해당 논문에서 검증했다고 주장하지 않는다. https://doi.org/10.3390/act14120613

### 2.8 전력/유틸리티와의 연결

이송에 따른 물리 변화는 위치 x, 운동에너지 K=mv²/2 및 정지 상태이다. 측정된 유효전력 P_el[W]를 적분하여 사이클 전기에너지 E_el[J]=∫P_el dt를 얻는다. kWh/팔레트 = E_el/(3.6e6)로 단위를 변환한다. 공회전 기준 P_idle이 필요한 경우 E_incremental=∫(P_el−P_idle)dt로 정의하고 전체 사용량과 구분한다.

기계적 구동 일 W_drive=∫F_drive v_b dt, 마찰 손실 근사 E_slip=∫mu_k N |v_b−v_p|dt(슬립 구간만), 감쇠·가이드 손실 별도. 회생 감속 시 음의 전력과 회생 효율을 설비 경계에서 계측한다. 이러한 에너지 식은 힘×속도, 에너지 보존 및 Coulomb 근사로부터 도출한 제안이다. 실제 모터 효율 및 회생 비율의 보편 계수는 not found. 전동기 및 제동 장치 전력 산정 자료: https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; 마찰 관계: https://openstax.org/books/university-physics-volume-1/pages/6-2-friction

공압 스토퍼의 유틸리티는 압축공기 실측량을 사용한다. 표준상태 유량 Q_std를 사용하면 사이클 소비량 V_std=∫Q_std dt(표준상태 m³/사이클). 공급 압력만으로 실제 소비량을 결정하지 않는다. 대상 장치의 독립 측정 유량 원시데이터는 not found. 공압 스토퍼 구성 근거: https://www.woerner-gmbh.com/en/products/stopper-separating-stops/dbs-18

## 3. (c) 공개 계수·운전 창·측정 조건·실패 영역

### 3.1 실제 팔레트에 직접 관련되는 설계 범위

| 출처 및 수준 | 공개값 | 조건 및 전용 제한 |
|---|---|---|
| Wörner, Technology (제조사 설계 예시, 연도 표시 not found) | 벨트/밴드 mu=0.20–0.30; 플라스틱 모듈러 벨트 0.30–0.50; 축적 롤러 체인 0.01–0.03 | 팔레트 추진력 및 스토퍼 용량 계산용. 재질·시험 온습도·접촉 압력·슬립 속도·정/동마찰 구분·불확도 not found. 실험적으로 확립된 mu_s 또는 mu_k 범위라고 하지 않는다. https://www.woerner-gmbh.com/en/support/technology |
| Wörner DBS-20/60, Technology | 기준 mu=0.07; 최대 추진력 41 N; 6 m/min에서 3.5–60 kg, 18 m/min에서 3.5–30 kg, 36 m/min에서 3.5–10 kg | 해당 스토퍼의 카탈로그 예시. 최대/최소 추진력 및 감쇠 조건을 함께 확인. 독립 시험 원시값 및 신뢰구간 not found. https://www.woerner-gmbh.com/en/support/technology |
| Wörner DBS-18, 제조사 자료 | 추진력 0.5–15 N; 하강 행정 7 mm; 기준 mu=0.07 표에서 6 m/min 22 kg, 18 m/min 7 kg, 36 m/min 2 kg | 하강 행정과 감쇠 행정을 혼동하지 말 것. 속도별 감쇠 용량과 추진력 조건 별도. https://www.woerner-gmbh.com/en/products/stopper-separating-stops/dbs-18 |
| Bosch Rexroth, 2019-11, Assembly technology, R999000342, p.46 | TS 2plus booster의 최대 가속도 30 m/s², 최대 속도 3 m/s, 하중 최대 40 kg/팔레트, 위치 정확도 최대 ±10 µm, 팔레트 길이 160 mm일 때 교환 시간 0.5 s | 특수 리니어 구동, 단순 자유 마찰 팔레트 아님. 최대값의 동시 달성 여부와 반복 측정 조건 not found. https://dc-mkt-prod.cloud.bosch.tech/us/media/products_1/product_groups/assembly_technology/pdfs_1/r999000342.pdf |
| Bosch Rexroth TS 2plus 오스트리아 제품 페이지 | TS 2Booster 최대 4 m/s, 40 m/s² 및 위치 정확도 최대 0.015 mm로 표시 | 별도 공개 사양으로 관리. 2019 카탈로그와 동일 개정/조건인지 not found. 사양 혼합 금지. https://www.boschrexroth.com/en/AT/c/transfer-system-ts-2plus/ |
| Dorner, DualMove SS, 2024 카탈로그 | Lift and Locate 위치 정확도 ±0.13 mm | 별도 위치결정 장치 사양. 자유 벨트 정지 오차 아님. 시험 조건·불확도·원시값 not found. https://www.dornerconveyors.com/wp-content/uploads/2024/01/Dorner_DualMove_SS_124a-2.pdf |

이 표의 범위는 장비 선택 및 시나리오 사전값의 출처로만 사용한다. 최대 속도 및 최대 가속도와 최대 하중을 동시에 만족한다는 뜻이 아니다.

Wörner 설계 계수를 단순히 mu_s로 가정해 수평·저항 없는 한계 |a_b|<=mu_s*g에 대입하면 0.20–0.30은 1.962–2.943 m/s², 0.30–0.50은 2.943–4.905 m/s²이다. 이것은 가정에 따른 계산 예시이지 측정된 미끄럼 시작 가속도 범위가 아니다. 축적 롤러 체인의 계수는 추진 저항을 나타내는 값일 수 있으므로 동일한 정지마찰 한계로 환산하여 채택하지 않는다. 원자료: https://www.woerner-gmbh.com/en/support/technology ; 물리식: https://openstax.org/books/university-physics-volume-1/pages/6-2-friction

### 3.2 독립 실험으로 공개된 유사 접촉 계수

| 문헌(저자·연도·출판처) | 실측값과 조건 | 이 모델에 대한 판정 |
|---|---|---|
| Domenik Prims, Jennifer Kötz, Simone Göttlich, André Katterfeld, 2019, Logistics Journal: Reviewed, Validation of Flow Models as New Simulation Approach for Parcel Handling in Bulk Mode, §2.2 Table 1(p.2) | 가문비나무 시험 화물 70×70×20 mm, 질량 0.0491 kg. 경사면 시험에서 벨트 접촉 정지마찰계수 0.69(34.6°), 화물-화물 0.59, 디버터 0.43, 측판 0.59. 반송 실험 벨트 속도 약 0.13 m/s. | 직접 측정된 정마찰 사례이나 목재 소형 시험화물. 산업 팔레트 계수로 전용 금지. 동마찰 범위와 측정 불확도 not found. https://madoc.bib.uni-mannheim.de/50777/1/prims.pdf ; https://doi.org/10.2195/lj_Rev_prims_en_201906_01 |
| Dariusz Woźniak, 2025, Applied Sciences 15(18), 10204, Friction Coefficient Tests for Designs of Belt Conveyor Drive Systems, Tables 2–3 | 고무-고무 벨트 구동 접촉, 수직하중 328–594 N. 평면 건조 청정 mu_s=0.68–0.77, 습윤 청정 0.50–0.58, 구리광석 분진 0.32–0.34, 석탄 분진 0.43–0.52. HBM S2 힘센서 범위 500 N, 정확도 등급 0.05. | 표의 각 조건의 최소·최대에서 발췌한 범위. 팔레트 밑면과 다른 마찰쌍. 표면 상태 효과의 근거이지 본 팔레트 계수 아님. 해당 힘센서 등급을 완성된 마찰계수 불확도로 해석하지 않는다. https://www.mdpi.com/2076-3417/15/18/10204 ; https://doi.org/10.3390/app151810204 |
| Stanisław F. Ścieszka, Daniel Adamecki, 2013, Powder Technology 245, pp.199–207, The importance of wall friction between particulate solids and elastomeric belt | 두 석탄과 두 고무벨트의 하중·수분 변화에서 정·동마찰 시험 방법을 제시. 이번 조사에서 팔레트 관련 수치 범위 not found | 경사시험 방법과 물성 전용 금지의 참고 근거. 입상 물질을 강체 팔레트로 취급하지 않는다. https://doi.org/10.1016/j.powtec.2013.04.031 ; https://research.polsl.pl/pl/publications/the-importance-of-wall-friction-between-particulate-solids-and-el-2/ |

유사 연구에서는 같은 종류의 접촉이라도 조건 변경에 따라 계수가 달라진다. 따라서 접촉쌍(material_pair), 표면 청정도, 온도, 습도, 하중, 슬립 속도, 벨트 장력, 측정 일자를 계수 레코드와 함께 저장하는 것이 본 보고서의 권고이다. 근거: https://doi.org/10.3390/app151810204 ; https://doi.org/10.1016/j.powtec.2013.04.031

### 3.3 보정용 독립 시험 제안

1. 실제 팔레트 바닥과 벨트 시편 또는 동일 설비의 접촉면을 준비하고 N을 측정한다. 경사시험에서 미끄럼 개시 각도 theta_c를 반복 측정하면 수평 Coulomb 모델에서 mu_s=tan(theta_c). 또는 수평 견인시험에서 mu_s=F_peak/N. Prims et al.의 §2.2와 OpenStax 근거: https://madoc.bib.uni-mannheim.de/50777/1/prims.pdf ; https://openstax.org/books/university-physics-volume-1/pages/6-2-friction
2. 여러 상대속도·하중에서 정상 미끄럼 힘 평균 F_slide를 측정하여 mu_k(v_rel,N)=F_slide/N. 가이드 저항·힘센서 영점·관성항은 별도 제거한다. Woźniak의 정/동마찰 정의 참고: https://www.mdpi.com/2076-3417/15/18/10204
3. 팔레트 없이 및 부하 조건에서 실제 v_b(t)를 측정해 명령 V,A,D와 차이를 구한다. 동시에 외부 x_p를 추적해 슬립거리와 실제 가속도를 구한다. https://doi.org/10.3390/s20205816 ; https://danielsprojects.com/portfolio/tote-repeatability-tests
4. 센서 I/O, PLC 이벤트, 엔코더 속도, 외부 위치를 동일 시간축에 기록하여 tau를 측정한다. 여러 기동과 부하에서 분포를 구한다. https://cpsl.pratt.duke.edu/sites/cpsl.pratt.duke.edu/files/images/lesi_cnc19.pdf
5. 목표 정지 위치의 데이터를 계수 식별에 모두 사용하지 않는다. 독립 시간대·하중·거리 또는 시편으로 홀드아웃을 구성한다. NASA-STD-7009B의 수락 및 신뢰성 원칙을 본 공정에 적용한 제안이다. https://standards.nasa.gov/node/263

mu=F/N의 표준불확도(힘·수직하중 오차가 독립이라는 가정)는 u_mu²≈(u_F/N)²+(F u_N/N²)². 동일 로드셀 또는 공통 교정 오차로 상관이 있으면 공분산을 추가한다. 경사법의 미소 오차는 u_mu≈sec²(theta_c)u_theta, 각도 불확도는 rad. 계측 불확도 계산의 근거: https://physics.nist.gov/cuu/Uncertainty/typeb.html

### 3.4 운전 창을 벗어나는 경우

| 실패/모델 전환 조건 | 증거 수준 | 모델 조치 |
|---|---|---|
| L<L_crit | 수학적 확립 | 사다리꼴 대신 삼각형; 정속시간 음수 금지. https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf |
| 저크 제한이 운동시간/진동에 유의미함 | 제조사 기술 문서 | 저크 제한 프로파일 적용. 시간척도 A/J, D/J를 각 가감속 구간과 비교하고 허용 오차로 전환 판단. 보편적 임계비 not found. https://cache.industry.siemens.com/dl/files/569/109475569/att_1152171/v1/LCalcMC_SIMATIC_V1_1_en.pdf |
| |F_req|>mu_s*N 또는 상대속도 발생 | Coulomb 근사에서 확립 | M2로 전환, 슬립 방향을 유지하여 적분. https://openstax.org/books/university-physics-volume-1/pages/6-2-friction |
| v_b≈0, 제동 중 팔레트가 더 빠름 | 슬립비 정의에 따른 수학적 한계 | 일정 슬립비 모델 중지, 상대속도/거리 모델 사용. https://doi.org/10.3390/s20205816 |
| 접촉재질·오염·하중·온습도 범위 변경 | 유사 접촉 실험 및 조건 의존 | 보정 범위를 넘어 외삽하지 않음. https://doi.org/10.3390/app151810204 ; https://doi.org/10.1016/j.powtec.2013.04.031 |
| 스토퍼의 허용 질량-속도 또는 추진력 초과 | 장비별 설계 조건 | out_of_domain, 과부하/실패 이벤트; 모델이 무조건 목표 위치에 고정하지 않음. https://www.woerner-gmbh.com/en/products/stopper-separating-stops/dbs-18 |
| 엔코더 도달 후 캐리지/팔레트가 진동하거나 위치가 다름 | 실제 실험 | 외부 위치 계측 및 안정화 모델; 감쇠/탄성 상태 추가. https://doi.org/10.3390/act14120613 |
| 정밀 위치결정 핀/홈, 온도·공압 변동 | 실제 팔레트 실험 | 위치결정 단계·편향 모델 분리. https://pergatory.mit.edu/kinematiccouplings/documents/Papers/splitgroovecouplings.pdf |
| 충돌, 다중 팔레트 접촉, 선회·전도·정렬, 경사, 수직 이송 | 본 모델의 범위 외 | 적합한 별도 모델을 선택하고 시험. 복수 물체의 접촉 및 회전의 예: https://madoc.bib.uni-mannheim.de/50777/1/prims.pdf |

모든 장비에 공통 적용 가능한 속도, 가속도, 적재 질량, 슬립률, 마찰계수, 지연, 반복정지 표준편차의 결합 운전 창은 not found. 개별 설비의 검증된 범위에서만 valid를 표시한다.

## 4. (d) 공개 엔코더 궤적과 반복 정지 위치 자료

### 4.1 D1 — 공개 원시 엔코더 궤적: 2D 위치제어 축

Dušan Nedeljković, Vuk Lesi, Živana Jakovljević, Miroslav Pajic (2022), New dataset obtained from 2D positioning system with distributed control, Zenodo v1.0, DOI 10.5281/zenodo.6399688. https://zenodo.org/records/6399688

| 항목 | 확인 결과 |
|---|---|
| 원시 데이터 위치 | 레코드 Files의 Positioning_system_data.zip 및 Table_1.pdf(신호 설명); ZIP 약 5.3 MB |
| 신호 | 실측 x,y 각 30개(합계 60개) 및 명령 x,y 2개, 각 신호 61,000개 표본 |
| 시스템 | Duke University CPS Lab의 2D 위치제어 시스템. 저수준 x/y 제어기를 IEEE 1588 PTP로 동기화 |
| 계측기 | 연관 기술 보고서 §IV의 BALLUFF BML-S1F1, 디지털 해상도 1 µm, 전체 시스템 정확도 ±10 µm |
| 제어 시간 | 연관 보고서 §IV의 보간/가감속/위치제어 주기 1 ms. ZIP의 모든 파일에 동일 시간간격이 보장되는지는 원시 파일 헤더 및 Table_1로 추가 확인 필요 |
| 관련 반복 시험 | 연관 보고서 §V.A 및 Table III(보고서 p.8)에서 ISO 230-6 대각선 변위 시험 결과. 동기/분산 제어 위치반복도 left 10.8443/13.0231 µm, right 16.4316/15.2970 µm |
| 불확도 | ±10 µm은 원문이 명시한 측정 시스템 정확도이고 개별 샘플의 교정된 확장불확도와 동일하지 않음. 불확도 예산/포함인자 not found |
| 적합성 | 명령-엔코더 축 궤적 회귀/재생 테스트의 좋은 후보. 자유 팔레트 마찰 이송, 외부 독립 정지 위치, 적재량에 따른 슬립 검증은 아님 |

출처: 데이터 및 파일명 https://zenodo.org/records/6399688 ; Vuk Lesi, Živana Jakovljević, Miroslav Pajic (2022로 데이터 기록에 표기), Distributing Numerical Control for Reconfigurable Manufacturing Systems, 기술 보고서, §IV–V, Table III, https://cpsl.pratt.duke.edu/sites/cpsl.pratt.duke.edu/files/images/lesi_cnc19.pdf ; 관련 학술 발표: 같은 저자 (2019), Synchronization of distributed controllers in cyber-physical systems, 24th IEEE ETFA, pp.710–717, 서지 출처 https://zenodo.org/records/6399688

접근 상태: Zenodo 기록의 공개 데이터와 파일 위치는 확인했으나 이번 조사에서 ZIP 바이트 및 Table_1 내부를 읽지 못했다. 각 파일의 행/열 이름, 단위, 각 반복의 정지 구간, 독립 외부 위치 레이블은 not found(미확인). 데이터 검증을 실행했다고 주장하지 않는다.

### 4.2 D2 — 실제 컨베이어 반복 정지 궤적(토트): 공개 그림

Daniel T. Simpson, Conveyor Repeatability Tests @ Amazon Robotics, 개인 기술 프로젝트 페이지(발행연도 not found, 동료심사 학술 논문 아님). https://danielsprojects.com/portfolio/tote-repeatability-tests

실제 롤러 이송에서 토트의 목표 정지 위치를 평가하기 위해 PLC와 광센서를 이용해 전후 왕복시키고 외부 레이저 거리센서로 정지 위치 및 오버슈트를 측정했다. 46개 시험에 걸쳐 여러 설정을 변경했다. 실측 롤러 속도 교정을 위해 회전계도 사용했다.

| 자료 위치 | 확인 내용 | 제한 |
|---|---|---|
| Fig. 1, Pseudocode | PLC/광센서 이송 경계, 예시 순방향 설정 610 mm/s, 역방향 15 mm/s, 대기 3 s 및 7 s | 의사코드 설정값이며 Fig. 5 시험의 모든 실제 입력 이력이라고 단정할 수 없음 |
| Fig. 2, Fig. 3 | 목표 속도에 도달하는/도달하지 못하는 상황의 계산 그림 | 독립 원시 속도 트레이스로 간주하지 않음 |
| Fig. 4, Fig. 5 | 외부 거리센서 구성; 약 40분간 반복 이송의 위치-시간 그림, 오버슈트 및 안정 위치 표시 | 그래프 개별 수치 CSV, 정확한 반복별 하중·감속 이력 not found |
| Appendix A | 파싱·정지 위치 추출용 Python 코드, 시간 및 거리 단위 주석 | 원시 로그 파일 자체와 최종 회귀계수 not found |
| 계측 불확도 | Banner LM550-KQP 거리센서, 센서의 밀리미터 수준 계측에 관한 저자 서술 | 실제 장착 상태 교정 불확도, 샘플 간격, 동기화 오차 not found |
| 목표 허용 범위 | 해당 작업셀의 가장자리 기준 +0/−60 mm | 사용자 사례의 작업 요구사항, 모든 팔레트의 허용치로 사용 금지 |

출처: 위 모든 행은 https://danielsprojects.com/portfolio/tote-repeatability-tests 의 해당 절/그림에 근거한다. 이 자료는 대상과 구조가 유사하고 정지 측정 방법을 검토하는 데 유용하지만, 개별 원시값을 확보하지 못했으므로 정량 홀드아웃 합격판정에 사용하지 않는다.

### 4.3 D3 — 실제 팔레트 위치결정 반복 측정 논문

R. Ryan Vallance, Chris Morgan, Alexander H. Slocum (2004), Precisely positioning pallets in multi-station assembly systems, Precision Engineering 28(2), 218–231. DOI 10.1016/j.precisioneng.2002.11.003. https://doi.org/10.1016/j.precisioneng.2002.11.003 ; 저자기관 공개 원문 https://pergatory.mit.edu/kinematiccouplings/documents/Papers/splitgroovecouplings.pdf

| 항목 | 확인 결과 |
|---|---|
| 원문 위치 | §3 후반, pp.230–231, Fig. 13(시험 구성), Fig. 14(반복 변위 기록) |
| 시험 | split-groove 기구의 팔레트를 2일간 수천 회 승강·재안착; 둘레의 정전용량 변위센서 4개로 반복 변위 계측 |
| 계측 | 센서 변위 범위 ±50 µm, 16-bit DAQ, 논문이 제시한 환산 해상도 약 0.76 nm/bit |
| 보고값 | 위치 반복성 약 ±5 µm; 논문이 비교한 기존 핀-구멍 팔레트 약 ±50 µm |
| 교란 | Sensor 1에서 약 24 h 주기의 열적 변화 및 약 10 µm 최대 진폭; 공압 계통과 연관된 약 2 h 주기 변동 보고 |
| 불확도/원시 자료 | 센서 해상도는 제공되나 측정 전체의 확장불확도와 기계판별 좌표로 환산하는 원시 CSV는 not found. Fig. 14는 공개 그림이며 연속 수치표가 아님 |
| 범위 | 마지막 위치결정 단계의 반복성에 관한 근거. 직선 이송 구간의 엔코더 궤적, 제동 시간 및 접촉 슬립의 근거 아님 |

Fig. 14의 그래프를 디지털화하더라도 원시 측정치와 구분하고 좌표 추출 오차를 별도 보고해야 한다. 이번 조사에서는 그림의 점을 추출하지 않았다.

### 4.4 D4 — 타이밍 벨트 서보의 외부 정지 위치 계측

Tamás Tornai, János Simon, László Gogolák, Igor Fürstner (2025), Accuracy Evaluation of a Linear Servo Positioning System, Actuators 14(12), 613. https://doi.org/10.3390/act14120613 ; https://www.mdpi.com/2076-0825/14/12/613

| 자료 위치 | 확인 결과 |
|---|---|
| §2.1–2.2, Fig. 1, 3, 5 | 타이밍 벨트 캐리지, 모터 엔코더와 별도 Cognex 카메라; 인증 게이지 블록으로 교정; 실제 시험은 외부 부하 없이 캐리지 질량만 사용 |
| 반복 측정 | 같은 조건에서 50회 반복; 인포지션 이후 200 ms에 카메라를 트리거하는 시험 절차 |
| §3.1.1, Fig. 8 | 200 rpm 설정에서 반복 정지 위치 편차 0.06–0.16 mm 보고 |
| §3.1.1, Fig. 9 | 동일한 200 rpm, 변경된 가감속 설정에서 편차 0.05–0.17 mm 보고 |
| 계측·정확도 | 보조 레이저 거리계 정확도 1 mm; 카메라 보정 오차 0.2 mm 미만이라고 보고. 이는 실제 보고한 위치 편차와 비슷하거나 더 큰 상한이다. 독립적인 세부 불확도 예산과 확장불확도는 not found |
| 원시 자료 | 반복 측정의 그림과 본문이 공개됨. 별도 원시 CSV/엔코더 시간열 다운로드 확인 not found; Data Availability는 논문 내 자료 및 저자 문의 안내 |
| 한계 | 본문의 Fig. 8 가감속 단위 표기에 200 m/s², Fig. 9 관련 설명에 300 mm/s²가 함께 나타난다. 동일 차원의 설정인지 원시 설정 파일 확인 not found. 본 보고서는 이 값을 가속도 계수로 채택하지 않음 |

해당 연구는 속도가 최종 오차에 더 큰 영향을 준다고 보고했으나, 무부하의 한 타이밍 벨트 축에 대한 결과이다. 계측 불확도와 단위 불일치가 해소되기 전에는 본 공정의 mm급 오차 허용치 결정 또는 정량 계수 식별에 직접 쓰지 않는다. 출처: https://www.mdpi.com/2076-0825/14/12/613

### 4.5 D5 — 벨트 표면 속도, 엔코더 측정 및 슬립 계측 논문

Piotr Bortnowski, Lech Gładysiewicz, Robert Król, Maksymilian Ozdoba (2020), Tests of Belt Linear Speed for Identification of Frictional Contact Phenomena, Sensors 20(20), 5816. https://doi.org/10.3390/s20205816 ; https://www.mdpi.com/1424-8220/20/20/5816 ; https://pubmed.ncbi.nlm.nih.gov/33066682/

| 원문 위치 | 내용 |
|---|---|
| §3, Fig. 3–5 | 벨트 표면속도 계측, 시험 온도 19.5 °C, 벨트 속도 1.40–4.15 m/s, 구동기 500–1500 rpm의 6단계. 증분 엔코더 2,000 pulses/rev |
| Fig. 5 | 회전수 설정별 벨트 속도 기록 그림. 위치 정지 반복 자료는 아님 |
| Table 2 | 원문 보고 MAE/RMSE(m/s): 엔코더 0.0171/0.0215, 유도센서 0.0514/0.0660, 고속카메라 0.0088/0.0112 |
| 범위 | 구동 풀리와 벨트 접촉의 탄성 슬립 식별. 팔레트-벨트 슬립과 구별 |
| 한계 | MAE/RMSE는 해당 시험의 측정오차 평가 지표이며 일반 센서의 확장불확도 또는 팔레트 오차가 아님. 공개 원시 CSV와 개별 표본의 교정 불확도는 not found |

엔코더 해상도가 높아도 실제 표면 접촉/진동 때문에 측정 오류가 남을 수 있다는 실험 근거이다. 위 수치의 대상이 벨트 속도임을 유지한다.

### 4.6 추가 데이터 기록(사용 제외)

- Javier Villoria-Ugidos, Alberto Martínez Gutiérrez, Rubén Ferrero-Guillén, Javier Díez-González (2026), State-Dependent Ball-Screw Positioning Error Dataset, Zenodo v1, https://zenodo.org/records/22768583 : 기록은 개발 데이터와 독립 홀드아웃 및 ISO 반복 측정을 설명한다. 조사 시점 검색 결과에 embargoed 표시가 있어 공개 원시 데이터로 채택하지 않았다. 관련 Mechanical Systems and Signal Processing 원고는 기록에서 심사 중으로 표시됨. 개별 데이터 검증: not found.
- Multisensor Conveyor Belt Dataset from the GAMHE 5.0 pilot line, Zenodo, https://zenodo.org/records/23320044 : 설비 상태 및 모터 속도·진동 등 센서 데이터 설명을 확인했다. 팔레트의 실제 반복 정지 위치 레이블과 동일 실험의 위치 트레이스는 not found. 설비 진단의 후보이지 M118 검증 데이터로 선정하지 않음.

### 4.7 데이터 요구 충족 수준

| 요구 | 판정 |
|---|---|
| 공개 엔코더 실측 시간열 + 명령 | D1의 공개 ZIP 기록 확인. 실제 파일 내용 검증 미수행 |
| 실제 팔레트 반복 정지/위치결정 그림 | D2(토트 정지) 및 D3(팔레트 위치결정), D4(서보 캐리지) |
| 같은 장치에서 모든 입력-실측 출력의 1:1 연계 원시 CSV | not found |
| 같은 자유 팔레트 장치에서 모터·벨트·팔레트의 동기화된 원시 궤적과 정지 좌표 | not found |
| 실제 팔레트 접촉쌍의 mu_s, mu_k 및 신뢰구간과 운전창 | not found |
| 공개 외부 위치 계측의 완전한 불확도 예산 | not found |
| 이 보고서에서 실제 홀드아웃 실험 실행 및 합격 판정 | 미실행, 검증 완료 아님 |

## 5. (e) 홀드아웃 검증 계약 — 사전 고정된 입력·예측·단위·허용치

NASA-STD-7009B(2024)는 모델과 시뮬레이션의 사용을 위한 수락기준을 프로젝트가 정하도록 하는 원칙을 제시한다. ISO 230-2:2014는 수치제어 축의 반복 직접측정에 대한 시험 방법을 제공한다. NIST는 계측 불확도와 분포의 평가를 설명한다. 아래는 이러한 원칙을 직선 이송에 적용한 제안이며, 본 보고서가 어떤 실측 검증을 통과했다는 뜻은 아니다. https://standards.nasa.gov/node/263 ; https://www.iso.org/standard/55295.html ; https://physics.nist.gov/cuu/Uncertainty/typeb.html

### 5.1 H0 — 코드 검증용 해석 케이스(가상; 독립 물리 검증 아님)

본 표의 수치는 설명 및 회귀시험을 위해 본 보고서에서 선택한 값이며, 문헌에서 측정된 설비 사양이 아니다. 운동학 근거: https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf

입력 이력: t=0에서 정지, L=1.200 m, V=0.400 m/s, A=0.500 m/s², D=0.400 m/s². 구간별 가속도는 처음 +0.500, 정속 0, 마지막 −0.400 m/s². 추가 지연·대기·클램프 없음.

| 항목 | 해석 예측 |
|---|---:|
| L_crit | 0.360 m |
| 가속시간 t_a | 0.800 s |
| 가속거리 | 0.160 m |
| 정속시간 t_c | 2.100 s |
| 정속거리 | 0.840 m |
| 감속시간 t_d | 1.000 s |
| 감속거리 | 0.200 m |
| 이동 완료 | 3.900 s |
| 목표 정지 위치 | 1.200 m |
| 정지 오차 | 0 mm |

제2 경계 케이스: L=0.180 m로 바꾸면 V_p=sqrt(0.36/4.5)=0.2828427 m/s, 정속시간 0, T=1.2727922 s. L=L_crit에서는 두 식이 연속이다. 이 값들은 위 운동학의 산술 결과이다. 입력값을 바꿔 경계 및 연속성 테스트를 추가한다.

M1의 강한 일정 슬립비 가상 시험: 동일 구동면 이동 이력에 s=0.02를 가정하면 최종 팔레트 위치 1.176 m, 정지오차 −24 mm, 동시에 정지하는 가정 하에서 시간 3.900 s. 구동면 제동 명령이 0.050 s 늦어지고 그동안 0.400 m/s로 정속을 유지한 뒤 같은 감속을 한다면, 구동면은 1.220 m, 팔레트는 1.1956 m, 오차 −4.4 mm, 구동 운동시간 3.950 s. 이것은 일정 s 근사의 코드 검증용 계산값이지 물리적으로 관찰한 슬립값이 아니다.

H0의 사전 코드 검증 기준 제안: 해석 해가 있는 double precision 이벤트 분할 적분에서 |T_pred−T_exact|<=1e-6 s, |x_pred−x_exact|<=1e-6 m, 전이 순서 일치. 이 기준은 제품팀이 선택하는 소프트웨어 수치오차 목표이지 공정 허용오차가 아니다. 스텝을 절반씩 줄이거나 사건 분할 후 차이가 감소하는지 검사. NASA V&V 원칙: https://standards.nasa.gov/node/263

### 5.2 H1 — 공개 엔코더 자료에 대한 독립 재생 계획(서보 하위 모델 한정)

자료: D1 Zenodo v1.0, https://zenodo.org/records/6399688. 공개 기록상 x/y 명령 궤적과 실측 반복 궤적이 존재한다. 제어기 및 엔코더 근거: https://cpsl.pratt.duke.edu/sites/cpsl.pratt.duke.edu/files/images/lesi_cnc19.pdf

**선택 규칙을 데이터 결과를 보기 전에 고정한다.** Table_1과 파일 메타데이터로 실험 조건 및 시간축을 먼저 식별한다. 동일한 기계/제어 설정의 유효 반복들을 원본 레코드 순서로 고정한다. 30회가 하나의 조건에 대응함이 확인되면 앞 20회를 개발, 뒤 10회를 홀드아웃으로 선언한다. 여러 조건이 섞여 있으면 조건별 반복으로 나누고 전체 제어 설정을 홀드아웃하는 방식으로 재등록한다. 이때 조건 확인을 위해 명령·메타데이터만 읽고 홀드아웃 실측값은 잠근다.

- 입력 이력: 공개 x축 명령 위치 시간열과 단위 및 원시 타임스탬프, 시작 x/v, 확인된 제어 설정. 2D 경로 전체를 임의로 직선 1D 운동으로 바꾸지 않으며, 명령 x(t)를 단일 축 입력으로 사용하는 범위를 명시한다.
- 예측: 모델 M0 또는 2.7절의 서보 어댑터가 계산한 x_hat(t), 속도, 정지 시각 및 정지 좌표. 동일 센서 양자화 계층을 적용한 y_hat도 저장한다. 홀드아웃 x 측정 신호를 모델 입력으로 사용하지 않는다.
- 출력: x 추종 오차 µm(또는 mm), 정지 위치 오차 µm, 시간오차 ms. 명령의 정지 구간 및 측정값에서 안정 위치를 추출하는 규칙을 사전 고정한다. 장시간 일정 명령 또는 끝단 정지 구간을 확인하지 못하면 정지 점수는 not found로 두고 궤적 점수만 산출한다.
- 불확도: 연관 보고서의 디지털 해상도 1 µm 및 전체 시스템 정확도 ±10 µm를 문서화한다. 측정기의 실제 확장불확도는 not found이므로 해상도만으로 합격을 선언하지 않는다.
- 허용치: 하위 모델의 엔지니어링 목표값(예시로 정지/추종 RMSE 50 µm, 정지 시간 MAE 20 ms)과 측정 불확도 가드밴드를 결과를 보기 전에 정할 수 있다. 이 수치는 제안값으로 문헌의 정확도 주장이나 실제 프로젝트 요구값이 아니다. 프로젝트 목적 및 계측능력에 따라 사전 변경·동결한다. 불확도가 허용치를 잠식하거나 실제 입력 시간축이 확인되지 않으면 판정 불가.

H1은 공개 ZIP의 실측 레코드를 실제로 실행하지 않은 계획이다. 모터/축의 엔코더 추종 모델 테스트로 제한하며 자유 팔레트의 슬립 및 정지오차 합격 근거로 승격하지 않는다.

### 5.3 H2 — 실제 자유 팔레트의 사전 등록 독립 실험(필수)

공개 자료 중 동일 대상의 완전한 입력-출력 쌍은 not found이므로 실제 장비 또는 실험실의 미사용 시험 조건을 선정해야 한다. 이 계약은 H0과 구분되는 물리 검증 설계이다. 권위 있는 방법 근거: https://www.iso.org/standard/55295.html ; https://standards.nasa.gov/node/263 ; https://danielsprojects.com/portfolio/tote-repeatability-tests

예시 장비 조건은 아래처럼 설정하되 실제 정격 안에서 선정한다. 모두 **제안용 수치**이며 제조사 보증이 아니다.

| 항목 | 개발용 | 홀드아웃 A(미사용 조합) |
|---|---|---|
| 총질량 | 4, 8 kg | 6 kg, 별도 식별 팔레트 |
| 이송 거리 | 0.60, 1.00 m | 1.20 m |
| 속도 제한 | 0.25, 0.50 m/s | 0.40 m/s |
| 가속·감속 크기 | 장비 정격 내 독립 설정 | 0.50, 0.40 m/s² |
| 센서/PLC | 개발 실험으로 trigger/지연 식별 | 같은 설정, 실제 타임스탬프 기록 |
| 외부 위치 | 교정 및 계수 식별 | 독립 위치 시간열과 정지 위치, 모델 입력에는 사용 금지 |
| 반복 | 예: 조건별 30회 | 예: 30회, 실행 순서와 시편 ID 고정 |
| 추가 홀드아웃 B | 해당 조건으로 적합하지 않음 | L=0.18 m, V/A/D 동일, 삼각형 구간 시험 |

입력 명령 이력: 출발 t0, 위 V/A/D, 목표 x*=1.2 m(또는 B의 0.18 m), 명령의 제동 트리거 위치 또는 시간 정책, 실제 구동 방식, 접촉쌍, 사전 측정 mu_s/mu_k, 저항, 벨트 속도 교정, 독립 지연 보정, 계측 해상도 및 샘플 간격. 온습도, 장력, 적재 편심 및 시편 상태는 메타데이터로 고정 또는 기록한다.

예측 계약: 개발 데이터로 식별한 계수만 사용하여 한 번의 사전 실행에서 x_hat(t), v_hat(t), t_brake, T_service, x_hat_stop, e_hat_stop, 예측 분포 또는 구간을 저장한다. 실제 v_b(t)를 입력으로 넣는 재생 검증과 PLC 명령만 입력하는 선행 예측 검증을 별도 시험으로 구분한다. 재생 검증은 같은 실험의 v_b를 입력으로 써도 되지만 x_p의 홀드아웃 데이터는 입력으로 써서는 안 된다. 선행 예측 검증은 v_b도 예측 대상이다.

구체적인 기준 프로파일 예: H0과 같은 운동학을 명령 이력으로 사용하면 0.8 s 가속, 2.1 s 정속, 1.0 s 감속이다. 이는 M0의 예측이며 실제 자유 팔레트의 정지 위치 및 시간은 측정된 마찰·지연 계수를 M2/M3에 넣어 사전 계산해야 한다. 실제 계수가 확보되기 전의 H2 예측 수치: not found. 따라서 현재 H2 결과를 3.9 s 및 0 mm로 채택하지 않는다.

보류 시험의 시작·정지·완료 원시 타임스탬프를 독립 계측 장치에서 보존한다. 정지 오차는 목표 좌표 대비 실제 팔레트 좌표이고, 예측 오차는 실측 정지 오차와 예측 정지 오차의 차이라는 점을 구분한다. 제어기 Done 이후 실제 이송이 실패한 사례와 중단/시간초과 사례도 제거하지 않는다.

### 5.4 오차 지표 및 표본 분모

n은 홀드아웃에서 유효한 관측-예측 짝의 수, N_start는 시작된 전체 시도 수, e_j는 실제 정지 위치−목표 위치, r_j=e_hat_j−e_j는 모델 잔차이다.

$$
\mathrm{Bias}_{x}=\frac1n\sum_{j=1}^n r_j,\quad
\mathrm{MAE}_{x}=\frac1n\sum|r_j|,\quad
\mathrm{RMSE}_{x}=\sqrt{\frac1n\sum r_j^2}.
$$

모두 mm로 보고한다. 시간은 r_T,j=T_hat_j−T_obs,j로 동일 지표를 계산하고 ms 또는 s로 표시한다. 상대 시간 오차는 분모 T_obs,j>0일 때 100|r_T,j|/T_obs,j(%)로 정의한다. 주행거리 0이나 목표 정지 오차 0인 경우를 분모로 하는 상대 오차는 사용하지 않는다.

실측 반복성은 동일 조건·동일 접근 방향별로 평균 e_bar=(Σe_j)/n, 표본표준편차 S_e=sqrt(Σ(e_j−e_bar)²/(n−1)), 범위 max(e_j)−min(e_j)로 제안한다. 이는 본 보고서의 일반 통계 지표이며 ISO 230-2 규정 파라미터와 동일하다고 주장하지 않는다. ISO 정식 적합성 보고를 하려면 해당 표준 원문과 시험 조건을 적용해야 한다. https://www.iso.org/standard/55295.html

실패율 = N_failed/N_start, 시간초과 포함. 합격률 = N_pass/N_start. 완성된 시도만을 대상으로 잔차를 계산하는 경우 그 분모 n을 명시하고 전체 실패율을 함께 보고한다. 반복 조건의 표준편차, 편향, 극단값 및 모델의 확률구간 포괄률을 각각 관리한다. Bortnowski 등의 MAE/RMSE 지표 사용 참고: https://doi.org/10.3390/s20205816

### 5.5 허용치와 불확도 사전 결정

먼저 실제 다음 공정의 허용 위치오차 T_process(mm), 허용 서비스시간 T_service,max(s), 모델이 의사결정에 필요한 분해능을 생산기술/품질팀에서 정한다. 모델 검증 허용차 T_model을 실제 공정 허용차와 별도로 할당한다. 공급사 스펙이나 연구 논문의 최저 오차를 곧바로 채택하지 않는다.

NIST의 불확도 원리에 따라 외부 위치측정 표준불확도 u_x를 교정, 양자화, 설치, 온도, 동기화 및 반복 측정 등의 성분에서 평가한다. 독립 성분이라는 가정 하에서:

$$
u_x^2=u_{\rm cal}^2+q^2/12+u_{\rm align}^2+u_{\rm thermal}^2+v^2u_t^2+u_{\rm other}^2.
$$

v는 해당 측정 시점 속도(m/s), u_t는 시간 동기화 표준불확도(s), 나머지 위치 성분은 m이다. 정지 시 v≈0이더라도 트리거 기준 위치 계산에는 이동 시의 동기화 오차를 적용한다. 평균의 불확도와 한 사이클의 오차 분산을 구분한다. 동일 계측기를 사용하는 차이 계산은 공통 오차 상관을 검토한다. https://physics.nist.gov/cuu/Uncertainty/typeb.html

예시 판정 계약(실측 결과를 보지 않은 상태에서 정한 제안값, 제조사 보증 아님): 실제 인계 위치 ±5 mm의 요구가 있고 그중 2 mm를 모델 오차 예산에 배정하며, 시나리오 간 0.2 s의 이송시간 차이를 판별해야 할 경우 모델 시간오차 예산을 0.05 s로 정한다. 외부 위치계의 확장불확도 U_x가 0.5 mm라고 가정하면 개별 오차에 대한 가드밴드 판정은 |r_x|+U_x<=2 mm, 즉 |r_x|<=1.5 mm. 시간계 U_T=0.005 s라고 가정하면 |r_T|+U_T<=0.05 s이다. 확장불확도 가정이 충족되는지는 실제 교정으로 확인해야 한다.

가드밴드 설정의 참고 문서: ILAC-G8:09/2019, Guidelines on Decision Rules and Statements of Conformity, §4, https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf . 위 식은 본 연구의 보수적 선택 예이며 ILAC이 본 팔레트의 허용치를 규정한 것이 아니다.

통계 수락 규칙은 결과를 보기 전에 정한다. 제안: 모든 유효 홀드아웃에 대해 개별 가드밴드와 평균/최대 잔차를 보고하고, 타임아웃/스톨이 하나라도 발생하면 별도 실패로 처리. 단지 30회 모두 성공했을 때 전체 모집단에서 100% 성공한다는 결론을 내리지 않는다. 목표 신뢰수준과 허용 실패율에 맞춰 필요한 독립 반복 수 및 이항 신뢰구간 계산법을 사전 결정한다. 사용자 요구 정밀도/리스크/표본 수가 아직 주어지지 않았으므로 최종 합격 기준은 not found.

## 6. 이산시간 공통 물리 엔진 구현안

### 6.1 상태, 이벤트, 적분

권고 상태는 x_b, v_b, x_p, v_p, phase, contact_mode, t, sensor_latch, stop_trigger_time, settled_since, locator_state, accumulated_energy, accumulated_slip_distance, failure_flags이다. 공작물 ID, 접촉쌍 ID, 사용 계수의 측정 출처 및 운전 창을 같이 저장한다. 기존 공장 엔진의 큰 틱과 물리 서브스텝을 구분하고 출발/가속종료/정속종료/감속종료/센서트리거/슬립 전환/스토퍼접촉/인계 이벤트의 실제 시간을 보존한다. 이는 Siemens 운동 프로파일·Duke 실시간 축 연구를 참고한 설계 제안이다. https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; https://cpsl.pratt.duke.edu/sites/cpsl.pratt.duke.edu/files/images/lesi_cnc19.pdf

한 구간에서 가속도 a가 일정한 경우 h초 서브스텝에서

$$
v_{k+1}=v_k+a h,\quad
x_{k+1}=x_k+v_k h+\frac12 a h^2.
$$

이는 구간의 정확한 해이다. 구간 중 v=0, v=V, w=0 또는 센서 위치에 도달하면 해당 시각을 해석적으로 찾거나 근찾기로 스텝을 분할한다. 속도를 단순히 잘라내고 x를 전체 스텝의 이전 가속도로 전진시키면 거리 오차가 생길 수 있다. 이는 위 적분식의 직접적인 결과이다.

권고 의사코드:

~~~text
advance(state, h, inputs):
    while remaining_time > 0:
        evaluate motor command, speed cap, force and contact mode
        find earliest phase / speed / contact / sensor / stop event
        dt = min(remaining_time, time_to_event)
        integrate x_b, v_b, x_p, v_p on this segment
        integrate energy, relative slip distance
        update time and sensor/PLC events
        switch stick/slip or motion phase when applicable
        if stopped: verify speed/position dwell and locator state
        if outside calibrated domain or rated limits: flag / fail
        remaining_time -= dt
    return state and timestamped events
~~~

서브스텝의 수치 허용치는 사용 목적과 해석 회귀시험으로 결정한다. 정지 이벤트를 큰 틱 말로 강제로 올림하면 실제 위치가 추가 이동하지 않더라도 완료 시간의 지연이 생긴다. 일정 속도 v에서 이벤트 양자화로 발생할 수 있는 추가 위치오차의 1차 규모는 v*h이다. 시간 이벤트를 정확히 기록하고, 제어기의 실제 샘플링 지연은 물리/제어 계수로 별도 남긴다. 고정 h의 보편적 수치: not found. 수학적 도출 및 관련 문헌: https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; https://cpsl.pratt.duke.edu/sites/cpsl.pratt.duke.edu/files/images/lesi_cnc19.pdf

### 6.2 레시피, 계수, 입력/출력 스키마 예시

아래 스키마는 구현 권고이며 실제 저장소의 기존 인터페이스를 확인해 작성한 코드가 아니다.

~~~yaml
profile: straight_pallet_transfer
model_version: M118-proposed
mode: FREE_FRICTION_TRANSFER
inputs:
  pallet_id: required
  mass_kg: measured
  path_length_m: measured
  commanded_speed_m_s: configured
  commanded_accel_m_s2: configured
  commanded_decel_m_s2: configured
  jerk_limit_m_s3: configured_or_null
  motion_start_timestamp_s: logged
  brake_trigger_policy: required
  stop_target_m: measured
parameters:
  material_pair_id: required
  mu_static: independently_calibrated_or_null
  mu_kinetic: independently_calibrated_or_null
  guide_resistance_N: independently_calibrated_or_null
  drive_velocity_calibration: required
  brake_delay_s: independently_calibrated_or_null
  sensor_pitch_m_per_count: measured
  sensor_bias_m: calibrated
  sensor_uncertainty_m: calibrated_or_null
  calibrated_envelope: required
  coefficient_provenance: required
states:
  drive_x_m: dynamic
  drive_v_m_s: dynamic
  pallet_x_m: dynamic
  pallet_v_m_s: dynamic
  stick_slip_mode: dynamic
  phase: dynamic
  sensor_latch: dynamic
  elapsed_time_s: dynamic
outputs:
  movement_time_s: predicted
  service_time_s: predicted
  stop_position_m: predicted
  signed_stop_error_mm: predicted
  peak_overshoot_mm: predicted
  relative_slip_distance_m: predicted
  electrical_energy_J: measured_or_estimated
  ready_for_handoff: boolean
  out_of_domain: boolean
  validation_status: required
~~~

계수가 not found일 때 임의의 정지오차 정규분포나 고정 0.02 슬립비를 production 기본값으로 넣지 않는다. 유효 계수가 없으면 unknown, scenario_only, unvalidated 또는 out_of_domain으로 표시하고 M0의 이상 이동시간과 가정만 제공하는 방식이 적절하다. NASA-STD-7009B의 사용 목적별 신뢰성·수락기준 원칙을 적용한 본 보고서의 권고이다. https://standards.nasa.gov/node/263

### 6.3 모델 선택 절차 및 채택 기준

1. 이동 시간만 필요하고 미끄럼·정지 정확도가 요구되지 않는 경우 M0을 사용하되, 해당 실효 V/A/D가 확인된 조건으로 한정한다.
2. 자유 팔레트에 대해 실제 위치 정확도가 필요하면 M2 및 M3를 조합하고, 상대좌표를 계측한다. 계수 식별 전 M1은 제한적 감도 분석에만 사용한다.
3. 서보 축은 M0 또는 저크 프로파일과 별도의 추종/안정화 어댑터를 사용한다. 자유 마찰계수를 타이밍 벨트의 직접 구동 전달 모델에 강제하지 않는다.
4. 기계식 정지는 M4로 별도 처리하고 정지 위치와 인덱싱 완료 좌표를 분리한다.
5. 공개 D1은 엔코더 궤적 재생, D2는 정지 실험 설계, D3은 위치결정 반복성, D4는 서보 외부 검증, D5는 실제 벨트 속도 계측에 제한적으로 사용한다.
6. H0 구현 검증 후 H1 공개 데이터 검증, H2 실제 독립 검증을 별도 기록한다. H2 수락 전에는 실제 팔레트 정지오차 정확도 확보라고 판정하지 않는다.

근거: https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; https://www.woerner-gmbh.com/en/support/technology ; https://doi.org/10.3390/act14120613 ; https://zenodo.org/records/6399688 ; https://standards.nasa.gov/node/263

## 7. 최종 판정 및 미확보 근거

확립된 부분은 일정 가속도 운동학과 제동 거리, 명시된 가정 하에서의 마찰력 근사이다. 산업 실무에 있는 파라미터는 속도/가속/감속/저크 명령과 장비별 추진력·감쇠 범위이다. 직접적인 자료가 부족한 부분은 실제 팔레트의 양방향 마찰계수 및 속도 의존성, 실제 센서/제어 지연 분포, 반복 정지 오차 분포와 환경 의존성이다.

이 모델은 간단한 이동시간 엔진으로는 바로 구현할 수 있지만, 실측 정지오차까지 검증된 공정 모델로 등록해서는 안 된다. 특히 스토퍼 카탈로그의 마찰 설계값을 실험 정마찰계수로 바꾸거나, 서보 제조사 정확도를 자유 팔레트 정지오차로 바꾸거나, 다른 연구 장치의 엔코더 자료와 팔레트 위치결정 반복성을 하나의 검증 데이터처럼 결합하는 것은 근거가 부족하다.

이번 보고서에서 not found인 핵심 항목: 대상 자유 팔레트의 재질/하중/속도별 독립 mu_s·mu_k 범위, 동일 장치에서 완전히 짝지어진 원시 입력·벨트/팔레트 동시 궤적·반복 정지 좌표·계측 불확도, 범용 슬립률과 정지 편차 계수, 실제 장비의 사전 수락 기준 및 실제 홀드아웃 실행 결과. 일부 원문 접근 및 PDF 페이지 이미지 확인 실패가 있었고 이를 개별 수치의 확정에 사용하지 않았다.

## 8. 권고-출처 URL 대응표(최종)

| ID | 권고 | 근거 수준/범위 | 지원하는 원문 URL |
|---|---|---|---|
| M118-R01 | 질량·거리·실제 가감속·목표좌표·정지 및 인계 이벤트를 계측 계약으로 고정 | 제조사 구동 설계 및 반복 직접측정 표준에 근거한 제안 | https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; https://www.iso.org/standard/55295.html |
| M118-R02 | 사다리꼴/삼각형 운동식과 정지거리 해석식을 기준 모델로 채택 | 확립된 운동학, 가정 내 해석적 도출 | https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf |
| M118-R03 | 저크 한계를 별도 파라미터로 노출하고 필요하면 S-curve로 전환 | 제조사 기술 문서 | https://cache.industry.siemens.com/dl/files/206/109754206/att_937288/v1/s71200_motion_control_function_manual_en-US_en-US.pdf ; https://cache.industry.siemens.com/dl/files/569/109475569/att_1152171/v1/LCalcMC_SIMATIC_V1_1_en.pdf |
| M118-R04 | 구동면·팔레트의 독립 좌표, 정/동마찰 전환을 구현 | 마찰 근사 및 상대속도 관측 근거 | https://openstax.org/books/university-physics-volume-1/pages/6-2-friction ; https://doi.org/10.3390/s20205816 |
| M118-R05 | 실제 접촉쌍에서 정·동마찰 계수와 환경 의존성 독립 측정 | 동료심사 실험 방법; 대상 계수 not found | https://doi.org/10.2195/lj_Rev_prims_en_201906_01 ; https://doi.org/10.3390/app151810204 ; https://doi.org/10.1016/j.powtec.2013.04.031 |
| M118-R06 | 제조사 마찰 설계 범위는 사전값/용량표로만 사용 | 제조사 설계 예시, 독립 검증 아님 | https://www.woerner-gmbh.com/en/support/technology |
| M118-R07 | 스토퍼 접촉·감쇠·추진력 용량을 별도 검사 | 제조사 기술식과 구체적 허용표 | https://www.woerner-gmbh.com/en/support/technology ; https://www.woerner-gmbh.com/en/products/stopper-separating-stops/dbs-18 |
| M118-R08 | 서보·기계식 위치결정·자유 마찰반송의 정지 정확도를 구분 | 제조사 장비 구성, 실험 연구 | https://www.boschrexroth.com/en/us/rexrothi40/products/ts-2plus/ ; https://doi.org/10.1016/j.precisioneng.2002.11.003 ; https://doi.org/10.3390/act14120613 |
| M118-R09 | 엔코더 카운트 해상도, 교정 정확도, 실제 팔레트 위치를 분리 | 제조사 정의와 실험 계측 | https://www.renishaw.com/en/optical-encoders-frequently-asked-questions--34674 ; https://doi.org/10.3390/s20205816 ; https://doi.org/10.3390/act14120613 |
| M118-R10 | 트리거 지연·오버슈트·안정 위치를 별도 저장 | 실제 토트 시험 사례, 운동학 | https://danielsprojects.com/portfolio/tote-repeatability-tests ; https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf |
| M118-R11 | 전력계 적분 및 구동력 기반 에너지 예산 연결, 회생 및 공회전 분리 | 구동기 전력 설계 및 에너지식에 기반한 제안 | https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; https://openstax.org/books/university-physics-volume-1/pages/6-2-friction |
| M118-R12 | 공개 D1의 엔코더 ZIP을 서보 하위 모델의 홀드아웃에 활용 | 공개 데이터 기록 및 연구 보고서; 이번 검증 미실행 | https://zenodo.org/records/6399688 ; https://cpsl.pratt.duke.edu/sites/cpsl.pratt.duke.edu/files/images/lesi_cnc19.pdf |
| M118-R13 | 반복 정지 그림 및 팔레트 위치결정 시험을 별도 참고 | 현장 사례 및 동료심사 연구, 원시 CSV not found | https://danielsprojects.com/portfolio/tote-repeatability-tests ; https://pergatory.mit.edu/kinematiccouplings/documents/Papers/splitgroovecouplings.pdf |
| M118-R14 | 실제 위치 추종 시험의 속도 의존성 및 외부 위치 오차를 추가 모델 선택 근거로 사용 | 단일 무부하 서보 실험; 일반화 금지 | https://doi.org/10.3390/act14120613 |
| M118-R15 | 양자화·교정·동기화 불확도 평가, 판정 가드밴드 사전 동결 | 계측 원칙과 적합성 판정 지침 | https://physics.nist.gov/cuu/Uncertainty/typeb.html ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf |
| M118-R16 | 코드 검증 H0, 공개 축 재생 H1, 실제 자유 팔레트 H2를 별개 판정 | 모델 V&V 표준 원칙; H1/H2 통과 not found | https://standards.nasa.gov/node/263 ; https://www.iso.org/standard/55295.html |
| M118-R17 | 물리 서브스텝을 사건에서 분할, 스냅샷 및 정확한 시각 보존 | 운동학과 실시간 축 연구에 근거한 설계 제안 | https://cache.industry.siemens.com/dl/files/407/13472407/att_88465/v1/mc24_kompend_e.pdf ; https://cpsl.pratt.duke.edu/sites/cpsl.pratt.duke.edu/files/images/lesi_cnc19.pdf |
| M118-R18 | 적용 범위를 벗어나면 미검증 표시, 근거 없는 계수를 기본값으로 채택 금지 | 수락기준과 사용 목적의 명시, 계수 조건 의존 실험 | https://standards.nasa.gov/node/263 ; https://doi.org/10.3390/app151810204 ; https://www.woerner-gmbh.com/en/support/technology |
