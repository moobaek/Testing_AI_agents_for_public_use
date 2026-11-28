---
id: X041-webgpt-data
question_id: X041
domain: semiconductor-processes
source: webgpt-data
title: 세정 후 자연산화와 공정 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #18 — 공정 사이 대기가 표면 상태를 변화시키므로 세정 완료 여부만으로 후속 공정 적합성을 판단할 수 없다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X041 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X041 — 세정 후 실리콘 표면의 시간 의존 상태를 검증할 재사용 증거 자산

조사일: 2026-11-28. 조사 관점: 공개 실험자료, 벤치마크, 측정 표준 비교시험, 재현 패키지 및 오픈소스. Deep Research 미사용. 대상은 HF-last 등으로 준비한 노출된 Si 표면의 세정·린스·건조 종료부터 다음 실제 공정 시작까지이다. 금속, 레지스트, SiGe 및 고온 열산화는 동일 모델로 간주하지 않는다.

## 0. 결론 및 앞선 보고서와의 차이

기존 일반 조사본을 GitHub master에서 읽었다(확인한 blob d90aa19ca7d3c83a8c06956b4a155999e1c4ba51). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X041/webgpt.md . 그 보고서의 Morita 공기 곡선 적합 및 건조 기체 끝점 검사, Miura 순차 반응 모델의 상세 설명과 코드, 일반 물리 이론을 재작성하지 않는다. 이번에는 독립 자료로 재검증 가능한가, 어디서 내려받는가, 수치·라이선스·조건·결측·측정 불확실성이 무엇인가에 집중한다.

**권고: 물리 성장 검증, 두께/종단의 관측 모델 검증, 시간 상태 인계의 소프트웨어 검증을 각각 다른 증거 자산으로 판정한다.** 현재 찾은 공개 자료 중 HF-last 실리콘의 다중 온도·습도·산소 분압 조합을 모두 포함하고 동일 시편의 절대 두께와 H 종단 원시 데이터, 반복 오차, 독립 측정 계수 및 실행 가능한 저자 코드를 함께 제공하는 패키지는 not found. 반면 실험 논문의 공개 그림/본문 수치, 공개 보충자료, 국제 계측 비교시험, 계측 역산 라이브러리는 존재한다. 따라서 전자를 요구하는 물리 정확도 승인을 후자로 대체하지 않되, 후자를 이용해 재현 가능한 검증 기반을 먼저 만든다.

이번 보고서의 새로운 결과는 다음과 같다.

- Deal 등의 역사적 증기 HF 실험을 독립 끝점 벤치마크로 확보했다. 공기 24시간 성장과 건조 N2의 두께 차이로 기존 영구 clean 및 분위기 무관 모델을 다시 기각할 수 있다. https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf
- Chen 등의 2019년 RSC 공개 보충자료는 공기·물·에탄올의 Si 2p 산화 신호, AFM, SE 및 IR을 서로 대조할 수 있다. 그러나 XPS 피크 면적비는 곧바로 nm 두께가 아니다. https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf
- Potts의 공개 학위논문은 세정 후 초기 성장의 추가 시계열과 실제 측정 시간 해상도의 한계를 제공한다. https://nanoscience.unibas.ch/fileadmin/user_upload/nanoscience/05_Studium/Masterstudium/Masterarbeiten_Archiv/master_thesis_potts_2013.pdf
- CCQM-K32/P84 국제 비교시험의 9개 SiO2/Si 표준 시편과 기관별 결과는 계측 보정 벤치마크이다. 1 nm 미만 자연산화 초기 성장 자체를 검증하는 실험이 아니다. https://eprintspublications.npl.co.uk/4204/1/AS27.pdf
- pyElli, refellips, NIST EAL, refractiveindex.info, lmfitxps, WebPlotDigitizer 등은 측정 역산 및 증거 추출을 지원한다. 각 도구의 공개 범위와 물리 적용 범위를 구분한다. 아래 6절 참조.

판정 표시: [관측]은 출처에서 확인한 특정 실험의 결과, [관행/도구]는 표준·공개 도구의 기능, [미확정]은 관측으로부터 일반화할 수 없는 부분, [제안/계산]은 본 보고서의 설계 및 재계산이다. not found는 이번 공개 검색 및 열람 범위에서 확인하지 못했다는 의미이며 존재하지 않는다는 단언이 아니다. 논문 그림의 무료 열람과 데이터 재배포 허락은 다르다. 라이선스를 확인하지 못하면 다운로드·내부 참조 가능 여부와 재배포 가능 여부를 분리한다.

## 1. 조사 범위, 접근 확인 및 데이터 계층

시드 세 건을 재확인하였다.

| 시드 | 서지와 접근 | 이번 활용 범위 |
|---|---|---|
| Yasaka et al., 1992, IEICE Transactions on Electronics E75-C(7), 764–769, Native Oxide Growth on Hydrogen-Terminated Silicon Surfaces | 공식 초록 https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng ; https://doi.org/10.1587/e75-c_7_764 | 결정면, 준비 조건 메타데이터의 근거. 무료 전문 그림 및 기계판독 원자료·데이터 라이선스 not found |
| Henrion, Rebien, Angermann, Röseler, 2002, Applied Surface Science 202, 199–205 | https://www.sciencedirect.com/science/article/pii/S0169433202009236 ; https://doi.org/10.1016/S0169-4332(02)00923-6 ; 직접 접근 403, 검색 인덱스의 출판사 발췌 확인 | 표면 준비, 거칠기, 수소 종단, 계면 상태의 공동 관측 필요성. 전체 수치계열/코드 not found |
| Miura, Niwano, Shoji, Miyamoto, 1996, Journal of Applied Physics 79, 4373–4380 | https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://doi.org/10.1063/1.362670 ; 직접 PDF 접근 제한(429), 인덱스 및 앞선 보고서의 원문 추출 대조 | RH별 초기 H 소실 및 산화막 곡선의 기준 후보. 원시 데이터·저자 코드·독립 계수 not found |

추가 검색은 native silicon oxide regrowth, vapor HF air nitrogen, HF etched silicon aging water ethanol supporting information, atmospheric oxidation ellipsometry XPS thickness time, native oxide doping 21 days, XPS silicon dioxide key comparison, silicon oxide benchmark dataset GitHub, metrology fitting packages, Zenodo, institutional repositories, patent duplicate 등으로 수행했다. 신규 출처는 공개 본문/초록/저자본/보충자료/공식 문서에서 확인되는 정보만 채택했다. PDF 화면 확인을 시도했으나 일부 요청은 캐시 미스·접근 제한·시간 초과로 실패하였다. 따라서 이번에는 그림을 픽셀 단위로 새로 디지타이즈했다고 주장하지 않고 본문 및 표의 숫자와 인덱스에 명시된 그림 설명을 사용한다. 그래프 점 단위의 정밀 추출은 미수행이다.

### 1.1 증거 등급 (이 프로젝트를 위한 제안)

| 등급 | 구성 | 허용되는 판정 |
|---|---|---|
| A | 기계판독 원자료, 단위, 시편/반복, 경계조건, 독립 계수, 버전, 라이선스 | 조건을 동결한 물리 검증 후보 |
| B | 원 논문의 표/본문 수치 또는 정량 그래프 + 조건 | 제한된 물리 벤치마크; 그래프 판독 불확실성 명시 |
| C | 원자료 없는 초록, 정성적 방향, 추정 계수, 미열람 SI | 가설 설정 또는 증거 요청의 출발점 |
| M | 인증/비교 시편, 광학·XPS 참조 데이터, 역산 코드 | 관측 모델 및 수치 처리 검증에만 사용 |
| S | 해석해 또는 합성 입력, 상태 저장/복원 시험 | 알고리즘 구현 검증; 실제 웨이퍼 물리 검증 불가 |

등급은 인용수나 저널 명성에 따라 자동 상승하지 않는다. 데이터와 코드 라이선스가 별개이고, A 등급이라고 해도 현재 제품과의 공정 경계 일치 여부를 별도 판정한다.

## 2. 신규 공개 실험자료: 획득·크기·라이선스·결함

### 2.1 증기 HF 후 공기 및 건조 질소: 독립 두께 끝점 B01

B. E. Deal, M. A. McNeilly, D. B. Kao, J. M. deLarios, Vapor-Phase Wafer Cleaning, Oxide Etching, and Thin Film Growth, ECS Symposium on Semiconductor Cleaning Technology, proceedings PV 90-09 (1990; 1989 심포지엄). 공개 전체 회의록 PDF: https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf . 논문 본문 인쇄 p.124 전후와 Fig. 7 인쇄 p.128의 air/dry N2 regrowth가 재사용 대상이다. 동일 연구진 결과를 담은 특허 Fig.14 및 관련 설명: https://patents.google.com/patent/WO1990004045A1/en . 특허를 독립 반복 실험으로 두 번 세지 않는다.

