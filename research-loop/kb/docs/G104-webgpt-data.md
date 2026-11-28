---
id: G104-webgpt-data
question_id: G104
domain: game-design
source: webgpt-data
title: 보호구를 착용한 NPC의 확인·곤란 표정 식별
origin: platform_all/factory_automation_mvp_web/claude/npc-affect-references-and-claude-review-20261011.md — 작업 동작 위에 시선·고개 반응을 추가할 때 상태 전달 미확인
---
# G104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G104 — 마스크를 쓴 NPC의 이산 작업 상태 전달: 재사용 가능한 검증 자산과 재현 계획

- 조사일: 2026-11-29.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G104/webgpt.md (GitHub 플러그인으로 master 원문 열람). Carbon, Rinck, Williams, Thomas, Langbehn, Leitner, Fernández-Sotos, FACSGen, OpenFace, RaFD, 눈썹 대화행위 연구 및 일반적인 설계 논의는 이미 그 보고서에 있다. 이번 문서는 중복 설명을 줄이고 별도의 공개 데이터, 자극 제작 도구, 비교 실험 패키지, 라이선스 및 반증 가능성에 집중한다.
- 방법: 일반 웹 검색, 논문 원문/원문 검색 색인, 저자의 데이터 저장소, 공식 코드 및 규격 문서 교차 확인. 딥리서치 미사용. 접근 상태는 저장소 메타데이터·README를 확인한 경우와 실제 전체 파일을 읽은 경우를 구분한다.
- 판정: [확립] 공식 규격, 자료의 확인된 속성 또는 반복 확인된 현상. [조건부] 특정 표본·실험·도구에서 얻은 결과. [관행] 실험/소프트웨어에서 사용하는 방법. [논쟁] 연구 결과나 해석이 서로 일치하지 않는 경우. [제안] 우리 프로젝트에 적용할 설계 및 테스트 계약, 실측 보정값이 아님. not found는 이번 검색에서 증거를 확인하지 못했다는 뜻이지 존재하지 않는다는 단정이 아니다.
- 가정: 불투명 마스크가 코와 입을 가리고 눈·눈썹·머리가 보이는 사람형 캐릭터. 계약·작업 상태의 정답은 게임 엔진이 결정한다. 기존 보고서의 S0~S5를 예시로 유지하되 실제 상태 enum, 현재 리그, 게임의 모션 예산, 유저 로그는 확인하지 않았다. 아래 수치 목표, 표본 격자, 화면 크기 및 타이밍은 별도 명시된 설계 가설이다.

## 0. 요약 — 공개 데이터가 증명하는 것과 증명하지 않는 것

**마스크를 쓴 NPC가 작업 상태를 정확히 전달한다는 직접 공개 데이터는 not found. 그러나 별개의 검증 문제로 나누면 이미 재사용 가능한 자료가 상당히 있다.**

1. 사람의 가려진 얼굴 식별을 검증하는 독립 자료: Noyes 등(2021) Dryad/Zenodo 자료(CC0, 687.5 kB, README 확인), Kim 등(2022) 한국인 39명·252 시행/인 연구(OSF 공개 선언), Cooper 등(2022) OSF 공개 프로젝트(23.4 MB), Ikeda(2023) 일본인 123명·60 시행/인 연구. 이들은 이산 감정 선택 시험이지 공장 계약 상태 시험이 아니다. https://doi.org/10.5061/dryad.2280gb5pq ; https://zenodo.org/records/4630777 ; https://doi.org/10.1371/journal.pone.0263466 ; https://osf.io/57nfe/ ; https://doi.org/10.1007/s12144-023-04344-3
2. 표현 자극을 만드는 자료: UIBVFED(20 아바타 × 32 표현 = 640 이미지), UFPR-3DFE(88.6 MB, 69 파일), VRM 1.0과 three-vrm. 눈·머리·눈썹에 실험적으로 다른 값을 부여하거나 자산이 바뀌어도 동일한 정의를 보존하는 데 활용할 수 있다. 사람의 상태 인식 데이터나 게임 배포 라이선스로 오인하지 않는다. https://doi.org/10.1371/journal.pone.0231266 ; https://ugivia.uib.es/uibvfed/ ; https://web.inf.ufpr.br/vri/databases/ufpr-3dfe/ ; https://github.com/vrm-c/vrm-specification ; https://github.com/pixiv/three-vrm
3. 계산기·모델 검증 자료: FER2013 대회와 MaskTheFER는 이미지 분류기 및 가림 처리의 검증 자산이다. 분류기의 정답률을 사람의 인식률로 옮기지 않는다. MSD-E는 실제 마스크 이미지가 있는 논문이지만 저자가 데이터 배포 중단을 명시했다. https://www.kaggle.com/c/challenges-in-representation-learning-facial-expression-recognition-challenge/data ; https://doi.org/10.17632/sp3xssmzbg.1 ; https://github.com/SridharSola/MSD-E
4. 측정 장치: jsPsych(MIT)와 Bridges 등(2020)의 실험 시간 계측 패키지를 재사용하여 실제 화면에 표시된 시점과 응답 시각의 오차를 검증한다. https://github.com/jspsych/jsPsych ; https://doi.org/10.21105/joss.05351 ; https://doi.org/10.7717/peerj.9414 ; https://osf.io/3kx7g/

따라서 공개 자료로 사전 검증할 것은 집계 코드, 얼굴 가림 및 렌더링 시험, 타이밍 계측이다. **상태 부호의 효과는 TAKT 참가자·보류 캐릭터·보류 맵에서 별도로 측정해야 한다.** 기존 보고서의 문자·아이콘을 포함하는 기준판은 유지하고, 얼굴 동작의 추가 가치만 검증한다.

## 1. (a) 재사용 가능한 벤치마크의 조작적 정의

[제안] 하나의 관측 단위는 참가자 p가, 상태 s가 확정된 NPC 자극 a를, 조건 c에서 처음 보고 한 번 식별하거나 무응답한 시행 i이다. 사람의 내면 감정이 아니라 작업 상태를 전달하는 통신 채널로 본다.

$$s_i=f(E_{\le t_i},r_i),\quad x_i=g_\theta(s_i,I_i,a_i,c_i),\quad \hat{s}_i=h_p(x_i),\quad y_i=\mathbf{1}[\hat{s}_i=s_i].$$

- E: 결정 시점까지 확정된 엔진 이벤트·승인·차단 사유; r: 상태 투영·접근 권한 규칙; t: 엔진 시각.
- I: NPC가 그때 볼 수 있는 작업 대상, 현재 화면, 모션 설정; 미래 이벤트나 미확정 진단은 포함하지 않는다.
- a: 실제 캐릭터/리그/카메라/마스크 자산; c: 실험 조건; x: 실제 표시된 자극; θ: 게임 디자이너가 정할 단서 정책.
- s와 ŝ는 명목형 상태 ID, y는 정답 여부(0/1). 응답시간은 실제 벽시계 경과 ms이며 엔진 틱과 별개다.

| 예시 정답 | 플레이어 결정 | 실험에서 변경할 수 있는 값 | 변경하면 안 되는 것 |
|---|---|---|---|
| S0 대기 | 다음 계약 찾기 | 중립 자세/미세 동작 | 엔진의 대기 판정 |
| S1 실행 | 진행 확인, 중복 조작 방지 | 작업 대상으로 시선 지시 | 작업 시작·종료 조건 |
| S2 승인 요청 | 승인 UI 확인 | 플레이어 및 대상 방향, 눈썹 후보 | 실제 승인 요구 |
| S3 차단 | 원인 확인 및 자원 확보 | 문제 대상 지시, 머리 자세 | 재고·설비의 차단 판정 |
| S4 완료 | 결과 확인 | 단발성 끄덕임 후보 | 완료 이벤트 |
| S5 긴급 | 지정 대응 | 즉각 대상 지시, 정적 보조 | 경보 및 대응 정의 |

이 표는 기존 보고서의 예시 상태를 검증용으로 채택한 것이며 실제 엔진 상태 정의라고 주장하지 않는다. 상태 변경 임계값과 재고 등은 도메인 보정 대상, 애니메이션 강도·지속시간·모션 축소는 플레이 실험 대상이다. 관련 기존 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G104/webgpt.md

외부 자료의 적합도를 네 가지로 분리한다.

