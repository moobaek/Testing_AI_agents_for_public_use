---
id: X039-webgpt-practice
question_id: X039
domain: common-engine
source: webgpt-practice
title: 수치 해의 격자·시간 수렴 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #16 — 실측값에 우연히 맞춘 모델과 수치 오차가 통제된 모델을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X039 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X039 실무 연구 보고서 — 공통 물리 엔진의 수치 검증을 납품 가능한 증거로 만드는 방법

- 조사일: 2026-11-28.
- 범위: 제조 공정의 compact/집중정수 모델, 열·물질 전달 공간 모델, CAD 자동 변환 및 FMI 기반 외부 솔버 조립. 산업 표준, 규제기관 지침, 벤더 매뉴얼, 실무용 공개 벤치마크와 테스트 저장소 중심. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X039/webgpt.md (master의 blob SHA 19776d3241974374d9d52b86cae2a82236d34c2d). 전문을 읽고 기존 자료 목록을 대조했다. 기존 보고서의 이론 전개·NASA 압력 회복 예제·자체 시험 매트릭스는 반복하지 않는다. 다만 요청된 식과 NASA seed는 실무 판정에 필요한 만큼 다시 정의한다.
- 증거 구분: **확립** = 공식 지침에 명시된 원칙 또는 해당 가정에서 성립하는 수학; **공개 사례** = 그 벤더/기관의 보고값(독립 실측 보증 아님); **권장 관행** = 공개 지침 또는 제품 사용법; **제안** = 본 엔진에 적용할 정책 초안; **not found** = 이번 검색·열람으로 확인하지 못한 증거. 표준의 범위 설명만 확보한 경우 전문 조항 준수를 주장하지 않는다.

## 0. 요약 — 실무 관점에서 무엇이 달라지는가

기존 연구가 제안한 수학적 검증의 방향은 실무 표준과 양립한다. 이번 조사에서 특별히 새로 확인한 것은 다음 네 가지다.

1. 제조 모델을 만들고 배포하고 유지하고 폐기하는 과정 전체에 V&V를 결합하라는 ASME VVUQ 50.1-2025가 직접적인 제조업용 근거다. 외부/오픈소스/자체 솔버 선택 자체의 위험과 한계에 대한 근거는 VVUQ 60.1-2025다. 둘을 결합하면 공통 물리 엔진의 검증은 출시 시 1회 체크가 아니라 버전·조합·사용 목적별 증거 관리가 된다. https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification ; https://www.asme.org/codes-standards/find-codes-standards/vvuq601-vvuq-60-1-considerations-and-questionnaire-for-selecting-computational-physics-simulation-software-an-asme-guideline
2. ITTC의 2024년 선박 CFD 지침은 현장에서 점근 영역을 확실히 달성하기 어려움을 명시한다. 3개 이상 체계적 정련, 다른 입력 고정, 반복 오차 제거, 대규모 3D에서는 r=√2 대안을 권고한다. 실제 사례에서는 동일 명목 2차라도 출력별 p가 0.7216~1.717로 달라지고, 다른 사례의 p는 음수가 된다. 격자 독립이라는 한 줄보다 **관심 출력별 수치 불확실성 및 실패 이유**가 중요하다. https://ittc.info/media/11950/75-03-01-01.pdf
3. 상용 솔버는 공개 열전도 기준문제·설정·기준값과 검증 입력을 제공한다. 예컨대 Ansys Fluent VMFL050 및 COMSOL의 NAFEMS 열충격 사례는 바로 이식 가능한 수치 검증 시험이다. 한 해상도에서 정확해에 가깝다는 결과와 관측 차수는 다른 증거다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/fbu_vm/Hlp_VMFL050.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.models.mph.heat_transient_axi/heat_transient_axi.html
4. LBNL Modelica Buildings 개발 지침과 Modelica Association Reference FMUs, 벤더의 공개 호환성 행렬은 모델/어댑터의 검증을 실제 유지보수 및 자동 회귀시험으로 연결하는 방법을 제공한다. FMI 호환성 통과와 수치 정확도 통과는 별도다. https://simulationresearch.lbl.gov/modelica/userGuide/development.html ; https://github.com/modelica/Reference-FMUs ; https://github.com/CATIA-Systems/dymola-fmi-compatibility

**판정:** 공통 엔진의 독립 실험 정확도가 인정되지 않았더라도 수치 검증을 먼저 시작할 수 있다. 그러나 65/100 자체 평가를 이 조사만으로 상향하거나 실제 물리 정확도를 인정할 수는 없다. 공개된 1,202점 열 실습 데이터와 37점 석고 데이터의 내부 비교는 수치 검증을 대체하지 않는다. 이는 의뢰문과 내부 감사 요약에 대한 판단이며 본 엔진 코드를 실행·감사한 결과가 아니다.

## 1. 어떤 표준을 실제로 적용할 것인가

### 1.1 표준의 적용 범위와 근거 강도

| 기관·문서·판 | 확인한 내용 | 공통 엔진에서의 용도와 한계 | 원문 URL |
|---|---|---|---|
| ASME VVUQ 50.1-2025, Guide to a Model Life Cycle Approach, §1.1 공개 범위 | 첨단 제조에서 요구 정의, 개발, 배포, 사용·유지, 폐기에 V&V 연결 | 모델 버전별 증거를 유지하는 가장 직접적인 제조업 기준. 전문 not found(유료) | https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification |
| ASME VVUQ 60.1-2025, Considerations and Questionnaire for Selecting Computational Physics Simulation Software, 공식 범위 | 의도한 사용 목적, 위험, 이론 근거, 신뢰성 및 한계로 솔버 선정; 상용·오픈소스·자체 도구 포함 | 모델 선택기와 외부 엔진 등록 심사. 상세 질문표 전문 not found(유료) | https://www.asme.org/codes-standards/find-codes-standards/vvuq601-vvuq-60-1-considerations-and-questionnaire-for-selecting-computational-physics-simulation-software-an-asme-guideline |
| ASME V&V 10-2019(R2025), Computational Solid Mechanics | 고체역학 VVUQ 프로그램의 공통 틀 | 접촉·기하 검증의 방법 참고; 열·질량 전달의 개별 차수 규격으로 읽지 않음. 전문 not found | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |
| ASME V&V 20-2009(R2021), CFD and Heat Transfer | 지정 변수와 실험 조건에서의 정확도 평가 범위 | 기존 보고서의 기준 유지. 전문 not found | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| ASME V&V 40-2018 | 모델 의존도와 잘못된 결정의 결과에 비례하는 신뢰성 평가 | 설정값 추천·자동 제어의 위험 기반 승인에 전용. 의료기기 기준을 공장 의무 법규로 해석하지 않음. 전문 not found | https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices |
| FDA, 2023-11-17, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, VI.B 및 Appendix 1 | 비구속 지침; 수치 검증, 보정, 독립 평가, 사용 목적에서의 계산 검증 증거 구분 | 제출 증거 묶음 설계의 구체적 사례. 공장에 직접 적용되는 규제가 아님 | https://www.fda.gov/media/154985/download?trk=public_post-text |
| ITTC 7.5-03-01-01, Rev.05, 2024, §§2–3 | CFD 수치 검증 및 불확실성의 실용 절차 | 3D 공간 해석, 배관 CFD adapter의 시험 계약에 직접 활용. 선박 사례를 건조·반응의 물리 계수로 쓰지 않음 | https://ittc.info/media/11950/75-03-01-01.pdf |
| ASTM E1355-23, §1 공개 범위 | 결정론적 화재 모델의 이론 가정, 수학·수치 견고성, 예측 불확실성 평가 | 연소·열전달 모델 신뢰성 분리의 교차산업 사례. 제조 공정 일반 오차 수치의 근거는 아님 | https://store.astm.org/e1355-23.html |
| ASHRAE Standard 140, DOE 유지보수 사업(2018–2021) | 건물 에너지 해석 도구의 해석해·비교·실측 시험 체계 | HVAC/재순환 열·습도 모델용 테스트 분류 참고. 공장에 동일한 통과 밴드를 이식하지 않음 | https://www.energy.gov/cmei/buildings/ashrae-standard-140-maintenance-and-development |
| ISO 23247-1:2021, 제1판 | 제조 디지털 트윈 프레임워크의 일반 원칙 | 상위 아키텍처/용어 참고. MMS·GCI의 정량 판정 조항은 공개 범위에서 not found | https://www.iso.org/standard/75066.html |
| VDI 3633 Blatt 1:2014-12 | 물류·물류 흐름·생산 시스템 시뮬레이션 연구의 준비·실행·평가 | 공장 상위 시뮬레이션 절차 참고. PDE/ODE 수렴 차수의 직접 규격 아님 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |

IEC, SEMI, SAE, VDA 중 질문의 전 범위(진공·열·건조·배관·표면 반응·FMI)를 대상으로 공간·시간 정련 차수, GCI 합격 숫자 및 실측 분리 요건을 직접 규정하는 공개 문서는 **not found**. 특히 SEMI 이름으로 검색했으나 반도체 공정 모델의 보편 GCI 1% 기준 같은 직접 근거는 확보하지 못했다. 표준 부재를 증명한 것은 아니며, 근거가 없는 표준번호나 수치 요구사항을 만들지 않는다.

### 1.2 실제 납품 문서에 가까운 증거 구획

FDA 지침 VI.B(1)–(2), pp.22–23은 실측과의 비교를 코드 검증에서 제외하고, 동일 데이터에 대한 보정 적합을 독립 validation으로 인정하지 않는다. VI.B(8), p.30은 사용 목적(Context of Use, COU)에서 QoI가 바뀌면 별도의 격자 연구가 필요한 예를 제시한다. Appendix 1, p.37은 가능하면 독립 시험 관측값을 해석 담당자에게 가리는 방법도 권한다. https://www.fda.gov/media/154985/download?trk=public_post-text

다음 표는 위 지침 및 ASME 50.1을 공장에 이식한 **제안**이며 의료기기 인증 절차의 법적 전용이 아니다.

| 납품 증거 | 작성자/검토자 | 보정 전 확보 가능한 것 | 출하 조건 |
|---|---|---|---|
| 솔버 자격자료 | 공급자 또는 라이브러리 개발자, 우리 담당자 | 알고리즘, 지원 옵션, 검증 시험, 알려진 결함 | 해당 옵션의 검증 범위와 설치 버전 연결 |
| adapter 코드 검증 | 우리 개발자, 별도 검토자 | 단위·면 역할·연결·경계·해석해/MMS 입력 | 실제 제품 경로에서 기대 차수 및 보존 확인 |
| 해 검증 | 모델 사용자/자동 시험기 | 동결된 가상 계수 및 기하, 정련 스케줄 | 실제 COU에 적용할 QoI별 불확실성 기록 |
| 보정 자료 | 물리 모델 담당자 | 어떤 파라미터를 추정할지 명세 | 보정 데이터 식별, 결과와 보정 범위 저장 |
| 독립 실측 검증 | 실험/공정 담당자 | 사전 허용오차·비교 설계 | 동결된 버전의 예측과 별도 측정 비교 |
| 운영 승인 | 공정 책임자 | 의도한 사용 목적·위험·판정 계약 | 숫자 정확도 및 사용 허가를 분리 |

출처: https://www.fda.gov/media/154985/download?trk=public_post-text ; https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification ; https://www.asme.org/codes-standards/find-codes-standards/vvuq601-vvuq-60-1-considerations-and-questionnaire-for-selecting-computational-physics-simulation-software-an-asme-guideline

핵심은 외부 솔버가 잘 알려졌다는 사실만으로 CAD→영역·면 역할→물리모델 조합→FMI 실행→출력 변환 전체가 검증되었다고 판단하지 않는 것이다. 계수 선정 전에도 방정식, 가상 양의 물성, 정련 축, 기하 단위, 경계·이벤트, 수치 스킴의 차수와 옵션을 명세하고 검증할 수 있다. 실물 접촉 저항, 흡착·확산 상관식의 정확도는 별도 증거가 필요하다. 근거: 위 ASME 60.1 및 FDA §VI.B(1).

## 2. 정련 규모를 현장 계산비에 맞춰 설정

### 2.1 ITTC 실무 관점: r=2만 강제하지 않는다

K. Maki, F. Zhao, P. Horn, J. Banks, J. Martio, B. Starke, S. Zaghi, D. Villa, M. Vitola, H. S. Yoon, Y. Jiang, S. Shingo (2024), 30th ITTC Specialist Committee on Combined CFD/EFD Methods, Quality System Manual 7.5-03-01-01 Rev.05, §3.3 p.7. https://ittc.info/media/11950/75-03-01-01.pdf

이 지침은 최소 세 해상도에서 한 입력을 정련하고 나머지를 고정하며, 반복 오차를 추정하거나 무시 가능하게 만들 것을 요구하는 실무 절차를 제시한다. 균일 정련비는 편리하지만 필수는 아니다. 산업 CFD에서는 r=2가 지나치게 커질 수 있고 r=√2를 대안으로 제시한다. 전역 평균 h가 같아도 국소 벽면 해상도가 달라지는 문제에 주의한다.

고정 도메인에서 유사 격자 계열의 대표 길이:

$$
h_i=(V/N_i)^{1/d},\qquad r_{21}=h_2/h_1,\qquad N_1/N_2\simeq r_{21}^d.
$$

V는 영역의 d차원 크기 [m^d], N은 셀 수, h [m], r 무차원. 동일 도메인과 균일한 정련 관계라는 가정이다. d=3일 때의 셀 증가 배수는 직접 산술로 다음과 같다. CPU 비용 배수가 아니라 기하학적 셀 수 배수다.

| 인접 정련비 r | 1D 셀 증가 | 2D 셀 증가 | 3D 셀 증가 | 3D에서 4단계 전체의 최미세/최조대 |
|---:|---:|---:|---:|---:|
| 2 | 2 | 4 | 8 | 512 |
| √2 ≈1.414 | 1.414 | 2 | 2.828 | 22.627 |
| 1.1 | 1.1 | 1.21 | 1.331 | 2.358 |

NASA Glenn 공간 수렴 튜토리얼은 r≥1.1을 권한다. 너무 작은 변화는 다른 수치 오차에 묻힌다. 이는 보편 최적 정련비가 아니다. ITTC와 함께 보면 간단한 1D 시험에는 r=2, 비용 큰 3D에는 √2 또는 체계적 비균일 정련을 허용하고, 실패 시 추가 격자를 요구하는 것이 합리적이다(프로젝트 제안). https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://ittc.info/media/11950/75-03-01-01.pdf

### 2.2 동일 CAD에서 h를 바꾸는 것과 물리 모델을 바꾸는 것을 구분

COMSOL Knowledge Base 1261은 격자의 기능을 CAD 형상 근사와 해 이산화로 구분하고 h-refinement, 적응 정련, 요소 차수 조절을 설명한다. https://ws-bos.comsol.com/support/knowledgebase/1261

우리 엔진의 CAD import에서 곡면/포트가 재삼각화되면 명목상 h만 바꿨더라도 실제 면적과 유동 단면이 변할 수 있다. 따라서 아래처럼 증거를 분리한다(제안).

| 축 | 고정하는 항목 | 변경 항목 | 단위·주의 |
|---|---|---|---|
| CAD 근사 | STEP/원본 B-rep, 영역·face role | chord tolerance, tessellation | 길이 [m], 각도 [rad]; 면 수가 바뀌어도 동일 역할 추적 |
| 공간 h | 물리 기하, 구성식, 재료, 시간 오차 | 공간 셀·요소 크기 | [m], 최소 벽면 h도 기록 |
| 공간 p | 기하와 정련 계열 | 형상함수 다항식 차수 | 무차원, h 연구와 분리 |
| 시간 dt | 동일 초기조건·공급 함수, 고정 미세 공간 | 내부 적분 최대/고정 스텝 | [s], 실제 스텝 로그 |
| 시간 tol | 적분 방법, 상태 스케일 | rtol/atol | rtol 무차원, atol은 상태 단위 |
| FMI H | 동일 FMU 버전과 내부 오차 | CS 교환 간격 | [s], 내부 적분과 별도 |
| 반복 오차 | h, dt, H | 선형/비선형 잔차 허용오차 | 규범 및 정규화 방식에 따라 단위 다름 |

근거: https://ws-bos.comsol.com/support/knowledgebase/1261 ; https://www.comsol.com/support/knowledgebase/1262 ; https://fmi-standard.org/docs/3.0/ ; https://ittc.info/media/11950/75-03-01-01.pdf