| 항목 | 확보된 내용 |
|---|---|
| 취득 | 회의록 PDF에서 해당 논문·그림·본문 추출. 특허는 동일 실험의 교차 확인용 |
| 크기 | 이번 계산에 사용 가능한 본문 수치: HF 직후 초기 1개, 24h 공기 1개, 건조 N2 24h 상한 1개. Fig.7 두 시간곡선. 전체 PDF 바이트 및 개별 점 수 not found |
| 표면/환경 | 증기 HF 처리, filtered air / dry N2, 24h 관찰. 해당 그림의 정확한 T, 건조 N2 수분 ppm, 도핑, 반복 수 not found |
| [관측] | HF 전 약 12 Å, 직후 약 4 Å, 공기 24h 약 12 Å, 건조 N2 24h 7 Å 미만. 저자 설명상 질소에서 증가량 약 1–2 Å. 수치는 본문 반올림값이며 그래프의 미세 좌표가 아니다 |
| 추가 [관측] | 습윤 기체에서 더 빠른 재성장, RH 약 40% 실내 조건에서 큰 증가, 어두운 조건에서 더 낮은 성장 보고. 건조 가스 대비 습윤 가스 2–3배, 일부 실내 공기 조건 최대 10배의 서술은 해당 실험의 상대비이지 보편 계수가 아니다 |
| 결함/차이 | 저자들은 자신의 실험에서 계단형 재성장을 확인하지 못했다고 기술한다. 초박막(약 1–15 Å)의 ellipsometry와 electron-beam Auger 추정값 차이도 보고한다. 두께 산출법 편향을 모델 잔차와 구분해야 한다 |
| 라이선스 | 공개 회의록은 열람 가능. 원자료의 독립 공개 라이선스, CSV, 저자 fitting code not found. 출판사 권리 및 재배포 허용 확인 전 PDF/그림을 저장소에 복제하지 않는다 |
| 가능 | 같은 준비 상태의 공기 대 건조 기체 방향, 24h 절대 두께 끝점, 영구 clean/환경 무관 가설 반증 |
| 불가 | 모든 RH/T의 반응차수, 고온/수중 전이, H 잔존량, 통계 신뢰구간, 시편 수준의 시계열 재현 |

출처: 위 ECS PDF 및 특허. 1 Å=0.1 nm 환산, 24h=86400 s. 아래 4절에서 본문 숫자로 실제 적합 및 홀드아웃 반증을 수행한다.

### 2.2 공기·물·에탄올의 시간별 다중 관측: B02

Lei Chen, Dien Ngo, Jiawei Luo, Yunfei Gong, Chen Xiao, Xin He, Bingjun Yu, Linmao Qian, Seong H. Kim, 2019, Physical Chemistry Chemical Physics 21, 26041–26048. Effects of surface chemistry on the hydrophilicity of silicon surfaces and its implications for adsorption of water. DOI https://doi.org/10.1039/C9CP04776J ; 초록 https://pubmed.ncbi.nlm.nih.gov/31746864/ ; 무료 보충자료 https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf . 그림의 재현 가치가 높은 공개 패키지이다.

| 자료 | 공개 범위 및 크기 | 검증 대상과 결함 |
|---|---|---|
| Fig. S2 XPS Si 2p | air, water, alcohol 3개 환경; 최대 28일; 산화 신호 피크 면적비 곡선/스펙트럼 | 산화 신호의 상대 변화 및 환경 순위. 면적비는 절대 nm가 아니다. 원 피크 카운트·파일·반복별 오차 not found |
| Fig. S3 AFM | fresh 및 각 환경 28일; 1×1 µm² 표면 이미지 | 표면 거칠기 변화. RMS는 산화막 두께가 아님 |
| Fig. S4 SE | fresh 표면의 광학 모델 및 스펙트럼 | 박막·거칠기 광학 모형. fresh의 oxide=0은 피팅 가정, 실제 원자층 부재의 인증값 아님 |
| Fig. S6/S7 등 IR | 물 흡착 관련 스펙트럼 및 시간에 따른 신호 변화, S7에 초기부터 28일까지 스펙트럼 | 표면의 물 흡착·화학 이력의 중요성. H-termination 원자 점유율과 동치가 아님 |
| 논문 본문 | HF 처리 표면, 서로 다른 저장 환경, 물 접촉각 범위 약 0–83° | 접촉각 단독으로 수분 흡착이나 산화 두께를 결정하지 않음을 시사. 물에서 형성되는 층의 세부 구조에 대한 해석은 가설 수준 |

[관측] 보충자료의 Si 2p 피크 위치는 기판 Si 약 99.15 eV, 산화 상태 성분 약 102.9 eV로 기술된다. HF 직후 산화 성분이 검출되지 않았다는 서술은 검출한계 미만이라는 뜻으로 취급한다. 피크 면적비의 물 환경은 약 0.21 수준에서 포화 양상, 공기는 약 0.1, 알코올은 약 0.05 수준으로 더 작다는 본문 설명을 이용할 수 있다. 그림 정밀 판독을 하지 않았으므로 이 반올림 숫자를 특정 28일 시점의 정확한 데이터로 강제하지 않는다. 공기 저장 습도는 약 35% RH로 기술되고 IR 계측 조건에 별도 습도 범위가 기술된다. 저장 RH와 측정 RH를 같은 필드에 혼합하지 않는다. 출처: https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf .

[관측] AFM 28일 비교의 fresh RMS 약 0.1 nm, water 약 0.25 nm, air 약 0.13 nm이고 alcohol은 뚜렷한 변화가 없었다고 보고된다. SE 모델에서는 fresh 표면의 산화막을 0으로 두고 Si와 void의 혼합을 사용한 거칠기 모델이 등장한다. 둘은 표면 높이 및 광학 응답이지 각각 산화막 실측 두께가 아니다. 출처: 위 보충자료 Fig. S3–S4.

취득: SI PDF 직접 다운로드; Fig. S1–S8 등 그림 단위로 식별. 기계판독 원시 자료 파일의 수, 바이트, 반복 시편 수의 완전한 목록, 저자 피팅 코드 not found. SI의 권리표시는 Owner Societies 2019로, 명시적인 개방 데이터 재배포 라이선스는 이번에 확인하지 못했다. 원문 숫자의 출처·측정법을 기록하고 자체 추출표 공개 전 권리 검토를 한다.

가능: 공기/액상/유기용매 환경을 같은 기상 RH 함수로 처리하면 실패하는지 확인; roughness와 oxide 관측량을 분리; 다음 공정에 영향을 줄 표면 친수성/수분 상태의 독립 필드 필요성. 불가: 산화 신호 면적비를 임의의 비례상수로 nm화, 공기 HF-last의 절대 성장 계수 도출, 에탄올 보호 효과를 N2 환경과 동일시. 물에 의한 추가 수분 상태/층 구조의 일반성은 미확정이다.

### 2.3 초기 시간축과 실제 계측 소요 시간: B03

Heidi Potts, 2013, MSc thesis (University of Basel/University of Toronto 연구), 공개 PDF https://nanoscience.unibas.ch/fileadmin/user_upload/nanoscience/05_Studium/Masterstudium/Masterarbeiten_Archiv/master_thesis_potts_2013.pdf . Fig. 4.1 인쇄 p.41의 자체 데이터와 inset에 인용된 다른 연구를 구분한다.

[관측] n형 float-zone, 양면 연마 Si, 저항률 77.5 Ω·cm, 3×3 cm² 시편, 2% HF 처리, 대기에서 petri dish 보관 조건. 약 두 달의 성장 관찰 및 약 10시간에서 4 Å(0.4 nm) 부근이라는 서술이 있다. 여러 위치의 스캔은 한 시편의 공간 반복일 수 있으며 이를 독립 웨이퍼 네 장이라고 집계하지 않는다. 저자는 4개 위치 스캔에 약 1.5 h가 걸리는 측정 및 XPS 에너지 분해능 0.01 eV 조건을 설명하고, ARXPS와 SE 두께 차이가 2 Å(0.2 nm) 미만인 비교를 기술한다. 출처: 위 학위논문 해당 장.

| 항목 | 판정 |
|---|---|
| 취득/크기 | 무료 학위논문 PDF, Fig.4.1 및 관련 본문. 자체 시계열 정확한 관측점 수, 다운로드 바이트 not found |
| 라이선스 | 저작권 표시가 있는 공개 학위논문; 별도 개방 데이터 라이선스 not found |
| 가능 | 독립 공기 곡선과 초기 몇 시간의 검증 필요성, 장비 계측 시간 때문에 t=0이 불명확해지는 문제, 관측법 간 비교 |
| 불가/결함 | RH·T 숫자, 모든 원 스펙트럼/반복 CSV/저자 코드 not found. 약 1.5h 측정 소요를 무시하면 빠른 초기 성장 점을 특정 순간 실측으로 잘못 취급할 수 있음 |

같은 그림의 inset에 쓰인 Chowdhury, Cho, Kherani, 2012, Applied Physics Letters 101, 021601, https://doi.org/10.1063/1.4733336 은 표면 산화막과 passivation/recombination의 관계를 조사한 별개 연구이다. 전문/기계판독 곡선은 이번에 not found. 후속 공정 품질함수는 별도로 측정해야 하며 이 자료를 포토레지스트 접착·DUV 수율 함수로 이전하지 않는다.

### 2.4 종단 종류가 다른 장기 시계열: B04

Ye Tao, Roland Hauert, Christian L. Degen, 2016, ACS Applied Materials & Interfaces 8, 13157–13165, https://doi.org/10.1021/acsami.6b03326 ; 저자 공개 PDF https://projects.iq.harvard.edu/files/taolab/files/acsami.6b03326.pdf ; 출판사 및 SI 안내 https://pubs.acs.org/doi/10.1021/acsami.6b03326 .

[관측] 유기 분자에 의한 Si(100)/(111) 표면 passivation 연구로, ethenyl-terminated Si(111)의 한 달 후 약 0.04 nm 수준의 산화 등가두께를 보고한다. 장기 비교의 산화 두께 포화 근사에서 저자가 가정한 0.8 nm 상한과 적합 시간상수 155±11일, 275±30일이 제시된다. 이는 해당 준비법의 적합값이며 Si(100)/(111) 및 시편 그룹을 원 그림과 대조하여 적용해야 한다. F 원자비 관련 시간 변화(초기 약 2–3 at%, 수개월 후 1 at% 미만) 및 여러 시간상수도 보고된다. 표면 종단은 H만으로 표현할 수 없는 경우가 있다는 근거이다. 출처: 위 저자 PDF 및 DOI, Fig.4 전후.

