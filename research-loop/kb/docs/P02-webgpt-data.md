---
id: P02-webgpt-data
question_id: P02
domain: common-engine
source: webgpt-data
title: 배관망 — 가까이 붙은 엘보의 상호작용 · 임의 3차원 배관 · 변하는 유체 물성
origin: 공통 엔진 남은 작업 — 미지의 3차원 배관망 · 근접 엘보 상호작용 · 가변 유체 물성
---
# P02 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 임의 3차원 배관망을 위한 1차원 공통 물리 엔진: 재사용 가능한 공개 근거와 검증 자산

조사 기준일: 2026-11-29. 관점: 공개 데이터·벤치마크·오픈소스·재현 패키지·비교 경진대회. 일반 이론의 재조사가 아니라, 무엇을 내려받아 어떤 검증 시험에 사용할 수 있는가에 초점을 둔다.

## 0. 결론과 조사 범위

기존 일반 조사 P02/webgpt.md를 GitHub master에서 읽었다. 그 보고서에는 Rahmeyer, CIBSE, ASHRAE, Idelchik, Miller, Rennels & Hudson, Crane, TRANSFORM, Hardy Cross, EPANET, Modelica stream, ASHRAE 습공기 및 ROM 문헌이 이미 있다. 기존 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P02/webgpt.md

이번에 추가로 찾은 우선순위는 다음과 같다.

1. **실물 손실계수**: Coffield 등의 1997년 U/Z/직교 연속 엘보 실험(105개 조건의 계수비 표), NIST TN 2342(2025)의 단일 엘보·커플링 측정 및 불확도 표. 기존 단순 합산이 과대 또는 과소가 되는 구간을 분리할 수 있다.
2. **실물 분기/경계 데이터**: Oka 등의 합류 티 실험 논문, EPA의 관로 수압–유량 스프레드시트. 저 Re 티 NN 도구는 후보이지만 원본 파일 접근·라이선스 미확인이다.
3. **계산 검증**: fluids, OWA-EPANET/WNTR, Exeter BWN-II/EXNET, pandapipes, Modelica Buildings의 방향 전환·병렬/직렬 시험. 이는 엔진의 해법 검증에 유용하지만 실측 정확도 승격 근거와 구별해야 한다.
4. **물성 교차검증**: CoolProp HAPropsSI, Modelica.Media.Air.MoistAir. 후자의 점도 함수는 습도 의존성을 생략하므로, 매 호출마다 온습도를 넘긴다는 사실만으로 습도 의존 물성이 해결되는 것은 아니다.
5. **CFD 대체 모델 검증**: Ekat 등의 90° 벤드 LDA–CFD 비교 및 케이스 첨부, OECD/NEA T-junction 블라인드 벤치마크, Kassel의 U-bend 10,000개 CFD 설계 데이터. 마지막 자료는 CC BY-NC 4.0으로 연구용과 상용 제품 자산을 구분해야 한다.

위 판단의 근거는 아래 각 절의 원 출처에 직접 연결한다. 조사에서 다운로드 링크와 배포 메타데이터를 확인했지만, 대용량 자료를 모두 다운로드하거나 코드를 실행하고 계수를 독립 재현한 것은 아니다. 라이선스는 공개 열람 가능 여부와 별개로 표시한다. 발견하지 못한 값, 파일 크기, 원시 시계열, 상용 재배포 허가 등은 문자 그대로 **not found**로 기록한다. 실험값을 손실맵 학습에 쓰고 같은 값으로 평가해 독립 검증이라고 부르지 않는다.

프로젝트 전제: 현재 고정 총 질량유량 10 g/s인 회류 가열·건조 시험, 직관·단일 원형 엘보·평면 연속관, 독립 실험 정확도 승인 없음, 불확도/실측 환류 4/10. 이들은 요청문 및 프로젝트 내부 요약의 잠정값이지 외부 연구 결과가 아니다. 이번 적용 범위는 단상 유체의 저속 정상/준정상 관로와 온습도 결합이다. 압축성 고속, 응축 액적, 수격, 화학반응은 별도 모델로 분리한다.

## 1. 근거 등급과 획득 목록

등급은 본 보고서가 제안하는 분류이며 표준 인증 등급이 아니다. E = 실험 관측·측정표, D = 수치 시뮬레이션 데이터, C = 공개 상관식 코드/물성표 재현, N = 네트워크 수치 시험/경진대회, I = 인터페이스 시험, L = 접근 제한 문헌. 복수 등급을 붙일 수 있지만 D/C/N/I를 E로 승격하지 않는다.

| ID | 자산 / 직접 획득 위치 | 형태·규모 | 권리 상태 | 검증 용도 |
|---|---|---|---|---|
| E01 | Coffield et al. 1997 https://www.osti.gov/servlets/purl/471350 | PDF 19 스캔 페이지, 3×7×5 계수비 | 공개 DOE 계약 연구 보고서; 별도 데이터 라이선스 not found | 인접 두 엘보, 공간 방향, 간격 |
| E02 | Coffield et al. 1999 https://digital.library.unt.edu/ark:/67531/metadc715556/ | 보고서 38쪽(목록 표기), 압력·속도 관측 | 공개 열람, 재배포 조건 not found | 고 Re 직교 엘보 외삽 반례 |
| E03 | NIST TN 2342 https://doi.org/10.6028/NIST.TN.2342 | Appendix A 표 A1–A4, 엘보 3회 시험 | NIST 기술시리즈 조건, 제3자 권리 확인 | 단일 엘보 K와 측정 불확도 |
| E04 | Oka et al. 1996 https://doi.org/10.1299/jsmeb.39.489 | PDF 약 1007 KB, 10쪽 | 무료 열람, JSME 저작권 | 합류 티, 면적비, 모서리 |
| E05 | EPA https://doi.org/10.23719/1526414 | 4 XLSX+1 TXT, 5 파일 | EPA ScienceHub 조건 | 수압–유량, 수요 경계 |
| E06 | Ching/Jain/Ewing 2019 https://data.mendeley.com/datasets/t9s9m2zw9y/1 | 재구성 PIV 동영상, 용량 not found | CC BY-NC 3.0 | 벤드 속도장 정성 확인 |
| E07/D01 | Ekat et al. 2023 https://journal.openfoam.com/index.php/ofj/article/view/36 | 논문 및 Case files 링크 | 논문 CC BY-SA 4.0, 케이스 별도 조건 not found | CFD 난류모델 검증 |
| E08/D02 | OECD/NEA 2011 https://www.oecd-nea.org/upload/docs/application/pdf/2021-03/csni-r2011-5.pdf | 공식 블라인드 비교 보고서 | 공개 PDF, 원시 데이터 배포권 not found | 티 비정상 혼합 |
| D03 | Kassel U-bend https://doi.org/10.48662/daks-17 | 10,000 CFD, 36.3 GB tar.gz | CC BY-NC 4.0 | 형상→손실·열전달 surrogate |
| D04 | STFC https://doi.org/10.5286/edata/732 | 9개 VTU, 5 시각, 수 GB/파일 | CC BY 4.0 | U-bend 열과도 ROM |
| E09 | HZDR https://rodare.hzdr.de/record/784 | 24.4 GB, CSV·void·MATLAB | CC BY 4.0 | 2상 굽힘 유동, 현재 범위 밖 |
| C01 | fluids https://github.com/CalebBell/fluids | Python, fittings 및 테스트, 바이트 not found | MIT | 독립 계수 구현의 비교 |
| C02 | CoolProp https://github.com/CoolProp/CoolProp | C++/Python 및 검증 스크립트, 크기 not found | MIT | 습공기 물성 |
| C03/N01 | Modelica Buildings https://github.com/lbl-srg/modelica-buildings | v10.0.0 검증 예제, 크기 not found | 수정 BSD-3-Clause | 접속·유량 역전·에너지 |
| N02 | OWA-EPANET https://github.com/OpenWaterAnalytics/EPANET | C, example-networks·tests | MIT | GGA 네트워크 |
| N03 | WNTR https://github.com/USEPA/WNTR | Python, 배관망 입력·시험 | Revised BSD | 압력 의존 수요·교차해법 |
| N04 | Exeter https://www.exeter.ac.uk/research/centres/cws/resources/benchmarks/ | D-Town 399 junction·443 pipe 등 | 각 INP 재배포 라이선스 not found | 대규모 분기·최적화 |
| N05 | WaterBenchmarkHub https://github.com/WaterFutures/WaterBenchmarkHub | Python, 여러 벤치마크 | 코드 MIT, 개별 원 데이터 별도 | 입력과 평가 함수 표준화 |
| N06 | pandapipes https://github.com/e2nIEE/pandapipes | 공식 설명 기준 83 테스트 | BSD-3-Clause | 고도·압축/비압축·열 네트워크 |
| I01 | Reference-FMUs https://github.com/modelica/Reference-FMUs | 8종 모델(README 기준), 바이너리 크기 not found | BSD-2-Clause | FMI 실행·상태·이벤트 |

각 항목의 제약과 측정범위는 아래에 기록한다. 파일 크기 not found는 파일이 없다는 뜻이 아니라 이번에 확인할 수 없었다는 뜻이다.

## 2. (a) 인접 엘보: 일반 조사에 없었던 실험값을 우선 수집

### 2.1 E01 — Coffield, McKeown, Hammond (1997)

논문: R. D. Coffield, P. T. McKeown, R. B. Hammond, Irrecoverable pressure loss coefficients for two elbows in series with various orientation angles and separation distances, ASME Fluids Engineering Division Summer Meeting, Vancouver, 1997, 보고서 WAPD-T-3117, CONF-970670-2. 원본 PDF https://www.osti.gov/servlets/purl/471350 ; 서지·획득·권리 안내 https://digital.library.unt.edu/ark:/67531/metadc685433/

