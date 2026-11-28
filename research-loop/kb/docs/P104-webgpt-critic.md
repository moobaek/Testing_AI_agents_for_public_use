---
id: P104-webgpt-critic
question_id: P104
domain: common-engine
source: webgpt-critic
title: 석고 가습 뒤 탈착 시 수분 이력의 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 첫 가습 종료점 이외 탈착·열결합 미검증
---
# P104 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P104 반대 증거 연구 — 습도 반전 이후 석고 탈습을 정확히 예측한다는 주장은 어디서 무너지는가

조사일: 2026-11-29 (한국 시간). 일반 채팅에서 GitHub 원문 열람, 공개 웹 검색, 학술지·연구기관 원문 확인 및 별도 수치 시험을 실시했다. Deep Research 미사용.

## 0. 판정과 조사 범위

**판정: 이력 모델을 연구 후보로 두되 기본 모델로 자동 승격하지 않는다. 현재 증거는 석고 탈습의 물리적 이력 현상 자체를 부정하지 않지만, 이력 구현의 복잡성이 실제 반복 질량 및 제품 온도 예측을 안정적으로 개선한다는 보편 명제를 지지하지 않는다.**

선행 일반 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md (읽은 blob SHA f9c8b49af5f4a7a0bccbbcf426fbb80f547f31df). 해당 보고서는 Saskatchewan 단일 가습–탈습 자료, H1 스캐닝 용량 모델, 열·수분 전달식 및 예제 비교를 이미 제공했다. 여기서는 그 개요를 반복하지 않고 다음 반증을 다룬다.

| 반대 명제 | 근거의 성격 | 판정 |
|---|---|---|
| 이력을 생략하면 반드시 큰 오차가 생긴다 | 12.5 mm 석고판 모델의 좁고 안정적인 RH 순환에서 평균 등온선이 이력 모델과 근접; 평균 이동 시 차이가 커짐 | 조건부 반례. 실험에 의한 모든 모델의 동등성 입증은 아님. https://doi.org/10.1016/j.buildenv.2008.05.006 |
| 한 주 흡습 곡선으로 반대 가지를 계산하면 충분하다 | 여러 다공질 건축재의 실측 비교에서 추가 조건이 필요 | 반대 증거. 직접적인 모든 석고 시료 검증은 아님. https://doi.org/10.1016/j.buildenv.2025.112695 |
| 스캐닝 모델이면 다중 반전에서도 질량 기억이 올바르다 | 시멘트계 재료의 경험식에서 pumping 오류; 석고용 후보 식 자체에 대한 이번 수치 반례 | 구조적 위험 확인, 석고의 실제 반전 응답과 비교는 미완료. https://doi.org/10.1016/j.cemconres.2013.12.008 |
| 표준 시험·동일 재료명만으로 입력 계수를 이전할 수 있다 | 석고판 14개 시험실의 수증기 투과성 불일치, 건조 조건에 따른 질량 기준 변화 | 실측 반례. https://doi.org/10.1016/j.ijheatmasstransfer.2010.07.020 ; https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf |
| 질량 적합이 온도 극값 시각 적합을 의미한다 | 선행 일반 보고서의 독립 Python 예제에서 두 지표가 함께 개선되지 않음 | 반증 가능한 별도 두 가설. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md |
| 시험실 반복 MBV가 제품·설비의 잔류 수분을 결정한다 | 소형 시편 시험과 전체 벽체 모사의 결과가 불일치 | 전이 반례, 단 실제 전체 벽체 관측이 아닌 시뮬레이션과의 비교. https://doi.org/10.1016/j.conbuildmat.2020.119033 |
| 원자료가 충분하여 다주기 제품온도·질량 맹검을 수행할 수 있다 | 공개 논문과 저장소 검색 | 동기화된 동일 석고 시편의 다중 주기 제품 내부 T·질량 수치 원자료, 명시적 재사용 권리: not found. |

프로젝트의 기존 37점 시험은 첫 가습 종점 RMSE 0.832 g, 내부 자체 평가 65/100, 불확도·계측 피드백 4/10, 독립 정확도 인정 0건이라는 제공된 내부 감사 정보다. 원자료 37점과 Saskatchewan 부록의 동일성은 not found. 프로젝트 코드와 실제 FMU는 이번 조사에서 실행하거나 열람하지 않았다. 이들 수치의 출처는 프로젝트 02-COMMON-ENGINE-BRIEF.md(2026-11-28 작성, 11-23 감사) 및 위 일반 보고서이며 외부 연구 성과가 아니다.

범위: 경화 이수석고, 석고 플라스터, 종이 피복 석고판의 비응축 수증기 교환. 탈수 반응·초기 슬러리 자유수·염 첨가 시편은 일반화 실패의 경계 사례로만 사용. 건축 분야의 사례가 공장 제품의 검증을 대신하지 않는다. 문헌에서 실험 결과, 저자 계산, 공식 문서의 모델링 관행, 이번 자체 계산 및 권고를 구분한다. 재현에 필요한 문헌 계수는 기존 보고서의 출처를 다시 명시하되 신규 출처 위주로 구성했다.

## 1. (a) 무엇을 반증하려는가: 질량 감소와 '탈습'은 동의어가 아니다

### 1.1 관측 단위와 측정 방정식

시편 i(재료 로트, 건조 프로토콜, 표면 마감, 노출면, 기하와 센서 위치 고정), 실험 run r, 습도 주기 k를 식별한다. 의사결정 대상은 반전 시점 이후의 교환 가능한 물의 질량 및 제품 내부 온도이며, 다음 공급 조건 또는 종료 시각을 선택하는 데 쓴다. 건량 기준을 쓰는 표준: ISO 12571:2021 제3판(흡습 물성의 정의·시험 및 계산 절차) https://www.iso.org/standard/79595.html .

비판적 관측 방정식(본 보고서 제안):

$$
m_{\rm bal}(t)=m_{s,0}+m_{\rm exch}(t)+\Delta m_{\rm chem}(t)+b_m(t)+\epsilon_m(t)
$$

$$
u_{\rm exch}(t)=m_{\rm exch}(t)/m_{s,0},\qquad
m_{\rm exch}=\int_V w(\mathbf x,t)dV .
$$

m_bal은 저울의 질량 표시값(kg), m_s,0은 기준 화학상과 비수분 구성물을 보존한 기준 질량(kg), m_exch는 교환 가능한 물(kg), Δm_chem은 결정수 등 기준상의 질량 변화(kg), b_m은 저울 영점·부력·장치의 시간 변화 등 관측 편향(kg), ε_m은 기타 관측 오차(kg), w는 제품 단위 겉보기 체적당 교환 가능한 수분(kg/m³), V는 m³이다. 이 식은 관측량을 분해한 회계식이지 모든 항을 저울 하나로 식별할 수 있다는 의미가 아니다. Wilkes 등은 초기 건조가 석고의 결정수를 손실시키거나 흡착수를 남길 수 있음을 보여 준다. 출처: Wilkes, Atchley, Childs (2004), Buildings IX, https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf .

온도 기록도 별도로 모델링한다. 예를 들어 센서 일차 지연 모델은

$$
\tau_s\dot T_{\rm obs}+T_{\rm obs}=T(\mathbf x_s,t)+b_T(t)+\epsilon_T(t)
$$

로 둘 수 있다. T는 K, τ_s는 s, x_s는 센서 좌표(m), b_T와 ε_T는 K 단위의 편향·오차. 이는 검증을 위해 제안하는 관측 모델이며 해당 석고판 실험의 센서 응답시간 실측값은 not found. 챔버 온도 T∞를 제품 온도 T(x_s)로 이름만 바꿔 맞추지 않는다. Saskatchewan 실험의 두 깊이 측정 근거: James, Simonson, Talukdar, Roels (2010), International Journal of Heat and Mass Transfer 53, 3638–3654, https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; 학위논문 Appendix B https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c .

### 1.2 반전이 무엇의 반전인지 명확해야 한다

$$
\phi=RH/100,\qquad p_v=\phi p_{\rm sat}(T),\qquad
j_{in}=\beta_p(p_{v,\infty}-p_{v,s}) .
$$

φ는 무차원, p_v는 Pa, β_p는 kg/(m²·s·Pa), j_in은 kg/(m²·s), 양수는 제품 방향. 공급 RH 하강은 공급 수증기압의 하강과 동치가 아니며, 공급 수증기압 하강도 모든 셀의 순수분 감소와 동치가 아니다. 미분하면

$$
\dot p_v=p_{\rm sat}\dot\phi+\phi p'_{\rm sat}\dot T .
$$

