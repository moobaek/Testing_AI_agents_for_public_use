---
id: M117-webgpt-practice
question_id: M117
domain: manufacturing-processes
source: webgpt-practice
title: 정량 충전의 차단 지연과 충전량 분산
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LIQUID_FILLING 행의 공정 모델·실측 연결 한계
---
# M117 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M117 — 밸브 폐쇄 후 충전 질량 편차: 실제 충전 제어기, 계량 시험, 밸브 벤더 및 양산 사례

조사일: 2026-11-29. 관점: 현장 실무 · 표준 · 벤더. Deep Research 미사용.

## 0. 결론: 물리 모델과 제어기의 보정 모델을 별개로 등록한다

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M117/webgpt.md (열람한 master의 파일 blob 946abe45cfafe730ec8b0d313a785408b969b3c6)는 이미 질량보존, M0(고정 보정), M1(유효시간과 배액), M2(과도 유량), OIML R61, 미세 분주 연구 및 독립 검증 설계를 상세히 다룬다. 본 보고서는 이를 다시 문헌별로 요약하지 않고, 실제 제어기 설정·설비 선택·계량 및 양산 승인에서 추가로 확인된 차이만 중심으로 다룬다.

**핵심 발견:** 상용 충전 제어기는 고정 spill/after-run 보정과 직전 충전들의 결과에 따른 자동 보정을 모두 사용한다. 유량을 반영하는 동적 보정도 상용화되어 있지만, 그것이 밸브 내부의 물리 과도 방정식을 푼다는 뜻은 아니다. 따라서 TAKT에 필요한 것은 물리적인 차단 잔류량 모델과 실제 PLC/충전기의 보정 정책을 직교하게 구성하는 것이다. 제조자 설명: Endress+Hauser RA33, 2025, p.37, https://bdih-download.endress.com/file/539e6ac3cd74f66fca8d9b730946b361/BA00300KEN_0725-00.pdf ; Bürkert Batch Controller, MAN 1000578940 version C, p.31, https://www.burkert.com/en/Media/plm/MAN/MA/ma8922-software-eu-en.pdf?id=MAN0000000000000001000298844ENC .

권고 모델:

$$
\widehat m_{f,i}=m_{c,i}+q_{c,i}t_{\mathrm{eff},i}+D_i,\qquad
y_{\mathrm{cut},i}=m^\star_i-B_i.
$$

첫 식은 제품이 실제로 받는 질량, 둘째 식은 제어기가 읽는 계량값을 이용한 차단 정책이다. $m_{f,i},m_{c,i},D_i,m^\star_i,B_i,y_{\mathrm{cut},i}$ [kg], $q_{c,i}$ [kg/s], $t_{\mathrm{eff},i}$ [s]. $i$는 충전 건 번호. $D_i$는 밸브 통과량 적분에 포함되지 않은 하류/비행 재고의 순방출에서 제품 손실을 뺀 질량이다. $B_i$는 계량 표시 기준의 보정량으로, $q_ct_{\mathrm{eff}}+D$와 반드시 같지는 않다. 식은 본 조사에서 제안하는 구현 계약이며, 벤더가 같은 방정식을 사용한다고 주장하지 않는다. 근거: Mettler Toledo IND360 Fill/Dose User's Guide (30777097, 01, 10/2023), §3.1, §3.4, https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf .

| 판정 대상 | 현장 근거 및 결정 |
|---|---|
| 질량보존 및 계량 분리 | 확립. 제품 질량과 유량계 적산량은 각 측정 경계가 다르다. ISO 4185:1980 https://www.iso.org/standard/9959.html ; NIST SP250-98 https://doi.org/10.6028/NIST.SP.250-98 (기존 조사와 공유하는 핵심 근거). |
| 일정 질량/체적의 선제 차단 | 확인된 상용 실무. RA33 고정 보정, p.37, https://bdih-download.endress.com/file/539e6ac3cd74f66fca8d9b730946b361/BA00300KEN_0725-00.pdf |
| 온라인 학습 보정 | 확인된 상용 실무. Hoffer 214D-1은 직전 3회와 무유량 타임아웃을 사용. https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
| 유량에 따른 보정 변화 | 확인된 제품 기능. Bürkert의 직전 배치+현재 유량 보정. 내부 회귀식과 식별된 계수는 not found. https://www.burkert.com/en/Media/plm/MAN/MA/ma8922-software-eu-en.pdf?id=MAN0000000000000001000298844ENC |
| 모든 밸브와 유체에 통하는 폐쇄시간·배액량 | not found. 장비별 조합으로 교정해야 함. |
| 실제 산업 충전기에서 다중 설정점의 개별 중량, 명령·유량 이력, 배액, 계량 불확도가 모두 공개된 자료 | not found. 부분 자료는 §5에 구분 등록. |
| 공통 엔진의 독립 정확도 승인 | not found / 미실시. 아래 계산 예는 합성 테스트이지 검증 통과가 아니다. |

가정: 최초 구현 대상은 하나의 노즐에서 단일 제품으로 공급하는 액체 충전. 유량 단위는 엔진 내부 kg/s, 시간 s, 질량 kg. 다단 충전, 정량 펌프, 역흡입, 진공 전해액은 어댑터에서 구별한다. 배터리 셀 내부의 함침 품질, 접착제 경화, 도막 두께 균일도, 액체 이송 후의 증발은 순충전 질량과 별개로 모델링한다. 실제 현장에 적용할 제품 질량 규격과 설비 사양이 미제공 상태이므로 본 보고서의 설계 수치는 가정이라고 명시한다. 배터리 충전·함침의 구분은 RWTH Aachen PEM 생산공정 가이드의 Electrolyte Filling 항목 참조: https://www.pem.rwth-aachen.de/global/show_document.asp?id=aaaaaaaaabdqbtk (공개 검색 텍스트, 판본 연도 미확인).

## 1. (a) 설비 경계와 현장 계측 계약

### 1.1 어떤 공급량을 세는가

현장의 세 가지 제어 형태를 분리한다.

| 유형 | 제어기의 관측량 | 최종 품질 계측 | 근거 |
|---|---|---|---|
| 유량계 적산식 배치 | 질량 또는 체적 적산, 펄스/전류 신호 | 제품의 독립 순질량 | Endress+Hauser RA33 Operating Instructions (2025-09-30, V01.03.xx), §7.4, https://bdih-download.endress.com/file/539e6ac3cd74f66fca8d9b730946b361/BA00300KEN_0725-00.pdf |
| 수용부 중량식 | 용기/호퍼 저울의 순중량 | 별도 안정 계량 또는 검증된 기준계량 | Mettler Toledo, 2023, IND360 §3–4, https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf |
| 정량 펌프/피스톤식 | 모터 회전/행정, 시간 또는 계량 피드백 | 제품의 순질량/밀도 환산 체적 | Sartorius, Cubis II Pharma Filling/Mycap CCX application manual, §2.1–2.2, https://shop.sartorius.com/medias/Cubis-II-Pharma-Filling-and-Mycap-CCX-Application.pdf?context=bWFzdGVyfGRvY3VtZW50c3wxNzYzMzg3fGFwcGxpY2F0aW9uL3BkZnxhRE16TDJneU1DODVPRE0zTmpBd01ERTBNelkyfGY5ZDgxZDA0MjVjMzMwOWRkOGI3OTBkYjE0ZGQ4OWJlYjI3YmVlMDcyMDRhZDFiM2IyYjdhNjMwNzRkOTZjMTg (연도 not found; 공개 텍스트 확인). |

실무에서 RA33이 말하는 after-run은 출력 접점 전환 이후 유량계가 더 이상 흐름을 검출하지 않을 때까지의 양이다. IND360의 spill은 공급 종료 신호 지연, 구동부 응답과 수용부까지 아직 떨어지지 않은 재료의 효과를 포함한다. 둘의 경계가 같다고 보면 안 된다. 예컨대 유량계 뒤의 호스에 잔류하는 액체는 유량계가 이미 세었어도 제품에는 아직 도달하지 않았을 수 있다. 출처: RA33 §7.4.1, p.27, https://bdih-download.endress.com/file/539e6ac3cd74f66fca8d9b730946b361/BA00300KEN_0725-00.pdf ; IND360 §3.1.1, https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf .

권고 계측면: 공급 탱크 → 유량계 → 밸브 입구 압력 측정면 → 밸브 시트 → 하류 호스/노즐 → 수용부(제품) → 독립 최종 계량. 폐액 및 되돌림은 별도 경로로 둔다. 제품의 ID와 밸브/헤드 ID를 연결한다. 물리 경계의 보존식은 기존 M117 §2.2와 공유하며, 계량 상태를 별개로 저장하는 것이 이번 실무 관점의 핵심이다.

### 1.2 최소 로그와 실제 측정