| 항목 | 판정 |
|---|---|
| 획득/크기 | 저자 PDF, 출판 9쪽 범위, Fig.4 비교. 그림 일부에 40 paired comparisons 등 표본 비교가 있으나 이를 전체 독립 시간점 수로 합산하지 않음. 전체 SI 파일 크기 not found |
| SI | 출판사 페이지에 XPS/접촉각 추가 정보의 SI 제공 안내. 이번에 SI 원자료를 직접 검사하지 못함 |
| 라이선스 | ACS 출판물/저자 공개본. 소스 데이터 및 코드의 개방 재배포 라이선스 not found |
| 가능 | 종단별로 속도 모델을 분리하지 않은 엔진의 반례, 장기간 관측 시 포화 가설과 시편 준비의 중요성 |
| 불가/결함 | 유기 passivation 시간상수를 HF-last Si 공기 모델에 전용할 수 없음. 0.8 nm는 모든 자연산화막의 상한이 아님. 독립 계수, 원시 측정, 시험 반복의 완전한 CSV not found |

[계산] 포화 가설에서 dx/dt=(x_s−x)/τ, k=1/τ이므로 위 두 τ의 중앙값은 각각 약 0.00645, 0.00364 day^-1이다. x_s, x는 nm, t, τ는 day. 이는 적합값의 역수이지 새로운 독립 속도 측정이 아니다. 출처 입력: 위 논문.

### 2.5 도핑/표면 준비의 독립 끝점 벤치마크: B05

Michele Della Ciana et al. (Kovtun, Summonte, Candini, Cavalcoli, Gentili, Nipoti, Albonetti), 2023, Langmuir 39, 12430–12451. https://doi.org/10.1021/acs.langmuir.3c01652 ; 기관 저자본 https://cris.unibo.it/bitstream/11585/951609/3/Della_Ciana_Native_Oxide_Revised-2-26.pdf ; 저장소 레코드 https://hdl.handle.net/11585/951609 .

[관측] 도핑 농도에 따라 자연산화된 Si 표면의 특성을 비교하며 연구 범위가 약 10^13–10^19 cm^-3에 걸친다. 21일 재성장, 약 80±7% RH, 약 16°C 보관 조건이 기술되며, 약 2.1×10^15 cm^-3 부근의 특성 변화가 연구에서 보고된다. 접촉각, 표면 morphology, 막 두께, XPS 등 다중 계측을 사용한다. 이 값들은 해당 준비/기판 그룹 및 분석의 결과이며 모든 도핑과 RH에 적용되는 물리 임계값으로 채택하지 않는다. 출처: 위 저자본.

취득/크기: 기관 공개 accepted manuscript, 출판 페이지 22쪽 범위, 출판사 SI 안내(추가 통계/두께·표면 특성). 실제 SI 원자료·그룹별 독립 웨이퍼 수·파일 바이트 not found. 기관 기록의 권리 조건은 출판 정책에 따른 일부 권리 유보로 취급; 별도 데이터 라이선스 not found. 가능: 같은 노출일의 도핑 그룹간 차이와 상태 스키마 검증, 공정 레시피가 알려진 경우의 endpoint. 불가: 단일 21일 조건을 온도 함수나 시간상수의 독립 계측으로 사용. 장기 포화에 대한 논문의 문헌 근거를 그 논문의 자체 시간 시리즈로 세지 않는다.

### 2.6 추가 탐색 후보: 초기 처리와 큐타임 후속 반응

| 출처 | 공개 자산·크기·권리 | 활용과 한계 |
|---|---|---|
| Takeuchi, Inaba, 1991, Analytical Sciences 7(Supplement), 333–334. https://doi.org/10.2116/analsci.7.Supple_333 | J-STAGE 무료 PDF 약 198 KB, 2쪽, Fig.1–2. https://www.jstage.jst.go.jp/article/analsci1985/7/Supple/7_Supple_333/_pdf/-char/en ; 공개 자료의 별도 데이터 라이선스·원 CSV not found | [관측] HF 및 SF6 처리, 도핑에 따른 산화 시간 변화 비교; HF 후 포화형과 SF6 후 해당 구간 선형 양상. 스캔/OCR에서 농도 지수나 정확한 시간 숫자가 불명확하여 이번 수치 적합 제외. 서로 다른 처리의 계수를 혼합하지 않음 |
| Ph. Dossian, 1992, Journal of The Electrochemical Society 139, 2956–2961, https://doi.org/10.1149/1.2069015 | 기관 초록 https://experts.azregents.edu/en/publications/the-activity-of-hfhsub2subo-treated-silicon-surfaces-in-ambient-a/ ; 전문 무료 그림/표, 원자료 크기, 데이터·코드 라이선스 not found | [관측] HF/H2O 처리 후 공기 노출 최대 약 10000 min에서 여러 시간 구간, vapor 처리와 표면 활성 및 후속 열산화막 특성 관계 보고. 정성적 준비·대기 의존 근거; 품질함수 정량 전이 불가 |

### 2.7 기존 주요 자산의 위치만 재등록 (중복 방지)

| ID | 원문 자산 | 파일 이용 가능성과 결함 |
|---|---|---|
| B00a | Miura et al., 1996 JAP, https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf | Fig.2/5/9/10 H 및 두께, RH별 적합. 원 데이터/저자 코드/라이선스 not found; 현재 직접 접근 제한 |
| B00b | Morita et al., 1990 JAP 68,1272–1281, https://doi.org/10.1063/1.347181 ; 공개 소송자료 PDF https://s3-us-west-1.amazonaws.com/ptab-filings%2FIPR2022-00641%2F2032 | Fig.1/2–4 및 Table I, 원 논문 동일본. 공개 미러는 저작권 개방 의미 아님. 기존 webgpt.md의 실제 9점 근사 적합/건조 holdout을 재사용하고 중복 적합하지 않음 |
| B00c | Li, Balazs, Anderson, 2005 JES 152(8), https://doi.org/10.1149/1.1946487 ; https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf | Fig.4–7, DO 및 분위기·시간·도핑, 저자기관 공개본. 원시 CSV/반복/코드 라이선스 not found |
| B00d | Tsunoda, Ohashi, Adachi, 2003 JAP 94,5613–5616, https://doi.org/10.1063/1.1613792 ; https://gunma-u.repo.nii.ac.jp/record/3533/files/JApplPhys_94_5613.pdf | HF 처리와 SC1, Fig.1–2, SE 로그 성장. 원시 측정 파일/라이선스 not found |

이 네 자산의 개별 점 수와 PDF 크기 일괄 확인은 not found. 기존 보고서의 계산 및 상세 조건을 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X041/webgpt.md .

## 3. 검증 가능한 물리량·상태와 모델 계약 (제안)

실험 자산과 상태 필드를 1:1로 연결한다. 프로젝트 내부 02-COMMON-ENGINE-BRIEF.md(2026-11-28 제공본; 외부 공개 URL 없음)는 물리 시각·상태 소유·save/restore를 공통 엔진이 관리한다는 설계 맥락을 제공한다. 내부 개발 수준을 독립 실측 근거로 간주하지 않는다.

| 데이터 필드 | 단위/분모 | 알려지는 시점/측정 | 근거 URL |
|---|---|---|---|
| wafer_id, surface_id, exposed_material, orientation | 식별자 및 Si 결정면 | 레시피·기판 명세, 앞면/뒷면 별도 | https://doi.org/10.1063/1.362670 |
| doping_type, N_dop | n/p, cm^-3 | 기판 명세 또는 실측, 모르면 unknown | https://doi.org/10.1021/acs.langmuir.3c01652 |
| prep_id, termination_class | HF aqueous/vapor, oxide-present, organic, mixed/unknown | 이미 수행된 작업·종단 분석 | https://doi.org/10.1021/acsami.6b03326 ; https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf |
| x_ox, x0 | nm, 해당 영역 SiO2 등가막 두께 | XPS/SE 등 방법 태그 및 uncertainty와 함께 마지막 측정/추정 | https://eprintspublications.npl.co.uk/4204/1/AS27.pdf |
| h, f, q | 0–1, 동일 피크/기준 대비 신호 비율 또는 별도 모델 분율; F 원자비는 XPS 정량 정의 명시 | H-IR, F-XPS 등 종별 별도 정의, 미측정이면 unknown | https://doi.org/10.1063/1.362670 ; https://doi.org/10.1021/acsami.6b03326 |
| R_ox, R_q, water_signal, contact_angle | 피크 면적비 무차원; RMS nm; IR 신호 정의; 각도 degree | 각 센서/방법 고유 관측량, 서로 치환 금지 | https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf |
| t_HF_end, t_rinse_end, t_dry_end, t_air_enter, t_last_update, t_dispatch | s, 동일 물리시계 | dispatch 이전 실제 이벤트 | https://doi.org/10.1149/1.1946487 ; https://nanoscience.unibas.ch/fileadmin/user_upload/nanoscience/05_Studium/Masterstudium/Masterarbeiten_Archiv/master_thesis_potts_2013.pdf |
| t_meas_begin/end, t_next_planned/start_actual | s | 측정 시간창, 계획/실제 구별. 실제 미래 시각은 dispatch에서 미지 | 위 Potts URL |
| phase, T, RH, p_H2O, p_O2, total_P, DO, solvent | phase; K; 0–1; Pa; Pa; Pa; mg/L(또는 보고한 ppm 정의); 화학종 | 실측 또는 명시한 환경 가정; RH는 기상만 | https://doi.org/10.1149/1.1946487 ; https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf |
| segment_id, param_version, evidence_id, validity, uncertainty | ID, 버전, 판정, nm 또는 해당 물리량 | 증거 스냅숏/환경 변경 로그 | https://eprintspublications.npl.co.uk/4204/1/AS27.pdf ; https://doi.org/10.1039/C9CP04776J |

