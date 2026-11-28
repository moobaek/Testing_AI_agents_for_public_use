---
id: M127-webgpt-data
question_id: M127
domain: manufacturing-processes
source: webgpt-data
title: 부품 제전의 전위 감쇠와 이온 균형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_IONIZE 행의 공정 모델·실측 연결 한계
---
# M127 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M127 연구보고서 — 도장 전 제전 후 잔류 정전하: 재사용 가능한 증거와 검증 자산

조사일: 2026-11-29. 범위: 배터리, 금속 가공, 코팅, 조립·취급 제조 시뮬레이터의 공기 이온화 제전 단위 공정. 이번 시각은 일반적인 제전 이론의 재설명이 아니라 공개 관측 자료, 벤치마크, 코드, 라이선스, 재현성 및 증거의 부족에 초점을 맞춘다.

기존 보고서를 GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M127/webgpt.md 에서 직접 읽었다(읽은 blob SHA 6c885d837cbaacef21f295db7771911cfafadab8). 기존 Crowley 등(2004), Noras·Pritchard(2006), Bae(2023), Ohsawa(2005)의 수치 및 이론은 반복하지 않고, 새 자료를 우선한다. 표준과 공통 모델은 데이터의 의미를 맞추는 데 필요한 정도만 인용한다. 딥리서치는 사용하지 않았다.

판정: **확립**은 정의·보존법칙·해당 실험에서 확인한 관측, **관행**은 표준 시험 또는 제조사 계측 관행, **조건부**는 제한된 실험 장치에서 확인된 경향 또는 해석, **제안**은 우리 구현·검증 설계, **not found**는 이번 조사에서 찾지 못했거나 열람·검증하지 못한 자료를 의미한다. 공개 열람과 오픈 라이선스는 다르며, 계산 데이터와 실측 데이터도 다르다.

## 0. 결론 및 증거 지도

**새로운 발견은 장치별 감쇠시간의 공간 분포, 그리드 유무에 따른 감쇠·유도전압 변화, 압력·주파수의 상호작용을 시험하는 실제 그림/수치와, 유체-포아송 해석기용 공개 계산 재현 패키지가 존재한다는 것이다.** 그러나 공개 데이터만으로 실제 도장 부품의 잔류 자유전하 정확도가 검증됐다고 판정할 수는 없다.

| 우선순위 | 자산 | 증거 등급 | 사용처 | URL |
|---|---|---|---|---|
| P1 | Desco Trustat TB-8002 Fig.6–7 | 제조사 대표 실측, 표준형 판 위치별 시간 | 위치 지도·미도달 처리·양극성 | https://www.descoindustries.com/PDF/TB-8002.pdf |
| P1 | Yamaguchi 등(2020) | 학술 실험, 압력·주파수·전압·파형 | 단일 계수의 유효 범위·유도 보정·유틸리티 | https://doi.org/10.34377/aps.28.2_76 |
| P1 | Yamaguchi 등(2022) | 학술 실험, 그리드 유무 | 차폐 효과와 유도전압 분리 | https://doi.org/10.34342/iesj.2022.46.5.199 |
| P2 | Yoshimizu 등(2012) | 학술 실험, 공간 전류밀도 | 이동 부품·공간 분할 | https://www.iesj.org/content/files/pdf/papers/36/36-5-297.pdf |
| P2 | Plong-ngooluam 등(2016) | 학술 실험, 분할판 오프셋 | 단일 평균 오프셋의 한계 | https://doi.org/10.1016/j.procs.2016.05.047 |
| P2 | Wakatsuki·Sugimoto(2018/2019) | 학술 실험, 이동 롤 | 초기/최종 전위와 이동속도 관계, 수동형의 한계 | https://doi.org/10.2486/indhealth.2018-0047 |
| P2 | Bae(2023) 기존 보고서에 이미 있음 | 감쇠와 오프셋이 함께 있는 표 | 기존 데이터 유지(중복 수집 금지) | https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf |
| P3 | FEDM 패키지 | 오픈 코드 및 계산 CSV | 수치 해석 검증 | https://doi.org/10.34711/inptdat.668 |
| P3 | Bagheri 등 6코드 비교 | 오픈 계산 벤치마크 | 격자/시간 수렴 시험 | https://www.inptdat.de/dataset/comparison-six-simulation-codes-positive-streamers-air |
| P3 | Modelica MSL / ngspice | 오픈 회로 실행기 | 축약식 구현 교차 검증 | https://github.com/modelica/ModelicaStandardLibrary ; https://ngspice.sourceforge.io/ |

우리 프로젝트의 권고는 **표준형 CPM 대리물의 부호별 감쇠·오프셋 모델을 먼저 구현하고, 위치별 계수 지도와 검열 관측을 지원하며, 현장 실측으로 승격하는 것**이다. 일반적인 물리 실행기로 전하보존·시간갱신을 검증하는 것과 실제 설비 계수 및 부품 전하를 검증하는 것을 별도 판정한다.

## 1. 재사용 데이터의 시험 경계와 관측 규격 — (a)

### 1.1 하나의 레코드는 무엇을 뜻하는가

가정: 도장 전 별도의 제전 구역, 장치가 정해진 상태에서 작동하고 부품의 자세와 지그·접지 상태를 알 수 있다. 도료의 의도된 대전, 도막 형성, 먼지 제거 및 도장 안전인증은 별도 공정이다. 표준형 금속판의 측정 결과를 절연 부품의 자유전하량으로 직접 치환하지 않는다. IEC 61340-4-7의 적용 범위에는 인화성 물질 등과 관련한 이온화기 사용이 포함되지 않는다. 근거 https://webstore.iec.ch/en/publication/68397 ; https://webstore.iec.ch/en/publication/76893 .

IEC 61340-4-7:2025 §4–5, Table 1 및 ANSI/ESD STM3.1-2024의 시험 정의(관행·표준): 표준판은 15.0±0.1 cm 정사각형, 회로 포함 정전용량 20±2 pF. 양/음 초기전위 ±1000 V에서 같은 극성 ±100 V까지의 첫 감쇠시간을 각각 측정하고, 순간 접지 후 고립시킨 판의 오프셋을 별도 기록한다. 펄스형의 피크 오프셋은 별도 관측량이다. 장치 조정 없이 동일 조건에서 감쇠와 오프셋을 측정한다. 12개 위치의 작업대 시험과 공기속도·온습도 기록은 공간 지도를 구축하는 데 적합하다. 공개 표준 미리보기 https://standards.iteh.ai/catalog/standards/sist/616771be-5d9b-453d-b88b-d5fab1fb7d59/sist-en-iec-61340-4-7-2025 ; 발행처 https://www.esda.org/store/standards/product/264/ansiesd-stm3-1-2024/ . 전체 유료 표준 원문을 구매·열람한 것은 아니다.

다음은 데이터 레코드의 **제안**이다. 계측방법의 근거는 위 표준 및 Yamaguchi 등(2020) Fig.1–3, https://www.jstage.jst.go.jp/article/aps/28/2/28_76/_pdf/-char/ja ; 현장 계측기 예시는 Desco TB-3090 https://www.descoindustries.com/PDF/TB-3090.pdf 이다.

| 필드 | 단위·정의 | 확보 방식 |
|---|---|---|
| run_id, part_id, region_id, equipment_id | 식별자 | 판/부품·회차·위치·장치 구분 |
| V0, V(t), Vend | V, 접지 기준 부호 있는 전위 | CPM 또는 부품 형상에 대해 교정된 비접촉 계측, 초기와 출구 동일 자세 |
| Bmean, Bpeak_min/max | V | 독립 0 V 시작 오프셋 시험; 평균/피크와 시간창을 기록 |
| Vstart, Vstop, D+, D- | V, s | 원 논문의 실제 임계 정의 및 양극성 첫 도달시간 |
| censored, observation_window | bool, s | 측정 창 내 도달하지 못하면 우측 검열 |
| C, I(t) | F, A | 판 정전용량 교정, 편향판 I–V 시험 또는 독립 전류 계측 |
| emitter_distance, lateral_position, sensor_gap | m | 이온화기-판 거리와 계측기-부품 거리를 분리, 좌표 기준 포함 |
| local_air_speed, air_direction | m/s, 방향 벡터 | 판/부품 위치의 실측, 팬 명목 유량과 구별 |
| gas_flow, pressure | m³/s, Pa | 공기 유량 기준 상태, 게이지/절대 압력 및 계측 위치 |
| RH, T | %, K | 환경 센서 실측 및 불확도 |
| exposure_time, line_speed, pose | s, m/s, 자세 | PLC/엔코더 동기 및 ON/OFF·이동 이력 |
| voltage_waveform, frequency, duty, power | V, Hz, 무차원, W | 장치 모드 및 실입력 전력; 인가 전압과 잔류 전위를 분리 |
| fixture, shield, material | ID | 개방/후면/홈/지그/접지, CAD 및 재료 버전 |
| uncertainty, provenance | 단위별 | 계측기 ID, 교정, 반복성, 원본 URL/페이지·그림, 자료 해시, 권리 |

