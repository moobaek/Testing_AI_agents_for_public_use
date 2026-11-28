---
id: M126-webgpt-critic
question_id: M126
domain: manufacturing-processes
source: webgpt-critic
title: 부품 표면 세정 후 잔류 오염과 부착력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_CLEAN 행의 공정 모델·실측 연결 한계
---
# M126 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M126 비판적 연구 보고서 — 코팅 전 표면 오염 잔류 모델의 실패 조건과 반증 시험

조사일: 2026-11-29. 범위: 배터리 부품, 금속 가공품, 코팅·도장, 조립·취급 공정의 이산시간 제조 시뮬레이터. 관점: 반대 증거, 실패 사례, 무효 결과, 측정과 일반화의 실패. Deep Research 도구는 사용하지 않았다.

## 0. 핵심 판정 및 기존 보고서와의 차이

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M126/webgpt.md (읽은 blob SHA 9c57be8784e04c6fc455285286c244f3182c06fd)는 유막 면밀도 질량수지, 단계별 1차 제거, 유효 잔류 평형, 용해성 헹굼, 젖음성 관측 및 별도 접착 모델을 제안했다. 이 보고서는 그 모델의 일반적인 설명을 반복하지 않고, 다음의 반증 가능성을 검토한다.

**판정: 질량수지의 구현은 유지하되, 제거율의 단조 증가·하나의 오염 총량·물 접촉각·표면 자유에너지(SFE) 중 어느 하나도 접착 합격의 충분조건으로 승인하지 않는다.** 다음 세 경우는 특히 중요하다.

- 세정 강도를 올려도 잔류량이 증가할 수 있다. 비이온 계면활성제의 온도 의존 탈지 실험 및 pH가 통제되지 않은 물 등급 비교가 반례다. https://doi.org/10.3390/app122111285 ; https://doi.org/10.1038/s41598-025-15143-0
- 오염 성분이 제거되지 않고 화학적으로 전환되어 접착이 회복되는 경우와, 표면에너지가 높아도 약한 산화층 안에서 파괴되는 경우가 있다. https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf ; https://doi.org/10.1016/j.surfcoat.2012.07.096
- 동일 수준의 실리콘 오염이 어떤 접착 조합에는 검출 가능한 성능 저하를 주지 않지만 다른 조합에는 크게 영향을 준다. 같은 세정 후에도 회복 여부가 다르며, 인장강도보다 파괴에너지가 더 민감할 수 있다. https://doi.org/10.1080/00218464.2010.529380 ; https://ntrs.nasa.gov/api/citations/20120016452/downloads/20120016452.pdf?attachment=true

따라서 우리 모델에 필요한 것은 단순히 계수의 정확도를 높이는 일이 아니다. **오염물의 종·화학 상태, 표면의 손상/반응 상태, 공정의 적용 영역, 관측 불능 상태, 후속 접착 시스템을 분리하고, 잘못된 단조 제어를 막는 것**이다(본 보고서의 설계 판단).

| 증거 구분 | 이 보고서의 의미 |
|---|---|
| 확립 | 질량 보존 등 정의·가정 아래의 수학적 관계, 공식 시험의 명시된 범위, 출판 실험이 실제로 관측한 결과 |
| 통상 실무 | 동일 조건의 시편 계측, 접촉각·추출·접착 시험 및 교정 등. 산업별 합격 규격을 의미하지 않음 |
| 조건부/논쟁적 | 상관성, 제거 기작 해석, 온도나 에너지의 효과, 다른 재료로의 외삽 |
| 제안/유도 | 시뮬레이터용 식·시험 설계·계산한 겉보기 계수·판정 계약. 문헌의 독립 검증된 값이 아님 |
| not found | 이번 검색에서 확인하지 못한 자료. 부재가 입증됐다는 의미가 아님 |

조사 가정: 공정 프로파일에 기재와 오염원 ID, 처리 면적, 실제 접촉시간, 유틸리티 이력, 코팅 종류를 등록할 수 있다. 공장 이벤트 시간과 물리적 시간(s)을 분리한다. 유막 제거, 용해성 물질 희석, 표면 개질을 한 현상으로 취급하지 않는다. 인장/전단 접합 연구는 코팅에 대한 직접 증거와 구별한다. 배터리 전극 활물질/전해질과 같은 특수 재료에는 아래 금속·복합재·PP 결과를 직접 전용하지 않는다.

## 1. (a) 측정 경계부터 실패할 수 있는 이유

### 1.1 오염 초기량이 동일하다는 착각: 목표량, witness coupon, 실제 부품

Kutscha, E. O., Vahey, P. G., Belcher, M. A., VanVoast, P. J., Grace, W. B., Blohowiak, K. Y., Palmieri, F. L., Connell, J. W. (2017), SAMPE Seattle, “Contamination and Surface Preparation Effects on Composite Bonding”, NASA NTRS 20170006189. 서지 https://ntrs.nasa.gov/citations/20170006189 ; 원문 https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true .

연구 Table 1은 분사 목표치와 알루미늄 witness 및 실제 DCB 시험체에서 얻은 도포량이 일치하지 않는다는 중요한 계측 문제를 보여준다. 예를 들어 아래는 실리콘 방형제와 탄화수소 윤활제의 일부 처리군이다(원문의 평균과 표준편차, 단위 μg/cm²).

| 오염 및 수준 | 목표 | Witness 평균 ± SD | DCB 평균 ± SD | 원문 위치 |
|---|---:|---:|---:|---|
| Frekote 낮음 | 2 | 1.9 ± 1.1 | 0.8 ± 0.5 | Table 1 |
| Frekote 높음 | 9 | 11 ± 2.8 | 5 ± 0.0 | Table 1 |
| Chain Lube 낮음 | 11 | 14 ± 3 | 12 ± 3 | Table 1 |
| Chain Lube 높음 | 54 | 43 ± 12 | 57 ± 4 | Table 1 |

출처: https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true . 표의 SD는 처리군 산포이지 저울 교정의 확장불확도가 아니다. SD가 0.0으로 보고됐다고 실제 불확도가 0이라는 뜻도 아니다. 원문 PDF 텍스트 Table 1을 확인했으나 해당 페이지 스크린샷 호출은 실패했다. 개별 시편별 초기·최종 질량과 witness 대응 ID, 교정 성적서는 not found.

단위 변환: 1 μg/cm² = 10 mg/m². 따라서 첫 처리군에서 witness 평균을 실제 초기 부하로 대입하면 19와 8 mg/m² 사이에 11 mg/m²의 차이가 생긴다(위 Table 1의 수치로부터 산술 유도). 이 차이는 제거 모델을 시작하기도 전에 들어오는 입력 오차다.

### 1.2 계측 계약의 추가 조건

공정 경계는 초기 가공유/이형제/취급 오염 → 세정 → 헹굼·배액 → 건조 → 대기·접촉 → 코팅 직전. 다음은 기존 측정 계약의 취약점을 보완하는 제안이다.

| 측정 항목 | 권고하는 독립 계측/정의 | 실패하는 해석과 근거 |
|---|---|---|
| 초기 오염 면밀도 | 종별 투입 질량과 실제 회수량, 동일 기재 blank, witness와 부품 위치별 차이; A는 실제 측정 대상 면적 | 목표 도포량만으로 보정하는 오류: Kutscha Table 1, https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true |
| 세정 시간 | 실제 표면 접촉시간과 배액·재침지 횟수 분리 | 동일 시간이어도 세정 주기의 액체 교체가 다른 실험: https://doi.org/10.1038/s41598-025-15143-0 |
| 세정 화학 | 활성물 농도·종, pH, 실제 욕조 혼탁/상분리, 욕조 노화 및 오일 농도, 기재의 반응 여부 | 동일 nominal 농도라도 계면활성제 종과 온도에 따라 탈지 차이: https://doi.org/10.3390/app122111285 |
| 헹굼량 | 부품당 실제 유입 신수 V_f=∫Q_f dt (m³), 재순환 V_c=∫Q_c dt 분리; 배액 전후 보유액, 각 주기 질량/유출농도 | 헹굼수 등급과 pH가 동시에 달라질 수 있음: https://doi.org/10.1038/s41598-025-15143-0 |
| 세정으로 인한 오염 | 청정 대조군도 동일 공정에 투입하여 세정제 잔사·반응 생성물·기재 질량 변화 측정 | 세정제 자체가 잔류층에 기여: 기존 보고서의 Becker 등(2016), https://doi.org/10.1177/0263617416645110 |
| 공간 분포 | 코팅 중요 면을 구획하고 구획별 잔사와 비처리 영역 식별 | 접촉각 장비는 국소 영역만 계측: Kutscha Table 3, https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true |
| 대기 및 이동 | 세정 종료/건조 종료/코팅 시작 시간, 환경과 접촉원을 기록 | 4 h 후 표면 처리 효과 감소 사례: https://doi.org/10.1016/j.surfcoat.2012.07.096 |