[제안] dispatch에서 마지막 실제 시각까지 계산한 x, h 등을 반환하고, 미래 공정 시작 예상값은 별도의 what-if 상태로 계산한다. 물과 공기 전환 시 동일 시간을 다시 적용하거나 x를 0으로 리셋하지 않는다. 준비법에 따른 실제 제거/생성 변환만 초기값을 갱신한다. 기준 이벤트 이후의 시간은 t_exp=t−t_ref(s), t_ref는 HF 직후인지 dry 종료인지 원 자료마다 명시한다. 측정이 구간 평균이면 순간의 모델값 대신 그 시간창의 예측 관측량을 사용한다. 예컨대 균일 가중 평균은

$$\bar x_{\rm obs}=\frac{1}{t_b-t_a}\int_{t_a}^{t_b} x(t)\,dt$$

이며, t_a,t_b는 s, 분모는 측정 시간 s, x는 nm. 실제 장비 가중함수가 다르면 위 단순 평균의 적용은 미확정이다. 시간창을 모를 때 임의 보정하지 않는다. 계측 시간창의 중요성은 Potts 공개 학위논문 근거: https://nanoscience.unibas.ch/fileadmin/user_upload/nanoscience/05_Studium/Masterstudium/Masterarbeiten_Archiv/master_thesis_potts_2013.pdf .

### 3.1 관측식은 성장식과 별개이다

(1) XPS. Chen SI의 관측량:

$$R_{\rm ox}=I_{\rm ox}/I_{\rm Si}.$$

I는 동일 방법으로 배경을 제거한 산화 성분 및 Si 기판 피크 적분 면적, 동일 계수 단위(예: counts·eV), R은 무차원. 감쇠를 평면 균일막으로 근사하면

$$R_{\rm ox}=K\{\exp[x/(\lambda_{\rm eff}\cos\alpha)]-1\},\quad x=\lambda_{\rm eff}\cos\alpha\ln(1+R_{\rm ox}/K).$$

K는 감도 및 물질/기판 신호비를 반영하는 무차원 계수, lambda_eff는 nm, alpha는 법선 기준 전자 방출각, x는 nm. 식은 단순 감쇠 모델의 유도이며 ISO 14701 전문 공식의 완전한 구현이 아니다. K, EAL, 기하, 화학 상태 피크 분할 및 거칠기 조건이 맞아야 한다. Chen의 R을 이 보정 없이 nm화하는 것은 금지한다. 자료: https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf ; https://www.nist.gov/srd/nist-standard-reference-database-82 ; https://www.iso.org/standard/74818.html .

(2) SE. 측정 복소비

$$\rho=r_p/r_s=\tan\Psi\,\exp(i\Delta).$$

r_p,r_s는 무차원 복소 반사계수, Psi/Delta는 각도. 파장, 입사각, 기판 및 막의 복소 굴절률 n+ik, roughness 모델을 고정해 x를 역산한다. n,k는 무차원이고 서로 다른 k(반응속도)와 혼동하지 않도록 광학 k로 표기한다. 검증 입력은 실제 Psi/Delta 스펙트럼이고 모델로 생성한 스펙트럼을 실측으로 분류하지 않는다. https://pyelli.readthedocs.io/en/stable/auto_examples/plot_01_basic_usage.html ; https://doi.org/10.21105/joss.08503 .

(3) AFM RMS 높이:

$$R_q=\sqrt{\frac1N\sum_{j=1}^N(z_j-\bar z)^2}.$$

z_j, 평균 높이, R_q는 nm. N은 실제 유효 픽셀/측정점 수이지 독립 웨이퍼 수가 아니다. 평탄화 방법과 관측 영역을 저장한다. Chen 자료의 RMS는 산화막 두께로 쓰지 않는다. https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf .

(4) H 종단의 관측 예: h_obs=I_H(t)/I_H(t_ref), 동일 밴드·기하·시편 기준, 무차원. 실제 원자 점유율 h와 동일하다고 가정하면 별도 교정이 필요하다. F 원자비나 물 IR 흡수량을 h에 덮어쓰지 않는다. https://doi.org/10.1063/1.362670 ; https://doi.org/10.1021/acsami.6b03326 ; https://doi.org/10.1039/C9CP04776J .

### 3.2 후보 식과 증거별 식별 가능성

기존 보고서의 모델을 검증 인터페이스로만 정리한다. 원문 및 기존 수식/구현: https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.1613792 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X041/webgpt.md .

| 후보 | 시간 갱신식/단위 | 필요한 자료와 실패 조건 |
|---|---|---|
| Mclean 영구 clean | x'=x0 | B01 공기에서 증가하면 기각 |
| Mlinear | x'=x+rΔt, r nm/h, Δt h | B01 한 끝점으로 r 추정 가능; 곡선 형태 검증 불가 |
| Mlog | x=x0+a ln(1+u/τ), u'=u+g(E)Δt | a nm, u,τ h, g 무차원. B00d나 B01의 시간점으로 초기/장시간을 동시에 검증. 포화에 대한 외삽 금지 |
| Msat | x'=x_s−(x_s−x)exp(−kΔt) | x_s nm, k h^-1. 여러 시간점 또는 독립 x_s 필요. B04는 다른 종단 조건의 검증용 |
| Mseq | dh/dt=−k1 h, dq/dt=k2(1−h−q), x=x_b+(x_s−x_b)q | h,q 무차원; k1,k2 h^-1; x_b,x_s nm. B00a의 동시 H 및 두께 자료 필요, x 단독으로 모든 계수 독립 식별 불가 |
| Mphase | 기상·수중·유기 용매별 모델 전환, 상태 연속 | B02/B00c에서 방향 확인. 임의 동일 RH 함수 적용 시 기각 |

환경 함수 예(제안): p_H2O=RH·p_sat(T), RH=상대습도/100; p_O2=y_O2P. p는 Pa, T는 K, y는 기상 몰분율. 액상 DO mg/L와 기상 ppmv를 혼합하지 않는다. 가능한 반응식

$$k_i(E)=k_{i,ref}(p_{H_2O}/p_{H_2O,ref})^{m_i}(p_{O_2}/p_{O_2,ref})^{n_i}\exp[-E_{a,i}/R_g(1/T-1/T_{ref})]$$

여기서 m_i,n_i 무차원, E_a J/mol, R_g J/(mol K), k_i h^-1. 이 식은 계수 식별 계획이지 현재의 확정된 성장 법칙이 아니다. 한 환경에서의 시계열만으로 m_i,n_i,E_a를 동시에 추정할 수 없다. 여러 RH, T, pO2를 독립적으로 변화시키고 순차 반응에 필요한 H와 두께를 같이 계측해야 한다. 분위기 방향의 실험 근거 https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 ; https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf . 독립 계측한 실온 활성화에너지/반응차수 not found.

## 4. 신규 재현 계산 — 증기 HF 공기 24시간 적합, 건조 N2 홀드아웃

앞 보고서는 Morita Fig.1의 근사 9개 점을 적합했다. 이번에는 기존 보고서에 없는 Deal 등 B01의 **본문에 명시된 절대두께**로 독립적인 반증 시험을 추가한다. 원시 시간곡선은 아직 정밀 추출하지 않았으므로 끝점만 사용한다. 이 비교는 측정 반복의 신뢰구간을 갖춘 사전등록 시험이 아니라 이미 출판된 결과를 이용한 사후 반증이다.

출처: https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf (본문과 Fig.7); 동일 실험의 특허 교차확인 https://patents.google.com/patent/WO1990004045A1/en . 아래 숫자는 본문 반올림값이며, 1 Å=0.1 nm.

| 역할 | 환경 | t (h) | x (nm) | 데이터 유형 |
|---|---|---:|---:|---|
| 초기 조건 | vapor HF 직후 | 0 | 약 0.4 | 본문 수치 |
| train | filtered air | 24 | 약 1.2 | 본문 수치 |
| holdout | dry N2 | 24 | 0.7 미만 | 본문 상한; 정확 측정치 아님 |

가정: 공기 및 N2 실험 초기 표면을 공통 0.4 nm로 근사한다. 같은 웨이퍼의 두 환경 실험이 아니므로 시편 초기값 차이와 개별 반복 정보는 not found. 건조 수분 숫자 및 온도의 일치도 not found. 건조 분위기 자료를 계수 피팅에 넣지 않는다. 모델은 Mlinear, Mlog, Msat의 환경 독립 버전을 비교한다.

### 4.1 실제 계산

환경 독립 선형 모델 x(t)=x0+rt의 r=(1.2−0.4)/24=0.0333333 nm/h. 공기 순성장 평균 약 0.8 nm/24h이다. 독립 미시 반응 계수가 아니다. 학습점이 하나이므로 residual=0은 필연이고 학습 자유도는 0이다.

