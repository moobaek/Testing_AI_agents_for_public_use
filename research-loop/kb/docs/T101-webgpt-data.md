---
id: T101-webgpt-data
question_id: T101
domain: quality-metrology-maintenance
source: webgpt-data
title: 레이저 단차 측정의 표면 기울기 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DEPTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T101 데이터 연구보고서 — 레이저 삼각측량 단차 편향: 재사용 가능한 실험 데이터와 검증 도구

조사일: 2026-11-29. 딥리서치 미사용. 일반 웹 검색으로 논문, 데이터 저장소, 국가측정기관의 기관 간 비교 보고서와 소스 저장소를 조사했다. 기존 일반 조사본 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T101/webgpt.md (조회한 blob SHA 4e2cb82fa38ac04172390fddecc9312ccf7780f3)을 먼저 읽었다. 기존 보고서의 기하·스페클 이론, ISO 목록, NIST SRM 2323, Wu 등의 각도 실험, euspen CMM 비교는 재서술하지 않고, 그 결과를 실제 파일·검증 사례로 연결할 새로운 자료를 우선한다. 공통 엔진의 저장/복원, 공장 시뮬레이터의 제품·센서·정비 구분을 전제로 한다.

## 0. 결론: 하나의 데이터로 합격시킬 수 없다

**추천하는 축약 모델은 '교정 데이터 기반 조건부 거리 편향 + 표면별 유효 검출 지도 + 독립적인 에지/차폐 검증 + 시간 변화 상태'이다.** 중요한 변경은 모델 수식보다 증거 계약이다. 데이터의 참값 수준이 다른데 모두 정답이라고 부르면 실제 제품 변화와 계측 변화가 다시 섞인다.

새로 확인한 가장 유용한 자료는 2026년 Grushko 등의 6개 실험 데이터 패키지(거리·경사·조명 구성·워밍업), 2025년 Heczko 등의 2축 경사 실험(점 검출/프로파일 잔차), BIPM의 EURAMET.L-S26(독립 홈 깊이 참조값 및 불확도·이상 측정의 실제 사례), WLI-Set(레이저 영상 결손 라벨), MIT 라이선스의 Laser Scanner Toolkit(합성 단차 소프트웨어 검증)이다. 각 자료의 출처와 한계는 아래와 같다.

| 증거 수준 | 확인된 자료 | 우리 모델에서 검증할 수 있는 것 | 판정 |
|---|---|---|---|
| E1: 동일 단차, 독립 교정, 여러 경사, 레이저 관측 원시 파일 및 불확도 | 모든 항목을 함께 갖춘 공개 패키지: not found | 실제 단차 편향 예측 정확도 | 미검증 |
| E2: 실제 레이저 조건별 거리 및 검출 자료 | Grushko 등 2026, https://doi.org/10.5281/zenodo.18836831 ; Heczko 등 2025, https://doi.org/10.3390/s25061772 ; https://doi.org/10.5281/zenodo.15297220 | 거리 잔차, 경사·설정별 검출, 워밍업 | 파일별 독립성 확인 후 조건부 |
| E3: 독립 깊이 기준값, 불확도와 비교 결과 | EURAMET.L-S26, https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d | 기준기 등록, ROI, 불확도와 이상치 처리 | 기준기·계산 검증에 채택 |
| E4: 영상·알고리즘·합성 참값 | WLI-Set, https://doi.org/10.1038/s41597-024-03288-y ; https://github.com/LuoW0703/laser-scanner-toolkit | 영상 결손, 기하 계산, 단차 추출 | 부분 시험 전용 |
| E5: 정비·생산능력·독립 품질 결과 동시 관측 | not found | 정책의 실제 경제성과 정비 효과 | 자체 개입 시험 필요 |

분류 기준: 확립 = 공개 원문에서 확인한 관측, 정의 또는 공인 비교 결과. 관행 = 재현·교정·시험 업무에서 사용되는 절차. 조건부 = 다른 장비나 재질로 이전할 때 추가 검증이 필요한 결과. 제안 = TAKT 구현/시험 설계이며 실측 결과가 아님. not found = 이번 조사에서 찾지 못했거나 요청 수준으로 확인하지 못함; 부재를 증명한 것은 아니다. 공개 접근과 상업적 재사용 허가는 별개이다.

조사 한계: 공개 HTML, PDF 텍스트, 저장소 파일 목록, 논문 데이터 제공 문구, NLM 데이터 카탈로그를 확인했다. 일부 Zenodo 원기록/API와 Figshare DOI 열기는 접근 제한/캐시 실패가 발생했다. EURAMET/APMP PDF의 표를 텍스트로 확인했으나 스크린샷 요청은 캐시 오류였다. 이번 채팅에서 ZIP을 실제로 내려받아 압축 해제하거나 코드를 빌드·실행하여 수치를 재현하지 않았으므로 파일 내용·해시·실측 계수에 대한 검증 완료 주장을 하지 않는다. 라이선스, 파일 크기, 불확도가 원기록에서 확인되지 않는 경우 명시했다.

## 1. 실제 레이저 실험 패키지 — 우선 확보할 데이터

### 1.1 D01: Grushko 등의 비접촉 삼각측량 신뢰성 연구(2026)

서지: Stefan Grushko, Miroslav Schneider, Jiri Koziorek, Ibrahim A. Hameed, Zdenek Machacek (2026), Measurement Reliability of Non-contact Laser Triangulation Systems: Key Factors and Practical Recommendations, SSRN preprint, https://doi.org/10.2139/ssrn.6344169 ; https://ssrn.com/abstract=6344169 . 최종 심사 저널/권호는 not found.

데이터: 2026-03-02에 등록된 Zenodo 기록 https://doi.org/10.5281/zenodo.18836831 ; https://zenodo.org/records/18836831 . NLM의 데이터 카탈로그에 연구자가 쓴 README 및 CC BY 4.0이 표시된다: https://datasetcatalog.nlm.nih.gov/dataset?q=0001971591 . 이번 조사에서는 Zenodo 원기록 429, API 접근 실패로 NLM에 등재된 README를 확인했다. 데이터 라이선스는 카탈로그 표기에 근거한 CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); 포함 스크립트에 별도 권리 조건이 있는지 다운로드 후 점검할 것. 6개 ZIP 전체 byte 수, 개별 파일 행 수, 해시는 not found.

| 파일(README에 명시) | 관측 입력·출력 | 원문 그림 | 재사용 가능 범위와 금지 |
|---|---|---|---|
| img8_warmup.zip | S1, 시작 후 1.5시간, 5분 간격 거리 기록 | Fig. 8 | 상대 워밍업 잔차 및 시간 추세, 실제 정비 효과로 해석 금지 |
| img9_s1.zip | S1, 측정거리 범위 양끝, -30°~+30°, 5° 간격, LT1~LT6 조명 구성 | Fig. 9 | 조건별 거리 편차, 설정별 민감도 |
| img10_s2.zip | S2, 같은 거리·각도·조명 구성 | Fig. 10 | 재질/표면 그룹 대조 |
| img11_s3.zip | S3, 같은 거리·각도·조명 구성 | Fig. 11 | 재질/표면 그룹 대조 |
| img12_s4.zip | S4, 두 거리 끝점, -30°~+30°, LT1~LT6의 유효 각도 범위 | Fig. 12 | 유효 영역 및 결측 모델 |
| img14_s5.zip | S5, 두 거리 끝점, -30°~+30°, LT1~LT6의 유효 각도 범위 | Fig. 14 | 검출 가능 구간 대조 |

표 출처: https://datasetcatalog.nlm.nih.gov/dataset?q=0001971591 ; https://doi.org/10.5281/zenodo.18836831 . 엑셀 원자료와 분석용 엑셀/Python 파일이 README에 명시된다. S1~S3의 설계상 각도 수준은 (30-(-30))/5+1=13개이고 재질별 2×13×6=156개의 조건 조합(3개 재질 총 468개)이 예상된다. 이는 설계로부터 계산한 조합 수일 뿐 실제 원시 행 수, 독립 표본 수 또는 유효 관측 수가 아니다. LT1~LT6를 동일 조건의 독립 반복으로 취급하면 조명 효과가 잡음으로 섞인다. 각각 별도 구성으로 저장해야 한다.

확립: 저자 README에는 조건별 거리 편차와 유효 각도 자료의 존재가 명시되어 있다. 조건부: 논문 초록의 표면·환경·설정 민감도를 현재 장비에 그대로 이전할 수 없다. 독립 거리 기준의 교정 성적서/추적성·각도 오차, 센서 모델과 파장·수광각의 상세값, S1~S5의 독립 분광 반사율/BRDF, 각 반복의 센서 온도와 센서 원본 시각, 절대 거리 편향의 수치 표와 불확도, 두 평탄부가 있는 실물 단차 여부는 현재 접근 범위에서 not found. 따라서 이 자료는 E2 후보이지 E1이 아니다.

**취득/재현 절차(제안)**: DOI에서 버전을 고정하고 6개 ZIP과 README를 내려받아 원본을 불변 저장한다. 압축 해제 후 시트명/열명/단위를 원문과 대조하고, 분석 엑셀과 스크립트는 별도로 보존한다. 먼저 출판 그림과 동일한 거리 편차를 재계산한 뒤 통계 모델을 적합한다. 입력 reference value가 독립 스테이지인지, 동일 센서의 기준 시점인지 확인되지 않으면 상대편차 전용으로 승격 제한한다. 획득 실패 시 NLM의 메타데이터만 등록하고 데이터 시험은 blocked로 남긴다. 경사 중간점 전체 또는 한 조명 구성 전체를 묶어 홀드아웃할 수 있으나, 후자는 조명 범주 외삽임을 표시한다.

