---
id: F04-webgpt-data
question_id: F04
domain: factory-sim
source: webgpt-data
title: 짧게 끝나는 사건(사람 · 사고 · 차량 오염) — 무엇으로 줄이고 어떻게 재나
origin: AMS 정조준 시험 — 사람 4 · 사고 3 · 차량 2 건은 지금 레버로 활성 시간이 안 줄어듦
---
# F04 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단기·자기종료 클린룸 오염 이벤트: 재사용 가능한 실측 데이터, 벤치마크 및 공개 계산 도구

조사 기준일: 2026-11-29. 대상: TAKT 반도체 라인 및 AMS. 관점: 공개 데이터·벤치마크·오픈소스에 한정.

## 1. 결론과 조사 범위

기존 종합 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F04/webgpt.md 를 GitHub 플러그인으로 읽었다. 기존 보고서가 다룬 Whyte–Hejab, Romano, Yao, FOUP/LPU 연구 및 일반적인 ISO 회복·수율 방정식을 다시 나열하기보다, 각각의 물리 단계에 독립적으로 사용할 수 있는 **데이터 파일, 공개 실험표, 실행 가능한 참조 계산기, 검증 시험법**을 우선한다. 공통 표준은 검증 계약의 연결에 필요한 경우에만 다시 인용한다.

**결론:** F04에 필요한 것은 단일 오염 데이터셋이 아니라 서로 다른 정답을 갖는 계층별 검증 세트다.

1. 사람·가운의 방출원 계수: Hu–Shiue의 공개 데이터 논문, Zhang 등의 동적 활동 실험, Meng 등의 가운 세탁 및 동작 비교.
2. 방출 이후 농도 회복: Behrens 등의 32회 클린룸 시험, Loomans 등의 환기·차압 실험, NIST의 단일 구역 및 다구역 계산 도구.
3. 크기별 침착: Hazelwood 등의 Dryad 실험·MATLAB 패키지. 실제 팹 웨이퍼 침착 계수와 동일하다고 가정하지 않는다.
4. 운반 및 웨이퍼 보호: SEMI E146 시험법, 나노종합기술원의 200회 FOUP 개폐 PWP 평가, 공개 논문의 FOUP 화학오염 비교.
5. 결과 분석: SECOM, WM-811K는 센서·불량 패턴 분석에만 사용한다. 이들에 사람·운반차·스필의 원인 정답을 붙이는 것은 근거가 없다.

실제 가동 팹에서 사람·운반차·스필 발생 시각, 동선, 입경별 센서 시계열, 개입 정보, 웨이퍼 전후 검사, 다이 전기시험을 공통 ID로 결합한 공개 원시 벤치마크 및 공개 경진대회: **not found**. 공개 논문과 데이터 파일은 같은 것이 아니다. 실제 팹의 입자 방출을 관찰한 Zhang–Westerhoff–Herckes 연구도 시설과의 기밀 약정 때문에 원자료는 공개하지 않는다고 명시한다. https://www.mdpi.com/2073-4433/15/3/301

본 보고서의 접근 등급:
- A: 공개 기계판독 원자료/코드 및 접근 경로가 명시된 경우.
- B: 공개 논문 그림·표·보충자료로 일부 재현할 수 있는 경우.
- C: 유료 시험표준 또는 주문/요청 기반 자료, 실험 설계에만 재사용할 수 있는 경우.
- S: 계산 검증용 합성 인스턴스 또는 공개 계산기. 실물 정확성의 증거가 아님.
- X: 필요한 항목을 찾지 못했거나 적용 불가.

등급은 이 보고서가 정한 분류이며 표준의 분류가 아니다. 공개 페이지의 파일 목록, 규모, 라이선스 문구 및 연구 결과를 조사했으며, 모든 데이터 파일을 실제 다운로드하여 해시를 검사하거나 코드를 실행한 것은 아니다. 출판사 원문 페이지 일부는 403/429 제한이 있어 검색에 색인된 원문 구절과 저자/기관 페이지에서 확인한 범위만 사용했다. 파일 단위의 미확인 조건은 not found로 표기한다.

## 2. 방출원: 사람, 가운, 움직임

### 2.1 공개 실험표 — Hu & Shiue (2016)

Shih-Cheng Hu, Angus Shiue, 2016, *Data in Brief*, 6:750–757, “Validation and application of the personnel factor for the garment used in cleanrooms.” DOI: https://doi.org/10.1016/j.dib.2015.12.031 ; 공개 본문: https://pmc.ncbi.nlm.nih.gov/articles/PMC4738007/

| 항목 | 확보한 정보 |
|---|---|
| 접근 | PMC HTML의 표/그림 및 DOI 출판 페이지. |
| 규모 | 논문의 Specifications Table 기준 표 5개, 그림 8개. |
| 라이선스 | 논문 CC BY 4.0. https://www.sciencedirect.com/science/article/pii/S2352340915003972 ; https://creativecommons.org/licenses/by/4.0/ |
| 자료 유형 | 원단 투과, Helmke drum 자체 발진, dispersal chamber 착의자 방출. 별도 고빈도 CSV 및 반복별 완전 원시파일: not found. |
| 시험 | 챔버 1.2 × 1.2 × 3.1 m, 수직 공기속도 0.35 m/s, 온도 23±3°C, 상대습도 25–55%. MetOne 2100 샘플 유량 1.7 m³/h, 저자 명시 정확도 ±10%. |
| 동작 | 팔 움직임, 몸통 회전, 가슴 치기, 제자리 걷기(2 steps/s). |
| 검증 범위 | 가운 원단 투과와 마찰에 의한 발진, 착의 후 사람의 활동별 방출을 분리하는 모델. |
| 한계 | 대표 시험자는 여성 1명으로 기술됨. 제품·인구 전체 분포나 실제 팹 방출량으로 전이 금지. 채널별 측정 정의와 입경을 원문에서 확인해야 함. |

위 시험 조건 및 수치 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC4738007/ . 해당 논문은 IEST의 방법과 연결되는 구체적인 시험 장치를 제공하므로 현장 시험 설계에 특히 유용하다. 원단 투과율을 농도비로 계산하는 것은 원문 식 (1)과 동일하다.

$$P_d = C_{down,d}/C_{up,d}$$

$P_d$: 무차원 투과율, $C_{down,d}$와 $C_{up,d}$: 같은 입경 채널의 하류 및 상류 농도 [particles/m³]. 배경·기기 차이를 보정하여 사용한다. 원문은 정상상태의 단순 모델에서 $C=q_s/Q$로 방출원을 추정한다. $q_s$는 particles/s, $Q$는 m³/s. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC4738007/

**우리 적용:** 가운을 단일 등급 정수로 저장하지 말고 fabric_penetration[d], garment_shedding[d], activity_source[d]로 분리하자. 단, 완성 가운을 입은 사람의 측정 방출량을 사용할 때 원단 효과를 다시 곱하거나 자체 발진을 중복 합산하지 않는다. IEST-RP-CC003.5의 역할은 가운 선택·성능시험 절차의 확인이며 공개된 해당 권고 전문의 보편적인 수치 데이터: not found. https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003/BKctl/ViewDetails

### 2.2 동적 동작 및 입실 이벤트 — Zhang et al. (2022)

Fan Zhang, Angus Shiue, Yingying Fan, Junjie Liu, Han Meng, Jinxian Zhang, Graham Leggett, 2022, *Building and Environment* 226:109777, “Dynamic emission rates of human activity in biological cleanrooms.” https://www.sciencedirect.com/science/article/pii/S0360132322010071 ; https://doi.org/10.1016/j.buildenv.2022.109777

- 접근/규모: 생물제약 Class B 모사실에서 입실, 활동, 공기교환률이라는 3개 실험 축의 농도 그래프 및 방출량 추정치. 논문에서 전체 독립 CSV 다운로드, 라이선스 및 반복별 원자료 파일 크기: not found. B 등급.
- 수치: 논문이 제안한 환기 설계용 인체 등가 방출률 50,000–180,000 particles/person/min. 해당 실험에서 ≥0.5 µm 농도는 ≥5 µm 농도의 약 10–27배. 입실 후 특정 측점(높이 1.1 m)의 ≥0.5 µm 농도는 1분 안에 최대, 이후 2분에 걸쳐 감소, 3분 시점 안정값은 최대의 1/5 미만.
- 검증: 동일 사람이 계속 실내에 있어도 입실 피크와 정상 활동 방출량이 서로 다른지를 확인할 수 있다. 한 사람의 이동 이벤트가 끝나는 순간 센서 농도가 0이 되는 모델을 반증하는 테스트 후보.
- 한계: 등가 방출률은 측정 농도를 물질수지로 역추정한 값이며, 개별 순간의 직접 방출원 계수와 구분한다. 저자도 다수 인원에 대해 방출이 인원 수에 단순 비례한다는 가정을 경계한다. 바이오 클린룸의 장비·동선·환기는 반도체 팹과 다르다.