| 층 | 정답의 출처 | 독립 관측 단위 | 검증 가능 | 직접 검증 불가 |
|---|---|---|---|---|
| H 사람 식별 | 연구자가 연출한 감정 라벨 | 참가자×자극 | 가림 조건, 응답 분포, 경우에 따라 RT | TAKT 상태 의미 |
| S 자극 | AU/블렌드셰이프·라벨·장면 | 자산×렌더 | 채널 가시성, 자극 제작·변동 | 사용자 정답률 |
| M 기계 분류 | 이미지에 붙인 라벨 | 원본 사진/피험자/클립 | 분류 알고리즘, 가림 전처리 | 사람의 선택·RT |
| T 시간 장치 | 광센서·응답 발생기 등 | 시간 계측 반복 | 지연, 지터, 프레임 정합 | 애니메이션 의미 |

H의 근거: https://doi.org/10.1098/rsos.201169 ; S: https://doi.org/10.1371/journal.pone.0231266 ; M: https://doi.org/10.17632/sp3xssmzbg.1 ; T: https://doi.org/10.7717/peerj.9414

## 2. (d) 인간 식별 자료 — 마스크 유무의 짝과 접근 조건

블라인드라는 말을 엄밀하게 쓴다. [제안] 이 문서의 블라인드는 정답 상태와 연구의 우월성 가설을 자극 파일명·실험 UI로 유출하지 않는 것을 뜻한다. 참가자가 마스크의 존재 자체를 모르게 하는 이중맹검은 아니다. 아래 논문에서 정답 피드백 없음, 무작위 순서, 조건 균형 배정이 확인되는 경우에만 그 속성을 기입한다. 가설에 대한 공식 블라인딩 확인은 대부분 not found.

### 2.1 우선순위 1: Noyes 등 (2021), Dryad/Zenodo

Eilidh Noyes, Josh P. Davis, Nikolay Petrov, Katie L. H. Gray, Kay L. Ritchie (2021), Royal Society Open Science 8:201169, The effect of face masks and sunglasses on identity and expression recognition with super-recognizers and typical observers. 논문: https://doi.org/10.1098/rsos.201169 ; 원문 색인: https://pmc.ncbi.nlm.nih.gov/articles/PMC8074904/

- 자료 DOI: https://doi.org/10.5061/dryad.2280gb5pq ; 대체 다운로드 및 권리 확인: https://zenodo.org/records/4630777 . 공개 CC0 1.0. 저장소에서 CSV(684.0 kB)와 README(3.4 kB), 총 687.5 kB 및 MD5를 확인했다. 별개 복제 연구가 아니라 동일 자료의 미러다.
- 다운로드: https://zenodo.org/records/4630777/files/Open-access-data..csv?download=1 (CSV MD5 4d9de4a39321fec4971118ff05d5a45a); https://zenodo.org/records/4630777/files/Noyes_et_al._2021_DATASET.txt?download=1 (README MD5 51e6a9824b2d367e25b931f069e9624b). README 본문 직접 확인, CSV 미리보기 및 다운로드는 이번 웹 세션에서 캐시 오류. 실제 행 데이터 재계산은 하지 않았다.
- README는 308 cases/rows, 18 variables라고 설명하고 일부 조건별 변수명과 빈 셀의 결측 규약을 제시한다. 반면 Dryad 설명은 참가자별 시험 항목의 응답이 있다고 한다. 논문의 실험 3 분석 표본은 300명(통계 자유도 및 보고)이다. 따라서 308을 실험 3의 사람 수로 사용하지 말고, CSV 원본에서 항목 응답/정답 이진값/요약값과 실험별 행을 확인해야 한다. 완전한 시행별 응답 범주, RT 컬럼, 가설 블라인딩, 무피드백 여부: not found. https://datadryad.org/dataset/doi%3A10.5061/dryad.2280gb5pq ; https://zenodo.org/records/4630777/files/Noyes_et_al._2021_DATASET.txt?download=1 ; https://doi.org/10.1098/rsos.201169
- 감정 7종, 가림 3조건(없음, 마스크, 선글라스), 일반 관찰자와 얼굴 식별 숙련 집단을 분리한 실험 3을 사용한다. 실험 1·2의 얼굴 동일인 여부 판정은 작업 상태 분류와 다른 과제라 합치지 않는다.
- [조건부] 논문 실험 3 평균 정확도: 무가림 80.48%, 마스크 61.51%, 선글라스 76.32%. 마스크 차이 -18.97 percentage points(pp, 단순 차). 상태별 표에서는 일반 비숙련 대조군의 혐오 인식이 84.67%에서 28.67%로 감소, 중립은 86.33%에서 82.33%로 변했다. 이 값은 그 연구의 감정과 참가자별 결과이지 게임의 작업 상태 성공률이 아니다. https://doi.org/10.1098/rsos.201169
- 재사용: 공개 파일을 얻은 뒤 집계기의 masked/unmasked 라벨 순서, 조건별 분모, 참가자 그룹을 검증하고 논문의 Table 1 및 평균을 목표로 재계산한다. 오답 범주가 없으면 재현율의 대각선만 가능하며 완전한 혼동행렬이나 RT는 생성하지 않는다. 얼굴 사진의 상업적 사용 권리까지 CC0라고 추정하지 않는다.

### 2.2 우선순위 2: 한국·일본·다양한 자극의 독립 비교

| 자료(저자/연도/학술지) | 크기, 관측 단위와 프로토콜 | 접근·라이선스·확인 상태 | 검증 가능한 것 / 한계 | 출처 URL |
|---|---|---|---|---|
| Garam Kim, So Hyun Seong, Seok-Sung Hong, Eunsoo Choi, 2022, PLoS ONE 17:e0263466 | 한국 대학생 40명 모집, 39명 분석; KUFEC 모델 12명 × 7 감정 × 3 가림 조건 = 252 자극 및 시행/인, 계획 분석 시행 9,828; 모든 요인 참가자 내, 무작위 제시, 0.5 s 고정점, 6 연습 시행 | 논문 CC BY; OSF 데이터 공개 선언, 직접 접근 실패. 데이터 파일 크기·라이선스·원시 RT/오답 범주 not found; KUFEC 사진 권리는 별도(논문 예시도 저작권 때문에 대체) | 국내 참가자 비교, 선글라스와 마스크로 상·하부 가림 대조. 무가림 정확도 50% 미만 참가자 배제, 상대적으로 표현 명확한 모델 선택; 정답 선택지에 예시 얼굴이 있는 과제. 게임 인식률과 일반 한국인 평균은 검증 불가 | https://doi.org/10.1371/journal.pone.0263466 ; https://osf.io/fcg4d/ |
| Holly Cooper, Amrit Brar, Hazel Beyaztas, Ben J. Jennings, Rachel J. Bennetts, 2022, Cognitive Research: Principles and Implications 7:57 | 137명 중 131명 분석; 24 identities, 336 마스크/무마스크 이미지; 168 시행/인(계획 22,008 시행), 7지선다, 자극 1 s, 응답 6 s, 조건 균형 및 시행 무작위화 | OSF 공개 페이지 직접 확인, 23.4 MB; 저자가 자료 공개 명시, 완성 실험 프로그램은 저자 요청. 파일별 라이선스 및 RT 열 not found | 배우·마스크 스타일 다양성을 보류할 실험의 참조. 같은 인물의 마스크 모양 고정, 정적 이미지, 시간 초과가 많은 참가자 제외; 동일 참가자가 동일 원본의 두 버전을 모두 본 완전 짝 설계로 해석하면 안 됨. 인종 일치 효과 유의하지 않았으나 보편적 동등성은 아님 | https://doi.org/10.1186/s41235-022-00400-x ; https://osf.io/57nfe/ |
| Shinnosuke Ikeda, 2023(온라인), Current Psychology | 일본 대학생 123명, 6 배우 × 5 감정 × 2 가림 = 60 시행/인(계획 7,380); 무작위 제시, 8 연습, 정답 피드백 없음; 시행 사이 고정점 500 ms 및 공백 500 ms | OSF view-only 링크 논문 명시. 데이터 파일 용량, 재배포 라이선스, 시행별 오답/RT not found. 자극은 권리 문제로 자유 배포하지 않고 저자 연락 | 무피드백 다중 선택 절차, 서로 다른 문화·자극에서의 전이 점검. 5 감정이므로 혐오/놀람 포함 7감정과 그대로 병합 불가. 일본 학생 표본 | https://doi.org/10.1007/s12144-023-04344-3 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9926429/ ; https://osf.io/mxgb5/?view_only=bc43008a83064f3ba756f4fefb505262 |
| Marco Marini, Alessandro Ansani, Fabio Paglieri, Fausto Caruana, Marco Viola, 2021, Scientific Reports 11:5577 | 122명, KDEF/CFD에서 48 자극, 표준 불투명/투명/무마스크 3조건, 감정 4지선다; 마스크 종류는 참가자 간 | 논문 CC BY 4.0; 독립 원자료 다운로드 위치, 파일 크기, 시행별 RT, 데이터 재배포 조건 not found | 투명 마스크를 선택적 상한/대조로 설계하는 근거. 같은 참가자에 대한 짝 차이를 계산할 수 없는 조건. 얼굴 재식별 결과와 감정 식별 결과를 혼합 금지 | https://doi.org/10.1038/s41598-021-84806-5 ; https://www.nature.com/articles/s41598-021-84806-5 |

