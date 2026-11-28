---
id: M125-webgpt
question_id: M125
domain: manufacturing-processes
source: webgpt
title: 분사 도장의 층별 전착 효율과 습도막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SPRAY_PAINTING,SENSOR_PAINT_A,SENSOR_PAINT_B,SENSOR_PAINT_C 행의 공정 모델·실측 연결 한계
---
# M125 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M125 연구 보고서 — 프라이머·색상·투명 도장 순차 패스의 습도막 형성 축약 모델

조사일: 2026-11-28. 범위: 액상 분무 도장, 금속 및 비금속 부품, 고정 시간 간격 또는 이벤트 기반 제조 시뮬레이터. 딥리서치 미사용. 일반 웹 검색에서 ASTM/ISO 공식 범위, EPA 원본 시험 보고서, 대학 저장소 및 연구 논문을 검색하고 열람하였다. 유료 표준의 전문은 확보한 것으로 간주하지 않았다. PDF의 표·그림은 본문 추출과 페이지 이미지 확인을 시도했으며 AP-42 표는 이미지로 확인했고 일부 PDF 페이지 이미지는 캐시 오류로 확인하지 못했다. 'not found'는 이번 검색에서 필요한 증거를 확보하지 못했다는 뜻이며, 존재하지 않는다는 뜻이 아니다.

## 0. 결론 및 증거 수준

**채택 권고: 층별 비휘발분 질량수지 + 보정된 공간 분사 커널 + 휘발분 상태 + 건조 후 광학 은폐 모듈.** 이 조합은 하나의 전사효율(transfer efficiency, TE) 상수만 사용하는 모델보다 원인을 분리할 수 있다. 도료 공급량·고형분·분사기 설정·이동 경로는 입력, 도막의 질량·습두께·건조두께·색상 은폐율·과분사 고형분은 별도의 출력으로 둔다. CFD나 도료 분무 입자 추적을 기본 실행 경로에 요구하지 않는다. 이는 본 보고서의 설계 제안이며, 아래의 질량수지·도막 시험 표준 및 분사 연구를 결합한 것이지 단일 논문에서 세 층의 통합 정확도를 인증받은 모델은 아니다.

- **확립:** ASTM D5066-91(2023), D5286-25는 분사에 소비된 도료 고형분에 대한 대상에 부착된 고형분의 비로 전사효율을 정의한다. ISO 2808:2019는 습도막과 건조도막 측정법을 구분한다. 출처: https://store.astm.org/d5066-91r23.html ; https://store.astm.org/standards/d5286 ; https://www.iso.org/standard/71583.html
- **일반 실무/조건부:** 단일 스트로크 시험으로 도포율 분포를 측정하여 여러 패스를 합성하고, 위치별 두께를 검증하는 방법이 사용된다. Arıkan & Balkan (2000), Journal of Robotic Systems 17(9), 479–494, https://doi.org/10.1002/1097-4563(200009)17:9%3C479::AID-ROB3%3E3.0.CO;2-L ; (2001), CIRP Annals 50(1), 291–294, https://doi.org/10.1016/S0007-8506(07)62124-6
- **쟁점/미확립:** 고정 TE를 서로 다른 분사기, 도료, 형상, 가장자리 경로에 이전할 수 있다는 주장, 습도막 두께가 곧 은폐력이라는 주장, 프라이머·베이스·클리어의 독립 선형 합성이 wet-on-wet 계면에서도 유효하다는 주장은 보편적으로 성립한다고 볼 수 없다. 서로 다른 시험판에서 큰 TE 차이가 확인되고 금속성 도료는 ISO 6504-1의 범위 밖이다. 출처: https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf ; https://www.iso.org/standard/70902.html
- **검증 상태:** 세 층 전체의 시간별 노즐 유량, 조성, 도포 전후 개별 질량, 습·건 두께 지도, 광학 측정, 불확도를 모두 동일 시편 ID로 연결한 공개 데이터셋: **not found**. 공개 개별 연구를 이용한 부분 검증은 가능하지만 통합 물리 모델의 실측 정확도 합격을 선언하지 않는다.

### 0.1 가정

프라이머(P), 색상 베이스(B), 투명 클리어(C)의 순서로 도포한다. 한 층은 여러 번의 분사 패스가 될 수 있다. 전처리 및 전착(E-coat)은 초기 기판 상태 또는 별도 공정으로 처리한다. 초기 버전에서는 표면 패치 위에 균일한 조성의 액상 도료가 부착되며, 층 사이의 용해·혼합·흘러내림·침투 및 비휘발분 손실은 없다고 가정한다. 플래시오프 및 경화에 따른 부피 변화는 분리한다. 실제 부품의 허용 두께, 조성, 장비, 공정 시간은 제공되지 않았으므로 특정 공장에 대한 수치 보증은 하지 않는다. 자동차 도장의 전처리·프라이머·상도·플래시오프·경화 분리는 EPA AP-42 §4.2.2.8의 공정 기술과 일치하나 모든 공장이 동일한 순서를 가진다는 의미는 아니다. https://www.epa.gov/sites/default/files/2020-10/documents/c4s02_2h.pdf

## 1. (a) 공정 경계와 독립 계측

### 1.1 경계 정의

부품별 시작 시각은 해당 도료의 최초 분사 직전, 종료는 최종 패스의 부착 완료 또는 지정된 플래시오프/경화 직후이다. 두 종료점을 별도 이벤트로 기록한다. 계량 경계는 혼합·희석 완료된 도료가 노즐에서 실제 배출되는 지점부터 목표 부품의 노출 표면, 그리고 목표 외 부착·부스 배기·필터·회수로 이어지는 분기까지이다. 순환 탱크의 유량 자체, 세척용 용제, 색 교체 퍼지, 호스 충전, 리턴 유량, 분사 대기 시간은 노즐 분출량으로 잘못 더하지 않는다. 퍼지는 별도 원가/폐기물 계정이다. 다부품 동시 도장은 각 부품으로의 배분 합이 전체 분출량을 넘지 않아야 한다. EPA의 자동차 생산 측정에서는 격리 공급 계통, 체적 또는 중량 소비 측정, 도장 전후 질량 측정을 구분한다. 출처: US EPA (2008), EPA-453/R-08-002, §18–19, https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT ; https://store.astm.org/d5066-91r23.html

### 1.2 입력·계측 계약

| 변수 | 단위·분모 | 독립 계측 또는 기록 방법 | 근거 URL |
|---|---|---|---|
| q_m(t), Q(t) | kg/s, m³/s; 실제 노즐 분출 습도료 | 일정 시간 포집 중량 차/시간, 교정된 질량 유량계, 또는 체적 총량계와 온도별 액체 밀도. 노즐 ON 신호와 동기화 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100KKJ3.TXT ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT |
| ρ_l | kg/m³; 혼합 후 습도료 질량/부피 | 희석/혼합 후 시료의 밀도, ASTM D1475를 EPA 절차에서 지정 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT |
| w_s | kg 비휘발분/kg 혼합 습도료 | ISO 3251:2019 또는 ASTM D2369; 지정 온도·시간 후 잔류 질량/초기 시료 질량, 배치별 기록 | https://www.iso.org/standard/73848.html ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT |
| φ_s, ρ_d | m³ 건조막/m³ 습도료; kg 건조막/m³ 건조막 | 건조 시험판의 아르키메데스 밀도 및 체적 고형분, ISO 3233-1:2019의 적용 범위에 맞는 경우 | https://www.iso.org/standard/77255.html |
| η_s | kg 부착 건조 고형분/kg 분출 고형분; 0–1 | 목표판/포일 전후 질량, 무도장 블랭크 보정, 분사량 및 w_s로 계산; 동일 부품·도료·경로 | https://store.astm.org/d5066-91r23.html ; https://store.astm.org/standards/d5286 |
| v, p, W, z, θ | m/s, m, m, m, rad; 이동속도, 패스 중심 간격, 정의된 폭, 이격, 표면 법선과 분사축 각도 | 로봇 TCP 및 부품 자세 로그, 시험판 한 스트로크의 횡방향 두께 지도, CAD/좌표 정합 | https://doi.org/10.1002/1097-4563(200009)17:9%3C479::AID-ROB3%3E3.0.CO;2-L ; https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf |
| P_air, Q_air, ω, V_e, u_booth | Pa(게이지/절대 구분), 표준 m³/s, rad/s, V, m/s | 분무/성형 공기, 벨 회전, 전압, 부스 유속을 별도 로그; 표준 유량의 기준 온도·압력 기록 | https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf ; https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf |
| h_w, h_d | m 또는 µm; 지정 시각의 기판 대비 해당 층 두께 | ISO 2808 습막/건막 방법, 경화 후 자기·와전류(총 두께), 단계별 쿠폰/단면, 적합한 다층 측정 | https://www.iso.org/standard/71583.html ; https://doi.org/10.1109/TTHZ.2014.2325393 |
| Y_B, Y_W, R(λ) | 0–1 반사율(또는 Y 0–100으로 통일); 흑/백 기판, 파장 및 측정 기하 | 흑백 대비 차트와 분광광도계, 동일 건조두께, 동일 조명·관측 조건 | https://www.iso.org/standard/70902.html ; https://store.astm.org/d2805-11r23.html |

ISO 3251의 비휘발분은 시험 온도·시간에 따라 잔류 용제, 열분해, 저분자 휘발 등으로 달라지는 조작적 측정값이다. 경화 공정의 실제 비휘발 잔류 기준과 반드시 일치한다고 간주하지 않는다. ISO 3233-1은 공기건조재에 우선 적용하며 다른 재료에서 검토가 부족하고 임계 안료 체적농도를 초과하는 경우 범위 밖이다. 두 표준 모두 공식 범위를 확인했다. https://www.iso.org/standard/73848.html ; https://www.iso.org/standard/77255.html

### 1.3 질량 계측 상세

혼합 시료 팬의 빈 질량 m_0, 투입 직후 질량 m_1, 지정 건조/경화 뒤 질량 m_2가 모두 kg이면

$$w_s=(m_2-m_0)/(m_1-m_0),\qquad q_m=\rho_l Q.$$

분사량은 M_out = 적분 q_m(t)dt. 유량계 검증은 실제 분사 시작·끝과 포집 질량의 동기화를 통해 시행한다. 대상 시편의 도장 전후 질량과 같은 열이력을 겪는 무도장 블랭크를 써서

