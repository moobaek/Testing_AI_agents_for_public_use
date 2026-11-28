---
id: X042-webgpt
question_id: X042
domain: semiconductor-processes
source: webgpt
title: 플라즈마 챔버 시즈닝과 첫 장 효과
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #19 — 식각 레시피가 같아도 직전 챔버 이력에 따라 결과가 달라지는 현상을 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X042 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X042 연구 보고서 — 플라즈마 식각 챔버의 벽면 이력, 시즈닝 및 첫 웨이퍼 효과를 보존하는 축약 물리 모델

- 조사일: 2026-11-28
- 대상: 제조 시뮬레이터의 전공정 플라즈마 식각 단위 공정 및 공통 물리 엔진용 상태 모델
- 조사 방식: 일반 채팅에서 공개 웹 검색, 논문 원문·저자 공개본·출판사 초록·데이터 저장소의 확인 가능한 내용 대조. Deep Research 미사용.
- 증거 구분: **[확립]** 관측 또는 명시적으로 유도되는 물리 관계, **[실험]** 해당 장비에서 측정된 결과, **[계산]** 문헌의 수치 모델 결과, **[관행]** 특정 문헌에서 보고한 운용 방식, **[미확정]** 경쟁 가설·이식성 미검증, **[제안]** 이번 보고서의 모델 및 판정 계약. 제안식은 문헌에 동일한 형태로 수록된 식이라고 주장하지 않는다.
- **not found**는 이번 검색에서 확인하지 못했다는 의미이며, 존재하지 않는다는 단정이 아니다.

## 0. 요약 및 판정

**권고: 챔버에 귀속되는 지속 상태를 가진 혼합 동역학 모델(hybrid state-space model)을 채택한다.** 웨이퍼 교체 때 웨이퍼 표면만 초기화하고, 벽면 피복·막 잔류량·불소계 잔류 상태·온도는 보존한다. 식각/시즈닝/건식 세정/습식 세정/대기/진단 각각의 상태 전이 함수를 적용하며, 레시피 변경은 상태 초기화가 아니라 상태 전이 계수와 출력 함수의 변경으로 구현한다.

이 설계의 핵심 근거는 다음과 같다.

| 판정 | 결과 | 출처 URL |
|---|---|---|
| 확립 | 동일한 현재 레시피에서도 벽면 상태에 따라 플라즈마와 식각 특성이 달라질 수 있다. | https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1569921 |
| 계산 | 제한된 표면 피복 모델과 지속 다층 증착 모델에서 식각률 드리프트의 방향이 서로 반대로 나올 수 있다. | https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf |
| 실험 | Cl₂ poly-Si 식각에서 불소계 세정 후 전자 밀도의 명목값 대비 약 39% 감소와 이후 회복이 관측되었다. | https://doi.org/10.1116/1.1569921 |
| 실험 | 벽면의 Cl 원자 재결합 계수는 SiOCl 피막과 불소화된 벽에서 상당히 다르다. | https://doi.org/10.1088/0963-0252/19/3/034017 |
| 실험 | 반복 F계 세정은 벽의 비휘발성 AlFₓ 잔류를 유발할 수 있어 단순 clean=zero 가정이 안전하지 않다. | https://doi.org/10.1016/j.tsf.2006.10.025 |
| 실험 | 화학적 피복과 별개로 벽 온도도 출력 변화의 원인이 될 수 있다. | https://doi.org/10.1116/1.581316 ; https://doi.org/10.1116/1.4949260 |
| 공개 데이터 | 컨디셔닝을 의도적으로 변경한 BOSCH 식각 원자료가 공개되었으나 컨디셔닝 효과 자체는 연구자들이 미확정이라고 밝혔다. | https://zenodo.org/records/17122442 |
| 제안 | 동일 장비에서 학습한 clean→steady 시퀀스의 동역학을 고정하고, 독립적인 recipe-switch 시퀀스에서 검증한다. 출력뿐 아니라 벽면 관측도 함께 검증한다. | 근거: https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1116/1.1511216 ; https://doi.org/10.1116/1.4949260 |

**현재 단계의 결론은 '모델 구조 채택 권고, 정량 정확도 미검증'이다.** 하나의 clean→steady 시퀀스만으로 모든 화학 조합의 전이 계수를 식별할 수 없다. 별도 실험에서 고정한 레시피별 계수 없이 완전히 새로운 레시피를 예측한다고 주장해서는 안 된다. 웨이퍼 수만으로 시즈닝을 판단하거나, 임의의 계수를 실제 공정의 검증된 물성으로 등록하지 않는다.

## 1. 연구 범위, 시드 문헌 검증 및 용어

### 1.1 범위와 가정

시뮬레이터의 단위 공정은 투입 웨이퍼의 막 두께·재료·패턴 정보를 받아 식각 이후 막 두께·선택비·CD·균일도를 반환하는 것으로 가정한다. 벽의 상태는 별도 설비 객체가 소유한다. 실제 장비 모델, 벽 재질, 레시피, 계측 오차 및 품질 공차는 주어지지 않았으므로 장비에 공통으로 적용되는 수치 파라미터는 임의 지정하지 않는다.

첫 웨이퍼 효과(first-wafer effect)는 세정·대기·레시피 전환 등 특정 이력 사건 이후의 초기 생산 웨이퍼가 동일한 레시피의 안정 상태에서 벗어나는 현상으로 이 보고서에서 정의한다. 반드시 첫 장에만 국한하지 않고 초기 여러 장과 웨이퍼 내부 과도응답을 구별한다. 초기/정상 상태의 etch-rate 변화에 대한 실험 근거: https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1149/1.1578481 .

공정의 공간 범위는 식각 반응 공간, 측벽, 라이너, 유전체 창, 실드, 노출된 전극/척 표면, 웨이퍼, 가스 공급 및 배기 경계이다. 챔버의 금속·석영·웨이퍼 표면에 서로 다른 반응을 설정한 문헌 모델: https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf . 플라즈마 발생 자체를 3차원 전자기·입자 모델로 재현하는 것은 이번 축약 모델의 검증 범위 밖이다.

### 1.2 사용자가 제시한 시드 출처

| ID | 정확한 서지 및 원문 URL | 검증 결과 |
|---|---|---|
| S01 | A. Agarwal, M. J. Kushner (2008), *Seasoning of plasma etching reactors: Ion energy distributions to walls and real-time and run-to-run control strategies*, Journal of Vacuum Science & Technology A 26(3), 498–512. https://doi.org/10.1116/1.2909966 ; https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf | 저자 공개 PDF 텍스트 열람. HPEM 계산 연구이며 독립 실험 데이터로 취급하면 안 됨. |
| S02 | R. Ramos, G. Cunge, O. Joubert, N. Sadeghi, M. Mori, L. Vallier (2007), *Plasma/reactor walls interactions in advanced gate etching processes*, Thin Solid Films 515(12), 4846–4852. https://doi.org/10.1016/j.tsf.2006.10.025 ; https://www.sciencedirect.com/science/article/abs/pii/S0040609006011965 | 출판사 검색 색인의 초록·본문 일부·결론 및 저자 목록 확인. 직접 열기는 403; 전체 본문과 Fig.별 원자료 not found. HAL 등록은 https://hal.science/hal-00397069 이나 본 조사에서 직접 열기 실패. |

S01은 웨이퍼가 교체되어도 벽 피복을 유지하는 순차 계산을 실제로 수행했다. S02는 벽면 재질·세정으로 인한 잔류와 레시피 전환 전 진단 필요성을 보여 준다. 둘은 각각 모델 구조와 실험적 제약을 제시하지만, 동일 장비의 clean→steady 학습/독립 recipe-switch 예측을 입증하는 한 쌍의 데이터는 아니다.

### 1.3 연구 방법 및 증거의 한계

검색어: plasma etch chamber wall seasoning, first wafer effect, wall coverage, Cl recombination coefficient, chamber cleaning kinetics, recipe switch, optical emission, fluorocarbon wall temperature, atomic layer etching wall, conditioning raw data, BOSCH plasma etching dataset, source code. 시드 DOI, 저자 연구실, 출판사, 대학 저장소, 학회 발표, 공개 데이터 저장소, GitHub 후보를 검색했다.

Agarwal–Kushner, Klimecky–Grizzle–Terry, Schaepkens 등 PDF의 본문 텍스트는 열람했으나 웹 PDF 페이지 스크린샷 요청은 타임아웃 또는 캐시 오류로 실패했다. 따라서 본 보고서는 본문의 명시적 숫자와 확인 가능한 그림 캡션·정성적 추세를 사용한다. 실제 축 픽셀을 독립적으로 판독한 정밀 디지타이징은 수행하지 않았다. 출판사 일부 페이지는 검색 색인/초록까지만 확인되었다. 대용량 원자료를 다운로드하여 피팅을 실행한 연구는 아니다.

## 2. 공정 경계, 지속 상태 및 다음 로트 전 관측량

### 2.1 구분해야 할 설비 상태와 이력 사건

[관행] 희생/더미 웨이퍼 또는 웨이퍼 없는 시즈닝, 웨이퍼 사이 건식 세정이 사용된다. 산화·염소계 부산물 제거와 탄소계 피복 제거를 구분해야 하며, 한 종류의 세정이 모든 상태를 제거하는 것은 아니다. 근거: https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1016/j.tsf.2006.10.025 ; https://doi.org/10.1116/1.1479733 .