### 1.2 D02: Heczko 등의 설정·2축 경사 실험(2025)

서지: Dominik Heczko, Jakub Chlebek, Jakub Mlotek, Tomáš Kot, Lorenzo Scalera, Martin Dekan, Zdeněk Zeman, Zdenko Bobovský (2025), Sensors 25(6), 1772, Enhancing Data Collection Through Optimization of Laser Line Triangulation Sensor Settings and Positioning, https://doi.org/10.3390/s25061772 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11946083/ ; https://www.mdpi.com/1424-8220/25/6/1772 . 기존 T101에서 다룬 2021년 Heczko 논문과 별개의 연구다.

확립(해당 실험): Keyence LJ-X8080, 기준 거리 73 mm, Z 범위 ±20.5 mm, 한 프로파일 최대 3200점, 405 nm 광원. pitch -40°~+45°, roll -70°~+40°를 각각 1° 간격으로 순회하여 한 시편/순회에 86×111=9,546 자세를 만든다. Table 1은 센서 사양이고 Table 2는 시편 조건, Tables 3–4는 설정 가능 범위와 사용 설정, Algorithm 1은 입력 순서를 제공한다. 불투명 흑색·회색 플라스틱, 적색·주황·투명 플라스틱, 서로 다른 거칠기의 알루미늄을 포함한다. 알루미늄 Ra는 논문 표의 0.8, 1.6, 3.2, 6.3, 12.5(통상 µm로 해석하되 원파일 단위 확인). 두 LLT 센서로 초기 자세를 맞추었다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11946083/ .

원문 Data Availability Statement는 저자 문의라고 명시한다. 그러나 별도로 연구기관이 등록한 다음 부분 데이터는 공개 메타데이터로 확인했다. https://doi.org/10.5281/zenodo.15297220 ; https://zenodo.org/records/15297220 .

| 확인된 원파일 | 저장소 표시 크기 | md5(저장소 표기) |
|---|---:|---|
| orange_manual_2024_10_21_07_14_22.zip | 21.7 MB | 98da41633426583afb9fae88f5c4ce58 |
| red_manual_2024_10_18_15_05_44.zip | 13.3 MB | 2e6898dd133eba85940768e096f75510 |
| ReadMe.txt | 820 bytes | e67117990fba1abaa5739bbd9efac706 |

합계 표시 35.0 MB. 수동 설정의 적색/주황 투명 재질 자료이다. 원기록의 파일별 크기와 해시를 확인했지만 실제 다운로드한 바이트에 대해 검산하지 않았다. 논문 자체 CC BY 4.0과 데이터 ZIP의 라이선스는 별개이며 후자는 확인 범위에서 not found. 같은 논문의 불투명/알루미늄 원시 프로파일 전체, 자동 설정 원시 파일 전체, 실제 획득 시각, 독립 CMM 참 단차, 반사율, 불확도 및 보정 파일 공개 여부는 not found. 공식 다운로드 기록을 더 확보하거나 저자에게 요청해야 한다. 논문 전체 공개와 모든 실험의 데이터 공개를 혼동하지 않는다.

논문 Fig. 8–9에서 정의된 두 지표의 차이를 실무에서 반드시 보존한다.

$$
C_i=\frac{N_{\mathrm{det},i}}{3200},\qquad
Q_i=\frac{N_{|r_{ij}|\le 0.05\,\mathrm{mm},i}}{N_{\mathrm{det},i}}.
$$

i는 자세/프로파일, j는 검출점, r은 논문의 반복적 직선 적합 과정에서 산출하는 프로파일 잔차(mm), C는 검출점 비율, Q는 검출점 중 직선 근처에 있는 비율이다. 분모가 0인 Q는 정의하지 않는다. 예를 들어 논문 Fig. 9의 검출 2,915점, 기준 내 2,184점이면 C=0.91094, Q=0.74923이고 전체 예정점 기준 성공 비율 C×Q=2,184/3,200=0.6825이다(본 보고서의 계산). Q의 ±0.05 mm는 해당 연구의 프로파일 평가 기준이고 실제 단차 모델 허용치가 아니다. 출처: https://doi.org/10.3390/s25061772 .

핵심 결함/한계(조건부): 자기 프로파일에서 얻은 적합 직선에 대한 잔차는 절대 거리 편향이 아니다. 예를 들어 모든 z에 동일한 +100 µm 오프셋을 더해도 직선 적합 잔차가 그대로일 수 있다(수학적 반례). 그러므로 이 자료로 Q를 정확히 예측하더라도 b_H의 검증 점수는 부여하지 않는다. 투명 재질에서는 계면 혼동과 검출 실패의 스트레스 시험을 수행할 수 있으나, 기본 불투명 단일계면 모델의 교정 자료로 섞지 않는다. 센서·시편별 포즈 지도는 해당 센서에 종속된다. 저자도 다른 센서 기하와 재질로 일반화하기 어렵다고 명시한다. https://www.mdpi.com/1424-8220/25/6/1772 .

추가 시간 데이터: 논문 §3.2는 전원 직후 및 30분 간격으로 90분까지 스캔을 비교하고, 90분 뒤 실온 상태와 워밍업 상태 프로파일 간 ±0.016 mm의 차이를 보고한다. 이는 16 µm 규모의 관찰된 변화이지 Gaussian 표준편차나 일반적인 드리프트 계수, 정비 리셋량이 아니다. 원시 워밍업 파일은 not found. D01의 5분 격자와 별개 실험으로 저장한다. 출처: https://doi.org/10.3390/s25061772 .

## 2. 독립 참값 및 불확도 — 국제 비교를 실제 회귀 시험으로 사용

### 2.1 D03: EURAMET.L-S26, 1 µm~1 mm 홈 깊이 국제 비교

서지: Uwe Brand, Michael Matus, Laura Carcedo, Lukasz Slusarski, Gian Bartolo Picotto, Antti Lassila, Faith Hungwe, Olena Flys, Murat Aksulu, Vladimir Kosteev (2020), EURAMET project 1407, Measurement of groove depth standards in the range 1 µm up to 1 mm, Final Report, PTB/BIPM KCDB. https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d .

이 자료가 기존 NIST 인증 단차 사례보다 데이터 관점에서 보완하는 부분은 여러 기관의 보고값·측정 불확도·제외 플래그·기준기 안정성까지 한 번에 검산할 수 있다는 점이다. 보고서 자체는 공개 PDF이며 명시적인 데이터 재배포 라이선스는 not found. 원문 수치 인용과 출처 링크를 사용하고 별도 허가 없는 원본 파일 재배포는 피한다. 페이지 수는 본문 41쪽까지의 목차가 확인되며 파일 byte 크기는 not found. 원시 ASCII 9개 프로파일/홈을 제출하도록 §6.1에서 요구하지만, 보고서와 별도로 공개된 전체 ASCII 파일 묶음은 not found. Appendix B는 기관별 측정 결과 표이지 점별 프로파일의 대체물이 아니다.

| 명목 홈 깊이 (µm) | 비교 기준값 (µm) | 보고된 기준값 불확도 (µm, 확장) | 원문 표 |
|---:|---:|---:|---|
| 5 | 5.051 | 0.006 | Table 10 |
| 20 | 21.895 | 0.006 | Table 9 |
| 50 | 50.269 | 0.015 | Table 8 |
| 200 | 199.970 | 0.016 | Table 7 |
| 600 | 599.917 | 0.024 | Table 6 |
| 900 | 899.904 | 0.025 | Table 5 |

위는 기준값만 전사한 요약이다. 출처: EURAMET.L-S26 §8.2, Tables 5–10(본문 pp.20–22), Figs. 34–39의 확장 불확도 표기, https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d . Appendix A(pp.25~27)는 측정 장비와 불확도, Appendix B(pp.28~30)는 추가 측정값, Appendix C(p.31 이후)는 기관별 불확도 구성, Appendix D(p.40)는 세척 절차다. 명목 20 µm를 참값으로 쓰면 비교 기준값과 1.895 µm 차이가 생긴다는 점은 특히 좋은 단위 테스트이다(표에서 계산).

§5.2와 §6.1에서 위치별 깊이와 평가 폭을 공개한다. SN 497/499/502의 세 측정 위치 간격은 0.5 mm, EN19_7은 1 mm이며 50 µm 홈의 위치에 따른 기울기 66 nm/mm가 관측되었다. 이것은 **홈 깊이의 위치별 실제 변화**이지 센서 입사각 θ에 따른 오차가 아니다. Table 4의 평가용 홈 폭 w는 SN 497 1.772 mm, SN 499 1.749 mm, SN 502 1.708 mm, EN19_7(200/600/900 µm) 0.300 mm. 중앙 평가 폭은 w/3이다. 출처: 동일 보고서 §5.2, §6.1, Table 4. 이 규정은 스캔 위치·평가 구간을 함께 저장해야 하는 실측 근거다.

**실제로 알려진 결함과 개입 사례:** §8.3에서 UME의 깊은 홈(200/600/900 µm)과 VTT의 얕은 홈(5/20/50 µm) 결과가 기준값 계산에서 제외되었다. UME는 새 접촉식 장비의 깊은 영역 교정 부족, 긴 프로브 암 또는 교정일 차이를 가능 원인으로 논의하되 원인은 확정되지 않았다. VTT는 CSI 광학 프로파일러를 사용했고 일부 기준기 오염이나 교정 표준 부족이 가능 원인으로 언급된다. EN19_7의 세척 전후 결과를 Appendix B에서 구별하며 얕은 실리콘 기준기는 같은 방식으로 세척하지 않았다고 기술한다. 즉 청소 전후 라벨은 유용하나 무작위 배정된 센서 정비 실험도, 레이저 삼각측량 데이터도 아니다. 불량 결과를 삭제하지 말고 기준값 산출 제외 사유와 관측 자체를 함께 남긴다. 출처: 동일 보고서 §8.3, Appendix B, D.

