---
id: S112-webgpt-practice
question_id: S112
domain: semiconductor-processes
source: webgpt-practice
title: 뒷면 연삭의 두께 편차와 냉각수 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_BACKGRIND 행의 공정 모델·실측 연결 한계
---
# S112 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S112 실무 관점 연구 보고서 — 백그라인딩 최종 두께 편차(TTV): 장비의 실제 계측·보정·승인 계약

조사일: 2026-11-29. 대상: TAKT 단위 공정의 재료 변화 모델 및 독립 검증 라이브러리.

## 0. 결론 및 기존 조사와의 차이

**추천: 반경별 제거량·탄성 지연 모델을 유지하되, 실제 장비의 두께 게이지, 단계별 종료 제어, 척별 드레싱/기울기, 공정점별 접촉 노출 및 휠 상태를 결합하는 공정 어댑터로 구현한다.** 장비별 교정 없이 최종 두께나 TTV를 보증하는 보편 계수는 발견하지 못했다.

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S112/webgpt.md (master, 읽은 blob e854710f32407a0af876a7f1fd322fbd4fe9d7a2)를 먼저 읽었다. 그 보고서는 Liu 등의 반경 기하, Yin 등의 SSD, Hashimoto 등의 연삭 지연, MF1530/MF533 및 F50을 상세히 다뤘다. 여기서는 이를 다시 문헌별로 요약하지 않는다. 새로 확인한 주요 근거는 DISCO의 2025년 DGP8762 실험, AutoTTV/Regrind, 실제 장비 사양, Precitec 계측 백서, SEMI 3D4/3D12/3D18/E134, ISO 기계축·열변형·유량 계측, Shinko의 공정 특허, DISCO의 손상·엣지 가공 기술보고서 및 산업 연구기관 imec 자료이다.

| 새 실무 근거 | 우리 모델에서의 변화 |
|---|---|
| DGP8762에서 척 자체연삭 직후에도 오목 두께 형상이 남고, 레시피/척 기울기 변경으로 개선 | 축방향 강성 단독 결정론을 폐기하고 접촉점 분포와 보정 상태를 별도로 식별. https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |
| AutoTTV와 동일 웨이퍼 재연삭 기능 | 개방루프 물리와 폐루프 품질 제어를 분리. https://athqga01.disco.co.jp/eg/solution/library/grinder/autottv.html |
| 실제 Si 층 두께와 척 기준 단차가 서로 다른 게이지 관측량 | 센서 이름만으로 두께를 판단하지 않고 적층 구조·측정 방식을 명시. https://discousa.com/eg/solution/library/grinder/ncg.html ; https://www.precitec.com/fileadmin/fileadmin/publications-en/precitec-chrocodile-2-dps-non-contact-non-destructive-wafer-stepheight-measurement-whitepaper.pdf |
| 낮은 강성 및 접합 웨이퍼에 별도 SEMI 가이드 | 지지 조건과 측정 마스크를 모델 검증 계약에 고정. https://store-us.semi.org/products/3d01200-semi-3d12-guide-for-measuring-flatness-and-shape-of-low-stiffness-wafers ; https://store-us.semi.org/products/3d00400-semi-3d4-guide-for-metrology-for-measuring-thickness-total-thickness-variation-ttv-bow-warp-sori-and-flatness-of-bonded-wafer-stacks |
| 산업 연속 가공에서 척별 결과 및 장수별 편차를 추적 | 척/휠/로트 계층의 상태를 저장하고 웨이퍼 한 장만으로 승인하지 않음. https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |

### 0.1 근거 표시와 가정

- [확립] 정의, 차원·보존 법칙, 공개 표준의 확인된 적용 범위, 특정 실험의 관찰 사실. 해당 실험 밖으로 일반화하지 않는다.
- [관행/벤더] 상용 장비 기능, 운용 안내, 카탈로그 정격 또는 공급사 자체 시험. 독립 검증과 다르다.
- [제한/논쟁] 제조사 해석, 측정 방법 차이, 조건 혼재 또는 적용범위 문제.
- [제안] 본 보고서에서 설계한 식·계측·실험·판정 절차. 표준에 실린 공식 구현이나 문헌의 실제 결과라고 주장하지 않는다.
- not found: 이번 검색에서 공개적으로 직접 확인할 수 있는 요청 근거를 찾지 못했다. 0 또는 존재하지 않음이라는 뜻이 아니다.

가정: 초기 범위는 원형 단결정 Si 웨이퍼의 후면 습식 회전 인피드 연삭이다. 앞면 보호/지지 구조와 척 ID가 알려져 있고 Si 자체 두께를 예측한다. 테이프 없는 bare Si 검증을 우선하고 테이프/본딩을 별도 교정한다. 후속 CMP, 드라이 폴리싱, 식각 및 다이싱은 별개의 재료 변화 공정으로 남긴다. 실제 고객 레시피, 제품 공차, 장비 serial number는 제공되지 않았다. 수치 실험 예시는 안전한 장비 레시피를 보증하지 않으며 장비 제조사 승인 범위 안에서만 실험한다.

조사 방식: 일반 채팅 웹 검색. SEMI/ISO 공식 표준 공개 개요, 제조사 제품·기술지원·공개 PDF, 산업계 특허와 연구기관 논문 초록을 조사했다. PDF 중 DISCO TR24-01 pp.2–4, Tech Briefing 2025 p.16, TR16-06 pp.2–3, TR16-09 pp.2–3 및 Precitec 백서 p.2는 페이지 이미지도 확인했다. Revasum PDF의 본문은 읽었으나 이미지 요청은 캐시 오류; KR101239997B1/US7666064B2 및 일부 DISCO 페이지는 직접 열기 캐시 오류로 공개 검색 색인까지만 사용했다. 표준 유료 전문은 확보하지 않았다. 해당 자료의 전문 조항·불확도·고객별 운용 수치를 추정해 채우지 않는다. IEC/VDA/VDI/ASTM/SAE에서 백그라인딩의 TTV·연삭 지연·손상 계수와 합격치를 직접 규정하는 공개 원문: not found. 금속 연삭 안전 표준을 반도체 Si 제거식으로 전용하지 않는다.

## 1. (a) 실제 공정 경계와 센서 계약

### 1.1 공정은 한 개의 일정 속도 제거기가 아니다

[관행] DISCO의 상용 DFG8360 공정 설명은 카세트 반출, 위치 조정, 세정, 척 고정, 연삭, 스피너 세정·건조 및 카세트 복귀를 구분한다. 출처: DISCO, DFG8360 product information (연도 not found), https://www-hq.disco.co.jp/eg/products/grinder/dfg8360.html . 제조사의 극박화 사례에서는 목표 두께에 가까워지면서 이송을 낮추고 휠·테이프·운용 조건을 함께 최적화한다. 출처: DISCO, Ultra-Thin Grinding, https://www.disco.co.jp/eg/solution/library/grinder/thin.html .

[제안] 공장 이벤트와 재료의 물리 시간을 분리한 공정 상태 기계:

| 상태 | 물리 입력 | 출력/전이 조건 |
|---|---|---|
| 준비 | 웨이퍼 초기 두께맵, 지지층, 척 ID, 휠 ID, 드레싱 이력 | 센서 영점, 자격 확인, 초기 상태 저장 |
| Z1 거친 연삭 | 실제 축 위치, 휠/척 속도, 물 유량/온도, 목표 중간 두께 | 중간 두께와 잔류 손상, 휠 마모 |
| Z2 정밀 연삭 | 실제 제거 여유, 별도 휠과 계수, 단계별 이송 | 목표 근처에서 감속 및 정지 판단 |
| 유지(스파크아웃) | 이송 0이나 접촉 여부 및 회전·유량 유지 기록 | 부하와 제거율의 감소, 최종 형상 |
| 선택: 재연삭 | 중간 측정, 척 자세 명령, 남은 여유 | 동일 웨이퍼에서 보정한 후 연삭 |
| 분리/세정/건조 | 이송 후퇴, 냉각·지지 상태 변경 | 측정 조건이 고정된 최종 맵과 품질 플래그 |
| 다음 공정 | SSD·균열·외주 형상과 최종 Si 두께 | 별도 응력 제거/다이싱 프로세스의 초기 상태 |

근거: DISCO AutoTTV 및 극박화 운용 사례 https://athqga01.disco.co.jp/eg/solution/library/grinder/autottv.html ; https://www.disco.co.jp/eg/solution/library/grinder/thin.html . 제조사가 제공하는 기능과 위 제안 상태 이름이 일치한다고 주장하지 않는다.

### 1.2 실제 계측 항목과 독립 교정

[제안] 아래 열은 권장 취득 방법이지 각 장비의 표준 설치 센서 목록이 아니다. NC/PLC 원시값, 외부 계측기의 공통 시간 기준, 공정 이벤트 및 제품 ID를 함께 보존한다.

