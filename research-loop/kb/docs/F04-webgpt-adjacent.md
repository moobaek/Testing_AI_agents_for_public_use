---
id: F04-webgpt-adjacent
question_id: F04
domain: factory-sim
source: webgpt-adjacent
title: 짧게 끝나는 사건(사람 · 사고 · 차량 오염) — 무엇으로 줄이고 어떻게 재나
origin: AMS 정조준 시험 — 사람 4 · 사고 3 · 차량 2 건은 지금 레버로 활성 시간이 안 줄어듦
---
# F04 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단기·자기종료 오염 사건을 제어 가능한 품질 위험으로 바꾸기: 이웃 산업의 방법과 2021–2026년 연구

조사일: 2026-11-29. 범위: 제약·바이오 무균 제조, 병원 수술실과 실내 에어로졸 제어, 우주 하드웨어 오염 공학, 산업용 로봇 청정 적합성 시험, 반도체 FOUP 및 결함 계측, 자율주행의 희귀사건 검증. Deep Research를 사용하지 않고 일반 채팅에서 검색했다.

## 1. 이 보고서의 역할과 핵심 결론

기존 F04 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F04/webgpt.md, master, 읽은 blob SHA 8dc650ce064fd3aff6284c947a928f301ca6c93a)는 사람의 고전적 방출량, 반도체 작업자 CFD, ISO 회복시험, PDR, Poisson 수율, CRN 비교 등을 이미 다루었다. 여기서는 그 설명을 반복하지 않고, 이웃 분야의 새로운 계측·개입 설계와 최근 근거를 추가한다. 표준은 연결에 필요한 범위에서만 재사용한다.

**결론: AMS가 짧은 사건을 반드시 종료시킬 필요는 없다. 예방(발생 확률), 전달 차단(공간·보호 상태), 발생 후 제거(회복), 제품 선별·보호(손실 제한)를 각기 다른 제어 문제로 취급해야 한다.** 제약 분야는 제조·작업절차·계측을 통합하는 오염관리 전략을 채택하고, 우주 분야는 민감 표면별 누적 오염 예산을 배분하며, 자율주행 분야는 희귀 위험의 표본 선택과 실제 발생 분포의 재가중을 구분한다. 이 세 가지를 결합하면, 자연 종료하는 사람·차량 사건도 정책의 유효성을 판정할 수 있다. 근거: EU GMP Annex 1(2022), https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf ; NASA GSFC-STD-7000B(2021), https://standards.nasa.gov/sites/default/files/standards/GSFC/B/0/gsfc-std-7000b_signature_cycle_04_28_2021_fixed_links.pdf ; Qian et al.(2026), https://www.nature.com/articles/s41467-026-69675-8 .

TAKT의 내부 자료(사용자 제공, 잠정값)는 62개 고정 시점, 81개 채점 가능 사건, 감지 59/65, 설비 단일 정답 14/71(복수 허용 42/71), 원인 8/71, 레버 연결 7/71, 기존 정의에 따른 해결 0/81을 제시한다. 한 후보의 물리 평가 약 79초, 예산 120초, 실제 고장 설비를 직접 정비한 시험 5/5 성공, 최상위 설비 적중 16/92 역시 내부값이다. 이는 외부 검증값이 아니다. 관련 프로젝트 자료: 01-FACTORY-SIM-BRIEF.md(2026-11-28, 사용자 제공). 이 보고서가 바꾸려는 것은 특히 자기종료 환경 사건의 목적함수 및 조치 공간이지, 설비 고장 진단 성능이나 기존 0/81의 소급 수정이 아니다.

근거 등급은 **표준/공적 지침**, **실측(해당 조건에서만 확립)**, **수치해석/모델(가정 의존)**, **TAKT 제안(검증 필요)**, **not found(공개 검색으로 확인 못 함)**로 표시한다. 다른 산업의 수치는 기본값이 아니라 시험 계획과 민감도 범위의 근거다.

## 2. 최근 동향 지도 — 무엇을 새로 가져오는가

| 연도 | 이웃 분야 | 자료/결과 | TAKT로 이전할 내용 | 이전 금지 |
|---|---|---|---|---|
| 2021 | 우주 하드웨어 | NASA GEVS, 민감 부품별 오염 예산·검증 계획 | 웨이퍼/공정별 누적 허용량과 증빙 | 광학계 허용량을 웨이퍼에 적용 |
| 2021 | 산업보건/실내 공기 | Lindsley 등, 공기정화기 위치와 복합 보호의 대조 실험 | 발생원 근처 제어와 대상 위치 계측 | 호흡 노출 감소율을 수율 감소율로 적용 |
| 2022 | 병원 | Rogak 등, 순간 방출 추적자 실험 및 공개 데이터 | 국부 전달 지연과 초기 포획·감쇠 분리 | 병실의 시간상수를 팹에 복사 |
| 2022 | 제약 | 개정 EU GMP Annex 1 | 설계–절차–계측 순서, 사건 포착, 재가동 자격 확인 | Grade A를 반도체 제품 합격기준으로 간주 |
| 2023 | 희귀사건 검증 | Feng 등, 자율주행 가속 검증 | 이벤트 집중 검증과 분포 교정 | 보고된 가속 배율을 우리 엔진에 기대 |
| 2023 | 가운 관리 | IEST-RP-CC003.5의 수명 추적 | 가운 ID·세탁 횟수·교체 레버 | 모든 가운에 같은 수명 한계 부여 |
| 2024 | 제약 | Meng 등, 가운 형태·세탁 횟수·활동 비교 실험 | 방출률을 사람·동작·가운 상태의 함수로 | 최대 시험값을 평균 방출률로 사용 |
| 2024 | 수술실 | Nooh 등, 교통/문 열림 개입 전후 입자 계측 | 통행 예방 정책을 별도로 실증 | 수술 부위 입자 감소를 fab 수율로 환산 |
| 2024 | 반도체 | Lee 등, FOUP 3D 유동 MRV 및 CFD | 포트별 퍼지와 경계 상태의 독립 제어 | 유동 검증을 입자/수율 검증으로 혼동 |
| 2025 | 청정 제조·AMR | ISO 14644-5 개정, Fraunhofer AMR 작동별 인증 | 운영관리·차량 작동 모드별 시험 | ISO 등급을 차량 방출률로 환산 |
| 2025 | 반도체 | Amato 등, SEM 결함과 전기검사 수율 데이터 | 결함–제품 결과 연결과 홀드아웃 검증 | 예측 특성의 중요도를 인과적 kill ratio로 해석 |
| 2026 | 청정 제조·통계 | Lange의 단방향류 실험 데이터; Qian 등의 시험 표본 최적화; IEST 청소 RP 개정 | 국부 회복 검증, 대표성과 꼬리 보장, 이상사건 후 복구 절차 | 공개 데이터가 곧 팹 교정 데이터라는 가정 |

출처(위 표 행 순서): https://standards.nasa.gov/sites/default/files/standards/GSFC/B/0/gsfc-std-7000b_signature_cycle_04_28_2021_fixed_links.pdf ; https://www.cdc.gov/mmwr/volumes/70/wr/mm7027e1.htm ; https://doi.org/10.1111/ina.13110 ; https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf ; https://doi.org/10.1038/s41586-023-05732-2 ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003 ; https://doi.org/10.1016/j.jobe.2024.110829 ; https://doi.org/10.1016/j.arth.2023.05.091 ; https://doi.org/10.1109/TSM.2024.3473868 ; https://www.iso.org/standard/88599.html ; https://www.db.cleanmanufacturing.fraunhofer.de/en/test/9669 ; https://doi.org/10.3390/s25134218 ; https://doi.org/10.14279/depositonce-23030 ; https://www.nature.com/articles/s41467-026-69675-8 ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018 .

## 3. 사람·가운·차량: 최근 실측으로 방출 모델을 확장

### 3.1 가운을 이진 플래그가 아니라 수명 상태로 취급