추출 측정량의 한계는 다음의 관측식으로 명시한다(제안).

$$M_{obs}=A\sum_j R_j m_j+M_{blank}+\epsilon_M.$$

m_j: 오염종 j의 실제 면밀도 kg/m², R_j: 해당 분석 방법의 무차원 회수율, A: m², M_obs·M_blank·ε_M: kg. 동일 M_obs에 여러 m_j 조합이 존재한다. 종별 회수율이 다르면 하나의 보정계수로 전부 복원할 수 없다. NVR의 적용 범위는 ASTM F331 https://store.astm.org/standards/f331 , 강재 수용성 염 추출·전도도는 ISO 8502-6/-9 https://www.iso.org/standard/73862.html ; https://www.iso.org/standard/73863.html . 각 오염종·기재·세정제 조합의 회수율과 불확도를 포함한 공개 범용표: not found.

측정치가 검출한계 L 미만이면 m=0이 아니라 해당 측정법의 좌측 검열로 저장한다(제안). 기재 질량 손실·수분·잔류 세정제가 상쇄되는 경우에 대비하여, 중량 차이를 독립 화학분석과 대조한다. 실험실 정확도나 오염 허용 기준을 근거 없이 임의 숫자로 지정하지 않는다.

## 2. (b) 제거식의 실패와 반대 방향의 공정 반응

### 2.1 온도를 올리면 제거가 더 잘 된다는 단조 모델의 반례

Jeon, S.-B., Son, B.-K., Choi, J.-W., Son, I. (2022), “Degreasing Efficiency of Electroplating Pretreatment Process Using Secondary Alcohol Ethoxylate as Nonionic Surfactant”, Applied Sciences 12(21), 11285. https://doi.org/10.3390/app122111285 ; 원문 XML https://www.mdpi.com/2076-3417/12/21/11285/xml ; 기관 서지 https://research.knu.ac.kr/en/publications/degreasing-efficiency-of-electroplating-pretreatment-process-usin/ .

강재 쿠폰(100 × 65 × 0.3 mm)에 유압유를 도포하고 1 L의 알칼리성 조제액에서 1–5 min, 30–80 °C로 처리했다. 조성은 NaOH 20 g/L, Na₂O·SiO₂-9H₂O 0.5 g/L, SE 비이온 계면활성제 0.5 mL/L, 안정화제 0.5 g/L이다. Fig. 1–3은 제거 효율 대 시간, Table 1은 계면활성제 특성을 제시한다. https://www.mdpi.com/2076-3417/12/21/11285/xml .

| SE 종류 | HLB(무차원) | CMC (ppm, 25 °C) | cloud point (1 wt%, °C) | 60 °C / 1 min 탈지율 % | 70 °C / 1 min % | 80 °C / 1 min % |
|---|---:|---:|---:|---:|---:|---:|
| SE-3 | 8 | 불용 | 불용 | 87.7 | 91.9 | 88.2 |
| SE-7 | 12.1 | 38 | 37 | 94.4 | 95.1 | 93.7 |
| SE-9 | 13.3 | 52 | 60 | 95.9 | 96.5 | 95.1 |
| SE-12 | 14.5 | 107 | 89 | 98.4 | 100 | 97.6 |
| SE-20 | 16.3 | 315 | >100 | 97.2 | 100 | 100 |

출처: 같은 논문 Table 1, §3 및 Fig. 2–3의 본문 수치 https://www.mdpi.com/2076-3417/12/21/11285/xml . 원문 직접 열기는 429/cache miss를 반환했지만 검색 인덱스에서 원문의 실험 방법, 표, 결과 본문을 확인했다. 100%를 정확히 무오염으로 해석할 수 있는 원시 저울값, 검출한계 및 교정 불확도: not found.

문헌이 지지하는 것은 **해당 조성에서 온도-탈지율 관계가 단조가 아니라는 관찰**이다. cloud point는 1 wt% 물성 표의 값이지 위 알칼리성 조제액의 실제 상전이 온도를 직접 계측한 값이 아니다. 특히 SE-12의 표상 CP는 89 °C인데 70→80 °C에서도 효율이 감소한다. 그러므로 저자들의 cloud point 설명을 모든 행의 충분한 인과 설명으로 채택하지 않는다. 공정 욕조의 실제 CP, 농도·염분·오일 부하에 따른 이동은 별도 계측 대상이다. 논문 공개 동료심사에서도 온도 최적점 설명을 요청한 기록이 있다: https://www.mdpi.com/2076-3417/12/21/11285/review_report .

일반 Arrhenius 단조 근사(검증 대상):

$$k(T)=k_0\exp[-E_a/(R T)],\qquad \frac{d\log k}{dT}=\frac{E_a}{R T^2}.$$

T: K, k 및 k₀: s⁻¹, E_a: J/mol, R: J/(mol·K). E_a>0, 고정 기작·기타 조건이라는 가정에서는 k가 증가한다. 따라서 m(t)=m₀exp(−kt)라면 온도가 오를 때 잔류 분율이 감소해야 한다. 위 관측은 **전체 탈지율에 대한 이 가정 묶음**의 실패 사례이며 단일 elementary reaction의 Arrhenius 법칙 자체를 반증하는 것은 아니다(수학적 유도와 문헌 비교).

대안(제안): k(T,C,soil,substrate,phase) 또는 실험 격자 보간을 사용하고, 상전이 경계를 넘는 보간은 별도 검증한다. E_a<0인 가상의 단일 상수로 맞춰서 전 온도 범위를 덮는 것도 금지한다. 화학 조성이 다를 때 이전 k를 재사용하지 않는다.

### 2.2 물의 순도가 높을수록 또는 온도가 높을수록 유리하다는 가정도 조건부

Tsompou, A., Kocherbitov, V. (2025), “Optimizing mild surface cleaning methods: influence of water purity and pH”, Scientific Reports 15, 29815. https://doi.org/10.1038/s41598-025-15143-0 ; 공개 원문 https://www.nature.com/articles/s41598-025-15143-0 .

PP 15 mL 튜브에 올리브유 14–15 mg, 주기당 물 5 g, vortex 10 s, 배액 후 동결건조·중량 측정이라는 실험이다. 조건은 25/40/60 °C, pH 7–11, 최대 11회 세정이다. Fig. 2의 7주기 비교에서 MQ와 DIRO는 40 °C에서 62%, 66%, NaCl 조건은 79% 제거를 보였다. MQ·DIRO에서 25와 60 °C 효율은 비슷했다고 보고된다. pH를 조절하면 물 등급의 상대 효과도 달라진다. 이 연구는 **PP·올리브유의 결과**이며 배터리 금속 부품의 최적 수질 수치는 아니다. https://www.nature.com/articles/s41598-025-15143-0 .

원문 Eq. (1)은 초기량 M₀, 지수구간에서 제거 가능한 양 M_s, 세정 주기 n에 대한 잔류 질량 관계로 해석된다.

$$M(n)=M_0-M_s(1-\exp(-c n))-a n.$$

