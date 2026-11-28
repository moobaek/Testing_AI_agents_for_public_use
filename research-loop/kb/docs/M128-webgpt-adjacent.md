---
id: M128-webgpt-adjacent
question_id: M128
domain: manufacturing-processes
source: webgpt-adjacent
title: 도장 층간 플래시오프·세팅의 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_FLASH_A,SENSOR_PAINT_FLASH_B,SENSOR_PAINT_SETTING 행의 공정 모델·실측 연결 한계
---
# M128 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M128 — 다음 도장/본소성 직전 잔류 용제 모델: 이웃 분야 · 최근 동향

- 조사 기준일: 2026-11-29.
- 조사 범위: 2021–2026년의 배터리 전극 및 다층 습식 코팅, 제약 제막·잔류용제 분석, 콜로이드/고분자 물리, 인쇄전자, 계측·제어·최적화. 기존 일반 조사에서 이미 다룬 자동차 플래시 오프 기초식과 PVA/NMP 사례는 반복하지 않고, 다른 분야에서 추가할 수 있는 상태·측정·검증 방법을 중심으로 조사했다.
- 기존 문서 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md (master, blob SHA 17884448560d6747f7c71ee4c480359a1440d33a). 기존 보고서는 기막–내부 직렬저항, 두 구획 모델, 증발잠열, 환기, 자동차 핀홀 및 공개 PVA·전극 검증 후보를 포함한다. 이번 문서는 그것을 대체하거나 독립 실험을 완료했다고 주장하지 않는다.
- 방법: 일반 웹 검색으로 원 논문 출판사·기관 저장소·규제기관·데이터 저장소를 확인. Springer의 두 전극 센서 논문은 본문을 열어 식과 그림 설명을 확인했고, Burger의 KIT 공개 PDF는 그림 2 페이지 이미지까지 확인했다. ICH Q14 원문 PDF도 열고 표 2 페이지 이미지를 확인했다. 일부 Wiley/ACS/Elsevier/RSC/HAL 페이지는 직접 열기가 차단되어 검색에 노출된 원문 구절 또는 초록만 사용했다. 해당 경우 원시값·세부 불확도는 확인했다고 표시하지 않는다. Zenodo 압축 내부 파일은 열지 않았다.
- 용어: **확립** = 보존식 또는 특정 실험에서 관측된 결과(보편 일반화가 아님), **관행** = 해당 산업의 계측·검증 지침, **제한/논쟁** = 재료 의존·상관관계·반례 또는 저자 스스로 밝힌 한계, **제안** = 이 프로젝트용 유도식/구현·실험 계획. not found는 이번 조사에서 확보하지 못했다는 뜻이며 존재하지 않는다는 단정이 아니다.
- 가정: 우선 불투과성 기판 위 단층/다층 습도막, 고형분의 유실·반응이 없는 플래시 구간을 대상으로 한다. 다공질 전극, 반응성 접착제, 액적·패턴 인쇄, 침투성 기판은 개별 어댑터로 분기한다. 제조 시뮬레이터의 물리 시간 간격은 물류의 30초 틱과 동일하다고 가정하지 않는다. 물성·품질 합격 한계는 사용자가 아직 제공하지 않았으므로 예시와 실측을 엄격히 구분한다.

## 0. 핵심 판정 — 물리식을 바꾸기보다 모델의 상태 공간을 확장하라

기존 질량보존 모형은 유지한다. 다만 최근 이웃 분야의 중요한 교훈은 '잔류 용제가 얼마인가'와 '그 용제가 어디에 있고 어떤 구조가 되었는가'가 다른 질문이라는 점이다.

| 분야 | 새 근거 | TAKT에 전이할 것 | 그대로 전이하지 말 것 |
|---|---|---|---|
| 전극 건조 | Kumberg et al. (2021), Energy Technology 9, 2000889: 국소 열전달 분포와 중량/온도 계측 | 부품 면적을 유동 구역별 패치로 분할, 계수 독립 측정 | 모든 공정의 열전달계수를 해당 장비 숫자로 고정 | 
| 제약 얇은 막 | Navrátil et al. (2022), Pharmaceutical Research 39, 2017–2031: 건조 셀과 농도 의존 확산 추정 | 같은 배합의 얇은 막과 실제 장치 자료 분리, 역문제 설계 | 유동층 입자 표면의 계수를 자동차 패널에 적용 |
| 고분자 물리 | Talini & Lequeux (2023), Soft Matter 19, 5835–5845: 유리상 표층의 확산 민감도 | 평균 용제량과 표층 농도/저항을 분리 | 수치 PDE 대비 오차를 실험 정확도로 주장 |
| 전극 다층 | Burger et al. (2024 온라인, 2025 권호), Energy Technology 13, 2401668 | 층별 질량·이동·결함의 파괴 위치, wet-in-wet 별도 모드 | 건조율이 높으면 항상 접착력이 감소한다는 단일 재료식 |
| 콜로이드 | Costa et al. (2024), Langmuir 40, 25023–25033: THz 수화 지도와 전체 중량의 차이 | 관측 연산자와 측정 깊이/면적 저장 | 수화 지도 픽셀을 독립 전체 중량 측정으로 취급 |
| 전극 계측·제어 | Mohacsi et al. (2025), EPJ Special Topics 234, 3089–3108 (두 편) | 기공 비움 전환점 및 두께·거칠기 센서로 상태 판정 | 전환점 하나로 모든 재료의 적정 건조속도를 규정 |
| 2026년 광학 계측 | Lindenblatt et al. (2026), Energy Technology 14(11), e70707 | 재료별 소프트센서, 독립 참조 시험, 배치 단위 검증 | 음극 상관관계를 양극이나 유기용제로 전이 |

행별 출처(위 순서): https://doi.org/10.1002/ente.202000889 ; https://doi.org/10.1007/s11095-022-03352-5 ; https://doi.org/10.1039/D3SM00522D ; https://doi.org/10.1002/ente.202401668 ; https://doi.org/10.1021/acs.langmuir.4c03103 ; https://doi.org/10.1140/epjs/s11734-024-01402-0 ; https://doi.org/10.1140/epjs/s11734-025-01649-1 ; https://doi.org/10.1002/ente.70707 .

**추천 구현 순서:** (1) 기존 증발–확산 보존 모델을 기본으로 유지, (2) 열전달·기막계수의 국소 분포와 두께/온도·용제별 센서 관측 함수를 추가, (3) 다공질이면 기공 비움, 유리화/겔화가 있으면 표층 상태, 다층이면 층간 이동을 선택적으로 추가, (4) 제품별 검증된 잔류량 한계와 별도 구조/접착력 한계를 만족시키는 체류시간을 탐색. 범용 임계 잔류 용제량, 범용 표층 확산계수, 모든 도장 결함을 포괄하는 예측식: **not found**. 위 연구들은 이러한 설계의 근거이지 TAKT 모델의 실측 정확도를 보증하지 않는다.

## 1. (a) 공정 경계와 계측: 제약 PAT와 연속 웹 공정에서 가져올 것

### 1.1 부품 이력과 데이터 정렬

**제안.** 시작은 각 면의 실제 도포 완료, 종료는 다음 재료가 접촉하는 순간 또는 본소성 투입 직전이다. 이전 층의 잔류 용제, 온도, 구조 상태는 종료 이벤트에서 없애지 않는다. 배터리의 wet-in-wet 프라이머 실험은 의도적으로 플래시 시간을 0에 가깝게 만드는 다층 공정도 성립함을 보여 주므로, 모든 레시피에 양의 최소 플래시 시간을 강제하는 공통 규칙을 두지 않는다. 근거: Burger et al., §1–2, https://doi.org/10.1002/ente.202401668 .

연속 웹 공정은 부품 ID 대신 웹의 물질 좌표를 추적한다. 다음은 운동학적 변환식이다.

$$
x(t)=x_0+\int_{t_0}^t v_{\rm web}(\tau)\,d\tau,\qquad
t_{\rm dwell}=\int_{t_0}^{t_f} {\bf1}_{z(t)\in Z_{\rm flash}}\,dt .
$$

