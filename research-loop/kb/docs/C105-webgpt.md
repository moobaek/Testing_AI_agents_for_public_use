---
id: C105-webgpt
question_id: C105
domain: environment-energy
source: webgpt
title: 공장 맵의 공조 에너지와 청정도 절충
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 공조·오염·원가·수율 패널의 공동 평가
---
# C105 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C105 연구 보고서 — 클린룸 풍량 설정 변경에 따른 팬 전력·에너지 추정

조사일: 2026-11-28  
대상: 제조 시뮬레이터의 공정 환경, FFU(팬 필터 유닛), 재순환 공조, 외기 처리 및 공용 유틸리티의 연결 모델  
연구 질문: 동일한 청정 성능을 유지하면서 풍량 설정값을 바꿀 때 팬 전력 및 누적 에너지를 어떤 물리량·실측 자료·검증 절차로 추정할 수 있는가?

## 0. 결론과 채택 판정

**권고: 풍량 설정 → 실제 풍량 및 팬 운전점 → 압력손실·필터 부하·전기효율 → 전력 → 에너지의 모델과, 입경별 실내 입자수 수지 → 청정도 제약의 모델을 결합한다.** 정격 풍량 대비 비율의 세제곱은 제한된 조건에서 사용할 수 있는 비교 기준이지 범용 정답이 아니다. 팬의 상사 법칙은 AMCA 201-23의 동일 대응 운전점 조건에 근거하며, FFU 실측 기반 다변수 전력 모델은 Xu와 Wang(2007)의 실험으로 뒷받침된다. 입자 농도 수지는 Whyte 등(2016) 및 ISO 14644-16의 접근에 근거한다.  
근거: https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; https://eprints.gla.ac.uk/121682/ ; https://www.iso.org/standard/66331.html

**가장 유용한 공개 반례:** Loomans 등(2020)의 21.6 m³ 비일방향류 실험실에서 4 h⁻¹이라는 동일 저감 환기량에 대해 방과 인접 공간의 차압 0 Pa 및 7.5 Pa 조건의 팬 전력은 각각 101 W와 231 W였다. 풍량 하나만 입력받는 모델은 이 두 운전점을 동시에 예측할 수 없다. 방 차압 7.5 Pa는 HEPA 필터 차압이 아니므로 이 값으로 필터 저항 또는 팬 효율을 역산해서는 안 된다.  
근거: M.G.L.C. Loomans, T.B.J. Ludlage, H. van den Oever, P.C.A. Molenaar, H.S.M. Kort, P.H.J. Joosten (2020), *Building and Environment*, 176, 106861, Tables 1, 3, 6. https://doi.org/10.1016/j.buildenv.2020.106861 ; 공개 원문 https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf

| 판정 대상 | 결론 | 근거 수준 |
|---|---|---|
| 팬 운전점·풍량·차압·전력 모델 | 채택 | 확립된 물리 및 실제 장비 시험: https://www.amca.org/assets/resources/public/pdf/Publications/amca-210-25-downloadable.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf |
| 필터 부하 상태를 포함하는 저항 모델 | 조건부 채택 | 실험적 방향성 확인, 대상 HEPA/ULPA의 수치 보정 필요: https://ntrs.nasa.gov/citations/20210011198 ; https://doi.org/10.1016/j.seppur.2021.120209 |
| 입경별 농도 수지와 회복시간 | 조건부 채택 | 비일방향류에 대한 이론·실험; 국소 효과 별도: https://eprints.gla.ac.uk/121682/ ; https://eprints.gla.ac.uk/100819/ |
| DCF(demand-controlled filtration, 수요 기반 여과 제어) | 조건부 채택 | 특정 현장에서 절감 실증; 다른 방·제품에 무조건 전이 불가: https://escholarship.org/uc/item/4gv533dh ; https://doi.org/10.1016/j.buildenv.2020.106861 |
| 팬 전력·필터 자체 차압·입경별 방 농도의 동기화된 공개 원시 데이터 | not found | 공개 원문에서 부분 데이터는 확인되나 통합 검증에 필요한 원시 파일을 확인하지 못함 |
| 독립 실측으로 검증된 범용 C105 계수 집합 | not found | 방·팬·필터·제어기별 특성 식별 필요 |

이 보고서의 채택은 **모델 구조 채택**이다. 현장 설비에 대한 정량 정확도 승인이나 청정도 보증으로 해석하지 않는다.

## 1. 범위, 가정, 문헌 탐색 및 근거 등급

### 1.1 가정과 제외 범위

- 사용자의 제조 시뮬레이터는 공정이 국소 공기 조건을 요구하고, 여러 공정이 공조 유틸리티를 공유한다고 가정한다. 대상은 전기 구동 팬과 입자 여과이며, 실제 시설·팬 형식·청정등급·필터 수명 자료는 제공되지 않았다.
- 기본 축약 모델은 공기 밀도가 일정한 저속 흐름, 고정된 방 체적, 계측 가능한 실제 풍량, 비일방향류의 대표 구역 또는 별도로 검증한 복수 구역을 가정한다. 일방향류(UDAF), 미니환경, 국소 배기에는 동일한 완전혼합 가정을 자동 적용하지 않는다. 관련 구분의 근거: https://www.iso.org/standard/14644-3 ; https://eprints.gla.ac.uk/121682/
- 팬 전력(전기 W)을 주요 목적량으로 삼는다. 냉동기, 재열, 가습, 펌프, 공정 장비, 배기처리 장치 전력은 별도 장부에 남긴다. 공장 총 에너지 절감률과 팬 절감률을 혼용하지 않는다. 시스템별 지표의 근거: Paul Mathew, Dale Sartor, Bill Tschudi (2009), LBNL-3392E, https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf
- 입자 농도는 개수 기반이다. 공기 중 입자수는 표면 침착, 웨이퍼 결함, 제품 수율, 미생물 또는 AMC(airborne molecular contamination)의 직접 대용량이 아니다. 별도의 제품별 관계식과 검증은 not found. ISO의 분류 대상 범위: https://www.iso.org/standard/14644-1

### 1.2 조사 방법과 근거 표기

일반 웹 검색으로 LBNL·DOE 계열 보고서, ISO·AMCA·IEST 공식 표준 페이지, Eindhoven TU/e와 Glasgow 대학 기관 저장소, NASA NTRS, 학술지 출판사, 공개 데이터 저장소 후보를 탐색했다. 검색 조합은 cleanroom fan energy airflow filter pressure drop, demand controlled filtration particle size, FFU laboratory power map, HEPA dust loading pressure drop, cleanroom particle counts dataset, 4TU/Zenodo/Mendeley 등의 조합이다.

확인 수준은 다음과 같다.

| 구분 | 의미 |
|---|---|
| 확립 | 물리적 보존식, 시험 정의, 표준의 적용 범위 |
| 실측(조건부) | 논문 또는 기관 보고서가 실제 장비·현장에서 관측한 값. 적용 대상과 실험 조건 제한 |
| 일반 관행/권고 | 설계·모니터링·제어 방식으로 표준이나 실무 문헌이 제시한 것. 모든 시설에서 동일한 수치라는 뜻은 아님 |
| 잠재 절감/논쟁·미확정 | 모델 예측, 특정 사례의 해석, 다른 시설로의 전이, 품질 영향 등 추가 검증 필요 |
| 본 보고서 제안 | 시뮬레이터용 방정식, 자료 형식 및 판정 계약. 문헌의 직접 실측값이 아님 |
| not found | 본 조사에서 해당 자료 또는 검증 근거를 찾지 못함. 부존재의 증명은 아님 |

공개 PDF와 표의 추출 텍스트를 열어 본문을 확인했으며 일부 PDF는 웹 페이지 이미지 확인도 했다. 일부 페이지는 이미지 조회가 캐시 오류로 실패하여 원문 텍스트·표를 사용했다. Ma 등의 Elsevier 논문은 원문 열기에서 접근 오류가 나서 출판사 제공 초록과 서지에 한해 사용하였다. ISO·IEST 정식 표준의 전문은 별도 구매·이용권이 필요한 경우가 있으므로 확인된 공식 범위와 공개 미리보기만 인용하며, 접근하지 못한 규정 세부는 not found로 처리한다.  
관련 원문: https://eta-publications.lbl.gov/sites/default/files/lbnl-38869.pdf ; https://escholarship.org/content/qt4gv533dh/qt4gv533dh.pdf ; https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf ; https://www.iso.org/standard/66331.html ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036 ; https://www.sciencedirect.com/science/article/abs/pii/S0360132321002481

## 2. (a) 조작적 정의, 관측 단위, 의사결정 시점 정보

### 2.1 의사결정량과 결과량

설정 변경의 단위는 **청정 구역 또는 공유 팬 제어 그룹 × 결정 시점 × 운전 모드 × 동일 외생 조건의 비교 구간**으로 정의한다(본 보고서 제안).

| 물리량/데이터 | 단위 | 정의 및 관측 |
|---|---|---|
| Q_set | m³/s | 공급 또는 재순환 풍량 명령. 어느 경계의 명령인지 명시 |
| Q | m³/s | 실제 공급/재순환 풍량. 풍량계 또는 유효 단면 풍속 적분 |
| Q_oa, Q_ex, Q_r | m³/s | 외기 공급, 배기, 재순환 풍량. 중복 합산 금지 |
| n | rpm | 실제 팬 회전수. VFD 명령 비율과 동일하다고 가정하지 않음 |
| y | 1 | 제어기 명령 비율(0~1). 실제 회전수·풍량과 구별 |
| V_z | m³ | 구역의 실제 관리 대상 공기 체적. 공급·리턴 플리넘을 포함할지 고정 |
| ACH | h⁻¹ | 3600 Q/V_z. Q가 총 공급인지 재순환인지 반드시 표시 |
| v_face | m/s | FFU 출구 유효 면적 평균 풍속. Q/A_face; 국소 공정 보호 풍속과 구별 |
| Δp_f | Pa | 필터 매체/필터 팩 전후 탭 차압, 동일 Q에서 비교 |
| Δp_fan | Pa | 팬 전후 총압 상승(또는 일관된 정압 기준으로 계측) |
| Δp_ext | Pa | FFU 전체가 외부 시스템 저항에 대해 제공하는 가용 정압 |
| Δp_room | Pa | 청정 구역과 인접 구역의 차압(양압 방향을 정의) |
| P_el | W | 팬·모터·구동기 및 명시된 보조기기의 실제 유효 전력 |
| E_fan | kWh | 전력의 시간 적분 |
| C_z,b | 개/m³ | 구역·측정 위치별 입경 구간 b의 공기 중 개수 농도 |
| G_z,b | 개/s | 사람·장비·운송·공정 등이 방출하는 입경별 개수율 |
| x_occ, x_proc | 1/상태코드 | 재실, 작업/대기/정지/재가동 상태; 무재실과 무공정은 별개 |
| L_f | kg 또는 kg/m² | 필터 포집 부하량, 혹은 정규화 차압으로 추정하는 상태 |