**획득**: OSTI PDF의 Tables I–III(0부터 세면 PDF 페이지 8–10), Figs. 1–5(방향·배관·압력탭), Fig. 7(단일 엘보), Fig. 8(간격 보정)을 저장한다. 표에는 3가지 방향 × 7개 간격 × 5개 Re = 105개 측정 조건의 무차원 비가 있다. 별도 CSV/센서 로그 및 명시적 CC 라이선스: not found. 정부 지원 계약 연구라는 이유만으로 제3자 저작권이 없다고 가정하지 않는다. 실험 수치의 정당한 인용과 원본 링크를 우선하고 원본 그림/스캔 재배포 전 권리를 확인한다.

**실험 조건** (원본 시험 설명 및 Tables I–III):
- 두 개의 90° 엘보, 곡률 반경비 r/D=1.2, 내경 D=1.689 in(약 42.90 mm, 단위 환산).
- 상대 각도 원문 γ=180° U, γ=0° Z, γ=90° out-of-plane.
- 간격 Ls/D=4, 8, 12, 16, 20, 24, 30. 엘보 각각에 2D 직선부가 포함되어 맞닿아도 4D이다. CAD의 소켓 끝 간격이나 외면 최소거리와 동일하지 않다.
- 측정 Re=221517, 328647, 551160, 871908, 1082552. 이 자료로 Re=1000이나 Ls/D=0의 측정값을 주장할 수 없다.
- 원문은 거친 금속 배관 및 사전에 정의한 마찰 보정을 이용한다. 압력탭 기준 구간은 약 7D 상류와 37D 하류; 구간 마찰 보정을 제거해 비가역 손실을 산출했다. 따라서 단순한 엘보 전후 압력차와 동일하지 않다.
- 출처: https://www.osti.gov/servlets/purl/471350 (시험 설명, Tables I–III, Figs. 1–8).

정의(일정 내경·밀도, 원문 개별 엘보 K convention):

$$
K_{\mathrm{cluster}}=\frac{\Delta p_{\mathrm{meas}}}{\rho V^2/2}-f_D\frac{L_{\mathrm{ref}}}{D},\quad
R=\frac{K_{\mathrm{cluster}}/2}{K_{\mathrm{single}}}.
$$

여기서 Δp_meas [Pa]는 원문 압력탭 사이 손실(수두 단위인 경우 Pa로 환산), ρ [kg/m³] 밀도, V [m/s] 단면 평균 유속, f_D 무차원 Darcy 마찰계수, L_ref [m] 원문 정의의 직선 등가 마찰 길이, D [m] 내경이다. 따라서 K_cluster=2R K_single. 현재 모델에서 사용하는 K가 곡관 자체 마찰을 포함하는지 반드시 확인한다. 원문의 L 정의를 바꾸지 말고 정규화한다. 출처: https://www.osti.gov/servlets/purl/471350

아래는 원문 표의 5개 Re에 대한 평균값 중 일부를 사용한 검증용 축약표이며, 생산용 데이터베이스 전사본이 아니다. 전체 표는 원본을 다시 내려받아 판독한다.

| 방향 | Ls/D=4 | Ls/D=12 | Ls/D=20 | Ls/D=30 |
|---|---:|---:|---:|---:|
| U (180°) | 0.699 | 0.844 | 1.027 | 1.135 |
| Z (0°) | 0.727 | 0.884 | 1.053 | 1.146 |
| 직교 (90°) | 0.721 | 0.894 | 1.017 | 1.138 |

출처: Tables I–III https://www.osti.gov/servlets/purl/471350 . 원본 스캔의 일부 OCR가 틀릴 가능성이 있다(특히 Table III의 개별 셀에 평균과 불일치하는 숫자가 보인다). 위 평균행도 원본 이미지 대조 후 고정해야 한다. 이번 웹 PDF 스크린샷 요청은 캐시 오류로 실패했으므로 판독 완료를 주장하지 않는다. 개별 셀을 OCR에서 그대로 자동 수입하지 않는다.

현재 독립 합산의 오차를 두 가지 분모로 구분한다.

$$
e_{\mathrm{ind}}=\frac{K_{\mathrm{ind}}-K_{\mathrm{cluster}}}{K_{\mathrm{cluster}}}=\frac{1}{R}-1,\qquad
e_{\mathrm{sum}}=\frac{K_{\mathrm{cluster}}-K_{\mathrm{ind}}}{K_{\mathrm{ind}}}=R-1.
$$

계산 예(위 원문 표에서 유도, 새 실험 아님): U형 4D R=0.699이면 독립 합산은 결합 손실보다 약 43.1% 높다. 직교 4D에서는 약 38.7% 높다. Z형 30D R=1.146이면 약 12.7% 낮다. 따라서 긴 간격이면 언제나 보수적이라는 판정도 부적절하다. 이 값은 **피팅 묶음**의 오차이지 전체 순환망 압손 오차가 아니다.

확립: 해당 시험 조건에서 R이 1의 양쪽에 존재한다. 관행: 구간별 보간. 미확립: 다른 직경·Re·유체·각도에 동일 계수 적용; 3개 이상 연쇄 엘보에 R을 곱하는 방법. Re 경계를 벗어나는 경우 해당 데이터와 별개로 검증해야 한다.

### 2.2 E02 — 고 Reynolds 수 직교 엘보

R. D. Coffield, R. B. Hammond, P. T. McKeown, 1999, Bettis Atomic Power Laboratory/USDOE, WAPD-T-3252, Irrecoverable pressure loss coefficients for two out-of-plane piping elbows at high Reynolds number. https://digital.library.unt.edu/ark:/67531/metadc715556/

원본 아카이브에서 PDF 다운로드와 페이지별 열람을 제공한다. 저자들은 고 Re 실험에서 이전 저 Re 외삽과 달리 상호작용의 Re 의존성이 컸음을 보고한다. 특히 Re=4×10^7에서 단일 엘보 손실계수가 당시 상관식 예측의 약 절반인 앞선 측정 결과를 언급한다. 보고서는 두 직교 엘보의 압손뿐 아니라 초음파 유속 측정도 포함한다. 보고서 전체 수치표 및 원시 파일, 실제 전체 Re·간격 범위, 명시적 데이터 라이선스: 이번 원문 PDF 접근 실패로 not found. 카탈로그의 실험 설명만으로 보정곡선을 만들어서는 안 된다.

활용: E01에서 Re 의존성이 약하다고 관찰된 범위와 고 Re 자료를 분리해 외삽 금지 시험을 설계한다. 건조 루프 자체의 Re가 이 범위에 들어간다고 가정하지 않는다. 사용 가능한 출처: https://digital.library.unt.edu/ark:/67531/metadc715556/

### 2.3 E03 — NIST의 현대 피팅 실물 측정, 불확도까지 재사용

L. Lin, N. Milesi-Ferretti, G. Glaeser, K. Y. Kim (2025), Measurement and Uncertainty Analysis of Pressure Losses in Push-to-Connect Elbow and Coupling, NIST TN 2342. 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959529 ; 공식 https://doi.org/10.6028/NIST.TN.2342

획득: Figure 3 치수, Figure 4와 8 K(Re), Appendix A의 Tables A1–A4(실험별 Re·압력손실·불확도)를 활용한다. 공개 원시 시계열/CSV, 단일 PDF 크기: not found. NIST 정책은 NIST 저작물에 폭넓은 사용 조건을 제공하지만 공동 저자와 제3자 권리를 확인해야 한다: https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications

| 항목 | 시험 및 확인 범위 |
|---|---|
| 피팅 | NTS 3/4인치, 납 무함유 황동, push-to-connect 단일 엘보 및 커플링 |
| 유속/Re | 엘보 약 0.6–4.6 m/s, Re 약 10^4–10^5, 서로 다른 날 3회 반복 |
| 엘보 K | Re>40000에서 약 1.0으로 안정; 대부분 해당 영역의 K 확장불확도 ≤0.03, 예외 2점 |
| 커플링 K | 평균 0.007, 매우 작은 손실; 불확도가 큰 2점 제외 |
| 마찰계수 | 시험의 하류 직관 측정과 Colebrook 차이 ±2% 이내 |
| 계측 결함 | 일부 차압계 고장, 저유속에서 상대 불확도 증가; 상류 탭 수 증가로 불확도 감소 가능 |

출처: NIST TN 2342 §4–6, Appendix A https://doi.org/10.6028/NIST.TN.2342

예를 들어 Appendix A Table A1 Test 2의 Re=13161에서는 Δp_L=216.7 Pa, 확장불확도 81.1 Pa(37%); Re=32938에서는 1218.5 Pa, 23.6 Pa(2%)로 제시된다. 두 점의 차이는 획일적인 상대 오차 허용을 적용하기 어렵다는 것을 보여 준다. 이 표는 PDF 텍스트로 읽었으며 PDF 스크린샷은 실패했다. 데이터 수입 전 이미지와 단위 열을 재대조한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959529

측정 정의: 상·하류 충분히 발달한 직관에서 압력선 기울기/절편을 회귀해 피팅 위치로 외삽한다. 원문은 독립 오차 성분을 합성하고 신뢰수준 약 95%의 확장불확도를 제시한다. 검증 엔진에서는 독립이라고 가정하지 않고 공분산을 포함할 수 있도록 다음 구조를 사용한다(프로젝트 제안).

$$
K=\frac{2\Delta p_L}{\rho V^2},\quad
u_K^2=J_K\,\Sigma\,J_K^T,\quad
J_K=\left[\frac{2}{\rho V^2},-\frac{2\Delta p_L}{\rho^2V^2},-\frac{4\Delta p_L}{\rho V^3}\right].
$$

