---
id: M126-webgpt
question_id: M126
domain: manufacturing-processes
source: webgpt
title: 부품 표면 세정 후 잔류 오염과 부착력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_CLEAN 행의 공정 모델·실측 연결 한계
---
# M126 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M126 연구 보고서 — 코팅 전 부품 표면 잔류 오염의 축약 물리 모델

조사 기준일: 2026-11-28. 대상: 배터리 부품, 금속 가공품, 도장·코팅, 조립 및 취급 공정의 이산시간 제조 시뮬레이션.

## 0. 결론과 증거 등급

**권고: 잔류 오염 면밀도에 대한 단계별 질량수지(제거·재부착·헹굼·대기 중 재오염)를 기본 모델로 채택하고, 젖음성은 별도 관측 모델, 경화 후 접착강도는 별도의 재료·코팅별 검증 모델로 둔다.** 오염 제거율을 접착강도에 직접 비례시키지 않는다. 유막 제거의 비선형 거동과 잔류량은 Yan, Sáez 및 Grant(1997)의 실험, 후기 1차 제거는 Beaudoin, Grant 및 Carbonell(1995)의 실험·이론, 오염층과 접촉각 관계는 Becker 등의 XPS 연구(2016), 젖음과 접착의 분리는 Li 등의 에폭시 젖음 연구(2025)와 Radilla 등의 코팅 실험(2024)이 각각 뒷받침한다. 이들을 연결한 범용 축약 모델 자체는 본 보고서의 제안이지 출판물에서 통합 검증된 모델이 아니다.

근거: https://doi.org/10.1002/aic.690430127 ; https://doi.org/10.1021/ie00037a018 ; https://doi.org/10.1177/0263617416645110 ; https://doi.org/10.1016/j.porgcoat.2025.109467 ; https://doi.org/10.3390/polym16142073 .

| 등급 | 의미 | 이번 보고서의 판정 |
|---|---|---|
| 확립 | 명시된 가정 안의 물리식, 표준의 적용 범위, 해당 논문에서 관찰된 결과 | 질량수지, 이상 표면의 Young 식, 후기 유막 제거의 1차 근사, 시험 조건별 관측 |
| 통상 실무 | 공식 시험 방법과 측정 절차에 기반한 공정 관리 방식. 모든 공장이 동일하게 시행한다는 뜻은 아님 | 추출 NVR, 접촉각, 수용성 염 추출, pull-off |
| 조건부·논쟁적 | 특정 조건에서는 성립하나 다른 조건으로 일반화할 근거가 부족하거나 반례가 있음 | 표면에너지 증가만으로 접착 증가 예측, 접촉각 하나로 잔류 질량 추정 |
| 제안 | 엔진 구현·계측·검증을 위해 본 보고서가 설계한 방식 | 단계별 지수 완화, 유막과 수용성 잔류의 상태 분리, 검증 계약 |
| not found | 검색한 공개 자료에서 필요한 정량 근거를 확인하지 못함 | 범산업 제거 계수, 완전한 질량-젖음-접착 동시 공개 데이터, 독립 블라인드 검증 결과 |

검색은 일반 웹 검색과 원 논문·저자 공개본·공식 표준 소개 페이지를 대상으로 수행했다. 주요 탐색 범위는 유막 세정 동역학, 수계 계면활성제와 유막, XPS와 접촉각, 강판·고분자 코팅 젖음/접착, NVR 및 염 추출, 측정 불확도와 검증이었다. 공개 표준은 열람 가능한 적용 범위만 인용한다. 일부 PDF 그림의 스크린샷은 조회 오류로 확인하지 못해 텍스트에 나타난 표·식·그림 설명을 사용했다. 2026년 에폭시 접착 논문은 초록과 기관 서지까지 확인했으나 전문의 상세 실험표는 확인하지 못했다. not found는 문헌 부재를 증명하는 표현이 아니라 이번 조사에서 확인 실패한 항목이다.

가정: 표면 면적과 기재 재료, 오염물 종류, 세정·헹굼·건조·이송 단계의 시작/종료 시각을 입력으로 얻을 수 있다. 첫 버전은 접근 가능한 표면, 대표 유막과 수용성 잔류물, 지정된 코팅 및 경화조건을 대상으로 한다. 실제 물리 시간 단위는 s이며 공장 이벤트 틱과 분리한다. 형상·액체 포켓·다공질·반응층은 별도 확장 대상이다. 본 보고서의 설계 숫자와 예제 숫자는 실험 문헌에서 가져온 값이 아니며 반드시 구분하여 표시한다.

## 1. (a) 공정 경계와 측정 계약

### 1.1 경계

제안하는 경계: 마지막 가공 또는 취급으로 오염된 부품의 세정 직전 상태 → 세정액 접촉 → 헹굼 → 배액·건조 → 취급 및 대기 → 코팅 직전 상태. 이후 코팅 도포·경화·접착 파괴 시험은 다음 공정의 입력과 출력으로 연결한다. 유막, 수용성 잔류물, 입자, 산화물 및 수분은 서로 다른 물리적 상태이다. 본 기본 모델에서는 산화·입자·수분을 유막 면밀도로 치환하지 않는다. NVR과 염 추출의 별도 측정 대상은 ASTM F331 및 ISO 8502-6/-9의 적용 범위를 참고한다. https://store.astm.org/standards/f331 ; https://www.iso.org/standard/73862.html ; https://www.iso.org/standard/73863.html .

부품 상태는 전체 면적 하나 또는 코팅 대상 면의 구역별 상태로 저장한다. 분모는 CAD 전체 면적이 아니라 실제 관측 및 처리 대상 면적 A를 명시한다. 단위 변환과 상태 저장은 다음 단계에서 재사용할 수 있게 고정한다.

### 1.2 초기 오염량과 잔류량

| 계측 변수 | 정의 및 단위 | 측정·기록 방법 | 근거 및 한계 |
|---|---|---|---|
| A | 측정 대상 표면적, m² | 마스킹, CAD 면 역할, 앞뒤면 포함 여부 기록 | 제안: ASTM F331 추출량과 연결. https://store.astm.org/standards/f331 |
| m_o, m_s | 유기 오염 및 수용성 잔류 면밀도, kg/m² (표시 mg/m²) | 정해진 면적의 추출, 분석, 공시료 및 회수율 보정 | ASTM F331 NVR, ISO 8502-6/-9. https://store.astm.org/standards/f331 ; https://www.iso.org/standard/73862.html ; https://www.iso.org/standard/73863.html |
| h | 유막 또는 오염층 등가 두께, m 또는 nm | XPS 조성/감쇠 모델 등, 적용 조건 명시 | Becker 등, 2016. https://doi.org/10.1177/0263617416645110 |
| θ | 지정 시험액 접촉각, degree | 액체 종류·온도·방울 크기·판독 시간·정적/전진/후퇴 조건 명시 | ASTM D7334, ISO 19403-2. https://store.astm.org/standards/d7334 ; https://www.iso.org/standard/87262.html |
| t_w, t_r, t_d, t_wait | 세정·헹굼·건조·대기 각 시간, s | 단계 시작/종료 및 실제 접촉시간 | 제안; 제거의 시간 의존 근거 https://doi.org/10.1002/aic.690430127 ; https://doi.org/10.1021/ie00037a018 |
| C_j, T, pH | 성분별 농도 kg/m³, 또는 명시한 mol/L·질량분율, K, pH | 조제 농도, 노화, 배치 ID, 실제 욕조 조건 | 세정제 농도와 온도 조건별 연구 https://doi.org/10.1021/ie00037a018 ; https://doi.org/10.1002/aic.690430127 |
| Q_f, Q_c | 신수·순환 유량, m³/s | 적산 유량계로 분리 | Yan 등의 순환 실험 https://doi.org/10.1002/aic.690430127 |
| V_f, V_c | 부품당 신수 및 순환 누적 부피, L/part 또는 m³/part | 각각 유량 적분; 배치라면 배분 규칙 명시 | 제안, 순환 조건 근거 https://doi.org/10.1002/aic.690430127 |
| F, σ | 파괴 최대 하중 N, 명목 응력 MPa | 코팅 후 별도 시험; 파괴 위치와 모드 기록 | ASTM D4541, ISO 4624. https://store.astm.org/standards/d4541 ; https://www.iso.org/standard/83350.html |

제안하는 정량 산식:

$$m_o=\frac{M_{\rm extract}-M_{\rm blank}}{A R_{\rm rec}},\qquad M_{\rm extract}=C_{\rm extract}V_{\rm extract}.$$

M은 추출된 대상 물질의 질량 kg, C는 kg/m³, V는 m³, R_rec은 별도의 첨가 회수시험으로 얻는 무차원 회수율(0 초과, 1 이하를 정상 기대 범위로 설정), A는 m²이다. 공시료는 동일 방법의 배경 질량으로 단위를 맞춘다. 추출되지 않는 화학결합층이나 용매에 불용성인 물질을 NVR 하나로 모두 평가하지 않는다. 측정 방법의 출발점은 ASTM F331-26의 용매 추출 NVR 범위이며, F331을 일반 부품의 합격 한계로 전용하는 것은 제안하지 않는다. https://store.astm.org/standards/f331 .

균일한 막과 알려진 밀도 ρ_o(kg/m³)를 가정하면 h=m_o/ρ_o이다. 1 mg/m²=10⁻⁶ kg/m²이다. 이는 단위와 체적-질량 관계에서 유도한 계산이며 패치형 막의 국소 높이와 다르다. Yan의 유막 두께 모델과 Becker의 XPS 기반 오염층은 서로 다른 관측 방법이다. https://doi.org/10.1002/aic.690430127 ; https://doi.org/10.1177/0263617416645110 .

초기 오염량 m_0>0인 경우:

$$R_m=100m_{\rm end}/m_0,\qquad \eta_m=100(1-m_{\rm end}/m_0).$$

R_m은 초기량 대비 잔류 %, η_m은 제거 %. 분모가 0이면 두 지표 모두 N/A로 표시한다. 재오염 시 제거율이 음수가 될 수 있으므로 강제 절단하지 않는다. 분율 기반 공개 실험 비교의 근거는 Yan 등의 정규화 잔류량이다. https://doi.org/10.1002/aic.690430127 .