위의 시행 곱은 논문 설계에 따른 계획 분모이며 실제 유효 응답 행 수를 다운로드해 확인한 값이 아니다.

추가 RT 참조로 Behavioral Sciences (2024) 14:692, Dimensions of Alexithymia and Identification of Emotions in Masked and Unmasked Faces는 105명으로부터 10,500 응답과 9,694 정답(92.3%)을 기록했다고 보고한다. 5지선다와 5,000 ms 자극 상한, 마스크 블록 순서 균형이 있는 연구다. 원자료는 합리적 요청에 따라 저자가 제공한다고 명시한다. 공개 다운로드·라이선스·파일 용량 not found. 5 s와 10 s 초과 응답 처리의 관계 등 정확한 원시 기록은 저자 자료 확인 전 단정하지 않는다. DOI: https://doi.org/10.3390/bs14080692 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11351596/ . 저자명은 이번 보고서에서 별도 원문 메타데이터 검증 not found. 공개된 시험 패키지로 분류하지 않는다.

### 2.3 수치 범위 및 서로 다른 결론

| 관측(논문 보고값) | 무가림 | 마스크 | 차이(마스크−무가림) | 조건 및 출처 |
|---|---:|---:|---:|---|
| Noyes 실험3 전체 정확도 | 80.48% | 61.51% | −18.97 pp | 7 감정·3 가림·여러 숙련 집단. https://doi.org/10.1098/rsos.201169 |
| Kim 전체 | 68% | 51% | −17 pp | 한국인 39명, 7 감정, 252 시행/인. 선글라스는 64%. https://doi.org/10.1371/journal.pone.0263466 |
| Kim 행복 | 92% | 84% | −8 pp | 같은 연구, 선글라스 97%. https://doi.org/10.1371/journal.pone.0263466 |
| Kim 슬픔 | 64% | 32% | −32 pp | 같은 연구, 선글라스 48%. https://doi.org/10.1371/journal.pone.0263466 |
| Kim 분노 | 62% | 42% | −20 pp | 같은 연구, 선글라스 53%. https://doi.org/10.1371/journal.pone.0263466 |
| Ikeda 분노 | not found(정확값) | not found(정확값) | 양의 방향 | 일본인, 다른 자극과 5지선다. 슬픔/공포는 하락, 행복/중립은 차이 미검출. https://doi.org/10.1007/s12144-023-04344-3 |

[확립에 가까운 반복 관측] 하안면 가림은 많은 실험에서 평균 식별 정확도를 떨어뜨린다. [논쟁/조건부] 상태별 효과는 일정하지 않다. 예컨대 Kim과 Ikeda의 분노 결과는 방향이 다르고, Noyes는 슬픔·중립에서 마스크와 무가림 차이가 유의하지 않다고 보고한다. 각 연구는 배우, 선택지, 모집 집단, 자극 시간이 달라 국가나 문화 하나의 효과라고 식별할 수 없다. https://doi.org/10.1098/rsos.201169 ; https://doi.org/10.1371/journal.pone.0263466 ; https://doi.org/10.1007/s12144-023-04344-3

따라서 두 전체 정확도 차이를 종합한 메타분석 또는 G104 마스크 페널티로 사용하지 않는다. 범위는 단순한 두 보고값의 비교이고 모집단 신뢰구간이 아니다. 작업 상태별 마스크 페널티, 최적 눈썹 각도·머리 기울기·시선 이동 거리 및 최소 구분 모션에 대한 독립적인 정량 보정 데이터: not found.

### 2.4 데이터 권리의 분리와 우선 반입 순서

[제안] 논문 라이선스와 원자료, 사진·아바타, 코드, 학습 가중치 각각을 별도의 자료로 관리한다. 공개 링크를 찾았다는 사실만으로 다운로드 성공, 상업 사용 가능, 재배포 가능 또는 참가자 동의 범위 충족을 의미하지 않는다. CC0는 Noyes의 저장소 데이터에 해당하고, Kim 논문의 CC BY를 KUFEC 사진으로 확대 해석하지 않는다. https://zenodo.org/records/4630777 ; https://doi.org/10.1371/journal.pone.0263466

반입 순서: (1) Noyes 파일 무결성 검증과 집계기 테스트, (2) Cooper의 데이터 파일·스키마·권리 확인, (3) Kim/Ikeda의 원자료 확보 후 언어/자극 전이 검토, (4) 별도 자체 NPC 자극으로 작업 상태 시험. 원본 사진은 저장소에 복사하지 않고 허용된 연구 환경에서만 사용하며 참가자 개인정보를 불필요하게 재배포하지 않는다.

## 3. (b,d) 자극 생성·리그·오픈소스 표준 — 눈, 눈썹, 머리 단서

### 3.1 자극 제작 자료

| 자료 | 내용·규모·얻는 법 | 라이선스 및 제한 | G104에서의 검증 및 결함 | 출처 |
|---|---|---|---|---|
| M. M. Oliver, E. Amengual Alcover (2020), PLoS ONE, UIBVFED | 20 합성 아바타 × 32 표정 = 640 정적 이미지, 인터랙티브 응용프로그램; 공식 페이지의 app 및 dataset 링크 | 논문 CC BY; 실제 다운로드 데이터·아바타·응용프로그램의 별도 라이선스와 byte size not found | 같은 캐릭터의 표현 강도와 방향 조건을 바꿀 수 있는 참조. 원본 NPC 파일 사용은 권리 확인 후. 마스크 유무의 사람 식별 시행·RT not found; 가림·작업 라벨·시간 전개 직접 검증 불가 | https://doi.org/10.1371/journal.pone.0231266 ; https://ugivia.uib.es/uibvfed/ |
| UIBVFEDPlus-Light (2023), 후속 Data in Brief 계열 공개 자료 | 논문이 100 캐릭터 및 4 조명 설정을 명시; 조명 변형 자극의 참조. 정확한 배포 파일 수, byte size, 저자 메타데이터와 데이터 라이선스 직접 검증 not found | 원문 공개와 자산 사용 허가 구별 | 공장·차고·야간 맵에서 가시성 강건성 시험을 설계하는 근거. 얼굴의 표현 라벨과 사람의 행동 정답은 별개 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10540961/ |
| Diego Addan Gonçalves, Eduardo Todt, Débora Pereira Cláudio (2017), ACM IHC, UFPR-3DFE | 자동 합성 3D 얼굴, OBJ/MTL, 69 파일, 88.6 MB; 대학 연구실의 신청 안내 이용 | 교육·연구기관 연구자의 학술 비상업 연구 전용 무료 | 정점·랜드마크 기반 표정 비교; 정적 메시의 제한, 리그·마스크·작업 상태·사람 RT not found. 게임 배포용 대체 자산으로 불가 | https://doi.org/10.1145/3160504.3160507 ; https://web.inf.ufpr.br/vri/databases/ufpr-3dfe/ |

[제안] 자극 제작 비용을 줄이더라도 제품에는 자체 제작 또는 상업 사용이 확인된 캐릭터만 쓴다. 합성 이미지의 라벨은 설계자가 준 정답이며 사람에게 인식 가능한지 알려주지 않는다. 보류할 자산을 확보할 때 조명, 카메라, 마스크 가시성, 얼굴 크기를 별도 축으로 기록한다.

### 3.2 VRM 1.0 + three-vrm: 재현 가능한 렌더 파라미터

[확립: 규격] VRM 1.0의 lookAt은 머리 기준 공간과 눈 회전(bone) 또는 expression 제어를 정의한다. Expressions는 morph target 등과 연동하며 강도 값은 [0,1]로 제한된다. 사용자 정의 expression을 사용할 수 있고 blink/gaze 등의 procedural override도 정의한다. https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/lookAt.md ; https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md

공식 규격의 rangeMap을 다음 식으로 기록할 수 있다.