| 물리 입력 | 단위 | 실제 취득·독립 교정 방법 | 근거 및 제한 |
|---|---|---|---|
| 실제 축 위치 z, 명령 z_cmd, 이송 f | µm, µm/s | 컨트롤러의 실제 위치 기록과 명령값을 따로 수집. 기준 블록, 외부 교정 변위계 또는 레이저 간섭계로 영점·반복 위치 오차 확인. 접촉 개시 시각과 구간별 축 미분 기록 | ISO 230-2:2014는 NC축의 직접 반복 위치 시험을 다룸. https://www.iso.org/standard/55295.html |
| 휠 n_s, 척 n_w | rpm | 실제 속도 피드백과 명령을 분리, 필요시 승인된 외부 회전속도계로 확인. 회전 방향과 휠 유효 직경도 기록 | DFG8560 정격 공개 예 https://disco.co.jp/eg/products/grinder/dfg8560.html |
| 휠 상태 W | ID, µm, mm³, A, W | 제조사/mesh/결합재/lot, 설치·드레싱 시각, 실제 축방향 높이 변화, 누적 제거량, 무부하와 부하 전력 또는 전류. 정상상태, 신규 휠, 드레싱 후를 구분 | DISCO 휠 관련 운용 조건 https://www.disco.co.jp/eg/solution/library/grinder/thin.html ; https://www.disco.co.jp/eg/support/machine_trouble/ |
| 연삭수 q_g와 스핀들 냉각수 q_c | L/min | 노즐 공급 회로와 스핀들 순환 회로를 따로 기록. 승인된 시험 배관에서 교정 유량계와 일정 시간의 질량 수집 비교. 노즐 밸브 상태/공급 온도/압력, 필터와 물 종류 기록 | ISO 4185:1980 질량식 유량 계측 https://www.iso.org/standard/9959.html ; DISCO 운용 안내 https://www.disco.co.jp/eg/support/machine_trouble/ |
| 척 지지 및 드레싱 | µm, rad, 압력 단위 | 척 ID·마지막 드레싱·자세 명령/실제 자세·접촉면 높이맵·진공 설정·센서 상태. 테이프 종류와 도포 후 실제 높이맵을 기록 | https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf ; https://disco.co.jp/eg/solution/library/grinder/ttv.html |
| 온도 T | °C | 연삭수/냉각수 입출구, 기계 구조, 주변 공기. 무부하 회전과 열 안정 시험 중 축/척/게이지 드리프트 기록 | ISO 230-3:2020 열변형 시험 https://www.iso.org/standard/73291.html |
| 정상력 F_n 및 모터 부하 | N, W, A | 연구용 별도 안전 승인된 교정 하중-변위 실험 및 가공 힘 기준시험. 생산 전류는 직접 정상력으로 사용하지 않고 동시계측으로 변환표를 만든다 | DISCO의 전류 이상 대응 https://www.disco.co.jp/eg/support/machine_trouble/ ; 공개된 양산 장비의 전류→정상력 변환계수 not found |
| 실시간 두께 y(t) 및 최종 h(r,θ) | µm | 게이지 측정 대상(척 기준 단차/Si 층/전체 적층), 센서 모델, 온도·지지·좌표 및 교정 기록; 독립 오프라인 맵과 비교 | https://discousa.com/eg/solution/library/grinder/ncg.html ; https://www.precitec.com/us/optical-3d-metrology/applications/wafer-inspection/ |
| SSD와 응력 | µm, MPa | 공정 분할 표본에 단면 TEM, μ-Raman, 별도 균열 검출. 검출 한계와 좌표·결정방향 기록 | DISCO TR16-06 Fig.3–5 https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-06_Wafer%20ultra-thinning%20process%20for%203D%20stacked%20devices%20and%20the%20influences%20on%20the%20device%20characteristics_20160610.pdf |

정의 및 단위 유도(본 보고서의 계측 연산):

$$f_k=(z_{k+1}-z_k)/\Delta t_k\quad[\mu m/s],\qquad \omega_s=2\pi n_s/60\quad[rad/s],\qquad v_s=\pi D_s n_s/60\quad[m/s].$$

z는 아래 방향을 양으로 정의한 실제 축 변위 [µm], 시간은 s, D_s는 유효 휠 지름 [m], n_s는 rpm이다. v_s는 휠 원주 속도이며 웨이퍼 표면에 대한 국소 상대속도와 동일하지 않다. 척 회전도 같은 단위 환산을 적용한다. 실제 이송은 제거량이 아니다.

ISO 4185의 질량-시간 원리에 따른 유량 교정식(단위 유도):

$$q_{\rm ref}=\frac{60(m_2-m_1)}{\rho_l\Delta t}\quad[L/min],\qquad V_{\rm nozzle}=\sum_k q_{g,k}\Delta t_k/60\quad[L/wafer].$$

m은 kg, 밀도 ρ_l은 kg/L, Δt는 s. 수집 질량·온도·시간의 교정과 누설/배수 상태를 고려한다. q_g는 해당 웨이퍼의 실제 노즐 유량; 순환 냉각수 사용량 또는 시설 신수 사용량과 구별한다. 출처: https://www.iso.org/standard/9959.html . ISO/AWI 4185 개정 프로젝트(2026)도 있으나 아직 제정 완료된 표준은 아니다: https://www.iso.org/standard/94701.html .

### 1.3 현장 데이터 취득 표준과 측정 실패 처리

SEMI E134-1225는 이름 있는 data collection plan을 통해 이벤트, 예외, trace 데이터를 취득하고 실행 상태를 관리하는 명세다. SEMI 정보/제어 목록에는 E125 장비 자기기술, E90 기판 추적, E157 모듈 공정 추적, E151/E160 데이터 품질 관련 표준도 포함된다. 출처: https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.semi.org/en/products-services/standards/information_and_control .

[제안] 실제 장비의 EDA 지원 여부와 제공 항목/샘플률을 설치 시점에 확인한다. 불가능하면 승인된 장비 로그와 오프라인 계측의 시간 정렬을 사용한다. 다음 네 가지 테이블을 분리한다.

- trace: equipment_id, module_id, chuck_id, wafer_id, stage, t_s, z_cmd_um, z_actual_um, wheel_rpm_signed, chuck_rpm_signed, grind_water_L_min, spindle_coolant_L_min, water_degC, power_W, current_A, normal_force_N, gauge_raw_um, gauge_type, gauge_valid.
- events: contact_start, rough_end, fine_start, feed_change, hold_start, lift, measure, regrind, wheel_change, dress, chuck_adjust, alarm, cleaning_end. 각 이벤트의 실제 시각과 원시 상태 코드.
- material: wafer_id, layer_id, x_mm, y_mm, thickness_um, support_id, edge_mask, temperature_C, calibration_id, u_um, stage.
- maintenance: wheel_id, bond, grit, segment_geometry, wear_um, accumulated_removed_mm3, dress_removed_mm3, chuck_map_id, controller_version, recipe_version.

필드 정의는 자체 제안이며 SEMI 호환 인증이 아니다. 센서 포화·광학 신호 손실·품질 플래그 오류·샘플 누락을 값 0으로 대체하지 않는다. 실제 장비 센서별 생산 로그의 공개 샘플률과 동기 오차: not found. 최종 두께에 영향을 줄 수 있는 가장 빠른 종료 과도응답을 기준으로 샘플률을 결정하고 다운샘플 전 원본을 보존한다. 근거: SEMI E134 공식 범위와 NIST 계측 특성 평가 https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm .

## 2. (b) 표준과 현장형 지배 방정식

### 2.1 표준 적용 범위: 품질 숫자보다 관측 대상을 먼저 결정

| 표준/가이드 (기관·연도) | 공개 확인 범위 | S112 적용 / URL |
|---|---|---|
| SEMI 3D4-0924 (2024) | 접합 웨이퍼 적층체의 두께, TTV, bow, warp/sori, 평탄도 계측 기술 가이드. 총 적층 두께 750–1550 µm 범위에 대한 적용 사례. 예시 Fig.2는 약 50 µm 상부 웨이퍼와 775 µm 캐리어 | 적층 전체와 Si 단층을 구별하고 공급사 현행 사양 확인. 가이드의 기술 사례는 2012년 기반, 2024 편집 갱신. https://store-us.semi.org/products/3d00400-semi-3d4-guide-for-metrology-for-measuring-thickness-total-thickness-variation-ttv-bow-warp-sori-and-flatness-of-bonded-wafer-stacks |
| SEMI 3D12-1020 (2026년 4월 재승인) | 낮은 강성 기판의 별도 지지법 및 고분해능 형상 측정. 특히 직경 ≥300 mm, 두께 ≤775 µm ±20 µm의 유리/Si 및 특정 3점 지지 과다 처짐 경우 | 중력과 지지로 형상이 바뀔 수 있으므로 TTV에도 같은 지지 구성을 쓰도록 권장하는 가이드. https://store-us.semi.org/products/3d01200-semi-3d12-guide-for-measuring-flatness-and-shape-of-low-stiffness-wafers |
| SEMI 3D18-1018 (2018) | 3DS-IC에서 edge trimming 폭·깊이·입자 크기/개수 명세 가이드 | 외주 링·트리밍을 평면 전면 제거의 별도 기하로 취급. https://store-us.semi.org/products/3d01800-semi-3d18-guide-for-wafer-edge-trimming-for-3ds-ic-process |
| SEMI MF1530 / MF533 (기존 보고서의 공통 기준) | 비접촉 스캔 및 지정된 두께 측정 위치의 표준 | 전문의 상세 스캔·마스크·초박막 조건 확인 전 규격 적합 주장 금지. https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers |
| ISO 230-2:2014 (2025 확인) | NC 기계 선형/회전축 위치 정확도 및 반복성 직접 시험 | 엔코더 위치 오류 교정, 장비 인수·정기 점검. 웨이퍼 TTV 합격 규격 아님. https://www.iso.org/standard/55295.html |
| ISO 230-3:2020 (2026 확인) | 환경, 회전 스핀들, 선형축 이동, 회전 부품 운동의 열효과 시험 | 열 오프셋 모델을 가공 후 두께와 별도로 식별. https://www.iso.org/standard/73291.html |
| ISO 4185:1980 | 일정 시간 수집 질량을 통한 관내 액체 유량 시험 | 냉각수 실제 유량 교정 기준. https://www.iso.org/standard/9959.html |
| ISO 16089:2025 | 주로 금속 성형 연삭기 안전에 대한 범위 | 안전 검토 시 적용 여부를 확인할 참고 규격일 뿐 Si 백그라인딩 레시피·계수의 직접 근거가 아님. https://www.iso.org/standard/83110.html |

