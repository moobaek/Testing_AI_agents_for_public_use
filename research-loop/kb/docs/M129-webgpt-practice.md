---
id: M129-webgpt-practice
question_id: M129
domain: manufacturing-processes
source: webgpt-practice
title: 임시 건조와 본 건조의 경화도 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_DRY_A,SENSOR_PAINT_DRY_B,SENSOR_PAINT_MAIN_DRY 행의 공정 모델·실측 연결 한계
---
# M129 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M129 연구 보고서 — 다구간 오븐 경화: 현장에서 관리하는 경화 창, 제품 열이력 및 품질 시험

- 조사일: 2026-11-29. Deep Research 미사용. 기존 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M129/webgpt.md (blob SHA 4cecfb2cf8027b50f4a8da43721d10c4798f1486)을 GitHub 플러그인으로 먼저 읽었다. 본 문서는 그 조사에서 이미 다룬 확산/자기촉매/유리화 모델과 공개 에폭시 학술 벤치마크를 반복하지 않고, 산업 수용 조건·프로파일링 소프트웨어·제품 기술자료·산업 시험과 실제 제조 사례를 우선한다.
- 대상: 열에 의해 가교되는 도료와 접착제, 금속 기재의 용제형/분체 코팅. 배터리 전극 건조, 열가소성 물리적 융착, UV 경화 등을 동일한 화학 경화로 취급하지 않는다. 이는 우리 시스템의 적용 범위 가정이다.
- 판정: **공급사 경화 창 기반 노출 지수는 즉시 구조 채택 가능; 화학 경화율·잔류용매 예측 및 실제 품질 합격 인증은 재료별 독립 검증 전까지 보류.**
- 구분: [표준] 공개 확인한 규격의 적용 범위/요구사항; [관행] 벤더가 안내하는 현장 운영법(규범 또는 시장 전체 통계가 아님); [실측] 특정 제품·시험에서 공개된 관측; [한계] 적용 범위 또는 해석 불확실; [제안/유도] 우리 엔진용 설계 및 자료로부터의 산술 유도. not found는 이번 조사에서 확인하지 못했음을 뜻한다. 실측하지 않은 숫자는 예시 또는 산출값으로 명시한다.

## 0. 현장 관점의 결론

현장에서는 제품 열이력과 공급사 시간-온도 경화 조건의 비교가 먼저다. 온도 기록기와 Cure Index를 통해 작업물 각 위치의 노출 적절성을 확인하고, 제품별 품질 시험 및 공정 창으로 결과를 해석한다. 이는 열분석에서 얻은 반응 전환율과 다른 개념이다. DeFelsko의 제품 설명, Fluke Datapaq의 현장 지침과 QUALICOAT 2024 §3.7.2가 직접 근거다. https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; https://www-test.flukeprocessinstruments.com/en/node/40441 ; https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf

| 모형 계층 | 현장 사용 목적 | 엔진 출력 | 채택 판단 및 출처 |
|---|---|---|---|
| P0 제품 열이력 + 공급사 창 | 오븐 프로파일 점검, 미달 및 과다 노출 확인 | 위치별 시간-온도 충족률, 최소/최대 창, 예외 | 구조 채택. https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl |
| P1 용매 제거 | 용매 포획·건조 부족, 배기와 건조 시간의 영향 | 잔류 휘발물 질량, 증발량, 계측 불확도 | 실측 교정 후. https://dam-cdn.ppg.com/adaptivemedia/rendition?id=be37cfd2fb7e4151382baa43e8db30a8c35d1486 |
| P2 화학 경화 | 공정 개발 및 단계별 경화 진전 예측 | DSC 기준 전환율, 잔류 반응열 | 배합별 검증 후. https://www.tainstruments.com/pdf/literature/Htln97v1.pdf |
| P3 제품 품질 | 규격/고객 요구의 합격 판정 | 문지름·경도·접착·외관 등 별도 관측과 판단 | 시험법/제품 사양 연결 전까지 미인증. https://knowledge.bsigroup.com/products/coil-coated-metals-test-methods-resistance-to-solvents-rubbing-test |

특히 노출 지수 110%는 분자 가교율 110%가 아니다. 전자는 공정 사양 대비 누적 노출 지수이고 후자는 정규화된 반응 진행도다. 공급사 창을 만족하는지, 실제 반응을 얼마나 진행했는지, 제품 검사를 통과했는지는 세 개의 필드로 유지할 것을 권고한다. 근거: https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; https://www.iso.org/standard/88107.html ; https://store.astm.org/standards/d5402

## 1. (a) 공정 경계와 공장 계측

### 1.1 현장 공정 기록을 재료 상태와 분리

[제안] 입구는 혼합/도포 완료 시점 또는 기존 막이 재가열되는 시점이다. 혼합 경과시간, flash-off, 예비 가열, 본 경화, 두 번째 막의 오븐 통과, 냉각과 검사 대기를 시간축에 포함한다. 예비 건조가 기재 전처리 후 수분 제거인지 젖은 도막의 용제 제거인지 구분한다. 각 막은 자체 초기 조성과 열이력을 가지며 구간 변경으로 상태를 초기화하지 않는다. 근거: PPG 제품자료 해설은 단일 막과 다층 막의 건조/경화 시간이 다를 수 있음을 설명한다. https://dam-cdn.ppg.com/adaptivemedia/rendition?id=be37cfd2fb7e4151382baa43e8db30a8c35d1486 ; QUALICOAT §3.6–3.7 https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf

[표준/관행] QUALICOAT 2024 Master Version V01(2023-11-15 승인, 2024-01-01 적용), 건축용 알루미늄 도장 품질 프로그램은 제품 온도와 시간의 공급사 지침 일치 여부를 관리한다. §3.7.2, 3.8, 6.1.5(pp.33–34 및 공정 자체검사 절): 건조와 경화 설비의 구분 또는 결합 설비의 시간·온도 제어, 제품 측정점 3개와 공기 1개를 지원하는 기록기, 기록기 연 2회 이상 점검, 근무조마다 표시 온도 기록, 프로파일 곡선 주 2회 이상을 요구한다. 중합 구간 금속 온도차 20°C 미만은 권장값이다. 적용 범위가 특정 건축용 알루미늄 품질 인증이므로 자동차·배터리 공장에 그대로 강제할 수 없다. 26판 개요가 공식 사이트에 나와 있지만 이번 조사에서 모든 최신 본문 조항을 재확인하지 못했으므로 위 요구는 2024판의 것으로 한정한다. https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf ; https://www.qualicoat.net/main/specifications.html

| 현장 입력 | 측정/저장 방법 | 단위·분모 | 출처 |
|---|---|---|---|
| 제품 온도 | 이동하는 부품의 얇은 부분/두꺼운 부분, 냉점/열점별 열전대; 부착법·채널·위치 사진·기록기 ID 연결 | °C 원자료, K 계산; 채널당 시간 이력 | https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; https://www-test.flukeprocessinstruments.com/en/node/40441 |
| 공기 온도·구간 | 오븐 제어 센서/별도 공기 열전대, 각 구간 설정치와 계측치 구분, 입출구 시간, 복사·순환/배기 설정 | °C, s, 팬 속도 또는 유량, 구간 ID | https://www-test.flukeprocessinstruments.com/en/node/40441 ; https://link.springer.com/article/10.1007/s10098-016-1206-z |
| 체류 시간 | 엔코더와 입출구 센서, 작업물 위치 추적(제안); 정속일 때 L/v, 정지 시간도 포함 | L[m], v[m/s], t[s] | 기구학적 유도; 공정 속도/오븐 체류 사례 https://patents.google.com/patent/US6413648B1/en |
| 배합·화학 | 도료 SKU/색·광택·배치·수지·경화제·촉매/희석제·혼합비·혼합시간·TDS 버전 기록 | 질량 또는 체적 기준 구분 | https://www.axalta.com/content/dam/NA/HQ/Public/Cromax/Documents/TDS/CX-TDS-LE8300S-Eng.pdf ; https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf |
| 두께 | 습막 및 건조막 분리; 건조막 자기식/와전류식 게이지 적용 가능 기재 확인, 위치별 교정판과 측정값 | μm, 필요 시 도포질량 g/m² | https://store.astm.org/d7091-21.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html |
| 품질 | 제품과 동반 시험판의 ID를 연계하고 냉각 후 검사 시각, 용매·종료기준·횟수·외관·접착 저장 | double rub, 범주, J/g, 시간 s | https://knowledge.bsigroup.com/products/coil-coated-metals-test-methods-resistance-to-solvents-rubbing-test ; https://www.iso.org/standard/88107.html |
| 유틸리티 | 가스 유량, 전력계, 배기/재순환 설정, 생산량 및 시동/정지, 시간대별 계량을 분리 저장 | kWh/구간, MJ/구간, kWh/제품 또는 kWh/kg(분모 고정) | https://link.springer.com/article/10.1007/s10098-016-1206-z |