일반적인 0D 탱크/반응 모델에는 공간 h가 없다. 구간을 분할하는 것이 동일 PDE의 이산화인지, 새로운 혼합 체적을 도입한 모델 형태 변경인지 먼저 확인한다. 임의 3D 엘보에서 손실 상관식을 다른 식으로 교체하는 것은 물리 모델 변경이지 h 정련이 아니다. 이 구분을 검증 manifest에 필수로 둔다(제안; NASA code/calculation verification 구분 근거 https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html).

## 3. 수렴 계산의 실무 최소 계약과 진동/정체 처리

### 3.1 외삽·차수·GCI: 최소 식

다음 식은 기존 보고서 및 NASA 공개 튜토리얼의 핵심을 실제 장부용으로 요약한 것이다. NASA Glenn NPARC Verification Assessment, Examining Spatial (Grid) Convergence; P. J. Roache (1994), Journal of Fluids Engineering 116(3), 405–413. https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://doi.org/10.1115/1.2910291

기준해가 있는 코드 검증은 동일 물리 위치 및 시간의 오차 노름 E를 사용한다.

$$
E_{2,h}=\left(\frac{\int_\Omega (u_h-u_M)^2\,dV}{\int_\Omega dV}\right)^{1/2},\quad
p_{\rm obs}=\frac{\ln(E_{2,c}/E_{2,f})}{\ln(h_c/h_f)}.
$$

E는 u의 단위(K, Pa, kg/m³ 등)이며 p는 무차원. 서로 다른 노름, 셀 평균과 점값, 절대온도와 온도차의 분모를 혼용하지 않는다.

정확해가 없는 해 검증에서는 $h_1<h_2<h_3$ (미세→조대), 동일 r, 스칼라 QoI S_i를 두고 $d_{21}=S_2-S_1$, $d_{32}=S_3-S_2$를 정의한다. 선도 오차 $S(h)=S_*+C h^p+o(h^p)$ 및 단조 점근 수렴에 대해서:

$$
R=\frac{d_{21}}{d_{32}},\quad p=\frac{\ln(d_{32}/d_{21})}{\ln r},
\quad S_{\rm ext}=S_1-\frac{d_{21}}{r^p-1}.
$$

$$
U_{h,1}=F_s\frac{|d_{21}|}{r^p-1},\qquad
GCI_{21}=100\frac{U_{h,1}}{|S_1|}\%.
$$

GCI 수치는 백분율, U는 QoI 단위. C는 [QoI]/m^p. 시간 정련에서 h 대신 실제 고정 dt [s]를 쓰면 C의 차원도 변한다. NASA 권장 안전계수 F_s=1.25(3개 이상 격자 비교), 3(2개 격자 비교, 독립적으로 정한 차수 사용). h, dt 각각의 외삽을 할 때는 다른 수치 오차가 작아야 한다. 0에 가까운 S_1에는 백분율 대신 U를 보고한다. GCI는 근거 있는 오차 추정이지 무조건적인 95% 확률 보장이나 엄밀 상계가 아니다.

### 3.2 ITTC가 분류하는 R: 판정기를 만들 때 부호를 버리지 말 것

ITTC §3 식 (3) 및 §3.1–3.2는 R을 다음 네 경우로 나눈다. https://ittc.info/media/11950/75-03-01-01.pdf

| R | ITTC 분류 | 우리 엔진의 보수적 운영 판정(제안) |
|---|---|---|
| 0<R<1 | 단조 수렴 | p 양수, 별도 정련 및 예산 검사 후 외삽 후보 |
| R>1 | 단조 발산 | GCI 합격 금지, 격자·시간·반복·모델 모드 조사 |
| -1<R<0 | 진동 수렴 | 단조 외삽 금지, 추가 격자·산포 처리 |
| R<-1 | 진동 발산 | 정확도 주장 금지 |
| R=0 또는 ±1, 분모 0, 차이 수치 바닥 | 경계/미정 사례(우리 추가 규칙) | 0% 정확도 자동 인증 금지; 기준해·정밀도·재정련 |

ITTC는 Stern 방식이 발산 구간에서 오차 추정을 못 한다고 설명하고, Eça–Hoekstra 방식은 산포가 있는 실용 문제의 불확실성 추정에 4개 이상 격자 적합을 쓴다. 즉 실제 해의 정련이 이상적이지 않아도 보수적 불확실성은 보고할 수 있으나 **기대 차수에 대한 코드 검증 성공을 의미하지는 않는다**.

비균일 격자에서 4개 이상 자료를 이용하는 후보 모델:

$$
\phi_i=\phi_0+a^*(h_i/h_1)^p,\qquad
\min_{\phi_0,a^*,p}\sum_i[\phi_i-\phi_0-a^*(h_i/h_1)^p]^2.
$$

이는 ITTC §3.2 및 JBC 예제 §3.4 식 (19)의 단일 오차항 적합을 나타낸다. 실제 Eça–Hoekstra의 여러 오차항 선택 및 안전계수 절차 전체는 해당 지침을 그대로 구현해야 하며 위 식만으로 구현 완료를 선언하지 않는다. 적합 산포, 유효 격자비, p 부호와 추정 방법을 보고한다. p가 음수이면 h→0의 유한 극한을 이 적합으로 주장할 수 없다. 출처: https://ittc.info/media/11950/75-03-01-01.pdf

### 3.3 벤더가 실제로 제시하는 잔차·허용오차와 구별

COMSOL 6.4 Reference Manual, Time-Dependent Solver의 General에는 rtol 기본값 0.01(무차원)이 표기되어 있고, 기본 저장 방식은 솔버의 실제 스텝에서 출력 시각으로 보간하는 것이다. 그러므로 출력 CSV 간격을 절반으로 줄이는 것으로는 시간 정련을 증명할 수 없다. https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_solver.36.139.html

COMSOL Knowledge Base 1262는 시간 tolerance를 조이고 재계산한 결과를 비교하며 mesh study와 번갈아 검토하는 방법을 설명한다. 초기/경계 불일치 역시 작은 시간 스텝 및 어려운 수렴을 유발할 수 있다. https://www.comsol.com/support/knowledgebase/1262

SUNDIALS CVODE 공식 Mathematical Considerations §3.2.1의 가변 차수 방법 및 가중 오차 규범:

$$
w_i=\frac{1}{\mathrm{rtol}|y_i|+\mathrm{atol}_i},\qquad
\|e\|_{\rm WRMS}=\sqrt{\frac1n\sum_{i=1}^n(w_i e_i)^2}.
$$

n은 상태 성분 수. y_i와 e_i, atol_i는 동일 상태 단위, w_i는 그 역단위, rtol 및 WRMS는 무차원. Adams-Moulton은 명목 차수 1–12, BDF 1–5를 사용한다. 이 범위는 제공 알고리즘의 선택 차수이며 우리 시스템에서 관측한 차수가 아니다. 적응형 솔버의 내부 국소 오차 검사를 통과했다고 모든 출력의 전역 오차가 지정 rtol과 같아지는 것은 아니다. https://sundials.readthedocs.io/en/latest/cvode/Mathematics_link.html

우리 엔진의 온도 [K], 압력 [Pa], 수분 [kg], 농도 [mol/m³] 스케일이 다른데 하나의 절대 허용오차를 물리 단위 없이 적용하는 것은 금지할 것을 권한다. FMU wrapper가 상태별 atol을 노출하지 않는다면 지원하지 않는 축으로 명시하고, 바깥 H만 정련한 결과를 내부 solver 검증으로 승격하지 않는다.

## 4. 실제 산업용 검증 사례의 숫자: 이상적인 p=2를 기대하되 속이지 않기

### 4.1 ITTC 2024, JBC/KCS 사례

다음은 ITTC 7.5-03-01-01 Rev.05, §3.4, Tables 1–5, pp.8–11의 공개 계산 사례다. JBC의 5개 격자와 KCS의 6개 격자를 대상으로 마찰 및 총저항 계수 C_FM, C_TM(무차원)을 비교했다. JBC는 격자 생성의 명목 정련비로 2^(1/4)를 사용했다. 실제 대표 h 비율은 격자 수로부터 산출한다. https://ittc.info/media/11950/75-03-01-01.pdf

| 사례/방법 | 출력 | 보고 관측 p (무차원) | 보고 최미세 수치 불확실성 [%] |
|---|---|---:|---:|
| JBC / Stern | C_FM | 1.69 | 0.52 |
| JBC / Stern | C_TM | 1.12 | 0.61 |
| JBC / Eça–Hoekstra | C_FM | 1.717 | 0.37 |
| JBC / Eça–Hoekstra | C_TM | 0.7216 | 0.70 |
| KCS / Eça–Hoekstra | C_FM | -1.209 | 4.23 |
| KCS / Eça–Hoekstra | C_TM | -0.08351 | 6.75 |

