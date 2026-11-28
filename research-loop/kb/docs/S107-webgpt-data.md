---
id: S107-webgpt-data
question_id: S107
domain: semiconductor-processes
source: webgpt-data
title: 스퍼터 증착의 막 두께 분포와 전력 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PVD 행의 공정 모델·실측 연결 한계
---
# S107 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S107 · 공개 데이터 · 벤치마크 · 오픈소스 관점
## 스퍼터 증착 박막의 기판 두께 분포를 검증하기 위한 재사용 증거 조사

조사 기준일: 2026-11-29

## 0. 범위, 전제 및 결론

### 0.1 이번 보고서의 범위

기존 일반 조사인 research-loop/results/S107/webgpt.md는 이미 스퍼터 두께 모델의 일반 물리, 각도 분포, 기체 산란, 주요 문헌과 모델 선택을 다루고 있다. 이 보고서는 그 내용을 다시 설명하는 대신, 실제 검증에 재사용할 수 있는 공개 데이터, 벤치마크 사례, 오픈소스 코드, 실행 도구, 재현 패키지, 표준 측정 자료를 중심으로 조사한다. 기존 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S107/webgpt.md

다음은 서로 구분한다.

1. 기판 위 실측 두께 지도: 증착 모델의 최종 출력인 \(h(x,y)\)를 직접 검증할 수 있다.
2. 기판 위 1차원 실측 프로파일: 단면 방향의 공간 분포와 마스크·기하 효과를 검증할 수 있지만 완전한 2차원 지도가 아니다.
3. 타깃 racetrack·침식 프로파일: 증착원 분포 \(q_t(x,y)\)의 입력을 검증할 수 있지만 기판 위 두께를 직접 검증하지 않는다.
4. 조성·가상 계측 데이터: 센서와 공정 조건에서 두께 또는 조성을 예측하는 데이터지만, 공간 좌표·물리 단위가 없으면 기체 수송 물리의 검증 데이터가 아니다.
5. 시뮬레이션 재현 패키지: 코드의 재현성·수치 구현·압력 추세를 확인할 수 있지만, 독립 실험과 일치한다는 뜻은 아니다.

### 0.2 핵심 결론

**가장 현실적인 축약 모델은 측정 또는 독립 계산된 타깃 소스 분포에, 기하학적 line-of-sight(LOS) 전달과 유효 Gaussian 산란 커널을 혼합하고, 원자 수·질량 보존으로 기판 셀별 두께를 갱신하는 모델이다.** Gaussian 폭 \(\sigma\)는 기체의 평균자유행로와 같은 물리량이 아니라, 지정된 압력·재료·간격에서 보정한 유효 공간 확산 계수로 취급해야 한다.

공개 자료 중 기판 위 두께 지도를 가장 직접적으로 제공하는 것은 Liu et al.의 2026년 Scientific Reports 논문이다. 4개 조건에서 조건별 49개 측정점이 부록 표에 공개되어 있고, 전력·압력·시간·타깃-기판 간격이 기록되어 있다. 그러나 표의 좌표 단위가 본문과 10배 차이 나는 문제가 있고, 두께는 조건별 최댓값으로 정규화되어 절대 증착률 검증에는 사용할 수 없다. 원시 자기장 배열과 별도 CSV도 공개되어 있지 않다. 논문: https://doi.org/10.1038/s41598-026-78632-w

실측 타깃 소스 분포의 가장 유용한 재현 패키지는 Thelen et al.의 pySIMTRA 연구 데이터다. Zenodo 최신 버전은 69.2 MB이며, 16개 원소 타깃의 racetrack 프로파일과 조성 측정·시뮬레이션 CSV를 제공한다. 다만 이것은 기판 위 절대 두께 지도가 아니라 타깃 소스와 공증착 조성 데이터를 검증하는 자료다. https://doi.org/10.5281/zenodo.14775282

완전한 공개 검증 세트, 즉 동일 실험에 대해 타깃 소스 지도, 실제 전력 이력, 압력 이력, 정확한 기하, 셔터 시간, 2차원 기판 두께 원시값, 계측 불확도, 사전 지정된 홀드아웃이 모두 갖춰진 자료는 이번 조사에서 **not found**다. 따라서 서로 다른 자료를 하나의 골드 스탠더드처럼 합쳐 쓰지 말고, 소스 검증·수송 검증·최종 두께 검증의 계층형 벤치마크로 구성해야 한다.

### 0.3 사실·관행·논쟁의 구분

- **확립된 물리:** 입사 기하에 따른 LOS 전달, 기체 충돌의 평균자유행로, 충돌이 없는 입자의 생존확률, 질량 보존에 따른 두께 갱신은 모델의 기본 관계다. mean free path와 충돌확률을 혼동하면 안 된다. 참고: Huang et al. (2021), https://doi.org/10.3390/coatings11050599; Bouazza (online 2026), https://doi.org/10.1016/j.vacuum.2026.115807
- **공통 실무:** 타깃 침식·racetrack을 측정하거나 소스항으로 사용하고, 증착률을 witness coupon의 step-height로 보정하며, 기판 위 여러 좌표에서 ellipsometry·XRR·profilometry를 수행하는 방식이 공개 연구에서 확인된다. 참고: Thelen et al. (2025), https://doi.org/10.1016/j.surfcoat.2025.131998; Liu et al. (2026), https://doi.org/10.1038/s41598-026-78632-w; Shi et al. (2020), https://doi.org/10.3390/coatings10040357
- **논쟁 또는 주의가 필요한 주장:** 평균자유행로가 간격보다 조금 크다는 이유만으로 산란을 무시하는 것, 하나의 Gaussian \(\sigma\)를 모든 재료·압력·전력에 이전하는 것, 자기장 세기가 모든 장비에서 스퍼터 소스 강도에 비례한다고 가정하는 것, 반복 측정의 표준편차를 전체 측정 불확도로 부르는 것은 공개 자료만으로 일반화할 수 없다. 참고: Shi et al. (2020), https://doi.org/10.3390/coatings10040357; Liu et al. (2026), https://doi.org/10.1038/s41598-026-78632-w; Thelen et al. (2025), https://doi.org/10.1016/j.surfcoat.2025.131998

## 1. 공정 경계와 계측 설계

### 1.1 모델의 경계

축약 모델의 계산 경계는 타깃의 실제 sputtering surface에서 방출된 원자가 챔버 내 기체와 충돌·이동한 뒤 기판 표면에 도달하고 부착되는 구간으로 둔다.

- 입력 경계: 타깃 표면의 공간별 방출률, 원자 에너지·각도 분포, 타깃과 기판의 위치·방향, 기체 조성·압력·온도, 실제 증착 시간, 기판 회전·이동.
- 출력 경계: 기판 좌표별 누적 두께 \(h(x,y,t)\), 필요하면 조성 \(c_s(x,y,t)\), 기판에 도달한 원자 수, 벽 손실, 기판 포집률.
- 별도 모델로 둘 항목: 플라즈마 방전과 sheath, 이온화·재이온화, 타깃 침식 진화, 반응성 스퍼터의 화학 반응, 박막 밀도·공극률 변화. 이 항목을 생략하면 소스 분포와 증착률을 외부 계측값 또는 별도 솔버에서 받아야 한다.

이 경계는 SIMTRA가 스퍼터된 원자의 기체상 수송을 담당하고, RustBCA가 이온-고체 충돌·스퍼터 수율을 계산하며, 별도의 기판 전달 모델이 두께를 계산하도록 분해하는 공개 코드 구조와도 맞는다. RustBCA 논문: https://doi.org/10.21105/joss.03298; SIMTRA 설명 및 다운로드: https://www.ugent.be/ea/emsme/en/research/etching/plasma-modelling/simtra.htm

### 1.2 입력값별 권장 계측

