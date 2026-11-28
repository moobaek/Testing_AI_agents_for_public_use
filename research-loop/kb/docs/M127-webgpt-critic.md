---
id: M127-webgpt-critic
question_id: M127
domain: manufacturing-processes
source: webgpt-critic
title: 부품 제전의 전위 감쇠와 이온 균형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_IONIZE 행의 공정 모델·실측 연결 한계
---
# M127 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M127 비판 연구보고서 — 도장 전 이온화 제전: 언제 감쇠 모델이 거짓으로 합격하는가

조사일: 2026-11-29. 대상: 배터리·금속가공·코팅·조립·취급 라인용 이산시간 단위공정 라이브러리. 딥리서치 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M127/webgpt.md 를 GitHub에서 읽고, 기존 RC/포화 등가회로 설명의 반복보다 반증, 측정 편향, 전이 실패 및 검증 계약을 우선했다. 기존 파일의 blob SHA는 6c885d837cbaacef21f295db7771911cfafadab8이다.

## 0. 비판적 결론

**권고: 오프셋이 있는 감쇠식은 검증 대상으로 채택하되, 도장품의 전하 제거 모델로 자동 승격하지 않는다.** 특히 (i) 관측 전위와 자유전하의 분리, (ii) 이온화 종료 후 관측, (iii) 극성별 공급 한계 및 펄스 위상, (iv) 양면·차폐 및 지그의 전기적 경계, (v) 제품군 단위 held-out 실패 검증이 빠지면 최적화기의 합격 신호를 차단해야 한다.

이번 조사에서 새로 확인한 핵심 반례:

| 주장 | 반대 증거 | 증거 수준/출처 |
|---|---|---|
| 이온화기 ON에서 0 V이면 전하가 없다 | 외부장 유도·분극을 보상하는 전하가 부착되어 OFF 또는 영역 이탈 후 전위가 다시 나타날 수 있다 | Ohsawa(2025), Journal of Electrostatics 137, 104096, 이론 중심 리뷰. https://doi.org/10.1016/j.elstat.2025.104096 |
| 펄스 장치의 CPM 시간은 재현 가능한 단일 상수다 | 펄스 주기가 감쇠시간에 가까울 경우 주기 규모의 무작위 오차; 짧은 주기에서는 BPM과 CPM이 일치 | Crowley, Ignatenko, Levit(2004), Journal of Electrostatics 62, 219–230, 비교 실험. https://doi.org/10.1016/j.elstat.2004.05.009 |
| 주파수 증가 또는 더 빠른 제전은 항상 유리하다 | 압력이 낮은 AC 노즐에서는 주파수 증가 시 오히려 제전시간 증가. 다른 실험에서는 주파수를 낮추면 제거 전류는 늘지만 전압 변동도 커짐 | Yamaguchi 등(2020), Applied Plasma Science 28, 76–82, https://doi.org/10.34377/aps.28.2_76 ; Yoshimizu(2013), 이바라키대 학위논문 https://rose-ibadai.repo.nii.ac.jp/record/11676/files/12101A508.pdf |
| 송풍을 강화하면 모든 면에서 잔류량이 감소한다 | 이동 롤의 국소 구역에서 제거율이 100%를 넘는 역극성 대전, 먼 구역은 거의 변화 없음 | Wakatsuki·Sugimoto(2019 J-STAGE 권호 표기, 2018 온라인), Industrial Health 56, 485–491, Fig.11 https://doi.org/10.2486/indhealth.2018-0047 ; https://www.jniosh.johas.go.jp/en/indu_hel/doc/IH_56_6_485.pdf |
| 동일 재료군이면 하나의 전위 시정수로 충분하다 | 아크릴과 유리 에폭시 적층판에서 전위 분포의 모양과 감쇠 메커니즘이 달라짐 | Matsumoto 등(2014), IEEJ Transactions on Power and Energy 134, 203–209, 실험·수치비교 https://doi.org/10.1541/IEEJPES.134.203 |
| 양극성 DC 균형이 맞으면 절연체 앞면도 항상 정상 중화된다 | 반대 면 전하 때문에 초기에 과잉 중화가 계산되며, 반대 면에 이온이 도달할 수 있는지에 따라 최종 결과가 달라짐 | Ohsawa(2013), Journal of Electrostatics 71, 287–293, 수치해석이지 실험 재현 아님 https://doi.org/10.1016/j.elstat.2012.12.031 |

판정 구분: [확립] 보존식, 정의, 표준 시험 요건; [실측 반례] 해당 장비·배치에서 관측된 결과; [관행] 표준화 또는 장비 평가 목적의 측정; [조건부] 계산 연구, 제한적 실험, 이론 해석; [제안] 이 보고서의 모델·검증·구현 선택; not found = 이번 검색으로 확인하지 못함(부재를 증명하지 않음).

반대 증거를 선택적으로 수집한 보고서이므로 이온화기 일반 성능이나 실패율에 대한 메타분석으로 읽으면 안 된다. 독립 연구진의 동일 프로토콜 반복 실패율, 도장 전 제전의 사전등록된 귀무결과 시험, 정식 철회·재현 실패 보고는 **not found**. 아래는 대부분 조건에 따른 실패 모드와 구조적 비식별성에 관한 증거이다.

## 1. (a) 공정 경계: 전압이 낮아지는 것과 부품 상태가 바뀌는 것을 분리

### 1.1 경계 정의와 가정

[제안] 공정 상태를 입구의 실제 자유전하/표면전하 분포에서 시작하여, 이온화 노출, 이온화 영역 이탈, 도장 직전 대기·이송까지 추적한다. 전기적 상태를 바꾸는 처리와 단순히 계측 환경을 바꾸는 사건을 구별한다. 출력은 도장 직전의 부호 있는 국소 전위 및 자유전하(별도 계측 근거가 있을 때)이지 이온화기 표시창의 균형 값이 아니다. 도장 분사 중의 의도적 대전, 접지 안전, 용제·분진 방폭, 도막 및 오염 제거 성능은 별개. IEC 61340-4-7:2025의 범위는 이온화기 시험이며 인화성·폭발성 관련 사용을 제외한다. https://webstore.iec.ch/en/publication/68397 ; 공개 미리보기 https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025

가정: 비인화성 시험실에서 양극성 공기 이온화, 고립 도체 또는 절연체, 주변 접지/전기장 및 자세를 통제 가능. 도장 부스의 실제 재료, 규정, 작업 환경 정보는 not found. 전압의 허용 한계나 도장 품질과의 인과 계수는 설정하지 않는다. 이 보고서가 고전압 장비의 설치나 조작 안전 지침을 대신하지 않는다.

### 1.2 관측 오염: 새 기술 보고서의 경고

IEC TR 61340-1-1:2025의 §5.3–5.4는 전기적 관측의 오류 원인을 정리한다. 전계계의 전압 눈금은 교정 때와 다른 물체 크기·형상·거리에서 달라지고, 접지된 계측기를 가져가는 것 자체가 장 및 대상 정전용량을 바꾼다. AC 피드백 전압계도 소형 또는 절연 대상의 작은 용량에서는 상당한 오류 가능성이 있다. [확립된 계측 제한/기술 보고서] https://www.iteh.us/catalog/standards/iec/20304d1f-accb-4fda-8c6e-62a5b9c92801/iec-tr-61340-1-1-2025

[제안] 다음 항목을 같은 timebase와 workpiece ID로 기록한다. 기존 일반 조사와 달리 모든 입력 항목마다 모델 실패를 판정할 대조를 붙인다.