환경 독립형의 24h N2 예측은 1.2 nm. 실제 x_N2<0.7 nm이므로 e=prediction−observation>0.5 nm. 영구 clean x=0.4 nm은 공기 24h에서 약 0.8 nm 과소예측한다. D=x_air−x_N2>0.5 nm이고 환경 독립형 D_pred=0 nm이다. 따라서 이 두 후보는 해당 실험에서 분위기 의존성과 두께 차이를 설명하지 못한다. 불확실성 범위가 원문에 제시되지 않아 정식 유의확률은 not found. 차이의 수치적 하한으로만 제시한다.

같은 끝점으로 세 가지 곡선이 모두 맞는 비식별성을 확인하기 위해 로그 후보 τ=1h, 포화 후보 τ=24h를 임의로 고정한다. x0=.4 nm.

$$a=\frac{1.2-0.4}{\ln(1+24/1)}=0.248534\ {\rm nm},\qquad x_s=0.4+\frac{1.2-0.4}{1-\exp(-1)}=1.665581\ {\rm nm}.$$

여기서 a와 x_s는 본문 끝점에 맞춘 계산값, τ는 비교를 위해 정한 값이며 실측 상수가 아니다.

| 후보 | x(0), nm | x(6h), nm (미관측 예측) | x(24h, air), nm | x(24h, dry N2), nm |
|---|---:|---:|---:|---:|
| Mlinear | 0.4 | 0.6000 | 1.2 | 1.2 |
| Mlog, τ=1h | 0.4 | 0.8836 | 1.2 | 1.2 |
| Msat, τ=24h | 0.4 | 0.6799 | 1.2 | 1.2 |
| 관측 | 약 0.4 | not found (이번 정밀 추출 미수행) | 약 1.2 | <0.7 |

위 수치는 본 대화에서 실제 산술 계산했다. 6시간 예측 차이는 약 0.284 nm까지 발생한다. 끝점 일치로 모델 형상이나 x_s를 승인할 수 없음을 보여준다. 이 시험에서 세 환경 독립형은 모두 건조 끝점에 실패한다. 가령 g_N2=0.25를 임의로 놓은 선형 시간축약 모델은 x=0.6 nm을 계산해 상한과 방향을 만족한다. 그러나 이 g는 독립 측정/학습되지 않았고 홀드아웃 방향을 이미 아는 상태의 설명용 가설이다. 따라서 **환경 독립형 기각, 환경 의존형 수치 검증 미완료**로 판정한다. 단지 맞는 수를 골랐다고 합격시키지 않는다.

### 4.2 참조 코드 (본 보고서 작성, 외부 저자 코드 아님)

~~~python
from math import exp, log1p

# Deal et al., ECS PV 90-09: rounded numbers in text.
# https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf
# Units: nm, h. The held-out N2 result is an upper bound, not a point.
x0, t_train, air_train = 0.4, 24.0, 1.2
dry_upper = 0.7
r = (air_train - x0) / t_train
def linear(t):
    return x0 + r*t
def logarithm(t, tau=1.0):
    a = (air_train-x0)/log1p(t_train/tau)
    return x0+a*log1p(t/tau)
def saturation(t, tau=24.0):
    xs = x0+(air_train-x0)/(1-exp(-t_train/tau))
    return xs-(xs-x0)*exp(-t/tau)

for model in (linear, logarithm, saturation):
    assert abs(model(24.)-air_train)<1e-12
    dry_prediction = model(24.)
    error_lower_bound = dry_prediction-dry_upper
    contrast_prediction = model(24.)-dry_prediction
    print(model.__name__, model(6.), dry_prediction,
          error_lower_bound, contrast_prediction)
    assert dry_prediction > dry_upper  # reject null under text-value comparison

# Illustration only: not independently calibrated or validated.
g = 0.25
print("illustrative dry prediction", linear(g*t_train))
~~~

上記コード는 실행 가능한 재현 명세이며 해당 Python 블록을 제품이나 외부 패키지에서 실행한 것은 아니다. 산술 결과는 본 대화에서 JavaScript로 별도 계산했다. 단위·분모·검출한계 표기를 유지한다.

### 4.3 Chen B02는 별도의 관측량 방향 테스트

XPS 산화 성분 면적비 R의 공개 설명은 water > air > alcohol 양상을 시사한다. 이 순위를 절대 nm 순위라고 증명하지 않는다. R 모델을 별도로 갖는다면 같은 시각/동일 관측 기하와 보정에서 환경별 Rhat의 순위가 R_obs를 놓치는지 검사할 수 있다. 실제 점별 R 및 표준오차의 정밀 추출 전에는 정량 RMSE not found. 환경 독립 R 모델의 같은 시간 예측이 모두 같다면 관측된 차이를 설명하지 못한다는 정성 반증은 가능하다. 출처: https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf . B01의 nm 오차와 B02의 무차원 R 오차를 하나의 RMSE로 합산하지 않는다.

## 5. 독립 계측 벤치마크 및 참조 데이터

### 5.1 M01 — CCQM-K32/P84 국제 실험실 비교시험

M. P. Seah, 2008, National Physical Laboratory report AS27, CCQM-K32/P84 comparison of silicon oxide thickness measurements. 기관 레코드 https://eprintspublications.npl.co.uk/4204/ ; 원문 https://eprintspublications.npl.co.uk/4204/1/AS27.pdf ; 국제 비교시험 목록 https://www.bipm.org/fr/committees/cc/ccqm/wg/ccqm-sawg/final-reports .

획득: NPL PDF 약 1 MB, 46쪽. 9개 열산화 SiO2/Si 시편(5개 Si(100), 4개 Si(111), nominal 약 1.5–8 nm), 11개 실험실, XPS/SE/중성자·X선 반사 등의 비교. Table 2–3 기관별 결과, Table 4–5 보정, Table 6–7 보정 후 값, Table 8 key comparison reference values(KCRVs). 실험실별 원시 spectra files not found. 보고서 Crown copyright 2008; 데이터 재배포에 대한 별도 공개 라이선스 not found. 아래는 원문 표의 개별 수치를 재서술한 것으로 데이터셋 전체의 재배포 허용을 주장하지 않는다.

| 기판 | Table 8 KCRV 두께 nm | 보고 확장 불확실성 nm |
|---|---:|---:|
| Si(100) | 1.41 | 0.09 |
| Si(100) | 1.84 | 0.10 |
| Si(100) | 3.23 | 0.15 |
| Si(100) | 3.97 | 0.16 |
| Si(100) | 7.65 | 0.27 |
| Si(111) | 1.71 | 0.11 |
| Si(111) | 3.27 | 0.18 |
| Si(111) | 5.27 | 0.20 |
| Si(111) | 6.18 | 0.25 |

출처: https://eprintspublications.npl.co.uk/4204/1/AS27.pdf Table 8. 실제 fixture 작성 때에는 표의 원 sample ID, 방법별 원시/보정 열과 보고 신뢰수준을 함께 저장해야 한다. 위 표는 정렬한 요약으로 원 sample ID를 대체하지 않는다.

[관측/결함] 보고서는 시편 차이, 방법별 offset, 표면 오염의 영향을 다루며 일부 결과가 철회된 사례(Annex B NMIJ XPS/XRR)를 기록한다. 철회 결과를 유효 측정으로 합산하지 않는다. 보고서에 언급되는 오염 규모 0.3 nm 미만 및 시편 간 변동 약 0.06 nm는 이 비교시험의 맥락이며 모든 native oxide 오차로 대입할 수 없다. 이러한 차이가 목표 초기막의 두께와 같은 크기일 수 있음을 경고한다. 출처: 위 AS27.

[제안] 실험실/우리 계측값 d_i(nm), 대응 기준 d_R(nm)과 확장불확실성 U_i,U_R(nm)가 독립이고 동일 포함계수라면

$$D_i=d_i-d_R,\qquad U_D=\sqrt{U_i^2+U_R^2},\qquad E_n=D_i/U_D.$$

E_n 무차원. |E_n|≤1을 비교 판정의 한 후보로 사용한다. 실제 비교시험에서 공분산 또는 공통 기여가 있으면 중복 합산을 피해야 하고 U_D는 해당 보고서의 정의를 따른다. 이것은 본 프로젝트의 계측 시험 설계이며 원본 KCRV에 대한 독립 검증 결과가 아니다. 1 nm 미만 HF-last 성장의 초기층에는 비교시험 범위를 벗어나므로 별도의 sub-nm 시편/보정이 필요하다. ISO 14701:2018 표준 범위와 교차 확인: https://www.iso.org/standard/74818.html .

### 5.2 M02 — NIST SRD 82, Electron Effective-Attenuation-Length Database

공식 페이지 https://www.nist.gov/srd/nist-standard-reference-database-82 ; DOI https://doi.org/10.18434/T4MK5P ; 정부 카탈로그 https://catalog.data.gov/dataset/nist-electron-effective-attenuation-length-database-srd-82 . NIST 공식 페이지의 v1.3(2009) 프로그램은 XPS/AES에서 전자 EAL 계산용이다. 무료 다운로드 안내(폼 및 라이선스 조건 확인 필요), 적용 전자 에너지 약 50–2000 eV, 방출각 조건은 문서의 범위에 따른다(약 60°까지의 일반 범위 설명). 레거시 Windows 지원 안내와 최소 저장 공간 약 7.3 MB가 있으나 이를 파일 다운로드 크기로 잘못 기록하지 않는다. 공개 source code 및 실제 다운로드 바이트 not found. NIST 자료 사용 조건 https://www.nist.gov/open/license ; 개별 SRD 조건을 확인하며 임의로 CC0라고 표기하지 않는다.