수치와 제한: https://www.sciencedirect.com/science/article/pii/S0360132322010071

### 2.3 가운 구조, 세탁 횟수, 동작 — Meng et al. (2024)

Han Meng, Angus Shiue, Chenhua Wang, Junjie Liu, Lizhi Jia, Graham Leggett, 2024, *Journal of Building Engineering* 97:110829. https://doi.org/10.1016/j.jobe.2024.110829 ; https://www.sciencedirect.com/science/article/pii/S2352710224023970

| 논문의 실측 비교 | 0.5 µm 채널 | 5 µm 채널 |
|---|---:|---:|
| 분리형 가운 방출률 / 일체형 가운 방출률 | 약 2.0–3.5배 | 약 7.0–22.7배 |
| 100회 세탁한 분리형 가운 착용 후 무릎 굽힘, 연구의 최대 방출률 | 654,603 particles/min | 27,185 particles/min |

저자는 가운 자체 방출률은 인체 착의 상태 방출률 중 최대 3.89%에 해당한다고 보고했다. 출처: https://www.sciencedirect.com/science/article/pii/S2352710224023970

접근 등급 B: 초록에 공개된 수치 및 논문. 별도 downloadable 반복별 자료, 정확한 전체 실험 행 수, 재배포 허용 라이선스: not found. 표의 채널 표기는 저자 초록을 따르며, 누적 채널인지 구간 채널인지 본문 원시 파일을 얻은 뒤 확정해야 한다. 표 수치를 가운의 보편적인 성능보증값으로 사용하지 않는다. 이 연구의 가운 구조·세탁 이력·운동 유형을 TAKT의 독립 인자로 실험하는 것은 가능하지만, 설비나 차량 방출의 계수로 쓰는 것은 불가하다.

기존 보고서의 속도 비교 연구는 중복 인용을 피했다. 이 관점에서 추가로 필요한 것은 실제 걷기 경로, 속도[m/s], 자세, 방문 횟수, 가운 세탁 횟수, 동일 배경의 크기별 시간 이력이다. 속도와 제한 동선의 교차실험 원자료: not found.

### 2.4 재비산: 의복의 방출과 별도 재고

“PM10, PM2.5, PM1, and PM0.1 resuspension due to human walking”, 2022, *Air Quality, Atmosphere & Health*, https://pmc.ncbi.nlm.nih.gov/articles/PMC9015701/ . 저자명은 접근 가능한 결과에서 확정하지 못했으므로 not found. 실험은 분진을 의도적으로 적재한 카펫 위를 분당 48걸음으로 10분 동안 걷고, 각 조건 5회 반복했다. 추정 재비산계수는 PM10 (2.5±0.6)×10⁻¹ h⁻¹, PM2.5 (1.9±0.5)×10⁻² h⁻¹, PM1 (6.5±0.3)×10⁻³ h⁻¹, PM0.1 (4.3±0.3)×10⁻³ h⁻¹이었다. 재비산이 진행되며 바닥의 쉽게 떨어지는 입자가 고갈되는 현상도 보고했다. 공개 그림·논문, 별도 원시 CSV 및 라이선스 세부 확인: not found. **질량 기준 누적 PM 구간이며 팹의 청정 바닥, 작업복, 개수 기준 입자계수에 그대로 적용하지 않는다.** 자료 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC9015701/

TAKT 권고 모형(제안): 바닥에 남은 입자량 $M_d$ [particles]에 대해 재비산원 $S_{res,d}=r_d M_d$ [particles/s], $r_d$ [s⁻¹]. 걷기/바퀴 이벤트가 같은 위치에서 반복될 때 재비산 재고를 줄인다. 위 논문은 이러한 모형 구조를 검토하는 근거이지 팹용 $r_d$의 정답이 아니다.

## 3. 환기·회복·교차오염 실측 벤치마크

### 3.1 Behrens et al. — 실험 반복이 있는 클린룸 시험

Detlef Behrens, Jens Schaefer, Cornelia M. Keck, Frank E. Runkel, *Drug Development and Industrial Pharmacy* 47(10):1643–1655 (2021년 권호, 2022-04-20 온라인 공개). https://doi.org/10.1080/03639045.2022.2043352 ; https://pubmed.ncbi.nlm.nih.gov/35232324/

| 데이터 명세 | 내용 |
|---|---|
| 실험 크기 | 가운 4종 × 공기교환률(ACR) 4개 × 2회 = 32회 |
| 측정 | 입자계수기 4대, 28.3 L/min, 1분 샘플, 저자 보고 총 약 4,000 data points |
| 실내 | 면적 38.4 m², 체적 99.8 m³; 인원 2명; H13 필터 |
| ACR | 10, 12, 15, 20 h⁻¹ |
| 시간 설계 | 5분 시점 입실, 10분 HVAC 시작, 15–25분 가동, A–C 가운은 25분 이후 퇴실 및 회복; D 가운은 의도적으로 활동을 강화 |
| 접근 | DOI 페이지의 표/그림 및 보충자료 Table S1, Figures S2–S9. 원문 자체는 공개 |
| 라이선스 | 논문 CC BY-NC-ND 4.0; 보충자료 별도 허용 범위와 완전 원시 CSV: not found. 상업용 제품에 수정 그림 또는 데이터 묶음을 재배포하기 전 권리 확인 필요. |

출처: https://www.tandfonline.com/doi/full/10.1080/03639045.2022.2043352 ; 저자 사이트의 공개 원문 https://www.behrens-projektmanagement.de/file_data/resource/files/effects-of-different-air-change-rates-on-cleanroom-in-operation-status.pdf ; https://creativecommons.org/licenses/by-nc-nd/4.0/

검증할 수 있는 것: 사람 유입·HVAC 기동·퇴실 사이 시간상 인과 순서, 센서 위치별 회복곡선, 여러 ACR에서 제거계수의 변화. 논문은 일부 통상적 작업 조건에서 0.5 µm 채널 농도 대부분이 50,000 particles/m³ 이하였다고 보고했다. 10 h⁻¹로 해당 조건의 요구 공기질을 달성했다는 결론은 연구실 조건에 한정된다. 제약용 ISO 8/Class C의 결과를 반도체 공정에 필요한 ACR 설정값으로 승격하지 않는다. 출처: https://doi.org/10.1080/03639045.2022.2043352

추천 취득 순서: 보충자료를 내려받고 시험 ID, 반복 번호, 센서 위치, 경과시간, 입경, 농도, 시점별 인원과 HVAC 상태를 정규화한다. 도표만 얻는다면 digitized_plot 플래그 및 읽기 오차를 기록하고, 실제 4,000개 원시 관측을 확보했다고 표기하지 않는다. 한 반복을 보정, 다른 반복을 검증으로 나누고 별도 가운/ACR 조건을 holdout한다. 센서별 농도 시계열과 측정체적은 절대값 검증에 필요하다.

### 3.2 Loomans et al. — 빈 구역의 환기 감속과 오염 유입

Marcel G.L.C. Loomans, T.B.J. Ludlage, Harm van den Oever, Paul C.A. Molenaar, Helianthe S.M. Kort, P.H.J. Joosten, 2020, *Building and Environment* 176:106861. https://doi.org/10.1016/j.buildenv.2020.106861 ; 대학 저장소 https://research.tue.nl/en/publications/experimental-investigation-into-cleanroom-contamination-build-up-/

기관 저장소에서 공개 최종 논문 1.52 MB, 10쪽, CC BY를 명시한다. 별도 raw time series 크기 및 실행 파일: not found. 비가동 클린룸 모사실에서 낮은 환기 및 압력차, 극단적인 0 ACR/0 차압 조건까지 실험했다. 마지막 인원이 퇴실한 뒤 30분에 DCF(demand-controlled filtration)를 시작하는 가정 및 08:00–17:00 생산 시간 조건에서 팬 에너지 70% 초과 절감 가능성을 제시했다. 이 수치는 해당 사례의 운전계획 결과로, 모든 팹의 FFU 절감률이나 실제 측정 절감률로 일반화하지 않는다. 출처: 위 대학 저장소 및 DOI.

검증 목표는 사람이 없더라도 인접 구역 농도와 차압에 따라 내부 농도가 증가할 수 있는지다. FFU 감소가 반드시 전체 오염 위험을 감소시키지는 않는다. 별도의 두 구역 오염 유입 시험을 마련한다. B 등급.

### 3.3 실제 시설에서 공개된 관측과 공개되지 않은 데이터

