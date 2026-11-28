---
id: M125-webgpt-critic
question_id: M125
domain: manufacturing-processes
source: webgpt-critic
title: 분사 도장의 층별 전착 효율과 습도막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SPRAY_PAINTING,SENSOR_PAINT_A,SENSOR_PAINT_B,SENSOR_PAINT_C 행의 공정 모델·실측 연결 한계
---
# M125 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M125 비판 연구 보고서 — 순차 습식 도장의 질량 보존은 왜 두께·은폐·외관의 정확성을 보증하지 않는가

조사일: 2026-11-29. 대상: 프라이머(P), 색상 베이스(B), 투명 클리어(C)의 순차 액상 분무 도장. 목적: 이산시간 제조 시뮬레이터의 축약 모델에 대한 반증, 영결과, 과잉 일반화 방지 및 독립 검증 계약. Deep Research를 사용하지 않았다.

## 0. 결론: 모델을 폐기하기보다 주장 가능한 범위를 줄여야 한다

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M125/webgpt.md (master에서 직접 읽은 blob 30a8efdbb203a97a195cbb2e9e7704b263706ff4)는 이미 질량수지, 패치 커널, 휘발분 재고, K–M 광학 모델, EPA ETV, Tan–Flynn, Mark 등의 사례를 제안했다. 본 보고서는 해당 일반론을 반복하지 않고 다음 반증을 중심으로 조사했다.

- **확립된 회계 관계와 별개인 실험 반례:** Ye, Tiedje & Domnick (2025), Journal of Electrostatics 134, 104042에서는 실측 TE 94%에 대하여 서로 다른 전하 모형이 89–94%의 TE를 예측했으나 두께 분포는 달랐다. 즉 총량 지표만으로 공간 모형을 판별할 수 없다. https://doi.org/10.1016/j.elstat.2025.104042
- **실제 산업 원시 계량 자료의 신규 발견:** JLB Industries (2021), Ford Michigan Assembly Plant(MAP) 환경 적합성 시험 보고서, Table 3–13에는 실제 3-Wet 생산 차량의 도료별 소비량과 배치 고형분, 차량 질량 증가, 별도 층별 쿠폰의 도장 전·부스 출구·소부 전후 질량이 있다. 하지만 차량 전체 TE와 개별 층 TE는 동일하지 않다. https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf
- **인과 방향이 바뀌는 경우:** Tachi (2007), Journal of the Japan Society of Colour Material 80(4), 149–156은 수계 베이스 2단 도장에서 층간 이동 및 점도에 따라 건조 중 플레이크 배향의 반응 방향이 달라짐을 보고했다. https://doi.org/10.4011/shikizai1937.80.149
- **세 층의 독립성에 대한 반례:** Yomo & Tachi (2021), Coatings 11(2), 211은 클리어 레벨링 종료 후 각 층의 질량 수축 차이와 최종 표면 파상도가 관계됨을 보였다. https://doi.org/10.3390/coatings11020211
- **반대 방향의 영결과:** Amookht 등 (2013), Progress in Organic Coatings 76(10), 1325–1328은 시험한 베이스/클리어 조합에서 클리어 두께 증가가 플레이크 배향·flop·텍스처에 미치는 영향이 관측되지 않았다고 보고했다. 층간 결합을 모든 품질 지표에 무조건 강제하는 것 역시 근거 부족이다. https://doi.org/10.1016/j.porgcoat.2013.04.009

본 연구의 판정: 질량 장부는 채택하되, 두께 지도·습막·광학·외관·내구 성능 각각의 유효 범위와 검증 상태를 독립 관리한다. 최소 모델이 충분하다는 가설도, 결합 모델이 항상 더 낫다는 가설도 반증 가능하게 만든다.

### 0.1 범위와 증거 등급

- [확립] 단위 정의, 물질수지, 표준의 명시적 측정 범위 또는 수학적 귀결.
- [조건부 관측] 논문·정부 제출 시험의 특정 도료/장비/시편에서 관측된 값. 독립적 반복 재현이나 전 산업 보증이 아님.
- [관행] 시험법, 현장 제어 및 품질 실무. 물리적 인과를 자동 증명하지 않음.
- [쟁점] 관측 자료만으로 서로 경쟁하는 물리 모델 또는 일반화 가능성을 판정하지 못함.
- [제안] 본 엔진용 알고리즘, 판정 계약, 합성 반례. 실측 결과인 것처럼 표현하지 않음.
- **not found**: 본 검색에서 필요한 공개 근거를 확인하지 못했다는 뜻. 부재 자체를 입증한 것이 아니다.

가정: 평판 및 CAD 표면 패치에 분무되는 액상 도료를 대상으로 한다. 기존 전착막은 초기 조건이다. 자동차용 3-Wet(세 층 순차 도장 후 공동 소부)과 층별 독립 경화를 구별한다. 사용자의 실제 도료 배합, 노즐, 경화 조건, 합격 규격은 제공되지 않았다. 여기 수치는 문헌에 한정하며 현장 운전 설정으로 제시하지 않는다.

## 1. (a) 계측의 경계가 잘못되면 맞는 공식도 틀린다

### 1.1 실제 공장 사례: 세 층 TE의 분모는 있는데 분자가 하나뿐이다

JLB Industries, LLC (2021), Ford MAP, November 2021, Michigan EGLE 공개 환경 시험 보고서 §3–6, Table 3–6 (인쇄 pp.7–10). 3-Wet 실제 생산 차체에 대한 TE 시험. 노즐별 체적 유량, D2369-20 고형분, D1475 밀도, 차체 중량 변화를 측정했다. 도장하지 않은 대조 차체로 sealer의 열이력 질량 변화를 확인했다. **세 층 각각의 도장량은 입력에 있으나, TE 계산 표에는 전체 차체의 질량 증가만 있다.** 출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

Table 3의 Enamel 2, five-door 조건(원표 단위 보존):

| 층 | 평균 도료 소비량 US gal | 습도료 밀도 lb/gal | 질량 고형분 kg/kg | 분출 고형분 lb |
|---|---:|---:|---:|---:|
| P | 0.215 | 9.64 | 0.5595 | 1.16 |
| B | 0.559 | 8.93 | 0.5201 | 2.59 |
| C | 0.529 | 8.32 | 0.5428 | 2.39 |
| 전체 | — | — | — | 6.14 |

전체 평균 차체 질량 증가 4.54 lb, TE 73.9%. Table 1의 나머지 관측 조합은 E1 five-door 71.6%, E2 three-door 76.2%, E1 three-door 72.6%. 이 네 숫자의 최솟값과 최댓값 71.6–76.2%는 조합별 **전체 TE**이지 층별 효율 범위가 아니다. 표 출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

[확립/유도] 노즐 출구 경계에서 층별 분출 고형분:

$$D_l=\int_{t_{0,l}}^{t_{1,l}}q_{m,l}(t)w_{s,l}(t)dt.$$

\(q_m\) [kg/s]는 혼합 후 실제 분출 습도료, \(w_s\) [kg/kg]는 동일 시험 경화 기준의 비휘발분 질량비, \(D_l\) [kg]는 층별 분출 고형분. \(q_m=\rho_{\mathrm{liq}}Q\), \(Q\) [m³/s], \(\rho_{\mathrm{liq}}\) [kg/m³]. 총 TE의 분자는 목적 차체가 보유한 고형분 질량 증가이며 분모는 전체 분출 고형분. 기존 보고서 및 ASTM D5286 정의와 일치: https://store.astm.org/standards/d5286 ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT

$$D_P\eta_P+D_B\eta_B+D_C\eta_C=M_{\mathrm{dep,all}};\qquad
\eta_{\mathrm{all}}={\sum_l D_l\eta_l\over\sum_lD_l}.$$

[유도된 반례] 위 Ford Table 3의 반올림 수치를 사용하면

$$1.16\eta_P+2.59\eta_B+2.39\eta_C=4.54.$$