$$w(\alpha)=\frac{\min(|\alpha|,a_{\max})}{a_{\max}}b,\qquad a_{\max}>0.$$

α: 머리 기준 시선 yaw 또는 pitch(deg), a_max: 입력 최대 각도(deg), b: 출력 스케일(본 방식이면 deg, expression 방식이면 무차원 강도), w: 해당 출력. 좌우/상하 부호는 규격과 리그의 좌표계로 별도 처리한다. 문서 예시의 90도 입력/10도 출력은 규격 설명용 예이지 인간의 구분 최적 각도가 아니다. 양쪽 눈이 서로 다른 목표를 향하는 시선(사시 등)은 해당 규격의 시선 가정에 포함되지 않는다. https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/lookAt.md

[관행] pixiv/three-vrm은 Three.js에서 VRM을 로드하고 렌더링하는 공개 MIT 소프트웨어다. 저장소의 npm 패키지 @pixiv/three-vrm, examples, API reference로 접근 가능하다. 전체 코드/배포 파일 크기 및 본 게임에서의 성능은 not found(버전과 번들 의존). 도입 시 package-lock 및 리그 해시를 고정한다. 코드 MIT와 개별 VRM 모델의 사용 허가는 별개. MToonNodeMaterial은 문서상 Three.js r167 이상을 요구하고 WebGPU 관련 호환성이 변할 수 있다고 경고한다. https://github.com/pixiv/three-vrm

[제안] 눈썹 올림/내림을 리그의 custom expression으로 별도 명명하고, 시선·머리·blink와 합성 시 실제 메시가 마스크와 충돌하거나 눈꺼풀을 관통하는지 확인한다. 규격 자체도 서로 겹치는 표현과 깜빡임의 조합이 메시를 깨뜨릴 수 있음을 설명한다. custom expression과 override의 적용은 구현에서 따로 검증한다. VRM 규격 문서 자체의 재배포 라이선스 정확값은 이번에 확인하지 못했으므로 not found. https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md

### 3.3 모션량과 가시성의 테스트 계측

[제안] 기존 보고서의 모션 예산을 재현 가능한 원자료로 바꾼다. 각 프레임의 머리 yaw/pitch/roll, 눈 각도, 눈썹 채널, 상태 변경을 별도로 보존한다. 회전은 rad로 환산한 최단 회전 거리를 쓰며 Euler 랩어라운드와 회전 결합 오차를 줄이려면 다음 쿼터니언 식을 사용한다.

$$d_j=2\arccos(\operatorname{clip}(|q_{j-1}\cdot q_j|,0,1)),\qquad B_H=\frac{\sum_{j=1}^{J}d_j}{W}.$$

q_j: 단위 머리 쿼터니언(무차원); d_j: 연속 두 표시 프레임 사이 최단 회전(rad); W: 실제 관찰시간(s); B_H: 누적 머리 각변위/초(rad/s). 눈에도 같은 방식 또는 yaw/pitch별 통계를 적용하되 머리와 별도 기록한다. 이는 본 실험의 구현식이고 인간의 안전한 머리 움직임 기준은 아니다.

$$B_b=\frac{\sum_{k\in brow}\sum_{j=1}^{J}|b_{k,j}-b_{k,j-1}|}{W},\quad
F=\frac{N_{\mathrm{onset}}}{W},\quad
D=\frac{\sum_j\Delta t_j \mathbf{1}[\exists k:|\Delta x_{kj}|>\epsilon_k]}{W}.$$

b_k는 눈썹 리그 채널(0~1 정규화), B_b는 누적 강도 변화/초(1/s); F는 모션 개시 수/초; D는 관찰시간 중 유의 움직임의 비율(0~1); Δt_j는 s; ε_k는 측정 잡음을 제거하는 채널별 rad 또는 정규화 강도 기준. 렌더 프레임 비용(ms)과 별개로 관리한다.

가시성 계측의 추가안:

$$V_k=\frac{A_{\mathrm{visible},k}}{A_{\mathrm{unoccluded},k}},\qquad
J_k=\frac{\|u_k(t_{\mathrm{peak}})-u_k(t_0)\|_2}{h_{\mathrm{face}}}.$$

A는 동일 카메라·표정 프레임에서 해당 부위의 화면 픽셀 면적(px²), V_k는 0~1 가시 비율(분모 0이면 NA), u_k는 눈썹 등 랜드마크 화면 좌표(px), h_face는 얼굴 높이(px), J_k는 상대 화면 이동(무차원). 머리·시선·눈썹의 의미 구분과 화면 해상도 변화에 대한 실험 도구이지 생리학적 법칙이 아니다. 눈썹 ROI 및 자극 단위는 VRM 사용자 정의 표현과 UIBVFED의 자극 제어 방식에서 착안했다. https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md ; https://doi.org/10.1371/journal.pone.0231266

모션 예산 후보(모두 제안): 0, 0.5, 1.0의 동일 리그 상대 강도; 정적 프레임과 짧은 단발성 전환(예비 250/500/1000 ms) 비교. 화면상 얼굴 높이 64/128/256 px 및 고정/이동 카메라 스트레스 시험. 제품의 정상 모드 값, 적절한 프레임 비용, 동작 지속시간이나 강도에 대한 공장 NPC 독립 자료는 not found. 후보 격자는 탐색 세트에서만 최적화하며 보류 검증에 누출시키지 않는다.

[확립: 접근성 참조] 웹 W3C WCAG 2.2의 Animation from Interactions(2.3.3, AAA)와 Media Queries의 prefers-reduced-motion, Xbox Accessibility Guideline 117은 기존 보고서에서 이미 다뤘으므로 중복 설명하지 않는다. 제품 시험에서 OS 설정 반영·수동 축소/off·필수 상태 텍스트를 각각 테스트하며, 감소된 모션을 개별 사용자에게 강제로 해제하도록 요구하지 않는다. 공개 규범은 특정 NPC의 각속도나 최적 표정을 정하지 않는다. https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions ; https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117

## 4. 공개 대회·기계 학습 벤치마크 — 용도 제한

[확립] 다음 자산은 얼굴 이미지 분류 또는 가림 처리에 관한 자료다. 인간 참가자가 마스크를 쓴 NPC의 작업 상태를 추론하는 행동 자료가 아니다.

| 자료 | 규모 및 획득 방법 | 권리·접근 | 활용 한계 및 알려진 결함 | URL |
|---|---|---|---|---|
| FER2013, ICML 2013 workshop/Kaggle. Goodfellow 등(2015), Neural Networks 64:59–63 | 48×48 grayscale, 7 클래스; 28,709 train, 3,589 public test, 3,589 private test(합계 35,887). 대회 페이지 5 파일 698.34 MB; 로그인 후 규칙 동의 | Kaggle competition rules 적용, 무조건 상업용 공개 라이선스 아님 | 분류기와 고정 보류 세트 구현 점검. 마스크/무마스크 사람 응답, RT 및 시간 변화 없음; 개별 배우의 완전한 분리 여부 not found. test.csv에는 평가용 정답이 없음 | https://www.kaggle.com/c/challenges-in-representation-learning-facial-expression-recognition-challenge/data ; https://doi.org/10.1016/j.neunet.2014.09.005 |
| Cheng Jiang, Md Rakibul Hasan, Tom Gedeon, Md Zakir Hossain (2023), IEEE DICTA, MaskTheFER 및 MaskedFER2023/MaskedCK+ | Mendeley Data v1, 원본에 마스크 합성한 2종과 눈 주변 crop 2종. GitHub의 datasets/src 및 evaluate.ipynb·train.py. 최종 압축 용량·버전별 이미지 수 직접 확인 not found | 데이터 페이지 CC BY 4.0, 코드 GPL-3.0; 원본 FER2013/CK+의 권리 및 모델 가중치 권리 별도 | 합성 마스크 누락, 위치/크기 오류 이미지 제거, CK+ 연속 프레임의 높은 유사성. README가 매 3번째 프레임 샘플링을 명시하지만 동일 인물 누출 방지 보장은 not found. 가려져 실패한 이미지 제거가 분모를 변경. 사람의 상태/RT 검증 불가 | https://doi.org/10.17632/sp3xssmzbg.1 ; https://data.mendeley.com/datasets/sp3xssmzbg/1 ; https://github.com/hasan-rakibul/MaskTheFER ; https://doi.org/10.1109/DICTA60407.2023.00069 |
| LFW-FER / M-LFW-FER, 저자 공개 저장소 | 논문 Face-mask-aware Facial Expression Recognition based on Face Parsing and Vision Transformer(2022)가 마스크 데이터 10,487장(negative 1,094, positive 5,413, neutral 3,980) 보고; GitHub 접근 | 학술/비상업 전용; 이미지 원본 조건도 확인; 압축 크기 not found | 라벨 3종 및 불균형, 합성 가림. 계산기 스트레스 시험 가능. 제품 자산이나 사람 6상태 검증 불가 | https://github.com/amrta-coder/LFW-emotion-dataset ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9645067/ |
| Sridhar Sola, Darshan Gera, ICVGIP 2022; 2023 arXiv, MSD-E | 142명, 실제 마스크/무마스크 1,960 이미지, PyTorch 구현 저장소 | 저자가 2022년 12월 자료 공개 중단 명시. 원자료 다운로드·데이터 이용 허가·용량 not found; 코드의 정확한 라이선스도 확인하지 못함 | 합성보다 실제 가림의 실패 유형을 검토할 논문 참조는 가능, 실제 공개 벤치마크로 계산하지 않음. 인간의 선택/RT가 아니라 모델 학습 자료 | https://github.com/SridharSola/MSD-E ; https://arxiv.org/abs/2304.03867 |