시험·관측 정의 근거: IEST-RP-CC036.1은 FFU 풍량, 전기량, 가용 외부 정압, 풍속 균일도 등을 시험 대상으로 한다. ISO 14644-1은 입경별 농도 분류, ISO 14644-3은 유동 형식과 운전 상태에 따른 시험, LBNL 지침은 RCU/MAU/배기 팬의 개별 지표를 다룬다. https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036 ; https://www.iso.org/standard/14644-1 ; https://www.iso.org/standard/14644-3 ; https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf

중요한 세 종류의 압력 경계:

1. **필터 전후 차압**은 오염 부하와 필터 자체의 유동 저항에 관련된다.
2. **팬 압력 상승**은 실제 팬이 전달하는 공기 기계 에너지 계산의 압력 항이다.
3. **방 차압**은 인접 공간으로부터의 오염 유입과 압력 계층을 나타내는 환경 제약이다.

FFU 외부 가용 정압은 내부 필터 손실을 이미 포함한 유닛 성능과 구별한다. 이 세 압력 또는 외부 정압을 동일 필드로 저장하면 에너지 계산이나 오염 유입 계산이 잘못된다. 근거: https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf ; https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf

### 2.2 결정 시점에 사용 가능한 정보

본 보고서의 제안 관측 레코드는 다음과 같다. 미래 정보 누설을 금지한다.

| 의사결정 직전 사용 가능 | 사후 평가에서만 사용 |
|---|---|
| 마지막으로 확정된 입경별 방 농도와 측정 시각·샘플 체적·검교정 상태 | 설정 변경 뒤 측정된 입자수, 향후 오염 피크 |
| 현재 실제 풍량, RPM, 팬 전력, 필터 차압, 방 차압, 댐퍼 상태 | 실제 변경 뒤 운전점, 적산 전력 |
| 현재 및 계획된 공정·재실 일정, 알려진 공정 발생률 추정치, 현재 외기/인접 공간 농도 | 실제 미래 공정 이벤트·사람 이동·외부 입자 발생 |
| 승인된 장비 성능 곡선, 현재 필터 상태 및 추정 불확실성, 전회 제어값 | 보류 시험에서 얻는 계수·측정 오차·제품 결과 |

Faulkner, DiBartolomeo, Wang(2007), LBNL-63420의 산업 현장 시험에서는 입자 계측 신호 30초 간격, 기록 60초 간격으로 운용하고, 재실 제어의 경우 무재실 30분 후 설정을 낮췄다. 이는 가능한 구현 사례이지 범용 최적 샘플링 주기는 아니다.  
원문: https://escholarship.org/content/qt4gv533dh/qt4gv533dh.pdf

### 2.3 국소 공정과 시설 유틸리티 경계

본 보고서 제안: 공정은 (1) 입경별 최대 허용 농도, (2) 작업면 최소 풍속, (3) 공정 배기량, (4) 열·습기 발생, (5) 장비 상태별 입자 발생률을 요구량으로 발행한다. 구역 공조는 실제 풍량·필터링·공기 온습도·방 차압을 서비스로 전달한다.

팬은 다음과 같이 장부를 분리한다.

$$P_{\mathrm{facility,fan}}(t)=\sum_{j\in\mathcal F_{\mathrm{unique}}}P_j(t)$$

여기서 집합 F_unique는 계측 경계를 공유하지 않는 실제 팬 또는 팬 그룹이다. 공정별 전력을 별도로 배분하더라도 그 값은 시설 팬 전력에 추가하지 않는다. 공유 팬에서 특정 공정의 비용은 본 보고서 제안으로 기준 상태와 변경 상태를 동일 외생 입력으로 재계산한 차분, ΔE=E_changed−E_baseline으로 평가한다. 풍량비 배분은 회계용이고 물리적 한계비용과 동일하지 않다.

재순환, 외기 처리, 배기 경계를 분리하는 근거: https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-49223.pdf

## 3. (b) 지배 방정식과 표준

### 3.1 풍량과 팬 에너지: 확립된 관계

실제 풍량과 전력은 서로 다른 관측치다.

$$Q=\int_{A}\mathbf u\cdot\mathbf n\,dA,\quad ACH=\frac{3600Q}{V_z}$$

u: 유속 벡터(m/s), n: 유효 단면 외향 단위 법선, A: 유효 단면적(m²), Q: 실제 풍량(m³/s), V_z: 공기 체적(m³). 면적 전체 균일하다는 근거가 있을 때 Q≈A v_face로 축약한다.

비압축성 근사의 팬 공기동력:

$$P_{\rm air}=Q\,\Delta p_{\rm fan}$$

$$P_{\rm el}=\frac{Q\,\Delta p_{\rm fan}}{\eta_{\rm wire\to air}},\qquad 0<\eta_{\rm wire\to air}\le 1$$

Q 단위 m³/s, Δp_fan 단위 Pa, P 단위 W, 효율은 무차원. 실제로 전력계가 측정하는 경계가 팬·모터·VFD를 포함한다면 해당 전체 효율을 사용한다. 추가 고정 보조 부하를 따로 모델링하면 분모 효율 정의에서 해당 보조 부하를 제외한다. 중복 합산하지 않는다. 정지·영풍량·영압력 부근에는 식의 나눗셈으로 효율을 추정하지 않고 측정된 전력 맵 또는 별도 정지·대기 상태를 사용한다.

확립된 공기동력 및 시험 근거: ANSI/AMCA 210-25 / ANSI/ASHRAE 51-25, Annex E, https://www.amca.org/assets/resources/public/pdf/Publications/amca-210-25-downloadable.pdf ; 공식 소개 https://www.amca.org/publish/publications-and-standards/amca-standards/amca-%EF%BB%BFstandard-210-07-laboratory-methods-of-testing-fans-for-certified-aerodynamic-performance-rating.html ; Modelica Buildings의 영풍량·영압력 처리 https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.BaseClasses.Euler.power.html

이산 시간 간격 Δt_k를 초로 저장할 때:

$$E_{\rm fan}[\mathrm{kWh}]=\frac{\sum_k P_{{\rm el},k}[\mathrm W]\Delta t_k[\mathrm s]}{3.6\times10^6}$$

전력 계측이 kW이고 시간 간격이 h면 단순 합산 E=ΣP_kΔt_k이다. 이는 SI 단위 변환과 본 보고서의 장부 정의다. 변화가 빠른 구간은 내부 세부 시간적분을 사용하고 공정 시뮬레이터 시간 단계에 집계한다.

### 3.2 팬 상사 법칙의 적용 조건

같은 팬 직경, 같은 밀도 및 유사한 대응 운전점에서 회전수 비 r_n=n_2/n_1에 대한 근사 관계:

$$\frac{Q_2}{Q_1}=r_n,\quad
\frac{\Delta p_2}{\Delta p_1}=r_n^2,\quad
\frac{P_{\rm shaft,2}}{P_{\rm shaft,1}}=r_n^3$$

여기서 P_shaft는 축동력(W)이다. 전기입력의 세제곱 관계는 모터·VFD 효율 등이 거의 일정한 추가 조건이 필요하다. 팬의 유사 운전점에서 얻은 관계를 서로 다른 시스템 곡선의 임의 풍량 설정점에 적용해서는 안 된다.

일정한 팬 직경을 전제로 한 참조 곡선 변환은 다음과 같이 표현할 수 있다.

$$\Delta p_{\rm fan}(Q,r_n,\rho)=\frac{\rho}{\rho_0}r_n^2\,F_0(Q/r_n)$$

F_0: 참조 회전수 n_0에서의 압력-풍량 곡선(Pa), ρ와 ρ_0: 공기 밀도(kg/m³), r_n>0. RPM 변화로 환산 가능한 영역에 한정한다.

근거: AMCA Publication 201-23, *Fans and Systems*, 팬 법칙의 대응점 제한 및 압력/유량/동력 관계. https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf ; ANSI/AMCA 210-25, Annex E https://www.amca.org/assets/resources/public/pdf/Publications/amca-210-25-downloadable.pdf

세제곱 기준 모형 M0(본 보고서의 비교 대상):

$$\widehat P_{\rm M0}(Q)=P_0\left(\frac{Q}{Q_0}\right)^3$$

이 식으로 풍량을 80%로 내리면 전력이 51.2%가 되고 절감률 48.8%가 된다. 이는 산술 결과일 뿐 현장 절감 측정값이 아니다. 정압 일정, 필터 부하 변화, 댐퍼 제어, FFU 대수 변화가 있을 때는 그대로 쓰지 않는다.

### 3.3 시스템 저항과 팬 곡선의 교점: 권고 M2

단일 유로에 대한 축약 저항식(본 보고서 제안):

$$\Delta p_{\rm sys}(Q,L_f,u_d)=K_2(u_d)Q|Q|+\sum_f\Delta p_f(Q,L_f)+\Delta p_{\rm other}(Q,u_d)$$

$$\Delta p_{\rm fan}(Q,n)=\Delta p_{\rm sys}(Q,L_f,u_d)$$

K_2: 덕트·국소 저항 계수(Pa/(m³/s)²), u_d: 댐퍼 개도 등의 제어 변수, Δp_other: 코일 및 그 밖의 압력손실(Pa). 직렬 요소 압력손실은 동일 유량에서 합산하고, 병렬 유로는 공통 노드 압력을 만족하도록 풀며 유량을 합산한다. 방 차압은 노드 압력 및 누설식으로 계산한다. 일정 압력 제어의 설정은 실제 저항과 경계조건을 바꾸는 제어 상태로 표현하며 팬 압력에 방 차압을 임의 가산하지 않는다.

팬 유닛의 전력 예측 우선순위:

1. 동일 경계에서 시험한 전기 전력 맵 P_el(Q,Δp_ext,n 또는 제어모드,L_f)을 보간한다.
2. 팬 자체 압력 곡선과 전기효율 맵을 이용해 P_el을 계산한다.
3. 단일 정격값뿐이면 M0/M1을 임시 시나리오로만 사용하고 정확도 미검증 표시를 한다.

근거: AMCA 201-23 https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf ; LBNL-61684 https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; Modelica Buildings Movers https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.UsersGuide.html

### 3.4 FFU 실험에 근거한 전력 맵

Xu와 Wang(2007), *Demonstration of Advanced Filtration Technologies: Developing Energy-rebate Criteria through Performing Standard Laboratory Tests and Statistical Analyses*, LBNL-61684, §5.4는 실험 데이터로 다변수 다항식을 구성하였다.

본 보고서에서는 같은 식을 SI 단위로 다음과 같이 표기한다.

$$\widehat P=c_0+c_1D_p+c_2Q+c_{11}D_p^2+c_{12}D_pQ+c_{22}Q^2$$