예를 들어 다음 두 파라미터 조합은 같은 전체 질량 및 TE를 내지만 각각의 층 두께와 과분사를 다르게 예측한다. **아래 두 효율 조합은 관측값이 아니라 비식별성을 보여 주기 위한 계산 예시**다.

| 가상 조합 | η_P | η_B | η_C | 부착 고형분 합계 lb |
|---|---:|---:|---:|---:|
| A | 0.60 | 0.80 | 0.7414 | 약 4.54 |
| B | 1.00 | 0.50 | 0.8724 | 약 4.54 |

0≤η_l≤1만 제한하면 해당 방정식이 허용하는 각 계수의 투영 범위는 \(\max(0,(M-\sum_{i\ne l}D_i)/D_l)\)부터 \(\min(1,M/D_l)\)까지다. 반올림 자료에서 P 약 0–1, B 약 0.382–1, C 약 0.331–1로 넓다. 이 구간들은 공동으로 자유롭게 조합할 수 있는 직육면체가 아니다. 따라서 전체 TE를 층별 기본값으로 설정하면 회계 등식은 맞지만 실제 층별 계수가 맞았다는 증거는 없다. 수학적 계산의 입력 출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

### 1.2 하층 열손실을 새 코팅의 낮은 효율로 오인하는 경우

같은 보고서 Table 5–6의 three-door 대조 차체 TE8은 무도장 소부 후 질량 변화 −0.15 lb였다. E2 three-door에서 관측 평균 차체 증가 3.48 lb에 대조 손실을 보정하여 3.63 lb를 사용한다. 4.76 lb 분출 고형분에 대한 보정 전 73.1%, 보정 후 76.3% (표 반올림 계산; 보고된 값 76.2%)이다. 약 3.15 percentage points 차이다. 이 0.15 lb를 일반 차량 보정 상수로 쓰면 안 된다. 근거: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

정의할 계측식:

$$M_{\mathrm{dep}}=(M_{\mathrm{after}}-M_{\mathrm{before}})-\Delta M_{\mathrm{blank}}.$$

동일 기판과 실러, 이전 도장·열이력을 갖는 대조의 \(\Delta M_{\mathrm{blank}}\) [kg]를 차감한다. 다층 wet-on-wet에서 단계 간 단순 차이를 새 층 고형분으로 기록하면 하층 증발이 새 층의 부착 감소로 들어간다. 실물 층별 질량·조성을 알고 싶으면 별도의 층별 witness coupon 또는 직접 계면 계측이 필요하다는 엔진 검증 제안이다.

### 1.3 유량·고형분·겹침·광학의 독립 계측과 잘못된 대리 변수

| 입력/관측 | 단위와 실제 측정 | 대표 오용/반증 계약 | 근거 URL |
|---|---|---|---|
| q_m(t), Q(t) | kg/s, m³/s; 실제 노즐 분출, 적산 유량을 직접 포집 질량/시간 또는 체적으로 교정하고 trigger와 동기화 | 펌프 토출량, 리턴·퍼지 포함 총 소비량을 부품 도포량과 동일시 금지 | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1001J70.TXT |
| w_s, φ_s | kg/kg, m³/m³; 희석 후 채취한 시료를 규정 건조 기준으로 측정 | 질량과 부피 분율, 원액과 혼합액, 건조와 실제 경화의 기준 혼용 금지 | https://www.iso.org/standard/73848.html ; https://www.iso.org/standard/77255.html |
| η_l | 부착 고형분 kg/분출 고형분 kg; 층별 대조 쿠폰과 독립 투입량 | 차체 전체 TE, VOC 포집효율 CE, 재순환까지 포함한 시스템 효율을 혼용 금지 | https://store.astm.org/standards/d5286 ; https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf |
| p, W, v, z, θ | m, m, m/s, m, rad; 중심선 간격·실측 fan 폭·TCP 속도·거리·각도 | 명목 overlap 1−p/W는 두께 균일성이나 추가 TE를 의미하지 않음. 단일 패스 2D 분포를 다른 경로에서 검증 | https://doi.org/10.1177/16878132241234185 ; https://doi.org/10.1016/j.elstat.2025.104042 |
| h_w | µm; wet gauge 또는 비접촉법, 종료 후 계측 시각 필수 | 계측 중 휘발, 안료 입자, 젖음성에 의한 체계 오차; 계측 위치가 다음 pass에 미치는 영향 | https://cdn.standards.iteh.ai/samples/71583/36763993a12148a7a17328dea6c0b8d5/ISO-2808-2019.pdf |
| 광학 응답 | 반사율/대비비, 다각도 색 좌표, gloss·haze·texture 별도 | 색상 하나·두께 하나·은폐율 하나로 외관 승인 금지 | https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/e2539 |

추가적인 규정용 분모 오용 사례: Indiana IDEM Toyota Motor Manufacturing Indiana 허가 자료 p.58에는 purge를 모두 포집한다고 가정한 자동 정전기 분무 0.95와 미포집 purge 조건의 0.75가 별도 표에 있다. 둘은 시험 조건별 시스템 배출 계산용 규약이지 해당 노즐의 고유 물리 전사효율을 실측한 두 값이라는 뜻이 아니다. https://permits.air.idem.in.gov/26585f.pdf (검색 인덱스에서 해당 표 확인; 허가서 전문·페이지 이미지 재검증은 not found. 이 보조 근거를 수치 보정에는 사용하지 않는다.)

## 2. (b) 지배식에서 가장 위험한 숨은 가정들

### 2.1 고형분 질량수지와 공간 커널의 독립성

기존 모델을 다음 형태로 제한한다. 시간 스텝 \(k\), 층 \(l\), 패치 \(j\)의 면적 \(A_j\) [m²], 분사량 \(D_{lk}\) [kg], 조건 \(u_k\):

$$\Delta S_{ljk}=D_{lk}\eta_l(u_k)g_{lj}(u_k),\qquad
g_{lj}\ge0,\quad\sum_jg_{lj}=1.$$
$$\Delta O_{lk}=D_{lk}(1-\eta_l(u_k)),\qquad
h_{d,lj}={S_{lj}\over\rho_{d,l}A_j}.$$

\(S\) [kg]는 보유 고형분, \(O\) [kg]는 목적 부품에 부착되지 않은 고형분(필터 배출이나 VOC 그 자체가 아님), \(\rho_d\) [kg/m³]는 지정 경화 후 실제 밀도, \(h_d\) [m]. 여기서 η는 부품 전체 TE로 정의되어 있으므로 이미 포함된 기하학적 이탈을 다시 곱하지 않는다. 큰 기준판 효율을 사용한다면 정규화 이전의 가시성/목표 이탈 항을 별도로 계산한다. 회계 정의 근거: https://store.astm.org/standards/d5286

**반증 1 — 전하 법칙 세 가지의 거의 같은 TE와 서로 다른 공간 지도.** Q. Ye, O. Tiedje, J. Domnick (2025), Journal of Electrostatics 134, 104042, §3.2–3.3, Table 1–2, Fig.6,8,9. 논문 비교는 물리 고충실도 모델에도 총량 검증만으로는 불충분함을 보여 준다. 해당 장비는 내부 하전 rotary bell이고 Table 1의 연구 조건은 벨 40000 rpm, 성형 공기 180 sl/min, 이격 150 mm, 유량 200 또는 400 mL/min, 전위 0–80 kV, 액체 밀도 1020 kg/m³이다. Fig.9는 200 mL/min·60 kV 조건. https://doi.org/10.1016/j.elstat.2025.104042 ; 공개 원문 https://publica-rest.fraunhofer.de/server/api/core/bitstreams/3310a237-6aaa-4332-bf83-b35a36bfdf51/content

| Fig.9 비교 모형 | TE % | 공간 관측과의 비교 |
|---|---:|---|
| 실험 | 94 | 기준 동적 두께 분포 |
| 전하 ∝ d³ | 94 | 저자 보고상 가장 잘 일치 |
| 전하 ∝ d² | 93 | 다른 분포 |
| 전하 ∝ d^1.5 | 89 | 다른 분포 |