x[m]: 웹/부품 위치, v_web[m/s]: 실측 이송 속도, Z_flash: 지정된 건조 구역 집합, 지시함수는 해당 구역에 머물면 1이다. 공정 종료까지의 총 노출 시간과 특정 건조 구역 시간은 별도 저장한다. 정지·대기·이송 중 증발도 상태 방정식에는 반영한다. Lindenblatt et al. (2026) §3.1–3.2는 공정 신호와 위치를 동기화한 사례로, 웹 0.5 m/min, 기록 1 Hz의 설정에서 길이 방향 샘플 간격 약 8.3 mm이다(이는 1/60×0.5 m 계산과 일치). https://doi.org/10.1002/ente.70707 .

### 1.2 계측 계약의 확장

| 변수 | 단위·분모 | 측정/교차검증 방법 | 근거 URL |
|---|---|---|---|
| 습도막 h(x,y,t), 노출 면적 A | µm 또는 m, m² | 기존 노치 게이지 외에 연속 웹에는 양면 색수차 공초점 센서로 기판 진동 보상. 센서 두 개가 동일한 위치를 보는지, 기판 두께 차감, 코팅 반사/투명도 확인 | Mohacsi et al. (2025) §2–3: https://doi.org/10.1140/epjs/s11734-025-01649-1 ; 기존 ASTM https://store.astm.org/standards/d4414 |
| 실제 초기 질량, 건조 고형분, 면적당 로딩 | kg, g/m² | 코팅 구역의 테두리 두꺼워짐을 마스크로 제거하고 정밀 면적을 확보; 시편별 건조 기준 독립 측정 | Kumberg et al. (2021) §2.2: https://doi.org/10.1002/ente.202000889 |
| 공기 유속 u(x,y,t), 유량 Q, 온도 T_g, 이슬점, 압력 | m/s, m³/s, K, K, Pa | 공기 속도는 교정된 풍속 센서로 부품 위치에서 공간 분포를 측정(제안); 열전달계수는 별도 장치 실험으로 교차 확인. 노즐 간격·배기 배열 기록 | Kumberg et al. §2.2, 3: https://doi.org/10.1002/ente.202000889 |
| 용제별 증기압, 평형 활성도, 기체 농도 | Pa, 1, kg/m³ | 순수물성 DB와 배합별 기액평형 분리. GC 등 성분 분석으로 중량 감소가 어느 용제인지 식별 | https://webbook.nist.gov/chemistry/ ; ICH Q3C(R9), §3.4, https://database.ich.org/sites/default/files/ICH_Q3C%28R9%29_Guideline_MinorRevision_2024_2024_Approved.pdf |
| 막 온도 T_f(x,y,t) | K | IR과 접촉 열전대 교차 점검, 방사율 및 측정 위치 저장 | Kumberg et al. Figs.6–7: https://doi.org/10.1002/ente.202000889 |
| 잔류수분/용제 | kg/kg(명시한 기준), mg/시편, g/m² | 중량, 수분에는 Karl Fischer 참조, 유기 성분에는 검증된 GC, NIR/가시광은 배합별 보정 후 보조 관측 | https://doi.org/10.1016/j.xphs.2022.04.009 ; https://doi.org/10.1002/ente.70707 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures |
| 막 구조의 전환점 | s, 용제량 kg/kg, 또는 센서 원 단위 | 산란광 Aqm, 반사 강도, 두께 신호의 3σ와 공극 관찰 동기화 | Mohacsi et al. Figs.4–5 및 후편 Fig.6: https://doi.org/10.1140/epjs/s11734-024-01402-0 ; https://doi.org/10.1140/epjs/s11734-025-01649-1 |
| 접착/층간 결함 | N/m, 개/m², 면적률, 파괴 위치 | 일정 폭·각도·속도 박리시험, 표면 영상과 단면 검사; 시험기가 다른 계면에서 떨어졌다면 검열값으로 기록 | Burger et al. §4, https://doi.org/10.1002/ente.202401668 ; https://doi.org/10.1016/j.mfglet.2024.09.036 |

두께 측정식(제안; 공초점 양면 거리 측정의 기하학):

$$
h_{\rm coat}=d_0-d_{\rm top}-d_{\rm bottom}-h_{\rm substrate}.
$$

d_0[m]는 센서 간 기준 거리, d_top,d_bottom[m]는 서로 마주 보는 센서의 측정 거리, h_substrate[m]는 기판 두께다. 양면에 도포했다면 위 식은 두 도막의 합이고 개별 층 두께를 결정하지 못한다. 이 한계와 불투명한 전극 내부층 직접 광학 측정 불가에 유의한다. Mohacsi et al., §3: https://doi.org/10.1140/epjs/s11734-025-01649-1 .

**제약의 관행을 빌리는 이유.** Ikeda, Zhou, Lee, Chouzouri, Howell, Marshall, Bras (2022), Journal of Pharmaceutical Sciences 111, 2540–2551은 분무건조 중간체의 2차 건조에서 NIR로 아세톤/물을 정량하고 종료점 제어를 시도했다. 공개 초록 확인; 정확한 보정 오차, 샘플별 원시 스펙트럼, 시간 이력: not found. 이는 코팅 두께 방향 확산계수의 근거가 아니라 성분별 관측 방식의 근거다. https://doi.org/10.1016/j.xphs.2022.04.009 .

ICH Q2(R2)와 Q14(ICH 2023 채택, FDA 2024 최종 지침)는 분광 기반 정량분석·다변량 모델의 개발 및 독립 검증을 구분한다. Q14 §3, §8, Annex B 및 표 2의 목적별 성능·검증/보정 분할과 변경 후 브리징 개념을 계측 계약에 차용한다. 자동차/배터리에 제약 규제가 직접 적용된다는 뜻은 아니다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development ; https://database.ich.org/sites/default/files/ICH_Q14_Guideline_2023_1116_1.pdf .

## 2. (b) 식: 기존 모델의 확장과 이웃 분야의 압축 방식

### 2.1 기상 전달·표층 내부 전달의 보존 구조

기존 M128과 호환되는 정의: 면적당 용제량 q_i=m_i/A [kg/m²], 고형분 기준 X_i=m_i/m_solid [kg/kg], 초기 용제 기준 R_i=100 m_i/m_i(0) [%]. 초기 q_i=ρ_wet h_0 w_i0, 여기서 ρ_wet[kg/m³], h_0[m], w_i0는 혼합물 기준 초기 질량분율. R_i의 분모가 0이면 undefined. 이 정의·계산은 보존식의 유도이며 일반 보고서와 동일한 분모다.

$$
\dot q_i=-J_i,\quad
c_i^*(T,C_{\rm surf})=\frac{M_i a_i(C_{\rm surf},T)p_{{\rm sat},i}(T)}{RT},
$$

$$
J_i=k_{g,i}(c_i^*-c_{g,i})
=\frac{D_{{\rm skin},i}}{\delta}(C_{{\rm bulk},i}-C_{{\rm surf},i}).
$$

J_i[kg/(m² s)] 양수는 기상으로 유출; M_i[kg/mol]; R[J/(mol K)]; T[K]; a_i[1]; p_sat[Pa]; 기상 c*[kg/m³]; 액상 C[kg/m³]; k_g[m/s]; δ[m]; D_skin[m²/s]. 내부 저항이 없는 경우 우측 등식 대신 C_surf=C_bulk 사용. δ/D_skin은 하나의 저항으로만 추정될 수 있으므로 두 개를 독립 물성처럼 저장하지 않는다. 다성분/강한 비이상성에서는 성분별 독립 Fick 근사의 타당성도 별도 검증한다. 참조: 기존 M128 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md ; 제약의 농도 의존 확산 반경험 모형 https://doi.org/10.1007/s11095-022-03352-5 ; 고분자 표층 근사 https://doi.org/10.1039/D3SM00522D .

평판의 고전적인 Sh=0.664 Re_L^(1/2) Sc^(1/3), Re_L=uL/ν, Sc=ν/D_g, k_g=Sh D_g/L는 기존 보고서의 층류 강제대류 후보일 뿐이다. u[m/s], L[m], ν 및 D_g[m²/s], Re, Sc, Sh 무차원. 충돌 제트·복잡 형상에서는 사용하지 않거나 독립 실험으로 교정한다. Kumberg et al.의 독립 열전달 측정과 면적 분포가 이를 보완한다. https://doi.org/10.1002/ente.202000889 ; 기존 상관식 출처 https://essentialoil.wu.ac.th/wp-content/uploads/2019/07/Introduction-to-Food-Engineering-Fourth-Edition.pdf .

