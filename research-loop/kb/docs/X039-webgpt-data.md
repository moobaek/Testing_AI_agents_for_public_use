---
id: X039-webgpt-data
question_id: X039
domain: common-engine
source: webgpt-data
title: 수치 해의 격자·시간 수렴 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #16 — 실측값에 우연히 맞춘 모델과 수치 오차가 통제된 모델을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X039 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X039 연구 보고서 — 수치 수렴과 물리 실측 일치를 분리하기 위한 재사용 가능한 검증 자산

- 조사일: 2026-11-28.
- 시각: 공개 데이터, 정답이 있는 수학 시험, 실행 가능한 코드, 재현 패키지, 공개 비교·챌린지.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X039/webgpt.md (읽은 blob SHA: 19776d3241974374d9d52b86cae2a82236d34c2d). 그 보고서의 일반 V&V 논의, 자체 감쇠·Poisson 예제 및 NASA TMR 평판 사례는 반복하지 않는다. NASA seed 두 개는 요구에 따라 검증 계산기의 회귀 기준으로만 다시 사용한다.
- 범위: 집중정수 ODE/DAE, FMI ME/CS, 분포형 열·물질전달·유동·반응, 공개 실험 자료. 현재 엔진의 구현과 실험 원자료를 실행·감사한 것은 아니다. 현재 65/100 및 독립 실험 정확도 인정 없음은 의뢰문과 내부 감사에 따른 현황이지 외부 증거가 아니다.
- 표기: **확립** = 수학적 귀결 또는 공식 자산 명세에 명시된 사항. **보고** = 저자나 자료 제공자가 특정 조건에서 보고한 관측 결과. **제안** = 우리 프로젝트의 채택 후보. **not found** = 이번 조사에서 확인하지 못한 항목. 공개 열람과 재배포 권한은 구별한다. 데이터 크기는 확인 가능한 사례 수, 상태 수, 제출 수, 또는 배포 파일의 명시된 바이트 크기로 표시하며, 확인하지 않은 다운로드 용량은 추산하지 않는다.

## 0. 결론: 추가할 것은 물리 모형 목록이 아니라 외부 정답 라이브러리다

기존 보고서의 수렴 계산기를 구현할 때, 새로 발견한 가장 직접적인 공개 시험은 NIST PFHub Benchmark 7이다. 시험 자체가 공간과 시간을 따로 변화시키고 정확해에 대한 오차와 관측 차수를 제출하도록 설계되어 있다. 열·물질 확산의 경계 처리에는 NIST FiPy의 해석해 예제를, 집중정수 및 FMI에는 Modelica Association의 Reference FMUs와 Bari IVP 시험을 붙일 수 있다. 실측 비교는 별도로 IEA Annex 58의 Twin Houses처럼 실험 명세와 다운로드 가능한 측정 파일을 함께 제공하는 자료를 사용한다. 근거: https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ ; https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; https://github.com/modelica/Reference-FMUs ; https://archimede.dm.uniba.it/~testset/ ; https://doi.org/10.15129/94559779-e781-4318-8842-80a2b1201668 .

**제안:** 외부 자료를 등록할 때 다음 네 종류를 절대 하나의 PASS로 합치지 않는다.

| 종류 | 정답의 근거 | 대표 자산 | 입증 가능한 범위 |
|---|---|---|---|
| A: 수학 정답 | 정확해/제조해, 보존 항등식 | MASA, PFHub BM7, FiPy, Riemann book, Dahlquist | 방정식 구현 및 수치 차수 |
| B: 수치 기준 | 다른 코드의 고정밀 계산 또는 합의해 | Bari IVP, HAMSTAD 4개 합의 사례, FMI Cross-Check | 해당 문제에서 독립 계산과 일치; 기준해 오차 별도 필요 |
| C: 연결·재현 시험 | 실행 인터페이스, 입력·출력, 이벤트, 상태 | Reference FMUs, FMPy, FMI Cross-Check | 호출 순서·호환성·재현성; 수렴은 추가 실행으로 확인 |
| D: 물리 관측 | 실험에서 측정한 값과 조건 | Twin Houses, NASA NPARC backstep | 지정된 물리 조건·QoI의 타당성 평가; 수치 차수 아님 |

분류 근거: NASA Verification Assessment는 수학적 기준해와 실험 비교의 역할을 구별한다(https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html). HAMSTAD의 해석해/합의해 구분은 Hagentoft 등(2004, Journal of Thermal Envelope and Building Science, 27(4), 327–352), https://doi.org/10.1177/1097196304042436 ; FMI 시험의 기준 출력은 exporter 계산값이다(https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md).

## 1. 우선 획득할 자산 목록: 규모·이용조건·경계

다음 표에서 P0/P1/P2는 **제안 우선순위**다. 표에 포함한 공개 도구나 파일을 우리 엔진에 도입·빌드한 것은 아니다. 각 행의 세부 사항과 직접 출처는 뒤 절에 있다.

| ID / 우선순위 | 자산 / 획득 URL | 확인된 규모 | 라이선스·제한 | 검증할 것 / 검증하지 못할 것 |
|---|---|---|---|---|
| D01 P0 | NASA NPARC 튜토리얼 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html | VERIFY 3개 격자 예제 | 원본 Fortran 재배포 조건 not found | GCI 계산기 / 물리 solver 정확도 아님 |
| D02 P0 | pyGCS https://github.com/tomrobin-teschner/pyGCS | README 3격자 예제 및 다중 격자 사용법; 패키지 용량 not found | MIT | 독립 GCI 교차검산 / 수렴 가정 자동 증명 불가 |
| D03 P1 | MASA https://github.com/manufactured-solutions/MASA | 다차원 PDE군, 정확한 전체 시험 수 not found | LGPL-2.1 계열 표시; 개별 파일 확인 | 독립 MMS 생성 / 실험 정확도 아님 |
| D04 P0 | PFHub https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ | BM7 a/b/c, 사이트 8개 benchmark군; 전체 142 uploads 표기 스냅샷 | 플랫폼 NIST Software License; 개별 기여 자료 재배포 조건 별도 | 독립 공간/시간 정련과 work-precision / 실제 공정 물성 아님 |
| D05 P0 | FiPy https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html | 예제 50셀; 여러 확산·경계 시험 | NIST Terms of Use | 확산·경계·계면·가변 계수 / 실제 건조 곡선 아님 |
| D06 P0 | Reference FMUs https://github.com/modelica/Reference-FMUs | README 8개 대표 모델; 저장소 추가 폴더 존재 | BSD-2-Clause | FMI import, 이벤트, stiff/DAE, 일부 상태 기능 / 연결된 전체 물리 정확도 아님 |
| D07 P0 | FMPy https://github.com/CATIA-Systems/FMPy | FMI 1/2/3, ME/CS; 총 사례 수 not found | BSD-2-Clause | 동일 FMU 외부 실행 / 같은 FMU 내부 오차 독립 검증 아님 |
| D08 P1 | FMI Cross-Check https://github.com/modelica/fmi-cross-check | README의 검증 예시 1,530 FMU(현재 총수 아님) | Cross-Check 시험 목적 제한, 일반 OSS 아님 | 공급사 간 호환성 / 해석 정답·현재 FMI3 전체 범위 아님 |
| D09 P0 | Bari IVP https://archimede.dm.uniba.it/~testset/testsetivpsolvers/?page_id=26 | ODE 11, DAE 9, IDE 2 목록 | disclaimer; 명시적 일괄 OSS 라이선스 not found | stiff, 일관 초기조건, 수치 기준해 / 공정 반응 상수 입증 아님 |
| D10 P1 | SciMLBenchmarks https://github.com/SciML/SciMLBenchmarks.jl | 여러 ODE/DAE/PDE 등; 고정 총수·압축 용량 not found | MIT(자체 코드) | work-precision 및 실패 조건 비교 / 특정 사내 장치의 정확도 아님 |
| D11 P0 | Riemann book https://github.com/clawpack/riemann_book | 노트북, 정확 Riemann solver; 총 사례 수 not found | 코드 BSD-3-Clause, 본문 CC BY-NC-ND | 불연속 이송 및 수치 확산 / 건조기 난류 모델 검증 아님 |
| D12 P1 | HAMSTAD https://doi.org/10.1177/1097196304042436 | 5개 1D 사례(정확해 1, 합의해 4) | 논문 제한 접근, 파일 일괄 재사용 조건 not found | 열·공기·수분 전달 수치 비교 / 실측 정확도 아님 |
| D13 P2 | Twin Houses https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 ; https://doi.org/10.15129/94559779-e781-4318-8842-80a2b1201668 | ZIP 85.1 MB, 93.5 MB | CC BY 4.0 | 동적 열 전달과 측정 비교 / 진공·웨이퍼·다공질 건조 직접 검증 아님 |
| D14 P2 | NASA NPARC archive https://www.grc.nasa.gov/www/wind/valid/archive.html | 다수의 유동 사례, 사례별 tar·mesh; 총량 not found | 개별 데이터 권리 not found | 유동 기하·실험 프로파일 / 엘보 K의 직접 보정 아님 |
| D15 P1 | Sandia 2014 V&V Challenge https://doi.org/10.1115/1.4032498 | 문제 진술에 코드·데이터·truth model; 원자료 총량 not found | 원문 재사용 조건 not found | 불확실성/의사결정 시험 / 실제 공정 독립 실험 아님 |
| D16 P1 | 시간의존 경계 차수저하 재현 문제 https://doi.org/10.1007/978-3-030-39647-3_11 | 공개 논문 §2, Figs.1–3 | Open Access; 별도 실행 저장소·파일별 라이선스 not found | 고차 적분기 경계 처리 / 임의 CAD·모든 스킴 보증 아님 |