Han Meng, Angus Shiue, Chenhua Wang, Junjie Liu, Lizhi Jia, Graham Leggett (2024), “Particle and bacterial colony emissions from garments and humans in pharmaceutical cleanrooms”, Journal of Building Engineering 97, 110829, https://doi.org/10.1016/j.jobe.2024.110829 . 저자 기관의 연구 소개: https://rnd.ntut.edu.tw/p/404-1042-146771.php?Lang=en . 출판사 공개 초록과 공개 결과 일부: https://www.sciencedirect.com/science/article/pii/S2352710224023970 .

연구는 가운 자체의 Helmke drum 시험과 가운 착용자의 Body-box 시험을 구분했다. 다음은 저자들이 공개한 수치다. 논문 전체 표에 직접 접근하지 못했으므로 입자 채널의 누적/차분 정의와 모든 조합별 원자료는 not found로 남긴다.

| 비교/조건 | 0.5 µm 채널 | 5.0 µm 채널 | 의미 |
|---|---:|---:|---|
| 분리형/일체형 가운 비교 | 2.0–3.5배 | 7.0–22.7배 | 연구 조건에서 관측한 방출률 비 |
| 세탁 100회 분리형, 무릎 굽힘 | 654,603 P/min | 27,185 P/min | 시험에서 관찰된 최대 인체 착용 조건 방출률 |
| 가운 자체 방출률의 인체 방출률 대비 비중 | 최대 3.89% (저자 보고) | — | 옷 자체 시험만으로 착용자 동작을 대체할 수 없음 |
| 가운 자체 시험, 1회 세탁에서 100회로 증가 시 0.5 µm 결과 | 일체형 4,137 P/min, 분리형 5,085 P/min (100회 값) | not found | 인체 착용 최대값과 구분해야 함 |

출처: Meng et al. (2024), https://www.sciencedirect.com/science/article/pii/S2352710224023970 ; https://rnd.ntut.edu.tw/p/404-1042-146771.php?Lang=en . 이 수치는 출판사 표기의 입자 지름 채널을 그대로 옮긴 것이다.

**TAKT 제안:** 인원별 방출함수 q(i,b,t) [particles/s]를 다음처럼 정의한다.

$$
q_{i,b}(t)=q_b(a_i(t),g_i,n_i,f_i)
$$

a: 동작 종류/강도, g: 가운 형식, n: 세탁 또는 사용 이력 횟수, f: 착용 상태, b: 서로 겹치지 않는 입자 크기 구간. 기존의 사람 이벤트 지속시간을 조작하지 않고 q를 바꾼다. 확률적 개인차와 조합의 상호작용은 실험 결과로 추정한다. P/min은 /60으로 초당 환산하되, 누적 채널이 확인되기 전에는 독립 크기 구간의 값을 얻었다고 간주하지 않는다.

IEST-RP-CC003.5(2023년 3월 초판)는 비강제적 가운 선택·사양·유지·시험 지침이며, 바코드 및 RFID 기반 사용수명 추적을 다룬다. 근거: https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003 . 따라서 가운 관리 레버는 단순히 품질을 높이는 슬라이더보다 교체 기준, 세탁 이력 추적 및 재자격 확인으로 설계할 가치가 있다. 팹의 허용 세탁 횟수 및 그 횟수별 방출계수는 not found. 특정 연구의 100회를 교체 기준으로 채택하지 않는다.

### 3.2 바닥 재비산: 가운 방출과 별도의 기억 상태

Ahmed Benabed 등(2022), “PM10, PM2.5, PM1, and PM0.1 resuspension due to human walking”, 게재지·권호는 공개 검색 결과의 불일치 가능성 때문에 not found로 남기고 원문 링크를 기준으로 한다. 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9015701/ ; 초록 https://pubmed.ncbi.nlm.nih.gov/35463201/ . 실험은 합성 카펫에 중화 알루미나 분진을 올린 실물 크기 챔버에서 10분 보행 후 질량수지로 재비산계수를 추정했다.

| PM 질량 범주 | 평균 재비산률 [h^-1] |
|---|---:|
| PM10 | (2.5 ± 0.6) × 10^-1 |
| PM2.5 | (1.9 ± 0.5) × 10^-2 |
| PM1 | (6.5 ± 0.3) × 10^-3 |
| PM0.1 | (4.3 ± 0.3) × 10^-3 |

이는 입자 수/person/min이 아니며, 바닥에 있는 질량의 단위시간당 비율이다. PM 범주도 서로 포함 관계이므로 합산하면 안 된다. 동일 방향의 별도 연구 Baoqing Wang, Zhenzhen Tang, Yinuo Li, Ningning Cai, Xinxin Hu (2021), Journal of Cleaner Production 126488, https://doi.org/10.1016/j.jclepro.2021.126488 은 바닥 PM2.5 부하 0.11, 0.18, 0.30 g/m²에서 보행 유도 질량원 7.62×10^-11, 1.25×10^-10, 2.08×10^-10 kg/s를 보고한다. 일반 실내의 두 연구 모두 팹 바닥 및 차량의 실측 방출률로 사용할 수 없다.

**TAKT 제안:** 청소 이후 축적된 바닥 저장량 F(z,b) [particles]를 상태로 두면, 동일 인원의 반복 통행이라도 방출이 달라진다.

$$
S_{z,b}^{res}(t)=r_{z,b}(a,v,\text{floor})F_{z,b}(t),\qquad
\dot F_{z,b}=J_{floor,z,b}-S_{z,b}^{res}-R_{clean,z,b}.
$$

r [s^-1], J와 R [particles/s]. 차량 바퀴 접촉도 이 항의 후보지만 별도 교정 필요. 질량에서 수로 바꾸려면 입자의 밀도·크기분포·형상이 필요하며 위 PM 값으로 수를 임의 환산하지 않는다. 출처: 위 두 실내 실험. 이 모델은 확장 제안이지 해당 연구의 팹 검증 결과가 아니다.

### 3.3 차량: 2025년 실제 AMR 적합성 시험을 찾았으나 방출률은 여전히 미확인

Fraunhofer IPA Clean Manufacturing 데이터베이스, 2025-12-16 등록, project DM 2512-1697, Autonomous mobile robot AMR 1000. https://www.db.cleanmanufacturing.fraunhofer.de/en/test/9669 .

| 시험대상/작동 | 공개된 결과 |
|---|---|
| AMR 사양 | 자중 530 kg, 최대 속도 6 km/h, 최대 적재량 1,000 kg (기기 사양이며 시험 속도 아님) |
| 주행 | ISO Class 5 적합 |
| 리프팅 | ISO Class 5 적합 |
| 충전 | ISO Class 4 적합 |
| 전체 | ISO Class 5 적합 |
| 시간당 입자 수·입자크기별 원자료·측정 위치별 농도 | not found |
| 동일 차량의 속도/부하/휠 교체에 따른 절대 방출률 | not found |
| 반도체 생산 OHT/AMHS 차량의 particles/vehicle/s | not found |

이 인증은 차량의 정지·운행·조작 상태를 분리한다는 점에서 중요한 실무 근거다. 단, 이번 조사에서 인증 페이지를 직접 다시 열 때 캐시 오류가 발생하여 검색 인덱스에 노출된 인증 기록만 확인했다. 원 시험성적서 전체는 not found. ISO 14644-14:2026의 적합성 시험 공개 발췌는 고농도 위치 등에서 복수 크기 범위를 측정하며 전체 장비의 총방출률을 결정하는 시험이 아님을 명시한다. https://www.iso.org/standard/91615.html ; https://www.iteh.asia/catalog/standards/iso/fa5c4a1c-d164-414c-9e66-91ab36ddf755/iso-14644-14-2026 . 인증 등급을 표준 농도 상한과 대응시켜도 총 방출계수로 환산할 수 없다.

**권고 계측(수지에 따른 제안):** 동일 시험구역에서 배경, 정지, 주행, 제동/선회, 적재/리프팅, 정비 전후를 별도 반복하고, 휠 주변·차량 통과 경로·제품 높이에서 크기별 OPC와 표면 witness를 동기 기록한다. 잘 혼합되는 시험 챔버라면 체적 V [m³], 독립 측정한 제거율 k_b [s^-1], 배경 초과 농도 c_b [particles/m³]로 전체 방출수 M_b [particles/pass]를 추정할 수 있다.

