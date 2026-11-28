---
id: S115-webgpt-data
question_id: S115
domain: semiconductor-processes
source: webgpt-data
title: 와이어 본딩의 접합 강도와 공정창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WIRE_BOND 행의 공정 모델·실측 연결 한계
---
# S115 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S115 연구 보고서 — 와이어 본딩 강도 공정창: 공개 데이터, 벤치마크, 오픈소스 및 재현성

조사일: 2026-11-29. 대상: 반도체 후공정의 미세 열초음파 ball/stitch 접합. 초음파 Al/Cu heavy wedge 접합은 별도 검증 프로파일로 다룬다. 목적은 새로운 기구론의 총설이 아니라, 기존에 제안된 축약 모델을 실제 데이터로 시험할 수 있는지 판별하고 재현 가능한 증거 묶음을 선정하는 것이다.

선행 조사: GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S115/webgpt.md 를 GitHub 연결로 읽었다(blob SHA b88c3df50fb91c89927d256d989fe6a27fef540d). 해당 보고서에는 Shah의 계면 마찰 계측, Mayer–Schwizer의 성장식, van Gogh 등의 산화막 마모식, Zhou 2023의 20행 측정, NASA 2023의 신뢰성 자료, 시험 표준 및 제안 손상 모델이 이미 있다. 본 보고서는 이를 반복하지 않고 새로운 NBS 비교실험, 재료경화 지도, 시험 하중–변위 자료, NASA 후속 이미지 갤러리, DoE/전이학습 연구, 수치 검증 도구 및 공개 저장소의 접근성에 집중한다.

판정 표기: [확립] 해당 문헌이 실제 보고한 시험/정의 또는 수학적 항등식; [관행] 해당 장비·방법에 적용된 관행; [조건부] 해석 및 전이 가능성에 제한이 있음; [제안] 우리 검증 라이브러리의 설계. **not found**는 이번 검색에서 확인하지 못한 항목이지 자료의 부재를 증명하는 말이 아니다. 링크를 통한 공개 열람, 명시적 재사용 라이선스, 기계 판독 가능한 원자료, 실행 가능한 코드, 독립 물리 검증을 각각 구분한다.

## 0. 결론: 모델보다 먼저 증거의 종류를 분리한다

**공정 레시피 이력 → 형성 및 과잉 손상 → pull/shear 최대 하중 및 파단 위치**를 모두 연결하고 독립 계수, 시편별 측정 불확도, 재사용 라이선스까지 갖춘 공개 벤치마크/경진대회/코드 패키지는 **not found**.

그 대신 다음의 서로 다른 증거를 결합할 수 있다. 이것은 데이터 행을 서로 붙여 하나의 학습 데이터셋으로 만드는 것이 아니라 각 물리 블록에 독립적인 시험 계약을 붙이는 것이다.

| 우선순위 | 새로 확인한 자원 | 얻을 수 있는 검증 | 금지할 해석 |
|---|---|---|---|
| P0 | NBS SP 400-19 §9.2, Fig. 36 | 변형에 따라 pull과 shear의 방향이 달라지는지, heel과 접합면 경쟁 파단 구조 | 미세 Cu ball의 계수 추정; 실제 초음파 공정창 전역 검증 | 
| P0 | Kuttler, Wittler, Schneider-Ramelow 2024 | 동일 구경 두 Al 재료의 shear, 잔류물 코드, 독립 압입 경도와 변형/조직 지도 | shear code를 접합 면적 또는 수명으로 직접 환산 |
| P1 | Sun 등 2023 | 시험단계의 pull/shear 하중–변위, 파단 위치와 FEM 비교의 재현 후보 | 레시피→접합 성장의 검증 |
| P1 | NASA NEPP 2025 후속 이미지 갤러리 | 단면 형상/손상 이미지, pad splash와 균열의 관찰값 분리 | 이미지 존재만으로 강도 계수 확정 |
| P1 | Hesse 등 2022 | 제약된 레시피 탐색과 공정능력 지표, 공개 비교 그림 | 최적화 성능을 물리 모델 검증으로 승격 |
| P2 | Buchner 등 2025/2026 | DoE 및 장비 변경별 검증 계약을 설계할 연구 사례 | 비공개 원자료가 공개 다운로드 가능하다고 표시 |
| P2 | TUM 배터리 와이어 접촉 결함 자료 | 접합 파단 상태를 전기 시험으로 전달하는 별도 시스템 모델 | 반도체 접합 강도 자체를 입증 |
| 도구 | WebPlotDigitizer, SciPy, FEniCS/COMET | 그림 추출, 수치 적분/피팅, 파단 시험 연산자 검증 | 도구가 있다는 이유만으로 물리 계수 또는 정확도 입증 |

근거 URL(위 표 순서): https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-19.pdf ; https://doi.org/10.1007/s11664-024-11131-8 ; https://doi.org/10.3390/mi14091695 ; https://nepp.nasa.gov/pages/cu_wirebond/ ; https://nepp.nasa.gov/etw/talks/14-AUG-THUR/1210-DelCastillo-Copper-Wire-v4-CL25-3074.pdf ; https://www.scitepress.org/PublishedPapers/2022/108066/ ; https://doi.org/10.1007/s10845-025-02615-3 ; https://doi.org/10.1007/s00170-025-17356-z ; https://data.europa.eu/data/datasets/10-14459-2023mp1715739?locale=en ; https://github.com/automeris-io/WebPlotDigitizer ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html ; https://bleyerj.github.io/comet-fenicsx/tours/interfaces/intrinsic_czm/intrinsic_czm.html .

## 1. 자원 채택 기준과 조사 범위

[제안] 자원마다 다음 수준을 별도로 등록한다.

- E0: 공개 서지/초록뿐.
- E1: 공개 원문 안의 수치, 그림, 파단 사진(추출 필요).
- E2: 개별 시편별 원자료 파일, 조건·단위·식별자, 명시적 이용 조건.
- E3: 데이터와 소스, 환경, 고정 split 및 실행 명령이 있는 재현 패키지.
- E4: 모델 개발에 노출되지 않은 독립 실험, 입력 이력과 불확도, 사전 수용 오차 및 판정.

E0~E4는 이 보고서에서 정의한 증거 분류이며 공인 성숙도 규격이 아니다. 라이선스 상태(공개 열람/CC BY/오픈소스/별도 허가 필요/불명)는 별도 필드다. 데이터 양이 많거나 논문이 공개됐다고 자동으로 E2/E3가 되지 않는다.

검색 범위: wire bonding / thermosonic ball bond / ultrasonic wedge / wire pull / bond shear / failure location / raw data / dataset / code / benchmark / competition 등의 조합으로 Zenodo, Mendeley Data, Figshare, GitHub, 대학 저장소, NIST/NASA, Springer, MDPI, Paderborn, 중국 학술지의 자료를 검색했다. IEEE DataPort는 접근 제한이 있었고, 일부 출판사/PMC에서는 403, 429 또는 CAPTCHA가 나타났다. 검색 결과에 노출된 내용만 확인된 경우에는 명시한다. 실제 다운로드·압축 해제 및 모든 파일의 개별 해시는 이번 조사에서 수행하지 않았다. 공개 자료의 데이터셋 단위 라이선스·파일 수·바이트 수가 확인되지 않으면 not found로 기록한다.

[제안] 검색의 부정 대조군: https://zenodo.org/records/18911937 (Junlin Liu, 2026, Code Data; 금속 결합 및 machine-learning potential용 학습/시험 자료, 총 402.3 MB로 기재)와 같이 제목에 bond strength가 있는 자료라도 반도체 wire bonding 레시피–시험 하중 라벨이 확인되지 않으면 제외한다. 범용 adhesive lap shear, wafer direct bonding, PCB 사진, macro ultrasonic seam weld도 동일한 이유로 강도 모델 데이터에서 제외한다.

## 2. (d) 우선 수집할 새 공개 시험 자료

### 2.1 WB-E01 — NBS/Sandia 알루미늄 미세 웨지: pull과 shear를 독립적으로 비교한 실험

**서지와 위치:** W. Murray Bullis, 1976, Semiconductor Measurement Technology, NBS Special Publication 400-19, §9.2, printed p. 51, Fig. 36; 이 절의 작성자 G. G. Harman과 C. A. Cannon. https://doi.org/10.6028/NBS.SP.400-19 ; https://www.nist.gov/publications/semiconductor-measurement-technology-6 ; 원문 PDF https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-19.pdf .

