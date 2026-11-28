---
id: X032-webgpt-practice
question_id: X032
domain: simulation-evaluation
source: webgpt-practice
title: 희귀 연쇄 정지의 확률 추정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #9 — 평균 비용이 좋아도 드물게 발생하는 대규모 정지 위험을 놓치지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X032 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 유한기간 연쇄 품절 확률의 실무적 인증: 공급망 비상계획에서 동적 신뢰성 해석까지

조사일: 2026-11-28. 일반 채팅에서 직접 웹 검색, 공개 원문 및 제품 문서 검토. Deep Research 미사용.

## 0. 결론 및 조사 범위

**연쇄 품절을 찾아내는 시험, 운용 확률을 추정하는 시험, 정책을 승인하는 시험을 세 가지 다른 시험으로 관리해야 한다.** 자동차 품질 및 물류 지침은 비상계획, 장애 원인, 공급 중단의 영향, 시험 및 검토 기록을 강조한다. Ford의 실제 공급망 적용은 복구시간(TTR)과 생존시간(TTS)을 통해 취약성을 먼저 파악한다. 이런 점수나 강제 장애 시험의 적중률은 곧바로 실제 발생 확률이 아니다. 근거: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; https://doi.org/10.1287/inte.2015.0804 .

본 관점의 권고는 (1) 모집단·지평·사건·입력 공동분포 고정, (2) TTR/TTS와 BOM 커버리지를 이용한 탐색, (3) 경로 확률비 및 분기 상태의 정확성 검증, (4) 공개 벤치마크 및 정확 소형망 시험, (5) 보류 대형판과 실제 배치 자료의 별도 검증이다. 상용 도구의 수렴 진단 및 벤더의 속도 개선 주장을 확률 인증으로 치환하지 않는다. 관련 실무 근거: https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/opti_ug/opti_ug_reliability_analysis.html ; https://snl-dakota.github.io/docs/7.0.0/users/usingdakota/reference/method-importance_sampling.html ; https://standards.nasa.gov/node/263 .

이번 자체 구성 소형 공급망 실험에서 정확 확률은 0.00031008953125였다. 공통 복구환경을 보존한 IS의 이론 분산비는 50.27, 단순 분할은 2.83이었다. 후자는 분산을 줄였지만 명목 95% 구간이 1,000회 독립 실험에서 88.1%만 참값을 포함하여 해당 추정·구간·예산 조합을 거부한다. 실제 공장 데이터가 아닌 §7 자체 계산·실험이다.

### 0.1 선행 조사 및 전제

GitHub master의 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md (blob SHA 37dd1043b456440e0ea57a067c62a71953b82429)를 읽었다. 기존 보고서의 Glasserman/Liu 생산재고 연구, Glasserman/Wang 반례, 이산 AMS 분할 이론, 기존 4단계 망 500회 반복 결과는 재수록하지 않는다. 여기서는 IATF, MMOG/LE, Ford, SAP, Ansys, Dakota, OpenTURNS/otbenchmark, INL, PNNL, NASA, Siemens 및 공개 구현 검증을 중심으로 조사한다. 필수 계산 정의는 독립적으로 이해할 수 있을 만큼 포함한다.

증거 분류: [규범] 해당 표준의 명시적 요구(적용 대상 한정); [확립] 명시 조건에서의 수학적 결과; [관행] 실제 사례나 도구에 나타난 방법(업계 전체 보급률을 의미하지 않음); [쟁점] 적용·보증의 공백; [권고] 프로젝트 설계안; [자체 계산/실험] 가상 입력의 계산·실행. not found는 이번 검색에서 해당 증거 또는 원문을 확인하지 못했음을 뜻한다.

내부 자료 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL not found)는 EU-LEIPZIG를 24,780틱, 30초/틱=743,400초=8.6041667일, 공급업체·부품공장·조립공장·허브·트럭망 및 BOM 전품목 충족 조건으로 설명한다. 상태 복원·분기 기능도 보고되어 있으나 엔진 검증 결과는 아니다. 기존 보고서에도 같은 배경이 있다(위 GitHub URL). 실제 OEM별 장애율, 복구 공동분포, 초기상태 분포, 보드별 배치 비중 및 연쇄 품절 확률은 not found. 비용 장부의 종료 미결 작지 문제는 별개의 내부 이슈이며, 여기서는 물리 사건으로 연쇄를 정의한다.

| 지정 시드 | 검증 결과 |
|---|---|
| Yuan-Lu Bai, Zhi-Yuan Huang, Henry Lam, Ding Zhao (2025), Black-Box Rare-Event Simulation for Safety Testing of AI Agents: An Overview, Journal of the Operations Research Society of China 13(3), 750–774 | 출판사 초록·서지 확인. 블랙박스 평가와 과소평가 문제. 전문 직접 확인 not found. https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 ; https://doi.org/10.1007/s40305-025-00585-0 |
| James L. Beck, Konstantin M. Zuev (2015 저자 공개판), Rare-Event Simulation, Handbook of Uncertainty Quantification, Springer | 저자 PDF 확인. 10^-3 이하 희귀 확률 예시, 최초 도달, MC/IS/분할. 산업 규정은 아님. https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf |

공개 표준 목록·개정 해석·벤더 문서·산업 사례를 우선했다. 일부 PDF 이미지 확인이 도구 오류로 실패하여 공개 텍스트를 사용했다. 유료 표준의 비공개 전문을 읽었다고 주장하지 않는다.

## 1. 산업 표준 및 현장 실무

### 1.1 적용 범위와 한계

| 기관, 문서, 연도 | 실제 확인한 내용 | TAKT에 가져올 것 / 가져오지 않을 것 | 출처 |
|---|---|---|---|
| IATF 16949:2016 SI 3, 6.1.2.3, 2021 개정·2022 공개 모음 | [규범] 필수 설비, 외부 제공품·서비스, 자연재해, 유틸리티, 사이버, 인력 및 인프라 장애 등의 비상계획, 고객 통지, 주기적 효과 시험(해당시 시뮬레이션 등), 최소 연례 검토 | 원인 분류, 시험 및 검토 기록, 공급 영향·복구. 희귀 확률 임계나 ESS 규정은 not found | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf |
| AIAG/Odette MMOG/LE v6, 2023-03 비교 자료, 6.9.1 | [산업 지침] 공급망 위험 과정에서 발생가능성·심각도·탐지, 운송·포장·설비·IT·인력 문제와 비상계획 고려 | 위험 분류와 대응을 시뮬레이션에 연결. F3 등 평가 중요도는 실제 발생 확률이 아님 | https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
| ISO 22301:2019, Business continuity management systems — Requirements | [규범 범위] 사업연속성 관리체계 | 중단·복구·운영 지속성의 계약. 유료 전문 세부 조항 not found | https://www.iso.org/standard/75106.html |
| IEC 31010:2019, Risk management — Risk assessment techniques | [지침 범위] 위험평가 기법 선택·적용 | 추정 목적·방법·검증 근거 명시. 유료 전문 조항 및 희귀 추정기 수치 요구사항 not found | https://www.iso.org/standard/72140.html |
| NASA-STD-7009B (2024-03-05), Standard for Models and Simulations | [타 산업 규범] 의도된 사용과 수용 기준, 모델 신뢰성 증거의 관리, Appendix E 독립 검토·재현 수준 | 수용 기준 사전 선언, 도구와 특정 적용 결과의 증거 구별, 독립 검토. 자동차 법규 아님 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf |
| NASA-HDBK-7009B (2026-02-03) | 모델·시뮬레이션 표준의 실무 적용 핸드북 | 의도된 사용과 검증 문서화 참조. 구체 허용수치 직접 확인 not found | https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 |
| U.S. NRC, Drouin 등 (2017), NUREG-1855 Rev.1, Guidance on the Treatment of Uncertainties Associated with PRAs in Risk-Informed Decision Making | [타 산업 규제 지침 범위] 확률론적 위험평가의 불확실성을 의사결정에 반영. 공개 서지·초록 범위 확인 | 표본오차와 입력/모형 불확실성 분리. 전문 세부 조항 not found | https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/guidance-on-the-treatment-of-uncertainties-associated-with-pras-in-risk-informed-decision-making-nu/r1 |

[쟁점] SEMI·VDA·VDI·ASTM·SAE 등을 포함한 제조업 전반에 적용되는 유한기간 연쇄 품절의 희귀 임계, IS 샘플수, 분할 레벨수, ESS 최소치, 허용 coverage를 규정하는 공개 근거는 not found. IATF 및 MMOG/LE는 사건·대응의 직접 산업 근거이지 확률 추정기 표준은 아니다. NASA와 NRC는 인접 산업 참조다.

### 1.2 Ford: 영향과 복구를 먼저 분석

David Simchi-Levi, William Schmidt, Yehua Wei, Peter Yun Zhang, Keith Combs, Yao Ge, Oleg Gusikhin, Michael Sanders, Don Zhang (2015), Identifying Risks and Mitigating Disruptions in the Automotive Supply Chain, Interfaces 45(5), 375–390. [관행] Ford의 산업 연구는 처음부터 장애 확률을 정확하게 아는 것을 요구하기보다 공급 중단의 영향과 복구기간을 분석하여 대응 우선순위를 파악한다. https://doi.org/10.1287/inte.2015.0804 ; https://www.informs.org/Resource-Center/Video-Library/Wagner-Competition-Videos/2014-Wagner-Competition-Videos/2014-Wagner-Prize-Winner-Ford-Motor-Company-MIT-Johnson-Graduate-School-of-Management-Duke-U . 저자의 2015-06-09 실무 설명: https://www.conference-board.org/research/human-capital-briefs/blg-00-1-3746 .