M, M₀, M_s: mg/튜브; c: cycle⁻¹(주기수 n을 무차원 횟수로 쓰면 무차원 수치), a: mg/cycle. 원문 변수 설명에는 m을 제거된 질량이라고 표현한 부분이 있으나 n=0에서 M=M₀인 식 및 그림의 세로축에 맞춰 잔류 질량으로 해석해야 한다. 일부 실험에서는 후기 선형항을 데이터에서 확인하지 못하여 생략했고, 저자도 제한된 주기수에서 a 추정의 불확실성을 언급했다. 무한히 외삽하면 음의 잔류량을 낼 수 있으므로 관측 범위에서만 사용한다. 원문 Fig. 2–3, 5–6 및 Eq. (1)–(2), 보충자료 S2 및 S4: https://www.nature.com/articles/s41598-025-15143-0 .

기존 기본식의 상수 잔류 평형은 제한된 시간·주기 내 plateau를 표현할 수 있지만 절대 제거 불가능한 질량이라는 뜻이 아니다. 상이한 초기 오염량이나 액체 교체 횟수의 실험으로만 구분할 수 있다. 예를 들어 같은 총 10n s의 교반이라고 해서 매 주기 신수 5 g을 공급하는 실험과 5 g 한 번 공급 후 계속 교반하는 실험이 동일하다고 가정하지 않는다. 이 차이는 본 보고서의 제어실험 제안이다.

기작에 대한 추가 반례: 같은 논문의 Fig. 9–10에서 물속 오일 접촉각이 90° 미만인 상태에서도 알칼리 유도 계면 변형과 오일 제거가 관측된다. 따라서 roll-up 임계각을 만족해야만 제거 가능하다는 스위치는 너무 제한적이다. 오일-물-고체 계의 이상 Young 식은

$$\cos\theta_{o|w}=(\gamma_{ws}-\gamma_{os})/\gamma_{ow}.$$

γ_ws, γ_os, γ_ow: 각각 물-고체, 오일-고체, 오일-물 계면 장력/자유에너지, N/m; θ_o|w: 물속 오일 방울 내부 각도. 건조 표면 위 공기 중 물 접촉각과 다른 관측이다. 계면장력이 변하는 비평형 과정에서 이 정적 식 하나가 제거 속도를 결정하지 않는다. 근거 https://www.nature.com/articles/s41598-025-15143-0 .

### 2.3 순 제거와 재침착, 세정제 잔류를 분리

Jurado Alameda, E., Bravo Rodriguez, V., Bailón Moreno, R., Núñez Olea, J., Vaz, D. A. (2011), Journal of Food Process Engineering 34, 1053–1070, https://doi.org/10.1111/j.1745-4530.2009.00527.x . 유리 표면의 지방산 혼합물 세정에서 제거와 재침착을 포함한 모델을 다뤘다. 다만 이번 조사에서는 원문 직접 열기가 차단되어 출판사 초록의 범위만 확인했다. 실제 속도 계수 표, 실험별 분산 및 독립 검증 성적: not found.

기존 1차 모델에 대한 최소 반증용 확장(제안):

$$\dot m_j=-k_{off,j}m_j+k_{on,j}C_j+j_{handle,j},$$
$$V_b\dot C_j=A(k_{off,j}m_j-k_{on,j}C_j)+Q_{in}C_{in,j}-Q_{out}C_j-\dot M_{filter,j}.$$

m_j: kg/m², C_j: kg/m³, k_off: s⁻¹, k_on: m/s, j_handle: kg/(m²·s), V_b: m³, Q: m³/s, M_filter: kg. 일정 욕조 부피와 대표 혼합 상태를 가정하고 오염종별로 보존한다. 양의 k_on과 C_j이면 m_j가 감소하는 대신 증가할 조건은 k_on C_j+j_handle>k_off m_j이다. 이는 식의 결과다. 계측된 수치 범용표는 not found.

일정 C에서 한 번의 종료 잔류만 가지고 k_off, k_on을 각각 추정하면 식별 문제가 생긴다. k_off>0이고 j_handle=0이면 m_eq=k_on C/k_off, m(t)=m_eq+(m₀−m_eq)e^(−k_off t). 같은 m(t*)를 설명하는 (k_off,m_eq) 조합이 여러 개 존재한다. 최소 초기 부하 2수준, 욕조 부하 2수준 및 중간 시점 측정을 별도 실시하는 것을 제안한다. 시간 수치가 맞는 것과 제거·재침착이 실제로 분리 식별된 것은 다르다.

## 3. (b–c) 표면 개질과 접착 예측의 구조적 실패

### 3.1 오염 질량 감소가 없더라도 성능은 회복될 수 있다

Fang, X., Sarao, G. S., Zhao, W., Goberman, D. G. (NASA 서지에는 Daniel D.로 표기 차이), Connell, J. W. (2018), SAMPE Long Beach, “Effectiveness of Surface Treatment Techniques for Composite Bonding with Different Contamination Levels”, NTRS 20200002519. https://ntrs.nasa.gov/citations/20200002519 ; 원문 https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf .

CFRP 8552 표면에 Frekote 44NC 저/고오염 약 0.06/0.9 g/m²를 만들었다. 고오염은 저오염의 15배(계산값)이며 분사·닦기 적용법도 달랐다. RF plasma는 해당 조건에서 실리콘 작용기를 silicate/silica 쪽으로 전환했고, 레이저는 고오염에서 실리콘이 남았다. Fig. 7은 Si 2p 화학상태, Fig. 8은 DCB 파괴인성 비교다. Table 1의 플라스마 후 Si at%는 저/고오염 각각 7.4/24.3, 레이저 후 2.1/1.7이다. **Si 원자분율이 낮다는 것이 화학상태의 무해함이나 접착 강도를 보장하지 않는다.** Fig. 7 스크린샷을 직접 확인했다. https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf .

원문 Fig. 4에서 저/고오염 WCA는 비슷했고, 플라스마 후에는 물이 빠르게 퍼져 유한 각을 측정하기 어려웠다. 저오염 레이저 처리에서는 물 접촉각이 크게 바뀌지 않는데 접착 성능이 회복된 경우가 나타났다. 반대로 고오염 레이저에서는 접착 회복이 부족했다. Fig. 5의 FTIR은 저오염 검출에 둔감했다. 출처 동일 PDF Fig. 4–8 및 Conclusions.

상태 분리 제안: m_U는 위해성 있는 미반응 오염종, m_X는 전환된 생성물의 면밀도(kg/m²). 오염 원소 기준으로 질량을 정의하거나 수율을 독립적으로 보정한다.

$$\dot m_U=-(k_r+k_x)m_U,\qquad \dot m_X=Y k_xm_U-k_{r,X}m_X.$$

k_r, k_x, k_r,X: 제거·전환·생성물 제거의 s⁻¹; Y: 생성물 질량/소비 전구체 질량(무차원). 산소 등 외부 반응물 질량을 별도 포함하지 않는 한 총 물질 질량을 단순 보존시켰다고 주장하지 않는다. 예를 들어 제거 없이 k_x>0, Y=1인 원소 기준에서는 m_U+m_X가 보존되는데도 위해 성분은 감소한다. 위 연구는 이 구조를 도입할 이유이지 해당 식의 k_x 또는 Y를 제공하는 것은 아니다. 공개 독립 계수 범위: not found.

### 3.2 더 강한 표면 처리가 오히려 새로운 결함을 만드는 조건

Palmieri, F. L., Ledesma, R. I., Dennie, J. G., Kramer, T. J., Lin, Y., Hopkins, J. W., Wohl, C. J., Connell, J. W. (2018), SAMPE, “Optimization of Picosecond Laser Parameters for Surface Treatment of Composites Using a Design of Experiments (DOE) Approach”, NASA NTRS 20200002517. https://ntrs.nasa.gov/citations/20200002517 ; https://ntrs.nasa.gov/api/citations/20200002517/downloads/20200002517.pdf .

