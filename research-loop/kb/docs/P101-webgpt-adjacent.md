---
id: P101-webgpt-adjacent
question_id: P101
domain: common-engine
source: webgpt-adjacent
title: 진공 펌프의 유동 영역 전환과 배기 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — VACUUM_PUMP 행의 공정 모델·실측 연결 한계
---
# P101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 진공 용기 배기 축약 모델의 이웃 분야와 최근 동향: 물리 보존, 독립 계측, 계수 식별 및 검증

조사일: 2026-11-29. 대상: 공정 독립 공통 물리 엔진의 P101(유동 영역 전이를 지나는 용기 pump-down). 일반 채팅에서 직접 웹 검색, 출판사·학술기관·표준기관·저자 자료 열람을 수행했다. Deep Research는 사용하지 않았다.

## 0. 결론과 기존 조사와의 관계

기존 일반 조사 파일을 GitHub master에서 읽었다(확인한 blob SHA: 6662fbaa5250d1c583576bb28da42428feedf138). 그 보고서의 Leybold 완전 Knudsen 식, ISO 21360 펌프 시험, Tison, Sharipov–Seleznev, Kunze 등의 전이유동 데이터와 H0/H1 검증 설계를 다시 일반론으로 조사하지 않는다. 기존 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P101/webgpt.md . 이번 보고서는 다른 분야의 사례를 근거로 P101의 설계 및 검증 방식을 변경할 부분을 제안한다.

**핵심 권고: 영역별 유동 식을 바꾸는 작은 압력 ODE에서, 독립 계측 가능한 부품을 연결한 보존형 회색상자 네트워크로 발전시키고, 적합도·식별가능성·예측 검증·운전 최적화를 분리한다.** 기본 장관의 연속 Knudsen closure는 유지하되 단순한 압력 임계값이 아니라 국소 희박도, 압력비, 기하, 열 경계에 따라 유효성 판정을 한다. 전이 영역용 고비용 계산이나 데이터는 전체 엔진을 대체하기보다 부품 closure의 검증과 보정에 사용한다. 이 제안은 아래 동결건조·가스망·희박기체·계측학·시스템생물학·제어 연구를 종합한 설계안이지 특정 논문이 우리 엔진 전체를 검증했다는 뜻이 아니다.

| 증거 수준 | 이웃 분야에서 얻은 판단 | 우리에게 전이되는 범위 |
|---|---|---|
| 확립된 관계 | 보존량의 수지, 연결점의 유량 평형, 독립 계측의 원칙 | 노드/엣지 계약 및 단위·잔차 검사 |
| 사례에서 검증 | 동결건조 부품별 압력손실 모델, 가스망 축약, 저유량 독립 계측 | 구조와 실험 방법; 대상 가스·기하의 수치 계수는 자동 전이 불가 |
| 조건부 공학 방법 | 가스별 closure, 압력계 관측 모델, 계층형 식별·최적화 | 미계측량과 유효영역을 명시할 때 |
| 연구 단계 | 비평형 kinetic 해법, 데이터 기반 다중 충실도 보정, 학습 제어 | 오프라인 고충실도 비교 및 실험 선택; 즉시 기본 솔버로 채택하지 않음 |
| 이번 조사에서 미발견 | 독립 펌프 맵, 전체 실측 원형관 기하, 모든 영역을 지나는 실측 p(t), 계측 불확도 및 입력 이력을 함께 제공하는 신규 공개 benchmark | not found. 인접 산업 자료를 결합해 독립 전체 장치 합격으로 주장하지 않음 |

직접 근거: Stratta et al. (2026), https://doi.org/10.1021/acs.iecr.5c02756 ; Himpe et al. (2021), https://doi.org/10.1186/s13362-021-00109-4 ; Eckel et al. (2022), https://doi.org/10.1088/1681-7575/ac7927 ; Wieland et al. (2021), https://doi.org/10.1016/j.coisb.2021.03.005 ; Guo et al. (2026), https://doi.org/10.1186/s42774-025-00252-1 .

프로젝트의 성숙도 65/100, 불확도·실측 피드백 4/10, 승인된 독립 실험 정확도 없음은 사용자 제공 내부 상태다. 이번 조사만으로 이 점수를 올리거나 실험 합격을 선언하지 않는다. 용도는 공장 공정의 목표압 도달시간과 압력 이력 예측이다. 유체 구조 연성, 플라스마 및 극고진공 표면 화학 전체 해석은 범위 밖이다.

## 1. 2021–2026년 인접 연구 지도

| 분야 | 원문·발행처 | 관찰된 진전 | 전이 / 전이 금지 |
|---|---|---|---|
| 제약 동결건조 | Stratta, Kadambi, Pasero, Burcat, Braatz, Trout, Slocum, Pisano (2026), Industrial & Engineering Chemistry Research 65(11), 6066–6076, https://doi.org/10.1021/acs.iecr.5c02756 | 개별 압력손실 부품을 결합하여 장비의 진공 유동 예측, 소형 챔버 및 연속 터널 비교 | 부품 라이브러리, 두 규모 검증 / 물 응축기의 경계를 일반 펌프에 복제 금지 |
| 천연가스 전송망 | Himpe, Grundel, Benner (2021), Journal of Mathematics in Industry 11, 13, https://doi.org/10.1186/s13362-021-00109-4 | morgen: 시스템 모형, 수치 솔버, 축약을 분리한 네트워크 비교 | 압력/유량의 분리, 보존망 및 다수 질의 / 고압 연속체 마찰계수의 진공 외삽 금지 |
| 진공 저유량 계측 | Eckel, Barker, Fedchak, Newsome, Scherschligt, Vest (2022), Metrologia 59(4), https://doi.org/10.1088/1681-7575/ac7927 | 가변 체적·정압 유량계로 미세 유량의 독립 측정 | 펌프와 배관을 독립 추정 / XHV 기구의 저유량 계수나 정확도를 일반 공장 배기에 복제 금지 |
| MEMS 희박유동 | Brancher, Johansson, Perrier, Graur (2021), Journal of Fluid Mechanics 923, A35, https://doi.org/10.1017/jfm.2021.586 | 압력 구배와 온도 구배가 유발하는 흐름을 별도 실험 | 온도 경계 및 표면 상호작용 식별 / 등온 관 계수의 열구배 조건 무검증 사용 금지 |
| 복잡 미세통로 | Schweizer et al. (2025), Vacuum 238, 114213, https://doi.org/10.1016/j.vacuum.2025.114213 | 미세 CT로 형상을 확인한 테이퍼 관의 양방향 압력 유동 | CAD 단면의 가변성, 방향별 검증 / 같은 수력 직경만으로 모든 형상을 동치 취급 금지 |
| 희박 혼합기체 | Gu, Deng, Chen (2025), Physical Review E 112, 045110, https://doi.org/10.1103/89dw-9787 | 선형화 이원 기체 Boltzmann의 정상 응답계수로 비정상 관 흐름을 모델링하는 연구 | 종별 상태/국소 계수 표 / 혼합기체를 평균 분자량 하나로 항상 축약한다는 보증 아님 |
| 다중 스케일 유동 | Guo, Xu, Zhu (2026), Advances in Aerodynamics 8, 8, https://doi.org/10.1186/s42774-025-00252-1 | 충돌 이력에 따른 기체 운동의 표현과 다중 스케일 해법 | 고충실도 closure 표 생성 및 비교 / 공장 시간 틱과 분자 충돌 시간 동일시 금지 |
| 극저온 장비 | Swanger, Fesmire, Jacobson, Butts, Cihlar (2023), 25th Joint CEC/ICMC 발표, NASA 공개 기록 2024, https://ntrs.nasa.gov/citations/20240000073 | 대규모 극저온 저장 탱크 단열 공간의 장시간 배기 실제 사례 | 누설·벽면·펌프 변경 이력의 중요성 / 단열 분말 배기 계수를 빈 용기에 전용 금지 |
| 시스템생물학 | Wieland, Hauber, Rosenblatt, Tönsing, Timmer (2021), Current Opinion in Systems Biology 25, 60–69, https://doi.org/10.1016/j.coisb.2021.03.005 ; Gevertz, Kareva (2024), npj Systems Biology and Applications 10, article 2, https://www.nature.com/articles/s41540-023-00325-1 | 식별가능성 중심의 모델 분석과 최소한으로 충분한 실험 설계 | 독립 센서/운전 자극, profile likelihood / 잘 맞은 하나의 곡선만으로 계수의 진실성 주장 금지 |
| 공정 제어 | Chia, Poulin, Bouchard, Lapointe-Garant, Van Meervenne, Taveirne (2023), Chemical Engineering Research and Design 193, 281–293, https://doi.org/10.1016/j.cherd.2023.03.033 | 동결건조 pilot 장비의 모델 예측 제어 | 관측 피드백과 최적화 / 동일한 생산성 향상률이나 제어기를 바로 복제 금지 |
| ML 및 OR | Krishnapriyan et al. (2021), NeurIPS 34, https://proceedings.neurips.cc/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html ; Mikkola et al. (2023), AISTATS, https://proceedings.mlr.press/v206/mikkola23a.html ; Fan et al. (2024), UAI, https://proceedings.mlr.press/v244/fan24a.html | PINN 실패 양상, 저충실도 모델의 비용·불일치, 입력 의존 fidelity | 불확실 영역에 고충실도/실험 예산 투입 / ML 예측 자체를 보존·독립 검증의 대체물로 인정 금지 |
| 의료기기 모델 신뢰도 | FDA (2023), Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions | 사용 맥락 및 모델 위험에 맞춘 신뢰도 증거 | 의도된 사용에 따른 검증 비용·엄격성 / 의료기기 규제의 법적 적용 주장 금지 |