TTR(Time to Recover)은 장애에서 공급 능력을 회복하는 시간, TTS(Time to Survive)는 해당 중단에도 목표 성과 손실 없이 견딜 수 있는 최대 시간이다. 공급업체의 복구 예상치가 낙관적일 수 있다는 점도 실무 설명에서 다룬다. https://www.conference-board.org/research/human-capital-briefs/blg-00-1-3746 .

[권고] Ford 개념을 가속 안내 점수로 변형한다.

$$
s_i(t)=\widehat{\mathrm{TTR}}_i(t)-\widehat{\mathrm{TTS}}_i(t).
$$

$i$는 공급 노드 또는 공장-부품 조합, $t$는 현재 틱, 두 시간의 단위는 분 또는 틱으로 일치시킨다. 양수는 취약성 신호이지 발생 확률이 아니다. 대체 공급, 긴급수송, 수요 변동, BOM, 공통 환경 및 남은 지평을 추가 고려한다. 이 식은 Ford의 실제 제품 점수를 복제한 것이 아니라 자체 권고이다.

### 1.3 SAP: 서비스 지표와 사건 확률의 분모 차이

[관행] SAP Integrated Business Planning은 재고 비용, 서비스 목표, 다단계 수요·리드타임의 변동 및 의존성을 고려한다. 공식 학습 자료는 fill rate(정시에 충족된 수량 비율)와 OTIF(전체 주문의 정시 충족)를 구별한다. https://learning.sap.com/courses/discovering-sap-ibp-for-inventory-planning-and-optimization/understanding-inventory-optimization_b755de43-d967-4f8b-851d-1c902111e19c ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/cdbbdf46dc8d4212b97d0255f0af93a9.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/8fce80549f42054ee10000000a423f68.html . 실제 SAP 알고리즘 전체와 연쇄 품절 coverage 보증은 not found. 공개 FAQ: https://help.sap.com/docs/SUPPORT_CONTENT/scm/3354621703.html .

예컨대 목표 fill rate 99%라는 설정이 있어도 기간 내 연쇄 품절 확률이 1%라는 뜻은 아니다. 다음은 구별을 위한 자체 정의이다.

| 지표 | 정의 | 분모/단위 |
|---|---|---|
| 수량 충족률 | $\sum_o q_o^{ontime}/\sum_o q_o$ | 기간 내 납기 대상 수량 |
| 주문 OTIF | $\sum_o I(C_o\le d_o,\ q_o^{fulfilled}=q_o)/N_{due}$ | 기간 내 납기 대상 주문 수, 미결 포함 |
| TTR-TTS | $\widehat{\rm TTR}-\widehat{\rm TTS}$ | 분/틱 |
| 조건부 위험 | $P(A_T\mid H=h)$ | 특정 장애 조건의 전체 독립 경로 |
| 운용 위험 | $P_{\rm deploy}(A_T)$ | 운용 모집단의 전체 독립 경로 |
| 가속 적중률 | $Q(A_T)$ | 변경 분포의 전체 경로 |

$q_o$는 주문 수량, $C_o,d_o$는 완료/납기 시점, $N_{due}$는 납기 대상 주문 개수, $I$는 지시함수, $H$는 원인/환경, $Q$는 제안 법칙. 내부 OTIF는 기간 내 마감 작지 중 마감 이전 종료 비율이라고 보고되어 있으므로 세부 부분 충족은 엔진 확인 후 확정한다. 공개 내부 증거 not found. 외부 지표 근거: 위 SAP 학습 URL 및 Ford 사례 URL.

## 2. 관측기간·실패 사건·희귀 기준·모집단

### 2.1 물리 사건 계약

[권고] 기간 $T=24780$틱을 명시하고 $S_i(t)=I\{\text{생산 가능 수요가 있으나 BOM 부품 부족으로 시작 불가}\}$로 정의한다. $S_i$는 0/1, $D_i(t)=\sum_{u=0}^{t-1}S_i(u)$는 누적 정지틱. 다른 원인의 정지는 제외한다. $G_t$는 공급 차질·미도착·하류 부족의 전파 기록, $B_t$는 같은 연결 전파 성분의 기준 이상 정지 공장 수, $L_t$는 해당 성분 누적 공장·틱, $E_t$는 확인된 전파 간선 수이다. 동일 성분에서 모든 조건이 충족될 때

$$
A_T=\{\exists t\le T:B_t\ge b_*,L_t\ge\ell_*,E_t\ge e_*\},\quad
\tau_A=\inf\{t:A_t\},\quad p_T=P(\tau_A\le T).
$$

$b_*$ [개], $\ell_*$ [공장·틱], $e_*$ [간선 개], $p_T$ [무차원]. 예시 계약(사용자 미승인): 각각 20틱=10분 이상 품절 정지한 연결 공장 2개, 성분 합 40공장·틱, 전파 간선 1개 이상. 동일 원인에 노출되어 동시에 품절된 것과 실제 전파를 구별한다. 물리 로트 ID 없는 상태의 장부상 귀속은 인과 증거 수준을 표시한다. 마지막 틱 포함 및 이후 회복해도 최초 사건은 1로 유지한다. 실제 허용 임계 not found. 최초 도달의 수학적 배경 및 산업 중단 관리: https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://doi.org/10.1287/inte.2015.0804 .

### 2.2 희귀 기준, 0회 사건, 시간 환산

[관행] 10^-3 이하는 시드 개요의 희귀 확률 예시이며 자동차 표준이 아니다. https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf . [권고] 10^-3을 가속 검토 플래그, 10^-2~10^-5를 정확 검증 격자로 쓴다. 실제 OEM 허용 확률 not found.

[확립] 독립 전체 경로 n개에서 $K$건을 관측하면 $\hat p=K/n$, $\operatorname{Var}(\hat p)=p(1-p)/n$. 0건의 단측 $1-\alpha$ 정확 이항 상한 $U=1-\alpha^{1/n}$은 $(1-p)^n$의 역산이다. [자체 계산] 95% 단측 상한을 각각 10^-3, 10^-4, 10^-5 이하로 낮추려면 0건이어도 최소 2,995, 29,956, 299,572 독립 경로가 필요하다. 15개 독립 경로에서 0건이면 상한 약 18.1%. 일반 MC 근거: https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf . 트럭·틱·자손을 독립 전체 경로로 세지 않는다.

[관행] NIST/SEMATECH e-Handbook의 수리 가능 시스템 HPP는 일정 발생률 가정에서 사건수/총 운전시간으로 고장률을 추정한다. https://itl.nist.gov/div898/handbook/apr/section4/apr451.htm . $\lambda$ [시간^-1], $T$ [시간]일 때 HPP 가정 하에 $P(N(T)\ge1)=1-e^{-\lambda T}$. 공급망에서 반복 충격, 회복, 초기 재고, 요일, 계절, 공통 환경 등으로 해당 가정이 맞는지는 별도 검증한다. 8.604일의 확률을 연간 위험으로 바꿀 독립성/HPP 증거 not found. 다른 기간은 별도 초기분포와 지평으로 계산한다.

### 2.3 배치 모집단

[권고] 원인·판·초기 상태·운영 시간대의 상호배타 완전포괄 층 $s$를 만든다. 복합 충격을 별도 층으로 처리한다. IATF/MMOG/LE의 원인 분류를 출발점으로 삼지만 중요도 등급을 실제 확률로 사용하지 않는다. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf .

$$
p_{\rm deploy}=\sum_s w_s p_s,\quad p_s=P(A_T\mid s),\quad
w_s=P_{\rm deploy}(s),\quad\sum_s w_s=1.
$$

층별 독립 평가와 고정된 알려진 $w_s$에서 $\widehat p=\sum_s w_s\widehat p_s$, $\operatorname{Var}(\widehat p)=\sum_s w_s^2\operatorname{Var}(\widehat p_s)$. 공유 입력이면 $2\sum_{s<r}w_sw_r\operatorname{Cov}(\widehat p_s,\widehat p_r)$를 추가한다. 전확률과 분산의 직접 전개. 입력·모형 불확실성과 표본오차 구별의 실무 참조: https://standards.nasa.gov/node/263 ; https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/guidance-on-the-treatment-of-uncertainties-associated-with-pras-in-risk-informed-decision-making-nu/r1 .

고장별 100회 강제 주입의 균등 평균은 해당 가상 균등 혼합에서의 위험이지 현장 위험이 아니다. 배치 비중을 모르면 $p_s$와 가정별 민감도만 보고한다. 실제 장애 건수, 노출 기간, 교대·요일, 부품군·차량, 보고 누락 및 공동충격 추정 오차를 수집한다. 실제 OEM 모집단 비중 및 공동분포 not found.

### 2.4 샘플링 안내 정보