| 이력 사건 | 의미 | 제안하는 상태 전이 | 검증 근거 URL |
|---|---|---|---|
| wet clean / 부품 교환 | 개방 정비, 세정, 표면 변경 | 정비 유형별 초기 상태 분포; 교환된 부품의 상태만 변경 | https://doi.org/10.1116/1.4865909 |
| dry clean / WAC | 플라즈마로 벽의 퇴적물 제거 | 기존 피막 감소, 불소화/잔류 상태는 별도 계산 | https://doi.org/10.1116/1.1479733 ; https://doi.org/10.1016/j.tsf.2006.10.025 |
| seasoning / dummy | 벽을 생산과 유사한 상태로 준비 | 더미 소재와 노출 면적을 사용해 증착·제거 및 열 상태 갱신 | https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1116/1.1511216 |
| production wafer | 생산 웨이퍼 식각 | 웨이퍼 표면 새로 설정, 챔버 벽 상태 이어받음 | https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf |
| recipe switch | 현재 가스·전력·압력·재료의 변경 | 벽의 상태 유지, 새 입력과 계수로 전이 | https://doi.org/10.1116/1.1511216 ; https://doi.org/10.1116/1.4949260 |
| idle / vent | 플라즈마 꺼짐·대기·개방 | 열 이완과 가능한 흡탈착; 측정 없는 화학 이완계수는 미확정 | https://doi.org/10.1116/1.581316 |
| reference diagnostic | 기준 플라즈마로 벽 상태 검사 | 진단 자체도 벽을 변화시킬 수 있으므로 별도 레시피 사건 | https://doi.org/10.1016/j.tsf.2006.10.025 |

### 2.2 최소 입력·상태·출력 명세

[제안] 내부 SI 단위를 기본으로 하며, 장비 로그의 sccm, mTorr, °C, Å/min 등은 단위 메타데이터와 함께 변환한다. sccm은 기준 온도/압력이 지정된 표준 체적 유량이며 챔버 실제 체적 유량과 혼용하지 않는다.

| 분류 | 기호 또는 필드 | 단위/자료형 | 취득 방식 및 주의점 |
|---|---|---|---|
| 식별 | chamber_id, component_id, wall_material, recipe_revision | ID | 유지보수·장비 구성 기록; 챔버별 계수 키 |
| 시간 | t, Δt, t_on, t_idle | s | 사건 시작·종료와 실제 플라즈마 ON 시간 |
| 이력 | wafer_id, lot_id, wafer_slot, previous_recipe, clean_id, dummy 여부 | ID/정수 | 사전 기록. 슬롯 번호만을 물리 상태로 사용하지 않음 |
| 레시피 입력 | Q_i, p, P_src, P_bias 또는 V_bias | sccm 또는 mol/s, Pa, W, V | 가스별 유량, 압력, 소스 및 바이어스 설정/실측 분리 |
| 온도 | T_wall,z, T_chuck, T_gas | K | 벽/창/척 온도 센서 또는 검증된 열모델 |
| 소재 입력 | A_open, A_wafer, material_stack, d_in | m², nm | 노출 면적, 마스크/식각층, 초기 두께 |
| 면적/체적 | A_z, V | m², m³ | CAD 및 유효 반응 면적의 구분 |
| 피복 상태 | θ_z,k | 무차원 | 벽 영역 z, 피복 종류 k의 표면 자리 또는 면적 분율 |
| 막 상태 | h_z,k 또는 N_z,k | m 또는 m⁻² | 두께/면적당 입자량. 피복 포화 이후 잔류량을 나타냄 |
| 느린 잔류 | f_z | 무차원 또는 mol/m² (정의 택일) | 불소화·비휘발성 잔류; 피복률과 중복 정의 금지 |
| 중간 출력 | n_Cl, n_F, n_CFₓ, n_e, Γ_i, Γ_p | m⁻³, m⁻²s⁻¹ | 실측 또는 모델 추정 및 불확도 |
| 생산 출력 | d_out, R, U, S, CD | nm, nm/s, %, 무차원, nm | 두께 차이, 공간 균일도, 선택비, CD |
| 관리 출력 | ready, uncertainty, OOD, next_clean_due | 상태/구간 | 물리 상태 추정과 품질 판정, 운영 비용은 별도 |

출처가 직접 보이는 물리량 및 진단의 근거: https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1116/1.1450578 ; https://doi.org/10.1116/1.4949260 ; https://zenodo.org/records/17122442 . 위 필드 스키마 자체는 제안이다.

### 2.3 다음 로트 투입 전에 사용할 수 있는 관측량

| 관측 | 무엇을 식별하는가 | 다음 로트 전에 취득 가능한 조건 | 제약 | 근거 URL |
|---|---|---|---|---|
| 설비 사건 로그 | 세정·직전 소재/레시피·플라즈마 누적 시간 | 로그 제공 시 직접 사용 | 피막 자체의 직접 측정은 아님 | https://zenodo.org/records/17122442 |
| MTIR-FTIR 벽면 측정 | Si–O, OSi–Cl 흡수 및 피막 성장/제거 | 전용 관측 면 또는 직전 처리의 측정값 | 면적 대표성, 흡수계수 교정 필요 | https://doi.org/10.1116/1.1450578 ; https://doi.org/10.1116/1.1479733 |
| XPS/쿠폰 | 표면 원소 및 화학 상태 | 정비 중 쿠폰 분석 등이 준비된 경우 | 통상적 온라인 전수 측정이라고 볼 근거 not found | https://doi.org/10.1016/j.tsf.2006.10.025 |
| 기준 Cl₂ 플라즈마의 레이저 흡수 | Cl₂ 밀도를 통한 벽 상태 구분 | 생산 웨이퍼 없는 별도 기준 진단 | 진단 조건에 의존; 벽 반응도 일으킬 수 있음 | https://doi.org/10.1016/j.tsf.2006.10.025 |
| OES F·SiF 또는 종/Ar 비 | 세정 종점, 화학 상태 변화의 대리량 | 세정·더미·기준 플라즈마 중 또는 이전 기록 | 발광 강도는 절대 밀도와 자동으로 동일하지 않음 | https://doi.org/10.1116/1.1479733 ; https://doi.org/10.1116/1.4949260 |
| broadband RF | 전자 밀도 관련 공진 지표 | 플라즈마가 켜져 있는 기준 진단·직전 공정 | 장비 및 공진모드별 교정 | https://doi.org/10.1116/1.1569921 |
| 벽/석영창 온도 | 열적 기억 | 직전 및 현재 센서값 | 측벽 온도로 창 온도를 대신할 수 있는지는 장비별 확인 | https://doi.org/10.1116/1.581316 ; https://doi.org/10.1116/1.4949260 |
| RTSE/반사계, CD 및 두께 | 실제 처리 결과 | 이전 모니터/더미 웨이퍼만 이용 | 다음 생산 웨이퍼의 공정 후 계측값은 사전 예측 입력으로 금지 | https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1116/1.1511216 |

OES의 축약 관측식을 다음처럼 둘 수 있다(제안).

$$
I_\ell-I_{\ell,bg}=K_\ell\int_{\mathrm{LOS}}n_e n_s k_{\mathrm{exc},\ell}(T_e)\,dl,\qquad
z_\ell=\frac{I_\ell-I_{\ell,bg}}{I_{\mathrm{ref}}-I_{\mathrm{ref},bg}}.
$$

$I_\ell$는 기기 발광 측정값(counts/s 또는 교정 방사량), $n_e,n_s$는 전자·발광종 밀도(m⁻³), $k_{\mathrm{exc},\ell}$은 여기율 계수(m³/s), $K_\ell$은 복사 분기·광학 전달·검출 효율을 포함하는 교정 계수, $l$은 시선 경로(m), $z_\ell$은 무차원 비이다. 배경 제거·분모 신호 최소값을 정한다. 전자 에너지 분포, 소광, 광학창 오염이 변하면 이 근사도 변한다. Ar 정규화 사용 사례: https://doi.org/10.1116/1.4949260 ; Cl/Ar actinometry 사례: https://doi.org/10.1116/1.1569921 .

## 3. 지배식 및 축약 모델

### 3.1 모델 선택: M0, M1, M2, M3

| 모델 | 상태 | 용도와 제한 |
|---|---|---|
| M0 memoryless | 현재 레시피, 현재 소재, 계측 가능한 현재 온도 | 반드시 유지할 비교 기준. 이력 특징 없음. |
| M1 relaxation | 단일 θ 또는 추상적 conditioning state x | 동일 화학·동일 장비에서의 빠른 초기 근사 |
| M2 coverage + inventory + thermal | 피복 조성 벡터, 막 두께/잔류량, 열 상태, 필요시 f | 주 권고. 화학 전환·불완전 세정·대기를 구분 |
| M3 multi-zone + plasma balance | M2의 영역별 확장과 가스 종/이온 상태 | 공간 균일도, 기체 생성·벽 재방출·창 반응의 기여가 필요할 때 |

M1–M3는 이번 설계의 계층이다. 근거가 된 경쟁 피복 기작과 벽 영역 분리는 https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf ; 열 상태는 https://doi.org/10.1116/1.581316 ; 잔류 조성은 https://doi.org/10.1016/j.tsf.2006.10.025 .

### 3.2 한 종류 피복의 증착-제거 균형 (M1)

[제안: 표면 점유율 수지에서 유도] 단일 유효 피복 θ를 정의하고, 비어 있는 자리에 증착이 발생하고 피복된 자리가 제거된다고 가정한다.

