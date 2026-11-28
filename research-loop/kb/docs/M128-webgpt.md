---
id: M128-webgpt
question_id: M128
domain: manufacturing-processes
source: webgpt
title: 도장 층간 플래시오프·세팅의 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_FLASH_A,SENSOR_PAINT_FLASH_B,SENSOR_PAINT_SETTING 행의 공정 모델·실측 연결 한계
---
# M128 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M128 연구 보고서 — 다음 도장 또는 본소성 직전의 잔류 용제량 예측

- 조사일: 2026-11-28
- 대상: 배터리 전극, 금속 부품 도장, 자동차 베이스코트/클리어코트, 접착제·수지 코팅의 플래시 오프(flash-off, 중간 휘발·건조).
- 질문: 습도막 두께, 공기 유속, 용제 휘발성, 체류시간 및 열·환기 조건에서 부품에 남은 용제 질량을 계산하는 최소 물리 모델과 그 검증 근거.
- 조사 방법: 일반 웹 검색으로 표준 발행기관, NIST, 학술지, J-STAGE, 대학 학위논문 저장소 및 저자 공개본을 검색했다. 공개 원문을 열어 방법·표·그림·부록을 확인했다. 일부 출판사 접근 및 PDF 페이지 이미지 조회는 실패하여 확인 가능한 원문 텍스트와 공개 사본을 사용했다. 데이터 파일 미확인, 기기 불확도 미기재, 독립 검증 미실행은 각각 not found 또는 미실행으로 명시한다.
- 판정 기호: **확립** = 보존법칙 또는 해당 재료·실험에서 직접 검증된 현상; **관행** = 표준 계측법이나 제조업체 권고; **논쟁/제한** = 상충하는 관측, 경험적 적합 또는 적용범위 제한; **제안** = 본 보고서의 축약·구현·판정 설계로서 문헌이 그대로 제시한 수치가 아님.

## 0. 결론과 채택 범위

**추천: 기상 물질전달과 도막 내부 물질전달을 결합한 질량보존형 잔류 용제 모델.** 최소 상태는 건조 고형분 질량과 용제별 잔류 질량, 도막 온도이다. 초기에는 표면 증발과 외부 공기의 용제 수용 능력이 지배하고, 농도가 감소하면 표면 고형분 농축 및 내부 확산 저항이 중요해진다. 균질 1상 도막에는 비선형 직렬저항 모델, 공간 농도차가 큰 경우에는 표층/내층 두 구획 또는 두께 방향 유한체적 모델, 다공질 전극에는 임계 용제량 이후 기공 수송 저항을 반영한 별도 모델을 추천한다. 이 분류는 다음 원문의 기작에 근거한 설계 제안이며, 이 모델 자체가 이미 독립 검증되었다는 주장이 아니다.

- Okazaki, Shioda, Masuda, Toei (1974), Journal of Chemical Engineering of Japan 7(2), 99–105: 독립 측정한 PVA–물 확산계수로 수축 및 증발 모델과 건조 실험 비교. https://doi.org/10.1252/jcej.7.99 ; 공개 PDF https://www.jstage.jst.go.jp/article/jcej1968/7/2/7_2_99/_pdf/-char/en
- Saure, Wagner, Schlünder (1998), Surface and Coatings Technology 99, 257–265: PVAc 코팅의 건조 지연과 표층 저항 관측. https://doi.org/10.1016/S0257-8972(97)00565-3
- Domnick, Gruseck, Pulli, Scheibe, Ye, Brinckmann (2011), Chemical Engineering and Processing: Process Intensification 50, 495–502: 자동차 수성 도막 건조 및 후속 핀홀 계측. https://doi.org/10.1016/j.cep.2010.08.021 ; 저자 공개본 https://www.researchgate.net/publication/251538907_Investigations_of_the_drying_process_of_a_water_based_paint_film_for_automotive_applications
- Bryntesen, Kahrom, Lamb, Tolstorebrov, Burheim (2023), Batteries 9(2), 96: NMP 전극 건조 속도와 품질 실험. https://doi.org/10.3390/batteries9020096

**중요한 제한:** 잔류 용제량을 계산하는 모델과 도장 결함을 예측하는 모델은 별도로 검증해야 한다. Domnick 등의 핀홀 연구에서는 플래시 오프 종료 잔류 물·용제량만으로 핀홀을 설명한다는 가설이 확인되지 않았다. 분무 기포 등 대체 설명이 존재한다. 따라서 용제 질량 하나로 보편적인 불량확률을 결정하지 않는다. https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.1016/j.porgcoat.2016.07.002

**채택 판정:** 질량보존 구조는 채택 권고; 모든 재료에 공통 적용할 수 있는 계수, 보편 잔류용제 허용치, 공통 핀홀 임계치는 not found. 아래 공개 사례를 이용한 실제 계산·블라인드 비교는 아직 미실행이다.

## 1. (a) 공정 경계와 측정 계약

### 1.1 경계 정의

제안하는 시작 시각 t=0은 분무/롤/슬롯다이 도포가 끝나 실제로 부품에 남은 습도막을 계량하는 순간이다. 도포 중 비산·증발·이송 손실은 상류 단계에서 반영한다. 종료 t_f는 다음 코팅이 닿기 직전 또는 본소성 진입 직전이다. 적재 대기, 컨베이어 이동, 정지, 냉각 및 중간 예열을 모두 시간 이력에 포함한다. 다음 도포 시에는 이전 층의 잔류 용제를 삭제하지 않고 다음 모델로 전달한다. 실제 자동차 베이스코트의 물리 건조 후 클리어코트 도포 및 공동 경화 사례는 Domnick et al. (2011) §1–2에 있다. https://doi.org/10.1016/j.cep.2010.08.021

가정: 기본 모델은 불투과 기판 위 평탄한 얇은 도막, 한쪽 노출, 도막에서 비휘발 성분의 질량 불변, 경화반응·분해·흡수·흘러내림이 무시 가능한 구간이다. 기판이 흡수성이거나 양면 노출이면 별도 플럭스 경계가 필요하다. 이는 Okazaki et al. (1974) §3의 일차원 건조 가정 및 Alsoy & Duda (1998), Drying Technology 16, 15–44의 단층 이성분 건조 모델을 축약한 것이다. https://doi.org/10.1252/jcej.7.99 ; https://doi.org/10.1080/07373939808917390

### 1.2 입력 계측표

| 입력/상태 | 단위 | 추천 계측 및 기록 | 근거 URL |
|---|---|---|---|
| 실제 노출 면적 A, 유동 방향 길이 L | m², m | CAD 면별 면적 및 실제 쿠폰 치수; 앞·뒤·차폐면 분리 | https://doi.org/10.1016/j.cep.2010.08.021 |
| 초기 습도막 두께 h_0 | m, 기록은 µm 가능 | 도포 직후 여러 지점에서 노치 게이지 또는 더 정밀한 방식, 측정 시각/위치 포함. ASTM D4414-25 절차 A의 명시 범위 3–2000 µm, B 25–2500 µm. 정밀 계측에는 D1212 계열을 검토. 노치 간격은 곧 측정 불확도 전체가 아니다. | https://store.astm.org/standards/d4414 |
| 초기 혼합물 질량과 고형분 질량분율 w_p | kg, kg/kg | 기판 공질량·도포 직후 질량, 별도 시료 비휘발분 시험; ASTM D2369-24의 조건 110±5°C, 60분은 시험 정의이지 생산 플래시 조건이 아니다. | https://store.astm.org/d2369-24.html |
| 초기 용제별 w_i, 밀도 ρ_i | kg/kg, kg/m³ | 배합 기록, 성분별 GC 및 물 함량 분석, 밀도는 해당 온도에서 독립 계측. 질량비와 부피비는 구분. | https://doi.org/10.1016/j.cep.2010.08.021 |
| 도막/부품 온도 T_f, 기상 온도 T_g | K | 부품 열전대 또는 방사율을 교정한 IR, 기상과 부품 온도를 각각 로그 | https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.3390/batteries9020096 |
| 국소 외부 유속 u, 환기 유량 Q | m/s, m³/s | 열선/베인 풍속계로 부품 위치의 유속 분포, 배기/순환 유량계; 노즐 출구 유속과 표면 인접 외부 유속을 구별 | https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.3390/batteries9020096 |
| 압력 P, 용제별 유입/공간 농도 c_g,i | Pa, kg/m³ | 압력, 가스 샘플링·GC/교정된 VOC 계기; 물은 이슬점 또는 RH와 T_g로 환산, 유기용제의 농도를 RH로 대체 금지 | https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.1002/ente.202401146 |
| 순수 증기압 p_sat,i 및 활성도 a_i | Pa, 무차원 | 순수 용제 증기압 자료(NIST), 용액은 독립 평형 흡착/탈착 또는 기액평형 자료. 상대 증발속도만으로 도막 확산계수를 정하지 않음 | https://webbook.nist.gov/cgi/cbook.cgi?ID=C108883&Type=ANTOINE ; https://doi.org/10.1016/j.cep.2010.08.021 |
| 체류시간 t_f | s | 도포종료, 진입, 배출, 다음 도포/소성 시작 타임스탬프. 일정 이송만 가정하면 구간 길이/속도; 정지 시 실제 시계 누적 | https://doi.org/10.1016/j.cep.2010.08.021 |
| 무게 변화 m(t), 건조 기준 m_p, 성분별 잔류량 | kg | 기판 공질량 차감, 시간연속 저울/TGA, 성분별 추출·GC; 시료 이송 지연과 공기 부력/진동 보정 기록 | https://doi.org/10.1252/jcej.7.99 ; https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.3390/batteries9020096 |
| 최종 결함 | 개/m², 면적%, 등급 | 표면 촬영, 핀홀 계수, 기포·층간 박리 구별, 필요시 단면 관찰/테이프 시험 | https://doi.org/10.1016/j.cep.2010.08.021 ; https://store.astm.org/standards/d3359 |