| 정보 | 사용 방식(권고) | 금지/주의 |
|---|---|---|
| BOM 재고, 수요, 확정 입고 | 커버리지/TTS, 부족 임박 시점 | 계획 입고를 확정 도착으로 간주 금지 |
| 수리 예상시간 및 공급원 상태 | TTR 분포, TTR-TTS | 미래 실현 수리시간을 사전 입력으로 사용 금지 |
| 트럭·도크·운전자 잔여시간 | 보충 도착 가능성과 남은 지평 | 점수와 배차 정책 입력 혼동 금지 |
| 날씨·전력·도로·IT 공통환경 | 복합 충격 조건부 법칙 | 공급원별 독립 재추첨 금지 |
| 대체 공급 및 BOM AND | 연결된 취약 노드와 다중 모드 | 발견한 한 경로만으로 안전 판단 금지 |

표는 자체 설계. Ford 취약성 근거 https://doi.org/10.1287/inte.2015.0804 ; SAP 다단계 의존성 https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/8fce80549f42054ee10000000a423f68.html ; Dakota 다중 모드 https://snl-dakota.github.io/docs/7.0.0/users/usingdakota/reference/method-importance_sampling.html . 훈련 판·시드에서 점수와 분포를 개발한 뒤 동결하고, 본 평가 중 변경은 적응 추정기의 조건·검증이 있을 때만 허용한다.

## 3. 상용·공공 도구에서 실제 제공하는 방법

### 3.1 신뢰성 해석 및 가속 샘플러

| 도구와 버전 | 공개 기능 및 조건 | TAKT 적용 한계 |
|---|---|---|
| Ansys optiSLang, 2025 R2 Reliability Analysis | 한계상태함수, 실패 영역, 입력분포·상관, MC/근사 신뢰성법. https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/opti_ug/opti_ug_reliability_analysis.html | 공급망 사건은 사용자가 정의, 실패함수 부호 규약 통일. |
| Ansys optiSLang, 2024 R2 Adaptive Sampling, 2025 R1 이론 | 예비 탐색 및 제안 분포 조정, CoV·예산 종료. 단일 지배 실패영역에 더 적합하고 복수 영역에서 오차 문제가 커질 수 있다는 사용 지침. 이론의 포물선 예제는 각 1,000표본으로 비교. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/opti_ug/opti_ug_adaptive_sampling.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/opti_multi_disc/opti_multi_disc_adaptive_sampling.html | CoV 도달은 편향 부재나 모드 누락 없음의 보증 아님. |
| Ansys optiSLang IS 이론 | 원래 분포와 제안 분포의 확률비로 보정. https://ansyshelp.ansys.com/public/Views/Secured/corp/v2611/en/opti_multi_disc/opti_multi_disc_importance_sampling.html | 연속 신뢰성 공간의 IS를 임의 DES 경로에 자동 적용 못 함. |
| Sandia National Laboratories, Dakota 7.0 IS | import, adapt_import, mm_adapt_import; 초기 표본과 발견한 실패점에 기반한 다중모드 적응 지원. 색인 공식 문서 확인. https://snl-dakota.github.io/docs/7.0.0/users/usingdakota/reference/method-importance_sampling.html ; https://snl-dakota.github.io/docs/latest_release/users/usingdakota/reference/method-importance_sampling.html | 미발견 모드 부재를 인증하는 기능 not found. |
| OpenTURNS ProbabilitySimulationAlgorithm | MC/IS 평균, 표준오차, CoV 및 점근 구간. https://openturns.github.io/openturns/1.24/user_manual/_generated/openturns.ProbabilitySimulationAlgorithm.html | 독립성·유한분산 및 희귀 표본 coverage는 별도 시험. |
| OpenTURNS SubsetSampling | 조건부 MCMC, 단계별 상관 진단(getGammaPerStep) 및 중간 표본. https://openturns.github.io/openturns/latest/user_manual/_generated/openturns.SubsetSampling.html | 경로 스냅샷 분할과 입력벡터 MCMC 부분집합 방법은 다름. |
| OpenTURNS ActiveLearningReliabilityAlgorithm | 대용모형 신뢰성 추정, 원래 모델로 보정하지 않는 경우 명시. https://openturns.github.io/openturns/latest/user_manual/_generated/openturns.experimental.ActiveLearningReliabilityAlgorithm.html | 분류 정확도와 원래 모델 확률 인증 구별. |

[관행] 위 도구는 실패함수, 입력분포, 상관, 탐색과 수렴·예산을 명시한다. [쟁점] 도구 채택만으로 원래 운용법칙, 모형 현실성, 특정 결과의 타당성이 자동 인증된다는 근거 not found. 도구와 사용 목적의 신뢰성 증거 구별의 참고: https://standards.nasa.gov/node/263 .

### 3.2 동적 위험 해석: INL와 PNNL

[관행] Idaho National Laboratory의 EMRALD(Event Modeling Risk Assessment using Linked Diagrams)는 상태·시간·사건 전이 동적 시뮬레이션, 핵심 종료 상태의 실행별 기록, 외부 도구 연동을 제공한다. https://inl.gov/emrald/simulation/ ; 공개 검증 사례 https://emrald-docs.inl.gov/validation-cases.html . 상태·이벤트·논리와 연동의 검증 참고이며 자동차망의 가속기 검증을 대신하지 않는다.

[관행] INL RAVEN은 forward sampling, 동적 사건 트리(DET), 적응 샘플러를 제공한다. https://inl.gov/raven/ ; https://inl.gov/raven/application/ ; https://github.com/idaholab/raven . DOE LWRS 동적 PRA 연구 https://lwrs.inl.gov/dynamic-probabilistic-risk-assessment-research/ . 시간적 사건 연쇄의 참고 사례. 임의 DET가 자동으로 불편 splitting 추정기라는 보증 not found.

[관행/쟁점] Samaan 등 (2015), PNNL-24843, Dynamic Contingency Analysis Tool, Phase 1 기술보고서, §7.3은 전력망 연쇄 사고에서 시작 사건과 가지의 확률 계산·개선을 별도 작업으로 다룬다. 공개 텍스트 확인, PDF 이미지 실패. https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-24843.pdf . 병렬 계산 플랫폼 https://www.pnnl.gov/projects/developing-high-performance-computing-platform-parallelize-dynamic-contingency-analysis . Vyakaranam 등 (2025), IEEE Access 13, 103823–103833, 동적·정상상태 혼합 보호 모델의 연쇄 정전 해석 https://www.pnnl.gov/publications/hybrid-dynamic-steady-state-tool-protection-simulation-cascading-outage-analysis . 계산 규모 확대와 확률모형의 검증은 별개라는 실무 교훈. 자동차망에 대응하는 정확 확률·동일 계산비용 분산비 not found.

[권고] 동적 사건 트리와 스냅샷을 결합해도 가지의 실제 확률, 부모/자식 가중치, 시간 경계 및 원래 조건부 미래를 검증해야 한다.

## 4. 계산 명세: IS, 분할, ESS, 독립 단위

### 4.1 경로 IS의 확률비와 감사

[확립] 원래 법칙 $P$, 제안 $Q$의 밀도 또는 질량 $f,q$, 전체 경로 $\omega$. 실패영역에서 $f>0$이면 $q>0$이어야 한다. $n$ 독립 제안 경로에서

$$
W_i=f(\omega_i)/q(\omega_i),\quad Z_i=W_i I_{A_T}(\omega_i),\quad
\widehat p_{\rm IS}=\frac1n\sum_i Z_i .
$$

$$
\widehat{\operatorname{Var}}(\widehat p_{\rm IS})=\frac{\sum_i(Z_i-\bar Z)^2}{n(n-1)},\quad
\widehat{\rm CoV}=\frac{\sqrt{\widehat{\operatorname{Var}}(\widehat p_{\rm IS})}}{\widehat p_{\rm IS}} .
$$

$W,Z,p$ 무차원, $n$ 독립 전체 경로 수. 분산식은 독립·유한 2차 모멘트 조건, CoV는 0 추정에서 미정의. 근거: https://ansyshelp.ansys.com/public/Views/Secured/corp/v2611/en/opti_multi_disc/opti_multi_disc_importance_sampling.html ; https://openturns.github.io/openturns/1.24/user_manual/_generated/openturns.ProbabilitySimulationAlgorithm.html ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf .

[권고] 초기분포와 이력 $\mathcal H_{t-1}$에서 난수 입력 $U_t$의 조건부 법칙을 기록한다.

$$
\log W_T=\log[f_0(X_0)/q_0(X_0)]+\sum_{t=1}^T\log\frac{f_t(U_t\mid\mathcal H_{t-1})}{q_t(U_t\mid\mathcal H_{t-1})}.
$$

$t$는 실제 난수 이벤트 인덱스로도 구현 가능. 변경하지 않은 항은 1. 고장 여부 $u\in\{0,1\}$, 원래 확률 $a$, 가속 확률 $b$일 때 로그비 $u\log(a/b)+(1-u)\log[(1-a)/(1-b)]$이며 무사건 항도 기록. 공통 충격, 초기 재고, 복구 예정시간의 해당 법칙을 포함한다. 조건부 확률 곱에서 직접 유도. 근거: 위 Ansys IS 문서; https://inl.gov/raven/application/ ; https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-24843.pdf .

[권고] 여러 실패모드 $q_j$와 원래 분포를 혼합:

$$
q_{\rm mix}=\epsilon f+(1-\epsilon)\sum_{j=1}^J a_jq_j,\quad
a_j\ge0,\quad\sum_j a_j=1,\quad0<\epsilon\le1.
$$

