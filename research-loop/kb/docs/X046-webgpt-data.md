---
id: X046-webgpt-data
question_id: X046
domain: manufacturing-processes
source: webgpt-data
title: 식품 열처리 냉점과 누적 치사율
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #23 — 안전 한계가 있는 제조 공정에서 평균 온도만으로 충분한 처리가 됐다고 판단하는 오류를 검증하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X046 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X046 연구보고서 — 식품 열처리의 이동 냉점 검증에 재사용할 수 있는 공개 데이터와 코드

조사일: 2026-11-28

## 0. 결론과 조사 범위

이 보고서는 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X046/webgpt.md (읽은 파일 blob SHA 6aefe9272c4b12b831e122546e8fa2f4b903d146)를 대체하지 않는다. 기존 보고서에서 다룬 Cordioli, Etzel, da Silva, Shafiekhani 등의 연구를 재요약하기보다, 다른 연구자가 실제로 입수하여 재현하거나 비교 시험에 사용할 수 있는 자료를 우선했다.

**핵심 결론: 설비의 열분포, 제품의 다점 열침투, 미생물의 사멸, 적격 전문가의 공정 설정은 각각 다른 증거를 필요로 한다.** 공개 데이터 중 이 네 가지를 동일한 제품·설비·런에서 모두 만족하고 이동하는 최소 치사량 경로까지 독립 실측한 패키지는 이번 조사에서 not found이다. 따라서 공통 엔진에 연결할 자료를 계층별로 채택해야 한다. FDA 열분포/열침투 구분: https://www.fda.gov/guide-inspections-low-acid-canned-food-22 ; 예정공정 설정: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 .

| 증거 | 우선 입수 후보 | 입증 가능한 범위 |
|---|---|---|
| 설비 열분포 | D01 산업 레토르트 Mendeley Data | 위치별 매체 온도 이력 및 열분포 분석 |
| 제품 열이력과 생물학적 관측의 연결 | D02 연어·돼지고기 CORA 재현 패키지 | 동일 연구의 중심온도, F 계산, 생존수 비교 |
| 온도만으로 안전을 주장하는 모델의 반례 | D03 닭고기 온도·생존수 Dryad | 중심과 표면의 차이, 불충분한 관측의 탐지 |
| 다점 제품 열전달 | H01 트레이 형상 연구, H02 회전/정치 레토르트 연구, D04 케이크 계측 | 센서별 온도 곡선 재현, 형상·운전 범위의 제한 |
| 미생물 사멸 실험 및 모델 | D05 ComBase, D06 동적 굴 연구 패키지, D07 SINDy 연구, T01 bioinactivation | 기질·균주별 적산 및 사멸 모델의 별도 비교 |
| 수치해석 오라클 | T02 FiPy, B01 자연대류 수치해석 기준 문제 | PDE 이산화와 수렴 시험; 실물 검증 아님 |
| 교환·재현 형식 | T03 FSK-Lab, RAKIP, PMM-Lab, FoodProcess-Lab | 모델 메타데이터 및 단계 연결 형식 |
| 규제상 권한 | G01–G03 FDA·CFIA 자료와 21 CFR | 공학 검증과 실제 예정공정/이탈 평가의 분리 |

위 표는 우선순위 제안이며 실제 다운로드·실행·모델 합격의 실적이 아니다. 출처와 접근 상태는 각 ID의 아래 절에 기재했다.

### 0.1 전제와 판정 표기

- [확립] 물리·수학 정의, 공개 문서에서 직접 확인되는 사실, 해당 관할 규정. [관행] 기술 지침·문헌의 방법. [조건부/논쟁] 특정 기질·장치·모델에서 보고되었지만 다른 조건으로 일반화할 수 없는 결과. [제안] 우리 엔진을 위한 검증 설계로서 규제기관의 요구 수치가 아니다.
- 데이터의 공개 여부, 저작물 라이선스, 코드 라이선스, 파일 입수 여부는 각각 다른 속성으로 기록한다. 공개 논문이나 GitHub 화면이 보인다고 자유롭게 코드·데이터를 복제할 수 있다는 뜻은 아니다.
- not found는 이번 검색에서 해당 근거를 확인하지 못했다는 뜻이다. 원문에서 접근 제한 또는 캐시 오류가 난 경우 별도로 표기한다. 파일의 실제 바이트·표본·행을 확인하지 않았다면 카탈로그 정보라고 밝힌다.
- 대상 제품, 용기, 설비, 균주, 생산 현장의 실제 교정 성적서, 법적 관할은 특정되지 않았다. 미국 FDA의 밀폐식품 규정과 공개 실험을 예로 들며 한국 등 다른 국가의 적용 판단은 하지 않는다. 검증용 공개 실험의 수치는 실무 공정의 시간·온도 설정 권고가 아니다.
- 공통 엔진의 내부 브리프상 기존 열전달, 모델 연결 및 상태 복구를 활용한다는 가정으로 제안한다. 식품 어댑터와 아래의 독립 검증을 이미 완료했다는 주장은 아니다.

## 1. 직접 입수할 가치가 있는 실측/재현 데이터

### D01. 산업 레토르트 열분포 — 용기 내부 냉점과 분리할 자료

Palacios-Bravo, Beltrón-Vinces, Baquerizo-Crespo (2026-05-05), Mendeley Data V1, DOI: https://doi.org/10.17632/drrk66bhk9.1 ; 저장소: https://data.mendeley.com/datasets/drrk66bhk9/1 .

[확립: 저장소 검색 인덱스의 메타데이터] 산업용 증기 레토르트의 가열·유지·냉각 구간에 걸친 다채널 온도 기록을 설명한다. 시간의 단위는 h이며 CH01–CH32까지의 채널과 적재 카트/자유 증기 공간에서의 계측 위치가 소개된다. 라이선스는 CC BY 4.0으로 표시된다. 직접 저장소 열기는 캐시 오류가 나서 원본 표는 아직 미확인이다.

| 항목 | 확인 결과 |
|---|---|
| 획득 | DOI 또는 Mendeley V1 페이지에서 파일 목록과 다운로드 확인 |
| 규모 | 설명상 최대 32개 채널; 파일 개수·바이트·런 수·행 수: not found |
| 라이선스 | 카탈로그 CC BY 4.0; 저자·DOI·변경 사항 기록 |
| 확인할 수 있는 대상 | 레토르트 공간 온도 편차, 카트/증기 공간의 열 지연, 실제 경계 이력 |
| 확인할 수 없는 대상 | 개별 용기 내부 냉점 경로, 대상 미생물별 사멸, 제품별 공정 적정성 |
| 결함/한계 | 채널의 정확한 위치와 교정 오차, 실제 제품 내부인지 여부, 결측·반복 및 증기 유량/엔탈피 기록의 완전성: not found |

출처: https://data.mendeley.com/datasets/drrk66bhk9/1 ; FDA가 두 시험을 구분하는 근거: https://www.fda.gov/guide-inspections-low-acid-canned-food-22 .

[제안] 우선 모든 채널을 vessel/distribution 또는 unknown으로 등록한다. 센서가 제품 내부라는 증거가 있는 경우에만 product/penetration으로 변경한다. 독립 입고 검사에서 CSV의 열 이름, 단위, 시간축 중복·역전, 장비 ID 및 채널 배치를 확인한다. 이 데이터로 제품 냉점 모델의 합격을 주장하지 않는다.

### D02. 온도–F–생존수의 연결 — 연어·돼지고기 공개 재현 자료

데이터 저자 Hernandez, Manuela; Vila Brugalla, Montserrat; Rivera Sánchez, Sasha Mir; Roig Sagués, Artur Xavier (2025), CORA Research Data Repository, v1: https://doi.org/10.34810/DATA2760 .
메타데이터: https://b2find.eudat.eu/dataset/41dcf438-411b-57d2-b1bd-b3cbce9a129e .
관련 논문 Vila-Brugalla 등 (2026, 온라인 2025-11-05), International Journal of Food Microbiology 446, 111516: https://doi.org/10.1016/j.ijfoodmicro.2025.111516 ; https://pubmed.ncbi.nlm.nih.gov/41218394/ ; https://www.sciencedirect.com/science/article/pii/S0168160525004611 .