유속 센서의 기종별 불확도·기판 형상별 보편 변환식: not found. 장비별 교정 성적서와 국소 유동 지도를 취득한다. 공정 명목 설정값만 저장해서는 열·물질전달 경계의 실측을 대신하지 못한다.

ASTM D1640/D1640M-14(2022) 건조·경화·도막 형성 시험은 표면의 건조 상태 비교에 사용할 수 있으나 잔류 용제의 정량 분석을 대신하지 않는다. https://store.astm.org/d1640_d1640m-14r22.html . ASTM D3539-11(Shell thin-film evaporometer)은 2015년 철회되고 대체 표준이 명시되지 않았다. 과거 저점도 액체의 상대 휘발성 시험법이지 유효한 현행 합격규격으로 취급하지 않는다. https://store.astm.org/d3539-11.html

### 1.3 상태량과 분모

다음은 구현용 정의 및 질량보존에서의 유도다. 전극의 건조 고형분 기준 X와 면적당 건조 속도 정의는 Bryntesen et al. (2023) Eq.(1)과 일치한다. https://doi.org/10.3390/batteries9020096

$$
m_0=\rho_{\rm wet} A h_0,\quad m_p=w_p m_0,\quad
m_{i,0}=w_{i,0}m_0,\quad w_p+\sum_i w_{i,0}=1.
$$

여기서 m_0은 기판 제외 초기 습도막 질량[kg], m_p는 비휘발 고형분[kg], m_i는 용제 i 질량[kg], w는 초기 혼합물 질량분율이다. 실측 m_0이 있으면 두께·밀도 환산보다 우선 사용하고 두 값을 교차 확인한다.

$$
m_s=\sum_i m_i,\quad
q_i=m_i/A,\quad X_i=m_i/m_p,\quad
R_i=100m_i/m_{i,0},\quad
w_s=\frac{m_s}{m_p+m_s}.
$$

- q_i: 면적당 잔류량[kg/m²], 표시 g/m² = 1000 q_i.
- X_i: 건조 고형분 기준 잔류량[kg/kg]; R_i: 초기 용제 기준 잔류율[%]; w_s: 현재 도막 전체 기준 질량분율. 분모가 다르므로 혼용 금지.
- 전체 잔류율 R_s=100m_s/m_s(0); 제거율=100−R_s. 초기 질량이 0이면 R_i는 정의하지 않는다.
- 측정에서 m_s(t)=m_{\rm coupon}(t)−m_{\rm bare}−m_p. 이 식은 기판과 고형분 질량이 변하지 않는 경우에만 유효하다.
- 단위면적 증발 플럭스 J_i=−(1/A)dm_i/dt=−(m_p/A)dX_i/dt [kg/(m²·s)]. 건조 진행 중 양수. 하나의 총 질량곡선으로 다성분 m_i 각각을 유일하게 복원할 수는 없다(관측 방정식의 미지수 개수에 따른 수학적 결론).

## 2. (b) 지배 방정식과 축약 모델

### 2.1 기상 경계: 증발 구동력

확립된 물질전달 및 기액평형을 이용한 구현식. Domnick et al. (2011) Eq.(3), Appendix A; NMP 모델의 증기압차 형태는 Modeling and Optimizing the Drying Process of Electrode Manufacturing for Lithium-Ion Batteries, Energy Technology, DOI https://doi.org/10.1002/ente.202401146 Eq.(12) 참조. 후자는 접근 가능한 식을 확인했지만 저자 전체와 독립 계수 검증 여부는 not found.

$$
p_i^*=a_i(\mathbf w,T_f)p_{{\rm sat},i}(T_f),\qquad
c_i^*=\frac{M_i p_i^*}{R_gT_f},\qquad
c_{g,i}=\frac{M_i p_{g,i}}{R_gT_g}.
$$

$$
J_{g,i}=k_{g,i}(c_i^*-c_{g,i}).
$$

p_i^*는 계면 평형 분압[Pa], p_sat은 순수 성분 포화 증기압[Pa], a_i는 활성도[1], M_i는 몰질량[kg/mol], R_g=8.314462618 J/(mol·K), T는 절대온도[K], c는 기체 질량농도[kg/m³], k_g는 기상 농도차 기준 물질전달계수[m/s]. R_g 값의 표준 출처: https://physics.nist.gov/cgi-bin/cuu/Value?r . 온도차가 큰 경우 공통 기준 온도 및 농도 표현의 일관성을 검증한다. 희박 증기·저압력변화의 기막 근사이며 고증기분율에서는 Stefan 흐름 등 보정이 필요하다(기체 전달 모델 교체 권고).

증기압은 Antoine 식(계수의 압력·온도 단위를 반드시 보존):
$$
\log_{10}(p_{\rm sat}/{\rm bar})=A_{\rm An}-B_{\rm An}/(T+C_{\rm An}).
$$

예: 톨루엔은 NIST가 Pitzer & Scott (1943) 자료에 대해 제시한 A=4.14157, B=1377.578, C=−50.507, 273–323 K의 계수를 사용할 수 있다. 출력 bar를 Pa로 바꾸려면 10^5를 곱한다. 이는 순수 톨루엔 자료로서 수지 내부 활성도가 아니다. https://webbook.nist.gov/cgi/cbook.cgi?ID=C108883&Type=ANTOINE

평형은 이성분 고분자 용액에 대해 Flory–Huggins 활성도 또는 실측 표 a_i(X,T)를 사용한다. 순수 용제 a_i=1 가정은 습윤 표면의 초기 근사일 뿐이다. 자동차 물/부틸글리콜/PUR 3성분은 Domnick et al. Appendix A.2의 상호작용 모델처럼 혼합물의 비이상성을 고려할 수 있다. https://doi.org/10.1016/j.cep.2010.08.021

### 2.2 공기 유속과 기막 계수

평판을 따라 흐르는 층류 강제대류에서 면평균 상관식을 후보로 사용한다.

$$
Re_L=\frac{uL}{\nu_g},\quad Sc=\frac{\nu_g}{D_{g,i}},
\quad Sh_L=\frac{k_{g,i}L}{D_{g,i}}
=0.664 Re_L^{1/2}Sc^{1/3}.
$$

u[m/s], L[m], ν_g[m²/s], D_g,i는 공기 중 용제의 이성분 확산계수[m²/s]. 세 무차원 수는 각각 관성/점성, 운동량/물질확산, 대류/확산 비를 나타낸다. Singh & Heldman, Introduction to Food Engineering, 4th ed., §10.1.3 Eq.(10.32)는 Re_L<5×10^5 및 Sc≥0.6 조건을 명시한다. https://essentialoil.wu.ac.th/wp-content/uploads/2019/07/Introduction-to-Food-Engineering-Fourth-Edition.pdf . Perry's Chemical Engineers' Handbook 7th ed., Section 5는 다른 유동형상 및 천이/난류 상관식을 제공한다. https://schneider.cheme.cmu.edu/Files/Perry%27s%20Chemical%20Engineers%27%20Handbook%207th%20Edition/5.%20Heat%20and%20Mass%20Transfer.pdf

권고: 평판 상관식은 제트 충돌, 복잡 형상, 차폐, 재순환에 그대로 사용하지 않는다. 실장치에서 순수 용제 또는 알려진 활성도의 얇은 액막을 같은 유동 조건으로 증발시키고 k_g=J/(c^*−c_g)를 독립 추정한다. 온도, 실제 노출 면적 및 주위 농도를 동시에 측정하고 낮은 유속에서는 자연대류 여부도 평가한다. Domnick et al. (2011) Fig.5–6의 국소 제트 유동이 이 분리의 필요성을 뒷받침한다. https://doi.org/10.1016/j.cep.2010.08.021

