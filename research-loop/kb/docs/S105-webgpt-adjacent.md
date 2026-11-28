---
id: S105-webgpt-adjacent
question_id: S105
domain: semiconductor-processes
source: webgpt-adjacent
title: 식각 깊이와 패턴 밀도에 따른 속도 변화
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PLASMA_ETCH 행의 공정 모델·실측 연결 한계
---
# S105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S105 연구 보고서 — 이웃 분야의 반응·수송·식별·검증 기술로 본 영역별 식각 깊이 축약 모델

조사 기준일: 2026-11-29. 조사 범위: 2021–2026년에 공개된 반응공학, 촉매·다공체, ALD, 금속/PCB 전해 가공, 디스플레이 가상계측, 시스템 생물학, 실험계획·운용과학, 통계 및 의료기기 모델 신뢰성 연구. 필요한 기초 법칙은 연도와 구별하여 사용했다. Deep Research는 사용하지 않았다.

## 0. 결론과 기존 조사와의 차이

기존 S105 일반 조사 파일을 GitHub master에서 읽었다(기존 blob SHA 7a7f713a9891930f3e75538c02cd4cd96a6f7dac). 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S105/webgpt.md . 기존 보고서의 Mogab형 고갈, 공간 밀도 커널, Coburn–Winters형 전달확률, Bosch 보호막 및 Sun/Hill/Yeom/Abrokwah/Jensen 자료를 재조사하는 대신, 다음 질문에 집중한다. 그 모델을 공정 독립 엔진의 어느 부분까지 일반화할 수 있는가? 계수의 출처를 어떻게 분리해야 하며 어떤 실험으로 모형의 구조적 오류를 드러낼 수 있는가?

**권고: 공유 반응종 재고를 갖는 보존형 지역 교환 네트워크 + 개구 내부의 수송 저항과 표면반응 저항 + 이동하는 식각 바닥의 깊이 적분을 최소 회색상자 모델로 채택하되, 적용 창을 별도로 등록한다.** 독립 수송 계측이 확보되기 전에는 계수의 독립 검증 상태를 부여하지 않는다. 기존 M0/M1/M2는 저비용 기준 모형으로 보존한다. 더 복잡한 모형이 새로운 보류 자료에서 유의미하게 개선될 때만 교체한다.

| 새 시각 | 달라지는 결정 | 근거 |
|---|---|---|
| 화학반응공학·다공성 촉매 | 반응률과 공급 능력을 별도 저항으로 분리하고 농도 및 수송을 독립 관측 | Yamada et al., 2021, Catalysis Today, https://doi.org/10.1016/j.cattod.2020.04.056 |
| ALD·에어로젤 | 챔버 공급 고갈과 개별 기공의 수송 상태를 결합하고, Kn 및 표면 소모에 따라 축약 방식 변경 | Gayle et al., 2021, https://doi.org/10.1021/acs.chemmater.1c00770 ; Gonsalves et al., 2024, https://doi.org/10.1039/D4CP00131A |
| PCB/금속 전해 가공 | 개구 간 편차와 개구 내부 편차, 위치 및 흐름 방향을 분리 | Jakob et al., 2024, https://doi.org/10.1007/s00170-023-12677-3 |
| 생물학·제어·운용과학 | 최종 깊이만으로 계수 식별이 가능한지 먼저 판정하고 최소 비용의 추가 실험 선택 | Villaverde et al., 2022, https://doi.org/10.1093/bib/bbab387 ; Wang et al., 2024, https://doi.org/10.1016/j.compchemeng.2024.108786 |
| ML·가상계측 | 광학/SEM/OES 기반 관측 모형은 상태 추정용으로 사용, 임의 입력의 물리 시뮬레이터와 분리 | Park et al., 2024, https://doi.org/10.1088/1361-6587/ad1ae5 ; He et al., 2026, https://doi.org/10.1002/advs.76723 |
| 의료기기·통계 | 목적별 신뢰성, 모델 형식 오류, 웨이퍼 단위 보류 및 사전 위험 허용치를 별도 관리 | FDA, 2023, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; Dunn et al., 2023, https://doi.org/10.1080/01621459.2022.2060112 |

**판정:** 모델 구조와 검증 방법의 채택 후보. 동일 플라즈마 챔버에서 독립 계측한 모든 계수, 패턴 밀도별 원시 절대 깊이 및 불확도, 실제 가스/RF 입력 이력이 동시에 공개된 완전한 검증 사례는 이번 조사에서도 **not found**. 인접 공정의 데이터를 실제 식각 계수로 전용하는 것은 불가하다.

### 0.1 가정 및 증거 표기

- 대상 재료 및 식각 chemistry가 지정되지 않았다. 연속 건식 식각 중 단일 중성 반응종에 제한되는 경우를 첫 모델의 경계로 선택했다. Si DRIE/Bosch 사례는 별도 분류, 산화막·금속·저유전율 절연막의 식각 레시피와는 분리한다.
- **확립:** 보존식·수학적 항등식, 원 논문이 보고한 특정 실험 결과. **일반 관행/권고:** 계측·교정·실험계획 및 검증 과정. **조건부/논쟁:** 어느 메커니즘이 지배하는지, 모델 구조 선택, 다른 장비로의 전용성. **제안/유도:** 본 보고서의 엔진 설계 및 수치 예시. **not found:** 조사 범위에서 요구 형태의 근거 미확보. 부재가 입증된 것은 아니다.
- 외부 계수 범위와 연구자의 적합값, 계산에 넣은 값, 보고된 관측 범위를 구분한다. 실제 공정 레시피와 허용 오차에 대한 최종 결정은 공정 책임자가 한다.
- 자료 검색은 일반 웹 검색, 출판사·저자 기관·공개 데이터 저장소·공식 안내를 이용했다. 일부 출판사의 직접 본문 열기에서 403/429 또는 접근 확인 화면이 나타나, 검색에 표시된 원문 발췌/초록과 공개 데이터 메타데이터를 사용했다. 접근 한계는 각 자료에 표시한다. 직접 읽지 못한 원시 파일을 읽거나 수치를 추출했다고 주장하지 않는다.

## 1. (a) 공정 경계를 이웃 산업의 실험 계약 방식으로 바꾸기

### 1.1 동일 원리와 다른 물질 변환

| 분야 | 공급–수송–반응–관측 경계 | 식각과의 대응 및 전용 불가 항목 |
|---|---|---|
| 자동차 촉매/다공질 지지체 | 기체 공급 → 펠릿 표면 → 기공 확산 → 활성점. CO2 확산계수를 별도 실험과 3D 영상으로 비교 | 개구 입구/내부/바닥 분리와 독립 수송 시험은 전용 가능. 촉매 반응속도·공극률·CO2 확산계수는 F 플라즈마 계수로 전용 불가. https://doi.org/10.1016/j.cattod.2020.04.056 |
| ALD 다공체·박막 | 전구체 재고 → 입구 농도 → 좁은 기공 → 흡착·표면 포화 → 막 두께 | 공유 공급 재고, 노출 이력, 공간별 측정은 전용. 자체 포화하는 성장 반응을 지속 식각으로 치환 불가. https://doi.org/10.1021/acs.chemmater.1c00770 ; https://doi.org/10.1039/D1CP04758B |
| PCB 전해 식각 | 전해액·전류 공급 → 마스크 개구 → 전극 용해 → 깊이 및 언더컷 | 흐름에 따른 국소 차이, 동일 개구 폭의 비교, 깊이와 프로파일 형상 구별은 전용. 전류에 비례하는 Faraday 법칙과 이온 수송계수는 RF 플라즈마에 직접 대입 불가. https://doi.org/10.1007/s00170-023-12677-3 |
| 디스플레이 OLED 가공 | 플라즈마 진단 → 물리 의미가 있는 파생 특성 → 관측 및 공정 설계 | 원시 센서에서 물리적 상태를 추정하는 관측 모듈은 전용. 다른 디스플레이 장비에서 학습된 회귀식을 웨이퍼 식각의 원인 모델로 사용 불가. https://doi.org/10.1088/1361-6587/ad1ae5 |

Jakob, Eckert, Podevijn, Kluska, Junginger, Ranzinger, Bartsch(2024; 온라인 2023-11-25), International Journal of Advanced Manufacturing Technology 130, 995–1002는 동일한 마스크 구멍을 대상으로 유동 공급 방식과 위치를 나누어 비교했다. 깊이가 비슷한지뿐 아니라 한 개구 내부의 형상 균일성도 평가했다. 이 접근을 S105에서 도입하면 지역 간 평균 깊이가 맞더라도 개별 구조의 바닥/측벽 예측이 틀린 경우를 검출할 수 있다. 원문 https://link.springer.com/article/10.1007/s00170-023-12677-3 .

### 1.2 (a) 변수 계약: 명령·실제 입력·잠재 상태·출력 분리

