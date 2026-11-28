---
id: P03-webgpt
question_id: P03
domain: common-engine
source: webgpt
title: CAD 형상에서 물리 모델 고르기 · 복합물리 자동 구성 — 지금 어디까지 가능한가
origin: 공통 엔진 평가표 — CAD·위상 의미 6 · 모델 선택 6 · 자동 복합물리 구성 6
---
# P03 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c7c-0f68-83ee-b6e4-9518df01f491](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c7c-0f68-83ee-b6e4-9518df01f491)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# CAD 형상에서 시스템 수준 물리모델까지의 자동화: 2026년 11월 기준 기술 수준과 현실적인 로드맵

## 요약 판단

2026년 11월 기준으로, **“임의의 B-rep/STEP 형상을 입력하면 시스템이 물리적 영역과 경계 역할을 알아내고, 필요한 물리현상을 선택하고, 적절한 0-D/1-D/3-D 모델을 골라 조합한 뒤, 신뢰할 수 있는 시스템 수준 예측까지 자동으로 수행한다”라는 범용 기술은 아직 성립하지 않았다.** 확인된 선행기술은 이 전체 사슬의 각 구간을 상당히 높은 수준으로 자동화하지만, 그 성숙도는 크게 다르다. CAD의 제조 특징 인식, STEP 기반 의미정보 교환, 특정 플랜트 형상에서의 1-D 열수력 모델 생성, 온톨로지를 통한 물리·솔버 정보 표현, FMI/SSP 기반 모델 조립, 그리고 최근의 LLM 기반 CAE 설정 자동화는 각각 실증되어 있다. 그러나 이들을 **임의 토폴로지·임의 공정·복수 물리·실험 검증까지 포함한 하나의 end-to-end 시스템으로 일반화한 공개 검증 결과는 찾지 못했다.** [1](https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html) [2](https://research.aalto.fi/en/publications/automatic-generation-of-a-high-fidelity-dynamic-thermal-hydraulic/) [3](https://www.tandfonline.com/doi/full/10.1080/09544828.2019.1644301) [4](https://ssp-standard.org/docs/2.0.1/) [5](https://www.sciencedirect.com/science/article/pii/S2095034925000261)

따라서 귀사의 목표에 가장 가까운 현재의 state of the art는 **geometry-only AI**가 아니라, “명시적 intent + 기하 추론 + 규칙/온톨로지 + 검증된 저차 모델 라이브러리 + FMI/Modelica orchestration”의 하이브리드다. 즉, CAD에서 알 수 있는 것은 가능한 한 자동 추출하되, “이 면은 열전달 경계”, “이 체적은 가스 영역”, “이 포트는 펌프 연결점”, “이 표면은 흡착 반응면” 같은 물리적 의미는 명시적 속성으로 보존하고, 형상이 변하면 persistent ID와 재매칭 로직으로 추적하는 구조가 현재 기술로 가장 방어 가능하다. AP242/AP209, SysML v2, FMI, SSP 모두 이 구조를 지원하는 재료는 제공하지만, 어느 표준도 형상만 보고 물리를 자동 추론하도록 규정하지 않는다. 이것은 각 표준의 명시된 범위에서 도출되는 결론이다. [6](https://www.iso.org/cms/%20render/live/en/sites/isoorg/contents/data/standard/08/43/84300.html?browse=tc) [7](https://www.ap209.org/introduction.html) [8](https://www.omg.org/spec/SysML/2.0) [9](https://fmi-standard.org/docs/3.0.2/) [4](https://ssp-standard.org/docs/2.0.1/)

여기서 네 가지를 분리하는 것이 중요하다. **geometry-only inference**는 명시적 simulation intent와 다르고, **모델 선택 정확도**는 선택된 모델의 **예측 정확도**와 다르며, 솔버가 수렴하고 보존식이 맞는다는 **수치 검증(verification)**은 실제 설비 데이터와 맞는다는 **실험 검증(validation)**과 다르다. 또한 한두 가지 CAD family에서 성공한 component-level demo를 arbitrary topology의 end-to-end generalization으로 해석해서는 안 된다. NASA-STD-7009B도 구현·수치 오류에 대한 verification과 empirical validation을 별도 신뢰성 요소로 다룬다. [10](https://standards.nasa.gov/standard/nasa/nasa-std-7009) [11](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)  
URL: https://standards.nasa.gov/standard/nasa/nasa-std-7009

귀사의 현재 내부 성숙도, 공개 데이터 비교 결과와 수치는 사용자 제공 정보로만 취급했으며, 외부 출판·독립 검증 결과로 간주하지 않았다.

## CAD 위에 simulation intent를 보존하는 방법

### B-rep에서 “형상 특징”을 찾는 것과 “물리 역할”을 찾는 것은 다른 문제다

B-rep은 곡면과 곡선의 기하 및 face-edge-coedge 등의 위상 관계를 갖기 때문에, 메시나 point cloud보다 CAD 생성 맥락을 더 직접적으로 활용할 수 있다. Lambourne, Willis, Jayaraman, Sanghi, Meltzer, Shayani의 **BRepNet**은 B-rep 자체에서 message passing을 수행하고, Fusion 360 Gallery의 35,858개 모델에 대해 extrude, cut, fillet, chamfer, revolve 등의 face 생성 연산을 분할하는 benchmark를 공개했다. 논문은 B-rep 기반 방법이 mesh/point-cloud 기반 대안보다 해당 segmentation task에서 더 높은 정확도를 보였다고 보고한다. 그러나 이 label은 **CAD modeling operation**이며, “벽”, “입구”, “열접촉면”, “증발면” 같은 물리 역할이 아니다. Joseph G. Lambourne et al., 2021, *CVPR*, pp. 12773–12782. [1](https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html) [12](https://openaccess.thecvf.com/content/CVPR2021/papers/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.pdf)  
URL: https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html

이 구분은 귀사의 architecture에서 특히 중요하다. 원통형 vessel과 연결된 작은 원형 face를 “port 후보”로 분류하는 것은 geometry inference로 가능하지만, 그 포트가 진공 펌프 suction인지, vent인지, 센서 tap인지, recirculation return인지까지 형상만으로 유일하게 결정하는 것은 일반적으로 불가능하다. 같은 형상이 서로 다른 운전 목적을 가질 수 있기 때문이다. 따라서 **물리적 role은 inference 결과가 아니라, 우선 명시 속성으로 받아들이고 누락된 경우에만 후보를 추론하는 것이 안전하다.** 최근 CAD–CAE 자동화 연구도 boundary-condition face selection을 별도의 feature-recognition 문제로 다루며, 형상 자체가 모든 해석 의도를 결정한다고 가정하지 않는다. Kwangmin Chun, Seungeun Lim, Changmo Yeo, Sangwook Park, Duhwan Mun, 2026, *Journal of Computational Design and Engineering* 13(1), 275–302, DOI 10.1093/jcde/qwaf137. [13](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003301772) [14](https://pure.korea.ac.kr/en/publications/toward-fully-automated-cadcae-integration-through-design-feature-/)  
URL: https://doi.org/10.1093/jcde/qwaf137

### Defeaturing과 fluid-volume extraction은 자동화 가능하지만 해석 의존적이다

CAE용 defeaturing은 CAD의 모든 세부형상을 제거하는 문제가 아니라, **목표 물리량에 미치는 영향이 작은 형상을 식별하여 계산 영역을 변형하는 모델링 결정**이다. Boussuge, Léon, Hahmann, Fine은 B-rep에서 extrusion 기반 생성 과정을 재구성해 FEA idealization에 사용하는 방법을 제시했는데, 이것은 형상에서 생성 graph를 되찾아 해석용 단순화를 수행하는 대표적 접근이다. Flavien Boussuge et al., 2014, *Computer-Aided Design* 46, DOI 10.1016/j.cad.2013.08.020. [15](https://www.sciencedirect.com/science/article/pii/S0010448513001607) [16](https://radar.inria.fr/report/2014/imagine/bibliography.html)  
URL: https://doi.org/10.1016/j.cad.2013.08.020

내부 유체 체적의 extraction은 상용 CAD/CFD 준비 과정에서도 이미 자동 또는 반자동 기능으로 제공된다. 예를 들어 Creo Flow Analysis는 기존 CAD에서 내부 fluid domain을 추출하는 절차를 명시한다. 그러나 leak, 작은 gap, overlapping body, 열린 shell, 다중 cavity, valve 상태 같은 문제가 생기면 “어느 void가 실제 유동 영역인가”가 순수 topology 문제가 아니게 된다. 즉 **watertight closed cavity family에서는 고도로 자동화 가능하지만, arbitrary assembly에서는 sealing intent와 operating state가 필요하다.** [17](https://support.ptc.com/help/creo/creo_pma/r12/usascii/simulate/cfd/Fluiddomainextraction.html)  
URL: https://support.ptc.com/help/creo/creo_pma/r12/usascii/simulate/cfd/Fluiddomainextraction.html

3-D plant assembly에서 실제 계산용 cavity/network를 만드는 연구도 존재하지만 완전 geometry-only는 아니다. 2022년 *Computer-Aided Design*의 tensor-factorisation 기반 CAE preparation 연구는 복잡한 turbine CAD assembly에서 내부 cavity/air-flow network를 다뤘고, Parasolid cellular model과 반자동 준비를 사용했다. 이 종류의 결과는 “복잡한 assembly에서의 추출은 가능”함을 보여주지만, 임의 CAD를 손대지 않고 즉시 물리 network로 변환한다는 근거는 아니다. [18](https://doi.org/10.1016/j.cad.2022.103372)  
URL: https://doi.org/10.1016/j.cad.2022.103372

### Persistent naming은 해결된 문제가 아니라 관리 가능한 문제다

형상 편집 이후 face/edge의 identity가 바뀌는 문제는 CAD 문헌에서 오래된 **persistent naming problem**이다. Kripac은 history-based parametric model을 재평가할 때 이전 버전의 topological entity ID를 새 버전의 대응 entity ID로 매핑하는 메커니즘을 제안했다. 이후의 리뷰에서도 topology splitting, merging 및 geometry/topology 변화 때문에 단일 방법으로 모든 편집을 안정적으로 처리하기 어렵다는 점이 계속 지적된다. Jiri Kripac, 1997, *Computer-Aided Design* 29(2), 113–122; Shahjadi Hisan Farjana & Soonhung Han, 2018, *Alexandria Engineering Journal* 57(4), 2837–2849, DOI 10.1016/j.aej.2018.01.007. [19](https://www.sciencedirect.com/science/article/pii/S0010448596000401) [20](https://researchers.mq.edu.au/en/publications/mechanisms-of-persistent-identification-of-topological-entities-i/)  
URLs: https://www.sciencedirect.com/science/article/pii/S0010448596000401 ; https://doi.org/10.1016/j.aej.2018.01.007

STEP AP242 쪽에서는 이 문제를 산업 데이터 교환 관점에서 다루는 **Persistent IDs Recommended Practice**가 있다. MBx-IF의 현재 Recommended Practices 목록에는 2026년 Persistent IDs v1.8이 있고, AP242 Edition 4에는 UUID 기반 식별 메커니즘이 포함되어 있다. CAx-IF는 이를 공급업체 간 test round에서 검증한다. 하지만 UUID가 있다고 해서 topology-changing edit 후 “새로운 face B가 옛 evaporation face A의 의미적 후계자”라는 사실까지 자동으로 알 수 있는 것은 아니다. UUID는 identity 운반 수단이고, semantic correspondence는 별도 edit history 또는 rematching 정책이 필요하다. [21](https://www.mbx-if.org/home/cax/recpractices/) [22](https://www.mbx-if.org/home/wp-content/uploads/2025/10/rec_pracs_PID_v1.7.pdf) [23](https://www.mbx-if.org/home/cax/implementor-group/)  
URLs: https://www.mbx-if.org/home/cax/recpractices/ ; https://www.mbx-if.org/home/wp-content/uploads/2025/10/rec_pracs_PID_v1.7.pdf

귀사에는 `persistent_geometry_id`와 `semantic_role_id`를 분리하는 것이 적합하다. 전자는 CAD entity lineage이고, 후자는 “vacuum_volume_1 / heat_contact_A / wet_surface_B” 같은 물리적 역할이다. geometry ID가 재생성되어도 semantic role을 재매핑하고, confidence가 낮으면 자동으로 silent reassignment하지 않는 정책이 더 안전하다. 이는 표준 요구사항이 아니라 이 연구를 바탕으로 한 **권고 설계**다.

### 표준들은 서로 다른 계층을 담당한다

**STEP AP242**의 현재 발행판은 ISO 10303-242:2025, Edition 4이며 2025년 8월 발행되었다. 범위에는 mechanical product, product-data management, functional/physical/system/zonal breakdown, 장기 보관·retrieval 등이 포함된다. 즉 형상과 제품구조·속성을 교환하는 backbone으로 적합하다. 2026년에는 Edition 5 위원회 초안 작업이 진행 중이다. [24](https://www.iso.org/standard/84300.html) [25](https://www.iso.org/standard/93277.html)  
URL: https://www.iso.org/standard/84300.html

**STEP AP209**는 ISO 10303-209:2014 Edition 2이고 2023년에 재확인되어 현재판으로 유지되고 있다. AP209의 목적은 multidisciplinary analysis and design 데이터 교환이며, 관련 AP209 자료는 finite element node/element/edge/face/volume을 product geometry와 명시적으로 연계하고 FE model version을 product version에 연결할 수 있다고 설명한다. 따라서 귀사의 “CAD entity ↔ analysis entity ↔ result” traceability에는 AP242만 쓰는 것보다 AP209 개념을 병행하는 편이 더 직접적이다. [26](https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/97/59780.html) [7](https://www.ap209.org/introduction.html) [27](https://www.ap209.org/main-concepts.html)  
URLs: https://www.iso.org/standard/59780.html ; https://www.ap209.org/introduction.html

**SysML v2**는 2025년 9월 formal version 2.0이 채택되었고, KerML이 의미·문법 foundation을 제공하며 API/Services 규격도 함께 마련되었다. SysML v2에는 geometry, quantities/units, requirements 등의 machine-readable domain libraries가 제공된다. 따라서 “CAD face 자체”의 저장 형식보다는 **system intent, requirements, operating modes, physical architecture, validation requirement**를 표현하는 상위 계층에 적합하다. [8](https://www.omg.org/spec/SysML/2.0) [28](https://www.omg.org/news/releases/pr2025/07-21-25.htm)  
URL: https://www.omg.org/spec/SysML/2.0/

**FMI 3.0.2**는 실행 가능한 모델 구성요소의 교환 인터페이스이며 Model Exchange, Co-Simulation 및 Scheduled Execution을 정의한다. **SSP 2.0.1**, 2026-05-05, 는 system structure와 parameterization을 tool-independent package로 교환하며, SSP 2.0부터 FMI 3.0 및 Modelica component와 abstract simulation architecture를 지원한다. 따라서 귀사의 “선택된 physics model을 실행 단위로 묶는 계층”에는 FMI, “여러 실행 단위를 연결하고 파라미터화하는 계층”에는 SSP가 자연스럽다. [9](https://fmi-standard.org/docs/3.0.2/) [4](https://ssp-standard.org/docs/2.0.1/) [29](https://ssp-standard.org/news/2024-12-20-ssp-2-0-release/)  
URLs: https://fmi-standard.org/docs/3.0.2/ ; https://ssp-standard.org/docs/2.0.1/

여기에 SSP-LS-Traceability 1.0.0은 2025-08-29 출시되어 simulation task의 traceability를 지원한다. 귀사의 asset binding, model provenance, replay metadata에 직접 참고할 가치가 있다. [30](https://ssp-standard.org/ssp-ls-traceability/1.0.0/)  
URL: https://ssp-standard.org/ssp-ls-traceability/1.0.0/

**확립된 것:** 각 표준은 product geometry/analysis/system architecture/executable component/traceability의 서로 다른 계층을 표현할 수 있다. **확립되지 않은 것:** AP242+AP209+SysML+SSP를 연결한다고 해서 자동으로 physics model이 선택되는 것은 아니다. 그 선택 정책은 별도 knowledge layer가 담당해야 한다.

## 3-D 형상에서 lumped·1-D 모델을 자동 생성하는 수준

### 열 네트워크는 제한된 geometry family에서 가장 성숙한 축에 속한다

기본 lumped thermal network는 연속 열전도 문제를 thermal resistance와 capacitance로 집약한다. 균질한 1-D conduction element에서는

\[
R_{\mathrm{cond}}=\frac{L}{kA}\quad[\mathrm{K/W}],
\]

\[
C_{\mathrm{th}}=\rho c_p V\quad[\mathrm{J/K}],
\]

이고 node \(i\)의 에너지 수지는 보통

\[
C_i\frac{dT_i}{dt}
=\sum_j\frac{T_j-T_i}{R_{ij}}+\dot Q_i
\]

형태가 된다. 이 형태의 mesh-based thermal equivalent circuit를 형상과 물성으로 자동 구성하는 방법은 전기기계 분야에서 실험까지 검증되었다. Simpson, Wrobel, Mellor는 3-D geometry를 열 equivalent circuit로 자동 parameterization하고 linear actuator 실험으로 검증했다. Nick Simpson, Rafal Wrobel, Philip H. Mellor, 2014, *IEEE Transactions on Magnetics* 50(2), 7006504, DOI 10.1109/TMAG.2013.2282047. [31](https://research-information.bris.ac.uk/en/publications/an-accurate-mesh-based-equivalent-circuit-approach-to-thermal-mod/)  
URL: https://doi.org/10.1109/TMAG.2013.2282047

그러나 이 성공은 “모든 CAD의 적합한 thermal lumping을 자동 발견”했다는 의미가 아니다. 필요한 node partition, anisotropy, contact resistance, convection/radiation boundary, Biot number가 큰 영역에서의 내부 gradient 처리 방식에 따라 저차화 오차가 달라진다. **귀사에서 자동 thermal network를 신뢰하려면 geometry decomposition rule과 model reduction error를 각각 검증해야 한다.** 공개된 연구에서 arbitrary industrial solids 전체에 대해 universal error bound를 제시한 근거는 **not found**다.

열 lumping 여부를 판단할 때는 고전적인 Biot number,

\[
Bi=\frac{hL_c}{k},
\]

를 사용할 수 있으나 \(Bi<0.1\)이라는 기준은 “내부 온도 구배를 무시할 수 있다”는 lumped-capacitance 근사의 통상적인 공학 기준이지, 모든 geometry와 transient에 대한 보편적 허용오차가 아니다. 귀사의 acceptance threshold로 쓸 경우에는 별도의 사내 검증 기준으로 명시하는 편이 맞다.

### 배관망 자동 생성은 “의미 있는 plant model”에서는 상당히 실증되어 있다

귀사의 목표와 가장 직접적으로 가까운 공개 선행연구는 Santillán Martínez, Sierla, Karhela, Lappalainen, Vyatkin의 2018년 연구다. 이들은 machine-readable **3-D plant model**에서 process structure, dimensions, connectivity 및 piping information을 추출하고, dynamic thermal-hydraulic process simulation model을 자동 생성하여 laboratory process의 실험 데이터 및 기존 설계 데이터 기반 simulation model과 비교했다. Gerardo Santillán Martínez et al., 2018, *IEEE Access* 6, DOI 10.1109/ACCESS.2018.2865206. [2](https://research.aalto.fi/en/publications/automatic-generation-of-a-high-fidelity-dynamic-thermal-hydraulic/) [32](https://acris.aalto.fi/ws/portalfiles/portal/27673844/ELEC_Martinez_Automated_Genration_IEEE_ACCESS_2018.pdf)  
URL: https://doi.org/10.1109/ACCESS.2018.2865206

이 결과가 중요한 이유는 “3-D → 1-D system model”이 연구 단계에서 실제로 가능함을 보여주기 때문이다. 반대로 제한점도 분명하다. 입력은 raw arbitrary B-rep가 아니라 plant semantics가 있는 3-D plant model이고, 연구 대상 physics와 component vocabulary가 제한되어 있다. 논문이 보고한 실험 비교의 **단일 보편 RMSE 또는 상대오차 수치는 검색한 authoritative metadata에서 확인되지 않았으므로 not found**로 둔다. 따라서 해당 논문을 “몇 % 정확도의 범용 CAD-to-system solver”로 인용하면 과장이다.

배관 pressure loss의 표준적인 1-D 식은 Darcy–Weisbach와 fitting loss를 합한

\[
\Delta p
=
f\frac{L}{D}\frac{\rho v^2}{2}
+
\sum_i K_i\frac{\rho v^2}{2},
\]

이다. \(\Delta p\)는 Pa, \(f\)와 \(K_i\)는 무차원, \(L,D\)는 m, \(\rho\)는 kg/m³, \(v\)는 m/s다. 2025 **ASHRAE Handbook—Fundamentals, Chapter 22 “Pipe and Tube Design”**은 Darcy–Weisbach를 fully developed flow의 Newtonian fluid에 적용하며, fitting loss는 \(K\rho v^2/2\)로 다룬다. 같은 장에서 25 mm 90° threaded elbow의 예시 \(K=1.5\)가 제시되지만, ASHRAE는 대부분 fitting의 \(K\)가 Reynolds number에 따라 달라지고 다중 elbow spacing도 손실에 영향을 준다고 명시한다. [33](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx) [34](https://handbook.ashrae.org/handbooks/F25/IP/f25_Ch22/f25_Ch22_ip.aspx)  
URL: https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx

따라서 귀사의 현재 “straight pipe + single circular elbow + fixed total flow” family에서는 geometry-driven 1-D reduction을 상당히 안정적으로 만들 수 있지만, **closely spaced elbows를 독립 \(K_i\)의 단순 합으로 취급하는 것은 일반적으로 보증되지 않는다.** ASHRAE Chapter 22가 2·3개 elbow 조합과 spacing 영향을 별도로 언급하는 이유가 이것이다. 모든 elbow에 적용되는 하나의 \(K\) 범위는 **not found**이며, 형상, \(r/D\), Re 및 주변 fittings에 따라 달라진다. [33](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx)

### 진공 conductance network는 물리식은 성숙했지만 CAD 자동추출 근거가 부족하다

진공에서 throughput \(Q\)와 압력차를 연결하는 conductance는

\[
C=\frac{Q}{P_1-P_2}
\]

로 정의할 수 있고, parallel conductance는

\[
C_{\rm eq}=\sum_iC_i,
\]

series에서는

\[
\frac1{C_{\rm eq}}=\sum_i\frac1{C_i}
\]

로 결합된다. CERN의 2024 vacuum monograph는 molecular-flow vacuum system에서 이런 network 표현을 사용한다. [35](https://cds.cern.ch/record/2929324/files/document.pdf)  
URL: https://cds.cern.ch/record/2929324/files/document.pdf

긴 원형관의 molecular-flow conductance는

\[
C
=
\frac{1}{6}
\sqrt{\frac{2\pi RT}{M}}
\frac{D^3}{L}
\]

의 형태이며, 공기 실온에 대해 널리 쓰는 engineering form은

\[
C_{\rm air}\,[\mathrm{L/s}]
\approx
12.1
\frac{D^3[\mathrm{cm^3}]}{L[\mathrm{cm}]}
\]

이다. CERN 자료는 이 관계를 molecular-flow regime에 제시한다. 긴 관 근사의 적용 한계는 일반적으로 \(L\gg D\) 조건이며, 해당 단순식은 viscous/transitional regime에 그대로 적용해서는 안 된다. [36](https://cds.cern.ch/record/2721872/files/CERN-ACC-2020-0009.pdf) [37](https://indico.cern.ch/event/1483926/contributions/6252879/attachments/3143597/5580074/Vacuum_Seidel_noQ.pdf)  
URLs: https://cds.cern.ch/record/2721872/files/CERN-ACC-2020-0009.pdf ; https://cds.cern.ch/record/2929324/files/document.pdf

따라서 vessel volume, cylindrical tube, orifice, pump port가 명확히 태깅된 CAD family에서는 그래프 생성 자체는 어렵지 않다. chamber를 capacitance-like gas volume node로, tube/orifice를 conductance edge로, pump를 pressure-dependent sink로 바꾸면 된다. 하지만 **arbitrary B-rep vacuum system에서 port, valve, conductance-limiting passage를 자동 인식하고 그 network reduction의 predictive error까지 공개 benchmark로 검증한 연구는 이번 조사에서 not found**다. 귀사의 vacuum 자동화는 따라서 선행 물리식 측면에서는 강하지만, “CAD-to-network automation의 검증”은 독자적인 기여 가능성이 큰 영역이다.

### 문서화된 정확도를 해석할 때 주의할 점

자동 1-D 생성 분야의 문헌은 주로 세 부류다. 첫째, 특정 component family에서 FEM 또는 실험과 비교한 thermal equivalent circuit; 둘째, semantics가 풍부한 plant model에서 process network를 자동 생성한 사례; 셋째, CAD/graph에서 Modelica network를 생성하는 연구다. 이들은 모두 유용하지만 **“자동 생성 정확도”와 “물리 모델 예측 정확도”를 혼합하면 안 된다.**

예를 들어 connectivity가 100% 맞아도 잘못된 heat-transfer coefficient가 들어가면 예측은 틀릴 수 있고, 반대로 topology extraction에서 일부 수동 보정이 있었더라도 physics prediction은 매우 정확할 수 있다. 그러므로 귀사는 geometry extraction score와 prediction score를 별도로 관리해야 한다.

## 어떤 물리모델을 고를 것인가: 규칙, 온톨로지, 학습 모델

### Rule-based와 KBE는 여전히 산업적으로 가장 설명 가능하다

Knowledge-Based Engineering은 CAD와 engineering rules를 연결해 반복 설계·해석을 자동화하는 오래된 방법이다. La Rocca의 2012년 리뷰는 KBE를 engineering knowledge를 소프트웨어에 형식화해 재사용하는 기술로 정리하며, 전용 KBE platform 및 knowledge capture의 역할을 설명한다. Gianfranco La Rocca, 2012, *Advanced Engineering Informatics* 26(2), 159–179, DOI 10.1016/j.aei.2012.02.002. [38](https://doi.org/10.1016/j.aei.2012.02.002) [39](https://www.sciencedirect.com/science/article/pii/S1474034612000092)  
URL: https://doi.org/10.1016/j.aei.2012.02.002

귀사의 경우 rule engine은 다음과 같은 형태가 가장 현실적이다.

\[
(\text{region type},\ \text{geometry scales},\ \text{material},\ \text{BC},\ \text{regime indicators})
\rightarrow
\text{candidate model set}
\]

예를 들어 gas-filled sealed region + pump port + low-pressure target이면 vacuum model 후보, porous solid + exposed surface + humidity boundary면 diffusion/evaporation model 후보, long slender fluid region이면 1-D pipe model 후보가 된다. 여기서 Reynolds, Knudsen, Biot 같은 dimensionless number가 validity gate 역할을 한다. 이 방식의 장점은 선택 이유와 적용범위를 명시할 수 있고, 잘못된 자동 선택을 “unsupported”로 거부하기 쉽다는 점이다. 이는 KBE 문헌과 귀사 요구에서 도출한 **권고**, 특정 국제 표준의 의무 규칙은 아니다.

### Ontology는 “물리 선택 자체”보다 선택 가능한 지식의 구조화에 강하다

**OntoCAPE**는 Morbach, Wiesner, Marquardt가 개발한 heavyweight ontology로, process engineering의 plant, process, mathematical modeling 등의 지식을 소프트웨어 간 공유·재사용하도록 설계되었다. Jan Morbach, Andreas Wiesner, Wolfgang Marquardt, 2009, *Computers & Chemical Engineering* 33(10), 1546–1556, DOI 10.1016/j.compchemeng.2009.01.019. [40](https://www.sciencedirect.com/science/article/pii/S0098135409000362)  
URL: https://doi.org/10.1016/j.compchemeng.2009.01.019

OntoCAPE의 의미는 “온톨로지를 넣으면 CAD에서 자동으로 올바른 방정식이 나온다”가 아니라, **equipment class, material, process quantity, mathematical model 등의 개념을 machine-readable하게 연결할 수 있다는 것**이다. OntoCAPE 자체에 대해 arbitrary CAD에서 physics model selection 정확도 몇 %라는 공개 benchmark는 **not found**다.

Cheong과 Butscher의 **Physics-based Simulation Ontology (PSO)**는 더 직접적으로 physics-based simulation을 겨냥한다. PSO-Physics는 classical mechanics/PDE 관점의 물리 현상을 solver-independent하게 표현하고, PSO-Sim은 solver-specific simulation information을 표현한다. 논문은 두 solver를 이용한 case study로 재사용성을 보였다. Hyunmin Cheong, Adrian Butscher, 2019, *Journal of Engineering Design* 30, 655–687, DOI 10.1080/09544828.2019.1644301. [3](https://www.tandfonline.com/doi/full/10.1080/09544828.2019.1644301) [41](https://www.research.autodesk.com/publications/physics-based-simulation-ontology-an-ontology-to-support-modelling-and-reuse-of-data-for-physics-based-simulation/)  
URL: https://doi.org/10.1080/09544828.2019.1644301

이 구분은 귀사의 common engine에 매우 잘 맞는다. `PhysicalPhenomenon = heat_conduction`, `GeometryApplicability = slender_pipe`, `Regime = molecular_flow`, `RequiredProperties = {k,rho,mu,...}`, `SolverImplementation = Modelica/FMU/custom`처럼 **현상 ontology와 구현 ontology를 분리**하면, 같은 물리를 여러 engine으로 구현해도 selector가 solver에 종속되지 않는다. 이는 PSO 구조에서 영감을 받은 권고다.

### 최근 LLM·agent는 setup automation에서 빠르게 진전했지만 “물리적 진실 판별기”는 아니다

Dong, Lu, Yang의 2025년 **AutoCFD**는 28,716개의 자연어–OpenFOAM configuration pair로 구성된 NL2FOAM을 사용해 Qwen2.5-7B-Instruct를 fine-tune하고 multi-agent loop로 configuration 생성, 실행, 오류 수정을 자동화했다. 21개 flow case benchmark에서 first-attempt success 82.6%, solution accuracy 88.7%를 보고했다. Zhehao Dong, Zhen Lu, Yue Yang, 2025, *Theoretical and Applied Mechanics Letters* 15(3), 100594, DOI 10.1016/j.taml.2025.100594. [5](https://www.sciencedirect.com/science/article/pii/S2095034925000261) [42](https://www.sciengine.com/doi/10.1016/j.taml.2025.100594)  
URL: https://doi.org/10.1016/j.taml.2025.100594

중요한 제한도 논문 자체에 드러난다. 입력에는 mesh가 필요하며 LLM이 mesh를 신뢰성 있게 생성한다고 가정하지 않는다. 또한 explicit initial-field specification이 성공률을 높인다. 즉 이 성과는 **“자연어 intent → solver configuration” 자동화**에는 강한 증거지만, **“raw CAD → 올바른 physics 발견”**의 증거는 아니다. [42](https://www.sciengine.com/doi/10.1016/j.taml.2025.100594)

Li, Ge, Tang, Liu의 2026년 **ModSolAgent**는 Abaqus scripting을 위한 LLM agent로, structured reasoning, dynamic retrieval, iterative verification을 사용하여 real-world finite-element tasks에서 83.3% success rate를 보고했다. 논문 자체가 hallucination과 논리적 불일치를 핵심 위험으로 제시한다. Zidi Li, Hongwei Ge, Guozhi Tang, Yuxuan Liu, 2026, *IEEE Transactions on Industrial Informatics* 22(6), 4693–4704, DOI 10.1109/TII.2026.3669495. [43](https://ieeexplore.ieee.org/document/11452232/) [44](https://www.dochero.ai/en/library/paper/cn/10_1109-TII_2026_3669495/modsolagent-automated-finite-element-code-generation-for-abaqus-via-llm-based-agent)  
URL: https://doi.org/10.1109/TII.2026.3669495

CAD와 CAE를 더 직접 연결한 Chun et al.의 2026년 연구는 SLM과 prompt engineering으로 문서에서 analysis/validation parameters를 추출하고 design-feature recognition으로 boundary faces를 찾는다. 두 제한된 design-feature 사례에서 parameter extraction 및 boundary selection의 매우 높은 정확도를 보고하지만, 이것은 Ansys 기반 특정 workflow의 prototype이지 arbitrary multiphysics generalization benchmark는 아니다. [13](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003301772) [14](https://pure.korea.ac.kr/en/publications/toward-fully-automated-cadcae-integration-through-design-feature-/)  
URL: https://doi.org/10.1093/jcde/qwaf137

따라서 현재 근거에 가장 부합하는 역할 분담은 **LLM을 physics authority가 아니라 intent/parser/planner/repair assistant로 사용하는 것**이다. 최종 model admission은 dimensionless regime tests, material-property availability, conservation laws, unit checks 및 rule/ontology constraints를 통과해야 한다. 이 구조는 최근 LLM 연구가 보고하는 hallucination failure mode를 줄이는 방향이다. [43](https://ieeexplore.ieee.org/document/11452232/) [42](https://www.sciengine.com/doi/10.1016/j.taml.2025.100594)

## 자동 multi-physics composition의 실제 난점

### Modelica의 acausal composition은 강력하지만 구조적으로 아무 모델이나 붙일 수 있는 것은 아니다

Modelica 3.7은 2026년 5월 공개된 현재 언어 규격으로, heterogeneous physical systems를 differential, algebraic, discrete equations로 표현하며 사용자가 모든 식의 explicit input/output causality를 미리 정할 필요가 없다. 이것은 귀사의 “physics component library를 시스템 수준에서 조립”하는 용도에 매우 적합하다. [45](https://specification.modelica.org/maint/3.7/MLS.html)  
URL: https://specification.modelica.org/maint/3.7/MLS.html

하지만 조립 후의 equation system이 well-posed라는 보장은 없다. Modelica specification 자체가 redundant connector variable을 포함한 loop에서 overconstrained equation system이 생길 수 있으며, 현재 symbolic transformation만으로 추가 정보 없이 모든 불필요한 식을 제거하는 것은 불가능하다고 명시한다. 그래서 `Connections.root`, `branch`, `equalityConstraint` 같은 connection-graph mechanism이 필요하다. [46](https://specification.modelica.org/master/connectors-and-connections.html)  
URL: https://specification.modelica.org/master/connectors-and-connections.html

또한 multiphysics 모델은 high-index DAE를 만들 수 있다. Pantelides의 고전적 algorithm은 nonlinear DAE에서 어떤 식을 미분해야 consistent initialization 조건을 얻을 수 있는지 graph-theoretic 방법으로 찾는다. Constantinos C. Pantelides, 1988, *SIAM Journal on Scientific and Statistical Computing* 9(2), 213–231, DOI 10.1137/0909014. [47](https://epubs.siam.org/doi/abs/10.1137/0909014?journalCode=sijcd4)  
URL: https://doi.org/10.1137/0909014

따라서 selector가 모델을 고른 뒤에는 최소한 **connector dimensionality, flow/potential semantics, structural equation count, algebraic-loop detection, DAE index reduction 가능 여부, initialization consistency**를 별도의 composition validator가 검사해야 한다. “각 component가 단독으로 잘 돌아간다”는 것은 composed system의 solvability를 보장하지 않는다.

### FMI는 연결 규격이지 co-simulation stability algorithm이 아니다

FMI 3.0.2 Co-Simulation에서 FMU는 자체 solver를 가질 수 있고 importer/master가 communication point를 정해 데이터를 교환한다. FMI 3은 intermediate update, early return 및 output derivative 등 advanced master algorithm을 지원하는 interface를 제공한다. 그러나 **어떤 macro-step을 써야 하는지, 어느 coupling을 strong coupling으로 봐야 하는지, 언제 iteration을 해야 하는지를 FMI가 자동 결정해 주지는 않는다.** 그것은 orchestrator의 책임이다. [9](https://fmi-standard.org/docs/3.0.2/) [48](https://fmi-standard.org/faq/)  
URL: https://fmi-standard.org/docs/3.0.2/

Co-simulation에서 subsystem A와 B가 macro-step \(H\) 동안 서로의 오래된 값을 쓰면, coupling error는 각 subsystem의 internal solver error와 별도로 생긴다. 특히 강하게 결합된 thermal-fluid, pressure-flow, mechanical contact처럼 서로의 state가 빠르게 영향을 주는 경우 \(H\)가 크면 불안정하거나 위상·에너지 오류가 커질 수 있다. 일반적인 모든 도메인에 대해 coupling strength를 하나의 수로 판별하고 최적 step을 자동 산출하는 **표준화된 universal algorithm은 not found**다.

다만 연구 수준의 robust strategy는 존재한다. Sadjina, Kyllingstad, Skjong, Pedersen의 **ECCO**는 subsystem 사이 power bond의 energy residual을 coupling-error indicator로 사용해 macro-step을 적응적으로 제어한다. quarter-car benchmark에서 추가 iteration 없이 error를 최대 93% 줄였다고 보고했다. Severin Sadjina et al., 2017, *Engineering with Computers* 33(3), 607–620, DOI 10.1007/s00366-016-0492-8. [49](https://www.sintef.no/en/publications/publication/1402213/)  
URL: https://doi.org/10.1007/s00366-016-0492-8

따라서 귀사의 central engine에서 coupling은 “weak/strong”이라는 정성 label 하나보다는 다음 정보를 갖는 편이 좋다: direct feedthrough 유무, algebraic loop, conserved quantity, characteristic time scale, Jacobian/sensitivity estimate, event density, energy/mass residual, solver rollback capability. 이는 FMI의 interface capability와 co-simulation 연구에서 도출한 **설계 권고**이며 범용 표준 요구사항은 아니다.

### 귀사에는 Modelica 내부 coupling과 FMI 경계 coupling을 다르게 취급하는 편이 유리하다

동일한 물리 네트워크에서 긴밀하게 연결된 pressure/flow 또는 thermal mass/conduction 요소는 가능하면 하나의 equation-based Modelica model 내부에 두는 것이 algebraic consistency와 adaptive integration 측면에서 유리하다. 반대로 vendor solver, 독립 IP, 서로 다른 integration algorithm을 반드시 유지해야 하는 subsystem 사이에서 FMI Co-Simulation을 쓰는 것이 합리적이다. SSP는 그 composition과 parameterization을 저장하는 외곽 container로 사용할 수 있다. SSP 2.0은 FMI 3.0과 Modelica component를 함께 표현하는 방향으로 확장되었다. [29](https://ssp-standard.org/news/2024-12-20-ssp-2-0-release/) [4](https://ssp-standard.org/docs/2.0.1/)  
URLs: https://ssp-standard.org/docs/2.0.1/ ; https://ssp-standard.org/news/2024-12-20-ssp-2-0-release/

이것은 “FMI로 모든 것을 잘게 쪼갤수록 modularity가 높아져 좋다”는 단순한 접근보다 안정적이다. 너무 세밀한 co-simulation partition은 communication latency뿐 아니라 coupling error와 initialization complexity도 증가시킬 수 있다.

## 무엇을 benchmark해야 하는가

### 범용 CAD-to-physics benchmark는 아직 공백에 가깝다

이번 조사에서 **raw STEP/B-rep → region/face intent → physics-model selection → heterogeneous composition → execution → experimentally validated prediction**을 하나의 공개 benchmark로 제공하는 확립된 suite는 **not found**다. 확인되는 공개 benchmark들은 사슬의 일부를 평가한다.

Fusion 360 Gallery segmentation 및 MFCAD 계열은 CAD feature recognition을 평가하지만 physics selection을 평가하지 않는다. [1](https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html) [12](https://openaccess.thecvf.com/content/CVPR2021/papers/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.pdf)

FMI validation은 FMU implementation과 compatibility를 시험할 수 있지만 CAD intent나 predictive physics를 시험하지 않는다. [9](https://fmi-standard.org/docs/3.0.2/)  
URL: https://fmi-standard.org/validation/

NAFEMS code-verification 문제들은 수치 구현의 신뢰성을 평가하는 데 유용하지만 CAD에서 모델을 자동 선택했는지는 다루지 않는다.  
URL: https://www.nafems.org/publications/code-verification/

최근에는 여러 engineering software task를 agent가 수행하는 benchmark와 CAE automation dataset이 나타나고 있으나, 이 분야는 아직 빠르게 변하고 있으며 위의 완전한 CAD-to-validated-physics 문제와 동일하지 않다. 따라서 귀사가 공개 benchmark를 기다리기보다 자체 **layered benchmark**를 만드는 것이 현실적이다.

### “실행 성공” 이외에 최소 다섯 층을 평가해야 한다

첫 번째는 **geometry/semantic reconstruction**이다. 제안 지표는 region precision/recall, face-role precision/recall/F1, adjacency graph 정확도, volume/area/length 상대오차, edit 후 semantic-role persistence율이다. 여기서 geometry-only prediction과 explicitly tagged role 결과를 반드시 별도로 보고해야 한다. CAD feature benchmark가 보여주는 높은 classification score를 physical-role accuracy로 재사용해서는 안 된다. [1](https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html) [20](https://researchers.mq.edu.au/en/publications/mechanisms-of-persistent-identification-of-topological-entities-i/)

두 번째는 **model-selection correctness**다. 각 test case마다 acceptable model family를 전문가가 정의하고, top-1/top-k selection accuracy, unsupported case abstention, false-safe rate, applicable-regime violation rate를 측정하는 것이 좋다. 특히 wrong-model-but-runs를 별도 failure class로 둬야 한다. 온톨로지나 LLM의 setup success rate와 physical predictive validity는 다른 지표다. [3](https://www.tandfonline.com/doi/full/10.1080/09544828.2019.1644301) [5](https://www.sciencedirect.com/science/article/pii/S2095034925000261)

세 번째는 **composition verification**이다. unit/dimension mismatch, connector mismatch, structural singularity, algebraic loop, DAE initialization failure, conservation residual, event synchronization 오류를 기록해야 한다. NASA-STD-7009B는 end-to-end model의 components, capabilities, couplings를 verification 대상으로 포함하고 solution verification에서 numerical errors를 명시적으로 평가하도록 한다. [11](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)  
URL: https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

네 번째는 **numerical predictive verification**이다. mesh/time-step/refinement 또는 reduced-model order에 대해 QoI가 수렴하는지, high-fidelity reference 대비 error가 얼마인지 본다. MAE, RMSE, max absolute error, relative error 외에 mass/energy balance residual을 함께 기록해야 한다. 이 단계는 실험과의 agreement가 아니라 numerical solution 및 reduced-order approximation의 품질이다. NASA-STD-7009B도 numerical error와 empirical validation을 구분한다. [11](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

다섯 번째는 **experimental validation and uncertainty**다. calibration data와 validation data를 분리하고, sensor uncertainty, material-property uncertainty, boundary-condition uncertainty를 포함한 prediction interval을 실험과 비교해야 한다. ASME V&V와 NASA 접근에서 acceptance criterion은 application decision에 맞게 설정해야 하며, 하나의 보편적인 RMSE cutoff가 존재한다고 볼 근거는 없다. NASA-STD-7009B는 acceptance criteria를 program/project가 정의하도록 명시한다. [10](https://standards.nasa.gov/standard/nasa/nasa-std-7009)

따라서 아래 값들은 **제안 acceptance criteria**이며 국제적으로 보편적인 threshold라고 주장해서는 안 된다.

| 평가 층 | 초기 제안 acceptance criterion | 의미 |
|---|---:|---|
| 명시적으로 태그된 face/region 복원 | 100% ID/role 보존 또는 명시적 migration report | 조용한 의미 손실 금지 |
| geometry-only role inference | class별 F1 ≥ 0.95를 목표로 하되 confidence 낮은 경우 abstain | 내부 제품 기준, 보편 기준 아님 |
| graph topology | critical connection precision/recall = 1.0 | 잘못된 물리 연결은 허용하지 않음 |
| model applicability | validity-rule violation = 0 | 예: molecular-flow 식을 viscous regime에 사용 금지 |
| composition | unit/type/structural validation pass = 100% | 실행 전 정적 gate |
| conservation | case별 mass/energy budget tolerance 사전 정의 | solver tolerance와 별도 |
| reduced model | 고충실도 reference와 QoI별 error budget 충족 | physics별 기준 설정 |
| experimental validation | 사전 등록한 QoI tolerance 및 uncertainty coverage 충족 | calibration data와 분리 |
| save/restore | 동일 state 재실행 시 정해진 numerical reproducibility tolerance 충족 | replay 성능 검증 |

이 수치 중 F1 0.95 등은 **귀사 내부 개발용으로 제안한 값**일 뿐 문헌에서 보편 threshold를 가져온 것이 아니다. 실험 accuracy tolerance는 아직 귀사의 독립 실험 근거가 부족하므로 고정적인 온도·수분 RMSE 숫자를 여기서 제안하지 않는다.

## 현실적인 단계별 로드맵

### 가까운 단계: fixed geometry families를 “완전 자동”에 가깝게 만든다

가장 현실적인 첫 단계는 이미 귀사가 다루는 family를 명시적 schema로 고정하는 것이다. vessel, cylindrical port, pump, solid body, thermal contact, straight pipe, known elbow, porous body, exposed surface, blind channel처럼 **topological archetype를 제한**한다. CAD에는 persistent UUID와 simulation-role attribute를 저장하고, STEP import 시 role이 없으면 geometry recognizer가 후보만 제안한다. AP242/AP209 계층은 geometry/product↔analysis traceability에 사용한다. [6](https://www.iso.org/cms/%20render/live/en/sites/isoorg/contents/data/standard/08/43/84300.html?browse=tc) [7](https://www.ap209.org/introduction.html) [22](https://www.mbx-if.org/home/wp-content/uploads/2025/10/rec_pracs_PID_v1.7.pdf)

이 단계에서 model selector는 deterministic rule table이 중심이어야 한다. 예를 들어 vacuum에서는 Knudsen/pressure regime, piping에서는 Re 및 geometry validity, thermal network에서는 characteristic length와 required spatial resolution을 gate로 사용한다. LLM은 문서의 material/BC 추출과 missing metadata 탐지에는 사용하되 model admission을 단독 결정하지 않는다. 최근 AutoCFD/ModSolAgent의 성과와 hallucination 한계를 고려하면 이 역할 분담이 현재 근거에 가장 잘 맞는다. [42](https://www.sciengine.com/doi/10.1016/j.taml.2025.100594) [43](https://ieeexplore.ieee.org/document/11452232/)

**현실성:** 높음. 1–2개의 CAD exporter와 제한된 geometry vocabulary라면 산업적으로 구현 가능한 범위다. 선행연구가 plant-model→thermal-hydraulic model 및 CAD-feature→CAE setup의 핵심 요소를 이미 입증했다. [2](https://research.aalto.fi/en/publications/automatic-generation-of-a-high-fidelity-dynamic-thermal-hydraulic/) [13](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003301772)

### 다음 단계: topology는 자유롭게, component vocabulary는 제한한다

두 번째 단계에서는 임의의 branch graph를 허용하되 component 종류를 pipe, elbow, tee, valve, vessel, pump, heater 등으로 제한한다. 핵심 문제는 B-rep에서 centerline/network graph를 얻고, junction과 fitting을 분해하며, 각 fitting의 interaction validity를 판단하는 것이다.

귀사의 open item인 arbitrary 3-D pipe networks는 여기에서 해결할 수 있다. 그러나 “인접 elbow 각각에 isolated \(K\)를 붙여 더한다”는 규칙은 spacing 효과 때문에 일반화에 한계가 있다. 따라서 `isolated-fitting model`, `compound-fitting correlation`, `3-D CFD fallback`의 3단계 fidelity policy가 필요하다. ASHRAE가 fitting \(K\)의 Reynolds-number 의존성과 multi-fitting spacing effect를 기록하고 있다는 점이 이 policy의 근거다. [33](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx)

**현실성:** 중간~높음. topology extraction은 어렵지만 물리 vocabulary가 제한되어 있으면 구현할 수 있다. 문제는 geometry recognition보다 fitting database와 applicability metadata의 품질이다.

### 그다음 단계: 물리현상 ontology와 model registry를 독립시킨다

세 번째 단계에서는 geometry classifier가 직접 `Modelica.SomeClass`를 반환하지 않도록 한다. 대신

`CAD/intent → physical phenomenon graph → candidate mathematical models → implementation registry`

의 4계층으로 나눈다.

예를 들어 `wet porous solid`이라는 physical concept에서 `Fickian diffusion`, `heat+mass coupled diffusion`, `surface mass-transfer limited`, `sorption equilibrium/non-equilibrium` 후보를 만들고, operating regime과 required QoI에 따라 하나를 고른 뒤에야 `own compact model`, `Modelica component`, `external FMU` 중 구현을 고른다. OntoCAPE와 PSO는 바로 이런 solver-independent knowledge representation의 선례를 제공한다. [40](https://www.sciencedirect.com/science/article/pii/S0098135409000362) [3](https://www.tandfonline.com/doi/full/10.1080/09544828.2019.1644301)

각 model registry entry에는 최소한 governing equations, state variables, parameters와 units, domain assumptions, dimensionless applicability, required boundary data, conservation laws, initialization requirements, expected error evidence, validation references를 넣는 것이 좋다.

**현실성:** 높음. 기술 난점보다 knowledge engineering 비용이 크다. OntoCAPE가 지적하듯 generic ontology의 재사용성과 task-specific usability 사이에 trade-off가 있다. [50](https://publications.rwth-aachen.de/record/94512?ln=en)

### 이후 단계: arbitrary surface topology와 adaptive fidelity

네 번째 단계부터는 “임의 topology”가 실제 연구 문제에 가깝다. 표면 반응/흡착에서는 단순히 surface area만 알면 되는 uniform model과, surface concentration gradient 및 pore/channel diffusion이 중요한 spatial model을 자동 구분해야 한다. 또한 반응열이 있으면 surface reaction → solid conduction → gas convection의 coupling이 생긴다.

이 단계의 핵심은 고충실도 solver를 항상 쓰는 것이 아니라 **model inadequacy detector**를 만드는 것이다. 저차 모델의 validity indicator가 깨지면 자동으로 더 높은 fidelity로 승격하고, 그 결과로 reduced model을 재보정하는 방식이 현실적이다. “형상만 보고 처음부터 최적 fidelity를 완벽히 고르는” 범용 방법에 대한 공개 검증은 **not found**다.

**현실성:** 중간. 제한된 phenomenon ontology와 명시적 BC가 있으면 가능하지만, geometry-only generalization은 아직 연구적이다.

### 최종 단계: arbitrary process-independent automation은 장기 목표다

“임의 STEP 파일을 넣으면 시스템이 공정을 스스로 이해하고 모든 physics를 찾는다”는 단계에는 **underdetermination** 자체가 존재한다. 같은 vessel geometry가 진공, 가압, 열처리, 세정, 반응 등 여러 용도로 사용될 수 있고, 같은 face가 운전 mode에 따라 inlet/outlet/wall이 될 수 있다. 이 문제는 더 좋은 geometry AI만으로 없앨 수 없다. SysML/STEP attribute 또는 사용자/PLM intent가 필요하다. [8](https://www.omg.org/spec/SysML/2.0) [6](https://www.iso.org/cms/%20render/live/en/sites/isoorg/contents/data/standard/08/43/84300.html?browse=tc)

따라서 현실적인 “process-independent common engine”의 정의는 **process-independent inference**가 아니라 **process-independent orchestration architecture**가 되어야 한다. 즉 common engine은 units, time, coordinates, state ownership, coupling, provenance, validation, replay와 generic physical concepts를 담당하고, process adapter가 material law, boundary intent, correlations, calibration과 allowed model family를 제공하는 구조다. 이 구조는 사용자에게서 제공된 현재 architecture와도 일치하며, 현재 표준과 문헌이 지지하는 범위에 가장 가깝다.

## 근거의 공백과 현재 결정해야 할 사항

가장 큰 근거 공백은 네 가지다. 첫째, **arbitrary B-rep에서 physical boundary roles를 general-purpose로 추론한 공개 benchmark가 없다.** 제조 feature segmentation benchmark는 존재하지만 physical intent benchmark는 아니다. [1](https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html)

둘째, **CAD에서 자동 생성한 vacuum conductance network의 end-to-end experimental accuracy benchmark를 찾지 못했다.** conductance physics 자체는 CERN 등의 authoritative 자료로 잘 확립되어 있으나 geometry extraction과 network reduction의 자동화 검증은 별도 문제다. [35](https://cds.cern.ch/record/2929324/files/document.pdf)

셋째, ontology나 LLM 연구는 “solver input generation”, “knowledge representation”, “specific CAE workflow”에서 성과를 보여주지만 **physics-model choice의 calibration된 probability와 실제 prediction error 사이의 관계를 공개적으로 검증한 자료는 not found**다. [3](https://www.tandfonline.com/doi/full/10.1080/09544828.2019.1644301) [42](https://www.sciengine.com/doi/10.1016/j.taml.2025.100594) [43](https://ieeexplore.ieee.org/document/11452232/)

넷째, FMI/SSP에는 **universal coupling-strength classifier나 universal macro-step selector가 없다.** FMI는 advanced master algorithm이 사용할 인터페이스를 제공할 뿐이며, adaptive co-simulation 전략은 ECCO 같은 별도 연구 알고리즘 영역이다. [48](https://fmi-standard.org/faq/) [49](https://www.sintef.no/en/publications/publication/1402213/)

따라서 지금 결정해야 할 설계 원칙은 다음과 같다. 이는 문헌을 바탕으로 한 **권고안**이지 표준 의무사항은 아니다.

1. **Intent precedence:** explicit semantic tag > CAD feature inference > ML suggestion 순으로 우선순위를 둔다.
2. **Abstention을 정상 동작으로 취급:** confidence가 낮은 경우 억지로 모델을 선택하지 말고 `unsupported / needs intent` 상태를 낸다.
3. **Model registry에 validity domain을 필수화:** 방정식만 저장하지 않고 regime, geometry assumptions, required properties, validation evidence를 저장한다.
4. **선택과 예측을 별도 검증:** selector가 옳게 골랐는지와 선택 모델이 실제 데이터를 맞추는지를 다른 시험으로 둔다.
5. **FMI boundary는 physics boundary와 같지 않게 설계:** 강결합 subsystem은 가능한 equation-based domain 안에 두고 FMI는 실제 tool/IP 경계에 사용한다.
6. **persistent ID와 semantic role을 분리:** topology edit 이후 silent misbinding을 가장 위험한 failure로 취급한다.
7. **validation tolerance는 사전 등록:** 내부 데이터에 맞춰 threshold를 사후 조정하지 않고, QoI별 acceptance criterion과 uncertainty budget을 validation 전에 고정한다. NASA-STD-7009B도 acceptance criteria를 program/project가 정하도록 요구한다. [10](https://standards.nasa.gov/standard/nasa/nasa-std-7009)

## 핵심 참고문헌과 URL

표준·공식 문서는 ISO 10303-242:2025, *Managed model-based 3D engineering*, Edition 4, https://www.iso.org/standard/84300.html ; ISO 10303-209:2014, *Multidisciplinary analysis and design*, Edition 2, https://www.iso.org/standard/59780.html ; MBx-IF CAx Recommended Practices, https://www.mbx-if.org/home/cax/recpractices/ ; OMG SysML 2.0, https://www.omg.org/spec/SysML/2.0/ ; FMI 3.0.2, https://fmi-standard.org/docs/3.0.2/ ; SSP 2.0.1, https://ssp-standard.org/docs/2.0.1/ ; SSP-LS-Traceability 1.0.0, https://ssp-standard.org/ssp-ls-traceability/1.0.0/ 이다. [24](https://www.iso.org/standard/84300.html) [26](https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/97/59780.html) [21](https://www.mbx-if.org/home/cax/recpractices/) [8](https://www.omg.org/spec/SysML/2.0) [9](https://fmi-standard.org/docs/3.0.2/) [4](https://ssp-standard.org/docs/2.0.1/) [30](https://ssp-standard.org/ssp-ls-traceability/1.0.0/)

CAD·CAE 자동화의 핵심 논문은 Lambourne et al., 2021, *CVPR*, “BRepNet”, https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html ; Kripac, 1997, *Computer-Aided Design* 29(2), “A mechanism for persistently naming topological entities…”, https://www.sciencedirect.com/science/article/pii/S0010448596000401 ; Boussuge et al., 2014, *Computer-Aided Design* 46, DOI https://doi.org/10.1016/j.cad.2013.08.020 ; Santillán Martínez et al., 2018, *IEEE Access* 6, DOI https://doi.org/10.1109/ACCESS.2018.2865206 이다. [1](https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html) [19](https://www.sciencedirect.com/science/article/pii/S0010448596000401) [15](https://www.sciencedirect.com/science/article/pii/S0010448513001607) [2](https://research.aalto.fi/en/publications/automatic-generation-of-a-high-fidelity-dynamic-thermal-hydraulic/)

Knowledge/model-selection 측의 주요 논문은 Morbach, Wiesner, Marquardt, 2009, *Computers & Chemical Engineering* 33(10), DOI https://doi.org/10.1016/j.compchemeng.2009.01.019 ; Cheong & Butscher, 2019, *Journal of Engineering Design* 30, DOI https://doi.org/10.1080/09544828.2019.1644301 ; La Rocca, 2012, *Advanced Engineering Informatics* 26(2), DOI https://doi.org/10.1016/j.aei.2012.02.002 이다. [40](https://www.sciencedirect.com/science/article/pii/S0098135409000362) [3](https://www.tandfonline.com/doi/full/10.1080/09544828.2019.1644301) [38](https://doi.org/10.1016/j.aei.2012.02.002)

최근 AI automation 근거로는 Dong, Lu, Yang, 2025, *Theoretical and Applied Mechanics Letters* 15(3), DOI https://doi.org/10.1016/j.taml.2025.100594 ; Chun et al., 2026, *Journal of Computational Design and Engineering* 13(1), DOI https://doi.org/10.1093/jcde/qwaf137 ; Li et al., 2026, *IEEE Transactions on Industrial Informatics* 22(6), DOI https://doi.org/10.1109/TII.2026.3669495 가 있다. 이들은 각각 CFD setup, CAD–CAE workflow, Abaqus scripting 자동화에서 좋은 결과를 보여주지만 arbitrary CAD-to-multiphysics model selection의 증거로 확대해석해서는 안 된다. [42](https://www.sciengine.com/doi/10.1016/j.taml.2025.100594) [13](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003301772) [43](https://ieeexplore.ieee.org/document/11452232/)

물리식과 numerical composition의 주요 authoritative source는 **2025 ASHRAE Handbook—Fundamentals, Chapter 22 “Pipe and Tube Design”**, https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx ; CERN Yellow Reports Monographs **CERN-2024-003**, https://cds.cern.ch/record/2929324/files/document.pdf ; Modelica Language Specification 3.7, https://specification.modelica.org/maint/3.7/MLS.html ; Pantelides, 1988, *SIAM Journal on Scientific and Statistical Computing*, DOI https://doi.org/10.1137/0909014 ; Sadjina et al., 2017, *Engineering with Computers*, DOI https://doi.org/10.1007/s00366-016-0492-8 이다. [33](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx) [35](https://cds.cern.ch/record/2929324/files/document.pdf) [45](https://specification.modelica.org/maint/3.7/MLS.html) [47](https://epubs.siam.org/doi/abs/10.1137/0909014?journalCode=sijcd4) [49](https://www.sintef.no/en/publications/publication/1402213/)

마지막으로 V&V의 상위 기준으로는 NASA-STD-7009B, 2024, *Standard for Models and Simulations*, https://standards.nasa.gov/standard/nasa/nasa-std-7009 를 권한다. 이 표준은 numerical verification, empirical validation, uncertainty·credibility를 분리하고 acceptance criteria를 해당 program/project가 정의하도록 한다. [10](https://standards.nasa.gov/standard/nasa/nasa-std-7009) [11](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf)

## 귀사 사례에 대한 최종 권고

| 귀사 사례에 대한 권고 | 직접적인 근거 |
|---|---|
| STEP를 단순 geometry carrier가 아니라 persistent IDs + role attributes + product/analysis traceability carrier로 사용 | ISO 10303-242:2025; AP209; MBx-IF Persistent IDs [24](https://www.iso.org/standard/84300.html) [7](https://www.ap209.org/introduction.html) [22](https://www.mbx-if.org/home/wp-content/uploads/2025/10/rec_pracs_PID_v1.7.pdf) |
| geometry-only physics inference를 목표로 하지 말고 explicit intent를 우선시 | CAD feature benchmark는 modeling operation을 인식할 뿐 physical intent를 보장하지 않음; BRepNet, Chun et al. [1](https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html) [13](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003301772) |
| fixed vessel/pipe/solid/channel family부터 완전 자동화하고 topology freedom을 단계적으로 늘릴 것 | Santillán Martínez et al.의 semantics-rich 3-D plant → thermal-hydraulic model 자동화가 가장 가까운 선례 [2](https://research.aalto.fi/en/publications/automatic-generation-of-a-high-fidelity-dynamic-thermal-hydraulic/) |
| 모델 선택은 rule + ontology를 authoritative layer로 하고 LLM은 intent extraction·setup·repair에 제한 | OntoCAPE, PSO, AutoCFD, ModSolAgent [40](https://www.sciencedirect.com/science/article/pii/S0098135409000362) [3](https://www.tandfonline.com/doi/full/10.1080/09544828.2019.1644301) [42](https://www.sciengine.com/doi/10.1016/j.taml.2025.100594) [43](https://ieeexplore.ieee.org/document/11452232/) |
| 각 모델에 validity regime과 fallback을 등록하고, 임의 fitting/interacting elbows에서 단순 \(K\) 합산을 강제하지 말 것 | 2025 ASHRAE Handbook—Fundamentals, Ch. 22 [33](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx) |
| vacuum은 검증된 conductance physics를 활용하되 CAD→network 변환 정확도는 별도 사내 benchmark로 검증 | CERN-2024-003; 공개 end-to-end CAD vacuum benchmark는 not found [35](https://cds.cern.ch/record/2929324/files/document.pdf) |
| 긴밀한 물리 coupling은 가능하면 Modelica equation system 안에 두고, FMI는 tool/IP 경계에 사용 | Modelica 3.7의 acausal DAE composition, FMI 3.0.2의 co-simulation 역할 [45](https://specification.modelica.org/maint/3.7/MLS.html) [9](https://fmi-standard.org/docs/3.0.2/) |
| FMI co-simulation macro-step은 고정값 하나보다 residual/time-scale 기반 적응 정책으로 발전 | ECCO가 energy residual 기반 adaptive stepping을 quarter-car에서 검증 [49](https://www.sintef.no/en/publications/publication/1402213/) |
| geometry accuracy, model-selection accuracy, numerical verification, experimental validation을 네 개의 독립 scorecard로 운영 | NASA-STD-7009B의 verification/validation 구분 및 end-to-end coupling 검증 요구 [10](https://standards.nasa.gov/standard/nasa/nasa-std-7009) [11](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) |
| arbitrary topology 전에 “unknown/unsupported”를 안전한 정상 결과로 만들 것 | 최근 LLM CAE 연구도 hallucination과 first-attempt failure를 보고하며 완전 신뢰성을 달성하지 못함 [5](https://www.sciencedirect.com/science/article/pii/S2095034925000261) [43](https://ieeexplore.ieee.org/document/11452232/) |
| 장기 목표는 “공정 독립 물리 추론”보다 “공정 독립 orchestration + 명시적 process adapter”로 정의 | AP242/AP209/SysML/FMI/SSP가 각각 의미·분석·시스템·실행 계층을 제공하지만 자동 물리 추론은 규정하지 않음 [24](https://www.iso.org/standard/84300.html) [7](https://www.ap209.org/introduction.html) [8](https://www.omg.org/spec/SysML/2.0) [9](https://fmi-standard.org/docs/3.0.2/) [4](https://ssp-standard.org/docs/2.0.1/) |

## 인용 출처 URL 목록

1. BRepNet: A Topological Message Passing System for Solid Models — https://openaccess.thecvf.com/content/CVPR2021/html/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.html
2. Automatic Generation of a High-Fidelity Dynamic Thermal-hydraulic Process Simulation Model from a 3D Plant Model — https://research.aalto.fi/en/publications/automatic-generation-of-a-high-fidelity-dynamic-thermal-hydraulic/
3. Physics-based simulation ontology: an ontology to support modelling and reuse of data for physics-based simulation — https://www.tandfonline.com/doi/full/10.1080/09544828.2019.1644301
4. System Structure and Parameterization 2.0.1 — https://ssp-standard.org/docs/2.0.1/
5. Fine-tuning a large language model for automating computational fluid dynamics simulations — https://www.sciencedirect.com/science/article/pii/S2095034925000261
6. ISO 10303-242:2025 (ISO scope) — https://www.iso.org/cms/%20render/live/en/sites/isoorg/contents/data/standard/08/43/84300.html?browse=tc
7. AP209 Introduction/Scope — https://www.ap209.org/introduction.html
8. OMG System Modeling Language Specification Version 2.0 — https://www.omg.org/spec/SysML/2.0
9. Functional Mock-up Interface Specification 3.0.2 — https://fmi-standard.org/docs/3.0.2/
10. NASA Standard for Models and Simulations — https://standards.nasa.gov/standard/nasa/nasa-std-7009
11. NASA-STD-7009B — https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf
12. BRepNet (paper PDF) — https://openaccess.thecvf.com/content/CVPR2021/papers/Lambourne_BRepNet_A_Topological_Message_Passing_System_for_Solid_Models_CVPR_2021_paper.pdf
13. Toward fully automated CAD–CAE integration through design feature recognition and small language models (KCI) — https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003301772
14. Toward fully automated CAD–CAE integration through design feature recognition and small language models (Korea University) — https://pure.korea.ac.kr/en/publications/toward-fully-automated-cadcae-integration-through-design-feature-/
15. Extraction of generative processes from B-Rep shapes and application to idealization transformations — https://www.sciencedirect.com/science/article/pii/S0010448513001607
16. IMAGINE — 2014 bibliography — https://radar.inria.fr/report/2014/imagine/bibliography.html
17. PTC Creo: Fluid Domain Extraction — https://support.ptc.com/help/creo/creo_pma/r12/usascii/simulate/cfd/Fluiddomainextraction.html
18. Application of tensor factorisation for CAE model preparation from CAD assembly models — https://doi.org/10.1016/j.cad.2022.103372
19. A mechanism for persistently naming topological entities in history-based parametric solid models — https://www.sciencedirect.com/science/article/pii/S0010448596000401
20. Mechanisms of persistent identification of topological entities in CAD systems: a review — https://researchers.mq.edu.au/en/publications/mechanisms-of-persistent-identification-of-topological-entities-i/
21. CAx Recommended Practices — MBx Interoperability Forum — https://www.mbx-if.org/home/cax/recpractices/
22. Recommended Practices for Persistent IDs for Design Iteration and Downstream Exchange — https://www.mbx-if.org/home/wp-content/uploads/2025/10/rec_pracs_PID_v1.7.pdf
23. CAx-IF Implementor Group — https://www.mbx-if.org/home/cax/implementor-group/
24. ISO 10303-242:2025 — https://www.iso.org/standard/84300.html
25. ISO/CD 10303-242 — https://www.iso.org/standard/93277.html
26. ISO 10303-209:2014 — https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/97/59780.html
27. AP209 Main concepts — https://www.ap209.org/main-concepts.html
28. OMG Approves Final Adoption of the SysML V2 Specification — https://www.omg.org/news/releases/pr2025/07-21-25.htm
29. Release of SSP 2.0 — https://ssp-standard.org/news/2024-12-20-ssp-2-0-release/
30. SSP Layered Standard Traceability — https://ssp-standard.org/ssp-ls-traceability/1.0.0/
31. An Accurate Mesh-Based Equivalent Circuit Approach to Thermal Modeling — https://research-information.bris.ac.uk/en/publications/an-accurate-mesh-based-equivalent-circuit-approach-to-thermal-mod/
32. Automatic Generation of a High-Fidelity Dynamic Thermal-hydraulic Process Simulation Model from a 3D Plant Model (electronic reprint) — https://acris.aalto.fi/ws/portalfiles/portal/27673844/ELEC_Martinez_Automated_Genration_IEEE_ACCESS_2018.pdf
33. ASHRAE Handbook—Fundamentals, Chapter 22. Pipe and Tube Design (SI) — https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch22/F25_Ch22_si.aspx
34. ASHRAE Handbook—Fundamentals, Chapter 22. Pipe and Tube Design (IP) — https://handbook.ashrae.org/handbooks/F25/IP/f25_Ch22/f25_Ch22_ip.aspx
35. CERN Yellow Reports: Monographs, CERN-2024-003 — https://cds.cern.ch/record/2929324/files/document.pdf
36. CERN Accelerator School Proceedings — https://cds.cern.ch/record/2721872/files/CERN-ACC-2020-0009.pdf
37. Accelerator Vacuum — https://indico.cern.ch/event/1483926/contributions/6252879/attachments/3143597/5580074/Vacuum_Seidel_noQ.pdf
38. Knowledge based engineering: Between AI and CAD. Review of a language based technology to support engineering design — https://doi.org/10.1016/j.aei.2012.02.002
39. Knowledge based engineering: Between AI and CAD (ScienceDirect) — https://www.sciencedirect.com/science/article/pii/S1474034612000092
40. OntoCAPE—A (re)usable ontology for computer-aided process engineering — https://www.sciencedirect.com/science/article/pii/S0098135409000362
41. Physics-based simulation ontology (Autodesk Research) — https://www.research.autodesk.com/publications/physics-based-simulation-ontology-an-ontology-to-support-modelling-and-reuse-of-data-for-physics-based-simulation/
42. Fine-tuning a large language model for automating computational fluid dynamics simulations (Sciengine) — https://www.sciengine.com/doi/10.1016/j.taml.2025.100594
43. ModSolAgent: Automated Finite Element Code Generation for Abaqus via LLM-Based Agent (IEEE Xplore) — https://ieeexplore.ieee.org/document/11452232/
44. ModSolAgent: Automated Finite Element Code Generation for Abaqus via LLM-Based Agent (Dochero) — https://www.dochero.ai/en/library/paper/cn/10_1109-TII_2026_3669495/modsolagent-automated-finite-element-code-generation-for-abaqus-via-llm-based-agent
45. Modelica Language Specification version 3.7 — https://specification.modelica.org/maint/3.7/MLS.html
46. Modelica Language Specification, Chapter 9 Connectors and Connections — https://specification.modelica.org/master/connectors-and-connections.html
47. The Consistent Initialization of Differential-Algebraic Systems — https://epubs.siam.org/doi/abs/10.1137/0909014?journalCode=sijcd4
48. Functional Mock-up Interface FAQ — https://fmi-standard.org/faq/
49. Energy conservation and power bonds in co-simulations: non-iterative adaptive step size control and error estimation — https://www.sintef.no/en/publications/publication/1402213/
50. A reusable ontology for computer-aided process engineering — https://publications.rwth-aachen.de/record/94512?ln=en
