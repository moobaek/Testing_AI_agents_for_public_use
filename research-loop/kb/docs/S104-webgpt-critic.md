---
id: S104-webgpt-critic
question_id: S104
domain: semiconductor-processes
source: webgpt-critic
title: 현상 속도와 패턴 잔막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_DEVELOP 행의 공정 모델·실측 연결 한계
---
# S104 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S104 반대 증거 보고서 — 현상 중 레지스트 두께 감소의 축약 모델을 언제 믿으면 안 되는가

조사일: 2026-11-29. 대상: 제조 시뮬레이터의 노광 → PEB → 현상 → 린스·건조 → 식각 입력 전달. 시각: 반대 증거, 무효 결과, 숨은 가정, 재현성·계측 실패, 역전 조건. 기존 일반 조사와 중복되는 모델 소개는 최소화했다.

## 0. 요약 및 판정

**핵심 결론은 표면 억제항을 추가할 것인가가 아니라, 그 항을 식별할 수 없거나 적용할 수 없는 경우에 엔진이 어떻게 응답할 것인가이다.** 두께가 감소하는 단일 이동경계 모델은 제한된 재료와 레시피에서 쓸 수 있으나, 일반적인 양성 DUV 레지스트 물성 모델로 승격하기 위한 독립 검증은 미완료다.

기존 S104 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S104/webgpt.md, 읽은 blob b4c3ce7b6029b699a7c4534db49c4f2254e41350)는 Mack 벌크 모델, 깊이 기반 표면 억제, APEX-E 계수 및 계측 자료를 다뤘다. 이번 조사에서 추가로 발견한 핵심 반례는 아래와 같다.

| 반대 증거 | 결과의 성격 | 우리의 모델 판정에 미치는 영향 | 직접 출처 |
|---|---|---|---|
| 같은 실험 데이터에서도 원래 Mack 식, Enhanced Mack 식 및 Notch 식의 최적 적합값·오차가 크게 다르고 중요 전이 구간은 잘 맞지 않을 수 있다. | 실험 데이터에 대한 모델 비교; 독립 예측 검증은 아님 | 적합 오차와 파라미터 개수로 승격 금지 | Robertson, Mack, Maslow(2001), https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf |
| 원래 Mack 모델과 임계 이온화 모델이 저속 영역에서 근사적으로 일치해도 전 영역에서 일치하지 않는다. | 수학적 모델 간 비교 | 노광부 빠른 제거가 목적이라면 저속 적합만으로 검증 불가 | Mack(2009), https://doi.org/10.1116/1.3117346 |
| 일부 페놀계 재료에서 계측 해상도 이상 크기의 겔층이 관찰되지 않았으나 193 nm 메타크릴레이트계에서는 겔의 성장·감쇠가 관찰됐다. | 재료·방법이 다른 실험; 직접적인 재현 실패가 아님 | 겔 유무를 공통 상수로 지정 금지 | Burns(2003), https://citeseerx.ist.psu.edu/document?doi=db24387fb2f7501a351d440f1ec0422567f5c9c3&repid=rep1&type=pdf ; Wallow et al.(2002), https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution |
| PEB 유무에 따라 현상액 농도에 대한 선택비 곡선의 형태가 달라졌다. | 직접 농도 변화 실험 | 최적 농도 및 단조 레버 가정 금지 | Shimada et al.(1993), https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf |
| 온도 상승에 따른 용해율 감소가 DNQ/노볼락에서 보고됐고 기존 설명을 보완하는 분광학적 메커니즘이 제안됐다. | 역전 현상과 메커니즘 제안; 최신 논문 초록 확인 | 양의 활성화에너지 고정 금지 | Lee et al.(2025), https://doi.org/10.1007/s13233-025-00445-z |
| 액중 잔존 팽윤 부분이 린스 이후까지 남다가 건조 시 수축한다. | 중성자 반사율 실험 | wet thickness를 dry 잔막 및 고분자 질량으로 직접 전송 금지 | Prabhu et al.(2007), https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 |
| 표면 노광 방향을 바꾸면 유도구간이 사라지고 불용화 영역이 반대쪽에 형성된다. 박리도 두께 감소에 개입한다. | 음성톤 안료 레지스트의 반증 실험 | 고정 상면 억제의 범용화 금지; 박리와 용해 별도 | Kudo et al.(1996), https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja |
| 고노광량에서 거의 선형인 양성 e-beam 레지스트도 낮은 노광량에서는 여러 속도 구간으로 나뉜다. | 직접 시간계열 실험; 유기 현상액 대리 사례 | 동일 재료에서도 레짐별 모델 선택 필요 | Mpatzaka et al.(2020), https://doi.org/10.1016/j.mne.2020.100070 |

### 0.1 적용 대상과 증거의 한계

- [가정] 실제 TAKT의 레지스트 제품, 파장(248/193 nm 중 어느 것인지), 초기막 및 레시피는 이 과제에 제시되지 않았다. 일반 조사와 비교 가능하도록 우선 양성 CAR, 수계 염기 현상을 목표로 두되, DNQ·노볼락·e-beam·음성톤은 반증용 별도 프로파일로만 쓴다.
- [가정] 공정 시뮬레이터의 최소 출력은 패치별 건조 잔막[nm], 제거 여부, 공정 종료 시각이며, 측벽·LER·식각 후 CD의 정확성은 이 출력만으로 보증하지 않는다.
- [확립]은 직접 실험의 관찰 및 수학적 정의, [관행]은 통상적인 계측·적합법, [논쟁]은 메커니즘 해석 및 경쟁 모델, [제안]은 본 보고서의 설계·시험 계약, [not found]는 이번 공개 자료 조사에서 확인하지 못했음을 뜻한다.
- 독립 실험에 의한 동일 조건 Mack 모델 재현 실패를 명시적으로 보고한 복수 연구실의 정량 재현 연구, 사전등록된 정식 null trial, 철회 논문, 목표 제품의 생산 결함률과 현상 모델 오차를 연결한 공개 자료: **not found**. 아래에서 다루는 것은 관측된 반례와 모델 비교, 기기 검출 실패, 미관측을 혼동하는 오류이지 학술 부정이나 모든 재료에서의 모델 기각이 아니다.

## 1. (a) 공정 경계와 측정에서 비롯되는 구조적 오류

### 1.1 현상액 접촉에서 끝나는가, 건조에서 끝나는가

[확립] Prabhu, Vogt, Kang, Rao, Lin, Satija(2007), Journal of Vacuum Science & Technology B 25(6), 2514 ff., DOI 10.1116/1.2800329는 모델 PMAdMA/산 공급층 구조를 사용하여 현상액 및 린스액과 접촉 중인 잔존 영역을 중성자 반사율로 분석했다. 일부 팽윤층은 현상·물 린스 중에도 용해되지 않았고 최종 건조 때 수축했다. 따라서 현상 종료 순간의 형상이 최종 건조 형상이라는 가정에는 실험적 반례가 있다. 원문 §II 및 Fig. 1, 6 이후: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747

[제안] 공정 인터페이스에서 다음 네 사건을 각각 기록한다.

1. 실제 첫 액 접촉(t_contact), 2. 현상액 교체 또는 배출(t_exchange), 3. 반응 정지가 확인되는 시각(t_stop), 4. 린스와 건조가 끝난 관측 시각(t_dry). 접촉·교체·정지는 반드시 동일한 사건일 필요가 없다. Mpatzaka et al.(2020), §1의 린스 지연에 따른 실제 현상 시간 불확실성과 위 Prabhu 실험을 근거로 한 분리다. https://doi.org/10.1016/j.mne.2020.100070 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747

[정의/제안] 같은 패치의 면적 A[m²], 고분자 고체 질량 M_p[kg], 건조 등가 밀도 ρ_p[kg/m³], 액을 흡수하여 형성되는 등가 두께 s[nm]로 다음을 구분한다.

$$h_p(t)=10^9 M_p(t)/(\rho_p A),\qquad h_{\rm wet}(t)=h_p(t)+s(t).$$

$$L_p(t)=h_p(0)-h_p(t),\qquad L_{\rm dry}=h_{\rm dry}(0)-h_{\rm dry}(t_{\rm dry}).$$

h_p는 고체 질량에 대응하는 건조 등가 두께, h_wet은 단순 부피 가산 근사에서의 액중 두께, h_dry는 건조 후 직접 계측값, L의 단위는 nm. ρ_p를 고정할 수 없는 경우에는 M_p와 ρ_p를 따로 상태로 가진다. s는 실제 모든 팽윤·공극·밀도 변화에 대한 정확한 법칙이 아니며, 독립 계측 없이 사용할 수 없는 상태 변수다. 위 식은 원 논문의 피팅식을 복제한 것이 아니라 물질 상태와 관측 상태를 분리하는 제안이다. 실험 근거: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 ; https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution

**반례의 의미:** h_wet(t)>h_wet(0)이어도 고분자가 생성되었다는 뜻이 아니다. 반대로 h_wet 감소가 고분자 질량 감소와 동일하지 않을 수 있다. 그러므로 두께 증가를 음의 용해율로 기록하거나 0으로 강제 잘라내는 구현은 관측 모델과 물질수지를 섞는다.

### 1.2 같은 입력이라는 말에 숨은 계측 가정

[제안] 기존 일반 보고서의 입력 계약에 다음 누락 방지 항목을 추가한다. 식은 측정량의 정의 또는 오차 전파를 위한 근사다.