| 신호/변수 | 단위 | 현장 시험 및 기록 권고 | 근거 |
|---|---|---|---|
| 유량계 펄스 원시 카운터 $N(t)$, K-factor $K$ | pulse, pulse/m³ | 카운터의 리셋과 마지막 펄스 시각까지 수집. 유량계가 설치된 면을 기록하고 실제 유체로 교정한다. | Hoffer 214D-1 §3.3.1 https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
| 질량유량 $q_m$ / 체적유량 $Q_m$ | kg/s, m³/s | 질량유량 직접 계측과 체적 환산을 구별한다. 필터 전후 값, 표본주기, 영점, 저유량 컷오프 설정도 로그로 남긴다. | Bürkert Batch Controller §10.1.4 https://www.burkert.com/en/Media/plm/MAN/MA/ma8922-software-eu-en.pdf?id=MAN0000000000000001000298844ENC |
| 밀도 $\rho(T,c)$ | kg/m³ | 같은 배치의 액체를 온도 및 조성에 맞춰 별도 밀도계로 측정하거나 검증된 온도-밀도표를 사용. 물의 밀도를 다른 액체에 대입하지 않는다. | Bessemans et al. 2016, JLA 21(5), 693–705, Gravimetric Approach, https://doi.org/10.1177/2211068216632349 |
| $t_{\mathrm{dec}},t_c,t_s$ | s | 각각 PLC 판정, 실제 드라이버 출력, 기계 착좌/유량 감소 기준. 동일 타임베이스에서 디지털 출력, 변위와 유량을 동시 수집한다. 공압 구동이면 솔레노이드/공급압도 계측한다. | Nordson 752V 및 BackPack 설명 https://www.nordson.com/en/products/efd-products/752v-diaphragm-valves ; ISA-75 step response scope https://webstore.ansi.org/standards/isa/ansiisa7525012024 |
| $\Delta p, T$ | Pa, °C 또는 K | 밸브 양쪽 압력(절대압 또는 차압 표시), 탱크 액위, 제품 측 배압, 액체 온도. 진공/배압의 실제 이력 기록. | Bürkert §10.1.3 https://www.burkert.com/en/Media/plm/MAN/MA/ma8922-software-eu-en.pdf?id=MAN0000000000000001000298844ENC ; IEC 60534-2-1 https://webstore.iec.ch/en/publication/2461 |
| 노즐 하류 배액 $D$ 및 반출 시각 $t_r$ | kg, s | 실제 운전 자세로 폐쇄 직후 수집부를 전환하여 제품 도착분·반출 이후 낙하분을 구분 계량. 역흡입시에는 공급측 복귀량과 제품 질량을 따로 측정. 실험법은 본 보고서의 제안이며 산업 표준화된 상세 절차와 불확도 예산은 not found. | Nordson 725HF pull-back 기능 https://www.nordson.com/en/products/efd-products/725hf-high-flow-piston-valves ; Sartorius Cubis II application manual (위 URL) |
| 제품 순질량 $m_f$ | kg | 빈 제품과 충전 후 제품을 동일 ID로 대응. 독립 저울의 안정화/교정, 환경·tare 이력과 측정 시각 기록. | NIST HB133 2026 ch.2 https://www.nist.gov/system/files/documents/2025/12/23/2026_NIST_HB133_Chapter2-20251219.pdf ; OIML R61-2 https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf |
| 품질/제어 설정 | kg, s, enum | 목표, fast/fine 전환, spill, 허용편차, 안정화·완료 시간, 학습 모드 및 과거 표본, 타임아웃, 조그 여부를 보존한다. | IND360 Standard Automation Interface 30578511_04, 06/2022, Modbus register list, https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/manuals/30578511_04_MAN_REF_SAI-Transmitters_EN.pdf |

### 1.3 계량 수식과 검출한계

펄스식 유량계의 기본 환산(초를 시간 단위로 사용):

$$
\Delta V_m=\frac{\Delta N}{K},\quad Q_{m,k}=\frac{\Delta N_k}{K\Delta t_k},\quad
\Delta m_{m,k}=\rho_k\frac{\Delta N_k}{K}.
$$

$V_m$ [m³], $Q_m$ [m³/s], $\Delta t_k$ [s]. $K$가 pulse/L이면 우선 L를 m³로 환산. 밀도 변화가 크면 개별 구간에 적용하며 단일 배치 평균 밀도는 검증 후 사용한다. 펄스 1개의 질량 해상도는 $\rho/K$ [kg]; 정수 카운트 위상에 따라 경계의 한 펄스 미만 분량을 식별할 수 없으므로 원하는 오차 예산과 비교한다. 유량계의 무펄스는 물리적 무유량을 자동 보증하지 않는다. 유량 검출한계, 펄스 간격과 종료 타임아웃을 실험해야 한다. Hoffer 214D-1, §3.2.5 및 §3.3.1, p.15–16: https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf . 해상도 관련 식과 가드는 위 환산식에서 도출한 것이다.

제품의 독립 중량:

$$
m_{\mathrm{ref},i}=W_{\mathrm{full},i}-W_{\mathrm{empty},i}+c_i,\qquad
V_i=m_{\mathrm{ref},i}/\rho_i.
$$

$W,c$ [kg]; $c_i$는 필요한 교정, 부력, 증발 등 부호 있는 보정. 기준계량이 실용 체적을 산출하는 실험에서는 $V=Zm$로 보정할 수도 있다. $Z$ [m³/kg]는 밀도/부력 등 시험조건을 반영하며 제품별 값이다. Thermo Scientific Multidrop Combi, 2009, Rev.1.5, Table 6–7 및 §6: https://tools.thermofisher.com/content/sfs/manuals/D01515~.pdf ; ISO 8655-6:2022 https://www.iso.org/standard/75211.html (피스톤식 체적 계량 장치에 대한 표준, 모든 산업 충전기에 직접 적용되는 표준은 아님).

## 2. (b) 현장 표준 및 모델: 실제 레버를 먼저 구현

### 2.1 표준의 적용 범위와 한계

| 표준/가이드 | 무엇을 제공하는가 | 무엇을 제공하지 않는가 | URL |
|---|---|---|---|
| ISO 4185:1980; ISO 10790:2015 (기존 조사) | 폐관 액체 중량 유량 시험 및 Coriolis 유량·밀도 계측의 지침 | 완성품의 valve tail 보정 상수 | https://www.iso.org/standard/9959.html ; https://www.iso.org/standard/57407.html |
| OIML R61-1/-2:2017 (기존 조사) | 자동 중량 충전기 계량 요구와 시험 | 모든 생산부품의 품질규격, 모든 펌프에 대한 동일 동특성 | https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf ; https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf |
| IEC 60534-2-1:2011 (기존 조사) | 설치 조건의 제어밸브 유량 용량 관계 | 전기 신호 이후 실제 노즐 배액 이력 | https://webstore.iec.ch/en/publication/2461 |
| ANSI/ISA-75.25.01-2024, ISA-TR75.25.02-2024 | 스텝 입력에 대한 조절밸브 응답 시험 및 보고. 부속 구동기까지 포함한 조립체를 본다. | 기술보고서 서문은 on-off 서비스 밸브를 다루지 않음을 명시. 단순 온오프 충전밸브에 이 표준 적합성 주장을 하지 않는다. | https://webstore.ansi.org/standards/isa/ansiisa7525012024 ; https://www.isa.org/getmedia/9d3bacb0-48ee-4770-a116-26ae9ebb7773/TR_752502_preview.pdf |
| ISO 8655-6:2022, edition 2 | 피스톤식 체적장치의 중량 기준 측정, 부속품까지 시스템으로 시험 | 연속 산업 밸브의 시간상수 | https://www.iso.org/standard/75211.html |
| NIST HB133 2026 edition, McGuire, Sefcik, Minnich, Benham, Baucom, Lippa (2025), NIST Handbook | 미국 포장상품 표시 순내용량 적합성 시험. 중량 및 체적 시험 분리 | 모델 예측 정확도 기준, 비포장 배터리 내부 질량 허용차 | https://doi.org/10.6028/NIST.HB.133-2026 ; https://www.nist.gov/pml/owm/nist-handbook-133-current-edition |
| SEMI, VDA, VDI, ASTM, SAE에서 범산업 액체 충전 밸브의 폐쇄 잔류량에 직접 적용되는 공개 계수표 또는 통일된 검증 프로토콜 | not found | not found | 해당 직접 근거 not found |

유료 ISO/IEC/ISA 표준은 공개 범위·공개 서문까지만 확인했다. 조항의 완전한 적합성 심사를 실시하지 않았다. ISA 기술보고서의 on-off 제외 사항은 공개 서문 화면까지 확인했다. 위 표준들은 측정방법을 선정하는 근거이지 계수의 측정 없이 시뮬레이터 정확도를 보증하는 증거가 아니다.

### 2.2 실제 1단/2단 충전기: fast/fine/spill

Mettler Toledo (2023), IND360 §3.1.2.1에 공개된 설명용 설정은 목표 10 kg, spill 0.5 kg, feed 2 kg이다. fast 구간의 종료 7.5 kg, fine 종료 9.5 kg, 잔류 도착 후 목표 10 kg. 이는 매뉴얼의 설명 예시이며 실측 결과 또는 보편적인 5% 잔류비가 아니다. RA33은 유량이 작은 밸브를 시작 및 끝에 두고 큰 밸브를 추가했다가 먼저 닫는 방식을 설명한다. 동시 또는 순차 구동은 설비 옵션에 따라 다르다. 출처: https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf ; https://bdih-download.endress.com/file/539e6ac3cd74f66fca8d9b730946b361/BA00300KEN_0725-00.pdf .