MaskTheFER의 재현 접근: 저자 README의 M-FER2013_cropped와 M-CK+_cropped를 논문 벤치마크로 사용하고, 원본/마스크/crop 중간 결과를 구분한다. MaskTheFace의 utils/aux_functions.py를 저자가 지정한 수정본으로 교체하고 crop.py를 실행하는 절차는 참고할 수 있다. 원본 권리와 의존성 및 가중치 가용성을 확인하기 전에는 제품에 코드를 통합하지 않는다. https://github.com/aqeelanwar/MaskTheFace ; https://github.com/hasan-rakibul/MaskTheFER ; https://doi.org/10.17632/sp3xssmzbg.1

[제안] 모델 분류 결과를 부가 QA로 사용할 경우 전체 원본 대비 성공 가림/검출률을 따로 계산한다.

$$R_{\mathrm{prep}}=\frac{N_{\mathrm{valid\ crop}}}{N_{\mathrm{source}}},\quad A_{\mathrm{cond}}=\frac{N_{\mathrm{correct}}}{N_{\mathrm{valid\ crop}}},\quad A_{\mathrm{all}}=\frac{N_{\mathrm{correct}}}{N_{\mathrm{source}}}=R_{\mathrm{prep}}A_{\mathrm{cond}}.$$

각 N은 같은 데이터 분할에 속한 이미지 수(개), 검출/가림/잘림 실패를 최종 정답 실패로 정의한 경우에만 마지막 항등식이 성립한다. 분모 0은 NA. 이 계측은 실패를 제외하여 정확도가 과대 평가되는 것을 방지하기 위한 본 보고서의 정의이다. 데이터가 불균형하면 클래스별 macro 평균도 계산한다. 원본-마스크 버전, 동일 배우, 동일 영상의 여러 프레임을 서로 다른 분할에 흩뿌리지 않는다. 공개 데이터의 상관 프레임 문제의 근거: https://github.com/hasan-rakibul/MaskTheFER

대회에서 가져올 원칙은 공개 개발 세트와 숨은 최종 평가 세트의 분리다. FER2013이 실제로 그 구조를 제공한다. 단, 이 대회의 순위나 이미지 정확도를 NPC 채택 판정에 사용하는 것은 금지한다. 사람을 대상으로 마스크 NPC의 이산 작업 상태를 겨루고 시행별 응답시간을 공개하는 경쟁·리더보드: **not found**. https://www.kaggle.com/c/challenges-in-representation-learning-facial-expression-recognition-challenge/data

## 5. (b,c) 응답시간 측정의 재현 패키지

| 자산 | 얻는 법·크기 | 권리 | 검증과 한계 | 출처 |
|---|---|---|---|---|
| jsPsych, Josh de Leeuw (2015), Behavior Research Methods 47:1–12; de Leeuw, Gilbert, Luchterhandt(2023), Journal of Open Source Software 8:5351 | GitHub/npm, plugins, examples, timeline. 동영상·이미지·키/버튼 응답 및 RT 기록. 설치 크기는 버전별 상이, 이번 미계측 not found | MIT | 독립 실험용 UI와 무작위 시험 진행에 사용. RT 로그만으로 실제 광학적 표시 시각 보장 불가. NPC 리그는 별도 렌더러 | https://github.com/jspsych/jsPsych ; https://doi.org/10.3758/s13428-014-0458-y ; https://doi.org/10.21105/joss.05351 ; https://www.jspsych.org/7.2/overview/timing-accuracy/ |
| David Bridges, Alain Pitiot, Michael R. MacAskill, Jonathan W. Peirce (2020), PeerJ 8:e9414, Timing mega-study | Black Box Toolkit으로 여러 실험 실행기/OS/브라우저를 시험. 원자료·실험 코드·분석 코드 OSF 공개 선언. 파일 목록·크기·개별 라이선스 직접 검증 not found | 논문 공개, OSF 파일 권리는 별도 | 광학·입력 타이밍 시험의 비교 설계. 소프트웨어·브라우저 버전과 시스템이 변경되면 숫자를 보장하지 않음 | https://doi.org/10.7717/peerj.9414 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7512138/ ; https://osf.io/3kx7g/ |
| Realistic precision and accuracy of online experiment platforms, web browsers, and devices (2021, Behavior Research Methods) | 온라인 플랫폼·브라우저·장치의 비교 논문. 이번 조사에서 별도 패키지 파일 위치/라이선스/크기 not found | 논문과 자료 구별 | 온라인 RT의 장치 의존 지연에 대한 외부 교차 점검 | https://doi.org/10.3758/s13428-020-01501-5 |

[조건부] Bridges 등은 특정 실험실 소프트웨어의 평균 시간 정밀도(정확도와 별개)가 1 ms 미만일 수 있으며, 당시 온라인 PsychoPy의 RT 정밀도는 비교된 브라우저들에서 4 ms 미만이었다고 보고한다. 일부 설정에서 의도한 200 ms 자극이 한 프레임 더 표시되어 216.7 ms가 된 사례도 설명한다. 온라인의 절대 시각 정확도가 낮을 수 있으므로 동일 장치에서 대조 조건을 비교하고 해당 연구 환경에서 직접 계측할 것을 권한다. https://doi.org/10.7717/peerj.9414 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7512138/

jsPsych의 타이밍 문서는 여러 과거 웹/실험실 비교 연구에서 10~40 ms 정도의 추가 RT 지연이 보고되었다고 설명한다. 다른 비교 연구는 시험 설정 평균 약 80 ms, 일부 설정 100 ms 정도의 응답 기록 지연을 보고한다. 서로 다른 환경의 수치이며 현재 제품에 대한 보정 계수 또는 보편적 범위가 아니다. https://www.jspsych.org/7.2/overview/timing-accuracy/ ; https://doi.org/10.3758/s13428-020-01501-5

[제안] 실제 사용 장치에서 다음을 계측한다.

$$RT^{log}_i=t^{log}_{input,i}-t^{log}_{onset,i},\quad
RT^{ref}_i=t^{ref}_{input,i}-t^{ref}_{visible,i},\quad
e_i=RT^{log}_i-RT^{ref}_i.$$

시간 단위는 ms, log는 실행기 단조 시계, ref는 독립 광학 표시 감지 및 입력 발생기 기준(동일 기준 시계). E_bias = median(e_i), jitter = IQR(e_i), p95_abs = percentile_95(|e_i|). 반복 수 n은 캘리브레이션 시행 수이며 참가자 수가 아니다. 자극의 마지막 프레임이나 디코딩 완료 시점을 시작으로 간주하지 않는다. 자산 프리로드, 실제 화면 표시와 입력 이벤트 수집, 포커스 이탈, 프레임 누락을 구분한다. 고정 화면과 높은 렌더 부하를 따로 시험하고 시간 오차가 예상 정책 차이와 비슷하면 RT 판정을 유보한다. 실험실 1 ms 수치를 TAKT 브라우저 게임에 옮기지 않는다.

## 6. (e) G104 자체 검증 — 재현 가능한 비교, 보류 사례, 실패 판정

### 6.1 외부 데이터 분석의 재현 레벨