| 입력·출력 | 권장 정의와 계측 | 단위·기록 항목 | 공개 근거와 공백 |
|---|---|---|---|
| 타깃-기판 간격 \(L\) | 타깃의 실제 증착면 또는 racetrack 기준면과 기판 상면 사이의 수직 거리. 장착 기준 치수만 사용하지 말고 중심과 가장자리 여러 점을 측정해 평행도·기울기를 함께 저장한다. CMM, 높이 게이지 또는 레이저 변위 계측을 사용할 수 있다. | mm; 중심 간격, 가장자리 간격, 타깃·기판 법선, 기울기, 측정 불확도 | 공개 연구의 명목값 예: Shi 70 mm, Liu 58.5/53.5 mm, Huang 120.5 mm, Thelen 약 100 mm. 해당 연구에서 실제 간격을 어떤 교정된 장비로 측정했는지는 대체로 not found. https://doi.org/10.3390/coatings10040357; https://doi.org/10.1038/s41598-026-78632-w; https://doi.org/10.3390/coatings11050599; https://doi.org/10.1016/j.surfcoat.2025.131998 |
| 압력 \(p(t)\) | 공정 구간에서 capacitance diaphragm gauge(CDG)를 사용하고, gauge head 위치를 챔버 도면에 기록한다. base pressure와 공정 중 working pressure를 구분하고, 압력 안정화 시간과 변동을 시간 이력으로 저장한다. | Pa; gauge head 위치, range, serial, calibration date, gas species, base pressure, working pressure trace | ISO 3567:2026은 기준 게이지와 직접 비교하는 진공 게이지 교정을 규정한다. ISO 20146:2019는 CDG의 사양·교정·측정 불확도를 다룬다. https://www.iso.org/standard/85890.html; https://www.iso.org/standard/67152.html |
| 증착 시간 \(t_d\) | recipe의 전체 실행시간이 아니라 셔터가 열린 실제 증착 구간을 기록한다. pre-sputter, power ramp, arc/interrupt, 셔터 닫힘을 별도 이벤트로 기록한다. | s; shutter-open/close timestamp, interruption duration, pre-sputter duration | Liu 논문은 145 s, Thelen 논문은 장시간 증착을 보고하지만 셔터 이벤트 원시 로그는 not found. https://doi.org/10.1038/s41598-026-78632-w; https://doi.org/10.1016/j.surfcoat.2025.131998 |
| 실제 인가 전력 \(P(t)\) | DC는 타깃에서 측정한 전압과 전류를 함께 기록해 \(P=VI\)로 계산한다. RF는 forward/reflected power를 따로 기록하고, 가능하면 matching network 손실을 보정하거나 타깃 전압·전류 probe로 실제 흡수 전력을 추정한다. generator setpoint와 타깃 흡수 전력을 같은 값으로 취급하지 않는다. | W, V, A; DC target V/I, RF forward/reflected power, matching 상태, arc event | 공개 연구는 40 W, 50/150 W, 8 kW 등의 설정을 보고하지만 타깃에서 실제 흡수된 전력을 계측한 방법과 교정 불확도는 대체로 not found. https://doi.org/10.3390/coatings10040357; https://doi.org/10.3390/coatings11050599; https://doi.org/10.1038/s41598-026-78632-w |
| 가스 유량·조성 | Ar 등 가스별 MFC 설정과 실제 유량, 순도, 혼합비를 저장한다. | sccm, mol fraction, purity grade | Thelen은 Ar 80 sccm, Shi는 Ar 5 sccm, Huang은 Ar 20 sccm 사례를 제공한다. https://doi.org/10.1016/j.surfcoat.2025.131998; https://doi.org/10.3390/coatings10040357; https://doi.org/10.3390/coatings11050599 |
| 기판 운동 | 회전·공전·이송의 실제 속도 이력을 저장한다. 한 tick 안에 여러 회전이 발생하면 그 tick의 전달행렬을 각도 평균한다. | rpm, rad/s, mm/s; phase, axis, direction | Liu의 60 rpm·145 s 조건과 Huang의 100 rpm 조건은 운동 평균의 실측 사례다. https://doi.org/10.1038/s41598-026-78632-w; https://doi.org/10.3390/coatings11050599 |
| 소스 분포 \(q_t(x,y)\) | 타깃 racetrack 또는 침식 깊이를 실제 타깃 표면에서 측정한다. 비대칭·오프셋이 있으면 축대칭 평균으로 지우지 말고 좌표를 보존한다. | atoms/(m²·s) 또는 상대 강도; target x/y, profile, measurement uncertainty | Thelen Zenodo에는 16개 타깃 racetrack 파일이 있다. https://doi.org/10.5281/zenodo.14775282 |
| 기판 두께 \(h(x,y)\) | witness coupon의 step-height로 절대 증착률을 보정하고, 기판의 중심·중간 반경·가장자리에서 ellipsometry 또는 XRR을 수행한다. map 좌표와 wafer 기준 방향을 고정한다. | nm; x/y mm, method, instrument, calibration, replicate, standard/expanded uncertainty | ISO 16413:2020은 약 1 nm–1 μm 박막의 XRR 두께·밀도·계면 폭 평가를 규정한다. https://www.iso.org/standard/76403.html |

**거리 계측에 대한 공백:** 스퍼터 타깃의 실제 침식면과 기판 상면 사이 간격을 어떤 기준면으로 정의하고 어떻게 측정해야 하는지를 직접 규정하는 전용 표준은 이번 조사에서 **not found**다. 따라서 장비 도면 치수와 실제 운전 시 측정값을 분리하고, 간격의 평균뿐 아니라 평행도와 기울기를 저장하는 것이 안전하다.

**전력·시간 계측에 대한 공백:** 스퍼터 증착의 타깃 흡수 전력 및 셔터 기준 증착 시간을 한 번에 규정하는 공개 표준은 이번 조사에서 **not found**다. \(VI\) 또는 RF forward-minus-reflected는 계측 정의로 사용하되, 실제 타깃에서의 흡수 전력과 전원장치 표시값을 구분한다.

### 1.3 두께 계측의 표준과 불확도

1. **XRR:** ISO 16413:2020은 평탄 기판 위 단층·다층 박막의 약 1 nm–1 μm 두께, 밀도, 계면 폭을 X-ray reflectometry로 평가하는 절차를 규정한다. 이 표준은 측정 장비, 정렬·위치, 데이터 수집·분석·보고를 다룬다. wafer map 전체를 자동으로 정하는 표준은 아니다. URL: https://www.iso.org/standard/76403.html
2. **CDG:** ISO 20146:2019는 capacitance diaphragm gauge의 사양, 교정 절차, 측정 불확도를 다루며 ISO 3567과 함께 사용하도록 설명한다. URL: https://www.iso.org/standard/67152.html
3. **진공 게이지 교정:** ISO 3567:2026은 기준 게이지와 직접 비교하는 교정을 규정하며, 교정 가능한 압력 범위는 장치와 기준 게이지에 따라 약 \(10^{-6}\) Pa부터 133 kPa까지 달라진다고 설명한다. URL: https://www.iso.org/standard/85890.html
4. **Ellipsometry 기준물:** NIST SRM-2530은 Si 위 SiO2 박막의 ellipsometric parameters와 유도 두께·굴절률을 인증한 역사적 기준물이다. NIST Special Publication 260-109(1988)는 인증 두께 54.9 ± 0.5 nm, 98.9 ± 0.5 nm, 203.3 ± 0.6 nm를 보고한다. 금속 스퍼터막 자체의 기준물은 아니며, 현재 구매 가능 여부는 **not found**다. URL: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-109.pdf
5. **불확도 표현:** 측정 불확도는 계측기 반복성만이 아니라 교정, 시편 재현성, 위치 정합, 두께 모델, 환경 변화 등을 합성해야 한다. GUM은 표준불확도와 합성표준불확도, 확장불확도 계산을 제시한다. 적합성 판정의 guard band는 JCGM 106을 참고한다. URL: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012

Liu et al.은 ellipsometer를 사용해 각 위치에서 30회 반복 측정하고 불확도를 0.02 Å 미만으로 보고한다. 그러나 이것이 표준불확도인지, 표준오차인지, 확장불확도인지, 어떤 교정 기준물에 추적 가능한지 논문에서 명확하지 않다. 이를 전체 측정 불확도로 그대로 사용해서는 안 된다. https://doi.org/10.1038/s41598-026-78632-w

## 2. 최소 지배 방정식과 축약 모델

기존 일반 보고서의 상세 물리식을 반복하지 않고, 공개 데이터가 어떤 항목을 검증할 수 있는지 판단하는 데 필요한 식만 정리한다.

### 2.1 LOS 전달

타깃의 작은 면적 요소 \(dA_t\)에서 방출되는 원자 유량을 \(q_t(\mathbf r)\) [atoms m\(^{-2}\) s\(^{-1}\)]라 하고, 타깃 요소에서 기판 위치 \(\mathbf x\)까지 거리 \(L\) [m], 타깃 법선에 대한 방출각 \(\theta\) [rad], 기판 법선에 대한 입사각 \(\psi\) [rad]라 하자. 각도별 방출 확률밀도 \(f(\theta)\) [sr\(^{-1}\)]를 반구 전체에서 적분해 1로 정규화하면, 기체 충돌이 없는 기판 원자 플럭스는 다음과 같이 쓸 수 있다.

\[
J_{\mathrm{LOS}}(\mathbf x)
=
\int_{A_t}
q_t(\mathbf r)\,
f(\theta)\,
\frac{\cos\psi}{L^2}\,
dA_t
\]

여기서 \(J_{\mathrm{LOS}}\)의 단위는 atoms m\(^{-2}\) s\(^{-1}\)이다. 단순 cosine-power 방출을 쓰면

\[
f(\theta)=\frac{m+1}{2\pi}\cos^m\theta,\qquad 0\leq\theta\leq\frac{\pi}{2}
\]

이며 \(m\)은 무차원 각도 지수다. 이 식은 타깃의 소스 분포와 기판의 시야 기하를 분리한다. \(q_t\)를 균일 상수로 두면 racetrack과 비대칭 타깃 효과를 놓친다. 타깃 소스 분포는 측정 racetrack 또는 RustBCA·별도 플라즈마 모델의 출력으로 공급할 수 있다. 참고: Thelen et al. (2025), https://doi.org/10.1016/j.surfcoat.2025.131998; Drobny and Curreli (2021), https://doi.org/10.21105/joss.03298

### 2.2 기체 충돌과 평균자유행로

기체 수밀도 \(n_g\) [m\(^{-3}\)], 스퍼터 원자와 기체 원자 사이의 유효 충돌 단면적 \(\sigma_{\mathrm{eff}}\) [m²], 기체 온도 \(T_g\) [K], 압력 \(p\) [Pa]에 대해

\[
\lambda=\frac{1}{n_g\sigma_{\mathrm{eff}}}
=\frac{k_B T_g}{p\sigma_{\mathrm{eff}}}
\]

로 둔다. \(k_B\)는 Boltzmann 상수 [J K\(^{-1}\)], \(\lambda\)는 평균자유행로 [m]다. 서로 다른 종인 sputtered metal–Ar 충돌에서는 Ar-Ar hard-sphere 직경을 그대로 넣지 말고 해당 쌍의 유효 단면적을 사용해야 한다. 공개 데이터에서 모든 금속–Ar 조합의 실험 검증된 \(\sigma_{\mathrm{eff}}\) 표를 찾는 것은 **not found**다.