예를 들어 고정 길이 L[m]의 구역을 속도 v[m/s]로 이동하면 노출시간 t=L/v[s]이다(정의로부터 유도). 변속 시에는 실제 경로와 노출의 시간 교집합을 사용한다. 전력 P(t)[W], 체적유량 Q(t)[m³/s]를 시간으로 적분해 E_el[J], W_air[m³]를 얻고 처리 부품 수 N_parts로 나눈다. 공급전력·압축공기 소비에서 중화 전류로 곧바로 환산 가능한 보편 효율은 **not found**. 장치의 명목 팬 유량과 부품 위치의 풍속은 서로 다른 물리량이다(실제 풍속 분포 예: Yamaguchi 등 2020, Fig.2, 위 URL).

## 2. 새 공개 실측 자산 — (c), (d)

### 2.1 D01 — Desco/Trustat 작업대 위치별 감쇠 지도

출처: Desco Industries Inc.(2016), Trustat Bench Top Ionizer, User Guide TB-8002, 5 pp., p.4 Fig.6 및 p.5 Fig.7, Specifications. https://www.descoindustries.com/PDF/TB-8002.pdf . 학술 심사 논문이 아닌 제조사 기술문서이며 저작권 표기 있음.

획득: PDF 무료 열람. 도식의 TP1–TP12 옆 원문 텍스트에서 시간을 추출한다. 원시 수치 파일, 반복별 전압 시계열, 명시적 개방 데이터 라이선스는 **not found**. 파일은 5쪽, Fig.6과 7에서 각각 12위치×2극성, 총 48 감쇠 관측(그중 검열 8개; 40개 숫자). 이는 그림에 제시된 측정 결과 개수이지 48개의 독립 반복 실험이라는 뜻이 아니다.

조건: 펄스 DC 장치 04622/04623 계열, 제조사 명목 77 CFM 단일속도 팬, 12인치 격자 간격(0.3048 m, 단위 환산), 두 전원 구성의 대표 시험값. 실제 펄스 설정 및 위상, 개별 위치 풍속·온습도, 판 용량의 실제 교정값은 **not found**. 설명에 명시된 전원 구분 그대로 유지한다. 입력 전원 주파수를 이온 펄스 주파수로 동일시하지 않는다.

| 위치 | 120/220 VAC, 60 Hz D+ / D- [s] | 100 VAC, 50 Hz D+ / D- [s] |
|---|---:|---:|
| TP1 | >60 / >60 | >60 / >60 |
| TP2 | 1.0 / 1.1 | 1.1 / 1.3 |
| TP3 | >60 / >60 | >60 / >60 |
| TP4 | 40.4 / 47.1 | 42.7 / 48.1 |
| TP5 | 2.6 / 3.3 | 3.2 / 3.7 |
| TP6 | 26.3 / 34.6 | 51.4 / 56.2 |
| TP7 | 12.4 / 21.5 | 14.5 / 17.3 |
| TP8 | 4.9 / 6.0 | 5.7 / 6.7 |
| TP9 | 14.3 / 16.6 | 27.4 / 34.3 |
| TP10 | 12.3 / 13.5 | 14.9 / 15.0 |
| TP11 | 7.3 / 9.8 | 9.1 / 10.7 |
| TP12 | 11.9 / 15.1 | 20.8 / 24.0 |

모든 수치: 원본 TB-8002 Fig.6–7 https://www.descoindustries.com/PDF/TB-8002.pdf . 도식 원문 텍스트의 위치/극성 순서를 맞췄다. PDF 페이지 스크린샷 요청은 캐시 오류로 실패했으므로 원본 이미지와 별도의 눈 대조가 필요하다. 양극성 ±1000→±100 V의 표준형 정의는 IEC/ESDA 근거이며, 이 자료의 정확한 임계 설정은 그림 자체에 별도 상세 기록되지 않았다. 정량 역산은 동일 정의를 가정할 때만 가능하다.

p.5 사양에는 중앙 전방 12인치에서 오프셋 통상 ±10 V, 최대 ±25 V(65–80°F, RH 15–65%), 장치 전력 15 W가 명시된다. 이것은 **실제 각 TP의 부호 있는 오프셋 관측이 아니라 제조사 사양**이다. 위치별 B, 반복별 값, 시험 중 교정증서 및 측정 정확도는 not found. 제조사가 대표값이라고 명시하므로 품질 보증·모든 설치 조건의 유효 범위로 확대하지 않는다. 출처: 동일 PDF p.1, p.4–5.

도입 가치: 공간의 중앙 경로 TP2,5,8,11과 측면 경로의 차이, 먼 거리의 변화, 검열된 영역을 시험한다. 60 Hz 표에서 TP2의 D+=1.0 s인데 TP1은 >60 s이고, 같은 세 번째 열 TP7=12.4 s와 TP8=4.9 s이다. 고정된 단일 계수는 이 자료를 재현할 수 없다. 이 자료는 공간 효과의 실측 증거이지 지그 차폐만을 분리한 실험은 아니다.

비교 자산: Desco(2018), Bench Top Blower Ionizer TB-2016, 6 pp., Figs.7–9(12위치×2극성×3전원 구성=72 표시값). 고속 팬, 필터 없음, 공장 환경의 대표 실측. https://www.descoindustries.com/pdf/tb-2016.pdf . 원본 그림 스크린샷도 실패했고 웹의 그림 구조 추출 텍스트만 확보했으므로 이번에는 D01과 병합하거나 이 숫자들을 확정 데이터로 전사하지 않는다. 위치별 B/원시 CSV/교정성적서/오픈 라이선스 not found. 독립 모델 제품군의 보조 검사 후보이다.

### 2.2 D02 — 공기압·주파수·전압의 교차 실험

Shinichi Yamaguchi, Katsuya Kubo, Kakeru Uch imido(논문 표기 UCHIMIDO), Katsuyuki Takahashi, Koichi Takaki, Hidemi Nagata(2020), *Influence of Applied Voltage and Frequency on Electrostatic Elimination Using AC Corona Ionizer*, Journal of IAPS / プラズマ応用科学 28(2), 76–82, https://doi.org/10.34377/aps.28.2_76 . 원문 7쪽, 524K로 표시, 공개 PDF https://www.jstage.jst.go.jp/article/aps/28/2/28_76/_pdf/-char/ja .

원문 §2–3의 조건: 150×150 mm 금속판, 측정회로 포함 21.8 pF, 전극-판 100 mm, 10 Hz–5 kHz, 압축공기 압력 7–20.3 kPa, 정현파 기본 8 kV peak-to-peak, 일부 비교는 다른 인가전압. ±1.1 kV까지 대전한 뒤 ±1000→±100 V로 측정. 제전 이후 B=0이 되도록 인가 바이어스를 조정했다. 계측회로와 유도 제거용 별도 검출 구조는 Fig.1–3 및 p.78에 제시된다.

| 원본 위치 | 데이터 내용 | 우리 모델에서 검증하는 것 |
|---|---|---|
| Fig.2 p.77 | 위치별 풍속 | 공급압력과 현지 풍속 분리 |
| Fig.7–10 pp.78–79 | 판 전위/유도 보정 파형, 반주기 전하, 전류 및 방전전력 | 전압 관측 보정, 전류-전력 독립 확인 |
| Fig.11 p.80 | 감쇠 시간파형 예시 | 지수형 후보의 형태 및 유도 성분 |
| Fig.12 p.80 | 여러 인가전압·주파수에서 양·음 감쇠 | 극성 및 설정 의존 k |
| Fig.13 p.80 | 0 V 균형을 만드는 인가 바이어스 | 보정 제어의 설정값; B와 혼동하지 않음 |
| Fig.14 p.80 | 7개 압력 범주에서 주파수별 양·음 감쇠 | 단일 f 또는 풍량 스케일링의 실패 조건 |