$$M_{\rm dep,s}=(m_{\rm coated,after}-m_{\rm before})-(m_{\rm blank,after}-m_{\rm blank,before}),$$

$$\eta_s={M_{\rm dep,s}\over \int w_s(t)q_m(t)dt},\qquad TE[\%]=100\eta_s.$$

블랭크는 동일 크기/기판 또는 적절히 면적·질량 보정한 대응 시편으로 한다. 분모는 분출한 전체 **고형분**이다. 기존 하층이 추가 열이력으로 질량을 잃으면 하층 동일 열이력 대조군 또는 분리 가능한 witness coupon을 둔다. 위 식은 ASTM/EPA 측정 정의에서 유도한 구현식이다. EPA 2008 §18은 시험별 고형분 중량 및 도료 소비량으로 TE를 계산하고, ASTM D5066은 실제 부품 또는 포일 대안을 제공한다. https://store.astm.org/d5066-91r23.html ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100BRMR.TXT

유량이 0이면 TE는 0이 아니라 정의 불가로 기록한다. 같은 경화 기준인데 TE가 1을 초과하거나 음수이면 센서 교정·영점·수분 흡수·하층 손실·분사량 경계를 재검토하고 자동으로 값을 잘라 정상 데이터로 취급하지 않는다. 이는 질량수지의 수학적 제약 및 QA 제안이다.

### 1.4 패스 겹침

본 연구의 정의: W를 실측 폭(예: 최대 두께의 절반이 되는 두 지점 간 폭 FWHM, 또는 교정된 유효 팬 폭)으로 고정하고, p를 두 스트로크 중심선 거리로 두면 명목 겹침은 O = 1 - p/W. 100O가 퍼센트이다. p>W이면 음수는 간격을 뜻한다. 서로 다른 폭 정의를 혼용하지 않는다. 50% 겹침은 p=W/2라는 기하 정의이지 TE가 50% 또는 도막 두께가 50% 증가한다는 뜻이 아니다. 패스 경계/선단의 부품 밖 분사, 분사기 트리거 on/off, 속도 가감속 및 왕복 전환을 별도 경로로 기록한다. 단일 스트로크의 횡단 두께 프로파일이 측정 가능한 모델이라는 근거: Arıkan & Balkan (2000), Journal of Robotic Systems, https://doi.org/10.1002/1097-4563(200009)17:9%3C479::AID-ROB3%3E3.0.CO;2-L ; Fisher & Summerson (2004), EPA/CTC ETV 보고서, Fig. 2–3, https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf

## 2. (b) 지배식 — 상태·질량수지·공간 누적

### 2.1 Level 0: 평균 질량수지 (확립된 보존식 + 설계 단순화)

층 l∈{P,B,C}, 시간 t_k, 간격 Δt_k [s]에 대하여, 분사 ON 구간에서

$$\Delta M_{{\rm out},l,k}=\int_{t_k}^{t_{k+1}}q_{m,l}(t)dt,$$
$$\Delta M_{{\rm out,s},l,k}=\int_{t_k}^{t_{k+1}}w_{s,l}(t)q_{m,l}(t)dt,$$
$$\Delta M_{{\rm dep,s},l,k}=\eta_{{\rm part},l,k}\Delta M_{{\rm out,s},l,k},$$
$$\Delta M_{{\rm miss,s},l,k}=(1-\eta_{{\rm part},l,k})\Delta M_{{\rm out,s},l,k}.$$

여기서 M은 kg, η_part는 목표 부품 전체 기준 고형분 전사효율, miss는 해당 목표에 남지 않은 고형분이다. 시간별 η,w가 변하면 적분 내부에서 곱한다. 질량수지 residual은 M_out,s - M_dep,s - M_miss,s [kg]로 기록한다. 설계상 목표 외 다른 부품, 지그, 부스 벽, 회수, 필터, 배기 등으로 miss를 다시 분할할 수 있다. miss 전체가 공기 배출량이라는 해석은 금지한다. EPA의 TE와 VOC 산정은 별개이며 고형분·휘발성 용제·배기 제어를 구분한다. https://store.astm.org/standards/d5286 ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT

표면적 A_l [m²], 경화 건조막 밀도 ρ_d,l [kg/m³]로 평균 건조막 증가량은

$$\Delta\bar h_{d,l}={\Delta M_{{\rm dep,s},l}\over \rho_{d,l}A_l}.$$

이때 고형분 측정과 경화막 질량의 기준이 일치하고 기판에 침투하지 않는다는 가정을 명시한다. 단위는 kg/(kg/m³·m²)=m, 10^6을 곱하면 µm. 이는 질량·부피·면적 관계에서 유도한 식으로 ISO 3233-1의 밀도/체적 고형분 측정과 일관된다. https://www.iso.org/standard/77255.html

### 2.2 Level 1: 패치별 분무 커널 (권고 모델)

부품 표면 패치 j의 면적 A_j [m²], 위치 x_j [m], 법선 n_j, 분사기 위치/자세 r(t), 조건 u(t)=(z,θ,v,P_air,Q_air,ω,V_e,점도,온도,부스 유속 등)을 기록한다.

평면 기준의 정규화된 예시 커널:

$$G_l(x,y;u)={1\over 2\pi\sigma_{x,l}\sigma_{y,l}}\exp\left[-{1\over 2}\left({x^2\over\sigma_{x,l}^2}+{y^2\over\sigma_{y,l}^2}\right)\right].$$

x,y,σ_x,σ_y [m], G [m⁻²], 무한 평면 적분은 1. 가우시안은 본 보고서의 계산 편의 가정이며 실제 공기분무/벨의 다봉·비대칭 프로파일에 대한 보편 법칙이 아니다. 실측 히스토그램/스플라인 커널로 교체 가능하게 한다. 측정한 단일 패스 건조막 h_d(x,y)에 ρ_d를 곱해 면적당 고형분 분포를 얻고 공급 고형분으로 나눈다. Arıkan & Balkan (2000, 2001)의 실험적 도포 분포 및 CAD 삼각형 모델, Mark 등 (2012)의 실제 clearcoat 패널 결과를 모델 구조의 근거로 삼는다. https://onlinelibrary.wiley.com/doi/pdf/10.1002/1097-4563%28200009%2917%3A9%3C479%3A%3AAID-ROB3%3E3.0.CO%3B2-L ; https://doi.org/10.1016/S0007-8506(07)62124-6 ; https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf

평면 또는 약한 곡률에서 가시성 및 투영을 포함한 비음수 패치 배분율:

$$f_{j,l}(t)=\int_{A_j}G_l(\Pi_{r(t)}x;u(t))\,\chi_{\rm visible}(x,t)\,\max(0,n(x)\cdot d(t))\,dA.$$

Π는 분무 기준 평면으로 투영, d는 표면에서 분사기 방향의 단위 벡터, χ_visible은 노출/가림 0 또는 1이다. 이 식은 직선 투영과 한 번의 표면 충돌을 가정한 제안이다. 복잡 형상은 투영 Jacobian을 정확히 적용하고 한 광선에서 중복 적중하지 않도록 한다. Σf_j≤1인 규약을 유지하며 f_j 합이 1보다 작으면 나머지는 기하학적 이탈로 보존한다. 곡면에서 Σf>1이면 잘못된 투영/중복을 수정한다. 정전기적 감싸기·모서리 전기장 효과는 별도 커널 또는 고충실도 해석 없이는 재현하지 않는다. 근거: Mark, Andersson, Tafuri, Engström, Söröd, Edelvik & Carlson (2012), 12th ICLASS, https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf

무한/충분히 큰 목표의 고형분 부착 계수 η_ref,l(u) [0–1]를 사용하면

$$\Delta m_{s,j,l}=\int_{t_k}^{t_{k+1}} q_{m,l}(t)w_{s,l}(t)\eta_{{\rm ref},l}(u(t))f_{j,l}(t)dt,$$
$$\Delta M_{\rm geom,s}=\int q_m w_s(1-\sum_j f_j)dt,$$
$$\Delta M_{\rm nonstick,s}=\int q_m w_s(1-\eta_{\rm ref})\sum_j f_jdt,$$
$$\Delta M_{\rm out,s}=\sum_j\Delta m_{s,j}+\Delta M_{\rm geom,s}+\Delta M_{\rm nonstick,s}.$$

이때 η_ref는 실제 무한 평면을 측정했다는 뜻이 아니라 기준 대형판/커널 규약의 보정계수이다. 위에서 기하학적 이탈과 비부착 구분은 모델 내부 귀속이며 실제 필터별 회수량으로 검증하기 전에는 물리적으로 관측된 분배로 표시하지 않는다. 유효 부품 TE = 적분 q_m w_s η_ref Σf / 적분 q_m w_s.

**이중 계상 금지:** 이미 실제 목표 크기와 경로에서 계량한 η_part를 쓰는 경우, g_j = f_j/Σf_j (Σf>0)로 상대 위치 분배만 하고 Δm_s,j=η_part ΔM_out,s g_j로 계산한다. η_part와 가장자리 이탈 계수 Σf_j를 다시 곱하지 않는다. Σf=0이면 이 경로의 η_part도 0이어야 하며 불일치는 오류로 처리한다. EPA/CTC의 대형·소형판 TE 차이는 목표 경계의 중요성을 입증하는 조건부 자료다. https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf

### 2.3 일정 속도, 긴 평행 스트로크의 해석해

x 방향으로 충분히 긴 스트로크를 속도 v>0 [m/s]로 움직이고 y_n=n p [m]에서 분사하며 q_m,w_s,η_ref,σ_y가 일정하면, 무한 길이 근사에서 한 패스 건조두께:

$$h_{d,n}(y)={q_m w_s\eta_{\rm ref}\over \rho_d v\sqrt{2\pi}\sigma_y}\exp[-(y-y_n)^2/(2\sigma_y^2)].$$

모든 패스를 합하면 h_d(y)=Σ_n h_d,n(y). 내부 반복 패턴의 한 피치 평균은

$$\bar h_d={q_m w_s\eta_{\rm ref}\over \rho_d v p}.$$

이는 본 연구의 정규화 커널을 적분한 해석해이다. 폭/피치가 균일할 때 평균 두께의 v,p 반비례와 유량 비례를 확인하는 코드 단위시험에 적합하다. 시작/종료, 코너, 유한판에는 2.2의 경로 적분을 사용한다. 가감속에서 q/v의 특이점을 회피하기 위해 시간 적분을 우선한다. 두께 분포의 시간/속도 의존을 연구한 사례: https://www.mdpi.com/2079-6412/13/8/1434 (2023, Coatings 13, 1434; 단층 대형 선박면 연구). 이 출처의 평균값이나 특정 속도를 자동차 도장 일반 계수로 사용하지 않는다.