온도 증가 항이 음의 RH 변화 항을 능가하면 RH가 감소하면서도 p_v가 상승한다. 이는 ASHRAE Handbook—Fundamentals 2017 SI, Chapter 1의 psychrometrics 관계 및 위 플럭스 식으로부터의 직접 유도다. https://handbook.ashrae.org/handbooks/f17/si/F17_Ch01/f17_ch01_si.aspx ; 열·수분 보존식 근거 https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf .

따라서 이벤트를 (i) 설정 RH 반전, (ii) 계측 p_v 반전, (iii) 표면 플럭스 부호 전환, (iv) 국소 저장 상태 변화 방향 전환으로 분리한다. 국소 이력 갱신을 (i)로 일괄 수행하는 것은 반증 대상이다. 결정 시각 t_r에 허용되는 정보는 t≤t_r의 계측, 사전 독립 물성, 초기 이력과 예정 공급 명령 또는 경계 예측뿐이다. 미래 실측 경계를 입력한 모델 검증과 실제 설정값 예측을 구별한다(설계 제안).

## 2. (b) 반증 1: 복잡한 스캐닝 곡선이 단순 모델을 항상 이기는 것은 아니다

### 2.1 평균 등온선이라는 강한 기준 모델

Kwiatkowski, J., Woloszyn, M., Roux, J.-J. (2009), Building and Environment 44(3), 633–642, §6 및 Figs. 11–15, https://doi.org/10.1016/j.buildenv.2008.05.006 ; 공개 저자 원문 사본 https://www.academia.edu/17420519/Modelling_of_hysteresis_influence_on_mass_transfer_in_building_materials .

- 논문의 12.5 mm 석고판 수분 전달 모사에서는 45↔55% RH의 안정적인 사인 변화 후, 주 흡습·탈습 등온선의 평균을 쓰는 모델이 이력을 포함한 결과와 근접했다.
- 45↔55%에서 다음 주 40↔50%로 중심 RH를 변경하면 평균 모델과 이력 모델의 차이가 발생했다. 해당 논문은 약 1주의 안정화 과정도 설명한다.
- 논문의 불확도 민감도 결과는 약 6% 수준의 계산 결과 변동을 보고한다. 이 숫자는 그 설정의 민감도이지 보편적 측정 신뢰구간이나 석고 탈습 허용오차가 아니다.

이 연구는 모델 간 수치 비교를 포함하며, 모든 조건에서 이력 모델의 물리적 불필요성을 실측으로 증명한 논문이 아니다. 하지만 기존 P104의 기준 B가 주 흡습식만 쓰기 때문에 H1에게 유리한 기준이 될 수 있다는 지적은 직접적이다.

$$
w_{\rm mean}(\phi,T)=\tfrac12[w_a(\phi,T)+w_d(\phi,T)].
$$

w_a,w_d,w_mean은 kg/m³, φ는 RH 분율, T는 K. 양쪽 가지 사이에 실제 평형 상태가 존재한다고 가정하면 중간값의 최대 절대 저장오차는

$$
\sup_{w\in[w_a,w_d]} |w-w_{\rm mean}|=\tfrac12(w_d-w_a).
$$

이것은 구간에서의 최소최악절대오차 해이며 (이번 유도), 시간 응답 또는 수분 플럭스 오차의 상한은 아니다. 이력의 간격이 제품 허용오차보다 작고 반전 빈도가 낮은 구간에서 복잡한 모델이 유의한 개선을 못 할 수 있는 명확한 이유다.

Fraunhofer의 WUFI 공식 기술문서 Details: Moisture Storage Function은 이력이나 등온선 온도 의존성을 무시하는 단순화 및 필요 시 평균 등온선 사용을 설명한다. https://wufi-wiki.com/mediawiki/index.php/Details:MoistureStorageFunction . 이는 특정 구현의 관행 근거이며 우리 공정에서 검증된 사실은 아니다. 역으로, WUFI와 일치한다는 것만으로 실제 이력 예측의 정확도가 입증되지 않는다.

### 2.2 직접적인 낮은 이력 또는 과대예측의 보고

Xie, Yue; Xie, Jingchao; Bai, Lu; Wang, Jingwen; Liu, JiaPing (2025), Construction and Building Materials 495, 143221, https://doi.org/10.1016/j.conbuildmat.2025.143221 . 일반 보고서에도 인용된 연구이나 반대 방향의 초록 결과만 추린다. 세 석고계 광물 재료에서 저습 영역의 높은 가역성, 약 세 번의 주기 이후 안정화 경향을 보고한다. Independent Domain Model의 흡착용량 예측 편차는 −5%~43%, Thermodynamic Model은 −10%~8%로 보고됐다. 연구의 구체적인 분모·케이스별 편차 정의, 시편별 정확한 RH 범위·온도, 원자료 및 전문은 접근 제한으로 not found. 따라서 이 범위는 초록이 명시한 상대 편차에 한하며 우리 모델의 오차 한계로 사용하지 않는다.

별도의 제품에서 반대 사례: Yang, Z., Zhang, W., Lin, X., Xiong, Q., Jiang, Q. (2023), Building and Environment 229, 109962, https://doi.org/10.1016/j.buildenv.2022.109962 . 연구는 LiCl 첨가량 1–8%의 석고 복합재에서 해당 일·주 단위 변동 실험의 반복 흡·탈습 이력이 없다고 보고하는 동시에 과량 염 첨가 시 탈습 방해 가능성을 지적했다. 약 4%의 첨가비와 0.16 kg/kg 용량이 보고되었지만, 공개 초록에서 상세 건량 기준 및 RH·온도 프로파일은 not found. 이 값은 순수 석고에 전이 금지; 재료 카드의 첨가물에 따라 이력 필요성이 달라질 수 있다는 반례로만 사용한다.

### 2.3 한쪽 주곡선에서 다른 주곡선을 복원할 수 있다는 가정

Zhu, Z., Li, Y., Hu, P., Janssen, H., Feng, C. (2025), Building and Environment 272, 112695, https://doi.org/10.1016/j.buildenv.2025.112695 . 다섯 다공질 건축재의 실측 저장곡선과 문헌의 세 재료를 사용해 Mualem II-1(한쪽 곡선 입력)과 개선 Feng & Fredlund(한 곡선과 반대쪽 두 점 입력)를 비교했다. 추가 관측이 있는 후자가 더 나았지만 여전히 오차가 있었고, 온도에 따른 이력 변화는 시험에서 제외했다. 플라스터 모르타르를 포함하나 P104의 석고판과 동일 조성임은 not found. 각 계수의 석고 전이 범위도 not found.

**우리 결론:** 주 흡습 37점만 가지고 주 탈습, 중간 반전, 고차 이력, 비등온 저장 물성을 전부 복원하는 함수는 독립 정보 없이 식별되지 않는다. CAD나 많은 흡습점이 그 빈자리를 채울 수 없다. 실측 주 탈습과 부분 반전 최소 한 세트 이상을 요구하고, 그중 일부를 보정하지 않는 holdout으로 예약한다. 몇 점이면 모든 공정에서 충분한지: not found.

## 3. (b) 반증 2: 한 차례 반전은 잘 맞지만 반복되면 pumping 오류가 나타날 수 있다

### 3.1 문헌에서 알려진 구조적 실패

Zhang, Z., Thiéry, M., Baroghel-Bouny, V. (2014), Cement and Concrete Research 57, 44–60, https://doi.org/10.1016/j.cemconres.2013.12.008 ; 공개 저자 원고 https://nanocem.org/wp-content/uploads/2022/03/A_review_and_statistical_study_of_existing_hysteresis_models_for_cementitious_materials.pdf . 시멘트계 실측 자료와 여러 이력식을 비교한 연구에서 일차 스캐닝 곡선의 성능은 비슷한 경우가 많으나, 경험적 모델은 2차 이상 루프에서 pumping 오류를 보였다. 주 가지 하나로 반대쪽을 추정하는 방법도 충분하지 않다는 결과다. 석고에 이 수치 오차를 그대로 이전할 수 없지만, 고차 반전 검증의 필요성을 지지한다.

Scarfone, R., Wheeler, S.J., Lloret-Cabot, M. (2022), Geomechanics for Energy and the Environment 30, 100224, https://doi.org/10.1016/j.gete.2020.100224 ; 기관 공개 원고 서지 https://eprints.gla.ac.uk/227193/ . 불포화 토양 모델에서 순환 시 스캐닝 곡선이 주 가지 밖으로 벗어나는 artificial pumping 문제와, 반전점을 모두 기억해 루프를 닫도록 강제할 때 나타나는 한계(실제 루프가 닫히지 않을 수도 있음, 메모리 부담)를 논의했다. 이는 토양 수리학의 근거이며 석고 수증기 등온선의 계수 출처가 아니다.

