---
id: X058-webgpt-data
question_id: X058
domain: game-design
source: webgpt-data
title: 게임 숙련의 실제 작업 전이
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #35 — 게임에서 높은 점수를 얻는 능력과 실제 공장 문제를 해결하는 능력이 같은지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X058 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X058 후속 연구 — 게임 숙련과 실제 문제 해결 전이를 구별하는 재사용 증거

- 조사 기준일: 2026-11-29 (한국 시간).
- 대상: TAKT 공장·물류 시뮬레이션 게임. 편집 가능한 판, 계약, 성장, NPC, 고장 주입, 설비·물류 의사결정.
- 범위: 공개 참가자 데이터, 평가 문항, 시나리오, 벤치마크, 오픈소스, 연구 재현 패키지 및 경진대회에 한정한다. 교육심리 일반론은 기존 총론에 맡기며, 여기서는 무엇을 얻어 무엇을 독립적으로 시험할 수 있는지 검토한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X058/webgpt.md (master의 읽은 본문 blob e1ef56399c740ce8c4ffdddbe54b183eb469235b). 총론의 출처 목록과 비교했다. 두 시드와 기존의 PISA 문항, Tennessee Eastman 데이터, Smith/Basak 등은 중복을 최소화하고 신규 자료를 우선한다.
- 방법: 일반 채팅의 웹 검색으로 연구기관의 데이터 카탈로그, 저자 저장소, 출판사·PubMed, 소프트웨어 README 및 변경 이력, 대회 주최 기관을 확인했다. 전수 체계적 문헌고찰이 아니다. 원자료 ZIP, CSV, XLSX, 실행 바이너리를 내려받아 해시 검증하거나 실험 코드를 실행한 것은 아니다. 일부 원문 직접 열기는 차단되었으므로 검색 색인에서 읽은 공식 문서의 내용을 사용한 경우 명시한다.
- 표기: **확립**은 정의, 자료의 존재 및 해당 연구가 실제 보고한 결과에 한정한다. **조건부**는 연구 모집단과 과업 범위의 관측 결과이다. **권고**는 TAKT를 위한 신규 설계·가정이다. **논쟁/미확정**은 다른 분야로의 일반화가 입증되지 않은 경우이다. **not found**는 이번 접근 범위에서 찾지 못하거나 검증할 수 없음을 뜻한다.
- 라이선스 원칙: 공개 열람, 공개 다운로드, 오픈소스, 재배포 가능한 데이터는 서로 다르다. 데이터·문항·코드·실행 환경·제3자 콘텐츠의 권리를 별도로 기록한다. CC BY/CC BY-SA/GPL/CeCILL 등의 실제 적용 범위는 배포할 특정 버전의 원문을 확인해야 한다. 이번 보고서의 활용 제안은 재배포 권한을 부여하지 않는다.

## 0. 이 시각에서 바뀌는 결론

**TAKT의 사람 대상 학습 전이는 아직 not found.** 공개 고장 데이터에서 AMS나 사람의 진단 결과를 채점할 수 있다는 것과, 게임 훈련 때문에 사람의 새로운 과제 해결 능력이 향상됐다는 것은 서로 다른 주장이다. 전자의 데이터만 아무리 많이 확보해도 후자의 인과효과를 추정할 수 없다.

신규 자료에서 가장 가치 있는 조합은 다음과 같다.

| 우선순위 | 재사용 자산 | 실제로 입증할 수 있는 범위 | 출처 |
|---|---|---|---|
| P0 | Physics Data Playground | 게임 내 성공·보상과 독립 근/원거리 문항을 따로 분석하는 데이터·문항 구조 | https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html |
| P0 | CISC LiveLab 3 | 공정 운영자의 알람·정보·조작·안전과 인지부하 비교 설계 | https://doi.org/10.1016/j.dib.2024.110170 ; https://zenodo.org/records/10695810 |
| P0 | Zhang 등 OSF 패키지 | 동일 시간의 능동 비교, 사전검사, 블라인드 독립 과제와 학습곡선 재분석 방법 | https://osf.io/4xe59/ ; https://doi.org/10.1038/s42003-021-02652-7 |
| P0 | NASA ADAPT/DXC | 훈련용과 대회용 시나리오 분리, 관찰·정답·채점기 설계 | https://data.nasa.gov/dataset/adapt-dataset ; https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data |
| P1 | OpenMATB, jsPsych | 게임 외부 평가 실행기, 시간표·입력·상태 로그 및 버전 고정 | https://github.com/juliencegarra/OpenMATB ; https://github.com/jspsych/jsPsych |
| P1 | DAMADICS, Beer Game, CVRPLIB | 도메인 기반의 새로운 사례와 단순 참조 정책·정답 검증 | https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics ; https://github.com/OptMLGroup/DeepBeerInventory-RL ; https://galgos.inf.puc-rio.br/cvrplib/ |
| P1 | Sala 등의 보충 파일, metafor | 원거리 전이의 부정적 근거 및 민감도 분석 재현 방법 | https://supp.apa.org/psycarticles/supplemental/bul0000139/bul0000139_supp.html ; https://github.com/wviechtb/metafor |

이 표에서 P0/P1은 TAKT 연구 우선순위이며 출판 연구의 품질 등급이 아니다. 사람의 훈련 비교 데이터, 독립 채점 데이터, 운영 시뮬레이터 데이터라는 세 종류의 증거를 합치되 서로 대체하지 않는다.

## 1. 공개 사람 데이터: 전이 시험을 직접 설계하는 자산

### H01. Florida State University — Physics Data Playground (최우선)

- 제작·지원: Val Shute, Russell Almond 연구팀, IES R305A170376; 2023 연구 사이트. 학술 논문의 단일 표가 아니라 연구 도구, 문항, 데이터 및 분석의 공개 묶음이다. 출처: https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html .
- 획득: 사이트에서 Instruments의 Pre/Post Form A·B, 지원 타이밍 및 지원 효과 프로토콜, 코드북, 데이터, 분석 페이지를 각각 확인한다.
  - 지원 타이밍: https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/BAdata.html
  - CSV 직접 경로(저자 코드에 명시): https://pluto.coe.fsu.edu/PhysicsDataPlayground/Data/BAdata.csv
  - R 변수형 메타데이터: https://pluto.coe.fsu.edu/PhysicsDataPlayground/Data/BAMetadata.R
  - 지원 효과 자료: https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/EfficacyData.html
  - 전체 CSV 경로: https://pluto.coe.fsu.edu/PhysicsDataPlayground/Data/PPIESFall2022Full.csv
  - R 메타데이터: https://pluto.coe.fsu.edu/PhysicsDataPlayground/Data/AllMetadata.R
  - 분석: https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/EfficacyAnalysis.html
- 라이선스: 연구 사이트가 연결 논문을 제외한 사이트·문항·데이터에 CC BY-SA 4.0을 명시한다. 별도로 내려받는 게임 실행 파일의 라이선스: not found. 원본 자료를 복제·변경 배포할 때 별도 논문 저작권과 SA 조건을 확인한다.
- 규모: 타이밍 자료의 전체 행 수·다운로드 바이트: not found. 지원 효과 분석의 POT 혼합모형 출력은 관측 242개, 학급 19개로 표시된다(전체 자료의 고유 참가자 수와 동일하다고 간주하지 않는다). 출처: 위 EfficacyAnalysis 페이지.
- 알려진 결함/제한: 타이밍 자료 코드북상 게임 데이터가 없는 학생 3명, IMI 설문 미응답 3명, 동의·사전/사후 누락에 따른 제외 규칙이 존재한다. 원자료의 모든 누락·코딩 오류와 바이트 크기는 이번에 검사하지 못했다. 조건별 ECT/POT 처치 및 시험 요일이 다르므로 서로 섞으면 안 된다. 출처: 위 BAdata, EfficacyData, EfficacyAnalysis.

| 공개 변수 또는 자료 | 의미 | TAKT 매핑 |
|---|---|---|
| UID, Condition, CounterBalance, Pre_Form, Post_Form | 참가자, 처치, 동형 문항 순서 | 참가자와 훈련 팔, 평가판 순서 |
| Gaming, Physics | 게임 경험·물리 사전 배경 | 조작 경험과 공정/물류 사전 숙련 분리 |
| Pre_Near, Post_Near, Pre_Far, Post_Far | 근거리/원거리 독립 시험 점수 | 같은 원리의 신규 설비 vs 새로운 표현의 독립 고장 |
| Gain_Near, Gain_Far | 시험 변화량 | 판 점수와 다른 전이 변화 |
| n_gold, n_silver, n_unsolved, coin_score | 게임 진행 및 보상 성과 | XP, 계약 완료, 해금, 미해결 |
| n_hints, n_game_tools, n_unique_level_attempts, level_duration_trim_sum_min | 지원·도구 사용·시도·시간 | NPC 힌트, 검사 수, 재시도, 유효 학습시간 |
| Pre_Missing, Post_Missing, Game_Missing | 누락 표시 | 완전 사례와 ITT를 구분 |
| Form A/B, ECT/POT | 문항·검사 양식, 물리 개념별 구분 | 동형 세트, 개념/도메인별 분리 |

