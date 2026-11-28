---
id: G103-webgpt-data
question_id: G103
domain: game-design
source: webgpt-data
title: 맵 빌더에서 연결 단절과 생산 불가능 상태 설명
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 도로 없음에서 출하 막힘까지 원인을 미리 보여 주는 요구
---
# G103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G103 보완 연구 — 게시 전 공급망 판 불능 진단을 검증할 공개 자산과 재현 시험

조사일: 2026-11-29. 관점: 공개 데이터·벤치마크·오픈소스·재현 패키지·경진대회에 한정한다. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G103/webgpt.md 를 GitHub 연결을 통해 읽었다. 해당 문서의 Ford–Fulkerson, Chinneck, QuickXplain, SUMO, ASAM, Netlib, MIPLIB, Whyline, 일반 오류 메시지 연구의 설명을 반복하지 않고, 기존에 없던 검증 자산을 우선 조사했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 증거의 범위

**공급망 편집기의 게시 전 검증을 하나의 공개 데이터셋으로 입증하는 것은 현재 불가능하다. 그러나 도로, 자재, 공유 용량, 정수 배치, 해금 및 충돌 수리의 각각을 독립적으로 검증할 공개 자산은 존재한다.** 이들은 실제 공장 보정, 제약 판정의 수학적 정확성, 인간 제작자의 수리 성과라는 서로 다른 증거를 제공한다.

- [확립/공개 테스트 관행] OSRM은 개발자가 직접 기입한 소형 도로 그래프·방향별 접근 기대값으로 경로 엔진의 회귀를 검사한다. 이는 정상/오류에 해당하는 **도로 모듈 단위**의 직접 재사용 자료다. https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature ; https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md
- [실제 산업 자료] 의약품 생산 9개 인스턴스의 익명화된 BOM·용량·수요 자료가 CC BY 4.0으로 공개되어 있다. 실제 공장의 제약 데이터 구조를 테스트할 수 있으나 자동차 공장 수치나 도로망 불능을 검증하지는 않는다. https://data.mendeley.com/datasets/wt4s58xwj3/4 ; https://doi.org/10.1016/j.dib.2023.109440
- [벤치마크] DIMACS 13차 유량 대회와 CommaLAB의 다품목 유량 라이브러리는 용량 절단·공용 자원·시간확장 모델 검증에 유용하다. 특히 Mnetgen 및 PDS의 알려진 생성기 결함은 원본 데이터라도 독립 확인해야 하는 이유다. https://coral.ise.lehigh.edu/flow-challenge-2-0/max-flow-instances-and-generators/ ; https://commalab.di.unipi.it/datasets/mmcf/
- [공개 구현] PySAT의 MUSX/LBX는 최소 불만족 집합과 최소 수정 집합을 작은 사례에서 독립 비교할 수 있다. https://pysathq.github.io/docs/html/api/examples/musx.html ; https://pysathq.github.io/docs/html/api/examples/lbx.html
- [인접 분야의 직접 연구] Senthooran 등은 실제 산업 문제에서 불능 인스턴스를 의도적으로 만들고 전문가에게 충돌 시각화와 수정 집합 선택을 평가했다. 하지만 공개된 완전 원본 지도·개인별 수리시간 로그 및 게임 제작자를 대상으로 한 무작위 대조 실험은 not found. https://doi.org/10.1007/s10601-023-09344-5
- [게임 벤치마크] Factorio Learning Environment(FLE)는 실제 게임 엔진에서 목표 생산성을 검증하는 재현 환경이다. 이는 게임 성공의 관측 단위·실행 증인 참고자료이지, 지도 게시 전 인간 수리시간 벤치마크가 아니다. https://papers.neurips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html

본 조사에서 **공장·물류 게임의 사용자 제작 공급망 지도, 같은 지도의 정상/의도적 고장 쌍, 사람이 작성한 정확한 원인 및 가능한 최소 편집 집합, 동일 참가자 조건의 수리시간과 재배포 라이선스를 함께 갖춘 공개 데이터셋: not found.** 부분 자료를 완전한 게임 검증 데이터로 과대 해석하지 않는다.

표기: [확립]은 명시적 가정 하의 정리 또는 검증 가능한 논리, [관행]은 공개 도구에서 실제 확인된 시험 방법(업계 전체의 보급률 주장은 아님), [관찰]은 특정 데이터나 연구 결과, [제안]은 이번 연구에서 정한 게임용 설계 및 합성 입력, [미확인/논쟁]은 자료 미확보 또는 전이 타당성 미확립이다. 숫자가 합성 입력인 경우 외부 관측값이 아니라고 명시한다.

### 조사 방법과 한계

일반 웹 검색으로 routing regression fixtures, multicommodity flow generators, lot-sizing public real-world dataset, MUS/MCS competition, unsolvable planning benchmark, human-centred feasibility restoration, factory game reproducibility를 탐색했다. 공식 데이터 저장소·소스 코드·대회 페이지·논문 원문/초록·라이선스를 열었다. 아래 URL은 직접 접근 경로다. OSRM 일부 GitHub 파일 페이지 재열람은 캐시 오류가 있었으므로 검색 결과에 실제 표시된 기대값과 접근 가능한 공식 testing 문서까지만 인용한다. Mendeley 파일 및 대형 대회 아카이브 자체는 내려받아 풀거나 실행하지 않았다. FLE는 최종 학회 초록과 저장소 설치 문서를 확인했다. 이전 프리프린트 초록과 최종 학회 초록의 과제 수가 다르므로 최종 학회판을 우선한다. 공개 자산의 최신 SHA, 모든 파일의 바이트 수, 모든 개별 라이선스, 전수 테스트 성적은 not found 또는 미측정으로 둔다. 별도 합성 소형 비교는 이번 채팅에서 JavaScript 완전탐색으로 실행했고 코드·결과를 아래에 수록한다.

## 1. (a) 무엇을 판정하고 데이터의 어느 행을 검증하는가

[제안] 판정 단위는 지도 전체의 고정 revision과 의무 계약 집합이며, 게시 버튼을 누르거나 검사를 시작한 시각 t0에 다음 입력을 봉인한다. 지도 M, 규칙 버전 R, 최초 재고 및 진행도 x0, 계약 집합 C, 검증 기간 H, 당시 알려진 환경 시나리오 ω, 허용 편집 집합 E. 미래 난수 실현값은 입력이 아니다. 허용 행동 스케줄의 집합을 U로 두면,

$$
F(M,R,x_0,C,H,\omega)=\mathbf{1}\{\exists u\in U:\ \text{규칙 R 및 모든 필수 계약을 H 안에서 만족}\}.
$$

F는 무차원 이진값이며, 실제 게임 정책이 찾는 성공률과는 별개다. 정확한 엔진에 대해 실행 증인이 있으면 해당 조건에서 feasible, 엔진의 모든 가능한 실행을 포함하는 낙관적 완화가 불능임을 증명하면 infeasible, 나머지는 unknown/screen-passed다. 동적 유량의 수학적 기반은 Ford Jr. & Fulkerson (1958), Operations Research 6(3), 419–433, https://doi.org/10.1287/opre.6.3.419 (기존 보고서와 공통인 최소 참조). 경진대회에서도 풀리지 않은 경우를 완료된 해와 구별하는 사례: https://coral.ise.lehigh.edu/flow-challenge-2-0/max-flow-instances-and-generators/

[제안] 벤치마크별 관측 단위를 일치시키지 않으면 결과를 합칠 수 없다.

| 자산 | 원래 관측 단위 | TAKT 대응 단위 | 검증되지 않는 것 |
|---|---|---|---|
| OSRM Gherkin | 경로 요청, 방향별 통행 기대값 | 차종·접속지점별 reachability 결과 | 생산·계약 |
| DIMACS/CommaLAB | 유량 문제 인스턴스, 목적값, 유량·컷 | 물량·공유 자원·시간확장 제약 | 플레이어 행동 |
| Tablets dataset | 생산계획 문제, 품목·설비·기간 행 | BOM/재고/용량 입력 및 계획 증인 | 자동차 공장 보정 |
| SAT/MiniZinc/IPC | 제약식 또는 상태전이 문제 | 불능 증명·충돌 집합·해금 | 설명의 이해도 |
| FLE | 목표 과제·게임 실행 궤적 | 실행 성공·생산성 | 사람의 지도 수리시간 |
| 자체 사용자 실험 | 참가자×과제×판 revision | 유효 수리 여부, 초 단위 시간 | 실제 공장 처리율 |

행의 매핑은 본 연구 제안이고 자산의 정의는 각각 https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://commalab.di.unipi.it/datasets/mmcf/ ; https://data.mendeley.com/datasets/wt4s58xwj3/4 ; https://www.minizinc.org/challenge/2026/ ; https://github.com/AI-Planning/unsolve-ipc-2016 ; https://papers.neurips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html 에 근거한다.