\(d\) [m]는 액적 지름, \(Q_e\) [C]는 전하, \(Q_e=a d^n\)에서 \(a\) [C/m^n], \(n\) 무차원. Table 2의 수계 도료 EHD 모사에서 \(n=3.11,3.12,3.14,3.38\)의 조합별 결과가 보고된다. 이는 직접 측정한 보편적 상수가 아니라 해당 breakup 계산으로 도출한 관계이고 타 장비의 기본값으로 쓰지 않는다. 전하량 단위와 d 단위의 변환 없이 피팅 상수를 이전하면 안 된다. 같은 Fig.9가 아니라 다양한 입력의 Fig.8 및 별도 검증을 요구한다. 출처: 위 DOI 및 PDF.

[유도] 같은 총량 \(\int_A h_d\,dA\)에서 국소 편차는 상쇄된다. 면적 동일한 두 패치의 가상 두께 [20,40] µm와 [30,30] µm는 평균 30 µm지만 두 지도의 RMSE는 10 µm다. 최소 25 µm라는 **합성 기준**이라면 합격 면적 비율은 각각 1/2과 1이다. 이 수치 예는 논문 실측값이 아니라 질량만 맞추는 검증의 결함을 보여 주는 반례다.

[제안] \(\mathrm{RMSE}_{A,l}=\sqrt{\sum_j A_j(\hat h_{lj}-h_{lj})^2/\sum_j A_j}\) [µm] 및 경계·중앙 편향을 별도 사용한다. 유효 면적 분모에서 미측정 영역을 정상 판정으로 넣지 않는다. η 보정에 사용한 지도에서 η와 커널 정확도를 동시에 독립 검증했다고 주장하지 않는다.

### 2.2 각도 및 겹침: 피팅이 좋아 보여도 일반화에 실패할 수 있다

Chengdong Li, Weihao Sun, Jianying Jin, Shuang Liu & Xu Tian (2024), Advances in Mechanical Engineering 16(3), DOI 10.1177/16878132241234185. 정적 기울임 분사에 타원 이중 Gaussian 합을 적용; 1 s, 이격 200 mm, 0/10/20/30°의 실험에서 X/Y축 두께를 자기식 두께계로 계측. Tables 1–2 및 실험 검증 절에는 축별 관측치가 있다. 연구는 X보다 Y 방향 피팅이 덜 좋고 기울임 각도 증가 시 정확도가 다소 감소했다고 기술한다. 또한 여러 시편 중 결과가 가장 좋은 시편을 골라 측정한 절차가 명시되어 있다. 독립 검증 패널 분리와 불확도: not found. https://journals.sagepub.com/doi/full/10.1177/16878132241234185

이 연구는 Gaussian이 항상 실패한다는 증거가 아니다. 도포 커널의 복잡도 증가가 설명력을 개선할 가능성을 제공하나, 같은 관측치에서 계수를 최소제곱 적합하고 결과가 좋은 시편을 선택하면 미래 시편의 분포 오류를 낙관할 수 있다는 비판이다.

[제안] 정적 커널 \(G\) [m⁻²]의 두 봉우리가 필요한 경우
$$G=\alpha G_1+(1-\alpha)G_2,\quad 0\le\alpha\le1,\quad\int G_i\,dA=1.$$
\(G_i\)는 각 중심·폭·방향을 갖는 비음수 커널. α는 혼합 가중치다. 횡방향 FWHM이 다봉이면 단일 폭 정의가 불안정할 수 있으므로 전체 profile과 피치를 저장한다. 단일·이중 Gaussian 및 실측 히스토그램을 **같은 독립 패널**에서 비교하여 더 단순한 것이 충분하면 그대로 둔다.

반복 겹침 \(O_{\mathrm{nom}}=1-p/W\)에서 p,W [m], W의 정의를 고정한다. 만약 총량을 이미 알고 있다면 겹침은 면적 배분 문제이지 새로운 도료 생성 항이 아니다. 상대 겹침 보정 \(1+O_{\mathrm{nom}}\)을 무조건 부착 질량에 곱하면 보존식이 파괴되는 코드 반례를 만들 수 있다. 다중 패스의 비선형 변화는 별도 실험으로 식별한다. 근거 및 구현 제안: https://doi.org/10.1177/16878132241234185 ; https://doi.org/10.1016/j.elstat.2025.104042

### 2.3 선택적 전사: 총 고형분이 같아도 안료 조성이 달라질 수 있다

Tachi (2018), Journal of the Japan Society of Colour Material 91(6), 198–205, review, https://doi.org/10.4011/shikizai.91.198 ; 수계/용제계 비교 원 연구 Tachi (2007), 80(8),329–335, https://doi.org/10.4011/shikizai1937.80.329 . 분무 중 액적 크기에 따라 플레이크 포함량과 크기가 달라질 수 있으며 부착되는 액적 집단의 선택성 때문에 도막 조성이 원액과 일치하지 않을 수 있다는 메커니즘을 다룬다. 리뷰는 작은 액적의 전사 개선이 플레이크 함량·크기를 감소시키는 방향도 논의한다. 이 메커니즘이 모든 도료에서 같은 크기로 발생한다는 뜻은 아니다.

[제안/유도] 건조 고형분을 바인더 r, 안료 p 등 성분 a로 나누면 \(w_a\) [kg 해당 고형분/kg 습도료], \(\sum_a w_a=w_s\):
$$\Delta S_a=q_m w_a\eta_a\Delta t,\quad
f_{p,\mathrm{dep}}={w_p\eta_p\over\sum_a w_a\eta_a}.$$
\(f_p\)의 분모는 부착 고형분 합계, 무차원이다. η_p=η_r일 때만 입력 안료 비율이 그대로 유지되는 단순 극한이 성립한다. 안료별 η와 색상 모델의 숫자 계수: **not found**. 성분별 모형은 독립 조성 분석 및 분사 조건 데이터 없이는 자동으로 활성화하지 않는다. 질량만 확인된 색상 도료에는 광학 품질 unsupported를 반환할 수 있어야 한다.

### 2.4 습막과 층간 이동 — 독립 단일 지수 건조의 반증

Tachi (2007), J. Jpn. Soc. Colour Mater. 80(4),149–156, Table 1, Fig.1–2, §2.2–2.4. 수계 무안료 1층과 금속성 2층에서 첫 flash 조건을 변화시켰다. 2층에서 1층으로의 휘발성분 이동이 1층 flash 증가에 따라 커졌으며, 건조 중 배향 변화는 실험상 추정 임계 점도 약 2 Pa·s의 상하에서 반대 경향을 보였다. 이 값은 그 물성·배향 지표에만 해당한다. https://doi.org/10.4011/shikizai1937.80.149 ; https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf

[제안] 특정 패치의 각 층 휘발분 \(V_l\) [kg]와 용제 성분 \(r\)의 이동 \(F_{l\to m,r}\) [kg/s]을 저장한다. 단순화한 이산 보존식:
$$V_{l,r}^{k+1}=V_{l,r}^{k}+\Delta t\left(J_{l,r}-E_{l,r}+\sum_{m\sim l}F_{m\to l,r}-\sum_{m\sim l}F_{l\to m,r}\right).$$
\(J\)는 실제 도착한 휘발분, \(E\)는 외부 증발, \(m\sim l\)은 인접 층. 내부 이동 합은 전 층 합계에서 상쇄되고 E는 외부 계정으로 간다. 예시 closure:
$$F_{l\to m,r}=A_{lm}k_{lm,r}\max(0,c_{l,r}-K_{lm,r}c_{m,r}).$$
\(A_{lm}\) [m²], \(k_{lm,r}\) [m/s], \(c\) [kg/m³ 막], 분배계수 K 무차원. 양방향을 별개로 피팅할 경우 평형과 질량보존을 함께 제약한다. \(\Delta t\) 중 유출은 가용량을 초과하지 않도록 보존적 적분 또는 서브스텝을 사용한다. 위 closure는 이번 제안이며 Tachi가 이 계수식을 검증했다는 뜻이 아니다. 실제 3층의 독립 \(k,K\) 및 온도·조성에 따른 값: not found.