### 2.3 내부 확산과 표층 저항

확립된 기준은 Fick 확산과 이동 경계 질량수지이다. 한 성분의 단순한 형태:
$$
\frac{\partial C_i}{\partial t}+
\frac{\partial (v C_i)}{\partial z}
=\frac{\partial}{\partial z}\left(D_i(\mathbf C,T_f)
\frac{\partial C_i}{\partial z}\right).
$$
C_i는 도막 단위 현재 부피당 용제 질량[kg/m³], z는 기판부터 표면까지의 거리[m], v는 수축 등에 따른 내부 기준 속도[m/s], D_i는 유효 상호확산계수[m²/s]. 비투과 기판 z=0에서 순 플럭스 0. 움직이는 표면 z=h(t)에서는
$$
[vC_i-D_i\partial_z C_i]_{h}-C_i(h)\dot h=J_{g,i}.
$$
따라서 d(A∫_0^h C_i dz)/dt=−AJ_g,i. 비휘발 고형분은 표면을 통과하지 않는다. 이 식은 보존형 표현의 유도이며, 실제 다성분·비이상계에는 상호확산행렬 및 수축 기준이 필요하다. Okazaki et al. (1974) Eqs.(9),(29)–(45); Alsoy & Duda (1998). https://doi.org/10.1252/jcej.7.99 ; https://doi.org/10.1080/07373939808917390

**추천 축약 A — 직렬저항 모델(준정상 표층):**
$$
J_i=\frac{C_{b,i}-C_{{\rm eq},i}}
{\delta/D_{{\rm skin},i}+1/(H_i k_{g,i})},\qquad
C_{{\rm eq},i}=c_{g,i}/H_i.
$$
여기서 C_b,i는 내부 대표 농도[kg/m³], δ는 표층 또는 유효 확산길이[m], D_skin,i[m²/s], H_i=c_i^*/C_{s,i}는 선형화한 기상/액상 농도 분배계수[1], C_eq,i는 벌크 기체와 평형인 액상 농도[kg/m³]. 위 식은 J=D_skin(C_b−C_s)/δ=k_g(H C_s−c_g)를 연립해 얻은 본 보고서의 축약식이다. 저항의 단위는 s/m이고 농도 기준을 일치시켰다. a_i가 비선형이면 해당 직선식을 무리하게 외삽하지 말고 다음 스칼라 경계식을 수치적으로 푼다.
$$
J_i=\frac{D_{{\rm skin},i}}{\delta}(C_{b,i}-C_{s,i})
=k_{g,i}\left[\frac{M_i a_i(C_s,T_f)p_{{\rm sat},i}(T_f)}{R_gT_f}-c_{g,i}\right].
$$
δ=0인 경우 내부 저항 항을 제거해 기막식만 사용한다. 표층을 물리적으로 관측하지 못했다면 δ/D_skin은 유효 저항으로만 식별하고 두 파라미터를 개별 측정값처럼 보고하지 않는다. 근거: Saure et al. (1998) 및 Börnhorst et al. (2020), Polymer 200, 122595. https://doi.org/10.1016/S0257-8972(97)00565-3 ; https://doi.org/10.1016/j.polymer.2020.122595

**추천 축약 B — 표층·내층 두 구획(시간 이력 유지):**

두 구획에 각각 용제 질량 m_b,i, m_l,i 및 비휘발 고형분을 저장한다. 두께는 각 구획의 부피/면적으로 산정한다. 농도는 C_b,i=m_b,i/V_b, C_l,i=m_l,i/V_l. 유효 길이 ℓ[m]는 두 구획의 농도 중심간 거리로 정의한다.
$$
J_{bl,i}=\frac{D_{{\rm eff},i}(C_{b,i}-C_{l,i})}{\ell},
\quad J_{g,i}=k_{g,i}(c_i^*(C_l,T_f)-c_{g,i}),
$$
$$
\dot m_{b,i}=-AJ_{bl,i},\qquad
\dot m_{l,i}=A(J_{bl,i}-J_{g,i}).
$$
표층이 건조되어도 내부 용제가 유지되며, 두 구획 내부 교환은 전체 수지에서 상쇄된다. 초기 균일 혼합 상태에서 구획별 고형분량에 비례해 용제량을 초기화한다. 표층 분할과 D_eff 농도 의존성은 독립 자료 및 여러 두께 조건을 통해 검증해야 한다. 수축이 큰 실제 층은 이동 격자 또는 고형분 기준 좌표가 더 적합하다. 이것은 문헌 PDE에서 유도한 구현 제안이며, 두 구획만으로 모든 공간 분포가 재현된다는 근거는 not found. https://doi.org/10.1252/jcej.7.99 ; https://doi.org/10.1016/j.polymer.2020.122595

### 2.4 더 저렴한 기준 모델과 기작 판별

한쪽 노출, 고정 두께 h, 일정 D, 처음 균일 농도, 표면 농도 즉시 일정 평형값, 기판 불투과 조건의 확산 방정식 고유모드 해(직접 유도):
$$
\frac{m_s(t)-m_{\rm eq}}{m_s(0)-m_{\rm eq}}
=\frac{8}{\pi^2}\sum_{n=0}^{\infty}\frac{1}{(2n+1)^2}
\exp\left[-\frac{(2n+1)^2\pi^2Dt}{4h^2}\right].
$$
D[m²/s], h[m], t[s], m_eq[kg]. 후기 첫 항 시간상수 τ=4h²/(π²D). 단일 지수는 후기 근사이고 t=0부터 적용하면 초기값 및 초기 플럭스가 맞지 않는다. Kadoura (2011) 학위논문, University of Toronto, Ch.5, Eq.(5.5)–(5.11), 및 Kadoura, Saranjam, Chandra, Fan (2016), Progress in Organic Coatings 99, 452–462는 유사한 일차원 휘발분 확산 모델을 적용했다. https://www.collectionscanada.gc.ca/obj/thesescanada/vol2/OTU/TC-OTU-30650.pdf ; https://doi.org/10.1016/j.porgcoat.2016.07.002

다음 무차원 진단값을 기록한다(정의 및 물리적 비교를 위한 제안):
$$
Bi_m=\frac{H k_g h}{D},\quad
Pe_{\rm dry}=\frac{(J/\rho_s)h}{D},\quad
Fo=\frac{Dt}{h^2}.
$$
ρ_s는 해당 용제의 액체 밀도[kg/m³], J/ρ_s는 등가 계면 후퇴 속도[m/s]. Bi_m은 외부와 내부 전달능력 비교, Pe_dry는 건조에 의한 농축 시간과 내부 확산 시간 비교, Fo는 확산 진행 정도. Bi_m≪1이면 내부 농도 균일 가정의 후보, Bi_m≫1 또는 Pe_dry≫1이면 표면 농도 저하를 따로 추적하는 후보. 수치상 0.1, 10 같은 경계는 엔진 진단용 가설로만 두고 재료별 검증한다. 특히 D는 용제 확산계수이고 전극 바인더 이동에 쓰이는 바인더 확산계수와 다르다. 근거: Alsoy & Duda (1998); Modeling the drying of polymer coatings, Soft Matter (2022), https://doi.org/10.1039/D1SM01343B ; Bryntesen et al. (2023), https://doi.org/10.3390/batteries9020096

다공질 전극 전용의 최소 경험식 후보:
$$
J=J_{\rm const}(T_f,u,c_g)\begin{cases}
1& X\ge X_c\\
[(X-X_{\rm eq})/(X_c-X_{\rm eq})]^n & X_{\rm eq}<X<X_c\\
0 & X\le X_{\rm eq}
\end{cases}.
$$
X는 건조 고형분 기준 용제량[kg/kg], X_c는 감률 건조 전환 기준[kg/kg], X_eq는 평형값, n은 무차원 경험계수. 이는 연속성을 가진 제안이며 보편 n은 not found. 실제 전극에서는 모세관 공급과 기공 내 기상 확산이 관여하므로 치밀 수지 표층의 D_skin을 그대로 쓰지 않는다. Bryntesen et al. (2023) Fig.1, Fig.4, Table 5; Susarla, Ahmed, Dees (2018), Journal of Power Sources 378, 660–670. https://doi.org/10.3390/batteries9020096 ; https://doi.org/10.1016/j.jpowsour.2018.01.007

### 2.5 에너지 및 환기 유틸리티와 결합

