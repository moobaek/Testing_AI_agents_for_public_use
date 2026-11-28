---
id: M118-webgpt-practice
question_id: M118
domain: manufacturing-processes
source: webgpt-practice
title: 팔레트 직선 이송의 이동 시간과 정지 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PALLET_TRANSFER 행의 공정 모델·실측 연결 한계
---
# M118 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M118 연구 보고서 — 직선 팔레트 이송: 현장 설계값, 장치별 정지 계약 및 검수 방법

조사일: 2026-11-29. 대상: 배터리, 금속가공, 도포, 조립, 검사 공장 내 단일 공작물/지그/팔레트가 수평 직선 구간을 지나 다음 공정에 인계되는 반송. 이 보고서는 일반 조사에 대한 **현장 실무·표준·벤더 관점의 독립 보완판**이다.

## 0. 요약 및 채택 의견

기존 일반 조사(M118/webgpt.md, GitHub master, blob 71c612a87cdb02888cfc43dd21cfeb1d80064fd3)를 읽었다. 기존 보고서가 Siemens의 운동학, PLCopen, Wörner의 스토퍼, 자유 마찰 이송, ISO 230-2, 공개 실험을 자세히 설명하므로 여기서는 그 일반론을 재구성하기보다 장비 선정·운전 한계·제어 로그·인수검사에서 달라지는 결정을 중심으로 보완한다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M118/webgpt.md

**현장 채택안은 세 층이다.** (1) 구동계가 실제로 낼 수 있는 힘·속도·가감속을 확인한 구간별 운동학, (2) 팔레트와 구동계의 상대 운동 및 센서/PLC 정지 이벤트, (3) 기계식 위치결정 또는 서보 인포지션과 실제 인계 완료를 구분하는 검수 계약. 단일 '속도 × 거리' 계산이나 모든 이송에 동일한 정지오차 난수를 적용하는 것은 채택하지 않는다. 이는 본 보고서의 설계 권고이며, 다음의 실제 제품 구조와 시험 표준에 근거한다: https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf ; https://media.festo.com/media/3303_documentation.pdf ; https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; https://webstore.iec.ch/en/publication/67572

| 현장 관찰 | 증거 판정 | 시뮬레이터에 미치는 영향 | 출처 |
|---|---|---|---|
| FlexLink X85의 일반 스토퍼용 팔레트와 위치결정 부싱을 갖춘 팔레트의 카탈로그 정밀도가 다름 | 벤더 사양 | 같은 운반 경로라도 마지막 위치결정 방법에 따라 다른 출력 계약 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf |
| Festo/Siemens MCS는 일반 컨베이어와 개별 제어 리니어 모터를 결합하며, 부하별 위치결정 시간의 가이드 곡선을 제시 | 벤더 설계 가이드 | 정속 축적 이송과 독립 위치제어 구간을 한 모델로 취급하지 않음 | https://media.festo.com/media/3303_documentation.pdf |
| 경량 컨베이어 벨트의 정·동마찰 시험 표준이 존재 | 확립된 시험 표준 | ISO 21182:2025에 기반한 접촉쌍 시험을 독립 계수 등록의 출발점으로 사용 | https://www.iso.org/standard/88488.html |
| 팔레트 구동기의 명목 속도와 실제 속도가 다를 수 있음 | 특정 제품 매뉴얼 | 명목 설정과 실제 속도 계측을 분리 | https://shop.interroll.com/medias/EN-Pallet-Drive-Druck-V1.3.pdf?context=bWFzdGVyfHBkZlNhbGVzQ29uZGl0aW9ufDE4MzU3NDF8YXBwbGljYXRpb24vcGRmfGg2Mi9oZDQvODk5MzQyNTMyNjExMC9FTiAtIFBhbGxldCBEcml2ZV9EcnVja19WMS4zLnBkZnxhYTU2YzNhOWRiZGQxMDNiOTEwMGJkNTllNGQ5NGRlYWRlZGE5ODJhODQzNDA1NWEyOThhMGFjOTI0ZmNkOTAz |
| 반송 장비의 안전 규격은 정상 정지 정밀도 규격과 동일하지 않음 | 규격 적용 범위의 구분 | 정상 정지, 안전 정지, 기계적 스토퍼, 인계를 분리 | https://www.asme.org/codes-standards/find-codes-standards/safety-standard-for-conveyors-and-related-equipment/2021 ; https://www.dinmedia.de/en/standard/din-en-619/346676707?indexName=prod_dinmedia_products |
| 동일 자유 팔레트의 실제 명령/엔코더/외부 위치 및 반복 정지 원시값과 계측 불확도를 모두 공개한 현장 자료 | not found | 독립 검증 미완료. 카탈로그 수치만으로 합격 판정 금지 | 아래 §5 자료 조사 및 출처 참조 |

### 0.1 조사 범위와 증거 등급

- [표준] ISO/IEC/ASME/DIN의 공식 서지 및 공개 범위 설명. 유료 전체 표준의 조문 적합성을 확인한 것은 아니다.
- [벤더] 제조사 기술 페이지·제품표·매뉴얼·응용 사례. 명목·최대·추천·가이드·반복도 등 원래의 수치 의미를 보존한다. 독립 시험의 계수나 제3자 보증으로 승격하지 않는다.
- [실측] 공개 시험장비의 데이터 기록과 발행물. 현장 설비 자체의 데이터인지, 산업 부품을 사용한 시험대인지, 자유 팔레트와 다른 전달구조인지를 구분한다.
- [도출/제안] 공개 자료에 기반해 단위·힘·운동학으로 직접 도출한 축약식 또는 우리 라이브러리에 제안하는 검수 기준. 제조사 또는 표준이 그 식/기준을 의무화했다는 뜻이 아니다.
- [미확보/논쟁적 일반화] 원문에 없는 보편값은 not found로 남긴다. 장비별 정밀도나 마찰값이 모든 산업 현장에 통용된다는 주장은 검증되지 않았다.

일반 웹 검색(Deep Research 미사용). 주요 검색 축: light conveyor belt coefficient of friction ISO 21182, pallet positioning stop bushing, pallet drive rated speed ramp, XTS standstill repeatability, MCS positioning time payload, conveyor zone accumulation, FAT SAT SIT, industrial motion trace CSV, replication data rack-and-pinion. 신규 출처를 우선했다. mk 제품·사례는 제조사 검색 색인으로 내용 확인했으나 직접 열기는 403, DaRUS 상세 직접 열기는 캐시 오류였다. Festo/FlexLink/Habasit/Interroll/SICK PDF 본문 텍스트와 표를 읽고 페이지 이미지 확인을 시도했으나 웹 PDF 이미지 호출은 캐시 오류였다. 따라서 원문 텍스트가 명시하지 않은 그래프 좌표는 추출하지 않았고, 공개 데이터 파일의 실제 다운로드·재생·독립 실측은 수행하지 않았다. not found는 조사 범위에서 확인하지 못했다는 뜻이다.

## 1. (a) 실제 설비 경계: 운반과 위치결정의 이중 계약

### 1.1 장치 분류

FlexLink의 X85 제품표는 낮은 정밀도에 일반 스토퍼를 사용하고, 높은 위치결정 정밀도가 필요한 경우 두 위치결정 핀으로 팔레트를 들어 올려 고정하는 구성을 설명한다. Festo의 MCS 응용 가이드는 기존 컨베이어와 리니어 모터 구간을 섞는 설계를 제시한다. 즉 같은 물류 경로의 속도 레시피라도 공정 직전의 기준 좌표 확보 방법은 다를 수 있다. https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf ; https://media.festo.com/media/3303_documentation.pdf

| 설비 모드(제안 키) | 모델 내부의 물리적 경계 | 인계 조건 | 근거 |
|---|---|---|---|
| FRICTION_ZONE | 벨트/구동 롤러 실제 표면 속도와 팔레트 좌표; 구간 제어기 및 광센서 | 다음 구간 확보, 물체 실제 정지/도착 | https://www.interroll.com/products/rollerdrive ; https://www.automatedconveyors.com/catalog/products/model-190zpa.html |
| CONTINUOUS_BELT_STOP | 연속 구동면, 마찰 견인, 스토퍼 접촉 및 반발/감쇠, 축적 팔레트 | 접촉 후 안정, 스토퍼 위치 확인 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf ; https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf |
| STOP_AND_LOCATE | 위 경계 + 상승, 핀/부싱/클램프 및 검출 신호 | 스토퍼 위치가 아니라 지그 기준점 위치 및 locate 완료 | https://www.mk-group.com/en/products/conveyor-technology/pallet-systems/versamove/versamove-standard.html |
| POSITIVE_DRIVE | 캐리지에 직접 연결된 타이밍 벨트/랙/스크루, 전달 탄성 및 모터·부하 측정 | 제어 완료와 외부 위치 및 안정화 확인 | https://newwebsitecd.habasit.com/-/media/Project/Habasit/PublicWebSite/Documents/English/Support-and-Service/Engineering-and-Maintenance-Guides/HabaSYNC-Timing-Belts-Engineering-Guide.pdf ; https://doi.org/10.18419/DARUS-5687 |
| DIRECT_MOVER | 개별 리니어 모터 캐리지, 가이드 저항, 위치 루프, 전류/추력 제한 | 실제 캐리지/공작물 기준점 및 인포지션 | https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html ; https://www.br-automation.com/en/products/mechatronic-systems/acopostrak/ |

가정: 단일 수평 직선 주행, 강체 팔레트와 고정된 탑재물, 동일 방향으로 출발·정지, 충돌 없이 정상 반송. 구간에 여러 팔레트가 쌓이면 라인의 상호작용 모델을 별도 결합한다. 긴 연속 벨트에서 축적과 개별 구간의 무압 축적(ZPA)은 구분해야 한다. ACSI 모델 190ZPA의 운영 설명에는 물체가 센서 롤러를 누르면 상류 구간을 비활성화하는 제어가 명시되어 있다. 해당 제품의 명목 속도는 60 ft/min = 0.3048 m/s로, 전체 산업의 평균값은 아니다. https://www.automatedconveyors.com/catalog/products/model-190zpa.html

### 1.2 계측 계획 및 장비 인수시 요구할 정보

아래는 현장 장비 문서를 토대로 제안한 계측 계약이며, 각 수치의 실제 측정값은 장비 도입 후 채운다. 질량은 정격 payload와 달리 실제 움직이는 캐리어 전체의 질량을 뜻할 수 있으므로 모터 선정과 팔레트 미끄럼 계산에서 각각 정확한 경계를 지정한다.