자료에 따른 값의 분리: measured(독립 측정), benchmark_fixture(인위적/공개 정답 문제), derived(명시한 입력의 계산값), designer_choice(플레이 또는 UX 값). 실제 생산 수율, 설비 처리시간, 운송시간은 대상 도메인과 조건이 일치해야 measured로 승인한다. 의약품 생산 자료에서 얻은 수치, OSRM car 프로필 속도, 유량 생성기 용량 및 FLE 목표량은 자동차 트럭·도크·공장 보정값이 아니다. 계약 보상·해금·NPC 규칙과 최소 수리 비용의 가중치는 제작자의 선택이고, 고정 판에서 필수 조건으로 선언될 수는 있지만 현실 물리량과 혼동하지 않는다. 측정된 자동차 대상 시설의 도크 처리율·수율·트럭 실운행시간과 이 게임의 권장 플레이 기한 여유율: not found.

## 2. (b), (d) 공개 자산 카탈로그 — 다운로드, 라이선스, 크기, 검증 범위 및 결함

### 2.1 도로 정상·실패의 수작업 정답: OSRM

[관행] Project OSRM, 공개 C++ 라우팅 백엔드(소프트웨어 프로젝트, 학술 발표 연도는 해당 소스 파일에서 not found). 저장소는 BSD-2-Clause로 표기된다. 확보: git clone https://github.com/Project-OSRM/osrm-backend.git 후 재현 대상 SHA를 고정하고 features/car/access.feature 및 speed.feature, docs/testing.md를 읽는다. https://github.com/Project-OSRM/osrm-backend ; https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature ; https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/speed.feature ; https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md

공개 access.feature의 방향별 접근 테스트에는 양방향 허용, 정방향만 허용, 역방향만 허용, 양쪽 금지가 명시된 수작업 기대값이 있다. 예를 들어 access=yes에서 forward=yes/backward=yes는 양쪽 통행, forward=no/backward=no는 양쪽 불가다. 별도의 node/access 및 way access 시험이 있으므로 단순 도로 연결만 검사할 때의 오차를 검출할 수 있다. 아래 표는 해당 Gherkin의 기대값을 한국어로 재정리한 것이고 코드의 실행 결과를 새로 측정한 것이 아니다.

| 시험 입력(도로 접근 설정) | 기대 정방향 | 기대 역방향 | 검증 대상 |
|---|---:|---:|---|
| access=yes; forward=yes; backward=yes | 1 | 1 | 정상 |
| access=yes; forward 미지정; backward=no | 1 | 0 | 역방향 금지 |
| access=yes; forward=no; backward 미지정 | 0 | 1 | 정방향 금지 |
| access=yes; forward=no; backward=no | 0 | 0 | 접근 불가 |

출처: https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature . 최소 입력은 도로 한 개와 그 방향별 규칙을 비교하는 표의 행이다. 전체 feature 파일/테스트 인스턴스의 정확한 총수 및 다운로드 바이트: not found.

[제안] TAKT에서 차량 유형 v, 편집 시점의 해금/허용 규칙 q, 방향 그래프 G(v,q)=(V,E)로 바꾸고, 경로 증인 또는 방문 가능 집합을 독립 검사한다.

$$
R_{v,q}(i,j)=\mathbf{1}\{\exists p:i\leadsto j,\ p\subseteq E(v,q)\},
\quad
L_{v,q}(i,j)=\min_p\sum_{a\in p}\ell_a.
$$

i,j는 위치 또는 방향성 접속 상태 ID, p는 이동 경로, ℓ_a는 간선 길이[m] 또는 시간이면 별도의 단위[s]를 사용한다. 도달 불가면 R=0, L=∞. 실제 차량의 진입·출차·회전·도크 접속까지 포함해야 한다. 시간 변화가 있는 접근을 정적 접근만으로 차단하지 않는다. 표의 각 행을 독립 fixture로 변환하고, 서로 연결된 것처럼 보이지만 방향 때문에 실패하는 판을 생성한다. 라이선스에 따라 코드·fixture 귀속 및 고지 유지.

문서가 밝히는 제한: 실제 소형 고정 OSM 추출물은 모든 태그·경계 사례를 담지 않으며 최신 OSM과 동기화되지 않는다. 좌표 snapping 및 반올림이 거리/시간 기대값에 영향을 줄 수 있고, 대체 경로 생성은 항상 성공한다고 가정하면 안 된다. 문서는 합성 cucumber 사례를 선호한다. 이들 제약을 지도 판정의 알려진 제한으로 등록한다. https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md . 실제 자동차 중량·높이·위험물·운전자 휴식 규칙의 완전성은 이 car fixture로 검증되지 않는다. 공개 도로 fixture를 공급계약 불능의 직접 정답으로 사용하는 것은 불가.

### 2.2 실지역 지형과 라이선스: OSM/Geofabrik

[관행] Geofabrik의 Sachsen 공개 다운로드(Leipzig가 속하는 지역을 선택한 예)에는 조사에서 확인한 페이지 기준 PBF 258 MB, SHP ZIP 409 MB, GPKG ZIP 427 MB가 표시된다. 이는 압축 배포 파일 크기이지 도로 간선 수가 아니며 갱신에 따라 바뀐다. 페이지에 표시된 2026-11-24 날짜의 Sachsen PBF를 예시로 고정할 수 있다. https://download.geofabrik.de/europe/germany/sachsen/index.html

확보: 날짜 지정 PBF와 제공되는 체크섬을 내려받고, 실제 추출 지역과 SHA-256을 보관한다. OSM 데이터는 ODbL 1.0, 별도의 귀속 및 파생 데이터베이스 조건을 따른다. 데이터 공개와 서비스/타일 사용 정책은 별개다. Geofabrik 공개 파일에는 개인정보 보호상 기여자 이름·ID·changeset ID가 빠져 있다. https://www.openstreetmap.org/copyright ; https://osmfoundation.org/wiki/Licence_and_Legal_FAQ ; https://download.geofabrik.de/europe/germany/sachsen/index.html

[제안] 합성 그래프의 경로 검사 이후 실지역 구조에서 외부 규모 검사를 한다. 실제 공장 도크 접속, 사유지, 입출차 허가, 차종별 규정은 별도 자료로 보완한다. OSM으로 해당 지역 자동차 공장의 실제 공급계약이나 정확한 운송/적재 용량이 입증되지 않는다. OSM 추출물에서 사람이 완전히 검증한 TAKT용 정상/불능 라벨의 개수: not found. ODbL 파생 DB와 프로젝트 독자 합성 자료의 저장소/배포 경계를 분리한다. 법적 최종 적합성 판단은 별도 검토가 필요하다.

### 2.3 단일 상품 절단과 성능 벤치마크: DIMACS 13차

[관행] 13th DIMACS Implementation Challenge: Network Flows 2.0 공식 사이트(2026년 챌린지). 단일 상품 최대유량, 최소비용 유량 등 문제 유형별 생성기·실데이터 기반 인스턴스·공통 비교 세트를 제공한다. 조직 및 데이터: https://coral.ise.lehigh.edu/flow-challenge-2-0/organization/ ; https://coral.ise.lehigh.edu/flow-challenge-2-0/max-flow-instances-and-generators/ ; https://coral.ise.lehigh.edu/flow-challenge-2-0/mcf-instances-and-generators/

확보: Max-flow 페이지에서 RMF/Washington 생성기 또는 명시된 인스턴스를 선택하여 DIMACS 포맷으로 변환한다. RMF-long 예시 매개변수 (a,b)=(38,1448)부터 (91,8104), 용량 생성 매개변수 c1=1, c2=10000; 단위는 인스턴스의 추상 용량 단위이며 차량/시간이 아니다. 여러 seed로 별도 표본을 만들고 입력 파일과 매개변수를 저장한다. 다운로드 아카이브 총용량·모든 생성기의 통합 라이선스: not found. 해당 자산별 권리 검토 전에는 링크와 실행 절차만 공유한다.

[확립] 단일 품목 정적 유량에서 출발 s, 종점 t, 간선 a 용량 u_a≥0일 때,

$$
F_{\max}=\max_f\bigg(\sum_{a\in\delta^+(s)} f_a-\sum_{a\in\delta^-(s)} f_a\bigg)
=\min_{S:s\in S,t\notin S}\sum_{a\in\delta^+(S)}u_a .
$$