2026년 자료는 위에서 발행 사실을 확인한 연구에 국한한다. 전 세계 2021–2026년 모든 연구를 망라했다는 주장이 아니며, 초록만 확인된 자료의 내부 수치·도표는 별도로 not found로 기록한다. 오래된 항공우주·식품 사례는 최근 연구로 분류하지 않고 공개 실험자료를 보강하는 보조 근거로만 사용한다.

## 2. (a) 경계와 계측 — 가스망, 동결건조, 계측학에서 배울 점

### 2.1 공정 경계: 진공 용기가 하나의 상태만 갖는다고 단정하지 않는다

공정 입력은 용기의 자유 기체 부피, 기체 조성과 온도, 형상·연결 관계, 밸브 실제 동작, 펌프 구동 및 배압, 누설·방출·공정 가스 공급 이력이다. 관측 출력은 용기와 펌프 입구 압력, 유량, 영역별 유동 판정, 목표압 통과 시각이다. 열부하와 흡착은 필요에 따라 별도의 상태로 둔다. 다음은 인접 산업을 참조한 우리의 구성 제안이다.

~~~text
 외부 공급 / 벽·제품의 방출 / 누설
                  ↓
      [vessel: n_i, T, V, p_c]
                  │
       [valve + line: geometry,
        mass-flow closure, validity]
                  │
       [suction plenum: n_i,T,p_s]
                  │
       [pump map: p_s, rpm, gas, p_back]
                  ↓
            외부 배압 경계

 관측: p_c, p_s, T, 실제 밸브 개도, rpm, p_back
 별도 시험: V, line conductance, S(p), gas load, sensor calibration
~~~

동결건조의 2026년 연구는 압력손실 부품을 결합하여 소형 시험 장비 및 대형 터널에 적용한다. 단일 직관 상관식만으로 여러 형상을 대표시키지 않는 접근은 CAD face role을 지원하는 우리 엔진과 맞는다. 해당 분야에는 수증기 생성과 응축이라는 별도 물질 경계가 있으므로 그것을 일반 진공 펌프의 기저압 조건으로 사용하면 안 된다. Stratta et al., 2026, 논문 및 보충자료: https://pmc.ncbi.nlm.nih.gov/articles/PMC13022806/ ; https://pubs.acs.org/doi/10.1021/acs.iecr.5c02756?goto=supporting-info .

가스망의 morgen은 시스템, 솔버, 축약의 책임을 분리한다. 기체 압력과 유량의 네트워크 상태, 입출력 경계, 선형·비선형 해석 선택을 독립 관리한다는 점이 유용하다. 그러나 천연가스 전송망의 등온 Euler 계열 모델은 고압 연속체 전송을 위한 것이며 분자유동 전이를 검증한 연구가 아니다. Himpe et al., 2021, https://doi.org/10.1186/s13362-021-00109-4 .

### 2.2 계측을 입력으로 만드는 방법

| 입력 및 관측량 | 측정 계약(제안) | 단위·실측 방법 | 출처 |
|---|---|---|---|
| V_c, V_s | CAD 자유부피 + 독립 체적 시험, 장착 제품·배관·밸브 dead volume 반영 | m³, 가스 팽창, 교정 기준 체적 | Eckel et al. 2022, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933426 ; 기존 P101의 ISO 및 체적 시험 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P101/webgpt.md |
| D, L, A(x), 실제 표면 | 내경·최소 단면·중심선 길이, 테이퍼·방향·밸브 및 엘보, 제조 오차; 필요한 경우 단면 스캔 | m, m²; 캘리퍼, 적합한 단면 계측, 미세 CT | Schweizer et al. 2025, https://publikationen.bibliothek.kit.edu/1000180268 |
| T_g(t), T_w(t), gas | 기체·벽 온도를 구별하고 조성·습도·준비 이력을 저장 | K; 교정 RTD/열전대, 가스 성적서 | Brancher et al. 2021, https://doi.org/10.1017/jfm.2021.586 ; Stratta et al. 2026, https://pmc.ncbi.nlm.nih.gov/articles/PMC13022806/ |
| p_c(t), p_s(t), p_back(t) | 실제 위치와 원시 시간축, 절대압, 게이지 종류, 응답·교정 범위, 교차구간 | Pa; 정전용량식·기타 범위에 적합한 진공계, 겹치는 압력에서 교차 확인 | Stratta et al. 2026, 위 논문; 기존 P101, ISO 3567 및 27893 https://www.iso.org/standard/85890.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/58/85889.html |
| S_p(p_s,g,rpm,p_back) | 별도 시험돔 또는 알려진 주입량으로 펌프 맵 측정, 명목값과 구분 | m³/s; Q/p 또는 해당 규격의 기저압 보정 | ISO 21360-1:2020 제2판 §5, https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html |
| q_load, q_leak | 격리 압력 상승 및 독립 주입 실험, 장치 상태 이력 | mol/s 또는 Pa·m³/s, 서로 다른 기체온도에서는 몰유량 기준 | Eckel et al. 2022, https://doi.org/10.1088/1681-7575/ac7927 ; Swanger et al. 2023, https://ntrs.nasa.gov/citations/20240000073 |

가스 팽창 체적의 이상기체 등온 관계는 다음과 같이 재유도할 수 있다.

$$V_x=V_r\frac{p_r-p_e}{p_e-p_x}.$$

여기서 기준 체적 V_r와 미지 체적 V_x는 m³, 초기 압력 p_r, p_x와 평형압 p_e는 Pa이다. 같은 온도, 연결 후 평형, 누설·흡착·연결 체적 보정이 전제다. 서로 비슷한 압력의 차를 분모로 사용하면 민감도가 증가한다. 기존 P101의 체적 계약을 독립 시험 입력으로 격상하는 제안이다.

독립 저유량 계측의 실례로 Eckel 등의 정압 유량계는 압력이 유지되도록 가변 체적을 줄이며 기체 공급량을 정한다. 논문 Eq. (1)의 등온·정압 형태는

$$\dot n=-\frac{p}{RT}\frac{dV}{dt}+\dot n_{\rm OG},$$

여기서 $\dot n$은 유량계에서 나온 몰유량(mol/s), $p$는 Pa, $T$는 K, $R$은 J/(mol·K), $dV/dt$는 m³/s, $\dot n_{\rm OG}$는 장치 자체 방출가스 보정(mol/s)이다. 2022년 논문에 있는 식과 측정법이며, 해당 논문의 원문 p.2 Eq.(1)을 확인했다. 독립 주입량은 압력시간 곡선 하나로 펌프와 관을 동시에 피팅하는 경우에 비해 별도의 정보가 된다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933426 .

### 2.3 관측 모델도 독립 부품이다

계측학을 전이한 제안으로, 실제 압력 p와 계측기 출력 y를 동일시하지 않고 교정 및 지연의 영향을 다음과 같이 분리할 수 있다.

$$\tau_g\dot z=p_{\rm port}-z,\qquad y=g_g z+b_g+\epsilon.$$

$z$는 센서 내부의 지연된 압력 상태(Pa), $\tau_g$는 응답시간(s), $g_g$는 이득(무차원), $b_g$는 영점(Pa), $\epsilon$은 측정 잡음(Pa). 위 일차 지연식은 우리 후보 관측 모델이지 모든 진공계에 대한 표준 동특성 식이 아니다. 게이지 종류·가스·압력 범위별로 실제 응답 시험을 해서 채택해야 하며 해당 장비의 $\tau_g$ 범위: not found. 이득, 영점, 응답시간을 검증 데이터의 압력 오차에 맞추어 사후 튜닝하지 않는다. NIST 실측 기법 및 ISO 진공계 교정과의 관계: https://doi.org/10.1088/1681-7575/ac7927 ; https://www.iso.org/standard/85890.html .

## 3. (b) 보존형 축약 모델과 유동 전이

### 3.1 기본식: 노드에는 보존량, 엣지에는 관계식

기존 P101의 기체 수지와 컨덕턴스 모델은 유지한다. 이번 보고서에서 추가하는 것은 연결망의 상태 계약과 여러 충실도 수준의 closure를 교체하는 방법이다. 다음은 이상기체·정해진 노드 부피의 보존식에서 유도한 우리의 이산화 모델이며, 외부 논문의 실험 정확도를 이전한 식이 아니다.