논문은 해당 광학·재료·주사 조건에서 약 200 mW 미만의 낮은 출력에서 잔류 오염으로 계면파괴가 발생하고, 약 600 mW 초과에서 섬유 노출과 fiber tear가 우세한 영역을 보고한다. 두 숫자는 특정 장비 평균 레이저 출력으로서 공통 엔진의 범용 출력 한계가 아니다. Fig. 7은 WCA 또는 LIBS Si/C와 접착 파괴모드의 산점도다. 저자는 물 접촉각 단독 검사를 쓰면 불필요한 재처리/폐기 가능성이 늘 수 있다고 지적한다. https://ntrs.nasa.gov/api/citations/20200002517/downloads/20200002517.pdf .

새 상태 z_d(표면 손상량 또는 검증된 손상지표)를 도입할 것을 제안한다. 예를 들어 z_d를 제거된 기재 두께(m)로 택하면

$$\dot z_d=v_{damage}(I,T,\mathrm{material},\mathrm{phase}),\quad z_d(t)\ge0.$$

v_damage: m/s, I: 검증한 에너지 플루언스 또는 강도 등의 입력(단위를 프로파일에 명시). 유효한 제거와 기재 손상을 한 제거율의 보상항에 섞지 않는다. k와 z_d의 관계, 허용 최대 손상 깊이: not found. 위 출력 경계는 레이저 모델을 위한 조건부 반례이며 액상 세정에 같은 출력 숫자를 전용할 수 없다.

### 3.3 표면에너지가 가장 높은 표면의 접착이 더 약할 수 있다 — 코팅 직접 반례

Özkanat, O., de Wit, F. M., de Wit, J. H. W., Terryn, H., Mol, J. M. C. (2013), Surface and Coatings Technology 215, 260–265, “Influence of pretreatments and aging on the adhesion performance of epoxy-coated aluminum”. https://doi.org/10.1016/j.surfcoat.2012.07.096 ; https://researchportal.vub.be/en/publications/influence-of-pretreatments-and-aging-on-the-adhesion-performance-/ ; https://www.sciencedirect.com/science/article/pii/S0257897212010961 .

AA1050에 산/알칼리/끓는 물 전처리를 가하고 물·ethylene glycol·diiodomethane의 접촉각으로 SFE를 추정했다. Pseudoboehmite는 가장 높은 SFE를 보였으나 그 산화층의 응집파괴 때문에 에폭시 접착 성능이 더 낮았다. 40% RH에서 전처리 후 4 h 경과군에서는 처리 차이의 효과가 작아졌다. 기재/산화층과 도막 사이의 계면파괴만 가정한 해석은 이 결과와 양립하지 않는다. Fig. 2는 fresh/aged 접촉각 비교. 논문 초록과 방법·결과 일부를 확인했고, 전체 SFE·lap shear 원시 수치 및 교정 불확도는 not found.

따라서 도막 품질에 대한 최소 약한 고리 구조(제안)는 동일 시험 구성에서

$$\sigma_{obs}\approx\min(\sigma_{interface},\sigma_{weak-layer},\sigma_{coating},\sigma_{fixture}).$$

σ: 동일 형상과 하중 모드의 명목 파괴응력 MPa. 실제 응력 분포와 다중 파괴의 정확한 지배식은 아니며, 어떤 파괴 경로가 제한하는지 판정하는 구조적 가설이다. 산화층을 0 오염이라고 처리하더라도 약한 층 상태는 별도로 남겨야 한다. 도막과 기재의 건조, 경화, 대기 이력을 구분한다.

### 3.4 오염에 둔감한 접착 시스템도 존재한다 — 무효 결과를 버리면 과대위험 모델이 된다

Anderson, G. L., Stanley, S. D., Young, G. L., Brown, R. A., Evans, K. B., Wurth, L. A. (2010), The Journal of Adhesion 86, 1159–1177, “The Effects of Silicone Contamination on Bond Performance of Various Bond Systems”. https://doi.org/10.1080/00218464.2010.529380 ; 공개 저자 원고 NTRS https://ntrs.nasa.gov/api/citations/20120016452/downloads/20120016452.pdf?attachment=true (NTRS 등록 2012, 저널 출판 2010).

21개 조합을 평가했고, 일반 실험의 실리콘 투입량은 108 mg/m², 별도 후속 실험은 22 mg/m²이었다. 21±2 °C 실험실 조건에서 도포 후 3–5일 staging을 사용했다. 아래 Table II의 일부는 통계적으로 검출된 강도 저하가 없었던 조합이다(저자 Tukey HSD 95% 분석).

| 조합 | 대조군 MPa | 오염군 MPa | CV 대조/오염 % | 파괴 모드 |
|---|---:|---:|---|---|
| Epoxy A / Paint A 도장강재 | 27.5 | 29.2 | 5.4 / 5.1 | 응집 |
| Epoxy A / Inconel | 12.8 | 12.1 | 21.2 / 15.4 | 주로 계면 |
| Epoxy C / 304 stainless steel | 3.0 | 3.2 | 20.3 / 24.4 | >95% 계면 |

출처 원고 Table II: https://ntrs.nasa.gov/api/citations/20120016452/downloads/20120016452.pdf?attachment=true . CV는 패널 내 CV를 평균한 값이라는 저자 정의를 따른다. 3개 패널의 중앙값을 사용한 시험 설계에서 각 버튼 측정값을 독립 패널로 세지 않는다. 저울·하중계의 교정 불확도와 전체 버튼 원시값: not found. 스크린샷 조회 실패로 텍스트 표에 한정한다.

반면 Table III 및 Fig. 2–5에서 유의하게 약해진 8개 조합이 보고되며, 예컨대 Epoxy B 금속 접착의 인장강도는 강재·알루미늄 모두 65% 감소했지만 파괴에너지는 각각 98%, 78% 감소했다. Paint A 강재의 오염 상태와 세정 후 인장강도는 7.7→14.1 MPa로 개선됐으나 기준 상태까지 회복하지 못했다. Epoxy C/SF-EPDM은 용제 닦기 후 효과가 없었고 Epoxy B/GCP는 회복했다. 원문 Results, Table III, Fig. 2–5: https://ntrs.nasa.gov/api/citations/20120016452/downloads/20120016452.pdf?attachment=true .

일부 무효 결과에는 낮은 기재/접착제 자체 강도, 오염이 표면에서 기재 내부로 확산됐을 가능성 등이 저자에 의해 제기되었다. 이는 원인 가설이지 직접 확산계수 측정이 아니다. **무효 결과는 오염이 무해하다는 등가성 증명이 아니다.** 새 조합의 위험도 모델을 정할 때 강도와 파괴에너지·모드 및 성능 산포까지 별도 평가한다.

추가 독립 사례: Akiyama, H., Fukata, T., Sato, T., Horiuchi, S., Sato, C., 온라인 2019, The Journal of Adhesion, 1311–1325, https://doi.org/10.1080/00218464.2019.1598393 . Al6061에 정량 분사한 오염에서 광유는 해당 lap-shear 강도에 영향을 주지 않았으나 실리콘유와 계면활성제는 영향을 보였다(출판사 초록 확인, 전문 차단). 해당 조합의 오염별 정량 임계량·분산: not found.

Akaike, K., Akiyama, H. (2023), The Journal of Adhesion 99(12), 1933–1946, “Direct observation of oil-surface adhesion via sum frequency generation spectroscopy”, https://doi.org/10.1080/00218464.2022.2163894 . SFG로 매몰 계면을 관찰한 연구에서 epoxy와 특정 아크릴계 접착제의 실리콘유 배제 효과가 달랐다(공개 출판사 초록 확인). 즉 도포 직전 잔류량과 경화 후 실제 계면 잔류량이 동일하지 않을 수 있다. 일반적인 치환율 계수: not found.

제안: 코팅 전 m_j를 보존하되 후속 코팅 단계의 m_{interface,j}=p_j m_j(0≤p_j≤1인 단순 예시)를 별도로 보정한다. 새로 공급되는 오염이 없고 치환된 양의 행선지를 따로 기록한다는 가정이다. p_j는 접착제, 경화 이력, 기재별 실험 계수이며 0/1을 하드코딩하지 않는다.

