---
id: X010-webgpt-adjacent
question_id: X010
domain: simulation-evaluation
source: webgpt-adjacent
title: 공통 운송 충격과 양방향 파급
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #10 — 평상시 배차 개선이 공용 트럭·공장에 동시에 충격이 올 때 새로운 취약성을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X010 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공유 트럭 결합 장애를 어떻게 검증할 것인가 — 전력망·교통망·경제 네트워크·제어·ML·통계의 2021–2026 연구에서 가져올 것

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 배차 정책. Deep Research 미사용. 이 보고서는 X010 일반 조사와 나란히 읽는 보완 보고서다. 일반 조사에서 정의한 DES·양방향 DBN·8개 장애 조합·서비스 면적·시드 블록 추론을 재작성하는 대신, 이웃 분야에서 시험 규격과 반증 설계가 어떻게 발전했는지, 그것이 기존 설계를 어떻게 바꾸는지 집중한다.

## 0. 결론: 단일 장애의 순위보다, 대응 후의 잔여 여유와 결합 장애의 반증

**[권고] 29대 트럭의 배차 정책을 평가할 때는 정적 네트워크 취약도, 단일 장애 조건부 손실, 첫 장애에 대응한 뒤의 추가 장애 손실, 그리고 완화 정책의 결합 충격 성능을 네 개의 별도 주장으로 취급하라.** 첫 번째는 예측기의 입력일 뿐, 마지막을 입증하지 않는다.

이웃 분야에서 가장 직접적으로 이전할 수 있는 네 가지는 다음과 같다.

- 전력망: 단일 고장과 공통 구조 고장, 첫 고장 후 재조정 상태에서 발생하는 두 번째 고장을 구분하는 계획 규격. NERC TPL-001-5.1, Table 1 P6/P7. https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-5.1.pdf
- 금융: 개별 기관의 안전성을 합쳐 시스템 안전성이라고 판단하지 않고, 공유 중개 능력과 대응 행동이 추가 손실을 만드는지 시스템 전체에서 재평가하는 시험. Bank of England, 2024 SWES. https://www.bankofengland.co.uk/financial-stability/boe-system-wide-exploratory-scenario-exercise/boe-swes-exercise-final-report
- 교통·경제: 단순히 연결이 남았는지가 아니라 유효 서비스 능력·대체 가능성·할당 규칙이 남았는지를 확인. Dong et al., 2022; Pichler & Farmer, 2021; Diem et al., 2022. https://www.nature.com/articles/s43247-022-00366-0 ; https://doi.org/10.1080/09535314.2021.1926934 ; https://www.nature.com/articles/s41598-022-11522-z
- 안전 검증·ML·통계: 실패를 찾는 탐색, 고정된 스트레스 분포에서 비교하는 확인 실험, 실제 배포 분포의 확률 추정은 다르다. 홀드아웃 장애 및 공동 시드 블록을 사용하고 데이터가 없으면 실제 위험도를 모른다고 보고. Corso et al., 2021; Koh et al., 2021; Agarwal et al., 2021; MacKinnon et al., 2023. https://doi.org/10.1613/JAIR.1.12716 ; https://proceedings.mlr.press/v139/koh21a.html ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1016/j.jeconom.2022.04.001

**채택 전 필수 추가 실험**은 (A) 동일 직접 피해를 시간적으로 재배치한 순차 장애, (B) 공통 원인 사건 단위로 묶인 장애, (C) 남아 있는 차량의 수요 경합을 계측한 폐루프 비교, (D) 학습에 사용하지 않은 표적·기간·겹침·판의 검증, (E) 배포 비중을 바꿔도 결론이 유지되는지의 민감도 분석이다. 아래 시험 수준과 문턱은 제안이지 실제 자동차 공장 측정치가 아니다.

### 0.1 조사 범위, 기존 원문, 근거 판정

GitHub 플러그인으로 master의 기존 보고서 research-loop/results/X010/webgpt.md를 읽었다(원문 blob SHA c2a28ef9e6d8f325340ef3fff5d6e4fa02a2295f). 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md . 기존 보고서의 문헌·목차·구현 및 평가 설계를 확인하고, 이번 보고서는 가능한 한 그 보고서에 없던 출처와 다른 분야의 시험 논리를 사용한다.

지정 시작 문헌은 기존 조사와 동일하다. 직접 접근 시 출판사 403이 발생했으나 출판사 검색 본문과 기관 서지로 다음을 재확인했다. 이 세 편의 수치·식은 원문 보고서 §3 및 §5에 이미 정리되어 있으므로 여기서 반복하지 않는다.

| 시작 문헌 | 확인한 내용 | 이번 보고서에서의 위치 |
|---|---|---|
| Yuhong Li, Kedong Chen, Stephane Collignon, Dmitry Ivanov, 2021, European Journal of Operational Research 291(3), 1117–1131, https://www.sciencedirect.com/science/article/pii/S0377221720308572 ; https://doi.org/10.1016/j.ejor.2020.09.053 ; https://pubmed.ncbi.nlm.nih.gov/33071441/ | 방향별 연쇄 장애를 에이전트 모형으로 연구 | 방향성의 출발점. 공유 자원에 의한 조건부 종속을 새로 시험 |
| Seyedmohsen Hosseini, Dmitry Ivanov, Alexandre Dolgui, 2019 온라인 공개, International Journal of Production Research, https://doi.org/10.1080/00207543.2019.1661538 ; https://aquila.usm.edu/fac_pubs/16900/ | DTMC와 DBN의 통합, 회복과 취약도, 서비스 수준 | 이웃 분야에서 DBN의 정보 경계·공통원인·검증 방법 보강 |
| Ghadge et al., 2021 온라인/2022 권호, International Journal of Production Research, https://www.tandfonline.com/doi/full/10.1080/00207543.2021.1987547 | 장기 공급·물류·수요의 동시 장애, 항공우주·방위기업 자료 기반 시스템 동역학 모형. §5.4의 동시 사례 | 외부 수요를 고정하는 본 과제와 구분. 동시 장애 결과를 일반화하지 않음 |

분류: **[확립]** 명시한 가정 아래의 수학·직접 확인한 표준의 규정·특정 관측 사실. **[통상/표준]** 해당 분야가 쓰는 시험 방식이며 TAKT 의무는 아님. **[조건부]** 사례·모형·벤치마크에 한정되는 결과. **[미검증/논쟁]** 해당 결과를 다른 시스템에 적용해도 성립하는지 알 수 없는 주장. **[제안/유도]** 이 보고서의 TAKT 시험 규칙 및 수학적 유도. not found는 조사에서 확인 가능한 자료를 찾지 못했다는 뜻이다.

내부 기준은 사용자 과제, 00-PROJECT-BRIEF.md 및 위 기존 원문을 사용한다. 내부 브리프의 공개 URL: not found. EU-LEIPZIG의 24,780틱, 1틱 30초, 29대 트럭, 외부 작지 수요와 현재 장부 및 법규 제약 고정. 환산하면 206.5시간, 약 8.604일이다. 이 보고서는 기존 엔진을 실행하지 않았고 결과·계수·현장 발생률을 만들지 않았다. 수치적 문턱과 설계 분포는 권고 초안이다.

## 1. 전력망: N-1을 넘어서, 재조정 뒤 추가 장애와 공통 구조를 별도 사건으로

### 1.1 계획 규격에서 가져오는 사건 분류

[통상/표준] NERC의 TPL-001-5.1 Table 1은 정상 상태와 여러 contingency를 구분한다. 특히 P6는 첫 설비 손실 후 시스템 조정이 이뤄진 상태에서 다음 설비가 손실되는 경우, P7은 공통 구조 위의 인접 두 회선 또는 양극 DC 회선 손실의 경우다. Table 1 pp.24–25의 원본 페이지 이미지도 확인했다. R3은 극단적 사건에서 연쇄 장애가 나타나는 경우 완화 조치를 평가하도록 한다. 출처: North American Electric Reliability Corporation, Transmission System Planning Performance Requirements, TPL-001-5.1, R3 및 Table 1. https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-5.1.pdf

[표준의 진전] TPL-008-1은 극한 더위·추위에 대한 지역 공통 benchmark를 다룬다. NERC 공식 상태 페이지의 채택일은 2024-12-10, FERC 승인일은 2025-02-20, 시행일은 2026-04-01(단계적 이행)이다. 2024년 12월 최종 투표안 R2는 최소 40년의 기온 자료와 지역 단위 3일 이동평균 극한 조건을 이용하고 R3–R4는 기준·민감도 사례를 별도로 만든다. 이는 해당 투표안의 요구를 설명하는 것이며 최종 판본과의 전체 조문 대조는 not found. 출처: https://www.nerc.com/standards/reliability-standards/tpl/tpl-008-1 ; https://www.nerc.com/globalassets/standards/projects/2023-07/2023-07_final_ballot_tpl-008-1_standard_clean_120224.pdf

[제안] TAKT에서 N은 고장 후보 자원 집합의 크기이며 전체 트럭 수와 동일하지 않다. P6/P7의 전력 규정 자체를 적용하지 않고 다음 사건 유형을 독립적으로 등록한다.

| 종류 | 외생 사건 | 핵심 판정 |
|---|---|---|
| C0 | 무충격 | 현재 기준판·장부 등가성 |
| C1 | 허브 H, 경로 R, 부품공장 P 중 하나 | 단일 취약도 |
| C2-overlap | 독립 직접 충격 두 개가 겹침 | 겹침 시간과 비가산 효과 |
| C2-after-adjust | H가 먼저, 그 상태에서 합법적 재배차 후 R 발생(역순도 별도) | 잔여 대체능력 및 대응의 부작용 |
| C2-common | 같은 사건이 H,R에 직접 용량 제약 | 공통 원인, 서로 다른 통지 지연 |
| C3-common/overlap | H,R,P 결합 | 여러 자원에 대한 동시 의존의 실패 |
| C2-after-repair | 첫 물리 복구 뒤 적체가 남은 상태에서 두 번째 충격 | 용량 복구와 서비스 복구가 다른 경우 |

C2-after-adjust에서 첫 장애에 대한 대응을 시험 정책이 알 수 있는 정보로만 수행한다. 첫 장애 상태를 벗어나기 전 두 번째 장애가 오며, 두 번째 시점을 사후 성능을 보고 선택하지 않는다. 상태가 정상화된 뒤의 독립 장애와 같은 조합 이름으로 저장하지 않는다.