균일한 기체에서 충돌을 Poisson 과정으로 근사하면, 거리 \(L\)을 이동할 때 충돌이 없는 확률은

\[
P_0=\exp(-L/\lambda)
\]

이고 한 번 이상 충돌할 확률은

\[
P_{\mathrm{coll}}=1-\exp(-L/\lambda)
\]

이다. \(Kn=\lambda/L\)은 Knudsen 수다. \(Kn\gg1\)이면 LOS 우세, \(Kn=O(1)\)이면 혼합 영역, \(Kn\ll1\)이면 산란·열화가 중요해진다. 어느 \(Kn\)부터 정확도가 충분한지는 재료·충돌 단면적·허용오차에 따라 달라지므로 보편적인 단일 경계값은 **not found**다. 평균자유행로와 충돌확률의 정의는 Huang et al. (2021)과 Bouazza (online 2026)의 기체 수송 모델을 참조한다. https://doi.org/10.3390/coatings11050599 ; https://doi.org/10.1016/j.vacuum.2026.115807

### 2.3 LOS와 산란의 혼합

기판 셀 \(j\)로 향하는 소스 셀 \(i\)의 전달 가중치를 \(W_{ij}\)라 하자. 간단한 축약형은

\[
W_{ij}
=
P_{0,ij}W^{\mathrm{LOS}}_{ij}
+
(1-P_{0,ij})\,\eta_{\mathrm{sc}}\,W^{\mathrm{sc}}_{ij}
\]

이다. \(P_{0,ij}\)는 무충돌 생존확률, \(W^{\mathrm{LOS}}_{ij}\)는 LOS 기하 전달, \(W^{\mathrm{sc}}_{ij}\)는 충돌한 입자의 조건부 공간 분포, \(\eta_{\mathrm{sc}}\)는 충돌 후 기판까지 도달하는 비율이다. \(W^{\mathrm{sc}}\)를 기판 전체에 적분한 값이 1인지, 벽 손실을 포함한 도달확률인지 명시해야 한다. 모든 소스 셀에서

\[
\sum_j W_{ij}+\eta_{\mathrm{wall},i}+\eta_{\mathrm{other},i}=1
\]

이 되도록 질량 보존을 검사한다.

실용적인 Gaussian 산란 커널은

\[
K_G(r)=\frac{1}{2\pi\sigma^2}
\exp\left(-\frac{r^2}{2\sigma^2}\right)
\]

이다. \(r\)과 \(\sigma\)는 m, \(K_G\)는 m\(^{-2}\)다. 무한 평면에서 적분은 1이지만 유한 기판에서는 기판 밖으로 나간 입자와 벽 손실을 별도 계산해야 한다. 이 Gaussian은 기체 충돌의 제1원리 해가 아니라, 정해진 공정 조건에서 측정 프로파일에 맞춘 유효 커널로 사용한다. Liu et al. (2026)은 이를 두께 분포 예측에 사용한다. https://doi.org/10.1038/s41598-026-78632-w

### 2.4 시간 간격별 두께 갱신

원자종 \(s\)의 타깃 방출률을 \(\dot N_{i,s}\) [atoms s\(^{-1}\)], 기판 셀 면적을 \(A_j\) [m²], 원자종 몰질량을 \(M_s\) [kg mol\(^{-1}\)], 박막 밀도를 \(\rho_s\) [kg m\(^{-3}\)], Avogadro 상수를 \(N_A\) [mol\(^{-1}\)], 시간 간격을 \(\Delta t\) [s]라 하면

\[
\Delta h_{j,s}
=
\frac{M_s}{\rho_s N_A A_j}
\sum_i
\dot N_{i,s}W_{ij,s}\Delta t
\]

이고

\[
h_j^{n+1}=h_j^n+\sum_s\Delta h_{j,s}
\]

이다. 혼합막·화합물에서는 원자종별 질량과 화학양론, 실제 막 밀도를 따로 처리해야 한다. 벌크 밀도만 사용하면 다공성·저밀도 박막에서 질량-두께 변환 오차가 생긴다. Thelen et al.은 벌크 밀도 가정과 얇은 막의 rate uncertainty를 제한 사항으로 보고한다. https://doi.org/10.1016/j.surfcoat.2025.131998

### 2.5 검증 지표와 분모

측정값 \(y_i\), 예측값 \(\hat y_i\), 비교점 수 \(N\)에 대해 다음을 분리한다.

\[
RMSE=\sqrt{\frac{1}{N}\sum_{i=1}^{N}(\hat y_i-y_i)^2}
\]

\[
MAPE=\frac{100}{N}\sum_{i=1}^{N}
\left|\frac{\hat y_i-y_i}{y_i}\right|
\]

\[
e_{\max}=
\max_i\left|\frac{\hat y_i-y_i}{y_i}\right|\times100\%
\]

절대 두께 비교이면 \(y_i\)와 RMSE 단위는 nm다. 조건별 최대값으로 나눈 정규화 두께 \(y_i=h_i/h_{\max}\)를 비교하면 RMSE는 무차원이고 MAPE·최대 상대오차는 %다. 정규화 지도만으로는 절대 증착률, 원자 수율, power-to-rate 관계를 검증할 수 없다. 분모가 0 또는 매우 작은 점이 있으면 MAPE 대신 정규화 RMSE·MAE를 사용한다.

## 3. 공개 데이터·벤치마크·재현 패키지

### 3.1 직접적인 기판 두께 지도: Liu et al. (2026)

- 논문: H. Liu et al., “A semi-discrete calibration-prediction framework for deposition uniformity in magnetron sputtering under complex magnetic fields,” Scientific Reports (2026), 온라인 공개 2026-11-17. DOI: https://doi.org/10.1038/s41598-026-78632-w
- 라이선스: 논문은 Creative Commons Attribution 4.0으로 공개되어 있다. 데이터 파일 별도 크기: **not found**. 논문 부록 표는 공개되어 있고, 저자 데이터 원본은 합리적 요청 시 제공한다고 설명한다.
- 공정 입력: Al 99.99% 타깃, Ar 99.999%, 8 kW, 0.7 Pa, 60 rpm, 실온, 145 s. 보고된 증착률은 약 17 Å/s다. 사례 1–3의 타깃-기판 간격은 58.5 mm, 사례 4는 53.5 mm다. 기판은 8-inch wafer다.
- 지도: 네 가지 자기장 구성에 대해 각 조건별 49개 위치의 두께값을 제공한다. 본문 Table 1은 4개 반경 위치 0, 31.36, 62.76, 94.08 mm의 방사형 평균을 제공한다. Appendix Tables 3–6은 사례별 49개 점의 X/Y, 실측 정규화 두께, Gaussian 예측, cosine 예측 및 상대오차를 제공한다. Figure 7은 자기장 분포, Figures 8–9는 두께 분포·방사형 프로파일이다.
- 계측: ellipsometer로 각 위치를 30회 반복 측정하고, 논문은 불확도를 0.02 Å 미만으로 보고한다. 사례별 증착은 3회 반복했다고 기술한다. 하지만 0.02 Å가 표준불확도·표준오차·확장불확도 중 무엇인지, traceability가 무엇인지 명시되어 있지 않다.
- 검증 가능 항목: 타깃 자기장 구성이 달라질 때 정규화 기판 두께 지도가 어떻게 바뀌는지, 한 조건에서 보정한 Gaussian 커널을 다른 자기장 구성에 이전할 수 있는지, 방사형 평균과 2차원 점별 오차.
- 검증 불가능·제한: 조건별 최대 두께로 정규화되어 절대 nm 두께와 power-to-rate 관계를 검증하지 못한다. 타깃 직경은 **not found**. 압력·전력·재료를 바꾸는 실험은 없어 압력·전력 일반화도 검증하지 못한다. 자기장 숫자 배열은 공개 CSV가 아니라 Figure 7에 의존하며, 원시 데이터 파일 크기는 **not found**.
- 알려진 데이터 결함: Appendix Tables 3–6의 좌표 열은 mm로 표기되어 있으나 값은 3.136, 6.272, 9.408처럼 나타난다. 본문 Table 1과 본문 설명은 각각 31.36, 62.76, 94.08 mm를 사용한다. 즉 표의 좌표는 본문보다 약 10배 작아 보이며, cm/mm 표기 오류 또는 소수점 오류 가능성이 있다. 저자 확인 전에는 자동으로 10배 보정하지 않는다. 또한 본문 식 (16)의 cosine 지수와 식 (19)의 지수가 서로 다르게 보이는 표기 불일치가 있다.
- 얻는 방법: 논문과 부록을 공개 URL에서 직접 읽고, 49점 표를 추출한다. 원시 자기장 격자와 측정 원시 파일은 저자에게 요청해야 한다.
- URL: https://doi.org/10.1038/s41598-026-78632-w

### 3.2 기판 위 두께 프로파일: Huang et al. (2021)