$$p_j=\frac{RT_j}{V_j}\sum_i n_{ij},$$

$$\frac{d n_{ij}}{dt}=\sum_e B_{je} f_{ie}+s_{ij}-r_{ij}.$$

| 기호 | 정의 | 단위 |
|---|---|---|
| $j,e,i$ | 체적 노드, 연결 엣지, 기체 종 인덱스 | — |
| $B_{je}$ | 방향을 포함한 incidence matrix, 들어오는 쪽 +1, 나가는 쪽 −1 | 무차원 |
| $n_{ij}$ | 노드 j 내 종 i의 몰수 | mol |
| $f_{ie}$ | 엣지 e의 종별 몰유량 | mol/s |
| $s_{ij},r_{ij}$ | 외부 공급·방출 및 외부 제거 | mol/s |
| $R,T_j,V_j,p_j$ | 기체상수, 절대온도, 자유부피, 절대압 | J/(mol·K), K, m³, Pa |
| $h$ | 내부 물리 적분 간격 | s |

등온 동일 가스에서 throughput $Q=RTf$ (Pa·m³/s)를 쓰면, 준정상 단일 관과 단일 펌프는 다음과 같다.

$$Q_\ell=C(p_c,p_s,T,g,G)(p_c-p_s),\qquad Q_p=S_p(p_s,g,\omega,p_{\rm back})(p_s-p_b),$$

$$Q_\ell=Q_p,\quad V_c\dot p_c=Q_{\rm load}-Q_\ell.$$

$G$는 기하와 벽면 조건의 집합, $g$는 기체, $\omega$는 펌프 구동 상태, $p_b$는 기저압이다. $C,S_p$는 m³/s, 압력은 모두 Pa. 순배기량에 대한 기저압 보정형 모델을 사용한다는 가정이며, gross/net speed 정의에 맞춰 이중 보정을 금지한다. 펌프 입구 압력 $p_s$는 별도 미지수로 푼다. 압력이 다른 노드의 저장량이 의미가 있으면 준정상 조건 대신 해당 노드의 수지를 적분한다.

상수 C, S_p 및 p_b=0인 특수 경우에만

$$S_{\rm eff}=\frac{CS_p}{C+S_p},\qquad Q_\ell=p_cS_{\rm eff}.$$

근거: 기존 일반 보고서의 Leybold 2016년 12월 개정본 §1.5.2–1.5.3 식 (1.24) 및 §2.3, https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; 네트워크 형태의 설계 유추: Himpe et al. 2021, https://doi.org/10.1186/s13362-021-00109-4 ; 부품 모델 조합 사례: Stratta et al. 2026, https://doi.org/10.1021/acs.iecr.5c02756 .

비등온이면 온도에 따라 바뀌는 Pa·m³/s를 그대로 두 노드의 보존량으로 연결하지 말고 mol/s 또는 kg/s로 교환한다. 열수지 및 에너지 모델까지 확장하기 전에는 등온 가정을 검증 범위에 명시한다.

### 3.2 전이 자체: 보간, 국소 적분, 고충실도 승격

$D$는 원형관 내경(m), $L$은 길이(m), $\bar p=(p_c+p_s)/2$ (Pa), $\mu$는 점도(Pa·s), $M$은 몰질량(kg/mol)이다. 기존 장관 등온 층류 및 분자유동 극한은 다음과 같다.

$$C_v=\frac{\pi D^4\bar p}{128\mu L},\qquad C_m=\frac{\pi D^3}{12L}\sqrt{\frac{8RT}{\pi M}}.$$

$Kn_D=\lambda/D$, $\lambda$는 정의를 명시한 평균자유행로(m). 반경 기준 Kn과 구별한다. Leybold 식 (1.26)의 공기 20°C 긴 원형관 공학 closure는 원 단위 d,l[cm], $\bar p$[mbar], C[L/s]에서

$$C=135\frac{d^4}{l}\bar p+12.1\frac{d^3}{l}\frac{1+192d\bar p}{1+237d\bar p}.$$

즉 상수 임계압에서 속도를 갑자기 바꾸지 않는 연속 보간이다. 원문 단위의 수치 계수이며 다른 단위, 다른 가스, 짧은 관 및 비층류에 그대로 사용하지 않는다. 이 식의 세부 유도, 수치 계수 및 D·p 영역은 기존 조사에 있다. 출처: Leybold, 2016-12 개정본 §1.5.3, https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf .

새로운 방법은 희박유동 및 가스망의 국소 closure를 활용한 압력적분형이다. 국소 구배에 대해 선형인 등온·균일관·정상 일차원 모델에서

$$Q=-K(p,T,g,G)\frac{dp}{dx},\qquad Q=\frac{1}{L}\int_{p_s}^{p_c}K(p,T,g,G)\,dp.$$

$x$는 축 방향 좌표(m), $K$는 국소 throughput-압력구배 계수(m⁴/s). 일정 $K$이면 $C=K/L$이고, Poiseuille 극한의 $K=\pi D^4 p/(128\mu)$를 적분하면 $Q=\pi D^4(p_c^2-p_s^2)/(256\mu L)$가 된다. 이는 차원과 극한을 보존하는 자체 유도다. 큰 전체 압력비에 대해 자동으로 정확해진다는 뜻은 아니다. 국소 평형/완전 발달, 작을 만큼의 국소 비평형, 저관성, 등온 등이 성립하지 않는다면 별도 모델이 필요하다. 가변 단면에서는 K가 x에도 의존하므로 단순 압력 적분식 대신 축 방향 경계값 문제나 검증된 엣지 분할을 사용한다.

Brancher et al.의 2021년 직사각형 통로 연구는 압력구배 및 온도구배 흐름으로부터 벽면 상호작용을 조사한다. Gu et al. 2025년 연구는 장관 이원 혼합기체의 비정상 흐름을 정상 선형화 Boltzmann의 응답계수로 다루는 접근을 제시한다. Guo et al. 2026년 연구는 분자 충돌 이력을 고려한 다중 스케일 해법을 연구한다. 공통으로 얻을 교훈은 '국소 상태에 따라 적절한 부품 모형을 선택하고, 전달계수의 근거와 적용 영역을 유지하라'는 것이다. Gu 논문은 확인된 초록 범위를 넘어 실제 계수 표를 전사하지 않았다. Guo 논문의 물리적 시간 스케일은 공장의 이산 틱과 같은 개념이 아니다. 출처: https://doi.org/10.1017/jfm.2021.586 ; https://doi.org/10.1103/89dw-9787 ; https://doi.org/10.1186/s42774-025-00252-1 .

| 계층 | 선택 | 승격 조건(프로젝트 제안) |
|---|---|---|
| L0 | 상수 S_eff, 해석해 | 제한된 압력 구간의 단위·수치 회귀만 |
| L1 | 검증된 긴 원형관의 연속 Knudsen closure + 독립 S_p(p_s) | 기체/기하/압력/열 조건이 등록된 유효영역 내부 |
| L2 | 국소 압력 적분 또는 분할된 관, 기체별 kinetic/실측 table, 다중 저장 체적 | 평균 압력식의 오차가 예산을 넘거나 양단 상태를 한 계수로 대표하기 어려움 |
| L3 | 실제 기하·벽 경계에 대한 kinetic solver, 실측 또는 각각 적합한 연속체 고충실도 해석 | 큰 압력비 및 관성·초크·난류, 가까운 엘보, 테이퍼, 열구배·혼합기체, 표면 상태 등 미검증 |
| unsupported | 범위 밖이며 추가 증거 없음 | 외삽값으로 합격·목표압 도달을 표시하지 않음 |

L1–L3는 서로 반드시 단조 정확해지는 것이 아니다. 입력/기하 오류를 포함하면 더 복잡한 모형이 더 나쁠 수도 있다. 다중 충실도 연구의 경고: Mikkola et al., 2023, https://proceedings.mlr.press/v206/mikkola23a.html . 공통 엔진은 C 뿐 아니라 model_id, validity_domain, source, calibration_id, uncertainty 및 unsupported 사유를 결과로 내보낸다.

### 3.3 고정 제조 틱과 물리적 적분

다음은 우리의 수치 구현 제안이다. 등온, 고정 계수 및 고정 gas load 구간에서 $p_*=p_b+Q_{\rm load}/S_{\rm eff}$이고

$$p_{k+1}=p_*+(p_k-p_*)\exp(-hS_{\rm eff}/V_c).$$

압력에 의존하는 실제 S_eff에서는 단순 상수 지수식의 큰 간격 적용은 근사다. 내부 implicit step 또는 적응 substep을 두고, 노드 수지 형태로

$$n_{k+1}=n_k+h[B f(n_{k+1},u_{k+1})+s-r]$$

