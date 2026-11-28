---
id: P04-webgpt-data
question_id: P04
domain: common-engine
source: webgpt-data
title: 좁은 통로의 표면 반응 · 흡착 — 노출 시간 모델과 독립 물성
origin: 공통 엔진 남은 작업 — 임의 표면 위상 · 반응열 · 반응기 공급 결합 · 독립 물성 검증
---
# P04 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 막힌 미세 채널의 확산·흡착·표면반응: 재사용 가능한 공개 검증 자산 조사

조사일: 2026-11-29. 대상: 공정 독립형 공통 물리 엔진의 노출 시간, 포화 깊이 및 퍼지 시간 예측. 범위는 공개 데이터, 벤치마크 문제, 오픈소스 구현, 논문 부록과 재현 패키지로 한정한다. 기존 P04 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P04/webgpt.md (blob f41fb602f5c843f94ed44dcaa7a678308aa40ca5)를 먼저 읽었다. 그 보고서의 이론 및 문헌 목록을 다시 나열하는 대신, 어떤 입력과 정답을 실제로 확보할 수 있고 어느 검증에 쓸 수 있는지를 중심으로 조사했다.

## 1. 결론 및 근거의 등급

가장 실용적인 조합은 (1) PillarHall 실험 프로파일, (2) 서로 다른 수송 구현인 DReaM-ALD, DRM-ALD-Arts, Machball, (3) NIST의 독립 확산 물성 및 흡착 등온선, (4) 반응기 공급을 다루는 aldFoam, (5) 형상 변화를 다루는 ViennaPS 및 촉매·광물 다공체 벤치마크다. 각각의 목적이 다르다. 기존 엔진의 독립 실험 정확도 미승인 문제를 해결하려면 시뮬레이션끼리의 일치와 실험 예측의 성공을 같은 실적으로 세면 안 된다. 특히 DReaM-ALD 데이터는 좋은 회귀시험 자료이지만 측정 데이터가 아니다. 근거: https://doi.org/10.5281/zenodo.7759195 ; https://doi.org/10.5281/zenodo.7844551 ; https://github.com/aldsim/machball ; https://doi.org/10.6028/NIST.TN.2279 ; https://github.com/aldsim/aldFoam ; https://github.com/ViennaTools/ViennaPS .

| 근거 등급(본 보고서의 제안) | 무엇을 통과시킬 수 있는가 | 무엇은 통과시킬 수 없는가 |
|---|---|---|
| E0 해석해/보존 법칙 | 수치 적분, 경계조건, 단위, 질량보존 | 실제 물성·화학 정확도 |
| E1 외부 코드 및 합성 데이터 | 모델 동등성, 수렴, 알고리즘 회귀 | 실험 독립 정확도 |
| E2 독립 물성·평면 반응 실험 | 확산계수, 흡착량, 표면 반응 상태, 발열 등 각 계층 | HAR 형상에서의 전체 예측 |
| E3 HAR/다공체 실험 | 조건을 동결한 후의 두께·질량·깊이 예측 | 다른 전구체·표면·온도로의 무조건적 외삽 |
| E4 장비·공정 종단 실험 | 공급, 열, 수송, 화학을 결합한 노출/퍼지 판정 | 시험 범위 밖의 보증 |

이 등급은 프로젝트에 적용할 분류안이지 기존 국제 규격의 등급이 아니다. 같은 논문에 대응하는 코드와 합성 데이터는 동일 계보로 묶는다. E3에서 얻은 반응 확률로 그 E3 프로파일을 맞추면 E2/E3 독립 검증이 아니다.

조사 방법: 일반 웹 검색으로 저자/기관의 공식 데이터 레코드, 출판사, NIST 기술문서, 공식 코드 저장소/문서를 확인했다. 파일 크기는 확인된 배포 레코드의 표기이며 설치 크기나 실제 내려받아 센 행 수와 다르다. 직접 코드 실행 및 바이너리 원시 파일 전체 감사는 수행하지 않았다. 일부 Zenodo 레코드는 열람 시 HTTP 429, RSC 본문은 403을 반환하여 기관 메타데이터와 검색에서 확인된 기록으로 보완했다. 라이선스, 파일 크기, 점수, 불확도, 원시 측정값 중 확인되지 않은 것은 not found로 남긴다. 접근 가능함과 재배포 허락은 별개다.

## 2. 바로 받아 쓸 수 있는 ALD 데이터

### 2.1 데이터 카탈로그: 측정과 합성은 별도 폴더로 관리

| ID / 자료 | 취득 경로 및 크기 | 라이선스 | 검증 가능 / 불가 / 알려진 문제 |
|---|---|---|---|
| A01 실측 V0001 (Puurunen, Ylivaara; Aalto 레코드에는 Marles도 명시, 2021 Zenodo) | https://zenodo.org/records/3974438 ; DOI https://doi.org/10.5281/zenodo.3974438 ; XLS 계열 원자료, 정확한 바이트·행 수 not found | CC BY 4.0, https://research.aalto.fi/en/datasets/ald-al2o3-thickness-profile-in-microscopic-rectangular-channel-tm/ | TMA/H₂O 300 °C, 500회, 공칭 500 nm LHAR3-1b. 위치별 막두께 실험. 광학 적합 실패와 막 잔해 제외 필요. 한 표본이며 가스 농도/퍼지 시간 직접 측정은 아님 |
| A02 Yim 외 (2020), PCCP 22, 23107–23120의 실험 시리즈 | https://doi.org/10.1039/D0CP03358H ; 부록 https://www.rsc.org/suppdata/d0/cp/d0cp03358h/d0cp03358h1.pdf ; 샘플 설계·조건·그래프. 모든 표본의 원시 CSV 및 행 수 not found | 논문/부록의 구체 재배포 조건 not found; A01 데이터는 별도 CC BY 4.0 | 기판 형상, 노출/성장 변화, 스케일링 비교. A01은 이 논문의 sample 8이므로 두 독립 실험으로 세면 안 됨 |
| A03 Verkama, Yim, Piironen, Puurunen (2020), 합성 포화 프로파일 | https://doi.org/10.5281/zenodo.4354345 ; https://zenodo.org/record/4354346 ; 압력·펄스·sticking 변화, 정확한 크기 not found | CC BY 4.0, https://research.aalto.fi/en/datasets/examples-of-ald-saturation-profiles-in-rectangular-channel-lhar-s/ | 단일변수 변화 방향 및 수치 일치. Ylilammi 계열 코드 결과, 실험 아님 |
| A04 Yim, Verkama, Puurunen (2023), PCCP 2022 Fig.4 전체 수치 | https://zenodo.org/records/6997243 ; DOI https://doi.org/10.5281/zenodo.6997243 ; 총 766.9 kB, XLSX 461.6 kB와 10 CSV(기준 1 + Fig4a–i 9) | CC BY 4.0, https://research.aalto.fi/en/datasets/simulated-thickness-profiles-of-ald-film-in-a-wide-microchannel-o/ | 아홉 물리변수 변화의 정답 곡선. 한 변수씩 바꾸므로 변수 간 상호작용은 별도 실험 필요. A03 및 DReaM-ALD와 공통 모델 계보 |
| A05 Gonsalves, Velasco, Yim, Järvilehto, Vuorinen, Puurunen (2024), PCCP 26, 28431–28448 | https://doi.org/10.1039/D4CP00131A ; 논문 데이터 공개 예정 DOI https://doi.org/10.5281/zenodo.14016587 ; 직접 레코드 429, 실제 파일 크기와 공개 완료 not found | 논문 명시 코드 DReaM-ALD는 MIT; 데이터 라이선스 not found | Kn 변화에 따른 프로파일 및 slope 추정 시험 후보. 데이터 파일 확보 전 정답으로 등록 금지. 계산 프로파일이므로 E1 |
| A06 Shima 외 (2025), ACS Applied Engineering Materials 3, 3065–3082, SiC-CVI | https://doi.org/10.1021/acsaenm.5c00519 의 무료 Supporting Information S1–S7 PDF; S2 기체 혼합물 확산, S5 상대 막두께/곡선 적합; 본문 유료 표시, SI 원시 수치 CSV/크기 not found | SI 무료 열람; 데이터 재배포 라이선스 not found | 초심부 채널의 비자기제한 성장, 기체 조성에 따른 변화. 반응 확률은 프로파일 및 가스 반응 모델 추론치이지 독립 표면 측정이 아님 |

A01–A02의 저자 기관은 표본 코드와 채널 형상을 연결한다. 하나의 실측 스프레드시트가 곧 다양한 화학종의 벤치마크라는 의미가 아니다. 공개 자료가 프로파일 그림뿐인 A02/A06에 대해서는 그림 디지타이징을 별도의 derived 데이터로 저장하고 위치/두께 눈금, 추출 알고리즘, 그림 해상도로 인한 오차를 기록한다. 원본과 파생 자료를 구분하며 데이터 재배포 권리가 확인되기 전에는 원문 링크만 보관한다. 출처: https://research.aalto.fi/en/datasets/ald-al2o3-thickness-profile-in-microscopic-rectangular-channel-tm/ ; https://doi.org/10.1021/acsaenm.5c00519 .

### 2.2 A04는 지금 당장 실행 가능한 9축 회귀시험의 명세

Yim, Verkama, Velasco, Arts, Puurunen (2022), “Conformality of atomic layer deposition in microchannels: impact of process parameters on the simulated thickness profile”, Physical Chemistry Chemical Physics 24, 8645–8660, https://doi.org/10.1039/D1CP04758B . Zenodo v1의 파일명 접두사는 DReaM-ALD_10.5281zenodo.6997243- 이고 뒤에 Baseline.csv, Fig4a.csv~Fig4i.csv가 붙는다. XLSX는 metadata, baseline, Fig4a~i의 11개 시트다. 기준값은 물성의 실측 범위가 아니라 저자 지정 계산 조건이다.