$$
\frac{d\theta}{dt}=a_r(u)(1-\theta)-b_r(u)\theta,\quad 0\leq\theta\leq1.
$$

$$
a_r=\frac{s_{\rm dep}\Gamma_p}{N_s},\qquad
b_r=\frac{Y_{\rm rem}\Gamma_i+s_{\rm rem}\Gamma_c}{N_s}+k_{\rm des}.
$$

| 기호 | 의미 | 단위 |
|---|---|---|
| θ | 유효 피복 분율 | 1 |
| r,u | 현재 레시피, 연속 입력 벡터 | ID 및 물리 단위 |
| a,b | 증착/제거의 유효 전이율 | s⁻¹ |
| Γ_p,Γ_c,Γ_i | 증착 전구체, 화학적 제거종, 이온의 입사 플럭스 | particles·m⁻²·s⁻¹ |
| N_s | 유효 표면 자리 밀도 | sites·m⁻² |
| s_dep,s_rem | 입사 입자당 자리 변화 확률/유효 수율 (단순 일대일일 때 확률) | 무차원 |
| Y_rem | 이온 하나당 제거되는 유효 자리 수 | sites/ion |
| k_des | 열/화학 탈착의 1차 속도 | s⁻¹ |

단일 전이율의 N_s, s_dep, Y_rem의 장비별 독립 측정값: not found. 문헌의 SiClₓ 피복·스퍼터 및 벽면 성장 기작이 물리적 출발점이지만 이 단순식의 수치 파라미터는 독자 검증이 필요하다. https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1116/1.1450578 .

a,b가 한 레시피 구간에서 일정하면 정확한 이산 전이식은 다음과 같다.

$$
\lambda_r=a_r+b_r,\quad
\theta_{\infty,r}=\frac{a_r}{a_r+b_r},\quad
\tau_r=\frac{1}{a_r+b_r}
$$

$$
\theta(t+\Delta t)=\theta_{\infty,r}
 +[\theta(t)-\theta_{\infty,r}]\exp(-\Delta t/\tau_r).
$$

a+b=0이면 상태를 그대로 유지한다. a,b≥0에서 초기값이 [0,1]이면 정확 전이는 범위를 보존한다. Δt는 초이며, 생산 로트 개수 대신 실제 플라즈마 노출 시간을 사용한다. 여기까지는 식의 해석적 유도이며 별도 실험의 보편 시간상수를 주장하는 것이 아니다.

레시피가 A→B로 바뀌면

$$
\theta(t_s^+)=\theta(t_s^-),\qquad
\theta(t_s+t)=\theta_{\infty,B}
+(\theta(t_s^-)-\theta_{\infty,B})e^{-t/\tau_B}.
$$

물리적 부품 교환이나 별도 세정 사건이 없는데 θ를 0 또는 B의 정상값으로 덮어쓰지 않는다.

### 3.3 다중 조성 및 다층 퇴적량 (M2/M3)

피복이 포화되어도 퇴적량 증가 또는 비휘발 잔류가 가능하므로 [제안] 영역 z와 종 k에 대해 다음 중 하나를 채택한다.

$$
\theta_{z,0}=1-\sum_{k=1}^{K}\theta_{z,k},
$$

$$
\dot\theta_{z,k}=a_{z,k}\theta_{z,0}-b_{z,k}\theta_{z,k}
+\sum_{j\ne k}(c_{z,jk}\theta_{z,j}-c_{z,kj}\theta_{z,k}).
$$

θ_0는 노출 기반재, a,b,c는 s⁻¹이며 모두 음이 아니다. 전환 c는 피복 종이 서로 바뀌는 화학 과정을 나타낸다. 이 연립식은 피복 분율 합과 비음수 조건을 보존하는 전이 모델로 구성한다. 조성별 플라즈마 반응계수는 벽 재질과 상태에 따라 다르게 둔다.

다층은 별도 면적당 양 N [particles/m²]으로 수지를 작성한다.

$$
\dot N_{z,k}=J^{+}_{z,k}-J^{-}_{z,k},\qquad
J^+_{z,k}=s_{z,k}\Gamma_{p,k},\quad
J^-_{z,k}=Y_{z,k}\Gamma_i g_k(N,\theta)+J_{{\rm chem},z,k}.
$$

$$
h_{z,k}=\Omega_k N_{z,k},\qquad
\Omega_k=\frac{M_k}{\rho_k N_A}.
$$

J는 particles·m⁻²·s⁻¹, h는 m, Ω는 입자(또는 화학식 단위)당 부피(m³), M은 kg/mol, ρ는 kg/m³, N_A는 mol⁻¹이다. 혼합·다공성 막이면 조성·밀도의 정의에 맞춰 Ω를 다시 측정한다. $g_k$는 해당 종이 노출되었을 때의 제거 가능도(0–1), 화학 제거 플럭스도 잔류량이 없으면 0이 되게 한다. 시간 이산화 시 재고가 음수가 되지 않도록 사건 분할 또는 보존적 적분을 쓴다.

중요: N과 θ를 모두 사용할 경우 동일 퇴적 입자를 두 번 장부에 넣지 않는다. 단일 막에서는 θ=1−exp(−N/N*) 같은 포화 함수로 연결하는 방안과, θ는 상층 조성, N은 층의 양을 나타내는 방안을 구별한다. N*는 실측 전에는 유효 파라미터이다. 깊이 방향 조성 역전/노출이 중요하면 층별 재고 모델이 필요하다. 이는 문헌에서 제한 피복과 지속 증착이 서로 다른 플라즈마 응답을 낳는다는 사실에 대응하는 설계이며 보편 법칙은 아니다. https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1116/1.1450578 .

세정 F계 잔류를 표현할 경우 별도 f를 도입한다.

$$
\dot f=a_F(r,T)(1-f)-b_F(r,T)f.
$$

f는 여기서는 무차원 피복/불소화 지수이다. AlFₓ 표면 성분과 막 내부 불소 저장량을 둘 다 예측하려면 두 상태로 확장한다. F계 clean에서 f가 증가할 수 있으며, film coverage가 감소한다고 f도 반드시 감소한다고 가정하지 않는다. 반복 세정 중 AlFₓ 축적과 불완전 제거된 막의 F 방출 근거: https://doi.org/10.1016/j.tsf.2006.10.025 ; https://doi.org/10.1116/1.1479733 .

### 3.4 벽면 반응을 플라즈마 종 수지에 연결

[제안: 0D 잘 혼합된 기체 근사] 중성 종 i의 평균 밀도 n_i에 대해

$$
V\dot n_i=S_i^{\rm feed}+S_i^{\rm gas}+S_i^{\rm wafer}
+\sum_z A_z J_{i,z}^{\rm emit}
-Q_{\rm eff} n_i
-\sum_z A_z \gamma_{i,z}(\theta,f,T)\Gamma_{i,z}
-A_{\rm wafer}J_{i,w}^{\rm loss}.
$$

V [m³], A [m²], n [m⁻³], S [particles/s], Q_eff [m³/s], J,Γ [particles·m⁻²·s⁻¹], γ [무차원 유효 소멸 계수]이다. S_gas는 순 기상 반응 생성률(음수 가능)이다. 방출·흡착을 벽 재고식과 동일 화학식 및 화학양론으로 연결한다. 예를 들어 두 Cl 원자가 Cl₂로 재결합하면 원자 소멸량에 대응하는 분자 생성량은 절반이다. γ는 이 식에서 입사 원자 중 제거된 원자의 분율로 정의한다. 논문별 재결합 계수의 정의가 같은지 비교 후 매핑한다.

등방 Maxwell 열운동의 운동학적 근사에서는

$$
\Gamma_{i,z}\simeq n_{i,z}\bar v_i/4,\qquad
\bar v_i=\sqrt{\frac{8k_BT_g}{\pi m_i}},
$$

$$
\gamma_{i,z}=\theta_{z,0}\gamma_{i,z,0}
+\sum_k\theta_{z,k}\gamma_{i,z,k}.
$$

m_i [kg/particle], k_B [J/K], T_g [K], v̄ [m/s]. 면적 가중 선형 혼합은 모델링 가정이며 표면 종류 상호작용, 확산 제한 및 이온 에너지 의존이 크면 맞지 않는다. 이온은 열운동의 v̄/4로 계산하지 않고, 검증된 이온 플럭스 또는 sheath/플라즈마 모델을 사용한다. 저압에서 비균일 벽 반응 및 입사 에너지가 중요한 근거: https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1088/0963-0252/19/3/034017 .

기상 평형이 벽 상태보다 충분히 빠른 조건에 한해서 0D 단순화:

$$
n_i^{qs}\approx
\frac{S_{i,\mathrm{net}}}{Q_{\rm eff}+
 \sum_z A_z\gamma_{i,z}\bar v_i/4 + L_{i,\rm other}},
$$

L_other [m³/s]는 추가 선형화 손실 계수, S_net [particles/s]는 해당 근사에서 비음수인 공급 항이다. 독립 근거 없이 실제 플라즈마의 전자/이온 밀도까지 같은 비율로 바뀐다고 두지 않는다. 계산 문헌의 준정상 운용과 벽반응 기작: https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf . 천이 중 대류가 종의 소멸 측정에 영향을 줄 수 있다는 실험적 주의: https://doi.org/10.1088/0963-0252/19/3/034017 .

### 3.5 벽 온도와 이온 에너지

