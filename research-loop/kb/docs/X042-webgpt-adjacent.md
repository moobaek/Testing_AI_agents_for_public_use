---
id: X042-webgpt-adjacent
question_id: X042
domain: semiconductor-processes
source: webgpt-adjacent
title: 플라즈마 챔버 시즈닝과 첫 장 효과
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #19 — 식각 레시피가 같아도 직전 챔버 이력에 따라 결과가 달라지는 현상을 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X042 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X042 심화 연구 — 챔버 벽면 기억을 가진 플라즈마 공정: 촉매·수처리·제어·통계·기계학습·운영연구에서 무엇을 가져올 것인가

- 조사 기준일: 2026-11-28
- 조사 범위: 2021–2026년 발표를 중심으로 이웃 분야의 원리, 측정법, 검증법, 운영 의사결정. 필요한 경우 그 이전의 직접 플라즈마 연구는 연결 근거로만 사용.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X042/webgpt.md (master에서 GitHub 플러그인으로 열람; blob SHA 1312f65cb483e0d2f5d146dd3da08920e67cbd56).
- 기존 보고서의 벽면 플럭스 수지, Cl계 재결합 계수, HPEM, 공개 BOSCH 자료, 상태 소유권 및 기본 M0/M1/M2/M3 모델을 다시 조사 보고하지 않는다. 이번 보고서는 그 구조를 **다른 산업에서 검증하는 방법과 모델의 한계를 규정하는 방법**에 초점을 맞춘다.
- 증거 표지: [확립] 수학적으로 유도되거나 명확한 조건의 반복 관측에 기반한 원리, [실험] 해당 연구의 실측 결과, [계산] 해당 연구의 시뮬레이션/추정 결과, [방법] 문헌의 분석·설계 절차, [관행] 특정 산업 문헌에 기록된 운영, [특허] 출원인/권리자의 기술 공개로 독립 검증과 구분, [논쟁] 기작 또는 일반화가 미확정인 주장, [제안] 본 프로젝트에 맞춘 새 설계와 검증 계약. not found는 이번 검색에서 검증 가능한 공개 근거를 확보하지 못했다는 뜻이지 문헌이 존재하지 않는다는 뜻이 아니다.
- 전제: 장비별 실제 레시피, 목표층·패턴, 센서 샘플링과 오차, 제품 공차는 제공되지 않았다. 따라서 타 산업에서 측정된 수치로 플라즈마 계수를 설정하지 않는다. 시뮬레이터의 웨이퍼 단위 시계와 내부 물리 시계는 분리하며, 실제 공정 안전 승인은 별도다. 논문 수치의 재계산·데이터 다운로드·코드 실행·TAKT 실장·정량 실험은 하지 않았다.

## 0. 결론 — 기억 모델을 더 크게 만드는 것보다 기억이 실제로 식별되고 반증되는 체계를 만들자

기존 X042의 지속 상태 모델을 지지하지만, 이웃 분야에서 얻은 결론은 단순히 벽 상태를 추가하라는 수준을 넘는다.

| 분야 | 핵심 추가 원리 | TAKT에서 바뀌는 점 | 근거 URL |
|---|---|---|---|
| 자동차 삼원촉매 | 순간 저장량과 장기 저장 용량/노화는 다른 상태이며 센서 선택에 따라 식별할 수 없게 됨 | 피복률·총 잔류량·부품 열화 및 진단 센서 관측 가능성을 구별 | https://doi.org/10.1016/j.conengprac.2021.104805 |
| 이종 촉매 operando | 입력 전환 시 표면 조성·반응 출력·국소 가스의 실제 시각을 동시에 추적 | 레시피 명령 시간뿐 아니라 가스 도착, 플라즈마 안정화, 표면 신호를 기록 | https://doi.org/10.1038/s41467-021-26372-y ; https://doi.org/10.1038/s41467-025-56576-5 |
| 촉매 재생·수처리 | 세정으로 제거 가능한 축적과 세정 사이에 남는 축적을 분리; 제거 계수 별도 실험 | clean 이벤트는 완전 초기화가 아닌 상태 변환; 느린 누적 상태 유지 | https://doi.org/10.1021/acsomega.5c00824 ; https://doi.org/10.1016/j.watres.2025.124676 |
| 생물학적 시스템 식별 | 구조적 식별 가능성과 유한한 잡음 데이터의 실용적 식별 가능성이 다름 | 계수별 독립 관측, 사전 식별 검사, profile likelihood; 상태 이름만 물리적이어서는 부족 | https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1093/bioinformatics/btac748 ; https://doi.org/10.1007/s11538-025-01415-3 |
| 제어·ML | 과거 입력·출력에서 초기 상태를 추정하고 여러 스텝의 자유 전개 오차로 학습 | 다음 lot 전 상태 추정과 frozen open-loop 독립 전환 예측을 분리 | https://proceedings.mlr.press/v144/beintema21a.html ; https://doi.org/10.1016/j.automatica.2023.111210 |
| 통계·시계열 | 시간 누출 차단, 조건부·순차 예측구간, 그룹 단위 외삽 시험 | 첫 웨이퍼에 별도 편향/포함률 기준; 같은 세정 사이클을 train/test에 나누지 않음 | https://doi.org/10.1007/s10618-022-00894-5 ; https://proceedings.mlr.press/v202/xu23r.html |
| 2026년 막오염 모델 | 독립 출처 외삽에서 높은 곡선 적합도가 유지되지 않을 수 있음 | 다른 챔버·재질·레시피에 대한 허용 범위를 독립 시험으로 등록 | https://doi.org/10.1038/s41598-026-54120-z |
| 운영연구 | 레시피 순서, 경과시간, 열화 예측에 따라 세정 계획을 최적화 | 품질/위험 예측을 생산계획의 입력으로 넘기되 운영 비용을 물리 계수와 섞지 않음 | https://doi.org/10.1016/j.compchemeng.2022.107812 |

**추천 구조:** 기존 물리 모델에 (i) 제거 가능한 상태와 영속 상태의 구분, (ii) 과거만 사용하는 상태 추정기, (iii) 고정한 다단계 예측 시험, (iv) 계수 식별 및 외삽 경계 검사, (v) 품질 위험을 입력으로 하는 시즈닝/정비 스케줄러를 추가한다. 이번 연구에서 플라즈마 독립 레시피 전환 성능이 실제로 입증된 것은 아니다.

## 1. 시드 논문의 검증 상태와 조사 범위의 분리

| 시드 | 이번에 재확인한 근거 | 판정 |
|---|---|---|
| Ankur Agarwal, Mark J. Kushner (2008), JVST A 26(3), 498–512, *Seasoning of plasma etching reactors: Ion energy distributions to walls and real-time and run-to-run control strategies*. https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf ; https://doi.org/10.1116/1.2909966 ; https://cir.nii.ac.jp/crid/1360574094023871488 | 저자 공개 PDF 검색 색인에 제목·초록·서론과 Cl계 p-Si 계산 연구라는 내용이 있음. 이번 직접 PDF 열기는 timeout. APS 발표도 모델 및 PID 사례를 명시: https://meetings-archive.aps.org/gec/2007/qr1/5/ | 플라즈마 고유 기작의 계산 근거. 독립 실험 자료 아님. |
| R. Ramos, G. Cunge, O. Joubert, N. Sadeghi, M. Mori, L. Vallier (2007), *Plasma/reactor walls interactions in advanced gate etching processes*, Thin Solid Films 515(12), 4846–4852. https://www.sciencedirect.com/science/article/abs/pii/S0040609006011965 ; https://doi.org/10.1016/j.tsf.2006.10.025 | 출판사 검색 색인의 초록·서론 일부와 저자·서지를 재확인. 직접 열기는 403. 불소계 세정 잔류 AlFₓ와 기준 Cl₂ 레이저 흡수 진단을 보고 | 부분 확인. 전체 본문의 실험 시퀀스·원자료는 not found. |

위 두 논문은 기존 보고서가 이미 이용했다. 새로운 촉매·막·시스템 식별·OR 출처를 우선했다. 직접적인 etch-rate 수치와 재결합 계수 표는 기존 보고서 §4를 참고하고 여기서 반복하지 않는다. 이번 보고서에서 제시하는 신규 챔버 화학 계수의 독립 측정값은 not found.

검색은 일반 웹 검색으로 catalyst deactivation/regeneration, transient/operando spectroscopy, three-way catalyst oxygen storage, membrane fouling and cleaning, nonlinear state-space identification/SUBNET, structural/practical identifiability, forecast leakage/conformal, process scheduling with equipment changeover, first-wafer patent, semiconductor virtual metrology를 교차 조사했다. 저자 공개 PDF, 학회 원문, 출판사 HTML, 논문 데이터 가용성 및 GitHub README를 비교했다. 일부 ScienceDirect/Wiley/ACS/PMC 페이지는 접근 제한으로 검색 색인 또는 PubMed 초록만 검토했다. 아래에서 해당 한계를 밝힌다. 저자 공개 자동차 촉매 PDF는 페이지 화면과 본문을 열어 확인했다. 인용한 수치는 원문/초록에 명시된 것이며, 도표에서 임의로 디지타이징한 수치가 아니다.

## 2. 자동차 배기가스 촉매: 상태와 용량을 구별하고 관측 가능한 것만 추정

### 2.1 직접적인 대응 관계