[확립: 해당 실험] 25 µm Al wire를 산화 Si 위에 전자빔 증착한 약 800 nm Al 박막(패드 한 변 0.127 mm, 피치 0.254 mm)에 초음파 접합했다. 변형 정도를 달리한 3개 그룹, 각각 약 40개 루프; 루프 양단에 접합점이 있으며 절반을 중앙에서 먼저 당긴 뒤 접합부의 전단 하중을 측정했다. 첫 접합의 heel에서 파단하도록 의도적으로 설계되었다. 루프 높이/접합 간격 비율 0.3. 따라서 일반 ball/stitch의 임의 hook 위치와 다르다. 출처: §9.2, 위 PDF.

Fig. 36의 개략 판독값은 다음과 같다. 원 숫자표가 아니며, 이번 웹 검색에서 얻은 그림 판독 근사치이다. 실제 PDF 스크린샷 도구 호출은 실패했으므로 정밀 디지타이징을 완료했다고 주장하지 않는다. 특히 오차막대의 정확한 수치는 not found.

| 변형/와이어 지름(그림의 무차원 축) | Pull 평균, gf(약) | Pull 전 shear 평균, gf(약) | Pull 후 shear 평균, gf(약) |
|---:|---:|---:|---:|
| 1.4 | 8 | 14–15 | 16 |
| 1.8 | 8 | 20 | 19 |
| 2.8 | 5 | 24 | 25 |

출처: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-19.pdf (Fig. 36). 그림의 막대는 약 20개 접합의 표본 표준편차로 설명되며, 센서 자체의 교정 불확도와 다르다. 약 40 loops × 3 groups는 시편 설계 규모이지 위 표의 관측량이 120개 독립 pull/shear 쌍이라는 뜻이 아니다.

[조건부] 해당 연구는 높은 변형에서 heel 약화와 용접 면적 증가를 설명으로 제시한다. 이것은 현대 Cu/Al 볼 및 모든 전단시험에 적용되는 일반 법칙은 아니다. 특히 Kuttler 2024는 전단시험 자체의 재료 변형이 결과를 바꿀 수 있음을 보였다(아래 §2.2). 두 자료를 함께 회귀시험으로 써서 단일 strength 스칼라를 반증하는 것이 목표다.

접근: NIST DOI 또는 PDF를 다운로드, §9.2/Fig. 36을 캡처, 축을 보정해 데이터와 막대를 별도로 추출. 이용 조건: 미국 NBS 정부 발행물로 공개 접근 가능; 데이터 자체의 별도 기계판독 라이선스 또는 제3자 제공 그림의 포괄 허가 not found. 공개 열람만으로 모든 외부 저작물의 재배포가 허용된다고 단정하지 않는다. 크기: 3 변형 그룹/각 약 40 loops; 그림 요약 외 개별 시편 파일 및 바이트 크기 not found. 계측기: 정밀 전단시험기를 사용했다고 보고; 해당 실험에서 사용된 센서 교정 인증서/개별 불확도 not found. 수직력, 실제 US 진폭/주파수/시간 이력의 그룹별 레시피 not found.

**검증 계약 WB-E01:** 변형을 외부에서 공급하고, 예측 모델이 동일 조건에서 낮은 변형 대비 높은 변형의 pull 감소 및 shear 증가를 재현하는지 비교. 예측 오차는 gf 원단위를 N 또는 mN으로 변환하여 각각 계산한다. 이것은 공정 입력으로부터의 변형 예측 검증이 아니라 관측된 변형→경쟁 파단의 방향성 검사다. 공개 그림을 본 상태이므로 신규 blind test로 세지 않는다.

### 2.2 WB-E02 — 독립 경도와 shear 경로의 재료별 비교

**서지:** Simon Kuttler, Olaf Wittler, Martin Schneider-Ramelow (2024), Behavior of Different Ultrasonically Bonded Aluminum Heavy Wires in the Shear Test, Journal of Electronic Materials 53, 5479–5485, https://doi.org/10.1007/s11664-024-11131-8 . 기관 공개 사본 https://depositonce.tu-berlin.de/items/9c5a6256-f1c2-48cf-a351-43fbb256ee4a (2.02 MB PDF), 발행자 HTML https://link.springer.com/article/10.1007/s11664-024-11131-8 .

[확립: 해당 실험] 300 µm Al H11과 AlMg0.5를 CW008A Cu sheet에 wedge–wedge 접합. 80 kHz Orthodyne 3600, V-groove 공구; XYZTEC Sigma, 10 kgf shear sensor, 전단 높이 30 µm, 속도 250 µm/s. 발행자 Methods의 Wire Bonding and Shear Testing, Fig. 1 및 Results의 Figs. 3–10 참조.

| 항목 | Al H11 | AlMg0.5 |
|---|---:|---:|
| 초음파 기계 표시값, digits | 90 | 130 |
| 본딩 수직력 지령, cN | 800 | 750 |
| 총 본딩 시간, ms | 105 | 105 |
| 평균 wedge width / wire diameter (10 wedges 평가) | 1.29 | 1.34 |
| 평균 최대 shear, cN | 1358 | 1676 |
| 위 하중의 SI 환산, N | 13.58 | 16.76 |
| DVS shear code(논문 보고값) | 4 | 4 |
| 원 와이어 압입 경도, GPa, 평균 ± 표준편차 | 0.28 ± 0.01 | 0.38 ± 0.01 |

출처: https://doi.org/10.1007/s11664-024-11131-8 , Methods 및 Results. 1 cN = 0.01 N은 SI 접두어 정의. 압입 경도는 undeformed wire 단면에서 재료별 100회 압입 측정, 깊이 0.7–0.9 µm; 격자 간격 10 × 10 µm². 압입점 수는 독립 본딩 시편 수와 동일하지 않다.

[확립/조건부] Figs. 3–4는 접합 후 경도 분포, Fig. 5는 Al H11의 전단 진행(60, 110, 150 µm), Fig. 6은 AlMg0.5의 100 µm 진행, Figs. 7–10은 독립 압축 및 조직과 비교. 두 재료의 가공경화/연화 경향이 다르며 저자는 전단 잔류 코드의 과대/과소 해석 가능성을 제시한다. 실제 계면 균열이 없는 중단 시편에서 경도 변화가 관찰되었다고 보고한다. 이 결과는 경도 저하를 자동으로 균열 손상 변수로 변환하는 접근의 반례다. 출처 동일 논문.

DVS 코드에 대해 이 논문이 사용한 관측 정의:

$$
X=100\frac{A_{\rm remnant}}{A_{\rm wedge}}\quad[\%],
\qquad A_{\rm remnant},A_{\rm wedge}\ [m^2].
$$

| 코드 | 논문의 잔류 면적 비율 X |
|---|---|
| 1 | 0 ≤ X < 25% |
| 2 | 25 ≤ X < 50% |
| 3 | 50 ≤ X < 75% |
| 4 | 75 ≤ X < 100% |

출처: https://link.springer.com/article/10.1007/s11664-024-11131-8 (Methods; 논문이 제시한 경계 그대로). X=100%에 대한 규격 원문 처리 및 정확한 DVS 최신 전문: not found. X는 시험 이후 잔류물 면적의 비율이며 형성 순간의 접합 분율과 동일시하지 않는다.

접근 및 라이선스: 위 HTML 및 대학 PDF; 논문 CC BY 4.0, 별도 표시된 외부 자료 예외 https://creativecommons.org/licenses/by/4.0/ . 개별 10개 wedge의 원 하중, 변위 파형, 코드별 정확한 분포, 100개 압입점의 기계 판독 파일 및 코드 저장소: not found. 실제 센서 교정 불확도, 개별 pull, 물리 진폭(m), 공정 이력: not found. 장비의 10 kgf 표기는 센서 범위이며 정확도가 아니다.

**검증 계약:** 재료 프로파일별 평균 shear와 경도 통계는 보조 관측량으로 채택하되, 이 논문의 숫자만으로 \(\beta\) 또는 마찰 계수, 과잉 US 손상률을 독립 추정하지 않는다. 수치 모델에서 shear 결과가 인터페이스뿐 아니라 와이어 변형/시험 조건에도 의존하도록 시험 연산자를 분리한다. 공개된 두 평균은 이미 관찰했으므로 독립 신규 시험용으로 사용하지 않는다.

### 2.3 WB-E03 — 금선 자동차 센서 pull/shear 시험 연산자 검증 자료