[반대 조건] 내부 이동량이 계측 불확도보다 작거나 제품 목적이 전체 건조 고형분 총량이라면 결합식을 도입하지 않아도 될 수 있다. 반면 층별 잔류 용제나 배향·계면 품질을 요구할 때 전체 합계가 맞는 것은 무의미하다. 비교용 수학적 모델:
$$\varepsilon_{\mathrm{cross},l}={\int \sum_{m\sim l}(F_{m\to l}+F_{l\to m})dt\over M_{\mathrm{volatile,in},l}}.$$
분자/분모 kg, 무차원. 분모 0이면 not applicable. 모든 공정 공통 임계 ε: not found. 제품별 영향과 측정 가능한 최소 이동량으로 판정한다.

### 2.5 삼층 외관은 최종 DFT 합이 같아도 달라질 수 있다

Shuji Yomo & Kazuyuki Tachi (2021), Coatings 11(2),211, 실험 §2.2–2.5, Table 6–7 및 Figs.7–14. 세 층별 단독 포일을 계량해 클리어의 흐름/레벨링 정지 시각 이후의 수축을 측정하고 삼층 패널 외관과 비교했다. 시험 조건은 수계 P/B, 용제계 C, 140°C 30분 소부. 단층 포일 목표 건막 P 20, B 15, C 35 µm, 분무 부스 23°C·RH 68%, 포일 측정 반복 n=3. 이는 목표 두께가 같아도 수축 이력을 무시하면 외관 결과를 설명할 수 없을 수 있다는 직접적인 시험 구조다. https://doi.org/10.3390/coatings11020211 ; https://www.mdpi.com/2079-6412/11/2/211

논문의 Equation (1) 정의를 보존:
$$\omega_l=100{Y_l-Z_l\over Z_l-X_l},\qquad
D_\omega=|\omega_P-\omega_B|+|\omega_B-\omega_C|.$$
\(X\) [g]는 빈 포일, Y [g]는 clear leveling stop 시각 \(t_C\)에 해당하는 열이력 후 질량, Z [g]는 30분 소부 후 질량. \(\omega_l\) [%]의 분모는 **최종 건조막 질량**이며 초기 습막 질량이나 길이 수축률이 아니다. \(D_\omega\)는 %p 차이의 합이다. 선정 조합에서 \(t_C=270–450\) s, \(\omega_P=1.4–2.5\%\), \(\omega_B=1.3–4.2\%\), \(\omega_C=0.8–7.9\%\)로 Table 6의 최소/최대. 이 범위는 특정 소재 조합에 국한한다.

| Table 6–7 중 반증에 필요한 조합 | t_C s | D_ω (계산, %p) | Wa (논문 원 기기 지표) |
|---|---:|---:|---:|
| 1: WP/WB-1/SC-1 | 270 | 5.1 | 28.5 ± 2.3 |
| 3: WP/WB-3/SC-1 | 270 | 1.7 | 18.7 ± 1.1 |
| 5: WP/WB-1/SC-2 | 310 | 3.2 | 21.3 ± 1.4 |
| 7: WP/WB-1/SC-4 | 450 | 6.5 | 46.0 ± 2.4 |

출처: https://www.mdpi.com/2079-6412/11/2/211 . ±는 원표 표시를 유지했으며 계측의 95% 확장불확도라는 확인은 not found. Wa는 wavescan 기기의 해당 외관 지표이며 µm 단위 두께나 은폐율로 변환하지 않는다.

[쟁점] 수축 차이와 Wa의 관측 관계는 해당 조합에서의 근거이지 전체 산업 보편 선형 법칙은 아니다. 이 자료의 조성 차이에는 반응 및 유동 특성 변화도 포함된다. D_ω만으로 회귀한 모델은 새 바인더·두께·열이력에 독립 검증해야 한다. 저자들은 동일 연구 안에서 고전단 점도와 외관의 상관이 약했던 경우도 기술했다. 따라서 점도 하나 또는 수축률 하나로 품질을 확정하지 않는다. 출처: 위 DOI §3.3.

### 2.6 광학: ‘은폐됨’, ‘같은 색’, ‘같은 외관’은 다른 사건이다

표준 K–M은 기존 보고서의 불투명 확산광에 제한한다. 두께 d [m], 흡수 K, 산란 S [m⁻¹]의 homogeneous two-flux에서 무한 두께 반사율 \(R_\infty\)로부터
$$K/S={(1-R_\infty)^2\over2R_\infty}.$$
이는 무차원 비율이며 K와 S의 개별 값을 결정하지 못한다. 따라서 두꺼운 색상칩 반사율 하나로 두께에 따른 피복을 예측하려는 역문제는 비식별이다. 두께별 흑백 기판 독립 반사 시험 필요. 기존 이론: Paul Kubelka (1948), JOSA 38,448–457, https://doi.org/10.1364/JOSA.38.000448 ; ISO 6504-1:2019 https://www.iso.org/standard/70902.html . 실제 P/B/C 층별 가시광 K,S 및 불확도: not found.

[제안] 지표를 분리한다.
$$CR_l={Y_{l,\mathrm{black}}\over Y_{l,\mathrm{white}}},\quad
C_{\mathrm{th},l}={\sum_j A_j{\bf1}(h_{d,lj}\ge h_{\min,l})\over\sum_j A_j}.$$
CR의 두 Y는 동일 기하·두께·광원 조건에서 같은 스케일의 광도 반사값이며 \(Y_\mathrm{white}>0\); \(C_\mathrm{th}\)는 면적 기준 두께 충족률, \(h_{\min,l}\)은 제품 요구 두께 [µm]. 서로 다른 분모이며 하나에서 다른 하나를 계산하지 않는다. 클리어의 기판 은폐 CR을 클리어 품질 점수로 쓰지 않는다.

ASTM E2194-14(2025) §5.4는 세 각도 색상값이 같아도 광택·orange peel·texture·플레이크 배향 때문에 육안 일치가 아닐 수 있음을 명시한다. ASTM E2539-25는 간섭성 플레이크의 다각도 측정에 관한 별도 규격이다. 공개 공식 scope/significance 확인, 유료 전문 열람은 not found. https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/e2539

Tachi의 실험 Fig.1에서 \(R=L[30,-60]/L[30,+60]\)는 특정 광학 기하에서 두 L값의 비율이며 플레이크 평행 배향의 대리지표다. 이를 흑백 대비비나 표준 다각도 flop index와 동일시하면 안 된다. https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf

**영결과와 선택적 결합:** S. Amookht, S. G. Kandi, M. Mahdavian & S. Moradian (2013), Progress in Organic Coatings 76,1325–1328, Table 1, 14개 서로 다른 두께의 시편. 경화한 primer 위 solvent-borne metallic basecoat 및 wet-on-wet clear 조합에서 clear 두께 변화에 따른 배향·flop·텍스처 변화가 없었다고 보고했다. 반면 일부 외관 지표는 달랐다. 저자 보고의 최적 clear 두께 75.3±1.8 µm는 이 사례의 결과이며 일반 레시피 권고로 사용하지 않는다. 출처: https://doi.org/10.1016/j.porgcoat.2013.04.009 ; https://www.sciencedirect.com/science/article/pii/S0300944013001033 . 출판사 검색 인덱스의 초록·방법·결론을 확인했지만 직접 원문 열기 403, 전 Table 1 및 신뢰구간·검정력 확인: not found.