- 논문: H. Huang, L. Jiang, Y. Yao, Z. Zhang, Z. Wang, R. Qi, “Controlling Film Thickness Distribution by Magnetron Sputtering with Rotation and Revolution,” Coatings 11(5), 599 (2021). DOI: https://doi.org/10.3390/coatings11050599
- 라이선스·크기: MDPI open access CC BY 4.0. 별도 원시 CSV와 파일 크기는 **not found**. 수치 프로파일은 Figure 6, Figure 12, Figure 13 등에 그래프로 제시된다.
- 공정 입력: 2개의 직사각형 타깃, 각각 127 × 381 mm, 챔버 직경 약 1.4 m, 타깃-기판 간격 120.5 mm, Ar 20 sccm, 압력 2 mTorr(약 0.266 Pa), 실온. W 타깃은 50 W·327 V, Si 타깃은 150 W·436 V로 보고한다. 기판은 100 rpm으로 회전하고 revolution 반경은 340 mm다.
- 출력·계측: 곡면 parabolic Si 기판의 W/Si 다층막 두께 분포를 XRR로 측정한다. XRR 측정 간격은 5 mm로 보고되고, 최종 두께 오차가 1% 미만이라고 기술한다.
- 검증 가능 항목: 두 타깃의 소스 분포와 기판 회전·공전이 곡면 기판의 공간 두께 분포에 미치는 영향, fast/slow particle 혼합 모델의 공간 분포 추세.
- 검증 불가능·제한: 평탄 wafer의 2차원 방사형 지도는 아니다. 증착 시간은 **not found**. XRR 장비의 절대 불확도와 교정 traceability는 **not found**. 원시 숫자 표 또는 CSV는 **not found**. “두께 오차 1% 미만”의 분모와 지표 정의도 명확하지 않다.
- 알려진 식의 오류 가능성: 논문은 \(K=e^{-d/\lambda}\)를 산란이 발생할 확률이라고 설명하지만, Poisson 충돌 모형에서 \(e^{-d/\lambda}\)는 충돌이 한 번도 발생하지 않을 확률이다. 충돌확률은 \(1-e^{-d/\lambda}\)다. 본문에서 fast particle 분율로 사용하는 계산은 survival probability와 맞아 보이나, 설명 문구의 정의는 뒤바뀐 것으로 판단된다.
- URL: https://doi.org/10.3390/coatings11050599

### 3.3 마스크를 이용한 1차원 두께 프로파일: Shi et al. (2020)

- 논문: Y. Shi, B. Liu, Y. Du, M. He, W. Li, “Theoretical and Experimental Study of Particle Distribution from Magnetron Sputtering with Masks for Accurate Thickness Profile Control,” Coatings 10(4), 357 (2020). DOI: https://doi.org/10.3390/coatings10040357
- 라이선스·크기: MDPI CC BY 4.0. 별도 CSV와 데이터 파일 크기는 **not found**. 측정 프로파일은 Figures 8–9에 그래프 형태로 제공된다.
- 공정 입력: 4-inch Si 타깃, Si 기판, Ar 5 sccm, 압력 0.2 Pa, 전력 40 W, 타깃-기판 간격 70 mm. 마스크는 타깃에서 62 mm, 기판에서 8 mm 떨어진 위치에 놓이며, 원형 개구 직경은 3, 6, 10 mm다.
- 계측: Bruker Contour GT-X3 optical profilometer를 사용하고 반복 측정 기반 두께 측정 오차를 약 ±5 nm로 보고한다.
- 검증 가능 항목: 마스크 개구와 마스크-기판 간격에 따른 1차원 침착 프로파일, LOS 기하·edge effect, 작은 개구에서의 공간 분해능.
- 검증 불가능·제한: 전체 wafer 2차원 지도는 아니다. 공정별 셔터 기준 증착 시간은 공개 표에서 **not found**. 40 W와 0.2 Pa의 단일 조건에 가까워 power·pressure coefficient sweep은 아니다. 원시 숫자 CSV는 **not found**.
- 산란 관련 주의: 논문은 평균자유행로 약 85 mm가 70 mm 간격보다 길다는 이유로 직선 전달을 근사한다. 그러나 동일한 평균자유행로를 균일 기체의 Poisson 충돌 경로로 해석하면
  \[
  P_0=e^{-70/85}\approx0.439,\qquad
  P_{\mathrm{coll}}\approx0.561
  \]
  이다. 즉 약 56%가 한 번 이상 충돌할 수 있다는 단순 추정이므로, \(\lambda>L\)만으로 산란이 무시 가능하다고 결론 내리기는 어렵다. 이는 논문 실험값이 아니라 논문에 보고된 \(\lambda,L\)을 Poisson 식에 넣은 계산이다.
- URL: https://doi.org/10.3390/coatings10040357

### 3.4 타깃 racetrack과 조성 지도: Thelen et al. (2025) + pySIMTRA Zenodo

- 논문: F. Thelen et al., “A Python-Based Approach to Sputter Deposition Simulations in Combinatorial Materials Science,” Surface and Coatings Technology 503 (2025), 131998. DOI: https://doi.org/10.1016/j.surfcoat.2025.131998
- 데이터: Zenodo record 14775282, 69.2 MB, CC BY 4.0. 논문이 인용한 초기 DOI는 10.5281/zenodo.14185579이며, 최신 버전 페이지는 https://doi.org/10.5281/zenodo.14775282 이다.
- 얻는 방법: Zenodo에서 CSV와 racetrack 파일을 내려받는다. 데이터 설명은 7개 재료 라이브러리의 측정·시뮬레이션 데이터, 입자 수, 타깃 racetrack 측정 파일을 포함한다고 설명한다. 16개 원소 타깃 racetrack 파일이 있다.
- 공정 조건: Ar 80 sccm, 0.5 Pa, 1.5-inch 타깃, 약 10 cm sapphire wafer, 타깃-기판 거리 약 100 mm. DC power 5/35 W와 RF power 7/30/60 W의 조건을 사용한다. 일부 증착은 최대 약 8시간 진행된다. 실제 장비의 전체 geometry는 제조사 기밀로 공개되지 않는다.
- 계측: Ambios XP-2 profiler의 반복성은 1 nm 또는 명목 step height의 0.1% 중 큰 값으로 보고한다. EDS 조성 분석은 라이브러리당 342개 영역을 측정하고 약 ±1 at.% 수준의 정확도를 보고한다.
- 측정 계수: 라이브러리별 실측 증착률은 Table 1에서 약 0.00486–0.1067 nm/s 범위다. Figure 4의 개별 power curve에서는 Pd DC가 60 W 부근에서 약 0.31 nm/s까지 올라가는 것으로 그래프에 나타난다. 이 값들은 서로 다른 재료·전력·라이브러리 조건의 측정값이며 보편적 rate coefficient가 아니다.
- 검증 가능 항목: 타깃 racetrack 입력, 다중 타깃 소스 분포, 공증착 조성, rate calibration, pySIMTRA transport output과 측정 조성의 비교. 데이터에는 measured/simulated composition CSV, particle-count CSV, tilt 관련 데이터, 16개 racetrack 프로파일이 포함된다.
- 검증 불가능·제한: 기판 위 절대 두께의 2차원 지도는 아니다. 타깃-기판 전체 geometry는 기밀로 정확한 수치가 없다. 타깃 중심 정렬이 독립적으로 교정되지 않아 racetrack offset이 있을 수 있다. 7 W RF Pd source는 방전 불안정으로 결과가 흔들린다. 100 nm 미만 박막은 profiler의 1 nm 반복성 때문에 rate uncertainty가 1%를 넘을 수 있다. 벌크 밀도 가정, 에너지·각도 분포의 독립 처리, 타깃 간 cross-deposition 생략 등의 가정이 있다.
- 조성 검증 결과는 두께 오차가 아니다. Thelen은 여러 라이브러리에서 조성 차이를 비교하며, Ni-rich 조건과 Pd source 불안정에서 오차가 커지는 사례를 보고한다. 이 결과를 nm 두께 정확도로 해석하면 안 된다.
- URL: https://doi.org/10.1016/j.surfcoat.2025.131998 ; https://doi.org/10.5281/zenodo.14775282

### 3.5 Ring-resolved transfer 재현 패키지: Jin et al. (2026)

- 데이터: “Code and Processed Dataset for a Ring-Resolved Transfer Framework in DC Magnetron Sputtering,” Mendeley Data, DOI: https://doi.org/10.17632/p73mm3vssw.1
- 관련 문서: Boyang Jin et al.의 2026년 SSRN preprint, “A Ring-Resolved Transfer Framework for DC Magnetron Sputtering: From Plasma to Substrate,” https://doi.org/10.2139/ssrn.7134860
- 라이선스: Mendeley 데이터셋은 CC BY 4.0으로 표시된다. 코드에 별도 소프트웨어 라이선스가 있는지는 **not found**. 파일 크기는 **not found**.
- 내용: magnetic-field, PIC-MCC, MC-Boltzmann 및 기판 도달 분포를 연결하는 ring-resolved 계산의 입력·처리 데이터와 주요 그림 재현용 코드·processed data를 제공한다. 전체 raw simulation output은 용량 문제로 포함하지 않았다고 설명한다.
- 검증 가능 항목: plasma/source → gas transport → substrate transfer 단계 사이의 자료 전달, ring 단위 분포, figure reproduction, 코드의 입출력 연결.
- 검증 불가능·제한: 독립 실측 wafer thickness map이 아니다. 계측기 불확도와 원시 실험 두께가 포함되지 않는다. 전체 raw simulation 결과는 제공되지 않는다. 외부 LXCat/NIST 데이터는 재배포되지 않으며 버전·해시를 별도로 고정해야 한다. 관련 문서는 SSRN preprint이고 peer-reviewed journal venue는 **not found**.
- URL: https://doi.org/10.17632/p73mm3vssw.1 ; https://doi.org/10.2139/ssrn.7134860

### 3.6 SPUTRA Monte Carlo 도구와 재현 결과

- 논문: A. Bouazza, “SPUTRA: An integrated and validated Monte Carlo tool for magnetron sputter deposition,” Vacuum 255 (2027), 115807. 2026-09-29 online first, 2027년 1월 호에 배정된 논문이다. DOI: https://doi.org/10.1016/j.vacuum.2026.115807
- 코드·라이선스: https://github.com/SPUTRA-Creator/SPUTRA ; repository는 MIT license를 표시한다. GitHub repository size는 약 100 MB이고, 실행 파일 SPUTRA.exe가 약 102 MB다. 저장소에 Python/C++ 등 핵심 소스 파일은 확인되지 않고 Windows 실행 파일·문서·결과 CSV/PNG가 중심이므로, “MIT 라이선스의 실행 파일 공개”와 “감사 가능한 오픈소스 구현”을 구분해야 한다. Zenodo DOI는 https://doi.org/10.5281/zenodo.22115029 이다.
- 포함된 결과: pressure sweep, Cu/Ti figure data, particle fate 등의 CSV와 예시 그림이 있다. pressure_sweep.csv는 0.1–2.5 Pa 조건의 시뮬레이션 결과를 담고, Figure 16용 Cu/Ti CSV는 더 넓은 pressure sweep을 제공한다. 이는 계산 결과이지 실측 두께 지도는 아니다.
- 검증 가능 항목: Monte Carlo 충돌·벽 손실·기판 포집의 구현, 압력에 따른 평균자유행로와 collection efficiency 변화, 실행 파일로 논문 그림을 재생성하는지 확인.
- 논문은 SRIM·SIMTRA 및 공개된 pressure-dependent deposition 결과와 비교하지만, 독립 실험의 2차원 기판 두께 지도를 원시 데이터로 공개한 것은 **not found**다. repository의 docs/validation.md에는 실험 증착률과의 비교를 future work로 남긴 문구가 있어, 문서와 논문의 검증 설명이 일치하지 않는 부분이 있다.
- 알려진 제한: source가 균일하다고 단순화한 조건, hard-sphere collision 및 충돌 후 각도 근사, 재료·에너지별 유효 단면적의 정확도, 실제 racetrack·타깃 비대칭·기판 운동과의 차이를 별도로 확인해야 한다. 실행 파일만으로는 수식·수치 구현을 독립 감사하기 어렵다.
- URL: https://doi.org/10.1016/j.vacuum.2026.115807 ; https://github.com/SPUTRA-Creator/SPUTRA ; https://doi.org/10.5281/zenodo.22115029

### 3.7 실제 생산 공정의 virtual metrology 데이터: Infineon AlCu/WTi

- 데이터: “Advanced Process Control and Statistical Process Control Data for Thickness Prediction of AlCu and WTi Metal Layer in Semiconductor Manufacturing,” Zenodo v1 DOI https://doi.org/10.5281/zenodo.16881338, AlCu v2 DOI https://doi.org/10.5281/zenodo.23442538
- 관련 논문: M. Mević et al., ECAI 2025 PAIS track, DOI https://doi.org/10.3233/FAIA251482
- 크기: v1은 약 14.8 MB의 CSV 4개, v2 AlCu consolidated CSV는 약 15.3 MB로 표시된다. v2의 정확한 row count는 Zenodo 설명에서 **not found**.
- 데이터 범위: 논문·데이터 설명은 AlCu 4,848개 wafer instance, WTi 1,740개 instance, 각각 17개 thickness output 위치와 약 97/108개 input feature를 설명한다. 이 row count는 데이터 관련 논문과 공개 분석 저장소를 함께 확인한 값이며, 최신 v2 레코드의 독립 row count로 오인하면 안 된다.
- 입력: target power, voltage, current, pressure, gas, platen temperature, magnetron speed, target utilization, deposition duration 등 공정·센서 요약값을 포함한다. 원시 고주파 time-series가 아니라 공정 중 집계된 센서 feature다.
- 검증 가능 항목: 실제 생산 환경의 virtual metrology, 센서 feature에서 17개 두께 출력 벡터를 예측하는 ML baseline, 공정 drift 감지.
- 검증 불가능·제한: 정확한 x/y 좌표와 17개 지점의 물리적 반경, 단위, 타깃-기판 거리, 원시 센서 시계열, 장비 geometry가 공개되지 않거나 데이터에서 식별되지 않는다. 값은 익명화·변환되어 물리 단위로 환산할 수 없다. 따라서 mean-free-path, 전력 계수, 절대 nm 두께, 공간 수송 kernel의 물리 검증에 사용할 수 없다.
- 라이선스: Zenodo 레코드의 Rights 필드는 확인한 버전에서 비어 있어 공식 데이터 라이선스는 **not found**. 관련 GitHub 분석 저장소는 CC BY 4.0이라고 주장하지만 원본 Zenodo 권리 필드와 일치하는지 확인이 필요하다. 권리 확인 전 재배포·상업 사용을 가정하지 않는다.
- URL: https://doi.org/10.5281/zenodo.16881338 ; https://doi.org/10.5281/zenodo.23442538 ; https://doi.org/10.3233/FAIA251482 ; https://github.com/mehnajjimy/semiconductor-pvd-process-monitoring

### 3.8 소규모 scalar thickness 표: Li et al. (2024)

- 논문: C. Li, W. Li, G. Wu, G. Chen, J. Wu, N. Zhang, Y. Gan, D. Zhang, C. Chen, “Design and Study of Composite Film Preparation Platform,” Crystals 14(5), 389 (2024). DOI: https://doi.org/10.3390/cryst14050389
- 라이선스·크기: MDPI CC BY 4.0. 별도 dataset/CSV는 **not found**. Table 1에 15개 행이 있다.
- Table 1의 magnetron sputtering 데이터는 압력 0.7–1.5 Pa, 전류 110–130 mA, 시간 10–35 s, 두께 10.4–25.4 nm 범위다. 15개 행 중 12개는 training, 3개는 test로 표시된다.
- 검증 가능 항목: 압력·전류·시간에 따른 소규모 scalar thickness regression의 재현, 공개 표에 표시된 3개 test sample의 예측 비교.
- 검증 불가능·제한: 전력 W가 아니라 전류 mA만 제공한다. 타깃-기판 간격, 타깃 직경, wafer 좌표, 2차원 지도, 측정기·두께 측정법·불확도는 **not found**. Table 1의 10.4–25.4 nm 두께 범위와 Table 3의 MAE 31.87 등 metric 크기가 일관되게 설명되지 않아, metric의 단위·정규화·분모를 확인하기 전에는 수치 검증 기준으로 사용할 수 없다.
- URL: https://doi.org/10.3390/cryst14050389

## 4. 오픈소스 코드와 도구의 재사용성

| 도구 | 라이선스·크기·얻는 방법 | 실제 역할 | 할 수 없는 것 / 알려진 제한 |
|---|---|---|---|
| RustBCA | GPL-3.0, GitHub repository 약 16.8 MB. https://github.com/lcpp-org/RustBCA | 이온-고체 BCA, 스퍼터 수율·반사·방출 입자의 에너지·각도·궤적을 계산. JOSS 논문은 F-TRIDYN, SRIM, 실험 및 경험식과의 비교를 제시한다. | 중성 스퍼터 원자의 Ar 기체상 수송과 wafer thickness map은 직접 계산하지 않는다. BCA의 amorphous-material 가정, potential 선택, surface binding energy에 민감하다. |
| pySIMTRA | GPL-3.0-or-later, GitHub repository 약 1.1 MB. pip 또는 https://github.com/felixthln/pysimtra 에서 얻는다. | Python wrapper로 SIMTRA 입력·실행·결과 처리와 다중 타깃 계산을 자동화한다. Thelen 데이터 재현에 사용된다. | 핵심 SIMTRA 실행 파일을 포함하지 않는다. SIMTRA는 별도 Windows binary이므로 wrapper가 GPL이라고 전체 수송 엔진까지 open source가 되는 것은 아니다. |
| SIMTRA 2.2 | UGent에서 등록 후 full version을 무료로 받을 수 있다고 안내한다. 14일 trial은 약 5.3 MB. 공식 페이지: https://www.ugent.be/ea/emsme/en/research/etching/plasma-modelling/simtra.htm | 스퍼터 원자의 기체상 수송과 기판 도달 분포를 계산하는 전문 도구. | 공개 소스코드와 명시적 OSI 라이선스는 **not found**. Windows 실행 파일 중심이다. 무료 다운로드와 오픈소스는 다르다. |
| SPUTRA | MIT license 표시, GitHub 약 100 MB, Windows 실행 파일 약 102 MB. https://github.com/SPUTRA-Creator/SPUTRA | 압력·충돌·collection efficiency·radial profile을 포함하는 통합 Monte Carlo 도구. | 소스 코드가 저장소에 확인되지 않아 내부 알고리즘 감사·수정이 제한된다. 공개된 radial profile은 시뮬레이션 결과이지 독립 실측 두께 지도는 아니다. |
| SDTrimSP-GUI | GPL-3.0, GitHub 약 10.1 MB. https://github.com/psszabo/SDTrimSP-GUI | SDTrimSP 입력 생성·실행·결과 시각화를 위한 GUI. | SDTrimSP 핵심 계산 엔진은 GUI 저장소에 포함되지 않으며 별도 획득·라이선스가 필요하다. |
| BCA-GUIDE | GPL-3.0, GitHub 약 133.9 MB. https://github.com/atomicplasmaphysics/BCA-GUIDE | SDTrimSP·TRIDYN의 입력·실행·시각화를 돕는 GUI 및 예제. | SDTrimSP/TRIDYN 엔진 자체를 대체하는 완전한 오픈 계산 엔진은 아니다. |
| SDTrimSP | Max Planck Innovation에서 별도 라이선스 제공. 제품 페이지: https://www.max-planck-innovation.com/produkte/SDTrimSP | 이온-고체 충돌, sputtering yield, reflection, implantation 계산. | 소스코드 공개형 오픈소스가 아니다. 공개 라이선스 페이지의 금액은 시점·라이선스 유형에 따라 달라질 수 있으므로 최신 견적은 **not found**로 취급한다. |