f_a는 물량/검증 기간, u_a는 같은 단위의 상한, 내부 노드는 유량 보존, δ^+(S)는 공급쪽 S에서 외부로 나가는 간선이다. 요구량 D와 F_max의 차이 max(0,D-F_max)는 부족량 하한(동일 단위). Ford Jr. & Fulkerson (1956), Canadian Journal of Mathematics 8, 399–404, https://doi.org/10.4153/CJM-1956-045-5 . 검증할 것은 구현이 보고한 유량 증인과 컷 증인의 값이 일치하는지, 둘 다 제약을 만족하는지다. 예를 들어 독립적인 유량 최댓값을 F*로 얻은 후 가상 수요를 D=F*와 D=F*+1로 각각 설정하면 그 모델에서 정상/불능의 짝을 만들 수 있다(정수 용량, 원 수요가 없고 가상 종점 수요만 부여하는 경우의 파생 시험). 원본이 수작업으로 라벨된 고장 지도라는 뜻이 아니다.

알려진 제한: 일부 64비트 용량 인스턴스는 공식 포맷의 32비트 용량 가정과 충돌한다. Washington 생성기 큰 그래프 지원에 수정이 필요하며, 최소비용 유량 페이지는 기존 인스턴스 일부가 현대 알고리즘에 지나치게 쉽다고 지적한다. 구형 데이터 링크의 문제 및 별도 복구 자료도 공지되어 있다. DNF를 완료로 세지 않는다. https://coral.ise.lehigh.edu/flow-challenge-2-0/max-flow-instances-and-generators/ ; https://coral.ise.lehigh.edu/flow-challenge-2-0/mcf-instances-and-generators/ . 단일 품목의 컷 통과가 다품목·정수 배차·BOM의 충분조건은 아니다.

### 2.4 공용 용량과 시간확장: CommaLAB Mnetgen, PDS, Canad

[관행/관찰] University of Pisa CommaLAB의 다품목 유량 자료집은 생성기, 인스턴스, 기존 알고리즘 결과 및 관련 문헌 목록을 제공한다. 접근 https://commalab.di.unipi.it/datasets/mmcf/ . 각 링크로 tar.gz/tgz를 받고 tar xzf로 해제한다. 공개 다운로드를 확인했지만 데이터 및 생성기별 재배포 라이선스는 not found. 원 저작자 권리 확인 전 자체 배포판에 번들하지 않는다.

| 자산 | 제공 크기·구성(원 사이트 표기) | 사용할 수 있는 검증 | 알려진 제한 |
|---|---|---|---|
| Mnetgen | 기존 120개 입력 및 개선 생성기 366개; 처음 216개의 6개 알고리즘 결과 | 공유 용량·수요 변화·성능 회귀 | 구형 세트가 쉬움; 2006년 일부 입력 segfault 수정; 큰 세트는 디스크 부담 |
| PDS | 시간확장 그래프, 11개 상품, 처음 24개 결과, PDS100까지 다운로드 | 기간별 용량·공용 자원·납기 전 이동 | Fortran sortc9.f의 배열 초기화 결함으로 컴파일러 의존; 수정 버전 및 기존 파일 별도 제공 |
| Canad C/C+/R | 합계 196개로 소개; 표 예 c33: 노드 20, 간선 230, 상품 40; c62: 노드 30, 간선 700, 상품 400 | 동일 구조·비용·용량의 타이트/느슨 조건, 다품목 및 고정비 | 랜덤 생성·네트워크 설계 목적, 도로/제조 의미 없음; 모든 불능/최소 수리 라벨 not found |

표 출처 및 다운로드/연구자 참고문헌: https://commalab.di.unipi.it/datasets/mmcf/ . 원 사이트는 PDS에서 최적해 기준 약 30% 간선의 공용 용량 제약이 활성이라고 설명한다. 이는 해당 유량 최적해의 간선 비율이지 실제 도크의 평균 가동률이 아니다. PDS 원 시나리오 자체를 게임에 재현할 필요 없이 시간확장 및 용량 모형만 검증한다. Mnetgen의 생성기 결함은 고정 seed만으로 완전 재현을 보장할 수 없다는 실무적 경고다. 입력 해시, 컴파일러, 패치 SHA, 산출물 체크섬을 고정한다.

[확립/제안 적용] 다품목 용량의 단위 변환을 명시한다.

$$
\sum_{a\in\delta^+(i)}x_{ak}-\sum_{a\in\delta^-(i)}x_{ak}=b_{ik},\quad
\sum_k \alpha_{ak}x_{ak}\le u_a,\quad x_{ak}\ge0.
$$

x_ak는 품목 k의 간선 운송량[품목 단위/기간], b_ik는 노드별 순공급[같은 단위], α_ak는 품목 단위당 공유 자원 사용량[kg/개 또는 슬롯/개], u_a는 [kg/기간 또는 슬롯/기간]. 기간 총량과 순간 처리율을 섞지 않는다. PDS의 시간확장에서는 노드 (i,t)와 이동 (i,t)→(j,t+ℓ_a)을 사용하며 ℓ_a는 정수 기간. 저장용 간선의 용량은 재고 단위. 일반 다품목 모델 및 벤치마크의 근거는 https://commalab.di.unipi.it/datasets/mmcf/ 이며 게임의 변환은 제안이다.

시험 방식: 원본 목적값/가능해를 독립 LP에서 비교한 뒤, 양의 공급과 대체 경로·초기 재고를 모두 고려하여 임의의 선택된 공유 컷을 줄이고 불능 여부를 다시 계산한다. 단일 품목 각각의 가능해를 모았을 때 공용 용량을 위반하는 경우를 반드시 포함한다. 원 데이터에 최소 수정량이 정답으로 붙어 있다는 근거는 not found.

### 2.5 실제 제조 BOM·배치·자재 수지: TABLETS_MANUFACTURING

[관찰] Michael Simonis & Stefan Nickel (2023), Data in Brief 49, 109440, Generalized data model for real-world capacitated lot-sizing problems with linked lot sizes and backorders, https://doi.org/10.1016/j.dib.2023.109440 ; 발행사 https://www.sciencedirect.com/science/article/pii/S2352340923005401 . 데이터 저자 Michael Simonis (2023), Mendeley Data V4, https://data.mendeley.com/datasets/wt4s58xwj3/4 (DOI https://doi.org/10.17632/wt4s58xwj3.4 ). 9개 익명화 실제 의약품 제조 문제(단일 단계 4, 다단계 5), Excel 11시트, CC BY 4.0. 논문은 9개 데이터 모델 테이블을 설명하므로 데이터의 시트 수와 테이블 수를 같은 수로 해석하지 않는다. 별도 V1 다단계 5개 파일 data.xlsx는 사이트에 165 KB로 표기된다. https://data.mendeley.com/datasets/mm7yr6t7pp/1 . V4 전체 압축/원본 크기는 not found.

확보: V4의 Download All을 사용하고 버전·기여자·CC BY 4.0 표기를 보존한다. MODEL001–004와 SET1–5를 구분한다. SET5는 API 제조·벌크 혼합·포장의 세 단계 문제다. 데이터에 생산 링크를 나타내는 BOMItem 등을 포함하며 MIP 계수로 변환할 수 있다. https://data.mendeley.com/datasets/wt4s58xwj3/4 ; https://data.mendeley.com/datasets/wt4s58xwj3/1

[제안] 생산 변환기의 단위 검증용으로 다음 단순 재고 수지 잔차를 계산한다.

$$
e_{ikt}=I_{ik,t+1}-I_{ikt}-s_{ikt}-\sum_r B^+_{kr}y_{irt}+\sum_r B^-_{kr}y_{irt}+d_{ikt}.
$$

I는 기간 경계 재고[품목 단위], s는 외부 순유입[품목 단위/기간의 총량], y는 레시피 r 배치 수[배치/기간], B+, B-는 산출·투입[품목 단위/배치], d는 출고/수요 충족량[품목 단위/기간의 총량], i,k,t는 시설·품목·기간. e=0이 보존 조건이다. 입고 및 투입 지연·운송·폐기·백오더를 포함할 때 각 항을 확장하고 이벤트 순서를 맞춰야 한다. 이 식은 논문 원식의 복제가 아니라 데이터 가져오기 시험용 제안이다. 관련 생산계획 참조: Simonis & Nickel (2023), Computers & Industrial Engineering, https://doi.org/10.1016/j.cie.2023.109304 .

검증할 것: 시트 가져오기, 다단계 BOM, 품목 단위·기간, 링크된 배치, 공유 설비의 시간 상한, 수요/백오더의 명확한 의미. 정상 증인을 만든 다음 강제 계약 납기/배치 한도를 위반하게 변형할 수 있다. 원 자료는 백오더 허용 생산계획이므로 수요가 늦는 것 자체를 원 데이터의 불능 정답이라 하면 안 된다. 실제 자동차 BOM/수율·도로 및 사용자 제작 NPC 규칙, 정상/의도적 오류가 짝지어진 라벨, 최적 수리 정답, 플레이어 수리시간, 원본의 알려진 구체적 데이터 오류 목록: not found. 이 사례의 계수를 자동차 공장 보정에 복사하지 않는다. CC BY 조건을 준수해 파생 fixture에 변경 사실을 표시한다.