| 입력/측정량 | 정의 및 단위 | 절차·확인 항목 | 설계 근거 |
|---|---|---|---|
| m_p | 팔레트+지그+공작물 총질량, kg | 빈 팔레트와 탑재 후 교정 저울로 측정; 적재 방향·중심·편심도 함께 기록 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf |
| M_eq | 구동측 등가 이동질량, kg | 벨트/캐리지/구동부 회전관성까지 포함한 등가값; 무부하·부하 두 조건 시험 | https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; https://newwebsitecd.habasit.com/-/media/Project/Habasit/PublicWebSite/Documents/English/Support-and-Service/Engineering-and-Maintenance-Guides/HabaSYNC-Timing-Belts-Engineering-Guide.pdf |
| x_0, x_target, L | 기준점 및 이동 거리, m | CAD 명목 위치가 아닌 설치된 두 스테이션 기준점의 실제 거리, 동일 좌표계에서 측정. 스토퍼 접촉면과 지그 기준점을 별도 등록 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf |
| V_cmd, A_cmd, D_cmd, J_cmd | 속도 m/s, 가속·감속 크기 m/s², 저크 m/s³ | PLC/인버터의 설정 이력, 속도 프로파일과 물리 단위 환산 저장 | https://www.interroll.com/products/controls/drivecontrol-2248 ; https://media.festo.com/media/3303_documentation.pdf |
| x_b,v_b | 벨트/롤러 실제 표면 좌표 m, 속도 m/s | 모터 환산과 독립 표면 계측을 비교. 실제 하중·장력·롤러 지름에서 보정 | https://www.interroll.com/products/rollerdrive ; https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html |
| x_p,v_p,a_p | 팔레트 실제 위치 m, 속도 m/s, 가속도 m/s² | 외부 선형 위치계 또는 시간 동기화한 카메라에서 기준 마커의 위치 측정, 가감속 구간의 속도 기울기 적합 | https://www.heidenhain.com/product-details/sealed-linear-encoders/760916-22 ; https://doi.org/10.18419/DARUS-5687 |
| q, u_cal, h | 최소 측정 눈금 m/count, 교정 표준불확도 m, 기록 간격 s | 디코딩 후 단위·기어비와 실제 기록 주기 확인; 해상도≠정확도≠반복도 | https://www.heidenhain.com/product-details/sealed-linear-encoders/760916-22 ; https://www.bipm.org/en/web/guest/publications/guides |
| t_sensor,t_io,t_plc,t_drive,t_decel | 각각 물체 통과, 센서 출력, PLC 수신/판단, 구동 명령, 실제 감속 개시 시각, s | 공통 시간축으로 디지털 에지와 속도를 기록; 제어 I/O 모드·필터·디바운스·버스주기 및 펌웨어 보존 | https://www.sick.com/media/pdf/4/64/564/dataSheet_WTB4FA-22811120ZZZ_1144101_en.pdf ; https://infosys.beckhoff.com/content/1033/te13xx_tc3_scopeview/6191512715.html |
| F_s,F_k,N | 최대 정지마찰력, 운동마찰력, 수직 접촉력, N | 실제 밑판/롤러 또는 벨트 시편의 견인 실험 및 부하별 분리 시험; 표면 상태 및 시험 환경 저장 | https://www.iso.org/standard/88488.html ; https://www.iso.org/standard/88544.html |
| U,I,P_el,E_el | 공급전압 V, 전류 A, 유효전력 W, 에너지 J | 구동기/구간 전체 경계에서 전력계 기록; 회생/공유 에너지의 분모 별도 | https://www.interroll.com/products/rollerdrive/ec5000-0-to-40c ; https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html |
| p_air, V_N | 공압 공급압력 Pa, 기준 상태의 공기 소비 부피 m³/동작 | 스토퍼·리프트·클램프 소비량 실측; 표준/실제 상태 명시, 누설·대기 별도 | https://www.mk-group.com/en/solutions/solutions-for-positioning-transfer.html ; https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf |

측정 눈금의 구체적 사례: HEIDENHAIN LC 195S, ID 760916-22는 길이 2640 mm, 측정 스텝 10 nm, 눈금 주기 20 µm, 정확도 등급 5 µm, 최대 속도 3 m/s의 제품이다. 10 nm를 전체 시스템 정지오차라고 해석할 수 없다. 두 값의 비는 500이며 설치·열변형·정렬·시간 동기 오차도 남는다. 이 장치는 외부 검수 계측 후보의 예시이지 모든 반송에 요구하는 계측기가 아니다. HEIDENHAIN, 제품 기술자료, 발행일 not found: https://www.heidenhain.com/product-details/sealed-linear-encoders/760916-22

회전 엔코더의 환산 눈금은 기하학적 도출로 다음과 같다.

$$
q_b=\frac{\pi d_{\mathrm{eff}}}{i C},\qquad x_b^{(\mathrm{enc})}=q_b(n-n_0).
$$

$d_{\mathrm{eff}}$는 유효 구동 지름(m), $i$는 모터/롤러 회전수비, $C$는 실제 디코딩 count/rev, $n$은 누적 카운트. 이 값은 벨트-풀리·롤러-팔레트 슬립을 검출하지 못하므로 $x_p$와 같다고 정의하지 않는다. 참고: 구동 풀리와 기어 선정 입력은 Oriental Motor 선정 도구 참조. https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html

실제 가속도는 등가 속도 데이터의 해당 구간 기울기 $a=\Delta v/\Delta t$로 구한다. 독립 위치 로그에서 계산하는 경우 중앙차분 가속도 $\hat a_k=(x_{k+1}-2x_k+x_{k-1})/h^2$의 오차가 눈금에 비례하고 $h^2$에 반비례하므로, 단순히 빠르게 샘플링한 두 번째 차분을 정답으로 쓰지 않는다. 시간 지연을 검증한 고정 필터나 구간 선형/2차 적합을 사용하고 원시값과 가공값을 함께 저장한다. 이는 차분식의 수학적 결과이며 Habasit의 평균 가속도 정의와 계측 불확도 가이드에 근거한 제안이다. https://newwebsitecd.habasit.com/-/media/Project/Habasit/PublicWebSite/Documents/English/Support-and-Service/Engineering-and-Maintenance-Guides/HabaSYNC-Timing-Belts-Engineering-Guide.pdf ; https://www.bipm.org/en/web/guest/publications/guides

### 1.3 인계 시간 및 오차 지표

| 지표 | 정의(제안) | 단위/분모 |
|---|---|---|
| T_move | 실제 주행 시작부터 물체 안정 정지까지 | s/시도 |
| T_service | 출발 승인·명령 접수부터 실제 인계 가능까지. 구동 준비, 감속, settle, 위치결정, 필요한 클램프 포함 | s/시도 |
| T_wait | 구간 또는 다음 스테이션을 얻기 위한 대기 | s/시도 |
| e_stop | 물체 안정 정지 위치 − 정지 기준점 | mm/시도; 부호 유지 |
| e_loc | locate 완료 이후 지그 기준점 − 후속 공정 목표 | mm/시도 |
| e_follow(t) | 실제 위치 − 명령 위치 | mm/샘플; 시간대 명시 |
| e_over | 접근 중 최대 위치 − 목표, 초과량은 양수 부분 | mm/시도 |
| p_fail | 시간 초과·스톨·인계 실패·검수 실패 횟수 / 시작된 시도 전체 | 무차원 또는 % |
| Q_good | 성공 인계 수 / 관찰 시간 | 개/h 등; 개별 T_move 역수와 동일하지 않음 |

이는 본 보고서의 측정 계약이다. 실제 장비가 컨베이어와 스토퍼/locate를 따로 구성하고 정적 반복성과 동적 추종 정확도를 구분한다는 근거: https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf ; https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html

예를 들어 연속 공정의 다음 레시피가 실행될 수 있는 상태는 '모터 정지'만으로 보장되지 않는다. 본 모델에서 ready_for_handoff = target_station_reserved AND physically_settled AND required_locator_ok AND required_clamp_ok. 안전 인터록은 이 논리의 대체물이 아니라 독립된 제약이다. 근거: https://webstore.iec.ch/en/publication/26037 ; https://www.mk-group.com/en/products/conveyor-technology/pallet-systems/versamove/versamove-standard.html

## 2. (b) 현장 표준 및 지배식

### 2.1 적용할 표준의 종류와 한계

| 기관·연도·문서 | 현장에서 사용하는 목적 | M118 적용 및 한계 | 원문 |
|---|---|---|---|
| ISO, 2025, ISO 21182:2025, Light conveyor belts — Determination of the coefficient of friction, 제3판 | 경량 벨트 정·동마찰의 시험 | 제2판(2013)은 폐지. 실제 팔레트 시편을 상대재로 적용할 때 표준 조건과 변경 내용을 식별; 임의의 범용 계수표가 아님 | https://www.iso.org/standard/88488.html ; https://www.iso.org/standard/61054.html |
| ISO, 2024, ISO 18573:2024, Conveyor belts — Test atmospheres and conditioning periods | 시험 전 온습도 및 컨디셔닝 조건 | 표준 조건과 공장의 습윤·오일·분진 조건을 별도 시험. 특수 환경을 모두 대표하지 않음 | https://www.iso.org/standard/88544.html |
| CEN/DIN, 2022, EN 619:2022 / DIN EN 619:2022-07 | 단위 화물 기계식 연속 반송 설비의 안전 | 정상 반송 모델의 정지 위치 오차 허용치를 정하는 표준이 아님 | https://www.dinmedia.de/en/standard/din-en-619/346676707?indexName=prod_dinmedia_products |
| ASME, 2024, B20.1-2024 Safety Standard for Conveyors and Related Equipment | 컨베이어의 위험에 관한 설계·설치·운영·유지보수 | 안전 판단은 별도. 공식 ASME 페이지의 URL에는 2021이 포함되지만 본문 표제에는 2024 판을 표시함 | https://www.asme.org/codes-standards/find-codes-standards/safety-standard-for-conveyors-and-related-equipment/2021 ; https://webstore.ansi.org/standards/asme/asmeb202024 |
| IEC, 2016+AMD1:2021, IEC 60204-1 | 기계 전기 장비의 요구사항 및 비상정지, 구동 안전 기능 | 정상 감속/정지의 품질 모델과 비상정지 모델을 분리. 안전 기능 인증은 본 모델의 검증 범위 밖 | https://webstore.iec.ch/en/publication/26037 |
| IEC, 2024, IEC 62381:2024 제3판, Automation systems in the process industry — FAT, SAT, SIT | 프로젝트 요구사항 충족을 확인하는 공장·현장 인수검사 및 통합검사; FIT 선택 | 공정산업 표준을 이산 공장 검수의 참고 프레임으로 차용. 팔레트 이송의 의무 표준 또는 허용치라고 주장하지 않음 | https://webstore.iec.ch/en/publication/67572 |
| JCGM, 2008, JCGM 100:2008 GUM; JCGM, 2012, JCGM 106:2012 | 측정 불확도와 적합성 판정 | 위치·시간 불확도, 합격 판정의 위험을 명시; 모델 오차 허용치는 발주 요구에서 별도 정함 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://www.bipm.org/en/web/guest/publications/guides |

ISO 230-2는 기존 조사에서 충분히 다루었다. 추가로 SEMI, VDA, VDI, SAE, ASTM에서 이 범위의 서로 다른 직선 자유 팔레트 설비 모두에 공통인 정상 가감속·마찰·정지 편차 수치와 사이클 합격 기준을 직접 규정한 문서는 not found. 표준의 전체 본문 적합성 인증을 위한 별도 검토가 필요하다. 안전·품질·시험방법·모션 인터페이스는 각각 별개의 문제이다.

### 2.2 모터 선정식에서 시작하는 가속도 제한

실무에서는 질량, 관성, 구동 지름, 마찰, 효율, 가속시간을 입력하고 필요 토크, RMS 토크, 필요 속도와 정지 정밀도를 출력하는 선정 절차가 존재한다(Oriental Motor, Belt Conveyor Sizing Tool, 발행일 not found). Habasit의 HabaSYNC Engineering Guide, Media 6018, 2013 표기, pp.34–36는 가속·가이드 마찰·외력·상승에 필요한 힘을 구분한다. https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; https://newwebsitecd.habasit.com/-/media/Project/Habasit/PublicWebSite/Documents/English/Support-and-Service/Engineering-and-Maintenance-Guides/HabaSYNC-Timing-Belts-Engineering-Guide.pdf

수평 한 방향의 구동 필요력의 축약 모델(직접 도출):

$$
M_{\mathrm{eq}}=M_{\mathrm{linear}}+\sum_j J_j\left(\frac{\omega_j}{v_b}\right)^2,\qquad
F_{\mathrm{req}}=M_{\mathrm{eq}}a_b+F_{\mathrm{res}}.
$$