출처: 위 PDF §2–3.2. Fig.14의 압력 범주 7, 8, 9.3, 12.5, 13.3, 14.2, 20.3 kPa. 두 극성의 곡선이 있으나 곡선 점의 전체 개수와 반복별 데이터는 not found. Fig.12 관련 본문은 측정 상대 표준오차의 최대값 2.81%를 보고한다. 표준오차는 표본평균의 통계적 정밀도에 대한 정보이지 센서 교정·전압·거리·시간의 총 불확도 또는 Fig.14 전체 오차가 아니다. 전체 개별 교정 불확도 및 원시 로그 not found.

**조건부 결과:** 이 장치의 낮은 공기압(13.3 kPa 미만)에서는 주파수를 높였을 때 감쇠시간이 길어졌으며, 높은 압력(13.3 kPa 초과)에서는 일정하거나 줄어드는 경향이 보고됐다. 이 수치는 해당 구조의 운전 조건이며 모든 이온화기의 보편 임계치가 아니다. 원문 p.80 Fig.14 및 초록, 동일 URL. 한 가지 입력에 대한 단조 제약을 모든 압력 범위에 강제하지 않는다.

저자는 Fig.11의 감소를 지수형으로 설명하지만, 원문 그림의 텍스트 추출에서 시간축 단위가 ms로 잡히고 Fig.12–14는 s로 표현된다. Fig.11 그래프 점 및 축 해석은 PDF 스크린샷 요청 실패로 **검증 보류**한다. Fig.13의 값은 이온화기 인가전압에 더한 바이어스이며 표준 CPM의 자유 상태 오프셋 B 관측값이 아니다. 이 때문에 B=0이라는 조정 조건을 다른 설치로 이식할 수 없다. 공개 열람 외에 원자료 재배포 라이선스는 not found. J-STAGE의 무료 열람 표시는 오픈 데이터 허가와 동일하지 않다.

### 2.3 D03 — 그리드 설치 전후: 차폐가 항상 감쇠를 악화시키지는 않는다

Shinichi Yamaguchi, Kakeru Uch imido(논문 표기 UCHIMIDO), Katsuyuki Takahashi, Koichi Takaki, Hidemi Nagata, Yosuke Enomoto(2022), *Reduction of Induced Voltage by AC Ionizers*, Journal of the Institute of Electrostatics Japan 46(5), 199–200, https://doi.org/10.34342/iesj.2022.46.5.199 . 학회 공개 PDF 2쪽: https://www.iesj.org/content/files/pdf/papers/46/46-5-199.pdf .

장치: CABX-350 바형 AC 이온화기, 15 cm 정사각형 판, 20 pF, 응답 5 kHz 이상으로 기술된 계측 증폭기, 저항성 그리드의 표면 저항 10^6 Ω. 이 논문의 D 정의는 ±1.1 kV에서 ±0.1 kV까지이며 D02 및 표준의 ±1.0 kV 시작과 다르다.

| 비교량 | 조건 | 원문 결과 |
|---|---|---|
| 유도전압 peak-to-peak | 거리 100 mm, 250 Hz, 무압축공기, 26.7°C, 49% RH | 그리드 없음 210 Vpp, 있음 125 Vpp |
| 양전하 감쇠 | 그리드 없음, 거리 ≤200 mm, 공기유량 증가 | 약 0.4 s 부근 포화 |
| 양전하 감쇠 | 그리드 있음, 50 mm, 48 L/min | 0.1 s |
| 공간 유도전압 지도 | 거리 50–300 mm, 그리드 전후 | Fig.5, 거리 증가에 따라 감소 |

위 관측은 원문 §2–4, p.200 Figs.4–6, https://www.iesj.org/content/files/pdf/papers/46/46-5-199.pdf . 0.4 s와 0.1 s는 본문에서 확인되는 요약값이지만 정확히 동일한 거리·유량의 쌍인지는 그림 원본 확인 전 확정하지 않는다. 측정계 대역폭 설명은 전체 전압·시간의 불확도가 아니다. 개별 반복수, 교정성적서, 원시 CSV, 오픈 데이터 라이선스 not found. PDF 이미지 요청은 실패했으므로 그래프 점 디지타이즈는 미수행.

유도전압 감소율의 정의(본 보고서 유도):

$$r_{ind}=1-\frac{V_{pp,grid}}{V_{pp,bare}}=1-\frac{125}{210}\approx0.405.$$

분모는 같은 측정의 그리드 없는 유도전압 Vpp이며, 40.5%의 자유전하 감소라는 뜻이 아니다. 이 논문의 그리드는 이온화기 전극 근처의 설계 요소이며 임의의 금속 지그나 부품 뒤쪽의 차폐와 동일하지 않다.

**모델 변경:** 그리드나 차폐의 효과를 전위 차이와 감쇠계수 둘 모두에 대해 독립 계측한다. 차폐 변수의 보편 범위가 0–1이고 오로지 성능을 낮춘다는 제약은 자료의 종류를 구분하지 않고 적용하면 부적절하다. 실제 지그 차폐의 범용 보정계수는 not found.

### 2.4 D04 — 공간 분포 및 이동 경로의 전류

Kengou Yoshimizu, Takashi Ikehata, Nana Iwamoto, Kazuo Okano(2012), *Effects of Frequency of AC Air Ionizer on Static Neutralization Performance*, Journal of the Institute of Electrostatics Japan 36(5), 297–302. 공개 원문 6쪽: https://www.iesj.org/content/files/pdf/papers/36/36-5-297.pdf .

§2, Figs.1–6: 전극-판 500 mm, 송풍 0.3 m/s, 수평 반경 0–500 mm, 20 pF CPM, 5개 주파수 1,10,50,100,1000 Hz. 각 주파수에서 오프셋을 0 V로 조정했기 때문에 고정 조정 상태의 순수 주파수 효과와 구분한다. 판 전위와 시간 곡선에서 1000 V 부근 기울기를 평가한다. 원문의 전류/전류밀도 정의를 부호 있는 유입 전류 I_in으로 통일하면

$$I_{in}=C_P\frac{dV_P}{dt},\qquad J_{in}=\frac{I_{in}}{A_P}.$$

C_P[F], V_P[V], t[s], A_P[m²], I_in[A], J_in[A/m²]. 원 논문은 두 극성 전류의 절대값 평균 및 경로/면적에 걸친 전류를 비교한다. 해당 조건에서는 저주파수에서의 평가 전류가 더 높았다고 보고한다. 원문 §2–4, 위 URL. 이 결과는 D02의 압력과 주파수의 상호작용과 함께 사용하되 장치 간 계수 병합을 하지 않는다.

원시 공간·시간 CSV, 그림 전체 점 개수, 계측 교정 불확도, 별도 데이터 라이선스 not found. 무료 PDF, 스크린샷 시도 실패, Fig.2–6 수치 전사는 하지 않았다. 공간별 전류 경계조건 및 이동 궤적을 평가하는 데 유용하지만 실제 이동 도장 부품 데이터가 아니다.

### 2.5 D05 — 분할판 오프셋

Sayan Plong-ngooluam, Nattha Jindapetch, Phairote Wounchoum, Duangporn Sompongse(2016), *A Feasibility Study of Ion Balance Measurement by Partial Surfaces*, Procedia Computer Science 86, 164–167 (iEECON2016), https://doi.org/10.1016/j.procs.2016.05.047 ; https://www.sciencedirect.com/science/article/pii/S1877050916303830 .