JBC의 Stern 방식은 명목 2차 대비 다른 p를 반영한 F_s 1.73, 1.98을 사용한다(Table 2). 이는 NASA의 단순 GCI 상수와 혼용할 수 없다. KCS는 국소 정련비의 불균일성으로 Stern 방식을 쓰지 않았다고 보고한다. 위 음수 p와 추정 U는 그 사례의 실무 불확실성 평가 결과이지 성공한 코드 차수 증거가 아니다. ITTC의 KCS Re=1.4×10^7, Fr=0.26이라는 선박 운전조건을 배관이나 진공에 옮기지 않는다.

이 사례가 의미하는 바: 동일한 솔버와 격자에서도 단일 p나 단일 정확도 등급을 전체 물리 엔진에 부여하지 않는다. 분기 유량, 압력강하, 벽면 플럭스, 평균/최대 온도, 잔류 수분 및 목표 도달 시각을 각각 판정한다. 선박 자료에서 관측된 0.37~6.75%를 제조 공정의 허용오차 기준으로 가져오는 것은 금지한다.

### 4.2 경계·불연속의 실제 벤더 경고

Walter Frei (2013-10-29), COMSOL Blog, How to Identify and Resolve Singularities in the Model when Meshing. 날카로운 사각 구멍 내측의 응력이 세분 시 계속 커지는 사례를 보여준다. 이 모델의 국소 최대 응력은 유한값으로 수렴하지 않는다. COMSOL Knowledge Base 1261 또한 날카로운 모서리의 장 미분이 국소적으로 불수렴할 수 있음을 설명한다. https://www.comsol.com/blogs/how-identify-resolve-singularities-model-meshing/ ; https://ws-bos.comsol.com/support/knowledgebase/1261

Temesgen Kindo (2015-07-27), COMSOL Blog, Verify Simulations with the Method of Manufactured Solutions는 매끄러운 정적 열전도 시험에서 1차 선형 FE 요소의 L2 오차가 2차로 줄어드는 그래프를 보여준다. 매끄러운 해와 정칙성이 충분한 문제에서 차수 q 다항식 요소의 Sobolev m차 노름 오차에 대해 다음 기대식을 소개한다:

$$
\|u-u_h\|_{H^m}\le C h^{q+1-m}\|u\|_{H^{q+1}}.
$$

q=1, m=0이면 L2 기대차수 2, m=1이면 H1 기대차수 1(적절한 정칙성과 FE 가정하의 이론). C는 격자와 독립인 상수이며 수치값과 단위는 노름/문제 스케일에 의존한다. 이 자료의 정밀한 관측 기울기 회귀 표는 **not found**, 그래프에 대한 벤더의 2차 서술만 확인했다. https://www.comsol.com/blogs/verify-simulations-with-the-method-of-manufactured-solutions

| 문제 | 실무적 위험 | 대응(제안) |
|---|---|---|
| CAD 날카로운 코너, 고정 온도와 단열의 만남 | 국소 기울기·플럭스가 민감하거나 특이할 수 있음 | 물리적 센서 면적 평균, 고정 거리 프로브, 총열량을 추가. 원래 최대값이 필요하면 특이성 모델 검토 |
| 물성 점프/접촉 저항 | 전역 평균은 수렴해도 계면 플럭스·온도 점프 오차는 남음 | 계면 양측과 열수지 각각 검사 |
| 밸브/공급 계단·반응 모드 전환 | 높은 명목 시간차수가 불연속에서 성립하지 않을 수 있음 | 이벤트 시각, 좌우 극한, 모드별 시간정련; 부드러운 시험과 분리 |
| 수분·반응 층 급격한 경계 변화 | 적응 격자와 반복 오차의 상호 영향 | 국소 해상도·반복 로그·총량 검사 |
| 공간이 없는 0D 모델의 이상점 | 시간 이벤트 또는 대수적 모드 전환 문제이지 공간 격자 문제 아님 | 시간/이벤트/대수 잔차를 분리 |

근거: COMSOL 위 두 문서와 Knowledge Base 1262 https://www.comsol.com/support/knowledgebase/1262 ; NASA 공간 수렴 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html . 공장별 특정 불연속에서 관측되는 보편 1차 또는 0.5차 값은 **not found**. 고정된 기준 차수에 위배되면 그 주장만 먼저 반려하고 물리 모델 특이성과 구현 결함을 별도 구분한다.

단순한 시간 이벤트의 독립 수학 예(우리 제안): $\dot x=a\,\mathbf1_{t\ge t_e}$, $x(0)=0$, 해 $x(t)=a\max(0,t-t_e)$. a [x/s], t_e [s]. 고정 스텝에서 이벤트를 다음 격자점으로 미루면 종단 오차 $|a|(\lceil t_e/\Delta t\rceil\Delta t-t_e)\le |a|\Delta t$이며 격자 정렬에 따라 0도 된다. 이는 직접 유도한 시험으로, 모든 이벤트 적분기의 차수가 1임을 뜻하지 않는다. 동일 문제에서 이벤트 시각을 정확히 찾아 분할하는 경우와 비교한다. 관련 실무 시험 자원: https://github.com/modelica/Reference-FMUs (Stair, BouncingBall).

## 5. 공개 상용 솔버 벤치마크: 우리 엔진에 그대로 옮겨 검증하기

### 5.1 Ansys Fluent VMFL050: 반무한 고체 열충격

Ansys Fluid Dynamics Verification Manual, 2024 R2, VMFL050, Table 32. 원 참고: F. P. Incropera, D. P. DeWitt, T. L. Bergman, A. S. Lavine, Introduction to Heat Transfer, 벤더가 기재한 5th ed., Wiley, p.287 (2007). 책 자체의 서지·해당 판 전문은 not found; 본 조사에서는 벤더 문서로 조건을 확인했다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/fbu_vm/Hlp_VMFL050.html

| 입력 | 값 |
|---|---:|
| 초기 온도 T0 | 293 K |
| 고정 열유속 q'' | 300,000 W/m² |
| 밀도 ρ | 8995.67 kg/m³ |
| 비열 cp | 381 J/(kg·K) |
| 열전도율 k | 401 W/(m·K) |
| 형상 | 750 mm × 300 mm, 측면 대칭, 반대쪽 단열 |
| 관측 시간 | 120 s |

위 값은 한 벤치마크의 고정 값으로 구리의 실제 전체 물성 범위가 아니다. 수학적 반무한 영역 x≥0에서:

$$
\partial_t T=\alpha\partial_{xx}T,\quad \alpha=k/(\rho c_p),\quad
-kT_x(0,t)=q'',\quad T(x,0)=T_0,\quad T(\infty,t)=T_0.
$$

직접 검산 가능한 해:

$$
T(x,t)=T_0+\frac{q''}{k}\left[
2\sqrt{\frac{\alpha t}{\pi}}\exp\left(-\frac{x^2}{4\alpha t}\right)
-x\,\operatorname{erfc}\left(\frac{x}{2\sqrt{\alpha t}}\right)
\right].
$$

x [m], t [s], α [m²/s], T [K], erfc 무차원. 일정 물성, 일정 표면 열유속, 무한 깊이 가정에서의 해이며, 유한 슬랩 단열 경계에서는 근사 비교임을 명시한다. 위 식은 반무한 열전도 방정식의 해로 벤더 사례 조건에 대입·검산했다. 계산된 α=1.17000005×10^-4 m²/s, √(αt)=0.1184905 m (120 s). Python 계산 결과:

| 위치, t=120 s | 벤더 표 기준 [K] | Fluent 2024 R2 [K] | 본 조사 해석식 [K] |
|---|---:|---:|---:|
| x=0 | 393 | 392.95 | 393.0265996 |
| x=0.15 m | 318.4 | 318.41 | 318.4059577 |

벤더 표의 반올림된 기준과 해석식의 수치가 일치하는 것을 확인했다. 이는 벤더 코드 실행이나 우리 엔진의 합격 결과가 아니다. 정확한 격자별 p·시간 정련 로그는 해당 페이지에서 **not found**. 다음 코드는 독립 기준값 산출용이며 외부 솔버의 source code가 아니다(작성 중 Python으로 동일 식 계산 수행).