Σ는 Δp_L [Pa], ρ [kg/m³], V [m/s] 추정치의 공분산 행렬. V가 질량유량과 밀도에서 유도되면 상관성을 반영한다. 단위 없는 K에 u_K 또는 U_K도 무차원이다. 원문 §4 불확도 분석 https://doi.org/10.6028/NIST.TN.2342 . 원문의 계측 방식/압손 정의는 관련 시설 보고서 NIST TN 2294 https://doi.org/10.6028/NIST.TN.2294 에서 추가 확인할 수 있다.

가능한 것: 같은 제조 형상·Re·탭 정의를 재현할 때 단일 K와 불확도 기준의 실물 검증. 불가능한 것: NTS 3/4를 내경 19.05 mm라고 일괄 가정하는 것, 임의 smooth bend의 K=1.0 강제, 물 시험만으로 습공기 열전달 검증, 근접 엘보 R 검증. 상용 제품 편차, 제조 공차 및 노후화 자료: not found.

### 2.4 책·데이터베이스 다섯 가지: 공개 코드와 원본 사용권을 분리

기존 보고서가 이미 조사한 책은 새 자료인 것처럼 반복하지 않는다. 재사용 관점에서 다음만 명확히 한다.

| 원전 | 공개 획득 경로/대체 코드 | 이번에 확인하지 못한 것 |
|---|---|---|
| Idelchik, Handbook of Hydraulic Resistance, 3rd ed. (1994), 곡관·분기 저항 | HydrauCalc 참고 구현 https://www.hydraucalc.com/ ; fluids 일부 피팅 구현 https://fluids.readthedocs.io/fluids.fittings.html | 모든 3D 연속 벤드 도표의 명시적 재사용 허가, 원 측정 CSV, 전수 적용범위: not found |
| Miller, Internal Flow Systems, 2nd ed. (1990), bend-to-bend Fig. 10.4 | fluids의 단일 곡관 Miller 구현 https://fluids.readthedocs.io/_modules/fluids/fittings.html | 모든 각도·공간 배치의 공식 C_b-b 데이터 및 배포권: not found. L_unimpeded 입력은 두 엘보 방향각을 대체하지 못함 |
| Rennels & Hudson, Pipe Flow, 1st ed. (2012), Ch. 15 pp.163–175 / Ch.16 pp.177–200 | https://onlinelibrary.wiley.com/doi/book/10.1002/9781118275276 ; fluids Rennels 식 | 원본 측정 데이터 및 책 도표 재배포권: not found |
| Crane TP-410 | 공식 https://tp410.com/ ; fluids/TRANSFORM의 2009년 기반 구현 | 최신판 근접 엘보 계수표 및 데이터 재배포 허가: not found |
| ASHRAE Duct Fitting Database | 공식 https://www.ashrae.org/technical-resources/bookstore/duct-fitting-database ; ASHRAE Fundamentals의 설명 | 구독 DB 전체 원시 테이블, 기계 가독 API 권한·상용 재배포 허가: not found |

이 표는 각 원전의 수치가 공개 라이선스라는 의미가 아니다. 1997 실험을 이용하면 보유 모델의 가까운 피팅 상호작용을 독립적으로 시험할 수 있지만, 유료 레퍼런스의 모든 상관식과 형상군을 대체할 수 없다.

## 3. (b) 단일 곡관·분기 티: 실행 가능한 계수 코드와 실물 표를 분리한다

### 3.1 C01 — fluids의 bend 및 tee 구현

Caleb Bell and contributors (2016–2025 표기), fluids/ChEDL, 공개 소프트웨어. https://github.com/CalebBell/fluids ; MIT 라이선스는 저장소 LICENSE.txt. 문서 https://fluids.readthedocs.io/fluids.fittings.html ; 실제 구현 https://fluids.readthedocs.io/_modules/fluids/fittings.html

획득: Python 환경에 pip install fluids 또는 릴리스 태그로 소스를 내려받는다. 본 조사에서 읽은 문서 버전 1.3.1. 크기 및 전체 테스트 수는 not found. 릴리스와 해시를 고정한다. 소프트웨어 MIT 라이선스는 인용하는 원 handbook의 모든 원자료 권리를 부여하는 것은 아니므로, 원본 그림을 별도 포함하지 않는다.

API 입력의 Di, rc, roughness, L_unimpeded 단위 m, angle 단위 degree, Re와 K는 무차원. 문서상 bend_rounded에는 6개 방법이 있고 Miller는 보간 및 Re·roughness·하류 방해 없는 직관길이 보정이 있다. Rennels는 매끈한 관 데이터에서 0–180°, r/D≥0.5인 범위로 개발되었고 직선 상당 마찰을 포함하는 식이라는 점에 주의한다. 실제 코드에서는 각도 변환·기본값·클램핑의 확인이 필요하다. https://fluids.readthedocs.io/fluids.fittings.html

일반 보고서에서 제시한 Rennels 식을 검증하기 위해 아래와 같이 물리 항을 구분한다(원본 소스 및 Ch.15 참조).

$$
K_b=f_D\,\theta(R_c/D)+(0.10+2.4f_D)\sin(\theta/2)
+\frac{6.6 f_D[\sqrt{\sin(\theta/2)}+\sin(\theta/2)]}{(R_c/D)^{4\theta/\pi}}.
$$

θ는 rad, R_c/D 및 f_D 무차원. 첫 항이 곡관 호 길이 마찰이다. 이를 별도 직관 호 길이와 중복 합산하지 않는다. Re의 수치 유효범위는 Rennels의 해당 원전 조건을 확인하지 못했으므로 not found. 코드가 값을 반환했다는 사실은 범위 검증을 통과했다는 의미가 아니다. 출처: https://fluids.readthedocs.io/fluids.fittings.html ; https://onlinelibrary.wiley.com/doi/book/10.1002/9781118275276

분기 티의 공개 실행 예는 특히 회귀 테스트에 유용하다. fluids 문서의 Crane 2009 Example 7-36: D_run=D_branch=0.146 m, Q_run=0.02525 m³/s, Q_branch=0.01583 m³/s, 45° wye. 이 조건에서 dividing branch K=0.46398956, run K=-0.06810068. 이는 handbook 예제에 대한 **코드 값**이지 새 실험 데이터가 아니다. 출처: https://fluids.readthedocs.io/fluids.fittings.html

공통 유입 직경과 run 직경이 동일하다는 모델 조건에서,

$$
r=\frac{Q_b}{Q_r+Q_b},\quad \beta=\frac{D_b}{D_r},\quad K_{\rm run,div}=Mr^2,
$$

$$
M=\begin{cases}0.4&\beta^2\leq0.4\\2(2r-1)&\beta^2>0.4,\ r\leq0.5\\0.3(2r-1)&\beta^2>0.4,\ r>0.5.\end{cases}
$$

Q_b, Q_r [m³/s]는 유출 두 포트의 유량 크기. K_run은 합류측(분기에서는 공통 유입측) 속도수두 기준이다. 식에서 β²>0.4, 0<r<0.5일 때 run K가 음수이다. 완전한 geometry/flow/Re 유효범위 및 모든 부호 조합의 실험 검증: not found. 같은 페이지의 함수 설명에 diverging을 converging이라 부르는 문장 등 용어 불일치도 보이므로 이름만 보고 포트 역할을 정하지 않는다. 함수 입력·참조 속도·예제·실제 코드를 함께 대조한다. 출처: https://fluids.readthedocs.io/fluids.fittings.html 및 https://fluids.readthedocs.io/_modules/fluids/fittings.html

제안 시험: 각도 0/45/90/180, r/D 0.5/1/2.5/5, Re와 거칠기, L_unimpeded를 sweep. 이 수열은 프로젝트 회귀 시험의 제안이지 실험 범위가 아니다. 잘못된 반경·직경·역류·무유량에서 오류/경고를 확인한다. 동일 source correlation과 소수점 단위로 일치하면 C-level, 실제 실험을 독립적으로 맞추면 E-level이다.

### 3.2 E04 — 합류 티의 공개 원 논문, 면적비와 형상을 식별

Kenji Oka, Takahito Nozaki, Hidesato Ito (1996), Energy Losses Due to Combination of Flow at Tees, JSME International Journal Series B, 39(3), 489–498. https://www.jstage.jst.go.jp/article/jsmeb1993/39/3/39_3_489/_article ; DOI https://doi.org/10.1299/jsmeb.39.489

공개 원 논문의 PDF(1007 KB)는 J-STAGE Download PDF로 획득. 저자들은 sharp-edged combining tee의 면적비 11.44 및 17.72에서 손실계수와 동력손실계수를 측정하고 기존 관측과 함께 회귀식을 제안했다. 합류 모서리 곡률도 고려한다. 전체 숫자표, Re 범위, 면적비 분자·분모의 본문 정의, 기계가독 원시자료: not found(이번 조사에서는 논문 초록/서지 접근). JSME 저작권 표시, 공개 데이터 라이선스 not found.

적용: 제품의 급격한 축소·합류 티와 같은 형상이라면 전문을 획득해 K 두 경로와 power-loss coefficient를 별도로 전사할 우선 후보다. 면적비 11.44 및 17.72를 단순 D_b/D_r로 착각하지 않는다. 일반 대칭 tee나 저 Re에 직접 쓰지 않는다.

### 3.3 저 Reynolds 수 T-piece NN MATLAB 도구 — 발견, 수입 보류

AEE INTEC, 2017, Pressure loss coefficients for T-pieces at low Reynolds numbers, based on a Neural Network model and experimental data. EU 데이터 포털 https://data.europa.eu/data/datasets/3ca298ef-a196-41d1-af22-e8ac6787de81?locale=en ; IEA SHC 공개 안내 https://www.forum.iea-shc.org/article?NewsID=176