이 영결과는 Tachi의 2단 수계 베이스 실험과 모순이 아니다. 서로 다른 재료, 이동하는 성분, 하층 경화 상태 및 지표다. 광학적 영향이 관측되지 않았다는 사실을 분자 확산이 0이라는 증거로 해석하거나, 반대로 모든 층간 이동이 육안 색차를 만든다고 선언하는 것은 모두 오용이다. 본 엔진은 관측 목적별 결합/비결합을 선택한다.

## 3. (c) 공개 계수 범위의 의미와 운영 한계

다음 표는 **실험된 조건** 또는 관측 조합의 최소/최대만 표시한다. 이들은 제품 안전 한계나 그 사이 모든 조합이 검증되었다는 의미가 아니다.

| 변수 | 특정 범위·조건 | 적용 불가 또는 미확인 | 출처 URL |
|---|---|---|---|
| 3-Wet 전체 TE | Ford MAP 네 조합 71.6–76.2%; 실제 생산 차체, E1/E2 및 3/5-door 조합 | P/B/C 별 η 범위: not found; 회수·폐기물·VOC로 직접 전용 금지 | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf |
| 전하 exponent n | Ye 등 2025 수계 breakup 모델 3.11–3.38, 고정 벨 40000 rpm·SA 180 sl/min, 조합별 조건 | 다른 장비, 도료, 하전 방식 또는 직접 측정 계수: not found | https://doi.org/10.1016/j.elstat.2025.104042 |
| 실측 유량·비휘발분 | Tachi 2007 1층 360 mL/min·19.0%, 2층 320 mL/min·19.3%; 공기 650 L/min; 이격 30 cm, 19.0±0.2°C, RH 47±3% | 이 값은 P/C가 아니라 2단 베이스의 시험 설정; 다른 습도·도료 이전 금지 | https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf |
| 층간 flash 및 점도 | Tachi 시험 flash 1.5/3/5/7/10/15 min 또는 80°C 10 min; 배향 추정 임계 약 2 Pa·s; 점도 측정 25.0±0.1°C, 비휘발분 19.9–41.3%의 회수 시료, 전단율 0.01/0.1/1 s⁻¹ | 실험의 배향 임계일 뿐 sag 임계가 아님. 다른 수지 및 점도 측정법의 동일 값 적용 금지 | https://doi.org/10.4011/shikizai1937.80.149 |
| 두께 커널 각도 | Li 등 2024, 0/10/20/30°; 정적 1 s, 거리 200 mm | 이동 패스·복잡 형상·다른 압력에서의 오차 한계: not found | https://doi.org/10.1177/16878132241234185 |
| 레벨링 정지 및 수축 | Yomo & Tachi 2021, t_C=270–450 s, 위 §2.5 조합별 ω; 140°C | 타 경화 온도, 점도, 조성의 범용 레벨링 계수: not found | https://doi.org/10.3390/coatings11020211 |
| 층별 광학·휘발 이동 | 독립 \(K,S,k_{lm},K_{lm}\), 안료별 η, 삼층 전역 sag 임계 | not found | 검색한 광학/층간 연구: https://store.astm.org/e2194-14r25.html ; https://doi.org/10.4011/shikizai1937.80.149 ; https://doi.org/10.3390/coatings11020211 |

[제안] 모델 유효 영역은 장비, 도료, 희석, 재료 lot, 자세, 온습도, 속도/피치, 하층 상태, 플래시 및 경화 이력의 조합 목록으로 등록한다. 범위 밖은 not_supported; 실측 없이 보간한 범위는 exploratory; 조건별 검증을 마친 범위만 validated. 광학 금속성/간섭성, 층간 용해, sag, pinhole, 기포, 박리, 복잡한 전기장에 따른 wrap-around까지 일반 단일 커널로 검증했다는 주장은 not found. 특정 threshold를 임의로 만들지 않는다.

## 4. (d) 공개 원시 자료의 신규 발견 — 무엇이 실제로 비교 가능한가

### 4.1 Ford MAP 층별 중량 쿠폰: 기존 자료 공백을 부분적으로 메운다

JLB Industries (2021), Ford MAP November 2021, §3–4, Diagram 1 및 Table 7–13 (인쇄 pp.11–17). E2 시험의 별도 전착 쿠폰을 실제 생산 분사 프로그램에 노출하고 부스 출구·소부 전·소부 후 질량을 측정했다. 패널은 차체에 부착되어 이동한다. 여기서는 각 층의 대표 1개와 비교 가능한 모든 반복의 원표 위치를 제공한다. 질량 단위 g, 열 이름은 공정 의미로 통일(베이스 원문에서 소부 후 P5로 표기). https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

| 쿠폰 ID (층) | 무도장 | 부스 출구 | 소부 직전 | 소부 후 | 출구 잔류 휘발분 (차, g) | 소부 후 부착량 (차, g) |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 187.948 | 189.208 | 189.142 | 189.000 | 0.208 | 1.052 |
| B1 | 188.119 | 189.228 | 189.104 | 188.952 | 0.276 | 0.833 |
| C1 | 187.181 | 190.069 | 189.907 | 189.229 | 0.840 | 2.048 |

원자료 위치: P Table 7 및 11, B Table 8 및 12 (clear 구간 이동은 Table 9), C Table 10 및 13. 각 그룹의 원표에는 4개의 반복 ID가 있다. **각 쿠폰은 세 층이 모두 도포된 동일 쿠폰이라는 뜻이 아니다.** 이 자료는 층별 잔류 휘발분 및 경화 후 질량 변화의 실제 관측으로 활용하되, 삼층 계면 이동·층별 TE의 직접 시험으로 해석하지 않는다. 출처: 위 보고서 URL.

해당 표의 \(r_l=(m_{\rm exit}-m_{\rm baked})/(m_{\rm baked}-m_0)\) [g 잔류 휘발 성분/g 소부 후 도막]을 계산하면, 원표 네 반복의 관측 범위는 P 0.111–0.202, B 0.318–0.368, C 0.392–0.410. 서로 다른 증발계수 k를 바로 식별하는 데이터는 아니다. 구간별 실제 체류 시간 및 시간별 경계조건을 알아야 한다. 예를 들어 도장 OFF, 이동 무시, 단일 지수 가정일 때만
$$k_{\rm eff}={1\over t_2-t_1}\log{m_1-m_{\rm baked}\over m_2-m_{\rm baked}}.$$
m [g], t [s], k [s⁻¹]. 실제 시각/온습도가 없는 구간에서 수치 k를 역산하지 않는다. 분자·분모가 양수인 경우에만 적용한다. 단일 지수 적합은 층간 이동이나 다중 용제 조성의 직접 증거가 아니다.

Table 11–13의 E2 material properties와 평균 film build:

| 층 | ρ_liq lb/US gal | w_s kg/kg | φ_s m³/m³ | 원표 평균 film build mil | 환산 µm | 고형분 밀도 lb/gal (표의 계산값) |
|---|---:|---:|---:|---:|---:|---:|
| P | 9.60 | 0.5545 | 0.4950 | 0.71 | 18.03 | 10.76 |
| B | 8.22 | 0.5057 | 0.4460 | 0.75 | 19.05 | 9.32 |
| C | 8.31 | 0.5341 | 0.4900 | 2.05 | 52.07 | 9.05 |

1 mil=25.4 µm 단위 변환. 주의: 이들은 CE 시험의 material properties이며 §1.1 TE 차량 시험의 배치와 값이 다르다. 합쳐서 같은 시편의 시간 이력이라고 가정하지 않는다. 또 \(\rho_{\mathrm{solids}}=\rho_{\mathrm{liq}}w_s/\phi_s\)로 표에서 계산한 밀도이므로 독립 측정한 경화막 밀도라고 주장하지 않는다. 같은 표의 73.9% 전체 TE를 각 층 CE 계산에 적용한 것은 보고서의 환경 배출 계산 선택이다. 이를 개별 η의 실험값으로 인용 금지. 출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