D_p=FFU 양단 압력차(Pa; 시험 정의와 부호 유지), Q=m³/s, P=W. c_0=W, c_1=W/Pa, c_2=W/(m³/s), c_11=W/Pa², c_12=W/(Pa·m³/s), c_22=W/(m³/s)². 원문에서 선택한 풍량 단위로 적합된 계수를 SI로 옮길 때 반드시 변환한다. 단일 속도 유닛에 대해서는 원문에서 Q 또는 D_p의 일변수 2차식도 제시한다. 위 다항식을 팬 효율 법칙으로 해석하는 것이 아니라 시험 범위 안의 전력 응답면으로 사용한다.

FFU 전체의 외부 압력 효율은 다음과 같이 정의될 수 있다.

$$\eta_{\rm ext}=\frac{Q\,D_p}{P_{\rm el}}$$

이 값은 유닛 내 필터·모터·구동기를 포함하는 외부 서비스 관점의 효율이므로 임펠러 단독 효율과 다르다. 내부 필터 압력손실을 별도 계산해 이미 내부 손실을 포함한 맵에 또 더하지 않는다.

원문: https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf  
관련 독립 FFU 시험 논문: Tengfang Xu, Ming-Shan Jeng (2004), *Journal of the IEST*, 47(1), DOI https://doi.org/10.17764/jiet.47.1.33g3m40327m78p52 ; 공개 원문 https://eta-publications.lbl.gov/sites/default/files/lbnl54250.pdf

대상 시뮬레이터 FFU의 개별 다항식 계수와 계수 공분산: **not found**. 위 문헌의 서로 다른 장비 곡선을 하나의 평균 장비로 합쳐 현장 계수인 것처럼 제공하지 않는다.

### 3.5 필터 부하 및 압력손실

본 보고서 제안의 최소 필터 모델:

$$\Delta p_f(Q,L_f)=a_f(L_f)Q+b_f(L_f)Q|Q|,\qquad Q\ge0$$

$$a_f(L_f)=a_{f0}+a_{f1}L_f$$

a_f: Pa/(m³/s), b_f: Pa/(m³/s)², a_f0: 청정 필터 선형 저항, a_f1: Pa/[(m³/s)·kg] (L_f를 kg으로 정의한 경우), L_f: 누적 포집 질량(kg). 초기 저항과 질량 의존성은 국소 근사이고 전체 수명에 대해 직선으로 외삽하지 않는다. b_f 또는 다른 경험 함수는 잔차와 실제 시험으로 선택한다. 압력손실은 운전 영역에서 비음수, 식별한 정상 부하 영역에서 부하 증가에 따라 감소하지 않도록 제약할 수 있다.

질량 기반 부하 모형(입경 구간이 상호배타적일 때):

$$\frac{dL_f}{dt}=Q_f\sum_b \bar m_b\,\eta_{f,b}(Q_f,L_f)\,C_{{\rm up},b}$$

Q_f(m³/s): 필터 통과 풍량, C_up,b(개/m³): 상류 입경 구간 농도, m̄_b(kg/개): 대표 질량, η_f,b: 개수 포집 효율(0~1), L_f(kg). 단순 구형 입자 가정에서는 m̄_b≈πρ_p d_b³/6이며 ρ_p(kg/m³)는 입자 재료 밀도, d_b(m)는 대표 물리 입경이다. 광학 상당경을 구형 실제 입경과 동일시하지 않는다. 밀도·형태·질량 분포가 없으면 직접 질량 적산 계수는 not found; 입경 누적 카운트를 중복 합산하여 질량으로 바꾸지 않는다.

실용 대안(본 보고서 제안): 기준 풍량 Q_ref에서의 등가 필터 차압 L_p(t)=Δp_f(Q_ref,t)를 상태 변수(Pa)로 기록한다. 현재 Q에서 측정한 Δp_f를 Q_ref에 대한 실측 보정곡선으로 환산한 뒤 수명 추적에 사용한다. 풍량 감소로 생긴 차압 하락을 필터 청정화로 해석하지 않는다. 필터 교체 이벤트 시 신규 필터 실측 상태로 초기화하고 부하 이력을 별도 저장한다.

실측 근거 1: Qiang Li, Zhichao Wang, Shuangquan Shao, Zhiqiang Niu, Yalu Xin, Dan Zhao, Yinyan Hou, Zhaowei Xu (2022), *Separation and Purification Technology*, 284, 120209. 중효율 F7 백필터의 인공 분진 실험에서 풍량과 부하 질량을 독립 변수로 차압을 회귀하였다. 초록에서 상대 오차 절댓값이 대체로 7% 이내라고 보고한다. HEPA 또는 ULPA의 검증 오차로 전용할 수 없다. 출판사 페이지 https://www.sciencedirect.com/science/article/pii/S1383586621019146 ; DOI https://doi.org/10.1016/j.seppur.2021.120209

실측 근거 2: Juan H. Agui, Robert D. Green, Gordon M. Berger, Matthew E. Johnson, Gary L. Brown (2021), 50th International Conference on Environmental Systems, ICES-2021-309, NASA NTRS 20210011198. HEPA 평판 여재에 달 표토 모사 분진을 포집시켰으며 시험 조건에서 질량에 대한 차압 증가가 선형이었다. 공장 공기·장착형 필터의 계수는 아니다. 공개 원문 및 이용 조건 https://ntrs.nasa.gov/citations/20210011198

필터 성능을 필터 차압 하나로 대체해서는 안 된다. 별도로 입경별 상류·하류 농도를 측정한다.

$$\eta_{f,b}=1-\frac{C_{{\rm down},b}}{C_{{\rm up},b}},\qquad C_{{\rm up},b}>0$$

η는 개수 기반 효율, 두 농도는 동일 입경·단위 및 계측 보정 조건의 개/m³다. 하류 농도가 검출한계 이하이면 불확실성 또는 검출한계로 보고한다. MPPS(most penetrating particle size)에서의 필터 효율 시험 근거: ISO 29463-5:2022 https://www.iso.org/standard/77740.html ; 분류·표시 ISO 29463-1:2024 https://www.iso.org/standard/84367.html

### 3.6 입경별 청정도: 동적 수지 모델

Whyte, Lenegan, Eaton (2016), *European Journal of Parenteral and Pharmaceutical Sciences*, 21(2), 38–43은 비일방향류 클린룸에서 공급, 발생, 필터, 외기, 재순환 및 침착을 구별하는 농도식들을 유도했다. 이 결과를 바탕으로 본 보고서가 제안하는 시간 이산화용 완전혼합 구역 모델은 다음과 같다.

$$V_z\frac{d C_b}{dt}=G_b+Q_{\rm oa}C_{{\rm oa,sup},b}+Q_{\rm inf}C_{{\rm adj},b}-(Q_{\rm out}+\eta_{r,b}Q_r+k_{{\rm dep},b}V_z)C_b$$

| 변수 | 단위 | 의미 |
|---|---|---|
| C_b | 개/m³ | 방 내부의 상호배타적인 입경 구간 b 개수 농도 |
| G_b | 개/s | 내부 발생 및 재비산 원천항 |
| Q_oa | m³/s | 여과된 외기 유입 풍량 |
| C_oa,sup,b | 개/m³ | 외기 처리 후 구역 공급 농도 |
| Q_inf, C_adj,b | m³/s, 개/m³ | 비의도적 인접공간 유입 풍량 및 그 농도 |
| Q_out | m³/s | 구역에서 외부로 나가는 순환 이외 배기·누출 |
| Q_r | m³/s | 구역으로 되돌아오는 재순환 풍량 |
| η_r,b | 무차원 | 전체 재순환 경로 유효 포집 효율(누설 포함 가능, 별도 검증) |
| k_dep,b | s⁻¹ | 표면 침착에 의한 일차 제거율 |
| V_z | m³ | 구역의 관리 공기 체적 |

고정 체적·밀도·정상 유량에서 Q_oa+Q_inf=Q_out으로 질량수지를 맞춘다. 재순환은 방에서 나갔다가 되돌아오므로 순제거항 η_r,bQ_r C_b만 반영한다. 음압 또는 누설 방향 역전 시 유입과 유출을 재계산한다. 복수 구역에는 유량 방향에 따라 Q_i→j C_i,b의 이송항을 추가한다. 외기·재순환을 혼합 후 공통 필터로 처리하는 구조에서는 해당 혼합 노드를 별도 모델링한다.

원문: https://eprints.gla.ac.uk/121682/ ; 관련 공급량 및 제거 효과 이론 W. Whyte, W.M. Whyte, T. Eaton, N. Lenegan (2014) https://eprints.gla.ac.uk/104331/1/104331.pdf

시간 단계 동안 G,Q,C_sup,η,k를 일정하게 근사하면 다음 정확한 선형 단계 해를 사용한다.

$$s_b=\frac{G_b+Q_{\rm oa}C_{{\rm oa,sup},b}+Q_{\rm inf}C_{{\rm adj},b}}{V_z}$$

$$\lambda_b=\frac{Q_{\rm out}+\eta_{r,b}Q_r}{V_z}+k_{{\rm dep},b}$$

$$C_{b,k+1}=C_{b,k}\exp(-\lambda_b\Delta t)+\frac{s_b}{\lambda_b}[1-\exp(-\lambda_b\Delta t)]$$

s_b(개/(m³·s)), λ_b(s⁻¹), Δt(s). λ_b=0이면 C_next=C+s_bΔt의 극한을 사용한다. 양의 초기값·원천항과 제거율에서 음수 농도가 생기지 않는다. 이산 해는 상기 수지의 수학적 유도이며 별도 현장 계수 검증을 대체하지 않는다. 고풍량·짧은 회복시간에서 명시적 Euler의 과도한 단계 크기를 피할 수 있다.

### 3.7 최소 필요 풍량과 환기 유효성

ISO 14644-16:2019의 비일방향류 설계 접근은 오염 발생률 D, 요구 농도 C 및 환기 유효성 ε를 사용한다(Annex A의 개념; Whyte 등의 연구와 일치).

$$Q_{\min}\approx\frac{D}{\varepsilon C_{\lim}}$$

D(개/s): 대상 입경의 내부 발생률, C_lim(개/m³): 허용 농도, ε(무차원): 환기 유효성. 이 축약은 공급 농도 및 유입 오염이 무시 가능하고 정상 상태이며 침착 효과 등을 적절히 처리한 조건에서 적용한다.

ISO 공식 범위: https://www.iso.org/standard/66331.html ; 공개 표준 미리보기의 용어: https://www.standards.iteh.ai/catalog/standards/iso/b18b7600-d2c0-4a06-908d-df84e2552827/iso-14644-16-2019 ; 이론의 원자료: https://eprints.gla.ac.uk/121682/ ; IEST-RP-CC012.4: https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC012

실제 국소 청정도에는 다음 지표를 별도로 취급한다.