D01/D02는 계산기, D03/D04/D05/D09/D11/D16은 시험 방정식, D06/D07/D08은 실제 실행 경로, D12/D13/D14는 해 또는 실측 비교, D15는 평가 체계에 대한 증거다. 모두 서로 대체할 수 없다.

## 2. D01–D02: GCI 계산기 자체부터 외부 값으로 검증

### 2.1 NASA의 공개 정답표

NASA Glenn NPARC, Verification Assessment 및 Examining Spatial (Grid) Convergence: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html . 해당 페이지의 직접 재접속은 타임아웃했으나 NASA 원문 검색 색인 본문에서 VERIFY 출력, 사용법, 안전계수를 확인했다. 공개 자원 목록: https://www.grc.nasa.gov/www/wind/valid/resources.html .

원본은 verify.f90과 ASCII 입력 prD.do를 사용하는 프로그램으로 소개된다. 파일 원본 다운로드 및 실행은 not found(이번 조사에서는 성공하지 못함). 따라서 아래 수치는 원문에 인쇄된 값을 회귀 fixture로 등록하고, Fortran 소스를 입수하면 별도로 해시를 동결하여 교차 실행한다.

| 격자 대표 크기(상대 단위) | 출력 Q(튜토리얼의 값) |
|---:|---:|
| 1 | 0.970500 |
| 2 | 0.968540 |
| 4 | 0.961780 |

공식 출력: 관측 차수 1.78618479, 외삽 0.971300304, 미세 GCI 0.103080%, 다음 GCI 0.356244%, 점근 비 0.997980. 근거: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html .

기존 보고서와 중복을 최소화하되 회귀 입력·출력 계약에 필요한 식만 적는다. 미세→중간→조밀하지 않은 격자를 1,2,3이라 하고 일정한 비율 r=h2/h1=h3/h2>1, h [m 또는 상대 길이], Q [관심 출력 단위]라 한다.

$$
p_{\rm obs}=\frac{\ln\left|\frac{Q_3-Q_2}{Q_2-Q_1}\right|}{\ln r},\qquad
Q_{\rm ext}=Q_1+\frac{Q_1-Q_2}{r^{p_{\rm obs}}-1}.
$$

$$
GCI_{21}=100 F_s\frac{|Q_1-Q_2|}{|Q_1|(r^{p_{\rm obs}}-1)}\ [\%],\quad
U_{21}=F_s\frac{|Q_1-Q_2|}{r^{p_{\rm obs}}-1}\ [Q].
$$

NASA가 소개한 관행은 세 단계 이상 비교에 Fs=1.25, 두 단계에 3.0이다. 두 단계만으로 p를 관측할 수 없으므로 사전 지정된 차수의 근거가 필요하다. p>0, 단일 선도오차항, 정련 계열이 일관되고 점근 영역에 있다는 전제가 있다. Q1=0이면 절대 오차 U21을 쓴다. 부호가 교대하거나 차이가 0이면 절댓값 식만으로 합격을 판단할 수 없다. GCI는 엄밀한 확률 신뢰구간을 보증하지 않는다. 근거: NASA 위 튜토리얼; Celik, Ghia, Roache, Freitas, Coleman, Raad (2008), Journal of Fluids Engineering 130(7), 078001, https://doi.org/10.1115/1.2960953 .

**제안:** 0 분모, 동일 출력, 음의 차수, 교대 부호, 반올림 바닥, 불균일 r을 별도 회귀 사례로 만든다. NASA 정답에 맞는 것만으로 물리 solver나 차수 추정기의 모든 조건이 검증되는 것은 아니다.

### 2.2 pyGCS — 별도 구현의 교차 계산

획득: https://github.com/tomrobin-teschner/pyGCS ; https://pypi.org/project/pyGCS/ . MIT 라이선스는 저장소에서 확인했다. 설치 표기와 예제는 배포 버전별 확인이 필요하므로 우선 저장소를 특정 커밋으로 고정하여 로컬에서 설치한다. README에 정련 비율이 다른 3격자 예시, 직접 대표 길이 입력 및 3개 초과 격자 이용이 설명되어 있다.

| N [셀] | Q | r(해당 다음 격자와의 비) |
|---:|---:|---:|
| 18000 | 6.063 | 1.5 |
| 8000 | 5.972 | 약 1.3 |
| 4500 | 5.863 | N/A |

README에 제시된 2차원 동일 영역 예제의 출력은 p=1.53, 외삽 약 6.17, 미세 GCI 2.17%, 중간 4.11%, 점근 지표 1.015이다(표시 자리수). 출처: https://github.com/tomrobin-teschner/pyGCS . 실제 계산 문제의 물리량 단위는 예제에 명시되지 않으므로 not found. 이 값들은 우리 GCI 구현이 불균일 r을 처리하는지 테스트하는 외부 fixture다.

**한계·결함:** README 자체의 출력은 독립 해석해가 아니라 패키지 예상 결과다. 구현 결함 목록과 0/교대 부호에서의 모든 동작은 not found. 코드를 실행하지 않았으므로 검증 판정기의 최종 권위로 채택하지 않는다. 특히 격자 셀 수로 계산한 대표 길이는 벽면층이나 반응층의 해상도를 대표하지 못할 수 있다. NASA의 방향별 refinement 설명(https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html)을 따른다.

## 3. D03–D04: 외부 제조해 및 공개 차수 측정 체계

### 3.1 MASA: 피검 코드와 다른 경로에서 source 생성

Malaya, Estacio-Hiroms, Stogner, Schulz, Bauman, Carey, *MASA: a library for verification using manufactured and analytical solutions*, Engineering with Computers, 온라인 출판 2012, https://doi.org/10.1007/s00366-012-0267-9 . 저장소 https://github.com/manufactured-solutions/MASA ; 문서 http://manufactured-solutions.github.io/MASA/ . C++ 라이브러리, C·Python·Fortran90 인터페이스를 제공하며 열 방정식, Laplace, Euler, Navier–Stokes 등 방정식 군을 소개한다. GitHub의 라이선스 탐지는 LGPL-2.1이며 실제 선택 릴리스의 LICENSE/COPYING 및 개별 파일 조건을 확인해야 한다.

획득: 저장소의 src/tests/examples/tutorial, INSTALL과 빌드 명세를 특정 태그/커밋에서 확보한다. 전체 MMS 수, 배포 크기, 개별 알려진 미해결 버그의 확정 목록: not found. 별도 source term 구현을 우리 엔진 코드와 공유하지 않기 위해 라이브러리를 외부 기준 계산기로 호출하는 형태를 우선 권장한다. 라이선스 의무를 피할 수 있다는 뜻은 아니며 실제 결합·배포 방식 검토가 필요하다.

정의: $\mathcal L(u;\theta)$는 연속 미분 연산자, $\theta$는 동결된 합성 계수, $u_M$은 선택된 매끄러운 함수. $f_M=\mathcal L(u_M;\theta)$를 독립 생성하여 정답 $u_M$을 갖는 시험 방정식으로 만든다. 경계 및 초기조건도 $u_M$에서 평가한다. source 단위는 해당 방정식 각 항과 같다. 예를 들어 온도형 확산 방정식 $\partial_t T-\alpha\nabla^2 T=f_M$이면 $T$ [K], $\alpha$ [m²/s], $f_M$ [K/s]. 근거: MASA 위 논문/저장소. 실제 물성 계수 범위나 공정 적합성은 제조해에서 얻을 수 없다.

**제안:** 솔버에 시험 전용 source 주입 경로를 만들되 일반 생산 경로의 면 역할, flux assembly, 시간 적분, 포트, 상태 저장은 그대로 실행한다. 따로 작성한 장난감 solver에 대한 PASS를 실제 production adapter의 PASS로 전이하지 않는다. 다차원·혼합 경계·표면 반응열 등은 MASA의 기존 문제와 방정식이 일치하는 경우에만 재사용하고, 불일치하면 새 MMS와 독립 도함수 검산이 필요하다.

### 3.2 PFHub Benchmark 7 — 독립 정련의 가장 직접적인 공개 프로토콜

Wheeler, Keller, DeWitt, Jokisaari, Schwen, Guyer, Aagesen, Heinonen, Tonks, Voorhees, Warren (2019), *PFHub: The Phase-Field Community Hub*, Journal of Open Research Software 7(1), 29, https://doi.org/10.5334/jors.276 ; NIST 공식 기록 https://www.nist.gov/publications/pfhub-phase-field-community-hub ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10938819/ . 명세 https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ ; Notebook 링크 https://github.com/usnistgov/pfhub/raw/master/benchmarks/benchmark7.ipynb ; 결과 https://pages.nist.gov/pfhub/simulations/ ; 버전표 https://pages.nist.gov/pfhub/benchmarks/table/ .