시뮬레이터는 레시피를 외부 입력으로 받고 챔버 및 형상 상태를 내부에 저장한다. 관측 모델은 내부 상태를 기기가 측정하는 값에 대응시킨다. 이러한 분리는 시스템 생물학 PEtab의 조건/관측/측정/파라미터 분리에서 직접 전용할 수 있다(Schmiester et al., 2021, PLOS Computational Biology 17, e1008646, https://doi.org/10.1371/journal.pcbi.1008646 ; Pathirana et al., 2026, Journal of Integrative Bioinformatics, https://doi.org/10.1515/jib-2026-0004 ; 명세 https://petab.readthedocs.io/en/latest/v2/documentation_data_format.html ).

| 계층 | 반드시 기록할 변수, 정의, 단위 | 측정/계산 방법과 출처 |
|---|---|---|
| 입력 | $Q_s(t)$, 기체종별 표준상태 cm³/min(sccm), 기준 온도/압력 | MFC setpoint/readback, 기체별 교정. 기존 조사에서 확인한 계측 기준 https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards |
| 입력 | $P_{\rm src}(t),P_{\rm bias}(t)$ [W]; forward/reflected [W] 각 채널 | 동일 기준면의 순전력만 forward−reflected로 정의. 흡수된 플라즈마 전력과 같다고 가정하지 않음. OLED의 물리적 진단 활용 https://doi.org/10.1088/1361-6587/ad1ae5 ; 기존 S105의 계측 근거 https://doi.org/10.3390/coatings11091025 |
| 입력 | $p(t)$ [Pa], $T(t)$ [K], $t$ [s] | 실제 압력·온도·단계 타임스탬프, RF 활성 시간 및 전체 elapsed time 별도; 단순 누적 시간만으로 펄스 공정 정의 금지. 노출 이력의 중요성 https://doi.org/10.1021/acs.chemmater.1c00770 |
| 기하 | $f_i=A_{o,i}/A_i$ [무차원], $A_i$와 $A_{o,i}$ [m²], $w_i$ [m] | 영역 투영면적 분모의 마스크 열린 면적; CAD 마스크 합집합 후 실제 CD 및 overlay 보정. 전해 가공의 동일 마스크 대조 https://doi.org/10.1007/s00170-023-12677-3 ; 식각 폭/밀도 스윕 https://doi.org/10.1002/advs.76723 |
| 잠재 상태 | $c_i(t)$ [mol/m³], 표면 및 바닥 농도; $D_i$ [m²/s] | OES 단독 intensity를 절대 농도로 쓰지 않음. 독립 절대 농도 교정 또는 검증된 진단/수송 모형을 통해 제약. 촉매 지지체 독립 확산 시험 https://doi.org/10.1016/j.cattod.2020.04.056 |
| 출력 | $h_i(t)$ [m], 단면 바닥에서 초기 기준면까지의 수직 깊이; $\bar r_i=(h_i(t_2)-h_i(t_1))/(t_2-t_1)$ [m/s] | 단면 SEM, 적합한 3D 계측기; 위치·기준면·경과시간·마스크 제거 이력 보존. https://doi.org/10.1007/s00170-023-12677-3 ; https://doi.org/10.1002/advs.76723 |
| 관측모형 | $y_i=M_i(h_i,\text{geometry},\text{instrument})+\epsilon_i$ [m] | 측정기의 물리적 오프셋/스케일/광학 또는 이미지 처리 오차를 식각 모델 자체에 흡수하지 않는다. Haimi et al.의 X선–반사율 독립 비교 https://doi.org/10.1016/j.apsadv.2021.100102 ; PEtab 관측 모형 https://petab.readthedocs.io/en/latest/v2/documentation_data_format.html |

가스 표준 유량의 몰 환산 정의(이상기체 가정):

$$\dot n_s=Q_s\frac{10^{-6}}{60}\frac{p_{\rm ref}}{RT_{\rm ref}},\quad n_{s,\rm wafer}=\int_{t_0}^{t_f}\dot n_s\,dt.$$

$\dot n_s$ [mol/s], $p_{\rm ref}$ [Pa], $T_{\rm ref}$ [K], $R$ [J/(mol K)], 적산 사용량 [mol/wafer]은 1회 1장 처리 가정이다. 이는 공급 분자 몰수이며 반응 라디칼 생성량과는 다르다. 계측 근거 https://www.nist.gov/pml/sensor-science/fluid-metrology/research-updates-gas-flow-semiconductor-manufacturing .

권고: CAD 지역의 면적/밀도뿐 아니라 공급 포트 방향, 웨이퍼 반경, 모니터 좌표, 주변 마스크 거리 및 배기 방향을 기록한다. 공간 밀도와 유동 편향은 동일 변수가 아니다. 이 권고는 전해 가공 흐름 제어 연구에서 착안한 것이며 실제 플라즈마 공간 분포는 별도 진단해야 한다. https://doi.org/10.1007/s00170-023-12677-3 .

## 2. (b) 반응공학의 공급 제한과 형상 제한을 분리하는 회색상자

### 2.1 출발점: 다공성 촉매의 확산–반응 저항

자동차 촉매를 포함한 다층 지지체의 수송을 연구한 Yamada, Tagawa, Nagao, Kato(2021), Catalysis Today 375, 30–35는 서로 다른 미세구조의 Al2O3 펠릿을 제조하고 CO2 유효 확산계수를 별도 시험(Wicke–Kallenbach형)으로 얻어 기공 모델 및 3D 영상 기반 계산과 대조했다. 논문 출판사 본문 발췌는 펠릿 직경 10 mm, 성형 압력 40–300 kgf/cm², 일부 1400°C 소성을 명시한다. 이는 제조 조건이며 플라즈마에 적용할 확산계수 범위가 아니다. 실제 확산계수 개별 숫자와 측정 표준불확도는 이번 열람에서 **not found**. https://doi.org/10.1016/j.cattod.2020.04.056 ; https://www.sciencedirect.com/science/article/pii/S0920586120302509 .

촉매 반응공학에서 1차 반응 및 정상 확산을 가정한 평판 반두께 $L$의 모델을 본 보고서가 다시 유도하면,

$$D_{\rm eff}\frac{d^2 c}{dx^2}-k_v c=0,\quad c(L)=c_s,\quad c'(0)=0,$$
$$\phi=L\sqrt{\frac{k_v}{D_{\rm eff}}},\qquad \eta_{\rm slab}=\frac{\tanh\phi}{\phi}.$$

$c$ [mol/m³], $D_{\rm eff}$ [m²/s], $k_v$ [s⁻¹], $L,x$ [m], $\phi$ (Thiele modulus), $\eta_{\rm slab}$ [무차원] = 실제 전체 반응률 / 전체가 표면농도 $c_s$에 있다고 가정한 반응률. $\phi$가 작으면 반응 지배, 크면 내부 확산 효과가 커진다. 계산의 원리는 촉매 표면에서 반응과 수송 경쟁을 다룬 D. A. G. 관련 분야의 일반 기준에서 확인할 수 있다. 참고: 촉매 고액 계면의 수송 및 Weisz–Prater 기준에 관한 ACS Catalysis 논문(2016), https://doi.org/10.1021/acscatal.6b02532 ; 독립 확산 측정 사례 https://doi.org/10.1016/j.cattod.2020.04.056 . 위 평판 식은 경계값 문제의 해이며 해당 논문의 식각 실측식이 아니다.

**전용의 핵심 한계:** $\eta_{\rm slab}$를 트렌치 바닥 식각률에 바로 곱하면 안 된다. 촉매 평판은 내부 전체의 분포 반응을 평균 내지만 식각 깊이는 이동하는 바닥의 속도다. 다만 무차원 수송/반응 경쟁과 독립 측정이라는 사고방식은 동일하다.

### 2.2 ALD의 기체 수송 레짐: Knudsen에서 전이 영역으로

Gonsalves, Velasco, Yim, Järvilehto, Vuorinen, Puurunen(2024), Physical Chemistry Chemical Physics 26, 28431–28448은 좁은 채널에서 Fick 확산과 Langmuir 흡착을 기반으로 Knudsen 수를 폭넓게 변화시켰다. 논문 Eq.(12)–(14)는 분자 확산 및 벽 충돌을 결합한다. 본 보고서는 해당 접근을 일반화한 기호로 쓴다.

$$Kn=\frac{\lambda_{\rm mfp}}{w},\quad
D_{\rm eff}^{-1}=D_m^{-1}+D_K^{-1},\quad
D_K=C_g w\sqrt{\frac{8RT_g}{\pi M}}.$$

$\lambda_{\rm mfp}$ [m] 평균자유행로, $w$ [m] 대표 개구 폭, $D_m,D_K,D_{\rm eff}$ [m²/s] 각각 분자·Knudsen·결합 확산계수, $M$ [kg/mol], $T_g$ [K], $C_g$는 형상/벽 산란 조건에 따른 무차원 인자. 이 식은 유효 이성분 확산과 적절한 벽 반사 가정에서 사용하는 Bosanquet형 근사다. 플라즈마 이온의 방향성 수송에는 적용하지 않는다. Eq.(13)의 정확한 기하 정의는 원 논문에 맞추어야 한다. 출처 https://doi.org/10.1039/D4CP00131A ; 공개 원문 https://pubs.rsc.org/en/content/articlehtml/2024/cp/d4cp00131a .

저자들의 모의실험 범위는 채널 높이 $10^{-8}$–$10^{-2}$ m, 전구체 부분압력 $10^{-2}$–$10^4$ Pa, Knudsen 수 $10^{-6}$–$10^6$이었다. 523 K, 고정 노출량 10 Pa·s 조건의 Fig.9에서는 $Kn\gtrsim10^2$에서 정규화 피복률 곡선들이 겹쳤다. 이는 해당 ALD 계산의 조건부 결과이지 식각에서 $Kn=100$을 보편적인 합격 경계로 쓰라는 결과가 아니다. Fig.6은 확산계수, Fig.7–10은 프로파일 및 절반 피복 위치, ESI Table S3는 Fig.9의 입력을 제공한다. https://doi.org/10.1039/D4CP00131A .

### 2.3 S105-ADJ-M1: 개구 입구–바닥의 직렬 저항 (신규 유도)

기존 S105의 전달확률을 일반 수송 포트로 구현하기 위한 대안이다. 단면 일정, 정상상태 농도, 중성종이 측벽에서 소모되지 않고 바닥에서만 1차 반응하는 경우를 가정한다. 개구 입구 농도 $c_i$, 바닥 농도 $c_{b,i}$, 유효 수송 속도계수 $k_{m,i}$ 및 표면 속도계수 $k_s$를 도입한다.

$$J_i=k_{m,i}(c_i-c_{b,i})=k_s c_{b,i},$$
$$c_{b,i}=\frac{k_{m,i}}{k_{m,i}+k_s}c_i,\qquad
K_i=\frac{1}{1/k_s+1/k_{m,i}},\qquad J_i=K_i c_i.$$

$J_i$ [mol/(m² s)] = 바닥에서 소모되는 반응종 몰유속, $k_s,k_m,K_i$ [m/s], $c_i,c_{b,i}$ [mol/m³]. $k_m=D_{\rm eff}/L_{\rm eff}$로 둘 때 $L_{\rm eff}$ [m]는 개구 깊이와 별도 입구 저항의 등가 길이다. 이 식은 선형 두 저항의 연속성에서 직접 유도했다. 공급의 물리적 근거는 위 ALD 확산 연구 및 촉매 수송 연구이며, 특정 식각 레시피에서 검증된 경험식이라는 의미는 아니다. https://doi.org/10.1039/D4CP00131A ; https://doi.org/10.1016/j.cattod.2020.04.056 .

$$Da_f=\frac{k_s L_{\rm eff}}{D_{\rm eff}}=\frac{k_s}{k_m},\qquad
\frac{J_i}{k_s c_i}=\frac{1}{1+Da_f}.$$

$Da_f$ [무차원] = 바닥 반응능력/수송능력. $L_{\rm eff}=h_i+\ell_e$($\ell_e$ [m], 입구 등가 길이)이고 $D_{\rm eff}\propto w_i$이면 AR에 비례한 저항 형태가 나타난다. 깊이 0에서 입구 교환을 무한하다고 가정하지 않으며 별도 $\ell_e$ 또는 유한 입구 전달률을 사용한다. $Da_f$가 1보다 작다/크다는 것은 이 선형 모델의 지배 저항을 해석하는 기준일 뿐, 실제 공정 합격 임계치는 아니다.

목표 물질의 깊이 변화:

$$\frac{dh_i}{dt}=\frac{Y_i J_i}{C_s},\quad
C_s=\frac{\rho_s}{M_s},\quad
0\le h_i\le H_i.$$

$Y_i$ [mol 목표 물질/mol 소모된 반응종]은 별도 반응 수율, $C_s$ [mol 목표 물질/m³]은 고체 몰밀도, $\rho_s$ [kg/m³], $M_s$ [kg/mol], $H_i$ [m] 목표층의 제거 가능한 최대 깊이. 반응종 소모와 물질 제거 수율의 분모를 구별해야 물질수지가 유지된다. 유효 수율과 실제 화학양론을 동일시하지 않는다. 모델의 근거와 대조: ALD의 반응/확산 분리 https://doi.org/10.1039/D1CP04758B ; 기존 식각 문헌 https://doi.org/10.1063/1.101937 .

### 2.4 S105-ADJ-M2: 보존형 공간 네트워크

공통 물리 엔진에 가스 재고를 개별 형상 깊이와 분리하여 저장한다. 각 상부 영역의 체적 $V_i$와 반응종 몰농도 $c_i$에 대해, 동일 반응종 및 고정 체적의 예를 다음처럼 제안한다.

$$V_i\dot c_i=G_i-L_i c_i+\sum_{j\ne i}g_{ij}(c_j-c_i)-A_{o,i}^{\rm active}J_i,\qquad g_{ij}=g_{ji}\ge0.$$

$V_i$ [m³], $G_i$ [mol/s]은 그 셀의 반응종 생성 또는 외부 유입(몰 유량과 혼동 금지), $L_i$ [m³/s]는 벽/배출 제거 등가 체적유량, $g_{ij}$ [m³/s]는 확산형 지역 교환 전도도, $A_{o,i}^{\rm active}$ [m²]은 실제 반응 중인 바닥 투영 면적. 고정 체적 네트워크의 대칭 교환은 내부 총합에서 소거된다.

$$\frac{d}{dt}\sum_i V_i c_i=\sum_i G_i-\sum_i L_i c_i-\sum_i A_{o,i}^{\rm active}J_i.$$

이 식은 반응공학의 보존형 이산화에서 직접 유도한 설계이다. 원래의 공간 커널은 빠른 대체 계산으로 비교하되, 농도 보정 결과가 이 총수지와 양립하는지 검사한다. 방향성 대류의 경우 대칭 $g$를 강제하지 말고, 방향 있는 비음수 유량과 upstream 농도를 이용한 유출입을 각각 기록한다. 침투·챔버 고갈 결합의 최근 실험 사례: Gayle et al. https://doi.org/10.1021/acs.chemmater.1c00770 . ALD feature–reactor 연계 CFD 연구 참고: https://www.sciencedirect.com/science/article/pii/S1385894723036756 (2023년 출판사 초록 확인; 이 보고서의 네트워크 식은 해당 CFD의 직접 인용 아님).

단일 셀, 낮은 AR에서 $c_i=c$, $J_i=k_s c$라면

$$c^*=\frac{G}{L+k_s A_o},\quad \tau_c=\frac{V}{L+k_s A_o},\quad Da_{\rm load}=\frac{k_s A_o}{L}.$$

$L>0$, $\tau_c$ [s], $Da_{\rm load}$ [무차원]. 따라서 기존의 정상 loading 식이 특수 경우로 복원된다. 중요한 개선은 여러 영역의 수요를 독립적인 고정 농도 소스로 처리하지 않고 같은 반응종 재고에 연결하는 것이다. 특정 장비에서는 $G,L$ 자체가 입력, 벽 이력 및 chemistry에 의존할 수 있다. 그러므로 단조 감소가 성립하는 조건(고정 $G,L,k_s$ 등)을 표시한다.

### 2.5 측벽 손실/다중 상태로의 승격 조건

채널 내부의 중성종에 비가역적인 1차 측벽 손실이 있는 가상의 1D 연속식:

$$
A_c\frac{\partial c}{\partial t}=
\frac{\partial}{\partial x}\left(A_c D_{\rm eff}\frac{\partial c}{\partial x}\right)-P_c k_w c,
\quad c(0,t)=c_i(t),\quad
-D_{\rm eff}\partial_xc|_{x=h}=k_s c(h,t).
$$

$A_c$ [m²]는 채널 단면, $P_c$ [m]는 단면 둘레, $k_w$ [m/s]는 측벽에서 반응종을 잃는 유효 계수, $x,h$ [m]. 모든 항은 mol/(m·s). 정상, 일정 단면일 때 $\mu=\sqrt{P_c k_w/(A_c D_{\rm eff})}$ [m⁻¹]라 하면

$$\frac{c(h)}{c_i}=\frac{1}{\cosh(\mu h)+[k_s/(D_{\rm eff}\mu)]\sinh(\mu h)}.$$

$k_w\to0$ 극한에서 $1/(1+k_s h/D_{\rm eff})$를 얻는다. 즉 첫 모델의 무측벽 소비 가정은 명확한 극한으로 시험할 수 있다. 이 해는 본 보고서의 선형 경계값 문제 유도이며, 기존 깊이 커널이나 ALD의 비선형 흡착 해를 복사한 것이 아니다. ALD 모델의 확산–반응 원리와 비교 근거 https://doi.org/10.1039/D1CP04758B ; https://doi.org/10.1039/D3CP01829F .

측벽 자체가 침식되거나 폴리머가 축적되면 $A_c,P_c,k_w$가 변한다. 이때 위 정상 1D 해의 사용을 중단하거나 형상 변화가 작다는 실측 근거를 요구한다. 또한 이동 경계가 빠를 때 위 식을 현재 깊이에서 준정상적으로 계산하는 것은 가정이다. $t_D=h^2/D_{\rm eff}$ [s]와 경계/레시피 변화 시간 $t_u$ [s]의 비로 점검한다. $t_D/t_u$가 작지 않으면 내부 확산의 동적 상태를 추가한다. 실험적 허용 임계치는 **not found**. 별도의 최근 산업 관점: fluorocarbon ALE에서 포화 유사 elementary step이라도 실제 기하에 따라 보호막과 EPC가 달라진다는 JVST A 44, 058501(2026)의 논의 https://pubs.aip.org/avs/jva/article/44/5/058501/3403027 . 이 보고서에서는 해당 산업 논의의 초록/본문 발췌를 참고했으며 ALE 값을 Si DRIE에 옮기지 않는다.

### 2.6 이산시간 계산과 공통 물리 엔진 연결

고정 입력과 동결한 형상·계수에서 지역 네트워크는 $\dot{\mathbf c}=\mathbf b-\mathbf M\mathbf c$의 선형 ODE로 정리된다. $\mathbf b$ [mol/(m³ s)], $\mathbf M$ [s⁻¹]. 제안 계산은 implicit Euler:

$$
(I+\Delta t\mathbf M)\mathbf c^{n+1}=\mathbf c^n+\Delta t\mathbf b,\quad
h_i^{n+1}=\min(H_i,h_i^n+\Delta t Y_i J_i^{n+1}/C_s).
$$

$\Delta t$ [s]는 물리 내부 간격으로 공장 이벤트 tick과 같을 필요가 없다. 이 단순 깊이 clamp는 종점이 interval 중간에 발생할 때 소비 적분을 실제 활성 시간에 맞추지 않으면 물질수지 오류가 생긴다. 그러므로 종점을 찾아 구간을 쪼개고, 종점 후에는 활성면과 아래층 재료 반응으로 전환한다. 소비량과 깊이 증가량은 같은 유속 적분으로 계산한다. RF/가스 전환에서도 step을 분할한다. 고정된 비음수 전도도·손실·반응 조건의 선형 보존형 계통은 implicit Euler에 적합하지만, 비선형 또는 공급/손실이 음수인 구현에 자동으로 양성 보장이 생기지는 않는다. 테스트: 계수 동결/비음수, 전체 재고 잔차, 시간간격 수렴 및 snapshot 복원.

공통 물리 엔진 내부의 surface reaction/adsorption, blind-channel diffusion 기능을 재사용할 후보이되, 전역 반응기 생성/배출과 형상별 상태 연결 및 독립 시험은 새로운 작업이다(프로젝트 제공 브리프의 현재 범위에 대한 설계 판단; 공개 성능 수치 아님). ALD 참조 코드는 DReaM-ALD(Verkama & Puurunen, 2023, Zenodo v1.0.0, MIT 표기) https://zenodo.org/records/7759195 ; https://github.com/Aalto-Puurunen/dream-ald . MATLAB ALD 막 성장 코드이므로 식각 코드의 대체물이 아니라 공통 수송 모듈의 비교 대상이다.

## 3. (c) 2021–2026년 수치 근거와 그 운전 창

| 출판 사례 | 출판 수치/조건 | 종류 및 이식 가능성 |
|---|---|---|
| Yamada, Tagawa, Nagao, Kato(2021), Catalysis Today 375, 30–35 | Al2O3 펠릿 직경 10 mm, 성형 압력 40–300 kgf/cm²; CO2 확산계수 별도 측정 | 측정법은 전용. F 확산/벽 반응 계수 수치 **not found**. https://doi.org/10.1016/j.cattod.2020.04.056 |
| Gayle, Berquist, Chen, Hill, Hoffman, Bielinski, Lenert, Dasgupta(2021), Chemistry of Materials 33, 5572–5583 | 실리카 에어로젤 기공 약 20 nm, 두께 약 2.5 mm, AR >60,000:1, 원소 맵으로 침투 확인 | 실제 ALD 침투 실험과 모델. 챔버 고갈과 내부 수송 구조 전용 가능; 식각 AR 한계 및 Si/F 수율로 전용 불가. https://doi.org/10.1021/acs.chemmater.1c00770 |
| Yim, Verkama, Velasco, Arts, Puurunen(2022), PCCP 24, 8645–8660 | 500 nm 높이 wide channel 기반 Fig.4 계산 자료; 저자들은 ALD 지문 비교에 free molecular 및 채널 충전율 <5%를 제안 | 계산과 조건부 분석 권고. 식각 AR 또는 제거량 한계가 아님. https://doi.org/10.1039/D1CP04758B ; https://zenodo.org/records/6997243 |
| Yim et al.(2020, 2021 공개 데이터와 연결), PCCP, DOI D0CP03358H | Al2O3 300°C, 포화 프로파일 slope에서 TMA 약 $4\times10^{-3}$, 물 약 $3\times10^{-4}$의 lumped sticking coefficient 추출 | ALD 프로파일 적합/유도치; 독립적인 beam 반응확률 아님. 플라즈마 $k_s$로 전용 불가. https://doi.org/10.1039/D0CP03358H ; https://zenodo.org/records/3974438 |
| Järvilehto, Velasco, Yim, Gonsalves, Puurunen(2023), PCCP 25, 22952–22964 | DR/BTR 모형의 흡착 front 폭 차이가 sticking sweep에서 최대 약 19배; $c=1$의 계산 사례 | 두 계산 모형 비교, 실측 오차비 아님. 동일 계수를 넣어도 모형 형식 차이가 존재. https://doi.org/10.1039/D3CP01829F |
| Gonsalves et al.(2024), PCCP 26, 28431–28448 | 계산 $Kn=10^{-6}$–$10^{6}$, 높이 $10^{-8}$–$10^{-2}$ m, 부분압력 $10^{-2}$–$10^4$ Pa | 계산 레짐 범위. 이온 수송·반응종 고갈의 물리 계수 독립 실험은 아님. https://doi.org/10.1039/D4CP00131A |
| Jakob et al.(2024), IJAMT 130, 995–1002 | 0.1×2 mm² 개구 99개, 5 mm 간격 배열, Cu 95 μm, 40 A/cm², 4.2 s, NaNO3 200 g/L, pH 7, 상온. 전해액 300/390 L/h의 전단/충돌형 공급(평균 3.5 m/s) | 고정 마스크에서 공급 조건을 바꾼 실험. 플라즈마 유량, RF, 개구율 수치 범위로 복사 금지. https://doi.org/10.1007/s00170-023-12677-3 |
| He, Chen, Wen, Jin, Wang(2026), Advanced Science 13, e76723 | Si Bosch 패턴 폭 2–50 μm, mask density 1–84%, nominal SF6 700 sccm, C4F8 300 sccm, source RF 2500 W, bias 150–250 W; 50/100/150 loops | 실제 식각 실험의 설계 범위. Fig.3b 약 20% 위에서 밀도 의존성이 커졌으며 84% 사례의 depth deviation >17%를 보고. 저자 예측모형의 적용 범위는 밀도 <20%로 제한. 숫자는 해당 장비에 국한. https://doi.org/10.1002/advs.76723 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13383699/ |

### 3.1 수치 비교에서 특히 위험한 계수 정의

위 표의 ALD sticking coefficient는 입사 전구체 중 흡착되는 사건의 비율과 관계된다. 단순 Maxwell 등방성 입사 및 처음 보는 깨끗한 표면의 가정에서 $k_s=s\bar v/4$ [m/s] 형태를 쓸 수 있다. 그러나 $s$가 반응종 제거 확률인지, 흡착 확률인지, 고체 원자 제거 수율인지, 이미 포화된 표면의 유효 확률인지 구별해야 한다. 단순히 ALD의 $s$를 식각 $Y$에 대입하면 분모와 단위 정의가 무너진다. 이는 모델 설계의 물리적 주의 사항이다. 근거 https://doi.org/10.1039/D0CP03358H ; https://doi.org/10.1039/D1CP04758B ; 기존 식각 수율 관련 원 출처 https://doi.org/10.1116/1.4983922 .

### 3.2 독립 계수 확보 계획 및 식별성 위험

아래 표는 **제안**이다. 촉매의 별도 확산 시험, ALD의 profile 기반 반응계수 추정, 동적 모델 calibration protocol에서 실험 분리를 배운 것이다.

| 필요한 계수 | 주된 독립 실험 | 무엇을 확보해야 인정하는가 | 전용 근거 |
|---|---|---|---|
| $D_m,D_K,C_g,\ell_e$ | 반응이 약한 tracer/비반응 surrogate 및 동일 geometry에서 출입 전달률, 고해상도 분자수송 모델과 비교 | 실제 종과 wall 상태에서 직접 또는 독립적으로 보정된 전달률; 대체 기체만 사용하면 transfer uncertainty를 기록 | https://doi.org/10.1016/j.cattod.2020.04.056 ; https://doi.org/10.1039/D3CP01829F |
| $G,L_i,V_i$ | 유효 체적, 펌프·벽 conditioning, low-load gas/RF step, source off decay, 절대 농도 계측 | 입력 변화 및 농도 응답을 깊이 적합에서 독립 획득. source off가 손실 자체를 바꾸면 동일 L이라는 가정 재시험 | https://doi.org/10.1021/acs.chemmater.1c00770 ; https://doi.org/10.1093/bib/bbab387 |
| $k_s,Y$ | 낮은 AR 평탄 coupon의 제거량/시간, 입사량과 소모량의 독립 진단 | 깊이만으로 $k_sY$를 분리할 수 없으면 결합 유효 계수로 등록 | https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.1039/D1CP04758B |
| $g_{ij}$ | 위치 교환 mask, 밀도 경계 거리별 모니터, 별도 gas input perturbation | 동일 global load 및 다른 배치의 반응; 공간 유동·반응종 이동과 density 분리 | https://doi.org/10.1007/s00170-023-12677-3 ; https://doi.org/10.1016/B978-0-443-28824-1.50581-0 |
| $k_w$ 또는 보호막 상태 | sidewall witness, 별도 증착/제거 또는 독립 반응종 벽 손실 진단 | 깊이 및 표면막 시계열이 필요. 단일 종의 벽손실률로 폴리머/charging 전체를 설명하지 않음 | https://doi.org/10.1039/D3CP01829F ; https://pubs.aip.org/avs/jva/article/44/5/058501/3403027 |

해당 플라즈마 장비/재료/레시피에서 이 표의 계수 전체를 독립 측정하여 공개한 수치 범위: **not found**. 본 보고서의 외부 수치 범위는 기법 선택과 스트레스 시험 설계의 근거이지 기본 상수가 아니다.

### 3.3 운전 창과 모델 승격

| 검사 | M1 또는 M2를 쓸 수 있는 후보 조건 | 범위 밖에서의 조치 |
|---|---|---|
| $Kn$ 및 $t_D/t_u$ | 근사가 성립하는 수송 레짐, 내부 농도 준정상 | 분자/전이 수송 모델 또는 동적 내부 상태; ALD 계산값 자체는 etch 검증 아님. https://doi.org/10.1039/D4CP00131A |
| 기하·벽 | 일정 단면, 중성종 중심, 바닥 이동만 중요 | 측벽 반응·충전·mask erosion·보호막 상태 추가; 3D 수송과 대조. https://doi.org/10.1039/D3CP01829F ; https://pubs.aip.org/avs/jva/article/44/5/058501/3403027 |
| 공급/소모 | $G,L,k_s$가 입력 함수로 설명되고 양의 반응 수지 | 역로딩, 불안정 플라즈마, 강한 ion–neutral coupling에선 구조 기각 또는 상위 모델. https://doi.org/10.1088/1361-6587/ad1ae5 |
| 밀도/레이아웃 | 동일 검증된 장비의 실제 마스크·폭·밀도·위치 | 2026 He et al.의 <20% 제한을 해당 모델의 OOD 사례로 저장. 우리 모델의 보편 기준은 아님. https://doi.org/10.1002/advs.76723 |

**조건부/논쟁:** ALD DR과 BTR처럼 비슷한 프로파일을 만드는 모델이라도 기울기와 침투 깊이가 달라 계수 역추정이 변할 수 있다. 따라서 가장 잘 맞는 깊이 적합 결과가 가장 정확한 실제 반응확률이라는 결론을 내리지 않는다. https://doi.org/10.1039/D3CP01829F .

## 4. (d) 새로운 공개 측정·계산 자료와 정확한 활용 등급

기존 S105의 D1–D6 고전 식각 자료 목록은 반복하지 않는다. 아래는 다른 산업의 벤치마크 및 2026년 가상계측 관점으로 새로 확보한 후보이다.

### 4.1 공개 실험 프로파일 및 모델 재현 데이터

| ID / 자료 | 실제 관측 및 위치 | 독립 밀도 스윕 여부/불확도/한계 | 권고 등급 |
|---|---|---|---|
| ADJ-D1: Puurunen & Ylivaara, 2021, Zenodo 3974438, ALD Al2O3 LHAR V0001 | 300°C TMA–water, 500 cycles, 명목 gap 500 nm. 실제 박막 thickness profile; 해당 논문 sample 8, ESI Table S3에 제조/레이아웃 연결. https://zenodo.org/records/3974438 ; https://doi.org/10.1039/D0CP03358H | 실제 성장 두께, open fraction 독립 변화 식각 실험 아님. 저장소는 optical fit 불량점 제외를 명시. 이 세션에서 개별 원시 파일명과 point별 표준불확도 **not found** (저장소 직접 접근 429, 메타데이터 확인). | 측정 자료 구조 및 별도 ALD 수송 모듈 검증 후보 |
| ADJ-D2: Yim, Verkama, Puurunen, 2023, Zenodo 6997243 | 2022 PCCP Fig.4 계산 결과. 파일 DReaM-ALD_10.5281zenodo.6997243-Baseline.csv 및 동일 prefix의 Fig4a.csv–Fig4i.csv, 전체 xlsx. https://zenodo.org/records/6997243 | 500 nm 채널의 변수별 **시뮬레이션** 결과이며 계측기 불확도 해당 없음. 실제 파일 본문 수치 다운로드/확인하지 않음. 밀도 독립 실험 아님. | 코드 검증·재현·단위 시험 |
| ADJ-D3: Gayle et al., 2021, Chemistry of Materials | 원소 맵으로 ALD 침투; 무료 SI의 Note 1(p.2) pressure profile 예, Note 2(p.3) model parameters, Note 9(p.11) concave/convex 침투 깊이, Note 10(p.12) reaction probability 계산, Note 13(p.15) tortuosity 민감도. https://doi.org/10.1021/acs.chemmater.1c00770 | 다공체 침투이며 실제 etched bottom depth가 아님. SI 목차 및 자료 설명 확인; 예시 압력은 exact 값이 아님. 원시 point CSV·instrument U **not found**. | 공유 재고–내부 수송 결합의 실험 대조 사례 |
| ADJ-D4: Jakob et al., 2024, IJAMT | Fig.2 정규화 개구 깊이 분포; Fig.3 3D contour; Fig.4 개구 내부 편차; Fig.5b 큰 개구의 잔류 island; Fig.6 etch factor. Olympus LEXT 4000 confocal microscope, 27개 개구씩 분석, 각 중앙 영역 16분할. https://link.springer.com/article/10.1007/s00170-023-12677-3 | 마스크 고정, 독립 변화 변수는 전해액 유동. 개구율 factorial 실험 아님. 정규화 분모는 시편의 분석 트렌치 평균 깊이. Fig.4 whisker 25–75% 범위, Fig.6 whisker 95% CI; 기기 교정 표준불확도·raw CSV **not found**. | 공간/개구 내부 균일성의 관측 및 스트레스 시험 |
| ADJ-D5: Haimi, Ylivaara, Yim, Puurunen(2021), Applied Surface Science Advances 5, 100102 | LHAR ALD 상대 막 두께 프로파일, ED-EPMA 및 광학 reflectometry 비교, 절반 두께 도달 위치와 기울기. https://doi.org/10.1016/j.apsadv.2021.100102 ; https://research.aalto.fi/en/publications/saturation-profile-measurement-of-atomic-layer-deposited-film-by-/ | 서로 다른 측정 원리를 비교했다는 사실은 확인. 세부 수치표/기기 불확도와 density factorial 자료 **not found**. | 독립 관측 모형 대조의 설계 근거 |
| ADJ-D6: He et al., 2026, Advanced Science | 실제 Si Bosch: Methods §5.1, Table S1(mask 배열 설계), Fig.3a–b(밀도에 따른 angle/depth). https://doi.org/10.1002/advs.76723 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13383699/ | 폭과 density를 포함한 배열, loop 수를 달리한 실험. 고정 CD별 전체 교차 자료의 원시값·정확한 density 분모·정규화 상세 및 기기 교정 U **not found**. Data Availability는 합리적 요청 시 저자 제공이라고 명시. 공개 원시 측정표로 승격 금지. | 최신 식각 밀도 효과의 부분 검증 및 가상계측 참고 |

D2에서 Fig4a는 전구체 초기 부분압력, b는 pulse time, c는 전구체 몰질량, d는 film density, e는 adsorption density, f는 desorption probability, g는 sticking coefficient, h는 온도, i는 inert gas 부분압력의 개별 스윕이다. 이는 원시 실험값이 아니라 모형 재현용 계산 파일이다. 파일 리스트와 출처 https://zenodo.org/records/6997243 .

### 4.2 2026년 새로운 식각 논문을 잘못 활용하지 않기

Shuyan He, Lang Chen, Bo Wen, Yufeng Jin, Wei Wang(2026), Pattern-Aware Intelligence Enables Nondestructive, Rapid Quantification of High-Aspect-Ratio Silicon Etching, Advanced Science 13(57), e76723. 온라인 2026-07-20. DOI https://doi.org/10.1002/advs.76723 ; 저자 기관 https://ir.pku.edu.cn/handle/20.500.11897/800856 .

이 연구의 Methods에 명시된 명목 조건은 §3 표와 같다. 단면은 Zeiss Gemini 300 SEM으로 촬영했다. Fig.3b에서는 밀도 약 20% 아래 깊이 편차가 5% 이내이며, 84% 사례에서 17%를 넘었다고 보고했다. 논문은 장비 자체의 5% uniformity를 이유로 낮은 밀도 구간을 모델링 대상으로 택한다. 여기서 5%는 장비 균일성 설명이지 SEM 수직 스케일의 교정된 측정 표준불확도는 아니다. 저자 보고 평균 형상 예측 accuracy 93.96%는 깊이·각도·scallop을 포함하는 가상계측 결과이므로 이 수치에서 우리의 μm 단위 최대 깊이 오차나 개구율 민감도의 정확성을 추론할 수 없다. 명목 loop당 phase 시간, 실측 유량/RF 로그, 좌표별 절대 depth와 독립 교정 기록은 **not found**. 원문 발췌: https://pmc.ncbi.nlm.nih.gov/articles/PMC13383699/ ; https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.76723?af=R .

해석: 기존 고갈 모델을 이 데이터로 새롭게 시험할 가치는 있으나, 저밀도에서 얻은 가상계측 모델을 고밀도 영역에 외삽하면 저자가 지정한 적용 창을 벗어난다. 비교하려면 요청으로 받아야 하는 데이터에 mask map, 각 CD×density×loop×wafer 좌표, 절대 깊이, 프로파일, 원시 공정 로그와 장비/SEM 불확도를 추가로 확보해야 한다. 아직 요청·수령한 것은 아니다. 이번 보고서는 그래프 이미지 및 개별 raw point를 직접 열지 못해 수치 판독을 하지 않았다.

### 4.3 다른 산업의 실제 계측 설계에서 배울 지표

Jakob 논문의 Fig.2에서는 개구간 편차를, Fig.4에서는 개구 내 편차를 보고했다. 이를 식각 엔진에서 다음처럼 정의한다(프로젝트용 재정의).

$$
d_{wi}=\frac{h_{wi}}{\bar h_w},\quad
\bar h_w=\frac{1}{N_w}\sum_{i=1}^{N_w}h_{wi},\quad
m_{wi\ell}=\frac{|h_{wi\ell}-\bar h_{wi}|}{\bar h_{wi}}.
$$

$w$는 웨이퍼 ID(이 절에서 폭 기호와 다름), $i$는 개구 또는 지정 영역, $\ell$은 개구 내부의 측정 조각, $h$ [μm], $N_w$는 비교 대상 개구 개수, $\bar h_{wi}$는 동일 개구의 조각 깊이 평균. 양의 분모에서만 $d,m$을 정의한다. 절대 깊이 오차는 별도 유지한다. 위 분모들은 Jakob et al.의 실험에 대응하는 지표로, 당사 웨이퍼의 허용 기준은 아니다. https://doi.org/10.1007/s00170-023-12677-3 .

전해 가공에서 공급 방식 변화로 거시 편차가 줄어든 것은 관측 결과이다. 저자들은 기포 및 물질수송을 설명으로 제시했지만 모든 인과를 직접 계측한 것은 아니다. 기포를 플라즈마 microloading에 그대로 넣지 않는다. 대신 밀도만으로 설명하지 못하는 공급 편향을 별도 변인으로 다루고, wafer rotation 또는 위치 교환 실험으로 검증한다.

## 5. 동적 모델 식별성·운용과학: 가장 값싼 다음 실험을 선택

### 5.1 적합과 독립 검증은 다른 문제

Villaverde, Pathirana, Fröhlich, Hasenauer, Banga(2022; 온라인 2021), A protocol for dynamic model calibration, Briefings in Bioinformatics 23(1), bbab387은 구조적 식별성, 모델 적합 및 실질 식별성, 예측 불확도를 구분하고 코드 및 모델 예제를 제공한다. 특히 측정한 출력의 예측은 정밀해도 내부 상태는 불확실할 수 있다는 사례를 보고한다. https://doi.org/10.1093/bib/bbab387 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8769694/ .

S105의 첫 모델에서 정상 단일 셀과 고정 레시피만 관측하면,

$$r(A)=\frac{Yk_sG}{C_s(L+k_s A)}=\frac{r_0}{1+\beta A},\quad r_0=\frac{Y k_sG}{C_s L},\quad \beta=k_s/L.$$

$r$ [m/s], $r_0$ [m/s], $\beta$ [m⁻²], $A$ [m²]. 무한히 정밀한 깊이 데이터가 있어도 이 함수가 주는 독립 결합값은 원칙적으로 $r_0,\beta$뿐이다. 예컨대 $(G,L,k_s)$에 같은 양의 배율 $a$를 곱하고 $Y$를 $Y/a$로 바꾸면 이 식은 동일하다. 양의 계수의 가능한 구간 내에서도 복수 파라미터 조합이 동일 출력 곡선을 만들 수 있다. 이 결과는 식에서 직접 도출했다. $c(t)$ 계측, 독립 $k_s$ 또는 $Y$, 시간 응답의 $\tau$ 등이 추가되어야 이 등가성이 깨지는지 확인할 수 있다. 다른 센서를 늘리더라도 독립 정보가 추가되지 않는다면 해결되지 않는다.

**등록 규칙:** 독립 측정(DIRECT), 독립 실험을 통해 산출(DERIVED_INDEPENDENT), 깊이 자료로 적합(FIT_EFFECTIVE), 문헌에서 차용(PRIOR_OTHER_TOOL), 합성/시험(ASSUMED_TEST)으로 분류한다. 하나의 최종 깊이 자료로 맞춘 파라미터를 별도의 실제 물성 증거로 표기하지 않는다. 이 규칙은 시스템 생물학의 관측/파라미터 계약을 채택한 프로젝트 제안이다. https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.1515/jib-2026-0004 .

### 5.2 Fisher 정보와 실험 비용

Friso & Galvanin(2024), Computers & Chemical Engineering 187, 108724는 후보 실험을 Fisher 정보 기반으로 순위화하는 방법을 제안했다. Wang, Peng, Hughes, Bhattacharyya, Bernal Neira, Dowling(2024), Computers & Chemical Engineering 189(기사 108786; 월/기사번호 확인), CO2 포집 및 반응 kinetics 사례에서 측정 비용과 정보량을 함께 고려하는 혼합정수 최적화 방법을 연구했다. 출처 https://doi.org/10.1016/j.compchemeng.2024.108724 ; https://doi.org/10.1016/j.compchemeng.2024.108786 . Wang, Armaou, Rioux(2024), Computer Aided Chemical Engineering 53, 3481–3486은 동적 분산 반응기에서 입력과 센서 위치를 함께 설계했다(고충실도 생성 합성 자료 사례, 실험 검증으로 오인 금지). https://doi.org/10.1016/B978-0-443-28824-1.50581-0 .

우리 경우의 정식화(제안): 양의 기준 계수 $\theta_{j,\rm ref}$로 무차원 로그변수 $z_j=\log(\theta_j/\theta_{j,\rm ref})$를 만든다. 후보 실험 $e$에서 관측 예측 벡터 $\mathbf y_e$와 공분산 $\Sigma_e$가 있으면

$$S_{e,ij}=\frac{\partial y_{e,i}}{\partial z_j},\qquad
\mathcal I_e=S_e^T\Sigma_e^{-1} S_e,\qquad
\mathcal I(\mathcal E)=\mathcal I_0+\sum_{e\in\mathcal E}\mathcal I_e.$$

$S$의 각 행은 관측량의 단위(예: μm, Pa, mol/m³)를 갖고 $\Sigma_e$의 각 원소는 두 관측량 단위의 곱이다. $\mathcal I$는 무차원 로그 파라미터에 대해 무차원으로 정리된다. 실험 사이가 독립이라는 조건에서만 단순 합산한다. $\mathcal I_0$는 독립 사전 계수 정보이며, 없는 경우 0으로 둔다. 구조적 영고유값을 작은 정규화 상수로 가려서 식별 가능으로 선언하지 않는다.

비용 제한 하의 D-optimal 설계:

$$\max_{x_e\in\{0,1\}} \log\det\left(\mathcal I_0+\sum_e x_e\mathcal I_e\right),\quad \sum_e x_e C_e\le B.$$

$C_e$ [원 또는 장비시간], $B$ 동일 단위 예산, $x_e$ 실험 선택. 목적식은 양의 정부호 정보행렬에서만 정의한다. 가장 작은 고유값(E-optimality), 특정 깊이 대비의 예측 분산, profile likelihood를 추가 점검한다. 2026년 Denis, Theodoropoulos, Vande Wouwer, Computers & Chemical Engineering 208, 109581은 사전 파라미터 불확도와 관측 노이즈를 결합한 강건한 설계를 제안한다. https://doi.org/10.1016/j.compchemeng.2026.109581 . 본 보고서는 초록과 기관 서지 확인 범위이며 구현의 정확한 계산 시간 또는 etch 적용 성능은 **not found**.

### 5.3 가상의 비용/정보 예시(출판된 수치 아님)

무차원 두 파라미터에 대한 whitened sensitivity를 임의로 아래처럼 두고, 한 행 관측당 비용을 가정한다. 이는 실제 식각 자료를 적합한 것이 아니다.

| 후보 | sensitivity 행 | 상대 비용 | 역할 |
|---|---|---:|---|
| A 동일 레시피의 깊이 재측정 | (1,1) | 1 | 총 민감도, 기존 자료 반복 |
| B 다른 밀도의 깊이 | (1,0.9) | 1 | 거의 같은 방향 |
| C 농도/수송 독립 측정 | (0,1) | 3 | 다른 방향 |

A+B의 정보행렬은 두 행의 외적 합이며 determinant는 $(1\times0.9-1\times1)^2=0.01$. A+C는 determinant 1이다. 제안된 예의 상대 비용은 각각 2, 4이며, 예산 4이면 A+C가 정보량 면에서 더 유리하다. 실제 프로젝트의 비용과 sensitivity는 **not found**. 연구의 의미: 한 가지 관측을 많이 반복하는 것보다 다른 상태에 대한 관측이 독립 계수 식별에 더 가치 있을 수 있다. 방법 근거 https://doi.org/10.1016/j.compchemeng.2024.108786 ; https://doi.org/10.1093/bib/bbab387 .

### 5.4 모델 판별 자체를 실험의 목표로 설정

$M_0$=기존 density-only, $M_1$=바닥 수송 저항 포함, $M_2$=지역 재고 및 측벽 손실 포함의 사전 후보에 대해, 어떤 레시피가 모델의 예측 차이를 가장 크게 만들지 검토한다.

$$
D_{ab}(e)=(\hat{\mathbf y}_a-\hat{\mathbf y}_b)^T
\Sigma_e^{-1}(\hat{\mathbf y}_a-\hat{\mathbf y}_b).
$$

$D_{ab}$ [무차원], $\hat{\mathbf y}_a,\hat{\mathbf y}_b$는 동일 관측 정의의 모델별 예측. 실제 실험 전에는 파라미터 사전 범위 내에서 예측 차이가 견고한지 확인한다. 큰 $D_{ab}$가 모델의 실제 정확도 자체를 의미하지는 않는다. 최종 실험 비용 및 안전·장비 범위 제약을 함께 사용한다. 이는 운용과학의 실험 선택 원리를 전용한 설계이며, 최적 식각 실험으로 검증된 것은 아니다. 관련 동적 모델 실험계획 https://doi.org/10.1016/B978-0-443-28824-1.50581-0 ; https://doi.org/10.1016/j.compchemeng.2024.108724 .

## 6. (e) 보류 검증: 데이터 누설, 불확도, 의사결정 목적

### 6.1 최신 가상계측과 물리 모델의 역할을 구분

Park, Seong, Park, Noh, Lee, Bae, Roh, Seo, Song, Kim(2024), Plasma Physics and Controlled Fusion 66(2), 025014는 OLED 및 반도체 공정의 PI-VM에 플라즈마 domain knowledge를 반영했다. 물리 의미의 입력과 진단을 결합하는 발상을 전용할 수 있다. https://doi.org/10.1088/1361-6587/ad1ae5 ; 저자 연구실 https://snupal.snu.ac.kr/publication/data-driven-plasma-science-based-plasma-etching-process-design-in-oled-mass-production-referring-to-pi-vm/ . 이 논문의 저자 기관 초록은 공정 설계 적용을 보고하지만 당사 데이터의 성능을 증명하지 않는다.

2026 He et al.은 여러 패턴 스케일의 상호관계를 활용하여 얕은 구조의 관측으로 깊은 구조의 형상을 추정하는 가상계측 방식을 제시한다. https://doi.org/10.1002/advs.76723 . 단면의 일부 실측이 입력인 역추정 모델은 가스/RF/시간만으로 신규 물질 변환을 예측하는 순방향 모델과 다르다. 전체 wafer 보류 전에 해당 wafer의 측정 깊이를 입력하면 순수 순방향 holdout으로 인정할 수 없다.

따라서 역할을 분리한다.

- simulator: 입력 이력/geometry/초기 상태에서 미래 깊이를 계산한다.
- estimator: 실제 센서와 제한된 단면 자료로 잠재 농도 또는 깊이를 추정한다.
- verifier: 두 모델과 독립 실측 간 오차를 평가한다. estimator의 출력만으로 simulator를 승인하지 않는다.
- optimizer: 검증된 운전 창에서만 설정 후보를 생성한다. OOD 조건에 대해 정확성 인증이나 가상계측 기반 실제 공정 변경을 자동 시행하지 않는다.

위의 분리와 금지 규칙은 프로젝트 제안이다. 기술 근거는 두 VM 연구 및 동적 식별 프로토콜 https://doi.org/10.1093/bib/bbab387 .

### 6.2 구체적 보류 사례 H-ADJ-01: 밀도와 폭의 교차 및 입력 이력

새 독립 실험을 사전등록하는 계획이다. 출판된 식각 실험의 재현이라고 주장하지 않는다. He et al.의 폭·밀도·loop 설계, Jakob et al.의 동일 폭에서 공급 조건 대조, 동적 실험 계획의 입력 변화 원리를 활용한다. https://doi.org/10.1002/advs.76723 ; https://doi.org/10.1007/s00170-023-12677-3 ; https://doi.org/10.1016/B978-0-443-28824-1.50581-0 .

실제 식각 장비, 가스종 및 안전 승인 레시피가 주어지지 않았으므로 명목 입력값은 승인된 reference recipe의 배율로 명확히 정의한다. 아래 수치들은 신규 시험을 설명하기 위한 제안이며, 검증된 장비 운전 범위가 아니다. 실제 참조 레시피의 절대 Q/RF/p/T 수치 및 실제 결과는 **not found**. 사전에 입력 파일의 실제 숫자를 채울 수 없으면 H-ADJ-01을 실행/합격 판정하지 않는다.

| 항목 | 동결할 계약 |
|---|---|
| 공정 | 단일 재료, 승인된 연속 중성종 중심 dry etch 기준 레시피 $u_0=(Q_{s,0},P_{\rm src,0},P_{\rm bias,0},p_0,T_0)$, 명목 기준 시간 $T_{\rm ref}>0$ [s]. Bosch를 사용한다면 별도 H-ADJ-02로 분리하여 D/E phase 전체 이력을 동결. |
| 초기 상태 | 웨이퍼 ID, chamber conditioning과 pre-equilibration 로그, 실제 mask CD/초기 두께 및 깊이, 압력·온도·절대 또는 교정된 농도 초기값. $h_i(0)$은 0 가정 대신 실측값. |
| 교정용 마스크 | 국소 개구율 목표 0.05, 0.15, 0.30; monitor 폭 $w_0$와 $2w_0$; 전역 개구율 동일하게 dummy 조정. $w_0$는 기존 공정 허용 치수로 결정. 위치 교환 마스크와 최소 두 개의 서로 다른 배치. |
| 보류용 마스크 | 새로운 wafer/배치, local $f=0.10,0.20,0.25$, 각 영역에 폭 $w_0$와 $2w_0$ monitor, 원래 calibrating mask와 다른 이웃 배치; global $F_{\rm W}$ 동일. 모든 local f는 모니터 포함 전체 지역 투영면적 분모. 실제 CAD 계산값 사용. 밀도와 폭이 함께 바뀌지 않도록 dummy를 따로 설계. |
| H-ADJ-01 입력 이력 | $t/T_{\rm ref}\in[0,0.25)$: $u_0$; $[0.25,0.50)$: 승인된 etchant flow $1.10 Q_{\rm etch,0}$, 나머지 가스 및 RF/p/T 명령은 기준 유지; $[0.50,0.75)$: $u_0$; $[0.75,1.00]$: $0.90 Q_{\rm etch,0}$, 나머지 기준. 이는 명목 piecewise 계획. 어떤 단계가 안전/검증 창 밖이면 실행하지 않고 별도 사전계획이 필요. |
| 시간 경계 | pump/purge/conditioning은 t=0 이전 이력으로 보존. 가스 전환 응답과 RF on/off 실제 타임스탬프를 적재한다. Tref는 승인 reference의 절대 식각 경과시간. 명목 이력만으로 정확도 검증하지 않는다. |
| actual 입력 동결 | 시간별 모든 기체 $Q_s(t)$ [sccm], RF source/bias forward/reflected [W], p [Pa], T [K], geometry [m], 초기값의 실제 readback 파일을 깊이 파일 공개 전 동결. 실제 입력이 허용 범위를 벗어난 경우 사전 정의된 invalid/OOD 판정. |
| 예측 관측 | 두 폭 × 세 밀도의 위치별 최종 $h_{wi}(T_{\rm ref})$ [μm], 동일 폭/서로 다른 density의 대비 $\Delta h$ [μm]; 저/고 부하 대비가 달라지는지. 희생 wafer를 쓸 경우 별도 시간의 깊이도 예측하되 독립 wafer ID 보존. |
| 진실 자료 | 독립 측정팀의 SEM 또는 접근 가능한 profiler로 절대 깊이·기준면·좌표·반복 측정 및 교정 정보를 보존. 계측법이 달라지면 observation model과 bias 교정 분리. 원시 파일은 모델 동결 전 비공개. |
| 통계 단위 | wafer/run가 독립 보류 단위. 같은 wafer의 여러 die를 독립 replicate로 세지 않는다. 독립 wafer 개수는 교정 데이터의 between-wafer 변동 및 사전 정한 오차/검출력으로 결정. 실제 개수 **not found**. |
| 동결 순서 | 모델 버전·계수·validity envelope·입력 hash·예측 파일 hash·측정/결측/오차 규칙·tolerance 동결 → 독립 결과 열람 → 판정. |

밀도 0.20을 별도로 선택한 이유는 He의 모델 운전 창 경계 근처라는 참고일 뿐, 동일 장비의 진짜 경계가 0.20이라는 가정이 아니다. 본 실험의 가장 큰 강점은 폭 고정 밀도 변화와 밀도 고정 폭 변화를 같이 관측하면서 새로운 입력 이력까지 보류한다는 점이다. 위험은 새로운 레시피 변화에 대한 충분한 교정 창이 없을 수 있다는 점이다. 따라서 보류 전에 입력 범위 안인지 확인하되 깊이 결과는 확인하지 않는다. 범위 밖이면 예측 외삽 스트레스 시험으로만 보고한다.

### 6.3 관측·오차 단위와 밀도 대비

$N_w$개의 유효 사전 지정 위치가 있는 wafer $w$에서 $e_{wi}=\hat h_{wi}-h_{wi}$ [μm], $G$개의 독립 보류 wafer가 있다고 하자.

$$\operatorname{RMSE}_w=\sqrt{\frac{1}{N_w}\sum_i e_{wi}^2},\quad
\operatorname{RMSE}_{\rm wafer}=\sqrt{\frac{1}{G}\sum_w\operatorname{RMSE}_w^2},\quad
E_{\max,w}=\max_i |e_{wi}|.$$

모두 μm. 웨이퍼 가중 평균은 위치가 많은 웨이퍼의 지배를 막기 위해 본 보고서가 선택한 집계이다. 특정 제품의 면적/품질 가중치가 요구되면 별도 지표로 정의하고 사후에 바꾸지 않는다.

$$e_{\Delta,w,ij}=(\hat h_{wi}-\hat h_{wj})-(h_{wi}-h_{wj}),\quad
u_\Delta^2=u_i^2+u_j^2-2\operatorname{Cov}(h_i,h_j).$$

동일 폭/같은 웨이퍼에서 $f_i\ne f_j$인 위치 쌍의 대비 오차와 측정 불확도, 단위 각각 μm 및 μm². 여기서 $u_i$는 해당 깊이의 측정 표준불확도, 공분산 단위 μm². 공통 스케일·기준면 오류와 국소 물리 산포를 구별한다. 평가 시 가능한 밀도 대비의 모든 조합을 사후 선택하지 않고 사전 등록한다. 관련 계측 일반 원칙은 기존 S105의 JCGM 100 https://doi.org/10.59161/JCGM100-2008E ; 인접 계층 통계 근거 https://doi.org/10.1080/01621459.2022.2060112 .

### 6.4 합격 공차: 의료기기 모델 신뢰성에서 전용

FDA CDRH(2023-11-16), Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, 공식 가이드. 모델이 사용되는 문맥과 의사결정 위험에 비례해 신뢰성 증거를 요구하는 물리/기전 모델의 프레임워크이다. standalone AI에 그대로 적용하는 지침이 아니다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534 .

우리 공정에 법적으로 적용되는 의료기기 규격이라는 뜻이 아니라, 정확도 증거를 사용 목적에 연결하는 방법을 전용한다.

| 사용 목적 | 결과를 보기 전에 정할 허용 기준 | 근거 부족 시 |
|---|---|---|
| 게임의 상대 물질 변화 | 깊이 추세, 물질 보존, 밀도 대비 방향, 수치 안정성을 사전 계약 | 물리 정확도 인증 표시 금지 |
| 생산성 모의 및 불량 탐지 | 목표 깊이와 density contrast의 허용 오차, false negative 비용, 공정 결측 규칙 | 실제 측정 불확도와 실패 검출 한계 기록 |
| 실제 설정값 추천 | 후속 공정의 최소 허용 depth/CD 및 공정 책임자가 배정한 모델 오차 budget, 위험한 영역별 최대 오차 | OOD 또는 독립 검증 미완료이면 설정 추천 제한/보류 |

구체적으로 후속 공정의 공차 $\delta_{\rm product}$ [μm]를 모델, 계측, 장비 변동 등에 배분한 뒤 $\delta_h,\delta_\Delta$ [μm]를 고정한다. 제품/공정 위험에 따른 실제 승인 공차는 **not found**. 아래 예는 계산 규칙만 제안한다.

$$|e_{wi}|+U_{{\rm val},wi}\le\delta_h,\quad
|e_{\Delta,w,ij}|+U_{\Delta,w,ij}\le\delta_\Delta.$$

$U_{\rm val}$은 실험·입력·계수 및 수치 오차의 합의된 검증 불확도, $U_\Delta$는 대비의 확장 검증 불확도, 모두 μm. 상관과 여러 위치의 동시 비교를 고려한다. 하한 $|e|-U>\delta$이면 fail, 그 사이는 inconclusive로 남긴다. 모델 형식 오류를 사후에 과대한 U로 넣어 합격을 만들지 않는다. 예를 들어 **가상** $\delta_h=2$ μm, $U=0.5$ μm일 때 $|e|\le1.5$ μm이어야 첫 규칙을 만족한다. 이 수치는 실제 사양이 아니다. 원칙의 근거 https://doi.org/10.59161/JCGM106-2012 ; FDA 가이드 위 URL. 수식은 우리 계약이며 FDA가 etch에 지정한 식이 아니다.

### 6.5 통계/ML: wafer 단위 예측구간의 보정

Angelopoulos & Bates(2023), Foundations and Trends in Machine Learning, Conformal Prediction: A Gentle Introduction, pp.494–591, https://doi.org/10.1561/2200000101 은 교환가능 자료에서의 분포 비의존 예측구간을 설명한다. Dunn, Wasserman, Ramdas(2023), Journal of the American Statistical Association 118, 2491–2502는 그룹 내부 관측을 독립 자료로 보는 문제를 다루며 계층적 예측 집합을 연구한다. https://doi.org/10.1080/01621459.2022.2060112 .

S105의 단순한 적용(본 보고서 제안): 모델의 학습·교정 파라미터를 이미 고정하고, 별도의 독립 calibration wafer $g=1,\ldots,n$에 대해 사전 정한 동일 측정 패널에서

$$s_g=\max_{i\in\mathcal P_g} |\hat h_{gi}-h_{gi}|,\quad k=\lceil(n+1)(1-\alpha)\rceil,\quad q=s_{(k)}.$$

$s_g,q$ [μm], $\alpha$ [무차원] miscoverage 목표, $s_{(k)}$는 $n$개 wafer 점수의 k번째 순서통계량. $k>n$이면 $q=+\infty$로 처리. 새 wafer의 동일 패널에 대해 $[\hat h_i-q,\hat h_i+q]$를 만들면, calibration wafer와 새 wafer의 점수가 교환가능하다는 조건 아래 해당 패널을 함께 포함할 확률을 보정할 수 있다. 모형 구조와 관측 오차가 섞인 관측 예측구간이지 참 물리 상태의 불확도 또는 조건별/모든 미래 레시피의 보장은 아니다.

90% 목표의 예에서 $k\le n$이면 최소 $n=9$의 독립 calibration wafer가 필요하다. 95%에서는 최소 $n=19$. 이는 위 순서통계량에서 계산한 수학적 유한 구간 최소조건이며 실제 충분한 실험 수 또는 정밀도 보장이 아니다. 상기 He et al.의 자료에서 이러한 독립 calibration wafer 개수와 당사 적용 coverage는 **not found**.

2024년 Angelopoulos, Barber, Bates, ICML 2024 PMLR 235, 1616–1630은 시간에 따라 변하는 online conformal 보정 방법을 연구했다. https://proceedings.mlr.press/v235/angelopoulos24a.html . 시간 평균 retrospective coverage를 장비 drift 직후의 안전 보장으로 해석해서는 안 된다. 장비 유지보수 및 chemistry 변화 이후 calibration set의 교환가능성을 재점검하고 필요시 신규 보류 검증을 요구한다.

### 6.6 의료·통계 시각의 실패 원장

실패 분류를 관측/구조/수치/사용범위로 나눈다.

| 코드(제안) | 검사 |
|---|---|
| DATA_INCOMPLETE | 실제 Q/RF/time 또는 초기 geometry/불확도 누락 |
| NONIDENTIFIABLE | 결합 계수만 식별됨, 민감도 rank 또는 profile이 불충분 |
| MODEL_FORM_FAIL | 같은 입력의 밀도 대비 부호·AR·시간 history가 반복적으로 불일치 |
| NUMERICAL_FAIL | 비물리 음수·물질수지 위반·시간 수렴 실패 |
| OUT_OF_DOMAIN | 측정 또는 독립 검증 창 밖, 새로운 chemistry/장비/형상 |
| INCONCLUSIVE | 공차와 불확도의 중첩으로 pass/fail 판별 불가 |
| PASS_FOR_CONTEXT | 동결 목적 및 모델/장비/조건 범위에 한해서만 승인 |

이 상태표는 FDA의 목적·신뢰성 프레임워크 및 Villaverde의 calibration/identifiability 분리에서 착안한 프로젝트 설계이며 규제기관 코드가 아니다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1093/bib/bbab387 .

## 7. 2021–2026 동향과 공통 엔진에 넣을 순서

### 7.1 시간 순 정리

| 연도 | 변화/연구 | 우리에게 실제로 이전되는 것 |
|---|---|---|
| 2021 | 촉매 수송 독립 측정 및 에어로젤 ALD의 챔버-기공 고갈 결합, PEtab v1 | 독립 실험과 전체 재고, 조건/관측/파라미터 데이터 계약. https://doi.org/10.1016/j.cattod.2020.04.056 ; https://doi.org/10.1021/acs.chemmater.1c00770 ; https://doi.org/10.1371/journal.pcbi.1008646 |
| 2022 | 동적 calibration protocol, ALD 변수별 profile simulation | 식별성 검사와 포화 프로파일의 조건부 비교. https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.1039/D1CP04758B |
| 2023 | DReaM-ALD 공개 코드/CSV, DR-BTR 모델 형식 비교, FDA 최종 신뢰성 가이드, 계층 통계 | 코드 재현과 실측 검증 분리, 위험별 승인, wafer group split. https://zenodo.org/records/7759195 ; https://zenodo.org/records/6997243 ; https://doi.org/10.1039/D3CP01829F ; https://doi.org/10.1080/01621459.2022.2060112 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 2024 | Kn 전 영역의 ALD 비교, PCB 유동 제어, 정보량-비용 최적화, OLED PI-VM | 수송 레짐 flag, 거시/미시 관측 분리, 최소 비용 독립 계측, 관측 모듈. https://doi.org/10.1039/D4CP00131A ; https://doi.org/10.1007/s00170-023-12677-3 ; https://doi.org/10.1016/j.compchemeng.2024.108786 ; https://doi.org/10.1088/1361-6587/ad1ae5 |
| 2025 | Kim & Kramer, 물리 상태 제약을 내장한 operator inference, Journal of Computational Physics 543, 114418 (char combustion) | 농도 양성·보존식 등의 구조적 제약을 가진 ROM 후보. 해당 연소 검증 결과를 식각에 전용하지 않음. https://doi.org/10.1016/j.jcp.2025.114418 |
| 2026 | He et al.의 패턴 인식 가상계측, Denis et al. 강건 실험계획, Pathirana et al. PEtab v2 | 밀도 범위의 비선형성에 따른 OOD, 파라미터/측정 불확도에 강건한 계획, 다단계 입력 기록. https://doi.org/10.1002/advs.76723 ; https://doi.org/10.1016/j.compchemeng.2026.109581 ; https://doi.org/10.1515/jib-2026-0004 |

### 7.2 ML 축약 모델을 추가할 때의 순서

Kim & Kramer(2025), Physically consistent predictive reduced-order modeling by enhancing operator inference with state constraints, Journal of Computational Physics 543, 114418은 복합 연소 계산에서 물리 상태 제약을 내장한 저차 모델을 제안한다. 저자의 사례에서 안정성과 예측을 개선했으나 식각 자료 및 계수에 대한 독립 실험 근거는 아니다. 논문 Data Availability는 요청 제공이라고 되어 있다. https://doi.org/10.1016/j.jcp.2025.114418 ; 저자 기관 https://escholarship.org/uc/item/3vx5d235 .

공통 엔진에서는 처음부터 데이터 기반 고차 모델을 채택하지 않고, 보존형 회색상자의 수송 저항 또는 관측식을 보정하는 제한된 잔차 모델을 후보로 둔다. 예를 들어

$$K_i^{\rm hybrid}=K_i^{\rm physical}\exp[\delta_\psi(u,\text{geometry})],\quad
J_i=K_i^{\rm hybrid}c_i.$$

$\delta_\psi$ [무차원]은 학습된 잔차, $K_i$ [m/s]는 음수가 되지 않는다. 다만 $\exp$만으로 실제 공급량/고체 제거의 보존성이 자동으로 보장되는 것은 아니다. 지역 재고 수지에 같은 J를 연결하고 추가 제약을 점검한다. 외삽에서는 $\delta_\psi$의 승인 범위 및 물리 한계를 검사한다. 실제 플라즈마에서 이 잔차의 계수, 학습 자료량, 계산 시간 개선과 heldout 오차는 **not found**. 이 식은 Kim & Kramer의 알고리즘 재현이 아니라 물리 제약 학습 원리를 차용한 제안이다.

### 7.3 PEtab 2.0을 참고한 연구 라이브러리의 단일 계약

Pathirana, Fröhlich, Persson, Bergmann, König, Lang, Bang, Kemmer, Hasenauer, Weindl(2026), Journal of Integrative Bioinformatics, article 20260004, PEtab v2는 다수 단계/조건/초기평형·관측/노이즈·파라미터 prior 등의 표현을 확대한다. https://doi.org/10.1515/jib-2026-0004 ; 명세 https://petab.readthedocs.io/en/latest/v2/documentation_data_format.html .

그 형식을 참고하되 반드시 생물학 전용 도구나 SBML로 식각 엔진을 바꿀 필요는 없다. 기존 Modelica/FMI와 자체 모델의 외부 연결 방식과 독립적인 검증 manifest로 구현할 것을 제안한다.

| 파일/테이블 개념 | 필수 필드(제안) |
|---|---|
| conditions | recipe_id, tool_id, material_id, phase, timestamp_s, gas_species, MFC_readback_sccm, ref_T_K, ref_p_Pa, RF_source/bias_W, p_Pa, T_K, conditioning |
| geometry | wafer_id, region_id, feature_group_id, x_m, y_m, A_total_m2, A_open_m2, width_m, initial_depth_m, layer_thickness_m, layout_hash |
| parameters | symbol, value_SI, unit, uncertainty, covariance_id, source_URL, figure/table, measured_condition, evidence_type, independent_dataset_id, validity_envelope |
| observables | observable_id, formula, unit, denominator, instrument_id, noise_model, calibration_id, coordinate mapping |
| measurements | experiment_id, wafer_id, time_s, region_id, feature_id, observable_id, measured_value, unit, uncertainty, raw_hash, missing_rule |
| runs | input_hash, model_hash, solver, dt_s, phase state, mass_residual_mol, prediction_hash, split_role |
| verdict | context_of_use, tolerance_h_um, tolerance_delta_um, error aggregation, uncertainty, outcome, review_id, evidence links |

이 데이터 계약은 S105 한 공정뿐 아니라 공통 물리 엔진의 여러 물질 변환에 재사용하기 위한 제안이다. 특정 내부 저장소 구조를 확인하거나 수정한 것은 아니다.

### 7.4 구현 우선순위와 중단 기준

1. P0: 기존 M0/M1/M2와 ADJ-M1의 저 AR/동일 밀도/zero source/zero active area 극한 테스트; 공통 엔진에 보존형 교환 포트와 상태 저장. 계산 검증 자료 ADJ-D2를 별도 ALD 어댑터에서 재현하는 시험 설계. 실제 실행 결과 **not found**. https://zenodo.org/records/6997243 ; https://doi.org/10.1039/D1CP04758B .
2. P1: 독립 수송/표면 반응/농도 응답 실험 후보 생성. 식별성 판정부터 하고 직접 측정/유효 fit 분리. https://doi.org/10.1016/j.cattod.2020.04.056 ; https://doi.org/10.1093/bib/bbab387 .
3. P2: 신규 공개 자료 중 He Fig.3와 ADJ-D1/3/4를 적절한 등급으로 등록. He 원시 데이터를 실제 확보하기 전에는 물리 합격 판정 금지. https://doi.org/10.1002/advs.76723 ; https://zenodo.org/records/3974438 ; https://doi.org/10.1021/acs.chemmater.1c00770 ; https://doi.org/10.1007/s00170-023-12677-3 .
4. P3: H-ADJ-01 실제 장비/계측/목적별 사전 계약을 채우고, 독립 wafer에서 model comparison. 실패하면 해당 구조 또는 운전 창을 기각하거나 계측 부족을 구별. https://doi.org/10.1080/01621459.2022.2060112 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .
5. P4: 반복 시뮬레이션 비용이 문제가 되고 고충실도/실험 데이터가 확보될 때만 상태 제약 ROM/잔차 모델의 추가 가치를 독립 평가. https://doi.org/10.1016/j.jcp.2025.114418 .

## 8. 자료 접근 한계 및 최종 판정

이번 조사에서 새로운 중심 근거는 촉매 실험, ALD의 수송 레짐 비교 및 공개 프로파일, PCB 전해 가공 실험, 동적 모델의 식별성·측정 비용 연구, FDA 신뢰성 가이드, 계층 예측 구간, OLED 및 최신 Si 식각 가상계측이다. 기존 보고서의 핵심 고전 논문은 연결을 설명하는 경우에만 제한적으로 재사용했다.

출판사 HTML을 직접 열어 Jakob et al. 본문(실험과 Fig.2–6 설명) 및 FDA 공식 가이드 페이지를 확인했다. ALD 관련 RSC 원문과 최근 식각 논문은 검색에 표시된 초록 및 상세 본문 발췌·저자 기관 서지를 대조했다. RSC/Wiley/PMC 일부 직접 열기 제한, Zenodo 직접 열기 429 제한이 있었다. 공개 저장소의 파일명과 공개 여부는 검색 메타데이터에서 확인했지만 원시 CSV를 다운로드하여 수치를 재계산하지 못했다. 전문 확인이 제한된 연구는 초록/발췌 수준의 결과만 근거로 사용했다. 어떤 계수도 당사 장비에서 실험적으로 측정하지 않았다. 보류 사례, 임의 수치 예시, 저항 및 공간 네트워크 식은 제안 또는 직접 수학 유도이며 실행 성능 또는 외부의 인증 결과가 아니다.

아직 필요한 근거: (1) 동일 플라즈마 장비에서 독립적으로 계측한 $G,L,k_s,Y,D_{\rm eff},g_{ij},k_w$ 완전 집합 **not found**; (2) 고정 CD×독립 밀도×시간의 절대 깊이 raw table과 추적성 있는 계측기 불확도 및 완전 실제 recipe history **not found**; (3) 당사 재료/장비별 독립 held-out 합격 결과 **not found**; (4) 범용 최대 AR/개구율 및 RF/유량 적용 한계 **not found**; (5) 실제 제품 목적에서 할당한 허용 오차 및 실험 비용 **not found**. 2026년 연구의 가상계측 성능, ALD 반응확률, PCB 전해 가공 수치는 이 부족한 증거를 대신하지 않는다.

## 9. 최종 — 이 시각이 우리 경우에 바꾸는 것 → 근거 URL

| ID | 변경할 결정 | 출처 URL |
|---|---|---|
| S105-A01 | 공정 공통 모델을 공유 재고–공간 교환–개구 수송–표면반응 포트로 구분 | https://doi.org/10.1021/acs.chemmater.1c00770 ; https://doi.org/10.1016/j.cattod.2020.04.056 |
| S105-A02 | 단일 AR 경험식 대신 Kn/수송·반응 저항과 측벽 소비 여부를 적용 창에 기록 | https://doi.org/10.1039/D4CP00131A ; https://doi.org/10.1039/D3CP01829F |
| S105-A03 | 촉매 연구 방식처럼 수송계수는 별도 실험과 geometry 해석으로 제약; 깊이 적합치와 구별 | https://doi.org/10.1016/j.cattod.2020.04.056 ; https://doi.org/10.1093/bib/bbab387 |
| S105-A04 | 개구 간/개구 내 편차와 흐름 방향·위치·밀도 변수를 분리 | https://doi.org/10.1007/s00170-023-12677-3 |
| S105-A05 | 측정 데이터와 모형 계산 CSV 및 가상계측 자료의 근거 등급을 별도 등록 | https://zenodo.org/records/3974438 ; https://zenodo.org/records/6997243 ; https://doi.org/10.1016/j.apsadv.2021.100102 ; https://doi.org/10.1002/advs.76723 |
| S105-A06 | 비식별 파라미터를 탐지하고 비용 제약 아래 독립 정보가 큰 실험과 센서를 선택 | https://doi.org/10.1093/bib/bbab387 ; https://doi.org/10.1016/j.compchemeng.2024.108724 ; https://doi.org/10.1016/j.compchemeng.2024.108786 ; https://doi.org/10.1016/j.compchemeng.2026.109581 |
| S105-A07 | OLED/Si 가상계측을 관측용으로만 결합, 다른 장비의 회귀계수나 저밀도 창을 무비판 전용하지 않음 | https://doi.org/10.1088/1361-6587/ad1ae5 ; https://doi.org/10.1002/advs.76723 |
| S105-A08 | 새로운 wafer 단위의 holdout, 밀도 대비 오차 및 그룹 단위 불확도를 사전 등록 | https://doi.org/10.1080/01621459.2022.2060112 ; https://doi.org/10.1561/2200000101 |
| S105-A09 | 제품 사용 목적별 tolerance와 위험에 따라 신뢰성 승인, inconclusive 및 OOD 허용 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.59161/JCGM106-2012 |
| S105-A10 | 독립 관측·노이즈·파라미터·입력 이력·검증 파일 계약 및 다단계 상태 연결 표준화 | https://doi.org/10.1371/journal.pcbi.1008646 ; https://doi.org/10.1515/jib-2026-0004 ; https://petab.readthedocs.io/en/latest/v2/documentation_data_format.html |
| S105-A11 | 검증된 회색상자를 먼저 사용하고 필요할 때만 상태 제약 ROM 및 잔차 보정 추가 | https://doi.org/10.1016/j.jcp.2025.114418 ; https://doi.org/10.1039/D3CP01829F |
