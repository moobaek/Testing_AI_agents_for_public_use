---
id: M128-webgpt-data
question_id: M128
domain: manufacturing-processes
source: webgpt-data
title: 도장 층간 플래시오프·세팅의 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_FLASH_A,SENSOR_PAINT_FLASH_B,SENSOR_PAINT_SETTING 행의 공정 모델·실측 연결 한계
---
# M128 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M128 연구 보고서 — 후속 도포·본소성 직전 잔류 용제량: 재사용 가능한 실험 증거와 검증 자산

조사일: 2026-11-29. 대상: 자동차 및 금속 도장, 수지 코팅, 배터리 습식 전극의 중간 건조(flash-off). 관점: 공개 데이터, 벤치마크, 소스 코드, 재현 패키지. 기존 종합 보고서의 모델 문헌을 반복 나열하지 않고, 실제 검증 자산의 확보·사용 가능 여부를 중심으로 판단한다.

## 0. 요약 및 조사 범위

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md 를 GitHub 플러그인으로 읽었다(조사 당시 blob SHA 17884448560d6747f7c71ee4c480359a1440d33a). 기존 보고서에서 제안한 PVA–물 Okazaki 실험, 자동차 Domnick 실험, Bryntesen NMP 전극 사례 및 표준의 상세 설명을 재작성하지 않는다. 이번에는 별도의 원시 시계열, 시험 조건별 도막 관측값, 품질 관련 보조 자료 및 실행 가능한 공개 수치 도구를 추가한다.

**결론: 하나의 공개 벤치마크가 전체 문제를 검증하지 않는다.** 다음 네 층을 독립적으로 검증한다.

- V0 수치 구현: FiPy 해석해 비교, 질량 보존, 스텝 세분화.
- V1 증발·표층의 기작 검증: Edinburgh의 PVA–물 중량감소 TSV 6개(재사용 권한 확인). RH를 바꾸어도 후기 증발 속도가 크게 변하지 않는 반례가 핵심이다. https://doi.org/10.7488/ds/3790 ; https://doi.org/10.1103/PhysRevLett.131.248102
- V2 재료/설비 이동 검증: KIT의 두께별 전극 질량·온도 곡선과 99% 제거 시각 표. Warwick 파일럿 원기록은 별도 공정 입출력 비교에 활용하되 습윤 로딩 누락을 명시한다. https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1016/j.dib.2021.107720
- V3 후속 품질 검증: 층간 pull-off 파괴 위치·강도, 전극 바인더 이동·접착력을 잔류 용제 모델과 분리한다. https://doi.org/10.1002/ente.202400057 ; https://www.diva-portal.org/smash/get/diva2%3A1218465/FULLTEXT01.pdf

채택할 축약형은 기막 저항 + 농도 의존 내부 저항의 보존형 시간 적분이다. 두께별 후기 건조 지연을 놓치면 내부 수송 모델로 승격한다. 그러나 잔류량과 층간 접착/핀홀을 동일 쿠폰 ID로 연결한 완전한 공개 파일, 재료 일반의 계수 및 범용 허용치, 독립적으로 실행해 얻은 우리 모델의 정확도는 **not found**. 이번 조사는 자산 목록과 사전 검증 설계를 제공하는 단계이며 수치 실행 또는 합격 인증을 수행하지 않았다.

판정 표기: **확립** = 보존법칙 또는 명시된 실험 조건의 관측; **관행** = 문서화된 시험·재현 절차; **제한/논쟁** = 일반화가 보장되지 않는 기작·모델·보고 결과; **제안** = 이번 조사에서 설계한 계약/가설. not found는 이번 검색에서 확인되지 않았음을 의미한다. 공개 열람과 데이터 재배포 허가는 구별한다.

조사 방법: 일반 웹 검색으로 Edinburgh DataShare, 학술지·대학 저장소, PubMed/PMC, Zenodo, GitHub, NIST 문서 및 PyPI 검색. 원문 HTML 및 PDF 텍스트의 계측 절·표·그림 설명을 확인했다. PDF 페이지 스크린샷 조회는 캐시 오류로 실패했으며 그림의 픽셀 판독 및 원시 ZIP/TSV의 개별 행 다운로드·검산은 하지 않았다. 따라서 원자료의 크기는 저장소 표기, 행수·SHA-256·결측률은 직접 확인되지 않으면 not found로 구별한다. Zenodo 10893349 직접 열람은 429로 실패하여 검색에 노출된 저장소 메타데이터와 논문 데이터 가용성 절을 교차 확인했다. 자료 라이선스가 불명확하면 링크·자체 계산값만 등록하고 원파일 재배포는 보류한다.

## 1. (a) 데이터셋에 공통 적용할 공정 경계와 관측 계약

제안: 도포 완료 직후 실제로 부품에 남은 습윤 질량을 t=0으로 둔다. 후속 코트 접촉 또는 본소성 시작 직전 t_f를 종료로 둔다. 다중 구역을 통과할 경우 구역별 실제 공기·부품 온도, 공기 유속, 분압 또는 습도 및 실제 체류시간을 시간축에 기록한다. 다음 공정에 잔류 질량과 온도를 넘기며 고형분 손실·경화 반응·기판 흡수가 없는 경우에만 아래의 단순 질량 해석을 사용한다. 계측 근거: Kumberg et al. §2.2의 중량·온도 계측 https://publikationen.bibliothek.kit.edu/1000131339/109150617 ; Warwick 실험 기록 https://doi.org/10.1016/j.dib.2021.107720 .

| 필드 | 단위 | 측정/공개 자료에서 읽을 위치 | 부적절한 대체값 |
|---|---|---|---|
| A, L, h_0 | m², m, m(표기는 µm 가능) | 실제 코팅 노출 면적, 흐름 방향 길이, 습도막 다점 측정; ASTM D4414 https://store.astm.org/standards/d4414 | 코팅기 comma-bar gap = 실측 습도막 두께라는 가정 |
| m_bare, m_0, m_p | kg | 공기판, 습윤 코팅 순질량, 별도 비휘발분 시험 ASTM D2369 https://store.astm.org/d2369-24.html ; KIT §2.2 https://doi.org/10.1002/ente.202100013 | 말단 평형 질량을 절대 건조 고형분으로 간주 |
| w_i, M_i, p_sat,i(T) | kg/kg, kg/mol, Pa | 초기 배합/성분별 시험; 순수 물성 DB의 원출처와 유효 온도 보존 https://chemicals.readthedocs.io/_modules/chemicals/vapor_pressure.html | 휘발성 순위만으로 고분자 내부 확산을 추정 |
| u(t), T_air(t), T_f(t), Q(t) | m/s, K, K, m³/s | 부품 위치의 국소 유동, 공급·배기·순환 유량, 부품 열전대 및 건조기 로그; KIT와 Warwick https://doi.org/10.1002/ente.202000889 ; https://doi.org/10.1016/j.dib.2021.107720 | 노즐 설정값을 국소 표면 유속으로 동일시 |
| RH(t), p_g,i(t), P | %, Pa, Pa | 물의 RH/T 또는 이슬점, 유기용제 분압은 개별 계측; Edinburgh 실험의 외부 RH/T 확인 https://arxiv.org/pdf/2211.16954 | 유기용제 농도를 물 RH로 대체 |
| t_f | s | 도포·이동·정지·다음 공정 시계열; 정상 일정 이송에 한해 길이/속도 | nominal dwell을 고정 입력 |
| m(t) 및 성분별 잔류 | kg | 저울 연속 기록, 공시편·흡착 보정; 성분별 관측은 GC 등 별도 시험 | 다성분 전체 질량 하나로 모든 성분 잔류값을 확정 |
| defect 및 failure locus | 개/m², MPa, N/m, 등급, % | 영상 검사 면적과 파괴 위치를 포함; pull-off 및 박리 시험은 별개 https://www.diva-portal.org/smash/get/diva2%3A1218465/FULLTEXT01.pdf ; https://doi.org/10.1002/ente.202400057 | 기판-프라이머 박리를 층간 박리로 레이블링 |