자료 규모는 현재 보이는 명세군 8개, BM7 세 부분(a/b/c), 전체 결과 사이트에 표시된 142개 제출(모든 benchmark 합계)이다. 전체 용량 및 BM7만의 검증된 수렴 곡선 원자료 수는 not found. 플랫폼 재현 패키지 v0.1(2019-03-13)은 https://doi.org/10.5281/zenodo.2592705 및 https://github.com/usnistgov/pfhub/tree/v0.1 이며 논문은 NIST Software License로 명시한다. 개별 외부 기여자의 데이터·노트북 권리가 전부 동일하다고 가정하지 않는다. 원 GitHub 저장소 https://github.com/usnistgov/pfhub 는 읽기 전용 archive 표시가 있으므로 URL 가용성과 버전을 고정한다.

BM7 식(아래는 공개 명세의 수학적 표기):

$$
\partial_t\eta=\kappa\nabla^2\eta-4\eta(\eta-1)(\eta-\tfrac12)+S(x,y,t),
$$

$$
\eta_M=\tfrac12\left[1-\tanh\left(\frac{y-a(x,t)}{\sqrt{2\kappa}}\right)\right],
\quad a(x,t)=\tfrac14+A_1t\sin(B_1x)+A_2\sin(B_2x+C_2t).
$$

여기서 $\eta$는 무차원 order parameter, $\kappa$는 명세의 gradient 계수, $S=\partial_t\eta_M-\kappa\nabla^2\eta_M+4\eta_M(\eta_M-1)(\eta_M-\frac12)$이다. 좌표와 시간은 이 벤치마크에서 지정하는 정규화 단위로 취급한다. 실제 공정 SI 단위 물성으로 바꾸려면 스케일 정의가 필요하다. 무차원화 전 물리 계수 범위는 not found. 공개 명세 Appendix는 CAS 기반 source 생성 및 다운로드 자료를 제공한다. 출처: https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ .

| 부분 | 지정된 입력·규모 | 출력 / 수치 목적 |
|---|---|---|
| a | 영역 [0,1]×[0,0.5], 종료 시간 8; κ=0.0004, A1=0.0075, B1=8π, A2=0.03, B2=22π, C2=0.0625π | 공간 h와 고정 Δt 각각에 대해 L2 오차 및 차수 |
| b | κ=1.5625×10^-6(1/256) | 얇아진 계면에서 오차-비용 비교 |
| c | b의 κ 유지, C2=0.5 | 더 빠른 시간 변동에서 적분 성능 비교 |

공간 x 경계는 periodic, y 경계는 명세상 고정값 1/0, 초기값은 제조해이다. 명세의 상수는 합성 시험 조건이지 측정된 재료 물성이 아니다. 출처: https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ .

공개 제출 지표:

$$
E_2=\left(\sum_{i,j}(\eta_{ij}(8)-\eta_M(x_i,y_j,8))^2\Delta x\Delta y\right)^{1/2},\quad
\log E_2=p\log R+b.
$$

$R$은 해당 축의 대표 해상도(공간 h 또는 시간 Δt), $p$는 무차원 회귀 기울기다. E2는 영역 면적으로 나누지 않은 노름이다. 다른 코드의 RMS 값과 비교할 때 $\mathrm{RMS}=E_2/\sqrt{|\Omega|}$로 같은 정의에 맞춘다. 원문은 공간 sweep에서 시간 오차가 충분히 작아야 하고, 시간 sweep에서 공간 오차가 충분히 작아야 한다고 명시한다. 각 축에서 E2가 [10^-4,5×10^-3]에 있는 3점 이상을 요구하고 CSV 또는 JSON으로 저장한다. 이 범위는 BM7의 비교용 구간이며 우리 공장 온도·수분 허용 오차로 사용할 수 없다. 명세는 차수의 편차가 ±0.2 이상일 수도 있다고 설명하며 이 값은 보편 PASS 임계치가 아니다. 비균일 격자는 세밀한 영역의 면적 제곱근, 연속 분포의 비정규 격자는 가장 작은 5% 요소의 면적 제곱근 평균을 제안한다. 출처: https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ .

비용 제출식(명세 b/c): $W=t_{\rm wall} n_{\rm core} f_{\rm core}/(2\ {\rm GHz})$ [정규화 core·s]; 별도로 wall time [s], 메모리, 오차를 보고한다. 출처 동일. 정확도가 서로 다른 실행의 시간만 비교하면 안 된다는 점을 우리 setpoint 후보 탐색 성능 시험에 그대로 적용한다.

**확인된 제한 및 잠재적인 오차 바닥:** 공식 명세에는 y=0,0.5에서 각각 1,0을 적용한다고 되어 있으나 tanh 제조해는 유한 좌표에서 수학적으로 정확히 1 또는 0이 아니다. 위 식과 a의 진폭을 이용하면 a가 [0.16,0.34] 안에 있으므로 a 부분의 경계 차이는 최대 약 $[1-\tanh(0.16/\sqrt{0.0008})]/2=1.22\times10^{-5}$ 이하다(직접 유도한 상계이며 실제 최댓값 측정 아님). 따라서 매우 작은 오차를 주장할 때 이 경계 불일치를 확인해야 한다. 원 명세 결과 제출은 원 조건으로 유지하고, 별도로 제조해의 정확한 경계값을 적용한 변형 시험을 분리 등록한다. 원문에서 이 바닥의 실측/계산 보고는 not found. 또한 다른 제출자가 사용하는 mesh/solver 설정과 실제 정확도는 동일하지 않으므로 제출 다수의 합의가 정확해를 대체하지 않는다. 근거: https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ .

**우리의 적용:** P0에서 a의 공간·시간 오차 CSV 생성기를 먼저 구현하고, 실제 엔진이 해당 반응확산 방정식과 BC를 지원할 때 실행한다. 현재 균일 표면 반응 모형이 Allen–Cahn과 동일하지 않다면 BM7을 해당 반응 법칙의 검증 통과로 등록하지 않고, 공통 이산화·source·경계 구현에 대한 별도 시험으로 사용한다. PFHub BM3(열 결합), BM5(Stokes), BM6(전기 확산)은 관련 모형이 구현되면 P1/P2 후보로 검토한다. 명세 목록: https://pages.nist.gov/pfhub/benchmarks/ .

## 4. D05: NIST FiPy — 공통 확산 연산자, 경계 및 가변 계수의 시험

Guyer, Wheeler, Warren (2009), *FiPy: Partial Differential Equations with Python*, Computing in Science & Engineering 11(3), 6–15, https://doi.org/10.1109/MCSE.2009.52 . 공식 문서 https://pages.nist.gov/fipy/en/stable/ ; 실행 예제 https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; 확산 예제 목록 https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.html ; 라이선스 https://pages.nist.gov/fipy/en/stable/LICENSE.html .

NIST 직원 작성 소프트웨어는 미국 내 저작권 보호 대상이 아니며, NIST가 권리를 보유하는 범위에서 해외를 포함한 사용·수정·재배포 허락이 명시되어 있다. 고지 및 면책 유지 조건이 있다. 외부 패키지의 라이선스는 별도다. Python FV 솔버이고 예제를 소스 루트에서 python examples/diffusion/mesh1D.py로 실행할 수 있다. 예제에는 50셀, dx=1, D=1 등의 정규화된 수학 입력이 명시되어 있다. 예제 전체 수·설치 용량 not found. 위 URL 참조.

### 4.1 바로 재사용할 시험 목록

| 시험 | 방정식 및 명세 | 원 예제의 회귀 기준/제약 | 우리 엔진에서 확인할 사항 |
|---|---|---|---|
| F1 확산 | $\partial_t\phi=D\partial_{xx}\phi$, 초기에 0, 좌측 1·우측 0 | 반무한 근사 $\phi=1-\mathrm{erf}(x/(2\sqrt{Dt}))$; 예제 explicit atol 7e-4, implicit atol 2e-2 | 시간·공간 정련, BC 방향, 반무한 근사의 오차 분리 |
| F2 정상 | $D\partial_{xx}\phi=0$ | 직선해, atol/rtol 1e-10 | Dirichlet face assignment 및 정상 solver |
| F3 가변 계수 | $\partial_x(D(x)\partial_x\phi)=0$ | D=1/0.1/1, 경계가 지정된 piecewise 선형해, atol/rtol 1e-8 | 계면 flux 연속, 조화/정확 transmissibility |
| F4 비선형 | $D(\phi)=D_0(1-\phi)$, D0=1 | 정상 $\phi=1-\sqrt{x/L}$, 예제 atol 0.1; 경계에서 퇴화 | 비선형 반복 및 경계 특이성 |
| F5 시간변화 BC | 좌측 $(1+\sin t)/2$, 우측 0 | 예제 dt=0.1; 이 경우 원문 정확 시간해 not found | 동적 공급, 입력 신호 처리 및 시간 정련 |
| F6 무유속 | 초기 국소 농도 패치, 전체 flux=0 | 정상 평균 0.2, 예제 atol 1e-5 | 질량 보존 및 nullspace/초기 상태 |