[실험] S. Gelmini, M. A. Hoffmann, S. Onori (2021), *Design and experimental validation of three way catalyst age estimator and Fisher information analysis for optimal sensor selection*, Control Engineering Practice 112, 104805. 삼원촉매의 내부 산소 저장수준과 노화에 따른 저장 용량을 이중 확장 칼만 필터(dEKF)로 추정하고 섀시 다이나모미터 과도 주행 자료로 검증했다. wideband 대신 switch-type 산소 센서를 쓰면 논문의 모델에서 노화/저장 용량을 관측할 수 없게 되는 결과를 얻었다. 저자 공개 원문, Fig. 4 센서 위치 및 Table 1: https://pangea.stanford.edu/ERE/pdf/OnoriPDF/Journals/64.pdf ; DOI https://doi.org/10.1016/j.conengprac.2021.104805 .

[실험] 같은 논문은 68 mm 길이, 0.597 L의 단일 monolith와 서로 다른 노화 상태(Green, Mid-Life, OBD-aged)를 비교한다. 온도와 산소센서, 엔진 유량 기록을 함께 사용한다. 이 치수와 센서 구성이 아니라 **저장 상태와 저장 용량을 분리한 센서 설계**가 플라즈마 챔버에 이전할 대상이다. https://pangea.stanford.edu/ERE/pdf/OnoriPDF/Journals/64.pdf

[실험] Aldo Lanza, Djamela Bounechada, Steven Raphy, Ryutaro Sato, Lucy Phillipson, Amy Kolpin, Andrew P. E. York (2024), *The effect of the oxygen storage material on a three-way catalyst spatio-temporally resolved with Spaci-MS*, Catalysis Today, 114775. rich-to-lean 전환 동안 축방향 산소 프로파일을 측정해 저장 용량을 추정하고, Ce 저장재가 있는 촉매의 산소 breakthrough 지연을 관측했다. 출판사 색인 확인; 상세 원자료 not found. https://doi.org/10.1016/j.cattod.2024.114775

| 촉매 연구의 개념 | 챔버의 대응물(제안) | 직접 전용 금지 사항 |
|---|---|---|
| 산소 저장 수준, fraction of oxygen storage | 현재 활성 피복/반응 가능한 저장분 | 촉매의 산소·세리아 반응 계수 |
| 최대 산소 저장 용량 OSC | 벽의 유효 자리 밀도·활성 면적/잔류막 용량 | 용량의 수치나 단위 환산 없이 동일시 |
| 촉매 노화 | 반복 세정/부품 침식/누적 비휘발 잔류 | 주행거리 기반 노화 법칙 |
| upstream/downstream gas sensing | 공급 가스·배기/기준 플라즈마의 조성, 벽 관측 | 배기가스 센서를 etch 플라즈마에 그대로 설치 |
| rich/lean 입력 전환 | 가스 화학 A↔B, clean↔season↔etch | 산화환원 촉매의 활성 응답 방향 |

대응 근거는 위 두 논문과 기존 플라즈마 시드 https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1016/j.tsf.2006.10.025 이다. 이는 수학적 구조의 유사성이지 화학적 동일성이 아니다.

### 2.2 두 시간척도의 compact 저장량 모델

[제안/유도] 챔버 영역 i의 접근 가능한 저장량 q_i [mol/m²], 최대 접근 가능량 C_i [mol/m²], 점유율 s_i=q_i/C_i [1, C_i>0]를 구별한다. J_i^+, J_i^- [mol/(m²·s)]는 증착·제거 플럭스이다.

$$
\dot q_i=J_i^+(u,T_i,s_i)-J_i^-(u,T_i,s_i),\qquad
\dot C_i=g_i(u,T_i,q_i,C_i).
$$

$$
\dot s_i=\frac{J_i^+-J_i^--s_i\dot C_i}{C_i},\qquad 0\le q_i\le C_i.
$$

위 두 번째 식은 q_i=C_i s_i의 미분이다. 용량 변화가 유한하면 단순 피복 전이만으로는 동일 물질수지를 만족하지 못한다. C_i가 줄어들며 저장 물질이 방출/격리되는 경우 J^- 또는 별도 비가용 재고로 그 양을 기록해야 한다. 전체 다층 막의 양은 포화 가능한 q_i에 억지로 넣지 않고 기존 모델의 inventory state를 사용한다. C_i=0은 별도의 무활성 모드로 처리한다. 용량을 실측 없이 도입하면 오히려 식별 불가능한 자유도가 늘어나므로 초기 구현은 C_i를 독립 측정값으로 고정한다.

이 식은 촉매 논문의 계수식을 복제한 것이 아니라 저장량과 용량을 분리하는 원리를 적용한 것이다. 근거: https://doi.org/10.1016/j.conengprac.2021.104805 ; https://doi.org/10.1016/j.cattod.2024.114775 .

### 2.3 상태 추정과 물리 계수의 분리

[방법/제안] 상태 x=[q,C,T,b]ᵀ에서 b는 광학창 오염 등으로 독립 식별할 수 있는 경우에만 도입할 센서 바이어스다. 장비 이력으로 예측하는 prior와 실제 이용 가능 관측 z로 보정하는 posterior를 분리한다.

$$
x_{k|k-1}=F_{m_k,r_k,\Delta t_k}(x_{k-1|k-1},u_k;p),\quad
P^-_k=A_k P^+_{k-1}A_k^\top+Q_k,
$$

$$
\nu_k=z_k-h(x^-_k,u_k),\quad S_k=H_kP_k^-H_k^\top+R_k,
$$

$$
K_k=P_k^-H_k^\top S_k^{-1},\quad x_k^+=x_k^-+K_k\nu_k,
$$

$$
P_k^+=(I-K_kH_k)P_k^-(I-K_kH_k)^\top+K_kR_kK_k^\top .
$$

k는 사건/관측 인덱스, F는 이전 상태의 시간 전이, p는 동결된 물리 계수 벡터, A=∂F/∂x, H=∂h/∂x, P는 상태 오차 공분산(각 성분 단위 곱), Q는 과정 잡음 공분산, R은 측정 잡음 공분산(관측 단위 곱), ν는 관측 단위의 innovation, S는 innovation 공분산이다. K는 관측 단위를 상태 단위로 변환한다. 마지막 식은 Joseph 형식의 EKF 공분산 갱신이다. 이 선형화 모델은 포화나 급격한 모드 변경에서 잘 맞지 않을 수 있으므로 물리적 경계 제약과 오차 점검이 필요하다.

**중요한 이전 제한:** EKF가 값을 추정한다는 사실은 독립적 물성 측정을 대체하지 않는다. q와 b가 동일 신호에 동일 방향으로 작용하면 상태 추정기는 물리 피복 변화와 센서 드리프트를 구별하지 못할 수 있다. 실제 z가 없으면 추정 갱신 없이 prior와 그 불확도를 전달한다. dEKF로 C까지 실시간 적응하는 모델은 충분한 자극과 독립 검증 전에는 연구 후보로만 둔다. 방법 근거: https://doi.org/10.1016/j.conengprac.2021.104805 ; https://doi.org/10.1007/s11538-025-01415-3 .

## 3. 촉매 표면 과도 실험: 정상값의 상관관계보다 전환 중 직접 관측

### 3.1 2021년 반복 사건 평균화 실험

[실험] Jan Knudsen et al. (2021), *Stroboscopic operando spectroscopy of the dynamics in heterogeneous catalysis by event-averaging*, Nature Communications 12, 6117. Pd(100) CO 산화에서 총압 3.2 mbar, 9.6 sccm, 550±10 K의 실험에 CO-rich/O₂-rich 가스를 58회 교대로 인가했다. 한 주기는 145 s이고 Fig. 1은 반복 사건 평균 전후의 O 1s 스펙트럼과 분압·피복률 변화를 비교한다. 가스 전환 명령과 실제 표면 도착 사이 약 120 s의 지연 때문에 표면 신호의 특성을 이용해 사건을 다시 정렬했다. 별도의 100 mbar 실험도 보고한다. https://doi.org/10.1038/s41467-021-26372-y ; https://www.nature.com/articles/s41467-021-26372-y

이 논문에서 표면 상태와 반응 출력이 시간에 따라 함께 바뀌는 것은 관측됐지만, 가장 활성인 Pd 표면의 상태에 관한 모든 조건의 보편적 결론은 아니다. 공개 그림은 있으나 저자 요청 방식으로 데이터 제공을 명시하며 공개 원자료 직접 내려받기와 분석 스크립트 공개는 not found. https://www.nature.com/articles/s41467-021-26372-y

### 3.2 2025년의 더 빠른 분광 및 공개 데이터

[실험/논쟁] Calley N. Eads, Weijia Wang, Ulrike Küst, Julia Prumbs, Robert H. Temperton, Mattia Scardamaglia, Joachim Schnadt, Jan Knudsen, Andrey Shavorskiy (2025), *Resolving active species during the carbon monoxide oxidation over Pt(111) on the microsecond timescale*, Nature Communications 16, 1216. 시간분해 APXPS로 CO 펄스 10 Hz에 대한 반응종·표면 중간체를 동시 관찰했으며 Fig. 2의 펄스 전/상승/유지/감소 구간을 비교했다. 해당 조건에서 흡착 산소가 주된 반응종이라는 근거를 얻어 산화물의 역할에 대한 경쟁 기작을 판별했다. 표면에 많이 존재하거나 정상 출력과 상관된 종이 언제나 직접 활성 종이라는 추론은 성립하지 않는다. XPS 원자료는 Figshare DOI로 기탁했다고 명시한다. https://doi.org/10.1038/s41467-025-56576-5 ; https://doi.org/10.6084/m9.figshare.28067600 . 원자료 DOI 직접 열기는 실패했으므로 파일 내용/라이선스/실행 재현은 미확인이다.

**플라즈마로의 적용:** XPS/FTIR/OES 피크 중 가장 큰 변화나 AMS PCA의 높은 기여도를 곧바로 원인 상태로 채택하지 않는다. 원인 후보가 진정 반응에 참여하는지, 독립적으로 자극했을 때 출력이 먼저 또는 함께 변하는지 확인한다. 관측 가능한 시간해상도를 설계하되 위 촉매의 μs/ms 수치를 그대로 챔버 sampling 규격으로 전용하지 않는다.

### 3.3 명령 시간과 실제 사건 시간 분리

[제안] 장비 전환 때 다음 세 시각을 기록한다.

- t_cmd [s]: 레시피 또는 밸브 전환 명령.
- t_arr [s]: 공급/배기 압력, 교정된 가스 도착 지표 등으로 정의한 실제 입력 변화 시각.
- t_resp [s]: 표면/플라즈마 진단이 사전 지정한 상태 변화를 나타낸 시각.

지연 d=t_arr−t_cmd와 관측 반응 지연 t_resp−t_arr를 별도로 추정한다. 원문과 달리 생산 첫 웨이퍼 예측에 아직 나타나지 않은 t_resp를 사용할 수 없다. 그것은 연구용 사후 정렬 및 원인 분석에만 사용한다. 시뮬레이터는 가능한 경우 독립 step test에서 측정한 d 또는 가스 전달 모델을 사용한다.

반복 전환 시 시퀀스 j의 관측 z_j에 대해 시간 정렬 평균을 제안한다.

$$
\bar z(\tau)=\frac{1}{J(\tau)}\sum_{j\in{\cal J}(\tau)}z_j(t_{arr,j}+\tau),\quad
s_z^2(\tau)=\frac{\sum_{j\in{\cal J}(\tau)}[z_j(t_{arr,j}+\tau)-\bar z(\tau)]^2}{J(\tau)-1}.
$$

τ [s]는 실제 도착 사건 기준 상대시간, J(τ)는 해당 시간에 유효한 관측이 있는 반복 전환 수, z와 평균의 단위는 관측량 원 단위, 분산 단위는 그 제곱이다. J<2에서는 분산 미정의. 단순 평균은 전환 초기 상태가 유사할 때만 대표적이고, cycle에 따른 느린 열화가 있으면 층화하여 개별 시퀀스도 보존한다. 저자의 event-averaging 방식에서 얻은 실험 설계 원리: https://doi.org/10.1038/s41467-021-26372-y ; https://doi.org/10.1038/s41467-025-56576-5 .

## 4. 촉매 재생과 수처리: clean 이후에도 남는 상태를 정량화하는 법

### 4.1 독립 제거 실험의 모범 사례

[실험] Amaya Gil-Barbarin, Andoni Choya, Jose Ignacio Gutiérrez-Ortiz, Beatriz de Rivas, Rubén López-Fonseca (2025), *Kinetic Modeling for Coke Combustion over a Nickel Catalyst Deactivated under Methane Dry Reforming Conditions*, ACS Omega 10(16), 16841–16852. 열분석과 isoconversional/master-plot 방법으로 산화 재생 동역학을 정했다. 평균 겉보기 활성화 에너지 164.5 kJ/mol, 반응차수 1.36, 겉보기 빈도계수 1.635×10⁹ min⁻¹을 해당 탄소나노튜브 퇴적물에 대해 추정했다. 학습에 사용하지 않은 세 heating rate에서 모델과 실험의 비교를 제시했다. PubMed 및 PMC 본문 검색 색인으로 확인했으며 ACS 직접 열기는 실패했다. https://doi.org/10.1021/acsomega.5c00824 ; https://pubmed.ncbi.nlm.nih.gov/40321544/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12044565/

[방법/유도] 탄소 제거율 α를 초기량 대비 제거량으로 정의하면 그 연구가 사용한 유형의 전환율 동역학은 다음과 같이 쓸 수 있다(일반 반응차수/Arrhenius 표현).

$$
\alpha=(m_0-m)/(m_0-m_{\rm end}),\quad
\dot\alpha=A\exp[-E_a/(R_g T)](1-\alpha)^n .
$$

m,m₀,m_end는 같은 질량 단위의 시료 질량(유효 반응량 기준, 분모>0), α [1], A [s⁻¹ 또는 min⁻¹로 시간과 통일], E_a [J/mol], R_g [J/(mol·K)], T [K], n [1]이다. 재생 과정에 다른 질량 변화가 있으면 단순 α를 그대로 사용할 수 없다. 이 수치들은 니켈 촉매 열 산화의 겉보기 계수이며 플라즈마 이온·라디칼 제거 계수로 전용하면 안 된다.

[제안] 챔버의 제거 계수는 알려진 벽막을 준비한 뒤 실제 clean 노출 시간별 잔막/조성/배기 신호를 측정하여 피팅한다. 생산 식각의 전체 오차를 줄이는 데 사용한 동일 데이터에서 clean 계수를 동시에 결정하고 이를 독립 물성값으로 기록하는 일을 금지한다. 동역학 형식의 이전 근거: https://doi.org/10.1021/acsomega.5c00824 . 플라즈마 잔류의 직접 근거: https://doi.org/10.1016/j.tsf.2006.10.025 .

### 4.2 수처리에서 가역/비가역 오염을 구별하는 모델

[계산/실측자료 기반] Chenxin Tian, Tianyue Wang, Ruobin Dai, Li Wang, Zhiwei Wang (2026, 온라인 2025), *Predictive modeling of membrane lifetime for sustainable management of full-scale membrane bioreactors*, Water Research 288 Pt A, 124676. Darcy 법칙·직렬 저항·intermediate blocking 모델을 묶어 다수 운전 사이클의 투과도 변화를 설명했다. 200,000 m³/day 규모의 MBR에서 7년 자료를 이용했으며, 온도 효과와 사이클 간 비가역 오염 저항을 구분하였다. 논문이 비교한 교체 전략의 비용은 17.5% 절감으로 계산되었다. 출판사 초록/색인과 PubMed 서지 확인, 상세 검증분할 및 원자료 not found. https://doi.org/10.1016/j.watres.2025.124676 ; https://pubmed.ncbi.nlm.nih.gov/41016092/

[방법] TaeYong Woo, SangYoun Kim, ChanHyeok Jeong, SungKu Heo, ChangKyoo Yoo (2025), *Membrane-informed multi-mechanistic predictive maintenance for MBR plants: Early determination of membrane cleaning with biologically driven, physically deposited, and chemically induced fouling model*, Desalination 594, 118263. 생물학·물리 퇴적·화학 오염을 구별하는 모델과 세정 시점 예측을 결합한 사례다(출판사 초록). https://doi.org/10.1016/j.desal.2024.118263

[방법/식] 수처리의 대표적인 직렬 저항 정의는 다음과 같다.

$$
J_v=\frac{\Delta P}{\mu(R_m+R_{\rm rev}+R_{\rm irr})},\qquad
L_p=J_v/\Delta P .
$$

J_v [m³/(m²·s)=m/s]는 체적 투과 플럭스, ΔP [Pa]는 막간 압력차, μ [Pa·s]는 유체 점도, R_m,R_rev,R_irr [m⁻¹]는 깨끗한 막과 가역/비가역 오염의 수력 저항, L_p [m/(Pa·s)]는 투과도이다. 위 식의 적용은 Darcy 유형의 가정 아래이고 압력 의존·삼투압 등 효과를 별도로 고려할 수 있다. 출처: https://doi.org/10.1016/j.watres.2025.124676 ; https://doi.org/10.1016/j.desal.2024.118263 .

**전이 가능한 것은 저항식 자체가 아니라 상태 분해**이다. 챔버에서 R_rev가 클수록 etch rate가 작아진다는 식의 단조 관계를 강제하지 않는다. 벽 피복은 식각종의 소모를 줄이거나 다른 종의 발생을 증가시키는 경우도 있기 때문이다(기존 X042 및 https://doi.org/10.1116/1.2909966).

### 4.3 불완전 세정의 사건 지도

[제안] 가역 막량 h_rev 및 느린 잔류 h_slow를 등가두께 [nm]로 정의한 경우:

$$
h_{\rm rev}^+=(1-\eta_{{\rm rev},c})h_{\rm rev}^-,\qquad
h_{\rm slow}^+=(1-\eta_{{\rm slow},c})h_{\rm slow}^-+d_c .
$$

상첨자 −,+는 세정 사건 직전/직후, η∈[0,1]는 각 재고의 세정 제거분율, d_c≥0 [nm]는 세정으로 새로 생긴 별도 유효 잔류량(정의·밀도를 교정한 경우)이다. 증착으로 만들어진 종과 제거종을 원소 수지로 계산할 때에는 등가두께 대신 mol/m²를 쓰고 해당 변환을 명시한다. η=1을 기본값으로 삼지 않는다. 새 부품 교체는 세정과 다른 이벤트로, 해당 부품의 기준 상태를 초기화한다.

η의 관측 추정량은 다음과 같다.

$$
\widehat\eta=1-h^+/h^-,\qquad h^->0.
$$

세정이 새로운 막을 만드는 경우 해당 두께만으로는 η를 식별할 수 없으므로 성분별 계측이 필요하다. 저농도/영점 근처에서 분모가 불안정하면 제외 또는 상한/하한만 보고한다. 플라즈마 챔버의 보편 η_rev, η_slow, d_c 수치 범위 not found.

관련 유사 사례와 직접 기작: https://doi.org/10.1016/j.watres.2025.124676 ; https://doi.org/10.1021/acsomega.5c00824 ; https://doi.org/10.1016/j.tsf.2006.10.025 .

## 5. 생물학·제어의 식별 가능성: 하나의 clean→steady 곡선으로 무엇을 모르는지 먼저 기록

### 5.1 구조적·실용적 식별 가능성

[방법] Franz-Georg Wieland, Adrian L. Hauber, Marcus Rosenblatt, Christian Tönsing, Jens Timmer (2021), *On structural and practical identifiability*, Current Opinion in Systems Biology 25, 60–69. 구조적 비식별성과 실제 유한한 잡음 자료에서의 비식별성을 구분하며 Fisher information만 이용한 불확도 해석의 문제와 profile likelihood를 논의했다. 저자 공개 색인·초록 확인: https://doi.org/10.1016/j.coisb.2021.03.005 ; https://arxiv.org/abs/2102.05100 .

[방법/코드] Sandra Díaz-Seoane, Xabier Rey Barreiro, Alejandro F. Villaverde (2023, 온라인 2022), *STRIKE-GOLDD 4.0: user-friendly, efficient analysis of structural identifiability and observability*, Bioinformatics 39(1), btac748. 알려진/알려지지 않은 입력을 포함한 ODE의 구조적 식별·관측 가능성을 조사하는 도구이며, rational 모델에서 ProbObsTest를 제공한다. 논문 원문과 GPLv3 MATLAB 구현 공개 명시 확인. https://doi.org/10.1093/bioinformatics/btac748 ; https://academic.oup.com/bioinformatics/article/39/1/btac748/6833126 ; https://github.com/afvillaverde/strike-goldd

[방법] Alejandro F. Villaverde (2025), *Employing Observability Rank Conditions for Taking into Account Experimental Information a priori*, Bulletin of Mathematical Biology 87, 39. 초기조건·입력 특성·다수 실험 등을 관측 가능성 분석에 사전 반영하는 방법을 설명한다. 다수 실험을 결합할 때 매 실험의 초기 상태는 다를 수 있고 파라미터는 공유하는 경우를 다룬다. https://doi.org/10.1007/s11538-025-01415-3

### 5.2 동일 recipe 곡선의 비식별성을 수식으로 보여주기

[유도] 기존 M1을 정규화 상태 s에 대해 한 레시피에서 다음과 같이 재표현한다.

$$
\dot s=(s_r^\ast-s)/\tau_r,\quad
y=y_r^\ast+\beta_r(s-s_r^\ast),\quad
y(t)=y_r^\ast+\beta_r(s_0-s_r^\ast)e^{-t/\tau_r}.
$$

s, s* [1], τ [s], y·β [nm/s 등 출력 단위], t [s]. 출력만으로 진폭 β(s₀−s*)와 τ를 추정할 수 있어도 β, s₀, s*의 분리는 보장되지 않는다. 더 일반적으로 가역 좌표변환 x'=Sx에 대해 F'=SFS⁻¹, H'=HS⁻¹로 바꾸면 선형 상태공간의 동일 입력/출력 궤적을 얻는다. 따라서 신경망 잠재 좌표가 벽막량이라는 명명은 물리적 의미의 증명이 아니다.

위는 식 자체의 반례이다. 계수 중 일부를 독립 표면 측정으로 고정해야 하며, 추가 화학 B에 관련된 계수는 A 단독 자료에서 알아낼 수 없다. 관련 방법 근거: https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1007/s11538-025-01415-3 .

### 5.3 계수 진단의 실제 절차

[제안] p를 독립 계측·동적 데이터 추정·가정의 세 부류로 명확히 등록한다. 각 실험 j에서 모델 감도 J_j=∂ŷ_j/∂p를 계산한다. 측정 오차 공분산 Σ_j로 whitening하고 파라미터를 양의 기준 척도 p_ref로 정규화한다.

$$
\widetilde J_j=\Sigma_j^{-1/2}J_j\,\mathrm{diag}(p_{\rm ref}),\quad
{\cal I}=\sum_j\widetilde J_j^\top\widetilde J_j .
$$

정규화된 J와 I는 무차원이다(독립 실험 잡음 및 해당 Gaussian local 모델 가정). 수치 rank와 최소 특이값·조건수로 비식별 후보를 선별한다. 적은 관측에서 FIM의 역행렬만으로 신뢰구간을 확정하지 않는다. profile likelihood의 예:

$$
PL_i(v)=\min_{p:p_i=v}\left[-2\log L(p;\mathcal D)\right]
-\min_p\left[-2\log L(p;\mathcal D)\right].
$$

L은 실제 데이터의 likelihood, v는 p_i 단위, PL은 무차원 차이이며 적절한 정규 조건에서 likelihood-ratio 한계와 비교할 수 있다. 경계, 멀티모드, 적은 반복에서는 명목 임계값의 유효성을 별도로 검토하고 실험 반복/부트스트랩으로 보완한다. 물리적 제약에 막힌 신뢰구간과 데이터에 의해 식별된 구간을 구분한다.

| 계수/상태 | 우선 독립 실험(제안) | 실패할 때 |
|---|---|---|
| 증착/제거율 또는 τ | 알려진 피복에서 증착·제거 노출별 쿠폰/분광 | 합성 τ만 등록, a/b 분리 금지 |
| s* 및 β | 안정 상태의 독립 피복 측정과 식각 출력 | 한쪽 고정 또는 비식별로 보류 |
| 느린 잔류와 열 변화 | 세정 전후 조성 및 온도·idle 응답 | 서로 다른 idle/clean 자극 추가 |
| 센서 바이어스 b | 기준 표준 또는 광학창 교정 | 미지 바이어스와 벽 상태를 동시에 확정하지 않음 |
| 챔버 차이 | 동일 기준 레시피로 여러 챔버 반복 | 챔버별 파라미터, 공용 수치 배포 금지 |

근거: https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1093/bioinformatics/btac748 ; https://doi.org/10.1007/s11538-025-01415-3 ; https://doi.org/10.1016/j.conengprac.2021.104805 .

### 5.4 순서를 바꾸면 결과가 달라지는 최소 수학 시험

[유도/제안] F_A(s)=a s+(1−a)s_A*, F_B(s)=b s+(1−b)s_B*, a=e^(−t_A/τ_A), b=e^(−t_B/τ_B)로 두자(a,b는 여기서 이산 잔존분율 [1]이며 기존 X042의 연속 전이율 a,b [s⁻¹]와 다르다). 그러면

$$
F_B(F_A(s))-F_A(F_B(s))=(1-a)(1-b)(s_B^\ast-s_A^\ast).
$$

A,B에 동일한 누적 시간과 동일 웨이퍼 수를 투입해도 최종 상태가 다를 수 있다. a=1 또는 b=1 또는 정상 상태 동일일 때 차이는 0이다. 다음 공통 기준 레시피 C의 출력 차이를 측정하면 단순 누적 wafer count 설명과 상태 전이를 판별할 수 있다. 이는 대수적 결과이며 실제 챔버에서 항상 이만큼 변한다고 주장하지 않는다.

[제안] 동일 clean에서 시작해 A→B→C와 B→A→C를 무작위 배정하고, A/B 각 노출 시간과 소재 부하 및 C 입력을 맞춘다. C의 첫 장과 후반, 벽 상태 관측을 비교한다. A→B만 있는 훈련에서 역순 B→A를 사용한 것은 독립 외삽에 해당한다. 설계의 방법 근거: https://doi.org/10.1007/s11538-025-01415-3 ; https://doi.org/10.1038/s41467-021-26372-y .

## 6. 제어와 ML의 2021–2026년 진전: 초기 상태 재구성, 여러 스텝의 예측, 적응의 분리

### 6.1 SUBNET과 회색상자 모델

[방법/벤치마크] Gerben Beintema, Roland Tóth, Maarten Schoukens (2021), *Nonlinear state-space identification using deep encoder networks*, L4DC, PMLR 144, 241–250. 긴 입력·출력 자료를 부분 구간으로 나누어 simulation loss를 근사하고 구간 시작 상태를 과거 입력·출력으로 추정하는 인코더를 학습했다. Wiener–Hammerstein 등을 포함한 벤치마크에서 평가했다. https://proceedings.mlr.press/v144/beintema21a.html

[방법] Gerben I. Beintema, Maarten Schoukens, Roland Tóth (2023), *Deep subspace encoders for nonlinear system identification*, Automatica 156, 111210. 절단된 prediction loss 및 subspace encoder의 이론적 조건과 벤치마크를 다뤘다(출판사 색인, 저자 preprint). https://doi.org/10.1016/j.automatica.2023.111210 ; https://arxiv.org/abs/2210.14816 . 같은 저자들의 2023 ICLR 연속시간 확장: https://arxiv.org/abs/2204.09405 . 실제 라이브러리 deepSI는 SUBNET 및 연속시간 변형을 제공하며 README는 2024-12-05 비호환 리팩터링을 명시한다. https://github.com/MaartenSchoukens/deepSI . 버전 고정 없이 복사하지 않는다.

[제안] 기초 회색상자 모델을 유지하며 다음 구조를 비교한다.

| 후보 | 입력/상태 | 장점 및 반증 |
|---|---|---|
| B0 현재 입력 기준 | 현재 recipe/wafer/사전 관측 T 등만 | 기억 없는 모델이므로 초기 잔차 검사의 대상 |
| B1 노출시간·최근 recipe lag | 과거 누적·최근 n개 레시피 | 저비용 통계 기준, 동일 누적 순서 반례에서 실패 가능 |
| B2 명시적 물리 상태 | 기존 M1/M2, 독립 계수 | 데이터 적은 상황의 1순위 |
| B3 물리+observer | B2와 과거 진단·오차 공분산 | 실제 다음 lot 전 관측에 의한 보정 |
| B4 물리+학습 잔차 또는 encoder | 물리 수지, 작은 보정 함수, 필요시 잠재 상태 | 더 많은 독립 시퀀스에서 검증, 물리 의미 및 외삽은 미검증 |
| B5 순수 잠재 상태 | SUBNET/RNN 등의 비교 후보 | 예측 가능하더라도 계수 물성 인정 금지 |

인코더와 다단계 손실의 개략식(본 프로젝트용 변형):

$$
\hat x_{j,0}=E_\psi(u_{j,-L:-1},z_{j,-L:-1},m_{j,-L:-1}),
$$

$$
\hat x_{j,h+1}=F_{m_{j,h},r_{j,h}}(\hat x_{j,h},u_{j,h};p),\qquad
\hat y_{j,h}=H_{r_{j,h}}(\hat x_{j,h},u_{j,h};p)+g_\phi(\hat x_{j,h},u_{j,h}),
$$

$$
\mathcal L_H=\frac{1}{J}\sum_{j=1}^J\frac{1}{H_j}
\sum_{h=1}^{H_j}w_h\left(\frac{y_{j,h}-\hat y_{j,h}}{\sigma_y}\right)^2+\lambda\|\phi\|^2 .
$$

j는 훈련 구간(독립 실험 안에서 만든 구간일 수도 있음), L은 관측 history 길이, h는 미래 wafer 인덱스, H_j는 평가 가능한 미래 길이, J는 구간 수, σ_y [출력 단위]는 훈련 오차/측정 반복성 스케일, w_h [1]은 사전 선택한 중요도, λ는 정규화 가중치, ψ,φ는 학습 계수다. g는 출력 단위이고 물질수지를 직접 위반하는 보정은 허용하지 않는다. h 인덱스와 H_r 출력 함수는 구별한다. 실제 학습 및 검증의 독립 실험 수는 구간 수와 별도로 보고한다.

기존 물리 모델을 여러 step 연속으로 예측하지 않고 매번 관측 출력으로 강제 보정하는 teacher forcing만 사용하면 open-loop 예측의 과도오차를 숨길 수 있다. 학습에서는 짧은 구간을 활용하더라도 시험에서는 전체 전환을 자유 전개한다. 인코더로 얻은 초기 상태의 차원/좌표가 물리량인지는 독립 계측으로 연결된 경우만 인정한다. 방법 근거: https://proceedings.mlr.press/v144/beintema21a.html ; https://doi.org/10.1016/j.automatica.2023.111210 .

### 6.2 Run-to-run 제어와 검증은 다른 목표

[관행/방법] *Run-to-run control and state estimation in high-mix semiconductor manufacturing* (2007년 계열의 선행 연구, 출판사 본문 색인)은 CVD 벽 오염에 의한 drift 및 세정 후 step disturbance와 제품/장비별 control thread를 예로 든다. 최근 논문만을 뜻하는 것은 아니며 제어의 고전적 연결점으로 사용한다. https://www.sciencedirect.com/science/article/pii/S1367578807000405

[특허] Jimmy Iskandar, Jianping Zou, Parris C. M. Hawkins, James Moyne (2021 등록, 우선일 2015), US11022968B2, *Methods and systems for applying run-to-run control and virtual metrology to reduce equipment recovery time*. 정비 후 시험 wafer, 센서/계측에 따른 상태 추정, 다변량 설정 보정과 장비 복귀를 묶는 산업 기술 공개이다. 이는 2021년에 신규 과학 원리가 입증됐다는 뜻이 아니다. https://patents.google.com/patent/US11022968B2/en

[방법/제안] EWMA형 오프셋 추정기를 통계 기준으로 둔다.

$$
b_{k+1}=(1-\lambda)b_k+\lambda(y_k-\hat y_k^{\rm phys}),\qquad
\hat y_{k+1|k}=\hat y^{\rm phys}_{k+1|k}+b_{k+1}.
$$

b [출력 단위], λ∈(0,1] [1], y_k는 실제 이용 가능한 과거 계측이다. 늦게 도착한 계측은 실제 availability time에만 사용한다. 정비/레시피별 예측기 상태 전이의 정의가 필요하고, 오프셋 하나로 모든 화학/열/부품 상태를 동일시하지 않는다. 품질이 제어 목표로 복귀했다는 사실은 물리 원인이 검증되었다는 뜻이 아니다. 제어 보상이 물리 오류를 감출 수 있으므로 고정 recipe open-loop 실험과 폐루프 생산 시험을 분리한다. 근거: https://patents.google.com/patent/US11022968B2/en ; https://www.sciencedirect.com/science/article/pii/S1367578807000405 .

## 7. 최근 통계 연구가 바꾸는 검증: 독립 시퀀스, 사전 가용 정보, 외삽 및 불확도

### 7.1 미래 정보 유출 금지

[방법] Hansika Hewamalage, Klaus Ackermann, Christoph Bergmeir (2023, 온라인 2022), *Forecast evaluation for data scientists: common pitfalls and best practices*, Data Mining and Knowledge Discovery 37, 788–832. 시계열 전처리를 분할 전에 적용하는 경우, 정규화·평활화·분해 등이 미래 정보를 유출할 수 있음을 설명하고 평가 방식의 주의를 정리했다. https://doi.org/10.1007/s10618-022-00894-5

[제안] 다음 lot 예측 기준 시점 t₀의 정보 집합을 명시한다.

$$
{\cal F}_{t_0}=\sigma\{e_i,u_i,z_i,y_i:\operatorname{available\_at}(i)\le t_0\},
\qquad
\hat y_{n|t_0}=E_{\rm model}[Y_n\mid{\cal F}_{t_0},u_{n}^{\rm planned}].
$$

e_i는 사건 로그, u_i는 이미 실행된 입력, z_i는 사전 진단, y_i는 이미 도착한 품질 계측, u^planned는 사전 확정 예정 레시피이며 실제 미래의 센서값이 아니다. 기대값 표현은 확률모델이 있을 때의 목표량이며 결정론적 모델은 동일한 가용 집합으로 점예측한다.

| 필드 | 예측 입력 허용 여부 |
|---|---|
| 마지막 clean 유형·시간·부품 교환 기록 | 허용(실제 기록 시각 ≤t₀) |
| 직전 처리들 가스·소재·노출시간 및 이전 OES/RF | 허용(이미 취득되었을 때) |
| 미래 예정 recipe 및 제품/패턴 정보 | 허용(계획된 정보) |
| 첫 생산 wafer 처리 중 OES | 첫 장 pre-lot 예측에는 금지; 별도 in-run 예측에는 허용 |
| 처리 후 etch depth/CD 및 실제 첫 장 편차 | pre-lot 예측 입력 금지; 채점 및 이후 관측에만 사용 |
| 시험 전체 시퀀스로 계산한 PCA, 평균, 표준편차, 정상 baseline | 피팅/초기화에 금지; frozen 학습 변환 또는 독립 기준만 사용 |

근거: https://doi.org/10.1007/s10618-022-00894-5 ; https://proceedings.mlr.press/v144/beintema21a.html . 위 표는 해당 프로젝트의 제안된 관측 계약이다.

### 7.2 2026년 수처리의 그룹 외삽 교훈

[계산/독립 연구자료 기반] Carine Lourenco Alves et al. (2026-05-28), *Physics-informed machine learning for cross-study prediction of oil–water membrane fouling*, Scientific Reports 16, 24415. 112 datasets에 축약 물리 모델 및 metadata→curve descriptor 추정을 결합했다. 곡선 표현 자체의 평균 R²는 약 0.95였지만, Fig. 5의 구간별 정규화 플럭스 MAE는 grouped CV에서 초기 0.079±0.01, 중·후기 각각 0.14±0.02였고, 독립 publication holdout에서는 오차가 약 두 배가 됐다. 논문은 실험 메타데이터 차이와 부족을 강조한다. 공개 코드·정리한 데이터 저장소를 명시한다. https://doi.org/10.1038/s41598-026-54120-z ; https://www.nature.com/articles/s41598-026-54120-z ; https://github.com/CarineLourencoAlves/Physics-informed-machine-learning-for-cross-study-prediction-of-oil-water-membrane-fouling

논문 HTML의 grouped CV/within-study 설명과 Methods의 publication grouping 설명은 구체적인 split 코드로 대조해야 한다. GitHub 직접 열기는 실패하여 분할 구현의 독립 검증은 not found. 수치 및 분할 유형은 저자의 보고대로 표시했다. 이 논문으로부터 가져올 것은 타 장비/출처 단위 holdout과 구간별 오차이며, 두 배라는 오차율 자체를 TAKT의 예측 오차 계수로 지정하지 않는다.

[제안] 챔버 데이터의 검증 수준을 다음과 같이 분리한다.

| 단계 | 홀드아웃 단위 | 적합한 주장 |
|---|---|---|
| L0 내부 곡선 피팅 | 같은 clean→steady 시퀀스 일부 | 곡선 재현, 검증 아님 |
| L1 새 clean cycle | 전체 cycle | 같은 장비/recipe 반복성 |
| L2 새 전환 순서/부하 | A→B 또는 B→A 등 전체 시퀀스 | 독립 전환 예측 |
| L3 새 챔버 | chamber ID 전체 | 재질/기하가 유사한 경우의 장비 간 일반화 |
| L4 새 화학/장비군 | 화학·기하·표면 그룹 전체 | 다른 공정 프로파일에 대한 이전 가능성 |

L2에 성공했다고 L3/L4를 승인하지 않는다. 검증 실패 사례와 OOD 비율도 라이브러리에 함께 둔다. 근거: https://doi.org/10.1038/s41598-026-54120-z ; https://doi.org/10.1007/s10618-022-00894-5 .

### 7.3 순차 불확도와 장기 coverage의 한계

[방법] Isaac Gibbs, Emmanuel Candès (2021), *Adaptive Conformal Inference Under Distribution Shift*, NeurIPS 34. 교환가능성이 깨지는 시간 변동 상황에서 장기 예측집합 포함 빈도를 조절하는 적응적 방법을 제안했다. 개별 전환 구간의 조건부 보장을 의미하지 않는다. https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://arxiv.org/abs/2106.00170

[방법] Chen Xu, Yao Xie (2023), *Sequential Predictive Conformal Inference for Time Series*, ICML, PMLR 202, 38707–38727. 잔차의 시간 의존성을 사용해 미래 오차 분위수를 예측하고 특정 조건에서 점근적 조건부 coverage를 분석했다. https://proceedings.mlr.press/v202/xu23r.html

[제안] 경험적 구간 I_{j,n}=[l,u] [출력 단위]와 측정값을 비교한다.

$$
{\rm Cov}_S=\frac{1}{N_S}\sum_{(j,n)\in S}{\bf1}\{l_{j,n}\le y_{j,n}\le u_{j,n}\},\qquad
{\rm Width}_S=\frac{1}{N_S}\sum_{(j,n)\in S}(u_{j,n}-l_{j,n}).
$$

S는 사전 정의된 첫 K장/후반/전환방향/챔버 subgroup, N_S는 해당 실측·예측 구간이 존재하는 대상 수, Cov [1] 및 Width [출력 단위]이다. 독립 시퀀스 수와 누락 수도 함께 기록한다. 전체 coverage가 높아도 첫 장에서 위험을 과소평가할 수 있으므로 초기 구간에 대해 별도 표를 작성한다.

[방법/유도] 적응 conformal의 기본 갱신 개념은 다음과 같다.

$$
\alpha_{k+1}=\alpha_k+\gamma(\alpha_{\rm target}-{\bf1}\{y_k\notin I_k\}).
$$

α는 목표 미포함률, γ>0은 학습률 [1]. 원 논문의 알고리즘은 경계 밖 α에 대한 예측집합 정의 등 조건을 포함하며 단순 클리핑으로 이론적 보장이 자동 유지되는 것은 아니다. 이 식은 실제 y가 들어온 이후의 갱신이므로 한 번도 본 적 없는 첫 wafer 레시피 전환의 물리적 보장을 제공하지 않는다. Frozen model 검증에서는 시험 자료로 α를 재학습한 결과와 구별한다. 보편적인 챔버별 목표 coverage/적응률 수치 not found. 근거: https://arxiv.org/abs/2106.00170 ; https://proceedings.mlr.press/v202/xu23r.html .

## 8. 플라즈마 최근 기술과 이웃 분야를 잇는 제한적 교차 확인

기존 보고서에 없던 최근 공개 기술 중 이번 설계와 직접 연결되는 예를 제한적으로 확인했다. 특허와 일반 VM 연구를 chamber-history 물리 검증 자료로 승격하지 않는다.

| 자료 | 확인된 결과와 범위 | 한계 |
|---|---|---|
| Yongqian Gao, Michael S. Jackson, David T. Or, Chun-Chieh Wang, Le Zhang (2024), US20240379343A1, Applied Materials, *Mitigation of first wafer effect*. https://patents.google.com/patent/US20240379343A1/en | NF₃/NH₃ 계열 native oxide 제거와 clean 시 wafer support 온도 차이의 영향을 설명한다. 명세서가 약 30°C clean에서 초기 etch amount 감소, 높인 온도에서 감소 현상 완화/없음을 주장하며 40–100°C 실시예 범위를 기재한다. Fig. 1–3은 처리 흐름·장비 단면이다. | [특허] 비교 실험 원자료·독립 에러·wafer-slot별 수치 그래프 not found. 다른 Cl₂/fluorocarbon 장비의 온도 처방으로 전용 금지. |
| Gyeong Taek Lee, Hyeong Gu Lim, Tianhui Wang, Gejia Zhang, Myong Kee Jeong (2024), *Double bagging trees with weighted sampling for predictive maintenance and management of etching equipment*, Journal of Process Control 135, 103175. https://www.sciencedirect.com/science/article/abs/pii/S0959152424000155 | 출판사 초록/색인에서 식각 설비 VM과 예측 분산을 관리하려는 접근을 확인. | 상태량의 독립 계측 및 frozen clean→recipe-switch 물리 반증 여부 not found. |
| Jimmy Iskandar et al. (2021), US11022968B2. https://patents.google.com/patent/US11022968B2/en | 정비 복귀를 위한 가상계측·R2R 보정 접근. | [특허] 특허의 회복 사례를 보편 평균 복귀 시간으로 등록하지 않음. |

**결론:** 과거 벽면 피복 논문과 최근 열적/정비 복귀 접근은 서로 배타적이지 않다. 원인이 벽 피복인지, chuck 열 기억인지, clean chemistry 잔류인지, 계측 편향인지는 장비에서 구분해야 한다. 해당 특허의 화학/장비 조건을 제외한 범용 첫 웨이퍼 완화 온도·보편 clean 조건·독립 정량 예측 결과는 not found.

## 9. 운영연구와 경제성: 고정 seasoning 장수 대신 상태에 의존하는 의사결정

[방법] Utkarsh Konge, Sivakumar Subramanian (2022), *Scheduling of process plants with equipment changeover*, Computers & Chemical Engineering 162, 107812. 장비 세정/전환을 제품 순서, 경과시간, 빈도, 열화 모델로 정의하고 스케줄 최적화에 포함한 산업 사례를 제시한다. 출판사 초록/색인 확인, 본문·원자료 직접 접근 실패. https://doi.org/10.1016/j.compchemeng.2022.107812

[방법] *Data-driven branching and selection for lot-sizing and scheduling problems with sequence-dependent setups and setup carryover* (2021), Computers & Operations Research 132, 105289. setup carryover를 포함한 lot-sizing/scheduling 혼합정수 모델의 사례. 이번 검색에서 저자 확인 not found, 출판사 초록만 확인. https://doi.org/10.1016/j.cor.2021.105289 . 단순 전환행렬의 비교 기준으로만 참고하고 물리 계수의 근거로는 사용하지 않는다.

[제안] 레시피 전환의 준비 비용을 고정 C_AB로 두는 스케줄러는 초기 비교 기준으로 남긴다. 새 계획기는 현재 상태 x에 따라 다음 lot 실행, 대기, dummy seasoning, dry clean, 정비, 진단의 후보를 평가한다. 공통 물리 엔진의 상태 snapshot에서 각각을 재생하고 실제 챔버 상태는 선택할 때만 갱신한다.

$$
V_k(x,j)=\min_{a\in{\cal A}(x,j)}\left[
c_{\rm time}(a)+c_{\rm dummy}(a)+c_{\rm clean}(a)+c_{\rm energy}(a)+
c_{\rm quality}(a,x)+E V_{k+1}(F_a(x),j')
\right].
$$

k는 의사결정 번호, j는 대기 lot 및 자원 상태, a는 허용 행동, F_a는 물리 상태 전이, c들은 같은 화폐 또는 정의된 비용 단위/행동, V는 남은 누적 비용. 품질 비용은 불량 위험과 손실 비용의 곱 등을 사용하되 공학적 안전·제품 규격을 비용으로 무조건 상쇄하지 않는다. 예:

$$
{\cal A}_{\rm safe}=\{a:P(Y_{\rm next}\in{\cal T}_{r}\mid{\cal F}_{t_0},a)\ge1-\alpha_r,\quad
a\ \text{is within validated envelope}\}.
$$

T_r는 제품별 허용 구간/영역, α_r은 합의한 위험률, 확률은 독립 데이터로 교정된 모델에서만 사용한다. 불확도 모델이 없으면 확률적 ready 판정 대신 미검증/추가 계측으로 표시한다. 결정 시점에 단기 dummy 소모 감소와 장기 잔류·정비 위험을 동시에 비교한다.

**이전 불가:** 다른 산업의 세정 시간/금액/교체 비용 절감율을 그대로 플라즈마 설비 장부에 쓰지 않는다. 계획기의 경제 최적성은 물리 정확도와 분리 판정한다. 연구 순서는 고정 입력의 물리 검증 → risk calibration → 상태 기반 정책 비교이다. 근거: https://doi.org/10.1016/j.compchemeng.2022.107812 ; https://doi.org/10.1016/j.watres.2025.124676 ; https://patents.google.com/patent/US11022968B2/en .

## 10. 공개 시퀀스·코드의 재사용 우선순위 및 사용 제한

| ID | 연구 자료 및 그림/코드 | 실제 공개성 확인 | TAKT에서 용도/제한 |
|---|---|---|---|
| D1 | Knudsen et al. 2021, Fig. 1–2 및 Supplementary Movie. https://www.nature.com/articles/s41467-021-26372-y | 원문 HTML 및 그림 캡션, 저자 요청 데이터 방식 확인. 공개 raw/scripts not found. | 시간 정렬 실험 설계와 다중 센서 응답. 촉매 데이터이지 플라즈마 정답지 아님. |
| D2 | Eads et al. 2025, Fig. 2 및 XPS Figshare. https://www.nature.com/articles/s41467-025-56576-5 ; https://doi.org/10.6084/m9.figshare.28067600 | 본문·데이터 가용성 확인, 데이터 링크 직접 열기 실패. | 전환 사건의 표면/기체 반응종 정렬과 시계열 분석 도구의 시험 후보. |
| D3 | Gelmini et al. 2021, Fig. 4/Table 1 및 dEKF 검증. https://pangea.stanford.edu/ERE/pdf/OnoriPDF/Journals/64.pdf | 저자 공개 PDF 본문 및 첫 페이지 스크린샷 확인. 공개 전체 raw/코드 not found. | 빠른 상태·느린 용량의 추정기 설계, 센서 식별성 시험. |
| D4 | Gil-Barbarin et al. 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12044565/ ; https://doi.org/10.1021/acsomega.5c00824 | PubMed 및 본문 색인에서 held-out heating rates 확인. raw machine-readable file not found. | independent clean kinetics 실험 계약의 본보기. |
| D5 | Alves et al. 2026, Fig. 5. https://www.nature.com/articles/s41598-026-54120-z ; https://github.com/CarineLourencoAlves/Physics-informed-machine-learning-for-cross-study-prediction-of-oil-water-membrane-fouling | 논문은 data/code 공개 명시. repo 직접 열기 실패, 분할 구현 및 파일별 라이선스 not found. | 외부 논문 단위 검증, 초기/후반 오차 표, 메타데이터 표준화. |
| D6 | STRIKE-GOLDD 4.0. https://doi.org/10.1093/bioinformatics/btac748 ; https://github.com/afvillaverde/strike-goldd | 원문에서 GPLv3 MATLAB 코드 공개 명시. 실행 미확인. | 후보 ODE의 구조적 관측·식별 검사 도구; 상용 통합 전 라이선스 검토. |
| D7 | deepSI/SUBNET. https://proceedings.mlr.press/v144/beintema21a.html ; https://github.com/MaartenSchoukens/deepSI | 공개 저장소 README, 코드/예제 목록 확인. 실행·정확성·라이선스 전문 검토 미실시. | 회색상자와 순수 데이터 기반 다단계 예측 비교. 특정 버전 고정 및 훈련 전처리 점검. |
| D8 | X042 기존 보고서의 BOSCH chamber conditioning 원자료. https://zenodo.org/records/17122442 | 기존 보고서가 확보한 후보; 이번에는 중복 원자료 분석하지 않음. | 실제 플라즈마 실증 우선 후보이나 효과 검출 및 독립 A/B 쌍 보장 없음. |
| D9 | 2024 first-wafer patent. https://patents.google.com/patent/US20240379343A1/en | 명세서 본문, 장비 단면·흐름 설명 확인. 계측 시퀀스 원자료 not found. | 열적 상태 대안 가설의 산업 근거; 직접 검증 자료는 아님. |

**공개 플라즈마 clean→steady 원자료와 동일 장비의 독립 A↔B recipe-switch 원자료, 교정된 wall-state 관측, raw data 및 재현 소스가 모두 있는 세트:** not found. 이웃 분야 데이터는 분석 코드 검증이나 방법 비교에는 유용하지만 플라즈마 물리 모델의 타당성 검증 점수를 올리는 데 사용하지 않는다.

## 11. 실제 검증 계약 — 하나의 학습 시퀀스와 독립 전환 예측을 유지하는 방법

### 11.1 단계와 독립 계수

[제안] 기존 보고서의 C1–C6, V1–V7에 다음 제약을 추가한다. 서로 다른 물리 계수를 독립적으로 계측하는 실험(별도 쿠폰/진단/열 step/안정 recipe)과 실제 clean-to-steady 한 시퀀스에서 조정할 수 있는 소수의 상태 초기화/출력 계수를 구별한다.

1. **P0 독립 물리 계수:** 현재 알려진 장비/화학에 대해 표면 반응·제거·열 계수와 측정 불확도를 보관. 별도 계측값이 없으면 fitted 혹은 assumed로 분류한다.
2. **P1 학습:** clean C→A→…→steady A 한 시퀀스. p_A와 초기 상태를 사전 지정한 범위 안에서만 학습한다. B 전용 계수는 P0 자료에서 고정하고 A에서 식별 가능하다고 주장하지 않는다.
3. **P2 모델 동결:** state transition, observer/encoder, 센서 변환, OOD 범위, 첫 K장, 허용편향, 평가 코드, 모델 버전, 독립 시험 목록을 기록한다. 시험의 첫 장 실측을 보기 전에 모두 고정한다.
4. **P3 독립 시험:** 동일 챔버에서 새로운 clean→A, A→B, B→A, A→idle→A 및 순서만 다른 A→B→C/B→A→C. 여러 반복을 확보하고 시험 중 물리 계수를 다시 추정하지 않는다.
5. **P4 별도 observer 시험:** P3와 분리된 online update 실험에서 실제 available_at 시점의 관측만 사용한다. P3의 open-loop와 결과를 합산하지 않는다.
6. **P5 외부 시험:** 다른 chamber/material/chemistry는 독립 계측 및 사전 선언한 대응관계가 없으면 OOD로 분류한다.

설계 근거: https://doi.org/10.1007/s11538-025-01415-3 ; https://doi.org/10.1021/acsomega.5c00824 ; https://doi.org/10.1007/s10618-022-00894-5 ; https://doi.org/10.1038/s41598-026-54120-z .

### 11.2 첫 웨이퍼 편향 검정의 독립 단위

[제안/유도] 시퀀스 j와 전환 뒤 순번 n에서 관측 y_{j,n}, 모델 b의 예측 ŷ_{j,n}^{(b)} [예: nm]의 잔차 e_{j,n}^{(b)}=y−ŷ를 정의한다. 초기 집합 E_j와 후반 안정 집합 S_j는 사전 고정한 슬롯/시간 기준에 따라 선정한다. n 수가 다른 실험을 웨이퍼 풀링으로 과대표집하지 않는다.

$$
d_j^{(b)}=\frac{1}{|E_j|}\sum_{n\in E_j}e_{j,n}^{(b)}
-\frac{1}{|S_j|}\sum_{n\in S_j}e_{j,n}^{(b)},\quad
\bar d^{(b)}=\frac{1}{J}\sum_{j=1}^J d_j^{(b)}.
$$

d는 출력과 같은 단위, J는 초기/후반 자료가 모두 있는 독립 시퀀스 수다. 초기 절대 편향과 d를 모두 본다. d만 보면 전체적으로 지속적인 bias를 놓칠 수 있기 때문이다.

같은 시험 시퀀스에서 memoryless와 물리 상태 모델의 paired loss 차이:

$$
\Delta_j=\frac{1}{|E_j|}\sum_{n\in E_j}
\left[(e^{(0)}_{j,n})^2-(e^{(2)}_{j,n})^2\right],\qquad
\bar\Delta=\frac{1}{J}\sum_j\Delta_j .
$$

단위는 출력 단위², 양수는 기억 모델의 초기 오차 개선이다. 전체 구간과 정상 구간의 paired loss도 같은 방식으로 기록한다. 표본 단위는 wafer가 아니라 독립 세정/전환 시퀀스이고 같은 장비에 시간적 의존이 남으면 독립 장비·시간 block 설계가 필요하다. 사전 가용 정보를 맞춘 B0와 B2의 점예측을 동일 실측에서 평가한다.

[제안] 무기억 모델 B0 기각 계약:

- 동일 현재 recipe/소재/온도 등 공통 입력 조건에서 다른 선행 history를 준 독립 전환 반복 실험을 사용.
- 초기 bias 또는 초기–후반 잔차 차이가 공학적 허용 한계 δ와 비교하여 체계적으로 의미 있고 신뢰구간이 허용되는 범위를 벗어나면 해당 검증 범위에서 B0 기각. 단순히 p<0.05만으로 실질적 영향이라고 하지 않는다.
- 독립 paired 시퀀스의 충분한 표본에서는 block/cluster bootstrap 등으로 구간 추정; 반복 수가 적으면 판정 보류. 무작위 배정된 A/B 순서 실험은 실험 설계에 맞는 배정 단위의 randomization test를 고려한다.
- 양방향 레시피 전환에서 효과 부호가 반대이면 전체 평균에서 상쇄될 수 있으므로 방향/clean/부하별 결과를 사전 층화한다. 여러 출력에 대해 다중비교 규칙을 사전 선언한다.
- B0 기각 후 B2가 δ를 만족하고 초기 오차를 개선하면서 정상 구간을 허용한계 이상 악화시키지 않는지 별도 판정. 센서 바이어스·온도·소재·RF 변화 등 대안 원인을 통제하지 못하면 **기억의 필요성**까지만 판정하고 **벽 화학의 단독 인과성**은 미확정.
- δ 및 필요한 반복 수, 실제 e, 독립 CI, B0 기각 여부: not found / 미실행.

이 검정은 논문에 그대로 수록된 플라즈마 시험이 아니라 이번 프로젝트용 평가 계약이다. 전환 실험·시계열 및 독립검증 방법의 근거: https://doi.org/10.1038/s41467-021-26372-y ; https://doi.org/10.1007/s10618-022-00894-5 ; https://doi.org/10.1038/s41598-026-54120-z .

### 11.3 운영 범위가 언제 깨지는지 기록

| 축 | 운영 범위 등록 방식(제안) | 실패 기준 |
|---|---|---|
| 화학 조합 | 실제 독립 교정된 recipe ID/가스·반응 계열 | 새 B의 a,b,τ 또는 출력 함수 근거 없으면 OOD |
| 벽 소재/영역 | liner/window/shield 재질, 노출면적, 부품 revision | 교환/재질 변경 시 기존 계수 재확인 |
| 시간/온도 | 노출, idle, 열 경계의 실험 범위 | 가스 지연이나 빠른 pulse가 모델 해상도보다 작고 cycle map 미검증 |
| 소재 부하 | wafer stack·open area·더미 종류 | 퇴적 전구체 발생이 달라진 조건 미측정 |
| 진단 | 센서 ID, 교정, 샘플링, availability time | 신호 포화/오염/누락으로 상태 식별 불가 |
| 데이터 도메인 | clean cycle, recipe pair, chamber ID별 독립 성능 | 신규 그룹의 실패 또는 미시험; 높은 train fit으로 대체 금지 |

출처: https://doi.org/10.1016/j.conengprac.2021.104805 ; https://doi.org/10.1038/s41467-021-26372-y ; https://doi.org/10.1038/s41598-026-54120-z ; https://doi.org/10.1007/s11538-025-01415-3 ; 직접 물리 https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1016/j.tsf.2006.10.025 .

## 12. 연구 라이브러리 및 공통 물리 엔진 변경 제안

기존 X042의 API/필드는 유지하고 다음 증거 계약을 추가한다. 연구 라이브러리는 모델 구조와 실측 근거의 가용성을 구분하며, 장비 고유 수치를 독립 계측 없이 default로 승격하지 않는다.

| 추가 필드 | 의미 |
|---|---|
| state_definition / owner / units | 물리 상태인지 effective latent state인지, 영역과 챔버 소유권 |
| fast_storage / capacity / slow_inventory | 순간 점유, 접근 가능 용량, 느린 재고의 각각의 의미와 독립 근거 |
| clean_transition / reset_scope | 제거 계수, 잔류 생성 및 교체 부품만 초기화 |
| command_at / input_arrival_at / response_at / available_at | 명령·실제 입력·사후 관측·예측에 이용 가능한 시각 구분 |
| parameter_origin / measured_conditions / uncertainty | independent measurement, fitted, assumed 중 하나, 측정 방법 및 단위 |
| identifiability_status | structural / practical / not identifiable / not assessed |
| train_sequence_id / frozen_hash / test_sequence_ids | 학습 1개와 독립 검증의 그룹 ID 및 동결 시점 |
| forecast_mode | open_loop_pre_lot / causal_observer / in_run / retrospective |
| subgroup_metrics / coverage / excluded_count | 초기, 안정, 전환방향, 챔버별 오차 및 불확실성 |
| envelope / OOD_reason | 실험에 기반한 유효 범위와 외삽 사유 |
| evidence_type / source_url / figure_table / access_status | 논문 원문, 초록, 계산, 특허, 데이터, 소스 코드의 구분 |

최소 구현 순서는 ① 기존 1–2개 물리 상태 및 열 상태의 이벤트 수지, ② 독립 clean removal 및 센서 계측, ③ 기록의 실제 이용 가능 시각, ④ 사전 동결 순서 전환 시험과 B0 기준 모델, ⑤ observer/불확도, ⑥ 독립 그룹 평가 후에만 ML 보정과 운영 계획으로 확장이다. 이 순서 및 선택 모델 수는 구현 우선순위에 관한 이번 보고서의 결정이지 입증된 산업 표준은 아니다. 출처: https://doi.org/10.1016/j.conengprac.2021.104805 ; https://doi.org/10.1021/acsomega.5c00824 ; https://doi.org/10.1093/bioinformatics/btac748 ; https://doi.org/10.1007/s10618-022-00894-5 ; https://doi.org/10.1038/s41598-026-54120-z .

**최종 판정 및 미확보 근거:** 이웃 산업에서 독립 계측·과도 실험·상태 추정·외삽 평가의 방법적 근거는 충분히 확보했다. 특정 플라즈마 챔버의 신규 화학별 계수 범위, 완전한 raw conditioning/recipe-switch 쌍, 실제 첫 웨이퍼 예측 성능 및 B0 기각 통계는 not found. 모델 선택 권고는 연구 후보의 수준이며 검증 완료가 아니다. 접근하지 못한 원문·코드/데이터·split 상세는 위에 밝혔고, 실행 검증을 하지 않았다. 장비별 안전 운전범위는 측정 및 장비 승인 없이는 설정하지 않는다.

## 13. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL (최종 매핑)

| ID | 이번 시각으로 추가/변경할 것 | 근거 URL |
|---|---|---|
| A01 | 피복 수준과 접근 가능 용량/느린 부품 열화를 분리; 센서 관측 가능성 검사 | https://doi.org/10.1016/j.conengprac.2021.104805 ; https://doi.org/10.1016/j.cattod.2024.114775 |
| A02 | 실제 입력 도착과 표면 응답을 구별한 반복 전환 실험; 정상 상관만으로 인과 판정 금지 | https://doi.org/10.1038/s41467-021-26372-y ; https://doi.org/10.1038/s41467-025-56576-5 |
| A03 | 제거 가능한 막과 지속 잔류를 구분하고 clean 계수를 별도 실험으로 측정 | https://doi.org/10.1021/acsomega.5c00824 ; https://doi.org/10.1016/j.watres.2025.124676 ; https://doi.org/10.1016/j.tsf.2006.10.025 |
| A04 | 구조적/실용적 식별 검사를 먼저 수행, profile likelihood 및 다중 실험 설계 | https://doi.org/10.1016/j.coisb.2021.03.005 ; https://doi.org/10.1093/bioinformatics/btac748 ; https://doi.org/10.1007/s11538-025-01415-3 |
| A05 | A→B→C와 B→A→C 등 노출량은 같고 순서가 다른 반증 실험 | https://doi.org/10.1007/s11538-025-01415-3 ; https://doi.org/10.1038/s41467-021-26372-y |
| A06 | 물리 상태의 prior와 과거 관측 posterior를 분리; frozen free-run 및 적응 예측 별도 채점 | https://doi.org/10.1016/j.conengprac.2021.104805 ; https://proceedings.mlr.press/v144/beintema21a.html ; https://doi.org/10.1016/j.automatica.2023.111210 |
| A07 | 전처리와 센서 available_at을 포함한 시간 누출 금지, 독립 시퀀스 분할 | https://doi.org/10.1007/s10618-022-00894-5 |
| A08 | 첫 장/후반 및 챔버·화학 그룹별 독립 오차·coverage 평가, 새 화학에 대한 일반화 금지 | https://doi.org/10.1038/s41598-026-54120-z ; https://proceedings.mlr.press/v202/xu23r.html ; https://arxiv.org/abs/2106.00170 |
| A09 | 물리 기억을 B0와 반증하되 척/벽 열과 센서·부하 대안 가설을 함께 시험 | https://patents.google.com/patent/US20240379343A1/en ; https://doi.org/10.1038/s41467-021-26372-y |
| A10 | 공개 이웃 데이터/코드를 분석 방법 검증에만 사용하고 플라즈마 정확도 검증과 분리 | https://doi.org/10.6084/m9.figshare.28067600 ; https://github.com/MaartenSchoukens/deepSI ; https://github.com/afvillaverde/strike-goldd ; https://doi.org/10.1038/s41598-026-54120-z |
| A11 | 고정 더미 장수/순서 비용에서 상태·품질 위험에 따른 시즈닝 및 세정 계획으로 확장 | https://doi.org/10.1016/j.compchemeng.2022.107812 ; https://doi.org/10.1016/j.watres.2025.124676 ; https://patents.google.com/patent/US11022968B2/en |