$W\le1/\epsilon$은 식에서 직접 유도. 전체 경로 혼합이면 분모에 전체 혼합밀도를 사용한다. 선택된 성분 밀도만 사용하지 않는다. $a_j$는 샘플링 가중치이지 실제 원인 발생 비중이 아니다. 지지집합 보장도 작은 예산에서 모드를 모두 발견한다는 보장은 아니다. https://snl-dakota.github.io/docs/7.0.0/users/usingdakota/reference/method-importance_sampling.html ; 선행 보고서의 방어 혼합 검토 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md . 보편 $\epsilon$ 기준 not found.

### 4.2 분할: 조건부 미래 및 계보

[확립] 중첩 사건 $A_0=\Omega\supset A_1\supset\cdots\supset A_m=A_T$에서 $p=\prod_{j=1}^mP(A_j\mid A_{j-1})$. 적절한 fixed-effort splitting 추정량은

$$
\widehat p_{\rm FE}=\prod_{j=1}^m K_j/N_j
$$

이다. $N_j$ 단계 진입 입자 수, $K_j$ 통과 입자 수. 최초 통과 상태, 원래 조건부 미래, 적절한 재표집, 소멸·동점 처리 및 정확 사건이라는 조건이 필요하다. 고정 분기수 $r_j$ 방식에서 독립 뿌리 $i$의 최종 자손 $v$의 가중치를 $w_{iv}=\prod_{j\in branch(v)}1/r_j$로 놓으면

$$
Z_i=\sum_v w_{iv}I_{A_T}(v),\quad\widehat p_{\rm split}=\frac1{n_0}\sum_i Z_i.
$$

$n_0$ 독립 뿌리 수, $r_j$ 분기수, $w,Z,p$ 무차원. 뿌리별 총 기여로 분산 계산. 서로 다른 뿌리가 재표집으로 섞이면 독립 전체 splitting 실행 단위로 분산을 추정한다. 근거: https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf ; Budde, D'Argenio, Hartmanns (2019), Science of Computer Programming 174, 90–108, https://doi.org/10.1016/j.scico.2019.01.006 ; INL 동적 사건 트리 https://inl.gov/raven/application/ .

[관행/쟁점] FIG 계열 구현은 조합적 점수 및 레벨 설계, 과도한 분기와 레벨 통과 부족을 다룬다. 정상상태 성능을 유한기간에 자동 이전하지 않는다. https://www.sciencedirect.com/science/article/pii/S0167642318301503 ; https://link.springer.com/article/10.1007/S10009-020-00563-2 . 부분집합 MCMC의 정상 자기상관 기반 ESS 근사는 $\mathrm{ESS}_{MCMC}\approx N/(1+2\sum_{\ell\ge1}\rho_\ell)$, $N$ MCMC 표본수, $\rho_\ell$ 대상 관측량의 시차 자기상관이다. 정상성 및 유한 자기상관합 조건의 근사이며 splitting 계보나 적응 레벨 사이 공분산을 해결하지 못한다. OpenTURNS 단계별 상관 진단 문서: https://openturns.github.io/openturns/latest/user_manual/_generated/openturns.SubsetSampling.html .

| 스냅샷 보존 항목 | 실패 가능성 | 검증 시험(권고) |
|---|---|---|
| 물리 시간·큐·남은 기간 | 시간 리셋·동시 이벤트 순서 변경 | 마지막 틱, 동시 입고 및 배치 |
| 재고·예약·차량·도크·운전시간·미결 작지 | 상태나 제약 유실 | 동일 미래로 복원/재생, 이벤트 비교 |
| 이미 생성한 수리시각·공통 날씨 | 이전 난수를 재추첨해 법칙 변경 | 조건부 공통환경/수리 분포 비교 |
| 정책 기억·버전 | 자식이 다른 정책 상태로 시작 | 분기 전후 정책 내부 상태 비교 |
| 아직 생성하지 않은 난수 | 모든 자식이 동일 미래, 또는 공통환경 독립화 | 독립 자식 스트림, 공유 잠재 상태 |
| 계보·부모 가중치 | 실패 가지 삭제, 소멸시 분모 리셋 | 가중치 합 보존·소멸 0·독립 뿌리 수 |

검수표 자체 설계. 동적 상태 및 검증 근거: https://inl.gov/emrald/simulation/ ; https://emrald-docs.inl.gov/validation-cases.html ; https://inl.gov/raven/application/ . 현재 엔진의 조건부 분기 정확성에 대한 소스 감사 결과 not found.

### 4.3 ESS와 위험 과소평가

[관행] 가중치 집중도 정의(예: SciPy weighted KDE의 유효 개수):

$$
{\rm ESS}_W=\frac{(\sum_iW_i)^2}{\sum_i W_i^2}.
$$

https://docs.scipy.org/doc/scipy-1.15.2/reference/generated/scipy.stats.gaussian_kde.html . KDE의 ESS와 희귀사건 독립 표본 수는 다르다. [권고] 사건 기여에도 별도 적용한다.

$$
{\rm ESS}_A=\frac{(\sum_iZ_i)^2}{\sum_i Z_i^2},\quad M_A=\frac{\max_iZ_i}{\sum_iZ_i}.
$$

$Z_i=W_iI_A$, ESS는 개수 대응 진단, $M_A$는 최대 기여 비중. 분모 0이면 미정의. 부호 있는 정책 차이는 양/음 기여 분리. 모든 $W_i=1$이면 ESS_W=n이지만 사건 적중 0이면 ESS_A 미정의임은 식에서 직접 확인 가능하다.

[관행/쟁점] Stan/loo의 PSIS는 가중치 꼬리 및 진단 임계를 문서화하지만 목적은 주로 leave-one-out 검증이고 평활 가중치 추정기이다. https://mc-stan.org/loo/reference/pareto-k-diagnostic.html ; https://mc-stan.org/loo/reference/psis.html . 해당 Pareto k 임계를 TAKT 확률의 합격선으로 이전하지 않는다. clipping, 자기정규화, 극단 경로 제거는 다른 추정기이므로 별도 편향/coverage 검증 없이 사용하지 않는다. Ansys/OpenTURNS CoV는 수렴 진단이지 인증서가 아니다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/opti_ug/opti_ug_adaptive_sampling.html ; https://openturns.github.io/openturns/1.24/user_manual/_generated/openturns.ProbabilitySimulationAlgorithm.html . 산업 공통 ESS 합격선 not found.

[권고] 모드별 가중 기여, 로그 가중치 분위수/최대, 독립 배치 결과, 적중수, ESS 두 종류, 최대 기여, 소멸/0 적중, 비용을 함께 기록. splitting 계보와 MCMC 자기상관은 별도 항목.

### 4.4 기준판 재사용 및 정책 비교

[확립] 동일 외생 입력의 기준/후보 정책 사건 표시 $Y_{0i},Y_{1i}$, $D_i=Y_{1i}-Y_{0i}$이면

$$
\widehat\Delta=\frac1n\sum_iD_i,\quad SE=s_D/\sqrt n,\quad
\operatorname{Var}(D)=\operatorname{Var}(Y_1)+\operatorname{Var}(Y_0)-2\operatorname{Cov}(Y_1,Y_0).
$$

$n$ 독립 짝 개수, $s_D$ 짝 차이 표준편차, $\Delta=p_1-p_0$ 위험차(양수 악화). 공통 제안법칙이 타당하면 $D_i=W_i(Y_{1i}-Y_{0i})$, 서로 다른 제안이면 각각의 올바른 비율을 적용한 $D_i=W_{1i}Y_{1i}-W_{0i}Y_{0i}$. 공분산과 선형기대의 직접 전개. 기존 보고서의 CRN 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md .

[권고] 같은 기준판을 여러 후보에 재사용해도 독립 기준 경로는 늘지 않는다. 같은 시드 군집의 비교 벡터를 유지하고 공분산을 반영한다. 동일 시드만으로 확률 이벤트 대응이 보장되지 않으므로 고장·수요·수리·운행별 난수 대응을 감사한다. 탐색과 확증 데이터 분리. 수용 및 독립 검토 참고 https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf . 자동차 희귀위험 비교의 통일 표준 not found.

## 5. 실제 발표 수치, 성능 한계 및 과소평가

### 5.1 전력망 동적 연쇄고장

Guo, Liu, Wang (Argonne National Laboratory 소속 저자 포함), Lin, Mei (2016), Sequential Importance Sampling for Rare Event Simulation in Cascading Failure Analysis, arXiv:1611.00582. 공개 기술연구 preprint; 별도 심사 완료 출판 버전 not found. https://arxiv.org/abs/1611.00582 ; https://arxiv.org/pdf/1611.00582 . PDF 텍스트 Table I 확인, 페이지 이미지 생성 실패. 전력망과 자동차망은 물리 전이가 다르나 시간순 종속 고장과 다중 경로라는 검증 과제는 유사하다.

IEEE 300-bus 실험에서 75개 독립 추정 실험, 각 2,000개 표본을 사용하며 중국 실제 지역 전력망의 모델 결과도 논의한다. 다음은 IEEE 300-bus의 부하 손실 초과확률 추정량 분산, 공통 배율 10^-7, 분산비 자체 계산. 원문 Table I: https://arxiv.org/pdf/1611.00582 .