[확립: 데이터 카탈로그 및 논문 초록] 동일 연구에서 제품 중심온도 기록, 처리 전후 CFU/g, 계산된 F 및 사멸 모델 적합 자료를 제공한다고 명시한다. Geeraerd·Weibull 계열 및 저장 중의 Baranyi·로그선형 모델 관련 자료가 설명되어 있다. 서로 다른 육류 기질과 가열 이력에서 미생물 반응을 비교한다. 이 데이터는 기존 일반 보고서에서 확보하지 못했던 열이력과 미생물 관측의 연결을 시험할 신규 후보이다.

| 항목 | 확인 결과 |
|---|---|
| 획득 | DOI에서 데이터셋 v1 선택 후 개별 TSV/텍스트 파일 및 설명 다운로드 |
| 규모 | 카탈로그의 Size 값 중 493–490774가 확인됨. 표시 단위, 총 용량, 파일 수 및 행 수는 not found; 직접 파일 미열람 |
| 라이선스 | 카탈로그 CC0 1.0 |
| 입력 | 제품 종류, 실제 중심온도 이력, 관측된 실험 조건; 설비 전체 경계온도와 유틸리티까지 포함하는지 not found |
| 정답 후보 | 제품 중심 실측 온도, 생존수; F는 계산 파생치로 별도 분류 |
| 조건부/논쟁 | 논문은 가열 이력과 기질에 따라 미생물 반응과 잔존 꼬리가 달라질 수 있음을 다룬다. 단일 D/z 모델의 일률 적용은 시험 대상 |
| 결함/한계 | 완전한 공간 센서 배열, 실제 최소 치사량 이동 경로, 원시 반복·검출한계·교정 메타데이터의 완전성: not found |

논문 및 카탈로그 근거: https://doi.org/10.34810/DATA2760 ; https://b2find.eudat.eu/dataset/41dcf438-411b-57d2-b1bd-b3cbce9a129e ; https://doi.org/10.1016/j.ijfoodmicro.2025.111516 .

직접 DOI·Dataverse·카탈로그의 파일 다운로드 접근은 이번 조사에서 실패했다. 따라서 파일을 이미 보유한 것으로 표시하지 않는다. 논문 저자 순서와 데이터셋 저자 순서도 별도로 저장한다.

[제안] 가장 먼저 확인할 것은 온도 파일과 생존수 파일의 run_id 조인 가능성이다. 한 런의 온도 실측으로 F를 계산한 값은 열전달 예측의 정답이 아니라 적산기의 검산값이다. 제품의 온도를 미리 맞춘 모델을 같은 런으로 재평가해 독립 정확도라고 주장하지 않는다. 별도의 런에서 측정된 온도를 예측한 후, 생존수 검증은 검출한계와 계수의 불확실성까지 포함한다. 생존수 비교를 했더라도 이 실험의 특정 제품 밖으로 전이하지 않는다.

### D03. 중심온도와 표면 사이의 관측 사각지대 — 닭고기 연구

Langsrud 등 (2020), PLoS ONE 15(4), e0230928: https://doi.org/10.1371/journal.pone.0230928 .
Dryad: https://doi.org/10.5061/dryad.rjdfn2z7c ; https://datadryad.org/dataset/doi%3A10.5061/dryad.rjdfn2z7c .
Zenodo 미러: https://zenodo.org/records/5010332 .

[확립: 논문과 저장소 인덱스] 실험은 닭고기의 열처리에서 중심온도와 표면 상태, 미생물 생존, 온도계 활용 등을 조사했다. 가열면과 직접 접촉하지 않은 표면에서 중심온도만으로 충분히 설명되지 않는 미생물 생존이 관찰된 사례를 포함한다. 단일 내부 센서가 전체 제품의 최저 사멸량을 대표한다고 가정하는 시스템을 반증할 자료이다.