제안하는 집중열용량 수지:
$$
C_{\rm th}\dot T_f=h_T A(T_g-T_f)+\dot Q_{\rm rad}+\dot Q_{\rm contact}-A\sum_i J_i\Delta H_{{\rm vap},i}.
$$
C_th는 부품과 도막의 열용량[J/K], h_T[W/(m²·K)], Q̇[W], ΔH_vap,i[J/kg]. 부품 내부 온도 구배가 크면 기존 열네트워크의 표면 노드와 결합한다. 실제 측정 T_f(t)를 입력할 때는 열모델을 별도로 검증하며 기상 설정온도를 그대로 대입하지 않는다. 근거: Domnick et al. (2011) Eq.(2); Alsoy & Duda (1998); https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.1080/07373939808917390

완전 혼합 건조기 제어체적의 용제 보존식(제안, 정적 부피·유입/유출 동일 가정):
$$
V_g\dot c_{g,i}=\sum_j A_jJ_{j,i}+Q_{\rm in}c_{{\rm in},i}-Q_{\rm out}c_{g,i}-\dot m_{{\rm recovery},i}.
$$
V_g[m³], Q[m³/s], j는 부품/면, 회수율 항[kg/s]. 순환유량과 신선 공기·배기 유량을 혼동하지 않는다. fan power의 물리적 추정은 P_fan=Δp Q/η[W] (Δp[Pa], η[1]), 전력계 실측을 우선한다. 전력 적산 E=∫P dt [J], 3.6×10^6 J/kWh로 환산한다. 건조·회수 에너지의 문헌 근거: Susarla et al. (2018), https://doi.org/10.1016/j.jpowsour.2018.01.007 . 이 공통 수지는 자체 설계이며 장치별 효율 및 국소 유속 상관을 검증해야 한다. 안전 인터록/가연성 농도 제어를 본 축약 모델로 대체하지 않는다.

## 3. (c) 계수 근거와 적용 범위

다음 값은 다른 재료로 일반화할 수 있는 상수 범위가 아니라, **출처별 실험 조건과 계수 종류를 함께 보관할 실측 또는 적합 사례**이다.

| 물질/모델 | 수치와 조건 | 계수의 성격 및 한계 | 출처 |
|---|---|---|---|
| PVA–물 | 25°C, PVA 질량분율 약 0.37–0.71에서 D 약 8×10^-12–6×10^-11 m²/s (Fig.9의 점/곡선을 눈대중 판독, 원 단위 cm²/s에서 ×10^-4) | 독립 농도 분포 관측으로 산출한 중간 농도 상호확산계수. 전체 범위는 Fig.16 및 Appendix 사용. | Okazaki et al. (1974), p.101 Fig.9, https://doi.org/10.1252/jcej.7.99 ; https://www.jstage.jst.go.jp/article/jcej1968/7/2/7_2_99/_pdf/-char/en |
| PVA–물 | 저농도 PVA 0.15–0.30, 25/35°C에서 활성화에너지 약 5.6 kcal/mol; 고농도 PVA에서는 약 7.3 kcal/mol(각각 약 23.4, 30.5 kJ/mol로 환산) | 저농도 미세간섭, 고농도 탈착. 논문의 계산은 7.3 kcal/mol 사용; 모든 농도에서 정확하다는 의미 아님. | Okazaki et al. (1974), §1.1–1.3, §3, https://doi.org/10.1252/jcej.7.99 |
| PVAc–메탄올/벤젠 | 25, 40°C, 표면 평행 공기 0.05–0.70 m/s | FTIR 건조 측정. 건조시간의 두께 제곱 의존 및 내부 장벽 관측. 원문 계수 표의 개별 숫자와 불확도: not found. | Saure et al. (1998), https://doi.org/10.1016/S0257-8972(97)00565-3 |
| PVAc–톨루엔 나노막 | 수 µm부터 20 nm 미만까지의 QCM 방법으로 10^-18 m²/s 차수까지 접근 가능 | 측정 접근 가능 규모이지 전 농도에서 D가 그 값이라는 뜻 아님. 논문의 Table 1 전체 값/공분산: not found(출판사 접근 제한). | Börnhorst, Frankenhauser, Scharfer, Schabel (2020), Polymer, https://doi.org/10.1016/j.polymer.2020.122595 |
| 자동차 페인트의 총 휘발분 | D_v=1.5×10^-12 m²/s (2016 논문 초록) | 질량감소에 맞춘 유효 확산계수로 독립 계수 아님. | Kadoura et al. (2016), https://doi.org/10.1016/j.porgcoat.2016.07.002 |
| 관련 자동차 페인트 학위논문 | D_v=1.5×10^-11 m²/s; 추정 공기 중 D_a=8.1×10^-6 m²/s; 분무 막 h_0=150±25 µm (Fig.5.14) | Ch.5.3.3의 시행착오 적합치. 논문 초록과 10배 차이; 동일 재료/조건인지 및 개정 경위는 not found. 두 값을 합쳐 보편 범위로 쓰지 않는다. | Kadoura (2011), pp.79–83, https://www.collectionscanada.gc.ca/obj/thesescanada/vol2/OTU/TC-OTU-30650.pdf |
| 물/부틸글리콜/PUR | Appendix A.2의 Flory–Huggins 계수 1.19, −0.113, −1.9375 (물–부틸글리콜, 물–PUR, 부틸글리콜–PUR 순) | 해당 모델 페인트의 조합값. A.3은 부유 액적 기반 농도·온도별 D 상관식을 제공하나 공개 텍스트 수식의 지수/단위 깨짐 및 측정범위/오차 확인 부족으로 재현식 확정 보류. | Domnick et al. (2011), Appendix A, https://doi.org/10.1016/j.cep.2010.08.021 ; https://www.researchgate.net/publication/251538907_Investigations_of_the_drying_process_of_a_water_based_paint_film_for_automotive_applications |
| NMC–NMP 전극 | J_const=0.39–2.93×10^-4 kg/(m²·s), X_c=0.27–0.51 kg/kg, 50/100°C, 0.5/1 m/s | 직접 건조곡선의 기울기/전환점. k_g나 D 자체는 아니다. 상세 Table 5 아래. | Bryntesen et al. (2023), https://doi.org/10.3390/batteries9020096 |
| 물/NMP 전극의 전달계수 | 물 10.0–18.8 cm/s, NMP 0.2–0.6 cm/s; 60/90/125°C, wet gap 400/750 µm | 논문 Table 1의 속도 단위 열만 인용(각각 0.100–0.188, 0.002–0.006 m/s). 실제 막두께와 코터 간극은 다름. 계수의 독립 측정법/구동력 기준 전체·불확도는 not found; 직접 본 모델 k_g에 이식 금지. | Mechanical and Electrochemical Implications of Drying Temperature on Lithium-Ion Battery Electrodes, Batteries & Supercaps, DOI https://doi.org/10.1002/batt.202400113 (저자·연도 상세 및 원문 접근 미확인) |

D(T) 모델의 Arrhenius 형태는 다음과 같이 기준 온도에 고정한다(Okazaki et al. §3의 응용):
$$
D(X,T)=D(X,T_{\rm ref})\exp\left[-\frac{E_a}{R_g}\left(\frac1T-\frac1{T_{\rm ref}}\right)\right].
$$
E_a[J/mol], 온도[K]. 농도에 대한 D의 급격한 변화를 별도 함수로 보존한다. 검증된 온도 범위를 넘어 외삽하지 않는다. https://doi.org/10.1252/jcej.7.99

**계수 식별 순서(제안):** ① 순수/알려진 조성 액막으로 기상 k_g, ② 평형 증기압 또는 흡착으로 a_i, ③ 별도 확산 실험으로 D(X,T), ④ 여러 두께의 건조곡선으로 축약 저항과 검증, ⑤ 독립 후속 도장 실험으로 결함 모델. 총 질량 곡선 하나를 동시에 모두 적합하면 직렬저항의 합만 식별될 수 있다. 이는 2.3 식에서 바로 유도되는 구조적 식별 문제다. QCM/FTIR/농도분포 방법의 문헌: https://doi.org/10.1016/j.polymer.2020.122595 ; https://doi.org/10.1016/S0257-8972(97)00565-3 ; https://doi.org/10.1252/jcej.7.99

### 3.1 작동영역과 실패 조건

