---
id: P101-webgpt-data
question_id: P101
domain: common-engine
source: webgpt-data
title: 진공 펌프의 유동 영역 전환과 배기 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — VACUUM_PUMP 행의 공정 모델·실측 연결 한계
---
# P101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P101 · 공개 데이터 · 벤치마크 · 오픈소스
## 전이유동을 포함하는 용기 배기(pump-down) 모델의 재사용 가능한 증거 조사

- 조사 기준일: 2026-11-29
- 대상: 공정 독립 공통 물리 엔진의 용기·포트·배관·펌프 배기 모델
- 관점: 공개 실험 데이터, 벤치마크 인스턴스, 오픈소스 코드, 재현 패키지, 공개 경진/챌린지
- 범위 제한: 기존 P101 일반 조사에서 이미 설명한 Leybold/Pfeiffer 기본 설명, Tison, Miki, Kunze 2024, Grigorov 2025 논문 본문 등의 일반 모델 설명은 반복하지 않는다. 이 보고서는 재사용·라이선스·파일 크기·원자료 위치·검증 가능 범위·결함을 추가로 확인한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P101/webgpt.md

## 0. 결론 요약

### 0.1 가장 중요한 발견

1. **공개된 단일 실험 패키지 중 용기 체적, 펌프 속도 곡선, 배관의 실제 치수, 기체 조성, 온도 이력, 게이지 불확도, 점성→전이→분자 유동 전 구간의 압력-시간 원자료를 모두 갖춘 완전한 펌프다운 사례는 찾지 못했다.** 따라서 현 단계에서 공개 자료만으로 실제 장치의 전이유동 펌프다운을 end-to-end로 독립 검증했다고 주장하면 안 된다.
2. 새로 확인한 **Fujimoto & Usami (1984)**는 짧은 원형 관·오리피스의 압력감쇠 방법, 건조 공기, 시험 형상, 게이지 불확도와 Kn 범위가 공개되어 있어 원형 관의 전이영역 conductance 검증에 유용하다. 다만 원시 \(p(t)\) 표는 공개되지 않고, 주된 결과는 conductance 대 \(1/Kn\) 그래프다.
3. 새로 확인한 **Holloway & Pritchard (2017)**는 실제 20,000 L 산업용 챔버의 압력-시간 표, 6 in 배관, 등가 배관 길이, 펌프 공칭 속도, 압력·시간 오차를 제공한다. 그러나 최대 \(Kn\)이 \(1.4\times10^{-7}\)인 점성유동 사례이므로 전이유동 검증 자료는 아니다.
4. **Keller et al. (1974), NASA CR-134477**은 헬륨·질소·아르곤의 초기 배기 곡선과 부록 표를 제공한다. 챔버 형상과 반복 재현성은 알려져 있지만, 연결관의 정확한 길이와 내경은 not found다.
5. **Kunze et al. (2022)의 Zenodo 재현 패키지**는 이 조사에서 가장 직접적인 재사용 가능한 compact conductance 코드다. 원형·직사각형 채널의 점성/슬립/자기확산/분자 흐름을 결합하는 모델 코드와 문헌 데이터 파일을 포함한다. 단, 이는 펌프다운 시스템 전체가 아니라 관의 질량유량 closure다.
6. 전이영역의 생산 모델은 **Knudsen 수 경계에서 공식을 불연속 전환하는 방식보다, Kunze 계열의 연속적인 analytical closure model(ACM/SED 계열)을 각 직선 관 구간에 적용하고, 측정한 펌프 속도 곡선과 직렬 결합하는 방식**을 우선 권고한다. 짧은 관·오리피스는 Fujimoto 상관식 또는 별도 lookup으로 분리한다.
7. 3-D 엘보·분기·복잡한 단면을 검증하는 데는 SPARTA/PICLas/dsmcFoam+ 같은 DSMC 계열을 오프라인 기준 솔버로 쓰는 편이 현실적이다. Molflow+는 분자유동 한계 검증용이지 전이유동 전체의 대체 솔버가 아니다.
8. 진공 펌프다운에 특화된 공개 대회·leaderboard는 not found다. TransportBench는 비평형 유동의 공개 수치 벤치마크이지 펌프다운 경진대회가 아니다.

### 0.2 공통 물리 엔진에 대한 판단

현재 확인된 엔진의 용기·포트·펌프 연결은 유지하되, 다음을 별도 검증 대상으로 분리해야 한다.

- **기하/체적 검증:** CAD 체적과 독립적인 gas-expansion 체적 측정을 비교한다.
- **관 conductance 검증:** Fujimoto의 원형 단관·오리피스 자료와 기존 P101의 Kunze 2024 직사각형 미세채널 원자료를 사용한다.
- **펌프 속도 검증:** 펌프 제조사 공칭 속도가 아니라 ISO 시험 방법으로 측정한 \(S_p(p,\mathrm{gas})\) 곡선을 사용한다.
- **통합 펌프다운 검증:** Holloway의 산업용 챔버 자료로 점성유동 구간의 체적·배관·펌프 결합 및 시간 적분을 확인한다.
- **고진공 한계 검증:** Molflow+ 또는 kinetic solver와 비교하되, 이를 실험 검증으로 잘못 분류하지 않는다.
- **3-D 확장 검증:** PICLas/SPARTA에서 엘보·분기·근접 엘보의 국소 conductance를 계산하고, 그 결과를 compact network 모델의 별도 형상 계수로 축약한다.

---

# 1. 공개 실험 자료와 재사용성

## 1.1 Fujimoto & Usami (1984): 짧은 원형 관의 압력감쇠 conductance 실험

**자료 유형:** 원형 관/오리피스의 실험 conductance 데이터. 전이유동 벤치마크로 유용하지만, 완전한 펌프다운 \(p(t)\) 원자료는 아니다.

- 논문: K. Fujimoto and M. Usami, 1984, *Journal of Fluids Engineering*, Vol. 106, No. 4, pp. 367–373.
- 원문 PDF 공개 사본: https://www.electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Fluids%20Engineering/J.Fluids.Engineering.1984.Vol.106.N4.pdf
- DOI: not found.
- 라이선스: not found. 공개 PDF 미러는 재배포·상업적 재사용 권리를 의미하지 않는다.
- 파일 크기: not found.
- 획득 방법: 위 PDF의 Table 1, Table 2 및 Figures 2–13을 직접 확인한다. 별도 CSV/Zenodo 원자료는 not found.

### 시험 경계와 입력

- 기체는 실리카겔 건조기를 통과시킨 공기다.
- 시험 용기는 직경 약 0.60 m의 원통형 탱크이며, 상류 source chamber 길이 약 0.40 m, 하류 expansion chamber 길이 약 1.60 m로 구성된다.
- 두 체적은 단순 원통으로 계산하면 각각 약 \(0.113\ \mathrm{m^3}\), \(0.452\ \mathrm{m^3}\)다. 이 값은 공개된 외형 치수로 계산한 기하 체적이며, 실제 유효 체적의 교정값은 아니다.
- 관/오리피스 형상은 Table 1에 직경과 길이로 정리되어 있다. 표에는 여러 직경·길이 조합과 치수 오차가 제시되어 있다. PDF의 기계 판독 텍스트가 표의 열을 완전히 보존하지 않으므로 개별 치수를 자동 추출해 그대로 코드에 넣는 것은 권하지 않는다.
- 온도는 대략 288–298 K 범위에서 관리되었다.
- 압력은 MKS Baratron capacitance manometer 계열로 측정되며, 0.1 Pa 이상에서 reading 기준 약 0.2% 정확도가 보고된다. 게이지 응답시간은 장비별로 수십 ms에서 수백 ms 범위다. 정확한 모델-응답시간 대응은 원문 표/그림에서 다시 확인해야 한다.

### 원자료 위치와 검증 범위

- **Table 1:** 시험 aperture의 기하 치수.
- **Table 2:** 고압비 조건에 대한 empirical correlation 계수 표.
- **Figure 2:** 압력감쇠법의 개념도. 측정된 전체 \(p(t)\) 시계열 그림은 아니다.
- **Figure 3:** outgassing 보정에 관한 그림.
- **Figures 4–13:** 정규화 conductance와 역 Knudsen 수의 관계 및 압력비별 결과.
- 따라서 이 자료로 직접 검증할 수 있는 것은 \(C(Kn,L/D,p_s/p_e)\) 형태의 관 conductance와 압력감쇠법의 일관성이다. 펌프의 \(S_p(p)\), 실제 용기 펌프다운 전체 곡선은 검증할 수 없다.

### 논문에서 사용하는 압력감쇠 계산

상류 용기 체적을 \(V_s\), 상류 압력을 \(p_s\), 하류 압력을 \(p_e\)라 하면, outgassing을 무시한 압력감쇠법의 throughput은

\[
Q=-V_s\frac{dp_s}{dt}
\]

이고 conductance는

\[
C=\frac{Q}{p_s-p_e}
\]

다. 단위는 \(Q:\mathrm{Pa\,m^3/s}\), \(C:\mathrm{m^3/s}\)다. 실제 실험에서는 벽면 outgassing이 \(dp_s/dt\)에 섞이므로,

\[
Q_{\mathrm{line}}=-V_s\frac{dp_s}{dt}-Q_{\mathrm{og}}
\]