포털 설명은 원형관 티의 4가지 case에 대한 4개 MATLAB 함수를 명시한다. 태양열 집열 배열에 맞는 저 Re 유량 분배를 겨냥한다. 포털은 구 figshare 링크가 구버전이며 Zenodo가 새 배포처라고 안내한다. 다만 이번에 직접 Zenodo 레코드 ID와 파일 내용, 실제 Re 범위, 라이선스, 다운로드 크기, 학습 실험 원시값을 확보하지 못했다: 모두 not found. 따라서 이 NN을 생산용 폐쇄식이나 독립 정답지라고 등록하지 않는다. 원본이 확보되면 학습 형상/유량 경계 및 외삽 동작을 점검한다. 소프트웨어가 작동한다는 사실과 신경망 훈련값 밖의 정확도는 별개다.

### 3.4 음의 K 검증은 경로와 전체 junction을 분리

Schmandt, B., Herwig, H. (2015), The head change coefficient for branched flows: Why “losses” due to junctions can be negative, International Journal of Heat and Fluid Flow, DOI https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 . 합류 중 경로별 기계에너지 교환과 비가역 소산을 분리한 CFD 연구로, 일부 음의 K의 물리적 이유를 설명한다. 원시 CFD 데이터 및 재사용 라이선스 not found. 새 수치 데이터로 세지 않는다.

검증식(저속 비압축성, 동일 밀도, 정상, 축일 없는 junction, 속도분포 보정 α_i가 필요하면 포함):

$$
p_{t,i}=p_i+\alpha_i\rho V_i^2/2+\rho g z_i,\qquad
P_{\mathrm{diss}}=\sum_{\mathrm{in}}Q_i p_{t,i}-\sum_{\mathrm{out}}Q_i p_{t,i}\geq0 .
$$

Q는 각 경로의 양의 유량 크기[m³/s], p_t [Pa], P_diss [W], z [m], g [m/s²], α 무차원. 분기에서 모든 K_i가 공통 속도수두 q_c=ρV_c²/2 기준이면 P_diss=q_c Σ_out Q_i K_i; 합류의 경우 같은 정의로 입구 경로에 가중한다. 각 경로 K≥0를 강제하면 잘못된 결과를 만든다. 이 식은 위 에너지 교환 논문에 기반한 프로젝트 검증식이며, 압축성·열교환·저장에 그대로 일반화하지 않는다. 출처: https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004

## 4. (c) 분기·매니폴드·역류: 실행 가능한 네트워크 정답지

### 4.1 E05 — EPA 압력 의존 실제 실험 자료

J. Burkhardt, J. Minor, F. Shang, W. Platten (2023), Pressure Dependent Analysis in Premise Plumbing System Modeling, AWWA Water Science 5(3), e1344. https://doi.org/10.1002/aws2.1344 . 데이터 https://doi.org/10.23719/1526414 ; 정부 카탈로그 https://catalog.data.gov/dataset/pressure-dependent-experimental-data

다운로드할 실제 파일(공식 배포 목록):
- https://pasteur.epa.gov/uploads/10.23719/1526414/FileInformation_PDA_paper.txt
- https://pasteur.epa.gov/uploads/10.23719/1526414/F3_digitized.xlsx
- https://pasteur.epa.gov/uploads/10.23719/1526414/Skeleton_1home.xlsx
- https://pasteur.epa.gov/uploads/10.23719/1526414/Skeleton_4home.xlsx
- https://pasteur.epa.gov/uploads/10.23719/1526414/figure_data.xlsx

라이선스 https://pasteur.epa.gov/license/sciencehub-license.html ; 행 수/파일 바이트/압력 및 유량의 정확한 최솟값·최댓값: not found(스프레드시트 실행/열람 전). 카탈로그는 기구 수준 압력–유량을 실험 장치에서 수집했다고 설명한다. 따라서 문서의 데이터 설명과 시트에서 직접 실측, 도표 digitization, 모델 예측을 식별한 뒤 수입한다.

우리 case: 고정 유량 경계만이 아니라 압력 의존 출구/부하를 검증할 수 있다. 다만 실내 급수 수요 관계를 팬·가열 덕트 자체의 압손 관계로 동일시하지 않는다. 폐회로 습공기, CAD 분기 손실계수, 엘보 공간배치의 실측 정확도는 이 자산으로 입증할 수 없다.

### 4.2 N02/N03 — EPANET과 WNTR

OWA-EPANET 공식 소스 https://github.com/OpenWaterAnalytics/EPANET (MIT, C 툴킷, tests/example-networks), EPA EPANET 2.2 해석 문서 https://usepa.github.io/EPANET2.2/12_analysis_algorithms.html . 기존 보고서에서 알고리즘은 조사했으므로 이번에는 동일 INP를 이용한 실행 대조를 제안한다.

WNTR: Klise, K.A., Bynum, M., Moriarty, D., Murray, R. (2017), A software framework for assessing the resilience of drinking water systems to disasters with an example earthquake case study, Environmental Modelling & Software 95, 420–431, https://doi.org/10.1016/j.envsoft.2017.06.022 ; EPA User Manual v1.0(2023) 등 https://usepa.github.io/WNTR/ . 소스 https://github.com/USEPA/WNTR ; 라이선스 https://github.com/USEPA/WNTR/blob/main/LICENSE.md (Revised BSD, 포함된 EPANET MIT 등 별도 조항).

획득: pip install wntr, 릴리스 태그·입력 INP 고정. EPANET은 C 빌드 또는 WNTR EpanetSimulator를 이용. 파일 및 테스트 개수/바이트는 not found. EPANET과 WNTR의 서로 다른 엔진을 혼동하지 말고 WNTRSimulator와 EpanetSimulator의 구현 및 모델 설정을 명시한다. 동일 C 엔진을 두 래퍼로 호출하는 경우 독립 해법 비교가 아니다.

비압축 관로에서 공통 비교식은 다음과 같다.

$$
B Q=d,\quad H_i-H_j=r_e Q_e|Q_e|^{n_e-1},\quad
H=p/(\rho g)+z.
$$

B는 incidence matrix, Q[m³/s], d[m³/s]는 부호를 정한 노드 순유입/수요, H[m] 수두, r_e의 단위 m/(m³/s)^{n_e}, n_e는 법칙별 지수. D-W의 경우 f_D가 Re에 의존하며 n=2 부분의 단순 고정 r로 끝나지 않는다. 동일 마찰 법칙(Darcy–Weisbach), 유체 물성, minor loss, 펌프·밸브 조건과 수두/압력 단위를 일치시키고 비교한다. 출처: https://usepa.github.io/EPANET2.2/12_analysis_algorithms.html

Hardy Cross를 새로 구현할 경우 해석해가 있는 단순 loop에서 비교한다. 잔차 F=Σ_e s_e h_e(Q_e)인 폐루프에 대해

$$
\delta Q=-\frac{F}{\sum_e dh_e/dQ_e}
$$

는 루프 방향에 맞춘 Newton 보정의 형태이다. 동시에 많은 루프를 푸는 GGA에서는 연결망 자코비안을 사용한다. Hardy Cross 원문 https://www.ideals.illinois.edu/items/4876/bitstreams/19082/data.pdf ; EPA 문서 위 URL. 정방향/역방향, 작은 유량, 닫힌 밸브, 고립된 노드의 수치 해가 목적이다. 물의 압력 수두를 건조 공기의 압력/밀도와 섞지 않는다. EPANET은 온습도·3D 교호 작용·가스 밀도 변화를 검증하지 않는다.

OWA의 차세대 EPANET 3 개발 저장소 https://github.com/OpenWaterAnalytics/epanet-dev 는 공식 README에서 수치 정확도·강건성 시험이 충분하지 않아 생산용 대체를 권하지 않는다. 이번에는 2.x 계열을 고정하는 것이 합리적이다.

### 4.3 N04/N05 — 경진대회와 다중 규모 네트워크

University of Exeter Centre for Water Systems 벤치마크 https://www.exeter.ac.uk/research/centres/cws/resources/benchmarks/ . 해당 페이지에서 INP·경진대회 결과 zip을 획득한다. BWN-II 논문: Marchi 등, The Battle of the Water Networks II, Journal of Water Resources Planning and Management, https://doi.org/10.1061/(ASCE)WR.1943-5452.0000378 . 세부 저자 목록·온라인/권호 연도는 이 조사에서 원 논문 전문을 열어 검증하지 못했으므로 not found로 보류.

| 입력 사례 | 확인 규모 | 검사 |
|---|---|---|
| D-Town, BWN-II | junction 399, tank 7, pipe 443, pump 11, valve 5, reservoir 1 | 루프·펌프·저장·시변 경계·최적화 반복 |
| EXNET | node 1893, pipe 3029, reservoir 2, valve 2 | 희소 선형계 규모 및 낮은 압력/수요 민감도 |
| Wolf-Cordera Ranch | 소규모 개발 모델 pipe 1981, hydrant 372, pump 5 | 복수 수요 및 연결 변경 |

출처: https://www.exeter.ac.uk/research/centres/cws/resources/benchmarks/ ; EXNET 상세 https://waterfutures.github.io/WaterBenchmarkHub/benchmarks/network-EXN.html . 라이선스: 개별 INP/참가자 제출물의 재배포 조건 not found. 공식 사이트는 BWN-II 제출 엑셀의 목적값이 심사위원의 최종 비교값과 다르다고 주의시킨다. 참가자 제출 최적해를 물리적 정답 또는 유일 최적해로 취급하지 않는다. Wolf-Cordera xls는 매크로 포함; 실행하지 말고 필요한 정적 수치만 추출한다.

WaterBenchmarkHub: André Artelt, Katharina Giese, Stelios G. Vrachimis, Demetris G. Eliades, Marios M. Polycarpou, Barbara Hammer (2025), The WaterBenchmarkHub: A Platform for Benchmarks in Water Distribution Networks, CCWI 2025, https://doi.org/10.15131/SHEF.DATA.29921051.V1 . GitHub https://github.com/WaterFutures/WaterBenchmarkHub , 사이트 https://waterfutures.github.io/WaterBenchmarkHub . MIT 코드; pip install water-benchmark-hub, EXNET은 Network-EXN 키. 개별 자산 원본 라이선스까지 MIT라는 의미는 아니다. 전체 인스턴스 수/크기: not found.