DeFelsko PosiTest OTL의 공개 사양: K형 열전대 채널 6개, 고정 기록 주기 2초, 로거 정확도 ±0.5°C, 분해능 0.1°C, CSV 내보내기 지원. 기록기 사양은 열전대 접점과 제품의 실제 온도 차이까지 포함한 불확도가 아니다. 샘플링 간격은 장비 사양이지 모든 오븐의 요구값도 아니다. 제품 문서의 Specifications 및 Software. https://www.defelsko.com/positest-otl

[제안] 공정 이력에는 공기 온도 T_air와 제품 온도 T_p,j를 혼합하지 않도록 별개 센서 유형을 지정한다. 로거 원래 주기와 실제 경과 시간으로 적분하며, 생산 이벤트 틱이 더 길면 내부 물리 구간을 분할한다. 예를 들어 7초짜리 PMT 유지 시험을 30초 이벤트 한 번으로 표현하면 정보가 소실된다. 7초 dwell 사례는 BASF 특허 Table 2에 실제로 있다. https://patents.google.com/patent/EP1335945B1/en

### 1.2 제조사의 자료가 실제로 얼마나 구체적인가

[관행] 공급사 제품번호별 경화 일정과 성능 검사의 조건을 함께 저장해야 한다. 다음 값들은 개별 문서의 값이지 범용 오븐 운영 창이 아니다.

| 공급사/문서 | 화학·제품 및 입력 조건 | 제품 온도/공정 시간 및 기타 값 | 증거 위치 |
|---|---|---|---|
| AkzoNobel Interpon 600 JL320QF | polyester TGIC, Storm Gray; 권장 DFT 2.5–3.5 mil(63.5–88.9 μm, 환산) | 제품 온도 350°F(176.7°C)에서 20–25 min; 375°F(190.6°C)에서 15–20 min; 400°F(204.4°C)에서 10–15 min | Product Data Sheet p.1. 실험실 성능 시험은 철 인산염 처리 냉연강, DFT 2–3 mil, 375°F 15 min으로 별도 명시. https://msp.images.akzonobel.com/prd/dh/nusitp/documents/NAM-TDS-Interpon-600-JL320QF.pdf |
| Axalta Cromax LE8300S | 3성분 클리어코트; 체적 혼합 3:1:1; 21°C pot life 30 min; DFT 2.0–2.4 mil | 부스 71°C 15 min과 금속 60°C 7 min 목표를 별도로 명시; 강제 건조 전 flash 불필요; IR은 solvent popping 위험으로 비권장 | TDS pp.1,3. https://www.axalta.com/content/dam/NA/HQ/Public/Cromax/Documents/TDS/CX-TDS-LE8300S-Eng.pdf |
| DeFelsko의 익명 TGIC 분체 예시 | 공급사 시간-온도 표를 등록하는 소프트웨어 사용 예 | 149–200°C에서 최소 일정 27–7 min(§2.2에 상세) | 제조사 제품 특정 불가. https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl |
| QUALICOAT 2024 §4.1.1의 TDS 요구 | 건축용 유기 코팅 승인 문서 | 최소 2개 온도에 각각 최소·최대 시간; 문서의 예시는 180°C 12–30 min, 190°C 7–20 min, 200°C 5–15 min | 실제 특정 배합의 데이터가 아닌 문서 예시. https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf |

Axalta 제품에서 dust-free, 취급 가능, 연마 가능, 데칼 부착 가능 시간은 서로 다르다. 공기 건조 시 먼지 부착 방지 상태 5–8분과 조립 가능 7–8시간을 동일 이벤트로 표시하면 안 된다. 이 제품의 물성 표와 공정 경계는 TDS p.3. https://www.axalta.com/content/dam/NA/HQ/Public/Cromax/Documents/TDS/CX-TDS-LE8300S-Eng.pdf

## 2. (b) 현장 표준과 축약 모델

### 2.1 규범과 시험의 역할

| 발행기관, 판/문서 | 이 조사에서 확인한 범위 | 엔진 해석 |
|---|---|---|
| ISO 9117-1:2009(2023 재확인) | 지정 조건에서 단층/다층의 through-dry 여부와 도달 시간 | 취급/건조 시험. 분자 변환율과 별도. https://www.iso.org/standard/52011.html |
| ASTM D1640/D1640M-14(2022) | 온습도 제어 조건의 건조·경화·막 형성 단계 비교. 공개 scope는 매끈한 비흡수성 기재에서의 비교 한계를 명시 | 시험 문서에서 dry/cure 용어를 함께 써도 물리 상태를 통합하지 말 것. https://store.astm.org/d1640_d1640m-14r22.html |
| ASTM E698-23 | DSC 및 Flynn/Wall/Ozawa 방식으로 발열 반응의 전체 동역학 추정 | Arrhenius/general rate law 적용 범위 확인. 억제·동시/연속 반응·상전이 중 반응 등에서 부적합할 수 있고 등온 시험이 맞지 않으면 모델 재검토. https://store.astm.org/standards/e698 |
| ISO 11357-5:2025, ASTM E2160-23 | DSC 기반 반응열·변환율 평가 | 열분석 기반 경화 관측. 보편 제품 합격점 아님. https://www.iso.org/standard/88107.html ; https://store.astm.org/e2160-23.html |
| ASTM E967-18, E968-25 | DSC 온도축 및 열유량 교정 | DSC 정확도에 필요한 서로 다른 교정. 교정 규격 범위를 제품 허용 온도로 쓰지 않는다. https://store.astm.org/standards/e967 ; https://store.astm.org/e0968-25.html |
| EN 13523-11:2019 / BS EN 13523-11 | 코일 코팅 금속의 유기막 용매 문지름 저항 시험 | 지정 용매·시험조건·결과 보존. 화학 진행도 환산 없음. https://knowledge.bsigroup.com/products/coil-coated-metals-test-methods-resistance-to-solvents-rubbing-test |
| ASTM D5402-19(2024) | 화학반응으로 경화하는 유기 코팅의 용매 저항성 | 횟수와 기준은 제품 사양, 시험 하나로 완전경화 단정 금지. https://store.astm.org/standards/d5402 |
| ASTM D7091, ISO 2808 | 도막 두께 측정 | 기재 및 막 조건에 맞춰 방법과 보정 기록. https://store.astm.org/d7091-21.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html |
| ILAC G8:09/2019 | 적합성 진술과 사전 결정 규칙의 선택 | 고객과 규칙·측정 불확도·오판 위험 합의. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |

유료 표준의 전체 절차 및 반복성 수치, 해당 제품에 대한 IEC/SEMI/VDA/VDI/SAE의 직접적 범용 경화 계수 규격은 not found. 관련 규격의 번호만 추정해 삽입하지 않는다.

### 2.2 현장형 모델 P0: Cure Index의 투명한 대안