### 2.2 공간 패치 축약: CFD 없이 균일 기막 가정의 실패를 모델링

Kumberg, Baunach, Eser, Altvater, Scharfer, Schabel (2021 권호, 온라인 2020), Energy Technology 9(2), 2000889는 충돌 제트 열전달계수 분포를 면적별 건조 곡선으로 합산했다(§3, Eqs.38–41). Fig.12에서 질량 곡선의 단일계수 대 분포계수 모델 차이는 실험 오차막대보다 작아 우열을 가리지 못했지만, 온도 상승 구간은 분포 모형이 더 잘 묘사했다. **제한:** 위치 하나의 열전대는 면평균 온도가 아니다; 가로 방향 용제 이동을 무시한 분포 모형 역시 근사다. https://doi.org/10.1002/ente.202000889 ; 기관 등록 https://publikationen.bibliothek.kit.edu/en/1000127917 .

구현 제안(면적 적분의 축약):

$$
A_j=f_j A,\quad \sum_{j=1}^N f_j=1,\quad
\dot q_{ij}=-J_{ij},\quad
m_i=A\sum_j f_j q_{ij}.
$$

$$
C_{A,j}\dot T_j =
\alpha_j(T_{g,j}-T_j)+q''_{{\rm back},j}+q''_{{\rm rad},j}
+q''_{{\rm elec},j}-\sum_i L_{v,i}J_{ij}.
$$

f_j[1]는 고정 노출 면적 비중; q_ij[kg/m²]는 해당 패치 자체 면적 기준; C_A[J/(m² K)]는 기판 포함 면적당 열용량; α_j[W/(m² K)]는 열전달계수(기상 물질전달계수 k_g와 혼동 금지); q''[W/m²]는 복사·이면 가열·전기 가열 열유입; L_v[J/kg]는 증발잠열. 전기 가열은 기본적으로 0; 모델을 선택할 때만 추가한다. 근거는 위 전극의 열수지 구조와 다음의 전기전도 가열 사례: https://doi.org/10.1002/ente.202000889 ; https://doi.org/10.1002/ente.202402221 .

패치 수 N은 고정 마법 숫자가 아니라 면적 분포 해상도를 높이며 종료 잔류량과 최고/최저 온도의 수렴으로 결정한다. 우선 단일 패치와 비교해 차이가 판정 여유보다 작으면 승격하지 않는다. 패치 간 측면 확산이 유의하면 독립 패치 모델 자체를 무효 처리한다.

유틸리티 연동은 기체 제어체적의 질량 보존으로 확장(자체 유도):

$$
V_g\dot c_{g,i}=\sum_j A_jJ_{ij}+Q_f(c_{{\rm in},i}-c_{g,i})-\dot m_{{\rm recovery},i}.
$$

V_g[m³], Q_f[m³/s]는 외부 공기와 교환되는 체적유량(내부 순환유량과 구분), 회수량률[kg/s]. 온도·압력·체적 변화가 크면 기체 질량/몰수 수지로 교체한다. 팬/히터 전력[W] 적분 E=∫P dt[J], kWh=E/(3.6×10^6); 용제 회수장치 부하를 부품별 제거 질량 합계와 일치시킨다. 이 식은 프로젝트 보존 설계이며 검증된 건조 장치의 에너지 비용 예측치가 아니다. 관련 물리: https://doi.org/10.1002/ente.202000889 .

### 2.3 고분자 막의 유리화: '표층 두께'보다 저항 상태 먼저

Talini & Lequeux (2023), Soft Matter 19, 5835–5845는 확산 방정식의 근사 해로 농도에 따른 상호확산계수의 급격한 저하가 표층 두께에 미치는 영향을 연구했다. 저자 보고 수치해 대비 편차 <15%는 그 근사 문제의 수치비교이지 실제 페인트에서의 15% 오차 보증이 아니다. 표면 농도 자체보다 표층 두께가 확산 감소 지수에 민감할 수 있다는 점을 이전한다. 원문 랜딩/초록 및 CNRS 기관 목록 확인; HAL 원문 접근 차단, 논문이 제시한 계수 수치의 독립 추출: not found. https://doi.org/10.1039/D3SM00522D ; https://svi.cnrs.fr/laurence-talini/ .

**제안:** 표층을 고형분 질량분율 또는 농도로 판단하되 재료에 적합한 유리전이/겔점의 독립 자료가 있을 때만 활성화한다. 공통 엔진에 넣을 수 있는 매끄러운 저항 증가 함수의 예:

$$
r_{\rm int}(C_s,T)=r_0(T)+r_1(T)\left[\max(0,\,\phi_{p,s}-\phi_c)\right]^n ,
$$

$$
\phi_{p,s}=\frac{m_{p,s}/\rho_p}{m_{p,s}/\rho_p+\sum_i m_{i,s}/\rho_i}.
$$

r_int, r_0, r_1[s/m]는 동일 농도 기준 유효 저항, φ[1]는 부피 가산 가정의 표층 고분자 부피분율, φ_c[1]는 실험으로 정할 전환 농도, n[1]는 실험 적합 지수. 이 함수는 Talini의 원식이라고 주장하지 않는 구현 후보이며 r_0,r_1,n,φ_c의 범용 수치: not found. 농도 변화가 심하면 표층/내층 구획으로 돌아가 내부 질량까지 저장한다. Tg, 겔화, 기공 비움은 서로 다른 기작이므로 같은 플래그를 공유해도 같은 임계 농도를 공유하지 않는다.

Navrátil, Kolář, Zadražil, Štěpánek (2022), Pharmaceutical Research 39, 2017–2031은 약물 방출 제어용 코팅의 건조 동역학에서 자체 제작 셀과 열·물질전달·두께 변화 모형을 이용해 용제 확산계수를 추정했다. 직접 접근 가능한 상세 실험 원문은 확보하지 못했고 초록으로만 확인했다. D(C,T)의 수치 범위·정확한 그림 및 두께 범위: not found. 전이할 것은 독립 셀과 모델 추정 방법이지 계수가 아니다. https://doi.org/10.1007/s11095-022-03352-5 ; https://pubmed.ncbi.nlm.nih.gov/35927510/ .

### 2.4 다공질 전극: 수축과 기공 비움을 분리

Mohacsi, Ly, Hohlweck, Scharfer, Schabel (2025), The European Physical Journal Special Topics 234, 3099–3108, §2.3 Eq.(4)는 건조 중 두께와 중량을 함께 측정해 현재 빈 공간 비율을 산출한다. 기공 비움의 시작(OOP), 수축 종료(EOF), 건조 종료(EOD)는 별도 사건이며 Fig.6에서 OOP가 EOF보다 앞선다. https://doi.org/10.1140/epjs/s11734-025-01649-1 .

$$
\epsilon_{\rm void}
=1-\frac{m_{\rm dry}/\rho_{\rm dry}+m_{\rm sol}/\rho_{\rm sol}}{Ah}.
$$

m_dry,m_sol[kg]; ρ_dry,ρ_sol[kg/m³]; A[m²], h[m]; 분모는 현재 도막 전체 부피[m³]. 이는 현재 기체로 비어 있는 체적 비율이지 건조 완료 후 전체 기공률이나 액상 포화도와 항상 같은 양은 아니다. 부피 가산 가정과 고형분 밀도 추정이 필요하다. 음수 값은 입력/가정/측정 오차 경고로 처리하고 물리 상태로 채택하지 않는다.

**제안:** 다공질 상태 z∈{수축, 연결액체 수송, 불연속 잔류액체, 종료}를 추가한다. OOP·EOF는 순서를 독립 검증할 사건으로 기록한다. 액체 포화도 S_l=V_l/(V_l+V_void) [1], V_l=m_sol/ρ_sol, V_void=Ah ε_void [m³]. 분모가 0이면 정의 불가. 내부 수송 저항은 S_l·h·배합에 따른 실측 표로 제공할 수 있지만 임계 S_l과 투과계수 범용값: not found. 근거: 위 논문과 Mohacsi, Ly, Birg, Scharfer, Schabel (2025 권호/2024 온라인), EPJ Special Topics 234, 3089–3097, Fig.1: https://doi.org/10.1140/epjs/s11734-024-01402-0 .

