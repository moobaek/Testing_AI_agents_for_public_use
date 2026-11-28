---
id: P02-webgpt-practice
question_id: P02
domain: common-engine
source: webgpt-practice
title: 배관망 — 가까이 붙은 엘보의 상호작용 · 임의 3차원 배관 · 변하는 유체 물성
origin: 공통 엔진 남은 작업 — 미지의 3차원 배관망 · 근접 엘보 상호작용 · 가변 유체 물성
---
# P02 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 임의 3차원 배관망의 1차원 해석: 현장 설계, 시험 표준과 상용 해석기의 구현 관행

조사 기준일: 2026-11-29. 조사 범위는 산업 공조·가열·건조 루프의 단상 습공기 및 일반 배관망의 시스템 수준 해석이다. 액체 배관 자료는 상사성과 형상 범위를 따로 확인하는 비교 근거로만 사용한다. 진공·초크·액적 수송·상변화·급격한 압력파를 동일한 비압축 K 모델로 처리한다는 가정은 하지 않는다.

기존 종합 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P02/webgpt.md 를 GitHub 플러그인으로 직접 읽었다. 이미 수록된 Hardy Cross, EPANET, Rahmeyer/CIBSE, Crane/TRANSFORM, ASHRAE 심리측정 및 ROM 일반론을 반복하는 대신, 실제 도구의 구현 조건, 설계 지침, ASHRAE 연구 프로젝트의 별도 실험 자료, 현장 계측과 합격 계약을 중심으로 조사했다. 필요한 공통 기초와 기존 자료의 적용 범위만 교차 참조한다.

판정 표기: **확립** = 물리적 보존식 또는 확인된 표준의 범위; **실무** = 특정 핸드북·벤더 구현 또는 설계 관행; **실험 한정** = 명시된 실험의 형상·조건에서 관측된 결과; **제안** = 우리 프로젝트의 구현/검증 정책이며 표준의 요구 수치가 아님; **not found** = 조사 중 접근 가능한 근거에서 확인하지 못함. 표준 전문이 유료인 경우 공개 범위 설명만 검토했으며 준수 인증을 주장하지 않는다.

## 1. 결론: CAD의 3차원 자유도보다 중요한 것은 손실 모델의 근거와 설치 상태다

현장 해석기는 이미 3차원 배관을 전부 CFD 격자로 변환하지 않고 시스템 네트워크로 푼다. 다만 손실을 무조건 합산하지도 않는다. 예컨대 AFT Fathom 13은 단순/상세 티, 형상별 굽힘, 사용자 저항곡선 등을 구분하고, 상세 티가 네트워크 전체 수렴을 어렵게 할 수 있음을 문서화한다. Siemens Simcenter는 특수 부품의 CFD 특성화와 국소 1D–3D 연성을 별도 기능으로 제공한다. 이는 기능의 존재에 대한 벤더 근거이며 정확도 보증이나 독립 비교시험은 아니다. 출처: https://docs.aft.com/fathom13/TeeWyeLossModel.html ; https://docs.aft.com/fathom13/BendPropertiesWindow.html ; https://www.siemens.com/en-us/products/simcenter/simulation-test/system-integration/

우리 엔진에 대한 핵심 제안은 네 가지다.

1. 기존 고정 질량유량 조건(프로젝트 검증 기록의 10 g/s)은 재현 시험으로 남기되, 실제 운전점은 팬/펌프 성능곡선 및 네트워크 저항의 연립 해로 결정하도록 확장한다.
2. 배관 중심선뿐 아니라 관 단면, 곡률, 각도, 연속 곡관의 상대 평면과 순서, 스페이서, 접속부 형상과 압력 기준을 보존한다. 표준 모델의 범위 안이면 1D, 범위 밖이면 보정된 클러스터 맵, 실측 또는 CFD로 분기한다.
3. 재사용하는 Modelica 모델이 실제로 무엇을 생략하는지 확인한다. 특히 Buildings.Media.Air는 압력과 온도 계산을 분리해 가열만으로 밀도가 바뀌는 효과를 없앤다. Buildings의 고정 저항 모델도 실제 물성·형상 의존 손실 모델과 같지 않다.
4. 실측과 독립 검증을 별도 산출물로 관리한다. 형상을 해석할 수 있다는 사실과 예측 압력손실·분기유량이 허용오차를 통과했다는 사실을 분리한다.

근거: https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch21/F25_Ch21_si.aspx ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Air.html ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_FixedResistances.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009

## 2. 표준·핸드북의 역할 분담

| 문서/기관 (판 또는 연도) | 실제 역할 | 우리 엔진에 적용할 항목 | 하지 않는 주장 |
|---|---|---|---|
| ANSI/ASHRAE 120-2022, Method of Testing to Determine Flow Resistance of HVAC Ducts and Fittings | 공조 덕트와 관이음쇠의 실험실 유동저항 시험; 관 길이당 손실과 국소 손실계수 | K 측정 경계, 속도압, 기준 유량, 시험 조건 기록 | 이 표준의 존재가 모든 형상 K를 제공하거나 데이터 해석의 정답을 규정한다는 주장 |
| ASHRAE Handbook—Fundamentals 2025, Ch. 21 Duct Design, §3.2; Ch. 22 Pipe and Tube Design, Losses in Multiple Fittings | 덕트/관 설계와 손실계수 사용법, 배관 다중 피팅 사례 | 속도압 기준 단면, 피팅 계수, 실제 조합 보정 | 액체관 실험을 건조 공기 덕트에 무조건 전용 |
| AMCA Publication 201-23, Fans and Systems | 설치 팬의 시스템 효과 및 SEF | 팬 입·출구의 장애물, 선회, 유입 프로파일, 설치 보정 | 일반 엘보 쌍 전체에 적용할 범용 간격 규칙 |
| ISO 5801:2017, 3판 (2025년 개정 1 존재) | 표준 시험 유로에서 팬 성능 평가, 측정불확도 및 제한된 성능 환산 | 팬 곡선의 시험 상태, 회전수, 기체 및 환산 조건 | 설치 상태에서 동일 성능이 자동 보장된다는 주장 |
| ISO 3966:2025, 4판 | 피토 정압관을 활용한 속도-면적법 유량 측정; 정상·충만 유동, 거의 일정한 밀도 또는 Ma ≤ 0.25 등의 조건 | 단면 횡단 측정과 유량적분의 측정계획 | 모든 배관 1D 모델의 Mach 한계가 0.25라는 주장 |
| ANSI/ASHRAE 111-2024 | 공조/수계 설비 현장 측정·시험·조정·밸런싱(TAB), 성능 보고 | 설치 후 실제 분기 유량, 온도, 차압 확인 | 공장 건조설비 자체의 합격 공차를 규정한다는 주장 |
| ASME V&V 20-2009 (R2021) | CFD/열전달에서 명시한 검증점과 검증 변수의 계산-실험 정확도 평가 | 독립 데이터, 불확도, 검증점과 범위 구분 | 미시험 형상 전체에 대한 오차 보증 |
| FMI 3.0.2 | 모델 인터페이스 및 상태 저장/복원 능력 명시 | FMU capability, 연성 재실행 | FMU라면 전부 상태 복원 가능하다는 주장 |

표의 행별 출처:
- ASHRAE 120-2022: https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes
- ASHRAE 2025 Fundamentals: https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch21/F25_Ch21_si.aspx ; https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch22/F25_Ch22_ip.aspx
- AMCA 201-23: https://www.amca.org/publish/publications-and-standards/amca-publications/publication-201-02-%28r2011%29-fans-and-systems.html
- ISO 5801: https://www.iso.org/standard/56517.html ; 개정 현황 https://www.iso.org/standard/91904.html
- ISO 3966: https://committee.iso.org/standard/86000.html
- ASHRAE 111-2024: https://webstore.ansi.org/standards/ashrae/ansiashrae1112024
- ASME V&V 20: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009
- FMI 3.0.2: https://fmi-standard.org/docs/3.0.2/

SEMI, VDA, SAE, ASTM, IEC 중 임의의 3D 습공기 배관망에서 연속 굽힘과 다중 티 손실을 범용적으로 결정하는 단일 표준은 **not found**. 공정별 안전·설비·제어 표준까지 이 목록이 완전하다는 뜻은 아니다. VDI는 아래 MSL 열전달 구현에서 구체적으로 다룬다.

## 3. 가까운 엘보: 현장 데이터와 기존 모델의 오차

### 3.1 실무에서 사용하는 손실계수의 계약

비압축 근사에서 단면 평균속도 V[m/s], 밀도 ρ[kg/m³], 속도압 q_v[Pa], 총압 p_t[Pa], 총압손실 Δp_t[Pa]에 대해

$$q_v=\rho V^2/2,\qquad K=\Delta p_t/q_{v,\mathrm{ref}}.$$