변수명 근거: https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/BAdata.html ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/EfficacyData.html .

**재현 가능한 분석 제안:** 먼저 동일 UID로 두 시험과 게임 요약을 결합한다. 게임의 동전 또는 배지 점수를 독립 원거리 전이와 혼동하지 않도록, 사전 점수와 조건을 통제한 후 관계를 분석한다. 게임에서 얻은 금메달 수와 원거리 시험 사이에 상관이 있어도 훈련의 인과 효과라는 결론은 내릴 수 없다. 예를 들어 저자 사이트에 공개된 지원 효과 POT 모형의 고정효과 추정치는 인지 지원 약 0.055점, 정서 지원 약 -0.126점이며 해당 모형의 표준화 값은 각각 약 0.027, -0.061이다. 이는 특정 지원 조건의 결과이지 게임 대 전통교육의 효과가 아니다. 출처: https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/EfficacyAnalysis.html .

**판정:** 문항 설계, 처리 로그의 공통화, 배지와 학습 측정 분리에 직접 유용하다. 학생의 기초 물리 게임이며 산업 고장 대응이나 안전한 정비 능력의 효과크기를 제공하지 않는다. 게임군 대 동일 시간 전통교육군의 자료와 지연된 실제 산업 전이 자료: not found. 데이터 직접 다운로드/재현 실행: 미실시.

### H02. CISC LiveLab 3 — Human-in-the-Loop Decision Support in Process Control Rooms

Amazu, Mietkiewicz, Abbas, Briwa, Perez, Baldissone, Demichela, Fissore, Madsen & Leva (2024), Data in Brief 53, 110170. 출처: https://doi.org/10.1016/j.dib.2024.110170 ; https://pubmed.ncbi.nlm.nih.gov/38439990/ .

- 획득: Zenodo v1.0.0 https://zenodo.org/records/10569182 및 v1.1.0 https://zenodo.org/records/10695810 ; 소스/데이터 저장소 https://github.com/CISC-LIVE-LAB-3/dataset ; v1.1.0 고정 https://github.com/CISC-LIVE-LAB-3/dataset/tree/v1.1.0 .
- 규모: 92명, 4개 집단, 참가자당 3개 시나리오, 각 15–18분. 데이터 논문은 CSV/MAT/XLSX와 표, 행동·인지·성과 자료를 설명한다. v1.0.0 ZIP은 186.2 kB, v1.1.0 ZIP은 1.3 MB로 카탈로그에 표시된다. v1.1.0 파일 해시 MD5 9913f36359d02469e053145a29e7acac은 Zenodo 표기이며 직접 계산한 값이 아니다. 명목상 92×3=276 참가자-시나리오 조합이 가능하지만 완전 기록 276개를 확인한 것은 아니다. 출처: https://zenodo.org/records/10695810 ; https://zenodo.org/records/10569182 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10909620/ .
- 라이선스: GitHub 저장소 표기는 MIT. Zenodo 패키지의 개별 라이선스 문자열과 원시 생체자료·장비 파일의 별도 제약: not found. MIT 표시만으로 개인정보·동의 범위를 확대할 수 없다.
- 내용: 포름알데히드 생산 모의 제어실에서 알람 우선순위, 종이/화면 절차, AI 절차 안내에 따른 사람의 성과·안전·인지 상태를 관측했다. 감시→알람 처리→복구 계획→개입을 구별한다. NASA-TLX, SART, SPAM, 시선, EEG 등과 실험 전 교육/경험 정보가 기술되어 있다. 출처: https://github.com/CISC-LIVE-LAB-3/dataset ; https://doi.org/10.1016/j.dib.2024.110170 .
- 알려진 결함: 데이터 논문의 Limitations에 1–20번 참가자의 시선 기록이 없고 설문 일부가 불완전하다고 기재되어 있다. AI 집단은 상황인식 질문 시점이 특정 조치 직후로 다른 조건과 다르다. 첫 두 시나리오에서 통신 요인은 제외되었다. 연구진의 설명상 Min-Max 정규화가 사용됐다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10909620/ ; https://zenodo.org/records/10569182 . 이질적인 질문 시점과 누락을 무시해 집단 평균을 합치지 않는다.
- 재현 가능 범위: 사전 숙련·도구 조건별 알람 인지, 절차 검색, 개입, 정상화와 위험을 분리한 분석의 골격. 자료에 포함된 교육 평가와 자가 평가의 불일치 검토. 원 논문의 전체 생체자료를 ZIP 하나에서 얻을 수 있는지는 not found. 원래 시뮬레이터 실행 코드와 모든 산업 시나리오의 재사용 라이선스: not found.
- 전이 한계: 이 연구의 직접 목적은 제어실에서의 의사결정 지원 차이이며, 게임 대 전통 훈련의 동시간 사전/사후/지연 전이 RCT가 아니다. 실제 공장 생산 손실 개선 또는 고장 원인 판정의 산업 전이를 직접 입증하지 않는다.

**TAKT 권고:** 이 자료의 업무 순서를 AMS 결과가 플레이어에게 노출되는 과정과 대응시킨다. 제어실의 역할, 접근 가능한 SOP, 승인 및 안전 제약을 고정하고 알람·AI 추천을 제공하는 시험과 숨긴 시험을 별도 팔로 둔다. 게임의 NPC가 알려준 답을 선택한 결과는 도구 지원 성능으로, 스스로 원인을 식별한 결과는 별도 수행 성능으로 기록한다. 근거: https://doi.org/10.1016/j.dib.2024.110170 .

### H03. Zhang 등 — 새 과제를 배우는 능력과 블라인드 시험의 재현 패키지

Zhang, Chopin, Shibata, Lu, Jaeggi, Buschkuehl, Green & Bavelier (2021), Communications Biology 4, 1154, Action video game play facilitates “learning to learn”. 출처: https://doi.org/10.1038/s42003-021-02652-7 ; https://www.nature.com/articles/s42003-021-02652-7 .

- 획득: https://osf.io/4xe59/ (자료 및 분석 코드; 페이지 공개 확인), https://osf.io/629yx (사전등록). 논문에 분석 환경으로 Matlab R2017a, SPSS 12.0, Stan 및 Python 인터페이스 등이 명시되어 있다.
- 라이선스와 크기: OSF 프로젝트 페이지에 CC BY 4.0, 12.1 MB 표시를 직접 확인했다. 개별 파일별 제3자 권리·실제 게임 콘텐츠 배포권은 별개다. 원 게임 프로그램 자체의 오픈소스 라이선스: not found.
- 규모/설계: 최초 실험 완료 25명(게임군 14, 대조군 11), 사전등록 반복 연구 완료 52명(27, 25). 두 군은 각각 45시간 게임 훈련을 받았다. 독립 인지 과제의 학습 속도를 평가하며 반복 연구에서 평가자 눈가림과 기대 측정을 사용했다. 출처: 위 Nature 원문 및 OSF.
- 결과(조건부): 특정 지각 및 작업기억 신규 과제의 학습속도 개선을 보고한다. 산업 고장 처리 능력이나 게임 외 공장 작업의 안전성을 측정하지 않았다.
- 실제 결함/제한: 최초 실험은 33명 배정 후 25명 완료, 불순응·멀미·장비 문제 등의 제외가 있다. 한 지각 학습 세션은 직전 세션 값을 복제하여 보간했다. 반복 연구에서 모집 중 설문 버전 변경 및 실험자 오류가 보고되었고, 한 참가자의 기술적 결측으로 특정 분석에서 제외했다. 수정 공지 https://doi.org/10.1038/s42003-021-02913-5 를 함께 확인할 것. 출처: https://www.nature.com/articles/s42003-021-02652-7 .
- 활용: 동시간 비교, 사전 기대와 숙련도, 게임과 다른 시험 UI, 측정자 눈가림, 새로운 과제를 푸는 최초 성과와 개선 속도의 분리. 훈련군과 비교군 모두 게임이라는 점에 유의한다. 동일 시간 전통교육 대비 산업 효과 및 지연 유지 데이터는 이 패키지에서 확인하지 못했다.

**추가 대조:** Lee, Boot, Basak 등 (2012), Acta Psychologica 139(1), 146–158, https://doi.org/10.1016/j.actpsy.2011.11.003 ; https://pubmed.ncbi.nlm.nih.gov/22133724/ . Space Fortress 30시간 훈련에서 특정 하위기술을 강조한 훈련이 게임 숙련을 특히 초기 저성과자에게 높였고, 7개월 후에도 게임 성과 이점이 유지됐으나 미훈련 과제 전이는 확인하지 못했다. 이 연구의 원자료·실행 패키지·재배포 라이선스·파일 크기: not found. 초록에서 확인된 부정 사례로만 사용한다. 두 연구가 서로 다른 게임, 대조군 및 전이 과제를 사용했다는 점 때문에 숫자를 합쳐 TAKT 효과를 추정하지 않는다.