처럼 별도 outgassing 항을 분리해야 한다. 논문은 분자유동 영역의 압력 의존성을 사용해 outgassing 영향을 보정한다.

### 유효 범위와 결함

- 논문은 짧은 관/오리피스의 길이-직경비, Reynolds 수, \(1/Kn\), 상·하류 압력비에 따라 empirical correlation을 분리한다. 즉, 하나의 상관식이 모든 압력비와 모든 \(L/D\)에 유효하다고 보지 않는다.
- 고압비 조건의 correlation은 \(Re<2800\), \(1/Kn<4000\), \(p_s/p_e>100\) 조건을 제시한다. 저압비 조건은 별도 correlation을 사용하며 적용 범위가 더 좁다.
- Equation (22)에 \(A=0.907\), \(B=10.4\), \(C=16.1\)이 제시되지만, PDF 텍스트 추출에서 식의 분자·분모 구조가 손상되어 있다. 계수만 복사해 구현하지 말고 원문 페이지 이미지를 확인해야 한다. 계수의 별도 단위 표기는 not found이며, 정규화 식의 계수로 보이더라도 원문 확인 전에는 dimensionless로 확정하지 않는다.
- Table 2의 \(a,b,c\) 수치 범위는 공개 PDF의 기계 판독 텍스트가 열 정렬을 잃어 안전하게 추출되지 않았다. 정확한 범위는 not found.
- 여러 aperture를 충분히 떨어뜨려 설치한 실험이므로 근접 엘보·티·복잡한 3-D 배관 간섭을 검증하지 않는다.
- 라이선스와 원시 압력-시간 표가 없으므로, 이 자료는 관 conductance의 공개 실험 기준으로 사용하고 원시 \(p(t)\)를 재현하는 데이터셋으로 분류하지 않는다.

## 1.2 Holloway & Pritchard (2017): 산업용 챔버의 실제 압력-시간 표

**자료 유형:** 실제 산업용 저압 챔버의 펌프다운 곡선 및 표. 통합 펌프다운 검증에 적합하지만 전이유동 자료는 아니다.

- 논문: Paul H. Holloway and David G. Pritchard, 2017, *Poultry Science*, 96(8), 2528–2539.
- DOI: https://doi.org/10.3382/ps/pex066
- 공개 논문 페이지: https://academic.oup.com/ps/article/96/8/2528/3830238
- PDF: https://www.lapsinfo.com/sites/default/files/23_poultry_science_-_holloway_pritchard_-_2017.pdf
- 라이선스: CC BY-NC 4.0. 비상업 조건이므로 상업 제품에 데이터/문서 원문을 포함하려면 별도 권리 검토가 필요하다.
- 별도 데이터 파일: not found. 논문 Table 1/2와 Figures 2/3이 데이터 위치다.
- PDF 파일 크기: not found.

### 장치와 배관

- 챔버는 직경 2.13 m, 길이 5.33 m의 원통형이며 논문은 체적을 약 20,000 L로 취급한다.
- 배관 내경은 15.2 cm(6 in), HDPE 배관이다.
- Quincy QSVI-50 wet screw compressor를 사용하며 공칭 속도는 20,700 L/min이다.
- 배관 엘보·밸브의 등가 길이는 15.2 cm 배관에서 90° 엘보 4.88 m, 45° 엘보 2.44 m, 밸브 1.07 m로 취급한다. 시스템별 총 등가 길이는 38.2, 25.9, 21.6, 16.2 m로 제시된다.
- 기체는 대기 공기이며 수증기/습도 조건도 별도로 다룬다. 따라서 완전히 건조한 단일 기체의 고유 물성 검증은 아니다.

### 원자료 위치와 불확도

- **Table 1:** 챔버 1의 압력-시간 및 이론 비교 표. 압력은 약 758 Torr에서 153 Torr까지 기록된다.
- **Table 2:** 4개 상업용 챔버의 비교 데이터.
- **Figures 2–3:** 밸브 개방/부분 폐쇄 및 실험-이론 비교 곡선.
- 논문은 압력 오차 약 0.2%, 최대 시간 오차 약 4%를 보고한다. Table 2 시스템 간 비교에는 약 ±1 Torr, ±1 s 수준의 편차가 제시된다.
- P62 pressure gauge를 Ashcroft 정밀 벨로즈 기준기로 교정했다고 보고하며, 기준기의 정확도는 0.25%다.

### 검증할 수 있는 것과 없는 것

검증 가능:

- 용기 체적, 배관 등가 길이, 공칭 펌프 속도를 결합한 점성유동 영역의 압력 감쇠.
- 밸브 개도 변경을 별도의 제어 상태로 처리하는 구현.
- pressure/time sampling, 압력 단위 변환, threshold 도달 시간.
- 가스 부하/습도 차이가 펌프다운에 미치는 영향의 방향성.

검증 불가:

- 전이유동 및 분자유동 conductance.
- 압력에 따른 실제 pump speed curve \(S_p(p)\). 논문은 공칭 속도를 제공하지만 전체 압력 구간의 독립 측정 곡선을 제공하지 않는다.
- 실제 배관의 모든 직선 길이와 각 엘보의 3-D 형상. 일부는 등가 길이로 축약된다.
- 깨끗한 단일 기체의 기체-벽면 accommodation coefficient.

### 중요한 적용 한계

논문이 계산한 최대 Knudsen 수는 약 \(1.4\times10^{-7}\)로, 실험은 사실상 점성유동 영역이다. 따라서 이 자료는 통합 펌프다운 적분기와 점성유동 가지의 검증용이지, 전이유동 전환 모델의 증거가 아니다. 또한 논문은 대부분의 시험 구간에서 turbulent viscous flow를 설명하면서 Poiseuille 형태의 conductance 표현도 사용한다. 이 표현을 전이영역의 보편 계수로 옮기면 안 된다.

## 1.3 Keller, Cunnington & Glassford (1974): NASA CR-134477의 다기체 초기 배기 곡선

**자료 유형:** 세 기체의 초기 배기 압력-시간 곡선과 부록 표.

- 논문/보고서: C. W. Keller, G. R. Cunnington, A. P. Glassford, 1974, *Thermal Performance of Multilayer Insulations*, NASA CR-134477.
- NASA 원문 PDF: https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf
- NASA NTRS 기록: https://ntrs.nasa.gov/citations/19740014451
- 라이선스: not found. NASA NTRS에서 공개 접근 가능하다는 사실만으로 모든 원문·그림의 재배포 권리가 확정되지는 않는다.
- PDF 파일 크기: not found.
- 별도 CSV/원시 데이터: not found. 보고서 Figure 5-12와 Appendix B를 사용한다.

### 시험 조건

- 빈 진공 챔버의 직경 약 76.2 cm, 높이 약 55.9 cm가 기술되어 있다. 원통 기하로 계산한 외형 체적은 약 \(0.255\ \mathrm{m^3}\)이며, 내부 부품을 반영한 교정 체적은 not found.
- 헬륨, 질소, 아르곤 세 기체의 초기 배기를 비교한다.
- 초기 압력은 약 760 Torr다.
- 기계식 펌프로 약 2–3분 내 0.010 Torr 미만에 도달하고, 이후 고진공 펌프가 사용된다.
- 15.2 cm 확산펌프와 Barocel 압력계, 이후 이온화 게이지가 언급된다.
- 기계식 펌프 연결은 “짧고 큰 직경”으로 묘사되지만, 정확한 연결관 내경·길이는 not found.

### 원자료 위치와 계측 한계

- **Figure 5-12:** 헬륨·질소·아르곤의 빈 챔버 초기 압력-시간 곡선.
- **Appendix B:** 기체 배기 실험의 표 형식 데이터가 포함된다.
- 반복 배기 재현성은 약 ±1%로 보고된다.
- Barocel 게이지의 영점 오차는 약 ±0.001 Torr로 기술되며, 0.005 Torr 이하 절대압력은 해당 게이지로 신뢰할 수 없다고 설명한다. 더 낮은 압력에는 이온화 게이지를 사용한다.

### 사용 가능 범위와 결함

- 다기체의 초기 배기에서 가스종에 따른 차이, 게이지 범위 전환, 펌프 단계 변경의 방향성을 검증할 수 있다.
- 정확한 line conductance를 역산할 만큼 연결관 치수가 공개되지 않았다.
- 가스 온도의 독립적인 시간 이력, pump speed curve, line roughness는 not found.
- Figure 5-12는 고압에서 저압으로 이어지는 압력-시간 증거지만, 원시 센서 로그 파일은 not found.
- 따라서 이 자료는 다기체 통합 곡선의 부분 검증에 사용하고, conductance coefficient fitting의 기준 자료로는 사용하지 않는다.

## 1.4 Butts et al. (2024): 대형 액체수소 저장 탱크 단열 공간의 장시간 배기

**자료 유형:** 대형 annular insulation space의 실규모 펌프다운 이력. 대형 체적·다단 펌프·수분 outgassing 검증에 유용하나 전이유동 conductance 데이터는 아니다.