~~~python
from math import sqrt, exp, erfc, pi
rho, cp, k, q, T0 = 8995.67, 381.0, 401.0, 3e5, 293.0
a = k/(rho*cp)
def reference(x, t):
    if t == 0:
        return T0
    s = sqrt(a*t)
    return T0 + (q/k)*(2*s/sqrt(pi)*exp(-x*x/(4*a*t))
                       - x*erfc(x/(2*s)))
for x in (0.0, 0.15, 0.75):
    print(x, reference(x, 120.0))
~~~

검증 캠페인에서 주의할 점: 동일 유한 슬랩을 푸는 엔진에서 충분한 정련 후 반무한 해와 작은 차이가 남을 수 있다. 이 차이는 유한 경계 모델 차이일 수 있으므로 h 정체를 곧바로 코드 실패라 하지 말고 더 깊은 영역의 별도 시험 또는 유한 슬랩의 정확해로 확인한다. 열 충격이 있는 t=0 주변을 매끄러운 MMS 차수 시험과 구분한다. 위 검증 기준의 원자료: https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/fbu_vm/Hlp_VMFL050.html

### 5.2 Ansys Mechanical APDL VM28: 대류 경계 열전달

Ansys Mechanical APDL Verification Manual 2025 R2 VM28, 원 참고 J. P. Holman, Heat Transfer, 4th ed., McGraw-Hill, 1976, p.106(벤더 서지). 입력 목록은 2026 R1에도 공개되어 있다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_vm/Hlp_V_VM28.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/ans_vm/Hlp_V_VM28TXT.html

| 항목 | 공개 시험 설정 |
|---|---|
| 고정 물성 | k=54 W/(m·K), ρ=7833 kg/m³, cp=465 J/(kg·K) |
| 초기/외기 온도 | 0°C / 1000°C |
| 대류계수 b | 50 W/(m²·K) |
| 모델 길이 / 폭 | 1 m / 0.1 m |
| 관측 시간 | 2000 s |
| 자동 시간 적분 초기 스텝 | 10 s |
| 벤더 수치 출력 예시 | Y=0.9777 m에서 기준 140.0°C, APDL 140.2°C; Y=0.8134 m에서 51.8°C, 51.6°C |

이 사례는 대류 Robin 경계와 표면 근처 국소 격자 밀도를 확인하기 좋다. 다만 입력 목록과 단일 계산 결과를 보고한 검증 케이스이지 독립 공간/시간 p 표는 **not found**. 우리 엔진에서는 같은 값으로 $-k\partial_n T=b(T-T_e)$의 외향 플럭스 부호를 확인하고 표면/내부 온도와 적분 열량을 동시에 정련한다. n은 외향 법선, 플럭스 W/m². 입력값을 맞추기 위해 b를 다시 보정하지 않는다.

### 5.3 COMSOL 6.3, NAFEMS 열충격 + 경계 전환

COMSOL Application Library, Axisymmetric Transient Heat Transfer, 6.3. 원 벤치마크: A. D. Cameron, J. A. Casey, G. B. Simpson (1986), NAFEMS Benchmark Tests for Thermal Analysis (Summary), NAFEMS, Glasgow. 원 NAFEMS 전문은 not found, COMSOL 공개 입력 지침을 사용한다. https://doc.comsol.com/6.3/doc/com.comsol.help.models.mph.heat_transient_axi/heat_transient_axi.html

| 항목 | 값 |
|---|---|
| 축대칭 영역 | r∈[0,0.3] m, z∈[0,0.4] m |
| ρ, cp, k | 7850 kg/m³, 460 J/(kg·K), 52 W/(m·K) |
| 초기 / 경계 | 내부 0°C, 축 대칭, 나머지 경계 t=0부터 1000°C |
| 관측점 | r=0.1 m, z=0.3 m, t=190 s |
| 기준 온도 | 186.5°C |
| 벤더 설명 | 약 430 요소 기본 격자에서 기준에 가까운 값 |
| 추가 시나리오 | 190 s에 온도 경계를 단열로 교체, 380 s까지 비교 |

축대칭의 일정 물성 식은 다음과 같다(벤더의 설정에 대한 표준 열전도 방정식 직접 전개):

$$
\rho c_p \partial_t T
=k\left[\frac1r\partial_r(r\partial_rT)+\partial_{zz}T\right].
$$

r,z [m]. r=0에서 정칙성 및 대칭 조건을 반영해야 하며 1/r 항을 그대로 0으로 나누지 않는다. 경계 전환을 event resolver 및 face role 변경으로 구현한다. 186.5°C의 정확한 벤더 수치 오차, 두 번째 시나리오의 정밀 시계열 숫자, 실제 p는 공개 페이지에서 **not found**. 그림만으로 수치 정확도를 추정하지 않는다. 0D 집중정수만 갖는 모델은 이 온도장을 재현할 의무가 없으며 공간 열전도 adapter에 적용할 문제다.

### 5.4 다공질·상변화 실무 예제에서 읽을 숫자

COMSOL 6.4 Porous Media Flow Module Introduction, Study 1은 먼저 정상 유동장을 구하고 그 결과를 시간 의존 열전달 문제에 제공하는 예를 공개한다. 상변화 구간에서 출력/강제 스텝을 촘촘히 하는 설정은 시간 단위 h(시간 hour), 0~3.75 h에는 0.25 h 간격, 4~9 h에는 5 min 간격, 이후 9.25~24 h에는 0.25 h 간격, rtol=10^-4, Steps taken by solver=Strict이다. https://doc.comsol.com/6.4/doc/com.comsol.help.porous/porous_introduction.02.18.html

이것은 특정 예제의 설정이지 건조 공정의 보편 시간 스텝 권고가 아니다. 시간 변화 공급이 개방 항목인 우리 엔진에서 정상 유동을 재사용하려면 그 가정이 맞는지 별도 모델 평가가 필요하다. 상변화, 습도 공급 전환, 급격한 열원 변화에 대해 고정 물리 입력으로 시간 정련하고, 결과에 따라 강제 사건 시각과 내부 적분 해상도를 분리한다(제안). 이 예제의 산업 생산 현장 측정 정확도 또는 관측 p는 **not found**.

## 6. 벤더식 MMS를 생산 모델 등록 절차로 만들기

Temesgen Kindo의 COMSOL 공식 블로그 (2015), Verifying 1D Heat Conduction 및 Nonlinear Problems and Coupled Problems. https://www.comsol.com/blogs/verify-simulations-with-the-method-of-manufactured-solutions

단면적 A [m²]가 일정한 열전도 문제:

$$
A\rho c_p T_t+\partial_x(-AkT_x)=AQ_M.
$$

Q_M [W/m³]. 제조해의 일반 정의는 $Q_M=\rho c_p (T_M)_t-\partial_x(k(T_M)_x)$ (A 일정). COMSOL 예제의 온도 $T_M=500\,\mathrm K+(x/L)(x/L-1)(t/\tau)\,\mathrm K$, τ=1 hour는 초기 500 K, 양끝 500 K를 준다. 일정 k일 때 직접 미분하면

$$
Q_M=\rho c_p\frac{1\,\mathrm K}{\tau}\xi(\xi-1)-
\frac{2k(1\,\mathrm K)t}{L^2\tau},\qquad \xi=x/L.
$$

이 예제는 구현 항과 초기·경계 연결을 검산하기 좋다. 다만 2차 다항식은 어떤 고차 공간 스킴에서 정확히 표현되며 시간 선형 함수도 특정 시간 적분기에서 정확할 수 있으므로 차수 연구에는 추가 비다항 MMS를 반드시 둔다(제안). 단열 왼쪽 면을 시험하는 벤더 예제는 $T_M=500\,\mathrm K+(x/L)^2(t/\tau)\,\mathrm K$로 왼쪽 기울기를 0으로 만든다. 각 경우 새 source와 BC를 생성해야 한다.

우리 엔진에 필요한 확대: 온도 T와 수분 c의 구성식이 연성되고 k(T), D(c,T)가 변하면 두 제조장을 동시에 고정하고 각 방정식의 연속 연산자에 대입하여 강제항을 별도로 산출한다. 예를 들어 $k(T)>0$인 시험 함수로

$$
Q_M=\rho c_p T_{M,t}-k(T_M)\Delta T_M-k'(T_M)|\nabla T_M|^2
$$