[관행] Fluke Datapaq의 공급사 문서에서 Arrhenius 기반 노출 합산 지수 및 100 기준을 설명하고, DeFelsko는 공급사 일정의 온도-시간 쌍과 activation temperature를 입력하여 다점 지수를 보고한다. DeFelsko는 최대 12쌍 및 활성화 온도 미입력 시 최저 등록 온도를 사용하는 설정을 설명한다. 각각의 정확한 내부 보간식, clipping, 버전별 구현 또는 라이선스는 not found. 본 보고서는 특정 상용 제품의 복제나 호환을 주장하지 않는다. https://www-test.flukeprocessinstruments.com/en/print/node/40441 ; https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl

[제안/유도] 시간-온도 표의 최소 등온 경화 시간을 t_min(T)[s], 최대 허용 시간을 t_max(T)[s]라 한다. 제품의 위치 j마다 온도 T_j(t)[K]를 직접 읽는다. 표에 의해 검증된 구간에서 다음 누적 노출량을 정의한다.

$$
q_{\min,j}(t)=\int_0^t \frac{d\tau}{t_{\min}(T_j(\tau))},\quad
I_j=100q_{\min,j}.
$$

$$
q_{\max,j}(t)=\int_0^t \frac{d\tau}{t_{\max}(T_j(\tau))}.
$$

q는 무차원, I의 단위는 일정 대비 %. Δt 동안 온도가 사실상 일정하면 q_{n+1}=q_n+Δt/t_min(T_n). 표와 일치하는 한 온도의 유지시간이 정확히 t_min이면 I=100이다. 최소 온도 아래 반응을 0으로 세는 규칙은 공급사가 그런 activation cutoff를 정의하는 경우의 공정 지수 규칙이며 실제 화학 반응이 0이라는 결론이 아니다. 명시된 적용 온도 밖은 out_of_domain으로 반환한다. t_max의 적분은 상한 노출에 관한 별도 대리 변수이며, 서로 다른 온도의 과열 손상이 선형으로 더해진다는 가정은 별도 검증이 필요하다. 공급사가 승인하지 않은 구간에서는 q_max<1이라고 합격시키지 않는다. 근거: https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf

[제안] 표 내부에서 log(t_min)을 1/T에 선형 보간하는 규칙을 검토한다. T_a<T_b, 해당 일정 t_a,t_b이고 x=1/T이면

$$
\ln t_{\min}(T)=\ln t_a+\frac{x-x_a}{x_b-x_a}(\ln t_b-\ln t_a).
$$

시간 단위를 모두 같게 하면 결과의 단위도 같다. 이 식은 일정 반응량에서 Arrhenius 등온 모델을 가정한 보간의 한 형태이며, 공급사 표 자체가 화학 동역학의 실험값이라는 뜻은 아니다. 인접 구간에서만 사용하고 로그 선형 보간과 원래 공급사의 처리 방식이 일치하는지 점검한다. https://store.astm.org/standards/e698 ; https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl

**실무 자료의 기울기를 실제로 계산해 본 결과.** DeFelsko가 공개한 익명 polyester TGIC 일정(단위 min)을 그대로 입력하고 온도만 K로 변환한다. 등반응량이라는 가정에서 다음 겉보기 활성화에너지 E_app를 산출했다.

$$
E_{\rm app}=R\frac{\ln(t_a/t_b)}{1/T_a-1/T_b},\qquad R=8.314462618\ \mathrm{J/(mol\,K)}.
$$

| 제품 온도 °C | 최소 시간 min | 다음 온도까지 E_app, kJ/mol (본 보고서 계산) |
|---:|---:|---:|
| 149 | 27 | 22.16 |
| 160 | 23 | 30.30 |
| 173 | 18 | 47.15 |
| 182 | 14 | 53.96 |
| 193 | 10 | 93.44 |
| 200 | 7 | — |

원래 시간-온도 쌍: https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; 기체상수 https://physics.nist.gov/cgi-bin/cuu/Value?r . [한계] 약 22–93 kJ/mol의 범위는 표에서 유도한 값이지 반응 DSC 실측 활성화에너지가 아니다. 표의 값은 반올림되어 있고 사양상 품질 여유, 선정 기준, 실제 조성, 데이터 분산은 공개되지 않았다. 하나의 상수 E로 모든 점을 정확히 설명할 수 없다는 산술 결과이며, 다중 반응이 입증됐다고 해석하지 않는다.

[제안/산술 테스트] 173°C 4분, 182°C 5분, 193°C 5분의 세 구간, 전후 램프/냉각 기여 무시(가상 입력)라면 I=100(4/18+5/14+5/10)=107.94%. 이 예는 동일 SKU에서 노출 합산의 코드 단위 테스트로만 쓴다. 실제 이력에서의 제품 합격, 가교율, 최대 노출은 not found. 출처는 위 일정표이며 다단 누적 식과 입력 이력은 본 보고서 제안이다.

### 2.3 P1: 건조(휘발 성분 제거)

[확립/유도] 젖은 막 질량 m_w, 건조 고형분 기준 m_d 및 휘발물 질량 m_v를 kg으로 놓는다. 고형분 일정, 외부 물질 유입/반응 부산물/분해 없음이라고 가정하면 m_w=m_d+m_v. 잔류율 s=m_v/m_d [kg/kg dry]; 젖은 막 휘발질량 분율 w=m_v/m_w=s/(1+s). 공급사 자료의 초기 휘발분 w_0에서 s_0=w_0/(1−w_0)를 계산할 수 있다. 복수 성분이 중요한 경우 s_i를 분리한다. 단순 질량감소만으로 각 용매 또는 반응 부산물을 식별할 수 없음을 유의한다. 근거: ASTM D2369 https://store.astm.org/standards/d2369 ; PPG 제품자료 해설 https://dam-cdn.ppg.com/adaptivemedia/rendition?id=be37cfd2fb7e4151382baa43e8db30a8c35d1486

[제안] 운전 구간마다 풍속·배기·제품온도·막두께에 대응하는 유효 속도 k_s[s⁻¹] 및 평형 잔류량 s_eq[kg/kg dry]를 현장 시험으로 동정한다.

$$
\frac{ds}{dt}=-k_s(T,h,u,c_\infty,s,\alpha)(s-s_{\rm eq}),\qquad
s_{n+1}=s_{\rm eq}+(s_n-s_{\rm eq})e^{-k_s\Delta t}.
$$

h[m] 막두께, u[m/s] 표면 기류, c_inf[kg/m³ gas] 벌크 기체의 용매 농도, α 무차원 경화 진행도. 상수 구간에서 후식은 정확해이며 구간 내 크게 변하면 세분화한다. k_s 및 s_eq는 실제 질량 데이터로 교정하되 경화 지수에서 유추하지 않는다. 용제형 막의 결합 증발/경화 원리는 기존 조사에서 사용한 Kiil(2010), Journal of Coatings Technology and Research, https://doi.org/10.1007/s11998-010-9246-5 에 근거한다. PPG의 도막 두께/다층 조건 주의: https://dam-cdn.ppg.com/adaptivemedia/rendition?id=be37cfd2fb7e4151382baa43e8db30a8c35d1486

현장 수치 예: Axalta LE8300S의 ready-to-spray 평균 휘발질량 분율은 60.6%이므로 위 가정 아래 s_0≈0.606/0.394=1.54 kg/kg dry라는 초기화 후보를 얻는다. 이 값은 TDS p.3의 휘발분을 환산한 것이고, 특정 경화 오븐에서 실제 증발하는 용매 전량 혹은 잔류량이 아니다. 반응성 희석제, 반응 생성물, 기재 질량 변화 등을 확인해야 한다. https://www.axalta.com/content/dam/NA/HQ/Public/Cromax/Documents/TDS/CX-TDS-LE8300S-Eng.pdf