가능: 전자 에너지, 재료, 방출각 조건의 lambda_eff 후보 산출·교차 검토. 불가: 자체 native oxide의 H 소실/성장 속도, 표면 거칠기·층 구조를 반영한 모든 실제 측정값 자동 보정, 기계판독 원 성장 데이터. 설치·실행은 이번에 미수행. 공식 제공 범위 밖의 광전자 에너지/기하 조건에서는 외삽 승인을 하지 않는다.

### 5.3 M03 — NIST SRD 20, XPS Database

NIST XPS Database, Naumkin, Kraut-Vass, Gaarenstroom, Powell 등의 편찬 자료, v5 계열(2023 갱신 안내), https://srdata.nist.gov/xps/ ; https://doi.org/10.18434/T4T88K . 공식 DB는 22000개 이상 선 위치, 결합 에너지 및 관련 데이터 레코드를 안내한다. 검색 인터페이스로 Si와 산화 상태 후보를 비교할 수 있다. 전체 원 DB 다운로드 형식/바이트와 현재 API 조건, 개별 라이선스 명세 및 source code not found; https://www.nist.gov/open/license 에 따른 권리 확인 필요.

가능: XPS 피크 라벨·화학 이동 확인 및 피크 초기 범위의 근거. 불가: 실제 시편의 정량 피크 면적, 성장 시간곡선 및 EAL 직접 계측. 문헌 기반 선 위치는 피크 높이와 면적의 자동 정답이 아니다. Chen SI의 실제 스펙트럼을 별도 관측 자산으로 등록한다.

### 5.4 M04 — 굴절률 데이터베이스

M. N. Polyanskiy, 2024, Scientific Data 11, 94, https://doi.org/10.1038/s41597-023-02898-2 . 공개 YAML 데이터 https://github.com/polyanskiy/refractiveindex.info-database ; 사용 설명 및 권리 https://refractiveindex.info/about . 2023년 말 논문 집계는 선형 광학 3135 레코드/605 재료, 비선형 193 레코드/89 재료. 데이터베이스 CC0 표시(개별 원 문헌은 별도 출처 표기), clone/ZIP으로 취득 가능. 현재 repo 전체 바이트 및 Si native oxide에 특화한 원자료 수 not found. 데이터베이스의 고지 및 각 레코드 원 출처·파장 범위를 확인한다.

가능: Si substrate, silica 등 n(λ), k(λ) 표/분산식을 독립 입력으로 고정하고 SE forward model을 실행할 수 있다. 불가: 모든 sub-nm 자연산화막의 실제 밀도, 조성, optical index 및 표면 roughness를 bulk silica로 보증. 광학상수와 x를 한 스펙트럼에서 과도하게 함께 fit하면 독립 계수 요구를 충족하지 않는다. SiO2/Si reference 자료와 자체 측정 간 교차검증이 필요하다. https://doi.org/10.1038/s41597-023-02898-2 ; https://doi.org/10.1063/1.1613792 .

## 6. 재사용 오픈소스 및 재현 도구 — 무엇을 검증할 수 있는가

다음은 공개 소프트웨어 문서 및 레포를 확인한 결과다. 전체 패키지 설치, 외부 도구 실행, 다운로드 해시 검산, 소스 감사 및 제품 통합은 이번에 수행하지 않았다. 버전/크기는 확인 가능한 특정 릴리스에 한정하며 최신이라고 주장하지 않는다.

| 도구·서지·URL | 획득/라이선스/크기 | 사용 가능 및 한계/알려진 결함 |
|---|---|---|
| pyElli, Müller, Chatterjee, Dobener, JOSS 2025, https://doi.org/10.21105/joss.08503 ; https://github.com/PyEllips/pyElli | pip install pyElli==0.23.1 또는 소스 clone; GPLv3 https://pyelli.readthedocs.io/en/stable/license.html ; PyPI 해당 릴리스 wheel 약 14.5 MB, sdist 약 15.4 MB https://pypi.org/project/pyElli/ ; 이전 v0.22.2 Zenodo 보존본 https://zenodo.org/records/14996157 | SiO2onSi.ellips.nxs example, Psi/Delta forward/inverse. https://pyelli.readthedocs.io/en/stable/auto_examples/plot_01_basic_usage.html . 예제 스펙트럼의 별도 데이터 라이선스/바이트/인증 두께 not found. dpolE importer 관련 결함 #213 및 관련 수정은 버전별 확인 필요 https://github.com/PyEllips/pyElli/issues/213 ; https://github.com/PyEllips/pyElli/releases . 막 초기값 20 nm 같은 예제 피팅값을 sub-nm 인증값으로 사용하지 않음 |
| refellips, Robertson et al., SoftwareX 20, 101225 (2022), https://doi.org/10.1016/j.softx.2022.101225 ; https://github.com/refnx/refellips | BSD-3-Clause, pip install refellips/clone; 문서 https://refellips.readthedocs.io/en/main/ ; 특정 설치파일/예제 바이트 not found | 독립 SE 구현 비교, 모델/피팅 및 불확실성 분석. 특정 native oxide 검증 실패 목록 not found. optical constants, layer model, 측정 조건의 불확실성을 해결하지 못함 |
| lmfitxps, Julian Hochhaus, https://pypi.org/project/lmfitxps/ ; https://lmfitxps.readthedocs.io/en/latest/about.html | MIT, PyPI 확인 버전 v4.2.0; 특정 파일 바이트 및 동일 X041 예제 not found | XPS background와 peak fitting, 원 신호에서 피크 면적 산출용. https://lmfitxps.readthedocs.io/en/latest/introduction.html . 확인된 X041 특화 결함 not found. EAL·K·geometry를 독립 측정하지 않으면 두께 진실값 보장 불가 |
| WebPlotDigitizer, Ankit Rohatgi, https://github.com/automeris-io/WebPlotDigitizer ; https://automeris.io/docs/ | 공개 프론트엔드 AGPLv3; 소스·지원되는 로컬 실행 경로, 클라우드/AI 기능은 공개 코드와 범위 구분; 버전별 번들 크기 not found | 논문 그림의 선형/로그축 좌표 추출, CSV 내보내기. 원시 측정은 아님. 점과 모델 선의 혼동, 해상도, 축 변환, 두께 오프셋이 주요 실패 양상. 도구 라이선스가 논문 그림에 적용되는 것이 아님 |
| ViennaPS, Reiter, Filipovic, SoftwareX 32, 102453 (2025), https://viennatools.github.io/ViennaPS/ ; https://github.com/ViennaTools/ViennaPS | 버전별 소스/패키지, v4.3 이후 GPLv3로 안내, 이전 릴리스 MIT 등 개별 LICENSE 확인; https://github.com/ViennaTools/ViennaPS/releases ; 설치 바이트 not found | 공정 level set 및 열산화 등 외부 검증 후보. https://github.com/ViennaTools/ViennaLS/blob/master/docs/OxidationSolver.md . 건식/습식 열산화와 실온 HF-last native oxide는 다른 문제. 예제의 oxide regrowth라는 명칭만으로 현재 물리와 동일하다고 채택하지 않음. GPU 기능의 버전/실험적 제한 확인 필요. https://viennatools.github.io/ViennaPS/examples/ |

pyElli와 refellips의 라이선스 차이는 통합 방식 결정에 영향을 준다. [제안] 독립 프로세스로 실행하거나 코드 통합 여부를 검토하되, GPL/AGPL의 법적 요건을 실행 구조만으로 자동 회피한다고 주장하지 않는다. 자체 엔진의 의존성을 고정하고 동일 input spectrum, optical constants, geometry, model thickness와 objective를 제공하여 양쪽 결과를 비교한다. 이는 계측 알고리즘의 교차 검증이지 물리 산화 성장 검증이 아니다.

[미확정] Miura·Morita·Deal 등의 상온 HF-last 다중 분위기 native oxide 시간곡선을 저자 데이터와 함께 직접 재현하는 공개 전용 소프트웨어, 공식 reference solver 및 benchmark instance repository: not found. 따라서 기존 보고서의 분석적 갱신 코드 및 이번 본문 계산을 자체 작성 코드로 명시하여 사용하는 것이 적합하다. 기존 코드 URL https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X041/webgpt.md .

## 7. 경쟁·공개 제조 데이터의 적합성

실제 wafer oxidation kinetics 전용 공개 대회, leaderboard, 규격화 train/test split, 수상 모델의 재현 패키지는 not found. 국제 CCQM-K32/P84는 대회가 아니라 계측 비교시험이다. https://eprintspublications.npl.co.uk/4204/1/AS27.pdf .

McCann, Johnston, 2008, UCI SECOM semiconductor manufacturing dataset, https://archive-beta.ics.uci.edu/dataset/179/secom ; https://doi.org/10.24432/C54305 . 공식 메타데이터 1567 instances, 591 features, 104 fail 사례, 결측값 및 시간 정보, CC BY 4.0. 공개 다운로드 가능. 데이터셋의 개별 압축 파일 바이트는 이번에 not found. 591 features의 카탈로그 정의와 실제 익명 센서 열 및 별도 label/timestamp는 import 시 대조한다.

SECOM은 AMS의 분류/결측/불균형 테스트에는 쓸 수 있지만 clean 종료, 표면별 x, H termination, RH, O2, 준비 레시피 및 다음 공정 시점의 명시적인 물리 인계 기록이 없어 X041 성장 모델의 검증에 사용할 수 없다. 익명 센서 열을 x 또는 RH라고 추정하지 않는다. 출처: 위 UCI 데이터 설명. 같은 이유로 열산화 TCAD 예제 또는 공장 scheduling benchmark의 성공을 native oxide 정확도로 계산하지 않는다.