## 4. (c) 발표된 수치와 계수의 지위: 물성값, 겉보기 적합값, 미확인

문헌의 제거 효율 η(0–1)를 1차 평형 0의 가설에 대입한 유효 속도는

$$k_{app}(t)=-\frac{\ln(1-\eta)}{t},\quad 0\le\eta<1.$$

이는 해당 끝점과 모델 가정에서의 **계산값**이지 독립 측정 물성이나 독립 검증된 1차 계수가 아니다. 제거량 분모는 도포 초기 질량이다. η=1에 대해 유한 k를 정할 수 없다. 측정 상한/검출한계를 알 때만 하한을 계산한다. Jeon 등의 60 °C, 1 min 데이터에 대입한 예:

| 조건 | 발표 탈지율 | k_app (s⁻¹, 유도·반올림) | 사용 한계 |
|---|---:|---:|---|
| SE-3 | 87.7% | 0.0349 | 불용 조건, 해당 레시피만 |
| SE-7 | 94.4% | 0.0480 | 동일 |
| SE-9 | 95.9% | 0.0532 | 동일 |
| SE-12 | 98.4% | 0.0689 | 동일 |
| SE-20 | 97.2% | 0.0596 | 동일 |

원 자료: https://www.mdpi.com/2076-3417/12/21/11285/xml . 해당 60 °C 군의 겉보기 범위 0.0349–0.0689 s⁻¹; 일반 산업 전체 범위가 아니다. 실제 1차 과정인지, 잔류 평형이 0인지, 끝점이 다음 세정시간으로 외삽 가능한지 검증하지 않았다. 같은 정의를 PP 실험의 7주기에서 쓰면 c_app=−ln(1−η)/7, MQ 0.138, DIRO 0.154, NaCl 0.223 cycle⁻¹이다(유도값). 주기에는 액체 교체·배액·건조가 포함되므로 10 s로 나눈 k를 연속 생산 모델의 물성치로 등록하지 않는다. 원문 https://www.nature.com/articles/s41598-025-15143-0 .

| 계수/지표 | 실제 근거와 범위 | 외삽 금지 조건 |
|---|---|---|
| SE 계면활성제 CMC | 수용성 SE-7~20: 38–315 ppm, 25 °C; Table 1 | 실제 혼합 욕조의 CMC로 간주 금지. https://doi.org/10.3390/app122111285 |
| CP | 수용성 SE-7~20: 37, 60, 89, >100 °C (1 wt%) | 기재 온도 또는 복합 세정액 최적점과 동일시 금지. 같은 URL |
| k_on, k_off 독립 측정 범위 | not found (종별·욕조·기재별 동시 공개 측정) | 기존 k_app에서 분리 유도 불가 |
| k_x, Y 및 유막 화학전환 | 화학상태 변화 관측은 Fang Fig. 7, 정량 속도/수율 범위 not found | XPS at%를 kg/m² 또는 반응률로 직접 사용 금지. https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf |
| 약한 산화층 임계값, 접착제별 p_j | not found | 산화층·코팅·접합 방식 간 공통값 금지. https://doi.org/10.1016/j.surfcoat.2012.07.096 ; https://doi.org/10.1080/00218464.2022.2163894 |
| 실리콘 108 mg/m² | Anderson 시험 투입량, 3–5일 staging; 범용 허용치 아님 | 이보다 낮으면 안전하다고 결론 금지. https://doi.org/10.1080/00218464.2010.529380 |
| 레이저 200/600 mW 근방 | Palmieri 특정 DoE 출력에서 불충분 처리/섬유노출 영역 | 다른 광학·기재·주사조건, 습식 세정 외삽 금지. https://ntrs.nasa.gov/api/citations/20200002517/downloads/20200002517.pdf |

온도·pH의 경향, 불용성, 상분리, 기재 손상, 오염별 재부착, 화학전환, 불균일 면은 각각 독립 도메인 게이트로 기록한다. 위 수치의 단위·분모·측정조건·적합/측정 여부를 metadata로 함께 저장하는 것이 권고다.

## 5. (d) 공개 매칭 쿠폰 자료, 젖음과 접착의 측정 실패

### 5.1 표면 에너지 관측 모델의 조건

이상 평활·화학 균질·평형에서 Young–Dupré의 W_A=γ_LV(1+cosθ)는 열역학적 가역 일(J/m²)이다. 코팅 경화 후 파괴인성은 단위가 같아도 같은 물리량이 아니다. 원래 일반 조사 출처 Owens & Wendt (1969), Journal of Applied Polymer Science 13, 1741–1747, https://doi.org/10.1002/app.1969.070130815 ; ISO 19403-2:2024 https://www.iso.org/standard/87262.html .

OWRK의 선형화에서 x_i=√(γ_L,i^p/γ_L,i^d), y_i=γ_L,i(1+cosθ_i)/(2√γ_L,i^d), y_i=b+a x_i, γ_S^d=b², γ_S^p=a². γ의 단위는 mJ/m²(액체 장력의 mN/m와 수치 일치), x 무차원, y,a,b는 (mJ/m²)^(1/2).

두 액체만 사용하면 a=(y₂−y₁)/(x₂−x₁)이다. 독립 y 오차 및 고정 x라는 단순 가정에서

$$u^2(a)=\frac{u^2(y_1)+u^2(y_2)}{(x_2-x_1)^2},\quad u(\gamma_S^p)\approx 2|a|u(a).$$

따라서 서로 비슷한 액체의 x를 선택하면 오차가 증폭된다. 액체 상수의 불확실성을 무시한 식이므로 최종 계측 불확도는 공분산과 액체 상수까지 포함해야 한다. a<0인 비물리적 적합을 제곱으로 감추면 안 된다. 이는 위 식의 유도와 제안이다. ISO 19403-2:2024 공개 범위의 시편 형태·화학적 균질성, 분말 제외, 적합한 시험액 요구도 참조: https://www.iso.org/standard/87262.html ; https://www.iteh.eu/catalog/standards/sist/07d2e028-2460-4475-9490-c4e1f9de0830/sist-en-iso-19403-2-2025 .

Vuckovac, M., Latikka, M., Liu, K., Huhtamäki, T., Ras, R. H. A. (2019), Soft Matter 15, 7089–7096, https://doi.org/10.1039/C9SM01221D ; https://pubmed.ncbi.nlm.nih.gov/31453607/ . 약 9 μL 방울에 대해 기준선 1 pixel 위치 오류가 150°까지 대략 ±0.5–1°, 초소수성 영역에서는 최대 ±8°에 달하는 사례를 제시한다. 이는 해당 영상 조건의 기준선 오차로 전체 기기 불확도나 모든 표면에 적용되는 규격이 아니다. 공개 계산 코드: https://zenodo.org/records/2573078 . 오차 재현 시험에는 이 코드를 이용할 수 있으나 이번 조사에서 다운로드/실행하지 않았다.

Schuster, J. M., Schvezov, C. E., Rosenberger, M. R. (2018), International Journal of Adhesion and Adhesives 87, 205–215, https://doi.org/10.1016/j.ijadhadh.2018.10.012 . PTFE·POM에 대해 물과 methylene iodide의 OWRK 계산에서 각각 SFE 17.57–17.91, 42.80–43.23 mJ/m², 보고 상대오차 각각 5.5%, 4.3% 미만(출판사 초록). 이 숫자를 오염 금속이나 코팅 쿠폰의 불확도로 전용할 수 없다.

Rudawska, A., Jacniacka, E. (2018), International Journal of Adhesion and Adhesives 82, 139–145, https://doi.org/10.1016/j.ijadhadh.2018.01.006 ; https://www.sciencedirect.com/science/article/abs/pii/S0143749618300083 . Al7075에 vOCG 방법을 적용한 연구에서 보고 확장불확도는 4.30 mJ/m²(약 9%)이며 시험액 성분 상수 차이가 주요 요인이다. 직접 원문 열기는 차단되어 검색 인덱스의 본문 발췌까지만 확인했다. 이 값은 OWRK 장비 오차의 보편치가 아니다.