[한계] 용제형 클리어의 IR 가열에 대한 제조사 solvent popping 경고는 단순히 온도를 높이면 품질이 항상 좋아진다는 최적화 가정을 반박한다. 막 두께·기류·용매 포획 조건을 바꾼 중량/잔류성분 교정이 없을 경우 k_s의 외삽 금지. 실제 생산용 해당 SKU의 k_s, D, 질량전달계수, 온도/풍속별 측정 범위 및 불확도는 not found. https://www.axalta.com/content/dam/NA/HQ/Public/Cromax/Documents/TDS/CX-TDS-LE8300S-Eng.pdf

### 2.4 P2: 화학적 경화 진전과 열분석

[표준/유도] 같은 미경화 배합 기준 DSC 발열량 H_tot[J/g formulation], 제품에서 채취한 시료의 잔류 발열량 H_res[J/g formulation]으로

$$
\alpha_{\rm DSC}=1-\frac{H_{\rm res}}{H_{\rm tot}}.
$$

엔탈피는 동일 배합/질량 기준 및 적분 규칙으로 맞추며 발열 부호는 양의 크기로 통일한다. 용제 손실 때문에 분모가 달라지면 원래의 비휘발 배합 등 일관된 질량 기준으로 보정한다. 다른 발열/흡열 반응이 겹치면 피크 분리가 필요하다. 근거: https://www.iso.org/standard/88107.html ; https://store.astm.org/e2160-23.html ; https://special-offers-at.netzsch.com/_Resources/Persistent/1/8/2/1/1821726f47df095a26b66db0c431f7556599dc4e/2007-151_Powder%20Coating.pdf

[제안/유도] 단순 n차 반응이 재료 시험과 일치할 경우의 기본식:

$$
k(T)=A\exp[-E/(RT)],\quad \dot\alpha=k(T)(1-\alpha)^n,
\qquad \Theta=\int k(T(t))\,dt.
$$

A[s⁻¹], E[J/mol], T[K], R[J/(mol K)], n 무차원, α∈[0,1], Θ 무차원. n=1이면 α_{j+1}=1−(1−α_j)e^{−ΔΘ}. n≠1일 때 미반응 분율 b=1−α에 대하여 b_{j+1}=[b_j^{1−n}−(1−n)ΔΘ]^{1/(1−n)}. n<1이고 괄호가 0 이하가 되는 경우 해당 이상화에서 b=0 포화로 처리한다. 분리형 속도식의 해일 뿐 유리화·확산제한·자기촉매 반응이나 열분해를 자동 표현하지 않는다. TA Instruments의 분체 DSC 사례 및 ASTM E698 제한에 근거한다. https://www.tainstruments.com/pdf/literature/Htln97v1.pdf ; https://store.astm.org/standards/e698

실제 오븐에서는 측정된 T_p를 입력하고, 온도 예측이 필요한 경우 C_th dT_p/dt=G(T_eq−T_p)+P_abs−L_v m_d(−ds/dt)+m_d H_tot dα/dt 같은 집중 열수지 후보를 사용한다. C_th[J/K], G[W/K], T_eq[K], P_abs[W], L_v[J/kg], m_d[kg], H_tot[J/kg]로 환산한다. G와 T_eq에 이미 포함한 흡수열을 P_abs로 중복하지 않는다. 이 열식은 본 보고서의 축약 설계이고 산업 사례는 오븐 공기, 제품 열이력과 공정 설정을 따로 분석한다. https://link.springer.com/article/10.1007/s10098-016-1206-z

유틸리티는 제품 열과 구별: E_el=∫P_el dt/(3.6×10⁶) [kWh]; E_g=∫q_g H_g dt/(3.6×10⁶) [kWh], P_el[W], q_g[m³/s], H_g[J/m³, 정해진 기준상태·발열량 기준]. 제품당 에너지 E/N에서 N은 동일 기간 오븐 통과 제품수(양품만일 경우 별도 정의), 재통과 및 유휴를 명시한다. 공급 에너지 전체가 제품에 들어간다고 가정하지 않는다. 산업 가스 오븐 실제 개선 사례: https://link.springer.com/article/10.1007/s10098-016-1206-z .

## 3. (c) 공개 계수 및 적용 창: 사양 값과 물리 계수를 분리

### 3.1 TA Instruments의 에폭시 분체 동역학 자료

D. Chaney (1997), “Evaluation of Powder Coatings”, The TA Hotline, Vol.1, p.7, Figures 1–4, TA Instruments 기술 뉴스레터. https://www.tainstruments.com/pdf/literature/Htln97v1.pdf . 본 조사에서는 PDF p.7 스크린샷도 직접 확인했다. 논문 동료심사 결과가 아니라 장비 벤더 실험 사례다.

| 항목 | 공개 값 | 원문 위치/해석 |
|---|---:|---|
| 일정 승온 | 10°C/min | 본문 및 Fig.1 |
| 미경화 Tg onset | 56.75°C | Fig.1 |
| 경화 발열 onset / peak | 96.65°C / 153.42°C | Fig.1 |
| 적분 발열량 | 59.45 J/g | Fig.1 |
| n차 반응차수 n | 0.74 | Fig.2 inset |
| E | 51.6 kJ/mol | Fig.2 inset |
| Log Z | 5.82, Z 단위 1/min | Fig.2 inset; 10진 로그로 해석한다는 가정 |
| 모델 Heat Reaction | 59.2 J/g | Fig.2 inset; Fig.1 실측값과 구별 |
| Std Error | 0.0406 1/sec | Fig.2 inset; 어떤 통계 오차인지 상세 정의 not found |
| 등온 전환율 예측 | 100, 125, 150, 175°C | Fig.2, 모델 계산 곡선 |

표의 출처 모두 https://www.tainstruments.com/pdf/literature/Htln97v1.pdf . [유도] Log Z가 log10(A[min⁻¹])라면 A=10^5.82/60≈1.10×10⁴ s⁻¹. 150°C에서 k≈0.00470 s⁻¹. 이는 해당 Figure 2 모델값의 단위 변환이며 제품 고유의 독립 확인된 상수 범위로 해석하지 않는다. 로그 밑, 제조사 SKU, 촉매량, 시료 질량, 반복 DSC 원자료, 공분산, 별도 실측 등온 검증은 not found. 정확한 숫자 재현을 원하면 장비 계산 설정을 확보해야 한다.

Fig.3의 이중 시료 DSC에서 초기/재가열의 Tg와 잔류 발열 차이를 확인할 수 있다. Fig.4는 다른 polyester 분체의 유변학적 gel 관측(약 190°C)을 보여 준다. 이들 그림을 Fig.1 에폭시의 동일 재료라고 합치지 않는다. 특정 주파수의 G'=G''을 보편 경화 완료 기준으로 쓰지도 않는다. https://www.tainstruments.com/pdf/literature/Htln97v1.pdf

### 3.2 NETZSCH: 열분석에서 실제로 어려운 휘발물 중첩

NETZSCH-Gerätebau GmbH, Application Sheet 151, E 0322(2022 표기), “Powder Coating”, DSC 214 Polyma. https://special-offers-at.netzsch.com/_Resources/Persistent/1/8/2/1/1821726f47df095a26b66db0c431f7556599dc4e/2007-151_Powder%20Coating.pdf

| 항목 | 공개 조건/수치 |
|---|---|
| 시험 구간, 질량 | 25–300°C, 약 10 mg |
| 승온 | 1, 2, 5 K/min |
| 분위기·시료 용기 | 질소 20 mL/min, 고압 도가니 |
| 경화 발열 관측 영역 | 160–250°C |
| 모델 | 1단계 Prout–Tompkins형, 자기촉매; 세 승온곡선의 적합 상관계수 0.998 |
| 예측 | 실온에서 200°C까지 10 K/min 후 등온, 약 47분 시점 경화 완료 예측 |

