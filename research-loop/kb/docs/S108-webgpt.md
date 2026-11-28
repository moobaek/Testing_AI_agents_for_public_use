---
id: S108-webgpt
question_id: S108
domain: semiconductor-processes
source: webgpt
title: 원자층 증착의 사이클별 전구체·퍼지 가스 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ALD 행의 공정 모델·실측 연결 한계
---
# S108 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S108 연구 보고서 — ALD 한 사이클당 공장 측 물질 사용량의 축약 물리 모델

조사일: 2026-11-28. 일반 웹 검색으로 논문, 공개 저자 원고, 대학 저장소, NIST 및 공식 표준 안내를 조사했다. Deep Research 미사용.

## 0. 결론 및 가정

**채택 권고: 계량된 도즈의 시간 적분 + 제품 막 편입량 + 챔버 내 기체/표면 저장량 + 원소별 수지를 결합한다.** 경제 장부 목적이면 유량 적분과 독립적으로 측정된 GPC(growth per cycle)로 시작하고, 공정 조건 변경을 예측하려면 기체 체류와 표면 포화 상태를 추가한다. 고정된 전구체 이용률 하나로 공급량, 성장 및 배기량을 동시에 예측하는 방식은 보류한다. 근거는 정량 도즈/QCM/QMS를 결합한 Larrabee et al. (2013), 공급선 정량화에 관한 Maslar et al. (2019), 실제 미니배치 장비의 병 소비량과 막 특성을 조사한 Kangas-Riikonen (2025)이다.
https://doi.org/10.1063/1.4774042
https://doi.org/10.6028/jres.124.005
https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content

가정: 우선 시간 분리형 열 ALD, TMA[Al(CH₃)₃]–H₂O에 의한 Al₂O₃, 이미 성장 중인 평탄막의 반복 정상 상태. 실제 사용자 장비의 공급 로그, 형상, 재료 조성, 품질 규격은 제공되지 않았다. 플라즈마/오존 ALD, 공간 ALD, 초기 핵생성, 깊은 패턴은 별도 공정 프로파일로 취급한다. 이 범위는 본 연구의 선택이며 사용자 지정 장비가 아니다.

근거 분류: **확립** = 보존식·단위 정의·정립된 원리; **관행** = 일반적 계측/레시피 표현; **조건부 실측** = 명시한 실험 조건에서만 관측됨; **미확정/논쟁** = 대안 설명 또는 전이 가능성이 검증되지 않음; **제안/유도** = 본 보고서가 도출한 구현·수학·검증 계약; **not found** = 이번 공개 조사에서 해당 증거를 확인하지 못함.

| 대상 | 판정 | 이유 |
|---|---|---|
| 공급 적분·원소 수지 | 채택 | 정의와 물리 보존 검증 가능 |
| 실측 GPC를 쓰는 제품 편입량 | 조건부 채택 | 면적, 밀도, 조성의 독립 측정 필요 |
| 체류량+도즈 의존 표면 포화 | 실험 채택 | 장비별 동역학 및 계수 식별 필요 |
| 모든 장비에 공통인 이용률/배기 손실률 | 보류 | 장비·온도·도즈 의존 |
| 동일 런의 완전한 절대 유입/배기/막/벽면 질량 검증 데이터 | not found | 상대 trace 및 집계 소비 자료는 있으나 완전한 동시 원시 자료 없음 |

## 1. 주요 문헌 및 표준

| 저자·연도·출처 | 내용과 접근 상태 | URL |
|---|---|---|
| S. M. George (2010), Chemical Reviews 110, 111–131 | ALD의 교대 자기제한 반응, 공정 개관. 리뷰 | https://doi.org/10.1021/cr900056b |
| R. L. Puurunen (2005), Journal of Applied Physics 97, 121301 | TMA/H₂O 표면화학, 성장 기구. 리뷰 및 모델 | https://doi.org/10.1063/1.1940727 ; https://publications.vtt.fi/julkaisut/muut/2010/Puurunen.pdf |
| T. J. Larrabee, T. E. Mallouk, D. L. Allara (2013), Review of Scientific Instruments 84, 014102 | 정량 도즈·압력·QCM·QMS. 공개 원문, Fig. 3–11 | https://doi.org/10.1063/1.4774042 ; https://bpb-us-w2.wpmucdn.com/web.sas.upenn.edu/dist/2/579/files/2019/11/RevSciInstrum_84_014102.pdf |
| J. E. Maslar, W. A. Kimes, B. A. Sperling (2019), Journal of Research of NIST 124, 124005 | 공급선 부분압 및 유량 정량. 공개 원문 | https://doi.org/10.6028/jres.124.005 ; https://nvlpubs.nist.gov/nistpubs/jres/124/jres.124.005.pdf |
| K. Arts, V. Vandalon, R. L. Puurunen, M. Utriainen, F. Gao, W. M. M. Kessels, H. C. M. Knoops (2019), Journal of Vacuum Science & Technology A 37, 030908 | LHAR 독립 두께 측정에서 반응성 부착 확률 식별. 공개 원문 | https://doi.org/10.1116/1.5093620 ; https://acris.aalto.fi/ws/portalfiles/portal/33937809/CHEM_Arts_et_al_Sticking_probabilities_of_H2O_2019_Journal_of_Vacuum_Science_and_Technology_A.pdf |
| V. Vandalon, W. M. M. Kessels (2016), Applied Physics Letters 108, 011607 | 독립 BB-SFG 표면 반응 속도 및 잔류 메틸. 공개 원문 | https://doi.org/10.1063/1.4939654 ; https://pure.tue.nl/ws/files/13042506/vandalonwhat2016.pdf |
| C. D. Travis, R. A. Adomaitis (2013), Processes 1, 128–152 | 유동·표면 반응 결합, 주기 정상 상태. 계산 연구 | https://doi.org/10.3390/pr1020128 |
| C. Y. Yuan, D. A. Dornfeld (2010), Journal of Manufacturing Science and Engineering | 물질 흐름 분배 계산. 공개 저자 원고 | https://doi.org/10.1115/1.4001686 ; https://escholarship.org/content/qt4w89d0m2/qt4w89d0m2.pdf |
| L. Kangas-Riikonen (2025), Aalto University, Precursor Efficiency in Atomic Layer Deposition System with Al2O3 | 300 mm 미니배치 원료병 계량·막 특성. 공개 석사학위논문, 저널과 구별 | https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |
| SEMI E56-0317 | 열식 MFC 정확도, 선형성, 반복성, 히스테리시스 등 시험. 공식 초록; 무료 전문 not found | https://store-us.semi.org/products/e05600-semi-e56-test-method-for-determining-accuracy-linearity-repeatability-short-term-reproducibility-hysteresis-and-deadband-of-thermal-mass-flow-controllers |
| SEMI E17-0318 | MFC 설정값 단계 변화에 대한 동특성 시험. 공식 초록; 무료 전문 not found | https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests |
| NIST Gas Flow Standards | PVTt/rate-of-rise 유량 교정 | https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards |
| JCGM 100:2008(E), JCGM 106:2012 | 측정불확도와 적합 판정 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |

ALD 한 사이클의 공급·편입·배기를 모두 규정하는 단일 공개 국제 계측 표준: **not found**. SEMI MFC 표준은 ALD 이용률의 합격 숫자를 지정하는 문헌이 아니다.

## 2. (a) 공정 경계와 측정

### 2.1 경계 및 시간

**제안:** 세 제어체적/장부를 분리한다. B0는 공장 재고(전구체 병/앰풀, 공급 가스 계량점)에서 시작하며 병 감소량과 공급관 손실·잔류·우회 공급을 기록한다. B1은 챔버 입구~출구이며 제품 웨이퍼, 뒷면/벽/지그, 기체 및 미반응 흡착 저장량을 구별한다. B2는 챔버 출구 이후 배관, 펌프, 트랩, 저감장치이며 대기 배출은 저감 후에 별도 계측한다. 공급선 실측의 필요성, 벽/배기관 분배, 병 소비 기준 이용률의 근거:
https://doi.org/10.6028/jres.124.005
https://doi.org/10.1115/1.4001686
https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content

관행: A 주입 → A 퍼지 → B 주입 → B 퍼지. 밸브 개방 시간과 실제 압력/농도 노출 시간이 다를 수 있다(Larrabee Fig. 3–6, SEMI E17).
https://doi.org/10.1063/1.4774042
https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests

$$t_{c+1}-t_c=t_A+t_{pA}+t_B+t_{pB}.$$

c는 사이클 번호, 시간은 s. 추가 미세 펄스와 정지 유동 구간을 포함하도록 확장한다. 제안: 적분 구간은 시작 포함·끝 제외. 미반응 잔류는 다음 사이클로 넘기고 런 전후 준비·컨디셔닝·세정·로드록 가스는 별도 이벤트로 기록한다. 공장 집계 시 동일 사용량을 중복 청구하지 않는다.

### 2.2 측정 계약

| 측정 항목 | 방법·기록 | 단위/분모 | 근거 URL |
|---|---|---|---|
| B0 전구체 소비 | 병 전후 순중량, ID·보충·교체·온도·공회전 대조 | g/run, mg/batch-cycle | Kangas-Riikonen §3.3.4, §4.3 https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |
| 직접 기체 공급 | 화학종 교정된 MFC 실제값과 설정값, 기준 T/P, 가스 보정, 지연 | mol/s, sccm, kg/cycle | https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://doi.org/10.6028/jres.124.005 |
| 액체/고체 기화 | 캐리어 유량+광학 부분압/전체압 또는 정량 용기의 V/P/T 전후값 | mol/dose | Maslar Eq. 1 https://doi.org/10.6028/jres.124.005 ; Larrabee Eq. 8–12 https://doi.org/10.1063/1.4774042 |
| 퍼지/운반 가스 | 채널별 실제 MFC, A/B 구간까지 모든 사용량 적분 | standard L/cycle, kg/run | https://doi.org/10.6028/jres.124.005 |
| 사이클 timing | 명령/실제 밸브 시각, 압력·유량 공통 타임스탬프 | s, cycle | https://doi.org/10.1063/1.4774042 ; SEMI E17 위 URL |
| 반응기 상태 | 절대압·부분압, 가스/벽/기판 온도, 유효 체적 | Pa, K, m³ | https://doi.org/10.6028/jres.124.005 |
| 웨이퍼 및 표면 | 장수, 직경, 앞뒷면, edge exclusion, 패턴·벽·지그 | m²/batch | https://doi.org/10.1116/1.5093620 ; Kangas-Riikonen §3.3.4 |
| 박막 성장 | 전후 엘립소미터 두께 맵, XRR 밀도, RBS/ERDA 조성, QCM 면적 질량 | Å/cycle, ng/cm²/cycle, kg/batch | https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1063/1.4939654 ; Kangas-Riikonen §3 |
| 배기/비제품 | 교정 FTIR/QMS와 총 출구 유량, 트랩 계량, 벽 witness coupon | mol/s/species, kg/run | https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1116/1.3455187 |

이 표의 필드 선정은 제안. **캐리어 MFC의 설정값을 순수 전구체 유량으로 해석하면 안 된다.** 공급선 부분압 계측이 필요하다(Maslar Eq. 1). 병 질량 감소만으로 챔버 유입량을 구별할 수 없는 경우 B0로만 보고한다.

평탄 원형 제품 앞면의 면적 정의:
$$A_{\rm prod}=\sum_{w=1}^{N_w}\pi(D_w/2-e_w)^2.$$
N_w는 장수, D_w 직경과 e_w 가장자리 제외 폭은 m, 면적은 m². 실제 반응 면적 A_react에는 패턴/뒷면/비제품 표면을 따로 넣는다. 깊은 구조에서 국소 성장률이 다를 수 있어 단순 투영면적 배수는 충분하지 않다. 근거: Arts et al. Fig. 2–3 https://doi.org/10.1116/1.5093620 .

## 3. (b) 지배 방정식 및 지표

### 3.1 M0: 투입량, 계량과 단위

확립된 기체 상태식과 적분의 유도:

$$\dot n_i=\frac{P_s}{Z_sRT_s}\frac{10^{-6}}{60}q_{i,s},\qquad
n_{i,c}^{\rm in}=\int_{t_c}^{t_{c+1}}\dot n_i(t)\,dt,\qquad
m_{i,c}^{\rm in}=M_i n_{i,c}^{\rm in}.$$

| 기호 | 정의 및 단위 |
|---|---|
| i | 화학종: TMA 단량체 등가, H₂O, N₂, Ar 등 |
| q_i,s | 표준 cm³/min (sccm), 해당 화학종의 실제 표준 체적 유량 |
| P_s, T_s, Z_s | 유량계 기준 절대압 Pa, 온도 K, 압축성 계수(무차원); 이상기체 Z=1 |
| R | 8.314462618… J/(mol·K) |
| n_dot_i | mol/s |
| n_i,c, m_i,c | mol/batch-cycle, kg/batch-cycle |
| M_i | kg/mol |

기준 상태 273.15 K, 101325 Pa를 예로 선택하면 이상기체 1 sccm ≈ 7.436×10⁻⁷ mol/s. 기준 상태가 100 kPa 또는 다른 온도라면 해당 센서의 값을 사용한다. 계산의 근거: NIST 유량 https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; Maslar Eq. 1 https://doi.org/10.6028/jres.124.005 ; CODATA https://physics.nist.gov/cuu/pdf/all.pdf .

같은 기준의 혼합 총유량과 몰분율 y_i를 계측했다면 q_i,s=y_i q_mix,s. 순수 캐리어를 앰풀에 공급하며 기체 축적이 무시되는 두 종의 정상 혼합 흐름에서 Maslar Eq. 1:

$$q_{\rm prec,s}=q_{\rm carrier,s}\frac{p_{\rm prec}}{p_{\rm tot}-p_{\rm prec}}.$$

p_prec, p_tot는 같은 위치의 부분압·전체압 Pa. 급격한 펄스 및 응축/축적이 크면 정상식의 전제 확인이 필요하다. 공급원 포화 증기압을 실제 부분압으로 무조건 치환하지 않는다. https://nvlpubs.nist.gov/nistpubs/jres/124/jres.124.005.pdf

정량 도즈 용기의 전후 차이(유도, Larrabee Eq. 8–12):

$$n_{i,d}=\left[\frac{p_i V_d}{ZRT_d}\right]_{\rm before}-\left[\frac{p_i V_d}{ZRT_d}\right]_{\rm after}.$$

V_d [m³]는 교정된 용적, T_d [K], p_i [Pa], n_i,d [mol/dose]. 해당 용기의 순 유출이 모두 챔버로 전달되는지 별도로 확인한다. TMA 단량체 식 C₃H₉Al의 몰질량은 72.0851 g/mol (https://webbook.nist.gov/cgi/cbook.cgi?ID=75-24-1). 기상 회합이 있는 경우 PV로 산출한 기체 분자 몰과 Al 단량체 등가 몰은 다를 수 있으므로 교정 및 정의가 필요하다. 실제 장비의 회합 분율: not found. 도즈 계측 근거 https://doi.org/10.1063/1.4774042 .

B0 소비량 정의(제안):
$$m_i^{B0}=m_{i,\rm before}-m_{i,\rm after}+m_{i,\rm added}-m_{i,\rm removed}.$$
added/removed는 중간 보충/반출된 화학종 순질량, 용기 자체 질량 제외. N_cyc로 나눈 값은 런 전체의 평균 kg/batch-cycle이지 개별 펄스 실측이 아니다. Kangas-Riikonen §3.3.4 https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content .

### 3.2 편입량과 화학양론

$$g=\frac{h_{\rm after}-h_{\rm before}}{N_{\rm cyc}},\qquad
{\rm MPC}=\frac{\Delta m_{\rm film}}{A_{\rm prod}N_{\rm cyc}}.$$
g [m/cycle], h [m], MPC [kg/(m²·cycle)], N_cyc 무차원 횟수. 초기 핵생성의 영향을 구별하기 위해 정상 구간의 기울기를 구한다. QCM 질량과 엘립소미터 두께를 비교할 때 밀도 및 초기 표면 조건을 확인한다. https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1063/1.4939654 .

$$m_{{\rm film},c}=\int_{A_{\rm prod}}\rho_f(\mathbf{x},c)g(\mathbf{x},c)dA\approx \rho_f A_{\rm prod}g_c.$$
rho_f [kg/m³]는 막 밀도, g_c [m/cycle], m_film,c [kg/batch-cycle]. 우변은 균일막 근사. 참고: Kangas-Riikonen 인쇄 Eq. 9의 면적비 형태는 그대로 읽으면 질량 차원이 부족하므로 이 보고서는 차원상 올바른 면적 적분을 사용한다. 실제 저자 계산 시트 및 교정 설명 not found. https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content

이상적인 화학양론적 전체 사이클(개별 반 사이클의 실제 기구가 아님):

$$2\,{\rm Al(CH_3)_3}+3\,{\rm H_2O}\rightarrow {\rm Al_2O_3}+6\,{\rm CH_4}.$$

$$n_f=m_{\rm film}/M_f,\quad n_{\rm TMA,eq}=2n_f,\quad n_{\rm H2O,eq}=3n_f,\quad n_{\rm CH4,ideal}=6n_f.$$

M_f [kg/mol]는 Al₂O₃ 몰질량, n_f [mol]는 화학식 단위 몰수, eq는 이론 원료 등가량. 전구체 전체 분자 질량이 박막에 편입되는 것은 아니다. 순반응 및 기구 출처: Yuan & Dornfeld (2010) https://doi.org/10.1115/1.4001686 ; Puurunen (2005) https://doi.org/10.1063/1.1940727 .

실제 조성이 다르면 원소 e의 질량분율 w_e를 측정해 n_e,film=w_e m_film/M_e [mol-atoms]로 구한다. 원자분율 x_e는 w_e=x_e M_e/(Σx_j M_j)로 변환한다. 원소 공급원이 여럿이면 별도 측정 없이는 원료별 귀속 불가. A. Werbrouck, M. Shirazi, F. Mattelaer, S. D. Elliott, J. Dendooven, C. Detavernier (2020), J. Phys. Chem. C 124, 26443–26454는 물 펄스에서 HOAl(CH₃)₂도 관찰했다. 따라서 모든 실제 생성물을 메탄 한 종으로 닫는 것은 미확정이다. https://doi.org/10.1021/acs.jpcc.0c07602 ; https://biblio.ugent.be/publication/8688843 .

### 3.3 원소별 수지와 배기

확립된 보존식의 제어체적 B1 유도(근거: https://doi.org/10.1115/1.4001686 ; https://doi.org/10.3390/pr1020128):

$$E_{e,c}^{\rm in}=\sum_i a_{ei}\int_{t_c}^{t_{c+1}}\dot n_i^{\rm in}(t)dt.$$
$$E_e^{\rm in}=E_e^{\rm out}+\Delta E_e^{\rm prod}+\Delta E_e^{\rm wall}+\Delta E_e^{\rm stored}+E_e^{\rm leak}.$$
a_ei는 화학종 i의 원소 e 원자수, E_e [mol-atoms/cycle]. wall은 벽·지그·비제품 표면, stored는 기체 및 아직 다른 항에 귀속하지 않은 흡착/응축 재고, leak은 기타 경계 유출. 탈착으로 음의 순축적 가능. 전체 화학종을 포함한 총질량 수지:

$$m_{\rm in,total}=m_{\rm out,total}+\Delta m_{\rm prod}+\Delta m_{\rm wall}+\Delta m_{\rm stored}+m_{\rm leak}.$$

총 배기량을 잔차로 구할 수 있어도 개별 배기 화학종의 실측값은 아니다. 실제 종별 배기는:

$$n_{i,c}^{\rm out}=\int_{t_c}^{t_{c+1}}y_i^{\rm out}(t)\dot n_{\rm out,total}(t)dt,\qquad
m_{i,c}^{\rm out}=M_i n_{i,c}^{\rm out}.$$

y_i 무차원 몰분율, 총 유출 몰유량 mol/s. 습식/건식 기준 통일, 샘플 분기 및 감압, 지연·QMS fragmentation/감도, FTIR 교정이 필요하다. Larrabee Fig. 8–9 및 Sperling et al. (2010) https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1116/1.3455187 . **투입 질량−제품 질량을 미반응 TMA 또는 대기 배출량으로 기록하지 않는다.**

| 지표 | 정의(제안) | 단위/분모 |
|---|---|---|
| 원료병 소비 | m_i^B0/N_cyc | kg/batch-cycle |
| 제품당 구매량 | m_i^B0/N_good | kg/good-wafer/run; 불량 부담 포함 |
| 챔버 공급 | m_i,c^in | kg/batch-cycle |
| Al 이용률 | η_Al = n_Al,prod/n_Al,in | 무차원, 투입 Al 원자 몰수 기준; B0/B1 표시 |
| O 이용률 | η_O = n_O,prod/n_O,in | 무차원, 해당 산소 공급 경계 |
| 미반응 출구 비율 | n_i,out,unreacted/n_i,in | 동일 화학종/등가 기준 |
| 퍼지 사용 | ∫_purge q_s dt /60000 | standard L/batch-cycle |
| 원소 잔차 r_e | E_in−E_out−ΔE_prod−ΔE_wall−ΔE_stored−E_leak | mol-atoms/cycle; 필요시 투입 분모의 % |

이용률의 문헌 예시: Kangas-Riikonen §3.3.4 Eq. 7 https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content ; Yuan & Dornfeld https://doi.org/10.1115/1.4001686 .

### 3.4 M1: 기체 저장량·퍼지 동역학

Travis & Adomaitis (2013)의 반응기 동적 계산과 Larrabee 압력 펄스에 기반한 본 보고서의 저차 제안. 원문의 검증 모델과 동일하다고 주장하지 않는다.
https://doi.org/10.3390/pr1020128 ; https://doi.org/10.1063/1.4774042

$$p_i=n_i RT_g/V_g,\qquad
\frac{dn_i}{dt}=u_i(t)-\lambda_i(t)n_i-\sum_j\nu_{ij}\dot\xi_j(t)+b_i(t),\qquad
\lambda_i=S_{{\rm eff},i}/V_g.$$

n_i [mol]는 기체 재고, V_g [m³] 유효 체적, T_g [K], p_i [Pa], u_i [mol/s] 유입, ν_ij 반응당 소비 mol/mol (생성은 음수), ξ_dot_j [mol-extent/s], b_i [mol/s] 추적되는 탈착 등 교환항, S_eff [m³/s] 챔버 위치의 유효 펌핑속도, λ [s⁻¹]. 유출은 λ_i n_i. 공급선 저장 효과가 있으면 앞단에 별도 저장 구획을 연결한다. 완전혼합의 가정을 장비에서 시험한다.

무유입·무반응·일정 λ 퍼지의 해(유도):
$$n_i(t+\Delta t)=n_i(t)\exp(-\lambda_i\Delta t),\quad \tau_i=1/\lambda_i,\quad f_{\rm rem}=\exp(-t_{\rm purge}/\tau_i).$$

독립적인 비반응 추적 기체 decay 및 반응성 종의 tail을 계측하여 τ[s]를 식별한다. Larrabee Eq. 13/Fig. 4는 상승/감쇠 형상의 적합을 제공한다. 공장 장비별 독립 τ_i 및 유효 벽손실 계수: not found.

반응이 없고 구간 내 u와 λ 일정한 보존적 시간 이산화:
$$n_{k+1}=n_k e^{-\lambda\Delta t}+\frac{u}{\lambda}(1-e^{-\lambda\Delta t}),\qquad
n^{\rm out}_k=u\Delta t+n_k-n_{k+1}.$$
λ=0이면 n_{k+1}=n_k+uΔt. 반응이 있으면 반응량과 유출, 축적을 함께 보존하는 적분을 쓴다. 음수 재고를 단순 절단하여 질량을 버리지 않는다.

### 3.5 M2: 표면 반응과 도즈 의존 성장

열평형 이상기체의 몰 충돌 플럭스:
$$J_i=\frac{p_i}{\sqrt{2\pi M_i RT_g}}\quad [\mathrm{mol/(m^2s)}],\qquad \Phi_i=N_A\int J_i\,dt\quad[\mathrm{molecules/m^2}].$$
N_A=6.02214076×10²³ mol⁻¹. 충돌 플럭스는 서로 다른 유입 분자 수가 아니다. Larrabee Eq. 5–7 https://doi.org/10.1063/1.4774042 ; CODATA https://physics.nist.gov/cuu/pdf/all.pdf .

초기 반응성 부착 확률 s_0,i [무차원], 반응 가능 표면 용량 Γ_i [mol-equivalent/m²], 피복률 θ_i [0–1]에 대한 단일 사이트 Langmuir형 제안:

$$\frac{d\theta_i}{dt}=\frac{s_{0,i}J_i}{\Gamma_i}(1-\theta_i),\qquad
1-\theta_{i,\rm end}=(1-\theta_{i,\rm start})\exp[-(s_{0,i}/\Gamma_i)\int J_i dt].$$

σ_i=s_0,i/(Γ_i N_A) [m²/molecule-equivalent]를 사용하면 지수는 −σ_iΦ_i. 독립 SFG나 LHAR 프로파일로 s_0 및 반응 조건을 식별한다. 근거: Vandalon & Kessels Fig. 3–5 https://doi.org/10.1063/1.4939654 ; Arts et al. Eq. 3/Table I https://doi.org/10.1116/1.5093620 .

제안: 제품 및 비제품 표면 r마다 유효 Al 도입 용량 C_r=A_rΓ_Al,r [mol-Al], 차단된 사이트 비율 x_r를 둔다. A 단계에서 x'_r=x_r+(1−x_r)(1−exp(−σ_AΦ_A)), B 단계에서 x''_r=x'_r[β_r+(1−β_r)exp(−σ_BΦ_B)]. β_r는 잔류 차단 사이트 분율 [0–1], 이상값 0; 저온 등에선 별도 계측. 도입량 a_r=C_r(x'_r−x_r), 처리량 b_r=C_r(x'_r−x''_r). 기체 가용량 및 흡착 재고를 넘지 않게 제한하면서 기체와 표면 상태를 같은 반응량으로 갱신한다. 주기 정상 상태에서 a_r=b_r이면 제품 Al₂O₃ 몰량을 a_prod/2로 매핑. 과도 상태에서는 미완료 표면 재고 및 제품 원소를 별도로 추적한다. 반 사이클 QCM 질량이나 생성물 trace까지 예측하려면 리간드/수소/산소 상태 및 반응식을 추가한다. 장비별 C_r, β_r, 생성물 분율의 독립 값: not found. 위 두 논문의 반응 속도와 soft saturation에 근거한 구조 제안이다.

더 단순한 정상 성장 경험식:
$$g_c=g_{\rm sat}(T,\mathrm{surface})[1-\exp(-D_A/D_{0,A})][1-\exp(-D_B/D_{0,B})].$$
g_sat [m/cycle], D_i와 D_0,i [Pa·s 또는 mol/m², 동일 단위]. 축적/미완료 반응을 무시한 제안이며 D_0를 물리적 s_0와 동일시하지 않는다. 미포화·저온·핵생성에는 독립 확인 필요. https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.5093620 .

### 3.6 시간 이산 엔진 인터페이스(제안)

상위 공장 tick과 레시피 물리 시간의 분해능을 분리한다. 밸브 및 유량 이벤트에서 tick을 잘라 공급량을 적분하고, 기체/표면 반응 및 출구량을 보존적으로 갱신한다. cycle 종료 시 precursor_in_kg, purge_std_L, film_kg, GPC, wall_accumulated_kg, exhaust_species_kg 또는 unknown, storage_by_element, balance_residual, calibration_id, validity_flag를 출력한다. 중간 상태 저장에는 공급/챔버 재고, 표면 피복률, 반응/배기 누적량, 레시피 위치를 모두 포함한다. 시간 간격을 절반으로 줄였을 때 관측량 차이가 사전 배정한 수치 오차 예산 이내인지 확인한다. 물리적 근거: https://doi.org/10.3390/pr1020128 ; 실제 펄스 시간 이력 https://doi.org/10.1063/1.4774042 . 구현 정확도 자체는 아직 검증하지 않았다.

## 4. (c) 실측 계수, 조건, 적용 범위

### 4.1 독립 계수 및 실제 장비 관측

| 계수·관측값 | 수치 | 계측 조건·근거 |
|---|---|---|
| 도즈 용적 | TMA 73.9±0.5 cm³, 물 66.7±0.2 cm³ | Larrabee 장치, N₂ 압력 상승 교정; p. 014102-5 https://doi.org/10.1063/1.4774042 |
| TMA 도즈 그래프 범위 | 원료 22°C에서 약 0–30 µmol, 0°C에서 약 0–6 µmol | 도즈 용기 100°C, 각 점 30회 평균±1 SD; Fig. 3의 그래프 판독 범위, 장비 공통값 아님 https://doi.org/10.1063/1.4774042 |
| 초기 TMA s_0 | (0.5–2)×10⁻³ | Arts LHAR, 설정 275°C, 실제 기판 약 220°C 추정, Table I https://doi.org/10.1116/1.5093620 |
| 초기 물 s_0 | (0.8–2)×10⁻⁴ | 같은 LHAR; 도즈 변화 10% 미만, cavity height 불확도 약 10 nm를 고려한 범위 https://doi.org/10.1116/1.5093620 |
| 독립 BB-SFG s_0 | TMA (4±1)×10⁻³, 물 (4±1)×10⁻⁴ | 실제 기판 300°C, Arts Table I의 Vandalon 비교 및 원논문 https://doi.org/10.1116/1.5093620 ; https://doi.org/10.1063/1.4939654 |
| 별도 LHAR 재평가 | TMA (2–7)×10⁻³ | 300°C 설정, Ylilammi 자료의 Arts 재평가; 같은 장비 직접 측정이 아님 https://doi.org/10.1116/1.5093620 |
| 이용률 계산 사례 | TMA 12–20%, 물 9–15% (Table 1 반올림) | 4 inch wafer, 200°C 반응기, 160°C 출구관, 600/800/1000 mTorr, 실측 배기 아님 https://escholarship.org/content/qt4w89d0m2/qt4w89d0m2.pdf |
| TMA 병 기준 이용률 | 약 4–30%, 기준 7.34%, 0.5 s 펄스 12.3% | 300 mm 15장, 200°C, 실제 병 계량과 막 분석. Kangas-Riikonen §4.2.1 Fig. 24,26 https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |
| 물 병 기준 이용률 | 4.15–15.53%, 기준 8.31% | 같은 장비, 물 펄스 변화, Fig. 25,27 https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |
| GPC | TMA 변화 0.99–1.05 Å/cycle, 물 변화 0.87–1.10 Å/cycle | 같은 장비 Fig. 16, 1 Å=10⁻¹⁰ m https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |
| 막 밀도 사례 | 기준 3.18 g/cm³ | §4.2.3: 사이클 수 변화 계열의 밀도는 미측정, 기준값 사용 https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |

독립 LHAR/SFG 계수는 충돌당 초기 표면 반응 확률이지 공급 전구체의 전체 이용률이 아니다. 표면 반응 능력과 수송, 도즈, 면적을 함께 모델링해야 한다. https://doi.org/10.1116/1.5093620 .

### 4.2 공개 장비에서 관측된 레시피 범위

Kangas-Riikonen (2025), Table 4–5, §3.1–3.2, §4.2, 원문:
https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content

| 항목 | 기준 | 시험 변화 |
|---|---|---|
| 웨이퍼 | 300 mm, 15장 | 동일 |
| 챔버/공급선 | 200°C | 고정 |
| 원료병 | 실온 | 능동 온도 제어 아님 |
| TMA 펄스 | 1.0 s | 0.2–2.0 s |
| 물 펄스 | 1.0 s | 0.3–2.0 s |
| 두 퍼지 | 각각 3.0 s | 기준 레시피 |
| 레시피 flow 표기 | TMA 채널 650, H₂O 채널 1000, N₂ 1000 sccm | 동일 설정 |
| 챔버 절대압 | 0.55–0.61 hPa | 0.55–1.74 hPa |
| 사이클 수 | 1500 | 300–2500 |

레시피 유량은 순수 전구체 시간 이력이라고 검증되지 않았다. 이를 직접 TMA 몰질량과 곱하는 대신 병 계량/별도 부분압으로 확인한다. 압력 계열 Fig. 28–29: 평균압 약 0.58–1.67 hPa에서 TMA 이용률 6.77–7.38%, 물 7.43–8.31%. 이는 장비 하나의 단일 변수 변화 범위이지 모든 변수 조합에 적용되는 보편적 ALD window가 아니다.

### 4.3 실패 조건과 불확정 사항

| 실패/변경 조건 | 근거 | 제안 |
|---|---|---|
| 퍼지 불충분, 전구체 공존, 기상 반응 | Travis & Adomaitis 계산 연구; 과량 도즈의 비이상 성장 https://doi.org/10.3390/pr1020128 | overlap 상태 및 경고, 추가 반응 모델 |
| 저온 물 반응의 soft saturation | Vandalon & Kessels 100–300°C 관측; 특히 200°C 미만 잔류 메틸, 150°C에서 추가 400/800 ms 물 노출 후에도 남는 성분 https://doi.org/10.1063/1.4939654 | 잔류 β 또는 다중 반응 사이트; 별도 온도 계수 |
| 높은 AR, 공간적 농도 감소 | Arts Fig. 2–3 https://doi.org/10.1116/1.5093620 | 확산-반응 구획, 국소 면적/두께 |
| 초기 핵생성, 다른 표면 | Larrabee Fig. 10–11, SAM과 기존 알루미나 표면 차이 https://doi.org/10.1063/1.4774042 | 표면별 초기 상태와 용량 |
| 원료 공급 온도·압력·공급관 조건 변화 | Maslar; Kangas-Riikonen §4.3 https://doi.org/10.6028/jres.124.005 ; https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content | 독립 공급 동역학 교정 |
| 다양한 부산물 및 조성 | Werbrouck et al. https://doi.org/10.1021/acs.jpcc.0c07602 | 원소 보존 우선, 종별 반응식 확인 |
| 다른 전구체·플라즈마·공간 ALD | George 리뷰 https://doi.org/10.1021/cr900056b | 별도 프로파일·독립 검증 |

공통 온도 창 상하한, 실제 양산 장비의 τ·유효 반응 면적·벽/라인 손실률, 허용 overlap 임계값, 저감 전후 배기 계수: **not found**. 단일 사이트 반응식은 실제 화학 기구의 확립된 범용 모델이 아니라 검증 후보이다.

## 5. (d) 공개 trace 및 성장량 데이터의 쌍

### D1. Larrabee–Mallouk–Allara (2013): 정량 도즈+QCM/QMS

원문 https://bpb-us-w2.wpmucdn.com/web.sas.upenn.edu/dist/2/579/files/2019/11/RevSciInstrum_84_014102.pdf ; DOI https://doi.org/10.1063/1.4774042 .
Fig. 3(p. 014102-5): 원료 온도별 정량 도즈/충전 시간. Fig. 4(p. 014102-6): 시간 분해 압력과 정량 용기 압력. Fig. 5: 도즈-충돌 노출, Fig. 6: 도즈 파형. Fig. 8(a): 여섯 ALD 사이클의 QMS m/z trace. **Fig. 8(b): 네 사이클 QCM 질량 증가 [ng/cm²]와 TMA·물 QMS 상대 신호 [a.u.]의 동시 측정.** Fig. 9: 메탄과 TMA fragmentation의 m/z 15/16 간섭. Fig. 10–11: 표면에 따른 MPC 및 반응 변화.

계측 불확도: 도즈 용적 73.9±0.5 및 66.7±0.2 cm³, Fig. 3의 점은 30회 평균 및 ±1 SD. QCM 온도 제어 ±0.2°C(캐리어 조건), QMS 검출한계 약 10⁻¹⁵ Torr(차동 펌핑 단계). 온도 제어와 검출한계는 질량 정확도가 아니다. 저자들은 절대 부분압 및 반응 질량 수지 정량을 향후 과제로 남겼다. Fig. 3의 도즈 교정 조건을 Fig. 8의 개별 펄스와 임의로 연결하지 않는다.
원시 CSV, Fig. 8의 절대 species mol/s, QCM 표준불확도, QMS 전체 교정행렬: **not found**. 판정: 상대 파형과 성장 시점, 정량 도즈/압력 모듈의 부분 검증 가능. 절대 배기량 검증 불가.

### D2. Kangas-Riikonen (2025): 공장 원료병 사용과 웨이퍼 성장

공개 원문 https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content .
위치: Table 4–5(pp. 39–40) 레시피, §3.3.4(p. 43) 효율 산정, Fig. 16(p. 44) GPC, Fig. 24–27(pp. 50–53) 펄스 및 효율/GPC 비교, Fig. 28–29(pp. 54–55) 압력 계열, Fig. 23 사이클 수-두께, §4.2.3 사이클 계열, §4.3(pp. 57–58) 오차원.

| TMA pulse s | 물 pulse s | GPC Å/cycle | 주요 병 기준 효율 |
|---:|---:|---:|---|
| 0.5 | 1.0 | 1.02 | TMA 12.3% |
| 1.0 | 1.0 | 1.01 | TMA 7.34%, 물 8.31% |
| 1.0 | 0.3 | 0.87 | 물 15.53% |
| 1.0 | 2.0 | 1.10 | 물 4.15% |

출처: 같은 논문 초록, §4.1.1/§4.2.1. 영어 초록의 4.15% 표현은 문맥상 혼동 가능하나 §4.2.1 및 핀란드어 초록에 따라 물 이용률로 분류한다. 효율과 GPC에서 병 소비를 역산해도 독립 raw 관측이 되는 것은 아니다.
계측: VWR Precision Balance, 엘립소미터, XRR, ToF-ERDA. 일부 시험 2–3회 반복, 사이클 수 계열은 각 1회. 병/밸브 교체, 실온 변동, 챔버 면적 추정, 중앙 쿠폰 등의 오차원이 §4.3에 명시된다. 개별 전후 병 중량 raw table, 저울별 교정·분해능 및 표준불확도, 순수 전구체 시간분해 유량, 배기 trace 및 GPC 공분산: **not found**. 원료 집계 소비와 성장 비교 근거는 있으나 절대 파형 동시 검증은 불가.

### D3. NIST 공급선 계측

Maslar, Kimes, Sperling (2019) https://nvlpubs.nist.gov/nistpubs/jres/124/jres.124.005.pdf . Fig. 1 유로 및 광학 셀, Eq. 1 부분압 유량식, Fig. 2 Ar 유로 압력 실험. 해당 계측 200 Hz, 조건당 240 s, 마지막 30 s 평균; 250°C에서 온도 정확도 추정 ±2.2°C(k=2, 제조사 사양). 해당 압력 실험은 Ar만 사용하므로 GPC와 연결된 실반응 데이터가 아니다. 같은 런의 실제 순수 전구체 trace+GPC 및 전체 불확도: **not found**. 공급 모듈 계측법의 독립 근거.

### D4. 독립 표면 속도 및 성장

Vandalon & Kessels (2016) https://pure.tue.nl/ws/files/13042506/vandalonwhat2016.pdf : Fig. 1 성장, Fig. 3 노출에 따른 상대 CH₃ 피복률, Fig. 4 SFG spectrum, Fig. 5 반응 단면/확률. 100–300°C 범위. 광학 정렬에 따른 절대 SFG 세기 비교의 한계도 논의된다. 전체 공급/배기 절대유량 raw trace: not found.
Arts et al. (2019) https://acris.aalto.fi/ws/portalfiles/portal/33937809/CHEM_Arts_et_al_Sticking_probabilities_of_H2O_2019_Journal_of_Vacuum_Science_and_Technology_A.pdf : Table I, Fig. 2–3, LHAR 두께 프로파일 및 부착 확률. 계수 불확도 조건은 §4.1 참조. 전체 공급량/배기량 동시 데이터: not found. 두 논문은 반응 모듈의 독립 근거이지 공장 원료 소비의 직접 검증이 아니다.

### D5. 기타 배기 및 수지 자료

- Werbrouck et al. (2020), J. Phys. Chem. C 124, 26443–26454. https://doi.org/10.1021/acs.jpcc.0c07602 ; https://biblio.ugent.be/publication/8688843 ; SI https://doi.org/10.1021/acs.jpcc.0c07602.s001 . 출판사 본문 직접 접근 실패; 공개 서지·초록 및 SI 안내를 확인. 추가 부산물 존재 근거로 제한. 동일 런 절대 배기 mol/s, GPC, 개별 센서 오차의 완전한 raw table: not found.
- B. A. Sperling, W. A. Kimes, J. E. Maslar, P. M. Chu (2010), JVST A 28(4), https://doi.org/10.1116/1.3455187 ; https://www.nist.gov/publications/time-resolved-fourier-transform-infrared-spectroscopy-gas-phase-during-atomic-layer . NIST 공식 초록 확인: Hf 전구체/물 시간분해 FTIR 약 150 ms. 이 수치를 TMA 반응 계수로 사용하지 않는다. 같은 런 절대 공급/성장 raw dataset: not found.
- Yuan & Dornfeld (2010), Table 1 https://escholarship.org/content/qt4w89d0m2/qt4w89d0m2.pdf : TMA 웨이퍼/벽/배기관/잠재 배출 분배(%)는 1000 mTorr에서 12/35/50/3, 800 mTorr에서 15/43/42/0, 600 mTorr에서 20/57/23/0. 이상기체 도즈와 가정한 표면 수용량으로 계산된 값이며 실측 배기 데이터가 아니다. 잠재 배출 0%를 실제 출구량 또는 저감 후 대기 배출 0으로 사용하지 않는다. 원시 exhaust trace 및 instrument uncertainty: not found.

| 요구 데이터 | 최종 판정 |
|---|---|
| 동일 실험의 상대 기체 trace 및 성장 trace | D1 Fig. 8(b) 있음 |
| 절대 도즈 교정 및 압력 trace | D1 Fig. 3–5 있음, 동일 반응 런과 구별 |
| 원료병 소비와 GPC 비교 | D2 있음, 원시 계량표 not found |
| 독립 표면 속도/부착 확률 | D4 있음 |
| 절대 종별 입출구 유량, 제품 및 비제품 축적, 같은 런의 불확도 | **not found** |
| 기계 판독 가능한 완전한 holdout 묶음 | **not found** |

## 6. 단위·화학양론 확인용 수치 예제(검증 실측 아님)

D2 기준 300 mm 15장, g=1.01 Å/cycle, 밀도 3.18 g/cm³를 예제 입력으로 사용. https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content .
가정: 균일한 화학양론적 Al₂O₃, 앞면만 제품, edge exclusion 없음. 반올림 몰질량 Al₂O₃ 101.96, TMA 72.0851, H₂O 18.015, CH₄ 16.04, N₂ 28.01 g/mol. 출처 및 화학식으로 계산: https://webbook.nist.gov/chemistry/ ; https://webbook.nist.gov/cgi/cbook.cgi?ID=75-24-1 ; https://doi.org/10.1115/1.4001686 .

$$A=15\pi(0.15)^2=1.06029\,{\rm m^2},\qquad m_f=3180(1.06029)(1.01\times10^{-10})=3.405\times10^{-7}\,{\rm kg}.$$

| 배치 1사이클 | 계산 결과 |
|---|---:|
| 순 제품막 | 0.3405 mg |
| Al₂O₃ | 3.34 µmol |
| TMA 이론 등가 | 6.68 µmol, 약 0.481 mg |
| 물 이론 등가 | 10.02 µmol, 약 0.1805 mg |
| 이상 메탄 생성 | 20.04 µmol, 약 0.321 mg |
| 수지 합 | 반올림하여 원료 약 0.662 mg = 막+메탄 약 0.662 mg |

D2 효율 η_Al=0.0734, η_O=0.0831을 넣으면 병 소비의 산술 역산값 TMA 6.56 mg, 물 2.17 mg/batch-cycle. 15장 기준 각각 약 0.437 및 0.145 mg/wafer-cycle; 1500회 약 9.84 및 3.26 g/batch. 효율 자체가 GPC와 소비량으로 산출됐으므로 이 역산은 독립 검증이 아니다. 비제품 손실을 벽과 배기로 유일하게 분리할 수도 없다.
퍼지 예시: N₂ 1000 sccm이 실제로 두 3 s 퍼지 동안 유지되고 기준 273.15 K/101325 Pa라면 1000×6/60000=0.100 standard L, 약 4.46 mmol 또는 0.125 g/batch-cycle. 운반 및 런 전후 소비 제외. Table 4의 설정값을 조건부 입력으로 사용한 계산이며 실측값은 아니다. 환산 출처 https://physics.nist.gov/cuu/pdf/all.pdf .

## 7. (e) 사전 등록 held-out 검증 계약

### 7.1 데이터 분할과 입력 이력

공개 문헌 결과를 이미 열람했으므로 그 값을 진정한 blind 검증으로 선언하지 않는다. 아래는 **미실행 신규 holdout** 제안이다.

1. 훈련: 빈 반응기/정량 도저/공급선 광학 계측으로 실제 도즈, 동특성, 압력/농도 감쇠를 식별한다. 별도 포화 스윕 및 QCM/SFG/LHAR로 반응 계수를 식별한다. 벽 쿠폰/세정 회수량, 독립 배기 정량으로 벽 계수를 식별한다. 한 GPC 결과에 모든 계수를 맞추지 않는다. 근거 https://doi.org/10.1063/1.4774042 ; https://doi.org/10.6028/jres.124.005 ; https://doi.org/10.1116/1.5093620 .
2. 모델·화학종 정의·경계·계수·단위·초기 상태·수치 적분·허용오차 및 OOD 판정을 해시와 버전으로 고정한다. 독립 담당자가 검증 결과를 봉인한다.
3. **H1**: 컨디셔닝된 동일 미니배치 장비, 300 mm 15장, 챔버/공급선 200°C, 원료 실온(실측 기록), 기준 압력 설정 0.55–0.61 hPa. TMA 1.5 s → purge 3.0 s → 물 1.0 s → purge 3.0 s(8.5 s/cycle), 1500회. 설정 flow TMA 채널 650, 물 채널 1000, N₂ 1000 sccm. D2 Table 4–5 범위를 참고한 신규 실험 레시피이지 이미 봉인된 데이터가 아니다. https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content .
4. 실제 입력 history: 시간별 종별 유량, T/P, 펌프/밸브 상태, 면적, 공급 병 상태, 초기막/벽 재고. **공급 예측 시험**은 레시피 명령/병 상태를 입력하고 실제 유량과 병 소비를 숨긴다. **성장 예측 시험**은 실측 공급 trace를 외생 입력으로 사용하되 실제 GPC와 막 질량은 숨긴다. 예측하려는 양을 입력하여 재현했다고 하는 순환 검증 금지. 신규 H1 이력 파일: not found.
5. **H2**: 같은 장비의 별도 신규 런에서 기준 TMA 1.0 s, 물 2.0 s, 각 퍼지 3.0 s, 나머지 기준과 동일. 같은 모델과 허용 기준 사용. 저온/공존/깊은 구조는 별도 창 외 검출 시험으로 분리한다.

### 7.2 관측량, 오차, 분모

| 항목 | 예측 및 독립 관측 | 오차 단위 |
|---|---|---|
| 공급 | 펄스별 TMA/물 절대 도즈, 배치 병 순소비 | µmol/pulse MAE, g/batch bias |
| 퍼지 | 종별 적분 및 런 총량 | standard L/cycle, standard L/run |
| 성장 | 1500회 두께 증가/1500, 제품 면적 평균 GPC, 밀도/조성 및 막 질량 | Å/cycle, mg/batch-cycle, 두께 맵 nm |
| 배기 | 교정 QMS/FTIR 및 총유량의 종별 적분/파형/지연 | µmol/cycle, mol/s RMSE, s |
| 원소 수지 | 독립 Al/O/C/H 유입·유출·제품·벽·잔류 계측 | mol-atoms/cycle, % of input |
| OOD | 창 외 런 정상 통과 여부 | false accept/reject 횟수/전체 해당 런 |

$$e_j=\hat y_j-y_j,\quad {\rm MAE}=\frac1N\sum_j|e_j|,\quad
{\rm RMSE}=\sqrt{\frac1N\sum_j e_j^2},\quad {\rm bias}=\frac1N\sum_j e_j.$$
$$B_{\rm rel}=100\frac{\sum_j(\hat y_j-y_j)}{\sum_jy_j}\ \%.$$

N은 해당 관측 수, y_j 실측, yhat_j 예측. 분모 0이면 상대값 NA, 절대 오차를 사용한다. 서로 다른 런의 크기, 반복과 시간샘플을 혼동하지 않는다. 이 지표는 본 보고서의 정의이다.

### 7.3 결과 보기 전 허용오차 결정

JCGM 100/106의 불확도·적합 판정 원리를 적용한다. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 .
사용 목적별 요구를 먼저 정한다. 공장 구매 비용 허용오차 B_mat [원/배치], 재료 단가 c_i [원/kg]가 알려지면 B_i를 ΣB_i≤B_mat로 배정하여 δ_i,req=B_i/c_i [kg/배치]로 정의. 목표 막 두께 오차 δ_h [nm]가 주어지면 평균 GPC δ_g=δ_h/N_cyc [nm/cycle]. 실제 제조사 구매·품질 허용치: **not found**.

표준불확도 전파(측정식 f, 입력 공분산 Σ):
$$u_c^2(y)\simeq\nabla f^T\Sigma\nabla f,\qquad
u^2(\Delta m)=u^2(m_1)+u^2(m_2)-2\,{\rm cov}(m_1,m_2).$$
강한 비선형이면 분포 전파. 전후 계량 차이의 평균 불확도를 사이클 수로 나누는 것은 개별 펄스 변동이 그렇게 감소한다는 뜻이 아니다. 오차 불확도 u_e는 예측과 측정 사이 공분산을 포함한다. 확장불확도 U_e=k u_e에서 k는 사전 선택; 분포/자유도 전제 없이 k=2를 정확한 95%로 고정하지 않는다.

보수적인 guard-band 판정(제안): |e|+U_e≤δ_req이면 PASS, |e|−U_e>δ_req이면 FAIL, 중간 INCONCLUSIVE. 불확도가 지나치게 크면 센서를 개선한다. 내부 질량 수지가 수치상 0이 되는 것은 코드 테스트이지 실제 물리 정확도 합격이 아니다.

임시 목표 예시(사용자 승인 전, 문헌의 합격 규격 아님): 배치 원료별 상대 오차 5%, GPC 절대오차 0.05 Å/cycle, Al 수지 상대 오차 5%, 배기 파형 지연은 교정된 계측 분해능을 바탕으로 정한다. 실제 요구와 불확도가 이 목표를 지지하지 않으면 검증 자료를 열기 전에 변경하고 새 holdout을 등록한다. H1/H2 실측, 실제 예측오차, 합격 판정: **not found (미실행)**.

## 8. 구현 순서 및 조사 한계

| 단계 | 상태와 산출 | 독립 확인 |
|---|---|---|
| L0 계량 | 실제 도즈·유량 적분, phase, 병 재고 | 유량 교정, 단위, 재시작 동일성 |
| L1 정상 성장 | L0+실측 GPC, 면적/밀도/조성 | 병 소비, 독립 두께 |
| L2 반응 | L1+기체/표면 상태, 공급·퍼지 동역학 | 도즈 변화, tail, 미포화 |
| L3 배출 | L2+부산물, 트랩·저감 | 절대 종별 배출 및 원소 수지 |
| L4 구조 | 공간 구획, 확산, 다른 화학 | 위치별 막 두께·조성 |

권장: L0/L1부터 공장 경제 장부에 적용하고 L2는 조건부 레버 탐색에 사용하며, L3 절대 배출은 실제 독립 계측 후 검증한다. 위 단계는 본 보고서의 설계 제안이다. 데이터가 없는 출력은 unknown/미확정으로 기록한다.

아직 확보하지 못한 항목: 같은 장비의 절대 도즈 및 배기 trace와 GPC의 완전한 동시 원시 데이터, 센서별 교정/불확도 및 상관, 벽·배관/트랩 축적, 종별 배기 및 저감 후량, 유효 벽 반응용량 및 체류시간, 신규 holdout과 제조사 허용오차 — 모두 not found. 각 항목은 독립 계측으로 확보해야 한다. 서로 다른 논문의 데이터를 같은 런으로 연결하지 않는다.

조사 한계: 일반 웹 검색으로 접근 가능한 논문 원문·저자 PDF·표준 초록을 확인했다. 일부 출판사 본문, 유료 표준 전문 및 PDF 도표 스크린샷 요청이 실패하여 접근 가능한 본문/도표 설명에 한정했다. 수치 범위는 해당 문헌의 장비·조건으로 제한했고, 학위논문과 계산 연구를 독립 저널 실측으로 혼동하지 않았다. 제안 모델, 대표 화학, H1/H2 및 임시 허용오차는 연구자가 선택했으며 실제 코드 실행 또는 장비 검증을 완료한 것이 아니다.

## 9. 최종 권고–근거 URL 대응표

| ID | 권고 | 근거 URL |
|---|---|---|
| R01 | B0 병 소비/B1 챔버/제품·벽/B2 배기를 분리 | https://doi.org/10.6028/jres.124.005 ; https://doi.org/10.1115/1.4001686 ; https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |
| R02 | 실제 화학종 유량·표준 상태·MFC 교정으로 도즈 적분 | https://www.nist.gov/laboratories/tools-instruments/gas-flow-standards ; https://doi.org/10.6028/jres.124.005 ; https://store-us.semi.org/products/e05600-semi-e56-test-method-for-determining-accuracy-linearity-repeatability-short-term-reproducibility-hysteresis-and-deadband-of-thermal-mass-flow-controllers ; https://physics.nist.gov/cuu/pdf/all.pdf |
| R03 | 실제 펄스·압력과 밸브 시간 분리 및 도즈 교정 | https://doi.org/10.1063/1.4774042 ; https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests |
| R04 | 면적·밀도·GPC·조성으로 막 편입 및 원소별 이용률 | https://doi.org/10.1063/1.1940727 ; https://doi.org/10.1115/1.4001686 ; https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |
| R05 | 표면 계수를 독립 SFG/LHAR로 구하고 공급 이용률과 분리 | https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.5093620 |
| R06 | 기체 저장·퍼지 및 사이클 간 잔류를 보존적으로 적분 | https://doi.org/10.3390/pr1020128 ; https://doi.org/10.1063/1.4774042 |
| R07 | 벽·미지 배출을 0으로 간주하지 않고 원소 보존 | https://doi.org/10.1115/1.4001686 ; https://doi.org/10.1021/acs.jpcc.0c07602 ; https://doi.org/10.1063/1.4774042 |
| R08 | 장비별 적용 창 및 저온/공존/높은 AR의 실패 표시 | https://doi.org/10.1063/1.4939654 ; https://doi.org/10.1116/1.5093620 ; https://doi.org/10.3390/pr1020128 |
| R09 | Fig. 8(b) 상대 trace/QCM으로 부분 검증; 절대 배기는 보류 | https://bpb-us-w2.wpmucdn.com/web.sas.upenn.edu/dist/2/579/files/2019/11/RevSciInstrum_84_014102.pdf ; https://doi.org/10.1116/1.3455187 |
| R10 | 300 mm 병 소비 자료의 규모 비교; 같은 결과 역산을 독립 검증으로 금지 | https://aaltodoc.aalto.fi/server/api/core/bitstreams/fc69dff2-1f99-471d-ba71-ec888e4f7063/content |
| R11 | 사전 허용오차/불확도, 봉인한 신규 H1/H2 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
| R12 | 계량/성장 먼저, 동역학 조건부, 절대 배출은 추가 실측 후 | https://doi.org/10.6028/jres.124.005 ; https://doi.org/10.3390/pr1020128 ; https://doi.org/10.1063/1.4774042 ; https://doi.org/10.1116/1.5093620 |