수치 검산 사례: Table 7의 UME 측정값 201.039 µm, 기준값 199.970 µm, 차이 1.069 µm, 차이에 대한 확장 불확도 0.069 µm, 보고 E_n=15.50 및 기준값 기여 N. 1.069/0.069≈15.49(표의 반올림값을 이용한 계산). 이 사례는 큰 오차 또는 지나치게 작은 불확도가 합격으로 처리되지 않는지 시험할 수 있다. 레이저 모델의 계수로 적합하면 안 된다.

**확립: 비교 지표.** 독립인 기관 보고값 x_i(µm), 표준불확도 u_i(µm), 포함되는 기관 집합 I의 단순 역분산 가중 평균은

$$
w_i=u_i^{-2},\qquad x_w=\frac{\sum_{i\in I}w_ix_i}{\sum_{i\in I}w_i},\qquad
u(x_w)=\left(\sum_{i\in I}w_i\right)^{-1/2}.
$$

실제 기관 비교에서는 포함/제외, 기여 기관과 기준값 간 공분산, 기준기의 안정성 및 불확도 증가 처리가 추가될 수 있다. 비교의 degree of equivalence D_i=x_i-x_ref(µm), E_n=|D_i|/U(D_i)(무차원)이며

$$
U(D_i)=k\sqrt{u_i^2+u_{\mathrm{ref}}^2-2\,\operatorname{Cov}(x_i,x_{\mathrm{ref}})}.
$$

공분산 단위 µm², k는 포함인자이다. 기여 기관이 스스로 기준값에 포함되어 있을 때 독립 가정을 적용하면 잘못된 결과가 날 수 있다. 이 식은 분산 전파이며 기관별 실제 규칙은 보고서 §8을 그대로 따른다. 원문: https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d ; APMP 비교의 가중평균 정의 https://www.bipm.org/documents/20126/45452292/APMP.L-S7.pdf/9f10ad91-25dd-3af8-acb5-900cdbc17027 ; GUM https://doi.org/10.59161/JCGM100-2008E .

### 2.2 D04: APMP.L-S7, 비접촉식 나노 단차 기관 간 비교

서지: Rina Sharma, Girija Moona, Anusorn Tonmueanwai, Jariya Buajarern, Wang Shihua, Michael Matus, Takuma Doi, Kentaro Sugawara, APMP.L-S7 final report, BIPM (공개 보고서 2021년경; 정확한 저널 권호 not found). https://www.bipm.org/documents/20126/45452292/APMP.L-S7.pdf/9f10ad91-25dd-3af8-acb5-900cdbc17027 . 기술 프로토콜 https://www.bipm.org/kcdb/comparison/doc/download/957/apmp.l-s7_technical_protocol.pdf .

크기: 12쪽 보고서, 4개 단차 표준. 기술 프로토콜 Table 1의 명목값/시리얼은 8 nm(SHS-80 QC, 5904-97-06), 18 nm(SHS-180 QC, 5904-80-24), 88 nm(SHS-880 QC, 8897-37-16), 10 µm(SHV, 2727). 원문 §5(6쪽) 기관별 결과/표준불확도, §6(7쪽 이후) 비교 기준값 및 E_n, §7(11쪽) 결과 논의. 파일 byte 수, 재배포 라이선스, 전체 점별 원시자료 및 다중 경사 스캔: not found. 출처: 위 두 URL.

이 데이터는 단차 높이의 크기와 센서 해상도/불확도 요구 사이의 관계를 시험하는 별도 비교 대상이다. 현장 레이저 변위 센서가 수 nm 단차를 측정할 수 있다는 근거로 쓰면 안 된다. 비접촉 방법이라는 분류만으로 삼각측량과 동일시하지 않는다. 기술 프로토콜 Fig.3의 양·음 단차 및 중앙 ROI 정의는 단차 부호와 구간 평가의 합성 테스트에 재사용할 수 있다. 원문 라이선스 확인 전 원본 도표를 복제하기보다는 기하 테스트를 자체 생성한다.

### 2.3 D05: EUROMET.L-S15, 추가 얕은 단차 비교

L. Koenders(파일 표지의 작성자, 2005-11-28 final report; BIPM 목록상 Metrologia 2006, 43 Tech. Suppl. 04001), EUROMET Project 707, Step Height Standards. https://doi.org/10.1088/0026-1394/43/1A/04001 ; https://www.bipm.org/documents/20126/45452492/EUROMET.L-S15.pdf/9207964d-993a-c7f3-30b5-1ee20d408188 ; https://www.bipm.org/en/committees/cc/ccl/supplementary-comparisons .

3종 명목 40, 1000, 2000 nm; 여러 라인 폭(3, 6, 20, 100 µm)이 있고 비교에는 6 µm 폭을 사용했다. 위치 및 높이 정의 §4, 안정성 §6, SH0040/SH1000/SH2000 측정 결과 §7(본문 pp.11~13), 불확도 §8과 기준값 계산 §9. 공개 PDF 접근 가능, 점별 원시파일·재배포 라이선스·byte 크기는 not found. 원문이 비교에 사용하는 폭과 검증 알고리즘의 ROI 폭을 혼용하지 않도록 시험한다. 이 비교는 광점 폭이 홈 폭과 비슷한 레이저 장비의 정확도를 보장하지 않는다. 출처: 위 보고서.

### 2.4 D06: 독립 실물 기준기 취득 경로(서비스이지 공개 데이터는 아님)

NPL의 Surface texture calibration standards 공식 서비스는 2D/3D 표면 형상 및 단차 표준기 교정을 안내하고, NanoSurf 5의 간섭계 기반 이동량 측정을 설명한다. https://www.npl.co.uk/products-services/dimensional/surface-texture-calibration-standards . 일본 AIST Length Standards Group은 게이지 블록 쌍의 명목 길이 차 -10~+10 µm 및 step height gauge -10~+10 mm 서비스에 대해 각각의 확장불확도(k=2)를 안내한다. 단차 게이지 서비스 표기 8 nm, 게이지 블록 쌍은 명목 1/50/100 mm에 24/25/28 nm. https://unit.aist.go.jp/riem/lgt-std/en/standard/step_e.html . 수치는 기관의 교정 서비스 조건이며 설치한 레이저 시스템의 U나 구매 물품별 실제 성적서 값이 아니다. 가격, 납기, 개별 아티팩트 인증 파일, 재배포 라이선스 및 다중 각도 원시 데이터는 not found. 구매가 아니라 교정 의뢰·성적서 발급을 통해 취득할 후보로 등록한다.

주의: BIPM의 CMM step gauge(예 APMP.L-K5.n01, https://www.bipm.org/kcdb/comparison?id=1725 )는 여러 면 사이 중심 거리의 비교이며 본 질문의 표면 단차/홈 깊이와 자동으로 같은 measurand가 아니다. 참조 라이브러리에 geometry_type, measurand_definition, calibration_scope를 명시한다.

## 3. 이미지, 오픈소스, 공개 벤치마크: 검증할 모듈을 좁혀 사용

### 3.1 D07: WLI-Set — 실제 레이저 영상의 결손·가짜 검출

서지: Yuezeng Song, Zhenyan Ji, Xiaoxuan Guo, Yihan Hsu, Qibo Feng, Shen Yin (2024), Scientific Data 11, 462, A comprehensive laser image dataset for real-time measurement of wheelset geometric parameters. https://doi.org/10.1038/s41597-024-03288-y ; https://www.nature.com/articles/s41597-024-03288-y . Data Records 및 Fig.8에서 다운로드 DOI https://doi.org/10.6084/m9.figshare.25040747.v3 가 지정된다.

규모: 원본 2710장의 다중 레이저선 영상, 각각에 대응하는 Label, Inpainted, Centerline 4계열. 기본 영상 총 4×2710=10,840장(시각화용 추가 파일 제외), 서로 독립한 제품 표본은 10,840개가 아니다. 원 영상 1280×1024 px를 800×672 px로 잘랐으며 파일 형식 JPG이다. Origin.zip, Label.zip, Inpainted.zip, Centerline.zip을 확보해야 한다. 원문은 데이터 제작 과정에서 Photoshop으로 광점/끊김을 표시하고 HALCON 21.11의 line_gauss 기반으로 중심선 라벨을 만들었다고 설명한다. 출처: 논문 Methods, Data Records, Code availability, https://www.nature.com/articles/s41597-024-03288-y .

논문 CC BY 4.0; 실제 Figshare 레코드는 DOI 리디렉션 접근 실패 때문에 데이터 파일별 라이선스, 총 byte 및 해시 not found. 논문 라이선스가 자료 자체의 권리를 확정한다고 간주하지 말 것. 논문에서 별도의 커스텀 코드 사용이 없었다고 명시한다. HALCON은 이 패키지에서 공개된 재현 코드가 아니다.

검증 가능: 영상 끊김 검출, 가짜 광점 제거, 중심선 추출기의 라벨 일치, 결측 마스크 유지. 검증 불가: 독립 물리 참 중심선(라벨은 특정 소프트웨어에 의존), 절대 mm/µm 거리 편향, 단차 기준값 및 측정 불확도, 조명/정비 시간. 결손 라벨은 광학 영상의 결손으로 사용하며 제품의 실제 파손과 혼동하지 않는다. JPG 손실압축을 거친 정수 라벨을 로딩한 후 고유 값과 경계 클래스 분포를 확인하고 원본-라벨 매핑을 검산한다(잠재적 형식 위험이지 발견된 실제 라벨 오류라는 주장이 아님).

평가 정의(제안):
$$
P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN},\quad
F_1=\frac{2PR}{P+R},\quad
\operatorname{RMSE}_{px}=\sqrt{\frac{1}{n}\sum_{j=1}^n d_j^2}.
$$
TP/FP/FN은 해당 영상 결손 클래스 픽셀 수, d_j는 매칭된 예측점과 라벨 중심선 사이 거리(px), n은 사전 정의한 매칭 점 수. 매칭 실패율은 전체 라벨 예정점 분모로 별도 보고한다. 원본 촬영 세션/차륜 ID로 분할하고 그 ID가 없으면 최소한 원본과 그 파생 라벨 네 계열이 서로 다른 split에 들어가지 않도록 한다. 중심선 라벨의 오차는 독립 참값 오차와 다르므로 이 시험을 통과해도 광학 편향 검증은 하지 못했다.