[제안] 기존 공통 물리 엔진의 열용량·열저항 네트워크를 재사용한다.

$$
C_z\dot T_z=P_{{\rm abs},z}(r,u)
-G_z(T_z-T_c)-\varepsilon_z\sigma A_z(T_z^4-T_{\rm env}^4)
+\sum_j G_{zj}(T_j-T_z).
$$

C [J/K], P [W], G [W/K], ε [1], σ [W·m⁻²·K⁻⁴], A [m²], 온도 [K]. 고정 운전점에서 선형화하면 열 이완 시간은 C/G_eff [s]이다. Schaepkens 등은 벽 온도의 시간 의존 열모델을 실험과 비교했다. https://doi.org/10.1116/1.581316 . 장비별 열용량·전달계수의 독립 측정은 본 모델에 필요하며 보편 범위 not found.

벽 이온 에너지 분포 F_z(E) [eV⁻¹]를 정규화하여 평균 수율

$$
\overline{Y}_z=\int Y_z(E)F_z(E)\,dE,\quad \int F_z(E)\,dE=1
$$

을 사용한다. Y [removed particles/ion], Γ_i Y [particles·m⁻²·s⁻¹]. 축약 모델에서 평균 에너지 하나만 써도 되는지 특히 반응 임계에너지를 걸치는 구간에서 검증한다. S01의 모델은 실제로 벽과 창의 이온 에너지 분포 차이를 고려했다. https://doi.org/10.1116/1.2909966 .

### 3.6 식각 응답 및 막 두께 출력

M1의 가장 단순한 동역학 출력(제안):

$$
R(t)=R_\infty(r,u)+c_r[\theta(t)-\theta_{\infty,r}],
$$

또는 복수 상태로

$$
R(t)=R_\infty(r,u)+\boldsymbol\beta_r^{\mathsf T}
[\mathbf x(t)-\mathbf x_{\infty,r}].
$$

R [nm/s], θ [1]일 때 c [nm/s]; x의 각 성분 단위에 따라 β 단위는 nm/s를 상태 단위로 나눈 값. β의 부호는 화학과 막 종류별로 학습하며 고정하지 않는다. 선형 근사가 넓은 영역에서 음의 비물리적 식각률을 만들면 해당 모형을 제한/거부한다. 순증착을 별도 허용하는 모델에서는 음의 net rate를 명시적으로 정의할 수 있다.

구간 동안 평균 식각률 및 제거 깊이:

$$
D=\int_0^{t_p}R(t)\,dt,\qquad \bar R=D/t_p.
$$

단일 이완 모델의 구간 적분:

$$
D=R_\infty t_p+c_r(\theta_0-\theta_\infty)
\tau_r(1-e^{-t_p/\tau_r}).
$$

D [nm], t_p [s]는 실제 모델의 식각 구간 시간. 웨이퍼의 실측 평균 제거율과 순간 R(t)를 혼용하지 않는다. 이러한 과도응답 검증에 적합한 실험은 https://doi.org/10.1116/1.1569921 이다.

[제안] 보다 물리적인 응답은 식각에 기여하는 이온·중성종과 재부착으로 인한 차단을 분리한다.

$$
R_{\rm phys}=10^9\Omega_{\rm wafer}\Gamma_{i,w}Y(E_i)
 \frac{\Gamma_{\rm react}}{\Gamma_{\rm react}+\Gamma_*}
 (1-\theta_{\rm block})-R_{\rm redep},
$$

$$
\dot\theta_{\rm block}=a_{\rm block}(1-\theta_{\rm block})
-b_{\rm block}\theta_{\rm block}.
$$

R [nm/s], Ω [m³/removed particle], Γ_i,Γ_react,Γ_* [m⁻²s⁻¹], Y [particles/ion], R_redep [nm/s]. 차단층의 제거와 기판의 실제 제거를 구별한다. 이 식은 이온 보조 식각에 대한 축약 가설이지, 모든 재료에 해당하는 식은 아니다. 순증착, 화학 자발 식각, ion-limited→neutral-limited 전이, 패턴 종횡비 효과는 추가 항/별도 모델로 처리한다. 근거: https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1116/1.1511216 .

### 3.7 독립적으로 검증할 출력 지표

[제안: 계산 정의를 고정] 동일 좌표 j의 사전/사후 두께 차이 D_j=d_in,j−d_out,j. 식각 시간 t_p에 대한 R_j=D_j/t_p. 사전 계측이 없는 좌표에 대해서는 보간법과 오차를 기록하고 실제 측정값으로 표시하지 않는다.

$$
\bar R=\frac{\sum_j w_j R_j}{\sum_j w_j},\qquad
U_{\rm range}=100\frac{R_{\max}-R_{\min}}{2\bar R},\qquad
U_{2\sigma}=100\frac{2\sqrt{\sum_j w_j(R_j-\bar R)^2/\sum_jw_j}}{\bar R}.
$$

가중치 w_j는 면적 또는 사전 선언한 동일 가중. U의 분모는 동일 웨이퍼의 평균 식각률, 범위 정의와 2σ 정의를 구분한다. 평균 0 근처는 정의 불능으로 표시한다. 공간 배치, edge exclusion, 위치 개수, 기준 막 두께의 정의를 기록한다. 선택비 S=R_target/R_mask (같은 시간·단위, 분모가 0이면 별도 표기); CD shift = CD_after−CD_before [nm]. 중심-가장자리 방향 지표 C_E=R_center−mean(R_edge) [nm/s]. 균일도 방향 반전까지 볼 필요성의 근거: https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.581316 . 공개 계측 지점 자료: https://zenodo.org/records/17122442 .

## 4. 독립 측정 계수와 문헌별 운전 범위

### 4.1 벽 반응 계수 — 측정과 모델 입력을 혼동하지 말 것

| 계수/값 | 측정 조건과 방식 | 등급 및 전이 제한 | 출처 URL |
|---|---|---|---|
| Cl 재결합 계수 γ ≈ 0.007 (SiOCl), ≈ 0.1 (AlF₃로 표현된 clean wall) | 산업용 Si 식각 반응기, 펄스 방전 afterglow의 시간 분해 흡수 진단 | 실험 추정. 약 14배 차이(0.1/0.007의 산술값). clean을 원래의 Al₂O₃와 동일시 금지 | https://doi.org/10.1088/0963-0252/19/3/034017 |
| SiCl sticking near unity, SiCl₂는 상대적으로 약한 반응성 | SiOCl 표면과 관련한 위 연구의 종 진단 | 실험 기반 해석. SiCl₂의 보편적 정확 수치 not found | https://doi.org/10.1088/0963-0252/19/3/034017 |
| γ_Cl = 0.03 | Cl₂ ICP에 5% O₂ 추가, Si:O:Cl=1:1.09:0.08인 막; spinning wall, 지연 Cl₂ 탈착 | LH 재결합 실험. 다른 실험의 유효 총손실 계수와 동일하다고 가정 금지 | https://doi.org/10.1116/1.4742322 ; https://www.researchgate.net/publication/255829233_Cl_atom_recombination_on_silicon_oxy-chloride_layers_deposited_on_chamber_walls_in_chlorine-oxygen_plasmas |
| γ_Cl = 0.044 | 위 표면에 순수 O₂ 플라즈마 약 60 min 후; Si:O:Cl=1:1.09:0.04 | 실험. 저산소막 Si:O:Cl=1:0.38:0.38의 LH 탈착은 검출한계 미만; 0으로 단정 금지 | https://doi.org/10.1116/1.4742322 |
| SiCl₂ 지속 증착 확률 0.6–0.9 | Ar/Cl₂ 모델의 Fig.10 민감도 비교 | 계산 입력; 독립 측정 범위 아님 | https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf |
| a_r,b_r,τ_r, N*, 막 제거율, f 회복계수의 장비 공통 수치 | 직접 독립 측정과 동일 정의를 가진 자료 | not found; 장비별 식별·독립 검증 필요 | 관련 기작: https://doi.org/10.1116/1.1450578 ; https://doi.org/10.1116/1.1479733 |

서지: G. Cunge, D. Vempaire, R. Ramos, M. Touzeau, O. Joubert, P. Bodard, N. Sadeghi (2010), *Radical surface interactions in industrial silicon plasma etch reactors*, Plasma Sources Science and Technology 19, 034017, https://doi.org/10.1088/0963-0252/19/3/034017 (출판사 초록 확인). R. Khare, A. Srivastava, V. M. Donnelly (2012), *Cl atom recombination on silicon oxy-chloride layers deposited on chamber walls in chlorine–oxygen plasmas*, JVST A 30(5), https://doi.org/10.1116/1.4742322 (저자 공개 초록 확인). 추가 기작 정리: L. Stafford, J. Guha, R. Khare, S. Mattei, O. Boudreault, B. Clain, V. M. Donnelly (2010), *Experimental and modeling study of O and Cl atoms surface recombination reactions in O₂ and Cl₂ plasmas*, Pure and Applied Chemistry 82(6), 1301–1315, https://publications.iupac.org/pac/82/6/1301/index.html .

[미확정] 위 γ를 모두 합쳐 0.007–0.1이라는 '보편 확률 분포'를 만드는 것은 부적합하다. 표면의 산소/염소 조성, 벽 소재, 측정법 및 기상 손실 정의가 다르다. 특정 조건을 함께 저장하고 조건이 맞을 때에만 prior로 활용한다.

### 4.2 공정 실험 및 계산의 비교