[제안] 자료를 다음 네 단계로 승인한다. L0 링크만 확인; L1 공식 메타·권리·README 확인; L2 원시 파일 다운로드 및 해시/스키마·행 수 확인; L3 독립 코드로 논문 결과 또는 패키지 검증 결과 재현. 현재 Noyes L1(README 본문 포함), Cooper L1(공개 프로젝트 메타 및 논문 확인), Kim/Ikeda L0~L1(논문에서 자료 선언, 파일 미검증), UIBVFED·MaskTheFER·jsPsych L1. **L2/L3 원자료 재분석 완료는 이번 조사에서 not found.**

Noyes 데이터 반입 시 우선 시험할 불변 조건(제안):
- 원본 CSV MD5가 저장소 값과 일치하는지 확인. blank는 결측으로 유지.
- 실험 3의 상태 라벨·마스크 조건·참가자 그룹·표본 선택 규칙을 원문과 대조한다. 파일이 wide 형식이면 실제 컬럼이 뜻하는 것을 문서화한 뒤 long 형식으로 변환한다.
- 정답 범주와 참가자 선택이 모두 있으면 혼동행렬을 계산, 정답 여부만 있으면 대각선/정확도만, 참가자 평균만 있으면 해당 평균 통계만 재현한다. 존재하지 않는 개별 시행이나 RT를 복원하지 않는다.
- 출판 결과의 80.48%, 61.51%, 76.32%와 비교한다. 반올림에 따른 작은 차이는 기록하고 더 큰 차이는 결측/가중치/실험 분모를 추적한다. 허용 오차는 원문 보고의 자릿수에 따라 사전 명시한다.

출처: https://zenodo.org/records/4630777 ; https://doi.org/10.1098/rsos.201169

### 6.2 자체 자극의 독립 비교

[제안] 모든 조건은 동일 상태 이벤트와 같은 원본 자산·카메라·상태 노출 기회를 사용한다. 자극 파일명은 난수 ID로 하고 연구 가설·정답을 응답 화면에서 숨긴다. 연습에서만 부호 설명을 제공하고 본시험에서는 정답 피드백 없음. 미학적 호감도는 별도 측정한다.

| 실험 팔 | 마스크 | 단서 | 정적 정보 | 비교 목적 |
|---|---|---|---|---|
| U0 | 없음 | 기준 자세 | 없음 | 무마스크 식별 기준 |
| M0 | 있음 | U0와 동일한 원본 동작 | 없음 | 하안면 가림 차이 |
| U1 | 없음 | 후보 눈·눈썹·머리 | 없음 | 동작 일반 효과 |
| M1 | 있음 | U1과 동일한 후보 | 없음 | 마스크 조건 보상 |
| M1-g / M1-b / M1-h | 있음 | 각각 시선/눈썹/머리 단서만 제거 | 없음 | 단서 기여 및 상호작용 후보 |
| P0 | 있음 | 기존 제품 동작 | 상태 문자·아이콘·대상 | 실제 배포 기준판 |
| P1 | 있음 | 후보 추가 동작 | P0와 동일 | 작업 의사결정에 대한 증분 효과 |
| P2/P3 | 있음 | 모션 축소/정지 | P0와 동일 | 접근성·모션 제거에서 필수 정보 유지 |

정적 정보 없는 시험은 분리된 연구 환경에서만 한다. 실서비스의 긴급 상태에서 정적 정보 제거 실험은 하지 않는다. U0/M0/U1/M1은 원래 표현을 숨기는 정도만 바꾸고, 마스크 패턴·색 자체를 상태 단서로 쓰지 않는다. 모션 제거 시 표현이 정점의 정적 얼굴이 되는지 또는 중립 정지인지 기록하고 두 폴백을 혼합하지 않는다.

탐색 세트 A: 예비 6 상태 × 4 자산 × 2 카메라 조건 × 4 식별 핵심 팔 = 192 자극 조건. 동일 참여자에게 모두 반복하기보다 균형 불완전 블록으로 배정하고 순서를 고정 seed로 무작위화한다. 전체 자극 격자는 표본 크기나 통계적 검정력을 의미하지 않는다. 캐릭터와 참가자 분할을 먼저 정한다.

보류 세트 B: A에서 한 번도 쓴 적 없는 별도 캐릭터(예비 2종 이상), 새로운 공장 맵과 새로운 참가자를 사용한다. 예시: A에서 일반 반도체 맵 계약 요청과 자원 차단을 조정했다면 B에는 물류 창고의 도크 차단·운송 계약 승인을 배치한다. 실제 상태 의미는 바꾸지 않고 상황만 바꾼다. 동작 정책/상태 매핑/통계 스크립트/합격 계약을 B 공개 전에 해시로 잠근다. 신규 자산의 마스크 유무 두 버전이 하나의 원본에서 파생되었으면 반드시 같은 split에 둔다.

Noyes와 Kim의 상·하부 가림 비교, Cooper의 자극 균형, Ikeda의 무피드백은 이 설계의 직접 참고 자료다. https://doi.org/10.1098/rsos.201169 ; https://doi.org/10.1371/journal.pone.0263466 ; https://doi.org/10.1186/s41235-022-00400-x ; https://doi.org/10.1007/s12144-023-04344-3

### 6.3 혼동, 응답시간, 실제 플레이 결과

[제안: 집계 정의] 조건 c마다 다음 식을 사용한다.

$$N^c_{sj}=\sum_{i:c_i=c}\mathbf{1}[s_i=s,\hat{s}_i=j],\quad n_s^c=\sum_jN^c_{sj},\quad C^c_{sj}=N^c_{sj}/n_s^c.$$

s: 참 상태(6개), j: 답변(6개 상태 + unknown + timeout), N: 시행 수(개), C: 행 정규화 비율. 분모 0은 NA. 시간 초과/모르겠다는 별도 열이며 정답률 분모에서 빼지 않는다. 노출 자체가 실패한 시행 수 및 비율을 별도로 보고하고 실제 플레이 intention-to-treat 분석에서는 표시 실패도 실패로 취급한다.

$$A_{\mathrm{macro}}^c=\frac1K\sum_{s=1}^{K}C^c_{ss},\quad
A_{\mathrm{micro}}^c=\frac{\sum_s N^c_{ss}}{\sum_sn_s^c},\quad
P^c_s=\frac{N^c_{ss}}{\sum_r N^c_{rs}}.$$

K=6(본 예시), A_macro는 상태별 재현율의 산술평균, A_micro는 전체 시행 정답률, P_s는 해당 응답 범주의 정밀도. 분모 0 또는 누락 상태는 NA로 유지한다. 균등 6지선다에서 추측 기준은 1/6≈16.67%; unknown 선택을 포함한 다른 추측 모델에는 적용하지 않는다.

$$\Delta_M=A_{\mathrm{macro}}^{M1}-A_{\mathrm{macro}}^{M0},\quad
D_{\mathrm{gap}}=(A_{\mathrm{macro}}^{U0}-A_{\mathrm{macro}}^{M0})-(A_{\mathrm{macro}}^{U1}-A_{\mathrm{macro}}^{M1}).$$

Δ_M: 마스크 조건 후보 효과, D_gap: 가림 격차 변화(각 ×100 pp). D_gap 양수만으로 보상 성공 판정 금지: 무마스크 조건이 악화되어도 격차는 줄어들 수 있다. 네 팔의 절대 성능과 상태별 혼동을 함께 본다. 이 비교 방식의 근거는 마스크 유무 조작 연구와 자체 설계의 차이 정의다. https://doi.org/10.1098/rsos.201169 ; https://doi.org/10.1371/journal.pone.0263466

$$RT_i=t_{\mathrm{response},i}-t_{\mathrm{visible},i}\quad[\mathrm{ms}],\qquad S_c(\tau)=\frac{\sum_{i:c_i=c}\mathbf1[s_i=\hat{s}_i,RT_i\le\tau]}{n_c}.$$

n_c는 조건 c의 유효하게 노출된 전체 식별 시행 수(오답/시간 초과 포함). τ는 ms 단위 사전 지정 시간. 실제 노출 지연과 사용자의 판단 시간을 분리한다. 정답 RT의 중앙값/IQR/p90, 오답 RT의 중앙값과 수, 시간 초과율, 전체 시행의 제한시간 내 정답 비율 S_c를 각각 보고한다. 기준 타이밍 패키지: https://doi.org/10.7717/peerj.9414 ; https://github.com/jspsych/jsPsych

위험 혼동 및 플레이 결과:

$$R_{\mathrm{miss}}^c=\sum_{j\in J_{\mathrm{unsafe}}}C^c_{5j},\quad
R_{\mathrm{false}}^c=\frac{\sum_{s\ne5}N^c_{s5}}{\sum_{s\ne5}n_s^c},\quad
Q^c=\frac{N_{\mathrm{successful\ tasks}}}{N_{\mathrm{started\ tasks}}}.$$

