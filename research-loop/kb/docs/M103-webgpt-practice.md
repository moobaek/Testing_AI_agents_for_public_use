---
id: M103-webgpt-practice
question_id: M103
domain: manufacturing-processes
source: webgpt-practice
title: 구동계 탑재의 정렬 오차와 조립 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_POWERTRAIN_FIT 행의 공정 모델·실측 연결 한계
---
# M103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M103 보완 연구 보고서 — 정렬 제한형 파워트레인 결합 시간: 현장 실무 · 표준 · 벤더

조사일: 2026-11-29.  
대상: TAKT 제조 시뮬레이터 및 공통 물리 엔진의 파워트레인 조립 공정 어댑터.  
조사 방식: 일반 채팅에서 GitHub 기존 보고서를 읽고 웹 검색, 공개 제조사 매뉴얼·사양표·표준 발행기관·산업 적용 사례 및 산업체의 실험 보고서를 확인했다. Deep Research 미사용.

## 0. 결론: 공차를 시간으로 직접 변환하지 말고, 실무의 작업 레시피와 검사 판정을 모델링한다

기존 M103 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M103/webgpt.md)는 Whitney 접촉역학, NIST의 핀 삽입, Tang의 제어식 및 ISO GPS를 이미 검토했다. 이번 보고서는 그 내용을 반복하지 않고, **자동차 공장의 실제 조립 방식, 치구 구매·검사 기준, 상용 보정장치의 사양과 한계, 힘–변위 감시, 실제 공장 파일럿 및 산업 연구소 실험**을 통해 무엇을 추가해야 하는지 다룬다.

**추천:** 기존 혼성 준정적 접촉 모델을 유지하되, 그 앞뒤에 현장형 장비 레시피/인터록 모델을 두고 측정 가능한 네 개의 독립 계층을 만든다.

1. 치구 및 부품 공차/실측 자세: 결합 전 기하학적 가능성, 오차 방향, 구속의 수를 결정.
2. 장비의 보상 가능 영역과 하중-변위 특성: 치구 잠금 여부, 원격 컴플라이언스 중심, 가이드 및 보정 스트로크, 하중 한계, 공급압력·중력 방향을 결정.
3. 셀 제어 및 작업시간: 접근, 접촉 검출, 각위상 탐색, 재접근, 삽입, 안정화, 검사, 후퇴, 사람 개입의 시간과 설비 점유를 결정.
4. 공정 품질 검사: 결합 깊이, 잔류 갭, 힘–변위/토크–각도 이력, 기능 검사를 통해 완료·예방 정지·실패·불확정으로 분기.

산업 근거: ABB의 토크 컨버터 자동 설치(셀 사이클 21 s); Hirata의 전용 삽입기(스플라인·오일펌프·실 정렬, 수평 설치 지원); Eaton의 설치 매뉴얼(축 정렬, 간섭 시 후퇴, 회전 탐색, 체결력으로 미안착 상태를 강제로 해소하지 않음); ATI의 RCC 강성/보상 범위 표; Kistler의 XY 공정 감시. 각각의 원문:
- https://library.e.abb.com/public/8211576389f244f69c1319172a168d1b/9AKK101130D9227_torquesconverterinstall_forcecontroll_casestudy.pdf?x-sign=FCoA9kV6v+q5cT9J+w7E7vrKNQkCJnxc149IqqQcUoiOEVEoS3WwW3E0NcT5SA8b
- https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf
- https://www.eaton.com/content/dam/eaton/products/transmissions/vehicle-transmissions/installation-guides/eaton-autoselect-autoshift-gen-1-transmission-installation-guide-trig0050-en-us.pdf
- https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx
- https://www.kistler.com/GB/en/force-displacement-measurement/C00000111

### 0.1 근거 판정 규칙

| 구분 | 의미 | M103 적용 |
|---|---|---|
| 확립 | 정의·표준의 적용 범위 또는 명시된 가정에서의 물리 관계 | 기하 공차와 계측 불확도, 하중-변위 관계, 힘·이동거리·에너지의 단위 |
| 일반 실무/구현 사례 | 제조사 매뉴얼·설계 가이드 또는 실제 배치된 셀 | 보정장치, 회전 탐색, 힘–변위 감시, 제품별 레시피 |
| 벤더 정격/주장 | 특정 모델의 사양 또는 공급자 보고 사이클 | ATI/SCHUNK 사양, ABB 21 s, Yaskawa 5 s 등; 독립 시험 결과와 구분 |
| 제한적 실측 | 시험체·조건·분모가 확인되는 실험 | 감속기 조립 시험, 산업 연구소 기어 조립, NIST 힘 제어 시험 |
| 조건부·미확립 | 전이 가능성, 원자료 및 검증 불충분 | 정격 보상량 전체가 성공 영역이라는 가정, 로봇 반복성만으로 성공률 계산, 범용 마찰/시간 계수 |
| 모델 제안 | 본 보고서의 공정 어댑터 설계·유도식·검증 기준 | 제조사/표준의 강제식이 아님 |
| not found | 이번 검색에서 근거를 확인하지 못함 | 실제 대상 OEM의 힘–깊이–시간–합격 원시 행, 실제 치구·장비·윤활 상태, 사전 합의 허용치 등 |

가정: 주 대상은 양의 간극을 갖는 파워트레인 결합(엔진-변속기, 모터-감속기, 토크 컨버터-변속기, 축-기어/베어링 위치결정 포함)이다. 압입·나사 체결·실 압축·윤활 밀봉에는 별도의 공정 모형을 두되, 맞물림을 막는 실 접촉 등은 여기서 부하 또는 별도 결합 조건으로 기록한다. 제품 CAD, 도면, 실제 PLC 레시피, 안전 한계 및 현장 시험 데이터는 제공되지 않았다. 특정 OEM의 실제 설정을 추정하여 채워 넣지 않는다.

## 1. (a) 현장의 공정 경계와 사례

### 1.1 실제 조립기/라인과 작업 방식

| 자료 및 종류 | 확인한 공정·현장 수치 | 본 연구의 해석과 제한 | 출처 |
|---|---|---|---|
| ABB, Robotic Torque Converter Installation, 2019년 8월 Rev. A(문서 저작권 2017년, 설치 2006년 3월), 벤더 적용 사례 | IRB 6600 로봇 3대, 비전, 맞춤 파지구, ATI 힘 제어, IRC5. 변속기 위에서 컨버터를 하강시켜 복수 스플라인 결합, 해제·이송. 기술자료에 cycle time 21 s | 실제 공정에 가까운 유용한 셀 단위 기준. 21 s의 정확한 시작/종료 이벤트, 순수 탐색·삽입 시간, 분산·표본 수·실패율·삽입력 원자료는 not found. 인력 감축 주장은 실측 성공률이 아님 | https://library.e.abb.com/public/8211576389f244f69c1319172a168d1b/9AKK101130D9227_torquesconverterinstall_forcecontroll_casestudy.pdf?x-sign=FCoA9kV6v+q5cT9J+w7E7vrKNQkCJnxc149IqqQcUoiOEVEoS3WwW3E0NcT5SA8b |
| Hirata, Torque converter insertion machine, PRESEN-049, 발행일 not found, 전용기 설명서 pp.3–6 | 스플라인, 오일 펌프, 오일 실을 함께 정렬. 접근·이격·저속 회전과 실시간 설치 진행 검출. 수평 조립도 지원; 제품 유형별 설정 | 단일 원통 핀 모형의 한계와 설치방향·제품 유형별 레시피의 근거. 힘·속도·시간·합격률 정량값 not found | https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf |
| Eaton, Fuller Automated Transmissions Installation Guide TRIG0050 EN-US, 2007-10, p.16, 단계 5–10, 제조사 설치 매뉴얼 | 엔진/변속기 하우징 기준면 평행 정렬, 정렬 상태에서 저하중 삽입, 간섭 시 후퇴 및 원인 확인, 출력축/요크 회전에 의한 스플라인 맞춤, 하우징 완전 밀착 후 나사 체결 | 정비/설치 절차이므로 양산 takt 자료는 아님. 다만 재시도/회전 탐색/완전 안착 이전의 체결 금지라는 물리·품질 조건은 직접적인 산업 근거 | https://www.eaton.com/content/dam/eaton/products/transmissions/vehicle-transmissions/installation-guides/eaton-autoselect-autoshift-gen-1-transmission-installation-guide-trig0050-en-us.pdf |
| Ibarguren, Aivaliotis, González Huarte, Urquiza, Baris, Papavasileiou, Michalos, Makris (2025), Robotics 14(5), 56, Stellantis Mirafiori 배치 파일럿, §4.1, §8.1 | 35 kg 초과 기어박스의 로봇 지원 파지·작업자 수동 가이딩·AR·체결. 37명 작업자 중 34명이 수동 가이딩의 부드러움 및 정렬의 용이성에 긍정적 반응, 2명 중립, 1명 민감도 어려움 | 34/37은 사용자 반응이지 34번 맞물림 성공이 아님. 작업자 지원형 셀을 완전 자동 힘 제어와 동일 모형으로 취급하지 않음. 정렬력, 개별 맞물림 시간·성공률 not found | https://doi.org/10.3390/robotics14050056 ; https://www.mdpi.com/2218-6581/14/5/56 ; https://hdl.handle.net/11556/5925 |
| KUKA, Assembly and test systems for the powertrain, 발행일 not found, 산업 적용 포트폴리오 | 엔진, 전기 구동계, 변속기 등용 고객 맞춤 라인, 힘/이동거리 감시를 갖는 서보유압·공압유압 결합 시스템 및 검사 기술 | 모든 셀이 같은 구동기 또는 제어 모드를 사용한다고 가정하지 않음. 계수와 시간 not found | https://www.kuka.com/en-us/industries/automotive/assembly-and-test-systems |
| Aumann, 7/8단 DCT 양산 조립 및 검사 시스템, 발행일 not found, 적용 사례 | 자동 8개, 반자동·수동 24개 작업소. 축 삽입, 힘–변위 감시, 조정, 검사, 체결 등을 포함하는 라인 사이클 최대 144 s로 소개 | 라인 처리율 기준이지 축 하나의 삽입시간이 아님. 셀별 활동 이력·실패율 not found | https://www.aumann.com/en/services/industry-solutions/e-mobility-automotive/transmission/transmissio-gear-differentials |
| WOLL.GROUP, 하이브리드 변속기 전력전자 모듈 조립 사례, 발행일 not found | 부품 7–10 kg, 두 종류 자동변속기 대응, 레이저 세정·실런트·로봇 위치결정/누름·후속 체결. 표기 cycle time 45 s | 실 접촉·코팅 등 다른 공정과 결합되는 사례. 모듈 조립 전체 경계이며 기계 스플라인 시간 아님 | https://www.woll-group.com/en/anlagen/fully-automatic-assembly-line-power-electronics-module |

확인 범위: ABB 및 Hirata PDF의 본문 표/텍스트, Eaton의 설치 순서, Stellantis 논문의 검색으로 노출된 본문 §4.1/§8 및 기관 저장소 저자·서지정보를 확인했다. MDPI 본문 직접 열기는 429 응답이므로 보이는 원문 발췌 및 기관 저장소의 범위를 넘는 주장은 하지 않는다. 이 표에서 제품과 작업소의 역할은 근거 자료의 사례이며 보편 설비 사양이 아니다.

### 1.2 공통 물리 엔진의 경계 — 셀 시간, 결합 시간, 제품 상태를 분리

아래는 M103용 제안이다. ABB, Hirata, Eaton, Aumann 사례의 공정 단계 차이를 반영한다. 근거: 위 표의 원문 URL.