### 2.6 불능·최소 수정의 코드와 공개 경쟁 자료

[확립/관행] 다음 자료는 조건의 충돌 및 수정 집합 검증을 지원한다. 의미 없는 CNF 절 번호를 게임 플레이어에게 노출하는 대신 constraint_id → 편집 객체 → 원래 입력으로 역매핑해야 한다.

| 자산 / 출처 | 접근·라이선스·크기 | 가능한 검증과 결함/한계 |
|---|---|---|
| PySAT — Ignatiev, Morgado, Marques-Silva (2018), SAT, 428–437, https://doi.org/10.1007/978-3-319-94144-8_26 ; https://github.com/pysathq/pysat | pip install python-sat 또는 소스 clone; MIT; 포함 solver별 조건 확인. 패키지 총크기 not found | MUSX는 삭제 기반 단일 MUS, 전체 열거 미지원; LBX는 MCS 계산·열거 가능, 원 최적화 구현의 모든 휴리스틱이 아님. https://pysathq.github.io/docs/html/api/examples/musx.html ; https://pysathq.github.io/docs/html/api/examples/lbx.html |
| SAT Competition 2011 MUS/GMUS | 대회 원본 https://www.cril.univ-artois.fr/SAT11/ 에서 MUS 선택본 606 MiB, 그룹 MUS 593 MiB, 전체 제출 MUS 1.4 GiB; 솔버 소스 아카이브 183 MiB. 일괄 데이터/솔버 재배포 허가 not found | clause 또는 그룹의 최소 불만족 검증, 경쟁 결과 재현. 게임 지도나 편집 정답이 아님. 이전 대회 데이터 및 환경으로 현대 성능 절대 기준 불가. 페이지 자체가 일부 정보 누락 및 외부 분석에 대한 이견을 밝힘 |
| MiniZinc Challenge Archive | https://github.com/MiniZinc/mzn-challenge ; https://www.minizinc.org/challenge/2026/ ; clone 후 연도별 모델/데이터와 compiler 버전 고정. 2026년 대회 규정은 solver당 100개 인스턴스; 최근 제출 MIT 요구, 예전 모델은 라이선스 상이 또는 없음 | 유한 도메인/정수/글로벌 제약 문제에서 solver 상태 비교. 모든 문제의 UNSAT·원인 라벨 수, 전체 archive 크기, 개별 결함 not found. 라이선스는 문제 디렉터리별 확인 |
| Unsolvability IPC 2016, Lipovetzky·Muise 공개 저장소 | https://github.com/AI-Planning/unsolve-ipc-2016 ; clone 후 domains, planners, analysis, utilities 확인. 대회 재현 스크립트와 생성기 포함; 정확한 인스턴스 수·용량·전체 라이선스 not found | 상태전이 문제의 불능 판정, 진행도/해금 테스트의 구조적 참고. 공급계약·실차량·지도 수리시간 정답 없음. 공개 소스라고 모든 파일에 재배포 라이선스가 있다는 뜻 아님 |

Marques-Silva (2010), ISMVL, 9–14, Minimal Unsatisfiability: Models, Algorithms and Applications 및 Mencia, Previti, Marques-Silva (2015), IJCAI, 1973–1979, Literal-Based MCS Extraction은 PySAT 문서의 원 방법 참조다. https://pysathq.github.io/docs/html/api/examples/musx.html ; https://pysathq.github.io/docs/html/api/examples/lbx.html . SAT Competition의 원 대회 규칙은 최소 불만족이 아닌 집합을 반환하면 오답으로 본다. https://satisfiability.org/competition/2011/rules.pdf (규칙의 검색 결과 텍스트 확인, PDF 페이지 전수 검토하지 않음).

[확립] 하드 제약 B는 유지하고, 편집 가능 제약 C의 일부를 제거하는 진단 모델을 두면,

$$
U\subseteq C:\quad \neg SAT(B\cup U),\quad
\forall c\in U,\ SAT(B\cup(U\setminus\{c\})).
$$

U는 MUS. 수정 집합 V는

$$
V\subseteq C:\quad SAT(B\cup(C\setminus V)),\quad
\forall c\in V,\ \neg SAT(B\cup(C\setminus(V\setminus\{c\}))).
$$

U,V는 제약 ID 집합, SAT는 해당 모형의 해 존재 여부, |V|는 제약 그룹 개수[건]. subset-minimal은 더 작은 부분집합이 수리하지 못한다는 뜻이며, globally minimum cardinality와는 다르다. 또한 제약 삭제가 실제 지도 편집과 동치가 아니다. 하드 규칙 및 계약을 보존하는 유효 편집 e만 허용하고 실제 모형을 새로 생성해 재검증한다. 출처: https://doi.org/10.1007/s10601-023-09344-5 ; https://pysathq.github.io/docs/html/api/examples/lbx.html .

[제안] 최소 편집 수 또는 디자인 비용을 목적함수로 두되, 단위가 다른 편집량을 그냥 더하지 않는다.