| 영역/징후 | 판단과 대체 방안 | 근거 |
|---|---|---|
| 낮은 내부저항, 충분한 액상 공급 | 기막 또는 일정속도 모델 사용 후보; 변화한 T,u,c_g를 매 스텝 반영 | https://doi.org/10.1252/jcej.7.99 ; https://doi.org/10.3390/batteries9020096 |
| 농축, 유리화/겔화, 표면 스킨 | 상수 D와 균일농도 모델 중단; 농도 의존 D 또는 표층 상태 도입 | https://doi.org/10.1016/S0257-8972(97)00565-3 ; https://doi.org/10.1039/D1SM01343B |
| 초박막·고분자 완화/기판 영향 | PVAc에서 관측한 두께 독립 D를 보편화 금지. Börnhorst, Scharfer, Schabel (2021), Langmuir 37, 6022–6031의 PVP/메탄올은 완화 제한, PIB/톨루엔은 기판 인접 약 5 nm 영역의 영향이 관측됨. | https://doi.org/10.1021/acs.langmuir.1c00641 |
| 다공 전극·기공 비움 | 액상 확산만 사용하지 말고 모세관/기공저항 별도 분기 | https://doi.org/10.1002/ente.201900722 ; https://doi.org/10.3390/batteries9020096 |
| 증발 중 용제 조성 변화 또는 재도장 시 재용해 | 용제별 상태량과 층간 전달; 총 VOC만 사용한 단일 계수 모델은 정량 성분 검증 불가 | https://doi.org/10.1016/j.cep.2010.08.021 |
| 제트 충돌·곡면·차폐·가변 환기 | 평판 유속 상관식의 외삽 금지; 표면별 실측 k_g/유동해석 | https://doi.org/10.1016/j.cep.2010.08.021 |
| 반응·부피 수축·기포·흘러내림·열분해·응축 | 고형분 보존의 가정 위반이면 질량원·열원 및 상변화/기판 흡수 모델 추가. 단순 증발 전용 모델로 불량을 확정 금지. | https://doi.org/10.1016/j.porgcoat.2016.07.002 ; https://doi.org/10.1016/j.ces.2016.02.022 ; https://store.astm.org/d2369-24.html |

Domnick et al. §2의 해당 강제 플래시 오프 연구 범위는 공기 40–80°C, 절대습도 6–16 g/kg, 노즐 6–20 m/s, 건조막 10–25 µm(습도막 약 50–125 µm). DOE Table 2에는 일부 명목 범위 밖 습도 값도 존재한다. 저온/낮은 노즐 속도에서 계산 오차가 더 컸다는 보고를 근거로 해당 범위조차 균일한 정확도 보장으로 해석하지 않는다. https://doi.org/10.1016/j.cep.2010.08.021

전 산업 공통 최대/최소 막두께, 최적 플래시 시간, 안전한 잔류 농도 및 스킨 전환 임계값: not found.

## 4. (d) 공개 질량감소 곡선 및 후속 결함 자료

### 4.1 공개 검증 자료 목록

| ID, 원문 | 공개 위치/측정 대상 | 불확도 및 데이터 접근 |
|---|---|---|
| D1 Okazaki et al. (1974), JCEJ 7, 99–105 | Table 1 조건, Fig.9 및 Fig.16 확산계수, Fig.13 p.103 시간별 도막 질량·온도(Run 117), Fig.14 각 두께의 건조속도, Fig.17은 계산 농도분포 | §2 p.102 칭량 오차 ±10 mg, 열절연 제어 온도차 ±0.1°C(온도계 정확도 자체와 다름). CSV/개별 점의 교정성적서 not found. 그림의 실측 점을 디지타이즈. https://www.jstage.jst.go.jp/article/jcej1968/7/2/7_2_99/_pdf/-char/en |
| D2 Domnick et al. (2011), CE&P 50, 495–502 | pp.499–500 Figs.7–9 온도 및 paint mass[g] 시간곡선(v8, v208, v217); Fig.10 최종 경화 핀홀의 3D 계측, Table 2 DOE 핀홀 밀도, Fig.11 측정 대 계산 | Fig.7에 대표 온도 표준편차 표시; 저울·GC·IR·핀홀 계수의 개별 기기 불확도 not found. 모델-관측 표준편차 35/m²는 계측 정확도 아님. CSV 및 시편별 잔류-핀홀 완전 매칭표 not found. https://www.researchgate.net/publication/251538907_Investigations_of_the_drying_process_of_a_water_based_paint_film_for_automotive_applications ; https://doi.org/10.1016/j.cep.2010.08.021 |
| D3 Bryntesen et al. (2023), Batteries 9, 96 | Fig.4 p.9 V1T100 NMP 질량감소/건조속도, Table 2 조건, Table 3 막두께, Table 5 속도·임계량·균열 면적%, Fig.5 및 Appendix Fig.A1 SEM | §2.2 Mettler PM1200 저울, T형 열전대, Alicat 유량계; 기기별 교정 불확도 not found. Table 5는 반복 실험 표준편차로 해석(§2.6), 단일점의 저울 오차가 아님. 시계열 CSV not found. https://www.mdpi.com/2313-0105/9/2/96 ; https://mdpi-res.com/d_attachment/batteries/batteries-09-00096/article_deploy/batteries-09-00096.pdf?version=1675078542 |
| D4 Kadoura (2011), Toronto 학위논문 | Ch.5 Fig.5.2(접시 도포 질량 플럭스), 5.4(분무 질량 플럭스), 5.12/5.14(측정 대 계산), Ch.6 Fig.6.1 pp.87–89 플래시 시간별 경화 기포 사진 | §5.2 저울 분해능 0.1 mg, Fig.5.2 질량 측정오차 2% 및 반복 플럭스 2% 이내; 분무별 전체 불확도/기포 수 원자료 not found. https://www.collectionscanada.gc.ca/obj/thesescanada/vol2/OTU/TC-OTU-30650.pdf |
| D5 Börnhorst et al. (2020), Polymer 200, 122595 | QCM 중량곡선, 모델 계수 Table 1(출판사 일부 접근) | 초록상 질량분율 0.01% 차수 변화와 시간당 0.1 nm 차수 두께 변화 검출. 분해능 진술이지 교정된 절대 정확도 아님. 접근 가능한 원시 파일 not found. https://doi.org/10.1016/j.polymer.2020.122595 ; https://publikationen.bibliothek.kit.edu/en/1000119641 |

D4는 질량 자체 대신 플럭스 곡선이므로 적분하려면 실제 초기 질량과 t=0 이송 지연이 필요하다. D1/D2/D3의 그림 실측선과 논문 계산선은 별도 컬럼으로 저장한다. 본 조사에서는 그림의 모든 점을 추출하거나 데이터셋을 생성하지 않았다.

### 4.2 배터리 전극의 정량 보조 데이터

Bryntesen et al. (2023) Table 5의 대표 수치를 그대로 수치 단위에 맞게 정리하였다. 속도 열은 10^-4 kg/(m²·s) 단위, X_c는 kg NMP/kg dry electrode, 균열은 관측 표면에서 균열로 분류된 면적/관측면적 ×100이다. ±는 논문 보고 산포이며 계측기 확대불확도가 아니다. 출처 https://doi.org/10.3390/batteries9020096 ; 공개 표 p.9 https://mdpi-res.com/d_attachment/batteries/batteries-09-00096/article_deploy/batteries-09-00096.pdf?version=1675078542

| 조건 | T °C | u m/s | J_const ×10^4 | X_c | 압연 전 균열 면적 % |
|---|---:|---:|---:|---:|---:|
| V05T50 | 50 | 0.5 | 0.39±0.07 | 0.27±0.02 | 2.50±0.71 |
| V1T50 | 50 | 1 | 0.70±0.27 | 0.27±0.02 | 3.25±1.12 |
| V05T100 | 100 | 0.5 | 1.55±0.18 | 0.37±0.02 | 6.73±2.22 |
| V1T100 | 100 | 1 | 2.93±0.76 | 0.51±0.04 | 9.82±1.62 |

논문에서 관찰된 감률 구간은 총 건조시간의 60% 이상이었다(§3.1). 이 표에서 속도 증가와 균열의 관계를 관측할 수 있으나 자동차 도장의 층간 핀홀과 다른 결함이며, 잔류량만이 원인이라고 판정하지 않는다. https://doi.org/10.3390/batteries9020096

### 4.3 자동차 후속 도장 핀홀의 직접 정량 자료

Domnick et al. (2011) pp.500 Table 2는 수성 베이스코트 건조 후 클리어코트 적용 및 최종 경화에 대한 핀홀 밀도 자료를 제공한다. 다음은 전체 DOE 20행 중 조건 비교에 유용한 일부 측정 행이다. 나머지 행은 원문 Table 2를 사용한다. 노즐 속도와 국소 속도를 구별하며 후자는 CFD에서 얻은 값으로 직접 풍속계 실측이 아니다. https://www.researchgate.net/publication/251538907_Investigations_of_the_drying_process_of_a_water_based_paint_film_for_automotive_applications ; https://doi.org/10.1016/j.cep.2010.08.021