즉 두 극단이 모두 틀릴 수 있다. 무조건 루프가 닫혀야 한다는 가정은 실제 재료의 초기 비평형·비가역 변화를 배제할 수 있고, 모든 잔류가 진짜 이력이라는 가정은 모델의 인공 drift를 허용한다. 둘을 구별할 수 있는 실험이 필요하다.

### 3.2 실제 수행한 신규 수치 반례: H1 구성식만 분리하여 중첩 루프를 검사

아래 계산은 일반 보고서의 H1 후보를 동일 수치로 가져오되 전체 열·수분 PDE를 풀지 않는 별도 구성식 시험이다. 온도 일정, 국소 평형을 가정하고 각 단계에서 φ를 준정적으로 직접 지정한다. 이 계산은 실험이 아니며 '실제 석고의 잔류량이 오류'라고 단정하지 않는다.

입력(기존 보고서에서 이미 제시된 출처): Van Belleghem et al. (2010), Building and Environment 45, 2485–2496, https://doi.org/10.1016/j.buildenv.2010.05.011 ; 공개 원고 https://backoffice.biblio.ugent.be/download/1095336/6745251 ; Goossens (2003), Eindhoven University of Technology 박사학위논문 §6.6, 식 6.6.3–6.6.4, https://doi.org/10.6100/IR571306 .

$$
w_a=\frac{\phi}{a\phi^2+b\phi+c},\quad
(a,b,c)=(-0.81655,0.85157,0.011176)\ {\rm m^3/kg}
$$

$$
w_d=A_d(1-\ln\phi/B_d)^{-1/C_d},
\quad A_d=13.91382\ {\rm kg/m^3},\quad B_d=0.079139,\quad C_d=1.944272 .
$$

B_d,C_d는 무차원. ξ_a=dw_a/dφ, ξ_d=dw_d/dφ는 kg/m³ per RH fraction. 상대적 이력 상태 s=(w−w_a)/(w_d−w_a). 다음 식에서 γ_a=γ_d=γ=0.43(선행 일반 보고서의 전이 가정, 석고용 독립 실측 계수 아님):

$$
\frac{dw}{d\phi}=
\begin{cases}
s^2\xi_d+\gamma(1-s)^2\xi_a & \dot\phi<0,\\
\gamma s^2\xi_d+(1-s)^2\xi_a & \dot\phi>0 .
\end{cases}
$$

초기 w=w_a(0.33). RH 경로는 33→75→45→65→45→65→45→75→33%로 고정했다. 33–75% 범위는 Michael 부분 탈습표의 33–79.5% 내부지만 모든 중첩 경로 실측이 존재한다는 뜻은 아니다. 적분은 SciPy solve_ivp(RK45), rtol=1e−10, atol=1e−12 kg/m³, 최대 φ 적분 간격 0.002, RHS 평가 시 s를 [0,1]로 제한했다. RH가 독립변수인 구조 시험이라 실제 초 단위 시간, δ_p, T 극값은 출력하지 않는다.

| 경로 순번 | RH % | H1 w (kg/m³, γ=0.43) | 해석 |
|---:|---:|---:|---|
| 0 | 33 | 1.623442 | 주 흡습 초기 |
| 1 | 75 | 3.936096 | 큰 반전 시작 |
| 2 | 45 | 3.189219 | 첫 안쪽 저습점 |
| 3 | 65 | 3.638898 | 안쪽 고습점 |
| 4 | 45 | 3.224802 | 동일 RH 재방문 1 |
| 5 | 65 | 3.665665 | 안쪽 고습점 재방문 |
| 6 | 45 | 3.244090 | 동일 RH 재방문 2 |
| 7 | 75 | 4.299533 | 큰 고습점 복귀 |
| 8 | 33 | 3.106065 | 처음 RH 복귀(초기 주곡선과 달라짐) |

계산: 내부 저습 루프의 w 차이는 +0.035583, +0.019288 kg/m³. 큰 고습점 복귀의 차이는 +0.363437 kg/m³. 동일 RH에서 w가 다르다는 사실 자체는 이력의 정상적인 성질일 수 있다. 비판의 핵심은 이 후보가 return-point memory(중첩 반전에서 이전 끝점 복귀)를 구조적으로 보장하지 않는다는 점이다. 물리적으로 닫히는 루프가 실제 시편에서 관측되면 그 조건에서 이 모델을 탈락시킬 수 있다.

γ 민감도(아래 값은 전부 이번 계산이며 허용되는 γ의 실측 범위가 아님):

| γ (무차원) | 45% 첫 재방문 차이 kg/m³ | 다음 45% 재방문 차이 kg/m³ | 75% 복귀 차이 kg/m³ |
|---:|---:|---:|---:|
| 0.20 | −0.032114 | −0.013805 | +0.352450 |
| 0.43 | +0.035583 | +0.019288 | +0.363437 |
| 0.80 | +0.114653 | +0.089846 | +0.245110 |
| 1.00 | 약 0 | 약 0 | 약 0 |

γ=0.43에서 rtol 1e−6, 1e−8, 1e−10, 1e−12로 각각 반복한 차이들은 위 여섯 자리 반올림 결과에서 동일했다. 따라서 이 계산의 특정 nonclosure는 적분 허용오차만 작게 해도 사라지지 않는다(공간 격자나 시간 적분 수렴 검증을 한 것은 아니다). γ=1에서 양쪽 RHS가 동일한 식으로 축소되므로 이 경로의 해가 되돌아오는 현상은 예상 가능하며, γ=1이 실제 재료에 더 적합하다는 증거는 아니다.

재현 코드(직접 실행한 구성식 시험, Python NumPy/SciPy):

~~~python
import numpy as np
from scipy.integrate import solve_ivp

def curves(phi):
    a, b, c = -.81655, .85157, .011176
    den = a*phi**2 + b*phi + c
    wa = phi/den
    da = (c-a*phi**2)/den**2
    q = 1-np.log(phi)/.079139
    wd = 13.91382*q**(-1/1.944272)
    dd = wd/(1.944272*.079139*phi*q)
    return wa, wd, da, dd

def run(seq, gamma=.43, rtol=1e-10):
    w = curves(seq[0])[0]
    values = [w]
    for x0, x1 in zip(seq, seq[1:]):
        def rhs(x, y):
            a,d,ap,dp = curves(x)
            s = np.clip((y[0]-a)/(d-a), 0, 1)
            if x1 < x0:
                return [s*s*dp + gamma*(1-s)**2*ap]
            return [gamma*s*s*dp + (1-s)**2*ap]
        sol = solve_ivp(rhs, (x0,x1), [w], rtol=rtol,
                        atol=rtol/100, max_step=.002)
        assert sol.success
        w = sol.y[0,-1]
        values.append(w)
    return np.asarray(values)

seq = [.33,.75,.45,.65,.45,.65,.45,.75,.33]
for g in [.2,.43,.8,1.]:
    v = run(seq, g)
    print(g, np.round(v,6),
          v[4]-v[2], v[6]-v[4], v[7]-v[1])
for tol in [1e-6,1e-8,1e-10,1e-12]:
    v = run(seq,.43,tol)
    print(tol,v[4]-v[2],v[6]-v[4],v[7]-v[1])
~~~

신규 구조 시험은 동일 후보의 완전한 PDE 구현과 동일하지 않으며 기존 연구의 수치 결과를 독립 재현한 것이 아니다. 실제 공통 엔진의 구현이 이 수식을 사용하는지도 확인되지 않았다. 정확한 실험 루프 폐합 오차 허용폭과 온도 의존 γ에 관한 자료는 not found.

### 3.3 이력 없는 동적 모델도 잔류 질량을 만들 수 있다

기존 보고서에서 D_k(저습 종료점 간 차이)를 이력 성능의 주요 지표로 삼았다. 그러나 비평형 확산·경계 시간상수만으로도 동일한 현상을 낼 수 있다. 다음은 그 논리적 대조 모델(이번 자체 유도)이다.

$$
\dot m=(M_{\rm eq}(\phi,T)-m)/\tau.
$$

m 및 M_eq는 교환 가능한 물의 질량(g), τ는 s. 고습 기간 t_H, 저습 기간 t_L에서 평형 목표 질량 M_H, M_L 및 시간상수 τ_H,τ_L를 각각 일정하다고 가정한다. a=e^{-t_H/\tau_H}, b=e^{-t_L/\tau_L} (무차원). 저습 종료 질량 m_k에서 다음 저습 종료 질량은