### 2.5 층간 전달 및 인쇄 액적: 표면 건조와 구조의 불일치

다층 도막에 대한 제안(질량보존의 직접 유도):

$$
\dot m_{i,1}=-A J_{12,i},\qquad
\dot m_{i,2}=A J_{12,i}-A J_{2g,i},
$$

$$
J_{12,i}=K_{12,i}(C_{i,1}-C_{i,2}/H_{12,i}).
$$

1은 아래층, 2는 노출 위층. m[kg], J[kg/(m² s)], K_12[m/s]는 유효 층간 전달계수, H_12[1]는 평형 C_2/C_1의 국소 선형 근사, C[kg/m³]. 계면에서 두 물질의 활동도가 같아지는 비선형 관계가 필요하면 농도 분배식 대신 활동도를 이용한다. 다층 프라이머 구조의 이동은 단순 용제 확산만이 아니라 바인더·모세관 연결성에도 관련되므로 K_12만으로 접착을 계산하지 않는다. Burger et al., Figs.3–5, https://doi.org/10.1002/ente.202401668 .

Noh, Hwang, Lee, Cho (2024), ACS Applied Materials & Interfaces 16, 54304–54315는 잉크젯 OLED의 미세유동/겔화 구간 및 진공에서 잔류 용제 제거 후 가열을 구분했다. 대기 질소 조건의 혼합용제 건조 시간 증가가 가장자리 농축을 심화시키는 사례를 보고했다. 초록만 확인; 계수·시간별 원자료·진공 압력 세부값 not found. 전이할 것: 동일 총 잔류량이라도 형상·공간 분포가 품질에 영향을 미칠 수 있다는 구조 모형 분기. 전이 금지: 액적의 가장자리 유동을 넓은 평판의 1D 확산계수로 흡수. https://doi.org/10.1021/acsami.4c12291 ; https://pubmed.ncbi.nlm.nih.gov/39329312/ .

## 3. (c) 새 계수·관측 범위와 실패 한계

다음 수치는 '해당 실험에서 무엇이 측정되거나 설정되었는지'를 명시한다. 건조율은 플럭스이지 확산계수 D나 기막 k_g가 아니다. 열전달계수 α와 k_g도 다른 물리량이다.

| ID | 출처(저자/연도/학술지) | 수치/조건 | 분류와 제한 |
|---|---|---|---|
| C1 | Kumberg et al. 2021, Energy Technology 9, 2000889, Tables 2–4 | 물계 흑연 전극, 중량실험: 공기 80°C, 아래 가열판 50°C, 면적 9×9 cm², 상부 노즐 간격 20 mm, 아래 간격 36 mm. 열전달 35.0 W/(m² K)(TLC 독립 계측) 대 39.3(중량 초기 회귀); Table 4 건조율 각각 0.79, 0.89 g/(m² s) | 차이 약 12.3%는 두 추정법 비교이지 95% 불확도 아님. Table 3 건조막 83±5 µm, 로딩 72±5 g/m², 기공률 0.57. 각 중량 실험 적어도 3회 반복. 풍속 실제 m/s·저울 교정 불확도 not found. https://doi.org/10.1002/ente.202000889 |
| C2 | 같은 논문 §3, Table 5 | 열 Bi=0.0013, 물질전달 Bi'=0.3529 (저자 정의); Stefan/Ackermann 보정계수 초기 1.031/0.989 | 그 재료·장비에서 저자가 단순화를 검토한 값. 다른 농도 기준의 Bi와 숫자 직접 비교 금지. 고증기분율·진공에서 생략할 근거 아님. https://doi.org/10.1002/ente.202000889 |
| C3 | Burger et al., 2024 온라인/2025 권호, Energy Technology 13, 2401668, Table 4 | 35 W/(m² K)에서 0.75, 3, 6 g/(m² s) 건조율; 도막온도 각각 27.6–31.7, 49.9–51.4, 62.7–63.4°C. 실험 이슬점 −1~14°C | 특정 물계 전극 및 프라이머. 열전달 일정이어도 기상 습도와 온도가 바뀌면 동일 건조율 아님. https://doi.org/10.1002/ente.202401668 |
| C4 | Mohacsi et al., 2025, EPJ ST 234, 3089–3097, Figs.4–5 | Fig.4 건조막 114 µm, α=94.5 W/(m² K), 공기 75°C. Fig.5 고/저 건조율 1.75/0.65 및 3/1.13 g/(m² s), 면적 로딩 74, 84, 165, 281 g/m² | 기공 비움·박리 관측의 시험 조건. OOP의 단일 수학적 정의만으로 접착 저하 시작 예측이 부족하다는 저자 경고. 로딩의 정확한 습/건조 기준은 원문 입력표 재확인 후 사용할 것. https://doi.org/10.1140/epjs/s11734-024-01402-0 |
| C5 | Mohacsi et al., 2025, EPJ ST 234, 3099–3108, Fig.5 | 초기 면적 로딩 144 g/m², 점당 반복 n=3; 일부 조건에서 건조율 정량 불가로 가로축은 눈금 없는 건조 진행도 | 이 그림을 초 단위 시간곡선으로 추출하면 안 됨. https://doi.org/10.1140/epjs/s11734-025-01649-1 |
| C6 | Talini & Lequeux, 2023, Soft Matter 19, 5835–5845 | 근사해의 수치 확산방정식 대비 편차 15% 미만(저자 초록) | 수치 검증이지 실제 재료의 실측 오차·D 범위가 아님. D의 독립 측정 범위 not found. https://doi.org/10.1039/D3SM00522D |
| C7 | Lindenblatt, Senft, Mayr, Grabmann, Daub (2026-11-18 온라인), Energy Technology 14(11), e70707, §3 | 가시광 400–700 nm, 3.5 nm 간격, 1 Hz; 표 3의 광학 1765점, 잔류 수분 공정데이터 173058점, 참조 Karl Fischer 18시편 | 샘플 수의 분모가 서로 다르다. 양극의 상관 약함, 독립 검증 필요, 원자료는 요청 조건. 센서 교정에 대한 일반 불확도 not found. https://doi.org/10.1002/ente.70707 ; https://portal.fis.tum.de/en/publications/inline-quality-assessment-in-electrode-production-of-lithium-ion-/ |

**수치의 이동에 관한 판정(제안).** 등록 계수에는 배합, 온도, 수분/용제 조성, 두께, 공기 조성·압력, 노즐 형상·거리, 측정 방법, 실험 ID와 범위, 표준불확도, 출처를 붙인다. C1의 35–39.3은 한 장치의 두 방법에서 얻은 값이지 공장 전체의 표준 범위가 아니다. C1–C4에서 열전달 계수를 독립 측정하는 실험 방법은 이전할 수 있지만 계수 자체의 범용 사용은 불가하다. 식별된 k_g, D_skin, δ, K_12의 재료별 검증 가능한 범위·불확도 세트: **not found**. 과거 일반 조사에는 일부 독립 D 자료가 있으므로 그것과 별도로 등록한다.

전달 가능성의 실패 조건을 엔진 플래그로 만든다.

| 실패 조건 | 관측 신호 | 동작 | 근거 |
|---|---|---|---|
| 외부 전달 불균일 | 온도 지도에 건조 시작/종료 차이 | 패치 모형 및 국소 계수 | https://doi.org/10.1002/ente.202000889 |
| 내부 막 구조 형성 | 표면 농도 상승, 수축/질량감소 불일치 | 구획/표층 저항 모형, 유리화/겔화 어댑터 | https://doi.org/10.1039/D3SM00522D ; https://doi.org/10.1140/epjs/s11734-025-01649-1 |
| 바인더·결정구조 변화 | 접착력 또는 계면저항이 잔류량과 비단조 | 별도 구조/품질 관측 모형 | https://doi.org/10.1002/ente.202401668 ; https://doi.org/10.1016/j.mfglet.2024.09.036 |
| 액적 유동·겔화·가장자리 | 위치별 높이와 광학 특성 불일치 | 평판 균일 모형 적용범위 밖 | https://doi.org/10.1021/acsami.4c12291 |
| 센서 배합 이동 | 동일 센서 값에서 참조 잔류량 차이 | OOD, 별도 보정·검증 | https://doi.org/10.1002/ente.70707 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development |