질량을 직접 잴 때는 깨끗한 동일 기재 공시편의 세정 전후 질량 변화(기재 부식, 용출, 건조 오차)를 별도로 보정하는 실험을 권고한다. XPS 탄소 원자분율은 질량분율이 아니므로 nm나 mg/m²로 바꾸려면 층 모델 및 조성·밀도를 따로 확인한다. Becker 등은 기재와 유기층을 구분해 분석했다. https://doi.org/10.1177/0263617416645110 .

수용성 염류는 ISO 8502-6(2020) Bresle 추출, ISO 8502-9(2020) 전도도 방법을 참고한다. 후자는 총 수용성 전해질 관련 지표로서 개별 이온의 화학 종을 직접 동정하지 않는다. ISO 8502-6의 범위 설명은 표면 아래 또는 막으로 덮인 오염이 회수되지 않을 수 있다는 한계를 포함한다. https://www.iso.org/standard/73862.html ; https://www.iso.org/standard/73863.html .

### 1.3 물·세정제·시간 입력

$$V_f=\int Q_f(t)dt,\qquad V_c=\int Q_c(t)dt,\qquad v_A=V_f/A.$$

V_f, V_c는 m³/part, v_A는 m³/m²(현장 표시는 L/m²). 배치 공정에서는 실제 신수량을 측정하고 부품수 또는 면적으로 배분한 값임을 명시한다. 순환 탱크 통과량은 신수 사용량이 아니다. 예컨대 Yan 등은 180 L 탱크의 물을 순환시켰으므로 유량×시간을 신수 소비로 해석해서는 안 된다. https://doi.org/10.1002/aic.690430127 .

추천 추가 기록(제안): 계면활성제 활성 성분의 농도와 종류, pH, 실제 표면 온도, 분사 압력/노즐거리 또는 순환 유속, 용액 전도도, 욕조 초기·최종 오염농도, 교체·보충·여과, 물의 경도, 기재/거칠기, 실제 코팅까지 대기시간, 환경 온습도, 장갑·운반 접촉. 에너지 장부를 사용할 경우 전력계로 E=∫Pdt(J)를 기록하고 세정 결과와 별도로 유지한다. 유속·온도·농도·거칠기 차이가 제거 거동에 영향을 준 실험은 https://doi.org/10.1002/aic.690430127 ; https://doi.org/10.1021/ie00037a018 에 있다. 보편적 부품당 최소 신수량 또는 최소 시간: not found.

## 2. (b) 지배식, 축약 모델과 표준

### 2.1 기본 구현: 단계별 제거와 잔류 평형

제안하는 상태변수 m≥0(kg/m²), 단계별 k≥0(s⁻¹), 유효 잔류 평형 m_eq≥0(kg/m²):

$$\frac{dm}{dt}=-k(m-m_{\rm eq}),$$
$$m_{n+1}=m_{\rm eq}+(m_n-m_{\rm eq})\exp(-k\Delta t).$$

이는 한 구간 동안 k와 m_eq가 일정할 때의 정확한 해이다. 제안의 물리적 동기는 Beaudoin 등의 후기 오염섬 제거 1차식과 Yan 등의 포획 잔류 관찰이다. 두 논문이 이 일반 식을 모든 산업에 대해 검증한 것은 아니다. https://doi.org/10.1021/ie00037a018 ; https://doi.org/10.1002/aic.690430127 .

- k=0이면 변화 없음. Δt=0에서도 원래 상태를 복원한다.
- m_eq=0이면 단일 1차 제거, m_eq>0이면 접근 가능한 조건에서의 유효 평형이다.
- m<m_eq이면 같은 식은 순 재부착으로 작용한다. 평형 자체는 절대 제거 불가능한 물질량이 아니다.
- 장비 조건 변경 시 실제 변경 시각으로 구간을 나눈다. 한 공장 틱 안의 여러 처리를 하나의 평균 농도나 평균 유량으로 뭉개지 않는다.
- 외부 침착을 별도로 모형화한다면 dm/dt=−km+j_dep, j_dep(kg·m⁻²·s⁻¹); k>0에서 m_eq=j_dep/k에 해당한다. 동일 재부착을 이 두 방식으로 중복 계산하지 않는다. k=0인 침착 단계는 m_next=m+j_depΔt이다.

위 항목은 제안식의 수학적 귀결이며 출판된 산업 범용 상수는 없다. 물질별로 k와 m_eq를 보정한다. 제안의 한계와 동기는 위 두 문헌과 동일하다.

필요 시 유동성 오염 m_f와 포획/흡착 오염 m_b를 나눈다.

$$\dot m_f=-k_fm_f+k_{bf}m_b-k_{fb}m_f+j,\qquad
\dot m_b=k_{fb}m_f-k_{bf}m_b-k_bm_b.$$

m=m_f+m_b, 각 k는 s⁻¹, j는 kg·m⁻²·s⁻¹이다. 총 질량의 내부 교환항은 상쇄된다. 비음수 전달률에 대해 양수 보존 적분 또는 행렬지수로 풀 수 있다. m_b=상수인 특별한 경우는 단순 잔류 바닥을 설명한다. 포획을 관찰한 근거는 Yan 등이나, 이 2상태 ODE의 실측 계수는 not found. https://doi.org/10.1002/aic.690430127 .

세정액 욕조까지 보존하려면 일정 부피 V_b(m³), 벌크 오염농도 C_b(kg/m³), 신수·배출 유량 Q_in,Q_out(m³/s)에서:

$$V_b\dot C_b=\sum_i A_i k_i(m_i-m_{{\rm eq},i})+Q_{\rm in}C_{\rm in}-Q_{\rm out}C_b-\dot M_{\rm filter}.$$

필터 제거량률은 kg/s. 일정 부피를 가정하므로 액량 장부의 유입·유출·증발/보충과 일치해야 한다. m_eq가 C_b에 의존하는지는 보정할 문제다. 욕조 상태를 생략하면 전체 세정계 오염 보존을 검증했다고 보고할 수 없다. 이 식은 제안한 계 경계에서의 질량수지 유도이며 순환 장치의 실험적 맥락은 https://doi.org/10.1002/aic.690430127 이다.

### 2.2 헹굼: 용해성 잔류의 별도 상태

헹굼이 용해성 잔류 세정액을 치환하는 상황에 한해, 대표 잔류 액막/포켓 부피 V_h(m³)가 일정하고 즉시 완전 혼합되며 같은 유량 Q가 드나든다고 가정한다.

$$V_h\dot C=Q(C_{\rm in}-C),$$
$$C_{n+1}=C_{\rm in}+(C_n-C_{\rm in})\exp(-\Delta V/V_h),\quad \Delta V=\int_{t_n}^{t_{n+1}}Q(t)dt.$$

C는 액상 용해성 대상 성분 농도 kg/m³. 건조 시 해당 성분이 전부 남는다는 가정에서는 m_{s,\rm dry}=V_{\rm ret}C/A; V_ret는 마지막 배액 후 실제 보유액량 m³이다. V_h와 V_ret는 반드시 같지 않다. 완전 배액/재충전형 헹굼의 별도 근사(순간 혼합 후 원래 보유량까지 배액)는

$$C_{i+1}=\frac{V_{\rm ret}C_i+V_iC_{{\rm in},i}}{V_{\rm ret}+V_i}.$$

V_i는 새로 공급한 부피, 각 농도는 kg/m³. 두 모델은 같은 장치에 동시에 적용하지 않는다. 이상 혼합식은 본 보고서의 질량수지 유도이며 실제 부품 헹굼에 대한 V_h의 범용 실측 계수 및 완전혼합 가정 검증 자료는 not found. 실제 오염물 회수·계측 범위의 근거는 ISO 8502-6/-9, 실제 순환 유막 제거가 별도의 물리라는 근거는 Yan 등이다. https://www.iso.org/standard/73862.html ; https://www.iso.org/standard/73863.html ; https://doi.org/10.1002/aic.690430127 .

경계: 물에 거의 녹지 않는 유막은 위 이상 희석식만으로 제거되지 않는다. 실제 유막 제거율은 계면활성제·기계력 조건별 k 또는 아래 유막 식을 이용한다. 헹굼수의 전도도가 낮아졌다는 이유만으로 유막량을 0으로 만들지 않는다. https://doi.org/10.1002/aic.690430127 ; https://doi.org/10.1021/ie00037a018 ; https://www.iso.org/standard/73863.html .

### 2.3 출판된 유막 연속체 모델: 전단으로 얇아지는 막

Yan, J.-F., Sáez, A. E., Grant, C. S. (1997), “Removal of oil films from stainless steel tubes”, AIChE Journal 43(1), 251–259. DOI https://doi.org/10.1002/aic.690430127 ; 저자 공개 원문 https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1997-Removal-of-oil-films-from-stainless-steel-tubes-1.pdf .

얇은 유막 H(z,t)에서 연구의 전단 지배 근사:

$$\frac{\partial H}{\partial t}+\frac{\partial q}{\partial z}=0,\qquad q=\frac{\tau H^2}{2\mu_o}.$$

H: m, z: 관 길이 방향 위치 m, q: 단위 둘레당 유막 부피 유량 m²/s, τ: 계면 전단응력 Pa, μ_o: 유막 동점도가 아닌 점성계수 Pa·s. 원관 내 평균속도 U=Q/(πR²), Fanning 마찰계수 f_F 사용 시 τ=f_Fρ_wU²/2이다. ρ_w는 kg/m³, Q는 m³/s, R은 m, f_F는 무차원. Darcy 마찰계수와 혼동하지 않는다.

초기 균일 H_0, 유막 유입 없음, 일정 전단 조건의 무차원 변수:

$$t_c=\frac{\mu_oL}{\tau H_0},\quad \xi=z/L,\quad s=t/t_c,\quad h=H/H_0=\min(1,\xi/s).$$

t_c는 s 단위의 특성시간, s와 ξ, h는 무차원. s=0에서는 초기조건을 직접 사용한다. 이 식을 관 전체에서 적분한 평균은 본 보고서의 유도:

$$\bar h_{\rm whole}=\begin{cases}1-s/2 & 0\le s\le1\\1/(2s)&s>1.\end{cases}$$

연구의 가운데 관찰 구간(축방향 1/3~2/3) 비교라면 동일한 관측 구간에 맞춘 평균:

$$\bar h_{\rm win}=3\int_{1/3}^{2/3}\min(1,\xi/s)d\xi.$$

잔류 포획 부피 V_c, 관찰구간 길이 L_c, 관 반경 R에 대한 논문의 식(13)~(14):

$$\alpha=\frac{V_c}{2\pi R L_c H_0},\qquad \varepsilon=\frac{\bar h+\alpha}{1+\alpha}.$$

이때 V_c는 포획된 유막 부피(m³)이며 앞 절의 순환수 부피 기호와 문맥이 다르다. 실제 구현에서는 V_trap으로 이름을 분리한다. α의 분모는 초기 이동 가능 막의 부피 근사, ε의 분모는 초기 이동 막과 포획 부피의 합이다. 최종 정규화 잔류는 α/(1+α). α 자체를 초기 전체 질량 중 잔류 분율로 오인하지 않는다.

연구는 계면 불안정성, 표면 포획 등으로 모델이 초기 제거를 빠르게 예측하는 한계를 보고한다. 따라서 임의 복잡 형상의 세정 전체에 이 관 유막 해를 기본식으로 쓰지 않는다. 변동 전단에 대해 동일 조건 내에서는 s=∫τH_0/(μ_oL)dt로 바꾸는 것이 제안 가능한 시간변환이나, 유막 형태·점성·경계가 바뀌는 실제 사례에서의 실측 검증은 not found. 모든 식과 실험의 출처: https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1997-Removal-of-oil-films-from-stainless-steel-tubes-1.pdf .

### 2.4 계면활성제 세정의 구간 변화

Beaudoin, S. P., Grant, C. S., Carbonell, R. G. (1995), “Removal of organic films from solid surfaces using aqueous solutions of nonionic surfactants”, Part 1 Experiments, Part 2 Theory, Industrial & Engineering Chemistry Research 34, 3307–3317, 3318–3325. https://doi.org/10.1021/ie00037a017 ; https://doi.org/10.1021/ie00037a018 ; 저자 공개 Part 2 https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1995-Removal-of-Organic-Films-from-Solid-Surfaces-Using-Aqueous-Solutions-of-Nonionic-Surfactants.-2.-Theory.pdf .

연구의 유기막은 유도 구간, 연속막 제거 구간, 섬 형태의 잔류 제거 구간으로 구분된다. 마지막 구간의 식(17)~(18)은 dM/dt=−kM, M/M_start=exp(−kt). M은 오염 질량, k는 해당 단계의 시간 역수이다. 연속막에서는 오염량에 비례하지 않는 제거가 관측되므로 처음부터 끝까지 1차라고 가정하면 안 된다.

제안하는 선택형 단계 모델: 유도기 t_ind 동안 제거를 0으로 근사, 연속막 구간 dm/dt=−J_0(J_0: kg·m⁻²·s⁻¹), 전이 면밀도 m_switch 이후 2.1의 1차식 사용. 구간 경계 및 J_0는 별도 실측 대상이다. 이 구간 전이의 범산업 계수: not found.

회전 원판에 대한 연구의 전달계수 관계:

$$k_L=0.6205D^{2/3}\nu^{-1/6}\omega^{1/2}.$$

k_L: m/s, D: 확산계수 m²/s, ν: 유체 동점도 m²/s, ω: 회전 각속도 rad/s(rad 무차원). 경계층 전달계수 k_L과 1차 잔류 제거율 k(s⁻¹)는 단위도 물리적 의미도 다르다. 농도 구동력, 계면 면적, 오염량을 포함하는 별도 연결 없이 수치를 서로 바꿀 수 없다. https://doi.org/10.1021/ie00037a018 .

### 2.5 젖음성 관측식: Young, Young–Dupré, OWRK

이상적인 평활·균질·평형 표면에서

$$\gamma_{SV}-\gamma_{SL}=\gamma_{LV}\cos\theta_Y,$$
$$W_A=\gamma_{LV}(1+\cos\theta_Y),\qquad S=\gamma_{SV}-\gamma_{SL}-\gamma_{LV}.$$

γ_SV, γ_SL, γ_LV는 고체-기체, 고체-액체, 액체-기체 계면 자유에너지 또는 장력(J/m²=N/m); θ_Y는 이상 평형 접촉각; W_A는 가역 열역학적 접착 일(J/m²); S는 퍼짐 계수. W_A와 이후 경화막 파괴응력(MPa)은 같은 양이 아니다. S≥0의 이상적 완전 퍼짐 조건에서는 유한 평형 방울각을 전제로 하는 역산에 주의한다. 표면에너지 구성요소 추정과 실제 도료 젖음의 근거: Owens, D. K., Wendt, R. C. (1969), Journal of Applied Polymer Science 13, 1741–1747, https://doi.org/10.1002/app.1969.070130815 ; Li 등, 2025, https://doi.org/10.1016/j.porgcoat.2025.109467 .

OWRK(분산/극성 성분) 근사:

$$\gamma_S=\gamma_S^d+\gamma_S^p,\qquad
\gamma_L(1+\cos\theta)=2(\sqrt{\gamma_S^d\gamma_L^d}+\sqrt{\gamma_S^p\gamma_L^p}).$$

분산 성분이 0이 아닌 시험액에 대해 선형화:

$$y=\frac{\gamma_L(1+\cos\theta)}{2\sqrt{\gamma_L^d}},\quad x=\sqrt{\gamma_L^p/\gamma_L^d},\quad
y=\sqrt{\gamma_S^d}+x\sqrt{\gamma_S^p}.$$

γ는 동일 단위로 계산, 흔히 mN/m 또는 mJ/m²(수치 동일). x는 무차원, y는 에너지 단위의 제곱근. 서로 다른 극성의 시험액 최소 두 개가 필요한 것은 두 미지수에서의 식별 조건이며 반복·다액체 사용을 권고한다. θ 입력이 degree라면 프로그램 삼각함수에 rad로 변환한다. ISO 19403-2:2024는 접촉각을 이용한 고체 표면 자유에너지 평가 범위이며 표면 형태 등의 영향을 고려한다. https://www.iso.org/standard/87262.html ; https://doi.org/10.1002/app.1969.070130815 .

거칠기 효과를 조건부로 표현하는 Wenzel 근사 cosθ*=r cosθ_Y, r=실제 젖은 면적/투영 면적≥1. 기하학적 거칠기와 공기 포획, 접촉선 고정, 화학적 불균일을 이 단일 관계로 동시에 해결하지 않는다. Becker 등은 기재 거칠기와 오염층 조성 효과를 따로 검토했다. https://doi.org/10.1177/0263617416645110 .

제안하는 패치형 오염의 단순 관측식(실측 보정용이며 일반 물리 상수 아님):

$$f=1-\exp(-m_o/m_*),\qquad
\cos\theta_{\rm obs}=(1-f)\cos\theta_{\rm clean}+f\cos\theta_{\rm oil}.$$

f: 덮인 면적 분율, m_*: 보정할 특성 면밀도 kg/m², θ_clean과 θ_oil은 같은 기재·시험액 조건에서 따로 측정한 끝점. 국소적으로 두 화학 영역이 있고 측정이 대표 평균을 낸다는 가정을 둔다. m_*를 순수 유막 두께나 보편 상수로 정하지 않는다. 같은 θ에서도 다른 오염층이 관측된 Becker 등의 실험을 고려하면 m_o의 독립 계측이 필요하다. 이 특정 f(m_o) 형태의 독립 검증: not found. https://doi.org/10.1177/0263617416645110 .

### 2.6 접착력: 코팅·경화 후 별도 모델

$$\sigma_{\rm pull}=\frac{F_{\max}}{A_d},\qquad A_d=\pi d^2/4.$$

F_max: 파괴 시 하중 N, A_d: 원형 돌리의 명목 면적 mm², d: mm; N/mm²=MPa. 실제 표면이 불균일하거나 접착제·기재·코팅 내부에서 파괴되면 시험 전체의 약한 부분을 평가하는 수치이다. ASTM D4541-22와 ISO 4624:2023의 시험 범위에 근거한다. https://store.astm.org/standards/d4541 ; https://www.iso.org/standard/83350.html .

겹침 전단시험은 별도 지표 σ_lap=F_max/A_overlap(명목 겹침 면적 기준)이며 pull-off와 동일 척도로 취급하지 않는다. 시편별 접착제 응집파괴·계면파괴·기재파괴 및 혼합비를 기록한다. 실험 예: Rudawska 등(2022) https://doi.org/10.3390/ma15155158 ; Rusen 등(2024) https://doi.org/10.1039/D4RA03187C .

권고하는 품질 모델은 σ_hat=g(m_o,m_s,γ_S^d,γ_S^p,θ_coat,기재,거칠기,코팅 종류,도막 두께,경화 이력,대기시간)의 재료 조합별 실측 회귀 또는 구간별 표이다. 관측되지 않은 상태를 입력으로 삼는 경우 불확도를 남긴다. 단일 W_A→MPa 변환, 임계 물 접촉각 하나로 모든 코팅 합격 판정: not found. 반례와 실험 근거: https://doi.org/10.3390/polym16142073 ; https://doi.org/10.1016/j.porgcoat.2025.109467 ; https://doi.org/10.1016/j.porgcoat.2026.110534 .

### 2.7 표준의 역할과 한계