$$
m_{k+1}=abm_k+b(1-a)M_H+(1-b)M_L.
$$

$$
m_*=\frac{b(1-a)M_H+(1-b)M_L}{1-ab},
\quad D_k=m_{k+1}-m_k=(1-ab)(m_*-m_k).
$$

a,b∈(0,1)에서는 m_k→m_*이고 D_k→0이다. 반전 기억을 전혀 사용하지 않는데도 초기 조건에 따라 양 또는 음의 drift가 발생한다. 예: M_L=1 g, M_H=3 g, a=b=0.5, m_0=1 g이면 다음 질량들은 1.5, 1.625, 1.65625 g이며 D=+0.5,+0.125,+0.03125 g/cycle. 초기 과도 구간의 양의 잔류 및 수차례 반복 후 안정은 이력만의 증거가 아니다. 이 수치는 실제 석고 측정값이 아닌 반례용 가상 값이다.

국소 평형 가정에 관한 원 연구: Kumaran, M.K., Normandin, N. (2004), IEA Annex 41 Subtask 2 NRC 기술자료 A41-T2-C-04-11, https://bwk.kuleuven.be/bwf/projects/annex41/protected/data/NRC%20May%202004%20Paper%20A41-T2-C-04-11.pdf . 국소 즉시 평형 가정을 질문하고 비평형 속도식 후보를 제시한 보고서이다. 위 일차 예제의 파라미터를 실험에서 식별했다는 뜻은 아니다.

## 4. (b,c) 반증 3: 온도 연성·습도 의존 전달 계수의 잘못된 식별

### 4.1 국소 평형과 전달·저장 계수의 혼동

Kumaran & Normandin (2004), 앞서 명시한 NRC 기술자료 식 (1)–(2) 및 Appendix A5에서 흡습을 다음 경험식으로 기술했다.

$$
u(t)=u_e St/(1+St),\qquad t/u=1/(u_e S)+t/u_e.
$$

u,u_e는 kg/kg(초기 건조 조건의 흡습량 및 평형값), S는 시간의 역수. A5의 1/2 inch 석고판, 측면 왁스 밀봉, 68.5% RH에서 S=2.22 h⁻¹, u_e=0.0079 kg/kg, 선형화 회귀 r²=0.9998이다. 이로부터 반량 도달시간 1/S=0.45045 h(약 27.0 min)를 계산할 수 있다. 이 계수는 한 가지 흡습 시험의 겉보기 시간상수이며, 일반화된 석고 탈습 k, 내부 미시적 확산계수 또는 실제 공장 유량 조건의 상수가 아니다. 해당 석고 시편의 별도 탈습 계수 수치 및 paired T trace: not found. 논문의 탈습 속도 가설을 그 흡습 계수 하나로 검증했다고 주장하지 않는다. 출처: https://bwk.kuleuven.be/bwf/projects/annex41/protected/data/NRC%20May%202004%20Paper%20A41-T2-C-04-11.pdf .

위 연구의 높은 r²는 선형화된 흡습 관측을 설명하는 정도다. 보정에 쓴 흡습 곡선을 다시 평가하여 새로운 탈습 반전을 검증하는 것은 자료 누설이다.

공간 전달에 대한 등온·국소 선형화:

$$
\xi\partial_t\phi=\delta_p p_{\rm sat}\nabla^2\phi,\quad
D_{\rm eff}=\delta_p p_{\rm sat}/\xi,\quad
Fo=D_{\rm eff}t/L^2,\quad Bi_m=\beta_p L/\delta_p .
$$

ξ=∂w/∂φ는 kg/m³, δ_p는 kg/(m·s·Pa), D_eff는 m²/s, L은 m, Fo와 Bi_m은 무차원. 표면/내부 물질전달의 경쟁을 보는 유도식이며, 상수 ξ 및 δ_p, 액상 플럭스 없음, 일정 T의 국소 모델에 한한다. 보존식과 경계식 근거: Künzel (1995), Simultaneous Heat and Moisture Transport in Building Components, Fraunhofer IRB Verlag, §§2–3, https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf ; James et al. https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 .

작은 Bi_m 영역에서는 외부/피복 저항이 중요한 제한이 될 수 있다. 큰 Bi_m에서도 D_eff를 동일하게 만드는 δ_p와 ξ의 여러 조합이 존재한다. 총 질량 진폭 및 지연은 저장 및 전달 모두에 민감하므로, 유한체적을 미세화하거나 스캐닝 계수를 추가한다고 계수 식별이 저절로 해결되는 것은 아니다.

독립적인 확인: Roels, S. 및 공동연구자 (2005/2006), Hygric buffering capacities of uncoated and coated gypsum board, Montreal conference / Research in Building Physics and Building Engineering (2006 proceedings 표기), https://research.tue.nl/p/en/research-outputs/hygric-buffering-capacities-of-uncoated-and-coated-gypsum-board ; 공개 논문 사본 https://www.researchgate.net/publication/239849873_Hygric_buffering_capacities_of_uncoated_and_coated_gypsum_board . 피복 시편의 반전 모델링에서 수분 상태에 따른 투과 저항과 이력의 결합을 고려할 필요가 있음을 논의했다. 이 연구는 Annex 41 연구 계통으로 기존 Saskatchewan/공동시험 자료와 완전히 독립이라고 세지 않는다. 공개 원문과 기관 서지의 연도 표기가 달라 둘 다 표기하였다.

### 4.2 습도 의존 μ와 수분 의존 μ는 같지 않다

같은 φ에서 w_a≠w_d라면 μ=μ(φ)와 μ=μ(w) 가설의 예측이 달라질 수 있다. 다음 실험을 분리한다: 동일 φ·T의 두 가지 이력에 대해 투과계수를 독립 측정. 이력 용량만 바꾸고 μ(φ)를 고정한 H1과, 실제로 분리 측정한 μ(w,T,H)를 사용한 H1T를 비교한다(본 보고서 제안). Roels 등 논문에서 지적한 도장 후 투과 저항 해석이 이 구분의 근거다. https://www.researchgate.net/publication/239849873_Hygric_buffering_capacities_of_uncoated_and_coated_gypsum_board .

지표:

$$
r_\delta(\phi,T)=
\frac{\delta_{p,d}(\phi,T)}{\delta_{p,a}(\phi,T)} .
$$

r_δ는 무차원. 1인지의 확인은 해당 시료의 독립 투과 시험으로만 가능하다. 석고 제품에 대한 보편적인 r_δ 수치 범위: not found. 1로 두는 것은 시험할 가정이지 확립된 물리법칙이 아니다.

### 4.3 온도 극값은 단순한 이력 진단값이 아니다

열수지를 한 열용량에 축약한 대조 가설:

$$
C\dot T=G(T_\infty-T)+q_{\rm sorp}\dot m_{\rm exch},
$$

C는 J/K, G는 W/K, q_sorp는 J/kg, m_exch는 kg, T는 K, t는 s. q_sorp>0이고 흡습률이 양일 때 발열로 정의한다. 실제 공간 전달에는 전도, 수증기 플럭스, 경계열 교환 등을 포함해야 하며 이것은 감열 근사에서 유도한 대조 구조다. Künzel (1995) 식 51–52 https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf .

내부 극값에서는 다음 관계가 성립한다(대조 모델의 미분식으로부터 직접 유도).

$$
G(T(t_e)-T_\infty(t_e))=q_{\rm sorp}\dot m_{\rm exch}(t_e).
$$

즉 이력 모형으로 질량 진폭을 맞춰도 경계 T, G, C, q_sorp, 질량 변화율 및 센서 지연을 맞추지 않으면 t_e를 맞출 이유가 없다. 흡습 중 외기가 냉각되면 온도 최고값이 흡습 최대점보다 앞서거나 해당 구간에 내부 극값이 없을 수 있다. 이런 경우에는 극값을 구간 끝점에 강제 배정해 정밀한 타이밍 점수를 계산하지 않는다.

Cascione, Maskell, Shea, Walker (2021), Journal of Building Engineering 34, 101890, https://doi.org/10.1016/j.jobe.2020.101890 는 RH와 온도의 동시 변화에서 등온 MBV가 적절치 않음을 실험적으로 지적했다. 이는 선행 보고서가 사용한 자료로서, 이곳에서는 극값 비교의 교란 요인만 강조한다.

Cascione et al. (2020), Applied Sciences 10, 7665, https://doi.org/10.3390/app10217665 의 해석해에는 반무한체 가정이 들어가며, 저자는 주기적 침투깊이가 두께의 절반 미만일 때 사용하도록 제한했다. 이를 점검하는 상수계수 선형 확산의 침투깊이 식은