### 3.2 D08: Laser Scanner Toolkit — 기하/단차 알고리즘의 합성 회귀 테스트

https://github.com/LuoW0703/laser-scanner-toolkit . C++17, MIT. README에는 Zhang 카메라 교정, 광평면/운동축 교정, 광선-평면 교차, 합성 스캔, 평면 분할, 단차/부피 측정 및 validation 프로그램이 공개되어 있다. 파일 구조: src/calib/, src/recon/, src/proc/, src/sim/, validation/, tests/, demo/; demo_full_pipeline은 생성 결과를 output/에 저장한다. 사용자는 저장소 clone 후 CMake 빌드하여 자체 환경에서 재현할 수 있다. README 예시의 LSC_BUILD_BENCHMARKS, LSC_BUILD_FUZZERS, LSC_ENABLE_COVERAGE 옵션은 시험 자동화 후보이다. 용량, 총 fixture 수, 버전별 안정성 및 실제 장비 대조 시험 결과는 not found. 이번 조사에서 빌드나 소스 단위 감사 미실시. MIT는 코드의 재사용 근거이며 별도 종속성 라이선스 및 포함 데이터 권리는 확인해야 한다. 출처: 위 저장소와 https://github.com/LuoW0703/laser-scanner-toolkit/blob/main/LICENSE .

채택 범위: 이상 기하, 좌표 변환, 스캔 경로, 평면 적합, 단차, 경계 조건, 파일 입출력 및 회귀 시험. 합성 데이터의 ground truth는 생성기 내부 정답이며 독립 실측이 아니다. 실제 스페클 위상·공간 상관, 표면 반사·다중 반사와 센서 펌웨어의 오차를 구현했는지는 코드 감사 전 not found. 단차가 정확히 계산된 합성 예제를 실제 장비 정밀도로 홍보하지 않는다. 특히 공통 엔진과 별도 코드로 구현하더라도 같은 공식에 동일 오류가 있을 수 있어 해석적 정답 fixture를 추가한다.

### 3.3 D09~D12: 공개 코드 추가 후보

| ID / 소스 | 라이선스·크기 확인 | 취득/재현 대상 | 용도와 확인되지 않은 점 |
|---|---|---|---|
| D09 Parsley, Christoph Heindl, Matthias Plasch (2010 copyright), https://github.com/cheind/parsley | BSD 3-clause 형태의 명시 라이선스; 소스/데이터 총 용량 not found | clone; Parsley.Core.LaserLineAlgorithms, LaserPlaneAlgorithms, Tests | 중심선/광평면 교정 대조. 예전 Visual Studio 솔루션·카메라 하드웨어 의존, 현 환경 빌드·독립 단차 기준 데이터 not found |
| D10 songyuncen/laser-triangulation, https://github.com/songyuncen/laser-triangulation | 코드 LICENSE 파일 존재, 정확한 조건 not found; 이미지 전체 크기 not found | README의 이미지 다운로드와 CMake/OpenCV; extract_laser_line.cc, reconstruction.cc, calibrate_sheet_of_light_calplate.cc | HALCON 예제를 OpenCV로 재구현한 후보. README 자체가 중심선 추출의 강건성과 정확도 부족을 명시. 이미지 권리, 실측 불확도 및 교정 표준기 not found |
| D11 zyc-216/Calibrate-Line-scan-Camera, https://github.com/zyc-216/Calibrate-Line-scan-Camera | MIT 표기, 파일 byte not found | HG450CalibBoard/, LineImages/, C++ 소스 | 여러 교정판 영상과 광평면 적합 구조. HALCON에 의존하는 점 추출, 재현된 장비 정확도·참 단차 not found |
| D12 pablolird/laser-scanner-3d-reconstruction, https://github.com/pablolird/laser-scanner-3d-reconstruction | MIT 코드, 입력 데이터 미포함·라이선스 제외. README상 180개 조사+180개 비조사 720×1280 영상(실제 재배포 없음) | reconstruct.py, evaluate.py, 카메라/광평면과 점-메시 평가 | 합성 턴테이블 사례; 학과 과제에서 제공한 입력/ground truth mesh가 공개되지 않아 완전 재현 불가. README 보고 median 3.2 mm, mean 4.7 mm는 해당 예제 값이지 우리 센서 성능 아님 |

각 행의 URL이 README/소스/라이선스 표시 근거다. 모든 도구의 빌드·정확성 검증 미실시. 공개 코드라 해도 LICENSE가 확인되지 않거나 비자유 종속성이 필요한 경우 참조만 하고 직접 통합하지 않는다. 최신 스타 수나 인기도가 정확도의 증거가 아니므로 평가에 사용하지 않았다.

### 3.4 D13: NMI 소프트웨어 표준(softgauge)

NPL의 공식 자료는 F1을 계산 결과를 알고 있는 시험 프로파일, F2를 참조 알고리즘으로 구분한다. 표면 소프트웨어 시험용 자료와 2011년 면적 표면 분석 프로젝트 설명: https://www.npl.co.uk/research/dimensional/surface-metrology/texture-software . NIST의 Internet-based Surface Metrology Algorithm Testing System에서는 로그인 후 2D/3D Virtual SRM 데이터와 분석 도구를 제공한다고 안내한다. https://physics.nist.gov/VSC/jsp/UseSystem.jsp . 사용 화면은 확인했지만 실제 로그인/다운로드/특정 단차 fixture의 결과 및 총 개수는 not found. NIST 안내는 미국 연방직원 개발 소프트웨어라는 점을 명시하며, 제3자 데이터/외부 파일의 개별 라이선스까지 자동으로 동일하다고 보지 않는다. NPL 패키지 라이선스·총 byte·단차 중심 raw 파일 목록은 not found.

활용(관행 및 제안): 실제 센서와 무관한 수치 처리 검증을 별도 단계로 둔다. 표면 높이·필터·ROI/평면 추정의 검증 자료가 확인될 경우 기존 알고리즘 결과와 대조한다. 해당 서비스가 레이저 각도별 거리 편향이나 실물 기준의 불확도를 검증하는 것은 아니다. 고유한 단차 softgauge가 없다면 다음 절의 해석적 fixture를 우선 만든다.

### 3.5 D14: 공장 검사 분류의 보조 벤치마크와 경쟁

Paul Bergmann, David Sattlegger, Carsten Steger (2022), The MVTec 3D-AD Dataset for Unsupervised 3D Anomaly Detection and Localization, VISAPP/VISIGRAPP, pp.202–213, https://doi.org/10.5220/0010865000003124 . 공식 데이터 https://www.mvtec.com/research-teaching/datasets/mvtec-3d-ad : 10개 범주, 4,000개 이상의 산업용 3D 센서 스캔, 정상 train/validation 및 이상 라벨 test, 다운로드 폼과 Python 평가 코드. 데이터 CC BY-NC-SA 4.0으로 상업 목적 사용 금지; 코드의 별도 라이선스와 총 byte는 not found. 정식 제품 탑재/업무 사용은 권리자와 확인할 때까지 보류한다.

이 데이터는 실제 제품 이상과 검사 관측의 분류 구조, 테스트 분리, 결측 관리의 보조 시험에만 활용한다. 이상 위치 라벨을 추적성 있는 단차 참값 또는 계측 편향 정답으로 해석하지 않는다. 경사·거리·반사율·기준기·정비 이력을 동시에 가진 실측 단차 편향 경쟁, 공개 리더보드, 공통 채점 데이터셋: not found. 일반 3D 이상탐지의 리더보드 성능을 T101 검증의 대용으로 등록하지 않는다.

### 3.6 폐쇄된 데이터도 연구 판단에 유용하다 — 실제 검사 개입의 벤치마크

Guerino Gianfranco Paolini, Sara Casaccia, Matteo Nisi, Cristina Cristalli, Nicola Paone (2026), Instruments 10(1), 7, Evaluation of Gap and Flush Inspection Algorithms in a Portable Laser Line Triangulation System Through Measurement System Analysis (MSA), https://doi.org/10.3390/instruments10010007 ; https://www.mdpi.com/2410-390X/10/1/7 .

동일 자동차 14개 측정점×4명 작업자×3회 무작위 순서 반복, 정렬 보조 치형 유/무의 두 조건에서 같은 영상에 GC, FIR, Steger 세 방법을 적용했다. 설계상 168회/조건, 총 336회 영상 측정 조합이며 세 알고리즘을 적용해도 독립 획득 수는 증가하지 않는다. Table 2에 계산시간 및 GRR이 공개된다. Data Availability Statement는 개인정보 관련 제한으로 자료가 공개되지 않는다고 명시한다. 원시 영상/개별 관측·코드/라이선스/전체 byte·독립 교정 참 단차는 not found. 논문 공개 표는 참고하고 이 데이터를 다운로드 가능한 데이터셋으로 집계하지 않는다.