전력망의 P6/P7에서는 규격이 허용하는 일부 공급 중단이 있지만, 그 허용 기준을 물류의 법적 휴식 위반 또는 blocked 작지 허용으로 복사해서는 안 된다. TAKT의 기존 가드레일을 유지한다. 전력망 전력흐름 방정식도 배치 생산과 차량의 시간 점유를 설명하지 못한다. 가져오는 것은 사건 분류와 대응 후 검증이다. 근거: 위 NERC 표준.

### 1.2 실제 결합 원인의 교훈: 2021 미국 한파

[관측/공식 조사] FERC·NERC·지역 기관, The February 2021 Cold Weather Outages in Texas and the South Central United States, 2021년 11월 최종 조사. 2월 8–20일 사건 범위에서 발전기 1,045개에 가동 중단·출력 저하·기동 실패가 총 4,124건 발생했다. 같은 발전기에 여러 건 발생할 수 있어 사건 건수와 독립 발전기 수는 다르다. ERCOT는 연쇄 붕괴 방지를 위한 약 20,000 MW 부하 차단을 실시했다. 천연가스 공급과 발전의 상호 의존은 연료·전력의 결합 제약을 나타낸다. 이 수치는 특정 전력계 사건의 결과이지 TAKT 장애 빈도나 인과 계수가 아니다. 출처: https://www.ferc.gov/news-events/news/final-report-february-2021-freeze-underscores-winterization-recommendations ; 공식 보고서 보존본 https://texashistory.unt.edu/ark%3A/67531/metapth1435596/ ; FERC 보고서 공개 열람 경로 https://www.ferc.gov/libraries/pdf.js/web/viewer.html?file=https%3A%2F%2Fwww.ferc.gov%2Fsites%2Fdefault%2Ffiles%2F2021-12%2FCold%2520Weather%2520Report_%25202021_120821.pdf

[제안] TAKT의 허브·부품공장·도로를 별도의 독립 난수로 모두 고장시키기 전에, 실제 공통 요인(전력, 기상, 공동 도크/접근 구간)에 따른 직접 피해 집합을 명시한다. 평가기에는 cause_id, physical_resource_id, start_tick, end_tick, severity, profile, detection_tick, restoration_tick, affected_edges를 기록한다. 운송 간선은 물리적 이동, 생산 간선은 BOM·부품 흐름, 공유 차량은 작업 간 시간 예산 연결, 정보 간선은 통지·주문 전달로 따로 관리한다.

공통 원인 하나에 여러 관측 경보가 생기더라도 여러 독립 장애로 간주하지 않는다. 직접 장애 → 재배차 → 다른 차량 기회 상실 → 생산 지연은 내생 전파이며 직접 피해 목록을 사후에 늘리지 않는다.

## 2. 교통망: 연결성보다 서비스 가능성과 재배치에 따른 간접 손실

### 2.1 2022 관측 자료: 침수와 혼잡의 복합 실패

[조건부/실측 기반 분석] Shangjia Dong, Xinyu Gao, Ali Mostafavi, Jianxi Gao, 2022, Communications Earth & Environment 3, 38, “Modest flooding can trigger catastrophic road network collapse due to compound failure”. 2017년 Hurricane Harvey 당시 Texas Harris County 교통 자료에서 침수에 의한 구조 실패, 혼잡에 의한 기능 실패, 고립에 의한 위상 실패를 구분했다. 초록에서 보고한 2.2%의 홍수 유발 복합 실패와 최대 연결 성분 크기 17.7% 감소는 해당 링크 연결성 분석의 수치다. 이는 자동차 생산량 17.7% 감소를 의미하지 않는다. 출처: https://www.nature.com/articles/s43247-022-00366-0

[제안/유도] 동일한 원리를 29대 차량의 시간 제약에 맞게 재정의한다. 링크가 열려 있다는 물리 연결성과 실제 서비스 능력을 다음처럼 분리한다.

$$g_e(t)=\mathbf{1}\{\text{도로 e의 물리적 통과 가능}\},\quad q_e(t)=\frac{\tau_e^0(t)}{\tau_e(t)}.$$

$g_e$는 0/1, $\tau_e^0,\tau_e$는 정상 및 장애 상황의 예상 이동시간[시간 또는 틱, 동일 단위], $q_e$는 무차원 성능비다. $\tau_e$가 무한대면 $q_e=0$으로 처리, 정상 예상시간이 0이거나 경로가 정의되지 않으면 NA. 단순 분석용 가용 간선은 $g_e(t)=1$이고 $q_e(t)\ge q_{\min}$인 간선으로 정의할 수 있다. $q_{\min}$은 사전 선언한 진단 기준일 뿐 실제 도로 폐쇄 기준이 아니다. 엔진의 물리 간선을 제거하는 대신 진단 그래프에서만 사용한다.

공장 i의 긴급 부품 k가 필요해지는 시간 $d_{ik}$[틱] 이전에 도달 가능한 실제 작업 집합:

$$\mathcal A_{ik}(t)=\{j:\text{정확한 품목 k, 공급 재고, 도로, 도크, 차량 및 운전자 제약을 만족하고 }t+\widehat{\tau}_{j}(t)\le d_{ik}\}.$$

$\widehat{\tau}_j$는 상차·주행·대기·하차·필수 휴식까지 포함한 관측 시점의 예측 시간[틱]이다. 미래 장애 실현을 사용하지 않는다. $|\mathcal A_{ik}|$가 많아도 동일 차량을 여러 작업이 공유할 수 있으므로 유효 대체능력이 보장되지 않는다.

**추가 시험**: R의 직접 폐쇄는 없고 이동시간만 늘어나는 조건, H 도크 용량만 저하되어 이동경로는 모두 정상인 조건, 두 조건의 결합을 비교한다. 외부 교통 시뮬레이터를 붙이지 않더라도 기존 투어 소요·대기를 고정된 이벤트 의미로 계측할 수 있다. 실제 엔진이 내생 도로 혼잡을 모델링하지 않는다면 혼잡 계수를 외부에서 임의 추가하지 말고 도크/차량 대기라는 기존 기작까지만 시험한다. 도로 속도-차량 점유의 TAKT 실측 관계: not found.

### 2.2 2026 진전: 과거 재난을 현 네트워크에 다시 가하는 반사실 시험

[조건부/모형] Yue Li, Raghav Pant, Tom Russell, Fred Thomas, Jim W. Hall, Philip Oldham, Rob Lamb, Paul J. Young, 2026, Transportation Research Part D: Transport and Environment 155, 105292. “Stress-testing road network resilience using counterfactual flood events (1953–2024) in Great Britain”. 1953–2024의 17개 과거 홍수 사건을 현 도로망에 가하는 과정 기반 모형으로 통근 교통, 도로 용량·속도 변화, 재경로와 고립, 복구를 결합했다. 사례에 따라 우회·교통 중단에 의한 간접 피해가 직접 자산 피해보다 클 수 있었고, 단일 차도 A도로와 교외 교량이 중요했다. 이 결과는 현재 인프라에 가한 반사실 모형 결과로 실제 17개 사건의 관측 경제손실과 동일하지 않다. 출판사 초록과 Newcastle University의 출판본 저장소 및 데이터 접근 표기를 확인했다. https://doi.org/10.1016/j.trd.2026.105292 ; https://www.sciencedirect.com/science/article/pii/S1361920926000854 ; https://eprints.ncl.ac.uk/311333

[제안] 물류판의 경우 같은 실제 사건의 시간 패턴을 기준·후보 양쪽에 재생하되, 그 사건 당시 존재했던 공급망을 재현했다고 주장하지 않는다. 역사형 템플릿을 현재 판에 이식한 stress replay라고 표기한다. 직접 충격에 의해 감소한 허브·도로·공장 시간과 차량이 다른 곳에 갈 수 없어서 발생한 기회 상실을 나누어 계측한다. 도로 모형의 통근 수요, 여객 시간 가치, 침수 손상함수를 부품 운송의 원가 단가로 복사하지 않는다. 해당 논문은 모델 코드 공개를 설명하지만 대학 저장소에 명시된 데이터는 요청 기반이다. 정확한 별도 코드 저장소 URL 및 공개 원자료 다운로드 확인: not found. 물류판별 실제 공간 피해 프로파일 역시 not found.

## 3. 경제 네트워크: BOM의 최소 연산, 할당 규칙, 시간에 따라 바뀌는 중요도

### 3.1 공급·수요 충격과 할당의 구분

[조건부/연구] Anton Pichler, J. Doyne Farmer, 2021, Economic Systems Research, pp.273–293, “Simultaneous supply and demand constraints in input–output networks: the case of Covid-19 in Germany, Italy, and Spain”. 공급·수요의 외생 제약이 동시에 있을 때 가능한 할당의 하한과 여러 배급 규칙을 비교했다. 투입재 병목, 초기 충격 규모, 네트워크 밀도, 할당 규칙이 결과에 영향을 주었다. 출판사 검색 본문과 Oxford INET의 연구 원고 소개를 확인했다. https://doi.org/10.1080/09535314.2021.1926934 ; https://www.inet.ox.ac.uk/publications/no-2021-05-modeling-simultaneous-supply-and-demand-shocks-in-input-output-networks

[제안/유도] 부품 투입의 상호보완을 보존하면서 기존 일반 보고서의 재고 방정식에 **가용성 경쟁에 대한 낙관적 하한**을 추가한다. 고정한 짧은 시간창 $[t,t+w]$에서 실현 가능한 배차 계획 집합 $\mathcal X_{\mathrm{DES}}(S_t)$를 정의한다. 대기·불확실성의 일부를 완화하거나 차량을 분할 가능한 용량으로 보는 완화 문제의 집합 $\mathcal X_{\mathrm{relax}}$가 모든 실제 계획을 포함하고, 동일 손실의 하한을 계산할 수 있다면

$$\mathcal X_{\mathrm{DES}}\subseteq\mathcal X_{\mathrm{relax}},\quad L^*_{\mathrm{relax}}\le L^*_{\mathrm{DES}}\le L(\pi).$$

$L$은 동일 구간의 비음수 서비스 손실[작지·시간 등, §5] 또는 동일 정의 비용[장부 비용 단위]이다. 목적함수·시점·수요가 같고 포함관계가 성립하는 경우에만 이 부등식이 성립한다. 완화 모형이 기존 지각 장부를 제대로 표현하지 못하면 공식 비용 하한이라 부르지 않는다. 구현 초기에는 서비스 손실의 하한만 시험하고 공식 장부는 DES로 비교한다.