Zhaobo Zhang, Paul Westerhoff, Pierre Herckes, 2024, *Atmosphere* 15(3):301, https://doi.org/10.3390/atmos15030301 ; https://www.mdpi.com/2073-4433/15/3/301

실제 반도체 ISO 5 클린룸 2곳에서 설비 유지보수 중 나노입자 증가를 관측했다. 논문은 유지보수에서 농도가 1–2자릿수(약 10–100배) 증가, 일부 진공 챔버 개방에서 2자릿수 이상 급증, 많은 사례에서 입자의 80% 초과가 30 nm 미만이라고 보고한다. 공개 보충자료에는 열지도 및 원소 분석 그림 등이 있다. https://www.mdpi.com/article/10.3390/atmos15030301/s1

공개 논문 및 보충자료 접근은 가능(CC BY 공개 논문); 원시 입자 시계열·설비 연결 자료는 기밀 약정으로 비공개, 저자 요청 시 개별 검토라고 명시. 행 수 및 파일 크기 not found. C/B 등급. 유지보수 이벤트의 검출·크기 채널 선택에 대한 참고이지, 사람과 차량의 방출률을 검증하지 못한다. 일반 광학 입자계수기 채널만 갖춘 가상 센서로 이 논문의 나노입자 농도를 모두 검출했다고 해서는 안 된다.

### 3.4 보조 실측: 일상 활동 시계열 HOMEChem

Sameer Patel, Sumit Sankhyan, Erin K. Boedicker, Peter F. DeCarlo, Delphine K. Farmer, Allen H. Goldstein, Erin F. Katz, William W. Nazaroff, Yilin Tian, Joonas Vanhanen, Marina E. Vance, 2020, *Environmental Science & Technology* 54(12):7107–7116, https://doi.org/10.1021/acs.est.0c00740 ; https://pubmed.ncbi.nlm.nih.gov/32391692/

HOMEChem 공개 데이터 경로 https://osf.io/ykj27/ 는 후속 연구의 데이터 가용성 진술에서 확인된다: https://pmc.ncbi.nlm.nih.gov/articles/PMC9814873/ . 전체 파일 크기, 파일별 라이선스 및 현재 다운로드 완결성: not found. 연구는 0.001–20 µm 입경분포를 다루며 조리 이후의 감쇠기 노출이 조리 중 노출보다 큰 사례를 보고했다. 별도 보충 PDF는 논문 페이지에서 제공한다. https://pubs.acs.org/esthag/article/54/12/7107/1648398/Indoor-Particulate-Matter-during-HOMEChem

A 후보/B 확인: 활동 종료 후 농도 꼬리, 여러 센서의 시간 불일치, 배경 드리프트, 샘플링에 의한 피크 소실을 AMS 검출/적분 테스트에 사용할 수 있다. 주거 실험의 조리·청소를 반도체 팹의 사람/스필과 동일시하거나, 호흡기 침착량을 웨이퍼 침착량으로 전용하지 않는다.

## 4. 입경별 표면 침착: 실제 파일과 코드가 있는 재현 패키지

### 4.1 Hazelwood, Meskhidze & Petters (2026) — 우선 내려받을 자료

Jonah Hazelwood, Nicholas Meskhidze, Markus Petters, 2026-09-25, Dryad 데이터셋, 연계 학술지 *Journal of Aerosol Science* (저장소 README 기준). DOI https://doi.org/10.5061/dryad.hdr7sqw1c ; https://datadryad.org/dataset/doi%3A10.5061/dryad.hdr7sqw1c

| 파일 | 게시 용량 | 사용 |
|---|---:|---|
| ChamberData.zip | 948.60 MB | 크기별 농도 감쇠·난류 변화 실험 |
| MATLABScripts.zip | 72.34 KB | 데이터 처리 및 회귀 재현 |
| CalibrationFile.zip | 712 B | 기기/실험 교정 관련 파일 |
| README.md | 37.90 KB | 변수·단위·폴더·재현 절차 |
| 합계 | 948.71 MB | DOI에서 파일별 또는 전체 다운로드 |

Dryad는 데이터 CC0 원칙을 명시한다. 별도 소프트웨어 배포가 있을 경우 다른 라이선스가 가능하므로 실제 내려받은 코드의 권리 파일 및 제3자 의존성은 별도 확인한다. https://datadryad.org/publication_policy ; https://datadryad.org/help/requirements/files

저장소의 실험 명세:
- 구형 알루미늄 챔버 체적 0.4077 m³, 내부 면적 2.631 m².
- NaCl, PSL 구형 입자, black carbon 응집체, RH <30%.
- 팬 조건 0–1500 RPM.
- 농도 감쇠와 필터 포집·재에어로졸화라는 별개 방법으로 침착속도를 추정.
- PSL 대상 두 방법의 결과는 약 2배 이내. 같은 이동도 입경에서도 입자 형태에 따라 침착속도가 최대 한 자릿수 정도 차이 날 수 있고, 복잡한 다공성 표면은 50 nm 미만의 정규화 침착속도를 빈 챔버 기준 10–15배 증가시킨다고 보고.

출처: https://doi.org/10.5061/dryad.hdr7sqw1c . A 등급. 위 수치는 저장소 설명과 README에서 확인했으며 실제 ZIP 파일을 실행해 재산출하지 않았다.

재현할 식(공간 평균, 일정 손실, 외부 소스 없음으로 제한):

$$m_d={d\ln(C_d(t)/C_d(0))\over dt},\qquad k_d=-m_d$$

$$v_{dep,d}={V\over A}(k_d-Q_{sample}/V-k_{other,d})$$

$m_d$ [s⁻¹]는 로그 감쇠곡선 기울기, $V$ [m³] 체적, $A$ [m²] 침착면적, $Q_{sample}$ [m³/s]는 채취에 따른 청정 보충유량, $k_{other,d}$ [s⁻¹]는 독립 측정한 다른 손실이다. 따라서 $v_{dep,d}$ [m/s]. 저장소의 README는 이 실험의 채취유량으로 1.6667×10⁻⁵ m³/s를 제시한다. 복합 조건에서는 응집 등 손실 항을 실험에 맞게 처리해야 한다. 출처: 위 Dryad DOI 및 README.

**가능한 검증:** 감쇠로부터 추정된 크기별 평균 침착속도와 독립 포집값의 일관성, 난류·입자 물성 효과 및 단위 일관성. **불가능:** 이 구형 챔버의 알루미늄 벽 평균 침착속도를 직접 특정 웨이퍼의 $v_{dep,d}$로 채택하는 것. 웨이퍼의 방향, 표면 전하, 온도, 수직류, 표면 재질에 대한 보정 자료가 필요하다. 입경도 이동도 직경과 광학 직경을 동일시하지 않는다. MATLAB 스크립트를 이식할 경우 독립 구현의 검증과 원 스크립트 수치 일치 검증을 분리한다.

### 4.2 실리콘 웨이퍼 witness와 표면 센서

I. Tovena Pecault, P. Godefroy, L. Escoubas, “Qualification testing of an innovative system for monitoring particle contamination fallout”, *Sensors and Actuators A: Physical*, 2016 온라인 DOI https://doi.org/10.1016/j.sna.2016.12.002 ; https://www.sciencedirect.com/science/article/pii/S092442471631041X . 공개 초록은 실시간 표면 감시기 CLEAPART-100과 현미경 검사 witness plate를 비교하고, 간접 표면 검사에서 입자 손실에 의한 과소평가가 발생할 수 있음을 보고한다. 원시 영상, 검출 정답, 라이선스, 행 수: not found. B/C 등급.

NASA의 OSIRIS-REx 청정실 감시 보고서 https://ntrs.nasa.gov/citations/20240000196 는 JSC 및 임시 시설에서 공기 중 입자 계수, 실리콘/알루미늄 witness plate, 가스 및 미생물 감시를 조합한 실제 운영 자료를 공개한다. 보고서는 JSC 6개 위치에서 월별 입자 계수를 기록했다고 기술한다. 연도: 2024 NTRS 자료, 세부 원시파일·라이선스 및 작업/입자 시간 동기화 데이터: not found. B 등급. 반도체 수율 자료는 아니지만 제품 표면을 대리하는 witness의 위치 및 노출시간을 어떻게 기록할지 참고할 수 있다.

ISO 14644-17:2021의 표준은 특히 5 µm 초과 macroparticle의 표면 침착률 적용에 초점을 둔다. 초미세 반도체 공정 입자에 대해 이 표준만으로 모든 침착 모델이 검증되었다고 해서는 안 된다. https://www.iso.org/standard/70606.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen

## 5. 공개 계산 도구: AMS의 빠른 what-if 참조 모델

### 5.1 NIST CONTAM 및 ContamX — 가장 직접적인 다구역 참조 계산기

