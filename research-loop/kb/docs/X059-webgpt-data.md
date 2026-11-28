---
id: X059-webgpt-data
question_id: X059
domain: game-design
source: webgpt-data
title: 색상에 의존하지 않는 상태판
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #36 — 상태판 색상만으로 설비 정상·주의·위험을 전달할 때 발생하는 접근성 문제를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X059 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X059 연구보고서 — 색에 의존하지 않는 고밀도 공장·물류 지도: 재사용 가능한 데이터·시험 자산·코드

- 조사일: 2026-11-29 (한국 시간)
- 대상: TAKT 유형의 편집 가능한 공장·물류 맵에서 설비 운전, 재고, 경보를 색으로 구별하기 어려운 플레이어.
- 방법: 일반 채팅의 웹 검색과 원문 확인. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X059/webgpt.md (GitHub 플러그인으로 master의 원문 확인, 당시 blob SHA 9a9acb3c4b9a58e400459b687cbd9384edb184e1). 선행 보고서의 상태 사전·표준 해설·일반 실험 설계를 반복하기보다 다운로드 가능한 자산, 정답 및 라이선스, 검증의 경계를 보완한다.
- 조사 결과는 문헌/저장소 기반 자산 선정 및 시험 계획이다. 패키지 설치, 데이터 파일 내용의 직접 재계산, 실제 게임 렌더러 실행 및 참여자 시험은 수행하지 않았다.

## 0. 판정 요약

**우선 재사용할 자산은 서로 다른 종류의 근거 세 묶음이다.**

1. 실제 CVD(color vision deficiency, 색각 이상) 참가자의 탐색 성능: Hathibelagal의 2023 PLOS ONE 논문 및 Dryad의 XLSX. 색상쌍·채도 조건별 정확도와 반응시간을 분석할 수 있고, 채도 보정만으로 문제가 해결되지 않는다는 비교 근거가 된다. 다만 아이콘·글자 부호나 움직이는 공장 지도에서의 조치 성능은 검증하지 않는다. https://doi.org/10.5061/dryad.0vt4b8h49 ; https://doi.org/10.1371/journal.pone.0290782
2. 실패 패턴과 정답이 있는 기계 시험: Angerbauer 등의 CHI 2022 자료, W3C ACT test cases와 axe-core의 구현 결과. 사람의 주관적 라벨과 기계의 규칙 결과를 다른 종류의 정답으로 관리한다. https://doi.org/10.18419/darus-2608 ; https://doi.org/10.1145/3491102.3502133 ; https://www.w3.org/WAI/standards-guidelines/act/report/testcases/ ; https://www.w3.org/WAI/standards-guidelines/act/implementations/axe-core/
3. 개발 및 독립 재현 도구: Ubisoft Chroma(실시간 게임 화면 검수), DaltonLens-Python/libDaltonLens 및 Colorspacious(오프라인 모사 비교), Glasbey(팔레트 후보), jsPsych와 timing mega-study(사람 실험의 재현 및 시계 검수). https://github.com/ubisoft/Chroma ; https://github.com/DaltonLens/DaltonLens-Python ; https://github.com/DaltonLens/libDaltonLens ; https://github.com/njsmith/colorspacious ; https://github.com/lmcinnes/glasbey ; https://github.com/jspsych/jsPsych ; https://osf.io/3kx7g/

**기각의 기준은 팔레트의 보기 좋은 정도가 아니라 치명적 상태의 혼동이다.** 공개 자산에 합격한 것만으로 사용자 접근성을 인정하지 않는다. 본 제품의 엔진 정답과 화면을 동결한 뒤 실제 CVD 사용자에게 A(색만) 대 B(동일 색 + 의미가 고정된 아이콘·문자)를 무작위 비교해야 한다. 치명 혼동이 남으면 버전을 기각한다. XAG 103은 모사 필터를 실제 CVD 플레이어 시험의 대체로 쓰지 말라고 명시한다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

공개되어 있으며 실제 CVD 사용자의 첫 응답·시간·정답·실제 조치까지 들어 있고, 공장/물류 지도에서 위 A/B를 직접 대조한 표준 데이터 또는 경쟁 벤치마크: **not found**. 따라서 본 연구가 제공하는 것은 재현의 부품과 시험 설계이며 TAKT 효과크기 자체가 아니다.

## 1. 조사 범위와 자산 분류

전제: 실제 엔진의 정답 상태(설비별 운전 상태, 품목별 재고 및 필요량, 경보 심각도·확인·해제, 이벤트 시각)를 읽고 화면과 연결할 수 있다고 가정한다. 현재 게임의 화면, 렌더러, 상태 enum, 참여자 로그는 제공되지 않았다. 웹 UI인지 네이티브 게임인지 확정하지 않고 도구를 분기한다. 게임의 수치 및 배속을 외부 자료의 물리 보정값으로 오해하지 않는다.

| 분류 | 재사용할 수 있는 것 | 재사용할 수 없는 것 |
|---|---|---|
| N 규범 | 웹 기준의 수치와 명시된 검사 요구 | 게임 전체 적합성 인증, 실제 사용성 성공률 |
| G 규범 예제 정답 | ACT의 passed/failed/inapplicable | 사용자의 실제 상태 의미 응답 |
| H 사람 데이터 | 해당 참가자의 관측 정확도·시간·의견 | 다른 지도/상태/기기에서의 효과크기 |
| R 재현 패키지 | 데이터 처리 방법·실험 도구·자극 형식 | 실험을 수행하지 않고 도출한 결과 |
| M 모사 코드 | 지정 색각 모델의 입력→출력, 반복 가능한 스크린샷 | 개별 사용자의 색 지각·보상 전략 |
| X 사례·게임·잼 | 구현의 비교 사례·혼잡한 화면의 스트레스 자산 | 정답이 있는 임상/행동 시험 |
| P 자체 후보 | TAKT 전용 정답·실험 계획·판정 계약 | 기존에 측정된 성능이라는 주장 |

근거 수준: [확립-규범] 표준 자체가 정의한 요구, [관측] 특정 연구의 결과, [관행] 권장 도구/개발 지침, [조건부] 이전 결과의 전이·모사 가정·한계, [제안] 이번 연구의 시험 또는 도구 선택. ACT가 정보 제공용 부분 검사라는 원전: https://www.w3.org/WAI/standards-guidelines/act/rules/about/ . 게임 가이드의 성격: https://learn.microsoft.com/en-us/xbox/accessibility/guidelines .

검색에는 color vision deficiency visual search raw data, CVD paper figures crowdsourcing data, colorblind game simulator source, ACT test cases, contrast checker implementation, eye tracking CVD dataset, experimental timing reproducibility, game jam accessibility 등을 사용했다. 원 논문/저자 사이트·공식 저장소·규격·데이터 기탁 페이지를 우선했다. 파일이 내려받을 수 있다고 표시된 경우와 실제 파일 바이트를 받아 열어 확인한 경우를 구분하며, 이번에는 후자를 수행하지 않았다. 라이선스는 확인 가능한 데이터/코드 단위로 적고, 이미지·제3자 자료 권리가 불명확하면 재배포하지 않는다.

## 2. 새로 찾은 사람 행동 데이터

### 2.1 D01 — 실제 CVD 참가자 시각 탐색: Dryad 2023 (가장 우선)

[관측] Amithavikram R. Hathibelagal (2023), “The impact of display saturation on visual search performance in congenital colour vision deficiency,” PLOS ONE 18(9), e0290782. 논문 원문: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0290782 ; DOI https://doi.org/10.1371/journal.pone.0290782 . 데이터: Hathibelagal (2023), “Raw data of visual search parameters of individuals with normal trichromacy and colour vision deficiency,” Dryad, https://doi.org/10.5061/dryad.0vt4b8h49 .