| 연구 | 화학·장비·측정 조건 | 결과 | 분류/출처 URL |
|---|---|---|---|
| Klimecky, Grizzle, Terry (2003), JVST A 21, 706 | Lam 9400 TCP, C₂F₆ 30 s F-prep 후 Cl₂ poly-Si; 60 s 과도응답, 30 s 웨이퍼 3장 연속 비교 | 전자 밀도 약 39% 초기 감소; 60 s에 부분 회복. 순차 3장 식각 깊이 max−min 약 150 Å(15 nm), 밀도 피드백 시 약 50 Å(5 nm) | 실험. https://doi.org/10.1116/1.1569921 ; https://web.eecs.umich.edu/~fredty/My%20Papers/Process%20Control%20and%20Etch/JVST_May_June_2003_Cl2_Etching.pdf |
| Kim, Aydil (2003), Journal of The Electrochemical Society 150(7) | Cl계 poly-Si ICP, clean anodized Al vs SiOCl 코팅 | 평균 R 증가, center-fast에서 edge-fast로 바뀜 | 실험+모델. https://doi.org/10.1149/1.1578481 ; https://experts.umn.edu/en/publications/effects-of-chamber-wall-conditions-on-cl-concentration-and-si-etc/ |
| Agarwal, Kushner (2008), JVST A 26(3), 498–512 | Ar/Cl₂=90/10, 25 sccm, 15 mTorr(약 2.00 Pa), 500 W/10 MHz ICP; 5 MHz bias 25–100 V, wafer당 180 s | 제한 피복 모델 Fig.6에서는 R 감소 후 약 5장에 포화; 다층 모델 Fig.10에서는 R 증가. 새 웨이퍼에 벽 상태 유지 | 계산; 해당 기하·기작에서만. https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf |
| Miwa, Mukai (2002), JVST B 20(5), 2120–2125 | Lam 9400PTX, 8인치, alumina 내벽 60°C 설정, 척 70°C 설정; SF₆ 계열 세정, bare Si 또는 blanket SiO₂ 60 s seasoning | poly-Si main etch는 거의 일정, over-etch는 피복에 따라 증가 또는 포화; SiO₂ R 및 CD는 다른 변화. 약 10 s 중간 세정의 효과도 비교 | 실험. https://doi.org/10.1116/1.1511216 ; https://www.researchgate.net/publication/240668251_Influences_of_reaction_products_on_etch_rates_and_linewidths_in_a_poly-Sioxide_etching_process_using_HBrO-2_based_inductively_coupled_plasma |
| Ramos 등 (2007), Thin Solid Films 515, 4846–4852 | 200 mm AMAT DPS ICP, Al₂O₃ 벽, wafer 50°C·벽 80°C | F계 WAC로 AlFₓ 누적, 탄소계 보호막의 대안 및 기준 Cl₂ 진단 | 실험, 초록 및 본문 일부. https://doi.org/10.1016/j.tsf.2006.10.025 |
| Schaepkens, Bosch, Standaert, Oehrlein, Cook (1998), JVST A 16(4), 2099–2107 | CHF₃, C₃F₆, C₃F₆/H₂ ICP; C₃F₆/H₂ 특정 실험 1400 W, 6 mTorr, −100 V | 벽 온도 상승 시 벽 손실 감소, 웨이퍼 탄화불소 피막 증가; Si/SiN 식각 억제, 산화막 R은 상대적으로 일정. 조건에 따라 etch→deposition 전환 | 실험+열 모델. https://doi.org/10.1116/1.581316 ; https://pure.tue.nl/ws/portalfiles/portal/1301883/Metis125467.pdf |
| Kawakami, Metzler, Li, Oehrlein (2016), JVST A 34, 040603 | Ar/C₄F₈ cyclic ALE, 200 W, 10 mTorr, Ar 50 sccm, C₄F₈ 1.6 s pulse; 차갑거나 뜨거운 clean/피복 창 비교 | 초기 clean에서 식각이 작고 반복 사이클에 증가, SiF/CO 발광은 감소. 피복된 창에서 변화가 작음 | 실험, wafer sequence가 아닌 ALE cycle sequence. https://doi.org/10.1116/1.4949260 ; https://pubs.aip.org/avs/jva/article/34/4/040603/245822/Effect-of-the-chamber-wall-on-fluorocarbon |
| Baek, Park, Seong, Min, Choi, Kang, Jung, Han, Edgar (2014), JVST B 32, 022203 | 산업용 챔버 wet clean 이후 OES self-background normalization과 최적화 | 생산준비 상태에서 Si 식각률 37.8 Å/s(3.78 nm/s)에 맞췄다고 보고 | 특정 장비의 결과, 일반 목표치 아님; 초록 확인. https://doi.org/10.1116/1.4865909 ; https://cir.nii.ac.jp/crid/1360011143613785728 |
| J. Kim, K. D. Wise (1998), Characterization and Metrology for ULSI Technology, AIP Conference Proceedings 449 | AMAT 8300 hexode, CHF₃/CF₄ 45/15 sccm, 50 mTorr, 1000 W, 벽 polymer 0–240 nm | oxide:poly-Si 선택비 2.6–8.5, 벽 피막 감시용 센서 제안 | 실험 사례. https://deepblue.lib.umich.edu/bitstream/handle/2027.42/87553/427_1.pdf |

수치 단위 환산은 1 Å=0.1 nm, 1 Torr≈133.322 Pa라는 단위 정의를 적용한 산술값이다. 위 행의 공정 조건은 문헌의 관측/계산 운전점이지 축약 모델이 해당 전 영역에서 검증되었다는 주장이 아니다.

### 4.3 경쟁 가설과 장비 간 이전 한계

| 문제 | 현재 증거 | 판정 |
|---|---|---|
| 시즈닝이 식각률을 항상 올리는가? | Cl 손실 감소와 부산물 재부착 경쟁에 따라 계산 방향이 반전한다. | 미확정(보편 방향 없음). https://doi.org/10.1116/1.2909966 |
| 첫 웨이퍼 효과는 중성종만의 문제인가? | Kim–Aydil은 Cl 농도·분포를 주원인으로 설명; Klimecky 등은 특정 장비의 플라즈마 밀도 변화 및 밀도 피드백 효과를 보고했다. | 중성/이온/전력 전달을 대체 가설로 두며 단일 원인을 보편화하지 않음. https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1569921 |
| clean은 언제나 같은 상태로 복원하는가? | F계 잔류, 제거 공간 비균일성, 소재별 부산물. | 모든 clean을 하나의 reset으로 구현 금지. https://doi.org/10.1116/1.1479733 ; https://doi.org/10.1016/j.tsf.2006.10.025 |
| 벽 소재·온도가 바뀌어도 coefficient transfer 가능한가? | 표면 조성과 반응·온도에 대한 의존성 있음. | 재질·온도·기하·압력·레시피가 달라지면 재측정 또는 OOD 처리. https://doi.org/10.1088/0963-0252/19/3/034017 ; https://doi.org/10.1116/1.581316 |
| 모든 컨디셔닝 처리의 영향이 통계적으로 입증되었는가? | 공개 BOSCH 데이터 생산 연구진은 해당 DOE 효과 미확정으로 명시. | 효과 존재를 강제하지 않고 0효과 가설도 시험. https://zenodo.org/records/17122442 |

## 5. 공개 실험, 시퀀스 그림, 원자료 및 코드

### 5.1 공개 논문 그림의 재사용 계획

표에서 '그림'은 공개 문헌의 위치이며 원자료 다운로드를 의미하지 않는다.

| ID | 공개 시퀀스 또는 비교 | 어떤 검증에 사용할지 | 접근 상태 및 URL |
|---|---|---|---|
| E01 | Klimecky 등 (2003), Fig.5–6: Cl-prep와 F-prep 후 시간 응답, 피드백 비교. Fig.9–10: 연속 웨이퍼 깊이와 TCP 전력 | 첫 웨이퍼 초기 깊이, 밀도와 rate 이완, 연속 처리; 제어 팔은 입력 전력까지 포함해야 함 | 공개 PDF 본문/캡션 확인. CSV 및 원 실험 코드 not found. https://web.eecs.umich.edu/~fredty/My%20Papers/Process%20Control%20and%20Etch/JVST_May_June_2003_Cl2_Etching.pdf |
| E02 | Agarwal–Kushner (2008), Fig.6–10: 5 wafer, coverage, flux, R; Fig.16: 제어 과도응답 | M2의 정성적 부호 반전, 벽 상태 유지 및 피복 포화에 대한 회귀 시험 | 계산 자료, HPEM 해당 사례 설정 파일/소스/CSV not found. https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf |
| E03 | Kim–Aydil (2003), clean vs coated 및 공간 프로파일 | 평균과 C_E 부호 비교 | 대학 초록 및 학회 발표 확인. https://www2.avs.org/symposium2002/Papers/Paper_PS2-TuA2.html ; https://doi.org/10.1149/1.1578481 |
| E04 | Miwa–Mukai (2002), Si/oxide seasoning 시간별 etch rate, SiBr/He OES, O₂와 bias별 비교 | 이전 소재가 다른데 현재 시험 recipe가 같은 비교, 선택비/CD | 저자가 제공한 논문 본문 열람. 기계 판독 원자료 not found. https://www.researchgate.net/publication/240668251_Influences_of_reaction_products_on_etch_rates_and_linewidths_in_a_poly-Sioxide_etching_process_using_HBrO-2_based_inductively_coupled_plasma |
| E05 | Kawakami 등 (2016), Fig.4–5: cold/clean, cold/film, hot/clean, hot/film, injection/no injection cycle | 열 기억과 화학 기억의 분리; no-injection cycle은 벽 방출량 대리 지표 | 공개 출판사 본문과 그림 설명 확인. 원시 파일 not found. https://doi.org/10.1116/1.4949260 |
| E06 | Schaepkens 등 (1998), Fig.4 온도 vs 시간; Fig.13,14 온도별 R·막 두께·공간 균일도 | 열 시정수 및 화학-열 결합 | 대학 PDF 공개. 원자료 not found. https://pure.tue.nl/ws/portalfiles/portal/1301883/Metis125467.pdf |
| E07 | Ullal, Singh, Daugherty, Vahedi, Aydil (2002), JVST A 20(4), 1195–1201, SF₆로 벽 피막 제거; FTIR 및 F/SiF | 세정 endpoint와 불소 잔류의 모델 검증 | 초록 확인, 원시 FTIR 파일·시간 순서 CSV not found. https://doi.org/10.1116/1.1479733 |
| E08 | Ramos 등 (2007), Fig.3 XPS 및 기준 Cl₂ 진단 | clean/coat 잔류 초기값 구분 | 출판사 일부 확인, 그림 원자료 not found. https://www.sciencedirect.com/science/article/abs/pii/S0040609006011965 |