W. Stuart Dols, Brian Polidoro, NIST, 2020, *CONTAM User Guide and Program Documentation Version 3.4*, https://www.nist.gov/publications/contam-user-guide-and-program-documentation-version-34 . 공식 다운로드: https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/download-contam

| 항목 | 확인된 정보 |
|---|---|
| 버전 | 2026-01-08 CONTAM 3.4.0.8, 포함 ContamX 3.4.0.3 |
| 크기 | Windows 설치기 약 5.9 MB, Windows/Linux 64bit ContamX 각각 약 1 MB |
| 배포 | ContamW GUI Windows, ContamX 실행기 Windows/Linux |
| 권리 | 미국 연방정부 직무 개발 public domain; NIST는 재배포/수정 허용과 유래·수정 표시를 명시 |
| 코드 | 다운로드 페이지는 바이너리 제공. 전체 최신 solver C/C++ 원천코드 공개 저장소: not found. public domain이라고 해서 소스가 모두 공개되었다고 기록하지 않는다. |
| 예제 | multizone-CFD 및 Simple AHS 예제 ZIP; AIRNET 검증 테스트, BESTEST MZ320 3구역 계열 예제 |
| 검증 범위 | 구역별 농도수지, 필터, 환기, 공기 흐름, 침착·재비산, 시간 변화 |
| 부적합 | 국부 보행 후류, 웨이퍼 위 전기적·열적 침착, 실제 OHT 발생원, 수율 예측은 별도 모델/시험 필요 |

출처: https://www.nist.gov/services-resources/software/contam ; https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/download-contam ; https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/contam-tutorials ; https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/contam-documentation ; https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam-3d-exporter

공식 배포의 알려진 결함: 3.4.0.8은 최대 정의 가능 오염종 수 관련 issue #122를 수정했다. 3.4.0.6은 일부 시간대의 transient plot 시작 시간이 잘못 표시되던 issue #83을 수정했다. 3.4.0.5는 저장되는 일부 덕트 노드 높이의 오류(#65)를 수정했다. 특히 한국어 OS 관련 가능성이 언급된다. 출처: 공식 다운로드 페이지의 버전 이력. AMS 비교용 로그는 그림의 x축이 아니라 정규화한 원시 시뮬레이션 시간으로 읽고 버전·해시를 고정한다.

실물 비교 자료: Steven J. Emmerich, Steven J. Nabinger, A. Gupte, Cynthia H. Reed, 2003, NIST, *Validation of CONTAMW Predictions for Tracer Gas in a Townhouse*, https://www.nist.gov/publications/validation-contamw-predictions-tracer-gas-townhouse . 주택에서 SF6 주입 후 각 구역 농도를 측정한 10회 실험을 재현했다. 주택 가스의 수송/혼합 검증 자료이며, 웨이퍼 입자 침착이나 차량 발생원을 검증한 것은 아니다. 별도 raw CSV와 파일 라이선스: not found.

### 5.2 단일 구역 공개 웹 계산기와 Python 바인딩

NIST CPSC ENP Model은 단일 구역·단일 입경의 발생, 침착, 재비산, 환기 및 여과를 계산한다. 접근: https://www.nist.gov/el/beed/nist-multizone-modeling/software/cpsc-enp-model ; 실행 https://pages.nist.gov/CONTAM-apps/webapps/NanoParticleTool/index.htm . 입경별 응집을 포함한 도구의 공식 경로: https://www.nist.gov/el/beed/nist-multizone-modeling/software/cpsc-coag-tool . 관련 웹 코드 저장소: https://github.com/usnistgov/CONTAM-apps . 코드 저장소의 전체 크기 및 별도 웹 구성요소별 라이선스: not found. NIST CONTAM 본체의 배포 조건과 웹의 타사 구성요소 권리를 혼동하지 않는다.

W. Stuart Dols, Jialei Shen, Brian Polidoro, David Lorenzetti, Russell Mills, William Cole, Michael Sohn, 2026, *Building Simulation* 19, “Development and Application of CONTAM APIs”, https://doi.org/10.1007/s12273-025-1376-x ; https://www.nist.gov/publications/development-and-application-contam-apis . API는 외부 프로그램의 시간 단계 실행과 결과 조회를 지원한다.

Python 바인딩: https://pypi.org/project/contamxpy/ . 확인한 PyPI 0.0.9 source distribution은 3.3 MB, 라이선스 metadata는 Public Domain/BSD 표기, Python ≥3.7. demo_files에 단일 구역, 3구역, 정상·비정상, 멀티런 사례가 포함된다. 내부 solver는 정적 링크 라이브러리로 사용된다. 해당 배포 문서에는 Linux 정적 라이브러리 제공 TODO, CFFI 기반 multiprocessing pickling 제약이 명시되어 있다. 공개 배포 이후 변경 여부와 macOS Apple Silicon용 native wheel: not found. https://pypi.org/project/contamxpy/

권고: 처음부터 AMS의 시간 제한 안에 외부 CFD를 호출하지 않는다. CONTAM은 오프라인 차분 검증 oracle 후보, 웹 계산기는 초기 수동 검증, Python API는 후속 co-simulation 실험에 사용한다. 실행 가능한 소스 배포를 받았다고 해서 완전한 팹용 모델이나 79초 실행시간 개선이 확보되지는 않는다.

### 5.3 고충실도 후보 TOSVA

Cole Darren Christianson, Mojtaba Zabihi, Arjun Ajay, Vicki Komisar, Ri Li, Joshua Brinkerhoff, 2026, *Computers & Fluids*, 107049, “An open-source finite-volume LES code for indoor ventilation and aerosol transport simulations.” https://doi.org/10.1016/j.compfluid.2026.107049 ; https://www.sciencedirect.com/science/article/pii/S0045793026000915

코드/자료 DOI: https://doi.org/10.17605/OSF.IO/GVSX3 . 논문은 LES 및 QMOM을 이용하여 실내 입자 이동을 계산하고 실험 챔버와 비교했다. 논문 검증 사례의 1.5 cm 격자, 30 cm 유입 발달 구간, Schmidt 수 0.63 또는 0.7 조건에서 실험 오차 범위의 결과를 보고했다. 이 조건은 해당 에어로졸과 실험실에만 해당한다. 패키지 실제 크기, 세부 라이선스, OSF 파일의 현재 다운로드 완결성: not found. 공개 코드라고 표현한 논문과 별개로 상용 제품 내 소스 재배포 전 LICENSE를 확인한다.

검증 후보: 사람 위치/장애물/FFU에 따른 공간 전달의 고충실도 해석. 제약: 직접 팹의 보행체·OHT 움직임 및 FOUP 내부 웨이퍼 침착 검증 여부는 not found. AMS 온라인 candidate에 즉시 적용하는 대신 오프라인에서 국소 구역별 전달함수·불확실성 envelope를 생성할 때 적합한지 평가한다.

## 6. 카트·AMHS·FOUP 및 스필: 공개 자료의 공백과 채울 시험

### 6.1 차량과 반송부: 공기 중 계수와 웨이퍼 첨가입자를 분리

ISO 14644-14:2026은 장비의 공기 중 입자 관점 적합성 평가에 관한 표준으로, JIS B 9926(가동 기구 발진 시험)을 참고문헌으로 포함한다. https://www.iso.org/standard/91615.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-14%3Aed-2%3Av1%3Aen . ISO 14644-5:2025는 인원 및 자재 반입·반출, 가운, 청소, 유지·감시 프로그램을 다룬다. 카트 적합성 및 세정 관련 공개 미리보기: https://ecommerce.sist.si/catalog/standards/cen/d219b007-9e60-4ba2-9f14-f96c4de4dfbd/en-iso-14644-5-2025 ; 공식 표준 https://www.iso.org/standard/88599.html .

IEST 권고 및 ISO/JIS 표준 전체는 공개 원시 시험 인스턴스가 아니다. 시험표준은 절차 근거이며 유료/저작권 적용, 파일 전체 크기 및 OHT의 표준 방출률 not found. Fraunhofer IPA도 ISO 14644-14로 계측하거나 가정한 부품 방출률을 CFD 입력으로 사용한다고 설명한다. https://www.ipa.fraunhofer.de/en/business-solutions/testing-and-certification/cleanroom-certification.html

이번 조사에서 실제 반도체 OHT/바닥 카트의 입경별 particles/vehicle/min, 정지-주행-가속-제동 조건과 작업 전후 표면침착이 동시에 담긴 공개 원시자료: **not found**. 동선 변경의 보편적인 정량 감소율: **not found**. 이전 보고서에 나온 캐스터 제조사 농도 자료를 차량 방출률로 환산하지 않는다.

다만 국내에서 독립적으로 PWP를 재현할 수 있는 시험 인프라를 찾았다.