| 입력/관측 | 단위·방법 | 틀린 해석을 드러낼 대조 |
|---|---|---|
| 입구·출구 V_in,j, V_out,j | V, 교정된 비접촉 계측, 구역 j·자세·기준접지 고정 | 이온화장 내부 V_on과 외부 V_exit 별도 기록, 계측 거리와 장치 거리 구별 |
| 국소 E_j, 전하 Q | V/m, C; 전계 원시값 및 가능한 적합한 전하량 계측(분리 수집 측정) | E×d로 V 또는 V×임의 C로 Q를 강제 생성하지 않음; 교정용 쿠폰과 실제 부품 비교 |
| 거리 d_j 및 자세 | m, 방향/법선/지그 위치, 거리계와 CAD 좌표 | 같은 거리에서 앞/뒤/홈 및 접지 금속 차폐 유무 |
| 풍속 u_j 및 유량 Q_air | m/s, m³/s, 부품 위치 실측 및 유동방향; 압축가스 기준상태 기록 | 같은 총유량에서 국소 우회·차폐 및 위치 차이, 팬 OFF 자연감쇠 |
| 시간 t, 위상 φ | s, rad, 입출구 트리거 및 장치 위상 동기화 | 동일 노출시간에 위상만 교체, 전계 사라지기 전후 시계열 |
| 전력 P_el | W; 실제 유틸리티 계측 | 전력 동일하지만 방출/수집 불량, 전력 0과 전하 0을 동일시하지 않음 |
| 환경·재료 | RH %, 온도 K, 표면/벌크 재료 ID, 지그 접지·장치 정비 기록 | 자연감쇠, 접지 누설, 마찰·재대전 및 센서 드리프트를 분리 |

근거: IEC TR §5.3–5.4 https://www.iteh.us/catalog/standards/iec/20304d1f-accb-4fda-8c6e-62a5b9c92801/iec-tr-61340-1-1-2025 ; IEC 61340-4-7:2025 §4, 5.1 https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 ; Ohsawa(2025) https://doi.org/10.1016/j.elstat.2025.104096 ; 구체적 측정 순서와 스키마는 제안.

유틸리티 원장 E_el=ΣP_el,i Δt_i [J], W_air=ΣQ_air,i Δt_i [m³, 유량의 기준상태 명시]. 각각 실제 처리 부품 수 N으로 나눈 J/part, m³/part는 회계 단위이며 물리적으로 전하 C를 결정하지 않는다. 이온 공급률과 전력·압축공기 유틸리티를 연결하는 일반화된 독립 변환 계수는 not found. 효율 비교는 잔류량 요구를 만족한 부품만 분모로 쓸지, 모든 처리품을 분모로 쓸지 사전에 구별한다. 이 산식은 정의로부터의 유도이며, 유량·기하·이온 수집의 조건 의존성을 보여주는 실측은 https://doi.org/10.2486/indhealth.2018-0047 및 https://doi.org/10.34377/aps.28.2_76 .

## 2. (b) 표준·지배식의 숨은 가정과 반례

### 2.1 CPM 표준은 성능 시험이지 실제 제품의 정전하 인증서가 아니다

[관행/표준] IEC 61340-4-7:2025, ANSI/ESD STM3.1-2024. IEC §4, 5.1 공개 미리보기: 도전판 15.0±0.1 cm 정사각형, 회로 포함 20±2 pF, ±1000 V에서 같은 극성의 ±100 V 도달시간, 별도 고립 영점판에서 offset, 펄스의 peak offset, 동일 조건에서 측정. 일반 고립판과 voltage follower 판의 주변 물체 이격조건도 서로 다르다. 표준 시험의 설계 목적은 비교 가능한 장비 평가이고 실제 설치 목적에 맞춰 변경·별도 시험할 수 있다. https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 ; https://www.esda.org/store/standards/product/264/ansiesd-stm3-1-2024/

IEC §4.3은 이온화가 없을 때 5분 동안 시험전압 감소가 10% 이하여야 한다고 한다. OFF 누설을 지수감쇠라고 가정할 때 이 사양에 해당하는 최대 유효 k_leak는 -ln(0.9)/300=3.512×10⁻⁴ s⁻¹, 최소 시정수는 약 2847 s이다. [유도] 이는 시험판의 한계 사례일 뿐 모든 실제 부품의 자연 누설계수 또는 시험판의 실제 교정값이 아니다. 자연감쇠가 있는 유리 에폭시 등에서 이 한계를 적용하면 안 된다. 근거: 같은 IEC §4.3 및 Matsumoto 등(2014) https://doi.org/10.1541/IEEJPES.134.203 .

20±2 pF의 표준 허용차도 전압 예측 정확도나 전체 불확도가 아니다. 명목 20 pF 기준 ±1000 V 상태는 ±20 nC이고 허용차만 반영해도 전하 크기 18–22 nC이다(외부장 없음, 전압 정확하다고 가정한 계산). 다른 시험에서 동일한 20 pF라도 금속판의 수집 면적이 다르면 동일 이온 전류를 보장할 수 없다.

### 2.2 반증 1 — 영 전위와 영 자유전하가 동치가 아니다

[조건부/이론] A. Ohsawa(2025), *Charge neutralisation: A review—How can corona ionisers achieve zero coulomb and zero volt charge neutralisation?*, Journal of Electrostatics 137, 104096. CPM 판은 인가장에 의한 전위와 자유전하의 효과를 분리하지 못한다. 저자는 코로나 장치 자체의 외부장과 공간전하로 유도·분극이 발생하고, 그 전위를 상쇄하는 과정이 오히려 부품을 대전시킬 수 있다고 지적하며 OFF 후 판 전위 관측을 추가할 것을 제안했다. https://doi.org/10.1016/j.elstat.2025.104096 ; 공개 출판사 본문 미리보기 https://www.sciencedirect.com/science/article/pii/S0304388625000683

[제안/보존식 유도] 단일 고립 도체의 준정전계 등가 표현:

$$V_{\rm obs}(t)=q(t)/C(t)+V_{\rm ext}(t)+b_{\rm inst}(t),\qquad \dot q=I_{\rm ion}+I_{\rm leak}+I_{\rm gen}.$$

q [C] 자유전하, C [F] 해당 형상의 접지 기준 용량, V_ext [V] 인접 전극·공간전하에 의한 유도 전위, b_inst [V] 계측 바이어스, I [A]는 부호 있는 유입 전류. 고정 형상에 대해서만 단순 스칼라 등가 표현 사용. 외부장이 꺼지는 순간 전하 주입·누설이 무시될 정도로 짧다면 q는 연속이지만 V_ext가 바뀌므로 V_obs는 바뀔 수 있다. 이는 유도와 실제 재대전을 분리할 관측식이다.

수학 반례(실측 아님): C=20 pF, V_ext=+80 V, b_inst=0, q=-1.6 nC이면 V_on=0 V. 외부장 제거 후 q가 유지되면 V_off=-80 V이다. 단일 V 상태 모델이 V_on=0을 q=0으로 저장했다면 다음 공정 잔류량을 80 V 또는 1.6 nC만큼 잘못 예측한다. 같은 V_on으로부터 q와 V_ext를 각각 고유하게 복원할 수 없다는 비식별성의 예이다. 출발 근거: Ohsawa(2025) 위 논문; 수치는 본 보고서의 반례.

지그나 이온화기 전압이 바뀔 때 전위를 보존하는 대신 자유전하를 보존한다. 접지된 도체는 고립 도체와 경계조건이 달라 접지 전류가 필요하다. 절연체에 대해 위 단일 C를 그대로 쓰지 않고 아래 다구역 관측식을 사용한다.