$$CRE_b=\frac{C_{{\rm return},b}}{\bar C_{{\rm room},b}}$$

(CRE, contaminant removal effectiveness; 공급 입자의 기여를 무시할 수 있는 조건의 정의.)

$$ACE_{z,b}=\frac{k_{{\rm recovery},z,b}}{k_{{\rm recovery,room},b}}$$

(ACE, air change effectiveness; 기준 회복 시험에서 위치별 감소율/방 전체 감소율, 동일 단위). 둘은 같은 현상을 항상 같은 수치로 표현하는 것은 아니므로 무분별하게 같은 보정계수로 중복 곱하지 않는다. W. Whyte, S. Ward, W.M. Whyte, T. Eaton (2014), *International Journal of Ventilation*, 13(3), 211–220 (온라인 2016), DOI https://doi.org/10.1080/14733315.2014.11684049 ; 기관 원문 https://eprints.gla.ac.uk/100819/ ; ISO 14644-16 용어 https://www.standards.iteh.ai/catalog/standards/iso/b18b7600-d2c0-4a06-908d-df84e2552827/iso-14644-16-2019

본 보고서 제안의 일반 정상상태 조건:

$$C_{b,\infty}=\frac{G_b+Q_{\rm oa}C_{{\rm oa,sup},b}+Q_{\rm inf}C_{{\rm adj},b}}{Q_{\rm out}+\eta_{r,b}Q_r+k_{{\rm dep},b}V_z}$$

$$Q_r\ge \max\left(0,\ \max_b\frac{(G_b+Q_{\rm oa}C_{{\rm oa,sup},b}+Q_{\rm inf}C_{{\rm adj},b})/C_{\lim,b}-Q_{\rm out}-k_{{\rm dep},b}V_z}{\eta_{r,b}}\right)$$

단, η_r,b>0이며 분자·분모를 동일 입경 기준으로 계산한다. 위 식의 C_lim,b는 해당 상호배타 구간 자체의 별도 제한이 주어진 경우이다. ISO 누적 크기 기준을 사용할 경우 C_≥D=Σ_{b≥D}C_b를 계산해 누적 제약을 직접 만족시키는 Q를 탐색한다. 환기 유효성·유입량·효율이 Q에 따라 변할 경우 위 역산은 초기 후보만 제공하며 실제 비선형 제약을 풀어야 한다.

### 3.8 회복시간, 국소 제약 및 안전 제어

정상 원천항이 낮거나 안정된 조건에서:

$$k_{\rm obs}=\frac{\ln[(C(t_1)-C_\infty)/(C(t_2)-C_\infty)]}{t_2-t_1}$$

$$t_{100:1}=\frac{\ln(100)}{k_{\rm obs}}$$

C는 개/m³, 시간 s, k_obs s⁻¹. t_100:1은 배경 농도 위 초과분이 1/100로 감소하는 이상적 일차 회복시간(s)이다. 실제 ISO 시험 절차와 허용 기준은 승인된 ISO 14644-3 시험 계획으로 확인한다. 낮은 풍량의 오염 증가 및 재가동 후 청정 회복은 별도 검증 항목이다. 근거: https://www.iso.org/standard/14644-3 ; https://eprints.gla.ac.uk/100819/ ; https://doi.org/10.1016/j.buildenv.2020.106861

**본 보고서의 제어 제안:** 매 단계 P 또는 E를 최소화하되 다음 항목을 모두 만족하는 풍량 후보만 허용한다.

- 크기별·측정 위치별 누적 농도와 공정에 필요한 국소 풍속 상한/하한.
- 온도·상대습도, 필요한 외기량·배기량, 압력 방향 및 차압 허용범위.
- 최대 회복시간, 재가동 전 제품·인원 접근 조건, 필터와 팬의 시험 운전영역.
- 불확실성을 반영한 청정도 상측 예측값, 빠른 오염 응답, 완만한 감속, 계측기 고장 시 승인된 안전 운전값.

구역 간 비의도적 유입이 생길 수 있는 저속 영역의 운전 사례는 Faulkner 등(1996)의 실험이 보여 준다. 2020년 Loomans 등의 결과 또한 무재실과 외부 농도 조건에 한정된다.  
근거: https://eta-publications.lbl.gov/sites/default/files/lbnl-38869.pdf ; https://doi.org/10.1016/j.buildenv.2020.106861 ; ISO 에너지 효율 https://www.iso.org/standard/66331.html

공정별 온습도·최소풍속·배기·차압 수치: **not found**(실제 공정별 사양 미제공). 이를 국제 표준이 지정한 보편 수치처럼 생성하지 않는다.

### 3.9 주요 표준 및 실무 자료

| 표준/자료 | 확인한 범위 | C105 적용 | 원문 URL |
|---|---|---|---|
| ISO 14644-1:2015 | 입경별 누적 개수농도 분류 | 청정도 허용 기준과 샘플 위치 | https://www.iso.org/standard/14644-1 |
| ISO 14644-2:2015 | 입자 농도 관련 지속 모니터링 | 위험 기반 감시 계획·센서 기록 | https://committee.iso.org/standard/14644-2 |
| ISO 14644-3:2019(2020 정오판) | 일방향/비일방향, as-built/at-rest/operational 시험 | 풍량·회복·청정 성능 시험 계획 | https://www.iso.org/standard/14644-3 |
| ISO 14644-16:2019 | 성능 유지와 에너지 최적화/벤치마킹 | 수요 기반 여과 및 최소풍량 검토 | https://www.iso.org/standard/66331.html |
| ISO 21501-4:2018 및 Amd 1:2023 | 광산란 공기 입자계수기의 검교정, 유량·시간·효율 등 | 원시 계수의 추적성 | https://www.iso.org/standard/58073.html ; https://www.iso.org/standard/80991.html |
| ISO 29463-1:2024, -5:2022 | 고효율 필터 분류 및 MPPS 효율 시험 | 필터 효율 자료 선택 | https://www.iso.org/standard/84367.html ; https://www.iso.org/standard/77740.html |
| ANSI/AMCA 210-25 / ASHRAE 51-25 | 팬 풍량·압력·동력·밀도·회전수·효율 시험 | 팬 성능 곡선과 경계 정의 | https://www.amca.org/assets/resources/public/pdf/Publications/amca-210-25-downloadable.pdf |
| AMCA 201-23 | 팬 시스템 및 상사 관계 | 시스템 곡선과 운전점 검증 | https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf |
| IEST-RP-CC036.1 (2014) | FFU의 풍량, 전력, 외부 정압 등 시험 | 유닛 전력 맵 | https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036 |
| IEST-RP-CC012.4 | 클린룸 설계, 수요기반 풍량, 환기 효과 | 방 설계·공정 국소 조건 | https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC012 |
| IEST-RP-CC006.4 (2026) | 클린룸 성능시험, 회복시험 지침 및 필터 누설시험 관련 갱신 | 실제 인수시험 | https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC006 |
| ASHRAE Handbook—HVAC Applications (2023), ch.19 Clean Spaces | 클린룸 설계 및 가변 풍량 제어 | 실무 후보 및 감시 요구 | https://handbook.ashrae.org/handbooks/A23/IP/a23_ch19/a23_ch19_ip.aspx |

IEST-RP-CC036.1의 공식 적용 범위는 필터 유동 치수가 어느 방향으로도 4 ft를 넘지 않는 FFU이며 AC/브러시리스 DC, 정풍량 제어 유무를 포함한다. 대형 중앙 팬은 AMCA 시험 및 실제 시스템 계측을 적용한다. 표준별 상세 시험 절차나 개별 현장의 규제 요건을 본 보고서에서 모두 전문 검증한 것은 아니므로 구체적인 인수시험 계약에는 정식 원문 확보가 필요하다. 근거: https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036

## 4. (c) 실측 수치, 분모와 전이 가능 영역

다음 값은 물리적 보편 상수나 제조사 보증이 아닌 논문·보고서의 사례 수치다. 전력 W, 에너지 kWh, 풍량 단위 및 절감률의 분모를 구별한다.

### 4.1 팬·FFU·필터에 대한 자료

| 연구 | 실측 또는 보고값 | 조건 및 적용 한계 | 근거 URL |
|---|---|---|---|
| Xu, Jeng (2004), Journal of the IEST 47(1), LBNL-54250 | 10개 1220×610 mm FFU; 약 100 Pa에서 대다수 0.30–0.50 m/s; 외부 압력 기준 최적 효율은 대체로 20% 미만; 125 Pa에서 EPI 중앙값 11.3 W/(m³/min), 즉 0.32 W/cfm | 유닛 전체의 외부 압력 기준; 팬 임펠러 효율 아님. 2004년 장비 | https://eta-publications.lbl.gov/sites/default/files/lbnl54250.pdf |
| 같은 시험의 계측 | 풍량 및 압력 불확실성 ±2.5% 이내, 실제 전력 ±0.5% 이내 | 해당 시험장 계측 조건; 다른 장치 정확도 보증 아님 | https://eta-publications.lbl.gov/sites/default/files/lbnl54250.pdf |
| Xu, Wang (2007), LBNL-61684 | 17개 FFU에서 100–400 W/유닛, 조건별 효율 10배 초과 변동; 같은 운전 조건에서도 장비 간 3배 이상 효율 차이 | 시험 가능 범위 내. 보고서 §5.5.4. 효율 기준은 외부 서비스 압력 | https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf |
| Xu, Wang (2007) 예시 유닛 B | 외부 압력 20–150 Pa, Q≥9.9 m³/min(350 scfm) 내 지도, 실제 가능 상한은 곡선에 의해 제한 | 특정 유닛의 부분 응답면. 20–150 Pa를 모든 HEPA 자체 차압으로 사용하지 않음 | https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf |
| Mathew, Tschudi, Sartor, Beasley (2010/2011), LBNL-4848E / ASHRAE Journal 53(10) | RCU 평균 SFP: FFU 0.63, 덕트 HEPA 0.58, 가압 플리넘 0.43 W/cfm | 다수 현장 벤치마크, 장비 단독 효율과 다른 시스템 경계. 그래프에 여러 개별 실측점 | https://eta-publications.lbl.gov/sites/default/files/lbnl-4848e.pdf |
| 같은 자료 Fig. 11 | RCU 필터 차압 대략 0.26–1.04 in.w.g. (약 65–259 Pa) 및 짝지어진 SFP 약 0.15–0.92 W/cfm | 도표의 눈금 판독 근사, 서로 다른 시설/구성. 시간에 따른 한 필터의 로딩 곡선 아님 | https://eta-publications.lbl.gov/sites/default/files/lbnl-4848e.pdf |
| Agui 등(2021), NASA ICES | HEPA 평판 여재: 약 5.3 및 7 cm/s 여재 유속 조건, 0.0565·0.0703 MPa 및 주변압력 조건. 부하 증가와 차압 증가의 선형 추세 | 우주선용 달 표토 모사분진, 공장 HEPA 필터와 직접 전이 불가 | https://ntrs.nasa.gov/citations/20210011198 ; https://ntrs.nasa.gov/api/citations/20210017369/downloads/ICES%202021-309%20present_final.pdf |
| Li 등(2022), Sep. Purif. Technol. 284 | F7 백필터 실험 회귀 오차 대체로 7% 이내 | ASHRAE/A2 인공 분진; HEPA/ULPA 수치로 전이 금지. 초록 확인 | https://doi.org/10.1016/j.seppur.2021.120209 |
| Ma, Liu, Zhang (2021), Building and Environment 197, 107842 | 반도체 4개 현장, MAU 저항 종종 1000 Pa 초과, 냉각·가열·가습 코일 31.0–41.9% 저항 비중; 개선안 MAU 저항 10.7–17.2% 감소, FFU 소비 최대 29.0% 절감 가능 | 전자는 현장 관측, 후자는 개선안 분석. 출판사 초록 범위; 세부 실측 자료 not found | https://doi.org/10.1016/j.buildenv.2021.107842 ; https://www.sciencedirect.com/science/article/abs/pii/S0360132321002481 |