### 2.4 습도막과 플래시오프: 최소 2-재고 모델

비휘발분과 휘발분 질량을 별도로 갖는다. 습도료 질량 기준으로 η_s를 그대로 휘발분의 전사효율로 적용할 수 있는 것은 분사 중 용매 손실/선택적 분리가 무시될 때뿐이다. Tan & Flynn의 연구는 분무 중 휘발 성분이 충돌 전후에 증발하는 극한을 구분한 질량수지 접근을 제시한다. https://pubmed.ncbi.nlm.nih.gov/11800405/

제안하는 상태: S_j,l [kg], V_j,l [kg] = 부착된 비휘발분 및 잔류 휘발분. 분출 기준 휘발분 질량은 ΔM_out,v=∫q_m(1-w_s)dt. 도착·부착 비율 η_v,arrival [0–1]을 독립 계측하거나, 단순 근사에서 η_v,arrival=η_ref,s로 선언한다. 분사 비행 중 증발 또는 목표 밖 분출은 V 상태에 더하지 않는다.

$$\dot S_{j,l}=q_m w_s\eta_{{\rm ref},s} f_j,$$
$$\dot V_{j,l}=q_m(1-w_s)\eta_{{\rm ref},v}f_j-k_{e,l}V_{j,l}.$$

k_e [s⁻¹]는 지정 온도·습도·풍속·도료별 플래시오프 실험으로 추정할 1차 유효 계수이다. 일정 스텝 동안 휘발분 부착률 J_v [kg/s]와 k_e가 일정하면

$$V_{k+1}=V_k e^{-k_e\Delta t}+{J_v\over k_e}(1-e^{-k_e\Delta t}),$$

k_e=0이면 V_{k+1}=V_k+J_vΔt. 증발량은 V_k+J_vΔt-V_{k+1} [kg]. k_e는 자료 없이 정하지 않는다. 실제 자동차 코팅에서 시간에 따른 습→건 변화 측정 가능성은 다음 연구에서 확인된다: https://opg.optica.org/ao/abstract.cfm?uri=ao-44-32-6849 (Applied Optics 44, 6849, 2005). 일반적인 1차 동역학의 자동차 도료별 k_e 수치 범위: **not found**. 적합하지 않으면 기존 건조/열·물질전달 모델로 교체한다.

부피 가산 근사에서 ρ_v [kg/m³]는 유효 휘발 성분 밀도, ρ_d는 경화 건조막 밀도:

$$h_{w,j,l}={1\over A_j}\left({S_{j,l}\over\rho_{d,l}}+{V_{j,l}\over\rho_{v,l}}\right),\qquad h_{d,j,l}={S_{j,l}\over\rho_{d,l}}.$$

이는 정확한 습도막 상태방정식이 아닌 제안이다. 수축, 반응 부산물, 기공 또는 비가산 부피가 중요하면 별도 측정된 V(S,V,T,cure) 또는 밀도 함수를 사용한다. 혼합 후 습도료 밀도와 체적 고형분이 일관되고 도착 조성 보존, 비행 증발 없음, 지정 경화 상태를 가정할 때만

$$\phi_s={w_s\rho_l\over\rho_d},\qquad h_d\simeq\phi_s h_{w,0}.$$

h_w,0는 증발 전 같은 면적의 초기 액막 두께이지 플래시오프 후 임의 시각의 습두께가 아니다. ISO 3233-1의 적용범위 제한 및 비휘발분 시험 조건을 준수한다. https://www.iso.org/standard/77255.html ; https://www.iso.org/standard/73848.html

도료 밀도·고형분·공간 커널의 곱만 관찰하면 각각을 유일하게 식별하기 어렵다. 예를 들어 평균 DFT만으로는 η와 w_s를 분리할 수 없으므로 유량, 고형분, 밀도, 질량 및 커널을 독립 시험으로 고정한다. 이는 식의 식별가능성에서 직접 도출된다.

### 2.5 공통 엔진 연결과 계정

각 부품에 surface_id, patch_id, layer_id, pass_id, 재료 및 레시피 revision을 저장한다. 이벤트는 spray_on/off, pass_end, flash_start/end, cure_end, measurement로 분리한다. 매 스텝 Δt는 실제 물리 초로 기록하고 이벤트 구간을 잘라 적분한다. Δt가 패스 시간보다 길더라도 경로가 사라지지 않도록 하위 적분한다. 분사 폭에 비해 이동량이 지나치게 커지면 수치 분할을 줄이고, 두께/질량 출력이 사전에 정한 수치 허용오차 내에서 수렴하는지 비교한다. 고정 30초 등 제조 틱을 그대로 공간 커널 샘플링에 적용하지 않는다. 이는 구현 제안이다.

총 질량, 과분사 고형분, 소비 도료·희석제, 압축공기 표준 체적(∫Q_air dt), 전기에너지(∫P_el dt), 오븐 열에너지 등은 따로 기록한다. Q_air 기준 상태, P_el [W], 에너지 [J]를 보존하고 에너지 소비량을 곧 도막 두께로 환산하지 않는다. 분사기 공기 및 설정이 실제 시험의 독립 입력이라는 사례: https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf ; https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf

## 3. (b 계속) 층별 광학 피복률 — 두께와 은폐의 분리

### 3.1 세 가지 피복률 정의

서로 다른 KPI를 같은 'coverage'로 기록하지 않는다.

- 기하 피복률 C_geo,l = (Σ_j A_j 1[h_d,j,l ≥ h_detect,l])/(Σ_j A_j). h_detect는 검출 한계/최소 존재 기준, m. 분모는 해당 도료의 의도된 도장 면적. 실제 품질 판정 두께와 구분.
- 규격 피복률 C_spec,l = (Σ_j A_j 1[L_l ≤ h_d,j,l ≤ U_l])/(Σ_j A_j). L,U [m]는 해당 제품 규격.
- 광학 대비비 CR_l = Y_B,l/Y_W,l. Y_B, Y_W는 같은 건조두께와 측정기하에서 흑색/백색 기판 위 도료의 휘도 관련 삼자극값 Y. 분모는 백색 기판 위 도막의 Y; 면적 비율이 아니다. Y_W=0이면 정의 불가. ISO 6504-1:2019에서 98% 은폐력 조건을 사용하는 것은 해당 표준 범위에서이다. https://www.iso.org/standard/70902.html ; https://store.astm.org/d2805-11r23.html

앞의 두 면적비는 본 연구의 설계 정의이다. 공정 승인 시 광학 대비와 두께가 동시에 충족되는 면적을 별도로 계산할 수 있지만 통계 및 임계값을 사전에 고정한다.

### 3.2 프라이머 및 비금속성 불투명 베이스 — Kubelka–Munk 2-flux

Paul Kubelka (1948), Journal of the Optical Society of America 38(5), 448–457, https://doi.org/10.1364/JOSA.38.000448 는 흡수/산란을 이용한 두 방향 광속의 단순화 모델이다. ISO 6504-1:2019 공식 범위 및 공개 표준 미리보기 §5에 근거하여, 건조 도막 두께 d [µm], 흡수계수 K(λ) 및 산란계수 S(λ) [µm⁻¹], 하층의 확산 반사율 R_g(λ) [0–1]에 대해

$$a=1+K/S,\quad b=\sqrt{a^2-1},\quad R_\infty=a-b,$$
$$R(d;R_g)={1-R_g[a-b\coth(bSd)]\over a+b\coth(bSd)-R_g}.$$

S>0인 경우를 우선 적용한다. 수치적으로 d=0은 R_g, K=0 또는 bSd≈0인 경우는 해석적 극한/안정 계산을 사용한다. 두께가 매우 크면 R∞에 접근한다. 실측 R∞가 있으면 K/S=(1-R∞)^2/(2R∞). 흑색 기판(R_g=0)의 반사율 R_B = 1/[a+b coth(bSd)]이고 백색 기판은 실측 R_g,W를 대입한다. 파장별 R(λ)를 계측 조명·관측자 가중치로 적분하여 Y를 계산하거나 표준의 제한 범위에서 직접 Y/100을 사용한다. 공식: https://www.iso.org/standard/70902.html ; §5 공개 미리보기 https://www.theiteh.com/catalog/standards/cen/9f5cfdad-62ab-4add-8efa-68c22173a787/en-iso-6504-1-2019 ; https://opg.optica.org/josa/abstract.cfm?uri=josa-38-5-448

권고 보정: 동일 조성/경화 이력으로 여러 도막 두께를 만든 흑백 차트에서 분광반사율을 측정하여 K,S≥0를 추정하고 불투명한 두꺼운 시편으로 R∞를 독립 고정한다. 1개 두께에서 단일 반사율만 갖는 데이터는 K,S를 동시에 분리하기 어렵다. 보정과 검증의 두께 구간을 분리한다. P와 B에 서로 다른 K,S를 적용한다. 표면 반사·광택을 포함하는 실제 기하와 2-flux 확산 반사 모델이 일치하는지 확인한다.

ISO 6504-1은 백색/밝은색, Y≥70, 은폐력>80%라는 범위를 명시하며 형광 및 금속성 도료에는 적용되지 않는다. ASTM D2805-11(2023)은 Y>15%인 공기건조막의 은폐력, 적절한 수정 시 소부막에 사용한다. ISO 6504-3:2019는 조적·콘크리트·실내용 도료 대상으로 자동차에 그대로 규격 인증할 수 없다. https://www.iso.org/standard/70902.html ; https://store.astm.org/d2805-11r23.html ; https://www.iso.org/standard/70903.html?browse=tc

자동차용 특정 P/B 제품의 파장별 K,S 절대값 및 두께·측정기하까지 연결한 공개 범위: **not found**. 도료 색상이나 안료 wt%만으로 K,S를 추정해 실측값으로 등록하지 않는다.

### 3.3 투명 클리어 — 별도 모델

투명층의 목적은 하층 색을 감추는 것이 아니라 투과·표면 광학 특성과 보호를 고려하는 것이므로 프라이머/색상층과 같은 CR 합격 기준을 강제하지 않는다. 다층 자동차 도막의 기능·층별 측정에 대한 근거: Su, Shen & Zeitler (2014), IEEE Transactions on Terahertz Science and Technology 4(4), 432–439, https://doi.org/10.1109/TTHZ.2014.2325393

초기 모델에서는 균일 비산란·비형광 투명막에서 흡수만을 고려하는 단일 통과 근사를 제안한다.

$$T_C(\lambda)=\exp[-\alpha_C(\lambda)d_C],$$
$$R_{\rm stack,diff}(\lambda)\approx T_C(\lambda)^2 R_B(d_B;R_P(d_P;R_{\rm substrate})).$$

α_C [µm⁻¹]는 가시광 흡수계수, d_C [µm]. 두 번째 식은 빛이 상하로 각각 한 번 수직 통과한다는 단순 경로이며 실제 다중반사·각도 분포·표면 Fresnel 반사·굴절·광택·산란을 무시한다. 흡수만 있는 단순 극한이며 최종 광택/DOI/색차 예측을 검증하지 않은 상태에서 제품 품질 판정에 쓰지 않는다. 투명층은 기본적으로 h_d 및 C_spec으로 관리하고, 가시광 투과/헤이즈/광택/DOI의 실측 모듈을 별도 도입한다. Fisher & Summerson (2004) ETV에서는 광택 및 DOI를 독립 평가하였다. https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf

THz 영역에서 얻은 굴절률·소광계수를 가시광 은폐의 K,S 또는 α_C로 대입하지 않는다(측정 파장과 물리적 정의가 다름). Su 등(2014) Table I은 THz 광학 물성 자료이며 가시광 색상 자료가 아니다. https://api.repository.cam.ac.uk/server/api/core/bitstreams/7d430697-369a-494d-a1eb-6dc72045b5cf/content

자동차 투명 클리어의 가시광 α_C 범위, 광택·헤이즈·DOI를 분사량 및 경화 이력과 함께 측정한 재사용 가능한 계수 데이터: **not found**. 금속/펄 베이스의 방향성 반사, 안료 플레이크 배향, 표면 거칠기와 습윤막 색상은 별도 측정과 다각도 모델이 필요하며 ISO 6504-1의 적용대상이 아니다. https://www.iso.org/standard/70902.html

## 4. (c) 공개 계수 범위와 조건 — 전사효율, 고형분, 두께, 분사 설정

### 4.1 자동차 산업의 역사적 범위 (초기 시나리오용, 실측 보정값 아님)

US EPA AP-42 §4.2.2.8, 1982년 자료를 1995년에 재편집, Table 4.2.2.8-2, 문서 인쇄 p.4.2.2.8-7 (PDF 7번째 페이지)를 이미지로 확인했다. 표의 괄호는 해당 역사적 범위이다. 물을 제외한 부피 고형분이라는 각주에 유의한다. 1 mil=25.4 µm로 환산한 아래 두께는 원표 기반 계산이다. 원표: https://www.epa.gov/sites/default/files/2020-10/documents/c4s02_2h.pdf

| 공정(원표 분류) | TE 범위 % | 부피 고형분 범위(물 제외) | 도막 두께 범위(µm, 환산) | 근거 |
|---|---:|---:|---:|---|
| 용제형 spray prime | 35–50 | 0.20–0.35 | 7.62–63.50 | AP-42 Table 4.2.2.8-2 |
| 용제형 spray guide coat | 35–65 | 0.25–0.55 | 12.70–38.10 | 같은 표 |
| 수계 spray guide coat | 25–40 | 0.60–0.65 | 12.70–50.80 | 같은 표 |
| 용제형 basecoat | 30–50 | 0.13–0.48 | 20.32–25.40 | 같은 표 |
| 용제형 clearcoat | 30–65 | 0.30–0.54 | 30.48–38.10 | 같은 표 |
| 전착 프라이머(비분무) | 85–100 | 0.84–0.87 | 12.70–20.32 | 같은 표; 별도 공정 |

표 전체 근거 URL: https://www.epa.gov/sites/default/files/2020-10/documents/c4s02_2h.pdf

이 값은 과거 산업 배출 추계용 자료다. 도료 종류, 공장, 측정법 등이 특정된 현대 장비의 보정 범위 또는 안전 운전 범위로 쓰지 않는다. 수계의 물 제외 φ*와 혼합 습도료 전체 기준 φ_s는 다르다. 물 제외 기준의 부피 분율을 φ*=V_s/(V_total−V_water)라고 정의하면, 부피가 동일 기준일 때 φ_s=φ*(1−V_water/V_total)로 환산할 수 있다. 물 비율을 모르면 환산하지 않는다. 전착의 높은 수치는 분무 TE로 이전하지 않는다.

US EPA (2008), Control Techniques Guidelines for Miscellaneous Metal and Plastic Parts Coatings는 일반 공기 분무의 전형적인 TE 25–40%, 액상 정전기 분무 60–90%를 기술한다. 이는 장비 분류의 참고 범위이고 특정 프라이머/색상/클리어 계수가 아니다. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001JAL.TXT

Poozesh, Akafuah & Saito (2018, online 2017), Proceedings of the Institution of Mechanical Engineers, Part D: Journal of Automobile Engineering 232(2), 자동차 도장 기술 리뷰는 산업 전체 TE를 50–60% 수준으로 추정한다. 이는 리뷰의 집계 추정이며 독립 계측으로 확인한 모든 공정 공통 상수가 아니다. https://doi.org/10.1177/0954407017695159

### 4.2 가장 적합한 삼종 도료 시험: EPA/CTC ETV 2004

Robert Fisher & Lynn Summerson (2004), Environmental Technology Verification Report – Anest Iwata Corporation W400-LV Spray Gun, CTC/NDCEE for US EPA. 자동차 재도장용 PPG NCP-280 primer, DBC-16640 basecoat, DCU-2010 clearcoat를 시험했다. 대형판은 36×36 in 포일 덮인 철제 backboard, 별도의 12×18 in 품질 측정판; 소형판은 5×12 in 철판. 조합별 3개 반복. 대형에서는 직접 가장자리 밖 분사 없음, 소형에서는 첫·마지막 패스의 50%가 상하 가장자리를 넘도록 설정. 대형 TE와 DFT는 같은 개별 시편의 paired 데이터가 아님. 소형은 같은 종류의 소형 품질/TE 시편을 사용했다. 원본 정부 확인서: https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf ; 원 보고서 전문(제조사 호스팅 복제본, §3.2, §4–5): https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf

측정 조건: W400-LV는 1.4 mm fluid tip, 동적 입력 공기압 20 psig, 공기유량 6 scfm. 부스 유속 0.4–0.7 m/s. 보고서의 시험편 경화는 110°C, 1시간이었다. 대형판 이격 15.2 cm, 소형은 도료별로 다름. 자료 출처: 위 보고서 §3.2.1, 인쇄 pp.9–10, 15–17, Configuration and Setup 및 Response Factor Results 표. 아래 표는 W400-LV만 발췌한 자료로, 공정 조건과 평균 응답은 원 보고서의 서로 다른 표에서 가져왔다.

| 조건 | P 대형/소형 | B 대형/소형 | C 대형/소형 |
|---|---:|---:|---:|
| 팬 폭 cm | 19.1 / 25.4 | 22.9 / 25.4 | 15.2 / 12.7 |
| Number Passes (원표) | 4 / 2 | 4 / 2 | 5 / 3 |
| Number Coats (원표) | 1 / 1 | 1 / 1 | 2 / 2 |
| 이격 cm | 15.2 / 18.4 | 15.2 / 15.6 | 15.2 / 10.8 |
| 수평 이동 거리 cm | 91.4 / 76.2 | 91.4 / 80.0 | 91.4 / 76.2 |
| 수평 속도 cm/s | 30 / 23 | 19 / 19 | 28 / 31 |
| TE 평균 % | 84.9 / 30.8 | 59.9 / 18.6 | 77.0 / 30.0 |
| TE 반복 표준편차 %p | 0.5 / 1.1 | 0.8 / 0.2 | 0.4 / 0.3 |
| DFT 평균 µm(원표 mil 환산) | 20.32 / 12.70 | 7.62 / 5.08 | 48.26 / 53.34 |
| DFT SD µm(원표 mil 환산) | 2.54 / 2.54 | 0.00 / 2.54 | 2.54 / 5.08 |

원본 URL: https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf ; https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf

표의 DFT SD=0.00은 원표 반올림 결과이지 계측 불확도가 0이라는 뜻이 아니다. 공개 텍스트에서 표 목차와 본문 번호가 어긋나므로 표 제목 및 인쇄 페이지를 우선 사용한다. Figure 2–3의 패턴 그림, §5.2.3 pp.16–17의 설정표 및 §5.3.1의 응답표, 앞쪽 pp.3–4 요약표가 위치이다. Pass 수가 두 coat 각각인지 전체인지는 추가 실행 로그로 확인하기 전 적산 시간을 임의로 확정하지 않는다.

세 분사기의 원본 평균 TE 범위(표에서 직접 최소·최대 계산):

| 도료 | 대형판 평균 TE % 범위 | 소형판 평균 TE % 범위 |
|---|---:|---:|
| P | 83.0–84.9 | 27.9–31.4 |
| B | 56.5–59.9 | 13.7–18.6 |
| C | 73.5–77.2 | 26.6–30.0 |

출처: https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf

W400-LV에서 소형/대형 TE 비는 각각 약 0.363, 0.311, 0.390(표에서 계산). 이 비는 동일 η_ref에서 기하 손실만 바뀌었다는 증거가 아니다. 실제로 팬 폭, 이격, 경로, 속도가 함께 바뀌었다. 따라서 소형 TE와 대형 TE 차이를 그대로 보편적인 overlap 함수로 피팅하거나 독립 계수의 정답으로 선언하지 않는다. 층별 효율과 기하·조건 효과를 분리해야 한다는 실증이다.

도료 배치별 실제 q_m(t), w_s, ρ_l, ρ_d 수치, 시편별 질량 원장 및 위치별 DFT 원시값: **not found**. 본문 §3.2.1은 배치별 온도·점도·고형분·밀도를 측정했다고 설명하고, 원시 Data Notebook은 CTC에 요청할 수 있다고 명시한다. 공개 전문이 곧 원시 Notebook을 포함한다는 뜻이 아니다. §5.4는 실제 정확도·정밀도 수치가 Notebook §5에 있다고 한다. https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf

### 4.3 분사 거리·압력 의존성: 독립 실험과 불일치