### 2.3 반증 2 — 감쇠시간 한 값은 곡선도, 저전압 성능도 아니다

[조건부] 일반 조사의 Crowley 등(2004) 회로는 저항과 포화전류를 구별한다. CPM D는 전압 구간을 통합한 관측이라 구간별 기울기가 같다고 결론낼 수 없다. https://doi.org/10.1016/j.elstat.2003.11.006

[유도] 외부장과 누설이 일정한 선형 모델의 기준식:

$$V_{n+1}=B+(V_n-B)e^{-k\Delta t},\quad k=G/C,\quad D=\frac{1}{k}\ln\frac{|V_i-B|}{|V_f-B|}.$$

B [V] 평형 전위, G [S] 유효 전도, k [s⁻¹], Δt,D [s], V_i,V_f [V]. 목표 전압은 초기와 B 사이에 있을 때만 유한 시간 도달. B=0, 90% 전압 감소 구간에서 k=ln(10)/D. D는 ±1000→±100 V 시험의 시간으로 실제 잔류전하의 90% 제거와 항상 동치 아님.

같은 D=2 s, B=0인 가상 두 모델:

| 초기 +1000 V에서 | 지수 모델 k=ln(10)/2 | 구간 일정전류 모델 −450 V/s (0에서 멈춤) |
|---|---:|---:|
| t=1 s | +316.23 V | +550 V |
| t=2 s | +100 V | +100 V |
| t=2.1 s | +89.13 V | +55 V |

두 모델이 동일 CPM 종료점을 통과해도 중간과 저전압에서 다르다. 일정전류 가지는 이온 공급 포화의 극한에 대한 구성 반례이지 논문에서 측정한 곡선이 아니다. 기준식 출처 및 현상 근거 https://doi.org/10.1016/j.elstat.2003.11.006 . 따라서 동일 감쇠값으로 계수를 적합하고 다시 그 감쇠값에 대해 검증하면 모델 형태 검증이 아니다.

또한 B≠0일 때 초기 V=0에서조차 V(t)=B(1−exp(−kt))로 절대 전압이 증가할 수 있다. 목표가 0에 가까울수록 오프셋의 역할이 커지고, B가 임계 밖이면 노출시간 연장만으로는 성공하지 않는다. 예를 들어 B=+50 V, k=1 s⁻¹이면 영 전위 부품의 2 s 후 예측은 +43.2 V(가상 반례). 0으로 항상 수렴시키거나 음수 잔류전하를 금지하는 구현은 잘못이다.

포화 모델의 필요성: x=V−B, I_out=(x/R)/(1+|x|/(R I_sat)); q 보존에서 C dV/dt=−I_out. R [Ω], I_sat [A] 양의 공급 한계. 같은 극성 구간에서

$$D=RC\ln(|x_i|/|x_f|)+C(|x_i|-|x_f|)/I_{\rm sat}.$$

따라서 D 한 개로 R과 I_sat를 함께 식별할 수 없다. 독립 I–V 관측이나 여러 전압대에서의 감쇠 곡선이 필요하다. 두 파라미터의 공분산도 보존한다. 실제 저전압 쪽 I–V가 증가 또는 감소 방향에서 다르다면 이 포화식도 검증 대상으로 남겨야 한다. 근거 https://doi.org/10.1016/j.elstat.2003.11.006 .

### 2.4 반증 3 — 펄스의 위상, 시간 평균과 최초 통과

Crowley, Ignatenko, Levit(2004), *Biased-plate characterization of pulsed DC ionizers*, Journal of Electrostatics 62(2–3), 219–230. [실측 비교] CPM/BPM이 충분히 짧은 펄스 주기에는 동등한 결과를 냈으나 주기가 감쇠시간에 근접할 때 CPM 시간은 주기 크기의 오차를 보였다. 주변 사람·물체 이동의 영향도 2003 EOS/ESD Symposium 선행 보고에 나타난다. DOI https://doi.org/10.1016/j.elstat.2004.05.009 ; 출판사 초록 https://www.sciencedirect.com/science/article/pii/S0304388604001263 ; 선행 보고 https://www.researchgate.net/publication/261109353_Biased-plate_characterization_of_pulsed_DC_ionizers . 두 버전은 동일 연구계열이므로 독립 재현 2건으로 세지 않는다.

[조건부 계산] Ohsawa(2013), *2-D electrohydrodynamic simulations towards zero offset voltage with corona ionisers*, Journal of Electrostatics 71(2), 116–124. 균형 AC 및 펄스 DC에서도 번갈아 생기는 단극 공간전하 때문에 오프셋 변동이 남는다는 계산 결과. DC와 AC의 평균 전류가 같다고 동일 상태를 가정하면 안 된다. https://doi.org/10.1016/j.elstat.2012.12.021

[제안/유도] 최소 펄스 대응 모델은 위상에 따라 구간별 k_s, B_s를 두고 해석적 갱신을 순서대로 적용한다. t [s], T_p=1/f [s], f [Hz], φ(t)=2π(t−t_ref)/T_p mod 2π [rad]. 두 반주기 a,b 길이 h_a,h_b [s], A_s=exp(−k_s h_s)라면 한 주기의 업데이트:

$$V'=A_b A_a V+A_b(1-A_a)B_a+(1-A_b)B_b.$$

반대 순서와 같으려면 차이가 (1−A_a)(1−A_b)(B_b−B_a)=0인 특수 조건이어야 한다. k, B의 시간 평균만 가지고 출구 V를 예측하면, 운반 시각과 위상에 따라 실제 부호도 달라질 수 있다. 평균 B≈0은 peak B≈0을 보장하지 않는다. 간단한 수학 예로 B_a=+100 V, B_b=−100 V, k_a=k_b=1 s⁻¹, h_a=h_b=1 s일 때 정상주기 끝 전위는 −46.21 V, 반주기 끝 전위는 +46.21 V다. 평균은 0이지만 최대 절대값 46.21 V. 이는 실제 장치 수치가 아니라 위상 생략 오류의 구성 반례다.

기존 물류 틱의 크기를 공정 물리시간으로 사용하지 않는다. 해당 공장의 틱은 주어진 질문에서 지정되지 않았다. 제안: 입력이 바뀌는 경계에서 분할하고, 장비 위상을 저장·복원하며, T_p/D와 센서 대역폭을 기준으로 평균 모델 채택 여부를 검증한다. 보편적인 T_p/D 허용 경계값은 not found. 펄스 시험에는 다음을 구별한다.

$$D_{\rm first}=\inf\{t:\ |V(t)|\le V_{\rm lim}\},\quad D_{\rm stay}=\inf\{t:\ |V(s)|\le V_{\rm lim}\ \forall s\in[t,t+H]\}.$$

V_lim [V] 사전에 정한 관측 임계, H [s] 사전 지정 유지시간. 첫 통과 뒤 재상승은 첫 지표로는 숨겨진다. 표준 CPM first crossing과 공정 내부 유지 요구를 같은 것으로 표기하지 않는다. B_pp=max V−min V [V], B_pk=max|V| [V], B_mean=(1/H)∫Vdt [V]를 함께 저장한다. IEC 펄스 peak 요구 https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 ; 위 수식은 제안 및 수학적 유도.

### 2.5 반증 4 — 차폐는 단일 감쇠 배율이 아니다

Ohsawa(2013), *Computer simulations of insulator charge neutralisations with a corona ioniser – Influence of initial surface charge distribution*, Journal of Electrostatics 71(3), 287–293. 초기 분포와 이온화기 배치에 따라 과잉 중화가 나타나는 계산 결과. 반대 면으로 이온이 이동할 수 있으면 그 과잉 전하가 나중에 제거될 수도 있다. Ohsawa(2015), *Charge neutralisation from the side surface of an insulating plate*, Journal of Physics: Conference Series 646, 012019은 측면 중화와 초기 분포의 문제를 2D 수치해석으로 조사한다. [조건부, 실물 측정치 아님] https://doi.org/10.1016/j.elstat.2012.12.031 ; https://doi.org/10.1088/1742-6596/646/1/012019

[제안] 전하 분포를 가진 절연체 또는 분리 도체에 대해 작은 구역 모델:

$$\mathbf V_{\rm obs}=\mathbf P(\text{geometry, fixture})\mathbf q+\mathbf V_{\rm ext}+\mathbf b_{\rm inst},$$

$$\dot q_j=I_{+,j}-I_{-,j}-G_{g,j}V_j+\sum_{\ell\ne j}G_{j\ell}(V_\ell-V_j)+I_{{\rm gen},j}.$$

P [V/C]는 전위계수 행렬 또는 교정된 관측 연산자, q_j [C], G_g 및 G_jℓ [S], I_±,j [A]는 해당 구역에 실제로 포집되는 양/음 이온 전류의 양의 크기이다. 실제 절연체에서는 V_j와 내부 상태의 관계가 재료에 의존하며 P가 단순 행렬로 충분한지 검증해야 한다. G_jℓ=G_ℓj이면 내부 구역 간 교환항은 총전하에 대해 상쇄된다. 격리된 단일 도체는 표면별 독립 전위를 부여하지 않고 등전위 조건을 적용한다.

차폐 상태에서 개방 상태와 비교한 국소 전류비를 S_±,j=I_±,shielded/I_±,open으로 정의한다(분모가 유효한 양의 측정값일 때만, 무차원). 배율을 양/음에 동일하게 가정하지 않는다. 차폐물 자체가 전기장과 흐름을 바꾸므로 유동·전기장 결합 배율은 반드시 0~1이라고 단정할 수도 없다. 단일 광학 가시성 또는 1/d² 법칙으로 S를 정하는 보편 계수는 **not found**.

[수학적 반례] q_1=+10 nC, q_2=−10 nC인 두 구역의 총전하가 0이라도 Σ|q_j|=20 nC이고 전기장 및 표면의 잔류가 0이라는 결론은 나오지 않는다. Q_net=Σq_j [C], Q_abs=Σ|q_j| [C], V_max=max_j|V_j| [V]를 별도 출력한다. 실제 q_j 측정 근거가 없으면 Q_abs를 실측으로 표기하지 않는다. 근거: Ohsawa(2013, 2025) https://doi.org/10.1016/j.elstat.2012.12.031 ; https://doi.org/10.1016/j.elstat.2025.104096 .

## 3. (c) 계수의 적용 범위가 깨지는 실험

### 3.1 주파수–풍량 상호작용: 단조 최적화는 위험

S. Yamaguchi, K. Kubo, K. Uchimido, K. Takahashi, K. Takaki, H. Nagata(2020), *Influence of Applied Voltage and Frequency on Electrostatic Elimination Using AC Corona Ionizer*, Applied Plasma Science 28(2), 76–82. [실측] 니들-링 전극 AC 노즐/압축공기/금속 이온 수집판 연구. 해당 장치의 공기압 13.3 kPa 미만에서는 주파수가 커질수록 제전시간이 길어졌고, 0 V 균형 유지에 필요한 바이어스의 주파수 의존 방향이 250 Hz를 경계로 바뀌었다고 보고한다. 원인 해석은 전극 사이 공간전하와 공기수송. 이 두 수치를 모든 이온화기의 임계로 전용하지 않는다. https://doi.org/10.34377/aps.28.2_76 ; https://www.jstage.jst.go.jp/article/aps/28/2/28_76/_article/-char/en . J-STAGE 전문 PDF 요청은 Cache miss로 실패하여 개별 그림의 계수와 절대 측정불확도, 압력 측정 위치/기준(게이지/절대), 시험 반복별 값은 not found.

Kengo Yoshimizu(吉水 健剛, 2013), *The Method of Determining the Optimum Frequency of AC Corona Discharge Air Ionizer*, Ibaraki University, 박사학위논문. §2.3–2.5: 에미터-대상 거리 300 mm, 바람 0.3 m/s, 주파수 1–100 Hz, 양극 인가 +7 kV 고정, 음극 인가는 각 주파수마다 균형을 맞춰 조정. 낮은 주파수에서 제거 전류밀도가 커졌으나 전압 변동폭도 커졌고 5 Hz 이하에서 변동 증가가 두드러졌다. [실측, 특정 기기/제어] https://rose-ibadai.repo.nii.ac.jp/record/11676/files/12101A508.pdf .

반대 방향의 조건: A. Ohsawa(2007), *Efficient charge neutralization with an ac corona ionizer*, Journal of Electrostatics, 수치 유체모델 Fig.3–5에서는 기류와 주파수 증가에 따라 감쇠가 빨라지는 영역을 보여준다. https://www.sciencedirect.com/science/article/abs/pii/S0304388607000186 . 이는 실험 장치나 입자 생성 경계가 일치한 재현 연구가 아니다. Yamaguchi 및 Yoshimizu의 관측과 함께 보면, 주파수나 풍량에 대해 전역 단조 증가/감소의 k=f(u,freq)를 강제할 근거가 부족하다는 결론이다. 기기/위치/조정 여부에 따른 교차항을 가진 지역 보간만 후보로 둔다.

### 3.2 실제 롤: 제전 개선과 역극성 재대전이 동시에 발생

Yuki Wakatsuki, Toshiyuki Sugimoto, *Charge elimination method for a charged roll using a passive type ionizer with an air assist*, Industrial Health 56(6), 485–491 (J-STAGE 권호 2019, 2018 온라인/원 PDF 2018 표기). https://doi.org/10.2486/indhealth.2018-0047 ; https://www.jstage.jst.go.jp/article/indhealth/56/6/56_2018-0047/_article ; 정부기관 공개 전문 https://www.jniosh.johas.go.jp/en/indu_hel/doc/IH_56_6_485.pdf .

[실측] 부극성으로 주로 대전된 이동 롤의 비교. 온도 12–18°C, RH 25–45%, 주로 V_0≈−15 kV. Fig.9에서 상용 능동 장치의 제거율은 v=140 m/min에서 20% 미만, Fig.10에서 공기보조 수동형은 x=0 cm, v=150 m/min에서도 40% 이상. 두 장치의 거리 조건도 다르므로 동일 조건 우월성의 일반적 주장으로 쓰면 안 된다. Fig.11(d=10 mm, v=90 m/min)은 공기 없는 경우 x=14 cm 부근 제거가 거의 없고, 송풍 시 x≈4–5 cm에서 제거율이 100%를 조금 넘는 지점을 보여준다. 그림은 원 PDF의 p.489–490(0-based 4–5) 스크린샷으로 확인했다. 정확한 디지털 수치, 센서 정확도·반복별 오차막대는 not found.

원 논문 식(1):

$$P_{\rm signed}=100(V_0-V_{\rm end})/V_0\quad [\%].$$

V_0,V_end [V]는 같은 위치에서 비교한 시간 평균 전위. V_0=0에서는 정의되지 않는다. 100% 초과는 V_end의 부호가 바뀌었음을 뜻할 수 있으므로 개선 목표로 최대화하면 안 된다. 예: V_0=−100 V, V_end=+150 V이면 P_signed=250%인데 절대 잔류전위는 더 커졌다. 이 수치는 가상 반례이다. 제안 지표 r_abs=|V_end|/|V_0| (무차원, V_0≠0)와 부호 반전 여부, 초기 0 V의 E_end=|V_end| [V]를 병기한다.