이를 공통 제어식으로 나타내면(본 보고서의 표기):

$$
y_{\mathrm{fastoff}}=m^\star-B-F,\qquad y_{\mathrm{close}}=m^\star-B.
$$

$F$ [kg]는 말기 fine feed에 남기는 계량 기준 질량, $B$ [kg]는 controller spill. $y$ [kg]는 센서가 보고하는 질량이다. 두 단계의 구간 유량 $q_{\rm fast},q_{\rm fine}$ [kg/s]는 독립 측정. 빠른 밸브가 닫혀도 과도 유량이 끝날 때까지 두 밸브의 유량을 합산한다. 이미 작은 밸브가 켜진 병렬 구성에서 $q_{\rm fast}$를 총유량인지 큰 밸브 단독유량인지 명시해야 한다. 본 식의 적용은 2단 구성과 위 설명의 제어 순서에 한정된다.

$F+B>m^\star$이면 fast 단계가 존재하지 않을 수 있으므로 레시피 입력을 검증하고 one-stage 또는 short-fill 정책으로 분기한다. 허용되는 최소 배치 질량은 장비별로 설정하며 보편값 not found.

### 2.3 고정 보정과 학습: 물리 변화와 정책 변화의 분리

현장 제조자 자료의 차이:

| 제조자/자료 | 공개된 기능 | 우리가 채택할 해석 |
|---|---|---|
| Endress+Hauser RA33 (2025), p.37 및 parameter 510009-00, 510010-00 | 초기 실측 또는 수동 설정의 고정 보정, 이전 배치 오차에 따른 자동 보정. 1–30개 레시피 설정 지원. | 레시피 ID별 보정 상태. 노후화 학습과 밸브 노후 물리는 분리. https://bdih-download.endress.com/file/539e6ac3cd74f66fca8d9b730946b361/BA00300KEN_0725-00.pdf |
| Hoffer Flow Controls, 214D-1, §3.2.5 | 최근 3회 평균, 신호 타임아웃이 0보다 커야 함. 불규칙 배압 또는 고착밸브에서 자동보정 주의. | 3회 이력을 가진 제어 정책. 불안정 상태에서 적응 중단/경보. https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
| Mettler Toledo IND360 (2023), §3.4, §5.2.9, Modbus parameters | 자동/수동 학습, 보정 대상 범위와 역사 표본 수 및 민감도 설정. 초기 spill이 불명확할 때 큰 보정으로 시작하여 미충전 상태에서 조정하는 전략. | 학습 warm-up, 이상치 처리, 보정 초기화 이벤트, 허용차 비교를 별도 구현. https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf |
| Bürkert Batch Controller, version C, p.31 | 직전 배치 기반 보정과 현재 유량까지 반영하는 보정 모드가 구별됨. | 고정/이력 M0와 유량 조건부 M1 보정의 산업적 대응. 독점 알고리즘의 정확한 수식 not found. https://www.burkert.com/en/Media/plm/MAN/MA/ma8922-software-eu-en.pdf?id=MAN0000000000000001000298844ENC |

아래 식은 위 제조자 기능을 모사하기 위한 **자체 정책 후보**이며 특정 제조자의 펌웨어 재현이 아니다.

$$
\widetilde R_i=y_{f,i}-y_{c,i},\qquad
B_{i+1}=\frac{1}{n_i}\sum_{j\in\mathcal I_i}\widetilde R_j,\quad n_i=|\mathcal I_i|.
$$

$\widetilde R_i$ [kg]는 같은 계량 경계에서 명령 이후 늘어난 표시량, $\mathcal I_i$는 최근 유효 완료 건의 집합(3회를 선택하면 Hoffer의 공개된 이력 길이를 모사), $y_f,y_c$ [kg]는 각각 종료와 명령 시점의 표시량이다. 새 레시피에 $n_i=0$이면 초기 보정값 $B_0$ 사용. 미완료, 경보, 저울 충격 등 사전 정의한 조건은 학습에서 제외할 수 있으나 품질 평가 건수에서는 삭제하지 않는다.

또 다른 정책은 오차 피드백:

$$
z_i=y_{f,i}-m_i^\star,\qquad
B_{i+1}=\operatorname{clip}_{[B_{\min},B_{\max}]}(B_i+\alpha z_i).
$$

$\alpha$ [-]는 적응 게인, $B_{\min},B_{\max}$ [kg]는 장비별 허용 범위. 과충전 $z_i>0$일 때 보정값을 늘려 다음 충전을 더 일찍 끊는다. 이미 보정된 $z_i$를 실제 잔류량과 혼동하여 $B_{i+1}=z_i$로 설정하면 안 된다. 일정 센서 조건 및 꼬리량, 정확한 차단에서 $z_i=R-B_i$라면 $B_{i+1}-R=(1-\alpha)(B_i-R)$가 된다. 이는 자체 식의 수학적 성질이며 실제 제어기의 비공개 동작을 입증하지 않는다.

유량을 반영하는 후보:

$$
B_i=\beta_0+\beta_1 q_{c,i}^{\rm pred},\qquad
\beta_0\,[\mathrm{kg}],\ \beta_1\,[\mathrm{s}].
$$

$q_{c,i}^{\rm pred}$ [kg/s]는 차단 결정 당시의 예측 말기 유량. 회귀로 얻은 $\beta_1$은 센서/PLC 오차도 포함할 수 있는 **제어 보정 계수**이고 독립 물리 유효시간과 다르다. Bürkert가 유량 연동 옵션을 제공한다는 사실은 이 후보의 필요성을 지지하지만 이 식과 동일하다는 근거는 not found. 출처: 위 제조자 manual.

### 2.4 과도 유량을 계산할 때만 추가하는 물리 상태

기존 M117의 질량수지와 동일한 물리 기반을 유지하되, 설비에서 독립 계측 가능한 방식으로 정의한다.

$$
m_f-m_c=\int_{t_c}^{t_r}q_v(t)dt+D,\qquad
D=H_c-H_r-L.
$$

$q_v$ [kg/s]는 밸브 시트의 부호 있는 유량(제품 수용부 방향이 양), $H_c,H_r$ [kg]는 폐쇄 명령과 반출 순간의 하류·비행 중 질량, $L$ [kg]는 해당 구간에 제품 외부로 유출된 질량과 제품 손실. $t_r$ 이후 제품에 추가 도착하는 경로가 있다면 반출 경계를 다시 정의한다. 이미 제품 도착 유량을 적분한 경우 $D$를 추가하지 않는다. 역흡입은 제어체적 경계에서 부호가 있는 유량 또는 재고·폐액 변화로 처리하며, 기존 제품의 질량을 이유 없이 감소시키지 않는다. 질량수지 근거: https://doi.org/10.6028/NIST.SP.250-98 ; 역흡입이라는 실제 설비 기능의 근거: https://www.nordson.com/en/products/efd-products/725hf-high-flow-piston-valves .

상류 공급 압력과 실제 밸브 개도에 따라 유량을 예측해야 하는 경우, 교정된 유량 지도 $q_{\rm ss}(x,\Delta p,\rho,\mu)$를 우선 사용한다. 비압축 뉴턴액의 정방향 관성 지배 구간에서는 후보식

$$
q_{\rm ss}=C_dA(x)\sqrt{2\rho\max(\Delta p,0)}
$$

을 사용할 수 있다. $C_d$ [-], $A$ [m²], $x$ [-], $\Delta p$ [Pa], $\rho$ [kg/m³], $\mu$ [Pa s]. IEC의 정식 용량식에는 설치·유동 조건에 따른 보정이 추가되므로 이 간단식은 표준 전체를 대체하지 않는다. 출처: https://webstore.iec.ch/en/publication/2461 .

밸브 응답의 현장 시험은 전기 신호에 대한 변위/유량의 스텝 기록이다. 조절밸브에 대한 ANSI/ISA-75.25.01과 Emerson Control Valve Handbook의 응답시간 개념은 참고하되, on-off 밸브는 실제 전체 폐쇄 스텝에서 독립적으로 측정한다. Emerson의 $T_{63}$은 입력 변동에서 출력 변동의 63%에 이르는 시간이며 지연을 포함한다; 폐쇄 완료시간이나 꼬리 적분값과 동일한 사양이 아니다. 출처: https://webstore.ansi.org/standards/isa/ansiisa7525012024 ; Emerson Control Valve Handbook, ch.2 §2.1.3, https://www.emerson.com/is/content/emerson/en/final-control/isolation-valves/documents/control-valve-handbook-en-3661206.pdf .

독립 측정 유량곡선을 정규화하면

$$
r(s)=q_v(t_c+s)/q_c,\qquad
t_{\rm eff}(T)=\int_0^T r(s)\,ds,\qquad
R_v=q_c t_{\rm eff}(T).
$$