를 구성한다(상수 ρ, cp 가정, 직접 미분). $k'$ [W/(m·K²)], $\nabla T$ [K/m], 각 항 W/m³. 변수 물성의 도함수 항 누락을 확인한다. 제조해가 유일해를 갖는지 확인해야 하며 임의 함수로 물리/수학적으로 잘못된 영역을 만들지 않는다. 복합 반응에 필요한 실제 재료의 k(T), D(c,T) 범위 및 실무 허용오차는 **not found**. 검증용 합성 계수와 실제 계수 카드를 구분한다.

## 7. 집중정수/Modelica/FMI 실무에서 이미 있는 검증 자산

### 7.1 LBNL Buildings 개발자가 실제로 남기는 파일

Lawrence Berkeley National Laboratory, Buildings Library User Guide §5 Development, §§5.2–5.6. https://simulationresearch.lbl.gov/modelica/userGuide/development.html

공개 개발 지침은 Examples/Validation 모델에 회귀시험용 스크립트를 두고, 유체열 장치는 공통 base class를 활용하도록 한다. 해석적으로 확인할 수 있는 압력강하와 복잡한 장치를 타 프로그램 EnergyPlus에 비교하는 시험을 구분한다. 후자의 경우 EnergyPlus 입력과 실행 및 변환 스크립트를 함께 관리한다.

§5.4.2는 제곱형 유동저항에 대해 양의 유동 영역에서 $k_f=\dot m/\sqrt{\Delta p}$로 정의하고 0 부근 regularization을 사용한다. $k_f$ [kg/(s·√Pa)], $\dot m$ [kg/s], Δp [Pa]. 일정 k_f인 양의 유동 영역에서는 $\Delta p=(\dot m/k_f)^2$. 0 부근과 역류에서는 라이브러리의 정확한 regularization 식 및 분기 조건을 따로 검증해야 한다. 원문에서 사용하는 k_f는 열전도율 k와 다른 변수다. 모든 배관의 보편 k_f 값 또는 regularization의 실제 정확도 범위는 **not found**.

이 방식에 맞춰 동일 물리 함수의 pure test, 유량 부호를 바꾼 test, 역함수 일치, FMU 경로와 직접 Modelica 경로 비교, 상위 회귀 시계열을 별개 evidence_kind로 둔다. 기준 시계열이 이전 릴리스와 같다는 회귀 통과는 새로운 수치 정확도 검증이 아니다. COU에서 물성이 변경되면 별도 증거를 요구한다(제안).

### 7.2 Reference FMUs와 벤더 호환성 행렬

Modelica Association, Reference FMUs 공개 저장소 및 fmusim 튜토리얼. https://github.com/modelica/Reference-FMUs ; https://modelica.github.io/fmusim/tutorial/ ; https://fmi-standard.org/

| 공개 모델 | 대상 | 우리 엔진 시험(제안) |
|---|---|---|
| Dahlquist | 단순 ODE | 지수 감쇠 해, 내부 시간정련, CS H와 ME 적분의 분리 |
| BouncingBall | 상태 이벤트 | 이벤트 시각, 좌우 상태 및 저장/복구 |
| Stair | 시간 이벤트 | 정확한 전환 시각, 통신 간격이 사건을 가로지를 때 동작 |
| Roberts | DAE | 일관된 초기조건 및 대수 잔차 |
| Feedthrough | 변수 타입 전달 | 단위·형 변환 및 연결에 생긴 오류 검출 |
| StateSpace | 배열·구조적 파라미터 | 크기·순서·상태 매핑, 배열 상태 접근 |
| VanDerPol | 비선형 ODE | 적응 스텝·허용오차·재현성 |

README에서 소스 빌드 절차 및 2-Clause BSD 라이선스를 확인했다. 사용 버전 태그, 바이너리 해시, 플랫폼을 기록한다. 공개 빌드 명령:

~~~sh
cmake -B build .
cmake --build build
~~~

공개 모델은 인터페이스 개발·시험용이다. 단순 ODE의 수학 기준해는 구할 수 있으나 Reference FMUs 전체에 대한 모든 플랫폼의 관측 차수 표는 **not found**. FMU 구현 자체의 시간 적분이 정확해라고 가정하지 않는다.

Dassault Systèmes CATIA-Systems Dymola FMI compatibility 공개 저장소는 상대 도구·FMI 버전·CS/ME별 성공 여부를 기록한다. 예를 들어 공개 표에 MWorks Sysplorer 2025b의 FMI 3.0 BouncingBall은 CS 실패/ME 성공으로 기록되어 있다. 이는 해당 테스트 표의 호환성 결과이며 오늘의 모든 버전이나 관측 수치 정확도에 대한 독립 판정이 아니다. https://github.com/CATIA-Systems/dymola-fmi-compatibility

이 관행의 우리 적용: 외부 솔버 선정·호환성·정확도 장부를 따로 만든다. 예를 들어 FMI 2 CS, FMI 2 ME, FMI 3 CS, FMI 3 ME의 capability 별로 상태 저장 및 이벤트 검증을 기록하고, 성공한 다른 모드에서 실패 모드를 자동 승인하지 않는다. 공식 FMI 3.0의 get/set state 등 지원 여부는 해당 FMU의 capability flag와 실제 실행으로 확인한다. https://fmi-standard.org/docs/3.0/

## 8. NASA 공개 튜토리얼 및 실무에서 쓰는 재현용 자료 모음

| 자료 / 발행자 | 무엇을 다운로드·재현할지 | 시험의 성격 | URL |
|---|---|---|---|
| NASA Glenn, NPARC Verification Assessment | code/calculation 구분, 일관성·반복·공간·시간 검사 | 검증 절차 | https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html |
| NASA Glenn, NPARC Spatial (Grid) Convergence | 압력 회복률 3점, GCI 및 VERIFY 프로그램 링크 | 정련 판정기 단위시험 | https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html |
| NASA Glenn, Temporal Convergence | 시간 독립 정련 절차 | 시간 해 검증 | https://www.grc.nasa.gov/www/wind/valid/tutorial/tempconv.html |
| NASA VERIFY Fortran 90 | verify.f90, prD.do | 계산기 교차 확인 | https://www.grc.nasa.gov/www/wind/valid/tutorial/verify.f90 ; https://www.grc.nasa.gov/www/wind/valid/tutorial/prD.do |
| COMSOL 2015 MMS | 방정식, source, BC 및 norm 구성 | 코드 검증 | https://www.comsol.com/blogs/verify-simulations-with-the-method-of-manufactured-solutions |
| Ansys APDL VM28 Input Listing | 입력 스크립트와 물성·경계 | Robin 경계 해석 비교 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/ans_vm/Hlp_V_VM28TXT.html |
| Ansys Fluent VMFL050 | 열유속 반무한 해, 기준값 및 입력 파일명 | PDE 기준해 비교 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/fbu_vm/Hlp_VMFL050.html |
| Modelica Association Reference FMUs | C 구현 및 FMI 모델 설명, 빌드 명령 | API/사건/ODE·DAE 시험 | https://github.com/modelica/Reference-FMUs |
| LBNL Modelica Buildings Development | Examples/Validation, 실행·비교 스크립트 관행 | 회귀와 비교 검증 | https://simulationresearch.lbl.gov/modelica/userGuide/development.html |
| ITTC 2024 | 5·6개 격자 사례 및 uncertainty estimator | 불균일/불수렴 판정기 회귀 | https://ittc.info/media/11950/75-03-01-01.pdf |

NASA seed URL을 재검색했다. verassess는 검색 색인의 본문을 확인했으나 직접 열기에서 timeout, spatconv도 원 URL timeout 후 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html?force_isolation=true 로 본문을 열었다. 기존 보고서에서 NASA의 숫자와 VERIFY 예제를 자세히 분석했으므로 여기서는 재수록하지 않는다. 본 조사에서 Fortran/입력 파일 다운로드와 원본 실행은 수행하지 않았으며 **not found**(실행 증거). 대신 §5.1 독립 해석식의 계산을 수행했다.

산업 연구기관의 운영 사례로 NIST FDS Technical Reference Guide 6th ed., K. McGrattan, R. McDermott, C. Weinschenk, G. Forney (2013), NIST SP 1018, https://doi.org/10.6028/NIST.sp.1018 ; https://www.nist.gov/publications/fire-dynamics-simulator-technical-reference-guide-sixth-edition 은 ASTM E1355 틀을 사용하며 verification, experimental validation, configuration management를 별도 권으로 분리한다. 유지되는 매뉴얼 목록도 https://pages.nist.gov/fds-smv/manuals.html 에 공개된다. 이 조사에서 FDS 검증 가이드의 모든 사례별 관측 p나 원시 격자 데이터를 재분석하지 않았으므로 그 결과는 **not found**. 문서 구조는 우리 엔진의 독립 증거 묶음 분리에 직접 참고 가능하다.