### H04. ICPSR — Gameplay Telemetry for a Block-based Programming Game

- 자료 ID 195666 V1, 2024 공개 연구 레코드. 저자명과 관련 학술지 확정: not found. 출처: https://doi.org/10.3886/E195666V1 ; https://www.icpsr.umich.edu/sites/icpsr/view/studies/195666/versions/V1 .
- 획득: ICPSR 연구 페이지에서 데이터와 문서 다운로드. 라이선스 CC BY 4.0. 원 게임 codeSpark Academy의 실행 코드나 라이선스는 이 레코드에서 not found.
- 규모: 2021년 자료로 초등 1학년 37명, 3학년 36명(합계 73명), 6주간 수업과 게임 연계, 전후에 외부 계산적 사고 검사 TechCheck. 파일 바이트 및 실제 완료 표본: not found.
- 포함: 원시 텔레메트리, 레벨별 계산적 사고 요소 평가, 레벨 해답, 배경 정보, 사전/사후 및 검사 문항 평가. 출처: 위 데이터 레코드.
- 알려진 한계: 수업 외 플레이도 권장되었으므로 총 학습 시간을 모든 참가자에게 동일하게 맞춘 시험으로 볼 수 없다. 모집은 한 학교의 어린이 표본이다. 독립 무작위 전통교육군과 산업 지연 전이: not found. 원자료 내부 결측 검사는 미실시.
- TAKT 권고: 각 판에 학습목표 태그를 부여하고 실제 행동에서 목표 능력이 드러나는지 외부 시험과 결합해 검증한다. 레벨 정답·태그는 독립 시험에서 누출되지 않게 보관한다. 어린이 CT 효과를 산업 진단으로 전용하지 않는다.

### H05. OECD PIAAC 성인 문제 해결 로그

기존 총론은 PISA의 공개 문항을 소개했다. 여기서는 새로 성인 자료와 행동 시계열을 확보 대상으로 삼는다.

- OECD PIAAC 1st Cycle 공개 로그: https://www.oecd.org/en/data/datasets/piaac-1st-cycle-database.html ; GESIS https://www.gesis.org/en/data-on-adult-education/daten/piaac-daten-zyklus-1/piaac-international/international-piaac-log-files ; 영구 식별자 https://doi.org/10.4232/1.12569 .
- 획득: GESIS 공개 이용 파일과 공개 문항 문서, 분석 도구 LogDataAnalyzer. 원시 XML의 행위와 시각을 SEQID를 통해 해당 공개 응답·배경 자료와 결합할 수 있다. 전체 문항의 상세 문서는 별도 신청과 비밀유지 약정이 필요하다.
- 규모: OECD는 2012년 17개국/지역(한국 포함)의 로그 제공을 설명한다. 총 참가자·로그 바이트와 LogDataAnalyzer의 코드 라이선스: not found. 전체 파일 이용·재배포 조건은 GESIS 해당 버전에서 확인해야 하며 이번에 명시적 자유 재배포 라이선스를 확인하지 못했다.
- 알려진 결함: GESIS에 따르면 개인정보 보호를 위해 자유기입 텍스트의 중요 정보는 X로 치환하여 길이를 남긴다. 따라서 입력 내용의 의미를 완전히 복원할 수 없다. 시험의 전체 문항 접근 제한도 있다. 출처: 위 OECD와 GESIS.
- 활용: 정보 접근 순서, 시각, 응답, 반복 탐색과 사전 숙련에 따른 전략을 성인 표본에서 연구할 구조를 얻는다. PIAAC는 훈련 게임 RCT가 아니므로 인과효과와 실제 공장 수행을 입증하지 못한다.

참고로 PISA 문항과 별도로 기존 총론에 없었던 CBA 로그 자체의 다운로드 위치는 https://www.oecd.org/en/data/datasets/pisa-2012-cba-database.html 이며 공개 문제 해결 로그 압축 파일 표기 용량 83 MB이다. 공식 분석 문서 https://www.oecd.org/en/about/programmes/pisa/how-to-prepare-and-analyse-the-pisa-database.html 는 공개되지 않은 로그 접근이 제한된다고 설명한다. 데이터별 재배포 허용 범위·모든 원문 문항의 공개 여부: not found. PISA를 성인 직무 평가 기준으로 쓰지 않는다.

## 2. 메타분석의 재현 가능성 및 조절효과

두 지정 시드의 DOI/PMID를 재검증했다. PubMed 직접 열기는 CAPTCHA, APA DOI 직접 열기는 robots 제한이 있어 공식 검색 색인과 대학 연구 포털을 대조했다. 본 절은 총론의 문헌 요약을 반복하지 않고 데이터·재현성 관점의 경계를 제시한다.

| 자료(저자, 연도, 학술지) | 규모/결과(원문 보고값) | 획득 및 라이선스 | 가능한 검증 및 결손 |
|---|---|---|---|
| Doozandeh & Hedayati, 2022, IISE Transactions on Occupational Ergonomics and Human Factors 10(3), 117–134 | 25개 보고서, 57개 실험, 사람 1,481명. 높은 사전 숙련 또는 전자 계통에서 충실도 증가의 이점; 낮은 숙련에서 중간 충실도의 이점 보고 | https://pubmed.ncbi.nlm.nih.gov/35815520/ ; https://doi.org/10.1080/24725838.2022.2099483 ; 저자본 https://doozandeh.github.io/doozandeh/files/docs/Doozandeh_2022_01.pdf . 출판사 Supplemental 탭 https://www.tandfonline.com/doi/abs/10.1080/24725838.2022.2099483 존재 확인; 개별 정량 파일은 접근 실패 | 조절효과 방향과 포함 연구를 추적할 수 있음. 효과크기별 원데이터, 분석 코드, 자유 데이터 라이선스, 바이트: not found. 질적 저/중/고 분류이므로 TAKT의 그래픽 충실도 %로 변환 금지 |
| Wouters, van Nimwegen, van Oostendorp & van der Spek, 2013, Journal of Educational Psychology 105(2), 249–265 | 학습 k=77, N=5,547, d=0.29; 유지 d=0.36; 동기 k=31, N=2,216, d=0.26(유의하지 않음). 다회·보충교육 등 조절 결과 | https://doi.org/10.1037/a0031311 ; 대학 포털 https://research-portal.uu.nl/en/publications/a-meta-analysis-of-the-cognitive-and-motivational-effects-of-seri/ 에 출판본 187 KB, Taverne 표시 | 논문과 포함 연구를 추적. 187 KB는 논문 크기이지 데이터 규모가 아니다. 원자료 CSV·참가자별 관측·실행 코드·데이터 라이선스: not found. 유지 효과를 실제 공장 원거리 전이로 해석 불가 |
| Sala, Tatlidil & Gobet, 2018, Psychological Bulletin 144(2), 111–139 | 세 메타분석 k=310, 315, 359; 전반적으로 작거나 0에 가까운 효과, 광범위한 인지 향상의 인과 증거 없음 보고 | 논문 https://doi.org/10.1037/bul0000139 ; 대학 저자본 https://livrepository.liverpool.ac.uk/3030312/ ; 신규 확인한 보충 패키지 https://supp.apa.org/psycarticles/supplemental/bul0000139/bul0000139_supp.html | RVE_analyses.docx, Additional-Sensitivity-Analyses.docx, Tables_SE.xlsx 목록 확인. 실제 워크북 열·행·효과 재현 및 바이트: not found. APA 페이지는 저자 및 APA 허락 없이 재사용하지 말라고 명시; 오픈데이터로 재배포 금지 |

세 번째 연구의 논문 자체는 총론에서 이미 인용했지만, APA 보충 파일의 정확한 위치·권리와 파일 종류를 새로 확인했으므로 포함했다. 보충 파일은 직접 열어 수치를 재계산하지 못했다. Doozandeh의 조절효과는 전자/기계 계통의 분류와 사전 숙련의 범주에 의존한다. 특히 경험이 많은 참가자의 과제와 새로운 기술을 배우는 초보자 과제가 다를 가능성을 제거할 수 없으므로 우리 게임의 정책은 재시험 대상이다.

**재분석할 때 필요한 최소 공개 행:** study_id, sample_id, effect_id, outcome_distance, outcome_time, arm_type, training_minutes, prior_skill_definition, fidelity_definition, system_type, n_G, n_C, mean_pre_G/C, sd_pre_G/C, mean_post_G/C, sd_post_G/C, pre_post_r, direction, effect, sampling_variance, source_url, extraction_page, license. 개인 원자료가 없으면 출판된 집계 수준이라고 표시하고 같은 표본에서 여러 효과가 나온 것을 독립 표본으로 간주하지 않는다.