$$\Delta p_{t,\mathrm{straight}}=f_D(L/D)\rho V^2/2.$$

K와 Darcy 마찰계수 f_D는 무차원, L과 관 내경 D는 m이다. 동일한 수평·동일 단면이고 충분히 안정된 속도분포라면 정압차로부터 손실을 구할 수 있지만, 면적/높이/속도분포가 다른 단면은 별도의 총압 및 위치에너지 보정이 필요하다. 비균일 단면의 기계적 에너지 수지에는 운동에너지 보정계수 α를 명시한다. 동일 밀도에서 다른 기준면의 K를 환산하려면

$$K_{\mathrm{new}}=K_{\mathrm{old}}(V_{\mathrm{old}}/V_{\mathrm{new}})^2.$$

출처: ASHRAE Fundamentals 2025, Ch.21 §3.2, eq.(29)–(30) https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch21/F25_Ch21_si.aspx ; NIST TN 2294 §2 https://doi.org/10.6028/NIST.TN.2294

**제안:** 동일 기준 단면에서 연결 구간의 피팅 순손실을 K_cluster, 독립 합을 K_ind로 정의할 때

$$C_{\mathrm{int}}=K_{\mathrm{cluster}}/K_{\mathrm{ind}},\quad K_{\mathrm{ind}}=\sum K_i.$$

시험 데이터의 손실 경계가 서로 같을 때만 이 비율을 사용한다. 직관 마찰을 이미 제거한 zero-length K에는 직관 마찰을 따로 합하고, 전체 굽힘 길이 마찰이 포함된 total K에는 같은 길이를 중복 합산하지 않는다. 손실 범위는 소스마다 달라진다. C_int가 없는 경우 1로 단정하는 대신 isolated_assumption으로 표시한다.

### 3.2 새로운 산업 연구 근거: ASHRAE RP-1682

ASHRAE의 Duct Design TC 5.2 연구사업 RP-1682(2016년 완료)는 덕트 피팅 손실 CFD가 시험값의 15% 이내에 들어오도록 모델을 확인하는 사업이었다. 이것은 특정 연구의 목표이지 15%의 범용 산업 허용오차가 아니다. 사업 개요: https://www.ashrae.org/File%20Library/Technical%20Resources/Research/WEB-2016-2017-Completed-Research-Projects.pdf

Mohammad Salehi, Stephen Idem, Ahmad K. Sleiti (2017), Science and Technology for the Built Environment, 23(7), 1132–1141, Experimental determination and computational fluid dynamics predictions of pressure loss in close-coupled elbows (RP-1682). DOI https://doi.org/10.1080/23744731.2016.1268904 ; 저자 공개 원문 https://www.researchgate.net/publication/312052489_Experimental_determination_and_computational_fluid_dynamics_predictions_of_pressure_loss_in_close-coupled_elbows_RP-1682

**실험 한정:** ASHRAE 120-2015에 따른 공기 실험으로, 90° 원형 아연도금 5-gore 엘보(분할 제작), R/D=1.5, 공칭 D=305 mm 및 기존 203 mm 데이터가 대상이다. 305 mm 단일 엘보의 표 3 측정값은 C=0.115, 보고된 불확도 항 ΔC=0.025이다. 반면 논문이 인용한 2015 ASHRAE DFDB의 값은 0.18이다. 현재 DFDB의 동일 엔트리 값은 not found. 표 2의 직관 상대거칠기는 0.0005이다. L_int는 논문의 엘보 중심점 간 거리로, 출구 접선면에서 다음 입구 접선면까지의 직관 길이 x와 다르다.

다음은 해당 원문의 표 3~5에서 대표 조건만 골라 비교한 것이다. K_pair=원문의 2C, K_ind=2×0.115=0.230으로 동일한 단일 엘보 실측값을 기준으로 삼았다. 아래 C_int와 오차는 문헌 수치로부터 이 보고서에서 계산한 값이며 별도 실험 결과가 아니다.

| 중심점 거리 L_int/D | Z형 K_pair | U형 K_pair | Z형 C_int | U형 C_int | Z형 독립합 오차 | U형 독립합 오차 |
|---:|---:|---:|---:|---:|---:|---:|
| 2.36 | 0.257 | 0.174 | 1.117 | 0.757 | -10.5% | +32.2% |
| 6.40 | 0.243 | 0.198 | 1.057 | 0.861 | -5.3% | +16.2% |
| 12.40 | 0.222 | 0.225 | 0.965 | 0.978 | +3.6% | +2.2% |

오차는 (K_ind-K_pair)/K_pair×100[%]로 계산했다. K가 무차원임에 유의한다. 특히 첫 조건의 보고된 Δ(2C)는 Z 0.061, U 0.059이며 마지막 조건은 Z 0.063, U 0.064이다. 따라서 중앙값의 차이와 통계적 유의성을 구별해야 한다. 불확도 수준을 무시하고 개별 행의 정밀도를 과신할 수 없다. 0.18/0.115−1=56.5%라는 차이 역시 계수 중앙값 비교이지 모든 DFDB 값의 과대평가율은 아니다. 출처: 위 Salehi et al. 2017, 표 3~5 및 Discussion/Conclusions.

논문의 eq.(15)~(18)은 시험 형상 전용 피팅 맵의 예로 활용할 수 있다. s=L_int/D, K_pair=2C이고 모든 계수는 무차원이다.

| 공칭 지름 | 배열 | K_pair(s) | R² |
|---|---|---|---:|
| 305 mm | Z | 0.282 s^(-0.107) | 0.800 |
| 305 mm | U | 0.157 s^(0.127) | 0.878 |
| 203 mm | Z | 0.488 s^(-0.121) | 0.990 |
| 203 mm | U | 0.288 s^(0.083) | 0.970 |

305 mm의 관측된 s 범위는 표 4~5에서 2.36~12.40이다. 203 mm 회귀식의 정확한 최소/최대 실험 범위는 본 조사에서 not found; 원 RP-1682 데이터 확인 후에만 활성화한다. 305 mm Z형 3.78 m 조건의 표 7에는 Re 약 1.60×10^5~5.54×10^5인 비교점들이 존재하지만, 이는 그 조건의 관측 범위이지 회귀식 전체의 인증된 Re 범위가 아니다. 전체 압력실험의 공통 Re 유효범위는 not found. 멱함수를 s=0이나 무한거리까지 연장해서는 안 된다. 특히 원문 초록과 상세 본문에는 Z/U의 거리 증가에 따른 변화 방향 서술이 서로 반대로 나타난다. 여기서는 상세 표와 식, 결론을 우선했다. 출처: https://doi.org/10.1080/23744731.2016.1268904 ; https://www.researchgate.net/publication/312052489_Experimental_determination_and_computational_fluid_dynamics_predictions_of_pressure_loss_in_close-coupled_elbows_RP-1682

### 3.3 비평면 배열: 핸드북과 산업 계산 도구의 선택 기준

| 소스 | 적용 대상과 확인 범위 | 데이터/구현 상태 |
|---|---|---|
| W. J. Rahmeyer (2002), ASHRAE Transactions 108(1), Pressure loss coefficients for close-coupled pipe ells, RP-1035; ASHRAE 2025 Fundamentals Ch.22 | 물, 약 51 mm 나사형 및 102 mm 용접형 짧은 반경 엘보, U/Z/torsional/swing 배열 | ASHRAE 그림 1–3의 조합/거리별 비율; 기존 P02가 CIBSE Guide C (2007) 표 4.22의 수치를 정리. out-of-plane의 수치 예는 아래 참조. 정확한 원 시험 Re 구간은 not found |
| D.S. Miller, Internal Flow Systems, 2판 (1990), eq.10.1, figs.10.3–10.4 | HydrauCalc 벤더가 별도의 동일 평면 U와 수직 두 평면 S 모델로 구현. 일정 원형 단면·안정된 상류유동 전제 | 그림 10.3의 비평면 수치 배열 전체는 not found; 검증된 라이선스 원문으로 채울 것 |
| I.E. Idelchik, Handbook of Hydraulic Resistance, 3판(1994), 4판(2007) | 단일 굽힘/조합, 형상별 도표; 기존 P02의 벤더 재현 범위와 별도 확인 필요 | 원본의 임의 상대평면 각도-간격-Re 보정맵은 not found |
| D.C. Rennels & H.M. Hudson, Pipe Flow (Wiley, 2012), Ch.15 pp.163–175, Ch.16 pp.177–200; D. Rennels의 2022 Ch.15 | 굽힘 각·반경, 용접·마이터·코일에 대한 반경/각도 모델 | 공개 출판사 개요 확인. 독립 굽힘 모델만으로 임의 연속 굽힘 보정 불가; 전체 다중 굽힘 보정표 not found |
| Crane TP-410; AFT 문서가 참조하는 1988판 A-29 | 난류 단일 표준 굽힘, 곡률별 설계 계수 | 현행 TP-410의 3D 연속 엘보 독립성/보정표 not found |
| ASHRAE Duct Fitting Database | 덕트 형상별 시험 계수 | 공식 구독형 DB. RP-1682 논문에 재인용된 특정 2015값 외에 현재 전체 보정표 not found |