$$
M_b=V[c_b(t_2)-c_b(t_1)]+Vk_b\int_{t_1}^{t_2}c_b(t)\,dt.
$$

유입·유출이 별도이면 수지에 각각 추가한다. 시간 구간에 완전한 방출과 회복을 포함시키고 배경 보정의 불확실성을 기록한다. 완전혼합이 아닌 국소 인증 자료로는 이 공식을 그대로 사용하지 않는다. 유동 및 메트롤로지 기반 방출계수 사용의 산업 사례: Fraunhofer IPA, https://www.ipa.fraunhofer.de/en/business-solutions/testing-and-certification/cleanroom-certification.html .

## 4. 실내·제약·수술실의 개입 설계: 단순 경보가 아닌 정책

### 4.1 제약 2022 Annex 1과 ISO 2025 운영 표준

European Commission, EU GMP Annex 1, 2022-08-22, C(2022) 5938 final, https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf . §§2.2–2.5, 4.29–4.30, 7.17–7.18, 9.16–9.21를 공개 문서에서 확인했다. 제약 제조용 기준이며 반도체에 강제되는 규정은 아니다.

| 조항 | 실제 기준/방침 | TAKT 이전 |
|---|---|---|
| 2.2–2.5 | 시설·공정 설계, 절차, 계측을 통합한 오염관리전략(CCS) | 사후 알람 외에 설계·예방 조치를 레버로 등록 |
| 4.29 | 작업 후 자격검증한 clean-up 기간, 지침값 20분 미만 | 공기 회복 및 구역 재가동을 사건 종료와 분리 |
| 4.30 | 단방향류 작업 위치 풍속 지침 0.36–0.54 m/s, 별도 과학적 근거 허용 | 국부 풍속과 유동 시각화 검증 |
| 7.17–7.18 | 가운 세탁·멸균 최대 횟수 검증, 비필수 활동 최소화, 느리고 통제된 동작, 중요 구역 근처 통행 제한 | 가운 사용 이력, 동선·속도·업무 예약 레버 |
| 9.16–9.17 | Grade A의 중요 공정 전체에 ≥0.5, ≥5 µm 연속 계측, 샘플유량 최소 28 L/min | 샘플 체적·센서 지연·시간창을 관측 모델에 명시 |
| 9.19–9.21 | 오염원이 센서에 위해를 줄 수 있으면 별도 감시 전략, 샘플 체적 정당화 | 스필 및 고농도 사건의 센서 신뢰도 플래그 |

출처: 위 EC 공식 문서. 이 값들은 제약 무균 작업 지침값이지 보행 속도 상한, 팹 ACH, 웨이퍼 합격기준이 아니다.

ISO 14644-5:2025, 제2판 Operations, https://www.iso.org/standard/88599.html 는 운영관리 프로그램(OCP)에 인원, 출입, 자재·이동식 장비 반입, 가운, 청소, 유지보수 및 모니터링을 포함한다. 공개 소개와 §7.4 발췌(https://www.iteh.eu/catalog/standards/sist/31ddbd23-6322-44c4-b23f-7b2f16a0bd64/sist-en-iso-14644-5-2025)를 확인했다. 인원 입퇴실의 물리적 또는 시간적 분리와 일방통행 필요성 검토를 운영 변수로 번역할 수 있다. 범용 오염 감소율은 not found.

### 4.2 동선을 줄인 실증 사례: 수술실

Anas Nooh, Michael Tanzer, Muadh Alzeedi, Tommy Lavoie-Turcotte, Adam Hart (2024), The Journal of Arthroplasty 39(1):255–260, https://doi.org/10.1016/j.arth.2023.05.091 ; https://pubmed.ncbi.nlm.nih.gov/37295618/ . 2021-11-03~2022-06-22 관절 성형수술 50건(각 군 25건)에서 문 열림을 계수하고, 문을 향한 카메라를 개입으로 도입했다. 0.5–10 µm 입자를 수술영역과 출입문 사이에서 계측했다.

- 분당 문 열림 횟수: 개입군 30% 감소(p<0.001).
- 수술영역 입자 수: 크기 채널별 26–43% 감소.
- 문 사이의 입자 수: 2–42% 감소; 0.5, 0.7, 1 µm에서 유의한 차이를 보고.
- 이 연구는 입자와 통행을 비교한 것이며 반도체 결함이나 수술부위 감염률 감소를 입증한 연구가 아니다.

출처: https://www.arthroplastyjournal.org/article/S0883-5403%2823%2900633-2/abstract ; https://pubmed.ncbi.nlm.nih.gov/37295618/ .

시뮬레이터에는 카메라를 그대로 넣을 필요가 없다. 업무상 필요한 통행과 제거 가능한 왕복 통행을 구분하여 예약·물품 사전배치·알림·동선 변경으로 시험한다. 같은 통행 횟수를 다른 구역으로 옮겼을 때 전체 사건율이 그대로여도 취약 웨이퍼 근처의 사건율이 낮아질 수 있다. 따라서 구역별 분모와 제품 추적을 보존한다. 해당 연구의 관측 효과 크기는 전이 가능성이 있는 가설이지 팹용 정책 상수가 아니다.

### 4.3 공기정화의 위치와 다중 방어 효과

William G. Lindsley et al. (2021), MMWR 70:972–976, https://www.cdc.gov/mmwr/volumes/70/wr/mm7027e1.htm , DOI https://doi.org/10.15585/mmwr.mm7027e1 . 회의실의 모의 호흡원과 수용체를 이용한 실험에서 두 HEPA 정화기 위치에 따라 평균 에어로졸 노출이 49%, 52%, 55%, 65% 감소했다. 마스크만 사용 시 72%, 두 방법 병용 시 최대 90% 감소였다. 각 시험은 60분이며 조건당 반복 4회. 공개 데이터: NIOSH (2022), https://stacks.cdc.gov/view/cdc/222927 .

이 결과는 공기 제거와 전달 차단을 조합해 노출량을 낮출 수 있다는 실험적 근거다. 호흡기 에어로졸의 질량농도 감소값을 가운 방출 입자의 수농도 또는 웨이퍼 kill ratio에 직접 적용하지 않는다. 위치별 FFU와 FOUP 차폐를 별개 레버로 두되 곱셈 효과나 가산 효과를 실험 없이 강제하지 않는다.

## 5. 순간 방출과 국부 회복: 실험 데이터 기반 축약 제어모델

### 5.1 최근 데이터가 보여주는 단일 ACH 모델의 한계

Steven N. Rogak, Adam Rysanek, Jim Myungjik Lee, Surya Venkatesh Dhulipala, Naomi Zimmerman, Martin Wright, Mitch Weimer (2022), Indoor Air 32(10):e13110, https://doi.org/10.1111/ina.13110 . 빈 4인 병실에서 공기정화기 네 배치·커튼 세 배치에 걸친 38개 순간 추적자 실험을 수행했다. NaCl 에어로졸의 질량평균 공기역학적 지름 약 3 µm, 방을 가로지르는 전달시간 1.5–4분이었다. 초기 제거와 뒤쪽 감쇠의 영향이 달랐으며, 감쇠율만으로 정상상태 농도 저감을 설명하기 어려웠다. 공개 데이터 https://doi.org/10.5683/SP3/Y5NKNT ; 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9874710/ .

Julia Lange (2026-05-01 발행, 2026-06-19 저장소 등록), TU Berlin DepositOnce, 연구 데이터, https://doi.org/10.14279/depositonce-23030 ; https://depositonce.tu-berlin.de/items/62d5f5c8-12b9-4d06-a5f1-ef5da5a6ec17 . ISO Class 2–4 수직 단방향류, 지름 300 mm 원형 장애물, 유입 풍속 0.22–0.44 m/s에서 장애물 후류 농도와 감쇠를 계측했다. 가까운 후류(300 mm 이하)에서 속도–농도 관계가 선형이 아니었고, 입자 발생 중단 후 감쇠 시작까지 수 초 지연이 관찰됐다. 저장소에 위치·풍속 조건별 입자/속도 텍스트 및 평가 노트북이 공개되어 있다. 본 조사에서 데이터 파일 자체를 다운로드·적합하지 않았으므로 조건별 감쇠상수 수치는 not found. 이 자료는 단방향류 장비 뒤쪽의 국부 회복 모델을 검증할 수 있는 우선 후보이며, 특정 생산팹 실측은 아니다.