## 4. (d) 공개 중량 곡선과 층간 결함 자료

### 4.1 실제 데이터 위치 및 계측 불확도

| ID / 공개 원문 | 측정량·그림/표 위치 | 도구 및 불확도 | 쓸 수 있는 검증 / 제약 |
|---|---|---|---|
| D1 Kumberg et al. (2021), Energy Technology 9, 2000889 | Table 1 고형분 배합; Table 2 건조 경계; Table 3 건조막 두께/로딩; Table 4 독립 열전달 vs 회귀; Fig.12 실측 용제 로딩·온도와 단일/분포계수 예측, Fig.7 열전대와 IR 비교 | Sartorius MC1 LC12005 정밀저울, 열전대, IR; 건조 두께 50점 계측, 중량곡선 최소 3회 반복. Table 3 ±값은 보고된 산포이며 저울 확대불확도·개별 시편 CSV not found. | 질량곡선의 모델 차이가 오차막대보다 작은 사례. Fig.7과 12는 서로 다른 조건/기판이 포함되므로 무조건 동일 쿠폰 데이터로 결합하지 않는다. https://doi.org/10.1002/ente.202000889 ; https://publikationen.bibliothek.kit.edu/en/1000127917 |
| D2 Costa, Brogden, Young, Ou, Hernandez-Serrano, Stantchev, Bon, Pickwell-MacPherson (2024), Langmuir 40, 25023–25033 | Fig.10(a,b) Latex 2/3의 중량 수분과 THz 가중 평균 비교; Fig.11(a,b) 건조속도; 0.05 mL 액적, 실온, 15×15 픽셀 1 mm 간격 약 2분/지도 | 분석 저울, THz-TDS. THz 관측은 석영 접촉 부근 약 60 µm 깊이; 중량 측정은 별개 액적을 동시 건조. 저울의 교정 불확도/곡선 CSV not found. | 전체 평균과 국소 수분의 관측 연산자 검증. Latex 2의 균열 및 가중치 가정 때문에 불일치가 더 큼. 평판의 k_g/D 보정용이 아님. https://doi.org/10.1021/acs.langmuir.4c03103 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11603779/ |
| D3 Mohacsi et al. (2025), EPJ ST 234, 3099–3108 | Fig.6 위쪽: 면적 로딩, 막두께, 계산된 빈 기공률; 아래쪽: 3σ 두께 변동/반사 강도; OOP, EOF, EOD. Fig.5는 눈금 없는 진행도 | 양면 색수차 공초점 센서, 중단한 시편의 건조 전후 중량, Eq.(4). Fig.5 반복 n=3; 센서별 확대불확도와 원시 시계열 not found. | 두께/구조와 잔류량을 동시에 비교. Fig.5는 시간곡선이 아니다. https://link.springer.com/article/10.1140/epjs/s11734-025-01649-1 |
| D4 Mohacsi et al. (2025), EPJ ST 234, 3089–3097 | Fig.4 시간별 산란 신호 및 현미경 기공 관통; Fig.5(a–d) 고→저 건조율 전환시간 vs 접착력 및 Aqm | 산란광 센서, 현미경, 접착 시험. 데이터는 저자에게 요청, 교정 불확도 및 완전한 질량/접착 짝지은 CSV not found. | 공정 이력과 품질의 인과 후보. 모든 재료의 전환점 합격 규격은 아님. https://link.springer.com/article/10.1140/epjs/s11734-024-01402-0 |
| D5 Burger et al. (2024/2025), Energy Technology 13, 2401668 | Fig.2 프라이머 A–C와 단층의 접착력/계면저항–건조율, Fig.5 약 120/200 s 동결 단면(관통 약 160 s), Fig.7 SBR100/50/0·프라이머 C 접착력, SI S1 층간 박리 | 90° 박리, AMETEK LS1 10 N 로드셀, 폭 30 mm, 600 mm/min, 10 kg 압착 롤러; Fig.2 오차막대 있음. 로드셀 교정 확대불확도 및 각 곡선 원시 행 not found. | 실제 다층 데이터. 공개 추가 데이터 meta.zip 508.4 MB, Zenodo v1; 내부 내용은 미확인. https://doi.org/10.1002/ente.202401668 ; https://publikationen.bibliothek.kit.edu/1000175945/155423443 ; https://zenodo.org/records/13880280 |
| D6 PVDF/Al 연구, 2024, Manufacturing Letters 41 Supplement, 304–309, 52nd NAMRC | Fig.4 건조막 두께, Fig.5 블레이드 갭과 박리, Fig.6 온도별 180° 박리, Figs.7–9 SEM/DSC/XRD | 접착력 N/m; 150/200°C는 테이프 쪽 파괴로 진짜 PVDF/Al 접착력의 하한만 관측. 하중 교정 불확도/원시 중량시간곡선 not found. 저자 전체 명단 이번 검색에서 확인되지 않음. | 바인더 이동 이외 온도·결정구조 효과 분리. 자동차 층간 접착과 동일 대상 아님. https://doi.org/10.1016/j.mfglet.2024.09.036 |
| D7 Lindenblatt et al. (2026), Energy Technology 14, e70707 | §3, Table 3, 잔류 수분 참조 KFT 18개, 박리/접착 111개, 접촉저항 54개, 광학 1765점 | 온라인 로딩센서 2개, Karl Fischer coulometer 851 Titrando 및 874 Oven Sample Processor; 광학 400–700 nm. 측정오차의 완전한 표, 공개 CSV not found(요청 조건). | 소프트센서 관측 연구. 공개된 것은 논문 데이터 요약이며 173058점 전체를 독립 검증 시편으로 세면 안 됨. https://doi.org/10.1002/ente.70707 |

D5의 PDF Fig.2(논문 4/10쪽, PDF index 3)는 페이지 이미지까지 확인했다. 예를 들어 SBR100 on Primer C의 박리 강도가 건조율 0.75→6 g/(m² s)에서 대략 43→23 N/m로 읽힌다. 이는 그림에서 시각 판독한 **근삿값**이며 원시 표의 값이 아니다. 오차막대의 정의와 수치 판독 불확도를 확인하기 전에는 이 숫자로 적합/합격 채점을 하지 않는다. 원문 §2.2의 저자 보고로는 0.75에서 단층 대비 약 260% 접착 증가; 조성/비교군에 한정된다. https://publikationen.bibliothek.kit.edu/1000175945/155423443 .

D5의 Fig.5 단면 및 SI S1 관련 설명에서는 SBR0 on Primer C의 낮은 건조율에서 프라이머-전극 층간 박리도 발생했다. 따라서 '건조율은 낮을수록 무조건 좋다'라는 전이도 금지한다. 이는 정량적인 층간 결함 발생률 표는 아니다. Zenodo DOI https://doi.org/10.5281/zenodo.13880280 , meta.zip MD5 910e4d503c73226070200706225fbac3는 저장소의 파일 식별자; 파일 내부 종류·개별 결함 데이터 및 원시 곡선의 존재 여부는 not found(미열람). 원 논문 https://doi.org/10.1002/ente.202401668 .

D6의 정량 반례(논문 §3 Fig.6, 8 wt% PVDF 용액, 200 µm doctor blade gap, 갭은 실제 습도막 두께가 아님):

| 건조 온도 | 평균 박리강도 N/m | 관측 형태 |
|---|---:|---|
| 실온 | 9.72 | PVDF/Al 계면 |
| 50°C | 5.08 | PVDF/Al 계면 |
| 75°C | 7.06 | PVDF/Al 계면 |
| 100°C | 114.90 | PVDF/Al 계면 |
| 150°C | >531.84 | 테이프 파괴, 진짜 접착력 하한 |
| 200°C | >665.80 | 테이프 파괴, 진짜 접착력 하한 |

출처 https://doi.org/10.1016/j.mfglet.2024.09.036 . 이것은 특정 PVDF 단층–알루미늄 계면의 직접 측정이지, 잔류량을 동일하게 제어한 자동차 도장 실험이 아니다. 고온에서 결정 변화가 동반된다는 관측으로부터 페인트에서 200°C를 사용하라는 권고를 도출하지 않는다. 기기 상한에 걸린 경우와 다른 계면 파괴를 같은 숫자 회귀의 정확한 타깃으로 취급하면 안 된다.

