---
id: P01-webgpt-critic
question_id: P01
domain: common-engine
source: webgpt-critic
title: 독립 실측 검증 — 쓸 수 있는 공개 측정 자료와 허용오차를 미리 정하는 법
origin: 공통 엔진 현황(11-23) — 독립 실측 정확도 인정 0건 · 불확실성/실측 피드백 4/10
---
# P01 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공통 물리 엔진의 독립 실험 검증: 모델이 실패하는 조건과 거짓 합격을 방지하는 판정 계약

조사 기준일: 2026-11-29. 대상: TAKT 공통 물리 엔진 P01. 일반 조사 원문은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P01/webgpt.md 에서 직접 읽었다. 이 보고서는 그 목록을 반복하지 않고 반증 가능성, 실패 조건, 데이터의 독립성과 판정 오류를 중심으로 보완한다. Deep Research는 사용하지 않았다.

## 1. 핵심 판정

**공통 인터페이스의 재사용 가능성과 물리 예측의 재사용 가능성은 서로 다른 명제다.** 기하 인식, 단위, 상태 저장, FMI 연결이 잘 작동해도 물리식의 적용 영역을 넘는 순간 실제 측정과 불일치할 수 있다. 기존 자체 평가 65/100, 실측 피드백 4/10, 독립 실험 정확도 채택 0건은 프로젝트 내부 잠정 수치다. 이 조사로 점수를 올릴 근거는 없다. 기존 온도제어 키트 1,202점과 석고 흡착 37점은 유용한 선행 시험이지만 독립적으로 채택된 허용오차 계약을 대신하지 못한다.

특히 다음 반례들은 현재의 미완성 범위와 직접 대응한다.

| 반증 | 문헌에서 확인된 사실 | 우리 모델에 대한 반증 가설 |
|---|---|---|
| 엘보 손실은 독립 합산이 아닐 수 있다 | 근접 엘보 실험에서는 배치 및 간격이 중요하며, 충분히 멀어져야 두 단품 손실의 합에 접근한다. Mylaram & Idem (2005), HVAC&R Research. https://doi.org/10.1080/10789669.2005.10391130 | 단일 엘보가 맞아도 3차원 연속 배관에서 틀릴 수 있다. |
| 흡착/탈기의 측정법 자체가 결과를 바꾼다 | 비베이크 챔버의 압력상승법과 throughput법은 서로 다른 탈기율을 줄 수 있다. Akaishi (2001), Shinku. https://doi.org/10.3131/jvsj.44.598 | 다른 펌프를 연결하면 기존 탈기 파라미터가 더는 맞지 않을 수 있다. |
| 열 모델의 합격이 수분 모델의 합격은 아니다 | 국제 HAM 비교시험에서 수분 예측이 열 예측보다 어려웠고 물성 입력의 오류도 관찰됐다. Dang et al. (2025), Building and Environment. https://doi.org/10.1016/j.buildenv.2025.112867 | 온도와 최종 질량만 맞춘 건조 모델은 내부 수분과 과도응답을 틀릴 수 있다. |
| 같은 CAD 면도 다른 접촉 열저항을 가진다 | 접촉압, 기체압/종류, 표면 상태와 열유속을 바꿔 실험한 접촉 연구가 있다. Abelson & Abdou (2001), Fusion Technology. https://bpb-us-w2.wpmucdn.com/research.seas.ucla.edu/dist/d/39/files/2019/08/Abelson-Experimental-Measurement.pdf | 면 역할을 맞혀도 실제 접촉 열저항은 식별되지 않는다. |
| 단일 Langmuir 반응식으로 포화되지 않을 수 있다 | TMA/H2O ALD의 물 단계에서 soft saturation이 관측되었다. Arts et al. (2019), JVST A. https://doi.org/10.1116/1.5093620 | 일정 단면에서 맞춘 단일 흡착식이 다른 온도·노출에서 실패할 수 있다. |
| 유명한 솔버도 사용자 입력이 틀리면 실패한다 | IEA Annex 58 블라인드 비교에서는 일부 프로그램이 잘 맞았으나 입력 오류로 실패한 팀도 있었다. Strachan et al. (2015), Journal of Building Performance Simulation. https://doi.org/10.1080/19401493.2015.1064480 | CAD→경계조건→모델 조합 경로까지 블라인드 검증해야 한다. |

이하 **[관측]**은 논문에 보고된 실험 또는 문헌 비교, **[해석]**은 해당 결과의 한계, **[제안]**은 TAKT에 적용하기 위해 설계한 시험이다. 수치 허용오차를 논문으로부터 직접 얻지 못한 경우는 not found라고 적었다. 원시 파일을 직접 내려받아 재계산한 조사나 실제 TAKT 실행 결과는 아니다. 접근이 차단된 출판사 원문은 공개 기관 저장소, 공식 문서, 원 논문의 공개 초록/검색 색인으로 대체했으며, 라이선스나 불확실성이 확인되지 않은 자료는 채택 보류로 남긴다.

## 2. 배관: 단품 손실 상관식의 위험한 외삽

### 2.1 연속 엘보와 고 Reynolds 수

기본식(비압축성 단상, 정상류, 단면 일정)은 다음과 같다.

$$
Re=\frac{\rho vD}{\mu},\qquad
\Delta p_{\rm model}=\frac{\rho v^2}{2}\left[f_D\frac{L}{D}+\sum_i K_i\right].
$$

$\rho$ [kg/m³], $v$ [m/s], $D,L$ [m], $\mu$ [Pa·s], Darcy 마찰계수 $f_D$, 국부 손실계수 $K_i$ [무차원], 압력손실 [Pa]. 이 식은 구간의 국부 손실을 독립으로 취급하는 가설이며, 정압차를 그대로 비가역 전압손실과 같게 두면 단면·고도 변화에서 잘못된다. 기준 속도와 압력 탭 위치를 실험 정의와 일치시켜야 한다. 기존 보고서의 NIST TN 2342는 이 구별을 위한 기준 시험으로 유지하되, 단일 엘보 결과의 범위만 인정한다. https://doi.org/10.6028/NIST.TN.2342

[관측 1] Coffield, McKeown & Hammond (1997), ASME Fluids Engineering Division Summer Meeting, WAPD-T-3117, 두 90° 엘보의 비가역 손실 실험. 상대 방향 세 종류, 거리 일곱 종류, 곡률비 1.2를 다루었다. 실험 목적 자체가 단일 엘보에서 복수 엘보로 넘어가는 손실을 정량화하는 것이다. 다운로드: https://digital.library.unt.edu/ark:/67531/metadc685433/ ; PDF/그림 제공. 개별 측정값의 전체 표, 불확실성 전파와 별도 재배포 라이선스는 이번 조사에서 not found. 방향·간격별 숫자 곡선을 직접 확인해 추출하기 전에는 단일 보정계수를 등록하지 않는다.

[관측 2] 같은 연구진의 후속 고 Reynolds 수 실험, Coffield, Hammond & McKeown (1999), Bettis Atomic Power Laboratory 기술보고서: 기존 상관식이 원 실험 범위를 수 자릿수 넘겨 외삽되었고, Re=4×10^7에서 새 단일 엘보 실측 손실계수는 기존 상관식 값의 약 절반이었다고 보고한다. 이는 TAKT의 유량 범위에서 오차가 50%라는 뜻은 아니다. 외삽의 실제 실패 사례다. PDF: https://digital.library.unt.edu/ark:/67531/metadc715556/ ; 기계 판독 원자료, 재배포권, 본 보고서에서 사용할 확장불확실성: not found.

[관측 3] Mylaram & Idem (2005), HVAC&R Research 11(1), 133–146. ANSI/ASHRAE 120-1999를 따라 덕트 단품 여섯 종류와 동일 엘보 쌍을 시험했다. 충분한 간격에서는 대부분의 쌍 손실계수가 단품 두 배의 약 10% 이내로 접근했다. 이 10%는 해당 덕트 실험의 관측이지 허용오차나 모든 배관의 안전 간격이 아니다. https://doi.org/10.1080/10789669.2005.10391130 ; 후속 RP-1682 실험/CFD 연구 https://doi.org/10.1080/23744731.2016.1268904 . 원시 파일, 측정불확실성, 별도 데이터 라이선스 not found; 논문 접근 제한.

[제안] 각 기하 조건에서 측정한 쌍 손실계수와, 각각 독립 실험한 단품의 계수로 반증량을 정의한다.

$$
\delta K(s/D,\phi,Re)=K_{12}-(K_1+K_2),
\qquad r_{\rm int}=\frac{\delta K}{K_1+K_2}.
$$

$s$ [m]는 두 피팅 간격, $\phi$는 엘보 평면 간 각도, $K_{12}$는 중간 직관 마찰을 제거한 쌍 손실계수다. 분모가 충분히 큰 경우만 $r_{\rm int}$를 사용하고 작은 경우에는 절대 $\delta K$를 보고한다. $r_{\rm int}=0$은 검증해야 할 영가설이지 기본 사실이 아니다. 실험에서 유의한 $\delta K$가 나오면 방향에 따라 상향/하향 보정을 모두 허용한다. 보정식을 동일 시험에서 추정했다면 다른 거리·방향·Re에서 재시험해야 한다. 임의의 D 배수로 독립성 경계를 설정할 일반 수치: not found.

### 2.2 Tee: 유량 분할의 부호와 기준량 문제

[관측] Reimann, Brinkmann & Domański (1988), KfK 4399, Kernforschungszentrum Karlsruhe, 제6.1절은 직경비 $D_3/D_1=0.52$, 물 유입속도 1.7–8.7 m/s에서 단상 물 실험 결과를 제시한다. 분기 방향/직경이 다른 2상 실험도 포함하지만 TAKT 단상 모델과 혼용하면 안 된다. 1번 유입, 2번 직진, 3번 분기로 정의하고 $r=\dot m_3/\dot m_1$로 놓았을 때 해당 보고서의 단상 경험식(6.1)은 다음과 같다.

$$
K_{13}=1.1477-2.02045r+9.1725r^2,\qquad
K_{12}=-0.0138-0.03915r+0.3922r^2.
$$

같은 보고서의 직경비 1에 대한 선행 실험식(6.2):

$$
K_{13}=1.0369-0.9546r+1.2123r^2,\qquad
K_{12}=0.1571-0.9197r+1.09r^2.
$$

출처/다운로드: https://publikationen.bibliothek.kit.edu/270027010/3813353 . 식은 원 논문 데이터의 최소제곱 요약이며, 계수 무차원, $r$은 질량유량비. 제6.1절의 압력 분포와 곡선은 공개 보고서에서 읽을 수 있다. 보고서는 권리를 유보한다고 명시한다. 별도 원시 CSV, 데이터 재배포 허가와 단상 각 점의 불확실성: not found. 위 경험식 자체를 넣고 같은 식을 정답으로 삼으면 물리 검증이 아니다. 특히 해당 식에서 $r=0.2$이면 직경비 0.52의 $K_{12}\approx-0.005942$로 계산된다(보고식에 대한 본 보고서의 산술 예시, 독립 실측값 아님). 단일 유로의 손실계수는 정의에 따라 음수가 될 수 있다는 반례이며, 이를 전체 접합부가 에너지를 생산한다는 의미로 해석하면 안 된다.

[제안] 정압과 전압을 분리하고 기준 속도를 고정한다. 비압축성 등밀도·수평 정상류 조건에서 접합부 전체 기계적 동력수지를 검토한다.

$$
\sum_{\rm in}\dot V_i p_{t,i}-\sum_{\rm out}\dot V_i p_{t,i}\ge0,
\qquad p_{t,i}=p_i+\tfrac12\rho v_i^2+\rho gz_i.
$$

$\dot V_i$ [m³/s]는 각 방향 유량의 양의 크기, $p_t$ [Pa], $z$ [m], $g$ [m/s²], 좌변 [W]. 기계적 동력 공급이 없는 정상 수동 접합부에 대한 제안 판정식이다. 실제 비균일 속도장에는 에너지 보정계수도 고려해야 한다. 분기별 계수 부호를 무조건 양으로 클램핑하지 않고 전체 에너지 일관성을 별도 시험한다. 압축성·과도류에서는 이 식을 그대로 쓰지 않는다. Oka, Nozaki & Ito (1996), JSME International Journal Series B 39(3), 489–498의 합류 Tee 실험도 단면적비 11.44와 17.72, 접합부 곡률 영향에 대한 별도 실험을 제공한다. https://doi.org/10.1299/jsmeb.39.489 . 데이터 라이선스, 원시 파일 및 각 점 불확실성 not found.

### 2.3 매니폴드: 총 유량이 맞아도 각 가지는 틀릴 수 있다

[관측] Li & Hrnjak (2021), International Journal of Refrigeration 126, 45–56, 4/10/50/100장 판형 열교환기 연구. 압력 프로브를 헤더에 삽입해 압력 분포를 재고, 채널 압력차와 마찰계수 상관식으로 채널 유량을 산출했다. U형 헤더의 초반 채널 유량은 증가한 뒤 감소했고, 100장 모델의 예측은 50장보다 부정확했다. 연구에서 1D 모델을 사용 가능하게 만든 핵심은 헤더의 운동량 전달을 고려한 것이었다. https://doi.org/10.1016/j.ijrefrig.2021.01.026 ; 원문 색인 https://www.sciencedirect.com/science/article/pii/S0140700721000463 . **직접 유량계로 측정한 데이터와 압력으로 역산한 유량은 독립 센서가 아니다.** 역산에 쓰인 마찰 모델을 우리 모델에도 공유하면 오차가 인위적으로 상쇄될 수 있다. 해당 연구의 공개 원시 유량 데이터/불확실성/재배포 라이선스 not found. 기존 조사의 NASA Dittrich 매니폴드 보고서(https://ntrs.nasa.gov/api/citations/19720011305/downloads/19720011305.pdf)는 비교 자료로 유지한다.

[관측] Kumaran, Kumaraguruparan & Sornakumar (2013), Applied Thermal Engineering 58, 205–216, 25채널 헤더 연구는 헤더 형상과 입·출구 배치를 바꾸었고, U형에서 최소 압력손실을 예측하는 것과 균일 분배가 항상 같은 목표가 아니라고 보여준다. 모델이 설명하는 박리와 재순환은 국부 기하 효과다. https://doi.org/10.1016/j.applthermaleng.2013.04.026 . 원시 파일/개별 불확실성/재배포 라이선스 not found.

[제안] $x_i=\dot m_i/\sum_{j\in{\rm outlets}}\dot m_j$ [무차원]를 유출 방향 기준으로 정의하고, 압력차 [Pa], 최대 가지오차 $\max_i|x_i^S-x_i^D|$, 최소 유량 가지의 일치 여부, 질량 보존 잔차 [kg/s]를 모두 측정한다. 역류가 있을 때는 유출 집합/부호 정의를 명시하고 각 signed flow를 별도로 보고한다. 같은 총 10 g/s를 맞춘 것만으로 분배를 합격시키지 않는다. 공급 유량이 변하는 상황에 대해서는 step/ramp, 역류, 온도에 따른 $\rho,\mu$의 변화에 대한 독립 시험을 분리한다. 이 모든 것을 동시에 만족하는 공개 원시 단상 매니폴드 실험과 불확실성/라이선스 패키지: not found. 현재는 제한 범위의 관측 비교와 직접 분기 유량계를 이용한 자체 시험을 병행하는 것이 합리적이다.

## 3. 다공성 건조: 질량곡선의 일치와 내부 상태의 오류

### 3.1 세라믹/알루미나의 건조에서 수축을 생략할 때

[관측] Arvanitidis, Kothalis, Konstantinidis, Kostoglou & Georgiadis (2023), Drying Technology 41(8), 1365–1382. 움직이는 경계의 1D 확산 모델을 문헌 실험과 비교하고, 산업 점토의 세 건조 시험으로 탈착 등온식 파라미터를 식별했다. 수축 정도에 따른 공극률 변화는 건조율 및 재료 내부 분포에 큰 영향을 주었다. https://doi.org/10.1080/07373937.2022.2153135 ; 저자 소속기관 공개 초록 https://experts.mcmaster.ca/scholarly-works/3297143 . 세 건조 실험의 자료는 식별에 사용됐으므로 동일 곡선을 독립 검증으로 다시 세지 않는다. 원시 다운로드·측정불확실성·데이터 라이선스: not found.

기존 보고서가 이미 사용한 Oummadi 등의 MRI 연구는 초기 수축 단계에서 물 분포가 균일할 수 있음을 보고한다. 즉 모든 단계에서 큰 구배가 생기는 것도 아니다. https://www.sciencedirect.com/science/article/pii/S0955221919302298 . 별개로 Arvanitidis 등의 움직이는 경계 모형은 고정 CAD 체적을 전제로 한 엔진에 대한 좋은 반증 시험이다. 물성 상수의 범용 범위($D_{\rm eff}$ [m²/s], $k$ [W/(m·K)], $c_p$ [J/(kg·K)]) 및 실측 수축/온도/수분 전체를 포함하는 알루미나 raw dataset: not found. 재료와 조건을 모르고 범위를 대입하지 않는다.

[제안] 수분을 건조 고체 질량 기준 $X=m_w/m_d$ [kg/kg]로 고정하고, 다음 보존식으로 질량 추적을 검사한다.

$$
m_w(t)=m_d\bar X(t),\qquad
\frac{d}{dt}\int_{\Omega(t)}c_w\,dV=-\int_{\partial\Omega(t)}j_{w,{\rm rel}}\,dA
$$

$c_w$ [kg/m³]는 현재 체적 기준 물 질량농도, $j_{w,{\rm rel}}$ [kg/(m²·s)]는 움직이는 경계에 상대적인 외향 물 질량 플럭스다. 내부 액체/증기 상변화는 총 물 질량의 소스가 아니다. 초기 체적 고정 가정은 $\Omega(t)$ 변화가 허용오차보다 작은 경우에만 인정한다. 체적·질량·표면온도·내부 수분 분포를 분리해 점수화하고 초기 일정 건조율 구간, 전이 시점, 후기 건조율을 각각 평가한다. 열·물질 표면전달 계수와 내부 확산계수를 같은 질량곡선으로 동시에 피팅하지 않는다. 앞선 문헌 및 모델 불일치 식별 연구 https://doi.org/10.1088/0266-5611/30/11/114007 에 근거한 제안이다.

### 3.2 가장 강한 새 반증 자료: KU Leuven HB-CB와 국제 round robin

Dang, Janssen & Roels (2024), Building Simulation 17(11), 1893–1907. https://doi.org/10.1007/s12273-024-1176-8 . 4종 벽체 조합(규산칼슘판, 미네랄울, 목섬유판, 방습층)에서 제어한 경계조건에 대한 내부 온도, RH, 열유속, 수분 질량을 측정했으며 동일 배치 재료 물성과 표면전달 계수도 제공한다. 공개 데이터 다운로드: https://zenodo.org/records/10998834 . 저장소 색인에서 두 XLSX(물성; 경계조건+표면전달+응답) 확인. 개별 열/수분 센서의 불확실성 수치 및 데이터 라이선스는 기록 페이지 직접 접근 429 제한으로 완전 확인하지 못했다: not found. 논문 링크와 다운로드 후보는 확보했지만 실제 워크북을 읽어들여 분석하지는 않았다.

Dang, Guimarães, Sarkany et al. (2025), Building and Environment 276, 112867, 2023–2024년 국제 비교 실험은 19개국 38개 그룹의 모델을 검토했다. https://doi.org/10.1016/j.buildenv.2025.112867 ; 공개 저자 원고 페이지 https://discovery.ucl.ac.uk/id/eprint/10206361/ . 이 비교에서 열 전달 예측은 대부분 비교적 견고했지만 수분 전달은 어려웠으며, 실제 측정된 물성을 입력으로 쓰면 불일치가 감소하는 사례와 물성 구현 오류가 있었다. 정확도 개선의 크기와 팀별 실패율은 원고 전문을 이번 검색에서 확보하지 못했으므로 not found. 따라서 38팀 모두 실패 또는 통과라고 해석하지 않는다.

[관측] Busser, Berger, Piot, Pailha & Woloszyn (2019), Drying Technology 37(11), 1363–1395, 다공성 건축자재 실험-모델 비교 리뷰는 실험에서 이동하는 수분 전선이 계산보다 앞서는 경향, 흡습성이 강한 재료 및 동적 경계조건에서 큰 차이, 흡탈착 이력과 온도 의존성의 중요성을 지적한다. 확산만 가정하는 모델에 대류 수분 전달이 중요할 수 있다고 해석한다. https://doi.org/10.1080/07373937.2018.1502195 . 리뷰이며 모든 재료에 통용되는 실험 법칙이나 정량 보정계수가 아니다.

[제안] HB-CB에 다음 세 모델을 블라인드로 비교한다: (A) 단일 등온식·고정 확산, (B) 측정된 함수형 물성, (C) 필요시 이력/열결합을 도입한 모형. 단, (B),(C)의 파라미터를 평가 구간 수분 결과로 피팅하지 않는다. RH는 상대습도 %포인트로, $T$는 K, $m_w$는 kg, $q''$는 W/m²로 분리하고 네 값을 모두 기록한다. 흡탈착 함수 $X_{\rm eq}(\phi,T,b)$에서 $\phi$ [0–1]는 RH, $b$는 흡착/탈착/스캐닝 이력 상태다. $X_{\rm eq}$가 같은 RH에서 경로와 온도에 따라 달라지면 단일 함수 $X_{\rm eq}(\phi)$의 가정이 깨진다. 흡탈착 이력의 보편적 계수와 TAKT 허용오차: not found. HB-CB는 벽체 시험이라 알루미나의 계수를 직접 제공하지 않는다. 동일 모델 구조의 반증 가능성만 공유한다.

## 4. 진공: pump-down 곡선에서의 비식별성과 계측 한계

### 4.1 동일 압력 이력에 상이한 물리 원인

등온·일정 체적 근사에서

$$
V\frac{dp}{dt}=Q_{\rm des}-Q_{\rm reads}+Q_{\rm leak}+Q_{\rm perm}-S_{\rm eff}(p,g,t)p.
$$

$V$ [m³], $p$ [Pa], 시간 [s], 각 $Q$ [Pa·m³/s], $S_{\rm eff}$ [m³/s], $g$는 기체종. $p$ 하나만 재면 $Q_{\rm net}$과 $S_{\rm eff}$는 일반적으로 분리 식별되지 않는다. 예를 들어 임의의 $\Delta S$에 대해 $Q'_{\rm net}=Q_{\rm net}+\Delta S p$, $S'_{\rm eff}=S_{\rm eff}+\Delta S$를 동시에 놓으면 우변은 같다(본 보고서의 대수적 반례; 각 값의 물리적 허용범위는 별도 적용). 따라서 압력곡선의 낮은 RMSE만으로 펌프와 탈기 모형이 각각 맞았다고 판단할 수 없다.

[관측] Akaishi (2001), Shinku 44(6), 598–600: 비베이크 용기의 압력상승법과 throughput법 사이의 탈기율 차이가 물의 가역 재흡착으로 인해 펌핑 속도에 의존하는 현상과 관련될 수 있다고 논했다. https://doi.org/10.3131/jvsj.44.598 . 공개 J-STAGE 논문, © Vacuum Society of Japan, 원시 수치와 데이터 라이선스 not found. 열 탈기의 측정법과 재흡착 문제를 별도로 정리한 Jousten의 CERN 강의 자료 제5절도 참고: https://cds.cern.ch/record/455558/files/open-2000-274.pdf . 해당 문헌은 재흡착이 가능한 순탈기와 본래 탈기를 구별한다. 이를 직접 반증하기 위해 같은 표면처리에서 펌핑 속도를 바꾼 시험을 실시한다.

### 4.2 매우 낮은 압력에서는 정확한 실험도 판정 능력이 부족하다

**Fedchak, Scherschligt, Avdiaj, Barker, Eckel, Bowers, O'Connell & Henderson (2021), Journal of Vacuum Science & Technology A, DOI 10.1116/6.0000657**. 동일 기하의 7개 용기를 재료/열처리별로 비교한 NIST 실험이다. 물은 throughput, 수소는 rate-of-rise로 측정했다. 저자 원고 공개: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 ; 논문 https://doi.org/10.1116/6.0000657 . 원고 제III절 근처의 확장불확실성 기술과 그림을 확인했다. 다음은 원 논문에 보고된 값이지 TAKT의 허용오차가 아니다.

| 물리량/조건 | 실험 결과/불확실성(논문 k=2 기준) |
|---|---|
| 물 탈기, t=10^4 s | 316L 계열과 316LN 계열의 값이 304L보다 3–5배 낮음 |
| 물 탈기율 확장 상대 불확실성 | 33%; 재현성 성분 약 30% |
| 수소 탈기, 비진공소성 스테인리스(125–150°C에서 72h 이상 베이크 후) | 4–8×10^-11 Pa·L/(s·cm²) |
| 수소 탈기율 확장 상대 불확실성 | 기준 10^-11 Pa·L/(s·cm²) 초과 24%, 미만 72% |
| 하루 수준 계측의 저신호 제한 | 약 2×10^-13 Pa·L/(s·cm²)보다 위에서 계측 가능하다는 설명 |

모든 표 항목 출처: Fedchak et al., 2021, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 . 특히 저신호에서 베이크/대기 노출 후 반복성 저하와 게이지 배경 신호가 지배적이다. 같은 기하를 가져와도 기체종/표면 이력에 맞지 않는 상수를 사용하면 검증이 성립하지 않는다. 1 Pa·L/(s·cm²) = 10 Pa·m³/(s·m²) (단위 정의에 의한 환산). 원시 시간열 별도 다운로드와 공동저자 데이터 재배포 라이선스는 not found. 그림·보고식·표를 이용한 제한된 정량 비교 자료이며 대기압에서 목표 진공까지의 전체 pump-down raw 파일이 아니다.

[제안] 실험군을 빈 챔버/시료 포함, 누설 독립 측정, 압력상승법, 2종 이상의 유효 펌핑 조건, 물/수소 분압으로 분리한다. 독립 용적/표면적/펌프 곡선/게이지 기체 보정이 확보되지 않으면 pressure-only 결과는 식별 실험이 아니다. 압력 목표 도달 시간 $t_\star$ [s], 압력의 $\log_{10}(p/p_{\rm ref})$ (무차원, $p_{\rm ref}=1$ Pa 등 사전 고정), 표면적당 탈기율을 각각 비교한다. 로그 변환은 양수이고 검출한계보다 높은 점에서만 한다. 작은 상대 불확실성에서 $u_{\log p}\approx u_p/(p\ln 10)$; NIST의 72%처럼 큰 상대 불확실성에서는 선형화하지 말고 양수 분포 또는 직접 구간 전파를 사용한다. 데이터가 검출한계 아래면 일치가 아니라 censoring/판정 보류. 저신호 불확실성을 임의로 5%로 줄여 적지 않는다.

## 5. 접촉 가열: 평균온도가 접촉계수를 식별하지 않는다

[관측] Abelson & Abdou (2001), Fusion Technology 39, 연구진의 공개 저자 원문. https://bpb-us-w2.wpmucdn.com/research.seas.ucla.edu/dist/d/39/files/2019/08/Abelson-Experimental-Measurement.pdf . Be/316 스테인리스 접촉부에서 기체압/종류, 접촉 하중, 조도, 열유속·방향 등을 변동했다. 단순 CAD 접촉면적이 실제 미소 접촉 면적을 결정하지 않는다. Table II의 조도 6.25 µm 시편에서 진공, 접촉압 0.18/6.38/11.6 MPa 조건에 대해 보고된 TER 오차는 각각 4.4/6.9/8.8%, DBRE 오차는 7.1/15/19%였다. 760 Torr 헬륨, 11.6 MPa에서는 각각 18/41%였다. 이 값은 논문이 정의한 두 오차 산정량이며 독자적으로 동일한 k=2 표준불확실성으로 변환하면 안 된다. 관련 원문 표의 검색 색인에서 확인했고 데이터 파일 및 재배포 라이선스는 not found. 또한 이 실험은 웨이퍼/척 전용이 아니고 접촉 계수 측정의 반증 자료다.

[관측] Rosochowska, Balendra & Chodnikiewicz (2003), Journal of Materials Processing Technology 135, 204–210, 금형 접촉 연구에서도 재질, 미시/거시 표면 기하, 온도, 압력, 오염/윤활층이 열접촉에 중요하다고 정리하고 측정한다. https://doi.org/10.1016/S0924-0136(02)00897X . 별도 공개 원자료/불확실성/라이선스 not found.

[제안] 접촉 네트워크의 간단한 에너지 식을 쓰면,

$$
C_{\rm th}\frac{dT}{dt}=G_c(T_b-T)-G_{\rm loss}(T-T_a),\quad
C_{\rm th}=mc_p,\quad G_c=h_cA.
$$

$C_{\rm th}$ [J/K], $G_c,G_{\rm loss}$ [W/K], $h_c$ [W/(m²·K)], $A$ [m²], $T_b,T,T_a$ [K]. 단순 조건에서 시정수 $\tau=C_{\rm th}/(G_c+G_{\rm loss})$ [s]. $C_{\rm th}$와 $G_c+G_{\rm loss}$를 같은 배율로 늘리면 시정수는 동일하다. 경계 열손실·열용량·접촉계수를 동시에 맞춰 얻은 하나의 온도곡선은 개별 물성의 독립 검증이 될 수 없다. $h_c=q''/\Delta T$에서 $\Delta T$가 작을수록 온도차 상대 오차가 커진다. 독립 오차의 1차 근사에서는

$$
\left(\frac{u(h_c)}{|h_c|}\right)^2
\approx\left(\frac{u(q'')}{|q''|}\right)^2+
\frac{u^2(T_1)+u^2(T_2)-2\,{\rm Cov}(T_1,T_2)}{(T_1-T_2)^2}.
$$

열유속-온도차 공분산이 유의하면 추가 항을 포함한다. 동일 온도계 교정 편향의 공분산을 빼거나 중복 계상하지 않도록 한다. $\Delta T$가 실험 분해능과 비슷한 경우 접촉계수 산출을 보류한다. 소스: 위 접촉 실험의 계측 오차 및 JCGM 106 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

기존 보고서의 Dryad Joshi et al. (2025) ASTM D5470 공개 열전대 시계열은 유지한다(https://doi.org/10.5061/dryad.mcvdnckck ; CC0는 https://datadryad.org/terms 참조). 그러나 steady-state 저항을 동일 실험으로 추출해 과도 접촉법칙을 검증했다고 해서는 안 된다. 독립 측정된 접촉압·접촉저항을 동반하는 웨이퍼 가열 원시 시계열 및 전체 불확실성/라이선스: not found. 일반적인 $h_c$ 수치 범위도 계측 대상/압력/온도/기체/거칠기를 특정하지 않으면 not found. 접촉부 양쪽 온도, 입력전력, 웨이퍼 중심/가장자리 온도, 시간응답, 열수지를 별도로 측정한다. 열처리 공정의 합격은 평균온도가 아니라 최대 온도·최소 온도 및 온도 유지 시간과 연결한다.

## 6. 좁은 채널 흡착/노출: 포화 전선과 화학 반응의 구조적 오류

### 6.1 단일 반응 확률의 실패

Arts, Vandalon, Puurunen, Utriainen, Gao, Kessels & Knoops (2019), Journal of Vacuum Science & Technology A 37(3), 030908. https://doi.org/10.1116/1.5093620 ; 공개 소속기관 기록 https://research.tue.nl/en/publications/sticking-probabilities-of-h2o-and-alch33-during-atomic-layer-depo/ ; 원문 https://acris.aalto.fi/ws/portalfiles/portal/33937809/CHEM_Arts_et_al_Sticking_probabilities_of_H2O_2019_Journal_of_Vacuum_Science_and_Technology_A.pdf . 두께 분포의 전선 기울기에서 얻은 TMA sticking probability는 (0.5–2)×10^-3, H2O는 (0.8–2)×10^-4(무차원). 장비 설정 275°C, 실제 기판 추정 약 220°C에서의 값이다. 물 반응의 경우 낮은 온도에서 soft saturation(단일 Langmuir 포화에서 벗어나는 거동)이 관측됐다. 이 수치는 프로파일의 해석으로 역산된 파라미터 범위이며 독립 센서 측정의 95% 오차 막대라고 주장할 수 없다. TU/e 논문 공개판은 TAVERNE, Aalto 원문은 재사용 권리가 제한됨을 명시한다. 원자료 CSV/독립 측정 불확실성과 데이터 라이선스: not found.

[제안] 현재 엔진의 constant cross-section 모델이 다음과 같은 경우를 명시적으로 검증한다.

$$
\partial_t c=D_{\rm eff}\partial_{xx}c-a_s\Gamma_{\max}\partial_t\theta,\qquad
\partial_t\theta=k_a c(1-\theta)-k_d\theta .
$$

$c$ [mol/m³], $D_{\rm eff}$ [m²/s], $a_s$ [m²/m³], $\Gamma_{\max}$ [mol/m²], $\theta$ [무차원], $k_a$ [m³/(mol·s)], $k_d$ [s^-1]. 일정한 단면, 일정 온도, 한 종류 표면 사이트를 가정한 가역 흡착의 예시식이다. ALD 실험은 여러 half-cycle과 비가역 성장/사이트 변화를 포함할 수 있어 위 식과 그대로 동일시하지 않는다. 낮은 커버리지의 선형 근사에서 유효 반응률 $k_v=a_s\Gamma_{\max}k_a$ [s^-1], 길이 $L$ [m]에 대한 $\Phi=L\sqrt{k_v/D_{\rm eff}}$ [무차원]를 정의한다. $\Phi$만으로 동일한 정상 프로파일을 만들 수 있는 두 개의 $k_v,D_{\rm eff}$가 존재하므로, 시간별 데이터와 독립 확산/흡착 값이 없으면 파라미터의 유일성이 확보되지 않는다. 모델 불일치/비식별성 근거: https://doi.org/10.1088/0266-5611/30/11/114007 .

### 6.2 동일 노출량이 항상 같은 프로파일을 만들지 않는다

[이론/수치 반증] Gonsalves, Velasco, Yim, Järvilehto, Vuorinen & Puurunen (2024), Physical Chemistry Chemical Physics 26, 28431–28448. https://doi.org/10.1039/D4CP00131A . $Kn=\lambda/H$ (평균자유행로 $\lambda$와 채널 높이 $H$ [m]의 비)를 10^-6–10^6까지 바꾼 수치 연구에서 자유분자 영역에서는 일정 노출량 조건에서 프로파일이 동일한 특성이 나타났으나 전이/연속체로 갈수록 침투거리 감소와 전선 기울기 증가가 나타났다. 이것은 **수치 연구 결과이지 새 독립 실험은 아니다**. 좁은 채널이라는 CAD 모양만으로 Knudsen 확산을 자동 선택하면 위험하다는 가설을 제공한다.

Bosanquet 근사의 예는 $D_{\rm eff}^{-1}=D_m^{-1}+D_K^{-1}$, 모든 D [m²/s]. 해당 식의 사용은 기체 전달 조건에 의존한다. 하나의 온도/압력 프로파일에서 $D$를 피팅했다고 임의의 공정까지 적용하지 않는다. 관련 불완전 conformality 모델 논문(2023), Solid-State Electronics 201, 108584는 역반응과 기체 확산을 포함하며 저자가 출판 실험에 수동 보정했다고 명시한다. https://doi.org/10.1016/j.sse.2022.108584 . 보정 데이터와 진정 독립적인 평가 데이터의 정확한 구분 및 데이터의 공개 다운로드는 not found(요청에 의한 제공). 따라서 이 모형의 성공만을 근거로 범용 흡착 정확도를 부여하지 않는다.

기존 원문의 PillarHall 측정 XLSX(https://zenodo.org/records/3974438 , CC BY 4.0, 원문 보고 기준)는 실험 기반으로 유지하되, 공개 Aalto 목록에서 함께 검색되는 시뮬레이션 프로파일(https://doi.org/10.5281/zenodo.4354345 ; https://doi.org/10.5281/zenodo.6997242 )은 모델 출력임을 명확히 분리한다. https://research.aalto.fi/en/organisations/catalysis/datasets/ . 이름에 data가 들어가도 실험 정답지가 아니다. 실제 측정에서는 두께 [nm], 위치 [µm], 침투거리 $x_{50}$ [µm], half-cycle별 공급 압력/온도, 노출량 [Pa·s], 여러 채널 높이 및 반응물에 대한 별도 시험을 요구한다. 반응열과 임의 표면 위상까지 동시에 독립 검증 가능한 공개 raw 데이터셋: not found.

## 7. 벤치마크가 유용하지만 실패하는 방식

| 시험군 | 반대 증거 또는 본질적 한계 | 범용 실제 정확도 |
|---|---|---|
| HAMSTAD/EN 15026 | 정해진 1D 조건의 수치/해석 합치. EN 15026 공개 시험 설명의 2.5% 기준은 참조 계산과의 차이지 실제 재료 오차가 아니다. https://wufi.de/download/EN15026_en.pdf ; https://cordis.europa.eu/project/id/G6RD-CT-2000-00260 | not found |
| BESTEST/ASHRAE 140 | 공통의 가정이나 코드 오류로 여러 프로그램이 같이 틀릴 수 있다. ASHRAE Handbook—Fundamentals (2025), Ch.19, §10.1은 해석·비교·실험 검증을 분리하고 상쇄오차 때문에 전체 에너지 일치가 결정적인 근거가 아니라고 설명한다. https://handbook.ashrae.org/Handbooks/F25/IP/F25_Ch19/F25_Ch19_ip.aspx | not found |
| ERCOFTAC Classic | 실제 실험·DNS/LES·계산 결과의 혼합 컬렉션. 케이스별 정보 수준이 다르고 서로 다른 정답 종류를 같은 점수로 합칠 수 없다. https://cfd.mace.manchester.ac.uk/ercoftac/doku.php | not found; 해당 기하와 난류/수치 모형별로 검토 |
| NIST 배관 | 물/시험 피팅과 제한된 Re에서의 강한 실험. 단일 피팅으로 3D 상호작용·다른 유체를 검증했다고 주장하면 안 된다. https://doi.org/10.6028/NIST.TN.2342 ; 고 Re 반례 https://digital.library.unt.edu/ark:/67531/metadc715556/ | not found; 측정불확실성은 정확도 보장이 아니다 |
| IEA Annex 58 Twin Houses | 블라인드 시 입력 오류로 일부 팀이 크게 불일치했다. https://doi.org/10.1080/19401493.2015.1064480 | 여러 팀 합치 사례와 실패 사례가 공존; 보편적 수치 not found |
| KU Leuven HAM empirical round robin | 수분 예측과 물성 구현이 취약했다. https://doi.org/10.1016/j.buildenv.2025.112867 | 분야·출력별 차이가 있으며 단일 숫자로 요약할 근거 not found |

특히 Strachan, Svehla, Heusler & Kersken (2015), Journal of Building Performance Simulation의 IEA Annex 58 프로젝트에서 21개 모델링 팀은 약 2개월 Twin Houses 측정을 예측하였다. 실측 내부조건 공개 전 블라인드 단계와 공개 뒤 입력 오류를 수정하는 단계가 구분되었다. 상세 측정 파일은 저널 부록으로 안내되고 데이터 DOI가 명시된다. https://doi.org/10.1080/19401493.2015.1064480 ; 부록 https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 . 본 조사에서 데이터 라이선스와 채널별 계측 불확실성 수치는 not found. 건물 데이터라 반도체 공정을 직접 검증하지는 못하나 자동 경계조건 구성과 입력 실수의 영향에 대한 반증 구조는 그대로 채택할 수 있다.

2025년 IBPSA Building Simulation의 ETNA 연구는 물리 측정 기반 Standard 140 시험 도입을 위한 초기 정상상태 사례에서 표면 UA와 열전도율의 추정 문제, 모서리 전도, 강제/자연 대류 구현, 입력 실수와 소프트웨어 문제의 분리를 다룬다. https://doi.org/10.26868/25222708.2025.1269 . 2025년 해당 연구의 진행 상태를 2026년 표준의 최종 채택 여부로 확대 해석하지 않는다. 최신 표준에서 이 실험 세트가 채택된 최종 조항은 not found. 우리도 HAMSTAD/BESTEST 같은 수치 합격과 직접 실험 합격을 따로 기록하고, 모델 자동 선택 경로가 바뀌면 시스템 수준 시험을 반복해야 한다.

## 8. 검증 방법론 자체의 실패와 사전 허용오차

### 8.1 V&V 20: 불확실성과 허용오차는 다르다

ASME V&V 20-2009의 해설 Eça, Dowding & Roache (2020), ASME Verification & Validation Symposium, VVS2020-8826: 특정 실험·특정 응답량에서 모델 오차를 추정하는 절차이며 합격 여부를 자동 판정하는 표준이 아니다. https://doi.org/10.1115/VVS2020-8826 ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; ASME 공식 범위는 검증점 외 보간/외삽의 정확도를 문제별 공학 판단으로 남긴다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

스칼라 응답에서 $E=S-D$; 독립 기여를 전제로 $u_{\rm val}^2=u_{\rm num}^2+u_{\rm input}^2+u_D^2$. $S,D,E,u$는 해당 응답의 단위가 동일하다. 서로 연관된 입력·측정의 경우 $E$의 선형 오차전파는

$$
u_E^2=\nabla E^\top\Sigma\nabla E+u_{\rm num}^2
$$

와 같이 공동 공분산 $\Sigma$를 사용한다(수치 항이 별도로 독립인 경우; 아니면 공동 벡터에 포함). 실험과 계산이 같은 측정 경계조건이나 물성 입력을 공유한다면 공분산이 무조건 0인 것은 아니다. 계측 편향은 데이터 길이가 커진다고 자동 제거되지 않는다. 모델 구조오차를 $u_{\rm val}$에 마음대로 넣어 구간을 넓힌 후 일치한다고 선언하지 않는다. 구조오차는 이 절차로 평가할 대상이다.

[제안] JCGM 106:2012 §8.3.2 guard band의 개념을 빌려(https://www.bipm.org/en/doi/10.59161/JCGM106-2012), TAKT 판정 계약은 다음과 같이 정한다. $U=k u_{\rm val}$는 정당화된 커버리지의 확장불확실성, $T_{\rm use}$는 사용 목적의 허용 모델오차이다.

$$
\begin{array}{ll}
{\rm PASS}:& |E|+U\le T_{\rm use}\\
{\rm FAIL}:& \max(0,|E|-U)>T_{\rm use}\\
{\rm INCONCLUSIVE}:&\text{그 외}.
\end{array}
$$

이는 ASME 표준이 그대로 명령한 합격 공식이 아니라 보수적인 프로젝트 규칙이다. $U>T_{\rm use}$이면 $E=0$이어도 PASS 불가. 반대로 $|E|\le U$는 영오차를 배제 못 한다는 뜻이지 적합성을 입증하는 뜻이 아니다. $k=2$가 모든 분포에서 95%인 것도 아니다. 표본수, 비대칭, 검출한계와 공분산에 맞는 구간을 사전 정한다. 비대칭 구간 $[L,H]$이면 전체가 $[-T_{\rm use},T_{\rm use}]$ 안에 들어오는지, 완전히 밖인지 비교한다. 허용오차를 사후 확장하는 것을 금한다.

**산술 반례:** 가상의 허용오차 5 Pa, 관측 비교오차 1 Pa, 확장불확실성 7 Pa라고 하자. 점오차는 작지만 구간 [-6,8] Pa는 허용구간 [-5,5] 밖까지 걸치므로 INCONCLUSIVE다. 이 숫자는 설명용 합성 사례이며 문헌이나 TAKT의 실제 값이 아니다. NIST 탈기 실험에서 보고된 33%, 72% 확장불확실성처럼 데이터 자체의 정밀도가 결정 요구보다 부족할 수 있다는 점을 보여 준다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 .

### 8.2 V&V 40과 intended use: 하나의 합격률로 모든 결정을 정당화할 수 없다

ASME V&V 40-2018은 의료기기 의사결정 신뢰성 틀이다. FDA의 공식 설명은 모델에 의존하는 정도와 잘못된 결정의 결과가 요구 신뢰성의 근거라고 설명한다. https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=38534 . FDA 2023년 가이드(https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions)는 사용 맥락과 모델 위험을 먼저 명확히 하는 절차를 제시한다. 공장 모델에 대한 의료 규제 준수 주장으로 오용하지 않고 방법만 차용한다.

[제안] 공정 제한 $g_j(y,a)\le0$에 대해, $y$는 예측 응답(예: K, kg/kg, Pa), $a$는 후보 설정점, $g_j$는 해당 공정 제한 단위로 정의한다. 사전 설정한 여유 $M_j$에서 계측/운영 변동·수치 및 모델 오차에 배정할 몫을 구분한다. 예를 들어 미분 가능한 작은 오차에서,

$$
\sum_i\left|\frac{\partial g_j}{\partial y_i}\right|T_i
+ B_j \le M_j
$$

$T_i$ [각 응답의 단위]는 모델에 할당한 오차 예산, $B_j$ [제한의 단위]는 기타 중복되지 않는 운전/입력 변동의 허용 예산, $M_j$ [제한 단위]는 후보 의사결정에 허용된 여유다. 비선형이면 검증된 오차 영역 $\mathcal B$에서 $\sup_{e\in\mathcal B} g_j(\hat y+e,a)\le0$인지 검사한다. 단, 검증점의 오차 구간을 전체 운전 영역으로 자동 확장하지 않는다. 후보 탐색의 목적 함수에서도 작은 오차가 순위를 뒤집는 경우 후보 순위를 판정 보류한다.

우리의 실제 목표온도 한계, 품질에 따른 허용 잔류수분, 압력/시간/두께 허용치 및 실패 비용은 제공되지 않았으므로 절대 허용값(K, kg/kg, Pa, s, nm)의 수치: **not found**. 보편적인 ±5%, ±10%를 택하는 방식은 근거 없음. 수치 설정은 결과를 보기 전 공정 책임자와 확정해야 하며, 아직 확정하지 않은 데이터는 정량 합격으로 표시하지 않는다.

### 8.3 Area validation metric: 시간 순서와 부호를 잃는다

기존 조사에서 사용한 Ferson & Oberkampf (2009), International Journal of Reliability and Safety, https://www.inderscience.com/info/e_inarticle.php?artid=26832 ; NASA DATAWorks UQ mini-tutorial (2023), https://ntrs.nasa.gov/api/citations/20230005909/downloads/DATAWorks_UQ_mini-tutorial_2023%20v2.pdf?attachment=true . 스칼라 분포의 CDF 차이를 적분하는 area metric은

$$
d_A=\int_{\mathbb R}|F_S(z)-F_D(z)|\,dz.
$$

단위는 $z$의 단위다. 시간 순서를 제거해 얻은 분포가 같으면 $d_A=0$이 가능하다. 예를 들어 시간순 실측 [0,1,2] K 증가량에 대해 계산 [2,1,0] K 증가량은 두 경험 CDF가 동일하여 $d_A=0$이나 시간정렬 최대오차 2 K, RMSE $\sqrt{8/3}$ K다(본 보고서의 합성 반례). 온도 상승/냉각, 흡탈착 순환, pump-down에서 순서가 중요한 이유다. 이 지표는 무작위 반복 실험의 독립 응답 분포를 비교할 때 적절할 수 있으나, 동일 시계열을 섞어서 정확도를 평가하면 오용이다. 표본수·상관·측정잡음에 따른 불확실성과 범용 임계치: not found.

[제안] 시간을 정렬한 RMSE와 편향, 전이 시간오차, 최대오차, 끝점오차 및 물리 보존 조건을 함께 기록한다.

$$
{\rm RMSE}=\sqrt{\frac{\sum_i w_i(S_i-D_i)^2}{\sum_i w_i}},\quad
{\rm Bias}=\frac{\sum_i w_i(S_i-D_i)}{\sum_i w_i}.
$$

$w_i$는 고정 시간구간에서의 시간 가중 또는 사전 지정 가중치이며 단위는 비율에서 상쇄된다. 분해능 이하에서 상대오차가 발산하므로 절대값 및 사전 정한 물리 스케일을 함께 사용한다. 1,202 시계열 점은 1,202번의 독립 실험과 동일하지 않다. 전체 시계열 PASS를 주장하려면 점별 95%를 그대로 공동 95%로 착각하지 말고 반복 실험 단위의 동시 신뢰영역 또는 사전 선언된 다중 비교 규칙을 사용한다. 반복수가 부족한 경우 공동 구간 산출은 not found/판정 보류.

### 8.4 보정과 검증의 분리: 순환 검증

Brynjarsdóttir & O'Hagan (2014), Inverse Problems 30, 114007, https://doi.org/10.1088/0266-5611/30/11/114007 . 모델 불일치를 무시하는 보정은 편향된 물리 파라미터와 과도하게 좁은 예측구간을 만들 수 있다. 모델 불일치 항을 추가해도 물리 파라미터와 서로 교란되며, 물리적으로 의미 있는 prior 없이는 식별되지 않을 수 있다는 사례를 제시한다.

$$
D(x)=S(x,\theta)+\delta(x)+\epsilon(x)
$$

$x$는 기하/운전조건, $\theta$는 모델 파라미터, $\delta$는 모델 형태 불일치, $\epsilon$은 측정 오차. 이 식은 개념적 구분이다. $S$가 보정 데이터에 정확히 맞더라도 $\theta$가 실제 물리값이라는 보장은 없다. 다른 형상·압력·온도로 외삽하면 실패할 수 있다. 기존 두 공개 자료가 개발 과정에서 반복적으로 열람되고 모델 선택에 쓰였다면 독립 holdout으로 승격할 수 없다.

[제안] 개발팀은 물성/경계조건·훈련 실험만 보고 식/파라미터/솔버 허용오차를 고정한다. 검증자는 평가 실험의 관측 결과와 해시를 보관하고, 기하 및 필수 독립 입력만 전달한다. 실험 전체(재료 배치, 장비, 방향, 온도, RH 사이클)를 단위로 분리한다. 데이터가 공개되어 이미 열람 가능하므로 기술적으로 완전 블라인드였다고 보장할 수 없다. 첫 노출 기록, 코드 커밋, 계산 결과 해시, 평가 보고를 남기고 실제로 접근하지 않은 외부 또는 신규 실험을 추가한다. 평가 실패 후 모델을 수정하면 그 실험은 진단/개발용으로 전환하고 다음 미노출 실험으로 판정한다. Twin Houses의 블라인드/공개 후 수정 구분을 참고한다. https://doi.org/10.1080/19401493.2015.1064480 .

## 9. 상용·오픈소스 라이브러리의 문서에서 발견되는 반증

| 출처 | 문서에서 확인되는 제한 | TAKT가 오용할 경우 |
|---|---|---|
| Modelica Buildings FixedResistances.PressureDrop | 고정 유량계수, 작은 유량 근처 미분 가능하도록 정규화, 정격 유량 기준 deltaM 기본값 0.3, 역류 비허용 옵션은 역류가 없을 때만. https://build.openmodelica.org/Documentation/Buildings.Fluid.FixedResistances.PressureDrop.html | 작은 유량 정규화를 실제 층류 전이식과 동일시하거나 온도/밀도 변화와 무관한 범용 손실법칙이라고 오인 |
| Buildings FixedResistances.Junction | 포트마다 고정 저항과 선택적 혼합 체적을 갖는 splitter. https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Fluid_FixedResistances.html | 세 저항을 연결한 것만으로 split-ratio 의존 Tee/3D 매니폴드가 검증됐다고 주장 |
| Buildings Fluid.Chillers.Validation | 해석해에 대한 출력/참조 데이터를 보존하고 EnergyPlus 비교도 포함. https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.Validation.html | 패키지 이름 Validation을 실물 실험의 동의어로 기록 |
| Buildings Ice.Validation.ExperimentNIST | NIST 10초 간격 온도·유량·SOC 자료를 제공하지만 충전 1회와 방전 3회 실험으로 성능곡선을 보정했다고 명시. Li et al. (2021), Modelica Conference. https://build.openmodelica.org/Documentation/Buildings.Fluid.Storage.Ice.Validation.ExperimentNIST.html | 측정 시계열이 있다는 사실만으로 독립 평가라고 오인; 추가 holdout 분리 명시 없으면 독립성 not found |
| MathWorks Simscape Fluids T-Junction (TL) (R2022a 이후) | 상관식/사용자 지정/정격용 상수 계수 선택지를 구분. 상수 모델은 정격조건이며 높은 충실도가 필요하지 않을 때 사용하도록 안내한다. https://www.mathworks.com/help/hydro/ref/tjunctiontl.html | 세 국부 저항을 실제 모든 분기점의 검증된 등가 모델로 오인 |
| Modelon Thermal Power Library 2.0 (2025) | MinimalGeometry 열교환기는 정격 압력손실과 열전달계수를 사용자에게 요구. https://help.modelon.com/latest/library_documentation/release_notes/thermalpower/version_2_0/ | CAD 자동화가 필요한 실측 계수까지 알아낸다고 주장. 이 컴포넌트 전용 공개 독립 실험 raw/오차 자료 not found |
| FMI 3.0.2 | FMU get/set/serialization은 capability flag가 지원해야 한다. https://fmi-standard.org/docs/3.0.2/ ; co-simulation 알고리즘 자체는 규격 범위가 아니다. https://github.com/modelica/fmi-standard/blob/main/docs/4___co-simulation.adoc | FMU를 연결했다는 이유로 정확도/복원 가능성을 자동 인정 |

라이브러리 제공자의 실제 정량 검증 데이터가 모든 컴포넌트마다 공개되어 있다는 근거는 not found. 위는 공개 설명과 확인 가능한 구성 모델의 제한이다. 사용한 라이브러리 정확 버전·매개변수·실험 데이터 독립 여부를 검증 원장에 저장한다. Buildings의 master와 릴리스 구현 차이를 혼용하지 않는다.

### 9.1 FMU 결합 오차와 저장 복원의 한계

Sadjina, Kyllingstad, Skjong & Pedersen (2017), Engineering with Computers 33, 607–620, https://doi.org/10.1007/s00366-016-0492-8 . 에너지 잔차를 이용해 공동 시뮬레이션 결합 오차를 추정하고, quarter-car 수치 벤치마크에서 적응 macro step으로 최대 93% 오차 감소 사례를 보고했다. 이는 TAKT 열/수분 네트워크의 오차 감소율이 아니다. 오히려 각 서브모델이 잘 풀려도 결합에서 오류가 생길 수 있음을 보여주는 수치 사례다.

[제안] 결합 링크의 양쪽에서 서브시스템으로 들어가는 동력을 $P_1,P_2$ [W]로 정하면, 이상적으로 $P_1+P_2=0$. 통신 구간의 가짜 에너지 교환은

$$
R_E=\int_{t_n}^{t_{n+1}}(P_1+P_2)\,dt
$$

[J]로 기록한다. 열 플럭스와 엔탈피 유동, 반응열/상변화 항은 상태 소유자를 지정해 중복 계상하지 않는다. macro step, 내부 적분 step, 공간 분할을 각각 세분화하고 응답의 변화와 결합 잔차를 비교한다. $R_E=0$은 필요조건이지 모든 물리가 맞았다는 충분조건이 아니다. FMI state 지원이 없는 컴포넌트는 복원·반복 결합을 할 수 있다고 표시하지 않는다. 기존 30초→60초 동일 이력 검사는 해당 버전/경계 조건에서만 유효하고 새 FMU/새 이벤트/새 물성 히스토리에서도 회귀 및 독립 물리 검증을 분리해서 수행한다.

## 10. 데이터 획득 게이트와 우선순위

기존 일반 조사에서 이미 제시한 단일 엘보, PillarHall, spruce, Dryad, NASA 자료는 버리지 않는다. 다만 이 보고서의 순위는 단순 접근 편의가 아니라 **현재 가정이 실제로 깨지는지 빨리 확인하는 능력** 기준으로 다시 정했다. 모든 데이터는 관측 raw(계측 직접 기록), published table, graph digitization, derived from fitted correlation, numerical/analytical reference를 구별한다. 전체 파일을 다운로드해 스키마/해시/라이선스를 확인하지 않은 자료에는 승인 상태를 부여하지 않는다.

| 순위 / 자료 | 공개 접근, 측정, 불확실성, 라이선스 | 우선 반증과 사전 허용오차 규칙 |
|---|---|---|
| 1. KU Leuven HB-CB, Dang et al. (2024/2025) | XLSX 두 파일; 물성, 경계, 응답, 열유속, 질량. https://zenodo.org/records/10998834 ; 논문 https://doi.org/10.1007/s12273-024-1176-8 ; 불확실성 및 라이선스 세부 확인 not found | 온도·RH·수분·열유속 각각 단위별 한계; 동시 통과 필요. 독립 물성 입력을 동결하고 국제 비교 실패모드를 재현한다. |
| 2. Coffield 1997/1999 엘보 | 공개 DOE 계열 보고서/그림. https://digital.library.unt.edu/ark:/67531/metadc685433/ ; https://digital.library.unt.edu/ark:/67531/metadc715556/ ; 원시 파일·측정불확실성·라이선스 not found | NIST 단품 기준 이후 쌍의 $\delta K$, 절대 Δp; 방향별 허용 구간. 자료 불확실성 확인 전 수치 PASS 금지. |
| 3. Fedchak et al. (2021) | 표·그래프·측정식; 물 33%, 수소 24/72%의 확장 상대 불확실성; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=930674 ; raw 및 명시 데이터 라이선스 not found | 기체종별 탈기율·시간·저신호 판정; 5% 등 목표가 불확실성보다 작으면 합격 불가능. 전체 펌프다운은 별개 시험. |
| 4. Reimann et al. (1988) 및 Oka et al. (1996) | 공개 보고서/논문, 단상 Tee 압력 분포와 유량비, 보고식. https://publikationen.bibliothek.kit.edu/270027010/3813353 ; https://doi.org/10.1299/jsmeb.39.489 ; 원시/불확실성/재배포권 not found | split ratio·직경비별 $\Delta p_t$ 및 가지 분율. 음수 개별 K의 정의/전체 동력 보존을 시험. 피팅식 재현은 검증으로 미인정. |
| 5. Arts et al. (2019) + 기존 PillarHall | Arts 공개 논문/그래프, 원자료 및 불확실성 not found, 논문 TAVERNE(https://research.tue.nl/en/publications/sticking-probabilities-of-h2o-and-alch33-during-atomic-layer-depo/); 기존 XLSX CC BY 4.0(https://zenodo.org/records/3974438). | 실제 반응물·온도·노출별 두께 [nm], $x_{50}$ [µm], 끝단 피복률; 단일 노출식의 외삽을 막는다. |
| 6. Abelson & Abdou (2001) + 기존 Joshi (2025) | 전자는 접촉압/기체/조도별 측정 그림 및 Table II의 오차, 별도 데이터 라이선스/raw not found. https://bpb-us-w2.wpmucdn.com/research.seas.ucla.edu/dist/d/39/files/2019/08/Abelson-Experimental-Measurement.pdf ; 후자는 Dryad 시계열과 분석 코드, CC0 https://doi.org/10.5061/dryad.mcvdnckck . | 온도구배 [K]와 접촉 열저항 [m²·K/W], 시간 [s] 각각 한계. 같은 온도 기록으로 저항 피팅 후 정확도 채택 금지. |
| 7. IEA Annex 58 | 부록 데이터 https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 , 논문 https://doi.org/10.1080/19401493.2015.1064480 ; 데이터 라이선스/개별 불확실성 not found | CAD/입력/동적 조합 경로의 블라인드 실행, 센서·에너지별 한계; 공개 뒤 수정은 개발 기록. |
| 8. 알루미나/세라믹 | Arvanitidis et al. 2023 https://doi.org/10.1080/07373937.2022.2153135 ; 기존 Oummadi 자료 https://www.sciencedirect.com/science/article/pii/S0955221919302298 ; 동시 원시 수축·수분·온도와 불확실성/라이선스 not found | 고정/이동 경계 비교, 시편 질량·체적·수분 구배·온도·시간. 자체 독립 실험 우선. |
| 9. 매니폴드 | Li & Hrnjak 2021 https://doi.org/10.1016/j.ijrefrig.2021.01.026 (압력에서 유량 역산); NASA 기존 보고서 https://ntrs.nasa.gov/api/citations/19720011305/downloads/19720011305.pdf ; 현대 raw/불확실성/라이선스 not found | 직접 계측 가지 유량과 총 압력손실을 별도 판정. 전체 유량 일치만으로 통과하지 않는다. |
| 별도 검증층. HAMSTAD, EN15026, BESTEST, ERCOFTAC | https://wufi.de/download/EN15026_en.pdf ; https://data.ashrae.org/standard140/ ; https://cfd.mace.manchester.ac.uk/ercoftac/doku.php | 해당 시험별 기준만 사용하고 실험/해석/DNS/코드 합치 판정은 분리한다. |

공통 manifest의 필수 필드는 experiment_id, source_url, source_version, licence_status, raw_or_derived, raw_sha256, geometry, boundary_history, measured_inputs, independent_observables, calibration_membership, validity_envelope, uncertainty_and_coverage, covariance_assumptions, model_hash, solver_version, coupling_step, prediction_hash, tolerance_basis, tolerance_value_and_units, unblind_time, outcome, exclusions이다. 이는 위 표준과 반증 사례에 근거한 프로젝트 제안이지 표준 필수 필드의 인용이 아니다. 유효영역 밖은 OUT_OF_DOMAIN, 불확실성/라이선스/독립성 미확인은 NOT_READY, 판정 계약 미정은 NOT_PREREGISTERED로 구분한다. FAIL을 지우거나 실패 데이터를 평균화해 숨기지 않는다. 각 보존량/제약별로 합격 범위를 기록한다.

## 11. 조사 한계 및 결론

이번 조사에서는 실험 데이터의 접근 링크와 논문의 실제 반증 사례를 확보했지만, 저장소의 원시 XLSX/CSV를 내려받아 재현 실행하거나 모든 PDF/저널 원문 전문을 직접 확보하지는 못했다. 일부 원문 재열람은 403/429/cache miss, 일부 PDF 페이지 열람도 제한됐다. 공개 초록·기관 기록으로 확인한 결과는 전문 확인 결과와 동일시하지 않는다. 조사 대상 전체에 대한 공식적인 재현 실패 빈도, 모든 분야의 실측 허용오차, 재료별 범용 계수 범위, 최신 모든 상용 라이브러리의 컴포넌트별 오차 통계는 not found. 부정적 결과가 관찰되지 않은 문헌을 실패로 꾸미지 않았으며, 근접 엘보 및 접촉·탈기·건조·흡착의 조건부 한계를 실험과 모델/리뷰 근거로 구별했다.

반대 증거가 바꾸는 핵심은 **검증 성공률이 아니라 검증 명제의 좁고 명확한 적용 범위**다. 엔진이 기본 물리와 CAD를 공통으로 재사용하는 방향은 유지하되, 임의 기하/공정에서 별도 계수와 경계 정보를 요구하지 않는다는 주장에는 반증 자료가 충분하다. 모든 결과를 하나의 65/100 성숙도나 평균 정확도로 덮지 말고, 관측량·운전영역·의사결정 단위로 따로 판정한다.

| 이번 반대 증거가 우리 경우에 바꾸는 것 | 근거 URL |
|---|---|
| 단일 엘보 검증 후 근접/비평면 엘보를 별도 시험하고 독립 합산 가정을 반증한다. | https://digital.library.unt.edu/ark:/67531/metadc685433/ ; https://doi.org/10.1080/10789669.2005.10391130 |
| Tee/매니폴드의 가지 유량, 압력 기준, 부호 및 전체 동력 보존을 동시에 판정한다. | https://publikationen.bibliothek.kit.edu/270027010/3813353 ; https://doi.org/10.1016/j.ijrefrig.2021.01.026 |
| 건조는 열·수분·질량·수축을 동시에 시험하며 같은 곡선으로 계수를 피팅하고 검증하지 않는다. | https://doi.org/10.1016/j.buildenv.2025.112867 ; https://doi.org/10.1080/07373937.2022.2153135 |
| 진공은 펌프 속도와 탈기를 독립 계측하며 저신호의 큰 불확실성은 판정 보류로 둔다. | https://doi.org/10.3131/jvsj.44.598 ; https://doi.org/10.1116/6.0000657 |
| 접촉 열저항을 CAD 면 속성만으로 추정해 확정하지 않는다. 접촉조건과 온도차 불확실성을 포함한다. | https://bpb-us-w2.wpmucdn.com/research.seas.ucla.edu/dist/d/39/files/2019/08/Abelson-Experimental-Measurement.pdf |
| narrow-channel에서 soft saturation과 Kn 변화의 반증 시험을 실시하고 시뮬레이션 프로파일을 실험에서 제외한다. | https://doi.org/10.1116/1.5093620 ; https://doi.org/10.1039/D4CP00131A ; https://research.aalto.fi/en/organisations/catalysis/datasets/ |
| 블라인드 결과와 공개 후 수정 결과를 분리하고 V&V 20을 합격 규격으로 오용하지 않는다. | https://doi.org/10.1080/19401493.2015.1064480 ; https://doi.org/10.1115/VVS2020-8826 |
| 허용오차는 사용 목적에서 사전 정의하고 불확실성과 비교하며 보정 누출·비식별성을 기록한다. | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1088/0266-5611/30/11/114007 |
| FMI와 라이브러리의 실행/회귀 합격을 실험 합격과 분리하고 결합 에너지 오차 및 복원 capability를 검사한다. | https://doi.org/10.1007/s00366-016-0492-8 ; https://fmi-standard.org/docs/3.0.2/ ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Storage.Ice.Validation.ExperimentNIST.html |