$M_{\mathrm{linear}}$는 구동계와 함께 움직이는 병진 질량(kg), $J_j$는 포함한 회전체의 관성(kg·m²), $\omega_j/v_b$는 고정 전달비에 의한 각속도-선속도 비(rad/m; 정지에서도 기하학으로 평가), $F_{\mathrm{res}}$는 병진 환산 저항(N). 병진과 회전 운동에너지의 합에서 등가질량을 유도했다. 슬립이 있는 팔레트 질량을 구동측 $M_{\mathrm{linear}}$에 포함하고 접촉력을 다시 더하면 이중 계산이므로, 슬립 모드에서는 두 계를 분리한다.

구동 풀리 반지름 $r$ (m), 모터/풀리 속도비 $i$, 동력 전달 효율 $\eta$ (무차원), 모터 허용 토크 $\tau_{\mathrm{avail}}$ (N·m), 허용 구동 전력 $P_{\mathrm{mech,max}}$ (W)에서 양의 구동력 상한은

$$
F_{\mathrm{avail}}(v_b)=\min\left(\frac{\eta i\tau_{\mathrm{avail}}(\omega_m)}{r},
\frac{P_{\mathrm{mech,max}}}{v_b}\right),\quad v_b>0.
$$

$v_b=0$은 토크 제한으로만 평가한다. 가속도는

$$
A_b=\min\left(A_{\mathrm{cmd}},\frac{F_{\mathrm{avail}}-F_{\mathrm{res}}}{M_{\mathrm{eq}}}\right)
$$

의 양의 범위에서 산정한다. 필요력이 공급력 이상이면 가속도가 음수가 될 수 있으므로 단순히 0으로 잘라 정상 운전으로 위장하지 말고 stall/overload를 기록한다. 감속 가용력은 회생, 제동저항, 기계 브레이크 및 드라이브 제약에 따라 별도 입력한다. 두 방향 효율은 같다고 가정하지 않는다. 모터 선정 및 힘 합산의 출처는 위 Oriental Motor/Habasit 문서이며, 식의 조합은 본 모델의 물리적 도출이다.

모터 열 제한을 검토하기 위한 간단한 현장 설계 지표는 한 운전 사이클 동안의 RMS 토크이다.

$$
\tau_{\mathrm{rms}}=\sqrt{\frac{\sum_k \tau_k^2\Delta t_k}{\sum_k\Delta t_k}}.
$$

단위 N·m. RMS 분모는 실제 설정된 전체 듀티 사이클 시간(s)이다. 정격 토크와 RMS 토크의 비교 및 피크 지속시간 제한을 별도로 확인해야 하며, 단일 RMS 식이 실제 열 상태 검증을 대체하지 않는다. 선정 도구: https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; 선형 모터의 연속력·전류/열시정수 정의: https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html

직접 구동 리니어 모터는 제조사 힘 상수 $K_F$ (N/A)와 전류 $I$ (A)가 사용 가능한 범위에서 $F=K_F I$로 표현된다. Beckhoff XTS 문서는 명목력 $F_0=I_{0Mover}K_F$를 연속 제공 가능한 힘으로 정의한다. 피크힘과 연속힘, 냉각 및 듀티를 구분한다. https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html

### 2.3 가속 제한과 정속 구간

가속도 일정, 속도 제한 일정, 처음과 끝 정지라는 가정에서 $A>0,D>0$는 실제 가속 및 감속 크기(m/s²), $V$는 실제 속도 제한(m/s), $L$은 이동길이(m). 기존 보고서의 운동학을 최소한으로 재기재한다. 아래는 운동식의 직접 적분이며 벤더 힘 한계를 먼저 적용한다. 참고: https://newwebsitecd.habasit.com/-/media/Project/Habasit/PublicWebSite/Documents/English/Support-and-Service/Engineering-and-Maintenance-Guides/HabaSYNC-Timing-Belts-Engineering-Guide.pdf

$$
L_c=\frac{V^2}{2A}+\frac{V^2}{2D},\quad
V_p=\min\left(V,\sqrt{\frac{2L}{1/A+1/D}}\right),
$$
$$
t_a=\frac{V_p}{A},\quad t_d=\frac{V_p}{D},\quad
t_c=\frac{L-\frac{V_p^2}{2}(1/A+1/D)}{V_p},\qquad
T_{\mathrm{motion}}=t_a+t_c+t_d.
$$

$L\ge L_c$일 때 사다리꼴, $L<L_c$이면 $t_c=0$인 삼각형이다. $L=0$을 따로 처리한다. 속도 구간 경계에서 사건을 분할해 $\Delta t$ 동안 $v_{k+1}=v_k+a\Delta t,\ x_{k+1}=x_k+v_k\Delta t+\tfrac12a\Delta t^2$를 적용한다. 힘 제한이 시간에 따라 변할 때 각 구간을 다시 계산한다. 저크 제한이나 실제 램프 이력의 영향이 허용 오차를 넘으면 입력 프로파일을 바꾸어 재생한다.

특히 Festo MCS의 최대 속도, 최대 가속도, 최대 탑재질량은 동시 달성 보증으로 읽어서는 안 된다. FlexLink X85P 조합 표(p.29)는 1개 자석판 캐리어 질량 1.3 kg, 권장 최대 payload 10 kg, 최대 추진력 91 N, 최대 가속도 30 m/s²를 각각 명시한다. 단순 $F=ma$로 손실 없는 최대 부하 가속도를 계산하면 $91/(1.3+10)=8.05$ m/s² 이하이다. 2개 자석판 버전도 2.1+15 kg에 182 N을 적용하면 10.64 m/s² 이하이다. 실제 가용력·저항·제어는 이보다 더 제한할 수 있다. **정격표의 서로 다른 최대값을 하나의 레시피에 무조건 동시에 넣지 않는 테스트**가 필요하다. 수치는 Festo의 특정 구성 및 계산상 상한이며 제조사 검증 실측 가속도는 아니다. https://media.festo.com/media/3303_documentation.pdf

### 2.4 미끄럼: 정지마찰 시험과 실제 물체 속도를 연결

ISO 21182의 2025판 공식 페이지는 경량 벨트 정적·동적 마찰계수 시험을 규정한다. 공개 2024 DIS의 용어 및 서론은 접촉 상대재 의존성과 표준 금속 패널의 비교 목적을 설명하며, 실제 상대재를 사용할 경우 시험 보고서에 명시하도록 안내한다. 초안 내용과 최종판의 전체 조문이 동일하다고 단정하지 않는다. https://www.iso.org/standard/88488.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A21182%3Adis%3Aed-3%3Av1%3Aen

시험과 이송 방정식의 연결:

$$
\mu_s=F_s/N,\qquad \mu_k=F_k/N,\qquad N\approx m_pg
$$

$\mu_s,\mu_k$ 무차원, $F_s$는 break-away 최대 견인력(N), $F_k$는 미끄럼 중 견인력(N), $N$은 실제 접촉 수직력(N), $g$는 중력가속도(계산 예시 9.81 m/s²). 팔레트가 가이드에 걸리거나 수직력 변화, 경사, 편하중이 있는 경우 $N=m_pg$의 단순화를 재검토한다.

구동 표면 $v_b$와 물체 $v_p$를 분리한다. 진행 방향 양수 및 물체 진행을 방해하는 가이드저항 $R_p$ (N), 상대속도 $w=v_b-v_p$에 대하여 아래의 축약 Coulomb 모형을 제안한다.

$$
m_p\dot v_p=F_t-R_p,\quad \dot x_p=v_p,\quad
F_{\mathrm{need}}=m_p a_b+R_p.
$$

부착 모드에서 $w=0$이고 $|F_{\mathrm{need}}|\le\mu_s N$이면 $v_p=v_b,\ a_p=a_b$. 이 조건이 깨지면 슬립 모드로 전환한다.

$$
F_t=\mu_k N\,\mathrm{sgn}(w),\qquad w\ne0.
$$

가속 시 구동면이 더 빠르면 양의 힘, 급감속 시 물체가 앞서면 음의 힘이다. $v_b=0$이어도 $v_p>0$일 수 있으므로 모터 정지 이벤트가 팔레트 정지 이벤트가 되어서는 안 된다. $w=0$을 교차할 때 사건을 찾아 다시 부착 조건을 검사하고, 정지에서 저항의 방향을 재평가한다. 여러 접촉점/구동 롤러는 $\sum_i F_i$로 확장하되 실제 하중 배분이 알려져야 한다. 이는 ISO의 마찰계수 정의와 역학을 연결한 단순 모델이며 표준 자체의 시뮬레이션 규정이 아니다.

정속 구간의 관측용 상대 슬립비:

$$
s=\frac{v_b-v_p}{v_b}\;(v_b>\epsilon_v),\qquad
\Delta x_{\mathrm{slip}}=\int(v_b-v_p)\,dt.
$$

$s$ 무차원, $\Delta x_{\mathrm{slip}}$ m. 속도가 거의 0일 때는 비율이 불안정하므로 상대 거리와 상태를 사용한다. 감속 시 음의 슬립도 가능하다. 재료쌍·정속/가속/감속이 다른 조건을 하나의 평균 비율로 묶지 않는다. 산업용 벨트 선택에서 상·하면 및 상대재에 따라 필요한 마찰이 달라지는 근거: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A21182%3Adis%3Aed-3%3Av1%3Aen ; https://newwebsitecd.habasit.com/-/media/Project/Habasit/PublicWebSite/Documents/English/Support-and-Service/Engineering-and-Maintenance-Guides/HabaSYNC-Timing-Belts-Engineering-Guide.pdf

### 2.5 센서·PLC 기반 정지와 지연 예산

광센서 스위칭은 연속 위치계의 눈금과 다르다. 예를 들어 SICK WTB4FA-22811120ZZZ (1144101), 2026-04-07 데이터시트 p.3은 저항 부하에서 출력 응답시간 최대 500 µs, 응답시간 반복도 150 µs, 명암 1:1 조건 스위칭 주파수 1000 Hz를 명시한다. 이 시간값은 물체 정지 정확도가 아니라 센서 전기 신호의 특성이다. https://www.sick.com/media/pdf/4/64/564/dataSheet_WTB4FA-22811120ZZZ_1144101_en.pdf

정속 접근 $v$ (m/s), 센서 기준 $x_{\mathrm{trig}}$ (m), 전체 지연 $\tau$ (s), 실제 물체 감속 크기 $D_p>0$ (m/s²)에서

$$
\tau=\tau_{\mathrm{sensor}}+\tau_{\mathrm{IO}}+\tau_{\mathrm{PLC}}+
\tau_{\mathrm{bus}}+\tau_{\mathrm{drive}}+\tau_{\mathrm{filter}},
$$
$$
x_{\mathrm{stop}}\approx x_{\mathrm{trig}}+v\tau+\frac{v^2}{2D_p},\qquad
e_{\mathrm{stop}}=x_{\mathrm{stop}}-x_{\mathrm{target}}.
$$

이 식은 지연 구간에서 속도가 일정하고 이후 감속이 일정하며 물체 속도를 사용한다는 가정 하의 직접 도출이다. 겹치는 지연은 중복 합산하지 않고 실제 에지의 시간차로 확인한다. 감속 구간이 저크 제한, 외력, 미끄럼 전환을 포함하면 물체 실제 속도를 적분한다.

정지 위치 오차의 국소 민감도:

$$
\delta e\approx \delta x_{\mathrm{trig}}+v\,\delta\tau+
\left(\tau+\frac{v}{D_p}\right)\delta v-
\frac{v^2}{2D_p^2}\delta D_p.
$$

예시(설계 가정): $v=0.3$ m/s에서 500 µs는 0.15 mm의 진행 거리, 150 µs는 0.045 mm의 거리 규모다. PLC·버스·인버터를 포함한 전체 20 ms 지연이면 6 mm이다. 20 ms는 특정 장비의 실측치가 아니라 비교를 위한 가정. 센서 교체만으로 전체 정지 편차가 해결된다고 해석하면 안 된다. 제조사 응답시간 출처: https://www.sick.com/media/pdf/4/64/564/dataSheet_WTB4FA-22811120ZZZ_1144101_en.pdf ; 로그 획득 참고: https://infosys.beckhoff.com/content/1033/te13xx_tc3_scopeview/6191512715.html