### 4.2 품질 방정식은 건조 모델과 구분

제안하는 기록 및 단위:

$$
P_{\rm peel}=\bar F/b \ [{\rm N/m}],\quad
d_{\rm defect}=N_{\rm defect}/A_{\rm inspect}\ [{\rm m^{-2}}],
$$

$$
f_{\rm area}=100A_{\rm defect}/A_{\rm inspect}\ [\%],\quad
p_{\rm fail}=N_{\rm failed}/N_{\rm inspected}.
$$

F[N]는 규정 구간 평균 힘, b[m]는 폭, A_inspect[m²] 검사 영역, N은 개수. 박리 각도·속도·파괴 위치를 함께 저장하고 다른 시험법 N/m을 서로 등가라고 가정하지 않는다. Burger et al. 방법 및 PVDF/Al 반례: https://doi.org/10.1002/ente.202401668 ; https://doi.org/10.1016/j.mfglet.2024.09.036 .

측정 모형의 후보:

$$
\Pr(Y_{\rm intercoat}=1\mid x)=\operatorname{logit}^{-1}
(\beta_0+\beta_q q_f+\beta_g G_f+\beta_T I_T+\beta_r r_{\rm mat}).
$$

Y는 지정 검사에서 정의한 층간 결함 유무; q_f[g/m²]는 종료 잔류량, G_f[예: kg/m³]는 층간 농도차, I_T[K s]는 사전 정의한 열 이력, r_mat[1]은 배합 또는 범주형 변수, β는 해당 입력 단위를 상쇄하는 추정계수. 이는 데이터 수집 후 비교할 통계 후보이며 β나 함수 형태가 위 연구로 검증된 것은 아니다. 재료/파괴 위치별로 별도 보정한다. 같은 종료 잔류량에서 다른 이력을 주는 실험 없이는 β를 인과적 레버로 해석할 수 없다.

**공백:** 다음 코팅 직전 동일 시편의 용제별 질량과 이어진 실제 도장 계면 결함의 개수/접착 강도, 전체 공기 이력, 독립 물성, 기기 불확도까지 제공하는 2021–2026 공개 원자료는 **not found**. D5의 젖은 두 층 동시 도포 및 D6의 기판 접착은 각각 가장 가까운 이웃 증거지만 동일 문제가 아니다. 기존 보고서의 2011 자동차 핀홀 자료를 보완하는 최근 공개 쌍 데이터가 확보되었다고 결론 내리지 않는다.

## 5. 통계·머신러닝·제어 분야의 전이

### 5.1 관측 연산자와 식별성

제약의 PAT는 센서 신호와 실제 화학량을 분리한다. 이를 상태공간으로 나타내는 자체 구현 설계:

$$
x_{k+1}=F_{\theta}(x_k,u_k,\Delta t_k)+w_k,\qquad
y_k=H_{\psi}(x_k,u_k)+v_k .
$$

x는 용제 질량·온도·막 상태, u는 온도·유량·공기 농도 등 입력, θ는 물리 계수, ψ는 센서 보정, w 및 v는 각각 모델 및 측정 오차. H를 센서마다 정의한다. 전체 질량 H_mass=m_bare+m_dry+Σm_i [kg], 단위면적 중량이면 A로 나눈다. 국소 광학은 공간 가중치 및 재료별 스펙트럼 보정이 필요하다. 예를 들면 Costa et al. Eq.(2)의 가중 평균 형태:

$$
\overline W=\frac{\sum_{\ell}w_\ell W_\ell}{\sum_\ell w_\ell},
$$

W_l은 픽셀별 수화량(해당 보정의 분모), w_l[1]은 가중치. 제한된 측정 깊이·액적 모양 때문에 전체 질량과 다를 수 있다. 원 연구는 Latex 2에서 특히 불일치가 큰 것을 보고했다. https://doi.org/10.1021/acs.langmuir.4c03103 .

2026년 11월 18일 온라인 출판된 Lindenblatt et al.은 흑연 음극 밝기–수분 상관이 양극에서 재현되지 않는다는 결과와 제한된 표본·독립 검증 필요성을 명시한다. 온라인 로딩과 KFT를 교차 확인했으나 결함이 보이는 영역·가장자리 등을 제외한 시편을 택한 절차(§3.1)는 불량 전반의 검출 성능 평가로 바로 사용할 수 없다. 이 연구는 2026년 말 시점의 방법론 동향이지 범용 ML 정확도의 근거가 아니다. https://doi.org/10.1002/ente.70707 .

**식별성 검사(제안):** 모형 매개변수 θ_a의 작은 변화에 대한 정규화 민감도 행렬 S_{ja}=∂(ŷ_j/s_yj)/∂(θ_a/s_θa). s는 사전 선언한 양수 스케일이며 S는 무차원. S^T W S (W는 무차원 가중치)의 특이값/상관을 평가한다. 중량 데이터만으로 k_g와 내부 저항의 상관이 커지면 여러 두께·유속 조건, 순수 용제 증발, 표층/내층 센서로 분리한다. 분리할 수 없으면 유효 저항 하나만 적합한다. 이 수학적 제안의 실험 설계 근거: Kumberg의 독립 열전달 측정, Costa의 공간 정보, 제약 Q14의 변수/독립 검증 원칙. https://doi.org/10.1002/ente.202000889 ; https://doi.org/10.1021/acs.langmuir.4c03103 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development .

### 5.2 상태 기반 다단 건조와 경제성

Mohacsi et al.의 전극 연구에서는 초기·후기 빠른 건조, 중간 바인더 이동 민감 구간 저속의 전략을 분석했다. Fig.5에서 산란광 변화와 접착력 감소가 연결되지만 그들이 검토한 단일 전환점 정의만으로 접착 감소의 시작을 충분히 설명하지 못해 사례별 기준을 제안한다. https://doi.org/10.1140/epjs/s11734-024-01402-0 .

공정 제어와 OR의 전이(본 프로젝트 설계, 구현 검증 미실행):

$$
\min_{u_{0:N-1},t_f} \sum_{k=0}^{N-1}
[c_E P_k\Delta t_k+c_t\Delta t_k]
+c_{\rm scrap}\hat p_{\rm fail},
$$

$$
\text{s.t.}\quad x_{k+1}=F_\theta(x_k,u_k,\Delta t_k),\quad
q_{i,f}+U_{q_i}\le q_{i,\lim},\quad
T_k\le T_{\lim},\quad
\Pr(Y_{\rm intercoat}=1)\le p_{\lim}.
$$

P[kW], Δt[h]이면 c_E[통화/kWh], c_t[통화/h], c_scrap[통화/부품]이며 목적함수 단위는 통화/부품(공유 장비 전력은 할당 규칙 필요). q 및 U 동일 단위[g/m²], T 및 한계[K], p는 확률. U는 승인된 한쪽 불확도 여유를 적용한다. 미검증 품질확률은 비용 함수에 추정값처럼 넣지 말고 품질 판정 불가 혹은 보수적 제한으로 처리한다. 모형 예측제어(MPC)로 재계산할 수도 있으나 현재는 고정 레시피의 유한 후보 비교부터 시작한다. 구역 가열기/팬/환기·안전 한계는 외부 승인 입력으로만 사용한다. 설비 안전제어를 이 축약식으로 대체하지 않는다. 근거는 위 다단 건조 사례 및 Q14의 사전 성능 기준이며 경제식 자체는 연구 설계다. https://doi.org/10.1140/epjs/s11734-024-01402-0 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development .

## 6. (e) held-out 검증 — 공개자료 조건 이동과 신규 봉인실험

### 6.1 H-A: 전극 공개 중량곡선 재현 (기초 물리 교차 검증)

출처: Kumberg et al. 2021, Tables 1–4, Fig.12, https://doi.org/10.1002/ente.202000889 .

