---
id: S104-webgpt-practice
question_id: S104
domain: semiconductor-processes
source: webgpt-practice
title: 현상 속도와 패턴 잔막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_DEVELOP 행의 공정 모델·실측 연결 한계
---
# S104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S104 보완 연구 보고서 — 현상 중 포토레지스트 막 두께 손실: 현장 실무·표준·벤더 시각

조사일: 2026-11-29. 대상: TAKT 반도체 전공정 현상(develop) 단위공정과 공통 물리 엔진. 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S104/webgpt.md, 읽은 blob SHA b4c3ce7b6029b699a7c4534db49c4f2254e41350)는 Mack·Dill·APEX-E·DRM 학술 계수와 기초 검증 설계를 이미 다룬다. 본편에서는 그 이론을 재조사하지 않고, 현장 레시피, 현상액 품질·소모 상태, 계측 장비, 표준의 적용 한계, 산업체 공개 시험의 재현성 및 인수 판정에 집중한다. Deep Research 미사용.

## 0. 결론: 물성식부터가 아니라 계측 계약과 재료-레시피 카드부터

[제안] 가장 실용적인 첫 모델은 **제품·액·장비 모드별 노광부/비노광부 용해율 표 + 선택적인 초기 표면 억제 구간 + 액 교체/종료 이벤트**이다. 고정 레시피의 엔드포인트 예측부터 시작한다. 표면 억제 계수를 직접 얻기 전에는 벌크 모델과 구분하여 비활성화한다. 속도를 실측하는 기업 연구와 공정 레시피 공개 사례가 이 설계의 근거다. TOK의 Ogata 등(2002), https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf ; TOK 제품 사례, https://www.tok-pr.com/en/products/photoresist/krf.html ; Clariant 현상액 자료, https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf .

| 질문 | 현장 시각의 결론 | 근거 URL |
|---|---|---|
| (a) 공정 경계 | 현상액 공급-접촉-정지-린스-건조를 분리, 농도·웨이퍼/액 온도·첨가제·액 수명을 기록 | https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf ; https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf |
| (b) 모델 | 초기/벌크 속도를 독립 측정할 수 있는 구조. 업계 시험의 평균/최고 용해율을 동일 계수로 오인하지 않음 | https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf ; https://patents.google.com/patent/US20200392066A1/en |
| (c) 숫자 | 실제 KrF 공급사 레시피: 예를 들어 23°C, NMD-3 2.38%, 60 s. 이 값은 공정 예이지 보편 허용창이 아님 | https://www.tok-pr.com/en/products/photoresist/krf.html |
| (d) 데이터 | 상용 UV5 비노광 잔막 수치표를 찾았고, 기업 연구에서 음성 레지스트의 양쪽 h(t) 그림을 찾음. 동일 양성 DUV 제품의 완전한 쌍과 불확도: not found | https://patents.google.com/patent/US20030099897A1/en ; https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja |
| (e) 합격 | 제품용 공차를 시험 전에 고정하고, 계측 불확도와 허용오차를 분리. 장비 반복정밀도만으로 모델 합격을 선언하지 않음 | https://www.iso.org/standard/17025 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |

근거 등급: [확립] 표준의 공개 범위·명시적 계측 정의 또는 특정 실험에서 확인된 결과. [관행] 제조사 권장 레시피·시설 운영 절차·기업 시험 사례(전 세계 모든 팹의 실제 수행률을 주장하지 않음). [논쟁/한계] 메커니즘 또는 일반화가 확보되지 않은 부분. [제안] TAKT에 적용할 모델·실험·판정 계약이며 표준이 요구하는 수치라고 주장하지 않는다. [not found] 이번 조사에서 확인하지 못한 증거로, 존재하지 않는다는 의미는 아니다.

가정: 양성 KrF(248 nm) CAR, 수계 염기성 현상액, 평탄한 blanket 노광/비노광 패치의 수직 잔막을 기본 대상으로 한다. 실제 TAKT 재료명·lot·레이어·식각 예산·장비 recipe·온도 로그는 미제공. DNQ, 음성톤, EUV 및 두꺼운 패키징용 막은 구분된 대조 예로만 사용한다. 기존 APEX-E 계수는 기존 보고서의 별도 재료 카드로 보존한다. 서로 다른 제조사의 재료·액을 결합해 가상의 상용 공정 보증을 만들지 않는다.

## 1. 표준이 실제로 정하는 것과 정하지 않는 것

표준 번호를 많이 나열하는 것보다 각 문서의 적용 대상·판·상태를 확인하는 것이 중요하다. 아래는 발행기관 공개 카탈로그 설명을 확인한 결과이며 유료 본문을 열람하거나 인증 적합성을 심사한 것이 아니다.

| 기관 / 문서 / 판 | 공개 범위에서 확인한 의미 | 우리 라이브러리에 적용 / 적용하지 않을 것 | URL |
|---|---|---|---|
| SEMI P31-0304 (Reapproved 0611), 2011, Inactive | CA 포토레지스트 파라미터를 공급사 카탈로그에 제공하는 기준; QA 자체에는 해당하지 않음 | 재료카드 작성 시 협의 항목. 현상 속도/표면 억제 합격 공차 표준으로 인용 금지 | https://store-us.semi.org/products/p03100-semi-p31-practice-for-catalog-publication-for-chemical-amplified-ca-photoresist-parameter |
| SEMI P26-0703, 2003, Inactive | 양성 레지스트 감도 측정의 공급자-사용자 간 조건 차이 감소를 위한 체크리스트 | 기존 보고서에서 사용한 문서; 감도 시험의 조건 기록만 연결 | https://store-us.semi.org/products/p02600-semi-p26-parameter-checklist-for-photoresist-sensitivity-measurement |
| SEMI P27-96 (0703), Inactive | 기판 위 막 두께 측정 파라미터 체크리스트 | 기존 보고서 참고; 기기·광학 조건 기록 | https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate |
| SEMI C46-0812, 2012, Inactive | 반도체용 25% TMAH 등급의 불순물 한계 지침 | 원료 품질 증거; 2.38% 완제품 현상액의 용해율 또는 25% 직접 사용 조건으로 해석 금지 | https://store-us.semi.org/products/c04600-semi-c46-guide-for-25-tetramethylammonium-hydroxide |
| SEMI C1-0310 (Reapproved 0618), Current(공개 페이지 표기) | 액상 화학물질 규격 검증용 분석법의 개요 | CoA의 방법·등급·검출한계 등록. 막 용해 속도식은 제공하지 않음 | https://store-us.semi.org/products/c00100-semi-c1-guide-for-the-analysis-of-liquid-chemicals |
| SEMI F39-1223, 2023 | 웨이퍼 처리용 화학물질 혼합 장치의 성능 특성화/적격성 평가 | 현상액 혼합 장치의 별도 qualification; 레지스트 용해 법칙으로 해석 금지 | https://store-us.semi.org/products/f03900-semi-f39-guide-for-chemical-blending-systems |
| ISO/IEC 17025:2017, 제3판, 2023 확인 | 시험·교정기관의 역량, 일관된 운영 | 측정기관의 역량·교정·결과 관리 기준. 반도체 잔막 몇 nm라는 제품 공차는 규정하지 않음 | https://www.iso.org/standard/17025 |
| ILAC G8:09/2019 | 적합성 진술 및 결정 규칙 적용 지침 | 사전 판정 규칙, guard band, 오판 위험 관리의 참고 | https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| ASTM, IEC 단독, VDA, VDI, SAE | 이 특정 양성 DUV 현상의 초기 억제·벌크 용해 계수와 공차를 직접 정하는 공개 문서: not found | 산업과 무관한 일반 코팅/자동차 표준을 숫자 근거로 억지 전용하지 않음 | not found |