가용 공급과 차량의 대체 배분 문제 예시: $x_j\ge0$는 시간창 내 운송 작업 j의 횟수(완화에서만 연속), $b_j$는 차량 점유시간[시간/회], $a_{rj}$는 자원 r의 점유량[슬롯·시간/회 또는 자원 단위/회], $C_r$는 시간창의 자원 예산[같은 단위]. $u_{ik}$는 부족량[개], $d_{ik}^{qty}$는 고정한 필요량[개], $Q_{ik,j}$는 작업 j가 해당 공장·품목에 공급하는 수량[개/회]. 완화 모형 예:

$$\min_{x,u}\sum_{ik} w_{ik}u_{ik},\quad
\sum_j b_j x_j\le B_{\rm truck},\quad
\sum_j a_{rj}x_j\le C_r,\quad
I_{ik}+\sum_jQ_{ik,j}x_j+u_{ik}\ge d_{ik}^{qty}.$$

$w_{ik}$는 사전 고정한 단위 부족 가중치[손실 단위/개], $I$는 현재 가용 재고[개]. 물리적 재고 공급 한도·품목별 제약을 더해도 된다. 단, 이 예시의 가중 부족량은 기존 정지·지각 비용이나 서비스 면적과 다른 목적이므로 서로 같은 값으로 보지 않는다. 완화의 이중변수 $\lambda_{\rm truck}$는 해당 완화 목적의 차량 시간 1단위 추가 가치[손실 단위/시간]의 국소적 후보이며, 모든 상태에서 동일한 차량 시간 가치가 아님. 시간창·기초 상태별 민감도 진단에만 사용하고 실제 배차는 합법적 정수 투어로 검증한다.

Pichler–Farmer의 외부 최종수요 감소 또는 수요 충격과 달리 본 시험은 외부 작지의 수요·납기를 고정한다. 하류 공장 수령 불능, 출하 적체, 보충 요청의 변화는 내생 현상으로 관찰하며 외부 수요를 줄이는 대안은 별도 실험으로만 다룬다.

### 3.2 2022 기업별 시스템 위험지표: 규모가 중요도를 보장하지 않는다

[조건부/네트워크 분석] Christian Diem, András Borsos, Tobias Reisch, János Kertész, Stefan Thurner, 2022, Scientific Reports 12, 7719, “Quantifying firm-level economic systemic risk from nation-wide supply networks”. 헝가리 VAT 거래를 바탕으로 기업별 생산망을 구성하고 기업 하나의 실패가 다른 기업의 생산에 미치는 위험을 모형으로 산출했다. 저자들은 약 0.035%의 기업이 개별 실패 시 국가 생산량 약 23%에 영향을 미칠 수 있는 높은 시스템 위험을 보였다고 보고했다. 이는 모형 기반 개별 기업 충격 결과이며 실현된 국가 경제손실의 발생 빈도나 자동차 부품사의 위험 순위가 아니다. 기업 크기만으로 위험을 설명하지 못한다는 것이 저자들의 결과다. https://www.nature.com/articles/s41598-022-11522-z

[제안] 정적 출하량/degree/중심성 순위에 동적인 보완 순위를 경쟁시킨다. 정상판의 한 시점에서 재고 커버 시간, 합법적으로 사용 가능한 차량시간, 차종/화물 호환, 대체 경로, 여러 공장을 동시에 만족하는 공급 작업을 특징량으로 기록한다. 물리적 용량을 일부 줄였을 때의 손실이 큰 자원을 찾되 후보의 성능을 같은 데이터에서 평가하지 않는다. 실제 비용·서비스 손실을 예측하는 순위가 단순 출하량보다 낫다는 가설을 봉인한 시험에서 반증한다.

### 3.3 2026 연구: 순위의 시간적 불변성 자체가 가설이다

[조건부] Anna Mancini, Balázs Lengyel, Riccardo Di Clemente, Giulio Cimini, 2026, PNAS Nexus 5(8), pgag233, “Evolution and determinants of firm-level systemic risk in local production networks”. 2015–2022 부다페스트 기업 자료를 이용해 시스템 위험의 시계열을 분석하고 기업별 부문 투입·산출량을 보존하는 null network와 비교했다. 초록·검색 본문에서 COVID-19 시기에 높은 위험 기업의 구성이 변하고 재연결이 위험에 영향을 줄 수 있다는 저자 해석을 확인했다. 저자도 네트워크 적응의 설명을 제시하며 이를 모든 위기에서 동일한 효과로 단정할 수 없다. 논문 본문 직접 열기는 실패했으며 수정 공지 존재도 확인되었으므로 수치 인용은 하지 않는다. https://doi.org/10.1093/pnasnexus/pgag233 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13475129/ ; https://pubmed.ncbi.nlm.nih.gov/42602827/ ; 수정 공지 https://doi.org/10.1093/pnasnexus/pgag252

[제안] 이 접근에서 가져올 것은 null 비교와 시간 분할 검증이다. 지도·품목·BOM은 물리적 사실로 유지하고, 예측기 비교의 null은 (i) 무작위 순위 (ii) 출하량 순위 (iii) 정상 차량 점유시간 순위로 두자. 유효한 경우에만 동일 생산 연결을 가진 후보 투어의 교차 연결을 별도 합성 toy에서 생성한다. 실제 공장 BOM을 임의로 재배선하는 비교는 원래 판의 실험이 아니다. 8.6일에 공급 계약이 수개월·수년 규모로 재편되는 경제 모형을 적용하지 않는다. 운송 일정의 단기 재편만 기존 허용 행동으로 적용한다.

## 4. 금융권과 제어: 지역적 최적 행동이 공동 용량을 소진시키는 폐루프 문제

### 4.1 2024 Bank of England SWES

[공식 사례/조건부] Bank of England, 2024-11-29, “The Bank of England's system-wide exploratory scenario exercise final report”. 약 50개 금융기관이 참여해 2주짜리 가상 시장 충격을 여러 라운드에 걸쳐 분석했다. 개별 기관의 유동성 확보 행동이 시장 매도 압력과 중개 능력에 영향을 주고, 다른 기관들이 예상한 자금 조달과 실제 제공 가능한 자금 사이에 차이가 발생하는 기작을 조사했다. 보고서는 참가자별 안전성 시험이나 실제 미래 예측이 아니라고 명시한다. 출처: https://www.bankofengland.co.uk/financial-stability/boe-system-wide-exploratory-scenario-exercise/boe-swes-exercise-final-report

[제안] 모든 공장이 자신의 재료 부족 위험을 줄이기 위해 같은 트럭을 요구하는 것이 금융의 공유 중개능력과 대응된다. 특정 공장에 주는 최우선권은 그 공장만 보면 좋을 수 있지만, 다른 공장의 시작 마감시간을 지나게 할 수 있다. 이 현상을 결합 장애에서 계측한다.

매 시점 t의 합법적으로 투입 가능한 차량 시간 잔여예산을 $B_t(w)$[truck-hour]라고 하자. 각각 독립적으로 계획한 요구 작업 j의 차량시간을 $b_j$[truck-hour], 선택 집합을 $J_t$라 하면

$$\Gamma_t=\frac{\sum_{j\in J_t}b_j}{B_t(w)},\quad E_t=[\sum_{j\in J_t}b_j-B_t(w)]_+.$$

$\Gamma_t$는 무차원, $E_t$는 초과 요구 차량시간. $B_t=0$이고 요구가 양수이면 ratio는 $+\infty$ 상태로 기록, 모두 0이면 NA. $B_t$는 예측 시간창 내 기존 법규·차량·현재 투어 제약의 잔여 예산이고, 차량 위치·차종 적합성 및 시간 순서 제약을 무시한 집계량이라 $\Gamma\le1$도 일정 존재의 충분조건은 아니다. 서로 다른 제안 작업이 같은 실제 화물을 중복 운송하겠다고 한 경우 하나의 요구로 정리한다.

직접 장애로 줄어든 명목 용량과, 정책의 대응이 바꾼 자원 배분을 분리하는 분석:

$$X_{\pi,z}=\Delta t\sum_{t=0}^{T-1}\sum_{v=1}^{29}\mathbf 1\{v\text{가 시점 t에 사전 정의된 충격 관련 작업/대기로 점유}\}.$$

$\Delta t=1/120$시간, $X$의 단위 truck-hour. 원인 분류는 실제 이벤트 연결을 통해 부여하고 불명은 unassigned로 남긴다. 같은 차량·시간을 여러 원인에 중복 합산하지 않는다. 이 값만으로 인과적으로 모든 손실을 배분하지 않는다.

**두 라운드 절차**: 1단계는 기준 상태에서 실제 배차가 우선시한 작업과 공장별 요구를 기록한다. 2단계는 같은 충격이 계속되는 폐루프 DES의 결과로 바뀐 상태에서 같은 정책을 재실행하는 것이다. 단순히 첫 라운드의 로컬 개선 예상치를 합하지 않는다. 이것은 SWES의 연구 접근을 가져온 설계이지 금융의 가격/신용 관계를 물류 물량으로 옮긴 것이 아니다.

### 4.2 관측 이후만 제어하는 robust receding-horizon 후보

[제안/유도] 전력망 운영의 Grid2Op는 연속적인 상태 변화와 허용 조작을 구분하는 연구 프레임워크다. Antoine Marot, Benjamin Donnot, Gabriel Dulac-Arnold, Adrian Kelly, Aidan O'Sullivan, Jan Viebahn, Mariette Awad, Isabelle Guyon, Patrick Panciatici, Camilo Romero, 2021, Proceedings of the NeurIPS 2020 Competition and Demonstration Track, PMLR 133:112–132, “Learning to run a Power Network Challenge: a Retrospective Analysis”. 전력의 불확실한 생산 및 회선 단절과 순차 운영을 평가하는 공개 벤치마크를 제시했다. https://proceedings.mlr.press/v133/marot21a.html ; https://github.com/Grid2op/grid2op ; https://grid2op.readthedocs.io/

이를 참고하여 TAKT의 기존 배차 랭킹 위에 단기 재계획 후보를 얹는 경우를 정식화한다. $S_t$는 기존 DES 상태, $Z_{t:t+w}$는 미래 외생 용량 시나리오, $A_t$는 허용된 행동, $\mathcal F_t$는 현재까지 정책이 볼 수 있는 정보, $U_t$는 외생 난수다.

$$S_{t+1}=F(S_t,A_t,Z_t,D_t^{ext},U_t),\quad A_t=\pi(\mathcal F_t),$$

$$\min_{a\in \mathcal U(S_t)}\ \max_{z\in\mathcal Z_t}\widehat{L}_{t:t+w}(a,z),\qquad
a_t^{\rm exec}=\text{선택 계획의 첫 행동}.$$