| 손실 임계 MW | MC 분산 (×10^-7) | 순차 IS 분산 (×10^-7) | MC/IS 분산비 |
|---:|---:|---:|---:|
| 1,000 | 5.6 | 7.8 | 0.72 |
| 2,000 | 0.56 | 0.41 | 1.37 |
| 3,000 | 0.096 | 0.0048 | 20.0 |
| 4,000 | – | 0.0043 | 미정의 |
| 5,000 | – | 0.000028 | 미정의 |
| 6,000 | – | 2×10^-11 | 미정의 |

[확립: 표의 산술 / 쟁점: 일반화] 1,000MW는 IS가 오히려 나쁘고 3,000MW에서 20배 분산 감소. 원문의 가속 장점 서술과 별개로 임계별 결과는 다르다. 큰 임계의 MC 미기재는 무한 효율이 아니다. 정확 참값, coverage 및 동일 벽시계 비교 not found. 순차 IS의 의존 상태 조건부 전이 확률이 자동차 DES 설계에 유용하다. 실제 지역계통 실험도 모형 해석이지 실제 사고 빈도의 독립 검증이 아니다. https://arxiv.org/pdf/1611.00582 .

[권고] 10분 정지와 2시간 다공장 연쇄 등 다른 임계에 같은 제안 분포를 사용하기 전 임계별 시험을 실시한다.

### 5.2 반도체 벤더: 실행시간 개선과 확률 인증

[관행/벤더 보고] Siemens EDA, 2024-09-12 DAC 발표 소개는 NVIDIA 협력 사례의 high-sigma 회로 검증에 약 4,000회 시뮬레이션과 최대 250만 배 런타임 개선을 제시한다. https://blogs.sw.siemens.com/cicv/2024/09/12/redefining-high-sigma-verification-at-dac/ . 2026년 Google bitcell 사례는 최악 PVT 조건 탐색과 높은 sigma 통계평가 작업 흐름을 소개한다. https://blogs.sw.siemens.com/cicv/2026/03/04/google-team-accelerates-high-sigma-bitcell-validation-with-solido-design-environment/ . 생산용 IC 검증 ML 기술자료: https://resources.sw.siemens.com/ko-KR/white-paper-using-machine-learning-methods-in-production-ready-engineering-solutions-for-ic-verification/ .

[쟁점] 해당 속도 비교 분모, 정확 참확률, 반복 coverage, 가중치 및 독립성 조건을 TAKT에 동일 적용할 증거 not found. 특정 작업의 벤더 개선 수치이지 독립 표본 절감률이나 분산비가 아니다. high-sigma 목표를 자동차 연쇄 품절 승인 임계로 전용하지 않는다.

### 5.3 공개 신뢰성 벤치마크

[관행] OpenTURNS 계열 otbenchmark 공개 예제는 26개 문제의 비교를 제공한다. 공개 코드와 출력: https://openturns.github.io/otbenchmark/master/auto_examples/reliability_methods/plot_reliability_benchmark.html . RP8 참조 확률 0.00078979275456, 최초 예시 출력:

| 방법 | 확률 추정값 | 모델 함수 호출 수 | 참조 대비 상대오차(자체 계산) |
|---|---:|---:|---:|
| MC | 0.0012 | 10,000 | +51.94% |
| LHS | 0.0007 | 10,000 | -11.37% |
| FORM | 0.00065988779 | 8 | -16.45% |
| SORM | 0.00078380364 | 8 | -0.76% |
| FORM-IS | 0.00072277111 | 494 | -8.49% |
| Subset Sampling | 0.00058 | 4,000 | -26.56% |

상대오차는 $(\hat p-p_{\rm ref})/p_{\rm ref}$의 백분율, 호출 수는 예제의 reported calls. FORM/SORM은 근사법. MC와 FORM-IS 호출수 비 20.24는 동일 정밀도 분산비가 아니다. 페이지 뒤쪽의 별도 반복 출력도 달라지므로 1회 오차를 편향/coverage로 해석하지 않는다. 출처: https://openturns.github.io/otbenchmark/master/auto_examples/reliability_methods/plot_reliability_benchmark.html .

[관행] OpenTURNS SubsetSampling 예제의 확률 0.0003843, CoV 0.087143, 구간 [0.000318663,0.000449937]. 참값 및 반복 coverage는 해당 예제에서 not found. 조건부 MCMC 표본을 모두 독립 사건으로 간주하지 않는다. https://openturns.github.io/openturns/latest/auto_reliability/reliability_analysis/plot_subset_sampling.html .

### 5.4 과소평가 유형과 블랙박스 제한

| 오류 | 과소평가/과신 원인 | 방어책(권고) |
|---|---|---|
| 구조적 모드 누락 | 원래 양의 실패영역이 제안에서 0 | 지지집합·층화 감사 |
| 유한 표본 모드 누락 | 큰 기여 경로 미관측 | 다중 모드 제안, 원래 분포 혼합, 모드별 기여 |
| 공동 충격 독립화 | 결합법칙이 달라짐 | 공통환경 및 조건부 전이 검증 |
| 자손·공유 기준판 독립 처리 | n 과대, SE 과소 | root/캠페인/짝 단위 |
| 대용 모델 실패 누락 | 실제 실패 영역보다 좁게 예측 | 원래 모델 평가 또는 검증된 보수적 경계 |
| 유리한 중간 결과에서 종료 | 고정 표본 구간 조건 변경 | 사전 예산·중단 계약, 해당 방식 coverage 검증 |

근거: Ansys 복수영역 한계 https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/opti_ug/opti_ug_adaptive_sampling.html ; Dakota 다중모드 https://snl-dakota.github.io/docs/7.0.0/users/usingdakota/reference/method-importance_sampling.html ; 가중치 진단 https://mc-stan.org/loo/reference/pareto-k-diagnostic.html ; 대용모형 https://openturns.github.io/openturns/latest/user_manual/_generated/openturns.experimental.ActiveLearningReliabilityAlgorithm.html ; 동적 분기 https://inl.gov/raven/application/ ; 시드 리뷰 https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 .

[권고] (a) 정확 입력법칙·변경 분포를 알고 제어할 수 있으면 IS, (b) 정확 상태 복제 및 원래 조건부 미래 생성이 가능하면 분할, (c) 원래 분포의 독립 실행만 가능한 블랙박스는 일반 MC 및 정확 이항 구간, (d) 원래 법칙조차 모르면 조건부 스트레스 시험에 한정. 대용모형 위험 점수는 원래 엔진에서 재평가하거나 검증된 보수적 포함관계를 갖지 않으면 인증 확률이 아니다. 근거는 위 시드 및 도구 문서. 임의 자동차망 블랙박스의 무조건 불편 추정기 또는 정확도 보증 not found.

## 6. 공개 도구·코드와 해석 가능한 검증 분포

### 6.1 공개 검증 자료

| 자료 | 사용할 시험 | 공개 URL |
|---|---|---|
| OpenTURNS ProbabilitySimulationAlgorithm, 선형 한계상태 예제 | 입력분포, 이벤트 부호, MC/IS 확률비 및 분산 | https://openturns.github.io/openturns/1.24/user_manual/_generated/openturns.ProbabilitySimulationAlgorithm.html ; https://openturns.github.io/openturns/latest/auto_reliability/reliability_analysis/plot_simulation_sensitivity_analysis.html |
| otbenchmark | 다양한 참조확률, RP8 및 four-branch serial(참조 0.002222795066), 희귀 모드. 모든 참조값이 해석 폐형식이라는 주장은 아님 | https://openturns.github.io/otbenchmark/master/auto_examples/reliability_methods/plot_reliability_benchmark.html |
| OpenTURNS SubsetSampling | 단계별 조건부 샘플·상관·출력 구간 | https://openturns.github.io/openturns/latest/user_manual/_generated/openturns.SubsetSampling.html ; https://openturns.github.io/openturns/latest/auto_reliability/reliability_analysis/plot_subset_sampling.html |
| Sandia Dakota IS | 발견된 복수 실패점과 제안 적응 | https://snl-dakota.github.io/docs/7.0.0/users/usingdakota/reference/method-importance_sampling.html |
| EMRALD validation cases | 상태·이벤트·논리·연동 검증 | https://emrald-docs.inl.gov/validation-cases.html |
| RAVEN 공개 소스 | DET 및 적응 샘플러와 경로 기록 | https://github.com/idaholab/raven ; https://inl.gov/raven/application/ |
| PNNL DCAT | 동적 연쇄 사고, 확률 및 계산량 별도 관리 | https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-24843.pdf |
| FIG 구현 연구 | 조합 중요도 및 분할 레벨·분기 구현 | https://doi.org/10.1016/j.scico.2019.01.006 ; https://link.springer.com/article/10.1007/S10009-020-00563-2 |

외부 패키지를 이번에 설치하여 실행하지는 않았다. 공개 기술 문서, 코드 위치 및 예시 출력을 확인했다. 실물 OEM 공급망의 전체 공개 모델, 실제 배치 이력, 희귀 연쇄 품절 정확 확률 데이터 not found.

### 6.2 해석적 단위시험

아래는 공식 도구 문서 및 현장 취약성 사례를 바탕으로 한 자체 검증용 수식으로 실제 산업 장애분포 모수가 아니다.