분석 도구: Wolfgang Viechtbauer (2010), Journal of Statistical Software 36(3), https://doi.org/10.18637/jss.v036.i03 . R 패키지 metafor: https://github.com/wviechtb/metafor ; https://github.com/wviechtb/metafor/blob/master/DESCRIPTION . GPL (>=2), R 기반으로 효과크기, 임의효과, 조절회귀, 다수준 모형 기능을 제공한다. 패키지 소스 크기·현재 CRAN 설치 파일 크기: not found. 특정 버전으로 고정하여 설치하고 분석 환경 lockfile을 만든다. 이 패키지 자체에 TAKT 또는 두 시드의 전체 원자료가 들어 있다는 증거: not found.

프로젝트용 메타분석 모형(실행하지 않음):

$$
g_e=\beta_0+\beta_1 F_e+\beta_2 S_e+\beta_3 F_e S_e+\beta_4 T_e+u_{\mathrm{study}(e)}+\epsilon_e.
$$

여기서 e는 효과크기 행, g_e는 무차원 표준화 효과크기, F는 충실도(순서형이라도 범주별 대비로 분석 가능), S는 사전 숙련, T는 계통 유형, u는 연구 수준 임의효과, epsilon은 표본오차 및 잔차를 나타낸다. 같은 연구의 여러 결과의 공분산을 추정하거나 연구 단위 강건 분산과 민감도 분석을 사용한다. 정의 불일치나 상호작용의 표본이 너무 적으면 해당 계수는 not found로 두고 과장하지 않는다. 모형 근거: https://doi.org/10.18637/jss.v036.i03 ; 조절 변수 근거 https://doi.org/10.1080/24725838.2022.2099483 . 직접 재메타분석을 수행한 결과는 아니다.

## 3. 고장 벤치마크와 경진대회 — 사람의 시험판을 만들기 위한 외부 기준

### B01. NASA ADAPT (Advanced Diagnostics and Prognostics Testbed)

- 제공자: NASA Ames, 프로젝트 책임 Scott Poll, 카탈로그 발행 2010-09-22. https://data.nasa.gov/dataset/adapt-dataset .
- 획득: dataset_text.zip, dataset_matlab.zip, AdaptHTMLdiagrams.zip, Experiment_Log.xls 및 모델 문서. 각각의 링크는 NASA Open Data Portal의 Data and Resources에서 선택한다. 라이선스: 공개 카탈로그의 접근 수준 public 확인; 데이터 전체 재배포 라이선스 not found. 총 실험 수·ZIP 바이트: not found.
- 규모: 전기 계통 테스트베드의 센서 128개, 2 Hz, 보통 약 5분 실험. 명목상 5×60×2=600 관측 시점/실험이지만 실제 행 수가 반드시 600개라는 뜻은 아니다. 센서로 전압·전류·온도·스위치 위치 등을 측정한다. 출처: 위 NASA 카탈로그.
- 고장: 실제 연결 해제와 소프트웨어 명령 차단·신호 변조 등을 구별한 실험. 로그는 정상과 고장 실험을 포함한다. 실제/소프트웨어 고장 범주가 서로 같다고 가정하지 않는다.
- 알려진 한계: 카탈로그가 HTML 도식의 능동 콘텐츠는 Internet Explorer에 최적이라고 설명한다. 오래된 UI를 안전하게 격리하고 도식은 현대 도구로 재작성할 수 있는 권리를 확인한다. 현재 ZIP 무결성, 타임스탬프 중복 및 센서 누락의 전수 검사는 미실시.
- 검증 가능: 고장 발생 시점과 사람에게 표시되는 센서 추세, 원인 후보, 진단 지연·오경보·원인 식별 평가. 외부 시계열을 사용하여 TAKT 내부 인과 그래프와 다른 패턴을 시험한다.
- 불가능: 원래 로그에 기록되지 않은 참가자의 조작이 이후 물리 상태를 어떻게 바꿨을지 정답으로 계산하는 것. 항공기 전기 계통에서 공장 정비의 비용·법규를 직접 추정하는 것. 사람의 훈련 비교 자료: not found.

### B02. DXC'09/DXC'10 — 훈련 샘플과 대회 시험 데이터의 분리

Kurtoglu, Narasimhan, Poll, Garcia, Kuhn, de Kleer, van Gemund & Feldman (2009), Twentieth International Workshop on Principles of Diagnosis, 383–396. https://ntrs.nasa.gov/citations/20100024257 ; https://research.tudelft.nl/en/publications/first-international-diagnosis-competition-dxc09/ .

- DXC'09 설명: https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 ; 샘플 https://data.nasa.gov/dataset/dxc09-industrial-track-sample-data . 12개 알고리즘, 3개 트랙, 주최 측이 샘플과 다른 확장 시나리오로 공통 평가를 수행했다.
- DXC'10 설명: https://catalog.data.gov/dataset/second-international-diagnostic-competition-dxc10 ; 대회 데이터 https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data . 두 진단 문제에 일곱 알고리즘이 참가했다고 공식 설명한다.
- 획득: ADAPT-Lite 및 ADAPT 정상·고장 샘플 ZIP, TXT/MAT/SCN 형식. 2010 대회 자료는 DPI, DPII 및 2011-04-01 개정 DPI ZIP을 제공한다. 각 자료의 바이트 및 전체 시나리오 수: not found. DXC'10 카탈로그가 License not specified로 명시한다. 2009 논문의 NTRS Public Use Permitted 표시와 데이터·프레임워크 권리는 별개다. 프레임워크 전체 설치 가능한 소스의 현재 라이선스 및 실행 성공: not found.
- 알려진 한계: 2010 DPI에 개정판이 존재한다. 개정 이유와 영향의 전수 확인은 못했다. 구판과 개정판의 채점 정답을 혼합하지 않고 배포 파일명·날짜를 함께 기록한다. 대회 평가용 자료도 지금 공개되었으므로 그것을 가져와 신규 사람 시험의 비밀 정답 세트라고 주장하면 안 된다.

**TAKT에 채택할 설계(권고):** 참가자에게 제공하는 문서와 관측 데이터를 public sample로, 실제 채점 시나리오와 원인·채점표를 sealed test로 분리한다. SCN에서 고장·상태 이벤트를 시간순 관리하는 형태를 참고한다. 오류를 보고할 때 어느 버전, 어느 시나리오, 어느 채점기인지 고정한다. 경진대회 점수는 기계 진단 성능이지 사람의 전이 효과가 아니다. 출처: https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 ; https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data .

### B03. DAMADICS — 실제 공장 밸브/액추에이터 자료와 모형을 함께 확보

Bartys, Patton, Syfert, de las Heras & Quevedo (2006), Control Engineering Practice 14(6), 577–596, Introduction to the DAMADICS actuator fault diagnosis benchmark study. https://doi.org/10.1016/j.conengprac.2005.06.015 . 기관 배포 페이지 https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics .

| 배포 자료 | 공식 페이지 표시 규모 | 쓰임 |
|---|---:|---|
| Benchmark definition ZIP | 515.98 kB | 시험 절차와 인위적 고장 기록 |
| DABLib v1.22 (2002-04-26) | 838.98 kB, Simulink 예제 4개 포함 | 밸브 및 액추에이터 모의 모델 |
| 실제 공장 데이터 4개 ZIP | 22.53, 23.77, 20.55, 16.49 MB(표기값 합계 83.34 MB) | 실제 운전 추세 |
| Data file description | 1.41 MB | 변수와 열 대응 |
| 공정/밸브 명세 | 631.61, 135.68 kB | 설비 관계 및 관측 해석 |

자료는 폴란드 Lublin Sugar Factory의 2001-10-27~11-23 일 단위 텍스트로, 정상·자연 고장·인위적 고장 상태를 포함하고 첫 열은 자정 이후 초 단위 시간이다. 출처(모든 표 수치 포함): https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics .

라이선스: 대학 페이지에서 명시적 자유 이용·재배포 라이선스 not found. Simulink 의존성과 2002 라이브러리의 최신 버전 호환 여부·실행 확인: not found. 제3자 전처리 부분집합 https://github.com/ginnaRenz/damadics-subset 은 학술 재현 목적만을 명시하고 원 권리자의 권리를 유보한다. 기관 원본을 우선하고 부분집합을 완전한 원자료로 대체하지 않는다.

알려진 한계 및 시험 통제: 자연 고장은 인위적 고장과 달리 완전히 통제된 정답을 가진다고 가정할 수 없다. 인위적 고장 기록과 독립적으로 매칭하고, 날짜/고장 에피소드 단위로 훈련·시험을 분리한다. 같은 날짜의 겹치는 시간창을 무작위로 양쪽에 넣으면 시험 독립성이 무너진다(본 보고서의 방지 권고). 데이터 자체로 플레이어 조치의 인과효과 또는 반도체 12공정의 물리 상수를 검증할 수 없다. 참가자·훈련군 및 행동정책 자료: not found.

## 4. 물류 시험과 비교 정책에 재사용할 자료