| 상태 | PLC/작업자 이벤트 예시 | 물리 상태/검사량 | 시간 장부 |
|---|---|---|---|
| LOAD & LOCATE | 바코드, 차종 확인, fixture clamp/lock, 부품 도착 | 두 부품의 실제 기준 좌표, 질량·무게중심, 치구 지지 | 작업 준비·이송 |
| APPROACH | 접근 명령 및 정지 | 실제 z, xy 및 각 자세, 접촉 플래그 | 비접촉 접근 |
| TOUCH/ALIGN | 힘 감지, 가이드 접촉, 잠금 해제/수동 가이딩 | 갭, 횡력, 축력, 각오차 | 정렬·접촉 안정화 |
| INDEX/ENGAGE | 축/공구 회전, 치형 및 오일펌프 정렬, 깊이 진행 감시 | 상대 위상, 개별 결합 깊이, 토크 | 각위상 탐색 |
| INSERT | 힘 또는 위치 레시피에 따른 전진 | z 증가, 측력, 실제 상대 자세, 접촉 저항 | 삽입 |
| SEAT_VERIFY | 깊이, 면간격, 프로파일 검사 | 결합 관계, 잔류 갭, 실제 안착 여부 | 검사 |
| RETRACT/RETRY | 후퇴, 재접근, 자세/각 보정 | 동일 부품 오차 유지, 보정 상태 갱신 | 재작업 점유 |
| STOP/REWORK | 한계 초과 또는 예방 정지, 작업자 호출 | 미안착, 검사 불확정, 손상 의심, 안전 인터록 | 정지·수리·대체 처리 |
| RELEASE | 완전 안착 확인 후 다음 공정 이송 | part joint 상태 확정 | 다음 공정과 분리 |

$$
T_{\mathrm{mate}}=T_{\mathrm{approach}}+T_{\mathrm{align}}+T_{\mathrm{index}}+T_{\mathrm{insert}}+T_{\mathrm{verify}}+T_{\mathrm{retry}}+T_{\mathrm{assist}}.
$$

각 항은 s. 동시에 수행되는 회전 및 전진을 두 번 더하지 않도록 상태 시간을 상호 배타적으로 배분하거나, 동일 시각 구간의 합집합 길이로 계산한다. 셀 점유 시간 $T_{\mathrm{cell}}=t_{\mathrm{release}}-t_{\mathrm{reserved}}$ (s)는 준비, 이송, 병렬 로봇 및 버퍼를 포함할 수 있으므로 무조건 $T_{\mathrm{mate}}$와 동일하지 않다. 양산 시간당 양품수는 $q_{\rm good}=3600N_{\rm good}/T_{\rm obs}$ (개/h), $N_{\rm good}$은 관측 구간의 최종 양품 개수, $T_{\rm obs}$는 경과 s이다. 21 s의 ABB 셀 사양을 가상의 단일 장비·무정지·1개/사이클 조건에서만 환산하면 약 171.4 사이클/h라는 산술적 상한이다. 실제 처리율·UPH로 주장하지 않는다. 출처: https://library.e.abb.com/public/8211576389f244f69c1319172a168d1b/9AKK101130D9227_torquesconverterinstall_forcecontroll_casestudy.pdf?x-sign=FCoA9kV6v+q5cT9J+w7E7vrKNQkCJnxc149IqqQcUoiOEVEoS3WwW3E0NcT5SA8b ; https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf

부품 변경 출력은 질량 변화가 아닌 mating_depth, residual_gap, relative_pose, engaged_feature_ids, joined_verified, damage_suspected이다. 체결 토크 생성, 압입으로 인한 영구 변형, 실제 동력 전달 성능은 후속 어댑터로 넘긴다. 실제 완전 안착 이전 볼트로 하우징을 당겨 끼우는 행동을 정상 조립의 지름길로 모델링하면 안 된다. Eaton TRIG0050 p.16 참고: https://www.eaton.com/content/dam/eaton/products/transmissions/vehicle-transmissions/installation-guides/eaton-autoselect-autoshift-gen-1-transmission-installation-guide-trig0050-en-us.pdf

## 2. (a,b) 치구·공차 및 계측: 자동차 산업의 실무 기준

### 2.1 공차 표준과 측정 능력 표준의 분리

| 기준·발행자 | 적용과 확인된 범위 | 적용 한계 | URL |
|---|---|---|---|
| ASME Y14.5-2009(2011 DTNA 매뉴얼이 지정한 판본) | 해당 치구의 GD&T 도면 기호·해석 | 현행 ASME 판본 또는 모든 OEM의 계약판본과 동일하다고 간주하지 않음 | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD00001187.2019-08.EN.pdf |
| ISO 286-1:2010, ISO 1101:2017, ISO 5459:2024 | 치수 끼워맞춤, 기하공차, 데이텀 | 기존 M103에서 사용한 기초 기준. 시간 계산식·설비 능력 수치는 없음 | https://www.iso.org/standard/45975.html ; https://www.iso.org/standard/66777.html ; https://www.iso.org/standard/87855.html |
| ISO 9283:1998 | 산업로봇 자세·경로 등 성능 시험 | 조립점의 실제 전체 위치 오차와 같지 않음 | https://www.iso.org/standard/22244.html |
| AIAG MSA 4판(2010) | 측정시스템 데이터 품질 평가 및 개선 | 생산 공정의 합격 판정이나 로봇 강성의 직접 기준은 아님. 전문 유료 | https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://www.aiag.org/training-and-resources/manuals |
| VDA Volume 5, 3판(2021.07) | 측정/검사 프로세스 능력, 구매·계획·안정성, AIAG MSA 조화, 소표본/소량 생산 | 특정 프로젝트의 측정 능력 계약 필요. 전문 유료 | https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 |
| VDA 5.1, 2판(2024.03) | 추적성 있는 인라인 측정 | 인라인 센서 로그를 무교정 정답으로 취급하지 않음. 공개 목록 수준 | https://webshop.vda.de/QMC/en/publications?pagenumber=14&viewmode=grid |
| ISO 22514-7:2026 | 측정 프로세스가 특정 측정 요구를 충족하는지 판단하는 능력비/능력지표 절차, GUM 방식 불확도 | 주로 단순 1차원 측정, 방법·규격 불확도가 구현 불확도보다 작은 경우. 다축 힘/자세 전체를 단일 비율로 판단하지 않음 | https://www.iso.org/standard/89276.html |
| ISO 14253-1:2017 | GPS 치수/계측기 최대허용오차에서 불확도를 고려한 적합성 판정 규칙 | 모든 조립 품질·생산시간에 자동 적용되는 수치 합격규칙은 아님 | https://www.iso.org/standard/70137.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14253%3A-1%3Aed-3%3Av1%3Aen |
| ISO 376:2011, ISO 7500-1:2018 | 단축 정적 힘 계측용 기기 교정, 인장·압축 시험기 힘 측정계 확인 | 다축 힘/토크 센서의 충격 응답이나 설치 상태 교정을 대신하지 못함 | https://www.iso.org/standard/44661.html ; https://www.iso.org/standard/72572.html |
| ASTM G115-24 | 마찰 계측 방법 선정 및 실험조건 보고 | 고유한 재료 상수 하나를 지정하지 않음. 상세 전문 유료 | https://store.astm.org/standards/g115 |
| SEMI, IEC, VDI, SAE의 파워트레인 맞물림 시간·삽입력·정렬 시간 계산을 직접 규정한 표준 | not found | 이 보고서에서 존재하지 않는다고 단정하지 않음 | 검색 비교: 위 ISO·VDA·AIAG·ASTM 공식 자료 및 Eaton 매뉴얼 |

표준 공개 초록과 해당 발행기관의 설명을 기준으로 사용했다. 전문에 접근하지 않은 조항을 인용하거나 특정 합격비율을 의무화하지 않는다.

### 2.2 OEM 검사치구 기준과 실무 치구 설계

Daimler Trucks North America Corporate Quality Assurance, Daniel Steffen 및 Aaron Lewis, Prototype/Sheet Metal Checking Fixture/Gage Construction Standards (2011.03.16), §4.4.2 p.11, §5.2–5.2.1 p.20. 공개 OEM 공급자 지침에서 다음 값을 확인했다. **이것은 판금 검사 게이지의 구매/제작 기준이며, 실제 엔진·변속기 생산치구의 공차를 확정하는 데이터가 아니다.**

| 검사치구 항목 | 공차 또는 예시 | 실무 의미 |
|---|---:|---|
| 일반 제작 | ±0.15 mm | 별도 지정 없는 기준 |
| 일반 기계가공 | ±0.12 mm | 별도 지정 없는 기준 |
| locator, datum net | 각각 ±0.05 mm | 검사 기준점 제작 허용편차 |
| locating net | ±0.07 mm | 검사치구 지지/위치결정 기준 |
| round locating pin | 명목 홀 크기에서 0.1 mm 차감, 핀 +0.03/-0.00 mm | 예시: 명목 홀 10.00 mm → 핀 9.90–9.93 mm |

원문: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD00001187.2019-08.EN.pdf . p.20 표는 PDF 이미지와 대조했다. p.11 핀 값은 텍스트 추출. 10 mm인 완전 원형 홀을 가정하면 위 예시의 직경 간극은 0.07–0.10 mm, 반경 간극은 0.035–0.050 mm라는 단순 산술이다. 홀 자체의 공차·원형도·축 위치·온도 및 검사 불확도를 포함하면 달라진다. 이 수치는 파워트레인 부품의 간극 또는 표준 기본값이 아니다.

Carr Lane Mfg., fixture design technical guide(발행일 not found)는 위치결정구의 크기를 최대재료조건에서 설계하고, 치구 제작공차를 공작물 허용공차의 일부로 배분하는 실무를 설명한다. 가이드가 제시하는 보통의 공차 배분 범위는 20–50%이다. 이것은 벤더 지침의 경험값이며 모든 조립 기능치에 적용할 최적값이나 통계적 표준편차가 아니다. 예시 공작물 최소 홀 0.500 in, locator 0.4995 in이면 직경 차는 0.0005 in = 0.0127 mm(정확한 단위 환산), 반경 차 0.00635 mm이다. 원문 예시와 기준: https://www.carrlane.com/engineering-resources/fixture-design-principles/locating-clamping-principles/ctl

Carr Lane의 round/diamond locator 설명은 실무에서 과구속을 줄이는 중요한 차이를 보여 준다. 원형 primary는 평면 2축을 구속하고, diamond secondary는 원형 핀 주위의 회전을 제어하는 한 방향만 구속하도록 배치한다. floating locator는 한 축을 고정하고 직교 방향으로 최대 1/8 in(3.175 mm) 이동 가능한 제품 설계를 소개한다. 해당 제품군의 원형·다이아몬드 핀은 head–shank 동심의 TIR 사양 0.0005 in(0.0127 mm), 여러 head diameter tolerance를 가진다. TIR 사양을 별도 근거 없이 중심 위치의 ±공차나 표준편차로 변환하지 않는다. 출처: https://www.carrlane.com/product/locating-pins/locating-pins/round-diamond-pins/diamond-pins ; https://www.carrlane.com/engineering-resources/technical-information/manual-workholding/locating-devices/locating-pins

**우리 모델의 차이:** CAD에서 두 원형 핀, 원형+diamond, 원형+floating, 클램프된 가이드 등을 같은 '두 개의 홀'로 처리하면 맞물림 실패율을 잘못 계산할 수 있다. 각각의 구속 방향과 자유도, 스트로크 한계, 잠금 상태를 명시한다.

예시 유도식. 기준면이 평면이고 소각 yaw $\psi$ (rad), 원형 primary 중심에서 secondary까지 거리 $\ell$ (mm), secondary 접선 방향 단위벡터 $\mathbf n_2$, 두 구멍 사이의 제조/위치 편차 벡터 $\delta\mathbf r_{21}$ (mm), 상대 평행이동 $\mathbf e$ (mm), 여유 $c_1,c_2$ (mm)라 하면:

$$
g_1=c_1-\|\mathbf e\|,\qquad
g_2=c_2-\left|\mathbf n_2^T(\mathbf e+\delta\mathbf r_{21})+\ell\psi\right|.
$$

$\mathbf n_2$는 2번째 위치결정구가 실제로 구속하는 단위 방향이며 $\ell\psi$ 부호는 그 좌표 선택에 따른다. $g_1,g_2$는 mm. 접촉 없이 통과하는 선형화 조건은 두 갭 모두 비음수이다. diamond relief 방향은 이와 별도 실제 이동 한계만 검사한다. 2번째도 원형이면 해당 위치의 2D 벡터 노름에 대한 갭을 사용한다. 이 식은 벤더의 구속 방향 설명에서 유도한 제안으로, 실제 가이드 형상·기울기·변형을 모두 반영한 식이 아니다. 출처: https://www.carrlane.com/engineering-resources/technical-information/manual-workholding/locating-devices/locating-pins

### 2.3 공차 누적과 측정의 실무 절차

표준 형식은 그대로 쓰되, 설비의 품질 검수와 실제 공정 측정을 별도로 수행한다. 다음 표는 현장 계측 계약 제안이며 ISO 9283, ISO 22514-7, VDA 5, DTNA의 측정·치구 지침 및 NIST의 독립 센서 사용을 근거로 한다. https://www.iso.org/standard/22244.html ; https://www.iso.org/standard/89276.html ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD00001187.2019-08.EN.pdf ; https://doi.org/10.6028/NIST.IR.8097

| 계측 대상 | 도면/제품 사양 | 실제 독립 계측 | 분리할 영향량 |
|---|---|---|---|
| 핀, 보어, 기준면, 모따기 | 극한치·기하공차·데이텀·실제 치형 | CMM/게이지로 단면별 치수·축·거리 | 온도, 가공 로트, 표면·마모 |
| 치구 | locator의 구속 방향·공차·잠금 상태·클램프 | 빈 치구와 실제 부하 상태에서 반복 위치 측정, 재클램프/교환 후 반복 | 부품 고정 오차, 치구 드리프트, 하중에 의한 변형 |
| 로봇 | ISO 9283 정격 시험 성적, 교정 정보 | 실 장비 TCP와 실제 부품 기준점, 작업 자세·하중별 외부 측정 | 자세 정확도 바이어스, 반복성, 경로 오차, 부품 그립 슬립 |
| 보정기 | 형식·패드·허용 스트로크·강성 | 잠금/해제별 가압·제하 6축 하중-변위 곡선 | 마찰, 히스테리시스, 중력 방향, 온도, 압력 |
| 힘·모멘트 | 센서 축별 정격/교정값 | 결합면 부근 독립 로드셀, 동기 시계, 영점/중력 제거 | 비선형성, 교차축, 대역폭, 장착, 노이즈 |
| 안착 검사 | 기능치 및 합격 판정 조건 | 독립 깊이/면간격 또는 기능 게이지/검사기 | 거짓합격·거짓불합격, 측정 불확도 |
| 에너지/유틸리티 | 모터/실린더 사양, 공급압력 | 해당 구동기 전력·압력·유량, 시간 동기 | 대기 전력, 공장 공유공급, 효율 |

직경 차와 누적 오차는 기하학적 정의다. $D_h,d_p$를 각각 구멍/축 실제 직경(mm), $c_r=(D_h-d_p)/2$를 반경 간극(mm)으로 둔다. $c_{r,\min}=(D_{h,\min}-d_{p,\max})/2$이다. 설계 허용치와 실측 제조 분산을 분리한다. 기준: https://www.iso.org/standard/45975.html ; https://www.carrlane.com/engineering-resources/fixture-design-principles/locating-clamping-principles/ctl

소각 상대 자세의 기능량 $s=s_0+\sum_i a_i x_i$에서

$$
\Delta s_{\rm WC}=\sum_i |a_i|t_i,\qquad
\sigma_s^2=\mathbf a^T\Sigma_x\mathbf a.
$$

$t_i$는 개별 변동의 유한 반폭, $x_i$는 제조·치구·TCP 오차, $a_i=\partial s/\partial x_i$, $\Sigma_x$는 실제 공정 공분산 행렬이다. $s$가 mm이면 $\Delta s_{\rm WC}$는 mm, $\sigma_s^2$는 mm². 첫 식은 직육면체 오차영역에 대한 보수적 경계이며, 둘째는 선형화된 통계적 분산. 독립 가정 시 RSS가 되지만 공차 반폭을 자동으로 $3\sigma$라고 볼 수 없다. 출처 및 적용: ISO GPS 기하공차 https://www.iso.org/standard/66777.html ; NIST TN 1297의 불확도 전파 수학 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 제조 변동에 동일 수학을 적용하더라도 계측 불확도와 물리적 제조 변동은 별개다.

### 2.4 로봇 반복성은 전체 결합 오차가 아니다: 무거운 로봇의 실제 사양 예시

ABB, Product specification IRB 6700, 3HAC044265-001, Revision S, 2021, §1.8.2, p.96의 ISO 9283 성능 표. 최대 정격 하중과 오프셋, 1.6 m/s, 경사진 ISO 시험 평면에서 여섯 축이 운동하는 조건의 일부 로봇 평균 측정값이라는 설명을 함께 제시한다.

| IRB 6700 구성(kg/m) | 자세 정확도 AP (mm) | 자세 반복성 RP (mm) | 경로 정확도 AT (mm) | 경로 반복성 RT (mm) | 위치 안정화 PSt (s, 0.4 mm 이내) |
|---|---:|---:|---:|---:|---:|
| 235/2.65 | 0.03 | 0.05 | 1.7 | 0.08 | 0.16 |
| 205/2.80 | 0.06 | 0.05 | 1.5 | 0.08 | 0.17 |
| 175/3.05 | 0.04 | 0.05 | 1.9 | 0.12 | 0.28 |
| 150/3.20 | 0.05 | 0.06 | 1.6 | 0.14 | 0.34 |

원문: https://library.e.abb.com/public/a7f58150cc384bb0970ee4afc09ae33b/3HAC044265%20PS%20IRB%206700-en.pdf?x-sign=C27Kjz4tplXLHSxgkd%2Bh0S7R0FZruMuKKYOiXfj%2BNjjCoZxz%2BONZkA%2ByZXnNGcpl . 제조사는 작업영역·속도·구성·접근 방향·하중 방향·기어 백래시 등에 따라 달라진다고 명시한다. 해당 기종은 현재 제조사 페이지에서 단종으로 표시되며 본 보고서는 구매 권고가 아니라 공개 시험 사양의 예시로 사용한다. https://one.robotics.abb.com/en/%E6%9C%BA%E5%99%A8%E4%BA%BA/p/IRB-6700

위 표의 AP는 해당 시험에서 가르친 위치와 평균 도달 위치의 차이이며 공장 전체 절대좌표 교정 성능으로 확대 해석하지 않는다. RP를 각 축 $\sigma$로 치환하지 않는다. 조립 제품의 두 부품에 대한 상대 자세가 필요하므로 로봇 공구와 상대 치구 양쪽을 함께 측정한다. 반복성 및 안정화시간의 독립적인 현장 장비별 원자료: **not found**.

## 3. (b,c) 상용 컴플라이언스 장치와 모델 계수

### 3.1 실제 공급자가 제공하는 강성·보상·하중 정보

ATI Industrial Automation, Compensator Specifications, 발행일 not found. RCC 제품 페이지의 metric table에는 장치별 원격 중심 거리, 최대 허용 하중 및 횡/각 강성이 공개되어 있다. 직접 확인한 일부 구성:

| 모델 | 중심 거리 (mm) | 횡강성 (N/mm) | 기울기 강성 (Nm/rad) | 횡하중 최대 (N) | 압축하중 최대 (N) | 기울기 모멘트 최대 (Nm) |
|---|---:|---:|---:|---:|---:|---:|
| 9116-001-A | 23 | 5.8 | 180.4 | 6.7 | 355.9 | 3.4 |
| 9116-112-B | 69 | 7.2 | 180.4 | 8.9 | 533.8 | 5.1 |
| 9116-211-B | 155 | 11.4 | 552.6 | 8.9 | 1378.9 | 7.3 |
| 9116-213-C | 79 | 52.4 | 1736.8 | 53.4 | 2713.4 | 17.5 |
| 9115-413-D | 229 | 139.8 | 18044.2 | 53.4 | 5426.8 | 45.1 |

출처: https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx , 'C-of-C, Maximum Load Capacities, and Stiffness' metric table. 원표에서 A/B 구성은 3개 전단 패드, C는 6개, D는 12개를 사용한다. 위 숫자는 벤더 정격이며 측정 강성 불확도, 하중점, 온도, 가압·제하 방향 및 공정별 사용 조건을 포함한 독립 실측값은 not found.

| ATI 제품 계열 | 공표 횡방향 허용 오정렬 (mm) | 기울기 허용 (rad) | 비틀림 허용 (rad) |
|---|---:|---:|---:|
| 000 | 1.7 | 0.017 | 0.079 |
| 100 | 2.2 | 0.019 | 0.087 |
| 200 | 2.2 | 0.019 | 0.070 |
| 400 | 2.2 | 0.006 | 0.044 |

같은 사양 페이지의 'Size, Weight, and Allowable Misalignment' 표. 잠금 위치 반복성 ±0.026 mm, 해제 시 전단패드 위치 반복성 ±0.051 mm; 패드 공표 작동온도 -29~82 °C; 잠금 실린더 force factor는 000/100 계열 15 N/bar, 200/400 계열 28 N/bar. 출처: https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx . 잠금 장치의 force factor를 삽입 축력의 압력 환산계수로 사용할 수 없다. 온도 범위는 패드의 정격이며 해당 온도에서 강성 불변이나 성공률을 보장하지 않는다.

ATI의 장치 설명은 수직 삽입이 설계 의도이며, 수평 장착 시 시간이 지나며 패드 처짐/기억 효과가 발생할 수 있고 lock-up 옵션이 권장된다는 점, 과부하 핀이 최대 컴플라이언스에서 하중을 받는다는 점을 명시한다. 출처: https://www.ati-ia.com/products/compliance/compensator_product_desc.aspx . 이를 Hirata의 수평 설치 사례와 결합하면 중력 방향과 지지/잠금이 실제 모델 변수라는 결론이 나온다. 수평 장비의 강성 보정식·장기 처짐 계수는 not found. https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf

SCHUNK의 상용 AGE-XY 예시는 RCC와 다른 보정구를 보여 준다.

| 모델 | XY 보정 | 회전 보정 | 권장 취급 중량(수직/수평) | 잠금 관련 | 기타 |
|---|---|---|---|---|---|
| AGE-XY 050-P | ±2.5 mm | ±12° | 6/4 kg | 잠금력 235 N, 잠금 상태 최대 하중 130 N | 축방향 Fz max 300 N, position memory piston force 180 N |
| AGE-XY 063 | ±3 mm | ±12° | 9/6 kg | 잠금력 370 N, 잠금 상태 최대 하중 200 N | Fz max 450 N, 작동 2.5–8 bar(명목 6 bar), repeat accuracy 0.1 mm |