소스: https://iifiir.org/en/fridoc/pressure-loss-coefficients-for-close-coupled-pipe-ells-20111 ; https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch22/F25_Ch22_ip.aspx ; https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20S%20%282%20plans%29%20-%20Section%20circulaire/MILLER%20-%20EN.htm ; https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20U%20%281%20plan%29%20-%20Section%20circulaire/MILLER%20-%20EN.htm ; https://docs.aft.com/fathom/K-Factor-Loss-Model.html ; https://onlinelibrary.wiley.com/doi/book/10.1002/9781118275276 ; https://onlinelibrary.wiley.com/doi/10.1002/9781119756460.ch15 ; https://tp410.com/ ; https://www.ashrae.org/technical-resources/bookstore/duct-fitting-database

기존 P02가 인용한 CIBSE Guide C (2007), Table 4.22의 out-of-plane C_int는 51 mm에서 L/D=0,5,10,20일 때 0.87,0.88,0.97,1.00, 102 mm에서는 0.73,0.90,0.97,0.99였다. 102 mm, L/D=0에서 독립합의 실제 대비 오차는 +37.0%이다. 이는 기존 보고서 수치의 재인용이며 이번 조사에서 새 원표를 독립 추출한 것이 아니다. 2025 ASHRAE Handbook Ch.22는 이 액체관 시험 계열에서 독립합이 보수적이었다고 설명하지만, §3.2의 공기 덕트와 RP-1682 결과를 함께 보아야 한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P02/webgpt.md ; https://s3.amazonaws.com/fonteva-customer-media/00D8E0000008w4FUAQ/Guide%20C%202007%20b.pdf ; https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch22/F25_Ch22_ip.aspx

**제안:** U/Z/수직 비평면 쌍을 서로 다른 엔티티로 관리한다. 흐름 방향의 접선 벡터 t1,t2,t3로 각 굽힘 법선을 n1=normalize(t1×t2), n2=normalize(t2×t3)로 두고, 굽힘 사이의 상대 방향을

$$\phi=\operatorname{atan2}(\mathbf t_2\cdot(\mathbf n_1\times\mathbf n_2),\,\mathbf n_1\cdot\mathbf n_2)$$

로 계산한다. 굽힘이 0°/180°인 특수 형상에서 외적이 소멸할 수 있으므로 CAD 곡면·호의 법선 또는 별도 형상 정보로 대체한다. φ와 U/Z 명명은 소스 그림과 대조해 테스트한다. 3개 이상의 근접 피팅에서 겹치는 두 쌍 보정계수를 무조건 곱하거나 더하지 않는다. 전체 클러스터 실측/CFD가 없는 경우 not found와 불확실성 표식을 유지한다.

### 3.4 팬 시스템 효과: 건조 루프에서 특히 중요한 현장 변수

AMCA International, Mitigating System Effect to Optimize Fan Performance and Efficiency (2024, inMotion), https://www.amca.org/educate/articles-and-technical-papers/amca-inmotion-articles/mitigating-system-effect-to-optimize-fan-performance-and-efficiency.html 는 유입 선회와 설치 위치가 팬 성능을 저하시킬 수 있음을 설명한다. 출구 유속 약 13 m/s 이하에서 유효 직관 길이 최소 2.5D, 약 5 m/s 증가마다 1D 추가라는 지침을 제시한다. 이는 팬 출구에 관한 경험칙이지 엘보 쌍의 보정식이 아니다. AMCA Publication 201-23은 시스템 효과 계수(SEF)를 별도로 다룬다. https://www.amca.org/publish/publications-and-standards/amca-publications/publication-201-02-%28r2011%29-fans-and-systems.html

실무 운전점을 표현하는 제안식:

$$\Delta p_{t,\mathrm{fan}}(Q,N,\rho)=\Delta p_{t,\mathrm{loop}}(Q,T,W,\mathrm{valves})+\Delta p_{\mathrm{SE}}.$$

$$P_{\mathrm{shaft}}=Q\Delta p_{t,\mathrm{fan}}/\eta.$$

Q는 체적유량[m³/s], N은 회전수[rev/s 또는 rpm; 메타데이터로 통일], η는 해당 조건의 팬 총압 기준 효율, P는 W이다. SEF가 이미 팬 설치 성능곡선에 포함된 경우 두 번 더하지 않는다. ISO 5801:2017 표준 시험 곡선과 실제 설치 측정 곡선을 분리한다. https://www.iso.org/standard/56517.html

이로부터 기존처럼 총 질량유량을 강제로 유지하면 필요한 압력·팬 소비동력의 차이는 보일 수 있으나, 설치 팬의 실제 유량 저하를 확인할 수 없다는 모델링 결론을 얻는다. 팬 종류별 허용 선회각이나 임의 3D 네트워크에 공통인 SEF 값은 not found.

## 4. 단일 굽힘: 실무에서 바로 선택할 수 있는 계수 형태

### 4.1 AFT Fathom 13의 Crane 난류 계수

AFT Fathom 13, Bend Loss Model, 표 1~3은 Crane TP-410 (1988), A-29를 인용한다. 90° 매끄러운 플랜지형 엘보에서 K=a(R/D)f_T이다. f_T는 Crane 방식의 관 호칭경 기반 난류 마찰계수(무차원)이고, 항상 해당 유량의 실제 Darcy f_D와 동일하다고 취급하지 않는다. 아래 대표점은 표 1~3에서 발췌했다.

| R/D (90° smooth flanged) | a=K/f_T | 2인치 f_T=0.019에서 K (계산) |
|---:|---:|---:|
| 1 | 20 | 0.380 |
| 1.5 | 14 | 0.266 |
| 2 또는 3 | 12 | 0.228 |
| 6 | 17 | 0.323 |
| 10 | 30 | 0.570 |
| 20 | 50 | 0.950 |

f_T의 표 범위는 호칭 1/2인치 0.027~18–24인치 0.012이다. 동일 2인치라도 마이터형은 별도 곡선이 필요하다. 표 3의 마이터 방향변경각 μ=30°,45°,90°에서는 각각 K/f_T=8,15,60이다. 이 표는 특정 Crane 구판을 구현한 벤더 문서에서 취한 것이며 현행 Crane판의 수치 동일성이나 다른 형상, 층류에 적용한다는 근거는 not found. 벤더가 수치 임계 Re를 공개하지 않으므로 난류라는 조건 외의 정확한 Re 하한도 not found. 출처: https://docs.aft.com/fathom13/BendLossModel.html

0~180° 비직각 굽힘을 위한 별도 옵션과 R/D<1에서 Miller Class 2(Re 의존성 포함) 계산도 있다. 모든 굽힘 K를 각도에 비례해 축소하지 말 것. 이 벤더 버전은 현재 최신 버전이 아님을 명시한다. 출처: https://docs.aft.com/fathom13/BendPropertiesWindow.html ; https://docs.aft.com/fathom13/BendLossModel.html

### 4.2 Modelica Standard Library에서 확인한 실제 유효범위

MSL 4.0.0의 Modelica.Fluid.Dissipation.Utilities.SharedDocumentation.PressureLoss.Bend.dp_curvedOverall 문서는 Idelchik (3판, 2006 재출판), p.357 diagram 6-1 및 Miller를 참조한다. 적용 제한: 일정 원형 단면, 비압축·단상, 0.5≤R/D≤3, 문서에 기재된 굽힘 축 길이/직경≥10, 굽힘각≤180°. 마지막 두 길이·각 조건은 통상적인 단일 원호(길이 Rθ)에서 동시에 충족하기 곤란할 수 있으므로 원 도표와 실제 코드의 변수 정의를 다시 확인해야 한다. 이를 임의로 완화하지 않는다.

공개 구현 설명의 Reynolds 보정 예:
- 층류: ζ_LOC=A2/Re+A1B1C1.
- 천이: 매끄러운 보간.
- 4×10^4~3×10^5: ζ_LOC=k_Re A1B1C1.
- Re≥3×10^5: ζ_LOC=A1B1C1.

| R/D 조건 | 문서의 k_Re |
|---|---|
| 0.50<R/D<0.55 | 1+4400/Re |
| 0.55≤R/D<0.70 | 5.45/Re^0.118 |
| 0.70≤R/D<3.00 | 11.5/Re^0.19 |