| 알고리즘 | 정렬 보조 유 / 무 처리시간 (s) | 정렬 보조 유 / 무 flush GRR (mm) |
|---|---:|---:|
| GC | 0.29 / 0.29 | 0.058 / 0.079 |
| FIR | 0.38 / 0.38 | 0.059 / 0.100 |
| Steger | 1.12 / 1.32 | 0.058 / 0.078 |

출처: https://www.mdpi.com/2410-390X/10/1/7 , Table 2. 이 GRR은 해당 측정시스템의 반복/재현 변동이며 절대 편향과 다르다. 논문 §3.6의 정의에서 R_po=max_t x_opt-min_t x_opt, EV=K1 평균(R_po), AV=sqrt((K2 X_diff)^2-EV²/(P T)), GRR=sqrt(EV²+AV²); x는 mm, p는 측정점, o는 작업자, t는 반복, P=점 수, T=반복 수, X_diff는 작업자 평균의 범위(mm), K1/K2는 반복/작업자 수별 통계 계수(무차원). 음의 제곱근 인자가 발생하는 구현 정책은 명시할 필요가 있다. 해당 연구의 처리시간은 특정 임베디드 장비의 알고리즘 시간이지 생산 라인 전체 사이클/정비시간이 아니다. 실제 장비별 계측 비용계수는 별도 필요하다.

이 논문의 의미: 같은 입력 영상을 두 알고리즘이 처리하면 검사 소프트웨어 개입의 효과를 제품 변동과 분리할 수 있다. 정렬 보조 변경은 별도 영상 획득 개입으로 관리한다. 공개 자료가 없어 실제 정책 성능 회귀 시험에는 사용할 수 없으나 새로운 자체 개입 시험의 설계 근거가 된다.

## 4. 데이터에서 식을 도출하는 방법 — 범용 계수라고 주장하지 않는다

### 4.1 공정 경계와 입력 스키마