| 항목 | 확인 내용 |
|---|---|
| 획득 | https://datadryad.org/dataset/doi%3A10.5061/dryad.0vt4b8h49 의 Raw_datasheet_CVD_search.xlsx 다운로드. 2023-08-30 공개 버전 |
| 크기 | 파일 64.61 KB, 두 시트(색각 이상, 정상 삼색각); 데이터 기탁 설명 기준 |
| 라이선스 | Dryad 데이터는 CC0 정책; 논문은 별도의 공개 접근/저작권 표시를 따름. https://datadryad.org/help/requirements/files ; https://dev.datadryad.org/help/guides/reuse |
| 참가자 | CVD 15명(8 deutan, 7 protan, HRR 검사), 정상 삼색각 10명 |
| 자극 | 15개 색상쌍 × 각 4장 × 채도 3조건 = 참가자당 계획 180개 자극; 색 보정 모니터에서 PsychoPy 실험 |
| 시간 | 목표 지시 3초; 이미지 최대 3초 노출; 정답 RT와 정확도, 성능지수; 논문 Methods |
| 원시성 | 파일 설명상 참가자·색상쌍·채도별 정확도, RT, RT SD, 지수. 모든 단일 클릭·오답 방향이 포함된 이벤트 로그로 간주하지 않음 |
| 출처 | https://doi.org/10.5061/dryad.0vt4b8h49 ; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0290782 |

논문에서 보고한 원래 이미지 조건의 시각 탐색 성능지수(평균, SD)는 정상군 77.76 (16.32), CVD군 45.71 (18.95), 집단 비교 p=0.001이다. CVD군의 고채도 조건 평균은 47.43 (20.07)이며 원래 이미지와 전체 차이는 유의하지 않았다(p>0.05). 일부 적색 조합에서는 protan군의 개선이 보고된다. 단위는 퍼센트 정답률/초이다. 출처: https://doi.org/10.1371/journal.pone.0290782 ; https://doi.org/10.5061/dryad.0vt4b8h49 .

성능지수의 구현 정의(논문의 정의를 정리):

$$ PI_{p,c,s}=A_{p,c,s}/RT_{p,c,s} $$

- p: 참가자 ID; c: 색상쌍; s: 채도 조건.
- A: 해당 조건의 정확도(0~100의 % 수치).
- RT: 그 조건의 올바른 응답시간 평균(초).
- PI: %correct/s. A를 0~1로 쓰면 값이 100배 달라지므로 단위를 명시한다.
- RT가 결측이면 PI도 미정의다. 결측을 0초 또는 완전 성공으로 치환하지 않는다.

**재사용할 분석:** 두 시트를 길게 펼쳐 참가자 단위로 원본 대비 고채도 차이, 색상쌍별 및 deutan/protan별 분포를 재현한다. 저자가 공개한 Figure 4~6의 근사 재현을 먼저 검수하고, 우리의 파일럿에서 팔레트만 바꾸는 비교 팔의 설계 참고로 삼는다. 저자의 집계 방식과 분모를 확인할 수 없다면 새로 계산한 값을 원 논문의 재현값으로 주장하지 않는다.

**알려진 한계/결함:** 기탁 문서에서 정답일 때만 RT를 수집하고, 오답/시간 초과 RT와 일부 대응 정확도·PI 셀도 n/a로 기록한다고 설명한다. 셀 단위 자료만으로 오답의 실제 응답 클래스, 시간 초과와 오답의 구별, 전체 기회에 대한 타임아웃률을 복원할 수 있다는 증거: not found. 블록 안 이미지는 무작위지만 블록 순서는 저채도→원본→고채도로 고정되었다. 따라서 순서/학습 효과와 채도 효과의 완전 분리는 어렵다. 논문도 이미지 난이도와 휘도 대비 변화가 균일하지 않은 점을 한계로 든다. https://doi.org/10.5061/dryad.0vt4b8h49 ; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0290782

**전이 판정:** 직접 관련된 CVD 탐색 자료이나, 정지 자연 이미지에서 색이 다른 목표를 찾아 클릭하는 과제다. 복합 상태, 아이콘 해석, 움직이는 트럭/NPC, 경보의 의미와 확인/해제, 실제 조치 성과는 검증하지 않는다. 고채도의 비유의 결과는 효과 없음의 증명도 아니다. 우리의 채도 수치/팔레트에 그대로 이식하지 말고 실제 사용자 결과로 보정한다. 모든 자극 파일·원본 이미지의 상업적 재사용 권리, 단일 시행 raw 로그 및 실험 전체 실행 코드: not found. 이번에는 데이터 기탁 설명과 논문을 확인했으며 XLSX 실제 열람/수치 재계산은 미수행.

### 2.2 D02 — CHI 2022 논문 그림 접근성의 대규모 평가 데이터

[관측] Katrin Angerbauer, Nils Rodrigues, Rene Cutura, Seyda Öney, Nelusa Pathmanathan, Cristina Morariu, Daniel Weiskopf, Michael Sedlmair (2022), “Accessibility for Color Vision Deficiencies: Challenges and Findings of a Large Scale Study on Paper Figures,” ACM CHI 2022, article 134, 23 pp. https://doi.org/10.1145/3491102.3502133 ; 저자 페이지 https://visvar.github.io/pub/angerbauer2022accessibility.html ; 공개 논문 https://visvar.github.io/assets/pdf/angerbauer2022accessibility.pdf .

| 항목 | 확인 내용 |
|---|---|
| 획득 | DaRUS, https://doi.org/10.18419/darus-2608 ; https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-2608 ; 파일별 README 및 데이터 다운로드 |
| 라이선스 | 기탁 메타데이터 CC BY 4.0, V1.0; https://b2find.eudat.eu/dataset/31156dd8-2e55-5829-be66-427cf7387f11 |
| 크기 | 1,710 원본 그림; 연구자 초기 분류 210장, 크라우드 평가 1,500장 × 4 모사 = 6,000 변형, 200 crowdworker, 약 30,000 평가. 파일 포맷 TSV, XLSX, SVG, PNG, MP4, HTML, Markdown; 총 다운로드 크기의 직접 확인: not found |
| 데이터 | 익명화 평가, 접근성 문제/도움이 되는 특징, 자유 기재 의견, 집계·보충 자료. 개별 자산 권리는 별도 |
| 결과 | 저자 요약에서 약 60% 그림이 접근 가능하다고 평가됨; CVD 모사 그림에 대한 평가이지 실제 사용자 과제 정답률 아님 |
| 출처 | https://visvar.github.io/pub/angerbauer2022accessibility.html ; https://doi.org/10.18419/darus-2608 ; https://visvar.github.io/assets/pdf/angerbauer2022accessibility.pdf |

**재사용 가치:** UI 캡처를 사람이 평가할 때 쓸 문제 라벨 사전, 시각 자극 유형 분류, 주관적 접근성 점수의 분포를 얻는 데 유용하다. 다음은 논문 Figure 1을 참고한 TAKT 적용안이다. 구체 부호와 임계값은 우리 제안이지 논문 검증값이 아니다.

| 공개 평가의 문제 유형에서 얻는 힌트 | TAKT의 검사 자산 후보 |
|---|---|
| 낮은 명도 대비, 가는 형태/작은 표식 | 최소 줌, 흐릿한 배경 및 작은 설비 아이콘의 원본과 모사 캡처 |
| 강조 대상이 눈에 띄지 않음 | 많은 정상 설비 사이의 긴급 경보, 화면 가장자리 이동 |
| 색 구별이 어렵거나 정보 손실 | 같은 색으로 보이는 고장/가동, 부족/충분, 확인/해제 쌍 |
| 텍스트·순서·텍스처의 보조 역할 | 동일 엔진 상태에서 중복 부호 없는 팔과 있는 팔, 배경/줌 교차 |

출처: https://visvar.github.io/assets/pdf/angerbauer2022accessibility.pdf . **중요 결함/한계:** 논문 §5.2.3에서는 라벨에 단일 gold standard를 두지 않아 노이즈 통제가 어렵다고 보고한다. §5.3.1은 실제 또는 가능성이 있는 CVD 참여자 8명의 데이터로 별도 유형별 패턴을 검출하기에는 부족하다고 밝힌다. 정상인의 모사 평가를 실제 CVD 응답과 동일하게 간주해서는 안 된다. 정적 논문 그림의 평가자는 조치를 선택하지 않는다. 이를 색각 환자별 성능 학습 데이터나 자동 통과 정답으로 쓰지 않는다. https://visvar.github.io/assets/pdf/angerbauer2022accessibility.pdf .

평가자 불일치는 삭제하지 말고 보존한다(제안). 이미지 j에서 라벨 k를 선택한 평가자 수를 n_jk, 유효 평가자 수를 n_j라 두면 비율 r_jk=n_jk/n_j이며 무차원이다. 여러 라벨을 허용하므로 k에 대한 합이 1일 필요는 없다. 예를 들어 '색을 구별할 수 없음'의 높은 동의율은 인간 시험의 우선 후보를 뜻할 뿐, 자동 기각 기준이나 실제 오류율을 뜻하지 않는다.

### 2.3 D03 — VIS30K: 혼잡한 정적 시각 자료의 원천

Jian Chen, Meng Ling, Rui Li, Petra Isenberg, Tobias Isenberg, Michael Sedlmair, Torsten Möller, Robert S. Laramee, Han-Wei Shen, Katharina Wünsche, Qiru Wang (2021), IEEE Transactions on Visualization and Computer Graphics 27(9), 3826–3833, “VIS30K: A Collection of Figures and Tables From IEEE Visualization Conference Publications.” https://doi.org/10.1109/TVCG.2021.3054916 ; https://arxiv.org/abs/2101.01036 .

- 얻기: https://visimagenavigator.github.io/getStarted.html 에서 검색/메타데이터 및 IEEE DataPort 링크(https://ieee-dataport.org/2494) 확인. 논문 원판 29,689장, 웹 안내판에는 31,481장이라고 표기하고 있어 버전 구분이 필요하다. 웹 안내판은 추출 CNN용 10K 학습/3K 검증 세트도 안내한다. https://visimagenavigator.github.io/getStarted.html ; https://doi.org/10.1109/TVCG.2021.3054916
- 라이선스: 전체 그림의 상업적 재배포/게임 번들 포함 권리는 not found; 논문 그림별 권리와 저장소 이용조건을 확인할 것. 조회 및 내부 시험 후보 생성과 상업 배포를 구별한다.
- 활용: 레이아웃 유형·과밀한 범례·선과 색 구분·지도형 그림에 대한 모사 검사기 스트레스 자산 후보. D02와는 관련 있지만 전체 VIS30K가 CVD 평가 라벨을 갖는 것은 아니다.
- 결함: 논문과 웹사이트의 규모 차이는 관측 가능한 버전 불일치로 기록한다. 데이터 추출·선별에 의존하며 실제 게임 화면/응답 데이터가 아니다. 고정된 논문 그림이 이동 카메라·화면 겹침·업데이트 지연을 대표할 수 없다. 해당 판의 중복/오추출률 및 다운로드 크기 not found. https://visimagenavigator.github.io/getStarted.html ; https://arxiv.org/abs/2101.01036

### 2.4 D04 — EToCVD / ETFP: 시선 고정 자료 (조건부, 보류)

저자 공개 데이터의 기관 저장소 설명: https://apeiron.iulm.it/handle/10808/50144 . ETFP(Eye-Tracking and Fixation Points) 중 EToCVD는 정상 색각 8명과 CVD 8명(3 deuteranopia, 5 protanopia)의 시선 좌표·fixation map·영상 자료를 수록한다고 설명한다. 연관 논문 “Image Content Enhancement Through Salient Regions Segmentation for People With Color Vision Deficiencies,” i-Perception (2019), https://doi.org/10.1177/2041669519841073 ; https://journals.sagepub.com/doi/10.1177/2041669519841073 . 논문은 약 90개의 이미지와 적녹 대비에 초점을 둔 실험, 청황 유형 참가자 부재를 설명한다.

- 얻기: 기관 레코드에서 ETFP/EToCVD를 찾는 경로까지 확인. 직접 열기 403, 원 파일 다운로드 및 기탁 저자 전체·버전/DOI·라이선스·압축 용량: not found. 이 상태에서는 자동 수집 또는 통합을 추천하지 않는다.
- 할 수 있는 검증(조건부): 목표 영역에 시선이 머무는 위치와 시간의 분석 방법 참고, 화면의 시각적 주목 가능성에 관한 가설.
- 못하는 검증: 시선이 향했다는 사실은 설비 상태를 정확히 해석하거나 조치했다는 뜻이 아니다. 적녹 중심 작은 표본 및 정지 영상은 전체 CVD나 복합 공장 지도 대표가 아니다. https://journals.sagepub.com/doi/10.1177/2041669519841073
- 판정: 권리/파일 확보 후 탐색 연구에만 사용. 사용자 과제의 정답과 RT 자료로 대체 금지.

### 2.5 기존 문헌의 공개 패키지 재검토

선행 보고서에서 Jiang, Arunkumar, Bryan (2026), IEEE TVCG 32(1), 703–713, “The Hue-Man Factor: An Empirical Evaluation of Visualization Perception and Accessibility Across Color Vision Profiles” (https://doi.org/10.1109/TVCG.2025.3634261 ; https://pubmed.ncbi.nlm.nih.gov/41289094/ ; OSF https://osf.io/ymucn/)을 이미 검토했다. 이번 시각에서는 이를 중복 분석하지 않는다. 실제 파일별 라이선스와 trial-level 정답·응답 제공 여부는 이번에도 직접 검증하지 못했으므로 not found, 참고 후보로만 유지한다. 기존 연구의 게임 조사/실험에서 공개되지 않은 raw 플레이 로그를 임의로 합성하여 기존 데이터라고 부르지 않는다.

## 3. 공개 규범을 실행 가능한 검사 자산으로 바꾸기

### 3.1 N01 — 시드 출처 및 적용 범위 확인

| 자료 | 획득·크기·라이선스 | 검증 범위와 제한 |
|---|---|---|
| WCAG 2.2 | W3C 공개 Recommendation 2024-12-12 고정판 https://www.w3.org/TR/2024/REC-WCAG22-20241212/ ; 해설 https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; HTML 문서이며 배포 바이트 크기 not found. W3C 저작권 체계 https://www.w3.org/copyright/ | 1.4.1(A) 색 외 단서, 1.4.3(AA) 텍스트 4.5:1/큰 텍스트 3:1, 1.4.11(AA) 관련 비문자 그래픽 및 UI 3:1. 웹 기준으로 한정, 공장 지도 실험 정답 아님 |
| Xbox XAG | 시드 https://learn.microsoft.com/gaming/accessibility/guidelines 는 직접 열기 실패, 공식 https://learn.microsoft.com/en-us/xbox/accessibility/guidelines 에서 V3.2(2023-06-08) 확인. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; 문서 및 예시 자산의 별도 오픈소스/재배포 라이선스, 용량 not found | 일반 크기 중요 요소 4.5:1, 큰 요소 3:1, 고대비 모드 7:1 목표. 예시 게임 화면/스코핑 질문을 검수 항목으로 이용. 법적 인증·사람 시험 데이터 아님 |
| Section 508 | https://www.section508.gov/create/making-color-usage-accessible/ 직접 확인. 교육 HTML 문서 및 예시 이미지, 시험 원자료/개별 이미지 재배포 라이선스와 총 크기 not found | 색만 의존하지 않는 정보/대비 점검 교육 자료. 해당 법령 적용 여부나 제품 적합성 별도 |
| Steamworks Color Alternatives (신규 보완) | https://partner.steamgames.com/doc/accessibility_features?l=english&language=english ; 공개 지침, 데이터 라이선스·용량 not found | 태그를 위한 비색상 대안·개별 색 변경 권고. 전체 화면 필터만 의존하지 말라는 권고. 실제 성능 또는 인증 레이블이 아님 |

WCAG 1.4.1의 예제에서는 색 이외에 형태 또는 문자를 쓰는 방법을 설명한다. XAG 103의 Grounded 재료 부족 사례는 수량·필요량과 경고 부호를 함께 표시하므로, 우리 창고/배치 재고 과제의 구체 검사 사례로 전이할 수 있다. 이 화면 캡처 자체를 게임 에셋으로 재배포하지 않고 사례를 참고해 자체 그림을 제작한다. https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

### 3.2 G01 — W3C ACT 기계 판정 벤치마크 (선행 보고서의 도구를 실제 자산 단위로 확장)

- W3C ACT Rules Format 1.1, Recommendation, 2026-02-05: https://www.w3.org/TR/act-rules-format-1.1/ .
- 획득: https://www.w3.org/WAI/standards-guidelines/act/report/testcases/ 의 Test Cases JSON 링크. 항목에 testcaseId(수정되면 바뀌는 해시), url, expected, ruleId, ruleName, rulePage, ruleAccessibilityRequirements가 있다. expected는 passed, failed, inapplicable 중 하나이다. 페이지의 JSON 예시 count=1,132는 포맷 설명용 수치로, 조사일 전체 최신 건수라고 인용하지 않는다. 실제 현재 JSON 전체 건수·바이트와 SHA: not found(다운로드 미수행).
- 우선 추출: afw4f7(Text has minimum contrast) https://www.w3.org/WAI/standards-guidelines/act/rules/afw4f7/ ; 09o5cg(Text has enhanced contrast) https://www.w3.org/WAI/standards-guidelines/act/rules/09o5cg/ .
- 라이선스: JSON 포맷 예시가 가리키는 ACT-Rules Community의 W3C Software and Document Notice and License https://act-rules.github.io/pages/license/ 는 고지 보존 조건의 복제/수정/배포를 허용한다. W3C 자체 시험 세트에는 별도 BSD/W3C 시험 세트 정책이 있으므로 각 다운로드의 고지를 우선 확인할 것. 변형한 테스트로 원본 W3C 인증을 주장하지 않는다. https://www.w3.org/copyright/test-suites-licenses/
- 한계: 기술별 부분 검사이며 규범 자체와 동일하지 않다. HTML 예제에서 화면 색상 대비를 계산할 수 있어도 WebGL의 동적 경보 가림, 텍스트 이해, 위험 조치 오류는 정답에 없다. https://www.w3.org/WAI/standards-guidelines/act/rules/about/

### 3.3 G02 — axe-core (Deque Systems)와 공개 비교 리포트

획득: https://github.com/dequelabs/axe-core ; npm install axe-core. 라이선스 MPL-2.0, 종속 구성요소의 고지 별도. https://github.com/dequelabs/axe-core/blob/develop/LICENSE ; https://github.com/dequelabs/axe-core/blob/develop/README.md . 설치본 크기/확정할 버전: not found(본 환경에서 설치하지 않음).

**공개 측정 결과의 구체 사례:** W3C의 https://www.w3.org/WAI/standards-guidelines/act/implementations/axe-core/ 에서 직접 열린 스냅샷은 axe-core 4.10.2, 결과 갱신 표시 2023-11-02였다. 검색 결과의 다른 캐시에는 더 새로운 버전이 나타나므로 버전을 혼용하지 않는다. 직접 열린 결과 기준 최소 대비 32예제 중 25건 판정 가능, 7건 cannot tell; 강화 대비 34예제 중 27건 판정 가능, 7건 cannot tell. 규칙에 일관적인 결과와 검사 가능한 전체 예제 비율은 다르다.

$$ Coverage=\frac{n_{determinate}}{n_{eligible}} $$

여기서 n_eligible은 고정된 공식 판정 대상 예제 수(건), n_determinate는 도구가 expected와 비교 가능한 판정을 반환한 수(건). 위 보고서의 coverage는 계산상 25/32=78.125%, 27/34≈79.41%이다. 도구의 탐지 정확도, 실제 사용자 성공률과 다른 양이다. 기대 결과와 실제 결과의 혼동행렬은 별도로 저장한다. 출처: https://www.w3.org/WAI/standards-guidelines/act/implementations/axe-core/ .

알려진 결함: color-contrast 검사 코드의 메시지에는 배경 이미지·그라디언트·겹침·알파·부분 가림 등에서 대비를 결정할 수 없는 경우가 나열되어 있다. 2025년 보고된 textarea 배경 판정 문제(#4947)는 수정 이력과 함께 확인된다. 이는 현재 모든 버전에서 결함이 지속한다는 주장이 아니다. https://github.com/dequelabs/axe-core/blob/develop/lib/checks/color/color-contrast.json ; https://github.com/dequelabs/axe-core/issues/4947 . 따라서 브라우저 HUD/목록/계약 패널이 HTML이면 적용하되 게임 캔버스는 별도의 픽셀/렌더 시험으로 다루며 incomplete는 PASS가 아니다.

## 4. 색각 모사, 팔레트 및 중복 부호용 오픈소스

선행 보고서는 Color Oracle, Edge/Chrome 개발자 도구, CCA를 이미 제시했다. 아래는 코드 단위로 재현 또는 실제 게임 화면 검수가 가능한 추가 자산이다. 배포 크기는 버전별로 달라지는 코드 프로젝트에서 검증되지 않은 숫자를 적지 않는다.

| ID / 도구 | 얻는 방법 / 라이선스 / 규모 | 할 수 있는 검증 | 못 하는 검증 / 알려진 제한 |
|---|---|---|---|
| M01 Ubisoft Chroma | https://github.com/ubisoft/Chroma ; https://github.com/ubisoft/Chroma/releases 에서 v1.0.0, 2025-11-21, Windows 설치 파일 19.8 MB, 소스 ZIP/TAR. Apache-2.0, THIRDPARTYNOTICES.txt 확인 | 게임 엔진 외부의 화면을 실시간으로 모사하고 문제 프레임 캡처, protanopia/deuteranopia/tritanopia; 프로젝트가 최대 60 FPS 지원 주장 | 실측 FPS·정확도 독립 검증 not found. Windows 설치 파일을 macOS/WSL에서 그대로 실행 가능하다고 가정 금지. CMake/구형 CPPWinRT 오류 C2039 알려짐. 모사는 사람 시험 아님. https://github.com/ubisoft/Chroma |
| M02 DaltonLens-Python | https://github.com/DaltonLens/DaltonLens-Python ; pip install daltonlens, MIT. 저장소에 tests, research, resources; 3개 모사 모델 구현, 설치 용량·시험 개수 not found | 동일 PNG의 Viénot 1999, Brettel 1997, Machado 2009 결과 비교, 심각도·모델별 민감도 분석 | 실제 개인 지각이나 동적 게임 반응을 예측하지 않음; 브라우저판은 Pyodide이며 큰 이미지에서 느리고 64-bit 브라우저만 시험되었다는 안내. https://daltonlens.org/colorblindness-simulator |
| M03 libDaltonLens | https://github.com/DaltonLens/libDaltonLens ; .c와 .h 2개 핵심 파일을 받아 빌드, public-domain 구현(저장소 LICENSE 참조). 바이트 not found | 의존성 없는 C의 오프스크린 이미지 시험, Brettel/Viénot 알고리즘 비교, native CI | 두 모델만 명시; Python의 Machado 결과와 항상 일치하지 않는다. 상이한 알고리즘을 버그로 판정하지 말 것. |
| M04 Colorspacious | https://github.com/njsmith/colorspacious ; pip install colorspacious ; MIT, NumPy 의존; Machado 3가지 CVD 유형/심각도 0~100 지원; 배포 바이트·테스트 수 not found. https://colorspacious.readthedocs.io/en/latest/reference.html ; https://colorspacious.readthedocs.io/en/latest/overview.html | 선형화/색공간 변환·모사 색 간의 거리 계산, 서로 다른 구현에서 동일 입력의 회귀 비교 | out-of-gamut 및 색공간 변환/클리핑 처리 명시 필요. 심각도 값은 모사 파라미터이지 실제 참가자의 진단이나 상태 혼동률이 아님 |
| M05 Glasbey | https://github.com/lmcinnes/glasbey ; pip install glasbey (MIT), https://pypi.org/project/glasbey/ ; 문서의 예제 12색·확장 15색은 규모 예시, 보장 가능한 상태 수나 설치 용량은 not found | 주어진 수의 범주색, 기존 색 확장 및 CVD 모사에 따른 후보 팔레트 생성 | 기본 colorblind_safe는 경미한 CVD를 가정, 심각도 0~100 별도 지정; 일반 색각과의 구별성이 떨어질 수 있고 모든 사용자를 보장하지 않는다고 명시. https://glasbey.readthedocs.io/en/latest/color_vision_deficiency.html |
| X01 Lucide 아이콘 | https://github.com/lucide-icons/lucide ; https://lucide.dev/license ; ISC, Feather 유래 목록은 MIT 고지 유지. 정확한 고정 버전/아이콘 개수/용량 not found | 비색상 후보를 실제 벡터 형태로 만들어 크기·획·언어별 회귀 캡처, alert-octagon/alert-triangle/check 등 후보 | 동일한 의미로 이해되는지 실제 CVD/게임 초보자 실험 필요. 접근성 인증된 공장 상태 사전이 아님. |

모사 근거 논문: Hans Brettel, Françoise Viénot, John D. Mollon (1997), JOSA A 14(10), 2647–2655, https://doi.org/10.1364/JOSAA.14.002647 ; Françoise Viénot, Hans Brettel, John D. Mollon (1999), Color Research & Application 24(4), 243–252, https://doi.org/10.1002/(SICI)1520-6378(199908)24:4%3C243::AID-COL5%3E3.0.CO;2-3 ; Gustavo M. Machado, Manuel M. Oliveira, Leandro A. F. Fernandes (2009), IEEE TVCG 15(6), 1291–1298, https://doi.org/10.1109/TVCG.2009.113 . 인용은 구현의 근거로만 이용하며 서로 다른 모사 알고리즘의 우열을 실제 참가자의 지각으로 확정하지 않는다. Glasbey 기법의 참조: Chris Glasbey, Ger van der Heijden, Vivian F. K. Toh, Alastair Gray (2007), “Colour displays for categorical images,” Color Research & Application 32, 304–309, https://github.com/lmcinnes/glasbey (저장소 references). 현 구현의 모든 최적화 조건이 2007년 논문과 같다고 가정하지 않는다.

**선택 제안:** Windows에서 Chroma는 사람 QA 도구로 사용하고, 자동 CI에는 MIT Python 도구 또는 public-domain C 구현을 독립적으로 고정한다. 두 구현이 동일 모델·입력 프로필을 사용한 경우에만 수치 일치를 검사한다. 서로 다른 모델이라면 차이를 민감도 플래그로 남긴다. 모사 색상이 가깝다고 해서 반드시 사용자가 혼동한다는 식의 보편적 색차 임계값, 반대로 멀면 접근 가능이라는 임계값: not found. 아이콘 라이선스는 NOTICE에 유지한다. 새 라이브러리를 제품 코드에 통합할지, 개발 전용으로 둘지는 아직 결정하지 않았다.

## 5. 게임·대회·사례 자산은 어떤 역할을 하는가

| ID | 자산·획득·라이선스·규모 | 검증 가능한 것 및 한계 |
|---|---|---|
| X02 OpenTTD | https://www.openttd.org/about ; https://github.com/OpenTTD/OpenTTD ; GPL v2.0. 공식 사이트는 원작보다 최대 64배 큰 지도 및 시나리오 다운로드 기능을 소개. 고정 판의 시나리오 수·바이트 not found | 물류·산업 맵에서 확대/축소와 산업·화물·차량 표시 전환 비교. https://github.com/OpenTTD/OpenTTD/blob/master/src/lang/english.txt 에 산업 유형 토글, 산업 이름, 화물 지도 범례 문자열 확인. 이 구현이 CVD 사용자에서 검증되었다는 결과 not found; 코드·아트 라이선스 구별, 독립 비교 실행만 권고 |
| X03 Accessibility Jam (2021) | https://itch.io/jam/accessibility-jam ; https://itch.io/jam/accessibility-jam/entries ; 1개 제출, 게임별 라이선스 및 소스 재사용 권한 not found | 장애·조작 선택 등을 포함한 공개 잼 판정 항목의 사례. 표본 1, CVD 진단군 무작위 시험이 아니며 공장맵과 장르 다름 |
| X04 20 Games Challenge Spring Jam (2026) | https://itch.io/jam/20gameschallenge-spring-2026/results/accessibility ; 공개 결과 35개 제출, 33개가 평가받고 406 ratings, 접근성 부문. 게임별 바이너리/소스 라이선스와 전체 파일 크기 not found | 대회용 접근성 점수와 주관평가 구조 참고. 동일 상태/장면을 구별하는 과제 정답, CVD 참가자 구분·조치 로그 not found |
| X05 itch.io 색각 지원 카탈로그 | https://itch.io/games/top-rated/accessibility-colorblind/tag-global-game-jam ; 검색 스냅샷의 결과 51개(동적 카탈로그), 라이선스는 각 게임별 확인 필요 | 접근성 기능을 가진 것으로 표시된 구현 후보 탐색. 태그/인기 순위는 사용자 시험 정답이 아님. |

잼 결과는 공개 평가가 실제 프로젝트에 어떻게 구성될 수 있는지 알려주는 사례이지 성능 기준이 아니다. 플랫폼 문서도 투표권을 제출자·심사자·공개로 설정할 수 있다고 설명한다. https://itch.io/docs/creators/game-jams . 독립 사용자 시험의 모집·정답·조건 통제가 없는 점수는 본 제품의 release gate에 사용하지 않는다. **동일한 공장맵의 CVD 상태 인식/대응 정답을 기준으로 한 공개 경진대회·leaderboard·표준 인스턴스: not found.**

## 6. 실험 코드 및 시간 계측의 재현 패키지

### 6.1 R01 — jsPsych (정적 및 제한된 동적 자극)

Joshua R. de Leeuw (2015), Behavior Research Methods 47(1), 1–12, https://doi.org/10.3758/s13428-014-0458-y . 후속 J. R. de Leeuw, R. A. Gilbert, B. Luchterhandt (2023), Journal of Open Source Software 8(85), 5351, https://joss.theoj.org/papers/10.21105/joss.05351 . 공식 https://github.com/jspsych/jsPsych ; https://www.jspsych.org/v8/about/license/ (MIT). npm install jspsych 및 필요한 플러그인(예: @jspsych/plugin-image-keyboard-response). 고정된 실험 플러그인 문서의 예시 버전 2.2.0, 설치 전체 용량은 not found. https://www.jspsych.org/v8/plugins/image-keyboard-response/

해당 플러그인은 이미지와 지정 키 반응을 기록하고 trial_duration(ms)으로 무응답을 종료하며 null 반응을 기록한다. 데이터에는 stimulus, response, rt(ms)가 포함된다. 동적 timeline에서 지정하는 이미지는 직접 preload 해야 하며, 기본 canvas 렌더링은 애니메이션 GIF를 정적으로 표시한다. https://www.jspsych.org/v8/plugins/image-keyboard-response/ . 이를 이용해 식별 과제의 A/B 버전, 화면 노출 시간, 타임아웃을 동일하게 관리한다. 실제 게임의 지도 편집·장부·운송 조치는 별도의 게임 빌드에서 기록해야 한다. 화면 캡처 인식 성공을 인게임 성공으로 보고하지 않는다.

### 6.2 R02 — timing mega-study: 반응시간을 측정하는 도구 자체 검증

David Bridges, Alain Pitiot, Michael R. MacAskill, Jonathan W. Peirce (2020), PeerJ 8:e9414, “The timing mega-study: comparing a range of experiment generators, both lab-based and online,” https://doi.org/10.7717/peerj.9414 ; https://pubmed.ncbi.nlm.nih.gov/33005482/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7512138/ .

- 자료 획득: 논문 Data availability의 원시 파일·분석 스크립트 https://osf.io/3kx7g/ ; 결과표 https://psychopy.org/timing/2020/index.html ; https://psychopy.org/timing/2020/table3.html . 110,000회 이상의 타이밍 시행(장비 계측 포함); 특정 버전·플랫폼별 표시 및 응답시각 편차. OSF 파일별 라이선스·총 크기 직접 확인 not found. 논문 접근 가능한 검색 텍스트 및 공식 표를 이용했다.
- 재사용 가능: 실험 소프트웨어 버전·브라우저·OS별 타이밍 기록의 양식 및 외부 측정과 소프트웨어 시간의 차이 계산. 저자의 결과를 본 제품의 현 장비에서 그대로 보장하지 않는다.
- 보고된 예: 연구 당시 일부 데스크톱 도구에서 시각·청각·응답 측정 정밀도 평균이 1ms 미만이었다. 온라인 RT는 대다수의 도구에서 시험 브라우저 기준 10ms 미만 수준의 정밀도를 보였지만 환경에 따라 달랐다. 정밀도는 참값과의 평균 오차(정확도)가 아니다. https://pubmed.ncbi.nlm.nih.gov/33005482/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7512138/
- 알려진 제한: 저자 측 PsychoPy 관련 이해관계 공개, 당시 소프트웨어와 OS 버전 한정, 실제 게임 부하/화면 합성과 다르다. 논문은 연구자 자신의 자극·기기에서 시간 검증을 권장한다. https://pubmed.ncbi.nlm.nih.gov/33005482/

추가 독립 참조: Alexander Anwyl-Irvine 등, “Realistic precision and accuracy of online experiment platforms, web browsers, and devices,” Behavior Research Methods (2021, 온라인 2020), https://doi.org/10.3758/s13428-020-01501-5 ; https://link.springer.com/article/10.3758/s13428-020-01501-5 . 네 플랫폼·브라우저·하드웨어를 비교했으며 당시 일부 응답 기록 평균 지연이 약 80ms, 어떤 설정에서는 100ms까지였다. 다른 실험의 정밀도와 지연을 같은 수치로 보지 않는다. 논문도 현 소프트웨어 업데이트 후의 별도 외부 시간 검사를 권한다. 공개 원시 파일 개별 권리·다운로드 크기 not found. 우리 지도에서 10ms 차이를 검출했다고 주장하기 전에 프레임과 실제 노출 시간을 검증해야 한다.

[제안] 외부 측정과 내부 로그의 시간 검수:

$$ b=\frac{1}{n}\sum_{i=1}^{n}(t_i^{logged}-t_i^{ref}),\quad
s=\sqrt{\frac{\sum_{i=1}^{n}(t_i^{logged}-t_i^{ref}-b)^2}{n-1}} $$

t_logged와 t_ref는 각각 앱과 외부 계측기가 같은 이벤트를 측정한 시각 또는 동일 기준에 대한 경과시간(ms). b는 편향(ms), s는 반복 정밀도를 표현하는 표본 표준편차(ms), n은 유효한 짝 관측 건수(n>1). 화면 실제 표시와 입력 지연을 각각 시험한다. 외부 계측기(광센서 등)를 사용하지 못했다면 프레임 콜백을 물리 노출 시각이라고 부르지 않고 proxy로 표기한다. 출처(타이밍 편향/분산의 비교 방식): https://psychopy.org/timing/2020/table3.html ; https://doi.org/10.7717/peerj.9414 .

## 7. 공통 벤치마크가 없으므로 TAKT의 재현 가능한 시험 판을 정의한다

### 7.1 엔진 정답과 UI 플레이 값을 서로 다른 파일로

[제안] 엔진 정답은 시간 t에서 설비/창고/경보 e의 값 g(e,t)로 관리한다. 화면 실험에서 UI 팔에 따라 엔진 물리값을 변경하지 않는다. 예를 들어 다음 배치의 부족 수량 d_k=max(0, B_k-Q_k)에서 B_k는 필요량, Q_k는 가용량(각 품목 동일 단위 ea 또는 kg)이다. 필요한 재고가 부족하다는 표시, 공급량, 실행 가능한 조치가 화면에서 가려졌는지를 검증한다. d_k와 실제 설비 정지는 별도 값이다. 경보의 확인은 원인 제거와 별개다. 외부 자료는 설비별 B_k, Q_k, 실제 경보 문턱을 보정하지 않으므로 그 값은 시뮬레이션 도메인 검증으로 남긴다. 부호·글자·팔레트·표시 크기·우선순위 등의 UI 파라미터는 플레이어 결과로만 평가한다. 색 외 단서와 결정에 필요한 수량을 동시에 보여주는 근거 사례 https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 .

권고 저장 구조(현재 저장소에 실제 생성한 것이 아니라 향후 설계):

    x059-benchmark/
      manifest.json                # 버전, 권리, SHA256, 원본 URL
      truth/                       # 상태 전이/정답과 허용 행동
      maps/                        # 자체 제작 판 + 고정 시드
      stimuli/{A,B,C,D}/           # 같은 상태 프레임의 표현 차이
      frame-masks/                 # 대상/배경/가림/경보의 ID와 영역
      render-checks/               # 대비, 모사 출력, 기계 판정
      protocol/                    # 무작위 배정, 분석 계획, 제외/중단 규칙
      data/                        # 비식별 trial-level 결과 (권리 확인 후 공개)
      analysis/                    # 행렬/시간/성공률 계산 코드
      results/                     # 정적, 동적, 실제 조치의 분리 결과

manifest에는 source_url, original_doi, acquired_at, file_name, file_sha256, source_version, license, permitted_use, population, task, expected_label_kind, known_limitations, verified_level를 기록한다. verified_level은 metadata-read / file-opened / rerun / independently-validated를 구분한다. 예컨대 Dryad는 이번 보고서에서 metadata-read, Chroma도 README 및 release 확인이지 로컬 실행 성공이 아니다. 신체 특성과 개인정보가 있는 사용자 로그의 공개는 동의·윤리 검토와 별도 권리 확인 후에만 한다.

### 7.2 시험 인스턴스 — 정적, 동적, 상호작용의 계층

| 계층 | 동일하게 고정할 입력 | 과제 및 정답 | 외부 재사용 |
|---|---|---|---|
| L0 규칙 | sRGB 수치, 기준별 문턱, 배경 | 계산된 대비와 expected 판정 | ACT JSON, axe 구현 결과 |
| L1 정적 식별 | 스냅샷, 화면 위치, 문구, 노출시간, 정답 상태 | 가동/고장/대기/막힘, 재고 부족/충분, 긴급/정보, 활성 확인/해제 | CHI 문제 분류, Dryad 탐색 방식, jsPsych |
| L2 움직이는 재생 | 동일 시드·이벤트·카메라 이동·배속·다수 설비와 NPC | 지정 경보 위치/종류/긴급성, 가림·화면 밖 탐색 | Chroma 및 모사 CI, 시간 벤치마크 |
| L3 실제 조치 | 동일 초기 스냅샷·계약·품목·장부·행동 가능한 레버 | 실제 대상·행동·기한·해소 조건, 허용 대안 | jsPsych 계측 개념만; 게임 고유 정답 필요 |

외부 근거 URL: https://www.w3.org/WAI/standards-guidelines/act/report/testcases/ ; https://doi.org/10.18419/darus-2608 ; https://doi.org/10.5061/dryad.0vt4b8h49 ; https://github.com/ubisoft/Chroma ; https://github.com/jspsych/jsPsych ; https://doi.org/10.7717/peerj.9414 .

[제안] 인스턴스는 한 상태만 있는 판에서 시작해 동시 경보·재고 부족·출구 막힘, 선택 윤곽·계약 알림·NPC를 겹치게 한다. 상태가 가려질 때 경보 목록의 짧은 문자 및 위치 이동 기능을 비교한다. 축소 수준을 단순히 크게/작게가 아니라 실제 제품 줌 값·렌더 해상도·가림률로 저장한다. 편집 중 기존 경보를 놓치지 않는지, 상태를 확인 클릭했을 때 활성 경보가 해제된 것처럼 읽히지 않는지 시험한다. 사용자가 결정해야 하는 시점에 목표 재고/필요량/마감/가능한 조치가 접근 가능한지도 별도 정답 열로 둔다.

### 7.3 대비의 정답을 계산하는 식과 수치 시험

[확립-규범] W3C WCAG 2.2의 sRGB 상대휘도(https://www.w3.org/TR/WCAG22/#dfn-relative-luminance)와 대비율(https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio):

$$ s=c_8/255,\quad f(s)=\begin{cases}s/12.92&s\le 0.04045\\((s+0.055)/1.055)^{2.4}&s>0.04045\end{cases} $$

$$ L=0.2126 f(R/255)+0.7152 f(G/255)+0.0722 f(B/255) $$

$$ CR=\frac{\max(L_{fg},L_{bg})+0.05}{\min(L_{fg},L_{bg})+0.05} $$

R,G,B,c_8은 8-bit sRGB 채널(0~255), f는 선형 채널(0~1), L은 상대휘도(0~1 무차원), fg/bg는 전경과 배경, CR은 무차원 비율(1~21). 임계값은 반올림 전 수치와 비교한다. 직접 계산 예시(실제 게임 측정 아님): 검정/흰색 21:1; 동일 색 1:1; #777777/흰색 약 4.478:1 → 일반 텍스트 4.5:1 미달. #767676/흰색 약 4.542:1 → 통과. 이 경계 사례를 자체 fixture로 사용한다.

실제 게임 화면은 레이어가 합쳐진 결과를 평가한다. [제안] 각 상태 e, 프레임 t, 선언한 배경 표본 x에 대해 대비 C(e,t,x)를 구해

$$ C_{min,e}=\min_{t,x\in V_e(t)} C(e,t,x) $$

V_e(t)는 그 상태의 검수 대상으로 선언된 가시 영역/관련 배경 표본의 집합이다. 전경의 앤티앨리어싱 가장자리만 임의로 집계하거나 불투명 텍스트와 그림자/배경을 혼동하지 않는다. 판정 대상이 완전히 가려져 V가 공집합인 프레임은 대비 PASS가 아니라 가림 또는 미검증으로 별도 기록한다. 이 최소값 검사는 XAG 102의 비단색 배경에서 가장 낮은 대비를 확인한다는 지침을 동적 화면으로 전이한 제안이다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 . 모든 프레임을 검수하지 못하면 테스트한 표본/총 프레임 수와 환경 범위를 보고한다. HDR, 톤 매핑, 합성 색공간이 달라지는 렌더러에서 이 sRGB 계산을 그대로 적용할 수 있는 범위는 제품에서 확인해야 한다.

## 8. 실제 CVD 사용자 A/B 비교: 공개 자료의 결함을 반영한 시험 계약

[제안] 색 전용 A와 동일 색+아이콘·짧은 글자 B의 비교가 주 비교다. C(무채색+중복 부호)는 색을 빼도 의미가 남는지 검수하는 스트레스 팔, D(색만 변경한 팔레트)는 채도/색 보정의 효과를 분리하는 진단 팔이다. D만으로 제품 적합성을 인정하지 않는다. Dryad의 채도 블록 순서 고정 문제를 피하기 위해 참가자별 A/B 순서를 무작위 균형 배정한다. C/D는 추가 비교로 분리하고, 동일 정답을 반복 암기하는 것을 방지하기 위해 난이도·상태 분포를 맞춘 서로 다른 판을 교차 배치한다. 참가자군은 색각 유형·경험을 구별하고 실제 CVD 사용자를 우선 모집한다. 정상 시각 사용자의 모사 화면 시험은 별도 집단이다. 관련 근거: https://doi.org/10.1371/journal.pone.0290782 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://www.w3.org/WAI/test-evaluate/involving-users/ .

사람 시험 전 사전 등록할 값: 참가자수와 유형, 상태별 기회수, 배정 시드, 팔 순서, 난이도 층, 실제시간 마감 D, 제외 규칙, 위험 오류 H, 최소 효과크기, 허용 위험 및 신뢰수준. TAKT 실험에 필요한 표본 수 및 상태별 마감 초의 검증값: not found. 실제 게임 화면·기기에서 파일럿을 거쳐 사전 확정한다. 사용자에게 색 이름을 물어보는 대신 의미(고장인지 가동인지), 대상(어느 설비인지), 실행해야 하는 조치(무엇을 어디에 할지)를 묻는다.

### 8.1 trial-level 정답 및 혼동행렬

[제안] 각 유효 제시 시행 n에 대해 ground_truth y_n, first_response hat_y_n, first_target, action_target, action_type, event_visible_ms, response_ms, action_end_ms, deadline_ms, timeout, assistance, engine_snapshot_hash, stimulus_hash, arm, participant_id, group, order, map_id, seed, device, zoom, density, visibility를 저장한다. UI 문구에서 정답을 추출하지 않는다. 타임아웃은 응답값 Ø로 보존하고 실제 사용자 오답과 장비로 인한 기록 누락을 구별한다.

$$ C_{ij}=\sum_{n=1}^{N}\mathbf{1}[y_n=i\land\hat y_n=j],\quad N_i=\sum_j C_{ij} $$

$$ P(j\mid i)=C_{ij}/N_i,\quad Accuracy=\sum_i C_{ii}/N,\quad Error=1-Accuracy $$

N=유효 제시 전체 기회(건, 타임아웃 포함), C는 건수, i는 실제 의미, j는 첫 응답 의미(Ø 포함). 행 비율과 정확도는 무차원이며 100을 곱해 %. N_i=0이면 not found/미검증이지 100%가 아니다. 상태 축(운전, 재고, 경보)은 각자 행렬로 분리하며 복합 상태는 별도 과제로 한다. 행/열 정의의 참조: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html .

위험한 방향 오류 H를 사전 정의한다. 예: 고장→가동, 긴급→정보, 즉시 필요 재고 부족→충분, 활성 확인됨→해제, 긴급의 무응답, 자재 대기를 고장으로 인식하여 불필요 정비. 위험한 정답행 집합 I_H와 해당 행의 전체 유효 기회로

$$ E_{crit}=\frac{\sum_{(i,j)\in H} C_{ij}}{\sum_{i\in I_H}N_i} $$

분자 및 분모는 시행 건수, 비율은 무차원이다. 여러 상태 축에 위험이 동시에 존재하면 축별 계산과 시행당 한 번이라도 발생한 오류를 구분해 중복 합산을 피한다. 다음 표는 자동 집계기 검증용 인공 fixture로 실제 데이터가 아니다.

| 참 상태 / 응답 | 가동 | 고장 | Ø | 합 |
|---|---:|---:|---:|---:|
| 가동 | 9 | 1 | 0 | 10 |
| 고장 | 2 | 7 | 1 | 10 |

이 fixture의 정확도 16/20=80%, 고장→가동 2/10=20%, 고장 누락 Ø 1/10=10%, 이 둘을 치명 오류로 정한 경우 Ecrit=3/10=30%다. 자동 집계기가 80% 평균에 묻힌 위험을 탐지하는지 검수한다. 이 예제는 공개 ACT의 expected 방식 및 Dryad의 결측 문제를 참고한 자체 설계이며 실제 CVD 효과크기와 관계없다. https://www.w3.org/WAI/standards-guidelines/act/report/testcases/ ; https://doi.org/10.5061/dryad.0vt4b8h49

### 8.2 속도와 완료를 분리하고 실패를 보존

$$ RT_n=t_{response,n}-t_{visible,n},\quad T_n=t_{end,n}-t_{visible,n} $$

두 시간차의 단위는 ms 또는 초를 일관되게 쓴다. t_visible은 실제 노출 추정 또는 외부 계측 시각, t_response는 첫 확정 입력, t_end는 정답 조치 완료 시각. 시뮬레이션 틱과 현실 반응시간을 별도 기록한다.

$$ S_{\le D}=\frac{\sum_{n=1}^{N}\mathbf{1}[correct\ action_n\land T_n\le D_n\land no\ forbidden\ action_n]}{N} $$

D_n은 사전 정의한 현실시간 마감. 분모는 유효 시작 전체 시행 수이고 타임아웃/잘못된 대상/지원에 의한 완료는 미리 정의한 실패 또는 별도 보조 범주로 남긴다. 미완료 T는 검열 또는 결측 이유를 표시하며 0초로 대체하지 않는다. 정확 응답 RT의 중앙값, 90분위와 대상 기회수를 별도 보고하고 모든 유효 시행의 기한 내 완료율과 병기한다. 앞서 Dryad PI와 비교할 때는 해당 논문의 정답 RT 조건을 재현하되 우리 primary outcome은 완전한 기회 분모를 사용한다. 외부 근거 https://doi.org/10.5061/dryad.0vt4b8h49 ; https://www.jspsych.org/v8/plugins/image-keyboard-response/ ; https://doi.org/10.7717/peerj.9414 .

### 8.3 합격/기각/미검증

| 검사 | 판정 계약 제안 | 실패·미검증 처리 |
|---|---|---|
| 정답 연결 | 모든 핵심 엔진 상태 및 허용 행동이 독립적으로 정의 | 정답 없는 과제는 테스트 누락 |
| 기계 | 정적 ACT 회귀, 실제 게임 프레임 대비 목표, 색 제거 후에도 단서가 있는지 확인 | 낮은 대비/가림/도구 cannot tell → 조사·수정, 자동 통과 금지 |
| 실제 CVD | 사전 정의한 치명 혼동이 B에서 관측되지 않아야 함; 참가자 유형/핵심 환경별 위험 상한 확인 | 치명 혼동 1건 이상이면 기각·수정. 표본 부족은 미검증 |
| 상대 성과 | 참가자 내 A/B 쌍으로 정확도·기한 내 완료율 개선 또는 사전 비열등 한계 충족 | 평균만 개선되고 치명 오류가 남으면 기각 |
| 로그·시간 | 시간 검수·타임아웃 보존·무작위 배정·재현 메타데이터 | 불완전 데이터는 별도 사유와 분모를 보고하고 민감도 분석 |
| 게임 결과 | 실제 조치 성공 및 원장/계약 결과는 부차 지표 | 인식 실패와 전략/경제성/엔진 오류를 혼합해 상쇄하지 않음 |

[제안] 참가자 p에 대해 E_{pA}, E_{pB}, S_{pA}, S_{pB}를 산출하고 ΔE_p=E_{pB}-E_{pA}, ΔS_p=S_{pB}-S_{pA}를 참가자 단위 짝으로 비교한다. 독립 참가자 단위 재표집/사전 지정한 혼합효과 분석을 이용하며 개별 클릭을 독립 참가자로 다루지 않는다. 집단별 결과와 위험 쌍별 분모를 유지한다. 치명 오류 0건도 실제 위험이 0이라는 증명이 아니다. 독립 Bernoulli 기회 n에서 0건일 때 일측 95% 상한 p_U=1-0.05^(1/n)이며, 독립성 없는 반복 시행에 직접 대입하지 않는다. Hanley & Lippman-Hand (1983), JAMA 249(13), 1743–1745, https://doi.org/10.1001/jama.1983.03330370053031 . 실제 참가자 수·허용 위험 등은 제품의 판정 계약으로 확정해야 한다. 기준 원전 https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 .

## 9. 재현 패키지 도입 순서와 미확인 사항

[제안] 외부 근거 우선순위: (1) 규칙과 정답 fixture → (2) Dryad/CHI 데이터의 로컬 재현과 결함 기록 → (3) Chroma 및 Python/C 모사 비교 → (4) jsPsych 정적 시험과 기기 타이밍 확인 → (5) 실제 게임의 무작위 인식 및 조치 시험. 현재 구현에 다른 코드를 통합하거나, 에셋의 권리를 넘는 재배포를 하거나, 기존 판정 임계값을 바꾸지는 않았다.

| 아직 필요한 증거 | 이번 조사 결과 |
|---|---|
| 고밀도 공장/물류 게임에서 실제 CVD 참가자의 색 전용 대 중복 부호 무작위 trial-level 로그와 대응 정답 | not found |
| 같은 게임에서 색 보정/아이콘/텍스트 각각의 인과 효과크기 및 최적 크기·밀도 | not found |
| 현 TAKT 팔레트·상태 enum·경보 문턱·렌더러/실행 결과·기기별 시간 오차 | not found |
| 공개 CVD 공장 상태 인식 경진대회/리더보드와 표준 판 | not found |
| VIS30K의 개별 그림 및 Xbox 예시 그림의 재배포 권리, EToCVD 실제 다운로드·라이선스·용량 | not found |
| Dryad 원 이미지 전체 권리, 단일 시행 오답 방향/RT의 자료, OSF 파일별 권리 및 실제 내용 | not found |
| 모든 모사 모델에서 통용되는 색차→개인 상태 오인 확률 임계값 | not found |
| 소프트웨어의 특정 설치 환경에서 동작, 성능, 전체 패키지 크기 및 TAKT와의 호환성 | not found (설치/실행 미수행) |

웹 열람 한계: DaRUS 및 Dryad의 원 데이터 기탁 설명은 검색 결과/메타데이터와 원 논문에서 확인했으나 직접 열기 재시도는 cache miss가 있었고 실제 다운로드는 하지 않았다. CHI 저자 PDF 텍스트를 확인했지만 PDF 페이지 screenshot은 실패했다. 기관의 EToCVD 레코드 직접 열기와 일부 PMC/PeerJ 원문 직접 열기는 차단되어 접근 가능한 검색 텍스트·공식 결과표·DOI 원전을 사용했다. Xbox 시드 URL은 직접 접근 실패하여 지역 코드 있는 공식 문서로 대체했다. ACT 페이지의 서로 다른 캐시 버전과 VIS30K의 판별 이미지 수 차이는 명시적으로 구분했다. 상기 데이터와 패키지의 실측 재현은 후속 실행 과제이며 이번 보고서가 완료했다고 주장하지 않는다.

## 10. 최종 대응표 — 이 시각이 TAKT에 바꾸는 것

| ID | 우리 사례에 추가/변경할 것 | 근거 URL |
|---|---|---|
| R01 | 채도/팔레트만 고친 팔은 독립 비교 대상으로 강등하고, 실제 CVD 탐색 데이터 D01을 우선 재현 | https://doi.org/10.5061/dryad.0vt4b8h49 ; https://doi.org/10.1371/journal.pone.0290782 |
| R02 | 정적 캡처의 문제 라벨·평가자 불일치를 수집하고 주관 점수를 정답으로 오인하지 않음 | https://doi.org/10.18419/darus-2608 ; https://doi.org/10.1145/3491102.3502133 |
| R03 | ACT의 정답/해시/버전을 가져와 대비 검사기 회귀시험 구축, incomplete를 PASS로 처리하지 않음 | https://www.w3.org/WAI/standards-guidelines/act/report/testcases/ ; https://www.w3.org/WAI/standards-guidelines/act/implementations/axe-core/ ; https://github.com/dequelabs/axe-core/blob/develop/lib/checks/color/color-contrast.json |
| R04 | 실시간 게임 화면 검수와 고정 PNG CI를 분리; 모사 모델·심각도·렌더 조건을 기록 | https://github.com/ubisoft/Chroma ; https://github.com/DaltonLens/DaltonLens-Python ; https://github.com/DaltonLens/libDaltonLens ; https://colorspacious.readthedocs.io/en/latest/reference.html |
| R05 | 상태 색상은 후보로만 생성; 라이선스 확인된 아이콘과 명시적 문자를 기본 부호로 사용 | https://glasbey.readthedocs.io/en/latest/color_vision_deficiency.html ; https://lucide.dev/license ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| R06 | 경보·재고 수량·마감이 결정 시점에 보이는지 시험, 최악 배경 대비와 가림을 별도 처리 | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| R07 | 무작위 균형 배정, 이미지 사전 로드, 첫 응답 및 타임아웃 보존, 현실시간 검수 추가 | https://doi.org/10.1371/journal.pone.0290782 ; https://www.jspsych.org/v8/plugins/image-keyboard-response/ ; https://osf.io/3kx7g/ ; https://doi.org/10.7717/peerj.9414 |
| R08 | 공개 잼·오픈소스 물류 맵은 비교 구현과 스트레스 사례로만 활용 | https://www.openttd.org/about ; https://github.com/OpenTTD/OpenTTD/blob/master/src/lang/english.txt ; https://itch.io/jam/20gameschallenge-spring-2026/results/accessibility |
| R09 | 엔진 정답과 표시를 독립 관리하고 TAKT 고유 판에서 실제 CVD 치명 혼동이 남으면 기각; 0건에도 위험 상한 확인 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://doi.org/10.1001/jama.1983.03330370053031 ; https://www.w3.org/WAI/test-evaluate/involving-users/ |