| 공기온도 °C | 노즐 m/s | 절대습도 g/kg | 최대 온도변화율 K/min (표 기재) | 국소 m/s | 핀홀 개/m² |
|---:|---:|---:|---:|---:|---:|
| 40 | 12.5 | 10 | 12.7 | 0.7 | 148 |
| 48 | 15 | 6 | 13.4 | 0.9 | 162 |
| 48 | 15 | 6 | 16.1 | 0.9 | 175 |
| 48 | 15 | 14 | 20.2 | 0.9 | 404 |
| 60 | 12.5 | 10 | 23.6 | 0.7 | 323 |
| 60 | 12.5 | 10 | 23.6 | 0.7 | 296 |
| 72 | 10 | 6 | 27.4 | 0.5 | 417 |
| 72 | 15 | 6 | 32.9 | 0.9 | 202 |
| 72 | 10 | 14 | 37.0 | 0.5 | 242 |

정의 λ=N_pin/A_inspect[개/m²]. 구체적 검출 최소 직경·검사면적·계수 기기 오차: not found. 표의 동일 명목조건 행이 서로 다른 결과를 보인다는 사실은 공정/측정 변동을 분리해야 한다는 근거다. 논문 Eq.(4)는 최대 온도상승률, 국소 속도, 습도의 2차 경험 회귀식이고 저자 보고 상관계수 0.72 및 표준편차 35 개/m²이다. **원문 Eq.(4) 설명의 온도 변화율 K/s와 Table 2의 K/min 표기가 불일치한다.** 계수의 적용 단위가 원저자 확인 전에는 불명확하므로 엔진 채택 보류. 이는 재현성을 위한 의도적 결정이다. 문헌의 상관계수를 R²로 재해석하지 않는다. https://doi.org/10.1016/j.cep.2010.08.021

### 4.4 플래시 시간과 결함의 대체 기작

Kadoura et al. (2016), Progress in Organic Coatings 99, 452–462의 분무/경화 연구에서는 130°C 소성 전 10분 대기로 기포가 없는 도막을 얻었다. 해당 조건에서 10분 후 총 휘발분이 초기의 50% 미만일 것으로 **모델 추정**했다(직접 성분 분석과 구별). https://doi.org/10.1016/j.porgcoat.2016.07.002 . Kadoura (2011) 학위논문 Ch.6 Fig.6.1에서는 2분과 10분 대기 후의 경화 도막 사진을 비교했다. 이는 단층 기포 비교이며 층간 접착 강도의 수치 실험은 아니다. https://www.collectionscanada.gc.ca/obj/thesescanada/vol2/OTU/TC-OTU-30650.pdf

관행: 도료 공급사의 작업표준에 맞춰 적절한 플래시를 적용한다. 과도한 환기·부적합한 희석제·두꺼운 도막·짧은 플래시 등은 Sherwin-Williams Automotive Troubleshooting Guide의 solvent popping 원인 목록에 있다. https://industrial.sherwin-williams.com/content/dam/pcg/sherwin-williams/automotive/na/us/en-us/pdfs/marketing-uploads/Troubleshooting_Guide_English.pdf . AkzoNobel Sikkens Problem Prevention Guide는 플래시 부족과 층간 잔류 용제/물에 의한 접착 문제를 지적한다. https://www.sikkenscv.com/content/dam/akzonobel-coatings/sikkenscv/gb/en/products/charts-guides/Problem-Prevention-Guide.pdf

논쟁/제한: 핀홀은 스킨에 갇힌 휘발분, 분무 기포 및 기판 방출 등 서로 다른 기작으로 생길 수 있으며 외관만으로 원인을 단정하기 어렵다. Schoff, Automotive Coatings Application Defects, CoatingsTech (2016) 및 Saranjam & Chandra (2016), Chemical Engineering Science 149–161, https://www.paint.org/wp-content/uploads/2021/09/Automotive-Coatings-Application-Defects_Apr-2016-1.pdf ; https://doi.org/10.1016/j.ces.2016.02.022

정량적 잔류 용제별 동일 시편의 플래시 종료 GC, 다음 코팅 후 접착강도(MPa), 핀홀 수 및 계측 불확도가 완전히 짝지어진 공개 원시 데이터: **not found**. 이는 중요한 연구 공백이다. D2의 DOE 핀홀 수와 D4의 단층 기포 사진을 그 공백을 채우는 동일 시편 데이터라고 주장하지 않는다.

층간 결함 검증용 관측량 제안: λ=N/A_inspect, 결함 면적률=100 A_def/A_inspect, 부품 불량률=100 N_fail/N_inspected, 접착은 ASTM D3359-23의 0–5 순서척도(중간 점수 없음, 절대 접착 파괴력 아님). 단면으로 어느 층의 파괴인지 식별한다. D3359는 금속 기판 위 비교용이며 층간 파괴와 기판 접착을 구분해야 한다. https://store.astm.org/standards/d3359

## 5. (e) 독립 검증 계획과 사전 판정 계약

기본 원칙: ASME V&V 20의 검증 변수·지점 및 실험/계산 불확도 비교 원칙과 JCGM GUM의 불확도 전파에 따른다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty

### 5.1 H1 — 공개 PVA–물 독립 건조 사례(우선 채택)

Okazaki et al. (1974) Table 1, Fig.13, Fig.14. 계수 측정 실험과 도막 건조 실험이 구분된 자료라는 이유로 우선 선택한다. https://doi.org/10.1252/jcej.7.99 ; https://www.jstage.jst.go.jp/article/jcej1968/7/2/7_2_99/_pdf/-char/en

| 항목 | 값/실행 규칙 |
|---|---|
| 보정용 | 독립 측정 Fig.2/9/10/16의 D(X,25°C) 및 논문 Appendix 활동도 자료; Table 1 Run 110,112의 두께 및 Fig.14 측정 건조속도로 필요한 축약 파라미터만 적합 |
| 검증용 | Run 117의 전체 Fig.13 실측 질량과 온도 및 Fig.14 해당 건조속도 점을 격리. Fig.17 계산곡선은 측정 진실값 아님 |
| 입력 초기 상태 | PVA–물, 도막 h_0=0.0444 cm=444 µm, 도포량 0.0464 g/cm²=0.464 kg/m², 초기 물 질량분율 0.799(다른 두 run과 동일 초기농도라는 본문 및 표를 함께 근거로 함; 스캔 글자 재확인 필요). 따라서 계산상 물 370.7 g/m², 고형분 93.3 g/m². |
| 외부 입력 이력 | t=0부터 종료까지 공기온도 42.0°C, 절대습도 0.0047 g-water/g-dry air, 유속 2.7 m/s. §2에서 기판 PMMA 및 열절연 제어를 설명. 기체 총압과 완전한 T_f(0), 검사면적의 명시값은 재확인 필요; 미확인 시 총압 101325 Pa를 가정이라고 표시하고 민감도 계산, 기판 온도 초기값은 독립 계측/그림 초기 입력값으로 고정 |
| 시간·관측량 | Fig.13의 실측점 시각에서 q_total=(m_p+m_water)/A [g/m²], T_f [°C]. 0–60분 중 실제 실측점 범위만 채점. q_water는 독립 고형분량을 차감. 표의 일정속도 2.86×10^-5 g/(cm²·s)=2.86×10^-4 kg/(m²·s)는 다른 보정 run에서 얻은 값만 사용 |
| 계측 한계 | 칭량 오차 ±10 mg; 면적당 불확도는 시험면적이 확인된 뒤 환산. Fig.13 그래프 판독 오차 별도; 반복 측정 표준편차·교정 추적성 not found |
| 독립성 | 본 보고서에서 원문 조건과 그림 설명을 보았으나 Run 117 곡선을 수치 추출하거나 피팅하지 않았다. 개발 시 출력 곡선을 별도 평가자에게 봉인; 이미 곡선을 참조해 수정했다면 공개 데이터는 진정한 블라인드가 아니므로 새 실험으로 대체 |

주의: 초기 온도 등 입력 누락을 결과곡선에 맞춰 역추정한 뒤 독립 검증으로 부르는 행위는 금지. 입력과 계측 오차를 확정할 수 없으면 H1의 결과 판정은 '제한된 재현 시험' 또는 inconclusive.

### 5.2 H2 — 자동차 플래시 오프 조건 이동 검증

Domnick et al. (2011) Figs.7–9, Table 1. https://doi.org/10.1016/j.cep.2010.08.021 ; https://www.researchgate.net/publication/251538907_Investigations_of_the_drying_process_of_a_water_based_paint_film_for_automotive_applications