E01 본문에 명시된 수치만으로 가능한 최소 회귀 표:

| 실험 팔 | 세정 뒤 wafer 처리 | 관측 |
|---|---|---|
| open-loop | C₂F₆ 30 s 후 Cl₂ 30 s × 3 | wafer 간 깊이 범위 약 15 nm |
| closed-loop | 별도 동일 유형 세정 후 Cl₂ 30 s × 3, 밀도 피드백 | wafer 간 깊이 범위 약 5 nm |

출처: Klimecky 등, 2003, https://doi.org/10.1116/1.1569921 . 이것은 두 실험 팔의 max−min 비교이지 RMSE, 평균 상대오차 또는 독립적 모델 예측 결과가 아니다. 원 웨이퍼별 깊이 숫자와 시점별 CSV는 not found. 픽셀 디지타이징 결과를 만들어 넣지 않았다.

### 5.2 공개 원자료 — Zenodo BOSCH 데이터

Sayyed, Mudassir Ali; Seifert, Tom; Zieger, Stephan; Schwarzenberg, Simeon; Deshmukh, Aditya; Haase, Micha; Langer, Jan (2025), *A Multi-Model Dataset for BOSCH Plasma-Etching: Optical Emission Spectra, Process Parameters, and Wafer Measurements for Data-Driven Plasma Modeling*, Zenodo v1, 2025-09-15. https://doi.org/10.5281/zenodo.17122442 ; https://zenodo.org/records/17122442 .

[확인] 공개 등록 설명에는 O₂ 또는 O₂/SF₆ 컨디셔닝, 1/3/9회 반복, chuck/Si/SiO₂ 조건의 시험이 명시되어 있다. OES 185–884 nm, 3648 채널, 25 Hz(등록 설명의 명목값); 장비 파라미터 31개, 5 Hz; 식각 전후 산화막 두께 및 step height 계측 지점 9 및 89개. 총 파일 크기는 약 7.9 GB이며 NetCDF 및 CSV가 있다. 단 실제 유효 샘플 수·결측은 파일을 읽어 검증해야 한다.

| 파일/범주 | 사용 목적 | 출처 |
|---|---|---|
| Lot_status.xlsx | 날짜/lot/conditioning 식별·순서 확인 | https://zenodo.org/records/17122442 |
| Day_2024_07_02.nc 등 날짜별 NetCDF(10개) | 시간 파형 및 처리 순서 | https://zenodo.org/records/17122442 |
| Dictionary_OES.nc, Dictionary_process.nc, Process_data.nc | 채널·신호·공정 데이터 연결 | https://zenodo.org/records/17122442 |
| Si_Oxide_etch_89_points.csv, Si_Oxide_etch_9_points.csv | 식각 결과·균일도·선택비 목표값 구성 | https://zenodo.org/records/17122442 |
| Readme.pdf, Wafer_layout.pdf | 스키마·좌표·데이터 사용법 | https://zenodo.org/records/17122442 |

[한계] Zenodo 레코드는 검색 색인에서 등록 설명과 파일 목록을 확인했으나 직접 열기 429, Readme.pdf 열기 실패. NetCDF/CSV 다운로드·체크섬 대조·실제 피팅은 수행하지 않았다. 원자료의 현재 라이선스 전문과 실제 clean→steady→switch 그룹의 정의/반복 수는 파일 확인 전까지 미검증. 연구진은 컨디셔닝 효과가 inconclusive라고 밝힌다. 따라서 BOSCH 자료가 Cl₂ poly-Si 벽 모델의 수치적 외부검증이라고 주장하지 않는다. 해당 데이터의 화학에 맞춘 새 어댑터 검증 후보이다.

### 5.3 공개 코드 조사 결과

| 후보 | 확인된 기능/제한 | 출처 URL |
|---|---|---|
| Zenodo 제공 설명 및 Python 예제 | 등록 설명에 데이터 접근/처리 예제 명시. 정확한 파일 안 코드 열람은 not found | https://zenodo.org/records/17122442 |
| cpngfan-ui/bosch-etch-virtual-metrology | 검색 색인상 BOSCH 데이터 구조, wafer-level feature 및 시퀀스 맥락 문서. 저장소 직접 열기는 실패. 물리 벽 상태 모델 검증 코드인지 확인 못함 | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md |
| ryanlai666/Plasma_Etch_VM | 검색 색인상 Zenodo 데이터 기반 가상계측, lot-held-out 평가 및 전처리. 자체 README 주장으로 제3자 재현성과 벽 기억 식별은 미검증; 직접 열기 실패 | https://github.com/ryanlai666/Plasma_Etch_VM |
| S01 HPEM 실험 구성/동역학 소스 코드 | 해당 논문의 그대로 실행 가능한 코드·입력·결과 파일 묶음 not found | https://doi.org/10.1116/1.2909966 |
| 완전한 cross-recipe 독립 검증을 제공하는 공개 물리 모델 + 원자료 세트 | not found | 검색 범위 및 근거 데이터: https://zenodo.org/records/17122442 ; https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1116/1.1511216 |

외부 코드의 라이선스 전문, 커밋 이력, 테스트 성공 여부는 확인하지 못했다. 도입 승인과 검증 성공으로 표시하지 않는다.

## 6. 학습·독립 예측·반증 절차

### 6.1 식별 가능성부터 판정

같은 레시피에서 단일 출력 R(t)만 측정하면

$$
R(t)=R_\infty+A e^{-t/\tau},\quad A=c(\theta_0-\theta_\infty)
$$

의 R∞, A, τ는 충분한 시계열에서 추정할 수 있어도 c, θ_0, θ∞는 각각 고유하게 분리되지 않는다. a+b=1/τ만으로 a,b를 따로 확정할 수 없고, 독립 피복값 θ∞가 있을 때 a=θ∞/τ, b=(1−θ∞)/τ로 분리한다. 이는 식 자체의 식별성 문제이며, 하나의 clean→steady 데이터에서 화학 반응계수 전부가 나오는 것이 아니다.

따라서 [제안] 벽 쿠폰/FTIR/XPS, 기준 흡수, OES 또는 열 측정으로 적어도 하나 이상의 상태 관측을 추가한다. M2에서 여러 막 조성이 같은 센서에 같은 방식으로 영향을 주면 sensitivity Jacobian의 rank·조건수 또는 profile likelihood를 확인하고 관측 불가능한 상태는 합치거나 독립 실험으로 식별한다. 관련 진단의 실증 근거: https://doi.org/10.1116/1.1450578 ; https://doi.org/10.1016/j.tsf.2006.10.025 ; https://doi.org/10.1116/1.1569921 .

### 6.2 계수 측정을 위한 실험 설계

| 실험 | 고정 요소 | 변화 요소 | 독립적으로 확인할 양 |
|---|---|---|---|
| C1 벽 표면 증착 | 챔버, 소재, 레시피, 온도 | 노출시간·필요시 전구체 | θ/h(t), 막 조성, a 또는 J⁺ |
| C2 제거 | 이미 측정한 피막 | 세정 시간/화학 | 잔막, F/SiF 종점, J⁻, f |
| C3 표면 재결합 | 기하·벽 표면 조건 | 표면 조성·afterglow | γ, 기체 수지·확산 영향 |
| C4 열 응답 | 동일 부품 | 플라즈마 ON/OFF 및 전력 | T_wall(t), 열 시간상수 |
| C5 안정 식각 출력 | 안정화 상태, 목표막 | A/B 레시피 및 소재·open area | R∞, selectivity, 공간 출력 |
| C6 전환 평가 | C1–C5 계수 동결 | A→B, B→A, idle/clean/부하 이력 | 사전 예측 성능, 구조 반증 |

위는 신규 실험 제안이며 레시피 실험 가능 범위는 안전 승인 및 장비 규격에 따른다. 물리 측정법 근거: https://doi.org/10.1116/1.1450578 ; https://doi.org/10.1116/1.1479733 ; https://doi.org/10.1088/0963-0252/19/3/034017 ; https://doi.org/10.1116/1.581316 .

### 6.3 학습 시퀀스와 독립 시험 계약