| 표준 | 공개 확인한 적용 범위 및 사용 권고 | 이 표준으로 주장할 수 없는 것 | URL |
|---|---|---|---|
| ASTM F331-26 | 용매 추출 NVR; 해당 용매에 회수되는 잔류물 측정 | 모든 유·무기 오염을 정량하거나 보편 허용 면밀도 지정 | https://store.astm.org/standards/f331 |
| ASTM F22-21 | 물막 끊김 시험으로 소수성 표면막 존재를 선별 | 잔류량의 mg/m² 정량 | https://store.astm.org/f0022-21.html |
| ASTM D7334-08(2022) | 전진 접촉각으로 젖음성 평가; 공개 범위에서 45° 미만의 젖음, 10–20°의 우수 젖음 언급 | 특정 코팅 접착 품질의 합격각 | https://store.astm.org/standards/d7334 |
| ISO 19403-2:2024 | 접촉각을 이용한 고체 표면 자유에너지 평가 | 모든 화학적·거칠기·동적 젖음 상황에서 단일 고유값 보장 | https://www.iso.org/standard/87262.html |
| ISO 8502-6:2020 | 도장 준비 강재 표면의 수용성 오염 추출 | 막 아래 오염의 완전 회수 | https://www.iso.org/standard/73862.html |
| ISO 8502-9:2020 | 현장 전도도 기반 수용성 염류 평가 | 개별 이온 및 유막의 직접 정량 | https://www.iso.org/standard/73863.html |
| ASTM D4541-22 | 휴대형 장비에 의한 코팅 pull-off 시험 | 돌리·접착제·시험속도·방법이 다른 결과의 무조건적 등가성 | https://store.astm.org/standards/d4541 |
| ISO 4624:2023 | 도료·바니시 pull-off 시험 | 실제 사용환경에서의 장기 접착 보증 | https://www.iso.org/standard/83350.html |
| ASTM D7490-08 (과거 판 참고) | 접촉각 기반 표면장력 평가 관련 과거 표준 | 현행 구매·시험 규격으로 확인 없이 채택 | https://store.astm.org/d7490-08.html |

표준의 전문·세부 정밀도 표, 각 방법의 현재 산업별 합격 규격을 공개 요약만으로 확정하지 않았다. 전문에 있는 인증 절차, 반복성·재현성 수치: not found(이번 공개 열람 범위). 시험 도입 전 실제 적용 판본과 전문 확인이 필요하다.

## 3. (c) 공개 계수와 적용 조건

### 3.1 물 및 SDS에 의한 스테인리스 관 유막 제거 — 직접적인 기계력 및 잔류 계수

Yan, Sáez, Grant(1997), AIChE Journal. 원문: https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1997-Removal-of-oil-films-from-stainless-steel-tubes-1.pdf ; https://doi.org/10.1002/aic.690430127 .

| 조건 | 원문에 나타난 값 |
|---|---|
| 기재 | SS304 원관, 길이 60 mm, 내경 10.5 mm, 중앙 20 mm 축방향 검출 구간 |
| 유체 | 역삼투수, 17–21 °C, pH 6.7–6.9, 전도도 65–75 µS/cm |
| 순환 탱크 | 180 L |
| 유량 | 방법 절 3.59–9.94 L/min; 그림·표에는 상단 9.95 L/min 표기도 있음 |
| Reynolds 수 | 7,257–20,091 |
| 세정제 | SDS 0, 0.0024, 0.0048 mol/L; 논문 조건에서 CMC 약 0.008 mol/L |
| 유막 | Sunquench 1042와 방사성 추적자 혼합(유:추적자 10:1 부피비), 점성계수 약 132 cP; 광유 혼합 약 64 cP, 20 °C |
| 밀도 | 논문 혼합액 추정치 각각 약 0.898 및 0.88 g/cm³ |
| 관측 | 배경과 물에 의한 감쇠를 보정한 방사성 계수의 초기값 대비 비율. 작은 잔류에서는 통계적 산포 존재 |