### 5.2 ISO 회복시간은 비교 시험, 제품 노출은 별도 적분

ISO 14644-3:2019 회복시험과 기존 F04가 다룬 100:1 기준을 사용한다. 공식 표준 https://www.iso.org/standard/14644-3 ; 기존 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F04/webgpt.md . 배경 보정 초과농도 c에 대해 1차 완전혼합 모델이 성립한다면

$$
k=-\frac{\ln[c(t_2)/c(t_1)]}{t_2-t_1},\quad
t_{100}=\frac{\ln(100)}{k},\quad k=\frac{ACH}{3600}\quad [s^{-1}].
$$

마지막 등식은 이상적인 청정 공급과 완전혼합, 환기 지배의 경우에만 성립한다. 예를 들어 ACH=60 h^-1이라는 **가상 입력**이면 t100=276.3 s이다. 이는 문헌에서 얻은 팹 실제 ACH가 아니다. ISO 회복시험은 해당 표준 적용 조건에 따라 수행하고, 단방향류 국부 제품 노출의 감쇠계수는 별도 계측한다. 배경이 유의하면 절대 농도의 비율과 배경 보정 비율을 구분해야 한다.

다음은 본 보고서의 새 제안이다. 가까운 발생원에서 제품에 도달하기까지의 지연과 초기 포획을 분리하여 임펄스 응답을 사용한다.

$$
h_{z,b}(t)=\mathbf 1(t\ge \tau)\frac{f_{z,b}}{V_z}\exp[-k_{z,b}(t-\tau)].
$$

f는 해당 유효 혼합구역까지 들어온 방출 입자의 분율(0–1), V [m³], k [s^-1], τ [s], h [m^-3]. 단일 유효 구역에서 방출률 q [particles/s]를 합성곱하면 c(t)=∫q(s)h(t-s)ds. 복수 경로에서 질량을 중복 생성하지 않게 f의 배분을 제한한다. f와 k는 함께 추정하면 식별성이 나쁠 수 있으므로 방출수, 초기 포획, 농도 시계열을 독립 측정한다. 이 형태는 Rogak과 Lange의 결과에서 착안한 제안이며 그들의 논문에 적합한 TAKT 전용 계수는 not found.

### 5.3 이산 틱의 정확 적분과 제어 지연의 상한

구역별 초과농도 c에 대해 일정한 틱 내 q/V와 k를 가정하면

$$
c_{n+1}=c_n e^{-k\Delta t}+\frac{q}{Vk}(1-e^{-k\Delta t}),
$$

$$
I_n=\int_{0}^{\Delta t}c(t)dt=
\frac{c_n(1-e^{-k\Delta t})}{k}+
\frac{q}{Vk}\left[\Delta t-\frac{1-e^{-k\Delta t}}{k}\right].
$$

I의 단위는 particles·s/m³, Δt는 실제 물리 초이다. k=0이면 극한값 c_{n+1}=c_n+qΔt/V, I_n=c_nΔt+qΔt²/(2V)를 사용한다. 틱 중 통과나 문 개폐, 웨이퍼 차폐 상태가 바뀌면 구간을 그 시각에서 나눈다. 1틱 미만 이벤트를 틱 전체의 발생으로 확대하지 않는다. 실제 factory tick 길이는 사용자 자료에서 확정하지 않았으므로 이 보고서에서는 상수로 지정하지 않았다. 위 식은 1차 수지의 해를 직접 유도한 수치 구현 제안이다. 근거가 되는 물리 모델: ISO 14644-3 https://www.iso.org/standard/14644-3 ; 국부 시간응답 자료 https://doi.org/10.14279/depositonce-23030 .

순간 방출 후 초기 초과농도 c0, 자연 제거율 k0, 제어 실제 작동까지 물리 지연 δ, 작동 후 제거율 k1≥k0라면 (제품이 계속 노출되어 있다고 가정) 지연 이후 제어의 전체 노출 절감률은 다음과 같다.

$$
E_0=\frac{c_0}{k_0},\qquad
E_a=\frac{c_0(1-e^{-k_0\delta})}{k_0}+\frac{c_0e^{-k_0\delta}}{k_1},
$$

$$
\eta=1-E_a/E_0=e^{-k_0\delta}(1-k_0/k_1).
$$

이 식은 1차 감쇠 가정에서의 유도 결과이다. 지연이 길어질수록 남은 개선 가능량이 작아진다. k1→∞라 해도 η≤exp(-k0δ). 제품이 먼저 닫히거나 이동하면 실제 이득은 그 시점까지 다시 적분해야 한다. AMS 평가 벽시계 79초를 시뮬레이션 물리 지연과 혼동하면 안 된다. 실제 온라인 제어라면 감지–결정–전달–작동의 물리 지연을 실측하여 δ를 만든다. 예측 계산에 걸린 실시간이 제어 시각에 영향을 주지 않는 오프라인 평가라면 별도로 계산 예산에만 반영한다.

### 5.4 센서도 사건을 놓칠 수 있다: 계수 관측 모델

OPC 샘플 유량 Q_s [m³/s], 측정창 W [s], 채널별 효율 ε_b, 센서 위치 x_s이면, 이상적 독립 계수 근사에서

$$
N_b\sim\operatorname{Poisson}\left(\epsilon_b Q_s\int_{t}^{t+W}C_b(x_s,u)du+\mu_{noise,b}\right),\quad
\widehat C_b=\frac{N_b}{Q_sW}.
$$

이는 본 보고서의 관측모델 제안이며 모든 실제 OPC가 Poisson 계수라는 주장이 아니다. EU Annex 1 §9.17의 최소 28 L/min을 예시로 쓰면 1초에 0.4667 L, 30초에 14 L를 표집한다. 균일 100 particles/m³의 가상 농도에서 이상적 1초 표집 기대수 0.0467, 30초 기대수 1.4로, 0개가 나올 확률은 각각 exp(-0.0467), exp(-1.4)이다. 짧은 측정창은 시간 분해능이 좋아도 낮은 농도에서 계수 불확실성이 커진다. 실제 장비의 효율, 관로 전달손실, 계수 포화, 위치별 농도, 배경과 노이즈를 추가 확인한다. 출처: https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf (§9.17 및 Table 5 note 2). ISO의 샘플링 및 시험 목적: https://www.iso.org/standard/14644-3 . 센서 적합성 수치와 TAKT 최적 측정창은 not found.

## 6. FOUP·격리와 스필: 원인이 끝나도 제품 보호와 복구를 이어간다

### 6.1 최근 FOUP 3차원 실측이 주는 구조

Sung Gwang Lee, Juhan Bae, Hoomi Choi, Jaein Jeong, Youngjeong Kim, Wontae Hwang (2024), IEEE Transactions on Semiconductor Manufacturing 37(4):620–628, “Quantitative 3-D Flow Visualization of Conventional Purge Flow Within a Front Opening Unified Pod (FOUP)”, https://doi.org/10.1109/TSM.2024.3473868 . 저자 기관 공개 초록 https://snu.elsevierpure.com/en/publications/quantitative-3-d-flow-visualization-of-conventional-purge-flow-wi/ . MRV로 3D 유동을 계측하고 CFD로 포트 유량 조합을 조사한 연구다. 전면 퍼지가 EFEM 외기 유입을 막는 경계를 만들고, 후면과 전면에서 형성된 흐름이 웨이퍼 사이의 유동을 결정한다. 연구 목표는 습기와 AMC 반응에 의한 잔류 결함을 줄이는 것이다. 직접 측정한 particle/wafer 감소율과 범용 최적 퍼지 유량은 공개 초록에서 not found.