정의(질량수지에서 유도): \(m_p\)는 건조 고형분, \(m_i\)는 성분 i의 잔류 질량, \(m_s=\sum_i m_i\), 단위 kg. 초기 균일막이면 \(m_0=\rho_{\rm wet}Ah_0\), \(m_{i,0}=w_i m_0\). 실측 순질량이 있으면 그 값을 우선한다. 전체 용제량은 \(m_s(t)=m_{\rm coupon}(t)-m_{\rm bare}-m_p\).

$$
q_s=\frac{m_s}{A}\ [\mathrm{kg/m^2}],\quad
X_s=\frac{m_s}{m_p}\ [\mathrm{kg/kg}],\quad
R_s=\frac{100m_s}{m_s(0)}\ [\%].
$$

\(1000q_s\)는 g/m². \(X_s\)와 현재 습윤 질량분율 \(m_s/(m_p+m_s)\) 및 초기 대비 잔류율은 분모가 다르다. 초기 용제량 0이면 R_s는 정의하지 않는다. 평형 잔류 \(X_{\rm eq}\)를 반영한 99% 제거는 \(X(t)-X_{\rm eq}\le 0.01(X_0-X_{\rm eq})\)로 정의한다. KIT Table 6의 종료점은 이 유형의 평형 대비 제거율이므로 단순 \(X=0\)과 혼용하지 않는다. https://doi.org/10.1002/ente.202100013

Edinburgh 데이터는 저장조에 연결된 열린 모세관의 누적 중량감소이므로 위 유한 도막의 잔류분율을 직접 산출할 수 없다. 저장조 질량이 포함된 경계와 유한 부품의 경계를 구별해야 한다. https://arxiv.org/pdf/2211.16954

## 2. (b) 실험을 가르는 최소 모델과 수치 벤치마크

### 2.1 표면 증발과 내부 전달

기존 M128 모델을 데이터에 연결하는 최소 인터페이스를 아래와 같이 제안한다. 순수 포화증기압과 고분자 용액의 활성도를 분리한 기막 형태는 Huisman et al. (2023) Eq.(1) 및 그 다음 단락, 유효 내부 확산·흡수에 대한 Hennessy, Ferretti, Cabral, Matar (2017), Journal of Colloid and Interface Science 488, 61–71 참고. https://doi.org/10.1103/PhysRevLett.131.248102 ; https://doi.org/10.1016/j.jcis.2016.10.074

$$
p_i^*=a_i(C_{s,i},T_f)p_{{\rm sat},i}(T_f),\quad
c_i^*=\frac{M_i p_i^*}{R_gT_f},\quad
J_i=k_{g,i}(c_i^*-c_{g,i}).
$$

\(a_i\): 활성도(무차원), \(C_{s,i}\): 표면 도막 내 용제 농도 kg/m³, \(T_f\): 막 온도 K, \(M_i\): kg/mol, \(R_g\): J/(mol K), \(c_i^*,c_{g,i}\): 동일 농도 기준의 기상 계면·주변 농도 kg/m³, \(k_{g,i}\): m/s, \(J_i\): kg/(m² s). 희박 이상기체 근사이며 기상 온도차·비이상성·강한 Stefan 흐름은 별도 검토. 물에서 동일 온도라면 \(c_g/c_{\rm sat}=RH/100\).

**축약 모델 A**(제안): 내부 대표 농도 \(C_b\)와 표면 \(C_s\)를 구분한다.

$$
J_i=\frac{D_{{\rm eff},i}}{\ell}(C_{b,i}-C_{s,i})
=k_{g,i}\{c_i^*(C_{s,i},T_f)-c_{g,i}\}.
$$

선형 분배 \(c^*=HC_s\) 가정에서 위 연립식을 풀면

$$
J_i=\frac{C_{b,i}-c_{g,i}/H_i}{\ell/D_{{\rm eff},i}+1/(H_i k_{g,i})}.
$$

\(H_i\)는 기상/액상 농도비, \(\ell\)은 내부 유효 전달거리[m], \(D_{\rm eff}\)[m²/s], 분모[s/m]. \(\ell/D_{\rm eff}\)만 관측됐다면 실제 피부층 두께와 물성을 각각 알아냈다고 주장하지 않는다. Hennessy et al.은 확산계수·외부 전달계수를 분리할 수 있는 점근식을 다룬다. 단 실제 화학계(알루미늄염·글리세롤·물)의 자료만 검증됐으며 도료 공통 계수는 not found. https://pubmed.ncbi.nlm.nih.gov/27821340/

다공질 전극에서는 액체 모세관 이동과 기공 기상 확산을 구분하는 이동 건조전선 후보를 둔다. Kumberg et al. (2021) §3, Fig.3은 전선이 표면에서 안으로 후퇴하면 전달저항을 추가하는 접근이다. \(D_{g,\rm eff}\)는 기공 기상 유효 확산계수로 고분자 용매 상호확산계수와 다르다. 다음은 개념을 단순화한 **제안식**:

$$
J=\frac{c^*(T_f)-c_g}{1/k_g+s(t)/D_{g,\rm eff}},\qquad 0\le s\le h
$$

\(s\)[m]는 기공 내 증발전선 깊이. 전선이 없으면 s=0. 이 식으로 관측된 국소 기공 위치를 정확히 재현한다는 근거는 없다. https://doi.org/10.1002/ente.202100013

막 온도 및 환기 수지는 동시 계산한다(제안, 에너지·질량 보존 유도). 면적당 열용량 \(C_A\)[J/(m² K)], 외부 열전달계수 \(h_T\)[W/(m² K)], 공급 열유속 \(q_{\rm aux}\)[W/m²], 증발잠열 \(L_i\)[J/kg]:

$$
C_A\dot T_f=h_T(T_{\rm air}-T_f)+q_{\rm aux}-\sum_i L_iJ_i,\quad
V_g\dot c_{g,i}=\sum_{\rm parts} A J_i+Q(c_{in,i}-c_{g,i}).
$$

\(V_g\)[m³], \(Q\)[m³/s], \(c\)[kg/m³]. 기체 혼합·일정 체적을 가정한다. 명목 팬 전력[W]만으로 \(k_g\)를 유일하게 산출하지 말고 실제 유속/기체 농도 및 독립 계수와 연결한다. KIT의 양면 가열/분류 및 계수 측정은 https://doi.org/10.1002/ente.202000889 에서 확인할 수 있다.

### 2.2 이산시간 검증 및 비교 기준

$$
m_i^{n+1}=m_i^n-A\int_{t_n}^{t_{n+1}}J_i(t)\,dt.
$$