### B04. Beer Distribution Game — 사람 실험 자료와 정책 벤치마크를 분리

사람 연구: Turner 등의 장기 Beer Game 자료를 활용한 Systems (2020) 8(4), 37, Results of Beer Game Trials Played by Natural Resource Managers Versus Students: Does Age Influence Ordering Decisions? https://doi.org/10.3390/systems8040037 ; https://www.mdpi.com/2079-8954/8/4/37 .

- 규모: 64개 팀의 원 기록, 모델과 기록 비교 후 20개 팀 제외하여 44개 팀 분석. 35주 주문·재고 기록. 경험 있는 관리자와 주로 학생인 집단 사이 팀 총비용의 유의한 차이를 발견하지 못했다. 출처: 위 논문.
- 알려진 결함: 수기 플레이·엑셀 전사 오류, 팀별 기록의 불일치 및 사후 제외. 저자들이 이를 명시했다. 이는 숙련 효과가 없다는 보편 결론이 아니라 해당 과제와 표본의 제한이다.
- 원본 참가자별 주문 XLS 및 재배포 라이선스: not found. 논문의 공개 방정식과 결과표를 이용할 수 있으나 자료가 공개 원본이라고 간주하지 않는다.
- 공개 수업 자료: https://beergame.org/materials/ 에 강의 소개, 지연 칸, 수요 카드, 주문·재고 엑셀과 복기 자료가 있다. 파일 총 용량, 자유 재배포 라이선스: not found. 같은 규칙으로 실제 종이/워크시트 비교 과제를 재구성하기 위한 참조다.

정책 코드: Oroojlooyjadid, Nazari, Snyder & Takáč, A Deep Q-Network for the Beer Game: Deep Reinforcement Learning for Inventory Optimization, Manufacturing & Service Operations Management, DOI https://doi.org/10.1287/msom.2020.0939 (DOI 온라인 연도 2020; 최종 권호 연도는 이번 확인 범위에서 not found). https://github.com/OptMLGroup/DeepBeerInventory-RL .

- 획득: git clone https://github.com/OptMLGroup/DeepBeerInventory-RL.git ; data.zip 해제, createDemand.py, main.py, clBeergame.py, config.py, BGAgent.py, SRDQN.py. BSD-3-Clause 저장소 표기. 외부 데이터의 개별 이용 조건 및 패키지 바이트: not found.
- 규모: 4개 공급망 역할, 저장소는 4종 정책 유형의 256가지 조합 중 논문에서 23개 사례를 사용했다고 명시. 수요 생성기와 문헌 사례·바스켓·예측 데이터가 들어 있다.
- 알려진 결함: README는 Python 2.7/3.4–3.7 환경 및 TensorFlow 2 이상 비호환을 명시한다. 재현은 폐기 버전의 라이브러리를 격리하거나 수식만 검증된 새 코드로 이식한다. 학습된 정책과 생성 수요는 인간 훈련 성과 데이터가 아니다.
- 활용: NPC/상류 정책을 base-stock, Sterman형, 무작위, RL 등의 동결된 기준으로 비교하고 수요·리드타임·초기 재고를 바꿔 신규 문제를 생성한다. 기존 연구가 시험한 특정 4단 공급망에서 실제 다부품 자동차 조립, 트럭·도크·운행 법규까지 보장할 수 없다.

Beer Game 논문이 명시한 재고/백로그 비용을 단순한 공개 단위 테스트로 활용할 수 있다.

$$
x_{r,t+1}=x_{r,t}+a_{r,t}-d_{r,t},\qquad
I_{r,t}=\max(x_{r,t},0),\quad B_{r,t}=\max(-x_{r,t},0).
$$

$$
C=\sum_{t=1}^{H}\sum_{r=1}^{4}(h_r I_{r,t}+b_r B_{r,t})\Delta t.
$$

x는 순재고(개 또는 case), a는 해당 기간 도착량(case), d는 해당 기간 수요(case), I/B는 보유재고와 백로그(case), H는 기간 수, h와 b는 통화/case/주, Delta t는 주 단위 기간 길이. 이산 순재고 식은 TAKT의 독립 테스트를 위한 단순화이며 배송·발주 지연은 별도 파이프라인 상태로 저장해야 한다. 공개 사람 연구의 예제 비용 h=0.5, b=1.0 USD/case/주, 출처: https://www.mdpi.com/2079-8954/8/4/37 (Appendix A). 해당 가격은 게임의 규칙이지 BMW의 실제 손실 단가가 아니다. TAKT에 그대로 보정치로 가져오지 않는다.

### B05. CVRPLIB X set — 알려진 목적함수로 경로 채점기 검증

Uchoa, Pecin, Pessoa, Poggi, Vidal & Subramanian (2017), European Journal of Operational Research, New benchmark instances for the Capacitated Vehicle Routing Problem, https://doi.org/10.1016/j.ejor.2016.08.012 .

- 획득: https://galgos.inf.puc-rio.br/cvrplib/index.php/en/cvrp/instances 의 Set X 인스턴스 및 해 파일, 최적성 여부 표시. 공식 라이브러리 https://galgos.inf.puc-rio.br/cvrplib/ .
- 크기: 고객 100–1,000명인 100개 인스턴스, 같은 생성 방식의 확장 600개를 논문에 제시. 압축 파일 바이트 및 별도 명시적 데이터 라이선스: not found.
- 예시: 공식 표의 X-n101-k25는 고객 100명, 용량 206, best known cost 27,591 및 최적성 yes 표시(해 파일 자체 재검산 미실시). 출처: 공식 라이브러리 표.
- 검증 범위: 용량·방문 제약·거리 산정·최적/기지 해 대비 차이. 사람의 전체 물류 지식, 실제 자동차 공장 납기, 재고 보충, 교통·도크·차량 운전자 제약은 검증하지 않는다.
- 알려진 한계: X의 목적은 정적 CVRP 알고리즘 시험이다. 논문은 기존 인스턴스가 지나치게 쉽거나 인공적이거나 균질하다고 지적하고 X의 다양성을 개선한다. 실제 도로망과 동일하지 않다. 과거 해 파일을 새 기준 해와 혼합하거나 BKS를 언제나 최적해로 부르면 안 된다. 포맷·단위·개별 파일의 오류 검사: 미실시.

표준 경로 문제의 독립 채점(본 보고서의 수식화):

$$
C_{\mathrm{route}}=\sum_{(u,v)}d_{uv}x_{uv},\qquad
\sum_{i\in R_k}q_i\le Q,\qquad
G_{\mathrm{BKS}}=100\frac{C_{\mathrm{route}}-C_{\mathrm{BKS}}}{C_{\mathrm{BKS}}}.
$$

d_uv는 인스턴스 거리 단위, x_uv는 사용 횟수, q_i는 고객 수요(인스턴스 용량 단위), R_k는 차량 k의 방문 고객 집합, Q는 적재 상한, C_BKS는 같은 인스턴스·거리 규칙의 참조해 비용, G는 %이다. 모든 고객을 제약에 맞춰 방문한 유효 해에만 G를 계산한다. C_BKS>0이 필요하다. BKS가 최적임이 증명되지 않은 경우 음수 gap은 개선된 기지해 후보이지 계산 오류로 단정할 수 없다. 정적 거리 차이는 TAKT의 지연·정지·품질 손실을 합한 후회가 아니다. 출처: https://doi.org/10.1016/j.ejor.2016.08.012 ; https://galgos.inf.puc-rio.br/cvrplib/index.php/en/cvrp/instances .

## 5. 독립 평가를 만들 수 있는 오픈소스 실행기

| ID/도구 | 획득·라이선스·규모 | 검증 가능 | 결함과 한계 |
|---|---|---|---|
| T01 OpenMATB, Cegarra, Valéry, Avril, Calmettes & Navarro (2020), Behavior Research Methods 52, 1980–1990, https://doi.org/10.3758/s13428-020-01364-w | https://github.com/juliencegarra/OpenMATB ; https://juliencegarra.github.io/OpenMATB/ ; https://github.com/juliencegarra/OpenMATB/releases . 4개 동시 과업(감시, 추적, 통신, 자원관리) 및 일정 표시 모듈. 현재 릴리스 설명에 CeCILL로 변경 명시, 이전 GPL v3 배포와 구분. 소스 바이트 not found | 시간순 시나리오 파일과 CSV 상태/행위/성과 로그, 재생, 자원관리 및 감시 과제의 외부 평가 | 변경 이력 1.5.1에 재생 정확도·시드·중단 세션·키 이벤트 관련 수정. 웹판은 실험적, Firefox 타이밍 일시정지 및 화면/키보드 지연 미측정이 README에 기재됨. 항공 인간공학용이지 제조 전이 검증 완료 제품이 아님 |
| T02 jsPsych, de Leeuw, Gilbert & Luchterhandt (2023), JOSS 8(85), 5351, https://joss.theoj.org/papers/10.21105/joss.05351 | https://github.com/jspsych/jsPsych ; https://www.jspsych.org . MIT, 브라우저 행동 실험 프레임워크, 플러그인·예제. 소스/릴리스 바이트와 특정 시험 문항 수 not found | 도식·센서표·SOP 제시, 응답 시점, 버튼 선택, 무작위 과제 순서, 게임 밖 평가 화면 | 실험 라이브러리만으로 과제 타당성/독립 정답이 생기지 않음. 클라이언트에 정답을 내려보내면 누출될 수 있으므로 채점은 서버에 둔다(권고). 특정 버전의 지연 및 브라우저별 결함 전수 확인 not found |
| T03 metafor, Viechtbauer (2010), JSS 36(3) | https://doi.org/10.18637/jss.v036.i03 ; https://github.com/wviechtb/metafor/blob/master/DESCRIPTION . GPL >=2, 설치 크기 not found | 효과크기 재계산, 연구 단위 다수준·조절 분석 | 누락된 자료나 독립성 위반을 자동 해결하지 않음. TAKT 적합성 또는 버전별 이슈 검증 미실시 |

OpenMATB 실행 예시(README에 따른 접근 방법, 이 연구에서 실행하지 않음):

~~~sh
git clone https://github.com/juliencegarra/OpenMATB.git
cd OpenMATB
# 실제 실험에서는 먼저 채택할 tag/commit을 고정할 것
python -m pip install -r requirements.txt
python main.py
~~~

OpenMATB README는 logtime, scenario_time, type, module, address, value 등의 CSV 예시를 공개한다. https://github.com/juliencegarra/OpenMATB . 이는 TAKT 시험도 내부 렌더링의 프레임 수가 아니라 독립된 시나리오 시각, 실제 응답 시각, 명령과 상태의 구분을 기록해야 한다는 설계 참고다. 실제 동등한 지연이 필요한 경우 OS/브라우저/입력 장치를 고정하고 별도로 계측한다. CeCILL과 GPL의 배포 의무를 무시해 게임 본체에 코드를 복사하지 않는다. 라이선스 검토 전 독립 시험 앱으로 분리하는 것을 우선한다.

## 6. 공개 자산을 TAKT의 봉인 평가판으로 변환하는 계약

아래 설계와 수치는 모두 **프로젝트 제안**이며 위 공개 연구에서 추정된 TAKT 최적값이 아니다. 외부 자료의 재현에 필요한 출처, 변형 및 한계를 함께 남긴다.

### 6.1 근거리/원거리·충실도·사전 숙련을 별도 시험 파일로 관리

| 집합 | 과제(예시) | 독립 자료 기반 | 허용되는 결론 |
|---|---|---|---|
| A 익숙한 판 | 훈련한 설비 고장 또는 기존 배차 계약 | 내부 고정판 | 게임 숙련 |
| B 신규 동형 | 동일 고장 기전, 새 설비·신호 배치·수요 | Physics Data Playground A/B 문항 구조, DXC 샘플/시험 분리 | 가까운 전이 |
| C 신규 인과 | 다른 원인에서 같은 증상, 복수 결함, 관찰 불가능 사례 | ADAPT·DAMADICS의 원인/정상·고장 시계열 | 내용 일반화; 신규 개입 효과는 추가 모델 필요 |
| D 독립 UI | 게임 점수·NPC 없이 알람, 도면, 센서표, SOP, 작업 지시표 | CISC 제어실 흐름, jsPsych/OpenMATB | 게임 밖 모의 평가 전이 |
| E 업무 유사 | 전문가 검증 교육용 실제 설비/실제 절차, 안전 제한 | 새로 수집해야 할 산업 자료 | 검증한 현장 범위에 한정; 공개 정답/효과 not found |
| R 지연 | B/C/D의 새 동형 세트 | Physics A/B 구조 + 사전 지정 추적 | 유지된 전이 |

근거: https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html ; https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 ; https://doi.org/10.1016/j.dib.2024.110170 ; https://github.com/jspsych/jsPsych . 이것은 기존 총론의 F0–F4 구분을 실제 자료 파일과 채점기에 연결한 것이다.

충실도 조작: 동일한 센서 값·단위·관측 가능성과 조치 결과를 두 팔에서 유지하면서 시각만 바꾸는 시험을 별도로 둔다. 기능 충실도를 바꿀 때는 관측 변수·인과식·검사 제약·지연의 변경 명세를 저장한다. 초보와 숙련자의 사전 점수, 현장 경력, 게임 사용 경험을 각각 기록하며 원 메타분석의 범주를 임의의 근속연수에 대응시키지 않는다. 출처: https://pubmed.ncbi.nlm.nih.gov/35815520/ ; https://github.com/CISC-LIVE-LAB-3/dataset . 최적 충실도와 숙련도 컷오프: not found.

### 6.2 독립된 시간표와 무작위 비교

1차 연구는 동일 시간의 TAKT 훈련군 G 대 능동적 전통교육군 C를 사용한다. 전통교육군도 실제 SOP·고장 추론·워크시트 문제 풀이와 피드백을 제공한다. 양 군의 목표와 제공 정보 및 실질 교육시간을 맞추고 시험 UI 적응을 같은 시간 제공한다. 이후 게임화 없는 동일 엔진 M군을 별도 실험으로 추가한다. Zhang 패키지가 비교군 시간·블라인드·기대 측정의 실제 예를 제공하지만, 그 연구의 45시간을 우리 게임 훈련 시간으로 옮겨오지 않는다. 출처: https://doi.org/10.1038/s42003-021-02652-7 ; https://osf.io/4xe59/ .

실험 일정 예시(임의 사전등록값): T0 사전, 각 군 90분 훈련, T1 즉시 사후, T2 4주 후 동형 시험. 훈련 시간을 맞추되 분석 시 실제 시간을 기록하며 중도이탈자를 결과에서 마음대로 제외하지 않는다. 각 평가판 가족은 훈련/파일럿/봉인 검증/공개 재현으로 분리한다. 사전 숙련도에 따른 블록 배정, 동형 세트 순서 균형, 평가자 눈가림, 원인·시나리오 출처 숨김, 동등한 정보와 안전 조건을 적용한다. 기준 소스: https://www.bmj.com/content/389/bmj-2024-081124 ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/BAdata.html ; https://data.nasa.gov/dataset/dxc09-industrial-track-sample-data . TAKT에 최적인 시간·추적 간격·표본수: not found.

### 6.3 표준화 효과와 전이 후회 — 공개 데이터가 뒷받침하는 최소 계산

참가자 i의 높은 값이 좋은 신규 과제 성과 Y_i0, Y_i1, Y_i2는 각 시험 시점의 사전 정의된 원 단위 점수 또는 안전 해결 비율이다. G/C는 배정군. 유효한 새 과제의 수 m_i는 사전에 배정된 수이며 시간초과를 분모에서 빼지 않는다.

$$
Y_{it}=\frac{1}{m_i}\sum_{j=1}^{m_i}\mathbf{1}\{\text{case }j\text{ resolved and safe by deadline}\}.
$$

$$
\widehat{\Delta}_t=(\bar{Y}_{G,t}-\bar{Y}_{G,0})-(\bar{Y}_{C,t}-\bar{Y}_{C,0}),\quad t=1,2.
$$

Y와 Delta는 비율, 100을 곱하면 각각 % 및 %p 차이. 실패는 0, 엔진 오류 같은 사전 정의된 무효만 제외하고 결측은 따로 표시한다. 완전 사례의 단순 차이와 ITT 결측 민감도 분석을 함께 보고한다.

사전 공통 표준편차를 사용한 표준화 변화량(사전에 정한 방식):

$$
s_{\mathrm{pre,pool}}=\sqrt{\frac{(n_G-1)s_{G,0}^2+(n_C-1)s_{C,0}^2}{n_G+n_C-2}},\qquad
g_{\mathrm{ppc},t}=J(\nu)\frac{\widehat{\Delta}_t}{s_{\mathrm{pre,pool}}},\quad
J(\nu)\approx 1-\frac{3}{4\nu-1},\quad \nu=n_G+n_C-2.
$$

n_G/n_C는 각 군 해당 분석의 독립 참가자 수(팀 배정이면 팀 군집을 고려), s_G,0 및 s_C,0은 사전 표준편차(점수·비율과 같은 단위), g는 무차원. 표준편차가 0이면 정의되지 않는다. 이 식은 사전 표준편차로 표준화한 대조군 사전-사후 차이 방식이며 단순 사후 Hedges g와 다르다. 실제 신뢰구간에는 사전/사후 상관 및 군집, 동형 문항 차이를 고려한다. 방법론: Morris (2008), Organizational Research Methods, https://doi.org/10.1177/1094428106291059 ; https://github.com/wviechtb/metafor . 대조군 사전/사후 표준편차가 서로 달라지는 다른 표준화 방식과 혼합하지 않는다.