| 항목 | 동결할 내용 |
|---|---|
| 대상 | 물계 흑연 전극; 질량곡선과 막온도를 구분해 Fig.12의 실측점만 사용 |
| 초기 입력 | 습혼합물 고형분 44 wt%; 건조 고형분 로딩 72±5 g/m², 도막 건조 두께 83±5 µm(표 3 집계). X_0=(1−0.44)/0.44=1.2727 kg-water/kg-dry; 평균 로딩 기준 초기 q=91.64 g/m², 면적 0.0081 m²일 때 0.7423 g. 계산 예시이며 개별 쿠폰 초기값이 아니다. |
| 입력 이력 | 도포 후 상부 건조기 80°C, 하부 판 50°C, 간격 상부 20 mm/하부 36 mm, 동결한 독립 TLC α=35 W/(m² K), 동판 두께 10 µm. 해당 시험에서 실측 기체 이슬점·초기 막온도·실제 시작 지연·가로 α 지도는 원시 시계열 미확인. 일정값 임의 대입 시 감도 시험으로만 분류. |
| 보정 금지 | 검증곡선의 초기 기울기로 α=39.3을 다시 맞추거나 전체 Fig.12에서 물성을 적합하지 않는다. 논문 자체 회귀값은 별도 진단 비교로만 사용. |
| 출력 | X(t)[kg/kg], q(t)[g/m²], 질량 m(t)[g], 막온도[°C], 종료점 q_f 및 건조 전환 시각[s]. 각 시각 실제 측정점만, 예측 곡선은 truth 금지. |
| 데이터 확보 | Fig.12 실측점과 오차막대, Table 3 집계. 원시 CSV와 각 쿠폰의 입력 이력·기기 확대불확도는 not found. 현재는 그림 기반 조건부 재현 후보. |
| 상태 | 독립 계수 측정이라는 장점이 있지만 공개 논문 일부 결과를 이미 읽었다. 진정한 블라인드 또는 합격 RMSE는 **not found / 미실행**. |

보정 데이터와 검증 데이터를 다른 실험에서 가져오는 원칙을 지킨다. Fig.7의 IR 실험은 Table 2에서 건조온도 48°C, PET, 10×14 cm²로 중량실험과 다르므로 이를 H-A의 온도 참값으로 섞지 않는다.

### 6.2 H-B: 다공질 전환점·다층 구조에 대한 새로운 조건 이동 검증

- 자료: Mohacsi et al. Fig.5(a–d), https://doi.org/10.1140/epjs/s11734-024-01402-0 ; 후편 Fig.6 https://doi.org/10.1140/epjs/s11734-025-01649-1 .
- 분할 제안: Fig.5(a,b,c)의 1.75→0.65 g/(m² s) 조건에서 물리 상태 변화와 센서 대응을 개발, (d)의 3→1.13 g/(m² s), 74 g/m² 조건 전체 전환 실험을 held-out 조건으로 지정. 전환시간 s는 논문의 개별 실험 설정을 사용한다. 초당 플럭스 값은 장치의 기준 건조율이며 후기 순간 실측 플럭스 전체가 아니다. (d)의 온도/습도·유속·초기 질량·정확한 로딩 기준·실험별 시간 설정 원시표를 얻기 전에는 정량 forward 계산을 승인하지 않는다. **입력 완전성 not found**.
- 출력: 전환 시각[s], 접착력[N/m], 센서 원 단위와 기공 비움 시작 시각; 면적당 잔류량[g/m²]이 함께 측정된 경우만 추가 채점. Fig.5의 접착 데이터로 건조 질량 예측을 대체하지 않는다.
- 대조: 단일 시간 기준, 기존 q-only, q+구조 상태의 세 후보를 같은 입력으로 비교한다. 더 복잡한 모델이 측정 불확도보다 작은 개선만 보이면 단순 후보 유지.
- 별도 다층 자료: Burger의 Fig.2 및 Fig.7, Zenodo meta.zip https://zenodo.org/records/13880280 . Primer C 전체 조성을 독립적으로 봉인하고 Primer A/B 및 단층으로 보정한 파라미터를 전이하는 것은 재료 이동 검증에 해당한다. Primer C의 배합별 물성·원시 입력을 얻은 뒤에만 수행. 이미 본 문헌 숫자를 바탕으로 고른 가설은 새 쿠폰으로 검증해야 한다.

### 6.3 H-C: 실제 도장 신규 봉인 검증 — 실행 가능한 사전 등록 예

아래 값은 **예시 설계**이지 공개 연구의 실제 시편 데이터나 안전한 운전 규격이 아니다. 사용자 배합·설비의 승인 범위에서만 채택한다. 출발 근거는 독립 전극 경계 측정, 두께–중량 계측, ICH의 독립 분석 검증 원칙이다. https://doi.org/10.1002/ente.202000889 ; https://doi.org/10.1140/epjs/s11734-025-01649-1 ; https://database.ich.org/sites/default/files/ICH_Q14_Guideline_2023_1116_1.pdf .

| 사전 고정 요소 | 제안 예 |
|---|---|
| 시편 | 단일 물계 비반응성 배합, 비투과 쿠폰 0.0100 m², h0=100 µm, 실측 예시 밀도 1100 kg/m³, 고형분 40 wt%, 단일 물 용제 60 wt%. 초기 m_wet=1.10 g, m_solid=0.44 g, m_sol=0.66 g, q0=66 g/m². 실제 시험은 각 시편의 실측 초기값을 동결. |
| 개발 조건 | 동일 배합, 별도 시편, h0 75/125 µm 및 일정 유속·온도 조합. 독립 순수용제 증발·막 확산/평형 시험. 예시 선택이지 문헌 물성값 아님. |
| 보류 입력 | 100 µm 시편, t=0–60 s 공기 25°C/u=0.5 m/s, 60–180 s 35°C/u=1.5 m/s, 180–240 s 25°C/u=0.5 m/s. 유입 물 분압 예시 1000 Pa 일정, P=101325 Pa; T_f(0)=25°C. 노출 면적 고정, 이면 경계는 시험 치구의 실측 열유속(단열 치구라면 0 W/m²를 확인하고 가정 표시). 실제 유속·온도·분압 로그가 이력의 기준. |
| 계측 | 0,15,30,60,90,120,180,210,240 s 중량, IR 온도, 두께. 시편 훼손 없이 연속 중량 측정; 종료 GC/KFT 등 해당 용제의 독립 참조; 후속 도장과 본소성 레시피 고정, 동일 ID로 외관 및 접착 측정. |
| 참값/오류 | q(t)=(m_coupon−m_bare−m_solid)/A [g/m², 질량 g 사용], q_f=q(240s), e_j=pred−obs [g/m²]; 온도 °C, 전환점 s, 결함 개/m², 박리 N/m. 개별 품질 한계는 승인 규격으로만 입력. |
| 블라인드 운영 | 동일 배합의 개발/평가 시편은 독립 코팅 배치로 분리. 시편 ID, 실제 입력 로그만 개발자에게 공개; 결과는 다른 평가자가 봉인. 예시 3개 독립 평가 배치는 검증 설계 초기값일 뿐 통계적 충분성을 보장하지 않는다. |
| 대조군 | 기막 단독, 기존 직렬저항, 두 구획+패치; 같은 물성·입력 이력 및 같은 평가 기준으로 비교. |
| 상태 | 입력 이력까지 명시한 설계 사례이며 실측 실행 결과·계수·오차·허용 공정 규격 not found. |

### 6.4 사전 허용오차와 계측 능력

규제기관의 Q14/ICH Q2(R2)에서 분석 대상·목적·요구 성능·독립 validation을 분리하는 관점을 차용하고, 원 M128의 V&V 계약을 적용한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q14-analytical-procedure-development ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