| 자료 | 접근·규모·권리 | 검증 대상 및 한계 |
|---|---|---|
| 나노종합기술원 FOUP 평가 | 공식 서비스 https://www.nnfc.re.kr/prog/srvc/kor/sub01_01_07/01/view.do?srvcNo=98 ; EFEM 개폐 200회 반복 후 웨이퍼 측정, FAB 보관·이동 시험. 실측 결과 및 라이선스 not found; 서비스 기반 C | FOUP 재질, 운반·보관, 도어 개폐로 인해 추가되는 입자의 비교. 공개된 200은 시험 반복수이지 입자 수가 아님. |
| SEMI E146-0306 | https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments-used-for-storage-and-transport-of-silicon-wafers ; 유료 표준, Inactive 상태이나 SEMI는 사용 가능하다고 안내 | 고정 입경 범위별 웨이퍼 첨가입자 수 측정, 사용자·공급자 시험조건 합의. 결과 데이터와 전체 절차 공개 아님. |
| SEMI E14-93 | https://store-us.semi.org/products/e01400-semi-e14-measurement-of-particle-contamination-contributed-to-the-product-from-the-process-or-support-tool ; 2003년 withdrawn, 유료 | 과거 PWP 시험 개념의 근거. 현행 의무 표준이라고 표기 금지. |

위 출처에 기반한 TAKT용 시험 정의(표준 세부 수식의 직접 인용이 아님):

$$PWP_d={\sum_{w}(N_{after,w,d}-N_{before,w,d})\over \sum_w p_w}$$

$p_w$ [pass]는 실제 반송/개폐/장비 통과 횟수, $N$은 동일 검사영역의 입자 수. 결과 단위 particles/(wafer pass). 웨이퍼 ID별 통과 횟수가 다른 경우 실제 분모를 사용하고, PWP와 200회 누적 개폐당 adders를 혼용하지 않는다. 짝지은 무동작 blank를 별도로 두어 보관 중 추가오염과 측정 오차를 추정한다. 전후 입자 count가 줄어드는 경우는 입자 소실/제거 및 계측 잡음 가능성이 있으므로 원자료의 signed difference를 보존한다. 가능하다면 좌표 등록을 통해 신규 입자와 사라진 입자를 분리한다. 동일 웨이퍼를 반복 사용한 관측은 독립 wafer pass로 통계 처리하지 않는다.

### 6.2 FOUP의 화학 오염·실제 웨이퍼 결과

G.J. Song, S.M. Hwang, S.J. Koo, H.R. Kim, H.C. Jang, J.H. Hong, H.Y. Park, E. Choi, J.Y. Kim, T.Y. Noh, E. Lee, S.K. Yoo, 2015, *Aerosol and Air Quality Research* 15:2175–2183, https://doi.org/10.4209/aaqr.2014.10.0238 ; https://aaqr.org/articles/aaqr-14-10-tn-0238 . 공개 연구는 오염된 FOUP의 잔류 fluoride ion에 노출된 SiN층에서 최대 12% 두께 감소를 보고했고 미리 세정한 FOUP에서는 두께 열화가 관찰되지 않았다고 기술한다. 공개 논문 및 그림 B 등급, 별도 원자료 파일·세부 데이터 라이선스·행수 not found.

Clara Zängle, Markus Pfeffer, Peter Franze, Germar Schneider, Anton J. Bauer, 2021, *Solid State Phenomena* 314:34–40, https://doi.org/10.4028/www.scientific.net/SSP.314.34 ; https://www.scientific.net/SSP.314.34 . 실제 300 mm 전력반도체 생산라인에서 FOUP AMC 측정과 물류 자료를 함께 분석한 사례로, HF 오염 원인 추적을 소개한다. 공개 초록, 실제 물류·농도 원시 데이터·라이선스·레코드 수 not found(C). 이 논문은 이벤트-캐리어 이력-오염의 조인키를 구축하는 설계 근거이지, 공개 파일을 이미 확보했다는 의미가 아니다.

이 두 자료는 FOUP가 일반 공기입자와 별도로 화학오염을 저장하고 재방출할 수 있다는 경로를 위한 검증 후보이다. SiN 두께 감소 12%를 입자 수율 12% 저하로 바꾸지 않는다. 실내 농도 감소를 제품 내 오염 감소와 동일시하지 않는다.

### 6.3 스필 대응 데이터와 도구의 범위

실제 fab의 액상 스필 크기, 증발·국부 농도, 격리·청소 시각, 노출 웨이퍼 및 수율을 연결한 공개 데이터: not found. 스필의 처리 지연 1분당 웨이퍼 결함수 계수: not found.

미국 CSB 사고 데이터: https://www.csb.gov/news/incident-report-rule-form-/ . 공개 reportable events 목록(2026-09-01 게시)을 내려받을 수 있다. 제도 적용일 2020-03-23 이후 사고를 다루며 사망, 중상, 중대한 재산 피해를 일으킨 보고 대상 사고에 편향되어 있다. 최신 파일 행수/용량 및 별도 데이터 라이선스: not found. A 후보, 보고 기준 검토에는 사용 가능하나 팹의 경미한 일상 스필 발생률, 대응시간 효과 또는 오염량의 정답으로 사용 불가. 작은 스필이 데이터에 없다고 실제로 발생하지 않은 것이 아니다.

NOAA/EPA ALOHA 5.4.7(2016): https://response.restoration.noaa.gov/oil-and-chemical-spills/chemical-spills/aloha . Windows 7.33 MB, Mac 9.63 MB, 공개 다운로드. 전체 소스 라이선스: not found. 소스 변화 및 실외 확산의 모델 경계를 참고할 수 있으나, NOAA는 입자 확산 미지원, 혼합물/반응/지형 등 제약을 명시한다. https://response.restoration.noaa.gov/oil-and-chemical-spills/chemical-spills/response-tools/alohas-limitations.html . 따라서 이 도구를 cleanroom 내부 스필의 농도·수율 oracle로 채택하지 않는다.

스필 레버의 근거는 OSHA의 반도체 공정 안전 가이드 https://www.osha.gov/semiconductors/silicon/device-fabrication 과 ISO 14644-5 운영 프로그램이다. 안전상 실제 유해물질 방출을 재현하지 말고, 전문가가 승인한 비위험 대체물/격리된 시험환경에서 별도의 물질 특성 및 통제 효과를 계측하도록 제안한다. 안전조치는 비용·수율과 거래할 수 없는 별도 제약으로 유지한다. 화학오염에 particles/m³ 지표를 사용하지 말고 물질별 질량 또는 몰 농도와 표면 잔류량을 기록한다.

## 7. 수율과 이상 패턴: 사용 가능한 반도체 공개 데이터의 정확한 경계

| 자료 | 취득·규모·라이선스 | 활용 | 해서는 안 되는 것 |
|---|---|---|---|
| SECOM, Michael McCann & Adrian Johnston (2008), UCI | https://doi.org/10.24432/C54305 ; https://archive-beta.ics.uci.edu/dataset/179/secom ; 1,567개 생산 사례, 공식 메타데이터 591 features, 실패 104개, CC BY 4.0. 원자료 센서 열 수와 label 포함 여부는 파일 파싱 때 확인 | AMS PCA/랭킹, 결측 처리, 희귀 불량의 risk 분류 및 balanced error rate | 익명 센서를 특정 클린룸 설비에 매핑하거나, 이벤트·레버 원인 정답 및 입자 크기별 kill ratio로 이용 |
| WM-811K, Ming-Ju Wu, Jyh-Shing Roger Jang, Jui-Long Chen (2015), *IEEE Transactions on Semiconductor Manufacturing* 28(1):1–12 | https://doi.org/10.1109/TSM.2014.2364237 ; https://ieeexplore.ieee.org/document/6932449/ ; MIR 배포 경로 http://mirlab.org/dataSet/public/ ; 공개 미러 https://www.kaggle.com/datasets/qingyi/wm811k-wafer-map ; 811,457개 실 fab wafer map. 원배포의 상업적 이용 조건 및 현재 파일 크기 not found, 미러 조건과 원배포 조건을 별도 확인 | 전기 검사 기반 다이 불량 분포와 패턴 분류 | 랜덤 결함을 모두 입자 때문으로 판정하거나 사람/차량 스필 원인 추정 정확도를 검증 |

WM-811K 라벨 편향: 172,950개 라벨(약 21.3%)이며 나머지는 미라벨이고 라벨 내에서도 정상/불량 및 패턴 간 불균형이 크다고 후속 연구가 보고한다. https://doi.org/10.1007/s10845-024-02377-4 . 따라서 unlabeled를 정상으로 취급하지 않으며 lot 단위 데이터 분할을 권고한다. SECOM 공식 baseline도 결측과 무관 feature를 다루며 104개 실패라는 불균형을 명시한다. https://archive-beta.ics.uci.edu/dataset/179/secom . 실패 탐지에서 always-pass 분류기는 단순 계산상 (1567−104)/1567 ≈ 93.36% accuracy이지만 실패 recall=0이다.