$$
\ell_p=\sqrt{2D_{\rm eff}/\omega}=\sqrt{D_{\rm eff}P/\pi}
$$

로, ω(rad/s), P(s), ℓ_p(m)이다. 임의 두께·주기의 제품에 그 해석해를 이식하는 것은 반증 대상이다. 또한 논문의 δ_v^0=2.828×10⁻⁶ m²/s(§4.2.1)는 수증기 농도 기준의 기체 확산계수이고, 위 저장 용량으로 나눈 D_eff나 압력 기준 δ_p와 같은 수치가 아니다. 이 세 항을 단위 없이 같은 '확산계수'로 연결하면 안 된다.

비등온 석고 고유 스캐닝에서 ξ_T=∂w/∂T (kg/(m³·K))와 흡착 초과열(q_sorp−L_v, J/kg)의 독립 측정 함수 및 신뢰 가능한 범위: not found. 온도와 열 플럭스 보정만 실시했다고 해서 비등온 저장 곡선까지 검증되었다고 인정하지 않는다.

## 5. (c) 계측·계수 재현 실패: 표준을 따랐다는 말만으로는 충분하지 않다

### 5.1 건조 기준 질량이 화학상까지 바꾸는 직접 반례

Wilkes, K.E., Atchley, J.A., Childs, P.W. (2004), Buildings IX, ASHRAE, Effect of Drying Protocols on Measurement of Sorption Isotherms of Gypsum Building Materials, https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf . 당시 ASTM C1498-01의 석고 건조 온도는 40±2°C였으나 건조 RH를 명시하지 않았다고 설명한다. 후속 연구: Wilkes, Atchley, Childs, Desjarlais (2007), ASTM STP, pp.45–54, https://impact.ornl.gov/en/publications/effects-of-drying-conditions-phase-transformations-and-carbonatio/ . 과거 표준판의 결과를 최신판 규정과 혼동하지 않는다.

| 해당 실험 조건 | 관찰 | 전이 금지 사항 |
|---|---|---|
| 40°C, 약 0.2% RH, 건조공기 | 결정수 손실 | 온도만 보고 화학상 불변 판정 금지 |
| 40°C, 11–12% RH, 통풍 오븐 | 흡습 수분이 충분히 제거되지 않음 | 일정 질량이 곧 참 건량이라는 가정 금지 |
| 23°C, 약 0.5% RH, 30일 | 해당 실험에서 결정수 손실이 없었음 | 모든 석고 제품의 안전한 건조 프로토콜이라고 일반화 금지 |
| 석고판 코어, 통풍 65°C/3.5% RH, 약 19일 성장 | 질량손실 12.9%, 반수석고 변화와 일치 | 수증기 흡착 탈습 계수로 적합 금지 |
| 이후 103°C/0.8% RH, 1일 추가 | 최종 약 17% 질량손실, 무수석고 변화 | 일반 수분 탈습으로 통합 금지 |

모든 행의 근거: Wilkes et al. (2004), Fig.7–9 및 결론, 위 ORNL URL. 시료마다 온도, 수증기압, 시간, 초기 화학상이 다르므로 이를 일반 반응 개시온도로 등록하지 않는다.

기준 건량을 실제 m_d 대신 m'_d=m_d(1+e)로 썼을 때, 건량 기준 u=(m−m_d)/m_d와 u'의 차이는

$$
u'=\frac{u-e}{1+e},\qquad u'-u=-\frac{e(1+u)}{1+e}.
$$

e는 무차원 기준질량 상대오차. 자체 유도다. 수분 교환이 작다면 건량의 작은 오프셋이 큰 비율 오차를 낸다. 같은 안정적인 m'_d를 쓰면 절대 질량 차이 m(t_2)−m(t_1)는 이 오프셋을 상쇄하지만, u 환산·저장 초기화 및 제품 목표값은 여전히 편향된다. 측정 중 화학상이 계속 변하는 경우에는 단순 차이도 오염된다.

### 5.2 시험실 내 반복성은 시험실 간 재현성이 아니다

Roels et al. (2010), International Journal of Heat and Mass Transfer 53, 5355–5363, https://doi.org/10.1016/j.ijheatmasstransfer.2010.07.020 . 14개 실험실의 석고판 시험에서 건조 조건에 따른 sorption 오프셋과 표준 컵 시험을 사용했음에도 수증기 투과성, 특히 투습성이 낮은 시편의 넓은 분산을 보고했다. 이는 같은 물성의 참값이 하나라고 전제하고 서로 다른 실험실 수치를 단순 평균하는 것이 위험하다는 직접 사례다.

Feng, C., Janssen, H., Feng, Y., Meng, Q. (2015), Building and Environment 85, 160–172, https://doi.org/10.1016/j.buildenv.2014.11.036 . 대상은 AAC, calcium silicate board, ceramic brick으로 석고는 아니다. 세 번의 반복 시험과 HAMSTAD의 실험실 간 자료를 조합하여 작은 시험실 내 반복 오차에도 큰 시험실 간 오차가 남을 수 있음을 보여 줬다. 이 논문이 인용한 건조 예측을 위한 입력 불확도 수준(등온선 5%, 투과성 20%)은 특정 선행 연구에 관한 논의이며 P104의 사전 합격 기준으로 옮길 수 없다. 독립된 석고 데이터에서의 분산 성분 전부: not found.

우리 계측 설계는 다음 오차 모형을 사전에 설정한다.

$$
y_{l,i,r,k}=\theta+L_l+B_i+R_{l,i,r}+\eta_{l,i,r,k},
$$

y는 같은 물리량(예: μ 무차원 또는 w kg/m³) 단위, L_l은 시험실 차이, B_i는 로트/시편 차이, R은 run 효과, η는 주기·계측 잔차. 각 성분의 독립성은 검증할 가정이다. 독립이라면 총 분산은 각 분산의 합이며, 상관이 존재하면 공분산 항을 포함한다. 시편의 60초 기록을 수천 개 독립 표본으로 계산하지 않는다. 실험실 효과가 없는 단일 실험실 홀드아웃은 타 실험실 전이 검증으로 인정하지 않는다.

### 5.3 신규 보고 계수: 값의 크기가 곧 적용 범위는 아니다

Cascione, V., Maskell, D., Shea, A., Walker, P., Mani, M. (2020), Construction and Building Materials 252, 119033, https://doi.org/10.1016/j.conbuildmat.2020.119033 ; 공개 원고(§5.1, Tables 2–3) https://researchportal.bath.ac.uk/files/204879833/Comparison_of_moisture_buffering_properties_of_plasters_in_full_scale_simulations_and_laboratory_testing_noCorrection_1_.pdf .

| 변수 | 해당 석고 플라스터 보고 값 | 성격과 조건 |
|---|---:|---|
| ρ_d | 890 kg/m³, CoV 0.95% | 해당 연구의 측정 표 |
| μ | 8.37, CoV 4.27% | 무차원 저항계수, 해당 시험 |
| λ | 0.18 W/(m·K), CoV 0.89% | 해당 측정 |
| 공극률, 비열 | 65%, 1150 J/(kg·K) | 저자 문헌 입력, 위 측정의 독립 결과가 아님 |
| 90% RH 수분량 | 약 3.1 mass% | 그 시편의 흡습 결과, 다른 제품에 복사 금지 |
| MBV | 1.60 g/(m²·%RH) | 해당 NORDTEST 시험; 저자들이 다른 연구의 석고 MBV <0.95 사례와 단순 비교를 경고 |

CoV=표준편차/평균×100%로 해석하되 논문 표의 CoV는 해당 측정 분산이며 95% 신뢰구간이나 제품 모집단 범위가 아니다. 위 수치는 일반 보고서의 690 kg/m³ 판재 수치에 대한 별개의 제품 사례다. 범위를 690–890 kg/m³로 등록해 균일 분포에서 추출하거나 서로 다른 μ 측정 조건을 무작위 불확도로 변환하지 않는다. 물성의 온도·함수율 의존 함수와 측정 간 공분산은 not found.

이 연구의 실제 실험과 전체 벽체 시뮬레이션은 석고의 moisture buffering 결과에서 큰 차이를 보였다. 저자들은 수증기 이동과 환기, 벽체 뒷층이 원인일 수 있음을 논의했고 정적 물성 기반의 모사 결과에는 추가 검증이 필요하다고 명시했다. 이것은 실험실 시편에서 얻은 MBV가 공장 재순환 공급·제품 조합으로 그대로 전이된다는 가정의 경고다. 전 산업의 전이 감소율: not found.

## 6. (d) 공개 자료의 재현 가능성에 대한 반대 감사