| 기준 입력 | 값 | 단위 |
|---|---:|---|
| 채널 높이 H / 폭 W | 500 / 10 | nm / mm |
| 온도 | 250 | °C |
| 전구체 A 분압 / 불활성 기체 분압 | 100 / 500 | Pa |
| A / 불활성 기체 몰질량 | 0.100 / 0.028 | kg mol⁻¹ |
| A / 불활성 기체 충돌 직경 | 6.00×10⁻¹⁰ / 3.74×10⁻¹⁰ | m |
| 막 질량밀도 | 3500 | kg m⁻³ |
| 면당 금속 원자 수용량 | 4 | nm⁻² |
| 전구체당 금속 수 / 막 화학식 단위당 금속 수 | 1 / 1 | 무차원 |
| 사이클 수 | 250 | 회 |
| 흡착 반응 확률 | 0.01 | 무차원 |
| 탈착 확률(속도상수) | 0.01 | s⁻¹ |

출처(메타데이터 및 파일): https://zenodo.org/records/6997243 . A03 기준 펄스 시간은 0.1 s이며 A04 기준 펄스 시간은 XLSX metadata에서 확인해야 한다. A04의 공개 레코드 요약에 그 값이 명시되지 않았으므로 본 보고서에서 동일하다고 간주하지 않는다. A03 출처: https://research.aalto.fi/en/datasets/examples-of-ald-saturation-profiles-in-rectangular-channel-lhar-s/ .

Fig4a = 분압, b = 펄스 시간, c = 분자량, d = 밀도, e = 흡착 용량, f = 탈착, g = sticking, h = 온도, i = 불활성 기체 분압. 모든 비기준 값은 파일의 헤더/metadata에서 읽는다. 추천: 기존 모델을 수정하기 전 기준 입력으로 출력한 곡선을 동결하고 10 CSV를 자동 비교한다. 압력 또는 시간이 늘었다고 언제나 정확히 같은 곡선이 나와야 하는 것은 아니다(탈착, 압력 변화에 따른 수송 포함). 회귀검증과 실제 공정 적합성은 별도 점수로 보고한다. 출처: https://zenodo.org/records/6997243 .

### 2.3 플라즈마 ALD: 포화 흡착과 비포화 소멸을 분리하는 데이터

Arts, Utriainen, Puurunen, Kessels, Knoops (2019), J. Phys. Chem. C 123, 27030–27035, https://doi.org/10.1021/acs.jpcc.9b08176 ; Arts, Deijkers, Puurunen, Kessels, Knoops (2021), J. Phys. Chem. C 125, 8244–8252, https://doi.org/10.1021/acs.jpcc.1c01505 . 두 실험은 산소 라디칼의 재결합에 따른 침투 한계를 보여 준다.

| 대상 | 보고된 유효 재결합 확률(무차원) | 실험 조건/한계 |
|---|---:|---|
| O on SiO₂ | (6 ± 2)×10⁻⁵ | 2019 HAR 프로파일 추론 |
| O on TiO₂ | (7 ± 4)×10⁻⁵ | 2019 HAR 프로파일 추론 |
| O on SiO₂, TiO₂ | 약 10⁻⁴ 이하 ~ 10⁻⁵ | 2021, 100~약 240 °C; SiO₂ 압력 12~130 mTorr(약 1.60~17.33 Pa); 범위 밖 외삽 금지 |

출처: https://doi.org/10.1021/acs.jpcc.9b08176 ; https://pubmed.ncbi.nlm.nih.gov/34084261/ . 2019 논문에서는 SiO₂ 및 TiO₂의 침투 종횡비가 약 900까지 보고되었고 2021 논문은 높은 AR에서 재결합에 따른 강한 시간 증가를 지적한다. 정밀 원시 측정파일 및 독립 충돌실험 not found. 취득: 논문 본문/부록 및 함께 공개된 DRM-ALD-Arts(§4). 데이터 라이선스/원시 바이트 수 not found. 재결합 r과 막 성장에 기여하는 sticking s는 서로 다른 손실 경로이므로 하나로 대체하지 않는다. 이 두 논문은 표면 어댑터에서 소멸과 성장의 분리를 시험할 자료이지 모든 라디칼에 같은 확률을 부여하는 근거가 아니다.

## 3. 독립 물성: 실제 계측과 상관식, 프로파일 피팅의 구분

### 3.1 기체 이원 확산의 우선 출처: NIST TN 2279

Donald R. Burgess Jr. (2024), Self-Diffusion and Binary-Diffusion Coefficients in Gases, NIST Technical Note 2279, §2 및 §3.1.2 Table 1a, https://doi.org/10.6028/NIST.TN.2279 ; 무료 PDF https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2279.pdf . 약 300개 확산계수의 평가값; 원표의 cm²/s를 SI로 10⁻⁴ 배 변환했다. 아래는 표를 직접 확인한 값이다. 정부 기술문서로 공개되어 있으나 별도 기계판독 데이터 패키지 및 그 라이선스·파일 크기는 not found; 출판물의 권리 안내를 따른다.

| 확산쌍 | T_ref (K) | D_ref (m²/s), 101.325 kPa | 평가 온도범위(K) | 표의 불확도 |
|---|---:|---:|---:|---|
| H₂O–N₂ | 298 | 2.54×10⁻⁵ | 150–2000 | 2–3% |
| H₂O–CO₂ | 298 | 1.66×10⁻⁵ | 250–2000 | 2–3% |
| He–N₂ | 298 | 7.03×10⁻⁵ | 300–723 | 7.6% |
| H₂O₂–공기 | 296 | 1.53×10⁻⁵ | 단일 온도 | not found |
| H₂O₂–공기 | 333 | 1.88×10⁻⁵ | 단일 온도 | not found |
| NH₃–N₂ | 298 | 2.27×10⁻⁵ | 293–523 | not found |

출처: 위 TN 2279 Table 1a, 인쇄 8쪽. 온도 범위는 보고된 범위로, 고온 기체 화학 안정성 또는 응축 없는 상태를 보증하지 않는다. H₂O–N₂ 행은 Hellmann (2019), J. Chem. Eng. Data 64, 5959–5973, https://doi.org/10.1021/acs.jced.9b00822 의 분자간 퍼텐셜 기반 계산을 평가한 값이다. 즉 이 표를 모두 직접 실험으로 분류하면 안 된다. 권고값/원래 실험/이론 계산을 구분하여 저장할 것.

NIST 표의 온도 의존식:

$$
\ln(D/[\mathrm{cm^2/s}])=a+b/(T/\mathrm K)+c\ln(T/\mathrm K).
$$

H₂O–N₂는 a=-10.324, b=-84.181, c=1.620. H₂O–CO₂는 a=-10.298, b=-180.060, c=1.597. 희박 기체에서 온도를 고정하고 압력을 낮출 때의 분자 확산 근사:

$$
D_m(T,p)\simeq 10^{-4}\exp(a+b/T+c\ln T)\frac{101325}{p},
$$

T는 K 단위 수치, p는 총압 Pa, D_m은 m²/s. 이 식의 압력 스케일링은 희박 기체 kinetic theory의 모델 가정이다; 표는 기준압의 값이며 저압에서는 벽 충돌 때문에 D_m 그대로 적용하지 않는다. NIST TN §2–3, https://doi.org/10.6028/NIST.TN.2279 ; 적용 모델의 Kn 변화 검증 https://doi.org/10.1039/D4CP00131A .

TMA–N₂, TiCl₄–N₂, TDMAT–N₂, MTS–H₂ 쌍에 대해 온도/압력과 불확도가 함께 명시된 독립 직접 계측 원자료는 not found. 공개 미국 특허 US20110086167A1, 식 E1.4, https://patents.google.com/patent/US20110086167A1/en 에는 TMA/N₂의 Dp=1.2 Pa·m²/s를 상관식으로 계산한 사례가 있으나 계측 물성이 아니고 이 검색에서 독립 불확도 not found이다. 상관식 fallback으로만 태그한다. SiC-CVI 논문의 혼합물 D는 SI S2에서 확인할 후보이며 실측이라는 증거는 not found. https://doi.org/10.1021/acsaenm.5c00519 .

### 3.2 표면 반응 확률: 기존 범위의 출처를 실험 형식까지 구분