SFP(specific fan power) 정의:

$$SFP=\frac{P_{\rm el}}{Q}$$

P_el(W), Q(m³/s)일 때 W/(m³/s)=Pa 차원이나 실제 압력 자체가 아니라 효율 및 손실을 포함한 전력 원단위다. 1 cfm≈0.000471947 m³/s이므로 0.63 W/cfm≈1.335 W/(L/s), 0.58≈1.229 W/(L/s), 0.43≈0.911 W/(L/s). 숫자는 위 LBNL 평균값의 단위 변환이다. 시스템별 원단위 정의 근거: https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-4848e.pdf

Mathew 등(2010/2011)의 Fig. 4에서 ISO 5 클린룸의 재순환 ACH가 약 95–625 h⁻¹로 넓게 분포한다(도표 판독 근사). 이 자료는 등급만으로 동일 ACH를 지정할 수 없다는 근거이지 모든 ISO 5 방을 해당 범위 전체에서 운영해도 안전하다는 근거가 아니다. https://eta-publications.lbl.gov/sites/default/files/lbnl-4848e.pdf

### 4.2 절감 사례와 분모

| 연구 | 보고된 절감/전력 | 분모·조건 | 판정 및 URL |
|---|---|---|---|
| David Faulkner, William J. Fisk, John T. Walton (1996), Journal of the Institute of Environmental Sciences 39(2), 21–27, LBNL-38869 | 일일 DCF 약 64% 절감(2.6 kW 기준), 84% 절감(5.9 kW 가정 기준). 재실 중 기존 2.6 kW 기준 약 60–63% 절감 | 28 m² Class M3.5(구 Class 100) 실험실의 재순환 팬. 짧은 한계 초과도 관측 | 실측(기준값 조건부), Table 2: https://eta-publications.lbl.gov/sites/default/files/lbnl-38869.pdf |
| Faulkner, DiBartolomeo, Wang (2007), LBNL-63420 | 주간 에너지 151 kWh(상시), 109(야간·주말 저감), 96(재실), 91(입자 기반), 70(반속도 비교) | 연구 방의 재순환 FFU, Table 1의 대표 주간 값. 입자 기반 40% 또는 17% 절감(서로 다른 기준) | 현장 시험; 단순 반속도는 청정성 동일 보증이 아님: https://escholarship.org/content/qt4gv533dh/qt4gv533dh.pdf |
| Loomans 등(2020), Building and Environment 176, 106861 | 전력 413 W(20 ACH), 저감 0/101/231 W; 연간 절감 추정 72/54/32% | 21.6 m³ 실험실, 근무 08:00–17:00, 퇴실 후 30분 전풍량 유지, 주 5일 가정. 팬만 해당 | 전력은 계측, 연간 값은 일정 기반 외삽: https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf |
| Ma, Guan, Liu, Zhang (2020), Energy and Buildings 228, 110489 | 분리 여과 25.8–45.0% 총 에너지 감소 가능, 풍량 개선 32.9–50.7% 잠재 절감 | 3개 반도체 클린룸 조사 및 개선 분석. 에너지 범위의 상세 분모·보류 시험은 전문 미확인 | 잠재값, 실제 전후 절감으로 취급하지 않음: https://doi.org/10.1016/j.enbuild.2020.110489 |
| K. Kircher, X. Shi, S. Patil, K. Max Zhang (2010), Energy and Buildings 42(3), 282–289 | 1600 m² 클린룸 모델의 계량 전기·증기·냉수 대비 연간 오차 8% 미만; DCF의 에너지 절감 예측 4.4% | TRNSYS 시설 에너지 경계, 팬만의 절감과 다른 분모. DCF 이후 실제 전후 청정도와 전력의 독립 검증은 아님 | 모델 보정 근거/절감 예측: https://kircher.mae.cornell.edu/cleanroom.pdf ; https://doi.org/10.1016/j.enbuild.2009.09.004 |

1996년 실험에서는 팬 속도 10% 이상의 변화에 의한 뚜렷한 재비산이 확인되지 않았으나, 약 26% 속도 부근의 불연속적 농도 증가가 있었고 제어 하한을 올렸다. 해당 연구는 원인을 우회·역류 오염 유입으로 추정하였다. 따라서 속도 저감의 안전성을 그 실험의 범위 밖으로 일반화할 수 없다. https://eta-publications.lbl.gov/sites/default/files/lbnl-38869.pdf

2007년 연구는 야간 방 차압 역전 및 농도 상승을 관측했으며, 원인이 전체 건물 공조의 야간 제어 때문일 가능성을 제기했다. 인과가 확정된 것은 아니다. https://escholarship.org/content/qt4gv533dh/qt4gv533dh.pdf

### 4.3 전이 가능한 것과 불가능한 것

| 항목 | 전이 판정 |
|---|---|
| QΔp 공기동력, 풍량-압력 교점, 에너지 적산 | 확립된 구조 전이 가능. 단위·경계·밀도 등 조건 필요 |
| 단일 FFU 전력 맵 | 같은 장비 형식·필터·전기 구동·시험 범위에서만 수치 전이 검토 |
| 덕트/필터 저항 계수 및 수명 | 개별 형상·필터·부하 조건별 식별 필요. 제조사/현장 독립 계수 없으면 not found |
| 청정도 발생률과 환기 유효성 | 실제 공정·인원·동선·공기 분포·문 개방·측정 위치에 의존. 기본값으로 보증 불가 |
| 실험실의 DCF 절감률 | 시설 규모·시작 기준·근무 일정·양압·공정 배기가 일치하지 않으면 전이 불가 |
| 방 입자수와 웨이퍼 불량률 | 독립 검증된 공정별 전이계수 not found |

근거: https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; https://eprints.gla.ac.uk/121682/ ; https://doi.org/10.1016/j.buildenv.2020.106861

## 5. (d) 공개 검증 자료의 실제 가용성

### 5.1 요구 세 항목의 동시 보유 여부

판정 기준은 공개된 자료에서 시간 또는 시험 식별자로 연결 가능한 (i) 전력계 팬 전력, (ii) 필터 전후 자체 차압, (iii) 복수 입경의 방 농도가 모두 있는가이다. 추가로 실제 풍량·방 체적·재실 및 공정 상태를 요구한다.

| 자료·서지 | 전력·풍량 | 필터 차압 | 입경별 방 농도 | 접근 및 제한 |
|---|---|---|---|---|
| Faulkner, Fisk, Walton (1996), LBNL-38869 | 실제 팬 전력 및 속도, 일부 풍속 | 기존 PID가 HEPA 뱅크 전후 차압으로 제어했음을 명시 | 입자 기반 제어 및 농도 시간 그림 | 공개 PDF https://eta-publications.lbl.gov/sites/default/files/lbnl-38869.pdf ; 세 항목 동기화 원시 데이터/파일 라이선스 not found. 1분 평균으로 순간 피크 손실 |
| Faulkner, DiBartolomeo, Wang (2007), LBNL-63420 | 대표 주간 에너지, 제어 속도 곡선 | 방 차압 관련 기술은 있으나 필터 자체 차압 동기 자료 not found | 센서는 0.3–5 µm 6개 구간 가능, 그림은 주로 ≥0.3 µm의 당시 ISO 지표 | 공개 기관 저장소 https://escholarship.org/uc/item/4gv533dh ; PDF https://escholarship.org/content/qt4gv533dh/qt4gv533dh.pdf ; 원시 로그·데이터 라이선스 not found |
| Loomans 등(2020), Building and Environment 176 | 전력계, Pitot 풍량, 모드별 W | H14 필터 존재. 측정 차압은 방–인접 공간. 필터 전후 자체 차압 not found | Table 4 다섯 입경 기준, Fig. 4 및 분포 도표 | CC BY 4.0 논문 https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf ; https://creativecommons.org/licenses/by/4.0/ ; 원시 동기화 CSV·데이터 고유 라이선스 not found |
| Xu, Jeng (2004), Journal of the IEST | 풍량·전력계·FFU 차압 시험곡선 | FFU 외부 가용 정압, 개별 여재 자체 차압과 다름 | 방 입경별 농도 not found | 공개 저자/기관 PDF https://eta-publications.lbl.gov/sites/default/files/lbnl54250.pdf ; 공개 데이터 라이선스 not found |
| Xu, Wang (2007), LBNL-61684 | 개별 FFU 운전곡선, 회귀식, 부록별 시험 보고 | FFU 유닛 차압; 필터 자체 수명별 로그 not found | 방 입경별 농도 not found | 공개 PDF https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; 기계 판독 전체 원시 표 및 명시적 데이터 라이선스 not found |
| Mathew 등(2009/2010·2011), LBNL-3392E/4848E | 방별 RCU·MAU SFP/ACH 도표 | 일부 시설 필터 차압 및 SFP 짝 도표 | 방 분류 등급만으로 실제 입경별 카운트 대체 불가 | 공개 PDF https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-4848e.pdf ; 원시 행 데이터 접근/라이선스 not found |
| Agui 등(2021), NASA NTRS | 여재 시험 유량; 방 팬 전력과 다름 | 분진 질량에 따른 HEPA 평판 차압 실험 | 필터 상하류 효율 계측, 실제 방 농도 아님 | 공개 NTRS, Public Use Permitted https://ntrs.nasa.gov/citations/20210011198 ; 시험 원시 파일 not found |
| Ma 등(2020/2021) 반도체 현장 조사 | 초록상 현장 계측 및 개선 분석 | 초록상 공조 저항 | 현장별 동기 입경 카운트 상세 not found | 출판사 초록 확인, 전문 접근 오류 https://doi.org/10.1016/j.enbuild.2020.110489 ; https://doi.org/10.1016/j.buildenv.2021.107842 |