원문 Table 3의 유효 포획 계수 α. 표면 번호는 본문 및 그림의 표기를 따랐다(텍스트 추출에서 #63/#64 불일치 가능성이 있어 원본 시편번호 확인 권고).

| 조건 | α (무차원) | α/(1+α), 계산값 |
|---|---:|---:|
| Sunquench, #63, 저유량 물 | 0.17 | 14.53% |
| Sunquench, #63, 고유량 물 | 0.05 | 4.76% |
| Sunquench, No.4, 저유량 물 | 0.05 | 4.76% |
| Sunquench, #63, SDS 0.0024 M | 0.075 | 6.98% |
| Sunquench, #63, SDS 0.0048 M | 0.02 | 1.96% |
| Sunquench, No.4, SDS 0.0024 M | 0.017 | 1.67% |
| 광유, #63, 물 | 0.06 | 5.66% |

α의 관측 조건별 범위 0.017–0.17, 해당 정규화 잔류 평형 계산값 1.67–14.53%. 이 범위는 해당 표의 적합값에만 해당하며 보편적인 세정 잔류율이 아니다. 각 α는 잔류 거동을 관측한 뒤 정한 값이어서 독립 물성치나 블라인드 검증 계수는 아니다. 표면 거칠기·유량·계면활성제·유종을 바꾸면 하나의 계수로 고정할 근거가 없다. 출처 Table 3 및 Figs. 7–12: https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1997-Removal-of-oil-films-from-stainless-steel-tubes-1.pdf .

유량이 낮은 구간의 초기 과대 예측, 계면 불안정성, 표면 포획과 검출 위치 차이는 모델의 실험적 한계다. 원문은 순환수 조건이며 새로운 물의 총소비량·스프레이 세정의 노즐압력·복잡 형상 등으로 외삽할 근거를 제공하지 않는다. 공개 기계 판독 원시 방사선 계수 시계열 CSV, 절대 H_0의 모든 실험별 값과 불확도, 절대 계수기 교정 불확도: not found. 그림 위치는 4.1에서 명시한다. https://doi.org/10.1002/aic.690430127 .

### 3.2 비이온 계면활성제에 의한 유기막 제거 — 후기 1차 k

Beaudoin, Grant, Carbonell(1995), Industrial & Engineering Chemistry Research 34. Part 1 https://doi.org/10.1021/ie00037a017 ; Part 2 https://doi.org/10.1021/ie00037a018 ; 공개 원문 https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1995-Removal-of-Organic-Films-from-Solid-Surfaces-Using-Aqueous-Solutions-of-Nonionic-Surfactants.-2.-Theory.pdf .

| 변수 | 확인된 조건 또는 값 | 분류 |
|---|---|---|
| 기재/유기물 | FR-4, AA/IPA 계 유기막(IPA 최대 약 45%) | 해당 실험 조건 |
| 세정제 | C12E5, 6×10⁻⁵, 1×10⁻³, 4.1×10⁻³ mol/L | 해당 실험 조건 |
| 온도 | 약 24 °C | 해당 실험 조건 |
| 회전 | 175–2,000 rpm | 해당 실험 범위 |
| 막 두께 | 약 10–35 µm | 해당 실험 범위 |
| 후기 k | 고농도 계열 Fig. 9에서 대략 0.01–0.11 min⁻¹ 규모(약 1.7×10⁻⁴–1.8×10⁻³ s⁻¹) | 그림 텍스트 기반 대략 범위, 정밀 원자료 재디지타이즈 아님 |
| 유기막 내 확산 D_SA | 약 2.7×10⁻⁹ cm²/s(2.7×10⁻¹³ m²/s) | 해당 모델의 추정/적합값 |
| 분배 관련 K | 약 10,500–11,100 | 논문 모델의 조건부 값, 다른 정의의 분배계수로 전용 금지 |
| 수계 확산 D | 추정 약 4×10⁻⁶ cm²/s(4×10⁻¹⁰ m²/s) | 독립 실측이라고 간주하지 않음 |
| CMC | 약 6.4×10⁻⁵ mol/L | 해당 계면활성제·조건 |

출처: Part 2 식(17)~(18) 및 Figs. 9–11, 위 공개 원문. 정확한 점별 후기 k 원자료와 적합 신뢰구간: not found. 고전단에서 측정 시간 지연이 구간 변화 해석에 영향을 주며 단계 전이 및 산포가 관찰되었다. 유도기나 연속막 제거를 후기 k로 계산하지 않는다. 다른 금속·폴리머·가공유로의 독립 교차 검증: not found.

### 3.3 XPS 층 두께와 접촉각 — 같은 오염계에서도 단일 역함수 불가

Becker, M., Merz, L., Hasse, H., Kopnarski, M. (2016), Adsorption Science & Technology, 표면 오염·젖음성 연구. https://doi.org/10.1177/0263617416645110 ; https://journals.sagepub.com/doi/10.1177/0263617416645110 .

16MnCr5 강과 grade 2 Ti, 원형 시편 직경 20 mm, 두께 2 mm. PAO 계열 SAE 0W20(첨가제 없는 오일) 오염 조건: 5분 침지 후 닦음, 실온 10분 초음파 세정 및 해당 신선 용매로 헹굼·건조하는 절차의 반복(3회). 과산화수소 공정은 별도 물 헹굼·가열판 건조를 포함한다. 정확한 부품별 초기 오염 질량과 헹굼 부피: not found.

원문 Table 2의 예(AAA acetone, CCC cyclohexane, III isopropanol, PPP peroxide 계열의 반복 세정 표기):

| 기재 | 초기 오일 오염 | 절차 | 물 접촉각 ° | 오염층 두께 nm |
|---|---|---|---:|---:|
| 강 | 없음 | AAA | 67 | 3.7 |
| 강 | 없음 | CCC | 76 | 4.3 |
| 강 | 없음 | III | 61 | 3.4 |
| 강 | 없음 | PPP | 46 | 2.4 |
| 강 | 있음 | AAA | 95 | 14.3 |
| 강 | 있음 | CCC | 78 | 5.3 |
| 강 | 있음 | III | 92 | 8.0 |
| 강 | 있음 | PPP | 73 | 4.0 |
| Ti | 있음 | AAA | 98 | 10.8 |
| Ti | 있음 | CCC | 74 | 4.9 |
| Ti | 있음 | III | 103 | 10.1 |
| Ti | 있음 | PPP | 74 | 2.4 |

전체 표의 범위는 두께 약 1.4–14.3 nm 및 물 접촉각 약 38–103°. 예를 들어 오일 오염 강의 PPP와 Ti의 PPP는 거의 같은 각도지만 두께가 다르다. 이 범위는 질량 면밀도 범위가 아니다. 원문 Table 2 및 Fig. 4: https://journals.sagepub.com/doi/10.1177/0263617416645110 .

물 접촉각 측정: DSA100, 20 °C, 수증기로 포화시킨 질소 환경, 접선 적합, 세 번의 독립 제조 시편에 기반한 재현성 약 ±5°로 보고. 이는 교정성적서에 의한 기기 정확도와 구분한다. 원문 Table 3의 조성 기반 경험식:

$$\cos\theta_Y=A_1+A_2(x_p/x_{np})+A_3(x_O/x_p).$$

x_p, x_np, x_O는 원문 정의의 유기층 극성·비극성 및 산소 관련 원자분율로 무차원, 해당 분모가 0일 때 적용 불가. 계수는 무차원이며 강에서 (−0.27, 0.72, 0.12), Ti에서 (−0.69, −0.40, 0.83)으로 보고. 연구의 거칠기 관련 r은 강 1.008, Ti 1.083이고 Rq는 각각 약 0.01, 0.04 µm. 식은 이 재료의 실험 조성 범위 밖으로 일반화할 수 없다. 표면 오염이 높을 때 각도가 약 100° 부근에서 포화되는 경향 또한 보고된다. 접착 시험은 이 논문에 없다. 출처: https://doi.org/10.1177/0263617416645110 .

### 3.4 계수 사용 정책 및 모델 실패 판정

다음은 문헌으로 뒷받침되는 한계를 구현으로 옮긴 제안이다.

| 조건 | 처리 | 근거 URL |
|---|---|---|
| 연속막에서 섬 형태 잔류로 전이 | 단일 지수 대신 단계 변경 | https://doi.org/10.1021/ie00037a018 |
| 전단 변화, 계면 불안정성, 거칠기 포획 | 관 전단 모델의 보정/적용영역 확인; 유막 계수 재식별 | https://doi.org/10.1002/aic.690430127 |
| 세정제 종류·CMC 영역 변경 | 농도를 단순 비례 계수로 외삽하지 않음 | https://doi.org/10.1021/ie00037a018 ; https://doi.org/10.1002/aic.690430127 |
| 염류·세정제 잔류와 유막 동시 존재 | 별도 상태·별도 관측 | https://www.iso.org/standard/73863.html ; https://store.astm.org/standards/f331 |
| 기재·표면처리·거칠기·오염 조성 변경 | 접촉각 관측 계수 재보정 | https://doi.org/10.1177/0263617416645110 |
| 접착 대상 코팅 및 경화 변경 | 별도 접착 모형/판정 계약 | https://store.astm.org/standards/d4541 ; https://doi.org/10.3390/polym16142073 |
| 구멍·다공질·차폐 면·비대표적인 스프레이 | 면 구역 또는 액체 포켓 모델; 미검증 표시 | 비교 가능한 기하 전용 계수 not found; 제한된 관 형상 근거 https://doi.org/10.1002/aic.690430127 |
| 배터리 전극·집전체, 조립용 접착제, 고온 반응성 오염 | 해당 소재·공정 실험 없이는 물 세정 계수나 접착강도 기준 전용 금지 | 직접 계수 not found; 서로 다른 기재의 차이 https://doi.org/10.1177/0263617416645110 |

실험으로 계수화할 때 k는 다음과 같은 레시피 기반 표 또는 매끄러운 제한 구간의 회귀로 관리한다. 예를 들면 온도 의존형 k=k_ref exp[−E_a/R_g(1/T−1/T_ref)]에 농도·전단 관련 함수를 곱할 수 있으나, 이는 선택형 가설이다. E_a는 J/mol, R_g는 J/(mol·K), T와 T_ref는 K, k_ref는 s⁻¹. 세정제 농도 0에서 발산하거나 제거 메커니즘이 바뀌는 형태는 피한다. E_a 및 농도·전단 지수의 범용 독립 측정값: not found. 세정 조건 의존성의 근거만 https://doi.org/10.1021/ie00037a018 ; https://doi.org/10.1002/aic.690430127 에서 얻었다.

계수의 출처 필드는 measured / fitted / assumed / not found 중 하나로 관리한다. 특히 표의 α나 후기 k를 independently measured로 표기하지 않는다. 시간별 잔류량이 없는 단일 전후 데이터로 k와 m_eq를 함께 식별할 수 없다. 실제 모델의 한 관측점에 두 미지수가 들어가는 식에서 도출되는 식별성 한계이다. 동일 레시피 아래 서로 다른 세정 시간과 초기 오염량, 충분히 긴 세정 끝점, 오염된 욕조와 깨끗한 욕조를 분리한 실험을 추천한다.

## 4. (d) 공개 시편 시험: 원문 위치, 수치, 불확도

아래에서 “matched”는 같은 기재/처리 조건의 자매 시편군을 의미한다. 실제 동일 시편에서 접촉각, 표면에너지, 코팅, 파괴까지 연결한 개별 시편 ID 데이터가 있을 때만 개별 대응이라고 표시한다. 접촉각 방울 시험 자체가 이후 접착 시험 면에 영향을 줄 수 있으므로 같은 로트의 독립 자매 시편을 권고한다(설계 권고). 공개 데이터의 구분은 다음과 같다.

### 4.1 잔류 오염량의 시간별 실험

Yan 등(1997), Fig. 7은 Sunquench 오염, #32 표면, 물, 3.59 L/min에서 반복한 두 실험의 정규화 잔류량 시간경과(약 0–80 min 표시)를 제공한다. Figs. 8–12는 유량·거칠기·SDS 농도·오일 종류 비교를 제공한다. 원자료의 위치는 저자 PDF의 해당 그림이며 Fig. 7은 점 형태 반복 측정 비교에 유용하다. Table 3은 포획 계수. 원시 CSV와 시간점별 수치·계수기의 교정 불확도: not found. 이번에는 그림 스크린샷 오류 때문에 실제 픽셀 디지타이즈를 하지 않았다. https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1997-Removal-of-oil-films-from-stainless-steel-tubes-1.pdf .

Beaudoin 등(1995), Part 2 Figs. 9–11은 후기 속도상수와 회전/농도 등의 관계를 보여준다. 단계별 제거 메커니즘의 자료로 적합하며, 전체 시간별 개별 시편 데이터와 기기 불확도의 공개 표: not found. https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1995-Removal-of-Organic-Films-from-Solid-Surfaces-Using-Aqueous-Solutions-of-Nonionic-Surfactants.-2.-Theory.pdf .

Becker 등(2016), Tables 2–3, Fig. 4: 같은 처리군의 층 두께 및 물 접촉각을 확인할 수 있어 잔류량과 젖음 관측 모델의 조건부 연결에 좋다. 측정 재현성 약 ±5°는 앞서 설명했다. 세정 초기 질량·실제 헹굼량·코팅 후 기계 접착강도까지 같은 행으로 갖춘 자료는 not found. https://doi.org/10.1177/0263617416645110 .

### 4.2 코팅 젖음 및 오염 — 강재와 에폭시

Li, Q., Nielsen, S. U., Kiil, S. (2025), “Wettability of contaminated steel panels by water- and solvent-borne epoxy coatings: Interactions among surface tension and surface free energy components”, Progress in Organic Coatings 208, 109467. https://doi.org/10.1016/j.porgcoat.2025.109467 ; 저자 공개본 https://orbit.dtu.dk/files/406858274/Wettability_of_contaminated_steel_panels_by_water-_and_solvent-borne_epoxy_coatings_Interactions_among_surface_tension_and_surface_free_energy_components.pdf .

시험: 오염 강판과 수계·용제계 에폭시, 물·글리세롤·디아이오도메탄 시험액. DSA30S, 5 µL 방울, 0.5 µL/s, 다섯 위치와 반복 시편 세 개를 사용하는 측정 조건, 도료 접촉각은 도포 후 30 s 관측 조건. Fig. 4는 액체 표면장력, Fig. 5는 도료 접촉각, Fig. 6은 계산한 접착 일, Fig. 7은 표면 자유에너지 관련 결과의 위치이다.

연구의 중요한 반례: 일부 엔진오일 오염에서는 오일의 극성 첨가제 등으로 깨끗한 강판보다 실제 도료 젖음이 개선될 수 있었다. 실리콘·녹 등은 별도 효과를 보인다. 연구는 OWRK와 산-염기 성분 접근의 적용 차이를 논한다. 즉 낮은 물 또는 도료 접촉각을 깨끗한 표면의 증거로 간주할 수 없다. 데이터는 요청 기반 제공으로 되어 있으며 공개 개별 CSV 및 기기의 추적 가능한 교정 불확도: not found. 이 논문의 W_A는 경화막의 pull-off MPa 측정값이 아니다. 출처: 위 DOI 및 공개본.

Moshkriz, A. H., Ekbrant, J., Kiil, S. (2026), 에폭시 접착 조사, Progress in Organic Coatings 221, 110534(12월호 선공개 서지). https://doi.org/10.1016/j.porgcoat.2026.110534 ; https://orbit.dtu.dk/en/publications/adhesion-investigation-of-waterborne-and-solventborne-epoxy-coati/ .

공개 초록에서 확인한 결과:

| 조건 | 보고된 pull-off 강도 |
|---|---|
| 깨끗한 블라스트 강판, 수계 에폭시 | 약 14 MPa |
| 깨끗한 블라스트 강판, 용제계 에폭시 | 약 17 MPa |
| 엔진오일 0.1 wt% 조건 | 약 6–9 MPa |
| 엔진오일 0.5 wt% 조건 | 약 3–6 MPa |
| 실리콘오일 0.1 wt% 조건 | 약 5–8 MPa |
| 실리콘오일 1 wt% 조건 | 약 2 MPa |

위 wt%는 오염 부여에 사용한 농도 조건이지 표면 단위면적의 오일 질량이나 덮인 면적비가 아니다. 전문 열람 오류로 표/그림 번호, 실제 도포량, 시편별 강도, 장비 교정 불확도, 원자료: not found. 2025 젖음 논문과 같은 연구기관의 관련 계열이지만 동일 시편 또는 동일 기재·오염 부여 레시피의 완전 일치를 확인하지 못했다. 따라서 2025 접촉각과 2026 접착강도를 서로 같은 행으로 결합한 회귀 데이터셋으로 채택하지 않는다. 이 수치는 초록에 기반한 보조 근거에 한정한다.

### 4.3 직접 코팅의 대응 처리군: 316L 스테인리스와 PHB

Radilla, Martínez-Vázquez, Campillo 등(2024), Polymers 16, 2073. https://doi.org/10.3390/polym16142073 ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11281120/ .

시편 조건: 316L 스테인리스, 아세톤 초음파 세정 30 min, 35 °C 1 h 건조, PHB 코팅 spin 조건 300 rpm 1 min, 도막 두께 15±1 µm. 이 논문의 M2(금속 표면을 플라스마 처리한 뒤 코팅)와 대조군을 대상으로 한다. 처리 시간 0, 5, 10, 15, 20 min. M1 또는 코팅 후 플라스마 처리 결과를 전처리와 혼합하지 않는다.

- Fig. 1(b): M2의 pull-off 접착 결과. 5 min 전처리에서 대조군 대비 약 40%의 감소가 보고됨.
- Fig. 2(a), (b): 대응 처리 조건의 표면 자유에너지·접촉각.
- 방법 절: 디아이오도메탄 3 µL, 물 5 µL, 각 3회 방울, MicroView 현미경 및 ImageJ 2.9.0.
- 기기 자체의 추적 가능한 교정 불확도 및 개별 시편별 원시 표: not found. 논문 내 표면 자유에너지 단위 표기가 mJ/cm²와 mJ/mm²로 혼재하는 부분이 있어 절대값을 mJ/m²로 확정하여 재사용하지 않는다. 그림의 상대 경향 및 접착 비교만 채택한다.

이 사례는 의도적인 플라스마 표면 활성화까지 포함하므로 질량 제거의 동역학 검증 자료로는 부적합하다. 그러나 표면 자유에너지가 높아졌다는 사실만으로 PHB 접착강도가 높아지지는 않는다는 직접적인 코팅 반례이며, 실제 접착을 별도로 측정할 이유가 된다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11281120/ .

### 4.4 강재 접착 조립의 대응 처리군: C45

Rudawska, A., Miturska-Barańska, I., Doluk, E., Olewnik-Kruszkowska, E. (2022), Materials 15, 5158. https://doi.org/10.3390/ma15155158 ; 공개 전문 https://www.mdpi.com/1996-1944/15/15/5158 .

C45 강의 표면 준비 및 접착 조립 실험. 표면 측정은 Phoenix 300, Surfaceware 7, 물 2 µL, 디아이오도메탄 1.6 µL, 반복 방울 및 좌우 각 측정을 사용한다. 논문의 여러 측정값을 모두 독립 부품 수로 취급하지 않는다. Tables 6–9와 Figs. 2–3, §3.1에 접촉각/표면 자유에너지 결과; Figs. 10–11에 파괴 하중/전단 결과; Tables 2–3에서 처리군 대응을 확인한다.

접착 시험의 조건은 해당 군당 접합체 6개, 20 mm×15 mm 겹침, Zwick/Roell Z150, 5 mm/min, 경화 8일 및 21±1 °C, 압력 0.04 MPa, 시험 20±1 °C 및 RH 23±2%. B1은 A1보다 약 25.5% 높은 강도가 보고되고 응집파괴가 주로 관찰됐다. A1.1/B1.1 등 아세톤 추가처리 표면 측정군을 실제 강도 시험군과 동일시하지 않는다. A1/B1/A2/B2의 대응 조건만 사용한다. 순수 탈지 전후의 동일 처리군 접착 변화, 기기의 교정 불확도 및 개별 원시 CSV: not found. 겹침 전단과 pull-off 강도를 혼합하지 않는다. 출처: https://www.mdpi.com/1996-1944/15/15/5158 .

### 4.5 표면에너지와 접착 하중의 공개 숫자 대응: 플라스마/프라이머 계열

Rusen, E., Brîncoveanu, O., Dincă, V., Toader, G., Diacon, A., Dinescu, A., Mocanu, A. (2024), RSC Advances 14, 22627–22641. https://doi.org/10.1039/D4RA03187C ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11255560/ .

Table 1의 물·디아이오도메탄(DIM) 각 및 표면 자유에너지와 Table 3의 최대 접착 하중을 동일 표기 처리군으로 대응시킨 예:

| 처리군 | 물 접촉각 ° | DIM 접촉각 ° | 표면에너지(논문 값, mJ/m²) | 최대 하중 N |
|---|---:|---:|---:|---:|
| Blank | 88.40±1.20 | 67.74±0.28 | 28.27 | 353.85±2.87 |
| PPG400 | 81.70±1.64 | 72.12±0.29 | 29.38 | 762±6.87 |
| PPG2000 | 45.65±2.33 | 24.88±3.71 | 64.17 | 812±8.89 |
| PPG4000 | 35.76±4.90 | 28.42±5.20 | 68.57 | 986±8.72 |

위 ±는 논문에 표기된 산포량을 그대로 옮긴 것이며 교정된 계측 불확도로 재해석하지 않는다. 방법 절에는 3 µL 방울, 다섯 반복, EW-59780-20 접촉각 장비, Titan3 및 3,000 N 하중 셀 등이 제시된다. 기기 교정 불확도 및 각 시편 ID로 연결한 개별 원시 행: not found. 표는 공개 집계 데이터이다.

주의할 데이터 품질 문제: Table 3의 명목 전단 응력은 각각 34.69, 74.72, 79.62, 96.69 N/mm²로 나타나나 방법에 서술된 겹침 면적 1 cm²(100 mm²)를 적용하면 해당 최대 하중으로부터 재계산한 값은 약 3.5385, 7.62, 8.12, 9.86 N/mm²이다. 분모 차이의 이유를 이번 조사에서 확인하지 못했다. 따라서 이 자료에서는 N 단위의 최대 하중만 검증 관측으로 채택하며 응력 수치는 보류한다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11255560/ .

이 실험의 표면 처리 물질은 의도적으로 도입한 접착 개선 재료이며 일반 가공유 제거의 직접적인 검증이 아니다. 좋은 표면에너지-접착 대응 자료라 하더라도 오염량 kg/m²의 제거율을 그 자료에서 추출할 수 없다.

### 4.6 데이터셋 채택 판정과 계측 불확도

| 자료 | 직접 질량/두께 | 젖음/SFE | 실제 접착 | 공개 위치 | 독립 계측 불확도 |
|---|---|---|---|---|---|
| Yan 1997 | 정규화 유막량 | 없음 | 없음 | Fig. 7, Figs. 8–12, Table 3 | not found |
| Beaudoin 1995 | 유기막 제거 | 없음 | 없음 | Part 2 Figs. 9–11, Eq. 17–18 | not found |
| Becker 2016 | XPS 오염층 두께 | 물 접촉각 | 없음 | Tables 2–3, Fig. 4 | 약 ±5° 실험 재현성; 교정값 not found |
| Li 2025 | 오염 부여 조건; 면밀도 대응값 not found | 도료각 및 SFE | 없음 | Figs. 4–7 | 교정값 not found |
| Moshkriz 2026 | 오염 농도 조건; 면밀도 not found | 동일 시편 SFE not found | pull-off | 공개 초록; 전문 그림 번호 not found | not found |
| Radilla 2024 | 오염 질량 not found | 있음 | pull-off | Figs. 1(b), 2 | 교정값 not found; 도막 15±1 µm |
| Rudawska 2022 | 오염 질량 not found | 있음 | 겹침 전단 | Tables 2–3, 6–9, §3.1, Figs. 10–11 | 교정값 not found |
| Rusen 2024 | 오염 질량 not found | 있음 | 접착 최대 하중 | Tables 1, 3 | 집계 산포 있음; 교정값 not found |

각 행의 원문 URL은 4.1–4.5 및 끝의 대응표에 명시했다. 결론: 동일 코팅 전 오염량, 세정 전체 이력, 잔류량, SFE, 접착강도, 개별 시편 데이터, 독립 장비 불확도를 모두 제공하는 공개 데이터셋: not found.

계측 불확도 산정은 JCGM 100:2008, Guide to the Expression of Uncertainty in Measurement(GUM)의 측정 모델 원칙에 따라 설계한다. https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/committees/jc/jcgm/publications/ .

$$u_c^2(y)=\sum_i\sum_j\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\operatorname{cov}(x_i,x_j),\qquad U=k_{\rm cov}u_c.$$

u_c: 합성 표준불확도(관측값과 동일 단위), U: 확장불확도, k_cov: 명시된 포함인자(세정 k와 무관), cov: 입력 공분산. 독립 입력일 때만 비대각항을 0으로 놓는다. 접촉각의 방울 위치 반복, 시편 간 편차, 장비 교정, 방울 온도, 영상 적합, 추출 회수율 및 공시료, 면적, 하중과 돌리 지름, 모델 파라미터와 입력 불확도는 서로 분리한다. 기기의 눈금 분해능과 재현성 및 교정 불확도는 같은 개념이 아니다. 예를 들어 A_d=πd²/4인 경우 독립 작은 불확도 근사에서

$$\frac{u_c(\sigma)}{\sigma}=\sqrt{(u_F/F)^2+(2u_d/d)^2}.$$

이는 GUM 전파법을 위 명목 응력 식에 적용한 유도이다. 실제 접착시험의 재현성 및 파괴모드 변동은 별도 포함해야 한다. 원문에 장비 모델명만 있다고 교정 불확도를 임의로 채우지 않는다.

## 5. (e) 홀드아웃 검증 — 기존 공개 자료와 신규 블라인드 시험

검증 원칙: 식·계수·오차지표·판정 계약·적용 영역·데이터 분할을 먼저 동결하고 이후 검증 관측을 공개한다. 시뮬레이션 모델 검증의 일반적 논의는 NIST IR 8298(2020), https://doi.org/10.6028/NIST.IR.8298 및 GUM https://doi.org/10.59161/JCGM100-2008E 를 참고한다. 아래 구체적인 판정 방법과 예시 숫자는 이 공정용 제안이며 NIST가 해당 합격값을 정한 것이 아니다.

### 5.1 공개 재현·홀드아웃 후보 V1 — Yan Fig. 7

| 항목 | 계약 |
|---|---|
| 소스 | Yan, Sáez, Grant(1997), AIChE Journal Fig. 7; https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1997-Removal-of-oil-films-from-stainless-steel-tubes-1.pdf |
| 입력 이력 | SS304, #32, Sunquench 혼합 유막, 역삼투수 순환, Q=3.59 L/min 일정, SDS=0, 온도 17–21 °C의 보고 범위, 0–80 min 그림 범위 |
| 초기 관측 | 정규화 잔류 ε(0)=1; 실험별 절대 초기 mg/m²와 절대 H_0의 독립 값 not found |
| 입력 부피 | 80 min까지 순환 누적 3.59×80=287.2 L(유도값, 신수량 아님); 30 s당 1.795 L 통과(30 s 틱을 선택한 경우에만) |
| 분할 | 그림의 두 반복 실험 중 식별 가능한 첫 번째 계열만 보정, 두 번째 계열을 평가자에게 보관하도록 요청. 그림에서 시리즈를 신뢰할 수 있게 분리할 수 없으면 해당 분할은 무효 |
| 모델 A | 보정용 계열에서만 k, ε_eq 적합 후 동결; 동일 2.1 식의 정규화 판 |
| 모델 B | 관 유막 평균/포획 식. H_0 또는 t_c가 독립 확인되지 않으면 보정용 계열에서 추정하여 동결 |
| 예측 | ε(t)=ε_eq+(1−ε_eq)exp(−kt) 또는 관 모델의 ε_win(t). 원문 관측 구간과 동일한 관측 연산자 |
| 시험 시점 | 제안: 5, 10, 20, 40, 60, 70 min. 실제 공개 점이 해당 시각에 없으면 사전에 정한 최근접/보간 규칙만 사용하고 오차 추가. 원시점 좌표 not found |
| 오차 단위 | 잔류 분율 0–1 또는 percentage point; mg/m²로 환산 금지 |
| 상태 | 실제 수치 홀드아웃 수행 안 됨; 공개 그림을 조사한 뒤의 프로토콜이므로 진정한 블라인드라고 주장하지 않음 |

그림은 이미 공개되어 있고 연구자도 그 존재를 확인했다. 따라서 외부 평가자가 계열을 보관하고 별도의 모델 작성자가 접근하지 않을 때만 소급 블라인드에 가깝게 운용할 수 있다. 이번 조사에서 그림 스크린샷이 실패해 원시점을 추출하지 않았다. V1의 실제 RMSE, MAE, 합격 여부: not found. Fig. 7 반복 실험을 다른 레시피 일반화의 검증으로 오인하지 않는다.

### 5.2 신규 독립 검증 V2 — 금속 쿠폰의 실제 초기량과 시간·헹굼 이력

아래는 사전 등록 가능한 구체적 신규 실험 제안이며 숫자는 실험 계획 예시이지 문헌의 공정 성능이나 합격 기준이 아니다.

| 입력 | 보정 실험과 독립된 검증 시편의 고정 계획 |
|---|---|
| 기재 및 면적 | SS304 평판, 마스킹된 단면 0.0100 m²; 동일 기재 로트의 별도 쿠폰 |
| 유막 | 지정된 단일 오일 로트; 추출법으로 초기 면밀도 100 mg/m² 목표 및 실제 값 기록 |
| 세정 이력 | 0–60 s; 수계 세정제 한 종류, 활성 질량분율 예시 0.10%, 25 °C, Q_c=1.0 L/min, 새 욕조 조건 |
| 헹굼 이력 | 60–90 s, 25 °C 신수, Q_f=4.0 L/min, V_f=2.0 L, 순환수와 분리; 배액 방식 고정 |
| 건조 및 대기 | 90–150 s 건조, 150–210 s 밀폐 대기. 실제 온도·수분·취급 접촉 기록 |
| 관측 | 60 s, 90 s, 210 s에 대응하는 별도 자매 시편 NVR mg/m², 지정 시험액 접촉각 °, 별도 이온 추출, 선택적으로 SFE mJ/m² |
| 후속 검증 | 같은 로트 자매 쿠폰에 지정 코팅 조성·막 두께·경화 이력을 고정하고 pull-off MPa 및 파괴모드 측정 |
| 실제 반복 | 제안: 각 관측 시점 독립 쿠폰 최소 5개부터 시작하고 사전 검정력/불확도 평가로 확대; 이것은 표준의 요구 표본수가 아님 |

위 초기 오염 목표, 유량, 시간, 세정제 농도는 특정 물질 안전성·호환성·설비 허용 한계 검토를 마친 뒤 확정해야 하며 이번 문헌으로 실제 공정 레시피라고 정당화되지 않는다. 검증 입력은 설정값이 아니라 계측된 이력을 저장한다. 기재·오일 조합은 별도 보정 실험에서 독립적으로 계수를 확보하고 검증 시편의 결과를 보지 않는다. 초기량도 보정 실험으로부터 정확한 대입값을 얻는 것이 아니라 검증 입력의 독립 측정이다.

숫자 구현의 예: 실제 보정 결과가 아닌 설명용 계수 k_w=0.02 s⁻¹, m_eq,w=5 mg/m², 헹굼 중 유막 k_r=0, 재오염=0이라고 가정하면

$$\hat m_{60}=5+(100-5)e^{-0.02\times60}=33.613\ \mathrm{mg/m^2}.$$

따라서 예시 모델의 유막 예측은 90 s 및 210 s에도 33.613 mg/m²이다. 이 결과는 예시 입력과 가정의 연산 결과일 뿐 실제 세정 성능을 뜻하지 않는다. 헹굼수 2.0 L를 유막 지수계수로 바꾸지 않는다. 해당 면적의 신수량은 200 L/m²이다.

수용성 잔류를 따로 예시할 경우 60 s 시점에 액막 0.10 L에 용해된 총 2 mg, 신수 오염농도 0, 완전 혼합 및 일정 보유액을 가정하면 2.0 L 헹굼 후 용해 질량은 2 exp(−20) mg이다. 실제 액막 보유량 및 이상 혼합 여부가 검증되지 않았으므로 이 극단적인 이상 예측은 헹굼 완전성의 증거가 아니다. 별도 tracer 실험으로 V_h 및 단락흐름을 추정한다.

실제 검증의 예측 숫자는 보정 시편에서 얻은 k, m_eq, V_h, 관측 계수 및 그 불확도를 동결한 후 계산한다. 실제 V2 실험값·검증 결과: not found. 예시 숫자로 모델 검증 성공을 주장하지 않는다.

### 5.3 오차지표와 사전 판정 계약

관측값 y_i, 고정 예측값 ŷ_i, N개의 사전 지정 관측 시점 또는 시편 평균(독립 관측 단위 명시):

$$e_i=\hat y_i-y_i,\quad \mathrm{bias}=\frac1N\sum_i e_i,\quad
\mathrm{MAE}=\frac1N\sum_i |e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac1N\sum_i e_i^2}.$$