### 5.2 공개 처리군 매칭의 실제 가능 범위

| 자료/서지 | 매칭 관측과 위치 | 계측과 불확도 | 검증 제한 |
|---|---|---|---|
| Kutscha 등, SAMPE 2017, NASA | Table 1 오염 투입량; Figs. 3–6, 8–9 DCB; Table 2 접착 판정; Figs. 11–12 WCA; Figs. 16–17 SFE; Table 3 관측기법 성능 | Krüss DSA100, 물/디아이오도메탄/EG; SA1001 WCA; Table 1 평균·SD. 개별 장비 교정 불확도 not found | 같은 처리군·자매 시편의 비교. 비원형 방울의 SFE 누락 및 접착 예측 상관 약함. 개별 ID 매칭·원시 좌표 not found. https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true |
| Fang 등, SAMPE 2018, NASA | Fig. 4 WCA, Table 1 XPS, Fig. 7 화학상태, Fig. 8 DCB G_Ic | goniometer ASTM D7334, DCB 패널당 3–5 쿠폰; Fig. 8 error bars. 교정 불확도·개별 수치 not found | WCA가 SFE 다액체 역산은 아님. 저/고오염 적용 방식도 다름. https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf |
| Özkanat 등, Surface and Coatings Technology 2013 | Fig. 2 fresh/aged 접촉각; 동일 전처리의 3액체 SFE와 lap shear(전체 수치 그림 번호·원시표 not found) | 장비 교정 불확도 not found | 연마/전해연마 상태 분리, 같은 개별 쿠폰 매칭 not found. https://doi.org/10.1016/j.surfcoat.2012.07.096 |
| Anderson 등, The Journal of Adhesion 2010 | Table II/III, Figs. 2–5 인장과 TDCB, 세정 회복 | 패널별 반복과 CV; 하중계 교정 not found | SFE·최종 잔류 질량 매칭 not found. 코팅 Paint A도 포함. https://ntrs.nasa.gov/api/citations/20120016452/downloads/20120016452.pdf?attachment=true |
| Jeon 등, Applied Sciences 2022 | Table 1, Figs. 1–3 제거효율, 4–5 Hogaboom, 6–7 WCA | Shimadzu AUX220 저울. 교정 불확도 not found | 실제 도막 접착 관측 not found. https://www.mdpi.com/2076-3417/12/21/11285 |
| Tsompou & Kocherbitov, Scientific Reports 2025 | Figs. 1–8 잔류량, S1/S2 등의 error bars; Fig. 9–10 별도 유리 오일 방울 | Mettler Toledo AT261, Krüss DSA100S; 개별 저울·각도 교정 불확도 not found | PP 중량과 유리 접촉각을 동일 기재 쿠폰으로 합치면 안 됨. 원시 데이터는 저자 요청 방식. https://www.nature.com/articles/s41598-025-15143-0 |

공개된 처리군별 평균 및 그래프는 있다. 그러나 **실제 동일/자매 쿠폰의 초기 부하·세정/헹굼 시간과 유량 이력·종별 최종 잔류량·다액체 SFE·접착 파괴값·장비 교정 불확도·시편 ID 원자료 전체를 갖춘 공개 세트: not found.** 특히 그림의 막대와 표의 평균을 개별 쿠폰 데이터로 복제하지 않는다. 동일 연구의 그림을 연결하더라도 처리군 ID와 표면 준비가 정확히 대응하는 경우만 사용한다.

Kutscha Table 3에서 SFE 및 WCA의 접착 성능 예측력은 제한적이며, Table 2에서는 동일 표면 처리라도 film/paste 접착제별 결과가 다르다. 일부 레이저 및 peel ply 표면은 방울 모양이 비정상이라 접촉각을 수집하지 못했다. 이는 임의 결측이 아닐 수 있으며 잘 측정된 쿠폰만 골라 회귀하면 선택 편향이 생긴다(우리의 통계적 추론). 원문 Table 2–3, Figs. 16–17 https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true .

접착 파괴 관측의 정의는 방법마다 다르다. 인장 명목응력 σ=F_max/A_d (N/mm²=MPa). Kutscha 및 Fang의 DCB에서는

$$G_{I,avg}=E/(\Delta a\,b),\qquad E=\int F\,d\delta.$$

E: 해당 균열 전진 구간 하중–변위 곡선 면적 J, Δa: 균열 전진길이 m, b: 쿠폰 폭 m, G: J/m². 출처 두 연구의 Eq. (1): https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true ; https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf . DCB 수정 구성을 정규 표준 전체와 동일하게 취급하지 않는다. 응력 MPa와 파괴에너지 J/m²를 하나의 합격 점수로 합성하지 않는다. 도막 pull-off의 공식 범위 ASTM D4541 https://store.astm.org/standards/d4541 .

### 5.3 재현성 실패와 합격 분류

정식 독립 연구기관 간 동일 금속/동일 세정/동일 코팅 레시피를 복제하여 잔류 및 접착 모델을 반증한 논문: not found. 위 자료는 각각 직접 반례, 조건별 무효 결과 또는 계측 오차 연구이며 엄밀한 replication failure라고 포장하지 않는다.

반복 액적의 수 n_drop, 독립 쿠폰 n_coupon, 독립 욕조 n_bath, 독립 생산일 n_day를 분리한다. 한 쿠폰에서 10방울을 찍었다고 독립 생산 시편 10개가 되는 것은 아니다. 예를 들어 관측치 y를 y_bcd=μ+B_b+C_bc+ε_bcd(욕조 효과 B, 쿠폰 효과 C, 액적 오차 ε)로 구분하는 계층 모델을 제안한다. 공정 반복성/계측 반복성의 구분은 JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E 및 Anderson의 패널 집계 설계 https://ntrs.nasa.gov/api/citations/20120016452/downloads/20120016452.pdf?attachment=true 를 참고한다.

품질 선별에서는 다음 두 실패율을 따로 계산한다(제안).

$$FNR=\frac{N(\text{예측합격, 실제불합격})}{N(\text{실제불합격})},\quad FPR=\frac{N(\text{예측불합격, 실제합격})}{N(\text{실제합격})}.$$

분모 0인 경우 N/A. 실제 상태는 독립 접착 시험 및 파괴모드 계약으로 정의한다. 접촉각을 정답으로 다시 사용하지 않는다. Palmieri Fig. 7의 불필요한 재처리 가능성은 false reject/FPR의 산업적 중요성을 보여준다. https://ntrs.nasa.gov/api/citations/20200002517/downloads/20200002517.pdf . FNR와 FPR의 범용 산업 허용값: not found.

## 6. (e) 반증을 위한 홀드아웃: 공개 도전 사례와 신규 블라인드 계약

### 6.1 공개 데이터에 대한 소급 반증 C1 — 온도 단조 모델

Jeon(2022) Fig. 3, §3의 70 °C와 80 °C 1분 결과를 이용한다. 동일 조성/기재/유압유/침지 레시피로 보고된 처리군이다. 각 시편 실제 초기 질량, 물의 후속 헹굼부피, 개별 측정 불확도는 not found. 출처 https://www.mdpi.com/2076-3417/12/21/11285/xml .

70 °C 결과만으로 k_app를 정했다고 가정하는 제한된 모형에서 80 °C로 바꿔도 k를 일정하게 놓은 예측은 70 °C 효율과 같다. 양의 E_a 단조 모델은 그보다 더 큰 효율을 예측해야 한다. 아래 표는 그 구조적 단조 경계와 실제 관측의 비교다(소급 계산이며 새로운 블라인드 시험 아님).

| SE | 70 °C에서 보정한 효율(%) | 80 °C 단조모델 최소 예측(%) | 공개 80 °C 실측(%) | 예측 최소 과대오차(pp) |
|---|---:|---:|---:|---:|
| SE-3 | 91.9 | 91.9 | 88.2 | 3.7 |
| SE-7 | 95.1 | 95.1 | 93.7 | 1.4 |
| SE-9 | 96.5 | 96.5 | 95.1 | 1.4 |