공개 개요로 확인한 범위만 기재했다. SEMI 및 ISO 유료 전문의 상세 절차, 모든 제품에 적용되는 연삭 종료 목표 및 TTV 합격 공차: not found. 장비 인수시험과 제품 승인시험 및 모델 정확도 검증은 각각 다른 계약으로 운영한다.

### 2.2 센서가 보는 두께와 물리적 Si 두께 분리

[관행] DISCO NCG는 Si 층의 두께를 얻는 방식으로 소개되며 접촉 게이지가 약한 웨이퍼에 가하는 파손 위험과 테이프/경질 지지체 두께 차이에 따른 문제를 줄이는 용도다. https://discousa.com/eg/solution/library/grinder/ncg.html . Precitec의 CHRocodile 2 DPS 백서는 IR이 고도핑·거친 면·흡수가 큰 두꺼운 웨이퍼를 충분히 통과하지 못하는 경우를 설명하고, 두 개 공초점 프로브의 동기 단차 측정을 제시한다. https://www.precitec.com/fileadmin/fileadmin/publications-en/precitec-chrocodile-2-dps-non-contact-non-destructive-wafer-stepheight-measurement-whitepaper.pdf .

[제안] 게이지의 관측 방정식(µm 단위):

$$y_{\rm step,j}=h_{{Si},j}+s_{{support},j}+\delta_{{datum},j}+b_g(T,t)+\epsilon_j.$$
$$y_{\rm Si,j}=h_{{Si},j}+b_{\rm optical}(h,\text{material},T,\text{surface})+\epsilon_j.$$

h_Si는 Si 층 두께, s_support는 척 기준면부터 Si 전면까지의 실제 유효 적층 높이(압축된 테이프·접착제·전면 구조·캐리어 중 해당되는 항목), δ_datum은 프로브 기준면 및 위치 보정, b는 계측 바이어스, ε는 잔차이다. 척 높이 변화가 이미 δ_datum에 포함되면 다른 항에 중복 계산하지 않는다. IR이 다층에서 서로 다른 반사면을 구분하지 못하면 해당 관측은 invalid로 처리한다. 두께를 직접 얻는 방식도 별도의 보정이 필요하다. 식은 벤더 계측 원리에서 유도한 자체 모델이지 비공개 NCG의 신호처리 공식을 복제한 것이 아니다. 접합층 계측 근거: https://store-us.semi.org/products/3d00400-semi-3d4-guide-for-metrology-for-measuring-thickness-total-thickness-variation-ttv-bow-warp-sori-and-flatness-of-bonded-wafer-stacks .

유효 좌표 집합 Ω를 사전에 고정하면

$$TTV_\Omega=\max_{j\in\Omega}h_{{Si},j}-\min_{j\in\Omega}h_{{Si},j}\quad[\mu m],\qquad \bar h_A=\frac{\sum_j A_jh_j}{\sum_j A_j}\quad[\mu m].$$

A_j는 유효 면적 가중치 [mm²], 분모는 유효 영역 면적. 반경 평균 프로파일의 범위, X/Y 두 직경선의 범위, 전체 2D 맵 TTV를 서로 다른 이름으로 저장한다. 웨이퍼간 평균 두께 편차는 동일한 웨이퍼 단위 통계량 H_w에 대해 표본 표준편차

$$s_{WW}=\sqrt{\frac{1}{n-1}\sum_{w=1}^{n}(H_w-\bar H)^2}\quad[\mu m],\qquad\bar H=n^{-1}\sum_w H_w$$

로 별도 관리한다. n은 웨이퍼 수(≥2). 센터 두께만 사용했다면 면적 평균이 아닌 center metric이라고 명시한다. 실제 예에서 두께의 면내·웨이퍼간 지표를 따로 나타낸다: DISCO Tech Briefing 2025 p.16 https://www-hq.disco.co.jp/jp/ir/movie/doc/E_Tech_Briefing_2025.pdf . 위 수식은 엔진용 정의다.

### 2.3 공정점 노출을 반영한 축약 제거 모델 (제안)

실무에서 중요한 반례: DGP8762 기술보고서의 Fig.2–3에서 단순 스핀들 처짐 가설은 볼록 형상을 예상했으나, 척 자체연삭 직후의 실측 두께는 오목했다. 공급사는 중심부의 휠 접촉시간이 더 긴 것을 원인 후보로 해석했다. 따라서 정적 강성 하나만으로 형상 부호를 하드코딩하지 않는다. 근거: DISCO Engineering R&D Division T-Pro, 2025, DISCO Technical Review TR24-01, §2, https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf .

[제안] 동일 반경 고리 i의 각도 위치에 휠 유효 연삭면이 덮이는 비율을 CAD 또는 휠 형상으로 계산한다. 원형 휠의 안/밖 반경 R_in,R_out [mm], 두 회전축 간 거리 d [mm], 웨이퍼 좌표 반경 r_i [mm]에 대해

$$\ell_i(\theta)=\sqrt{r_i^2+d^2-2r_id\cos\theta},\qquad
c_i=\frac{1}{2\pi}\int_0^{2\pi}1_{\{R_{in}\le\ell_i(\theta)\le R_{out}\}}\,d\theta.$$

c_i는 무차원, 0–1의 기하적 접촉 노출 비율이다. 한 바퀴 시간 T_rev=60/|n_w| [s] (n_w≠0), 접촉 가능 시간 c_i T_rev [s/rev]이다. r=0일 때 거리 d가 일정한 것으로 직접 판단하고 r로 나누지 않는다. 세그먼트 단절, 휠 회전, 방향, 상대속도, 실제 접촉압이 중요하면 2축 위상 샘플로 확장한다. 단순 기하 중첩은 실제 제거 효율과 동일하지 않다. 공급사의 접촉시간 해석을 계산 가능한 후보 변수로 바꾼 식이며 실측 c_i나 제거계수는 not found.

각 고리의 두께 h_i [µm], 무부하 절삭 한계면 g_i [µm], 면적 A_i [mm²]를 둔다. z는 양의 실제 하강 인피드 [µm], b_chuck,i는 척/테이프 및 자세 보정, b_T,i는 열 변형, w_z는 실제 절삭면의 축방향 마모 [µm]이다.

$$g_i=g_{0,i}-z+b_{{chuck},i}+b_{T,i}+w_z.$$

공통 탄성 처짐과 부하에 의한 기울기 성분을 구분하는 최소 후보:

$$g_{{loaded},i}=g_i+C_i F_n,\quad C_i=C_0+C_\theta\phi_i,\qquad
v_i=k_i(c_i,W,n_s,n_w,q_g,T,\text{stage})[h_i-g_{{loaded},i}]_+.$$

C_i는 반경별 부하-간격 민감도 [µm/N], C_0는 중심 공통 축방향 컴플라이언스, φ_i는 무차원 형상 함수(장비별 부하-자세 시험에서 정함), C_θ는 부하로 인한 공간 형상 민감도 [µm/N]. k_i [1/s]는 실제 가공 조건에서 독립 교정할 유효 제거응답 계수다. 양의 부분 [x]_+=max(0,x). c_i=0 또는 비접촉 상태라면 v_i=0. 수치 구현에서 C_i≥0인 단순 경우를 우선하고 부호가 반경에 따라 바뀌는 기울기 모드는 별도 하중-모멘트 시험이 확보된 경우에만 확장한다.

전체 정상력을 실제 제거 부피율과 연결하는 가장 간단한 선형 국소 근사:

$$Q=10^{-3}\sum_i A_i v_i\quad[mm^3/s],\qquad F_n=F_0+B_Q Q.$$

F_0 [N]는 접촉 중 제거 이외 하중(독립 실측 없으면 가정하지 않음), B_Q [N·s/mm³]는 해당 휠/조건에서 유효 정상력-제거량 기울기다. 비접촉 시 F_n=0. 주어진 h_i 및 g_i에서 우변에 v_i를 대입하면 C_i≥0, B_Q≥0일 때 F_n의 단조 스칼라 방정식으로 풀 수 있다. 실제 힘이 외부 입력인 replay에서는 계산된 힘과 측정 힘을 동시에 더하지 않는다. 폐루프 자율 예측에서는 측정 힘을 정답으로 넣지 않고 계수로 예측한다.

$$h_{i,k+1}=h_{i,k}-\int_{t_k}^{t_{k+1}}v_i(t)dt,\qquad
\Delta V=10^{-3}\sum_i A_i(h_{i,k}-h_{i,k+1})\quad[mm^3].$$

이 식은 단위 및 체적 보존 유도이며, 각 단계에서 실리콘을 음수로 깎거나 인위적으로 재생성하지 않는다. 접촉이 끊기면 제거를 멈춘다. 2D 비축대칭이 큰 테이프 또는 채터 사례는 반경만으로 전맵 TTV를 예측할 수 없으므로 r-θ 모형으로 승격한다.