| 전구체/표면 및 관측량 | 값/조건 | 취득 및 등급 |
|---|---|---|
| TMA와 H₂O의 Al₂O₃ ALD 유효 s | TMA (0.5–2)×10⁻³, H₂O (0.8–2)×10⁻⁴, 설정 275 °C/추정 기판 약 220 °C | Arts 외 (2019), JVST A 37, 030908, https://doi.org/10.1116/1.5093620 ; 공개 논문 https://pure.tue.nl/ws/portalfiles/portal/124610732/1.5093620.pdf ; HAR 기반 추정, 독립 beam 충돌계수 아님. 범위는 CI로 자동 해석하지 않음 |
| TMA 초기 반응/표면 termination 변화 | 표면 진동분광 기반 데이터, 직접 절대 s의 보편적 값/공식 불확도 not found | Vandalon, Kessels 계열 (2019), Langmuir, https://doi.org/10.1021/acs.langmuir.9b01600 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6694409/ ; 원자료 CSV not found |
| H₂O on AlCH₃ | 105–300 °C 반응 시간 추적; 저온 이중 지수 거동 및 피복률 의존 활성화 에너지 모델 | Sperling, Kalanyan, Maslar (2020), J. Phys. Chem. C 124, 3410–3420, https://doi.org/10.1021/acs.jpcc.9b11291 ; 무료 SI는 RAIR/ATR/XPS 및 속도식 검토 PDF, 원시 CSV 및 독립 절대 s, k 범위 not found |
| TMA/H₂O 125 °C QCM | 펄스별 질량 및 포화 거동; 압력 적분 기준으로 일반화 가능한 절대 포화 dose/불확도 not found | Elam 외 (2009), J. Phys. Chem. C, https://doi.org/10.1021/jp9049268 ; https://pubmed.ncbi.nlm.nih.gov/19757806/ ; 직접 질량 측정, 원시 CSV not found |
| MTS on Cl-rich / Cl-lean SiC 및 CH₂SiCl₃ | 각각 10⁻⁷–10⁻⁶, 약 10⁻⁴, 약 10⁻²; 900–1000 °C, 2.7 kPa, AR=1000, 약 1 s; Arrhenius E_a=54–196 kJ/mol | Shima 외 (2025), https://doi.org/10.1021/acsaenm.5c00519 ; SI S5/S6, 표면 상태 및 gas-phase 모델 추론; 독립 확률 불확도 not found |
| TDMAT/TiO₂, TiCl₄/H₂O 및 Hf 계열 | 여러 프로파일 적합 연구 존재(기존 P04 참조); 독립 직접 s, 포화 dose, 조건별 불확도 완비 공개 원자료 not found | 신규 실험 없이는 물성 확정 금지; 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P04/webgpt.md |

Sperling 등의 핵심 가치는 공간 수송과 독립된 표면 분광에 있다. 저온 곡선을 두 지수로 설명할 수 있어도 두 종류의 사이트가 실재한다는 증명이 아니다. 피복률에 따라 활성화 에너지가 바뀌는 모델도 같은 관측을 설명한다. 따라서 엔진에서는 표면 adapter A(단일 Langmuir), B(두 속도), C(피복률 의존 활성화 에너지)를 서로 다른 모형으로 식별하고 보정한 후 다른 온도의 곡선으로 평가할 것을 권한다. 저자 근거: https://doi.org/10.1021/acs.jpcc.9b11291 . 위 표의 논문/SI별 정확한 원자료 바이트, 행 수, 데이터 재배포 라이선스는 not found(개별 무료 열람권과 구별).

### 3.3 독립적인 질량·표면적 교차 검증: 분말 실험

Strempel, Knemeyer, Naumann d'Alnoncourt, Driess, Rosowski (2018), Nanomaterials 8, 365, https://doi.org/10.3390/nano8060365 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC6027410/ ; 부록 https://www.mdpi.com/2079-4991/8/6/365/s1 의 S1–S3에서 시간별 저울 신호 곡선을 취득할 수 있다. 논문은 공개 접근, 원시 저울 신호 CSV·크기·부록 개별 데이터 라이선스는 not found. Davisil 636 SiO₂의 초기 BET 506 m²/g, 평균 기공 크기 60 Å(6 nm); TMA/H₂O 반응을 75, 120, 200 °C에서 1~3 cycles 수행했다.

| 3사이클 온도 (°C) | 초기 시료 대비 총 질량 증가 (%) | 최종 BET (m²/g) | 추정 평균 GPC (Å/cycle) |
|---:|---:|---:|---:|
| 200 | 36.6 | 337 | 0.81 |
| 120 | 44.6 | 263 | 0.98 |
| 75 | 51.4 | 248 | 1.10 |

수치는 Table 1 및 결론, https://pmc.ncbi.nlm.nih.gov/articles/PMC6027410/ . GPC는 가정한 평균 막 밀도로 계산되므로 직접 두께계의 관측값이 아니다. 200 °C 1회, 2회 시료도 있어 사이클에 따른 변화를 시험할 수 있다. 별도의 10배 규모 고정층 실험은 세 층 구간 분석을 제공하지만 같은 질량 시간 추적을 제공하지 않는다. 저울을 측정하기 위해 도가니를 들어 올리는 동안 유체가 우회하여 접촉 조건이 변하는 점을 저자들이 지적한다. 따라서 공급이 일정하다는 가정으로 전체 신호를 맞추면 계측 장치의 동작을 반응계수에 전가할 수 있다.

이 자료의 용도는 (i) 입자 내부 반응 면적과 질량 증가, (ii) 표면 termination 갱신, (iii) BET 면적 감소와 기공 폐쇄의 징후, (iv) 열/공급 모델의 규모 확대를 분리하여 검증하는 것이다. 반도체 blind slit의 국소 s와 D를 그대로 검증하지 않는다. 표의 질량 증가율 정의를 그대로 사용한다:

$$
w_m=100(m_{\rm final}-m_{\rm initial})/m_{\rm initial}\quad[\%].
$$

TMA 한 분자의 흡착과 H₂O 반응에 따른 기체 부산물 방출을 포함하므로 기체에서 소실된 전구체 전체 질량이 그대로 고체 성장량이 되는 방식으로 모델링해서는 안 된다. 근거: 위 논문의 §3.1과 반응식 (1),(2).

## 4. 오픈소스 레퍼런스 구현과 기능 한계

### 4.1 설치, 라이선스, 검증 대상

| ID / 구현 / 버전 | 취득·크기·라이선스 | 비교할 기능 | 중요한 결함 또는 한계 |
|---|---|---|---|
| C01 DReaM-ALD v1.0.0, Verkama & Puurunen (2023) | https://github.com/Aalto-Puurunen/dream-ald ; https://zenodo.org/records/7759195 ; ZIP 8.9 kB, MIT | ALDoriginal.m, dthetadt.m, dpAdt.m; A03/A04 두께 곡선, 단일 가역 사이트 | README상 입력 하드코딩, ODE23, 압력 해석근사. 높이 변화 실험 옵션은 임의 3D CAD 엔진과 다름. MATLAB 실행 환경 필요 |
| C02 DRM-ALD-Arts v1.0.0, Arts (2023) | https://github.com/Aalto-Puurunen/drm-ald-arts ; https://zenodo.org/records/7844551 ; ZIP 7.1 kB, MIT | model.m; Damköhler/precursor excess 수, 포화·압력 프로파일, s 역산 | 직사각형 트렌치용 구현, 일반 형상 지원으로 확대해석 금지. 역산 s를 실측 정답으로 삼으면 순환 |
| C03 Machball, Yanguas-Gil & Elam, Argonne | https://github.com/aldsim/machball ; pip install machball ; https://machball.readthedocs.io/en/latest/ ; BSD-3-Clause(공식 조직 표시), 배포 크기 not found | 원형 via와 trench의 Knudsen 탄도 전달, Markov chain, 이상 포화 및 선택적 재결합 | 문서 v0.1.0은 이상 비가역 단일 Langmuir; 기체간 충돌 지배영역 불가. 튜토리얼은 dose() 반복이 누적되지 않는 동작 명시 |
| C04 ViennaPS, Reiter & Filipovic (2025), SoftwareX 32, 102453 | https://github.com/ViennaTools/ViennaPS ; https://viennatools.github.io/ViennaPS/ ; pip install ViennaPS ; GPL-3.0, 배포 크기 not found | 2D/3D level set, Monte Carlo ray trace, 형상 변화, ALD/trench deposition 예제 https://viennatools.github.io/ViennaPS/examples/ | GPU ray-tracing 기능은 실험적이라고 README 명시. 예제 존재 ≠ 실제 다양한 ALD 형상 독립 검증. CAD 변환/화학 추가 필요 |
| C05 aldFoam, Argonne | https://github.com/aldsim/aldFoam ; master=OpenFOAM-10, openfoam6 브랜치; GPLv3, 저장소 바이트 not found | chamber CFD, 공급·수송·단일 전구체 반응, 원통/300 mm cross-flow | README상 최신 OpenFOAM 비호환, 경쟁 부산물과 soft-saturation의 별도 solver 미포함/향후 계획. 논문의 모든 모델이 코드에 있다고 가정 금지 |
| C06 OpenPNM, Gostick 외 (2016), Computing in Science & Engineering 18(4),60–74 | https://github.com/PMEAL/OpenPNM ; https://doi.org/10.1109/MCSE.2016.49 ; pip install openpnm ; MIT, 바이트 not found | FickianDiffusion/TransientReactiveTransport, throat 전도도, 네트워크 비교 | pore 추출 및 유효 전도도 선택은 사용자 책임; 현재 README의 x86_64 macOS 사전 빌드 지원 중단. ALD chemistry/Knudsen ballistic 자동 검증 불가 |
| C07 SPARTA, Sandia | https://github.com/sparta/sparta ; https://sparta.github.io/ ; GPL-2.0(공식 저장소), LGPL은 요청에 의한 경우라고 공식 사이트 명시; 바이트 not found | 2D/3D DSMC, 입자간 충돌 포함 희박 기체, 삼각면 경계; bench/data/examples 포함 | 입자/시간/셀 통계 수렴 필요, 자체 ALD 종과 surface chemistry 모델 계측 검증은 not found |
| C08 Molflow+, CERN | https://gitlab.cern.ch/molflow_synrad/molflow ; https://molflow.docs.cern.ch/ ; Ady & Kersevan (2014), IPAC, CERN-ACC-2014-0249 https://cds.cern.ch/record/1967008?ln=en ; GPLv2 이상(CERN 코드 헤더를 보존한 공개 fork https://github.com/iBaer/molflow-phd-fork ), 바이트 not found | 분자류 진공 도관, 전달확률, conductance, 면별 sticking 및 pressure 계산 | 분자간 충돌 없는 test-particle 모델. 포화/재흡착/표면 반응열의 검증은 별도; 공식 최신 태그별 라이선스 재확인 필요 |