$$BER={1\over2}\left({FN\over TP+FN}+{FP\over TN+FP}\right)$$

위 BER은 양·음성 클래스 오류율의 산술평균. 두 분모 중 하나가 0이면 해당 평가 fold에서 정의 불가. 공식 UCI baseline과 같은 종류의 지표로 AMS의 희귀 고장 탐지기를 비교하되 F04의 물리 모델 및 개입 성과와는 별개다.

### 수율 연결을 검증할 데이터 요구사항

입경별 killer 확률에 필요한 정답은 동일 공정, 제품, 검사 임계치에서 추가 표면입자 좌표와 실제 다이 전기시험 결함을 결합한 데이터이다. 입자 크기별 결함 발생 확률을 제품과 공정별로 식별하려는 기존 연구는 Bell Labs의 inline/test 상관 모형 및 critical-area 문헌이 근거이나, 이 연구의 일반 공개 원시 매칭 파일은 not found. https://www.nokia.com/bell-labs/publications-and-media/publications/a-mathematical-model-for-defect-impact-based-on-in-line-vs-test-data-correlations/ ; https://ieeexplore.ieee.org/abstract/document/1001579

제안 정의: wafer pass에 대해

$$\widehat K_w=\sum_d N_{added,w,d} p_{kill}(d,\ell,p)$$

$N_{added}$ [particles]는 침착 또는 검사된 신규 입자 중 정의한 것을 명시, $p_{kill}$는 제품 $p$ 및 공정 $\ell$ 조건부 killer 확률 [0,1]. 이는 예상 killer defect 수의 proxy다. 실제 killer 수는 독립 라벨로 검증해야 한다. 별도로 균질 독립 Poisson 모형을 적용하는 경우 다이 기준 평균 $\Lambda_{die}=\sum_d D_{defect,d} A_{crit,d}$ (결함밀도 [m⁻²], 크기별 다이 critical area [m²])에 대해 $Y_{die}=\exp(-\Lambda_{die})$. 이 식에서 이미 치명성을 반영한 밀도를 사용한다면 kill 확률을 중복 곱하지 않는다. 웨이퍼 전체 killer 개수를 직접 다이 수율의 지수에 넣지 않는다. 기존 수율 모델 참고: C. H. Stapper, 1973, *IEEE Transactions on Electron Devices*, https://doi.org/10.1109/T-ED.1973.17719 ; inline defect의 critical area 비교 https://ieeexplore.ieee.org/abstract/document/1001579 .

제품·공정·입경별 공개 kill ratio 데이터, F04의 12단계 공정에 직접 대응하는 particle→defect→electrical test 패키지: **not found**. 따라서 공개 WM-811K/SECOM을 수율 모델의 물리 계수 근거로 사용하지 않고 expected killer proxy에 계수 미검증 표시를 남긴다.

## 8. 재현 가능한 계산 벤치마크: 공개 solver를 이용한 TAKT 축약모델 검증

다음 식과 인스턴스는 위 자료를 기반으로 **이 보고서에서 제안한 합성 시험**이다. 측정되지 않은 숫자를 실측으로 표시하지 않는다. 수식의 물리 수송 근거: https://www.nist.gov/publications/contam-user-guide-and-program-documentation-version-34 . 회복 시험 범위: https://www.iso.org/standard/14644-3 ; https://ecommerce.sist.si/catalog/standards/cen/5a2331a7-a3a7-409f-9ed1-d1a853f2f613/en-iso-14644-3-2019 .

### 8.1 최소 물질수지와 해석해

구역 $i$, 겹치지 않는 입경 bin $d$:

$$V_i \dot C_{i,d}=S_{i,d}+\sum_{j\ne i}Q_{ji}P_{ji,d}C_{j,d}-\sum_{j\ne i}Q_{ij}C_{i,d}+Q_{out,in}P_{out,d}C_{out,d}-Q_{out,ex}C_{i,d}-Q_{rec}\eta_d C_{i,d}-\sum_a A_{ia}v_{ia,d}C_{i,d}$$

$V_i$ [m³], $C$ [particles/m³], $S$ [particles/s], $Q$ [m³/s], $P$ [무차원 전달율], $\eta$ [무차원 필터 제거율], $A$ [m²], $v$ [m/s]. 재순환유량은 공급/배기와 중복 계산하지 않고 필터가 실제 제거하는 부분만 사용한다. 입자 흡착·응집·재비산·화학반응이 중요하면 별도 수지 항 필요.

단일 구역 excess 농도 $x=C-C_b$에서 일정한 $s=S/V$와 $k>0$인 시간 구간 길이 $h$의 해석해:

$$x_{n+1}=x_n e^{-kh}+{s\over k}(1-e^{-kh})$$

$$J_n=\int_0^h x(t)dt={x_n(1-e^{-kh})\over k}+{s\over k}\left(h-{1-e^{-kh}\over k}\right)$$

$x$ [particles/m³], $k$ [s⁻¹], $s$ [particles/(m³·s)], $h$ [s], $J$ [particles·s/m³]. $k=0$에서는 극한값 $x_{n+1}=x_n+sh$, $J_n=x_nh+sh^2/2$. $J_n$을 구간 전체의 농도 피크 하나로 대체하지 않는다. 사건 발생·소멸·wafer open/close 시각이 한 틱 내부에 들어가면 해당 틱을 분할한다. F04의 실제 물리 틱 길이는 주어진 물류 모듈의 30 s와 동일하다고 가정하지 않는다.

ISO 14644-3:2019 회복시험은 단방향류에서 권장되지 않는다고 명시한다. 비단방향 완전혼합에 대한 확인용 모델에서 $k=ACH/3600$ [s⁻¹] 및 $t_{100}=\ln(100)/k$이며 배경을 뺀 excess가 1/100로 감소하는 이상화이다. 실제 ISO 시험의 목표 농도 기준과 프로젝트의 배경 차감 지표는 구분해야 한다. https://ecommerce.sist.si/catalog/standards/cen/5a2331a7-a3a7-409f-9ed1-d1a853f2f613/en-iso-14644-3-2019

### 8.2 Golden 인스턴스

다음 수치는 독립적으로 손계산 가능한 임의 테스트 입력이다. 실험 문헌에서 따온 설비 사양이 아니다.

| 인스턴스 | 합성 입력 | 기대값 |
|---|---|---|
| G01 impulse | V=100 m³, N=100,000 particles 순간 방출, k=0.01 s⁻¹, x(0)=1000 | t100=460.517 s, J∞=100,000 particles·s/m³ |
| G02 source reduction | G01에서 N만 50% 감소 | t100 동일, J∞=50,000; 발생 지속시간과 회복 기준이 같아도 위험 50% 감소 |
| G03 ventilation | G01에서 k=0.02 s⁻¹ | t100=230.259 s, J∞=50,000 |
| G04 shielding | G01 농도 동일, 전 구간 일정 wafer-coupling γ=0.1 | wafer exposure=10,000, 실내 t100과 센서 피크는 동일 |
| G05 no removal | k=0, s=2 particles/(m³·s), x0=10, h=5 s | x1=20 particles/m³, J=75 particles·s/m³ |
| G06 finite event | 동일 N 및 V,k로 0–T 동안 일정 방출 | 모든 시간 적분 J∞=N/(Vk); 피크·wafer 노출창은 T에 따라 다름 |
| G07 zero-event | N=0, 초기 excess=0 | J=0, 감소율 분모 0 → NA |
| G08 prevention | 동일 잠재 이벤트가 intervention에서만 실행되지 않음 | 발생률 감소와 J 감소를 별도 기록, 이벤트 조건부 회복률 NA |
| G09 delay | 동일 event, 감지 직후 일정 지연 뒤 k 증가 | 구간별 해와 적분의 연속성; 조치 전에 이미 발생한 노출은 제거 불가 |

G01–G09의 기대값은 위 해석해로 계산한 수치이며 수치오차·분기 재현성을 검증한다. G06은 단일 구역, 일정 제거율, 무한 horizon, 배경 고정 및 선형 모형이라는 조건에서만 성립한다. G04의 γ=0.1은 가상의 시험 계수이며 실제 FOUP 보호 효율이라고 설명해서는 안 된다. 다구역 경우 CONTAM 예제와 입력을 맞춘 뒤 농도·유량·여과 누적량을 대조한다.

### 8.3 샘플링 및 물리 관측을 분리한 테스트

실제 카운터의 $n_{d,j}$ [particles]는 측정 창 $[t_j,t_j+\Delta t_j]$에 들어온 관측 개수이다. 일정 유량이면