$\mathcal U(S_t)$는 실제 재고·차종·법·도크·투어 제약으로 허용된 계획 집합, $\mathcal Z_t$는 지금 알 수 있는 가정 시나리오(실제 미래 일정 아님), $w$는 계획 시간창[틱], $\widehat L$은 동일 단위의 명시한 예측 손실. 복수 시간에 걸쳐 계획한다면 서로 같은 관측 이력을 공유하는 시나리오는 그 시점까지 같은 행동을 사용한다(non-anticipativity). 첫 행동만 실행하고 다음 관측 후 다시 푼다. 최악값 대신 고정 가중 기대손실을 사용하는 후보는 별도 정책으로 표시한다.

이 식은 소형 robust-control 후보의 정의일 뿐 기존 공급망 논문의 정리나 우월성 근거가 아니다. 실제 29대 배차 시간 예산 안에 계산 가능하다는 근거: not found. 예산이 끝나면 현재 합법적 정책으로 돌아가는 fallback을 봉인하고 후보와 기준의 결과에 timeout을 포함한다. 법 위반, 수요 연기, 미래 완전 정보, 추가 차량으로 worst-case 손실을 낮추지 않는다. oracle은 별도 정보 상한 실험에서만 사용한다.

## 5. 시간 동학과 회복: 8.6일의 관측창을 명시하는 계측

### 5.1 DBN을 다시 쓰지 않고 지속시간·관측·경합을 상태로 추가

[제안/유도] 기존 Li의 전후 방향 전이와 Hosseini의 DTMC/DBN을 유지하되, 공유 차량의 경합과 지속시간을 별도의 변수로 넣는다. 이 모형은 DES를 복제하는 가벼운 예측·설명 계층이며 DES 자체에 다시 확률 장애를 일으키지 않는다.

$$H_i(t)=\mathbf{1}\{\text{공장 i가 사전 정의한 서비스 불능 상태}\},\quad
\Pr(H_i(t+1)=1\mid\mathcal F_t,Z_t)=\sigma(\eta_i(t)),$$

$$\eta_i(t)=\beta_0+\beta_H H_i(t)+\sum_j \beta^F_{ji}H_j(t)+\sum_k\beta^B_{ik}H_k(t)
+\beta_G G_i(t)+\beta_E E_i(t)/B_{\rm ref}+\beta_a f(a_i(t))+\beta_{GE}G_i(t)E_i(t)/B_{\rm ref}.$$

$\sigma(x)=1/(1+\exp(-x))$. 전방 부모 j는 생산/BOM 공급자, 후방 부모 k는 고객/수령 제약, $G_i$는 알려진(또는 잠재) 직접 공통원인 상태, $E_i$는 사전에 정의한 관련 작업의 공유차량 초과 요구[truck-hour], $B_{\rm ref}>0$는 고정 차량시간 기준[truck-hour], $a_i$는 현재 상태 지속 틱, $f$는 사전 지정한 변환(예: $\log(1+a_i)$, 틱수를 무차원 입력으로 사용), $\beta$는 무차원 log-odds 계수. 물리적 직접 outage가 확정된 기간은 예측 모형이 임의 회복시키지 않고 외생 제약으로 고정한다. 시간 간선으로만 연결하여 같은 틱의 방향 순환이 DAG를 깨지 않게 한다. 실제 측정 가능한 $\mathcal F_t$와 평가기가 갖는 잠재 $Z_t$를 분리하고 온라인 예측은 $Z_t$의 사후분포를 적분하거나 알려진 정보만 이용한다.

$\beta_{GE}$가 유의하거나 양수라는 보장: not found. 공통 원인에 의한 종속을 누락한 독립 곱셈 전이보다 예측력이 좋은지, 지속시간·경합 항을 빼면 어떤 차이가 있는지 새 시드에서 검증한다. 시간틱을 독립 표본으로 세지 않는다. 기존 보고서의 물리 DES식 및 Li/Hosseini의 직접 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md ; https://doi.org/10.1016/j.ejor.2020.09.053 ; https://doi.org/10.1080/00207543.2019.1661538 . 경합 및 시간순서 추가의 분야 근거: https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-5.1.pdf ; https://www.bankofengland.co.uk/financial-stability/boe-system-wide-exploratory-scenario-exercise/boe-swes-exercise-final-report

### 5.2 두 회복의 분리: 2021–2022 반도체 제조 사례

[공식 기업 발표] Renesas, Naka 공장 N3라인의 2021-03-19 화재 후 2021-04-17 생산 재개, 2021-06-24 화재 전 생산 수준 100% 도달. 2021-06-25 공지는 출하 수준 정상화를 7월 셋째 주 무렵으로 전망했고 품목별 차이를 인정했다. 따라서 약 29일 재개, 약 97일 생산 수준 회복(날짜 차이 계산)은 관측 발표에 근거하지만 7월 출하 전망은 관측 완료 시점이 아니다. 실제 제품별 출하 정상화 날짜: not found. https://www.renesas.com/en/about/press-room/update-10-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity ; https://www.renesas.com/en/about/press-room/update-6-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire

[공식 기업 발표] 2022-03-16 지진은 Renesas의 여러 공장에 영향을 주었다. 3월 26일 회사 발표에서 Naka의 wafer input 기준 생산능력이 지진 전 수준에 도달했고, 다른 두 공장도 생산 재개를 완료했다고 밝혔다. 그러나 재공 손상 및 생산 감소로 인한 부족은 200 mm에서 약 2주분, 300 mm에서 약 3주분이었다. 이는 생산 손실의 생산량 환산이며 복구까지 걸린 실제 기간과 같지 않다. 3월 16일과 26일 날짜 차이는 약 10일로 TAKT의 전체 창보다 길다. https://www.renesas.com/en/about/newsroom/update-4-final-impact-march-16-earthquake-coast-fukushima-prefecture-renesas-operation-1

[제안] 이 사례에서 공장 재가동, 정상 생산률, 정상 출하, 주문 적체 해소를 동일 TTR로 기록하지 않는다. TAKT에서는 다음 세 축을 별도 저장한다.

- 물리적 복구 $T_{\rm cap}$: 직접 용량 제약이 정상으로 복귀하는 시점.
- 서비스 복구 $T_{\rm srv}$: 기준 정책 동일 무충격 시드 대비 사전 지정한 서비스 수준이 연속 $m$틱 충족되는 최초 시점.
- 적체 복구 $T_{\rm backlog}$: 기존 외부 주문 ID로 비교한 추가 적체가 사전 지정한 문턱 이하가 되는 최초 시점.

기간은 발생 후 시간[시간], 이벤트 발생 여부와 우측 검열 표시를 함께 기록한다. 각 사례의 실제 장애 지속시간 분포를 8.6일 안에 맞추려고 임의 축소하지 않는다.

[제안/유도] 정규화된 손실 면적과 종료 전 미복구를 계측한다. $B_\pi^z(t)$를 시점 t까지 납기 도래했지만 아직 미완료인 작지의 수[건], 같은 정책 무충격을 $B_\pi^0(t)$라 하면

$$L_\pi^z=\Delta t\sum_{t=t_0}^{T-1}[B_\pi^z(t)-B_\pi^0(t)]_+,\quad
N_\pi^z=\Delta t\sum_{t=t_0}^{T-1}(B_\pi^z(t)-B_\pi^0(t)).$$

단위 order-hour, $L$은 양의 추가 적체만 합산, $N$은 순 차이. 수량 가중은 별도 지표로 명시한다. 비교 집합은 동일 외부 납기·작지 ID이고 이미 지각했지만 종료 못 한 작지도 매 틱 카운트한다. 이것은 기존 마감 시 한 번 계상하는 지각 비용을 수정하지 않는 진단이다. 무충격 기준 자체가 성능이 낮으면 작은 추가 손실이 좋은 절대 성능을 뜻하지 않으므로 공식 장부·정시율을 함께 보고한다.

복구 여부 $\delta_s=\mathbf 1\{T_{\rm srv}\le T-t_0\}$와 관측 기간 $Y_s=\min(T_{\rm srv},T-t_0)$를 쌍으로 저장한다. 서로 다른 onset을 비교할 때는 공통 추적 시간창 $\tau$ 이하의 restricted mean unrecovered time:

$$RMUT(\tau)=\int_0^\tau \Pr(T_{\rm srv}>u)\,du.$$

단위 시간, 같은 관측창과 비교 모집단을 사용한다. 완전 관측이 아닌 경우 독립/비정보 검열 가정이 필요하고, 고정 창 $\tau$까지 모든 실행이 관측되면 표본에서 $\min(T_{\rm srv},\tau)$의 평균으로 직접 추정한다. 종료 뒤 회복이 일어날지 알 수 없으면 그 뒤의 평균 TTR 추정: not found. 8.6일 창에서 검열이 많을 경우 더 긴 별도 추적 실험을 허용하되 기본 공식 평가와 분리한다. 물리 복구를 의도적으로 종료 직전/이후로 두는 시험에서는 종료 절단에 의해 개선처럼 보이는지 확인한다.

### 5.3 Ripple과 bullwhip은 다른 분모

[제안] 도로·전력 분야의 서비스 실패는 연결 또는 물리 서비스 성능 저하이며 주문 분산 증폭과 같지 않다. 이웃 분야의 사례를 bullwhip 증거라고 재분류하지 않는다. Dong et al., 2022는 도로 연결성 연구, Renesas 자료는 생산·출하 회복 발표, BoE SWES는 금융시장 상호작용 연구다. 각각 https://www.nature.com/articles/s43247-022-00366-0 ; https://www.renesas.com/en/about/press-room/update-10-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity ; https://www.bankofengland.co.uk/financial-stability/boe-system-wide-exploratory-scenario-exercise/boe-swes-exercise-final-report

Ripple은 고장 직접 대상 밖에서 발생한 추가 생산/운송/서비스 손실 및 원인 이벤트 연결로 계측한다. Bullwhip은 동일 품목·시간 bin의 상류 주문 $O_{i,k,b}$[개/bin]과 대응되는 하류 수요 $D_{i,k,b}$[개/bin]에 대해 별도 산출한다.

$$BW_{ik}=\frac{\operatorname{Var}_b(O_{i,k,b})}{\operatorname{Var}_b(D_{i,k,b})}.$$