### 2.6 기계식 스토퍼 및 축적력, 에너지

기계식 스토퍼가 팔레트를 잡고 벨트가 계속 움직이면 마찰 추진력이 유지된다. HabasitLINK 플라스틱 모듈러 벨트 Engineering Guide(2021, Media 6031, p.58)는 정상 이송 부하와 축적 부하를 구분하는 벨트 인장력 계산을 제공한다. 이 문서의 수평 직선 예를 폭 $B$ (m)에 대해 다음과 같이 옮긴다.

$$
F'_E=g\left[(2m_B+m_P)l_0\mu_G+m_{Pa}l_a\mu_P\right],
\quad F_E=B F'_E.
$$

$F'_E$는 단위 폭당 유효 벨트 견인력(N/m), $F_E$는 전체 폭 환산력(N), $m_B$는 벨트 면적 질량(kg/m²), $m_P$ 및 $m_{Pa}$는 이송/축적 구간의 제품 면적 질량(kg/m²), $l_0,l_a$는 이송 길이와 축적 길이(m), $\mu_G$는 벨트-슬라이더 마찰, $\mu_P$는 벨트-제품 마찰. 원문은 축적 구간의 물체 밀도를 정상 이송과 같다고 가정하는 단순 선정 관행이 실제 축적력을 낮게 계산할 수 있음을 설명한다. 이 식은 벨트 선정용이지 개별 물체의 정확한 가속 방정식은 아니다. https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf

스토퍼 용량 검토용으로, 동일 마찰 접촉이고 벨트가 움직이며 정지한 $n$개 팔레트의 힘이 서로 전달되는 조건에서

$$
F_{\mathrm{push}}\approx\sum_{j=1}^{n}\mu_{k,j} m_jg,\qquad
E_{\mathrm{impact}}=\tfrac12m_pv_{\mathrm{impact}}^2.
$$

$F_{\mathrm{push}}$ N, $E_{\mathrm{impact}}$ J. 스토퍼 감쇠 행정 $\ell_d$ (m)에서 다른 힘을 무시한 평균 순감속력 $E_{\mathrm{impact}}/\ell_d$ (N)를 계산할 수 있지만 최대 접촉력은 감쇠곡선/반발/변형에 의존한다. 연속 추진력이 더해지는 경우는 에너지 균형에 그 일을 포함한다. 이 계산은 정격 스토퍼 선정의 하한 확인용이며 충격 안전 증명은 아니다. 기존 일반 보고서에 있는 Wörner 기술문서와 함께 참고: https://www.woerner-gmbh.com/en/support/technology ; https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf

전기에너지의 계측 및 기계 에너지 하위모델:

$$
E_{\mathrm{el}}=\int_{t_0}^{t_{\mathrm{ready}}} P_{\mathrm{el}}(t)\,dt,\qquad
P_{\mathrm{slip}}=F_t(v_b-v_p)=\mu_k N|w| \quad(\mathrm{sliding}).
$$

$P$ W, $E$ J. 슬립 소산력은 비음수이며 구동면과 물체 기계 일률의 차이이다. DC 입력의 경우 동기화된 순간 전압·전류 곱, 교류/인버터의 경우 적합한 유효전력계가 필요하다. 명목 50 W 제품의 모든 이동에 50 W를 곱하지 않는다. 회생이 공급측에서 실제로 회수되는지를 확인해 공급에너지와 회수에너지를 각각 저장한다. 공압의 경우 실제 압력·유량과 기준 상태의 소비량을 보고하고 공기압축기 전력을 별도 계측/배분한다. 벤더 전력 정격 및 힘-전류 정의: https://www.interroll.com/products/rollerdrive/ec5000-0-to-40c ; https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html

## 3. (c) 현장에서 사용되는 수치 및 적용창 — 범용 계수로 승격 금지

### 3.1 접촉 마찰 및 측정 범위

| 자료(기관·연도·위치) | 공개 값 | 조건과 의미 | 전용 금지/한계 | URL |
|---|---|---|---|---|
| ISO/TC 41/SC 3, 2024 DIS 21182, 서론 | 벨트 하면-일반 지지면의 경우 대부분 0.2–0.3; 동마찰 시험 범위 최대 1.0, 정마찰 최대 1.5 | 표준 강판 비교 시험의 맥락. 최종 2025판의 적용 범위와 버전을 별도 확인 | 실제 팔레트 상면의 계수 아님. 큰 계수에서 점착·변형 등의 혼합 가능성; DIS 수치를 최종 조문으로 확정하지 않음 | https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A21182%3Adis%3Aed-3%3Av1%3Aen ; https://www.iso.org/standard/88488.html |
| Habasit, 2013 HabaSYNC Engineering Guide, Media 6018 | 기본 폴리우레탄 표면 88/90/92 Shore A | 재료의 경도, 마찰계수 아님. 폴리아미드 피복이나 고마찰 표면의 선택 가이드 | 경도로 정마찰 계수 결정 불가 | https://newwebsitecd.habasit.com/-/media/Project/Habasit/PublicWebSite/Documents/English/Support-and-Service/Engineering-and-Maintenance-Guides/HabaSYNC-Timing-Belts-Engineering-Guide.pdf |
| Wörner, Technology, 기존 조사의 비교용 | 벨트 0.2–0.3, 플라스틱 모듈러 0.3–0.5, 축적 롤러 체인 0.01–0.03 | 정지된 팔레트를 계속 미는 추진력 선정 예시 | 독립 측정된 정마찰/동마찰 쌍 또는 확률분포 아님. 특히 롤러 체인의 실효저항과 자유물체 견인 한계를 혼용 금지 | https://www.woerner-gmbh.com/en/support/technology |
| Habasit, 2021 HabasitLINK, p.60 | 30 m/min 초과에서 링크 회전·방향 전환에 따른 충격 증가를 지적, 일반적으로 약 3% 연장 시 교체 권고 | 특정 모듈러 벨트 선정·마모 관리의 설명 | 0.5 m/s가 모든 컨베이어의 불변 안전/모델 한계라는 뜻이 아님 | https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf |

정상 팔레트 밑판/벨트의 독립 $\mu_s,\mu_k$에 관한 하중·속도·표면 상태별 보편 범위 및 원시 견인력 표: not found. 벤더가 문서에서 사용한 설계 예시와 ISO의 측정 가능 범위는 실제 공장 계수의 사전값이나 검증 결과와 다르다. HabasitLINK 문서의 실험실 규모 시험과 현장 성능이 다를 수 있다는 서두의 주의사항 역시 이 구분을 지지한다. https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf

현장 측정 권고: 실제 사용한 팔레트 밑판과 벨트 시편 또는 롤러 모듈을 사용해 견인력-변위-시간을 측정한다. 정지 break-away와 움직임 구간 평균/분위수, 마찰력의 양방향·속도별 결과를 분리한다. 계측기 교정, 정하중, 벨트 재질/경도/표면처리, 청정도, 온습도, 시편 이력, 표준 시험과의 차이를 메타데이터화한다. ISO 18573은 온습도 및 컨디셔닝 조건을 다루므로 특히 공장 청정·습윤 조건과 표준 시험 조건을 구분한다. 원문 전체 및 시험실 세부 방법을 확인하지 못한 상태에서 표준 적합 시험을 수행했다고 표시하지 않는다. https://www.iso.org/standard/88488.html ; https://www.iso.org/standard/88544.html

### 3.2 제품별 수치 비교(측정 조건이 불명확한 경우 명시)

| 제조사/제품·문서 연도 | 공개 사양 | 실제 수치의 대상·조건 | 보류사항 | 원문 |
|---|---|---|---|---|
| FlexLink X85 Pallet system, 2021, pp.196/198/210 | 부싱 없는 B/BR 팔레트 일반 스토퍼 ±1 mm, 위치결정 부싱 사용 시 ±0.1 mm; 팔레트 탑재 최대 10 kg, 제품+지그 중심 허용 직사각형 30×80 mm | 기본 locating module XBUL 11은 위치결정 시 약 2 mm 리프트, 최대 수직 하중 500 N(팔레트 및 제품 포함). B/BR은 이 모듈에서 사용 불가 | ±값의 표본 수, 확률 정의, 실제 개별 정지 데이터, 계측기 불확도 not found. 수직 500 N은 이송 최대 탑재질량과 동일한 스펙이 아님 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf |
| mk Versamove standard, 제조사 웹페이지(발행일 not found) | 공압 PE 2045 반복도 ±0.1 mm, 전동 PE 2045 ±0.2 mm; 공압 행정 30 mm, 전동 상승 5 mm | lift-and-locate 모듈의 사양. 별도 스토퍼 허용 하중은 속도·버전에 따름 | 반복도의 시험 조건/분포 not found. 직접 열기 403, 제조사 색인 기반 | https://www.mk-group.com/en/products/conveyor-technology/pallet-systems/versamove/versamove-standard.html |
| Festo/Siemens MCS + FlexLink X85P, 가이드 p.29, 발행일 not found | 1/2 자석판: 캐리어 1.3/2.1 kg, 권장 최대 payload 10/15 kg, 추진력 91/182 N, 최대 4 m/s 및 30 m/s²; 한 캐리어 반복도 ±0.02 mm, 여러 캐리어 ±0.1 mm | 리니어 모터 제어 구간; 권장 payload는 가이드 수명 관련. RFID 보상 별도 조건 | 최대값 동시 달성 아님. 1/여러 캐리어의 차이를 동일 분포로 취급 금지. 개별 반복 원시값 not found | https://media.festo.com/media/3303_documentation.pdf |
| Beckhoff XTS AT20xx system data (AT2025 페이지), 발행일 not found | 4 m/s, 10g, payload 15 kg; 직선 모듈 내 절대 정확도 <±0.25 mm, 단방향 정지 반복도 <±0.01 mm, 1.5 m/s 동작 위치 정확도 <±0.15 mm; cycle time 250 µs | 모듈 내부 위치 정확도 및 단방향 정지 정의, 제품 시스템 사양. 250 µs는 제어의 주기이며 생산물 인계 사이클 아님. 직선 연속력 30/45/75 N 및 피크 100/130/210 N(모버 유형별) | 하중·속도·가속도 최대 동시값 아님, 모듈 경계·제어 설정·부하의 영향 있음. 전체 기계/지그 좌표의 보증으로 전용 금지 | https://www.beckhoff.com/ko-kr/products/motion/xts-linear-product-transport/at2xxx-ath2xxx-xts-motor-modules/at2025.html ; https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html |
| B&R ACOPOStrak, 제품페이지; 2025-11-25 M2M 공지 | 최대 4 m/s; positioning accuracy ±50–150 µm, dynamic force 85–170 N | 개별 셔틀 장주기 리니어 모터, 제품군 사양. M2M 업그레이드의 고부하 및 편심 부하 개선 설명 | 각 값의 시험 프로파일/분모/원시 정지값 not found; 자유 팔레트 속도 및 정지 오차로 전용 금지 | https://www.br-automation.com/en/products/mechatronic-systems/acopostrak/ ; https://www.br-automation.com/en-gb/about-us/press-room/br-advances-acopostrak-technology-for-increased-load-and-higher-precision-25-11-2025/ |
| Interroll Pallet Drive DP 0080/0089, User Manual v1.3, 2024-01, p.27 | 정격 속도 ±10% 편차 가능 | 명판의 계산 속도는 드럼 지름, 전부하, 정격 전압·주파수 조건. 정확한 속도를 위해 인버터/엔코더가 필요할 수 있음 | 그 편차를 모든 Interroll 또는 모든 인버터에 적용 금지; 통계분포·부하별 실제 반복값 not found | https://shop.interroll.com/medias/EN-Pallet-Drive-Druck-V1.3.pdf?context=bWFzdGVyfHBkZlNhbGVzQ29uZGl0aW9ufDE4MzU3NDF8YXBwbGljYXRpb24vcGRmfGg2Mi9oZDQvODk5MzQyNTMyNjExMC9FTiAtIFBhbGxldCBEcml2ZV9EcnVja19WMS4zLnBkZnxhYTU2YzNhOWRiZGQxMDNiOTEwMGJkNTllNGQ5NGRlYWRlZGE5ODJhODQzNDA1NWEyOThhMGFjOTI0ZmNkOTAz |
| Interroll EC5000 Ø60, 정상 온도 모델, 제품페이지 | 50 W, 24/48 VDC, 1100 N 최대 하중 용량, 0–40°C | 구동 롤러 제품의 하중 용량/전력/환경 사양 | 1100 N을 수평 추진력이나 전체 구간의 적재 하중으로 사용 금지. 실제 제동 램프·토크-속도 조건 별도 | https://www.interroll.com/products/rollerdrive/ec5000-0-to-40c |
| Interroll DriveControl 2248, 제품페이지 | 8-way DIP 설정에 가속/제동 램프 항목, 20/35/50 W, 0–40°C | 아날로그 인터페이스용 외부 신호 제어, 제조사는 start/stop이 없는 응용 예를 제시 | 정확한 램프 표는 제조사 원문에서 이번에 확보하지 못했으므로 not found. 이 제품이 모든 ZPA 제어를 담당한다고 보지 않음 | https://www.interroll.com/products/controls/drivecontrol-2248 |
| SICK WTB4FA-22811120ZZZ, 2026-04-07 p.3 | 센서 응답 ≤500 µs, 응답시간 반복도 150 µs | 저항 부하 출력 및 명시된 모드 | 실제 대상 색·반사율·센서 설치·시스템 지연과 위치오차는 별도 | https://www.sick.com/media/pdf/4/64/564/dataSheet_WTB4FA-22811120ZZZ_1144101_en.pdf |