학습은 한 장비의 clean C→A→A→…→안정 상태 A 시퀀스를 사용한다. 시작 전 상태 기록, dry/wet clean 유형, 모든 처리/더미/idle 사건의 시각, 레시피 버전, 웨이퍼 소재·노출면적, 사전/사후 계측값을 모은다. 충분한 정상 관측을 확보하고 정상 종료 기준은 측정 반복성과 제품 공차를 바탕으로 사전에 선언한다.

독립 시험은 새로운 시퀀스 단위로 진행하며 훈련/시험에 같은 clean cycle의 중첩 창을 나누어 넣지 않는다.

| 시험 ID | 독립 시퀀스 | 무엇을 검증하는가 |
|---|---|---|
| V1 | 새로운 clean C→A→…→A | 동일 recipe·새 초기화에서의 재현성 |
| V2 | 안정 A→B→…→B | A에서 남은 상태가 B 초기 출력에 미치는 영향 |
| V3 | 안정 B→A→…→A | 전환 방향의 비대칭, 가역성 여부 |
| V4 | 안정 A→idle→A | 열 기억과 화학 기억의 분리 |
| V5 | 안정 A→다른 clean→A | 불완전 세정 및 초기 상태 분포 |
| V6 | 다른 소재/패턴 부하→동일 시험 recipe | 웨이퍼 종류 및 전구체 발생량 의존 |
| V7 | 다른 챔버 또는 다른 화학 | 이전 가능성의 별도 시험, 기본적으로 OOD |

V2/V3의 B 동역학 계수를 A의 한 시퀀스만으로 고유하게 알아내는 것은 불가능하다. B의 독립 물리 계수, 안정 상태 응답 및 관련 사전 측정이 없으면 V2/V3의 정확도는 정량 예측 불가/탐색 평가로 표시한다. 동일 예측 목표에서 M0와 M1/M2에 공통 입력만 허용하고, 이력 제공 여부만 분리한다. 측정 기반 observer를 사용하는 팔과 순수 open-loop 예측 팔도 분리한다.

훈련 목적함수 예시(제안):

$$
\mathcal L(\mathbf p)=
\sum_{j\in{\rm train}}\left(\frac{y_j-\hat y_j(\mathbf p)}{\sigma_{y,j}}\right)^2
+\sum_{j\in{\rm train}}\left(\frac{z_j-\hat z_j(\mathbf p)}{\sigma_{z,j}}\right)^2
+\lambda\mathcal P(\mathbf p).
$$

y는 계측 결과, z는 상태 관측, σ는 각 측정의 반복오차 또는 사전에 정한 가중 스케일, λP는 독립 물리계수 범위/정규화 제약. p는 θ·f·열·출력 모델의 식별 대상 계수이다. 동일 측정량을 중복 가중하지 않고 필요시 오차 공분산으로 whitening한다. 시험 전 모델 버전, 계수, 초기화 방식, 예측 구간, 비교 지표와 허용 오차를 동결한다. 관련 시퀀스 실험 근거: https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1116/1.1511216 ; https://doi.org/10.1116/1.4949260 .

### 6.4 무기억 모델 반증 기준

시험 시퀀스 j에서 전환 이후의 n번째 웨이퍼의 잔차를

$$
e_{j,n}=y_{j,n}-\hat y_{j,n}
$$

로 정의한다. y와 ŷ는 같은 단위·좌표·막 종류·식각 구간의 값. 예를 들어 y=D는 nm, y=R은 nm/s. 모든 검증 대상에서

$$
{\rm RMSE}=\sqrt{\frac{\sum_{j,n}e_{j,n}^2}{N_{\rm test}}},\quad
{\rm MAE}=\frac{\sum_{j,n}|e_{j,n}|}{N_{\rm test}}
$$

로 비교한다. N_test는 해당 지표가 실측·예측 모두 존재하는 평가 웨이퍼 수이며 누락 수와 이유를 같이 보고한다. 초기 슬롯 n마다

$$
B_n=\frac{1}{J_n}\sum_{j=1}^{J_n}e_{j,n}
$$

을 계산한다. J_n은 해당 n번째 웨이퍼를 가진 독립 전환 시퀀스 수. 초기 K장과 후반 안정 구간의 비교는 사전 선언한 K 및 안정 기준을 사용한다.

$$
F_j=\bar y_{j,{\rm first}\ K}-\bar y_{j,{\rm steady}},\qquad
\widehat F_j=\overline{\hat y}_{j,{\rm first}\ K}-\overline{\hat y}_{j,{\rm steady}},
$$

$$
{\rm FWE\ error}_j=F_j-\widehat F_j.
$$

상대 FWE는 안정 평균이 0에 가깝지 않을 때만 100 F_j/ȳ_steady[%]로 보고한다. 안정 평균이 시험 후 정의되더라도 그것은 오직 채점에 사용하며 시험 전 예측에는 쓰지 않는다.

판정 계약(제안):

1. 초기 잔차의 방향과 크기가 반복 시퀀스에 걸쳐 체계적인지 검사한다. 독립 clean/transition sequence를 단위로 paired bootstrap 또는 적절한 군집 분석을 실시한다. 같은 챔버에서 연속 웨이퍼를 독립 표본으로 세지 않는다.
2. 허용 한계 δ_R, δ_D, δ_CD 및 초기 편향 한계를 장비/제품 허용오차와 계측 불확도로 사전에 선언한다. 보편 δ값 not found. 신뢰구간이 0을 배제하고 공학적으로 의미 있는 초기 편향이 반복되면 M0를 해당 시험 범위에서 기각한다.
3. 모델 간 동일 웨이퍼의 loss 차이 Δ_j=mean_n[L(M0)−L(M2)]를 보고한다. 초기 슬롯 및 전체 기간 성능, 정상 구간 악화 여부와 불확도 보정도 함께 평가한다. 시퀀스 수가 적으면 통계적 판정은 보류한다.
4. M0 기각은 M2 자동 승인과 다르다. 벽 상태가 아닌 chuck 온도, 상류 mask 상태, 센서 오염, 전력 전달 및 소재/노출 면적 등의 대안을 통제하거나 별도 모델로 시험한다. M2가 독립 시험에서 초기 편향·오차를 줄이지 못하면 구조/계수 재검토로 돌린다.
5. 물리 상태 관측 z의 예측, 양의 재고 및 보존, 동일 조건 재생, OOD 경보도 통과해야 한다. 특정 BOSCH DOE에서 효과가 검출되지 않으면 효과 없음/검정력 부족을 구별하며 가상의 첫 웨이퍼 결함을 강제 생성하지 않는다.

반증 절차 및 식은 본 보고서의 검증 제안이다. 필요성을 뒷받침하는 관측: https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1116/1.1511216 ; https://doi.org/10.1116/1.4949260 ; https://zenodo.org/records/17122442 .

## 7. 제조 시뮬레이터·공통 물리 엔진 구현 명세

### 7.1 상태 소유권 및 사건 순서

[제안] chamber entity에 wall_state를 보유하고, wafer entity에는 wafer_surface_state와 material_stack을 둔다. 챔버별 서로 다른 상태를 전역 레시피 객체에 공유하지 않는다. CAD의 named face role은 측벽, quartz_window, shield, exposed_chuck 등으로 맵핑한다. 단순 0D 모드는 유효 면적 한 개로 시작하고 균일도 검증 실패 시 영역을 분리한다.

| API / 사건 | 의미 |
|---|---|
| initialize(chamber, maintenance_record) | 교체 부품·습식 세정에 대한 초기 상태 분포, 원점/단위/시간 |
| advance(mode, recipe, wafer, duration_s) | 입력 변화 경계까지 벽 및 열 상태 갱신, 식각 출력 적분 |
| observe(diagnostic, value, timestamp) | 이미 취득된 관측만 이용해 상태 보정; 예측과 별도로 기록 |
| forecast(next_recipe, next_wafer) | 상태 복사본에서 시뮬레이션, 원 챔버 변경 금지 |
| checkpoint()/restore() | 상태·계수 버전·시계·미완료 적분·필터·필요시 난수 상태 보존 |
| assess_readiness() | 예측 품질·불확도·공정 허용 범위, 더미/clean 비용과 구분 |

절차 의사코드(새로 작성한 설명용 코드; 문헌 코드나 실행 검증 완료 코드 아님):

~~~python
def advance(chamber, event, wafer=None):
    # chemistry / mode / power changes split the integration interval
    for seg in event.segments:
        p = calibrated_parameters(chamber.id, seg.recipe, seg.mode)
        assert within_declared_envelope(p, seg, chamber.wall)
        # Each segment updates the persistent wall and thermal state.
        # The integrator must conserve nonnegative inventories.
        wall_new, heat_new, wafer_delta = integrate_coupled(
            chamber.wall, chamber.thermal, wafer, seg, p
        )
        chamber.wall = wall_new
        chamber.thermal = heat_new
        if wafer is not None:
            wafer.apply_material_delta(wafer_delta)
        chamber.time_s += seg.duration_s
    return chamber, wafer
~~~

새 웨이퍼에서만 wafer_surface_state를 초기화한다. process step 경계, clean, pause, 진단, idle을 생략하지 않는다. 고정 tick의 경계 안에 여러 사건이 들어가면 해당 사건 시각에서 분할한다. 특히 cyclic ALE/BOSCH의 개별 pulse는 해당 순서를 보존해야 하며 coarse time step으로 합치려면 별도 cycle map을 검증한다. 근거: https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf ; https://doi.org/10.1116/1.4949260 ; https://zenodo.org/records/17122442 .