무차원; 둘의 bin, 수량 단위, 기간이 같아야 한다. 분모 0이면 NA; 외부 고정 수요를 주문 배치 효과와 혼동하지 않는다. 서로 다른 평균과 기간은 변동계수 기반 지표를 명시한 별도 분석에서만 사용한다. 8.6일 창은 계절적 분산 추정에 부적절할 수 있으므로 bin 길이 민감도와 시드별 불확실성까지 보고한다. 개념의 원 출처는 기존 보고서와 중복되는 Lee, Padmanabhan, Whang, 1997, Management Science, https://doi.org/10.1287/mnsc.43.4.546 ; Li et al., 2021, https://doi.org/10.1016/j.ejor.2020.09.053 .

## 6. 안전 검증과 희귀 충격: 반례 찾기와 발생확률 추정을 섞지 않는다

### 6.1 2021–2023의 가속 시험

[통상/연구] Anthony Corso, Robert J. Moss, Mark Koren, Ritchie Lee, Mykel J. Kochenderfer, 2021, Journal of Artificial Intelligence Research 72, 377–428, “A Survey of Algorithms for Black-Box Safety Validation of Cyber-Physical Systems”. 안전 검증을 실패 반례 탐색, 가장 그럴듯한 실패 경로 탐색, 실패 확률 추정으로 분리한다. 최적화·RL·importance sampling 등의 접근을 비교하는 종합 논문이다. https://doi.org/10.1613/JAIR.1.12716 ; 공개 저자 원고 https://arxiv.org/abs/2005.02979 ; Stanford 연구실 서지 https://aisafety.stanford.edu/all-publications

[조건부/원 연구] Shuo Feng, Haowei Sun, Xintao Yan, Haojie Zhu, Zhengxia Zou, Shengyin Shen, Henry X. Liu, 2023, Nature 615, 620–627, “Dense reinforcement learning for safety validation of autonomous vehicles”. 희귀한 안전 관련 상황을 학습으로 집중 탐색하고, 자연 운전 자료를 바탕으로 중요 상태의 학습을 밀집시키는 가속 시험 환경을 제안했다. 저자들의 불편성 주장은 그 연구의 확률모형과 보정 조건에 해당한다. TAKT의 데이터 없는 고장 확률이나 가속 배율로 옮길 수 없다. 출판사 직접 열기는 실패했으나 NLM 초록과 공개 논문 첫 부분에서 서지·접근 확인. https://doi.org/10.1038/s41586-023-05732-2 ; https://pubmed.ncbi.nlm.nih.gov/36949337/

[제안/유도] 동일 29대 기준·후보를 이용하되 세 작업을 분리한다.

| 작업 | 계산 목표 | 독립 확인과 주장 |
|---|---|---|
| 반례 탐색 | $\max_{z\in\mathcal Z} J(\pi,z)$ | 고손실 manifest를 발견. 반례 한 건도 보편 개선 주장 반증 가능. 발생확률 아님 |
| 가장 가능성 높은 실패 | $\max_{z:J>c} p(z)$ | 실제 사건의 결합 밀도 p가 검증된 경우에만 의미. 현재 p not found |
| 확률 또는 기대효과 | $E_p[J]$, $\Pr_p(J>c)$ | 고정 배포 모집단 및 보정된 표본 필요. 자료가 없으면 not found |

$J$는 사전 선언한 손실이나 가드레일 위반 지표, $z$는 외생 사건의 표적·시작·강도·기간·상관 프로파일, $c$는 기존 또는 명시적으로 추가한 문턱. 실제 사건 가능성에 대한 사전분포가 없다면 2번째 목표를 '가능성 순위'라고 주장하지 말고 물리적으로 가능한 영역의 고손실 반례 찾기로 제한한다.

랜덤 희귀사건 과표본에서 실제 배포분포 $p(z)$, 표본분포 $q(z)$가 모두 알려지고 $p(z)>0$인 곳에서 $q(z)>0$이면

$$\widehat P_p(J>c)=n^{-1}\sum_{\ell=1}^{n}\frac{p(z_\ell)}{q(z_\ell)}\mathbf 1\{J_\ell>c\}.$$

가중치 무차원; $n$은 해당 분포에서 독립 생성한 사건-시드 묶음 수. 짝 비용차에도 같은 비율을 쓸 수 있다. $p$와 $q$는 같은 시간창 및 동일한 표적 조건의 결합분포이어야 한다. 독립을 가정한 주변확률의 곱으로 common-cause의 $p(z)$를 생성할 수 없다. 기준·후보는 같은 $z_\ell$와 동일 외생 난수를 사용한다.

가중치의 진단값은

$$ESS_w=\frac{(\sum_\ell w_\ell)^2}{\sum_\ell w_\ell^2},\quad w_\ell=p(z_\ell)/q(z_\ell).$$

독립 가중 관측의 가중치 집중 진단(무차원)이지 시드 상관을 제거한 정확한 자유도는 아니다. 적응적으로 만든 $q$를 사용하려면 각 표본의 조건부 제안확률이 보존되어야 한다. 초기 TAKT는 더 단순하게 탐색 세트와 확인 세트를 분리하고 p not found인 동안 운영 위험 확률은 보고하지 않는다. 탐색기의 최고손실은 관측한 유한 집합의 하한(더 나쁜 사건이 있을 수 있음)이지 전체 최악값 인증이 아니다.

### 6.2 합성 충격 생성기: 과거 템플릿과 최악 조합을 섞어도 결과의 명칭은 구분

[제안] 다음 두 생성기를 만들되 같은 평가 manifest에 넣을 수 있도록 스키마를 통일한다.

A. deterministic factorial generator: H/R/P 비트 조합과 기간·강도·onset 및 시간차를 고정 그리드로 전개한다. 각 조합에 같은 master seed block을 부여한다. 설계 분포이지 실제 고장 확률이 아니다.

B. event-template generator: 하나의 사건 $g$에 공간 footprint와 시간곡선 $h_g(t)$, 자원별 감도 $a_{gr}$를 부여한다. 외생 용량 배율은 예를 들어 $m_r(t)=\min_g[1-a_{gr}h_g(t)]$로 두고 공집합이면 1로 한다. 서로 다른 물리 자원의 제약은 각각 적용하며 동일 원인 중복 차감을 피한다. $h$와 $a$는 [0,1]. 계수가 없으면 합성임을 표시한다. 날짜/좌표를 실제 판에 연결하지 못하면 실제 재해 재현이 아닌 형태 모사다.

연속 시간의 공통 요인을 시험할 때는 예를 들어 두 자원에 대한 상관을 하나의 공유 잠재 Gaussian 변수로 정의할 수 있다.

$$W_r=\sqrt{\rho}U+\sqrt{1-\rho}\epsilon_r,\quad
D_r=\mathbf 1\{W_r>\Phi^{-1}(1-p_r)\}.$$

$U,\epsilon_r$는 독립 표준정규, $0\le\rho\le1$, $p_r$는 시험용 주변확률, $\Phi$는 표준정규 CDF. $D_r$의 주변확률은 $p_r$이나 이진 장애 상관은 잠재 정규 상관 $\rho$와 같지 않다. 이 식은 합성 benchmark에 한정한 수학적 예시이고 실제 공장 공통원인 분포·$p_r,\rho$ 추정값은 not found. 현 엔진에서 기본 8팔을 모두 수행하면 이런 확률 생성기가 없어도 결합 효과를 평가할 수 있다.

시뮬레이션 환경의 숨은 난수에는 seed 외에 stream 역할, 이벤트 ID 및 생성기 버전을 기록한다. 장애 탐색기·정책 학습기·확인 평가기의 난수와 결과를 분리한다. 실제 주입 일정은 정책에 제공하지 않고 관측 시점에 통지되는 정보만 공개한다.

## 7. 공개 자료 및 재현 가능한 벤치마크: 이번 관점에서 추가하는 자원

다음은 실제 29대 차량의 고장 데이터를 대신하는 자료가 아니다. 열람한 공개 소개·원 논문·저장소의 활용 범위를 구별한다. 설치·코드 실행·원시 데이터 다운로드 및 법률상 재사용 라이선스 전수 검증은 하지 않았다.

| 자료·기관/연도 | 확인된 범위 | TAKT 활용 및 제한 | URL |
|---|---|---|---|
| Grid2Op/L2RPN, Marot et al., PMLR 2021 | 순차 조작, 전력흐름 백엔드 및 장애 시나리오의 공개 프레임워크 | 환경·정책·시나리오·평가기 분리의 코드 참조. 전력 계수 이식 금지 | https://proceedings.mlr.press/v133/marot21a.html ; https://github.com/Grid2op/grid2op ; https://grid2op.readthedocs.io/ |
| NERC TPL-008-1, 2026 | 공식 페이지에 benchmark weather event data 및 data library 항목이 등재 | 지역 공통 사건의 자료 사전 등록 방식 참조. 다운로드한 원본 사건 파일은 not found | https://www.nerc.com/standards/reliability-standards/tpl/tpl-008-1 |
| Brelsford, Tennille, Myers et al., 2024, Scientific Data 11, 271, EAGLE-I | 2014–2022 미국 카운티 정전 추정치, 15분 간격; 2022년에 미국 50개 주·DC·Puerto Rico 전력 고객 약 92% 대표. coverage/DQI 파일 포함 | 공통 사건의 여러 지역 시간곡선과 회복 형태 시험. 전력 고객 수는 공장 정지 수가 아님 | https://www.nature.com/articles/s41597-024-03095-5 ; https://doi.org/10.6084/m9.figshare.24237376 |
| Tansakul et al., ORNL, 2026 공개, EAGLE-I Power Outage Data 2025 | 2025년 카운티 15분 단위 정전 자료 | 최신 공개 사건 패턴. 30초로 보간해도 신규 29개 독립 관측을 얻는 것이 아님 | https://doi.org/10.13139/ORNLNCCS/3012826 ; https://impact.ornl.gov/en/datasets/eagle-i-power-outage-data-2025/ |
| PNNL/DOE Event-correlated Outage Dataset in America, 2026 갱신 | 2014–2023 EAGLE-I, DOE-417, 인구 추정치 결합, 사건 시공간 매칭 및 v2 ZIP 제공 | cause_id 단위의 사건 데이터 모델 참고. 시공간 매칭은 확정 인과가 아님 | https://catalog.data.gov/dataset/event-correlated-outage-dataset-in-america |
| Yue Li et al., 2026, TRD 155, 105292 | 17개 역사적 홍수의 현재 영국 도로망 반사실 시험, 논문은 코드 공개 설명, 대학은 데이터 요청 기반 명시 | 공간적 동시 장애 템플릿. 직접 코드 다운로드 검증 not found | https://doi.org/10.1016/j.trd.2026.105292 ; https://eprints.ncl.ac.uk/311333 |
| WILDS, Koh et al., ICML 2021 | 10개 자연적 분포 이동 데이터세트 및 평가 코드 | 판·기간·원인 그룹의 ID/OOD 분할 규약 참고. 이미지/의료 데이터로 배차 훈련하지 않음 | https://proceedings.mlr.press/v139/koh21a.html ; https://wilds.stanford.edu/ |
| rliable, Agarwal et al., NeurIPS 2021 | benchmark 집계, stratified bootstrap, performance profile; 저장소는 2025-10-15 archive | 코드·지표 참고. 원 패키지의 독립 task bootstrap을 공유 seed에 그대로 사용 금지 | https://github.com/google-research/rliable ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| MacKinnon, Nielsen, Webb, 2023, Journal of Econometrics의 예제 코드 | 연구의 §8 자료 및 코드 접근 주소 | 독립 블록 회귀와 군집 추론 구현 점검, 데이터 자체는 물류 아님 | https://doi.org/10.1016/j.jeconom.2022.04.001 ; http://qed.econ.queensu.ca/pub/faculty/mackinnon/guide/ |