위 표의 not found는 본 조사 시 공개 확인 실패이며 해당 연구팀이 내부에 보유하지 않았다는 뜻이 아니다. 특히 1996년 자료는 요구된 세 측정 종류에 가장 근접하지만 그 세 값을 같은 행으로 재구성할 수 있는 공개 원시 데이터는 확인하지 못했다. 2020년 자료는 계량 팬 전력 및 크기별 방 입자수를 재현하는 가장 좋은 공개 표를 제공하지만 필터 전후 차압이 없다.

### 5.2 표/도표 활용과 공개 데이터 찾기의 한계

실제 반도체 실내 입자 분포를 공간적으로 검증할 후보:

- Xiaoliang Shao, Yunfeng Hao, Shukui Liang, Huan Wang, Yu Liu, Xianting Li (2022), *Journal of Building Engineering*, 103594. 입자원 위치 두 조건과 FFU 속도 네 조건의 공간분포 실험. 국소 청정도 검증의 후보이나 출판사 전문 접근에 실패했으며 공개 동기 전력·필터 차압 자료는 not found. https://doi.org/10.1016/j.jobe.2021.103594 ; https://www.sciencedirect.com/science/article/abs/pii/S2352710221014522
- Rodrigo Carrillo (2026), Mendeley Data V3, *Low-count bioburden data and HEPA filter maintenance decisions: a case study from a Mexican pharmaceutical cleanroom*, CC BY 4.0. 공개 데이터이지만 CFU/m³ 미생물 데이터이며 공기 중 비생물 입경별 개수와 팬 전력 검증에 적합하지 않다. https://data.mendeley.com/datasets/d8wsvcm4sn/3

개별 출판사 자료가 공개 검색에서 보인다고 해서 원시 데이터 재배포 권한이 확인되는 것은 아니다. 데이터 라이선스 미표시 자료에는 URL, 필요한 요약 통계 및 자체 재현 계산을 남기고 원문 PDF 전체나 그래프 이미지를 복제해 저장하지 않는다.

**검증 공백:** 같은 반도체 클린룸에 대해 시간 동기화된 Q, P_el, Δp_filter, 입경별 C, 위치, 재실/공정 상태, 필터 사용 시간, 공개 데이터 라이선스를 모두 제공하는 자료: **not found**.

## 6. (e) 재현 가능한 비교 — 점유 체적 기준 청정 서비스 에너지 원단위

### 6.1 지표를 먼저 고정

본 보고서 제안의 주 지표는 관리 공간의 **점유 체적·시간으로 정규화한 팬 전기에너지**다. 해당 구역이 승인된 청정 성능을 제공하는지 별도 판정한다. 공기를 순환한 누적 풍량과 관리 공간의 물리적 체적은 다르다.

$$V_{\rm occ,h}=\sum_{z,k}V_z I_{{\rm occ},z,k}\Delta t_k[\mathrm h]$$

$$I_{\rm fan,occ}=\frac{E_{\rm fan,all}}{V_{\rm occ,h}} \quad[\mathrm{kWh}/(\mathrm{m^3\,h})]$$

I_occ,z,k는 해당 관리 구역이 점유/생산 서비스 요구 상태이면 1, 아니면 0. V_z(m³)는 점유된 공간의 관리 공기 체적이지 인체 부피나 인원수×임의 부피가 아니다. E_fan,all에는 비교 기간 내 점유 전후 회복 및 무재실 유지 전력을 포함한다. 분모가 0인 무재실 단독 실험에서는 I_fan,occ를 계산하지 않고 별도 지표를 사용한다.

$$I_{\rm fan,period}=\frac{E_{\rm fan}}{\sum_z V_z}\quad[\mathrm{kWh/m^3/period}]$$

$$p_V=\frac{P_{\rm el}}{V_z}\quad[\mathrm{W/m^3}]$$

$$\bar SFP=\frac{\sum_k P_{{\rm el},k}\Delta t_k}{\sum_k Q_k\Delta t_k}\quad[\mathrm{W/(m^3/s)}]$$

마지막 지표는 실제 이송된 공기 체적을 분모로 하는 보조 지표로, 점유 공간 체적 지표를 대체하지 않는다. 시간 단위는 분자·분모에서 일치시킨다. 에너지 단위와 비교 기간은 반드시 함께 기록한다.

이 원단위 자체는 본 보고서의 평가 계약 제안이며 ISO 표준의 동일 공식이라고 주장하지 않는다. ISO 14644-16의 성능 유지 벤치마킹 원칙과 LBNL의 시스템별 원단위가 근거다. https://www.iso.org/standard/66331.html ; https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf

### 6.2 청정도 측정 및 matched cleanliness의 의미

샘플 유량 q_s(m³/s), 샘플 시간 τ_s(s), 원시 계수 N_≥D(개)일 때:

$$V_s=q_s\tau_s,\qquad \widehat C_{\ge D}=\frac{N_{\ge D}}{V_s}$$

입경 D(µm)는 하한 기준이다. 중복 없는 입경 구간은 동일 기기의 누적 카운트 차이로 구하되 센서 보정·결측을 기록한다. 원시 0개는 농도 0의 보증이 아니다. 포아송 계수 근사에서 0개 관측 시 평균 수의 단측 95% 상한은 −ln(0.05)≈2.996개이므로 농도 상한은 약 3/V_s 개/m³다(통계적 산술 유도, 분산 증가·계수기 편향은 별도). 예를 들어 샘플 28.3 L에서 1개는 약 35.3 개/m³에 해당한다. 28.3 L 샘플 사례는 Loomans 등(2020)의 Table 3에 있다.  
근거: https://www.iso.org/standard/58073.html ; https://www.iso.org/standard/14644-1 ; https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf

ISO 14644-1:2015 Table 1의 일부 분류 제한은 ISO 5의 ≥0.5 µm 3,520 개/m³, ISO 7의 ≥0.5 µm 352,000 및 ≥5 µm 2,930 개/m³이다. ISO 5의 ≥5 µm 칸을 임의 생성하지 않는다. 표준상 적용 가능한 입경·운전 상태·측정 위치로 청정도를 판정해야 한다. 공식 표준: https://www.iso.org/standard/14644-1 ; 공개 미리보기 Table 1 https://www.iteh.asia/catalog/standards/cen/b2cd1d97-54a7-400e-91f3-ff7f6c6ca6a0/en-iso-14644-1-2015

동일 청정도 비교란 단순히 같은 설계 등급 표시가 붙어 있다는 뜻이 아니다. 본 보고서의 평가 계약은 기준과 후보에 동일한 입경, 위치, 운전 상태, 측정법, 외부 조건, 작업량, 최대 회복시간 및 허용 농도 상한을 적용하는 것이다. 더 엄격한 비교에서는 농도 분포·피크·상한 초과 체류시간까지 사전 등록한 동등성 범위 내에서 일치시킨다.

상한 초과율(본 보고서 정의):

$$R_{\rm exc}=\frac{\sum_k\Delta t_k I[\exists z,b:C_{z,b,k}>C_{\lim,z,b}]}{\sum_k\Delta t_k}$$

관측 결측시간은 적합시간으로 계산하지 않는다. 상한 위반 사례를 제외한 후 에너지만 비교하는 방식은 금지한다.

### 6.3 공개 실측 표에서 재현할 수 있는 비교

선택 자료: Loomans 등(2020), Tables 1–4, 6–7. 공개 원문 https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf ; DOI https://doi.org/10.1016/j.buildenv.2020.106861

실험실은 3.0×2.4×3.0 m=21.6 m³, 비일방향류, H14 필터, CAV 제어 밸브가 포함된 장치, 누설 등급 L1이다. 논문에서 실제 풍량은 20 h⁻¹일 때 432 m³/h라고 기재하였다. 팬 전력은 팬과 직렬 연결된 전력량계로 계측한다. 방과 인접 공간 사이의 차압은 별도로 측정한다. 저감 제어는 사람이 나간 30분 후 적용되며 24시간 생산 중 풍량을 낮추는 시험이 아니다.

| 자료 행 | 정상/저감 ACH (h⁻¹) | 정상/저감 방 차압 (Pa) | 정상/저감 전력 (W) | 실험 반복 | 역할 |
|---|---:|---:|---:|---:|---|
| 상시 운전 기준 | 20/20 | 12.5/12.5 | 413/413 | 해당 비교 가정 | 기준 B0 |
| Case 1 | 20/0 | 12.5/0 | 413/0 | 3 | 극한 사례, 청정성 위험 분석 |
| Case 2 | 20/4 | 12.5/0 | 413/101 | 4 | 보정용 |
| Case 3 | 20/4 | 12.5/7.5 | 413/231 | 2 | 보류 사례 |

출처: Table 3 및 Table 6, https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf. 본 보고서에서 지정한 보정/보류 역할은 원 논문의 검증 설계가 아니라 재현 분석의 결정이다.

입경별 실제 평균 예시(Table 4, 개/m³, 저감 조건의 방 내부 PC2–4 평균):

| 기준 | ≥0.5 µm | ≥1.0 µm | ≥5.0 µm |
|---|---:|---:|---:|
| Case 1 | 145,000 | 33,800 | 847 |
| Case 2 | 7,700 | 2,500 | 210 |
| Case 3 | 261 | 48 | 35.3 |

같은 표의 인접 공간 예시:

| 기준 | ≥0.5 µm | ≥5.0 µm |
|---|---:|---:|
| Case 1 | 3,890,000 | 114,000 |
| Case 2 | 4,880,000 | 214,000 |
| Case 3 | 37,500,000 | 2,120,000 |

출처: Table 4 https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf

주의: 논문 Table 4의 Case 3 평균에서 ≥0.3 µm 값(245)이 ≥0.5 µm 값(261)보다 작다. 다른 입경 채널에서 기기별 샘플 및 보정이 다른 공개 집계값을 단일 누적 분포로 간주할 수 없으며, 원시값 없이 이를 임의 수정하지 않는다. 본 계산은 표에 직접 있는 ≥0.5, ≥1, ≥5 µm를 사용한다. 원인 세부는 not found.

비교용으로 ISO 7의 ≥0.5 µm 및 ≥5 µm 한계를 적용하면 Case 2와 Case 3의 공개 평균 예시는 양쪽 모두 해당 한계보다 낮다. 단, 평균 적합은 ISO 공식 분류, 전체 위치/시간 적합, 두 실제 농도의 동등성 또는 작업 중 청정성 보증이 아니다. 또한 외부 도전 농도가 크게 다르다. 표 7은 해당 실험 조건에서 외부 농도 허용 상한을 97.5% 분위 기반으로 추정한다. Case 2/3의 GMP C 행(ISO 7 대응) 외부 ≥0.5 µm 상한은 각각 8.6×10⁸/3.0×10¹⁰ 개/m³, ≥5 µm 상한은 9.9×10⁶/5.0×10⁸ 개/m³이다. Case 1의 해당 ≥5 µm 외부 상한(6.2×10⁴ 개/m³)은 Table 4의 예시 외부 농도 1.14×10⁵보다 낮으므로 보수적 판정에서는 제외한다. 이 상한은 실험의 제한적 조건과 통계 추정값이지 허용 가능한 공장 외기 보증값이 아니다.