출처(각 시험의 수치와 식): https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html . 원문 allclose 기준은 단일 예제용 통과 조건이지 convergence-order 인증이나 공장 물리 오차 기준이 아니다. D, L, t 등 원 예제의 정규화 입력에는 실제 재료 SI 범위가 부여되어 있지 않다. SI로 대응시 $\phi$는 농도·무차원 분율 등 정의에 따르고, $D$ [m²/s], x,L [m], t [s]이다.

명시적 균일 1D 확산에 대해 $D\Delta t/h^2\le 1/2$의 안정성 조건이 소개된다. FiPy는 여기에 0.9를 곱한 시간 간격을 예제로 선택한다. 이 조건은 해당 explicit stencil에 대한 것이지 모든 비정규·비선형 문제의 CFL 조건이 아니다. 따라서 공간 정련을 할 때 작은 Δt가 안정성을 위반하지 않도록 먼저 고정하거나 정상 문제를 사용한다. 출처 동일.

### 4.2 실측 없이 잡아낼 수 있는 물리식 구현 오류

FiPy 예제는 서로 다른 두 식을 직접 구별한다. 일정 밀도/비열일 때 다음 열 방정식은 확산형으로 변환할 수 있지만, 공간·시간 가변 물성에서 기계적으로 $\alpha=k/(\rho c_p)$를 diffusion flux 계수로 대체하면 원래 보존법칙과 달라질 수 있다.

$$
\partial_t(\rho c_p T)=\nabla\cdot(k\nabla T).
$$

이 식은 FiPy 예제의 열 저장 모델 표기다. 일반 가변 비열의 물리적 에너지 저장은 내부에너지/엔탈피 관계를 별도로 정의해야 한다. $k$ [W/(m·K)], $\rho$ [kg/m³], $c_p$ [J/(kg·K)], $T$ [K]. 예제는 공간 가변 $\rho c_p=1,10,1$, 일정 k=1로 두면 정상해가 선형인데, 잘못된 확산계수 대체는 꺾인 해를 얻는 것을 보여 준다. 동일하게 수렴하더라도 잘못된 연속 방정식에 수렴할 수 있다는 중요한 음성시험이다. 출처: https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html .