실무의 중요한 차이: 카탈로그의 accuracy, repeatability, payload, cycle time, max load, positioning time 등은 용어만 보고 통합할 수 없다. 예를 들어 Beckhoff는 단방향 정지 반복도를 3σ로 설명하나, FlexLink의 ±1 mm와 ±0.1 mm 사양에는 같은 확률 정의가 확인되지 않는다. Beckhoff의 기술 용어 페이지는 99.74%라고 적고 있다. 정확한 Gaussian ±3σ의 이론적 포괄률은 약 99.73%이므로 둘을 엄밀한 동일 수치로 취급하지 않고, 정규성도 실제 검정/분포 확인 없이 가정하지 않는다. https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html ; https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf

### 3.3 제조사 현장 응용 사례: 명목 사이클과 물체 이동시간은 다르다

mk Technology Group, Solutions for positioning & transfer, 사례 006: 자동 가공 셀의 생산 버퍼, 10 kg/WT(지그 및 제품 포함), 400×400 mm 캐리어, 리프트 두 대와 위치결정 모듈·정지 모듈 포함, 스테이션 변경당 약 12 s, 공압 공급 6 bar, 건조·비마모 환경(습도 <60%, +5~40°C)을 제시한다. 같은 페이지의 용접 후 이송 응용은 6 kg/WT, 약 0.8 min 사이클, 약 300°C 공작물(용접 후), 시스템 환경 +5~40°C를 명시한다. 이 값은 제조사 응용 설명이며 별도의 제3자 반복 실험이 아니다. 두 사례 모두 실제 직선 단일 구간의 거리/가속도/정지오차 원시값 not found. 직접 열기 403이므로 제조사 색인에 표시된 사례만 인용한다. https://www.mk-group.com/en/solutions/solutions-for-positioning-transfer.html

12 s/station change와 0.8 min/cycle=48 s/cycle는 분모 자체가 다르며 비교할 수 없다. 전체 설비 길이를 단일 팔레트의 주행거리로 나누거나 12 s에서 실제 감속도를 역추정하지 않는다. 공장 시뮬레이터의 조립/배터리/도포 라인은 실제 설비의 사이클 내 병렬 작업, 대기, 인덱싱 시간을 따로 표시하고, 측정할 수 없는 구성 요소는 미확보로 남긴다. 이는 위 사례에 대한 해석 및 모델 설계 제안이다.

Festo MCS 가이드 pp.10–13은 조립 자동화, 배터리 생산 및 포장 응용을 소개하며, p.29는 일반 X85P 구간과 리니어 모터의 조합을 보여준다. 이는 이동 시간 최적화와 스테이션 위치 정밀도가 필요한 구간에만 고성능 운반 시스템을 배치할 수 있다는 구성 사례이다. 처리량 향상 수치를 실제 공장 시뮬레이션 결과로 복사하지 않는다. https://media.festo.com/media/3303_documentation.pdf

### 3.4 운전창 및 모델 중단 조건

| 상태/범위 | 모델 실패 가능성 및 검사 | 현장 조치(제안) | 근거 |
|---|---|---|---|
| 명령 최대속도·가속도·payload·추력의 동시 사용 | 힘/열 제한 위반, 실제 가속도 저하 | 힘/관성/피크/연속력 검사, 실패 조건 노출 | https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; https://media.festo.com/media/3303_documentation.pdf |
| 팔레트 중심 편심, 들뜸, 가이드 측면 접촉 | 단일 수직력과 한 방향 슬립 가정 실패 | 적재 중심 및 높이/설치/가이드 검사, 필요한 경우 다접촉 모델 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf |
| 액체·윤활유·분진·마모·온도 변동 | 동일 마찰 계수 외삽 위험 | 환경/시편 조건별 계수표; 새 조건에서 독립 시험 | https://www.iso.org/standard/88544.html ; https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf |
| 벨트 탄성, 백래시, 모듈 사이 오프셋, 구조 공진 | 이상 강체 운동학과 정적 위치 오차 표가 동적 궤적을 설명하지 못할 수 있음 | 외부 좌표와 동적 추종 시험, 필요시 2질량/탄성 모델이나 측정 전달함수 | https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html ; https://www.isw.uni-stuttgart.de/en/research/drive-control/MPC-for-RPD/ |
| 여러 팔레트 연속 벨트 위 축적 | 단일 팔레트 추진력·에너지 가정 실패 | 축적 질량 밀도/추진력, ZPA 센서 상태, 스토퍼 용량 검사 | https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf ; https://www.automatedconveyors.com/catalog/products/model-190zpa.html |
| 안전 정지, 역방향 급전환, 고장·막힘 | 정상 정지 프로파일 적용 불가 | 별도 이벤트·안전 로직·고장 상태 및 실제 비상정지 검수 | https://webstore.iec.ch/en/publication/26037 ; https://www.dinmedia.de/en/standard/din-en-619/346676707?indexName=prod_dinmedia_products |
| 위치결정용 부싱, 스토퍼, 클램프 미장착/오동작 | locate 오차 스펙 적용 불가 | 위치결정 상태를 출력과 별도 검증 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf |

각 행의 보편 경계 수치, 위험 확률, 실제 적용 범위를 넘어선 오차 크기는 not found. 제품의 정격, 독립 계수의 시험 범위, 모델이 검증된 범위라는 세 가지 경계를 서로 다른 필드로 관리한다.

## 4. 현장 제어와 학술 축약식의 차이: 무엇을 구현할 것인가

이 장은 정지 이벤트를 수학식으로 바꾸는 방법과 벤더 구현 사이의 차이에 집중한다.

### 4.1 위치 피드백의 종류와 '정확도'

Rockwell FactoryTalk Design Studio의 축 Status view는 실제 위치/명령 위치, 실제 속도/명령 속도를 구분하며 실제 위치가 순환 갱신된 타임스탬프 피드백에 기초한다고 설명한다. Beckhoff XTS의 Encoder Parameters는 위치·속도 observer 설정 및 실제 엔코더 대신 simulation feedback을 사용할 수 있는 모드를 명시한다. 따라서 로그의 actual_position 태그가 실제 물체의 외부 계측인지, 모터 환산인지, 모의 피드백인지 확인한다. https://www.rockwellautomation.com/en-hu/docs/factorytalk-design-studio/current/contents-ditamap/using-the-software/motion/axis_configuration/status_view.html ; https://infosys.beckhoff.com/content/1033/xts_soft_drive/3483143947.html

정적 위치 보정과 동적 추종의 관계를 나타내기 위한 가장 단순한 외부 좌표 모델(제안):

$$
x_p(t)=x_m(t)+b(x_m,m_p,T,\mathrm{dir})+\delta_{\mathrm{dyn}}(t),
$$
$$
\tau_f \dot\delta_{\mathrm{dyn}}+\delta_{\mathrm{dyn}}=-k_v v_{\mathrm{ref}}-k_a a_{\mathrm{ref}}.
$$

$x_m$은 구동계 좌표(m), $b$는 위치·하중·온도·접근 방향에 의존하는 정적 보정량(m), $\delta_{\mathrm{dyn}}$는 동적 위치차(m), $\tau_f$는 시정수(s), $k_v$ 단위 s, $k_a$ 단위 s². 이는 현장 장치의 정적 오차와 속도·가속도 의존 오차를 분리해 식별할 수 있도록 만든 후보식이지 벤더의 제어식 또는 검증된 보편 모델이 아니다. $b,k_v,k_a,\tau_f$의 대상 팔레트 공개 범위는 not found. 외부 위치와 명령 이력으로 별도 적합하고 held-out에서 통과하지 못하면 기각한다. 근거가 되는 현장 정밀도의 구분 및 산업 부품 시험대: https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html ; https://doi.org/10.1109/ICIT64854.2026.11491561

### 4.2 위치결정 사양을 오차 분포로 만드는 문제

단방향 반복 실측 $e_j=x_j-x^*$, $j=1,\ldots,n$에 대해

$$
\bar e=\frac{1}{n}\sum_{j=1}^n e_j,\qquad
s_e=\sqrt{\frac{\sum_j(e_j-\bar e)^2}{n-1}}.
$$

단위 mm, $n$은 같은 조건에서 유효한 반복 측정 횟수. 평균 오차는 목표와의 편차, 산포는 반복성이다. $n=1$이면 산포 미정. 양방향은 접근 방향별 평균과 산포를 따로 보고한다. Beckhoff의 반복도 정의는 참고할 수 있으나 다른 회사의 ± 사양이 3σ라고 가정하지 않는다. 정규분포를 사용하려면 실제 반복 시험에서 근거를 확인하며 바이어스와 장비 간 변동을 독립적으로 모델링한다. https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html ; https://doi.org/10.59161/JCGM100-2008E

계측·모델 파라미터 불확도의 일반적인 1차 전파식(도출):

$$
u_y^2\approx \mathbf{J}\,\boldsymbol\Sigma\,\mathbf{J}^{\mathsf T},
\quad \mathbf{J}=\frac{\partial f}{\partial\boldsymbol\theta}.
$$

$y$는 예측 시간 또는 위치, $\boldsymbol\theta$는 입력 및 계수 벡터, $\boldsymbol\Sigma$는 그 공분산 행렬. 표준불확도의 단위는 $y$와 같다. 상관을 무시할 수 있을 때 정지 위치식에 대해

$$
u_x^2\approx u_{x_{\mathrm{trig}}}^2+v^2 u_\tau^2+
(\tau+v/D_p)^2u_v^2+
(v^2/(2D_p^2))^2u_{D_p}^2.
$$

측정 양자화만 따로 균일분포로 가정하면 $u_q=q/\sqrt{12}$이다. 정확도 등급·해상도·확장불확도·동적 추종의 산포를 서로 대입하지 않는다. GUM의 불확도 전파 및 상관 개념에 근거한다. https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/web/guest/publications/guides