근거: https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf ; ISO 분류 https://www.iso.org/standard/14644-1

### 6.4 점유 체적 원단위 계산

연간 비교에서 논문의 일정 가정에 맞춰 계산 편의상 52주=364일=8,736 h, 생산시간 9 h/일×5일/주×52주=2,340 h, 전풍량 시간 9.5 h/일×5×52=2,470 h로 고정한다. 나머지는 6,266 h다. 연간 운영시간을 365일로 선택하면 약간 달라지므로 여기서는 명시한 52주로 비교한다.

$$V_{\rm occ,h}=21.6\times2340=50544\ \mathrm{m^3\,h}$$

$$E_{B0}=0.413\times8736=3607.968\ \mathrm{kWh}$$

$$E_{C2}=0.413\times2470+0.101\times6266=1652.976\ \mathrm{kWh}$$

$$E_{C3}=0.413\times2470+0.231\times6266=2467.556\ \mathrm{kWh}$$

| 정책 | 팬 에너지(kWh/52주) | 점유 체적시간 원단위(kWh/(m³·h)) | 기간 체적 원단위(kWh/m³/52주) | B0 대비 팬 절감 |
|---|---:|---:|---:|---:|
| B0 | 3607.968 | 0.07138 | 167.04 | 0% |
| Case 2 | 1652.976 | 0.03270 | 76.53 | 54.19% |
| Case 3 (보류) | 2467.556 | 0.04882 | 114.24 | 31.61% |

수치는 논문 Table 6의 계측 전력을 사용한 본 보고서의 계산이다. 원 논문의 54%, 32% 절감과 반올림 수준에서 부합한다. **연간 전력을 실제 52주 동안 측정했다는 의미가 아니다.** 또한 B0에 대한 모든 크기·위치·운전상태별 원시 입자 카운트와 Case 2·3의 완전한 일치 조건이 공개되지 않아 본 비교의 판정은 청정 등급 목표를 공통으로 둔 **조건부 원단위 비교**에 한정한다. 엄밀한 matched cleanliness 독립 비교의 실측 결과: not found.  
원 자료: https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf

저감 운전의 순간 체적당 전력은 Case 2=101/21.6≈4.68 W/m³, Case 3=231/21.6≈10.69 W/m³이다. 같은 4 h⁻¹, 즉 Q=4×21.6/3600=0.024 m³/s에서 서로 다른 값을 나타낸다. 두 전력은 동일 방 체적과 풍량에서의 계측 결과이고, 입자수와 외부 부하가 정확히 동일한 것은 아니다. 차압 제약을 포함한 운전 구조의 차이를 무시해서는 안 된다는 반례로 사용한다.

### 6.5 보류 시험에서의 기준 모형 기각

비교 대상은 다음과 같다.

- M0: 풍량 세제곱만 사용, 기준점 B0=413 W에서 정함.
- M1: 고정항을 추가한 풍량 세제곱 회귀, B0 및 Case 2만 사용하여 보정.
- M2: 팬 곡선, 필터 전후 차압, 외부 시스템 저항, RPM, 효율 및 제어 상태를 포함한 제3장의 권고 모델. 필요한 측정항이 부족하여 여기서는 수치 보정 및 보류 실측 판정 not found.

M0:

$$\widehat P_0(4)=413(4/20)^3=3.304\ \mathrm W$$

Case 3에서 관측 231 W 대비 상대 오차 절댓값 98.57%다.

M1:

$$\widehat P_1(r)=b+a r^3,\quad r=ACH/20$$

$$a+b=413,\qquad 0.008a+b=101$$

$$a=314.516129\ \mathrm W,\quad b=98.483871\ \mathrm W$$

보류된 Case 3은 같은 r=0.2이므로 예측 101 W, 관측 231 W, 오차 −130 W, 상대 오차 절댓값 56.28%다. 연간 E 및 I도 Case 2와 동일하게 예측하므로 보류 관측에 근거한 원단위 0.04882 대비 예측 0.03270의 상대 오차는 약 33.01%다. 실제 값은 연간 일정 가정으로 산출한 값이다.

중요한 제한: 이 보류 예시는 공개된 논문을 모두 열어본 뒤 정한 **사후 재현 반례**이며, 진정한 블라인드 독립 시험이라고 주장하지 않는다. 보류 케이스 데이터를 회귀 입력에는 넣지 않았다. 또한 M1의 b를 실제 모터 고정손실로 해석하면 안 된다. Case 1에서는 팬을 끄므로 M1의 b는 정지 상태에 외삽할 수 없다.

다음 파이썬 코드는 외부 패키지 없이 위 계산을 재현한다. 입력 숫자의 원 자료는 Loomans 등(2020) Tables 3, 6이며, 체적은 Fig. 1 및 본문에 근거한다. https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf

~~~python
V = 3.0 * 2.4 * 3.0
h_total = 52 * 7 * 24
h_occ = 52 * 5 * 9
h_high = 52 * 5 * 9.5
h_low = h_total - h_high
P_high = 413.0
P_case2 = 101.0
P_case3 = 231.0

def kwh(p_low):
    return (P_high * h_high + p_low * h_low) / 1000

E0 = kwh(P_high)
for label, p in [("B0", P_high), ("C2", P_case2), ("C3", P_case3)]:
    e = kwh(p)
    print(label, round(e, 3), round(e / (V*h_occ), 5),
          round(e/V, 2), round(100*(1-e/E0), 2))

r = 4.0/20.0
a = (P_high - P_case2) / (1-r**3)
b = P_high - a
p0 = P_high * r**3
p1 = b + a * r**3
for label, p in [("M0", p0), ("M1", p1)]:
    print(label, p, abs(p - P_case3)/P_case3,
          abs(kwh(p)-kwh(P_case3))/kwh(P_case3))
~~~

**결론:** M0 및 M1 모두 실제 압력·제어 조건이 달라진 보류 사례에서 크게 실패한다. 권고 M2의 구조가 이러한 누락 입력을 포함하는 것은 합리적이지만 공개 자료만으로 그 정확도가 입증된 것은 아니다.

### 6.6 실제 C105 보류 검증의 사전 등록 계약

아래 수치 기준은 문헌의 의무 기준이 아니라 본 보고서가 제안하는 초기 개발용 판정 계약이다. 실제 계측 불확실성과 사용 목적에 따라 실험 시작 전에 변경할 수 있다.

1. 장비 시험: 동일 FFU의 여러 RPM, 여러 풍량/시스템 저항, 청정 및 사용 필터 상태에서 실제 W, Q, Δp_fan, Δp_ext, Δp_filter를 동기화하여 측정한다. 원자료와 측정 불확실성을 저장한다.
2. 방 시험: 실제 공정과 재실 조건의 독립적인 입경별 발생률 및 회복시험으로 입자 모델의 제거계수, 외부 유입, 국소 효과를 식별한다. 팬 전력 회귀만으로 오염 계수를 적합하지 않는다.
3. 기준 B: 현재 승인된 일정·풍량 제어를 사용한다. 후보 A: 같은 생산 일정 및 방 체적, 알려진 외생 오염 시나리오, 동일 출발 농도/필터 상태에서 제약 기반 풍량을 제안한다. 무작위 오염원은 동일 시드로 짝지어 평가할 수 있다.
4. 보정 세트와 보류 세트는 인접 시간 행 무작위 분할이 아니라 독립 시험일, 독립 필터 로딩 구간, 다른 공정/재실 상황 또는 별도 유닛 단위로 분리한다. 보류 결과를 확인하기 전에 M2 계수와 허용영역을 잠근다.
5. 판정: 전력 NMAE=Σ|P_hat−P|/ΣP≤0.10, 기간별 에너지 절대 상대오차 ≤0.10, 기준보다 악화되지 않는 청정도 위반률 및 회복시간, 방 압력·공정풍속·열습도·배기 제약 위반 없음. 0.10은 제안값이지 표준값이 아니다. 실제 유효 전력 분모 ΣP=0이면 절대 W 오차를 별도 사용한다.
6. 동일 작업량과 점유 체적시간 조건에서 I_fan,occ의 차이를 계산한다. 짝별 차이의 불확실성과 측정 오차를 함께 평가한다. 유의한 에너지 개선이 없거나 청정 서비스 성능을 떨어뜨리면 경제적 채택을 보류한다.

측정 근거 및 구조: https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036 ; https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/66331.html ; https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; https://eprints.gla.ac.uk/100819/

**무효화 조건:** 보류 상태에서 Δp_filter를 포함해도 전력·기간 에너지 오차가 한계를 넘거나, 실제 입자 피크·회복시간·국소 보호 성능을 일관되게 낮게 예측하거나, 같은 청정도 제약에서 후보가 기준보다 에너지를 더 소비하거나, 외부 조건 변경에 따라 추천 풍량의 순위가 반복적으로 뒤집히는 경우 모델/정책을 승인하지 않는다. 원인을 확인하기 전 보류 데이터를 재적합하여 합격시키지 않는다. 시험 허용범위를 벗어난 경우 extrapolation 상태로 표시하여 현장 적용을 금지한다.

## 7. 공통 물리 엔진 및 제조 시뮬레이터 구현 제안

### 7.1 구성 요소와 상태 소유권

| 구성 요소 | 입력·파라미터 | 출력 및 상태 |
|---|---|---|
| ProcessAirDemand | 공정 모드, 사람, 작업량, 발생률/배기/열습기 요구 | 국소 청정도 요구, G_b, 배기량, 열부하 |
| ZoneParticleBalance | 실제 공급·리턴·누설, 필터 효율, 입경별 발생 | C_z,b(t), 국소 상한, 회복시간 |
| FilterResistance | Q, 청정 저항 곡선, 부하량, 효율곡선 | Δp_filter, L_f, 포집량 |
| AirNetwork | 덕트·댐퍼·필터·플리넘·방 노드 | 분기 풍량, 노드 압력, 차압 |
| FanElectricPower | 실제 운전점, RPM, 장비별 효율/전력맵 | P_el, 시험 영역 판정, E_fan |
| CleanlinessController | 과거 및 현재 계측, 승인한 상태/제약 | Q_set, RPM 명령, 안전 복귀 |
| UtilityLedger | 실제 팬 및 전력 측정 경계 | 시설 총 E, 국소 서비스 원단위, 배분값 |