- 논문: M. Butts, S. Cihlar, A. M. Swanger, J. E. Fesmire, J. Jacobson, 2024, *IOP Conference Series: Materials Science and Engineering*, 1301, 012066.
- DOI: https://doi.org/10.1088/1757-899X/1301/1/012066
- 공개 PDF/NASA NTRS: https://ntrs.nasa.gov/citations/20240007454
- 라이선스: 논문 페이지는 CC BY 4.0으로 표시한다. 별도 원시 데이터 패키지는 not found.
- PDF 파일 크기: not found.

### 공개된 장치·곡선

- 218 m³급 annular insulation space 사례에서 약 102 m³/h 공칭 펌프를 사용하고, 첫 주에 약 5 Torr까지, 총 약 42 active days 후 약 200 mTorr까지 내려간 이력이 기술된다.
- 3,200 m³급 저장 탱크 사례에서는 annular volume 약 1,642 m³, pump-out port 직경 약 20.32 cm, manifold 직경 76 mm 초과가 제시된다.
- 표에는 roughing pump, turbo pump 등의 단계와 active pump 시간, 도달 압력이 정리되어 있다.
- **Table 1 및 Figures 2–3**가 압력-시간 및 장치 비교의 주요 위치다.

### 검증할 수 있는 것과 없는 것

- 대형 체적의 시간상수, 다단 펌프의 장치 상태 전환, 장시간 수분 outgassing과 pressure plateau의 영향은 검증할 수 있다.
- 실제 기체는 건조한 단일 기체가 아니라 수분·질소 등 잔류 가스와 outgassing이 섞인 시스템이다.
- 218 m³ 사례의 배관 내경·길이, 3-D manifold 상세, 펌프의 압력별 속도 곡선은 not found.
- 압력 게이지의 교정 불확도·응답시간은 not found.
- 약 500 mTorr에서의 펌프 단계 변경은 장비 운전 단계의 crossover이지, Knudsen 수에 따른 점성/전이/분자 유동 경계와 같은 개념이 아니다.
- 따라서 이 자료는 대형 장치의 pump-stage state machine과 outgassing load 검증용이지, 관 conductance의 regime switching 계수 검증용이 아니다.

## 1.5 기존 P101에서 이미 조사한 Kunze et al. (2024) 자료: 중복 설명 없이 holdout으로 재사용

기존 일반 조사에 이미 상세하게 기록된 Kunze et al. (2024)의 직사각형 미세채널 원자료는 이 보고서에서 재설명하지 않는다. 기존 파일과 Zenodo record를 기준으로 원자료의 파일명, 기하, 가스, 불확도, 파일 크기 및 라이선스를 확인한 뒤, **이 프로젝트의 파라미터 보정에는 사용하지 않고 독립 holdout으로 봉인**하는 것이 좋다.

- 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P101/webgpt.md
- 논문 DOI: https://doi.org/10.1038/s41598-024-59027-1
- 데이터 record: https://zenodo.org/records/10010163

이 자료는 압력차를 가진 두 체적과 일정 단면 채널 사이의 시간 이력을 제공하므로 관 conductance submodel 검증에는 강하다. 그러나 실제 펌프가 달린 용기 펌프다운과는 경계조건이 다르다. 따라서 이 자료 하나만으로 pump speed \(S_p(p)\)까지 검증했다고 주장하지 않는다.

## 1.6 Grigorov et al. (2025): JFM 보충자료 다운로드 링크 추가 확인

- 논문: E. Grigorov et al., 2025, *Journal of Fluid Mechanics*, 1025, A13.
- DOI: https://doi.org/10.1017/jfm.2025.10949
- 논문 페이지: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/measurements-of-the-poiseuille-coefficient-in-the-slip-and-transitional-flow-regimes/28ABB73132A68343536A4F55C40C4437
- 보충자료 ZIP: https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS002211202510949X/resource/name/S002211202510949Xsup001.zip
- 페이지에 표시된 보충자료 크기: 7 MB.
- 라이선스: not found.
- ZIP 내부 파일 구조, 원시 데이터의 열 이름, 개별 실험의 관 치수·온도·게이지 불확도는 현재 접근 가능한 페이지에서 확인되지 않았다: not found.

기존 P101 일반 조사에서 이 논문 자체는 이미 언급되었으므로 여기서는 보충자료 링크의 존재와 크기만 추가한다. 실제 파일을 다운로드해 메타데이터·원시 표·라이선스를 검사하기 전까지 validation dataset으로 승인하지 않는다.

---

# 2. 공개 benchmark instances와 재현성 패키지

## 2.1 Kunze et al. (2022) Zenodo 코드·문헌 데이터 패키지

**자료 유형:** compact conductance 모델의 코드와 문헌 기반 데이터 묶음.

- 논문: Kunze et al., 2022, *Scientific Reports*, 12, 2057, “Molecular diameters of rarefied gases”.
- 논문 DOI: https://doi.org/10.1038/s41598-022-05871-y
- Zenodo package: https://zenodo.org/records/5902778
- DOI: https://doi.org/10.5281/zenodo.5902778
- 라이선스: CC BY 4.0.
- 패키지 총 크기: 약 10.1 MB.
- 획득: Zenodo record의 Download all 또는 개별 파일 다운로드.
- 포함 파일: helpers.py, lit_data.py, litdata.zip, plots.py, sed_model.py, smoluchowski.py, README.txt 등.

### 재사용할 수 있는 것

- 원형·직사각형 채널의 질량유량 계산 코드.
- Poiseuille/슬립 흐름, self-diffusion, free-molecular 흐름의 결합.
- Smoluchowski geometry integral을 이용한 단면 형상 처리.
- 문헌 데이터의 fitting 및 plot 생성 스크립트.
- 문헌 실험 데이터의 일부를 CSV 묶음으로 재현하는 기능.

### 재사용할 수 없는 것

- 용기·포트·펌프·밸브 전체를 포함하는 펌프다운 시스템.
- 압력별 실제 펌프 속도 곡선 \(S_p(p)\).
- 펌프 제어 상태, roughing/turbo 전환, outgassing, leak, 열전달.
- 임의 3-D 배관·근접 엘보·티의 유동 상호작용.
- 제조 장치의 실험 데이터가 포함된 독립 end-to-end validation package.

### 알려진 결함/재현성 한계

- Zenodo record의 CC BY 4.0은 데이터와 코드 패키지의 재사용 조건을 제공하지만, MIT/BSD와 같은 전형적인 소프트웨어 전용 라이선스는 아니다. 코드 배포에 포함할 때는 저작권 표시와 라이선스 호환성을 별도 확인한다.
- 패키지에는 코드·문헌 데이터·README가 있지만, 고정된 Python environment lock, CI 테스트, 완전한 pumpdown regression suite는 not found.
- 모델의 gas-specific effective molecular diameter \(d_{\mathrm{tr}}\)는 문헌 원형 관 자료를 fitting하는 계수다. 이를 실제 kinetic collision diameter와 동일시하지 않는다.
- 숫자 계수는 기체·단면·벽면 상호작용에 따라 달라질 수 있으므로, 보정에 사용한 데이터와 holdout을 분리해야 한다.

## 2.2 TransportBench (2026): 비평형 기체 수송의 수치 벤치마크

**자료 유형:** 실험이 아닌 고충실도 수치해석 데이터셋. 전이영역 kinetic solver 및 surrogate 모델의 회귀·일반화 평가에 유용하다.

- 논문: Xu Wang, Minghao Li, Qizhen Hong, Yang Liu, Chen-an Zhang, Shuai Zhang, Wenhao Li, Yonghao Zhang, Tianbai Xiao, 2026, *Theoretical and Applied Mechanics Letters*, 100715.
- DOI: https://doi.org/10.1016/j.taml.2026.100715
- GitHub: https://github.com/CFDML/TransportBench
- Hugging Face: https://huggingface.co/datasets/CFDML/TransportBench
- Science Data Bank의 Cavity package: https://www.scidb.cn/en/detail?dataSetId=f007372dbc5541cbb59c10abdf14b5ba
- Dataset DOI: https://doi.org/10.57760/sciencedb.44208

### Cavity package의 범위

- 2-D unit-square lid-driven rarefied gas cavity.
- 99개 사례, \(Kn=0.02\)부터 \(1.0\).
- Deterministic discrete velocity method(DVM)으로 Boltzmann–BGK 방정식을 계산.
- 격자: 50×50.
- 출력: particle distribution function, macroscopic flow variables, stress tensor, heat flux.
- Science Data Bank record가 표시하는 크기: 23.62 GB, 100 files.
- Science Data Bank가 표시하는 라이선스: CC BY-NC-SA 4.0.
- GitHub repository의 LICENSE 표시: GPL-2.0.
- 논문/다른 배포 카드에는 MIT 표시가 있어 데이터·코드·논문 간 라이선스 표기가 일치하지 않는다.
- GitHub README의 전체 데이터 크기와 외부 다운로드 링크 안내, Hugging Face의 dataset 크기 표시는 Science Data Bank의 Cavity package 크기와 일치하지 않는다. 서로 다른 버전/하위 패키지일 수 있으므로 동일 파일 집합으로 간주하지 않는다.
- Science Data Bank 페이지는 0 downloads 및 embargo metadata가 비어 있는 상태로 표시된다. landing page가 있다고 해서 bulk download가 정상 동작한다고 보장되지 않는다.

### 검증할 수 있는 것과 없는 것

가능:

- 비평형 kinetic solver 또는 ML surrogate가 Kn 0.02–1.0에서 cavity flow를 재현하는지.
- macroscopic field, stress, heat flux와 distribution function의 일관성.
- 모델이 하나의 Kn 지점에만 과적합하는지에 대한 다중 조건 테스트.

불가능:

- 원형 배관 conductance.
- 용기 펌프다운 압력-시간 곡선.
- 펌프 속도·배관 저항·outgassing.
- 실제 장치의 압력 센서 불확도 및 실험 오차.
- 엘보·분기·펌프 inlet geometry.

### 권고

TransportBench는 kinetic solver/surrogate의 수치 benchmark로는 가치가 있지만, 실험 데이터로 표시하면 안 된다. 상업 제품에 데이터나 코드를 포함하기 전에 Science Data Bank의 CC BY-NC-SA 4.0, GitHub의 GPL-2.0, 논문/배포 카드의 MIT 표기를 저자에게 확인해야 한다. 라이선스 불일치가 해결되기 전에는 상업용 배포의 재사용 자산으로 승인하지 않는다.

## 2.3 PICLas regression instances

- 공식 저장소: https://github.com/piclas-framework/piclas
- Regression case 목록: https://github.com/piclas-framework/piclas/blob/master/REGGIE.md
- 라이선스: GPL-3.0.
- GitHub repository size metadata: 약 279,241 KB. 이는 GitHub가 보고하는 저장소 크기이지 설치 후 실행 파일 크기가 아니다.
- 획득: git clone 후 공식 build 및 regressioncheck 절차 실행.

유용한 regression case:

1. **3D_PipeFlow_ConstMassflow_TruncAverage**: 3-D pipe flow, constant mass flow 경계조건.
2. **ChannelFlow_AdaptiveBoundary_ConstPressure_TruncAverage**: pressure-driven channel flow, adaptive boundary.
3. DSMC 표면 상호작용·흡착/탈착 관련 regression cases.

공개된 pipe regression 예시는 산소, 300 K, inlet mass flow \(10^{-11}\ \mathrm{kg/s}\), outlet pressure 약 0.02 Pa와 같은 수치 경계조건을 사용한다. ChannelFlow 예시는 산소, 300 K, inlet 5 Pa, outlet 2.5 Pa의 pressure-driven 조건을 포함한다. 각 case의 상세 입력과 regression README를 확인해야 한다.

**검증할 수 있는 것:** PICLas 버전·mesh·boundary condition 변경 후 2-D/3-D kinetic 계산의 재현성, pipe/channel solver 회귀, 벽면 diffuse reflection 등 경계조건의 민감도.

**검증할 수 없는 것:** regression 값 자체는 독립 실험 데이터가 아니다. 실험과의 일치도를 입증하지 않고, solver 내부의 회귀 검증으로만 분류한다.

**알려진 한계:** regression README는 diffuse wall 처리에 따라 pressure 및 mass flow가 달라질 수 있음을 보여준다. 벽면 accommodation 조건을 명시하지 않으면 서로 다른 솔버의 결과를 직접 비교하기 어렵다.

## 2.4 SPARTA (Sandia): DSMC 기준 솔버

- 공식 저장소: https://github.com/sparta/sparta
- 라이선스: GPL-2.0.
- GitHub repository size metadata: 약 80,261 KB.
- 획득: git clone, 공식 문서의 build·example·test 절차.
- 저장소에는 src, examples, bench 및 관련 데이터/입력 파일이 포함된다.

**역할:** 생산 시뮬레이터의 실시간 compact model이 아니라, 전이·희박기체 구간에서 단순 관·오리피스·엘보 형상을 계산하는 오프라인 kinetic reference solver로 사용한다.

**검증 가능:** DSMC particle collision, wall interaction, 2-D/3-D geometry의 수치 민감도, 사용자 정의 관 형상.

**검증 불가:** 저장소의 bench 디렉터리는 주로 실행 성능/계산량 benchmark다. bench가 있다는 사실만으로 물리적 정확도나 특정 펌프다운 곡선의 검증을 뜻하지 않는다. 실제 실험 비교는 별도 데이터와 boundary condition이 필요하다.

**한계:** continuum limit으로 갈수록 DSMC의 particle 수와 계산 비용이 급격히 커진다. 30초 단위 제조 시뮬레이터의 온라인 solver로 직접 호출하는 용도는 적합하지 않다.

## 2.5 dsmcFoam+ (OpenFOAM DSMC)

- 논문: T. White et al., 2018, *Computer Physics Communications*, 224, 22–43.
- DOI: https://doi.org/10.1016/j.cpc.2017.09.030
- 데이터/코드 패키지: https://data.mendeley.com/datasets/7b4xkpx43b/2
- 라이선스: GPL-3.0.
- 원본 archive 크기: not found.
- v2 package는 초기 archive extraction 문제를 수정한 버전으로 안내된다. v1을 임의로 재사용하지 말고 v2를 기준으로 한다.

**검증 가능:** DSMC 구현, 희박기체 유동, 논문에서 제시한 해석해/기존 DSMC와의 비교 사례를 재현하는 오프라인 기준 계산.

**검증 불가:** 실제 용기·펌프·압력별 펌프 속도까지 포함한 펌프다운 실험을 직접 검증하는 package는 아니다.

**한계:** 연구용 OpenFOAM DSMC 코드이므로 현대 OpenFOAM 버전과의 호환성, mesh·particle 수, time-step 설정을 확인해야 한다. community port인 https://github.com/A-Divazi/dsmcFoamPlus-v2406 는 upstream 공식 배포가 아니다. 이 port의 README는 빈 cell에서 mean-free-path 계산을 켤 때 floating-point trap이 발생할 수 있는 설정을 경고한다. 따라서 포트된 코드의 버그 수정 사항을 원본 코드의 보증으로 간주하지 않는다.

## 2.6 Molflow+ (CERN): 분자유동 한계 검증

- 공식 source repository: https://gitlab.cern.ch/molflow_synrad/molflow
- 프로젝트 페이지: https://molflow.web.cern.ch/
- 라이선스: GPL-2.0-or-later로 공개된 소스 배포.
- 코드 크기: 2019년 자료는 약 35,000 lines 수준을 설명하지만, 현재 저장소의 정확한 byte size는 not found.

**가능:** test-particle Monte Carlo 기반 free-molecular flow, 분자 궤적, surface hit, transmission probability, molecular conductance 및 분자유동 압력 분포를 확인하는 데 사용한다.

**불가능:** continuum viscous flow 또는 전이유동 전체의 self-consistent 해석, 실제 펌프다운 transient의 전 구간을 단독으로 검증하는 것.

**알려진 정보 결함:** 2017년경의 오래된 Q&A에는 Molflow+가 closed source라는 설명이 남아 있으나, 이후 CERN 공개 배포는 오픈소스 GPL로 전환되었다. 오래된 FAQ와 현재 repository 상태를 혼동하지 않는다.

## 2.7 VacSim / Vacuum System Simulator (LIGO IFOsim)

- 문서: https://ifosim.readthedocs.io/
- 저장소: https://git.ligo.org/IFOsim/vacuumsystemsimulator
- 라이선스: not found.
- 저장소 크기: not found.
- 별도 검증 데이터셋: not found.

문서에서 다루는 것은 긴 진공관의 molecular-flow 기반 pressure/flow와 time-domain transient, leak 및 outgassing source다. 따라서 molecular-flow pumpdown 구조를 참고하는 데는 유용하지만, Kn 전이 구간을 계산하는 일반 compact closure로 볼 수 없다.

코드가 공개적으로 열람된다는 사실과 OSI 승인 라이선스로 재사용할 수 있다는 것은 다르다. 라이선스 파일을 확인하기 전에는 이 코드를 제품에 복사하거나 배포하지 않는다. 또한 문서의 예제·run gallery가 독립적인 실험 데이터로 검증되었는지 provenance는 not found다.

## 2.8 공개 경진대회/leaderboard

- 진공 용기 pump-down 또는 전이유동 conductance를 대상으로 한 공개 경진대회/leaderboard는 not found.
- TransportBench는 공개 수치 benchmark dataset이지 competition이 아니다.
- PICLas/SPARTA의 regression suite는 코드 회귀 시험이지 외부 참가자 경쟁이 아니다.
- ASME VVUQ 자료는 검증 방법론과 challenge/workshop 문제를 제공하지만, 이번 조사에서 진공 pumpdown 전용 challenge problem은 찾지 못했다.

---

# 3. 측정 경계와 입력 계측: 재사용 가능한 증거가 요구하는 최소 조건

## 3.1 공정 경계

공통 물리 엔진의 pump-down 경계는 다음으로 고정하는 것을 권고한다.

1. **Vessel control volume:** CAD에서 계산한 내부 기체 체적. 내부 고체·제품·지그가 차지하는 체적을 제외한다.
2. **Port control volumes:** 각 포트의 neck, flange, gauge tap, reducer, valve cavity 및 dead volume.
3. **Line segments:** 직선관, 엘보, 티, reducer, filter, valve 및 펌프 inlet plenum을 개별 segment로 기록한다.
4. **Pump boundary:** 펌프 inlet plane에서의 실제 \(S_p(p,\mathrm{gas})\) 또는 throughput curve. 펌프 내부의 압축 과정은 펌프 모델의 경계로 남긴다.
5. **Gas-load boundary:** leak, outgassing, desorption, permeation, process gas injection을 \(Q_g(t,p,T)\) 또는 species별 source로 분리한다.
6. **Measurement boundary:** 각 gauge의 위치·측정 원리·범위·교정값·응답시간·sample interval을 명시한다.