| 시험 | 정확 확률/방법 | 시험 목적 |
|---|---|---|
| 독립 표준정규 $X_1,X_2$, $A=\{X_1+2X_2>u\}$ | $p=1-\Phi(u/\sqrt5)$; $u=10$이면 약 $3.8721\cdot10^{-6}$ | 연속 IS, 부호 및 밀도; OpenTURNS 선형 예제를 희귀 임계로 변형 |
| 일정 고장률 $\lambda$의 HPP 기간 $T$ | $P(N(T)\ge1)=1-e^{-\lambda T}$ | 무사건 항, 시간 단위·종료 |
| 수리 완료가 매 틱 확률 $1-a$, 복구 후 흡수 | $P(\text{k틱 후 미복구})=a^k$ | 이산 경계·조건부 미래 |
| 두 부품 공급원 조건부 독립, 공통 환경 $H=h$ | $P(\text{하나 이상 k틱 미복구}\mid h)=1-(1-a_h^k)^2$ | BOM AND, 조건부 독립과 주변 의존 |
| 상호배타 복합 충격 모드 | $\sum_h P(H=h)P(A_T\mid h)$ | 과표집 보정과 지지집합 누락 |
| 유한 DTMC 흡수 도달 | $v_0(x)=I_A(x)$; $v_{k+1}(x)=I_A(x)+(1-I_A(x))\sum_yP(x,y)v_k(y)$ | 재고 회복·동시 이벤트·종료 |

$\Phi$는 표준정규 CDF, $\lambda$ 시간^-1, $T$ 시간, $k$ 틱 개수, $a,a_h$는 한 틱 더 미복구일 확률, $H$ 공통환경, $P(x,y)$ 한 틱 전이 확률, $v_k$ 남은 k틱 내 사건 확률. 분포 정의·전확률·전이의 직접 유도. 선형 예제 https://openturns.github.io/openturns/latest/auto_reliability/reliability_analysis/plot_simulation_sensitivity_analysis.html ; HPP https://itl.nist.gov/div898/handbook/apr/section4/apr451.htm ; 동적 상태 모델 https://inl.gov/emrald/simulation/ ; Ford 생존·복구 개념 https://doi.org/10.1287/inte.2015.0804 . 실제 자동차 공장에 특정 정규·기하·포아송 모형이 적합하다는 독립 공개 자료 not found.

## 7. 별도 실행 검증: 공통 복구환경이 있는 두 공급원과 조립공장

기존 보고서의 4단계 직렬 사건을 재현하는 대신 Ford식 TTR/TTS 및 INL식 분기 상태의 개념을 테스트할 작은 망을 구성했다. 실무 개념의 출처: https://doi.org/10.1287/inte.2015.0804 ; https://inl.gov/raven/application/ ; https://inl.gov/emrald/simulation/ . 아래 설정, 확률, 분산, 실행 결과는 자체 구성/계산/실험이다.

### 7.1 정확 참값

- 조립공장에 서로 다른 필수 부품을 공급하는 U1,U2가 있다. 조립에는 두 부품 모두 필요하다.
- 검증 모집단은 초기 시점에 두 공급원이 모두 장애인 조건부 스트레스 모집단. 실물 공장에서 해당 초기 장애가 발생하는 확률은 설정하지 않았다.
- 각 부품의 완충은 6틱째 판정 직전까지 버틴다. 수리 완료가 제때 이루어지면 해당 부품은 실패하지 않는다. 6번째 전이 후 하나 이상 미복구이면 상류 중단에서 하류 품절로 전파된 최초 사건을 1로 판정. 6틱=180초는 계산용 가정이지 실물 TTS가 아니다.
- 공통환경 $H=0$ 정상조건, $H=1$ 악조건. $\pi_0=P(H=0)=0.99,\ \pi_1=0.01$. 환경을 조건으로 두 공급원의 수리전이가 독립이다. 공급원별 한 틱 더 미복구일 확률 $a_0=0.05,\ a_1=0.5$. 복구 후 흡수. 공통환경 때문에 주변적으로는 독립이 아니다.

$$
p_h=1-(1-a_h^6)^2,\quad p=\sum_h\pi_hp_h.
$$

$p_0\approx3.12499997\times10^{-8}$, $p_1=0.031005859375$, $p=0.0003100895312497021$. $p_0,p_1$은 환경별 조건부 위험이지 기준/후보 정책이 아니다. 전체 위험은 이 초기 장애 모집단과 가정 혼합환경 안에서만 의미 있다.

### 7.2 MC/IS/splitting의 이론 비교

MC: 원래 환경을 뽑고 6틱 후 사건 판정. 독립 root 기여 분산 $v_{\rm MC}=p(1-p)$.

올바른 IS: $q_0=q_1=0.5$로 환경만 과표집하고 조건부 수리법칙을 그대로 둔다. $W=\pi_h/q_h$는 두 환경에서 1.98, 0.02.

$$
v_{\rm IS}=\sum_h\frac{\pi_h^2}{q_h}p_h-p^2.
$$

잘못된 IS: 악조건을 아예 제외하고 $H=0$만 샘플링하며 $\pi_0$를 곱한다. 기대값은 $\pi_0p_0\approx3.09375\times10^{-8}$, 참값보다 약 99.990% 낮다. 지지집합 누락으로 즉시 거부한다.

분할: 3틱 후 미복구 공급원 수 $M$, $M\mid h\sim{\rm Binomial}(2,a_h^3)$. $M>0$일 때 원래 공통환경 $h$를 보존한 채 남은 3틱의 조건부 미래 4개를 독립 생성한다. 자손의 사건 확률 $g_h(m)=1-(1-a_h^3)^m$, root 기여 $Z=\frac14\sum_{j=1}^4Y_j$. $M=0$일 때 $Z=0$.

$$
v_{\rm split}=\sum_h\pi_h\sum_{m=0}^2 P(M=m\mid h)
[g_h(m)^2+g_h(m)(1-g_h(m))/4]-p^2.
$$

$v$는 root 하나의 기여 분산, 독립 root n개 평균의 분산은 $v/n$. 식은 전확률·이항 조건부 분산의 직접 전개이다.

| 방법 | 이론 root 분산 | MC/해당 분산 | 기대값 |
|---|---:|---:|---:|
| MC | 3.09993376e-4 | 1 | p |
| IS (정상) | 6.16627261e-6 | 50.27 | p |
| 분할 1회, 4자손 | 1.09498297e-4 | 2.83 | p |
| IS (악조건 제외) | 비교 무의미 | 산정 안 함 | 3.09375e-8 |

동일 독립 root 수 기준이지 동일 벽시계 비용은 아님. 단순화해서 MC가 6틱을 전부 진행한다면 분할은 $3+12P(M>0)\approx3.0311$틱/root(복제 오버헤드 제외, 각 자손 남은 3틱 전체 진행). 조기종료 MC, 스냅샷 비용·메모리 비용은 별도 계측해야 한다. 이번 실행은 이항 분포로 집약하여 실제 DES 전이 속도를 측정하지 않았다.

### 7.3 독립 반복 포함률

환경 Python, NumPy 2.3.5, SciPy 1.17.0, RNG seed 3202. 각 방법 $R=1000$ 독립 실험, 실험당 $n=2000$ 독립 root. MC는 정확 양측 95% Clopper–Pearson 이항 구간, IS/분할은 독립 root 기여 평균의 명목 95% t 구간(0~1 제한). MC 구간은 Beta 분위수 $B^{-1}_{K,n-K+1}(0.025)$, $B^{-1}_{K+1,n-K}(0.975)$, 경계 $K=0,n$에서 각각 0,1의 끝점을 적용. t 구간은 $\bar Z\pm t_{0.975,n-1}s_Z/\sqrt n$. coverage 분모 1,000 독립 반복, 과소 상한률은 $U<p$ 반복 비율, 0 추정률은 $\hat p=0$ 반복 비율. 수학적 비교 근거 https://openturns.github.io/openturns/1.24/user_manual/_generated/openturns.ProbabilitySimulationAlgorithm.html ; 일반 보고서의 희귀 이항 구간 검토 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X032/webgpt.md .

| 방법 | 평균 추정 | 상대오차 (평균/참값-1) | 실행간 표준편차 | 95% 구간 포함률 | 과소 상한률 | 0 추정률 | 평균 구간 폭 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MC | 0.00029600 | -4.54% | 0.000372858 | 99.6% | 0.0% | 54.1% | 0.00236061 |
| IS (정상) | 0.00031247 | +0.77% | 0.0000567752 | 94.5% | 3.5% | 0.0% | 0.000216649 |
| 분할 | 0.00032275 | +4.08% | 0.000242159 | 88.1% | 11.9% | 11.9% | 0.000724793 |
| IS (악조건 제외) | 0 | -100% | 0 | 0.0% | 100% | 100% | 0 |

MC는 보수적 coverage지만 구간이 넓어 실무 판단에 부족하다. 정상 IS는 정밀도가 나아졌고 coverage가 명목값에 가깝다. 분할은 수학적으로 올바르게 구성했음에도 이 예산의 t 구간에서 위험을 과소평가한다. 포함 881/1000에 대한 단측 95% 정확 이항 상한 0.89749는 제안 최저 coverage 0.90보다 작다. 과소 상한 119/1000의 단측 95% 하한 0.10251은 허용 예시 0.05보다 크다. **해당 분할·예산·구간 조합을 거부**하며 불편성 자체의 반박은 아니다. 정상 IS 포함 945/1000의 단측 95% 하한 0.93163, 과소 상한 35/1000의 단측 95% 상한 0.04614는 한 셀의 예비 기준을 충족하지만 다른 토폴로지·분포·편향 동등성·비용 검증이 남아 있다. 엄밀한 95% coverage 보장은 아니다.