- 보정 조건 v8: 60°C, 노즐 12.5 m/s, 절대습도 10 g/kg. v208: 60°C, 16.7 m/s, 10 g/kg. 독립 계수/보정 자료 확보 후 선택.
- 검증 조건 v217: 72°C, 노즐 15 m/s, 절대습도 6 g/kg; Fig.9의 0–500 s 실측 질량[g]과 부품 온도[°C]를 대상으로 한다. 기판 500×200 mm, 한쪽 전면 코팅 가정 시 면적 0.1 m². Table 1 모델 조성은 물 46%, 부틸글리콜 27%, PUR 27%로 표기되어 있으나 실제 시편의 초기 질량은 각각 계량하여 사용했으므로 명목 고형분 20%와 혼동하지 않는다.
- 고정 입력: 실제 초기 도막 질량/두께, 수분·용제별 초기 조성, 노즐→국소 u 맵, 부품 초기온도(논문 시뮬레이션 25°C), 시간별 공기 이력. 개별 v217의 두께·성분별 초기값 및 기기 불확도가 완전한 원시 표로 공개된 것은 not found. 그림 초기점만 입력으로 허용해도 이후 점을 열기 전에 동결하고, 누락은 가정/민감도로 보고한다.
- 출력: 총 도막 질량 g, 면적당 잔류 g/m², T_f °C, 지정 시점 t_f(예: 300 s, **제안값**)의 잔류율 %-point 오차. 특정 용제별 정량 검증은 GC 원자료가 확보되어야 한다. 표층 계수 재적합 없이 동일 코드 사용.
- H2-품질 별도: DOE 핀홀 관측값을 단위 개/m²로 검증할 수 있으나, 동일 패널 잔류 용제값을 매칭한 파일은 없으므로 질량 모델에서 직접 핀홀 예측 정확도 채점을 하지 않는다. DOE 자체를 이용할 경우 전체 조건/패널 단위의 분할 및 별도 새로운 패널로 검증한다.

### 5.3 H3 — NMP 전극 축약 검증(다공질 전용)

Bryntesen et al. (2023) Table 2/3/5 및 Fig.4. https://doi.org/10.3390/batteries9020096

보정: V05T50, V1T50, V05T100의 Table 5 집계치. 검증: V1T100(100°C, 1 m/s, 공급 공기 건조). Table 3의 V1T100 건조 고형분 로딩 5.0±0.5 mg/cm², 비압연 건조막 57±4 µm는 참고 초기/구조 정보로 사용 가능하나 개별 검증 쿠폰과 대응하는 초기 습윤량·온도·노출 시각의 완전한 로그 not found. Fig.4의 질량곡선 및 Table 5 값은 격리 평가한다. 본 조사에서는 Table 5를 읽었으므로 이 수치에 대한 **진정한 사전 블라인드**는 주장하지 않는다. 새로운 독립 시편에 동일 조건으로 반복 검증하는 것이 최종 합격 경로이다.

### 5.4 사전 허용오차 결정 방법

허용오차는 문헌 모델의 적합도나 결과를 보고 정하지 않는다. 측정량에 대해 다음 절차를 사전 등록한다. ASME V&V 20와 JCGM 100:2008/GUM 원칙에 따라 본 프로젝트의 판정 계약으로 제안한다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.bipm.org/documents/20126/2071204/JCGM_GUM-1.pdf/74e7aa56-2403-7037-f975-cd6b555b80e6?download=true&t=1716987023359&version=2.1

1. 현장 배합별 제품 규격에서 다음 도포 허용 q_lim[g/m²] 또는 X_lim[kg/kg]과 의사결정 여유를 먼저 확보한다. 보편 제품 한계: not found. 이 여유 중 모델오차에 배정할 공학적 허용치 ε_end를 사전에 문서화한다. 예를 들어 실제 허용 여유가 10 g/m²라면 20%인 2 g/m²를 모델 예산으로 배정할 수 있다. **10 및 20%, 2는 예시 제안이지 문헌 허용치가 아니다.**
2. 저울, 기준 고형분, 면적, 시계열 정렬, 그림 판독, 입력 파라미터 불확도를 별도 평가한다. q=(m−m_bare−m_p)/A일 때, 독립 오차의 예:
$$
u_q^2=\frac{u_m^2+u_{\rm bare}^2+u_p^2}{A^2}
+\left(\frac{q}{A}\right)^2u_A^2.
$$
상관된 질량 측정이면 공분산 항을 포함한다. 시간 정렬 오차는 근사적으로 |dq/dt|u_t. 그림 디지타이즈 오차는 축 해상도 및 독립 판독 반복에서 얻는다. ±10 mg 같은 최대오차 표기를 임의로 1σ로 해석하지 않는다.
3. 계산-실험 차이의 확대불확도 U_val을 구한다. 독립 표준불확도 가정 예:
$$
U_{\rm val}=k\sqrt{u_{\rm obs}^2+u_{\rm input}^2+u_{\rm num}^2+u_{\rm dig}^2}.
$$
여기서 k는 선언한 포함확률의 포함인자(예시 k=2, 정규 근사에서 약 95%); u_num은 시간/공간 격자 수렴으로 추정한다. 입력, 수치, 계측, 판독 불확도를 같은 단위[g/m²]로 전파한다. u_obs에 이미 포함한 항은 중복 합산하지 않는다.
4. e_j=q_pred(t_j)−q_obs(t_j) [g/m²], bias=Σe_j/N, MAE=Σ|e_j|/N, RMSE=√(Σe_j²/N), N은 독립 시험 내 채점에 포함한 실측 시점 수. 종료점 e_end, 최대 절대오차, 목표 도달시각 오차[s], 온도 RMSE[°C]를 별도로 제시. 시계열 점들이 서로 독립인 반복 실험이라고 간주하지 않는다. R의 오차는 percentage point로 보고한다.
5. 보수적 판정 예: |e_end|+U_end≤ε_end이면 pass, |e_end|−U_end>ε_end이면 fail, 사이 또는 불확도 미확인이면 inconclusive. 곡선에 대한 ε_RMSE 및 ε_max도 의도 용도에 맞게 미리 정하고 결과를 본 뒤 변경하지 않는다. 검증의 정확도 수준과 공정 합격을 별도 판정한다.
6. H1처럼 공개 기준자료에 현장 규격이 없으면 수치적 목표(예: 초기 용제 면적질량의 5%를 RMSE, 2%를 종료점 허용치로 제안)를 **연구용 예시**로 명시하고, 실제 적용 전에 승인한다. 이 예에서 H1의 약 370.7 g/m²를 기준으로 하면 18.5와 7.4 g/m²이다. 계측 불확도 환산 후 목표를 분해할 수 없으면 판정 보류. 본 보고서에서는 이 목표로 채점을 실시하지 않았다.

검증 실행 전에 재료 데이터 버전/hash, 보정 run ID, 검증 run ID, 소스 코드 hash, 입력 이력, 정확한 평가 시각, 오차 단위, tolerance 및 포함인자, 평가자의 결과 열람 권한을 고정한다. 결과를 본 뒤 재적합하면 새 버전으로 남기고 다른 미사용 실험에서 검증한다.

## 6. 이산시간 시뮬레이터 통합 설계

### 6.1 최소 API와 상태

제안 구조(위 질량/열수지의 구현). 공통 물리 엔진은 단위·시간·보존·스냅샷, 도장 어댑터는 재료 조성/계수/경계/품질 기준을 소유한다.

| 구분 | 데이터 |
|---|---|
| 재료 | solvent_id/CAS, density(T), vapor_pressure(T), activity(X,T), D_film(X,T), D_gas(T,P), latent_heat, solids_mass, reference_URL, validity_bounds, uncertainty |
| 부품 | part_id, coat_id, patch_id, area_m2, h_wet_m, mass_solvent_kg[], solids_kg, T_K, layer_state, start_time_s |
| 구역·유틸리티 | zone_id, T_air_K(t), local_u_m_s(t), Q_fresh_m3_s(t), Q_recirculation_m3_s(t), c_air_kg_m3(t), P_Pa, heater/fan_power_W |
| 출력 | mass_remaining_kg[], residual_g_m2[], dry_basis_kg_kg[], fraction_initial_remaining, evap_flux, dry_time_s, integrated_energy_J, flags, validity/uncertainty |
| 다음 단계 | 잔류 m_i 및 온도 전달; 새 코팅의 질량을 별도 추가; 다층 확산/경화·기공 모델 선택 |
| 상태저장 | 구획별 질량, 막두께/고형분, 온도, 구역 농도, 계수버전, 적분기 시각 및 누적 에너지, 이벤트 순서 |

막이 치밀한 단층이고 부피 가산을 가정할 때 h=(m_p/ρ_p+Σm_i/ρ_i)/A. 다공질 또는 부피비가 비이상적이면 독립 실측 수축곡선/기공률로 교체한다. 근거 https://doi.org/10.1252/jcej.7.99 ; https://doi.org/10.3390/batteries9020096

### 6.2 스텝 갱신과 보존

$$
m_i^{n+1}=m_i^n-A\int_{t_n}^{t_n+\Delta t} J_i(t)\,dt.
$$