용기 압력 하나만 기록하면 line conductance와 pump speed를 분리 식별하기 어렵다. 가능하면 vessel-side pressure와 pump-inlet pressure를 동시에 기록한다. 두 압력 차이가 있어야 \(C\)와 \(S_p\)를 분리할 수 있다.

## 3.2 용기 체적

### CAD 체적

- CAD B-rep/solid의 내부 체적을 계산하고, 내부 고체·지그·제품·배관의 체적을 제외한다.
- 용기 내부에 연결된 포트, 게이지 tap, 밸브 cavity, dead leg를 경계 안에 포함할지 명시한다.
- nominal CAD 체적과 as-built 체적을 별도 필드로 저장한다.

### 독립 검증: 알려진 기준 체적과 gas expansion

알려진 기준 체적 \(V_r\)에 압력 \(p_r\)의 기체가 있고, 미지 체적 \(V_x\)가 초기 진공에 가까우며 두 체적이 연결된 뒤 온도가 같고 최종 압력이 \(p_f\)라면 이상기체 근사에서

\[
V_x=V_r\left(\frac{p_r}{p_f}-1\right)
\]

이다. 초기 미지 체적 압력이 0이 아니거나 온도가 다르면

\[
\frac{p_rV_r}{T_r}+\frac{p_xV_x}{T_x}
=\frac{p_f(V_r+V_x)}{T_f}
\]

를 풀어 \(V_x\)를 구한다. 이 방법은 pressure gauge 오차, 온도차, leak/outgassing을 포함한 불확도 전파가 필요하다. Kunze의 두 reservoir 측정처럼 알려진 기준 체적과 pressure equalization을 사용한 공개 실험을 참고한다.

### 저장할 필드

- CAD internal volume [m³]
- gas-expansion measured volume [m³]
- uncertainty \(u(V)\) [m³]
- 포함된 port/dead-volume 목록
- CAD revision/hash, as-built revision
- 온도·압력·기준 체적 교정 ID

## 3.3 배관 치수와 형상

- nominal pipe size가 아니라 **실제 내경** \(D\), 길이 \(L\), 두께, 재질, roughness, 타원도, 조인트 단차를 저장한다.
- 엘보는 각도, centerline radius, 단면, 접속 직선 길이, 연속 엘보 간격을 저장한다.
- 티는 branch angle, branch diameter, run diameter, junction 형상을 저장한다.
- valve는 type, opening fraction, effective area, flow coefficient 또는 측정 conductance map을 저장한다.
- 비원형 단면의 continuum 기준 길이는 hydraulic diameter \(D_h=4A/P_w\)를 쓸 수 있으나, 희박기체의 Knudsen 수는 최소 간극/높이와 단면 형상에 민감하다. 직사각형 채널에서 hydraulic diameter 하나만으로 Kn을 정의하지 말고 모델이 사용하는 characteristic dimension을 명시한다.
- Kunze의 직사각형 채널 데이터와 Fujimoto의 짧은 관 실험은 단면과 길이비를 실제 치수로 보존한다. Holloway의 등가 길이는 특정 6 in 배관의 점성유동 결과이므로 다른 관경·전이유동에 그대로 이식하지 않는다.

## 3.4 기체 온도와 물성

- vessel wall 온도만으로 gas temperature를 대체하지 않는다. vessel, line 중간, pump inlet 부근에서 \(T(t)\)를 측정한다.
- Pt100/RTD 또는 thermocouple의 위치·응답시간·교정 불확도를 기록한다.
- \(\mu(T)\), \(M\), \(R_s\), specific heat 등 물성은 기체별로 저장한다.
- 온도가 충분히 일정할 때만 isothermal pumpdown 식을 쓴다. Kunze 실험의 약 ±3.1 K 안정도는 그 실험의 조건이지 모든 장치에 적용되는 universal threshold는 아니다.
- 혼합기체이면 총압력만으로 하나의 \(M,\mu,S_p\)를 쓰지 말고 species별 partial pressure와 pump speed를 관리한다.

## 3.5 펌프 속도와 압력계

- pump nameplate speed를 실제 \(S_p(p)\)로 간주하지 않는다.
- ISO 21360-1의 pump performance 측정 절차를 따라 throughput과 pump inlet pressure를 이용해 압력별 속도 곡선을 얻는다.
- positive displacement pump, turbomolecular pump, cryopump는 해당 part의 시험 조건을 사용한다.
- pressure gauge는 종류별로 gas dependence, range, zero drift, response time, calibration uncertainty를 저장한다.
- capacitance diaphragm gauge(CDG)는 ISO 20146의 측정 특성을 참고하고, reference gauge와의 비교 교정 불확도는 ISO 27893을 참고한다.
- 서로 다른 게이지 range를 이어 붙일 때는 중첩 구간에서 cross-calibration을 한다. 게이지의 하한 아래 기록된 0을 실제 0 Pa로 해석하지 않는다.
- 펌프다운법으로 \(S\)를 추정하면 line conductance, gas cooling, leak, desorption/outgassing, gauge response가 결과에 섞인다. ISO 21360-1의 pump-down method 한계를 기록하고, 가능하면 throughput method로 pump 자체의 \(S_p(p)\)를 별도 측정한다.

---

# 4. 권고 compact model: 연속 전이 conductance + 측정된 펌프 곡선

## 4.1 Knudsen 수

기체 평균 자유 행로를 점도 기반 식으로 근사하면

\[
\lambda=\frac{\mu(T)}{p}
\sqrt{\frac{\pi R_uT}{2M}}
\]

이다.

- \(\lambda\): mean free path [m]
- \(\mu\): dynamic viscosity [Pa·s]
- \(p\): 대표 압력 [Pa]
- \(R_u\): universal gas constant [J/(mol·K)]
- \(T\): gas temperature [K]
- \(M\): molar mass [kg/mol]

원형 관에서는 \(Kn=\lambda/D\), 직사각형 채널에서는 모델 정의에 따라 최소 높이/간극 \(h\) 또는 다른 characteristic length를 사용한다. 단면 형상과 characteristic length를 모델 metadata에 함께 기록한다.

공통적으로 쓰이는 engineering bins는 대략 continuum \(Kn<10^{-2}\), slip \(10^{-2}\)–\(10^{-1}\), transition \(10^{-1}\)–\(10\), molecular \(Kn>10\)이지만, 이는 경계가 물리적으로 불연속이라는 뜻은 아니다. 자료마다 구분 경계가 달라질 수 있으므로 production model에서 이 값에 맞춰 conductance를 hard switch하지 않는다.

## 4.2 극한 영역의 기준식

### 원형 관의 등온 압축성 층류 Poiseuille

\[
\dot m_{\mathrm{HP}}=
\frac{\pi D^4M}{256\mu R_uTL}
\left(p_1^2-p_2^2\right)
\]

- \(\dot m\): 질량유량 [kg/s]
- \(D,L\): 관 내경·길이 [m]
- \(p_1,p_2\): 관 양단 압력 [Pa]
- \(\mu\): 점도 [Pa·s]

이 식은 원형 직선관의 fully developed laminar, isothermal, continuum 가정이다. 난류, 짧은 관 entrance loss, 엘보, 급격한 단면 변화에 그대로 적용하지 않는다.

### 긴 원형 관의 분자유동 conductance

긴 관 \(L/D\gg1\)의 분자유동 한계에서는

\[
C_{\mathrm{FM}}=
\frac{\pi D^3}{12L}\bar c,\qquad
\bar c=\sqrt{\frac{8R_uT}{\pi M}}
\]

를 기준식으로 쓸 수 있다. \(C_{\mathrm{FM}}\)은 \(\mathrm{m^3/s}\), \(\bar c\)는 \(\mathrm{m/s}\)다. 짧은 관·오리피스는 transmission probability와 entrance effect를 포함해야 하므로 긴 관 식만 쓰면 안 된다. Fujimoto의 짧은 관 데이터가 이 구분의 실험 근거다.

## 4.3 전이영역 compact closure: Kunze 계열 ACM/SED 구현

Kunze et al.의 공개 논문과 Zenodo package는 점성/슬립, self-diffusion, free-molecular 항을 결합한다. 이 보고서의 권고는 해당 구현을 직선·일정 단면 segment의 compact closure로 사용하고, pumpdown network는 별도 질량보존식으로 구성하는 것이다.

원형 관의 점성 기준 유량을

\[
\dot m_{\mathrm{HP}}=
\frac{\pi D^4}{128\mu LR_sT}p_m\Delta p
\]

로 쓰면 \(p_m=(p_1+p_2)/2\), \(\Delta p=p_1-p_2\), \(R_s=R_u/M\)다.

슬립 보정 항은

\[
\dot m_{\mathrm{slip}}=
\dot m_{\mathrm{HP}}
\left[
1+8\frac{2-\sigma}{\sigma}
\frac{\lambda_{\mathrm{eff}}}{D}
\right]
\]