### 4.3 현장 구현에서 실제 필요한 상태

다음 상태 계약을 제안한다. 이는 실물에서 기능 모듈과 센서·구동기의 구분이 존재한다는 자료에 기초한 구현 설계이며 기존 엔진 파일 수정은 하지 않았다.

~~~yaml
model: straight_pallet_transfer
evidence_level: catalog_bounded_unvalidated
mode: FRICTION_ZONE | CONTINUOUS_BELT_STOP | STOP_AND_LOCATE | POSITIVE_DRIVE | DIRECT_MOVER
asset:
  equipment_model: required
  drive_model: required
  firmware_recipe_version: required
  pallet_id_fixture_id: required
  contact_pair_id: required
  nominal_geometry: required
  measured_reference_geometry: required
calibration:
  effective_mass_kg: measured_or_derived
  pallet_mass_kg: measured
  force_limit_map: vendor_or_measured
  friction_static_dynamic: independently_measured_or_null
  velocity_conversion: calibrated
  sensor_resolution_m_per_count: measured
  sensor_latency_and_jitter_s: measured
  encoder_feedback_mode: real_or_simulated
  external_position_uncertainty_m: calibrated
  stop_locator_dwell_s: measured_or_null
  parameter_conditions_and_source_urls: required
dynamic_state:
  drive_position_m: dynamic
  drive_velocity_m_s: dynamic
  pallet_position_m: dynamic
  pallet_velocity_m_s: dynamic
  motion_phase: dynamic
  contact_mode: stick_or_slip
  controller_state: dynamic
  trigger_timestamp_s: dynamic
  locator_state: dynamic
  accumulated_slip_m: dynamic
  accumulated_electric_energy_J: dynamic
  accumulated_air_normal_volume_m3: dynamic
outputs:
  time_motion_s: predicted
  time_service_s: predicted
  signed_stop_error_mm: predicted
  located_error_mm: predicted_or_not_applicable
  overshoot_mm: predicted
  ready_for_handoff: boolean
  failed_or_timeout: boolean
  outside_rating: boolean
  outside_calibration: boolean
  independent_validation: pending_or_pass_or_fail
~~~

구현 근거: https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf ; https://infosys.beckhoff.com/content/1033/xts_soft_drive/3483143947.html ; https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html

## 5. (d) 공개 데이터: 현장 재생 가능 여부와 원자료 위치

### 5.1 신규로 확보한 공개 기술자료의 데이터 지도

| ID | 저자/기관, 연도, 출판처·자료 | 원자료 위치 / 내용 | 계측 불확도·제약 | 채택 범위 |
|---|---|---|---|---|
| P-D1 | Festo/Siemens, Multi-Carrier-System MCS, 벤더 응용 가이드, 정확한 판 날짜 not found | https://media.festo.com/media/3303_documentation.pdf p.29, Achievable positioning times on the MCS section. 1개 자석판, 최대 동적 응답, payload 0/1/3/5/10 kg, 거리 축 0~1200 mm의 가이드 곡선. 다른 조합에도 유사 도표 | 실제 원시 포인트 표/명령 가감속 이력/계측기 교정 불확도/반복 횟수 not found. PDF 이미지 확인 실패로 곡선의 점별 수치는 인용하지 않음 | 장치 구성 및 거리·부하 의존 시간의 존재 확인; 독립 검증 아님 |
| P-D2 | FlexLink, 2021, X85 Pallet system 기술 카탈로그 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf p.198 Pallet specifications 및 p.210 Basic locating module. 일반 정지 ±1 mm/부싱 ±0.1 mm 등 사양표 | 반복 정지별 실제 좌표, 입력 이력, 계측 불확도 not found | 모드 분류 및 해당 제품 명목 검수 목표의 참고 |
| P-D3 | mk Technology Group, Solutions for positioning & transfer, 발행일 not found | https://www.mk-group.com/en/solutions/solutions-for-positioning-transfer.html 사례 006 및 관련 용접 후 운반 사례, 약 12 s/station change·약 0.8 min/cycle | 구간별 시간과 원시 엔코더/반복 위치 not found. 웹 색인만 확인 | 현장 사이클 분모와 모듈 경계 참고 |
| P-D4 | Leipe, V.; Steinle, L.; Krause, P.; Lechler, A.; Verl, A., 2026, IEEE International Conference on Industrial Technology (ICIT), Monterrey, Model Predictive Position Control for Electrically Preloaded Rack-and-Pinion Drives | 공개 데이터 카탈로그 https://doi.org/10.18419/DARUS-5687 ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-5687 ; data_Fig4/5(주파수 응답), data_Fig6(제어 비교), data_Fig7.xlsx(외란 거동). 메타데이터: time [s], desired_pos [m], table_pos [m], e_x_* [m], F_z [N], sampling frequency 2000 Hz | 실제 데이터 파일 내부 미열람, 원자료 직접 열기 캐시 오류; 외부 선형 측정계 모델은 기록됐지만 교정 증명/전체 불확도 not found. 팔레트-벨트 마찰과는 다른 구동 구조 | 직접 구동/서보 하위 모델 재생 후보, 대상 자유 팔레트 검증 아님 |
| P-D5 | Lukas Steinle 등, University of Stuttgart, 2025년 공개 카탈로그(정확한 일자/학술지 서지 not found), Compensation of the Transmission Errors in Electrically Preloaded Rack-and-Pinion Drives 복제자료 | https://doi.org/10.18419/DARUS-5160 ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-5160 ; Fig.6 무부하 경로 오차, Fig.10 외부 하중 검증 운동, Fig.11 속도 50/75/100 mm/s 및 외력별 비교 CSV 설명 | 파일 내부·개별 정지값 및 불확도 not found. 산업용 랙/피니언 시험대 | 부하와 전달 탄성의 시험 설계 참고; 독립 팔레트 데이터로 승격 금지 |
| P-D6 | Beckhoff, TwinCAT Scope View, 온라인 매뉴얼, 발행일 not found | https://infosys.beckhoff.com/content/1033/te13xx_tc3_scopeview/6191512715.html ; 메뉴 Scope > Export, 채널·구간 선택, CSV 등 출력 지원 | 도구 사용법이지 공개 실험값이 아님 | 우리 현장 로그 형식 및 재생 시험의 구현 근거 |

P-D4의 공식 논문 서지 및 산업 기술 연구 배경: https://doi.org/10.1109/ICIT64854.2026.11491561 ; https://www.isw.uni-stuttgart.de/en/research/drive-control/MPC-for-RPD/ . DaRUS 카탈로그의 산업 부품 시험대 설명에는 Siemens Sinamics S120, Speedgoat 실시간 취득 시스템, Schneeberger MR 35-A3-4000-A-20-20-G1-V2 선형 측정계 등이 포함된다. 정확한 계측기 교정·위치 불확도 수치는 not found. 따라서 2000 Hz=0.5 ms 샘플링만으로 위치 정확도까지 알 수 없다.

P-D4 논문의 Stuttgart 연구 포털 초록에 따르면 서로 다른 차수의 MPC 모델을 시험대에서 비교했고, 경우에 따라 대역폭 최대 61.1% 증가 또는 추종 오차 최대 50.1% 감소가 보고되었다. 이는 특정 랙-피니언 장치의 제어기 비교이며, 최고 차수 모델이 항상 최선은 아니었다고 보고한다. 자유 팔레트의 슬립 계수나 사이클 절감률이 아니다. https://fis.uni-stuttgart.de/converis/portal/detail/Publication/55996102%3Bjsessionid%3DBqCy1aXCJYrY_lwl8LHwOYkA3G2bFnq6jipbxLxJ.fis-app-prod?lang=en_US ; https://doi.org/10.1109/ICIT64854.2026.11491561

### 5.2 기존 보고서 데이터와 이번 발견의 관계

기존 조사에 이미 포함된 Nedeljkovic, Lesi, Jakovljevic, Pajic(2022, Zenodo)의 2D 위치제어 엔코더 데이터는 명령 및 실제 엔코더 이력을 포함하나 자유 팔레트의 외부 실제 좌표 및 반복 정지 검수 데이터는 아니다. 이번에는 중복 재분석하지 않고 추적 참조만 남긴다. https://zenodo.org/records/6399688

기존에 제외된 두 자료 역시 확인하였다. Haber 등(2026, Zenodo), GAMHE 5.0 conveyor dataset은 2027-04-07 공개 예정인 embargo 자료이며 메타데이터상 1초 집계 특징으로 원시 신호가 포함되지 않는다. Villoria-Ugidos 등(2026, Zenodo)의 ISO 230-2 기반 볼스크루 자료는 독립 홀드아웃 측정 설계가 있지만 현재 embargo이며 자유 팔레트와 다른 설비이다. 실제 원자료에 접근하지 않고 검증 성공이라고 주장하지 않는다. https://zenodo.org/records/23320044 ; https://zenodo.org/records/22768583

### 5.3 자료 충분성 판정

| 요구 | 이번 실무 조사에서 충족 여부 |
|---|---|
| 실제 팔레트 제품별 적재 및 위치결정 사양 | 확인(벤더) |
| 부하별 위치결정 시간 곡선 | 확인(벤더 가이드, Festo p.29); 점별 원시표 not found |
| 직접 구동 시험대의 시간·명령·위치 시계열 데이터 위치 | 확인(데이터 카탈로그, 파일 내부 검증 미수행) |
| 특정 자유 팔레트의 모터 엔코더 및 외부 실제 물체 동시 궤적 | not found |
| 동일 장치 반복 정지 좌표 각각 및 입력 설정·측정 불확도 | not found |
| 마찰 시험 원시 힘 이력 및 동일 팔레트 이송 검증의 짝 | not found |
| 실제 산업 현장 전체 공개 FAT/SAT 판정표 및 기준 | not found |
| 본 연구의 실제 held-out 채점 결과 | not found |

이 때문에 공개 카탈로그의 숫자를 오차 분포로 생성해 같은 카탈로그 수치에 맞추는 것은 구현 가정 일치만 보여준다. 파일을 구하지 못한 경우 raw table의 개별 행을 창작하지 않는다.

## 6. (e) 현장 인수검사 방식의 홀드아웃 계약

### 6.1 두 가지 검수와 세 가지 독립성

IEC 62381:2024는 발주자·구매자·공급자가 시험 범위, 책임, 검사 항목을 사전에 정하는 FAT/SAT/SIT 프레임을 제시한다. 공정산업 규격의 원래 적용 범위를 존중하되 본 이산 이송 모델에는 프로젝트별 검사 계약으로 차용한다. https://webstore.iec.ch/en/publication/67572

| 검사 | 제안하는 수행처 및 목적 | 판정 |
|---|---|---|
| V0 수치 회귀 | 코드, 삼각/사다리꼴, 미끄럼 전환, 센서 시간/좌표 이벤트, 저장-복원 | 해석값과 동일한 사건·상태(물리 정확도 검증 아님) |
| FAT-model | 개발 시험대 및 벤더 사양의 명시 운전창; 표준화된 마찰 시험·구동기 시험 후 계수 동결 | 계수 식별과 별도 반복 홀드아웃, 모델 편차 |
| SAT-model | 실제 공장에 설치된 길이, 지그, 위치 센서, 장력 및 다운스트림 인계 | 새 팔레트/하중/시간대에서 독립 위치·시간·실패율, 현장 계측 불확도 포함 |
| SIT-model | 실제 전후 스테이션과 구간 점유·차단·축적·인계 로직 연결 | 공작물 손실/중복, 인계 시각, downstream 충돌 등 계약 확인 |

V0/FAT-model/SAT-model/SIT-model은 연구팀의 제안 명칭이다. 독립성의 핵심은 (i) 마찰/구동력은 별도 시험에서 식별, (ii) 홀드아웃의 실제 팔레트 위치 및 결과는 동결된 예측 전에는 보지 않음, (iii) 정지 검수는 컨트롤러 자체의 위치 신호만으로 하지 않음이다. https://www.iso.org/standard/88488.html ; https://doi.org/10.59161/JCGM106-2012 ; https://webstore.iec.ch/en/publication/67572