잔류량은 mg/m², 접촉각은 °, SFE는 mJ/m², pull-off는 MPa, Rusen 자료는 N, 정규화 잔류는 분율 또는 100×분율 pp 단위를 쓴다. 서로 다른 물리량의 오차를 단위 없는 총점으로 임의 합산하지 않는다. 각 분모 N은 유효 관측 단위 수이며 결측·제외 이유를 보고한다.

사전 허용 오차 T는 공정 의사결정에서 허용하는 최대 오차로 정한다. 실제 부품의 품질·코팅 기능 요구에서 정의하며 공개 문헌의 평균 성능을 합격선으로 삼지 않는다. 예시로 100 mg/m² 초기 부하에서 잔류 모델 오차에 허용하는 예산을 5 mg/m²로 의사결정자가 지정하면 V2의 T_m=5 mg/m², V1의 대응 예시 허용 분율은 0.05(5 pp)가 된다. V1의 실제 절대 초기량은 없으므로 이 값은 제안된 무차원 오차 예산이지 실험 절대 질량으로 역변환한 결과가 아니다. 실제 부품의 오염 합격값·각도 합격값·접착 합격값: not found; 사전 품질 계약에서 정할 값.

기기·계수·입력의 불확도를 결합해 차이의 확장불확도 U_e를 추정한다(공분산을 포함). 단순 제안 판정:

- 모든 필수 관측에서 |e_i|+U_e,i≤T_i이면 합격.
- 하나라도 |e_i|−U_e,i>T_i이면 불합격.
- 그 외는 불확정(추가 측정 필요). 필수 자료 누락·측정법 변경·적용 영역 이탈도 불확정 또는 영역 밖으로 별도 분류.
- RMSE·MAE·bias와 개별 최대오차를 함께 공개한다. 위 개별 관측 판정은 보수적인 계약 예시이고 다중 비교의 확률적 보장과 동일하지 않다.
- |오차|, RMSE, 계수의 적합 오차를 본 뒤 T를 바꾸지 않는다. 재보정하면 이전 홀드아웃은 보정 자료가 되고 새로운 독립 검증 시편이 필요하다.

근거: GUM 불확도 전파 https://doi.org/10.59161/JCGM100-2008E ; 검증 방법론 일반 참고 https://doi.org/10.6028/NIST.IR.8298 . 위 경계 판정식은 본 보고서의 제안이다.

특히 T보다 큰 계측 불확도에 대해 무조건 큰 허용오차로 변경하지 않는다. 측정 방법을 개선하거나 의사결정 정밀도를 명시적으로 변경하고 새로운 검증 계약을 동결한다.

## 6. 엔진 구현과 도입 순서

### 6.1 상태·입력·관측의 분리

제안하는 최소 구조:

- PartSurfaceState: substrate_id, soil_id, area_m2, oil_kg_m2, soluble_kg_m2, retained_liquid_m3, dissolved_kg_m3, patch_state(optional), last_treatment_time_s.
- CleaningStep: start/end_s, chemistry_id, active_concentration 및 단위, temperature_K, pH, fresh_flow_m3_s, recirculated_flow_m3_s, calibrated_shear_Pa(optional), equipment_id, bath_id.
- Calibration: process/soil/substrate/recipe 키, k_s_inv, m_eq_kg_m2, valid_ranges, parameter_covariance, provenance URL, measured/fitted/assumed/not found, revision.
- Observation: NVR, thickness, ion_measurement, contact_angle_by_liquid, OWRK components, measurement_method, instrument_id, repeatability, calibration_uncertainty, unit, denominator_area, time.
- DownstreamCoating: coating_id, thickness_m, cure_history, adhesion_prediction, test_method, failure_mode, validated_domain.
- UtilityLedger: fresh_m3, circulated_m3, energy_J, chemical_mass_kg(신규 소비량과 욕조 재고량을 구분).