균일한 축방향 단일 상태의 경우 v=k(h-g-CF_n), F_n=B_v v, F_0=0이라 두면

$$\tau=1/k+CB_v,\qquad v=(h-g)_+/\tau.$$

여기서 B_v [N·s/µm], C [µm/N], τ [s]. Q가 균일한 전면 제거라면 B_v=10^{-3}A B_Q. 이 유도는 공급사의 형상/부하 가설을 독립 실험으로 분해할 수 있는 축약 모델이다. 기존 보고서의 순수 지연식과 달리 고유 제거응답 1/k와 기계 컴플라이언스 CB_v를 나누되, 각각 식별 가능한 경우에만 사용한다. 하나의 최종 TTV로는 두 항을 구분할 수 없다. 기존 일반 보고서의 수식 논의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S112/webgpt.md . 산업 관찰 근거: https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf .

정지 이송으로 g가 일정하고 τ가 고정인 접촉구간에서

$$h(t+\Delta t)=g+(h(t)-g)\exp(-\Delta t/\tau),\quad h(t)>g.$$

h≤g면 그 구간에서 제거 0. 피드가 바뀌는 구간은 이벤트 시각을 나누고 실제 g(t)를 반영한다. 이 수식은 위 제안 ODE의 해이다. 휠 상태나 접촉 범위 변화가 크면 상수 τ 해를 강제로 쓰지 않는다. 표준이 이 형태의 연삭 모델을 규정하거나 제조사가 실제 제어기에 사용한다는 공개 증거: not found.

### 2.4 장비에 이미 존재하는 제어 기능을 별도 모델로

[관행] AutoTTV는 NCG를 이용한 척 기울기 보정이고 Regrind AutoTTV는 중간 두께에서 정지·측정·자세 보정·재연삭을 수행한다. 실제 제어 게인·센서 필터·지연·재연삭 여유 및 종료 판정 수치: not found. https://athqga01.disco.co.jp/eg/solution/library/grinder/autottv.html .

[제안] 이를 구현하는 최소 감독 제어(벤더 알고리즘을 추측한 것으로 표시하지 않음):

$$\mathbf a_{m+1}=\operatorname{clip}_{\mathcal A}\left(\mathbf a_m-K_c^{ctrl}\mathbf e_m\right),\qquad
\mathbf e_m=\begin{bmatrix}h(0)-h(R_e)\\ h(R_e/2)-[h(0)+h(R_e)]/2\end{bmatrix}-\mathbf e^*.$$

a는 척의 2축 자세 [rad], K_c^{ctrl}은 독립 시험에서 식별할 2×2 감독 제어 게인 [rad/µm], e는 형상 오차 [µm], e*는 목표 형상 [µm], R_e는 유효 반경 [mm], A는 승인 자세·변화율 영역. 제어기의 스텝 m은 실제 측정 및 보정 시점이다. 2개 형상 성분은 구현 예시이지 제조사의 내부 정의가 아니다. 지정된 제거 여유를 넘거나 센서 invalid면 재연삭을 시도하지 않고 보류한다. 물리 모델은 Si를 더할 수 없으므로 최소 두께 미달 웨이퍼를 단순 TTV 보정으로 회복할 수 없다.

실제 게이지 종료를 구현할 때 y≤h_set 또는 승인된 제어기의 별도 종료 조건을 평가하고, 이후 실제 후퇴·유지 이력을 반영한다. 목표 두께를 결과 변수에 직접 대입하는 것은 금지한다. 게이지 입력을 실제 결과에서 읽는 replay 시험과 물리 모델이 가상 센서를 생성하는 폐루프 시험을 구분한다. 근거는 위 제조사 보정 기능 및 Precitec 백서이다.

## 3. (c) 공개 현장 수치, 계수의 증거 등급, 운용 가능 영역

### 3.1 장비/공정 수치의 출처와 용도

| 출처, 연도/venue | 공개 수치 | 의미·사용 금지 |
|---|---|---|
| DISCO DFG8560 제품 사양, 날짜 not found | Ø300 mm 웨이퍼(범용 척에서 200/300 mm), Ø300 mm 휠, 1000–4000 rpm, 정격 4.8 kW 및 11.4 N·m | 장비 사양. 1000–4000 rpm 전체가 어떤 Si/휠/냉각수에서도 검증된 공정 영역이라는 뜻이 아니다. https://disco.co.jp/eg/products/grinder/dfg8560.html |
| DISCO DFG8540 제품 사양, 날짜 not found | Ø8 inch, Ø200 mm 휠, 1000–7000 rpm, 정격 4.2 kW | 300 mm 장비와 레시피 교환 금지. https://disco.co.jp/eg/products/grinder/dfg8540.html |
| DISCO DFG8360 제품 사양, 날짜 not found | Ø300 mm, Ø300 mm 휠, 1000–4500 rpm, 정격 7.5 kW 및 17.9 N·m | 검색 색인으로 확인한 공개 사양. 제조사 직접 페이지 열기 캐시 오류. https://www-hq.disco.co.jp/eg/products/grinder/dfg8360.html |
| Revasum 7AF-HMG 제품 브로슈어, 날짜 not found | Si 기준 TTV <1 µm, thickness variation ±1 µm, Ra로 명시되지 않은 surface roughness 30–200 Å(3–20 nm), 휠 의존. 500–43000 rpm, 척 20–700 rpm, 50–200 mm, 접촉식 인라인 게이지, 8 hp | 정격과 Si 성능 선언, SiC에 자동 전용하지 않음. 불확도·표본수·공정 이력 not found. 마지막 7AF-HMG 기술 사양 페이지(텍스트 열람, 스크린샷 실패). https://storage.googleapis.com/revasum-com/uploads/Revasum%20Brochure.pdf |
| Kei Murayama, Shinko Electric Industries, EP1501120A1 (2005), 유럽 특허 공개 | 6/8 inch, 초기 각각 625/750 µm. 거친 연삭 3 µm/s, 정밀 0.5 µm/s, 휠 2400 rpm, 척 200 rpm. 별도 주변부 UV 경화 수지의 탄성률 약 10 MPa, 후속 연마까지 포함한 최종 10 µm 사례 | 특허 실시 예이며 생산 표준 아님. 10 MPa는 특정 주변부 수지이지 테이프 전체 또는 기계 유효 강성이 아니다. https://patents.google.com/patent/EP1501120A1/en |
| US6958298 (2005), 동일 특허군 | 기존 방식의 거친/정밀 이송 예 3/1 µm/s, 2400/200 rpm | 위 실시예와 기존 설명을 분리. 두 자료는 독립 재현 아님. https://patents.google.com/patent/US6958298 |
| KR101239997B1 / US7666064B2 (각각 2013/2010 공개 등록 특허), Method for grinding semiconductor wafers | 검색 색인의 단면 연삭 조건 예: 휠 1000–5000 rpm, 웨이퍼 50–300 rpm, 이송 10–20 µm/min(0.167–0.333 µm/s), 물 0.1–5 L/min. 특허 본문 색인에서 구형 DFG8540/8560 관련 1 또는 3 L/min 공급 사례를 서술 | 웨이퍼 가공 특허의 조건 예이며 후공정 BG 생산 레시피인지 전체 전문에서 확인하지 못함. 특허 작성자·전체 시험 조건 및 독립 계측 not found. 현행 장비 권장 유량으로 사용 금지. https://patents.google.com/patent/KR101239997B1/en ; https://patents.google.com/patent/US7666064B2/en |
| Precitec Optronik, In-process wafer step height measurement, 벤더 백서(표지 날짜 not found), p.2 | 2채널, 각 최대 10 kHz 데이터 취득, nm 규모 분해능에 대한 공급사 설명 | 취득률·분해능은 실제 백그라인딩 Si 두께의 교정 불확도 또는 엔진 로그 샘플률이 아님. https://www.precitec.com/fileadmin/fileadmin/publications-en/precitec-chrocodile-2-dps-non-contact-non-destructive-wafer-stepheight-measurement-whitepaper.pdf |
| DISCO, Ultra-Thin Grinding, 사례 페이지 | 300 mm Si의 5 µm 연삭 사례, Z1/Z2 휠·테이프·이송 최적화 | 가능성 사례이지 일반 두께 하한이나 수율 보증치 아님. https://www.disco.co.jp/eg/solution/library/grinder/thin.html |

정격 P를 실제 사용 에너지로 부과하지 않는다. 예를 들어 DFG8560의 300 mm 휠과 1000–4000 rpm을 원주속도 식에 대입하면 약 15.7–62.8 m/s이다(명목 직경을 사용한 산술 범위). 실제 절삭면 유효 직경, 휠 허용 회전수 및 레시피는 별도다. 서로 다른 사양의 양 끝을 조합해 새로운 운용 가능한 레시피라고 주장하지 않는다.

물의 구체적인 보편 최소·최대 유량, 연삭 단계별 이송 표, 온도 제어 허용범위와 종료 직전 감속/스파크아웃 시퀀스, 휠별 드레싱 임계값을 고객 장비에 적용할 수 있는 공개 제조사 문서는 not found. 제조사는 가공 내용에 따라 유량과 권장 레시피를 확인하도록 안내한다. https://www.disco.co.jp/eg/support/machine_trouble/ . 특허 수치와 학술 실험 수치의 폭을 합쳐 하나의 산업 표준 범위로 만들지 않는다.

### 3.2 독립 계수 범위: 공개 여부와 현장 취득 계획