TAKT는 외부 공기와 FOUP 내부를 서로 다른 상태로 저장한다. b 크기 채널에서 간략한 내부 수지는 다음과 같다.

$$
V_f\dot C_{f,b}=Q_{in}C_{ext,b}-Q_{out}C_{f,b}
+S_{f,b}-k_{surf,b}V_f C_{f,b}.
$$

V_f [m³], Q_in, Q_out [m³/s], C [particles/m³], 내부 방출 S [particles/s], 표면 제거 k_surf [s^-1]. 실제 유량 균형, 청정 퍼지의 유입농도 및 별도 경로를 추가한다. 문 개폐, 슬롯 위치, purge on/off와 전·후면 제어를 별도 상태로 둔다. 습도/AMC는 농도 종류와 반응을 따로 두며, 위 입자 수지의 C에 더하지 않는다. 제약의 isolator와 RABS(장벽 시스템)의 원리도 제품과 환경의 접촉 경로를 통제하는 데 참고할 수 있다(EU GMP Annex 1 §4, https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf ). 무균성 보증 수치를 웨이퍼 보호 계수로 변환하지 않는다.

### 6.2 스필: 처리 종료보다 경계 유지·재가동 허가

IEST-RP-CC018.6, 2026년 4월 초판, https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018 . 공개 변경 설명에는 잔류물, 청소 범위와 빈도, 그리고 계획·비계획 중단 이후의 복구 계획이 추가·확대되었음을 확인할 수 있다. 전문은 유료이므로 세부 기준 및 대응 시간별 감소량 not found. EU GMP Annex 1 §9.23은 이상사건 후 청소·소독의 효과 확인을 위한 추가 표본 위치를 고려한다(https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf ). 기존 F04의 안전 근거 OSHA https://www.osha.gov/semiconductors/silicon/device-fabrication 와 연결한다.

**TAKT 상태기계 제안:** 발생 → 감지 → 안전한 권한 있는 대응/구역 차단 → 확산·노출 감소 → 잔류 오염 제거 → 측정으로 안전·품질 요건 확인 → 재가동 허가. 실제 스필 대응은 물질별 현장 EHS 절차와 훈련된 대응 인력을 전제로 하며 본 보고서는 현장 화학 사고 대응 매뉴얼이 아니다. 사고 시각, 액체의 면적 및 잔류량, 화학종별 농도, 접근 제한 구역, 웨이퍼 보호 상태 및 검사/보류 여부를 모델링한다. 대기 중 입자의 회복만으로 표면의 액체·화학 위험이 끝났다고 판정하지 않는다. 반도체 스필의 대응 시간 1초/1분 단축에 따른 wafer defect 감소 실측은 not found. 대조군에서도 안전 필수 절차를 제거하거나 위험을 발생시키지 않는다.

## 7. 우주 산업에서 배울 것: 제품별 오염 예산

NASA Goddard Space Flight Center (2021), GSFC-STD-7000B General Environmental Verification Standard, §2.8.1, https://standards.nasa.gov/sites/default/files/standards/GSFC/B/0/gsfc-std-7000b_signature_cycle_04_28_2021_fixed_links.pdf . 오염 민감도 및 임무 수명 동안 허용되는 침착량을 설정한 뒤, 제조·통합·시험·수송 등 단계별로 나누고 실제 계측 및 witness plate 결과와 비교하는 구조를 제시한다. 2021판을 확인했으며 2026년 재검증 이후 개정 유무는 not found. NASA 프로젝트의 추가 지침 https://epact2.gsfc.nasa.gov/tycho/STEREOContamControl.htm 에도 실제 장비 표면 측정이 곤란할 때 witness를 운영하는 예가 있다.

이 구조를 12단계 라인으로 옮길 때 모든 공정에 똑같은 입자 예산을 줄 필요는 없다. 제품 p, 공정 ℓ, 비중복 입자 구간 b에 대해 측정 가능한 허용 침착량 B_{pℓb}를 정의한다. D_{pℓb} [particles/m²]와 단위가 같도록 맞춘다.

$$
R_{p\ell b}=B_{p\ell b}-D_{p\ell b}.
$$

R은 남은 오염 예산이며, 음수이면 검증된 기준 초과이다. B가 없으면 초과 여부를 unknown으로 두고 수치를 생성하지 않는다. 제품을 청소 또는 공정 처리했을 때 기존 오염이 제거·고착·결함으로 변환되는 경로를 별도 계측한다. 누적 노출을 초기화하는 행위는 검증된 제거 동작에만 허용한다. NASA의 임무별 수치 자체는 전이 금지.

ISO 14644-17:2021 PDR 개념(https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen)을 결합하여 monitor wafer/witness의 전후 침착수와 노출 면적 A [m²]를 기록한다. 대조 witness와 같은 시간·표면·계측 조건으로 비교하며, 검출 한계와 표면 방향 차이를 기록한다. 현장 양산 웨이퍼의 B값, size bin별 deposition velocity는 not found. 공개 자료로 대신 정하지 않는다.

## 8. 희귀사건의 평가: 자율주행·통계·운영연구에서 이전

### 8.1 사건을 많이 주입하는 시험과 실제 발생률 추정을 구분

Shuo Feng, Haowei Sun, Xintao Yan, Haojie Zhu, Zhengxia Zou, Shengyin Shen, Henry X. Liu (2023), Nature 615:620–627, https://doi.org/10.1038/s41586-023-05732-2 . 위험 상태를 집중시키는 dense reinforcement learning의 자율주행 검증 연구에서 해당 시험의 평가 가속을 10³~10⁵배 보고했다. 이는 그 시험의 성과이며 TAKT 성능 전망이 아니다. Henry X. Liu, Shuo Feng (2024), Nature Communications 15:4808, https://www.nature.com/articles/s41467-024-49194-0 는 희귀사건과 고차원 변수의 결합으로 표본화 및 중요도 가중의 분산이 커질 수 있다는 한계를 다룬 논평이다.

Chen Qian, Jingbin Xu, Xin Xing, Feng Guo (2026), Nature Communications 17:3114, https://www.nature.com/articles/s41467-026-69675-8 . 실제 자연주행 자료를 기반으로 대표성과 위험 꼬리의 커버리지를 함께 고려하는 Kernel Test Case Sampling을 제시했다. 사고율 추정에는 사고 지시값뿐 아니라 주행거리라는 분모와 표본 가중을 사용한다.

**TAKT 적용:** 62개 고정 시점에 대한 집중 시험은 개입이 특정 사건에서 물리적으로 작동하는지 판별하는 스트레스 시험이다. 실제 발생률 추정용 표본과 섞지 않는다. 별도 자연발생 정책 시험을 통해 통과·사고·차량 발생률을 기록하거나, 알려진 발생 분포로 재가중한다. 주입 사건의 빈도로 현실에서의 위험률을 바로 계산하는 것은 금지한다.

구역, event type, 제품 개방 상태, 방출 크기, 주변 통행 동시성 등 strata h를 사전에 정의한다. 목표 모집단 확률 p_h가 있고 층별 n_h개의 독립 시드 대조쌍 차이 ΔL_{hi}가 있으면

$$
\widehat{\Delta L}=\sum_h p_h\left(\frac{1}{n_h}\sum_{i=1}^{n_h}\Delta L_{hi}\right).
$$

p_h는 실제 운영 로그나 명시된 게임 시나리오 분포에서 얻는다. 미측정이면 not found이며, 결과를 층별 조건부 효과로만 표시한다. 확률 밀도 p에서 q로 변경하여 샘플링했다면 E_p[L]=E_q[Lp/q]가 성립하는 지지집합 조건을 지켜야 한다. 가중치가 크면 표본 유효성이 약해질 수 있으므로 표본 수, 분산, 극단 가중치를 함께 공개한다. 위 두 식은 표준 기대값 항등식을 이용한 TAKT 설계 제안이다. 근거가 되는 방법론: Feng 2023 및 Qian 2026, Liu & Feng 2024.

### 8.2 예방과 완화의 서로 다른 분모