위 보고서 후반의 E1 clearcoat INT/EXT 평균 film build는 0.67/2.18 mil (약 17.02/55.37 µm)로, 동일 표의 조성에도 내부·외부 평균이 크게 다르다. 이를 원인 식별이나 동일 경로 실험으로 볼 수는 없지만 전체 평균 하나로 공간 품질을 판정하는 모델에 대한 실제 경고 사례다. 같은 자료, 인쇄 p.24. 실제 좌표별 맵은 not found.

### 4.2 계량 불확도와 습막 도구의 숨은 편향

Ford 시험 보고서 §4에서 차체 weigh station은 0.05 lb보다 좋은 정확도로 기술되며, panel balance는 0.001 g 측정 능력으로 기술된다. 차체 저울의 교정·선형성 확인, 쿠폰 저울의 교정 추 및 blank 반복 사용이 있다. 단, 0.001 g 분해능을 95% 확장불확도라고 할 수 없다. 배치별 전체 U 및 두께계의 교정 성적서: not found. 출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

ISO 2808:2019 공개 미리보기, 인쇄 p.5, §4.2.2–4.2.4.1(페이지 이미지 확인): 기계식 습막 두께 측정은 최소 한 방향의 평탄성을 요구하고, 안료 입자 잔류에 의한 과소 측정과 wheel 젖음 문제에 의한 과대 측정 가능성을 다룬다. 일반 상용 comb gauge의 최소 눈금으로 5 µm를 제시한다. 이 값은 실제 측정 U가 아니라 눈금 사례다. 출처: https://cdn.standards.iteh.ai/samples/71583/36763993a12148a7a17328dea6c0b8d5/ISO-2808-2019.pdf ; 공식 레코드 https://www.iso.org/standard/71583.html

[제안] 측정 모델을 \(y=h+b_{\rm method}+b_{\rm time}+b_{\rm alignment}+\epsilon\) [µm]로 분리하고, 시간 오차는 실제 flash 중 변화율과 시간차로 예산화한다. comb 눈금이 5 µm인 상황에서 1 µm 합격을 단순 판독으로 선언하지 않는다. \(m_{\rm exit}-m_{\rm baked}\) 등 차분의 합성 불확도는
$$u^2(\Delta m)=u^2(m_1)+u^2(m_2)-2\operatorname{Cov}(m_1,m_2).$$
u는 표준불확도 [g], Cov [g²]. Taylor & Kuyatt (1994), NIST TN1297 §5–6, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty . 동일 계측기 영점·온도·위치의 상관을 무조건 0으로 두지 않는다. 차분의 정량 불확도 예산이 없으면 정확도 판정을 보류한다.

### 4.3 추가 공개 자료와 실패 진단에 쓰는 법

| 원문 및 자료 위치 | 검증 가능한 부분 | 검증 불가능하거나 주의할 점 |
|---|---|---|
| Ford 2021 Table 3–6,7–13, Diagram 1, §4, https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf | 실제 차량의 층별 분출량과 전체 건조 증가, 단계별 쿠폰 질량, 조성 | 동일 3층 쿠폰의 층별 질량 및 2D 두께 지도, 독립 η_l, 개별 측정 U와 초 단위 이력: not found |
| Tachi 2007 Table 1, Fig.1–2, §2.3–2.4, https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf | 수계 2단 베이스 비교, 계량 및 배향 프로토콜; 실제 각 층 경화 두께 7.0–7.3 µm, 포일 면적 52 cm², 밀도 1.11/1.18 g/cm³ | 세 층 primer/clear가 아님; 두께는 질량·밀도 기반 계산 정의이므로 같은 계량을 두 번 독립 검증으로 세지 않음; 개별 질량 원시 시계열·U: not found |
| Yomo & Tachi 2021 §2.4, Tables 6–7, https://www.mdpi.com/2079-6412/11/2/211 | 별도 단층 포일 질량 수축과 실제 삼층 외관 사이의 조건부 관계 | 실제 X,Y,Z 개별 g 원표 및 층별 map: not found; 상관만으로 독립적 인과계수 식별 금지 |
| Ye 등 2025 Fig.6,8,9, Tables 1–2, https://publica-rest.fraunhofer.de/server/api/core/bitstreams/3310a237-6aaa-4332-bf83-b35a36bfdf51/content | 동적 두께 profile과 전체 TE를 동시에 보는 음성 대조; 전위·유량 변경 | 원시 숫자 파일은 공개문에 없고 요청 시 제공한다고 표시; 실험별 확장불확도, 층별 3-pass map: not found |
| Li 등 2024 Tables 1–2, https://journals.sagepub.com/doi/full/10.1177/16878132241234185 | 기울기별 X/Y축 건조 두께 표를 통한 profile 평가 후보 | 가장 좋은 시편 선택 및 피팅 자료 재사용 위험; 단층 축 단면이지 2D 전면 지도·3층 독립 검증 아님 |
| Amookht 등 2013 Table 1, https://doi.org/10.1016/j.porgcoat.2013.04.009 | clear 두께가 일부 광학 지표에는 영향이 작았던 사례 | 전체 원시 표·등가성 검정·원문 계측 U: not found |

**요구 자료 최종 판정:** 층별 공개 전후 계량 쿠폰은 Ford 자료에서 **found**. 각 층 평균 건조두께 및 별도의 단일 패스 profile도 found. 동일한 3층 시편 ID에 연결되는 시각별 q_m, w_s, 층별 전후 계량, 습막 지도, 건막 2D 지도, 광학 지도, 개별 U를 한꺼번에 제공하는 독립 공개 검증 자료는 **not found**. 이것이 통합 모델의 실측 검증을 보류하는 결정적 이유다.

## 5. (e) 반증 가능한 held-out 검증: 모형이 틀렸음을 검출하도록 설계

### 5.1 공개 산업 데이터에서 가능한 부분 검증 — H-COST

본 제안은 Ford Table 3을 교육용 calibration, Table 4를 별도 조건 transfer-check로 사용하는 절차이다. 실제 공개값은 조사 중 이미 읽었으므로 여기서 결과를 진정한 블라인드 검증이라고 주장하지 않는다.

입력: E2 five-door의 관측 TE 73.9%를 동결한 **하나의 전체 TE**. E1 five-door의 P/B/C 공급 고형분 합 6.48 lb를 검증 입력으로만 사용. 예측 관측량은 E1 전체 차체 건조 질량 증가 \(\hat M=0.739\times 6.48=4.78872\) lb. 공개 응답 4.64 lb에 대해 오차 +0.14872 lb, 약 +67.46 g (1 lb=453.59237 g). TE 오차는 보고값 대비 +2.3 %p. 실제 재계산은 원시 미반올림 데이터를 쓰며 표의 수치로 인한 오차가 있다. 출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf Table 3–4. 이 계산은 **공개 결과를 이미 아는 사후 진단**이고 성능 합격/불합격 판정은 하지 않는다. E1/E2 차이는 통제된 한 요인 실험이 아니므로 특정 요인의 인과효과로 해석하지 않는다. 층별 TE는 이 방법으로 검증할 수 없다.

실제 held-out 버전: 검증 담당자가 다른 생산일/차종/배치의 공급량·장비·경계 조건만 제공하고 차체 증가량은 보관한다. 모델·계수·입력 이력·허용치 해시를 고정한 다음 공개한다. 초기 허용치 \(T_M\) [g]는 허용 도료 소모/폐기 비용 오차에서 독립적으로 배분한다. 실제 Ford 제품 허용치 및 해당 비교의 U: not found.

### 5.2 H-PROFILE — 같은 총량을 내는 잘못된 커널을 탈락시킨다

Ye 등 Fig.6/8/9를 근거로 공개 자료 재연 절차를 설계한다. https://doi.org/10.1016/j.elstat.2025.104042