를 풀 수 있다. $n$은 mol, $f,s,r$는 mol/s, $u$는 밸브/펌프 입력. 노드 전체에서 내부 엣지 유량은 상쇄되며 외부 공급·제거와의 잔차를 검사한다. 단순히 음수 압력을 0으로 잘라 수치 불안정을 감추지 않는다. 밸브 개폐·입력 변경과 목표압 통과 이벤트는 내부 시간축에서 처리한다. h, h/2, h/4 등의 수렴 검사를 수행하고 각 외부 틱에서 동일한 질량 및 상태복원 계약을 유지한다. 실제 허용 수치 오차는 §7의 오차 예산에서 정한다. 방법론 유추: morgen의 모형·솔버 분리, https://doi.org/10.1186/s13362-021-00109-4 ; 기존 P101의 FMI 및 verification 계획, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P101/webgpt.md .

## 4. (c) 최근 측정 범위와 계수의 이전 한계

이웃 분야 수치를 한 표에 모으되 동일한 물리 계수의 공통 범위라고 해석하지 않는다. 아래 숫자는 각 논문의 장비·조건에서 확인한 값 또는 명시한 단위 환산이다. 최근 직접 검증된 장관 전이 C(p) 계수의 보편 구간, 일반 제조 장치용 압력 의존 pump map 정확도는 not found.

| 자료·위치 | 발표 수치, 단위 | 측정 조건 및 해석 | 적용하지 못하는 것 |
|---|---|---|---|
| Eckel et al. 2022, Metrologia 59(4), abstract 및 apparatus, https://doi.org/10.1088/1681-7575/ac7927 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933426 | 몰유량 약 2×10⁻¹³–10⁻⁸ mol/s; 본문 장치의 제한 conductance 약 50 nL/s=5×10⁻¹¹ m³/s; 장치 자체 outgassing 10⁻¹⁵ mol/s 미만; type-B 표준불확도 0.2% 미만(k=1); 비교 일치 약 0.5%(k=2) | 실온 부근 N₂와 소결 스테인리스 제한부, 가변 체적 약 13 mL 및 약 200 mL 기준 체적, 차압 측정. 논문에 제시된 해당 장치의 값; NIST 개요 페이지에는 다른 conductance 수치도 보이므로 하나의 보편 범위로 합치지 않음. | 공장 펌프다운 유량 전체, 진공계의 일반 정확도 또는 합격 공차 |
| Brancher et al. 2021, JFM 923 A35, abstract, https://doi.org/10.1017/jfm.2021.586 | 압력구배·등온 실험 Kn 0.0016–0.12; 온도구배·일정 압력 실험 Kn 0.05–0.45(무차원, 논문의 정의) | 직사각형 채널, He, Ne, N₂, Ar, Kr; 구동 방식별 accommodation의 평가 | 원형관 D 기준 Kn으로 무단 치환 금지; 실제 coefficient 수치와 신뢰구간: not found |
| Schweizer et al. 2025, Vacuum 238, 114213, abstract/repository, https://doi.org/10.1016/j.vacuum.2025.114213 ; https://publikationen.bibliothek.kit.edu/1000180268 | 최소·최대 반경 약 14 및 215 μm; L/r_min=72.3 | 미세 CT 형상 확인, 테이퍼 통로 양방향 흐름, 정적 체적 기반 계측, slip/hydrodynamic 해석 비교 | geometry uncertainty를 넘는 일반화, 전이·분자 전체 곡선, 수치 coefficient 범위 및 공개 raw table: not found; 데이터는 요청 기반 |
| Stratta et al. 2026, IECR 65(11), 6066–6076, 소형 장비 및 tunnel validation, https://pmc.ncbi.nlm.nih.gov/articles/PMC13022806/ | 소형 장비 증기 생성 약 10–30 g/h=2.78×10⁻⁶–8.33×10⁻⁶ kg/s; Fig. 7의 한 엘보 HP 근사와 CFD 약 2배 차이; Fig. 14의 비교에서 압력 차이 약 1.5 Pa 이내 | 수증기 및 잔류 기체, LN₂ 냉각 응축기, 해당 기하·모델; 1.5 Pa는 장치 비교이지 센서 불확도나 모든 압력의 정확도 아님 | 해당 연구의 연속체 층류 closure를 희박 분자유동 전체나 임의 엘보에 적용 금지 |
| Gu et al. 2025, PRE 112, 045110, https://pubmed.ncbi.nlm.nih.gov/41250482/ | 선형화 kinetic 계수의 실제 수치 범위: not found | 장관 이원 기체, 이론/수치 연구, 확인 범위는 초록 | 독립 실제 펌프다운 정확도: not found |
| Guo et al. 2026, Advances in Aerodynamics 8, 8, https://doi.org/10.1186/s42774-025-00252-1 | 공장 배기에 바로 사용 가능한 C, S_p 및 측정오차: not found | 충돌 이력의 해법 비교, 모델의 다중 스케일 범위 | CAD 전체 장치 실험 검증으로 간주하지 않음 |

2026년 동결건조 사례의 특히 중요한 시사점은 **곡관의 손실을 별도 부품으로 검증한다**는 것이다. 장관 식을 사용한 결과가 특정 엘보에서 CFD와 크게 다를 수 있다는 결과를 임의 가까운 엘보의 일반 correction factor로 사용하지 않는다. 기존 공통 엔진의 단일 원형 엘보·평면 연속 배관 지원과 3D 복합 배관 미해결 항목에는 실제 부품별 기하 계약과 검증범위가 필요하다. 위 논문 Fig. 7: https://pmc.ncbi.nlm.nih.gov/articles/PMC13022806/ .

Leybold의 긴 원형관 공기 20°C에 대한 $D\bar p>0.6$ Pa·m(점성 층류 극한 쪽), $D\bar p<0.01$ Pa·m(분자 극한 쪽) 및 그 사이 전이식 사용 지침은 기존 문서에 제시한 공학 분류다. 다른 가스, 다른 형상, 큰 Re/Ma, 큰 압력비, 열구배에서 같은 절대압 스위치를 쓰지 않는다. 원문: https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf . 최근 MEMS 연구에서 압력구배와 온도구배를 분리한 이유도 여기 연결된다. 해당 논문에서 pressure-driven accommodation을 thermal-driven 값과 동치라고 가정하지 않는다. https://doi.org/10.1017/jfm.2021.586 .

## 5. (d) 이웃 산업의 공개 압력시간 자료 감사

### 5.1 2026년 제약 산업: 검증된 네트워크 조합이지만 pump-down 곡선과는 다름

Stratta, Kadambi, Pasero, Burcat, Braatz, Trout, Slocum, Pisano, 2026, Industrial & Engineering Chemistry Research 65(11), 6066–6076. DOI 및 본문: https://doi.org/10.1021/acs.iecr.5c02756 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13022806/ . SI: https://pubs.acs.org/doi/10.1021/acs.iecr.5c02756?goto=supporting-info .

- 소형 장비: 챔버의 명목 치수 250×125×250 mm. 단순 직육면체로 환산하면 7.8125 L이지만 장착물과 연결체적을 반영한 자유 기체 체적은 not found. ISO100 직관/엘보, 응축기 내부 지름 약 80 mm, 높이 약 325 mm, 액체 질소 냉각 77 K. DS402 펌프. 챔버 출구의 Pirani Agilent Varian PCG-750과 정전용량식 MKS Baratron 626을 이용한다. 가스는 수증기와 잔류 기체. 논문의 experimental setup 부분을 근거로 한다.
- Fig. 9(b): LN₂ 소모와 함께 나타나는 압력의 시간 변화. 순수 배기 초기조건의 단일 gas pump-down 실험은 아니다. Fig. 10: 증기 생성률에 따른 압력. Fig. 14: 연속 터널 위치에 따른 비교. Fig. 7: 곡관 손실 비교. 정확한 압력계 교정서 및 공통 시각 원자료 파일: not found.
- 작은 장비와 큰 장비를 별도로 비교한 구성은 매우 유용하다. 하지만 주로 수증기 운반 및 응축 경계의 실험이고, 기저압을 0에 가깝게 가정한 응축 경계를 일반 펌프 성능 맵으로 복제하지 않는다. 이 자료만으로 우리가 요구하는 viscous–transition–molecular pump-down 독립 합격은 불가.

### 5.2 2023년 발표된 NASA 대형 극저온 저장장치: 배기 시간보다 내부 경계와 준비 이력이 중요

A. M. Swanger, J. E. Fesmire, J. M. Jacobson, J. Butts, D. Cihlar, 25th Joint Cryogenic Engineering Conference/International Cryogenic Materials Conference (2023), NASA 공개 기록 2024. 기록: https://ntrs.nasa.gov/citations/20240000073 ; 원고 https://ntrs.nasa.gov/api/citations/20240000073/downloads/C4Or1C-03_Manuscript_Final.pdf?attachment=true .

원고 §5.1 Fig. 2는 기존 소형 사례의 시간 이력을, §5.2 Fig. 3은 대형 액체수소 저장 구체의 단열 진공 배기 사례를 보여 준다. 약 3,200 m³ 용량의 구체에서 단열 annulus 약 1,642 m³, 배기 포트 약 20.32 cm 및 내부 집합관, 세 위치에서 진공을 관측한다. 건조 질소 및 잔류 공기 등 준비 이력을 구별한다. 그림의 점선으로 나타낸 1,000 mTorr 이상의 값은 비교정 범위라는 표시가 있으므로 그 압력의 계측 정확도를 가정하지 않는다.