- 획득: Dryad의 DataSet.xlsx 또는 Zenodo의 동일 이름 파일. 등록 크기 464.08 KB(Dryad), 약 464.1 KB(Zenodo). 실제 바이트 비교는 미수행. 라이선스: Dryad 데이터는 CC0 정책(https://datadryad.org/help/requirements/files ; https://datadryad.org/terms), 논문은 CC BY. 미러와 개별 파일의 권리표기를 다시 확인한다.
- 검증 가능: 센서 위치·가열 접촉면에 따른 편향과 중심값 단독 판정의 한계, 미생물 측정값과 제품 온도 관측의 관계.
- 검증 불가: 산업 레토르트의 전도/자연대류 모델, 이동하는 액체 경로, 모든 시각/모든 지점의 온도장.
- 직접 파일 미열람. 엑셀 시트·행 수, 모든 시각의 다점 온도, 전체 센서 교정 성적서: not found. 소비자 행동 설문은 열모델 정답과 구분한다.

출처: https://doi.org/10.1371/journal.pone.0230928 ; https://doi.org/10.5061/dryad.rjdfn2z7c ; https://zenodo.org/records/5010332 .

[제안] 부정 시험(negative control)에 사용한다. 모델이 중심온도 하나를 보고 제품 전체의 치사량을 관측했다고 표시하거나, 미계측 표면을 무조건 안전한 것으로 추정하면 테스트 실패이다. 어떤 실제 처리조건이 적합하다는 뜻이 아니다.

### D04. 베이킹에서의 다점 열이력 — 접근 신청이 필요한 후보

Jeehyun Lee, cake baking temperature dataset, Recherche Data Gouv, 데이터셋 DOI https://doi.org/10.15454/MI4A3S ; https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi%3A10.15454%2FMI4A3S ; https://b2find.eudat.eu/dataset/158611fa-c5c9-57f8-b466-2f1d1baca4d6 .

[확립: 저장소 메타데이터] 오븐 공기 및 제품의 중심과 하부 표면 등 열전대 계측 자료이며 송풍 설정을 달리한다. 카탈로그에 파일 1개, 578.3 KB(별도 메타데이터에는 592145 bytes), 11 변수·3603 관측으로 표시된다. Etalab Open Licence 2.0 표기와 별개로 실제 파일은 Request Access이고 B2FIND의 open access 값은 false이다. 등록/갱신 날짜의 해석 및 연계 논문의 정확한 서지: not found. 원본 미열람.

[조건부] 오븐 공기와 제품 온도의 분리 및 다점 열전달 검증에는 유용하지만 베이킹 중 증발·형상 변화 등을 무시한 고정 형상 전도 모델의 범위를 시험하는 자료이지 레토르트나 미생물 사멸의 정답이 아니다. 데이터가 공개 다운로드 가능하다는 전제로 개발 일정에 넣지 않는다.

출처: https://doi.org/10.15454/MI4A3S ; https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi%3A10.15454%2FMI4A3S ; https://b2find.eudat.eu/dataset/158611fa-c5c9-57f8-b466-2f1d1baca4d6 .

### D05. ComBase — 계수의 보편값을 금지하기 위한 기질별 실험 데이터

USDA Agricultural Research Service 및 공동 운영기관, ComBase: https://combase.ars.usda.gov/ ; https://apps.ars.usda.gov/pmip/combase .
USDA Data.gov 카탈로그: https://catalog.data.gov/dataset/combase-a-web-resource-for-quantitative-and-predictive-food-microbiology .
이용 조건: https://combase.ars.usda.gov/Disclaimer.aspx ; FAQ: https://combase.ars.usda.gov/FAQ.aspx .

[확립: 공식 설명] 식품 미생물의 성장·사멸 관측과 예측 모델을 제공한다. 전체 기록 규모는 USDA 카탈로그에서 65,000건 이상, 별도 홈페이지 설명에서 60,000건 이상으로 나타난다. 집계 시점과 전체 범위가 달라 보이는 숫자이며 열사멸 데이터만의 수량이 아니다. 레코드별 미생물, 매체/식품, 환경 조건과 시간별 관측 등을 검색할 수 있다. 검색 결과의 다운로드는 한 묶음 최대 500 records라는 공식 설명을 확인했다. 현재 전체 다운로드 파일 크기, 열사멸 전용 레코드 수, 중복 제거한 독립 실험 수: not found.

획득 절차는 무료 등록, 균주·식품·조건과 사멸 종류의 검색, 레코드 ID별 내려받기, 인용 문헌 확인이다. 공식 이용 조건은 비독점·양도 불가능한 이용권 및 일정한 개인·학술·과학·사적/내부 사업상 이용을 설명한다. 이를 CC0나 일괄 상업 재배포 허용으로 해석하지 않는다. TAKT의 배포판 포함 여부는 권리 범위를 따로 확인한다.

[조건부/결함] 배지 실험이 많이 포함되고, 동일한 조건으로 보이는 기록이라도 미생물·시험 이력과 실험실 등에 따라 관측이 달라질 수 있다. 데이터베이스 설명은 명백한 오류를 제외하고 출판된 데이터를 제공한다는 취지이며 무오류 보증이 아니다. 독립 검증은 레코드 ID 단위 무작위 분할이 아니라 논문·실험실·식품 기질 단위 그룹 분할을 우선한다. 같은 출처가 들어 있는 ComBase 모델의 예측을 실측의 대용품으로 취급하지 않는다.

출처: https://combase.ars.usda.gov/ ; https://apps.ars.usda.gov/pmip/combase ; https://combase.ars.usda.gov/Disclaimer.aspx ; https://combase.ars.usda.gov/FAQ.aspx .

추가 메타분석 후보: van Asselt & Zwietering (2006), International Journal of Food Microbiology 107, DOI https://doi.org/10.1016/j.ijfoodmicro.2005.08.014 ; https://pubmed.ncbi.nlm.nih.gov/16274824/ . 문헌에서 취합한 D값 4066개의 연구를 설명하지만 실제 추출 엑셀의 현재 다운로드 URL·라이선스는 not found이다. 단일 계수를 채택하기보다 이질성 검토에 사용한다. 기질/실험별 원자료의 완전한 대체물은 아니다.

### D06. 동적 사멸 실험과 분석 스크립트가 함께 있는 추가 후보

Wu 등 (2026-09-10), ASM Food Microbiology, e00008-26: https://doi.org/10.1128/asmfm.00008-26 ; https://journals.asm.org/doi/full/10.1128/asmfm.00008-26 .
재현 패키지 DOI: https://doi.org/10.5281/zenodo.19353286 .

[확립: 논문 공개 설명] 굴의 동적 열사멸 연구이며 데이터, 스크립트 및 결과 저장소가 기재되어 있다. 논문은 CC BY 4.0, 별도 보충 DOCX는 322.81 KB로 표시된다. 출판사 보충자료 재사용과 Zenodo 파일의 라이선스는 각각 확인해야 한다. 실제 DOI/Zenodo 열기는 실패했으며 데이터·코드 라이선스·파일 개수·용량·런 수: not found.

[제안] D02의 독립 출처 후보로 평가한다. 실측 시간–온도와 생존수를 확보한 경우에만 적산 모델을 독립 시험한다. 실제 굴 기질의 결과를 일반 식품/레토르트로 전용하지 않는다. 출처: https://doi.org/10.1128/asmfm.00008-26 ; https://doi.org/10.5281/zenodo.19353286 .

### D07. 희소 식별 모델의 재현 코드 및 실험 워크북

Zhang, Ahamed, Song (2022), Frontiers in Food Science and Technology 2:996399, https://doi.org/10.3389/frfst.2022.996399 ; https://www.frontiersin.org/journals/food-science-and-technology/articles/10.3389/frfst.2022.996399/full .
코드: https://github.com/hyunseobsong/sindy4inactivation .

[확립: 논문과 GitHub 목록] SINDy에 기반한 사멸 모델 식별 연구의 저장소이다. ExperimentalDataset.xlsx, runDDM4Inactivation.mlx, PAWN_GSA_Results.mat 및 SINDyAndPawn 폴더가 공개 목록에 있다. 연구에서 세 데이터셋을 비교하며 MATLAB R2021a 실행 환경이 명시된다. 논문의 일부 실험 매체 정보는 n.a.로 기재된다. 파일 실제 행 수·용량, 원시 반복, 재현 환경의 의존성 완전성: not found.

라이선스: 논문 공개 라이선스와 코드/데이터는 분리한다. 저장소 화면에서 명시적인 LICENSE를 확인하지 못했다. 따라서 다운로드 가능한 공개 소스라고 표시하되, 오픈소스 라이선스가 확인되었다고 하지 않는다. MATLAB 의존성도 고려한다.

[조건부/논쟁] 동적 사멸식의 변수와 형태를 데이터에서 선택하는 연구는 D/z 한 종류의 고정 모델만 유지하는 접근과 비교할 수 있다. 그러나 원래 실험에 대한 적합 성능이 독립 기질·런·온도 경로의 외삽 능력을 증명하지 않는다. 매체가 누락된 기록은 실제 특정 식품의 계수 근거로 등록하지 않는다. 코드는 실행하지 않았다.

출처: https://github.com/hyunseobsong/sindy4inactivation ; https://doi.org/10.3389/frfst.2022.996399 .

## 2. 다점 열침투를 검증할 수 있는 논문 그림과 표

기존 일반 조사에 있는 네 편의 열침투 연구를 반복하지 않고 아래를 추가한다. 그림에서 관측점과 저자 모델의 계산선을 구분해야 한다. 그림이 공개되어 있는 것과 원시 데이터를 자유롭게 재배포할 수 있는 것은 다르다.

| ID·저자/연도/학술지 | 실험·규모/수치 | 그림·획득 | 입증 범위·결함 |
|---|---|---|---|
| H01 Stowe, Bangar, Whiteside, Thomas, Birla (2025), Journal of Food Process Engineering 48(4), e70101 | 트레이 4개 형상, 동일 중앙 단면의 열전대 7개, 15 s 기록 간격; 형상별 3개 트레이 및 3회 실험으로 설명 | https://doi.org/10.1111/jfpe.70101 ; https://onlinelibrary.wiley.com/doi/full/10.1111/jfpe.70101 | 형상별 다점 가열 이력. 열 지도는 8개 시각에서 반복 평균과 보간을 사용하며 경계 온도 할당 가정이 있음. 색 눈금도 동일하다고 가정하지 말 것. 실제 전 공간 이동 냉점은 미실측 |
| H02 Cho, Park, Cheon, Chung (2015), Preventive Nutrition and Food Science 20(1), 60–66 | 정치 및 회전 레토르트의 중심온도 실험·해석 비교; 논문 보고 평균 온도 편차 각각 2.68%, 2.24%; 회귀 결정계수 0.975, 0.974. 5회 이상 반복으로 설명 | Figs. 3–4 온도, Fig. 5 계산 F 비교 후보. https://doi.org/10.3746/pnf.2015.20.1.60 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4391542/ | 동일 조건의 측정–해석 비교이며 보고 지표의 원래 분모를 재확인하기 전 우리 RMSE로 바꾸지 않는다. 선정된 중심점과 전 공간 최소 F는 다름. 상용 NISA 사용; 공개 재현 코드 없음 |
| H03 Yu, Ahn, Park (2023), Food Science and Biotechnology 32, 1057–1065 | 파우치 속 크기가 다른 채소 및 액체, 4×4 온도/시간 조건의 실험 설명 | https://doi.org/10.1007/s10068-023-01247-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10195961/ ; https://pubmed.ncbi.nlm.nih.gov/37215252/ | 제품별 열침투가 같다는 가정 시험. 정확한 원시 시각/센서별 표와 곡선 수 not found. 서로 다른 성분의 온도를 동일 상태로 강제하지 않음 |
| H04 Ramaswamy & Grabowski (1996), LWT 29, 82–93 | 포장 내부 잔류 공기에 따른 최저 치사량 위치 변화 | https://doi.org/10.1006/fstl.1996.0011 | 중심에서 상부 쪽으로 위치가 바뀔 수 있다는 연구 결과를 검토할 후보; 초록 확인 수준, 유료 원문 및 원시 데이터는 확보하지 못함. 범용 이동 거리/온도 범위 not found |

H01, H02, H03의 출판사/PMC 직접 본문 또는 그림 열기는 접근 제한·CAPTCHA가 발생했으며 검색 인덱스의 본문·그림 설명 및 서지로 확인했다. 따라서 그림 번호 또는 실험 배열이 확인된 범위에서만 데이터 입고 후보로 삼는다. H01의 구체적 OA 라이선스, H02/H03의 데이터 재사용 라이선스, H04 원자료 라이선스, 네 논문의 원시 CSV·파일 크기·반복별 완전한 이력: not found. 그래프를 실제로 디지타이즈하지 않았다.

[관행] 보고된 열침투·사멸 범위는 다음과 같이 좁게 읽는다.

| 수치/범위의 종류 | 이번 시각에서 사용할 근거 | 어떻게 시험하는가 |
|---|---|---|
| 설비 다점 온도 | D01 최대 32채널, 시간 h. 실제 온도 최솟값/최댓값은 파일 미확인으로 not found. https://doi.org/10.17632/drrk66bhk9.1 | 단위 변환·동시각 공간 편차 |
| 제품 열응답 | H01의 4형상·7열전대·15 s 샘플링, H02 온도 편차 2.24–2.68%는 논문의 보고 지표. https://doi.org/10.1111/jfpe.70101 ; https://doi.org/10.3746/pnf.2015.20.1.60 | 해당 형상과 운전의 시간 곡선만 시험; 논문의 오차 수치를 우리 허용치로 사용 금지 |
| 제품 열물성 | ASHRAE Handbook Refrigeration, Ch.19 식품 열물성의 성분별 상관식과 문헌. https://handbook.ashrae.org/handbooks/R18/SI/r18_ch19/r18_ch19_si.aspx | 추정 초기값 후보; 개별 제품의 독립 k, c_p, rho, 점도와 동일하지 않음. 해당 자료의 개별 이용권·실험 범위는 not found |
| D/z의 실험별 분포 | ComBase 및 van Asselt & Zwietering 2006. https://combase.ars.usda.gov/ ; https://doi.org/10.1016/j.ijfoodmicro.2005.08.014 | 같은 식품·균주·측정 조건의 기록을 골라 검정. 원시 데이터 미다운로드로 이 조사에서 새로 계산한 D/z 수치 범위는 not found |
| D/z의 구체적 수치 참고 | 기존 보고서가 검토한 Murphy 등(2002), Peng 등(2012), Yang 등(2022)의 제품별 보고 계수. https://doi.org/10.4315/0362-028X-65.1.53 ; https://doi.org/10.4315/0362-028X.JFP-11-490 ; https://doi.org/10.1016/j.foodres.2022.111288 | 해당 수치의 범위를 다시 일반화하지 않고, 이전 보고서의 근거 레코드로 연결; 원자료 입수는 not found |
| 본 엔진에서 범용 f_h, j_h, D, z, 최소 F의 유효범위 | not found. 제품과 대상 균주 및 실제 계측 미지정 | 기본값·안전 목표로 채택하지 않음 |

즉 논문의 수치 범위와 파일에서 계산한 독립 범위를 구분한다. 범용 범위나 공개 실험의 완전한 운전 경계를 발견했다고 주장하지 않는다.

## 3. 공개 코드·모델 교환 및 독립 수치해석 기준 문제

### T01. bioinactivation — 독립 적산·미생물 모델 오라클 후보

Garre, Fernández, Lindqvist, Egea (2017), Food Research International 93, 66–74: https://doi.org/10.1016/j.foodres.2017.01.012 ; 관련 bioinactivation FE 연구(2018): https://doi.org/10.1016/j.foodres.2018.06.057 .
저장소 https://github.com/albgarre/bioinactivation ; CRAN https://CRAN.R-project.org/package=bioinactivation ; 버전 정보 https://mirror.oit.ncsu.edu/cran/web/packages/bioinactivation/index.html ; 매뉴얼 https://cran.rstudio.org/web/packages/bioinactivation/refman/bioinactivation.html .

[확립: 패키지 문서] R에서 Bigelow, Mafart, Geeraerd, Peleg 계열의 사멸 모델을 처리하며 등온 및 비등온 시험의 적합/예측에 활용할 수 있다. 확인한 CRAN 버전은 1.3.1, GPL-3. 예제 중 등온 자료 36×3, laterosporus_iso 52×3, 동적 예제 20×3이라는 문서상 크기가 있다. 예제의 원 실험과 모사 자료 여부는 개별 설명과 원 출처를 재확인해야 한다. 전체 파일의 현재 바이트·독립 실험 수: not found.

획득: CRAN 패키지 또는 저장소의 태그/커밋 고정 후 설치. 매뉴얼과 예제부터 재현한다. https://mirror.cslabs.clarkson.edu/cran/web/packages/bioinactivation/vignettes/inactivation.html .

검증 범위: 이미 주어진 제품 온도 이력에서 적산과 사멸 모델의 수치 동작, 단위 처리, 적합·예측 분리. 제품 온도 자체, 열원, 이동 냉점, 실제 생산 검증은 다루지 않는다. 소형 예제의 독립 현장 대표성·현재 미해결 버그: not found. 이번 조사에서 실행하지 않았다. GPL-3 코드를 배포 제품에 통합하기 전 라이선스 의무 검토가 필요하며 우선 외부 비교 실행으로 평가한다.

### T02. NIST FiPy — 고형 제품 열전도 수치 검증

Guyer, Wheeler, Warren (2009), Computing in Science & Engineering 11, 6–15: https://doi.org/10.1109/MCSE.2009.52 ; NIST 서지 https://www.nist.gov/publications/fipy-pdes-python .
코드/릴리스 https://github.com/usnistgov/fipy/releases ; 설치 https://pages.nist.gov/fipy/en/latest/INSTALLATION.html ; 라이선스 https://pages.nist.gov/fipy/en/stable/LICENSE.html .
기준 예제 https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html .

[확립: 공식 예제] 유한체적 PDE 도구이며 1차원 확산 예제는 50개 셀을 사용하고 해석해와 비교한다. NIST의 저작권/이용 고지와 무보증 조건을 보존해야 한다. 예제는 저장소에서 가져오는 것이 적절하며 일반 설치 패키지에 모든 예제가 포함되어 있다고 가정하지 않는다. 전체 배포 크기와 최신 다운로드 바이트: not found. 코드 실행 및 현 버전 버그 검증은 미수행.

[제안] 식품별 물성을 넣기 전에 자체 전도 모듈의 검증에 쓴다. 반무한체 x≥0, 균일 초기온도 T_i, 고정 표면온도 T_b, 일정 열확산율 alpha, 내부 발열 없음에 대한 기준 관계(문헌 예제에 대응하는 해석식):

$$
\frac{T(x,t_s)-T_i}{T_b-T_i}
=\operatorname{erfc}\left(\frac{x}{2\sqrt{\alpha t_s}}\right).
$$

x [m], t_s [s], alpha [m²/s], T_i, T_b [°C 또는 K], erfc는 여오차함수. 분모 T_b−T_i≠0. 유한 영역은 먼 경계의 영향이 작을 때만 이 해와 직접 비교할 수 있다. 서로 다른 격자와 시간스텝에서 오차를 확인하고, 해당 수학 문제를 실제 용기 가열로 간주하지 않는다. 출처: https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html .

### B01. 자연대류의 기준 문제 — de Vahl Davis 비교 시험

G. de Vahl Davis (1983), International Journal for Numerical Methods in Fluids 3, 249–264, https://doi.org/10.1002/fld.1650030305 .

[확립: 원 논문 초록] 2차원 정사각형 공동의 공기 자연대류에서 Rayleigh 수 10³–10⁶ 범위의 수치해를 제시한다. 논문의 추정 수치 정확도는 낮은 Ra에서 약 0.1%, 높은 Ra에서 1% 미만이다. 이는 저자의 수치해 정확도 추정이지 식품 열처리 정확도가 아니다. 원표 전체는 확보하지 못했으므로 개별 Nusselt 수를 인용하지 않는다.

[제안] 해당 문제의 무차원 경계·물성 조건을 재현하고 속도와 온도장 및 벽면 평균 열전달의 오차를 비교한다.

$$
Ra=\frac{g\beta|\Delta T|L^3}{\nu\alpha},\qquad
Pr=\frac{\nu}{\alpha},\qquad
\overline{Nu}=\frac{1}{A}\int_A\frac{q''L}{k|\Delta T|}\,dA.
$$

g [m/s²], beta [K⁻¹], ΔT [K], L [m], nu [m²/s], alpha [m²/s], k [W/(m K)], q'' [W/m²]는 선택한 벽면에서 양의 열전달 방향으로 정의한 열유속, A [m²]는 벽면 면적(2차원에서 단위 깊이 기준)이다. Ra, Pr, Nu 모두 무차원. 해당 수치 기준은 층류·정해진 공동 경계의 검증이지, 점도 변화·식품 입자·회전 레토르트의 검증이 아니다.

획득: DOI 원 논문 및 저자의 비교 기준을 확보한다. 원문 라이선스는 공개 재배포 허가로 확인되지 않았다. 기준 문제의 원시 격자 파일·검증 CSV·참조 코드 다운로드: not found. 열처리 이동 냉점 자체를 대상으로 여러 참가자가 동일 봉인 실측으로 경쟁하는 공식 공개 벤치마크/대회도 not found. 출처: https://doi.org/10.1002/fld.1650030305 .

### T03. BfR 모델 교환 도구 — 공정 단계 메타데이터의 참조

| 도구 | 확보 경로·라이선스 | 재사용 범위와 한계 |
|---|---|---|
| PMM-Lab | https://foodrisklabs.bfr.bund.de/pmm-lab_de/ ; https://sourceforge.net/projects/pmmlab/ ; GPLv3, beta 표시 | 예측 미생물 모델 적합/교환. KNIME 4.0–4.3 관련 설치 안내 및 4.4 비호환 안내가 있어 환경 고정 필요: https://foodrisklabs.bfr.bund.de/pmm-lab-installation/ |
| FoodProcess-Lab | https://foodrisklabs.bfr.bund.de/foodprocess-lab/ ; https://sourceforge.net/projects/foodprocesslab/ ; GPLv3, beta, SourceForge의 갱신 기록 확인 | 단계, 원료, 오염원, 온도·시간·pH·수분활성·압력 등 연결 구조 참고. 이동 냉점 공간 열해석기가 아님 |
| FSK-Lab | https://github.com/SiLeBAT/FSK-Lab ; https://foodrisklabs.bfr.bund.de/fsk-lab-introduction/ ; https://foodrisklabs.bfr.bund.de/fsk-lab/ ; GPL-3 표기 | R/Python 모델 실행과 메타데이터 교환. 원 연구 Miguel de Alba Aparicio 등 (2018), Microbial Risk Analysis 10, 13–19: https://doi.org/10.1016/j.mran.2018.09.001 |
| RAKIP 모델 저장소 | https://foodrisklabs.bfr.bund.de/rakip-web-public-page/ ; https://knime.bfr.berlin/landingpage/RAKIP-Model-Repository/ ; 큐레이션 https://foodrisklabs.bfr.bund.de/rakip-web-model-repository-curation-and-publication-policy/ | 교환된 개별 모델을 입수하여 출처·가정·입력 단위·권리를 확인할 후보. 저장소의 공개와 개별 모델의 라이선스는 별개: https://foodrisklabs.bfr.bund.de/functional-details/ |

[확립: 프로젝트 공식 설명] 이 도구들은 예측 미생물학과 식품 위험평가에 필요한 모델 관리/실행·교환 구조를 제공한다. [제안] 공통 엔진에서 전체 KNIME 환경을 이식하기보다 메타데이터 구조를 참조하고, 필요할 경우 외부 비교 실행으로 유지한다. 각 다운로드 패키지의 정확한 현재 용량, 저장소 모델 수, 이동 냉점의 독립 실측 이력을 포함하는 검증된 FSKX 패키지, 현 버전의 구체적인 오류 목록: not found. 알려진 제약은 beta 표기와 PMM-Lab의 호환성 안내이며 직접 재현하지 않았다. 데이터 및 모델의 개별 권리를 확인한다.

## 4. 데이터 계약에 필요한 물리량과 적산기의 검증 수식

이 절은 기존 일반 보고서의 수식을 길게 반복하기보다 공개 데이터마다 무엇을 입력하고 무엇을 정답으로 사용할지 정의한다. 수식은 검산용이며 실제 식품의 운전 조건을 산출하거나 승인하지 않는다.

### 4.1 열원, 경계, 제품 및 센서의 분리

[확립: 에너지 보존 및 전도/대류 관계] 일정 물성의 제품에서 기본 열수지는 다음과 같다.

$$
\rho c_p(\partial T/\partial t_s+\mathbf v\cdot\nabla T)
=\nabla\cdot(k\nabla T)+q''' ,
\qquad -k\nabla T\cdot\mathbf n=h(T_s-T_b).
$$

T [°C 또는 K] 제품 온도, t_s [s], rho [kg/m³], c_p [J/(kg K)], v [m/s] 물질 속도(고정 고형물에서 0), k [W/(m K)], q''' [W/m³], n 외향 단위 법선, T_s 표면온도, T_b 국소 경계 매체온도, h [W/(m² K)]. 단상·단순 유변학의 근사이다. 상변화 및 온도 의존 물성·유동이 중요하면 보존형 엔탈피 방정식 및 별도 모델이 필요하다. 수치 검산의 근거: https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; 대류 기준: https://doi.org/10.1002/fld.1650030305 ; 실제 열침투 시험의 경계: https://www.fda.gov/guide-inspections-low-acid-canned-food-22 .

[제안] 저차 공정 모델의 각 제품 구역 i에 다음 에너지 장부를 사용한다.

$$
C_i\dot T_i=\sum_jG_{ij}(T_j-T_i)+G_{ib}(T_b-T_i)+Q_i,\qquad C_i=m_ic_{p,i}.
$$

C_i [J/K], m_i [kg], G [W/K], Q_i [W]. 내부 접촉 G는 두 구역에 반대 부호로 작용한다. 유동의 경우 질량수지를 포함한 엔탈피 이동을 추가한다. 공급 유틸리티에 대해서는 전기 전력 또는 증기 유량·엔탈피차, 열손실과 축열량을 분리한다. 에너지 E [J]=∫P[W]dt_s[s]. 실제 공급을 중복 합산하지 않는다.

D01은 T_b의 후보이고 D02 및 H01/H02는 제품 T_i의 정답 후보이다. 실제 전력·증기·온수 입력과 제품 다점 이력이 함께 있는 공개 패키지는 not found. 따라서 관측된 경계 온도를 입력한 조건부 예측과 유틸리티부터 예측한 end-to-end 시험을 별개로 한다.

시간 정보 계약(제안):

| 채널 | 입력으로 사용 가능한 조건 | 오프라인 검증 정답 |
|---|---|---|
| 설비 센서 | 의사결정 시각까지 도착한 경계 관측값 | 미래 경계값; 경계 예측 시험에서만 정답 |
| 제품 센서 | 과거 실측을 상태 추정에 넣는 모드일 때만 입력 | 봉인된 제품 위치별 미래/독립 런 관측 |
| 미생물 | 외부 근거로 고정된 대상 균주·기질·모델 계수 | 별도 관측된 생존수 또는 농도 |
| 공정 권한 | 외부 예정공정 문서와 버전 | 시뮬레이터가 생성하는 값이 아님 |

계측 위치, 센서 지연, 타임스탬프, 교정·결측을 보존한다. CFIA 열침투 시험 방법: https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies . FDA: https://www.fda.gov/guide-inspections-low-acid-canned-food-22 .

### 4.2 열침투와 D, z, F의 단위 정의

[관행] 일정 경계 T_b의 반로그 열침투 곡선에서 정의 가능한 직선 부분:

$$
y(t)=\log_{10}\frac{T_b-T_p(t)}{T_b-T_p(0)},\qquad
f_h=-1/(dy/dt).
$$

t [min], T_p 지정 위치 제품온도, y 무차원(양의 비율이 정의되는 가열 구간에서), f_h [min]. 직선 구간이 없거나 경계가 변할 때 하나의 f_h를 강제하지 않는다. 지연계수 j_h=10^{y(0)_{\rm extrapolated}}는 무차원 외삽값이다. 해당 실험에 대한 f_h/j_h 원표나 새로 계산한 범위는 not found. 근거: FDA ITG https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f ; CFIA https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies .

[확립: 로그선형 가정 아래 정의 및 수학적 관계]

$$
D(T)=D_{\rm ref}10^{(T_{\rm ref}-T)/z},
\qquad F_{\rm ref,z}=\int_0^{t_f}10^{(T_p(t)-T_{\rm ref})/z}\,dt,
\qquad L=\log_{10}(N_0/N_f)=F_{\rm ref,z}/D_{\rm ref}.
$$

D [min]은 특정 대상·조건의 등온 1 log 감소 시간; z [K]는 D의 한 자릿수 변화에 대응하는 온도차; T_ref [°C] 기준온도; F [min] 지정 T_ref와 z에서의 등가시간; t [min]; N_0,N_f 동일 단위의 생존 농도(CFU/g 또는 CFU/mL); L 무차원 log 감소량. 서로 다른 기질·균주·전처리 및 비로그선형 반응에서 단순식을 검증 없이 적용하지 않는다. 표준 기호 근거: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f ; 동적 모델의 비교 및 한계: https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf ; https://CRAN.R-project.org/package=bioinactivation .

[제안: 합성 수치 오라클] 임의의 무차원 시험 입력을 만들어 수식 구현의 정확성을 검산한다. 선형 보간 온도 구간의 적산에 대해 위 정의를 직접 적분하면

$$
a=\ln(10)\,(T_{i+1}-T_i)/z,\quad
\Delta F_i=\frac{\Delta t_s}{60}\,10^{(T_i-T_{\rm ref})/z}\frac{e^a-1}{a}.
$$

a=0에서는 마지막 비율의 극한이 1이다. Δt_s는 초, ΔF_i는 분. 이는 실제 처리조건이 아닌 수학적 단위·보간 검산이다. 표본 간 온도 경로가 선형이라는 가정하에서만 정확하며, 실측 분해능보다 빠른 온도 변동이 없는지 별도 평가한다. 사멸 모델이 로그선형이 아니면 이 관계로 실제 생존수를 확정하지 않는다. 수학적 근거: 위 FDA의 F 정의.

### 4.3 순간 최저온도, 고정 위치, 물질 경로의 구분

[확립: 위 F 정의로부터 수학적 도출] 공통 z>0와 동일 미생물 계수를 가정한다. 가능한 경로 p의 물질 위치 x_p(t)에서

$$
F_p=\int_0^{t_f}10^{(T(x_p(t),t)-T_{\rm ref})/z}\,dt,\qquad
F_{\rm least}=\inf_{p\in\mathcal P}F_p.
$$

$$
\int_0^{t_f}10^{(\min_{x\in\Omega}T(x,t)-T_{\rm ref})/z}\,dt
\le F_{\rm least}.
$$

Ω는 제품 공간, P는 물리적으로 가능한 물질 경로 집합. 고정 고형물에서는 x_p가 시간에 대해 고정이다. 시간별 전체 공간 최소를 적산한 값은 하한의 성격을 갖지만 실제 존재하는 경로의 치사량은 아니다. **일부 센서의 최솟값은 전체 공간의 최소보다 높을 수 있으므로 위 식의 공간 최소를 그대로 대체할 수 없다.** 이 차이를 시험하는 신규 증거가 H01의 제한된 단면 보간, H04의 포장 조건에 따른 위치 변화, D03의 가열 접촉면 차이이다. 출처: https://doi.org/10.1111/jfpe.70101 ; https://doi.org/10.1006/fstl.1996.0011 ; https://doi.org/10.1371/journal.pone.0230928 .

[조건부] 유동하는 제품에서는 Eulerian 지점별 온도곡선을 특정 물질 입자의 경로라고 주장하지 않는다. 완전 실측 경로가 없는 경우 least_lethal_path = unknown으로 표시한다. 기질에 따라 국소 사멸계수가 달라지는 경우 위 온도 단일 하한만으로 미생물 사멸 하한을 입증할 수 없다. 관련 과학적 한계: https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf .

## 5. FDA 등 공개 기술 자료의 역할: 규제 검증과 공학 시험 분리

### G01. 사용자 시드 1 — D, Z, F

FDA, Inspection Technical Guide No. 7 (1972), Sterilizing Symbols (D, Z, F).
https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f

직접 HTML 열람 확인. 역사적 기호 정의, 그림과 예제의 문서이다. 예시 그림은 실험 원시 센서 데이터가 아니므로 그 값을 제품 열전달 모델의 독립 정답으로 등록하지 않는다. 완전한 원시 표·코드·공개 실측 벤치마크·개별 그림 라이선스: not found. 화씨 온도차로 된 역사적 표현을 섭씨 온도차와 혼용하지 않는다.

### G02. 사용자 시드 2 — IFT/FDA 과학 보고서

Institute of Food Technologists (2000), Kinetics of Microbial Inactivation for Alternative Food Processing Technologies, Journal of Food Science 65, supplement s8, November 2000. 제출본 2000-03-29, 수정본 2000-06-02의 표기 확인.
https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf

이번 조사에서는 사용자가 지정한 정확한 URL의 PDF 텍스트를 직접 열람했다. 스크린샷 호출은 캐시 오류로 실패했다. 기술별 과학적 배경과 미생물 사멸 검증의 변수·한계를 논의하는 문서이며 서문의 취지상 자체가 FDA의 규제 정책을 설정하는 문서는 아니다. 데이터셋/실행 코드의 별도 패키지, 파일 바이트, IFT 자료의 재배포 라이선스: not found. 문헌 및 근거 계층으로 보관한다.

### G03. 시험 설계와 규정 — 실제 공정 승인이라는 플래그를 만들지 않는 이유

| 근거 | 재사용 범위 | 데이터/라이선스/규모 |
|---|---|---|
| FDA, Guide to Inspections of Low Acid Canned Food 22 | 레토르트의 열분포와 제품 열침투를 분리하여 느린 가열 위치를 조사하는 방법 | 공개 HTML, 시험 지침; 제품별 실험 원시 데이터·일반 라이선스·바이트 not found. https://www.fda.gov/guide-inspections-low-acid-canned-food-22 |
| Canadian Food Inspection Agency, Heat-penetration studies | 열침투 연구의 계측·조건·시간 표기 및 설계 참고. 직접 HTML 열람 | 연구 지침으로서 실험 파일이 아님; 원시 자료·게시일/별도 라이선스 not found. https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| 21 CFR 113.83 | 미국 해당 저산성 밀폐식품의 예정공정은 적절한 전문성과 시설을 갖춘 사람이 설정. 제품/설비 변동과 중요 인자 고려 | 공식 법령 HTML, 다운로드 데이터 없음. https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 |
| 21 CFR 108.35(c)(2) | 예정공정 정보 제출이 그 정보의 FDA 승인 자체가 아님을 명시; 안전에 영향을 주는 변경은 적격 전문가 근거 필요 | 공식 법령 HTML. https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35 |
| 21 CFR 113.89 | 예정공정 미달 또는 중요 인자 이탈의 평가·처리·기록 | 공식 법령 HTML. https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89 |

[확립/규정] 위는 해당 미국 규제 범위의 요구이고, FDA의 기술 문서나 공개 데이터에 대한 모델 일치가 실제 상업 공정의 적정성 판단과 동일하지 않다. [제안] 공학 상태는 ENGINEERING_TEST_PASS, ENGINEERING_TEST_FAIL, INSUFFICIENT_EVIDENCE, OUT_OF_DOMAIN으로 제한한다. 외부 권한자의 예정공정 문서와 변경/이탈/출하 판단은 읽기 전용 별도 객체로 관리한다. FDA에서 공개한 범용 온도 RMSE/F 과대평가 허용치, 실측 런 수 하나로 모든 식품을 승인하는 규칙, 시뮬레이션만으로 허가하는 절차: not found.

## 6. 실제 입고 후 독립 검증하는 방법

### 6.1 입고·라이선스·데이터 계보

[제안] 데이터셋별로 다음 manifest를 생성한다. 실제 원시 파일을 다운로드하지 않은 후보는 ACQUISITION_PENDING으로 남긴다.

| 필드 | 목적 |
|---|---|
| dataset_id, source_url, DOI, version, retrieved_at, sha256, bytes | 논문·자료·파일 버전을 고정 |
| license_id, license_url, copyright_holder, redistribution_status | 논문/데이터/코드의 권리를 별도 판정 |
| provenance_kind | raw_observation / digitized_observation / derived / synthetic / numerical_reference |
| experiment_id, lab_id, lot_id, run_id, product_id, geometry_id | 독립 분할 및 중복 제거 |
| channel_id, sensor_role, x_m, y_m, z_m, sensor_frame, calibration_id | 설비·제품·센서 좌표 및 불확실성 |
| sample_time_s, available_time_s, quantity, unit, value, quality_flag | 물리시간과 데이터 도착시간 구분 |
| organism_id, strain_id, matrix_id, assay_id, count_unit, detection_limit | 미생물 검증의 분모와 검출한계 |
| use_scope, limits, missing_fields | 경계/열전달/사멸/수치/권리의 입증 범위 |

공개 그림을 디지타이즈한다면 축·해상도·색상 겹침·오차막대·반복 평균 여부를 기록하고, 그림의 좌표 추출 불확실성을 포함한다. H01에서 이미 평균·보간된 값은 독립 원시 열전대 값으로 되돌릴 수 없다. 근거: https://doi.org/10.1111/jfpe.70101 . 재사용 권리 미확인 그림은 필요 최소한의 연구 검토로 두고 공개 배포 파일에는 포함하지 않는다.

### 6.2 미리 봉인하는 시험 분할

[제안] 데이터셋 하나에서 행을 무작위로 잘라 검증하지 않는다. 교정 A, 튜닝/모델 선택 B, 최종 봉인 C를 런·로트·형상 또는 출처 단위로 분리한다. C의 미래 제품 온도와 미생물 정답을 의사결정 코드에서 사용할 수 없도록 한다. 동일 문헌에서 적합된 D/z와 적합곡선의 비교는 재현 시험으로 표시한다.

| 시험 | 입력/고정 | 평가 정답과 실패 처리 |
|---|---|---|
| V0 수치 정확도 | T02 해석 문제, B01 무차원 조건, 합성 적산 | 해석/고정 참조값 및 시간·격자 수렴. 실패 시 실물 검증 전 차단 |
| V1 경계 재현 | D01의 설정 및 과거 경계(실제 입고 범위 확인 후) | 독립 설비 채널 온도. 실제 전력/유량 누락 시 유틸리티 예측은 미판정 |
| V2 제품 온도 | H01/H02 또는 D02의 형상·계측 경계·초기상태 | 봉인된 제품 위치별 온도. 동일 런 적합 곡선과 구분 |
| V3 이동 냉점 | 열장/물질 경로와 계측 배치 | 위치별 관측 가능 범위와 최소 치사량 후보. 전 영역의 이동 경로가 미계측이면 독립 전체 냉점 검증은 미판정 |
| V4 사멸 적산 | D02 또는 독립 기질별 동적 자료의 관측 온도 이력과 고정 계수 | 실측 온도에서 별도 계산 F, 독립 생존수; 각각의 오차를 분리 |
| V5 범위 이탈 | D03/H01/H04 등에서 관측 구조와 형상/접촉/포장 변화 | 제한된 센서로 전체 경로를 보장하거나 근거 없는 외삽을 하면 실패 |
| V6 권한·재현 | 상태 스냅샷, 데이터/모델 해시, 공학 시험 결과 | 재시작 결과 일치 및 공정 권한 상태 불변 |

각 시험의 출처는 해당 ID의 URL, 기술적 권한 경계는 https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 와 https://www.fda.gov/guide-inspections-low-acid-canned-food-22 이다. 시험은 아직 실행하지 않았다.

### 6.3 오차, 분모 및 불확실성

[제안] 독립 런 r, 위치 j, 시간 표본 i의 오차를 e_rji=T_pred−T_obs [K]로 둔다. 각 센서의 유효 시간 가중치 w_i [s]를 사용한 RMSE:

$$
RMSE_{rj}=\sqrt{\frac{\sum_{i\in I_{rj}}w_i e_{rji}^2}{\sum_{i\in I_{rj}}w_i}},
\quad
Bias_{rj}=\frac{\sum_i w_i e_{rji}}{\sum_i w_i},\quad
E^+_{rj}=\max_i(0,e_{rji}).
$$

I_rj는 유효 매칭 시간의 집합, 분모는 그 시간 가중치의 합. 0이면 미판정. 센서마다 별도 집계하고 런 단위 요약을 병기한다. 유효 시간 범위의 합/사전 정의한 평가 시간으로 커버리지를 정의하며 큰 결측을 보간해 합격시키지 않는다. 센서 지연·위치와 데이터 도착시간을 평가 대상에 포함한다.

같은 기준온도·z·시간 구간에 대해 두 이력을 각각 적산:

$$
d_F=F_{\rm pred}-F_{\rm obs}\quad[{\rm min}],
\qquad r_F=d_F/F_{\rm obs}\quad(F_{\rm obs}>0).
$$

F_obs는 독립 온도 관측으로 계산한 값이지 미생물 자체의 독립 측정값이 아니다. r_F 분모가 0 또는 계측상 무의미하면 정의하지 않는다. 실측 생존수와의 비교는 별도 L_obs=log10(N_0/N_f), 검출한계 이하 자료는 검열 관측으로 보존하며 0 CFU를 임의의 정확한 log값으로 치환하지 않는다.

일반 계측 불확실성 전파 방법: NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

선형화가 적합한 경우 동일 적산의 차이 d_F의 확장불확실성:

$$
U_{\rm diff}=k_c\sqrt{u_{\rm pred}^2+u_{\rm obs}^2-2\operatorname{Cov}(F_{\rm pred},F_{\rm obs})}.
$$

u_pred, u_obs [min] 표준불확실성, Cov [min²] 공분산, k_c 무차원 포함인자. 적산에서 온도 오차는 지수적으로 반영되므로 선형화의 적절성을 확인하고 필요시 상관된 불확실성 표본이나 구간을 직접 전파한다. 같은 교정 편향과 같은 D/z의 공통 불확실성을 독립으로 가정하지 않는다. 불확실성 크기는 시험 전에 근거를 정하고 실패 후 임의 확대하지 않는다. NIST 위 URL은 일반 불확실성 방법의 근거이지 FDA 식품 공학 시험의 수치 기준이 아니다.

[제안: 한쪽 방향 기각 계약]

$$
d_F>U_{\rm diff}\quad\Longrightarrow\quad
\mathrm{ENGINEERING\_TEST\_FAIL}.
$$

어느 중요 독립 런/센서에서라도 과대평가가 이 조건을 넘으면 그 용도에 모델을 채택하지 않는다. 다른 위치의 과소평가로 평균을 맞추지 않는다. 모든 중요 비교에서 통과했어도 온도·공간범위·독립성·정확도 요건 및 적격 전문가의 공정 검토는 남는다. U_diff가 너무 크거나 자료가 불완전하면 INSUFFICIENT_EVIDENCE로 남긴다. 구체적 허용 편차·신뢰수준·다중 비교 규칙·시험 최소 표본 수는 용도별 사전 계약으로 설정해야 하며 보편적인 수치는 not found. 이 규칙은 본 보고서의 공학적 설계 제안이다.

## 7. 채택 순서, 데이터 결함, 작업 완료 기준

[제안] P0: FDA/CFIA의 증거 분리 원칙을 manifest에 반영하고, FiPy와 합성 적산으로 수학 오라클을 먼저 구성한다. P1: D01, D02, D03을 입수하고 실제 파일의 라이선스와 실험/채널 계보를 확인한다. P2: H01/H02에서 허용되는 열전대 곡선을 확보하여 별도 런 예측을 수행한다. P3: ComBase와 bioinactivation 등을 이용하여 미생물 모델 비교를 수행하고, D02/D06의 원시 생존수에 대한 독립 조건 시험을 진행한다. P4: 미계측 영역과 물질경로를 실제로 입증할 자료가 있을 때만 이동 냉점의 공학적 검증을 추가한다. 이는 기술 우선순위이지 실제 식품의 운전·출하 방법이 아니다.

| 조사에서 발견한 결함/공백 | 상태 및 영향 |
|---|---|
| D01/02/06 직접 데이터 파일 접근 | 직접 열기 또는 다운로드 오류. 메타데이터까지만 확인; 원시 데이터의 무결성·행 수·런 조인 미확인 |
| D03 직접 워크북 | 등록 용량과 연구만 확인; 다운로드·시트 검사 미수행 |
| D04 | 권리 표기와 실제 접근 제약 공존; 신청 없이 확보 불가 |
| D05 | 전체 기록 수가 열사멸 수가 아님; 혼재된 실험·기질·중복 및 이용권 확인 필요 |
| D07 | 코드 공개와 오픈소스 허가가 다름; 라이선스 not found, MATLAB 의존 |
| H01–H04 | 논문 검색 인덱스 또는 초록 수준 확인, 실제 원시 파일·그림 디지타이즈 미수행. 평균·보간 및 공간 샘플 제한 |
| FDA 시드 PDF | 정확한 URL의 텍스트 열람 성공; 스크린샷은 캐시 오류 |
| T01–T03/B01 | 공식 문서·코드 목록·논문 확인; 실제 설치/실행/회귀, 버그 재현 미수행 |
| 독립 완전 공간온도/이동 냉점/물질경로/생존수/유틸리티가 동일 런에 있는 공개 패키지 | not found |
| 이동 냉점의 공식 봉인 공개 대회·식품 특화 참조해 | not found; 자연대류 수치해를 대체 실물 근거로 사용하지 않음 |
| 현장 제품별 독립 열물성, 균주별 D/z 공동 불확실성, 계측 위치·지연·교정 전체 자료 | not found |
| 실제 TAKT의 검증 오차, 신뢰구간, 냉점 추적 성공률, 실제 공정 승인 여부 | not found / 미실행 |
| 한국 및 기타 국가의 해당 제품별 승인·인허가 절차 | not found / 이번 시각의 범위 밖 |

이번 조사는 일반 웹 검색과 원 출처·저장소·공식 문서의 확인으로 수행했다. Deep Research는 사용하지 않았다. 데이터의 물리적 다운로드, 디지타이즈, 실험, 코드 실행 및 실제 생산 검증을 하지 않았다는 점을 명시한다. 직접 접근 제한이 있는 문헌은 검색 인덱스의 본문/초록/서지 범위에서만 보고했다. 이후 검증 완료를 주장하려면 manifest와 봉인 예측, 원본 관측, 오차·불확실성, 실패/미판정 사유가 함께 남아야 한다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 출처 (최종)

| 권고 | 무엇이 바뀌는가 | 원 출처 URL |
|---|---|---|
| R01 설비와 제품의 증거를 분리 | 레토르트 온도 CSV는 제품 내부 냉점 정답이 아니다 | https://doi.org/10.17632/drrk66bhk9.1 ; https://www.fda.gov/guide-inspections-low-acid-canned-food-22 |
| R02 온도–F–생존수를 별개 정답으로 연결 | 신규 D02/D06를 실제 입고 확인 후 검증 후보로 추가 | https://doi.org/10.34810/DATA2760 ; https://doi.org/10.1016/j.ijfoodmicro.2025.111516 ; https://doi.org/10.5281/zenodo.19353286 |
| R03 중심 센서만의 판정을 기각 | 미계측 표면과 위치 변화의 반례 추가 | https://doi.org/10.5061/dryad.rjdfn2z7c ; https://doi.org/10.1371/journal.pone.0230928 ; https://doi.org/10.1006/fstl.1996.0011 |
| R04 다점 열침투의 독립성을 관리 | H01/H02/H03을 교정·독립 예측으로 나누고 평균/보간을 표시 | https://doi.org/10.1111/jfpe.70101 ; https://doi.org/10.3746/pnf.2015.20.1.60 ; https://doi.org/10.1007/s10068-023-01247-8 |
| R05 범용 D/z 대신 기질·균주별 근거 | ComBase 및 별도 사멸 모델로 검증; 이용권·실험 단위 보존 | https://combase.ars.usda.gov/ ; https://combase.ars.usda.gov/Disclaimer.aspx ; https://doi.org/10.1016/j.ijfoodmicro.2005.08.014 ; https://CRAN.R-project.org/package=bioinactivation |
| R06 외부 수치 오라클 추가 | FiPy 해석 비교와 자연대류 기준 문제를 먼저 통과, 실제 식품 검증과 분리 | https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; https://doi.org/10.1002/fld.1650030305 |
| R07 재현성과 권리 기록 | FSK 형식 참조, 공개 소스와 오픈소스 라이선스의 구별 | https://github.com/SiLeBAT/FSK-Lab ; https://foodrisklabs.bfr.bund.de/rakip-web-model-repository-curation-and-publication-policy/ ; https://github.com/hyunseobsong/sindy4inactivation |
| R08 과대 F를 한쪽 방향으로 기각 | 봉인 관측과 불확실성 비교; 단위·분모·결측·시간/공간 범위를 사전 정의 | https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f ; https://www.nist.gov/pml/nist-technical-note-1297 ; https://inspection.canada.ca/en/food-safety-industry/packing-food/heat-penetration-studies |
| R09 이동 냉점 완전 검증은 미완료 | 희소 센서·열 지도·계산 경로를 실제 최소 치사량 경로로 주장 금지 | https://doi.org/10.1111/jfpe.70101 ; https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf |
| R10 실제 공정 권한 분리 | 모든 공학 시험을 통과해도 예정공정 설정·변경·이탈·출하 권한을 자동 부여하지 않음 | https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35 ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89 |