주분석 예: ANCOVA Y_it=alpha+tau_t G_i+beta Y_i0+gamma S_i+eta(G_i×S_i)+블록 효과+오차. S_i는 별도로 측정한 연속 사전 숙련(센터링), tau_t는 사전 점수 및 지정 공변량 보정 군 차이, eta는 숙련에 따른 군 효과 조절이다. 원 단위 차이와 CI를 먼저 보고한다. 시나리오 행이 반복되는 경우 참가자·시나리오 가족의 의존성을 모델링한다. ANCOVA 근거: https://doi.org/10.1136/bmj.323.7321.1123 .

#### 후회(regret)와 사전 정보

의사결정 k 직전 정보집합 I_k에는 화면에 실제 노출된 시계열의 접두부, 조회한 SOP, 유료 검사 결과, 사용 가능한 조치, 시간 및 자원만 포함한다. 원인 정답, 미래 수요, 시드, 미래 관측은 금지한다. b_k는 남은 시간·검사·행동 예산, A(I_k,b_k)는 안전/권한 제약을 충족하는 행동 집합이다. DXC의 정상/고장 자료 분리와 CISC의 도구 조건 차이가 이 기록의 근거다. https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data ; https://doi.org/10.1016/j.dib.2024.110170 .

$$
Q(a\mid I_k,b_k)=\mathbb{E}_{\omega\mid I_k}[L(a,\pi_{\rm cont},\omega;b_k)],\qquad
R_k=Q(a_k\mid I_k,b_k)-\min_{a\in A(I_k,b_k)} Q(a\mid I_k,b_k).
$$

L은 미해결 손실, 정지·지각·검사·조치 비용 등 사전에 지정된 비용 단위/사례; omega는 사전 정보에서 불확실한 잠재 상태와 미래 사건, pi_cont는 같은 사전 지정 후속 정책, a_k는 플레이어의 조치이다. 실제 최솟값이 독립적으로 검증되지 않았으면 다음과 같이 **참조정책 대비 손실 차이**로 표시한다.

$$
\widehat D_{ij}=\frac{1}{K}\sum_{s=1}^{K}[L(\pi_{ij},\omega_s)-L(\pi_{\mathrm{ref}},\omega_s)].
$$

K는 사전 정보 분포에서 추출한 비교 시드 수, i는 참가자, j는 과제, 두 정책에 동일한 외생 사건열을 적용한다. D는 비용 단위/사례이며 음수일 수 있다. 참조보다 좋다는 것이 최적이라는 뜻은 아니다. 롤아웃에서 참가자가 받지 않은 정보를 참조 정책에 주어서는 안 되며, 참가자의 실제 관찰된 행동을 변경된 상태에 무조건 재생하는 것도 금지한다. 다단계 정책을 기록하지 못했다면 동일 후속 정책의 한 단계 행동 평가만 하고 전체 정책 후회는 not found로 둔다.

$$
\widehat T_{\mathrm{regret},t}=(\bar D_{G,0}-\bar D_{G,t})-(\bar D_{C,0}-\bar D_{C,t}).
$$

양수는 비용 후회가 더 많이 줄었다는 뜻, 단위 비용/사례. 서로 다른 도메인 비용 단위를 합치려면 사전 정의된 공통 스케일 또는 별도 층 분석이 필요하다. 전체 정보 oracle 차이는 난이도·정보 손실의 보조 상한으로 분리한다. 위 후회는 프로젝트 제안이며 외부 벤치마크에서 이미 검증된 사람 학습 지표라는 뜻이 아니다. 의사결정 이론 참고: https://www.cs.cmu.edu/~hchai2/courses/10624/lectures/Lecture3.pdf . 외부 고장 로그에 반사실 롤아웃이 없는 경우 후회 대신 실제 관측된 진단·정보수집·안전 점수만 계산한다.

#### 학습 곡선과 점수 지름길

Zhang의 연구가 신규 과제의 초기 성과와 학습 속도를 분리한 것처럼, 신규 문제를 반복해서 학습하는 시험에서는 첫 문제의 독립 해결률과 후속 개선율을 구분한다. 예시 모형(제안):

$$
Y_{ij}=\alpha+\tau G_i+\lambda j+\kappa(G_i j)+u_i+v_{\mathrm{family}(j)}+\epsilon_{ij}.
$$

j는 평가 순번(무차원), lambda는 과제 한 개 추가당 점수 변화, kappa는 군별 변화율 차이, u_i 및 v는 참가자/과제 가족 효과. 시험에서 정답 피드백을 제공하는지 사전 정의한다. 초기 전이의 효과와 시험 중 학습 효과를 같은 지표로 해석하지 않는다. 출처: https://doi.org/10.1038/s42003-021-02652-7 .

게임 내 배지·계약 점수 S와 독립 새 과제의 Y 사이의 관계를 측정하되, 상관과 인과효과는 별개다. H01의 game telemetry와 독립 문항 조합이 이 분석의 실제 예시 자료다. 보상 개입을 무작위 배정하지 않고 S만 회귀한 결과는 관찰적 관련성이다. 공개 자료에서 TAKT 점수 지름길의 비율: not found.

## 7. 도메인 보정값과 놀이값의 증거 등록 및 평가

| 변수 유형 | 외부 자산에서 가져올 것 | 가져오면 안 되는 것 | TAKT 승인 방법 |
|---|---|---|---|
| D 물리/관측 | ADAPT·DAMADICS 센서 단위, 고장 사례, 계통 제약 | 다른 공장에 그대로 적용할 수명·고장 확률, 비용 단가 | 독립 공정 실측과 단위·범위 검증 |
| D 물류 하위 문제 | CVRPLIB 용량·거리·유효 해, Beer Game 재고 흐름 수식 | 실제 자동차 공장의 원가·납기·운행 제약을 게임 계수로 치환 | 별도 운영 데이터와 기준판 비교 |
| G 게임 보상 | Physics Data Playground 동전·배지·시도 로그 구조, ICPSR 레벨 태그 | 외부 게임의 보상 배율이 최적이라는 주장 | 동일 도메인 조건의 무작위 게임 디자인 A/B |
| M 정보·NPC·지원 | CISC 알람/절차/AI 조건, Physics 지원 시점 | NPC 정답 노출을 사람의 숙련도 상승으로 해석 | 지원 있는 과제와 제거된 신규 과제를 분리 |
| U 미검증 | 미확인 값의 출처와 불확실성 표시 | 출처 없는 수치의 산업 실측 주장 | not found 표시, 민감도 및 추가 자료 확보 |

근거: https://data.nasa.gov/dataset/adapt-dataset ; https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics ; https://doi.org/10.1016/j.ejor.2016.08.012 ; https://github.com/OptMLGroup/DeepBeerInventory-RL ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/BAdata.html ; https://doi.org/10.3886/E195666V1 ; https://doi.org/10.1016/j.dib.2024.110170 .

놀이값의 평가 지표(제안): 계약 완료율=완료 계약/수락 계약, 이탈률=중도이탈 배정 참가자/전체 배정 참가자, 자발적 복기율=복기 참가자/복기 기회 부여 참가자, 유효 플레이시간=실제 활동 분/배정 참가자. 분모 0이면 NA. 관찰창과 재접속/휴면 정의를 동결한다. 고장 해결률, 지연 후회, 안전 위반률은 별도. 게임 보상 변경으로 몰입이 높아도 신규 과제 성과가 악화되면 교육 용도의 채택을 보류한다. 외부 측정 구조의 근거 https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/BAdata.html ; https://doi.org/10.3886/E195666V1 . TAKT별 목표 완료율, 보상 배율, 계약 빈도, NPC 수: not found.

## 8. 실제 구현 및 재현 패키지 제안

기존 총론의 공개 파일 구조를 보완하는 외부 증거 등록표(새로운 설계):

| 파일/테이블 | 최소 필드 | 외부 근거 |
|---|---|---|
| evidence_manifest.csv | asset_id, source_url, upstream_version, access_date, file, bytes, sha256, license_id, license_url, redistribution_scope, download_status, observed_defects | NASA 개정 자료, Zenodo 버전 https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data ; https://zenodo.org/records/10695810 |
| case_lineage.jsonl | case_id, family_id, source_asset_id, transformation_version, original_case, heldout, fidelity_vector, domain_parameter_version, visible_info_schema, truth_hash | https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics ; https://data.nasa.gov/dataset/dxc09-industrial-track-sample-data |
| participant_trial.csv | anon_id, assignment, baseline_skill, game_experience, domain, form_order, training_time_min, phase, case_id, success, safe, time_sec, cost, missing_reason | https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/BAdata.html ; https://osf.io/4xe59/ |
| event_log.jsonl | participant_id, case_id, sequence, monotonic_time, simulation_time, visible_snapshot_ref, event_type, query, response, chosen_action, reason, budget_left | https://github.com/juliencegarra/OpenMATB ; https://www.oecd.org/en/data/datasets/piaac-1st-cycle-database.html |
| scoring_test_vectors.jsonl | case_id, policy_version, seed_id, feasible, observed_loss, reference_loss, oracle_flag, horizon_end_backlog, known_answer, expected_verdict | https://galgos.inf.puc-rio.br/cvrplib/ ; https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data |
| analysis/ | analysis_plan, lockfile, effect_size_formula_id, exclusion_table, scripts, expected_output_hash | https://osf.io/4xe59/ ; https://github.com/wviechtb/metafor |
| rights_and_release.md | 원자료/파생물/코드/문항 각각의 라이선스, 동의 범위, 공개·봉인 정책 | https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html ; https://supp.apa.org/psycarticles/supplemental/bul0000139/bul0000139_supp.html |