제안: 작은 분석해 → INP 여러 규모 → 분기 방향 변경·closed-loop 변형. 같은 그래프를 3D에서 회전·이동하되 중력 방향도 같이 바꿔 같은 물리 문제를 만들고, 좌표계 불변성과 CAD 연결 그래프 보존을 따로 검증한다. 실제 가스 실험 점수를 계산하는 대신 네트워크 정답 비교 점수를 기록한다.

### 4.4 N06 — pandapipes: 가스/물 비교 해법과 알려진 제한

Fraunhofer IEE / University of Kassel, pandapipes, 소스 https://github.com/e2nIEE/pandapipes , 공식 https://www.pandapipes.org/about/ , BSD-3-Clause. pip install pandapipes. 공식 설명에는 STANET 기반 물 22·가스 21, OpenModelica 기반 물 32·열 8, 합계 83개 테스트가 소개되어 있다. 이 수치는 공개 소개 페이지의 시험 집계이지 최신 CI 전체 수가 아니다. 저장소 용량 not found.

0.15.0 calculation modes 문서 https://pandapipes.readthedocs.io/en/latest/pipeflow/calculation_modes.html 는 압축/비압축 유압 및 온도 해석을 설명한다. 특히 가스 온도와 유압의 완전 결합을 제공한다고 가정하면 안 된다. 문서상 압축성 유압은 노드 지정 온도를 사용하고 온도 해석은 비압축 유체를 의도한다. 가스와 열계산을 조합하면 경고 없이 순차 계산될 수 있고 조성 고정 전제도 있다. 따라서 우리 습공기 루프용 엔진 대체가 아니라 비교 해법으로 활용한다.

압력·고도·관경·거칠기·소스·싱크·펌프·밸브를 일치시켜 정상 분포를 대조한다. 임의 Re·위상에서 상호작용 K를 이미 지원한다고 주장할 근거: not found. 83개 중 OpenModelica에서 만든 값을 다시 Modelica 기반 본 엔진으로 맞춰도 실측 독립 검증은 아니다.

### 4.5 N01 — Buildings의 명시적 유량 역전 시험과 고정저항의 한계

M. Wetter, W. Zuo, T. S. Nouidui, X. Pang (2014), Modelica Buildings library, Journal of Building Performance Simulation 7(4), 253–270. https://doi.org/10.1080/19401493.2013.765506 . 소스 https://github.com/lbl-srg/modelica-buildings ; 라이선스 https://github.com/lbl-srg/modelica-buildings/blob/master/Buildings/legal.html (수정 3절 BSD, 추가 개선물 조항 확인).

v10.0.0 고정저항 validation: https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Fluid_FixedResistances_Validation.html . v14.0.0 모델 설명: https://simulationresearch.lbl.gov/modelica/releases/v14.0.0/help/Buildings_Fluid_FixedResistances.html . 실제 제품 사용 버전으로 고정하고 테스트를 옮긴다. README/Resources/ReferenceResults 계열은 버전별로 확인하며 전체 reference 파일 수·용량은 not found.

FlowJunctionSteadyState는 0–100 s에 각 포트의 유향이 바뀌는 조건이다. 예제는 nominal m_flow={2,2,2} kg/s, dp={5,10,15} Pa 및 10/20/30°C 경계를 갖는다. 직렬·병렬 압손, lossless pipe 등 validation도 공개되어 있다. 출처: v10.0.0 위 문서 및 https://simulationresearch.lbl.gov/modelica/releases/v8.1.0/help/Buildings_Fluid_FixedResistances_Validation.html

FMI AirToOutletFlowReversal 예제 https://simulationresearch.lbl.gov/modelica/releases/v12.1.1/help/Buildings_Fluid_FMI_Conversion_Validation.html 는 역유동에서 upstream 물성이 FMI 출력 신호로 전달되는지 검사한다. 이 예제는 센서·열/성분 전달·유량 부호를 검증하는데 적합하다.

중대한 한계: Buildings.FixedResistances.Junction은 각 포트의 독립 고정 저항과 선택적 혼합 체적을 모델링한다. 이름이 Junction이라는 이유로 r에 따른 Crane/Idelchik 양방향 K나 음의 경로 K가 자동 구현되지는 않는다. 출처 https://simulationresearch.lbl.gov/modelica/releases/v14.0.0/help/Buildings_Fluid_FixedResistances.html . 별도 다포트 모델 후보는 TRANSFORM.Fluid.FittingsAndResistances.TeeJunctionVolumeLoss https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.FittingsAndResistances.TeeJunctionVolumeLoss.html (공통유량 0 부근 blending; run/combined 직경 같음). 이번 조사에서는 해당 버전의 소스 라이선스, 반전시험 수 및 실제 실물 검증을 not found로 둔다. Crane 2009 상관식 기반이라는 점을 구분한다.

수치 시험 제안:
$$
r_m=\max_n \frac{|\sum_i \dot m_i|}{\max(\sum_i|\dot m_i|,\dot m_{\rm scale})},\quad
r_p=\max_e\frac{|F_e(p,\dot m,T,W)|}{p_{\rm scale}} .
$$
질량유량 [kg/s], F_e [Pa], 양의 scale은 의도에 맞게 사전 지정한다. 0 유량에서 0으로 나누지 않는다. 직관 층류의 Δp=128 μ L Q/(π D⁴)는 유량의 선형함수이며, 순수 Q|Q|를 0까지 외삽한 미분 0 문제와 다르다. 상관식·반전 정규화의 근거는 EPANET 분석 알고리즘과 Modelica stream 명세 https://specification.modelica.org/master/stream-connectors.html . 정규화 폭을 줄여도 비정상적으로 다른 해가 나오지 않는지 검증한다. 수렴 실패는 0 유량으로 대체하지 않고 실패 코드로 남긴다.

### 4.6 실제 다분기 manifold 데이터의 공백

N. R. Quintanar, T. Nguyen, R. Vaghetto, Y. A. Hassan (2019), Natural circulation flow distribution within a multi-branch manifold, International Journal of Heat and Mass Transfer, https://www.sciencedirect.com/science/article/pii/S0017931018331831 ; ORNL 기관 서지 https://impact.ornl.gov/en/publications/natural-circulation-flow-distribution-within-a-multi-branch-manif/ . 투명 장치 9개 riser의 PIV 관측 및 역류 영역을 다룬 연구다. 공개 독립 수치파일, 다운로드 용량, 라이선스, 개별 유량/압력 전수 배열: not found. 논문에 데이터가 있다고 쓰였다는 사실과 파일 공개는 다르다.

따라서 전체 임의 3D 급·배기 manifold에서 실측된 모든 포트 유량, 정압, 온도, 습도, 완전 CAD를 갖춘 재사용 가능 공개 dataset은 이번 조사에서 not found. E05는 압력 의존 경계, N04/N06은 계산망의 일부, 이 PIV 논문은 물리 반례 후보로만 사용한다.

## 5. (d) 온습도 의존 물성: 공개 참조 계산 및 알려진 모델 결함

### 5.1 C02 — CoolProp HAPropsSI와 RP-1485

S. Herrmann, H.-J. Kretzschmar, D. P. Gatley (2009), Thermodynamic Properties of Real Moist Air, Dry Air, Steam, Water, and Ice (RP-1485), HVAC&R Research 15(5), 961–986. https://doi.org/10.1080/10789669.2009.10390874 . 논문의 상태모델 범위: p=0.01 kPa–10 MPa, T=-143.15–350°C, W=0–10 kg_water/kg_dryair. 범위 전체의 임의 조합이 물리적으로 단상 습공기라는 의미는 아니다.

CoolProp 공식 소스 https://github.com/CoolProp/CoolProp , MIT https://github.com/CoolProp/CoolProp/blob/master/LICENSE ; HAPropsSI 문서 및 RP-1485 재현표와 verification script https://coolprop.org/fluid_properties/HumidAir.html . pip install CoolProp, 버전·소스 태그와 참조표 날짜를 고정한다. 문서에서 표를 생성하는 스크립트를 제공한다. 파일 크기 및 검증표 전체 셀 수: not found. 해당 표는 모델 방정식을 구현해 생성한 데이터이므로 독립 물성 측정 데이터는 아니다.

| 변수 | API 출력 키 | 단위 및 분모 |
|---|---|---|
| 밀도 | 1 / Vha | kg_moist_air/m³ |
| 점도 | M | Pa·s |
| 열전도율 | K | W/(m·K) |
| 건공기 기준 엔탈피 | H | J/kg_dryair |
| 혼합기체 기준 엔탈피 | Hha | J/kg_moist_air |
| 비열 | Cha | J/(kg_moist_air·K) |
| 습도비 | W | kg_water/kg_dryair |
| 상대습도 | R | 0–1, 0–100 아님 |
| 비체적 | V | m³/kg_dryair, Vha와 다름 |

출처: https://coolprop.org/fluid_properties/HumidAir.html . 압력 P [Pa], 절대온도 T [K]를 사용한다. 물-공기 확산계수 D_wa [m²/s]의 HAPropsSI 공개 출력 키는 이 조사에서 not found. 확산계수는 ASHRAE Fundamentals 2025 Ch.1 Table 4 등 독립 물성 출처로 연결한다: https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx . ASHRAE 표의 전체 다운로드/재배포 허가는 별도 확인한다.