$$
E^*=\arg\min_{E'\subseteq E}\sum_{e\in E'}w_e,\quad F(M\oplus E',R,x_0,C,H,\omega)=1.
$$

w_e는 무차원 편집 점수 또는 일관된 비용 단위, M⊕E'는 적용한 지도. 가중치, 허용 연산 및 잠금 정책은 제작자 결정이며 현실 공장 비용으로 간주하지 않는다. 실제 후보가 서로 영향을 주면 합산 점수의 적절성도 시험해야 한다. 최소성은 허용한 편집 공간에 대해서만 주장한다.

**재사용 가능한 작고 완전한 공개 정답 예:** PySAT LBX 공식 문서의 예는 3개 soft 단위절 x1, x2, x3와 서로 두 개를 동시에 참으로 할 수 없게 하는 3개 hard 절로 구성된다. 해를 얻으려면 soft 절 중 둘을 포기해야 한다. 공개 기대 MCS는 {1,2}, {1,3}, {2,3}; MUSX는 그 중 하나의 두 soft 절 충돌을 반환한다. 3개 변수·6개 절(문서 WCNF 예). https://pysathq.github.io/docs/html/api/examples/lbx.html ; https://pysathq.github.io/docs/html/api/examples/musx.html . 단일 정답만 허용하는 채점기가 합법적인 대안을 오탐 처리하는 버그를 이 예로 검사한다. 현실 공장에서는 세 선택지 간 상호배제·공용 설비에 대응할 수 있지만, 이를 곧바로 생산 BOM 데이터라고 부르지 않는다.

### 2.7 불능을 일부러 만드는 산업 연구: Senthooran 등의 공개 논문

[관찰] Ilankaikone Senthooran, Matthias Klapperstueck, Gleb Belov, Tobias Czauderna, Kevin Leo, Mark Wallace, Michael Wybrow, Maria Garcia de la Banda (2023), Constraints 28, 203–243, Human-centred feasibility restoration in practice, https://doi.org/10.1007/s10601-023-09344-5 ; 공개 HTML https://link.springer.com/article/10.1007/s10601-023-09344-5 . 이전 일반 보고서에서 사용하지 않은 직접적으로 관련된 사례다.

실제 공장 배치, 물 관리, 수소 생산 문제에 불능 진단과 수정 시각화를 평가했다. 특히 물 관리에서는 동일 분배망(저수지 11개, 전달 노드 9개, 연결 46개)의 운영 변수를 바꾸어 12개월/60개월 계획 각각 7개, 총 14개 불능 문제를 만들었다. 저장·이동·방류의 상하한 제약이 주입 원인이었다. 해당 연구는 주입한 충돌 수와 최소 cardinality 수정 집합 크기를 비교했다. 수소 생산의 XL4에서는 모든 MUS 열거가 시간초과했고, 한 MUS만 찾도록 한 방법이 열거보다 느린 예외도 있었다. 출처: 동일 논문 §§9–10, https://link.springer.com/article/10.1007/s10601-023-09344-5 .

공개 논문은 결과 표와 절차를 제공하지만 본 조사에서 원본 정상/변형 인스턴스 전체, 다운로드 가능한 재현 코드, 개별 문제의 라벨 파일·라이선스 및 원시 참가자 로그: not found. 논문의 공개 접근 권한을 해당 산업 자료의 재배포 권한으로 해석하지 않는다.

[관찰] 전문가 10명(학계 5명, 산업계 5명), 세 유형의 충돌 표현에 대한 정성 연구에서 전원이 제시한 과제(충돌 탐색과 MCS 선택)를 완료했으며 전원이 유용하다고 답했고 7/10이 강하게 동의했다. 그래프와 네트워크를 함께 선호한 참가자 5/10, 그래프만 2/10. 세션에는 15분 소개, 10–15분 훈련, 20–25분 자료 수집이 포함되며, 참가자들은 새 불능 사례 두 개를 기본으로 탐색했다. 사용자 인터페이스 버그와 즉시 피드백·그룹화 안내·색상 개선 요청도 보고했다. 이 수치는 해당 전문가 연구의 분모와 세션 시간이며 각 플레이어의 수리 완료 시간이나 대조군 대비 효과가 아니다. https://link.springer.com/article/10.1007/s10601-023-09344-5 (§10). 무작위 대조 비교, 개별 수리시간[s]의 데이터셋, 지도 편집자에 대한 일반화 효과 크기: not found.

[제안] TAKT의 공장/도로 지도에서는 단순 오류 목록, 제약 그래프, 지도 위치 하이라이트를 분리 가능한 뷰로 제공한다. 완전 열거가 지연되는 경우 첫 증명 및 제한된 후보를 보여주되 모든 원인을 찾았다고 하지 않는다. 시각화 선택을 게임에서 실험하되 위 연구의 선호 비율을 목표로 강제하지 않는다.

### 2.8 실제 게임 실행 증인: Factorio Learning Environment

[관찰] Jack Hopkins, Mart Bakler, Akbir Khan (2025), Advances in Neural Information Processing Systems 38, Datasets and Benchmarks Track, Factorio Learning Environment, https://papers.neurips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html . 최종 학회 초록은 고정 자원 lab-play 33개 제한 과제(3개 설정)와 절차 생성 맵 open-play를 설명한다. 이전 프리프린트 초록은 8개 과제로 표시되므로 혼용하지 않는다. https://arxiv.org/abs/2503.09617

확보: https://github.com/JackHopkins/factorio-learning-environment ; README 기준 Docker, Python 3.10+, pip install 'factorio-learning-environment[eval]' 또는 uv sync 후 fle cluster start, fle eval --config configs/gym_run_config.json. 논문 버전과 현재 SDK/config는 별도로 SHA 및 게임 빌드를 고정해야 한다. 패키지 MIT: https://github.com/JackHopkins/factorio-learning-environment/blob/main/pyproject.toml ; 저자 소개 https://jackhopkins.github.io/projects/factorio-learning-environment . 단, Factorio 게임은 독점 라이선스이며 무료 headless 다운로드 가능하다는 사실이 소스·아트·유료 게임의 MIT 재배포를 뜻하지 않는다. https://www.factorio.com/download ; https://factorio.com/terms-of-service . 게임 엔진 전체 용량·저장소 모든 데이터의 크기 및 각각의 이용권은 not found; 사용 조건을 검토한다.

검증할 것: 규칙을 고정한 실행, 목표 달성 여부, 자원 제한이 있는 목표 과제와 개방적 성장 과제 구분. 실제로 모델이 복잡 자동화에 실패하더라도 그 과제가 불가능함을 뜻하지 않는다. 논문 저자들은 에이전트의 공간 추론/복잡 자동화 한계를 보고한다. 해당 결과를 인간 제작자나 TAKT 엔진으로 전이할 근거 없음. 목표 생산성을 납기 수량으로 바꾸어 검증하는 것은 본 연구의 제안이다. 정상/의도적 불능 사용자 지도 쌍, 수리 편집 원인 라벨, 인간 비교 실험 로그: not found.

[제안] 계약 c의 달성은 FLE처럼 실제 실행에서 관측하되, 생산율 자체와 출고/계약 귀속을 분리한다. 목표율 r=Q/Δt[품목 단위/s]이고 Q는 시간창 내 새로 생산된 양, Δt는 시뮬레이션 초. 납기 계약은 q_c(d_c)≥D_c의 누적 귀속량[품목 단위]으로 검사한다. 한 품목 생산량을 여러 계약에 중복 귀속하지 않는다. 정해진 시간창 내 실패는 정책 실패일 수 있으므로 불능 증명으로 사용하지 않는다. 방법적 참고: 위 FLE 최종 학회 초록.

## 3. (c) 공개 숫자의 전이 한계

| 숫자/단위·분모 | 실제 의미 | 전이 가능 조건 및 금지 |
|---|---|---|
| OSRM car speed.feature 도로별 예시 10–90 km/h(생활도로 10, motorway 90) | 프로필에 대한 기대 라우팅 속도; 실차 관측 아님 | 반올림 허용 회귀 테스트만; 자동차 트럭 속도 보정 불가. https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/speed.feature |
| DIMACS RMF c1=1, c2=10000 | 생성기의 용량 매개변수(추상 단위) | 같은 생성기·포맷·seed에서만 입력 재현; 도크 개/h 아님. https://coral.ise.lehigh.edu/flow-challenge-2-0/max-flow-instances-and-generators/ |
| PDS 11상품, 약 30% 공용 간선 제약 활성 | 특정 문제의 상품 수 및 최적해 간선 분율 | 시간확장/공유 용량 검증; 공장 가동률 추정 금지. https://commalab.di.unipi.it/datasets/mmcf/ |
| Tablets 9개 문제(4 단일·5 다단계) | 실제 산업 생산계획 사례 수 | 레시피·배치·데이터 변환 시험; 자동차의 통계적 대표 표본 아님. https://data.mendeley.com/datasets/wt4s58xwj3/4 |
| SAT MUS 606 MiB, GMUS 593 MiB | 다운로드 크기 | 원 문제와 해/최소성 확인; 공급망 진단 지연 시간 아님. https://www.cril.univ-artois.fr/SAT11/ |
| 산업 불능 연구 14개 물 관리 문제, 전문가 7/10 강한 유용성 동의 | 변형 문제 개수 및 주관 평가 인원 분율 | 불능 주입·시각화 가설의 근거, 게임 수리시간 감소율로 사용 금지. https://doi.org/10.1007/s10601-023-09344-5 |
| FLE lab-play 33개 과제 | 최종 학회판 평가 문제 수 | 게임 실행 증인 설계, 인간 수리 성과 아님. https://papers.neurips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html |

다음 외부 수치 요청 결과: 해당 게임 판의 원인별 발생 비율, 실제 지도 진단 정밀도/재현율, 사람의 수리시간 중앙값·분산·완료율, 실용적 시간 절감 목표, 최소 편집 가중치의 권장 범위, 차단 기준에 따른 게시 이탈률, 실제 게임 규모별 진단 p95: **not found**. 서로 다른 분모의 공개 숫자를 합쳐 설계 범위를 만드는 것은 불채택.

## 4. (d), (e) 검증 자산을 하나의 하니스로 만드는 구체 설계

### 4.1 데이터 봉인과 정상/고장 짝 생성

[제안] 두 개 층을 운영한다. 공개 자산 그대로의 모듈 적합성(외부 oracle)과, 자체 판 schema에 맞춘 파생 정상/고장 쌍(게임 검증). 자산을 가져온 순간 소스 URL, license, author, upstream_commit_or_version, download_sha256, original_format, unit_dictionary, transformation_commit, mutation_seed를 남긴다. 합성 정상 판과 파생 판에 parent_hash를 두고 같은 계열 전체를 동일 split에 묶는다. 예를 들어 원본 Mnetgen 한 그래프에 20개 용량 변형을 만들어 train/test 양쪽에 나누면 구조 유출 위험이 있으므로 홀드아웃은 원본 그래프와 BOM 계열을 분리한다(20은 예시 설계치).

| 계열 | 정상 증인 | 의도적으로 망가뜨리는 변형 | 사람 라벨/독립 판정 |
|---|---|---|---|
| road | OSRM 방향/접근 기대값에 맞는 경로 | 정방향 금지, 회전 금지, 차종 제한, 차고 연결 누락 | 경로 ID·차량별 도달 집합; 불필요 고립 노드는 정상 |
| balance | 실제/합성 BOM을 만족한 정수 생산·운송 일정 | 원료 수량 부족, 잘못된 단위, 대체 레시피 제거 | 부족량·품목·제약 기간 |
| cuts | 단일/다품목 유량 가능 증인 | 공유 용량 감소, 동시 수요 증가, 시간창 축소 | 컷·수요·부족량 및 단위 |
| planning | 진행도에 맞는 행동 순서 | 순환 해금, 기한 내 필수 행동 불가, 재고로 우회 가능한 정상 | 행동 시퀀스/불능 증명 |
| repair | 이전 정상 revision | 1개 오류·복수 오류·대체 수정 | 허용 편집 집합, 잠금, 복수 최소 수리 정답 |

자료 근거: https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature ; https://data.mendeley.com/datasets/wt4s58xwj3/4 ; https://commalab.di.unipi.it/datasets/mmcf/ ; https://github.com/AI-Planning/unsolve-ipc-2016 ; https://pysathq.github.io/docs/html/api/examples/lbx.html . 라벨은 주입 이력만으로 확정하지 않는다. 원인이 가려지는 복수 오류, 주입했지만 여전히 가능, 여러 정상 수정, 잘못된 추상 모형 때문에 생긴 가짜 오류가 있다. 두 명의 검토자가 별도 작성하고 의견 불일치와 adjudication을 기록한다. 이 작업은 제안이며 외부 또는 내부 독립 라벨 완료: not found.

정답 증인은 feasible이면 시간·자원·재고·계약 귀속을 충족하는 일정, infeasible이면 실제 게임을 포함하는 완화의 컷/모순 또는 완전모형의 검증 가능한 불능 근거, unknown이면 이유(시간 제한, 결측, 모형 범위). 편집 정답에는 allowed_edits, protected_fields, repair_sets, certificate_scope, edit_cost_definition을 저장한다. 자동 진단기 자신이 생성한 라벨만 독립 oracle로 사용하지 않는다.

### 4.2 이번 채팅에서 실행한 합성 완전탐색 예

이 절은 기존 일반 보고서의 F00–H01 손계산 예와 다른, **실제로 실행한 소형 JavaScript 비교**다. 외부 인스턴스를 실행한 것이 아니며 실제 엔진 성능·통계적 일반화·독립 이중 라벨링은 아니다. 목적은 정상/실패 쌍, 공유 용량, 복수 대체 수리, 정수 배치 상호작용과 채점식을 작게 재현하는 것이다. 설계 방법은 PySAT의 MCS 예와 산업 불능 주입 연구에서 착안: https://pysathq.github.io/docs/html/api/examples/lbx.html ; https://doi.org/10.1007/s10601-023-09344-5 .

[합성 모형] 품목 i∈{0,1}마다 독립 원료 공급 → 제조 → 납품 경로 하나, 고객에 최초 완제품 재고 h_i, 의무 수요 d_i. 신규 생산 x_i를 완성 로트 단위 그대로 전량 운송한다(초과 인도 허용, 초과량은 계약에 중복 귀속하지 않음). 모든 신규 물량이 공용 자원 슬롯을 하나씩 사용하며 모든 운송/생산 경로의 총 지연은 lead_i. 모델은 전체 검증 기간의 총 용량으로 단순화하며 동시성·트럭·시간대·대체 경로 없음. 이 toy에서는 다음이 정의상 필요충분하다.

$$
x_i\in\{0,\ldots,12\},\quad x_i+h_i\ge d_i,\quad b_ix_i\le a_i,\quad x_i\bmod l_i=0,
$$

$$
x_i>0\Rightarrow(R_i=1\land \lambda_i\le t_i),\qquad x_0+x_1\le K .
$$

x_i,h_i,d_i는 완제품 개수[개], b_i는 원료[개/완제품 개], a_i는 해당 원료 가용량[개], l_i는 로트 크기[개], R_i는 방향 도달 이진값, λ_i와 t_i는 합성 기간 단위 지연 및 납기, K는 전체 기간 슬롯[슬롯], 각 x는 1 슬롯/개. 탐색 상한 12는 의도적으로 정한 이 toy의 하드 조건이며 일반 게임에서 임의 상한으로 불능을 증명하면 안 된다.

기준: d=(2,2), h=(0,0), a=(6,8), b=(2,3), l=(1,1), R=(true,true), 약연결=(true,true), λ=(1,1), t=(2,2), K=5. 합성 입력 수치로 실제 도메인 보정값이 아니다.

허용 편집은 road0/1을 true, raw0/1을 12b_i로, lead0/1을 1로, lot0/1을 1로, cap을 24로 바꾸는 9개 연산이다. 최소 변경은 이 **고정 값의 연산 집합에서 포함관계 최소**이지 물리적 최소 용량/최소 시간 수정이 아니다. 의무 수요·BOM·납기·초기 완제품 재고·x 범위는 잠근다. 실제 게임에서 road·lead·lot을 수정할 권한이 없다면 그 연산을 금지해야 한다. 특히 물리 보정값을 조작하는 수리안을 그대로 노출하지 않는다.

기준 B0은 순수요 d-h가 양수인 경우 약연결과 개별 원료 필요량을 확인한다. 제안 T는 13²개 정수 생산 조합으로 feasibility를 확인하고, 2⁹-1개의 비어 있지 않은 편집 부분집합을 검사하여 포함관계 최소 수정안 전체를 구한다. 비교 라벨은 미리 적은 **최소 수리 연산 ID들의 합집합**이며, 물리적 고장의 단일 원인 집합이 아니다. 따라서 raw 및 lot의 대안이 모두 맞을 수 있다. 동일한 원인 카테고리와 편집 정답을 따로 기록해야 한다.

| ID | 기준 대비 변경 | 수작업 예상 라벨(편집 후보 합집합) | 실제 B0 출력 | 실제 T 최소 수정 집합 / 수정 후 증인 x |
|---|---|---|---|---|
| D0 | 없음 | ∅ | ∅ | 정상 (2,2) |
| D1 | road0=false, 약연결 유지 | road0 | ∅ | {road0} → (2,2) |
| D2 | raw=(6,3) | raw1 | raw1 | {raw1} → (2,2) |
| D3 | lead=(3,1) | lead0 | ∅ | {lead0} → (2,2) |
| D4 | cap=3 | cap | ∅ | {cap} → (2,2) |
| D5 | h=(2,0), road0=false, weak0=false | ∅ | ∅ | 정상 (0,2) |
| D6 | raw=(2,8), road1=false | raw0, road1 | raw0 | {road1,raw0} → (2,2) |
| D7 | lot=(3,1), raw=(4,8) | raw0, lot0 | ∅ | {raw0} → (3,2); {lot0} → (2,2) |
| H2(구조적 예시 홀드아웃) | lot=(1,4), raw=(6,12), cap=4 | lot1, cap | ∅ | {lot1} → (2,2); {cap} → (2,4) |

D7은 원료가 개별 수요를 만족하는 듯 보이나 실제 3개 로트 때문에 6개 원료가 필요하다. H2는 원료와 개별 수요량이 맞아도 4개 로트와 공유 슬롯이 충돌한다. H2는 이 보고서에 노출된 사례이므로 실제 비공개 홀드아웃과 동일하지 않으며 개발자가 이미 본 사례를 이후 최종 검증에 쓰면 안 된다. D5는 끊긴 길이 있어도 최초 재고로 해당 계약을 만족할 수 있는 정상 대조다.

재현 코드(외부 패키지 없음, Node.js로 실행 가능. 이번 채팅에서 동일 논리의 JavaScript를 실행했다. 별도 코드 파일은 커밋하지 않으며, 아래를 복사하여 실행한다.):

    const base={d:[2,2],h:[0,0],raw:[6,8],bom:[2,3],lot:[1,1],
      road:[true,true],weak:[true,true],lead:[1,1],due:[2,2],cap:5};
    const cases=[
      ["D0",{},[]],
      ["D1",{road:[false,true]},["road0"]],
      ["D2",{raw:[6,3]},["raw1"]],
      ["D3",{lead:[3,1]},["lead0"]],
      ["D4",{cap:3},["cap"]],
      ["D5",{h:[2,0],road:[false,true],weak:[false,true]},[]],
      ["D6",{raw:[2,8],road:[true,false]},["raw0","road1"]],
      ["D7",{lot:[3,1],raw:[4,8]},["lot0","raw0"]],
      ["H2",{lot:[1,4],raw:[6,12],cap:4},["lot1","cap"]]
    ];
    const keys=["road0","road1","raw0","raw1","lead0","lead1",
      "lot0","lot1","cap"];
    function witness(m){
      for(let a=0;a<=12;a++) for(let b=0;b<=12;b++){
        const x=[a,b];
        if(a+b<=m.cap && x.every((v,i)=>
          v+m.h[i]>=m.d[i] && v*m.bom[i]<=m.raw[i] &&
          v%m.lot[i]===0 && (v===0||(m.road[i]&&m.lead[i]<=m.due[i]))))
          return x;
      }
      return null;
    }
    function patch(m,p){
      const n=JSON.parse(JSON.stringify(m));
      for(const k of p){
        if(k==="cap"){n.cap=24;continue;}
        const a=k.slice(0,-1),i=Number(k.slice(-1));
        n[a][i]={road:true,raw:12*n.bom[i],lead:1,lot:1}[a];
      }
      return n;
    }
    function repair(m){
      if(witness(m)) return [];
      let found=[];
      for(let mask=1;mask<(1<<keys.length);mask++){
        const p=keys.filter((k,i)=>mask&(1<<i));
        if(witness(patch(m,p)))found.push(p);
      }
      return found.filter(p=>!found.some(q=>
        q.length<p.length&&q.every(k=>p.includes(k))));
    }
    function baseline(m){
      let b=[];
      for(let i=0;i<2;i++){
        const n=Math.max(0,m.d[i]-m.h[i]);
        if(n&&!m.weak[i])b.push("road"+i);
        if(n*m.bom[i]>m.raw[i])b.push("raw"+i);
      }
      return b;
    }
    const rows=cases.map(([id,changes,g])=>{
      const m={...base,...changes},r=repair(m);
      return {id,g,b:baseline(m),t:[...new Set(r.flat())],
        w:witness(m),r,rw:r.map(p=>witness(patch(m,p)))};
    });
    function score(rows,k){
      let tp=0,fp=0,fn=0;
      for(const r of rows){
        tp+=r[k].filter(x=>r.g.includes(x)).length;
        fp+=r[k].filter(x=>!r.g.includes(x)).length;
        fn+=r.g.filter(x=>!r[k].includes(x)).length;
      }
      return {tp,fp,fn,P:tp+fp?tp/(tp+fp):null,
        R:tp+fn?tp/(tp+fn):null};
    }
    console.log(JSON.stringify({rows,
      dev:[score(rows.slice(0,-1),"b"),score(rows.slice(0,-1),"t")],
      holdout:[score(rows.slice(-1),"b"),score(rows.slice(-1),"t")]},null,2));

[실행 결과] 개발 8판: B0 TP=2, FP=0, FN=6, precision=1, recall=0.25; T TP=8, FP=0, FN=0, precision=1, recall=1. 홀드아웃 예제 1판: B0 TP=0, FP=0, FN=2, precision=N/A, recall=0; T TP=2, FP=0, FN=0, precision=recall=1. T의 출력 수정은 8개 개발 판에서 7개 집합(불능 6판 중 D7에 대안 두 개), H2에서 2개 집합으로 모두 toy의 증인을 가진다. 정상 D0/D5는 둘 다 경고하지 않는다. B0은 개발 불능 6판 중 2판에서만 경고했다. 이 숫자들은 위 코드의 이번 실행에서 얻은 합성 결과이며 외부 논문값이 아니다. B0는 일부러 약한 기준으로 두었고, 전역적으로 작은 toy를 전수 탐색한 T에 유리하다. T의 계산 복잡도는 편집 연산 수에 따라 지수적으로 커지므로 실게임 대규모로 전이할 수 없다. 코드의 witness와 repair는 같은 모형을 공유하므로 게임과 독립적인 검증기를 확보했다는 주장도 하지 않는다. 수리시간의 컴퓨터 실행 초/인간 실제 초 모두 미계측(not found); 실제 플레이어 수리시간을 합성하지 않는다. 독립 라벨러와 비공개 holdout을 추가하면 그 결과가 최종 근거다.

## 5. (e) 재현 가능한 실제 플레이어 비교와 반증 조건

### 5.1 진단 기계 성능

[제안] A_m은 판 m에 출력한 중복 제거 라벨, G_m은 독립 정답 라벨. 원인과 편집 대안은 각각 다른 G를 저장한다. 여러 유효한 컷/수정이 있는 경우 정답 동치 집합 또는 허용된 증인 검증을 사용한다. 조합으로만 유효한 수정은 후보 집합 단위로 채점하며 개별 원인 precision과 혼합하지 않는다.

$$
TP=\sum_m|A_m\cap G_m|,\quad FP=\sum_m|A_m\setminus G_m|,
\quad FN=\sum_m|G_m\setminus A_m|,
$$

$$
P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN},\quad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