원문 p.1 Test Conditions 및 DSC graph, p.2 Test Results와 상·하단 그래프. [실측] 저자의 설명은 개방 도가니에서 휘발 성분 방출의 흡열과 경화 발열이 겹쳐 고압 도가니를 사용했다는 것이다. [한계] 고압/질소 조건과 공기 흐름이 있는 실제 코팅 오븐은 같은 환경이 아니다. 0.998은 사용한 곡선에 대한 적합이고 47분은 미사용 실험의 검증 결과가 아닌 예측이다. A,E,n 등의 구체 숫자, 로데이터 CSV, 열유량 교정 불확도, 동일 제품 오븐에서 독립 등온 검증은 not found. PDF 스크린샷은 요청했으나 캐시 오류; 공개 텍스트 및 그림 설명으로 확인한 내용만 기록. https://special-offers-at.netzsch.com/_Resources/Persistent/1/8/2/1/1821726f47df095a26b66db0c431f7556599dc4e/2007-151_Powder%20Coating.pdf

### 3.3 적용 창과 모델 중단 조건

| 상황 | 실무 판단 및 시뮬레이터 조치(제안) | 근거 |
|---|---|---|
| 제품 SKU, 촉매 또는 색/조성 변경 | 경화표/계수를 다른 제품에서 상속하지 않고 qualification 상태 초기화 | 배합 차이를 보여 주는 Valspar 특허 Table 1. https://patents.google.com/patent/US8133557B2/en |
| 부품 두께, 적재 방식, 위치 변경 | 동일 공기 온도라도 제품 프로파일 다시 계측; 가장 차가운 위치의 최소 노출 및 뜨거운 위치의 상한 검토 | https://www-test.flukeprocessinstruments.com/en/node/40441 |
| 다층·두꺼운 젖은 막, IR 가열 | s의 단일 상태/단일 τ 외삽 중지; 필요 시 막 두께 방향의 확산 및 열모델로 전환 | https://dam-cdn.ppg.com/adaptivemedia/rendition?id=be37cfd2fb7e4151382baa43e8db30a8c35d1486 ; https://www.axalta.com/content/dam/NA/HQ/Public/Cromax/Documents/TDS/CX-TDS-LE8300S-Eng.pdf |
| 초기 융착·후기 유리화·여러 반응 | DSC 반응차수 하나를 고집하지 않음; 등온 aging 시험/별도 단계 모델 | https://store.astm.org/standards/e698 |
| 최소 일정만 제공 | 100 초과 지수를 최대 허용치로 취급 금지. 공급사 최대 창 및 외관/물성 시험을 요구 | https://www.qualicoat.net/main/specifications.html ; https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl |
| 상한 초과/열손상 의심 | 반응 진행도와 열손상은 별개 상태; 공급사 승인되지 않은 시간·온도는 판단 보류 | AkzoNobel 개별 최대 시간 표 https://msp.images.akzonobel.com/prd/dh/nusitp/documents/NAM-TDS-Interpon-600-JL320QF.pdf |
| 배합·기재·시험기구 불명 | 다른 재료의 계수를 채워 넣지 않고 unknown/unqualified | https://store.astm.org/standards/e698 ; https://knowledge.bsigroup.com/products/coil-coated-metals-test-methods-resistance-to-solvents-rubbing-test |

범용 활성화에너지/확산계수 범위, 특정 현장 오븐의 독립 열전달계수와 수지별 유리화·열손상 한계는 not found. 위 표에서 공개된 수치는 특정 사례의 동역학 또는 TDS 경화 창이며 서로 다른 배합의 최솟값과 최댓값을 합쳐 공통 라이브러리의 파라미터 허용범위를 만들지 않는다.

## 4. (d) 제품 온도와 품질의 공개 짝, 시험법, 불확도

### 4.1 실제 PMT와 rub 횟수의 공개 산업 특허: 동일 조건에서 배합 효과

Edward Daraskevich, Ronald Lewarchik, Mark Slawikowski, Sebastian Mccann, BASF, EP1335945B1 (2013-06-26 공개 등록), “Coating process applying a low temperature curing composition”, EPO 특허 문서 Table 2. https://patents.google.com/patent/EP1335945B1/en

[실측/특허 주장] Table 2의 공통 PMT 232°C 일부를 추출했다. dwell은 특허 각주에서 PMT에 노출되는 시간으로 정의하며 전체 오븐 체류 시간이라고 단정하지 않는다.

| PMT °C | dwell s | Control MEK double rubs to fail | Ex.1 MEK double rubs to fail |
|---:|---:|---:|---:|
| 232 | 25 | 100 | 135 |
| 232 | 15 | 80 | 123 |
| 232 | 9 | 60 | 115 |
| 232 | 7 | 40 | 92 |

같은 표에 연필 경도, 광택, T-bend도 있어 rub와 기계적 품질이 서로 다른 관측임을 확인할 수 있다. 177°C에서도 Ex.1의 여러 dwell 관측값을 제공한다. Ex.1에는 'Not in accordance with the invention' 각주가 있으므로 이를 특허 청구항 실증으로 오인하지 않는다. 중간 온도 행은 웹 원문에서 20.5°C(400°F)로 불일치하므로 해당 행의 숫자를 보정해 교정에 사용하지 않았다. 원문 Table 2, Table 1 배합 설명 및 각주: https://patents.google.com/patent/EP1335945B1/en . PMT 전체 시계열, 채널별 열전대, 교정·시험 오차, 반복 표본 분산은 not found. 따라서 PMT/dwell→rub의 제한된 경험적 회귀용 후보이지 가교 전환율이나 3단 오븐 전체 열이력의 검증 데이터는 아니다.

### 4.2 동일 PMT에서 배합별 rub 차이 및 재시험 차이

Girish G. Parekh, George K. Bartley III, Greg M. Paulson, Paul E. Fuchs, Daniel E. Rardon, Robert M. O'Brian, Valspar Sourcing Inc., US8133557B2(2012), “Coating composition for metal substrates”, USPTO 특허, Example 9, Tables 1–2. https://patents.google.com/patent/US8133557B2/en

화학 세정/크롬 처리 알루미늄 시험판에 도포하고 건조 도포 질량 약 7.5 mg/in²(약 11.6 g/m², 환산)를 얻었으며 가스식 고풍속 코일 오븐에서 14초, PMT 249°C로 처리 후 공랭했다. Table 1의 동일 열조건 아래 A는 >100 rub, F는 4, B는 11, D는 45였다. Table 2 A 재시험은 35 rub로 표기된다. 출처 Example 9, Tables 1–2: https://patents.google.com/patent/US8133557B2/en

[한계] 위 차이는 SKU/배합과 시험 조건을 모르는 공통 모델이 rub 절대값을 열이력만으로 예측할 수 없다는 직접적인 실무 경고다. A의 재시험 차이를 계측 오차 하나로 귀속할 수 없고, 재시험 배치·상태와 원인이 불명이다. >100은 하한 검열값으로 취급한다. 동일한 열이력이라는 주장도 실제 전체 T(t)가 공개되지 않았으므로 동일 PMT 및 명목 dwell이라는 뜻으로만 쓴다. 온도/문지름 장비 불확도와 반복 분산은 not found. 특허는 기술 공개이며 독립 재현이나 출하 인증이 아니다. https://patents.google.com/patent/US8133557B2/en

### 4.3 현장 사례: 접착 수지의 공정 개선과 비공개 입력 문제

Frederick Pask, Peter Lake, Aidong Yang, Hella Tokos, Jhuma Sadhukhan (2017; online 2016-05-18), “Industrial oven improvement for energy reduction and enhanced process performance”, Clean Technologies and Environmental Policy 19, 215–224. https://doi.org/10.1007/s10098-016-1206-z ; https://link.springer.com/article/10.1007/s10098-016-1206-z