기존 일반 보고서가 Saskatchewan 단일 주기 질량 및 내부 온도 표를 확인했으므로 여기에 중복 전사하지 않는다. 이번 신규 검색은 gypsum/plasterboard cyclic RH, moisture buffering, sorption kinetics, mass and specimen temperature, datasets, repository, hysteresis pumping, round robin, non-equilibrium sorption 등을 조합해 수행했다.

| 자료 | 실제로 관찰되거나 접근 가능한 것 | 접근·권리와 불가능한 검증 |
|---|---|---|
| Kumaran & Normandin (2004), NRC/Annex 41 A41-T2-C-04-11 https://bwk.kuleuven.be/bwf/projects/annex41/protected/data/NRC%20May%202004%20Paper%20A41-T2-C-04-11.pdf | 석고판 흡습 속도와 회귀, 다른 재료 흡·탈습 실험 | 공개 PDF 열람; 석고판 다주기 제품 T·질량 원자료 및 데이터 재사용 라이선스 not found |
| Roels et al. (2005/2006), Research in Building Physics and Building Engineering, https://research.tue.nl/p/en/research-outputs/hygric-buffering-capacities-of-uncoated-and-coated-gypsum-board ; https://www.researchgate.net/publication/239849873_Hygric_buffering_capacities_of_uncoated_and_coated_gypsum_board | 무도장/도장판의 조화 RH 및 준연속 질량 응답, 저자 FE 비교 | 공개 서지/논문 사본; 제품 T 동기화 시계열, 원시 질량 파일 및 재사용 라이선스 not found |
| Wilkes et al. (2004), Buildings IX https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf | 질량 손실과 건조 오븐 조건별 단계 실험 | 공개 PDF, ©2004 ASHRAE; 해당 그래프를 가역 흡·탈습 다주기 제품 T 검증으로 사용 금지; raw CSV not found |
| Cascione et al. (2020), Construction and Building Materials https://doi.org/10.1016/j.conbuildmat.2020.119033 ; https://researchportal.bath.ac.uk/en/publications/comparison-of-moisture-buffering-properties-of-plasters-in-full-s/ | NORDTEST 소형 시편 질량, 별도의 실내 환경 모사 결과 | 공개 accepted manuscript CC BY-NC-ND. 공개 열람과 독립 raw data 이용권은 별개; 동일 제품 T와 질량의 동기화 원자료 not found |
| Frandsen, K.M., Antonov, Y.I., Møldrup, P., Jensen, R.L. (2025), Materials and Structures 58, 180, https://doi.org/10.1617/s11527-024-02500-0 | 12개 비석고 재료의 연속 DDI 순환, 일부 DVS 대조. 비평형 측정과 평형 측정의 불일치 및 초기 주기/저질량 시편 문제 | open access 논문. 석고 포함 여부는 해당 논문 Table 1에서 부정됨. 이 자료를 석고 시편 검증으로 사용 금지; 석고 동기화 자료 not found |
| Xie et al. (2025), https://doi.org/10.1016/j.conbuildmat.2025.143221 | 초록의 고차 이력·반복 안정 및 모델 간 상대편차 | 전문 및 원자료·명시적 재사용 라이선스 not found |
| Michael (2009), Saskatchewan 공개 학위논문, https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c ; https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf | 한 흡습+탈습 구간에 대응하는 질량·제품 내부 T 수치표, Case 1–5 | 기존 보고서 확인; 논문의 권리 안내가 있으며 자유 재배포로 간주하지 않음. 다주기 동기화 기계판독 raw data 및 라이선스 not found |

DDI의 실패 사례에 대한 보충: Frandsen et al. (2025), Materials and Structures 58, 180, §2.1·3.1–3.3에서 소수의 소수성/권장량 미달 시료의 이상 응답 및 높은 RH에서 DDI와 DVS의 차이를 보고하였다. 예를 들어 장비의 권장 시료 질량 범위 500–5000 mg, 특정 광물울 시료는 205 mg이었다. 목재 및 헴프크리트의 90% RH에서 DDI의 과소 평가가 9–12%로 보고되었지만 **석고 계수가 아니다**. 이 연구를 인용한 이유는 자동화된 곡선이 반드시 평형/신뢰할 수 있는 이력인 것은 아니라는 방법론적 반례 때문이다. https://doi.org/10.1617/s11527-024-02500-0 .

검색된 원자료의 부족은 존재하지 않는다는 선언이 아니다. 이곳의 직접 검증은 단일 가습–탈습 표에 제한되고 장기 모델 시뮬레이션을 장기 실측으로 세지 않는다. 여러 PDF의 페이지 스크린샷 요청은 cache miss로 실패했으며 공개 PDF의 본문 텍스트와 표 추출을 사용했다. 일부 학술지 원문은 403/429로 접근 제한이 있어 공개 저자 원고 또는 출판사 초록을 이용했다. 확인하지 않은 도표 숫자·데이터 라이선스·정확도는 not found로 남겼다. 논문·학위논문 표 전체를 재배포하지 않는다.

## 7. (e) 재현 비교: 선행 결과에 대한 강건성 재판정과 신규 holdout 계약

### 7.1 단일 주기 pseudo-holdout의 반대 해석

기존 보고서의 Python 예제 결과를 새 모델 실행 없이 재분석했다. 데이터: Michael (2009) Appendix B.3/B.4, https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf ; 예측: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md §5.2–5.4. 이 표는 기존 예제의 결과를 부분 인용한 것으로 동일 재료·피복의 완전한 독립 맹검은 아니다.

| 단일 주기 | 관측 종료 질량변화 g | B(주 흡습만) g | H1 g | 절대오차 B→H1 g |
|---|---:|---:|---:|---:|
| 개발 Case 1 무도장 | 8.500 | 0.456 | 4.840 | 8.044→3.660 |
| pseudo-holdout Case 4 아크릴 | 1.300 | 0.793 | 3.010 | 0.507→1.710 |

동일 관측 y에서 B와 H1의 예측 b<h가 고정이면

$$
|h-y|<|b-y|\iff y>(b+h)/2 .
$$

따라서 Case 1의 판정 경계는 2.648 g, Case 4는 1.9015 g이다(직접 계산). 일반 보고서의 질량 변화 불확도 약 ±2 g를 조건부 대칭 경계로 해석하면, Case 1의 관측 범위 [6.5,10.5] g는 모두 경계 위지만 Case 4의 [−0.7,3.3] g는 경계를 가로지른다. Case 4에서 H1이 못하다는 점 추정은 있어도 물리적 열등성이 분명하다는 통계적 결론은 불가하다. ±2 g를 확률구간으로 해석하거나 원문의 합성 불확도에 다시 더하지 않았다.

더 큰 문제: Case 1의 관측 종료점 직전 질량이 −1.1 g(42.26 h), +2.0 g(46.32 h), +8.5 g(47.95 h)로 변했다. 선행 보고서는 이 이상 변동을 삭제하지 않았다. 47.95 h 값 대신 임의로 앞의 질량만 대입하는 것은 비교 시각이 달라지는 부당한 재채점이다. 원 시간축의 실제 RH/T 변동, 저울 로그 및 관측 편향을 확인하기 전 종료점 하나에 과도한 가중치를 두지 않는다. 해당 이상 변동의 물리/장치 원인: not found. 출처: 위 학위논문 및 일반 보고서.

독립적으로 추가되어야 할 기준 M=w_mean은 일반 보고서에서 수치 실행하지 않았고 이번에도 전체 PDE를 재실행하지 않았으므로 점수는 not found. §2.1의 근거로 반드시 다음 비교에 포함한다. H1이 B보다 좋아도 M 또는 동일 자유도의 비평형 Bτ에 이기지 못할 수 있다.

### 7.2 온도 타이밍: '극값이 존재한다'는 전제부터 검사

기존 보고서 §5.4에서 Case 1의 두 깊이(12.5 mm, 25 mm)의 실측 최고/최저 시각은 대표값 4.01/30.27 h, 두 모델 모두 2.68/28.04 h였다. Case 4 25 mm 최저 시각은 관측 대표값 34.14 h, B 30.06 h, H1 28.28 h였다. 이 값은 새 계산이 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md ; 관측 출처 Michael Appendix B.3–4, https://www.collectionscanada.ca/obj/thesescanada/vol1/SSU/TC-SSU-04302009122626.pdf .

실측은 약 2시간 간격으로 제시되고, 온도 불확도 약 ±0.1°C 및 최저값의 동점 관측이 존재한다(동일 논문). 첫 번째 극값 시각을 유일한 참값으로 고정하면 편향을 일으킨다. 이번에 제안하는 검증 지표:

$$
\mathcal E_{k,z}^-=\{t_j\in I^-_k:T_{\rm obs}(t_j)-\min_{t_l\in I^-_k}T_{\rm obs}(t_l)\le U_T\}
$$

$$
d_t(\widehat t,\mathcal E)=\min_{t\in\mathcal E}|\widehat t-t|.
$$

I^-_k는 탈습 단계 시간구간(s), U_T는 교정과 상관관계를 고려해 사전 고정한 온도 구별 허용폭(K), E는 가능한 관측 극값 시각의 집합(s), d_t는 s. 최고값도 부호를 바꿔 동일 적용한다. 이산 관측점으로의 거리는 연속 극값 시간의 정확한 오차가 아니다. 관측 간격과 노이즈를 고려해 구간 검열된 범위를 따로 보고한다. 극값이 경계에만 있거나 진폭이 U_T 이하이면 unresolvable, 즉 불확정이며 0점 오차로 계산하지 않는다. 단순 예시로 Case 4 25 mm의 동점 시각 34.14,35.94,47.98 h 중 예측이 가장 가까운 시각은 각각 34.14 h여서 이산 d_t는 B 4.08 h, H1 5.86 h이다. 계측 해상도보다 정밀한 유의성 판단은 불가. U_T를 실제 교정 근거에 따라 결정한 값: not found.

### 7.3 다음 실제 실험의 사전 등록(아직 실행하지 않은 제안)

목적은 H1 단독 효과와 M/Bτ 대조 효과를 분리하는 것이다. 실제 다주기 결과를 이번에 생성하지 않았으므로 다음 비교 점수는 not found. 권고 근거: Kwiatkowski et al. https://doi.org/10.1016/j.buildenv.2008.05.006 ; 반복 이력 구조 시험의 근거 Zhang et al. https://doi.org/10.1016/j.cemconres.2013.12.008 ; 계측 표준 ISO 12571 https://www.iso.org/standard/79595.html 및 ISO 24353:2008 (Amd 1:2021) https://www.iso.org/standard/42167.html .

| 단계 | 입력·실험 | 실패 판정을 위해 남기는 자료 |
|---|---|---|
| A 독립 물성 | 동일 로트의 주 흡·탈습 등온선, 부분 반전, 서로 다른 w/φ의 투과성, 열용량, 열전도, 도막 저항, h 및 β | 측정 불확도, 건조 프로토콜과 화학상, 공분산 |
| B 개발 | NORDTEST 23°C, 33↔75% RH, 8h/16h, 초기 상태 포함 반복 | 모델별 독립 교정 세트; τ나 γ를 여기서만 적합 |
| C 일차 holdout | 동일 제품 신규 시편/로트, 좁고 안정적인 45↔55% RH | M이 H1과 비열등할 수 있는 반대 사례; 데이터 봉인 |
| D 이력 holdout | 중심 이동 45↔55→40↔50% RH, 별도 중첩 75→45→65→45%, 새 주기 | 루프 잔차, drift 부호, 저장 메모리 복원 |
| E 열·수분 holdout | 사전 고정한 T 및 RH 변화, T 단독 변화와 RH 단독 변화도 분리 | p_v 및 제품 내부 온도 기록; 교란 제거 |
| F 전이 시험 | 신규 피복, 유량, 두께와 실제 재순환 공급 | 별도 모델 카드/적용범위, 질량·열 플럭스의 독립 수지 |

NORDTEST의 경계 조건 출처: Rode (ed.) et al. (2005), DTU BYG R-127, https://orbit.dtu.dk/en/publications/moisture-buffering-of-building-materials/ . 45–55%와 중심 이동의 반례 조건 출처: Kwiatkowski et al. (2009), 위 DOI. 중첩 경로, 신규 시편 및 열 프로토콜 분리는 본 보고서의 설계다. 요구 시편 수, 타이밍 허용오차, 최소 개선폭은 사용자 제품 사양과 계측 교정 결과가 없으므로 not found; 고정 숫자를 문헌 성능 보증으로 제시하지 않는다.

모델 팔: B_prod(실제 현재 버전, 확보 필요), B_a(흡습만), B_m(평균 곡선), B_τ(비평형 시간상수, 독립 교정), H1(스캐닝), H_R(기억 스택 또는 물리적으로 검증된 고차 모델). 열 수지·전달식·경계 계측·초기화·격자·평가함수는 가능한 한 같게 하고, 추가 매개변수 수와 보정에 사용한 관측량을 기록한다. H1의 투과 식만 교정하거나 holdout마다 γ를 재조정하면 별도 팔로 분류한다.

필수 파일 형식(새 실험 설계, 이번에 GitHub에 추가 파일을 만들지 않음):

- specimen.csv: specimen_id, lot_id, coating, exposed_area_m2, thickness_m, dry_protocol_id, dry_mass_g, sensor_depth_m.
- observations.csv: run_id, specimen_id, timestamp_s, chamber_T_K, chamber_RH_pct, mass_g, product_T_K, sensor_id, quality_flag; 모든 채널에 실제 개별 timestamp가 있어야 한다.
- protocol.csv: cycle_id, low_start_s, high_end_s, low_end_s, actual_command, forecast_version, flags.
- locked_config: calibration split, blind split, model_hash, material_hash, solver_version, initial_state_hash, tolerances, sensor uncertainties, data rights.

질량 drift의 정의:

$$
D_{i,k}=m_i(a_{k+1})-m_i(a_k),\quad
D^{cum}_{i,K}=\sum_{k=1}^K D_{i,k}.
$$

a_k는 저습 단계 종료 시각(s), 질량 g, D는 g/cycle, D/A는 g/(m²·cycle)이다. 동일 분모의 유효 관측 K_i개에 대해

$$
L_{D,i}^{(p)}=\frac{1}{K_i}\sum_k|\widehat D_{i,k}^{(p)}-D_{i,k}|,
\quad L_{t,i}^{(p)}=\frac{1}{n_{e,i}}\sum_e d_t(\widehat t^{(p)}_{i,e},\mathcal E_{i,e}).
$$

p는 모델, n_e,i는 관측 가능한 온도 극값 수, 0이면 timing unscorable. 절대 수분과 온도 진폭, 최대 내부 수분, 전체 궤적 잔차, 부호오차 및 누적량도 별도 보고한다. 초반 불안정한 실제 주기를 제거한 안정화 MBV만으로 초기 drift를 평가하지 않는다.

질량·온도 오차의 짝 차이는 시편 단위로 만들고, 시편 또는 독립 로트 단위의 사전 합의된 불확도 계산을 사용한다. 반복 주기, 센서 두 개, 분 단위 시점은 독립 표본 수가 아니다. 예측시간에 실측 미래 경계를 사용하는 시험과 사전에 예보 경계만 사용한 시험의 결과를 따로 기록한다.

H1 채택은 best_simple(개발 자료에서 사전 선택하고 봉인한 단순 기준)과 비교해 다음 두 조건 및 절대 허용조건을 모두 통과할 때에만 고려한다.

$$
\Delta_{D,i}=L_{D,i}^{H1}-L_{D,i}^{best\_simple},\qquad
\Delta_{t,i}=L_{t,i}^{H1}-L_{t,i}^{best\_simple}.
$$

$$
UCB(\operatorname{mean}_i\Delta_{D,i})<-\delta_D,\qquad
UCB(\operatorname{mean}_i\Delta_{t,i})\le\delta_t .
$$

δ_D는 사전 정한 실용 개선폭(g), δ_t는 허용 비열등 시각폭(s), UCB는 사전 정의한 시편 단위 불확도 상한. 특정 신뢰수준·표본수 및 허용오차를 정할 자료는 not found. 위 식은 통계 계약의 구조이지 이미 충족되었다는 뜻이 아니다.

단순 모델이 통과하고 H1의 추가 개선이 불확정이거나 실용 개선폭 미만이면 복잡성 도입을 보류한다. 양 모델 모두 절대 허용오차에 실패하면 둘 다 탈락한다. 모델이 더 정확하더라도 비용·연산시간 및 저장 상태 복원과의 호환은 독립적으로 평가한다.

## 8. 공통 엔진에서 반증 가능한 품질 게이트

### 8.1 결과를 무효화하는 상황