스텝 내 구역 변경, 정지, 팬 제어를 이벤트 시각에 분할하고 감소량을 기상 수지와 잠열에 동일하게 적용한다. 유출이 잔류량보다 큰 경우 양수 보존 적분으로 처리한다. 주위 기체 농도가 더 높을 때의 역유입은 응축/흡수 모델 또는 범위 밖 플래그로 다룬다.

수치 기준 S0(직접 유도): 한쪽 노출, 고정 두께 \(h\), 일정 \(D\), 초기 균일, 기판 무플럭스, 표면 농도 일정일 때

$$
\frac{m_s(t)-m_{\rm eq}}{m_s(0)-m_{\rm eq}}
=\frac{8}{\pi^2}\sum_{r=0}^{\infty}
\frac{\exp[-(2r+1)^2\pi^2 Dt/(4h^2)]}{(2r+1)^2}.
$$

\(t\)[s], \(h\)[m], \(D\)[m²/s], \(m_{\rm eq}\)[kg]. 이 식은 상수계수 확산 방정식의 혼합 경계 고유함수 해이며, 도막 수축·활성도 저하의 실제 검증 데이터는 아니다. FiPy의 독립 1D 확산 해석해 예제를 활용하여 구현을 이중 점검한다. https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html

기작 진단은 \(Bi_m=Hk_gh/D\) 및 \(Fo=Dt/h^2\)를 기록한다(무차원 정의). Bi_m이 큰 경우 내부 농도 구배를 무시하지 않으며, 수치 임계값은 재료별 검증 전에는 경험적 가설로만 둔다. 양쪽 경계가 변하면 동일 계수로 임의 재피팅하지 않는다.

**추가 반례 벤치마크 S1:** Huisman et al. (2023) Eq.(2)–(3)의 후기 누적 감소량은 \(m_{\rm lost}(t)\sim B\sqrt{t}\)이고 \(J\sim B/(2A\sqrt{t})\)이다. \(B\)[kg/s^0.5]. 초기에는 \(m_{\rm lost}(t)\sim A k_g c_{\rm sat}(1-a_e)t\)로 비교한다. 이 식은 저장조가 유지되는 모세관의 제한적 점근법이며, 유한 도막에 무한히 적용하면 질량 보존을 위반할 수 있다. 2025년 Huisman, Poon, Warren, Titmuss, Marenduzzo, Soft Matter 21, 1508–1515의 phase-field 연구도 확산 제한 구간의 \(t^{-1/2}\) 스케일을 다루었다. 시뮬레이션 결과와 새 실측을 구별한다. https://doi.org/10.1103/PhysRevLett.131.248102 ; https://doi.org/10.1039/D4SM01215A

## 3. (c) 신규 계수·작동영역 증거

아래는 해당 연구의 시험값 또는 추정값이며 보편적인 생산 범위가 아니다. 독립적으로 측정한 값, 건조 결과에서 역추정한 값, 모델 내부값을 다른 종류로 저장한다.

| 출처/측정조건 | 값 | 분류·사용 제한 |
|---|---|---|
| Huisman et al. 2023, PVA 1 wt%, 99% 가수분해, 분자량 146k–186k, Fig.1의 T=291 K; Eq.(2) 근방 | \(D_0\approx16\ \mathrm{\mu m^2/s}=1.6\times10^{-11}\ \mathrm{m^2/s}\) | 고분자 코일의 추정 확산계수(수력학적 크기 기반), 용제 자체의 확산계수로 복사 금지. https://arxiv.org/pdf/2211.16954 |
| Kumberg et al. 2021, Table 5, 건조기 80°C, 하부 가열판 50°C | 상부 열전달계수 39.3–52.2 W/(m² K), 초기 건조율 0.89–1.14 g/(m² s), 정상상태 막 온도 31.4–32.3°C | 회귀·실험으로 산정한 열전달과 건조율. k_g[m/s]가 아님. https://publikationen.bibliothek.kit.edu/1000131339/109150617 |
| 동일 연구 Table 3 | 건조 면적 로딩 72±5, 160±12, 201±1, 278±10 g/m²; 건조막 83±5, 176±13, 220±1, 299±16 µm; 공극률 0.584, 0.575, 0.570, 0.562 | 건조 두께와 습윤 두께 구분. ±는 원문 각주상 반복시험의 편차; 별도 막 내 위치 표준편차 5,13,18,24 µm. https://doi.org/10.1002/ente.202100013 |
| Burger et al. 2024 Table 2, 흑연 수성 슬러리 | 건조율 0.75,3,6 g/(m² s), 열전달 35 W/(m² K), 막 온도 각각 27.6–31.7,49.9–51.4,62.7–63.4°C; 이슬점 -1–14°C | 고정 열전달에서 온도/이슬점으로 달성된 조건. 다른 재료, 유기용제에 그대로 이식하지 않음. https://doi.org/10.1002/ente.202400057 |
| Román-Ramírez et al. 2022 파일럿 NMC622 | comma-bar 간격 80–140 µm, web 0.5–1.5 m/min, coating ratio 110–150%, 건조 공기 85–110°C, 5–15 m/s | 실험 설계 창이며, 막 실제 속도·두께 및 전 구간 동일 경계의 보장이 아님. https://doi.org/10.1016/j.dib.2021.107720 |

기체 물질전달계수 \(k_g\)의 도장 공통 수치범위, 실측 용제별 \(D_{\rm skin}(C,T)\)와 독립 \(\ell(t)\)를 동시에 제공하는 공개 CSV, 고분자–용제 평형의 모든 조성·온도별 불확도: **not found**. 순수 물성 API가 이 공백을 해결하지 않는다.

### 3.1 실험으로 확인할 단순화 실패

- **제한:** PVA 모세관에서 후기 RH 민감도가 약해진 범위는 해당 실험에서 약 80% RH까지였고 더 높은 RH에서는 속도가 감소했다. 단순 \(J\propto 1-RH/100\)의 전 구간 외삽은 이 자료와 충돌한다. 겔화 응력의 역할에 대한 설명은 모델 해석이며 모든 코팅에 일반화되지 않는다. https://doi.org/10.1103/PhysRevLett.131.248102
- **제한:** 두꺼운 다공성 전극의 공극은 균일 전선처럼 움직이지 않는다. 모델은 평균적인 후기 거동을 근사한다. 다음 절 Table 6에서 단순 선형 건조는 두꺼운 경우 종료시간을 과소추정한다. https://doi.org/10.1002/ente.202100013
- **제한:** Burger 등의 첨가제 실험은 빠른 건조–접착 열화 관계가 배합에 의존함을 보여준다. 접착을 유지하는 경우에도 tortuosity 및 전지 성능의 대가가 관찰됐다. 따라서 단일 잔류량→불량률 곡선은 고정하지 않는다. https://doi.org/10.1002/ente.202400057
- **미확인 영역:** 곡면 차폐, 제트 충돌의 국소장, 다중 용제별 고농도 확산·상분리, 겔·경화 동시 진행, 재도포 시 이전 층 팽윤/재용해에 대한 동일 검증 데이터는 not found. 범위를 벗어나면 invalid/extrapolated로 판정한다.

## 4. (d) 데이터 자산: 실제 중량 곡선과 품질 관측

### D01 — Edinburgh DataShare: 실제 수치 중량감소 파일 (우선순위 1)