정책 u의 관측 구간 H [h], 자연 발생 사건 N_e, 예정 작업 기회 O, 완료된 wafer-pass W, 잠재 작업 기회 중 보류된 B를 기록한다. wafer-pass는 특정 공정의 한 웨이퍼 통과이며 재작업 통과는 별도 표시한다.

| 지표 | 정의 및 단위 | 무엇을 평가하는가 |
|---|---|---|
| 전체/위치별 사건율 | N_e/H [events/h] | 발생 예방 및 동선 분산 |
| 통행 기회별 사건율 | N_e/O [events/opportunity] | 업무량이 다른 정책의 예방 효과 |
| 입자 노출/생산 단위 | Σ_w E_{wb}/W [particles·s/m³/pass] | 보호/환기/동선 변경 |
| 실제 신규 결함/통과 | Σ_w ΔN_def,w / W [defects/pass] | 독립 검사에서 확인한 제품 결과 |
| 총 오염 손실 | Σ_w L_w [손실 또는 별도 물리 단위] | 시스템 수준 정책 효과 |
| 처리·보류·재작업 | W, B, 검사·대기 비용 | 노출을 줄이려고 생산을 과도하게 막는 정책 감시 |
| 제품 개방 상태 위험 | P(E_w>허용치), 또는 상위 꼬리 | 평균이 감추는 민감 사례 |
| 물리 복구시간 | 최초 자격 확인 시각−발생원 종료 시각 [s] | 재가동·정비 측정, 1차 정책 점수 아님 |

위 표는 제안 정의다. 분모가 0이면 비율은 NA, 총량과 기회 수는 별도로 기록한다. 개입 때문에 생산이 0이 된 것을 완벽한 정책이라고 점수화하지 않는다. 자연발생을 없애는 예방 레버의 평가는 개입 후에도 남은 사건들만 비교하면 선택 편향이 생길 수 있으므로 전체 동일 외생 기회를 비교한다. 참조: Qian 2026의 노출거리 기반 평가 https://www.nature.com/articles/s41467-026-69675-8 ; Annex 1의 전체 공정 감시 https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf .

고립된 사건의 평균 손실이 m이고 시간당 발생률 λ인 단순 정상 가산 모델이라면 시간당 기대 손실은 λm이다. 총 차이는

$$
\lambda_0m_0-\lambda_1m_1=(\lambda_0-\lambda_1)m_0+\lambda_1(m_0-m_1).
$$

왼쪽은 전체 개선, 오른쪽 첫 항은 기준 피해를 사용한 예방, 둘째는 남은 발생에 대한 완화다. 중첩 사건이나 비선형 yield, 정책에 따른 생산 기회 변화가 있을 때는 단순 분해를 실측 진실로 간주하지 말고 전체 롤아웃으로 평가한다. 예방·완화 상호작용의 배분 방식은 유일하지 않다.

### 8.3 왜 time until cleared로는 실패하는가

동일한 사람 통과가 길이 τ를 가지고 있고, 개입으로 방출량만 절반이 되면 통과 시간은 그대로다. 선형 모델에서 같은 경로와 차폐라면 초과농도 및 노출 적분은 절반이 된다. 기존 사건 객체의 종료시간만 비교하면 두 정책은 동점이다. 반대로 제품이 이미 보이지 않는 곳으로 이동했다면 공기 회복을 빠르게 하더라도 그 제품에서의 개선은 없을 수 있다. 이는 위 질량수지의 직접 결과이고 ISO 시험을 사건 종료 점수로 바꿀 이유가 되지 않는다. 근거: ISO 14644-3 https://www.iso.org/standard/14644-3 ; Rogak et al. 2022 https://doi.org/10.1111/ina.13110 .

희귀 사건에서 0건 관측은 위험 0의 증명이 아니다. 독립 동질 Poisson 과정이라는 가정 아래 관측 시간 H 동안 0건이면 λ의 단측 95% 상한은 -ln(0.05)/H≈2.996/H이다. 독립 Bernoulli 작업 기회 n개에서 0건이면 사건 확률의 정확 단측 상한은 1-0.05^(1/n)이다. 이는 분포식 P(N=0)=exp(-λH)와 P(X=0)=(1-p)^n를 풀어 얻은 값이며, 중첩 사건·시드 간 의존·주입 사건의 편향이 있으면 그대로 적용하지 않는다. 확률식의 수학적 참고: NIST/SEMATECH e-Handbook of Statistical Methods, Poisson distribution https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm ; binomial distribution https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm . 이번 검색에서 해당 NIST 페이지 본문 재확인은 하지 못했으며 수식은 위에 유도했다.

## 9. 노출→침착→결함→수율: 최근 계측과 ML

### 9.1 IRDS의 최근 기술 로드맵은 크기별·공정별로 다른 목표를 설정

IEEE IRDS, “Proactive Particle Control in Ultrapure Water (UPW) in Silicon Wafer Cleaning Process”, 2023 Update, https://irds.ieee.org/images/files/pdf/2023/WP_Proactive_Particle_Control_in_Ultrapure_Water_2023.pdf . 문서 §Yield distribution 및 Table 2 전후 본문은 층별 임계크기와 허용 결함밀도를 계산한다. 2022 기술 로드맵 예시에서 전도성 UPW 입자 3.5 nm 관련 허용량 약 136 particles/300 mm wafer와 gate의 ≥9 nm 입자 약 5 particles/300 mm wafer를 비교한다. 이는 문서 본문의 계산 예시로, 공기 중 입자 측정 결과나 보편적인 kill probability가 아니다. 표의 일부 크기 표기와 본문의 차이를 독립 확인하지 못했으므로 본문 예시만 인용하고 표의 다른 수치를 재구성하지 않는다.

의미: 제약 Grade A의 0.5 µm 및 5 µm 계측은 제품 공정의 나노미터급 임계 결함 위험과 동일하지 않다. IRDS는 측정 가능한 입자가 실제 임계 입자보다 훨씬 클 수 있다는 기술적 간극도 설명한다. 따라서 환경 OPC의 측정 범위를 곧 공정의 검출 가능 결함 범위로 간주해서는 안 된다. 해당 DUV 라인의 구체 노드, 패턴/층별 임계면적과 공기 오염 경로별 임계 입자 수는 not found. 위 UPW 기준은 wet clean의 특정 경로에도 독립 검증 없이 입력하지 않는다.

### 9.2 최신 결함-수율 데이터로 검증할 수 있는 것

Umberto Amato et al. (2025), “Detecting Important Features and Predicting Yield from Defects Detected by SEM in Semiconductor Production”, Sensors 25(13):4218, https://doi.org/10.3390/s25134218 ; https://www.mdpi.com/1424-8220/25/13/4218 . STMicroelectronics 제공 두 데이터셋의 공개 표에는 다음 수치가 제시된다.

| 데이터셋 | lots | wafers | dice | 검출 결함 수 | 평균 검사 layer 수/wafer |
|---|---:|---:|---:|---:|---:|
| ARES | 126 | 2,242 | 4,075,773 | 1,002,480 | 2.4 |
| TETIS | 120 | 2,028 | 2,283,223 | 448,571 | 2.3 |

원문 공개 표/초록에서 확인한 값이며 검색 중 출판사 재접근은 HTTP 429로 제한되었다. 논문의 세부 성능 수치, 학습 원자료의 공개 다운로드 및 오염 사건 ID 연결은 not found. ML은 결함 종류·위치·공정 등과 제품 결과를 연결할 수 있는 방법의 예이지만, 특성 중요도나 분류 정확도가 특정 입자가 원인이었다는 것을 증명하지 않는다. 특히 검사되지 않은 층과 검출 누락을 고려한다.

### 9.3 시뮬레이터 수율 연결의 제안 정의

기존 F04의 critical-area 및 Poisson 모델을 반복하는 대신, 관측 가능한 단계마다 검증할 계수를 정의한다.

$$
M^{dep}_{w\ell b}=A_{w\ell}\int v_{dep,w\ell b}(t) C_{near,w\ell b}(t)dt,
$$