A1(방향변경각), A2(층류), B1(상대곡률), C1(단면 형상; 원형에서는 1)은 무차원이다. Re=ρVD/μ, μ는 Pa·s. 총손실에는 거칠기·마찰 보정 CF를 적용한다. 문서의 조건을 통과한 경우에만 사용할 후보이고, 경계값 접속의 연속성과 실제 코드의 제한은 확인이 더 필요하다. 이 조건이 여러 엘보의 상호작용을 해결하지는 않는다. 출처: https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.Dissipation.Utilities.SharedDocumentation.PressureLoss.Bend.dp_curvedOverall.html

MSL에는 마이터형(각진) 굽힘의 별도 모델도 있다. 문서는 문헌 간 손실 차이가 크고 대략적인 유동범위를 포괄한다고 명시한다. 출처: https://doc.modelica.org/om/Modelica.Fluid.Dissipation.Utilities.SharedDocumentation.PressureLoss.Bend.dp_edgedOverall.html

**제안:** 동일 CAD 굽힘마다 crane_turbulent, miller_class2, msl_curved, measured, cluster_map을 후보로 등록하되 각 모델의 적용조건이 일치할 때만 선택한다. CAD에 표시된 호칭경과 실제 내경, 곡률반경과 내측반경, 각진 접합 및 분할 제작 여부를 구분하고, 무차원 K의 출처별 차이를 불확실성으로 보여 준다.

## 5. 티와 매니폴드: 현장 해석기가 실제 처리하는 네 가지 흐름 방향

AFT Fathom 13은 사용자 지정 포트 이름을 실제 유량 방향과 분리한다. 실제 방향을 기반으로 헤더에서 측면으로 분기, 측면에서 헤더로 합류, 측면에서 양쪽 헤더로 분할, 양쪽 헤더에서 측면으로 합류하는 네 종류를 구별한다. 마지막 두 종류는 Miller의 90° 데이터에서 가져오므로 비직각 wye에서 동일하게 쓸 수 있다는 근거는 없다. 상용 도구도 일부 자료 부족을 추정·보간·각도 제한으로 처리한다. 출처: https://docs.aft.com/fathom13/TeeWyeLossModel.html

| 티 모델 | 형상 제한 (AFT 문서) | 소스 핸드북의 위치 |
|---|---|---|
| Sharp Tee | 모서리 r/D=0, 같은 헤더 면적, 측면 면적은 헤더 이하 | Idelchik 4판(2007) pp.523,525, diagrams 7-18,7-20; 합류 pp.501–504 |
| Rounded Tee | r/D=0.1, 위와 같은 면적 조건 | Idelchik pp.531–533, 511–515 |
| Area Change Tee | 날카로운 모서리, 해당 배열에서 두 포트 단면적의 합이 세 번째와 같음 | Idelchik pp.524,526–527,505–509 |
| Symmetric Wye | 대칭·날카로운 모서리, 지정된 면적합 조건 | Idelchik p.545, diag.7-30 |
| 측면 유입/측면 유출 | Miller의 90° 배관 데이터 | Miller 2판 pp.315,323 등, AFT 문서 표1; 일부 추정 포함 |

전체 계수값은 인용된 원서의 도표를 취득해야 한다. 정확한 도표별 Re 범위는 not found. 면적 제한 위반 시 AFT가 속도비 환산으로 결과를 반환할 수 있으나 원래 상관식 범위 밖이라는 추가 불확실성을 명시한다. 계산 가능과 검증됨의 구별이 여기서도 필요하다. 출처: https://docs.aft.com/fathom13/TeeWyeLossModel.html

### 5.1 유량비와 계수

비압축 공통밀도일 때 결합 포트를 c, 직진 st, 측면 s로 놓으면

$$Q_c=Q_s+Q_{st},\quad q=Q_s/Q_c,\quad a=A_s/A_c,\quad V_s/V_c=q/a.$$

Q는 m³/s, A는 m², q와 a는 무차원이다. 분기와 합류의 총압 경로를 각각 두 개의 독립 잔차로 둔다. 예를 들어 분기에서는

$$p_{t,c}-p_{t,s}=K_{c,s}(q,a,\theta,r/D,Re)q_{v,c},$$

$$p_{t,c}-p_{t,st}=K_{c,st}(q,a,\theta,r/D,Re)q_{v,c}.$$

기존 P02가 조사한 Crane TP-410 2009 기반 TRANSFORM 공개 구현은 dividing-run K=Mq² (M은 영역별 계수) 등과 combining-run 90°의 K=1.55q−q²를 제공한다. 이들은 결합 포트의 속도압을 기준으로 하는 무차원 계수로, 다른 출처의 티 또는 반대 흐름 방향에 적용하지 않는다. 최신판 M 및 기타 계수 원표의 전체 범위는 not found. 소스: https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runDiverging_Crane.html ; https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.ClosureRelations.PressureLoss.Functions.Tees.K_runConverging_Crane.html

AFT는 Miller (1990) Fig.13.23 p.319에 직진 분기 경로의 K가 음수가 되는 유량비 약 0.1~0.4 사례가 있다고 명시한다. 합류 측면의 음수 사례는 Miller Fig.13.10 p.311 및 Idelchik 3판 diagrams 7-1~7-9를 지목한다. 이는 모든 티의 q=0.1~0.4가 음수라는 뜻이 아니며, 정확한 음수 K 최솟값과 해당 형상·Re의 원도표는 not found. 출처: https://docs.aft.com/fathom13/TeeWyeLossModel.html

**확립된 보존식에서 유도한 검증 제안:** 동일 밀도/높이, 충분히 정의된 총압과 정상 수동 티에 대해 전체 기계적 에너지 소산은

$$\dot E_{\mathrm{loss}}=\sum_{\mathrm{in}}Q_i p_{t,i}-\sum_{\mathrm{out}}Q_j p_{t,j}\ge 0.$$

단위는 W이다. 필요하면 ρgz를 포함하고, 비균일 프로파일은 α를 포함한다. 위 분기 식이라면 Q_c q_v,c[(1−q)K_c,st+qK_c,s]≥0이다. 경로별 음수를 clamp하는 대신 전체 소산을 검사한다. 서로 다른 밀도, 열교환, 반응, 압축성의 경우 이 비압축 단순 소산식의 그대로 사용은 금지하고 질량·에너지 및 엔트로피 수지를 이용한다. 출처 및 물리 근거: https://docs.aft.com/fathom13/TeeWyeLossModel.html ; https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch21/F25_Ch21_si.aspx

### 5.2 매니폴드에서 마지막 분기가 먼저 분기보다 클 수 있다

AFT 문서는 상세 티의 방향 전환 저항이 직진 저항보다 높을 경우 헤더 하류의 분기 유량이 더 클 수 있는 예를 제시한다. 무손실 티 모델의 경우와 결과의 순서가 바뀔 수 있으며, 실제 결과는 말단 압력·저항·배관 전체 형상에 의존한다. 일반 매니폴드에서 상류가 항상 많거나 항상 적다는 규칙은 없다. 출처: https://docs.aft.com/fathom13/TeeWyeLossModel.html (Larger Branching Flows Down a Header, Figs.3–4).

설계/운영 측정 항목은 Q_i 및 총량뿐 아니라 분기별 이용 목적에 맞는 열량/수분제거량이다. 예를 들어 목표 분기 유량 Q_i*가 정해진 경우

$$e_i=(Q_i-Q_i^*)/Q_i^*,\qquad E_{\max}=\max_i|e_i|$$

을 쓸 수 있다. 목표가 0이면 상대오차가 정의되지 않으므로 절대 오차 [m³/s 또는 kg/s]를 사용한다. 이는 프로젝트용 지표 제안이며 규격 합격 한계가 아니다. 현장 TAB 절차의 관련 근거: https://webstore.ansi.org/standards/ashrae/ansiashrae1112024

## 6. 전역 솔버: 수렴한 숫자와 실제로 옳은 해를 구별

### 6.1 설계용 정적 해 및 저유량 수렴

노드–링크 incidence 행렬 B, 부호 있는 체적유량 벡터 Q, 외부 공급/수요 벡터 b[m³/s], 노드 수두 h[m]로 표현한 등밀도 네트워크의 예:

$$BQ=b,\quad B^\mathsf{T}h=\ell(Q).$$

$$\ell_e(Q)=r_e Q_e|Q_e|^{n_e-1}-H_e(Q_e),$$

여기서 r_e는 m/(m³/s)^{n_e}, n_e는 지수, H_e는 팬/펌프 수두[m]이다. 티는 다른 링크 흐름에도 의존하므로 일반적으로 ℓ_e(Q)이며 Jacobian의 비대각 성분을 무시할 수 없다. 기체의 밀도가 달라지면 노드 질량유량을 쓰고 압력/엔탈피 잔차로 바꾼다.