제안하는 검증 순서:

~~~text
1. acquire_and_pin(asset, version, rights, sha256)
2. inspect_schema_and_missingness(asset)
3. define_eligible_use(asset): human_effect / human_log / physical_trace / algorithm / tool
4. generate_task_variants_with_provenance()
5. split_by_causal_family_and_map(); seal_answers_and_future_state()
6. validate_reference_under_same_observation_and_budget()
7. replay_logged_actions_and_check_time_order()
8. preregister(); randomize_humans(); train_equal_time()
9. blind_assess_novel_tasks(); assess_delayed_new_form()
10. lock_outcomes(); unblind(); estimate_effects_and_publish_allowed_materials()
~~~

정적 시계열에서 평가할 수 없는 조치 결과를 가짜로 생성하지 않는다. 원자료의 물리적 의미를 변경하는 리샘플링은 단위와 시간 축을 기록한다. 공개된 원본 시험판은 이미 접근 가능한 자료이므로 정답을 재봉인했다고 해서 비밀 시험이 되지 않는다. 신규 과제는 다른 시나리오 가족, 새 조합 또는 독립 전문가가 설계한 답으로 만든다. 다음 회차에는 이전 평가의 공개 재현 세트와 새 비공개 시험 세트를 구분한다. 이는 DXC의 샘플/대회 구분을 사람 평가에 적용한 권고다. 출처: https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 .

독립 QA 예(모든 숫자는 테스트용 임의값): 게임 보상을 높이면 익숙한 판 점수가 20 증가하지만 신규 해결률이 같도록 만든 사례를 채점한다. 한 에피소드에서 정상/고장 관측이 동일하면 정보 부족에도 원인을 맞히도록 강제하지 않는다. 유한 평가 종료에 미해결 작업을 남긴 행동을 안전한 해결로 계산하지 않는다. 동일 증상에 서로 다른 원인을 가진 시험에서 무조건 교체하는 전략을 비교 기준으로 포함한다. 동일한 정책을 두 번 비교했을 때 동일 시드의 참조 차이가 0인지 검사한다. 원자료 권리·인과 구조가 불명확한 시험판은 연구 성과 승인용에서 제외한다.

## 9. 승인·기각 및 남은 증거 공백

- **확립:** 지정 메타분석은 훈련 결과의 평균 효과와 숙련/충실도 조절 결과를 보고했고, 공개 독립 평가·사람 행동 데이터·진단 대회 자료가 존재한다. 출처: https://pubmed.ncbi.nlm.nih.gov/35815520/ ; https://doi.org/10.1037/a0031311 ; https://osf.io/4xe59/ ; https://doi.org/10.1016/j.dib.2024.110170 ; https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 .
- **조건부:** 초보·숙련·계통별 최적 충실도가 다를 수 있다. 특정 과제의 개선이 다른 산업으로 자동 전이되지는 않는다. 원거리 인지 전이의 긍정·부정 연구가 모두 존재한다. 출처: https://doi.org/10.1080/24725838.2022.2099483 ; https://doi.org/10.1038/s42003-021-02652-7 ; https://doi.org/10.1016/j.actpsy.2011.11.003 ; https://doi.org/10.1037/bul0000139 .
- **권고:** 미공개 신규 과제 1차 결과와 실질적 최소효과 delta_min, 안전·품질 필수 조건을 사전 고정한다. 양의 효과가 좋은 성과 지표에서 95% CI의 하한이 사전 지정 delta_min을 넘으면 해당 평가층의 실질 우월성을 승인한다. 친숙한 판 점수만 상승하고 신규 효과의 근거가 없으면 전이 주장을 기각(승인하지 않음)한다. CI가 넓은 경우 무효과가 증명된 것은 아니다. 지연 효과도 없으면 유지된 전이를 주장하지 않는다. 실제 작업 전이는 독립 현장 검증 전 not found. 통계 근거: https://doi.org/10.1177/1948550617697177 ; https://www.bmj.com/content/389/bmj-2024-081124 .
- **not found:** TAKT 이용자의 원시 게임-독립 고장 시험-지연 현장 성과가 동일 참가자로 연결된 공개 데이터; 반도체/자동차 동일 시간 게임 대 전통교육의 공개 원자료 중 위 조건을 모두 만족하는 자료; 해당 게임의 효과크기·업무 성과·안전 마진; 두 지정 시드의 완전한 원시 코딩/분석 실행 패키지; 대부분의 오래된 고장/경로 데이터에 대한 명시적 재배포 라이선스. 이 공백을 외부 자료의 숫자로 대체하지 않는다.
- 작업 한계: GitHub 기존 총론 확인, 공개 웹 문서·검색 색인 및 카탈로그 대조까지 수행했다. PubMed/출판사, Zenodo, FSU, ICPSR 일부 직접 열기는 CAPTCHA·429·403·cache miss로 실패했으며 해당 사이트의 검색 결과와 대체 기관/저자 페이지에서 확인된 범위만 기록했다. 외부 원자료의 직접 다운로드, 파일별 체크섬·내용 검사, 라이선스 전문 법률 검토, 코드 실행, 메타분석 수치 재계산 및 사람 대상 실험은 수행하지 않았다. 따라서 이 문서는 자료 도입과 재현 계획이며 연구 실측 결과가 아니다. 우선순위, 예제 수치, 시험 세트 및 통과 계약은 요청에 따라 이 보고서에서 제안한 결정이다.

## 10. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 우리 사례에서 바꿀 것 | 근거 URL |
|---|---|
| 배지·XP·계약 성공과 근/원거리 독립 문항을 같은 참가자 키로 연결하되 서로 다른 결과로 저장 | https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/BAdata.html ; https://doi.org/10.3886/E195666V1 |
| NPC/AMS 지원 조건과 사전 숙련·알람·검사·개입·안전을 구분; 중간/고 충실도를 숙련도별로 시험 | https://doi.org/10.1016/j.dib.2024.110170 ; https://github.com/CISC-LIVE-LAB-3/dataset ; https://pubmed.ncbi.nlm.nih.gov/35815520/ |
| 같은 훈련 시간의 능동 대조군, 독립 평가자, 사전등록 및 새로운 과제 학습곡선; 게임 성과만으로 전이 승인 금지 | https://osf.io/4xe59/ ; https://osf.io/629yx ; https://doi.org/10.1038/s42003-021-02652-7 ; https://doi.org/10.1016/j.actpsy.2011.11.003 |
| 학습·유지 효과의 집계값을 산업 현장 효과로 전용하지 않고 원거리 부정 근거도 재현 대상에 포함 | https://doi.org/10.1037/a0031311 ; https://supp.apa.org/psycarticles/supplemental/bul0000139/bul0000139_supp.html ; https://github.com/wviechtb/metafor |
| 고장 시계열의 정상/고장·정답·샘플/대회 분리와 개정 버전 기록; 사람과 알고리즘 검증 분리 | https://data.nasa.gov/dataset/adapt-dataset ; https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data ; https://iair.mchtr.pw.edu.pl/~pwnuk/index.php/Damadics |
| 독립 과제 실행기를 통해 시나리오 시간과 실제 응답, 도구 조회 및 누락을 로깅하고 채점기는 별도 보관 | https://github.com/juliencegarra/OpenMATB ; https://github.com/jspsych/jsPsych ; https://www.oecd.org/en/data/datasets/piaac-1st-cycle-database.html |
| 물류의 도메인 수식과 참조 정책을 먼저 검증하되 실제 산업 비용·학습 효과로 확대하지 않음 | https://doi.org/10.1016/j.ejor.2016.08.012 ; https://galgos.inf.puc-rio.br/cvrplib/ ; https://github.com/OptMLGroup/DeepBeerInventory-RL ; https://doi.org/10.3390/systems8040037 |
| 동형 신규·지연·현장 결과, 안전 조건, 후회와 CI에 대한 판정 계약을 공개하고 미입증이면 전이 주장 거부 | https://www.bmj.com/content/389/bmj-2024-081124 ; https://doi.org/10.1177/1948550617697177 ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html |
| 다운로드와 자유 재배포를 구분하고 버전·권리·결손을 manifest에 고정; 실제 재현되지 않은 항목 not found | https://zenodo.org/records/10695810 ; https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html ; https://supp.apa.org/psycarticles/supplemental/bul0000139/bul0000139_supp.html |