Yu-Mei Tan & Michael R. Flynn (2000), Applied Occupational and Environmental Hygiene 15(10), 785–793. 풍동에서 HVLP 건으로 상용 도료 대신 비휘발 진공펌프 오일을 분사했다. 9개 이격 거리, 4개 노즐 압력(2.75,4,5.5,6.5 psig)을 시험. Table I–III에서 보정 전 측정 TE 대 예측 TE의 회귀 기울기 0.83, 절편 0.12, R² 0.98. 95% CI 기울기 0.79–0.87, 절편 0.09–0.15. 보정에는 70% 데이터를 쓰고 30%는 검증에 사용했다. 거리 1 inch 증가당 측정 TE 감소율은 압력별 2.25–3.30%로 논문 표에 표시된다. 원문의 단위 규약을 유지하고 임의의 다른 분사기에 적용하지 않는다. 본문은 짧은 거리에서 과대예측, 큰 거리(12 in 초과)에서 과소예측되는 가능한 원인을 분무 확장, 응집, 2차 분열 등으로 논의한다. 출처: https://doi.org/10.1080/10473220050129428 ; https://stacks.cdc.gov/view/cdc/196245/cdc_196245_DS1.pdf

이 연구는 한 조건에서의 높은 R²가 무편향 또는 범용성을 뜻하지 않는 예다. Table II의 오일용 보정식은 장비·압력·거리 단위에 종속되어 있기에 이번 자동차 삼층 모델의 기본 계수로 채택하지 않는다. 실제 휘발 도료에서 독립 확인 없는 이전은 금지한다.

### 4.4 정전기 벨의 두께 공간 자료 및 레시피 범위

A. Mark 등 (2012), Simulation of Electrostatic Rotary Bell Spray Painting in Automotive Paint Shops, 12th ICLASS, Fraunhofer-Chalmers/Swerea IVF 및 Fraunhofer IPA 시험. Dürr Ecobell 2 내부 하전 방식, clearcoat, 전압 70 kV, 부스 하향풍 0.3 m/s. Table 1의 실측 입력 조합:

| Brush | 성형 공기 slpm | 페인트 유량 mL/min | 회전 rpm |
|---|---:|---:|---:|
| B1 | 310 | 260 | 50000 |
| B2 | 260 | 330 | 40000 |
| B3 | 310 | 400 | 50000 |

출처: https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf (Table 1, 인쇄 p.2). 패널은 1000×150 mm, TCP 200 mm, 이동 200 mm/s; 펜더는 B2 및 300 mm/s, 2×2 cm² 측정 격자. 분사기 조건은 실측 액적 크기/속도와 함께 제공되며 Fig.10,12의 수평/수직 두께 단면 및 Fig.13–15의 복잡 형상 비교가 검증 후보이다. 두께계는 Elcometer 456. 접지된 큰 판과 홀더가 전기장에 미치는 영향, 수직 패널의 중력·하향풍 비대칭, 펜더 가장자리 효과를 본문에서 논의한다. https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf

위 260–400 mL/min 및 40000–50000 rpm 등은 세 조합의 관측 범위이며 모든 조합을 독립적으로 바꿔도 검증된 직육면체 운전 영역이라는 뜻이 아니다. 위 연구의 clearcoat 건조 밀도·비휘발분·질량 기반 TE 및 분사별 σ_x,σ_y 표: **not found**. 기기 교정 이력 및 이 연구의 Elcometer 456 사용 구성에 대한 수치 측정 불확도: **not found**. 명목 제품 사양을 이 실험의 불확도로 대체하지 않는다.

### 4.5 공정별 계수 채택 기준

| 계수 | 증거 및 채택 상태 |
|---|---|
| η_part,P/B/C | ETV 삼층 별 평균/SD 존재. 대형/소형/장비·도료 별로 분리. 생산 공장 교정 전에는 참고값만 |
| w_s,l | ISO 3251/ASTM D2369 독립 측정 절차 존재. ETV 실제 배치별 수치: not found |
| φ_s,l | AP-42 역사적 물 제외 범위 존재. 실제 as-applied 삼층 도료 전체 습부피 기준 범위: not found |
| ρ_l,ρ_d,l | EPA D1475 및 ISO 3233-1 측정 근거 존재. 특정 세 도료의 독립 실측값: not found |
| σ_x,l,σ_y,l 또는 히스토그램 | 분사 조건별 profile 그림 존재(Arıkan & Balkan; Mark 등). 세 층별 독립 실측 커널 파라미터 원표: not found |
| k_e,l, η_v,arrival,l | 공정별 휘발분 시간 기록 및 습건 변환 측정 개념은 존재. 삼층 수치: not found |
| K_l(λ),S_l(λ),α_C(λ) | 공식 광학 측정 및 이론 근거 존재. 실제 자동차 삼층 가시광 독립 계수 범위: not found |

근거 URL: https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf ; https://www.iso.org/standard/73848.html ; https://www.iso.org/standard/77255.html ; https://www.epa.gov/sites/default/files/2020-10/documents/c4s02_2h.pdf ; https://doi.org/10.1016/S0007-8506(07)62124-6 ; https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf ; https://pubmed.ncbi.nlm.nih.gov/11800405/ ; https://www.iso.org/standard/70902.html

## 5. (c 계속) 운영 범위와 모델 실패 경계

운영 envelope는 레시피 및 장비 family에 대한 실측 지지 영역으로 정의한다. 아래 '실패'는 본 축약 모델의 가정을 깨뜨리는 조건이지 해당 장비가 운전하면 위험하다거나 생산 불가라는 뜻이 아니다. 안전·품질 운전 한계는 해당 공장 사양과 독립 검토가 필요하다.

| 상황 | 어떤 근사가 깨지는가 | 대체/판정 규칙 | 근거 |
|---|---|---|---|
| 분사 이격·압력·팬 폭이 교정 밖 | 고정 η, 고정 커널 | 동일 조건 재시험, 범위 밖이면 unsupported | https://stacks.cdc.gov/view/cdc/196245/cdc_196245_DS1.pdf |
| 소형판, 가장자리, 가감속, 트리거 타이밍 변경 | 평균 유량/면적 단순식 및 동일 TE | 경로 적분, 실제 목표 경계, 실측 커널 | https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf ; https://www.mdpi.com/2079-6412/13/8/1434 |
| 정전기 도장의 오목부·모서리·접지 형상·다른 부스 풍속 | 직선 투영 가시성, 대칭 Gaussian | 방향별 측정 지도 또는 전기장/유동/입자 해석 | https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf |
| 용제 증발·액적 분리·경화 반응, 배치 조성 변경 | η_v=η_s 및 h_d=φ_s h_w | 고형/휘발 별도 수지 및 측정된 경화 조건 | https://pubmed.ncbi.nlm.nih.gov/11800405/ ; https://www.iso.org/standard/73848.html |
| 흘러내림(sag), 젖은 층의 레벨링·층간 혼합·박리, 다공질 기판 침투 | 패치별 독립 누적 및 고정 부피 관계 | 물질 이동/층간 상태 모델; sag 임계 µm/점도 범위: not found | https://www.jstage.jst.go.jp/article/jsmecmd/2021.34/0/2021.34_202/_article/-char/en ; https://doi.org/10.1109/TTHZ.2014.2325393 |
| 안료 체적 농도 임계 이상, 실제 소부막의 부피 수축 | ISO 3233-1 그대로 이전 | 실제 경화 밀도 및 독립 시험법 적합성 검토 | https://www.iso.org/standard/77255.html |
| 금속/펄/형광 색, 투명 코팅, 각도에 민감한 광택 | K–M 단일 확산·은폐 비율 | 다각도 반사/투과/광택 계측, 색상 레시피별 보정 | https://www.iso.org/standard/70902.html ; https://store.astm.org/d2805-11r23.html |
| 층간 THz 광학 대비 부족/센서 분해능보다 얇은 층 | 관측 층 분리가 불안정 | 다른 계측법과 단면 교차검증, U 보고 | https://doi.org/10.1109/TTHZ.2014.2325393 |

운영 범위 제안: 실제 테스트의 조건 조합 목록 및 그 사이에서 검증된 보간 영역을 저장한다. 단순 min/max 상자 밖은 물론 그 안의 미시험 조합도 무조건 승인하지 않는다. η와 커널을 같은 두께 관측으로 동시에 맞춰 식별했다고 주장하지 않는다. 이상 상태는 '계수 미확인', '범위 밖', '계측 불충분' 등의 상태로 표시한다. sag, intermix, 용제 포획을 시작하게 하는 전 도료 공통 수치 임계값: **not found**. 특정 coating stack에 대해 새로운 독립 실험 없이는 보증하지 않는다.

## 6. (d) 공개 시험 자료와 원시표·그림의 위치, 불확도

### D1. EPA/CTC 삼종 도료 중량법과 평균 두께 (우선 채택할 부분 검증 자료)

Fisher & Summerson (2004), EPA ETV W400-LV 시험. 원 보고서 §3.2.1–3.2.3, 인쇄 pp.9–11에는 혼합·시료 준비·계량·시험 과정이 있고 Fig.2–3은 대형/소형 패턴이다. pp.3–4 요약표 및 §4–5 pp.12–17에 각 장비의 설정 및 응답 평균/표준편차가 있다. 보고서 목차의 Table 6–7과 본문 표 번호 표기가 일치하지 않는 부분이 있어 제목과 페이지로 식별한다. 정부 확인서 pp.2–3의 표에서 3종 도료 TE 및 DFT를 재확인했다. 구체 수치는 4.2에 제시했다. https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf ; https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf

계측 증거: 중량법 포일/패널 각 3반복의 평균, DFT는 ASTM B499를 이용한 여러 점 측정 평균. 큰 목표 TE는 포일, DFT는 별도 품질판에서 측정한 것이므로 동일 위치/개별 시편의 질량-두께 짝으로 취급하지 않는다. 소형에는 동일 유형 시험판의 두 측정이 있으나 개별 ID 데이터는 공개되지 않았다. raw paired before/after coupon masses 및 원시 DFT 좌표, 기기 개별 교정 불확도: **not found**. Data Notebook은 CTC에 요청 가능한 것으로 보고서에 기재. https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf

### D2. EPA 시험법 개발의 원자료 요약 (단일 도료/분사 기술)