### 7.2 시즈닝 완료 판정과 관리 지표

[제안] recipe r의 안정 상태에 도달했는지를 예측 출력의 허용대역과 불확도로 평가한다.

$$
\mathrm{ready}_r=
{\bf1}\{\,\Pr(|Y_{\rm next}-Y_{\rm target}|\leq\delta_r\mid
\mathrm{history},z)\geq 1-\alpha_r\,\}.
$$

Y_next는 다음 생산 웨이퍼 품질 예측, δ_r은 제품별 허용오차, α_r은 사전 합의 위험 확률. 다출력은 공동 확률 또는 사전 선언된 동시 판정으로 계산한다. 실제 통계적 확률이 교정되지 않았으면 ready 확률로 표시하지 않는다. OES 기반 준비 판정과 기준 진단의 근거: https://doi.org/10.1116/1.4865909 ; https://doi.org/10.1016/j.tsf.2006.10.025 .

M1에서 동일 레시피 및 일정 계수일 때 초기 편차 감소만을 목표로 하는 이론적 시간:

$$
t_{\rm req}=\max\left(0,\ \tau\ln\frac{|\theta_0-\theta_\infty|}{\varepsilon_\theta}\right).
$$

ε_θ>0은 무차원 허용 편차이며 초기 편차가 0이면 0으로 정의한다. 이 식을 임의의 더미 장수로 대체하지 않는다. 진단 비용, 생산 시간, 더미 사용 및 세정 비용은 별도 운영 장부에 기록한다. 대기 동안 온도 및 다른 화학 상태가 변하면 단일 이완 해로 준비시간을 계산하는 것은 부적합하다.

### 7.3 필수 단위/회귀/물리 검증

| 시험 | 사전 선언한 통과 기준 |
|---|---|
| Zero exposure | a=b=0에서 θ 유지 |
| Bounds | 0≤θ≤1, θ 합≤1, N≥0 |
| Constant step split | 동일 상수 a,b에 대해 Δt와 여러 substep 해 일치 |
| Wafer swap | wafer_surface 초기화, wall_state 불변 |
| Dry clean | 해당 막 감소, f 변화 별도 처리; 모든 상태 0 강제 금지 |
| A→B→A | 순서가 다른 입력의 지속 상태 차이 허용 |
| Mass balance | 각 원소 단위로 유입−배기−웨이퍼/벽 순저장량과 잔차 대조 |
| Snapshot | 중간 저장·복원 후 동일 사건 입력에 동일 허용오차 내 출력 |
| No look-ahead | 다음 생산 wafer의 OES/계측 사용 차단 |
| M0/M1/M2 comparison | 동결한 시험 시퀀스에서 동일 평가 입력·지표 |
| OOD | 새 화학/재질/운전 영역에서 무근거 확정값 제공 금지 |

정확도 허용오차는 제품 및 수치 적분 요구에 맞춰 결정한다. 이 표는 신규 엔진 테스트 계약으로, 현재 테스트가 실제로 실행되어 통과했다는 의미가 아니다.

## 8. 운영 범위 및 아직 확보하지 못한 증거

본 모델의 최초 적용 대상은 동일 챔버와 한 화학 계열 내에서 반복 식각, 시즈닝, 확인된 세정 레시피를 수행하는 조건으로 제한한다. Cl₂ poly-Si/HBr 계열/탄화불소 ALE/BOSCH는 각각 별도의 화학 프로파일이다. S01의 수치 범위를 다른 장비의 운영 범위로 복사하지 않는다.

운전 범위를 넘는 조건의 예: 표면 재질 변경, 깊은 다층 조성 역전, 국소 박리와 파티클 발생, 심한 창 오염과 전력 전달 변화, 비선형 이온/중성 제한 전이, 압력/유량 범위 밖의 수송 변화, 상류 마스크 및 wafer pattern의 변경, 열과 반응의 미식별 결합. 관련 실제 기작: https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1016/j.tsf.2006.10.025 ; https://doi.org/10.1116/1.581316 .

| 요청한 증거 | 상태 | 처리 |
|---|---|---|
| 실제 측정된 Cl 재결합의 특정 조건별 계수 | found | 측정법·표면 조성과 함께 저장 |
| 보편적 a,b,τ 및 seasoning wafer 수 | not found | 모델 기본 상수로 등록 금지 |
| 동일 챔버의 원시 wall coverage/h + 전체 recipe A/B 시계열 | not found | 자체 계측/공개 데이터 확인 필요 |
| 공개 clean→steady 및 독립 recipe-switch 정답지의 완전한 쌍 | not found | 실제 검증 완료 판정 금지 |
| 공개 컨디셔닝 실험 원자료 | found (Zenodo BOSCH 레코드) | 다운로드·조인·시퀀스 구조 및 라이선스 확인 필요 |
| S01/S02 원 실험·계산의 실행 소스와 원자료 | not found | 원문 추세를 구조 검사에만 사용 |
| 독립 모델 예측 RMSE/잔차/first-wafer rejection 결과 | not found / 미실행 | §6의 검증 계획으로 남김 |
| 장비별 제품 CD·깊이·균일도 허용오차 | not found | 공정 담당 기준 입력 필요 |

## 9. 권고 순위 및 연구 라이브러리 등록

[제안] 1차는 M0/M1 비교와 Cl계 데이터의 clean→steady 반복 실험, 2차는 M2 조성/막/열 상태 및 A↔B 전환, 3차는 영역 분리·gas balance 및 공개 BOSCH 데이터의 화학별 모델 구축으로 진행한다. 단계의 수와 순서는 이번 설계 판단이며 사용자가 지정한 고정 수치가 아니다. 각 레코드는 source_url, authors, year, venue, figure/table, chamber/material/recipe, coefficient_name/unit/definition, measurement_method, measured_vs_fitted_vs_assumed, validity_domain, uncertainty, raw_data_url, license_verified, validation_split, status를 갖도록 한다. 출판사 초록만 확인한 출처는 원문 열람 상태와 분리한다.

최종 채택 판정은 **구조적으로 타당한 연구 후보**까지이다. 소프트웨어 구현, 원자료 피팅, 독립 시퀀스 성능 및 첫 웨이퍼 잔차 기각은 수행되지 않았다. 공개 데이터는 확보 가능한 후보로만 기록했다.

## 10. 최종 권고–근거 URL 매핑

| 권고 ID | 구현/연구 권고 | 근거 URL (전체 주소) | 남은 검증 |
|---|---|---|---|
| R01 | 벽 상태는 장비에 귀속하고 웨이퍼 교체 시 유지 | https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf | snapshot/restore와 swap 회귀 |
| R02 | 단일 피복 증착·제거 ODE와 정확 이산 전이부터 구현 | https://doi.org/10.1116/1.1450578 ; https://doi.org/10.1116/1.2909966 | 독립 a,b/θ 측정 |
| R03 | 지속 퇴적량과 표면 피복을 구별, 식각 응답 부호를 강제하지 않음 | https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1149/1.1578481 | 다층 및 blocking 선택 |
| R04 | dry clean을 연속 제거 사건으로 구현, F 잔류 별도 | https://doi.org/10.1116/1.1479733 ; https://doi.org/10.1016/j.tsf.2006.10.025 | clean endpoint와 잔류량 |
| R05 | 벽 재결합/기체 종수지와 식각 반응 연결 | https://doi.org/10.1088/0963-0252/19/3/034017 ; https://doi.org/10.1116/1.4742322 | 표면별 γ 정의 통일 |
| R06 | 벽·창 열 상태를 화학 상태와 분리 | https://doi.org/10.1116/1.581316 ; https://doi.org/10.1116/1.4949260 | 온도 독립 측정 |
| R07 | 다음 lot 전에 기준 진단 및 이전 로그로 상태 추정 | https://doi.org/10.1016/j.tsf.2006.10.025 ; https://doi.org/10.1116/1.4865909 | sensor bias/교정 |
| R08 | etch rate 이외에 깊이, 선택비, CD 및 공간 균일도를 기록 | https://doi.org/10.1149/1.1578481 ; https://doi.org/10.1116/1.1511216 ; https://zenodo.org/records/17122442 | 분모/좌표 고정 |
| R09 | clean→steady 학습 후 계수 동결, 독립 전환 시퀀스 예측 | https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1116/1.1511216 ; https://doi.org/10.1116/1.4949260 | A↔B 신규 시험 |
| R10 | M0의 초기 체계적 잔차를 기각 근거로 하되 대체 원인 통제 | https://doi.org/10.1116/1.1569921 ; https://doi.org/10.1116/1.581316 | 독립 시퀀스의 편향 CI·공차 |
| R11 | 공개 그림은 추세 검증, 원자료는 Zenodo에서 별도 분석 | https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf ; https://zenodo.org/records/17122442 | 실제 파일 다운로드와 검증 |
| R12 | 레시피·벽 소재·기하별 계수 사용, 범위 밖에는 OOD | https://doi.org/10.1088/0963-0252/19/3/034017 ; https://doi.org/10.1116/1.4949260 ; https://doi.org/10.1116/1.581316 | 장비 간 외부 시험 |
| R13 | 근거별 측정·계산·가정·미확정 상태 분리 | https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1116/1.4742322 ; https://zenodo.org/records/17122442 | 연구 레코드와 실제 모델 테스트 연결 |