Hardy Cross (1936), Analysis of flow in networks of conduits or conductors, University of Illinois Engineering Experiment Station Bulletin 286, https://www.ideals.illinois.edu/items/4876/bitstreams/19082/data.pdf 의 루프 보정법은 초기 분배의 연속성을 유지하며 수두 합을 제거한다. 단순 루프에서 모든 유량이 Q|Q| 법칙이고 계수가 상수일 때 Newton 보정은 ΔQ_loop=−Σℓ_signed/Σ(2r|Q|)이다. 유량비 의존 티와 압력경계, 가변물성에서는 그대로 쓰기 어렵다.

EPA EPANET 2.2 User Manual Ch.12의 Global Gradient Algorithm은 노드 수두와 링크 유량에 대한 Newton 계열 해법으로 수두 선형계 및 유량 갱신을 수행한다. https://usepa.github.io/EPANET2.2/12_analysis_algorithms.html . 우리 프로젝트가 EPANET를 습공기·열/종 연성 솔버로 전용한다는 뜻이 아니라, 독립 등밀도 네트워크 회귀시험 및 잔차 검사에 이용할 수 있다는 제안이다.

실제 상용 해석기에서는 AFT Fathom 13의 상세 티 결합으로 분기 형태가 반복 변경되거나 다른 티 손실을 계속 재계산하여 수렴하지 않는 문제가 보고되어 있다. 벤더 지침은 (1) 연결 포트 배치 확인, (2) 별도 시나리오에서 무손실 티로 바꾸어 문제 위치 격리, (3) 절대/상대 수렴공차 병용과 지나치게 느슨한 공차 회피이다. 출처: https://docs.aft.com/fathom13/TeeWyeJunctionComplexity.html

제안하는 수치 단계:
- 등밀도 직관 + 단순 티에서 먼저 초기값을 구한다.
- 상세 티와 상호작용을 λ=0→1로 점진적으로 활성화한다(continuation).
- 낮은 유량은 층류 관계로 전환하고, zero-flow 인근 미분가능 압력-유량 곡선을 이용한다.
- 현재 iterate의 유동 방향 및 coefficient map을 추적한다. 동일 두 상태 간 반복 전환이면 미수렴으로 기록한다.
- 전체 잔차가 작아야 하며 단순화한 모델이 수렴했다는 이유로 최종 상세 해를 성공 처리하지 않는다.

연속화 예시는

$$\Delta p=R_1\dot m+R_2\dot m\sqrt{\dot m^2+\dot m_\epsilon^2}$$

이다. R_1[Pa·s/kg], R_2[Pa·s²/kg²], 정규화 폭 m_epsilon[kg/s]이다. 이는 물리적 층류 저항 또는 정규화의 영향이 적절하게 설정되었는지 검증할 구현 예이지 권고된 보편 공차가 아니다.

### 6.2 Modelica Buildings의 실제 모델 간 차이

Buildings.Fluid.FixedResistances.PressureDrop에서 기본 n=2인 경우

$$\dot m=k\,\operatorname{sgn}(\Delta p)\sqrt{|\Delta p|},\quad k=\dot m_{\mathrm{nom}}/\sqrt{\Delta p_{\mathrm{nom}}}.$$

m_flow_turbulent=deltaM·|m_flow_nominal|, 문서상 deltaM 기본값 0.3. 정규화 영역에서는 유한 기울기의 함수로 대체한다. 고정 k는 nominal 조건의 압력손실 특성화에는 편리하지만 가변밀도·가변 피팅 K를 자동 해결하지 않는다. deltaM=0.3은 벤더 수치 모델의 기본 파라미터이지 물리적 천이 Reynolds 수가 아니다. 출처: https://build.openmodelica.org/Documentation/Buildings%40master.Fluid.FixedResistances.PressureDrop.html

Buildings.Fluid.FixedResistances.Junction은 각 포트의 고정 저항과 선택적 혼합체적을 제공한다. 이를 Idelchik/Miller 방향·유량비 의존 상세 티와 동일한 것으로 보면 안 된다. 출처: https://simulationresearch.lbl.gov/modelica/releases/v14.0.0/help/Buildings_Fluid_FixedResistances.html

Modelica Language Specification, Stream Connectors의 mass flow 양의 부호는 컴포넌트 안으로 들어오는 방향이다. inStream/actualStream을 이용하되 에너지 전달을 계산할 때 실제 질량 플럭스와 곱해 부호를 맞춘다. https://specification.modelica.org/master/stream-connectors.html

MSL DynamicPipe는 저장체적과 운동량 수지를 갖는다. 직접 이어 붙인 압력 상태에서 high-index DAE 문제가 생길 수 있고, 계단 형태 압력경계가 있는 경우 modelStructure를 확인해야 한다. 문서의 예는 nNodes=1, modelStructure=a_v_b이며, 이는 고차 DAE를 피하는 대신 비선형계를 만들 수 있다. 출처: https://doc.modelica.org/om/Modelica.Fluid.Pipes.DynamicPipe.html

### 6.3 시간변화, 재실행 및 저장 복원

**제안:** 준정상 압력해를 매 시점에 계산하는 모델과 유체 질량/에너지/운동량 저장을 적분하는 모델을 구별한다. 대표 시간척도는

$$t_{\mathrm{adv}}=L/|V|,\quad t_{\mathrm{ac}}=L/c,\quad t_{\mathrm{boundary}}=\left|u/(du/dt)\right|$$

(각각 s; c는 음속 m/s, u는 경계 입력)이다. V=0, du/dt=0이면 해당 시간척도 해석을 따로 처리한다. 이 비율이 작다는 이유만으로 정확성을 확정할 수 없고 실제 과도응답 및 제어 목표에 대해 검증해야 한다. 시간척도나 시뮬레이션 간격의 범용 임계값은 not found.

FMI 3.0.2는 canGetAndSetFMUState=true인 경우에만 fmi3GetFMUState 및 fmi3SetFMUState를 제공하며, 직렬화는 별도 canSerializeFMUState가 필요하다. 소스: https://fmi-standard.org/docs/3.0.2/ . 따라서 유체 네트워크를 하나의 FMU로 구성하거나 FMU 간 결합 시 재시도를 위해 모든 연성 상태를 저장할 수 있는지 확인한다. 압력/온도/조성 상태, 팬 제어기의 적분기, 지연 경계, 유량 방향 이력(동적 ROM이 있으면 ROM 상태), 사용한 맵 버전, 외부 입력 이벤트, 수치 초기값을 구분해서 기록한다. Fathom의 수렴 문제와 MSL의 상태 배치 문서에서 직접 도출한 프로젝트 설계 제안이다.

## 7. 습공기 가변 물성: 기존 재사용 모델의 숨은 제한

### 7.1 가장 먼저 확인할 항목

LBL Modelica Buildings의 Buildings.Media.Air 공식 문서에 따르면 해당 모델은 온도와 압력을 분리하고 공기가 포화되지 않는다고 가정하며, 밀도는

$$\rho=\rho_{\mathrm{stp}}p/p_{\mathrm{stp}}$$

로 계산한다. 기준밀도 dStp=1.2 kg/m³로 선언되어 있다. 이 모델로는 같은 압력에서 공기를 가열해도 밀도·체적 변화가 유동 방정식에 그대로 반영되지 않는다. 비열도 일정하게 취급된다. 라이브러리 선택 자체가 목표 모델의 정확도를 결정하는 중요한 단계다. 출처: https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Air.html

MSL 4.0.0 Modelica.Media.Air.MoistAir는 이상기체 습공기의 열역학 모델(190~647 K)을 제공한다. 응결 초과수를 열역학적으로 포함할 수 있지만 액적 크기, 공간 분포와 표면 증발·응결 과정의 수송을 결정하지 않으며, 전달물성 함수는 습도 효과를 생략할 수 있다. 따라서 기존 다공성 제품 모델과 접속하는 경우 기체 물성, 표면 물질전달, 상변화, 액적 수송을 각각 점검한다. 출처: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Media.Air.MoistAir.html

CoolProp HumidAir는 ASHRAE RP-1485(Hermann et al.)의 모델을 구현한 공개 소프트웨어이며 문서의 입력 범위는 p=0.01 kPa~10 MPa, T=−143.15~350°C, W=0~10 kg_water/kg_dry_air이다. 이 범위는 물성 모델 문서의 범위이지 피팅 K나 열·물질전달 상관식의 범위가 아니고 세 변수가 모든 조합으로 가능한 것도 아니다. 출처: https://coolprop.org/fluid_properties/HumidAir.html

| 물성 구현 | 실제 기능·가정 | 제안 용도 |
|---|---|---|
| Buildings.Media.Air | 온도에 따른 밀도변화 생략, 불포화, 단순화된 비열 | 기존 기준판 및 물성 민감도 비교 |
| MSL MoistAir | 190–647 K 이상기체 습공기 열역학 | 가변밀도 후보, 전달물성 구현 별도 감사 |
| CoolProp HAPropsSI | T,p,습도에 따른 열역학 및 μ,k 계산; 문서 범위 확인 | 물성 참조값 회귀검증/자체 closure 검산 |
| MSL ReferenceMoistAir | 별도 상세 모델, 라이브러리 문서상의 143.15~2000 K 온도 범위 | 해당 함수별 제한 확인 후 비교 |