상수 입력으로 짧은 서브스텝을 쓸 경우 제거 질량은 min(m_i^n,A J_i Δt); 실제 제거량을 기체 농도 및 잠열 수지에 동일하게 적용한다. 음의 J를 무조건 0으로 만드는 것은 건조 전용 가정이다. 주변 분압이 계면 분압보다 높으면 응축/재흡수 가능한 모델로 분기하거나 범위 밖 플래그를 발생시킨다. 두 구획에서는 공여 구획 잔류량을 초과하는 내부 이동을 금지한다. 기상 제어체적과 양방향 결합 시 동일 플럭스를 반대부호로 반영한다.

추천 실행 순서:
1. 스텝을 도포 완료/구역 전환/팬 변경/다음 도포 이벤트에서 자른다.
2. 물성 및 입력 이력의 검증영역을 확인한다.
3. 기상 평형, k_g, 내부 확산저항, J, 열수지를 함께 계산한다.
4. 보존형 양수 적분 또는 암시적 적분으로 상태 갱신한다. 단순 농도 선형 확산의 명시적 1D 균일 격자는 안정성 기준 DΔt/Δz²≤1/2(이산화에서 유도)이며 강한 농도 의존성은 서브스텝/암시법과 수렴시험을 요구한다.
5. 종료 시점의 실제 잔류량을 출력하고 제한 밖 조건에서는 extrapolated/invalid, 계수 미확인에서는 uncalibrated를 표시한다. 수율 확률은 별도 품질 모델에서만 계산한다.

수치 검증 테스트(제안): J=0 무손실, 기막 단독 상수 J에서 선형 질량감소, 고정 D의 해석해 비교, D/h² 스케일링, 동일 기체/표면 분압에서 J=0, 구획 교환만 있을 때 전체 질량 보존, 증발량과 기체+회수량 수지 일치, Δt/2 비교, 이벤트 경계에서 분할 및 저장-복원 동일성. 출처가 지원하는 기준 물리: https://doi.org/10.1252/jcej.7.99 ; https://doi.org/10.1080/07373939808917390 ; https://doi.org/10.1016/j.porgcoat.2016.07.002

### 6.3 검증 상태와 남은 결손

| 요구 근거 | 조사 판정 |
|---|---|
| 표준 습도막·휘발분·건조상태 측정법 | 확보: ASTM D4414, D2369, D1640 |
| 독립 D 측정과 별도 건조곡선 | 확보: PVA–물, Okazaki et al.; 실제 재현 채점 미실행 |
| 자동차 플래시 질량·온도 곡선 및 후속 핀홀 표 | 확보: Domnick et al.; 개별 성분 잔류량-결함 완전 대응 파일 not found |
| 공개 전극 건조속도/임계 농도/균열 | 확보: Bryntesen et al.; 시계열 CSV, 기기별 확대불확도 not found |
| 모든 페인트에 적용 가능한 k_g, D_skin, δ, 임계 잔류량 | not found |
| 혼합 용제별 활동도·상호확산행렬의 일반 데이터 | not found; 재료별 독립 시험 필요 |
| 모든 공개 그림의 수치 원본과 완전한 계측 불확도 | not found; 일부 공개 그림 및 표, 일부 명시 계측오차만 확보 |
| 독립적으로 봉인한 데이터에 대한 본 모델의 RMSE 및 합격 | 미실행; not found |
| 2011 학위논문과 2016 논문의 D_v 차이 해소 | not found |
| 자동차 DOE Eq.(4) 온도상승률 단위 불일치 해소 | not found |
| 특정 배터리 NMP 계수 문헌의 전체 저자/계수 측정 불확도 | not found(원문 접근 제한) |

정리: 이 보고서는 모델 후보 및 증거 등록을 완료한 연구 단계이지 실측 성능을 승인한 단계가 아니다. 근거 없는 범용 기본값을 만들어 넣지 않으며, 재료 데이터가 없으면 물리적 예측 대신 uncalibrated 상태를 유지하는 결정을 추천한다.

## 7. 권고–근거 URL 매핑(최종)

| ID | 권고 | 근거 수준·출처 URL |
|---|---|---|
| R01 | 습도막·기판 공질량·비휘발 고형분을 독립 측정하고 t=0 고정 | 표준/관행: https://store.astm.org/standards/d4414 ; https://store.astm.org/d2369-24.html |
| R02 | 표면 건조 판정과 잔류 용제 질량을 분리 | 표준/실측: https://store.astm.org/d1640_d1640m-14r22.html ; https://doi.org/10.1016/j.cep.2010.08.021 |
| R03 | 증기압·활성도·공기 농도를 사용한 증발 플럭스 | 확립 및 재료별 평형: https://webbook.nist.gov/cgi/cbook.cgi?ID=C108883&Type=ANTOINE ; https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.1002/ente.202401146 |
| R04 | 평판 Sh 상관식 또는 실장치 독립 k_g 보정, 국소 유속과 노즐 구별 | 교과서/실험: https://essentialoil.wu.ac.th/wp-content/uploads/2019/07/Introduction-to-Food-Engineering-Fourth-Edition.pdf ; https://schneider.cheme.cmu.edu/Files/Perry%27s%20Chemical%20Engineers%27%20Handbook%207th%20Edition/5.%20Heat%20and%20Mass%20Transfer.pdf ; https://doi.org/10.1016/j.cep.2010.08.021 |
| R05 | 농도 의존 D와 표층 저항; 두 구획/1D 수지로 승격 | 실측 기반 자체 축약: https://doi.org/10.1252/jcej.7.99 ; https://doi.org/10.1016/S0257-8972(97)00565-3 ; https://doi.org/10.1016/j.polymer.2020.122595 ; https://doi.org/10.1080/07373939808917390 |
| R06 | 두께 제곱 스케일의 후기 해석해는 조건부 검산용으로만 | 이론/적합: https://doi.org/10.1016/j.porgcoat.2016.07.002 ; https://www.collectionscanada.gc.ca/obj/thesescanada/vol2/OTU/TC-OTU-30650.pdf |
| R07 | 초박막 완화·기판 영향, 다공질 전극의 별도 분기 | 제한: https://doi.org/10.1021/acs.langmuir.1c00641 ; https://doi.org/10.1039/D1SM01343B ; https://doi.org/10.1002/ente.201900722 ; https://doi.org/10.3390/batteries9020096 |
| R08 | 온도·증발잠열·환기 수지와 결합, 용제별 질량 보존 | 모델 구조: https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.1016/j.jpowsour.2018.01.007 |
| R09 | H1 PVA Run 117 독립 건조곡선으로 먼저 검증 | 독립 계수/실험: https://doi.org/10.1252/jcej.7.99 ; https://www.jstage.jst.go.jp/article/jcej1968/7/2/7_2_99/_pdf/-char/en |
| R10 | H2 자동차 v217과 H3 NMP 조건 이동 검증 | 공개 곡선/조건: https://doi.org/10.1016/j.cep.2010.08.021 ; https://www.researchgate.net/publication/251538907_Investigations_of_the_drying_process_of_a_water_based_paint_film_for_automotive_applications ; https://doi.org/10.3390/batteries9020096 ; https://www.mdpi.com/2313-0105/9/2/96 |
| R11 | 핀홀/기포/층간 박리를 분리하고 잔류량 단독 불량식을 금지 | 논쟁/실험: https://doi.org/10.1016/j.cep.2010.08.021 ; https://doi.org/10.1016/j.porgcoat.2016.07.002 ; https://doi.org/10.1016/j.ces.2016.02.022 ; https://www.paint.org/wp-content/uploads/2021/09/Automotive-Coatings-Application-Defects_Apr-2016-1.pdf |
| R12 | 공급사 플래시 권고를 재료별 운용값으로 관리하고 접착 시험 등급을 별도 저장 | 관행/표준: https://industrial.sherwin-williams.com/content/dam/pcg/sherwin-williams/automotive/na/us/en-us/pdfs/marketing-uploads/Troubleshooting_Guide_English.pdf ; https://www.sikkenscv.com/content/dam/akzonobel-coatings/sikkenscv/gb/en/products/charts-guides/Problem-Prevention-Guide.pdf ; https://store.astm.org/standards/d3359 |
| R13 | 사전에 허용오차·평가량·검증 분할·불확도 고정, pass/fail/inconclusive 분리 | 검증표준/계측: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty ; https://www.bipm.org/documents/20126/2071204/JCGM_GUM-1.pdf/74e7aa56-2403-7037-f975-cd6b555b80e6?download=true&t=1716987023359&version=2.1 |
| R14 | 역사적 상대 휘발성 시험을 현행 표준/잔류 정량으로 오용 금지 | 철회 표준: https://store.astm.org/d3539-11.html |