출처(각 모델의 Technical details): https://schunk.com/us/en/automation-technology/compensation-units/age-xy/age-xy-050-p/p/000000000000324451 ; https://schunk.com/us/en/automation-technology/compensation-units/age-xy/age-xy-063/p/000000000000324463 . 회전 보정은 해당 제품표의 rotary deflection으로, 축의 기울기 허용량으로 치환하지 않는다. SCHUNK는 XY/Z/회전/각도 등 방향별 장치군과 잠금 기능을 별도 제공한다. https://schunk.com/us/en/automation-technology/compensation-units/c/PUB_8327 . 35 kg 초과 기어박스의 Stellantis 사례에 6~9 kg급 장치를 곧바로 사용할 수 없음을 쉽게 확인할 수 있다. 하중 능력을 확인한 별도 장치/지지 시스템이 필요하다. https://doi.org/10.3390/robotics14050056

### 3.2 지배식: 실제 장치가 할 수 있는 것과 접촉에 필요한 것을 비교

다음 축약식은 M103의 구현 제안이며 ATI/SCHUNK의 강성·한계와 기존 보고서의 준정적 접촉역학을 연결한다. https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx ; https://www.ati-ia.com/products/compliance/compensator_product_desc.aspx ; https://doi.org/10.1115/1.3149634

$$
\mathbf w=\mathbf K_m\Delta\mathbf q+\mathbf B_m\Delta\dot{\mathbf q}+\mathbf w_0.
$$

$\mathbf q=(x,y,z,\theta_x,\theta_y,\phi)^T$ (m, rad); $\mathbf w=(F_x,F_y,F_z,M_x,M_y,M_z)^T$ (N, Nm); $\mathbf K_m$ 및 $\mathbf B_m$은 해당 잠금·접촉·제어 모드 $m$에서의 유효 강성/감쇠; 병진 단위 N/m 및 N·s/m, 회전 Nm/rad 및 Nm·s/rad, 교차항 단위는 행/열의 비. $\mathbf w_0$는 중력 또는 사전하중 등 바이어스. 같은 힘을 받는 직렬 선형 지지라면 같은 좌표계 및 기준점으로 변환된 컴플라이언스가 합산되며, 실제 장치가 병렬 구속을 형성하면 해당 토폴로지를 적용한다.

단일 횡방향 접촉의 국소 저차 모형은

$$
\delta_{\rm req}=[e-c_{\rm cap}]_+,\quad F_{\perp,\rm req}\simeq k_\perp\delta_{\rm req},\quad M_{\rm req}\simeq k_\theta\Delta\theta.
$$

$e,c_{\rm cap},\delta_{\rm req}$는 mm, $k_\perp$는 N/mm, $F_{\perp,\rm req}$는 N, $k_\theta$는 Nm/rad, $\Delta\theta$는 rad, $M_{\rm req}$는 Nm. $[x]_+=\max(0,x)$. 이 식은 단일 방향 선형 지지 부하의 근사로, 법선/마찰력의 실제 배분, 복수 접촉의 jam, 모따기 및 스플라인은 별도 접촉 평형이 필요하다. 다음 세 가지 제한을 모두 검증한다:

$$
|\delta|\le \delta_{\max},\qquad |F_\perp|\le F_{\perp,\max},\qquad |M|\le M_{\max}.
$$

압축/인장, 각도, 자세별 하중, 연속·순간 정격도 추가한다. 각 제한은 해당 장치 사양과 시스템 안전 규칙에서 얻으며, 허용 변위와 최대 하중을 독립적으로 동시에 달성한다고 가정하지 않는다. 예를 들어 ATI 9116-211-B의 $k_\perp=11.4$ N/mm, 횡하중 최대 8.9 N이면 단순 선형식에서 허용 힘까지의 변위는 $8.9/11.4\approx0.781$ mm이다. 동일 200 계열에 표기된 2.2 mm를 동일한 선형·단축 정적 경로에서 적용하면 25.08 N으로 8.9 N을 넘는다. 이는 **표에 나타난 공칭 한계의 서로 다른 의미를 분리해야 함**을 보여 주는 계산 예시다. 실제 장치 결함이나 벤더 오류를 주장하는 것은 아니며, 최대하중과 허용 오정렬의 시험 경로, 하중점 및 동시조건은 공급사 확인 필요(not found). 안전한 보상영역으로 곧바로 사용하지 않는다. https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx

단일 접촉의 마찰식 $|F_t|\le\mu_s F_n$ (정지), $F_t=-\mu_k F_n\,\operatorname{sign}(v_t)$ (1차원 미끄럼), $F_n\ge0$을 적용한다. 힘은 N, $\mu_s,\mu_k$ 무차원, $v_t$ 접선속도 m/s. ASTM G115-24는 적합한 마찰 시험과 조건 보고를 강조하므로, 표면 재질명만을 조회해 하나의 $\mu$를 자동 대입하기보다는 다음 데이터를 수집한다: 두 재료의 쌍, 표면 거칠기·처리, 윤활제/양, 온도, 하중·속도·미끄럼 이력, 접촉 형상. https://store.astm.org/standards/g115 . 실제 대상 스플라인·오일실·베어링의 조립조건별 정지/운동 마찰계수 범위 및 불확도: **not found**. 기존 M103의 실험값을 참고하되 제품·표면·하중이 다른 조건으로 보편 전이하지 않는다.

### 3.3 계수의 독립 계측 및 한계

| 입력 계수/사양 | 구할 방법(제안) | 장치별 측정 조건과 유효영역 |
|---|---|---|
| $K_{ij}=\partial w_i/\partial q_j$ | 별도 변위·하중 계측에서 local slope, 또는 6축 회귀 | 잠금/해제, 횡/축/각 하중, 실제 중심거리, 가압·제하, 수직/수평, 온도·공급압력 |
| $B_{ij}$ | 작은 속도/주파수 변화에 대한 하중 잔차 | 변형 범위, 시계 동기 및 대역폭, 동적 시험이 없으면 not found |
| $F_{\perp,\max},M_{\max},\delta_{\max}$ | 제조사 정격 + 승인된 시스템 하중 검토 | 동시에 발생하는 하중 조합의 허용 영역은 별도 확인 |
| $b_F$ (N), $U_F$ (N) | 로드셀 영점/기준 하중/교차축 교정 | 실제 장착·케이블·필터·온도 포함 |
| $\mu_s,\mu_k$ | 별도 재질 쌍의 정지/미끄럼 시험 | 실제 윤활, 표면, 압력, 속도에 맞춤 |
| 보정기 reset/lock 시간 (s) | PLC 입출력 및 독립 실제 위치 동기 측정 | 공급압력과 반복 구동, 잠금 실패 여부 |
| 로봇/제어기 힘 응답 | 독립 하중계로 계단 명령 응답 | 실제 하중, 경로, 방향, 위치-힘 전환, 접근 속도 |

근거: https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx ; https://www.ati-ia.com/products/compliance/compensator_product_desc.aspx ; https://store.astm.org/standards/g115 ; https://www.iso.org/standard/44661.html ; https://www.iso.org/standard/72572.html ; https://doi.org/10.6028/NIST.IR.8097 . 실제 장비의 $K,B,\mu$, 온도별 변화, cycle life에 따른 처짐 및 실제 허용 복합하중의 공표된 동시 측정 데이터는 not found.

## 4. (b,c) 실제 제어기, 힘–변위 검사, 유틸리티와 연결

### 4.1 산업용 제어 소프트웨어 예시

Yaskawa MotoFit 제품 안내(발행일 not found)는 6축 힘센서의 힘/모멘트 피드백을 사용하며 접촉, 맞춤, 삽입의 세 작업을 조합한다고 설명한다. 안내의 정량 사양은 10–100 µm 정밀 끼워맞춤, 최대 20 mm 깊이의 h7/H7 결합을 통상 5 s에 수행한다는 공급자 설명, 200 N 수직 또는 1000 N 수평/수직 센서 옵션이다. 5 s는 통계적으로 검증된 현장 분포나 모든 제품의 최대시간이 아니고, 200/1000 N은 센서 옵션이지 안전한 삽입력 한계가 아니다. 시험체별 힘 곡선·초기오차 분포·시간 분포·성공률 및 장비·계측 불확도는 not found. 출처: https://www.yaskawa.co.uk/robotics/hardware-accessories/seriesdetail/serie/force-sensor-motofit_11282

Kistler maXYmos 공개 설명은 힘/토크/압력과 이동거리/각도의 쌍을 획득하여 곡선으로 검사하고, 정상·비정상 분기 및 제품별 이력 기록에 사용한다. EtherCAT Technology Group의 maXYmos TL 제품 설명은 특정 곡선 위치 추출과 연산을 비롯한 다채널 평가를 소개한다. 따라서 실무 어댑터는 최종 깊이 외에도 구간별 force/displacement, torque/angle, 피크, 이벤트 특징을 남긴다. 이 장비가 정한 단일 범용 OK 곡선이 존재하는 것은 아니며 제품별 창은 not found. 출처: https://www.kistler.com/GB/en/force-displacement-measurement/C00000111 ; https://www.ethercat.org/en/products/BFF6B884834142898BDFE847F4433302.htm

### 4.2 사전 정의한 힘–변위 창과 정지 지연

아래 식은 벤더의 곡선 검사 방식을 단순화한 제안이다. 힘–변위 축의 정렬 기준은 접촉 이벤트 또는 제품 기준 깊이로 정하고, 시간 진행 및 후퇴 구간은 별도 라벨을 둔다.

$$
I_{\rm curve}=1\{\forall i\in\mathcal W:\ F_{\rm lo}(z_i)\le F_{z,i}\le F_{\rm hi}(z_i)\}.
$$

$z_i$ mm, $F_{z,i},F_{\rm lo},F_{\rm hi}$ N, $\mathcal W$는 사전 정의한 평가 구간 샘플 집합. 필수 통과 창, 최대 힘, 기울기, 토크, 안착면 갭을 각각 별도 조건으로 선언한다. 불확도 경계는 §6에서 추가한다. 곡선 이탈은 미안착 또는 손상 가능성의 표식이며 사후 기능 검사와의 연관성은 별도 검증이 필요하다.

$$
S_i=\frac{F_{z,i+1}-F_{z,i}}{z_{i+1}-z_i}\quad({\rm N/mm}),\qquad
W_{z}=\sum_i\frac{F_{z,i+1}+F_{z,i}}2(z_{i+1}-z_i)/1000\quad({\rm J}).
$$

$S_i$는 진행 중의 국소 기울기, $W_z$는 축방향 기계 일의 사다리꼴 근사. $z_{i+1}=z_i$에서는 기울기를 계산하지 않으며, 후퇴는 별도 방향 부호와 구간으로 기록한다. 힘–변위 감시의 근거: https://www.kistler.com/GB/en/force-displacement-measurement/C00000111 . 단위식은 본 보고서의 수학적 유도이며 특정 장치의 고유 알고리즘이 아니다.

**실제 제품 벤더의 유사 공정 예:** Infineon, Assembly instructions for the HybridPACK Drive(온라인 제품 매뉴얼; 발행연월은 확인된 페이지상 not found), Fig.9–11, Table 4. 하이브리드 전력 모듈의 PCB와 신호핀 조립에서는 정렬 전진과 본 압입을 분리하고, 본 압입 전 보조 정렬 힘을 10–20 N 이하의 범위로 설명한다. Fig.10의 24개 신호핀 FS820R08A6P2B 사례는 압입 완료점의 예시 힘 약 1.4 kN과 최소 40 N/핀을 보여 준다. Table 4의 본 압입 속도는 최소 0.4, 통상 2–4, 최대 8 mm/s; 장비 정지조건에 의해 제한된다. 완료 근처 장치 이동당 힘 증가를 약 10 kN/mm(1000 N/0.1 mm)로 설명한다. **간극 스플라인의 삽입력 또는 강성으로 전이하지 않는다.** 실제 조립에서도 힘 기록 대역폭과 정지 지연이 중요하고, 정렬 단계와 압입 단계의 힘 수준이 다를 수 있다는 사례다. 공개 Fig.10–11은 곡선 예시이며 개별 시험 원시 수치 표, 표본 분모·성공률 및 완전 교정 불확도는 not found. 출처: https://documentation.infineon.com/atv-high-power/docs/tat1701333118938