출처: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Media.Air.html ; https://coolprop.org/fluid_properties/HumidAir.html ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Air.html

### 7.2 전달계수와 압력손실 연결

이상 혼합기체, 불포화·저압 근사에서 절대온도 T[K], 절대압 p[Pa], 수증기분압 p_w[Pa], 건공기당 습도비 W, 습공기 총질량 기준 수분분율 X_w에 대해

$$W=0.621945\,p_w/(p-p_w),\quad X_w=W/(1+W),$$

$$v_{da}=(R_{da}T/p)(1+1.6079W),\quad \rho=(1+W)/v_{da}.$$

v_da는 m³/kg_dry_air, R_da는 J/(kg_dry_air·K), X_w는 kg_water/kg_moist_air이다. 건공기 기준 엔탈피와 습공기 기준 엔탈피를 혼동하지 않도록 h_ha=h_da/(1+W)로 변환한다(동일 기준 상태). RH는 비율 0~1이며, p_w/p_ws의 이상적 표현은 비이상 보정이 중요한 조건에서 CoolProp의 enhancement factor 구현을 참조한다. 출처: ASHRAE Fundamentals 2025 Ch.1 https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx ; https://coolprop.org/fluid_properties/HumidAir.html

동일 단면적 A[m²]의 고정 질량유량 m_dot[kg/s]에서는

$$V=\dot m/(\rho A),\quad Re=\dot mD/(\mu A),\quad \Delta p_{\rm fit}=K\dot m^2/(2\rho A^2).$$

고정 체적유량에서는 Δp=KρQ²/(2A²)이다. 그러므로 어느 흐름이 고정되어 있는지 표시하지 않고 상수 밀도 오차를 평가할 수 없다. 예로 불포화·건공기 이상기체, 같은 절대압과 K에서 20°C→80°C로 바뀌면 ρ_80/ρ_20=293.15/353.15=0.8301, 고정 m_dot의 K 손실은 약 20.5% 증가하고 고정 Q는 약 17.0% 감소한다. 이는 이상기체 식의 조건부 계산 예이며 프로젝트 실제 건조 조건이나 실측 결과를 대체하지 않는다. 마찰·K의 Re 변화와 습도 변화는 아직 제외했다. 근거: 위 ASHRAE/CoolProp 및 손실계수 식.

열·물질전달의 일반 표현은

$$Pr=c_p\mu/k,\quad Sc=\mu/(\rho D_{wa}),\quad Nu=hD/k,\quad Sh=k_mD/D_{wa}.$$

여기서 c_p[J/(kg·K)], k[W/(m·K)], D_wa[m²/s], h[W/(m²·K)], k_m[m/s]. 이 형태의 물질전달 플럭스는 j=k_m(ρ_{w,s}−ρ_{w,b}) [kg/(m²·s)]이고 두 농도는 kg_water/m³이다. 건공기 기준 W에 대한 전달계수와 동일하게 사용할 수 없다.

MSL LocalPipeFlowHeatTransfer는 VDI Wärmeatlas 8판(1997)을 출처로 강제대류, 단상 Newtonian, 충분히 발달한 관내 흐름, 층류에서 공간적으로 일정한 벽 온도 조건을 요구하며, 0≤Re≤10^6, 0.6≤Pr≤100, d/L≤1의 범위를 기재한다. 비원형 관의 적용은 난류에 제한되고 D_h=4A/P(젖은 둘레 P[m])를 사용한다. 역류 부근에서 전달계수는 연속이지만 미분계수는 연속이 아닐 수 있다. 출처: https://doc.modelica.org/om/Modelica.Fluid.Pipes.BaseClasses.HeatTransfer.LocalPipeFlowHeatTransfer.html

ASHRAE 2025 Ch.1 표 4의 대기압 물-공기 확산계수는 0°C 22.2×10^−6 m²/s, 50°C 29.5×10^−6 m²/s라는 참조점을 제공한다(기존 P02의 참조를 유지). 출처: https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx . 다공성 제품의 표면 Sh 상관식은 자유 직관과 동일하지 않다. 실제 제품·노즐·배치에서 적용 가능한 독립적인 Sh 계수 범위는 not found.

### 7.3 상수 물성을 허용하는 조건

전 산업 공통의 ΔT, ΔRH, Re 허용 경계 및 상수 물성 오차 한계는 not found. **제안:** 가변물성 기준 모델과 상수물성 후보를 같은 운전점·경계에서 비교한다.

$$S_y=\max_{\boldsymbol z\in\mathcal D}\frac{|y_{\mathrm{const}}(\boldsymbol z)-y_{\mathrm{var}}(\boldsymbol z)|}{\max(|y_{\mathrm{var}}(\boldsymbol z)|,y_{\mathrm{floor}})}.$$

D는 선언한 온도·압력·W·유량·제어 영역, y는 압력손실, 분기 유량, h, k_m, 제품 온도, 잔류수분 등이다. y_floor는 영점 근처 비교를 위한 단위가 동일한 사전 정의 최소 기준이다. 계산값의 허용 한계는 프로젝트 용도와 측정불확도에 따라 사전 확정하고, 예비 수치 선정과 독립 실험의 합격 기준을 혼동하지 않는다. 범위를 벗어나면 reference_property 모드를 해제한다. 출처 및 근거: https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Air.html ; https://coolprop.org/fluid_properties/HumidAir.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009

## 8. 언제 1D를 유지하고 언제 CFD로 갈 것인가

### 8.1 표준/현장 지침의 수치는 그 목적에 한정한다

Ahmad Sleiti, Mohammad Salehi, Stephen Idem (2017), Detailed velocity profiles in close-coupled elbows—Measurements and computational fluid dynamics predictions (RP-1682), Science and Technology for the Built Environment 23(8), 1212–1223, https://doi.org/10.1080/23744731.2017.1285176 .

이 시험은 305 mm, R/D=1.5, 5-gore U/Z형, 엘보 접속면 사이 직관 x=0~3.05 m(약 0~10D), 유속 프로파일 측정 Re=3.3×10^5~3.6×10^5에 한정되었다. 측정에는 5공 방향 속도 프로브를 사용했다. 해당 Z형 조건에서 RSM은 유속 경향을 재현하고 최대 오차 약 15%였으나 해당 LES 구현은 경향 및 크기를 잘 재현하지 못했다고 보고했다. 이 결과를 LES 전반의 열등성 또는 모든 RSM 모델의 신뢰성 보증으로 일반화하지 않는다. 같은 연구사업의 압력손실 논문에서 k-ε enhanced wall treatment가 대체로 15% 이내였다는 결과 또한 해당 조건의 값이다. 즉 압력손실 재현과 국소 속도장 재현은 별도의 검증 목표다. 소스: https://www.tandfonline.com/doi/full/10.1080/23744731.2017.1285176 ; https://doi.org/10.1080/23744731.2016.1268904

| 목표/조건 | 권장 모델 (프로젝트 제안) | 선정 이유 |
|---|---|---|
| 적절히 발달한 흐름의 직관·단일 피팅, 적분량만 필요 | 검증된 1D | 출처에 일치하는 K 및 전달계수 |
| 근접한 U/Z/비평면 피팅, 적분 압력손실이 목표 | 클러스터 K 맵 | 독립 합 가정의 실패를 보정 |
| 팬 입구 선회·분포에 따라 팬 성능 영향 | SEF/설치 곡선, 없으면 실측 또는 CFD 특성화 | 표준 시험 조건과 실제 설치 조건 차이 |
| 복잡한 매니폴드 내 혼합·편류·국부 건조 불균일 | 국소 CFD/다중구역 모델/검증된 ROM | 단일 bulk T,W,Q와 K로는 공간 필드가 없어 판단 불가 |
| 시간변화에 따른 유동장 기억, 재순환·압력파 | 과도 1D 검증 또는 동적 ROM/CFD | 정적 손실 맵만으로 이력 예측할 수 없음 |
| 고압축성, 액적, 응결, 진공 희박유동 | 해당 물리 모델로 별도 경로 | 단상 비압축 K closure 범위를 벗어남 |

근거: https://www.amca.org/publish/publications-and-standards/amca-publications/publication-201-02-%28r2011%29-fans-and-systems.html ; https://doi.org/10.1080/23744731.2017.1285176 ; https://docs.aft.com/arrow/TeeWyeLossModel.html ; https://doc.modelica.org/om/Modelica.Fluid.Pipes.DynamicPipe.html