J_unsafe는 S5가 실제로 긴급할 때 잘못된 비대응을 낳는 응답 집합(예비 S0, S1, timeout), R_miss는 긴급 시행 중 위험 혼동, R_false는 비긴급 시행 중 긴급 오분류, Q는 시작한 실제 과제 중 성공률. 실제 첫 행동 정확도, 잘못된 조작, 완료 시간(s), 중단과 불편감도 별개로 기록한다. 정의는 제품 판정 계약용이지 외부 논문이 검증한 수치가 아니다.

### 6.4 분석기 검증용 최소 합성 fixture (외부 실험 결과가 아님)

[제안] 분모·순서·timeout 처리 회귀 테스트에 다음 작은 행렬을 사용한다. 모든 행에 10 시행, K=3인 테스트 전용 가상 상태를 쓴다. 실제 G104의 정확도 추정이 아니다.

| 조건 | 참 상태 | 응답 A | 응답 B | 응답 C | unknown | timeout |
|---|---|---:|---:|---:|---:|---:|
| baseline | A | 7 | 2 | 0 | 0 | 1 |
| baseline | B | 1 | 6 | 1 | 1 | 1 |
| baseline | C | 1 | 1 | 7 | 0 | 1 |
| candidate | A | 8 | 1 | 0 | 0 | 1 |
| candidate | B | 1 | 7 | 1 | 0 | 1 |
| candidate | C | 2 | 0 | 7 | 0 | 1 |

기대값: baseline macro=micro=20/30=66.666…%; candidate=22/30=73.333…%, +6.666… pp. C가 긴급이고 A와 timeout이 위험하다면 miss는 baseline 2/10=20%, candidate 3/10=30%(+10 pp). 전체 평균이 올라도 긴급 상태 오류가 늘므로 이 fixture의 후보는 안전 제약을 통과하지 않는다. 이 산술값은 합성 표의 계산이며 외부 자료에 대한 수치가 아니다.

다음 코드는 fixture 재현과 자체 시험 CSV의 집계 예시다. 외부 Noyes/OSF 스키마를 임의로 가정하지 않는다. 실제 환경에서 실행하지 않았으므로 실행 결과 not found.

~~~python
import pandas as pd
import numpy as np

def evaluate(d, states, unsafe, urgent, horizon=5000, tau=1000):
    resp = states + ["unknown", "timeout"]
    assert not d.duplicated(["participant_id","trial_id"]).any()
    assert d["state"].isin(states).all()
    assert d["response"].isin(resp).all()
    assert d["exposure_valid"].isin([0, 1]).all()
    print("exposure:", d.groupby("arm")["exposure_valid"].agg(["sum","count"]))
    d = d[d.exposure_valid.eq(1)].copy()
    assert d.loc[d.response.ne("timeout"),"rt_ms"].notna().all()
    assert (d.loc[d.response.ne("timeout"),"rt_ms"] >= 0).all()
    d.loc[d.rt_ms.gt(horizon),"response"] = "timeout"
    d["correct"] = d.state.eq(d.response)
    for arm,g in d.groupby("arm"):
        counts = pd.crosstab(g.state,g.response).reindex(
            index=states,columns=resp,fill_value=0)
        den = counts.sum(axis=1)
        cm = counts.div(den.replace(0,np.nan),axis=0)
        diag = pd.Series({s:cm.loc[s,s] for s in states})
        macro = diag.mean() if diag.notna().all() else np.nan
        miss = cm.loc[urgent,unsafe].sum(min_count=len(unsafe))
        not_urgent = counts.drop(index=urgent)
        total = not_urgent.to_numpy().sum()
        false = not_urgent[urgent].sum()/total if total else np.nan
        print(arm,counts,cm,"macro",macro,"micro",g.correct.mean(),
              "urgent_miss",miss,"false",false)
        for s,z in g.groupby("state"):
            good = z[z.correct].rt_ms
            bad = z[~z.correct & z.response.ne("timeout")].rt_ms
            print(s,"n",len(z),"recall",z.correct.mean(),
                  "correct_rt_n",len(good),"median_ms",good.median(),
                  "IQR_ms",good.quantile([.25,.75]).tolist(),
                  "p90_ms",good.quantile(.90),
                  "wrong_rt_n",len(bad),"wrong_median_ms",bad.median(),
                  "timeout",z.response.eq("timeout").mean(),
                  "success_by_tau",(z.correct & z.rt_ms.le(tau)).mean())
    return None

# own normalized trial data (not the external data format)
# evaluate(pd.read_csv("trials.csv"),
#          ["S0","S1","S2","S3","S4","S5"],
#          ["S0","S1","timeout"],"S5")
~~~

実装上の改善点: 실제 타임아웃은 timestamp 결측과 명시 플래그가 일치해야 하고, 렌더 실패·탭 이탈·취소는 실験除外 사유별로 기록한다. 위 코드는 기술통계용이다. 참가자와 자산을 독립 시행으로 과대 계산하는 신뢰구간, 다중 비교 및 실제 게임 성공률 분석은 포함하지 않았다.

### 6.5 추정·판정 계약과 반증

[제안] 참가자 내 무작위 배정은 같은 참가자·장치의 비교를 지원한다. 정답 여부에는 참가자와 자산의 군집을 반영하는 혼합효과 또는 두 수준 재표집을 사용한다. 조건×상태 상호작용을 보고하고 새 자산에 대한 효과는 B에서 추정한다. 예시 모형:

$$\operatorname{logit}P(y_{pa}=1)=\beta_0+\beta_m M+\beta_u U+\beta_{mu}MU+\gamma_s+\eta_{sM}M+\eta_{sU}U+b_p+b_a.$$

M/U: 0/1 마스크/후보 동작 표시, β·γ·η: 로그오즈 계수(무차원), b_p와 b_a: 참가자·자산의 랜덤 절편. 반복 측정에 필요하면 랜덤 기울기와 사전 정의된 상호작용 추가. RT는 상태별 분포·정답/오답을 분리하고 계측 오차를 보고한다. Cooper 논문의 참가자/배우를 포함하는 혼합 모형은 실험 설계 참조이며 여기서 제안한 이진 logit 식은 그 논문의 계수를 옮긴 것이 아니다. https://doi.org/10.1186/s41235-022-00400-x

본시험의 사람 수는 파일의 행 수나 임의의 30명에서 결정하지 않는다. 탐색 참가자의 짝 차이 분산과 자산 변동·상태별 위험 사건의 수를 추정한 후 보류 세트 표본을 정한다. 예를 들어 짝 차이의 평균 d에 대한 간단한 정규근사에서 목표 차이 δ, 표준편차 σ_d(두 값 모두 같은 비율 단위), 제1종 오류 α, 검정력 1−β이면 n≈[(z_(1−α/2)+z_(1−β))σ_d/δ]^2. 이 근사는 독립 참가자의 연속 짝 차이에 대한 설계식으로, 군집·다중 상태·희소 사건을 고려한 최종 검정력은 별도 모의 검정이 필요하다. 현재 σ_d와 표본 수 확정값 not found.

| 판정 | 예비 계약(연구자 선택, 실제 제품 합의 필요) | 반증/유보 |
|---|---|---|
| M1−M0 | macro 차이 점추정 ≥ +5 pp 및 95% CI 하한 > 0 pp | 충분한 정밀도로 개선 없음 또는 악화 → 현재 부호 가설 기각; 넓은 CI → 미입증 |
| 위험 | S5 위험 혼동 및 비긴급 오경보 증가의 상한 ≤ 2 pp(예시 허용 여유) | 위험 악화가 여유를 초과하면 후보 기각; 상한 초과지만 확정 불가하면 안전 미입증 |
| 시간 | 실제 조건 P1과 P0의 정답 RT 중앙값 차이 CI 상한 < +200 ms 및 S(τ) 유지 | 빠른 오답 증가, 측정 오차가 효과와 비슷함, 지연 초과 → 재설계/유보 |
| 실제 과제 | P1의 첫 행동 정확도 또는 Q가 P0보다 개선되고 위험 제한 통과 | 인지 정확도만 오르고 실제 플레이 이득 없음 → 작업 상태 기능의 채택 근거 부족 |
| 모션 축소/off | P2/P3의 Q에 대해 사전 합의 비열등 여유(예시 2 pp), 필수 정보 누락 0 | 움직임을 켜야만 상태/대응을 알 수 있다면 접근성 실패 |
| 보류 B | A와 동일 정책·기준·분석 코드로 재검증 | B에서 효과 방향이 반전되거나 핵심 상태가 혼동되면 전이 주장을 폐기 |

수치들은 제품의 실측 보정값이 아니라 기존 보고서의 예비 판정 계약을 검증용으로 계승한 조사자 선택이다. CI가 0을 포함한다고 자동으로 동등하다고 결론 내리지 않는다. 판단 규칙·비열등 여유·다중 비교 보정·노출 실패 포함 규칙은 데이터 수집 전에 잠근다. 정적 정보를 제공하고 모션 축소를 지원할 근거: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 ; 전체 설계 맥락: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G104/webgpt.md

## 7. 재현물과 권리 원장(실제 코드 저장소에 대한 추가 변경이 아닌 산출물 제안)

| 산출물 | 필수 필드 | 완료 기준 |
|---|---|---|
| data_manifest | source_url, doi, version, sha256/md5, downloaded_bytes, license, allowed_use, prohibited_use, access_status, evidence_level | 메타와 실제 파일 일치, 라이선스 불명은 격리 |
| stimulus_manifest | source_asset_id, base_clip_id, mask_type, cue flags, rig_hash, camera, lighting, face_px, render_hash, split | 같은 원본의 변형은 동일 split, A/B 교집합 검사 |
| trial_log | participant_id(가명), trial_id, state, response, condition, first_visible_ms, input_ms, timeout, exposure_valid, mode, asset_id, map_id, build_hash | 정답 누출 방지, 중복/결측/무응답 검사 |
| timing_log | device, refresh_rate, browser/engine_version, visible_reference_ms, input_reference_ms, logged values, dropped frames | 독립 기준 대비 bias/jitter와 절대오차 |
| action_log | task_id, truth_state_version, required_action, first_action, success, elapsed_s, wrong_actions, quit/discomfort | 실제 행동을 얼굴 인식과 분리 |
| preregistration + analysis | split, seed, frozen policy, outcomes, thresholds, exclusion rules, code version, per-state confusion and RT | B를 열기 전에 고정, 실패·null 결과도 보존 |

[제안] 저장소 권리 원장의 unknown을 상업 사용 허용으로 바꾸지 않는다. Noyes 데이터(CC0), MaskTheFER 코드(GPL-3.0), three-vrm/jsPsych 코드(MIT), UFPR 학술 전용 자산처럼 층마다 다르게 관리한다. https://zenodo.org/records/4630777 ; https://github.com/hasan-rakibul/MaskTheFER ; https://github.com/pixiv/three-vrm ; https://github.com/jspsych/jsPsych ; https://web.inf.ufpr.br/vri/databases/ufpr-3dfe/

## 8. 한계 및 not found 원장

- 직접 일치하는 공개 데이터: 마스크 유무의 동일 animated NPC, 공장·물류 작업 상태 정답, 눈썹/시선/머리 분리, 무피드백 블라인드 상태 식별, 시행별 오답 범주와 RT, reduced-motion 및 실제 조작 성공이 모두 들어 있는 공개 벤치마크 — not found.
- 각도·강도·모션 예산과 상태별 정답률 간 함수, 보편적인 최대 각속도/움직임량, 얼굴 픽셀 높이의 보편 임계값, 한국어 작업 용어에서의 RT 보정값 — not found.
- Noyes README와 체크섬·CC0를 확인했지만 CSV 전체를 열지 못했다. Kim OSF 접근 실패, Cooper 프로젝트 메타 확인하였으나 개별 파일 확인 실패. Ikeda 및 Bridges 원자료 다운로드 미실행. UIBVFED·UFPR·MaskTheFER의 바이너리 파일을 받아 실험하거나 렌더링하지 않았다. 일부 PMC 원문 직접 열기는 브라우저 검사 페이지로 제한되어 검색 색인 원문과 출판사 페이지/저자 저장소를 교차 사용했다. 자료 패키지의 코드 실행·통계 재현 완료 — not found.
- 공개된 경쟁은 컴퓨터 비전의 평가 사례이고 작업 상태 전달 경쟁은 not found. 공개 얼굴 자산과 연구 참여자의 자료에 대한 배포·개조 권리를 일괄 보장하지 않는다.
- 상태 사전, 자산 수, 화면 크기 격자, 동작 지속시간, 실험 팔, 타이밍 목표, 안전 및 채택 여유는 명시적 지시가 아니라 조사자 설계이다. 현재 게임과 실험 참가자로 검증하지 않았다. 따라서 결과는 기존 보고서와 독립된 데이터·도구 반입 권고이지 G104 구현 승인이나 효과의 실증적 확인이 아니다.

**최종 판정:** 외부 자료·도구의 목적별 제한적 반입을 권고한다. Noyes의 공개 데이터는 분석기 회귀 검증 우선 후보, Kim/Ikeda/Cooper는 전이성 확인 후보, VRM/three-vrm은 렌더 제어 후보, jsPsych 및 timing mega-study는 계측 후보이다. 상태의 정확한 의미와 실제 플레이 이득의 입증은 프로젝트 자체 보류 시험에 남는다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 출처(최종 권고 표)

| ID | 무엇을 바꿀 것인가 | 출처 및 증거의 범위 |
|---|---|---|
| G104-D01 | 먼저 CC0 인간 식별 자료로 데이터 어댑터와 가림 조건 집계 재현 시험. 외부 감정 라벨은 작업 상태에 직접 매핑 금지 | https://doi.org/10.5061/dryad.2280gb5pq ; https://zenodo.org/records/4630777 ; https://doi.org/10.1098/rsos.201169 |
| G104-D02 | 선글라스/눈 단서 제거 팔과 마스크 팔을 나눠 가림 위치의 효과를 비교하고, 한국인·일본인 연구 차이를 전이성 경고로 사용 | https://doi.org/10.1371/journal.pone.0263466 ; https://doi.org/10.1007/s12144-023-04344-3 |
| G104-D03 | 같은 자산의 두 버전과 조건 균형 배정, 본시험 무피드백, 독립 자산 보류를 도입 | https://doi.org/10.1186/s41235-022-00400-x ; https://osf.io/57nfe/ ; https://doi.org/10.1007/s12144-023-04344-3 |
| G104-D04 | UIBVFED는 자극 강도/조명 후보, UFPR은 연구 전용 참조; 상업 배포 자산은 별도 확보 | https://doi.org/10.1371/journal.pone.0231266 ; https://ugivia.uib.es/uibvfed/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10540961/ ; https://web.inf.ufpr.br/vri/databases/ufpr-3dfe/ |
| G104-D05 | 리그의 눈/머리/눈썹·blink 값을 독립 기록하고 VRM 표현 충돌 및 가시성 시험 | https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/lookAt.md ; https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md ; https://github.com/pixiv/three-vrm |
| G104-D06 | FER 대회는 분할/분류 QA에만 쓰고 같은 배우·영상 프레임 누출과 crop 실패 분모를 점검 | https://www.kaggle.com/c/challenges-in-representation-learning-facial-expression-recognition-challenge/data ; https://doi.org/10.17632/sp3xssmzbg.1 ; https://github.com/hasan-rakibul/MaskTheFER |
| G104-D07 | 공개 중단 자료를 획득 가능 자료 목록에서 제외하고 코드/데이터/원본 이미지의 사용권을 별도로 관리 | https://github.com/SridharSola/MSD-E ; https://github.com/amrta-coder/LFW-emotion-dataset ; https://zenodo.org/records/4630777 |
| G104-D08 | jsPsych로 참가자 식별 시험을 만들고 광학/입력 기준 타이밍 검증, 같은 장치의 조건 비교, 오답 RT/timeout 포함 | https://github.com/jspsych/jsPsych ; https://doi.org/10.21105/joss.05351 ; https://doi.org/10.7717/peerj.9414 ; https://osf.io/3kx7g/ ; https://doi.org/10.3758/s13428-020-01501-5 |
| G104-D09 | 정적 대체·모션 축소/off를 독립 판정, 가려진 NPC 동작은 명시적 작업 상태 표시의 보조로 제한 | https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions ; https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 |
| G104-D10 | 최종 채택은 보류 NPC/맵/참가자의 상태별 혼동, 제한시간 내 정답, 실제 플레이 성공과 위험 오류로 반증. 직접 공개 증거는 not found | https://doi.org/10.1098/rsos.201169 ; https://doi.org/10.1371/journal.pone.0263466 ; https://doi.org/10.1186/s41235-022-00400-x ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G104/webgpt.md |