EAGLE-I의 중요한 데이터 품질 주의점: 공개 CSV에는 정전 고객 수 0인 관측이 들어 있지 않으며 결측은 0 또는 수집 공백일 수 있다고 data descriptor가 밝힌다. 그러므로 단순히 행이 없어진 시점을 회복으로 해석하지 않는다. 지역별 고객 분모와 DQI 확인, 공백과 0의 구분, 사건 시작·끝의 정의가 필요하다. 출처: https://doi.org/10.1038/s41597-024-03095-5 . 제안하는 변환은 원자료에서 정전 고객 비율 $f_c(t)=n_{\rm out,c}(t)/n_{\rm eligible,c}(t)$를 같은 지역·해당 시점에 대응하는 분모로 계산하여 형태를 정규화하는 것. 분모/관측 누락이면 NA. 이를 허브 가용성으로 바꾸는 전달함수와 실제 자동차 공장 수전 구성·비상전원 데이터는 not found.

## 8. 실험 계획의 구체화: 29대, 같은 시드, 같은 수요와 계약

[제안] 기존 일반 보고서의 000–111 전요인 설계를 확장한다. 신규 시뮬레이션을 실행했다는 뜻이 아니다. 실제 29대 seed 목록, 판의 자원 ID 및 충격 주입 함수는 이번 조사에서 확인하지 않았으며 not found. 실험 manifest를 만드는 다음 설계를 사전등록할 것을 권한다.

### 8.1 표적 선정 및 노출의 균형

H는 기존 허브의 실제 서비스 자원, R은 기존 유향 도로/투어의 물리 링크, P는 부품공장의 가용 생산 자원. 각각 하나를 기본 표적으로 정하고 표적 선택은 정상판 자료와 사업상 중요도 기준으로만 한다. 고손실 표적을 결과 보고 후 선택하지 않는다. 예: H는 허브 자체 처리 슬롯, R은 사전에 고른 공유 경로, P는 명시한 부품공장 설비. 지도가 지원하지 않는 장애 물리 기작은 구현 전제 not found로 남긴다.

| 설계 층 | 구체적 제안(외부 측정값 아님) | 분리 이유 |
|---|---|---|
| 단일·동시 | 000, 100, 010, 001, 110, 101, 011, 111 | 기본 factorial 및 상호작용 |
| 순차 | H→R, R→H, H→P, P→H, R→P, P→R | 첫 번째 대응 후 다른 자원이 소진되었는지 |
| 공통 원인 | 직접 피해 집합이 H/R, H/P, R/P, H/R/P인 하나의 사건과 동일 직접 프로파일의 별도 사건 | 원인 라벨·통지 차이가 없는 경우에는 물리 동일성 확인 |
| 적체 중 재충격 | 첫 직접 용량 복구 후 사전 고정한 지연에 두 번째 충격 | 장부·서비스 복구 불일치 |
| 홀드아웃 | 다른 실제 도로/부품공장, 미사용 시간차, 별도 seed, 가능하면 다른 판 | 순위 일반화 검증 |

초기 시험 수준 제안: 잔존 용량 0%, 50%, 지속시간 6/24/72시간(720/2,880/8,640틱), onset 48시간(5,760틱), 순차 시차 0/3/12시간(0/360/1,440틱). 기본 factorial에는 잔존 50%, 24시간을 하나의 고정 조건으로 두고 격자 나머지는 탐색/홀드아웃 용도로 배분한다. 장시간 부분 정지의 구현은 기존 가공 진행률이나 서비스 슬롯을 사용하고 단순 floor 반올림으로 50%가 0%가 되는 오류를 피한다. 회복 ramp, 진행 중 운송의 폐쇄 대응, 재공 hold/resume 여부를 별도 고정한다. 기존 코드의 해당 규칙은 not found. 종료 근처 발생 조건을 별도 추가하며 공통 추적창을 비교한다.

[제안/유도] 두 충격의 직접 노출량은 $A_r=\Delta t\sum_t(1-m_r(t))$[등가 완전정지 시간], 쌍의 겹침량은

$$A_{rs}^{\cap}=\Delta t\sum_t \min(1-m_r(t),1-m_s(t)).$$

두 표적의 기능이 서로 달라 등가정지시간이 비용 또는 물량으로 동일하다는 뜻은 아니다. 같은 H와 R의 개별 $A_H,A_R$를 유지하고 겹침량만 바꾸면 시간적 결합의 민감도를 더 직접적으로 볼 수 있다. 순차와 동시의 종료 관측 기회가 다르면 공통 비교창을 사용하거나 그 차이를 보고한다. common cause와 별도 독립 cause의 실현 용량·관측 정보가 완전히 같고 DES가 cause_id에 따라 행동을 바꾸지 않는다면 결과도 같아야 한다는 등가성 회귀시험을 추가한다.

### 8.2 결합의 정책 효과를 직접 비교

$C_{\pi,s,z}$는 원래 장부의 총비용, $O_{\pi,s,z}$는 원래 정시율(해당 판 납기 작지 중 제때 완료의 비율), $L_{\pi,s,z}$는 §5 추가 적체 면적, $\pi=0,1$은 기준과 후보, $s$는 independent seed block, $z$는 사건 조합이다.

$$D_{s,z}=C_{0,s,z}-C_{1,s,z},\quad
M_{s,z}=(C_{0,s,z}-C_{0,s,000})-(C_{1,s,z}-C_{1,s,000}).$$

두 값의 단위 비용. $D>0$는 동일 충격에서 공식 비용 감소; $M>0$는 무충격 대비 추가 비용의 완화. $M>0$이어도 $D<0$일 수 있으므로 단독 채택 근거로 사용하지 않는다. 순차·동시의 차이는

$$Q_s=D_{s,H\to R}-D_{s,HR}$$

등으로 정의한다. H/R의 개별 강도·기간을 동일하게 하고 정확한 시작·추적 기간을 기록한다. $Q$의 부호에 따라 어느 상황에서 완화 정책이 상대적으로 유리한지를 보고한다.

공동 충격으로 추가되는 비선형 비용은 기존 보고서의 factorial 대비를 사용한다. 예를 들어 $J_{\pi,s,HR}=C_{\pi,s,110}-C_{\pi,s,100}-C_{\pi,s,010}+C_{\pi,s,000}$; $J_{0}-J_1$은 후보가 비가산 손실을 줄이는지의 진단이다. 상호작용이 0이거나 음수일 수 있고, 동시에 발생한 두 충격이 각각보다 큰 손실을 냈다는 사실만으로 양의 상호작용을 증명하지 않는다.

**비교 불변량**: 29대, 트럭/운전자 시계 및 투어 제약, 외부 수요 및 납기, 기존 법규, 총비용 장부의 모든 비용 항목과 단가, 정시율 분모, blocked 판정, 최초 재고/작지, 동일 외생 사건과 난수. 차량 증차/외부 수요 변경/장부 수정/비용 항목 누락/추가 재고/완전 정보는 별도 실험명에 명시한다. 특히 종료 시 미완료 지각 비용 누락은 §5 추가 적체를 진단에만 활용하며 원 장부를 보존한다. 출처: 사용자 과제 및 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md .

## 9. ML과 통계: 평균 개선, 분포 이동, 기준 재사용을 지식 원장에 분리

### 9.1 2021 ML 벤치마크의 교훈

[조건부/원 연구] Pang Wei Koh, Shiori Sagawa, Henrik Marklund et al., 2021, ICML, PMLR 139:5637–5664, “WILDS: A Benchmark of in-the-Wild Distribution Shifts”. 병원, 장소, 시간 등 자연적 분포 이동을 반영한 10개 데이터세트에서 기존 학습의 분포 밖 성능이 분포 내 성능보다 낮음을 보고했다. https://proceedings.mlr.press/v139/koh21a.html ; https://wilds.stanford.edu/

[조건부/원 연구] Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron C. Courville, Marc G. Bellemare, 2021, NeurIPS 34, “Deep Reinforcement Learning at the Edge of the Statistical Precipice”. 적은 실행 횟수에서 집계 점추정만 비교하는 한계를 Atari 등 benchmark에서 분석하고 구간추정, 성능 분포, IQM 등 보완 지표를 제시했다. https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://github.com/google-research/rliable

[제안] 다음 분할을 기록한다. 같은 seed에서 나온 여러 표적, 같은 공통원인 사건으로 만든 여러 변형이 학습 및 확인 양쪽에 흩어지지 않게 한다.

| 검증 세트 | 변하는 것 | 주장 가능 범위 |
|---|---|---|
| ID-test | 새 독립 seed, 이미 사전등록한 표적·분포 | 지정 스트레스 모집단의 반복 성능 |
| target-OOD | 학습에 없던 R/P 자원 | 해당 판 안의 새 표적에 대한 예측력 |
| timing-OOD | 학습에 없던 시차/기간 또는 onset 구간 | 시간적 강건성 |
| composition-OOD | 단일/쌍으로 학습하고 삼중 또는 미본 쌍으로 확인 | 결합 전이 성능 |
| board-OOD | 기존 정책 계약이 호환되는 다른 판 | 확인한 판에 대한 외부 검증만 |

OOD에서 표본 수가 부족하면 전체 판에서 보편 개선이라고 확정하지 않는다. 학습 뒤 선택한 최악 조합은 탐색 결과로 저장하고 확인 시험에서 새 시드와 새 사건 집합으로 재평가한다.