- 저자: Max Huisman (2022), University of Edinburgh School of Physics and Astronomy, dataset. https://doi.org/10.7488/ds/3790
- 대응 논문: Huisman, Digard, Poon, Titmuss (2023), Physical Review Letters 131, 248102. https://doi.org/10.1103/PhysRevLett.131.248102 ; 공개 저자본 https://arxiv.org/pdf/2211.16954
- 받는 방법: https://datashare.ed.ac.uk/items/68ae99b8-76e4-4c37-a5b4-0780e4b40284 의 Download all files 또는 개별 파일 선택. 전체 메타데이터 및 라이선스는 https://datashare.ed.ac.uk/items/68ae99b8-76e4-4c37-a5b4-0780e4b40284/full . CC BY 4.0; 논문도 CC BY 4.0. 파일 목록은 검색 인덱스 및 메타데이터에 근거한다.
- 자료 구조: TSV 두 열 Time, Weight measurement. 시간은 분, 질량 단위 g; 파일이 누적손실을 바로 담는지 절대저울값인지 헤더·첫 행·부호를 취득 후 확인한다. 저장소 설명은 mass loss라고 표현한다.

| 파일 | 표기 크기 |
|---|---:|
| Mass_loss_data_RH25.tsv | 486.66 KB |
| Mass_loss_data_RH50.tsv | 490.79 KB |
| Mass_loss_data_RH60.tsv | 518.8 KB |
| Mass_loss_data_RH70.tsv | 493.32 KB |
| Mass_loss_data_RH80.tsv | 475.85 KB |
| Mass_loss_data_RH90.tsv | 490.38 KB |
| img_000000000_Default_0001.tif | 3.01 MB |

출처: https://doi.org/10.7488/ds/3790 ; https://datashare.ed.ac.uk/items/68ae99b8-76e4-4c37-a5b4-0780e4b40284/full . 각 TSV의 행수, 원시 타임스탬프 간격, 단위의 헤더 표현, SHA-256: not found(파일 내부 미열람). 예를 들어 RH25 파일의 저장소 MD5는 8161f437b643ecf5720d0471744ac125로 표기된다. 데이터 검증 전 원본 checksum을 확인한다.

계측: 논문 Fig.1, 방법 절의 5개 붕규산 모세관 단면 0.20×4 mm, 길이 50 mm, 저장조 위 1-octadecene으로 다른 증발 경로를 차단. Sartorius Secura 224-1S, Cellkraft P-10A, 외부 프로브, Kruss EasyDrop DSA20E. 전체 명목 개구 면적은 직접 계산하면 5×0.20×4 = 4 mm² = 4×10^-6 m². 기기별 교정 불확도[mg], 면적 공차, RH/T 로그 및 반복 수의 파일 내 대응: not found. Fig.2의 오차막대는 표준편차이며 저울의 확대불확도가 아니다. https://arxiv.org/pdf/2211.16954

검증 가능: RH 조건 이동에서 초기 선형 증발과 후기 누적 √t, RH25–80 민감도 약화 및 RH90의 변화. 검증 불가: 유한 두께 도막의 잔류율, 강제대류 유속별 k_g, 산업 코팅 접착·핀홀. 실제 도료에 연결할 때 모세관 경계 어댑터로만 실행한다.

### D02 — KIT 두께별 전극의 그래프 및 종료시간 표 (우선순위 2)

Kumberg, Baunach, Eser, Altvater, Scharfer, Schabel (2021), Energy Technology 9(5), 2100013, https://doi.org/10.1002/ente.202100013 . 공개 원문 PDF https://publikationen.bibliothek.kit.edu/1000131339/109150617 ; 저장소 https://publikationen.bibliothek.kit.edu/1000131339 . 11쪽, 원시 CSV/파일 크기 not found. 공개 논문 라이선스는 원본 PDF의 권리 표시로 배포 전 재확인하며 원시 데이터 재배포 라이선스는 not found.

추출 위치: §2.2 계량, Table 1 배합, Table 2 설정, Table 3 건조 로딩/두께/공극률, Fig.4 실험 면적질량·X·온도, Fig.7 최초 기공 관찰, Fig.9 실험/계산 비교, Table 5 초기 건조율, Table 6 99% 제거시간. Fig.9의 선형·MDF 계산선을 실측으로 입력하지 않는다. Table 6은 그래프 판독 없이 수치로 이용 가능하다.

| 건조 로딩 g/m² | 실험 t99(s) | 선형 모델(s) | MDF 누적분포(s) | MDF 중앙값(s) |
|---:|---:|---:|---:|---:|
| 72±5 | 94 | 94 | 108 | 102 |
| 160±12 | 203 | 168 | 210 | 198 |
| 201±1 | 257 | 214 | 275 | 260 |
| 278±10 | 389 | 302 | 400 | 378 |

출처: 원문 Table 6 https://publikationen.bibliothek.kit.edu/1000131339/109150617 . 원문 본문의 최대 오차 설명과 이 표의 행별 계산값은 구별한다. 위 네 점에 대해 표의 예측값−실측값을 직접 산출한 MAE는 선형 (0+35+43+87)/4=41.25 s, MDF 누적분포 (14+7+18+11)/4=12.5 s, MDF 중앙값 (8+5+3+11)/4=6.75 s. 이것은 논문 자체 비교의 단순 재계산이며 우리 모델의 독립 성능이 아니다. 278 g/m²에서 선형 모델의 오차는 -87 s, 실측 대비 -22.4%로 직접 계산된다.

계측: Sartorius MC1 LC12005 저울, Type-T 열전대, Mitutoyo 두께 탐침(최소 10지점). §2.2의 건조 기준값은 별도 칭량 및 평형 흡착수 보정을 포함하며 논문이 계산한 흡착량은 0.3–1.3 g/m². 이 값을 무조건 실제 잔류수로 간주하지 않는다. 저울/온도계 교정 확대불확도 및 시간 동기화 오차 not found. 현미경 시험은 다른 기판(유리)과 하부 가열 조건으로 이루어졌으므로 중량 실험과 동일 열경계로 합치지 않는다. https://doi.org/10.1002/ente.202100013

연관 원문: 같은 저자들의 2021 Energy Technology 9(2), 2000889, 노즐 건조기 계측 및 실험/수치 비교, https://doi.org/10.1002/ente.202000889 ; https://publikationen.bibliothek.kit.edu/en/1000127917 . D02의 m1은 앞선 연구에서 공개한 자료라고 Fig.9가 명시하므로 중복 샘플을 독립 검증으로 세지 않는다.

### D03 — Warwick 파일럿 전극 공개 재현 패키지 (우선순위 2, 입력·품질 보조)

Román-Ramírez, Apachitei, Faraji-Niri, Lain, Widanage, Marco (2022, online 2021), Data in Brief 40, 107720. https://doi.org/10.1016/j.dib.2021.107720 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8703052/ ; 공개 PDF https://wrap.warwick.ac.uk/id/eprint/161305/1/WRAP-Experimental-data-cathodes-convective-dryer-pilot-plant-charge-discharge-capacities-half-coin-cells-2021.pdf . 대응 분석: 동일 저자 (2021), Journal of Power Sources 516, 230689, https://doi.org/10.1016/j.jpowsour.2021.230689 .

획득: 논문 Supplementary materials의 mmc1.zip. 논문 CC BY 4.0, 부록의 별도 권리 예외 여부는 파일 다운로드 시 확인. ZIP 표기 용량·SHA-256 not found. 12 DOE + 3 validation run, 총 15 전극 코팅, 45 half-coin cell. 공정 인자 범위는 §3 표 참조.