예제(실행하지 않은 재현 지시):

    from CoolProp.HumidAirProp import HAPropsSI
    T, p, RH = 333.15, 101325., 0.50
    args = ("T", T, "P", p, "R", RH)
    rho = 1. / HAPropsSI("Vha", *args)
    mu = HAPropsSI("M", *args)
    k = HAPropsSI("K", *args)
    cp = HAPropsSI("Cha", *args)
    W = HAPropsSI("W", *args)
    Xw = W / (1. + W)

여기서 T=60°C, p=101325 Pa, RH=0.5는 프로젝트 예시 조건이며 실험 관측이 아니다. 습도비와 질량분율 Xw 변환식은 분모 정의에서 유도된다.

알려진 제한: 최신 공식 문서는 273.16 K 부근 wet-bulb의 얼음/물 전환에 물리적으로 도달 불가능한 역산 상태가 있으며 특정 조건에서 ValueError를 낸다고 설명한다. 이를 보간으로 억지 채우지 않는다. 문서의 유효 범위를 상태 검사와 분리한다. https://coolprop.org/fluid_properties/HumidAir.html . RP-1485 상태모델의 범위는 모든 transport closure와 확산·응축 모델이 그 범위에서 검증되었다는 뜻이 아니다.

### 5.2 C03 — Modelica 표준 매질 구현의 습도 무시 항

Modelica Standard Library BSD-3-Clause https://github.com/modelica/ModelicaStandardLibrary/blob/master/LICENSE . MoistAir 함수 https://build.openmodelica.org/Documentation/Modelica.Media.Air.MoistAir.html . 특히 dynamicViscosity 함수 설명 https://build.openmodelica.org/Documentation/Modelica%40master.Media.Air.MoistAir.dynamicViscosity.html 에서는 VDI Wärmeatlas 8th edition 기반 건공기 온도 다항식으로 123.15–1273.15 K 범위를 표시하고 압력·습도의 영향을 생략한다고 명시한다. VDI 원전 절 및 다항식 계수 전수: not found. 이 유효범위는 해당 점도 함수의 범위이며 전체 MoistAir 매질/응축 모델 범위가 아니다. 사용 중인 Buildings.Media.Air 및 실제 redeclare 매질이 무엇인지 확인해야 한다.

따라서 현재 루프가 Modelica 매질에 T,p,X를 전달한다는 사실만으로 μ(T,p,X)가 구현되었다고 판정하지 않는다. CoolProp와 Modelica를 두 개의 기준으로 비교하되 각자 근사식 출처를 추적한다. CoolProp와 ASHRAE RP-1485가 같은 방정식 계보라면 서로 일치해도 실측 검증의 독립 증거로 합산하지 않는다.

### 5.3 상수 물성 판정용 재현 표와 단위

$$
\Delta p_{\rm fit}=\frac{K\dot m^2}{2\rho A^2}\quad(\dot m\ {\rm fixed}),\qquad
\Delta p_{\rm fit}=\frac{K\rho Q^2}{2A^2}\quad(Q\ {\rm fixed}).
$$
$$
Re=\frac{\rho VD}{\mu},\quad Pr=\frac{\mu c_p}{k},\quad Sc=\frac{\mu}{\rho D_{wa}},\quad
h=\frac{Nu\,k}{D},\quad h_m=\frac{Sh\,D_{wa}}{D}.
$$

A[m²], Q[m³/s], V[m/s], D[m], c_p[J/(kg·K)], h[W/(m²·K)], h_m[m/s]. Re/Pr/Sc/Nu/Sh/K는 무차원. Nu,Sh의 해당 형상·유동 유효범위는 상관식별로 등록한다. 임의 벤드 및 혼합 티의 열·질량전달에 대한 단일 공개 범용 상관식과 계수표: not found. 참조 물성 정의: https://coolprop.org/fluid_properties/HumidAir.html ; https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx .

이 식으로 밀도 감소의 방향이 질량 고정과 체적 고정에서 반대가 되는지를 확인한다. 작은 변화의 경우 δlnΔp = δlnK − δlnρ (고정 질량), δlnK + δlnρ (고정 체적). 따라서 밀도 효과만 보고 마찰계수·Re 변화까지 무시해서는 안 된다.

재현 제안 격자(실험값이 아님): T=20,40,60,80°C, RH=0,0.25,0.5,0.9, p=현재 루프의 최소/정격/최대 절대압; 응축/포화 바깥은 별도 상태로 처리. 각 점의 ρ, μ, k, cp, W, Xw, D_wa와 provenance를 고정하고 가변/상수 결과 차이를 Δp·각 분기 유량·h·h_m·잔류수분·설정점에 대해 계산한다. 상수 물성 허용 여부를 검증하는 보편적인 ΔT 또는 ΔRH 한계는 not found. 이전 일반 조사에서 제안한 2%는 프로젝트 임시 수치 screening일 뿐 외부 실험 허용기준이 아니다.

## 6. (e) 3D CFD·ROM이 필요한지 판단하는 실제 데이터 및 재현 케이스

### 6.1 E07/D01 — Ekat 등의 벤드 CFD 실험 비교

A.-K. Ekat, A. Weissenbrunner, M. Straka, T. Eichler, K. Oberleithner (2023), Hybrid LES/RANS Simulations of a 90° Pipe Bend Using Different CFD Solvers, OpenFOAM Journal 3, 49–65, https://doi.org/10.51560/ofj.v3.36 . 원 페이지 https://journal.openfoam.com/index.php/ofj/article/view/36 .

논문 페이지에 PDF, discussion forum, Case files 다운로드가 있다. Case files의 실제 URL https://journal.openfoam.com/index.php/ofj/article/view/36/82 는 이번 호출에서 캐시 오류; 파일 형식·크기·케이스 자체의 라이선스 및 원시 LDA 데이터 별도 다운로드: not found. 논문은 CC BY-SA 4.0. 케이스와 논문 라이선스가 같다고 가정하지 않는다. OpenFOAM 소프트웨어 자체의 GPL v3 이상은 별도 https://github.com/OpenFOAM/OpenFOAM-dev .

해당 형상에서 90° 벤드 하류 약 31D까지 LDA 속도 분포로 CFD를 평가했다. 논문은 약 10D 이내 RANS 적합성이 상대적으로 높았으나 그보다 먼 하류에서 hybrid LES/RANS가 개선됨을 보고한다. IDDES에서는 시간변동 입구가 중요했다. 논문 저자의 특정 조건 결과이며 모든 벤드에서 10D를 CFD 전환 임계치로 일반화하지 않는다. 출처 위 논문 URL.

검증 용도: 국소 평균 속도/비균일 분포, 난류모델 및 입구조건 민감도. K 하나를 맞춰도 후속 엘보 입력 분포가 정확하지 않을 수 있다. 정확한 실험 Re 및 표본 수와 CFD 격자·시간간격은 케이스 원본을 확보한 뒤 읽는다: 이번 확인 not found. 전체 배관망의 열/습도 검증에는 해당하지 않는다.

### 6.2 E06 — 공개 PIV 동영상

Chan Ching, Akshay Jain, Daniel Ewing (2019), Data for: Time-Resolved Refractive Indexed Matched PIV Measurements Inside and Downstream of a 90 degree Bend, Mendeley Data v1, https://doi.org/10.17632/t9s9m2zw9y.1 ; 다운로드 https://data.mendeley.com/datasets/t9s9m2zw9y/1 . 라이선스 CC BY-NC 3.0. 배포 설명은 재구성 순간 유동장의 동영상이며 실제 raw vector field, 크기, 프레임 주기, Re/곡률비 값은 해당 데이터 페이지에서 not found. 영상에 보이는 색을 역변환해 물리 정답지로 사용하지 않는다. 비상업 연구용 유동 시각 비교에는 가능하나 상용 탑재 허가가 확인되지 않았다.

추가 실험 후보: Joel Sundström, Mehdi Seddighi, Sofia Larsson 등이 참여한 2026년 Experimental Thermal and Fluid Science 175, 111751, https://doi.org/10.1016/j.expthermflusci.2026.111751 ; 서지 https://ltu.diva-portal.org/smash/record.jsf?pid=diva2%3A2054148 . 90° 벤드, D=45.6 mm, γ=R_pipe/R_curvature=0.3, Re=12800, 상류 50D/하류 25D, 물–글리세롤 굴절률 정합 PTV. 논문 PDF 4506 kB, CC BY. 전체 저자 및 원시 PTV 배열 라이선스/다운로드는 not found. 보조 문헌으로만 보유한다.

### 6.3 E08/D02 — OECD/NEA Vattenfall T-junction 블라인드 벤치마크

OECD Nuclear Energy Agency, Committee on Safety of Nuclear Installations (2011), Report of the OECD/NEA-Vattenfall T-Junction Benchmark exercise, NEA/CSNI/R(2011)5. 공식 PDF https://www.oecd-nea.org/upload/docs/application/pdf/2021-03/csni-r2011-5.pdf . 2008년 Vattenfall 시험을 토대로 독립 CFD 예측의 비교를 진행한 공식 보고서이다. 주관 길이 각 1070 mm·내경 140 mm, 수직 분기관 470 mm·내경 100 mm인 시험장치를 설명한다. 본문 그래프와 실험 조건/참가자 모델을 확인할 수 있다.

획득: 보고서 PDF와 형상/경계를 기록. 독립 raw LDA/PIV/온도 time series 및 메쉬/입력 케이스 일괄 ZIP의 공개 다운로드와 상용 재배포 권리는 not found. 보고서 자체는 공개이지만 관측 데이터 전체가 공개 라이선스인 것은 아니다. 확립: 이 벤치마크는 온도 혼합·비정상 열피로 관련 비교를 목적으로 한다. 해당 geometry의 평균 압손 K 표준을 제공한다는 확인: not found.