분모는 라벨 건수(맵 수가 아님); 0이면 N/A. 정상 판 하드 오차단율 FP_map/N_feasible은 정상 판을 분모로 하며, unknown 및 시간초과는 별도 분모 N_all의 비율로 남긴다. candidate validity=전체 모형과 잠금을 만족한 제시 수정 집합 수/제시한 수정 집합 수. 지도 단위와 원인 단위를 분리한다. 기본 precision/recall 정의는 Manning, Raghavan, Schütze (2008), Introduction to Information Retrieval, Cambridge University Press §8.3, https://nlp.stanford.edu/IR-book/pdf/irbookonlinereading.pdf (기존 보고서 공통 참조). 위의 최소성 평가를 독립 구현으로 검사하는 방법은 https://pysathq.github.io/docs/html/api/examples/lbx.html 및 https://doi.org/10.1007/s10601-023-09344-5 에 근거한다.

[제안] 공개 테스트 단계: 같은 외부 instance, 같은 입력 SHA, solver 버전·머신·시간 제한 고정. OSRM·수치 유량·SAT 결과는 각자의 문제 단위로 기록; 완전 게임 성적에 합산하지 않는다. 하니스는 original_case_id, map_hash, source_license, build, case_family, expected_verdict, actual_verdict, certificate_check, expected_root_causes, shown_root_causes, expected_repair_sets, candidate_valid, timeout, wall_ms를 저장한다. 속도는 p50/p95와 N을 함께 제시한다. 모든 실패를 무시하고 성공한 실행만으로 평균을 계산하지 않는다. DIMACS와 MiniZinc 경쟁의 공통 문제·미완료 처리 참고: https://coral.ise.lehigh.edu/flow-challenge-2-0/max-flow-instances-and-generators/ ; https://www.minizinc.org/challenge/2026/ .