1. 현장 배합의 허용 잔류량 q_lim 및 실제 결정 여유로부터 허용 모델오차 ε_end[g/m²]를 결과 보기 전에 결정한다. 예를 들어 공정 의사결정 여유 5 g/m² 중 40%인 2 g/m²를 모델오차 예산으로 배정하는 **가상의 예**를 사용할 수 있다. 현장 규격 not found.
2. 실측 질량의 표준불확도 u_m, u_bare, u_solid[g], 면적 u_A[m²], 시간 u_t[s]를 장치 교정·반복실험으로 구한다. 독립 가정 하의 직접 미분:
$$
u_q^2=\frac{u_m^2+u_{\rm bare}^2+u_{\rm solid}^2}{A^2}
+(q u_A/A)^2+(\dot q u_t)^2 .
$$
공분산이 존재하면 포함. 그림의 판독 불확도 u_digit 및 관측 이력의 독립 입력 불확도 u_input, 수치해 오차 u_num을 별도 산정한다.
3. U_val=k sqrt(u_q²+u_digit²+u_input²+u_num²). k는 목표 포함확률에 맞게 결정, 모든 항[g/m²]. 기기 사양의 분해능, 정확도 한계, 반복 SD를 같은 1σ로 취급하지 않는다. 참조 https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty .
4. 점별 오류 e_j=q_pred−q_obs, MAE=Σ|e_j|/N, RMSE=sqrt(Σe_j²/N), N=해당 독립 시험의 비교시각 개수(배치 수 아님). 종료점 e_f, 최대 |e_j|, 목표 통과 시각 오차[s] 별도. 예시 ε_RMSE=3 g/m², ε_end=2 g/m²를 결과 이전에 승인하고 실제 계측능력이 충족될 때만 사용한다. 초기 q0=66 g/m² 대비 ε_end는 약 3.0%이다. 이는 연구 설계 수치, 문헌 표준 아님.
5. |e_f|+U_val≤ε_end는 pass, |e_f|−U_val>ε_end는 fail, 사이/누락은 inconclusive. 여러 배치의 평균 오류로 나쁜 배치의 종료 오차를 가리지 않는다. 센서에 대해서도 배치 분리된 참조 분석을 사용하고 관측되지 않은 재료로 외삽하지 않는다.
6. 동일 시편의 후속 결함·박리를 예측할 때는 결함률 및 접착에 별도 허용오차·신뢰구간 설정. 층간 파괴 위치를 맞추지 못하거나 테이프 파괴처럼 하한만 관측되면 별도 검열 모형/범주 판정 사용. 정량 품질식의 독립 합격 근거 not found.

## 7. 공통 물리 엔진 구현: 변경할 것만

기존 M128의 수지·이산화와 충돌하지 않는 추가 항목(제안):

| 새 데이터/인터페이스 | 역할 |
|---|---|
| patch_id, exposed_area_m2, flow_geometry, alpha_map, local_u, source_id | CAD 면별 기상 경계, 독립 전달계수 보정 |
| material_regime, skin_resistance, pore_void_fraction, OOP/EOF/EOD timestamps | 기작별 상태와 전환 사건(불필요한 경우 미사용) |
| coat_stack, interface_id, q_i_layer, binder/structure proxy | 다음 도장 후 이전 층의 상태를 유지하며 층간 이동 |
| observation_operator, sensor_depth, spatial_footprint, reference_method, calibration_version | 질량/IR/NIR/THz/산란광의 서로 다른 관측 범위 명시 |
| calibration_run_ids, heldout_batch_ids, envelope, uncertainties, decision_contract | 검증 및 보정의 분리 |
| quality_observable, failure_plane, censored_lower_bound | 접착력·결함 독립 관측과 검열값 |
| validity=valid/uncalibrated/extrapolated/invalid, error_verdict=pass/fail/inconclusive | 적용성 상태와 독립 검증 결과 분리 |

매 스텝 A_j∫J_ij dt를 동일한 부품 손실·기체 유입·잠열에 반영한다. 층간 전달은 내부 상쇄가 되어야 한다. 전환 사건, 온도/유량 경계 변화, 다음 도포 시각에서 스텝 분할; 한 스텝 제거량이 보유량보다 큰 경우 양수 보존 적분 또는 서브스텝 사용. 기상 농도 역전 시 응축/재흡수 모델이 없으면 invalid. 저장-복원에는 패치/층별 질량, T, 구조 상태, 기체 상태, 전환 이벤트, 보정·계수 버전, 시간 및 에너지 누적을 포함한다.

검증 항목: 전체 질량 수지, 내부 층간 이동 상쇄, 패치 면적 합 1, 동일 입력에서 Δt 수렴, 중량 관측과 부분 센서 관측의 단위·분모 체크, 상태를 초기화하지 않는 저장-복원 및 다음 도장 연결. 도막 형상을 지배하는 측면 이동 또는 다성분 상분리 등 범위 밖 물리는 모델 실패로 표지한다. 근거: https://doi.org/10.1002/ente.202000889 ; https://doi.org/10.1140/epjs/s11734-025-01649-1 ; https://doi.org/10.1002/ente.202401668 ; https://doi.org/10.1021/acs.langmuir.4c03103 .

## 8. 최근 동향에 대한 최종 판정 및 남은 한계

2021–2026에 걸친 실제 원 논문·기관·표준에서 확인한 변화는 독립 열전달 계측과 공간 분포(2021), 제약의 농도 의존 확산 역추정 및 NIR(2022), 유리상 표층 근사의 민감도(2023), 다층 프라이머와 공간 수화 계측(2024), 기공 비움 사건의 인라인 검출(2024–2025), 재료에 따른 소프트센서 전이 실패(2026)다. 이 시간순 관찰은 선택 문헌들의 결과이며 전체 분야의 문헌계량적 추세를 주장하지 않는다.

결정: 범용 모델에 새 숫자를 하드코딩하지 말고 전극·수지·인쇄·제약의 개별 어댑터와 관측 계약을 추가한다. 제약의 수치 잔류 용제 규제 한계를 자동차/배터리 품질 기준으로 옮기지 않으며, 공개 그래프를 보았다는 이유만으로 독립 검증을 완료했다고 기록하지 않는다.

한계: 일부 출판사에서 본문 직접 접근 차단; PDF 페이지 이미지 일부 조회 실패; 최신 2026 논문의 전체 원시 데이터는 요청 조건; Burger Zenodo ZIP 내부 미열람; 계수 D_skin/k_g/K_12의 독립 범위·교정 불확도, 동일 자동차 시편의 잔류 용제–층간 결함 완전 대응 원시자료는 not found. 실제 시뮬레이션이나 held-out 오차 계산은 미실행. H-C 조건·허용오차 예시와 상태 설계는 연구자의 제안이며 사용자 승인된 생산조건이 아니다.

## 9. 최종 권고–근거 매핑: 이 시각이 우리 경우에 바꾸는 것

| 변경 권고 | 근거 URL |
|---|---|
| A01. 단일 평균 기막만 사용하지 말고 필요한 경우 면적 패치와 독립 열전달 계수 지도 추가 | https://doi.org/10.1002/ente.202000889 |
| A02. 표층 농도/저항, 유리화·겔화·다공질 기공 비움을 재료별로 분리 | https://doi.org/10.1039/D3SM00522D ; https://doi.org/10.1007/s11095-022-03352-5 ; https://doi.org/10.1140/epjs/s11734-025-01649-1 |
| A03. 질량, 두께, 온도, 성분별 참조 분석과 센서 관측 연산자 분리 | https://doi.org/10.1021/acs.langmuir.4c03103 ; https://doi.org/10.1016/j.xphs.2022.04.009 ; https://doi.org/10.1002/ente.70707 |
| A04. 시간 고정 레시피 외에 구조 전환점 기반 다단 건조 후보를 비교하되 전환점 기준은 사례별 검증 | https://doi.org/10.1140/epjs/s11734-024-01402-0 ; https://doi.org/10.1140/epjs/s11734-025-01649-1 |
| A05. 다층 상태 유지 및 wet-in-wet 허용, 접착/계면 파괴 독립 기록 | https://doi.org/10.1002/ente.202401668 ; https://zenodo.org/records/13880280 ; https://doi.org/10.1016/j.mfglet.2024.09.036 |
| A06. 잔류량 단독 불량률 금지, 인쇄 액적의 기하·유동은 별도 분기 | https://doi.org/10.1021/acsami.4c12291 ; https://doi.org/10.1002/ente.202401668 |
| A07. 소프트센서 보정·검증을 독립 배치로 분리하고 재료 이동 시 재검증 | https://doi.org/10.1002/ente.70707 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q2r2-validation-analytical-procedures ; https://database.ich.org/sites/default/files/ICH_Q14_Guideline_2023_1116_1.pdf |
| A08. H-A 공개 전극 곡선과 H-B 구조·접착 조건 이동을 재현 후보로, H-C 신규 도장 봉인시험을 실측 승인 경로로 | https://doi.org/10.1002/ente.202000889 ; https://doi.org/10.1140/epjs/s11734-024-01402-0 ; https://doi.org/10.1002/ente.202401668 ; https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty |
