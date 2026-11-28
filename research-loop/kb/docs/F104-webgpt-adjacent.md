---
id: F104-webgpt-adjacent
question_id: F104
domain: factory-sim
source: webgpt-adjacent
title: 원인 확률 트리의 교정과 복수 고장
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 피시본 다음 확률 트리 단계
---
# F104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F104 연구 보고서 — 이웃 분야에서 검증한 다중 원인 확률 보정: 2021–2026

조사 기준일: 2026-11-29 (KST). Deep Research 미사용. 기존 F104 일반 조사와 구별되는 시각의 추가 보고서다.

## 0. 결론 및 기존 조사와의 차이

**권고: 확률 나무의 구조 변경 자체보다 먼저, 개별 원인 확률과 공동 발생 확률을 각각 검증하는 두 층의 보정 계약을 도입한다.** 개별 확률을 잘 맞추더라도 공동 확률이 잘 맞는다는 보장은 없다. 원인 간 공동 분포를 추가할 때는 개별 보정 기준선보다 공동 사건 점수가 좋아지는지, 공동 구조가 달라지는 외부 조건에서 성능이 유지되는지 독립적으로 판단한다.

기존 보고서(직접 GitHub 플러그인으로 읽음, blob SHA 9cfeffaac097bcd6049a387ac50fd69f6389206f): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F104/webgpt.md. 이미 BN, 동적 BN, noisy-OR, 중복 증거, label shift, NASA ADAPT, TwinFlow, COMFAULDA, NOVIC+, SECOM, Tennessee Eastman, Brier 및 합성 실험을 다뤘다. 그 내용을 재조사하는 대신 아래의 신규 문헌과 검증 설계를 중심으로 보완한다.

| 이웃 분야 | 새로 가져올 개념 | 직접 가져오면 안 되는 것 |
|---|---|---|
| 다중 레이블 ML, 2024–2025 | 희귀 레이블에 가중치를 준 학습 점수의 확률 의미 검증, canonical calibration, 공동 분포의 검증 | 이미지 분류에서 얻은 ACE나 네트워크 크기를 공장 성능 기준으로 사용 |
| 검색·추천·광고, 2025 | 후보 랭킹과 확률을 분리, 선택된 후보의 별도 보정 | 상위 후보만 채점하고 놓친 원인을 무시 |
| 임상 예측, 2023 | 시간에 따라 보정을 갱신하는 절차, 이전 모형을 재사용하는 동적 갱신 | 환자 생존확률이나 치료 효과를 기계 고장에 대입 |
| 원자력 PRA, 2023 | 공통원인 고장 다중도별 사전분포, 설비 유형별 pooling | 핵발전 구성품의 alpha factor 값을 반도체 공정에 대입 |
| 기상·통계, 2025 | 결합 예측의 특정 변환을 적정 점수로 채점 | 연속 풍속 자료의 점수 수치를 이진 고장 점수와 직접 비교 |
| HVAC·PLC, 2022–2026 | 동시 주입 일정·장소·지속·강도 및 실제 활성과 관측 이상 분리 | 주입 빈도를 현장 발생률로 취급 |

근거 문헌: Cheng & Vasconcelos (2024), CVPR, https://openaccess.thecvf.com/content/CVPR2024/papers/Cheng_Towards_Calibrated_Multi-label_Deep_Neural_Networks_CVPR_2024_paper.pdf ; Panda & Garain (2025), AISTATS, https://proceedings.mlr.press/v258/panda25a.html ; Ullah et al. (2025), KDD, https://doi.org/10.1145/3690624.3709333 ; Tanner et al. (2023), Diagnostic and Prognostic Research, https://doi.org/10.1186/s41512-023-00163-z ; Zhang et al. (2023), INL/EXT-21-65527 Rev.1, https://nrcoe.inl.gov/publicdocs/CCF/INL-EXT-21-65527.pdf ; Pic et al. (2025), ASCMO, https://doi.org/10.5194/ascmo-11-23-2025 ; Kiamanesh et al. (2022), Sensors, https://doi.org/10.3390/s22218180 ; Martín-Fraile et al. (2026), Data in Brief, https://doi.org/10.1016/j.dib.2026.113146 .

이번 보고서에서 직접 실행한 새로운 합성 계산은 동일 주변확률을 갖는 두 모형의 동시 발생 점수를 비교한다. 정상적인 홀드아웃에서 개별 Brier 평균은 모두 0.198333이지만 동시 발생 Brier는 독립 기준선 0.158133, 결합 보정 0.152133이다. 의존성만 바꾼 홀드아웃에서는 0.077467 대 0.094133으로 역전된다. 모두 제6절에 공개한 고정 빈도 합성 시험이며 실측이 아니다. **주변확률 검증이 통과했다고 공동 확률을 신뢰할 수 없고, 결합 보정의 유효 범위 역시 따로 검증해야 한다.**

실제 TAKT 확률 출력과 원시 주입 정답을 이용한 독립 비교: not found. 외부 공개 데이터 원시 파일을 이용한 이번 조사의 모델 학습/점수: not found. 이 보고서의 확정 사항은 문헌에 있는 원리와 합성 계산 결과이고, AMS 적용 성능과 현장 계수는 미검증이다.

## 1. (a) 이웃 분야의 의사결정·관측 단위: 어떤 사건을 보정할 것인가

### 1.1 현재 상황과 평가 계약

내부 자료: 사용자의 질문 및 프로젝트 01-FACTORY-SIM-BRIEF.md (2026-11-28, 프로젝트 AI의 잠정 정리; 외부 공개 URL not found). 12단계 반도체 라인에서 운전 상태 식별, 정보 간격, 패턴, PCA 대표 센서, 랭킹, 물고기뼈, 확률 나무, 관리 경로, 레버 추천을 수행한다. 62개 고정 시점, 81개 채점 가능 이벤트에서 감지 59/65, 장비 14/71(복수 허용 42/71), 원인 8/71, 연결 레버 7/71, 해결 0/81이다. 별도 평가의 1위 장비 적중 16/92, 실제 결함 장비 직접 정비의 물리적 제거 5/5, 후보당 약 79초/120초 예산도 내부 수치다. 분모가 다르고 정답과 예측 확률이 쌍으로 제공되지 않으므로 이들 비율을 보정 지표로 해석하지 않는다.

이웃 분야의 중요한 구별은 관측 단위와 의사결정 단위의 차이다. 영상 다중 레이블은 한 이미지와 여러 물체 레이블, 임상 예측은 한 대상·예측 기준일·예측 기간, 기상은 예측 발행 시각·검증 시각·공간/변수 벡터, PLC는 시각·scan ID·이벤트 순번을 결합한다. 각각의 예측값은 같은 단위의 결과와 연결한다. 출처: https://openaccess.thecvf.com/content/CVPR2024/papers/Cheng_Towards_Calibrated_Multi-label_Deep_Neural_Networks_CVPR_2024_paper.pdf ; https://doi.org/10.1186/s41512-023-00163-z ; https://ascmo.copernicus.org/articles/11/23/2025/index.html ; https://doi.org/10.1016/j.dib.2026.113146 .

AMS로의 이식안(새 설계 제안):

| 기호 | 정의 | 관측 단위/단위 |
|---|---|---|
| i | (board, run, decision_id, t), 실제 의사결정 호출 | 결정 1건 |
| c | 장비 또는 자원 고유 ID × 원인 모드 | 원인 1종 |
| Y_ic | 시각 t에 실제 활성인 원인 c이면 1, 확인된 비활성이면 0 | 이진; 모르면 NA |
| H_i | 결정 시각까지 실제 사용 가능했던 관측의 이력 | 센서, 로그, 승인 상태 |
| s_i | 당시 운전 상태·제품·레시피 등 공개 문맥 | 범주/수치 |
| p_ic | P(Y_ic=1 | H_i,s_i) | 무차원, 0~1 |
| r_icd | P(Y_ic=1,Y_id=1 | H_i,s_i) | 무차원, 0~1 |
| K_i | 해당 결정에 실제 평가 가능한 원인 우주의 크기 | 개수 |
| Q_i | 전체 가능한 원인 벡터의 조건부 분포 | 무차원, 합 1 |
| M_i | 원인 수, sum_c Y_ic | 원인 개수 |
| A_i | 현재 실행할 수 있는 레버 집합 | 조치 ID 집합 |
| h | 조치 후 검증 기간 | 초·틱 중 명시 |
| U_i(a,h) | hold 대비 조치 a의 물리 및 경제 결과 | 비용 또는 명시된 효용 |

선택된 후보뿐 아니라 해당 원인 우주에 대해 예측과 정답을 남긴다. 원인 존재, 증상 발생, 원인 종료, 조치 성공의 사건을 섞지 않는다. 특히 현재의 소모품 레버 부재를 해당 원인 확률 0으로 처리하지 않는다.

### 1.2 보정의 세 가지 층과 평가 모집단

원인별 보정의 정의는 다음과 같다.

$$
E[Y_c\mid p_c=u]=u.
$$

특정 원인 쌍에 대해서는

$$
E[Y_cY_d\mid r_{cd}=v]=v.
$$

원인 조합 전체에 대해 예측 Q가 canonical하게 보정되어 있으려면, 가능한 조합 y마다

$$
P(Y=y\mid Q=q)=q(y)
$$

가 성립해야 한다. Q는 확률벡터이며 p_c와 r_cd는 그 주변화로 얻는다. 첫 번째 조건이 성립한다고 두 번째·세 번째 조건이 자동으로 성립하지 않는다. Panda & Garain (2025)의 연구 동기와 연결되는 수학적 구별이다. https://proceedings.mlr.press/v258/panda25a.html .

실제 공장의 운전 상태별 원인 빈도, 고장 경보 후 원인 빈도, 주입기가 의도적으로 고장을 많이 발생시키는 스트레스 시험의 원인 빈도는 서로 다른 평가 대상이다. 예측을 어느 집단에 대해 주장하는지 기록한다. 특히 실제로 관측한 전 결정, AMS가 감지한 결정, 유효한 레버가 있는 결정의 세 보고서를 구분한다. 후자의 조건부 지표는 전 결정에서의 성능을 대신하지 않는다. 이 제안은 KDD 2025의 선택된 후보 보정과 LaSCal의 label shift 조건을 AMS로 옮긴 것이다. https://doi.org/10.1145/3690624.3709333 ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/783c5986e1d6112cb4688d9b2105609a-Abstract-Conference.html .

### 1.3 정보 도착 시각과 정답의 분리

DAYPSCI의 이벤트 기록·주입 라벨 분리 방식이 좋은 참고가 된다. 원시 센서 관측 시각, 공개 시각, 결정 시각을 모두 저장하고, 판정 입력은 공개 시각 <= 결정 시각인 행으로 한정한다. 주입 계획과 주입 활성 상태는 추론이 끝난 다음 정답에만 조인한다. 사람·사고·차량의 자체 종료는 원인의 실제 종료 시각으로 남기고, 조치 이후 단순 종료를 조치 효과로 세지 않는다. 출처: https://doi.org/10.1016/j.dib.2026.113146 . 위 절차는 해당 자료의 개념을 적용한 설계이며 TAKT에 이미 구현된 기능을 뜻하지 않는다.

## 2. (b) 다중 레이블 ML·추천 분야: 보정된 랭킹과 공동 확률

### 2.1 2024 CVPR: 불균형 학습의 함정과 적정 손실

Jiacheng Cheng, Nuno Vasconcelos (2024), Towards Calibrated Multi-label Deep Neural Networks, CVPR, pp.27589–27598. 원문 https://openaccess.thecvf.com/content/CVPR2024/papers/Cheng_Towards_Calibrated_Multi-label_Deep_Neural_Networks_CVPR_2024_paper.pdf . 논문의 방법 및 Table 2–3을 열어 확인했다.

원인의 참 확률을 η=P(Y=1|X)라 할 때, 이진 예측값 p의 손실 L이 엄격 적정(strictly proper)이려면

$$
\arg\min_{p\in[0,1]} E[L(p,Y)\mid X]=\eta
$$

가 유일하게 성립해야 한다. 예를 들어 가중하지 않은 이진 교차 엔트로피는

$$
L_{\rm BCE}(p,y)=-y\log p-(1-y)\log(1-p).
$$

양성에 w_+>0, 음성에 w_->0의 상수 가중치를 주는 경우,

$$
L_w(p,y)=-w_+y\log p-w_-(1-y)\log(1-p).
$$

미분하여 얻는 모집단 최적값(이 보고서의 유도)은

$$
p^*={w_+\eta\over w_+\eta+w_-(1-\eta)},\qquad
\operatorname{logit}\eta=\operatorname{logit}p^*-\log(w_+/w_-).
$$

따라서 예를 들어 가상의 η=0.01, w_+=10, w_-=1이면 p^*=0.091743…이다. 순위 성능을 위해 고장을 과대표집하거나 오탐·미탐 비용에 가중치를 주는 것은 유용할 수 있지만 그 출력이 원래 모집단의 확률이라는 뜻은 아니다. 이 공식은 상수 가중 이진 손실과 모집단 최적값에 대한 정확한 유도이며 focal/ASY 손실의 일반 보정식은 아니다. 실제 모형의 제한과 유한 표본 오차도 별도로 존재한다.

Cheng & Vasconcelos는 다중 레이블용 비대칭 손실의 비적정성 문제를 분석하고 SPA(Strictly Proper Asymmetric)와 LPR(Label Pair Regularizer)를 제시했다. 아래 숫자는 논문의 Table 3 중 COCO와 VISPR 일부만 발췌한 것이다. ACE/MCE는 논문 표의 원 스케일, mAP는 백분율 스케일이다. Brier나 보정 기울기가 아니다.

| 데이터 / backbone | 학습법 | mAP@y | ACE | MCE |
|---|---|---:|---:|---:|
| COCO / ECA-ResNet50-T | BCE | 72.2 | 8.2 | 17.0 |
| COCO / ECA-ResNet50-T | ASY | 77.5 | 30.6 | 46.0 |
| COCO / ECA-ResNet50-T | SPA+LPR | 77.7 | 4.2 | 9.3 |
| COCO / ViT-B/32 | ASY | 76.4 | 29.5 | 48.6 |
| COCO / ViT-B/32 | SPA+LPR | 76.6 | 2.1 | 5.3 |
| VISPR / ECA-ResNet50-T | BCE | 46.3 | 9.7 | 16.6 |
| VISPR / ECA-ResNet50-T | SPA+LPR | 52.7 | 3.0 | 8.1 |

분모: COCO는 80개 레이블, 훈련 이미지 82,081개, 시험 40,137개; VISPR는 68개 레이블, 훈련 14,167개, 시험 8,000개. Table 2의 네 데이터셋 양성 레이블 비율 표기값은 0.04~0.26이다. 이미지와 공장의 데이터 생성 과정, 레이블 불균형, 시간 의존성이 다르므로 위 숫자를 TAKT 예상 향상률로 사용하지 않는다. 논문의 다중 조건 검색 예시는 조건부 독립 가정에 기대는 부분이 있어 공동 발생 확률 보정의 직접 증거로도 사용할 수 없다. 원문 Table 2–3 및 식 (22)–(23): https://openaccess.thecvf.com/content/CVPR2024/papers/Cheng_Towards_Calibrated_Multi-label_Deep_Neural_Networks_CVPR_2024_paper.pdf .

**이식 판정:** 적정 손실을 사용한 개별 확률 기준선은 도입. PCA/랭킹 점수를 확률로 변환하는 가벼운 보정기를 먼저 비교. SPA+LPR는 충분한 데이터가 있는 ML 팔의 비교 후보로만 둔다. 해당 논문에서 반도체 다중 고장에 대한 Brier 및 slope: not found.

### 2.2 2025 AISTATS: 주변 보정에서 결합 보정으로

Arkapal Panda, Utpal Garain (2025), Copula Based Trainable Calibration Error Estimator of Multi-Label Classification with Label Interdependencies, AISTATS, PMLR 258:3745–3753, https://proceedings.mlr.press/v258/panda25a.html . 저자들은 이산 다중 레이블을 커널 방식으로 다루고 주변부와 copula를 결합한 추정기를 제안한다. 원문 공개 초록의 주장 범위에서 canonical calibration을 직접 목표로 삼는 최근 연구로 분류한다. PDF 다운로드는 실패했으므로 세부 실험 수치·정리의 정확한 가정은 not found. 공식 페이지의 소프트웨어 링크도 제공되나 여기서는 실행하지 않았다.

AMS에 적용하기 위한 더 단순한 대안은 **두 이진 원인의 2×2 결합 보정**이다. 전체 copula 모델의 재현이 아니라 수학적으로 명시 가능한 축소 비교 팔이다.

주변 p=P(A=1|H), q=P(B=1|H), 공동 r=P(A=B=1|H)라 하면

$$
Q_{00}=1-p-q+r,\quad Q_{10}=p-r,\quad Q_{01}=q-r,\quad Q_{11}=r
$$

이고, 비음수 조건은

$$
\max(0,p+q-1)\le r\le\min(p,q).
$$

의존성을 해석하는 하나의 방법은 조건부 로그 오즈비 γ이다.

$$
\gamma=\log{r(1-p-q+r)\over(p-r)(q-r)}.
$$

모든 셀이 양수일 때 정의한다. γ=0이면 r=pq; γ>0이면 양의 연관, γ<0이면 음의 연관이다. 경계에서는 무한대 또는 정의 불가가 발생하므로 정규화와 불확실성 추정이 필요하다. γ는 무차원이며 인과 효과를 뜻하지 않는다. 이 식은 2×2 표의 정의를 이용한 본 보고서의 도출이다. 이웃 분야의 근거는 공동 보정을 직접 목표로 한 Panda & Garain의 연구와 아래 Pic et al.의 공동 예측 검증이다. https://proceedings.mlr.press/v258/panda25a.html ; https://doi.org/10.5194/ascmo-11-23-2025 .

제안 학습법: 먼저 독립된 보정 표본에서 원인별 p,q를 추정한다. 물리적으로 설명 가능한 쌍에 대해서만 γ_s를 추정하고 작은 자료에서는 0 쪽으로 shrinkage한다. 별도 검증에 사용할 결합은 위 확률 경계로 계산한다. 예측에 쓰는 γ는 훈련·보정 자료로만 추정하며 현재 평가 대상의 정답을 사용하지 않는다. 운전 상태별 관측 수가 적으면 상위 설비 유형으로 묶되 별도 검증을 거친다.

여러 쌍의 개별 2×2 분포가 각각 가능하다고 해서 전체 원인 벡터에 대해 하나의 공동 분포가 존재하는 것은 아니다. 예를 들어 세 원인 A,B,C의 주변확률이 모두 1/2이고 모든 쌍의 동시 확률을 0으로 선언하면 동시에 참인 원인은 최대 한 개여야 하는데 기대 원인 개수는 1.5여서 모순이다. 따라서 AMS 화면에 여러 쌍의 확률을 보여줄 때는 하나의 일관된 Q에서 산출하거나 공동 분포의 존재 여부를 검증해야 한다. 후보 소집합에 한해 2^k 조합의 Q_y>=0, sum Q_y=1, sum_{y:y_c=1}Q_y=p_c, sum_{y:y_c=y_d=1}Q_y=r_cd를 제약식으로 둔 선형계획 실현 가능성 검사를 할 수 있다. 이것은 OR 관점의 프로젝트 제안이며, 큰 K에서 완전 열거가 실용적이라는 주장은 아니다.

### 2.3 2025 KDD: 선택 후보만 정확하면 되는가?

Nasib Ullah, Erik Schultheis, Jinbin Zhang, Rohit Babbar (2025), How Well Calibrated are Extreme Multi-label Classifiers? An Empirical Analysis, KDD'25, pp.1397–1408, https://doi.org/10.1145/3690624.3709333 . 공식 코드: https://github.com/xmc-aalto/xmc-topk-calibration .

저자들은 7개 벤치마크, 4개 모델 계열의 9개 모델을 비교하고, 매우 많은 희귀 레이블이 있는 경우 상위 후보에 초점을 맞춘 calibration@k와 효율적 사후 isotonic 보정을 다뤘다. 공식 초록에서는 분류 정확도를 희생하지 않고 보정을 개선했다고 보고한다. 이 문헌의 공장 적용 수치 및 세부 ECE@k 실험값은 not found.

AMS는 한 번의 what-if에 약 79초가 걸린다는 내부 조건이 있어, 선택된 후보의 확률 품질이 중요하다. 단, 프로젝트는 하드코딩한 top-5와 같은 후보 정책을 피하려 하므로 top-k는 성능 진단 지표로만 사용한다. 실제 가용 레버와 예산에 의해 선택된 집합 S_i가 확정된 후 다음의 별도 통계량을 기록한다.

$$
BS_{\rm chosen}={\sum_i\sum_{c\in S_i}(p_{ic}-Y_{ic})^2\over\sum_i |S_i|},
\qquad
{\rm recall}_{\rm chosen}={\sum_i\sum_{c\in S_i}Y_{ic}\over\sum_i\sum_{c\in\mathcal C_i}Y_{ic}}.
$$

정답이 확인된 항목만 사용하고 각 분모를 공개한다. 선택 확률 보정이 좋아져도 recall이 나빠지면 운영 의사결정의 개선이라고 해석하지 않는다. 전체 원인별 Brier, 선택 집합 Brier, 전체 원인 recall, 미선택 확률 질량을 함께 보고한다. 이 식은 AMS용 설계이며 논문의 ECE@k 정의를 그대로 옮긴 것은 아니다. 근거: https://doi.org/10.1145/3690624.3709333 .

### 2.4 원인 상관과 공유 센서 증거는 서로 다른 문제

기존 일반 보고서는 중복 증거의 베이즈 우도 문제를 이미 다뤘다. 여기서는 표현 변경에 따른 불변성 시험을 추가한다.

원시 이력 H에서 결정적으로 계산한 특징 g(H)라면, 동일한 H를 관측한 조건하에

$$
P(Y\mid H,g(H))=P(Y\mid H).
$$

이는 조건부 정보의 정의에서 따른다. 즉 같은 센서 윈도우의 원본, PCA projection, 순위, 클러스터 표현을 독립 추가 정보로 취급할 수 없다. 단, H의 일부 요약만 사용한 모형에 새 원시 정보를 추가하는 것은 다른 상황이다.

제안 시험: 원시 증거 ID가 같은 특징을 두 번 추가한 버전, 단위만 바꾼 버전, 실제로 별개의 센서를 추가한 버전, 공통 설비 상태를 거쳐 센서 간 상관이 높아진 버전을 각각 비교한다. 동일 관측 복제는 동일 posterior를 내야 한다는 설계 계약을 둔다. 두 원인의 연관 γ를 추정하는 것과 두 특징의 중복을 처리하는 것은 별개의 축이다. 진단 그래프와 센서 lineage 둘 다 보존한다.

## 3. (b,c) 임상 예측·원자력 PRA: 기저율과 공통 원인의 변화

### 3.1 2023 임상 연구: 한 번의 보정 대신 갱신 정책

Kamaryn T. Tanner, Ruth H. Keogh, Carol A. C. Coupland, Julia Hippisley-Cox, Karla Diaz-Ordaz (2023), Dynamic updating of clinical survival prediction models in a changing environment, Diagnostic and Prognostic Research 7:24, https://doi.org/10.1186/s41512-023-00163-z ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10714456/ .

이 연구는 시간에 따라 사망 위험과 치료 조건이 변하는 문제를 대상으로, 갱신 없음, 일회 갱신, 분기별 갱신, 베이지안 갱신을 비교했다. QResearch 실자료 예시는 70일 COVID-19 관련 사망, 모의 실험은 3개월 예측이며 서로 다른 평가 기간이다. 모의 실험에서 반복 갱신이 일회 갱신보다 유리했으나 희귀 결과의 실자료에서는 어느 한 방식이 항상 최선이 아니었다.

논문 식 (4)의 아이디어를 이진 현재 고장 진단 보정의 상태공간 모형으로 번역한 예:

$$
P(Y_{ic}=1)=\sigma(a_{c,u}+b_{c,u}z_{ic}),\quad z_{ic}=\logit(p_{ic}^{raw})
$$

$$
\begin{pmatrix}a_{c,u}\\b_{c,u}\end{pmatrix}
\sim N(\hat\theta_{c,u-1},\hat\Sigma_{c,u-1}/\xi),\quad 0<\xi\le1.
$$

u는 새로운 운영/갱신 기간, ξ는 이전 파라미터의 불확실성을 조절하는 무차원 망각 계수, a는 보정 절편, b는 보정 기울기, σ는 로지스틱 함수다. 원 논문은 생존 모형의 위험과 검열을 다룬다. 위 식은 그 논문의 그대로인 생존식이 아니라 AMS 이진 로짓에 적용한 설계 후보이다. AMS에 사용할 적절한 ξ의 범위(수학적 0<ξ<=1 제외), 갱신 주기, 필요한 표본 수: not found.

상태 변화 시 다음 세 팔을 순서대로 시험할 것을 제안한다.

- D0: 기존 보정기 동결.
- D1: 절편만 갱신(기저 위험 변화), 기울기 고정.
- D2: 절편·기울기 또는 결합 계수 갱신; 물리 센서 반응이 바뀌면 모델 자체 갱신 후보.

결정 시점의 H와 레이블 확정 시점의 차이를 반영하여, 이미 정답이 확정된 과거 자료만으로 갱신한다. 다음 운전 구간은 검증용으로 고정한다. 반복 갱신은 새로운 자료를 사용할 뿐 그 자료에서 평가한 점수를 외부 성능으로 발표하라는 뜻이 아니다.

### 3.2 2024 NeurIPS: 정답 없는 목표 도메인 보정의 조건

Teodora Popordanoska, Gorjan Radevski, Tinne Tuytelaars, Matthew B. Blaschko (2024), LaSCal: Label-Shift Calibration without target labels, NeurIPS 37, https://proceedings.neurips.cc/paper_files/paper/2024/hash/783c5986e1d6112cb4688d9b2105609a-Abstract-Conference.html ; https://doi.org/10.52202/079017-2088 .

LaSCal은 목표 도메인에 정답 레이블이 없고 P_t(X|Y)=P_s(X|Y)인 label shift 조건에서 보정오차를 추정하고 사후 보정하는 방법을 연구한다. 논문 초록으로 확인된 범위는 이 가정과 실험 주장이며 AMS 다중 레이블에서의 수치는 not found.

공장으로의 이식에서 확인할 문제는 개별 원인 발생률이 아니라 조합별 발생률이다. 가능한 원인 조합 y의 훈련 발생률 π_s(y)>0, 목표 발생률 π_t(y), 훈련 posterior Q_s(y|x)로 두면, label shift 조건 아래

$$
Q_t(y\mid x)=\frac{Q_s(y\mid x)\pi_t(y)/\pi_s(y)}
{\sum_{y'}Q_s(y'\mid x)\pi_t(y')/\pi_s(y')}.
$$

이는 베이즈 정리에서 유도한 식이다. 개별 원인 비율을 바꾸는 방식만으로 공동 구조 변화까지 해결하는 것은 별도 가정이 필요하다. 일반 보고서의 식과 중복되므로 여기서는 **무레이블 갱신의 허용 범위**가 핵심이다.

| 변화 유형 | AMS에서의 예 | 갱신 판단 |
|---|---|---|
| 모집단 기저율만 | 동일 물리 모형·레시피에서 주입 비율 변경 | 위 조건을 확인한 경우 우선 절편/사전율 변경 후보 |
| 공동 비율만 | 같은 개별 고장율, 공용 유틸리티 때문에 동시 발생 증가 | 개별 절편 변화로는 검출 못 할 수 있음; 결합 재평가 |
| 센서 반응 | 새 레시피, 공정 간 상쇄·센서 노후화 | label shift만으로 처리 불가 |
| 데이터 선택 | 감지된 이벤트·선택된 레버만 라벨 확인 | 목표 집단의 대표성 검증 필요 |
| 훈련에 없는 조합 | 이전에 존재하지 않은 상류/하류 동시 결함 | π_s(y)=0인 조합에 위 식 직접 적용 불가 |

수학적 조건과 방법 근거: https://proceedings.neurips.cc/paper_files/paper/2024/hash/783c5986e1d6112cb4688d9b2105609a-Abstract-Conference.html . 개별 보정이 그대로 유지되면서 공동만 변화하는 경우의 독립 합성 시험은 제6절에 있다.

### 3.3 2023 원자력 위험 평가: 희소한 공통원인 고장을 어떻게 묶는가

Sai Zhang, Corwin L. Atwood, Zhegang Ma (2023), Developing Component-Specific Prior Distributions for Common Cause Failure Alpha Factors, Idaho National Laboratory, INL/EXT-21-65527 Rev.1, NRC용 기술 보고서, https://nrcoe.inl.gov/publicdocs/CCF/INL-EXT-21-65527.pdf . 공식 PRA 지침 목록 https://prastandards.sandia.gov/pra-methods-report/ ; 공식 갱신 페이지 https://nrcoe.inl.gov/ .

이 보고서는 1997–2015 자료를 사용해 펌프·밸브·스트레이너·발전기·기타의 유형별 prior를 구하고 범용 prior와 비교한다. 원자력 안전 계수 자체가 아니라 **희소 사건을 유형별로 모으고, 범용 사전분포와 유형별 사전분포의 민감도를 확인하는 절차**를 가져온다.

공동 고장 다중도 K에 대한 AMS식 축소 모형:

$$
\alpha_{k,g}=P(K=k\mid K\ge1,g),\qquad \sum_{k=1}^{m_g}\alpha_{k,g}=1.
$$

g는 공통 노출을 가진 설비군, m_g는 그 군의 설비 수, k는 사건 하나에서 함께 활성화된 설비 개수다. 사건 단위 n_{kg}를 세고 Dirichlet prior η_g를 두면

$$
E[\alpha_{k,g}\mid n_g]={n_{kg}+\eta_{kg}\over\sum_j(n_{jg}+\eta_{jg})}.
$$

이 식은 완전 관측된 상호 배타적 사건 다중도 범주를 위한 간단한 Dirichlet-multinomial 모형이다. NRC의 실제 부분 고장 impact vector, 시험 방식, 구성품 기회 수 조정 절차 전체를 재현한 것은 아니다. α는 무차원이며 고장 노출 시간당 절대 발생률이 아니다. 공통원인 발생 사건과 우연히 겹친 독립 사건을 별도 기록해야 한다.

보고서 8.3절의 유형별 CCF alpha factor 평균과 범용 prior의 비교(저자의 요약 범위, 상대 변화이며 퍼센트포인트가 아님):

| 유형 | 2015 유형별 prior 평균 vs 범용 prior | 특정 후속 추정의 변화 예 |
|---|---|---|
| 펌프 | 약 50% 낮음 | ALL-MDP-FS 약 10–25% 낮음 |
| 밸브 | 약 20–100% 높음 | AFW-AOV-FTOC 약 20–40% 높음 |
| 스트레이너 | 약 2–4배 | ALL-TSA-PG 약 100% 높음 |
| 발전기 | 약 60% 낮음 | EPS-EDG-FS/FR 약 20–40% 낮음 |

출처: https://nrcoe.inl.gov/publicdocs/CCF/INL-EXT-21-65527.pdf . 여기의 분모는 비교하는 기존 alpha factor 평균, 자료는 미국 상업 원전 구성품 CCF 데이터이다. 위 수치는 절대 확률의 범위가 아니며 AMS prior의 기본값으로 쓰면 안 된다. 원전 보고서 PDF 본문은 확인했으나 표지 이미지 스크린샷 요청은 cache miss로 실패했다.

**이식 제안:** 설비/소모품/환경/사람/차량을 모두 하나의 prior로 묶지 않는다. 공통 유틸리티, 동일 유지보수 정책, 동일 레시피 변경, 공간 환경 등 공유 노출 그룹을 정의하고 그 노출 내 공동 사건 다중도를 센다. 범용 prior와 유형별 prior를 모두 비교하고 sparse 그룹은 불확실성 표시. TAKT의 유형별 n, 독립 노출 수, 공통원인 주입 빈도, 실제 공장의 공통원인 계수: not found.

## 4. (b,c) 기상·제어·운영 의사결정: 결합 모형 검증의 전이

### 4.1 2025 기상 통계: 모든 원인 평균 점수만으로는 부족하다

Romain Pic, Clément Dombry, Philippe Naveau, Maxime Taillardat (2025), Proper scoring rules for multivariate probabilistic forecasts based on aggregation and transformation, Advances in Statistical Climatology, Meteorology and Oceanography 11:23–58, https://doi.org/10.5194/ascmo-11-23-2025 ; 공개 원문 https://ascmo.copernicus.org/articles/11/23/2025/index.html ; 연구 코드 https://github.com/pic-romain/aggregation-transformation .

저자들은 여러 변수를 함께 예보할 때 검증하려는 특성에 맞게 변환과 집계를 적용하는 점수 체계를 제시하고 모의 실험 및 중부 유럽 풍속 자료에서 검토했다. AMS도 결합 분포를 대상으로 각각 다른 사건을 점수화할 수 있다.

예측 Q와 관측 벡터 y, 변환 T(y)에 대해

$$
S_T(Q,y)=\big(E_Q[T(Y)]-T(y)\big)^2.
$$

이 점수의 기대값은 참 분포 P 아래에서

$$
E_P[S_T(Q,Y)]=\operatorname{Var}_P(T(Y))+
\big(E_Q[T(Y)]-E_P[T(Y)]\big)^2
$$

로 분해된다. 따라서 변환된 평균을 정직하게 예측하는 것이 기대 점수를 최소화한다. 단 하나의 변환이 전체 결합을 유일하게 결정하지 않으므로 전체 분포에 대해 엄격 적정이라고 항상 말할 수 없다. 위 식은 Pic et al.의 일반 원리를 이진 원인에 적용한 직접 유도다.

| 변환 T(y) | 예측 의미 | 점수 단위 |
|---|---|---|
| y_c | 원인 c의 존재 | 무차원 Brier |
| y_c y_d | 특정 두 원인이 동시에 활성 | 무차원 Brier |
| 1(sum y>=1) | 어떤 원인이라도 활성 | 무차원 Brier |
| 1(sum y>=2) | 복수 원인 활성 | 무차원 Brier |
| sum y | 활성 원인 수의 기대값 | 원인 수 제곱 |
| 1(y∈G) | 특정 조합군 발생 | 무차원 Brier |
| abs(y_c-y_d) | 쌍의 불일치 | 무차원 |

특히 논문의 variogram score 형태를 이진 벡터로 옮기면

$$
VS(Q,y)=\sum_{c<d}w_{cd}
\{p_c+p_d-2r_{cd}-|y_c-y_d|\}^2.
$$

w_cd>=0은 사전 고정 가중치다. 비교하는 쌍 집합과 sum w를 공개하고 필요하면 정규화한다. 0이 많거나 일부 쌍만 중요하면 그런 의미에 맞게 가중치를 정한다. 이는 동일 주변값이지만 공동이 다른 모델을 구별할 수 있는 보조 점수이지 모든 고차 결합을 검증하는 만능 지표는 아니다. 전체 가능한 조합 Q를 산출할 수 있는 소규모 그룹에 대해서는

$$
BS_{\rm joint}=\frac1N\sum_i\sum_{y\in\{0,1\}^K}
(Q_i(y)-1[Y_i=y])^2
$$

도 계산한다. 범위는 0~2(클래스 수로 나누지 않은 관례); 이진 개별 Brier의 범위 0~1과 구별한다. Q를 산출하지 않는 독립 기준선에는 명시적으로 독립 곱을 쓰거나 해당 지표를 not found로 표시한다. 풍속에서 얻은 수치 범위는 AMS 확률 허용 기준과 관계없다.

### 4.2 2022 HVAC: 복합 고장은 영향 방향까지 바꿀 수 있다

Bahareh Kiamanesh, Ali Behravan, Roman Obermaisser (2022), Fault Injection with Multiple Fault Patterns for Experimental Evaluation of Demand-Controlled Ventilation and Heating Systems, Sensors 22(21):8180, https://doi.org/10.3390/s22218180 ; 본문 https://www.mdpi.com/1424-8220/22/21/8180 ; 공식 서지 https://pubmed.ncbi.nlm.nih.gov/36365878/ .

연구는 유지보수 자료를 참고한 복합 고장 패턴을 MATLAB/Simulink 기반 난방·환기 모델에서 실행한다. 주입 속성은 타이밍·장소·지속·유형·크기·발생 확률을 포함한다. 연구의 5개 시나리오, 14개 고장 사례와 일부 CO2 센서+난방 액추에이터 조합의 약 70% 이상 에너지 증가, 다른 하위 시나리오의 약 67% 에너지 감소 및 불쾌감 증가라는 결과는 해당 HVAC 모의 실험에 한정된다. 분모는 해당 정상/비교 조건의 에너지 소비이며 절대 kWh나 단위 고장 사후확률은 아니다. 원시 시계열 공개 자료는 논문 Data Availability Statement에서 별도 제공되지 않아 not found.

전이 제안: AMS가 주입하는 복수 원인 A,B에 대해 정상, A만, B만, A+B의 2×2 설계를 동일 시드와 레시피에서 평가한다. 센서/비용/공정 성능 지표 Z에 대한 교호작용을

$$
I_{AB}=Z_{11}-Z_{10}-Z_{01}+Z_{00}
$$

로 계측한다. Z가 온도라면 I의 단위도 온도 차이(K), Z가 에너지면 J 또는 kWh, Z가 비용이면 장부의 비용 단위다. 선형 가산이 성립하면 I=0; 0이 아닐 때 원인 효과가 단순합이라는 가정을 검토한다. 원인별 독립적인 시뮬레이션의 결과를 임의로 더해 복합 원인의 likelihood나 조치 효과를 산출하지 않는다. 위 2×2 식은 본 보고서의 실험 설계이며 HVAC 수치를 이식하는 것이 아니다.

실제 AMS에서는 동시·선행·후행·부분 중첩을 각각 포함하고 효과가 빠르게 사라지는 사람·차량 이벤트를 별도 처리한다. 동일 시드에서 조치와 hold의 자연 종료를 비교한다.

### 4.3 운영 연구 관점: 보정 개선이 실제 해결을 보장하지 않는다

이웃 분야의 검색·광고는 순위와 지불 여부를 분리하고, 임상은 예측 검증과 실제 의사결정의 평가를 분리한다. 근거: Ullah et al. (2025) https://doi.org/10.1145/3690624.3709333 ; Tanner et al. (2023) https://doi.org/10.1186/s41512-023-00163-z ; 임상 갱신 방법론 검토 https://pubmed.ncbi.nlm.nih.gov/36510134/ .

TAKT에 대한 별도 의사결정 제안: 레버 a의 효과가 원인 y 조합에 따라 달라지는 경우, 정상 기준이 hold일 때

$$
V(a)=\sum_y Q_i(y)\,\Delta U(a,y),\qquad
\Delta U(a,y)=U(a,y,h)-U(\text{hold},y,h).
$$

효용 U의 부호와 단위, h, 가능한 레버 A_i를 사전에 선언한다. 가용 레버가 없는 원인을 진단 후보에서 지우지 않는다. 레버 후보의 비용뿐 아니라 개입 실패의 위험도 고려하며 hold를 기본 선택지로 포함한다. 120초 내 실행 가능한 평가 수는 내장 what-if의 실측 시간 및 오버헤드로 결정한다. 높은 원인 posterior가 높은 조치 성공 posterior라는 가정은 금지한다.

어떤 후보의 물리 평가에 정보 가치가 있는지 보는 프로젝트 설계안:

$$
EVSI=\mathbb E_Z[\max_a E(U(a,Y)\mid H,Z)]-\max_a E(U(a,Y)\mid H),
$$

Z는 후보 평가를 통해 얻을 수 있는 추가 관측 또는 what-if 결과, 단위는 U와 같다. 완전한 결합 분포와 실제 what-if 결과 분포가 알려져야 계산 가능하다. 후보 평가 자체의 벽시계 제한과 정보 획득 비용을 별도로 적용한다. 현재 AMS의 EVSI 실측값, 후보별 효과 분포, 79초보다 빠른 검증 가능한 근사 평가: not found. 따라서 EVSI를 지금 도입해 해결률을 높였다고 주장하지 않는다.

## 5. (d) 공개 검증 자료: 다중 고장과 단일 고장 자료의 분리

### 5.1 새 자료 중 가장 직접적인 후보 — DAYPSCI (2026)

Juan Vicente Martín-Fraile, Nuño Basurto Hornillos, Jesús Enrique Sierra-García, Álvaro Herrero (2026), DAYPSCI: Event-based dataset for anomaly detection through fault injection in PLC-controlled industrial cyber-physical systems, Data in Brief, article 113146. https://doi.org/10.1016/j.dib.2026.113146 ; 논문 검색 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13505426/ ; 자료 DOI https://doi.org/10.71486/2drf-1g53 ; 직접 기관 URL https://hdl.handle.net/10259/11686 .

논문에 기술된 데이터는 Siemens S7-1200/S7-1500 PLC 기반 마킹 시험대와 디지털 트윈에서 수집되며, baseline·센서·솔레노이드 액추에이터·복합 시나리오가 있다. 각 배치는 CSV, PCAPNG, 실험 구성 설명 Markdown을 포함한다. 시간은 고정 샘플 간격이 아니라 변화 시점, scan_id 및 event_order로 구분된다. 논문은 6개 센서, 3개 액추에이터, 1개 센서+액추에이터 복합 고장 구성을 설명한다.

논문 Table 2에는 anomaly 0=정상, 1=센서, 2=액추에이터, 3=복합, 4=간접 영향이 제시된다. 즉 3을 단일한 다른 고장 클래스라기보다 센서와 액추에이터의 두 활성 플래그를 얻을 수 있는 후보 레이블로 해석하되, 구체적인 고장 대상·활성 구간은 fault descriptor와 실험 구성 및 시간 정보를 함께 확인해야 한다. 4를 별도 근본 원인으로 취급하지 않는다. 아래 변환은 Table 2의 유형 수준 설명에 대한 임시 교차표이며 실제 원시 행의 의미 검증 전에는 확정 사양이 아니다.

| anomaly 값 | 유형 수준 주입 후보 | 추가 확인 |
|---:|---|---|
| 0 | 센서=0, 액추에이터=0 | 실제 활성 구간인지 fault 필드 확인 |
| 1 | 센서=1 | 센서 ID·시작/종료 |
| 2 | 액추에이터=1 | 밸브 ID·시작/종료 |
| 3 | 센서=1, 액추에이터=1 | 각 원인의 실제 중첩 구간 |
| 4 | 간접 이상 | 원인 주입 라벨로부터 분리; 모르면 NA |

접근: 논문은 기관 저장소에서 제한 없이 공개된다고 명시한다. 저장소 DOI를 직접 열었으나 cache miss였고 원시 파일·정확한 자료 라이선스(재배포 허용 조건 포함) 및 다중 고장 행 수는 not found. 논문 정보와 제공된 접근 링크는 확인했으나 실제 아카이브를 다운로드하지 않았으므로 위 변환을 실행했다고 주장하지 않는다. 복합 구성 한 종류라는 제한 때문에 전체 반도체 12공정의 독립 다중 원인 검증 자료로 일반화할 수 없다. 대신 **주입 설정과 결과를 분리하고 실제 동시 구간을 다시 구축하는 외부 검증 후보**로 우선순위를 부여한다.

### 5.2 검증 후보와 부적합 자료를 구분한 표

| 자료 / 출처 | 관측 단위·규모 및 공동 정답 | 접근 조건 | 사용 판정·한계 |
|---|---|---|---|
| DAYPSCI, Martín-Fraile et al. (2026), Data in Brief https://doi.org/10.1016/j.dib.2026.113146 | PLC 이벤트; 센서 6, 액추에이터 3, 복합 구성 1. 구성 기록 및 유형 라벨 | 공개라고 논문 명시, 상세 라이선스 not found. https://hdl.handle.net/10259/11686 | 복합 정답 재구축 후보. 실제 원시 파일 미검증 |
| AI4I 2020, S. Matzka (2020), IEEE AI4I 및 UCI https://doi.org/10.24432/C5HS5C | 합성 가공 데이터 10,000행, 5개 이진 failure-mode 열 TWF/HDF/PWF/OSF/RNF | CC BY 4.0, https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset | 이진 다중 레이블 스키마의 간단한 시험. 물리적 고장 주입 시계열 아님, 동시 활성 시간 검증 불가 |
| causRCA (2025), Zenodo https://zenodo.org/records/15876410 | 실제 CNC 정상 기록, HIL에서 주입한 고장 원인/진단, 전문가 인과 그래프; 냉각·유압·프로브 | 공개 레코드, 원시 아카이브 미열람; 확인된 재배포 조건 not found | 인과 그래프·증거 경로 검증 후보. 복수 동시 원인 정답 행 수 not found. OPC UA 공개 시각이 실제 변화 순서와 다를 수 있음 |
| RCAEval v2 (2024/2025), Zenodo https://zenodo.org/records/14590730 | 마이크로서비스 3종, 735 failure case, 11 fault type, 원인 서비스/지표; RE1/2/3=375/270/90 | 공개 레코드, ZIP 총 5.2 GB, 라이선스 정확한 값 not found. https://github.com/phamquiluan/RCAEval | 멀티모달 증거·랭킹 검증용. 복수 독립 원인 동시 주입 정답은 not found |
| Kiamanesh et al. (2022), Sensors https://doi.org/10.3390/s22218180 | HVAC 모의 실험의 5 시나리오, 14 fault case 및 복합 패턴 | 논문 공개, 원시 자료 not found | 주입 설계 참고, 외부 Brier 재계산용 아카이브 아님 |
| Labeled Datasets for Air Handling Units Operating in Faulted and Fault-free States (2025), Scientific Data https://www.nature.com/articles/s41597-025-06179-y | AHU의 정상/개별 고장 시계열; 논문 명시: 한 번에 단일 고장 | 논문 공개, 실제 자료 이용 조건 이번 조사 not found | 단일 고장 기준선용, 복합 시험으로 사용 불가 |

AI4I에 대해서는 UCI의 공식 문서가 생성 규칙을 제공한다. 예를 들어 HDF는 온도차가 8.6 K 미만이고 회전수가 1380 rpm 미만일 때; PWF는 토크(Nm)×각속도(rad/s)가 3500 W 미만 또는 9000 W 초과일 때 발생한다. 도구 마모 단위는 min이다. 이 수치는 해당 합성 데이터 정의이며 TAKT의 센서 기준 또는 독립 원인율이 아니다. 온도·토크 등과 레이블이 동일 생성 규칙에 의해 연결되므로, 진단의 물리식이나 원인 확률이 일반화됐다고 검증할 수 없다. 자료가 복수 모드 열을 가진 것은 분명하나 원시 CSV를 다운로드하는 두 시도가 실패했으므로 실제 공동 라벨 수와 OR 레이블의 일관성은 not found. 근거: https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset .

기존 F104에 이미 있는 TwinFlow, NASA ADAPT와 모터 복합 고장 자료를 우선 그대로 유지한다. 새로운 보고서는 이를 다시 열거해 직접 증거의 양을 부풀리지 않는다. TwinFlow 시나리오 및 정답 구조 확인에 사용할 공식 URL은 https://github.com/imb-hsu/twinflow 이며 기존 보고서에 이미 있다.

### 5.3 외부 자료의 실제 검증을 위한 고정 절차 (미실행)

1. 데이터·라이선스·원본 hash·버전·읽은 파일명·배치 ID를 manifest에 기록한다.
2. 고장 구성과 시작/종료 정보로 라벨을 구축하고 실제 원인 활성, 전파된 증상, 정상, 미확인 정답을 나눈다. DAYPSCI는 scan_id/event_order와 시간에 맞춰 활성 구간을 재구축한다.
3. train/cal/test는 전체 배치 또는 원인 주입 episode 단위로 나눈다. 겹친 창을 다른 분할에 넣지 않는다. 복합 배치가 단 하나라면 그 배치를 학습하면서 동시에 독립 복합 홀드아웃이라고 주장할 수 없다.
4. DAYPSCI에서 센서 및 액추에이터 단일/정상 배치로 모델 개발, 별도 단일 배치에서 보정, 복합 배치에서 미지 조합 스트레스 검증을 우선 고려한다. 데이터 구조가 실제로 독립된 반복 배치를 제공하는지 확인하기 전에는 검증 완료가 아니다.
5. 복합 결합 파라미터를 배울 독립 복합 배치가 부족하면 합성/TAKT 훈련에 의존한 zero-shot 전이임을 명시한다. 실제 외부 복합에서 결합 학습·보정·홀드아웃을 모두 충족하는 배치 수: not found.
6. 단일 원인만 있는 자료와 복합 자료의 성능을 섞어 평균 내지 않는다. 공개 데이터의 ground truth는 프로젝트의 물리·경제적 조치 효과 정답과 다르다.

위 절차의 구체적인 비교 지표는 제6절의 재현 코드를 실제 예측/라벨 조인으로 교체해 적용한다. 데이터 구조 근거: https://doi.org/10.1016/j.dib.2026.113146 ; https://zenodo.org/records/15876410 .

## 6. (e) 재현 가능한 독립 시험: 주변 보정만으로는 공동 보정이 안 된다

### 6.1 가설과 시험의 목적

기존 F104의 합성 실험은 기저율 변화, 중복 센서, 결합 우도 변화를 동시에 다뤘다. 이번 시험은 **공동 의존성만의 효과**를 분리한다. 독립된 세 증거 층에 대해, 서로 다른 원인 A와 B의 보정된 주변확률은 모든 비교 팔에서 동일하게 유지하되 결합 확률만 다르게 한다. 결합이 안정적인 홀드아웃 H와 결합만 바뀌는 홀드아웃 H'를 만든다.

이는 논문 데이터가 아니라 본 보고서에서 선택한 고정 빈도 합성 테스트이며 2026-11-29에 Python/NumPy/SciPy로 계산했다. 무작위 표집 변동을 없애기 위해 각 층에서 정확한 정수 빈도를 사용한다. 현장의 데이터 크기나 실제 빈도에 대한 가정으로 사용하면 안 된다.

| 증거 층 j | N | P(A) | P(B) | 보정 자료 및 H의 P(AB) | H'의 P(AB) |
|---|---:|---:|---:|---:|---:|
| 1 | 1000 | 0.10 | 0.20 | 0.06 | 0.01 |
| 2 | 1000 | 0.30 | 0.40 | 0.20 | 0.05 |
| 3 | 1000 | 0.60 | 0.50 | 0.40 | 0.20 |

모든 집단은 3,000건이다. 보정 자료와 H는 같은 모집단의 별도 개념적 집단이지만 고정 빈도를 의도적으로 똑같이 설정했다. 따라서 이는 독립 추출에서 얻은 일반화 성능 실험이 아니라 분포가 동일할 때의 정확한 수학적 홀드아웃 단위 테스트다. H'에서는 주변확률을 그대로 두고 결합만 변경했다.

| 집단/층 | (00,10,01,11) 건수 |
|---|---|
| 보정 및 H / 1 | 760, 40, 140, 60 |
| 보정 및 H / 2 | 500, 100, 200, 200 |
| 보정 및 H / 3 | 300, 200, 100, 400 |
| H' / 1 | 710, 90, 190, 10 |
| H' / 2 | 350, 250, 350, 50 |
| H' / 3 | 100, 400, 300, 200 |

### 6.2 모델, Brier와 기울기의 정의

B0: 원인별 과신 모형을 흉내 낸 raw p0=σ(2 logit(p)), q0=σ(2 logit(q)), joint=p0q0. B0는 실제 AMS가 아니다. B1: 보정 자료에서 얻은 p,q를 그대로 사용하는 원인별 완전 보정 독립 기준선; r=pq. M: 같은 주변확률을 사용하되 보정 자료의 11 빈도로 r을 추정. 세 팔의 확률을 H'에서 변경하지 않는다.

원인 또는 변환 사건 e별 N_e개의 확인된 정답에 대해

$$
BS_e=\frac1{N_e}\sum_i(p_{ie}-y_{ie})^2,\quad 0\le BS_e\le1.
$$

원인별 macro는 각 원인 BS의 산술 평균. AB의 y는 Y_A Y_B, any의 y는 1[Y_A+Y_B>=1]로 정의한다. 각 사건별 calibration slope β는 다음 이항 로지스틱 재회귀의 기울기다.

$$
\logit P(Y_e=1)=a_e+\beta_e\logit(p_e).
$$

예측값이 0 또는 1인 경우 사전 지정한 clipping 또는 정확 확률 경계를 따로 보고하는 방식이 필요하다. 이 실험에는 0,1 예측이 없다. 이상적인 약한 보정은 a=0, β=1. 하나의 기울기가 모든 reliability 곡선을 대체하지 않는다. 기상 연구의 변환별 점수 근거: https://doi.org/10.5194/ascmo-11-23-2025 ; 임상 갱신 연구의 intercept/slope/Brier 근거: https://doi.org/10.1186/s41512-023-00163-z .

### 6.3 실제 계산 결과

H(결합 구조 안정, N=3000, 모든 사건에 동일 분모):

| 모형 | BS(A) | BS(B) | macro BS(A,B) | BS(AB) | BS(any) | slope A | slope B | slope AB | slope any |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B0 | 0.192402 | 0.226151 | 0.209276 | 0.161998 | 0.233254 | 0.50000 | 0.50000 | 0.36362 | 0.46623 |
| B1 | 0.180000 | 0.216667 | 0.198333 | 0.158133 | 0.220133 | 1.00000 | 1.00000 | 0.78388 | 0.85858 |
| M | 0.180000 | 0.216667 | 0.198333 | 0.152133 | 0.214133 | 1.00000 | 1.00000 | 1.00000 | 1.00000 |

H' (의존성만 변경, N=3000):

| 모형 | BS(A) | BS(B) | macro BS(A,B) | BS(AB) | BS(any) | slope A | slope B | slope AB | slope any |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B0 | 0.192402 | 0.226151 | 0.209276 | 0.079617 | 0.209912 | 0.50000 | 0.50000 | 0.55408 | 0.71223 |
| B1 | 0.180000 | 0.216667 | 0.198333 | 0.077467 | 0.179467 | 1.00000 | 1.00000 | 1.17807 | 1.29743 |
| M | 0.180000 | 0.216667 | 0.198333 | 0.094133 | 0.196133 | 1.00000 | 1.00000 | 1.46395 | 1.48743 |

원인별 reliability: 각 행 N=1000, 실제 양성 수와 M/B1 예측은 두 홀드아웃에서 동일. B0는 같은 원인별 랭킹을 유지하면서 확률을 왜곡한다.

| 층 | 실제 A | B0 A | B1/M A | 실제 B | B0 B | B1/M B |
|---|---|---:|---:|---|---:|---:|
| 1 | 100/1000=0.10 | 0.01220 | 0.10 | 200/1000=0.20 | 0.05882 | 0.20 |
| 2 | 300/1000=0.30 | 0.15517 | 0.30 | 400/1000=0.40 | 0.30769 | 0.40 |
| 3 | 600/1000=0.60 | 0.69231 | 0.60 | 500/1000=0.50 | 0.50000 | 0.50 |

공동 사건 reliability (N=1000/층):

| 층 | B0 AB | B1 AB | M AB | H 실제 AB | H' 실제 AB |
|---|---:|---:|---:|---|---|
| 1 | 0.00072 | 0.02 | 0.06 | 60/1000=0.06 | 10/1000=0.01 |
| 2 | 0.04775 | 0.12 | 0.20 | 200/1000=0.20 | 50/1000=0.05 |
| 3 | 0.34615 | 0.30 | 0.40 | 400/1000=0.40 | 200/1000=0.20 |

H에서 M은 B1보다 AB Brier 0.006 낮다. H'에서는 0.016666... 높다. H'의 AB 자체가 더 희귀하므로 H와 H'의 절대 Brier가 다르다고 모델이 더 좋은 환경이라고 판단하지 않는다. 핵심 비교는 같은 집단 안에서의 짝 차이이다.

**반증의 의미:** 개별 확률과 slope가 완벽해도 고장 원인들의 동시 발생확률은 크게 빗나갈 수 있다. M은 결합 구조가 유지된다는 전제에서만 B1보다 낫다. H'에서의 역전은 의존 구조가 바뀌어도 결합 보정이 계속 우월하다는 주장을 반박한다. 실제 공장 표본의 신뢰구간을 추정한 것이 아니며, 고정된 세 층·두 레이블을 넘어선 성능 증거가 아니다.

### 6.4 재현 코드 (이번 조사에서 실행한 계산과 동일한 연산)

Python 3, NumPy, SciPy. RNG 사용 없음. 각 층의 양성 비율을 정확한 빈도로 표현하여 Brier 평균과 로지스틱 slope를 계산한다.

```python
import numpy as np
from scipy.special import expit, logit
from scipy.optimize import root

# Separate, fixed-frequency calibration group, 1000 per stratum.
cal = np.array([[760,40,140,60],
                [500,100,200,200],
                [300,200,100,400]])
H = cal.copy()  # stipulated same distribution; NOT a random sample
Hp = np.array([[710,90,190,10],
               [350,250,350,50],
               [100,400,300,200]])

def margins(count):
    pr = count / count.sum(axis=1, keepdims=True)
    return pr[:,1]+pr[:,3], pr[:,2]+pr[:,3], pr[:,3]

A,B,J = margins(cal)
rawA,rawB = expit(2*logit(A)),expit(2*logit(B))
models = {
    'B0': (rawA,rawB,rawA*rawB),
    'B1': (A,B,A*B),
    'M': (A,B,J)
}

def events(a,b,c):
    return np.stack([a,b,c,a+b-c], axis=1)

for name, counts in [('holdout',H), ('shift',Hp)]:
    truth = events(*margins(counts))
    assert np.all(counts.sum(axis=1)==1000)
    for m, (a,b,c) in models.items():
        assert np.all(c>=np.maximum(0,a+b-1)-1e-12)
        assert np.all(c<=np.minimum(a,b)+1e-12)
        p = events(a,b,c)
        # Mean over equally sized strata of Bernoulli squared error.
        bs = np.mean(truth*(1-p)**2+(1-truth)*p**2,axis=0)
        slopes, intercepts = [], []
        for x,y in zip(p.T,truth.T):
            X=np.column_stack([np.ones(len(x)),logit(x)])
            sol=root(lambda z:X.T@(expit(X@z)-y),[0,1])
            assert sol.success
            intercepts.append(sol.x[0]); slopes.append(sol.x[1])
        print(name,m,'BS',np.round(bs,6),
              'slope',np.round(slopes,5),
              'macro',round(bs[:2].mean(),6))
        print('intercepts',np.round(intercepts,5))
        print('preds',np.round(p,5))
```

## 7. (e) 실제 AMS 홀드아웃 실험 계약 — 최근 동향을 반영한 추가 제안

### 7.1 실험 팔과 분할

기존 일반 보고서의 BN 대조 실험을 그대로 반복하는 대신 다음 추가 팔을 지정한다. 비교할 수 있도록 같은 결정, 원인 우주, 센서 cutoff, 원인 정답 및 시간 예산을 사용한다.

| 팔 | 기존 모델과 차이 | 테스트하는 가설 |
|---|---|---|
| C0 | 현재 켜져 있는 AMS 그대로 | 실제 제품 기준선 |
| C1 | 현재 점수에 원인별 로짓 또는 적정 손실 기반 보정 | 주변 보정만으로 충분한지 |
| C2 | C1 주변값 고정 + 사전에 선정한 공동 사건에 대한 일관된 결합 보정 | 공동 보정의 순수 이득 |
| C3 | C2 + 시간 구간별 절편/의존 계수 동적 갱신 | 시간·운전 상태 변화를 따라갈 수 있는지 |
| C4 | 충분한 표본이 있으면 SPA/LPR 또는 공동 보정 ML 학습 | 모델 구조·손실 개선이 유의한지 |

고장 빈도가 높은 실험용 분포와 목표 운영 분포는 별도로 기록한다. 희귀 원인을 과대표집한 train의 확률을 운영 분포에 바로 적용하지 않는다. C1~C4에 같은 평가 행을 적용하고, C0가 확률을 내지 않는다면 C0 순위와 별도 변환 기준선의 성능을 명확히 나눈다.

시간적으로 미래의 판/런을 최종 홀드아웃으로 고정하고, train→cal→test 순서와 코드·설정 hash를 저장한다. 62개 고정 시점은 개발에 사용했을 가능성이 있으므로 과거 회귀 시험과 새 검증을 구별한다. 실험을 위한 새 주입 조합, 시드, 판 수는 검증 목적별로 필요한 정밀도 및 물리 조합의 빈도를 보고 정한다. 프로젝트 고유의 필요 샘플 수: not found.

특히 아래 홀드아웃은 별개 표로 보고한다.

- H1: 보정 단계와 같은 물리 구조, 새 판·시드·episode.
- H2: 개별 기저율 변화, 조건부 센서 반응은 유지.
- H3: 개별 원인율이 같고 공용 자원 또는 정책에 따른 의존 구조만 변경.
- H4: 복합 고장으로 증상 상쇄/증폭이 발생하는 조합, 또는 미학습 조합.
- H5: 증거 복제, 결측, 센서 자체 고장, 운영 상태 전환.
- H6: 소모품 레버 없음, 짧은 자체 종료 원인. 진단은 평가하되 개입 효과는 별도.

근거: 시간에 따른 임상 갱신 https://doi.org/10.1186/s41512-023-00163-z ; label shift https://proceedings.neurips.cc/paper_files/paper/2024/hash/783c5986e1d6112cb4688d9b2105609a-Abstract-Conference.html ; HVAC 복합 주입 https://doi.org/10.3390/s22218180 .

### 7.2 평가 기록과 재현 통계

원인별/공동 사건별 N, 양성 수, 음성 수, 미확인 수, coverage, 평균 예측, 관측 비율, Brier, slope와 intercept를 저장한다. reliability bin 경계는 사전에 고정하고 각 bin에서 n_b, 평균 예측, 양성 수/n_b를 함께 저장한다.

$$
\bar p_{cb}=\frac1{n_{cb}}\sum_{i\in b}p_{ic},\qquad
\bar y_{cb}=\frac1{n_{cb}}\sum_{i\in b}Y_{ic}.
$$

희귀 원인에서는 빈 bin과 한쪽 결과만 존재하는 그룹을 보정 양호라고 하지 않는다. slope가 식별되지 않으면 not found. 각 원인 및 사전에 고른 쌍의 점수를 같은 run에 대한 짝 차이로 비교한다. 반복 시점을 독립 표본처럼 사용하지 않기 위해 독립 판/시드/런 단위 bootstrap 등의 불확실성 평가를 사전 등록한다. 원인별 고장율이 달라지면 절대 Brier만으로 서로 다른 원인/집단의 성능을 비교하지 않고 해당 모집단의 기저율 기준선과 비교한다.

예를 들어 훈련/보정 자료에서 동결한 상수 기저율 q_c를 기준으로 BS_ref를 계산하고 BS_ref>0이면

$$
BSS_c=1-\frac{BS_c}{BS_{ref,c}}.
$$

0이면 기준선과 같고 음수면 기준선보다 나쁘다. 평가 자료의 정답 평균을 미리 알려진 기저율처럼 사용하지 않는다. 이 식은 본 연구의 비교 정의다. 적정 점수와 변환 검증의 근거: https://doi.org/10.5194/ascmo-11-23-2025 .

운전 모집단에서 원인별·공동 확률의 reliability 및 선택된 후보의 별도 보정을 기록한다. 단일 경제 판정 0/81만으로 확률 보정의 원인을 식별할 수 없으므로 제품 진단, 조치 가능성, 실제 조치 성과를 각각 평가한다.

### 7.3 기각·보류 조건

| 주장 | 무효화/보류 결과 |
|---|---|
| 개별 보정 개선 | C1이 현재의 확률 기준선보다 독립 H1에서 악화하거나 개선을 뒷받침할 충분한 증거가 없으면 기각/보류 |
| 결합 보정 필요 | 같은 주변확률을 고정한 C2가 H1의 사전 지정 공동 사건 BS에서 C1보다 개선되지 않으면 도입 근거 없음 |
| 의존성 전이 | H3/H4의 독립 검증에서 C2가 C1보다 악화하면 해당 조건에서 결합 재사용 주장 기각 |
| 동적 갱신 유용 | 새 홀드아웃 H2/H3에서 동결 모형보다 성능 저하 또는 불안정해지면 갱신 정책 기각 |
| 공유 증거 회계 | 동일 증거 복제만으로 posterior가 달라지거나 물리적으로 불가능한 결합을 만들면 구조 결함 |
| 후보 선택 개선 | 선택 후보 reliability가 개선돼도 전체 원인 recall/coverage가 악화하면 운영 개선 주장 보류 |
| 실시간 적용 가능 | 동일 하드웨어·120초 총 예산에서 실제 적용 가능한 후보 평가나 운영 조건을 악화하면 미채택 |
| 실제 해결 개선 | 물리적 해결 또는 경제 조건을 만족한 결과가 새 시드에서 개선되지 않으면 조치 개선 주장 기각 |
| 표본 충분성 | 공동 원인 양성이 없거나 신뢰구간이 지나치게 넓고 slope가 식별되지 않으면 not found/판정 보류 |

수치 허용 오차, 경제적 비열등성 여유, 어떤 쌍이 안전상 중요한지, 필요한 CI 폭은 프로젝트 소유자가 정할 판정 계약이다. 외부 자료에서 자동 채택 가능한 보편적 수치: not found. 위 표는 연구의 제안이지 현행 사양이 아니다.

## 8. 근거 등급, 조사 제한 및 비전이 영역

| 등급 | 판정 |
|---|---|
| 확립된 수학 | 엄격 적정 손실의 정의와 가중 BCE 최적값, 2×2 확률의 실현 가능 범위, 변환 평균의 제곱오차 분해, 공동 일관성 제약, 약한 보정 기울기의 정의 |
| 확립된 연구 결과의 범위 | CVPR 2024의 이미지 벤치마크 ACE 비교, INL 2023의 유형별 prior 비교, HVAC 2022의 복합 시나리오 에너지 영향, 임상 2023의 갱신 실험; 모두 원 연구 조건에 한정 |
| 최근 유력 후보 | AISTATS 2025의 copula 기반 canonical calibration, NeurIPS 2024의 조건부 무레이블 보정, KDD 2025 선택 후보 보정 |
| 통상적 검증 절차 | 시간 및 그룹 홀드아웃, 개별 보정 지표와 적정 점수, 별도 갱신/검증 분할 |
| 본 연구의 설계 제안 | C1과 C2의 주변값 고정 비교, 다중도 그룹, 2×2 물리 주입, H3 의존성 홀드아웃, 선택 후보 보정, 공동 실현 가능성 점검 |
| 논쟁/조건부 | copula나 BN이 실제 AMS에서 독립 보정보다 항상 우월한지, 원인 간 상관이 인과인지, 무레이블 업데이트가 현장 변화를 충분히 감지하는지 |
| not found | 실제 TAKT 다중 레이블 예측·정답 데이터와 독립 Brier/slope/reliability; 현장 공통 원인율; 모든 원인 유형이 포함된 공개 실측 반도체 시계열; 원인별 보정 허용 기준; 외부 데이터에서의 실제 본 연구 재학습/점수 |

위 등급의 원문: https://openaccess.thecvf.com/content/CVPR2024/papers/Cheng_Towards_Calibrated_Multi-label_Deep_Neural_Networks_CVPR_2024_paper.pdf ; https://nrcoe.inl.gov/publicdocs/CCF/INL-EXT-21-65527.pdf ; https://doi.org/10.3390/s22218180 ; https://doi.org/10.1186/s41512-023-00163-z ; https://proceedings.mlr.press/v258/panda25a.html ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/783c5986e1d6112cb4688d9b2105609a-Abstract-Conference.html ; https://doi.org/10.1145/3690624.3709333 ; https://doi.org/10.5194/ascmo-11-23-2025 .

조사상의 제한:

- 기존 F104의 전체 파일을 GitHub 플러그인으로 읽고, 출력 제한으로 일부 생략된 구간에 대해서는 전체 본문의 URL 목록을 재조회하여 신규 문헌 중심으로 조사했다.
- 공개 웹 검색에서 2021–2026년 연구를 우선하고, AI4I 2020은 예외적으로 공개 다중 레이블 스키마의 참고용으로 사용했다. 검색이 체계적 문헌고찰의 전수 조사 또는 메타분석을 뜻하지 않는다.
- CVPR PDF 표와 원문을 직접 확인했다. 기상 통계 공개 HTML 원문도 열었다. 일부 출판사 원문 열기, AISTATS PDF 다운로드, 원전 PDF 스크린샷, 기관 저장소 연결, UCI 데이터 다운로드는 접근 제한/캐시 문제로 실패했다. 그런 문헌은 공식 초록 및 검색에서 확인된 저자 본문 범위까지만 사용했고 세부 수치는 not found로 남겼다.
- 외부 자료 아카이브는 이번 조사에서 실제로 내려받아 전체 라벨을 검수하거나 모델을 학습하지 않았다. DAYPSCI의 실제 다중 원인 활성 행·라이선스는 검수 대기. 실제 데이터에서 본 보고서 방식의 Brier 및 slope는 not found.
- 합성 시험은 실제 계산했으며 고정 빈도를 사용했다. 통계적 불확실성·독립 무작위 재표집·현장 모델 재학습의 증거가 아니다. 합성 수치와 모델 파라미터는 연구자가 검증 논리를 명확히 보이도록 선택했다.
- C0의 현재 구현과 코드, 주입기 실제 모집단, 독립 run/seed 수, 운영 데이터와 조치 결과는 미확인이다. 보정 기준을 도입하는 선택과 비교 팔, 보정/평가 대상 정의는 제안이며 기존 AMS 승인 사양이 아니다.

## 9. 최종 — 이 시각이 우리 경우에 바꾸는 것 → 근거

| AMS 변경 권고 | 근거 원문 URL |
|---|---|
| 순위·불균형 학습 점수와 실제 확률을 분리; 적정 손실 기준선 추가 | https://openaccess.thecvf.com/content/CVPR2024/papers/Cheng_Towards_Calibrated_Multi-label_Deep_Neural_Networks_CVPR_2024_paper.pdf |
| 동일 주변확률을 가진 독립/결합 보정 팔을 비교; 공동 사건에 별도 Brier 및 reliability | https://proceedings.mlr.press/v258/panda25a.html ; https://doi.org/10.5194/ascmo-11-23-2025 |
| 상위 후보 또는 실제 선택 후보의 보정과 전체 원인 recall을 함께 기록 | https://doi.org/10.1145/3690624.3709333 |
| 시간/운전 상태별 절편 갱신부터 검증, 결합 변화와 센서 변화는 독립 시험 | https://doi.org/10.1186/s41512-023-00163-z ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/783c5986e1d6112cb4688d9b2105609a-Abstract-Conference.html |
| 공통 노출 그룹별 다중도 계수와 범용 prior 민감도 비교 | https://nrcoe.inl.gov/publicdocs/CCF/INL-EXT-21-65527.pdf |
| 정상/A/B/A+B 2×2 복합 주입 및 시간·지속·위치·강도 기록 | https://doi.org/10.3390/s22218180 |
| PLC 주입 정답과 관측 증상 분리, 외부 복합 홀드아웃 DAYPSCI 후보 추가 | https://doi.org/10.1016/j.dib.2026.113146 ; https://hdl.handle.net/10259/11686 |
| 확률 개선과 실제 120초 예산의 레버 선택·물리/경제 해결을 분리 평가 | https://doi.org/10.1145/3690624.3709333 ; https://pubmed.ncbi.nlm.nih.gov/36510134/ |