| 변수 | 측정 정의, 단위, 실무 계약 | 잘못된 대체 및 그 결과 | 출처 |
|---|---|---|---|
| 광 노광량 E(x,y) | 웨이퍼 위치의 교정 광강도 I[mW/cm²]에 대한 시간 적분, mJ/cm²; 파장·광원·mask·ARC·초기두께를 기록 | 광원 설정 전력이나 e-beam 전하량을 같은 E로 해석 | Robertson et al.(2001) Table I–II, https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf ; Mpatzaka et al.(2020), https://doi.org/10.1016/j.mne.2020.100070 |
| m(z) | PEB 이후 남은 보호기의 초기 보호기 대비 분율, 또는 DNQ의 잔존 PAC 분율; 분모와 화학종 명시 | 서로 다른 재료에 동일한 노광량→m 변환을 적용; 모델 추정 m을 실측이라고 표시 | Robertson et al.(2001) §2, https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf ; Prabhu et al.(2007) §II, IR 특성화, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 |
| PAB/PEB 및 대기 | 웨이퍼 실제 온도 T(t)[K], 시간[s], bake 직후 상태, 용매·lot·quencher | 동일 dose가 동일 보호기 분포를 만든다고 전제 | Robertson et al.(2001), 같은 논문 Table II; Wallow et al.(2002), https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution |
| 개발액 농도 | 적정 총 알칼리도 N[eq/L]와 TMAH 질량분율 w[%]를 구별하고 제품·첨가제·배치·교체 이력 기록 | 동일 wt%면 모든 현상액이 등가라고 전제 | Shimada et al.(1993) §II–III, https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf ; 적정 실무 예 https://www.metrohm.com/en_us/applications/application-notes/prozess-applikationen-anpan/an-pan-1028.html |
| 표면 유효 농도 c_s | 별도 검증된 측정이나 물질전달 추정치[mol/m³]; bulk c_b와 구별 | 공급 탱크 농도를 전체 웨이퍼 표면의 순간 농도로 대체 | Hunek & Cussler(2002), https://doi.org/10.1002/aic.690480403 ; EPFL CMi 실무 지침 https://www.epfl.ch/research/facilities/cmi/process/photolithography/introductiontophotolithography/ |
| 현상 온도 T | 액·웨이퍼 접촉부 온도[K], 센서 위치/지연/교정 기록 | hot plate 설정치 또는 실온을 접촉온도로 무조건 사용; 양의 온도 민감도 고정 | Lee et al.(2025), https://doi.org/10.1007/s13233-025-00445-z ; 일반 조사의 Mack et al.(1999), https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 현상 시간 | 실제 액 접촉을 기준으로 한 시간[s], 장비 명령·시료 삽입·린스 전환·첫 유효 측정의 시각 각각 | 초기 측정 손실을 물리적 유도시간으로 적합 | Mpatzaka et al.(2020), https://doi.org/10.1016/j.mne.2020.100070 ; Vesters et al.(2017), https://doi.org/10.2494/photopolymer.30.675 |
| wet/dry 두께 | 패치별 nm, optical fit에 쓴 n,k 및 층 구조, 별도 건조 후 참조 측정 | 광학 두께를 고체 질량으로 직접 해석; QCM 질량을 항상 nm로 환산 | Prabhu et al.(2007), https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 ; Wallow et al.(2002), IBM 링크 위와 동일 |
| 유동·공급 상태 | 유량[m³/s], 액량[m³], 교반·puddle/침지, wetted area, 사용된 액의 이력; 사용 방식에 맞는 센서 | 고정 레시피에서 얻은 속도를 새 액량·패턴 노광 면적으로 이전 | Hunek & Cussler(2002), https://doi.org/10.1002/aic.690480403 ; Shimada et al.(1993), https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf |

$$E(x,y)=\int I_{\rm wafer}(x,y,t)\,dt,\qquad
N_{\rm tit}=\frac{N_{\rm acid}(V_{\rm acid}-V_{\rm blank})}{V_{\rm aliquot}}.$$

E의 단위는 mJ/cm², I의 단위는 mJ/(s·cm²), 적정의 부피 V는 같은 단위, 원액 환산 aliquot을 분모로 둔다. N은 eq/L. 총 알칼리도를 특정 화학종의 농도와 같다고 보는 것은 추가 조성 가정이다. [정의·관행] 노광·농도 실험 참조: https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf ; https://www.metrohm.com/en_us/applications/application-notes/prozess-applikationen-anpan/an-pan-1028.html

[관행] EPFL CMi의 현상 실무 안내는 수동 침지에서 공기 중 CO₂ 흡수 및 누적된 용해 생성물에 따라 현상 능력이 감소할 수 있다고 설명한다. 이는 현상액을 무한한 고정 경계조건으로 보는 것이 공통 가정이 될 수 없다는 운영상의 근거다. 구체적인 농도·수명 계수는 해당 안내에서 not found. https://www.epfl.ch/research/facilities/cmi/process/photolithography/introductiontophotolithography/

## 2. (b) 지배식이 갖는 검증 가능한 가정과 파괴 조건

### 2.1 Mack 벌크식과 표면 억제식의 구별

기존 일반 조사의 식을 반증 기준으로만 재기재한다. C. A. Mack(1987), Journal of the Electrochemical Society 134(1), 148–152, Eq. 11–15. https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf

$$R_B(m)=R_{\min}+A_R\frac{(a+1)(1-m)^n}{a+(1-m)^n},
\quad a=\frac{n+1}{n-1}(1-m_{\rm th})^n.$$

$$\frac{dz}{dt}=R_B(m(z)) f_s(z),\qquad f_s(z)=1-(1-r_0)\exp(-z/\lambda_s),\qquad h=h_0-z.$$

z[nm]는 최초 상면부터 용해된 깊이, h[nm]는 잔막, R_min과 A_R[nm/s]는 각각 비노광 속도와 속도 진폭, m∈[0,1]은 잔존 억제 상태, n, a, m_th, r_0는 무차원, λ_s[nm]는 표면 억제 길이. 여기서는 n>1, 0<m_th<1, λ_s>0, 0≤r_0≤1인 정규화된 부분족을 시험 대상으로 둔다. A_R는 완전 노광과 비노광 속도의 차이로 정의해 기존 문헌의 R_max 규약 혼동을 막는다. 위 식을 평가하는 것은 발표된 식의 수학적 검토이며 물성 보증은 아니다.

[연역] 고정된 균일 m·농도·온도에서 R_B>0이라면,

$$\frac{dR}{dz}=R_B(1-r_0)\exp(-z/\lambda_s)/\lambda_s\ge0,$$

$$\frac{d^2R}{dz^2}=-R_B(1-r_0)\exp(-z/\lambda_s)/\lambda_s^2\le0.$$

따라서 용해 깊이 증가에 따른 속도는 단조 증가하면서 증가폭이 줄어드는 형태다. h(t)는 단조 감소해야 하며, 시작 후 일정하다가 중간 및 마지막에 또 급가속하는 식의 복수 레짐은 이 조건 아래 하나의 f_s로 일반적으로 설명할 수 없다. 초기 표면에 억제 효과가 존재하지 않으면 r_0=1 또는 억제항 비활성화가 대립 가설이다. r_0=0, z=0에서 시작하면 위 ODE의 유일한 해가 z(t)=0인 상태에 갇히므로 유한한 실제 유도시간 이후 용해되는 현상을 모사하려고 임의의 극소 깊이를 넣는 것은 초기화 변경이다. 해당 수학적 결론의 출발식: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf

[연역] 동일한 조건에서 다음 제약은 중요하다. 노광 상태가 깊이에 따라 달라질 때에는 위의 단조성 증명이 더 이상 성립하지 않는다. 따라서 복수 레짐을 관찰했다고 곧바로 겔층이 유일 원인이라고 판정할 수 없다. 광학적 정상파·보호기 분포·기판 효과라는 경쟁 가설을 분리한 후에만 표면 항의 실패를 주장할 수 있다. 2001년 모델 비교가 깊이별 잠상 계산에 의존한 것이 이 구분의 근거다. https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf

### 2.2 최종 잔막 한 점으로 표면 억제 계수를 식별할 수 없다는 반증

[연역] 표면식에서 0<r_0≤1이고 R_B가 고정이면 깊이 z까지의 시간은

$$t(z)=\frac{\lambda_s}{R_B}\ln\left(\frac{\exp(z/\lambda_s)-1+r_0}{r_0}\right).$$

큰 z/λ_s에서

$$t(z)\simeq \frac{z}{R_B}+\tau_s,\qquad
\tau_s=-\frac{\lambda_s}{R_B}\ln r_0.$$

τ_s[s]는 깊이 의존 모델의 점근적 시간 지연이다. r_0와 λ_s의 조합이 달라도 τ_s가 같으면 큰 깊이에서 거의 같은 h(t)를 생성한다. 예를 들어 [수학적 예시, 측정값 아님] R_B=10 nm/s, λ_s=10 nm와 r_0=e^{-1}, 또는 λ_s=20 nm와 r_0=e^{-0.5}는 모두 τ_s=1 s가 된다. 측정 초기 데이터가 없는 경우 두 조합을 구별하기 어렵다. 종점 하나로 R_B까지 적합하면 무수한 조합이 존재한다. 원식 출처와 해의 유도 기반: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf

더 일반적으로, 고정 조건의 단조 감소 곡선 h(t)가 주어지면 z(t)=h_0-h(t)로 놓아 R_eff(z)=dz/dt|_{t=t(z)}를 구성할 수 있다. 따라서 한 곡선만으로 깊이 기반 억제인지, 시간에 따라 완화되는 표면 상태인지, 광학적인 깊이별 노광량인지 구별할 수 없다. 이는 관측적 동등성이지 실제 메커니즘이 모두 동일하다는 의미가 아니다.

[제안] 민감도 행렬 S_ij=∂ŷ_i/∂θ_j를 계산하고, 계측 공분산 Σ_y를 사용해 F=SᵀΣ_y^{-1}S를 검사한다. y_i는 관측 두께[nm], θ_j는 각각 해당 계수의 단위, S_ij는 nm/θ_j, F_ij는 1/(θ_i θ_j). 차원이 다른 계수는 사전 정의된 스케일로 무차원화한 뒤 rank·특잇값·프로파일 우도를 점검한다. F가 수치적으로 낮은 rank이거나 서로 다른 파라미터 조합이 동일 예측을 만드는 경우 independently_measured 대신 nonidentifiable_fit로 등록한다. 이 검사는 본 보고서의 제안이며 해당 레지스트의 실제 F, covariance, 조건수는 not found. 모델 식의 근거 위 Mack(1987); 계측 불확도 일반 근거 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

### 2.3 대립 모델: 임계 이온화가 맞는 경우와 맞지 않는 경우