$s,T$ [s], $r$ [-], $R_v$ [kg], $q_c>0$. $T=t_r-t_c$를 기준으로 하며 실제 밸브 시트 차단 이후의 누설이 있으면 그대로 포함한다. 고정 지연 $d$와 선형 감소시간 $t_v$를 관측했을 때, $T\ge d+t_v$ 및 무누설 조건에서만 $t_{\rm eff}=d+t_v/2$. 1차 지수 꼬리를 측정으로 채택했다면 $T>d$에서 $t_{\rm eff}=d+\tau(1-e^{-(T-d)/\tau})$. $d,t_v,\tau$ [s]. 이러한 식은 시간적분의 유도이며 표준이 특정 모양을 강제한 것이 아니다. 사전 지정한 검출한계 이하의 장시간 꼬리가 무시 가능함을 독립 확인한다. $q_c=0$인 분주/정지 상태에서는 이 비율식을 사용하지 말고 직접 적분한다.

## 3. (c) 공개 사양의 수치: 물리 계수, 제어 튜닝, 성능 표시를 분리

### 3.1 벤더와 실증에서 새로 찾은 숫자

| 출처·연도 및 위치 | 공개 숫자 | 조건/정의 | 엔진 사용 판정 |
|---|---|---|---|
| Nordson EFD 752V Diaphragm Valves, 공식 제품 페이지(연도 not found) | 조절 행정 0.13–0.64 mm; 외부 솔레노이드 open time 최단 15 ms; BackPack 구동시간 최단 5–6 ms | 접착제·반응성액 등, 밸브에 직접 장착한 솔레노이드 옵션. 폐쇄 유량 적분 시간은 명시되지 않음. | 후보 액추에이터 사양, $t_{\rm eff}$ 직접 대입 불가. https://www.nordson.com/en/products/efd-products/752v-diaphragm-valves |
| Nordson EFD 741V Needle Valve, 공식 제품 페이지 | 외부 솔레노이드 구성 400 cycles/min 초과, 최대 20.7 bar; BackPack 최대 800 cycles/min | 저점도액, 시트가 팁 어댑터에 위치하는 구조. 압력은 장비 사양. | 시트-노즐 거리 및 체류량 분류에 사용. 실제 $D$ 수치 not found. https://www.nordson.com/en/Products/EFD-Products/741V-Needle-Valves |
| Nordson EFD 725HF High Flow Piston Valve, 공식 제품 페이지 | 최대 450 mL/s, 400 cycles/min 초과, 반복 충전 허용차 ±1% 미만이라는 제품 표시 | 고점도 접착제·윤활유·잉크 등, 종료 시 pull-back. 측정 유체·압력 조합, 반복수, ±1%의 통계 정의 및 분모 상세 not found. | 제품 선택 사양이며 계수나 표준편차로 사용 금지. https://www.nordson.com/en/products/efd-products/725hf-high-flow-piston-valves |
| IND360, 2023, §5.2.9 및 §6 Modbus | 조정 표본 수 기본 6, 상한 9; Modbus 조정 주기 1–9, 조정 인자 0.1–0.9(기본 0.5), adjustment range 기본 0.10 kg | 수동 학습의 인터페이스 설정. §5 메뉴에는 표본 최솟값 0도 나타나므로 제품 구현의 0 의미는 추가 확인 필요. | 제어 정책 튜닝 범위; 물리 지연 분포 아님. https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf |
| Hoffer 214D-1, §3.2.5 | 최근 3개 배치, signal timeout >0 | 반복 가능한 overrun. 배압 변화·고착 시 사용 주의. | 정책 이력의 구체 사례. https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
| Thermo Fisher Multidrop Combi+, 공식 사양표 | 표준 카세트 20 µL에서 정확도 ±2%, CV≤1.5%; 100 µL에서 ±1%, CV≤1%. 소형 카세트 2 µL에서 ±10%, CV≤5%; 10 µL에서 ±5%, CV≤3% | 펌프식 실험실 분주기, 카세트별 설정점 사양. 개별 중량 및 완전한 불확도 not found. | 동일 장치에서도 분주 범위별 허용치가 다를 수 있다는 사례. 밸브 모델 검증 자료 아님. https://documents.thermofisher.com/TFS-Assets/LPD/Application-Notes/multidrop-combi-plus-specshet.pdf |
| Tim Polley, HNP Mikrosysteme, 2024 발표자료(파일명 FBF24), p.11 | 30–45 g/20–30 s, 1–5 g/5–10 s; 요구 정확도 ±1.5%; 점도 1.3 mPa·s, 차압 80 mbar, 액체 및 환경 20°C, 10 µm 필터 | DMC+LiPF6 전해액, 글러브박스 진공 환경의 고객 적용. 요구사항 슬라이드이며 실제 측정 오차 원표 없음. | 전해액 어댑터의 후보 실험영역 설계 근거; 달성된 정확도나 일반 범위 아님. https://static1.squarespace.com/static/6411d0c0e400840b5c5ebce2/t/6728c054e884804419111586/1730723927708/FBF24-HNP%2BMikrosysteme%2BGmbH-Tim%2BPolley-11.pdf |

시간 단위 1 ms=0.001 s, 1 bar=100000 Pa. 위 숫자들은 서로 다른 의미를 갖는다. 행정, 최소 open time, actuator speed, cycles/min, 고객 요구 정확도를 하나의 '밸브 폐쇄시간 범위'나 '충전 오차 표준편차'로 합치지 않는다. 동일 장치·유체에서 독립 측정된 $t_{\rm eff},D,C_d$ 범위와 공분산은 **not found**. 기존 보고서의 미세 분주 계수 및 Bürkert 6013은 반복하지 않는다.

### 3.2 운영 범위와 실패 시 처리

| 운영 조건 | 관찰/벤더 근거 | 권고 가드 |
|---|---|---|
| 일정한 말기 유량, 반복 가능한 spill | RA33 고정 보정, Hoffer 반복성 조건 | M0(고정 또는 이력 보정) 승인 후보. 유량 변화와 노즐별 잔차를 사전 허용오차로 검사. https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
| 배압 변화·밸브 고착 | Hoffer의 명시적 주의 | 자동 평균 학습이 물리 이상을 덮지 않게 한다. 고착/누설 알람은 품질 불량과 함께 보존. https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
| 공압 라인 길이, 공장 공급 공압의 변동 | Nordson BackPack 장착 구조가 그러한 영향 감소를 목적으로 함 | 솔레노이드와 실린더 구성마다 응답 분포 분리. 동일 밸브라도 공압 경계 바뀌면 재검증. https://www.nordson.com/en/products/efd-products/backpack-valve-actuator |
| 온도·점도·막힘·설비 마모에 따른 spill 변화 | IND360 §3.4 | 물리 상태/드리프트와 학습 보정치를 별개로 로그화. https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf |
| 첫 충전/라인 비어 있음/매질 변경 | Bürkert 매질 선택 지연 설정은 압력, 관 길이, 직경, 충만 여부 등에 의존 | priming·재고 초기 상태 분기; 정상 양산 보정값 그대로 사용 금지. https://www.burkert.com/en/Media/plm/MAN/MA/ma8922-software-eu-en.pdf?id=MAN0000000000000001000298844ENC |
| 흡입 복귀·실 끌림/고점도액 | 725HF pull-back, Sartorius reverse run | 순유량 및 회수량, 반출 후 드립, 초기 잔류를 구별. 부품 질량이 줄어드는지 실측하지 않은 채 음의 배액을 적용하지 않는다. https://www.nordson.com/en/products/efd-products/725hf-high-flow-piston-valves |
| 진공 충전·액화가스 전해액 | CEC 2023 양산 실증에서 온도와 타이밍, 일별 변동 영향 언급 | 단상 뉴턴액 모델의 외삽 금지. 배압/상태·온도 별도 어댑터. https://www.energy.ca.gov/sites/default/files/2023-10/CEC-500-2023-058.pdf |

정량 가드 제안: 교정 구간의 각 조건에서 독립적으로 얻은 잔류량 $R_j$에 대한 고정 보정 $B$의 최악 평균 오차 $G_0=\max_j|\overline R_j-B|$ [kg]와 반복 산포를 따로 비교한다. 미리 부여한 물리 모델 오차 예산 $T_{\rm tail}$ [kg] 중 계량 불확도와 수치오차를 제외한 범위에서 M0를 승인한다. 이를 넘으면 M1, M1의 잔차가 압력·유량 이력에 의존하면 M2 또는 데이터 기반 유량 지도. 모든 설정점에서 M2가 M0보다 반드시 낫다는 산업 비교 데이터는 not found. 조건별 유효성 판정은 이 보고서의 권고이며 위 표의 제조자 설명이 해당 수학적 임계식을 요구하는 것은 아니다.

## 4. 배터리·코팅·조립 공정에서 실제로 달라지는 것

### 4.1 배터리: 충전과 함침, 고객 요구와 실측 분포

Cyrus Rustomji, James Royer, Jungwoo Lee (2023), South 8 Technologies, California Energy Commission, Final Project Report CEC-500-2023-058, *Production Scale-Up for Next Generation Batteries using Liquefied Gas Electrolytes*, pp.24–25, Fig.17, https://www.energy.ca.gov/sites/default/files/2023-10/CEC-500-2023-058.pdf .