정지 지연의 1차 유도식:

$$
\Delta z_{\rm lag}\simeq v_z\tau_d,\qquad
\Delta F_{\rm lag}\simeq K_{\rm end}v_z\tau_d.
$$

$v_z$ mm/s, $\tau_d$ s (센서/필터/판정/구동정지까지 등가 지연), $K_{\rm end}$ N/mm, $\Delta F$ N. 실제 감속이 있으면 $\Delta z_{\rm lag}=\int_{t_{\rm cmd}}^{t_{\rm stop}}v_z(t)dt$를 사용한다. Infineon 수치를 가져온 **가상의 차원/민감도 시험**: $v_z=2$ mm/s, $K_{\rm end}=10,000$ N/mm, 가정한 $\tau_d=0.01$ s이면 추가 0.02 mm, 200 N. 0.01 s는 공개된 설비 응답값이 아니다. 특정 제품용 정지 지연 모델을 장비 시험으로 채워야 한다는 예시일 뿐. 근거: https://documentation.infineon.com/atv-high-power/docs/tat1701333118938

### 4.3 힘 제어 응답의 독립 시험 — NIST의 산업 로봇 기준 사례

Joe Falco, Jeremy Marvel, Rick Norcross, Karl Van Wyk (2016), NISTIR 8097, Benchmarking Robot Force Control Capabilities: Experimental Results, §II–IV, Tables 2–5 및 Fig.1,5,6. 저자들은 상용 로봇의 힘제어 능력을 독립 6축 하중계로 평가했다. 출처: https://doi.org/10.6028/NIST.IR.8097 ; https://nvlpubs.nist.gov/nistpubs/ir/2015/NIST.IR.8097.pdf

실험에서 실제로 계측하는 성능량을 모델 상태에 추가한다. 힘 명령 $F_D$ (N), 피크 $F_P$ (N), 안정 구간 평균 $F_S$ (N), 안정 구간 표본 수 $n_s$로:

$$
F_O=F_P-F_S,\qquad
E_F=\sqrt{\frac{1}{n_s}\sum_{i=1}^{n_s}(F_i-F_D)^2}.
$$

$F_O$는 오버슈트 N, $E_F$는 정상상태 RMSE N. 정착시간 $T_S$ (s)는 제어 시작부터 지정 밴드에 들어가 유지되는 시점까지이다. NIST 예시 시험은 1초 구간 및 1% 밴드를 사용해 안정 평균을 정했고, 방향/입력 조건별 32회 반복하였다. 이는 예시 시험 레시피이지 M103의 합격기준이 아니다.

Table 3 예시: Robot 1의 Z축 35 N 계단 명령에서 평균 오버슈트 130.38 N(표준편차 19.07 N), 70 N 계단에서 164.79 N(표준편차 1.42 N). Table 4–5 설명은 대부분 정착시간 2 s 미만(한 조건 2.13 s) 및 두 로봇의 서로 다른 정상 힘 추종오차를 보고한다. 정착·피크·정상상태 오차는 서로 다른 물리량이다. 저자들이 강조한 바와 같이 최적으로 튜닝된 비교 또는 제품 선정 시험이 아니며, 삽입 시 실제 힘을 직접 측정한 자료도 아니다. 시험 로드셀의 완전한 교정 불확도·센서 원시 시계열은 not found. 표의 STD를 교정 불확도로 취급하지 않는다. 출처: https://nvlpubs.nist.gov/nistpubs/ir/2015/NIST.IR.8097.pdf

추천 저차 제어 응답은 계단응답에서 독립 식별한 경우에만 아래와 같이 쓴다.

$$
\dot{\bar F}=(F_{\rm ref}-\bar F)/\tau_F,\qquad
\bar F_{k+1}=\bar F_k+(1-e^{-\Delta t/\tau_F})(F_{{\rm ref},k}-\bar F_k).
$$

$\bar F,F_{\rm ref}$ N, $\tau_F,\Delta t$ s. 이 식은 1차 지연의 정확한 ZOH 갱신식이며 단조 응답만 표현한다. 큰 오버슈트·충돌·제어 모드 전환·지연이 있는 경우에는 독립 계측한 추가 피크/지연 모델 또는 동적 모델로 승격한다. 위 NIST 사례에서의 큰 오버슈트는 단조 1차 응답을 힘 피크 예측에 무조건 쓰면 안 되는 근거이다. https://doi.org/10.6028/NIST.IR.8097

### 4.4 유틸리티에서 물리적 결과까지

유틸리티 입력은 설정 및 실제 출력의 물리 연결을 통해 사용한다. KUKA는 힘/이동거리 감시 서보유압·공압유압 결합 기술을 제공하며, ATI 보정기의 실린더 force factor는 잠금 장치 공급압력이 영향을 주는 실제 사례다. https://www.kuka.com/en-us/industries/automotive/assembly-and-test-systems ; https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx

$$
F_{\rm act}=p_A A_A-p_B A_B-F_{\rm loss}-m_{\rm eq}a-F_g,
$$

여기서 $p_A,p_B$는 동일 기준의 실린더 양쪽 압력(Pa), $A_A,A_B$ 유효 면적(m²), $F_{\rm loss}$ 운동 저항(N), $m_{\rm eq}$ 등가 운동질량(kg), $a$ 축가속도(m/s²), $F_g$ 부호를 고려한 중력 축성분(N). 이는 단축 실린더 방향의 힘 평형 유도이며 실제 힘 제한 제어 및 지지 구조에 따라 결합점 힘과 다르다. 실린더 공급압력만으로 부품 삽입력을 확정하지 않는다.

$$
P_{\rm mech}=\mathbf F\cdot\mathbf v+\mathbf M\cdot\boldsymbol\omega,\quad
E_{\rm el}=\int P_{\rm el}(t)dt,\quad
V_{\rm air}=\int Q_{\rm air}(t)dt.
$$

$P$ W, 힘 N, 병진속도 m/s, 모멘트 Nm, 각속도 rad/s, 전기에너지 J, $Q_{\rm air}$ m³/s, $V_{\rm air}$ m³. 압축공기 부피에는 압력·온도 및 기준상태를 반드시 지정한다. 유압의 유체 동력 근사 $P_h=\Delta p Q$ (Pa·m³/s=W)와 공기 공급 비용의 전기 등가를 혼용하지 않는다. 로봇의 실제 전력과 접촉 기계 일은 동일하지 않으며 손실·대기·다축 운동·회생을 계측한다. 압력/전력 → actual force → 지지변형·접촉/위상 → 깊이 및 품질 → 시간/유틸리티 비용이 모델의 인과관계이다. 양산 파워트레인 셀의 동기 전력/압력/유량–힘–깊이–사이클 원자료와 에너지 계수: **not found**.

## 5. (d) 공개 실측 삽입력과 성공률: 새로 추가한 자료 및 원자료의 한계

### 5.1 감속기 조립: 예방 정지를 실패 분모에서 빼면 안 된다

Takahito Yamashita, Hikaru Suzuki, Ryosuke Tasaki (2025), Skill Implemented Motion Planning for Precision Assembly Task of Part Mating Gears, Journal of Robotics and Mechatronics 37(2), pp.434–442. https://doi.org/10.20965/jrm.2025.p0434 ; https://www.jstage.jst.go.jp/article/jrobomech/37/2/37_434/_pdf

이 실험은 단일 핀보다 실제 구동계 조립과 유사한 감속기 입력축의 기어 맞물림과 베어링 삽입을 포함한다. §4.1의 레시피에는 위치 제어로 진행하다 기어 접촉에 해당하는 40 N 이상에서 회전 동작만 실시하고 힘이 감소하면 다시 진행하는 분기가 있다. 베어링 삽입의 예방 정지 판정은 7 N 이상에서 작동하고, 50 N 초과를 실험의 실패 판정으로 정의한다. 이 임계값은 해당 실험의 설정이며 산업 안전기준 또는 일반 파워트레인 한계는 아니다.

| 원문 위치 | 실측 또는 설정 | 해석 |
|---|---|---|
| p.440 §4.1, Fig.15 | 위치 제어, 기어 접촉 40 N 설정, 회전 후 진행 | 강성 모델과 실제 레시피의 필요 |
| p.441 §4.2, Table 2 | 3축 × 20회, 60회. 완료 81.7%, 예방 정지 18.3%, 실패 0.0% | 반올림 비율에서 49/60 완료, 11/60 정지로 산술 추론. '실패 0'을 '성공 100%'로 보고하면 안 됨 |
| p.441 Fig.16 | 횡반력 N 대 누르는 힘 N의 실측 산점도 및 분류 경계. 그림에서 성공 점은 주로 횡반력 약 0–2.5 N, 누르는 힘 약 5–20 N에 분포; 예방 정지 점은 횡반력 약 5–6 N, 누르는 힘 약 5–8 N 부근 | 그림 육안 판독의 근사 범위, 정확한 최대/최소나 원시행 아님. 7 N 판정선 확인 |
| p.441 §4.2 | 베어링 직경 ±0.01 mm, 베어링 간 거리 ±0.03 mm 편차의 3개 축 | 제조 편차의 구체적 조건, 모든 허용 구간의 확률분포는 not found |
| p.438–439, Fig.11 및 Table 1 | 힘 특징으로 판정모델 평가, 아날로그 센서 노이즈/분류 산포 언급 | 점 단위 분류 정확도와 완성품 단위 성공률을 분리 |

p.441 원문의 Table 2와 Fig.16을 페이지 이미지로 직접 대조했다. 정확한 수치 행과 시험별 개별 force/displacement/time/pose 시계열의 공개 다운로드 위치, 센서 교정 성적서·합성/확대불확도, 개별 시험의 전체 소요시간: **not found**. 연구 저자도 예방 정지에서 계속 동작했을 경우 실제 실패했는지 확인되지 않았다고 명시한다. 따라서 정지 후 회복률은 별도 실험 없이는 추정하지 않는다. 출처: 위 DOI 및 PDF.

**실무적 의미:** "파손 없음", "첫 시도 완료", "예방 정지", "재시도 후 정상", "최종 폐기"를 별도 장부에 기록해야 한다. 시간 증가가 검사 또는 예방 정지에서 온 것인지 정렬 지연에서 온 것인지 분리한다.

### 5.2 산업 연구소의 기어 조립 실험

Kei Ota, Devesh K. Jha, Siddarth Jain, William S. Yerazunis, Radu Corcodel, Yash Shukla, Antonia Bronars, Diego Romeres (2024), Autonomous Robotic Assembly: From Part Singulation to Precise Assembly, IEEE/RSJ IROS 2024, Mitsubishi Electric Research Laboratories TR2024-133 (2024.10.02). https://www.merl.com/publications/docs/TR2024-133.pdf

| 원문 위치 | 보고값 | 적용 제한 |
|---|---|---|
| §V-C Table III | 파지 X 오차를 $U(-10,10)$ mm로 주입한 시험에서 baseline 3/20, 학습 샘플 10개 방법 10/20, 100/1000개 방법 각각 20/20. 평균 오차는 학습 샘플 수에 따라 1.52/0.43/0.18 mm | 동일 기어박스 전체 성공률 아님; 파지 자세 추정 및 핀 삽입 과제의 결과 |
| §V-D Fig.10 | 기어와 peg의 상대오차에 대한 6축 힘·토크 측정 히트맵. 기어 삽입 정책 100회 시험에서 95% 성공 | 초기오차별 실제 힘 수치 행·측정 불확도 not found |
| §V-E Fig.11 | 전체 225개 초기조건 중 223 성공(99.11%). 20회 시간 평균 도표는 전체 253 s, gear insertion 비중 21.8% | 253×0.218≈55.2 s는 보고된 비율에서 얻은 산술 근사. 로봇 팔 이동 포함, 순수 접촉시간 아님. 전체 성공률과 기어 삽입률은 분모·정책이 다름 |