C01과 C02는 MIT 코드이고 C03 BSD 계열이므로 사용 및 수정 후보로 가장 우선 검토할 가치가 있다(저작권 표시/라이선스 유지 등 실제 조건 확인). C04/C05/C07/C08은 비교 실행 도구를 우선하고 제품 배포의 라이선스 검토를 거친다. 외부 프로세스로 구동하는 것이 모든 라이선스 의무의 면제를 뜻하지는 않는다. 이 보고서는 법률 자문이 아니다. 출처: 각 저장소 LICENSE/README 및 https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository .

C01 관련 원 모델은 Ylilammi, Ylivaara, Puurunen (2018), J. Appl. Phys. 123, 205301, https://doi.org/10.1063/1.5028178 . C02 관련 원 모델은 Yanguas-Gil, Elam (2012), Chemical Vapor Deposition 18, 46–52, https://doi.org/10.1002/cvde.201106938 . C03 탄도 모델은 Yanguas-Gil, Elam (2014), Theoretical Chemistry Accounts 133, 1465, https://doi.org/10.1007/s00214-014-1465-x . 이처럼 코드가 서로 다르다고 해서 독립 실험이 세 건 생기는 것은 아니다. 같은 ideal sticking 가정에 의한 공동 편향을 구분한다.

### 4.2 Machball을 상태 복구 및 곡선 비교용으로 쓰는 방법

공식 Python API의 예제는 ALDIdeal, Via(50,100), saturation_ballistic으로 시간 배열 및 면 요소별 피복률 배열을 반환한다. 입력 단위는 beta0(무차원), MM(amu), T(K), p0(Pa), s0(사이트 면적 m²), betarec(무차원)다. 취득: https://machball.readthedocs.io/en/latest/apidocs/aldmodels.html ; https://machball.readthedocs.io/en/latest/machball_tutorial.html . 아래 식은 문서의 ideal irreversible closure를 몰 기반으로 다시 표현한 것이다.

$$
J=\frac{p_A}{\sqrt{2\pi M_A RT}},\qquad
\dot\theta=\frac{sJ(1-\theta)}{q}.
$$

J: 몰 충돌속( mol m⁻² s⁻¹), M_A: kg/mol, R: J mol⁻¹ K⁻¹, T: K, q: 포화 면당 용량 mol/m², s: 반응확률. 사이트 면적 s0에 대하여 q=1/(N_A s0), N_A는 아보가드로 상수. 등온, 이상 기체, 입사 충돌 독립, 단일 비가역 반응, 일정 s,q에서 평면 해:

$$
E(t)=\int_0^t p_A(u)du,\quad
\theta(t)=1-(1-\theta_0)\exp\left[-\frac{sE(t)}{q\sqrt{2\pi M_A RT}}\right],
$$

$$
E_*= -\frac{q\sqrt{2\pi M_A RT}}{s}\ln\frac{1-\theta_*}{1-\theta_0}\quad[\mathrm{Pa\,s}].
$$

이는 수식 유도에 의한 검증 정답이며 실제 TMA 등에서 필요한 95%/99% dose의 계측값이 아니다. 공개 예제의 coverage_flat와 동일 가정으로 비교하고, 도중 checkpoint에서 동일 누적 dose/표면 상태를 재개해야 한다. 문서상 dose() 반복 호출은 누적되지 않으므로 그대로 재시작 API로 간주하지 않는다.

### 4.3 Knudsen/transition의 검증 계단과 Gordon 시험

기존 보고서의 Gordon 스크리닝을 수치화할 때 원 출처인 Gordon, Hausmann, Kim, Shepard (2003), Chemical Vapor Deposition 9, 73–78, https://doi.org/10.1002/cvde.200390005 를 참조한다. 원시 실험 수치 파일과 Gordon 식의 기하학별 모든 계수의 독립 재확인 not found이므로 이 조사에서는 고AR의 노출 스케일링을 회귀시험으로 사용하며, 특정 원형/슬릿 계수는 논문에서 기하 정의를 확인한 뒤 채택한다. Elam, Routkevitch, Mardilovich, George (2003), Chemistry of Materials 15,3507–3517, https://doi.org/10.1021/cm0303080 은 다공성 양극산화 알루미나 실험 비교 후보지만 원시 데이터/라이선스/크기 not found. 단위 일치와 고AR의 L² 스케일링은 E0/E1이지 노출 절대 정확도는 아니다.

기하학적 근사(긴 균일 원통, 확산 반사, 자유분자 한계):

$$
\bar v=\sqrt{8RT/(\pi M)},\quad D_K=\frac{d}{3}\bar v,\quad D_B=(D_m^{-1}+D_K^{-1})^{-1}.
$$

d는 원통 지름 m. 슬릿에 d=H를 무조건 대입하지 않는다. hydraulic diameter 4A/P와 벽 충돌에 따른 실제 유효 길이는 기하 정의에 의존한다. D_B는 Bosanquet 근사, 혼합물/압력구배/각도 비등방이 강하면 별도 모델 검증 필요. Kn=λ/L_c이며 λ,L_c는 m. 수치 예제에서 분자류 극한과 연속체 극한을 각각 검증하고 중간 압력은 A05 및 SPARTA의 독립 계산과 비교한다. 근거: https://doi.org/10.1039/D4CP00131A ; https://sparta.github.io/ ; https://machball.readthedocs.io/en/latest/ . 자유분자 수송의 무반응 conductance를 Molflow+로 별도 확인하면 공통 엔진의 기존 진공망도 함께 시험할 수 있다. 이 테스트에는 ALD 화학 파라미터가 없어 화학 오류를 수송에 숨길 수 없다.

### 4.4 보존형 네트워크 및 비정형 3D

프로젝트 제안(수지식 직접 유도): 노드 i의 부피 V_i [m³], 농도 c_i [mol/m³], 내부 활성 면적 A_i [m²], 면 흡착량 Γ_i [mol/m²], throat 길이 ℓ_e [m], 단면 S_e [m²]에 대해

$$
\frac{d(V_i c_i)}{dt}=\sum_j g_{ji}(c_j-c_i)+\dot n_{i,in}-A_i r_i,
\qquad
\frac{d(A_i\Gamma_i)}{dt}=A_i r_i,\qquad
g_e=\frac{D_eS_e}{\ell_e}\quad[\mathrm{m^3/s}].
$$

위 식의 두 번째 관계는 고정 면적에서 같은 종의 가역 저장만 있는 경우다. 성장·반응 부산물·가변 면적일 때 화학량론 및 이동 계면 수지를 별도 구현한다. 농도가 단면에서 균일하고 throat 내부 상태를 무시할 수 있는 경우의 축약이다. 농도 대신 압력을 쓰면 등온 이상기체에서 전도도 g_e/(RT)를 곱한다. OpenPNM 예제 https://openpnm.org/examples/applications/effective_diffusivity_and_tortuosity.html 의 10×10×1 격자, spacing 10⁻⁵ m를 재사용해 고정 양단 농도차의 전체 유량을 먼저 비교한다. 해당 예제의 정의 D_eff=εD_AB/τ를 사용하되 tortuosity의 제곱 정의가 문헌마다 다를 수 있으므로 열 이름에 정의를 저장한다. TransientReactiveTransport: https://openpnm.org/modules/generated/openpnm.algorithms.TransientReactiveTransport.html .

검증 순서 제안:
- 균일 throat 2개 직렬, 2개 병렬, 막힌 분기; 교차 노드에서 종 보존을 확인.
- 단면이 변하는 채널에서 고정 D의 1D 저항 $\int_0^L dx/(D S(x))$와 비교.
- 급격한 확장/굽힘은 Molflow+/Machball의 적용 가능 형상 및 ViennaPS의 ray trace로 별도 비교. 기하 불연속을 매끄러운 평균 지름으로 치환하지 않는다.
- transition에서는 SPARTA의 셀·시간·샘플 수를 바꾸어 통계와 수치 오차를 따로 추정.
- 시간별 성장을 넣어 A(x,t), D_K, 활성 면적의 변화와 고체 질량 보존을 함께 확인. ViennaPS의 결과 형상은 별도 참조 계산으로 보존한다.
- 현재 공통 엔진의 CAD face role에 활성벽/비활성벽/유입구/출구/막힌 단부를 지정한다. 막힌 끝에 no-flux만 걸고 끝면 반응 면적을 생략할 수 있는지 여부를 사전에 명시한다.

외부 코드가 제공하는 기능 근거: https://openpnm.org/modules/generated/openpnm.algorithms.FickianDiffusion.html ; https://github.com/ViennaTools/ViennaPS ; https://github.com/sparta/sparta ; https://cds.cern.ch/record/1967008?ln=en . 위 단계는 프로젝트용 시험 설계이지 이미 공개 자료로 우리 코드의 통과가 확인됐다는 뜻이 아니다.

## 5. 공급과 열 결합을 검증할 자료 및 퍼지 정답

### 5.1 반응기 공급 CFD와 축약 연결

Yanguas-Gil, Libera, Elam (2021), JVST A 39, 062404, https://doi.org/10.1116/6.0001212 ; https://arxiv.org/abs/2106.07132 . 원통형 cross-flow와 300 mm wafer 반응기를 비교하고 원통의 경우 plug-flow 해와 CFD의 일치 및 축방향 확산에 의한 차이를 보고한다. QCM과 질량분석기 신호를 모사하지만 그것이 모두 독립 계측 시계열이라는 뜻이 아니다. 공개 구현 C05 및 examples/aldFoam; 실측 공급 p_A(t)와 출구 분석 신호의 완비된 기계판독 묶음, 배포 바이트 not found. 코드 GPLv3. 공급량·depletion 교차코드 검증 E1로 우선 활용한다.