| 공개 사례의 시간/압력 표기 | SI 환산 및 해석 |
|---|---|
| 처음 약 449.5 h, 245 mTorr까지 | 약 32.7 Pa |
| 추가 132 h, 70 mTorr | 약 9.33 Pa |
| 추가 24 h, 45 mTorr | 약 6.00 Pa |

환산: 1 mTorr≈0.133322 Pa. 시간은 논문에서 보고한 구간을 옮긴 것이며 보편 속도식에서 산출한 값이 아니다. §5.3은 2022년에 시작한 새 구체의 약 2,980 m³ annulus와 장기간 배기, 펌프 구성 변화, 누설 점검 및 수리 사례를 설명한다. 최종 비교에서는 이력의 변화와 준비 상태를 같이 기록해야 한다. 독립적인 S_p(p_s) 전체, 실제 집합관의 전체 길이·내경·충전 구조, 교정된 모든 센서의 불확도 및 시간-압력 CSV: not found. 공장 빈 용기의 C 계수나 pump speed를 이 장시간 곡선에 맞춰 가져올 수 없다. 자료 위치는 원고 §5 및 Figs. 2–3, 위 NASA URL이다.

### 5.3 역사적 인접 자료 A — 식품 산업의 배기: 공개 표가 있는 고압 측 예

M. T. Holloway, K. B. Pritchard (2017), Poultry Science 96(8), 2528–2539. 원문: https://academic.oup.com/ps/article/96/8/2528/3830238 ; https://doi.org/10.3382/ps/pex066 . 이 자료는 최근 연구가 아니라 기존 P101에 없던 보조 실측자료로 선택했다. 관심 대상은 동물 처치가 아니라 장비의 빈 공간 압력 이력·밸브·배관 모델이다. 생물학적 결과와 공정 파라미터는 우리 연구의 범위에서 제외한다.

공개 논문의 장비 설명, Table 1, Table 2 및 Fig. 2를 확인했다. 산업 챔버의 명목 크기 지름 2.13 m, 길이 5.33 m, 체적 약 20 m³. 배관 HDPE 내경 0.152 m, 여러 90° 및 45° 엘보와 밸브를 포함. 네 연결 경로의 저자 계산 상당 길이는 38.2, 25.9, 21.6, 16.2 m. 각 90° 엘보 4.88 m, 45° 엘보 2.44 m, 밸브 1.07 m의 상당 길이는 논문이 사용한 계산 가정이지 독립 보편 실측계수가 아니다. wet screw pump 명목 20,700 L/min=0.345 m³/s. 공기/습공기 조건(환경 예시 27°C, RH 34%)이며 가스가 건조 N₂와 동일하지 않다.

| 원자료 위치 | 가능한 이용 | 제약 |
|---|---|---|
| Table 1 및 Fig. 2 | 시간-압력 표와 평균 곡선 | 개별 실험 run의 원시 센서 시계열 및 완전 입력 이력: not found |
| Table 2 | 네 경로의 시간-압력 관계, 기하 변화에 대한 비교 | 밸브의 실제 위치 시계열 및 독립 pump map 전체: not found |
| 본문 기기 설명 | Ashcroft 압력 계측의 명시 accuracy 0.25% | full scale/readout 중 무엇을 분모로 한 값인지 명확한 교정 불확도: not found; 논문이 언급하는 통상 편차 약 ±1 Torr, ±1 s도 정식 확장불확도와 다름 |

해당 장비는 주로 연속체/관성 영향의 검증 후보로만 분류한다. 이 자료에서 읽은 압력구간을 희박 분자유동으로 주장하지 않는다. P101의 대기압 측 시작 조건에서 단순한 층류 Knudsen closure가 부적합할 수 있다는 확인, 형상 변화와 입력 이력의 중요성, 밸브의 실제 상태 분리라는 목적으로 유용하다. 위 출처는 해당 물리 장치의 기계적 자료이며 다른 산업의 운전 목적이나 조건을 가져오는 근거가 아니다.

### 5.4 역사적 인접 자료 B — 항공우주 단열재의 배기

C. W. Keller, G. R. Cunnington, A. P. Glassford (1974), NASA CR-134477, §5.1–5.2, Fig. 5-11, Fig. 5-12, Appendix B, https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf . 1974년 자료로 최근 연구와 구별한다.

이 연구는 다층 단열재(MLI)의 내부 공간과 주변 진공 챔버의 압력차를 모델링하고 실측한다. §5.1의 노드형 개념은 배관뿐 아니라 작은 저장 체적과 내부 구조의 배기에 적용할 수 있다는 사례다. 챔버 명목 치수 지름 약 0.762 m, 높이 약 0.559 m. Appendix B의 인쇄 페이지 B-2 첫 사례는 Ar, 540°R(300 K), sample 지름 약 0.6858 m, 높이 약 0.004064 m, 20 shields, 119 layers/in의 조건을 기록한다. 원 단위의 치수를 SI로 환산했다. 게이지 연결 통로의 일부 내경 약 0.00159 m, 길이 약 0.152 m는 해당 압력 계측 라인이며 주 배기관 지름과 혼동하면 안 된다. 주 배기관의 전체 수치 기하와 독립 pump map은 not found.

| 위치 | 데이터 성격 |
|---|---|
| §5.2.2–5.2.3, Fig. 5-11/5-12(인쇄 p.5-38 부근) | 주변 챔버 및 가스별 배기/압력차 곡선, 게이지 전환 등의 장치 설명 |
| Appendix B, B-2부터 | 실측 시간, 챔버압 및 단열재 압력차에 대한 인쇄 데이터. 초기 stripchart와 후반 수동 기록의 시간 간격이 다름 |
| 계측 설명 | 반복 압력 재현성 약 ±1% 언급; 정식 센서 전체 교정 불확도·개별 시간축 동기화 정보는 not found |

빈 챔버에 대한 보고된 지수 적합의 예에서 $p=760\exp(-4.8t_{\rm min})$ Torr 형식은 시간 상수를 초 단위로 환산하면 12.5 s이다(적합 계수 4.8/min=0.08/s). 이 수치는 관측된 전체 장치의 경험적 응답이며 특정 관의 conductance도 독립 펌프 맵도 아니다. MLI 내부의 작은 통로와 기체 저장량이 존재하므로 이를 빈 제조 챔버의 계수로 전이하지 않는다. 공개 표를 사용하는 경우 챔버 측정압을 경계 입력으로 고정하고 단열재 내부 압력차 예측만 비교할 수 있다. 이는 펌프 전체 validation이 아니라 내부 통로의 축약 모형 validation이다.

### 5.5 데이터 선별과 공개성 결론

| 후보 | 실제 p(t) 공개 | 가스/기하 | 불확도·독립 펌프 | 적합한 사용 |
|---|---|---|---|---|
| Stratta 2026, https://doi.org/10.1021/acs.iecr.5c02756 | Fig. 9(b), 10, 14 | 수증기/잔류기체; 직관/엘보/응축기 일부 | 센서 종류 확인; 전체 불확도, raw run, 펌프 맵 not found | 장비 부품 조합·응축/열 경계 |
| Swanger 2023, https://ntrs.nasa.gov/citations/20240000073 | Fig. 2–3 및 시간 수치 | 단열 annulus, 포트와 준비 가스 이력 일부 | 비교정 압력대 명시; 전체 교정·맵 not found | 부하 및 운전 이력, 대형 배기 |
| Holloway & Pritchard 2017, https://doi.org/10.3382/ps/pex066 | Table 1/2, Fig. 2 | 공기 계열, 배관 내경/상당길이 | 계측 accuracy 일부, 독립 맵/개별 원자료 not found | 고압 연속체 측 보조 회귀 |
| Keller et al. 1974, https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf | Fig. 5-12, Appendix B | Ar 등; MLI geometry, 주 배관 상세 부족 | 일부 재현성, 펌프 맵 not found | 다중 체적/압력차 경계 구동 |
| Brancher 2021, https://doi.org/10.1017/jfm.2021.586 ; Schweizer 2025, https://doi.org/10.1016/j.vacuum.2025.114213 | 실제 용기 전체 p(t) 자료는 not found | 채널/테이퍼 형상, 가스 조건 | 공개 raw 수치 불충분 | 엣지 closure 근거 |