| 파일/시트 | 읽을 데이터 | 용도 |
|---|---|---|
| Operating variables and responses.xlsx / Factors and levels | 설정 수준 | 실험 입력 계약 |
| 동일 파일 / Design matrix and Responses | NEX_CATX_Y(슬러리 배치 X, 시험 Y), 공정조건, 습·건 로딩, 두께, 결함, 공극률, 조성 맵 통계 | 조건별 입출력 및 보조 품질 |
| 동일 파일 / Standard deviations | 측정 요약 편차 | 반복성 보조(계기 교정은 아님) |
| Megtech and Mesys recordings | 코팅기/로딩계 원기록 XLSX | 설정·이송기록과 입출력 비교 |
| Hegman gauge; SEM and EDS images | 분산 상태 및 표면 이미지 | 공정 품질 해석 |
| Half-coin cells data.xlsx | 시험별 3개 cell, 형상·전기화학 값 | 후속 제품 성능, 잔류 질량 검증 아님 |

원문 §1.1–1.2 및 §2.1: https://doi.org/10.1016/j.dib.2021.107720 . 중요한 저자 명시 결함: 실험 5–12의 습윤 로딩 원기록이 기록 문제로 누락되어 계기 디스플레이값으로 대체됐다. 이를 원시 시간기록과 같은 등급으로 쓰지 않는다. MATLAB 처리 스크립트는 요청 시 제공; 즉 다운로드 가능한 코드로 확인되지 않았다. 육안 결함은 fisheye, 응집, 줄무늬, 균열, wet coating 등의 분류이며 자동 검출 정답·층간 파괴 계측이 아니다. 원자료 원본과 파생값을 별도 테이블에 저장한다.

계측: MeSys 습·건 로딩, Mitutoyo 디지털 두께계, Ohaus MB120 고형분 분석기, Oregon Scientific 온습도계; 두께 다점 편차는 별도 시트에서 확인 가능. 개별 센서 확대불확도와 동일 소재 구간의 동기화 오차, 건조기 내부 연속 잔류 질량곡선은 not found. 입출력 로딩 차이는 제거량이며 절대 잔류를 확인하려면 독립 고형분 기준이 필요하다.

### D04 — Burger 첨가제·다층 전극 재현 데이터

Burger, Klemens, Keim, Müller, Bauer, Schmatz, Kumberg, Scharfer, Schabel (2024), Energy Technology 12(7), 2400057. https://doi.org/10.1002/ente.202400057 ; KIT 공개본 https://publikationen.bibliothek.kit.edu/1000170543/152823352 . 논문 Fig.3–4 접착력 및 Table 2 건조 조건, Supporting Information S3/S4. 데이터 레코드: David Burger (2024), v1 https://doi.org/10.5281/zenodo.10893349 ; https://zenodo.org/records/10893349 .

획득: additive-influence-dataset.zip, 저장소 표기 601.6 MB, MD5 705991ff2d454f9a5ad0144071d1ab6e. 논문은 CC BY 4.0; ZIP 라이선스는 저장소 직접 접근 제한으로 not found, 다운로드 후 명시 권리를 확인한다. 파일 내부 경로·행수·원시 연속 질량 기록·기기 불확도 not found(미열람). 데이터와 메타데이터가 별도 Zenodo에 있다고 논문 Data Availability Statement가 명시한다.

관측의 예: 고형분 43 wt%, 건조 로딩 121±6 g/m², 건조막 139±7 µm, 공극률 58±2%의 비교군. 첨가제를 넣은 A100/A75의 접착력 평균 15.3/12.1 N/m이며, 0.75→6 g/(m² s)의 건조율 변화에도 배합에 따라 접착 저하를 완화할 수 있었다. 해당 수치는 전극 박리력이며 층간 수지 도장의 pull-off MPa로 변환할 수 없다. 저자들은 빠른 건조와 tortuosity/전기화학 성능 간의 추가 문제도 보고했다. https://onlinelibrary.wiley.com/doi/full/10.1002/ente.202400057

검증 가능: 배합·건조율·전극 접착/구조를 연결한 조건별 품질 하위 모델; 동시에 도포된 다층 전극 비교. 검증 불가: 순차 도포 후 플래시 잔류 용제별 GC와 동일 쿠폰 층간 강도 대응, 범용 핀홀 임계. 이 자료를 직접 중량곡선 D01/D02의 대체품으로 취급하지 않는다.

### D05 — 층간 결함: 실제 파괴 위치를 기록한 연구 3개

| 자료/받는 법 | 규모·권리 | 원문 위치·관측값 | 알려진 제한 |
|---|---|---|---|
| Amanda Kessler (2018), KTH 석사논문, Intercoat adhesion. https://www.diva-portal.org/smash/get/diva2%3A1218465/FULLTEXT01.pdf | 공개 PDF; 파일 바이트/데이터 재배포 라이선스 not found | §3.5.1, Tables 13–18, Figs.22–23: pull-off 값, 실패 위치, 두께. 예비시험 수성/WBUV 5 min flash-off, 40°C 15 min, WBUV UV dose 436 mJ/cm². | 대부분의 파괴가 기판-프라이머라 목표 계면의 강도를 얻지 못했다고 초록에 명시. UV 경화도·배합 혼입. |
| Antti Karkola (2013), Aalto University 석사논문, Effects of reactive and non-reactive diluents on general properties and on intercoat adhesion of epoxy coatings. https://aaltodoc.aalto.fi/server/api/core/bitstreams/37309103-7f26-4aed-9e31-f21814c4cbdb/content | 84+26쪽, 공개 PDF; 파일 바이트/재배포 라이선스 not found | §6.4 및 Appendix 12: epoxy/PU topcoat의 cross-cut, X-cut, pull-off, 파괴 면적 분류. 3,7,14,28일 basecoat 경화 자료. | 단시간 flash-off와 다르고 앞 단계 시험 탈락 시 뒤 시험 생략. 선택 편향. 배합 외 변동에 민감하다는 저자의 제한. |
| Hinder, Lowe, Maxted, Perruchot, Watts (2005), Progress in Organic Coatings 54(1),20–27. https://doi.org/10.1016/j.porgcoat.2005.03.012 ; https://openresearch.surrey.ac.uk/esploro/outputs/journalArticle/Intercoat-adhesion-failure-in-a-multilayer-organic-coating-system-An-X-ray-photoelectron-spectroscopy-study/99513024902346 | 공개 DOC 266.50 kB, PDF 174.27 kB; 별도 원시데이터 라이선스 not found | 저장소 초록: peel 후 PU/PVdF 계면 XPS, 첨가제 이동 및 가교 부족 관측. 원문 표·그림의 번호 및 raw XPS 파일 not found(파일 내부 미열람). | 표면 조성과 파괴 원인의 보조 증거, 잔류용제 직접 계량 아님. |

Kessler의 Table 18에는 sealer 미사용/사용 시 평균 pull-off 1.7/4.9 MPa, 표준편차 1.2/0.8이 나온다. 다만 두께 또한 다르며 원문이 강조하는 파괴 계면 식별 문제가 있으므로 이것은 잔류용제나 sealer 단독의 인과 효과를 정량화하는 벤치마크가 아니다. 위 숫자는 같은 논문의 Table 18에서 확인한 계측값이다. https://www.diva-portal.org/smash/get/diva2%3A1218465/FULLTEXT01.pdf