## 8. 데이터 취득·추출·라이선스의 재현 절차 (제안)

### 8.1 원자료 장부

다음 필드의 manifest를 만든다. 실제 파일을 추가하거나 repository 구조를 변경하는 작업은 이번 요청 범위가 아니므로 설계만 기록한다.

~~~yaml
asset_id: X041-B01
source_url: https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf
citation: Deal et al., ECS PV 90-09, 1990
location: printed p.124 text and Fig.7 p.128
access: public_pdf
data_license: not found
artifact_sha256: not found
retrieval_date: 2026-11-28
extraction_method: rounded_text_values
raw_measurements_available: false
specimen_id: not found
preparation: vapor_HF
ambient: filtered_air
temperature_K: null
RH_fraction: null
p_O2_Pa: null
t_ref: after_vapor_HF
t_h: 24
value: 1.2
quantity: equivalent_oxide_thickness
unit: nm
relation: approximate
measurement_uncertainty_nm: null
digitization_uncertainty_nm: null
role: train
duplicate_group: Deal_vapor_HF_1990
~~~

raw_measurements_available=false는 공개 원파일을 확인하지 못했다는 의미이며 저자가 원측정을 하지 않았다는 뜻이 아니다. dry N2는 value=0.7, relation=less_than으로 따로 기록한다. 점 추출에서 missing 값은 null+not found 이유를 보존한다. PDF 해시, page index, PDF 인쇄 페이지, figure/panel, source chart 해상도, 축 교정점, 표본 ID, 독립 반복 단위, 단위, 관측법, 전처리, 오차 및 역할을 포함한다. 실제 SHA256은 바이트를 취득한 뒤에만 기록한다. 출처/수치: 위 B01 PDF.

### 8.2 그림 추출의 검수

1. 원본 벡터 PDF를 우선하고 화면 이미지의 DPI 및 축 정의를 기록한다. 현재 보고서에서 그래프 좌표 정밀 추출은 하지 않았다.
2. x축 logarithmic인 경우 두 교정점의 로그를 보간하고 t=0 표현이 가능한지 확인한다. 예컨대 pixel 위치 p1,p2와 양수 시간 t1,t2에서 log10 t=log10 t1+(p−p1)(log10 t2−log10 t1)/(p2−p1). 로그 변환 후 시간 단위 원복. y축 Å이면 0.1을 곱해 nm. 로그축 교정식은 본 보고서의 수학적 유도이다.
3. 원 그림에 나타난 marker와 모델 선을 구분한다. 모델선 위에 생성한 점을 관측으로 집계하지 않는다.
4. 독립 두 판독자가 같은 marker를 추출하고 차이를 기록한다. x_j^(1),x_j^(2)는 nm; 예시 추출 반복 차이 δ_digit,j=|x_j^(1)−x_j^(2)|/2(nm). 이는 단순 민감도 지표로 물리 측정 표준편차가 아니다. t의 추출 오차는 별도 단위로 남긴다.
5. 직접 표와 같은 실험의 숫자를 대조한다. 특허 Fig.14와 ECS Fig.7의 중복을 동일 duplicate_group으로 표시한다.
6. 배경·기판 차감, 광학상수, t=0, 관측량의 정의를 검토한다. raw R, x 및 h를 개별 열로 보존한다.

도구 출처 https://github.com/automeris-io/WebPlotDigitizer ; https://automeris.io/docs/ . 대표 비교 자료 https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf ; https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf ; https://doi.org/10.1063/1.347181 .

라이선스 정책 제안: metadata-only, source_link, digitized-research-only, redistribution-approved, open-code, independently-measured 태그를 분리한다. 본 보고서에서 직접 사용한 논문의 공개 URL은 접근성의 근거일 뿐 공개 데이터 라이선스를 보증하지 않는다. CC0 굴절률 데이터와 GPL/AGPL 코드, BSD/MIT 코드, NIST 자료의 실제 조건을 각각 기록한다. https://refractiveindex.info/about ; https://pyelli.readthedocs.io/en/stable/license.html ; https://github.com/refnx/refellips ; https://github.com/automeris-io/WebPlotDigitizer ; https://www.nist.gov/open/license .

## 9. 독립 계수, 환경 홀드아웃 및 수치 판정 계약

### 9.1 독립성의 기준

[제안] 다음 순서로 검증한다.

| 단계 | 입력 및 목표 | 홀드아웃/실패 판정 |
|---|---|---|
| V0 관측 소프트웨어 | M01 KCRV와 M02/M04 독립 광학·전자 입력, 실제 spectra 확보 시 두 독립 도구 | 정해진 시편/스펙트럼에서 두께 오차가 허용치를 초과하면 성장 모델 평가에 진입하지 않음 |
| V1 상태 및 초기 조건 | B03/실측 HF 이후 시간창, 초기 x 및 h, B02 roughness/물 신호 | t=0 및 측정량 정의 불일치 시 비교 불가 |
| V2 성장 형태 | B00a 다중 H·x, B00d 로그, B01 곡선, B03 추가 곡선 | 동일 준비·환경 학습 중간/초기 점 및 장시간 끝점. 선형/로그/포화/순차의 적합과 예측 분리 |
| V3 환경 전이 | 한 준비법 내 공기/RH 조건 학습, 별도 환경의 전체 시간곡선 봉인 | B01 건조 상한, B00b Table I, B00a RH 그룹, B02 별도 XPS ratio. 해당 관측량의 두께·방향 동시 평가 |
| V4 외부 독립 실험 | 다른 연구자/시편/날짜 및 실제 제품 준비 | 준비·측정법 차이가 크면 external test가 아니라 범위 밖 검증. 신규 측정 필요 |
| V5 수치 구현 | 해석해, 시간 분할, 저장/복원, 이벤트 경계 | 합성 입력의 불변식은 반드시 통과; 실측 성능과 분리 |

근거 출처: https://eprintspublications.npl.co.uk/4204/1/AS27.pdf ; https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.1613792 ; https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf ; https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf ; https://doi.org/10.1063/1.347181 .

독립 계수의 예: Mseq에서 H 신호와 모델 h의 대응이 검증되면

$$k_1=-\frac{\ln[h(t_2)/h(t_1)]}{t_2-t_1}.$$

h>0 무차원, t는 h, k1 h^-1. k2는 독립적인 h 및 x, x_b, x_s 관측으로 q=(x−x_b)/(x_s−x_b)를 얻어 qdot=k2(1−h−q)를 적분 적합한다. 이 계산은 Miura의 두 단계 식에서 유도한다. https://doi.org/10.1063/1.362670 . 독립 초기막, 포화막 및 H가 없으면 두께 곡선에 fitted k를 얻는 것과 독립 측정은 다르다. 특히 B01 한 끝점은 미시 계수 독립성의 근거가 아니다.

### 9.2 환경 범위별 증거와 결측

| 변수 | 공개 재사용 실험 | 실제 확인 범위/결측 |
|---|---|---|
| 준비 | vapor HF/aqueous HF/SF6/유기 종단/SC1 | 서로 다른 초기 x,h를 분리. B01, B04, B00d. 출처 https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf ; https://doi.org/10.2116/analsci.7.Supple_333 ; https://doi.org/10.1021/acsami.6b03326 ; https://doi.org/10.1063/1.1613792 |
| 습도/기체 | Miura 10/20/40% RH의 적합 그림; Morita 평균 23.7°C/42% RH 및 dry gas; Chen air 약 35% RH | RH 그룹의 원시 계수·공분산 및 다중 조건 원시 CSV not found. https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.347181 ; https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf |
| 온도 | Li 19°C/23°C 서로 다른 실험 조건; Della Ciana 약 16°C 단일 21d 조건; Morita UPW 온도 영향 | 동일 준비·동일 pH2O,pO2 하 여러 실온 기체 온도의 독립 시간곡선 및 E_a not found. 서로 다른 논문 온도값을 Arrhenius fit하지 않음. https://doi.org/10.1149/1.1946487 ; https://doi.org/10.1021/acs.langmuir.3c01652 ; https://doi.org/10.1143/JJAP.29.L2392 |
| 액체와 화학종 | Chen water/ethanol/air, Li DO 및 분위기 | 물과 기상 구분. 실제 UPW DO, solvent, 잔류 wetness 계측 필요. https://doi.org/10.1039/C9CP04776J ; https://doi.org/10.1149/1.1946487 |
| 도핑 | Della Ciana endpoint, Takeuchi/Inaba 조건별 성장 | 도핑 범위 이외 또는 준비법 변경의 보편 계수 not found. https://doi.org/10.1021/acs.langmuir.3c01652 ; https://doi.org/10.2116/analsci.7.Supple_333 |
| 분위기 전환 | 여러 고정 분위기 비교는 존재 | 동일 시편 air→N2→air 연속 실측, 반복별 H/x 시계열, 전환 시각 원자료 not found |
| 공정 품질 | Dossian 후속 열산화, Chowdhury et al. 표면 passivation | 제품별 다음 공정 x_limit/h_limit, resist coat 접착 및 수율 함수 not found. https://doi.org/10.1149/1.2069015 ; https://doi.org/10.1063/1.4733336 |

확립된 사실의 범위는 해당 조건에서 관측된 변화 및 비교이다. 보편 반응차수·포화두께·결함 경로의 확정은 별개의 문제이다. Deal의 계단 미관측과 Morita/Li의 계단형 또는 단계적 성장 관측은 상충하는 보편 진술로 만들지 않고 준비/환경/계측의 차이를 보존하여 검증할 대립 가설로 둔다. https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf ; https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 .