$$\bar C_{d,j}=n_{d,j}/(Q_{sample}\Delta t_j)$$

저농도 이상화에서 $n_{d,j}\sim Poisson(Q_{sample}\int C_d(t)dt)$를 관측 모형의 후보로 두되, OPC의 coincidence loss, 효율, 튜브 손실 및 시간 상관을 독립 확인한다. Behrens의 28.3 L/min × 1 min은 0.0283 m³이므로 하나의 계수는 약 35.34 particles/m³에 해당한다(단위 환산 계산). 짧은 이벤트는 1분 계측의 평균에 숨을 수 있다. 출처: https://doi.org/10.1080/03639045.2022.2043352 ; ISO 표면 입자/샘플링 손실 논의 https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen

실측 채널이 누적 ≥0.5, ≥1, ≥5 µm라면 가능한 경우 차분하여 겹치지 않는 bin을 만든다. 누적채널을 서로 더하지 않는다. 비동기 센서에서 음의 차분이 발생하면 계측 검토 대상으로 남긴다. 이동도, 광학, 공기역학 직경 및 입자 질량의 정의를 기록한다.

## 9. 개입 점수와 실제 검증 계획

### 9.1 예방·완화·센서 검출을 구분

물리적으로 동일한 잠재 사건에 대해서 $A_{w,d}$를 웨이퍼 노출 적분으로 정의한다.

$$A_{w,d}=\int_{T_0}^{T_1}\gamma_{w,d}(t)\max(C_d(x_w(t),t)-C_{b,d}(x_w(t),t),0)dt$$

$\gamma$는 웨이퍼 개방 상태/외부 공기 전달의 간이 계수(무차원), $A_{w,d}$ 단위 particles·s/m³. FOUP 자체 내부 발생원에는 별도 상태 $C_{inside}$를 사용한다. $\gamma$는 물리 측정 없이 임의 고정하지 않는다. 침착 단계는

$$N_{dep,w,d}=\int A_{surf,w}(t)v_{dep,w,d}(t)C_{local,w,d}(t)dt$$

$A_{surf}$ [m²], $v_{dep}$ [m/s], $C$ [particles/m³], $N$ [particles]. 외부 농도만 있는 경우는 γ 보정 exposure 또는 구역별 계산을 사용하되 내부 농도 모델이 있으면 다시 γ를 곱하지 않는다. 구조의 근거: NIST 물질수지와 입경별 침착 패키지 https://www.nist.gov/publications/contam-user-guide-and-program-documentation-version-34 ; https://doi.org/10.5061/dryad.hdr7sqw1c ; SEMI E146 https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments-used-for-storage-and-transport-of-silicon-wafers .

권고 평가표(지표 자체는 프로젝트 정의):

| 지표 | 정의/분모 | 개입 효과 | 필요한 검증 자료 |
|---|---|---|---|
| event rate | $R=N_{event}/H_{eligible}$ [events/zone-hour]; 방문 기준이면 별도 events/visit | 예방 | 동선/작업 로그, 실제 발생 기회 수 |
| peak | 동일 측점·입경의 최대 excess [particles/m³] | 방출·전달 억제 | 센서 동적 실험 |
| exposure | 동일 관측 기간의 $\sum_w A_{w,d}$ 및 wafer-pass당 평균 | 예방+완화 | 회복 이력, 개폐·웨이퍼 위치 |
| PWP | 신규 입자 또는 signed net adders / 실제 wafer passes | 침착·보호 | SEMI E146 / 국내 FOUP 시험 |
| mitigation conditional | 동일 잠재 이벤트가 양쪽 모두 발생한 경우의 paired exposure 차 | 완화 | 짝지은 동일 사건 |
| prevented | baseline에서 발생하고 개입에서 발생하지 않은 잠재 이벤트 수 | 예방 | 공통 난수/잠재 이벤트 ID |
| 경제성 | 에너지, 유효 생산량, 개입 비용과 물리 개선을 별도 보존 | trade-off | 별도 비용 장부 |
| detection | event precision, event recall, false alarms/zone-hour, 시작/검출 지연 | AMS 검출 | 실측 또는 합성 주입 정답 |

예를 들어 G02와 G04는 사건 종료시간이 동일하고 G04는 실내 농도곡선까지 같지만 노출은 감소한다. 반대로 사건이 종료되어도 농도 및 표면 잔류는 지속될 수 있다. Zhang 등 2022의 입실 후 농도 변화와 Patel 등 2020의 발생 후 감쇠기 노출은 이를 별개 환경에서 관측한 자료이다. https://www.sciencedirect.com/science/article/pii/S0360132322010071 ; https://doi.org/10.1021/acs.est.0c00740

짝 비교는 같은 관측 기간/잠재 사건 정의에서

$$\Delta_j = E_{baseline,j}-E_{policy,j}$$

$$\eta_E=1-{\sum_j E_{policy,j}\over \sum_j E_{baseline,j}}$$

으로 제안한다. $j$는 독립 시드 짝, $E$는 동일 입경/단위의 노출량. 기준합이 0이면 비율 NA 및 절대 차이만 표시. 여러 입경을 합쳐 단일 위험으로 만들 경우 kill 가중치가 미검증이라면 크기별 벡터를 유지한다. seed별 위험차이의 CI는 시드 블록 단위로 추정하고 한 시드에서 수백 웨이퍼를 독립 표본으로 세지 않는다. 희귀 사건은 실제 시간당 빈도의 검증과 강제 주입 조건부 평가를 분리한다. 강제 주입을 실제 빈도처럼 합산하지 않는다. 시스템 비용 때문에 모든 seed에서 비손실인 정책만 채택하는 현행 계약은 별도 기록하되, 물리적 완화 판정과 합격 정책 판정을 구분한다.

### 9.2 실제 레버 등록표

| 레버 | 변경할 상태/계수 | 사용할 외부 자료 | 검증되지 않은 부분 |
|---|---|---|---|
| 가운 규정·형식·세탁 교체 | $S_{person,d}$, 적합성 상태 | Hu–Shiue, Meng https://doi.org/10.1016/j.dib.2015.12.031 ; https://doi.org/10.1016/j.jobe.2024.110829 | 팹별 실측 방출 분포 |
| 걷기 속도·활동 | $S_{person,d}(activity)$, 재비산 및 구역 전달 | Zhang https://doi.org/10.1016/j.buildenv.2022.109777 | 속도와 동선 교차 팹 데이터 not found |
| 제한 동선·작업시간 | 잠재 방문 발생 여부, 민감구역 방문율 | ISO 운영 프로그램 https://www.iso.org/standard/88599.html | 정량 효과 not found; 동선 제약에 따른 처리량 계측 |
| 국소 FFU 풍량/압력 | $Q$, 필터·구역 간 전달 및 $k$ | Behrens, Loomans https://doi.org/10.1080/03639045.2022.2043352 ; https://doi.org/10.1016/j.buildenv.2020.106861 | 실제 단방향류 팹 국소 회복 및 전력 |
| FOUP 개폐·보호·세정 | 내부 농도, 재방출, exposure window | SEMI E146, NNFC https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments-used-for-storage-and-transport-of-silicon-wafers ; https://www.nnfc.re.kr/prog/srvc/kor/sub01_01_07/01/view.do?srvcNo=98 | 해당 운반 환경의 PWP, 소재별 침착 |
| 차량 속도·동선·청소·부품 상태 | $S_{vehicle,d}$, 바닥 재비산, 이동 전달 | ISO 14644-14 https://www.iso.org/standard/91615.html | OHT/카트 실측 방출 계수 not found |
| 스필 대응·격리·세정 | 독립 화학/표면 물질수지와 zone 이용 가능 상태 | OSHA https://www.osha.gov/semiconductors/silicon/device-fabrication ; FOUP AMC https://doi.org/10.4209/aaqr.2014.10.0238 | 실물 대응 지연과 웨이퍼 결함 관계 not found |

레버는 권한·안전·가용성에 따라 실제 선택 가능한 상태만 노출한다. source, transport, product protection, response, prevention을 분리하며 모든 레버가 사건 duration을 변경할 필요가 없다.

### 9.3 검증 라이브러리의 데이터 계약

다음은 새 프로젝트 파일 구조를 강제하는 것이 아니라 연구 라이브러리에서 관리할 논리 스키마 제안이다.