성능 분포의 예로 동일 조건 paired 차이 $D$의 profile $F_h(x)=\Pr(D\le x\mid h)$를 그린다. $h$는 판/원인/겹침 등의 층, $x$는 비용 단위 또는 %p 등 D의 단위. $F_h(0)$은 개선하지 못한 비율(동률 포함). 설계 가중 $p_h$를 사용한 $F(x)=\sum_h p_h F_h(x)$는 그 분포에서만 의미가 있다. IQM은 분위수함수 $Q_D(u)$로

$$IQM(D)=2\int_{0.25}^{0.75}Q_D(u)\,du.$$

단위 D와 같다. 꼬리 양쪽을 줄이는 대표값이므로 위험한 소수의 복합 장애를 숨길 수 있다. 평균 장부, 층별 결과, 최대 손실, 결합 시드별 원자료, 법규 및 blocked 실패 건수를 대체하지 않는다. 최소 3개 정도의 실행으로 충분하다는 식의 범용 표본수 결론은 not found. 원 연구의 독립 task별 bootstrap은 같은 master seed가 모든 층에 공유되는 구조에는 그대로 적용하지 않는다.

### 9.2 2023 경제통계: 공통 기준은 공통 오차를 만든다

[통상/방법] James G. MacKinnon, Morten Ørregaard Nielsen, Matthew D. Webb, 2023, Journal of Econometrics 232(2), 272–299, “Cluster-robust inference: A guide to empirical practice”. 군집 회귀에서 점근적 추론과 군집 bootstrap의 적용 조건 및 한계, 군집 수와 크기 분포 보고를 제시한다. 특히 적은 군집·이질적인 군집에서 추론이 불안정할 수 있다. https://doi.org/10.1016/j.jeconom.2022.04.001 ; https://www.sciencedirect.com/science/article/pii/S0304407622000781 . 이 연구는 29대 물류 시드에 대한 특정 표본수 보장을 주지 않는다.

[제안/유도] 1차 독립 단위는 시드 블록 s이다(외생 사건을 여러 시드가 공유하면서 그 사건을 확률적으로 뽑은 모집단이면 사건이 더 상위의 독립 단위). 29대, 수천 틱, 여러 작지, 동일 무충격 기준을 공유하는 8개 조건은 독립 n에 추가하지 않는다.

예를 들어 같은 기준 $Y_0$를 후보 두 개와 비교하는 $D_1=Y_0-Y_1$, $D_2=Y_0-Y_2$이면

$$\operatorname{Cov}(D_1,D_2)=\operatorname{Var}(Y_0)-\operatorname{Cov}(Y_0,Y_2)-\operatorname{Cov}(Y_1,Y_0)+\operatorname{Cov}(Y_1,Y_2).$$

이는 공분산의 선형성에서 유도한 항등식이다. 공통 기준을 별도 행으로 반복 기록해도 공분산이 사라지지 않는다. 기준·후보·충격 조합의 결과 벡터 전체를 하나의 블록으로 resample하여 순위와 효과·상호작용을 다시 계산한다.

층 h별 모집단 가중치 $p_h$, 같은 seed 블록에서 얻은 비용 개선 $D_{s,h}$라 하면 $V_s=\sum_h p_hD_{s,h}$를 먼저 만든 뒤

$$\widehat\Delta=n^{-1}\sum_s V_s,\qquad
\widehat{\operatorname{Var}}(\widehat\Delta)=\frac{1}{n(n-1)}\sum_s(V_s-\widehat\Delta)^2.$$

완전 반복되고 독립·동일 분포 seed block 가정 아래의 분산 추정. 층이 불완전하거나 상위 사건이 공유된 경우 그대로 쓰지 않는다. $p_h$가 추정치면 그 가중치의 불확실성도 별도 포함해야 한다. 회귀형 추가 분석에 군집-강건 sandwich나 wild cluster bootstrap을 사용할 경우 독립 군집 정의와 군집 수·크기·불균형·모형의 조건을 명시한다. 단순 완전 블록 차이에는 복잡한 회귀보다 위 paired block 평균이 우선이다. 15짝은 실제로 15개의 독립 생성 확인용 블록이라는 가정이 성립해야 하며 부족한 tail 관측을 bootstrap 횟수를 늘려 해결할 수 없다.

### 9.3 운영 분포 미지 상황에서 결론의 가중치 민감도

[제안/유도] 기존 연구의 stress q와 deployment p 분리를 한 단계 더 나아가 결론의 강건성을 표시한다. 서로 다른 원인 층 $h$의 효과 $\Delta_h$를 추정했지만 실제 노출 비중 $p_h$를 모르면 다음 집합에서 가중치 민감도를 계산한다.

$$\mathcal P=\{p_h\ge0,\ \sum_h p_h=1,\ \ell_h\le p_h\le u_h\},$$
$$\Delta_{\min}=\min_{p\in\mathcal P}\sum_h p_h\Delta_h,\quad
\Delta_{\max}=\max_{p\in\mathcal P}\sum_h p_h\Delta_h.$$

$\ell_h,u_h$는 출처가 있는 운영 비중 경계 또는 명시적으로 가정한 sensitivity bound. 확률이 완전히 미지이고 시험 층만을 모집단이라 가정하여 simplex 전체를 쓰면 구간은 $\min_h\Delta_h,\max_h\Delta_h$다. 이는 선형함수의 극값 성질에서 유도한다. 실제 배포에 미시험 층이 있으면 이 범위를 배포 성과의 확정 상·하한이라 부르지 않는다. 불확실성도 포함하려면 seed-block 재표본 또는 사전에 정한 동시 신뢰구간에 기반해 민감도를 계산한다.

예시(실측 아님): 단일 사건 평균 개선 +4 비용 단위, 결합 사건 -6이면 결합 비중 $p$에서 가중 개선은 $4(1-p)-6p=4-10p$다. 양의 개선은 $p<0.4$일 때만 성립. 이 수치는 단순 수학 예이며 실제 발생률 추정이 아니다. 운영 분포 p 및 credible bounds의 실측: not found. 희귀 원인을 과표본했다면 raw mean과 가정한 weighted mean을 구별한다.

## 10. 반증 계약: 예측기의 점수와 실제 완화 정책의 성공을 분리

[제안] 기존 판정 계약의 정확한 상대 총비용·정시율 마진 수치는 이번 조사에서 not found. 이를 새 숫자로 대체하지 않는다. 다음은 기존 판정에 추가하는 확인 순서다.

### 10.1 순위 예측의 반증

정상 상태의 출하량 순위, 정적 중심성, 차량시간 부담, §3–§5의 동적 경합·잔여 여유를 반영한 후보를 각각 고정한다. 표적 i에 대해 사전 예측 손실 $\widehat L_i$와 새 시드·새 충격에서 관측한 $\bar L_i$의 순서 일치를 평가한다. 동일한 단위·강도·기간·정책·손실 정의의 비교를 사용한다.

쌍 순위 concordance(동률 처리 고정):

$$C=\frac{\sum_{i<j}w_{ij}c_{ij}}{\sum_{i<j}w_{ij}},\quad
c_{ij}=\begin{cases}
1,&(\widehat L_i-\widehat L_j)(\bar L_i-\bar L_j)>0\\
0,&(\widehat L_i-\widehat L_j)(\bar L_i-\bar L_j)<0\\
1/2,&\text{한쪽 이상 동률}
\end{cases}.$$

$C$ 무차원, $w_{ij}$는 사전 선언한 비음수 쌍 가중치(초기 모두 1), 분모 0이면 NA. 완전 무작위 교환가능 순위의 기대 concordance는 0.5(대칭성에서 유도). 그러나 비교 가능한 실제 자원쌍이 적으면 검정력이 낮고 쌍 수가 독립 n은 아니다. 비용 절대오차 $MAE=m^{-1}\sum_i|\widehat L_i-\bar L_i|$도 동일 비용 단위로 보고하며, 순위의 시간·판별 변화를 별도 표시한다. 순위 평가에는 seed block 또는 사건 block 단위 불확실성을 반영한다.

미리 정한 후보-기준 concordance 차이의 구간 상한이 0 이하이면 '기준보다 더 정확한 순위' 주장을 기각한다. 차이가 0을 포함하거나 홀드아웃 표적 수가 너무 적으면 미결이다. 예측 개선 주장의 채택 조건은 사전에 승인한 최소 효과 및 MAE/순위의 합의 규칙을 충족하는 것이다. 최소 실질효과의 실제 프로젝트 수치: not found.

### 10.2 완화 정책의 반증

다음 순서대로 판정한다. 탐색에서 가장 효과가 컸던 정책을 같은 seed에서 재평가해 채택하지 않는다.

| 가설 | 독립 확인에서의 실패·미결 |
|---|---|
| H-A: 단일 충격 순위가 미본 표적과 결합 조건에서 손실을 예측 | 비교 기준에 이기지 못함을 보이는 구간 또는 순위 반전; 증거 부족은 미결 |
| H-B: 첫 장애 후 잔여 여유를 고려하면 추가 장애에 더 잘 대응 | 순차 공동 조건에서 기존 정책 대비 추가 적체/비용 개선 주장의 상한 ≤0이면 해당 주장 반증 |
| H-C: 공동 원인 및 동시 충격 완화 | 111 및 사전 지정한 쌍 충격에서 공식 비용 개선·기존 정시율 마진과 blocked/법규 계약 검증. 기존 계약 실패면 채택 불가 |
| H-D: 최악 조건에도 강건 | 어떤 사전 정의한 조건에서라도 허용 범위 초과 시 보편 강건성 주장 반증. 빈도와 별개로 사례 기록 |
| H-E: 배포 운영 개선 | p 미지 또는 미시험 층 존재 시 not found. 스트레스 설계 분포의 결과만 보고 |

정상 상태의 성능이 악화되더라도 장애 추가손실이 작아 보일 수 있으므로 $D$와 $M$을 같이 보고한다. 동일 표적의 모든 조합에서 개선이 없다고 해서 모든 가능한 다른 정책이 실패했다는 뜻은 아니다. 실험 실패(충격 주입 오류, 다른 외생 난수, 정책이 미래를 읽음)와 정책 실패(합법적 동일 조건에서 성능 저하)를 구별한다. 개선을 증명하지 못한 경우 '통계적으로 미결'이지 자동 동등/안전 선언이 아니다.

### 10.3 지식베이스에 저장할 새로운 증거 필드