| 계수 | 단위 | 이번 조사 공개값 | 실제 독립 시험/해석 |
|---|---|---|---|
| C_0, C_θ, K_eq=1/C_0 | µm/N, N/µm | DGP8762 등의 실측 하중-변위 수치 범위 not found | 승인된 비가공 하중과 외부 변위/각도 기준으로 기계 응답 분리. C_θ는 반경별 변화량을 기록. 정격 토크는 강성이 아님. ISO 축/열 시험 https://www.iso.org/standard/55295.html ; https://www.iso.org/standard/73291.html |
| B_Q | N·s/mm³ | 동일 실리콘 BG 휠별 실측 범위 not found | 교정 웨이퍼에서 독립 실제 제거량과 힘 동시 측정, 여러 조건의 회귀 기울기. 가공 부하를 독립 계측하지 못하면 B_Q가 아닌 유효 τ만 후보로 등록 |
| k_i, τ | 1/s, s | 제조사 기기별 제거응답/스파크아웃 계수 not found | 여러 실제 인피드 및 유지 시험. 중간 맵과 실제 힘, 절삭면 위치를 저장. 위 지수 모델에서 확인하되 최종 TTV만으로 동시에 피팅 금지 |
| C_0 및 테이프 영향 | µm/N | 특허의 주변부 수지 약 10 MPa 외 일반 기계·테이프 계수 not found | 테이프/캐리어 포함 및 제외 하중-두께 측정. 특정 수지 E를 전체 K로 전환하려면 실제 하중 면적과 두께, 경계조건 및 점탄성 검증이 필요. https://patents.google.com/patent/EP1501120A1/en |
| G(연삭비), w_z | 무차원, µm | 본 관점에서 장비별 독립 실측 범위 not found. 기존 보고서의 별도 휠 특허를 재인용해 반복하지 않음 | Si 제거 부피 / 가공 중 휠 마모 부피. 드레싱 제거량은 별도. 제조사의 휠 구성/상태 영향 https://www-hq.disco.co.jp/jp/ir/movie/doc/E_Tech_Briefing_2025.pdf |
| k_i(q_g,T) 냉각 영향 | 1/s 등 | 조건별 독립 교정곡선 not found | 승인된 유량/온도 변동 범위 내에서 동일 휠 상태의 제거율·힘·열오프셋 반복시험. 유량을 임의 감소시키지 않음 |
| 게이지 b_g, 공간 공분산 | µm, µm² | 실제 생산 조건의 추적 가능한 불확도 not found | 기준 시편, 반복, 척/테이프/물/표면 상태에 따른 교정. NIST https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| 척 보정 행렬 및 제어 게인 | µm/rad, rad/µm | AutoTTV 실제 내부 수치 not found | 독립 교정용 웨이퍼에서 작은 승인 자세 변화에 따른 반경 형상 응답 측정, 재연삭 시험은 따로 보류. https://athqga01.disco.co.jp/eg/solution/library/grinder/autottv.html |

측정 예시(정의, 물리적 단위 유도): 정적 하중 변화 ΔF와 외부 변위 Δd를 측정하면 C=Δd/ΔF [µm/N], K=ΔF/Δd [N/µm]. F_n=F_0+B_Q Q의 선형성이 확인되는 구간만 적합시키고 기울기 B_Q와 절편, 잔차 및 공분산을 보존한다. 독립 센서에 의해 확인된 스파크아웃 잔여 간격 d(t)=h(t)-g>0에서 ln[d(t)/d(0)]=-t/τ로 추정하되 오프셋·검출한계·하중 변화의 영향을 검토한다. 계산식을 산업에서 반드시 사용하는 것으로 주장하지 않는다.

순수 제거 동력의 비교용 정의 P_g=P_loaded-P_idle [W] (동일 속도 및 상태에서 기계 손실 보정), 특정 에너지 u=P_g/Q [J/mm³] (Q>0일 때). 생산 모터 전력에서 열/회전 손실을 뺀 독립 교정이 없다면 이 값을 연삭 에너지나 정상력으로 환산하지 않는다. 휠 마모비 G=ΔV_Si/ΔV_wheel, 분자·분모 mm³이며 드레싱을 포함하지 않는 동기간 가공량. 유효 휠 세그먼트 면적 A_seg [mm²]와 균일 마모 가정을 쓸 수 있을 때 Δw_z=1000ΔV_wheel/A_seg [µm]. 불균일 마모면 다른 관측이 필요하다. 별도 계수의 공개 범위는 위 표의 not found 상태다.

### 3.3 적용 범위와 실패 모드

[제안] 하드웨어 허용 영역 H, 장비/휠 공급사 승인 레시피 영역 R, 독립 교정 실험으로 확인한 영역 C, 게이지 유효 영역 M의 교집합만 validated 영역으로 정의한다.

$$\mathcal V=\mathcal H\cap\mathcal R\cap\mathcal C\cap\mathcal M.$$

H 안이어도 C 밖이면 외삽이다. 각각에 wafer_material, radius, thickness_interval, wheel_model/bond/dress_age, chuck_id/map, tape_or_carrier, actual speed/feed/water/temperature/load, stage, gauge_mode를 저장한다.

| 실패 상황 | 현장 근거 및 모델 동작 |
|---|---|
| 척 자체연삭을 완료했으나 두께가 오목/볼록으로 남음 | TR24-01의 기하·공정점 반례. 접촉 노출 및 자세·열·하중 시험을 분리. https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |
| 테이프 전면 패턴, 접착 변형 | 제조사는 테이프 표면 평탄화를 별도 기능으로 제시. https://disco.co.jp/eg/solution/library/grinder/ttv.html . bare Si의 계수 적용 금지 |
| 고도핑·거친 Si에서 IR 계측 실패 | 단차 센서 또는 승인된 다른 광학 방식 필요. https://www.precitec.com/fileadmin/fileadmin/publications-en/precitec-chrocodile-2-dps-non-contact-non-destructive-wafer-stepheight-measurement-whitepaper.pdf |
| 매우 낮은 강성/접합 구조, TAIKO/외주 링 | 지지 조건 및 유효 제거 면적과 메트릭 마스크 변경. https://store-us.semi.org/products/3d01200-semi-3d12-guide-for-measuring-flatness-and-shape-of-low-stiffness-wafers ; https://www.disco.co.jp/eg/solution/library/grinding.html |
| 고부하·휠 교체·냉각수 이상 | 공급사 레시피와 드레싱/유량 안내를 따르고 신뢰범위 이탈시 알람. https://www.disco.co.jp/eg/support/machine_trouble/ |
| 엣지 트리밍/박리/외주 chipping | 평탄도 TTV가 작아도 별도 파손 품질 평가. https://store-us.semi.org/products/3d01800-semi-3d18-guide-for-wafer-edge-trimming-for-3ds-ic-process ; https://www.disco.co.jp/eg/solution/library/grinder/ap20130213.html |
| 재연삭 후에도 최소 두께가 제품 하한 미만 | 두께가 깎이기만 하는 보존식으로 인해 복구 불가. AutoTTV 기능의 존재 자체는 손실 복구 보증이 아님. https://athqga01.disco.co.jp/eg/solution/library/grinder/autottv.html |

## 4. (d) 새 공개 데이터: 반경 두께, 산업 연속 가공 및 손상

### 4.1 P-TTV-01: DGP8762의 반경 두께 실측과 척별 25장 연속 가공

저자: DISCO Engineering R&D Division, T-Pro (개인 저자명 not found), 2025년 1월, DISCO Technical Review TR24-01, Governing Factors of Processing Quality for the Silicon Wafer Thinning Process.
원문: https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf .

| 자료 위치 | 조건/관측 | 검증에 쓸 수 있는 범위 |
|---|---|---|
| p.2 Fig.2(b) | 예상 볼록 형상 | 가설 도식이며 실측 데이터 아님(그림에 명시) |
| p.2 Fig.3(a–b), p.3 §2.2 | SD600-VS 공통. (1) 자체연삭 조건/척 재조정 없음, (2) 연삭 레시피/척 기울기 조정. 각각 n=4 평균, (1) 약 1.3 µm TTV, (2) 약 0.3 µm. 테이프 없는 참고값 | 형상 및 조건 변화 방향 비교. 최종 두께도 다르고 레시피와 자세가 함께 바뀌어 단일 원인의 정량 효과를 분리할 수 없음 |
| p.3 Fig.4, p.4 Fig.5 | 유도 진동과 정상 장비의 연삭흔 및 200 µm 다이의 ball-point bending. 평균 강도 832/852 MPa, 최소 560/465, 최대 1321/1343 MPa(진동/정상 순) | 강도와 외관은 별도 관측량. 표본 수·검정·불확도 not found, 두 조건의 통계적 동등성을 단정하지 않음 |
| p.4 Fig.6 | 25장 연속, C/T A–D 반복, 점들이 약 0.5–0.9 µm 범위(그림 판독) | 척별 및 순서별 안정성 비교 후보. 원시값, 맵, 계측 불확도 not found |

Fig.3(b)의 원본 좌표는 중심을 지나는 부호 있는 위치 x [mm]이며 반경 평균의 2D 웨이퍼 전체 표본이 아니다. 좌측 축(1)은 398–400 µm, 우측 축(2)은 198–200 µm이다. 그림 이미지에서 읽은 근사값을 아래처럼 제공한다. 원시 CSV가 아니며 0.1 µm로 반올림한 육안 판독이다. 판독 정밀도를 실제 센서 정확도로 해석하지 않는다.