$$
M^{newdef}_{w\ell b}=p_{def|\mathrm{dep},w\ell b} M^{dep}_{w\ell b},
\quad
\Lambda_{die}=\sum_{\ell,b}K_{\ell b,p}^{die}M^{newdef}_{die,\ell b},
\quad
Y_{\rm random}=\exp(-\Lambda_{die}).
$$

A [m²]는 실제 노출 면적, v_dep [m/s]는 입자 침착 속도, C [particles/m³], M [expected particles 또는 defects], p_def [0,1]은 침착이 신규 검사 결함으로 이어질 조건부 확률, K는 해당 die의 신규 결함이 치명적인 비율이다. M^{newdef}_{die}는 wafer-level 수를 die에 실제 위치/critical area로 배분한 값이다. 단순히 wafer 전체의 killer 수를 Poisson에 넣어 die yield라고 부르면 분모가 틀린다. Poisson 가정은 조건부 독립 치명 결함의 근사이며 군집·체계적 결함·중복 검출에는 별도 모델이 필요하다. 검출 확률과 실제 신규 결함 확률도 분리해야 한다. inline/test kill ratio 정의의 고전 근거(기존 F04 재사용): https://www.nokia.com/bell-labs/publications-and-media/publications/a-mathematical-model-for-defect-impact-based-on-in-line-vs-test-data-correlations/ . PDR 근거 ISO 14644-17: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen . 최근 데이터 및 기술 요구 https://doi.org/10.3390/s25134218 ; https://irds.ieee.org/images/files/pdf/2023/WP_Proactive_Particle_Control_in_Ultrapure_Water_2023.pdf .

따라서 공개 원자료가 없는 현재 단계의 주요 결과는 **입자 크기별 노출 감소(모델값)**와, 검증 이후의 **신규 침착/결함 감소(독립 계측값)**다. 실제 kill ratio 보정 이전의 수율은 검증 전 proxy로만 표시한다. 서로 다른 크기 채널을 가중합하려면 가중치 근거와 단위를 명시하고, 모르는 가중치를 1로 설정하여 물리적 위험 순위라고 단정하지 않는다.

## 10. AMS의 실행 구조: 작은 모델, 별도의 점수, 자동 후보 선택

### 10.1 후보 레버 계약

다음은 제안 사양이다. 후보는 하드코딩된 top 5 설비가 아니라 감지 위치, 현재 작업자·차량 경로, 보호 상태, 계측 불확실성, 실제 조절 가능한 입력을 근거로 생성한다.

| 레버 | 작동 물리/운영 상태 | 검증 측정치 | 시점 및 비용 |
|---|---|---|---|
| 가운 교체·자격 관리 | q_b(a,g,n,f) | Body-box/가운 시험, 크기별 방출률 | 예방; 교체비·작업시간 |
| 작업 순서/속도 제한 | 활동 방출과 이동 경로·wake | 통과당 방출량 및 제품 위치의 시간 적분 | 사전/즉시; 동작시간과 납기 |
| 동선·시간 슬롯·제한구역 | 위치별 사건 발생·중첩 | event/opportunity, 제품 개방과의 겹침 | 예방; 우회/대기 |
| 바닥·차량 청소/유지관리 | 바닥 저장량 F, 휠 마모 방출 | 주행·정지 대조 및 witness | 예방; 청소시간/비용 |
| FFU 국소 제어 | f,k, 전달 경로 | 추적자 회복곡선 및 제품 위치 노출 | 사전/실시간; 에너지·허용풍속/압력 |
| FOUP·퍼지·보류 | 내부 외부 전달, 개방 시각 | 개폐·슬롯별 농도와 신규 침착 | 사전/즉시; 가스·queue time |
| 스필 대응·격리·재자격 | 화학종, 확산 및 잔류 상태 | 물질별 안전 측정·표면 상태·품질 확인 | EHS 제약 필수; downtime·보류 |
| 제품 선별/추가 검사 | 검사·보류·재작업, 물리 오염은 그대로일 수 있음 | 신규 검출 결함 및 false positive | 사건 후; 검사 비용·생산 지연 |

근거: Meng 2024 https://doi.org/10.1016/j.jobe.2024.110829 ; Nooh 2024 https://doi.org/10.1016/j.arth.2023.05.091 ; IEST 2023 https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003 ; Fraunhofer 2025 https://www.db.cleanmanufacturing.fraunhofer.de/en/test/9669 ; Rogak 2022 https://doi.org/10.1111/ina.13110 ; Lee 2024 https://doi.org/10.1109/TSM.2024.3473868 ; IEST 2026 https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018 ; Amato 2025 https://doi.org/10.3390/s25134218 .

### 10.2 79초 물리 실행 예산을 고려한 선별

1. 실제 조절 가능한 레버와 그 제어 시점부터 찾는다. 과거에만 적용할 수 있는 가운 교체/동선 설계는 다음 생산 기회에서의 예방 후보로 분리한다.
2. 구역별 임펄스 모델로 후보의 노출 적분 및 비용을 저렴하게 추정한다. 정확 해를 사용한 축약 계산은 실제 엔진 성능을 측정하기 전까지 속도 개선율을 약속하지 않는다.
3. 예상 효과, 안전·품질 제약, 물리 계수 신뢰구간, 실행 비용 및 지연을 함께 기록한다. 실험으로 후보간 순위의 적중률과 최악의 후회(regret)를 평가한다.
4. 현재 평가 예산(프로젝트 120초)에서 실행 가능한 실제 후보 수를 측정하고, 가능하면 유망한 후보를 전체 엔진에서 검증한다. 축약모델로 점수화한 후보를 전체 엔진에서 평가 완료한 것으로 표시하지 않는다.
5. 동일 외생 사건 기회 및 초기 상태를 재생하되 예방 정책이 사건 발생을 바꿀 수 있으므로 사건 발생 자체를 강제 고정하지 않는다. 목적에 따라 조건부 시험과 전체 정책 시험을 분리한다.
6. 경제 판정 및 안전 판정과 물리 개선을 분리 기록한다. 기존 0/81을 유지하여 이전 판정과 새 판정의 차이를 보여준다.

이것은 TAKT 제안이다. 가속 검증을 위해 위험 표본을 집중시키는 발상은 Feng 2023 https://doi.org/10.1038/s41586-023-05732-2 에서, 대표성과 꼬리 커버리지를 분리하는 발상은 Qian 2026 https://www.nature.com/articles/s41467-026-69675-8 에서 가져왔다. 해당 연구의 ML을 그대로 구현할 필요는 없다.

### 10.3 판정 계약의 제안

- 사전에 고정된 정책, 물리·비용 관측량, 비교 구간, 자연회복 포함, 실제 실행 가능한 레버.
- 물리 주지표: 기준과 개입의 구역/wafer-pass별 크기별 초과노출 또는 검증된 침착·신규 결함의 paired 차이.
- 예방 지표: 예정된 작업 기회 기준 사건율과 노출 합계. 완화 지표: 고정 외생 사건의 조건부 효과.
- 비용: 실제 에너지, 처리량, 추가 검사·대기, 개입 비용; 물리량 개선을 화폐 단위로 바꿀 근거가 없는 경우 다목적 벡터로 남긴다.
- 안전·제품 출하 제약: 사전 선언하고 위반 후보를 제외한다. 경제 손실이 있다는 이유로 물리 개선 자체를 부정하지 않는다.
- 상태값: unsupported / not applicable / prevented / mitigated / physically cleared / naturally ended / no demonstrated benefit / economically inadmissible. 하나의 사건에 복수 속성 허용. not applicable은 무조건 성공이 아니다.

전체 정책 비교에서 시드 쌍 i의 개선 D_i=L_i(기준)-L_i(개입)를 저장하고 평균 및 시드 수준 불확실성 구간을 산출한다. 사건 81개를 자동으로 81개 독립 시드로 보지 않는다. 비율은 기준 총합이 양수일 때 1−ΣL_i(개입)/ΣL_i(기준)으로 계산하고, 개별 기준 0인 시드에서 비율을 임의 생성하지 않는다. 결과적으로 단기 사건은 지속시간이 같아도 물리 개선과 경제 적합성을 판정할 수 있다. 방법론의 기반: Qian 2026 https://www.nature.com/articles/s41467-026-69675-8 ; 기존 보고서의 CRN 근거 Kleijnen (1988), Management Science 34(1):65–74, https://doi.org/10.1287/mnsc.34.1.65 .