이 자료는 MERL의 실제 장비 연구로서 산업 연구소의 제어/기어 조립 접근을 보여 주나 OEM 양산 셀은 아니다. Fig.10은 원문 PDF의 텍스트/그림 설명으로 확인했으며 페이지 이미지 요청 실패로 힘 컬러바 숫자를 판독했다고 주장하지 않는다. 원시 시계열 및 교정 불확도 not found. https://www.merl.com/publications/docs/TR2024-133.pdf

### 5.3 현장 파일럿과 제조사 사례는 무엇까지 입증하는가

| 사례 | 사용 가능한 공개 관측치 | 측정 불확도/원시자료 및 분모 |
|---|---|---|
| Stellantis Mirafiori, Ibarguren 외 (2025), Robotics 14(5), 56, §8.1 | 작업자 반응 34/37 긍정적, 실제 기어박스 정렬 정량시간 not found | 힘센서가 작업자 조작 인터페이스에 있다는 사실을 접합면 힘 계측으로 대체할 수 없음 |
| 같은 연구 §8의 체결 검증 | 25회×4개 나사, 90/100 정상 체결, 평균 8.79 s/나사, SD 0.43 s, 접근/체결 평균 4.51/4.28 s | 나사 체결의 분모임. 맞물림 성공률·시간·힘으로 전이 금지. 개별 원자료와 교정 불확도 not found |
| ABB torque converter 설치 사례, Technical Data | 셀 사이클 21 s | 실측 반복 수·분포, 개별 삽입 힘, 성공률, 정확한 경계 not found |
| Hirata 전용기, PRESEN-049 pp.3–5 | 회전·재접근·설치 방향과 과정 검출 | 힘·시간·성공률 및 계측 불확도 not found |
| Infineon HybridPACK Drive Fig.10–11, Table 4 | 핀 압입 힘과 이동거리 곡선 및 제품별 운전창 | 실제 파워트레인 축/스플라인의 데이터가 아님; 교정 불확도 및 성공분모 not found |
| NISTIR 8097, Tables 3–5 | 상용 힘 제어 로봇의 독립 계단 응답, 오버슈트 N 및 정착 s | 삽입 완료율 시험 아님; 계측 불확도 not found |

원문: https://www.mdpi.com/2218-6581/14/5/56 ; https://hdl.handle.net/11556/5925 ; https://library.e.abb.com/public/8211576389f244f69c1319172a168d1b/9AKK101130D9227_torquesconverterinstall_forcecontroll_casestudy.pdf?x-sign=FCoA9kV6v+q5cT9J+w7E7vrKNQkCJnxc149IqqQcUoiOEVEoS3WwW3E0NcT5SA8b ; https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf ; https://documentation.infineon.com/atv-high-power/docs/tat1701333118938 ; https://doi.org/10.6028/NIST.IR.8097

### 5.4 측정 결과의 의미와 계측 불확도

현장 MSA에서는 시스템 능력, 측정 프로세스 능력, 제품 분포를 분리한다. 독립 센서의 표시 분해능, 정확도 사양, 교정 불확도, 전체 장착 상태 불확도, 반복 시험의 표준편차는 서로 다른 값이다. 아래 불확도 예산은 NIST TN 1297 및 ISO 22514-7/VDA 5에 기반한 본 보고서 제안이다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.iso.org/standard/89276.html ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021

$$
u_c^2(y)=\mathbf J_y\Sigma_m\mathbf J_y^T,\qquad U_y=k_{\rm cov}u_c(y).
$$

$y$는 계측량(예: N, mm, s), $\mathbf J_y$는 계측 입력에 대한 감도, $\Sigma_m$은 계측 불확도 성분들의 공분산, $u_c$ 표준불확도, $U_y$ 확대불확도, $k_{\rm cov}$ 커버리지 계수. 예를 들어 양자화 간격 $r$인 센서에서 양자화 오차가 구간 내 균일이라는 가정이면 $u_{\rm res}=r/\sqrt{12}$; 계측 결과의 전체 불확도가 이것과 같다는 의미는 아니다.

현장 조립의 계측 능력비를 위한 내부 지표 예:

$$
Q_{\rm int}=100\frac{2U_y}{USL-LSL}\quad(\%).
$$

$USL,LSL$은 허용 규격 상·하한, $U_y$는 동일 단위의 대칭 확대불확도. 이는 전체 불확도 구간 폭을 허용 폭으로 나눈 내부 지표이다. ISO 22514-7/VDA 5가 요구하는 특정 $Q_{\rm MS}$, $Q_{\rm MP}$의 공식·합격값을 전문 검토 없이 이 식과 동일하다고 주장하지 않는다. 해당 계약 기준을 선택한 후 실제 방법에 맞춘다. 단방향 힘 안전 한계 또는 6차원 결합 자세에는 이 단순 양측 비율을 적용하지 않는다.

실측 성공율은 NISTIR 8097 Table 2의 기능 단위 정의를 확장한다.

$$
p_{\rm first}=\frac{N_{\rm first\ verified}}{N_{\rm started}},\quad
p_{\rm stop}=\frac{N_{\rm first\ preventive\ stop}}{N_{\rm started}},\quad
p_{\rm final}=\frac{N_{\rm final\ verified}}{N_{\rm started}},\quad
p_{\rm attempt}=\frac{N_{\rm successful\ attempts}}{N_{\rm all\ attempts}}.
$$

첫 시도와 부품 단위 최종은 서로 다른 분모/단계이며, $N_{\rm started}$는 적격 시작 부품 수, 시도 수는 재시도를 포함한다. 비율은 무차원, ×100하면 %. 예방 정지 부품을 원래 분모에서 제외하지 않는다. 0회 실패, 재시도 후 성공, 관측 종료 시 미완료는 모두 기록한다. https://doi.org/10.6028/NIST.IR.8097 ; https://doi.org/10.20965/jrm.2025.p0434

실제 OEM 양산 환경의 부품별 입력 자세·하중·공급압력·계측 불확도·힘 이력·성공 플래그를 갖춘 공개 동기 데이터셋: **not found**. 공개 그림은 보조 타당성 자료로 등록하되 실제 계수 검증으로 승격하지 않는다. 기존 M103의 NIST·Zenodo 공개 데이터 검토와 중복하지 않는다.

## 6. (e) 결과를 보기 전에 정의하는 현장형 held-out validation

### 6.1 목적과 보류 조건

검증 목적: (i) 생산 계획에서 정렬 지연 및 작업소 점유 예측, (ii) 제품의 실제 안착 판정, (iii) 힘 한계 초과 위험 표식, (iv) 전력/압력 기반 유틸리티 비용을 각각 검증한다. 본 보고서 제안은 NIST의 독립 하중계 성능 시험, VDA 5의 측정 능력 및 안정성, ISO 14253-1의 계측 불확도를 고려한 제품 적합성 사고방식에 근거한다. https://doi.org/10.6028/NIST.IR.8097 ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://www.iso.org/standard/70137.html . 공장 제어의 안전 검증을 이 시뮬레이션으로 대체하지 않는다.

| 단계 | 독립 보정/입력 및 봉인 | 예측 결과 |
|---|---|---|
| P0 계측 적격성 | 독립 센서 교정, 치구 측정 R&R, 시계 동기, 온도·하중·장착 기록 | 불확도 예산과 측정 능력 승인 |
| P1 계수 식별 | 동일 장치 별도 하중-변위/제하/마찰/계단응답 시험, 비접촉 이송 시험 | 모드별 강성·지연·속도·마찰, 적용범위 |
| P2 기능 검증용 보류 세트 | 다른 부품 로트 및 다른 조립 세션, 실제 셀 자세/오차 조합. 훈련에 사용하지 않은 fixture re-clamp 및 교환 조건 포함 | $T_{\rm mate}$, 각 상태 점유시간, $F_z,F_\perp,M,z$, first/final fit 및 정지 |
| P3 독립 파워트레인 시험 | 실제 사용 제품과 설치방향, 실제 작업자 모드/자동 모드, 합격·경계·안전한 예방 정지 조건 | 양산 적용 범위의 독립 실측 검증 |
| P4 운용 확인 | 레시피 변경·보정기 교체·마모 이후 독립 세션 | 기존 검증범위 유지 여부, 재교정 필요 여부 |

P2/P3의 시험 담당자는 실제 결과를 봉인한다. 모델 담당자는 입력 이력, 도면, 이미 별도로 측정한 계수만 보고 예측한다. 결과 공개 전 코드/파라미터/허용오차/예측 파일 해시를 동결한다. 실패 후 수정한 모델은 같은 보류 세트에서 다시 확인할 수 있으나 독립 검증으로 세지 않으며 새 보류군을 만든다. 실제 대상 공장의 P3 데이터 및 합격 판정: **not found**.

### 6.2 구체 held-out case H-M103-PRACTICE-01 (제안, 미실행)

기존 NIST 핀 데이터의 재사용이 아니라 신규 조립기 인수시험 형태로 설계한다. 실제 제품의 규격을 모르므로 다음 수치/범위는 실측 공장 값이 아닌 시험 계획 변수다. 위험한 정렬 실패는 실제 양산 장비에서 강제하지 않으며, 별도 승인된 안전한 시험체/중단 조건을 이용한다. 근거: Eaton 설치 지침과 NIST 시험 방법. https://www.eaton.com/content/dam/eaton/products/transmissions/vehicle-transmissions/installation-guides/eaton-autoselect-autoshift-gen-1-transmission-installation-guide-trig0050-en-us.pdf ; https://doi.org/10.6028/NIST.IR.8097

**대상:** 실제와 동일한 데이텀/스플라인·가이드·보정구가 있는 비파괴 검증 조립 또는 계측 가능한 실물 조립 셀. 실제 제품·레시피가 결정되면 아래 기록 양식을 고정한다.

| 시점/입력 이력 | 사전에 확보할 내용과 단위 | 독립 예측할 값 |
|---|---|---|
| $t=0$ | 실측 개별 치수/간극 mm, 초기 상대 자세 mm/rad, 질량 kg, 무게중심 mm, 온도 °C, 윤활 및 제품 ID, 치구 고정/잠금 | 접촉 전 실제 간극, 초기 포착 여부 |
| $0\le t<t_a$ | 접근 위치/속도 명령 mm, mm/s, 공급 압력 Pa 또는 전력계 동기 기록 W | 최초 접촉 시간 s |
| $t_a\le t<t_b$ | 힘 검출 설정 N, 위치/힘 모드, 허용 스트로크 mm, 보정기 reset 명령 및 lock 제어 | 접촉력 N, 정렬 완료 시간 s, 실제 보정변위 mm |
| $t_b\le t<t_c$ | 스플라인 회전 명령 rad/s, 축 이송 명령 mm/s, 구동 제한 N/Nm, 정체 판정 및 후퇴 시간 설정 s | 각위상 포착, 삽입 깊이 mm, 축/횡력 N 및 토크 Nm |
| 종료 | 목표 안착 깊이 mm, 허용 갭 mm, 사전 정의한 force-distance window 및 timeout, 검사 절차 | 완료/예방 정지/실패/불확정, $T_{\rm mate}$ s, 피크 N, 잔류 갭 mm, 재시도 횟수, 에너지 J |

