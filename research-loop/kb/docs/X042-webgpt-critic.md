---
id: X042-webgpt-critic
question_id: X042
domain: semiconductor-processes
source: webgpt-critic
title: 플라즈마 챔버 시즈닝과 첫 장 효과
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #19 — 식각 레시피가 같아도 직전 챔버 이력에 따라 결과가 달라지는 현상을 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X042 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X042 비판적 연구 보고서 — 플라즈마 챔버 이력 모델은 어떤 경우 틀리는가?

- 조사일: 2026-11-28
- 범위: 전공정 식각의 챔버 이력, 첫 웨이퍼 효과, 세정/시즈닝/레시피 교체의 반증 사례. 기존 일반 조사에서 설명한 모델의 재소개가 아니라 적용 금지 조건과 독립 반증 계약에 초점을 맞춘다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X042/webgpt.md (master, 읽기 성공, blob SHA 1312f65cb483e0d2f5d146dd3da08920e67cbd56). 기존 보고서의 참고문헌 목록과 §4–6을 대조했다. 아래 신규 문헌을 우선 사용하고, 기존에 인용된 두 시드와 BOSCH 공개 데이터는 비교에 필요한 범위에 한해 사용한다.
- 가정: 특정 실제 식각기, 벽 재질, 센서 구성, 레시피와 제품 허용 공차는 미제공. 따라서 수치들은 실험별 조건으로만 사용하며 공장 전체의 기본값으로 만들지 않는다. 공통 엔진의 설비 상태 저장/복원 구조를 활용할 수 있다고 가정하되 실제 구현이나 실험 실행을 완료했다는 뜻은 아니다.
- 판정 용어: **[실험]** 원 연구에서 보고한 관측, **[계산]** 모형의 수치 결과, **[관행]** 특정 연구에서 보고한 현장 운용, **[해석/미확정]** 원인 설명 또는 외삽이 검증되지 않은 부분, **[제안/유도]** 우리 검증 계약과 수학적 귀결. **not found**는 이번 공개 검색으로 확보하지 못했다는 뜻이지 존재하지 않는다는 단정이 아니다.

## 0. 결론 — 기억 상태의 저장은 찬성하지만, 기억 효과를 강제로 부여하는 것은 반대

기존 일반 보고서는 설비에 귀속된 벽 상태의 보존을 권고했다. 이 결정을 철회할 이유는 없으나 다음 다섯 가지 주장은 기각하거나 유보해야 한다.

| 강한 주장 | 반대 증거 또는 제한 | 판정과 URL |
|---|---|---|
| 시즈닝은 항상 식각률을 높인다. | 동일 ST 시험 공정에서도 WT 전처리 열은 증가, NT 전처리 열은 감소하는 방향의 과도응답을 보였다. | [실험] Lee & Shen 2020, https://doi.org/10.1063/6.0000156 |
| 벽 상태의 변화가 크면 모든 출력도 크게 변한다. | poly-Si 식각에서 압력·화학에 따라 민감도가 크게 달라지고 clean→polymer 변화에 대해 Cl계 식각률이 거의 같은 비교가 보고되었다. | [실험] Xu 등 2002, https://doi.org/10.1116/1.1519865 |
| 가스 전환이면 항상 기체 이력을 추가해야 한다. | SiN ALE에서 1 s와 20 s 전환시간의 식각 깊이가 거의 같았다. 같은 연구의 벽막 전처리에는 효과가 있었다. | [실험·조건부 무효과] Hirata 등 2020, https://doi.org/10.1116/6.0000257 |
| 벽막은 반응종을 흡수하는 손실항이다. | Ar 단계에서 CF₂가 벽에서 공급되는 것으로 해석된 SiN ALE 사례 및 높은 RF에서 자기제한적 식각창이 깨지는 SiO₂ 사례가 있다. | [실험+해석] https://doi.org/10.1116/6.0000257 ; https://doi.org/10.3390/s22166029 |
| clean→steady에 잘 맞은 모델은 다음 레시피도 맞는다. | 실제 생산 데이터에서 PM 이후 변수 관계가 달라지고 전체 기간의 고정 회귀보다 최근 창 모델이 유리한 사례. 시계열 예측과 삽입형 테스트가 다르다. | [실험적 모델 평가] Lynn 등 2012, https://doi.org/10.1109/TSM.2011.2176759 |

**따라서 추천 상태는 '벽 이력 저장 구조는 채택 후보, 화학별 출력 결합은 기본 미검증, 공차 내 무효과 허용, 독립 시퀀스의 구조 기각 가능'이다.** 반례가 존재한다고 해서 모든 공정에서 단일 피복 모델이 실패한다는 뜻은 아니다. 반대로 상태를 추가했다는 이유만으로 실제 장비에서 정량 정확도를 검증했다고 해서는 안 된다.

## 1. 시드 문헌 다시 읽기: 애초에 보편성을 주장할 수 없는 이유

### 1.1 Agarwal & Kushner (2008)

Ankur Agarwal, Mark J. Kushner, *Seasoning of plasma etching reactors: Ion energy distributions to walls and real-time and run-to-run control strategies*, Journal of Vacuum Science & Technology A 26(3), 498–512 (2008). DOI https://doi.org/10.1116/1.2909966 ; 저자 공개 원문 https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf .

[계산] 저자 연구실 PDF의 본문을 다시 확인했다. 이 논문의 제한 피복 및 지속적인 증착에 관한 서로 다른 계산은 드리프트 부호가 달라질 수 있음을 보여 주는 구조 반례다. 계산의 반응 확률을 독립 측정치로 간주하면 안 된다. 이 논문은 특정 Ar/Cl₂ 계열 모델이며 다른 화학이나 장비에 대한 전이 검증이 아니다. Fig. 6, 10을 비교 대상으로 사용하되 실험 정답지로 사용하지 않는다. 웹 PDF 화면 확인은 timeout으로 실패했으므로 그래프의 축 수치를 새로 읽어 넣지 않았다.

### 1.2 Ramos 등 (2007)

R. Ramos, G. Cunge, O. Joubert, N. Sadeghi, M. Mori, L. Vallier, *Plasma/reactor walls interactions in advanced gate etching processes*, Thin Solid Films 515(12), 4846–4852 (2007). https://doi.org/10.1016/j.tsf.2006.10.025 ; https://www.sciencedirect.com/science/article/abs/pii/S0040609006011965 .

[실험] 출판사 검색 색인의 초록·서론·결론·실험 일부에서, 불소계 WAC(wafer-less auto clean)가 오히려 AlFₓ 잔류와 입자 문제를 만든다는 결과를 확인했다. 탄소계 보호막이라는 대안은 해당 장비의 전략이지 모든 탄소막이 무해하다는 결론이 아니다. [관행] 불소계 WAC는 문헌에서 일반적 방식으로 보고되지만, 일반적이라는 이유가 효과 보장의 증거가 되지 않는다. 출판사 직접 페이지는 403이어서 본문 전체 및 개별 수치의 추가 추출은 not found.

두 시드에 대한 추가 비판: 첫 연구의 모델 선택 문제와 두 번째 연구의 세정 잔류 문제는 각각 다른 장비/연구의 결과다. 같은 검증 세트로 묶어서 하나의 계수 집합을 피팅할 근거는 not found.

## 2. 신규 반례: 같은 기억의 정의로 설명되지 않는 실험

### 2.1 반례 A — 폴리머가 쌓일수록 좋다는 설명의 실패, 낮은 민감도와 화학별 부호

Songlin Xu, Thorsten Lill, Shashank Deshmukh, Olivier Joubert (2002), *Effect of surface polymerization on plasma and process stability in polycrystalline-silicon etching*, JVST A 20(6), 2123–2130. https://doi.org/10.1116/1.1519865 ; 저자 제공 전문 https://www.researchgate.net/publication/249508652_Effect_of_surface_polymerization_on_plasma_and_process_stability_in_polycrystalline-silicon_etching .

[실험] 산화막 피복, clean, 유기 폴리머 피복을 비교한 결과, 산화막 피복의 조건보다 유기 폴리머의 조건에서 할로겐 라디칼 및 식각 성능이 저하될 수 있다. Fig. 11–12의 압력 비교가 중요하다.

| 화학/조건 | 결과 | 적용 제한 |
|---|---|---|
| Cl₂/O₂: 95/5 sccm, 소스 400 W, bias power 30 W | 산화막 피복에서 압력 4→50 mTorr일 때 poly-Si 식각률 1900→5000 Å/min(190→500 nm/min); 벽 조건에 따른 변화 크기는 약 5%→65% | 특정 전력·유량·피복의 압력 비교; 수치 범위를 다른 레시피 prior로 복사 금지 |
| HBr/O₂: 150/3 sccm, 소스 1000 W, bias 100 W | 압력 4–50 mTorr에서 보고된 식각률 감소 범위 약 2–35% | Cl계와 전력/유량도 달라 순수 화학 효과만의 비교는 아님 |
| clean vs polymer-coated, Cl₂ 기반 | poly-Si 식각률이 거의 동일한 비교가 관측됨 | 등가성 검정을 통한 정확한 0 효과는 입증되지 않음 |

표의 원 출처: 위 논문의 §III 및 Fig. 11–12, https://doi.org/10.1116/1.1519865 . %는 논문이 보고한 벽 조건 변화에 따른 상대 차이이며, 모든 조건을 하나의 공통 표준 분모로 재계산한 수치가 아니다. 원시 측정값·오차막대의 전체 수치·독립 반복 횟수 및 등가성 검정 자료: not found.

[해석] 표면 피복의 변화가 있어도 식각 자체가 해당 라디칼 변화에 약하게 반응하는 영역에서는 상태를 추가한다고 출력 예측이 개선된다는 보장이 없다. 논문 저자들이 제시한 중성종과 식각률의 민감도 차이는 아래 §3의 모델로 검증한다. O₂ 기반 BARC 식각에서는 벽 폴리머 소비에 의해 후속 poly-Si의 시작 CD가 달라질 수 있다는 점도 중요하다. 따라서 현재 공정의 시작 CD를 입력에서 누락하면 벽 효과로 잘못 귀속될 수 있다(동 논문 Fig. 13–14).

### 2.2 반례 B — 동일 시험 레시피에서 전처리의 종류에 따라 증가/감소가 역전되는 실제 BOSCH 혼류

Chan-Yun Lee, Andy Shen (2020), *Residual polymer effect on shallow trench Bosch process stability*, AIP Advances 10, 075311. https://doi.org/10.1063/6.0000156 ; 전문 미러 https://www.academia.edu/126135833/Residual_polymer_effect_on_shallow_trench_Bosch_process_stability .

이 문헌은 기존 보고서에서 사용하지 않은, 우리 연구 질문에 가장 직접적으로 가까운 혼류 시퀀스 실험이다. [실험] 동일 ST(shallow trench) 시험 레시피를 동일 종류의 시험 웨이퍼에 적용하되, 사이의 생산형 웨이퍼를 WT(wide trench) 또는 NT(narrow trench)로 바꾸어 처리했다.

| 항목 | 원 논문 §II, Fig. 1–2의 조건 |
|---|---|
| 장비 | SPTS DSi Rapier, c2L, 두 소스 |
| 공통 ST 시험 슬롯 | 2, 5, 9, 14, 20, 25 |
| 배경 처리 | WT 또는 NT 레시피, 장비의 SF₆/O₂ 자동 WAC 포함 |
| WT/NT 노출 레지스트 면적 분율 | 전체 웨이퍼 면적의 약 15% / 약 5%; 두 레시피의 식각 단계 가스 유량도 조금 다름 |
| ST 목표 | 깊이 7.4 µm, SEM 측정 |
| WT 팔 | 시험 깊이가 증가하고 14번 슬롯(네 번째 시험 웨이퍼)에서 안정화 |
| NT 팔 | 시험 깊이가 감소하고 20번 슬롯(다섯 번째 시험 웨이퍼)까지 안정화되지 않음 |

출처: https://doi.org/10.1063/6.0000156 ; https://www.academia.edu/126135833/Residual_polymer_effect_on_shallow_trench_Bosch_process_stability . 슬롯 수는 전체 시퀀스의 위치, 시험 웨이퍼 수는 ST만을 센 수다. 이를 혼동하면 잘못된 시정수를 얻게 된다.

[해석/미확정] 저자는 불소 포함 잔류 폴리머 공급과 불소 소비 경로의 경쟁을 원인으로 해석했다. 두 종류의 배경 웨이퍼는 패턴과 일부 유량이 함께 달라져, 이 실험만으로 각각의 인과 효과를 분리할 수 없다. 독립 벽 두께/피복 계수, 반복 시퀀스 원자료와 오차 공분산: not found. 논문의 경험식은 정성적 추세식으로 소개된 것이므로 측정된 절대 물성으로 등록하지 않는다.

[실험] Table I에는 세정 및 전처리 최적화 후의 시험 깊이 10개가 직접 게재되어 있다. 아래 수치는 논문 표에 있는 깊이만 옮긴 것으로 slot별 전환 원자료가 아니다.

| 시험 번호 | 깊이 (µm) | 시험 번호 | 깊이 (µm) |
|---|---:|---|---:|
| 1 | 7.569 | 6 | 7.734 |
| 2 | 7.542 | 7 | 7.643 |
| 3 | 7.599 | 8 | 7.544 |
| 4 | 7.689 | 9 | 7.532 |
| 5 | 7.690 | 10 | 7.503 |

논문 평균 7.6045 µm, 표준편차 0.0676 µm, 상대 표준편차 0.89%. 분모는 평균 깊이, 표본수는 10. 출처: Table I, https://doi.org/10.1063/6.0000156 . 이는 정상화 후 산포에 관한 보조 표이지 첫 웨이퍼 예측 RMSE도, 순차 전환 시험 성적도 아니다. 연구의 data availability 문구는 저자에게 합리적 요청 시 제공 가능하다는 방식이다. 즉 공개 다운로드 가능한 전체 전환 CSV나 코드: not found.

**우리 쪽 반증:** 현재 레시피와 ST 입력을 동일하게 주고 WT 및 NT 사건 목록만 달리 공급한다. 모든 슬롯에 동일한 단조 증가/감소를 강제하는 구현은 두 팔을 동시에 만족시키지 못한다. 단, 서로 다른 초기값과 같은 정상값을 허용하는 1차 모델도 서로 반대 방향을 표현할 수 있으므로 이 결과만으로 단일 상태의 차원이 반드시 부족하다고 단정해서는 안 된다. 이 구별이 중요하다.

### 2.3 반례 C — 기체 퍼지 시간이 무효과인 조건, 벽과 웨이퍼 표면의 독립적 기억

Akiko Hirata, Masanaga Fukasawa, Katsuhisa Kugimiya, Kojiro Nagaoka, Kazuhiro Karahashi, Satoshi Hamaguchi, Hayato Iwamoto (2020), *Mechanism of SiN etching rate fluctuation in atomic layer etching*, JVST A 38(6), 062601. https://doi.org/10.1116/6.0000257 ; 공개 원문 https://ir.library.osaka-u.ac.jp/repo/ouka/all/78454/JVacSciTechnolA_38_06_062601.pdf .

본문 및 Fig. 5, 9, 10 페이지 이미지를 확인했다.

| 실험 대비 | 조건 | 관측과 제한 |
|---|---|---|
| 기체 전환 시간 | Ar desorption 전 전환시간 1 s vs 20 s; 논문 기체 체류시간 63 ms | 식각 깊이 차이가 거의 없음(Fig. 11–12). 체류시간과 비교해 충분한 전환으로 해석. 형식적 등가성 CI not found. |
| 벽 피복 | O₂ plasma clean 300 s 뒤 C₄F₈/Ar 0/90/180 s, 이후 동일 SiN ALE 5 cycle | 벽 피복이 있을 때 가장자리 식각 깊이 증가(Fig. 9–10). CF₂ 방출의 기여로 해석. |
| 웨이퍼 자체 표면 | CH₃F/Ar adsorption 후 Ar desorption | C-rich 막 잔류 및 누적이 식각 정지를 유발. Fig. 5–6에서 표면 결합 조성의 변화, 초기와 후속 cycle의 차이가 관측됨. |

출처: https://doi.org/10.1116/6.0000257 . 두 번째 실험에서 Fig. 10의 공간적 변화는 실제 스크린샷에서 확인했지만 정밀 수치 디지타이징은 하지 않았다. CF₂ 발광(262.5 nm)은 본문에서 보고했으나 그 스펙트럼 자체는 제시하지 않았다고 명시한다. 기체 체류시간의 산출 원자료와 벽 방출 플럭스의 절대 계수: not found.

[해석] 가스가 남는 현상, 벽에서 다시 공급되는 현상, 웨이퍼 표면에 C-rich 막이 남는 현상을 모두 같은 하나의 이력으로 해석하면 틀릴 수 있다. 특히 이 실험의 ALE cycle은 웨이퍼 간 시퀀스가 아니다. 웨이퍼 교체와 내부 cycle 초기화를 구별해야 한다.

[반대 결론이 성립하는 범위] 충분히 빠른 기체 교환을 확보하고 벽/웨이퍼 표면을 별도 상태로 관리한다면 기상 잔류의 느린 상태는 삭제해도 될 수 있다. 이것은 저압 플라즈마 전체에 해당하는 보편 정리가 아니라, 위 조건에서 관측된 제한적 무효과에 근거한 축약 후보이다.

### 2.4 반례 D — '자기제한적' 식각 창이 깨지고 벽이 공급원이 되는 경우

Youngseok Lee, Sijun Kim, Jangjae Lee, Chulhee Cho, Inho Seong, Shinjae You (2022), *Low-Temperature Plasma Diagnostics to Investigate the Process Window Shift in Plasma Etching of SiO₂*, Sensors 22(16), 6029. https://doi.org/10.3390/s22166029 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9413963/ ; https://pubmed.ncbi.nlm.nih.gov/36015787/ .

[실험] RF power를 바꾼 비교에서 100 W에서는 제거 단계의 막 두께가 포화되지만 300 W에서는 계속 감소하는 동작을 보고했다. [해석] 저자들은 증가된 이온 에너지 플럭스와 감소된 FC 라디칼 플럭스 및 벽 FC 막 스퍼터에 의한 추가 공급으로 설명했다. 즉 단순 'feed gas off ⇒ 식각종 0 ⇒ 제거 종료' 규칙을 배제해야 한다. RF 수치는 해당 실험의 비교점일 뿐 100/300 W를 다른 챔버의 안전 또는 실패 경계로 정하지 않는다. 원문 식 (1) 및 Fig. 2와 관련 본문은 공개 색인으로 확인했으나 직접 PMC 열기는 CAPTCHA, MDPI 열기는 429로 실패했다. 전체 원자료/독립 방출 플럭스 계수: not found.

[제안] ALE의 질량 수지에서 벽의 저장량과 웨이퍼 막을 별도 추적하고, RF/bias에 따라 wall emission 항을 평가할 수 있도록 한다. 수치적으로 두께가 포화한다고 강제하는 clamp가 있으면 이 논문의 고전력 조건을 표현하지 못할 가능성이 높다. 실제 이 모델의 100/300 W 시험은 미실행이다.

### 2.5 반례 E — 폴리머가 아닌 금속 잔류가 지배하는 공정

Takehisa Iwakoshi, Tetsuo Ono, Takayuki Aoyama, Yasuo Nara, Yuzuru Ohji (2009), *Evolution of metal-compound residues on the walls of plasma etching reactor and their effect on critical dimensions of high-k/metal gate*, JVST A 27(3), 537–542. https://doi.org/10.1116/1.3117247 ; https://research.tcu.ac.jp/en/publications/evolution-of-metal-compound-residues-on-the-walls-of-plasma-etchi/ ; 저자 공개 초록·그림 캡션 https://www.researchgate.net/publication/249509693_Evolution_of_metal-compound_residues_on_the_walls_of_plasma_etching_reactor_and_their_effect_on_critical_dimensions_of_high-kmetal_gate .

[실험+회귀] W/Ti/Ta/Hf를 비교하고 Ti/Ta의 잔류량 변화가 CD 변동을 주도한다는 결과를 보고했다. 저자의 다변량 선형 근사는 3σ=±0.86 nm의 정밀도를 보고한다. 이는 CD 회귀의 정밀도 표시이며 새로운 레시피로 외삽한 검증 RMSE가 아니다. 벽 잔류량은 직접 전면 측정이 아니라 Ar 스퍼터로 떨어져 나와 Si 웨이퍼에 도달한 양에 비례한다고 가정하였다. 캡션에 일정 증착과 잔류량 비례 제거의 차분 기작이 나타나지만 전문과 계수·원자료는 not found.

[반증] 폴리머 coverage와 온도만 기록하면 이 공정의 후보 원인을 모델에서 삭제할 수 있다. 그러나 금속마다 상태를 무조건 추가하는 것도 오류다. 실제 소재 흐름과 계측으로 식별되는 종만 도입하며, Ar probe의 수집 효율 및 측정 중 벽 변화가 독립적으로 보정되기 전에는 절대 벽 재고량이라고 부르지 않는다.

### 2.6 반례 F — 세정 직후의 광학 신호 및 전기적 변화와 센서 추가의 한계

Shane A. Lynn, John Ringwood, Niall MacGearailt (2012), *Global and Local Virtual Metrology Models for a Plasma Etch Process*, IEEE Transactions on Semiconductor Manufacturing 25(1), 94–103. https://doi.org/10.1109/TSM.2011.2176759 ; 공개 전문 https://mural.maynoothuniversity.ie/id/eprint/3560/1/JR_Global.pdf .
Shane Lynn (2011), *Virtual Metrology for Plasma Etch Processes*, Maynooth 학위논문, https://mural.maynoothuniversity.ie/id/eprint/2657/1/Thesis_Final_ShaneLynn.pdf .

[실험/모델 평가] 첫 논문은 실제 산업 데이터에서 PM 경계 전후의 전역 및 국소 예측 성능을 비교했다. Table I의 계측률은 A 529/12,133≈4.4%, B 793/18,513≈4.3%이다. PIM 오류가 있는 기록은 A에서 제외됐다. 따라서 데이터의 전체 웨이퍼 수가 실제 식각 정답 수는 아니다.

Table II–III의 EP(equipment parameters) 입력, GPR 결과를 비교하면 시간순 분할 MAPE 1.29%, 논문 정의의 R² 0.28; interleaved 분할 MAPE 1.16%, R² 0.68이다. 원문에서 R²는 상관계수 제곱으로 정의했고, 분할마다 출력 범위가 달라 R²를 직접 비교해서는 안 된다고 지적했다. 논문은 PIM 추가가 이 데이터의 전역 모델 정확도를 크게 높이지 못한 결과도 보고한다. 출처: https://mural.maynoothuniversity.ie/id/eprint/3560/1/JR_Global.pdf (Table II–III 스크린샷 확인).

[실험] 학위논문 Fig. 6.2에는 PM 주기에 따른 광학창 투과 변화로 monochromator 출력이 톱니 모양으로 감소하는 사례가 있다. 출처: https://mural.maynoothuniversity.ie/id/eprint/2657/1/Thesis_Final_ShaneLynn.pdf . 해당 PDF는 색인 텍스트 및 그림 설명 확인에 한정했다. 절대 광학 이득의 독립 교정 원자료: not found.

[해석] 정비 전후의 광학 파형이 달라졌다고 곧바로 벽의 라디칼 반응계수가 달라졌다고 판정할 수 없다. 추가 센서도 실제 생산 예측 성능을 높이지 않는다면 불필요할 수 있다. 이 논문의 VM(가상 계측)은 공정 도중/후의 신호를 활용하는 문제이며, 로트 투입 전의 순수 사전 예측과 동일한 과제가 아니다. 따라서 숫자를 X042의 사전 예측 성적이라고 옮기지 않는다.

### 2.7 반례 G — 정상 세정과 준비 작업을 했는데도 안정화되지 않는 경우

Riina Ulkuniemi (2020), *Uniformity and Repeatability of Wafer Level ICP-RIE Etching for Semiconductor Lasers*, Tampere University 석사학위논문, https://trepo.tuni.fi/bitstream/handle/10024/120884/UlkuniemiRiina.pdf?isAllowed=y&sequence=2 .

[실험·낮은 증거 수준] AlInP 계열 웨이퍼의 ICP-RIE에서 baseline 연속 웨이퍼 1–3의 식각률 감소를 보고했고, 사전 cleaning 및 conditioning을 했는데도 일정 식각률이 되지 않았다고 논의했다(§6.2, Fig. 5.7). 저자는 열·화학 복합 효과를 제시하지만 원인 분리와 장비 간 재현은 입증되지 않았다. 석사 논문의 소규모 사례이므로 독립 재현 실패 연구라고 과장하지 않는다. 본문은 읽었고 페이지 스크린샷은 cache miss. 기계 판독 원자료 및 전체 계수: not found.

## 3. 실패하는 식을 수학적으로 반증하기

이 절의 식은 **[제안/유도]**이며 인용 문헌과 동일한 방정식이라고 주장하지 않는다. 각 식의 물리적 동기는 위 실험에 있다. 기존 보고서의 기본 피복식을 다시 설명하는 대신 기각 조건을 구성한다.

### 3.1 단일 이완이 가정하는 것: 정상값·단조성·하나의 속도

일정 입력 r 하에서

$$
\dot x=-\lambda_r(x-x_r^*),\qquad
y=y_r^*+c_r(x-x_r^*),\qquad \lambda_r>0.
$$

x는 무차원 벽 유효 상태, x*는 정상값, λ는 s⁻¹, c와 y는 동일 출력 단위(식각률이라면 nm/s). 그러면

$$
y(t)-y_r^*=c_r(x_0-x_r^*)e^{-\lambda_rt}.
$$

**[수학적 귀결]** 상수 c·λ·입력에서 이 모형의 편차 부호는 바뀌지 않으며, 정확한 정상값을 알고 있을 때 log|y−y*|가 시간에 선형이다. 초기값이 정상값 위/아래이면 방향은 반대로 나올 수 있다. 따라서 Lee–Shen의 두 팔에서 증가/감소 방향이 다르다는 사실만으로 단일 지수식을 기각하지 않는다. 반면 동일 입력에서 여러 독립 과도응답이 동일 기울기를 공유하지 않거나 정상값을 넘는 overshoot/부호 역전이 계측 불확도를 넘어서 반복되면 이 선형 1차 모형은 기각 가능하다. 동기: https://doi.org/10.1063/6.0000156 .

샘플 간격 Δt가 일정한 경우

$$
q_n=\frac{y_{n+1}-y^*}{y_n-y^*}=e^{-\lambda_r\Delta t}
$$

는 0<q_n<1인 동일한 값이어야 한다. q는 무차원이며 분모가 계측 오차보다 작으면 계산하지 않는다. 실제 시퀀스에서 이 조건의 위반을 직접 수치 검증한 결과: not found. 혼류 ST 슬롯 간에는 여러 다른 사건이 있으므로 이 식의 일정 입력 조건을 만족하지 않는다. 실제 ST 데이터에 단순 직선 log-fit을 강제하지 않는다.

### 3.2 벽이 손실원에서 공급원으로 바뀌면 부호는 바뀐다

동일 활성종 s에 대한 단순한 균일 혼합 준정상 근사:

$$
V\dot n_s=G_s+A_wJ_s^{\mathrm{rel}}-
 (Q+A_w k_{s,w}+A_p k_{s,p})n_s .
$$

$$
n_s^*=\frac{G_s+A_wJ_s^{\mathrm{rel}}}{Q+A_w k_{s,w}+A_p k_{s,p}} .
$$

| 기호 | 정의 | 단위 |
|---|---|---|
| V | 기상 유효 체적 | m³ |
| n_s | 활성종 밀도 | particles/m³ |
| G_s | 기상 생성 | particles/s |
| A_w, A_p | 유효 벽/웨이퍼 면적 | m² |
| J_s^rel | 벽에서 기상으로 나오는 활성종 플럭스 | particles/(m² s) |
| Q | 해당 조건의 실제 유효 배기 체적 유량 | m³/s |
| k_s,w, k_s,p | 벽/웨이퍼 유효 제거 속도계수 | m/s |

Q를 sccm 설정값과 동일시하지 않는다. k는 sticking probability(무차원) 자체가 아니다. 균일한 열적 입사 및 표면반응 지배를 가정할 때 k≈γ v̄/4라는 근사를 사용할 수 있으나 기하/확산/플라즈마 공간 분포가 바뀌면 별도 검증한다.

x를 벽 상태라고 하면 분자 M=G+A_w J^rel, 분모 D=Q+A_w k_w+A_p k_p에 대하여

$$
\frac{\partial n_s^*}{\partial x}
=\frac{M'D-MD'}{D^2}.
$$

M'과 D'는 x에 대한 편미분이다. 손실이 줄어도 공급이 줄면 밀도가 감소할 수 있고, 손실이 늘어도 공급 증가가 크면 밀도가 상승할 수 있다. 식의 부호는 강제하지 않는다. **동기:** 실제 벽의 CF₂ 공급 https://doi.org/10.1116/6.0000257 ; 폴리머/불소 소비 경쟁 https://doi.org/10.1063/6.0000156 ; RF 창 실패 https://doi.org/10.3390/s22166029 .

분자/분모에 독립적으로 측정된 절대 플럭스와 손실계수 쌍: not found. 따라서 위 식은 구조 시험용 후보이며 직접 물성 테이블이 아니다.

### 3.3 라디칼 민감도가 0에 가까우면 기억 상태가 있어도 식각률 출력은 거의 무기억

[유도/제안] 두 제한 속도를 직렬 병목으로 근사하는 하나의 후보:

$$
R_{\rm chem}=K_c n_s,\quad
R_{\rm ion}=K_i\Gamma_i,\quad
R=\frac{R_{\rm chem}R_{\rm ion}}{R_{\rm chem}+R_{\rm ion}} .
$$

R_chem, R_ion, R은 nm/s, n_s는 particles/m³, Γ_i는 ions/(m² s); K_c는 nm·m³/(particle·s), K_i는 nm·m²/ion. 두 속도는 양수라고 가정한다. 이는 실제 이온-중성 시너지의 보편 지배식이 아니라 **반증용 단순 예시**다.

$$
S_n=\frac{\partial\ln R}{\partial\ln n_s}
=\frac{R_{\rm ion}}{R_{\rm chem}+R_{\rm ion}}.
$$

S_n은 무차원. R_chem≫R_ion이면 S_n≈0이므로 n_s에 대한 벽 기억이 있어도 R 변화는 작다. R_chem≪R_ion이면 S_n≈1이다. Xu 등의 화학/압력별 민감도 차이가 이런 분리의 필요성을 뒷받침한다(https://doi.org/10.1116/1.1519865). 이 후보식의 독립 K_c, K_i 및 보편 임계비: not found. 우리 엔진이 이 식을 채택할지는 별도 정량 검증 사항이다.

### 3.4 gas residence와 wall memory를 구분하는 최소 무효과 검사

[유도] 잘 섞인 단일 기체의 유입 중단 후 제거만 있는 경우,

$$
\tau_g=V/Q,\qquad n(t)/n(0)=e^{-t/\tau_g}.
$$

τ_g와 t는 s, n 비는 무차원. Hirata 등의 63 ms를 이 이상화 식에 넣으면 1 s에서 exp(−1/0.063)≈1.3×10⁻⁷로 계산된다. 이것은 해당 실험의 측정된 잔류율이 아니라 잘 섞인 가정의 산술 예시다. 국소 dead volume·흡착·벽 재방출이 있으면 이 계산은 실패한다. 출처: 실험 체류시간 https://doi.org/10.1116/6.0000257 .

**엔진 판정:** gas off 시 무조건 장기간 이력 유지도, 무조건 즉시 0 처리도 금지한다. 가스 교체가 충분히 빠르고 관련 잔류효과가 공차 내에 있으면 기체 상태를 준정상으로 제거할 수 있다. 반면 벽 공급 및 표면 재고는 별도의 보존식에 남긴다.

### 3.5 피복률 포화, 두께, 조성, 센서 이득은 서로 같지 않다

[제안] 피복률 θ, 면적당 저장량 N_k [particles/m²] 및 막의 표면 반응성을 분리한다. 단일 θ가 동일한 두 상태를 구성한다.

$$
\theta^{(1)}=\theta^{(2)}=1,\quad
N_F^{(1)}\ne N_F^{(2)}.
$$

$$
\dot N_F=J_F^{+}-J_F^{-},\quad
J_F^{\rm rel}=\eta_F J_F^{-}.
$$

J는 particles/(m² s), η_F는 화학양론이 일대일일 때 0–1인 무차원 방출 분율(그 외는 정의된 수율). F 원자 재고를 사용하면 기체 CF₂/CFₓ의 원자수로 수지를 맞춰야 한다. N=0에서는 재고로부터의 제거/공급이 제한된다. 동일 θ여도 서로 다른 N 및 결합 조성이 다른 출력을 만들 수 있다. 동기: https://doi.org/10.1116/6.0000257 ; https://doi.org/10.1116/1.3117247 ; https://doi.org/10.1063/6.0000156 .

[제안] 광학 관측은

$$
I_{\ell,\rm obs}(t)=g_\ell(t)\,I_{\ell,\rm true}(t)+b_\ell(t)+\epsilon_\ell(t)
$$

로 둔다. g는 무차원 광학 이득, b와 ε는 검출기 counts/s와 같은 신호 단위. PM이 g를 변경할 수 있다. 독립 광학 교정 없이 I만으로 g와 I_true를 분리하는 것은 불가능하다. 동기: https://mural.maynoothuniversity.ie/id/eprint/2657/1/Thesis_Final_ShaneLynn.pdf . 광학 이득을 실제 벽 화학 상태의 절대값으로 등록하면 안 된다.

## 4. 독립 계수의 실패: 관측, 피팅 및 이식성의 경계

### 4.1 계수의 증거 등급을 낮춰야 하는 사례

Nobuyuki Kuboi, Masanaga Fukasawa, Atsushi Kawashima, Keiji Oshima, Kazuhito Nagahata(저자 표기는 K. Nagahata), Tetsuya Tatsumi (2010), *Analysis of Plasma Wall Reactions Using Virtual Optical Emission Spectrometry Signal during Dielectric Etching*, Japanese Journal of Applied Physics 49, 08JD01. https://doi.org/10.1143/JJAP.49.08JD01 ; https://www.researchgate.net/publication/239055676_Analysis_of_Plasma_Wall_Reactions_Using_Virtual_Optical_Emission_Spectrometry_Signal_during_Dielectric_Etching .
Nobuyuki Kuboi, Masanaga Fukasawa, Tetsuya Tatsumi (2011), *Virtual OES of Hydrogen Emission and its Application to Process Control*, PLACON2011, S-O2-3, https://www.jspf.or.jp/PLASMA2011/PLACON2011/pdf/S-O2-3.pdf .

[모델 역추정] Si/SiO₂/C–F 폴리머 표면의 H radical 유효 손실 확률이 각각 0.5/0.06/0.1이라고 보고했다. 이는 virtual OES 계산과 관측을 맞춰 추정한 값이며 독립 표면 실험에서 직접 측정한 sticking probability와 같지 않다. 이 값들의 원 논문 전체 불확도 및 이식 가능한 범위는 not found. 2010 논문 초록과 2011 학회 색인의 실험 설명을 확인했다. PDF 그림의 정밀 수치를 사용하지 않았다.

| 계수 후보 | 숫자/근거 | 라이브러리의 올바른 표시 |
|---|---|---|
| H loss on Si / SiO₂ / C–F | 0.5 / 0.06 / 0.1, 무차원, virtual OES 역추정 | fitted/effective; 직접 측정으로 표시 금지. https://doi.org/10.1143/JJAP.49.08JD01 |
| Ti/Ta 잔류 CD 계수 | CD 선형 관계는 보고됨, 개별 계수 수치 not found | Ar sputter proxy 기반, calibration needed. https://doi.org/10.1116/1.3117247 |
| 벽 CF₂ 방출률·수율 | 발광 증가 및 식각 영향은 보고, 절대 계수 not found | observed trend, coefficient unknown. https://doi.org/10.1116/6.0000257 |
| BOSCH 동적 폴리머 항 | 경험식에서 경쟁 방향을 설명, 독립 수지 계수 not found | conceptual; https://doi.org/10.1063/6.0000156 |
| 온도/공간 영역별 전이 계수의 챔버 간 외부검증 | not found | out-of-domain, 장비별 다시 식별 |

기존 보고서의 Cl 재결합 값과 신규 H loss 확률은 서로 다른 종·정의·측정방법이다. 하나의 통합 확률 범위를 만드는 것은 금지한다. 표면 피복 전이율 s⁻¹과 라디칼 손실 확률 1을 혼용하지 않는다.

### 4.2 정비는 상태뿐 아니라 모델 파라미터 자체를 바꿀 수 있다

Shane Lynn, Niall MacGearailt, John Ringwood (2012), *Real-time virtual metrology and control for plasma etch*, Journal of Process Control, https://www.sciencedirect.com/science/article/pii/S0959152412000157 ; 동일 연구팀의 실험 논문 *Real-time Virtual Metrology and Control of Plasma Electron Density in an Industrial Plasma Etch Chamber*, IFAC World Congress (2011), https://mural.maynoothuniversity.ie/id/eprint/3554/ .

[실험/해석] PM으로 교체된 부품의 거시 형상이 같더라도 전기 접촉/ground path 특성이 달라질 수 있다는 문제를 다루고, 전기 경로의 교란을 제어 대상으로 삼았다. 즉 모든 PM 이후 현상을 피복률 x의 reset으로만 모델링하는 것은 경쟁 설명을 삭제한다.

[제안] p_chamber(형상/라이너/전기경로/센서 교정 버전)와 x_dynamic(가역적 이력)를 별도 소유권으로 둔다. 부품 교체 후에는 x만 초기화할지 p까지 재보정할지 판정하는 branch를 둔다. 같은 장비에서 PM 전후의 모델 계수 이식이 항상 성공한다는 자료는 not found. 화학·열 효과와 전기적 효과를 각각 다루는 신규 논문의 서로 다른 결과를 결합할 때에는 동일 원인이라고 가정하지 않는다.

### 4.3 동일한 clean이라는 명칭이 같음을 보장하지 않는다

G. Cunge, B. Pelissier, O. Joubert, R. Ramos, C. Maurice (2005), *New chamber walls conditioning and cleaning strategies to improve the stability of plasma processes*, Plasma Sources Science and Technology 14(3), 599–609. https://doi.org/10.1088/0963-0252/14/3/025 ; 저자 공개 전문 https://www.researchgate.net/publication/230942116_New_chamber_walls_conditioning_and_cleaning_strategies_to_improve_the_stability_of_plasma_processes .

[실험] Al₂O₃, Y₂O₃ 및 유기 표면을 대상으로 동일/유사 노출의 XPS 결과를 비교한다. Fig. 2–4에 SF₆/O₂ 80 s 및 15×80 s의 누적 노출 비교가 포함되어 있다. 재질과 누적 노출이 다른데 'clean'이라는 하나의 범주를 공유하면 표면 조성의 차이를 잃게 된다. [미확정] 논문의 보호막 방식은 Ramos 등(2007)과 동일 계열 연구팀이므로 독립 재현으로 세지 않는다. 다른 장비에서 동일 성능을 입증한 완전한 반복 연구 및 XPS 원시 스펙트럼 CSV는 not found.

## 5. 다음 로트 전 관측과 인과 오인 방지

다음 표는 엔진과 데이터 계약에 대한 [제안]이다. 각 항목의 필요성에 해당하는 실험 URL을 기재한다.

| 사전에 관측할 것 | 무엇과 혼동하면 안 되는가 | 제약/근거 |
|---|---|---|
| 실제 이벤트 시간, PM·부품·clean 종류·전력/가스 단계, dummy 종류 | 단순 wafer slot 및 lot ID | 혼류와 WAC 경쟁 https://doi.org/10.1063/6.0000156 |
| 이전 웨이퍼의 노출 레지스트 면적/막 재질, 현재 입력 CD 및 패턴 | 직전 레시피 ID만 사용 | WT/NT 차이 https://doi.org/10.1063/6.0000156 ; BARC 후속 CD https://doi.org/10.1116/1.1519865 |
| 이전 진단의 RF/impedance와 현재 교정 상태 | 피복률만의 변화 | https://mural.maynoothuniversity.ie/id/eprint/3554/ |
| 창 투과 기준/센서 유지보수 정보 | OES 세기=절대 라디칼 밀도 | https://mural.maynoothuniversity.ie/id/eprint/2657/1/Thesis_Final_ShaneLynn.pdf |
| 금속 포함 제품/부품별 잔류 프록시 | 탄소계 총 피복률 | https://doi.org/10.1116/1.3117247 |
| 벽/창/척 온도 및 idle 시간 | 화학적 기억만의 효과 | https://doi.org/10.1116/1.4949260 (기존 문헌, 비교용) |

다음 로트 시작 전에 이미 알려진 센서 기록은 허용하되, 실제 해당 로트 처리 후에 생성되는 OES·식각 종점·CD는 사전 예측에 넣지 않는다. 기준 플라즈마를 추가 실행했다면 그 자체를 상태 변경 사건으로 기록한다. 참고: https://doi.org/10.1016/j.tsf.2006.10.025 . 현재 장비의 센서 접근성, sampling/교정 불확도 및 측정 비용: not found.

## 6. 독립 재현성의 실제 수준 및 공개 검증 자산

| 공개 자산 | 가능한 반증 | 접근/재현 제약 |
|---|---|---|
| Lee–Shen 2020 Fig. 1–2, 5–8, Table I | WT/NT 순서의 반대 방향, 서로 다른 포화 시점, Bosch/non-Bosch 민감도 | 출판사 DOI 직접 접근 실패, 공개 전문 미러 텍스트 열람. Table I 깊이 수치 공개. 전환 CSV·코드 not found; 저자 요청 방식. https://doi.org/10.1063/6.0000156 ; https://www.academia.edu/126135833/Residual_polymer_effect_on_shallow_trench_Bosch_process_stability |
| Hirata 등 2020 Fig. 5, 9–12 | 벽 피복 대 기체 전환의 반례, 웨이퍼 etch stop, 중심/가장자리 | 대학 PDF 본문 및 일부 페이지 화면 확인. 원시 XPS/OES/깊이 배열·실행 코드 not found. https://ir.library.osaka-u.ac.jp/repo/ouka/all/78454/JVacSciTechnolA_38_06_062601.pdf |
| Xu 등 2002 Fig. 11–14 | 압력/화학별 약한 반응과 CD 혼입 | 저자 제공 전문 텍스트 확인. 원시 라디칼-식각률 페어·코드 not found. https://doi.org/10.1116/1.1519865 |
| Lee 등 2022 Fig. 2 등 | 자기제한 포화 vs 지속 제거 | 출판사/PMC 공개 색인 내용 확인, 직접 접근 제한. 기계 판독 원자료·코드 not found. https://doi.org/10.3390/s22166029 |
| Lynn 등 2012 Table I–III, VI 및 Fig. 10 | 시간순 검증, 적은 라벨, 정비 전후 모델 실패 | 공개 PDF 및 표 이미지 확인. 생산 웨이퍼 원자료·코드 not found. https://mural.maynoothuniversity.ie/id/eprint/3560/1/JR_Global.pdf |
| Iwakoshi 등 2009 | 금속 종별 이력과 CD | 기관 초록 및 저자 그림 캡션; 독립 교정/원자료/코드 not found. https://doi.org/10.1116/1.3117247 |
| Zenodo BOSCH 데이터(기존 보고서의 공개 자산) | conditioning 무효과 가능성 검토 및 시퀀스 누출 검사 | 기존 보고서에서 연구자의 효과 미확정 언급 확인. 이번 비판 보고서에서 원자료 신규 다운로드/재분석 미실행. https://zenodo.org/records/17122442 |

검색 범위: 두 시드의 제목/DOI, 논문 인용 관계, surface polymerization, chamber wall conditioning, first-wafer repeatability, plasma chamber PM virtual metrology, SiN ALE, residual polymer Bosch, H radical virtual OES, metal compound residue, 데이터/코드 및 공개 기관 저장소. 웹에서 직접 열리지 않는 논문은 검색 색인 또는 저자 공개 전문으로 확인하고 등급을 낮췄다. PDF 스크린샷은 Hirata와 Lynn 일부 페이지에서 성공, Agarwal 및 Ulkuniemi에서는 오류가 있었다. 정밀 그림 디지타이징은 미실행.

**부정 결과와 재현 실패의 구별:** 위 자료에는 특정 조건에서 관측된 낮은 민감도와 가스 전환시간의 사실상 무효과, 공정·모델 실패 사례가 있다. 그러나 동일 장비·원 레시피·원 계수를 독립 팀이 재실행해 표준 기억 모델이 틀렸다고 판정한 정식 복제 실패 논문은 not found. 신뢰구간으로 효과가 공학적으로 무시 가능한지 검증한 다기관 등가성 시험도 not found. 따라서 '복제 실패가 증명되었다' 또는 '모든 시즈닝 효과가 없다'고 결론 내리지 않는다.

## 7. 가장 중요한 반증 계약 — 한 번의 clean→steady가 예측을 보장하지 않는 이유

### 7.1 구조적 비식별성: A로만 학습했는데 B를 안다고 하는 오류

[수학적 유도] 레시피 r의 상태 전이를 F_r, 출력을 H_r라고 놓는다. A만 사용한 학습에서

$$
x_{n+1}=F_A(x_n,u_n),\quad y_n=H_A(x_n,u_n).
$$

이면 임의의 서로 다른 F_B¹, F_B²가 학습의 A 구간에서 같은 예측을 하도록 설정할 수 있다. 따라서 A 데이터의 likelihood가 동일해도 B에 대한 예측은 다를 수 있다. 이는 데이터 양 부족뿐 아니라 A-only 설계의 구조적 한계다. B의 계수는 독립 B 실험/공유 물리식으로 미리 지정해야 한다.

더 나아가 상태의 관측식 z가 없으면 x를 가역변환 g(x)로 바꾼 뒤 F'=g∘F∘g⁻¹, H'=H∘g⁻¹로 두어 같은 y를 만들 수 있다. 그러므로 출력 시계열을 잘 맞췄다는 것만으로 x가 실제 벽의 피복률임을 증명할 수 없다.

물리적 동기: 벽 조성과 반응 차이 https://doi.org/10.1116/1.1519865 ; 순서/배경 의존성 https://doi.org/10.1063/6.0000156 ; 역추정 계수 https://doi.org/10.1143/JJAP.49.08JD01 .

[제안] 검증 결과의 명칭을 나눈다: A 재현, 미사용 A cycle, B 계수 독립 측정 후 A→B 전환, 미지 B의 zero-shot. 앞 단계 성공을 뒤 단계 승인으로 승격하지 않는다.

### 7.2 비교 팔 — 반증이 가능하도록 대안을 실제로 경쟁시킨다

| 팔 | 허용 입력/상태 | 질문 |
|---|---|---|
| C0 | 현재 레시피·소재·사전 온도·사전 장비 관측; 이력 없음 | 이미 관측 가능한 현재 상태만으로 충분한가? |
| C1 | C0 + elapsed exposure, clean/PM/idle 사건, 최근 레시피/소재의 통계 | 단순 이력 특징만으로 충분한가? 물리 피복과 비교 |
| CT | C0 + 열 이력(화학 기억 없음) | 열적 설명만으로 잔차가 사라지는가? |
| CW | C0 + 벽 피복/재고 상태(열은 현재 사전 관측) | 화학 기억의 추가 가치 |
| CWT | 열 + 벽 + 필요한 경우 광학 이득/전기/소재 상태 | 복잡성 비용을 감수할 가치가 있는가? |
| Cnegative | 시즈닝 효과 계수 0인 CWT; 다른 물리·로그는 동일 | 벽 상태 저장 구조가 곧 출력 효과 주입이 아님을 확인 |

위 구성은 사전 등록할 신규 비교 설계다. 기존의 M0/M1/M2를 대체한다기보다 열 단독, 단순 이력, 무효과, 관측 교란을 비교 대상으로 추가한다. 실험 근거: https://doi.org/10.1116/6.0000257 ; https://doi.org/10.1116/1.1519865 ; https://doi.org/10.1109/TSM.2011.2176759 ; https://doi.org/10.1116/1.3117247 .

### 7.3 최소 독립 시퀀스

| 시험 | 훈련과 분리하는 것 | 틀렸다고 판단할 조건 |
|---|---|---|
| T-A | 독립 정비/clean→A→steady | 동일 A에서 첫 슬롯의 잔차가 재발, 정상화 예측 실패 |
| T-B | A→B, B→A 전체 열; B의 독립 물리계수는 미리 동결 | 방향·크기·회복시간이 반복적으로 불일치 |
| T-mix | WT/ST와 NT/ST처럼 동일 시험 입력 사이의 서로 다른 배경 사건 | 공통 단조/slot 효과가 반대 추세를 못 표현 |
| T-idle | 동일 벽 처리 이력에서 idle 또는 온도만 변경 | 화학 기억이 없는데도 CT보다 못하거나 열 변화를 화학에 귀속 |
| T-purge | 벽 준비를 고정하고 purge/transition time만 변경 | 근거 없이 느린 기체 이력/차이를 강제로 발생 |
| T-surface | 동일 벽에서 wafer 초기막/표면 조성 변경 | 웨이퍼 자체 이력 누락으로 etch stop·CD 변화 오인 |
| T-PM | 동일 타입 다른 PM cycle, 가능시 별도 챔버 | 물성 불변/초기화 가정이 틀린 경우; parameter drift를 x로 숨기지 않음 |
| T-null | 충분히 안정된 상태/약민감 운전점을 독립 시험 | 기억 효과 0 허용 실패, 무효과 범위에서 가짜 불량 발생 |

실험 사례의 기반: https://doi.org/10.1063/6.0000156 ; https://doi.org/10.1116/6.0000257 ; https://doi.org/10.1116/1.1519865 ; https://doi.org/10.1109/TSM.2011.2176759 . 실제 시험의 입력 범위·샘플수·허용 공차는 우리 장비 담당자 자료가 없어 not found. 사용자가 지정하지 않은 실험 구조는 보고서의 제안이며 실행되지 않았다.

### 7.4 통계적 '무효과'와 공학적 기각을 구분한다

각 독립 전환열 j에서 사전에 지정한 초기 K개 시험 웨이퍼와 정상 참조 집합 S_j에 대해

$$
D_j=\frac{1}{K_j}\sum_{n\in E_j}e_{jn}
-\frac{1}{|S_j|}\sum_{n\in S_j}e_{jn},\qquad
e_{jn}=y_{jn}-\hat y_{jn}.
$$

E_j는 평가 가능한 초기 시험 웨이퍼 집합, K_j=|E_j|, S_j는 사전 규칙으로 정한 정상 구간에서 관측 가능한 시험 웨이퍼 집합이다. D_j의 단위는 y와 동일(nm, nm/s 또는 CD nm). 결측 집합과 분모를 별도 보고한다. 정상값은 채점에만 사용하고 예측 전에 미래 계측으로 제공하지 않는다.

각 시퀀스에 같은 가중을 부여하는 예:

$$
B=\frac{1}{J}\sum_{j=1}^{J}D_j,\quad
L_m=\frac{1}{J}\sum_{j=1}^J\frac{1}{K_j}\sum_{n\in E_j}|e_{m,jn}| .
$$

J는 유효한 독립 시퀀스 개수, L_m은 모델 m의 초기 MAE로 단위는 y와 동일. loss 개선은 Δ=L_C0−L_CWT로 정의한다. 각 화학/전환 방향별로 따로 보고해야 반대 부호가 상쇄되지 않는다.

[제안] 공학적 의미 있는 허용차 δ>0를 사전에 정한다. 계측 반복성, 제품 공차, 의사결정 목적을 반영해야 하며 보편 δ는 not found. 반복 독립 시퀀스 단위의 신뢰구간을 사용해 다음처럼 판정한다.

- CI(B_C0)가 [+δ,+∞) 또는 (−∞,−δ] 내부이고 동일 방향의 재현 잔차가 있으면 해당 조건의 C0를 기각.
- CI(B_C0)가 [−δ,+δ] 내부에 있으면 초기-정상 **평균 편향**에 대해 공학적으로 작은 효과를 지지. 단, 출력별 MAE·최대 규격 위반·공간 편향까지 별도로 확인해야 무기억 모델을 채택 가능.
- CI가 넓어 두 결론 모두 불가하면 inconclusive. 0을 포함한다는 이유만으로 무효과 확정 금지.
- Δ의 paired CI가 사전 지정 최소 개선보다 크지 않거나 정상/다른 출력이 악화되면 추가 상태의 채택 유보.
- C0 기각에도 CT, C1과의 비교에서 벽 물리 상태의 독립적 기여를 보여 주지 못하면 '벽 원인 확인'이라고 표시 금지.

이는 신규 검증 계약이며 실제 CI나 p-value가 아니다. 통계적 분할과 데이터 희소 문제에 대한 실증적 동기: https://doi.org/10.1109/TSM.2011.2176759 . 낮은 반응과 기체 전환 무효과 사례의 동기: https://doi.org/10.1116/1.1519865 ; https://doi.org/10.1116/6.0000257 .

### 7.5 자주 일어날 수 있는 검증 누출 및 오판

[제안] (a) 같은 clean cycle을 임의 행/시간창 분할하지 않는다. (b) 표준화, PCA 및 계수 선택은 train에 한정한다. (c) 시험 순서의 미래 관측을 사용하지 않는다. (d) observer 보정, controller의 실시간 조치, open-loop 사전 예측은 다른 점수로 분리한다. (e) 사전에 측정된 초기 x 이외의 시작 상태를 시험 데이터에 맞추어 다시 조정하지 않는다. (f) 정상 웨이퍼를 많이 넣어 초기 실패를 평균에서 숨기지 않는다. (g) clean 후 폐기·재작업·계측 누락도 기록하여 성공한 웨이퍼만의 평가가 되지 않도록 한다.

Lynn 등의 논문에서 시간순과 interleaved 데이터의 차이 및 라벨 희소가 명확히 관찰되지만, 이 논문 자체의 실험을 데이터 누출이라고 비난하는 것은 부정확하다. 연구진은 interleaved가 별도의 질문이라고 명시했다. 우리는 해당 설계가 사전 예측 목적에 맞지 않음을 지적한다. https://doi.org/10.1109/TSM.2011.2176759 .

## 8. TAKT 공통 물리 엔진에서 이번 시각 때문에 달라지는 부분

[제안] 지속 상태를 제공하되 실제 모델을 다음 3단으로 검증한다.

1. 상태 저장/복원, 사건 순서, 비음수 재고, 표면/기상/웨이퍼 상태 소유권은 구현 검증으로 별도 승인한다. 수치 적분에서 이벤트 순서가 실제보다 굵은 step으로 뭉개지면 문제가 될 수 있다. 특히 Hirata의 1 s gas transition과 63 ms residence를 긴 틱과 같은 상태로 처리하려면 준정상 또는 cycle map의 별도 근거가 필요하다. https://doi.org/10.1116/6.0000257 .
2. 화학·재질·부품별 adapter가 관측 가능한 계수 및 검증 운전창을 제공하는 경우에만 wall-coupled output을 활성화한다. 그래도 Cnegative가 설정 가능하도록 하고, 새로운 금속/라이너/RF 경계는 미검증 처리한다. https://doi.org/10.1116/1.3117247 ; https://doi.org/10.3390/s22166029 .
3. 제조 흐름에서 현재 웨이퍼의 상류 CD, 레지스트 노출 면적을 입력으로 전달하고 PM/광학창 변화와 wall_state를 분리한다. 그 결과의 인과 후보는 서로 경쟁시키며, 시즈닝이라는 이름만으로 maintenance 레버의 이득을 주지 않는다. https://doi.org/10.1116/1.1519865 ; https://doi.org/10.1063/6.0000156 ; https://mural.maynoothuniversity.ie/id/eprint/2657/1/Thesis_Final_ShaneLynn.pdf .

특히 아래 회귀 테스트를 기존 일반 보고서의 정상 물리 테스트에 추가하는 것이 이 비판 시각의 구현 기여다.

| 반증 테스트 | 통과/실패 조건 |
|---|---|
| no-memory mode | 벽 상태가 변해도 결합계수가 0일 때 동일 입력 출력은 동일 |
| signed influence | 저장량 증가를 식각률 증가에 고정하지 않음; 독립 조건에서 양/음/0 허용 |
| wall as source | feed off에도 남은 벽 재고의 합법적 방출 표현, 재고 없이는 방출 불가 |
| equal coverage different inventory | θ가 같아도 식별된 재고/조성 차이의 물리적으로 허용된 출력 차이 |
| optical gain only | 광학창 이득 변화만의 사건에서 화학 계수를 자동 변경하지 않음 |
| PM parameter version | 장비 구조·교정 변경과 가역적 wall_state reset을 별도 기록 |
| pre-lot cutoff | 처리 후 파형·CD가 사전 예측 경로에 전달되면 실패 |
| OOD | 미지 화학 및 범위 밖 계수에 대한 확정 예측과 자동 readiness 승인 차단 |

이는 신규 테스트 제안으로 실행 결과 not found. 원자료를 피팅하고 실제 시뮬레이터에서 무기억 모델을 기각하는 작업은 수행되지 않았다. 공개 실험의 정성적 검증은 모델 채택 이전의 선별 과정으로만 사용한다.

## 9. 최종 결론과 남아 있는 반대 증거의 한계

기억 상태가 없는 모델의 약점을 지적하는 문헌은 충분하지만, 모든 운전에서 기억 효과가 크다는 결론은 지지하지 않는다. 더 중요한 결과는 벽 상태의 역할이 **양·음·무효과**를 가질 수 있고, **벽·기상·웨이퍼·열·전기·관측기기**의 기억을 같은 하나의 scalar에 섞으면 원인과 처방을 잘못 결정할 수 있다는 점이다.

실험 원자료에 기반한 정식 독립 복제 실패, 보편화된 a,b,τ의 범위, 범용 OES→coverage 절대 교정, 동일 챔버의 clean→steady 훈련과 완전 독립 recipe-switch 테스트를 제공하는 실행 코드 및 데이터 세트, 우리 장비에서의 실제 오차 및 공차: 모두 not found. 이 공백은 인위적 수치나 그럴듯한 예시 데이터로 채우지 않는다.

본 보고서는 기존 일반 조사에서 미사용한 연구들을 중심으로, 공개 전문/기관 초록/색인 및 일부 그림을 확인해 반증 설계를 제안한 것이다. 출판사 접근 제한으로 모든 원문을 직접 열람하지는 못했다. 실제 계수 피팅, 원자료 추출 또는 공정 검증 실행은 없었다. 문헌 간의 차이는 재현 실패가 아니라 서로 다른 조건의 반례로 표시했다.

## 10. 최종 권고 — 이 관점 때문에 우리 사례에서 바뀌는 것 → 근거 URL

| 변경할 사항 | 근거 URL |
|---|---|
| 단일 방향 및 고정 장수 시즈닝 금지, WT/NT 혼류 열을 신규 검증 계약에 추가 | https://doi.org/10.1063/6.0000156 |
| 출력별·압력별 무효과를 허용하고 무기억 모델도 유지 | https://doi.org/10.1116/1.1519865 |
| 가스 전환시간의 무효과 검증 및 벽/웨이퍼 기억 분리 | https://doi.org/10.1116/6.0000257 |
| 벽을 공급원으로도 모델링하고 자기제한 포화 가정을 RF별로 검증 | https://doi.org/10.1116/6.0000257 ; https://doi.org/10.3390/s22166029 |
| 금속 잔류 후보·프록시 교정, 동일 clean의 재질별 전이 구분 | https://doi.org/10.1116/1.3117247 ; https://doi.org/10.1088/0963-0252/14/3/025 |
| fitted H loss를 독립 측정값으로 등록 금지 | https://doi.org/10.1143/JJAP.49.08JD01 |
| 광학창 투과·전기 경로·PM 계수 버전 분리 | https://mural.maynoothuniversity.ie/id/eprint/2657/1/Thesis_Final_ShaneLynn.pdf ; https://mural.maynoothuniversity.ie/id/eprint/3554/ |
| 시퀀스 단위 분할 및 사전 관측만 허용, 작은 평균 오차로 초기 성능을 대체 금지 | https://doi.org/10.1109/TSM.2011.2176759 |
| 양·음·무효과 시험과 독립 재현 실패 여부를 별도로 등록; 근거 미확보 시 검증 보류 | https://doi.org/10.1116/1.1519865 ; https://doi.org/10.1116/6.0000257 ; https://zenodo.org/records/17122442 |