| 테이블 | 최소 필드 |
|---|---|
| asset_manifest | dataset_id, DOI, version, file_url, retrieved_at, sha256, size_bytes, license, measurement_or_simulation, raw_or_digitized, domain |
| run | run_id, scenario, replicate, calibration_or_holdout, solver_version, geometry_id, random_seed, time_unit |
| opportunity/event | opportunity_id, event_id, source_class, actual_occurrence, zone, start_s, end_s, path, speed_m_s, garment_type, wash_cycles |
| particle_sample | run_id, sensor_id, time_start_s, sample_duration_s, flow_m3_s, bin_lower_um, bin_upper_um, diameter_type, cumulative_flag, count, detection_limit, saturation_flag |
| wafer_pass | wafer_id, lot_id, pass_id, process_step, route, carrier_id, open_close_times, exposed_area_m2 |
| wafer_inspection | wafer_id, pass_id, before_after, particle_coordinates, size, measured_area, inspection_threshold, capture_rate, repeatability |
| intervention | paired_seed_id, opportunity_id, action_id, decision_s, effective_s, adjustable_parameter_before_after, cost, feasibility |
| outcome | exposure_by_bin, net_adders, new_adders, killer_proxy, observed_test_result, event_rate_denominator, censoring |

고정 규칙: 결측을 0으로 변환하지 않는다. 논문 수치에서 역추정한 coefficient는 derived로 저장하고 원자료와 분리한다. 원본이 비공개면 실제 데이터 대신 합성 테스트를 쓰되 synthetic임을 파일과 화면에서 명시한다. 기준판과 개입판의 종료시각이 tail을 자르면 우측 검열 표시를 남기거나 공통 추가 회복기간을 둔다. 노출을 줄이기 위해 생산량을 줄인 정책이 단순히 총 노출량만으로 최고 점수를 얻지 않도록 동일 기회/기간 기준 총량과 wafer-pass당 지표, 처리량을 동시에 기록한다.

### 9.4 실행 우선순위와 판정 계약

- P0(계산 검증): G01–G09 및 NIST 공개 예제와 축약모델 비교. 해석해 일치, nonnegative 상태, 입자 수지 잔차 및 save/restore 후 동일성을 확인. 수치오차 허용범위는 프로젝트가 사전등록해야 하며 외부 표준이 지정한 허용치라고 부르지 않는다.
- P1(공개 실험): Hu–Shiue 표·Meng/Zhang 비교 및 Behrens 보충자료로 독립 조건의 농도 시계열, 피크, 회복기울기, 노출 적분을 검증. 원시 파일 없는 경우 보정 수준은 제한한다.
- P2(원시 침착): Hazelwood Dryad 패키지에서 교정 조건과 독립 측정법을 분리한 검증. 팹 웨이퍼 전이 전 witness/PWP 측정 필요.
- P3(실물 팹 또는 시험시설): FOUP 개폐/운반, 카트 정지·가동·청소 전후, 가운/속도/FFU 교차 시험. 계수 적합에 사용하지 않은 조건을 검증에 남긴다. 위험한 스필은 실가동 팹에서 고의 주입하지 않는다.
- P4(제품 결과): 실제 신규 입자와 다이 검사 연결 확보 전 killer proxy 표시 유지. SECOM과 WM-811K는 별도 AMS 분류 회귀시험.

추천 측정오차: 농도 RMSE [particles/m³], 회복계수 오차 [s⁻¹], 피크 시간 오차 [s], AUC 절대오차 [particles·s/m³], PWP 오차 [particles/pass]를 병기한다. 합격 수치 threshold 및 검출 이벤트 최소 지속시간은 not found(외부 범용값 없음); 목표 제품·측정 반복성·의사결정 민감도에서 사전 정한다.

현재 AMS가 약 79초/후보, 120초 예산이라는 것은 사용자 제공 내부 잠정 측정이다. 선형 단일/다구역 compact 모델을 후보 사전평가로 도입하고 전역 시뮬레이션과 비교하는 단계적 설계를 제안하지만, 실제 속도 향상 및 원인 랭킹 개선은 아직 측정하지 않았다. F04의 자기종료 이벤트가 0/81 전체 해결률의 어떤 비율을 차지하는지 별도 분모의 재계측 없이 추정하지 않는다.

## 10. 공개성/재현성 최종 판정

| 요구된 공개 증거 | 발견 판정 |
|---|---|
| 가운·활동별 측정 비교 및 실험 프로토콜 | B: Hu–Shiue, Meng, Zhang |
| 사람 출입·환기 변경·회복 실험 | B: Behrens, Loomans. 모든 원시 1분 데이터의 별도 배포 not found |
| 입경별 농도 감쇠·침착 원자료와 코드 | A: Dryad 948.71 MB |
| 단일·다구역 오염 수송 계산기 및 실행 예제 | S: NIST CONTAM, CPSC 모델 및 contamxpy |
| 공간분포 CFD 재현 후보 | S/A 후보: TOSVA; 코드 실제 권리/파일 확인 필요 |
| 반도체 실제 시설 입자 시계열 | B/C: 2024 Atmosphere 논문과 보충자료, 원자료 비공개 |
| 직접 OHT·AMHS emission factor 원시자료 | not found |
| FOUP PWP 공개 표준 결과 데이터 | not found; 국내 독립 평가 서비스 및 SEMI 시험방법 확보 |
| 팹 스필 대응 지연의 웨이퍼 피해 공개 원자료 | not found |
| 제품 및 입경별 killer ratio 연결 원자료 | not found |
| 반도체 이상/불량 패턴 공개 벤치마크 | A: SECOM, WM-811K 원배포/미러 권리 확인 |
| 사람·스필·차량의 예방/완화를 실제 wafer yield로 평가하는 공개 대회 | not found |

검색 범위는 논문 출판사, PMC/PubMed, NIST/NOAA/CSB 및 ISO/SEMI/IEST, 기관 연구 저장소, Dryad/OSF, UCI 및 코드 배포 페이지이다. 발견되지 않은 자료는 전 세계적으로 존재하지 않는다는 뜻이 아니다. 실제 다운로드·실행·실물 시험 전에는 어떤 레버도 독립 검증 완료로 승격하지 않는다.

## 11. 이 관점이 우리 사례에 바꾸는 사항

| TAKT/AMS 권고 | 직접 근거 URL |
|---|---|
| 사람·가운 모델을 방출원별로 분리하고 활동·세탁 조건을 보정 | https://doi.org/10.1016/j.dib.2015.12.031 ; https://doi.org/10.1016/j.jobe.2024.110829 ; https://doi.org/10.1016/j.buildenv.2022.109777 |
| 사건 종료와 회복 꼬리를 분리하고 32회 실험을 외부 검증 후보로 등록 | https://doi.org/10.1080/03639045.2022.2043352 ; https://doi.org/10.1016/j.buildenv.2020.106861 |
| 회복시간 계산은 단방향류에 무조건 적용하지 않고 exact update/적분 및 국소 계측을 병행 | https://ecommerce.sist.si/catalog/standards/cen/5a2331a7-a3a7-409f-9ed1-d1a853f2f613/en-iso-14644-3-2019 ; https://www.nist.gov/publications/contam-user-guide-and-program-documentation-version-34 |
| CONTAM을 오프라인 차분 비교기로 쓰고 독립 합성 golden 사례를 등록 | https://www.nist.gov/el/beed/nist-multizone-modeling/software/contam/download-contam ; https://www.nist.gov/el/beed/nist-multizone-modeling/software/cpsc-enp-model ; https://pypi.org/project/contamxpy/ |
| 입경별 침착 계수 검증 패키지를 확보하되 웨이퍼 전이는 별도 시험 | https://doi.org/10.5061/dryad.hdr7sqw1c ; https://www.iso.org/standard/70606.html |
| 차량 방출률은 직접 측정 전 미검증, FOUP/반송의 점수는 PWP로 계측 | https://www.iso.org/standard/91615.html ; https://www.nnfc.re.kr/prog/srvc/kor/sub01_01_07/01/view.do?srvcNo=98 ; https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments-used-for-storage-and-transport-of-silicon-wafers |
| 스필의 물질별 계측과 안전제약을 분리하고 중대사고 통계를 경미 스필 빈도로 쓰지 않음 | https://www.csb.gov/news/incident-report-rule-form-/ ; https://response.restoration.noaa.gov/oil-and-chemical-spills/chemical-spills/response-tools/alohas-limitations.html ; https://doi.org/10.4209/aaqr.2014.10.0238 |
| SECOM/WM-811K는 분석 회귀시험에만 쓰고 particle-to-yield 검증으로 과장하지 않음 | https://doi.org/10.24432/C54305 ; https://doi.org/10.1109/TSM.2014.2364237 ; https://www.mdpi.com/2073-4433/15/3/301 |
| 사람·스필·차량 개입의 1차 점수를 예방률·노출 적분·PWP로 별도 기록, 비용과 실제 수율은 검증 상태를 따로 유지 | https://doi.org/10.1021/acs.est.0c00740 ; https://doi.org/10.1080/03639045.2022.2043352 ; https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments-used-for-storage-and-transport-of-silicon-wafers |