$t_a,t_b,t_c$는 실제 프로그램의 접촉·탐색·전진 전환 이벤트 또는 알려진 시간 설정(단위 s). 폐루프 시험에서는 미리 확보한 명령 정책을 사용하고 실측 힘에 반응하여 생성된 사후 속도명령을 무조건 입력으로 사용하지 않는다. 필요한 경우 두 별도 시험을 수행한다: (A) 로그된 입력 명령의 물리응답 재생, (B) 피드백을 포함한 전향 예측. B에서는 예측된 힘으로 가상 제어기를 구동한다. A의 합격을 B의 검증으로 대체하지 않는다.

보류 케이스 구성 제안: 사전에 독립 계측한 허용영역을 기준으로 정렬 중앙 및 경계, 다른 회전 위상, 치구 재클램프, 수직/수평의 실제 설치 모드, 보정기 잠금/해제 상태를 블록화한다. 현장에 존재하지 않는 장치 모드를 추가하지 않는다. 중앙값이 좋은 것만으로 경계 조건을 승인하지 않는다. 경계 초과 사례는 안전한 모형 시험대에서 검토한다. 실제 값 및 적합한 샘플 수는 공장 계약·공정 위험이 정해져야 하므로 not found.

### 6.3 사전 오차 예산 및 합격 기준

각 측정량마다 실제 사용 목적에서 허용 오차를 결정한다. 생산능력용 시간은 초, 힘은 N, 갭/깊이는 mm, 각도는 rad, 성공률 차는 percentage point(pp), 에너지는 J 또는 Wh로 단위를 고정한다.

$$
{\rm MAE}_T=\frac{1}{n_T}\sum_{i=1}^{n_T}|\hat T_i-T_i|,\quad
{\rm RMSE}_F=\sqrt{\frac1{n_F}\sum_{j=1}^{n_F}(\hat F(t_j)-F(t_j))^2},\quad
\Delta p=100(\hat p-p).
$$

$n_T$는 완료시간의 정의가 동일하고 실제 관측이 있는 대상 수, $n_F$는 사전 고정한 동기 비교 샘플 수(시간 또는 깊이 기준), $\Delta p$ 단위 pp. 성공품만의 평균 시간으로 전체 장비 점유 능력을 평가하면 안 되므로 실패/정지까지의 점유시간도 전체 시작부품에 대해 별도로 평가한다. 여러 시험의 힘 시계열 RMSE는 개별 시험 통계의 동일 가중 평균 등 분모 규칙을 미리 선택해 오래 걸린 실패시험이 임의로 가중되지 않게 한다. 이는 NISTIR 8097의 기능/제어 지표 및 위 Yamashita 시험의 정지 분류를 반영한 본 보고서의 평가 계약이다. https://doi.org/10.6028/NIST.IR.8097 ; https://doi.org/10.20965/jrm.2025.p0434

| 검증 기준 | 사전 선택 방법 | 합격 판정 예시(제안, 표준 지정값 아님) |
|---|---|---|
| $\varepsilon_T$ (s) | 생산계획의 병목/인원/자원 점유 결정을 바꾸지 않는 최대 허용 오차를 담당자가 결정. 외부 틱 양자화·시계·입력·모델 오차에 예산 배분 | 전체 점유 MAE의 상한이 예산 이하, 완료시간 별도 보고 |
| $\varepsilon_F$ (N) | 실제 제품 손상·장치 하중 제한에서 정상 힘 대비 여유와 허용 과소예측을 배분, 교정·정지지연 포함 | 위험한 힘 과소예측 상한 검증; 평균으로 피크를 상쇄하지 않음 |
| $\varepsilon_g,\varepsilon_z$ (mm) | 기능상 안착 갭/깊이 여유에서 불확도와 모델 오차를 배분 | 실제 규격 대비 guard band 적용, 불확정은 별도 검사 |
| $\varepsilon_p$ (pp) | first pass·최종 성공·정지의 품질비용 및 허용 오류를 사전 선언 | 신뢰구간이 동등성 한계 안, 거짓 합격 별도 상한 |
| $\varepsilon_E$ (J) | 전력/공기 비용 계산에서 허용되는 오차를 현장 에너지 측정 능력과 함께 결정 | 사전 경계의 통합 에너지 오차 검증 |

제품 적합성 판정에서 ISO 14253-1은 불확도를 고려할 것을 요구한다. 이를 참고한 보수적 **내부** 검증 가드밴드 예는 다음과 같다.

$$
e=\hat y-y,\quad u_e^2=u_{\rm pred}^2+u_{\rm meas}^2-2\operatorname{Cov}(\hat y,y),\quad U_e=k_{\rm cov}u_e.
$$

$$
|e|+U_e\le \varepsilon_y\ \Rightarrow\ \mathrm{pass};\qquad
|e|-U_e>\varepsilon_y\ \Rightarrow\ \mathrm{fail};
$$

나머지는 indeterminate. $u_e,U_e,\varepsilon_y$는 해당 관측량의 단위. 공통 계측 입력이 있을 때 공분산을 고려한다. 통계량을 검증할 경우 표본 불확도까지 포함하고, 여러 출력의 전체 합격 조건 및 신뢰수준을 먼저 선언한다. 위 공식은 단순 대칭 오차·양측 예산에 대한 내부 제안이지 ISO 14253-1의 모든 결정 규칙을 대체하지 않는다. 안전 한계는 한쪽 위험을 기준으로 별도 판정한다. 근거: https://www.iso.org/standard/70137.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

독립 부품당 베르누이 성공을 가정할 때, 무실패 시험 $n$회에서 한쪽 정확한 하한은 $p_L=\alpha^{1/n}$이다($1-\alpha$ 신뢰수준). 예를 들어 **가정한** 요구 하한 0.99 및 $\alpha=0.05$이면 $n\ge\lceil\ln(0.05)/\ln(0.99)\rceil=299$회. 이는 수학적 유도이며 M103의 실제 승인 표본 수 또는 AIAG/VDA의 지정값이 아니다. 같은 로트·장비·작업자에 의한 상관이 있을 때 독립성 가정이 깨진다. 성공/정지/실패의 실제 계측 분모를 제공하는 자료: https://doi.org/10.20965/jrm.2025.p0434 ; https://www.merl.com/publications/docs/TR2024-133.pdf

### 6.4 공개 사례의 보류 검증 가능 여부

| 공개 자료 | 활용 가능 | 불가/미확인 |
|---|---|---|
| Yamashita 외 2025 Fig.16/Table 2 | 보류 결과를 받기 전 사전 계획의 참고, 3가지 결과 상태 설계, 힘 특징의 그림 비교 | 이미 공개 집계를 읽었으므로 독립 blind 검증 아님. 입력별 시계열 및 계수 not found |
| MERL 2024 Table III/Fig.10–11 | 파지 오차·기어 조립 단위의 성공률 및 시간 경계 점검 | raw force/torque/time 파일·개별 초기조건 및 교정 not found |
| NISTIR 8097 Tables 3–5 | 동일한 독립 시험 방법을 재현, 단조 1차 힘 모델의 오버슈트 한계 확인 | 본 조립의 검증 데이터 아님, 공개 집계 사후 확인 |
| ABB·Hirata | 셀 및 전용기 작업 경계, 구현 방식, 정격 시간 sanity check | 동기 입력–힘–성공 원시자료 not found |
| H-M103-PRACTICE-01 신규 시험 | 진정한 보류 검증 가능 | 미실행. 실제 입력 이력, 출력 및 불확도 not found |

출처: https://doi.org/10.20965/jrm.2025.p0434 ; https://www.merl.com/publications/docs/TR2024-133.pdf ; https://doi.org/10.6028/NIST.IR.8097 ; https://library.e.abb.com/public/8211576389f244f69c1319172a168d1b/9AKK101130D9227_torquesconverterinstall_forcecontroll_casestudy.pdf?x-sign=FCoA9kV6v+q5cT9J+w7E7vrKNQkCJnxc149IqqQcUoiOEVEoS3WwW3E0NcT5SA8b ; https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf

## 7. 현장·학술 간 차이 및 이산시간 구현 판정

### 7.1 어떤 모델을 채택할 것인가

기존 M103의 접촉 물리 구조를 폐기할 이유는 없다. 현장 측면에서 추가하는 것은 **구속의 종류, 장치의 정격과 실제 측정 계수의 차이, 제어 모드 전환, 검사 및 예방 정지**이다. 단순 $T=a+b\,e$와 같은 고정 시간 회귀는 작업소의 특정 제품·레시피에서만 경험적으로 사용할 수 있다. 다음의 상태기계가 우선이다.

$$
z_{k+1}=z_k+v_{z,k}\Delta t,\qquad
\phi_{k+1}=\phi_k+\omega_k\Delta t.
$$

$z$ mm, $v_z$ mm/s, $\phi$ rad, $\omega$ rad/s, $\Delta t$ s. 매 스텝의 $v_z,\omega$는 그 시점의 PLC 레시피, 접촉 평형, 위상·한계 검사와 전환 조건이 결정한다. 특정 힘에서 정지 후 회전만 하는 모드($v_z=0,\omega\ne0$)와 후퇴 모드($v_z<0$), 외부 개입 대기를 지원한다. 힘을 감지하고도 정지 지연을 무시하는 이상적 instantaneous stop은 검증 범위 밖일 수 있다. 실제 제품에서의 선형 감속식·스플라인 탐색속도 및 각 허용창은 not found. 근거: https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf ; https://doi.org/10.20965/jrm.2025.p0434 ; https://documentation.infineon.com/atv-high-power/docs/tat1701333118938

| 현장과 간단 학술모형의 차이 | 모델 변경 | 근거 |
|---|---|---|
| 일반 원통의 무부하 반복성 vs 실제 다핀·치형·실·중량 | locator constraint mask, spline/seal 단계, 실제 장착 하중과 방향 | https://www.carrlane.com/engineering-resources/technical-information/manual-workholding/locating-devices/locating-pins ; https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf |
| 하나의 선형 강성 vs 잠금/해제·패드·스트로크·과부하 | 모드별 K/B, 장치별 동시 하중 한계와 reset | https://www.ati-ia.com/products/compliance/compensator_specifications.aspx ; https://www.ati-ia.com/products/compliance/compensator_product_desc.aspx |
| 성공/실패 이진 분류 vs 예방 정지 및 검사 불확정 | 완료/정지/실패/불확정, 회복 및 작업자 호출 | https://doi.org/10.20965/jrm.2025.p0434 ; https://www.iso.org/standard/70137.html |
| 접촉 시간 vs 셀 전체 작업시간 | 장비·작업자·치구 점유의 중첩/병렬 제어 | https://www.aumann.com/en/services/industry-solutions/e-mobility-automotive/transmission/transmissio-gear-differentials ; https://doi.org/10.3390/robotics14050056 |
| 최대 힘 및 정상상태만 vs 실제 제어 오버슈트 | 힘 피크, 지연, 정착, 대역폭과 제어전환 | https://doi.org/10.6028/NIST.IR.8097 ; https://documentation.infineon.com/atv-high-power/docs/tat1701333118938 |
| 정격을 참값으로 사용 vs 실측 계수와 측정 능력 검수 | evidence_type 및 교정/불확도/유효범위 | https://www.iso.org/standard/89276.html ; https://www.aiag.org/training-and-resources/manuals/details/MSA-4 |

### 7.2 데이터 계약과 저장/복구