[확립/모델] Tsiartas, Flanagin, Henderson, Hinsberg, Sanchez, Bonnecaze, Willson(1997), Macromolecules 30(16), 4656–4664, DOI 10.1021/ma9707594는 페놀계 고분자의 최소 관측 가능 염기 농도와 분자량 의존성을 조사했다. 겔 확산이나 고분자 사슬 풀림을 모든 재료에 동일하게 적용하는 대신 이온화에 따른 용해 가능성을 모델링했다. 실제 분자량별 PHS 실험이 Fig. 8–9, Table 2에 있다. https://doi.org/10.1021/ma9707594 ; https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Tsiartas_Macro_v30_p4656_1997.pdf

Mack(2009), Journal of Vacuum Science & Technology B 27(3), 1122 ff., Eq. 1–4, Fig. 2는 임계 이온화의 단순화 형태를 검토한다.

$$P_{\rm soluble}=\sum_{j=k}^{N}\binom Nj p_{\rm ion}^{j}(1-p_{\rm ion})^{N-j},\qquad R_{\rm CI}=R_*P_{\rm soluble}.$$

N은 한 사슬의 이온화 가능 자리 수, k는 용해에 필요한 최소 이온화 자리 수(개수), j는 합의 인덱스, p_ion은 각 자리의 이온화 확률, P_soluble은 용해 가능한 사슬 확률(무차원), R_*는 비례 속도[nm/s]. 자리별 이온화 독립, 같은 N인 사슬, 용해 가능성과 속도의 비례 관계는 별도 가정이다. 단순식에는 비노광 속도 항을 별도 추가할 수 있으나 이것을 측정 없이 강제하지 않는다. https://doi.org/10.1116/1.3117346 ; https://www.lithoguru.com/scientist/litho_papers/2009_Stochastic_approach_to_modeling_photoresist_development.pdf