재현 코드(자체 작성, 외부 도구의 독립 재현 및 수학적 검증 원칙은 위 URL):

~~~python
import numpy as np
from scipy.stats import beta, t, binom
R,n,r=1000,2000,4
rng=np.random.default_rng(3202)
a=np.array([.05,.5]); pi=np.array([.99,.01]); q=np.array([.5,.5])
ph=1-(1-a**6)**2; p=pi@ph
mcvar=p*(1-p); isvar=((pi*pi/q)*ph).sum()-p*p
m=np.arange(3)
mass=binom.pmf(m[None,:],2,a[:,None]**3)
g=1-(1-a[:,None]**3)**m[None,:]
spvar=np.sum(pi[:,None]*mass*(g*g+g*(1-g)/r))-p*p
print("exact",p,"variance",mcvar,isvar,spvar)
print("ideal split ticks",3+3*r*(pi@(1-mass[:,0])))
for name in ['MC','IS','split','badIS']:
    if name=='MC':
        k=rng.binomial(n,p,R); e=k/n
        lo=np.where(k==0,0,beta.ppf(.025,k,n-k+1))
        hi=np.where(k==n,1,beta.ppf(.975,k+1,n-k))
    else:
        rate=.5 if name=='IS' else (0 if name=='badIS' else .01)
        h=(rng.random((R,n))<rate).astype(int)
        if name in ['IS','badIS']:
            y=rng.random((R,n))<ph[h]
            z=y*(pi[h]/q[h] if name=='IS' else pi[h])
        else:
            m0=rng.binomial(2,a[h]**3)
            prob=1-(1-a[h]**3)**m0
            z=rng.binomial(r,prob)/r
        e=z.mean(axis=1); se=z.std(axis=1,ddof=1)/np.sqrt(n)
        half=t.ppf(.975,n-1)*se
        lo=np.maximum(0,e-half); hi=np.minimum(1,e+half)
    print(name,e.mean(),100*(e.mean()/p-1),e.std(ddof=1),
          np.mean((lo<=p)&(p<=hi)),np.mean(hi<p),
          np.mean(e==0),np.mean(hi-lo))
~~~

[권고] 실제 엔진에서 동일 사건을 한 틱씩 진행하는 fixture를 만들고 이 oracle과 일치하는지 시험한다. 기존 4단계 망과도 비교한다. 집약 이항 시험만으로 이벤트 큐, 스냅샷의 정확성을 인증하지 않는다.

## 8. 실무 수용 기준과 보류판 평가

### 8.1 NASA 표준을 준용하는 승인 흐름

[타 산업 규범] NASA-STD-7009B의 의도된 사용, 수용 기준 및 신뢰성 증거 관리, Appendix E의 독립 검토와 재현 척도를 참조한다. 이 척도는 확률이나 정확도 점수가 아니다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://standards.nasa.gov/node/263 . [권고] 다음 단계는 자체 프로젝트 승인 흐름이며 산업 표준이 아니다.

| 단계 | 평가 대상 및 독립 단위 | 승인 조건 | 실패 처리 |
|---|---|---|---|
| G0 계약 | 사건·모집단·지평·법칙·정책 고정 | 코드와 KB의 동일 estimand ID | 확률 발표 금지 |
| G1 산술 | §6 해석분포, 전수열거, §7 fixture | 확률비, 무사건, 0/1, 마지막 틱, 분기 가중치 | 추정기 수정 |
| G2 실제 작은 DES | 작은 BOM, 2~3공장, 공통 복구·대체경로·동점·예정 이벤트 | exact DP/전수열거와 일치, 상태 재생 | 편향·지지집합·이벤트 누락 거부 |
| G3 가속기 훈련 | 별도 훈련판·시드, 실패모드 탐색 | 점수·레벨·분포·예산·버전 동결 | 설정 수정 후 G1/G2 재시험 |
| G4 보류 소형망 | exact oracle이 있는 다른 구조와 독립 반복 | 편향, coverage, 과소 상한, 효율 | 거부 또는 불확정 |
| G5 보류 대형판 | Leipzig 외 Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg 모델 중 미사용 판·시드 | 기준 MC와 IS·분할 비교, 모드별 기여, 짝/군집 불확실성 | 불확정/조건부 결과만 |
| G6 배치 검증 | 실제 운영 입력, 노출기간, 장애·재고·복구 이력 | 배치 비중·공동분포 적합성 및 모델 한계 | 운용 확률 not found |

단계 및 판 선택은 사용자 미승인 제안. NASA 기준 위 PDF, INL 단위·통합 검증 사례 https://emrald-docs.inl.gov/validation-cases.html ; IATF 비상계획 효과 시험 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf . 실제 G2~G6 실행은 하지 않았다. §7의 집약 확률 실험에 한정.

### 8.2 구체적인 거부·보류 계약

[권고] 아래 수치는 프로젝트 후보 기준이지 표준의 강제 수치가 아니다. 업계 공통 기준 not found.

1. **즉시 거부:** 실패영역 확률비 지지집합 누락, 분모 오류, 원래 법칙 불명확, 스냅샷 상태 불일치, 무단 가중치 절단, 계보 누락, 임계 점프·동점·소멸 오류, 독립 단위 과대, 사건 정의 변경. 실제 모집단이 없으면 운용 확률 주장 거부, 조건부 스트레스는 별도 허용.
2. **편향:** 예시 동등성 범위 상대편향 ±5%. 독립 $R$회 결과 $\hat p_r$에서 $B=\overline{\hat p}-p_{\rm exact}$와 $SE_B=s_{\hat p}/\sqrt R$로 편향 불확실성을 평가한다. 동등성 범위 안이라는 통계적 근거 필요; 점추정만으로 승인하지 않음. 정확 0일 때 절대오차/거짓 양성 별도 검증. 심한 꼬리 분포에서는 t 근사 정확성 자체를 시험한다.
3. **coverage:** 명목 95% 구간의 예비 운영 최저 포함률 90%. 각 독립 검증 셀 $R\ge1000$회 예시. 포함 비율의 단측 95% 정확 이항 하한 ≥0.90이면 해당 셀 예비 통과, 상한 <0.90이면 거부, 그 사이는 불확정. 이는 실제 95% coverage의 엄밀 보장이 아니며 그런 주장을 하려면 더 강한 계약 필요.
4. **과소 상한:** $P(U<p_{\rm exact})$의 단측 95% 정확 이항 상한 ≤0.05인지 별도 확인. 예시 한계이며 명목 양측 95%의 2.5% 꼬리와 같지 않다. 상한 과소평가의 위험이 확인되면 단순 분산 개선과 무관하게 거부.
5. **경제성:** 분산비 $V_{\rm MC}/V_{\rm alt}$ 및 비용정규화 효율
   $$E=V_{\rm MC}C_{\rm MC}/(V_{\rm alt}C_{\rm alt})$$
   $V$ 반복 간 추정량 분산, $C$ 초 또는 검증된 동일 비용 단위. 훈련, 입출력, 가중치, 재시도, 분기, 실패한 시도, 저장·복원비용 포함. 예시 효율 2배 이상을 목표로 검토하되 편향법은 배율과 무관하게 거부.
6. **다중 셀·정책:** 오류수준 사전 배분, 기준판은 시드 군집 단위 유지, 선택 후 새 보류 자료로 확증. 유리한 시점에서 종료한 고정 표본 구간은 해당 정지법에 맞게 재검증.
7. **보류 대형판:** 참값이 없으므로 방법 간 일치나 넓은 MC 구간의 겹침만으로 진실이라고 주장하지 않는다. 독립이면 차이의 분산은 두 분산의 합, 공유 입력이면 공분산의 두 배를 뺀다. MC 정밀도 부족은 불확정. 새 실패모드 발견 시 훈련 단계부터 다시 하고 동일 보류판은 확증에 재사용하지 않는다.

근거: Ansys 예산/CoV https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/opti_ug/opti_ug_adaptive_sampling.html ; NASA 수용 기준 https://standards.nasa.gov/node/263 ; OpenTURNS 공개 벤치마크 https://openturns.github.io/otbenchmark/master/auto_examples/reliability_methods/plot_reliability_benchmark.html ; §7 자체 실험. 위 판정 수치들은 본 연구의 선택 사항이다.

[권고] 발표 양식은 위험의 점추정·구간, 평가 비용, 산업적 영향을 분리한다. 예컨대 가속 적중 20%, 원래 위험 보정 추정 0.03%, 95% 구간 및 검증 셀 coverage는 별도 칸이다(설명용 가상값). 20%를 현장 위험으로 쓰거나 실행시간 20배 단축을 확률 정확도 20배 향상으로 쓰지 않는다.

## 9. 지식베이스: 증거 묶음

[권고] 기존 보고서의 일반 스키마에 더해 실무 감사에 필요한 필드를 제안한다. 실제 기존 구현의 스키마라고 주장하지 않는다.