출처 동일 논문 Fig. 3 및 본문. 1 pp=효율 백분율의 1 percentage point. 오차는 최소 예측−실측이고 잔류량 기준으로는 반대 부호다. 세 조합은 방향이 다르다는 도전 사례이다. 원자료와 불확도가 없으므로 통계적 유의성, 사전 합격 판정, 특정 k(T) 추정값은 not found. 100% 보고점은 로그 계산에서 제외한다. 이미 결과를 확인한 본 보고서 작성자가 이 사례의 진정한 사전 등록 허용오차를 주장할 수 없다.

### 6.2 신규 홀드아웃 C2 — 세정 온도 상승, 오염종 교차 및 재오염을 동시에 분리하는 계약

목표는 모델이 온도와 유틸리티에 대해 언제 잘못된 조치를 추천하는지 보는 것이다. 다음 수치는 **새 실험 계획을 구체화하기 위해 본 보고서가 제안한 예시**이며 문헌 기반 안전 공정 레시피, 현장 합격값이 아니다. 실행 전 기재·세정제 호환성, 설비의 안전 운전 영역, 폐액 처리를 확인하고 고정한다. 근거 동기는 Jeon의 온도 반례, Kutscha의 witness 편차, Anderson의 비동등 접착 응답이다. https://doi.org/10.3390/app122111285 ; https://ntrs.nasa.gov/citations/20170006189 ; https://doi.org/10.1080/00218464.2010.529380 .

| 항목 | 실험 전에 동결할 계약(제안) |
|---|---|
| 기재·면적 | 동일 강재 로트, 코팅측 노출 면적 A=0.0100 m²의 평판 쿠폰. 기재/표면처리 ID, 실측 면적 및 거칠기 기록 |
| 오염 | 같은 로트의 유압유 및 실리콘 방형제를 별도 군으로 사용. 초기 목표 100 mg/m², 실제 m₀를 각 군의 독립 자매 쿠폰 추출로 측정. 혼합 오염은 별도 외삽 시험 |
| 보정 | 새 욕조에서 40/60/70 °C 등 선택된 허용 조건, 시간 15/30/60 s의 별도 쿠폰으로 제거·평형 계수 보정. 80 °C 검증군 결과 접근 금지 |
| 검증 입력 이력 | 0–30 s 70 °C, 30–60 s 80 °C(실제 계측 온도 이력 사용, 두 욕조 또는 전이온도 계측), 동일 지정 세정제 조성/활성 농도와 처리 방식. 60–90 s 헹굼 신수 4 L/min, 총 2 L; 순환수 별도. 90–150 s 건조, 150–210 s 대기 |
| 재오염 팔 | 각 동일 입력 이력에서 새 욕조 대 오염 부하가 독립 계측된 욕조 또는 지정된 오염 접촉 후 대기. C_b(t) 또는 실제 접촉 면 부하 입력; m_eq의 동일값 강제 금지 |
| 시간·부피 | 각 단계 실제 s, m³/part와 L/m² 기록. 예시 신수 2 L / 0.0100 m²=200 L/m². 공장 틱은 내부 공정 경계에서 분할 |
| 관측 | 30/60/90/210 s의 독립 자매 쿠폰 잔류 면밀도 mg/m²(종별), 기재 질량변화, 세정액 잔사, 물·제2시험액 접촉각 °, SFE mJ/m²(유효할 때만) |
| 후속 품질 | 같은 처리군의 자매 쿠폰에 지정 에폭시 도막 두께 및 경화 이력, pull-off MPa와 파괴 모드. 별도 내환경 시험이 필요하면 동일 판정 계약에 추가 |
| 독립성 | 보정과 검증의 원료·날짜·욕조·쿠폰 ID 구분. 실험 담당자가 검증 결과와 무작위 ID 대응표를 별도로 보관. 모델 버전·입력·예측 파일과 판정 계약 hash를 저장 후 공개 |
| 반복 | 욕조 간 반복과 쿠폰 간 반복을 포함하도록 사전 설계; 예시 최소 3개의 독립 욕조/조건부터 불확도·검정력 검토. 이 수치는 규격 요구나 충분 표본수의 보장이 아님 |

실제 80 °C는 안전상 불가능하다면 다른 허용 온도로 변경하고 **검증 결과를 보기 전에** 계약을 새로 동결한다. 연구에서 측정된 결과가 없는 이 신규 사례의 실제 k, 예측 숫자, 검증 결과는 not found. 모델 작성자와 평가자를 분리하는 것이 설계의 핵심이다.

예측의 구체화(계산 예제, 가상 계수): m₀=100 mg/m², m_eq=0, k_70=0.04 s⁻¹, k_80=0.03 s⁻¹, 헹굼 중 추가 유막 제거 없음, 대기 중 재오염 없음이라고만 가정하면

$$\hat m_{60}=100e^{-(0.04\times30+0.03\times30)}\approx12.25\ \mathrm{mg/m^2}.$$

대기까지 같은 가정에서는 예측 m_210=12.25 mg/m². 단조 k_80≥0.04를 강제한 모델은 m_60≤100e^(−2.4)≈9.07 mg/m²를 예측한다. 즉 실제 관측 없이도 모형 구조에 의해 최소 약 3.18 mg/m² 차이가 생길 수 있다는 예시다. 실제 검증용 예측은 가상 계수 대신 독립 보정 실험으로 동결한 계수를 이용한다. 80 °C를 학습하지 않은 격자 모델은 영역 밖 판정으로 예측 보류할 수도 있다. 강제 외삽 모델의 결과와 이를 같은 성공률로 집계하지 않는다.

### 6.3 합격 오차는 결과 이전에 결정한다

권고하는 평가 정의(제안, 일반 불확도/검증 원칙 출처 https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.6028/NIST.IR.8298 ):

$$e_i=\hat y_i-y_i,\quad RMSE=\sqrt{\sum_{i=1}^{N} e_i^2/N},\quad U_e=k_{cov}\sqrt{u_{pred}^2+u_{obs}^2-2\,cov(\hat y,y)}.$$

N은 독립 검증 관측 단위 수(단위별 집계). e 및 RMSE와 u, U는 각각 mg/m², degree, mJ/m², MPa, J/m² 등 해당 물리량의 단위. k_cov는 명시된 포함인자이며 제거율 k와 다르다. 독립일 때만 공분산 항을 0으로 한다. 기준선/저울/시험액/부하의 계측 불확도 및 모델 파라미터 추정 불확도를 포함한다.

사전 허용 오차 T_y는 최종 부품의 품질 요구에서 역배분한 최대 모델 오차로 둔다. 실제 표면 오염과 접착의 허용값은 not found; 품질 담당자가 정해야 한다. 예시로 m 허용 오차 T_m=5 mg/m²가 공정 의사결정에 적합하다고 **별도로 승인받았다고 가정**하면 |e|+U_e≤5에서 합격, |e|−U_e>5에서 불합격, 그 사이 불확정이다. 이 숫자는 문헌 한계가 아니다. 임계 근처 허위 합격이 특히 중요한 경우 FNR의 신뢰 상한을 별도로 사전 제한한다.

무효 결과에 대한 등가성 주장도 사전 허용 차이 δ를 정해야 한다. 예컨대 오염군−대조군의 성능 차이 Δ의 신뢰구간이 [−δ,+δ]에 완전히 들어갈 때만 실용적 등가성으로 판정하도록 제안한다. p>0.05 또는 신뢰구간이 0을 포함한다는 것만으로 등가성이라 하지 않는다. 실제 δ, 목표 검정력, 허용 불량률: not found. 이는 수학적 판정 제안이다.

계측 불능(비원형 방울, 검출한계, 미확인 종, 파괴모드 불명), 입력 영역 밖, 계측 불확도가 큰 경우는 명시적으로 inconclusive 또는 out-of-domain. 유효 예측 커버리지 N_valid/N_requested 및 보류 이유를 보고한다. RMSE만 계산하면서 이 사례들을 조용히 제외하지 않는다. 결과를 본 뒤 k, 임계값, 관측 모델 또는 tolerance를 바꾸면 그 데이터는 다음 보정 집합으로 이동하고 새로운 독립 검증을 실시한다.