### 4.1 RustBCA: 소스항을 독립 계산할 수 있는 오픈소스

Jon T. Drobny and Davide Curreli, “RustBCA: A High-Performance Binary-Collision-Approximation Code for Ion-Material Interactions,” Journal of Open Source Software 6(64), 3298 (2021), https://doi.org/10.21105/joss.03298

RustBCA는 GPL-3.0 오픈소스 BCA 코드이며, 다양한 screened Coulomb potential, attractive-repulsive potential, 다중 geometry, 입자 궤적, sputtered/reflected particle의 6D 출력을 제공한다고 논문이 설명한다. repository: https://github.com/lcpp-org/RustBCA

**우리 모델에 쓸 위치:** plasma/ion flux와 타깃 재료·표면 조건을 별도로 제공하면 RustBCA로 sputtering yield와 방출 에너지·각도 분포를 계산해 \(q_t\) 또는 \(f(\theta)\)의 입력 후보를 만들 수 있다.

**쓰면 안 되는 위치:** RustBCA 결과를 곧바로 기판 두께 지도라고 간주하면 안 된다. 타깃에서 방출된 입자가 기체와 충돌하고 벽에 손실되며 기판에 도달하는 단계는 별도 transport model이 필요하다. BCA는 이온-고체 상호작용의 근사이므로 potential·표면 결합 에너지·재료 상태에 대한 검증이 필요하다. 논문은 1 keV Si sputtering yield를 SRIM, F-TRIDYN, Yamamura 경험식, 실험 데이터와 비교한다. https://doi.org/10.21105/joss.03298

### 4.2 pySIMTRA와 SIMTRA: 수송은 강하지만 전체 스택은 완전 오픈이 아님

pySIMTRA는 Python wrapper이며 GPL-3.0-or-later로 공개된다. https://github.com/felixthln/pysimtra

실제 계산은 UGent의 SIMTRA binary에 의존한다. SIMTRA는 등록 후 무료 full version을 받을 수 있지만, 소스코드와 명시적 오픈소스 라이선스는 **not found**다. 공식 다운로드·설명: https://www.ugent.be/ea/emsme/en/research/etching/plasma-modelling/simtra.htm

Thelen et al.의 데이터는 이 wrapper와 SIMTRA를 실제 공증착 문제에 연결한 좋은 재현 사례다. 다만 pySIMTRA 코드만 clone해도 SIMTRA engine이 자동으로 설치되는 것은 아니다. Windows binary, 버전, 실행 경로, input template, random seed, particle count를 고정해야 한다. 연구 데이터: https://doi.org/10.5281/zenodo.14775282

### 4.3 SPUTRA: 실행 가능한 압력-수송 benchmark이지만 소스 감사는 제한

SPUTRA는 MIT license가 표시된 실행 파일과 문서, CSV 결과를 공개한다. https://github.com/SPUTRA-Creator/SPUTRA

따라서 압력 sweep·입자 fate·collection efficiency의 회귀 테스트에 쓸 수 있다. 그러나 핵심 소스코드가 공개되지 않아 수치 알고리즘을 직접 수정하거나 내부 구현을 독립 검토하는 용도로는 부적절하다. 논문의 “validated”는 SRIM·SIMTRA·문헌 pressure-dependent 데이터 비교를 포함하지만, 공개된 독립 2D 실측 thickness map 검증과 같지 않다. https://doi.org/10.1016/j.vacuum.2026.115807

### 4.4 GUI만 오픈된 BCA 도구의 해석

SDTrimSP-GUI와 BCA-GUIDE는 GPL-3.0 소스가 공개되어 있어 입력 생성·후처리·시각화 도구로 재사용할 수 있다. 하지만 핵심 SDTrimSP 또는 TRIDYN 계산 엔진의 라이선스·획득 절차를 따로 해결해야 한다. GUI 라이선스를 엔진 라이선스로 오해하지 않는다. https://github.com/psszabo/SDTrimSP-GUI ; https://github.com/atomicplasmaphysics/BCA-GUIDE ; https://www.max-planck-innovation.com/produkte/SDTrimSP

## 5. 계수 범위와 모델의 적용 한계

| 계수·조건 | 공개된 값 | 측정 조건·출처 | 해석과 한계 |
|---|---:|---|---|
| Gaussian spreading \(\sigma\) | 47.6 mm | Liu et al. Case 1–3, Al/Ar, 8 kW, 0.7 Pa, gap 58.5 mm | 해당 조건에서 보정한 유효 폭이다. 평균자유행로로 해석하면 안 된다. |
| Gaussian spreading \(\sigma\) | 53.2 mm | Liu et al. Case 4, Al/Ar, 8 kW, 0.7 Pa, gap 53.5 mm | gap과 자기장 구성이 함께 달라졌으므로 단순한 \(L\) 함수로 일반화할 수 없다. |
| Mean free path \(\lambda\) | 약 85 mm | Shi et al., Si/Ar, 0.2 Pa 조건에서 보고 | \(L=70\) mm에 대해 \(P_0\approx0.439\)다. LOS 전용 모델의 정당화 근거로는 약하다. |
| 실측 증착률 | 0.00486–0.1067 nm/s | Thelen et al. Table 1의 라이브러리별 값; 0.5 Pa Ar, 1.5-inch 타깃, 약 100 mm gap, DC/RF power별 조건 | 재료와 power가 다른 library-specific rate다. 하나의 보편 rate coefficient가 아니다. |
| 실측 증착률 | Pd DC 약 0.31 nm/s까지 | Thelen et al. Figure 4의 60 W 부근 그래프 판독 | 그래프 판독 근사값이며 Table 1의 library rate와 같은 실험 조건이 아니다. |
| 마스크 프로파일의 두께 계측 오차 | 약 ±5 nm | Shi et al., Bruker Contour GT-X3 optical profilometer | 절대 nm 두께 오차이며, Liu의 정규화 두께 오차와 직접 비교하면 안 된다. |
| ellipsometer 반복 측정 불확도 | 0.02 Å 미만으로 보고 | Liu et al., 위치별 30회 반복 측정 | 불확도 정의·traceability가 불명확해 전체 measurement uncertainty로 사용하지 않는다. |
| profiler 반복성 | 1 nm 또는 nominal step의 0.1% 중 큰 값 | Thelen et al., Ambios XP-2 | 100 nm 미만 막에서는 1 nm가 상대적으로 커져 rate uncertainty가 1%를 넘을 수 있다. |

출처: Liu et al. https://doi.org/10.1038/s41598-026-78632-w ; Shi et al. https://doi.org/10.3390/coatings10040357 ; Thelen et al. https://doi.org/10.1016/j.surfcoat.2025.131998

### 5.1 적용 범위 밖에서 실패하거나 검증되지 않은 조건

1. **압력 변화:** Liu의 Gaussian \(\sigma\)는 0.7 Pa에서 보정되었다. 다른 압력에서 같은 값을 쓰는 것은 검증되지 않았다. 압력 변화는 \(\lambda\)와 충돌 횟수를 바꾸므로 \(P_0\) 또는 \(\sigma(p)\)를 재보정해야 한다. https://doi.org/10.1038/s41598-026-78632-w
2. **재료 변화:** Al/Ar에서 보정한 \(\sigma\)나 소스 rate를 Ni/Pd/Pt/Ru, Si, Cu, Ti에 이전할 근거는 없다. 금속–Ar 유효 충돌 단면적, 원자 질량, 방출 에너지 분포가 달라진다. https://doi.org/10.1016/j.surfcoat.2025.131998
3. **타깃 geometry·racetrack 변화:** 균일 원형 소스 가정은 실제 타깃의 침식 분포·오프셋·비대칭을 놓칠 수 있다. Thelen의 16개 racetrack 측정 파일을 소스 입력의 독립 검증에 사용한다. https://doi.org/10.5281/zenodo.14775282
4. **강한 산란:** \(Kn=O(1)\)이면 LOS 단독 모델의 오차가 커질 수 있다. Shi의 85 mm mean free path와 70 mm gap에서 계산한 무충돌 확률은 약 0.44다. https://doi.org/10.3390/coatings10040357
5. **기판 운동:** 회전 주기가 한 simulation tick보다 짧으면 각도 평균을 수행해야 한다. 회전·공전 궤도가 바뀌면 고정된 radial kernel만으로 충분하지 않을 수 있다. Huang et al.은 회전·공전이 두께 분포에 미치는 영향을 보여준다. https://doi.org/10.3390/coatings11050599
6. **박막 밀도·조성 변화:** 벌크 밀도만 사용하면 다공성·저밀도 박막의 질량-두께 변환이 틀릴 수 있다. XRR은 두께와 밀도·계면 폭을 함께 평가할 수 있다. https://www.iso.org/standard/76403.html
7. **얇은 막의 계측 한계:** nominal thickness가 100 nm보다 작을 때 1 nm profiler repeatability는 상대오차를 크게 만들 수 있다. https://doi.org/10.1016/j.surfcoat.2025.131998
8. **마스크·edge scattering:** 작은 구멍·마스크 두께·기판과 마스크 간격이 중요해지면 단순 평면 LOS 커널이 edge effect를 놓친다. https://doi.org/10.3390/coatings10040357

## 6. 홀드아웃 검증 사례 제안

### 6.1 선택: Liu et al.의 Case 3를 홀드아웃으로 사용

Case 1에서 Gaussian \(\sigma\)를 보정하고 Case 3은 파라미터 재조정 없이 평가하는 방식이 가장 명확하다. Case 1–3은 동일한 기본 공정 조건과 58.5 mm gap을 사용하되, 자기장 구성이 다르므로 source map 변화에 대한 transfer test가 된다. 논문은 Case 1에서 보정한 \(\sigma=47.6\) mm를 Case 2·3에 적용한다. https://doi.org/10.1038/s41598-026-78632-w

**홀드아웃 입력 이력**

| 항목 | Case 3 입력 |
|---|---|
| 타깃·기판 재료 | Al 99.99% 타깃, 8-inch wafer |
| 가스 | Ar 99.999% |
| 압력 | 0.7 Pa |
| 전력 | 8 kW |
| 타깃-기판 간격 | 58.5 mm |
| 기판 회전 | 60 rpm |
| 온도 | 실온 |
| 증착 시간 | 145 s |
| 자기장/source 조건 | 논문 Figure 7(c)의 Case 3 구성 |
| 보정 파라미터 | Case 1에서만 구한 \(\sigma=47.6\) mm; Case 3에서는 재보정 금지 |

출처: Liu et al. https://doi.org/10.1038/s41598-026-78632-w

**입력 데이터의 주의:** Case 3의 수치 자기장 격자 파일은 공개 자료에서 **not found**이며 Figure 7(c) 이미지가 공개되어 있다. 엄격한 재현 실험에서는 저자에게 raw \(B_H(x,y)\) 배열을 요청한다. 이미지 digitization을 사용할 경우 그 좌표·픽셀 변환 불확도를 별도 기록한다.

### 6.2 예측 관측량과 오차 단위

1차 관측량은 네 반경 위치의 정규화 두께다.

\[
\tilde h(r)=\frac{h(r)}{h_{\max}}
\]

본문 Table 1의 반경 위치는 0, 31.36, 62.76, 94.08 mm다. 예측값은 각 반경의 정규화 두께이며, 오차는 무차원 RMSE와 % 상대오차로 보고한다. 49점 전체 지도를 평가할 때는 Appendix Table 5의 Case 3 데이터를 사용할 수 있지만, 좌표 표기와 본문 좌표가 10배 차이 나는 문제를 저자에게 확인하기 전에는 공간 좌표를 임의 보정하지 않는다. https://doi.org/10.1038/s41598-026-78632-w

논문에 보고된 Case 3의 네 반경 실측값은 0.9763, 0.9810, 0.9980, 0.9744이고, Gaussian 계산값은 0.9791, 0.9901, 0.9997, 0.9679다. 논문 표의 상대오차는 0.29%, 0.93%, 0.17%, 0.67%이며 평균은 약 0.52%다. 49점 지도에서의 Gaussian MAPE는 약 0.52%, RMSE는 약 0.0063, 최대 상대오차는 약 1.23%로 보고된다. 이 수치는 논문 저자의 결과이며, 새 구현의 독립 검증 결과가 아니다. https://doi.org/10.1038/s41598-026-78632-w

### 6.3 결과를 보기 전에 acceptance tolerance를 고정하는 방법

보편적인 스퍼터 두께 지도 acceptance tolerance는 **not found**다. 따라서 제품의 engineering tolerance와 측정 불확도를 먼저 고정해야 한다.

1. 사용 목적을 정한다. 여기서는 절대 nm 품질 보증이 아니라, 자기장 구성이 다른 조건의 두께 분포를 빠르게 선별하는 초기 screening으로 한정한다.
2. 홀드아웃 표를 모델 실행자에게 공개하기 전에 지표와 기준을 고정한다.
3. 초기 screening용 임시 기준으로 다음을 제안한다. 이는 표준값이 아니라 프로젝트용 사전등록 기준이다.
   - 정규화 RMSE \(\leq 0.01\)
   - MAPE \(\leq 1.0\%\)
   - 반경별 최대 절대 상대오차 \(\leq 2.0\%\)
4. 생산 판정에서는 이 임시 기준을 사용하지 않는다. 공정 담당자가 지정한 허용 두께 오차 \(T_{\mathrm{eng}}\)를 정하고, 측정·반복·좌표 정합 불확도를 합성해 \(u_c\)를 계산한다. 확장불확도 \(U=k u_c\)와 guard band를 적용하여 예를 들어
   \[
   |e|+U_{95}\leq T_{\mathrm{eng}}
   \]
   를 만족할 때만 합격으로 판정한다. decision rule은 JCGM 106을 참조한다. https://www.bipm.org/en/doi/10.59161/jcgm106-2012
5. Liu의 0.02 Å 미만 수치는 정의가 불명확하고, 세 번의 증착 간 run-to-run 변동이 별도로 공개되지 않아 \(u_c\)를 계산하기에 충분하지 않다. 생산 판정에는 원시 반복값과 교정 traceability를 추가로 받아야 한다. https://doi.org/10.1038/s41598-026-78632-w

**홀드아웃의 한계:** Case 3는 논문 안에서 이미 계산·평가된 공개 사례이므로, 우리 구현을 평가할 때는 Case 3 표를 모델 보정에 사용하지 않고 숨긴 상태로 실행해야 한다. 또한 이 테스트는 자기장 구성 transfer를 검증하지만 압력·전력·재료 변화에 대한 외삽 검증은 아니다.

## 7. 경쟁·리더보드와 표준 벤치마크 현황

스퍼터 증착의 기판 두께 지도, 타깃 power·pressure·geometry, 실측 uncertainty를 함께 제출하고 모델을 평가하는 공개 competition 또는 공통 leaderboard는 이번 조사에서 **not found**다. Kaggle·GitHub·Zenodo·Mendeley의 공개 자료는 개별 논문·코드·데이터셋 형태이며, 공통 train/test split과 동일 metric을 갖춘 대회는 확인되지 않았다.

따라서 자체 benchmark를 만들 때는 행 단위 random split을 피하고, 아래와 같이 공정 조건 전체를 hold out해야 한다.

- Source holdout: 타깃 racetrack 또는 재료를 통째로 제외한다.
- Transport holdout: pressure × gap 조합을 통째로 제외한다.
- Geometry holdout: magnet arrangement 또는 기판 운동 구성을 통째로 제외한다.
- Final map holdout: wafer/run 전체를 제외한다. 같은 wafer의 인접 좌표를 train과 test로 나누면 공간 상관 때문에 성능이 과대평가될 수 있다.
- Reproducibility: raw input, calibration, code version, random seed, output table, uncertainty, license를 한 묶음으로 고정한다.

참고 데이터 후보: Thelen et al. https://doi.org/10.5281/zenodo.14775282 ; Liu et al. https://doi.org/10.1038/s41598-026-78632-w ; Infineon data https://doi.org/10.5281/zenodo.23442538

## 8. 우리 시뮬레이터에 대한 권고

### 8.1 구현 권고

1. **소스와 수송을 분리한다.** \(q_t(x,y)\)는 측정 racetrack 또는 독립 소스 모델에서 받고, transport kernel은 \(L,p,T,\sigma_{\mathrm{eff}}\), 각도 분포와 기판 운동을 사용한다. Thelen racetrack 파일은 소스 입력 검증에 우선 활용한다. https://doi.org/10.5281/zenodo.14775282
2. **v0은 LOS + Gaussian 혼합으로 시작한다.** \(P_0=e^{-L/\lambda}\)를 무충돌 생존확률로 사용하고, 충돌한 입자는 보정된 Gaussian 또는 Monte Carlo transport kernel로 전달한다. Gaussian \(\sigma\)는 공정 조건별 유효값으로 저장한다. https://doi.org/10.1038/s41598-026-78632-w ; https://doi.org/10.1016/j.vacuum.2026.115807
3. **절대 rate와 공간 분포를 별도로 검증한다.** 절대 증착률은 witness coupon·profiler·XRR로 보정하고, 정규화 지도는 공간 kernel만 검증하는 데 사용한다. ISO 16413과 NIST SRM-2530을 계측 기준으로 활용한다. https://www.iso.org/standard/76403.html ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-109.pdf
4. **시간 이력을 저장한다.** 매 tick에 power setpoint만 저장하지 말고 actual V/I, RF forward/reflected, pressure, shutter state, substrate phase를 기록한다. 30초 tick 안에 회전이 여러 번 발생하면 해당 tick 전달행렬을 회전 평균한다.
5. **질량 보존을 강제한다.** 각 source cell에서 substrate collection, wall loss, 기타 손실의 합이 1이 되도록 하고, 재료별 밀도·몰질량을 적용해 두께를 계산한다.
6. **불확도를 모델 결과와 함께 출력한다.** 측정값의 반복성, calibration, 좌표 정합, source rate, \(\sigma\) 보정 불확도를 분리한다. JCGM 100과 JCGM 106에 맞춰 불확도·guard band를 저장한다. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 8.2 우선 확보할 공개 자료와 추가 계측

| 우선순위 | 확보·실행 항목 | 목적 | 근거 URL |
|---|---|---|---|
| P0 | Liu Case 1–4 표를 원시 표 형태로 추출하고, Appendix 좌표 단위와 자기장 raw grid를 저자에게 확인 | 직접 두께 지도 검증의 좌표·입력 결함 해소 | https://doi.org/10.1038/s41598-026-78632-w |
| P0 | Thelen Zenodo 16개 racetrack 파일을 소스 분포 benchmark로 등록 | 타깃 소스 분포의 독립 입력 검증 | https://doi.org/10.5281/zenodo.14775282 |
| P0 | CDG 교정 이력·pressure trace·target V/I·shutter event·gap/tilt 계측을 신규 실험에 추가 | 공개 자료의 가장 큰 입력 이력 공백 보완 | https://www.iso.org/standard/85890.html ; https://www.iso.org/standard/67152.html |
| P1 | Shi의 마스크 1D profile과 Huang의 XRR profile을 별도 회귀 테스트로 등록 | 마스크 edge와 기판 운동/공전의 제한적 검증 | https://doi.org/10.3390/coatings10040357 ; https://doi.org/10.3390/coatings11050599 |
| P1 | RustBCA로 material/ion 조건별 source yield를 계산하고 실험 rate와 비교 | source term의 재료 의존성 검증 | https://github.com/lcpp-org/RustBCA ; https://doi.org/10.21105/joss.03298 |
| P1 | pySIMTRA 또는 SPUTRA를 같은 pressure-gap 조건에서 교차 실행 | gas transport kernel의 코드 간 일치 확인 | https://github.com/felixthln/pysimtra ; https://github.com/SPUTRA-Creator/SPUTRA |
| P2 | Infineon 데이터로 virtual metrology baseline을 따로 평가 | 센서-두께 상관 모델의 별도 benchmark | https://doi.org/10.5281/zenodo.16881338 ; https://doi.org/10.3233/FAIA251482 |
| P2 | Mendeley ring-resolved package로 ring transfer 재현 | multi-stage simulation coupling regression | https://doi.org/10.17632/p73mm3vssw.1 |

## 9. 이번 관점이 바꾸는 것 → 근거

| 이번 관점이 바꾸는 것 | 구체적 권고 | 근거 URL |
|---|---|---|
| 하나의 실험 논문을 전체 골드 스탠더드로 취급하지 않음 | 실측 wafer map, 타깃 racetrack, scalar virtual metrology, simulation output을 서로 다른 benchmark tier로 분리 | https://doi.org/10.1038/s41598-026-78632-w ; https://doi.org/10.5281/zenodo.14775282 ; https://doi.org/10.5281/zenodo.23442538 |
| 소스항을 균일 상수로 두지 않음 | Thelen의 16개 racetrack 파일 또는 자체 타깃 계측을 \(q_t(x,y)\) 입력으로 사용 | https://doi.org/10.5281/zenodo.14775282 |
| Gaussian spread를 평균자유행로로 오해하지 않음 | \(\lambda\)는 기체 충돌 물리, \(\sigma\)는 조건별 보정된 공간 확산 계수로 분리 | https://doi.org/10.1038/s41598-026-78632-w ; https://doi.org/10.3390/coatings11050599 |
| LOS만으로 고압 조건을 처리하지 않음 | \(P_0=e^{-L/\lambda}\)와 \(1-P_0\)를 구분하고, 산란 kernel 또는 Monte Carlo를 사용 | https://doi.org/10.3390/coatings10040357 ; https://doi.org/10.1016/j.vacuum.2026.115807 |
| 계측값과 모델 출력의 단위를 분리 | 정규화 두께 지도는 공간 형상 검증, 절대 nm 두께는 rate·밀도·질량수지 검증에 사용 | https://doi.org/10.1038/s41598-026-78632-w ; https://www.iso.org/standard/76403.html |
| pressure/power/time을 recipe 값만으로 저장하지 않음 | CDG 교정, 실제 target V/I, RF forward/reflected, shutter event, gap/tilt를 저장 | https://www.iso.org/standard/85890.html ; https://www.iso.org/standard/67152.html |
| 독립 검증의 분할 단위를 wafer/run/configuration으로 변경 | 같은 wafer의 인접 좌표를 train/test로 나누지 않고, Case 3와 같은 전체 조건을 hold out | https://doi.org/10.1038/s41598-026-78632-w ; https://doi.org/10.3233/FAIA251482 |
| 오픈소스의 범위를 정확히 판단 | RustBCA는 소스 공개 BCA, pySIMTRA는 wrapper, SIMTRA는 별도 binary, SPUTRA는 MIT 실행 파일 중심으로 구분 | https://github.com/lcpp-org/RustBCA ; https://github.com/felixthln/pysimtra ; https://www.ugent.be/ea/emsme/en/research/etching/plasma-modelling/simtra.htm ; https://github.com/SPUTRA-Creator/SPUTRA |
| 불확도를 acceptance 기준에 포함 | 제품 허용오차를 먼저 정하고 GUM/JCGM 106 guard band를 적용 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |

## 10. 참고문헌·원본 URL

1. Liu et al. (2026), Scientific Reports, “A semi-discrete calibration-prediction framework for deposition uniformity in magnetron sputtering under complex magnetic fields.” https://doi.org/10.1038/s41598-026-78632-w
2. Huang, H.; Jiang, L.; Yao, Y.; Zhang, Z.; Wang, Z.; Qi, R. (2021), Coatings 11(5), 599, “Controlling Film Thickness Distribution by Magnetron Sputtering with Rotation and Revolution.” https://doi.org/10.3390/coatings11050599
3. Shi, Y.; Liu, B.; Du, Y.; He, M.; Li, W. (2020), Coatings 10(4), 357, “Theoretical and Experimental Study of Particle Distribution from Magnetron Sputtering with Masks for Accurate Thickness Profile Control.” https://doi.org/10.3390/coatings10040357
4. Thelen et al. (2025), Surface and Coatings Technology 503, 131998, “A Python-Based Approach to Sputter Deposition Simulations in Combinatorial Materials Science.” https://doi.org/10.1016/j.surfcoat.2025.131998
5. Thelen et al. dataset, Zenodo record 14775282. https://doi.org/10.5281/zenodo.14775282
6. Jin et al. (2026), SSRN preprint, “A Ring-Resolved Transfer Framework for DC Magnetron Sputtering: From Plasma to Substrate.” https://doi.org/10.2139/ssrn.7134860
7. Jin et al. (2026), Mendeley Data, “Code and Processed Dataset for a Ring-Resolved Transfer Framework in DC Magnetron Sputtering.” https://doi.org/10.17632/p73mm3vssw.1
8. Bouazza (online 2026; Vacuum 255, 115807, 2027 issue), “SPUTRA: An integrated and validated Monte Carlo tool for magnetron sputter deposition.” https://doi.org/10.1016/j.vacuum.2026.115807
9. SPUTRA software repository. https://github.com/SPUTRA-Creator/SPUTRA
10. Mević et al. (2025), ECAI 2025 PAIS track, Infineon AlCu/WTi virtual metrology dataset paper. https://doi.org/10.3233/FAIA251482
11. Infineon dataset v1. https://doi.org/10.5281/zenodo.16881338
12. Infineon AlCu dataset v2. https://doi.org/10.5281/zenodo.23442538
13. Li, C. et al. (2024), Crystals 14(5), 389, “Design and Study of Composite Film Preparation Platform.” https://doi.org/10.3390/cryst14050389
14. Drobny, J. T.; Curreli, D. (2021), Journal of Open Source Software 6(64), 3298, “RustBCA: A High-Performance Binary-Collision-Approximation Code for Ion-Material Interactions.” https://doi.org/10.21105/joss.03298
15. RustBCA source code. https://github.com/lcpp-org/RustBCA
16. pySIMTRA source code. https://github.com/felixthln/pysimtra
17. SIMTRA official download and description. https://www.ugent.be/ea/emsme/en/research/etching/plasma-modelling/simtra.htm
18. SDTrimSP-GUI source code. https://github.com/psszabo/SDTrimSP-GUI
19. BCA-GUIDE source code. https://github.com/atomicplasmaphysics/BCA-GUIDE
20. SDTrimSP licensing information. https://www.max-planck-innovation.com/produkte/SDTrimSP
21. ISO 16413:2020, XRR thin-film thickness/density/interface-width measurement. https://www.iso.org/standard/76403.html
22. ISO 3567:2026, vacuum gauge calibration by direct comparison. https://www.iso.org/standard/85890.html
23. ISO 20146:2019, capacitance diaphragm gauge specification/calibration/uncertainty. https://www.iso.org/standard/67152.html
24. NIST SRM-2530 preparation and certification, NIST Special Publication 260-109 (1988). https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-109.pdf
25. JCGM 100:2008, Guide to the Expression of Uncertainty in Measurement. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e
26. JCGM 106:2012, The role of measurement uncertainty in conformity assessment. https://www.bipm.org/en/doi/10.59161/jcgm106-2012

---

**최종 판단:** 현재 공개 증거만으로는 “모든 재료·압력·전력·geometry에서 검증된 범용 sputter thickness engine”을 주장할 수 없다. 하지만 Liu의 49점 실측 지도, Thelen의 타깃 racetrack·조성 패키지, Shi/Huang의 제한된 실험 프로파일, RustBCA·pySIMTRA·SPUTRA의 소스/수송 계산을 서로 다른 검증 계층으로 조합하면, 축약 모델의 소스항·기체 전달·최종 두께를 단계별로 검증하는 현실적인 공개 benchmark suite를 만들 수 있다.