\[
\lambda_{\mathrm{eff}}=
\left(\frac{1}{\lambda}+\frac{1}{D}\right)^{-1}
\]

형태로 구현한다. \(\sigma\)는 tangential momentum accommodation coefficient(TMAC)이며 dimensionless다.

self-diffusion 항은

\[
\dot m_{\mathrm{SD}}=
\frac{M}{R_uT}
\frac{\Delta p}{L}
\frac{\lambda\bar c A}{3}
\]

이고, free-molecular 항은

\[
\dot m_{\mathrm{FM}}=
\frac{\alpha}{2\sqrt{2\pi}}
\sqrt{\frac{M}{R_uT}}
\frac{\Delta p}{L}\Lambda
\]

다. 여기서 \(\alpha=(2-\sigma)/\sigma\), \(A\)는 단면적 [m²], \(\Lambda\)는 단면 형상에 따른 Smoluchowski geometric integral [m³]이다. 원형 단면의 구현 예는 \(\Lambda=2\pi D^3/3\)이다.

두 확산 한계의 결합은

\[
\dot m_{\mathrm{D,eff}}=
\left(
\frac{1}{\dot m_{\mathrm{SD}}}
+\frac{1}{\dot m_{\mathrm{FM}}}
\right)^{-1}
\]

이고 전체 closure는

\[
\dot m_{\mathrm{ACM}}=
\dot m_{\mathrm{slip}}+\dot m_{\mathrm{D,eff}}
\]

이다. 관 conductance는 \(C=Q/\Delta p\), \(Q=\dot mR_sT\)로 변환한다.

이 구성은 \(Kn\) 경계에서 불연속적으로 viscous 식과 molecular 식을 바꾸는 것보다 연속적인 전이를 제공한다. 다만 이는 관 segment closure이며, 펌프다운 전체 모델이 아니다.

## 4.4 published coefficient ranges와 조건

| 계수/물성 | 공개 자료에서 확인되는 값 | 단위 | 조건·주의 |
|---|---:|---|---|
| TMAC \(\sigma\) | Kunze 계열 문헌에서 0.8–1.0 범위가 사용되며, 원형 채널 구현은 1.0, 직사각형 slip 항 구현은 0.9 사용 | dimensionless | 0.9는 직사각형 slip 표현의 model correction 성격이 있다. 실제 벽면 물성으로 보편화하지 않는다. |
| \(\alpha=(2-\sigma)/\sigma\) | \(\sigma=1.0\)이면 1.0, \(\sigma=0.9\)이면 약 1.222, \(\sigma=0.8\)이면 1.5 | dimensionless | 위 TMAC 값에서 계산한 값. |
| rectangular aspect ratio \(h/w\) | 코드 표에서 \(2\times10^{-6}\)부터 1까지 | dimensionless | 표의 끝점 밖으로 extrapolate하지 않는다. |
| rectangular \(C_{P1}\) | 코드 표에서 -1.3333부터 -0.5623 | dimensionless | Jang & Wereley 계열의 slip-flow correction table. |
| rectangular \(C_{Pr}\) | 코드 표에서 6.0부터 8.0 | dimensionless | aspect ratio별 interpolation. 실험 검증이 모든 aspect ratio에 균일하다는 뜻은 아니다. |
| gas-specific effective diameter \(d_{\mathrm{tr}}\) | 기체별 fitting parameter로 사용. accessible text에서 안전하게 추출한 보편 수치 범위는 not found | m | kinetic collision diameter와 동일시하지 않는다. fitting set과 holdout을 분리한다. |
| Fujimoto Eq. (22) \(A,B,C\) | \(A=0.907,\ B=10.4,\ C=16.1\) | 원문에서 별도 단위 표기 not found | 짧은 관/저압비 empirical correlation. 원문 식 이미지 확인 전 계수만 코드에 복사하지 않는다. |
| Holloway 6 in line equivalent length | 90° elbow 4.88 m, 45° elbow 2.44 m, valve 1.07 m | m | 15.2 cm HDPE 배관의 해당 점성유동 실험 조건에 종속. 전이유동에 전용 금지. |

### 모델의 유효 범위

- 직선, 일정 단면, 충분히 긴 관의 quasi-steady flow.
- 단일 기체 또는 species별로 나눈 기체.
- 온도와 점도가 알려져 있거나 각 time step에서 업데이트되는 경우.
- low-Mach, non-shock, 관성/난류가 지배하지 않는 범위.
- TMAC 및 gas-specific effective diameter를 독립 데이터로 정하고, holdout에 다시 맞추지 않는 경우.

### 모델 밖으로 남겨야 할 것

- 짧은 관, 오리피스, valve opening, 급격한 reducer: Fujimoto 같은 별도 상관식 또는 측정 lookup.
- 임의 3-D elbows, 가까운 엘보의 상호작용, 티/분기: 별도 CFD/DSMC 계산 또는 실험.
- 큰 압력비에서의 compressible inertia/choking: Kn 전이와 구분되는 별도 현상.
- 가변 물성, 온도 구배, thermal transpiration.
- 벽면 outgassing, adsorption/desorption, permeation, condensation.
- 다성분 기체의 species별 pump speed와 분자량·점도 차이.

## 4.5 펌프 속도와 배관 conductance의 직렬 결합

펌프 입구에서 측정한 실제 펌프 속도를 \(S_p(p,\mathrm{gas})\), line conductance를 \(C(p,T,\mathrm{gas},geometry)\)라 하면, 같은 throughput이 직렬로 흐르는 단순한 경우

\[
\frac{1}{S_{\mathrm{eff}}(p)}
=
\frac{1}{S_p(p)}
+
\frac{1}{C(p)}
\]

따라서

\[
S_{\mathrm{eff}}(p)=
\frac{S_p(p)C(p)}{S_p(p)+C(p)}
\]

다. 단위는 모두 \(\mathrm{m^3/s}\)다.

이 식은 line resistance가 pump speed를 제한한다는 것을 명시한다. \(S_p\)를 nameplate constant로 두지 말고 ISO 시험 방법으로 얻은 pressure-dependent curve를 사용한다. 비선형 network에서 여러 segment를 단순한 scalar conductance로 더하지 말고 각 node의 질량보존을 풀어야 한다.

## 4.6 용기 압력의 연속시간·이산시간 방정식

용기 체적 \(V\), 온도 \(T\)가 일정하고 gas throughput source \(Q_g(t,p)\)가 존재할 때

\[
V\frac{dp}{dt}
=
-pS_{\mathrm{eff}}(p)+Q_g(t,p)
\]

다.

- \(V\): 용기 유효 체적 [m³]
- \(p\): 용기 압력 [Pa]
- \(S_{\mathrm{eff}}\): 유효 배기 속도 [m³/s]
- \(Q_g\): leak/outgassing/process gas throughput [Pa·m³/s]

\(S_{\mathrm{eff}}\)와 \(Q_g\)가 한 time step 동안 상수이면

\[
p_\infty=\frac{Q_g}{S_{\mathrm{eff}}}
\]

\[
p_{n+1}
=
p_\infty+
(p_n-p_\infty)
\exp\left(-\frac{S_{\mathrm{eff}}\Delta t}{V}\right)
\]

를 사용한다. 이는 explicit Euler보다 양의 압력과 단조 감쇠를 보존하기 쉽다.

\(S_{\mathrm{eff}}(p)\)가 압력에 따라 크게 변하면 midpoint implicit update를 쓴다.

\[
\frac{V}{\Delta t}(p_{n+1}-p_n)
=
-p_{\mathrm{mid}}S_{\mathrm{eff}}(p_{\mathrm{mid}})
+Q_{g,\mathrm{mid}}
\]

\[
p_{\mathrm{mid}}=\frac{p_n+p_{n+1}}{2}
\]

를 매 step의 scalar nonlinear solve로 푼다. pressure ratio가 크게 변하거나 Kn 영역을 여러 구간 통과하면 내부 substep을 사용한다. substep 기준은 계산 정확도·시간 예산에 맞춰 사전 정의하며, universal threshold는 not found다.

온도 변화가 있으면 이상기체 질량보존식으로 돌아가

\[
n=\frac{pV}{R_uT}
\]

를 적분한다. 일정 온도 식을 온도 변화가 큰 장치에 그대로 쓰지 않는다.

## 4.7 Network 구현 권고

각 node \(i\)에 대해

\[
\frac{d}{dt}
\left(\frac{p_iV_i}{R_sT_i}\right)
=
\sum_j\dot n_{ji}
-\dot n_{p,i}
+\dot n_{g,i}
\]

를 풀고, 각 edge \(j\)는 양단 압력·온도·기체·단면·길이에 따라 \(\dot m_j\)를 반환하게 한다.

- 직선관: ACM/SED.
- 짧은 관/오리피스: short-tube empirical correlation.
- molecular limit: Molflow+ 결과 또는 molecular analytic limit과 cross-check.
- 복잡한 엘보/분기: SPARTA/PICLas offline response table.
- 펌프: 측정 \(S_p(p,\mathrm{gas})\)와 pump state machine.
- gas load: leak/outgassing/adsorption을 별도 source로 관리.

펌프 단계 변경(roughing→booster→turbo)은 제어 상태 전환이고, Knudsen regime transition은 유동 물리 상태다. 두 상태 변수를 분리한다.