Yanguas-Gil & Elam (2024), Modeling scale-up of particle coating by atomic layer deposition, arXiv preprint https://arxiv.org/abs/2408.13116 ; 코드 후보 https://github.com/aldsim/aldparticle (공식 조직에서 BSD-3-Clause로 표시 https://github.com/aldsim ; 크기 not found). 회전/유동층/연속진동 반응기의 처리량 및 전구체 이용률 비교. 기존 유동층 실험과의 비교는 논문에 있으나 완전한 독립 원시 시계열/코드-데이터 버전 대응 not found. 활용: 높은 내부 면적에서 공급 부족이 언제 발생하는지 sensitivity 비교. 출처의 preprint와 peer-reviewed 논문을 같은 수준으로 취급하지 않는다.

제안 공급 연결:

$$
\frac{d}{dt}\left(\frac{V_g p_A}{RT_g}\right)
=\dot n_{A,in}-\frac{S_{\rm pump} p_A}{RT_g}-\dot n_{A,feature}-\dot n_{A,wall}.
$$

V_g m³, T_g K, p_A Pa, S_pump m³/s(실제 상태의 체적 펌프 속도), 모든 몰유량 mol/s. feature 입구에서 유출입을 양방향으로 동일 부호 규칙으로 기록. 기체의 T가 변하면 왼쪽을 dp/dt만으로 단순화하지 않는다. $A_{\rm reactive}q/(V_gp_A/(RT_g))$는 최대 요구량/순간 기체 재고의 무차원 비교값으로 제안하며 문턱값은 임의 지정하지 않는다. C05와 동등 경계조건을 먼저 사용하여 챔버 입구 펄스, 위치별 p(t), 흡착량을 비교하고 이후 FMI로 유량/압력 교환을 연결한다. 수식은 이상기체·완전혼합 수지로 유도, CFD 한계 비교 출처는 https://doi.org/10.1116/6.0001212 .

### 5.2 purge의 독립 수치 정답과 실측 부족

한쪽 개방 및 한쪽 no-flux의 길이 L인 채널에서 일정 D, 초기 c=c0, 입구 농도 0, 추가 흡착·탈착 없음의 순수 확산을 가정한다. separation of variables에 의한 직접 유도:

$$
\frac{c(x,t)}{c_0}=
\sum_{n=0}^\infty\frac{4}{(2n+1)\pi}
\sin\frac{(2n+1)\pi x}{2L}
\exp\left[-\frac{(2n+1)^2\pi^2Dt}{4L^2}\right],
$$

$$
\frac{N(t)}{N(0)}=
\sum_{n=0}^\infty\frac{8}{(2n+1)^2\pi^2}
\exp\left[-\frac{(2n+1)^2\pi^2Dt}{4L^2}\right].
$$

N은 기체 mol, x,L m, D m²/s, t s. 느린 모드 $\tau=4L^2/(\pi^2D)$이고 평균 재고의 선행계수 8/π², 끝단 농도의 선행계수 4/π다. E0 독립 정답으로 두 종료조건을 각각 시험할 수 있다. 예를 들어 말단 c/c0과 총재고 N/N0가 같은 시각에 목표치를 통과한다고 가정하면 안 된다. 이 해는 desorption, 입구 잔류 농도, 열, 부산물을 넣은 문제의 해가 아니다. 가역 흡착의 외부 모델 근거는 https://doi.org/10.1063/1.5028178 및 https://github.com/Aalto-Puurunen/dream-ald ; reactor 공급의 외부 계산 근거는 https://doi.org/10.1116/6.0001212 .

HAR 전체의 시간별 잔류 전구체/가역 흡착/부산물 농도와 실측 입구 p(t)를 동시 제공하는 공개 데이터 not found. 막 두께만 가지고 퍼지 정확도를 승인하면 안 된다. 본 프로젝트 제안: 노출 합격은 목표 피복률/두께, 퍼지 합격은 별도의 기체 재고 및 교차반응 잔류 한계로 기록. 제품의 공정 허용 잔류량 값은 not found이므로 사용자가 공정별 요구조건을 등록해야 한다.

### 5.3 독립 발열 자료

| 출처 | 공개 취득물 / 라이선스·크기 | 물성 및 검증 범위 |
|---|---|---|
| Lownsbury 외 (2017), Chemistry of Materials 29, 8566–8577 | https://doi.org/10.1021/acs.chemmater.7b01491 ; 논문 및 SI; 원시 시간별 calorimeter 데이터·라이선스·크기 not found | 400 K에서 TMA 반쪽 −342±39, H₂O 반쪽 −252±11 kJ/mol(논문의 반응량 기준 유지). 적분 발열 계층의 독립 자료 |
| Bielinski, Kamphaus, Cheng, Martinson (2022), JACS 144,15203–15210 | https://doi.org/10.1021/jacs.2c05460 ; 무료 SI PDF: 칼로리미터 보정, 반복성, 공급 노출, sample T, water decay tail, DFT; 원시 시계열 CSV와 라이선스·크기 not found | TMA 3.46 eV/Al, H₂O 2.76 eV/Al(방출열 크기); sub-ms 계측, 속도 분포가 단일 상수와 다름. 국소 HAR 표면 온도 예측은 직접 검증 불가 |

출처 보완: https://pubmed.ncbi.nlm.nih.gov/35943821/ ; https://pubs.acs.org/doi/pdf/10.1021/jacs.2c05460 . 1 eV/원자=96.485 kJ/mol-원자로 변환하면 두 방출열은 각각 약 334, 266 kJ/mol-Al이다(단위 변환). 2017 논문의 mol 기준과 2022의 mol-Al 기준을 동일하다고 가정하지 말고 원문 화학량론을 확인한다. 두 연구의 수치 차이를 곧바로 온도 오차로 판정하지 않는다.

$$
\dot Q_s=(-\Delta H_{\rm Al})\dot n_{\rm Al},\quad
\Delta T_{\rm ad}=\frac{Q_s}{m_sc_{p,s}},\quad
\tau_{\rm th}\sim \rho c_p\ell_{\rm th}^2/k .
$$

열량 J, 열률 W, 엔탈피 J/mol-Al, 고체 질량 kg, c_p J/(kg K), 열전도도 k W/(m K), 밀도 kg/m³. 고체의 양과 열손실을 정확히 아는 경우에 한한 screening. 온도 허용 오차 대비 최대 가능한 $\Delta T_{\rm ad}$와 반응속도의 T 의존성을 평가해 발열 결합 필요성을 판단한다. 계측 열량을 그대로 분말 전체에 가하는 것이 아니라 반응량에 연결한다. 공급·열을 동시에 측정한 HAR 공개 검증 묶음은 not found.

## 6. 반도체 밖의 독립 벤치마크

### 6.1 NIST 흡착 등온선: 단순한 독립 물성 합격 사례를 만드는 자산

NIST/ARPA-E Database of Novel and Emerging Adsorbent Materials, https://www.nist.gov/programs-projects/nist-data-resources-adsorption ; https://adsorption.nist.gov/isodb/index.php#apis . JSON/XML/CSV API 및 웹 검색을 통해 기체·흡착제·온도·측정 방식을 조회한다. 데이터는 국제 비교 측정, 연구자 기탁, 논문 표/그래프 추출이 섞여 있다. 현재 전체 개수/크기 not found, 전체 레코드에 적용할 단일 재배포 라이선스 not found. 출처 DOI 및 개별 기록 권리조건을 보존한다. 그래프 추출값의 감사가 부분적이므로 이를 모두 원시 계측이라고 표시하지 않는다.

특히 Nguyen, Newton 외 (2026), Adsorption 32, article 42, https://doi.org/10.1007/s10450-026-00701-3 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13525031/ ; NIST https://www.nist.gov/publications/reference-low-pressure-co2-adsorption-isotherm-zeolite-13x-results-interlaboratory . 25 °C, CO₂–zeolite 13X(RGTM 10257) 1 Pa~100 kPa 국제 비교. 18개 연구실, 21 제출 데이터셋, 16개를 기준 등온선에 채택. 논문 SI Table S3 및 NIST DB에서 수치 취득, 정확한 원시 크기·행 수 not found. 논문은 미국 정부 저작물(미국 내 저작권 보호 대상 아님, 국외 권리는 다를 수 있음); 개별 DB 데이터 라이선스 not found.

이 자료의 결정적인 장점은 사전 허용오차를 정의할 수 있는 확장 불확도다. 압력 p를 kPa로 표현하면 저자가 보고한 $U_{k=2}$:

$$
U(p)=
\begin{cases}
(0.000350+4.2651\,p/\mathrm{kPa})\ \mathrm{mmol/g},&p\le 0.0316\,\mathrm{kPa}\\
0.1352\ \mathrm{mmol/g},&0.0316\,\mathrm{kPa}<p\le100\,\mathrm{kPa}.
\end{cases}
$$

1 Pa 이상 범위에 적용한다. 100 kPa에서 약 3%의 상대 불확도. 5개 데이터셋은 질량/blank/탈기 조건/압력 센서 등 문제로 제외되었고 수정 후 측정은 기준 등온선 결정에 재포함되지 않았다. 따라서 이상치 제외 근거까지 재현 가능하다. 출처: https://link.springer.com/article/10.1007/s10450-026-00701-3 §3.3 및 불확도 논의.