### 9.3 홀드아웃 오차 정의 및 사전 동결

실측 x_j 및 예측 xhat_j(nm), e_j=xhat_j−x_j(nm), N은 해당 평가 세트의 실제 유효 관측점 수(보간·합성 제외). 다음을 각 준비/환경별로 보고한다.

$$RMSE=\sqrt{\frac1N\sum_{j=1}^N e_j^2},\quad MAE=\frac1N\sum_{j=1}^N|e_j|,\quad bias=\frac1N\sum_{j=1}^N e_j.$$

세 지표 모두 nm. 반복 단위(웨이퍼/로트/날짜) 및 점 수를 별도 기록한다. 측정 및 추출 오차가 독립인 경우 σ_j²=σ_meas,j²+σ_digit,j² (nm²)로 분해할 수 있다. 알려진 오차만 사용하는 예시 가중 RMS는

$$WRMSE=\sqrt{\frac{\sum_j w_j e_j^2}{\sum_j w_j}},\quad w_j=1/\sigma_j^2$$

로 nm를 유지한다. σ 미지일 때 0으로 두거나 가중치를 무한대로 놓지 않는다. 상한 U_j만 알려진 값은 e_point로 취급하지 않고 별도 초과 잔차 max(0,xhat_j−U_j)를 기록한다. 검출한계 미만이 실제 0이라는 의미가 아니다. 방법별 불확실성 근거 https://eprintspublications.npl.co.uk/4204/1/AS27.pdf .

같은 준비·실측 시간·다른 환경의 두 관측값 x_A,x_B에 대해 D_obs=x_A−x_B(nm), D_pred=xhat_A−xhat_B(nm). 비교의 독립 표준불확실성을 u_A,u_B(nm)라 하면 u_D=sqrt(u_A²+u_B²) nm(공분산이 있으면 그 항 포함). [제안] 사전 지정된 검출 한계 δ_dir을 넘는 관측 차이에서 sign(D_obs)=sign(D_pred)를 요구하고 |D_obs−D_pred|의 허용치도 설정한다. 차이가 검출한계 이내면 방향 미판정이다. 분위기 비교의 근거: https://doi.org/10.1063/1.347181 ; https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf ; https://doi.org/10.1149/1.1946487 .

절대 허용치가 독립 계측 해상도 및 제품 영향에서 결정되기 전에는 임시 탐색 기준만 사용한다. 기존 보고서의 0.10 nm 스크리닝은 연구 설계이며 공정 규격이나 이번 사전등록 값이 아니다. X041의 공식 tolerance not found. 모델 선택을 마친 뒤 환경 전체, 웨이퍼/날짜 그룹을 분리해 test를 새로 확보해야 한다. 공기에서 학습 후 건조 기체 및 별도 RH·온도의 곡선까지 검증하는 것이 목표이며 B01의 끝점 실패만으로 모든 환경 의존형 중 하나를 승인하지 않는다.

### 9.4 합성 수치 검증은 별도 상태 테스트

[제안] piecewise constant k, g의 경우 동일한 초기값과 환경 이력에서 한 번의 긴 적분과 작은 스텝 여러 번 적분, 중간 저장/복원 결과가 일치해야 한다. 예를 들어 Msat는 정확 갱신 x'=xs−(xs−x)exp(−kΔt), Mlog는 u'=u+gΔt, Mseq는 기존 보고서의 정확해를 적용한다. t h를 쓰는 경우 초 입력을 3600으로 나눈다. 조건 변경에서만 segment를 끊는다. k=0, Δt=0, k1=k2 극한, 시간 역행 거부, valid/unsupported flags, 미래 예측이 실제 상태를 바꾸지 않는지 확인한다. 원 식/해석 구현 참조 https://doi.org/10.1063/1.362670 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X041/webgpt.md . 실제 엔진 회귀실험은 이번에 수행하지 않았다.

## 10. 채택·보류·실패 및 다음 증거 요청

| 자산/결과 | 판정 |
|---|---|
| B01 증기 HF 끝점 | 채택(B, 제한된 본문 수치). 환경 독립 모델 및 영구 clean의 독립 반증. 곡선·반복·조건의 정밀 데이터화 보류 |
| B02 Chen SI | 채택(B, 다중 관측 방향), nm 두께 환산 및 정밀 시계열 적합 보류 |
| B03 Potts | 채택(B, 시간창·초기 성장 자료), raw/정밀 곡선 추출 보류 |
| B04 유기 passivation, B05 도핑 | 별도 프로파일 및 비교용; HF-last 상수로 이전 기각 |
| M01 CCQM | 계측 벤치마크로 채택, 1 nm 미만 초기 성장 검증에는 불충분 |
| M02/M03/M04 | 독립 관측 입력/참조 데이터 후보; 설치 및 측정 대조 보류 |
| pyElli, refellips, lmfitxps, WebPlotDigitizer | 도구 후보 채택; 실제 사용/라이선스·버전 호환 및 개별 결함 재현 보류 |
| ViennaPS | 고온 공정 및 수치 구현 별도 조사; 실온 native oxide 대체 엔진으로 기각 |
| SECOM | AMS 데이터 처리만 가능, X041 물리 검증 데이터로 기각 |
| Mlinear/Mlog/Msat 환경 독립형 | B01 24h 건조 끝점 및 방향 실패로 기각 |
| 환경 의존형 g, Mseq | 후보 상태 유지. 독립 계수 및 새 환경의 blind holdout 필요 |

다음 요청의 우선순위는 (a) 동일 준비법에서 절대두께 및 H 종단의 원시 시간곡선 확보, (b) 초기막 및 독립 EAL/광학상수 교정, (c) 중간 RH와 동일 수분·산소 분압 하 온도 sweep, (d) 공기/N2/공기 전환 실험, (e) 원자료 재배포 및 저자 피팅 코드 권리, (f) 후속 공정 품질 대 표면 상태의 쌍 데이터이다. 모두 현재 not found 또는 미완료이다. 별도 실험에서 각 환경·독립 시편 및 반복의 정의, 실제 측정 시간, 기체 수분과 산소 분압, 모델 버전 및 측정오차를 먼저 동결한다.

조사 한계 및 본 보고서의 결정: 세 시드의 전문 접근은 제한되었고 일부 PDF 화면 조회가 실패했다. 그림 정밀 디지타이징, 실험 데이터 원본 다운로드/해시, 외부 프로그램 설치/실행, 코드 통합 및 제품 회귀 검증은 미수행이다. 공개 라이선스가 확인되지 않은 논문 자료를 오픈 데이터라고 표현하지 않았다. B01의 한 끝점 계산은 수행했지만 시편별 오차가 없는 사후 반증이며 shape/계수 독립 검증이 아니다. τ=1h/24h 비교, g=0.25 예시는 사용자 승인 없이 명시한 분석용 가정이고 운영 파라미터가 아니다. 데이터 등급과 판정 순서는 이 보고서에서 제안한 설계이다. 전체 물리 모델의 최종 채택은 보류한다.

## 11. 최종 — 이번 관점이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 근거 URL |
|---|---|
| 영구 clean 및 환경 무관 성장 폐기; 독립 공기/건조 24h 끝점 fixture 추가 | https://www.electrochem.org/semiconductor_cleaning/pv_90_09.pdf ; https://patents.google.com/patent/WO1990004045A1/en |
| 절대 x, XPS ratio, H 종단, roughness, water 신호를 별도 관측으로 저장 | https://www.rsc.org/suppdata/c9/cp/c9cp04776j/c9cp04776j1.pdf ; https://doi.org/10.1063/1.362670 |
| dispatch 실제 시각과 계획 시각, 계측 시간창 및 준비법 분리 | https://nanoscience.unibas.ch/fileadmin/user_upload/nanoscience/05_Studium/Masterstudium/Masterarbeiten_Archiv/master_thesis_potts_2013.pdf ; https://doi.org/10.1149/1.1946487 |
| 유기 종단·도핑·처리별 모델 프로파일 분리, 보편 k/포화값 금지 | https://doi.org/10.1021/acsami.6b03326 ; https://doi.org/10.1021/acs.langmuir.3c01652 ; https://doi.org/10.2116/analsci.7.Supple_333 |
| 계측 오차와 성장 오차 분리, 국제 KCRV 및 전자/광학 참조값 활용 | https://eprintspublications.npl.co.uk/4204/1/AS27.pdf ; https://www.nist.gov/srd/nist-standard-reference-database-82 ; https://doi.org/10.1038/s41597-023-02898-2 |
| 독립 SE/XPS 역산 도구 및 그림 추출 도구를 검증 전용으로 사용, 라이선스 별도 기록 | https://github.com/PyEllips/pyElli ; https://github.com/refnx/refellips ; https://pypi.org/project/lmfitxps/ ; https://github.com/automeris-io/WebPlotDigitizer |
| 온도/습도/산소/DO 전체 환경 홀드아웃을 고정하고 방향·두께 실패 시 거절 | https://doi.org/10.1063/1.362670 ; https://doi.org/10.1063/1.347181 ; https://doi.org/10.1149/1.1946487 |
| 수치 해·저장복원 회귀 성공을 실측 물리 성공과 구분; 열산화 및 SECOM 대체 금지 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X041/webgpt.md ; https://github.com/ViennaTools/ViennaLS/blob/master/docs/OxidationSolver.md ; https://archive-beta.ics.uci.edu/dataset/179/secom |