품질 지표 정의(제안):

$$
\sigma_{\rm pull}=\frac{F_{\max}}{A_{\rm dolly}}\ [\mathrm{Pa}],\quad
P_{\rm peel}=\frac{F_{\rm peel}}{b}\ [\mathrm{N/m}],\quad
\lambda_{\rm pinhole}=\frac{N_{\rm pinhole}}{A_{\rm inspected}}\ [\mathrm{m^{-2}}].
$$

\(F\)[N], \(A_{\rm dolly}\)[m²], \(b\)[m]는 박리 폭, \(A_{\rm inspected}\)[m²]. 파괴 위치 분율 \(f_{\rm intercoat}=A_{\rm desired\ interface}/A_{\rm dolly}\) (0–1). 시험 장치 또는 접착제가 먼저 파괴되면 목표 계면의 강도 측정이 아니라 검열된 관측 또는 측정불능으로 기록한다. 계면 외 파괴가 섞인 평균을 목표 계면 강도로 오용하지 않는다. 시험법의 물리적 한계는 Kessler §3.5 및 초록 참고. 기기 힘 정확도, 면적 교정 불확도 및 독립 판독 편차에 대한 완전한 수치 파일은 not found.

**가장 중요한 공백:** 동일 쿠폰의 flash-off 시계열 질량, 성분별 잔류 GC, 국소 유속·온도, 이후 동일 계면의 강도 및 핀홀 수를 짝지은 원시 데이터는 not found. 기존 종합 보고서의 자동차 Domnick et al. (2011), Chemical Engineering and Processing 50,495–502, https://doi.org/10.1016/j.cep.2010.08.021 은 참고용이지만 본 관점에서 새로 확보된 완전 대응 파일이 아니다. D01–D05를 서로 다른 시험편의 결과로 임의 조인하면 안 된다.

## 5. 공개 코드·재현 패키지·경쟁 벤치마크

| ID/출처 | 설치·크기·라이선스 | 무엇을 검증하는가 | 무엇을 검증하지 못하는가 / 알려진 제한 |
|---|---|---|---|
| T01 FiPy, Guyer, Wheeler, Warren (2009), Computing in Science & Engineering, https://www.nist.gov/publications/fipy-pdes-python ; https://github.com/usnistgov/fipy | pip install FiPy==4.0.3; https://pypi.org/project/FiPy/ 의 해당 릴리스 wheel 439.6 kB, sdist 10.7 MB. NIST 사용조건(미국 공공영역 및 고지 유지 조건부 사용 허가) https://pages.nist.gov/fipy/en/issue1219-Fix_PDF_link/LICENSE.html | 해석해/유한체적 1D 확산, 외부 플럭스·시간의존 경계, 내부 저항 격자 검산 | 재료 데이터·수축·겔·상평형을 자동 제공하지 않음. 비직교 격자의 정확도 저하, solver 및 경계 설정 주의 https://pages.nist.gov/fipy/en/latest/USAGE.html |
| T02 chemicals, Bell, Cortes-Pena et al. (2016–2025), ChEDL, https://github.com/CalebBell/chemicals | pip install chemicals==1.5.2; MIT, wheel 22.3 MB https://pypi.org/project/chemicals/1.5.2/ | 순수성분 증기압·밀도·점도·증발잠열 후보 및 함수 단위 확인 | 순수 물성은 배합 활성도·유효 확산·겔화와 다름. 각 상관식 원출처·온도 범위 확인. https://chemicals.readthedocs.io/_modules/chemicals/vapor_pressure.html |
| T03 CastingMD, Stefani & Luz (2025), Zenodo, https://doi.org/10.5281/zenodo.16728915 ; https://github.com/rstefaniufmt/castingMD | git clone 후 GROMACS/MDAnalysis/Python/Bash; GitHub MIT 표기, 정확한 아카이브 크기 not found. 별도 force field·예제 권리는 재확인. | 고분자 분자구조·용제 단계적 제거와 checkpoint 재개 workflow 참조 | 절단 평면 위 분자 삭제는 실제 공기 유속 기반 질량전달 아님. ns 단위 MD로 산업 초 단위 잔류율을 직접 인증하지 않음. |
| T04 ARTISTIC, Lombardo, Caro, Ngandjong et al. (2021), Zenodo, https://zenodo.org/records/5956128 ; https://www.erc-artistic.eu/computational-portal/ | 공개 메타데이터, 포털 등록 필요, Zenodo software restricted. 다운로드 파일 크기/실행 권리 not found. | slurry→drying→calendering 구조 모델의 비교 후보 | 접근 제한이므로 즉시 재사용할 오픈소스로 판정하지 않음. |
| T05 공개 수치/데이터 연구 Hennessy et al. (2017), JCIS 488,61–71, https://doi.org/10.1016/j.jcis.2016.10.074 ; https://ora.ox.ac.uk/objects/uuid%3A58da82fe-cbbc-43c7-b0a8-f5fcdf55f16b/files/m26b0743f582fdb41fec5faa9cab75507 | 공개 논문 원문 후보; 실행 소스, 데이터 아카이브 크기 및 데이터 라이선스 not found | 서로 다른 증발·흡수 조건에서 농도 의존 확산 추정법 비교 | 자동차/전극의 직접 벤치마크 아님. 실측 원시 파일 확인 못함. |

FiPy 실행 계약(제안): sdist 또는 특정 git commit을 고정하고 examples/diffusion/mesh1D.py를 실행한다. https://github.com/usnistgov/fipy/blob/master/examples/diffusion/mesh1D.py ; https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html . 예제는 균일 D의 과도 확산 및 비균일 D의 정상해를 비교한다. 비균일 정상해의 예는 길이 1의 무차원 구간 중앙 절반의 D를 0.1, 나머지 D를 1로 두는 시험이다. 이것은 합성 수치 입력이지 실측 재료 계수가 아니다. 그 다음 자체적인 무플럭스 기판/Robin 표면 경계 시험을 구성하고, 일정 D 해석해 및 두 구획 모델과 비교한다. 패키지 버전과 solver, grid/step을 고정한다.

CastingMD는 README의 base_scripts/evaporate.py, evaporate.conf, evaporate_optimized.sh와 example/PEG_PVA_313K/ 등에 획득 경로가 제시된다. 개발자 명시 workflow는 반복 MD→분자 제거→재평형→상자 조정이며 본 연구의 외부 기막 검증기가 아니다. 구현 재사용은 checkpoint 및 실험 가설 수준으로만 평가한다. 실제 실행 또는 issue 전체 감사 미실행. https://github.com/rstefaniufmt/castingMD

부록으로 검토한 공개 연구 중 Lippke, Ohnimus, Frankenberg, Schilde, Kwade (2024), Powder Technology 444,119984, https://doi.org/10.1016/j.powtec.2024.119984 는 데이터가 요청 시 제공된다고 명시한다. 공개 즉시 다운로드 가능한 벤치마크에 넣지 않는다. 전극 건조와 미세구조 모델의 비교 문헌이지 독립 공개 코드 인증이 아니다.

공개 대회/공통 leaderboard로서 용제 잔류량[g/m²]과 후속 도막 품질을 동시에 채점하고 미공개 평가셋까지 제공하는 자산: **not found**. 검색 결과의 일반 코팅 결함 영상 분류 문제는 잔류 질량·시간·유틸리티 입력이 짝지어지지 않으면 적합하지 않다. 직접 검토한 코드 중 특정 산업 flash-off 계수와 독립 시험까지 번들로 제공하는 즉시 채택 가능한 오픈소스: not found. 따라서 내부 benchmark manifest를 작성하는 것이 현실적이다.