**서지:** Yameng Sun, Kun Ma, Yifan Song, Tongtong Zi, Xun Liu, Zheng Feng, Yang Zhou, Sheng Liu (2023), Failure Analysis for Gold Wire Bonding of Sensor Packaging Based on Experimental and Numerical Methods, Micromachines 14(9), 1695, https://doi.org/10.3390/mi14091695 ; https://pubmed.ncbi.nlm.nih.gov/37763858/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10535198/ .

공개 논문의 Figure 5(pull 파단력 분포), Figure 7(실험 파단 위치와 모델의 응력 진행), Figure 8(pull 하중–변위 실험과 FEM 비교)이 우선 추출 대상이다. 저자들이 pull 및 shear 시험의 하중 위치가 파단에 미치는 영향을 분석했다는 점은 초록과 논문 그림 목록에서 확인했다. https://www.mdpi.com/2072-666X/14/9/1695 .

이용 및 크기: 공개 논문/PMC에서 그림 접근 가능(이번 조사 중 출판사 원문 429 및 PMC CAPTCHA 발생). 논문의 Data Availability Statement는 합리적인 요청 시 교신저자가 지원하는 형태다. 개별 curve 파일의 공개 다운로드 URL, 수, 시편별 측정 불확도, 원 데이터 라이선스, FEM 입력 덱/코드, 정확한 shear 그림의 수치 좌표: not found. 출판 논문의 공개 열람 상태와 원자료 재배포 조건은 별개. 해당 데이터의 실제 다운로드 및 재현은 미수행.

[제안] 공정의 \(\gamma,D\)를 고정한 채, pull hook 위치와 shear 접촉 높이를 변경할 때 예측 최대 힘과 파단 위치가 실측과 같은 방향으로 움직이는지를 시험한다. 이때 Figure 8의 곡선은 피팅이 아니라 외부 비교용으로 별도 보관할 수 있다. 이미 저자가 본 실험 데이터를 보고 만든 FEM 결과를 정답 데이터로 대체하면 순환 검증이므로, curve의 experimental과 FEM series를 다른 observation_kind로 등록한다. 저자의 전체 모델을 실행 가능한 오픈소스로 확보했다는 근거는 not found.

### 2.4 WB-E04 — 새로운 패드/기판의 pull 및 파단 모드 경계 사례

**서지:** Characterization of Wire-Bonding on LDS Materials and HF-PCBs for High-Frequency Applications (2022), Journal of Manufacturing and Materials Processing 6(1), 9, https://doi.org/10.3390/jmmp6010009 ; https://www.mdpi.com/2504-4494/6/1/9 . 접근 제한 때문에 전체 저자 성명과 도표의 정밀 재판독은 이번 조사에서 확인하지 못했다(not found; 출판자 페이지 참조).

[확립: 해당 실험] §2.5에서는 Au ball–wedge 접합의 pull, 표면 거칠기 및 파단 코드 관측을 설명한다. 30개 와이어를 한 묶음으로 한 12개 위치, 100 µm pitch, 볼–웨지 거리 800 µm, 루프 높이 200 µm; Dage 4000 plus, WP100, 70 µm hook. 거친 표면에서 전단 공구의 높이/기계적 걸림이 실제 접합강도에 섞이는 문제 때문에 shear 적용에 제한을 보고했다. Figure 11은 stitch-on-ball 적용 후 heel 파단의 관찰 예이다. 출처 동일 URL.

웨지 조건 개선 사례에서 US time 30→60 ms, power 200→110 digits, bond force 15→40 cF(원문 단위); 후속 조건에서 60→80 ms, 110→120 digits, 40→15 cF, 마지막 time 80→100 ms 변경. 이 숫자는 서로 다른 실험 단계이지 전체 실험 설계의 물리 단위 범위를 뜻하지 않는다. cF 표기의 SI 정의는 이번 조사에서 not found, 임의로 N 변환하지 않는다. 자세한 조건과 pull 결과는 논문 본문. 저자가 raw data는 요청 시 제공한다고 밝혔으며 전체 원자료 및 재사용 라이선스 not found.

검증 대상: 패드 거칠기·기판 재료와 2차 접합의 관측 한계. 원 데이터 없이 전체 공정창 회귀는 불가. 특히 ball과 stitch의 실패 원인을 한 strength 값으로 합치는 구현을 거부하는 사례. 해당 관찰의 출처는 위 논문; 이 해석은 제안.

### 2.5 WB-E05 — NASA NEPP copper wirebond 이미지 갤러리(2025 후속)

**서지:** Linda Del Castillo, NASA/JPL, Copper Wire Bond Evaluation Support, NASA NEPP Electronics Technology Workshop, 2025-08-11~14, NESC TI-23-01948. 발표 9~10쪽: https://nepp.nasa.gov/etw/talks/14-AUG-THUR/1210-DelCastillo-Copper-Wire-v4-CL25-3074.pdf . 공개 갤러리 https://nepp.nasa.gov/pages/cu_wirebond/ .

[확립] 후속 발표는 기존 NESC 및 추가 평가의 단면 이미지로 공개 DB를 만들었다고 보고한다. 발표는 Al pad splash가 관찰된 일부 Cu 접합점에서 평가한 TC/bHAST 이후 뚜렷한 균열 전파 또는 부식이 보이지 않았다는 제한된 결과를 제시한다. NASA가 Cu pull 자료를 DLA/산업계에 제공했다고 밝히지만, 갤러리에서 그 자료 전체의 기계판독 다운로드가 가능하다는 뜻은 아니다. 출처 발표 2, 9, 10쪽.

접근: 갤러리 URL에서 웹 이미지/기록 확인. 이번 웹 도구에서 제목과 푸터만 열렸으며 전체 행 목록/다운로드 메뉴는 확인되지 않았다. 발표의 캡처로 갤러리 존재와 단면 이미지 제공을 확인. 이미지 개수, 파일 용량, 개별 데이터/이미지의 라이선스, 전체 CSV, force/time/amplitude/uncertainty 연결키: not found. NASA 자료의 사용 조건은 https://www.nasa.gov/nasa-brand-center/images-and-media/ 에서 확인하고 JPL/외부 제공 이미지 권리 표시도 별도로 확인할 것.

[제안] 갤러리에서 이미지 provenance 및 scale이 확인되는 샘플만 패드 splash/박리/크랙/기하 관측 레코드로 수집한다. 이미지에 스케일이 없거나 시험 전후 상태가 불명인 경우 정량 길이를 생성하지 않는다. 후속 관찰은 손상 플래그의 false positive를 점검하는 자료이지 실측 과잉 입력 경계값은 아니다. 기존 보고서의 NASA 2023 strength 통계와 별도 자료 유형으로 분리한다.

## 3. (a)(b)(c) 공개되었지만 원자료가 없는 대규모 공정창 연구: 어떤 것을 재현할 수 있나

### 3.1 WB-E06 — Hesse 등: 물리 모델 없이도 탐색 성능을 비교하는 제약 BO 벤치마크

Michael Hesse, Matthias Hunstig, Julia Timmermann, Ansgar Trächtler (2022), Batch Constrained Bayesian Optimization for Ultrasonic Wire Bonding Feed-forward Control Design, ICPRAM, pp. 383–394. 발행자 https://www.scitepress.org/PublishedPapers/2022/108066/ ; 저자 공개 PDF https://hunstig.net/pub/2022_Hesse_et_al.--Batch_Constrained_Optimization_Ultraonic_Wire_Bonding.pdf ; 기관 서지 https://ris.uni-paderborn.de/record/29803 .

[확립: 해당 연구] BJ955/RBK03, 500 µm Tanaka TANW Soft 2 Al wire, Al dibond substrate, Xyztec Sigma. §4.1에서는 초기 설정 10개, 배치 6개, 배치 반복 예산 15개로 최대 설정 평가 100개, 설정당 10개 반복; LSL 2500 cN(25 N)을 사용. 이 한계는 해당 연구의 제품 목표이지 일반 최소 wire pull 기준이 아니다. Table 1은 수직력 단계, 초음파 전압 진폭, 단계 시간의 검색 범위를 제공한다. Fig. 5는 실험 횟수–공정능력, Fig. 6은 차원 축소 공간의 탐색 경로. 원 시도별 최대 shear 및 optical label, 코드/학습 GP 모델 및 실제 진폭/힘 이력 파일: not found. 저자 PDF에 SCITEPRESS 저작권 표시; 원 데이터 재사용 라이선스 not found. 크기: 최대 100 setting evaluations × 10 bonds/setting으로 계획(실제 모든 전략의 합산 고유 시편 수 not found).