### 6.2 원시 기록 항목 및 산출물

현장에서는 다음과 같은 최소 파일 묶음을 공급사 또는 생산기술 담당자에게 요구할 것을 제안한다.

~~~text
asset.yaml              장비/센서/펌웨어/기계 설정과 유효운전창
calibration.csv        마찰 시험·구동력·외부 위치계·시간계 교정 및 불확도
commands.csv           run_id,t_s,target_m,cmd_v,cmd_a,cmd_d,cmd_jerk
drive.csv              run_id,t_s,encoder_count,drive_pos_m,drive_vel_m_s,
                       current_A,voltage_V,active_power_W,feedback_mode
external_position.csv  run_id,t_s,pallet_marker_m,measurement_quality
io.csv                 run_id,t_s,tag,value,clock_source
stops.csv              run_id,pallet_id,mass_kg,stop_target_m,actual_stop_m,
                       located_m,t_start,t_decel,t_stop,t_ready,result
prediction.csv         run_id,predicted_x_stop_m,predicted_t_ready_s,
                       prediction_interval,model_sha,calibration_sha
acceptance.md          tolerance,guard_band,denominators,exclusions,frozen_date
~~~

실제 TwinCAT Scope는 CSV 등 내보내기 시 채널과 기록 시간 범위를 지정할 수 있다. Rockwell의 motion status는 명령/실제 위치와 속도를 구분한다. 타임스탬프 및 단위가 다른 두 기록의 정렬 방식을 별도 기록한다. https://infosys.beckhoff.com/content/1033/te13xx_tc3_scopeview/6191512715.html ; https://www.rockwellautomation.com/en-hu/docs/factorytalk-design-studio/current/contents-ditamap/using-the-software/motion/axis_configuration/status_view.html

### 6.3 사전 등록 홀드아웃 H-P1: 센서 제동 자유 팔레트

아래 수치는 **우리 모델의 검수 예시를 위해 설정한 가상 시험 계약**으로 제품 사양이나 실제 측정 데이터가 아니다. 장비의 선정이 되지 않은 상태에서 실물 운전을 지시하거나 안전한 운전창이라고 보증하지 않는다. 실제 시험은 정격 및 안전 검토 후 조정하되 결과를 보기 전에 동결한다. 근거가 되는 장비의 센서·마찰 시험·인수 계약: https://www.sick.com/media/pdf/4/64/564/dataSheet_WTB4FA-22811120ZZZ_1144101_en.pdf ; https://www.iso.org/standard/88488.html ; https://webstore.iec.ch/en/publication/67572

| 항목 | 개발 데이터(예시) | H-P1 홀드아웃(예시) |
|---|---|---|
| 물체/질량 | 총질량 5, 10 kg, 개발용 팔레트 | 신규 ID, 총질량 8 kg |
| 이동 거리 | 0.5, 1.1 m | 0.9 m |
| 명령 속도 | 0.2, 0.4 m/s | 0.30 m/s |
| 가속·감속 | 구동 정격 안에서 두 수준 | +0.60 및 -0.50 m/s²(실제 구동면 목표) |
| 센서 기준 | 별도 에지 및 지연 시험 | x_trig=0.810 m |
| 온습도·표면 | 실제 설비 상태와 독립 마찰 시험 | 동일 명시 운전창, 새로운 반복 시편 |
| 시간 이력 | 실제 구동기 명령 로그 | t=0 승인/출발, 가속 후 정속, 센서 트리거 후 제동, 물체 정지 후 settle |
| 반복 | 독립 마찰·제동 시험 및 여러 부하 조합 | 30회 예시, 순서 및 팔레트 ID 사전 등록 |
| 금지 | 모델 식별 완료 후 계수/코드 해시 고정 | 외부 x_p(t), 반복 정지 및 완료 결과는 예측 전 비공개 |

구체적인 계산 예: 가상 독립 교정에서 실효 지연 $\tau=0.020$ s, 가이드저항 $R_p=1$ N, $\mu_s=0.20$이 이미 확보되었다고 **가정**한다. 해당 계수는 실측치 not found. $m_p=8$ kg이므로 전진 가속에 필요한 접촉력 $8(0.6)+1=5.8$ N, 부착 한계 $0.2(8)(9.81)=15.696$ N. 제동 시 요구 접촉력 $8(-0.5)+1=-3$ N. 다른 외력이나 구동력 제한이 없다는 조건에서는 부착 가능하다. 따라서 이 가상의 교정값에 대한 동결 예측은 아래와 같다.

$$
t_a=0.3/0.6=0.5\ \mathrm{s},\quad
x_a=0.5(0.6)(0.5)^2=0.075\ \mathrm{m},
$$
$$
t_{\mathrm{trig}}=0.5+(0.810-0.075)/0.3=2.95\ \mathrm{s},
\quad t_{\mathrm{decel}}=2.97\ \mathrm{s},
$$
$$
T_{\mathrm{physical\ stop}}=2.97+0.3/0.5=3.57\ \mathrm{s},
$$
$$
\hat x_{\mathrm{stop}}=0.810+0.3(0.020)+0.3^2/(2(0.5))
=0.906\ \mathrm{m},\quad \hat e_{\mathrm{stop}}=+6\ \mathrm{mm}.
$$

가상 안정화 확인 시간이 0.10 s이고 위치 인계 허용이 충족되는 경우, 최단 readiness 시각 후보는 3.67 s이다. 예를 들어 공정 위치 요구가 ±5 mm라면 이 계산의 +6 mm는 오히려 위치 기준을 실패하므로 ready_for_handoff=false이며 3.67 s를 성공 인계시간으로 보고하지 않는다. 모델이 잘 맞는 것과 레시피가 품질 요구를 만족하는 것을 구분하는 중요한 회귀 케이스이다.

대조용으로 동일 속도/감속에서 트리거를 0.804 m로 앞당기는 경우 지연이 동일한 가정 아래 정지 위치는 0.900 m, 물리 정지시간 3.55 s이다. 이 보정은 실제 장비의 측정 지연과 물체 감속을 독립 확보한 후에만 레시피로 검토한다. 이 계산은 §2.5의 해석식으로부터 얻은 것이며 공급사의 시험 결과가 아니다.

홀드아웃 예측 관측량: 동기화된 x_p(t)와 v_p(t), t_trigger, t_decel, T_motion, T_ready 또는 실패 이벤트, 안정 정지 위치, 최고 초과 거리, 별도 위치결정 장비 사용 시 e_loc. 각각 m/mm, m/s, s/ms 단위. 구동면 속도 이력을 실제 입력으로 제공하는 replay 검증과 명령·계수만으로 구동면까지 예측하는 forecast 검증을 구분한다. 실제 홀드아웃 출력 not found; 위 숫자는 기대값 회귀시험이지 실험 통과가 아니다.

### 6.4 별도의 held-out H-P2: 미끄럼 또는 저크 실패를 잡는 시험

가속/감속이 마찰 한계 근처에 있는 조건은 위 H-P1의 부착 조건만으로 검증되지 않는다. 물리 장치에서 무리한 급제동·과부하를 유도하지 말고, 제조사 승인 운전창 안에서 안전하게 재현 가능한 부하/표면 조건에 한해 상대 속도를 관측한다. 개발 데이터에서 미리 $\mu_s,\mu_k$를 독립 시험하고 다음 실제 조건의 입력 명령을 동결한다.

- 개발은 접촉쌍별 견인 및 표면속도 시험, 감속 지연 시험.
- 홀드아웃은 개발에서 쓰지 않은 하중·속도·거리 조합 및 별도 팔레트 ID; 안전한 범위에서 마찰 한계에 가까운 조건과 짧은 삼각형 이동 조건을 포함.
- 예측은 실제 물체 정지시간, 정지위치 및 슬립거리, 미끄럼 여부/부착 회복 시각.
- 실측은 구동면과 팔레트 동시 외부 계측, 모든 시도/실패, 교정 불확도.
- 독립 시험에 적합한 대상 장비의 하중/마찰/가감속 운전창, 실측 입력 이력 및 결과: not found.

설계 근거: https://www.iso.org/standard/88488.html ; https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; https://www.dinmedia.de/en/standard/din-en-619/346676707?indexName=prod_dinmedia_products

### 6.5 공개 자료 홀드아웃 H-P3: 직접 구동 보조모델(재생 계획)

DaRUS-5687의 data_Fig6(명령 및 제어 비교)과 data_Fig7(외란 비교)는 산업 부품을 이용한 랙-피니언 장치 하위모델의 후보이다. 실제 파일을 아직 열지 못했으므로 샘플별 시각·입력값·제어기별 열의 실제 배치와 일치하는지 먼저 검사해야 한다. 레코드 메타데이터만 확인되었으며 아래는 사전 검증 계획이다. https://doi.org/10.18419/DARUS-5687 ; https://doi.org/10.1109/ICIT64854.2026.11491561

1. data_Fig4/5 주파수 응답과 별도의 개발 프로파일로 하위모델을 식별한다. Fig.6 또는 Fig.7의 held-out 출력 열은 개발에서 제외한다. 서로 같은 시험의 가공 결과인지 파일과 메타데이터로 확인하여 누출을 방지한다.
2. Fig.6의 desired_pos(t)[m], time[s], 기록된 제어 모드를 입력으로 동결한다. 메타데이터의 2000 Hz가 실제 파일에 유지되는지 확인한다. Fig.7에서 외란 F_z(t)[N]가 필요한 모델은 그 외란 이력을 입력으로 제공한다.
3. 비교 출력은 독립 선형 계측 위치 table_pos(t) 및 추종오차(m, 보고 mm/µm). 정지 구간과 안정화 정의 및 대응 입력 이력의 유무를 확인하고, 없으면 정지 정확도 검증으로 사용하지 않는다.
4. 계측기 불확도 및 의사결정 요구 위치/시간 허용차를 확보하기 전에는 성공 판정 not found. 파일 내부 입력 이력과 정량 예측값 not found. 이 장치는 마찰 이송 팔레트가 아니므로 H-P1/H-P2를 대체하지 않는다.

### 6.6 오류 지표 및 결과를 보지 않고 허용오차 결정

모델 잔차와 실제 생산 품질 오차를 분리한다. 실제 정지 편차 $e_j=x_{\mathrm{obs},j}-x^*$, 모델 정지 예측 $\hat e_j=\hat x_j-x^*$, 위치 잔차 $r_{x,j}=\hat e_j-e_j$, 시간 잔차 $r_{T,j}=\hat T_j-T_j$. $n$은 유효한 짝의 수이다.

$$
\mathrm{Bias}_x=\frac1n\sum_j r_{x,j},\quad
\mathrm{MAE}_x=\frac1n\sum_j|r_{x,j}|,\quad
\mathrm{RMSE}_x=\sqrt{\frac1n\sum_j r_{x,j}^2}.
$$

위치의 단위 mm. 시간에도 같은 식을 적용하여 ms 또는 s를 사용한다. 실제 완료 시간이 양수일 경우 상대 시간 MAE의 개별 항은 $100|r_{T,j}|/T_j$ (%). 중단/실패는 별도 분모 $N_{\mathrm{start}}$에 포함하고, 완성된 시험만으로 평균을 계산했음을 표시한다. 모델 오차가 작아도 실제 공정오차가 크다면 올바르게 실패를 예측한 것일 수 있다. 이는 지표의 정의와 §6.3 예제의 직접 결과이다.