| 항목 | 사전 고정 |
|---|---|
| calibration | Fig.8의 예: 60 kV·200 mL/min 조건의 독립 도포 지도 및 별도 질량 계측으로 단일 Gaussian/이중 Gaussian/실측 커널 적합 |
| held-out 후보 | Fig.8(d) 60 kV·400 mL/min; 벨 40000 rpm, SA 180 sl/min, 이격 150 mm; 필요 시 별도 전위 조건도 동결 |
| 추가 입력 이력 | 실제 시작/끝 좌표·시간별 TCP, 이동속도, trigger, w_s·ρ_d, 배치, 온습도, 경화 스케줄; 공개 자료로 모두 복원 가능한지: not found |
| 예측 | 절대 DFT 횡단 profile µm, 평균 및 최소두께, TE %p, 다봉 여부 |
| 관측 | Fig.8(d)의 실측 profile 또는 저자 제공 원자료; digitization uncertainty 별도, 원시 U not found |
| 실패 판정 | 동일 질량이어도 profile 허용치를 넘으면 공간 모듈 탈락; 절대 스케일 입력 부재 시 정규화 profile만 partial-check, 통합 합격 금지 |

가장 좋은 profile을 보고 나서 σ 또는 전하 법칙을 변경하면 그 응답은 calibration으로 편입하고 새로운 held-out을 사용한다. 다른 그림을 같은 측정으로 피팅했는지 확인하지 않고 독립 반복이라고 부르지 않는다. 공개 연구는 새 모델 구현의 완전한 블라인드 데이터셋이 아니다.

### 5.3 H-STACK — 새 실물 삼층 블라인드 실험 계약

다음 수치/조건 설계는 공정 운전 추천이 아니라 독립 검증 프로토콜 예시다. 실제 레시피는 도료 제조 및 현장 승인 범위에서 선택해야 한다.

| 시간/단계 | 검증에 필요한 입력 이력 | 모델의 독립 예측 | 독립 관측 |
|---|---|---|---|
| 시작 t0 | 기판/E-coat, 면적 A_j, 초기 질량·수분·표면 | 초기 상태 복원 | 무도장 대조 및 초기 두께 |
| P pass 1..n_P | 타임스탬프 q_m(t), 희석 후 w_s, η 보정 근거, TCP/피치, 부스 공기, 자세 | 패치별 S_P,V_P, WFT | 별도 포일 중량·습막 지도 |
| flash P→B | 종료시각·온습도·풍속, 하층 경화/점도 | V_P(t), 층간 이동 전 상태 | 별도 동일 이력 시편 |
| B pass 1..n_B | B의 동일 독립 입력, 금속성 여부·안료 lot | S_B,V_B, 배향/광학 상태(계수 있을 때) | 베이스 전용 쿠폰, 다각도 반사 |
| flash B→C | 시간 이력, 하층 잔류량 | 휘발분·점도 상태 | 중간 단계 쿠폰 또는 비접촉 |
| C pass 1..n_C | C 노즐 로그·경로·조성 | S_C,V_C,WFT | 클리어 쿠폰 및 습막 |
| 공동 소부/각 층 경화 | 시간별 실제 온도, 전환 이벤트, 레벨링 정지 자료(필요시) | 층별 DFT 및 총량, 예측 가능한 품질 지표만 | 동일 위치 단면·층별 지도·광학·외관, 계측 U |

각 검증군은 한 패널 일부 좌표를 무작위로 떼어내는 대신 독립 차체/패널/lot 전체로 구성한다. 피치·자세·flash 중 적어도 하나를 교정군과 독립적으로 조합하고, 합법적인 안전·품질 운전 범위 안에서 시험한다. 실험 조건 예시의 근거는 Ford 실제 쿠폰 단계 계측, Tachi 2단 flash 조작, Yomo & Tachi 공동 소부 시험: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://doi.org/10.4011/shikizai1937.80.149 ; https://doi.org/10.3390/coatings11020211 . 본 H-STACK 실험은 실행하지 않았다. 실제 초 단위 레시피 및 held-out 실측 응답: **not found**.

### 5.4 모델 경쟁과 허용 오차 사전 계약

각 반응에 세 모델을 병렬 평가한다: M0=총량 일정 η, M1=조건별 커널+독립 층 휘발 재고, M2=층간 이동/수축 또는 배향 결합. 같은 검증 패널 및 동일 입력을 쓰며 더 복잡한 모형은 측정된 추가 상태와 별도 예측 이득이 있어야 채택한다. 계산 자원과 레버 민감도를 별도 기록하고, 데이터가 없으면 M2를 기본 활성화하지 않는다.

정의:
$$e_i=\hat y_i-y_i;\quad
\mathrm{Bias}=\sum_i a_i e_i/\sum_i a_i;\quad
\mathrm{RMSE}=\sqrt{\sum_i a_i e_i^2/\sum_i a_i}.$$
a_i는 지도에서는 패치 면적 [m²], 쿠폰별 반복에서는 1. e 단위: 질량 g, 두께 µm, TE %p, CR 무차원, Wa 해당 기기 지표, 색좌표별 오차 무차원. 서로 다른 단위를 무가중 합산하지 않는다. 관측된 최소 두께와 예측 합격 면적 및 미측정 면적을 별개 보고한다.

사전 합격 규칙 [제안]: 제품 규격과 해당 모델 사용 목적의 오차 예산에서 지표별 T를 선택하고, 검증 응답을 열기 전 확정한다. 예시로 제품 DFT 허용 반폭 10 µm 중 모델에 4 µm를 배정했다면 T=4 µm이다(합성 예시, 산업 표준 아님). 합성 오차 불확도 U_e [µm]를 별도 동결하며, \(|e|+U_e\le T\)는 합격, \(|e|-U_e>T\)는 불합격, 나머지는 불확정으로 판정한다. U_e가 T보다 큰 경우 측정능력을 먼저 개선한다. 측정불확도 지침: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty . 이 가드밴드 자체는 본 연구의 정책 제안이다.

결합 효과가 없다고 승인하려면 단순히 p>0.05를 쓰지 않는다. 최소 의미 차이 δ를 제품 목적별 사전 정의하고, 짝지은 독립 시편의 결합 유무 효과 \(\Delta\)의 불확도 구간 전체가 [−δ,+δ] 내에 들어오는지 검토한다. 구간이 넓으면 ‘효과 없음’이 아닌 ‘결론 불충분’이다. 실제 3층 equivalence 시험 및 보편 허용 δ: not found. 이 판정 방법은 엔진 시험 설계 제안이며 Amookht 연구가 이러한 동등성 검정을 수행했다는 주장이 아니다.

### 5.5 구현 실패 주입 시험 [제안]

| 실패 주입 | 관측되어야 할 판정 |
|---|---|
| 전체 TE가 같지만 두께 배분을 바꿈 | 질량 장부 PASS / 공간 지도 FAIL |
| 다른 층의 η를 서로 보상해 합계만 맞춤 | 층별 효율 UNSUPPORTED 또는 층별 관측 FAIL |
| 무도장 하층 증발을 새 층 부착 손실로 처리 | blank 계정 검증 FAIL |
| flash 종료 직전과 후의 time history를 삭제 | wet-film 및 외관 예측 UNSUPPORTED |
| 피치를 바꾸고 overlap 보정으로 질량 생성 | 질량보존 FAIL |
| 색·반사율은 같지만 metallic 배향·광택을 바꿈 | 단일 optical coverage만으로 품질 PASS 금지 |
| 공정 시간 틱이 여러 pass/flash 경계를 건너뜀 | 이벤트 분할 적분, 스텝 수렴 확인; 검증 전 정확도 PASS 금지 |
| 선택된 좋은 시편만 보정 및 검증에 재사용 | 독립 검증 INVALID |
| 계측 U 미확보 | 물리 정확도 UNKNOWN; 코드 보존 테스트와 구별 |

## 6. 증거의 반대편을 어디까지 확보했는가