Table 1의 PDF 검색 추출본에는 상/하한 행 이름이 수치 순서와 반대로 보이고 마지막 시간 열 이름도 중복되어 보인다. 스크린샷 도구가 실패했기 때문에 원표 오류인지 변환 오류인지 확인하지 못했다. 따라서 아래 수치들은 검색 범위의 잠정 min/max 재구성일 뿐 직접 입력할 채택 레시피가 아니다.

| 변수(원문) | 숫자로 확인한 범위 | 단위 |
|---|---:|---|
| F0 | 300–900 | cN |
| F1, F2 | 375–1125 각각 | cN |
| Uhat1 | 43.3–80.6 | V |
| Uhat2 | 7.75–54.25 | V |
| 시간 열 1 | 5.5–38.5 | ms |
| 시간 열 2 | 29.5–206.5 | ms |

출처: 저자 PDF Table 1, printed p. 391 전후(https://hunstig.net/pub/2022_Hesse_et_al.--Batch_Constrained_Optimization_Ultraonic_Wire_Bonding.pdf). 상한/하한 기호 및 마지막 열의 정확한 기호는 원 페이지 재확인 전 not found. 전압을 공구 진폭으로 변환하는 실측 전이함수 역시 not found.

공정능력의 단측 정의(논문 Eq. 1):

$$
C_{pk,L}=\frac{\mu_{F_s}-LSL}{3\sigma_{F_s}}.
$$

\(F_s\): 최대 shear 하중, N 또는 cN; \(\mu,\sigma\): 동일 설정 반복 하중의 평균과 표준편차, LSL: 동일 단위 하한; 결과 무차원. \(\sigma=0\) 또는 반복 불충분이면 판정 유보. 논문은 optical 품질 제약도 사용한다. 위 식은 공정능력을 위한 지표이지 모델 RMSE의 허용 오차가 아니다. 출처 동일 논문 §2–4.

[제안] 이 연구는 TAKT setpoint 탐색기의 독립 비교 설계로 가치가 있다. 동일 후보 평가 예산에서 안전 제약을 만족한 설정 중 최고 \(C_{pk,L}\), 실패 시도수 및 평가 비용을 비교한다. 공개 최적화 그림을 digitize해 연구의 결과 재현성은 비교할 수 있으나, 원 objective oracle이 공개되지 않았으므로 직접 동일 실험을 반복할 수 없다. 피팅된 quadratic prior가 다른 전략의 모든 데이터에 기반했다는 논문 설명(§4.2)은 완전히 독립한 사전지식과 구별한다.

### 3.2 WB-E07/E08 — 굵은 와이어의 DoE 및 도메인 전이

| 문헌 | 논문상 데이터 규모와 조건 | 접근·라이선스·재현 한계 |
|---|---|---|
| Buchner, Seidler, Huber, Eigenbrod, von Ribbeck, Schlicht (2024), IJAMT 133, 5657–5672 (기존 보고서의 보조 자료) | 655 trials, 131 설정×5; 380 µm Cu→Cu plate, 6 kHz 취득 뒤 최대 128점으로 축소; shear 라벨, 4개 시계열 | 원문 공개, Data/Code availability 모두 Not applicable. 원자료/코드 URL·라이선스·용량 not found. https://doi.org/10.1007/s00170-024-14055-z |
| Buchner, Riedle, Krauß 등 (2025 온라인, 2026 권호), Journal of Intelligent Manufacturing 37, 1681–1699 | 600 datapoints, 380 µm Cu→Cu plate, 10개 입력, 4개 목적 측정 | 공개 논문 Table 2 및 방법/결과, Data/Code availability Not applicable; 원자료/코드 라이선스·크기 not found. https://doi.org/10.1007/s10845-025-02615-3 |
| Christoph Buchner, Benjamin Riedle, Christian T. Seidler, Marco F. Huber, Hartmut Eigenbrod, Hans-Georg von Ribbeck, Franz Schlicht (2026), IJAMT 142, 3865–3883 | source 80개 설정×12 반복=960개, 380 µm Al H11→Al/Ni plate, 4개 시간신호; transducer 교체군에도 960개 보고 | 공개 논문 Table 1–3 및 Appendix. Data/Code availability Not applicable; 개별 파일·원 데이터 라이선스·크기 not found. https://doi.org/10.1007/s00170-025-17356-z |

[조건부] 2026년 논문은 레시피 변경/트랜스듀서 교체/장비 교체를 별도 전이 문제로 다룬다. 레시피 변경 시 15개 fine-tuning shot에서 약 81 cN(MAML), 약 90 cN(autoencoder)의 MAE 보고. 이는 각각 약 0.81 N, 0.90 N이다. 이 결과는 380 µm Al의 특정 실험에서 얻은 결과이며, 15–76 µm 미세 열초음파 볼이나 다른 측정 시스템의 오차 허용치로 전이할 수 없다. §4.1의 시험은 실온, shear height 38 µm, shear speed 400 µm/s, touchdown force 1200 cN와 velocity 200 µm/s로 명시된다. 이 수치는 시험기 조건이며 본딩 수직력과 혼동하면 안 된다. 출처 https://link.springer.com/article/10.1007/s00170-025-17356-z .

[제안] 우리 held-out의 split은 시편 단위 난수 분할보다 setting/lot/machine을 통째로 분리한다. 같은 설정의 12개 반복 중 일부가 학습에 들어가면 해당 설정의 반복 노이즈 검증은 되지만 새 설정에 대한 검증은 아니다. 보고된 FSL 성능을 자체 모델 성능표에 기입하지 않는다. 검증 예산은 별도 실험에서 측정한 분산과 요구 오차에 맞춘다.

### 3.3 WB-E09 — 접근 불가하지만 중요한 산업 생산 데이터의 반례

Interpretable chip-quality classification with signal and feature selection in wire bonding (2025), Flexible Services and Manufacturing Journal, DOI https://doi.org/10.1007/s10696-025-09621-w ; 발행자 https://link.springer.com/article/10.1007/s10696-025-09621-w . 이번 조사에서 전체 저자명 및 전체 생산 행 수는 not found.

[확립] 논문은 41 signals에 대해 신호별 9개 통계 특징을 생성한 369 features를 설명하고, 해당 타이바 변형 AOI 라벨은 device-level이라고 명시한다. NXP 생산 환경의 기밀성으로 raw signals 및 AOI 데이터의 공개 공유가 불가능하며 Python 코드는 요청 시 제공. 공개 데이터/코드 라이선스와 다운로드 링크 not found. 개별 wire pull/shear force와 failure location의 학습 데이터가 아니다. 근거 동일 URL(Data availability 및 limitations).

[제안] 이것은 AMS 센서→제품 검사 추론을 위한 비교 설계의 참고자료이지 wire-bond strength의 독립 검증 자료가 아니다. defect label의 대상이 chip인지 bond인지 명시하는 이유가 된다. 별도 조사의 비공개 데이터 건수와 공개 데이터 건수를 섞지 않는다.

## 4. 공개 데이터 저장소 및 재현 패키지: 범위를 엄격하게 분리

### 4.1 WB-E10 — TUM 자동차 배터리 contact fault 패키지(인접 영역)

Manuel Ank, Tobias Brehler, Markus Lienkamp (2023), Wire bond contact defect identification in battery modules of electric vehicles using pulses and differential voltage analysis, eTransportation 18, 100284, https://doi.org/10.1016/j.etran.2023.100284 . 데이터 DOI https://doi.org/10.14459/2023mp1715739 ; EU 공개 카탈로그 https://data.europa.eu/data/datasets/10-14459-2023mp1715739?locale=en ; 대학 논문 서지 https://portal.fis.tum.de/en/publications/wire-bond-contact-defect-identification-in-battery-modules-of-ele/ .

[확립] 4개 21700 셀과 10s30p 모듈 수준 시험 자료, txt 형식 계측, 파라미터 식별 스크립트, 시험 절차, 시뮬레이션 모델이 포함된다고 저장소 카탈로그가 명시한다. 논문은 전기적 접촉 결함을 실험과 모사로 비교했다. 이 패키지는 현재 찾은 자료 중 모델과 측정값을 함께 제공한다고 명시한 사례지만, 직접 접합 강도 벤치마크는 아니다.

얻는 방법: 데이터 DOI 또는 EU 카탈로그의 Access 링크. 본 조사에서는 DOI와 직접 대학 페이지의 다운로드가 웹 도구에서 실패했다. 따라서 실제 파일 목록, 크기/바이트, 코드 언어, 라이선스, 실행 여부는 not found. 논문 라이선스를 데이터/코드에 자동 적용하지 않는다. 전류와 전압 이력 및 contact defect의 검출은 다룰 수 있으나, 본딩 공정의 수직력, US 진폭, dwell, pad 재료, pull/shear label과 불확도는 not found. 이 자료의 활용은 후단 전기적 불량 상태 전달에 한정.

[제안] 모듈 측정에서 \(\Delta V(t)=V_{\rm fault}(t)-V_{\rm healthy}(t)\) [V] 및 time-series RMSE [V] 같은 출력으로 별도 평가한다. 이는 파단 이후 전기 회로의 상태 모델 검증이며 접합 강도 오차 [N]와 합산하거나 이를 대신하지 않는다.

### 4.2 공개 경진대회, 이미지 데이터셋과 검증 가능성

| 후보 | 확인 내용 | 판정 및 한계 |
|---|---|---|
| DepthBondingWire (중국, 2025), 工程科学学报, https://doi.org/10.13374/j.issn2095-9389.2025.02.25.002 | §2.2는 원 depth TIFF 2000장, augmentation 후 10000장, 6000/4000 split; Table 1은 7 결함 분류와 정상 분류 수, Fig. 12 오류 사례를 제시. https://cje.ustb.edu.cn/article/doi/10.13374/j.issn2095-9389.2025.02.25.002?viewType=HTML | 공개 이미지 전체·코드·라이선스·원본/증강 그룹 분할키 not found. 원본 단위 split 불명 시 유사 이미지 누출 위험. 강도 계수 검증 불가. |
| A Lightweight Method for Detecting IC Wire Bonding Defects in X-ray Images (2023), Micromachines 14(6), 1119, https://doi.org/10.3390/mi14061119 | 800 chip images→1600 augmented, 8:1:1 split, Table 2 및 Fig. 3; 데이터 요청 방식. https://www.mdpi.com/2072-666X/14/6/1119 | 직접 원자료/라이선스 not found. 영상에서 형상 결함을 검출하는 용도만 가능; 파단 하중 라벨 not found. |
| Wong, Ngo, Hashim, Hasan (2026), Bulletin of Electrical Engineering and Informatics 15(5), https://doi.org/10.11591/eei.v15i5.11059 | 1063 images, 14778 annotated bonding instances를 보고; https://www.beei.org/index.php/EEI/article/view/11059/0 | 초록/발행자 서지 확인. 공개 전체 데이터 및 라이선스 not found. 박스 검출은 계면 강도 실측이 아님. |
| Wire bonding process strength 공개 경진대회 및 표준화된 train/test instances | 실제 물리 입력 이력과 pull/shear+failure location을 갖는 공개 대회·leaderboard·평가 코드 검색 | not found. 검사 이미지 대회를 발견하더라도 목적과 라벨이 다르면 제외. |

여기서 공개 논문의 수치와 실제 다운로드를 구별한다. 이미지 관련 논문의 전체 저자 목록(위에 명시하지 않은 것)은 접근 제한 또는 확인 부족으로 not found. 이미지 데이터의 분류 정답은 관측된 외관을 나타내는 것이며 failure mode after mechanical test와는 다르다. 후자의 데이터 정의 및 방법 근거: https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 .

## 5. (a)(b)(c) 모델 구현에 직접 재사용할 오픈소스와 수치 벤치마크

### 5.1 도구 목록과 라이선스

| 도구/작성자 | 취득/실행의 출발점 | 라이선스 및 규모 | 검증 범위와 알려진 한계 |
|---|---|---|---|
| Ankit Rohatgi, WebPlotDigitizer | https://github.com/automeris-io/WebPlotDigitizer ; https://github.com/automeris-io/WebPlotDigitizer/releases ; https://automeris.io/docs/ . 소스 checkout, npm install/npm run build 또는 README Docker compose | 공개 프런트엔드 AGPL-3.0: https://github.com/automeris-io/WebPlotDigitizer/blob/master/LICENSE ; 버전 4.7 release 표시 확인, 소스 정확한 용량 not found | 그림/축/오차막대 추출. WPD의 AI Assist 등 클라우드 일부는 폐쇄형. 마스크 회전 등 이전 버전 수정 내역 확인. 논문 원데이터와 불확도를 복원할 수 없음. 독립 툴로 사용 권고. |
| SciPy 개발팀, least_squares 및 integrate | https://github.com/scipy/scipy ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html ; pip install scipy, 버전 고정 | BSD 3-Clause https://github.com/scipy/scipy/blob/main/LICENSE.txt ; 정확한 배포 용량은 플랫폼별, 조사에서 not found | 경계 있는 비선형 적합 및 독립 수치 기준. local minimum/식별성 부족 가능. 본딩 전용 물성/실험 자료 없음. |
| Jeremy Bleyer, COMET-FEniCS(legacy) | https://comet-fenics.readthedocs.io/en/latest/demo/cohesive_zone_model/cohesive_zone_model.html 에서 Python script / Jupyter notebook 취득 | 문서 CC BY-SA 4.0 명시; 해당 코드와 의존성의 별도 조건도 배포 전 확인; 1 tutorial, 정확한 bytes not found | 계면 및 벌크 파단 예제. 일반 이종 탄성판 사례이지 실제 wire bond 아님. |
| COMET-FEniCSx, intrinsic cohesive zone tour | https://bleyerj.github.io/comet-fenicsx/tours/interfaces/intrinsic_czm/intrinsic_czm.html (Python script/Jupyter notebook 다운로드 링크, FEniCSx 0.9.0 필요 명시); FEniCSx 설치는 https://fenicsproject.org/download/ | FEniCS 프로젝트 라이선스 정책 https://github.com/FEniCS/governance/blob/master/project-license.md ; 튜토리얼 버전별 자체 코드 라이선스/bytes not found, 별도 확인 | 비가역 damage, 개구–traction, interface/bulk 경쟁 검증. 미세 금속 본딩의 초음파 마찰 형성이나 재료경화는 예제 자체로 검증 불가. |

위 도구는 소스/문서가 공개된 범용 도구이지 해당 강도 모델에 대한 재현 패키지가 아니다. 외부 코드를 엔진에 복사/통합하기 전 정확한 버전 및 라이선스 의무를 검토한다. 이번에 설치/실행은 하지 않았다.

### 5.2 접합 형성 블록과 손상 블록의 최소 수치 검증

기존 S115의 물리식에 대한 **시험 가능한 인터페이스**만 요약한다. 근거: Mayer & Schwizer, 2003, EPTC https://doi.org/10.1109/EPTC.2003.1271615 ; van Gogh 등, 2020, IMAPS https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf . 기존 모델은 마찰 일률 \(P_u\)를 사용한다. 새 자료 NBS와 Kuttler는 형성/파단을 분리해야 하는 독립적 검증 사례다.

[제안] 계산용 최소 특수형(상수 접촉면, 단순 미접합 마찰, 상대진폭 일정; Mayer–Schwizer 전체식의 대체가 아님):

$$
\dot\gamma=a(t)(1-\gamma),\quad
a(t)=\frac{4\beta f\mu F_N(t) A_{\rm rel}(t)}{S},
\qquad
\dot D_j=b_j(t)(1-D_j).
$$

$$
b_j(t)=k_j[\max(0,q_j(t)/q_{c,j}-1)]^{m_j}.
$$

\(\gamma\): 실제 접합 면적/명목 면적, 0~1; \(D_j\): 모드 j의 무차원 damage state, 0~1; \(\beta\): m²/J; \(f\): Hz; \(F_N\): N; \(A_{\rm rel}\): 상대 변위 zero-to-peak m; \(\mu\): 무차원 마찰계수; \(S\): m²; \(a,b_j,k_j\): s⁻¹; \(q_j\): 선택한 손상 구동량(예: 압력 Pa 또는 에너지 밀도 J/m²); \(q_{c,j}\): 동일 단위 임계; \(m_j\): 무차원 지수. \(\dot D_j\)는 제안된 테스트용 구조이며 출판된 독립 검증 손상 법칙/계수 세트는 not found.

구간 내 \(a,b\)가 일정한 경우의 정확한 상태 전이:

$$
\gamma_{k+1}=1-(1-\gamma_k)e^{-a_k\Delta t},
\qquad D_{j,k+1}=1-(1-D_{j,k})e^{-b_{j,k}\Delta t}.
$$

이는 위 특수형 ODE를 직접 적분한 수학적 결과다. 임의의 단위시험용 인공 계수로 \(a=2\ {\rm s^{-1}}, b=1\ {\rm s^{-1}}, \Delta t=0.5\ {\rm s}, \gamma_0=D_0=0\)을 선택하면 기대값은 각각 \(1-e^{-1}\), \(1-e^{-0.5}\). 이 수치는 실제 본딩에 쓰는 물성값이 아니며 외부 실험이 아니다. \(\Delta t\)를 둘로 나누거나 상태 저장 후 재개해도 같은 기대값이 되어야 한다. 실제 본딩에서는 측정된 US on/off와 force 단계의 경계를 먼저 분할한다.

최종 강도 연산자의 예:

$$
\widehat F_s=\min\{\tau_{\rm int} S\gamma(1-D_{\rm int}),F_{s,w},F_{s,p}\},\qquad
\widehat F_p=\min_j F_{p,j}^{\rm test}.
$$

\(\tau_{\rm int}\) Pa, \(F_{s,w},F_{s,p},F_{p,j}^{\rm test}\) N; 모드 \(j\)는 wire/heel, first bond interface, second bond interface, pad/substrate 등으로 정의한다. \(F_{p,j}^{\rm test}\)는 해당 hook 위치에서의 각 모드 임계 **시험 하중**으로 변환된 값이며 축방향 재료 파단력을 그대로 비교하지 않는다. 최소값의 argmin을 예측 모드로 기록하되 동률/불확도 중첩이면 ambiguous 처리. 이 구조의 새 근거: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-19.pdf ; https://doi.org/10.1007/s11664-024-11131-8 ; https://doi.org/10.3390/mi14091695 .

시험 연산자의 독립 수치 확인에는 COMET의 traction–separation law를 활용할 수 있다(해당 예제 Eq. 33–37):

$$
\mathbf{T}=\frac{G_c}{\delta_0^2}(1-d)[\![\mathbf{u}]\!],\quad
d(t)=\max_{0\le t'\le t}\{1-e^{-\delta(t')/\delta_0}\},
$$
$$
\delta=\sqrt{[\![u_n]\!]^2+\eta[\![u_t]\!]^2}.
$$

\(G_c\) J/m², \(\delta,\delta_0,[\![u]\!]\) m, \(\eta,d\) 무차원(예제의 coupling \(\beta\)와 본딩 성장 계수의 이름 충돌 방지를 위해 \(\eta\) 사용), \(\mathbf{T}\) Pa. 순수 정상 개구에서 최대 traction은 \(G_c/(e\delta_0)\), 전체 traction–opening 적분은 \(G_c\). 출처 https://bleyerj.github.io/comet-fenicsx/tours/interfaces/intrinsic_czm/intrinsic_czm.html . 이 damage는 시험하중 아래 파단을 기술하며 본딩 중 US 손상 변수와 별개다. 실측 wire-pad의 \(G_c,\delta_0,\eta\) 보편 범위: not found.

### 5.3 독립 계수 데이터 확보와 공정창 경계

| 파라미터/관측량 | 필요한 증거 | 이번 자료의 상태 |
|---|---|---|
| \(\mu\), \(\beta\), \(\tau_{\rm int}\), 접촉 컴플라이언스 | 마찰계측/면적 이력/전단 응력/힘–변위 교정 | 기존 보고서의 특정 장비 예 외, 새 공개 원자료에서 독립 계수 범위 not found. https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf |
| 와이어 경도 | 접합과 별도의 원 와이어 압입 | Al H11 0.28±0.01 GPa, AlMg0.5 0.38±0.01 GPa(100점/재료, 0.7–0.9 µm 압입 깊이); 새 독립 재료 관측. https://doi.org/10.1007/s11664-024-11131-8 |
| 경화/연화 구성식 | 독립 인장·압축 curve와 응력–변형률, 조직, 속도/온도 | Kuttler의 압축 경도/EBSD 지도만 부분적으로 존재; 각 구성식 계수 및 공분산 not found. 경도를 그대로 계면 strength로 환산 금지. https://doi.org/10.1007/s11664-024-11131-8 |
| \(q_{c,j},k_j,m_j\) | 과잉 조건의 pad/heel 실제 손상 발생 이력 | 전체 실측 및 독립 물리 범위 not found; NBS 그림은 deformation→force의 방향성. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-19.pdf |
| 절대 공정창 | 장비마다 실측 \(F_N(t), A_{\rm rel}(t), f(t), T(t),t_b\), 재료/패드/공구 키 및 고여기·미접합 | Hesse, Buchner는 특정 굵은 wire의 지령 범위만; 장비 간 변환 및 미세 볼의 범위 not found. https://www.scitepress.org/PublishedPapers/2022/108066/ ; https://doi.org/10.1007/s00170-025-17356-z |
| 파단 시험 불확도 | 실제 시험기 교정, 시험 위치·각도·속도, 반복 재현 | 위 공개 문헌에서 per-observation 불확도와 공분산 not found. https://doi.org/10.1007/s11664-024-11131-8 ; https://doi.org/10.3390/mi14091695 |