산업 실증이 공개적으로 보여 주는 것은 실제 고객의 목표와 운전 산포가 같지 않다는 점이다. 보고서는 셀 전해액 주입 정확도 고객 요구를 ±1% 질량으로 설명하고, 실제 결과 분포는 대부분 ±3% 이내라고 설명한다. Fig.17(2022년 2–3분기)은 0% 부근에 중심을 두면서 ±10% 바깥에도 관측이 있는 히스토그램이다. 일별 차이와 온도/공급 혼합물 준비 차이를 가능한 원인으로 제시했다. 공개 그림의 정확한 빈별 개수는 픽셀 판독하지 않았고, 개별 목표량, 총 충전 건수의 원표, 밸브 명령과 공급압 시계열 및 저울 불확도는 not found. ±1% 요구를 달성된 개별 충전 허용범위 또는 정규분포의 표준편차로 잘못 등록하지 않는다.

본 사례는 액화가스 전해액이라는 특수 설비에서 얻은 자료이며 일반 액상 전해액의 valve tail 계수로 이전하지 않는다. Tim Polley/HNP의 별도 전해액 사례의 ±1.5%도 다른 고객·유체·운전 조건의 요구사항이다(§3 표의 URL). 두 자료는 제각기 실제 공정의 요구·한계를 확인하는 증거이다.

제품 상태를 두 개의 별도 출력으로 구분하는 권고:

$$
m_{\mathrm{fill}}=m_{\mathrm{cell,after}}-m_{\mathrm{cell,before}},
\qquad w_{\mathrm{wet}}=\frac{V_{\mathrm{wetted\,pore}}}{V_{\mathrm{accessible\,pore}}}.
$$

$m_{\mathrm{fill}}$ [kg], $w_{\mathrm{wet}}$ [-], $V$ [m³]. 두 번째 식은 공통 엔진에서 함침 정도를 나타내기 위한 후보 지표이며 해당 문헌의 직접 계측 공식이 아니다. 충전량이 규격 안에 있어도 함침률이나 전기적 품질을 보장하지 않는다. 구분 근거: RWTH Aachen PEM의 공정 가이드(§Electrolyte Filling), https://www.pem.rwth-aachen.de/global/show_document.asp?id=aaaaaaaaabdqbtk ; Sartorius 배터리 인프로세스 계량 용도 https://www.sartorius.com/en/applications/applied-industries/battery-manufacturing/in-process-control .

### 4.2 접착제·가공유·코팅액

Nordson의 valve selection guide는 액체 종류뿐 아니라 점·선·충전·포팅·분사에 따라 선택 가능한 밸브군을 구분한다. 출처: https://www.nordson.com/en/divisions/efd/resources/valve-selection-guide . 따라서 동일 모델로 제품에 남는 질량은 계산할 수 있어도 면적/형상의 품질은 별개이다. 코팅의 평균 습윤막 두께 후보는 $h_{\rm wet}=m_{\rm retained}/(\rho A_{\rm coated})$ [m]로 두되, 균일막과 알려진 코팅면적 $A_{\rm coated}$ [m²]이라는 가정 아래의 체적-면적 관계일 뿐이다. 미도포·비산·이동 중 흐름 및 경화 후 두께를 보증하지 않는다. 금속가공유·접착제·갭필러의 제품별 밸브 폐쇄 후 중량 변화 계수 및 실제 검증곡선은 not found. 725HF와 752V 자료는 구동/형상 선택 근거이지 검증된 공정 계수표가 아니다.

### 4.3 공급 유틸리티와 레버

시뮬레이터 레버는 공급압/펌프속도, 공압 구동 설정, fine 전환 질량, 보정량, 반출 대기 및 청소/priming으로 구성한다. 제어기 정책과 물리 설비 교체가 다른 비용을 갖게 한다. 시간당 처리량 $N_{\mathrm{good}}/t_{\rm elapsed}$ [개/h, 시간이 h일 때]와 단위 합격품당 원재료 공급량 $m_{\rm supply}/N_{\rm good}$ [kg/개]를 함께 계산할 것을 권고한다. 역흡입 회수분을 공급량에서 뺄지 여부는 순소비량인지 총공급량인지 사전에 정의한다. 공급 유체에 전달된 이상적인 유압 일은 $E_h=\int\Delta p Q\,dt$ [J]이고, 실제 전기 에너지는 독립 전력계 적산 $\int P_e dt$ [J]를 사용한다. $\Delta p$ [Pa], $Q$ [m³/s], $P_e$ [W]. 펌프/공압 효율과 공통 소비량 배분이 미제공이므로 이상 유압 일을 설비 전력으로 부르지 않는다. 현장 레버 구조의 근거는 RA33, IND360 및 Nordson의 위 문헌이며, 식은 에너지·생산 지표의 자체 정의. 대상 공장의 실제 단위 소비량/비용/효율은 not found.

## 5. (d) 공개된 반복 중량 자료: 새 증거의 위치와 한계

### 5.1 다중 설정점의 상용 장비 검증 자료 — 가장 유용한 신규 정량 사례

Laurent Bessemans, Vanessa Jully, Caroline de Raikem, Mathieu Albanese, Nicolas Moniotte, Pascal Silversmet, Dominique Lemoine (2016), *Automated Gravimetric Calibration to Optimize the Accuracy and Precision of TECAN Freedom EVO Liquid Handler*, Journal of Laboratory Automation 21(5), 693–705. https://doi.org/10.1177/2211068216632349 ; 벤더 공개 전문 https://www.tecan.com/hubfs/HubDB/Te-DocDB/pdf/Automated-gravimetric-calibration-of-Freedom-EVO.pdf ; 공개 저장본 https://pmc.ncbi.nlm.nih.gov/articles/PMC5030733/ .

실제 상용 TECAN Freedom EVO 200의 고정 팁과 교정된 시린지에서 여러 액체·분주 범위(3–900 µL)를 시험했다. 액체별 설정 스크리닝 → offset/factor 조정 → 반복 확인으로 진행했다. 동일 설정점에 대한 확인 C는 8채널마다 2개, 총 16개 관측의 확인 단계이다. 개별 16개 측정값과 시험별 밀도·시간 이력의 완전한 파일은 not found. 저울 Sartorius CPA224S(논문 표현상 0.1 mg precision), Anton Paar DMA35 밀도계, 미소량에서의 바람 차단 챔버를 사용했다. 저울의 0.1 mg 표기를 전체 시험의 확장불확도로 읽으면 안 된다. 출처: 위 논문의 Gravimetric Approach 및 Confirmation of Factor and Offset.

Table 4, p.701의 AP(인산알루미늄 보조제) 중 일부 집계 수치. 동일 출처에서 A1은 초기 조정 run, C는 조정 후 confirmation이다. 단위 µL, CV는 %; 원문의 평균 반올림 유지. 모든 개별 측정값을 복원하는 표가 아니다.

| 목표 µL | A1 평균 µL | C 평균 µL | C CV % |
|---:|---:|---:|---:|
| 16 | 16.1 | 15.9 | 2.85 |
| 158 | 155.9 | 157.9 | 0.52 |
| 300 | 295.1 | 300.1 | 0.30 |
| 601 | 600.2 | 601.8 | 0.10 |
| 900 | 898.3 | 899.6 | 0.16 |

출처: https://www.tecan.com/hubfs/HubDB/Te-DocDB/pdf/Automated-gravimetric-calibration-of-Freedom-EVO.pdf , Table 4; https://doi.org/10.1177/2211068216632349 .

Table 2는 액체 분류/체적 하위 범위별 DEV·CV 수용 조건을 미리 정하고, Table 4–5는 조정/확인 결과를 보고한다. 작은 체적에서 일부 CV/DEV 조건을 충족하지 못했다는 점도 보고되어 있다. 본 논문의 confirmation은 조정과 동일 체적에서 새 반복을 취하는 것이므로 **새로운 유량 이력/미관측 설정점을 보류한 검증은 아니다.** 다만 양산에서 레시피별 교정과 확인을 분리하는 좋은 사례이다.

측정 체적을 질량으로 환산하려면 $m_i=\rho_i V_i$가 필요하다. $\rho$ [kg/m³], $V$ [m³]. 이 표만으로 AP의 g 단위 정확도 검증을 수행할 수 없다. Table 4의 DEV는 반올림된 평균으로 재계산하면 원표와 조금 다를 수 있어 본 표는 DEV를 재기재하지 않았다. 동기화된 valve closure 유량과 분리 배액량, raw gravimetric per-fill table 및 계량 불확도: not found. 즉, 상용 분주기 결과의 집계 검증에 한정되며 M117의 물리 꼬리 계수 검증은 아니다.

### 5.2 벤더 매뉴얼의 실제 형식에 가까운 중량 계량 예시

Thermo Fisher Scientific (2009), *Thermo Scientific Multidrop Combi User Manual*, Rev.1.5, Cat. N05616, §6, Table 6–7 p.83, Table 6–8 p.84, https://tools.thermofisher.com/content/sfs/manuals/D01515~.pdf .

이 자료는 water, 22°C에서 소형 튜브 카세트의 10 µL 설정의 계량 예시를 제공한다. 채널별 strip을 tare/gross로 계량하고 10개 well에 각각 5회 분주한 총 중량을 50으로 나눈다. 저울 표시 분해능은 0.1 mg 이상, 권장 0.01 mg; 교정 온도계는 0.5°C 읽기가 가능해야 한다. 물 기준 환산 $Z=1.0033$ µL/mg (22°C, 1013 mbar, Table 6–7). 예를 들어 Table 6–8 A 채널 net 0.5169 g, 환산 체적 약 10.37 µL/shot이고 H 채널 net 0.5250 g, 약 10.53 µL/shot이다. 표 전체 평균 10.41 µL. 표시 반올림 및 원시 계량 자릿수 차이 존재. 자료 성격은 제조자 검증 양식의 예시이며 독립 실증 원자료가 아니다.