## 9. 공통 엔진에서 구현할 실무 검증 절차

### 9.1 모델 등록부터 배포까지

ASME VVUQ 50.1의 제조 모델 생애주기, 60.1의 솔버 선정, FDA의 위험별 증거, ITTC의 정련 원칙을 통합한 **프로젝트 제안**이다. 강제 표준 조항으로 읽지 않는다.

| 단계 | 최소 산출물 | 승인/반려 기준 |
|---|---|---|
| R0 요구 | 질문·COU·QoI·물리단위·용도·오차 예산 | 요구값 미정이면 실측 승인 보류 |
| R1 선택 | solver_registry와 option별 명목 차수/기능·제한 | 근거 없는 기능/범위는 미확인 |
| R2 구성 | 고정 모델·계수·CAD·경계·FMU 해시 및 재현 입력 | 누락된 얼굴 역할, 단위 불일치면 반려 |
| R3 코드 검증 | 매끄러운 해석해/MMS, 계면·이벤트의 별도 시험 | 기대 차수 불일치 또는 수치 바닥 위 정체는 FAIL |
| R4 해 검증 | QoI별 h/dt/H/tol 정련, 산포 및 절대 U | 미분리된 오차, 음수 p 등은 수치 정확도 주장 보류 |
| R5 보정 | 추정 대상·입력 실험 목록·동결한 계수 버전 | h별 재보정 금지 |
| R6 독립 실측 | 동결 예측·실측·비교 지표·측정 불확실성 | 사전 허용오차 및 사용 범위 충족 시에만 승인 |
| R7 배포/유지 | 버전별 evidence link, 자동 회귀 및 변경 영향 | solver/FMUs/경계/물성 변경 시 영향 받은 증거 재검토 |

근거 URL: https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification ; https://www.asme.org/codes-standards/find-codes-standards/vvuq601-vvuq-60-1-considerations-and-questionnaire-for-selecting-computational-physics-simulation-software-an-asme-guideline ; https://www.fda.gov/media/154985/download?trk=public_post-text ; https://ittc.info/media/11950/75-03-01-01.pdf

보정 전 동결 대상: 수학 모델 버전, 실제 적용할 수치 스킴 및 경계 방식, 물성 함수·가상 시험 상수, 입력 시간 함수 및 그 보간/샘플 규칙, 고정 CAD, 정련 계열, 기준해, 노름, 오차 예산. 실제 물성 값이 알려지지 않아도 가상 시험값으로 코드 검증은 가능하나 물리 타당성을 평가할 수 없다는 상태를 남긴다. 온도 의존 물성을 동결하라는 것은 함수 k(T)를 상수로 만드는 뜻이 아니라 함수와 계수를 같은 버전으로 유지하라는 뜻이다.

### 9.2 실무 시험 계획 및 우선순위

| 우리 기능 | 새 실무 레퍼런스 | 첫 실행/실패 판단 |
|---|---|---|
| 진공·단일 열용량·균일 흡착 | Reference FMUs Dahlquist; SUNDIALS 규범 | 시간 축만 정련; 압력·도달시간·반응량에서 각각 오차. P0 |
| 접촉 열망 및 고체 열처리 | APDL VM28, Fluent VMFL050 | 열유속/Robin 부호 및 표면과 내부의 h/dt 독립 정련. P0 |
| 공간 열처리의 경계 변화 | COMSOL NAFEMS 1986 사례 | 190 s 경계 전환, 시간과 이벤트 분리. P1 |
| 다공질 건조 | COMSOL MMS, porous example | 가상 k(T), D(c,T) 제조해, 잠열 결합; 모든 계수 동결. P1 |
| 재순환 배관 | Buildings 저항 모델; ITTC 정련 | 순/역 유량, 저유량 정칙화, 3D 모델은 h/기하 정련. P0/P1 |
| 시간 변화 습도 공급 | Reference FMUs Stair, BouncingBall | event alignment, H/내부 dt 분리. P1 |
| 임의 표면/블라인드 채널 | COMSOL 열전도 MMS 방식을 확산/반응에 적용 | 표면 법선, 플럭스, 총량, 국소 h 및 기하오차. P1 |
| 설정값 탐색·복원 | ASME 위험 기준·FMI 호환성 행렬 | 최적화 오차/forward solver U 구분, 복원 시험과 정확도 구분. P1 |

원문 URL: https://github.com/modelica/Reference-FMUs ; https://sundials.readthedocs.io/en/latest/cvode/Mathematics_link.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_vm/Hlp_V_VM28.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/fbu_vm/Hlp_VMFL050.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.models.mph.heat_transient_axi/heat_transient_axi.html ; https://www.comsol.com/blogs/verify-simulations-with-the-method-of-manufactured-solutions ; https://doc.comsol.com/6.4/doc/com.comsol.help.porous/porous_introduction.02.18.html ; https://simulationresearch.lbl.gov/modelica/userGuide/development.html ; https://ittc.info/media/11950/75-03-01-01.pdf ; https://github.com/CATIA-Systems/dymola-fmi-compatibility ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices

### 9.3 정련 runner의 실용적인 판정 로직

수치 정련 시 물리 모델/계수와 입력은 바꾸지 않는다. 예컨대 세 격자에서 보정으로 얻은 k_1,k_2,k_3를 각각 사용하면 $Q(h_i;k_i)$는 서로 다른 모델을 비교하게 되어 $Q(h;k)$의 고정 k 극한을 추정하지 못한다.

1. 정련 축별 독립 실행: 공간에는 매우 미세한 고정 dt/H, 시간에는 충분히 미세한 고정 h/H, FMI CS에는 내부 허용오차를 작게 한 고정 FMU. 다른 축이 작다는 점은 추가 실행으로 확인.
2. 0D 고정 스텝에는 dt_0, dt_0/2, dt_0/4, dt_0/8을 기본 후보로 한다. 3D 공간에는 h 정련 4개 이상을 r=√2 기본 후보로 하고 자원이 부족하면 3개 결과만 제한적으로 판정. 이 숫자는 프로젝트 제안이지 외부 표준의 보편 의무가 아니다.
3. 적응형 ODE/DAE는 tolerance sweep과 max step sweep을 별도 실시한다. 허용오차를 절반으로 줄였다는 이유만으로 p를 계산하지 않는다. 고정 차수 모드가 지원되면 매끄러운 별도 시험에서 기대 차수를 확인한다.
4. 동일 시간·좌표·부피 가중치에서 QoI와 장 노름, 질량/에너지 수지, 실제 반복 및 accepted/rejected step 기록을 저장한다.
5. 정체하거나 진동하면 가짜 0 GCI 대신 원인을 조사한다. R>1, R<-1, |R|≈1, 상대 분모 0, 비정상 p, 점근성 실패를 별도 표시한다. 수치 바닥 이하의 정확해 재현은 독립 기준해 확인 후 p 미정으로 기록할 수 있다.
6. 매끄러운 기준해의 기대 차수에 모순되면 CODE_ORDER_FAILED. 특이점/이벤트가 있는 생산 문제에서는 예상되는 정칙성·노름을 사전 선언하고, 낮은 p의 불확실성 추정이 가능한 경우에도 CODE_VERIFIED를 새로 부여하지 않는다.
7. 각 QoI에 절대 허용치 $\epsilon_Q$와 수치 오차 예산 $B_Q$를 사전에 둔다. 격자별 데이터가 관측되지 않았거나 충분한 정련이 불가능하면 NUMERIC_UNQUANTIFIED. 수치 오차를 엄밀하게 분리하지 못했는데 모델이 실측과 잘 맞으면 CALIBRATED 또는 COMPARED_ONLY.

근거: https://ittc.info/media/11950/75-03-01-01.pdf ; https://www.comsol.com/support/knowledgebase/1262 ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://sundials.readthedocs.io/en/latest/cvode/Mathematics_link.html ; https://www.fda.gov/media/154985/download?trk=public_post-text

독립 정련이 실제로 이루어졌음을 보여주는 예산 양식(제안):

$$
U_{\rm num,Q}=U_{h,Q}+U_{dt,Q}+U_{H,Q}+U_{\rm iter,Q}+U_{\rm geom,Q}+U_{\rm post,Q}.
$$