---

# 5. Held-out validation 설계

## 5.1 전이 conductance submodel: Kunze 2024 원자료의 단일 조건 holdout

기존 P101 일반 조사에서 이미 정리한 Kunze 2024 rawdata.zip을 사용한다. 원 논문 저자가 모델을 평가한 데이터라는 사실과, 우리 엔진 구현의 보정에 사용하지 않는다는 사실을 구분한다. 우리 엔진의 fitting set에는 포함하지 않고, 별도 run/condition 전체를 봉인한다.

### 입력 이력

- 단일-channel IUSTI 실험 중 헬륨 조건 하나를 고른다.
- gas identity/purity, \(T_1(t),T_2(t)\), \(V_1,V_2\), channel width/height/length, pressure sensor calibration, initial pressure를 입력으로 고정한다.
- raw file의 시간·온도·입출력 전압 이력을 사용해 \(p_1(t),p_2(t)\)를 재구성한다.
- pressure conversion, zero offset, leak correction을 결과를 보기 전에 고정한다.
- geometry와 volume uncertainty를 함께 전달한다.
- ACM/SED의 gas-specific parameter는 Kunze 2022의 독립 문헌 fitting 자료에서 고정하고, holdout 데이터에 다시 fitting하지 않는다.

### 예측 관측량

1. upstream reservoir pressure \(p_1(t)\) [Pa]
2. downstream reservoir pressure \(p_2(t)\) [Pa]
3. channel mass flow \(\dot m(t)\) [kg/s]
4. 전체 시간 적분 질량수지 residual [kg]

### 오차 단위

압력 범위가 넓으므로 절대 Pa 오차만으로 평가하지 않는다.

\[
e_i=\log_{10}\left(\frac{p_{\mathrm{sim},i}}{p_{\mathrm{obs},i}}\right)
\]

- \(e_i\): decade 단위 log-pressure residual.
- \(\mathrm{RMSE}_{\log p}=\sqrt{N^{-1}\sum_i e_i^2}\): decades.
- 압력 절대 오차: Pa.
- 질량유량 오차: kg/s 또는 relative percent.
- 질량수지 누적 오차: kg.

### 사전 acceptance rule

- 각 point의 실험 불확도, geometry/volume uncertainty, gas property uncertainty, numerical uncertainty를 GUM/Monte Carlo로 전파한다.
- ASME V&V 20의 validation error/uncertainty 개념을 따라

\[
E_i=S_i-D_i
\]

\[
U_{\mathrm{val},i}
=
\sqrt{
U_{\mathrm{num},i}^2+
U_{\mathrm{input},i}^2+
U_{\mathrm{exp},i}^2
}
\]

로 비교한다. 상관된 불확도 항이 있으면 covariance를 포함한다.
- 사전에 고정할 통계 기준의 예: 측정·계산 불확도만으로 정한 95% validation envelope 안에 전체 holdout point의 최소 95%가 들어오고, residual이 \(Kn\) 또는 pressure ratio에 따라 한쪽으로 체계적으로 증가하지 않을 것.
- 이 기준은 통계적 일치 기준이지, 모든 제조 용도에 충분한 engineering accuracy를 보장하지 않는다.
- engineering tolerance \(\tau_{\mathrm{eng}}\)는 의도된 사용(예: pump sizing, cycle time prediction, setpoint search)에 따라 결과를 보기 전에 정해야 한다. 현재 프로젝트에서 pumpdown에 승인된 prior tolerance는 not found다. 이를 임의로 5%, 10% 등으로 정하지 않는다.
- 원 논문이 데이터 일부에 대해 총 상대 불확도 20% 이하 조건을 사용했다면 이는 데이터 적격성 기준으로만 취급하고, 모델 허용 오차 20%로 자동 전환하지 않는다.

### 검증 범위

이 시험은 관 conductance closure를 검증한다. 실제 펌프가 연결된 vessel pumpdown과 \(S_p(p)\)를 검증하지 않는다. 이 구분을 test report에 명시한다.

## 5.2 통합 pumpdown 적분기: Holloway 2017의 no-bird run

전이 conductance holdout과 별개로, 전체 vessel/line/pump integration은 Holloway의 no-bird 챔버 사례를 사용한다.

### 입력

- 초기 pressure 약 758 Torr.
- 챔버 체적 약 20,000 L.
- pipe ID 15.2 cm.
- 해당 시스템의 equivalent line length 약 38.2 m.
- Quincy QSVI-50 공칭 20,700 L/min.
- 공기 및 측정된 ambient temperature/humidity 조건.
- 밸브 개방·부분 폐쇄 이력은 논문 Figure 2/3 및 Table 1에 맞춰 고정한다.

### 출력

- pressure \(p(t)\) [Torr].
- 지정 압력 도달 시간 \(t(p^*)\) [s].
- pressure residual [Torr].
- threshold-time residual [s].

### 사전 tolerance

논문이 보고한 pressure uncertainty 약 0.2%, time uncertainty 최대 약 4%를 실험 불확도 입력으로 사용한다. 모델의 engineering tolerance는 별도 요구사항이 없으면 not found로 남긴다. 이 시험은 점성유동 영역의 통합 검증이며, 전이유동의 성공 증거로 보고하지 않는다.

## 5.3 공개 증거로 아직 검증할 수 없는 항목

- 실제 pump \(S_p(p,\mathrm{gas})\) curve가 공개되고, line geometry가 알려져 있으며, pressure/time raw data가 함께 있는 full transition pumpdown: not found.
- 임의 3-D elbow network의 독립 실험 pressure profile: not found.
- 근접 엘보 간섭을 분리해 측정한 공개 계수: not found.
- 온도 변화와 gas property variation이 동시에 기록된 전이유동 펌프다운 원자료: not found.
- 동일 장치에서 vessel pressure, pump inlet pressure, gas temperature, gas composition, pump speed, line conductance를 모두 계측한 공개 benchmark: not found.

---

# 6. 공통 물리 엔진에 적용할 실행 계획

## 6.1 즉시 적용

1. 기존 vessel/pump 연결 구조에 pressure-dependent line conductance interface를 추가한다.
2. 직선 원형관은 Kunze 2022 SED/ACM 구현을 기준으로 시작한다.
3. short tube/orifice는 별도 model adapter로 분리한다.
4. \(S_p(p,\mathrm{gas})\)는 공칭 속도가 아니라 ISO 방식으로 측정한 table/curve로 입력한다.
5. \(S_{\mathrm{eff}}(p)\)의 직렬 결합을 명시적으로 구현한다.
6. \(Q_g(t,p)\)를 leak, outgassing, process gas injection으로 분리한다.
7. pressure gauge의 range, response time, calibration, uncertainty를 measurement asset으로 저장한다.

## 6.2 3-D 확장

- PICLas의 3D pipe regression과 SPARTA를 오프라인 기준 계산기로 사용한다.
- 엘보·티·근접 엘보의 형상별 conductance를 pressure ratio와 Kn의 함수로 표본화한다.
- compact model에는 고차원 CFD/DSMC를 직접 호출하지 말고, geometry-conditioned response surface 또는 segment-level lookup으로 축약한다.
- Molflow+는 molecular limit에서 transmission probability를 확인하는 보조 검증기로 둔다.
- 모든 lookup은 geometry hash, mesh version, solver version, wall accommodation, gas species, temperature range, pressure range를 함께 저장한다.

## 6.3 독립 실험이 필요한 최소 장치

공개 데이터의 공백을 메우려면 다음을 동시에 기록하는 작은 실험 장치를 만드는 것이 가장 빠르다.

- 교정된 기준 체적과 시험 vessel.
- 교체 가능한 원형 straight tube, short tube/orifice, 90° elbow, 두 개 근접 엘보.
- vessel-side와 pump-inlet pressure gauge의 중첩 범위.
- gas species/purity 및 gas temperature.
- 측정된 pump \(S_p(p)\) curve.
- leak/outgassing blank run.
- raw timestamp, pressure, temperature, valve state, pump state.
- CAD와 as-built 치수, 체적 교정, 센서 calibration certificate.
- raw data, analysis script, uncertainty propagation script, code commit, environment lock, license를 하나의 release package로 묶는다.

## 6.4 승인 기준

현재 공통 엔진은 진공 pump-down의 기본 실행은 확인했지만, 독립 실험 정확도는 아직 승인되지 않았다는 프로젝트 상태를 유지해야 한다. ACM/SED 코드를 연결했다는 이유만으로 maturity 점수를 올리지 않는다. 적어도 다음 세 조건을 충족한 뒤 regime identification을 완료로 판정한다.

- Fujimoto/Kunze 계열의 관 conductance holdout에서 전이 구간 residual이 사전 정의된 불확도 envelope에 든다.
- Holloway/NASA 계열의 통합 pumpdown curve에서 점성 구간의 pressure/time error가 사전 정의된 허용치에 든다.
- 실제 장치에서 \(S_p(p)\), \(C(p)\), \(Q_g\)를 분리 계측하고, 이전에 사용하지 않은 holdout run으로 검증한다.

---

# 7. 참고 표준과 검증 기준

## 7.1 진공 펌프 성능 측정