실제 1 MW 가스식 festoon 오븐에 접착 수지를 도포한 웹 제품을 대상으로 한 사례다. 제품에 수직 위치별 4개의 온도 프로브를 배치한 Figure 3, DMA 및 free phenol/CIE-Lch를 비교한 Figure 4가 공개되어 있다. 온도 조건 x와 z에서 tan δ peak까지의 시간은 각각 73분과 40분이다. 연구는 가스 소비 20–30% 감소, 냉각 시간 87.5% 감소 및 연간 202시간 정지시간 절감을 보고했다. 이는 설비 단열·압력·공기유량 등 종합 개선 사례의 성과이지 경화 속도식 하나의 절감 효과가 아니다.

[핵심 한계] Figure 3 및 온도 x,y,z의 실제 수치는 기밀 때문에 삭제되어 있다. 따라서 공개 그래프만으로 A,E 또는 제품 열이력 오차를 검증할 수 없다. DMA에서 얻은 tan δ peak는 이 사례에서 사용한 공정/품질 대리값이다. DSC 전환율과 동일하지 않다. 실제 입력 온도 숫자, 센서 장비/교정 불확도 및 원자료 CSV는 not found. Figure 3–4, Case study / Product understanding, Abstract의 위치는 https://link.springer.com/article/10.1007/s10098-016-1206-z 에서 확인할 수 있다.

### 4.4 문지름 시험이 공급사마다 다른 문제

[표준] EN 13523-11:2019는 코일 코팅의 용매 저항 시험이다. 공개 BSI 설명 및 CEN 규격 공개 일부에 따라 앞뒤 한 쌍을 double rub 하나로 보고 용매·흡수재·판정 기준을 명시한다. https://knowledge.bsigroup.com/products/coil-coated-metals-test-methods-resistance-to-solvents-rubbing-test ; https://cdn.standards.iteh.ai/samples/66244/0500eefb6f43471984ec1f1db0e44712/SIST-EN-13523-11-2019.pdf

[관행] Vitracoat America, VCTM20211, 2021-07-01 개정, “Solvent Rub Testing Powder Coatings for Cure”는 알려진 경화 참조 시편과 비교할 것을 안내하며 분체 배합에 따라 MEK 단독 또는 혼합 용매를 구분한다. PPG Industrial Coatings FAQ도 액상 도료에서 쓰는 MEK가 완전경화 분체에 지나치게 공격적일 수 있음을 설명한다. 이는 같은 rub 횟수를 서로 다른 용매/도료에 통용할 수 없다는 근거다. https://vitracoat.com/wp-content/uploads/2021/08/VCTM20211-Solvent-Rub-Testing-Powder-Coatings-for-Cure.pdf ; https://www.ppg.com/en-US/industrialcoatings/frequently-asked-questions

[표준] QUALICOAT 2024 §2.14(pp.20–21)는 액상 기본 MEK, 분체 기본 xylene(또는 승인 용매)을 구분하며 시험 후 평가 시점을 지정하고 1–4 등급으로 평가한다. 분체에서는 이 시험을 선택적으로 적용하는 조건이 있으므로 인증 세부 절차에 따라야 한다. https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf

[제안] rub 관측 스키마는 method/version, solvent ID/비율, 도막 두께, 종료 기준, 시험 위치, 검사 시각, 시험자/장치, count, censoring, grade, pass/fail로 구성한다. N회의 통과를 failure-at-N으로 저장하지 않는다. 시험법이 정해지지 않은 ‘100 MEK’라는 전사 공통 KPI는 채택하지 않는다. 위 규격 및 벤더 자료가 근거다.

### 4.5 온도 및 열분석 불확도

| 종류 | 공개된 수치 또는 확인 범위 | 사용 시 제한 및 출처 |
|---|---|---|
| DeFelsko OTL | 로거 ±0.5°C; 0.1°C 분해능; 2 s 주기 | 전체 접촉/열전대/설치 오차는 아님. https://www.defelsko.com/positest-otl |
| TA DSC | Figure 2 Std Error 0.0406 1/sec | 동역학 적합의 상세 오차 정의 불명; DSC 온도/열량 교정 불확도로 대체하지 않음. https://www.tainstruments.com/pdf/literature/Htln97v1.pdf |
| NETZSCH DSC | 질량·가열속도·분위기 공개 | 해당 실험 온도/열량 불확도 수치 not found. https://special-offers-at.netzsch.com/_Resources/Persistent/1/8/2/1/1821726f47df095a26b66db0c431f7556599dc4e/2007-151_Powder%20Coating.pdf |
| 특허의 PMT/rub 표 | PMT·dwell·rub의 수치 존재 | 장비 교정, 재현성, 제품 전체 열이력 not found. https://patents.google.com/patent/EP1335945B1/en ; https://patents.google.com/patent/US8133557B2/en |
| 현장 Pask 사례 | 4점 열이력의 그림 존재 | 온도 절대값·계측 불확도 not found. https://link.springer.com/article/10.1007/s10098-016-1206-z |

[유도] Arrhenius 모델에서 온도 불확도의 1차 상대 영향은 ∂ln k/∂T=E/(RT²). 작은 온도 오차 δT[K]에 대해 δk/k≈EδT/(RT²). 위 TA 사례 E=51.6 kJ/mol, 150°C에서 1 K당 약 3.47%의 국소 속도 민감도이다. OTL의 ±0.5°C 로거 사양만을 가정해 이 식에 넣으면 약 ±1.73%의 k 변화 규모이나 서로 다른 장비/시험을 합친 가상 민감도 예제이며 실험 불확도 측정이 아니다. α 오차는 시간 적분·계수 공분산·초기 상태에 의존하므로 이 속도 오차와 같지 않다. 근거: https://www.tainstruments.com/pdf/literature/Htln97v1.pdf ; https://www.defelsko.com/positest-otl

[제안/유도] DSC의 H_res 및 H_tot를 각각 표준불확도 u_r,u_0 [J/g], 공분산 Cov[H_res,H_tot]로 기록하면 1차 전파에서

$$
u_\alpha^2\simeq\frac{u_r^2}{H_{\rm tot}^2}
+\frac{H_{\rm res}^2u_0^2}{H_{\rm tot}^4}
-\frac{2H_{\rm res}}{H_{\rm tot}^3}\operatorname{Cov}(H_{\rm res},H_{\rm tot}).
$$

여기에 시료 질량·채취 차이·기준선/피크 분리의 영향을 관측 모델에 포함한다. 온도·열량 교정은 https://store.astm.org/standards/e967 ; https://store.astm.org/e0968-25.html ; 불확도 전파 원리 https://doi.org/10.59161/JCGM100-2008E . 해당 생산 배합과 장치의 실제 합성 불확도는 not found.

## 5. (e) 독립 검증 계획 — 사양 보간 검증과 물리 검증을 구분

### 5.1 공개 자료로 당장 가능한 것: 일정표 회귀 점검

[제안/실행한 산술] DeFelsko 일정에서 182°C 14 min을 제외하고 인접 173°C 18 min, 193°C 10 min의 두 점만 §2.2 로그 보간식에 넣으면 182°C의 최소 시간이 13.7285 min이다. 실제 표 기재값과 차이는 −0.2715 min, 약 −16.29 s. 182°C에서 해당 예측 시간 동안의 일정 충족 여부가 예측과 다를 수 있으므로 과소 예측의 위험을 기록한다. 출처: https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl

이것은 **사후 공개 표의 한 점 제외 보간 확인**이다. 이미 전체 표를 본 상태이므로 진정한 blind hold-out이나 독립 실험이라 부르지 않는다. 표의 14 min도 실험 원시 응답이 아니라 사양 값이다. 실제 현장 tolerance를 제공받지 못했으므로 통과 판정하지 않았다. 상용 Cure Index 알고리즘과 일치한다는 주장도 하지 않는다.