AFT Arrow(압축성 시스템용 도구) 문서도 티 계수가 기본적으로 비압축 시험에서 얻어진 것이며 압축성에 사용하는 데 불확실성이 있다고 밝힌다. 출처: https://docs.aft.com/arrow/TeeWyeLossModel.html . ISO 3966의 Ma≤0.25는 유량 측정법 조건이다. 임의 엘보의 CFD 강제 조건인 특정 Ma, De(Dean number), swirl number, L/D는 **not found**.

### 8.2 실제 벤더의 하이브리드 접근

Siemens Simcenter System Integration은 3D CFD를 가상 시험대로 이용한 Simulation Based Characterization(SBC) 및 중요 부위의 1D–3D 연성을 별도로 제공한다. 실제 통합 구조의 참고 자료: https://www.siemens.com/en-us/products/simcenter/simulation-test/system-integration/ . 벤더 기능 소개일 뿐 우리 형상에서 보장된 정확도/속도비는 not found.

우리 방식 제안:
- 입력 x=(Re,R_1/D,R_2/D,θ_1,θ_2,L_s/D,φ,ε/D,q,a,T,p,W)와 출력 y=(K_cluster, 필요한 경우 혼합 효율/벽 전달계수)의 명시적 맵을 생성한다.
- 학습/CFD 데이터에는 형상 해시, 격자 수준, 난류/벽 처리, 유입 프로파일, 물성 모델, 시험 단면, 실험 대비 잔차를 함께 저장한다.
- 학습 데이터 범위 내 보간과 범위 밖 외삽을 분리한다. 단순히 각 변수 min/max에 들어 있다고 모든 변수 조합이 검증된 것은 아니다.
- CFD에서 샘플한 K를 다시 시스템 모델에 넣을 때 직관 손실과 에너지 회계의 중복을 제거한다.
- 출력이 총압·유량으로 충분하면 정적 맵, 혼합·와류·열적 기억이 중요하면 동적 저차 모델로 승격한다.
- CFD 역시 측정값과 검증되지 않은 상태에서는 reference_simulation이지 실험적 진실이 아니다.

예시의 저차 상태식(프로젝트 모델 설계 틀, 계수는 not found):

$$\dot{\mathbf a}=\mathbf F(\mathbf a,\mathbf u),\quad K=G_K(\mathbf a,\mathbf u),\quad h=G_h(\mathbf a,\mathbf u).$$

a는 정의한 저차 유동/열 상태, u는 경계 입력이다. 실제 상태와 계수, 유효 시간범위는 실험/CFD 데이터로 정한다. 기존 P02에서 참조한 일반론: C. W. Rowley, S. T. M. Dawson (2017), Annual Review of Fluid Mechanics 49, 387–417, https://www.annualreviews.org/content/journals/10.1146/annurev-fluid-010816-060042 . 검증 정책 근거: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009

## 9. 실험·현장 검증을 위한 계측 설계

### 9.1 NIST의 최근 실무 계측 사례

Lingnan Lin, Natascha S. Milesi-Ferretti, Glen A. Glaeser (2024), Test Facility for Pressure Losses in Plumbing Pipes and Fittings, NIST Technical Note 2294. https://doi.org/10.6028/NIST.TN.2294 ; https://www.nist.gov/publications/test-facility-pressure-losses-plumbing-pipes-and-fittings

NIST 보고서는 소형 현대 배관의 압력손실 근거가 충분하지 않다는 이유로 계측 장치를 구축했다. 대상은 호칭 1/2~1인치 및 물 유속 0.30~4.57 m/s이며, 여러 차압계 범위와 압력 링을 이용해 정압 분포를 측정한다. 시험의 검산으로 3/4인치 Type L 동관에서 마찰계수와 Colebrook 관계의 차이가 ±3% 이내였다고 보고한다. 이 수치는 그 직관 시험의 결과이며 엘보, 습공기, 우리 모델의 정확도 보증이 아니다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=957892 (Abstract, §§2,4,5,6). 본 PDF의 텍스트는 확인했으나 페이지 이미지 호출은 실패했다.

우리 시험에서는 공기 전용 장치의 센서·단면·유량 범위를 따로 정한다. RP-1682처럼 빈 직관 tare 시험, 단일 피팅, 조합 피팅의 차압을 순서대로 측정하면 K와 마찰의 분리를 확인할 수 있다. 평균 차압 1개에 맞춰 f와 K를 동시에 튜닝하지 않는다. 아래는 설계 제안이다.

| 시험 | 최소 기록 변수 | 독립 검증 목표 |
|---|---|---|
| V0 물성 | 절대압 Pa, T K, RH 또는 W, 밀도/참조 물성 | 입력 단위·조성 기준·가변밀도 |
| V1 직관 | L,D,ε, 여러 위치 정압 Pa, Q 또는 m_dot, T,W | f_D(Re,ε/D), 압력선형성 |
| V2 단일 굽힘 | R/D, 각도, 형상/제작 방식, Re, 기준 속도압 | K(Re,R/D,θ), 유입 발달 조건 |
| V3 복합 굽힘 | U/Z/비평면, 접선면 간 길이와 중심점 간 길이, φ | C_int 및 단독 손실과 오차 |
| V4 티 | 3개 포트의 유량, 총압/정압, 단면, 각도, 모서리 | 두 경로 K(q,a), 네 유동 형태, 음의 K와 전체 수지 |
| V5 매니폴드/팬 | 팬 회전수, 총량, 모든 가지 유량, 각 경계압, 팬 전력 | 분기 순위와 설치 운전점 |
| V6 온습도 과도 | 상기 변수 + 입·출구 수분/온도 시계열, 제품 질량/온도 | 동적 에너지·종 수지, 목표 수분 |
| V7 독립 임의 3D 형상 | 사전 선언 범위와 실제 CAD, 보정에 쓰지 않은 형상과 운전 조건 | 블라인드 예측 오차, 범위 밖 감지 |

출처와 설계 근거: https://doi.org/10.6028/NIST.TN.2294 ; https://doi.org/10.1080/23744731.2016.1268904 ; https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes ; https://committee.iso.org/standard/86000.html

압력 손실이 작을 때 계측 오차가 큰 상대오차가 될 수 있다. 측정량의 상관을 무시하고 동일한 ρ,V 기준일 때 K=2Δp/(ρV²)의 선형 오차전파 근사:

$$u_K^2=\left(\frac{2}{\rho V^2}u_{\Delta p}\right)^2+
\left(\frac{K}{\rho}u_\rho\right)^2+
\left(\frac{2K}{V}u_V\right)^2.$$

각 u는 해당 측정량의 표준불확도(같은 SI 단위), u_K는 무차원이다. 상관이 있다면 공분산 항을 포함한다. 저유량 V→0에서는 K 비율 자체가 잘 정의되지 않으므로 압력/유량 절대오차 또는 층류 저항으로 검증한다. 오차전파 원리는 계산식의 미분으로 유도한 것이다. 실제 RP-1682의 tare 보정과 차압 및 유량 측정은 출처 https://doi.org/10.1080/23744731.2016.1268904 (Data reduction, Discussion).

### 9.2 합격 계약: 수렴·검증·승인의 세 층

ASME V&V 20-2009 (R2021)은 지정 검증 변수와 검증점에서 계산과 데이터의 차이를 불확도와 함께 평가하는 접근이며 검증점 밖의 정확도는 자동으로 보증하지 않는다. 출처: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009

우리 프로젝트용 제안(ASME의 직접 지정 식이나 합격선으로 오인 금지):

$$E_i=S_i-D_i,\quad
u_{\mathrm{val},i}=\sqrt{u_{\mathrm{exp},i}^2+u_{\mathrm{num},i}^2+u_{\mathrm{input},i}^2}.$$

S는 동결된 모델 예측값, D는 독립 실측값, 각 u는 서로 독립이라는 가정 아래 같은 단위의 표준불확도이다. 필요한 경우 covariance와 별도 편향 항을 포함한다. k_cov는 정의한 포함계수다. 오차가 불확도와 구별되지 않는 것(|E|≤k_cov u_val)은 목표 용도에 합격했다는 뜻은 아니다. 보수적 프로젝트 판정 예:

$$|E_i|+k_{\mathrm{cov}}u_{\mathrm{val},i}\le \tau_i,$$

여기서 τ_i는 사전에 정하는 실제 용도별 허용오차(Pa, kg/s, K, kg 등). 이것은 제안된 guard band 규칙이며 요구되는 신뢰수준과 불확도 정의는 별도로 정한다. 기존 공통 엔진의 독립 실험 정확도 승인 부재를 고려해 아직 임의의 5%, 10%, 15%를 공식 허용치로 결정하지 않는다. 적절한 범용 τ_i는 not found.

수치 보존식은 다음처럼 별도의 단위 있는 허용차와 정규화 스케일로 판정한다.

$$r_m=\max_n|\sum_i\dot m_{n,i}-dM_n/dt|,\quad
r_p=\max_e|\Delta p_e-\widehat{\Delta p}_e|.$$