- **ISO 21360-1:2020**, *Vacuum technology — Standard methods for measuring the performance of vacuum pumps — Part 1: General description*. 펌프 성능 측정의 공통 방법과 pump-down method의 적용 한계를 확인한다. 공식 페이지: https://www.iso.org/es/contents/data/standard/07/99/79940.html?browse=ics
- **ISO 21360 series catalogue:** https://www.iso.org/committee/51654/x/catalogue/ . Part 2 positive-displacement, Part 4 turbomolecular, Part 6 cryogenic pump의 해당 edition과 status를 확인한다.
- ISO 21360-1은 pump-down method가 line resistance, gas cooling, leak, desorption/outgassing 및 gauge response에 영향을 받을 수 있음을 설명한다. 따라서 pump 자체의 \(S_p(p)\)와 설치 상태의 \(S_{\mathrm{eff}}(p)\)를 구분한다.

## 7.2 압력계 교정

- **ISO 20146:2019**, capacitance diaphragm vacuum gauge의 measurement characteristics. 공식 페이지: https://committee.iso.org/standard/67152.html?browse=ics
- **ISO 27893:2026**, reference gauge와의 direct comparison 교정에서 uncertainty 평가. 공식 페이지: https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/58/85889.html?browse=tc

## 7.3 불확도와 CFD/물리 모델 검증

- **JCGM 100:2008**, *Guide to the Expression of Uncertainty in Measurement (GUM)*: https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
- **JCGM 101:2008**, Monte Carlo method for propagation of distributions: https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf
- **ASME V&V 20-2009 (R2021)**, *Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer*: https://asme.stdlink.com/standards/asme-vv-20-2009-r2021-pdf
- **ASME VVUQ 20.1-2024**, *Multivariate Metric for Validation*: https://www.asme.org/codes-standards/find-codes-standards/vvuq-20-1-multivariate-metric-for-validation
- 이 표준들은 비교 오차와 불확도를 정량화하는 방법을 제공하지만, 모든 pumpdown 모델에 적용되는 보편적인 engineering pass/fail tolerance를 지정하지 않는다. 허용치는 intended use에 따라 사전에 결정해야 한다.

---

# 8. 참고문헌·원자료·코드 URL

1. Fujimoto, K. & Usami, M. (1984), *Journal of Fluids Engineering*, 106(4), 367–373. 공개 PDF 사본: https://www.electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Fluids%20Engineering/J.Fluids.Engineering.1984.Vol.106.N4.pdf
2. Holloway, P. H. & Pritchard, D. G. (2017), *Poultry Science*, 96(8), 2528–2539. DOI: https://doi.org/10.3382/ps/pex066 ; PDF: https://www.lapsinfo.com/sites/default/files/23_poultry_science_-_holloway_pritchard_-_2017.pdf
3. Keller, C. W., Cunnington, G. R. & Glassford, A. P. (1974), NASA CR-134477. https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf
4. Butts, M., Cihlar, S., Swanger, A. M., Fesmire, J. E. & Jacobson, J. (2024), *IOP Conference Series: Materials Science and Engineering*, 1301, 012066. https://doi.org/10.1088/1757-899X/1301/1/012066
5. Kunze et al. (2022), “Molecular diameters of rarefied gases”, *Scientific Reports*, 12, 2057. https://doi.org/10.1038/s41598-022-05871-y
6. Kunze et al. (2022) model/code/data package, Zenodo 5902778. https://zenodo.org/records/5902778
7. Jang & Wereley (2006), rectangular microchannel slip-flow model reference, *Journal of Micromechanics and Microengineering*, 16(3), 493–504. https://doi.org/10.1088/0960-1317/16/3/004
8. Kunze et al. (2024), rectangular microchannel rarefied-flow dataset paper. https://doi.org/10.1038/s41598-024-59027-1
9. Kunze et al. (2024) raw data record. https://zenodo.org/records/10010163
10. Grigorov et al. (2025), *Journal of Fluid Mechanics*, 1025, A13. https://doi.org/10.1017/jfm.2025.10949
11. Grigorov et al. supplementary ZIP (7 MB). https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS002211202510949X/resource/name/S002211202510949Xsup001.zip
12. SPARTA official DSMC code. https://github.com/sparta/sparta
13. PICLas official repository. https://github.com/piclas-framework/piclas
14. PICLas regression case list. https://github.com/piclas-framework/piclas/blob/master/REGGIE.md
15. dsmcFoam+ paper, White et al. (2018), *Computer Physics Communications*, 224, 22–43. https://doi.org/10.1016/j.cpc.2017.09.030
16. dsmcFoam+ v2 code/data archive. https://data.mendeley.com/datasets/7b4xkpx43b/2
17. dsmcFoam+ v2406 community port (not upstream). https://github.com/A-Divazi/dsmcFoamPlus-v2406
18. Molflow+ official CERN source. https://gitlab.cern.ch/molflow_synrad/molflow
19. Molflow+ project page. https://molflow.web.cern.ch/
20. VacSim documentation. https://ifosim.readthedocs.io/
21. VacSim source repository. https://git.ligo.org/IFOsim/vacuumsystemsimulator
22. TransportBench paper, Wang et al. (2026), *Theoretical and Applied Mechanics Letters*, 100715. https://doi.org/10.1016/j.taml.2026.100715
23. TransportBench GitHub repository. https://github.com/CFDML/TransportBench
24. TransportBench Hugging Face dataset. https://huggingface.co/datasets/CFDML/TransportBench
25. TransportBench Cavity Science Data Bank package. https://www.scidb.cn/en/detail?dataSetId=f007372dbc5541cbb59c10abdf14b5ba
26. TransportBench Cavity dataset DOI. https://doi.org/10.57760/sciencedb.44208
27. ISO 21360-1:2020 official record. https://www.iso.org/es/contents/data/standard/07/99/79940.html?browse=ics
28. ISO 21360 series catalogue. https://www.iso.org/committee/51654/x/catalogue/
29. ISO 20146:2019 official record. https://committee.iso.org/standard/67152.html?browse=ics
30. ISO 27893:2026 official record. https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/58/85889.html?browse=tc
31. JCGM 100:2008 GUM. https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
32. JCGM 101:2008 Monte Carlo propagation. https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf
33. ASME V&V 20-2009 (R2021). https://asme.stdlink.com/standards/asme-vv-20-2009-r2021-pdf
34. ASME VVUQ 20.1-2024. https://www.asme.org/codes-standards/find-codes-standards/vvuq-20-1-multivariate-metric-for-validation
35. Existing P101 general survey, used to avoid repeating the general model survey. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P101/webgpt.md

---

# 9. 이 관점이 우리 사례를 바꾸는 것

| 우리 사례에 대한 변경 | 근거 출처 |
|---|---|
| hard Kn threshold switch 대신 Kunze ACM/SED 계열의 연속 conductance를 직선관 segment에 적용 | Kunze 2022 논문·Zenodo 코드: https://doi.org/10.1038/s41598-022-05871-y ; https://zenodo.org/records/5902778 |
| 짧은 관·오리피스는 긴 관 모델과 분리하고 별도 상관식/lookup으로 처리 | Fujimoto & Usami 1984, Table 1–2 및 Figures 2–13: https://www.electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Fluids%20Engineering/J.Fluids.Engineering.1984.Vol.106.N4.pdf |
| pump speed는 공칭값이 아니라 압력·기체별 실측 \(S_p(p)\)로 저장하고 line conductance와 직렬 결합 | ISO 21360-1:2020: https://www.iso.org/es/contents/data/standard/07/99/79940.html?browse=ics |
| 점성유동 통합 펌프다운 적분기는 Holloway 표/곡선으로 별도 검증하되 전이유동 성공으로 간주하지 않음 | Holloway & Pritchard 2017: https://doi.org/10.3382/ps/pex066 |
| 다기체 초기 배기 및 게이지 range 전환의 부분 검증에 NASA CR-134477 사용 | NASA CR-134477 Figure 5-12, Appendix B: https://ntrs.nasa.gov/api/citations/19740014451/downloads/19740014451.pdf |
| 대형 체적·다단 펌프·수분 outgassing을 유동 regime과 분리된 별도 pump-state/gas-load 검증으로 관리 | Butts et al. 2024: https://doi.org/10.1088/1757-899X/1301/1/012066 |
| 3-D pipe/채널의 kinetic regression은 PICLas, 오프라인 DSMC 계산은 SPARTA로 수행 | https://github.com/piclas-framework/piclas ; https://github.com/sparta/sparta |
| molecular limit의 압력 분포/전달확률만 Molflow+로 cross-check | https://gitlab.cern.ch/molflow_synrad/molflow |
| 공개 자료만으로 full transition pumpdown 검증이 완료되었다고 주장하지 않음. 실제 펌프·배관·온도·기체·게이지를 함께 계측한 자체 holdout 실험이 필요 | 공개 실험 자료의 누락 항목: Fujimoto 1984, Holloway 2017, NASA CR-134477, Butts et al. 2024의 각 원자료 설명 참조 |
| acceptance tolerance는 결과를 보기 전에 GUM/ASME VVUQ 기준으로 불확도와 intended-use 요구를 바탕으로 고정 | https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf ; https://www.asme.org/codes-standards/find-codes-standards/vvuq-20-1-multivariate-metric-for-validation |