특허의 PMT/dwell/rub 표는 같은 조성의 한 dwell 조건 전체를 제외하여 단순 경험식의 hold-out 테스트 세트를 만들 후보가 된다. 그러나 전체 열이력이 없고 시험 반복 불확도가 없어 P2 화학 동역학을 검증하지 못한다. 따라서 특허 데이터는 P3의 PMT–dwell 대리모델에 한정하며 공개 표를 읽은 본 조사 결과로 독립 검증 완료 선언을 하지 않는다. https://patents.google.com/patent/EP1335945B1/en

### 5.2 진짜 보류 시험 H-PRACTICE-01: 신규 생산 배치의 다단 노출

[제안] AkzoNobel JL320QF 또는 실제 납품 중인 한 SKU를 고르고, 실제 공급사와 검사 기준을 먼저 합의한다. 아래는 공정 실험 설계안이며 실제 실시나 품질 확인은 not found. 공급사 예시는 https://msp.images.akzonobel.com/prd/dh/nusitp/documents/NAM-TDS-Interpon-600-JL320QF.pdf 에서 가져왔지만 아래 온도 프로그램은 보고서가 제시한 신규 검증 입력이고 승인된 공정 일정이라고 주장하지 않는다.

| 항목 | 동결할 시험 계약 |
|---|---|
| 제품/막 | 같은 SKU와 승인 배합, 기재 재질·질량·치수, 전처리, 막 두께; 신규 배치를 교정 데이터에서 통째로 제외 |
| 시험 프로파일 | 예시 명목 제품 온도 단계: 176.7°C 5 min → 190.6°C 5 min → 204.4°C 5 min → 공랭. 실제 전후 램프·단계 전이·냉각은 2초 또는 적합한 주기의 다점 로거 기록으로 치환하고, 온도 프로파일 파일 전체를 동결. 공급사 지정 경계 밖이면 validation of out-of-domain flag로 분리 |
| P0 예측 | 최소 시간 일정의 각 단계 기여 5/20+5/15+5/10=1.0833(108.33%, 이상적인 plateau만 가정한 산술 목표). 실제 I는 측정 이력을 적분하고 최대 창 및 공급사 승인 여부는 별도 확인 |
| P1 관측/예측 | 용제 있는 실제 제품으로 수행할 때만 구간별 중량 및 잔류용매 mg/g dry, 초기 고형분, 풍속, 용매 농도 측정; 이 분체 사례에서 용매량 자체는 제품 확인 전 not applicable/unknown |
| P2 관측/예측 | 독립 DSC 교정 자료를 먼저 동결한 경우 최종 H_res[J/g], α_DSC[무차원 또는 pp], 단계별 동반시편. 제조사 SKU의 반응열/계수 not found이므로 지금은 수치 예측을 만들지 않는다 |
| P3 관측 | 공급사 승인 solvent rub 방법과 종료 기준, 연필경도/접착/외관 등 실제 제품 계약의 독립 검사. 위치마다 채취하고 결과는 예측 완료 전 분석자에게 비공개 |
| 보류 단위 | 같은 시간 프로그램의 일부 샘플을 학습에 재사용하지 않음. 신규 배치 및 신규 단계 조합 전체를 보류; 추후 다른 적재량/기재 조건 별도 블록 |
| 공개 시점 | 예측 파일 해시, 코드·계수·SKU·TDS·시험법 버전과 판정 규칙을 먼저 고정한 뒤 시험 결과 개봉; 사후 변경은 새 검증으로 분리 |

근거: DeFelsko 다점 제품 프로파일과 일정 비교 https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; ASTM E698의 등온 비교와 제한 https://store.astm.org/standards/e698 ; ILAC의 사전 적합성 결정 규칙 https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ . 이 계약은 출하용 검사가 아니라 모델 검증을 위해 설계한 것이다. 실제 현장에서는 고온 시험·용제 안전 등 적용 설비와 시험기관의 승인 절차가 선행된다.

### 5.3 오차 단위와 허용오차를 결과 전에 결정

[제안] 관측 i의 오차 e_i=ŷ_i−y_i, MAE=Σ|e_i|/N, RMSE=√(Σe_i²/N), bias=Σe_i/N. N은 동일 단위의 독립 검증 시편 또는 사전 정의한 유효 대응쌍의 수. 열이력의 시계열 샘플 수를 독립 생산물 수로 세지 않는다.

| 출력 | 오차 단위 | 허용오차 선택 방법 |
|---|---|---|
| 제품 온도 | K 차, PMT K, 기준 온도 이상 시간 s | 제어 사양의 허용 편차에서 센서·부착·수치오차의 예산을 배정; 실제 요구값 not found |
| 일정 충족 지수 I | percentage points(노출 지수의 절대 차이); 목표 온도 체류시간 s | 공급사의 최소/최대 창과 오븐 운전 변동 여유 내에서 합의; 100±x의 범용 허용값 not found |
| α_DSC, H_res | pp 및 J/g(동일 기준 배합) | 검증된 품질 요구에서 잔류 반응열 한계와 검사 불확도를 결정; 공급사 한계 not found |
| 잔류 용매 | mg/g dry film 또는 mg/m²(별도 분모) | 안전/품질 요구와 분석법 검출 한계 및 재현성을 기준으로 예산을 지정; 수치 not found |
| rub | double rub 수 또는 계약상 pass/fail | 방법이 같고 실제 실패 횟수가 관측된 경우만 연속 오차 계산; 검열 결과는 분리. 허용 차이와 최소 횟수는 제품 계약 |
| 품질 분류 | false-pass 수 / 실제 불합격 수 | 오판 위험을 고객과 사전 합의; 실제 불합격 0이면 비율 undefined. 안전한 모델이라는 뜻은 아님 |

관측과 시험법의 근거: https://www.iso.org/standard/88107.html ; https://knowledge.bsigroup.com/products/coil-coated-metals-test-methods-resistance-to-solvents-rubbing-test ; https://www.defelsko.com/positest-otl ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/

[제안] 보수적인 예로, 오차 절댓값 한계 δ_use와 검증 오차의 확대불확도 U_e가 동일 단위일 때 |e|+U_e≤δ_use를 채택할 수 있다. 이는 guard band에 착안한 모델 검증 규칙이며 ILAC G8이 시뮬레이션에 이 식을 의무화했다는 뜻은 아니다. 예: 사전에 설정한 가상 연구 예산 δ_α=2 pp, U_e=0.8 pp라면 관측 오차 |e|≤1.2 pp일 때만 합격한다. 2 및 0.8 pp는 설명용 숫자이며 제품 사양 또는 실제 교정 결과가 아니다. U_e를 실험에서 확보하지 못하면 not found/미판정으로 둔다. 가교도와 잔류열은 동일 DSC 데이터에서 나온 관측이면 두 독립 검증으로 중복 집계하지 않는다. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://doi.org/10.59161/JCGM100-2008E

## 6. 공통 엔진에 필요한 실제 데이터 계약과 운영 절차

[제안] 기존 조사에서 권고한 T, s, α 상태에 공급사 사양 기반의 노출 지수와 독립 품질 판정 상태를 추가한다. 아래 항목은 프로젝트 구조 제안이다. 입력·보고서·시험법의 근거는 DeFelsko, QUALICOAT 및 ASTM이다. https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf ; https://store.astm.org/standards/e698

| 데이터 묶음 | 필수 필드 |
|---|---|
| product_recipe | SKU, batch_id, supplier, TDS_revision, source_url, resin_type, mix_basis, pot_life, wet/dry thickness, min_schedule, max_schedule, activation rule |
| oven_trace | zone_id, physical time, sensor_id, channel_role=part/air/fixture, attachment_id, calibration_id, raw CSV hash, velocity, stops, fan/exhaust, power |
| state | piece_id, layer_id, t_s, T_part array[K], s_i[kg/kg dry], α, cumulative_min_dose[], cumulative_max_dose[](qualified only) |
| observation | DSC reference lot, H_tot/H_res and mass basis, rub method/version/censoring, grade, inspection time, uncertainty |
| validity | measured/replayed/predicted, in_domain, schedule_matched, chemical_model_qualified, quality_test_status, model version |
| utility | gas/electric/fan consumption, meter interval, throughput denominator, idle/rework allocation policy |