FiPy 문서는 mesh가 심하게 비직교적이거나 non-conjunctional이면 해의 정확도가 저하될 수 있다고 명시한다(https://pages.nist.gov/fipy/en/latest/USAGE.html). 이것은 CAD에서 자동 생성한 임의 3D mesh에 곧바로 같은 차수를 가정하면 안 된다는 이유다. F4의 $\phi=1-\sqrt{x/L}$는 x=0에서 미분이 무한해지고 D=0이 되는 경계의 예다(직접 미분에 의한 귀결). 이 경우 매끄러운 MMS에서의 명목 차수와 같은 값을 요구하는 것은 부적절할 수 있다. 정확한 관측 차수는 원 FiPy 예제에서 not found. 계면 시험의 mesh family도 물리 계면을 옮기거나 서로 다른 모델을 이산화해서는 안 된다.

**제안:** F1의 반무한 해는 유한 오른쪽 경계가 영향을 주기 전에만 사용한다. 공간 정련 중 정확한 해의 근사 자체가 바닥을 만들면 유한 영역의 정확한 급수해 또는 새 MMS로 바꿔 별도 ID를 부여한다. 알려진 단일 allclose 결과와 관측 차수를 구분한다. F3는 고정된 계면 좌표에 일관되게 맞춘 격자군, 별도의 비정렬 격자군을 운영하여 계면 처리 오류를 검출한다.

## 5. D06–D08: FMI/Modelica 연결 경로의 외부 검증

### 5.1 Reference FMUs

Modelica Association 공식 코드 https://github.com/modelica/Reference-FMUs ; release https://github.com/modelica/Reference-FMUs/releases ; 구현자 가이드 https://modelica.github.io/fmi-guides/main/fmi-guide/ . 수작업 작성된 C FMU와 예제, 모델 설명 XML을 제공한다. BSD-2-Clause. README의 대표 목록은 8개이며 저장소에는 추가 폴더도 있으므로 8을 현재 완전한 릴리스 수로 해석하지 않는다. 플랫폼별 패키지 용량, 실제 선택 릴리스의 지원 capability matrix는 not found(입수 시 modelDescription.xml 검사 필요).

획득: 릴리스 다운로드 또는 저장소 고정 후 다음 명령으로 빌드한다(공식 README):

~~~sh
cmake -B build .
cmake --build build
~~~

빌드 결과 경로는 build/fmus/. 출처 https://github.com/modelica/Reference-FMUs .

| 모델 | 제공 목적 | 우리 시스템에서 만들 독립 시험 |
|---|---|---|
| Dahlquist | scalar test equation | 해석 지수해, 실제 내부/외부 적분 시간 정련 |
| VanDerPol | 비선형 진동 | stiffness 조건·허용오차·기준해 비교 |
| Roberts | differential-algebraic equations | 반응 보존과 algebraic constraint, 초기화 |
| BouncingBall | state events | 이벤트 전후 상태와 이벤트 시각, checkpoint/replay |
| Stair | time events | 경계 신호 전환 및 고정 시간 사건 |
| Feedthrough | variable types | 값/단위/입출력 연결 및 직접전달 |
| StateSpace | 배열·structural parameters | 구조 변경, 배열 및 포트 인덱싱 |
| Resource | 파일 읽기 | 외부 물성 및 입력 파일 의존성의 재현 |

출처: https://github.com/modelica/Reference-FMUs . 마지막 열은 프로젝트 제안이며 모든 FMU가 모든 get/set-state 기능을 지원한다는 뜻이 아니다.

Dahlquist의 일반 수학 시험은 $\dot y=\lambda y$, $y(t)=y_0e^{\lambda t}$이다. t [s], λ [s^-1], y 단위는 모델 정의에 의존한다. 실제 Reference FMU의 소스 기본 λ, 정확 출력 CSV, 빌드 버전별 차이는 이번 조사에서 원 파일 직접 열람에 실패했으므로 not found; 모델 설명과 소스를 열어서 그 값을 사용한다. 내부적분이 고정된 CS FMU와 importer 적분 ME 모델을 혼동하지 않는다. 실제 FMU에 이벤트 관련 부정확성이나 state serialize 기능의 미지원이 있을 수 있으며, 검증에 사용한 capability와 API 결과를 기록한다. FMI 구현자 가이드: https://modelica.github.io/fmi-guides/main/fmi-guide/ .

### 5.2 FMPy — 독립 실행 도구

Dassault Systèmes FMPy 문서 https://github.com/CATIA-Systems/FMPy/blob/main/docs/index.md ; 코드 https://github.com/CATIA-Systems/FMPy ; 튜토리얼 https://github.com/CATIA-Systems/FMPy/blob/main/docs/tutorial.md . BSD-2-Clause. FMI 1.0/2.0/3.0, CS/ME, Windows/Linux/macOS를 지원한다고 명시한다. 설치와 실행의 최소 단위:

~~~sh
python -m pip install fmpy
fmpy info model.fmu
fmpy simulate model.fmu
~~~

고정 버전을 사용하고 FMU의 바이너리 플랫폼이 실행 환경과 맞는지 확인한다. 전체 라이브러리/시험 크기와 이번 조사에서 재현한 특정 버그: not found. FMPy와 우리 importer에서 같은 FMU, 동일한 입력 시간표, start/stop 시간, 통신 간격, output times, 초기화 값을 사용한다. 비교는 두 실행기의 동등성만 확인한다. FMU 내부 구현을 두 실행기가 함께 재사용하므로 같은 모델 버그를 공유할 수 있다. 이 한계를 이유로 Dahlquist 정확해 및 독립 ODE 시험도 결합한다.

### 5.3 FMI Cross-Check — 공개지만 오픈소스라고 부르면 안 되는 자료

공식 저장소 https://github.com/modelica/fmi-cross-check ; 규칙 https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md ; 라이선스 https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt . 2022-02-10 archive 표시. README의 repository validator 예제에는 1,530 FMU 검증이라고 인쇄돼 있으나 현재의 실제 수 또는 통과 수는 not found.

**확립(라이선스):** FMU는 FMI Cross-Check 시험에 사용하도록 제공되며 그 목적의 simulation은 허용된다. 추가 권리는 통상 공급사가 보유한다. 개별 폴더와 FMU 문서에 다른 조건이 있을 수 있다. 따라서 우리 제품에 FMU를 번들하거나 재배포할 수 있는 일반 OSS 라이선스로 취급하지 않는다. 별도 자체 검증으로의 사용이 해당 시험 허락에 해당하는지 불명확하면 권리 확인 후 진행한다.

파일 구조: fmus/FMI_Version/FMI_Type/Platform/Tool_ID/Tool_Version/Model_Name 아래 .fmu, _ref.csv, _ref.opt, 선택적 _in.csv, README. _ref.csv는 공급사 계산 결과, _ref.opt는 시간/step/tolerance 조건. 규칙은 참조 CSV의 주요 변수를 최대 10개로 제한하도록 권고하고, importer 출력 CSV 요구를 폐지해 결과 디렉터리에는 passed/failed/rejected 등의 표시만 남을 수 있다. 일부 항목은 .nofmu로 실제 바이너리가 없을 수 있다. 출처 위 규칙. 이것이 공개 비교의 결함이자 제약이다: 상태 표시만으로 정련 오차를 재계산할 수 없고, 기준값도 해석해가 아니며, FMI3 coverage를 이 오래된 자료에 기대할 수 없다.

**제안:** 실제 FMU를 가져올 때 파일별 권리, 플랫폼, 정확 입력 및 기준 CSV가 있는 사례만 목록화한다. 옛 데이터에서 importer 성공률을 우리 수치 수렴 합격률로 사용하지 않는다. Reference FMUs의 동일 API 호출 순서와 save/restore 검사를 먼저 통과해야 하고, 별도 CS 결합 시험은 통신 간격 H, 내부 적분 tolerance, 출력 간격을 각각 기록해야 한다. FMI 구현자 가이드는 여러 연결된 FMU의 대수 루프 등 복잡한 시험을 추가로 권고한다(https://modelica.github.io/fmi-guides/main/fmi-guide/).

## 6. D09–D10: 집중정수 stiff/DAE 및 오차-비용 벤치마크

### 6.1 Bari IVP Test Set — 실제 반응 solver의 독립 수학 입력

Lioen, de Swart (1998), CWI report MAS-R9832, https://ir.cwi.nl/pub/4619/ ; Mazzia, Iavernaro (2003), *Test Set for Initial Value Problem Solvers*, release 2.2, https://archimede.dm.uniba.it/~testset/CWI_reports/testset2003r22.pdf ; 현재 기관 사이트 https://archimede.dm.uniba.it/~testset/ ; 문제 목록 https://archimede.dm.uniba.it/~testset/testsetivpsolvers/?page_id=26 ; solver 목록 https://archimede.dm.uniba.it/~testset/testsetivpsolvers/?page_id=30 .

문제 목록의 ODE 11개, DAE 9개, IDE 2개를 집계했다. 원 문제의 Fortran 코드, 계산 결과 및 work-precision diagram에 대한 링크가 있다고 명시한다. 사이트는 disclaimer를 요구한다. 전 자료에 공통 적용되는 재배포·수정 라이선스와 압축 크기 not found. 2003년판 기술보고서에 제시된 파일 및 식을 우선 확인하고 현대 홈페이지의 문제 분류나 버전이 동일한지 검사한다. 문제 페이지의 직접 접속은 cache miss였으며 기관의 검색 색인에서 목록과 설명을 읽었다. PDF에서 ROBER 섹션의 수식이 검색 본문으로 확인되었지만 PDF 자체를 내려받거나 실행하지는 않았다.

ROBER(원 Robertson, 1966) 문제는 3개 반응종의 강직한 비선형 ODE이며 Bari 설명에 다음 상수가 명시된다.

$$
\begin{aligned}
\dot y_1&=-k_1 y_1+k_3 y_2y_3,\\
\dot y_2&= k_1y_1-k_2y_2^2-k_3y_2y_3,\\
\dot y_3&=k_2y_2^2,\quad (y_1,y_2,y_3)(0)=(1,0,0),\\
k_1&=0.04,\quad k_2=3\times10^7,\quad k_3=10^4.
\end{aligned}
$$

$y_i$가 농도 [mol/m³]이고 t [s]라는 SI 규약을 택하면 k1 [s^-1], k2,k3 [m³/(mol·s)]; 원 시험의 농도 단위 및 재료 실측 범위는 not found이며 정규화된 숫자 그대로 실행하는 것을 기본으로 한다. 식을 더하면 $\dot y_1+\dot y_2+\dot y_3=0$, 따라서 합은 1이다(직접 대수적 귀결). 정확해 대신 수치 기준해 및 보존을 따로 평가한다. 기준해의 종단 값·불확실성은 이번 조사에서 직접 확보하지 못했으므로 not found; 반드시 배포 파일을 확보해 검산 후 동결한다. 출처: https://archimede.dm.uniba.it/~testset/CWI_reports/testset2003r22.pdf (Problem ROBER, §10.2–10.3).

추천 시험: HIRES/Pollution/ROBER는 stiff 반응; Van der Pol은 비선형; Water tube system과 Chemical Akzo Nobel은 DAE; 나머지는 적용 범위를 확인한 후 선정한다. 홈페이지의 work-precision 자료는 계산 기기·컴파일러·입력 설정에 따라 결과가 달라질 수 있음을 스스로 경고한다(https://archimede.dm.uniba.it/~testset/testsetivpsolvers/?page_id=26). 따라서 오래된 CPU 초를 현재 속도 목표로 복사하지 않는다.

### 6.2 SciMLBenchmarks — 재현 패키지와 실패를 함께 기록하는 사례

코드 https://github.com/SciML/SciMLBenchmarks.jl ; MIT https://github.com/SciML/SciMLBenchmarks.jl/blob/master/LICENSE.md ; 출력 https://docs.sciml.ai/SciMLBenchmarksOutput/stable/ ; 도구 문서 https://docs.sciml.ai/DiffEqDevDocs/stable/alg_dev/benchmarks/ ; 버전 https://github.com/SciML/SciMLBenchmarks.jl/releases .

소스·notebook·출력과 실행 환경을 함께 관리하며 여러 방법의 work-precision 곡선을 생성한다. 저장소에 여러 문제군이 있고 변동하는 전체 사례 수와 다운로드 용량은 not found. 라이선스는 해당 저장소의 자체 코드 기준이며 의존 라이브러리·외부 데이터의 조건을 다시 확인한다.

개발 문서의 WorkPrecision 예시는 허용오차 $10^{-3}$부터 $10^{-10}$까지의 sweep이다. 이는 solver tolerance 입력이지 실제 global error가 아니다. 기준 근사해 appxsol 또는 정확해를 사용하고 종단/시간구간 norm을 구분한다. 출처 위 개발 문서. **보고**: 저장소 README의 특정 stiff ODE 시험 요약은 고정 step 방식에서 Newton divergence가 나타났고, ARKODE 등은 설정에 민감했다고 설명한다. 모든 고정 step 스킴이 원리적으로 실패한다는 정리는 아니다. 릴리스 v0.2.1 변경 이력에는 SpringBlock의 상태 순서 수정 및 일부 PDE 출력/검증 변경이 명시되어 있다. 이는 benchmark 자체도 버전 및 오류가 있다는 실제 사례이며, 현재 모든 수정 검증 상태를 이번 조사에서 실행하지는 않았다. 출처: https://github.com/SciML/SciMLBenchmarks.jl ; https://github.com/SciML/SciMLBenchmarks.jl/releases .

**제안:** 자신의 실행기에서 종단 오차, 전체 시간열 오차, 상태별 conservation residual, accepted/rejected steps, Newton iterations, 실패 이유, wall time을 함께 생성한다. 실제 해석해가 없으면 독립 적분기 두 개 및 더 엄격한 tolerance로 기준해 불확실성을 확인한다. tolerance sweep으로 고정 Δt의 차수를 추정하지 않는다. 소요 시간 비교를 하려면 같은 정확도와 동일 장치에서 실행한다.

## 7. D11/D16: 불연속 및 시간 의존 경계에서 차수 판정을 시험하기

### 7.1 Riemann book: 실행 가능한 불연속 기준해

Ketcheson, LeVeque, del Razo (2020), *Riemann Problems and Jupyter Solutions: Theory and Approximate Solvers for Hyperbolic PDEs*, SIAM, https://doi.org/10.1137/1.9781611976212 . 코드 및 노트북 https://github.com/clawpack/riemann_book ; 코드 BSD-3-Clause, 노트북 본문 CC BY-NC-ND(상업적·변형 이용을 허용하는 OSS 코드 라이선스와 다름). Advection.ipynb 등과 exact_solvers 디렉터리를 다운로드·실행하는 방식이다. 전체 문제 수/용량 및 확인된 코드 결함 목록 not found. 실행 환경 및 해당 예제 경계를 별도로 고정한다.

공개 시험의 스칼라 이송식은 $\partial_t u+a\partial_x u=0$, 일정 속도 a [m/s]에서 $u(x,t)=u_0(x-at)$. 유동의 실제 난류나 확산이 없는 순수 이송 문제다. 아래는 이 식에 근거해 **이번 조사에서 직접 설계하고 실행한** 작은 회귀 시험이며 외부 노트북의 측정 결과를 인용한 것이 아니다. 엔진에서 급격한 inlet 습도·농도 공급이 변화할 때 수치확산이 물리확산으로 오인되는 것을 방지한다.

- 영역 [0,1) [m], periodic 경계, a=1 m/s, $u=1$ on [0.25,0.5)이고 나머지는 0(무차원).
- $t_f=0.25$ s, h=1/N, CFL $\nu=a\Delta t/h=0.5$, Δt=h/2 [s].
- 첫 번째 upwind $u_i^{n+1}=(1-\nu)u_i^n+\nu u_{i-1}^n$.
- 모든 N은 4의 배수이므로 정확 계단이 셀 경계에 정렬된다. 정확 셀 평균은 초기 배열을 N/4만큼 회전한 것.
- $E_1=h\sum_i|u_i-u_i^*|$ [m], $E_\infty=\max_i|u_i-u_i^*|$ [무차원]. 영역 길이 1 m에서 정규화하면 E1의 수치는 동일.

직접 NumPy로 계산한 결과(외부 데이터 아님):

| N | h [m] | E1 | E∞ | p1=log2(E1_coarse/E1_fine) |
|---:|---:|---:|---:|---:|
| 80 | 0.0125 | 0.06268534381 | 0.43731465619 | — |
| 160 | 0.00625 | 0.04446393939 | 0.45553606061 | 0.495492 |
| 320 | 0.003125 | 0.03148991539 | 0.46851008461 | 0.497746 |
| 640 | 0.0015625 | 0.02228413520 | 0.47771586480 | 0.498873 |
| 1280 | 0.00078125 | 0.01576341948 | 0.48423658052 | 0.499436 |

재현 코드(본 보고서에서 작성한 독립 예제):

~~~python
import numpy as np

prev = None
for n in [80, 160, 320, 640, 1280]:
    h = 1/n
    x = (np.arange(n)+0.5)*h
    u = ((x >= 0.25) & (x < 0.5)).astype(float)
    exact = np.roll(u.copy(), n//4)
    for _ in range(n//2):
        u = 0.5*u + 0.5*np.roll(u, 1)
    e1 = h*np.abs(u-exact).sum()
    einf = np.abs(u-exact).max()
    p = None if prev is None else np.log2(prev/e1)
    print(n, h, e1, einf, p)
    prev = e1
~~~

**해석:** 이 시험에서는 L1의 관측 차수가 약 0.5이며 L∞는 감소하지 않는다. 고정 CFL에 따른 혼합 공간·시간 정련이므로 공간/시간 차수를 독립 추정하는 시험은 아니다. 매끄러운 해에서의 정식 1차 성능은 별도의 독립 sweep에서 검증해야 한다. 이 예제의 목적은 불연속인 실제 출력에 매끄러운 MMS의 기대 차수를 강요하거나 최대 오차의 정체를 숨기지 않게 하는 것이다. 참고로 Delarue, Lagoutière, Vauchelet (2017), Journal de Mathématiques Pures et Appliquées 108(6), 918–951, https://doi.org/10.1016/j.matpur.2017.05.012 는 불연속 계수, bounded one-sided Lipschitz 속도장 조건에서 upwind의 Wasserstein 거리 수렴 차수 1/2를 증명한다. 이 정리의 노름·가정은 위 L1 직접 실험과 다르므로 동일한 정리로 인용하지 않는다. Riemann 기준해 출처: https://github.com/clawpack/riemann_book .

### 7.2 시간 의존 경계의 차수 저하: 공개 논문 재현 문제

Babb, Martinsson, Appelö (2020), *HPS Accelerated Spectral Solvers for Time Dependent Problems: Part II, Numerical Experiments*, Spectral and High Order Methods for Partial Differential Equations ICOSAHOM 2018, LNCSE 134, pp.155–166, §2 Figs.1–3, https://doi.org/10.1007/978-3-030-39647-3_11 (공개 전문 https://link.springer.com/chapter/10.1007/978-3-030-39647-3_11 ).

저자들은 공간적으로 상수이고 시간에 의존하는 정확해를 갖는 열 방정식 문제에서 고차 ESDIRK의 경계 처리 방식에 따라 차수가 저하되는 수치 실험을 제시한다. 공간 이산화로 HPS, 32 leaf 및 leaf당 32 Chebyshev nodes를 사용한다. 보고된 수치:

| ESDIRK 방법 | 단일 step 오차 차수 | t=1 전역 오차 차수 | 해석 |
|---|---:|---:|---|
| 명목 3차 | 4 | 3 | 해당 시험의 기대 차수 |
| 명목 5차 | 4 | 3 | 전역 5차에서 3차로 저하 |

저자들은 stage solution 대신 stage slope에 시간 미분된 경계조건을 부과한 변형에서 해당 시험의 차수저하가 없어졌다고 보고한다. 원문 §2와 Fig.3. 별도 소스 저장소, 원 수치 CSV, 계수표의 완전한 재현 패키지, 코드 라이선스는 not found. 명목 차수 수치는 해당 적분기와 경계 처리에 대한 결과이며 모든 ODE 또는 PDE에 일반화하지 않는다.

관련 후속 연구: Biswas, Ketcheson, Roberts, Seibold, Shirokoff (2025), *Explicit Runge–Kutta Methods that Alleviate Order Reduction*, https://doi.org/10.1137/23M1606812 (SIAM 출판사). 시간의존 경계에서 explicit RK도 차수저하에 취약하고 weak stage order 조건을 만족시키는 방법을 제안한다. 이번 조사에서 별도 데이터 패키지 및 원 convergence table은 not found.

**프로젝트 제안:** 생산 경계가 상수일 때만 시험한 solver는 시간 변화 inlet/humidity/temperature의 고차 성능을 주장하지 못한다. 매끄러운 time-dependent BC 시험과 계단 이벤트 시험을 각각 둔다. 동적 공급의 입력 보간 자체도 시험의 일부로 고정하며, FMU CS에서 H를 줄여도 내부 boundary method 오류가 남는지 확인한다.

## 8. D12: 다공질 열·수분 결합 수치 기준 — HAMSTAD

Hagentoft, Sasic Kalagasidis, Adl-Zarrabi, Roels, Carmeliet, Hens, Grunewald, Funk, Becker, Shamir, Adan, Brocken, Kumaran, Djebbar (2004), *Assessment Method of Numerical Prediction Models for Combined Heat, Air and Moisture Transfer in Building Components: Benchmarks for One-dimensional Cases*, Journal of Thermal Envelope and Building Science 27(4), 327–352, https://doi.org/10.1177/1097196304042436 ; 공개 기관 서지 https://research.tue.nl/en/publications/assessment-method-of-numerical-prediction-models-for-combined-hea/ ; TNO https://repository.tno.nl/SingleDoc?find=UID+039cd736-b295-4f3b-b877-02daf79c0779 .

다섯 1D 수치 benchmark 중 정확해가 있는 것은 하나이고, 나머지 넷은 여러 기관 모델의 합의 결과다. 이 분류는 논문 초록에 명시되어 있다. 출판사 원문은 제한 접근, TNO 파일은 이메일 요청 안내였다. 공개 재현용 원자료 파일, 확인된 모든 계수 및 단위, 각 사례의 경계값, 배포 라이선스 및 파일 크기는 not found. 따라서 아직 실행 가능한 benchmark가 아니라 입수 후보로 표시한다. 자료의 값들을 임의로 재구성해 공식 HAMSTAD fixture라고 부르지 않는다.

정확해 사례를 받으면 오차 $E(h,\Delta t)$와 관측 차수를 계산한다. 합의해 사례는 각 참조 $Q_k$와의 편차, 예를 들어 $[ \min Q_k,\max Q_k ]$ 범위와 수치 불확실성을 함께 보고한다. 이 범위가 실제 물리값을 포함한다는 보장은 없다. 기존 석고 37점은 실측 비교 후보이고 HAMSTAD는 수치 기준 후보라서 섞으면 안 된다. 공장 porous drying에 필요한 실제 수분 확산계수 [m²/s], 등온흡착 파라미터, 잠열 [J/kg], 비열 [J/(kg·K)]의 독립 측정 범위를 HAMSTAD 합의 곡선에서 추정해서 보편 물성으로 선언하지 않는다. 근거: 위 논문의 정확해/합의해 구분; NASA Verification Assessment https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html .

## 9. D13/D14: 물리 측정 자료는 별도의 평가 레인으로

### 9.1 Twin Houses — 동적 열 시스템의 실제 관측값

Paul Strachan, *Twin Houses Empirical Dataset: Experiment 1*, University of Strathclyde, 2015, https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 ; *Twin Houses Empirical Validation Dataset: Experiment 2*, 2016, https://doi.org/10.15129/94559779-e781-4318-8842-80a2b1201668 ; 파일 페이지 https://pureportal.strath.ac.uk/en/datasets/twin-houses-empirical-validation-dataset-experiment-2/ . 실험 연구 *IEA Annex 58: Full-scale Empirical Validation of Detailed Thermal Simulation Programs*, Energy Procedia 78 (2015), 3288–3293, https://doi.org/10.1016/j.egypro.2015.11.729 .

| 자료 | 관측 기간 | 다운로드 파일 크기 | 라이선스 |
|---|---|---|---|
| Exp.1 | 2013-08-21~09-30 | 명세 PDF 1.1 MB, 데이터 ZIP 85.1 MB | CC BY 4.0 |
| Exp.2 | 2014-04-09~06-02 | 명세 PDF 2.01 MB, 파일 구조 텍스트 3.45 KB, ZIP 93.5 MB | CC BY 4.0 |

출처: 위 데이터 DOI 및 기관 파일 페이지. Exp.2 페이지를 직접 열어 용량과 이용 조건을 확인했고, Exp.1 DOI 직접 접속은 cache miss였으나 기관 메타데이터 검색 결과에서 확인했다. CSV 행 수, 센서별 불확실성의 수치 범위, 누락/결측점 수, 모든 센서 교정 기록은 이번 조사에서 ZIP 내부를 읽지 않아 not found. 별도 실험 논문은 두 동일형 전 규모 건물의 온도 유지, pseudo-random heat injection, free-float 구간 및 20개 이상 팀의 예측 제출을 설명하며 입력과 측정 불확실성을 평가한다. 출처 위 Energy Procedia 논문.

우리 엔진과의 접점: 시간변화 열 입력, 외기 조건, 다중 zone 열용량, 접촉/열 저항과 경계 조건, 저장 상태, 기기 공급 입력. 다만 실제 가열 설비·웨이퍼·진공 배기·다공질 잔류 수분의 직접 검증은 아니다. 열 전달 adapter가 데이터에 명세된 물리 조건을 표현할 수 있는지 먼저 확인한다. 1차로 명세 PDF/ZIP의 해시, 입력 변수, 온도 단위/시간대, 센서 위치, 조건별 비교 구간을 등록한다. 보정에 사용한 기간이나 장치와 독립 평가 기간/장치를 분리하고 수치 검증은 동일 실험 조건으로 다시 수행한다.

비교 계산(프로젝트 제안):
$$
E(t_j)=Q_{\rm fine}(t_j)-D(t_j),\quad
{\rm RMSE}=\sqrt{n^{-1}\sum_{j=1}^{n} E(t_j)^2},\quad
E_{\rm bias}=n^{-1}\sum_{j=1}^{n}E(t_j).
$$
온도라면 모든 항 [K], n은 유효하게 정렬된 측정-예측 쌍 수이며 독립 실험 수가 아니다. 측정 불확실성 $U_D$, 수치 오차 추정 $U_{\rm num}$, 입력/물성 불확실성은 각각 보고한다. 구체 합격 수치 [K 또는 W]는 해당 사용 목적 및 데이터 상세 확인 전 not found. 평가 목적에 따라 절대 오차와 과도 응답 시각을 함께 사용할 수 있다. 근거: NASA Validation Assessment https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html 및 위 실험 논문.

### 9.2 NASA NPARC backstep — 실험 유동 자료와 계산용 입력을 나누는 예

NPARC archive https://www.grc.nasa.gov/www/wind/valid/archive.html ; Backstep Study #1 https://www.grc.nasa.gov/WWW/wind/valid/backstep/backstep01/backstep01.html . 원문 검색 색인은 Driver & Seegmiller 실험, 원 실험 데이터 bstepdata.txt, 통합 압축 bstep.tar.Z, 2D 계산, step height 대비 tunnel exit height 1:9 및 tunnel width 1:12를 명시한다. 직접 페이지 열기는 502 오류. 원 실험자의 정확한 원문 논문 메타데이터·압축 파일 크기·실험 불확실성 및 개별 데이터 재배포 허가는 이번 조사에서 not found. 확보 전에는 계산 재현/실측 비교 후보로만 등록한다.

물리 적용: CAD로 만든 급확대 구조에서 mesh·재순환·압력/속도 프로파일을 검사할 때 후보. 2D 조건의 backward-facing step은 임의 3D 근접 엘보 두 개의 손실계수를 검증하지 못한다. 실험에서 관측하는 $u(x,y)$ [m/s], 압력 [Pa] 등의 정의와 가용 열은 실제 bstepdata.txt를 확보해 확인한다. 계산 입력·mesh와 실험 파일을 서로 다른 증거 자산으로 분리한다. 측정 프로파일에 맞도록 난류/손실 계수를 격자마다 새로 바꾸면 수치 수렴 근거가 아니다. 근거: NASA archive 및 https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html .

## 10. D15: 공개 챌린지를 검증 운영 구조로 재사용

Kenneth Hu, George Orient (2016), *The 2014 Sandia Verification and Validation Challenge: Problem Statement*, Journal of Verification, Validation and Uncertainty Quantification 1(1), SAND2015-4887J, https://doi.org/10.1115/1.4032498 ; 기관 공식 기록 https://www.sandia.gov/research/publications/details/the-2014-sandia-verification-and-validation-challenge-problem-statement-2016-01-18/ .

기관은 2014 V&V Challenge가 실제 프로젝트의 의사결정 문제를 본뜬 사례이고 논문에서 참여자용 데이터·모델·코드와 나중에 공개된 truth model을 제공한다고 설명한다. 실제 측정값이 아닌 truth model로 생성한 자료의 성격이 핵심이다. 원 패키지 다운로드·총 파일 수·코드/데이터 개별 라이선스 및 전체 참가자 결과 파일은 not found. 따라서 수치 accuracy fixture 또는 독립 실험으로 바로 채택하지 않고, 사내 blind validation 프로토콜의 참고 사례로만 쓴다.

**제안:** 우리도 코드 검증 A 세트와 실측 D 세트에 각각 공개 입력과 봉인된 평가 출력을 둔다. 이미 정답을 본 개발자가 성능을 맞춘 것은 탐색/보정으로 기록하고 새로운 조건에서 재검증한다. 데이터 기반 보정, 수치 축 변경, blind score를 별도 manifest로 남긴다. 공개 PFHub와 같은 오차-비용 제출 형식을 가져오되 리더보드의 높은 순위나 코드 합의 자체를 물리 타당성 승인으로 보지 않는다. 근거: Sandia 위 문제 진술; https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ .

## 11. 획득·재현 패키지 운영 설계 — 우리 공통 엔진에 붙이는 방식

이 절 전체는 **프로젝트 제안**이며 외부 자료가 우리 프로젝트의 합격 계약을 강제한다는 뜻이 아니다. 각 선택의 근거는 D01–D16이다.

### 11.1 Evidence registry: 물성 장부에서 시험 근거 장부를 분리

~~~yaml
asset_id: X039-D04-BM7-a
evidence_kind: manufactured_exact
source_url: https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/
source_revision: required
artifact_sha256: required_after_acquisition
license: verify_per_artifact
license_url: required_or_not_found
size_bytes: required_after_download
case_count: 1
equation_id: allen_cahn_mms
parameter_set_hash: required
initial_condition_hash: required
boundary_condition_hash: required
geometry_hash: required
mesh_family: separate_axis
solver_version_and_options: required
refinement_axis: h | dt | H | tolerance | geometry | iteration
qoi_and_units: required
reference_kind: exact | high_precision | consensus | experiment
reference_uncertainty: required_or_not_applicable_or_not_found
comparison_coordinates_and_times: fixed
expected_order_and_norm: preregistered
error_budget: preregistered
raw_output_sha256: required
known_limitations: required
status: NOT_RUN
~~~

원 소스 파일, 라이선스 원문, 다운로드 날짜와 체크섬, 실행 환경 lockfile, 변환 코드와 출력은 따로 보관한다. 원본과 사내 변환 CSV의 체크섬을 분리한다. Cross-Check FMU처럼 권리 제한이 있는 자료는 배포할 수 있는 코드로 오인하지 않고 URL·조건만 등록한 상태를 둔다. PFHub처럼 변경 가능한 사이트는 benchmark revision과 제출자의 code/environment를 기록한다. 관련 자료: https://pages.nist.gov/pfhub/benchmarks/table/ ; https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt ; https://github.com/SciML/SciMLBenchmarks.jl .

### 11.2 정련 전후 달라져야 하는 것

| 축 | 변화 허용 | 변경 금지 | 외부 비교 대상 |
|---|---|---|---|
| 공간 h | 셀/요소 크기, 동일 규칙의 계면 정련 | CAD 경계 좌표, 물성 함수, 초기/경계 입력 | PFHub a, FiPy F1/F3, MASA |
| 내부 Δt | 고정 내부 step 또는 별도 adaptive sweep | 입력 시간표, 최종 물리 시간, 공간 모델 | PFHub a, Bari, Dahlquist |
| FMI 통신 H | 통신·교환 간격 | FMU, 내부 tol, 물성 함수 | Reference FMUs + 독립 연결 해석해; FMPy |
| 반복 오차 | Newton/선형 solver 기준 | 스킴과 해상도 | FiPy nonlinear, Bari |
| CAD 기하 허용오차 | tessellation 등 기하 근사만 별도 축 | 원 CAD, 면 역할 의미 | 특정 고정 형상의 정확한 면적·체적 |
| 실험 비교 | 새로운 실험 조건 | 보정 계수, 사용 목적별 판정 계약 | Twin Houses 및 확보한 독立 실험 |

$h,\Delta t,H$를 따로 줄이는 이유는 각각의 오차를 식별하기 위함이다. $\theta$가 T 의존 물성이면 함수와 파라미터를 고정하지 T를 상수화하지 않는다. 기준해가 있는 공간 MMS에서 $E(h,\Delta t)$를 기록하여 다른 축을 더 미세화해 변화가 충분히 작음을 확인한 뒤 차수를 구한다. 정확한 계산과 실측 비교의 차이는 $\delta_{\rm num}=Q_{h,\Delta t,H}(\theta)-Q_*(\theta)$와 $Q_*(\theta)-D$로 분해할 수 있다. 단위는 Q와 같다. 독립 물성 범위가 없어도 A/C 시험은 합성 입력으로 진행할 수 있지만 D의 물리 정확도는 미확정이다. 근거: https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://modelica.github.io/fmi-guides/main/fmi-guide/ .

### 11.3 차수와 정체에 대한 판정기

**제안:** 차수 대역을 선택 스킴/노름/문제별로 사전 선언한다. 최소 3단계가 필요하고 가능하면 네 단계 이상으로 두 개의 인접 3점 묶음의 일관성을 조사한다. 명목 차수·안정 조건·기준해의 불확실성을 모르면 합격으로 표시하지 않는다.

정확해 시험의 동일 비율 $r$에 대해 $p_i=\ln(E_i/E_{i+1})/\ln r$, 오차 단위는 선택한 norm과 동일하고 p는 무차원이다. 공간·시간이 동시에 변하는 경로만으로 각각의 p를 주장하지 않는다. 수치 정체와 불연속에서의 차수 저하를 다음처럼 구별한다.

| 상태 | 증거 | 판정 |
|---|---|---|
| 정확해와 바닥 이하 | 독립 기준해와 계산 정밀도 확인 | EXACT_WITHIN_FLOOR, 차수 산정 N/A |
| 매끄러운 문제의 지속적 차수 위반 | 다른 오차축·반복·기하를 충분히 줄여도 불일치 | FAIL_ORDER |
| 오차 정체 | 바닥 위에서 더 미세화해도 개선되지 않음 | FAIL_STAGNATION 또는 원인 미확정 |
| 불연속의 노름별 저하 | 사전 정의된 비매끄러운 시험과 norm, 해당 문제에 맞는 근거 | 별도 기록; 원래의 고차 주장으로 승격 금지 |
| 기준해가 불확실 | 다른 코드의 합의·출력만 있고 reference error 불명 | COMPARISON_ONLY |
| 파일/기준 없음 | URL뿐이고 정확 입력·출력이 미확보 | NOT_ACQUIRED |
| 실험 적합 | 동결한 계수·수치 오차 평가·독립 실측 자료 | 지정 범위의 validation; numerical PASS와 별도 |

오차 추정이 유효하다고 판정된 영역에서만 GCI/외삽을 출력한다. 0/0, p≤0, 부호 교대에서 무조건 작은 수를 출력하는 알고리즘을 금지한다. GCI와 실제 오차는 다르며 보정용 실험 RMSE와 혼합하지 않는다. 근거: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ ; https://doi.org/10.1007/978-3-030-39647-3_11 ; https://doi.org/10.1016/j.matpur.2017.05.012 .

### 11.4 우선 작업 및 완료 정의

| 순서 | 실제 가져올/만들 파일 | 완료 정의(제안) |
|---|---|---|
| 1 | NASA/pyGCS 회귀 입력 2세트, 자체 음성 fixture | 외부 기대값 및 0/정체/교대 부호 회귀 |
| 2 | Reference FMUs 릴리스, FMPy 버전 고정, Bari ROBER 입력 | 생산 adapter로 동일 방정식·이벤트와 기록 재현 |
| 3 | FiPy F1–F6의 정답 함수, PFHub a 명세/소스 | 동일 물성·경계에서 공간과 시간을 독립 정련하고 raw CSV 저장 |
| 4 | Riemann 직접 계산 예제와 D16 경계 시험 | 정체·차수저하를 정확해와 노름 기준으로 검출 |
| 5 | HAMSTAD 원본(권리 확인 후), MASA 선택 모델 | 동일한 방정식의 정확해 및 합의해를 분리 |
| 6 | Twin Houses 두 ZIP 및 명세, NPARC 파일(권리 확인 후) | 사용 목적별 오차 계약, 계수 동결, 측정 불확실성 분리 |
| 7 | PFHub b/c 및 work-precision 기록 | 같은 정확도에서 설정값 탐색용 계산비용 비교 |

특히 0D 진공 배기와 열용량은 격자가 없으므로 spatial GCI N/A; ODE 시간 및 포트 연결 검증만 수행한다. 기존 1,202점 온도제어 실습 및 37점 석고 데이터는 정확한 원본 URL과 기준 조건, 측정 불확실성이 미확인되어 기존 자료에 새 이름을 붙이거나 동일 데이터라 가정하지 않는다.

## 12. 확인하지 못한 것과 해석의 제한

| 요청 영역 | 이번 조사 결과 |
|---|---|
| 진공 펌프다운의 독립 고정밀 실험 시계열과 펌프 속도 곡선의 동일 조건 공개 패키지 | not found |
| 임의 3D 배관/근접 엘보 상호작용의 일관된 다중 mesh+실험+물성 및 자유 재배포 패키지 | not found. NPARC backstep은 대체가 아님 |
| 다공질 건조의 온도·수분·경계 입력을 함께 측정하고 계수까지 독립적으로 제공하는 실제 제조공정 원자료 | not found. HAMSTAD는 수치, Twin Houses는 다른 적용 도메인 |
| 임의 반응 표면의 열-흡착 결합 검증용 공개 실측과 3D MMS 통합 패키지 | not found. MASA/PFHub는 수학 구성요소만 제공 |
| 모든 모델에 공통 적용할 SI 계수 범위나 보편적인 정확도 허용값 | not found. 시험 계수 및 물성 실측을 구분 |
| 실제 공통 엔진의 명목/관측 차수, 독립 실측 통과 여부 | not found; 엔진 실행 없음 |
| NASA Fortran VERIFY 파일의 실제 실행, 각 패키지 전체 다운로드 용량, 파일별 권리 미확인 부분 | not found; 직접 획득 후 manifest 갱신 필요 |
| PFHub BM7 제출 데이터의 실제 개별 관측 차수와 원 CSV 전수 검산 | not found; 원 명세와 전체 사이트 제출 수 확인 |
| Sandia Challenge 전체 패키지 및 참여자별 재현 | not found; 기관 문제 진술만 확인 |

조사 과정에서 기존 보고서의 출처를 GitHub 플러그인으로 확인하고, 일반 웹 검색으로 NIST/PFHub, FiPy, 공개 GitHub 저장소, 기관 데이터 레지스트리 및 논문 원문/초록을 조사했다. NASA 두 seed URL, NPARC backstep, Bari 문제 페이지, Twin Houses Exp.1 DOI, Reference FMU의 개별 Dahlquist C 파일은 직접 접속 일부 실패; 해당 부분은 원기관 검색 본문·README·공개 서지로 확인 범위를 제한하였다. HAMSTAD 출판사 제한 접근 및 여러 데이터셋 ZIP 미다운로드가 주요 제약이다. 확인한 링크가 실제 바이너리/CSV 다운로드 성공을 뜻하지 않는다. 외부 솔버 설치·FMU 실행은 하지 않았고, 직접 실행한 수치는 §7.1의 독립 NumPy 시험뿐이다. 실제 코드별 알려진 버그 전수조사는 수행하지 않았으며 확인된 archive, 권리 제한, benchmark 변경 이력, 문서상 근사/경계 제약을 각각 기록했다.

**확립과 권장 관행의 경계:** 수학적 정확해와 실험 측정값이 다른 기준이라는 구분, 정의된 오차 및 일정 비율 점근식은 확립된 원리다. GCI 안전계수·오차-비용 벤치마크·여러 코드의 합의는 조건부 방법이다. 공개 benchmark를 그대로 모든 공정에 적용하거나 특정 물리 정확도를 보증한다는 해석은 지지하지 않는다. 이 보고서의 우선순위, 파일 registry, 별도 상태, 4단계 기본 정련은 개발 제안이다. 독립 실측 정확도에 대한 새로운 승인은 내리지 않는다.

## 13. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 바꾸는 것 | 지원 출처 |
|---|---|
| GCI 구현부터 서로 다른 정답 예제에 회귀 시험 | https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://github.com/tomrobin-teschner/pyGCS |
| 제조해 source와 정확해를 독립 외부 라이브러리로 확보 | https://github.com/manufactured-solutions/MASA ; https://doi.org/10.1007/s00366-012-0267-9 |
| 공간·시간 독립 정련 CSV와 오차-비용 제출 구조 채택 | https://pages.nist.gov/pfhub/benchmarks/benchmark7.ipynb/ ; https://doi.org/10.5334/jors.276 |
| 계면·가변 물성·비선형 및 시간변화 경계의 음성시험 추가 | https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; https://pages.nist.gov/fipy/en/latest/USAGE.html |
| stiff/DAE와 FMI 상태·이벤트를 실제 생산 실행 경로에서 분리 검증 | https://archimede.dm.uniba.it/~testset/ ; https://github.com/modelica/Reference-FMUs ; https://github.com/CATIA-Systems/FMPy |
| 공개 FMU와 오픈소스 코드의 권한·근거 종류를 구분 | https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md |
| 불연속·시간경계에서 노름별 차수 저하를 검사, 기대 차수 불일치 시 주장 보류 | https://github.com/clawpack/riemann_book ; https://doi.org/10.1007/978-3-030-39647-3_11 ; https://doi.org/10.1016/j.matpur.2017.05.012 |
| HAMSTAD의 해석/합의 수치 기준과 Twin Houses 실제 측정을 분리 | https://doi.org/10.1177/1097196304042436 ; https://doi.org/10.15129/8a86bbbb-7be8-4a87-be76-0372985ea228 ; https://doi.org/10.15129/94559779-e781-4318-8842-80a2b1201668 |
| 공개 챌린지처럼 코드·보정·평가 데이터와 truth model의 접근 이력을 분리 | https://doi.org/10.1115/1.4032498 ; https://github.com/SciML/SciMLBenchmarks.jl |