Langmuir 등온선의 예시 $\Gamma=\Gamma_{\max}Kp/(1+Kp)$ (Γ mol/kg, K Pa⁻¹)은 후보 모형일 뿐이고 위 기준 등온선이 Langmuir 모형이라는 주장이 아니다. 기준 데이터의 저압/고압 일부를 감추고 측정 불확도와 비교하여 다른 등온식 및 단조성 여부를 판단한다. 이 시험은 평형 저장량/단위·물성 불확도에 관한 E2이며 시간 동역학, ALD 반응 확률 또는 purge 시간은 검증하지 않는다. 기체의 absolute adsorption과 surface excess의 구별도 필요하다. 별도 NIST 기준 흡착제 자료 https://www.nist.gov/mml/fact/reference-isotherm-co2zsm-5 는 ZSM-5의 독립 온도별 비교 후보이다(정확한 크기/개별 라이선스 not found).

### 6.2 촉매 입자: 반응-확산-열 결합 및 유효성 계수

Fathiganjehlou, Peters, Buist, Kuipers (2024), Industrial & Engineering Chemistry Research 63, 17662–17678, https://doi.org/10.1021/acs.iecr.4c01727 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11488479/ , CC BY 4.0. 구형 촉매 내부의 3D 입자 충전 형상 기반 pore network를 사용한 수송·열·반응 문제. 공개 본문 수식 및 그래프를 취득할 수 있으나 정확한 형상 파일/코드 패키지/원시 실험 파일 크기·라이선스 not found. 수치 및 해석해 교차검증 E0/E1로 활용하며 이 논문만으로 실제 촉매 입자 실험 정확도를 승인하지 않는다.

$$
\Phi=R_p\sqrt{k_v/D_{\rm eff}},\qquad
\eta=\frac{3}{\Phi^2}(\Phi\coth\Phi-1).
$$

R_p m(구 반경), k_v s⁻¹(부피 기준 1차 반응), D_eff m²/s, η=실제 전체 반응량/입자 전체가 외부 농도일 때의 반응량. 균질 등온 구형, 일정 D와 외부 농도, 정상상태에서만 해석해가 맞는다. 온도·표면 농도의 공간변화 또는 비선형 반응에 그대로 대입하면 안 된다. 원 논문 식 및 모델: https://doi.org/10.1021/acs.iecr.4c01727 . blind channel에 동일한 1차 선형 sink를 넣은 별도 정답은 $\Phi=L\sqrt{k_v/D}$, $c(x)/c_0=\cosh(\Phi(1-x/L))/\cosh(\Phi)$, $\eta=\tanh\Phi/\Phi$로 직접 유도 가능하다. 여기서 ALD의 $k_v=(P_w/S)(s\bar v/4)(1-\theta)$는 고정 피복률에서의 순간 선형 근사이고, 자기제한 포화 과정 전체에서 상수가 아니다. 두 가지 해석해를 통해 geometry adapter의 길이·면적 정규화 오류를 발견할 수 있다.

### 6.3 실제 형상 변화를 포함한 다기관 수치/실험 벤치마크

Molins, Soulaine, Prasianakis, Abbasi, Poncet, Ladd, Starchenko, Roman, Trebotich, Tchelepi, Steefel (온라인 2020; 지면 2021), Computational Geosciences 25, 1285–1318, https://doi.org/10.1007/s10596-019-09903-x ; https://link.springer.com/article/10.1007/s10596-019-09903-x . CC BY 4.0 공개 논문 및 electronic supplementary material. 정확한 SI 크기/입력 파일 개별 라이선스 not found. 다섯 코드(Chombo-Crunch, OpenFOAM-DBS, lattice Boltzmann, Vortex, dissolFoam)의 비교. Part I은 유동/반응 수송, Part II는 2D 용해 이동경계, Part III는 3D 용해 형상 실험 비교다. 부피/면적/유효 반응률 및 형상을 평가하므로 CVI의 역방향 이동계면 문제에 특히 유용하다. 단, 액상 광물 용해 실험이므로 기체 희박화, ALD s, 석출 시의 표면화학은 별도다. 코드 다섯 개 각각의 재현 패키지 설치 성공 및 원본 3D 실험 이미지 공개 크기는 not found. 출처: https://www.ornl.gov/publication/simulation-mineral-dissolution-pore-scale-evolving-fluid-solid-interfaces-review .

추가 최신 소형 데이터 후보 Wang, Yang, Blunt, Bijeljic (2026), Zenodo v2 https://zenodo.org/records/22844362 : K.xlsx 30.4 kB, R.csv 2.8 kB, 총 33.2 kB; 시간별 정규화 공극률/투과성/유효 반응률 4개 암석 표본 및 대표 시뮬레이션 기록이라는 설명. v1 https://zenodo.org/records/20145309 에는 example_case.zip 25.6 kB를 포함해 총 60 kB, 3개 표본이라고 기재. 라이선스 not found, 실험/합성 열별 분류와 논문 venue not found. 두 버전의 파일/표본 수가 다르므로 섞지 말고 원시 정답의 성격을 확인 후 채택한다. 구조 변화의 자동 검증 포맷을 설계하는 참고이지 현재 실험 합격 증거로는 보류한다.

### 6.4 건조와 증발: 시간·공간·재고를 함께 비교

Chaudhry (2026), DaRUS, “Experimental data for solute redistribution during saline water evaporation in heterogeneous porous media and its imaging using 23Na-MRI”, https://doi.org/10.18419/DARUS-6478 ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-6478 . v1 ZIP 18.5 MB, CC BY 4.0, MD5 642eb1de30e813b43fb1abd91d924175. F36/W3 모래 특성, Na 농도 MRI 보정, 증발 실험 신호, 질량수지 및 처리 파일. 관측 물리량: 질량 손실 g, voxel intensity; 통제값: 농도 mol/L, 공극률, 투과성 m², 수분함량. 절대 오차 막대/행 수는 not found. MRI 신호를 직접 농도로 취급하면 안 되며 보정 자료를 먼저 적용한다. 소금 이온의 액상 이동/침전과 증발을 시험하는 자료로 ALD의 기체-표면 결합과 동일한 화학은 아니다.

Shokri 외 (2008), Water Resources Research 44, https://doi.org/10.1029/2007WR006385 . sand-filled Hele-Shaw cell에서 8 및 40 mm/day의 잠재 증발 조건, 5분마다 0.1 mm 공간 해상도 neutron radiography. 건조전선과 수분 분포 비교 후보; 원시 이미지 공개 묶음 및 라이선스·크기 not found. 기존 gypsum 데이터만으로 해결되지 않는 전선 운동 시험에 이용할 수 있지만 액상 연결 및 모세관 수송을 갖추지 않은 기체 단일 확산 모델로 이 데이터의 전 영역을 맞추도록 요구하지 않는다.

Cremer, Schuetz, Neuweiler, Lehmann, Lehmann (2017), Vadose Zone Journal, https://doi.org/10.2136/vzj2016.10.0092 ; Dryad (2019) https://doi.org/10.5061/dryad.c4m181p . 76.37 MB ZIP, 실험 3–11 등 neutron radiography 및 RGB, FITS 512×512 원자료. 정확한 해당 레코드의 라이선스는 not found. 이는 건조가 아니라 마른 다공체의 물 침투 및 불안정 wetting front 실험이다. 해상도 있는 실측을 이용해 공간 전선·관측연산자·비균질성 처리 구조를 시험할 수 있으나 ALD 혹은 건조 직접 검증이라 부르면 안 된다. 저자 사용 안내에서 background noise 필터링 및 dry reference를 설명하므로 파생 이미지와 원본을 분리한다.

### 6.5 lumen 멸균과 장시간 잔류

물리 수송만의 비교 후보는 NIST TN2279의 H₂O₂–air 계수(§3.1)와 기존 P04의 EO 고분자 잔류 방출 실험이다. Gibson, Matthews, Samuel (1989), Biomaterials 10,343–348, https://doi.org/10.1016/0142-9612(89)90076-8 ; Mendes, Brandão, Silva (2013), Journal of AOAC International 96,33–36, https://doi.org/10.5740/jaoacint.11-506 . 본문·그래프는 물질 내부 확산과 탈착에 관한 비교 후보, 공개 원시 시간열 및 라이선스·크기 not found. 벽이 흡수하는 기체의 purge tail을 검증하는 개념이지만 자유 기체 확산값과 고분자 내부 D를 공유하지 않는다.

별도 실제 lumen 형상 시험의 공개 종단 결과 예: 2026-10-12 온라인 Journal pre-proof, American Journal of Infection Control, https://doi.org/10.1016/j.ajic.2026.10.003 ; 저자 정보 및 원자료 라이선스/바이트 not found. 두 멸균 시스템, 90개 BI 종단 관측의 집계가 제공되며 형상에 따른 실패와 계측 지표의 차이를 보고한다. 본 보고서에서는 안전한 일반화 검증 논점으로만 다루고 해당 장비를 위한 노출/멸균 운전값을 도출하지 않는다. 가스 농도 시계열/벽 손실/생물 반응 상수를 분리할 수 없는 지표 자료라 E4 후보에 한정한다. 완비된 실측 lumen transport+p(t)+벽 반응+농도+불확도 공개 패키지는 not found. 생물학적 결과를 ALD 물성으로 역산하거나 멸균 안전 성능을 판정하지 않는다.

## 7. 노출시간 최적화·공정 레시피 데이터: 물성 자료와 별개