본 표는 구현 제안이다. Modelica Buildings.Fluid.Movers는 사용자 지정 성능 곡선에 따른 풍량·압력·속도·전력 등을 계산할 수 있다. 속도 제어형과 이상적 풍량 제어형을 구별한다. 풍량 제어형의 무한 공급 능력을 실제 팬으로 오인하지 않고 dpMax 및 성능맵으로 제한한다.  
문서: https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.UsersGuide.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.FlowControlled_m_flow.html

재사용 우선순위는 기존 유체 네트워크와 팬 요소를 Modelica/FMI에 연결하고, 공정별 입자 발생·필터 로딩·청정 제약을 얇은 어댑터로 구현하는 것이다. 공개 검증 모델의 분석해 일치와 실제 장비 계측 정확도를 구별한다. Buildings의 검증 패키지는 분석적으로 정답을 알 수 있는 단순 자료를 포함한다고 밝히고 있다. https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.Validation.html

### 7.2 최소 입력 스키마(제안)

각 항목에는 값, SI 단위, 원본 단위, 경계 ID, 시간, 측정/가정/회귀 구분, 출처 URL, 불확실성, 적용 영역 및 버전을 기록한다.

~~~text
zone_id, zone_volume_m3, airflow_type, critical_locations,
occupied, process_mode, product_exposed,
fan_id, control_group_id, control_mode,
q_set_m3_s, q_actual_m3_s, rpm, command_fraction,
dp_fan_pa, dp_ffu_external_pa, dp_filter_pa, dp_room_pa,
damper_position, filter_id, filter_age_h, filter_load_kg,
filter_efficiency_by_bin, filter_resistance_curve_id,
particle_threshold_um, particle_count_raw, sample_volume_m3,
sampling_location_id, sample_start_s, sample_end_s,
ambient_particle_count_by_bin, source_rate_by_bin,
fan_true_power_W, cumulative_energy_kWh, meter_boundary_id,
calibration_id, quality_flag, uncertainty, source_url,
model_version, operating_envelope_id
~~~

필터 부하 kg를 모를 때는 not found와 기준 풍량 환산 차압을 별도 필드로 기록한다. 실제 팬 전력 측정항을 명판 정격 W로 채우거나 방 차압을 필터 차압에 복사하지 않는다. 누적 입경과 배타 입경을 구분하는 스키마 필드를 추가한다.

### 7.3 시간 단계 알고리즘(제안)

1. 현재 공정·재실·인접 환경·계측을 읽는다.
2. 가능한 풍량/회전수 후보를 열거하고 네트워크를 풀어 실제 Q, Δp, 유량 방향을 구한다.
3. 팬 운전점이 제조사/시험 곡선 범위 밖이면 후보를 제외하거나 검증대기로 표시한다.
4. 필터 부하 및 입자수 상태를 단계 적분하고, 제약을 평가한다.
5. 에너지 원단위 및 공유 설비 전체의 증분 에너지를 비교한다.
6. 모든 제약에 맞는 후보 중 최소 에너지 또는 총비용을 선택한다. 없으면 승인된 안전 모드와 infeasible 사유를 반환한다.
7. 실제 계량값이 들어오면 예측과 나란히 저장하고 재보정 여부를 별도 결정한다. 저장/복구 시 입자수, 필터 부하, 적산 전력, 팬·제어기 상태와 미래 이벤트 큐를 함께 보존한다.

### 7.4 계측 우선순위와 보류 항목

| 우선순위 | 필요한 실측/자료 | 현재 판정 |
|---|---|---|
| P0 | Q, 팬 유효전력, 팬/FFU 경계 압력, 필터 전후 차압 동기 로깅 | 공개 장비 시험 근거 있음. 대상 장비 데이터 not found |
| P0 | 복수 입경·복수 위치 카운트, 샘플 체적, 방 차압, 공정·재실 | 공개 부분 시험 있음. 대상 시설 데이터 not found |
| P1 | 청정/중간 부하/교체 직전 필터 곡선과 효율 | 공개 비교 연구 있음. 현장 필터별 계수 not found |
| P1 | 동일 공정 부하에서 재순환/외기/배기 결합 운전점 | 실제 네트워크 자료 not found |
| P2 | 공정별 입자 발생률, 국소 환기 효과, 표면침착 및 제품 결함 계수 | 범용 적용값 not found |
| P2 | 여러 계절·근무조·유닛에서 독립 보류 시험 | 통합 공개 검증 not found |

## 8. 확립된 결과와 남은 논쟁, 조사 한계

**확립:** 팬의 기계적 공기동력은 풍량과 압력 상승을 곱하여 정의할 수 있고, 일정 대응 운전점에서는 상사 법칙을 적용할 수 있다. 실내 입자 농도는 공급·발생·제거를 포함하는 보존식으로 기술할 수 있다. 시험 표준과 계측 방법의 근거가 있다.  
https://www.amca.org/assets/resources/public/pdf/Publications/amca-210-25-downloadable.pdf ; https://eprints.gla.ac.uk/121682/ ; https://www.iso.org/standard/14644-3

**일반 관행:** 기준 풍량에 대한 팬 속도 제어, 청정도 감시, 압력 계층, 필터 교체 관리, 에너지 성능 벤치마킹을 결합한다.  
https://www.iso.org/standard/66331.html ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC012 ; https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf

**논쟁/미확정:** 무재실 시 팬을 완전히 정지할 수 있는가, 점유 중 큰 폭의 풍량 저감이 제품에 안전한가, 정체·우회·재비산·침착과 장기 수율이 어떻게 달라지는가는 각 시설과 공정에 대한 문제다. Loomans 등(2020)은 실험실에서 회복 100:1이 15–20분 이내라고 보고했지만 장기 주말 오염 축적과 표면 침착 자체를 측정하지 않았으며 타 시설 추가 검증을 권고했다. Faulkner 등(1996)은 속도 하한 부근의 입자 급증 및 간헐적 청정 한계 초과를 보고했다. 따라서 절감률보다 공정의 실제 청정성 합격이 선행한다.  
https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-38869.pdf

**본 조사에서 채우지 못한 부분:** (1) 세 측정 종류의 공개 동기 원시 데이터 not found, (2) 대상 팬·필터의 독립 계수 및 로딩 운전범위 not found, (3) 생산 중 반도체 장비의 동일 청정성과 수율을 모두 통제한 독립 팬 원단위 시험 not found, (4) 제안 M2의 실제 수치 정확도 not found. 일부 출판사 전문과 PDF 페이지 이미지 조회 오류가 있었다. 따라서 본 보고서의 공개 사례 비교는 구조적 반례 및 부분 재현이며 정식 제품 검증 결과가 아니다.

## 9. 최종 권고와 근거 URL 대응표

| ID | 권고 | 근거 성격 | 직접 근거 URL |
|---|---|---|---|
| C105-R01 | 풍량 설정과 실제 Q/RPM을 분리 저장하고 팬 곡선-저항 곡선 교점을 계산 | 확립·시험 | https://www.amca.org/assets/resources/public/Standards%20for%20Member%20Download/amca-201-23.pdf ; https://www.amca.org/assets/resources/public/pdf/Publications/amca-210-25-downloadable.pdf |
| C105-R02 | 유효 전력계 기준 P_el(Q,Δp,n) 및 장비별 효율맵 사용. 세제곱은 제한된 기준 모형 | 확립·FFU 실측 | https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036 |
| C105-R03 | Δp_filter, Δp_fan, Δp_ffu_external, Δp_room을 별도 변수로 계측 | 실측·경계 정의 | https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; https://doi.org/10.1016/j.buildenv.2020.106861 |
| C105-R04 | 필터 부하에 의존하는 압력손실 곡선을 별도 보정하고 교체 이벤트를 모델링 | 조건부 실험 및 구현 제안 | https://ntrs.nasa.gov/citations/20210011198 ; https://doi.org/10.1016/j.seppur.2021.120209 |
| C105-R05 | 필터 입경별 효율·누설을 독립 측정하며 MPPS 자료를 압력손실과 혼용하지 않음 | 표준 | https://www.iso.org/standard/84367.html ; https://www.iso.org/standard/77740.html |
| C105-R06 | 입경별 발생·유입·재순환 여과·침착을 보존식으로 결합하고 국소 환기 효과 보정 | 이론·실험 | https://eprints.gla.ac.uk/121682/ ; https://eprints.gla.ac.uk/100819/ ; https://www.iso.org/standard/66331.html |
| C105-R07 | 크기별 입자 카운트와 샘플 체적·위치·운전 상태·검교정 이력 기록 | 표준 | https://www.iso.org/standard/14644-1 ; https://committee.iso.org/standard/14644-2 ; https://www.iso.org/standard/58073.html ; https://www.iso.org/standard/14644-3 |
| C105-R08 | 입자·풍속·방압·공정배기·열습도 및 회복 제약을 동시에 지켜 풍량 후보를 제한 | 표준·현장 조건부 | https://www.iso.org/standard/66331.html ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC012 ; https://eta-publications.lbl.gov/sites/default/files/lbnl-38869.pdf |
| C105-R09 | 무재실 저감은 별도 모드로 운영하고 오염원·외부 조건·재가동을 검증 | 실측 | https://escholarship.org/uc/item/4gv533dh ; https://doi.org/10.1016/j.buildenv.2020.106861 |
| C105-R10 | RCU·MAU·배기 전력 경계를 분리, 시설 합산에서 중복 계상 금지 | 벤치마킹·회계 제안 | https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf ; https://eta-publications.lbl.gov/sites/default/files/lbnl-4848e.pdf |
| C105-R11 | 동일 청정 서비스에서 kWh/(점유 m³·h), 기간 kWh/m³, SFP를 함께 비교 | 벤치마킹 원칙 + 본 보고서 지표 | https://www.iso.org/standard/66331.html ; https://eta-publications.lbl.gov/sites/default/files/lbnl-3392e.pdf ; https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf |
| C105-R12 | 같은 4 ACH·다른 방 차압의 Case 2/3를 공개 회귀 반례로 고정 | 공개 표 재현, 실제 팬계측 | https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf |
| C105-R13 | 독립 보류 시험에서 전력 오차·청정도·압력·회복·경제성의 사전 계약을 평가 | 검증 절차 제안; 통합 원시 자료 not found | https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC036 ; https://www.iso.org/standard/14644-3 ; https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf |
| C105-R14 | 기존 Modelica Buildings Movers 사용 시 이상적 풍량 제어를 실제 팬 능력으로 오인하지 않음 | 공식 구현 문서 | https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.UsersGuide.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.FlowControlled_m_flow.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Movers.Validation.html |
| C105-R15 | 문헌 수치와 가정·추정치를 구분하여 출처·시험 범위·불확실성·라이선스를 기록 | 실측 자료의 제한 및 구현 제안 | https://eta-publications.lbl.gov/sites/default/files/lbnl-61684.pdf ; https://pure.tue.nl/ws/files/149381193/1_s2.0_S0360132320302201_main.pdf ; https://ntrs.nasa.gov/citations/20210011198 |