| x [mm] | (1) 근사 h [µm], n=4 평균 | (2) 근사 h [µm], n=4 평균 |
|---:|---:|---:|
|-145|399.7|199.5|
|-110|399.2|199.2|
|-75|398.7|199.1|
|-40|398.4|199.1|
|0|398.5|199.1|
|40|398.4|199.1|
|75|398.7|199.1|
|110|399.2|199.2|
|145|399.7|199.5|

정확한 요약 수치는 저자 본문의 약 1.3 및 0.3 µm를 우선한다. 두 번째 열의 반올림 범위가 0.4 µm가 되는 등 도표 반올림과 저자 보고값은 일치할 필요가 없다. 정밀 검증에는 원본 벡터/PDF digitization 또는 제조사의 좌표별 raw를 확보하고, 판독 구간 불확도와 계측 불확도를 따로 기록한다. 원시값·게이지 모델·교정 성적서·스캔 각도·단계별 인피드/회전/유량/힘 이력 및 실제 척 기울기 수치: not found. 표의 출처는 위 TR24-01 p.2 Fig.3(b)이다.

[제한] 공급사의 공정점 최적화가 더 중요하다는 해석은 특정 장비 실험의 결론이다. 이 자료로 모든 연삭기의 C_0가 무시 가능하다고 판정하지 않는다. 강성 증가와 형상 보정의 경제성 및 동일 조건 무작위 비교 자료: not found. 기존 일반 조사의 탄성 지연을 제거할 근거가 아니라 별개의 공간 성분을 추가할 근거이다.

### 4.2 P-TTV-02: 하이브리드 본딩용 X/Y 두께와 웨이퍼간 편차

DISCO Corporation, 2025년 12월, Tech Briefing 2025, slide 16, Grinding for Hybrid Bonding.
원문 https://www-hq.disco.co.jp/jp/ir/movie/doc/E_Tech_Briefing_2025.pdf .

p.16 좌측 X/Y 중심선 그래프는 중심에서 약 ±150 mm까지의 두께가 대략 120.53–120.62 µm에 나타난다(그래프 육안 판독, 원시 데이터 아님). 우측 12장 그래프는 약 119.70–119.80 µm의 웨이퍼간 두께 수준을 나타낸다(판독 근사). 두 그래프의 절대 기준이 다르므로 같은 12장 중 하나의 동일 맵이라고 합치지 않는다. X/Y 두 선만으로 full-map TTV≤0.1 µm를 확정하지 않는다. 자료 자체가 bare Si의 참고값으로 표시되어 있다. 가공 레시피, 좌표별 raw, 측정기 모델 및 불확도, 웨이퍼간 두께를 정의한 정확한 통계량과 독립 고객 acceptance 결과: not found.

용도: 시뮬레이터 화면에서 면내 프로파일과 웨이퍼간 분산이 분리되는지 확인하는 자료. 2025년 특수 하이브리드 본딩 사례의 그래프 폭을 일반 백그라인딩 공차로 적용하지 않는다.

### 4.3 P-SSD-01: 공급사 TEM/Raman/PAS 비교

DISCO Sales Engineering Department, 2016년 3월, DISCO Technical Review TR16-06, Wafer ultra-thinning process for 3D stacked devices and the influences on the device characteristics. 개별 저자명 not found.
원문 https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-06_Wafer%20ultra-thinning%20process%20for%203D%20stacked%20devices%20and%20the%20influences%20on%20the%20device%20characteristics_20160610.pdf .

| 자료 위치 | 측정/보고값 | 별도 해석 |
|---|---|---|
| p.2 Fig.3 및 본문 | 거친 연삭 전위/적층결함 최대 약 5 µm. #2000 BG 후 TEM 손상층 약 200 nm, UPG 약 50 nm | 동일 종류의 미세조직 손상에 한해서 비교. 균열 최대 깊이와 동일 지표가 아님 |
| p.3 Fig.4 | μ-Raman 이동량 기반 응력-후면으로부터 깊이 그래프. 거친 연삭 표면 압축응력 약 450 MPa, 영향 깊이 약 40 µm; 정밀 연삭 약 120 MPa 및 약 10 µm; CMP 후 검출 한계 이하 | σ의 단위 MPa, 깊이 µm. 검출 한계 이하를 실제 응력 0으로 강제하지 않음 |
| p.3 Fig.5 | PAS로 얻은 결과에 대한 모델 기반 S parameter-깊이 프로파일. 정밀 연삭 결함이 약 100 nm 범위, CMP 후 약 10 nm | PAS 역산 결과이지 직접 측정 균열 깊이가 아님. S parameter 무차원 |
| p.3 Table 1, §3 | DGP8761, Ø300 mm, WOW 공정. 거친 #320/정밀 #2000, FRAM+ CMP 목표 Si 9 µm, HP Logic+UPG 7 µm, DRAM 스트레스 제거 없음 40–4 µm. 보고 thinning 후 TTV <2 µm | 적층 및 후속 가공 포함 사례. 순수 BG의 최소 두께/정확도 보증으로 전용 금지 |

좌표별 손상 깊이의 원시 숫자, 웨이퍼 면내 반경 좌표, Raman 응력 변환계수 및 검출 한계 수치, TEM 깊이의 확장 불확도, 완전 레시피: not found. 도표/단면 이미지 자체는 공개 확인했다. 손상 깊이 방향 z와 웨이퍼 반경 r를 혼동하지 않는다.

보완 산업 연구기관 근거: Jian Chen(Melexis), Ingrid De Wolf(imec), 2003, Semiconductor Science and Technology 18, 261, Study of damage and stress induced by backgrinding in Si wafers. 공개 초록에서 비정질 층 30–80 nm와 약 0.5 µm 다결정 영역을 보고한다. https://doi.org/10.1088/0268-1242/18/4/311 . Yu Yang, Koen De Munck, Ricardo Cotrin Teixeira, Bart Swinnen, Bert Verlinden, Ingrid De Wolf, 2008, Semiconductor Science and Technology 23(7), 075038, Process induced sub-surface damage in mechanically ground silicon wafers: 거친/초미세 연삭의 잔류 응력이 각각 수백 MPa/약 30 MPa이고 다층 손상을 구별한다는 공개 초록. https://doi.org/10.1088/0268-1242/23/7/075038 ; https://imec-publications.be/entities/publication/3accfaa6-4380-48b2-8702-90b26a7c4256/full . 후자 기관 저장소에서 파일 항목은 확인되지만 embargo 표기도 있으며 공개 전문 그림 위치·좌표별 원시값·측정 불확도는 not found. 공급사와 다른 실험을 수치 하나로 평균내지 않는다.

### 4.4 P-EDGE-01: 외주 손상 및 후공정 파손 관련 산업 자료

DISCO Engineering R&D Division, Operation V, 2016년 3월, DISCO Technical Review TR16-09, The effects of edge trimming.
원문 https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-09_The%20effects%20of%20edge%20trimming_20160610.pdf .

p.2 Fig.6은 외주에서 거친 연삭 후 Z 방향 손상 깊이 [µm]를 트리밍 깊이별로 비교한다. 트리밍 깊이의 기준은 최종 두께에 더하는 값이다. Fig.7은 후속 얇게 연삭 및 연마 후 외주 chipping 수를 두 차례로 나누어 보여준다.

| 최종두께 + 트리밍 깊이 [µm] | Fig.6의 손상 깊이 (근사 평균 µm, 육안 판독) | Fig.7 chipping 수(1회/2회, 그림 판독) |
|---:|---:|---:|
|25|64|24 / 21|
|60|49|4 / 1|
|80|40|0 / 5|
|100|30|0 / 0|
|250|30|0 / 0|

Fig.7에는 +60이 아니라 +50으로 표시된 조건이 있어 두 번째 행의 chipping 수 4/1은 **+50 µm 조건**이다. 위 표는 원 그림 순서를 맞추기 위해 나란히 표시했으며 +60과 +50을 같은 실험 입력으로 묶지 않는다. Fig.5에는 검증의 정밀 연삭량 50 µm 표시가 있고 본문의 트리밍 권고 +100 µm는 정밀 연삭 깊이 40 µm 가정을 사용한다. 두 수치를 그대로 통일하지 않는다. 공급사 가정/특정 조건이며 보편 임계값 아님. 정확한 raw, 측정기 교정, 반복 표본수 및 오류막대의 정의: not found. 이 자료는 외주 한정 데이터이며 전체 웨이퍼의 반경별 SSD 맵은 아니다.

### 4.5 SSD 모델을 TTV와 별도 상태로 유지하는 이유

[제안] 각 공간 위치에서 손상 종류별 D_type,i [µm]를 정의하고, 이미 존재한 손상층에서 실제 제거량 Δa_i만큼 제거하는 장부:

$$D_{type,i,k+1}=\max(0,D_{type,i,k}-\Delta a_{i,k},D^{new}_{type,i,k}).$$

D_new는 같은 측정 정의에 대해 해당 단계가 새로 유도한 손상 깊이 [µm]로서 독립 실험에서만 입력한다. 이 식은 제거된 표면 기준으로 잔류 깊이를 재계산하는 단순 기하 장부이지 균열 성장, 응력 전달, 파괴역학 예측식이 아니다. Raman 응력 및 PAS S parameter는 이 깊이 장부에 더하지 않는다. 손상별 측정 정의 및 산업 관측 근거: 위 TR16-06 및 TR16-09; https://doi.org/10.1088/0268-1242/23/7/075038 .