기존 보고서의 광학 상세 모델을 반복하지 않고 **검증용 계약**을 좁힌다. 아래 필드는 우리 데이터 수집/정규화 제안이다. D01의 거리·경사·조명(https://doi.org/10.5281/zenodo.18836831), D02의 포즈/설정/프로파일(https://doi.org/10.3390/s25061772), D03의 교정 깊이·ROI·불확도(https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d)를 결합하는 설계다.

| 필드 | 단위·의미 | 데이터 출처 및 현재 결손 |
|---|---|---|
| d_ref, d_obs, d0 | mm, 독립 스탠드오프·센서 출력·기준거리 | D01 참조 기준의 추적성 확인 필요, D02 명목 73 mm |
| theta, phi, pose_xyz | deg, deg, mm; 조사축과 표면 법선 및 방위각 또는 회전행렬 | D02 roll/pitch를 센서 좌표로 변환; D01 1축 경사 |
| lambda, beta, aperture | nm, rad, 무차원 개구수 또는 rad | D02 405 nm; beta와 개구의 교정 데이터 not found |
| reflectance, BRDF, I, exposure, gain | 반사율 무차원, BRDF sr⁻¹, 수광 counts, µs, 상대 이득 | D01 조명/재질 범주, D02 설정 및 재질; 독립 파장별 반사율/BRDF not found |
| artifact_serial, H_ref, U_ref, k | 식별자, µm, µm, 무차원 | D03 및 D04 비교 기준값; 실제 우리 물품별 교정 별도 |
| scan_id, xy, roi_id, raw_z, valid, invalid_reason | 위치 mm, 관측 µm, 논리 및 원인 코드 | D02 자세별 프로파일 일부 파일; 에지 양측의 실제 독립 참값 not found |
| sensor_id, session_id, time_s, event | 장비, 세션, s, 개입 라벨 | D01 워밍업/조명, D02 수동/자동; 정비 개입 원시 이력 not found |
| reference_method, traceability, uncertainty_components | 기준 방법, 교정 성적서 및 불확도 구성 | D03 Appendix A/C; 레이저와 동일한 단차의 다중 경사 쌍 not found |
| machine_id, start_s, end_s, occupied_resources | 자원 ID, s | 실제 현장 검사/정비 이력 및 기회비용 not found |

실물 경계: 불투명한 두 평탄부 및 천이부에 대한 광학 센서 관측. 회전 스테이지/독립 기준기에서 d 및 자세를 측정하고, 광원 파장에서 반사판 대조 또는 BRDF 측정을 수행하며, 별도 CMM/CSI/접촉식 교정기에서 같은 ROI의 참 단차를 취득한다. 이는 권고이며 공개 데이터에 이 모두가 이미 들어 있다는 뜻이 아니다. 분광 반사 정의 참고: https://doi.org/10.6028/NIST.SP.250-101 . D02의 설정이 다른 경우 수광 intensity를 절대 반사율로 바꾸지 않는다.

### 4.2 최소 거리 편향 표와 식별 가능성

같은 표면 m, 거리 구간 및 조명/설정 a에서 독립 거리 잔차를

$$e_{i}=1000(d_{\mathrm{obs},i}-d_{\mathrm{ref},i})\quad[\mu \mathrm m]$$

로 정의한다. d는 mm. 참조값이 센서 자신의 초기값뿐이면 e_rel로 이름을 바꾸고 절대 편향으로 등록하지 않는다. 조건 셀 c=(sensor,m,a,theta,phi,d)에서

$$\widehat b_c = \frac{1}{n_c}\sum_{i:A_i=1}e_i,\quad
\widehat\sigma_c^2=\frac{\sum_{i:A_i=1}(e_i-\widehat b_c)^2}{n_c-1},\quad
\widehat p_c=\frac{n_c}{N_c}.$$

n_c는 유효 거리 관측, N_c는 전체 시도, A_i는 유효 플래그. b는 µm, sigma²는 µm², p는 무차원. n_c=0이면 bias 불명, n_c<2이면 분산 불명. 조명별/재질별 반복을 섞어 sigma를 만들지 않는다. 같은 시편·연속 프레임 상관이 있으면 세션/공간 블록을 분석 단위로 사용한다.

D01에는 두 거리 끝점이 있으므로, 원자료 확인 후 거리 선형 보간의 기울기를 계산할 수 있다.

$$
s_{\theta,m,a}=\frac{b(d_2,\theta,m,a)-b(d_1,\theta,m,a)}{d_2-d_1}\quad[\mu\mathrm m/\mathrm{mm}].
$$

두 점으로는 중간 비선형성을 확인할 수 없으므로 두 끝점 사이의 선형식은 제안이며 거리 중간점이 별도 홀드아웃이 되기 전 미검증이다. 각도 인접 교정점의 차분으로

$$
g_j=\frac{b(\theta_{j+1})-b(\theta_j)}{\theta_{j+1}-\theta_j}\quad[\mu\mathrm m/\mathrm{deg}]
$$

를 얻을 수 있다. 서로 다른 거리·재질·조명 조건을 고정해야 한다. 각도 정의와 부호는 메타데이터에 포함한다. D01 ZIP 내부 수치가 읽히지 않았으므로 s/g의 실측 수치 범위, 시편별 반사율 계수, 시간상수의 보편적 범위는 not found. D01의 ±30° 시험범위는 운전 가능 범위 보장이 아니다. D02의 넓은 자세 시험은 일부 자세에서 검출되지 않는 실험까지 포함하며 검출 가능한 전체 공간을 나타내지 않는다. https://datasetcatalog.nlm.nih.gov/dataset?q=0001971591 ; https://doi.org/10.3390/s25061772 .

워밍업에 대해서는 D01에서 초기와 후속 시점의 상대 거리 차가 실제로 얻어지는 경우, 예를 들어

$$ b_T(t)=b_\infty+(b_0-b_\infty)\exp(-t/\tau) $$

를 후보로 적합하고, 미포함 후기 시점에 검증한다. t, tau는 s, b는 µm. 단일 지수식은 제안일 뿐 열평형의 실측 법칙으로 확립되지 않았다. 실제 데이터에 맞지 않으면 구간별 시간표를 채택한다. 전원 재기동/세척/교정/물리 조정은 별개의 이벤트이며 동일 리셋 상수를 공유하지 않는다. D01과 D02의 시간 기록에 근거한 시험 제안: https://doi.org/10.5281/zenodo.18836831 ; https://doi.org/10.3390/s25061772 .

### 4.3 기하·에지·스페클이 서로 섞이지 않는 시험식

공개 코드의 이상 기하 회귀용으로 레이저 평면 n_L·X+q=0에서 카메라 광선 X=l r에 대입하면 l=-q/(n_L·r). 단위 법선 n_L과 방향 r은 무차원, q와 l은 mm, X는 mm. 테스트는 동일 기하에서 계산된 좌표와 해석적 결과의 차이(mm)를 평가한다. 코드 참조: https://github.com/LuoW0703/laser-scanner-toolkit ; https://github.com/songyuncen/laser-triangulation . 이는 대수적 유도이며 물리 정확도 보장이 아니다.

표면의 두 평탄부 L,U에 대해 동일 좌표의 기준 높이 H_ref와 광학 추정 높이 H_obs를 정의하고(µm),

$$
H_{\mathrm{obs}}-H_{\mathrm{ref}}=(b_U-b_L)+(\epsilon_U-\epsilon_L)+b_{\mathrm{edge}}+b_{\mathrm{align}}.
$$

b는 µm, epsilon은 광학 잔차(µm); b_edge는 혼합 광점/필터/에지 제외 정책으로 인한 높이 편향, b_align은 제거되지 않은 좌표 오정렬 편향. 이상 기하와 독립 평탄부 적합으로 b_align을 제거했다면 또 더하지 않는다. b_U와 b_L은 동일한 거리/조명/재질 상태에 반드시 같은 부호로 매핑하며 D01의 거리 잔차 부호는 높이축 정의에 따라 바뀔 수 있다. 두 평탄부가 모두 유효해야 H_obs를 제공한다. 데이터가 단일 평탄부뿐이라면 b_U-b_L을 합성할 수는 있으나 이를 실물 단차 검증으로 세지 않는다.

가림의 기하 단위 테스트에서는 조사 광선과 수광 광선 모두에 대해 표면보다 앞에 다른 교차가 없는지를 계산한다. 시야 마스크 V_L, V_C ∈ {0,1}. 유효점 A=V_L V_C D에서 D∈{0,1}은 반사·포화·검출기의 조건부 유효성이다. D의 확률 표는 D02의 평탄 시편 유효율로 시험할 수 있지만 단차 뒤의 광학 가림 정답은 별개다. 기하적 가림과 재질에 따른 미검출은 같은 원인 코드가 아니다. D02, WLI-Set 및 합성 구현의 보완관계: https://doi.org/10.3390/s25061772 ; https://doi.org/10.1038/s41597-024-03288-y ; https://github.com/LuoW0703/laser-scanner-toolkit .

스페클과 잔차 분산은 구별한다. 일반 삼각측량에서 스페클이 있는 경우의 근본 불확도는 기존 보고서가 사용한 Dorsch, Häusler, Herrmann(1994), Applied Optics 33, 1306–1314, https://doi.org/10.1364/AO.33.001306 의 조건부 결과를 참조한다. 본 관점에서 새로 찾은 **위상/개구/광점/독립 참거리까지 함께 주는 공개 스페클 원시 자료 및 스페클만 분리한 분산 계수: not found.** 거리 잔차에는 스테이지 흔들림, 온도, 반사, 필터, 센서 전기 잡음도 포함될 수 있다. 스페클 모델을 채택하더라도 잔차 전체를 스페클로 명명하지 않는다.

두 평탄부의 평균 잔차 공분산을 포함한 단차 반복 분산은

$$
\sigma_H^2=\sigma_{\bar U}^2+\sigma_{\bar L}^2-2\operatorname{Cov}(\bar\epsilon_U,\bar\epsilon_L).
$$

공간 상관을 포함한 ROI 평균의 분산은

$$
\operatorname{Var}(\bar\epsilon)=\frac{\boldsymbol 1^\mathsf T\Sigma\boldsymbol 1}{n^2},
$$

Σ는 n×n 잔차 공분산(µm²), n은 ROI 내 유효점 개수이다. 두 ROI가 같은 광학 헤드의 드리프트를 공유하면 공통 성분을 별도 유지한다. 이는 분산의 대수적 정의에 기반한 제안(불확도 참고 https://doi.org/10.59161/JCGM100-2008E ). 시간·공간별 실측 공분산에 필요한 독립 기준과 반복 데이터는 not found.

### 4.4 공개 계수 및 운전 범위에 대한 명시적 판정

| 항목 | 수치 및 조건 | 사용 판정 | 출처 |
|---|---|---|---|
| D01 실험 각도 및 거리 | -30~+30°, 5° 간격(S1~S3), 두 거리 끝점, 6 조명 구성 | 조건별 자료 존재; 실제 b/s/g 범위 not found | https://datasetcatalog.nlm.nih.gov/dataset?q=0001971591 |
| D02 LJ-X8080 선형성 사양 | ±0.03% FS, FS=41 mm, 환산 ±12.3 µm | 장비 사양; 실제 단차 편향의 표준불확도 아님 | https://doi.org/10.3390/s25061772 |
| D02 워밍업 변화 | 90분 상태 대 초기 상태 ±16 µm | 시간 상태 필요성, tau/영점계수 not found | https://doi.org/10.3390/s25061772 |
| D02 설정 | 405 nm, 10 mW 최대, 기준 73 mm, ±20.5 mm Z범위; roll/pitch 격자는 §1.2 | 같은 장비 조건만 등록, 검출 envelope는 실측 마스크 | https://doi.org/10.3390/s25061772 |
| D03 참조값 불확도 | 위 6개 홈의 확장불확도 0.006~0.025 µm | 기준기 비교 데이터; 레이저 불확도에 대입 금지 | https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d |
| 2026 flush 개입 | 특정 방법·정렬 치형 조건의 GRR 0.058~0.100 mm | 반복/재현성 규모; 장비 편향 및 공장 시간 계수 아님 | https://doi.org/10.3390/instruments10010007 |
| 범용 반사율, 각도, 에지, 스페클 계수 | not found | 실측 없이 배포 금지 | D01~D03 및 D07 공개 범위의 비교 |
| 유지보수 시간/재교정 효과 분포 | not found | 현장 이력 확보 필요 | https://doi.org/10.3390/instruments10010007 ; D01 |

운전 envelope(제안)는 센서·파장·재질·설정·거리·2축 자세·유효성·평가 ROI가 교정된 셀의 집합으로 관리한다. 명목 사양만으로 모든 영역에 정확도 보장을 하지 않는다. 범위 밖, 완전 차폐, 잘못된 계면 선택, 포화, 유효점 부족은 unsupported 또는 invalid로 출력한다. 모델 불확도 확대만으로 구조적으로 잘못된 계면을 정상 측정으로 간주하지 않는다.

## 5. 재현 가능한 시험 세트와 held-out 계약

### 5.1 3층 시험을 구분하는 이유

A. 소프트웨어 verification: 수학적 해석 정답, 합성 데이터, 비교표 숫자. B. 부분 모듈 validation: 독립성 확인된 공개 거리 관측, 실제 검출 이미지. C. 독립 실물 단차 validation: 봉인한 기준기와 레이저 다중경사 원자료. A/B의 합격을 C 합격으로 승격하지 않는다. 이는 본 보고서의 검증 설계 제안이다. 근거가 되는 자료: https://www.npl.co.uk/research/dimensional/surface-metrology/texture-software ; https://doi.org/10.5281/zenodo.18836831 ; https://doi.org/10.3390/s25061772 ; https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d .

### 5.2 V1: 소프트웨어용 공개 숫자 및 신규 해석 fixture

D03의 Table 7에서 기준값 199.970, UME 관측 201.039, 비교차 1.069 µm와 E_n>1을 입력으로 삼는다. 출력은 unit conversion, 제외 플래그 보존, 비교차, 정규화된 오차다. 원문 숫자가 이미 보였으므로 **회귀시험이지 held-out이 아니다.** 위 §2.1의 URL과 표 위치를 fixture에 기록한다.

신규 합성 케이스(제안값이며 실측값 아님): 두 평면 z=a x+c_L 및 z=a x+c_U, x/z mm, a=tan(20°), 법선 단차 H_n=0.200 mm. 같은 x에서 z 차는 H_z=H_n sqrt(1+a²); x가 다르면 aΔx가 추가된다. 참값이 고정된 상태에서 공통 영점 +10 µm만 추가하여 단차 차분에서 사라지는지 확인한다. 다음 거리 비례 편향을 상부에만 추가하거나 한 평탄부를 가리면 각각 nonzero bias, invalid가 나와야 한다. 오차 단위 µm. 이산 시뮬레이터는 mm→µm 단위 처리와 부호, 비가용 상태에서의 미검사, 저장/복원 후 동일한 이벤트 스트림을 시험한다. 허용 수치(예: 해석 좌표 오차 10^-6 mm)는 계산 정밀도 요구에서 사전 설정하며 실물 센서 오차 허용치가 아니다.

### 5.3 V2: D01 공개 거리 홀드아웃(부분 검증)

실행 전제: 원본 ZIP 확보, 독립 reference value와 자세 및 반복 구조 확인. 원시 열·단위와 시각이 아직 확인되지 않았으므로 프로토콜 제안 상태다. 공개 데이터임을 고려하여 예측 작성자에게 원자료를 직접 공개하지 않고 독립 담당자가 분할·봉인한다.

- 대상: S1~S3, LT1~LT6 각각, 두 거리 끝점.
- 훈련 각도: {-30,-20,-10,0,10,20,30}°. 홀드아웃: {-25,-15,-5,5,15,25}°. 각도 수는 데이터 README의 5° 격자로부터 고안한 분할이다.
- 입력 이력: 각 재질/거리/조명 조합에서 원자료에 기록된 각도 순서, 샘플 타임스탬프와 초기 상태를 원래대로 재생한다. 원자료의 시간이 없다면 정적 cell 검증으로만 실행하고, 가짜 timestamp로 동적 정확성을 평가하지 않는다.
- 홀드아웃 예상 설계 수는 3×6×2×6=216 조건 조합; 결측 포함 전체 시도와 유효 수를 함께 기록한다. 실제 row count not found.
- 출력: 조건별 거리 잔차의 평균(µm), 분산(µm²), 유효율(0~1). 각도 보간의 error = b_pred - b_observed (µm).
- 워밍업: 별도 img8에서 0~60분 학습, 65~90분 봉인 검증이라는 시간 분할을 제안한다. 5분 간격을 사용하되 실제 timestamp 누락 시 blocked. 단일 연속 시계열이므로 새 센서나 새 세션에 대한 독립 일반화 시험으로 간주하지 않는다.
- 두 거리 사이 중간 스탠드오프의 실측 홀드아웃은 not found. 레이저 단차 H_obs와 정비의 경제적 검증은 not found.

출처 및 프로토콜 근거: https://doi.org/10.5281/zenodo.18836831 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0001971591 . 예측/점수 실행: not found. 이 공개 데이터의 모든 결과값을 예측 팀이 읽기 전에 분할을 봉인해야 진정한 held-out 절차가 된다. 이미 읽은 README/요약 그림을 이용한 사후 검증은 retrospective라고 따로 표시한다.

### 5.4 V3: D02 설정 및 유효율 검증

D02 9,546자세 중 pitch의 홀수 각도를 홀드아웃(제안)하고 짝수 pitch에서 학습한 유효율 지도를 검증한다. roll은 원래 순서를 유지한다. 한 자세의 3200점을 독립한 3200개 제품으로 보지 않는다. 측정 중 조건이 시간 순서와 교락될 수 있어 동일 원본과 파생 데이터는 모두 한 split으로 관리한다. 공개로 확인된 두 수동 투명 시편 ZIP은 기본 불투명 모델의 외부 스트레스 시험에만 사용하고 자동/불투명 교정 파일 미확보 시 해당 본 시험은 blocked. 데이터 및 장비 근거: https://doi.org/10.5281/zenodo.15297220 ; https://doi.org/10.3390/s25061772 .

예측은 C_i, Q_i와 invalid 원인별 비율이다. 가림과 재질 검출을 별도로 식별할 라벨이 없으면 전체 결측 비율만 채점한다. 원문에서 설정별 그림을 먼저 본 경우 정확한 수치를 독립 평가하는 별도 파일 holdout으로 교체한다. 독립 물리 단차 검증 not found.

### 5.5 V4: 필요한 실제 다중 경사 실물 단차 홀드아웃 — 독립 취득 계획

공개 자료의 결손을 메우는 최소 신규 실험(제안). 실제 실행되지 않았다. D03의 다양한 교정 깊이와 평가 ROI(https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d), D02의 두 축 자세 절차(https://doi.org/10.3390/s25061772), D01의 시간 이력(https://doi.org/10.5281/zenodo.18836831)을 결합한다.

독립 측정실에서 두 시리얼 이상을 교정한다. 한 시리얼 및 세션은 전부 보류한다. 크기 목표는 예를 들어 50/200/900 µm의 불투명 홈 또는 돌출 단차; D03의 명목을 참고한 *실험 설계*이며 실제 그 순회 기준기를 보유한다는 의미가 아니다. 성적서에는 각 ROI의 높이, 교정 방법, 포함인자, U, datum, 평면 기울기, 열 조건을 포함한다. 시편 반사율/조도는 독립 측정하고 헤드 스탠드오프 및 회전각은 별도 교정 스테이지로 확인한다. 대체 표준 서비스: https://www.npl.co.uk/products-services/dimensional/surface-texture-calibration-standards ; https://unit.aist.go.jp/riem/lgt-std/en/standard/step_e.html .

예시 시퀀스(시간은 제안, 장비마다 변경하여 결과를 보기 전 확정):

| t(s) | 장비/제품 입력 | 검사·정비 개입 | 예측해야 하는 관측 |
|---:|---|---|---|
| 0 | 전원 ON, 기준기 고정, d0 | 없음 | 센서 상태 초기화, 실제 H 불변 |
| 300, 600, …, 5400 | 기준 자세 0°, 동일 d0 | 워밍업 반복 기준 측정 | 상대 거리 드리프트(µm), 유효률 |
| 5460, 5520, 5580 | 각각 -15°, +15°, 0°, d0 | 방향 변경 | H_obs, bias, 유효점, 기하 가림 |
| 5640, 5700 | d0-Δd, d0+Δd, θ=+15° | 스탠드오프 변경 | 거리 계수 및 단차 잔차 |
| 5760, 5820 | 동일 d0, +15°, 고정 시편 | 노출/필터 A→B | 검출·편향 차이, 검사 시간 |
| 5880~6180 | 같은 제품·기준기 유지 | 센서 정비 자원 점유(300 s 예시) | 검사 불가/대기; 제품 참값 유지 |
| 6240, 6300, 6360 | -15°, +15°, 0° | 정비 종료 및 독립 재검증 | 정비 전후 Δbias, 반복성, 유효률 |
| 6420 | 봉인 시편과 포즈에서 마지막 관측 | 없음 | 최종 독립 H_obs 및 판정 |

d0와 Δd는 두 평탄부가 모두 교정 범위 안에 놓이도록 실제 장비 자료와 안전 여유로 사전에 정한다(값 not found). 위 시각은 수집 예시이며 생산 틱과 같지 않다. 모든 개입의 실제 시작/완료/재검증 시각을 기록한다. 워밍업은 장비의 별도 시간축이며 이미 평형인 센서에 기계적으로 90분을 강제할 필요는 없다. 기계적인 가림은 기준기 방향을 바꾼 대조와 CAD visibility 레이블로 확인한다. 에지 포함/제외 ROI를 미리 고정한다. 시퀀스를 기준으로 무작위 순서의 포즈 블록과 정비 없는 대조군(sham 또는 자연 시간 경과)도 설계한다. 순서에 따른 워밍업과 개입 효과의 교락을 줄이기 위함이다. 실제 독립 세션 수·필요 표본수는 pilot 분산과 판정 예산으로 사전 산출한다.

실물 데이터 요구 사항: 기기 원본 프로파일, 가능할 때 영상, 에지 좌표와 검출 코드, 독립 기준 프로파일/교정 성적서, 실제 장비 설정과 유지보수 작업 로그, 동일 시편의 변경 없는 참값 재검증, 시간과 자원 점유. 여러 경사에서 모든 자료를 동시에 제공하는 기존 공개 패키지: not found. 위 계획의 실제 계측 결과: not found.

### 5.6 사전 판정 계약

조건 셀 i마다 관측된 평균 편향 b_i(µm), 예측 b_hat_i(µm), residual r_i=b_hat_i-b_i를 정의한다. 유효 셀 N에 대해

$$\operatorname{RMSE}_b=\sqrt{\frac{\sum_{i=1}^N r_i^2}{N}},\qquad
\operatorname{MAE}_b=\frac{\sum_{i=1}^N|r_i|}{N},\qquad E_{\max}=\max_i|r_i|.$$

모두 µm. 유효 셀 평균과 별개로 N_valid/N_planned를 보고한다. 검출 실패는 전체 시도 분모로 계산한다. p_hat_i와 관측 플래그 A_ir에 대한 Brier score는

$$BS=\frac{1}{N_{\mathrm{attempt}}}\sum_{i,r}(\hat p_i-A_{ir})^2.$$

BS는 무차원; 전체 시도와 검출 제외 정책을 사전 정의한다. 불확도는 비교 대상이 서로 독립일 때 예측 분산, 기준기 분산, 실제 반복평균 분산을 합하고 공유 성분이 있으면 공분산을 반영한다. 독립일 때의 예시:

$$ U_{r,i}=k_i\sqrt{u_{\mathrm{pred},i}^2+u_{\mathrm{ref},i}^2+s_i^2/n_{\mathrm{eff},i}}.$$

표준불확도 단위 µm, s_i는 반복 표준편차 µm, n_eff는 유효 독립 표본수. 기준기 U에서 k를 확인하고 표준불확도로 변환한다. 동일 기준기로 b를 학습/평가한 경우 공유 성분은 합산 전에 검토한다. 불확도 원리: https://doi.org/10.59161/JCGM100-2008E ; 비교 사례: https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d .

허용치를 정하는 절차(제안): 제품의 기능상 허용오차 T_product를 확인하고 계측 편향 모델에 허용되는 오차 예산 T_model을 그 일부로 미리 할당한다. 실제 제품 도면 허용치가 없는 상태에서 문헌 수치나 이미 본 결과에 맞춰 T_model을 정하지 않는다. 예시로 T_product=±50 µm라는 가정에서 모델 예산 10 µm를 선택할 수 있다(20%라는 숫자는 표준 요구가 아니며 사용자 승인 전 가정). 평균편향을 통과시키는 보수적 규칙 |r_i|+U_r,i≤T_model, 그리고 사전에 U_r 자체의 상한을 둔다. 검출 확률은 제품 유출/미검사 위험에 따라 허용 편차 및 신뢰구간 폭을 먼저 선택한다. 정비 후 개선량은 delta_b=b_after-b_before를 예측하고 별도 허용치를 둔다. 목적별 적합성·결정 규칙 근거 https://doi.org/10.59161/JCGM106-2012 . 실제 제품별 T_model 및 실제 합격/불합격 결과: not found.

판정 상태를 PASS/FAIL/INCONCLUSIVE/BLOCKED로 분리한다. 자료 접근 실패, 불확도 미상, 목표 정밀도에 부적합한 기준기, 포즈 범위 외, 유효점 부족은 PASS가 아니다. 봉인 후 수정된 모델에는 새 holdout을 요구한다.

## 6. 검사·정비 개입의 공장 시뮬레이터 검증

실제 데이터에서 확인한 개입은 D01 워밍업/조명, D02 수동·자동 설정, D03 기준기 세척 전후와 일부 비교 제외, Paolini 등의 정렬 치형 유/무와 영상 처리 알고리즘 변경이다. 네 사례는 서로 다른 시스템과 측정량이며 보편적인 동일 효과 크기를 제공하지 않는다. 출처: https://doi.org/10.5281/zenodo.18836831 ; https://doi.org/10.3390/s25061772 ; https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d ; https://doi.org/10.3390/instruments10010007 .

TAKT의 실행 계약(제안):
제품 상태 H_k를 고정한 상태에서 검사 레시피만 바꾼 대조와 실제 제품을 변화시키는 공정 정비 대조를 따로 시행한다. 센서 조정/교체가 발생하면 sensor_state와 calibration_version을 변경하되 기준 제품의 H는 바꾸지 않는다. 센서 청소가 제품 자체를 세척하는 개입인지도 별도 표기한다. 비교군의 제품 참값은 동일 난수·독립 실측 또는 봉인된 기준값으로 유지한다. 센서 난수는 제품 난수 스트림과 분리한다. 동일 영상에 알고리즘만 적용하는 비교와 다른 시점에서 실제 영상을 다시 취득하는 비교를 구분한다.

자원 r의 예정 시간 T_sched 중 점유 시간을

$$T_{\mathrm{busy},r}=\sum_k \mathbf1(r\text{ is occupied in tick }k)\Delta t,\qquad
T_{\mathrm{maint},r}=\sum_k \mathbf1(r\text{ is undergoing maintenance in tick }k)\Delta t$$

로 기록한다. 단위 s. 동시 점유 상태의 합집합으로 실제 불가용 시간을 계산하며 동일 자원·틱을 중복 차감하지 않는다. 생산기와 검사기가 병렬이면 공유 자원 및 버퍼 조건에 따라서만 처리량 변화가 발생한다. Δt는 해당 공장 모델의 틱, 센서 관측의 실제 주기와 구분된다. 실제 점유와 생산 차이는 공장 이벤트/공정 이력으로 보정한다.

개입 전후에는 동일한 독립 참값으로 false acceptance, false rejection, invalid, 미검사, 양품 처리량을 구별한다. 예를 들어

$$FAR=\frac{N(\text{true bad and accepted})}{N(\text{true bad})},\quad
FRR=\frac{N(\text{true good and rejected})}{N(\text{true good})},\quad
Y_{\mathrm{true}}=\frac{N(\text{true good produced})}{T_{\mathrm{sched}}}.$$

FAR/FRR 무차원, Y 단위 개/s. 분모 0은 undefined. 독립 참값 부재로 실제 양불을 확인하지 못하면 추정 라벨임을 명시한다. 위 장부는 시뮬레이터용 제안이며 현장 데이터가 검증한 식의 파라미터가 아니다. 판정 위험의 근거: https://doi.org/10.59161/JCGM106-2012 . 검사/정비·생산능력·품질에 대한 완전한 공개 동시 데이터 및 비용계수는 not found.

## 7. 데이터 관리·재현 실행 체크리스트

모델 라이브러리는 논문 PDF만 저장해서는 실행 가능한 근거가 되지 않는다. 다음은 재현 계약 제안이다.

| 객체 | 필수 필드 및 실행 요건 |
|---|---|
| Evidence manifest | evidence_id, source_url, DOI_version, retrieval_date, license, license_verified, data_scope, original_bytes, sha256, source_locator, extraction_method, status |
| Reference artifact | serial, nominal, calibrated_value, unit, uncertainty_type, U, k, independent_method, ROI, calibration_date, stability, certificate_uri |
| Raw sample | session_id, scan_id, timestamp, sensor_id, material, d_ref, theta, phi, laser_setting, raw_value, valid, invalid_reason, provenance |
| Intervention | event_id, target, label, actual_start/end, settings_before/after, reference_before/after, shared_resources, natural_drift_control |
| Split manifest | raw/group IDs, train/validation/holdout, exclusions, digest, freeze_time, evaluator, unblind_time |
| Run contract | code_commit, dependencies, seed, units, coordinate convention, calibration domain, tolerance contract, predictions URI, expected outputs |
| Validation ledger | source grade, verification type, metrics+denominators, U, verdict, defects, actual vs predicted, next action |

실행 순서 제안:
1. DOI 버전 및 코드 커밋을 고정하고 해시 계산, 원본 변경 금지.
2. 저자 제공 README/라이선스와 파일 목록 비교. MD5가 있는 경우 무결성 검사 후 SHA256을 자체 등록.
3. 단위·측정 방향·표면 ROI·불확도 종류 확인. 불명 자료는 null로 남긴다.
4. 공개 그림/표의 분석 결과 재현(verification); 이후 독립 모델 적합.
5. 제품/시리얼/세션/영상 원본 그룹 기준 split 동결. 학습 완료 후 모델 파라미터와 판정 계약 해시 기록.
6. 예측 생성 후에만 평가자가 held-out을 열고 참조값과 대조한다.
7. 참값, 관측값, 결측 및 자원 시간에 별도 verdict를 부여한다.
8. 측정 정확도 PASS는 E1만 인정; E2~E4의 성과는 부분 검증 점수로 기록한다.

이 절차는 공개 원본과 실험 설계의 성격 차이를 다루기 위한 권고이며 특정 출처가 우리 시스템의 manifest 구조를 규정한 것은 아니다. 데이터 및 코드 참조 URL: https://doi.org/10.5281/zenodo.18836831 ; https://doi.org/10.5281/zenodo.15297220 ; https://doi.org/10.1038/s41597-024-03288-y ; https://github.com/LuoW0703/laser-scanner-toolkit ; https://physics.nist.gov/VSC/jsp/UseSystem.jsp .

## 8. 이번 조사에서 채워지지 않은 증거 및 우선순위

| 증거 결손 | 판정 | 후속 취득 |
|---|---|---|
| 실제 단차의 여러 경사에 대한 독립 참값+레이저 원시 관측+반사율+불확도 | not found | D03 형식의 교정 성적서 + D02 형식의 자세 순회 |
| D01 ZIP 실제 수치/행/바이트/기준거리 추적성, 독립 계수 | not found(접근 제한) | DOI 원기록/저자 문의, 파일 검증 |
| D02 불투명·알루미늄 및 자동 설정 원시파일 전체 | not found | 저자 문의, 공개 여부·라이선스 확인 |
| 파장별 반사율 또는 BRDF와 편향의 독립 회귀 표 | not found | 독립 반사 측정 + 동일 표준기 레이저 관측 |
| 스페클 단독 잔차 및 공간/시간 상관 계수 | not found | 고정 표면과 이동 광점 반복, 독립 거리 참조 |
| 동일 실물의 검사 계획·정비 전후 독립 품질과 생산 가용시간 | not found | V4와 공장 자원 이벤트 기록 |
| T101 전용 공개 대회·공통 다중경사 단차 평가 | not found | 자체 버전 고정 fixture 및 공개 가능 라이선스 확보 |
| 공개 ZIP 실행·코드 빌드·독립 홀드아웃 합격 | not found(이번 조사에서 미실행) | 위 재현 계약대로 실행 후 별도 실험 보고서 |

P0: D01 및 D02 메타데이터를 Evidence manifest에 등록하고 라이선스 확인 후 자료 취득. D03의 표로 기준값/불확도/제외 로직 회귀 시험. D08의 합성 기하에 대한 교차 검산. P1: 실제 자료의 독립 참조 확인 후 거리·각도·유효율 모듈을 검증. 공개 단일 평탄부 데이터의 실물 단차 검증 전용 점수 승격을 금지. P2: V4를 별도 시리얼·세션으로 실행하고 생산 자원 점유와 독립 품질 결과를 연결. 이 작업은 공통 엔진 및 AMS의 후보 평가에서 센서 정확도 개선과 제품 개선을 구분하는 근거가 된다. P0~P2는 본 조사에서 선택한 우선순위이며 이미 완료한 구현이나 검증 결과가 아니다.

## 9. 이 관점으로 우리 사례가 달라지는 점 → 출처

| 추천 / 변경 사항 | 직접 지원하는 자료 URL |
|---|---|
| 데이터 수준(E1~E4)별 합격을 분리하고 평탄부 편향을 단차 검증으로 승격하지 않음 | https://doi.org/10.5281/zenodo.18836831 ; https://doi.org/10.3390/s25061772 ; https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d |
| 거리·경사·조명별 보정표와 워밍업 이력을 데이터로 적합하고 범위 외는 unsupported | https://doi.org/10.5281/zenodo.18836831 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0001971591 |
| 2축 자세별 검출률과 프로파일 내부 잔차를 별도 지표로 측정 | https://doi.org/10.3390/s25061772 ; https://doi.org/10.5281/zenodo.15297220 |
| 기준값/명목값/ROI/불확도 및 기관 제외 플래그를 별도로 저장 | https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d ; https://www.bipm.org/documents/20126/45452292/APMP.L-S7.pdf/9f10ad91-25dd-3af8-acb5-900cdbc17027 ; https://doi.org/10.1088/0026-1394/43/1A/04001 |
| 독립 교정 기준기 확보 및 별도 경사 회전 시험 | https://www.npl.co.uk/products-services/dimensional/surface-texture-calibration-standards ; https://unit.aist.go.jp/riem/lgt-std/en/standard/step_e.html ; https://doi.org/10.3390/s25061772 |
| 영상 결손과 중심선 라벨은 픽셀 검증에만 사용 | https://doi.org/10.1038/s41597-024-03288-y ; https://doi.org/10.6084/m9.figshare.25040747.v3 |
| 합성 기하·단차 추출을 독립적으로 검산하되 실측 인증과 분리 | https://github.com/LuoW0703/laser-scanner-toolkit ; https://github.com/cheind/parsley ; https://physics.nist.gov/VSC/jsp/UseSystem.jsp ; https://www.npl.co.uk/research/dimensional/surface-metrology/texture-software |
| 검사 레시피 변경과 기계적 정렬/정비 개입을 별도 라벨·자원 장부로 관리 | https://doi.org/10.3390/instruments10010007 ; https://doi.org/10.5281/zenodo.18836831 ; https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d |
| 결과를 보기 전에 기준기 불확도·독립 split·허용치·미검증 판정을 봉인 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.5281/zenodo.18836831 |
| 비상업 데이터나 라이선스 미확인 코드는 배포 대상과 분리하고 전용 경쟁은 부재로 기록 | https://www.mvtec.com/research-teaching/datasets/mvtec-3d-ad ; https://github.com/pablolird/laser-scanner-3d-reconstruction ; https://doi.org/10.3390/instruments10010007 |