## 6. (e) held-out 검증 계획: 신규 데이터 두 갈래

이하 계약은 사전에 정할 **제안**이며 현재 평가 결과가 아니다. 공개 논문에서 결과의 정성적 경향과 Table 6 일부 값을 이미 읽었으므로 실제로 수행한 블라인드 연구라고 주장하지 않는다. 새 개발자는 별도 평가자에게 원자료를 봉인하고 입력 및 코드를 동결한 뒤 검증하거나, 새로운 독립 실험을 확보한다.

### H-D01: RH 조건 이동 검증(원시 TSV, 기작 검증)

| 요소 | 계약 |
|---|---|
| 자료·분할 | D01 RH25,50,60,70으로 보정. RH80 전체 파일을 일차 holdout, RH90을 높은 습도의 스트레스 시험으로 별도 보류. 출처 https://doi.org/10.7488/ds/3790 |
| 입력 이력 | PVA 1 wt%, 동일 모세관 개구 5×0.20×4 mm, 저장조 경계, PVA 분자량/가수분해 조건은 §3 참조. RH80 또는 RH90 일정 설정, T=291 K를 논문 대표 조건으로 사용하되 해당 파일별 동일 온도 여부를 로그/메타데이터로 확인. 유속 제어값은 not found, 따라서 자유로운 별도 설정값 피팅 금지. https://arxiv.org/pdf/2211.16954 |
| 입력 동결 | 보정 파일에서만 k_g 및 내부 저항/활성도 후보를 선택. 실측 계수 미확인 시 보정 파라미터로 기록. 검증 파일의 첫 시각·첫 저울값만 기준 정렬에 사용 가능, 이후 질량은 가림. |
| 예측량 | 전체 계의 누적 물 손실 \(\Delta m(t)\)[g]; 분 단위 원시 시간을 s로 변환. 보고 시 필요하면 개구 면적으로 나누되 유한 필름 g/m²와 물리적 의미가 다름. |
| 채점 | RMSE[g], MAE[g], endpoint error[g], 후기 log-log 기울기 β(무차원), 보정 RH25 대비 후기 \(B/B_{25}\). RH80의 결과를 연속 반응식으로 재피팅하지 않고 예측. |
| 시간 구간 | 보정 자료의 공통 시간 창에서 미리 t_end 및 초기/후기 구간을 정한다. 논문 Fig.1의 후기 약 300 min 이후 기준을 후보로 하되 실제 파일 범위 확인 후 검증 출력 공개 전에 고정한다. |
| 통과 조건 | 예시 연구용 허용치: 보정 RH25의 t_end 누적 손실의 5%를 RMSE, 10%를 endpoint 허용오차로 두는 안. β 허용폭 0.10은 연구용 제안이며 문헌 기준 아님. 계측 및 반복성 불확도 확인 후 사전 승인. |
| 불확도/한계 | 파일별 T·RH·기기 교정과 독립 반복이 누락되면 조건부 replay로만 판정; 실제 산업 도막 검증 등급을 올리지 않음. |

비교 모델: (i) 기막 단독에서 \(a=1\), (ii) 1구획 활동도, (iii) 표층 저항/두 구획, (iv) 점근식 기작 참고. 모델 (i)가 후기 RH 민감도를 과대 예측하는지, 복잡한 모델이 단순 baseline보다 holdout에서 개선되는지 비교한다. 공개 RH90에 맞춰 β를 다시 정하는 것은 실패 후 보정이며 새 holdout이 필요하다.

### H-D02: 두께 이동 검증(전극 유한막, 입력 완전성 조건부)

Kumberg et al. (2021) Tables 1–3,5–6, Fig.4/9. https://doi.org/10.1002/ente.202100013 ; https://publikationen.bibliothek.kit.edu/1000131339/109150617

- 보정: m1,m2,m3의 건조 로딩/두께 및 중량·온도 관측. 검증: m4 전체 질량/온도 및 t99. m1 중복 출처를 독립으로 세지 않는다.
- 입력: 93 wt% graphite, 1.4% carbon black, 1.87% CMC, 3.73% SBR(건조 기준, Table 1), 면적 90×90 mm=0.0081 m², copper foil, 80°C 공급 건조기, 50°C 하부 판. m4 건조 로딩 278 g/m², 건조막 299 µm, 공극률 0.562. 초기 용제량·습윤 막 두께·실제 초기 온도·시간별 기체 농도는 공개 그래프 초기 입력 또는 독립 로그에서 사전 확보해야 한다. 정확한 개별 시간 이력/계기 불확도 not found.
- m4의 Table 5 회귀 열전달계수 51.1 W/(m² K)와 초기 건조율 1.14 g/(m² s)는 해당 실험 결과로 추정된 값이다. 이를 검증 예측의 독립 입력이라고 간주하지 않는다. 별도 노즐 열전달 계측을 취득하거나 보정 run에서 사전 고정한 추정값과 그 불확도를 사용한다.
- 예측: \(X(t)\)[kg/kg-dry solids], \(q_s(t)=X(t)(m_p/A)\)[g/m², m_p/A를 g/m²로 넣는 경우], \(T_f\)[°C], \(t_{99}\)[s]. Fig.4/9의 측정점만 digitize(계산선 제외), Table 6의 실험 t99는 별도 채점한다. 시간창은 m4 그래프의 실측 범위 내에서 정하고 종료값은 사전 결정한다.
- 표의 m4 실측 t99는 이미 연구 조사 과정에서 열람했기 때문에 본 보고서에서 블라인드 결과를 생성하지 않는다. 개발 과정에서는 평가자가 곡선 및 종료시간을 봉인하고, 불가능하면 동일 조건에서 새 쿠폰 반복을 요구한다.
- 판정: ε_t를 제품의 다음 단계 허용 대기시간에서 먼저 배정한다. 예를 들어 20 s 허용 여유 중 10 s를 모델 오차에 배정한다는 안은 **가상의 예시**다. 실제 용제 허용 g/m² 또는 X는 재료·제품별 사양에서 취득해야 한다(not found). 숫자가 없는 경우 연구용 tolerance를 사전에 정하고 생산 적합성으로 전환하지 않는다.
- Warwick 자료의 3 validation run은 조건 이동 실험에 추가할 수 있다. 그러나 출구 잔류량 직접 계측의 부재로, wet/dry 로딩 수지와 품질 경향의 별도 검증으로만 쓴다. https://doi.org/10.1016/j.dib.2021.107720

### 6.3 계측 불확도와 사전 허용오차

**관행/표준 근거:** JCGM GUM 및 NIST 측정 불확도, ASME V&V 20의 검증 변수·불확도 원칙. https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty ; https://www.bipm.org/en/committees/jc/jcgm/publications ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

제안: 오차는 같은 단위의 관측량에서 \(e_j=y_{\rm sim}(t_j)-y_{\rm obs}(t_j)\), \(MAE=\sum|e_j|/N\), \(RMSE=\sqrt{\sum e_j^2/N}\), \(bias=\sum e_j/N\)로 보고한다. N은 선언한 평가 시각 수(독립 시편 수 아님). 종료점과 최초 목표 도달 시각을 별도로 평가한다. 불규칙 샘플링에서는 고정 평가 시각 또는 시간 가중 적분을 사용한다. RH file별 1초 촘촘한 샘플이 많은 것이 독립 반복 수가 많다는 의미가 아니다.