다음 공정의 기계적 수용 범위(예: 지그·핀의 허용 접근 오차), 설비 계약의 시간 범위와 시뮬레이터의 정책 비교에서 필요한 시간 분해능을 생산기술/품질 담당자가 먼저 확정한다. 모델 오차 예산과 실물 공정 사양을 분리한다. JCGM 106:2012는 측정 불확도와 적합성 판정의 관계를 다루므로 결과를 보기 전 위험과 합격 규칙을 고정하는 지침으로 사용한다. https://doi.org/10.59161/JCGM106-2012

사전 판정 예시(프로젝트 제안값, 실물 기준 not found):

| 기준 | 미리 합의할 예시 | 해석 |
|---|---|---|
| 공정 요구 | 실제 정지/인계 위치 ±5 mm | 이송 장치 자체의 성능 판단. locate 사용 시 어느 좌표인지 명시 |
| 모델 위치 잔차 허용 | 2 mm | 공정 허용과 별개로 예측 오차에 배분한 값 |
| 모델 시간 잔차 허용 | 0.05 s | 정책에서 0.20 s 정도의 차이를 구별한다는 가상 사용 목적 |
| 계측 확장불확도 예산 | 위치 0.4 mm, 시간 0.005 s | 실제 교정 결과가 이보다 나쁘면 계측 계획 변경. 제조사 사양이 아님 |
| 개별 가드밴드 | abs(r_x)+U_x ≤2 mm, abs(r_T)+U_T ≤0.05 s | 위치 잔차 절대값 ≤1.6 mm, 시간 ≤0.045 s에 해당(가정 내) |
| 실패/시간초과 | 시작 횟수 전체에서 별도 표시; 실패 예측의 일치 여부도 검증 | 완료된 케이스의 평균만으로 합격 처리 금지 |
| 반복 횟수 | 예시 30회; 목표 신뢰수준과 허용 실패율이 있으면 사전 표본수 재설계 | 정규성 및 독립성 확인, 필요한 조건별 분리 |

이 예시의 가드밴드는 위험을 보수적으로 관리하는 선택이며 JCGM에서 해당 숫자를 강제하는 것은 아니다. $U_x,U_T$가 측정 불확도 외에 예측 입력 불확도를 포함해야 하는지는 사용 목적에 따라 정한다. 모델 예측과 실제 관측 간 공통 교정 오차가 있으면 공분산을 고려한다. GUM과 JCGM 106을 참조한다. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012

예시 30회 전부 성공하더라도 독립·동일 베르누이 조건 하에서 실패확률의 단측 95% 상한은 $1-0.05^{1/30}\approx0.095$ (9.5%)이다. 이는 이항모형에서 $(1-p)^n=0.05$를 풀어 얻은 계산이다. 따라서 0회 실패를 100% 모집단 성공으로 해석하지 않고 실제 목표 실패율에 따라 반복 수를 정한다. 조건과 시편의 독립성도 기록한다.

## 7. 공통 물리 엔진에 연결하는 방법 및 성숙도

1. 공정 프로파일 선택: 자유 마찰, 연속 스토퍼, lift-and-locate, 직접 연결 축, 독립 리니어 모터를 하나의 공통 상태 스키마 아래 별도 어댑터로 등록한다. CAD/STEP의 좌표와 실측 기준점은 구별한다. https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf ; https://media.festo.com/media/3303_documentation.pdf
2. 구동·물체·계측 각각에 상태 소유자를 두고 속도-가속-토크 한계와 마찰 시험 자료의 provenance, 펌웨어 및 적재 조합을 저장한다. https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; https://www.iso.org/standard/88488.html
3. 이산 제조 틱 내부에서 가속도/속도 변경, 센서 통과, 실제 감속 시작, 정지, 스토퍼 접촉, 인계 완료 시각을 세부 사건으로 계산한다. 예를 들어 v=0.3 m/s에서 10 ms의 이벤트 반올림은 거리 3 mm에 해당한다(가상 산술 예). 물리 이벤트를 큰 틱 끝에 강제하면 검수 허용치와 충돌할 수 있다. 계측과 별개로 이벤트 적분 수렴 시험 및 저장-복원 회귀 시험을 수행한다. https://infosys.beckhoff.com/content/1033/te13xx_tc3_scopeview/6191512715.html ; https://www.sick.com/media/pdf/4/64/564/dataSheet_WTB4FA-22811120ZZZ_1144101_en.pdf
4. 출발·정지·locate·인계 이벤트를 공장 흐름에 연결하되 안전 인터록을 별개로 유지한다. 대기/차단을 단일 이송 운동학에 숨기지 않는다. https://www.automatedconveyors.com/catalog/products/model-190zpa.html ; https://webstore.iec.ch/en/publication/26037
5. 계수 또는 검증 결과가 없는 경우 모델을 catalog_bounded_unvalidated 또는 scenario_only로 표시한다. 정지 위치 분포, 실측 cycle time, 미끄럼 모델이 검증됐다고 표시하지 않는다. https://webstore.iec.ch/en/publication/67572 ; https://doi.org/10.59161/JCGM106-2012

권고하는 개발 우선순위는 첫째 현장 입력·상태·측정 계약, 둘째 힘 제한 운동학, 셋째 슬립·지연 및 위치결정 모듈의 독립 식별, 넷째 설치 후 사전 등록 검수이다. 외부 모델 결합(FMI 등)은 이들 상태 소유와 신뢰 구간이 분명할 때 선택하고, 벤더의 closed-loop 사양을 별도의 실제 위치 측정 없이 물리 정확도 검증으로 취급하지 않는다.

## 8. 판정, 조사 한계 및 실무-학술 간 차이

**확립:** 정의된 조건에서의 운동학과 힘·에너지 균형, ISO 21182의 정·동마찰 시험 범위, 계측 불확도 및 적합성 평가의 절차적 원칙. https://www.iso.org/standard/88488.html ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012

**일반 실무를 뒷받침하는 구체 사례:** 벤더의 모터 선정은 토크·관성·정격·RMS를 고려하고, 반송 설비가 낮은 정밀도의 일반 운반과 높은 정밀도의 위치결정 모듈을 구분한다. 장치별 허용값은 다양하다. https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf ; https://media.festo.com/media/3303_documentation.pdf

**검증되지 않은 일반화:** 모든 접촉 재질에 하나의 마찰계수, 모든 제품에 하나의 정지편차 분포, 3σ 반복도를 모든 벤더 ± 사양에 부여, 정격 속도·가속도·부하의 동시 달성, 엔코더 해상도를 실제 팔레트 정밀도로 전용, 전체 생산 사이클을 직선 주행시간으로 환산. 그러한 보편적 관계의 실증자료는 not found. 장치 사양과 조건의 차이에 대한 근거: https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html ; https://www.heidenhain.com/product-details/sealed-linear-encoders/760916-22 ; https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf

논쟁적이라는 표시는 확립된 물리 법칙 자체를 부정하는 것이 아니라 위 전용과 일반화가 근거 없이 이루어지는 것을 경계한다는 뜻이다. 대상 자유 팔레트의 직접 비교로 학계의 반대 결론이 확립됐다는 자료도 not found. 가장 큰 학술-실무 간극은 장비의 성능을 말하는 벤더 자료와, 독립 측정에서 계수 및 출력 오차를 재현할 수 있는 원시자료 사이의 차이다. 공개 수치로 운전창과 구조는 정할 수 있지만 아직 전체 모델의 실측 정지오차를 합격 판정할 수 없다.

조사 한계: 기존 일반판을 읽고 신규 표준·벤더 및 응용자료를 우선했으나 일부 기존 출처를 비교·물리식 연결에 재사용하였다. 유료 표준 원문 전체 미확보, PDF 이미지 캐시 오류, mk 직접 페이지 403, DaRUS 상세 페이지 캐시 오류 및 원시 파일 미다운로드. 원시 계측값과 표/그림을 실제 숫자로 대조하거나 현장 실험을 실행하지 않았다. 신규 홀드아웃 허용치·가상 계수는 사용자 미지정 상태에서 비교를 위해 제안한 수치이며 실제 제조사 보증과 프로젝트의 공식 합격 기준이 아니다. 그러므로 채택 의견은 **모델 구조 및 시험계약 채택 권고, 독립 실측 정지 예측 정확도는 보류**이다.

## 9. 최종 대응표 — 현장 실무·표준·벤더 관점이 우리 사례에서 바꾸는 것

| ID | 이번 시각으로 바뀌는 설계/판정 | 출처 URL |
|---|---|---|
| M118-P01 | ISO 21182:2025 기반 독립 정·동마찰 시험 및 실제 상대재·환경 등록; 구판 및 시험범위를 확인 | https://www.iso.org/standard/88488.html ; https://www.iso.org/standard/88544.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A21182%3Adis%3Aed-3%3Av1%3Aen |
| M118-P02 | 단순 운반 정지와 위치결정 모듈을 분리하고 실제 인계 좌표를 출력 | https://www.flexlink.com/sites/flexlink/files/imported_tech_docs/14171004710991850156_3X85PAL.pdf ; https://www.mk-group.com/en/products/conveyor-technology/pallet-systems/versamove/versamove-standard.html |
| M118-P03 | 정격 최대값을 동시에 적용하지 않고 질량·힘·토크·피크/연속력으로 가속도를 제한 | https://media.festo.com/media/3303_documentation.pdf ; https://www.orientalmotor.com/motor-sizing/beltConveyor-sizing.html ; https://infosys.beckhoff.com/content/1033/xts_ba/10721084427.html |
| M118-P04 | 축적의 접촉력·벨트 인장력과 무압 축적 제어를 각각 반영 | https://www.habasit.com/-/media/Project/Habasit/NewWebsite/Downloads/Products/Plastic-modular-belts/6031BROMOD-en0421HQR.pdf ; https://www.automatedconveyors.com/catalog/products/model-190zpa.html |
| M118-P05 | 센서 응답·제어 지연·실제 감속 시작을 분리하고 독립 외부 위치 측정. 엔코더 해상도와 정확도를 분리 | https://www.sick.com/media/pdf/4/64/564/dataSheet_WTB4FA-22811120ZZZ_1144101_en.pdf ; https://www.heidenhain.com/product-details/sealed-linear-encoders/760916-22 |
| M118-P06 | 실제 사이클 시간, 명목 이송시간, 모듈의 제어주기를 별도 필드로 저장 | https://www.mk-group.com/en/solutions/solutions-for-positioning-transfer.html ; https://www.beckhoff.com/ko-kr/products/motion/xts-linear-product-transport/at2xxx-ath2xxx-xts-motor-modules/at2025.html |
| M118-P07 | 직접 구동 검증용 공개 DaRUS 시계열과 자유 팔레트의 미확보 실측 데이터를 혼용하지 않음 | https://doi.org/10.18419/DARUS-5687 ; https://doi.org/10.18419/DARUS-5160 ; https://doi.org/10.1109/ICIT64854.2026.11491561 |
| M118-P08 | 구동 로그의 feedback 종류 및 원시 CSV를 보존하고, 독립 물체 위치를 추가 | https://infosys.beckhoff.com/content/1033/xts_soft_drive/3483143947.html ; https://infosys.beckhoff.com/content/1033/te13xx_tc3_scopeview/6191512715.html ; https://www.rockwellautomation.com/en-hu/docs/factorytalk-design-studio/current/contents-ditamap/using-the-software/motion/axis_configuration/status_view.html |
| M118-P09 | FAT/SAT/SIT 방식의 역할·입력·사전 판정 계약, 위치/시간 불확도 가드밴드, held-out 결과 공개 | https://webstore.iec.ch/en/publication/67572 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
| M118-P10 | 안전 정지와 정상 정지·정밀도·인계의 모델 책임을 분리 | https://www.asme.org/codes-standards/find-codes-standards/safety-standard-for-conveyors-and-related-equipment/2021 ; https://www.dinmedia.de/en/standard/din-en-619/346676707?indexName=prod_dinmedia_products ; https://webstore.iec.ch/en/publication/26037 |