K. C. Kennedy (1988), Development of Proposed Standard Test Method for Spray Painting Transfer Efficiency, Vol. II Verification Program, EPA-600/2-88-026b. 8개 연구소에서 airless, 정전기 air spray, 일반 air spray를 시험. Appendix A Data Sheet 3에는 도포 후 포일+도료 질량, 도포 전 포일 질량, 차이의 기록 양식, Sheet 4에는 분사량·속도·고형분·조건·TE 계산. Appendix E 'Operating Conditions and Raw Data Summary', E-1 이후 연구소별 기록에 실제 운전 조건 및 계산 시트가 있다. 검색한 공개 텍스트에는 손글씨 변환 오류가 심해 포일별 전후 질량 숫자 쌍을 신뢰성 있게 판독하지 못했다: **not found**(판독 가능한 개별 질량 쌍). 빈 양식을 관측치로 취급하지 않는다. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100KKJ3.TXT

명확한 측정 요약은 Table 6-8, 인쇄 p.40, laboratory 4의 6반복 TE이다. 관측 최소–최대 및 평균/SD(%)는 airless 35.5–42.1, 38.1/2.54; 정전기 air spray 67.1–70.6, 69.1/1.17; 일반 air spray 34.2–36.3, 35.3/0.723. Table 6-7 등 다른 시험소도 존재한다. 유량계 교정 허용 기준의 사례는 본문 및 Appendix B QA/QC에 있다(일부 시험에서는 오차 조건을 바꾸었음). 이 시험의 도료·장치별 조건이 다르므로 삼층 검증 데이터로 부르지 않는다. 출처: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100KKJ3.TXT

### D3. 공개 계량 불확도 절차: EPA ETV Generic Verification Protocol

US EPA/CTC (2006), High Transfer Efficiency Spray Equipment Generic Verification Protocol, Revision 0, §7.1.2–7.1.5. 예시에서 공급 도료 중량계 정확도 ±0.01 g, 2회 계량 차이의 최악 오차 ±0.02 g(분사량 약 50 g에서 ±0.04%); 포일 중량계 ±0.001 g, 블랭크 포함 4회 계량 최악 합 ±0.004 g(부착량 약 20 g에서 ±0.02%). §7.1.3의 예시 고형분 분석 오차는 약 2%로 보고한다. 이 값들은 해당 절차의 예시·최악 합산이며 일반적인 95% 확장불확도나 ETV 2004 W400 실험의 실제 기기 인증값이 아니다. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100BRMR.TXT ; https://archive.epa.gov/nrmrl/archive-etv/web/pdf/600etv07016.pdf

EPA 자동차 생산 시험(2008) §18에는 차량/포일의 중량을 0.05 lb 단위로 계량하고 최소 두 대상, 각 질량 증가가 평균의 10% 이내라는 해당 시험 수용 기준이 제시된다. 0.05 lb≈22.7 g(단위 환산). 이 기준을 쿠폰 모델 오차 허용치로 전용하지 않는다. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT

### D4. 단일 clearcoat 실제 두께 지도 및 자동차 다층 단면 비교

Ke Su, Yao-Chun Shen & J. Axel Zeitler (2014), IEEE Transactions on Terahertz Science and Technology 4(4), 432–439. 대학 저장소 원문(공개) https://api.repository.cam.ac.uk/server/api/core/bitstreams/7d430697-369a-494d-a1eb-6dc72045b5cf/content ; DOI https://doi.org/10.1109/TTHZ.2014.2325393

| 위치 | 공개 관측값의 형태 | 무엇을 검증할 수 있는가 |
|---|---|---|
| Fig.4, 인쇄 p.436 | 단일 clearcoat의 profilometer 1D와 THz 1D, THz 2D 두께 지도, 히스토그램; 6×6 mm, THz 0.2 mm step | 두께 측정 교차검증, 공간 집계 방식 |
| Fig.5, p.437 | 금속 기판 4층, 10×10 mm 스캔의 반사 peak intensity 및 B-scan 계면 | 다층 계면 관측성, 반사 지도와 실제 두께 지도의 구분 |
| Fig.6, p.437, Table II p.438 | 금속 기판 전착/프라이머/베이스/클리어 층별 측정 비교 | 층별 평균 건조막의 계측 방법 차이 |
| Fig.7–8 및 Table III p.438 | 탄소섬유 기판 4층 B-scan 및 층별 두께 비교 | 비금속 기판의 다층 관측 및 비교 |

논문은 18 µm 두께 층까지 분해 가능함을 해당 장치/시편에서 시연했다. Fig.6,8 오차막대는 TPI로 측정한 두께의 표준편차로 명시된다. 단면 기반 경계 판독 오차 추정 4.8 µm(2 픽셀)는 이 논문 특정 분석에 대한 값이다. 기기 정확도 전체 또는 95% 확장불확도와 동일하지 않다. 일부 하층의 광학 대비 부족 및 두께 차감 과정이 오차를 만든다. 논문은 고막에서 초점 및 굴절률 가정도 불일치 가능성으로 논의한다. 출처: 같은 대학 저장소 원문 §IV–V, pp.436–439. https://api.repository.cam.ac.uk/server/api/core/bitstreams/7d430697-369a-494d-a1eb-6dc72045b5cf/content

중요: Fig.5의 2D 반사 peak intensity는 개별 층 두께의 2D 지도가 아니다. Fig.4만 단일 클리어의 명확한 2D 두께 지도다. 세 층 각각의 동일 부품 2D raw thickness map 배열 및 시점별 분사 레시피/질량: **not found**. 따라서 THz 측정기 검증 자료이지 자체 분무 모델에 대한 독립 공정 입력-출력 데이터로 충분하지 않다. PDF 페이지 이미지 조회는 캐시 오류였으므로 표 수치를 보이지 않는 셀에서 추정하지 않았다.

### D5. 실제 다층 두께의 독립 비교표

H. Ketelsen, R. Mästle, L. Liebermeister, R. Kohlhaas & B. Globisch (2022), Applied Sciences 12(8), 3744. https://doi.org/10.3390/app12083744 ; https://www.mdpi.com/2076-3417/12/8/3744

Table 2, anisotropic plastic 기판의 3층 도료:

| 층 | THz ellipsometry µm | THz reflectometry µm | 공초점 현미경 µm |
|---|---:|---:|---:|
| Primer | 12.2±0.2 | 13.4±0.1 | not found(표에 없음) |
| Basecoat | 14.2±0.2 | 13.1±0.1 | not found(표에 없음) |
| Clearcoat | 32.2±0.2 | 31.3±0.1 | 32±1.6 |

출처: https://www.mdpi.com/2076-3417/12/8/3744 Table 2. 원문 검색 추출에서 수치를 확인했으나 직접 열기 시 429 오류. ±의 세부 통계 정의/coverage factor를 본문에서 재확인하지 못했으므로 원표 표기 그대로 두며 95% 확장불확도라고 해석하지 않는다. 이 자료는 계측법 비교이지 동일 시편의 패스 전후 질량이나 공급 레시피 및 전체 두께 지도 데이터가 아니다. 원시 지도·분사 입력 이력·불확도 세부 정의: **not found**.

### D6. 자동차 rotary bell clearcoat 공간 두께 및 입력 조건

Mark 등 (2012) ICLASS 논문의 Table 1, Fig.10(수평판), Fig.12(수직판), Fig.13 이후 펜더 비교. https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf

해당 논문의 실측 profile과 해석 결과는 비교용 그림을 제공한다. 그림의 곡선은 원시 센서 배열이 아니다. 좌표별 원시값 CSV, 건조막 질량/고형분, 전 구간 로봇 시계열 및 실험 불확도 수치: **not found**. 그림 디지털화 시 원본 곡선과 시뮬레이션 곡선을 구분하고 픽셀 해상도, 축 변환, 읽기 오차를 별도 기록한다. 동일 도료의 다른 형상·조건으로 검증 후보를 구성할 수 있지만 완전한 삼층 테스트를 대체하지 못한다.

### D7. 가감속에서의 평균 두께 비교

Variable Velocity Coating Thickness Distribution Model for Super-Large Planar Robot Spraying (2023), Coatings 13(8), 1434, https://www.mdpi.com/2079-6412/13/8/1434 . 공개 본문 검색 결과 §5, Fig.15–16, Table 1은 50점 측정 기반 동적 유량과 일정 유량의 평균 두께 50.32, 52.86 µm 및 RMS 1.32, 3.24를 보고한다. RMS가 모델-측정 RMSE인지와는 구분하며 본 연구에서는 공정 두께 균일성의 보조 증거로만 쓴다. 저자 상세 서지 및 원시 50점 값과 실험 기기 불확도: **not found**(이번 열람에서 확보하지 않음). 자동차 3층을 재현하는 시험은 아니다.

### 6.1 공개 자료의 종합 판정

| 요구 증거 | 판정 |
|---|---|
| 도료별 TE 및 DFT 평균/SD | 확보 (D1) |
| 전후 질량 시험 양식·절차와 불확도 예시 | 확보 (D2, D3) |
| 개별 포일/쿠폰 전후 질량 숫자와 해당 위치의 층별 DFT 원시 짝 | not found |
| 단일 clearcoat 실제 2D 지도 | 확보 (D4 Fig.4, 그림) |
| primer/base/clear 각각 동일 부품 위치별 2D raw array | not found |
| 세 층의 평균 두께 비교 및 측정법 | 확보 (D4, D5) |
| 동일한 세 층의 실제 노즐 시간 이력, 조성, 질량, 습막/건막, 광학, 계측 U의 연결 | not found |

위 자료들의 URL 및 위치는 D1–D7에 기재했다. '공개'는 본문을 볼 수 있다는 의미이며 원시 배열을 재배포할 라이선스까지 확인했다는 의미는 아니다. 수치 표의 출처를 유지하고 그래프 디지털화 데이터는 별도 파생 데이터로 구분한다.

## 7. (e) 독립 보정·held-out 검증 설계

### 7.1 보정 순서와 데이터 분리

본 연구의 사전등록 제안:

1. 재료 시험: 각 l의 as-applied ρ_l,w_s 및 지정 경화 ρ_d,φ_s를 별도 시료로 얻는다. 용제 증발 실험의 m(t), h_w(t), 온도/습도/풍속을 측정하여 k_e 또는 건조 모듈을 보정한다.
2. 넓은 판에서 충분히 긴 단일 패스의 시간별 유량, 전후 질량, 횡단 건조 두께를 측정한다. 절대 TE와 정규화 커널 모양을 분리한다.
3. 둘 이상의 평행 스트로크, 가장자리, 다른 속도·이격 조건을 포함하여 교정군에서만 커널 보간/잔차 모델을 고정한다.
4. 광학 차트는 독립적으로 여러 두께의 P/B 대비를 측정한다. 클리어의 투과/광택은 별도. 계측 불확도 및 실제 사용 목적에 맞춘 허용오차를 검증 데이터 공개 전에 서명·해시로 고정한다.
5. 검증은 같은 패널의 일부 점을 무작위로 나누지 않고 부품 전체/배치 전체 또는 경로·레시피 조합 단위로 분리한다. 보정 데이터를 읽은 모델 작성자가 holdout 응답을 보지 않도록 별도 담당자가 관리한다. 실패 후 파라미터를 변경하면 새 검증군을 사용한다.