| ID / 자료 | 취득, 크기, 권리 | 재사용 가능성과 알려진 오류 |
|---|---|---|
| O01 aldsim/saturationdataset, Yanguas-Gil & Elam | https://github.com/aldsim/saturationdataset ; MIT(https://github.com/aldsim 의 repo 표시); train/test .npy, PyTorch loader, 배포 크기/정확한 표본 수 not found | 단일 프로파일과 dose로 포화시간 예측. 합성 정답으로 최적화 regression, 실험 물성 아님. README에서 profiles_train_N의 설명이 dose와 중복되므로 실제 ndarray shape/축 확인 필요. 연결 논문의 최종 venue는 not found |
| O02 aldsim/plasmaml | https://github.com/aldsim/plasmaml ; train/test, data/beta/betarec/labels, 크기 및 라이선스 not found | 두 합성 프로파일, 반응·재결합 확률, 포화 배수 학습. 원시 실험 검증 아님. Physics of Plasmas 논문을 대상으로 작성된 repo; 최종 DOI/연도 not found |
| O03 aldopt, Paulson, Yanguas-Gil, Abuomar, Elam (2021), ACS Applied Materials & Interfaces | https://github.com/aldsim/aldopt ; Apache-2.0(https://github.com/aldsim), 크기 not found; 10 및 20점 4차원 LHS CSV, Python 스크립트 | 4 ALD 시스템, 3 최적화 전략(무작위·expert·EI), 노이즈 및 반복 횟수 비교 재현. Python 3.7.6 및 오래된 과학 패키지 고정으로 환경 호환성 주의. 합성 실험을 실제 장비 데이터로 착각 금지. 원 논문 DOI not found |
| O04 ALD on particles, Piechulla, Chen, Goulas, Puurunen, van Ommen (2025 v2) | https://zenodo.org/records/14832687 ; XLSX 90.0 kB, 797개 논문(초판 802), 재배포 라이선스 not found; 연계 preprint https://arxiv.org/abs/2506.17725 | 분말 ALD 관련 문헌 탐색. 영어/DOI/분말 한정; 고정화 입자·펠릿 제외. 개별 원 실험의 조건/정량값 검증 필수; 전체 데이터가 시간열은 아님 |
| O05 ALD parameter DB v2.1, Kim, Kim, Park (2026) | https://zenodo.org/records/22653094 ; 주요 XLSX 227.5 kB, provenance CSV 1.3 MB, gold 30.5 kB, 별도 relation gold 23.8 kB, 총 바이트 not found; 데이터 라이선스 not found, 별도 추출 코드 MIT로 레코드에 명시 | 12,945 색인→1,706 본문 파싱→1,050 ALD 언급→597개 논문에서 3,886 값. 조건 찾기/출처 연결. 직접 물성 실험 아님. gold 정렬 오류가 수정된 버전 필요 |
| O06 ALD/E Schema-Miner v4, Sadruddin, D'Souza, Poupaki, Watkins, Babaei Giglou, Rula, Karasulu, Auer, Mackus, Kessels (2026) | https://zenodo.org/records/21772766 ; 실험 및 시뮬레이션 JSON schema, 전체 크기/라이선스 not found | 공통 입력 스키마의 필드 비교 참고. 숫자 물성·실험 정답은 아님. LLM 추출 스키마의 완전성 독립 확인 필요 |

O05의 중요한 결함은 레코드 자체가 공개한 평가용 answer key 오류다. 구 gold에서 84 held-out 중 23 논문이 다른 논문의 정답과 맞춰졌고 수정 후 83개 논문, 477 gold fields가 되었다. 3,886 추출값 중 원 논문에 위치가 다시 확인된 비율 93.8%, 원문 또는 단위가 붙은 수치와 직접 일치한 비율 75.4%는 출처 위치의 지표이지 물리적으로 옳은 값의 비율이 아니다. 저자의 corrected gold와 provenance_spans를 함께 내려받아 DOI·필드·수치·조건을 원문 확인하도록 한다. 원문 출판사 라이선스로 전체 본문 재배포 금지라는 안내도 있다. 특히 동일 논문에 서로 다른 recipe가 있을 때 단순 논문당 필드 합치기는 잘못된 조건 조합을 만들 수 있다. 출처: https://zenodo.org/records/22653094 . 이 자료는 공통 물리 엔진의 레시피 입력 및 지식 출처 필드 테스트에 유용하나 solver 정확도는 검증하지 않는다.

ALD HAR 노출·퍼지의 독립 실험 정답을 공통 데이터로 사용한 공개 대회, 순위표 및 표준 scoring script: not found. O01~O03은 과제/재현 코드이지 실제 대회가 아니다. 촉매/광물의 Molins benchmark는 다중 코드 비교이며 정식 ALD 대회가 아니다. 공통 엔진에서 자체 leaderboard를 만들 경우 E0~E4의 점수를 분리할 것.

## 8. 실제 도입 계약: 자료를 사용할 수 있게 만드는 최소 스키마

### 8.1 파일과 계보

제안하는 manifest의 필드는 다음과 같다. 기존 엔진의 내부 코드/파일 수정이 아니라 신규 검증 자산 설계안이다.

    case_id, source_url, doi, source_version, retrieved_at, license,
    evidence_type (analytic / simulation / experimental / inferred),
    original_file_name, hash_algorithm, hash, units_original, units_si,
    geometry_id, geometry_roles, topology, dimension_convention,
    temperature_trace, total_pressure, partial_pressure_trace, flow_trace,
    species, surface_termination, cycle, initial_surface_state,
    independently_measured_parameters, fitted_parameters, assumed_parameters,
    calibration_case_ids, validation_case_ids, shared_lineage_id,
    observation_type, measurement_operator, error_model,
    preprocessing_version, exclusion_mask, uncertainty_kind, uncertainty_value,
    endpoint_definition, preregistered_acceptance, code_version, seed,
    checkpoint_id, result, status

예: A01과 A02 sample 8은 shared_lineage_id 동일. A03/A04/C01은 Ylilammi-DRM 계보. C02/C03의 저자 모형이 연결되는 경우 공통 물리 가정을 메모한다. 원시 파일을 그대로 보존하고 normalized 데이터와 digitized 그림에서 추출한 데이터를 다른 경로로 저장한다. 물성의 근거가 없으면 0이나 기본값을 입력하지 않고 not found 및 실행 불가/범위 민감도 중 하나를 명시한다. 파일별 라이선스 및 체크섬 요구의 근거가 되는 예시: https://zenodo.org/records/6997243 ; https://zenodo.org/records/22653094 ; https://doi.org/10.18419/DARUS-6478 .

### 8.2 관측량과 점수의 정확한 정의

아래는 프로젝트 제안이다. 논문이 이 점수의 특정 허용값을 규정한다는 뜻이 아니다.

- 표면 피복률 θ=점유 사이트 수/해당 시점의 총 반응 사이트 수, 무차원. 막 두께 h와 항상 선형이라고 가정하지 않는다. 측정한 h_sat와 조건 일치 시 정규화 $\tilde h=h/h_{\rm sat}$.
- x₅₀=정규화 두께가 0.5로 내려가는 최초 위치(전선 보간, m). 여러 교차가 있거나 입구 overshoot가 있으면 모호 플래그. x₅₀/H 무차원. 마스크/영점 정렬을 사전 확정.
- profile RMSE $\sqrt{\sum_{i=1}^n(h_i^{pred}-h_i^{obs})^2/n}$ [m 또는 nm]; n=마스크 이후 실제 비교 위치 수. 관측기가 평균내는 공간 footprint를 simulation에 적용할 것. 불확도가 있는 경우 가중 오차/공분산을 별도 적용.
- 보존 오차 $\delta_n=N_{\rm in}-N_{\rm out}-\Delta N_{\rm gas}-\Delta N_{\rm stored}-N_{\rm reaction}$ [mol], 반응/저장 중복 계상 금지. 비교 무차원 오차는 사전 지정 양의 몰 기준량으로 나눈다.
- 퍼지 끝단 기준 $c(L,t)/c_{\rm ref}\le\epsilon_L$ 및 전체 재고 기준 $N_g(t)/N_{g,ref}\le\epsilon_N$을 구별; 흡착 재고 중 방출 가능한 부분과 성장 고체는 별도. 시작 시점 c_ref, N_ref가 0인 경우 분모가 유효하지 않음.
- exposure의 성공 여부는 목표 위치 또는 전체 활성면의 최소 피복률/막두께 요구값으로 판단하고, 목표값과 시간은 해당 공정 요구에 따라 결정.
- 열 결합은 반응량 대비 적분 발열 Q [J] 및 시간별 T [K]를 독립 비교. 실제 고체 온도 신호가 없으면 열원만 비교 통과했다고 표시.

A01–A04에서 두께 관측 근거: https://doi.org/10.1039/D0CP03358H ; https://zenodo.org/records/6997243 . 분광과 표면 상태 근거: https://doi.org/10.1021/acs.jpcc.9b11291 . 열량 근거: https://doi.org/10.1021/jacs.2c05460 . 정의에서 얻은 수학적 관계 및 점수의 채택은 본 조사자의 제안이다.

### 8.3 독립 실험 수용 판정

실험 보고서가 $U_{k=2}$를 주면 k=2 확장불확도인지, 표준편차인지, CI인지 구별한다. NIST 제올라이트의 기준 등온선처럼 관측 불확도가 주어진 경우에만 그 정보를 사용하는 사전 판정식을 정의할 수 있다. 예: 예측 오차 $\Delta y_i$와 수치·입력·실측의 독립 표준불확도를 전파하여 $u_c^2=u_{\rm num}^2+u_{\rm input}^2+u_{\rm obs}^2$; 상관관계가 있다면 공분산항을 추가. 확장불확도를 그대로 표준편차로 쓰지 않는다. 데이터셋 전체 다중 비교, 공간 상관, 실제 제품 허용오차는 별도 고려한다. NIST의 데이터 자체에서 나온 불확도는 §6.1 참조, https://doi.org/10.1007/s10450-026-00701-3 . 이 시험에 사용할 통과 확률, RMS 허용값, 몇 건을 통과해야 성숙도 점수를 높이는지는 사전 판정 계약이 아직 필요하므로 not found. 조사자가 새로운 합격률을 임의 지정하지 않는다.