[모델 비교 결과] 위 2009 논문의 Fig. 2는 두 모델을 저속 구간(R<R_max/2)에 적합한 결과로, 전 범위에 걸친 일치는 아니었다. 이는 CD에 중요하다고 선택한 저속 구간을 우선하는 연구 설계의 결과다. TAKT에서 필요한 제거량 및 clear time은 빠른 속도 구간에 직접 의존하므로 동일 적합 목적함수를 그대로 사용하면 안 된다. 저속 구간 결과만으로 높은 노광량의 h(t)를 보증하지 않는다. (출처 동일: https://doi.org/10.1116/1.3117346)

[주의] 1997년 연구의 '관측 가능한 최소 농도'는 임계값의 조작적 정의에 의존한다. 저자들은 무차원 속도 Y=0.0004를 관측 불가 경계를 설정하는 데 사용했다(§Critical base strength, Fig. 6). 이 값은 수학적 모델의 판정선이지 모든 제조 장비에서 물리적으로 용해가 완전히 멈추는 임계 상수는 아니다. 출처: https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Tsiartas_Macro_v30_p4656_1997.pdf

[논쟁] CI 모델이 맞는 제한된 경우에도 모든 용해가 화학반응 단독 지배라고 확장할 수 없다. Hunek & Cussler(2002), AIChE Journal 48(4), 661–672은 회전 원판 실험에서 저분자량 페놀계 수지의 용해에 물질전달과 표면에서의 방출이 함께 기여했다고 보고했다. 이 논문은 이번 조사에서 초록·서지까지 확인했고 수치 계수와 전체 실험 표는 접근하지 못했다. https://doi.org/10.1002/aic.690480403 ; https://experts.umn.edu/en/publications/mechanisms-of-photoresist-dissolution/

[제안: 독립적인 측정이 있는 경우에만] 경쟁하는 직렬 저항 모델의 최소 형태:

$$J=k_m(c_b-c_s)=k_r c_s,\quad
J=\frac{c_b}{1/k_m+1/k_r},\quad
R_p=\frac{10^9 J}{\nu \rho_p}.$$

J는 염기 소비 몰 플럭스[mol/(m²·s)], k_m과 k_r[m/s]는 물질전달 및 선형화된 반응 계수, c_b와 c_s[mol/m³]는 bulk 및 계면의 유효 염기 농도, ν[mol/kg]는 제거된 고체 질량당 염기 소비의 유효 화학량론, ρ_p[kg/m³], R_p[nm/s]. 일정 ν, 준정상 경계층, 선형 반응, c_s≥0 등의 가정을 둔 본 보고서의 비교용 모델이다. 이 식이 Hunek 논문의 정확한 원식이라는 주장은 아니다. Da=k_r/k_m은 무차원이며, Da≪1이면 반응 지배에 가깝고 Da≫1이면 물질전달 지배에 가깝다는 것은 식에서 직접 도출된다. 목표 DUV 재료의 독립 k_m,k_r,ν와 전환 범위: not found. 문헌의 지배 단계 변화 근거는 https://doi.org/10.1002/aic.690480403

### 2.4 표면 억제의 원인을 강제하면 안 되는 이유: 겔에 대한 상반된 관측

[실험적 null] Sean D. Burns(2003), Understanding Fundamental Mechanisms of Photoresist Dissolution, UT Austin 박사논문, 초록 및 Ch. 5–7. 페놀계 재료의 계측에서 표면 억제와 대응하는 뚜렷한 잔류 용매·저분자량 성분·PAC·밀도의 농도 구배가 관찰되지 않았다. 광학적 방법의 약 10–20 nm 해상도 범위에서 겔층도 관찰되지 않았다. 논문 Fig. 5.3–5.4는 동일한 자체 제조 novolac/DNQ 계열에서도 diglyme와 PGMEA 캐스팅에 따라 표면 억제 양상이 달라짐을 보여준다. 출처: https://citeseerx.ist.psu.edu/document?doi=db24387fb2f7501a351d440f1ec0422567f5c9c3&repid=rep1&type=pdf

중요한 해석: 관측되지 않았다는 것은 두께가 0이라는 뜻이 아니다. 검출한계 이하의 층, 모델 오차, 재료 차이가 남아 있다. 저자의 거칠기와 pKa 설명은 해당 novolac에 대한 경쟁 메커니즘 해석이며 모든 양성 레지스트의 확립된 원인은 아니다. 원문과 관련 연구의 일부는 기존 일반 조사의 Gardiner/Burns 계열과 연구진·실험이 겹치므로 이를 별도의 독립 재현 실험으로 세지 않는다.

[반대 조건의 직접 관측] T. Wallow, W. Chan, W. Hinsberg, S.-W. Lee(2002), Proc. SPIE 4690, 299–312은 IBM V2 193 nm 메타크릴레이트계에서 임피던스 QCM으로 초기 액 흡수와 질량 증가, 중간의 정상 용해, 고체 소진 후 겔 감쇠를 구분했다. 재료 조성, 개발액 농도와 열 이력에 영향을 받았다. 이번 조사에서는 IBM 공식 초록과 EPA 서지까지 확인했으며 원시 곡선의 좌표·기기 불확도는 not found. https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution ; https://hero.epa.gov/reference/3856685/

[제안] 두 자료는 서로 다른 재료이므로 '한쪽이 틀렸다'가 아니라 단일 메커니즘을 공통 엔진에 고정하는 것이 틀릴 수 있다는 근거다. 팽윤 상태를 추가할 경우 가장 단순한 후보는 다음과 같다.

$$\dot h_p=-R_p(m,c,T,q),\qquad
\dot s=\frac{s_{\rm eq}(m,c,T)-s}{\tau_s^{\rm wet}}-\gamma R_p.$$

s와 s_eq[nm], τ_s^wet[s], γ[무차원], R_p[nm/s], q는 공급/액상 상태 벡터. s≥0, h_p≥0을 유지하고 h_p=0인 뒤에도 별도 겔 잔류 상태를 필요에 따라 보존한다. s_eq 및 τ_s^wet는 액 흡수/탈착 데이터가 있어야 하며 γ는 가설적 제거 결합계수이다. 이 단순 상태식이 인용 연구에서 확립된 식이라는 주장은 아니다. 목표 DUV 독립 계수 및 잔류 겔의 완전한 물질수지 데이터: not found. 근거 실험: https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747

## 3. (c) 출판된 수치로 보는 모델 실패 및 운영창

### 3.1 같은 자료에 적합한 파라미터가 물리상수라면 왜 이렇게 달라지는가

Robertson, Mack, Maslow(2001), Towards a Universal Resist Dissolution Model for Lithography Simulation, Proc. SPIE 4404, 111–122. 기존 조사에 없던 직접 모델 비교 논문이다. Table I–II 및 Table V–IX, Fig. 4–8, §5–6을 확인했다. https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf

[관행/실험] 이 연구는 DRM으로 깊이별 속도를 측정하고, 잠상 상태 M은 광학·물리 모델로 계산한 후 서로 대응시켰다. 양 끝 10%씩을 제외하여 벌크 곡선을 적합했다. 따라서 아래 계수는 표면 및 기판 효과까지 검증한 데이터가 아니다.

| 시료(양성 재료), 광원 | 두께 [nm] | PAB / PEB (온도 °C, 시간 s) | 현상액 |
|---|---:|---|---|
| UV113, 248 nm | 798 | 120/60, 130/60 | LDD-26W |
| UV26, 248 nm | 925 | 130/60, 110/90 | MF CD-26 |
| EPIC V5, 193 nm | 447 | 120/90, 120/60 | MF CD-26 |

출처: 위 논문 Table II; CAR blanket 노광량 조사 범위 0–100 mJ/cm². 현상액의 독립 실측 농도·온도 및 오차 원장: not found. 제품 명칭만으로 별도 농도를 추정해 채우지 않는다.

다음은 출판 표에서 고른 비교값이다. R_min, R_max는 논문 표의 파라미터명 그대로이며 독립적으로 측정한 최대·최소 속도와 구별한다. RMSE는 논문의 로그 가중 적합 절차에서 보고된 수치이며 정확한 RMSE 계산 코드·분모·로그 밑 및 단위 규약이 완전하게 공개된 것은 not found. 이 숫자를 두께 RMSE[nm]나 그대로 속도 RMSE[nm/s]라고 표기하지 않는다.

| 재료·표 | 원래 Mack 적합 R_min/R_max [nm/s] | 원래 Mack n, M_th | 원래 Mack / Enhanced Mack / Notch / Enhanced Notch의 출판 RMSE |
|---|---:|---:|---|
| SPR660, Table V | 0.084 / 144.2 | 6.530, 0.291 | 0.1120 / 0.1039 / 0.1107 / 0.0698 |
| UV26, Table VII | 0.038 / 2999 | 10.825, 0.280 | 0.1357 / 0.2146 / 0.1360 / 0.0991 |
| UV113, Table VIII | 0.0180 / 640.0 | 10.825, 0.280 | 0.1357 / 0.2903 / 0.0758 / 0.0673 |
| EPIC V5, Table IX | 0.0012 / 5764 | 19.930, 0.259 | 0.5296 / 0.4840 / 0.53322 / 0.4102 |

출처: https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf . Table VIII의 표제에 V5가 덧붙고 개발액도 Table II·Fig. 7과 일치하지 않는 표기 문제가 텍스트 판독에서 보인다. 해당 표 수치 및 귀속은 논문의 본문 §3.3 및 표·그림 원본 교차확인 대상으로 남긴다. 일부 PDF 페이지의 직접 화면 재확인은 웹 도구 캐시 오류로 실패해 텍스트 추출에 의존했다. 따라서 Table VIII 값은 자동 물성 등록 보류.

[연역] UV26의 원래 Mack R_max=2999와 Enhanced Notch R_max=10014 nm/s(Table VII)의 비는 약 3.34다. 두 값은 동일한 자료에 대한 다른 함수의 적합 결과다. R_min 또한 함수에 의존한다. 따라서 그 차이를 로트별 물성 변화나 독립 재료계수의 확률분포로 해석하면 안 된다. 위 표의 범위를 248 nm CAR 전체의 물리 범위로 쓰지 않는다.

[실패] 위 연구에서 SPR660의 전이구간은 일반적인 함수들로 충분히 맞지 않았다. 또한 UV26·UV113은 Enhanced Mack가 원래 Mack보다 나빴다. 매개변수를 늘리는 것이 항상 개선을 의미하지 않는 실제 비교다. Enhanced Notch는 조사된 데이터 안에서는 더 좋은 적합을 얻었지만, 저활성화 CAR는 시험하지 않았고 독립 held-out 예측에 대한 검증은 보고하지 않았다. 출처: 위 논문 Fig. 4, §3.2–3.4, §5–6. 따라서 'Universal'이라는 제목이 적용 가능 범위를 보증하지 않는다.

[제안] 원래 Mack보다 Enhanced Notch 적합 오차가 작다고 모델 승격을 허용하지 않는다. 이 데이터는 벌크 속도 비교용이며 h(t)의 독립 검증용 데이터와는 구별한다. 논문이 모델 내부 M을 추정한 값이라는 점도 파라미터 등록 시 provenance에 표시한다.

### 3.2 표면 억제와 농도 의존성이 함께 바뀌는 사례

H. Shimada, M. Onodera, T. Nonaka, K. Hirose, T. Ohmi(1993), Advanced Development Process for Ultra Fine Photoresist Patterns, IEEE Transactions on Semiconductor Manufacturing 6(3), 269–273, DOI 10.1109/66.238177. https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf

[확립: 해당 시험] 연구는 1.5–3.0% 범위에서 13개 농도를 조사하고 노광·비노광 용해율 비를 비교했다. 일반 공정에서는 2.1 wt% 부근에서 선택비 약 2100이 보고되었다(Fig. 5). PEB를 포함한 경우에는 1.8–3.0 wt% 조사 범위에서 같은 형태의 정점이 나타나지 않았다(Fig. 7). Fig. 4는 두 농도에서의 비노광 막 손실의 시간 의존성, Fig. 1은 계면활성제 유무에 따른 젖음·현상 균일성 차이를 보여준다. Fig. 4의 선과 서술의 농도별 순서에 대해서는 스크린샷 확인 실패로 본 보고서가 어느 쪽의 유도지연이 더 큰지 단정하지 않는다. 원문 §II–III-D. 해당 기기 Nanospec의 교정 불확도와 raw time series는 not found.

$$S(c,T,\text{PEB};t_*)=\frac{R_e(c,T,\text{PEB};t_*)}{R_u(c,T,\text{PEB};t_*)}.$$

R_e, R_u는 노광 및 비노광 속도[nm/s], S는 무차원. 이 연구의 노광측 속도는 시작 후 5 s의 값을 선택한 것으로 서술된다. 분모의 속도가 표면 억제로 시간에 따라 변하면 S는 시간을 명시해야 재현 가능한 관측량이 된다. 원 연구의 모든 데이터에 적용된 동일 분모 시점 및 기기 오차는 not found. 위 문헌.

[연역] 양의 R_e,R_u에서 농도 c에 대한 미분은

$$\partial_c\ln S = \partial_c\ln R_e-\partial_c\ln R_u.$$

농도 상승으로 양쪽 모두 빨라지더라도 선택비가 좋아진다는 결론은 나오지 않는다. 반대로 선택비 개선이 노광부의 빠른 제거를 보증하는 것도 아니다. 이 식에 기반하여 AMS의 '농도 증가' 제안은 노광부 clear time과 비노광부 dark loss를 각각 확인하는 조건부 레버로 바꾼다. 실험적 근거는 위 Shimada 논문이다.

### 3.3 온도 상승이 속도 감소로 이어지는 경우

[확립: 역전 보고 / 논쟁: 설명] 이재훈, 노지훈, 정인희, 강성모, 강보석(2025), Molecular-scale spectroscopic insights on temperature-induced dissolution inhibition in DNQ/novolac photoresists, Macromolecular Research 33(12), 1765–1770. 공개 초록에서 중간 온도 구간의 음의 겉보기 활성화에너지 및 수화·고분자 재배열을 포함하는 해석을 확인했다. 논문 전문, 구체 온도 경계와 회귀 계수 및 raw spectra는 이번 조사에서 not found. https://doi.org/10.1007/s13233-025-00445-z ; https://pure.skku.edu/en/publications/molecular-scale-spectroscopic-insights-on-temperature-induced-dis/

[정의] Arrhenius 형태 R=A exp[-E_a/(R_g T)]에 대해 국소 겉보기 활성화에너지는

$$E_{\rm app}=-R_g\,\frac{d\ln(R/R_{\rm ref})}{d(1/T)}
=R_gT^2\frac{d\ln(R/R_{\rm ref})}{dT}.$$

A와 R_ref[nm/s], T[K], R_g[J/(mol·K)], E_app[J/mol]. 이 식에서 E_app<0이면 고정된 다른 입력 조건에서 온도가 높아질수록 R이 작아지는 국소 구간이다. 단일 온도 상수와 단조 제약을 갖는 적합식은 이를 표현할 수 없다. E_app가 음수라는 사실만으로 하나의 기본 반응의 에너지 장벽이 음수라는 뜻도 아니다. 위 논문은 DNQ 계열의 근거이고 DUV CAR 전용 음의 활성화에너지의 독립 측정값은 not found. 기존 일반 조사의 APEX-E 데이터와 섞어서 평균하지 않는다.

### 3.4 분자량, 이온화, 온도 및 유동에서 범위의 끝은 무엇인가

| 공개 시험/반증 영역 | 출판 측정 조건 또는 계수 범위 | 적용 금지 또는 미발견 |
|---|---|---|
| Tsiartas et al.(1997), PHS 염기 농도 의존성 | Table 2의 PHS 표본 M_n은 3230–29700 g/mol 범위; Mw 및 분산도 별도, half-thickness 속도와 puddle 조건 | 이 범위는 PHS 시료 집합이지 DUV 레지스트의 속도 계수 허용 범위 아님. https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Tsiartas_Macro_v30_p4656_1997.pdf |
| Burns(2003), 페놀계 겔의 미검출 | 광학 해상도 약 10–20 nm | 이보다 얇은 겔의 부재를 보증하지 못함. 독립 r_0, λ_s의 목표 DUV 범위 not found. https://citeseerx.ist.psu.edu/document?doi=db24387fb2f7501a351d440f1ec0422567f5c9c3&repid=rep1&type=pdf |
| Shimada et al.(1993), 농도·PEB | TMAH 1.5–3.0 wt% 조사; PEB 포함 Fig. 7의 1.8–3.0 wt% | 다른 재료·현상 방식에 최적 2.1 wt% 고정 금지. https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf |
| Robertson et al.(2001), UV26/UV113/EPIC V5 | Table II의 레시피 및 CAR dose 0–100 mJ/cm²; 표의 속도 계수는 적합값 | 양 끝 10%씩 제외, 저활성화 CAR 시험하지 않음; 표면·기판 계수 및 농도/온도 외삽 운영창 not found. https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf |
| Prabhu et al.(2007), 모델 193 nm 계열 | PMAdMA Mn=8800 g/mol, 분산도 1.18, PAB 130°C/60 s; 모델 반응경계 PEB 130°C/15 s; 0.065 mol/L TMAH 계열의 중성자 대비 실험 | 특수 산 공급층/동위원소 대비 구조를 일반 제품의 blanket 시간계열로 오인 금지. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 |
| Mpatzaka et al.(2020), e-beam 양성 및 음성 | AR-P 6200.09 380 nm, amyl acetate; AR-N 7520.18 770 nm, 0.16 N TMAH; 24°C 실험 환경, 100 keV 전자 노광 | 광 노광 mJ/cm²와 전하 dose μC/cm² 혼합 금지. 실제 DUV 전이 계수 not found. https://doi.org/10.1016/j.mne.2020.100070 |
| Lee et al.(2025), DNQ/novolac | 온도 역전 및 분광학적 해석; 공개 초록 | 수치 온도 구간, 반복 실험과 E_app 불확도 not found. https://doi.org/10.1007/s13233-025-00445-z |

[제안] 모델 운영창은 단순히 농도 최솟값~최댓값, 온도 최솟값~최댓값의 직사각형이 아니다. 실제 시험된 material ID, lot, exposure/PEB, 막두께, 액 종류, 공급 모드, 측정 대상, 계측 가능 영역의 조합을 명시한다. 새 조합은 UNVALIDATED, 검출 실패는 INCONCLUSIVE, 레짐 위반은 OUT_OF_DOMAIN 또는 UNSUPPORTED_PHYSICS로 반환한다. 새로운 독립 측정이 없는 영역은 수치 결과를 낼 수 있어도 공정 최적화의 승인 후보가 될 수 없다. 근거: 위 표 및 NASA 모델 신뢰성 표준 https://standards.nasa.gov/node/263

## 4. (d) 공개 막 두께 시계열 — 반증 자료로는 유용하지만 정량 검증에는 부족한 경우

### 4.1 새로 확인한 자료 위치와 사용 권한

다음 표는 기존 S104의 공개 자료 목록과 다른 문헌 중심이다. 논문 그림·계측 범위와 원시 파일의 가용성은 구별한다. 그래프를 디지털화하여 만든 수치를 raw로 부르지 않는다.

| ID | 논문 및 원문 위치 | 관측량/노광 조건 | 계측 정보 및 불확도 | 판단 |
|---|---|---|---|---|
| C-D1 | Shimada et al.(1993), IEEE TSM 6(3), p.272, Fig. 4(비노광 손실 vs 시간), Fig. 5/7(선택비 vs 농도), https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf | 두 TMAH 농도의 비노광 두께 감소[nm] vs s; 선택비는 별도 | Nanospec; 점별 불확도 not found; 동일 조건 exposed h(t) raw not found | 농도 및 초기구간 반례, 완전한 paired series 아님 |
| C-D2 | Burns(2003), UT Austin PhD, Ch.5 Fig. 5.3(p.134), 5.4(p.135), 5.12–5.13, Ch.7 Fig. 7.15, https://citeseerx.ist.psu.edu/document?doi=db24387fb2f7501a351d440f1ec0422567f5c9c3&repid=rep1&type=pdf | 캐스팅 용매를 바꾼 두 막의 h(t), 속도 깊이 곡선, 용매 농도 깊이; exposed/unexposed 쌍은 아님 | 간섭계/타원계, 겔 검출 해상도 10–20 nm; 시계열 점별 확장불확도 not found | 표면 억제 유무 판별용 |
| C-D3 | Mpatzaka et al.(2020), Micro and Nano Engineering 9, 100070, Fig. 7(p.6), Fig. 9(p.7), https://www.sciencedirect.com/science/article/pii/S2590007220300253/pdf | AR-N 7520.18 노광 dose별 h[nm] vs s; AR-P 6200.09 노광량별 h(t); 비노광 양성부 제거 미검출 본문 | WLRS+약 1090 nm SiO₂, R²≈0.98(스펙트럼 적합); 저자 주장 1 nm 수준 두께 검출 가능, 직접 Si의 한계 약 15 nm; 점별 u_h, u_t, raw CSV 및 비노광 양성 전체 h(t) not found | 유기 현상 양성부의 비선형 vs 선형 비교; 0-dose null 진술은 원시 점열 아님 |
| C-D4 | Kudo et al.(1996), J. Photopolym. Sci. Technol. 9(1), 121–130, Fig. 10(p.128), 11(p.129), https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja | CX482N의 unexposed 및 50/100/200/400 mJ/cm², 정면/이면 노광, h[µm] vs s | PAB 100°C/60 s, developer #80 침지. 별도 막 균일도 ±0.01 µm 보고; 이것은 두께 기기 불확도가 아님. developer 농도·온도와 점별 불확도 not found | 공개 노광/비노광 그림 쌍 및 방향 반례, 음성톤으로 분리 |
| C-D5 | Prabhu et al.(2007), JVST B 25(6), Fig. 6 이후 및 §II, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 | 액중 현상 후/린스 후/건조 및 깊이별 조성·팽윤 상태 | NG-7 중성자 반사율, 입사 파장 4.75 Å; 점별 blanket h(t) 및 제조라인 uncertainty not found | 연속 시간계열이 아닌 독립 물질상태 반증 |
| C-D6 | Robertson et al.(2001), Proc. SPIE 4404, Table III–IX 및 Fig. 2–8, https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf | M 대 벌크 속도, 일부 실측 깊이에서 계산된 M | Perkin-Elmer 5900, RDA-790; 입력 M의 독립 검증과 raw h(t) 및 uncertainty not found | 모델 형태 비교/계수 상호검사 자료; 잔막 검증에 직접 사용 금지 |
| C-D7 | Wallow et al.(2002), Proc. SPIE 4690, 299–312, https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution | V2 methacrylate의 액 흡수, 정상 용해, 겔 감쇠 | 임피던스 QCM. 공개 초록만 확인. raw figure 위치/두께 환산 불확도 not found | 메커니즘 반증; 수치 채점 제외 |

[보충] 기존 일반 조사에서 이미 사용한 Zenk(1996), UC Berkeley Memorandum ERL-96-30, Fig. 3의 ML93 중간 노광 dose에서는 비균일 용해로 간섭계 신호가 잡음화되어 두께 정보가 사라졌다는 본문 설명이 있다. 이는 관측 누락이 실제 용해 상태에 의존할 수 있는 사례다. 무작위 누락을 가정한 보간 또는 정상적으로 측정된 샘플만 평가하는 절차는 문제가 된다. 음성톤 대리 반례로만 활용한다. https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf

### 4.2 구체적인 실패/반증 사례

**C-D3: 동일한 양성 e-beam 재료에 대한 상수속도 반증.** Mpatzaka et al. 본문 §3.3.2는 ≥225 μC/cm²에서 속도가 일정한 것으로 보고하지만, 125 μC/cm²에서 0–40, 40–47, 47–81, 81–90 s의 네 구간을 구별한다. 저자들은 용해와 용매 확산의 결합을 가능한 설명으로 제시한다. 비노광부의 제거는 검출되지 않았다. 수치 구간은 본문에 명시된 값이며 도표 자동 설명의 경계 숫자와 다른 부분은 원문 본문을 우선한다. 양성 DUV TMAH에서 같은 현상이 같은 시간척도로 일어난다는 증거는 아니다. https://doi.org/10.1016/j.mne.2020.100070

**C-D4: 동일 노광량에서 방향에 따라 달라지는 유도와 박리.** Kudo, Nozaki, Nanjo, Yamaguchi, Nagao, Okazaki, Pawlowski(1996), J. Photopolymer Science and Technology 9(1), 121–130의 §5는 CX482N의 비노광 평균 용해율을 약 2000 nm/min, 200 mJ/cm² 노광 시 약 74 nm/min으로 보고한다. 400 mJ/cm²에서는 유도시간이 최대 약 70 s로 길어졌다. 이면 노광에서는 초기 유도기간이 나타나지 않았고, 200·400 mJ/cm²의 정면에서 빠른 두께 감소는 패턴 박리의 영향이라고 저자들이 설명했다. https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja . [단위 환산] 위 두 평균값은 약 33.33 및 1.23 nm/s이며 나누기 60으로 환산했다. 이것들은 벌크 고유 속도가 아니며 음성톤의 수치다. 구체 그림 점 좌표를 디지털화한 값은 not found.

**C-D5: 반응이 끝난 것과 최종 잔막의 구별.** Prabhu et al. Fig. 6과 뒤따르는 깊이별 프로파일은 잔존 팽윤층에 대한 실험으로 활용한다. 이 경우 정규화된 잠상 경계를 정확하게 재현했다고 해서 wet/dry 형상까지 정확하다고 할 수 없다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747

### 4.3 계측 해상도·검출한계·정확도·불확도의 혼동

[관행/실험] Mpatzaka et al.(2020)은 반사율을 정해진 광학 상수와 기판 조건 하에서 역산하였다. 광학 모델과 스펙트럼 사이 R²가 높아도 두께의 독립 참값과 비교한 오차가 자동으로 작아지는 것은 아니다. 동일한 두께가 아니라 서로 다른 광학상수·두께가 비슷한 스펙트럼을 만들 수도 있다는 것은 다음 단순 광경로 관계에서 설명된다. https://doi.org/10.1016/j.mne.2020.100070

[연역: 단일층의 정상입사 위상 근사]

$$\varphi \simeq 4\pi n_{\rm opt}h/\lambda,\qquad
\delta\varphi \simeq (4\pi/\lambda)(n_{\rm opt}\delta h+h\delta n_{\rm opt}).$$

φ는 rad, n_opt는 굴절률(무차원), h 및 λ는 같은 길이 단위. 다층 반사율의 정확한 식이 아니라 식별성 문제를 보이는 단순화다. n_opt의 변화가 두께 변화와 상쇄될 수 있다. 팽윤이나 조성 변화가 있는 경우 n_opt를 초기값으로 고정하고 h만 추정한 결과는 별도 검증이 필요하다. QCM에서도 액 흡수 및 겔의 점탄성 응답이 있으면 고체 두께 환산이 추가 가정을 요구한다. Wallow et al. 임피던스 QCM 근거: https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution

[정의] 실제 용해 속도를 작은 구간 차분으로 측정할 때

$$\hat R_i=\frac{h_i-h_{i+1}}{\Delta t_i},\qquad
u^2(\hat R_i)\simeq
\frac{u^2(h_i)+u^2(h_{i+1})-2\,{\rm cov}(h_i,h_{i+1})}{\Delta t_i^2}
+\frac{\hat R_i^2 u^2(\Delta t_i)}{\Delta t_i^2}.$$

h_i[nm], Δt_i[s], R_i 및 u(R_i)[nm/s]. 마지막 항은 시간차 오차를 두께 오차와 독립이라고 한 1차 근사다. 실제 상관이 있으면 교차 항도 필요하다. 차분 간격을 무조건 줄이는 것이 속도 오차를 줄이지는 않음을 식에서 알 수 있다. 일반 불확도 전파 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

[정의/제안] 첫 유효 측정이 t_b 이후이고 두께 변화 검출한계가 δh_det라면 t_b 이전의 곡선을 실제로 관측하지 못했다. 특히 clear가 t_b 이내라면 clear 시각은 구간 검열로 보고한다. 비노광부에서 관측된 변화가 검출한계 미만인 경우, 단조 감소 및 측정계약이 충족될 때 평균 R_u의 상한을 δh_det/Δt로 표현할 수 있지만, R_u=0이라고 치환할 수는 없다. R_e/R_u의 분모가 이 상태라면 무한 선택비를 출력하는 대신 하한 또는 판정 불가로 기록한다.

Vesters, De Simone, De Gendt(2017), J. Photopolym. Sci. Technol. 30(6), 675–681의 Eq.1은 계측 blackout 및 필요한 최소 표본 수에 따라 측정할 수 있는 최대 속도가 제한됨을 제시한다. 이 논문은 일반 조사에도 포함됐으므로 기기 검출한계 설명에만 사용한다. https://doi.org/10.2494/photopolymer.30.675 ; https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en

[제안] 반증 라이브러리에는 measured, below_detection_limit, cleared_before_first_sample, optical_fit_failed, saturated, detached, missing, unknown_uncertainty를 개별 데이터 품질 상태로 둔다. 삭제·제로 대체·중간값 대체에 따라 모델 등급이 바뀌는지 민감도 시험을 한다. 실제 목표 DUV 기기의 u_h 및 u_t, raw exposed/unexposed 시계열, 표준시료 교정 원장: not found. 새로운 C-D 자료도 이 결측을 해결하지 못했다.

## 5. (e) 독립 held-out 검증을 통과하기 위한 반증 시험 설계

### 5.1 공개 반증용 시험과 실제 미공개 검증의 분리

본 보고서는 이미 원문을 읽었기 때문에 그 그림을 다시 적합·채점하고 'blind validation'이라고 할 수 없다. C-D1–C-D7은 known challenge set으로 등록한다. 원시 수치와 점별 측정 불확도가 없는 그림의 적합은 모델 형태의 모순을 찾는 데 사용하되, 생산 정확성 승격에는 사용하지 않는다. 독립 검증을 이미 마쳤다는 문헌 증거: not found.

[제안] 아래의 H-C1은 연구실 또는 제조팀이 신규로 수집하고 별도 담당자가 관측을 봉인하는 검증 계약이다. 목적은 표면 억제, 벌크 속도, 경계 이력 가설을 구별하는 것이고, 특정 제품의 양산 레시피 추천이 아니다. 소재는 기존 S104의 비교 기준과 같은 APEX-E 또는 실제 사용하는 단일 양성 CAR로 한정한다. 실제 목표 레시피와 안전·장비 운영 허용값은 공정 담당자가 확정해야 한다.

### 5.2 H-C1: 목표 양성 DUV의 사전등록 독립 확인

아래 수치는 시험 설계 예시이며 생산 또는 출판 측정값이 아니다. 범위의 출발 근거는 Mack, Maslow, Byers(1999)의 APEX-E 데이터와 본 보고서의 농도·표면 상태 의존성 반례다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf ; https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf

| 요소 | Calibration(모델 선택 전) | Held-out H-C1(관측 봉인, 전체 웨이퍼/레시피 단위 분리) |
|---|---|---|
| 레지스트 | 동일 제품과 lot, 초기 h0 별도 계측 | 동일 제품의 다른 웨이퍼; 초기 h0 독립 계측 |
| 노광 이력 | 248 nm를 쓰는 제품이면 0, 충분 노광, 중간 dose의 사전 선택값. 실제 dose 및 PEB 기록 | 0 및 중간 E_*와 충분 노광 E_hi의 세 패치. E_*는 calibration으로 정한 전이영역 내부에서 사전에 고정 |
| 초기 두께 | 예: h_A=800 nm와 h_B=1000 nm의 목표값(실제 계측치 사용); 제품 허용 범위 내에서만 적용 | 예: 900 nm의 목표값 또는 별도 승인된 새 두께. 수치가 생산 레시피임을 주장하지 않음 |
| PAB/PEB | 제품별 승인 온도·시간과 대기 이력을 모든 표본에 기록 | 동일 이력, 별도 관리하는 변형 PEB는 H-C2로 분리 |
| 현상 농도·온도 | 예: 0.26 N, 20°C 및 25°C의 정조건; 레시피 적합성 확인 후 채택 | 예: 0.26 N, 23°C 고정 접촉; 사용 시 동일 농도에서 보간된 예측을 평가. 원 문헌 범위를 생산 보증으로 쓰지 않음 |
| 시간 이력 | 접촉 전/접촉 후 초기 빠른 측정 및 중기·말기; wet과 dry 기준 확보 | t=0 실제 접촉, 미리 정의한 모든 t_i에서 h_wet(t_i); 예: 1, 2, 5, 10, 20, 40, 60 s의 파괴 또는 비파괴 측정 및 독립 종점 린스/건조 측정. 빠른 clear가 있으면 더 빠른 계측이 필요한지를 calibration에서 미리 정함 |
| 반복과 분리 | 독립 웨이퍼 반복 및 별도 표준시료의 측정계통 분석 | 동일 웨이퍼 시간점은 통계적으로 독립 반복으로 세지 않음. 반복 수는 calibration 분산과 검출하려는 차이로 사전 결정 |
| 결과 | 적합된 모델/공분산/입력 범위·관측식 및 계산 코드 고정 | 모델을 수정하지 않은 예측과 암호학적 해시 먼저 보존한 뒤 관측 공개 |

수치 예시는 승인되지 않은 공정 조건을 현장에서 실행하라는 뜻이 아니다. 실제 E_*, E_hi의 절대 수치, 목표 레지스트에 맞는 PEB·린스·건조 레시피 및 제품 허용 범위: not found(사용자 공정 사양 미제공). 시험 전에 recipe_manifest에 채워야 한다. 이를 빈 필드인 상태로는 실행 가능한 실험으로 판정하지 않는다.

[제안] H-C2는 같은 총 시간·평균 농도라도 서로 다른 이력을 갖는 교차시험이다. 예를 들어 허용되는 두 농도 c_A,c_B에서 앞 절반/뒤 절반 순서를 A→B와 B→A로 바꾸고, 전환 시간과 웨이퍼 접촉 농도를 계측한다. 고정 m, 비팽윤, 완전 혼합, 표면항이 농도와 무관하게 분리되고 시간-깊이 경계가 없다는 가설에서는

$$\dot z=R_B(c(t))f_s(z)
\quad\Rightarrow\quad \int_0^{z(t)}\frac{du}{f_s(u)}
=\int_0^t R_B(c(v))\,dv.$$

양쪽 길이 단위 nm; u[nm], v[s]. 같은 총 적분이면 최종 z가 같아야 한다(막 소진 전에 비교). 순서를 바꿨을 때 최종 잔막 차이가 불확도를 넘어가면 이 분리 가능 모델의 반증이 된다. 팽윤 또는 다른 내부 상태·깊이별 화학 상태에 의해 순서 효과가 나타날 수 있으나, 실제 차이 관측 전에는 어느 메커니즘인지 단정하지 않는다. Wallow 등 열·조성 이력 관찰 및 위 Shimada 농도 반례에 기반한 제안이다. https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution ; https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf . 이 순서 교차시험의 실제 측정과 독립 예측값은 not found.

### 5.3 H-C3: 공개된 방향 반례 및 속도 레짐 반례

공개 그림을 활용한 두 개의 challenge를 고정한다.

| 시험 | 입력 이력(문헌) | 예측 및 판정 | 제한 |
|---|---|---|---|
| C-D3 AR-P challenge | 100 keV e-beam, AR-P 6200.09, PAB 150°C/150 s, 380 nm, amyl acetate, 24°C 환경, 125 및 ≥225 μC/cm² | 각 h(t) [nm], 국소 속도[nm/s]; 125의 4개 구간을 단일 깊이 억제식으로 설명 가능한지 확인; 고노광 선형은 M0와 비교 | Fig. 9와 §3.3.2를 이미 읽었으므로 blind 아님, 동일 배치 계측 u_h와 raw not found. https://doi.org/10.1016/j.mne.2020.100070 |
| C-D4 방향 challenge | CX482N, 100°C/60 s prebake, developer #80 침지, 정면/이면 0 및 200/400 mJ/cm² | h(t) [nm], 유도 발생의 이진 판정, 박리 상태; 노광 방향을 입력하지 않는 동일 프로파일은 두 실험을 동시에 설명할 수 없는지 검토 | 음성톤 및 안료·박리, 온도/농도/불확도 결측. https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja |

두 공개 시험은 모델의 주장 범위를 줄이는 용도이지 우리 양성 CAR의 예측 오차를 숫자로 정당화하는 용도가 아니다.

### 5.4 평가 지표와 사전 공차: 실패를 숨기는 지표를 피하라

[정의/제안] 그룹 g=(재료, 웨이퍼, 노광 상태, 레시피, 관측 방식)에서 유효 관측 N_g개를 사용한다.

$$e_{gi}=\hat h_{gi}-h_{gi}^{\rm obs}\ [\mathrm{nm}],\quad
\mathrm{RMSE}_g=\sqrt{\frac{1}{N_g}\sum_i e_{gi}^2}\ [\mathrm{nm}],\quad
B_g=\frac{1}{N_g}\sum_i e_{gi}\ [\mathrm{nm}].$$

$$\mathrm{MAE}_g=\frac{1}{N_g}\sum_i|e_{gi}|\ [\mathrm{nm}],\quad
E_{{\rm max},g}=\max_i |e_{gi}|\ [\mathrm{nm}].$$

N_g는 관측 가능한 사전 지정 시간점의 개수이며 반복 실험 수와 동일하지 않다. 결측·검열 자료는 제외 이유와 별도 판정을 보고한다. 모델에 유리한 clear 이후 0 관측만을 길게 추가하여 RMSE를 낮추지 않도록 평가 시간 그리드와 종료 규칙을 동결한다.

$$\Delta L_u=\hat L_{u,\rm dry}-L_{u,\rm dry}^{\rm obs}\ [\mathrm{nm}],\quad
\Delta t_{\rm clear}=\hat t_{\rm clear}-t_{\rm clear}^{\rm obs}\ [\mathrm{s}].$$

t_clear는 사전에 고정한 검출 한계 이하로 내려가는 시각이며 실제 관측이 구간 검열이면 예측과 구간 사이의 불일치를 평가한다. 노광부가 완전히 제거되었을 때 h=0을 분모로 하는 백분율 오차는 정의되지 않는다. 따라서 절대 nm 및 필요시 h0로 정규화한 별도 지표만 사용한다.

[제안] 평균으로 중요한 반례를 가리는 문제를 방지하려고 노광 상태별 macro RMSE와 각 그룹 판정을 함께 기록한다. 예를 들어 group 평균을 사용하는 경우

$$\mathrm{MacroRMSE}=\frac1G\sum_{g=1}^G \mathrm{RMSE}_g,$$

G는 사전 지정하고 평가 가능한 그룹의 개수. 개별 웨이퍼 실패가 평균 합격으로 바뀌지 않도록 중요 종점은 별도 hard gate를 둔다. 일반 근거: Robertson et al.(2001) §5의 데이터 분포·적합 가중 문제, https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf ; NASA 모델 검증 원칙 https://standards.nasa.gov/node/263

공차 δ_e, δ_u [nm] 및 δ_clear[s]는 모델 결과를 보기 전에 다음 절차로 정한다.

1. downstream 식각에서 보존되어야 하는 최소 잔막과 최대 허용 노광부 잔막, 공정 시간을 공정 책임자가 정한다. 제품별 값은 not found.
2. 이미 검증한 downstream 모델 또는 별도 실험으로 현상 오차에 배정할 수 있는 예산을 산정한다. 예컨대 식각 산출량 y의 허용오차 δ_y와 두께 민감도 상한 K_y[단위(y)/nm]가 독립적으로 확보되었다면 δ_h≤δ_y/K_y로 배정할 수 있다. 다른 오차 요인이 있으면 예산을 나눈다. 이는 설계식이며 실제 K_y는 not found.
3. calibration 전에 지정된 표준시료와 반복으로 계측 uncertainty를 계산한다. 시간 위치 오차와 h0 공유오차도 포함한다. 목표 공차보다 계측 능력이 부족하면 공차를 늘려 합격시키지 않고 INCONCLUSIVE로 선언한다.
4. 모델 종류와 계수, 레시피, 관측 시점, 중요 종점, 보류 규칙, 허용오차를 버전·hash로 동결한다. 관측 공개 후 파라미터를 수정하면 새로운 검증 실험을 요구한다.

공차는 측정능력만으로 정하는 것이 아니며 생산 목적과 사용자의 요구에 의해 정해져야 한다. 일반 불확도 근거: NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; NASA https://standards.nasa.gov/node/263

[정의/제안] 개별 오차와 확장불확도 U_e에 대하여

$$u_e^2=\mathbf c^\top\Sigma\mathbf c,\qquad U_e=k u_e.$$

Σ는 계측 및 사전 지정 예측 입력의 공분산, c는 오차에 대한 감도벡터, u_e와 U_e는 nm, k는 사전 선언한 coverage factor. 그림에서 추출할 때 digitization 오차를 분리한다. 예측의 구조적 실패를 무제한의 uncertainty로 덮지 않는다.

| 판정 | 사전 계약 |
|---|---|
| PASS | 유효 운영창, 중요 종점 모두에서 |e|+U_e≤δ, 그룹 기준 및 물질수지 조건 충족 |
| FAIL | 중요 종점에서 |e|−U_e>δ이거나, 확정된 상태·방향·순서 효과 반증을 모델이 설명하지 못함 |
| INCONCLUSIVE | 오차 구간이 경계와 겹치거나 계측 한계·누락·불확도 미제공으로 판단 불가 |
| OUT_OF_DOMAIN | 검증되지 않은 재료/레시피/기판/관측 레짐에 적용된 예측. 정량 합격으로 집계하지 않음 |

위 guard band는 공학적 제안이지 특정 표준이 의무화한 반도체 생산 공차가 아니다. 실제 수치 공차, 실험 반복 수, 독립 H-C1~C3의 채점 결과: not found.

### 5.5 반증 시험을 통한 모델 비교와 독립성 조건

[제안] 비교 대상은 동일 입력·측정 계약을 쓰는 다섯 모델이다.

| 모델 | 검증되어야 할 추가 가정 | 이 모델이 더 좋은 경우 | 즉시 승격 금지 신호 |
|---|---|---|---|
| M0 | 일정 또는 측정표 기반의 평균 속도, 비팽윤 | 고정 레시피의 충분 노광에서 선형 h(t), 기능상 종점만 필요 | dose·시간별 오차, 표면 구간 실패 |
| M1 | Mack 벌크 속도 상태함수, m 추정의 유효성 | 독립 보호기/속도 계측으로 저속·전이·고속 동시 만족 | 벌크 적합만 좋고 h(t) 실패 |
| M2 | M1 + 깊이 기반 표면 억제, λ_s 및 r_0 식별 가능 | 동일 재료에서 초기 억제 재현, 추가 독립 관측이 지지 | no inhibition, λ_s-r_0 비식별, 초기 측정 누락, 순서 효과 |
| M3-CI 또는 대체 표 | 임계 이온화 또는 고유 notch/비단조 속도 표현의 독립 근거 | 별도 재료에서 기존 함수가 전이구간을 설명 못함 | 학습 오차 감소만 있고 held-out 변화 없음 |
| M4-state | 팽윤/겔/농도 경계·열 이력·박리 등 별도 상태와 독립 관측 | wet/dry, 순서 및 용해·박리 분리의 반증을 만족 | 추가 계수 전부를 잔막 하나에 적합; 공분산/불확도 미확인 |

목적에 맞게 M0의 성능을 기준으로 평가한다. 두 모델의 차이가 작고 독립 검증 불확도 범위에 있다면 간단한 모델을 유지한다. M2가 특정 재료에서 M0보다 유의하게 낫다는 보편 실험 근거: not found. 신규 계수는 가설을 늘린 만큼 더 강한 측정 요구를 가져온다. 모델 계층의 근거 문헌: https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf ; https://doi.org/10.1116/1.3117346 ; https://doi.org/10.1016/j.mne.2020.100070 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747

## 6. 실제 시뮬레이터에 넣을 반증 중심 구현 계약

[제안] 이산시간 공통 엔진은 한 틱 내 개발액 접촉 시작·변경·종료를 사건으로 처리하고 물리 적분은 초 단위로 분리한다. 고정 조건의 M0 갱신은

$$z_{k+1}=\min(h_0,z_k+R_{B,k}\Delta t_k).$$

M2에서 z<h0 및 r_0>0, R_B,λ_s,r_0가 스텝 내 고정이면 §2.2 적분식의 정확한 역변환을 사용할 수 있다. 그 조건이 깨지면 event-aligned substeps 또는 적응적 적분으로 처리한다. clip은 수치적 음수 방지이지 모델 검증이 아니다. M4의 팽윤 변수에는 단조 감소 조건을 적용하지 않는다.

[제안] 검증용 상태 기록 예:

    MaterialState:
      material_id, lot_id, tone, developer_family
      h0_dry_nm, polymer_equivalent_nm, wet_swelling_nm
      latent_state_kind, m_profile, prebake_history, peb_history
      developer_bulk_history, developer_surface_state, temperature_history
      actual_contact_time_s, rinse_state, dry_state, detached_state
      observation_mode, domain_id, model_id, coefficient_provenance
      detectability_status, validation_status, uncertainty_record

제안하는 최소 상태 시험:

| 테스트 | 실패로 판정하는 조건 |
|---|---|
| timestep half test | Δt를 반으로 하여 물리 시간·사건 조건을 동일하게 했는데 수치 오차 예산을 초과 |
| checkpoint/replay | 동일 입력으로 상태 복구 후 진행했을 때 원래 경로와 불일치; 계면 상태·gel 및 elapsed time 누락 |
| censored dark loss | 미검출 관측을 0 nm로 강제하거나 0으로 나눈 선택비 출력 |
| r0=1 null | 균일 m·고정 레시피에서 M2가 M0와 달라짐 |
| r0=0 degenerate | 시작점을 임의의 ε로 바꿔 검증하지 않은 유도시간을 만드는 경우 |
| surface-history swap | H-C2에서 순서 변화 차이를 명시하지 않고 평균 농도 하나로 덮음 |
| wet/dry mismatch | 팽윤으로 증가한 h_wet을 고분자 생성으로 기록하거나 wet 두께를 식각 마스크 두께로 전송 |
| regime refusal | DNQ 계수를 DUV CAR에, 음성톤을 양성톤에, 유기 현상을 수계에 무조건 전용 |
| competing fits | 서로 다른 함수·계수의 동일 데이터 적합을 각각 독립 물성으로 등록 |
| missingness audit | 비균일 용해 때문에 실패한 optical fit을 삭제하고 성공 샘플만 분모로 합격 |

이 테스트들은 수치 검증 및 모델 계약 시험이며 실측 검증을 대신하지 않는다. 근거: Mack(1987) 원식 https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf ; Zenk(1996) https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf ; Prabhu et al.(2007) https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 ; Robertson et al.(2001) https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf ; 모델 검증 일반 원칙 https://standards.nasa.gov/node/263

AMS에서 농도, 온도, 시간 레버를 제시할 때 현상 모델의 상태를 함께 노출한다. 모델 입력 변화에 따라 수치 출력이 변한다는 것은 해당 조작이 실제 목표를 개선한다는 독립 검증이 아니다. domain 밖 후보는 경제적 목적함수에 낮은 비용을 주어 순위 경쟁시키는 대신 물리 타당성 조건에서 보류한다. 기존 공통 엔진의 save/restore 설계와 연결하되 현상 레시피 전환 시점 및 관측 상태의 정확한 복원이 별도 검증되도록 한다.

## 7. 실패 및 미발견 증거 원장

| 요청된 근거 | 조사 판정 | 무엇이 추가로 필요한가 |
|---|---|---|
| 동일 조건의 독립 연구실에서 Mack 원식의 정량 재현 실패를 보고한 논문 | not found | 재료/노광/PEB/장비를 일치시킨 연구실 간 재현 시험 |
| 동일 노광·비노광 DUV CAR의 공개 원시 h(t) 배열과 점별 기기 uncertainty | not found | 공급사 또는 실험실의 교정·시간 원장 포함 raw data |
| 양성 DUV r0·λ_s의 독립 물성 범위 | not found | 다양한 h0, 초기 관측, 고정 m의 깊이별 속도 실험 |
| 온도와 농도 동시 변화시 목표 제품의 역전 경계 | not found | 동일 재료의 독립 농도·온도 격자 및 PEB 분리 |
| 팽윤/겔/계면 농도 상태의 목표 제품 독립 계수 | not found | QCM 임피던스·반사율 및 건조 기준 질량/밀도 측정 |
| 박리·불균일 용해가 실제 DUV 양산에서 나타나는 빈도 | not found | 양산 장비 이력·결함 레이블 및 표면 분석 |
| 목표 제품의 CD·식각 기능으로부터 배정된 허용 잔막 오차 | not found | downstream 기능 시험과 책임자 승인 공차 |
| H-C1/H-C2의 실제 held-out 오차[nm/s 등]와 PASS 결과 | not found | 미공개 신규 실험과 사전 동결된 예측 |
| 2025년 Lee 논문의 전문·온도범위·수치 분광 계수 | not found | 구독 가능한 전문 및 데이터 |
| Wallow 및 Hunek의 전체 원시 그림·수치 표 | not found | 접근 가능한 원문/부록 및 기기 불확도 |
| 직접 그림 화면 검증 | 일부 성공, 일부 실패 | 웹 PDF 스크린샷 캐시 오류로 일부 표와 도표는 본문/캡션 추출로만 확인; 실제 digitization이나 원시 데이터 분석은 수행하지 않음 |

조사 범위는 일반 웹 검색, 공개 학술 원문 PDF, 학술지/대학/정부 기관 서지 및 초록이다. 검색어에는 photoresist dissolution rate model failure, enhanced Mack notch, negative activation energy DNQ, critical ionization minimum base concentration, photoresist swelling no dissolution, in-situ e-beam dissolution thickness, backside exposure induction, TMAH selectivity concentration 등을 사용했다. 비공개 공급사 정보는 검색하지 않았다. 공개 자료의 부재는 존재하지 않는다는 증명이 아니다. 원문에 보고되지 않은 실험 수치, 표의 점별 불확도, 적합 오차의 단위 등을 보충 추정하지 않았다.

## 8. 추가 출처 서지 (기존 일반 조사에 없던 문헌 중심)

- Stewart Robertson, Chris Mack, Mark Maslow (2001). Towards a Universal Resist Dissolution Model for Lithography Simulation. Proc. SPIE 4404, 111–122. 저자 원문 PDF: https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf
- Chris Mack (2009). Stochastic Approach to Modeling Photoresist Development. Journal of Vacuum Science & Technology B 27(3), 1122 ff. DOI: https://doi.org/10.1116/1.3117346 ; 원문 https://www.lithoguru.com/scientist/litho_papers/2009_Stochastic_approach_to_modeling_photoresist_development.pdf
- Pavlos C. Tsiartas, Lewis W. Flanagin, Clifford L. Henderson, William D. Hinsberg, Isaac C. Sanchez, Roger T. Bonnecaze, C. Grant Willson (1997). The Mechanism of Phenolic Polymer Dissolution: A New Perspective. Macromolecules 30(16), 4656–4664. https://doi.org/10.1021/ma9707594 ; 원문 https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Tsiartas_Macro_v30_p4656_1997.pdf
- Sean David Burns (2003). Understanding Fundamental Mechanisms of Photoresist Dissolution. PhD dissertation, University of Texas at Austin. https://citeseerx.ist.psu.edu/document?doi=db24387fb2f7501a351d440f1ec0422567f5c9c3&repid=rep1&type=pdf
- Thomas Wallow, Wendy Chan, William Hinsberg, Seok-Won Lee (2002). Characterization of the Polymer-Developer Interface in 193 nm Photoresist Polymers and Formulations during Dissolution. Proc. SPIE 4690, 299–312. 공개 초록 https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution ; EPA 서지 https://hero.epa.gov/reference/3856685/
- Balazs Hunek, Edward L. Cussler (2002). Mechanisms of Photoresist Dissolution. AIChE Journal 48(4), 661–672. 공개 서지·초록 https://doi.org/10.1002/aic.690480403 ; https://experts.umn.edu/en/publications/mechanisms-of-photoresist-dissolution/
- Hisayuki Shimada, Masanobu Onodera, Toru Nonaka, Kouichi Hirose, Tadahiro Ohmi (1993). Advanced Development Process for Ultra Fine Photoresist Patterns. IEEE Transactions on Semiconductor Manufacturing 6(3), 269–273. https://doi.org/10.1109/66.238177 ; https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf
- Jaehoon Lee, Jihun Noh, Inhee Jeong, Seongmo Kang, Boseok Kang (2025). Molecular-scale Spectroscopic Insights on Temperature-induced Dissolution Inhibition in DNQ/Novolac Photoresists. Macromolecular Research 33(12), 1765–1770. https://doi.org/10.1007/s13233-025-00445-z ; 공개 초록 https://pure.skku.edu/en/publications/molecular-scale-spectroscopic-insights-on-temperature-induced-dis/
- Vivek M. Prabhu, Bryan D. Vogt, Shuhui Kang, Ashwin Rao, Eric K. Lin, Sushil K. Satija (2007). Direct Measurement of the Spatial Extent of the In Situ Developed Latent Image by Neutron Reflectivity. JVST B 25(6), 2514 ff. DOI: https://doi.org/10.1116/1.2800329 ; 저자 전체 명단 및 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747
- T. Mpatzaka, G. Papageorgiou, N. Papanikolaou, E. Valamontes, Th. Ganetsos, D. Goustouridis, I. Raptis, G. Zisis (2020). In-situ Characterization of the Development Step of High-resolution E-beam Resists. Micro and Nano Engineering 9, 100070. https://doi.org/10.1016/j.mne.2020.100070 ; 공개 PDF https://www.sciencedirect.com/science/article/pii/S2590007220300253/pdf
- Takanori Kudo, Yuko Nozaki, Yuki Nanjo, Hidemasa Yamaguchi, Kazuya Nagao, Hiroshi Okazaki, Georg Pawlowski (1996). Pigmented Photoresist for Black Matrix. Journal of Photopolymer Science and Technology 9(1), 121–130. https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja
- EPFL Center of MicroNanoTechnology (날짜 not found). Introduction to Photolithography, 개발액과 공정 실무. https://www.epfl.ch/research/facilities/cmi/process/photolithography/introductiontophotolithography/

기존 S104 문헌은 원식, 기존 계측 한계, 프로젝트 비교 기준에 필요한 경우에만 재사용했다. 여러 논문에 공통 저자나 연구진이 있음을 독립적 복수 재현으로 계산하지 않았다.

## 9. 이 관점이 우리 사례에 바꾸는 것 → 최종 권고/출처 대응표

| ID | 기존 일반 조사 이후 바꿀 점 | 판정 및 직접 근거 URL |
|---|---|---|
| CR01 | M0/M1 먼저, M2 표면 항은 독립 식별 후 선택. 다른 재료에서 억제 미검출을 허용 | 조건부 채택. https://citeseerx.ist.psu.edu/document?doi=db24387fb2f7501a351d440f1ec0422567f5c9c3&repid=rep1&type=pdf ; https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| CR02 | Mack/Enhanced Mack/Notch의 적합 계수를 물성으로 간주하지 않고 고·저속·전이 구간을 별도 채점 | 채택 제안. https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf ; https://doi.org/10.1116/1.3117346 |
| CR03 | 독립 측정 없는 CI·gel·물질전달 계수는 후속 가설로만 등록; 경쟁 메커니즘 분리 | 채택 제안. https://doi.org/10.1021/ma9707594 ; https://doi.org/10.1002/aic.690480403 ; https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution |
| CR04 | 젖은 두께, 고분자 등가 두께, 건조 잔막을 분리하고 린스·건조를 공정 경계에 포함 | 채택 제안. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 ; https://doi.org/10.1016/j.mne.2020.100070 |
| CR05 | 농도·온도 증가가 무조건 개선이라고 하는 AMS 레버 금지, PEB별·현상 방식별 평가 | 채택 제안. https://tohoku.repo.nii.ac.jp/record/53601/files/10.1109-66.238177.pdf ; https://doi.org/10.1007/s13233-025-00445-z |
| CR06 | 유동, 유효 농도, 액 교체, 잠상 및 실제 접촉 이력 저장; 순서 효과 challenge 추가 | 채택 제안. https://doi.org/10.1002/aic.690480403 ; https://www.epfl.ch/research/facilities/cmi/process/photolithography/introductiontophotolithography/ ; https://research.ibm.com/publications/characterization-of-the-polymer-developer-interface-in-193-nm-photoresist-polymers-and-formulations-during-dissolution |
| CR07 | 박리·음성톤·유기 현상·노광 방향의 대리 시험을 범용 모델의 거부 시험으로 사용 | 채택 제안; DUV 정량 검증과 분리. https://www.jstage.jst.go.jp/article/photopolymer1988/9/1/9_1_121/_pdf/-char/ja ; https://doi.org/10.1016/j.mne.2020.100070 |
| CR08 | raw/figure-only/미검출/광학 적합 실패/uncertainty missing을 명시하며 종점과 시간계열을 분리 | 채택 제안. https://doi.org/10.1016/j.mne.2020.100070 ; https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf ; https://doi.org/10.2494/photopolymer.30.675 |
| CR09 | 독립 held-out은 전체 웨이퍼·레시피 단위로 봉인, 공차와 지표를 사전 고정; 이미 본 그림은 challenge set | 채택 제안; 실제 validation not found. https://standards.nasa.gov/node/263 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.lithoguru.com/scientist/litho_papers/2001_114_Towards%20a%20Universal%20Resist%20Dissolution%20Model.pdf |
| CR10 | common physics engine의 재사용 단위는 물질수지·시간 적분·관측·판정 계약이며, 특정 재료의 경험계수는 재료 프로파일로 격리 | 채택 제안; 독립 물성 및 운영창 미확보 시 검증 완료 판정 금지. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852747 ; https://doi.org/10.1021/ma9707594 ; https://standards.nasa.gov/node/263 |