[제안] 허용 프로파일은 재료 조합/직경/본딩 방식/공구/장비를 categorical key로, 실제 물리 입력의 보정된 범위를 연속 변수로 제한한다. 숫자 min/max의 직육면체에 들어가는 것만으로 실제 측정한 조합이라고 보지 않는다. 관측되지 않은 조합, 실측 US 변환 부재, 다른 파단 geometry, 고여기 손상 누락은 out_of_domain 또는 insufficient_evidence로 구분한다. 위 연구들의 조건은 예시이지 생산 공정의 권장 설정이 아니다.

## 6. (a)(d) 연구 데이터 계약: 파일을 얻는 것에서 실제 벤치마크까지

### 6.1 최소 스키마

다음은 구현 제안이며 문헌 수치를 대체하는 기본값은 없다. 시험 참조: https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 . 실제 측정 이력의 필요성은 기존 보고서의 Shah 자료 및 새 Buchner 데이터 설계에서 확인 가능: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://doi.org/10.1007/s00170-025-17356-z .

| 테이블/키 | 필수 입력 및 단위 | 주의 |
|---|---|---|
| specimen.csv | specimen_id, joint_id, lot_id, recipe_id, machine_id, tool_id, bond_type, wire_diameter_m, material IDs, pad layer thickness_m, initial condition | 볼/스티치 구분. 동일 접합점의 pull과 shear를 무조건 paired라고 간주 금지. |
| history.parquet | joint_id, t_s, phase, F_normal_N, A_free_m, A_rel_m, freq_Hz, F_tangential_N, temp_K, machine_cmd_raw, cmd_unit | 지령/실측/추정/결측을 명시. 물리 변환 calibration_id 저장. |
| geometry.csv | joint_id, contact_area_m2, wire deformation_m, bond width_m, loop geometry, image_id | 원본 이미지 scale/측정법 및 불확도. |
| test.csv | test_id, joint_id, test_type, hook position/angle, shear height_m, speed_m_per_s, peak_force_N, failure_location, failure_code_standard_version, validity | 힘과 응력 구분. 중단된 시험/NSOP/제외를 기록. |
| calibration.csv | calibration_id, instrument, range, sensitivity, uncertainty_N/m/s, coverage_factor, calibration_date, method | 논문의 센서 범위/표준편차를 교정 불확도로 채우지 않음. |
| provenance.csv | record_id, source_url, DOI, page/table/figure, license, access_date, file_hash, extraction method, digitization resolution | raw/summarized/digitized/synthetic 구분. 불명은 null+not_found 이유. |
| split.csv | joint_id 또는 group_id, training/calibration/validation/test, dataset_version | 동일 설정/장비/배치의 의도치 않은 누출 방지. |
| prediction.csv | joint_id, force_pred_N, mode_probabilities, model_hash, profile_version, input_hash, pred_timestamp, domain_flag | 실측 공개 이전 동결. |

### 6.2 그림 추출 및 오차 예산

WB-E01, E02, E03의 원 PDF/HTML 버전을 먼저 저장하고 SHA-256을 계산한다. Fig. 36처럼 한 그림에 series가 세 개 있으면 축 보정, 범례, error bar, 해당 표본 수를 별도 필드에 둔다. 서로 다른 작업자가 다시 추출하여 편차를 기록한다. WPD 사용 및 버전 근거 https://github.com/automeris-io/WebPlotDigitizer .

선형 축의 단순 변환(수학적 정의):

$$
y=y_1+(y_2-y_1)\frac{p-p_1}{p_2-p_1},\qquad
u_{\rm digit}\simeq\left|\frac{y_2-y_1}{p_2-p_1}\right|u_p .
$$

\(p,p_i\) pixel 좌표, \(y,y_i\) N 등 물리축 단위, \(u_p\) pixel 위치의 표준불확도. 실제 축 방향(이미지의 위아래)을 반영하고 로그 축은 로그 좌표에서 보정한다. 이 단순식은 두 축 보정점 불확도를 무시한 근사이므로 실제 추출에서는 축 보정도 포함한다. 독립 오차라는 전제가 타당하면:

$$
u_{\rm ref}^2=u_{\rm instrument}^2+u_{\rm digit}^2+u_{\rm other}^2.
$$

공통 교정 오차가 있으면 공분산 항을 추가. 단위 N², \(u\)는 N. 표본 분산은 원 시편 간 차이일 수 있으므로 센서 오차와 중복 합산하지 않는다. 권위 출처 NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

### 6.3 식별성 점검

[제안] 모델 파라미터를 독립 계측 \(\theta_m\), 문헌 예시 \(\theta_l\), 피팅 \(\theta_f\)로 나누고, 피팅은 SciPy 경계 최적화를 참고한다:

$$
\min_{\theta_f}\frac12\sum_{i=1}^{n}\left(\frac{\widehat y_i(\theta)-y_i}{u_i}\right)^2
$$

\(y_i,\hat y_i,u_i\)는 같은 단위(힘 N, 면적 m² 등)인 관측, 예측, 신뢰할 수 있는 표준불확도이며 목적은 무차원. 독립 오차 가정이 성립하지 않으면 covariance whitening, 불확도 not found면 정규화 척도의 출처와 결정 이유를 별도로 명시한다. 작은 residual만으로 독립 계수의 식별을 보증하지 않는다. Jacobian의 rank/특이값, 초기값 민감도, 다른 설정의 오차를 확인. 예를 들어 단순 형성식에서는 다른 양을 고정했을 때 \(\beta\mu A_{\rm rel}\)의 곱을 똑같이 유지하는 파라미터들이 같은 출력이 될 수 있으므로 강도만으로 개별 항을 추정할 수 없다. 알고리즘 근거 https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html ; 식별성 설명은 본 보고서의 수학적 분석.

## 7. (e) 사전등록 held-out 시험 — 공개 자료로 가능한 것과 아직 불가능한 것

### 7.1 공개 벤치마크로 지금 가능한 검증(데이터 추출 후)

| ID | 고정 입력 | 관측값 및 오차 단위 | 성격 |
|---|---|---|---|
| B0 | §5.2의 인공 상수 입력/분할과 checkpoint | \(\gamma,D\) 절대오차(무차원), 에너지 J | 정확해 기반 코드 검증 |
| B1 | NBS Fig. 36의 deformation ratio 1.4, 1.8, 2.8; 25 µm Al/Al, 동일 pull 형상 | pull/shear의 부호 및 각 평균 오차 mN | 공개 관측 기반 회귀시험; 공정 입력 파형 결측, 이미 본 결과 |
| B2 | Kuttler의 Al H11/CW008A 프로파일 및 별도 AlMg0.5; 명목 레시피/전단 형상 | shear 평균 N, 경도 GPa, DVS code 및 경화 지도 비교 | 다른 재료/기하를 구별하는 제한적 재현; 이력 결측, 이미 본 결과 |
| B3 | Sun 논문과 동일 시험 geometry/하중 위치(원문에서 추출 후 동결) | 하중–변위 curve 오차 N, 위치 µm, failure mode | 시험 연산자 검증 후보. 정확한 입력 파일 not found |
| B4 | NASA 갤러리 scale/metadata 확인된 단면 | 형상 µm, damage location 및 분류 오차 | 이미지 검증; 다운로드 행과 force/history 연결 not found |

근거: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-19.pdf ; https://doi.org/10.1007/s11664-024-11131-8 ; https://doi.org/10.3390/mi14091695 ; https://nepp.nasa.gov/pages/cu_wirebond/ . B0~B4는 검증 계획이며 이번 조사에서 피팅/실험/수치 실행은 수행하지 않았다.

### 7.2 WB-H01 — 신규 held-out 시험의 상세 계약(제안, 아직 미실시)

실제 미세 열초음파 볼 프로파일의 공개 완전 입력–출력 데이터는 not found. 따라서 먼저 공개 자료에서 가장 구체적으로 재현할 수 있는 **heavy wedge**의 별도 비교 실험을 다음과 같이 사전등록하고, 실제 미세 볼에는 별도로 반복한다.

1. 대상: Kuttler의 Al H11 300 µm / CW008A Cu / Orthodyne 3600 / 80 kHz / V-groove 프로파일; 명목 본딩 800 cN(8 N), 90 digits, 총 105 ms. 이는 공개 사례 복제용 지령이며, 작업자의 안전 검토/장비 호환성 확인 없이 실제 장비의 설정 추천으로 사용하지 않는다. 공개 원 입력의 세부 파형은 not found. 근거 https://doi.org/10.1007/s11664-024-11131-8 .
2. 입력 이력 명세: 각 시편마다 touchdown부터 tool release까지 상대 시간(초), 실제 \(F_N(t)\) N, \(A_{\rm rel}(t)\) m(교정법 포함), \(f(t)\) Hz, 온도 K 및 측정 오차를 저장한다. 0~0.105 s는 명목 접합 시간이며 접촉/상승/hold/종료의 실제 경계는 계측 파일에 기록한다. 단순히 8 N과 일정 진폭 105 ms로 대치하는 것은 가정이므로 데이터 없이 물리 정확도 시험으로 인정하지 않는다. 입력 이력을 실험 담당자가 측정하고, 파단 결과는 모델 담당자에게 공개하지 않는다.
3. 홀드아웃: 전체 신규 lot와 신규 setting 하나 이상을 미리 선정한다. 입력 명목 레시피 외 저·고 조건 및 반복 수는 안전하고 대상 장비에서 이미 교정된 경계와 pilot 분산에 따라 등록한다. 공정창 밖의 실제 위험 실험을 자료 없이 지시하지 않는다. 이번 조사에서 해당 장비의 안전 물리 입력 상한과 적절한 신규 lot 크기 not found. 측정 이력, 입력 해시, 모델 계수와 코드 버전이 고정된 이후 예측을 산출한다.
4. 파단 시험: shear용 독립 시편은 XYZTEC Sigma의 nominal 30 µm 높이, 250 µm/s, 10 kgf sensor 조건을 재현한다. pull은 IEC 60749-22-1의 해당 wedge 시험 형상/각도를 별도 등록하고 별도 시편군에서 측정한다. 동일 접합점을 파괴하는 시험들을 같은 시편의 독립 측정으로 세지 않는다. https://webstore.iec.ch/en/publication/102234 ; https://doi.org/10.1007/s11664-024-11131-8 .
5. 관측값: 시편별 peak shear force \(F_s\), peak pull force \(F_p\) [N], shear remnant code, pull failure location, pad/heel damage 여부; 필요 시 중단 전단 후 hardness map을 별도 관측. NSOP 및 시험 불능은 분모에 별도 기록. 예측치는 수치와 모드 확률/미지원 상태를 저장한다.
6. 공개된 13.58 N 평균은 알려진 참고값이라 독립 test label이 아니다. 신규 lot의 raw labels, 사전등록된 tolerance 및 결과: not found/not performed. 재료별 holdout을 통과했다고 미세 Cu/Au ball에 전이하지 않는다.

미세 볼 본 검증 WB-H02는 ball/stitch를 분리한 대상 장비의 센서 교정이 완료된 뒤 같은 프로토콜로 실시한다. 기존 S115의 Cu ball 실험 레시피를 출발점으로 참고하되 실제 waveform이 없는 논문 조건을 입력 완전 데이터로 세지 않는다. 시험 종류의 근거: https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 .

### 7.3 지표 정의 및 사전 수용 오차

강도 유형 \(r=p,s\) 별, 미리 고정된 test set의 유효 파단하중 관측 \(n_r\)개에 대해:

$$
e_{r,i}=\widehat F_{r,i}-F_{r,i}\quad [N],
\qquad
MAE_r=\frac{1}{n_r}\sum_i|e_{r,i}|,
\qquad
RMSE_r=\sqrt{\frac{1}{n_r}\sum_i e_{r,i}^2},
\qquad
Bias_r=\frac{1}{n_r}\sum_i e_{r,i}.
$$

모두 N(미세 접합은 보고 시 ×1000하여 mN). 제조 시도 전체 \(n_{\rm attempts}\), 시험 가능/유효 표본 \(n_r\), 무효 시험 수, 미접합 수를 함께 보고한다. 두 시험의 관측 가능한 모집단이 다르면 분모를 명시. 파단 위치 관측 \(n_{\rm mode}\)개에 대해:

$$
Acc_{\rm mode}=\frac{\sum_i \mathbf 1(\hat m_i=m_i)}{n_{\rm mode}},
\qquad
FNR_{\rm damage}=\frac{FN_{\rm damage}}{TP_{\rm damage}+FN_{\rm damage}}.
$$

정확도와 FNR은 무차원(×100 시 %). 실제 damage가 한 건도 없으면 FNR은 미정의이며 0으로 채우지 않는다. 위는 본 보고서가 정의한 평가 지표다. 비교 연구에서 MAE/RMSE를 보고한 예: https://doi.org/10.1007/s00170-025-17356-z .

[제안] 제품 담당자가 허용 공정 의사결정 오차 \(\Delta_{\rm use}\) [N]를 먼저 정한다. 교정 시험의 불확도 예산 \(U\) [N], 모델에 배정된 오차 예산 \(\delta_{\rm model}\) [N]을 사전 계약하고 예를 들어 보수적으로 \(U+\delta_{\rm model}\le\Delta_{\rm use}\) 를 요구한다. 허용 오차는 gauge, 공정 의사결정에서 구별해야 할 최소 차이, 손상 누락의 비용을 바탕으로 정한다. 평균 강도의 편향 한계, MAE 또는 RMSE 상한, 모드 오분류 상한 및 damage FNR 한계는 별개다. 모델 오차의 상한 신뢰구간은 lot/setting 단위 반복 구조를 반영해 계산하고 해당 한계보다 낮아야 통과시키는 것으로 사전등록한다. 제품별 정량 tolerance 및 실제 gauge 성적서: not found. 이 합산은 제안한 보수적 예산이지 IEC 규정식이 아니다. 계측 불확도 참조 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

파일: benchmark_manifest.json, frozen_predictions.csv, heldout_labels.csv, judge_report.json, environment lockfile, SHA-256 목록. 라이선스가 원자료 재배포를 허용하지 않으면 공개 URL과 추출/계산 스크립트만 저장하며 개인/업체 권리 보호 절차에 따라 레이블 접근을 제한한다. 이것은 향후 라이브러리 설계 제안이며 이 커밋이 그런 파일을 생성하거나 실험을 실시했다는 뜻이 아니다.

## 8. 증거 공백과 채택 판정

| 요청 | 결과 |
|---|---|
| 실제 force/ultrasonic displacement/dwell/pad에 매핑된 개별 공개 raw pull+shear+failure | not found. NBS Fig. 36 및 Kuttler 요약은 부분 증거; 기존 S115 Zhou raw table은 별도이며 통합 파형·개별 uncertainty 공백. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-19.pdf ; https://doi.org/10.1007/s11664-024-11131-8 ; https://doi.org/10.3390/mi14081587 |
| 실제 장비와 소재별 독립 형성 및 과잉 손상 계수의 공개 재현 패키지 | not found. 별도 경도 관측은 존재. https://doi.org/10.1007/s11664-024-11131-8 ; https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf |
| 본딩 물리 전용 open-source solver 및 공정창 benchmark instances | not found. 범용 수치·CZM 도구는 확보. https://github.com/scipy/scipy ; https://bleyerj.github.io/comet-fenicsx/tours/interfaces/intrinsic_czm/intrinsic_czm.html |
| 공개 경진대회/leaderboard(강도 N과 파단 위치) | not found. 시각 결함 데이터는 다른 task. https://doi.org/10.3390/mi14061119 |
| 실제 시험기 calibration certificate 및 sample-specific uncertainty | not found. 장비, 시험 조건, 표준편차는 일부 공개. https://doi.org/10.1007/s11664-024-11131-8 |
| 결과 미열람 독립 validation 및 사전등록 acceptance tolerance | not found/not performed. WB-H01/H02 프로토콜만 제안. |

조사상의 제한 및 독자 결정: 기존 보고서의 기구론을 재작성하지 않고 공개 시험 연산자와 재사용 가능성을 중심으로 선정했다. 직접적인 미세 ball 자료가 부족해 Al wedge, 자동차 전기 접촉 결함을 별도 인접 프로파일에 한해 포함했다. 일부 논문 전문/원자료/저장소 페이지에 접근하지 못했고, PDF 이미지 렌더링이 실패한 곳은 텍스트와 그림 설명 기반이며 정확한 좌표를 추출하지 않았다. NBS 수치는 대략적 그림 판독, Hesse 검색표는 표시상의 상하한/열 이름을 원 페이지에서 확인할 필요가 있다. 실제 코드 설치, 데이터 다운로드 검증, 정밀 그림 추출, 실험, 계수 적합 및 held-out 평가를 하지 않았다. 검증 라이브러리의 추천·스키마·시험 계약은 본 보고서의 제안이다. 오픈 액세스 논문을 원자료 라이선스 증거로 승격하지 않았다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경/권고 | 적용 판정 | 근거 URL |
|---|---|---|
| 단일 강도 값 대신 접합면 성장·heel/pad 손상·시험 연산자를 별도 검증 | WB-E01 방향성 회귀 시험 추가 | https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-19.pdf |
| shear code를 접합면적과 동일시하지 않고 wire 경화 및 시험 변형을 별도 상태/관측으로 기록 | WB-E02 독립 hardness 및 shear 자료 등록; 범위 전이 금지 | https://doi.org/10.1007/s11664-024-11131-8 |
| 제조 중 손상과 시험 중 파단을 분리하고 하중 위치/변위 curve를 비교 | WB-E03 및 CZM 수치 benchmark 후보 | https://doi.org/10.3390/mi14091695 ; https://bleyerj.github.io/comet-fenicsx/tours/interfaces/intrinsic_czm/intrinsic_czm.html |
| 새 pad 재료/거칠기에서 shear 측정이 유효한지 먼저 확인 | WB-E04 측정 방법 제한 등록 | https://doi.org/10.3390/jmmp6010009 |
| pad splash, crack, corrosion 등 이미지 관측을 하나의 강도 스칼라로 합치지 않기 | NASA 후속 gallery의 메타데이터 확인 후 별도 evidence | https://nepp.nasa.gov/pages/cu_wirebond/ ; https://nepp.nasa.gov/etw/talks/14-AUG-THUR/1210-DelCastillo-Copper-Wire-v4-CL25-3074.pdf |
| setpoint 최적화와 물리 정확도 평가를 분리; 공정능력/광학 제약 및 후보 예산 고정 | Hesse 벤치마크 참조, raw oracle not found | https://www.scitepress.org/PublishedPapers/2022/108066/ ; https://doi.org/10.1007/s10845-025-02615-3 |
| 레시피/트랜스듀서/장비 변경 시 완전 분리 holdout 및 프로파일 경계 적용 | 대상 실측 새로 필요; 비공개 960개 데이터는 공개 라이브러리로 세지 않음 | https://doi.org/10.1007/s00170-025-17356-z |
| 전기적 결함 모델의 데이터와 기계적 강도 데이터를 분리 | TUM은 전기 회로 검증 후보만 | https://doi.org/10.14459/2023mp1715739 ; https://data.europa.eu/data/datasets/10-14459-2023mp1715739?locale=en |
| 원자료/그림/요약/합성 데이터와 라이선스·불확도 provenance 분리 | 채택, WPD 독립 추출, SciPy 수치 검증 | https://github.com/automeris-io/WebPlotDigitizer ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| 사전 허용오차·입력 이력·시편 단위 예측을 동결한 신규 시험 전에는 정확도 승인 금지 | WB-H01/H02 미수행; 최종 물리 모델 승인 보류 | https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