예를 들어 \(q=(m-m_{\rm bare}-m_p)/A\), 독립 오차 가정이면

$$
u_q^2=\frac{u_m^2+u_{\rm bare}^2+u_p^2}{A^2}+
\left(\frac{q}{A}\right)^2u_A^2.
$$

\(u_q\)[kg/m²], \(u_m\)[kg], \(u_A\)[m²]; 상관된 칭량에는 공분산 포함. 시간 오차는 \(|dq/dt|u_t\). 디지타이즈에는 픽셀 단위 환산 및 독립 판독 반복을 추가한다. Table의 ±를 무조건 계기 교정 1σ로 해석하지 않는다.

$$
U_e=k\sqrt{u_{\rm obs}^2+u_{\rm input}^2+u_{\rm num}^2+u_{\rm dig}^2}.
$$

독립 표준불확도 가정하의 합성식이며 모든 항을 동일 단위로 환산한다. k는 사전 결정한 포함인자. \(u_{\rm num}\)은 시간 및 공간 격자 수렴 비교로 추정한다. 관측 불확도에 이미 포함된 항을 중복 합산하지 않는다. 사전 합격 규칙의 한 예는 \(|e|+U_e\le\epsilon\): pass, \(|e|-U_e>\epsilon\): fail, 나머지: inconclusive. 불확도가 없거나 검증 초기 입력이 누락되면 정확도 합격으로 기록하지 않는다. 위 식과 판정은 GUM/V&V 취지에 맞춘 연구 설계이며 개별 논문의 합격조건을 그대로 인용한 것이 아니다.

## 7. TAKT 물리 라이브러리의 자산 등록과 실행 순서

제안: 공개 문헌의 DOI, 라이선스, 파일 위치, 행과 축의 의미를 각각 관리한다. 코드와 독립 시험을 같은 상태값으로 묶지 않는다.

| 필드 | 예시/의미 |
|---|---|
| asset_id, version, doi, source_url, retrieved_at | D01, dataset version, 원본 링크 |
| licence_data, licence_code, licence_article | 각각 다른 권리, unknown은 배포 중단 |
| filename, sha256, size_bytes, row_count | 실제 내려받아 확인 후 기입. 현재 not found인 필드는 null |
| raw_or_digitized_or_simulated | raw TSV / 논문 표 / digitized plot / 모델 산출 구분 |
| experiment_id, specimen_id, batch_id, replicate_id | Warwick NEX_CATX_Y 등 원본 ID 유지 |
| boundary_id, material, h_wet, A, T(t), u(t), c_g(t) | 입력 이력과 누락 플래그 |
| observation_kind, units, denominator, instrument, uncertainty | mass_loss_g, residual_g_m2, dry_basis 등 분리 |
| calibration_ids, holdout_ids, frozen_code_sha, tolerance_version | 원본 결과 확인 전 고정 |
| verdict | verified_numerics / calibrated / limited_replay / validated_in_domain / inconclusive / invalid |
| failure_locus, quality_metric | 후속 도장/접착 관측 별도 저장 |

원본 공개 자산을 그대로 복제해 넣는 대신 URL·해시·수집 스크립트로 관리하고 출처 라이선스를 확인한다. D01의 원시 TSV를 먼저 내려받아 파일 구조와 부호를 검사하고, D02 표를 별도 기준 데이터로 변환한 후 그래프를 독립 판독한다. D03의 실험 5–12는 substituted flag를 포함한다. D04의 큰 ZIP은 내부 파일·권리 확인 후 필요한 관측만 선별한다. D05는 파괴 위치가 목표 계면인 경우에만 강도 검증 대상으로 삼고 검열 데이터와 분리한다.

수치 검증은 고정 D 해석해, \(J=0\), 일정 J, 저항 s=0, 내부 교환 보존, 외부 기체 수지 및 잠열 일치, 시간 스텝 절반, save/restore 동일성, 구역 전환 이벤트의 물리 시간 정렬 순서로 수행한다. 이 부분은 본 보고서의 구현 설계이며 실행 결과는 없다. FiPy 예제의 수치 원칙 https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html 과 실측 비교의 ASME 원칙 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer 를 사용한다.

## 8. 남은 결손 및 범위 밖 판정

| 요구 | 상태 |
|---|---|
| 중량감소 원시 TSV | D01 존재 확인, 파일 내부/행수/실행 미확인 |
| 유한막 다두께 질량·온도 및 종료시간 | D02 그림/수치 표 확보, CSV not found |
| 파일럿 조건과 품질 파일 | D03 확보 경로 확인, 원기록 일부 결손 |
| 배합별 접착 및 구조 재현 패키지 | D04 존재 확인, ZIP 라이선스/내부 not found |
| 층간 결함 계측 | D05 공개 논문/학위논문, 완전 원시 데이터 not found |
| 동일 부품의 성분별 잔류량과 후속 결함 대응 | not found |
| 범용 k_g, skin D, 임계 두께, 허용 잔류량 | not found |
| 기기 교정 불확도 및 완전한 타임스탬프 | 일부 반복 편차만 확인, 완전한 파일 not found |
| flash-off 공개 대회/미공개 테스트셋 | not found |
| 우리 엔진의 실행된 독립 벤치마크 및 사전 허용오차 합격 | 미실행, not found |

## 9. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL (최종)

| 변경할 사항 | 출처 URL |
|---|---|
| 합격을 단일 문헌 곡선 적합으로 판정하지 않고 수치·기작·설비·품질의 네 층으로 분리 | https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html ; https://doi.org/10.7488/ds/3790 ; https://doi.org/10.1002/ente.202100013 |
| 실제 TSV를 먼저 확보해 RH holdout으로 기막 단독 모델의 한계를 시험 | https://doi.org/10.7488/ds/3790 ; https://doi.org/10.1103/PhysRevLett.131.248102 |
| 두꺼운 전극의 후기 건조는 이동전선 또는 내부 수송 저항으로 승격 | https://doi.org/10.1002/ente.202100013 |
| Warwick의 원시 로딩과 대체 디스플레이값을 구분하고 실험 단위로 분할 | https://doi.org/10.1016/j.dib.2021.107720 |
| 순수 물성 API와 수치 solver는 각각 입력·수치 검산 전용으로 사용 | https://github.com/CalebBell/chemicals ; https://github.com/usnistgov/fipy |
| 첨가제·다층 전극 실험은 잔류량 단독 품질식의 반례/보조 자료로 취급 | https://doi.org/10.5281/zenodo.10893349 ; https://doi.org/10.1002/ente.202400057 |
| 목표 계면이 아닌 파괴·누락 시험을 불량률의 정답 레이블로 사용하지 않음 | https://www.diva-portal.org/smash/get/diva2%3A1218465/FULLTEXT01.pdf ; https://aaltodoc.aalto.fi/server/api/core/bitstreams/37309103-7f26-4aed-9e31-f21814c4cbdb/content ; https://doi.org/10.1016/j.porgcoat.2005.03.012 |
| 사전에 입력·분모·오차 단위·허용오차·계측불확도·holdout을 동결하고 미확인은 inconclusive | https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty ; https://www.bipm.org/en/committees/jc/jcgm/publications ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