갱신 순서(제안):

~~~text
for piece in moving_or_waiting_workpieces:
    load recipe + layer states
    subdivide physical time at zone boundaries, stops, measured samples
    for subinterval:
        use part temperature trace or separately validated heat model
        integrate supplier dose for each mapped part location
        if beyond supplied/qualified range: flag unknown or out_of_domain
        if solvent model qualified: update mass balance and residual solvent
        if chemical model qualified: integrate cure kinetics
        else: return alpha as unknown, not supplier dose / 100
        accumulate utility from separate equipment ledger
    retain states through subsequent oven exposure and cooling
    report coldest-point minimum dose, hottest-point upper-window check
    do not infer inspected quality from cure dose alone
    save replay snapshot with coefficient and specification version
~~~

현장 실무와 학술 모델 간의 간극은 단순한 정확도 문제가 아니다. 사양 표는 재료 공급사와 고객의 운전 약속을 표현하고, DSC 식은 정의된 시험 배합의 열적 반응 진행을 설명하고, rub/접착/외관 시험은 실제 사용 요구의 일부를 측정한다. 어떤 하나도 나머지 두 가지의 대체물이 아니다. Pask의 제조 사례에서 제품 열이력과 시험을 연결하고도 실제 온도 값이 비공개인 점은 공개 실험만으로 모든 현장 계수를 채울 수 없다는 실무상의 장벽을 보여 준다. https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; https://www.tainstruments.com/pdf/literature/Htln97v1.pdf ; https://link.springer.com/article/10.1007/s10098-016-1206-z

## 7. 조사 한계와 판정

- 기존 M129 원문을 열어 중복 자료를 식별했다. 기존 DSC/확산 물리와 필수 ISO/ASTM 정의는 비교를 위해 일부 사용했으며 새로운 근거의 중심은 DeFelsko, Fluke, QUALICOAT, AkzoNobel, Axalta, Vitracoat, TA, NETZSCH, BASF/Valspar 특허 및 Pask의 산업 사례다.
- TA Hotline p.7의 그림과 계수 표기는 스크린샷으로 확인했다. QUALICOAT 및 일부 TDS/NETZSCH의 PDF 스크린샷은 캐시 오류로 실패하여 공개 텍스트에 한정했다. Fluke 지침은 검색 결과에서 본문 발췌가 확인됐으나 직접 열기에서 캐시 오류가 났으므로 실제 장비 내부 알고리즘 검증으로 사용하지 않았다. 일부 표준은 유료 전문 대신 공개 scope와 설명을 사용했다.
- 제품 전체 시간-온도 원시 CSV와 같은 제품의 DSC 잔류열·잔류용매·rub 결과·계측 불확도가 전부 연결된 신규 공개 데이터: not found. 공개 특허는 PMT/dwell의 제한된 짝, 벤더 DSC는 시험실 시료의 열분석, 현장 사례는 일부 숫자 비공개로 분류했다.
- 동일 용제형 SKU에 대한 독립 k_s/D 계수, TDS 일정의 제품별 안전한 시간 가산 조건, 실제 과경화 손상 계수와 고객 합격 허용오차: not found. 새로운 생산 배치의 hold-out은 실험 계획만 제시했고 실행하지 않았다.
- 최종 판단: P0 도입은 가능하되 공급사 창을 보존하고 출하 판정과 분리한다. P1/P2는 배합별 교정 후 적용하고, P3는 제품 시험과 불확도 및 승인 규칙을 요구한다. 즉 현장 자료가 없을 때 가상의 alpha를 만드는 대신 unknown 상태를 허용한다.

## 8. 이 관점이 우리 시스템에서 바꾸는 것 → 근거 URL

| ID | 변경 권고 | 근거 URL(전체) |
|---|---|---|
| M129-P01 | 공급사 TDS 최소/최대 제품 온도-시간 표를 재료별 버전 관리하고 공기 온도와 구분 | https://msp.images.akzonobel.com/prd/dh/nusitp/documents/NAM-TDS-Interpon-600-JL320QF.pdf ; https://voa.de/sites/default/files/2023-12/QUALICOAT%20Specifications%202024%20-%20MASTER%20VERSION%20-%20V01.pdf |
| M129-P02 | 각 제품 위치의 원시 열이력 CSV를 보관하고 냉점/열점·부착·교정 메타데이터를 기록 | https://www.defelsko.com/positest-otl ; https://www-test.flukeprocessinstruments.com/en/node/40441 |
| M129-P03 | 사양 기반 누적 Cure Index와 화학 α, 상한 노출·실제 품질 상태를 분리 | https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; https://store.astm.org/standards/d5402 |
| M129-P04 | 사양 표로부터 계산한 E_app를 실제 DSC 계수로 쓰지 않고, 공급사 표의 구간 보간만 검증 | https://www.defelsko.com/resources/measuring-cure-index-with-the-positest-otl ; https://store.astm.org/standards/e698 |
| M129-P05 | 용제형 다층 및 IR 가열의 포획 위험을 별도 상태/운전창으로 관리; 수분과 용매 제거 및 가교 구분 | https://www.axalta.com/content/dam/NA/HQ/Public/Cromax/Documents/TDS/CX-TDS-LE8300S-Eng.pdf ; https://dam-cdn.ppg.com/adaptivemedia/rendition?id=be37cfd2fb7e4151382baa43e8db30a8c35d1486 |
| M129-P06 | TA Fig.2 에폭시 분체의 n차 모델을 출처·로그 단위 가정이 있는 연구 예제로 등록, 양산 계수로 승격 금지 | https://www.tainstruments.com/pdf/literature/Htln97v1.pdf ; https://store.astm.org/standards/e698 |
| M129-P07 | DSC에서 휘발 흡열/가교 발열 중첩과 고압 도가니 조건을 기록, 적합과 검증 분리 | https://special-offers-at.netzsch.com/_Resources/Persistent/1/8/2/1/1821726f47df095a26b66db0c431f7556599dc4e/2007-151_Powder%20Coating.pdf |
| M129-P08 | PMT–dwell–rub 특허 표를 부분 관측 벤치마크로 등록하되 전체 T(t)·반응률 검증으로 사용 금지 | https://patents.google.com/patent/EP1335945B1/en ; https://patents.google.com/patent/US8133557B2/en |
| M129-P09 | rub 시험의 용매·기재·검열·실패 기준을 SKU별 기록; 횟수 공통 임계값 금지 | https://knowledge.bsigroup.com/products/coil-coated-metals-test-methods-resistance-to-solvents-rubbing-test ; https://vitracoat.com/wp-content/uploads/2021/08/VCTM20211-Solvent-Rub-Testing-Powder-Coatings-for-Cure.pdf ; https://www.ppg.com/en-US/industrialcoatings/frequently-asked-questions |
| M129-P10 | 실측 제품 열모델과 설비 가스/전력 소비량을 분리; 품질 제약을 먼저 확정한 뒤 에너지 최적화 | https://link.springer.com/article/10.1007/s10098-016-1206-z |
| M129-P11 | DSC 온도/열유량 및 현장 온도 기록기 교정을 분리하고 실제 확대불확도가 없으면 미판정 | https://store.astm.org/standards/e967 ; https://store.astm.org/e0968-25.html ; https://www.defelsko.com/positest-otl |
| M129-P12 | 독립 신규 배치와 열 프로그램 전체를 hold-out으로 묶고 사용 목적·오차 단위·허용치·오판 위험을 먼저 동결 | https://store.astm.org/standards/e698 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://doi.org/10.59161/JCGM100-2008E |