동 논문의 식(2)–(3)과 p.490:

$$|I_e|\simeq|\sigma_0-\sigma_{\rm end}| W v,\qquad |I_e|\simeq a|V_0-V_{\rm end}|Wv.$$

σ [C/m²], W [m] 유효 중화 폭, v [m/s], I_e [A], a [C/(V·m²)]=[F/m²]. 논문의 경험 계수 a=2.1–2.4×10⁻⁹ As/(V m²)이며 W와 P가 30%까지 떨어지는 거리 W_30의 경험적 연결도 포함한다. 이 값은 특정 롤과 구역, 장치에서 얻은 전하밀도-전압-유효폭 계수이지 k [s⁻¹]나 일반 판의 정전용량이 아니다. 면적 기준 유효 전하량과 공급 전류를 결합하는 보조 근거로만 쓰고, 실제 다른 도장품에는 이식하지 않는다. 수동형은 대상 전기장이 방전 개시 조건보다 약하면 이온 생성이 중단되므로 상수 k로 0까지 수렴한다는 모델은 특히 부적합하다. 출처: 동일 PDF p.485–491, Figs.7–12 및 식(2)–(3).

### 3.3 재료 의존과 자연 감쇠의 혼입

Takao Matsumoto, Daisuke Kunishige, Yasuji Izawa, Kiyoto Nishijima(2014), *Experimental Investigation and Numerical Analysis of Surface Charge Decay on Acrylic and Glass Epoxy Multilayer Materials in Air*, IEEJ Transactions on Power and Energy 134(3), 203–209. 직경 16 cm, 두께 0.1 cm의 원판, 0.5 cm 간격 X/Y 표면전위 측정. 아크릴에서는 초기 종 모양의 공간분포가 크레이터 형태로 변한 반면 유리 에폭시에서는 분포가 전반적으로 내려갔다. 저자는 후자의 낮은 체적저항에 따른 내부 전도도 관여한다고 해석했다. [실측 + 조건부 기전 해석] https://doi.org/10.1541/IEEJPES.134.203 ; https://www.jstage.jst.go.jp/article/ieejpes/134/3/134_203/_article . PDF Cache miss로 그림별 실제 전압·시정수와 정확도 수치는 not found. 이 연구는 코로나로 대전한 절연체의 자연 감쇠 사례이지 도장 전 능동 제전기의 효율 실험은 아니다.

[제안] V_on 감소가 이온화의 인과 효과인지 알려면 같은 환경·시간·초기 분포의 OFF 시험이 필요하다. 선형 독립 경로가 실제로 성립한다는 가정 아래만 k_ion=k_on−k_off. 상호작용이나 외부장 변화가 있으면 감쇠 상수 차감 역시 잘못이다. 제전기의 I–V 실측과 부품 자체 누설을 독립 측정하고, 실제 표면에 대해서는 자연감쇠의 공간분포도 저장한다.

### 3.4 더 좋은 장치라는 결론이 배치에 따라 역전

기존 일반 보고서가 사용한 Bae(2023)의 UNIST 박사논문 Table 2-1/2-2를 이번에는 장치 우열 반전의 검정에만 재사용했다. https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf . 양극 초기의 D_+:

| d | 송풍 | 제안 플라즈마 D_+ [s] | 상용 코로나 D_+ [s] | 코로나 B [V] |
|---|---|---:|---:|---:|
| 10 cm | 없음 | 16 | 68.3 | +62 |
| 10 cm | 있음 | 2.2 | 0.9 | −23 |
| 20 cm | 있음 | 7.2 | 0.9 | −4 |

10 cm에서는 플라즈마의 시간 이점이 무풍에서 68.3/16≈4.27배였으나 송풍에서는 코로나가 2.2/0.9≈2.44배 빠르다. 20 cm 송풍에서는 코로나가 8배 빠르다(동일 표의 단순 비율, 통계 유의성 주장 아님). B도 부호를 바꾼다. 따라서 거리·풍량을 공통 단조함수로 두거나 장치별 단일 순위로 고정하는 정책이 틀릴 수 있다. 송풍 상태의 실제 국소 풍속, 표의 반복·오차 분포는 not found. 기존 조사와 동일 원자료로서 독립 재현에 해당하지 않는다. PDF 본문 표 텍스트는 확인했으나 screenshot Cache miss.

### 3.5 계수 및 유효 영역 요약 — 범위가 있다는 것과 전이 가능하다는 것은 다름

| 관측 또는 계수 | 공개 수치·조건 | 비판적 사용 제한 및 URL |
|---|---|---|
| CPM 누설 | 5 min, ≤10% 무이온 전압 감소; 유도 k_leak≤0.0003512 s⁻¹(지수 가정) | 시험판 요건만. 실제 부품 계수 아님. https://www.iteh.us/catalog/standards/iec/6a2f1ca7-c424-4e18-acc3-72b5f77dcfc7/iec-61340-4-7-2025 |
| AC 실험 조건 | 1–100 Hz, 0.3 m/s, 300 mm; 5 Hz 부근 전압변동 변화 | 다른 기기의 경계 아님. 균형 재조정 전후 구분. https://rose-ibadai.repo.nii.ac.jp/record/11676/files/12101A508.pdf |
| 노즐 AC | 13.3 kPa 미만 주파수-제전시간 역방향; 250 Hz 바이어스 방향 전환 | 해당 노즐 연구 한정, 압력 기준 및 수치 적합계수 not found. https://doi.org/10.34377/aps.28.2_76 |
| 이동 롤 a | 2.1–2.4×10⁻⁹ F/m², 특정 롤, 부극성 중심 | 유효폭을 포함한 경험 계수, 전압→전하 보편 변환 불가. https://www.jniosh.johas.go.jp/en/indu_hel/doc/IH_56_6_485.pdf |
| 대기압 글로우 장치 | 10 pF의 2×4 cm 판, 2 cm, 1 kHz, 4.3 mA 방전전류 조건의 D<2 s | 방전전류가 실제 판 수집전류라는 뜻 아님. 표준 20 pF/15 cm 판에 환산 금지. https://doi.org/10.1016/j.elstat.2004.06.005 |
| 임의 차폐 S_+,S_-와 재료별 P, 실제 부품 k 및 B | not found | 실제 지그·형상별 독립 측정 전 승인 금지. https://doi.org/10.1016/j.elstat.2012.12.031 ; https://doi.org/10.1016/j.elstat.2025.104096 |
| 장비별 펄스 평균화 허용 T_p/D와 실제 도장 기준 | not found | 위상별 반복 및 품질 요구에서 결정. https://doi.org/10.1016/j.elstat.2004.05.009 |

위 실험들은 물질·방출 구조·장치 전력·용량 및 노출 방식이 달라 서로의 계수 범위를 합쳐 모집단의 분포로 만들 수 없다. 새 제품, 새 재료, 새 지그, 계측 방식 변경은 외삽으로 표시한다.

## 4. (d) 공개 관측 자료 및 불확도 — 데이터가 있다고 검증이 된 것은 아니다

### 4.1 신규 CPM 곡선: 비표준 소형판의 글로우 장치

Atsushi Ohsawa(2005), *Precisely balanced ionizer using atmospheric pressure glow discharge in air*, Journal of Electrostatics 63(1), 45–57. DOI https://doi.org/10.1016/j.elstat.2004.06.005 ; 공개 재게시 전문 https://www.academia.edu/81531326/Precisely_balanced_ionizer_using_atmospheric_pressure_glow_discharge_in_air .