$$
\overline m_{\mathrm{shot},j}[\mathrm{mg}]=
1000\frac{m_{\mathrm{gross},j}[\mathrm g]-m_{\mathrm{tare},j}[\mathrm g]}{10\times5}.
$$

$j$는 채널/strip. 8개 strip 값은 8개 채널별 평균으로, 400개 개별 shot의 표준편차를 구할 수 없다. 별도 2/10 µL 또는 20/100 µL의 정밀도 시험은 광도법(Table 6–10 이후)이므로 다중 설정점 중량 반복값으로 오분류하지 않는다. 전체 개별 질량·폐쇄 이력·불확도: not found.

### 5.3 산업 배터리 양산 반복 결과

앞서 §4.1의 CEC 보고서 Fig.17이 공개된 실제 생산 실증의 가장 직접적인 사례이다. 이 자료는 질량오차의 히스토그램이 있어 정상분포 하나만으로 모든 불량을 가정하는 것이 위험할 수 있음을 보여 준다. 정확한 분포 적합을 수행하지 않았으므로 특수 꼬리 분포를 특정하지 않는다. ±1% 고객 목표, 대체로 ±3% 실제 편차, 극단 빈 존재는 보고서의 설명/그림 근거이다. Fig.17의 원자료 위치는 인쇄 p.25; raw table/CSV는 not found. 출처: https://www.energy.ca.gov/sites/default/files/2023-10/CEC-500-2023-058.pdf .

### 5.4 산업 시험에서 쓸 수 있는 독립 계량 SOP

North Carolina DEQ, *Calibration of Mechanical Volumetric Liquid-Dispensing Devices Procedure* (파일명 07302009), https://files.nc.gov/ncdeq/Water%20Quality/Chemistry%20Lab/Certification/Technical%20Assistance%20Documents/CalibrationofMechanicalVolumetricDispensers-07302009-DWQ-LAB-CERT.pdf . 공개 절차는 100 µL 이상 기계식 분주장치의 물 계량에서 최소 5회 반복, 100 µL–10 mL에 0.0001 g 정확도 저울, 10–200 mL에 1 mg 정확도 저울, 0.5°C 단위 교정 온도계를 명시한다. 수치의 적용 범위는 해당 시험 절차이다.

Eppendorf, *Standard Operating Procedure, Manual Pipettes and Dispensers*, §6 p.23, https://www.eppendorf.com/product-media/doc/en/155258_SOP/Eppendorf_Liquid-Handling_SOP_Manual-pipettes-dispensers_Standard-Operating-Procedure.pdf (판본 연도 not found). 장비 공칭 체적 200 µL–10 mL에서 저울 분해능 0.1 mg, 10–1000 mL에서 1 mg을 예시한다. 저울의 분해능은 확장불확도가 아니다. 이러한 SOP를 현장의 물·기준액 교정 벤치에 참고할 수 있지만 전해액/접착제 및 밸브 응답에 그대로 적용하지 않는다.

### 5.5 증거 등급

| 자료 | 다중 설정점 | 중량 기반 | 반복별 원자료 | 불확도 | 밸브 꼬리 검증 적합성 |
|---|---|---|---|---|---|
| Bessemans 2016 Table 4–5, https://doi.org/10.1177/2211068216632349 | 있음 | 있음(밀도 환산 체적) | 집계 평균/CV만 확인 | 계량기 사양 일부, 완전 예산 not found | 상용 분주기의 설정별 결과 참고, 시린지식 |
| Thermo 2009 Table 6–8, https://tools.thermofisher.com/content/sfs/manuals/D01515~.pdf | 중량 예시는 한 설정점 | 있음 | strip 합계, shot별 not found | 저울 요구 사양, 실제 U not found | 계량 파이프라인 시험 양식 |
| CEC 2023 Fig.17, https://www.energy.ca.gov/sites/default/files/2023-10/CEC-500-2023-058.pdf | 설정점별 구분 not found | 질량오차 | 히스토그램, 개별 값 not found | not found | 배터리 양산 산포/이상치 참고 |
| HNP 2024 p.11, §3 URL | 요구 범위 있음 | 질량 목표 | not found | not found | 목표·운전영역 후보, 실측 아님 |
| 산업 밸브 다중 설정점 동기화 raw data | not found | not found | not found | not found | 별도 시험 필요 |

기존 일반 조사의 Kartmann/Bammesberger 자료가 valve tail 자체와 가장 직접적이라는 사실은 유지된다. 이번 조사에서 추가된 자료는 공정 규모·제어 정책·승인 절차의 차이를 메운다. 벤더 자료에서 요구조건과 결과, 반복 정밀도와 정확도, aggregate와 per-fill을 혼동하면 안 된다.

## 6. (e) 현장 승인 절차 및 보류 검증 계약

### 6.1 품질 허용편차와 모델 허용편차를 분리

표시량 규제와 공정 모델 검증은 다른 문제다. 예시로 영국 포장상품 규정(2006 SI 659, reg.4 및 schedule 3)은 평균량, 허용 음의 편차보다 적은 제품의 비율, 허용 음의 편차 2배를 넘는 개별 부족을 구분한다. 500–1000 g 표시 구간의 TNE는 15 g이다. https://www.legislation.gov.uk/uksi/2006/659/body ; https://www.legislation.gov.uk/uksi/2006/659/schedules ; 정부 안내 https://www.gov.uk/weights-measures-and-packaging-the-law/packaged-goods . 이 법적 숫자는 적용되는 포장상품의 사례이며, 전해액 주입이나 산업용 코팅의 기준이 아니다. 또한 TNE는 대칭 ±15 g 제품 허용차나 모델 RMSE 기준이 아니다.

NIST HB133 2026 ch.2는 포장상품 중량 시험을 위한 표본계획과 평균 오차·개별 오차 판정을 제시한다. 출처: https://www.nist.gov/system/files/documents/2025/12/23/2026_NIST_HB133_Chapter2-20251219.pdf . 모델 검증은 해당 목적과 위험에 따른 별도 판정 계약을 정한다. 계측 불확도 의사결정은 JCGM 106:2012의 원칙을 참고: https://www.bipm.org/en/committees/jc/jcgm/publications .

### 6.2 FAT/SAT에 준하는 독립 시험의 제안

공장 승인용 설계 제안(특정 규격 인증을 의미하지 않음):

1. 계측 승인: 실제 액체와 기준액에서 저울 교정, tare, 밀도, 시간 동기화, 유량계 cutoff와 pulse timeout을 확인. 여러 번의 빈 용기 측정과 안정화 확인을 먼저 수행한다.
2. 정상 유량 지도: 공급압×개도/펌프속도×온도 조건별 유량 측정. 밸브 폐쇄 보정에서 역으로 유량을 추정하지 않는다.
3. 폐쇄 반응: 각각의 말기 유량에서 명령부터 시트/노즐 정지까지 동기화하여 $t_{\rm eff}$ 적분. 별도 분리 계량으로 $D$ 추정. 실제 설비 상태(공압, 노즐, 밸브 수명)를 기록한다.
4. 레시피 시험: 저/중/고 목표 질량 및 서로 다른 fine rate 조건을 교차 배치. 냉간/온간, 장시간 대기 이후 및 연속 가동, 다른 날짜와 헤드를 분리. 기존 OIML R61-2의 반복 시험 또는 ISO 8655-6 해당 범위를 참조하되 실제 필요 n은 모델 허용오차와 예상 산포로 사전 결정.
5. 확인 시험: 모델과 정책을 동결하고, 교정되지 않은 설정점 그룹에서 출력 숨김 상태로 예측한다. 정적 물리 예측을 평가하는 팔은 보류 결과로 재학습하지 않는다. 적응형 정책을 평가하는 팔은 실제 운전과 동일하게 이미 완료한 이전 건만 사용할 수 있고 정책의 갱신 전 예측을 기록한다.
6. 실제 성능 및 장비 생산성: 목표/실측 질량, 기준계량 불확도, 사이클 시간, 드립 폐액, 미충전/과충전, 보정 변경, 알람을 모두 기록한다. 조그를 허용하는 경우 첫 차단 후 질량과 조그 후 질량을 분리한다.

근거: Hoffer의 반복 가능성 제한 https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf ; IND360의 조그/학습/안정화 상태 https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf ; Bessemans의 조정-확인 분리 https://doi.org/10.1177/2211068216632349 ; OIML R61-2 https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; ISO 8655-6 https://www.iso.org/standard/75211.html .

### 6.3 재현 가능한 보류 입력 계약 — 상용 제어기 구조를 닮은 합성 사례

현장 제어기와 독립 물리 모델의 분리를 시험할 목적으로 설정한 합성 fixture이다. 실제 저울 데이터가 없는 상태에서 설계한 예이며 산업 관측값으로 인용하면 안 된다. 대상은 물과 유사한 단상 시험액, 한 제품/노즐, 동시 활성 fast/fine 구성, 실제 제품 유량으로 계산 가능한 이상적 무지연 센서(검증 예시의 가정). 본 사례에서만 $D$를 이미 존재하던 하류 재고의 추가 제품 도착량으로 가정한다.

| 입력 항목 | 동결 값(합성, 단위) |
|---|---|
| 교정 조건 A | 말기 유량 100 g/s, 독립 측정으로 가정한 지연 $d=0.040$ s, 선형 유량 감소 $t_v=0.080$ s, $D=2$ g |
| M0 보정 | A에서 $B=100(0.040+0.080/2)+2=10$ g |
| 보류 목표 | 8000 g; 새로운 말기 유량 200 g/s(교정 유량 100과 달라 모델 형태를 검증) |
| fast/fine 전환 | t=0부터 총 1000 g/s로 6 s; 이후 총 200 g/s. 여기서는 전환 과도 생략 가정 |
| 폐쇄 명령 | t=15.95 s. 명령 시 실제 제품 질량 7990 g |
| 폐쇄 이후 | 0.040 s 동안 200 g/s; 다음 0.080 s 동안 선형 감소; 추가 배액 2 g은 16.20 s 이전 전부 제품에 도착 |
| 제품 반출/최종 계량 | 16.20 s / 16.50 s. 반출 이후 배액은 제품 질량에 미포함 |
| 물리 비교 입력 | M0, M1 모두 같은 명령 이력을 사용. M1에 A의 계수만 제공 |
| 관측 출력 | 명령 순간 독립 순질량 $m_c$와 최종 제품 순질량 $m_f$ [g]; 부가적으로 유량 적분 및 배액 회수 질량 |
| 실제 보류 관측값 | not found (측정 미실시) |

계산:

$$
m_c=1000(6)+200(15.95-6)=7990\ {\rm g}.
$$

$$
\widehat m_{f,M0}=7990+10=8000\ {\rm g},
$$

$$
\widehat m_{f,M1}=7990+200(0.040+0.080/2)+2=8008\ {\rm g}.
$$

M0는 설계상 목표에 맞은 것처럼 보이고 M1은 실제 고정 명령에서 과충전 8 g을 예측한다. 이는 같은 명령 이력에 대한 물리 모델 차이이며 관측 오차가 아니다. 별도 제어 비교 팔에서 M1의 보정값 18 g을 쓰면 폐쇄 기준 7982 g, fine 시작 후 $(7982-6000)/200=9.91$ s, 폐쇄 명령 t=15.91 s가 된다. 동일 합성 가정으로 최종 8000 g이 계산된다. 제어기가 정답을 알고 있는 합성 경우이므로 실제 양산 성능 주장 금지.

합성 모델의 수학적 참값을 아는 단위시험과, 위 계약을 그대로 동결한 독립 실험을 분리한다. 실제 데이터 확보 시 유량 200 g/s의 동특성을 A에서 미리 본 것이 아니라면 외삽이라는 태그를 붙인다. A와 별개의 계측 실험에서 유효 물리 구간을 먼저 확인하고, 제품 최종 질량 결과가 들어 있는 파일은 시험 담당자가 보관한다. 이 사례의 제어 구조 근거는 IND360 fast/fine/spill의 매뉴얼 예 https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf 와 RA33의 2단 제어 https://bdih-download.endress.com/file/539e6ac3cd74f66fca8d9b730946b361/BA00300KEN_0725-00.pdf 이며 표의 수치는 별도 합성 가정이다.

### 6.4 평가 지표와 분모

$n$은 한 보류 그룹 내 사전 등록된 전체 평가 충전 건수. $m_i$ [g] 독립 참조 측정, $\widehat m_i$ [g] 동결 모델 예측, $m_i^\star$ [g] 목표. 오차 부호를 명시한다.

$$
e_i=\widehat m_i-m_i,\quad z_i=m_i-m_i^\star,\quad
\mathrm{Bias}=\frac{1}{n}\sum_i e_i,\quad
\mathrm{MAE}=\frac{1}{n}\sum_i|e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_i e_i^2}.
$$

모두 g. 품질 오차율 $100z_i/m_i^\star$ [%], 모델 오차율 $100e_i/m_i^\star$ [%]는 서로 다르다. 양의 목표값에서만 비율을 정의한다. 동일 목표 그룹에서

$$
s_m=\sqrt{\frac{\sum_i(m_i-\bar m)^2}{n-1}},\quad
CV=100s_m/\bar m\ [\%],\quad \bar m=n^{-1}\sum_i m_i.
$$

평균 질량이 0에 가까운 경우 CV 대신 g 산포를 보고한다. $s_m$ [g]는 반복 공정 산포이지 저울 불확도가 아니다. 지표 정의의 실무 근거: Bessemans et al. Table 2 및 Statistical Parameters, https://doi.org/10.1177/2211068216632349 ; NIST HB133 ch.2, https://www.nist.gov/system/files/documents/2025/12/23/2026_NIST_HB133_Chapter2-20251219.pdf . 모델 MAE/RMSE는 자체 평가 지표다.

$LSL_i,USL_i$ [g]를 제품 규격으로 두고 부적합률은 $\frac1n\sum_i \mathbf 1(m_i<LSL_i\ \mathrm{or}\ m_i>USL_i)$로 정의한다. 실제 미분주/미완료는 규칙에 따라 불량 건에 포함하고, 기준계량 자체가 결측이면 별도 결측 분모와 보수적 판정을 명시한다. 물리 꼬리 평가 $e_{{\rm tail},i}=\widehat R_i-(m_{f,i}-m_{c,i})$ [g]는 실제 $m_c$ 관측이 없으면 not found.

### 6.5 결과 보기 전에 정할 합격 기준

합성 예의 공정 책임자가 가상 제품 8000 g에 ±30 g 규격을 정하고, 그 안에서 물리 모델 평균 바이어스 2 g, 단일 예측오차 5 g, 기준계량 확장불확도 1 g 이하를 모델 허용오차 예산으로 선택한다고 가정한다. 이는 실제 법적/벤더 규격이 아닌 사전 등록의 구체 예시다. 값은 공정 위험·실제 규격·계측 능력·레버 결정의 민감도를 검토해 승인받아야 한다.

독립 입력/계수와 기준계량의 불확도를 공분산 포함하여 전파한다.

$$
u_R^2=\boldsymbol J\Sigma\boldsymbol J^\top,\quad
\boldsymbol J=(t_{\rm eff},q_c,1)
$$

$R=q_ct_{\rm eff}+D$ [g], $q_c$ [g/s], $t_{\rm eff}$ [s], $D$ [g], $\Sigma$는 이 세 변수의 단위별 공분산 행렬. 예측의 $m_c$ 항, 유량 샘플링 및 수치오차, 기준계량 불확도도 합친다. $U_e=k u_e$ [g]는 정의한 포함 수준의 확장불확도. 공통 저울 바이어스는 반복수 증가만으로 사라지지 않으므로 평균 검증에도 계량 공분산을 포함한다. 출처: JCGM GUM 및 JCGM106, https://www.bipm.org/en/committees/jc/jcgm/publications .

판정 계약 후보:

- 기준계량 확장불확도 $U_{\rm ref}\le1$ g 및 합격 판단에 필요한 전체 오차 불확도 확보를 계측 선행조건으로 둔다.
- 설정점마다 $|\bar e|+U_{\bar e}\le2$ g, 개별마다 $|e_i|+U_{e,i}\le5$ g이면 본 합성 계약에서 통과. 반대로 $|e_i|-U_{e,i}>5$ g이면 실패. 중간은 판정 유보.
- 실제 목적이 일정 비율 이상의 충전에서 정확도 보장이라면 위 개별 전체 합격 대신 허용 이탈률과 사전 지정한 이항 신뢰한계 및 표본수를 사용한다. 사후 변경 금지.
- M0와 M1은 같은 보류 이력의 관측을 사용하고 비교한다. M1이 오차를 줄였어도 계약 실패면 채택하지 않는다. M0가 충분하면 M2까지 강제하지 않는다.

위 사례에서 실제 $m_i$ 및 불확도가 없으므로 Bias, RMSE, 검증 합격은 모두 **not found**. 합성 M1의 목표 대비 +8 g은 실제 예측 검증 오차가 아니며 이를 근거로 실측 합격/실패를 선언하지 않는다.

## 7. 이산시간 엔진과 현장 제어기 사이의 연결

### 7.1 권장 상태 및 인터페이스

| 상태 소유자 | 권장 필드 |
|---|---|
| 공정 어댑터 | material_id, density_function, viscosity, target_mass, nozzle_id, valve_id, 압력·온도 이력, 제품 위치 및 반출시간 |
| 공통 물리 엔진 | flow_map, valve_response, seat_flow, downstream_inventory, inflight_inventory, product_mass, reject/recovery_mass, 실제 물리 시간 |
| 계량 어댑터 | meter_plane, pulse_counter, K_factor, filter, tare, low_flow_cutoff, timeout, measured_mass, instrument_uncertainty_id |
| PLC/충전 제어기 | fast/fine, current_spill, spill_history, adaptation_mode, gain, recipe_id, hold, settle, jog, cutoff timestamps |
| 검증 레코드 | raw_log_id, calibration_id, heldout_group_id, tolerances, model_version, input_hash, parameter_provenance, applicability_status |