모든 U는 Q와 같은 단위. 합은 보수적으로 장부를 작성하기 위한 방식이며 각 추정의 coverage/상관 및 상호작용을 확인하지 않은 엄밀 상계는 아니다. 사용 가능한 수치 오차 예산 B_Q [Q]를 사전에 설정하고 $U_{\rm num,Q}\le B_Q$를 운영 승인 후보로 삼는다. 공정별 B_Q와 p 허용대역의 실무 보편 수치는 **not found**. 이를 실제 생산 목표/센서 능력/위험을 모르는 상태에서 1%, 5% 등의 단일 숫자로 지정하지 않는다.

### 9.4 공장 사용 목적에서의 정확도 선언과 수치 예산

FDA 지침의 COU 계산 검증과 ASME V&V40의 위험 기반 접근을 다음 세 수준에 이식한다(제안).

| 사용 목적 | 요구하는 증거 | 화면에 표시할 상태 |
|---|---|---|
| 교육/시나리오 탐색 | 수학적 모델과 결과의 근거, 수치 검증 상태 | numerical-only 또는 unverified |
| 엔지니어 설정값 후보 비교 | 해당 COU의 수치 불확실성과 독립 실측 평가 | 후보 순위 또는 미결 |
| 실제 공장 제어/설비 변경 | 위험 검토 및 의도한 조건의 독립 실측/운영 승인 | 검증 범위 내에 한해 의사결정 지원 |

온도 하한 Tmin과 잔류수분 상한 mmax를 만족해야 하는 후보의 간단한 수치 여유 규칙:

$$
T_{\rm calc}-U_{\rm num,T}\ge T_{\min},\qquad
m_{\rm calc}+U_{\rm num,m}\le m_{\max}.
$$

T와 U_T [K 또는 온도차 K], m과 U_m [kg]. 이 식은 모델 자체의 실제 공장 오차를 포함하지 않는다. 수치 밴드가 추정량이면 보수적 스크리닝이지 성능 보증도 아니다. 물리 타당성 평가의 비교 오차 $E=S-D$를 실측 D와 함께 따로 등록한다. 측정 노이즈, 물성 불확실성과 수치 U를 모두 같은 확률 해석의 표준불확실성으로 환산할 근거가 없으면 단순 RSS로 섞지 않는다. 구체 센서 정확도, 사용 목적별 사전 tolerance, 두 공개 데이터셋의 원시 측정 uncertainty는 **not found**. 근거: https://www.fda.gov/media/154985/download?trk=public_post-text ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

## 10. 현장 실무와 학술적 방법의 차이 및 근거 한계

| 학술적 이상 | 공개된 실무 자료 | 우리 선택 |
|---|---|---|
| 충분히 미세한 유사 격자에서 이론 차수 확인 | ITTC는 점근 영역 달성 및 균일 국소 정련의 어려움을 기술 | 매끄러운 코드 시험과 복잡한 COU 해 검증 분리; 후자에서는 보수적 U |
| 1개 명목 고차 스킴으로 정확도 설명 | ITTC JBC/KCS에서 변수별 p가 다르고 음수 p도 보고됨 | 모든 중요 QoI에 p와 U, 실패 상태 |
| 물리적 exact solution과 수렴 차수를 동시에 검증 | Ansys/COMSOL의 일부 benchmark는 한 해상도 기준값 비교만 공개 | 기준값만 있는 자료는 비교 증거; 우리 별도 정련 추가 |
| 실험 데이터와의 적합이 신뢰성을 보장 | FDA는 보정과 독립 validation 분리; DOE는 해석·비교·실측 시험 병행 | 데이터 분리, 예측 동결, 실측 승인 별도 |
| FMI 규격 준수로 모든 연성이 동작 | Dymola 공개 호환성 행렬은 버전·모드별 결과를 분리 | API/호환성·수치·물리 증거 각각 저장 |
| 고정 시간 해상도로 저장된 출력에서 p 계산 | COMSOL은 보간된 출력 시각과 내부 스텝을 구분 | 실제 적분·통신·출력 축 기록 |

위 표의 근거: https://ittc.info/media/11950/75-03-01-01.pdf ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/fbu_vm/Hlp_VMFL050.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.models.mph.heat_transient_axi/heat_transient_axi.html ; https://www.fda.gov/media/154985/download?trk=public_post-text ; https://www.energy.gov/cmei/buildings/ashrae-standard-140-maintenance-and-development ; https://github.com/CATIA-Systems/dymola-fmi-compatibility ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_solver.36.139.html

**근거 수준 및 조사 제한.** ASME 제조업용 50.1/60.1의 공개 범위는 직접 열람했으나 유료 전문은 not found. FDA 2023 및 ITTC 2024 공개 PDF 본문 및 일부 페이지의 이미지 열람을 수행했다(ITTC p.7 및 FDA pp.22,30; ITTC p.9 스크린샷 cache miss, 본문 표로 확인). COMSOL MMS, 시간·공간 정련 도움말, NAFEMS 예제 및 Fluent VMFL050 원 페이지를 열었다. NASA seed는 위 §8에 기술한 접근 한계가 있다. NAFEMS 원본, Holman/Incropera의 책 전문, 상용 솔버 소스코드, 실제 제조기업의 비공개 검증/납품 로그, 각 반도체 공정의 보편 오차 허용치, 현장별 채택률은 not found. 따라서 공개 지침과 공개 벤치마크에 근거한 실무 제안이며 모든 현장의 실제 사용률을 조사한 것은 아니다. §5.1 해석식 수치만 직접 계산했고 생산 엔진, 외부 상용 솔버, Reference FMUs, NASA Fortran 전체는 실행하지 않았다. 적용한 정련 기본값 및 증거 상태명은 제안일 뿐 프로젝트 소유자가 채택한 결정이 아니다. 우리 엔진의 실제 관측 수렴 차수, 실제 오차와 물리적 정확도는 not found.

## 11. 최종 요약: 현장 실무·표준·벤더 관점이 우리 사례에서 바꾸는 것 → 출처

| 우리 사례에서 바꿀 것 | 직접 지원 출처 |
|---|---|
| 제조 모델의 요구→배포→유지 단계마다 증거를 남기고 solver registry에 적합성·한계를 등록 | https://www.asme.org/codes-standards/find-codes-standards/vvuq501-vvuq-50-1-guide-to-a-model-life-cycle-approach-that-incorporates-verification-validation-and-uncertainty-quantification ; https://www.asme.org/codes-standards/find-codes-standards/vvuq601-vvuq-60-1-considerations-and-questionnaire-for-selecting-computational-physics-simulation-software-an-asme-guideline |
| 3D 비용 제약에는 √2 등 체계적인 정련을 허용하고 QoI별 p, U, 실패 상태를 저장 | https://ittc.info/media/11950/75-03-01-01.pdf |
| 매끄러운 MMS에서 기대 차수 확인, 특이점·경계·국소 플럭스는 별도 평가 | https://www.comsol.com/blogs/verify-simulations-with-the-method-of-manufactured-solutions ; https://www.comsol.com/blogs/how-identify-resolve-singularities-model-meshing/ |
| h/dt/H/tolerance 및 CAD 근사와 보간 출력을 독립적으로 기록·정련 | https://ws-bos.comsol.com/support/knowledgebase/1261 ; https://www.comsol.com/support/knowledgebase/1262 ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_solver.36.139.html ; https://fmi-standard.org/docs/3.0/ |
| 공개 열전도 benchmark를 실제 production adapter의 고정 입력 시험으로 재사용 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/fbu_vm/Hlp_VMFL050.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_vm/Hlp_V_VM28.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.models.mph.heat_transient_axi/heat_transient_axi.html |
| Modelica 회귀 입력·기준 시계열, Reference FMUs, 모드별 호환성 행렬 도입 | https://simulationresearch.lbl.gov/modelica/userGuide/development.html ; https://github.com/modelica/Reference-FMUs ; https://github.com/CATIA-Systems/dymola-fmi-compatibility |
| 압력·온도·수분 등 상태별 스케일 및 실제 내부 적분 차수를 기록 | https://sundials.readthedocs.io/en/latest/cvode/Mathematics_link.html |
| 계수 동결 후 수치 검증, 정체·차수 불일치에서 정확도 승인 반려; 독립 실측 및 위험별 COU 승인 | https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://www.fda.gov/media/154985/download?trk=public_post-text ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices |
