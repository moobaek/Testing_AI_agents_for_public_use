---
id: X044-webgpt-critic
question_id: X044
domain: semiconductor-processes
source: webgpt-critic
title: 최종검사 합격품의 잠재 수명 불량
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #21 — 최종검사 합격률과 출하 이후 신뢰성을 분리해야 공정 선택의 장기 비용을 평가할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X044 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X044 비판적 연구보고서 — 전기검사 합격품의 잠재 신뢰성 모델은 언제 실패하는가

조사일: 2026-11-28. 범위: 반도체 후공정 조립 손상, 최종 전기검사, 출하 이후 열사이클 신뢰성. 방법: 일반 채팅에서 웹 검색 및 공개 원문·초록·기술보고서·데이터 카탈로그 확인. Deep Research 미사용.

## 0. 판정: PASS를 수명 보증으로 바꾸지 말고, 잠재 손상 지표도 수명 보증으로 바꾸지 말 것

기존 일반 조사 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X044/webgpt.md (master, GitHub 플러그인으로 읽음; blob 89ff0e152c6e8611fef09107ced57b49e6389b60)는 전기검사 관측과 물리 상태 분리, Weibull·경쟁위험·조건부 생존, NASA CBGA 고스트레스 보정/저스트레스 대조, 검열우도 등을 정리했다. 여기서는 그 일반 설명과 CBGA 계산을 반복하지 않고 **그 설계 자체가 틀릴 조건**을 검토한다.

| 비판할 가정 | 판정 및 신규 근거 |
|---|---|
| 합격품은 장기적으로 안전하다 | 반례: 전기적 연속성 무고장과 구조적 피로가 동시에 나타난다. 다만 구조 손상이 장래 전기적 고장을 일으킬 확률까지 측정한 것은 아니다. https://ntrs.nasa.gov/citations/20130010581 |
| ΔT가 크면 항상 열화가 빠르다 | 반례: 고순도 Al 와이어의 강도 열화가 작은 ΔT 및 낮은 최고온도 쪽에서 더 빠른 경우. https://doi.org/10.1109/TDMR.2010.2044796 ; https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?arnumber=6392232 |
| 고온 수명을 단일 AF로 곱하면 생존곡선 전체가 옮겨진다 | 반례 후보: WLCSP의 스트레스별 Weibull 형상이 크게 다름. 주기 수명 적합뿐 아니라 꼬리확률 검증 필요. https://doi.org/10.1016/j.microrel.2013.07.091 |
| 누적 등가사이클이 같으면 잔여수명도 같다 | 직접 반증: 같은 WLCSP에서 고→저 이력과 저→고 이력이 Miner형 예상과 반대 방향으로 벗어남. https://smtnet.com/library/files/upload/solder-joint-reliability.pdf |
| 조립·재작업 손상은 항상 누적되는 단조 스칼라다 | 반대 및 무효과 사례: NASA–DoD 공동시험에서 재작업품의 수명이 유사하거나 더 길어지는 유형; 원인 미해결·실험 비교 제한. https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf |
| 전기적 열화 임계값은 물리 고장의 보편적 대리량이다 | 반례: 5% VCE,sat 상승 종점이 실제 파손의 서로 다른 시점에 나타나고, 한 표본은 그 임계점 전에 고장. https://doi.org/10.1109/TPEL.2023.3339342 |
| 최초 고장 원인을 기록하면 각 고장기구의 독립 수명과 제거 효과를 식별할 수 있다 | 통계적 반증: 잠재 경쟁 고장시간의 결합분포를 최초 고장자료에서 일반적으로 식별할 수 없다. https://doi.org/10.1073/pnas.72.1.20 |

**권고:** TAKT에서 PASS와 내부 손상의 분리는 채택하되, 잠재 위험의 정량 수치에 대해서는 반대로 엄격하게 제한한다. 실제 패키지와 동일한 재료·구조·검사·임무조건에서 수명 연계계수 및 기구 일치가 확인되기 전에는 위험을 unknown/uncalibrated로 유지하고, 실측 근거 없는 수명·DPPM·공정 간 비교 순위는 발급하지 않는다. 모델 기각은 실패가 아니라 연구 라이브러리가 제공해야 하는 결과다. 이 권고의 실험 및 통계적 근거는 위 표와 아래 절 참조.

판정 표기: **[관측]** 특정 실험에서 보고된 결과(범용화하지 않음), **[확립]** 수학적 정의·통계적 관계·명시된 가정 아래의 결과, **[관행]** 시험법/통상 모델로 사용되나 유효성을 보증하지 않는 것, **[논쟁/미확정]** 가설·해석·재현 불충분, **[제안]** TAKT에 대한 설계, **not found** 이번 조사에서 확보하지 못함(존재하지 않는다는 뜻 아님).

가정 및 경계: 실제 TAKT 패키지의 다이·본드·부착재·몰딩재·형상·검사조건·현장 임무 열이력은 제공되지 않았다. 본문은 내부 Al/Cu/Au 와이어 접합과 전력 모듈 사례, 기판 실장 솔더 접합 사례를 분리한다. 기판 실장 WLCSP/CCGA의 외부 접합 열피로 데이터를 내부 다이 접합이나 몰딩 박리 수명계수로 이식하지 않는다. 수치 예시는 원자료 실험의 대조 또는 명시적 합성 계산이지 TAKT 제품의 실측 수명이 아니다.

## 1. 시드 자료 재확인: 무엇을 입증하지 못했는가

### 1.1 NASA CCGA — 검사의 반증과 과대해석의 반증

Rajeshuni Ramesham (2012), SPIE Photonics West, Reliability of High I/O High Density CCGA Interconnect Electronic Packages under Extreme Thermal Environments, NASA NTRS 20130010581. NASA 서지 https://ntrs.nasa.gov/citations/20130010581 ; 공개 저자 원고 https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf .

[관측] 80Pb/20Sn 컬럼, 폴리이미드 PWB의 데이지체인 CCGA1152와 CCGA1272, −185~125°C(ΔT=310 K), 약 5°C/min. 258회 및 596회 이후 광학 검사와 열사이클 중 연속 저항 모니터링을 수행했다. 596회까지 전기 간헐 고장이 보고되지 않았는데 CCGA1152 모서리에서 물리 손상이 뚜렷했고 CCGA1272에서는 관찰된 피로징후가 없었다. 원고 p.4(본문), Figs. 9–16. https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf

이 관측은 전기 관측만으로 구조 건전성을 완전히 알 수 없다는 반례이지만 다음 명제는 증명하지 않는다.

- 해당 크랙이 최초 출하 시점부터 존재했는지: not found.
- 596회 시점에 손상된 개체들의 정확한 이후 전기적 파손시간, 개체별 짝지은 기록: not found.
- CCGA1272의 관찰되지 않은 내부 미세손상 부재: not found.
- 해당 기구의 전기검사 민감도 및 특정 임무에 대한 절대수명: not found.

[제안] 이 자료로 통과시킬 회귀시험은 "전기적으로 정상인 동시에 손상이 존재할 수 있는 상태"라는 표현 능력뿐이다. 미래 고장 주기 또는 잠재 손상→수명 계수의 검증 표본이라고 판정하지 않는다. 596회 정상 개체는 관찰 종점에 대한 우측검열 후보이지 모두 동일 시점에 고장하거나 영구 정상으로 고정할 대상이 아니다. 검열 근거: https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm .

### 1.2 Shohji — 잘 맞는 식의 적용 범위를 벗어나면 물리 기구가 달라진다

Ikuo Shohji, Hideo Mori, Yasumitsu Orii (2004), Microelectronics Reliability 44(2), 269–274, Solder joint reliability evaluation of chip scale package using a modified Coffin–Manson equation. https://www.sciencedirect.com/science/article/pii/S0026271403004268 ; https://doi.org/10.1016/j.microrel.2003.08.015 .

[관측/접근 제한] 출판사 색인 초록에서 Sn–37 mass% Pb CSP 접합, 약 100°C까지 올라가는 전통적인 열사이클에서 조직 조대화 및 파단, 수정 Coffin–Manson 적합을 재확인했다. 일반 보고서는 동일 논문의 상온 최고온도/좁은 온도 범위에서 조대화 없이 파단하는 조건도 기록하고 있다. 이번에는 직접 URL 열기가 403이었고 초록 색인까지만 독립적으로 확인했으므로 해당 조건의 원표, 각 셀의 정확한 저온·dwell·개별 수명·신뢰구간은 not found. 기존 보고서의 수치 재인용으로 독립 검증을 가장하지 않는다.

[제안] 정상 적용 범위의 양호한 적합은 범위 바깥의 정당화가 아니다. 새 재료나 온도 범위가 입력되면 계수 외삽에 앞서 조직 및 파단경로를 확인할 것. NIST의 스트레스 셀 설계 지침 역시 사용조건에 없는 고장기구를 유발하는 응력을 피하라고 명시한다. https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm

## 2. 출하 시점의 관측과 잠재 손상: 식별 불가능성과 검사 자체의 영향

### 2.1 PASS만으로 결함률을 추정하는 역문제

[확립/본 보고서의 확률 유도] D=1을 사전에 정의한 물리 손상 기준 초과, P=1을 특정 전기검사 PASS라고 하자. π=P(D=1), a=P(P=1|D=0), b=P(P=1|D=1)이다. 모두 무차원 확률이고 동일한 모집단, 검사 레시피 및 시점을 전제로 한다.

$$Y=P(P=1)=(1-\pi)a+\pi b$$
$$P(D=1\mid P=1)=\frac{\pi b}{Y}.$$

초도 합격률 Y 하나에는 세 미지수가 있다. 합격률만 알고서는 π,b는 식별할 수 없다. 예시로 a=1, Y=0.99라는 가상의 동일 생산데이터에 대해 다음이 모두 가능하다.

| 합성 시나리오 | π | b | Y | PASS 중 잠재손상 비율 |
|---|---:|---:|---:|---:|
| 검사가 모든 손상 개체를 검출 | 0.01 | 0 | 0.99 | 0 |
| 손상 개체의 대부분을 놓침 | 0.10 | 0.90 | 0.99 | 9.09% |
| 물리 손상 상태가 매우 광범위하고 검사가 거의 구별 못 함 | 0.50 | 0.98 | 0.99 | 49.49% |

위 값은 반례를 만들기 위한 합성 수치이며 어떤 제품의 실측값도 아니다. D가 후속 고장에 미치는 효과 역시 별도 자료가 필요하다. 만약 검사 오류와 장기고장을 동일 잠재 공정변수에서 발생한다고 가정하면, 두 변수를 분리해서 실측하지 않는 이상 결함 발생률·검사 검출률·수명 감소량을 동시에 맞추는 방식의 학습은 여러 해를 가질 수 있다.

실험 근거: NASA CCGA 위 시드 및 NASA의 플라스틱 패키지 스크리닝/적격성 제한 지침, Alexander Teverovsky & Kusum Sahu (2003), NASA/TP-2003-212244, PEM-INST-001. 다양한 설계·재료·기술 때문에 정해진 시험이 모든 고장기구를 가속·검출하거나 군용 고신뢰성 품질을 보장할 수 없다는 범위 제한을 명시한다. https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/20040082092.pdf

[반대 결론의 조건] 이상적 비파괴 검사가 목표 물리 손상에 대해 b=0이고, 검사 자체가 손상을 유발하지 않으며, 출하 이후 추가 손상 발생이 없는 특정 기구의 범위에서는 출하 시 기존 손상 위험이 0일 수 있다. 그러나 이 조건을 실측 없이 일반 전기검사에 부여하면 안 된다. 해당 TAKT 검사 민감도: not found. 이상적 검사가 존재한다는 주장도 하지 않는다.

### 2.2 강한 스크리닝으로 인한 선택과 열화의 동시 변화

[제안/수학적 조건] 검사 전 상태 d, 실제 스크리닝 스트레스 s, 검사 후 물리 상태 d'를 구분한다. Q_s(d'|d)는 스크리닝으로 인한 상태 변화의 확률 커널, g_s(d',d)=P(PASS|d',d,s)는 관측/선별 확률이다.

$$p_s(d'\mid PASS)=\frac{\int g_s(d',d)Q_s(d'|d)p(d)\,dd}{\iint g_s(v,d)Q_s(v|d)p(d)\,dd\,dv}.$$

위 식은 확률밀도 및 합격조건으로부터 유도한 설계식이다. Q_s가 항등이고 손상 상태의 합격확률만 낮아지는 경우 선별 이득이 있을 수 있다. 반대로 Q_s가 실제 열화 상태를 변경하면 더 높은 검사 탈락률만으로 출하 신뢰성 개선을 보장할 수 없다. 임무기간 H의 실제 위험이 r_H(d')라면 출하 위험은 적분 F_s(H)=∫r_H(d')p_s(d'|PASS)dd'이다. 검사 정책 비교는 검사 전 동일 모집단에서 Y_s와 F_s를 함께 비교한다. 합격품 안에서만 분석하는 방식은 모집단의 구성비 변화를 놓칠 수 있다.

근거: NASA PEM-INST-001의 검출 한계 https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/20040082092.pdf ; NASA GSFC Lessons Learned 814, EEE Parts Screening은 특정 초기 결함을 제거하는 목적과 실제 우주 장비 고장 사례를 기술한다. https://llis.nasa.gov/lesson/814 . 스크리닝이 특정 결함에는 유효하다는 반대 증거도 있으므로 스크리닝 전체를 무용하다고 결론 내리지 않는다. 해당 문서의 사례는 오염 및 금속층 결함이며 TAKT 조립 열피로의 정량적 개선 효과가 아니다. TAKT 검사의 실제 Q_s, g_s와 잠재 피로 고장률을 연결한 무작위 대조자료: not found.

### 2.3 파괴 계측을 같은 출하 개체의 입력으로 잘못 사용하는 문제

Elaheh Arjmand, Pearl A. Agyakwa, C. Mark Johnson (2014), Microelectronics Reliability 54(9–10), 2006–2012, Reliability of thick Al wire: A study of the effects of wire bonding parameters on thermal cycling degradation rate using non-destructive methods. https://doi.org/10.1016/j.microrel.2014.07.119 ; https://www.sciencedirect.com/science/article/pii/S0026271414003217 ; 대학 저장소 https://nottingham-repository.worktribe.com/output/735894 .

[관측] 5가지 본딩 변수, 각각 5수준의 25 설계; −55~125°C 수동 열사이클. 초음파 발생기 신호와 X-ray 단층촬영으로 초기 접합상태와 열화율의 관련성을 조사했다. 초기 및 700회 촬영의 부착면적을 비교하며, 파괴 pull/shear로는 제거한 본드를 이후 관찰할 수 없다는 한계를 설명한다. 초록/본문 공개 일부 확인. 이 결과는 공정 신호에 잠재 손상 정보가 있을 수 있음을 지지하지만, 제품 수명 분포나 전기 PASS 후 실제 필드 고장으로 직결되는 회귀계수는 not found.

[제안] d의 독립 측정용 지표는 단층촬영의 접합 면적 A_b [mm²], 초기 기준면적 A_0 [mm²], 접합부 크랙 위치·크기, 본딩 파형, 별도 희생표본의 파괴 강도[N]로 한다. r_A=A_b/A_0를 무차원으로 정의할 때 어느 면적·촬영면·분할 알고리즘을 사용했는지 기록한다. r_A=0.9에서 고장확률 10% 같은 임의 매핑은 금지한다. 출하되는 package_id에는 동일 개체의 비파괴 관측을 연결하고, 파괴 시험값은 별도 witness_id/lot_id에 연결한다. 출하 이후의 검사·파손시간·분석 결과는 출하 시점 입력으로 쓰지 않는다. 공정→접합상태→후속 전기적 수명 연결에 대한 동일 개체 대조자료는 여전히 not found.

## 3. 가속식의 근본적 반례: 온도를 더 세게 걸었는데 열화가 느려진다

### 3.1 와이어 본드의 역전 관측

Pearl A. Agyakwa, Martin R. Corfield, Jian Feng Li, Wei-Sun Loh, Enzo Liotti, Simon C. Hogg, C. Mark Johnson (2010), IEEE Transactions on Device and Materials Reliability 10(2), 254–262, Unusual Observations in the Wear-Out of High-Purity Aluminum Wire Bonds Under Extended Range Passive Thermal Cycling. 원논문 DOI https://doi.org/10.1109/TDMR.2010.2044796 ; 저자·초록 색인 https://www.scilit.com/publications/58769bfc8406c5d771951326818858b6 ; 후속 IEEE 기구 모델 검토(해당 연구 및 조건을 구체적으로 설명) https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?arnumber=6392232 .

| 수동 열사이클 조건 | ΔT [K] | 최고온도 [°C] | 실험의 비교 대상 |
|---|---:|---:|---|
| −40~190°C | 230 | 190 | 초음파 웨지 본딩 고순도 Al |
| −60~170°C | 230 | 170 | 동일 재질 범주의 비교 |
| −35~145°C | 180 | 145 | ΔT 및 최고온도 비교 |
| −55~125°C | 180 | 125 | 비교적 낮은 최고온도 |

[관측] Al 순도 99.99%(4N) 및 99.999%(5N) 두 유형에서 최고온도가 낮고 ΔT가 작은 조건의 접합강도 열화율이 오히려 더 빠른 사례가 보고되었다. 후속 연구 검토도 높은 최고온도 및 더 큰 ΔT 조건에서 전단강도 열화가 느려지는 것을 설명한다. 출판사 원문 DOI 직접 열기는 접근 불가였고 위 초록 색인과 후속 논문의 공개 색인 텍스트로 결과 및 시험범위를 교차 확인했다. 전기적 파단까지의 정확한 cycle-to-failure, strength 대 cycle의 전체 수치표, 독립 재현 데이터 및 지수 CI: not found. 따라서 이는 **강도 열화율의 단조 가속 가정에 대한 반례**이며 해당 표본의 전기적 실제 수명 순위까지 입증하는 자료로 확대 해석하지 않는다.

[가속식의 숨은 가정] 전통적 단일 기구의 근사식

$$N_f=C(\Delta\varepsilon_p)^{-m},\quad m>0$$

에서 N_f는 지정 종점까지 사이클[cycle], Δε_p는 사이클당 소성 변형률 범위[무차원], C는 변형률 정의에 따른 상수[cycle], m은 무차원 지수다. Δε_p∝ΔT로 단순화하면 N_f∝(ΔT)^{-m}. 더 높은 Tmax의 열활성화가 항상 같은 방향으로 열화를 가속한다고 두면 Agyakwa의 강도 열화 역전을 표현할 수 없다. 실제 단조성이 열피로에 영향을 주는 내부 재료 상태의 변화까지 포함하는지 확인해야 한다. 모델 검토: https://ieeexplore.ieee.org/document/6392232 ; NIST의 물리 가속 정의 https://www.itl.nist.gov/div898/handbook/apr/section1/apr14.htm .

[제안] 본드 기구 상태에는 단순한 d∈[0,1] 하나를 넘어 적어도 crack/접합 면적 변화와 강도 또는 재료 상태 proxy를 별도로 유지할 수 있는 확장 자리를 둔다. 고온에서 다른 미세조직 변화가 동시에 발생하는지 실험으로 판정하기 전에는 회복 계수나 음의 피로율을 임의 도입하지 않는다. 낮은 ΔT에서 항상 수명이 증가하는 단조성 회귀시험을 공통 엔진 전체의 불변식으로 만들지 않는다. 그 단조성은 특정 기구와 좁은 운영창에서만 검증하는 가설이다. 회복과 열화의 개별 속도계수: not found.

### 3.2 보편 지수의 오용: 문헌 수치와 실측 여부를 분리

| 출처/대상 | 보고 계수·조건 | 비판적 사용 제한 |
|---|---|---|
| Agyakwa 등, 2010 IEEE TDMR, 4N/5N Al wedge bonds | ΔT=180 또는 230 K, Tmax=125~190°C; 단조적 강도 열화 예측과 역전 | 공통 양의 m으로 설명 못 하는 구간. 실제 파손주기 및 m not found. https://doi.org/10.1109/TDMR.2010.2044796 |
| Czerny & Khatibi (2016), Microelectronics Reliability 58, 65–72, heavy Al bond | 기계 전단 피로시험 수 Hz~10 kHz, 전력 사이클 및 FEA 대조. lift-off 기구에 대해 일치 보고 | 기계 대리시험과 실제 power cycling의 일치가 특정 기구에 관한 것. 모든 본드·heel crack·몰딩에 대한 계수로 이전 불가. 상세 실측 수명 및 모수 CI not found. https://doi.org/10.1016/j.microrel.2015.11.028 ; https://www.sciencedirect.com/science/article/pii/S0026271415302420 |
| NASA STEREO IMPACT PFR 6001 관련 Al wire bond 분석 | 보고서는 문헌 m=3.5~4.2 및 ΔT_s=170 K, ΔT_u=36 K, 100회 −70~100°C 무고장을 사용해 22,900~67,800 등가주기 추산 | 보고서의 수명 보장이 아님. 가속계수 문헌값, 100회 무고장 관측과 등가 노출 계산. 장기 실측, 지수의 개별 재료별 측정구간 및 CI not found. https://stereo-ssc.nascom.nasa.gov/instruments/documentation/impact/dwc/Problems/IMPACT_PFR_6001_HVPS_5.pdf |
| Vasudevan & Fan (2008), IEEE ECTC 139–144, SAC PCB 접합 | 17쌍 온도시험의 적합 지수 b=1.9, 주파수 지수 크기 0.33, Ea/k=1414 K (기존 보고서 재사용은 아래 부정 대조에 한정) | 패키지 내부 Al 와이어의 계수로 사용해서는 안 됨. 출판 수식의 주파수 방향·정의 및 단위 원문 확인 필요. https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_13%20ECTC_3.pdf |
| Vishay Semiconductors, Reliability 자료 Table 3 | Al wire bond 3.5, intermetallic bond fracture 4.0, Au heel crack 5.1, chip-out 7.1 | 제조사 기술자료에 기구별로 제시된 지수이며 동일 재료·형상·온도 셀의 독립 실측치가 아님. 원시험별 온도조건·CI not found. https://www.vishay.com/docs/80098/80098.pdf |

위 표의 서로 다른 지수를 하나의 균일분포 m∼Uniform(1.9,7.1) 같은 방식으로 합치지 않는다. 그것은 실측 불확실성 범위가 아니며 온도범위 지수와 소성변형률 지수도 구분해야 한다. 이번 조사에서 TAKT 패키지 내부 실제 조립 손상별로 독립 측정된 C,m, 온도 최대/최소·ramp·dwell 허용범위 및 공분산: not found.

[주의] 전력 사이클의 ΔT_j는 접합부/칩 접합온도의 범위이고 수동 챔버 시험 ΔT와 다른 입력이다. gEOL 논문은 전류의 on/off로 응력을 생성하고 VCE,sat를 모니터링한다. https://doi.org/10.1109/TPEL.2023.3339342 . IPC-9701B(2022)는 기판 실장 솔더에 대해 시편 온도, 공칭 온도, dwell을 별도로 정의하고 크리프 및 응력완화의 시간 의존성을 명시한다. https://www.ipc.org/TOC/IPC-9701B_TOC.pdf . 공통 모델에서 동일한 이름 temperature_cycle만으로 이들을 합치지 않는다.

## 4. 등가사이클 / Miner 선형 누적법 실패: 새로운 정량 반증

### 4.1 실험과 원표

P. Borgesen, S. Hamasha, M. Obaidat, V. Raghavan, X. Dai, M. Meilunas, M. Anselm (2013), Microelectronics Reliability 53(9–11), 1587–1591, Solder joint reliability under realistic service conditions. 원논문 https://doi.org/10.1016/j.microrel.2013.07.091 ; 공개 원문 https://smtnet.com/library/files/upload/solder-joint-reliability.pdf , §2, §3.2, Table 1, Figs. 5–8.

[관측] 0.2 mm pitch WLCSP, Sn3.5Ag1.0Cu wt% 접합, 2층 1.55 mm PCB, 가열/냉각 10°C/min, 양끝 10 min dwell, 시험군당 21–45 assemblies. 고정 온도 범위에서 얻은 특성수명과 사전 노출 후 다른 열사이클에서 얻은 잔여 특성수명을 비교한다. N63은 Weibull 특성수명[cycle], β는 Weibull 형상[무차원]. 아래 값은 원문 Table 1과 본문 §3.2에서 확인했다.

| 열사이클 범위 | ΔT [K] | 최초부터 해당 범위만 적용한 N63 [cycle] | β (보고값) |
|---|---:|---:|---:|
| H: 0~100°C | 100 | 101 | 13.9 |
| M: 0~75°C | 75 | 159 | 5.4 |
| L: 25~75°C | 50 | 449 | 4.0 |

[관행] 선형 Miner 누적:

$$D_M=\sum_i\frac{n_i}{N_i}.$$

n_i는 조건 i에서 경험한 주기 수[cycle], N_i는 동일 기준(여기서는 각 조건의 특성수명)의 수명[cycle], D_M은 무차원. 특성수명으로 비교한 단순 모델에서는 D_M=1에 해당하는 잔여 특성수명을 예상한다. 이는 개별 표본이 모두 D=1에서 반드시 파단한다는 통계적 가정과는 구별해야 한다.

| 전처리 → 최종 시험 | Miner 잔여 예상 [cycle] | 원논문 관측 N63 [cycle] | 차이와 방향 |
|---|---:|---:|---|
| H 37회 → L | (1−37/101)×449=284.5 (저자 본문 반올림 예측 282) | 188 (본문 약 187) | 본 계산 대비 −34%; 예측이 지나치게 낙관적 |
| L 220회 → H | (1−220/449)×101=51.5 | 66 | +28%; 예측이 보수적 |
| L 220회 → M | (1−220/449)×159=81.1 | 144 | +78%; 예측이 보수적 |

출처 동일 원문의 Table 1 및 §3.2. 계산은 본 보고서 산술, 상대 차이=(관측−예상)/예상. 첫 행의 187/188 및 282/284.5 차이는 본문과 원표의 표시 및 본 계산의 분모 선택을 구분한 것이다. 각 전처리 후 실제 특성수명으로 계산한 D_M은 각각 약 0.785, 1.143, 1.396. 이 결과는 **손상 누적을 단일 등가 연령으로만 표현하는 고정형 모델이 양방향에서 오차를 낸다**는 직접 근거다. 미세조직·재결정 및 변형 특성 변화에 관한 저자들의 해석은 위 논문 §4를 참조. 전처리 후 생존 모집단 구성, 표본별 원시 고장시간과 전처리 시점 탈락 기록, 각 셀 N63의 신뢰구간은 not found. 따라서 이 대조는 모델 구조의 반례이지 엄밀한 개체별 유의성 검정이 아니다. 출하 전에 일어난 본딩 자체의 손상과 이 실험의 사전 열사이클 손상은 동일 현상이 아니다.

### 4.2 정반대 방향의 오류를 한 보정 상수로 고칠 수 없다

[논쟁/제안] D_M에 일괄 보정률 k만 곱하는 방식은 세 사례의 오차 방향이 다르므로 적절한 일반 해법이 아니다. 대신 아래 조건을 갖춘 후보를 실험할 수 있다.

$$z_{r+1}=G(z_r,\Delta T_r,T_{\max,r},t_{d,r},ramp_r),$$
$$A_{r+1}=A_r+\phi(z_r,\Delta T_r,T_{\max,r},t_{d,r},ramp_r)\frac{\Delta n_r}{AF_r}.$$

z는 실험으로 정의하는 재료상태 벡터(예: 관찰한 조직 상태/계면 면적 또는 proxy), 단위는 구성요소별 명시. A는 참조 조건 등가 cycle, Δn은 실제 완료 cycle 수, AF는 무차원, φ는 무차원 이력 보정이다. φ=1, G가 수명에 영향을 주지 않으면 기존 선형 누적의 특수한 경우다. 이 식은 물리적으로 검증된 모델이 아니라 반례를 시험할 수 있는 인터페이스 제안이다. 식의 계수와 G,φ의 독립 측정 근거: not found. 계수를 해당 표 3행에 맞추고 다시 그 표를 검증 결과로 제출해서는 안 된다.

[반대 조건] 한 고정 진폭, 동일한 미세조직과 고장기구의 범위에서 기존 단순식이 유용한 근사일 수 있다. 실제 합격 조건은 동일한 조립 재료에서 고→저, 저→고, 일정 조건을 독립적으로 봉인해 재현하는 것이다. 단순 모델이 복잡 모델보다 낮은 스트레스 생존 및 조건 변경 예측에서 나쁘지 않다면 단순 모델을 유지한다. 근거: Borgesen 등 원문 https://smtnet.com/library/files/upload/solder-joint-reliability.pdf .

## 5. 실제 NASA–DoD 재작업 무효과·역전 사례와 비교 재현 실패

### 5.1 단일 '공정 손상 점수는 항상 증가한다'의 반대 증거

NASA Technology Evaluation for Environmental Risk Mitigation (TEERM) / DoD (2011), NASA-DoD Lead-Free Electronics Project, DRAFT Joint Test Report, July 2011. 공개 원본 https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf . 문서 자체가 초안·중간 시험 보고이며 규격이 아님을 명시한다.

[관측] §5.4.2, Table 18–19의 −55~125°C 조건 3600회 시점에 아직 시험 진행 중이었다. 다음은 제조 및 재작업 test vehicle에서 보고된 부품 종류별 실패 개수/모집단으로, 같은 재료의 무작위 처리효과를 직접 비교하는 표가 아니다.

| 부품 | Manufactured 실패/전체 | 실패 비율 | Reworked 실패/전체 | 실패 비율 |
|---|---:|---:|---:|---:|
| PBGA-225 | 156/279 | 56.0% | 27/66 | 40.9% |
| CSP-100 | 175/281 | 62.3% | 31/67 | 46.3% |
| PDIP-20 | 160/220 | 72.7% | 41/60 | 68.3% |
| QFN-20 | 70/134 | 52.2% | not found (해당 표) | — |
| CLCC-20 | 232/311 | 74.6% | not found (해당 표) | — |

분모는 test vehicle 위 해당 component 모집단이며 볼/패드 수가 아니다. 실패 비율은 관찰 시점까지 실패 수/보고된 모집단. 조기 제거·다중 접합체의 의존성·실제 조합별 위험집단 등으로 인해 이 표에서 독립 이항표본을 전제로 처리효과를 검정하지 않는다. NASA 원본 §5.4.2, Tables 18–19.

[관측/무효과] §5.4.2.4–7에서 보고서는 PBGA 재작업품과 동일 재작업 보드의 비재작업품의 수명이 유사했고, CSP 재작업품은 일반적으로 더 나은 수명을 보였으며, PDIP 재작업 유무의 차이는 통계적으로 유의하지 않았다고 기록했다. PDIP-20 고장 비율에 대해서는 JCAA/JGPP 조사에서 4743회 후 8%였던 것과 달리 이번 시험에서 3600회 후 72.7%로 높아 놀라웠고 근본 원인을 추가 조사할 필요가 있다고 보고했다. 독립적으로 같은 물리적 조건을 정확히 재현한 실험인지, 해당 차이가 발생한 확정 원인과 후속 수정 판본, 표본별 파손시간 원장: not found. 이 자료는 **연구 간 재현·이전 실패의 경고**이지 엄밀한 동일 실험 재현 실패로 단정할 수 없다. 출처 동일 보고서 p.96–107.

[제안] 재작업은 상태를 무조건 악화시키는 이벤트가 아니라 특정 기구의 상태 전이 Q_rework로 표현한다. 개선, 악화, 무변화 후보를 열어두고 제거·재실장·추가 열노출 및 재료 변경을 함께 기록한다. 개선에 대한 인과적 추정치를 확보하지 못했으므로 '재작업은 수명을 늘린다'도 금지한다.

### 5.2 온화한 조건의 합금 순위가 높은 스트레스 순위와 다른 문제

Thomas A. Woodrow (2006), Boeing Phantom Works, IPC Printed Circuits Expo/APEX/Designers Summit, JCAA/JG-PP No-Lead Solder Project: −20°C to +80°C Thermal Cycle Test. https://www.electronics.org/system/files/technical_resource/E16%26S20-01.pdf .

[관측] −20~80°C, 5700회 누적 시점에 분석 가능한 실패가 주로 CLCC와 TSOP에서 확보되었다. Fig. 6은 CLCC-20 제조품의 Weibull 적합, 아래는 그림 텍스트로 확인한 수치(반올림). 실패 및 미고장 표본수를 병기한다.

| 솔더/부품 마감 | η [cycle] | β | 실패 / 미고장 |
|---|---:|---:|---:|
| SnAgCu / SnAgCu | 2360 | 5.70 | 25 / 0 |
| SnAgCu / SnPb | 1721 | 6.53 | 25 / 0 |
| SnAgCuBi / SnAgCuBi | 3814 | 8.53 | 23 / 2 |
| SnAgCuBi / SnPb | 1950 | 8.23 | 25 / 0 |
| SnPb / SnPb | 1671 | 8.50 | 50 / 0 |

원문의 합금은 Sn3.9Ag0.6Cu 및 Sn3.4Ag1.0Cu3.3Bi 등을 포함. 출처 Table 3, Fig. 6. 실제 혼합 마감의 CLCC에서 Pb 오염 약 17%를 ICP 분석으로 보고했으며 Bi 합금의 수명 하락에 대해 저융점 상 생성 가능성을 제시했다. 이는 저자 가설이지 모든 혼합 합금의 고장 원인이 확정된 것이 아니다. 이 저온범위 시험에서는 Pb-free 계열 일부가 SnPb보다 좋은 반면, 위 NASA–DoD 2011년 초안의 −55~125°C 시험에서 전체적으로 SnPb가 두 Pb-free 후보보다 우세하다는 중간 결론이 제시됐다(합금·보드·구조·조립 차이가 있는 별개 연구). https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf .

[한계] 두 시험은 재료 조성, 마감, 기판, 표본, 시험 프로토콜이 완전히 일치하지 않으므로 온도 효과만으로 합금 순위 역전을 인과적으로 추정하거나 두 시험 사이 AF를 산출하지 않는다. 동일 모집단의 대조군에서 확인한 순위역전은 not found. 단일 고스트레스 순위를 실사용 재료 추천 순위로 전환하기 위해서는 최소한 이 교란 변수를 통제해야 한다.

## 6. 고장 정의 자체가 가속인자를 왜곡한다: 원자료가 있는 반례

### 6.1 gEOL 연구 및 원자료

Yichi Zhang, Yi Zhang, Huai Wang (2024), IEEE Transactions on Power Electronics 39(3), 2927–2931, gEOL: A Gradient-based End-of-Life Criterion for Power Semiconductor Modules. https://doi.org/10.1109/TPEL.2023.3339342 ; 공개 저자 원고 https://vbn.aau.dk/files/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf .

[관행] 전력 모듈의 가속 power cycling 시험에서 초기 VCE,sat 대비 5% 상승을 EOL 기준으로 사용하는 관행을 저자들이 검토했다. 이 문헌의 지표 정의:

$$u(n)=\frac{V_{CE,sat}(n)-V_{CE,sat}(0)}{V_{CE,sat}(0)},\quad n_{5\%}=\inf\{n:u(n)\ge0.05\}.$$

VCE,sat는 포화전압[V], n은 cycle, u는 무차원. 실제 파손까지 n_F, 이용률 U=n_E/n_F (무차원, %이면 100을 곱함), margin=n_F−n_E [cycle]. 시험 종점과 물리 파손을 나눈다. VCE,sat는 전류, 칩 및 패키지 저항과 함께 변할 수 있으므로 측정조건을 명시해야 한다. 저자들은 온도 영향을 보정하고 smoothing spline을 사용했다. https://vbn.aau.dk/files/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf , §II–III.

[관측] Table I–II의 8개 IGBT 시험 표본은 top-side 접촉 열화(본드 lift-off 및 금속층 재구성)를 다룬다. 아래는 논문의 실제 파손 주기와 5% EOL 상대 시점, 제안 g=6 임계점 상대 시점. 연구에서 g는 초기의 비교적 일정한 열화 기울기 대비 이후 가파른 기울기의 비이다.

| 조건 | ΔT_j [K], Tjmax [°C], ton=toff [s] | n_F [cycle] | 5% EOL/n_F [%] | g=6 EOL/n_F [%] |
|---|---|---:|---:|---:|
| 1-1 | 100,150,1.5 | 51341 | 68.83 | 98.35 |
| 1-2 | 100,150,1.5 | 49542 | 76.93 | 97.38 |
| 2-1 | 50,150,1.5 | 764566 | 도달 전 실제 파손 | 99.58 |
| 2-2 | 50,150,1.5 | 785041 | 99.59 | 97.83 |
| 3-1 | 100,125,1.5 | 86793 | 81.62 | 96.72 |
| 3-2 | 100,125,1.5 | 70866 | 82.28 | 95.90 |
| 4-1 | 100,150,20 | 23890 | 94.27 | 97.23 |
| 4-2 | 100,150,20 | 20419 | 96.67 | 96.97 |

출처 위 원문 Table I, II. 5% 기준의 이용률은 도달한 7개에서 약 68.83–99.59%이며 1개는 기준 전에 실제 파손. g=6은 8개에서 95.90–99.58%였다. 이는 저자들의 데이터 내 검증 결과이지 새로운 패키지에 대해 독립적으로 확정된 기울기 모델은 아니다. g=6이 물리적 고장 직전의 임계라는 이유로 현장에 그대로 적용하면 충분한 사전 경보 시간이 없을 수도 있다. 논문은 칩 열화 및 다른 장치에 대한 추가 검증 필요성을 인정한다. 실제 TAKT의 기능 종점, 검사 검출 한계, 온라인 g 임계값 및 경보시간 보장: not found.

[추가 실패모드] 원문 Fig. 2 등의 정규화 가로축은 사후의 실제 고장 주기로 나눈 값이다. 실제 출하/실시간 관측에는 미래 n_F가 없다. g 기반 모델에서 미래 데이터를 포함하는 전체 수명 spline으로 기울기를 계산했다면 온라인 재현에는 별도의 causal filter(관측 시점까지만 데이터 이용)가 필요하다. 이 연구의 결과를 출하 시점 실시간 예측 성능으로 인용하는 것은 부적절하다. 독립 온라인 prospective 검증: not found. 근거 동일 원문 §II, IV–V.

### 6.2 공개 데이터의 존재와 사용 한계

Zhang, Zhang & Wang (2023), IEEE DataPort, POWER CYCLING TEST DATASET (GEOL: A GRADIENT-BASED END-OF-LIFE CRITERION FOR POWER SEMICONDUCTOR MODULES), DOI https://doi.org/10.21227/ksrt-zq09 ; 대학 공개 저장소 https://vbn.aau.dk/en/datasets/power-cycling-test-dataset-geol-a-gradient-based-end-of-life-crit/ .

[관측] 대학 카탈로그에 8개 표본·4 시험조건, Excel의 cycle 및 보정 포화전압 두 열, 125°C 또는 150°C로 온도 보정한 값, ZIP 21.5 MB 및 CC BY 라이선스가 명시되어 있다. 이전 일반 보고서에 없는 새 데이터 후보. 실제 ZIP 다운로드 및 전체 행 검증은 이번 조사에서 수행하지 않았다. 아래 §7.2는 공개 논문 Table I의 실제 파손주기만 사용한다. 원시 온도·전류 로그, 조립 공정 입력, 최초 완성 IC 기능 PASS 판정, 동일 개체 파괴계측, 대량 표본 기반 생존구간은 카탈로그 수준에서 확보되지 않았다: not found. 해당 자료는 전력 모듈의 종점 비교 및 소표본 검증 회귀자료로 쓰고 일반 와이어 본드 몰딩 IC 전체 수명 보정으로 이식하지 않는다.

## 7. 실제 수치 holdout: 평균수명만 검증하면 놓치는 오류

### 7.1 WLCSP 고→저 단일 AF의 새로운 사후적 검증

[확립] 단일 물리 가속(AFT)을 가정하면 N_L=AF·N_H (확률분포의 척도 변화), S_L(n)=S_H(n/AF), β_L=β_H. Weibull이면

$$S_H(n)=\exp[-(n/\eta_H)^{\beta_H}],\quad \widehat S_L(n)=\exp[-(n/(AF\eta_H))^{\beta_H}],$$
$$B_{10}=\eta[-\ln(0.9)]^{1/\beta}.$$

S는 지정 고장기준까지 생존확률, η [cycle], β 무차원, B10은 모집단 누적 10%가 고장하는 주기 [cycle]. 동일한 물리 가속 하에서는 모든 수명 분위수의 배율이 같다. 출처: NIST Engineering Statistics Handbook §8.1.4 https://www.itl.nist.gov/div898/handbook/apr/section1/apr14.htm .

H: Borgesen 등 2013 0~100°C에서 η_H=101, β_H=13.9를 고정. 단순 가속 후보 AF=(ΔT_H/ΔT_L)^m에서 m=1.9는 기존 일반 조사에서 언급한 솔더 피로 문헌 후보를 **외부 고정 스트레스 테스트 값**으로 가져온다. 이 후보는 WLCSP에 맞게 보정되지 않은 단순 온도범위식이며, Tmax·dwell 등을 생략한다. 원문: https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_13%20ECTC_3.pdf . 비교 대상과 보정치는 Borgesen 원표 https://smtnet.com/library/files/upload/solder-joint-reliability.pdf .

| 평가 대상(보정에서 제외) | 실제 η, β | 예측 η, β | η 상대오차 | 실제 B10 | 예측 B10 |
|---|---|---|---:|---:|---:|
| M: 0~75°C | 159,5.4 | 174.46,13.9 | +9.73% | 104.81 | 148.39 |
| L: 25~75°C | 449,4.0 | 376.95,13.9 | −16.05% | 255.81 | 320.60 |

상대오차=(예측−실측 자료의 적합치)/적합치. 아래는 Weibull 식을 직접 계산한 생존 비교. 관측란은 개체별 경험적 KM이 아니라 원문 보고 η,β로부터 복원한 적합곡선이다.

| 조건·시점 | 예측 S | 관측 적합 S | 오차 방향 |
|---|---:|---:|---|
| M, 100 cycles | 0.99956 | 0.92151 | 낙관 |
| M, 150 cycles | 0.88475 | 0.48189 | 낙관 |
| M, 200 cycles | 0.00126 | 0.03170 | 보수 |
| L, 200 cycles | 0.99985 | 0.96140 | 낙관 |
| L, 300 cycles | 0.95901 | 0.81931 | 낙관 |
| L, 350 cycles | 0.70000 | 0.69127 | 유사 |
| L, 400 cycles | 0.10205 | 0.53266 | 보수 |

[핵심 반례] L에서 특성수명을 16% 과소예측하지만 B10을 약 25% 과대예측한다. 즉 '보수적 평균수명'이 '보수적 조기 고장위험'을 의미하지 않는다. η만 맞추는 방식의 검증은 이 위험을 놓친다. 두 조건의 쌍별 유효 m_eff=ln(η_L/η_H)/ln(ΔT_H/ΔT_L)는 M에서 약 1.577, L에서 약 2.152이다. Tmax까지 달라지므로 이는 오직 해당 쌍의 단순 범위식 유효값이며 독립 재료상수가 아니다. β의 차이도 단일 척도변환이 전체 분포를 재현하지 못할 가능성을 뚜렷하게 드러낸다. 출처 위 Borgesen Table 1·Fig. 5; 모든 계산은 본 보고서의 사후 산술.

[판정] 이 고정 후보는 초기 위험 및 후기 위험의 방향까지 잘못 예측하므로 **TAKT의 정량 수명 기본식으로 채택 보류/거절**. 이는 원문에서 이미 공개된 표를 사후 계산한 것이므로 블라인드 holdout은 아니다. 정확한 실패·검열시간과 셀별 신뢰구간·군집 자료가 없어 동시 생존밴드를 계산하거나 엄밀한 통계적 가설 기각을 주장할 수 없다: not found. 이 자료는 단일 평균/η만 보는 검증을 거부하는 회귀시험으로 사용한다. 개별 재료 및 기구에 맞게 다른 m,q,B를 독립 보정하면 성능이 향상될 가능성은 열어 둔다.

### 7.2 IGBT 독립 표본 대조와 소표본 과신의 반증

gEOL Table I의 조건 1 두 고장시간(51341, 49542)만 보정에 사용한다. H와 L의 Tmax 및 on/off 시간은 같고 ΔT_j만 명시적으로 100→50 K로 바뀐 조건 2를 낮은 응력 holdout 후보로 선택한다. 다만 ΔT_j를 바꾸는 전류와 실제 변형, 기구의 완전한 일치까지 보장되지 않는다. 출처 https://vbn.aau.dk/files/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf .

H 표본평균 50,441.5 cycles, L 표본평균 774,803.5 cycles. 관측 평균비 약 15.36, 이 쌍에 단순 범위식으로 역산한 m_eff≈3.94. **이 m_eff를 낮은 스트레스 표본으로 맞춘 뒤 같은 L을 검증이라고 부르면 데이터 누출**이다. 두 표본씩의 평균비는 재료별 독립 계수 추정이 아니다.

고정한 부정 대조 m=1.9 (SAC 기판 접합의 후보를 IGBT에 잘못 이식하는 경우), AF=2^1.9≈3.732. 예측 평균 약 188,254 cycles로 L 표본 평균보다 약 75.7% 작다. 해당 지수의 분야 차이 자체가 거절 근거이며 이 값으로 Al 본드 피로를 보정하라고 권고하는 것이 아니다. 같은 ΔT_j=100 K에서도 H 조건 1과 긴 dwell 조건 4(20 s on/off)의 관측 평균은 각각 50,441.5와 22,154.5 cycles로 달라 단순 ΔT 식에 없는 시간 프로파일의 영향이 의심된다. 조건 3(Tmax=125°C) 평균 78,829.5 cycles 역시 Tmax 무시 가설의 약점을 드러낸다. 단, 전류 및 다른 스트레스의 교란과 표본 2개씩이라는 한계를 보존한다.

[통계적 반대] 낮은 스트레스 조건에서 둘 다 300,000 cycles까지 생존했다. 독립이고 같은 모집단이라는 가정에서 해당 시점의 생존확률 S에 대한 단측 95% 이항 하한은 0.05^(1/2)=0.2236이다. 무고장 두 개가 S=1이라는 의미는 아니다. AFT가 맞고 AF가 외부에서 고정되었다면 H와 L/AF의 네 관측값은 교환 가능해야 한다. 두 L/AF가 모두 두 H보다 큰 분리 사건의 단측 순열확률은 1/choose(4,2)=1/6≈0.167. 양측이면 2/6≈0.333(동점 없음, 독립 표본 가정). 따라서 점예측의 큰 오차에도 이 분포 자유 소표본 검정은 5% 유의수준에서 기각하지 못한다. 이 값은 데이터에서 사전 등록한 실제 시험이 아니라 수학적 예시로 계산한 것. 기각 실패는 모델 채택 근거가 아니다.

선택적 보조 계산: 사전에 지수분포(β=1)까지 가정했다면 H의 총수명 X_H, L 두 표본의 최소수명 Y_min을 두고 P(Y_min/AF≥rX_H)=(1+2r)^−2이다(독립 지수표본 2+2, H 합은 Gamma(shape=2), L 최소는 rate 2의 지수, 라플라스 변환으로 유도). 95% 상한 r=(sqrt(20)−1)/2≈1.736; X_H=100883. 고정 AF=3.732일 때 L 최소수명 예측 상한 약 654,000 cycles, 관측 최소 764566. 이 특별한 지수 가설에서라면 상한을 넘는다. 그러나 β=1의 물리 근거는 이 소표본에서 not found, 사후 후보이므로 가속법의 공식 기각 증거로 삼지 않는다. **분포 가정에 따라 같은 자료의 검정 결과가 바뀔 수 있음**을 보여 주는 의도적 예시다.

기구 일치 및 독립 생존구간을 평가할 표본이 부족하므로 gEOL 자료는 실제 개별 failure-time 원표가 있는 유용한 공개 회귀자료로 등록하되 TAKT 제품의 절대 위험모형 승인자료로는 사용하지 않는다.

### 7.3 운영 채택을 위한 진짜 holdout 및 기각 규칙

[제안] NIST는 가속시험에서 실제 사용 조건에 없는 기구 유발을 피하고 여러 셀을 배치하며, 물리 가속 시 수명분포 형상이 일정할 것을 가정한다고 기술한다. https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr14.htm . 우리에게 필요한 판정 계약은 아래와 같다.

1. 동일 재료와 구조의 조립품으로 control 및 통제된 손상군을 구성하고 로트를 여러 개 사용한다. 최초 전기 PASS와 비파괴 지표를 기록한다. 파괴분석용 witness는 별도 표본으로 지정한다.
2. high H에서 초기 PASS 모집단의 수명분포 및 손상 공변량을 보정한다. AF의 m,q,B 등은 별도 독립 다중 셀 또는 일치하는 물성 측정으로 고정한다. 하나의 H로 절편과 모든 지수를 식별하지 못한다. lower L1,L2는 모형 선택과 보정에 사용하지 않는다. 각 셀에서 실제 시편 Tmax,Tmin,ramp,dwell, 전류/습도 등 노출 이력을 계측한다.
3. 정해진 전기적 기능 고장/간헐 고장/구조 고장의 정의를 따로 기록한다. 단면·SEM·본드 전단/인장·크랙 위치 등 기구 확인 결과를 스트레스별 비교. 시료와 기구에 대한 원인을 알 수 없으면 unknown cause. 다른 기구가 지배적이거나 사용조건에 없는 기구가 생기면 해당 가속법을 즉시 reject. 근거: NIST 및 Agyakwa, Borgesen 위 자료.
4. 사전에 시간/주기 n_grid, 허용 생존오차 ε(n), 관심 B10/B50, 유의수준, 정보성 검열 처리, 로트 수준 예측구간, 결측 판정을 정한다. B10이 관측 범위 밖이면 외삽임을 표시. 단순 판정 예로 관측 생존 신뢰밴드 [L_obs(n),U_obs(n)]와 보정 불확실성을 포함한 예측구간 [L_pred(n),U_pred(n)]가 허용오차 ε를 고려해도 겹치지 않는 사전 지정 핵심 시점이 있다면 이 가속 후보를 reject. 동시에 다중 비교를 통제한다. 매우 넓은 밴드로 모형 오류를 구분할 수 없으면 inconclusive이지 pass가 아니다. 이 기준은 보수적인 TAKT 제안이며 범용 표준의 수치 기준이 아니다.
5. 표본 수는 희망 정확도에 의해 계획한다. 예를 들어 고정 시점에 독립 표본 n개에서 고장 0이면 단측 95% 하한 0.05^(1/n)이다. 목표 생존 하한 R_*를 입증하려면 n≥ln(0.05)/ln(R_*)를 만족해야 한다(정수 올림). R_*=0.99의 합성 계획 예는 299개, 0.999는 2995개. 이 계산은 iid·고정 시점·완전 추적 조건에서만 유효하다. 로트/보드 군집이면 유효 독립 표본 수가 적어질 수 있어 설계에서 고려한다. NIST의 생존/시험 설계 근거: https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm . 제품별 ε 및 필요한 표본수는 not found.

## 8. 검열·계측 오용과 경쟁위험 비식별성

### 8.1 관측 종점이 잘못되면 올바른 검열우도도 답을 틀린다

[관행/반례] IPC-SM-785 (1992) pp.16–17, 미국 NHTSA 공개 사본 https://static.nhtsa.gov/odi/inv/2008/INRD-PE08066-37047.pdf 은 기판 솔더 열피로에서 물리 파단부터 전기 검출까지 수백 사이클 지연될 수 있다고 설명한다. 근처 온도/주파수 영역에서 다른 손상 기구가 작동한다는 역사적 주의사항도 포함된다. 오래된 솔더 규격의 주의사항을 최신 SAC, 내부 와이어의 보편 수치로 이전하지 않는다. IPC-9701B (2022) 공개 발췌 https://www.ipc.org/TOC/IPC-9701B_TOC.pdf 는 시편 온도 및 크리프의 시간 의존성을 명시한다. 종점 혼동의 최신 전력 모듈 실험 반례는 gEOL §6이다.

[관측] NASA Hodson 등 2023 NASA/TM-20230014536 Appendix C는 시험 로깅에서 케이블/커넥터 교체·소프트웨어 설정 변경에 따른 전류 수준 변화와 기록 공백을 조사했다. 보고서에는 PCB2-SN9의 18 V/3.3 V 선에서 525–1025 사이클 사이 로깅 문제 등이 기술되며, 실제로 2000회 이상 노출됐다는 설명과 함께 시험 의도·실제 열사이클·로그 오류를 구분한다. https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf . 이 자료는 일반 보고서에 이미 인용된 연구지만 여기서는 계측 오류/잘못된 종점 추정의 반례로 사용한다.

[제안] 물리 실패시간 T_struct, 최초 정의된 전기 간헐고장 T_elec, 시험기 검출시간 T_detect를 서로 다른 변수로 보존한다. 관측 창, 온도, 샘플링 주기, 임계 저항/전압, 로깅 중단 및 고장분석 근거가 없으면 T_detect=T_struct로 놓지 않는다. 모든 단위는 하나의 명시한 clock(실제 cycle 또는 시간). 실제 고장시간과 검출 지연의 결합분포: not found.

고장시간 T, 마지막 유효 관측/종료시점 C, 사건 지시자 δ. 정확한 고장시간 및 독립 우측검열 아래 관측은 t=min(T,C), δ=I(T≤C). 생존함수 S(t), 밀도 f(t)는 해당 종점에 관한 것. 개별 우도 L_i=f(t_i)^{δ_i}S(t_i)^{1−δ_i}. 구간검열이면 S(l)−S(r) (l=마지막 정상, r=최초 확인 고장, 같은 시간단위). 시험 중단이 의심 신호와 관련된다면 C와 T 독립 가정은 실패할 수 있다. 근거: https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm .

합성 민감도 예시: 100개 최초 PASS 중 임무 H까지 알려진 고장 5개, 확인 정상 75개, H 전 추적 끊긴 20개라면 검열의 독립성·실제 고장 추적 없이 단순한 최악/최선 bounds는 5/100≤F(H)≤25/100. 이는 계산 예시이지 실측 DPPM이 아니다. 모두 생존으로 간주한 5%와 모두 고장으로 간주한 25%는 경계이지 추정치가 아니다. 정보성 검열에 대한 모델의 정당화, IPCW 적용 시 필요한 추적확률·양의 지지 조건을 조사해야 한다. 실제 현장 정보성 검열 기구와 탈락률은 not found.

### 8.2 경쟁위험: 관측되는 원인별 위험과 독립 잠재시간의 혼동

Anastasios Tsiatis (1975), Proceedings of the National Academy of Sciences 72(1), 20–22, A Nonidentifiability Aspect of the Problem of Competing Risks. https://doi.org/10.1073/pnas.72.1.20 ; https://pubmed.ncbi.nlm.nih.gov/1054494/ ; 공개 논문 색인 https://pmc.ncbi.nlm.nih.gov/articles/PMC432231/ . 초록에서 정리 2의 요지를 확인했다(직접 PMC 열기는 CAPTCHA). 이 통계적 정리는 전자 패키지에도 동일 수학 구조를 가정할 경우 적용된다.

[확립] 기구 k의 관측 원인별 hazard는

$$h_k(t)=\lim_{\Delta t\to0}\frac{P(t<T\le t+\Delta t,J=k\mid T>t,PASS,I_s)}{\Delta t}.$$
$$S(t)=\exp[-\sum_k\int_0^t h_k(u)du],\quad CIF_k(t)=\int_0^t S(u)h_k(u)du.$$

T는 최초 전체 기능 고장시간, J는 그 고장 원인, I_s는 출하 시점에 사용 가능한 정보. h_k 단위 시간^-1(시간을 cycle로 측정하면 cycle^-1), S 및 CIF는 무차원, CIF 분모는 최초 PASS 위험집단. 원인별 위험을 정의하여 전체 위험을 합하는 관계는 잠재 고장시간의 독립성을 요구하지 않는다. 그러나 '다른 기구를 완전히 제거한 경우에도 같은 h_k가 유지된다'거나 관측된 h_k로부터 각 독립 잠재시간 T_k의 수명분포를 식별할 수 있다는 결론은 별도 가정 없이는 성립하지 않는다. Tsiatis의 반증은 관측 최초 사건과 원인에서 잠재 결합분포를 식별하지 못하는 점이다. 근거 https://doi.org/10.1073/pnas.72.1.20 .

예를 들어 die attach 열저항 증가가 wire bond의 실제 국부 온도를 높이고 다음 손상에 영향을 준다는 **가설**이 있을 때, 다이 접합 기구만 제거한 반사실에서 와이어 위험도 달라질 수 있다. 이 상호작용을 정량화한 TAKT 자료: not found. 원인 코드별 독립 Weibull을 곱해 전체 수명과 개입 효과를 동시에 보증하는 구조는 거부한다. 기구별 스트레스만 변화시키는 실험 또는 물리적으로 독립인 설계가 뒷받침되면 해당 운영창에서 독립 잠재시간 모형을 허용할 수 있다.

[제안] AMS의 '어느 레버를 고치면 수명이 얼마 늘어나는가'는 경쟁위험 예측과 별개 인과 추정이다. 원인별 CIF 순위를 레버 효과의 순위로 해석하지 않는다. 공통 로트의 상태를 조건으로 넣고 민감도 분석을 제공하되, 실제 개입효과는 별도 무작위/짝지은 실험 없이는 unvalidated로 표시한다.

## 9. 검증용 공개 자료 등록의 비판적 우선순위

| 자료 / 발행처 | 실제 확보한 것 | 어떤 반례를 회귀 검증할지 | 확보 못 한 것 |
|---|---|---|---|
| Borgesen 등 2013, Microelectronics Reliability https://doi.org/10.1016/j.microrel.2013.07.091 ; https://smtnet.com/library/files/upload/solder-joint-reliability.pdf | 원문 Table 1, 시험조건, 고정/변동 진폭 특성수명 | 누적 등가연령·공통 β·B10 방향 오류 | 개체별 실패/검열 원자료, CI not found |
| Agyakwa 등 2010 IEEE TDMR https://doi.org/10.1109/TDMR.2010.2044796 ; https://www.scilit.com/publications/58769bfc8406c5d771951326818858b6 | 저자·초록 및 후속 모델 검토에서 시험조건·역전 확인 | 더 큰 ΔT/Tmax가 항상 빠른 열화라는 규칙 제거 | 공개 전문 직접 열기, 강도별 전체 원표, 전기적 파손시간 not found |
| Zhang 등 2024 IEEE TPEL https://doi.org/10.1109/TPEL.2023.3339342 ; https://vbn.aau.dk/files/734225598/gEOL_A_Gradient-based_End-of-Life_Criterion_for_Power_Semiconductor_Modules.pdf ; 데이터 https://doi.org/10.21227/ksrt-zq09 | Table I–II 개별 8개 실제 고장주기, 종점 비교, 대학 ZIP 카탈로그 | 임계전압 미검출, 실제 파손과 EOL 차이, 소표본 holdout | ZIP 내부 이번 미분석, 최초 assembly PASS 및 초기 구조 손상 연계 not found |
| NASA–DoD 2011 TEERM https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf | 공개 초안 Tables 18–19, Weibull 그림, 재작업 비교와 PDIP 예기치 않은 고장 | 재작업 단조악화 금지, 표본/모집단 구분, 미완료 시험 | 최종 원인분석·동일 스트레스 원시 고장 원장 not found |
| Woodrow 2006 IPC https://www.electronics.org/system/files/technical_resource/E16%26S20-01.pdf | −20~80°C, CLCC/TSOP Weibull 그림, 실패/미고장 수와 ICP | 표준 고응력 재료순위 이전의 교란, 혼합 마감 반례 | 완전한 공통 비교 설계와 개별 원시 자료 not found |
| Arjmand 등 2014 Microelectronics Reliability https://doi.org/10.1016/j.microrel.2014.07.119 ; https://nottingham-repository.worktribe.com/output/735894 | 초음파 신호/초기 및 700회 X-ray tomography 연구, 대학 논문 저장소 | 파괴 측정 자료의 개체 혼동 방지, 비파괴 상태 후보 | 공개 tomography 시계열 전체, 최초 PASS·고장시간 연결 not found |
| NASA seed Ramesham 2012 https://ntrs.nasa.gov/citations/20130010581 ; https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf | 전기 무고장과 손상 공존 | 관측과 상태 분리 | 개체별 초기/이후 손상 및 실제 실패주기 not found |

원시자료의 접근성과 적합치 공개를 같은 등급으로 분류하지 않는다. NASA/JPL, NASA–DoD 보고서는 공공 기술보고서이지만 원자료 레코드 전체를 보장하지 않는다. 위 데이터에서 동일 실제 패키지에 대해 (조립 레시피, 초도 전기 PASS, 비파괴 초기손상량, 스트레스별 실제 고장/검열, 원인 확인)이 모두 공개된 독립 다중 스트레스 데이터셋은 not found. 기존 보고서의 IGBT NASA ZIP, CORA 자료 등은 일반 조사의 목록을 유지하되 동일 조건의 완성 IC 데이터라고 이름을 바꾸지 않는다.

## 10. TAKT 수정 계약 — 실패 조건을 모델의 첫 번째 결과로 만들기

[제안] 기존의 상태 모델을 전체 폐기하지 않고, 다음 네 가지 불변식으로 제한한다.

- 상태의 보존과 지식의 한계: 검사 PASS 시 물리 손상값을 초기화하지 않는다. 반대로 미측정 상태는 0이 아닌 unknown. 생산 시뮬레이터 내부에서 생성한 참값과 출하 당시 사용할 수 있는 관측은 분리한다. 기구별 물리 상태가 변경되는 실제 공정/검사/재작업만 상태 갱신을 한다.
- 모델 유효성: model_id, source_url, geometry/material, failure_endpoint, stress_window, calibration_cell_ids, holdout_cell_ids, coefficient_source, uncertainty, mechanism_validation, censoring_assumption, as_of_time 필드를 요구한다. 기구 또는 관측 종점이 바뀌면 기존 AF를 승계하지 않는다.
- 누적 이력: 동일 총 노출이더라도 서로 다른 순서를 저장한다. 선형 누적 모델은 baseline 후보이지 공통 엔진 강제 규칙이 아니다. 모델에서 임의 순서 무관성을 강요하는 테스트를 제거하고 일정 진폭 재현성과 이력 의존 실험을 구별한다.
- 판정의 세분: validated_in_window, rejected_mechanism, rejected_survival, inconclusive_small_sample, censored_or_missing, uncalibrated, out_of_domain을 구별한다. 수치가 없는 상태를 정상/불량 또는 저위험/고위험으로 임의 분류하지 않는다.

권장 이벤트 구조(예시, 실제 저장소 코드 수정 없음):

~~~yaml
package_id: stable_id
lot_id: stable_id
assembly_history:
  - event_id: stable_id
    operation: wire_bond
    physical_model_id: null
    observed_signal_ref: null
    event_time: null
mechanism_state:
  wire_interface:
    damage_proxy: null
    microstructure_proxy: null
    exposure_history_ref: null
    validation: uncalibrated
    uncertainty: null
observations:
  final_test:
    verdict: pass
    measurement_conditions: null
    observed_at: null
  reliability_test:
    endpoint_id: null
    last_known_good_cycle: null
    first_detected_failure_cycle: null
    censor_reason: null
    failure_analysis_ref: null
shipment:
  as_of_time: null
  released: true
reliability:
  mission_ref: null
  model_id: null
  condition: "PASS and information available at shipment"
  survival_prediction: null
  confidence_or_prediction_band: null
  verdict: uncalibrated
  rejected_hypotheses: []
~~~

이 설계에서 실제 장기 생존 계산이 가능할 때만 임무 H까지 예상 출하 불량률 F_ship(H)=P(T≤H|PASS,I_s,mission)을 제공한다. DPPM=10^6·F_ship(H), 분모는 그 임무의 출하 합격품 모집단. 초기 전기 합격률의 분모와 다르고 다른 제품/노출/검사기간과 혼합하지 않는다. 신뢰성의 구간 및 고장 원인별 추정이 없으면 수치 대신 검증 상태와 필요한 측정을 제공한다. 정의 및 모델 검증 근거: https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm ; https://doi.org/10.1073/pnas.72.1.20 .

제안 회귀시험:

| ID | 공격적 반례 | 기대 결과 |
|---|---|---|
| C01 | 동일 Y=99%의 서로 다른 잠재손상률 합성 자료 | 추정 π 식별 불가 표시; Y만으로 위험 0 또는 특정 값 발급 금지 |
| C02 | NASA CCGA 596회 연속성 정상 + 물리 손상 | 상태 보존; 미래 파손 주기 자동 생성 검증으로 취급하지 않음 |
| C03 | Agyakwa 작은 ΔT의 더 빠른 접합 강도 열화 | 단조성 강제 또는 잘못된 기구 이식의 거절 |
| C04 | Borgesen H→L, L→H, L→M | 기존 Miner의 양방향 오차 재현; 단일 보정 k로 통과하지 않음 |
| C05 | NASA–DoD 재작업 후 유사/높은 수명 및 PDIP 비교 오류 | 재작업 무조건 악화의 강제 없음; 인과 효과는 미검증 |
| C06 | WLCSP H 보정, M/L 적합곡선 대조 | η보다 B10 및 생존곡선 불일치 우선; 엄밀한 CI 없으면 판정보류 |
| C07 | gEOL 표의 5% 임계 도달 전 고장 | 실제 고장과 임계 경보 별도 기록, censored-as-healthy 처리 금지 |
| C08 | gEOL 조건 1→2 소표본 가속 | 표본 2개의 점오차와 통계적 판단을 분리, 미래 정보 누출 금지 |
| C09 | 공통 원인 및 경쟁위험 모형 | 최초 고장 원인분포가 동일해도 독립 잠재시간 또는 개입효과를 확정하지 않음 |
| C10 | 검열 20개, 연결기 오류 및 로그 공백 | 마지막 유효 관측과 정보성 검열 이유 보존 |

C01은 수학적 합성 예제, 나머지 외부 반례의 출처는 §1–8 및 다음 권고표. 회귀시험 통과는 모델이 실패를 알아챘다는 뜻이지 실제 패키지 수명을 맞췄다는 뜻이 아니다.

## 11. 조사 및 해석의 한계

- 사용자 시드 두 URL의 직접 열기는 403이었으나 NASA 시드는 NTRS 서지 색인과 동일 저자 공개 원고, Shohji는 출판사 초록 색인으로 확인했다. Shohji 상세 원표는 not found. 기존 일반 조사에서 이미 확인한 반례와 새로운 증거를 구분했다.
- Agyakwa 원 DOI 직접 접근 실패: 초록 색인 및 후속 IEEE 문헌 공개 텍스트로 교차 확인했고 원표·전기적 실패주기는 not found. Tsiatis도 PMC 직접 열기는 CAPTCHA로 제한되어 PubMed 초록 및 공개 색인의 정리로 확인했다.
- Borgesen, Ramesham, Woodrow, NASA–DoD, gEOL의 PDF 공개 텍스트를 열어 읽고 PDF 스크린샷을 요청했으나 이 세션에서는 캐시 오류였다. 수치표는 열람된 텍스트와 본문 비교에 기반하며 이미지 원본 대조는 not found. 특히 Woodrow Fig. 6 및 NASA 보고서 OCR 표는 최종 채택 전 원본 그림과 비교해야 한다.
- IEEE DataPort/대학 gEOL 데이터 ZIP의 카탈로그 및 논문의 개별 고장주기는 확인했지만 ZIP 원시 로그를 읽어 재적합하지 않았다. 신뢰구간 포함 독립 블라인드 low-stress 검증, 완성 패키지 초기 PASS와 조립 손상·실제 수명을 모두 연결한 공개 자료는 not found.
- 선택한 H/M/L 및 gEOL 조건 1/2, m=1.9 부정 대조, 판정 상태·허용오차 기반의 게이트는 본 보고서의 명시적 분석/설계 선택이다. 사용자 지정 실험계약이 아니며 신규 실험을 대체하지 않는다. 진짜 재현 실패와 연구 간 교란된 결과 차이, 사후 holdout과 진짜 사전 봉인 holdout을 구분했다.
- 본 조사는 반대 증거 중심이므로 전체 연구의 효과크기 메타분석이나 모든 모델의 우열 비교가 아니다. 위 특정 재료와 종점에서의 실패를 이유로 적절히 보정된 모든 Coffin–Manson 계열, 모든 전기검사 또는 모든 스크리닝이 무효라고 주장하지 않는다. TAKT 제품의 물성 및 장기 임무 데이터 없이는 절대 수명 추정 금지라는 결론이다.

## 12. 최종 대응표 — 이 비판적 관점이 우리 사례에서 바꾸는 것 → 출처

| ID | 변경 사항 | 근거 URL |
|---|---|---|
| X044-C01 | 전기 PASS에 잠재손상 상태 보존, 그러나 미측정 손상을 확정값으로 만들지 않음. 검사 검출 한계와 초기손상 시점 분리 | https://ntrs.nasa.gov/citations/20130010581 ; https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/20040082092.pdf |
| X044-C02 | 초기 비파괴 proxy 및 희생표본 계보; 파괴검사 결과를 동일 출하 개체의 관측으로 오용 금지 | https://doi.org/10.1016/j.microrel.2014.07.119 |
| X044-C03 | 고온/큰 ΔT 단조 가속 가정을 운영창별로 검증; 역전 및 기구 변화 시 기존 AF 거절 | https://doi.org/10.1109/TDMR.2010.2044796 ; https://doi.org/10.1016/j.microrel.2003.08.015 ; https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm |
| X044-C04 | 누적 등가사이클에 실제 열이력·재료상태를 추가; 일정진폭과 순서 변경 시험을 구별 | https://doi.org/10.1016/j.microrel.2013.07.091 ; https://smtnet.com/library/files/upload/solder-joint-reliability.pdf |
| X044-C05 | 재작업 무조건 손상 증가를 삭제; 무효과·개선·악화 후보 및 혼합 마감/재료 기록 | https://ntrs.nasa.gov/api/citations/20110014574/downloads/20110014574.pdf ; https://www.electronics.org/system/files/technical_resource/E16%26S20-01.pdf |
| X044-C06 | 5% 등 경보 종점과 실제 파손 종점 분리. 출하 판단에 미래 고장시간이나 전체 로그 기반 사후 feature를 금지 | https://doi.org/10.1109/TPEL.2023.3339342 ; https://doi.org/10.21227/ksrt-zq09 |
| X044-C07 | 시간·온도·실제 계측 실패/검열을 분리하여 원장 저장; 검사 정상과 미관측 구분 | https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm |
| X044-C08 | 경쟁위험 CIF에서 원인 제거 시 반사실 수명을 자동 추정하지 않음; 의존성 민감도 및 실험 | https://doi.org/10.1073/pnas.72.1.20 |
| X044-C09 | H 보정, 낮은 스트레스 독립 holdout; 기구, B10 및 생존구간 실패는 거절하고 소표본은 inconclusive | https://www.itl.nist.gov/div898/handbook/apr/section1/apr14.htm ; https://www.itl.nist.gov/div898/handbook/apr/section3/apr314.htm ; https://doi.org/10.1016/j.microrel.2013.07.091 ; https://doi.org/10.1109/TPEL.2023.3339342 |
| X044-C10 | 외부 대리자료 통과는 계산 회귀만 승인; 제품별 수명·DPPM은 독립 검증 전 uncalibrated | https://www.itl.nist.gov/div898/handbook/apr/section4/apr43.htm ; https://doi.org/10.21227/ksrt-zq09 |