동일 프로파일의 점을 랜덤 train/test로 나누지 않는다. 독립 조건(새 펄스/온도/반응물/실험실/기하)을 통째로 가리고 모델을 동결한다. A01의 표본 8을 사용해 s를 얻은 경우 그 표본은 calibration만. 같은 연구팀의 다른 sample은 조건 holdout일 수 있지만 타 실험실 독립 재현과 별도 표기한다. 모든 holdout에 압력·입구 조건이 빠진 경우, 그 값을 다시 맞추면 예측이 아닌 역문제다.

## 9. 제안하는 최소 시험 팩

| 순서/팩 | 입력·정답 | 합격시키려는 계층 | 채택 전 한계 |
|---|---|---|---|
| T01 E0 평면/막힌 관로 | §4.2 평면 지수해, §5.2 순수 확산 eigenmode, §6.2 선형 반응해 | 단위, 시간, 초기·경계조건, checkpoint·replay, 보존 | 물성 정확도 아님 |
| T02 E1 10곡선 | A04 10 CSV/기준 metadata, C01 독립 실행 | D, s, q, 온도, 펄스 변화 모델 | 기존 논문과 동일 모델; 실험 아님 |
| T03 E1 독립 수송 | C02 및 C03 via/trench, C08 전달확률, C07 transition | 분자류/transition 선택, 각도/벽 반사 | 실험 정답 별도 |
| T04 E2 확산 | NIST TN2279 Table1a H₂O–N₂/H₂O₂–air 등 | property import, 단위·T,p 범위 | TMA 등 직접 데이터 부족 |
| T05 E2 표면/저장 | Sperling IR, Strempel mass, NIST 13X 등온선 | 사이트 상태, mass balance, 평형 불확도 | IR 원시/압력 신호 미확보, 13X는 equilibrium |
| T06 E3 HAR | A01/A02: sample 8 및 확보 가능한 별도 조건 | 정규화 두께 및 침투 거리 | 미보정 실험용 s와 p(t) 부족; 반복 원자료 부족 |
| T07 E3 CVI | A06 S2/S5 및 조건별 curve | 비포화 성장, 표면 염소 상태, 온도/조성 민감도 | 원시 파일과 독립 s 미확보, 본문 접근 제한 |
| T08 E1 공급/열원 E2 | C05 cross-flow, Bielinski 및 Lownsbury 열 | 공급 p(t), 반응별 적분 열 | 열+HAR 동시 실측 없음 |
| T09 3D/도메인 교차 | OpenPNM, Fathiganjehlou, Molins, ViennaPS, DaRUS | 임의 분기, moving boundary, 상태 소유권, 공간 관측 | 기체 화학의 직접 검증 아님 |
| T10 E4 운영 종단 | O01/O03 최적화 시험 후 계측된 공급·잔류·막 두께 동시 확보 | 실제 제안 노출/퍼지 시간 | 완비 공개 실측 패키지 not found; 새 실험 필요 |

팩의 취득 원문: T01 https://machball.readthedocs.io/en/latest/apidocs/aldmodels.html ; T02 https://zenodo.org/records/6997243 ; T03 https://zenodo.org/records/7844551 ; https://github.com/aldsim/machball ; https://github.com/sparta/sparta ; T04 https://doi.org/10.6028/NIST.TN.2279 ; T05 https://doi.org/10.1021/acs.jpcc.9b11291 ; https://doi.org/10.3390/nano8060365 ; https://doi.org/10.1007/s10450-026-00701-3 ; T06 https://doi.org/10.5281/zenodo.3974438 ; https://doi.org/10.1039/D0CP03358H ; T07 https://doi.org/10.1021/acsaenm.5c00519 ; T08 https://github.com/aldsim/aldFoam ; https://doi.org/10.1021/jacs.2c05460 ; https://doi.org/10.1021/acs.chemmater.7b01491 ; T09 https://github.com/PMEAL/OpenPNM ; https://doi.org/10.1021/acs.iecr.4c01727 ; https://doi.org/10.1007/s10596-019-09903-x ; https://github.com/ViennaTools/ViennaPS ; https://doi.org/10.18419/DARUS-6478 ; T10 https://github.com/aldsim/saturationdataset ; https://github.com/aldsim/aldopt .

구현 우선순위 제안: 현재 constant-section solver를 교체하기보다 T01/T02/T04를 먼저 봉인하고 T05의 독립 자료를 들여온다. 다음 C03/C06으로 형상 선택을 검증하고 T06를 동결 조건으로 실행한다. 이후 T07/T08/T09를 확장한다. 공정별 모델 어댑터는 표면 반응/열량/재료 및 공급 데이터의 출처를 담당하고 공통 엔진은 보존, 수치 수렴, 관측연산자, 단위, 체크포인트를 담당한다.

### 남은 명시적 공백 및 조사 한계

1. 여러 전구체–운반기체의 독립 실측 확산계수(TMA/N₂ 등), 피복률별 독립 sticking 및 절대 포화 dose와 불확도: not found.
2. 실제 HAR 내부의 노출 및 퍼지 중 농도 시계열, 표면 반응열과 국소 온도 및 입구 p(t)를 동시에 제공하는 공개 실험 패키지: not found.
3. 다양한 3D CAD 형상에서 전구체·화학종·경계조건이 완전한 독립 실측 벤치마크 및 ALD 공통 공개 경쟁 대회: not found.
4. 일부 Zenodo 직접 접근 제한, 구 논문 원시 행 수/라이선스 미확인, 그림 추출 오차 미산정. 해당 항목을 자동 채택하지 않는다. 모든 후보 프로그램을 설치·실행한 것은 아니므로 설치 성공과 코드 비교 결과는 아직 판정하지 않는다.
5. 기존 일반 보고서에서 원문과 중복되는 ALD 이론/물성은 자료의 검증 용도를 명확히 하기 위해 필요한 최소 범위로만 가져왔으며, 데이터 출처·라이선스·코드 레퍼런스·비반도체 시험을 새로 중심화했다.
6. 추천 등급, 단계, metric, E0 정답의 유도, 시험 순서는 본 조사자의 제안이며 프로젝트가 승인한 새 기준이 아니다. 기존 자체 성숙도 65/100이나 독립 실험 승인 수를 이번 문헌 조사만으로 상향하지 않는다.

## 10. 이 시각이 우리 공통 물리 엔진에 바꾸는 것

| 권고 / 변경점 | 뒷받침 출처 |
|---|---|
| 500 nm 채널의 10개 CSV로 9축 모델 회귀시험을 먼저 구축; 합성 자료와 실측 자산 분리 | https://zenodo.org/records/6997243 ; https://doi.org/10.5281/zenodo.3974438 |
| DReaM-ALD와 DRM-ALD-Arts 및 Machball로 수송/표면 반응을 서로 비교; MIT/BSD 활용 검토 | https://github.com/Aalto-Puurunen/dream-ald ; https://github.com/Aalto-Puurunen/drm-ald-arts ; https://github.com/aldsim/machball |
| 독립 기체 D, 표면 물성, 불확도 필드를 분리하고 수치와 근거 유형을 기록 | https://doi.org/10.6028/NIST.TN.2279 ; https://doi.org/10.1021/acs.jpcc.9b11291 |
| 측정 불확도까지 포함하는 첫 평형 흡착 교차시험을 NIST 13X로 구성 | https://doi.org/10.1007/s10450-026-00701-3 ; https://adsorption.nist.gov/isodb/index.php#apis |
| 분말의 질량/표면적/사이클 상태 변화를 통해 표면 adapter의 도메인 독립성 검증 | https://doi.org/10.3390/nano8060365 |
| 가변 형상·분기·Kn 전이의 레퍼런스 비교 계층 추가 | https://github.com/PMEAL/OpenPNM ; https://github.com/ViennaTools/ViennaPS ; https://github.com/sparta/sparta ; https://cds.cern.ch/record/1967008?ln=en |
| ALD와 CVI를 자기제한/비자기제한으로 분리; geometry update를 반응 수지와 결합 | https://doi.org/10.1021/acsaenm.5c00519 ; https://doi.org/10.1007/s10596-019-09903-x |
| time-varying supply를 별도 상태로 연결; reactor CFD는 독립 계산 비교에 사용 | https://github.com/aldsim/aldFoam ; https://doi.org/10.1116/6.0001212 |
| 발열은 단위와 반응량 기준을 보존해 측정된 열원부터 검증 | https://doi.org/10.1021/jacs.2c05460 ; https://doi.org/10.1021/acs.chemmater.7b01491 |
| 노출/퍼지를 별도 종료조건으로 만들고 실측 없이 퍼지 합격 선언 금지 | https://doi.org/10.1063/1.5028178 ; https://doi.org/10.1116/6.0001212 ; §5.2 직접 유도 정답 |
| 레시피 DB와 최적화 패키지는 후보 탐색만, 검증 답안 계보 및 수정 이력을 보존 | https://zenodo.org/records/22653094 ; https://github.com/aldsim/aldopt ; https://github.com/aldsim/saturationdataset |
| 건조·흡착·촉매에 공통 보존/관측/체크포인트 코드를 적용하되 화학 물성은 이식하지 않음 | https://doi.org/10.18419/DARUS-6478 ; https://doi.org/10.1021/acs.iecr.4c01727 ; https://doi.org/10.1007/s10450-026-00701-3 |