## 11. 검증 계획 및 아직 없는 근거

우선순위는 데이터에 기반한 축약모델 검증 → 독립 센서/제품 연결 → 정책 검증 순서다. 모든 허용오차는 데이터 열람 전에 용도에 맞게 결정한다.

| 순서 | 독립 시험 / 공개 데이터 | 확인할 항목 | 통과의 의미 |
|---|---|---|---|
| V1 | Lange 2026, 공개 txt 및 노트북 https://doi.org/10.14279/depositonce-23030 | 0.22–0.44 m/s의 장애물 후류 지연·감쇠 예측, 풍속/위치 홀드아웃 | 국부 전달·감쇠 모델 검증(해당 장치 조건) |
| V2 | Rogak 2022 데이터 https://doi.org/10.5683/SP3/Y5NKNT ; CDC/NIOSH https://stacks.cdc.gov/view/cdc/222927 | 위치별 순간 응답과 복합 개입 방향 | 방 규모 모델 구조 및 적분 검증; 팹 계수는 아님 |
| V3 | 제약 Body-box https://doi.org/10.1016/j.jobe.2024.110829 + 자체 팹 조건 시험 | 가운/세탁/동작/개인차와 배경 | 자체 q_b 교정 및 별도 조건 검증 |
| V4 | 실제 차량 시험, ISO 14644-14:2026 https://www.iso.org/standard/91615.html | 장비 적합성, 별도의 총 방출수/통과 및 바닥 재비산 | 실제 장비의 시험 조건별 계수 |
| V5 | FOUP MRV 원리 https://doi.org/10.1109/TSM.2024.3473868 + monitor wafer | 전달, 차폐, 내부 발생 및 침착 | 웨이퍼 위치별 물리 경로 |
| V6 | 제품 결함과 검사/전기 결과, Amato 등 https://doi.org/10.3390/s25134218 | 층·제품·size·검출률·die별 독립 예측 | 수율 모델의 용도별 검증 |
| V7 | 기존 주입 사건과 새로운 시드, 자연발생 분포 별도 | 정책에 따른 효과·지연·비용 및 오탐 | 기존 resolved와 새로운 위험 지표 병행 비교 |

공개 자료 검색 결과의 미확인 항목:

| 항목 | 상태 / 조치 |
|---|---|
| 팹 OHT/AMHS 자체의 크기별 particles/vehicle/s 또는 particles/pass | not found; AMR의 ISO 적합성은 발견했지만 총 방출수 아님 |
| 차량 속도·하중·휠 노화별 실측 방출 곡선 | not found; 별도 챔버와 국소 계측 |
| 팹 보행의 보편적인 m/s 제한과 효과율 | not found; 해당 현장 동선·작업 안전·입자 실측 필요 |
| 모든 팹에 통용되는 restricted-zone 감소율 | not found; 문 열림/교통에 대한 수술실 근거는 이전 가설만 |
| 팹 화학 스필 대응 시간과 실제 wafer 피해 함수 | not found; 물질별 EHS 및 공정 품질 모델 별도 |
| FOUP의 보편적 size-dependent 차폐율 및 최신 MRV 연구의 직접 결함 감소율 | not found; 유동과 제품 결과를 독립 검증 |
| 프로젝트의 제품/층별 kill ratio 및 임계면적 | not found; 실제 wafer/SEM/test 결합 데이터 필요 |
| IEST 최신 RP 전문 세부 수치 및 ISO 모든 전문 조항 | 공개 범위 외 not found; 공식 소개·확인한 발췌만 사용 |
| 2026 Lange 데이터에 적합한 TAKT의 최종 계수 | not found; 데이터 위치 확인, 아직 다운로드/회귀/검증 안 함 |
| 79초 후보 실행을 축약하는 실제 시간 감소와 순위 적중률 | not found; 이번 조사에서 코드 변경이나 실험 실행 없음 |

접근 한계: 일부 출판사와 PubMed 재열람이 403/429 또는 보안 확인으로 제한되어 공개 초록·기관 연구 결과와 검색에서 확인 가능한 원문 발췌를 사용했다. Annex 1, IRDS PDF는 텍스트를 열어 읽었지만 요청한 페이지 이미지 조회가 캐시 오류로 실패했다. NASA PDF 표지와 텍스트는 확인했다. IRDS는 본문에 명시된 예시만 쓰고 표의 추출 오류 가능성이 있는 행은 사용하지 않았다. 전 범위의 체계적 문헌고찰이나 모든 2026년 논문의 완전한 수집은 아니다. 명시한 수식의 TAKT 신규 부분은 문헌에서 착안한 제안/수학적 유도이며, 해당 분야에서 보편적으로 채택한 규격 수식이라고 주장하지 않는다.

## 12. 최종 권고: 이웃 분야 관점이 기존 F04에 추가하는 변경

| TAKT에 적용할 변경 | 근거 URL |
|---|---|
| 사람 레버에 가운 형태·세탁 이력·착용 상태와 동작을 추가한다. 인체 방출과 가운 자체 시험을 분리한다. | Meng 2024 https://doi.org/10.1016/j.jobe.2024.110829 ; IEST 2023 https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003 |
| 차량을 주행·정지·리프팅·충전 등 작동 상태별로 시험하고 ISO 적합성 등급을 총방출률로 변환하지 않는다. | Fraunhofer 2025 https://www.db.cleanmanufacturing.fraunhofer.de/en/test/9669 ; ISO 2026 https://www.iso.org/standard/91615.html |
| 바닥 축적량과 재비산을 별도 상태로 도입한다. | Benabed 2022 https://pmc.ncbi.nlm.nih.gov/articles/PMC9015701/ ; Wang 2021 https://doi.org/10.1016/j.jclepro.2021.126488 |
| 예방 정책은 업무 기회 기준 통행율과 제품 노출 합으로 평가한다. | Nooh 2024 https://doi.org/10.1016/j.arth.2023.05.091 ; ISO 2025 https://www.iso.org/standard/88599.html |
| 감쇠율 하나 대신 국부 전달 지연, 초기 포획, 제품 위치 응답을 계측하고 틱 내 노출을 정확 적분한다. | Rogak 2022 https://doi.org/10.1111/ina.13110 ; Lange 2026 https://doi.org/10.14279/depositonce-23030 |
| 센서 표집 체적과 실제 제어 지연을 기록하고 사후 개입 가능량을 계산한다. | EU Annex 1 https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf ; ISO 14644-3 https://www.iso.org/standard/14644-3 |
| FOUP 내부 상태 및 퍼지 포트 제어를 외부 농도와 분리한다. | Lee 2024 https://doi.org/10.1109/TSM.2024.3473868 |
| 스필의 종료, 청소, 자격 재확인, 재가동을 분리한다. | IEST 2026 https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018 ; EU Annex 1 https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf |
| 공정·제품별 오염 예산 및 witness 계측을 도입한다. | NASA GEVS 2021 https://standards.nasa.gov/sites/default/files/standards/GSFC/B/0/gsfc-std-7000b_signature_cycle_04_28_2021_fixed_links.pdf |
| 주입 사건의 조건부 효과와 자연발생 위험률을 분리하고, 모집단 가중과 꼬리 커버리지를 기록한다. | Feng 2023 https://doi.org/10.1038/s41586-023-05732-2 ; Liu & Feng 2024 https://www.nature.com/articles/s41467-024-49194-0 ; Qian 2026 https://www.nature.com/articles/s41467-026-69675-8 |
| 수율 연결은 크기별/층별 신규 결함, die 위치, 검사 검출률을 검증한 뒤 사용한다. | IEEE IRDS 2023 https://irds.ieee.org/images/files/pdf/2023/WP_Proactive_Particle_Control_in_Ultrapure_Water_2023.pdf ; Amato 2025 https://doi.org/10.3390/s25134218 |