| 객체 | 필드 예시 (모델 제안) |
|---|---|
| Geometry | component_id, revision, datum_frame, locators {type, constrained_axes, actual_clearance}, spline_phase_set, seal_contact_region, seat_depth, gap_limit |
| Tooling | fixture_id, lock_state, preload, load_orientation, compliance_center, K_by_mode, B_by_mode, max_motion, load_envelope, pressure_reset, calibration_id |
| Controller | recipe_id, approach_speed, search_path, rotary_profile, contact_threshold, force_window, detection_delay, stop_delay, settle_band, timeout, retry_limit, operator_assist_policy |
| Metrology | sensor_id, frame, units, timestamps, calibration, uncertainty, bandwidth/filter, pose_R&R, independent_seat_measurement |
| State | time, relative_pose, phase, active_features, contact_wrench, actual_deflection, phase_progress, retry_count, pending_stop, lock_state, operator_busy, energy_meter, part_fixed_errors, RNG_state |
| Outputs | mate_time_s, occupation_time_s, first_pass, final_pass, prevented_stop, verified_gap_mm, peak_force_N, torque_Nm, energy_J, censored, damage_suspected, outside_envelope |
| Evidence | source_url, source_location, evidence_type, measurement_conditions, calibration_id, uncertainty, validation_case_id, validity_window, missing_fields |

동일 부품의 재시도에서 제조 편차와 치구 고정 편차를 다시 뽑지 않는다. 실제로 재클램프 또는 제품 교체가 발생한 경우에만 대응되는 상태를 변경한다. 힘 제한, 대기시간, 잠금 상태, 과부하·미안착 판정이 저장·복구 이후 동일하게 이어지게 한다.

외부 공장 틱과 내부 접촉 이벤트 시간은 분리한다. 외부 틱만으로 이벤트를 반올림하면 $0\le\lceil T/\Delta T\rceil\Delta T-T<\Delta T$ (s)의 단순 양자화가 발생한다. M103의 실제 공장 틱은 사용자 자료상 확정되지 않았으며 물류판의 30초를 그대로 적용하지 않는다. ABB의 21초 셀 사양, Yaskawa의 5초 결합 예는 세부 시간 해상도가 중요함을 보여 준다. 출처: https://library.e.abb.com/public/8211576389f244f69c1319172a168d1b/9AKK101130D9227_torquesconverterinstall_forcecontroll_casestudy.pdf?x-sign=FCoA9kV6v+q5cT9J+w7E7vrKNQkCJnxc149IqqQcUoiOEVEoS3WwW3E0NcT5SA8b ; https://www.yaskawa.co.uk/robotics/hardware-accessories/seriesdetail/serie/force-sensor-motofit_11282

### 7.3 작동 영역, 실패/승격 조건

아래는 공통 엔진의 모델 적용 계약 제안이다.

| 조건 | 처리 |
|---|---|
| 양의 유효 간극, 소각, 실제 지지/하중 범위 안, 시험된 저속 레시피 | 준정적 접촉·장비 레시피 모델 사용 |
| 장치 정격 변위/하중/모멘트/중량 초과 또는 동시 한계 불명 | outside_envelope, 설비 승인/정밀 모델 전환 |
| 음의 간극·영구 변형·열간 조립·실 압축 지배 | 별도 압입/실/열 모델, 결합 시간의 모형을 혼용하지 않음 |
| 수평 자세에서 탄성패드 처짐·잠금 변경·온도 이력 | 해당 장치의 독립 측정 필요. 미계측이면 provisional |
| 충돌, 높은 오버슈트, 감쇠/지연 미계측 | 동역학 및 실제 제어 응답 모델로 승격. 힘 피크 미검증 상태 |
| 각 위상·다핀·오일펌프 결합상태 불명 | 단일 축/홀 모델로 완료 처리하지 않음 |
| 힘–변위 창을 통과했으나 독립 검사 미실시 | predicted_seat 또는 indeterminate, 실제 검증된 양품과 분리 |
| 실제 셀 데이터 없는 제품/설비 조합 | scenario-only; 실제 검증 완료로 표시하지 않음 |

근거: ATI 장치 한계 https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx ; https://www.ati-ia.com/products/compliance/compensator_product_desc.aspx ; Hirata https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf ; NIST https://doi.org/10.6028/NIST.IR.8097 ; Infineon https://documentation.infineon.com/atv-high-power/docs/tat1701333118938 ; ISO https://www.iso.org/standard/70137.html

## 8. 조사 한계 및 등록 권고

이번 조사에서 실제 양산 조립 사례와 벤더 정격·설치/검사 실무·산업 실험을 추가했으나, **같은 파워트레인 결합 셀에서의 실제 개별 공차, 초기 자세, 제어명령, 공급압력/전력, 힘–깊이 시계열, 성공 여부와 독립 교정 불확도**를 모두 포함하는 공개 원자료는 not found. ABB의 21초는 벤더 표의 셀 사이클, ATI 값은 제품별 정격, Yamashita의 81.7%는 특정 감속기 실험의 완료율이며 서로 이어 붙여 특정 OEM의 시뮬레이터 정확도라고 주장할 수 없다.

- 기존 보고서를 GitHub master에서 확인하고 사용 출처 목록과 장절을 검토했다. 이번 보고서에서 기초 ISO 및 NIST 불확도 등 몇몇 기존 출처는 식의 정의를 위해 필요한 만큼 재사용했다. 주요 현장 사례 및 벤더·품질 표준은 새로 조사했다.
- 원문 확인은 공개 공식 페이지, 매뉴얼 및 논문의 표·그림 위치·본문을 중심으로 이루어졌다. Yamashita p.441 및 DTNA p.20의 PDF 이미지는 확인했다. ABB, Hirata, Eaton, MERL, NISTIR 8097의 해당 PDF 스크린샷 요청은 일부 실패하여 본문 추출에 의존했다. MDPI 직접 열기의 429 제한은 §1.1에 기록했다. 센서 교정 성적서·개별 원시행을 다운로드하여 재계산하지 않았다.
- ISO·VDA·AIAG·ASTM 등의 유료 전문을 열람하지 않았다. 공개 초록/설명 범위만을 근거로 표준의 역할을 규정했으며, 장비별 합격 값이나 표준 전문의 미확인 세부 공식은 not found로 남겼다.
- 벤더 표의 모든 수치는 해당 모델과 문서 판본에 묶어 저장하며, 교정과 입력 조건이 불명확한 경우 nominal/specification 상태로 둔다. 실제 제어 및 안전 파라미터는 승인된 장비 레시피에서 얻고, 본 보고서의 설명 또는 예시 숫자를 안전 한계로 사용하지 않는다.
- 최종 등록 판정: 공정 구조 및 현장형 계측/검사 계약은 채택 권고. 장치 계수는 모델별 정격 후보 또는 실측 보정 후 사용. 실제 파워트레인 결합 시간과 성공률의 예측 정확도는 미검증. 신규 보류 검증 계획 H-M103-PRACTICE-01은 제안이며 아직 실행하지 않았다.

## 9. 최종 표 — 현장 실무·표준·벤더 관점에서 우리 모델에 달라지는 점

| ID | 우리 사례에 적용할 변경 | 직접 근거 URL |
|---|---|---|
| M103-P01 | ABB 21 s를 셀 경계의 벤더 사례로만 등록하고 정렬/삽입/취급/검사 시간 분리 | https://library.e.abb.com/public/8211576389f244f69c1319172a168d1b/9AKK101130D9227_torquesconverterinstall_forcecontroll_casestudy.pdf?x-sign=FCoA9kV6v+q5cT9J+w7E7vrKNQkCJnxc149IqqQcUoiOEVEoS3WwW3E0NcT5SA8b |
| M103-P02 | 스플라인·오일펌프·실의 개별 결합, 수평/수직 설치, 회전·후퇴·재접근과 안착 이전 체결 금지 | https://www.hirata.co.jp/burger_editor/burger_editor/dl/en_torque_converter_insertion_machine.pdf ; https://www.eaton.com/content/dam/eaton/products/transmissions/vehicle-transmissions/installation-guides/eaton-autoselect-autoshift-gen-1-transmission-installation-guide-trig0050-en-us.pdf |
| M103-P03 | 원형/diamond/floating locator의 실제 구속 축, 치구 구매공차·실측·부품 공차 분리 | https://www.carrlane.com/engineering-resources/technical-information/manual-workholding/locating-devices/locating-pins ; https://www.carrlane.com/engineering-resources/fixture-design-principles/locating-clamping-principles/ctl ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD00001187.2019-08.EN.pdf |
| M103-P04 | 로봇 정격 반복성 외에 실제 장착 하중·작업 자세·경로 오차·안정화 시간을 측정 | https://library.e.abb.com/public/a7f58150cc384bb0970ee4afc09ae33b/3HAC044265%20PS%20IRB%206700-en.pdf?x-sign=C27Kjz4tplXLHSxgkd%2Bh0S7R0FZruMuKKYOiXfj%2BNjjCoZxz%2BONZkA%2ByZXnNGcpl ; https://www.iso.org/standard/22244.html |
| M103-P05 | ATI 모델별 횡/각강성, 허용하중, 보상량, 잠금, 수평 처짐을 별도 필드; 정격을 동시 보장으로 사용하지 않음 | https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx ; https://www.ati-ia.com/products/compliance/compensator_product_desc.aspx |
| M103-P06 | SCHUNK 등 보정기 유형별 자유도, 취급하중 및 압력/잠금 상태를 명시 | https://schunk.com/us/en/automation-technology/compensation-units/age-xy/age-xy-050-p/p/000000000000324451 ; https://schunk.com/us/en/automation-technology/compensation-units/age-xy/age-xy-063/p/000000000000324463 |
| M103-P07 | 제품별 실제 마찰 및 모드별 강성·감쇠를 독립 시험하고 조건별 근거를 보관 | https://store.astm.org/standards/g115 ; https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx ; https://www.iso.org/standard/44661.html |
| M103-P08 | 힘–변위/토크–각도 창, 검사 결과와 제품별 원시 곡선 저장; 정렬과 압입 분리 | https://www.kistler.com/GB/en/force-displacement-measurement/C00000111 ; https://www.ethercat.org/en/products/BFF6B884834142898BDFE847F4433302.htm ; https://documentation.infineon.com/atv-high-power/docs/tat1701333118938 |
| M103-P09 | 힘 제어의 피크·정착·정지지연과 외부 독립 계측, 단조 응답의 적용한계 | https://doi.org/10.6028/NIST.IR.8097 ; https://nvlpubs.nist.gov/nistpubs/ir/2015/NIST.IR.8097.pdf |
| M103-P10 | 첫 시도 완료·예방 정지·실패·재시도 최종 품질의 분모 구분; 감속기 81.7% 완료/18.3% 정지 사례 | https://doi.org/10.20965/jrm.2025.p0434 ; https://www.jstage.jst.go.jp/article/jrobomech/37/2/37_434/_pdf |
| M103-P11 | 작업자 지원형 셀, 파지/이송 및 기어 정렬의 시간·성공률을 각각 검증 | https://doi.org/10.3390/robotics14050056 ; https://www.merl.com/publications/docs/TR2024-133.pdf |
| M103-P12 | 전력/압력·유량→실제 구동력→접촉과 깊이→완료/시간/에너지 경로를 계측하고 미확인 효율을 상수화하지 않음 | https://www.kuka.com/en-us/industries/automotive/assembly-and-test-systems ; https://www.ati-ia.com/products/compliance/Compensator_specifications.aspx |
| M103-P13 | 측정 능력과 전체 불확도, 규격 근처 불확정 판정 및 사전 허용치 설정 | https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/70137.html |
| M103-P14 | 입력/계수/검증 허용치 봉인 후 새 로트 및 세션에서 H-M103-PRACTICE-01 독립 평가; 양산 raw data not found 상태 유지 | https://doi.org/10.6028/NIST.IR.8097 ; https://www.iso.org/standard/89276.html ; https://doi.org/10.20965/jrm.2025.p0434 |