~~~yaml
evaluation_id: X032-practice-...
intended_use: exploration | conditional_stress | probability_estimation | policy_approval
risk_contract:
  approving_authority: ...
  estimand_id: ...
  deployment_population_manifest: ...
  initial_state_law: ...
  horizon_ticks: 24780
  seconds_per_tick: 30
  event_version: ...
  causal_evidence_rule: ...
  physical_thresholds: ...
  allowed_risk_threshold: unknown
  law_calibration_evidence_urls: []
  incident_exposure_denominators: ...
  common_cause_model: ...
  input_uncertainty_record: ...
sampling_audit:
  independent_unit: full_path | seed_pair | root | independent_split_campaign
  baseline_reuse_group: ...
  root_rng_manifest: ...
  frozen_training_manifest: ...
  heldout_manifest: ...
  proposal_version: ...
  proposal_support_test: ...
  likelihood_log_hash: ...
  future_conditional_law_test: ...
  genealogy_hash: ...
  original_MC_reference: ...
  stopping_rule: ...
results:
  original_risk_estimate: ...
  uncertainty_method: ...
  confidence_interval: ...
  confidence_level: ...
  stress_hit_rate_unweighted: ...
  effective_weight_count: ...
  event_contribution_count: ...
  mode_weighted_contributions: ...
  n_independent: ...
  n_descendants_or_evaluations: ...
  exact_oracle_id: ...
  empirical_coverage_and_bounds: ...
  underestimation_and_bounds: ...
  paired_policy_difference_and_interval: ...
  variance_ratio: ...
  total_wall_seconds_including_training: ...
  omitted_modes_or_data_gaps: ...
  verdict: pass | reject | inconclusive | not_found
review:
  analyst_version: ...
  independent_reviewer: ...
  independent_reproduction: ...
  intended_use_limit: ...
  next_review: ...
~~~

승인권을 (i) 운영 부서의 비상계획 시험/장애 발견 검토, (ii) 기술 검토자의 추정기와 엔진 검증, (iii) 실제 배치 자료의 적합성과 조직 위험 수용 기준을 포함한 정책 승인으로 구분한다. 근거: IATF https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; NASA https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; 동적 PRA https://lwrs.inl.gov/dynamic-probabilistic-risk-assessment-research/ .

현장 수집 레코드(권고): 원인 ID, 공급원-부품-공장 연결, 장애 시작·복구 시각, 공동충격 ID, 노출기간, 실제 입고·예약·취소 및 대체공급 시각, 생산 가능 수요·정지 원인, 종료시 검열, 관측 누락·데이터 버전, 판단 임계 및 고객 통지. Ford TTR/TTS와 비상계획 시험이 동기이며 OEM 표준의 전체 의무 필드라는 주장은 아니다. https://doi.org/10.1287/inte.2015.0804 ; https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf .

## 10. 현장과 학술 방법의 간극 및 미확인 사항

| 확인 항목 | 판단 |
|---|---|
| 비상계획에 공급연속성·시험·장애 및 복구 영향 관리 | IATF/MMOG 확인. 확률 인증 규정으로 확대 해석 금지. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
| TTR/TTS와 공급망 취약성 관리 | Ford 산업 적용 확인. 대상 BMW·Hyundai·Skoda·Toyota 판별 실제 TTR/TTS 분포 not found. https://doi.org/10.1287/inte.2015.0804 |
| 희귀 임계·ESS·분할 깊이·coverage 산업 보편 기준 | not found. 공식 표준 설명 및 벤더 문서에 공통 수치 미확인. https://www.iso.org/standard/72140.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/opti_ug/opti_ug_adaptive_sampling.html |
| 자동차 OEM 실제 연쇄 품절 IS/splitting 분산 및 coverage | not found. 전력망 preprint, 공개 신뢰성 예제, 반도체 벤더의 상이한 지표만 확인. https://arxiv.org/abs/1611.00582 ; https://openturns.github.io/otbenchmark/master/auto_examples/reliability_methods/plot_reliability_benchmark.html ; https://blogs.sw.siemens.com/cicv/2024/09/12/redefining-high-sigma-verification-at-dac/ |
| ISO/IEC 유료 전문 및 SEMI/VDA/VDI/ASTM/SAE 세부 조항의 해당 추정기 강제 규정 | 직접 확인 not found. 공개 공식 개요만 활용. https://www.iso.org/standard/75106.html ; https://www.iso.org/standard/72140.html |
| 실제 배치 초기조건·비중·공통충격·복구 공동분포 | not found. 프로젝트 내부 설명은 잠정 근거이지 독립 현장 데이터 아님. |
| 실제 엔진 likelihood logger, 스냅샷 splitting 정확성 | not found. 소스 감사·보류 대형판 실행 미실시. §7 자체 가상 모형에 한정. |
| 외부 도구의 설치와 실제 연동 | not found. 공개 문서·코드 위치·예시 출력 확인에 한정. |
| 지정 2025 리뷰 전문과 일부 PDF 이미지 | not found/접근 실패. 확인하지 못한 수치 인용하지 않음. |

핵심 간극: 위험의 영향을 관리하는 현장 시스템과 발생 확률을 엄밀히 인증하는 통계 시스템은 목표가 다르다. 현장의 TTR/TTS, 비상계획, 서비스 수준, 탐지 등급은 사건 설계와 가속 안내에 유용하나 원래 운용법칙과 경로 가중치·독립 단위·불확실성 검증을 대체하지 않는다. 근거 https://doi.org/10.1287/inte.2015.0804 ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://learning.sap.com/courses/discovering-sap-ibp-for-inventory-planning-and-optimization/understanding-inventory-optimization_b755de43-d967-4f8b-851d-1c902111e19c ; https://openturns.github.io/openturns/1.24/user_manual/_generated/openturns.ProbabilitySimulationAlgorithm.html ; https://standards.nasa.gov/node/263 .

## 11. 최종 권고: 현장 실무·표준·벤더 관점으로 무엇을 바꿀 것인가

| 우리 프로젝트에서 바꿀 것 | 적용 수준 | 근거 URL |
|---|---|---|
| X032-P01. IATF/MMOG 원인 목록과 비상계획 시험을 사건 정의·복구 기록에 연결; 희귀 임계는 별도 승인 | 자동차 직접 근거+권고 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
| X032-P02. TTR-TTS 및 BOM 커버리지를 가속 안내에 쓰되 확률과 구별 | Ford 사례+자체 점수 | https://doi.org/10.1287/inte.2015.0804 ; https://www.conference-board.org/research/human-capital-briefs/blg-00-1-3746 |
| X032-P03. OTIF·fill rate·최초 연쇄사건을 서로 다른 분모와 ID로 관리 | 벤더 지표+자체 정의 | https://learning.sap.com/courses/discovering-sap-ibp-for-inventory-planning-and-optimization/understanding-inventory-optimization_b755de43-d967-4f8b-851d-1c902111e19c ; https://www.its.caltech.edu/~zuev/papers/RareEventSim.pdf |
| X032-P04. 배치 비중·공동분포·노출 수집; 없으면 조건부 시험만, 0회도 상한 보고 | 확률 항등식+실무 위험 평가 | https://itl.nist.gov/div898/handbook/apr/section4/apr451.htm ; https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-staff/guidance-on-the-treatment-of-uncertainties-associated-with-pras-in-risk-informed-decision-making-nu/r1 |
| X032-P05. IS의 경로비·다중 실패모드·원래 분포 혼합; CoV/ESS로 인증 금지 | 도구 문서+계산 명세 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v2611/en/opti_multi_disc/opti_multi_disc_importance_sampling.html ; https://snl-dakota.github.io/docs/7.0.0/users/usingdakota/reference/method-importance_sampling.html ; https://mc-stan.org/loo/reference/pareto-k-diagnostic.html |
| X032-P06. 시간·이벤트·공통환경·계보 및 조건부 미래 검증 후 분할 | 동적 PRA 및 구현 | https://inl.gov/raven/application/ ; https://emrald-docs.inl.gov/validation-cases.html ; https://doi.org/10.1016/j.scico.2019.01.006 |
| X032-P07. 공개 참조 및 정확 소형망에서 MC/IS/splitting 비교, 편향·undercoverage 거부 | 공개 예제+§7 자체 실험 | https://openturns.github.io/otbenchmark/master/auto_examples/reliability_methods/plot_reliability_benchmark.html ; https://openturns.github.io/openturns/latest/auto_reliability/reliability_analysis/plot_subset_sampling.html |
| X032-P08. 임계별 분산비·비용·적중·구간 분리, 속도 홍보를 확률 정확도로 전용 금지 | 산업 인접 수치 | https://arxiv.org/pdf/1611.00582 ; https://blogs.sw.siemens.com/cicv/2024/09/12/redefining-high-sigma-verification-at-dac/ |
| X032-P09. 공유 기준판/시드 군집 기록, 보류 소형망 후 대형판 및 실제 배치 검증 | 독립 증거·수용 계약 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://emrald-docs.inl.gov/validation-cases.html |
| X032-P10. 대용모형 탐색, 스트레스 시험, 확률 인증을 별도 산출물로 보관 | 도구 한계 및 규범 참고 | https://openturns.github.io/openturns/latest/user_manual/_generated/openturns.experimental.ActiveLearningReliabilityAlgorithm.html ; https://www.jorsc.shu.edu.cn/EN/Y2025/V13/I3/750 ; https://www.iso.org/standard/72140.html |