| 원문 위치 | 공개 관측·조건 | 검증에 쓰기 어려운 부분 |
|---|---|---|
| §3.1, Figs.6–7 (pp.50–51) | 바이어스판 전류 대 전압, 주파수/거리 변화; 예 8 mA 방전전류 | 각 점의 CSV 및 독립 반복 불확도 not found |
| §3.2, Fig.8–9 (p.52) | Kasuga Denki NK-7001의 2×4 cm, 10 pF 고립판과 비접촉 전압계. 무조정 측정 전위는 양의 안정값이며 10 V 미만 | 실제 교정증명서·전압 절대불확도 not found |
| §3.3, Fig.10 (p.53) | 4.3 mA, 1 kHz, 거리 2/3/4 cm 양극성 감쇠곡선. 2 cm의 양·음 1000→100 V 감쇠 모두 2 s 미만 | 개별 점·정확한 D·원 데이터 not found |
| §4.1, Figs.11–12 (pp.54–55) | 음의 DC 바이어스를 조정해 부동 전위를 약 0 V로 만든 별도 조건 | offset 조정 전후의 다른 조건을 동일 감쇠 계수로 섞지 않음 |

위 자료는 같은 논문의 공개 본문 텍스트 및 그림 설명에 근거한다. 이미지를 수치 디지타이즈한 것은 아니다. 10 pF가 IEC 명목 20 pF의 절반이라는 사실만으로 감쇠가 두 배 빨라졌다고 주장할 수 없다. 판 면적과 기하, 수집 전류가 다르기 때문이다. 이 차이는 표준 장비 자료 합치기의 대표적인 위험이다.

### 4.2 신규 CPM 시간 이력: 주파수 조정 전/후 공개 그림

Yoshimizu(2013) §2.3.3–2.4.3, 그림 2-6, 2-8~2-12(인쇄 p.27~29), 그림 2-15~2-19 및 2-21(전압 변동), 식 2-1~2-5. https://rose-ibadai.repo.nii.ac.jp/record/11676/files/12101A508.pdf .

실험판은 25×25 mm, 20 pF; ±1050 V에서 시작하고 ±1000→±500 V 구간의 평균 기울기를 이용해 전류를 계산한다. [원문의 정의를 절대값으로 명확화]

$$|I_{N,s}|=C_P\,|\Delta V_P/\Delta t_s|,\qquad J_N=(|I_{N,+}|+|I_{N,-}|)/(2S_P).$$

C_P [F], S_P=0.000625 m² (판 면적), I_N [A], J_N [A/m²], Δt_s [s]. 이는 구간 평균 추정치로 저전압 미세 변동을 직접 설명하지 않는다. 표준 15 cm 판과 면적이 다르며, 전류밀도에서 실제 차폐 부품의 포집전류를 추정하려면 유효면적의 검증이 필요하다.

| 그림 | 시험 조건 | 반례 |
|---|---|---|
| 2-8 | 1 Hz, 0.3 m/s, 300 mm | 조정 전후 4개 곡선이 겹친다고 본문 서술 |
| 2-9~2-12 | 5, 10, 50, 100 Hz | 조정 전에는 잔류전위가 음의 쪽, 조정 후에는 0 V 근방 |
| 2-15~2-19, 2-21 | 위 주파수군의 중화 후 전위 시계열 | 평균 영전위와 변동폭은 다른 관측량 |

각 주파수의 원시 전압 샘플, 정확한 오프셋 수치, 센서 교정 및 반복 불확도는 not found. PDF 텍스트와 그림 라벨을 확인했으나 screenshot Cache miss로 그림의 개별 수치를 읽어냈다고 주장하지 않는다. 이는 독립 수집 가치가 큰 원곡선 위치 목록이지 바로 적합 가능한 CSV가 아니다.

### 4.3 추가 실측의 분류

| 공개 자료 | 원시 결과 위치 | 사용할 수 없는 주장 |
|---|---|---|
| Crowley, Ignatenko, Levit(2004) | CPM/BPM 비교 논문의 결과 절, pp.219–230 https://doi.org/10.1016/j.elstat.2004.05.009 | 출판사 직접 열기 403, 공개 초록/결과 미리보기 수준; 개별 수치, 표·그림 번호 및 실제 교정값 not found |
| Wakatsuki, Sugimoto(2019) | Fig.7~12, p.489~490, 롤 전위 감소율·전류·속도·거리 https://www.jniosh.johas.go.jp/en/indu_hel/doc/IH_56_6_485.pdf | CPM 표준판의 decay/offset으로 간주 불가, 센서 정확도 not found |
| Bae(2023) | Table 2-1/2-2, 인쇄 p.11 https://scholarworks.unist.ac.kr/bitstream/201301/74233/2/200000694033.pdf | 기존 조사 원자료; 신규 독립 검증 아님. 정확한 시험별 유속·교정·반복 분산 not found |
| 실제 도장품 | 도장 직전 자유전하/전위, 차폐, 송풍, 시간 이력, 반복 불확도가 동시에 포함된 원자료 | not found. CPM과 실제 도장품의 paired 교정 데이터 역시 not found |

### 4.4 계측 불확도와 오판

[확립/유도] IEC TR 61340-1-1:2025의 §5.3–5.4에 따라 주위 장, 형상, 거리, 누설, 센서 응답을 별개 성분으로 취급. https://www.iteh.us/catalog/standards/iec/20304d1f-accb-4fda-8c6e-62a5b9c92801/iec-tr-61340-1-1-2025 . NIST TN1297 §5–6 표준 및 확대불확도: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

$$u_c^2(y)=\mathbf J\mathbf\Sigma_x\mathbf J^T,\qquad U=K u_c.$$

J는 입력에 대한 관측 민감도 벡터, Σ_x는 입력 공분산, K는 포함인자. 선형 불확도 전파가 충분히 정확한 경우만 사용. 감쇠 임계 가까이의 기울기 |dV/dt| [V/s]에서 전압의 표준불확도 u_V [V]가 전달하는 시간 성분은 근사 u_D≈u_V/|dV/dt| [s]. 기울기가 0에 가깝거나 펄스에 따라 임계 통과가 여러 번일 때 이 근사는 불안정하며 검열/위상 분포를 보존해야 한다. 임계값이나 B가 측정 범위를 벗어난 경우 임의 수치를 대입하지 않는다.

[제안] 펄스에서 발생하는 위상 분산은 CPM 표시 분해능보다 클 수 있으며 독립 반복으로 관측한다. 분해능·명목 정확도·설치 오차·교정 불확도·반복성은 서로 다른 항목. 예를 들어 명목 C 공차를 균등분포로 가정하면 u_C=2/√3 pF(가정 예시)이나 실제 제조·교정 정보 없이는 이를 정규화해 검증 불확도로 확정하지 않는다. 본 신규 자료에서 실제 추적 가능한 instrument uncertainty가 보고된 완전한 paired decay-offset 표는 not found. 따라서 수치 데이터는 현상 반증과 시험 설계에 사용하고 실제 장치 합격에는 사용하지 않는다.

## 5. (e) 반증 중심 held-out 검증 계약

### 5.1 시험 목적과 가설

[제안] M127-C-H1. 도장 전 제전 단계의 모델을 검증할 때 다음 두 가설을 반증 대상으로 사전등록한다. H_A: 장치의 평균 B와 k만으로 모든 위상 및 차폐 조건의 잔류전위를 허용오차 내 예측한다. H_B: ON 중 측정한 영전위가 이탈 후 낮은 자유전하 및 낮은 국소 전위를 보장한다. 실패할 경우 더 복잡한 모델을 동일 데이터에서 다시 적합할 수 있지만, 새로운 봉인 시험 없이는 검증 완료로 승격하지 않는다.

독립 검증 원칙의 현상 근거: Crowley 등(2004) CPM/BPM 위상 오차 https://doi.org/10.1016/j.elstat.2004.05.009 ; Ohsawa(2025) ON/OFF 유도 https://doi.org/10.1016/j.elstat.2025.104096 ; Yoshimizu(2013) 균형-전압변동 https://rose-ibadai.repo.nii.ac.jp/record/11676/files/12101A508.pdf . 시험 수치·분할·판정 기준은 문헌 지정값이 아닌 연구 설계 선택이다.

### 5.2 교정과 봉인 시험의 입력 이력

가상 시험설계 수치이며 안전이 확인된 장치에서만 실행. 실제 설비의 운전 가능 범위를 결과 공개 전에 확인하여 확정한다. 장치 하나를 고정하고 CPM과 별도 고립 도전 쿠폰, 앞뒤 접근이 가능한 절연 쿠폰을 사용한다.

| 항목 | 교정 | 봉인 검증 |
|---|---|---|
| 장치·환경 | 같은 장치/모드/온습도군, 계측기 ID 및 교정, 0 V 확인 | 독립 재배치·날짜, 교정 범위 안에서 실제 입력 기록 |
| 거리·풍속 | 예시 0.20 및 0.40 m, 0.3 및 0.6 m/s | d=0.30 m; 측정 u=0.45 m/s 목표, 실제 시간 이력 사용 |
| 형상 | 개방 및 지정 차폐 지그 A, B의 전류와 유도장 별도 교정 | 동일 형상군의 새 재배치·쿠폰; 처음 보는 지그 C는 외삽 실패 시험으로 별도 판정 |
| 극성 | ±1000 V 고립판, 0 V offset, OFF 대조 및 BPM I–V | +1000, −1000, 0 V 각각 반복; 실제 초기값 기록 |
| 펄스 | 두 위상에서 시간 이력 및 펄스별 I–V, T_p 실측 | 교정에 쓰지 않은 시작 위상 φ=π/2, 3π/2; 실제 phase timestamp 기록 |
| 시간 | 충분한 예열·고정 조건 및 OFF 자연 감쇠, 센서 응답 검정 | t=0–3.5 s ON; t=3.5 s 이온화 구역 이탈 또는 독립적인 장 제거 이벤트; 3.5–6.0 s 별도 측정 위치에서 이력 관측. 현장 적용은 이송시간과 재대전 이력 기록 |
| 반복 | 각 조건 교정 10회 예시 | 각 극성·위상·지그당 독립 10회 예시; 교정과 다른 쿠폰/재배치 단위, 순서 무작위화 |

t=0에서의 실제 V_obs와 q 추정치, 장치 on/off, d(t), u(t), phase(t), 지그 형상·접지, T/RH, 전력 및 센서 기하를 기록. 예측 관측은 V(t) [V], V_exit at 3.5 s와 t=6 s [V], B_mean/B_pk [V], D_first [s], 미도달 여부, 외부장 제거 직후 전압차 ΔV_off [V], 실제 전하 측정이 가능한 경우 Q [nC]와 국소 최대 전압 [V]. 로거 시간간격은 예시 min(0.05 s,T_p/20); 독립 대역폭 및 시계오차 검정으로 변경 가능하되 결과 공개 전에 고정. 전하량 측정을 위해 동일 쿠폰을 옮기는 과정의 영향을 OFF 대조로 별도 계측한다.

두 대조: (1) 이온화기 OFF에서 같은 자세·이송·풍량 및 시간, (2) 초기 영전위에서 ON 후 외부장 제거. 도장 전 실제 부품은 별도의 새 제품군 시험 M127-C-H2로 분리한다. 실제 현장 허용치 및 원 데이터가 없어 두 시험은 **미수행 / not found**.

### 5.3 수치 예측과 오차 단위

비교할 M0=OFF 누설, M1=고정 B,k, M2=포화, M3=구역 자유전하+유도관측+펄스 위상. 각각 독립 교정에 사용한 샘플과 파라미터 수를 공개하며 M3가 데이터가 적어 식별되지 않으면 unknown으로 유지한다.

모델 산술 예시(가상 교정, 실측 아님): 초기 V_i=+1000 V, 고정 k=1 s⁻¹, B=+10 V, t_on=3.5 s이면 M1은 V_exit=10+990e^(-3.5)≈39.90 V. OFF 누설이 0이면 6 s에도 39.90 V. 반면 같은 ON 전위에서 외부장 기여가 +80 V라고 독립적으로 확인되었다고 가정하면 전하 보존을 따르는 M3의 즉시 OFF 관측은 −40.10 V, 이후 누설 0 가정에서 유지. 이 사례의 판별 관측은 80 V의 차이이며, 위상이나 유도 계수의 실제 검증값으로 사용할 수 없다.

$$e_{jr}(t_i)=\hat V_{jr}(t_i)-V_{jr}^{obs}(t_i)\ [V],\quad RMSE_{jr}=\sqrt{N_{jr}^{-1}\sum_{i=1}^{N_{jr}}e_{jr}(t_i)^2}.$$

j는 구역 또는 장치 조건, r은 독립 반복, N_jr은 사전 지정하여 유효한 대응 시간 샘플 수. 동일 반복 안의 연속 시점을 독립 표본으로 세지 않는다. 결측, 검열, 반복 탈락 수 및 총 예정 수를 별도 표시한다.

$$E_{\rm end}=\max_j|\hat V_{j,\rm end}-V_{j,\rm end}^{obs}| \ [V],\quad E_{\rm off}=|\Delta\hat V_{\rm off}-\Delta V_{\rm off}^{obs}|\ [V],\quad E_{\rm peak}=|\hat B_{\rm pk}-B_{\rm pk}^{obs}|\ [V].$$

D_first 관측이 가능하면 E_D=|D_pred−D_obs| [s]. 미도달의 경우 검열 시점과 분류 일치 여부를 별도 기록하고 0 또는 시험 종료시각을 정확한 감쇠시간으로 치환하지 않는다. E_Q=|Q_pred−Q_obs| [nC]는 실제 독립 Q 측정이 있을 때만 계산한다. 초기 0 V에는 백분율 제거율을 쓰지 않는다. 각 구역·극성·위상별 결과, 최악 구역, false-safe 건수/사전 정의한 전체 유효 판단 수를 함께 공개한다.

### 5.4 허용오차 결정 및 실패 처리

[제안] 허용오차를 데이터 공개 전 공정 요구(제품군별 잔류전위 또는 자유전하 허용, 정전 흡착/품질과 관련한 검증된 기준), 처리시간의 결정 해상도, 계측능력으로부터 설정한다. 실제 공정 허용전압 및 이에 대응하는 품질 데이터가 not found이므로 제품 안전/품질 합격을 승인하지 않는다. 개발시험의 가상 모델 오차 예산 예시: Δ_end=20 V, Δ_off=20 V, Δ_peak=10 V, Δ_D=0.2 s, Δ_RMSE=30 V. 절대 수치와 반복수는 임의 연구설계이며 IEC 권장치가 아니다. 시험 담당자가 불확도 예산이 이 한계보다 크다면 출력 공개 전에 계측기를 개선하거나 검증 보류한다.

$$u_{\rm diff}^2=u_{\rm pred}^2+u_{\rm obs}^2-2\operatorname{cov}(\hat y,y^{obs}),\qquad U_{\rm diff}=K u_{\rm diff}.$$

가상 사전 판정 계약: 개별 스칼라 오차 |e|+U_diff≤Δ이면 해당 지표 합격, |e|−U_diff>Δ이면 실패, 나머지는 불확정. RMSE 및 최악값에는 별도의 불확도 평가가 필요하고 단순 개별 오차의 U를 그대로 대입하지 않는다. 이는 보수적 제안이지 표준이 요구하는 유일한 규칙은 아니다. NIST TN1297 근거 https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

모델 합격은 모든 사전 지정 조건의 주요 지표가 통과하고 측정계 불확정이 없으며 외삽 조건을 정상으로 허위 분류하지 않는 것을 요구한다. 가설을 반증하지 못한 것은 검증된 범위 내에서만 채택 후보라는 뜻이지 보편 증명은 아니다. 제품의 합격 한계와 모델 허용오차를 구별하여 판단 경계 근처에는 보류 상태를 둔다. 테스트가 공개된 뒤 임계값 조정, 실패한 극성 제외, 구역 평균으로 실패 숨김, 센서 샘플 수로 반복 수 부풀리기는 금지.

### 5.5 이미 공개된 값은 독립 블라인드라고 부르지 않는다

Yoshimizu의 Fig.2-8~2-12는 주파수별 구간 교정/다른 주파수 비교에 좋은 후보지만 공개된 그림이고 연구자가 확인한 조건이므로 새 사전등록 블라인드와 다르다. Ohsawa(2005)의 10 pF 판과 Yoshimizu(2013)의 20 pF 소형판을 단순 동일 장치처럼 교정/검증 데이터로 나누는 것도 무효다. 같은 장치 독립 입력 및 실제 시간 이력이 없으면 held-out 수치 결과는 **not found**로 남긴다. 출처 https://doi.org/10.1016/j.elstat.2004.06.005 ; https://rose-ibadai.repo.nii.ac.jp/record/11676/files/12101A508.pdf .

## 6. 구현 거부 조건 및 조사 한계

[제안] 모델 상태 이름을 static_neutralization으로 유지하되 observation_type=CPM_voltage / part_surface_voltage / field / measured_charge를 구별한다. q, V_obs, C/P, V_ext, b_inst, phase, time_s, region_ids, fixture_geometry, grounding, ionizer_mode, airflow_history, coefficient_id 및 calibration_domain을 보존한다. 모든 양을 알 수 없는 경우 null/unknown을 허용한다. 이온화 효과 없음, 미계측, 검증 실패를 동일한 0으로 취급하지 않는다. 계산 가능한 상태와 실측에 의해 검증된 상태는 별도 태그.

추천 기각 로직:

- 입력·재료·배치·계측형식·전압 범위가 독립 교정영역 밖 → out_of_domain, 예측 외삽 표시.
- 표준 CPM만 통과 → equipment_tested, part_validated=false.
- 평균 오프셋만 합격하고 피크 또는 이탈 후 전위에 실패 → pulse_or_induction_failure.
- 구역 평균은 합격하나 한 구역의 전하/전위 실패 → local_failure.
- 전력/공기 공급만 알며 이온 전류·감쇠 계수 미식별 → unknown, 완전 제전으로 치환 금지.
- 독립 검증 없는 파라미터 적합 → calibrated_only. 모델을 바꿔 재적합하면 새 봉인 결과 요구.

위는 프로젝트 구현 정책의 제안이다. 물리적 근거 https://doi.org/10.1016/j.elstat.2025.104096 ; https://doi.org/10.1016/j.elstat.2004.05.009 ; https://doi.org/10.1016/j.elstat.2012.12.031 ; 계측 근거 https://www.iteh.us/catalog/standards/iec/20304d1f-accb-4fda-8c6e-62a5b9c92801/iec-tr-61340-1-1-2025 .

조사 한계: 영어·일본어 및 한국 공개 학위논문·국제 표준 미리보기·출판사/공공기관 원문 검색을 사용했다. 일부 Elsevier 페이지는 직접 열기 403이며 검색 엔진에 노출된 출판사 초록/절 미리보기만 확인한 논문이 있다. Ohsawa(2005)는 공개 재게시 본문 텍스트 확인. UNIST 및 Ibaraki PDF 스크린샷은 Cache miss로 실패했으며 텍스트를 읽었다. Matsumoto 및 Yamaguchi의 J-STAGE PDF도 Cache miss로 실패하여 출판사 초록까지만 확인했다. Wakatsuki/Sugimoto 공개 PDF는 p.489–490 페이지 이미지와 원문 텍스트를 대조했다. IEC/ANSI 전체 유료 원문 확보는 not found. 신규 CPM·실물 모두 실제 시험별 불확도와 원시 시계열의 완전한 데이터 세트는 not found. 독립 재현 실험, 실제 도장품 검증, 산업별 품질/안전 합격전압은 not found. 특정 논문의 제한적 반례는 해당 장치의 실패 영역을 보여줄 뿐 모든 이온화기를 부정하지 않는다.

## 7. 최종 표 — 반대 증거 관점이 우리 사례에서 바꾸는 것

| 우리 사례에서 바꿀 결정 | 근거 URL |
|---|---|
| M1을 기본 후보로 두되 q와 관측 전위 분리, OFF/이탈 후 측정 의무화 | Ohsawa(2025) https://doi.org/10.1016/j.elstat.2025.104096 |
| 장치 펄스 위상을 저장하고 평균 모델은 위상별 독립 시험을 통과해야 채택 | Crowley 등(2004) https://doi.org/10.1016/j.elstat.2004.05.009 ; Ohsawa(2013) https://doi.org/10.1016/j.elstat.2012.12.021 |
| 주파수·풍량·거리 전역 단조식 금지, 장치별 지역 계수·조건 교차항 | Yamaguchi 등(2020) https://doi.org/10.34377/aps.28.2_76 ; Yoshimizu(2013) https://rose-ibadai.repo.nii.ac.jp/record/11676/files/12101A508.pdf |
| 송풍이 항상 개선이라는 가정 금지, 절대 잔류량·역극성·국소 실패 별도 평가 | Wakatsuki·Sugimoto https://doi.org/10.2486/indhealth.2018-0047 ; Fig.11 https://www.jniosh.johas.go.jp/en/indu_hel/doc/IH_56_6_485.pdf |
| 절연체 양면·차폐·자연감쇠를 분리, 도체 판 계수의 무조건 전이 금지 | Ohsawa(2013) https://doi.org/10.1016/j.elstat.2012.12.031 ; Matsumoto 등(2014) https://doi.org/10.1541/IEEJPES.134.203 |
| CPM 용량/면적 및 센서 교정 기하를 보존, 표준 판 시험과 제품 검증 분리 | IEC 61340-4-7 https://webstore.iec.ch/en/publication/68397 ; IEC TR 61340-1-1:2025 https://www.iteh.us/catalog/standards/iec/20304d1f-accb-4fda-8c6e-62a5b9c92801/iec-tr-61340-1-1-2025 ; Ohsawa(2005) https://doi.org/10.1016/j.elstat.2004.06.005 |
| 이미 공개된 표는 회귀시험, 별도의 봉인 위상·이탈·구역 실험만 독립 검증 | https://doi.org/10.1016/j.elstat.2004.05.009 ; https://doi.org/10.1016/j.elstat.2025.104096 ; 불확도 https://www.nist.gov/pml/nist-technical-note-1297 |