| 분류 | 조사 판정 |
|---|---|
| 방법 실패 및 숨은 가정 | found: 같은 TE에서 공간 profile 불일치(Ye 등); 전체 TE로 층별 효율 비식별(Ford 수치의 수학적 귀결); 층간 이동에 따라 배향 반응 방향 변경(Tachi); shrinkage mismatch에 따른 외관 차이(Yomo & Tachi) |
| 영결과 | found: 특정 wet-on-wet B/C 조건에서 clear 두께 변화가 배향/flop/texture에 영향 없었다는 Amookht 등 보고; 동등성 검정과 직접 확산량 증거 not found |
| 재현 실패 | 동일 P/B/C 통합 축약 모델을 여러 독립 연구소가 동일 입력·방법으로 검증해 실패한 공개 replication: not found |
| known misuse | 규정용 전체 TE 또는 purge 가정이 들어간 계수를 노즐/층별 물성으로 전용, 좋은 시편 선별의 일반화 문제, 습막 comb 눈금과 U 혼용. 앞서 인용한 자료의 구체적 계산·절차를 기반으로 한 비판이며 특정 연구자의 의도적 조작을 주장하지 않음 |
| 반대 결론이 성립하는 조건 | 총 건조 질량·비용이 유일한 목적이고 총량 η가 해당 부품에서 독립 검증됐다면 M0 가능. 특정 조합에서 층간 영향이 목적 지표에 대해 작게 검증되면 M1의 독립 층 근사 가능. 고정 대칭 커널은 단일/다중 패스 공간 검증을 통과할 때에만 가능 |
| 문헌 범위 | 실제 자동차용 도료·일반 분무 연구 및 공식 표준 위주. 배터리 전극 slurry·slot die·분체·침적·전착 등 다른 적용 방식에 그대로 이전할 근거: not found |

조사 방법 및 제한: GitHub 기존 보고서 직접 열람 후 일반 웹에서 automotive 3-Wet transfer efficiency test, weighed panels, interlayer migration, metallic flake orientation, rotary bell charge models, tilted spray Gaussian fit, coating thickness metrology, wet-on-wet null results 등의 검색을 수행했다. Ford 및 Fraunhofer·J-STAGE PDF 본문 추출을 확인했고 각각 페이지 이미지 호출을 시도했으나 캐시 오류로 화면 확인에 실패했다. ISO 2808 공개 미리보기 p.5는 페이지 이미지로 확인했다. Yomo & Tachi의 공개 표는 출판사 검색 인덱스로 확인했으나 직접 접근 429; Amookht 전문은 403으로 제한되어 초록·인덱스 본문만 사용했다. Li의 공개 본문과 표 위치를 확인했으나 모든 개별 수치·측정 불확도를 추출하지 않았다. 따라서 PDF 숫자는 텍스트 추출 기반이며 실제 데이터 등록 전 원본 표 이미지와 이중 대조해야 한다. 특허·업체 홍보의 고효율 주장을 독립 실험으로 채택하지 않았다. 새 실측 시험이나 코드 실행 검증을 수행한 것은 아니다.

주요 신규 참고 문헌 서지 및 원문 링크:
- JLB Industries, LLC (2021), Ford MAP November 2021 environmental testing program, Michigan EGLE 공개 시험 보고서. https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf
- Q. Ye, O. Tiedje, J. Domnick (2025), Influence of droplet charge on spray painting with a high-speed rotary bell, Journal of Electrostatics 134,104042. https://doi.org/10.1016/j.elstat.2025.104042 ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/3310a237-6aaa-4332-bf83-b35a36bfdf51/content
- C. Li, W. Sun, J. Jin, S. Liu, X. Tian (2024), Numerical simulation and experimental study of dip angle spray film thickness under elliptical double Gaussian sum model, Advances in Mechanical Engineering 16(3). https://doi.org/10.1177/16878132241234185
- K. Tachi (2007), Mechanism of Aluminum Flake Orientation in Metallic Waterborne Basecoat Applied in Two-Coat Process, J. Jpn. Soc. Colour Mater. 80(4),149–156. https://doi.org/10.4011/shikizai1937.80.149 ; https://www.jstage.jst.go.jp/article/shikizai1937/80/4/80_149/_pdf
- K. Tachi (2007), Differences in Color and Aluminum Flake Orientation between Metallic Waterborne and Solventborne Basecoats, J. Jpn. Soc. Colour Mater. 80(8),329–335. https://doi.org/10.4011/shikizai1937.80.329
- K. Tachi (2018), Mechanisms of Color Variation of Automotive Metallic Finishes, J. Jpn. Soc. Colour Mater. 91(6),198–205, review. https://doi.org/10.4011/shikizai.91.198
- S. Yomo & K. Tachi (2021), Improving the Appearance of a 3-Coat-1-Bake Coating Film by Minimizing the Shrinkage Difference between the Three Layers, Coatings 11(2),211. https://doi.org/10.3390/coatings11020211
- S. Amookht, S. G. Kandi, M. Mahdavian, S. Moradian (2013), The effect of clear coat and basecoat interdiffusion on the appearance of automotive coating system, Progress in Organic Coatings 76(10),1325–1328. https://doi.org/10.1016/j.porgcoat.2013.04.009
- ISO 2808:2019, Paints and varnishes — Determination of film thickness. https://www.iso.org/standard/71583.html ; https://cdn.standards.iteh.ai/samples/71583/36763993a12148a7a17328dea6c0b8d5/ISO-2808-2019.pdf
- ASTM E2194-14(2025), E2539-25, multiangle color measurement. https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/e2539

## 7. 우리 공통 엔진에서 무엇을 바꿀 것인가 — 최종 권고와 출처

아래는 이번 비판 시각에서 추가 또는 강화할 사항이다. 정확도 승인과 구조 채택을 분리한다.

| ID | 이번 시각이 바꾸는 사항 | 근거 URL |
|---|---|---|
| C01 | 전체 TE와 층별 TE를 다른 관측 타입으로 저장; 비식별 계수 역산 금지; 층별 witness coupon 및 blank | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf |
| C02 | 새로 발견한 Ford Table 7–13 실제 전후 계량을 부분 검증 후보로 등록. 동일 3층 raw map으로 승격 금지 | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf |
| C03 | 전체 질량 및 지도 오차를 별도 검증 칸으로 관리; 동일 TE의 잘못된 공간 커널을 명시적으로 탈락 | https://doi.org/10.1016/j.elstat.2025.104042 |
| C04 | 다봉·비대칭 커널 옵션, 최적 시편 선별/동일 자료 재적합을 독립 검증으로 인정하지 않음 | https://doi.org/10.1177/16878132241234185 |
| C05 | 안료 선택적 부착과 각도 의존성 때문에 metallic optical quality를 별도 모델/계측으로 분리 | https://doi.org/10.4011/shikizai.91.198 ; https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/e2539 |
| C06 | flash 상태에 하층 잔류량·온도·이력·층간 이동 옵션을 추가; 재료별 독립 계수 없으면 결합 정량 예측 보류 | https://doi.org/10.4011/shikizai1937.80.149 |
| C07 | 소부 후 총 두께로 외관을 보증하지 않음. shrinkage mismatch와 레벨링 종료 시각을 필요 조건에 따라 평가 | https://doi.org/10.3390/coatings11020211 |
| C08 | clear 두께 증가나 결합 복잡도 증가가 모든 품질 지표를 개선한다는 가설 폐기; 독립 모델 충분성도 검증 | https://doi.org/10.1016/j.porgcoat.2013.04.009 |
| C09 | 습막 기계 측정 편향·시간 지연·불확도 계약; 계측 해상도보다 작은 사후 합격치 금지 | https://cdn.standards.iteh.ai/samples/71583/36763993a12148a7a17328dea6c0b8d5/ISO-2808-2019.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| C10 | H-COST/H-PROFILE/H-STACK을 별도 시험으로 사전등록, 데이터 부족·범위 밖·실패를 다른 상태로 기록; 실제 독립 통합 정확도 승인 보류 | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://doi.org/10.1016/j.elstat.2025.104042 ; https://doi.org/10.3390/coatings11020211 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