| 오류/실패 | 구현·검증 조치 |
|---|---|
| w_a>w_d 또는 음의 저장 용량, 스캐닝 gap=0 | 허용 영역을 점검하고 원인·이벤트를 표시. 단순 clamp로 실제 모델 오류를 숨기지 않음 |
| 건량/화학상 불확정 | absolute u/잔류수분 제어 인증 보류; 질량 변화량만 제한적으로 사용 |
| 질량 drift를 이력의 증거로 해석 | Bτ와 함께 평가; 초기 상태와 표면 저항 독립 측정 |
| 같은 반전점을 돌아왔는데 H1만 계속 잔류가 증가하고 시편은 안정화 | H1 탈락 또는 적용범위 축소, H_R 연구. 실제 비폐합이면 닫힘 강제 모델도 검토 |
| 온도 극값 미식별, 타임스탬프 누락 | unscorable. 정확도 합격도 불합격도 기계적으로 판정하지 않음 |
| μ/γ/h/β를 holdout 출력에 맞춰 재조정 | holdout 자격 취소, 새 독립 시편으로 재시험 |
| 공급 온도/RH를 동시에 바꾸어 서로 상쇄 | 독립 T-only, RH-only 시험과 실제 p_v를 추가 |
| 재료/피복 전이에서만 실패 | 재료 카드의 valid_domain 제한; CAD만으로 인증 금지 |

이는 위 실험·구조 반례에 대응하는 권고다. 참조: https://doi.org/10.1016/j.ijheatmasstransfer.2010.07.020 ; https://doi.org/10.1016/j.cemconres.2013.12.008 ; https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf ; https://doi.org/10.1016/j.jobe.2020.101890 .

### 8.2 에너지·수분 보존과 FMI의 별도 실패 시험

검증용 적분 잔차(본 보고서의 제안):

$$
R_m=M(t_2)-M(t_1)-\int_{t_1}^{t_2}\sum_f A_f j_{in,f}\,dt,
$$

$$
R_E=E(t_2)-E(t_1)-\int_{t_1}^{t_2}\sum_f A_f q_{in,f}^{total}\,dt-\int_{t_1}^{t_2}Q_{vol}(t)\,dt .
$$

M은 kg, A_f는 m², j_in은 kg/(m²·s), E는 J, q_in^total은 전도·대류·물질 엔탈피를 일관되게 정의한 순 유입 W/m², Q_vol은 W, R_m은 kg, R_E는 J. q_sorp를 내부 감열원으로 사용하고 완전 엔탈피에도 같은 잠열을 중복해 더하지 않도록 상태·플럭스 계약을 고정한다. 출처: Künzel (1995) 식 51–52 https://wufi.de/en/wp-content/uploads/sites/11/Kuenzel_Diss_1994_EN.pdf .

기존 공통 엔진의 save/restore는 연구 범위에서 갖추었다는 내부 정보이나, FMI가 임의의 이력 상태를 항상 저장한다는 증거가 아니다. FMI 3.0.2, §2.2.7.4의 상태 저장·복원은 FMU의 해당 capability에 의존한다. https://fmi-standard.org/docs/3.0.2/ . 다음을 별도로 시험한다: 반전 직전/직후 snapshot, 동일 공급 재실행, 상이 공급으로 분기, 통신 간격 세분, 복원 후 모든 국소 이력 변수와 수분/에너지 잔차 비교. 정확한 모델의 수분 보존을 검증한 뒤에도 누적 드리프트 및 제품 T의 독립 실험 정확도는 별도이다.

이번 신규 구성식 시험에는 시간 적분·열수지·FMI가 없으므로 실제 제품 성능을 상향할 수 없다. 현재의 독립 정확도 인정 0건 및 4/10 불확도 항목을 변경할 외부 근거도 확보되지 않았다.

## 9. 확인된 사실과 남은 공백

**확립된 제한적 사실:** 특정 경화 석고 제품에 이력 및 반복 안정화가 관측되며, 준비 조건과 피복·투과성이 관측 질량에 영향을 준다. 표준 절차의 실험실 간 불일치 사례가 존재한다. 해당 증거: https://doi.org/10.1016/j.ijheatmasstransfer.2010.07.020 ; https://doi.org/10.1016/j.conbuildmat.2025.143221 ; https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf .

**조건부 관행:** 좁은 안정적 RH 변동에서 평균 등온선 및 단순 동적 모델을 경쟁 후보로 두는 것, 실제 조건을 좁게 선언한 열·수분 전달과 별도 독립 물성 계측. 근거: https://doi.org/10.1016/j.buildenv.2008.05.006 ; https://wufi-wiki.com/mediawiki/index.php/Details:MoistureStorageFunction .

**미확정/논쟁:** 모든 루프의 강제 폐합, 하나의 보편 스캐닝 계수, μ(φ) 대 μ(w,T,H), 복잡한 이력의 공장 설정값 예측 개선. 토양·시멘트계의 pumping 연구는 위험 구조의 근거이나 석고의 정량 예측을 직접 입증하지 않는다. https://doi.org/10.1016/j.cemconres.2013.12.008 ; https://doi.org/10.1016/j.gete.2020.100224 ; https://doi.org/10.1016/j.buildenv.2025.112695 .

**not found:** 동일 경화 석고 시편의 다중·중첩 RH 주기에서 동기화된 제품 내부 T와 질량 원시파일, 재사용 라이선스, 석고용 독립적인 γ(T,H), q_excess, ξ_T, δ_p(w,T,H)의 전이 범위, 센서 시간상수·교정 공분산, 독립 맹검 다주기 점수 및 실제 엔진의 코드 검증. 별도의 완전한 논문 재현 실패(같은 원자료와 구현을 확보하여 독립 재현에 실패한 정식 연구)도 not found; 대신 위 실험실 간 재현 불일치, 비교 모델의 오차 및 구성식 반례를 제시하였다. '검색 실패'와 '과학적 반증'을 동일시하지 않는다.

조사 한계: 일부 웹 원문 접근 및 PDF 이미지 렌더링에 실패했고, 공개 텍스트/저자 원고 및 초록에 의존한 항목은 명시했다. 수치 시험은 선행 식을 준정적 단일 상태에서 새로 실행한 것이며 실제 엔진 실행이나 새 석고 실험이 아니다. 기존 B/H1 단일 주기 점수는 선행 보고서의 결과를 인용해 불확도 강건성만 재분석했다. 본 보고서에서 제안한 팔·실험 조건·통계 판정 방식은 공학적 결정안이며 사용자 승인이나 표준의 확정 기준이 아니다.

## 10. 이번 반대 시각이 우리 경우 바꾸는 것 → 근거

| 우리 공통 물리 엔진에 대한 변경 권고 | 지지하는 원문 URL |
|---|---|
| 흡습만 쓰는 B 외에 평균 등온선 B_m과 비평형 Bτ를 강한 대조로 유지; 좁고 안정된 RH에서는 단순 모델 승리도 허용 | https://doi.org/10.1016/j.buildenv.2008.05.006 ; https://bwk.kuleuven.be/bwf/projects/annex41/protected/data/NRC%20May%202004%20Paper%20A41-T2-C-04-11.pdf |
| 스캐닝 모델 채택 전 중첩 루프, 복귀점, pumping/과도 drift, 경계 불변성 시험을 독립 품질 게이트로 추가 | https://doi.org/10.1016/j.cemconres.2013.12.008 ; https://doi.org/10.1016/j.gete.2020.100224 ; https://doi.org/10.1016/j.conbuildmat.2025.143221 ; 본 보고서 §3.2 실행 |
| 흡습표만으로 탈습 가지 및 온도 의존성 자동 생성 금지, 추가 측정과 별도 holdout 확보 | https://doi.org/10.1016/j.buildenv.2025.112695 |
| 건조 기준에 온도·RH·시간·화학상·피복을 등록하고 건량 오류를 수분 이력 오차와 분리 | https://web.ornl.gov/sci/buildings/conf-archive/2004%20B9%20papers/178_Wilkes.pdf ; https://impact.ornl.gov/en/publications/effects-of-drying-conditions-phase-transformations-and-carbonatio/ |
| μ/β/저장용량 독립 시험과 실험실 간 불확도 모델을 적용; 계수의 자동 전이 금지 | https://doi.org/10.1016/j.ijheatmasstransfer.2010.07.020 ; https://doi.org/10.1016/j.buildenv.2014.11.036 ; https://research.tue.nl/p/en/research-outputs/hygric-buffering-capacities-of-uncoated-and-coated-gypsum-board |
| 실내·설비 경계와 제품 T를 분리하고 MBV, 질량 drift, 극값 타이밍의 별도 합격을 요구 | https://doi.org/10.1016/j.conbuildmat.2020.119033 ; https://doi.org/10.1016/j.jobe.2020.101890 ; https://harvest.usask.ca/items/416142d3-e472-4a48-812c-87704776163c |
| 모델 복원과 다주기 독립 검증이 끝나기 전 정확도 점수 상향 보류 | https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.1016/j.ijheatmasstransfer.2010.03.039 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P104/webgpt.md |