공개 곡선은 독립성, 원시 데이터, 센서 범위, 실제 기하, 경계 이력이 서로 다른 자료다. 결과를 이어 붙여 한 장치의 모든 영역 검증이 이루어진 것으로 계산해서는 안 된다. **모든 조건이 충족된 원형 장관 및 실물 펌프의 전이 전후 독립 benchmark: not found.** 기존 P101의 Kunze 2024 공개 직사각형 원자료(https://zenodo.org/records/10010163)는 별도의 H0 후보로 남긴다. 이번 관점에서는 이를 재조사·재분석하지 않았다. NASA 원고와 2026년 동결건조 PDF의 관련 페이지 화면 확인도 시도했으나 일부 서버/캐시 오류로 이미지 확인이 불가능하여 접근 가능한 원문 텍스트·본문의 도표 참조를 사용했다. 원자료 추출, 새 digitization, 모델 실행은 수행하지 않았다.

## 6. 인접 분야의 식별가능성·실험 설계·운전 최적화

### 6.1 시스템생물학: 압력곡선 한 장으로 계수 여러 개를 결정할 수 없는 이유

Wieland, Hauber, Rosenblatt, Tönsing, Timmer (2021), Current Opinion in Systems Biology 25, 60–69, On structural and practical identifiability, https://doi.org/10.1016/j.coisb.2021.03.005 ; 저자 공개본 https://arxiv.org/abs/2102.05100 . 구조적 식별가능성과 유한 잡음 데이터에서의 실용적 식별가능성은 다르며, 국소 Fisher information에만 기대는 방법의 한계를 논한다. Gevertz, Kareva (2024), npj Systems Biology and Applications 10, article 2, https://www.nature.com/articles/s41540-023-00325-1 은 실용적 식별가능성에 기초한 최소 충분 실험 설계를 연구한다.

P101에 대한 다음 반례는 수지식에서 직접 유도한다. 등온·무부하·고정 S_eff이면 $p(t)=p_0\exp[-(S_{\rm eff}/V)t]$이다. p(t)만 측정하면 $k=S_{\rm eff}/V$ (s⁻¹)만 식별된다. V도 미지수이면 V와 속도를 동일 배율로 변화시켜도 곡선은 같다. V를 안다고 해도 상수 C, S_p가

$$\frac1C+\frac1{S_p}=\frac1{S_{\rm eff}}$$

를 만족하는 여러 조합은 동일 응답을 만든다. 따라서 좋은 곡선 적합만으로 C와 S_p가 각각 맞았다고 말할 수 없다. 유효 속도의 상대 민감도는

$$\frac{\partial\ln S_{\rm eff}}{\partial\ln C}=\frac{S_p}{C+S_p},\qquad
\frac{\partial\ln S_{\rm eff}}{\partial\ln S_p}=\frac{C}{C+S_p}.$$

C가 작은 구간은 펌프 자체의 맵 식별에 불리하고 반대로 C가 충분히 큰 구간은 관 계수 추정에 불리하다. 기저압과 일정 가스부하도 최종 plateau에서 서로 혼동될 수 있다. 이는 이 특수 경우의 수학적 결과이며 비선형 전체 모델에서 항상 같은 수치라는 뜻은 아니다.

새 실험 설계는 다음의 독립 측정 순서를 따른다.

1. CAD와 독립 자유체적 시험.
2. 펌프 단독 시험으로 S_p, p_b, backpressure, rpm 맵과 맵 불확도 확보.
3. 관 단독 시험에서 두 압력 및 독립 주입 유량 측정. 같은 기준온도 T에서 $C=RT\dot n/(p_1-p_2)$ [m³/s]; 두 압력이 거의 같을 때 분모 불확도와 차압 교정에 주의한다.
4. 펌프 격리 압력상승에서 $Q_{\rm load}=V\dot p$ [Pa·m³/s], 등온·고정 체적 및 해당 차단 조건이라는 가정하에 별도 추정.
5. 독립 구성 및 입력 이력에서 통합 p_c(t), p_s(t) 검증.

이 순서는 우리 설계안이다. 계측법의 실제 예시는 Eckel et al. 2022, https://doi.org/10.1088/1681-7575/ac7927 ; 펌프 시험 정의는 ISO 21360-1:2020, https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; 식별 방법론은 Wieland et al. 2021, 위 DOI다.

### 6.2 통계: 표준오차 하나가 아니라 정보량과 profile을 본다

$\theta$를 계수 벡터, $y$를 관측 압력 및 유량, $F_\theta(u)$를 입력 이력 u에서 예측한 관측 벡터라고 하자. 교정 및 시간 상관을 포함한 오차 공분산 $\Sigma$를 확보했고 Gaussian 근사를 정당화했다면, 상수항을 제외한 목적함수를

$$\ell(\theta)=\tfrac12(y-F_\theta)^T\Sigma^{-1}(y-F_\theta)$$

로 둘 수 있다(고정 공분산 가정). 혼합 관측량은 각자의 단위를 가진 $\Sigma$로 표준화한다. profile은 $\ell_p(a)=\min_{\theta:\theta_j=a}\ell(\theta)$이다. 평평하거나 한쪽으로 열린 profile을 보이는 계수는 더 많은 독립 계측이 필요하거나 관측 가능한 조합으로 축약한다. 실제 신뢰구간은 잡음분포·실험 독립성·경계 제약에 맞춰 정한다. 우리 장치에 적합한 통계 분포/수치 임계값: not found. 근거: Wieland et al. 2021, https://doi.org/10.1016/j.coisb.2021.03.005 .

설계 변수 e(관의 길이/직경 조합, 압력대, 센서 위치, 밸브 자극 등)를 선택할 때, 사전 스케일링된 $\theta$에서 국소 민감도 행렬 $J_e=\partial F/\partial\theta$를 구해 $I_e=J_e^T\Sigma_e^{-1}J_e$를 비교할 수 있다. 예를 들어 양정치 prior information $I_0$을 정한 뒤 $\log\det(I_0+I_e)$를 크게 하는 실험을 후보로 삼는다. 단위에 따라 수치가 바뀌지 않도록 스케일을 고정하며 local linearization 기준은 전역 식별을 보증하지 않는다. Profile로 후속 확인한다. Gevertz & Kareva 2024의 실험 설계 및 Wieland 2021의 경고를 적용한 자체 제안: https://www.nature.com/articles/s41540-023-00325-1 ; https://doi.org/10.1016/j.coisb.2021.03.005 .

### 6.3 제어: 동결건조의 모델 예측 제어에서 가져올 것

Chia, Poulin, Bouchard, Lapointe-Garant, Van Meervenne, Taveirne (2023), Chemical Engineering Research and Design 193, 281–293, https://doi.org/10.1016/j.cherd.2023.03.033 . Pilot 동결건조 장비에서 476 vials 및 네 차례의 run, 위치를 대표하는 모델/계측을 사용해 모델 예측 제어를 평가한 연구다. 보고된 cycle 단축은 오프라인 방식 약 16%, 인라인 방식 약 13%이다. 해당 장비·비교 조건의 결과이며 P101의 배기 시간 개선치도 품질 전반의 보증도 아니다.

우리에게 전이되는 것은 관측으로 상태를 업데이트하고, 앞으로의 입력 후보를 제약 아래 비교한 후 새 관측이 들어오면 재계획하는 구조다. 펌프 회전수 또는 밸브 개도의 후보 $u(t)$에 대해 다음 비용함수를 **프로젝트 설계안**으로 사용할 수 있다.

$$\min_u J=c_t t_*+c_E\int_0^{t_*}P_{\rm el}(t)\,dt+c_f\Pr(\text{target miss}),$$

$$\Pr[p_c(t_d)\le p_{\rm target}]\ge1-\alpha,\quad u(t)\in\mathcal U_{\rm validated}.$$

$t_*,t_d$는 목표압 도달시간과 마감(s), $P_{\rm el}$은 실제 전력(W), $c_t$는 비용/s, $c_E$는 비용/J, $c_f$는 실패에 할당한 비용, $\alpha$는 미달 허용 위험(무차원), $\mathcal U_{\rm validated}$는 검증된 장치 운전범위. 목표 미도달 때는 관측기간 내 검열과 미달 비용을 별도 정의하고 t_*에 임의값을 채우지 않는다. 현재 실제 비용·위험 한계·전력맵: not found. 펌프 보호, 허용 배압, 제조사 회전수 제한을 실제 장치의 제약으로 쓴다. 이 최적화는 실험 합격의 대체물이 아니며 open-loop held-out 검증과 online feedback 성능을 각각 보고한다.

### 6.4 ML: 보존 관계 안에서만 잔차를 보정

Krishnapriyan, Gholami, Zhe, Kirby, Mahoney (2021), Characterizing Possible Failure Modes in Physics-Informed Neural Networks, NeurIPS 34, https://proceedings.neurips.cc/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html . 특정 PDE 및 학습 조건에서 PINN이 실패하는 사례를 제시한다. 이것은 모든 PINN이 실패한다는 결론도 진공 pump-down 실측 결과도 아니다. 따라서 단일 p(t) 블랙박스를 기본 물리 모델로 교체하지 않는다.

대안은 알려진 극한과 양의 conductance를 보존하는 잔차 모델이다. 예를 들어

$$C_\theta(x)=C_0(x)\exp[w(x)r_\theta(x)],\qquad x=(Kn,Re,Ma,p_s/p_c,T,G,g).$$

여기서 $C_0$는 기존 물리 closure(m³/s), $r_\theta$와 $w$는 무차원 함수, x는 국소 상태와 기하/기체의 벡터다. w는 독립 검증된 극한에서 0이 되도록 설계하고, x가 검증 범위를 벗어나면 모델 출력에 unsupported 표시를 한다. 동일 온도 압력 구동에서 $Q=C_\theta(p_1-p_2)$는 압력차와 같은 방향이다. 열구배 구동에서는 이 단순 방향 성질을 강제할 수 없으므로 별도 closure가 필요하다. 단조성·열역학 조건·불확도는 별도 검증한다. 잔차 모델 계수 및 정확도: not found(아직 학습하지 않은 제안). 인접 근거는 Brancher et al.의 압력/열 구동 분리, https://doi.org/10.1017/jfm.2021.586 및 PINN의 실패 연구, 위 NeurIPS URL이다.

### 6.5 OR/경제적 실험 배분: 모든 CAD 형상에 DSMC를 돌릴 필요는 없다

Mikkola, Martinelli, Filstroff, Kaski (2023), AISTATS, PMLR 206, 7425–7454, https://proceedings.mlr.press/v206/mikkola23a.html : 저충실도 평가가 실제 고충실도 목표와 충분히 연관되지 않는 상황을 고려한 robust multi-fidelity Bayesian optimization. Fan et al. (2024), UAI, PMLR 244, 1271–1293, https://proceedings.mlr.press/v244/fan24a.html : 입력에 따라 fidelity 차이가 달라지는 문제를 모델링하는 다중 충실도 연구.

전이할 방법은 다음과 같다. 실험 또는 고충실도 계산 후보 a에 대해 다음과 같은 의사결정 지표를 사전 정의한다.

$$a^*=\arg\max_a \frac{\mathbb E[\mathcal L_{\rm before}-\mathcal L_{\rm after}\mid a]}{c(a)},$$

$\mathcal L$은 공정의 예측/판정 오차로 인한 의사결정 손실(비용 단위), $c(a)>0$은 같은 비용 단위의 실험 또는 계산 비용. 이는 직접 인용한 특정 논문의 획득함수가 아니라 경제적 실험 선택 원리를 구현한 제안이다. 점성·분자 극한의 신뢰도가 높고 전이 영역에서 모델간 차이가 크면 해당 영역이 우선 후보가 될 수 있으나 최종 선택은 실제 손실과 정보 가치에 의존한다. Kn, 압력비, 기하별 저충실도 편향과 상관을 확인한다. 장치의 실험비용, CFD/kinetic 실행 비용, 예측 손실: not found. 논문 성능 수치를 우리 비용 절감으로 환산하지 않는다.

## 7. (e) 사전등록 held-out 검증 — 이웃 분야 관점의 신규 P101-H2

### 7.1 검증의 목적과 분할

기존 일반 조사 H1의 긴 직관 정상 배기 계획은 유지한다. H2는 *관 형상 변경과 시간에 따라 바뀌는 경계를 주었을 때 계수 재보정 없이 예측할 수 있는가*를 평가한다. 시스템생물학식 식별가능성, 제어에서의 입력 이력, 계측의 독립성, 의료기기 모델 신뢰도의 context of use를 반영한다. FDA 2023 guidance §V–VI의 위험 기반 접근은 의료기기 제출 문맥이며 우리 제조 시뮬레이터에 법적 요구사항으로 적용되지 않는다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1016/j.coisb.2021.03.005 ; https://www.nature.com/articles/s41540-023-00325-1 .

| 항목 | 제안한 H2(아직 실시하지 않음) |
|---|---|
| 의도된 사용 | 밸브를 열고 닫는 입력 이력에서 목표압 통과 시각 및 압력곡선을 예측; 설정 후보의 검토 |
| gas/초기 | 건조 공기, 명목 293.15 K, 명목 p_c(0)=1000 Pa; 실제 가스 조성·초기 양단압·온도 기록 |
| 체적/관 | V_c=0.010 m³ 명목, 변경 직관 D=0.006 m, L=0.30 m 명목, L/D=50. 실제 내경·길이·체적을 독립 계측 |
| 펌프 | H1과 같은 nominal 1 L/s급 장치를 후보로 하되 실제 S_p(p_s), p_b, rpm, 배압, 보호조건은 독립 측정. 필요한 목표압 및 허용 작동범위를 확인한 뒤 장치 선정 |
| 보류할 데이터 | H2의 전체 압력 이력, 반복 run 전체, 목표통과 시간, 실제 센서 관측값. 초기조건 및 입력 명령/실제 입력 이력은 모델 입력용으로 구분 |
| 입력 이력 | t=0 s 밸브 개방, 30–35 s와 120–125 s 격리, 그 외 개방, 펌프의 허용 일정 구동 상태, 외부 공급 닫힘. 시각은 후보 설계값으로 실험 전에 안전성·설비 적합성 확인 후 고정. 결과를 본 뒤 바꾸지 않음 |
| 기간/목표 | 고정 1200 s의 관측 계획, 예시 chamber 목표압 100, 10, 1, 0.5 Pa. 실제 공정 기준은 소유자 승인 필요. 미도달은 미도달로 기록 |
| 독립 계측 | p_c,p_s,p_back,T_g,T_w, 실제 밸브 위치,rpm, 교정 및 샘플링 시각. 별도 펌프 맵, 누설/방출, 관 계수와 체적 시험 |
| 반복 및 분할 | 독립 준비의 반복 run 수는 사전 표본계획으로 확정(초기 계획 3회 이상이지 검정력 보증 아님). 개별 시계열의 임의 포인트 분할 금지 |
| 금지 | H2 관 전체 p(t)를 보고 직경, 펌프 맵, 센서 지연 또는 C 보정계수 튜닝; 목표압 도달이 불가능한 run을 조용히 제거 |

D·p 경계의 설계값 확인: D=0.006 m이면 Leybold 공기 장관의 $D\bar p=0.6,0.01$ Pa·m에 해당하는 평균압은 100 Pa 및 약 1.67 Pa이다. 이는 챔버 압력이 아니라 관 양단 평균압이다. H2가 실제로 영역을 횡단하는지는 양단압을 기반으로 사후 점검하되, 실패한 조건을 성공으로 재분류하지 않는다. 본 설계값은 실제 측정 데이터가 아니며, 펌프 적합성·최종 기저압 및 실험 장치의 안전 검토 결과: not found. H2 실험 결과 및 합격: not found.

별도 공개 검증 P101-AUX-M은 Keller 등의 Appendix B에서 한 run의 전체 단열재 압력차를 보류하고 다른 실험에서 부품 특성을 확정한 뒤, 실제 Ar 및 입력 챔버압, 온도, sample geometry를 공급해 단열재 내부 압력차 [Pa]를 예측하는 계획이다. 첫 사례의 위치는 Appendix B 인쇄 B-2이며 실제 기록은 공개되어 있으므로 신규 블라인드 실험과 동일시할 수 없다. 데이터 관리자가 해당 run을 파일 단위로 동결하고 미열람 시계열을 보류하는 역할을 맡는 방식이다. 적합한 내부 유동 closure와 전체 불확도 없이는 실행하지 않는다. https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf . 이 계획은 H2의 펌프와 원형관 합격 판정에 합치지 않는다.

### 7.2 지표와 분모, 영역별 오류

관측 $y_{j,k}$와 예측 $\hat y_{j,k}$는 동일한 시각에서의 절대압(Pa), j는 용기/흡입측 구분, k는 사전 유효성 필터를 통과한 시각이다. $N_{j,r}$는 해당 노드와 유동영역 r의 관측점 수. 압력 차이가 큰 구간이 지표를 독점하지 않도록 실제 양단압/Kn을 이용한 영역별 보고를 추가한다.

$$e_{j,k}=\hat y_{j,k}-y_{j,k}\quad[\mathrm{Pa}],$$

$$E_{j,r}^{\rm RMSE}=\sqrt{\frac1{N_{j,r}}\sum_{k\in r}e_{j,k}^2}\quad[\mathrm{Pa}],$$

$$E_{j,r}^{\log}=\sqrt{\frac1{N_{j,r}}\sum_{k\in r}\left[\log_{10}\frac{\hat y_{j,k}}{y_{j,k}}\right]^2}\quad[\mathrm{decade}].$$

압력이 양수이며 유효한 교정범위 안에 있을 때 로그 지표를 계산한다. $N_{j,r}=0$이면 해당 영역 점수는 not found/시험조건 미충족이지 0이 아니다.

$$e_t(p_*)=\hat t_*(p_*)-t_*(p_*)\quad[\mathrm{s}],\qquad E_t^{\%}=100e_t/t_*\quad[\%].$$

$t_*$는 사전 고정한 목표압의 최초 하향 통과 시각이며, 잡음 때문에 필요한 유지시간을 결과 보기 전 정의한다. $t_*>0$이고 실제로 통과한 경우만 상대시간 오차가 정의된다. 미도달, 센서 포화, 펌프 보호 정지, 입력 불일치, 사전 규칙에 해당하는 센서 이상을 별도 분류한다. 용기 압력만 아니라 흡입측 압력을 동시에 평가하고, 차단 구간에 대해 증가 압력과 보존잔차를 별도로 표시한다. 반복 run 단위 불확도와 한 run 내의 다수 상관 시료를 혼동하지 않는다. 위 지표는 기존 P101의 지표를 두 노드/전이/입력 이벤트로 확장한 프로젝트 정의다. 기존 기준: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P101/webgpt.md .

### 7.3 실제 허용오차는 실측 보기 전 결정한다

계측학의 conformity assessment JCGM 106:2012(제목: The role of measurement uncertainty in conformity assessment), 특히 §9의 acceptance limits/guard bands, https://www.bipm.org/en/doi/10.59161/JCGM106-2012 와 FDA의 context of use 및 model risk 접근 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions 에서 절차를 빌린다. 이 문헌들은 우리 장치용 구체 공차를 제공하지 않는다.

공정 소유자는 실제 사용의 다음 오차 예산을 동결해야 한다.

- 압력 허용오차 $\tau_p(p)$ [Pa] 또는 $\tau_{\log}$ [decade]: 센서 불확도 자체가 아닌 공정 시작 압력 조건 및 허용 위험에서 배분.
- 시간 허용오차 $\tau_t(p_*)$ [s]: 공장 일정에서 허용되는 cycle-time 예측 오차로 배분. 안전상 목표압 조기 통과 예측이 위험하다면 비대칭 공차 설정.
- 수치 오차 예산: time-step refinement, solver convergence 및 보존잔차로 따로 제한.
- 모델 입력 불확도: V, D, L, μ, T, S(p), 계측 및 밸브 응답의 독립 시험과 상관 구조에서 산출. 실제 공차 수치 및 동시 coverage 목표: not found.

입력 벡터 $\theta$의 공분산 $\Sigma_\theta$와 예측 민감도 $J$를 이용한 선형 근사에서

$$u_{\rm inp}^2=J\Sigma_\theta J^T,$$

독립 성분이라는 가정을 확인한 경우만

$$u_{\rm val}^2=u_{\rm inp}^2+u_{\rm meas}^2+u_{\rm num}^2.$$

공분산이 있으면 교차항을 더한다. 큰 비선형/영역 변경에서는 사전 등록한 샘플링 기반 전파를 적용한다. 수치 오차와 모델 형태의 systematic discrepancy를 임의로 크게 잡은 불확도에 넣어 합격을 유도하지 않는다. 계측 및 입력 불확도에 대비해 공정 허용오차가 너무 작으면 실험 자체를 개선하거나 용도를 좁힌다.

사전 정의한 관측량의 오차 e와 같은 단위의 확장불확도 U에 대해, 우리 프로젝트의 보수적 규칙 예시는

$$\begin{cases}
|e|+U\le \tau & \text{pass}\\
|e|-U>\tau & \text{fail}\\
\text{otherwise} & \text{indeterminate}
\end{cases}$$

이다. JCGM 106의 위험·guard band 개념을 응용한 자체 규칙이며, 그 표준이 위 식을 모든 시뮬레이터에 강제한다는 뜻이 아니다. 통계 가정, coverage, 여러 목표/시각에서의 동시 판정, 반복 및 독립성을 동결한다. 허용오차 및 불확도보다 관측 차이가 크다는 이유로 공차를 넓혀 사후 재판정하지 않는다.

### 7.4 실행 전 동결할 아티팩트와 재현 계약

| 산출물 | 내용 |
|---|---|
| intended_use.yaml | 허용 pressure/rpm/gas/geometry 범위, 의사결정, 위험, 제외되는 사용 |
| geometry.json | CAD hash, 자유체적, 관 내경/길이/방향, 연결포트, 계측 출처 및 단위 |
| component_maps | 독립 pump map, line map, gas load, sensor calibration; 출처와 계측 공분산 |
| split_manifest | calibration run, 공개 보조자료, H1, H2, 각 파일 해시 및 개봉 권한 |
| input_history | 실제 밸브·펌프·온도·초기 상태 이력; 출력 데이터와 분리 |
| judge_contract | 지표/분모/미도달 처리/허용오차/coverage/실험 중단 규칙 |
| replay_state | 모든 보존 상태, 센서 동특성 상태, 이벤트 큐, FMI 및 외부 컨트롤러 상태, 계수 버전 |
| sealed_predictions | 고정 버전의 예측 p_c(t), p_s(t), 도달시간, 각 유동영역, 보존·수렴 결과 |

FMI capability에 따른 상태저장 요구 자체는 기존 P101에서 이미 조사했다. https://fmi-standard.org/docs/3.0.2/ . 위 파일명 및 분리는 신규 권고이지 실제 저장소에 존재하는 파일의 단정이 아니다. 이번 작업에서 이러한 파일을 만들거나 코드를 바꾸지는 않는다.

## 8. 실무 적용 우선순위와 조사 한계

권장 순서는 ① 기존 Knudsen kernel 유지 및 독립 계측 계약 ② 체적/펌프/관/부하의 계수 식별 및 압력계 관측 모델 ③ 영역별로 시험 가능한 closure metadata ④ H1 정상 배기 및 새 H2 시간변화·기하 변경의 독립 결과 ⑤ 필요 시 kinetic table 또는 고충실도 표 기반 보정 ⑥ 검증된 용도에서만 feedback/최적화 및 ML이다. 어떤 단계에서도 ML이나 고충실도 계산이 원자료 없는 독립 실험의 대체 증거가 되지 않는다. 이 순서는 조사자가 정한 설계 제안이다.

자료 접근 한계: 기존 P101의 Grigorov 2025 상세 자료 미확보 문제를 이번 인접 분야 조사에서 해결했다고 주장하지 않는다. Brancher 및 Schweizer의 일부 수치 계수와 Gu의 전체 논문 세부는 접근 가능한 초록·기관 기록 이상을 확인하지 못했다. NIST 원문의 Eq.(1) 페이지 이미지 확인은 수행했으나 일부 다른 PDF 페이지 이미지 확인은 실패했고 원문 텍스트와 그림 위치를 확인했다. 독립 교정서, 완전한 신규 전이 원형관 raw dataset, 실제 장치 실험 입력 및 결과, 수치 허용오차, 모델별 RMSE, 실험/계산 경제 비용: not found. 실제 코드와 데이터로 계산한 독립 결과가 없으며 이 보고서로 성숙도 점수 상승을 판정하지 않는다.

별도의 지시 없이 장관 등온 건조 공기를 초기 범위로 유지한 결정, H2의 직관 치수·밸브 이벤트·목표압·기간, 통계적 설계와 guard-band, 공개 보조자료의 사용 목적, 계층별 fidelity 선택은 조사자의 가정/설계안이다. 장치 소유자가 실험 안전성, 실제 계측 가능성, 공정 허용오차를 승인해야 한다. 구체 수치가 문헌 또는 사용자에게서 확인되지 않은 경우에는 계수 추정치를 대신 채우지 않았다.

### 최종 대응표 — 이 관점이 우리 P101을 바꾸는 것

| 우리 경우의 권고 | 근거 출처 URL |
|---|---|
| 부품별 손실 closure, CAD 경계/방향, 압력·유량·저장 상태 분리 | https://doi.org/10.1021/acs.iecr.5c02756 ; https://doi.org/10.1186/s13362-021-00109-4 ; https://doi.org/10.1016/j.vacuum.2025.114213 |
| 긴 원형관 연속식 유지, 열구배·혼합·가변 형상은 별도 국소 closure/고충실도 표 | https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; https://doi.org/10.1017/jfm.2021.586 ; https://doi.org/10.1103/89dw-9787 ; https://doi.org/10.1186/s42774-025-00252-1 |
| 관, 펌프, 자유체적, 가스부하, 센서 계수를 독립 계측하고 profile로 식별가능성 평가 | https://doi.org/10.1088/1681-7575/ac7927 ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; https://doi.org/10.1016/j.coisb.2021.03.005 ; https://www.nature.com/articles/s41540-023-00325-1 |
| 항공우주·제약·식품 기계의 공개 데이터를 각각 제한된 목적의 보조 검증으로 분리 | https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf ; https://ntrs.nasa.gov/citations/20240000073 ; https://doi.org/10.3382/ps/pex066 ; https://doi.org/10.1021/acs.iecr.5c02756 |
| H2에서 관 변경/시간변화 이력을 보류하고, 사전 용도·허용오차·불확도에 따라 판정 | https://www.nature.com/articles/s41540-023-00325-1 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 제어 피드백과 독립 예측 정확도를 별도 평가하고, 검증된 범위에서 setpoint 최적화 | https://doi.org/10.1016/j.cherd.2023.03.033 ; https://doi.org/10.1016/j.coisb.2021.03.005 |
| ML은 보존형 closure의 제한된 잔차에, 다중 충실도는 가치 높은 실험 선택에 사용 | https://proceedings.neurips.cc/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html ; https://proceedings.mlr.press/v206/mikkola23a.html ; https://proceedings.mlr.press/v244/fan24a.html |