$$r_w=\max_n|\sum_i\dot m_{n,i}X_{w,i}+\dot m_{w,\mathrm{src}}-dM_{w,n}/dt|,$$

$$r_H=\max_n|\sum_i\dot m_{n,i}h_{n,i}+\dot Q_n+\dot W_n-dU_n/dt|.$$

각 단위 kg/s, Pa, kg_water/s, W. 질량유입 양수, h와 U는 동일 에너지 기준을 사용하고 필요시 운동·위치에너지 및 압력일을 포함한다. 수치 잔차 스케일은 물리 검증 공차보다 충분히 작게 사전 지정한다. 이때 수치 수렴, 실험 검증, 모델 사용 승인 상태는 별도 값으로 저장한다. 출처 및 원리: https://usepa.github.io/EPANET2.2/12_analysis_algorithms.html ; https://specification.modelica.org/master/stream-connectors.html ; https://docs.aft.com/fathom13/TeeWyeJunctionComplexity.html

## 10. 공통 물리 엔진에 필요한 변경 명세

프로젝트의 65/100 자체 평가나 4/10 계측·불확도 평가를 새로운 외부 성과처럼 사용하지 않는다. 이미 실행되는 고정 총유량의 평면 네트워크를 유지하면서 다음 계약을 별도로 구현하고 시험한다.

| 레이어 | 필수 계약/메타데이터 (제안) | 시험 및 상태 |
|---|---|---|
| CAD 해석 | 실제 내경/단면적, 단면 형상, 길이, 높이, 포트 접선/법선, 곡률, 접속간 거리 정의, 순서, relative plane, 재료·거칠기 | rigid rotation 불변성, 접속 뒤집기, 180° 및 직선 특이점, 실제 CAD와 연결 그래프 대응 |
| 피팅 라이브러리 | source_url, edition, table_or_equation, geometry range, Re/φ/s/area/flow ranges, velocity_basis, loss_boundary, fluid_phase, roughness, uncertainty, version, license | 확인된 범위만 활성화; source 범위가 not found면 실험용 상태 |
| 클러스터 | 겹치지 않는 소유 경계, upstream profile tag, K_map, interpolator, validity, uncertainty | 직관·피팅 마찰 중복 없음; U/Z/비평면, 뒤집힌 흐름 |
| 다중 포트 | 포트 연결과 방향 독립, 실제 역할 할당, 4종 tee maps, energy passivity | 분기 q→0/1, 역류, 음의 K, 헤더 말단 분기 순위 |
| 물성 | medium_id, p,T,W, X_w, ρ,μ,c_p,k,D_wa, 단위와 기준상태 | 물성 표·라이브러리 독립 검산; 포화/응결 경계 처리 |
| 전역 솔버 | 팬 곡선과 압력경계, 질량·에너지·종 보존, Jacobian, 초기화, 절대/상대 수렴차, failure reason | 고정유량 회귀 및 자유 운전점, 낮은 유량, 역류, 다중 티, 과도 |
| 검증과 운영 | 사전 τ_i, 측정 불확도, 교정/블라인드 구분, 운영점과 권한 | solver_converged / envelope_valid / independently_validated / approved 별도 |
| FMI·재현 | FMU capability, solver/version, input events, state ownership, map version, time | 중간 저장→재실행 및 시간 분할 민감도, 실패 시 rollback 지원 여부 명시 |

소스 기반: https://docs.aft.com/fathom13/TeeWyeLossModel.html ; https://docs.aft.com/fathom13/BendLossModel.html ; https://doi.org/10.1080/23744731.2016.1268904 ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Air.html ; https://doc.modelica.org/om/Modelica.Fluid.Pipes.DynamicPipe.html ; https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.6028/NIST.TN.2294

권장 개발 순서(제안): ① 기존 10 g/s 기준판과 물성 구현의 실제 식 확인 → ② 정적 자유 운전점 및 네 방향 티 → ③ CAD 클러스터 인식과 실험용 U/Z/비평면 맵 → ④ 가변물성·열/종 전달 → ⑤ 팬 설치 효과 및 현장 계측 → ⑥ 독립 블라인드 네트워크 검증 → ⑦ 필요시 국소 CFD/ROM 및 과도 연성. 정확한 형상을 모르면 K를 추측하지 말고 형상 미확정으로 표기한다. 상용 프로그램의 단순모드가 제공된다는 사실은 현재 계산의 정확성을 인정하는 근거가 아니다.

### 남은 증거 공백과 조사 제한

- Miller 2판 figs.10.3–10.4 및 Idelchik 원본의 임의 상대 평면 각도별 수치 맵과 완전한 Re/spacing 범위: not found. HydrauCalc의 구현 설명과 일부 적용범위는 기존 조사 및 공개 검색에서 확인되지만 라이선스 원도표 검산은 미완료.
- Rennels & Hudson 2012와 Rennels 2022의 연속 피팅 보정 원표, 현행 Crane TP-410 다중 엘보 표, 현행 ASHRAE DFDB 원본 데이터 및 자동 재배포 권한: not found.
- ASHRAE RP-1682 논문의 일부 출판사 원문 열기는 403이었으나 저자 공개 원문을 읽어 실험표와 식을 확인했다. 203 mm 회귀 전 범위, 원 실험의 공통 Re 구간, 모든 비평면 각도, 다수 엘보 동시 상호작용의 보편 수치는 not found.
- 현장 건조 장치의 실제 팬 성능곡선, 열·물질전달 계수, 허용 선회량, 사전 확정한 실험 합격 공차, 배관 재료와 치수는 제공되지 않았다. 그러므로 해당 엔진의 검증 성적과 향후 실제 오차는 not found.
- 벤더 매뉴얼의 모델 구현이 실제 그 사용자의 제품 버전/설치 상태에서도 동일한지는 코드·라이선스/형상 확인이 필요하다. 본 조사에서 엔진 코드 변경, FMU 실행, 신규 실험, CFD 계산, 표준 준수 인증은 수행하지 않았다.

## 11. 이 시각이 우리 경우에 바꾸는 것 → 근거

| 우리 경우에 바꿀 것 | 직접 근거 URL |
|---|---|
| 독립 K 합이 항상 보수적이라는 가정을 삭제. 공기 U/Z 조합의 보정 부호 및 거리 정의를 별도 저장 | https://doi.org/10.1080/23744731.2016.1268904 |
| 비평면 쌍은 동일 평면 모델과 분리. 라이선스 원도표 또는 실험 확보 전 미검증 표시 | https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20S%20%282%20plans%29%20-%20Section%20circulaire/MILLER%20-%20EN.htm ; https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch22/F25_Ch22_ip.aspx |
| 굽힘 모델에 각도·곡률·Re·출처 판 및 마찰 포함 여부를 추가 | https://docs.aft.com/fathom13/BendLossModel.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Fluid.Dissipation.Utilities.SharedDocumentation.PressureLoss.Bend.dp_curvedOverall.html |
| 상세 3포트 티를 네 흐름형으로 구현하고 음의 경로 K를 허용. 전체 수지/분기 순위를 검증 | https://docs.aft.com/fathom13/TeeWyeLossModel.html |
| 저유량/역류의 수렴과 물리 모델의 타당성 분리, 절대·상대 공차 병용 | https://docs.aft.com/fathom13/TeeWyeJunctionComplexity.html ; https://doc.modelica.org/om/Modelica.Fluid.Pipes.DynamicPipe.html |
| 고정 유량 검산에서 자유 팬 운전점으로 확장. 팬 설치 효과의 이중계산 방지 | https://www.iso.org/standard/56517.html ; https://www.amca.org/publish/publications-and-standards/amca-publications/publication-201-02-%28r2011%29-fans-and-systems.html |
| Buildings 기본 매질과 고정 저항의 가정을 제거/선택화하고 CoolProp/MSL과 비교 | https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Air.html ; https://coolprop.org/fluid_properties/HumidAir.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Media.Air.MoistAir.html |
| 관내 열전달과 표면 건조 전달을 서로 다른 유효범위 모델로 관리 | https://doc.modelica.org/om/Modelica.Fluid.Pipes.BaseClasses.HeatTransfer.LocalPipeFlowHeatTransfer.html ; https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx |
| 전체 CFD 대신 시험/CFD 특성화된 클러스터를 먼저 사용. 국소장·과도 기억 필요시 승격 | https://www.siemens.com/en-us/products/simcenter/simulation-test/system-integration/ ; https://doi.org/10.1080/23744731.2017.1285176 |
| 실험실 측정→현장 TAB→독립 예측 검증의 단계 및 사전 합격 계약 | https://doi.org/10.6028/NIST.TN.2294 ; https://webstore.ansi.org/standards/ashrae/ansiashrae1112024 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
| FMU 상태 저장/복원 capability와 네트워크 동적 상태의 재현 검사를 필수화 | https://fmi-standard.org/docs/3.0.2/ |