Inactive 표준은 발행기관 카탈로그에서 계속 사용 가능하다고 설명하지만 현재 유지 조건을 충족한 Current 표준과 같지 않다. P31은 특히 QA 적용 대상이 아니므로, 표준 카탈로그 형식에 맞춘 데이터시트가 곧 물성 검증서라는 결론은 성립하지 않는다(https://store-us.semi.org/products/p03100-semi-p31-practice-for-catalog-publication-for-chemical-amplified-ca-photoresist-parameter). 공정별 단일 국제 표준 용해식, 범용 r0 또는 억제 깊이, 생산 인수용 잔막 허용치: not found.

## 2. 실제 레시피로 공정 경계 정의 — (a)

### 2.1 공급사에서 공개하는 조건: KrF 제품 3개

TOK, KrF Resist 제품 페이지(연도 표기 not found, 2026-11-29 열람), https://www.tok-pr.com/en/products/photoresist/krf.html . 표의 수치는 모두 이 페이지의 해당 제품 Conditions/Overview 항목. 제조사 예시와 실측 장비 운전 범위는 별개다.

| 제품/용도 | 초기 nominal 막 | 기판/막 및 bake | 노광 조건 | 현상 조건 |
|---|---|---|---|---|
| TDUR-P3435, 양성 line | 190 또는 250 nm, 굴절률 1.56 @633 nm | Si/HMDS; PAB 100°C 60 s; TARC 44 nm, TARC bake 60°C 60 s; PEB 110°C 60 s | KrF, NA 0.75, σ 0.60, 6% half-tone reticle; 해당 노광량 숫자 not found | NMD-3 2.38%, 23°C, 60 s, LD nozzle; post-bake 100°C 60 s |
| TDUR-P4197T PM, 양성 hole | 조건란 430 nm; overview 340/430/520 nm | BARC; PAB 90°C 60 s; PEB 110°C 60 s | KrF NA 0.75, 2/3 annular; 각 두께에서 75/79/86 mJ/cm²의 패턴 사례 | NMD-3 2.38%, 60 s, 페이지에 Paddle로 표기; 해당 항목 액 온도 not found |
| TDUR-P9001 CO, 양성 두꺼운 막 | 9.2 µm, 굴절률 1.56 | Si/HMDS; PAB 140°C 60 s; PEB 110°C 60 s | KrF NA 0.55, σ 0.49; binary reticle; 해당 노광량 not found | NMD-3 2.38%, 23°C, 60 s; post-bake 100°C 60 s |

[해석] 60 s라는 동일 명목 현상 시간이 여러 제품에 나타나도, 250 nm와 9.2 µm를 같은 속도계수로 모델링할 근거가 되지 않는다. 250/60 = 4.17 nm/s, 9200/60 = 153.3 nm/s는 각각 완전히 제거되었다고 **가정**한 단순 하한형 평균 속도(명목 60 s 안에 완전 제거된 경우의 h0/60)이며, 실제 clearance time이나 벌크 속도의 측정값이 아니다. 패턴 이미지의 target CD와 blanket h(t) 또한 구분한다. 출처 및 계산 전제: https://www.tok-pr.com/en/products/photoresist/krf.html .

TEL, CLEAN TRACK LITHIUS 제품 비교 페이지에는 200/300 mm 대응과 모델에 따른 inline throughput이 제시된다. 예를 들어 원래 LITHIUS는 150 wph, Pro DICE는 440 wph로 표시된다(https://www.tel.com/product/lithius.html). [제안] TAKT에서 track 처리량(wafer/h)을 물리 현상 접촉 시간(s)으로 환산해 역으로 용해율을 정하지 않는다. 병렬 챔버·스케줄·공정 단위 시간은 분리한다. 실제 개별 챔버의 동시 wafer 수와 해당 제품에서 달성되는 레시피별 처리량: not found.

### 2.2 레시피의 여러 시간이 무엇을 뜻하는가

Clariant, AZ 300 MIF Developer 데이터시트(발행연도 not found, UCSB Nanofab 공개 보관본), p.2 Typical Develop Process, https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf . 예시 spray-puddle 레시피를 사건 순서로 재표현한다.

| 단계 | 시간(s) | 회전(rpm) | TAKT 상태/이벤트(제안) |
|---|---:|---:|---|
| 물 prewet | 0.5 | 100–200 | wetting, 아직 정상 현상액 농도 아님 |
| 현상액 spray | 3 | 300 | contact_start, 부분적 접촉 가능 |
| 정지하여 puddle 형성 | 2 | 0 | puddle_formation |
| puddle 유지 | 47 | 0 | steady develop |
| 물 stream rinse | 15 | 300 | quench/rinse, 잔류액 영향은 별도 |
| spin dry | 15 | 4000 | dry, 측정 종료 경계 |

합계 82.5 s(표 수치 합), spray 시작부터 rinse 전까지 52 s, 명목 puddle 유지 47 s. 어느 것이 물리 유효 현상시간인지는 웨이퍼 위치·젖음 및 rinse 전환을 어떻게 검증했는지에 의존한다. 이를 82.5 s 전부에 일정 용해율을 곱하지 않는다. 이 문서의 batch immersion 예시 60–120 s, 20–25°C와 processing temperature control ±1°C 역시 해당 제품의 지침이다. spray-only에는 rinse/현상액 중첩 구간도 공개되어 있다. 정확한 위치별 contact time과 quench 지연은 not found. 출처: 위 p.1–2.

Merck AZ Organic Developers 기술자료(연도 명시 not found, EPFL 공개 보관본), p.1, https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf : puddle/spray/immersion 방식, 액과 기판 온도 관리, DI water에 의한 quench, 두꺼운 막(>3 µm)에서 복수 puddle의 가능성을 명시한다. [제안] 물리 상태 전이는 wet/contact→develop→renew 또는 rinse→dry→measure로 둔다. PR 잔류막을 예측하는 모델은 실제 contact가 사라질 때 종료한다. 건조 수축과 post-bake는 후속 공정으로 별도 소유한다. TARC/BARC가 있는 제품은 막 stack 및 각 층의 상태를 분리한다.

### 2.3 계측 계약과 실제 장비

| 변수 / 단위 | 측정 방법 및 원장 필드 | 확인된 참고 |
|---|---|---|
| 노광 E, mJ/cm² | 장비 설정 dose와 실제 교정 dose 분리; 파장, wafer 면, 위치, 측정기 serial, 교정 성적서·일자·불확도. blanket E와 pattern E를 별도 | OAI Model 659의 공개 측정 범위는 최대 7500 mW/cm², probe 365/400/420/436 nm이므로 **이 제품의 공개 사양을 KrF 248 nm 교정 근거로 쓰지 않음**. https://oainet.com/product/model-659-light-and-energy-meter/ ; TOK 248 nm 적용 https://www.tok-pr.com/en/products/photoresist/krf.html |
| PAB/PEB | hotplate 설정, 실측 wafer 온도, 시간 이력, exposure-to-PEB 및 PEB-to-develop 대기, top coat 유무 | https://www.tok-pr.com/en/products/photoresist/krf.html ; https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf |
| 액 농도 N, eq/L / w, wt% | 공급사/lot/CoA, stock 또는 ready-to-use, 실측 적정·희석 비율·채취 시각, 교정 불확도. N과 w 분리 | https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf ; https://store-us.semi.org/products/c00100-semi-c1-guide-for-the-analysis-of-liquid-chemicals |
| 액 온도 T_d(t), °C, wafer 표면 온도 T_w(t), °C | tank/dispense nozzle 및 wafer 접촉 온도 또는 검증된 대리 센서, 시간 기록; recipe 설정과 구분 | https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf ; https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf |
| t, s | dispense, full coverage(가능하면), 교체, 린스 시작/종료, 건조 종료의 event timestamp. wetting delay는 표면 억제와 별도 | https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf |
| 용액 상태 | surfactant/잔사 제거 첨가제, developer lot, 새 액 여부, bath age, 누적 처리 wafer, 액량, 용해된 PR 부하, CO₂ 노출 | https://www.microchemicals.com/AZ-300-MIF-Developer-5.00-l/1000300 ; https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf |
| 막 두께 h0, h_dry(t), nm | 분광 반사/타원계로 동일 좌표의 전후 두께; 스택, n,k, 광학 recipe, spot size, reference wafer, residual fit 저장 | KLA Filmetrics F20 제품 페이지 https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f20 ; BYU 클린룸 SOP https://www.cleanroom.byu.edu/node/229 |
| h_wet(t), nm | in-situ DRM 광학 신호와 변환 모델, acquisition interval, 초기 유효 측정 시각·검출 하한. wet/dry 종류 명시 | TOK Ogata 등, 2002, §2.3 https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf ; Maruzen 특허 https://patents.google.com/patent/US20200392066A1/en |

[정의/제안] dose는 E=∫ I(t)dt, I[mW/cm²], t[s]로 정의한다. 로그에 pulse 강도와 시간 적분 정보가 없으면 교정된 tool dose를 명시적으로 입력한다. 타 파장 probe로 248 nm의 정확도를 대체하지 않는다. 대상 KrF stepper dose uncertainty 수치: not found(실장비 성적서 필요). 현상액의 실측 총 알칼리도는 강산 적정의 당량수지를 적용할 때 N=N_acid(V_eq−V_blank)/V_original, 각 V는 동일 단위(mL 등), N_acid는 eq/L, V_original은 원액 환산 부피. 희석·탄산화 등으로 TMAH 선택적 분석이 필요한 경우 해당 분석법과 함께 기록한다. 기존 보고서의 Metrohm 공정 분석 참고: https://www.metrohm.com/en_us/applications/application-notes/prozess-applikationen-anpan/an-pan-1028.html . SEMI C1은 액상 화학품 인증 분석 일반 지침이지 이 계산에 대한 개별 TMAH 완제품 정확도 보증이 아니다.

## 3. 측정 가능한 축약 방정식 — (b)

기존 보고서의 Mack 모델은 재수록하지 않는다. 아래는 기업이 실제 공개한 시험에서 직접 구할 수 있는 수치와 연결하는 대안 파라미터화다. 모델이 소유할 상태와 관측식을 먼저 분리한다.

### 3.1 최소 모델 P0: 노광부·비노광부 평균 속도 및 검열

TOK Ogata 등(2002) §2.3은 비노광 전후 두께 차로 Rmin을 얻고 동적 용해율 곡선의 최고 속도로 Rmax를 얻었다(https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf). 이처럼 이름이 비슷해도 속도의 추정량이 다르다. [정의/제안]

$$
L_j(t)=h_{0,j}-h_{dry,j}(t),\quad \ell_j(t)=L_j(t)/h_{0,j}
$$

$$
R_{avg,j}=\frac{h_{0,j}-h_{dry,j}(t)}{t},\quad j\in\{e,u\}
$$

e: 노광 패치, u: 비노광 패치. h 및 L은 nm, t는 s, R은 nm/s, ℓ는 초기 두께(h0>0)에 대한 무차원 비율. 100ℓ가 %이다. 완전 제거 후 잔막 0으로 보고된 시점이 실제 clearance 이후라면, Ravg는 clearance 이전 평균속도를 과소평가할 수 있다. 노광부의 실제 clearance time t_cl을 재고 h0/t_cl로 평균을 계산하거나, 그 전의 DRM 기울기를 사용한다. clearance time을 측정하지 않았으면 구간 검열(left/interval censor)을 남긴다. 관련 시험 절차 예: https://patents.google.com/patent/US20200150541A1/en .

$$
R_{B,j}=-\left.\frac{dh_{wet,j}}{dt}\right|_{\text{bulk region}}
$$

이는 팽윤이 무시되고 wet 두께가 제거 경계를 대표하는 레짐의 기울기[nm/s]. 부피/광학 변화가 있는 경우 dry 결과와 교차 확인한다. Rpeak는 최고 순간값, Ravg는 전체 구간 평균, RB는 선택한 내부 선형구간의 기울기다. 각각 rate_kind를 부여한다. 완전 노광/비노광 bulk selectivity S=RB,e/RB,u로 정의(무차원). 분모가 검출한계 아래면 하한 또는 미정으로 표시한다. 서로 다른 방식의 Rmax와 Rmin으로 계산한 비는 bulk selectivity가 아니라 별도의 시험 정의 비로 표시한다.

고정 recipe에서 시간 간격 Δt_k 동안 유효 용해율을 R_j,k로 간주하면

$$
h_{j,k+1}=\max(0,h_{j,k}-R_{j,k}\Delta t_k).
$$

R_j,k는 nm/s, Δt_k는 s. R=0이 음수 두께나 무한 선택비를 암묵적으로 만들지 않도록 품질 표식을 둔다. [제안] P0의 R은 독립 계측으로 얻은 RB 또는 Ravg의 종류가 명시된 유효 속도이다. Ravg를 사용하면 그 측정 시간창 내 endpoint 전용 모델로 제한하고 초기 시간 예측을 승인하지 않는다.

### 3.2 표면 억제를 구분하는 2구간 모델 P1

벤더/기업의 공개 시험은 현상 전후 평균과 동적 최고 속도를 구분한다. Hoechst Industry의 Kudo 등(1996) Figure 10–12는 재료가 다르지만 induction time과 이후 두께 변화, 박리까지 구별해야 하는 이유를 제공한다(https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja). 기존 일반 보고서의 Mack 표면 보정식을 이산화해도 되나, 본 관점에서는 초기와 내부의 실제 기울기를 직접 얻기 쉬운 2구간 형태를 후보로 제안한다.

$$
z_j=h_{0,j}-h_j,\qquad
\frac{dz_j}{dt}=R_j(z_j,E,\mathrm{PEB},N,T,s)
=\begin{cases}
R_{s,j}(E,\mathrm{PEB},N,T,s),&0\le z_j<d_{s,j}\\
R_{B,j}(E,\mathrm{PEB},N,T,s),&d_{s,j}\le z_j<h_{0,j}\\
0,&z_j\ge h_{0,j}.
\end{cases}
$$

여기서 z,h0,d_s는 nm, R_s,R_B는 nm/s, E는 mJ/cm², N은 eq/L, T는 K(섭씨+273.15), s는 현상액 상태/공급 모드에 대한 구조체(아래). 표면 억제 레짐에서 0≤R_s≤R_B, 0≤d_s≤h0를 요구한다. 계수 범위는 모델 정의이며 실측 보편 범위가 아니다. R_s=0, d_s>0이면 깊이만으로는 계속 정체하므로 실제 induction 후 풀리는 반응이 관측되면 시간 상태를 추가해야 한다. R_s=R_B 또는 d_s=0이면 P0로 환원한다.

상수 조건, R_s>0, R_B>0의 경우 t_s=d_s/R_s[s]. 한 스텝이 구간 경계를 지나면 첫 구간에서 소모한 실제 시간을 뺀 뒤 나머지 시간을 두 번째 구간에 적용한다. 정지 상태나 완전 제거는 별도 처리. 이상적인 완전 제거 시간은

$$
t_{cl}=d_s/R_s+(h_0-d_s)/R_B .
$$

이 식의 중요한 한계: 하나의 t_cl이나 한 시점의 잔막만으로 세 계수를 동시에 식별하지 못한다. 예를 들어 초기에 관측 가능한 지연 τ_s=d_s(1/R_s−1/R_B)[s]가 동일하면 여러 (d_s,R_s) 조합이 같은 후반 직선을 생성한다. 따라서 초기 동적 신호 없이는 d_s 및 R_s를 별개의 독립 물성으로 등록하지 않는다.

[제안] 초기부가 측정 불가인 경우에는 P0 + 실험적 유효 지연 τ만 사용 가능하되, 해당 레시피·막 두께에서 검증된 endpoint 예측에 한정한다. τ_wetting, τ_instrument, τ_surface를 서로 다른 필드로 두고 하나의 지연으로 화학 원인을 단정하지 않는다. 표면 억제가 관측되지 않으면 P1을 강제하지 않는다. 목표 KrF 생산 제품별 R_s,d_s의 독립 계수표: not found.

### 3.3 액 노화·농도·온도를 현장 변수로 표현

AZ 300 MIF와 AZ 726 MIF는 동일 명목 TMAH라도 후자는 젖음을 개선하는 계면활성제를 포함한다. AZ 2026 MIF에는 잔사 제거용 성분이 추가되고, AZ 2033 MIF는 더 높은 농도와 추가 성분을 가진다(https://www.microchemicals.com/AZ-300-MIF-Developer-5.00-l/1000300). 따라서 농도만으로 액 종류를 대체할 수 없다.

[제안] 레시피 카드와 실험 범위가 일치할 때만 R_B=table(material, developer_id, mode, E, PEB, N, T, load)로 보간한다. 현장에서는 변화에 대한 국소 기울기가 유용하다. 독립 실험에서 얻은 다음 로그 민감도를 별도 저장할 수 있다.

$$
\alpha_N=\frac{\ln R(N_2)-\ln R(N_1)}{N_2-N_1},\qquad
\alpha_T=\frac{\ln R(T_2)-\ln R(T_1)}{T_2-T_1}.
$$

α_N[L/eq], α_T[1/K]. 양의 R, 나머지 변수 통제 조건에서 정의. 좁은 영역의 경험식 R≈R_ref exp(α_N(N−N_ref)+α_T(T−T_ref))를 사용할 수 있으나 양의 활성화에너지, 단조성 또는 separability를 미리 가정하지 않는다. MicroChemicals 기술 노트의 온도 의존성 그림은 특정 조합에서 비단조 곡선과 거의 평탄한 곡선을 나란히 보여준다. https://research.engineering.ucdavis.edu/cnm2/wp-content/uploads/sites/11/2014/07/development_photoresist.pdf . 해당 도표의 점별 측정 불확도 및 목표 CAR에 대한 α_N,α_T: not found. 화면 스크린샷 확보에 실패하여 공개 텍스트와 그림 설명에 근거한 정성 판단만 사용했다.

batch에서 용해 PR 부하의 단순 질량 장부를 추가할 수 있다.

$$
\Delta m_{PR,k}= \rho_{PR}\sum_i A_i\Delta z_i\,10^{-9},\qquad
m_{load,k+1}=m_{load,k}+\Delta m_{PR,k},\qquad
w_{load}=100\,m_{load}/m_{bath}.
$$

ρ_PR[kg/m³], A_i[m²], Δz_i[nm], Δm_PR, m_load, m_bath[kg], w_load[%]. 동일 배치에서 유출·보충이 없고 제거된 막이 bath에 들어간다는 가정의 물질수지. 새 bath로 교환하면 m_load와 age를 교환된 액의 초기값으로 설정한다. 농도 변화가 액체 질량에 유의하면 m_bath도 갱신한다. puddle은 다른 bath ID를 사용한다. 용해된 PR 양과 탄산화가 bath 수명에 영향을 준다는 제조사 설명 https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf ; MicroChemicals의 경험적 exhaustion 규칙 https://research.engineering.ucdavis.edu/cnm2/wp-content/uploads/sites/11/2014/07/development_photoresist.pdf . ρ_PR, 부하별 유효 R, CO₂ 전달·염기 소비의 화학양론적 계수 및 수명 분포: 목표 제품에 대해 not found. 이 값들을 생성해 현실의 수명 예측이라고 주장하지 않는다.

## 4. 벤더·산업체에서 사용하는 숫자와 적용 범위 — (c)

### 4.1 화학액 제품 명세와 공정 예시

| 값 | 수치 | 근거 / 한계 |
|---|---|---|
| AZ 300 MIF 명목 TMAH | 2.38 wt%, 0.2610±0.0001 N | Clariant 데이터시트 p.1, 당시 제품 규격; 최신 lot CoA/측정 불확도는 별개. https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf |
| carbonate 허용 사양 | ≤30 ppm | 같은 p.1 명세. 실제 사용 bath 변화율이 아님. https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf |
| 온도 관리 | ±1°C; batch 예시 20–25°C | 같은 p.1–2 지침. 개별 KrF 레지스트 허용창으로 확대 금지. https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf |
| 300/726/2026 MIF, 2033 MIF | 전자 2.38%, 후자 3.00% TMAH(제품 설명 약 0.33 N) | 조성 차이와 첨가제 차이를 함께 기록. https://www.microchemicals.com/AZ-300-MIF-Developer-5.00-l/1000300 |
| AZ MIF bath 교체 | 일반적 권고 최소 매 24시간, 처리량 조건이면 더 일찍 | Merck 기술자료 p.1, batch 적용. 자동으로 모든 팹 수명으로 적용 금지. https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf |
| AZ 400K/351B 희석 | 농축액:물 약 1:3.5~1:4 | MicroChemicals 기술노트(2007-02-28 개정); 일반 DNQ 두꺼운 막 쪽 실무 참고. MIF 현상액에 적용 금지. https://research.engineering.ucdavis.edu/cnm2/wp-content/uploads/sites/11/2014/07/development_photoresist.pdf |
| PR에 의한 액 소모 | 개발액 대비 용해 PR 약 0.1%에서 속도 수십 % 저하 가능, 약 1%에 접근하면 거의 정지라는 rule-of-thumb | 동일 노트 p.1, 일반 가이드 수준. 제품별 정량 fit 및 불확도 없음. 본문의 volume or weight 혼용 표현 때문에 정량 장부는 질량 기준으로 새 실험 필요. https://research.engineering.ucdavis.edu/cnm2/wp-content/uploads/sites/11/2014/07/development_photoresist.pdf |

중요한 분리: 제품의 허용 농도 편차와 분석 기기의 오차는 다른 값이다. 예를 들어 ±0.0001 N은 제조사 명세이지 titrator의 95% 불확도라는 뜻이 아니다. 구형 자료와 최근 제품명이 같더라도 현행 CoA를 대체하지 않는다. 실장비 센서의 tolerance, response time, 교정 불확도: not found.

### 4.2 속도의 공개 실측 사례

| 출처/재료 | 계수·숫자 | 측정 조건 및 제한 |
|---|---|---|
| Maruzen Petrochemical, S. Kakuta, H. Baba, T. Ikeda, R. Fujisawa, K. Haba, 2020, US20200392066A1, Table 1 | Example 5 Rmin 0.02 nm/s, Eth 8.3 mJ/cm²; Comparative Example 2 Rmin 0.22 nm/s, Eth 7.4 mJ/cm² | 248 nm open-frame, UVES-2000, PEB 120°C 90 s, RDA-800, 2.38% TMAH 23°C. Eth는 60 s 잔막비의 정해진 구간에서 extrapolate한 지표. 제형 비교 실험, 생산 lot 분포 아님. 공개 검색 본문에서 확인; 직접 페이지 열기는 캐시 실패. https://patents.google.com/patent/US20200392066A1/en |
| T. Fedynyshyn, 2003, US20030099897A1, Table 2 | 상용 UV5 대조군 평균 회귀 0.28 nm/s; 실리카 혼합군 0.15–0.53 nm/s | 4 inch Si, PAB 130°C 60 s, NMD-3 2.38%, 60–300 s 후 DI rinse. 비노광 기저 용해 실험. 혼합군은 상용 UV5 자체의 변동 범위가 아님. https://patents.google.com/patent/US20030099897A1/en |
| T. Ogata, K. Endo, H. Tsuji, H. Komano, TOK, 2002, JPST 15(4), 667–672, §2.3, §3.1, Table 2 | Resist C의 Rmax 54 nm/s, 세 시험막 E0 약 3.5–5 mJ/cm² | 157 nm 불소계 연구용 막, 약 150 nm, RDA-808 RB, NMD-3 2.38% 23°C, SB/PEB 각 90 s 및 110 또는 130°C. E0와 Rmax 정의가 다름. 목표 KrF 계수 아님. https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf |
| Hoechst Industry, T. Kudo et al., 1996, JPST 9(1), 121–130, §5.1 Fig.10 | 비노광 약 2000 nm/min(≈33.3 nm/s), 200 mJ/cm² 노광부 약 74 nm/min(≈1.23 nm/s)라는 본문 서술; induction 0~70 s | 음성 black-matrix CX482N, PAB 100°C 60 s, developer #80 침지. 해당 수치는 특정 재료 시험의 평균이며 박리 구간의 기울기와 혼합 금지. https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja |
| MicroChemicals, 2007, Development of Photoresists, p.1 그림 | AZ 9260의 노광/비노광 rate와 희석비 변화, 노광률 축 µm/min, dark erosion 축 100 nm/min | PAB 100°C 30 min, 22°C AZ 400K, 물:농축액 비 변화. 그래프의 두 곡선은 단위가 다르다. 스크린샷 실패 및 원시표/불확도 not found로 점별 숫자 채택 보류. https://research.engineering.ucdavis.edu/cnm2/wp-content/uploads/sites/11/2014/07/development_photoresist.pdf |

[확립/한계] 이는 특정 조건에 대한 관측/공개 사례이지 모든 DUV resist의 coefficient range가 아니다. Maruzen 특허의 Rmin 0.02와 0.22는 두 제형 사이 비교이고 통계적 범위가 아니다. 그 비는 11배(0.22/0.02). 60 s 고정 평균이라고 가정하면 각각 1.2 nm와 13.2 nm loss라는 산술 예가 되지만, 원 특허가 이 두 값을 생산 잔막 보증으로 제시한 것이 아니다. 원 h(t)와 불확도가 확인되지 않아 이러한 산술 결과는 시험 코드 예시 수준이다. 같은 URL의 Table 1, 조건에 근거.

### 4.3 적용창 게이트

[제안] 각 모델이 사용할 수 있는 domain을 {resist_id, lot family, developer_id, concentration interval, temperature interval, exposure/PEB range, thickness range, stack, mode, bath-load range, measurement kind}로 저장한다. 같은 제품에서도 아래 조건은 모델을 별도 분리하거나 데이터 확보 전 승인하지 않는다.

| 위험 요인 | 왜 구분하는가 / 근거 | 게이트 |
|---|---|---|
| puddle/spray/immersion, 첨가제 바뀜 | 젖음·표면 상태 및 공급 이력 차이. https://www.microchemicals.com/PRODUCTS/Photochemicals/Developer/MIF/ | 동일 농도라도 다른 카드 |
| 복수 puddle, 높은 PR 부하, 액 소모 | bath/공급 상태에 따른 변화. https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf | 액 이력 미제공 시 out-of-domain 또는 조건부 |
| PAB, PEB, stack 변화 | TOK의 제형 및 bake 의존 시험. https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf | dose→rate 곡선을 재확인 |
| 음성·박리 | CX482N에서 노광이 용해를 억제하고 front/back 조건에서 박리 차이 보고. https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja | 양성 P0/P1의 검증 범위 밖 |
| TARC/BARC 및 패턴 | 실제 제품마다 stack 조건이 다름. https://www.tok-pr.com/en/products/photoresist/krf.html | blanket 잔막만으로 CD/LER/footing/scum 예측 승인 불가 |
| 초박막·광학 상수·기기 측정범위 | F20 계열의 측정 한계가 film stack에 의존. https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f20 | 아래 검출한계 관측은 검열 처리 |

[논쟁/한계] 초기 지연이 표면의 화학적 억제만을 뜻하는가: 아니다. 특정 음성 재료에는 front/back 비교에서 insolubilized layer에 대한 실험 근거가 있지만 동시에 박리가 보고되었다. 양성 DUV 일반의 단일 메커니즘으로 확대할 수 없다. wetting, 장비 blackout, 표면 화학을 구별하기 위한 독립 실험을 요구한다. 해당 사례: Kudo 등 §5.1–5.2, https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja . 현장 제품별 실패 경계의 정량 측정값과 표면 억제 파라미터의 보편 범위: not found.

## 5. 공개 시계열·계측 불확도 — (d)

### 5.1 가장 직접적인 추가 자료: 상용 UV5 비노광 잔막 숫자

T. Fedynyshyn (2003), *Surface modified encapsulated inorganic resist*, US20030099897A1, MIT 양도, 공개일 2003-05-29. 연구 특허이지만 상용 UV5 대조군을 실제 공정 조건에서 평가한 비교 실험이므로 산업 평가 절차의 대리 자료로 분류한다. 원문 위치: Comparison 1, [0125]–[0126], Table 1–2. https://patents.google.com/patent/US20030099897A1/en . 등록특허의 유사 표 https://patents.justia.com/patent/6783914 .

동일 표 중 순수 상용 UV5(Resist 1)의 수치를 전사하였다. 전후 측정 방식으로 얻은 여러 현상시간의 공개 잔막 수치이며 동일 wafer 연속 in-situ 추적이라는 증거는 없다.

| 현상 시간 s | 비노광 잔막 nm | 초기 대비 손실 nm(계산) |
|---:|---:|---:|
| 0 | 782 | 0 |
| 60 | 756 | 26 |
| 120 | 740 | 42 |
| 180 | 732 | 50 |
| 300 | 693 | 89 |

출처: 위 Table 2. 원문 보고 slope 0.28 nm/s. 단순 endpoint 89/300=0.297 nm/s는 정의가 다르다. 원문에 4 inch Si, hotplate 130°C/60 s, TOK NMD-3 2.38%, DI rinse가 명시된다. 현상액 실제 온도·교반·wafer contact time의 세부 이력, 각 측정점의 계측기 모델·불확도, 반복수, 표준편차, 동일 lot 여부, 대응하는 노광부 h(t): not found. 따라서 이는 dark-loss 수치 비교, 회귀 코드 시험에 적합하지만 생산 인증이나 진정한 동일 조건 양쪽 검증에 불충분하다.

혼합물도 Table 2에 존재하나 화학적으로 다른 재료다. 예를 들어 Resist 2(10% SiO₂, 원문 Table 1 기준)의 0/60/120/180/300 s 잔막은 900/883/885/846/860 nm이다. 마지막 두 시점 사이 증가가 보인다. 관측 산포, wafer 간 편차, 광학 변화 또는 다른 원인이 있는지 확인되지 않았다. 단조 감소식과 일치하지 않는 관측을 인위적으로 고치지 말고 residual로 남기는 이유다. 표의 범위는 동일 상용 UV5의 반복 측정 분포가 아니다. https://patents.google.com/patent/US20030099897A1/en .

### 5.2 양쪽 곡선이 공개된 기업 연구: 재료가 다른 반례

T. Kudo, Y. Nozaki, Y. Nanjo, H. Yamaguchi, K. Nagao, H. Okazaki, G. Pawlowski (Hoechst Industry Limited), 1996, *Pigmented Photoresist for Black Matrix*, Journal of Photopolymer Science and Technology 9(1), 121–130. https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja .

| 위치 | 관측값 | 사용 범위 |
|---|---|---|
| p.128 Fig.10 | h(µm) vs t(s), unexposed 및 50/100/200/400 mJ/cm² frontside 노광 곡선 | 표면 induction 시간 변화의 공개 그래프 후보 |
| p.129 Fig.11 | 같은 dose 구분의 backside 노광 h(t) | 초기 표면/후면 불용층 분리의 대조 후보 |
| p.129 Fig.12 | 노광량에 따른 잔막 및 azide 반응률 | 독립 반응 지표의 사례, 시간곡선 아님 |

PAB 100°C 60 s, #80 현상액 침지(그림 캡션). 원문 §5.2는 박리를 명시하므로 곡선의 급격한 두께 하강을 화학 용해율이라고 그대로 적합할 수 없다. 음성 black-matrix 재료로서 목표 양성 KrF CAR와 직접 교환 불가. 원시 CSV, 측정 기기 정확도, 실제 developer #80 농도 및 온도·개별 시점 불확도: 이번 확인 범위에서 not found. PDF 텍스트·캡션·그림 구조는 확인했으나 p.128 스크린샷 실패로 수치 디지털화는 하지 않았다. 원문의 막 균일성 수치와 기기 불확도도 다른 물리량이다.

### 5.3 다른 공개 자료가 시계열 요구를 충족하는가

| 자료/정확한 위치 | 내용 | 부족한 것 / URL |
|---|---|---|
| TOK, KrF 제품 페이지, 각 Conditions/Overview | 실제 제품별 recipe 및 패턴 profile/노광량 사례 | h_e(t), h_u(t) 숫자표와 계측 불확도 not found. https://www.tok-pr.com/en/products/photoresist/krf.html |
| Maruzen US20200392066A1, Example 5 및 Table 1 | RDA-800으로 여러 노광량의 현상 중 막 두께 측정; 논문 아닌 특허. Eth와 Rmin 공개 | 잔막비 곡선은 원문에 미표시라고 명시. 원시 쌍 not found. https://patents.google.com/patent/US20200392066A1/en |
| TOK Ogata 등 2002, p.668 Fig.1, p.669 Fig.2/Table 2 | Fig.1은 현상 후 잔막 대 dose; Fig.2는 dissolution rate 곡선; min/max 계수 평가 | Fig.1은 시간축 아님. 동일 제품의 paired h(t) 원시 수치 및 uncertainty not found. p.668 screenshot 확인, p.669 screenshot 실패. https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf |
| MicroChemicals 2007, p.1 concentration/selectivity 그림 및 p.2 temperature 그림 | rate vs 희석/온도, 노광/비노광 비교 | 시간곡선 아님. 원시표, dose 이력, 오차막대 not found. https://research.engineering.ucdavis.edu/cnm2/wp-content/uploads/sites/11/2014/07/development_photoresist.pdf |

결론: **동일 양성 DUV 상용 제품/lot, 같은 현상액·온도·시간·PEB에서 노광/비노광 paired raw h(t), 각 점의 기기 및 시료 불확도, 독립 holdout까지 충족하는 공개 데이터: not found.** 비노광 실제 수치표(P-D01), 음성 제품 그래프(P-D02), 기업 제형별 rate(P-D03), 생산 조건(P-D04)을 서로 별개로 등록할 수 있다. 숫자를 한 세트로 합쳐 완전 데이터라고 하지 않는다.

### 5.4 장비 사양은 실험 불확도와 다르다

KLA Filmetrics F20 Thin-Film Analyzer 데이터시트(공개 유통사 보관본, 연도 명기 not found), p.2 Measurement Specifications, 스크린샷 확인: https://kelian.com.tw/wp-content/uploads/2023/11/Filmetrics-Datasheet-F20-Q8n.pdf . 제조사 제품 페이지 https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f20 .

| 항목 | F20 | F20-UV |
|---|---:|---:|
| 명목 두께 측정 범위(material dependent) | 15 nm–70 µm | 1 nm–40 µm |
| n,k 동시 측정 최소막 두께 | 100 nm | 50 nm |
| accuracy(큰 쪽) | 2 nm 또는 0.2% | 1 nm 또는 0.2% |
| precision | 0.02 nm | 0.02 nm |
| stability | 0.05 nm | 0.05 nm |

동일 자료 footnotes: precision은 500 nm SiO₂/Si 100회 측정의 표준편차를 20일에 걸쳐 평균한 사양; stability는 같은 시편의 일별 평균에 대한 2σ 사양. 광학막 stack 의존. 이 값은 UV5/TDUR 개별 wafer의 측정 불확도가 아니다. 0.02 nm precision을 그대로 모델의 허용 오차로 사용하는 것은 부당하다. 250 nm에서 명목 F20 accuracy=max(2,0.002×250)=2 nm이고 F20-UV는 1 nm라는 단순 사양 계산만 가능하다. 15 nm 하한 F20에서 near-clear를 0.02 nm 정밀도로 읽는다고 가정하지 않는다.

BYU cleanroom F20 SOP(연도 not found)는 실제 운영상 Si reference baseline, SiO₂/Si reference로 정확도 확인 및 stack/material 설정과 goodness of fit 확인을 포함한다. https://www.cleanroom.byu.edu/node/229 . 구형 장비 SOP에 다른 accuracy 사양이 나타나므로 동일 명칭이라도 serial/configuration 및 문서 revision을 보존한다. Montana Microfabrication Facility는 F20의 clean/dry substrate 조건을 명시한다(https://mmf.montana.edu/about/equipment/metrology/filmetrics-f20.html). 따라서 일반 dry reflectometer가 그대로 wet DRM이 되는 것은 아니다.

[제안] 불확도 산정용 반복 실험에서 같은 spot 반복, wafer 내 위치, wafer 간, lot 간, 기준막 교정, 광학 n,k 모델, 측정 시각·린스 변동을 분리한다. 막 손실 L=h0−h1의 표준불확도는

$$
u_L^2=u_{h0}^2+u_{h1}^2-2\,\mathrm{cov}(h0,h1)
$$

이며 u는 nm, covariance는 nm². 공유 교정 bias가 차분에서 상쇄될 수도 있으므로 독립이라고 자동 처리하지 않는다. 시간 t와 손실 L이 독립이라는 가정 아래 R=L/t의 1차 표준불확도는

$$
u_R^2\approx (u_L/t)^2+(L u_t/t^2)^2 .
$$

u_t[s], u_R[nm/s]. 회귀 RB의 불확도는 실제 표본별 회귀 및 반복 wafer 변동까지 별도 추정한다. 원장에는 raw spectra/fit quality를 함께 저장하고 검출 하한 아래는 upper bound로 등록한다. 측정 시험기관 기준 https://www.iso.org/standard/17025 ; 판정 지침 https://ilac.org/publications-and-resources/ilac-guidance-series/ . 목표 PR의 실제 u_h, u_R, uncertainty budget: not found.

## 6. 사전 고정 held-out 시험과 인수 규칙 — (e)

### 6.1 공개 수치로 구현 회귀 시험 (P-H0; 이미 공개된 결과)

P-D01의 UV5 표는 이미 조사 중 관측되었으므로 진정한 blind 검증으로 부를 수 없다. 다만 구현 및 단위 검증에 구체적 worked example을 제공한다. 출처 https://patents.google.com/patent/US20030099897A1/en , [0125] Table 2. P0, h0=782 nm 고정, 60/120/180 s를 calibration index로 선택하고 300 s를 시간 분할 평가로 지정한다. 고정 절편 최소제곱:

$$
\widehat R_u=\frac{\sum_{i\in C}t_i(h_0-h_i)}{\sum_{i\in C} t_i^2}
=\frac{60(26)+120(42)+180(50)}{60^2+120^2+180^2}
=0.3095238\ \mathrm{nm/s}.
$$

따라서 \hat h(300)=782−300×0.3095238≈689.14 nm. 공개 관측 693 nm, signed error \hat h−h≈−3.86 nm, 절대오차 3.86 nm, 초기막 대비 0.493% (|e|/782×100). 원문 전체 시점 slope 0.28 nm/s를 독립 calibration coefficient로 가져오지 않았다. 그 값은 300 s 관측에도 의존할 수 있기 때문이다. 위 산술 결과는 측정 uncertainty, 온도, 실제 공정 허용오차가 없고 관측을 이미 본 뒤 선택한 예이다. 점수는 계산 예시일 뿐 PASS/FAIL not found, 진정한 독립 검증 not performed. 이 정도 오차가 제품상 양호한지 판단할 수 없다.

### 6.2 진짜 독립 시험 P-H1: 현행 벤더 KrF 조건을 출발점으로

[제안] 실제 조달·실험은 공정 책임자 및 해당 시설 SOP/SDS에 따르며, 여기서는 검증 설계만 정의한다. TOK TDUR-P3435(250 nm nominal) 사례의 PAB 100°C/60 s, TARC 44 nm/60°C 60 s, PEB 110°C/60 s, NMD-3 2.38%/23°C/60 s를 출발점으로 선택한다. 해당 수치는 벤더 제품 공개 예시(https://www.tok-pr.com/en/products/photoresist/krf.html)이지 실험 실행 권한이나 생산 보증이 아니다. 정밀 blanket dose 값 및 TARC의 실제 제거 이력, 린스/건조 recipe, 목표 CD의 기능적 잔막 예산은 not found. 구체값이 확정되지 않으면 실측 실행이 아니라 계획 단계에 머문다.

| 항목 | calibration 세트 | 독립 holdout 세트 |
|---|---|---|
| 재료/lot | 같은 제품의 지정 calibration lot와 기록된 stack, 액 lot | 사전에 봉인한 별도 wafer/lot; lot 일반화가 목적이면 별도 lot, 동일 lot 내 예측이면 별도 wafer 명시 |
| dose | 0과 충분히 노광된 plateau 확인용 dose grid, E와 PEB→rate를 계측 | E=0 및 calibration에서 확인한 plateau dose E*를 숫자로 사전 봉인; 패턴 노광 79 mJ/cm²를 다른 제품의 blanket E*로 대용 금지 |
| 농도/온도 | CoA 및 23°C 설정에서 실제 측정값 기록; 허용 온도/농도 변경 실험은 시설 승인 후 수행 | 동일 제품 NMD-3 2.38% nominal, 실제 N(t), T_d(t), T_w(t) 기록. 승인 범위를 벗어나면 점수 제외 대신 별도 out-of-domain 표기 |
| 시간 | 짧은 시간점을 포함해 초반과 후반의 기울기/clearance를 독립 추정; DRM 동적 관측과 별도 종료 wafer | 현상 접촉 60 s nominal; 예시 관측 5,10,20,30,45,60 s의 별도 종료 coupon 및 동적 추적. 이 시각 선택은 제안이며 vendor 보증 아님. 초기 구간을 더 세밀하게 측정할지는 calibration에서 고정 |
| 액/공정 이력 | 실제 dispense, coverage, rinse, dry와 bath ID, age를 기록 | 동일한 모드/stack 및 미사용 wafer; 접촉 시작, full wetting, quench, rinse, dry timestamp를 저장. 60 s 전체가 일정 농도라고 추정하지 않음 |
| 출력 | Rs, RB, ds 또는 rate table와 그 uncertainty/추정 창; wet/dry 관측 변환 | h_e,dry(t), h_u,dry(t) [nm], t_clear,e[s] 및 관측 검출한계; 필요시 h_wet(t)[nm] 별도 |
| 반복 | 예비시험에서 sample size, 장비 drift, wafer 내/간 산포 추정 | 반복수·채취 위치·순서·무작위화 계획을 관측 열람 전 동결. 예비 시작 설계로 각 조건 3 wafer를 제안하되 통계적 적정성 미보장 |
| 종료 | 계수·코드 hash와 input domain freeze | 입력 이력만 모델에 전달; 관측 파일은 독립 담당자가 보관하고 prediction 이후 공개 |

필요하다면 두 번째 P-H2를 동일 레시피에서 bath age가 다른 허용된 조건 또는 공급 모드가 동일한 새 lot로 별도 계획한다. 기존 holdout을 calibration으로 돌려 썼다면 새로운 holdout을 확보해야 한다. wet/dry 시간은 서로 다른 정의로 관리한다. 근거: 제조사 recipe 및 장비 실제 사용 사례 https://www.tok-pr.com/en/products/photoresist/krf.html ; https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf ; https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf .

### 6.3 오차 단위, 제품 공차의 사전 선택, 불확도 guard band

[제안] 예측 오차 e_ji=\hat h_j(t_i)−h_obs,j(t_i)[nm], e_cl=\hat t_cl−t_cl,obs[s]. MAE_j=(1/n_j)∑|e_ji|, RMSE_j=sqrt((1/n_j)∑e_ji²) [nm]. n_j는 해당 노광 그룹의 사전 지정된 유효 관측 수. 결측 및 검열 시 무조건 제외하지 않고 개수와 원인을 보고한다. 여러 0 잔막점이 RMSE를 쉽게 낮추므로 노광부 clear 전 오차, t_clear, 비노광 최종 loss 및 최소 잔막을 별도로 평가한다.

공차는 실제 식각 후 최소 두께 또는 마스크 기능 요구에서 역산한다. 예를 들어 비노광 잔막의 요구 최소값 h_req[nm], 사전 명목 잔막 h_nom[nm]이면 전체 허용 여유 B=h_nom−h_req. 모델 오차 예산 δ_model을 전체 B 중 사전 배정된 일부로 할당하고 나머지는 공정 및 계측 등 별도의 오차 예산에 남긴다. B≤0이면 공차가 해결해 주지 못하므로 레시피를 재검토한다. 필요한 actual h_req, h_nom, risk allocation 및 실제 사용 목적에 따른 δ_model: not found. 이 산식은 프로젝트 설계안이며 ISO 표준의 제품 공차 공식이 아니다.

ISO/IEC 17025:2017과 ILAC G8:09/2019는 시험·교정기관 역량과 적합성 진술의 결정규칙 참고이다(https://www.iso.org/standard/17025 ; https://ilac.org/publications-and-resources/ilac-guidance-series/). Fluke의 교정 실무 설명은 시험 전 규칙 합의 및 불확도 반영 사례를 제공한다(https://www.fluke.com/en-us/learn/blog/calibration-software/decision-rules-conformity-assessment). 이를 모델 검증에 응용하되 시험 인증이라고 칭하지 않는다.

예시 guard band:

$$
u_e^2=u_{\hat h}^2+u_{obs}^2-2\,\mathrm{cov}(\hat h,h_{obs}),\quad U_e=k u_e,\quad
AL=\delta_{model}-U_e .
$$

u_e, U_e, AL, δ_model은 nm, k는 coverage factor(선택 근거 기록). u_hat에는 입력/계수/수치 오차의 불확도가 해당될 수 있다. 이미 평가하는 미지의 모델 편향 자체를 임의 불확도에 포함하여 합격시키지 않는다. AL<0이면 장비·시험으로 해당 공차의 명확한 적합을 판정하기 어려운 설계다. 목표 레지스트에서 U_e의 수치 not found. 다음 비이진 결정은 제안이며, 특정 global risk 수치를 무조건 보장하지 않는다.

| 판단 | 사전 기준 |
|---|---|
| PASS | 중요 시점별 |e|+U_e ≤ δ_model, 별도 dark-loss/clearance 조건 및 domain 조건 모두 충족 |
| FAIL | |e|−U_e > δ_model 등 사전 정의한 중요 조건 위반 |
| INCONCLUSIVE | 경계 겹침, 검출하한 또는 불확도 자료 부족, 입력 이력의 불완전 |
| OUT_OF_DOMAIN | 재료·액·운전모드·온도 범위 등 승인 영역 밖; 정량 합격 점수 발행 금지 |

예를 들어 δ_model=5 nm, U_e=2 nm를 **가상**으로 정하면 합격한계 3 nm이다. 이는 실제 TDUR 제품 공차 또는 F20 장비에서 확보한 U_e가 아니다. 숫자를 관측하기 전에 기능적 공차, 오판 위험, test sample/오차 분모, k, uncertainty budget 및 누락 처리까지 별도 manifest에 봉인한다. 실제 holdout 결과 not found / not performed.

## 7. 현장과 학술 방법의 간극 및 엔진 반영

| 공개 산업 자료가 제공하는 것 | 학술/시뮬레이터가 추가로 필요로 하는 것 | 변경 제안 |
|---|---|---|
| nominal recipe와 패턴 profile/CD: TOK https://www.tok-pr.com/en/products/photoresist/krf.html | 시간별 h, 각 wafer 실제 contact/T/dose, 동일 재료 속도 표 | recipe_example과 verified_domain 분리 |
| 정상농도·첨가제·bath life 관리: Merck/Clariant https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf ; https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf | 노화의 kinetics와 rate 변화의 독립 계수 | developer 객체/lot/age/load를 별도 상태로, 수명 계수 없는 경우 경고만 |
| 감도 Eth/E0, Rmin/Rmax 비교: Maruzen/TOK https://patents.google.com/patent/US20200392066A1/en ; https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf | 초기/벌크 속도 분리 및 추정 불확도 | metric_kind/denominator/fit_window 필수 |
| 표준 catalog/액 분석: SEMI P31/C1 https://store-us.semi.org/products/p03100-semi-p31-practice-for-catalog-publication-for-chemical-amplified-ca-photoresist-parameter ; https://store-us.semi.org/products/c00100-semi-c1-guide-for-the-analysis-of-liquid-chemicals | 계수의 대상 재료에서 유효성 및 독립 검증 | standard_reference와 model_validation 분리 |
| 기기 사양 및 dry SOP: Filmetrics/BYU https://kelian.com.tw/wp-content/uploads/2023/11/Filmetrics-Datasheet-F20-Q8n.pdf ; https://www.cleanroom.byu.edu/node/229 | 측정할 막의 optical model, 실제 uncertainty 및 검출하한 | measurement_spec과 uncertainty_budget 분리 |
| 공개 실제 비노광 시점값: UV5 Table 2 https://patents.google.com/patent/US20030099897A1/en | 같은 조건의 노광부, 온도 이력, 계측 uncertainty, 새 holdout | 부분 검증 후보만 등록 |

이는 공개 문서의 제공 정보에 관한 관찰이다. 모든 생산 팹이 학술식 대신 경험표만 사용한다거나 현장에는 정밀 모델이 없다는 결론은 not found. 실제 상용 lithography simulator 내부 모델 파라미터와 팹별 qualification 결과의 공개 원장도 not found. 현장의 문서가 레시피와 제조사 사양을 제공하는 것과 독립 물성 모델의 검증은 별개라는 것이 핵심이다.

[제안] 공통 물리 엔진의 레지스트 개발 adapter에는 다음 구조를 사용한다.

    MaterialProfile: material_id, formulation, lot, tone, wavelength_nm,
                     substrate_stack, optical_recipe, PAB_history, PEB_history
    DeveloperState: developer_id, lot, mode, nominal_N, measured_N,
                    T_d_history, T_w_history, additives, bath_age, bath_load,
                    dispense/renew/quench event history
    RateEvidence: rate_kind, exposure_dose, estimate, unit, fit_window,
                  instrument, raw_data_url, raw_locator, uncertainty,
                  condition_domain, independent_from_holdout
    ModelState: physical_time_s, h0_e/u_nm, z_e/u_nm,
                initial_surface_state, contact_state, bath_id
    Validation: prediction_hash, input_history_hash, observation_hash,
                limits_version, coverage_rule, errors_nm, clear_time_error_s,
                evidence_status, domain_status

P0를 기본 모델, P1을 증거 게이트가 있는 선택 모델로 둔다. 학술식 Mack 계열은 기존 S104 모델 family로 보존하고 위 인터페이스로 비교한다. 같은 wafer의 각 패치를 독립 업데이트하되, 실제 공통 bath는 공유 상태를 통해 결합한다. Δt는 물리 초 단위이며, 상위 스케줄러의 tick과 일치할 필요는 없다. 이벤트 경계와 P1 표면/벌크 전환에 스텝을 분할한다. 원상 복구 시 물리 시간, z, bath age/load, 레시피 단계, 공급 이벤트 위치를 보존한다. 0≤h≤h0, 비음수 속도, 일정 조건 해석값과 동일, 단계 분할·재시작 결과 동일이라는 코드 시험을 먼저 수행한다. 이들 시험은 실험 정확도와 다른 검증이다.

AMS에는 실제 장비에서 조절 가능하고 승인된 domain의 lever만 노출한다. 예: 현상 접촉 시간, 제품 허용 범위의 액 온도/농도, 액 교체 이벤트. 공급사 조성 변경, PAB/PEB 변경, 안전 범위 외 농도 등은 무조건 실시간 최적화 변수로 다루지 않는다. 근거는 제품별 레시피 차이 및 액 관리 지침 https://www.tok-pr.com/en/products/photoresist/krf.html ; https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf .

## 8. 출처 및 미발견 원장

주요 추가 출처(저자/기관, 발행연도, 문서 유형, 위치):

1. SEMI, 2011, P31-0304 (Reapproved 0611), 공개 표준 카탈로그: https://store-us.semi.org/products/p03100-semi-p31-practice-for-catalog-publication-for-chemical-amplified-ca-photoresist-parameter .
2. SEMI, 2012, C46-0812, 25% TMAH 가이드: https://store-us.semi.org/products/c04600-semi-c46-guide-for-25-tetramethylammonium-hydroxide .
3. SEMI, 2010/2018, C1-0310 (Reapproved 0618), 액상 화학물질 분석 가이드: https://store-us.semi.org/products/c00100-semi-c1-guide-for-the-analysis-of-liquid-chemicals .
4. SEMI, 2023, F39-1223, chemical blending systems: https://store-us.semi.org/products/f03900-semi-f39-guide-for-chemical-blending-systems .
5. ISO/IEC, 2017, ISO/IEC 17025 제3판, 공개 개요: https://www.iso.org/standard/17025 .
6. ILAC, 2019, G8:09/2019; 공식 문서 목록: https://ilac.org/publications-and-resources/ilac-guidance-series/ .
7. TOK, 연도 not found, KrF Resist 제품 기술 페이지, 각 제품 Conditions/Overview: https://www.tok-pr.com/en/products/photoresist/krf.html .
8. Clariant, 연도 not found, AZ 300 MIF Developer, 데이터시트 pp.1–2: https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf .
9. Merck, 연도 not found, AZ Organic Developers (MIF), 공개 TDS, p.1–2: https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf .
10. MicroChemicals, 2007-02-28 개정, Development of Photoresists, application note: https://research.engineering.ucdavis.edu/cnm2/wp-content/uploads/sites/11/2014/07/development_photoresist.pdf . 제품 설명(연도 not found): https://www.microchemicals.com/AZ-300-MIF-Developer-5.00-l/1000300 .
11. T. Ogata, K. Endo, H. Tsuji, H. Komano (TOK), 2002, Investigation of Resist Characteristics of Fluoropolymer for 157nm Lithography, Journal of Photopolymer Science and Technology 15(4), 667–672, §2.3, Fig.1–2, Table 2: https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf .
12. S. Kakuta, H. Baba, T. Ikeda, R. Fujisawa, K. Haba (Maruzen Petrochemical), 2020, New bifunctional (meth)acrylate compound and polymer, US20200392066A1, Table 1, Example 5: https://patents.google.com/patent/US20200392066A1/en .
13. T. Fedynyshyn, 2003, Surface modified encapsulated inorganic resist, US20030099897A1, Comparison 1, Table 1–2: https://patents.google.com/patent/US20030099897A1/en .
14. T. Kudo, Y. Nozaki, Y. Nanjo, H. Yamaguchi, K. Nagao, H. Okazaki, G. Pawlowski (Hoechst Industry), 1996, Pigmented Photoresist for Black Matrix, JPST 9(1), 121–130, §5, Fig.10–12: https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja .
15. KLA Filmetrics, 연도 not found, F20 제품 페이지 및 datasheet p.2: https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f20 ; https://kelian.com.tw/wp-content/uploads/2023/11/Filmetrics-Datasheet-F20-Q8n.pdf .
16. BYU Cleanroom, 연도 not found, F20 운영 지침: https://www.cleanroom.byu.edu/node/229 .
17. Montana Microfabrication Facility, 연도 not found, F20 운영 지침: https://mmf.montana.edu/about/equipment/metrology/filmetrics-f20.html .
18. Optical Associates Inc., 연도 not found, Model 659 product specification: https://oainet.com/product/model-659-light-and-energy-meter/ .
19. Tokyo Electron, 연도 not found, CLEAN TRACK LITHIUS 제품 비교: https://www.tel.com/product/lithius.html .
20. Fluke, 연도 not found, 교정 적합성 판정 실무 설명: https://www.fluke.com/en-us/learn/blog/calibration-software/decision-rules-conformity-assessment .

조사 제한: 기존 general report와 중복되는 SEMI P26/P27 및 Metrohm은 인터페이스 일관성 때문에 제한적으로 재인용했다. 신규 표준·기업 자료 우선. 일부 PDF 스크린샷 및 직접 특허 열기 실패로 확인 범위를 텍스트/공개 그림 설명에 제한했다. 유료 표준 전문, 고객 전용 vendor recipe 및 최신 lot CoA는 미열람. 원본 실험의 데이터 파일 다운로드, 그림 디지털화, 실제 실험 수행, 블라인드 검증 성공은 주장하지 않는다. 상용 UV5 수치 예시는 공개 특허 표의 전사·산술 재현이며 원래 실측 파일이 아니다.

명시적 not found:
- 목표 상용 KrF 양성 CAR의 동일 lot 노광/비노광 paired raw film thickness time series 및 각 점 uncertainty.
- 목표 재료의 독립 Rs, RB, ds, τ_surface, 해당 계수 covariance, 분포 및 실측 operating envelope.
- 실사용 stepper 248 nm dose 교정 성적서·장비 오차, 웨이퍼 접촉 온도/시간의 실제 uncertainty.
- 배치별 실제 농도·CO₂ 노출·PR load와 반응 kinetics의 대상 재료 독립 계수.
- 목표 레지스트의 wet/dry 변환, 팽윤·TARC 제거·rinse 후 잔류 반응에 대한 독립 계수.
- 현행 표준이 정하는 범용 surface inhibition 식, 생산용 절대 잔막 허용 공차.
- 고객 팹의 실제 사용률, 구체적 production release test, 제품용 tolerance 및 독립 blind 검증 성공 결과.
- 본 사용자 대상 제품명/실제 레시피/식각 요구 최소 잔막(입력 미제공).

## 9. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것

| 바꾸는 것 | 결정 | 근거 URL |
|---|---|---|
| 기준 모델을 실측 recipe-specific rate table(P0)로 정의 | 채택 제안; 표면 억제 P1은 초기 시간 측정 후에만 활성화 | https://www.jstage.jst.go.jp/article/photopolymer1988/15/4/15_4_667/_pdf ; https://patents.google.com/patent/US20200392066A1/en |
| KrF 실제 조건을 독립 recipe_example 카드로 추가 | TOK TDUR 예시 추가; 제조사 recipe를 검증된 계수로 오인 금지 | https://www.tok-pr.com/en/products/photoresist/krf.html |
| 농도·온도뿐 아니라 액 ID/첨가제/lot/load/age 및 공급 mode 모델링 | 채택 제안; 독립 kinetics not found이면 정량 예측 유보 | https://www.microchemicals.com/AZ-300-MIF-Developer-5.00-l/1000300 ; https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2024/09/TDS_AZ_MIF_Developers.pdf |
| 실제 접촉, puddle 유지, 린스/건조와 설비 cycle time 분리 | 채택 제안; 시간 단위 s, 사건 경계에서 갱신 | https://wiki.nanofab.ucsb.edu/wiki/images/f/f0/AZ300MIF-Developer-Datasheet.pdf ; https://www.tel.com/product/lithius.html |
| 공급사 parameter catalog, 화학액 품질과 모델 승인 분리 | 채택 제안; 25% 원료/2.38% 완제품 구별, inactive 상태 기록 | https://store-us.semi.org/products/p03100-semi-p31-practice-for-catalog-publication-for-chemical-amplified-ca-photoresist-parameter ; https://store-us.semi.org/products/c04600-semi-c46-guide-for-25-tetramethylammonium-hydroxide ; https://store-us.semi.org/products/c00100-semi-c1-guide-for-the-analysis-of-liquid-chemicals |
| 상용 UV5 비노광 잔막 표 등록(P-D01) | 부분 실측 비교·코드 시험 후보, paired verification 아님 | https://patents.google.com/patent/US20030099897A1/en |
| 초기 표면 변화의 음성 재료 반례 별도 보존(P-D02) | 그래프 참고; 양성 DUV 물성 전용 및 박리의 용해율 해석 금지 | https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja |
| 장비 precision을 모델 공차로 사용하지 않음 | 실제 막별 불확도 예산 및 검출 한계 필요 | https://kelian.com.tw/wp-content/uploads/2023/11/Filmetrics-Datasheet-F20-Q8n.pdf ; https://www.cleanroom.byu.edu/node/229 |
| 독립 holdout에서 nm/s, nm, s 및 기능 기반 공차/guard band 봉인 | 시험 계획 채택 제안; 실제 PASS not found | https://www.iso.org/standard/17025 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