출판사 페이지에서 초록과 CC BY-NC-ND 4.0 라이선스 링크(https://creativecommons.org/licenses/by-nc-nd/4.0/)를 확인했다. 공개 4쪽 논문. DC 이온화기 아래 분할된 표면들의 전위를 고입력 임피던스 전위계로 측정하여 일반 6인치 정사각형 판과 비교한다. 구역 평균이 표준판 측정과 상관됨을 보고하며 공간 세분 계측의 장점을 제시한다. 전체 그림·표 전문, 분할판 개수·표본수, 수치 오프셋과 그 불확도, 원시 CSV 및 코드 not found(출판사 초록까지만 확인).

활용: 구역별 B를 계측할 방법 후보. 이것을 국소 B의 수치 학습 세트로 사용할 수 있는 상태는 아니다. 논문의 NC/ND 제한과 원시 데이터 권리는 별개이므로 가공 자료를 배포하기 전 권리 확인. 평균만 일치해도 국소 극단이 맞는다는 보장은 없다(수학적 반례: 같은 면적의 +50 V 및 −50 V 구역 평균은 0 V, 단일 판 평균 0 V와 구분되지 않음; 합성 예시).

### 2.6 D06 — 실제 이동 표면에 가까운 롤 실험

Yuki Wakatsuki, Toshiyuki Sugimoto, *Charge elimination method for a charged roll using a passive type ionizer with an air assist*, Industrial Health 56(6), 485–491, https://doi.org/10.2486/indhealth.2018-0047 . PDF는 2018년권으로 표시되지만 J-STAGE 메타데이터는 2019년 Published, 2018년 공개로 표시한다. https://www.jstage.jst.go.jp/article/indhealth/56/6/56_2018-0047/_article ; PDF 7쪽, 858K 표시: https://www.jstage.jst.go.jp/article/indhealth/56/6/56_2018-0047/_pdf/-char/en ; PMC 라이선스 CC BY-NC-ND 4.0 https://pmc.ncbi.nlm.nih.gov/articles/PMC6258753/ (PMC 직접 열람은 브라우저 검사로 제한, J-STAGE 원문 텍스트 열람).

Figs.4–6에 전극 위치, 각도, 유량의 영향; Fig.7에는 V0와 Vend, Fig.8에는 제거 전류와 전압 차이, Figs.9–10에는 롤 속도에 따른 능동형/수동형 비교. 저자는 특정 수동형 설정(d=10 mm, v=90 m/min)에서 초기 전위 약 5 kV일 때 코로나가 발생하고 처리 후 전위가 약 6 kV 미만에 억제되는 양상을 보고한다. 능동형 비교 장치(d=40 mm)는 v=140 m/min에서 제거율 20% 미만으로 보고된다. 모든 조건·수치 근거는 위 PDF pp.488–489. 이 수치는 도장품 목표전압이 아니며 수동형 장치의 코로나 개시 특성은 능동형의 단순 지수 모델과 다르다.

공통 비교용 잔류비를 아래처럼 **제안**한다(원 논문의 P 정의와 대조하여 분모 및 부호 조건을 저장):

$$r_V=|V_{end}|/|V_0|,\quad \eta_V=1-r_V,\qquad V_0\ne0.$$

동일 기하·계측 기준일 때만 전위 잔류비로 해석하고 전하 감소율은 별도 C와 유도 보정이 있는 경우에만 계산한다. 재대전으로 r_V>1이면 그대로 기록한다. 원시 시계열, 그림 전 수치점, 실제 계측 총 불확도, 소프트웨어 재현 패키지는 not found. J-STAGE에 보충자료 0건 표시. 이미지 스크린샷 실패로 곡선 디지타이즈 미수행. 움직이는 표면의 모델 승격 필요성을 보여주는 전이 검증 후보이며 평판 CPM과 합쳐 하나의 k를 학습하면 안 된다.

### 2.7 D07 — 실제 paired decay/offset 수치의 현재 상태

기존 M127이 확보한 Bae(2023) 박사논문 *Component-Level Mitigation Solution and System-Level Analysis Method of High-Voltage Transient ESD Event*, UNIST, Table 2-1 및 2-2는 여전히 중요한 후보이다. 원문 https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf ; 기존 파일 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M127/webgpt.md 의 §4.1. 장치 2종×8조건=16 장치-조건 행, 각 행에 양극·음극 감쇠와 B가 있는 것으로 기존 보고서에 정리돼 있다. 이번 조사에서는 중복 전사 및 기존 보간 시험을 반복하지 않았다. 개별 원시 CSV, 정확한 국소 풍속, 반복별 계측 불확도, 별도 데이터 라이선스는 기존 보고서에서도 not found로 판정했다. 이번에는 해당 원본 PDF의 수치 독립 재확인을 수행하지 않았으므로 그 상태를 유지한다.

D01의 오프셋 사양, D02의 0 V 조정, D03의 AC 유도전압 Vpp, D05의 분할판 전위를 단순 병합해서 새로운 paired 데이터로 만들지 않는다. **새로운 동일 조건별 실제 B와 D± 및 instrument uncertainty를 모두 포함한 공개 원시 표는 not found.** 기존 Bae 요약표와 신규 D01 공간표, D02–03 조건별 그래프의 역할은 상호 보완적이다.

## 3. 축약 모델의 계수 추출과 운영영역 — (b), (c)

기존 보고서의 M1(오프셋 1차 감쇠), M2(포화전류), M3(구역별 모델)를 데이터가 지지하는 단계까지만 사용한다. 문헌 근거 Crowley, Leri, Dahlhoff, Levit(2004), Journal of Electrostatics 61, 71–83, https://doi.org/10.1016/j.elstat.2003.11.006 ; 기존 보고서 위 URL. 아래는 우리 데이터 처리 및 구현의 유도이다.

### 3.1 표준 감쇠를 역산하는 방법

고정 정전용량 C[F], q[C]는 자유전하, V[V]는 유도 전위가 제거된 판 전위이다. 유도 성분이 관측에 남아 있다면 V_obs=V+V_ind로 관측 모델을 분리한다.

$$q=CV,\qquad C\dot V=-G_s(V-B),\qquad k_s=G_s/C,\quad
V(t+\Delta t)=B+(V(t)-B)e^{-k_s\Delta t}.$$

G_s[S], k_s[s^-1], B[V]는 그 환경의 평형, s는 sign(V−B)로 분기한 극성, t[s]. 입력이 바뀌면 이벤트 경계에서 갱신한다. 외부 유도·정전용량 변화·누설·재대전은 독립 항으로 추가하고, 전하 보존식 d(CV)/dt를 우선한다.

$$D_s=\frac{1}{k_s}\log\frac{|V_i-B|}{|V_f-B|},\quad
k_s=\frac{\log(|V_i-B|/|V_f-B|)}{D_s}.$$

V_f가 초기점에서 평형으로 향하는 경로 위에 있을 때만 유한한 D가 존재한다. B가 정지 임계에 있거나 너머라면 미도달을 기록한다. B=0이며 1000→100 V라면 k_app=ln(10)/D이다. 단일 감쇠 시간에서 추정한 k_app는 적분 구간 유효율이고 독립 I–V에서 얻은 물리계수와 다르다.

D01 데이터에 B=0과 표준 임계값을 **가정**하여 얻는 계산 예시(측정된 저항/전도도가 아님):

| 조건 | D+ [s] | k_app+ [s^-1] | 해석 |
|---|---:|---:|---|
| 60 Hz TP2 | 1.0 | 2.303 | 중앙 경로 |
| 60 Hz TP5 | 2.6 | 0.886 | 중앙 경로 |
| 60 Hz TP8 | 4.9 | 0.470 | 중앙 경로 |
| 60 Hz TP7 | 12.4 | 0.186 | 같은 열 측면 |
| 60 Hz TP1 | >60 | <0.0384 | 우측 검열, 상한만 가능 |

원 관측 출처 https://www.descoindustries.com/PDF/TB-8002.pdf Fig.6. 전체 두 그림의 수치로 표시된 D는 1.0–56.2 s이며 이 조건부 역산의 k_app는 약 0.041–2.303 s^-1, 별도 검열값은 <0.0384 s^-1이다. 이것은 제품의 공식 보장된 범위도, 모든 재료의 계수 범위도 아니다. 위치별 오프셋 부호가 없으므로 실측 B로 보정한 R 및 G 범위는 not found.

예컨대 D03의 1100→100 V, B=0 가정이면 ln(11)/D이므로 0.1 s에 대한 k_app≈23.98 s^-1이다. ±1000→±100 V의 ln(10)을 적용하면 다른 숫자가 된다. 해당 값은 원문 p.200의 0.1 s를 이용한 유도값일 뿐, B 및 포화가 독립 확인된 계수가 아니다. https://www.iesj.org/content/files/pdf/papers/46/46-5-199.pdf .

### 3.2 차폐와 공간 계수

**제안:** 같은 장치, 위치, 공기 설정 및 판의 전압 기준에서 독립 BPM 전류곡선 또는 감쇠/오프셋을 개방/차폐 조건에서 각각 취득한다. G_{j,s}, B_j는 구역별 값이며,

$$S_{G,j,s}=G_{shield,j,s}/G_{open,j,s},\qquad G_{shield,j,s}=S_{G,j,s}G_{open,j,s}.$$

분모 G_open>0일 때만 정의한다. B와 C가 동일하고 단일 지수 모델이 성립하는 경우에만 감쇠시간 비로 S_G=D_open/D_shield를 근사할 수 있다. 일반적인 차폐 구조에는 이 비를 전용하지 않는다. D01 TP7/TP8의 조건부 k 비 약 0.395는 공간 위치 변화이며 차폐계수 실측이 아니다. D03은 전극 근처 그리드가 유도전압을 감소시키면서 가까운 위치에서 감쇠 성능도 개선할 수 있는 별도 사례이다.

AC의 유도는 기하 의존 관측 항에 분리한다. 예를 들어 안정된 파형의 경우 모델 후보

$$V_{obs,j}(t)=V_j(t)+A_{ind,j}\sin(2\pi f t+\phi_j)+b_{sensor,j}$$

A_ind[V], f[Hz], 위상 φ[rad], b_sensor[V]. 실제 파형이 정현파가 아니면 계측 파형 또는 평균/피크 규약을 사용한다. D03의 210→125 Vpp를 대칭 정현파로 가정하면 A_ind는 각각 105 V, 62.5 V이다(계산 예시). 도장 직전 이온화 영역 밖의 유도 보정 전위와 운전 중 피크를 별도 출력한다. 근거 D03 Figs.4–5 https://doi.org/10.34342/iesj.2022.46.5.199 ; D02 Fig.7 https://doi.org/10.34377/aps.28.2_76 .

### 3.3 데이터에 따른 승격/실패 범위

| 상황 | 판정 | 검증할 공개 자산 |
|---|---|---|
| 고정 자세·안정된 이온 조건, 단일 지수와 독립 B 확보 | M1 후보 | D02의 감쇠파형; 기존 Bae 표 |
| 고전압에서 포화/비선형 | M2 필요 여부를 I–V로 확인 | 기존 Crowley; D04의 전류 기울기만으로 포화 전체 식별 불가 |
| 공간별 시간 차이, 측면 미도달 | M3 위치·극성별 지도 | D01 |
| 차폐/그리드가 유도 및 수송에 다른 영향 | 관측 방정식과 G 지도 분리 | D03 |
| 압력에 따라 주파수 효과의 부호 변경 | 다변수 조건표, 범위 밖 추정 보류 | D02 |
| 수동형 코로나 개시 또는 이동 속도 큰 변화 | 별도 장치 모델 필요 | D06 |
| 과도한 공간전하·전극 근방·펄스 | 연속 수송/전기장 해석 후보 | FEDM/Bagheri(계산 검증만) |

출처: D01 https://www.descoindustries.com/PDF/TB-8002.pdf ; D02 https://doi.org/10.34377/aps.28.2_76 ; D03 https://doi.org/10.34342/iesj.2022.46.5.199 ; D04 https://www.iesj.org/content/files/pdf/papers/36/36-5-297.pdf ; D06 https://doi.org/10.2486/indhealth.2018-0047 ; Crowley https://doi.org/10.1016/j.elstat.2003.11.006 ; FEDM https://doi.org/10.34711/inptdat.668 .

실제 도장품의 재료별 C, 대전 밀도, 국소 차폐에 따른 독립 G·I_sat·B, 도료 품질과 잔류전하의 관계, 유틸리티 효율의 보편 수치 및 운영영역: **not found**.

## 4. 오픈소스·공개 재현 패키지 — 계산 검증과 실험 검증의 분리

### 4.1 B01 — 실질적으로 다운로드 가능한 FEDM 계산 데이터

Aleksandar P. Jovanović, Detlef Loffhagen, Markus M. Becker(2023), *Introduction and verification of FEDM, an open-source FEniCS-based discharge modelling code*, Plasma Sources Science and Technology 32, 044003. https://doi.org/10.1088/1361-6595/acc54b .

데이터 저장소 https://www.inptdat.de/node/668 ; DOI https://doi.org/10.34711/inptdat.668 ; 상세 다운로드 목록 https://www.inptdat.de/dataset/introduction-and-verification-fedm-open-source-fenics-based-discharge-modelling-code-dataset . 2023-04-04 공개, CC BY 4.0. 웹 페이지에 11개 자원(10 CSV, 1 data)과 개별 Preview/Download 및 Download All 링크가 실제로 보인다. 각 파일 바이트·총 행 수는 이번에 다운로드하여 확인하지 않았으므로 not found. 코드: https://github.com/INP-SDT/FEDM ; 데이터 페이지가 지정하는 당시 버전 https://github.com/INP-PM/FEDM/releases/tag/v1.0.0 ; 코드 LGPL-3.0, 데이터 라이선스와 별개. 저장소에 examples, tests가 있다. 버전별 실제 전체 코드 용량·동작 시험은 not found.

| 파일 | 관측량/검증 목적 |
|---|---|
| Fig.4 CSV | 전자수밀도 시간·공간 프로파일, 정확해와 비교 |
| Fig.5 CSV | L2 오차와 공간/시간 이산화 |
| Fig.6(a)/(b), Fig.7(a)/(b) CSV | 스트리머 수밀도·전기장 프로파일 |
| Fig.8 CSV | 스트리머 길이와 시간/전파 지표 |
| Fig.9 data | 시공간 분포 |
| Fig.10 CSV | 글로 방전의 축방향 밀도 등 |
| Fig.11–12 CSV | 병렬 속도 향상·계산 성능 |

파일명 및 내용 근거: 위 데이터 저장소. 개별 다운로드를 실행해서 파싱하거나 원자료를 재배포한 것은 아니다.

3개 시험군: 대기압 synthetic air 전자 구름 time-of-flight 모사(300 K, 760 Torr, 1 mm 전극 간격, 일정 전계 3.55 MV/m), 대기압 공기 스트리머, 저압 아르곤 글로 방전. 데이터는 정확해 및 계산 결과를 포함하며 CPM 관측이 아니다. 특히 전자 구름 time-of-flight는 수치해/해석해 비교용이지 독립 측정 전하 중화 결과를 의미하지 않는다. 근거 위 DOI 및 데이터 페이지의 Plasma Diagnostics Procedure.

공통 물리 엔진 활용: 입자 보존 방정식, Poisson, 시간 적분, 공간 수렴, 결과 파일 정규화의 회귀시험. 실제 양극성 공기 이온화기의 이온 생성률, 출구 전압 또는 도장 부품 차폐 계수를 검증하지 못한다. 해당 이온·습도·재결합 모델로 검증한 도장 사례 not found. 알려진 한계: 축대칭 예제와 전자/글로/스트리머의 조건을 일반 부품 형상에 외삽할 수 없다. 코드의 현재 열린 문제 모두를 검토하거나 실행한 것은 아니며 확인된 M127 특화 버그 not found.

### 4.2 B02 — 6개 코드 비교 벤치마크

B. Bagheri, J. Teunissen, U. Ebert, M.M. Becker, S. Chen, O. Ducasse, O. Eichwald, D. Loffhagen, A. Luque, D. Mihailova, J.M. Plewa, J. van Dijk, M. Yousfi(2018), *Comparison of six simulation codes for positive streamers in air*, Plasma Sources Science and Technology 27, 095002, https://doi.org/10.1088/1361-6595/aad768 ; 기관 공개 전문 20쪽 https://ir.cwi.nl/pub/28099/2018-PSST-Behnaz-Comparison.pdf ; https://ir.cwi.nl/pub/28099 .

공개 데이터 등록: https://www.inptdat.de/dataset/comparison-six-simulation-codes-positive-streamers-air ; https://www.inptdat.de/node/110 ; DOI https://doi.org/10.17026/dans-x7r-266f . 메타데이터 CC0, 2019-09-05 공개, 3개 시험×6개 코드, txt/dat 입출력. 데이터 등록 페이지의 검색 결과는 확인했으나 직접 열기 timeout, DOI 직접 접근도 실패했다. 실제 파일 수·용량·정상 다운로드 여부 not found; 획득 방법은 등록 페이지 외부 저장소 링크이며 다운로드 확인 상태는 B01보다 낮다. 논문 PDF 텍스트는 확인, 스크린샷 실패.

공통 설정은 건조 공기 1 bar, 300 K, 반경과 높이 각각 1.25 cm인 축대칭 영역, 배경 전계 15 kV/cm. 시험 1은 배경 이온·전자 수밀도 10^13 m^-3 및 광이온화 없음; 시험 2는 10^9 m^-3 및 광이온화 없음; 시험 3은 10^9 m^-3 및 광이온화 포함. 출처: 위 공개 데이터 메타데이터 및 논문.

**확립된 수치 연구 결과:** 각 코드의 통상 격자에서는 전파속도 및 최대 전기장 차이가 컸고, 격자 세분화가 합의를 개선했다. 낮은 배경 이온화의 시험에서는 수치 진동, 분기 및 불안정성이 보고됐다. 일부 방법은 더 작은 격자에서 개선됐으며 세 번째 시험에서도 수치 차이가 광이온화 근사 선택의 차이보다 중요할 수 있었다. 근거 논문 초록 및 결과, 위 URL. 따라서 코드 간 합의만으로 실제 현상을 검증했다고 하지 않는다.

실행 목적: 우리 공통 엔진의 향후 유체-포아송 모델에 격자와 시간 수렴 기록을 의무화하는 공개 코드 교차 비교 벤치마크. CPM 및 도장품 실험과 관련한 직접 관측은 없음. 데이터 라이선스와 각 비교 코드의 배포 권한은 별개이다.

### 4.3 T01–T04 — 실행기 후보

| 도구 및 획득 | 라이선스 | 공개 자산 크기/구성 | 검증 가능 | 검증 불가·주의점 |
|---|---|---|---|---|
| Modelica Association, MSL 4.1.0, https://github.com/modelica/ModelicaStandardLibrary (Releases) | BSD-3-Clause | 2025-05-23 릴리스; 아날로그 회로 등 여러 분야 라이브러리; 코드 바이트/모델 수 not found | RC 및 전류원 회로를 독립 수치 실행, 공통 엔진의 Modelica 접속 | 내장된 M127 제전 전용 실측 보정모델 not found; 실행 환경 필요 |
| ngspice, https://ngspice.sourceforge.io/download.html ; https://ngspice.sourceforge.io/devel.html ; https://ngspice.sourceforge.io/shared.html | 대다수 modified BSD, 예외 있음. 사용 구성 요소별 COPYING 확인 | 소스 tarball 및 플랫폼별 바이너리, C shared-library 예제 2종 및 Windows 예제; 정확한 파일 크기 not found | 회로 transient 해석, 이벤트와 극성별 전류식 교차 비교 | 장비·형상·유동 실험 모델 자체 없음; 실제 시간축/파라미터 수렴 검증 필요 |
| MD-CWI Afivo-streamer, https://github.com/MD-CWI/afivo-streamer ; https://teunissen.net/afivo_streamer | GPL-3.0 | 1D/2D/3D/원통형 유체 모델, AMR·Poisson·tests·tutorials·transport_data; 코드 용량 not found | 고충실도 방전 계산 후보, 격자 효과 | 스트리머와 대기압 양극성 제전은 동일 모델 아님. README에 Hypre 갱신 후 재빌드 필요 명시. 제품 통합 라이선스 검토 |
| INP-SDT FEDM, https://github.com/INP-SDT/FEDM | LGPL-3.0 | examples, tests, 코드; B01의 11개 자원과 연결; 코드 용량 not found | 입자보존/Poisson, 유한요소 해석 및 재현 패키지 | 양극 이온·수송·표면 흡수·지그 경계를 별도로 교정해야 함 |

각 행의 기능·라이선스 근거는 해당 원 개발자 페이지 및 B01 등록 자료이다. 이번 보고서에서는 소프트웨어를 설치·실행하지 않았고 현재 릴리스보다 위에 고정한 재현 버전을 우선 검토한다. 프로젝트 의존성 및 라이선스 준수에 대한 법률 판정은 하지 않는다.

### 4.4 공통 수치 검증 계약

제안: M1과 같은 간단한 모델은 독립 회로 실행기 및 닫힌 해에 비교한다. 단일 구간에 C=20 pF, G=20 pS, B=10 V, V0=1000 V라는 합성 입력을 부여하면 k=1 s^-1이고 1초 후 10+990 exp(−1) V, 2초 후 10+990 exp(−2) V가 된다. 이는 실험 데이터가 아닌 본 보고서가 생성한 정답식이다. 시간 분할·저장 복원은 2초 일괄과 1초씩 2회 갱신의 일치 여부를 평가한다. 입력 전환 후에는 구간별 B/G/시간을 적용한다. 합성값은 실제 이온화기 기본 설정이 아니다.

고충실도 후보 모델의 공통 형태(유도 및 구현 정의; 실제 화학계는 별도 선정):

$$\partial_t n_a+\nabla\cdot\Gamma_a=S_a-L_a,\quad
\Gamma_a=\mathbf u n_a+z_a\mu_a n_a\mathbf E-D_a\nabla n_a,$$
$$-\nabla\cdot(\epsilon\nabla\phi)=\rho,\quad\mathbf E=-\nabla\phi.$$

n_a[m^-3] 종 a의 수밀도, Γ_a[m^-2 s^-1] 입자 플럭스, u[m/s] 기류, z_a 전하 부호(여기서는 단일 전하), μ_a[m²/V/s] 이동도, D_a[m²/s] 확산계수, S_a/L_a[m^-3 s^-1] 생성/소멸, ε[F/m], φ[V], ρ[C/m³]. 전류는 표면을 향한 부호 있는 플럭스의 전하가중 적분으로 구하고 실제 표면 흡수·재결합 경계는 실측으로 확인해야 한다. 이 형태의 수치 검증 참조는 B01 https://doi.org/10.1088/1361-6595/acc54b 및 B02 https://doi.org/10.1088/1361-6595/aad768 . 여기에 필요한 재료별 수송/반응계수의 M127 완결 공개 세트는 not found.

공간 L2 상대오차(제안)는

$$e_{L2}=\sqrt{\sum_i w_i(\hat n_i-n_i)^2/\sum_i w_i n_i^2}.$$

w_i는 셀 체적 또는 합의된 적분 가중치, 분모가 0이면 상대오차 대신 물리 단위의 절대오차를 보고한다. CPM 잔류전압 MAE와는 다른 지표다. 수치 구현 오류를 줄인 것이 실제 장치의 모델 구조 오차를 줄였다는 뜻은 아니다.

## 5. 계측기 불확도와 재현 가능한 현장 자료 수집 — (a), (d)

| 자료 | 명시 수치/기능 | 활용 한계 |
|---|---|---|
| KEYENCE SJ-F700 / SJ-FB01 공개 사양 https://www.keyence.com/products/static/ionizer/sj-f700/specs/ | 내장 샘플 주기 0.1 s; 시간별 이력 저장 및 이벤트 전후 30 s 기록. FB01 균형 측정 범위 ±50 V, ±15 V 이하 정확도 ±0.5 V, 다른 범위 ±10% indicated, 최소 표시 0.1 V. 온습도는 별도 정확도 사양 | 기기 로그 원자료/포맷·오픈 라이선스 not found. 동일 시점의 1000 V 판 시간 이력 측정기 아님 |
| 동일 KEYENCE 장치의 성능표, 위 URL footnotes | 오프셋 ±1 V(FB01 사용)/±3 V(미사용)는 거리 300 mm, 최소 풍량, RH65%; 감쇠 약 0.5 s는 거리 300 mm, 최대 풍량 | 서로 다른 풍량 조건이므로 하나의 B,D 쌍으로 만들 수 없다. 카탈로그 사양은 독립 시험 결과가 아님 |
| Desco TB-3090(2024), p.1, p.5, https://www.descoindustries.com/PDF/TB-3090.pdf | 휴대 전계계 19442: 1인치 위치에서 0–±19.99 kV, 제조사 정확도 ±5%; 펄스 변화가 표시 갱신보다 빠르면 평균으로 표시될 수 있음 | 정확한 시험에는 CPM 권고. 실제 시험 개체별 교정 자료·샘플 대역폭 not found |
| Yamaguchi 2020 §3.2 https://doi.org/10.34377/aps.28.2_76 | 상대 표준오차 최대 2.81% | 교정 총 불확도와 다름 |
| Yamaguchi 2022 §2 https://doi.org/10.34342/iesj.2022.46.5.199 | 계측 증폭기 응답 5 kHz 이상 | 전압 절대 정확도·피크 측정 불확도 not found |
| D01, D02–D06 | 원문 그림/표 위치는 §2 참조 | 원시 반복 로그와 완전한 불확도 예산 not found |

TB-3090 p.1은 PDF 스크린샷으로 사양을 대조했다. D01, D02–04, D06 등은 PDF 텍스트는 확인했으나 이미지 스크린샷이 캐시 오류로 실패했다. 원본 그림 재확인 전 추출 숫자는 provenance에 그 상태를 명시한다.

불확도 합성(제안, NIST TN1297의 표준불확도 전파 및 확대불확도 원칙 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty):

$$u_c^2(y)=\sum_i c_i^2u_i^2+2\sum_{i<j}c_i c_j\mathrm{cov}(x_i,x_j),\quad
c_i=\partial y/\partial x_i,\qquad U=K u_c.$$

y는 예측/측정 비교량, u_i는 입력 표준불확도, K는 포함인자. 균등 양자화의 가정에서 표시 단위 0.1 V의 표준불확도 성분 0.1/√12 V≈0.029 V이나 FB01의 제조사 정확도 ±0.5 V와 같지 않다. 0.1 s 샘플 주기를 타이머 정확도 또는 독립 관측의 반복성으로 변환하지 않는다.

계측 데이터 편입 절차(제안): 원본 PDF/CSV와 메타데이터·라이선스를 다운로드 당시 해시로 봉인; 도식 좌표 기준, 측정 임계, 단위, 원시 문자열, digitization 불확도, 데이터 유형(measurement/simulation/specification/derived/synthetic), split_role을 기록한다. PDF 그래프의 두 축과 단위를 두 사람이 독립 확인하고 픽셀 판독 오차를 추가한다. 검열 문자열을 수치 상한·하한으로 분리하며, 원본이 값 60을 보인 것과 >60을 보인 것을 구별한다. 데이터 라이선스가 불명확한 자료는 원문 링크/검토 메타데이터를 유지하고 원본 또는 대량 추출 파일의 외부 재배포를 보류한다.

## 6. Held-out 검증 설계 — (e)

### 6.1 공개 공간 데이터의 사후 교차 확인: D01

이 보고서 작성자는 Fig.6–7을 이미 열람했으므로 아래는 **진정한 블라인드가 아닌 사후 재현 예시**이다. 공간 좌표가 있는 데이터에서 시간뿐 아니라 실패 사례를 확인하는 형식을 보여준다.

60 Hz 조건 중앙선에서 TP2 및 TP11만을 학습 관측으로 선택하고, 축방향 거리에 대해 감쇠시간 D 자체를 선형 보간하는 단순 기준선을 둔다. 모든 위치는 같은 중앙 경로이고 격자 간격 12인치. 입력 이력은 일정 장치 ON, 60 Hz 전원 구성, 표준형 양·음 초기전위 가정 ±1000 V, 고정 위치에서 관측창 동안 ±100 V 첫 도달. 국소 풍속, 실제 B, 펄스 설정의 미공개 필드는 결측으로 둔다.

$$\hat D(x)=D(x_1)+\frac{x-x_1}{x_4-x_1}(D(x_4)-D(x_1)).$$

| 극성/평가 위치 | 예측 D [s] | Fig.6 관측 [s] | 예측−관측 [s] |
|---|---:|---:|---:|
| +, TP5 | 3.10 | 2.6 | +0.50 |
| +, TP8 | 5.20 | 4.9 | +0.30 |
| −, TP5 | 4.00 | 3.3 | +0.70 |
| −, TP8 | 6.90 | 6.0 | +0.90 |

출처: https://www.descoindustries.com/PDF/TB-8002.pdf Fig.6, 예측 및 오차는 본 보고서 계산. 네 점 MAE=0.60 s; 독립 반복 불확도 없음. 선형 D를 선택한 임의성, 평가 행을 이미 본 점, B 부재, 실제 유효 노출 이력 부족으로 물리 모델 적합 판정은 하지 않는다. 측면 TP1/TP3에서 >60 s 관측이 있는 만큼 중앙선 보간의 적용 영역을 전 공간으로 확대하면 안 된다. 실제 장치 보간 모델의 승인 또는 블라인드 결과는 not found.

### 6.2 M127-DH1 — 새 독립 시험을 위한 사전등록 계약

다음은 실행 전 설계안으로 실제 결과는 **not found**. 기존 H1의 반복이 아니라 D01의 공간 격자와 D02–03의 운전 상태·유도 분리에서 추가한 검증이다.

| 항목 | 사전등록할 내용 |
|---|---|
| 대상 | 대표 양극성 이온화기 한 종류, 적합한 CPM, 독립 편향판 전류 측정, 환경·풍속 계측. 도장 부스가 아닌 적합한 시험 환경 |
| 계수 학습 | 12 위치의 중앙 및 측면에서 사전 선택한 일부 위치, 동일 설정의 OFF/ON 누설, 양·음 I–V, 독립 B, C 교정. 개방/정의된 지그의 쌍을 측정. 2개 유량 상태와 거리/자세 범위를 실제 설비와 교정 가능 범위에서 고정 |
| 봉인 입력 | 새 배치의 미사용 위치 2개와 신규 지그 배치 1개. 예시: t=0에서 V0=±1000 V; 0–2 s 낮은 기류 ON, 2–4 s 높은 기류 ON, 4–5 s OFF, 5–8 s 높은 기류 ON; 위치/자세 전환은 t=2 및 5 s. 실제 d(t), u(t), 입력/전원 파형 이력과 C·환경 값은 제공. 이 예시 시간값은 문헌 권장 수치가 아님 |
| 출력 봉인 | V_obs(t), 유도장 보정 V(t), 각 전환 직전 및 마지막 V, 양극 D+/D−(우측 검열 포함), 별도의 0 V 시작 안정 B 및 피크 오프셋 |
| 시간표 | 예시 0.02 s 이내의 시간 기록을 목표로 하되 측정기 대역폭/트리거 지연을 먼저 확인; 펄스 파형은 별도 적합한 고속 계측. 시간 간격 자체는 정확도가 아님 |
| 반복 | 예시 각 극성/배치/입력 이력 10회 재배치 반복. 본실험 출력 공개 전에 횟수 및 중단 규칙을 등록 |
| 동시 측정 | 구간별 공기 소비, 실제 입력전력, 접지/누설, 풍속 및 시간 오차 |
| 고정 | 계수·코드 버전, 보간/범위 밖 규칙, 입력 보정 및 오차 정의, 적용 위치/기기·재료 ID, 합격 기준과 해시 |
| 역할 | 측정팀이 출력을 봉인, 모델팀이 입력만 받아 예측 파일을 해시로 봉인, 제3 검토자가 결과 개봉·비교 |
| 비교군 | M1, 상수 B 없는 단순 지수, 공간 지도 없는 단일 k, 필요시 M2. 독립 계수 없이 M2를 억지 적합하지 않음 |

관련 실험 근거: IEC 위치 시험 https://webstore.iec.ch/en/publication/68397 ; Desco 공간지도 https://www.descoindustries.com/PDF/TB-8002.pdf ; 독립 유도 측정과 주파수/압력 https://doi.org/10.34377/aps.28.2_76 ; 그리드 시험 https://doi.org/10.34342/iesj.2022.46.5.199 ; I–V 관측 원리 https://doi.org/10.1016/j.elstat.2003.11.006 . 구체적 일정·반복·데이터 봉인 절차는 본 보고서 설계 선택이다.

실제 부품 승격 M127-DH2(제안): 신규 생산 lot에서 동일 재료군의 개방면·후면·홈 구역, 지그 접지, ON/OFF 및 이송 후 도장 직전의 전위를 봉인 계측한다. q를 검증할 경우 독립 용량/전하 측정 및 유도 보정을 갖춘다. 전위계 기준과 위치를 동일하게 유지한다. DOE에서 초기전위와 유량·거리·노출시간을 독립적으로 바꾸되 검증 결과를 확인한 뒤 실험 범위나 허용치를 바꾸면 새로운 검증을 요구한다. 실제 도장품의 공개 대응 원자료 not found.

### 6.3 평가량 및 허용오차의 사전 결정

$$e_i=\hat V(t_i)-V_{obs}(t_i)\ [V],\quad MAE_V=\frac{1}{N}\sum_i|e_i|,\quad RMSE_V=\sqrt{\frac{1}{N}\sum_i e_i^2}.$$

$$E_{end,j}=|\hat V_j(t_{end})-V_{obs,j}(t_{end})|\ [V],\quad
E_D=|\hat D-D_{obs}|\ [s],\quad E_B=|\hat B-B_{obs}|\ [V].$$

N은 사전 지정한 유효 비교 시각 수이며 전체 예정 수와 결측 수를 함께 공개한다. 사전 지정된 보간 규칙으로 정렬하고 결측을 0으로 만들지 않는다. 시간창 T_c 내 미도달 관측은 D>T_c로 보존한다. 양극성·구역 각각의 관측 도달/미도달 판정과 유효 D의 오차를 분리하고, 미도달을 60.0 s 같은 확정값으로 대체하지 않는다. 구역 최대 절대전압 및 피크 오프셋 오차도 V로 계산한다. 분모가 거의 0인 오프셋에 백분율 오차를 주 평가로 사용하지 않는다.

허용오차를 정하는 순서(제안):
1. 도장 품질 측정 또는 실제 사용 목표에서 허용 잔류전위/전하와 처리 시간의 제어 해상도를 확정한다. 현재 실제 도장 품질과 수치 전압 허용치의 연결은 not found.
2. 계측 교정 및 별도 사전 시험으로 관측 불확도, 시간 오차, 반복 변동을 추정한다. 평가 세트를 열어 잔차로 허용치를 정하지 않는다.
3. 모델에 허용되는 Δ_V, Δ_D, Δ_B와 적용 위치 및 실패 규칙을 계약한다. 예시 개발 시험 예산(임의 설계 선택, 산업 규정 아님): 끝점 20 V, 평균 B 10 V, 감쇠시간 0.5 s, 최대 시간파형 RMSE 30 V. 실제 요구와 불확도 근거 없이는 승인 기준으로 쓰지 않는다.
4. 결합 확대불확도 U_diff를 구하고 예시 보수적 규칙 |e|+U_diff≤Δ이면 합격, |e|−U_diff>Δ이면 불합격, 중간은 불확정. Δ보다 계측 불확도가 큰 경우 더 정밀한 시험 또는 판정 보류. 모든 지정 구역·극성 조건을 개별 보고하고 일부만 합격했는데 전체 공정을 합격으로 표시하지 않는다.

NIST 불확도 근거 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty . 오차 지표, 숫자 및 합격 규칙 자체는 본 보고서에서 고른 것이다.

## 7. 데이터 카드, 라이선스 및 미확보 목록

제안: 데이터 레지스트리는 측정 데이터(D01–D07), 수치 벤치마크(B01–B02), 소프트웨어(T01–T04), 합성 정답식(S01)을 별개 자료형으로 등록한다. 측정 계수용과 독립 검증용 역할을 구분한다. 원문을 이미 본 값은 retrospective로 표시한다. 원자료 배포 권리 미확인 상태에서 이를 오픈 데이터셋으로 표시하지 않는다.

| 원하는 증거 | 검색 결과 | 조치 |
|---|---|---|
| CPM 양극 감쇠·오프셋·거리·풍속의 동일 회차 원시 CSV 및 교정 불확도 | not found | 기존 Bae 표의 한계를 유지, 신규 DH1 실측 |
| 실제 도장 전후 3D 부품, 면별 V/q, 차폐, 유틸리티 및 품질을 함께 측정한 공개 데이터 | not found | DH2, 지그 및 CAD 기록 |
| 공개된 표준형 CPM 감쇠 시간·위치의 대표 결과 | D01, D02, D03 확보 | 그림 원본 대조 및 시험 정의 정규화 |
| 명시적으로 오픈 라이선스인 CPM 측정 원자료/하드웨어·펌웨어 완결 재현 패키지 | not found | 기관/제조사 협력, 권리 확인 |
| 도장 전 이온화 잔류전하 예측 공개 대회 또는 리더보드 | not found | 내부 공개 가능 시험 계약을 먼저 설계 |
| 일반 방전 PDE 오픈 재현 패키지 | FEDM, Bagheri 메타데이터 확보 | 수치 검증으로만 사용, 파일 획득 확인 |
| 실제 현장 장치의 유지관리/오염에 따른 G 및 B 시계열 | not found | 청소 전후 및 노후 구간의 로그 수집 |
| 시뮬레이터의 실제 독립 블라인드 결과 및 실행 시간 | not found | 코드 봉인 후 검증 수행 |

검색 경로: 영어 charged plate monitor / ionizer decay / offset / partial surfaces / airflow, 일본어 イオナイザ・除電時間・イオンバランス, 중국어 离子风机・电荷衰减时间・离子平衡, 학회 J-STAGE·静電気学会, 제조사 원문, INPTDAT, GitHub 및 Zenodo/Figshare 공개 검색. 이 범위에서 확인한 자료를 기록한 것이며 세계 모든 저장소에 해당 데이터가 없다고 증명한 것은 아니다. 방사선 검출기의 ionization chamber 프로젝트는 제전 CPM과 다른 관측량이라 제외했다.

자료 접근 제한: PDF 이미지 스크린샷 중 Desco TB-3090 p.1은 성공했지만 다른 여러 원본에서 캐시 오류가 발생했다. D02 Fig.11 시간축, D01 도식 전사, D03 곡선점 등은 재대조할 수 있는 상태로 남겼다. FEDM의 다운로드 목록 및 라이선스는 직접 열람했으나 파일 전체 다운로드/해시/실행은 미수행. Bagheri 데이터 DOI와 저장소 직접 접속은 실패하여 메타데이터 수준의 확인이다. 데이터셋 라이선스 및 수치 범위가 불명확한 부분은 not found로 표시했다. 새 연구자가 직접 결과를 봉인한 실험이나 제품 모델의 독립 검증은 수행하지 않았다. 본 보고서에서 정한 합성 정답·보간·오차 예산은 프로젝트 소유자의 승인 전 제안 상태이다.

## 8. 이 시각이 우리 프로젝트에서 바꾸는 것 → 근거 URL (최종 표)

| 변경 사항 | 판단 | 근거 |
|---|---|---|
| CPM 감쇠와 B, 피크/유도전위 및 시험 임계를 별도 필드로 관리 | 채택 권고 | https://webstore.iec.ch/en/publication/68397 ; https://doi.org/10.34342/iesj.2022.46.5.199 |
| 한 개 k 대신 위치·극성별 감쇠 지도, 미도달을 검열로 저장 | 우선 구현 | https://www.descoindustries.com/PDF/TB-8002.pdf |
| 유량·주파수·전압의 교차 조건표, 장치 간 계수 합병 금지 | 범위 제한 | https://doi.org/10.34377/aps.28.2_76 ; https://www.iesj.org/content/files/pdf/papers/36/36-5-297.pdf |
| 차폐 계수와 유도전압 관측항 분리, 전극 그리드와 부품 지그를 구분 | 독립 교정 필요 | https://doi.org/10.34342/iesj.2022.46.5.199 ; https://doi.org/10.1016/j.procs.2016.05.047 |
| 움직이는 부품의 전위 입출구·속도·노출 이력을 독립 측정 | 부품 승격 전제 | https://doi.org/10.2486/indhealth.2018-0047 |
| 명목 성능 수치와 실제 paired 관측을 구분하고 제조사 사양의 풍량 조건 보존 | 데이터 타입 제약 | https://www.keyence.com/products/static/ionizer/sj-f700/specs/ ; https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf |
| 독립 RC 실행기·합성 해로 시간갱신과 저장복원부터 검증 | 수치 검증 | https://github.com/modelica/ModelicaStandardLibrary ; https://ngspice.sourceforge.io/ |
| 공개 계산 재현 패키지로 PDE 수렴을 검사하되 실험 검증 점수와 분리 | 추가 후보 | https://doi.org/10.34711/inptdat.668 ; https://doi.org/10.1088/1361-6595/aad768 ; https://www.inptdat.de/dataset/comparison-six-simulation-codes-positive-streamers-air |
| 교정 불확도와 허용오차를 미리 정한 DH1/DH2 실측, 평가 결과 봉인 | 실측 전에는 독립 정확도 미검증 | https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.descoindustries.com/PDF/TB-3090.pdf ; https://webstore.iec.ch/en/publication/76893 |