[제안] 기존 seed 행 및 장부 필드 외에 다음을 추가한다. 실제 저장소 코드를 수정하지 않는다.

    claim_id, estimand_id, population_id, population_kind, board_id,
    condition_id, shock_manifest_hash, cause_id, incident_cluster_id,
    direct_target_set, onset_ticks, recovery_ticks, exposure_area_hours,
    overlap_area_hours, visibility_profile, restoration_event,
    seed_block_id, shared_baseline_id, independent_unit_type, split_id,
    sampling_probability_q, deployment_probability_p, weight_source_url,
    policy_version, prediction_frozen_at, candidate_selection_set,
    actual_cost_total, actual_OTIF, open_overdue_count, service_loss_order_hours,
    truck_competition_hours, recovery_censored, legal_violation_delta,
    blocked_delta, confidence_method, n_independent_blocks,
    CI_low, CI_high, primary_metric, multiplicity_family, verdict,
    source_url, evidence_grade, limitations

source_url은 주장의 근거 원문(프로젝트 내부 실행은 commit 및 결과 파일 식별자)이고, seed block과 incident cluster는 독립 단위의 가정을 기록한다. 배포 가중치·법규·원자료에 공개 URL이 없으면 not found 및 내부 근거 식별자를 남긴다. 결과 데이터에서 독립 n과 run row count를 둘 다 출력한다.

## 11. 2021–2026 진전의 요약 및 이전 경계

| 연도 | 분야와 관찰/방법의 진전 | 이번 과제에서 추가된 요소 | 그대로 옮기면 안 되는 것 | 출처 URL |
|---|---|---|---|---|
| 2021 | L2RPN 순차 운영 benchmark; WILDS OOD; RL 소표본 불확실성; 양측 IO 제약 | 시나리오/정책 분리, 미본 판·원인, 합법적인 제약 할당 | 전력 물리·이미지 데이터·경제의 외부 수요 변화 | https://proceedings.mlr.press/v133/marot21a.html ; https://proceedings.mlr.press/v139/koh21a.html ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1080/09535314.2021.1926934 |
| 2022 | Dong et al. 복합 도로망 장애; Diem et al. 기업별 시스템 위험; Renesas 지진 회복 발표 | 대체경로의 기능 손실, 규모/중심성 기준의 반증, 복구와 적체 구분 | 연결성 감소율을 OTIF로, 경제손실 비율을 부품비로 변환 | https://www.nature.com/articles/s43247-022-00366-0 ; https://www.nature.com/articles/s41598-022-11522-z ; https://www.renesas.com/en/about/newsroom/update-4-final-impact-march-16-earthquake-coast-fukushima-prefecture-renesas-operation-1 |
| 2023 | Feng et al. 희귀 안전 사건 가속; MacKinnon et al. 군집 추론 지침 | 반례 발견과 확률 추정 분리, 재사용 기준의 공분산 보존 | 자연 주행 데이터의 가속 효과·분포, 소군집 무조건 유효성 | https://doi.org/10.1038/s41586-023-05732-2 ; https://doi.org/10.1016/j.jeconom.2022.04.001 |
| 2024 | BoE SWES 시스템 전체 상호작용 시험; EAGLE-I 데이터 descriptor | 대응에 의한 추가 경합, 사건 단위 자료와 결측 관리 | 금융 가격·정전 고객수를 장부나 차량 용량으로 직접 전환 | https://www.bankofengland.co.uk/financial-stability/boe-system-wide-exploratory-scenario-exercise/boe-swes-exercise-final-report ; https://www.nature.com/articles/s41597-024-03095-5 |
| 2025 | TPL-008-1 규제 승인·후속 시행 준비 | 실제 공통 극한 사건을 기준/민감도 사례로 사전 선언 | 전력망 규격의 허용 손실 기준 | https://www.nerc.com/standards/reliability-standards/tpl/tpl-008-1 |
| 2026 | TPL-008-1 시행, Li et al. 과거 홍수 반사실 시험, Mancini et al. 위험의 시간적 변화 | 사건 라이브러리, 현 판에서 역사형 충격 재생, 순위의 시점별 검증 | 현 판에서 미검증한 실제 홍수 발생확률, 장기 거래망 재편 | https://www.nerc.com/standards/reliability-standards/tpl/tpl-008-1 ; https://doi.org/10.1016/j.trd.2026.105292 ; https://doi.org/10.1093/pnasnexus/pgag233 |

### 11.1 조사에서 해결되지 않은 것

| 요구 근거 | 조사 상태 |
|---|---|
| 실제 EU-LEIPZIG 29대 기준 seed 목록, 표적 H/R/P의 정확한 ID와 엔진 충격 주입 API | not found. 이번 과제는 자료 조사 및 실험 계획 작성으로 한정; 실제 엔진 실행 없음 |
| 동일한 자동차 인바운드 트럭 공유 구조의 공통 원인 발생률·상관계수·통지 지연·TTR 분포 | not found |
| 8.6일 내 양방향·측방 전파 확률 계수, DBN 계수의 독립 검증 | not found |
| 현재 판에 최적화한 완화 정책의 joint shock 개선 및 out-of-sample 순위 성능 | not found; 실제 실행·평가 필요 |
| Renesas 제품별 실제 출하 회복 완료 시점 및 적체 정상화 기간 | not found; 발표 전망과 생산능력 회복을 구별 |
| 2026 영국 도로망 연구의 독립 공개 코드 다운로드와 원자료 전수 확인 | not found; 공개 코드 설명 및 요청 기반 데이터 접근 표기만 확인 |
| NERC TPL-008-1 최종판 조문 전체 대조 및 benchmark 파일 재생 | not found; 공식 상태 페이지, 최종 투표안 텍스트 확인. 투표안 페이지 이미지 열기는 실패 |
| 일부 출판사 원문 전체 열람 | 지정 세 URL, Pichler–Farmer, 2026 TRD, 2026 PNAS Nexus, Feng 등의 직접 접근이 제한됨. 공식 서지, 초록, 검색에 노출된 본문, 대학/저자 자료로 보완. 검증하지 못한 표·수치는 인용하지 않음 |
| 운영 모집단 가중치와 현재 판정 계약의 구체적 마진 | not found; 기존 계약은 유지, 새로운 수치는 설계 제안으로만 표시 |

의사결정: 이 보고서에서 선택한 기간/강도/순위 지표/예시 문턱, 완화 최적화 식, 제안 생성기는 저자의 설계 초안이다. 실제 고장 데이터에 맞춘 calibration 결과가 아니다. 원문 보고서의 충격 시험 및 통계 규칙을 대체하기보다는 순차·공통 구조·경합·OOD·반례 탐색이라는 추가 시험 축을 제안한다. 기본 장부·법·수요를 바꾸지 않고, 정책이 미래 장애를 읽거나 예측 결과를 같은 자료로 평가하는 것을 금지한다.

## 12. 최종 권고-출처 매핑: 이웃 분야의 시각이 우리 실험에서 바꾸는 것

| ID | 이번 시각으로 바뀌는 실험/판정 | 근거 및 원문 URL |
|---|---|---|
| A01 | 동시 충격 외에 첫 장애 대응 후 두 번째 장애, 공통 구조 장애를 각각 등록 | NERC TPL-001-5.1 P6/P7, https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-5.1.pdf |
| A02 | 실제 공통 사건의 직접 피해 집합·기간·통지를 보존, 기준/민감도 분리 | FERC 2021, https://www.ferc.gov/news-events/news/final-report-february-2021-freeze-underscores-winterization-recommendations ; NERC 2026, https://www.nerc.com/standards/reliability-standards/tpl/tpl-008-1 |
| A03 | 도로 연결성과 시간 내 유효 대체 서비스 능력을 분리, 우회·경합 손실 기록 | Dong et al. 2022, https://www.nature.com/articles/s43247-022-00366-0 ; Li et al. 2026, https://doi.org/10.1016/j.trd.2026.105292 |
| A04 | 완화 문제와 실제 배차를 구별하고 BOM/차량 할당의 민감도 및 동적 순위 검증 | Pichler & Farmer 2021, https://doi.org/10.1080/09535314.2021.1926934 ; Diem et al. 2022, https://www.nature.com/articles/s41598-022-11522-z ; Mancini et al. 2026, https://doi.org/10.1093/pnasnexus/pgag233 |
| A05 | 공유차량 수요 경합을 폐루프로 재평가, 개별 공장 이익의 단순 합 금지 | Bank of England SWES 2024, https://www.bankofengland.co.uk/financial-stability/boe-system-wide-exploratory-scenario-exercise/boe-swes-exercise-final-report |
| A06 | 시나리오·관측·허용 행동·평가기 분리, 재계획과 fallback의 합법성·정보 누출 검증 | Marot et al. 2021, https://proceedings.mlr.press/v133/marot21a.html ; https://github.com/Grid2op/grid2op |
| A07 | 물리 복구·생산/서비스 회복·적체 해소와 우측 검열을 나눠 기록 | Renesas 2021/2022, https://www.renesas.com/en/about/press-room/update-10-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity ; https://www.renesas.com/en/about/newsroom/update-4-final-impact-march-16-earthquake-coast-fukushima-prefecture-renesas-operation-1 |
| A08 | 사건 템플릿과 데이터 품질 검증, 실제 발생확률 없으면 확률 주장 금지 | Brelsford et al. 2024, https://doi.org/10.1038/s41597-024-03095-5 ; PNNL/DOE, https://catalog.data.gov/dataset/event-correlated-outage-dataset-in-america |
| A09 | 희귀 고손실 반례 탐색과 고정 확인 시험 분리, likelihood 보정 없으면 운영 확률 not found | Corso et al. 2021, https://doi.org/10.1613/JAIR.1.12716 ; Feng et al. 2023, https://doi.org/10.1038/s41586-023-05732-2 |
| A10 | 새 표적·기간·결합·판을 봉인해 순위와 실제 정책 효과를 따로 반증 | Koh et al. 2021, https://proceedings.mlr.press/v139/koh21a.html ; Agarwal et al. 2021, https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html |
| A11 | 공통 기준 재사용에 따른 공분산 유지, 독립 seed/incident block CI 및 strata 가중치 민감도 | MacKinnon et al. 2023, https://doi.org/10.1016/j.jeconom.2022.04.001 ; Agarwal et al. 2021, https://github.com/google-research/rliable |
| A12 | 기본 29대·기존 장부·외부 수요·법규 유지, 미완료 적체는 진단으로만 추가하고 결합 완화 실패 시 채택하지 않음 | 사용자 과제 및 기존 X010 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md ; SWES 시스템 전체 시험 https://www.bankofengland.co.uk/financial-stability/boe-system-wide-exploratory-scenario-exercise/boe-swes-exercise-final-report |