IND360 automation reference의 실제 Modbus 명칭(Target, Spill, Fine Feed, Fast Feed, Stable Time, Complete Time, Self Learning Mode 등)은 제어기 어댑터 명세의 출발점으로 쓰되 내부 필드와 제조자 주소를 직접 결합하지 않는다. 출처: https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/manuals/30578511_04_MAN_REF_SAI-Transmitters_EN.pdf . 본 표는 구현 제안이다.

### 7.2 한 틱 내에 충전이 끝나는 경우

M0는 실제 꼬리량과 정책을 나눈 상태에서 이벤트로 처리할 수 있다. M1은 차단 사건에서 남은 유량의 구간 적분을 계산한다. M2는 사건에 맞춰 짧은 물리 구간 또는 해석 적분을 사용한다. PLC 판정 시각, 밸브 신호, 드립 완료 및 반출을 분리하고, 긴 생산 틱으로 양자화하지 않는다.

선형 구간의 유량 적분은 $\Delta m=(q_a+q_b)\Delta t/2$ [kg]. 일정 평형 유량 $q_\infty$와 1차 응답 $\tau>0$일 때,

$$
q_{k+1}=q_\infty+(q_k-q_\infty)e^{-\Delta t/\tau},
$$
$$
\Delta m_{v,k}=q_\infty\Delta t+(q_k-q_\infty)\tau(1-e^{-\Delta t/\tau}).
$$

$q$ [kg/s], $\Delta t,\tau$ [s]. 전기 신호나 압력 경계가 바뀌는 이벤트에서 구간을 자른다. 두 식은 수학적 유도이며 실측 응답이 선형/1차일 때만 물리 적용 가능하다. 계산 오차의 허용폭이 $T_{\mathrm{clock}}$ [kg]라면 시간 양자화 오차가 $q_{\max}|\delta t|\le T_{\mathrm{clock}}$를 만족하도록 사전 검토한다. 물리 상태와 PLC의 pending signal, 보정 이력, 필터 내부상태, 다음 제품으로 남아 있는 액체, 난수 상태를 체크포인트에 포함한다. 현장 신호 지연과 spill 영향 근거: IND360 §3.1 https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf . 기존 M117의 동일한 적분·상태 설계와 호환된다.

### 7.3 현장 실무와 학술 접근의 차이

| 쟁점 | 상용 실무 관찰 | 시뮬레이터의 선택 |
|---|---|---|
| 예측 vs 보정 | RA33·IND360은 실시간 보정으로 오차 감소를 추구 | 보정값이 정확하다는 이유로 밸브 물리 모델을 검증했다고 간주하지 않음. |
| 상세 물리 vs 단순 튜닝 | Hoffer는 반복 가능한 경우 최근 3회 기반, Bürkert는 현재 유량을 함께 반영하는 모드 제공 | 동일 조건 M0, 설정 변경 M1, 필요시 M2; 적응 정책은 독립 팔. |
| 실험실 시험 vs 양산 | TECAN 조정/확인 데이터는 통제된 계량; CEC는 고객 목표 대비 현장 산포를 공개 | 평균·CV·극단 불량과 설정별 독립 검증을 별도로 등록. |
| 벤더 스펙 vs 계수 | Nordson의 actuation/open time, cycles/min, 반복 허용차는 서로 다른 사양 | 장치 선택에 사용하되 물리 유효시간·배액은 직접 식별. |
| 제품 규정 vs 모델 정확도 | OIML·NIST HB133 등의 용도는 계량/적합성 | 모델 판정 계약은 공정 사용목적에 맞게 별도 사전 결정. |

근거 URL은 각 항목에 대응하는 §2, §3, §5, §6의 원문 URL이며 최종 대응표에도 기재했다. 상용 방식과 학술 방법을 동일 데이터에서 독립 비교하여 어느 쪽이 보편적으로 우수하다고 결론짓는 연구: not found.

## 8. 한계와 채택 판정

- 일반 조사 파일을 GitHub에서 먼저 열람했다. 기존 OIML/ISO/IEC 및 질량수지를 공유 근거로 최소한 반복했고, 주요 신규 출처는 RA33, IND360, Hoffer, Bürkert 8922, Nordson, CEC, TECAN 사례, ISO 8655, NIST HB133, ISA이다.
- 일부 PDF는 본문 검색/열기에서 텍스트와 표를 확보했지만 화면 조회에서 cache miss가 발생했다(RA33, Bürkert, Hoffer, IND360, HNP, CEC, Thermo, SAGE PDF). ISA 기술보고서 공개 서문은 화면으로 확인했다. CEC의 히스토그램 빈 정확한 수치는 독립 판독하지 않았으며, 기존 보고서의 실험 그래프도 재디지타이즈하지 않았다. PMC 및 SAGE 일부 직접 열기는 인증/403/cache miss였으나 TECAN 벤더 공개 전문 및 검색된 원문 표로 보완했다. 따라서 PDF 전체 페이지 및 모든 표를 직접 시각 대조했다는 주장은 하지 않는다.
- 유료 표준 전문, 펌웨어 세부 알고리즘, 벤더 성능의 독립 검증 원자료, 대상 공장의 실제 품질규격 및 계수는 not found 또는 미제공. 제품 설명의 최대·최단·정확도 표시는 그대로 사양으로만 취급했다.
- 조사 범위는 공개 표준·제조자 매뉴얼·현장 실증 및 상용 장비의 실무적 교정 사례다. 자료가 검색되지 않았다는 것은 전 세계에 존재하지 않는다는 뜻이 아니다.
- 장비별 실험, 실제 held-out 검증, 엔진 실행 및 계수 추정은 수행하지 않았다. 가정한 보류 입력/허용한계는 예시로 표시했고 실제 적용에는 책임자의 사전 승인이 필요하다.

최종 권고: **구조 채택 후보 — 질량보존+유량 조건부 꼬리(M1), M0 고정 보정 및 적응형 정책을 비교 기준으로 제공, M2 선택적 승격. 수치 검증 및 양산 품질 승인 — 보류.** 실무적으로 중요한 새 결정은 자동보정·조그·초기 학습·레시피 전환을 물리 계수와 혼합하지 않는 것이다.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 출처

| ID | 변경/권고 | 근거 URL |
|---|---|---|
| P1 | 유량계 적산량, 수용부 저울 표시, 실제 제품 최종 질량을 분리 | https://bdih-download.endress.com/file/539e6ac3cd74f66fca8d9b730946b361/BA00300KEN_0725-00.pdf ; https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf |
| P2 | fast/fine/spill과 고정·적응 보정을 별도 PLC 정책으로 구성 | https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/r5/manuals/filldose/30777097_01_MAN_UG_IND360filldose_EN.pdf ; https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
| P3 | 압력·말기 유량 변화에 따라 M1의 보정 조건을 바꾸고 학습 실패 경보 유지 | https://www.burkert.com/en/Media/plm/MAN/MA/ma8922-software-eu-en.pdf?id=MAN0000000000000001000298844ENC ; https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
| P4 | 밸브 응답 스텝 측정 및 벤더 구동 사양과 실제 유효시간의 분리 | https://webstore.ansi.org/standards/isa/ansiisa7525012024 ; https://www.isa.org/getmedia/9d3bacb0-48ee-4770-a116-26ae9ebb7773/TR_752502_preview.pdf ; https://www.nordson.com/en/products/efd-products/752v-diaphragm-valves |
| P5 | 배액·역흡입·초기 잔류 및 제품 반출 상태를 유지 | https://www.nordson.com/en/products/efd-products/725hf-high-flow-piston-valves ; https://www.burkert.com/en/Media/plm/MAN/MA/ma8922-software-eu-en.pdf?id=MAN0000000000000001000298844ENC |
| P6 | 전해액 공정은 목표와 실제 양산 분포, 충전과 함침을 별도 모델/지표로 분리 | https://www.energy.ca.gov/sites/default/files/2023-10/CEC-500-2023-058.pdf ; https://www.pem.rwth-aachen.de/global/show_document.asp?id=aaaaaaaaabdqbtk |
| P7 | 상용 분주기의 다중 목표 집계 결과와 계량 양식을 참고 벤치마크로 등록; 원자료 없음 명시 | https://doi.org/10.1177/2211068216632349 ; https://www.tecan.com/hubfs/HubDB/Te-DocDB/pdf/Automated-gravimetric-calibration-of-Freedom-EVO.pdf ; https://tools.thermofisher.com/content/sfs/manuals/D01515~.pdf |
| P8 | 독립 저울과 밀도 측정, 설정점별 반복 승인 및 사전 모델 허용오차 계약 | https://www.iso.org/standard/75211.html ; https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; https://doi.org/10.6028/NIST.HB.133-2026 ; https://www.bipm.org/en/committees/jc/jcgm/publications |
| P9 | 제어기 학습 이력·필터·미완료 사건을 공통 엔진 상태 저장 대상에 포함 | https://www.mt.com/dam/product_organizations/industry/Load_Cells/Downloads/Transmitter/ind360/manuals/30578511_04_MAN_REF_SAI-Transmitters_EN.pdf ; https://www.hofferflow.com/wp-content/uploads/manuals/214d-1.pdf |