## 7. 공통 엔진의 실패 우선 구현 규칙(제안)

공통 물리 엔진의 단위·물리 시간·면 역할·상태 저장/복원이라는 기존 구조는 유지하고 다음의 실패 상태를 추가한다.

- State: species_id, mobile_or_bound, m_kg_m2, transformed_species, coverage_or_zone, damage_depth_m 또는 별도 단위 지표, last_clean/rinse/dry/coat time, bath_id.
- Observation: 실제 probe liquid·방법·위치·검출한계·반복 수준, 값과 불확도, observed/censored/invalid, failure_mode, test_geometry. 물 접촉각을 m이나 SFE와 동일 필드로 저장하지 않는다.
- Calibration: 계수별 source URL, 원문 식·그림/표, 조성 및 조건의 유효범위, measured/fitted/derived/assumed/not found 구분, 공분산, 동결 version.
- Policy: 계면활성제 상전이, 열 및 손상 조건, 유량/헹굼·욕조 부하, 대기/이송 등 계측 범위를 넘어가면 경고 또는 예측 보류. 최대 출력/최고 온도/최대 물 사용량이 항상 최적이라는 비용 최적화 제약을 두지 않는다.

반증 테스트의 최소 세트: (1) k=0, 재부착 입력 양수인 경우 오염 증가, (2) k_x>0이고 제거율 0일 때 위해성 오염 감소와 원소 보존 양립, (3) 동일 총량이나 다른 종에서 다른 접착 결과 허용, (4) 높은 SFE이나 약한 층의 파괴로 품질 저하, (5) 같은 물 사용량이라도 유출농도와 헹굼 방식이 다르면 잔류 차이, (6) 70→80 °C의 비단조 응답 허용, (7) 비원형 방울을 숫자 0으로 저장하지 않음, (8) 입력 이력 분할 및 저장·복원 동일성. 이것은 수치 구현 시험이며 물리 정확도 인증이 아니다.

관련 반례 근거: https://doi.org/10.1111/j.1745-4530.2009.00527.x ; https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf ; https://doi.org/10.1080/00218464.2019.1598393 ; https://doi.org/10.1016/j.surfcoat.2012.07.096 ; https://doi.org/10.1038/s41598-025-15143-0 ; https://doi.org/10.3390/app122111285 ; https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true .

적용 순서: 먼저 기존 M126 모델의 구조적 검증과 유효 범위 강제를 수행한다. 직접 측정된 종별 제거율이 있는 영역만 승인한다. 별도 측정 없이 전환/손상 상태까지 복잡한 식으로 확장해 계수를 모두 적합시키는 것은 오히려 식별성을 떨어뜨릴 수 있으므로 해당 현상이 관찰되거나 의사결정에 중요할 때만 추가한다. 물리 모델의 채택과 성능 승인 및 공정 최적화 사용 승인은 각각 다른 판정으로 둔다.

## 8. 조사 한계

기존 webgpt.md를 GitHub 플러그인으로 읽고 기존 근거와 중복을 최소화했다. 새 주요 자료는 Jeon 2022, Tsompou & Kocherbitov 2025, Anderson 2010, Kutscha 2017, Fang 및 Palmieri 2018, Özkanat 2013, Akiyama/Akaike 계열 및 접촉각 불확도 연구다. NASA 공개 PDF의 본문과 표·그림 설명을 확인하고 스크린샷도 요청했다. Fang의 Fig. 7 화면은 직접 확인했지만 여러 PDF 페이지의 스크린샷은 cache miss였으므로 그래프 막대의 근사 좌표를 정확한 원시 수치로 인용하지 않았다. MDPI 직접 열기 및 일부 출판사 전문 열기는 접근 오류가 발생해 검색 인덱스의 원문 발췌, 서지 및 공개 초록으로 확인한 부분을 각각 표시했다. 개별 시편 raw 데이터, 전체 계측 교정 불확도, 공통 k 범위, 정식 독립 재현 실패 사례, 실제 신규 홀드아웃 결과는 not found. 실험을 수행하거나 데이터의 재적합·유의성 재검정을 수행한 것은 아니다. 새로운 상태 변수와 C2 조건·수치는 반증용 설계 선택으로서 사용자 승인 또는 물리 검증을 받은 값이 아니다.

## 9. 최종 대응표 — 이 관점이 우리 사례에서 바꾸는 것

| 우리 사례에서 바꿀 사항 | 반대 증거/실패 조건의 출처 URL |
|---|---|
| M126-C01. 초기량을 목표 분사량 대신 실측으로 등록, witness 편차 별도 관리 | Kutscha Table 1 https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true |
| M126-C02. 단조 Arrhenius/최고 온도 탐색 금지, 조성별 유효영역 및 계면활성제 실제 상상태 기록 | Jeon Fig. 2–3, Table 1 https://doi.org/10.3390/app122111285 |
| M126-C03. 수질·pH·온도·액체 교체 횟수를 분리하고 물 사용량만으로 제거율 예측하지 않음 | Tsompou & Kocherbitov Fig. 1–10 https://doi.org/10.1038/s41598-025-15143-0 |
| M126-C04. 재침착과 탈착의 식별 가능한 계측, 동일 총량 안의 종별 보존 | Jurado Alameda 등 https://doi.org/10.1111/j.1745-4530.2009.00527.x ; Becker 등 https://doi.org/10.1177/0263617416645110 |
| M126-C05. 화학전환을 제거와 분리하고 XPS at%를 질량으로 오인하지 않음 | Fang Table 1, Fig. 7–8 https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf |
| M126-C06. 강한 표면 처리가 일으키는 기재 손상과 적용 영역을 상태로 등록 | Palmieri SAMPE 2018 https://ntrs.nasa.gov/api/citations/20200002517/downloads/20200002517.pdf |
| M126-C07. SFE 상승이나 작은 접촉각을 접착 합격의 충분조건으로 사용하지 않음. 산화층 응집파괴·대기이력 고려 | Özkanat 등 https://doi.org/10.1016/j.surfcoat.2012.07.096 ; Kutscha Table 3 https://ntrs.nasa.gov/api/citations/20170006189/downloads/20170006189.pdf?attachment=true |
| M126-C08. 오염종/기재/접착제별 둔감·민감 조건 모두 유지, 무효 결과와 등가성 구별 | Anderson Table II–III https://doi.org/10.1080/00218464.2010.529380 ; Akiyama 등 https://doi.org/10.1080/00218464.2019.1598393 |
| M126-C09. 코팅 직전 잔류와 경화 후 매몰계면 잔류를 구별 | Akaike & Akiyama https://doi.org/10.1080/00218464.2022.2163894 |
| M126-C10. 각도·SFE 계측 불능/불확도를 결과 상태로 유지, 시험액/광학 기준선 검증 | Vuckovac https://doi.org/10.1039/C9SM01221D ; Schuster https://doi.org/10.1016/j.ijadhadh.2018.10.012 ; Rudawska https://doi.org/10.1016/j.ijadhadh.2018.01.006 ; ISO https://www.iso.org/standard/87262.html |
| M126-C11. 강도·파괴에너지·파괴모드 별도 관측, 자매 쿠폰 매칭 수준 명시 | Anderson https://ntrs.nasa.gov/api/citations/20120016452/downloads/20120016452.pdf?attachment=true ; Fang https://ntrs.nasa.gov/api/citations/20200002519/downloads/20200002519.pdf |
| M126-C12. 온도 단조 경계 소급 반증 C1, 새로운 독립 홀드아웃 C2, 사전 허용오차 및 보류율 보고 | Jeon https://doi.org/10.3390/app122111285 ; GUM https://doi.org/10.59161/JCGM100-2008E ; NIST 검증 참고 https://doi.org/10.6028/NIST.IR.8298 |