더 최근 dead-leg 연구: Kristian Angele, Richard Howard, Pascal Veber 등(2024), An NEA/OECD benchmark-experiment for the validation of CFD for mixing and thermal fatigue in T-junction dead leg flows, ETH Research Collection https://www.research-collection.ethz.ch/items/357c3799-32b4-4a8b-b7e5-50ee1901632c . 공개 PDF 7.75 MB, CC BY 4.0. 전체 저자·저널 권호·원시 배열 별도 링크는 이번 메타데이터 확인 범위에서 not found. 사각지대 분기에서 역류/혼합 현상을 시험하는 후보이며 현재 가열 건조관의 동일 형상 실측이라고 간주하지 않는다.

### 6.4 D03 — 10,000개 U-bend CFD 데이터와 재현 파이프라인

Jens Decke, Olaf Wünsch, Bernhard Sick (2023), Dataset of a parameterized U-bend flow for deep learning applications, Data in Brief 50, 109477. https://doi.org/10.1016/j.dib.2023.109477 . 데이터 https://doi.org/10.48662/daks-17 ; 저장소 https://daks.uni-kassel.de/entities/dataset/2201b83d-790e-4e47-bd97-bfb0bf83b167 ; 코드 https://github.com/ies-research/Dataset-of-a-parameterized-U-bend-flow-for-Deep-Learning-Applications ; 생성 컨테이너 https://hub.docker.com/r/jdecke/foamy

**공개 연구 데이터 규모**: 10,000개 형상/CFD 시뮬레이션, 28 설계변수, 5가지 2D 영상 해상도와 mesh-cell 값 및 설계 파라미터·목적값 표현. cfd_data.tar.gz 36.3 GB. 형상과 유동·열전달을 함께 포함한다. 데이터 및 공개 코드 README는 CC BY-NC 4.0으로 표시되어 있다. 원 OpenFOAM GPL 조건과 파생된 패키지 내 파일별 조건은 별도로 확인한다. 상용 재배포 허가: not found. 연구용 결과를 commercial engine의 자동 내장 모델로 배포하기 전에 권리를 확인해야 한다.

무엇을 검증하나: CFD surrogate가 설계 파라미터에서 압손·열 관련 출력 및 장으로 매핑하는 작업, mesh 데이터 처리, 형상 홀드아웃 및 비용 대비 오차. 무엇을 검증하지 못하나: 독립 실측 정확도, 원형관 엘보 쌍의 각도·간격 맵, 임의 3D 분기, 습공기 질량전달. CFD의 구체 Re·경계·난류모델·모든 목적값 정의 및 실패 형상 개수는 전문/생성 코드의 수치 재확인 전 not found. 저장소 설명과 논문 초록만으로 상관식 적용범위를 추정하지 않는다.

제안: 형상 family 단위로 train/validation/test 분리(같은 형상을 해상도만 바꾼 자료가 다른 split에 섞이지 않게 한다). 데이터가 36.3 GB라는 이유로 전체를 다운로드할 필요는 없으며, 실제 배포 파일 구조를 확인하고 작은 파라미터/목적값 부분을 먼저 읽을 수 있는지 판단한다. 원본 단일 tar이므로 부분 획득 가능성은 not found.

### 6.5 D04 — 열과도 U-bend 데이터

Alex Skillen (2019 데이터), 3D datasets for Thermal transients in a U-Bend, STFC eData, https://doi.org/10.5286/edata/732 ; 논문 https://doi.org/10.1016/j.ijheatmasstransfer.2019.119039 ; 상세 https://edata.stfc.ac.uk/items/32684c43-96f7-433b-be7a-4b0bba869796/full .

공개 라이선스 CC BY 4.0. 9개 VTU 파일, 정규화 시간 0,15,30,45,70의 유체/고체(모든 시각에 양쪽 파일이 있다고 가정하지 않음). 예 FLUID_t0.vtu 5.26 GB, FLUID_t15.vtu 6.06 GB, SOLID_t15.vtu 381.62 MB. 3D cell-centre에서 ensemble averaged 무차원 온도 T, 속도 V, Reynolds stress uu, uv 등을 제공한다. ParaView 등 VTK reader로 열람. 데이터 전체 바이트·시간의 물리 단위 변환 기준·전체 초기조건·논문 전체 저자/권호: not found. 원 논문의 정규화 정의를 확보하기 전 K/s로 환산하지 않는다.

적용: 열적 과도와 유동의 상호 의존성, 온도 장의 공간/시간 POD·고체 열 관성에 대한 수치 데이터 시험. 다섯 개 스냅샷의 평균장으로 빠른 비정상 고주파를 검증하지 않는다. 실측이 아니라 CFD/수치 참조 데이터 계열로 분류한다.

### 6.6 E09 — 상변화 시 현재 1D 모델을 중단해야 하는 별도 자료

A. Döß, M. Schubert, P. Wiedemann, E. Schleicher, U. Hampel (2021), Dataset for: Flow morphologies in straight and bent horizontal pipes, HZDR RODARE, DOI https://doi.org/10.14278/rodare.784 ; 직접 https://rodare.hzdr.de/record/784 . 24.4 GB, CC BY 4.0; DN50/DN200 직관·90° bend·S-bend의 wire-mesh 센서 gas volume fraction, overview.csv(136.5 kB), openvoid.m(1.3 kB). CSV는 세미콜론 구분 및 소수점 쉼표. 이 배포 형식은 파서 회귀 시험에도 좋다.

현재의 건조기체+수증기 단상 매질에는 gas/liquid 2상 void fraction을 습도비로 넣지 않는다. 응축·액적·액막이 실제 생기는 향후 모델에서만 물리 검증 후보로 전환한다. 손실계수와 관측 압력의 원시 paired 배열은 이 레코드에서 not found.

### 6.7 CFD map/ROM 평가를 위한 수치 정의

아래는 위 데이터 자산에 맞춘 프로젝트 제안이지 공개 데이터가 보편 임계값을 제공한다는 의미가 아니다.

각 단면에 면적 평균/질량유량 가중 평균을 따로 기록한다.
$$
\bar V_n=A^{-1}\int_A u_n\,dA,\quad
\overline p_{t,m}=\frac{\int_A \rho u_n p_t\,dA}{\int_A\rho u_n\,dA},\quad
K_{\rm map}=\frac{\overline p_{t,m,in}-\overline p_{t,m,out}-\Delta p_{\rm ref,f}}{q_{\rm ref}}.
$$
p_t[Pa], u_n[m/s], ρ[kg/m³], q_ref=ρ_ref V_ref²/2[Pa], Δp_ref,f[Pa]는 정의된 참조 직관 마찰. 역류 셀이 많은 단면에서는 유입/유출 분리 또는 적절한 에너지 flux 정의를 사용하고 0 분모를 금지한다. 시험자료의 정의와 일치시킨다.

상호작용 맵은 입력 x=(Re, ε/D, R1/D, R2/D, θ1,θ2,Ls/D,γ, inlet-profile descriptor, flow-ratio 등)이며 geometry family별 수치/실측 근거를 저장한다. POD/ROM에서는 
$$
\mathbf u(x,t)\approx\bar{\mathbf u}(x)+\sum_{j=1}^{r} a_j(t)\boldsymbol\phi_j(x)
$$
의 모드수 r과 독립 test 오차를 함께 기록한다. 기존 P02가 인용한 Rowley & Dawson (2017), Annual Review of Fluid Mechanics 49, 387–417, https://doi.org/10.1146/annurev-fluid-010816-060042 는 이 기법의 이론 출처다. 이번 추가 자산인 Ekat/Kassel/STFC로 모드나 응답면의 검증을 설계할 수 있다. 보존식 위반, 외삽, 난류모델 불확도, 수치 격자 오차가 목표 공정 오차를 초과하면 3D 또는 새로운 실험을 요구한다. 보편적인 Ls/D, swirl intensity, Dean number 절대 한계: not found. 근거 https://doi.org/10.51560/ofj.v3.36 ; https://doi.org/10.48662/daks-17 ; https://doi.org/10.5286/edata/732 .

## 7. FMI 상태복원과 시변 경계의 재현 자산

Modelica Association, Reference-FMUs https://github.com/modelica/Reference-FMUs . BSD-2-Clause, README에는 BouncingBall, Dahlquist, Feedthrough, Resource, Roberts, Stair, StateSpace, VanDerPol의 8개 hand-coded 모델이 소개되어 있다. release를 받거나 cmake -B build . / cmake --build build 로 빌드한다. 지원 플랫폼과 FMU state capability는 실제 modelDescription.xml을 읽어 확인한다. 전체 배포 크기 not found.

공개 cross-check https://github.com/modelica/fmi-cross-check 와 규칙 https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md 는 FMU, 입력 CSV, exporter reference CSV, 옵션/판정 규칙의 재현 구조를 제공한다. 저장소는 재정비 중 임시 archived 표시가 있고 일부 규칙이 바뀌었다. 각 vendor FMU 라이선스 및 배포 크기, 이 프로젝트의 현재 runtime에서의 호환성은 not found. reference CSV는 exporter 계산값으로 실험이 아니다.

적용 제안: 각 FMU에 get/set FMU state capability를 확인하고 지원 모델에만 다음 시험을 수행한다.
- 동일 입력, uninterrupted run vs checkpoint/restore/continue; 상태·출력·이벤트 순서 비교.
- 유량 반전 직전과 직후 checkpoint; 도중 입력 T,p,RH 램프와 밸브 변경.
- 통신 step을 여러 개로 줄이며 split-run 재현성·보존식 residual·결과 민감도 비교.
- 정규화나 hysteresis가 있다면 해당 내부 상태 복원 검사.
Reference-FMUs에서 통과해도 우리 배관/건조 FMU가 상태복원 가능하거나 실험과 일치한다고 주장할 수 없다. 본 시험은 I-level이다. 출처 위 Reference-FMUs, cross-check 및 Buildings FMI conversion validation https://simulationresearch.lbl.gov/modelica/releases/v12.1.1/help/Buildings_Fluid_FMI_Conversion_Validation.html .

## 8. 검증 자산 도입 계약 — 65/100 점수의 근거를 분리

### 8.1 데이터 및 실행 manifest

권장 필드(프로젝트 설계 제안):
- asset_id, source_url, DOI, author/year/venue, access_date, license, license_scope, allowed_use, redistribution_status;
- dataset_hash, version, original_file, page/table/row, extraction_method, extraction_uncertainty, raw_vs_digitized, empirical_vs_simulated;
- media, p_abs, T, RH, W, density, viscosity, diameter_inside, curvature_centerline, bend_angle, local_frame, signed_relative_plane_angle, spacing_definition, Ls_over_D, roughness, inlet_profile, tap_positions;
- measured_outputs, measured_unit, reference_velocity, Darcy_or_Fanning, pressure_static_or_total, friction_included, uncertainty, flow_direction, boundary_conditions;
- train_or_calibration_or_holdout, accepted_domain, extrapolation_status, solver/version/hash, input_hash, tolerance_version, result_hash.

CAD 그래프에는 elbow pose와 ordered ports를 유지한다. E01에서 최소 간격이 4D인 정의와 엔진의 CAD 간격이 다르면 match 실패로 처리한다. C01에서 K가 곡관 마찰 포함이면 별도 호 길이를 중복 집계하지 않는다. E03에서는 압력탭과 uncertainty를 복원한다. 출처: https://www.osti.gov/servlets/purl/471350 ; https://fluids.readthedocs.io/fluids.fittings.html ; https://doi.org/10.6028/NIST.TN.2342 .

### 8.2 검증 지표

실험 y_i, 예측 ŷ_i의 동일 조건 비교에서
$$
e_i=\hat y_i-y_i,\quad {\rm RMSE}=\sqrt{\frac1N\sum_i e_i^2},\quad
{\rm bias}=\frac1N\sum_i e_i .
$$
$$
E_{\rm rel}=\frac{\hat y-y}{|y|}\quad (|y|\ \text{충분히 클 때}),\qquad
z_i=\frac{\hat y_i-y_i}{\sqrt{u_{{\rm meas},i}^2+u_{{\rm pred},i}^2}} .
$$

N은 독립 관측 조건 수, RMSE 및 bias는 관측량과 동일 단위, z_i는 독립 불확도 가정에서 무차원이다. 반복/공통 보정으로 오차 상관이 있으면 공분산을 포함한다. U는 확장불확도이므로 coverage factor를 확인하여 표준불확도로 바꾼 후 비교한다. NIST TN 2342의 불확도 모델 https://doi.org/10.6028/NIST.TN.2342 . z-score 하나로 모델 승격하지 않는다. 0에 가까운 K나 역류는 절대 오차[Pa, kg/s]와 정규화 residual로 검사한다.

독립성 기준: 같은 handbook의 두 코드 재현은 C 1종, 동일 exporter FMU는 I, CFD surrogate 학습 자료는 D 학습, 별도 실측 E의 holdout만 독립 물리 정확도에 사용. 상수 물성과 동적 물성에 대해 paired input의 오차를 각각 기록한다.

### 8.3 실행 순서와 우선 합격 조건

아래 순서는 프로젝트 제안이며 모든 수치 허용오차는 사용 목적과 계측 예산이 정해진 후 승인해야 한다.

| 시험 ID | 입력/정답지 | 평가 | 승격 금지 사항 |
|---|---|---|---|
| P02-V01 | fluids Crane Example 7-36 | 양의 branch와 음의 run K의 방향 및 값, junction passivity | 코드 일치만으로 E 승격 금지 |
| P02-V02 | Buildings 직렬·병렬, FlowJunctionSteadyState | 압력·유량·혼합 T, zero flow 연속성 | 고정저항 tee를 상세 tee로 오인 금지 |
| P02-V03 | EPANET/WNTR INP, EXNET·D-Town | 질량/압력 residual, 벽시계 계산시간, 네트워크 파싱, 재현 | 수도망으로 습공기 입증 금지 |
| P02-V04 | Coffield 1997 Table I–III, 형상군별 분리 | 독립 합산 baseline vs R-map, Re/spacing별 bias, 부호 양쪽 | 4D–30D 밖 일반화 금지 |
| P02-V05 | NIST TN2342 A1–A4 | K와 Pa 차이, U 포함 오차 | NTS만으로 모든 관경 대표 금지 |
| P02-V06 | EPA PDA XLSX + 설명 | p–Q 경계 함수, 실측/모델 컬럼 분리 | 팬 곡선 대체 금지 |
| P02-V07 | CoolProp vs MSL·ASHRAE | 건공기/습공기 분모, T/p/W sweep, pressure drop sensitivity | 참조 모델 일치를 실측으로 승격 금지 |
| P02-V08 | Ekat 및 OECD/NEA | 속도장·혼합, RANS/hybrid model 비교 | CFD를 무조건 truth로 사용 금지 |
| P02-V09 | Kassel/STFC | 분리된 CFD test set의 K·열 및 ROM 재현 | NC 자료 상업 배포 금지 |
| P02-V10 | Reference-FMUs 및 Buildings FMI | 이벤트·checkpoint·restore·step | FMI 적합성을 물리 검증과 혼동 금지 |

목표 수치 정확도를 먼저 선언한다. 예를 들어 solver residual tolerance를 모델 물리 오차보다 훨씬 작게 만드는 것은 수치 오차 분리를 위한 관행/프로젝트 정책이며, 여기서 1%, 2%, 5% 등 특정 합격값을 출처의 권위로 부여하지 않는다. 승인할 수 있는 실험은 형상과 입력의 일치, 출처 재판독, 측정 불확도, calibration 미사용 여부가 확인된 subset에 한한다. 실험 정확도 승인 개수는 실제 실행과 판정 전까지 0으로 유지한다.

### 8.4 명시적 미발견·조사 한계

- Idelchik/Miller/Crane/ASHRAE 최신 상세 도표 원본을 모두 포함한 상용 재배포 가능 공개 기계가독 dataset: not found.
- Re 전 범위, 임의 relative plane angle·spacing, 3개 이상 인접 엘보, 다양한 직경/거칠기, 동일 압력 정의를 모두 아우르는 실측 표준: not found.
- 현대 제조사의 임의 원형·사각 덕트 분기 티, 전 유량비, 저 Re 및 모든 역류 조합, 공개 원시 측정파일/권리: not found.
- 실제 건조기 습공기 루프에서 동시 관측한 각 포트의 p, T, RH, 질량유량, 제품 잔류수분과 전체 CAD 원본: not found.
- 열전달/수분 확산·흡착까지 포함한 범용 3D 배관 CFD 전환 수치 또는 상수 물성 보편 임계치: not found.
- 모든 자료 실제 다운로드, 계수 추출, 테스트 실행, 라이선스 전문 법률 검토, 엔진에 이식/검증: 수행하지 않음.
- 일부 PDF의 screenshot 및 케이스 다운로드 접근 실패. 따라서 원문 OCR 숫자 및 데이터 파일은 수입 전에 원본 재검사 필요.

## 9. 우리 경우에 바뀌는 사항 → 출처

| 권고 | 뒷받침하는 직접 URL |
|---|---|
| 공간 엘보 간격/방향을 CAD 그래프 필수 속성으로 지정하고 105조건 원표를 확보하여 근접·장간격 보정을 별도 시험 | https://www.osti.gov/servlets/purl/471350 ; https://digital.library.unt.edu/ark:/67531/metadc715556/ |
| 단일 피팅 K 승인에 불확도와 탭 정의를 요구하고 저유량 작은 압손은 절대 오차도 보고 | https://doi.org/10.6028/NIST.TN.2342 ; https://doi.org/10.6028/NIST.TN.2294 |
| 단일 bend/tee 구현을 fluids로 교차 대조하고 음의 경로 K 및 전체 junction 에너지 검사를 분리 | https://fluids.readthedocs.io/fluids.fittings.html ; https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 ; https://doi.org/10.1299/jsmeb.39.489 |
| 네트워크 해법의 시험을 압력 의존 실제 경계 및 여러 규모 INP와 연결; 물과 가스의 수치 검증을 구별 | https://doi.org/10.23719/1526414 ; https://github.com/OpenWaterAnalytics/EPANET ; https://www.exeter.ac.uk/research/centres/cws/resources/benchmarks/ ; https://www.pandapipes.org/about/ |
| Modelica의 유량반전 및 FMI state를 고정된 실행 자산으로 회귀검증하고 고정저항 junction을 상세 티로 대체 | https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Fluid_FixedResistances_Validation.html ; https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.FittingsAndResistances.TeeJunctionVolumeLoss.html ; https://github.com/modelica/Reference-FMUs |
| CoolProp를 물성 비교 oracle로 도입, 기존 매질의 습도 생략과 단위 분모 검증 | https://coolprop.org/fluid_properties/HumidAir.html ; https://build.openmodelica.org/Documentation/Modelica%40master.Media.Air.MoistAir.dynamicViscosity.html ; https://doi.org/10.1080/10789669.2009.10390874 |
| CFD map/ROM은 Ekat·OECD 비교를 우선 사용하고 데이터 라이선스를 검토한 뒤 연구용 형상 데이터와 열과도 데이터로 별도 검증 | https://doi.org/10.51560/ofj.v3.36 ; https://www.oecd-nea.org/upload/docs/application/pdf/2021-03/csni-r2011-5.pdf ; https://doi.org/10.48662/daks-17 ; https://doi.org/10.5286/edata/732 |
| 독립 실험 정확도를 아직 승격하지 말고 실험·코드·CFD·인터페이스 판정을 개별 기록 | https://doi.org/10.6028/NIST.TN.2342 ; https://github.com/modelica/fmi-cross-check ; https://github.com/WaterFutures/WaterBenchmarkHub |