이번 실무 자료에서 공정 조건과 동기화된 독립 반경 SSD 원시 표 및 같은 웨이퍼의 전후 2D TTV·계측 불확도가 모두 있는 공개 데이터셋: not found. 기존 일반 보고서의 Yin 반경 손상 실험은 보완 참조로 유지하며, 이 보고서의 공급사 자료를 그 데이터를 대체하는 독립 반경 SSD로 집계하지 않는다. 실제 반경별 SSD 검증을 승인하려면 중심/중간/외주에서 희생 시편을 채취해 각 방향과 두께 기준, 단면 준비법, 검출한계를 공개해야 한다.

## 5. (e) 홀드아웃 검증 계약: 장비-척-게이지-휠을 독립 검증

### 5.1 공개 벤더 자료로 지금 할 수 있는 것

P-TTV-01의 Fig.3 두 프로파일은 각각 다른 조건이므로 개별 웨이퍼 전후 paired 데이터가 아니다. 동일 데이터로 파라미터를 조정하고 그 그래프를 맞추는 것은 교정이며 검증이 아니다. 공개 프로파일에는 실제 자세·이송·수량·정상력·계측 불확도가 없기 때문에 완전한 블라인드 물리 예측 시험으로 쓸 수 없다. P-TTV-02는 극박 두께 정밀도 시연, P-SSD-01은 손상 측정 종류별 범위 확인, P-EDGE-01은 외주 손상의 질적 반례로만 활용한다.

대안: 공개 Fig.3의 조건(1)을 형상 학습용으로 쓴다면 조건(2)는 이미 이 보고서에서 결과를 읽었으므로 블라인드 홀드아웃으로 부르지 않는다. 기존 코드와 독립 개발팀에 데이터 봉인을 할 수 있다면 향후 별도 partial replay를 설계할 수 있으나 실제 입력 부족은 해소되지 않는다. 공개 자료에서 완전 입력 이력의 홀드아웃 시험 결과: not found.

### 5.2 신규 현장 검증 P-HOLD-01 (사전 등록 설계, 미실시)

목표: 물리 모델이 예측한 최종 Si 두께/프로파일/TTV 및 종료 과도 응답을 측정과 비교하며, 동시에 척별 변동을 평가한다. 1차는 bare Si, 후속은 동일 장비의 테이프 부착 조건으로 별도 시험한다. 여기서는 Shinko 특허 실시예의 명목 정밀 이송/회전 사례를 참고하여 실험실 후보 입력을 제시한다. 그 특허 장비/휠과 동일 조건을 주장하지 않는다. https://patents.google.com/patent/EP1501120A1/en . 최종 장비 업체가 승인한 레시피를 우선하며 변경 시 결과 열람 전에 시험 ID와 시계열 전체를 다시 고정한다.

가상 시험 준비: 200 mm Si 웨이퍼, 거친 연삭 후 약 120 µm. 목표 무부하 기준 간격 110 µm. 초기 h 맵과 척 높이, 실제 지지 상태, 휠/척 ID, 각도 및 교정된 물 유량 q0·온도 T0를 실험 전에 얻는다. 수치 미확보 필드는 not found이며 실제 데이터를 확보하기 전 시뮬레이션의 물리 정확도 합격을 선언하지 않는다. 휠 결합재 및 입도는 교정시험과 동일하게 유지하고, 드레싱 이후 가공 순번을 기록한다. 아래 숫자는 연구 설계 예시이지 공급사 제공 레시피가 아니다.

| 시각 t [s] (접촉 개시 기준) | 후보 실제 축 인피드 [µm/s] | 휠 / 척 명목 속도 [rpm] | 연삭수 및 전이 |
|---|---:|---:|---|
|-10 ≤ t < 0|0 (접근 위치의 실제 기록 별도)|2400 / 200|q0, T0, 무부하 전력과 온도 안정 확인|
|0 ≤ t < 16|0.5|2400 / 200|q0, T0; 명목 하강량 8 µm|
|16 ≤ t < 24|0.25|2400 / 200|q0, T0; 명목 하강량 2 µm, 최종 감속 구간|
|24 ≤ t < 32|0|2400 / 200|q0, T0; 8 s 유지, 접촉 종료 여부도 기록|
|t≥32|승인 후퇴 시퀀스의 실제 z 기록|승인된 감속 순서|세정/건조/온도 안정 후 독립 맵 취득|

명목 총 인피드 10 µm를 실제 제거량으로 강제하지 않는다. 0.25 µm/s, 단계 시간, 8 s 유지, 목표 및 크기는 제안이다. 승인된 q0,T0와 휠 유효 지름·휠 종류·진공 설정·초기 맵·척 자세를 숫자로 입력 파일에 봉인할 때까지 실험 상태는 pending. 현재 실제 값 not found. 제조사의 공개 극박화 감속 관행과 물 유량의 장비별 의존성 근거: https://www.disco.co.jp/eg/solution/library/grinder/thin.html ; https://www.disco.co.jp/eg/support/machine_trouble/ .

### 5.3 교정/홀드아웃 분리 및 계측 불확도

[제안] 독립 교정은 비가공 축/하중/열 시험, 휠별 여러 인피드 및 유지 시간의 별도 웨이퍼, gauge R&R 순서로 진행한다. 생산형 검증의 경우 첫 4개 척을 A–D로 관리하고 각 척의 새 웨이퍼를 포함해 연속 가공을 시험할 수 있다(장비 척 수에 맞춰 변경). DISCO가 25장 연속 사례를 제시한 것은 참고이지 통계적으로 의무적인 25장이라는 표준은 아니다. 실제 독립 로트·장수는 목표 위험과 교정에서 확인한 반복성으로 사전 결정한다. 같은 웨이퍼의 반복 측정은 독립 웨이퍼 수를 늘리지 않는다.

P-HOLD-01 입력 허용: 초기 Si 맵, 척/휠 상태, actual z 및 rpm, 유량·온도와 명령 전이. 결과 봉인: 정상력·동력의 실제 과도응답(예측형 시험), 최종 Si 맵, 별도 SSD. 종료 제어 검증에서는 실제 종료 시각 및 인라인 두께 역시 봉인하고, 제어기를 모델이 생성한 관측값으로 실행한다. 실제 종료 시각을 입력한 replay와 구분한다.

[확립/계측 지침] NIST/SEMATECH e-Handbook §2.4는 생산 환경의 게이지 반복성, 재현성, 안정성, 바이어스 및 불확도 평가를 다룬다. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm .

[제안] 최종 두께 측정 시 표준 블록과 실제 두께/표면의 교정 시편, 동일/다른 척과 지지 조건, 복수 날짜·측정기·작업 설정을 포함한다. 파괴 단면 시료는 두 번 측정할 수 있는 특징을 따로 선정하거나 동일 조건 희생 시편에서 시료간 분산과 측정 불확도를 구분한다. 동일 좌표 두께 차이 d=h_a-h_b의 표준불확도는

$$u_d^2=u_a^2+u_b^2-2\operatorname{cov}(h_a,h_b),\qquad U_d=k_{\rm cov}u_d.$$

u는 µm, 공분산 µm², k_cov는 선택한 포함계수(무차원). 모든 항을 독립으로 간주하지 않는다. TTV 극값 위치가 바뀌는 경우 측정 맵의 좌표 공분산을 반영한 재표본화로 TTV 불확도를 평가한다. 위 식은 계측 차이의 분산 정의이며 NIST 가이드를 참조한 구현 제안이다. 단순한 센서 nm 분해능을 U_d에 대입 금지. 실제 대상 장비에 대해 U_TTV, U_point, U_SSD: not found.

### 5.4 예측 관측량, 오차 단위 및 결과 보기 전 허용량

사전 정의 위치: 예시로 유효 반경 95 mm의 200 mm 웨이퍼에 0, 20, 40, 60, 80, 95 mm 및 각도 0°,45°,90°,…,315°를 사용해 반경/방위각 비교를 한다(중심은 한 번). 실제 제품의 edge exclusion과 노치 규정에 맞춰 사전 고정한다. 이 희소 위치 TTV와 승인된 고밀도 2D 맵 TTV는 각각 따로 예측한다. 반경별 SSD의 별도 파괴계측도 사전 지정한 위치·결정방향과 검출 정의로 실시한다.

점별 모델 오차 e_j=hat h_j-h_j^obs [µm], j는 동일 마스크 유효 점, N은 그 점 수:

$$MAE=\frac{1}{N}\sum_j|e_j|,\quad RMSE=\sqrt{\frac{1}{N}\sum_j e_j^2},\quad E_{\max}=\max_j |e_j|.$$

$$E_{TTV}=|\widehat{TTV_\Omega}-TTV_\Omega^{obs}|,\quad E_{\rm mean}=|\hat{\bar h}_A-\bar h_A^{obs}|.$$

모두 µm. SSD도 같은 깊이 정의·좌표에서 µm로 비교한다. 정상력 RMSE는 동기화된 N_t개의 시간표본에 대해 N(뉴턴), 종료 시각 오차는 s, 제거 부피 오차는 mm³이다. TTV가 0에 근접하면 상대오차가 불안정하므로 절대 오차가 주 지표다. 평균 두께와 TTV 두 가지가 맞아도 최솟값·최댓값 및 점별 프로파일을 별도 심사한다.

사전 허용량 결정 절차:

1. 고객 제품 공차 및 후공정 호환성(최소 두께, 허용 TTV, 손상 정의별 상한)을 먼저 고정한다. 표준 공개 개요 및 벤더 사례에는 보편 합격값이 없다. 기기 성능 선언은 제품 규격이 아니다.
2. 모델의 용도(생산량 시뮬레이션, 후보 레시피 비교, 실제품 합격 판정)에 따른 모델 오차 예산 T_model을 제품 총 공차 및 남겨둘 여유에서 분리한다.
3. Gauge R&R과 기준시편 결과로 차이의 확장 불확도 U_diff를 결과 열람 전에 평가한다. 사전 정의한 보수적 판단의 예: |E|+U_diff≤T_model 이면 pass, |E|-U_diff>T_model이면 fail, 나머지는 indeterminate. E는 비교한 관측량의 절대 오차 [µm 등]. U_diff는 동일 단위의 측정·입력·수치 예측 불확도(독립적이라 정당화된 항목만 단순 합성). 실제 제품 적합성 및 모델 검증의 계약을 분리한다.
4. 예시(전부 임의의 연구 예시): 제품 TTV 상한 2.0 µm이고 모델 TTV 오차 예산을 0.40 µm, 평균 두께 오차 예산을 0.50 µm, 점 최대오차를 0.75 µm로 둔다. TTV 차이의 U_diff≤0.15 µm가 확인된 경우 E_TTV≤0.25 µm이면 위 가드밴드 규칙에서 pass 가능. 이 숫자들은 공급사의 기준이나 실제 합격 결과가 아니다. 게이지 불확도가 크면 임계값을 확대하여 통과시키지 않는다.
5. 모델 버전, 계수 및 교정 데이터 해시, 입력 시계열과 지지/측정 마스크, 예측 파일 해시, 허용량, 제외 규칙, 반복 장수, 오류 계산 코드, 공개 전 서명 시간을 저장한다. 결과 열람 이후 재교정하면 새로운 모델 버전과 새로운 검증 웨이퍼가 필요하다.

가드밴드 원칙 근거: JCGM 106:2012, The role of measurement uncertainty in conformity assessment, https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; 게이지 불확도 https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm . 실제 승인 공차 및 홀드아웃 결과 not found.

## 6. 연구 방법과 현장 차이: 채택 우선순위

| 비교 항목 | 이론 중심 접근의 잠재적 함정 | 실무 관점에서의 변경 |
|---|---|---|
| 기계 강성 | 강성만 높이면 TTV가 작아진다고 가정 | 실제 공정점 분포, 척 형상 보정, 하중을 분리. TR24-01의 반례를 회귀 시험에 사용. https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |
| 피드 제어 | 일정 속도로 목표에서 수학적으로 정지 | 구간별 속도, 게이지/중간 측정, 유지, 후퇴 및 재연삭. https://athqga01.disco.co.jp/eg/solution/library/grinder/autottv.html ; https://www.disco.co.jp/eg/solution/library/grinder/thin.html |
| 재료 경계 | 전체 높이=Si 자체 두께 | 실제 지지층과 센서 관측 연산. https://discousa.com/eg/solution/library/grinder/ncg.html ; https://store-us.semi.org/products/3d00400-semi-3d4-guide-for-metrology-for-measuring-thickness-total-thickness-variation-ttv-bow-warp-sori-and-flatness-of-bonded-wafer-stacks |
| 센서 | 숫자 분해능을 정확도로 사용 | 장비 조건별 Gauge R&R, 추적 가능한 교정. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| 성능 | 한 웨이퍼 한 조건의 TTV | 척별/휠별/로트별 재현성과 시간 경향. https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |
| 손상 | SSD를 단일 값 또는 TTV의 함수로 설정 | 균열 깊이/미세조직/응력/강도/외주 파손을 분리. https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-06_Wafer%20ultra-thinning%20process%20for%203D%20stacked%20devices%20and%20the%20influences%20on%20the%20device%20characteristics_20160610.pdf ; https://doi.org/10.1088/0268-1242/18/4/311 |
| 자동화 | 센서 이름과 파일명만 연결 | 장비 모듈, 웨이퍼 ID, 이벤트·trace·exception 및 품질을 연결. https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management |

[제안] 구현 우선순위: P0 보존식·관측 연산·메트릭 및 상태 저장; P1 실제 두께/게이지/척 보정 상태 기계; P2 독립 강성·힘·제거 계수 및 냉각/마모 테이블; P3 새 웨이퍼/척 반복 검증 및 폐루프 시험; P4 SSD 별도 검증. 내부 시간은 s, 공장 틱 안에서 이벤트 경계별로 물리 적분을 분할한다. 독립 교정 없이 휠/척 상태를 교체하거나 유지시간을 변경할 때는 exploratory/out-of-domain으로 표시한다. 물리 상태를 저장·복원할 때는 h map, damage_by_type, wheel_wear, chuck_map, actual axis, stage, controller integral/state, pending event, calibration version, observation mask, uncertainty 및 원시 로그 참조를 함께 저장한다.

수치 단위 테스트(실제 성능 아님): 고정 g=110 µm, h(0)=112 µm, 가상의 τ=2 s라면 8 s 유지 후 h=110+2exp(-4)≈110.0366 µm. 완전 접촉·일정 실제 제거 v=0.5 µm/s인 Ø200 mm의 전면 제거량 Q≈15.708 mm³/s. 이는 위 식에서 유도된 수학 정답이며 제시 레시피의 실제 물리 계수/예측값이 아니다. 센서 offset을 인위적으로 바꿨을 때 실제 h는 변경되지 않아야 하며, 제어를 활성화한 경우에만 이후 동작의 변경을 통해 h가 달라져야 한다. 척 보정 전에 저장한 상태로 복원하면 동일 입력과 모델에서 동일한 결과를 얻어야 한다.

최종 판정: **공정 어댑터와 물리 축약 모델 구조 채택 권고. 실제 장비 독립 계수 및 블라인드 검증에 대한 정확도 승인은 보류.** 표준의 역할은 계측 계약 및 운용 범위를 고정하는 데 있으며, 장비 사양은 하드웨어 한계, 벤더 도표는 해당 조건의 결과이다. 어느 것도 그 자체로 다른 제품/장비의 유효 물리 계수 또는 합격값을 제공하지 않는다. 현재 남은 가장 큰 공백은 같은 장비·웨이퍼 ID의 초기/최종 2D 두께맵, 실제 종료 직전 인피드/힘/속도/유량·온도 이력, 척·휠·테이프 상태, 계측 불확도, 독립 반경 SSD 원시 데이터이다. 공개 자료에서 이 모두가 갖추어진 사례는 not found.

## 7. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고 대응표

| 권고 | 우리 사례에 바뀌는 점 | 근거 URL |
|---|---|---|
| S112-P01 | 정적 강성 외에 반경별 공정점 노출·척 상태를 모델의 독립 입력으로 추가 | https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |
| S112-P02 | 장비 물리와 AutoTTV/재연삭 감독 제어를 분리 | https://athqga01.disco.co.jp/eg/solution/library/grinder/autottv.html ; https://www.disco.co.jp/eg/solution/library/grinder/thin.html |
| S112-P03 | Si 두께/척 단차/적층 전체 두께를 서로 다른 관측량으로 보존하고 낮은 강성 지지 조건 고정 | https://discousa.com/eg/solution/library/grinder/ncg.html ; https://www.precitec.com/fileadmin/fileadmin/publications-en/precitec-chrocodile-2-dps-non-contact-non-destructive-wafer-stepheight-measurement-whitepaper.pdf ; https://store-us.semi.org/products/3d00400-semi-3d4-guide-for-metrology-for-measuring-thickness-total-thickness-variation-ttv-bow-warp-sori-and-flatness-of-bonded-wafer-stacks ; https://store-us.semi.org/products/3d01200-semi-3d12-guide-for-measuring-flatness-and-shape-of-low-stiffness-wafers |
| S112-P04 | NC축/열·유량을 독립 교정하고 정격과 실측 계수 구별 | https://www.iso.org/standard/55295.html ; https://www.iso.org/standard/73291.html ; https://www.iso.org/standard/9959.html ; https://disco.co.jp/eg/products/grinder/dfg8560.html |
| S112-P05 | 웨이퍼·척·휠 ID에 단계 trace와 예외 및 원시 센서 유효 상태 연결 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://www.semi.org/en/products-services/standards/information_and_control |
| S112-P06 | 공급사의 9점 직경 프로파일·25장 척 비교 및 X/Y 그래프를 부분 검증 자료로 등록(원시 데이터로 오인 금지) | https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf ; https://www-hq.disco.co.jp/jp/ir/movie/doc/E_Tech_Briefing_2025.pdf |
| S112-P07 | SSD 종류 및 외주 손상, 강도, 잔류응력을 별도 상태/검증량으로 관리 | https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-06_Wafer%20ultra-thinning%20process%20for%203D%20stacked%20devices%20and%20the%20influences%20on%20the%20device%20characteristics_20160610.pdf ; https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-09_The%20effects%20of%20edge%20trimming_20160610.pdf ; https://doi.org/10.1088/0268-1242/23/7/075038 ; https://store-us.semi.org/products/3d01800-semi-3d18-guide-for-wafer-edge-trimming-for-3ds-ic-process |
| S112-P08 | P-HOLD-01의 레시피·예측·공차를 결과 공개 전에 봉인하고 게이지 R&R 및 척/로트 홀드아웃으로 승인 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://patents.google.com/patent/EP1501120A1/en |