이 데이터 구조는 본 보고서의 제안이다. 출처와 물리 측정 계약은 Yan 1997, Becker 2016, ISO 19403-2, ASTM F331, ISO 8502-9, ASTM D4541: https://doi.org/10.1002/aic.690430127 ; https://doi.org/10.1177/0263617416645110 ; https://www.iso.org/standard/87262.html ; https://store.astm.org/standards/f331 ; https://www.iso.org/standard/73863.html ; https://store.astm.org/standards/d4541 .

한 부품의 이벤트 처리에서 정확한 지수 업데이트를 사용하고, 다단계 레시피 변경 지점에서 내부 시간을 분할한다. 자산/설비 상태와 물리 상태, 관측 로그를 별도로 저장·복원한다. 면 구역별 오염량에서 전체 대상 면 평균은 ΣA_i m_i/ΣA_i이며 국소 불량 가능성이 있는 코팅 면은 평균만으로 합격 처리하지 않는 것을 권고한다. 이는 질량 정의 및 모델 구조에서 도출한 구현 원칙이다.

### 6.2 구현 검증 체크

| 시험 | 기대값/판정 |
|---|---|
| 시간 0 | 초기 상태와 완전히 동일 |
| 일정 계수 단계 나누기 | 동일 총시간에서 단일 업데이트와 수치 허용범위 이내 동일 |
| k≥0, m_eq≥0, 초기 m≥0 | 비음수 유지, 평형 방향으로 단조 수렴 |
| m_eq>m | 순재오염으로 증가 |
| 헹굼 ΔV=0 | 농도 동일 |
| 신수 C_in=0, 일정 완전혼합 | exp(−ΔV/V_h) |
| 액체 포켓 및 욕조 포함 | 내부 질량 교환 상쇄, 배출/여과/침착 장부와 일치 |
| 부분 진행 후 저장·복원 | 같은 입력 이력에서 같은 최종 물리 상태 |
| 계수 미확인, 영역 이탈 | 예측을 미검증 또는 not found로 반환, 임의 합격값 없음 |

위는 제안식의 계산적 검증이며 실물과의 정확도 검증이 아니다. 이 테스트를 통과해도 5장의 독립 검증 없이는 물리 정확도 승인으로 취급하지 않는다.

### 6.3 연구 도입 우선순위

1차 도입: 유막 질량과 수용성 잔류 상태, 단계별 k/m_eq의 레시피별 표, 헹굼 희석식, 면적·시간·유량 장부, 직접 추출 관측을 구현한다. 2차: 포획/다구간 거동과 접촉각/OWRK 관측 모델을 추가한다. 3차: 코팅-기재 조합별 접착력 및 환경 내구성 모델을 독립 실험으로 검증한다. 공장 시뮬레이터의 운영용 파라미터 탐색은 실험 유효 범위 안에서만 허용하며, 영역 밖에서는 검증 요구를 반환한다.

특히 배터리·금속·고분자·조립 라인 사이에서 같은 상태 스키마를 공유하는 것은 가능하나 같은 물성 계수·세정 강도·합격 문턱을 공유할 근거는 not found. 적용 대상마다 품질 요구와 실측 파라미터가 필요하다. 세정 거동의 범위 제한 근거: https://doi.org/10.1021/ie00037a018 ; https://doi.org/10.1002/aic.690430127 ; 기재별 젖음 차이 https://doi.org/10.1177/0263617416645110 ; 코팅별 접착 근거 https://doi.org/10.3390/polym16142073 .

## 7. 최종 결론과 권고-출처 대응표

현 단계에서는 **모델 구현 채택, 실측 계수의 조건부 채택, 범산업 공통 파라미터 및 접착 품질의 자동 승인 보류**를 권고한다. 절대 잔류량-젖음성-경화 후 접착력이 동일 시편군의 초기량·세정 이력과 개별 원자료까지 연결된 공개 실험은 not found. 후기 1차 제거와 전단막 식은 출판 근거가 있으나 하나의 전구간 범용 제거식은 아니며, 이상 희석식은 실제 유막 제거를 대체하지 않는다. 최종 결정을 위해서는 사전 등록한 V2와 같은 독립 계측이 필요하다. 다음 표에서 출처가 지원하는 범위와 제안 범위를 구분한다.

| ID | 권고 | 근거가 실제로 지지하는 범위 및 미해결 사항 | 출처 URL(전문 또는 공식 범위) |
|---|---|---|---|
| M126-R01 | 오염 면밀도 kg/m² 및 제거율 분모 고정 | NVR 추출 범위, 정규화 잔류 실험; 회수율/면적 보정은 제안 | https://store.astm.org/standards/f331 ; https://doi.org/10.1002/aic.690430127 |
| M126-R02 | 유막과 수용성 염을 분리 | 별도의 관측 대상; 막 아래 오염 회수 한계 | https://www.iso.org/standard/73862.html ; https://www.iso.org/standard/73863.html ; https://store.astm.org/standards/f331 |
| M126-R03 | 단계별 1차 제거+유효 잔류를 기본식으로 구현 | 후기 1차 제거 및 포획 잔류 각각 지지; 통합식 범용 검증 not found | https://doi.org/10.1021/ie00037a018 ; https://doi.org/10.1002/aic.690430127 |
| M126-R04 | 연속막·섬 제거와 유도기 분리 옵션 | 해당 유기막 연구에서 구간 전환 관측 | https://doi.org/10.1021/ie00037a017 ; https://doi.org/10.1021/ie00037a018 ; https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1995-Removal-of-Organic-Films-from-Solid-Surfaces-Using-Aqueous-Solutions-of-Nonionic-Surfactants.-2.-Theory.pdf |
| M126-R05 | 전단 지배 원관 유막 모델은 제한 적용 | SS304 관 실험·식·포획 α; 스프레이 등 외삽 불가 | https://doi.org/10.1002/aic.690430127 ; https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1997-Removal-of-oil-films-from-stainless-steel-tubes-1.pdf |
| M126-R06 | 신수와 순환수의 장부 분리; 용해성 헹굼 희석 모형 | 순환 실험 및 염류 계측 범위; 이상 혼합식은 질량수지 제안, V_h 검증 not found | https://doi.org/10.1002/aic.690430127 ; https://www.iso.org/standard/73863.html |
| M126-R07 | 물막 시험은 선별만, 접촉각은 지정 조건 관측 | 공식 시험 적용 범위 | https://store.astm.org/f0022-21.html ; https://store.astm.org/standards/d7334 |
| M126-R08 | OWRK를 보정된 젖음 관측 모델로 채택 | 분산·극성 성분 및 접촉각 평가, 실제 도료 젖음의 조건부 적용 | https://doi.org/10.1002/app.1969.070130815 ; https://www.iso.org/standard/87262.html ; https://doi.org/10.1016/j.porgcoat.2025.109467 |
| M126-R09 | 접촉각 하나로 오염량 역산 금지 | Becker의 층 두께·접촉각·조성 데이터 및 Li의 엔진오일 반례 | https://doi.org/10.1177/0263617416645110 ; https://doi.org/10.1016/j.porgcoat.2025.109467 |
| M126-R10 | 접착 일과 pull-off를 분리 | 도료 젖음과 실제 접착, 표면에너지 증가의 접착 반례 | https://doi.org/10.1016/j.porgcoat.2025.109467 ; https://doi.org/10.3390/polym16142073 ; https://doi.org/10.1016/j.porgcoat.2026.110534 |
| M126-R11 | 시험방법·파괴모드·분모 고정 | pull-off 공식 범위 및 겹침 전단 별도 시험 | https://store.astm.org/standards/d4541 ; https://www.iso.org/standard/83350.html ; https://doi.org/10.3390/ma15155158 |
| M126-R12 | 공개 대응 처리군은 검증 목적에 맞게 사용 | PHB 직접 코팅, C45 접합, PPG 하중/SFE 표; 동일 개별 시편 원자료 not found | https://pmc.ncbi.nlm.nih.gov/articles/PMC11281120/ ; https://www.mdpi.com/1996-1944/15/15/5158 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11255560/ |
| M126-R13 | 공개 자료 오류 및 단위 검토 | Rusen 표 응력 분모 불일치, Radilla SFE 단위 문제; 본 보고서의 원문 검토 판정 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11255560/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11281120/ |
| M126-R14 | 2025 젖음과 2026 접착을 동일 시편 데이터로 결합하지 않음 | 별도 논문; 개별 시편 대응 및 2026 상세 표 not found | https://doi.org/10.1016/j.porgcoat.2025.109467 ; https://orbit.dtu.dk/en/publications/adhesion-investigation-of-waterborne-and-solventborne-epoxy-coati/ ; https://doi.org/10.1016/j.porgcoat.2026.110534 |
| M126-R15 | V1 공개 그림의 반복군 분리 검증 | 원문 Fig. 7; 독립 평가자 및 원자료 확보 필요 | https://drchristinegrant.wordpress.ncsu.edu/files/2016/09/1997-Removal-of-oil-films-from-stainless-steel-tubes-1.pdf |
| M126-R16 | V2 신규 시편의 질량-젖음-접착 연결 및 사전 허용오차 | 불확도 및 검증 일반 원칙; 수치 계획은 제안, 검증 결과 not found | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.6028/NIST.IR.8298 ; https://store.astm.org/standards/f331 ; https://www.iso.org/standard/87262.html ; https://store.astm.org/standards/d4541 |
| M126-R17 | 계수 출처·유효영역·저장복원·보정/검증 버전 관리 | 조건별 실험 계수와 일반 검증 원리; 엔진 구조 및 수치 검증 계약은 제안 | https://doi.org/10.1002/aic.690430127 ; https://doi.org/10.1021/ie00037a018 ; https://doi.org/10.1177/0263617416645110 ; https://doi.org/10.6028/NIST.IR.8298 |