### 5.2 사람의 실제 수리시간: 공개 연구가 채우지 못한 부분

[제안] 목적은 단순 문구 선호가 아니라 제작자가 원래 필수 계약을 보존하고 지도 수리를 완료하는가다. 기계 비교 B0(약연결+개별 수지)와 T(결합 검증)는 진단 품질용으로 사용한다. 사람 비교에서는 동일한 정확한 판정기를 사용한 B1(불능 상태+대상 계약, 일반 오류 표시)과 T1(원인·컷/부족량·복수 수리 후보·지도 하이라이트)을 무작위 배정하여 설명 자체의 효과를 식별한다. 실제 출시 후보에서 자동 수정 버튼까지 포함한다면 그것은 또 다른 실험 팔이다. 물 관리 전문가 연구가 그래프+네트워크 등 복수 시각화를 사용한 근거: https://doi.org/10.1007/s10601-023-09344-5 . 직접적인 게임 효과는 미확인이다.

- 참가자: 실제 지도 편집자 또는 목표 모집단에 맞는 참가자. 경험 수준별 층화, 연습 과제 별도. 파일럿 예시 24명(설계치; 검정력 근거 not found), 본 시험은 시간 분산·효과 크기·지도 내 상관을 확인해 산정.
- 과제: 공개 자산 파생 케이스와 실제 게임 작성자(실험 참가자와 별개)가 만든 비공개 케이스. B1/T1에 같은 원인 유형의 다른 지도 계열을 교차 배정하고 AB/BA 순서 균형화. 정답을 이미 본 지도 재노출 금지. 정상 경고 없음, 일방통행, 다품목/배치·해금, 복수 수리 및 잠금 케이스 포함. 홀드아웃은 개발자에게 비공개로 SHA를 봉인하고 다른 제작자가 보관한다. H2는 사전 노출된 연습 사례일 뿐.
- 두 팔 모두 허용 편집·계약을 명시. 설계 예로 시간 상한 τ=600초를 공통 적용. 실제 사용자 수리시간이 이보다 짧다는 외부 근거는 not found. 검사 응답 속도/자동 편집 여부는 양팔 동일하게 하거나 별도 요인으로 사전 등록.
- 로그: player_id(익명), experience, task_id, map_hash, arm, order, t_expose, t_first_valid, timeout, abandon, edit_count, recheck_count, help_count, protected_fields_preserved, final_hash. 독립 채점자는 실험 팔을 숨기고 실제 판의 유효 수리와 잠금 위반을 판정한다. 개인정보를 제거한 공개용 로그와 동의 범위를 별도로 설계한다.

ISO 9241-11:2018의 사용 맥락/효과성·효율성 기준은 https://www.iso.org/standard/63500.html (기존 조사 공통 참조). 전문가 연구는 훈련·관찰·설문을 사용했지만 무작위 지도 수리시간 비교의 공개 데이터는 not found. https://link.springer.com/article/10.1007/s10601-023-09344-5 .

$$
S_i=\mathbf{1}\{\text{유효 수리 완료 및 }t_{1i}-t_{0i}\le\tau\},\quad
Y_i=\begin{cases}t_{1i}-t_{0i}&S_i=1\\ \tau&S_i=0.\end{cases}
$$

i는 참가자×과제 시도, t0은 설명 노출 실제 시각[s], t1은 최초 유효 수정 재검사 통과 시각[s], τ는 동일 제한[s]. S_i는 이진, Y_i는 실패에 상한을 부여한 복합 점수[s]이며 실패의 실제 수리시간이라고 부르지 않는다.

$$
p_{\rm repair}=\frac{\sum_i S_i}{N},\qquad
\Delta_Y=\overline Y_{T1}-\overline Y_{B1},\qquad
\Delta_p=p_{T1}-p_{B1}.
$$

N은 해당 팔에 배정되어 시작된 모든 유효 과제 시도 수(포기·실패 포함), ΔY는 초, Δp는 비율 또는 100Δp[%p]. 동일 참가자 내 관측은 독립이 아니므로 참가자 군집과 지도 계열을 고려하여 사전 지정한 분석(참가자 단위 차이/군집 부트스트랩 또는 혼합 모형)으로 신뢰구간을 추정한다. 시간 상한·사용자별 성적·성공자만의 실제 시간 분포도 별도 공개한다. 이 식은 실험 정의이고 관측값은 not found. 정확한 조사 모집단·기간과 설정이 일치하기 전 기존 전문가 연구의 비율을 TAKT 효과값으로 가져오지 않는다.

### 5.3 명시적 반증 계약

[제안] 다음 기준은 연구자가 제안한 판정 방식이며 제품 소유자가 승인한 임계치가 아니다. 외부에서 정해진 보편 수리시간·precision 목표는 not found.

| 가설 | 채택에 필요한 관찰 | 반증·보류 |
|---|---|---|
| 수학적 불능 판정의 건전성 | 독립 실행 증인 또는 증명 검사, 잠금 및 모형 범위 확인 | 정상 증인이 있는 판을 확정 불능으로 차단한 유효 반례 한 개라도 있으면 해당 차단 규칙 보류 |
| 원인/수리 진단 | 비공개 holdout에서 B0보다 높은 원인 재현율, 정밀도 저하가 사전 허용 범위 이내, 복수 대안 집합 정확성 | recall 악화, 잘못된 원인 또는 불필요한 편집 증가; 모형 자체 누락 발견 |
| 수정의 정확성 | 확정 수리 후보 모두 완전 엔진 재검증 및 잠금 보존 | 한 충돌만 해소하고 다른 계약 실패, 물리 규칙을 편집하여 통과 등은 확정 후보 불합격 |
| 플레이어 효과 | T1−B1 복합 시간 점수 감소, 유효 완료율 악화 없음(사전 한계·CI 기준) | 수리시간이 증가하거나 완료율이 떨어짐; 신뢰구간이 넓으면 보류이지 효과 입증 아님 |
| 일반화/운영 | 다른 지도/BOM 계열과 숙련층에서 결과 재현, unknown·지연·오차단 보고 | 공개 예제에만 성능이 높음, 신규 계열 실패, 지나치게 느린 완전 열거; 의도적 난제에 대한 하드 차단 남용 |

시간 개선률이 목표라면 관심 효과를 파일럿 이전 또는 본 시험 이전에 사전 등록한다. 예시 20% 같은 숫자를 공개 문헌의 입증된 권장 기준으로 발표하지 않는다. 성공률과 시간에 상충이 있으면 어느 값을 우선할지 제품 소유자 판정으로 남긴다. MUS 열거 지연의 실제 사례와 정성 연구의 한계: https://doi.org/10.1007/s10601-023-09344-5 ; 재현 가능한 solver 경쟁 관행: https://www.cril.univ-artois.fr/SAT11/ ; https://www.minizinc.org/challenge/2026/ .

## 6. 구현 및 재사용 우선순위, 결론과 한계

[제안] 첫 구현은 BSD-2-Clause OSRM 합성 접근 사례 및 MIT PySAT의 작은 정답 예제를 해당 권리 고지와 함께 참고하고, 게임 고유 정상/고장 쌍은 자체 작성한다. 실제 의약품 제조 자료는 CC BY 4.0 출처 표시 후 독립 변환 시험을 수행한다. CommaLAB/DIMACS/IPC/SAT archive는 라이선스 명확화 및 버전 고정 후 활용한다. 대형 테스트를 실제 편집기의 단위테스트에 전부 넣기보다 모듈 회귀/오프라인 성능/플레이어 시험을 분리한다. FLE의 실행 증인 개념을 빌리되 Factorio 게임 자체를 재배포하지 않는다. 이 우선순위는 연구자의 결정이고 프로젝트의 공식 채택 결정은 아니다.

중요한 제한: 공개 카탈로그의 다운로드 가능성을 확인했지만 실제 파일의 전수 다운로드·실행, 라이선스 조항의 파일별 법적 검토는 하지 않았다. OSRM 일부 직접 페이지 열기 실패, IPC 정확한 크기와 권리 미확인, 산업 연구의 원 데이터 및 인간 로그 미확보, 게임 전용 전체 fixture not found. 소형 toy 실험은 이번에 계산했으나 동일 게임 코드·독립 라벨·실제 참가자에서 실행한 것이 아니다. 사용자가 요청한 플레이어 수리시간 실측·통계 검정은 공개 동일 과제가 없으므로 계획만 제시했다. 수치·수리 연산·시간 상한·판정 기준은 명시적 설계 가정이다. 이 보고서만으로 하드 게시 차단이나 게임의 플레이 값을 승인하지 않는다.

판정: 모듈별 외부 benchmark를 통한 진단 검증 및 최소 수정 증인 검증 **조건부 채택 권고**. 실제 게임의 인간 수리시간 향상은 **실험 전 보류**, 라이선스가 불명확한 데이터 재배포는 **확인 전 보류**, 외부 추상 용량/프로필 수치의 실제 자동차 공장 보정값 승격은 **불채택**.

## 7. 이 관점이 우리 사례를 어떻게 바꾸는가 — 권고 및 출처 매핑

| 변경할 사항 | 근거 및 원문 URL |
|---|---|
| G103 검증을 단일 데이터셋 대신 도로·BOM·유량·충돌·실행·인간 결과의 독립 증거층으로 분리 | https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://data.mendeley.com/datasets/wt4s58xwj3/4 ; https://commalab.di.unipi.it/datasets/mmcf/ ; https://doi.org/10.1007/s10601-023-09344-5 |
| 도로 접근을 방향별 수작업 기대표로 먼저 회귀 검사하고, 실제 지도는 ODbL 별도 관리 | https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature ; https://www.openstreetmap.org/copyright ; https://download.geofabrik.de/europe/germany/sachsen/index.html |
| 단일 컷의 정확성과 64비트·시간확장·다품목 공유 용량의 한계를 독립 검증 | https://doi.org/10.4153/CJM-1956-045-5 ; https://coral.ise.lehigh.edu/flow-challenge-2-0/max-flow-instances-and-generators/ ; https://commalab.di.unipi.it/datasets/mmcf/ |
| 실제 제조 데이터로 BOM/배치 가져오기 시험; 의약품 계수를 자동차 보정에 복사하지 않음 | https://doi.org/10.1016/j.dib.2023.109440 ; https://data.mendeley.com/datasets/wt4s58xwj3/4 |
| 최소 충돌과 최소 수리 집합을 분리하고 복수 대안·하드 잠금을 독립 검사 | https://pysathq.github.io/docs/html/api/examples/musx.html ; https://pysathq.github.io/docs/html/api/examples/lbx.html ; https://www.cril.univ-artois.fr/SAT11/ |
| 해금·진행도 불능은 상태전이 문제로 따로 시험; 모형 실패와 제한 시간 구분 | https://github.com/AI-Planning/unsolve-ipc-2016 ; https://www.minizinc.org/challenge/2026/ |
| 실제 게임에서 성공 증인을 재생하되 특정 정책 실패를 불능 증명으로 취급하지 않음 | https://papers.neurips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html ; https://github.com/JackHopkins/factorio-learning-environment |
| 정상/의도적 고장 쌍을 직접 만들고 라벨·증명·소스 SHA 및 독립 홀드아웃을 함께 저장 | https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://doi.org/10.1007/s10601-023-09344-5 ; https://coral.ise.lehigh.edu/flow-challenge-2-0/mcf-instances-and-generators/ |
| 지도·충돌 그래프의 시각화 가설은 동일 판정기 B1/T1로 검증, 수리시간·완료율·포기율 실제 측정 | https://doi.org/10.1007/s10601-023-09344-5 ; https://www.iso.org/standard/63500.html |
| 라이선스·파일 버전·생성기 결함을 증거 등록부에 남기고, 권리 미확인 원본은 링크만 공유 | https://commalab.di.unipi.it/datasets/mmcf/ ; https://github.com/MiniZinc/mzn-challenge ; https://data.mendeley.com/datasets/wt4s58xwj3/4 ; https://factorio.com/terms-of-service |