근거: EPA ASTM 기반 TE 절차 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT ; 독립 단일 스트로크의 필요성 https://doi.org/10.1002/1097-4563(200009)17:9%3C479::AID-ROB3%3E3.0.CO;2-L ; Tan & Flynn (2000)의 70/30 보정·검증 분리 사례 https://stacks.cdc.gov/view/cdc/196245/cdc_196245_DS1.pdf . 위 1–5는 이번 엔진을 위한 검증 설계이며 이 출처들이 해당 분리 규약을 모두 강제하는 것은 아니다.

### 7.2 공개 자료 기반 holdout 후보 H1 — rotary bell 수직판 (공간 모델의 부분 검증)

Mark 등(2012)의 B2 수평판 Fig.10을 교정군으로, B2 수직판 Fig.12를 미공개 검증군으로 보관하는 재실행 프로토콜을 제안한다. 실제 논문 공개 데이터를 이번 조사에서 이미 읽었으므로 이 보고서 자체가 새로 블라인드 시험을 실행했다고 표현하지 않는다. 별도 담당자가 향후 구현자에게 검증 응답을 가리고 계산한다.

| 항목 | 명세 |
|---|---|
| 소재 | clearcoat, Ecobell 2 내부 하전; 동일 도료·장비 |
| 고정 입력 | 330 mL/min, 260 slpm, 40000 rpm, 70 kV, 0.3 m/s down draft |
| 경로 입력 | 수직 1000×150 mm 판, TCP 이격 200 mm, 로봇 속도 200 mm/s, 실제 분사 on/off와 경로 방향·위치 동기화 |
| 필요한 추가 입력 | 정확한 시작/끝 위치·트리거 시각, 경화 기준, w_s·ρ_d 및 유량 또는 면적당 질량, 접지/좌표계; 공개 원시 시계열: not found |
| 모델 | 수평 단일패스에서 얻은 절대 또는 정규화 커널을 동결; 수직 방향 보정은 검증 응답과 독립인 자료/모델에서만 설정 |
| 예측 관측값 | Fig.12에 대응되는 좌표 y의 건조막 두께 h_d(y) µm, 횡단 적분, 좌우 비대칭 지표 |
| 측정 | Elcometer 456 profile의 실측 곡선, 디지털화 오차 포함; 실험 기기 U: not found |
| 판정 | 7.4의 사전 허용치·불확도 가드밴드. 절대 스케일 입력 부족 시 정규화 profile만 부분 검증 가능 |

출처: https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf Table 1, §Experimental Setup, §Plate Simulations, Figs.10,12. σ 및 η를 검증 곡선으로 역추정하지 않는다. 특히 수직판은 중력/하향풍 비대칭이 있어 고정 대칭 Gaussian이 실패하는지를 보여주는 시험이다. 물리 범위 밖이라면 '지원되지 않음' 판정 자체가 의미 있는 결과이며 정확도 합격으로 세지 않는다.

정규화 프로파일만 가능하면 p_i=h_i/Σ(h_i Δy_i) [m⁻¹ 또는 mm⁻¹, y 단위와 일치]를 써서 형상만 비교한다. 이 비교가 절대 건조 두께나 TE 검증을 대체하지 않는다.

### 7.3 신규 삼층 holdout H2 — 재현 가능한 실험 계획 및 합성 예시

아래 값들은 문헌의 운전 범위나 실제 공장 레시피가 아니다. 본 보고서가 선택한 **합성 코드 회귀시험 및 향후 실측 계획 예시**다. 실제 시험은 제조사 도료/장비의 안전·품질 범위 및 실측 계수로 대체한다. 실측 대상은 열이력과 초기 표면을 공유하는 하나의 0.10 m² 목표 부품 또는 대응 시험판 세트. 별도 large-panel 교정과 검증용 시편을 독립 배치한다.

시간·입력 설계(정확한 초 및 SI 질량 기록): P는 [0,10) 및 [12,22) s에 q_m=1 g/s; [22,32) s flash; B는 [32,39.5) 및 [41.5,49) s에 1 g/s; [49,59) s flash; C는 [59,65) 및 [67,73) s에 1 g/s; [73,83) s flash 후 지정 경화. 기타 시간에는 분사 OFF. 각 패스는 동일한 고정 로봇 경로 파일 및 trigger history를 기록한다. 가상의 평균 모델 검증은 경로 자체를 필요로 하지 않지만 실제 지도 검증에는 다음 조건을 추가한다: 판의 폭/높이, 각 패스의 시작·끝 좌표, 선간 피치와 팬 폭의 정의, 분사 방향, 속도 프로파일, 목표 밖 lead/lag, 공기 압력/유량, 이격·부스 유속 및 경화 온도 시계열을 검증 시작 전에 freeze한다. 공개된 동일 삼층 실제 입력 이력: **not found**. 본 합성 조건으로 실제 분사기를 운영하라는 지시가 아니다.

합성 회귀 입력 및 평균 모델 예상값:

| 층 | 습도료 총 분출 g | w_s | η_part,s | ρ_d kg/m³ | 예측 부착 고형분 g | 예측 이탈 고형분 g | 평균 DFT µm |
|---|---:|---:|---:|---:|---:|---:|---:|
| P | 20 | 0.50 | 0.60 | 1500 | 6.00 | 4.00 | 40.00 |
| B | 15 | 0.40 | 0.50 | 1200 | 3.00 | 3.00 | 25.00 |
| C | 12 | 0.60 | 0.70 | 1100 | 5.04 | 2.16 | 45.82 |
| 합계 | 47 | — | — | — | 14.04 | 9.16 | 110.82 |

모든 수치는 2.1의 식으로 계산한 예시이며 문헌 실측값이 아니다. 분출 고형분 합계 23.20 g, 전체 목표 TE=14.04/23.20≈60.52%로, 층별 TE 단순 평균이 아니다. 고형분 장부 residual은 0. 습도막 및 플래시오프 예측은 추가 독립 계수 없이는 수치화하지 않는다. 이 예시를 소프트웨어의 합성 regression fixture로 쓰되 실측 검증에 통과했다는 기록에는 사용하지 않는다.

실제 H2에서 검증 응답은 각 패스 후 분출량, 각 층 플래시 시작/종료 시각의 WFT [µm], 질량 변화 [g], 경화 후 층별 DFT [µm] 및 총합, 공간 map, 흑백 대비비 [무차원], clearcoat 독립 광학 품질(광택 등)을 측정한다. 동일 실제 부품에 비파괴 센서를 쓰거나, 교란을 줄이기 위해 같은 경로·동일 초기 상태의 별도 witness 쿠폰을 단계별로 중단시키고, 반복부품 ID를 보존한다. 하층 질량 변화의 blank 또는 단계별 대조군을 둔다. 품질 측정의 원리 근거: https://www.iso.org/standard/71583.html ; https://store.astm.org/d5066-91r23.html ; https://doi.org/10.1109/TTHZ.2014.2325393 ; https://www.iso.org/standard/70902.html . 이 H2는 실제 실험 미실행이다.

### 7.4 오차 정의와 허용치 사전 선택

측정 점 i의 좌표와 시각, 층, 반복 부품을 일치시키고 예측 ŷ_i, 측정 y_i, e_i=ŷ_i−y_i. 도막 두께 오차는 µm, 질량은 g, TE 차이는 percentage point, CR 차이는 무차원 또는 %p로 구분한다.

$$Bias={1\over N}\sum_i e_i,\quad MAE={1\over N}\sum_i|e_i|,\quad RMSE=\sqrt{{1\over N}\sum_i e_i^2}.$$

면적 가중 격자라면 RMSE_A=√(Σ A_i e_i²/Σ A_i), bias_A=Σ A_i e_i/Σ A_i. N은 유효한 사전 정의 관측점 수, 결측은 미리 선언한 규칙으로 보고한다. 평균 두께 및 CV=SD(h)/mean(h), 단 mean>0일 때, 경계와 내부 구간을 별도로 집계한다. 상대오차는 기준값이 0 근처이면 사용하지 않는다. 질량수지 오차와 물리 검증 오차는 별도 지표이다.

단일 패치의 DFT가 y_after−y_before인 경우 불확도:

$$u^2(h_l)=u^2(h_{\rm after})+u^2(h_{\rm before})-2\,{\rm Cov}(h_{\rm after},h_{\rm before}).$$

η = M_dep/(M_out w_s)의 경우, 독립이고 양수이며 선형 근사가 적절하면

$$\left({u(\eta)\over\eta}\right)^2 \simeq \left({u(M_{\rm dep})\over M_{\rm dep}}\right)^2+\left({u(M_{\rm out})\over M_{\rm out}}\right)^2+\left({u(w_s)\over w_s}\right)^2.$$

일반적 합성 불확도는 u_c²=JΣJᵀ, J는 측정 모형의 감도 벡터, Σ는 입력 공분산 행렬. 독립 가정이 실패하면 공분산을 포함한다. 기기 교정, 분해능, 반복성, 표면 거칠기, 위치 정합, 건조 시각, 그림 디지털화 등의 항을 분리. 확장불확도 U=k u_c, k와 적용 범위를 명시한다. NIST TN 1297 §§5–6 (Taylor & Kuyatt, 1994), https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty

허용치 선택 방법(본 연구 제안):
- 실제 목적(도료 소비량 추정, 두께 균일성 제어, 품질 판정)의 손실 함수를 먼저 결정한다. 제품 규격 허용 반폭 T_spec과 모델 오차 예산 T_model을 별도 설정한다. 예를 들어 제품 허용 반폭이 10 µm이고 설계자가 그 절반만 모델에 할당하면 T_model=5 µm. 이는 합성 예시이며 산업 표준값이 아니다. 세 층에 공통 숫자를 강제하지 않는다.
- 질량 예산은 허용 소비량 오차/비용 영향에서 g 단위로, TE는 허용 과분사/폐기물 변화에서 %p로, CR은 실제 색상 승인 기준과 불확도에서 정한다.
- 측정의 확장불확도 U_meas와 동결된 모델 입력 불확도 U_pred를 공통 단위로 합성(독립·동일 k의 예에서는 U_e≈√(U_meas²+U_pred²))한다. 가드밴드 제안: |e|+U_e≤T_model이면 해당 관측의 합격, |e|−U_e>T_model이면 불합격, 그 사이 불확정. 측정 능력 자체가 부족하면 허용치를 사후 확대하지 않고 시험을 불충분으로 표시한다. NIST 근거는 불확도 합성/확장 정의이며 가드밴드 정책은 이번 제안이다.
- 공간 RMSE_A 및 bias의 허용값, 최대/하위·상위 분위수 두께, 최소 품질 면적, 총 질량 및 층별 두께의 조건을 사전 동결한다. 지도의 점은 공간 상관이 있으므로 독립 시편 단위로 반복 및 불확도를 산정한다. 한 층의 과대와 다른 층의 과소가 총합에서 상쇄되더라도 각 층 합격을 요구한다.
- 실제 제품 규격 T_spec, 실제 시험의 u_c 및 사전 승인된 허용값: **not found**. 이 보고서는 수치를 대신 결정하지 않고 선택 규칙 및 합성 예시만 제공한다. 검증 실행 결과·합격 여부: **not found**(실험 미실시).

### 7.5 구현 수치 검증과 독립 물리 검증의 구분

코드 검증: 분사 OFF, η=0/1, w_s=0/1, 0 면적 오류, 여러 부품 동시 분사, 경로가 목표 밖, 일정 속도 해석해, Δt 분할 수렴, 플래시 정확 업데이트, 상태 저장/복원 뒤 동일 질량·두께·광학 결과를 검사한다. 그 다음 외부 공개 자료 부분 시험, 마지막에 H2의 실제 계측과 독립 검증. 공식의 단위·질량 보존을 만족하는 것은 필요조건이지 물리 정확도의 충분조건이 아니다.

권고 저장 필드: recipe_id, material_batch, layer_id, surface_patch_area_m2, gun_pose_time_series, paint_on, q_mass_kg_s, rho_liquid, w_s, rho_dry, volume_solids_basis, eta_definition, eta_value, kernel_revision, solvent_state, flash_history, cure_history, calibration_source_url, validity_domain, measurement_id, uncertainty, validation_id 및 결과 상태. 예측 전·후 이력과 모델 revision을 고정해 재실행한다. 이는 공통 엔진 설계 선택이다.

## 8. 참고문헌 및 검색 범위 요약

표준·기관: ASTM D5066-91(2023), D5286-25, D2805-11(2023), ISO 2808:2019, ISO 3251:2019, ISO 3233-1:2019, ISO 6504-1:2019, ISO 6504-3:2019; EPA AP-42, EPA-453/R-08-002, EPA-600/2-88-026b, EPA/CTC ETV 보고서 및 절차; NIST TN1297. 주요 URL은 아래 최종 매핑 표에 모두 적었다. ASTM D5009-02(2023)도 실험실 전사효율 비교 표준으로 공식 목록에 존재함을 확인했다. 전문 검토는 not found. https://store.astm.org/products-services/standards-and-publications/standards/paint-standards-and-related-coating-standards.html

핵심 연구 서지:
- M. A. S. Arıkan & T. Balkan (2000), Process modeling, simulation, and paint thickness measurement for robotic spray painting, Journal of Robotic Systems 17(9), 479–494. https://onlinelibrary.wiley.com/doi/pdf/10.1002/1097-4563%28200009%2917%3A9%3C479%3A%3AAID-ROB3%3E3.0.CO%3B2-L ; (2001) CIRP Annals 50(1), 291–294, https://doi.org/10.1016/S0007-8506(07)62124-6 ; 대학 레코드 https://open.metu.edu.tr/handle/11511/38335
- Y.-M. Tan & M. R. Flynn (2000), Experimental Evaluation of a Mathematical Model for Predicting Transfer Efficiency of a High Volume–Low Pressure Air Spray Gun, Applied Occupational and Environmental Hygiene 15(10), 785–793. https://doi.org/10.1080/10473220050129428 ; https://stacks.cdc.gov/view/cdc/196245/cdc_196245_DS1.pdf
- A. Mark, B. Andersson, S. Tafuri, K. Engström, H. Söröd, F. Edelvik & J. S. Carlson (2012), Simulation of Electrostatic Rotary Bell Spray Painting in Automotive Paint Shops, 12th ICLASS, Heidelberg. https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf
- P. Kubelka (1948), New Contributions to the Optics of Intensely Light-Scattering Materials. Part I, Journal of the Optical Society of America 38, 448–457. https://doi.org/10.1364/JOSA.38.000448
- K. Su, Y.-C. Shen & J. A. Zeitler (2014), Terahertz Sensor for Non-Contact Thickness and Quality Measurement of Automobile Paints of Varying Complexity, IEEE Transactions on Terahertz Science and Technology 4(4), 432–439. https://doi.org/10.1109/TTHZ.2014.2325393 ; https://api.repository.cam.ac.uk/server/api/core/bitstreams/7d430697-369a-494d-a1eb-6dc72045b5cf/content
- H. Ketelsen, R. Mästle, L. Liebermeister, R. Kohlhaas & B. Globisch (2022), THz Time-Domain Ellipsometer for Material Characterization and Paint Quality Control with More Than 5 THz Bandwidth, Applied Sciences 12(8), 3744. https://doi.org/10.3390/app12083744
- R. Fisher & L. Summerson (2004), Environmental Technology Verification Report: Anest Iwata Corporation W400-LV Spray Gun, CTC/NDCEE for EPA. https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf ; https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf
- K. C. Kennedy (1988), Development of Proposed Standard Test Method for Spray Painting Transfer Efficiency, Vol. II: Verification Program, EPA-600/2-88-026b. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100KKJ3.TXT
- S. Poozesh, N. Akafuah & K. Saito (2018, online 2017), Effects of automotive paint spray technology on the paint transfer efficiency – a review, Proceedings of the Institution of Mechanical Engineers, Part D: Journal of Automobile Engineering 232(2). https://doi.org/10.1177/0954407017695159

검색 축: spray painting transfer efficiency weighed coupons/foil data, coating thickness robot pass overlap, automotive primer/base/clear coating film maps and uncertainty, EPA ETV automotive refinishing, electrostatic rotary bell, Kubelka–Munk hiding power, ISO/ASTM standards, NIST measurement uncertainty. 일부 원문 직접 접근은 403/429 또는 캐시 오류였으며 그런 경우 검색 결과에서 보이는 저자·범위·표에만 의존하거나 not found로 처리했다. 통합 세 층 원시 데이터는 확인되지 않았다. 증거 공백을 보편 상수로 메우지 않는다.

## 9. 최종 권고–출처 매핑

아래 '채택'은 구현 구조 채택을 뜻한다. 실제 정확도 승인은 7절 검증 이후 별도로 판단한다.

| ID | 권고/판정 | 근거 URL (전부 실제 주소) |
|---|---|---|
| R1 | 비휘발분 질량수지 및 부품별 TE 분모 채택 | https://store.astm.org/d5066-91r23.html ; https://store.astm.org/standards/d5286 ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT |
| R2 | as-applied 유량·밀도·질량 고형분 배치별 계측 | https://www.iso.org/standard/73848.html ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100KKJ3.TXT |
| R3 | 습/건 부피 및 경화 밀도 분리, 물 제외 역사 수치 이전 금지 | https://www.iso.org/standard/77255.html ; https://www.iso.org/standard/71583.html ; https://www.epa.gov/sites/default/files/2020-10/documents/c4s02_2h.pdf |
| R4 | 목표 경계와 패스의 커널 누적, η의 이중 계상 금지 | https://doi.org/10.1016/S0007-8506(07)62124-6 ; https://onlinelibrary.wiley.com/doi/pdf/10.1002/1097-4563%28200009%2917%3A9%3C479%3A%3AAID-ROB3%3E3.0.CO%3B2-L ; https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf |
| R5 | 도장 경로 및 분사 조건별 커널 교정, 정전기 형상 예외 처리 | https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf ; https://stacks.cdc.gov/view/cdc/196245/cdc_196245_DS1.pdf |
| R6 | 플래시오프 휘발분 상태 별도, k_e 미확보 시 정량 예측 금지 | https://pubmed.ncbi.nlm.nih.gov/11800405/ ; https://www.iso.org/standard/73848.html ; https://opg.optica.org/ao/abstract.cfm?uri=ao-44-32-6849 |
| R7 | 불투명 P/B의 조건부 K–M 및 흑백 대비비, 금속/형광 제외 | https://doi.org/10.1364/JOSA.38.000448 ; https://www.iso.org/standard/70902.html ; https://store.astm.org/d2805-11r23.html ; https://www.theiteh.com/catalog/standards/cen/9f5cfdad-62ab-4add-8efa-68c22173a787/en-iso-6504-1-2019 |
| R8 | 클리어는 은폐율과 별도 관리, 가시광 광학 계수 not found | https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf ; https://doi.org/10.1109/TTHZ.2014.2325393 ; https://www.iso.org/standard/70902.html |
| R9 | 공개 삼종 도료 TE/DFT는 조건부 참고, 개별 질량 및 지도 not found | https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vs_anest_w400.pdf ; https://anestiwata.com/wp-content/uploads/2012/01/W400LV_ETV_Statement.pdf ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100KKJ3.TXT |
| R10 | 지도/다층 계측 검증과 도포 공정 검증 구분 | https://api.repository.cam.ac.uk/server/api/core/bitstreams/7d430697-369a-494d-a1eb-6dc72045b5cf/content ; https://doi.org/10.3390/app12083744 ; https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf |
| R11 | 질량 계측의 blank·정밀도·불확도 기록, SD와 U 구분 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100BRMR.TXT ; https://archive.epa.gov/nrmrl/archive-etv/web/pdf/600etv07016.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| R12 | 독립 held-out 조건 및 사전 오차 계약을 요구, 현 단계 실측 통합 합격 미확인 | https://stacks.cdc.gov/view/cdc/196245/cdc_196245_DS1.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.ilasseurope.org/ICLASS/iclass2012_Heidelberg/Contributions/Paper-pdfs/Contribution1385_b.pdf ; https://www.iso.org/standard/71583.html |
