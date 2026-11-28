---
id: S117-webgpt-critic
question_id: S117
domain: semiconductor-processes
source: webgpt-critic
title: 패키지 개별 분리의 절단 손실과 박리
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_SINGULATION 행의 공정 모델·실측 연결 한계
---
# S117 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S117 비판 연구 보고서 — 몰딩 패키지 배열 절단 수율 모델이 틀리는 조건

조사일: 2026-11-29. 대상: 몰딩·경화 후 배열을 기계식 블레이드로 분리하는 후공정. 목표는 평균적으로 그럴듯한 수율 모델을 만드는 것이 아니라, 잘못된 물리 모델이나 검사 모델이 TAKT 및 공통 물리 엔진의 레시피 선택을 역전시키는 조건을 찾아 모델의 채택을 제한하는 것이다.

## 0. 결론 — 파괴역학 모델의 성립과 양산 수율 예측의 성립은 다르다

**판정: 기존 3층 모델의 기하 및 파괴역학 골격은 조건부 유지하되, 단일 절단 부하 → 단일 손상 점수 → 단일 불량률이라는 해석은 기각한다. 물리적 손상, 검사 관측, 출고 판정, 후속 잠재 신뢰성의 네 상태를 분리하고, 적용 영역 밖의 출력은 '미검증'으로 표시해야 한다.**

이번 조사에서 확인한 주요 반례는 다음과 같다.

| 반례 | 직접 관찰 또는 주장 범위 | 기존 모델에 미치는 영향 | 출처 |
|---|---|---|---|
| 단단한 블레이드와 부드러운 블레이드의 품질 우열이 지표별로 달라짐 | 두꺼운 Cu leadframe 12×12 mm power package 실험 | 공구 수명이나 wear 하나로 치핑·버·치수·거칠기를 동시에 단조 예측 금지 | https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf |
| QFN 외관 불량의 일부가 정렬 오류 | wettable-flank QFN 실물 검사, 검사 방법별 30 lot | 물리 손상률과 검사 reject를 분리; AOI 방식만 바꾸어도 수율 장부가 변할 수 있음 | https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf |
| 음향검사 결과가 장비 간 재현되지 않음 | 동일 PEM 소자의 SAM 비교, 타 제조사 장비에서 박리 표시 차이 | C-SAM을 완전한 정답으로 취급하지 않음 | https://www.osti.gov/servlets/purl/1115026 |
| 계면 파괴로 보이는 시험에 수지 내부 파괴가 섞임 | 생산라인에서 얻은 Cu/EMC 시편, 표면 SEM/FIB/EDX | 큰 파단력이 곧 높은 순수 계면 인성이라는 판정 금지 | https://doi.org/10.1109/ECTC.2010.5490893 |
| CZM의 격자 크기와 인위적으로 변경한 계면 강도 | 섬유 복합재 검증 사례, 절단 직접 시험 아님 | 계산이 안정적이어도 국소 균열 개시를 검증한 것이 아님 | https://doi.org/10.1016/j.engfracmech.2006.08.025 |
| 절단에 유리한 lead pullback이 후속 솔더 신뢰성에 불리 | QFN 보드 레벨 온도사이클 | 초기 양품률 증가와 생애 신뢰성 증가를 동일시 금지 | https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf |
| 새 동적 교체 모델도 실측 수율을 검증하지 않음 | Fang 등 2026, 모의 실험으로 최적화 | 수식·알고리즘 검증과 독립 물성/공정 데이터 검증 분리 | https://doi.org/10.3390/math14203670 |

[판정/제안] 이들 근거는 파괴역학 자체를 반증하지 않는다. 오히려 파괴역학이 실제 적용되는 입력 상태와 검증의 범위를 더 좁힌다. 현 자료로 동일 제품에서 독립 계수→실제 절단 이력→단면 균열→개별 패키지 불량까지 닫힌 검증 사슬을 확립했다고 말할 수 없다. 그러한 공개 자료: **not found**.

## 1. 조사 기준, 기존 연구와의 차이 및 한계

GitHub master의 기존 S117 일반 조사 원문을 직접 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S117/webgpt.md (읽은 blob SHA a9ccda4dd394302be1686fd9a0212c4d8f6b6509). 그 연구에는 Wu 2022의 DFN 실험, Rice/Hutchinson–Suo의 계면 파괴역학, Shirangi의 Cu/EMC 계수, 절단 업체 자료, ASTM 및 IPC/JEDEC, ENF 검증안 등이 이미 있다. 따라서 이번 글은 해당 수치의 재나열이 아니라 **모델이 실패할 수 있는 구체적 관측, null 결과, 관측의 편향, 전이의 실패, 반증 계약**에 집중한다. 기존 연구의 결손을 근거 없이 채우지 않는다.

검색 범위는 package saw/singulation + burr/smearing/chipping/delamination + thick leadframe/support/tape/inspection, wettable flank false reject, interfacial crack path + mixed mode, CZM mesh sensitivity, SAM phase inversion reproducibility, blade replacement model + numerical experiment 등이다. IEEE EPTC/ECTC, ASEMEP, Sandia/OSTI, TU Delft, ESCC/ESA, SEMI, EFM, NIST 및 최신 논문을 확인했다. 출판사 본문, 저자 보관 원문, 연구기관 논문 저장소 또는 공개 초록을 구별했다.

- [확립] 해당 수식과 조건이 명시된 이론 또는 표준. 제품별 수치 검증을 의미하지 않는다.
- [직접 관측] 실제 시험 데이터에 기반한 저자의 관찰. 우리 장비에서 재현되었다는 뜻이 아니다.
- [관행/업체] 장비·검사·품질 관리 절차. 독립적인 수율 법칙이 아니다.
- [제한/논쟁] 시험 해석·전이·통계 모델에 관한 비판. 문헌에서 보고한 반례와 이 보고서의 추론을 분리한다.
- [제안] 본 보고서가 정의하는 축약 상태, 수식 및 검증 계약. 수치가 있어도 문헌 실측과 구별한다.
- not found: 이번 조사에서 확인하지 못한 근거. 존재하지 않는다는 단정이 아니다.

가정: 주 대상은 Cu leadframe과 충전재 함유 EMC를 함께 절단하는 saw QFN/DFN이다. BGA/유기 기판, fan-out, 단독 Si wafer dicing, laser/punch/trim-and-form은 직접 계수 전이를 금지한다. 간헐·연속 절단과 세척·분리·검사를 각각 이벤트로 구분한다. 실제 제품 도면, 블레이드 사양, 장비 로그, 로트 구성, 검사 기준, 허용오차와 측정값은 제공되지 않았다(not found). 엔진 내부의 시간 간격을 특정 실제 절단 시간이라고 가정하지 않는다.

접근 한계: Anuar/Taib, Serapio 등, Sun 등, Hwang, Turon 등, Sadeghinia의 공개 PDF 텍스트와 그림 설명을 열었다. PDF 화면 확인을 시도했지만 대부분 cache miss였으며 ESCC 25200 Annex I p.24 및 Turon 2007 p.1670은 스크린샷으로 직접 확인했다. Serapio Fig.9 수치와 본문 불일치 가능성은 그 제한을 명시하고 원시표로 확정하지 않는다. Xiao 2010은 기관의 공개 초록/색인, Teo 2006과 Yahaya 2023은 공개 초록 수준이다. Fang 2026은 출판사 검색 색인의 상세 본문과 표는 읽었으나 직접 페이지 열기는 실패했다. 유료 표준 전문을 열었다거나 새 실험·FEM·통계 재분석을 수행했다고 주장하지 않는다. 체계적 문헌고찰이나 논문 전체의 재현성을 보증하지 않는다.

## 2. (a) 공정 경계의 반례 — 무엇을 '절단 불량'이라고 부르면 안 되는가

### 2.1 공정 시작부터 이미 다른 상태가 존재한다

[직접 관측/초록] Tong Soon Teo, Jatinder Kumar 등, 2006 IEEE/CPMT IEMT, pp.381–389, *A Study and Investigation on Processes Inducing Delamination in QFN Package Using Statistical Analysis*, DOI https://doi.org/10.1109/IEMT.2006.4456483 . 공개 초록은 재료 lot와 장비 간 변동을 block으로 고려한 fractional factorial screening에서 metal finishing을 주된 기여 요인으로 찾았다고 보고한다. 절단 직후 드러난 모든 Cu/EMC 박리가 절단 레시피에 의해 처음 만들어졌다는 전제에 대한 반례다. 이 자료의 원래 효과 크기, 요인별 유의확률, 시험 전후 package ID, 단면 및 불량 정수: not found. 공개 서지/초록: https://eurekamag.com/research/099/155/099155609.php ; https://www.researchgate.net/publication/4319310_A_Study_and_Investigation_on_Processes_Inducing_Delamination_in_QFN_Package_Using_Statistical_Analysis .

[직접 관측] Anuar & Taib (2004), IEEE EPTC, pp.298–302, *Saw Singulation Characterization on High Profile Multi Chip Module Packages with Thick Leadframe*, https://doi.org/10.1109/EPTC.2004.1396622 ; 저자 PDF https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf . §2 Fig.3–4는 street에서 Cu를 half-etch하여 줄이는 설계와 절단부에 가까운 EMC 지지를 다룬다. 평균 두께가 같은 두 배열도 실제 blade가 만나는 Cu의 분포와 지지 간격이 다를 수 있다.

[제안] 공정 경계를 하나의 시작/종료 플래그로만 표현하지 않는다.

1. 몰딩·경화 후 상태 봉인: pre-existing crack, interface contamination, cure, residual stress, 수분, warp 및 이전 공정 defect 상태.
2. 지그/테이프에 장착된 상태: 유효 지지와 자유단, adhesive 접촉·미끄러짐, 진공.
3. 각 절단 pass: 진입/가속/정속/이탈/교차점, 블레이드 및 노출량, 패널 연결 그래프의 변화.
4. 세척·테이프 제거·이송: 절단 이후 기계적 손상 경로가 생길 수 있으므로 별도 event.
5. 검사: AOI·SAM·단면·전기검사의 관측 규칙과 장비 설정을 별도 기록.
6. 후속 신뢰성: latent damage 상태를 다음 공정으로 전달. 단, 별도 관측 없이 최종 전기시험 불량으로 자동 확정하지 않는다.

근거: Anuar & Taib Fig.3–4, §5–6 https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf ; wettable flank 공정 흐름을 보여 주는 Serapio 등 Fig.5 https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf ; Sun 등 후속 신뢰성 https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf .

### 2.2 Kerf·fixture support·feed·stack 측정에서 발생하는 숨은 동일성 가정

아래는 비판에서 도출한 계측 요구사항이다. 수식은 설계 제안 및 물리·기하 정의다. 카탈로그의 범위를 독립 실측 계수로 승격하지 않는다.

| 항목 | 잘못된 대리 변수 | 필요한 측정 및 실패 신호 | 근거 |
|---|---|---|---|
| Kerf | 블레이드 nominal thickness = 절단폭 = 분리된 제품의 간격 | fiducial에 정합한 top/mid/bottom 정상 cut wall의 폭, 중심 오차, 가장자리 chip-out, taper, 버 및 metal smear 별도 | Anuar & Taib Fig.2, 5, 13–16 https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf |
| Fixture support | vacuum on/off 또는 평균 압력만 | 실제 접촉 영역, 남은 브리지, 지지 간격 L, 지지점 힘-변위, blade exposure, tape 절입 깊이 및 tape 손상 | Anuar & Taib Fig.4, 17, §6 https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf |
| Feed | recipe의 평균 이송속도만 | 엔코더 x(t), 회전수 N(t), depth z(t), pass 시작부/끝부 시간 이력, 힘/전력의 피크·진동·공회전 기준 | Anuar & Taib Fig.8–11, §4 https://doi.org/10.1109/EPTC.2004.1396622 |
| Stack composition | EMC/Cu 평균 비율, 재료 이름만 | 실제 street 좌표의 층 두께와 Cu 단면, half-etch/tie-bar, EMC 충전재·lot, plating, 초기 계면 상태·파면의 위치 | Anuar & Taib §2, Xiao 등 2010 https://doi.org/10.1109/EPTC.2004.1396622 ; https://doi.org/10.1109/ECTC.2010.5490893 |
| 검사 | 장비 화면의 색상이나 reject 카운트를 참값으로 사용 | 원시 A/B/C-scan, gate/focus/frequency, optical alignment, true-good 및 true-bad reference, 비파괴-단면 대조 | Hwang 2013 및 ESCC 25200 https://www.osti.gov/servlets/purl/1115026 ; https://escies.org/download/specdraftapppub?id=4592 |

[제안] cut path 방향 s[m], 높이 z[m]에서 정상 좌·우 벽 좌표 u_L,u_R[m]를 기록한다. 치핑 영역은 벽 적합에서 제외한다. 패키지 단면상 재료 i의 실제 제거 면적은 A_i(s)=∫_{cut(s)} 1_{material=i} dA [m²]이고, 제거율은 dV_i/dt=A_i(s)v_f(t) [m³/s]다. 단순 kerf는 w_k(s,z)=u_R-u_L [m]. 도면 중심 u_0에 대한 편심 e=(u_R+u_L)/2-u_0 [m]도 별도다. 치핑 깊이 c_max 및 metal burr b_max는 µm로 따로 표기한다. 후속 이송·테이프 신장 이후 pitch를 직접 kerf로 사용하면 초기 wall 위치를 잃으므로 초기 fiducial이 필요하다. 기하 정의이며 절단 공정 계수는 아니다. 형상 차이와 여러 품질 응답을 따로 보인 사례: https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf .

[제안/해석적 반례] 동일한 하중 F[N]에서 지지 간격이 달라지는 극단적 예로 등방성 균질 선형탄성 직사각형 단순지지 보의 중앙 점하중을 상정한다. 실제 패키지/블레이드 접촉의 해가 아니라 지지 누락의 방향성을 보여 주는 수식이다.

$$I=bh^3/12,\qquad \delta=\frac{FL^3}{48EI},\qquad \sigma_{\max}=\frac{3FL}{2bh^2}.$$

b,h,L은 폭·두께·지지 span[m], E는 Young modulus[Pa], I는 단면 2차 모멘트[m⁴], δ는 변위[m], σ_max는 바깥섬유 응력[Pa]. 다른 모든 조건이 고정된 이 가정에서 L이 2배면 δ는 8배, σ는 2배다(위 식의 대수적 결과). 실제 전단변형/층별 강성/유연 테이프/동적 접촉/잔류응력은 생략되어 있으므로 정량 계수로 쓰지 않는다. 연구상 근거는 지지되지 않은 leadframe의 진동 문제를 지적한 Fig.4 및 절입 변화의 Fig.17이다: https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf .

### 2.3 '평균 이송이 동일하면 동일 손상'도 반례를 갖는다

[제안/수학적 반례] 한 절단 구간 내에 peak load가 존재할 때, 같은 평균 힘이라도 균열 임계 초과 여부가 달라질 수 있다. 예시로 가정한 정규화 응력비 R(t)=K_I(t)/K_Ic가 0.8로 일정한 이력 A와, 동일 시간의 절반에 0.4, 절반에 1.2인 이력 B를 비교하면 평균은 둘 다 0.8이지만 B에서만 임계 초과가 있다. 숫자는 합성 반례이지 실측이 아니다. 따라서 max R 또는 실제 피크가 보존되는 substep/이벤트를 저장하지 않으면 동일 평균 조건을 재현해도 물리적 결과가 다를 수 있다. 균열 성장 기준과 준정적 적용의 근거: Sadeghinia (2013) Ch.2, https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec .

공개 실제 cut force time series와 fixture stiffness의 동시 측정, 노출된 blade radius/time-varying wear, encoder·force 간 동기화 오차: not found. 임의 평균값으로 채우지 않는다.

## 3. (b) 표준 방법의 실패와 방정식의 적용 제한

### 3.1 Griffith/LEFM은 '알려진 균열이 어떻게 성장하는가'의 조건식이지 완성품 불량률 공식이 아니다

[확립/조건부] 표준 선형탄성 모드 I의 근사식은

$$K_I=Y_g\sigma\sqrt{\pi a},\qquad G_I=\frac{K_I^2}{E'},\qquad E'=\begin{cases}E&\text{평면응력}\\ E/(1-\nu^2)&\text{평면변형률}\end{cases}.$$

a는 알려진 균열 길이[m], σ는 국소 인장응력[Pa], Y_g는 무차원 기하계수, K_I와 K_Ic는 Pa√m, E와 E'는 Pa, ν는 무차원, G_I는 J/m². 균열 면적 A[m²]에 대해 준정적 탄성 조건의 에너지 방출률은 G=-∂Π/∂A이며 Π는 경계 하중 조건에 적합한 총 퍼텐셜 에너지[J]다. G≥Gc 또는 K_I≥K_Ic는 해당 균열 성장 후보 판정이다. 기초 자료: Sadeghinia 2013 Ch.2 https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec ; 기존 조사와의 연결을 위해 Rice 1988 https://doi.org/10.1115/1.3173668 .

[제한/추론] 이 조건을 a=0인 완전 무결함 제품에 넣으면 응력이 유한해도 K_I=0이 나온다. 이는 새로운 균열의 핵생성, 수지 filler pull-out 및 접촉 압쇄가 불가능하다는 뜻이 아니라 기존 균열 기반 공식만으로 핵생성을 해결하지 못한다는 수학적 반례다. Anuar & Taib는 치핑과 실리카 입자 이탈을 연결해 설명한다. 따라서 패키지 내부 flaw 분포, 핵생성 강도/응력 임계 및 국소 하중 중 하나라도 미식별이면 정량 치핑 발생확률은 미검증이다. https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf .

[제안] 정량 검증 전에는 아래 세 가지를 분리한다.

- 알려진 초기 결함에서의 성장 가능성: R_bulk=K_I/K_Ic.
- 균열 없는 모서리 및 국소 파쇄의 핵생성: 별도 관측 및 기준, 수치 not found.
- Cu smearing, burr, solder melt: 소성변형/마찰/열 손상 분류; K_Ic의 대체 수율 계수로 넣지 않는다.

Anuar & Taib의 관측이 복수 손상 모드를 구분하는 근거다: https://doi.org/10.1109/EPTC.2004.1396622 .

### 3.2 계면의 모드 혼합과 실제 파괴 경로가 달라지는 경우

[확립/조건부] 이종 탄성체 계면의 균열 성장 기준 G≥Gc(ψ,T,c,\ldots)에서 T[K]는 온도, c는 단위를 명시한 수분 상태, ψ는 mode mixity[rad 또는 deg]다. 이종재료의 진동 특이성 때문에 ψ는 기준 길이에 의존한다. 동일한 복소 응력확대계수 부호 규약에서 ψ(l_2)-ψ(l_1)=ε ln(l_2/l_1) (modulo phase convention), ε는 무차원 oscillatory index, l_1,l_2는 양의 기준길이[m]. 따라서 기준길이가 다른 곡선의 ψ를 같은 값으로 비교하지 않는다. 근거: Rice 1988 https://doi.org/10.1115/1.3173668 ; Sadeghinia 2013 §2.2.2 및 Fig.6-16 https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec .

[직접 관측/초록] Xiao, Schlottig, Pape, Wunderle, Jansen & Ernst (2010), 60th IEEE ECTC, pp.114–120, *Delamination and combined compound cracking of EMC-copper interfaces*. 실제 제조라인 시편의 mixed-mode bending과 파면 분석에서 구리 표면에 수지 잔류가 없는 계면 파괴와 수지가 남는 혼합 파괴가 구분되었고, 후자의 파단력은 상대적으로 높았다. 환경과 표면 처리가 파괴 경로에 관여했다. https://doi.org/10.1109/ECTC.2010.5490893 ; 기관 초록 https://research.tudelft.nl/en/publications/delamination-and-combined-compound-cracking-of-emc-copper-interfa/ . 원시 SEM/FIB/EDX 그림 번호와 파단력 표 및 불확도: not found(전문 미확보).

[제안] 계면과 벌크의 경쟁 경로를 독립 평가한다.

$$R_j=G_j/G_{c,j},\qquad R_b=K_b/K_{c,b}.$$

j는 각 계면 경로, b는 특정 벌크 균열 경로다. 모두 무차원 비율이다. 각각 1 이상이라는 조건이 만족되는 후보 경로를 표시하되 max(R)만으로 실제 분기 방향과 진행 길이를 확정하지 않는다. 그 결정에는 경로별 구동력, 국소 각도 및 실제 파면의 검증이 추가로 필요하다. 파면 결과가 혼합일 경우 계수 카드에 mixed/cohesive-failure 표시를 남긴다. 위 Xiao 연구에 비추어 단일 계면 시험에서 파단력 증가를 계면 Gc 증가로만 해석하는 것을 기각한다.

### 3.3 SEMI G69의 적합성과 사용상의 함정

[표준] SEMI G69-0996 (reapproved 0823), *Test Method for Measurement of Adhesive Strength Between Leadframes and Molding Compounds*, 공식 scope는 leadframe과 mold compound의 접착 강도에 shear, pull, three-point bending 시험을 포함한다. 현재 공식 페이지에서 해당 판을 current로 확인했다. https://store-us.semi.org/products/g06900-semi-g69-test-method-for-measurement-of-adhesive-strength-between-leadframes-and-molding-compounds . 기존 일반 조사에 없었던 직접 관련 규격이다. 전문 유료이며 검증용 실제 시편 공차와 모든 식은 확인하지 못했다.

[관행/업체 기술 논문] Ian McEnteggart (Instron, 문서 자체 발행 연도/venue 확정: not found), *Characterisation of Interfacial Cracking in Microelectronic Packaging*, §3.3, Fig.10–12는 이전 판 G69 기반의 시험에서 시편을 반전시켜 잔류응력 영향을 고려하는 방법 및 균열 길이의 정합 문제를 설명한다. 균열 길이의 기준점은 시험 지지 anvil이고, 단순히 시편 끝으로부터 재면 안 된다. 물 침지 전 시편 보호도 고려한다. https://www.instron.com/wp-content/uploads/2024/07/characterisationinterfacialcrackinginmicroelectronicpackagingpdf.pdf . 이는 2023 재승인판 전문을 확인한 것이 아니라 업체의 이전 시험 설명이다.

[제안/조건부 수식] 탄성 컴플라이언스 방법에서 C=δ/P [m/N], 길이 a[m]와 폭 b[m]에 대해 일정 하중의 준정적 가정이면

$$G=\frac{P^2}{2b}\frac{dC}{da}.$$

P는 힘[N], δ는 하중점 변위[m]. P²/(2b)와 dC/da[1/N]의 곱은 N/m=J/m²다. 지그 유연성과 미끄러짐이 측정 C를 바꾸거나, 균열이 벌크로 편향되거나, 잔류응력/점탄성이 무시되지 않으면 이 단순식에서 물성 Gc를 직접 식별할 수 없다. G69 전문 공식이라고 주장하지 않는 일반적 탄성 에너지 관계이며, 업체 설명의 컴플라이언스 관측 및 Sadeghinia 에너지/점탄성 논의 참고: https://www.instron.com/wp-content/uploads/2024/07/characterisationinterfacialcrackinginmicroelectronicpackagingpdf.pdf ; https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec .

[제안] shear/pull의 최대하중[N]이나 겉보기 응력[MPa]을 Gc[J/m²] 또는 Kc[MPa√m]와 변환식 없이 섞지 않는다. 일반적인 시험법 간 반복성/재현성 round-robin과 saw 전용 고속 응력 조건의 G69-동적 파괴 계수 비교: not found.

### 3.4 CZM을 미세균열 생성의 정답으로 사용하면 안 되는 수치적 반례

[확립/수치 연구] Turon, Dávila, Camanho & Costa (2007), Engineering Fracture Mechanics 74(10), 1665–1682, *An engineering solution for mesh size effects in the simulation of delamination using cohesive zone models*. DOI https://doi.org/10.1016/j.engfracmech.2006.08.025 ; 공개 본문 https://userweb.fct.unl.pt/~pgc/tame/Turon_Davila_Camanho_Costa__2007.pdf . §2.3 p.1670 및 Fig.5–6에서 cohesive zone을 충분히 분해하지 못한 메시의 문제와 강도 조절을 통한 coarse mesh 전략을 다룬다. 이 논문은 섬유 강화 복합재이지 몰딩 배열 절단 시험은 아니다.

단순 mode-I 삼각형 traction–separation 법칙의 설계상 관계:

$$G_c=\int_0^{\delta_f}t(\delta)d\delta=\frac{t_{\max}\delta_f}{2},\qquad
l_{cz}\simeq M E G_c/t_{\max}^2,\qquad n_e=l_{cz}/l_e.$$

t,t_max는 계면 traction 및 최대값[Pa], δ,δ_f는 개구 변위[m], Gc는 J/m², l_cz와 l_e는 cohesive zone 길이 및 균열 방향 요소 길이[m], n_e는 무차원 요소 수, E[Pa], M은 법칙별 무차원 계수다. 두 번째 식은 Turon 등 Eq.(8)의 평면응력 계열 근사이며 구체적인 패키지의 정확한 길이가 아니다. Table 2의 예시 M은 약 0.21–1.00(문헌 모델별, 대상 소재의 측정 범위 아님). 해당 논문은 DCB에서 몇 개 요소면 충분할지 문헌에 서로 다른 기준이 있음을 지적한다. https://userweb.fct.unl.pt/~pgc/tame/Turon_Davila_Camanho_Costa__2007.pdf .

[제한/수학적 반례] 동일 Gc에서 t_max를 절반으로 두면 삼각형 법칙의 δ_f는 두 배, 위 근사 l_cz는 네 배가 된다. 에너지 면적은 똑같아도 개시 강도는 달라진다. 따라서 파단 에너지 하나만으로 traction law 및 peak strength를 식별할 수 없다. Turon 등은 수치적으로 계면 강도를 낮춰 zone을 넓히되 Gc를 유지하는 방식을 제시하며, 그때 crack-tip 부근 응력 정확도는 저하될 수 있음을 설명한다(p.1670). **수치 수렴을 위해 변경된 strength는 원래 재료의 독립 실측 강도가 아니다.** 이 값을 simulator material card에 그대로 넣고 edge crack initiation의 정확성을 주장하면 오용이다. 강도와 초기 stiffness, Gc, 메시 및 파면을 분리 기록한다.

[수치 실패/실험 비교] 같은 DCB 사례에서 논문 Fig.5는 nominal strength 60 MPa와 여러 메시 크기에서 서로 다른 하중–변위 응답을 비교한다. 저자는 약 0.95 mm의 cohesive zone 및 0.47 mm보다 큰 메시에서 두 요소 미만이라는 문제를 설명한다. Fig.5 곡선의 점별 하중 원시값 및 실험 불확도: not found. 이 수치는 복합재 사례에서의 수치 확인용이고 EMC/Cu 입력 계수로 쓰지 않는다. https://userweb.fct.unl.pt/~pgc/tame/Turon_Davila_Camanho_Costa__2007.pdf .

### 3.5 잔류응력, 습열, 속도와 경로 의존성

[직접 관측/초록] Xiao, Schlottig, Pape, Wunderle, van der Sluis, Jansen & Ernst (2009), IEEE ICEPT-HDP, pp.1138–1143, *Establishing mixed mode fracture properties of EMC-copper (-oxide) interfaces at various temperatures*. Tg 부근의 시험에 EMC 점탄성 물성을 측정하고 반영하는 방법을 제시했다. https://doi.org/10.1109/ICEPT.2009.5270607 ; 기관 초록 https://research.tue.nl/p/en/research-outputs/establishing-mixed-mode-fracture-properties-of-emc-copper-oxide-i .

[직접 관측 및 실험-계산 결합] Mahdi Sadeghinia (2013), Delft University of Technology 박사학위논문 *Failure and Delamination in Microelectronic Packages*, Ch.6–7, DOI https://doi.org/10.4233/uuid:9141f50e-5362-4b01-b06f-f1cc3acd6543 ; 공개 본문 https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec . 생산공정에서 나온 Cu/EMC 시편의 온도와 수증기 압력을 조절한 굽힘 시험, 별도의 EMC 점탄성 시험 및 FEM을 결합했다. 결과는 §4의 반례 표에 정리한다. 이는 절단 순간에 100% RH의 고압 증기가 존재함을 의미하지 않는다. 기존 S117에서 이미 관련 2014 논문 DOI를 다루었으므로 여기서는 추가 원문인 박사논문의 시험 한계와 가혹 조건을 강조한다.

[제안] 다음과 같이 응력 계산에서 초기 이력과 실제 절단 하중을 분리한다.

$$\boldsymbol\sigma(t)=\mathcal C[\epsilon(t)-\epsilon_{\rm th}(t)-\epsilon_{\rm hyg}(t)-\epsilon_{\rm cure}(t);\ {\rm history}],$$

ε는 무차원 총 변형률, ε_th, ε_hyg, ε_cure는 열·수분·경화 변형률, 연산자 C는 Pa 단위 응력을 내는 온도/시간 의존 구성 법칙이다. 선형 탄성 특수 상황에서만 일정 탄성계수 텐서로 축약한다. 점탄성 일반형에서 relaxation modulus E_r(t)[Pa]를 이용하면 단축 응력은 σ(t)=∫_0^t E_r(t-s) dε_mech(s)/ds ds로 쓸 수 있다(고정 온도·선형 점탄성 가정). Sadeghinia Ch.2–5의 물성·경화·점탄성 분석에 근거한 설계 스케치다. 실제 고속 절단 중 온도/변형률 속도별 Kc/Gc, 해당 계면의 rate dependence 및 초기 잔류응력 분포: not found. 검증 영역 밖에서는 상온 정적 값으로 외삽하지 않는다.

## 4. (c) 공개 계수, 수치와 반대 결론이 성립하는 영역

### 4.1 직접 확인한 수치의 의미와 사용 금지 조건

아래 표는 절단 실험의 설정, 계면 시험의 실험-계산값, 검사 오차의 통계를 구별한다. 어떤 값도 일반적인 saw yield 계수 범위로 합산하지 않는다.

| 출처/위치 | 보고된 수치·방향 | 조건과 의미 | 사용하면 안 되는 조건 |
|---|---|---|---|
| Anuar & Taib 2004 §1 | 12×12 mm power package | 두꺼운 Cu-alloy leadframe LFCSP-saw-power 개발 | 얇은 DFN, 유기기판, 다른 filler/blade |
| Anuar & Taib 2004 §4 p.300, Fig.8–11 | tape 두께에 대한 절입 85–90% 권고; feed는 center point, spindle은 nominal | 특정 DOE 결과, tape 기반 장비, 성능 지표 다수의 타협 | 모든 tape/jig의 안전 depth/최적 recipe로 사용 금지 |
| Anuar & Taib 2004 Fig.13–16 | 냉각수 첨가제를 사용했을 때 Z-burr 감소 및 lead gap 증가 | 특정 제품과 additive 시험 | 화학 종류·농도와 부하 이력이 미공개이므로 타 제품에 수치 전이 금지 |
| Sadeghinia 2013 Ch.6 Fig.6-15, pp.110–112 | 135→150°C에서 P11 평균 Gc가 건조에서 약 1/1.7, wet에서 약 1/1.5; 증기 조건 추가 시 135°C에서 약 1/7, 150°C에서 약 1/5 | Cu/EMC, pressurized steam 및 건조 굽힘 시험; FEM으로 환산한 Gc[J/m²]의 상대 변화 | 실온 절단 수율, 물 세척/냉각수 직접 효과로 해석 금지 |
| Sadeghinia 2013 Ch.7 p.118–119 | 150°C P11 대 P3 Gc가 건조 약 75%, 증기 약 100% 증가; P3 건조 135→150°C 약 2.2배 감소 | loading configuration별 상이한 mode mix, 실험-계산 결합 | 모드 혼합각·기준길이·온도/수분이 다른 인터페이스에 상수 적용 금지 |
| Turon 등 2007 Table 2, Fig.5 | M=0.21–1.00, DCB nominal t_max=60 MPa | CZM 수치 모델의 다른 정의/복합재 사례 | 대상 Cu/EMC의 강도 또는 실측 범위로 채택 금지 |
| Serapio 등, 32nd ASEMEP §3–4 Fig.8–9 | 30 lot/방법, 약 2600 unit/lot; body false reject 평균 약 2.94%, pad 값은 본문과 도표 추출 간 불일치 가능 | wettable-flank QFN, 검사율의 로트별 통계 | true physical yield 또는 다른 검사기의 false-positive conditional probability로 사용 금지 |

수치 출처(위 각 행에 대응): Anuar & Taib 2004 https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf ; Sadeghinia 2013 https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec ; Turon 2007 https://userweb.fct.unl.pt/~pgc/tame/Turon_Davila_Camanho_Costa__2007.pdf ; Serapio 등 https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf .

Sadeghinia의 절대 Gc는 Fig.6-15에 공개되어 있으나 PDF 스크린샷은 실패했다. 웹 그림 추출의 축과 점 범위(건조 135°C 약 52–77 J/m², 150°C 약 22–49 J/m²; 135°C wet 약 9–15 J/m², 150°C wet 약 4–10 J/m²)는 **근사 그림 읽기/미검증 전사**일 뿐이다. 계수 등록에는 사용하지 않는다. 원시 힘·변위·균열 길이 대응 수치표 및 Gc의 계측 불확도: not found. 압력/온도와 파괴 양상의 비교는 Fig.6-15, Fig.6-16, Ch.7 본문을 원문 위치로 남긴다. https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec .

### 4.2 절단 툴과 품질 지표의 우열이 뒤집히는 사례

[직접 관측] Anuar & Taib (2004) §3, Fig.5–7 및 §6은 blade bond와 직경 조건에 따라 서로 다른 품질 응답이 나타남을 보고한다. 낮은 OD의 Full Hard 조건이 Z-burr와 치핑에서 유리했고, Soft 조건은 부드러운 표면과 짧은 수명의 trade-off를 보였다. 낮은 이송 및 nominal rpm을 선호하는 결론도 해당 제품의 선택이다. 테이프 방식으로 outer-rim 별도 제거를 그대로 실현하기 어렵다는 지적과 jig 방식의 후속 평가 제안도 있다. jig가 실험적으로 최적이라고 주장하지 않는다. https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf .

[제한/추론] 다음의 통상적 가정을 일반화하지 않는다.

- 더 낮은 마모율 ⇒ 언제나 더 좋은 절단면.
- 더 높은 RPM ⇒ 언제나 더 작은 치핑/박리.
- 모든 금속 함량이 같은 strip ⇒ 같은 Cu smearing.
- 더 깊은 절입 ⇒ 항상 더 큰 접촉 하중 또는 항상 더 좋은 품질.
- 모든 레시피의 첨가제 ⇒ 동일 개선량.

위 DOE는 첫 번째와 두 번째의 보편성을 지지하지 않으며, 지지와 실제 cut contact length를 고려해야 한다. 앞선 일반 보고서에 있는 Zali & Aziz (2025 EPTC)의 QFN coolant/jet 초록은 보조 반례로만 참조한다. 첨가제 개선이 작았고, 높은 jet pressure는 carrier tape 손상을 초래했다. 단, 2004년과 2025년 시험은 소재·첨가제·불량 위치가 달라 같은 실험의 재현 실패로 단정하지 않는다. https://doi.org/10.1109/EPTC.2004.1396622 ; https://doi.org/10.1109/EPTC67330.2025.11392627 .

[제안] 공구 상태를 scalar wear로만 저장하지 않고 (radius loss, lateral width loss, loading/clogging 상태, dressing history, runout, blade exposure)로 분리한다. radial/lateral wear의 길이 단위 µm 또는 m를 명시하며 측정 정의 없는 wear score는 독립 물성치로 사용하지 않는다. 실제 각 상태의 분포 및 변환식 계수: not found.

### 4.3 최신 동적 블레이드 모델을 그대로 채택하는 데 대한 반증

[모델 연구/실측 아님] Chih-Chiang Fang, Chin-Chia Hsu & Chun-Wu Yeh (2026), Mathematics 14(20), 3670, *A Quality-Risk-Aware Stochastic Dynamic Programming Model for Blade Replacement Optimization in IC Packaging Singulation*, https://doi.org/10.3390/math14203670 ; 출판사 https://www.mdpi.com/2227-7390/14/20/3670 . §3.2–3.4의 마모-치수-품질 모델은 동적 replacement 최적화에 유용한 구조이나, §5.1에서는 수치가 특정 산업 실측 데이터에서 추정된 것이 아니라 예시 입력임을 명시한다. §6도 실제 제조 데이터 검증을 후속 과제로 둔다. 따라서 이 논문의 시뮬레이션 성능은 절단 물리 검증 증거가 아니다.

정규분포 기반 치수 불량률 식:

$$P_{\rm OOS}=\Phi((LSL-\mu)/\sigma)+1-\Phi((USL-\mu)/\sigma),\qquad Ppk^*=\min\{(USL-\mu)/(3\sigma),(\mu-LSL)/(3\sigma)\}.$$

X는 절단 치수, μ와 σ는 평균/표준편차, LSL과 USL은 하·상한 모두 같은 길이 단위, Φ는 표준정규 CDF, P_OOS와 Ppk*는 무차원. 출처: Fang 등 Eq.(16–18) https://doi.org/10.3390/math14203670 ; 일반 capability 전제 https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm .

[제한/수학적 반례] 이 식은 조건부 정규성을 전제한다. 같은 평균과 분산을 가진 정규분포와 희귀한 shock/defect를 포함한 혼합분포는 꼬리 불량률이 다를 수 있다. 예를 들어 합성 분포 A=N(0,1), B는 확률 0.96에서 0, 각 확률 0.02에서 -5와 +5를 가진다. 둘 다 μ=0, σ=1이나 LSL=-3, USL=3에서 B의 OOS는 4%이고 A는 약 0.27%이다(정규 CDF 계산). 이 수치들은 실측이 아니라 반증용 수학적 구성이다. 또 OOS는 치수 규격 초과이지 박리·크랙·short의 합집합이 아니다. NIST는 비정규성과 다중 모집단, 불안정한 공정을 따로 확인하도록 설명한다. https://www.itl.nist.gov/div898/handbook/ppc/section4/ppc47.htm .

[제한/반대 결론] 위 Fang 논문의 Table 2에서 optimized-dynamic은 비용 154,202(논문 비용 단위)로 threshold 173,046보다 낮지만, 평균 OOS probability는 12.941 ppm 대 1.439 ppm이다. 두 숫자는 **합성 시나리오 결과**이며 실제 양산 불량 건수 아니다. 비용 최적화가 모든 품질 지표의 최적화를 의미하지 않는다. 또한 §3.8, §5.1 설명에 따르면 최적화는 생성된 환경 경로에 조건부이고, optimized schedule은 nominal wear, 비교 policy는 추가 wear noise를 포함한다. 이 비교는 동일한 정보와 stochastic realization을 가진 비예견적 온라인 정책 간의 독립 paired test가 아니다. 논문의 최적화 정리가 틀렸다는 뜻은 아니다. 본 엔진에 채택하려면 미래 환경을 모르는 동일 정보 조건, 같은 noise/initial lot, 같은 비용·제약에서 재시험한다. 근거: https://www.mdpi.com/2227-7390/14/20/3670 ; https://doi.org/10.3390/math14203670 . 실제 품질 제약의 위반율, 원시 생산 데이터로 독립 재현한 결과: not found.

### 4.4 계수 카드에서 명시해야 할 운전 영역과 중단 규칙

| 독립적으로 필요한 값 | 현재 확인된 근거와 결손 | 영역 밖 정책 |
|---|---|---|
| K_Ic, Gc(ψ,T,c,rate), peak traction 및 crack path | 정적/가혹환경·복합재 시험은 있음. 대상 절단용 동일 lot의 독립 측정 범위/불확도: not found | crack growth score는 조건부; initiation 및 rate 효과 미검증 |
| F→local stress response, blade–stack 접촉·열 분배 | 제품별 DOE 방향 존재; force history, dynamic coefficient, flash temperature의 검교정: not found | 실제 피크에 대한 상/하한 없으면 수율 예측 중지 |
| tape/jig stiffness, sliding threshold, support transfer | support의 중요성을 설명한 절단 사례 존재; N/m, 동적 전달함수·테이프 손상 확률: not found | 새로운 fixture, 브리지 topology, 이탈은 미검증 |
| wear→quality, 초기 flaw 및 chip size 분포 | Anuar 사례와 Fang 합성 모델; 동일 제품의 독립 계수 및 이력: not found | 신규 blade/dress/stack에서는 다시 식별 |
| 검사 민감도·특이도·LOD | 검사 방식·장비 차이의 직접 반례 존재; 대상 package-level confusion matrix: not found | 검사 변화는 물리 계수 재학습 대신 검사층 재검증 |

출처: https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf ; https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec ; https://doi.org/10.3390/math14203670 ; https://www.osti.gov/servlets/purl/1115026 ; https://escies.org/download/specdraftapppub?id=4592 .

[제안] 운전 범위는 단변수 최소~최대의 직육면체가 아니라 시험한 recipe/stack/fixture/temperature 조합의 영역과 물리 regime으로 정의한다. 훈련점 볼록껍질 안이라고 자동 검증하지도 않는다(상호작용·공정 전이·미측정 층). 외삽 시에 unknown 또는 제한된 물리량의 interval을 반환한다. 정확한 운전 envelope와 외삽 검증 데이터: not found.

## 5. (d) 실측 단면 및 패키지별 불량 데이터 — '관측값을 참값으로 간주'할 때 발생하는 실패

### 5.1 추가 공개 자료의 원문 위치와 데이터 등급

| 저자·연도·venue / 자료 | 공개 관측량 및 위치 | 데이터의 결손/가치 | URL |
|---|---|---|---|
| Anuar & Taib, 2004 IEEE EPTC | Fig.2 결함 표시; Fig.5–11 조건별 표면/치수 응답; Fig.12 lead delamination 유무; Fig.13 Z-burr scatter, Fig.14 SEM 단면(그림 설명상 300X 및 50 µm 표기); Fig.15 gap, Fig.16 sidewall | 실제 절단 사례. 개별 좌표 raw table, 반복 횟수, 보정·불확도, 전체 reject k/N: not found. 스크린샷 실패하여 그림 설명 기반 위치만 사용 | https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf |
| Serapio, Diwata & Antilano Jr., 32nd ASEMEP National Technical Symposium (2023으로 색인 추정; 행사 날짜 독립 확인 not found) | Fig.3 결함 외관, Fig.5–6 공정·장비, Fig.7–9 검사율, Fig.10–11 정렬 오류 | 실제 lot 표본. raw lot-by-lot k/N, golden truth 판정 재현성과 검사기 LOD: not found | https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf |
| Stephen C. Hwang, 2013, Sandia SAND2013-7280C, conference venue 별도 확정 not found | Fig.5 SAM/X-ray/decapsulation SEM, Fig.6 SAM/X-ray/광학 단면, Fig.11–12 장비 간 동일 소자 비교 | 실제 PEM 검사의 재현 실패. 절단 실험 아님. raw A-scan waveform, 정확한 confusion matrix, µm 해상도와 불확도: not found | https://www.osti.gov/servlets/purl/1115026 |
| Xiao 등, 2010 IEEE ECTC | 혼합 파면을 SEM/FIB/EDX 분석했다고 초록에 명시 | 실제 Cu/EMC coupon. 전문 도표 위치·raw load/crack path 표: not found | https://doi.org/10.1109/ECTC.2010.5490893 |
| Sadeghinia, 2013 TU Delft 박사논문 | Ch.6 Fig.6-15 Gc vs mode mix, Fig.6-16 기준길이/회귀; 별도 EMC 물성 시험 | 계면 시험이지 package-level 절단 불량 데이터 아님. 개별 점의 원시 CSV 및 불확도: not found | https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec |
| Sun, Zhu, Retuta, Che, Wang, Sun & Tan, 2007 IEEE EuroSimE | Table 1, 2 및 6–7의 보드 신뢰성, Fig.10 단면 | downstream thermal-cycle failure 및 모델 전이 실패. 직접 saw reject counts로 쓸 수 없음 | https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf |
| Yahaya, Kong & Leung, 2023 IEEE EPTC, *Assessment of Delamination Risk During the Package Sawing Process by Simulation* | 절단 시 박리 위험 평가를 수행한 논문 서지/초록 확인 | 직접 관련 후속 문헌이나 전문, force boundary, 수치 비교표, held-out 여부, raw data: not found | https://doi.org/10.1109/EPTC59621.2023.10457768 ; https://www.researchgate.net/publication/379065411_Assessment_of_Delamination_Risk_During_the_Package_Sawing_Process_by_Simulation |
| Sumagpang Jr., Gomez & Rodriguez, 2020, Journal of Engineering Research and Reports 12(3), 1–5 | 출판사 초록은 tool setup 개선으로 EOL ppm 90% 이상 감소 보고. preprint Fig.1의 scratch/chip-out | trim-and-form 사례이므로 saw 모델의 정량 검증에서 제외. 기구 접촉/취급의 대안적 설명만 참고 | https://doi.org/10.9734/jerr/2020/v12i317079 ; https://www.sdiarticle4.com/prh/doc/Ms_JERR_55992.pdf |

공개 원시 데이터의 가장 중요한 결손: 하나의 배열에서 절단 전후 동일 package ID로 연결된 actual cut geometry, fixture support, feed history, 온도 및 force, 절단 단면의 수치 좌표, 원시 검사 이미지, 참조 결함 판정, 전체 투입/검사/불량의 정확한 정수, 계측 불확도. **not found**. 원문의 상대 개선율·그래프·통계를 가공하여 가짜 individual defect counts를 생성하지 않는다.

### 5.2 실제 검사법의 null/false reject 사례

[직접 관측] Rohn Kenneth L. Serapio, Jerry T. Diwata, Ernesto T. Antilano Jr.의 32nd ASEMEP 논문은 6×6×1.0 wettable-flank QFN, pitch 0.5(문맥상 mm) 및 ICOS leadless inspection에서 side body/pad 방식의 오판을 비교했다. §3의 denominator는 전체 검사 수량이며 방법별 30 lot, lot당 평균 약 2600개다. §4 및 Fig.7–9는 비정규 분포와 서로 다른 변동성을 보고한다. Fig.10–11은 제품 기울기에 따른 inspection window 정렬 차이를 설명한다. https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf .

**자료 자체의 주의점**: 웹 추출 결과에서 Fig.9의 본문은 body 평균 2.94%, pad 평균 0.37%라 했으나 도표의 구조화 추출은 다음과 같다. (스크린샷 실패: 실제 원도표와 추출 과정의 오류를 구분하지 못했다.)

| Fig.8–9 웹 추출의 통계량 | body | pad |
|---|---:|---:|
| lot 수 | 30 | 30 |
| 평균 false reject rate(%) | 2.946667 | 0.5203333 |
| 로트 간 표준편차(pp) | 2.654429 | 0.369963 |
| 논문 본문 평균(%) | 2.94 | 0.37 |

출처: 위 논문 p.3 Fig.8–9. Fig.9 추출의 두 평균 차이는 pad-body=-2.4263 pp이며 Welch 결과도 같은 값으로 표시된다. 이 차이와 표의 신뢰구간은 원시 lot count가 공개되지 않고 화면 확인이 되지 않았으므로 참고치로만 둔다. 0.37이 본문 오기인지 표 추출 오류인지: not found. 따라서 방향성(body의 false reject가 더 높음)은 사용하되 pad의 정밀 수치를 material/process coefficient로 채택하지 않는다. 본문은 추가 실험을 권고한다(§6).

[제한/추론] 평균 2600×30≈78000 검사/방법이라는 것은 근사 규모이지 정확한 분모가 아니며, 평균 false reject rate에 이 수를 곱해 false reject 정수를 만드는 것은 잘못이다. 로트 크기가 다르면 로트 평균과 합산 unit 비율은 다르다. 또한 false reject/전체 inspected와 P(reject | true good)는 분모가 다르다. 검사 false reject가 감소했다는 결과만으로 defect escape가 감소했다고 주장할 수 없다. 실제 민감도 및 검사상 참양품/참불량 라벨의 독립적인 표준: not found.

### 5.3 SAM은 제품 구성·물리·검사 조건에 영향을 받는다

[직접 관측/재현 실패] Hwang (2013), SAND2013-7280C, *Transducer and System Dependency of Scanning Acoustic Microscope Images for Plastic Encapsulated Microelectronics*. 두 업체 장비에 같은 공급자의 15,25,30,35,50,75 MHz 탐촉자를 사용하여 비교했다. Fig.11에는 500 thermal shocks 이후 MMBT2222 #130, #135에서 장비 1의 박리 표시를 장비 2에서 재현하지 못한 사례가 있다. Fig.12는 400 shocks 후 e-test를 통과한 AD795 #302의 SAM 표시 비교로, 탐촉자·장비 선택에 따라 신호가 달라진다. Fig.6에서는 die coating이 박리처럼 표시될 수 있음을 X-ray와 광학 단면 대조로 보여 준다. 이는 QFN saw defect의 직접 수율 자료가 아니라 비파괴 측정의 일반화 위험을 보여 주는 반례다. https://www.osti.gov/servlets/purl/1115026 .

[표준/확인] ESCC Basic Specification 25200 Issue 4 (ESA, 2024-02) §5.2–5.3, §8 및 p.24 Annex I는 instrument setting과 image interpretation pitfalls를 별도로 다룬다. Annex I를 실제 스크린샷으로 확인했다. 초점/gate 오류와 다층 간섭·낮은 음향임피던스 코팅은 거짓 박리 신호를, 포화 gain·echo overlap·박리부에 찬 액체는 거짓 접착 신호를 만들 수 있다고 정리한다. 제품 구성에 따라 특정 계면이 보이지 않을 수도 있으므로 검출 실패를 양품으로 간주하지 않는다. https://escies.org/download/specdraftapppub?id=4592 .

[제안/계측 모델] 각 계면의 실제 defect 상태 D∈{0,1}, 검사 결과 Z∈{0,1}, 검사 방법/setting m에 대해

$$Se_m=P(Z=1\mid D=1,m),\quad Sp_m=P(Z=0\mid D=0,m),$$

$$q_m=P(Z=1\mid m)=Se_m\,p+(1-Sp_m)(1-p),\qquad p=P(D=1).$$

모두 무차원 비율. Se의 분모는 참불량수, Sp의 분모는 참양품수, q의 분모는 해당 방법으로 유효 검사를 받은 고유 unit 수다. 동일 정의의 모집단, 일정한 Se/Sp, 결측 없음이 성립할 때

$$p=\frac{q_m+Sp_m-1}{Se_m+Sp_m-1}.$$

분모가 0이면 식별 불가능하며 0에 가까우면 오차가 증폭된다. 미지의 Se/Sp와 q 하나로 p를 정할 수 없다. 0~1 범위를 벗어난 역산은 가정·추정 오차를 점검해야지 무조건 clipping할 일이 아니다. 확률의 전확률 법칙에서 유도한 이 보고서의 검사층 제안이며 근거는 위 실제 SAM 및 QFN AOI의 관측 차이다.

[제안/합성 반례] 동일한 진짜 불량률 p=1%, 두 검사법의 Se=0.9를 고정하고 Sp_A=0.97, Sp_B=0.995로 가정하면 q_A=3.87%, q_B=1.395%다. 실제 불량률은 같아도 reject 차이는 2.475 pp다. 모두 설명용 가정값/대수 계산이며 Serapio 자료의 계수를 추정한 것이 아니다. 또한 공정 A가 p=0.5%로 B의 p=1%보다 실제 양호하더라도, A에 검사법 A, B에 검사법 B를 쓰면 q_A=3.435% 대 q_B=1.395%로 관측 순위가 반전된다. 따라서 서로 다른 검사 버전의 q 차이로 절단 레시피를 최적화하면 잘못된 레버를 선택할 수 있다.

### 5.4 양품률이 높아져도 이후 신뢰성이 나빠지는 경우

[직접 관측] Wei Sun, W.H. Zhu, Danny Retuta, F.X. Che, C.K. Wang, Anthony Y.S. Sun & H.B. Tan (2007), 8th IEEE EuroSimE, *Study on the Board-level SMT Assembly and Solder Joint Reliability of Different QFN Packages*, https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf . Fig.2–3은 lead pullback의 장단점을 보여 준다. 저자는 half-etch 형태의 pullback이 절단의 금속 번짐 및 공구 wear에 이롭지만, 후속 solder side wetting에는 불리하다고 설명한다. Table 1–2에서 각 시험 leg에 33 sample, -40~125°C, ramp/dwell 15분 조건을 보고한다. Leg6 6×6 mm punch QFN characteristic life=3400 cycles, Leg7 6×6 mm saw QFN(pullback)=2509 cycles이다. characteristic life는 Weibull 63.2% 누적 불량에 해당하는 cycle 수이지 모든 시편이 동일 횟수에서 불량이 되었다는 뜻이 아니다. 이는 절단 방식 및 설계가 함께 다른 비교이지 절단 단독의 인과효과가 아니다.

같은 자료의 Table 6–7은 Schubert의 BGA/CSP에 쓰였던 solder fatigue 모델을 QFN에 전이할 때 시험과 큰 차이가 생긴다고 보고한다. 예를 들어 Leg2 실측 3170 cycles에 원 모델 18380 cycles, Leg7 실측 2509 cycles에 원 모델 5647 cycles였다. 새 power law는 같은 실험 값으로 curve fitting한 결과가 ±20% 내외였으나 완전히 별도 holdout으로 검증했다는 근거는 확인하지 못했다. https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf .

[제한/추론] 이 사례는 '더 좋은 절단 직후 품질 = 더 좋은 출고 이후 신뢰성'이라는 최적화 목표의 일반화가 불가능하다는 경고이며, saw용 파괴계수의 실패를 직접 측정한 것은 아니다. 새 패키지로의 모형 전이 실패 사례로만 쓴다. 절단 시점과 thermal-cycle 이후의 동일 package-level paired defect raw counts: not found.

## 6. 비판을 반영한 최소 이산시간 모델 — 손상과 수율의 4층 구조

[제안] 기존 모델을 폐기하고 큰 FEM을 매 tick 실행하는 대신, 검증 가능한 부분을 유지하면서 아래와 같이 실패 조건을 드러내는 구조를 권고한다.

### 6.1 상태 업데이트: 경로별 손상, 이력과 미검증

패키지 i의 물리 상태 벡터를

$$S_i=(a_{ij},A_{ij},c_i,b_i,e_i,\ell_i,z_i^{latent},B_i^0,\mathrm{valid}_i)$$

로 둔다. a_ij[m]는 경로별 균열 길이, A_ij[m²]는 박리 면적, c_i[m]는 chip depth, b_i[m]는 burr, e_i[m]는 중심 오차, ℓ_i는 lead smear 상태(예: 길이 µm, bridge 여부), z_i^latent는 후속 위험 표지, B_i^0는 선행 불량 상태, valid_i는 검증 상태(범주)다. θ는 측정된 물성/하중 response 파라미터 집합으로 물리 단위를 보존한다. 실제 kernel에서 한 물리 step 동안 이벤트별 peak와 누적 길이를 계산한 후, 이벤트 ID와 양쪽 인접 package를 연결한다.

보수적인 성장 후보 플래그는

$$H_{ij,n}=\mathbf 1\{\max_{t\in[t_n,t_{n+1}]}R_{ij}(t)\ge1\}.$$

R은 해당 검증된 경로의 K/Kc 또는 G/Gc, H는 0 또는 1, t와 Δt는 s. 이 플래그가 1이라고 해서 균열 면적을 즉시 전체 패키지 면적으로 바꾸거나 100% 불량 확정하지 않는다. 필요한 성장률/파괴 경로 모델을 독립 확인한 경우에만 a 또는 A를 증가시킨다. H=0도 핵생성/피로/취급 손상을 배제하지 못한다. 근거: https://doi.org/10.1109/ECTC.2010.5490893 ; https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec .

동일한 절단 길이를 작은 tick으로 재분할해도 새로 난수를 반복 추첨하여 손상률을 바꾸지 않도록 한다. 가정한 hazard가 λ(s)[1/m]이면 구간의 누적 hazard H_s=∫ λ(s)ds, survival=exp(-H_s)이다. 예를 들어 일정 λ이면 전체 길이 L을 n개로 나눠도 survival=∏ exp(-λL/n)=exp(-λL)다(수학적 성질). 시간 hazard[1/s]와 길이 hazard[1/m]를 섞지 않는다. 실제 hazard coefficient와 joint likelihood: not found. 같은 cut를 공유하는 패키지의 독립 추첨을 기본 진실로 가정하지 않는다.

### 6.2 단일 지표 최적화와 동일 불량의 중복 계상 금지

[제안] 물리적 reject의 기준은 제품별 판정함수 f_spec(S_i)로, 검사 결과는 f_obs(S_i,method,settings)로 분리하고, hold/unknown/rework를 명시한다. 수율에는 고유 package ID 합집합을 사용한다. 여러 원인별 확률 p_j만 있을 때 결함 합집합 확률은 일반적으로

$$\max_j p_j\ \le P(\cup_j D_j)\ \le \min(1,\sum_j p_j)$$

이다(확률의 포함 관계 및 union bound). 독립일 때만 P(∪D_j)=1-∏(1-p_j)이다. p_j는 정의된 같은 모집단에서 해당 원인의 무차원 비율이다. 예를 들어 동일 두 원인의 p=1%인 가상 모집단에서 완전히 겹치면 전체 1%, 서로 겹치지 않으면 2%다. 독립 근사 1.99%는 상관의 증거 없이는 고정하면 안 된다. 원인별 겹침 자료: not found.

공정 전후 동일 양품 cohort에서 전체 N, 유효 paired 검사 n, 신규 reject k를 기록할 경우, n≤N이고 나머지 N-n의 참상태를 모르면 전체의 신규 불량 비율은 최소 k/N, 최대 (k+N-n)/N이다(관측 라벨 자체가 참값인 특수 가정). 결측이 보수적 수율을 악화시키는지 판단 가능하되 임의의 분모 선택으로 yield 개선을 만들지 않는다. 참라벨 오분류가 있으면 §5.3 검사 불확도까지 별도로 반영한다. 근거가 되는 검사 실패: https://www.osti.gov/servlets/purl/1115026 ; https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf .

[제안] 엔진의 비용 레버에서는 실제 절단 손실·검사 false reject·escape risk·재작업 비용·후속 신뢰성을 서로 다른 장부 항목으로 둔다. 비용 최적화와 품질 hard constraint를 혼합해 결과를 좋게 만들지 않는다. 참고 반례: Fang 등 2026 https://doi.org/10.3390/math14203670 ; Sun 등 2007 https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf .

## 7. (e) Held-out 반증 사례 — '잘 맞는 시험'이 아니라 틀렸으면 탈락시키는 시험

### 7.1 공개 데이터로 지금 할 수 있는 것과 할 수 없는 것

| 검증 과제 | 입력과 출력 | 한계 및 판정 |
|---|---|---|
| Anuar 2004 Fig.5–11 | 실제 공개 비교의 blade bond, OD, 상대 feed/rpm/depth 조건; 출력은 burr/chip/smear/치수 우열 | 수치 time history, 설계 행렬 원시 데이터·정확한 하중: not found. 숫자 수율 검증 아닌 조건별 순위 반증 |
| Turon 2007 Fig.5, Table 2–3 | DCB geometry, published traction law/strength, mesh size; 하중–변위와 개시 | 복합재의 numerical verification 후보, target saw validation 아님. 공개 결과를 이미 읽었으므로 blind라고 부르지 않음 |
| Serapio Fig.8–11 및 Hwang Fig.11–12 | 검사기/방식/tilt/part ID; 출력은 false reject 방향 및 cross-system discrepancy | 독립적인 검사 모델 challenge, physical cut yield validation 아님 |
| Sun 2007 Table 6–7 | 실험 leg별 구조 및 열사이클; 출력은 characteristic fatigue life[cycles] | 다른 패키지 전이 실패의 반례. 기존 fit 결과를 blind로 간주 금지 |
| 실제 몰딩 배열의 cut+defect held-out | full recipe history, force, independent properties, paired raw defect counts, uncertainty | **not found**, 아래 신규 실험을 설계만 함 |

원문 URL: https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf ; https://userweb.fct.unl.pt/~pgc/tame/Turon_Davila_Camanho_Costa__2007.pdf ; https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf ; https://www.osti.gov/servlets/purl/1115026 ; https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf .

### 7.2 H-C1: 양쪽 지지 변경 및 공구 변경에 대한 독립 반증 실험

[제안: 미수행] 공정 승인된 동일 QFN 제품에서 다른 날짜/미사용 lot의 strip을 시험 단위로 확보한다. 현재 lot ID, fixture 실측 강성, blade ID, feed 및 actual time history: not found. 임의 레시피 숫자를 실측인 것처럼 채우지 않는다. 공정 책임자가 안전하게 승인한 범위에서 두 지지 조건 S0,S1 및 두 blade 상태/방식 B0,B1을 선정하고, 각 조합에 독립 strip을 무작위로 배정한다. 각 변경 조건은 보정에 쓰지 않은 조합으로 일부를 봉인한다. 전이 검증과 보간 검증은 구분한다.

**독립 입력 history:** 시각 t=0은 fixture 고정 및 시작 좌표 확인. 이후 t[s], x/y/z[m], v_f[m/s], N[rpm], depth[m], force vector[N], spindle baseline/load[W], Q[m³/s], 온도[K], 진동/런아웃(단위·대역폭 명시), tape/jig 상태, 남은 브리지, cut pass order, blade dress 및 누적 사용 이력, 재료별 A_i(s)[m²], pre-cut SAM/외관을 기록한다. 각 구간 시작/끝과 실제 센서 동기화 및 불확도를 freeze한다. force history를 model input으로 사용한 시험에서는 force 예측을 독립적으로 검증했다고 주장하지 않는다. 따로 force-blind subtest를 둔다.

**예측량:** cut별 peak force[N] 또는 측정하중을 입력으로 한 peak K[MPa√m]/G[J/m²], 정상 kerf와 중심 오차[µm], chip/burr 최대 깊이[µm], 계면별 박리 면적[mm²] 또는 reference 면적 대비 %, 파괴 경로 분류(interface/bulk/mixed/unknown), 그리고 신규 참불량 count 및 비율(pp). 별도의 파괴 단면 검사와 SAM을 서로 독립된 관측으로 사용한다.

**반증 조건:** 평균 수율이 맞아도 다음 중 하나를 사전 기준 밖으로 틀리면 해당 서브모델을 실패 처리한다.

- 다른 지지 조건의 peak/상위 손상 분포 순위를 맞추지 못함.
- 파괴 경로가 바뀌었는데 같은 단일 계면 Gc로만 설명.
- blade 변경의 burr와 surface/chip trade-off를 단일 monotone wear로 예측.
- force peak 또는 단면의 측정값과 추정값 차이가 허용 범위 밖.
- 검사층 변경의 효과와 물리층 변경의 효과를 분리하지 못함.
- 평균 yield만 맞고 severe-defect false negative가 허용한계를 넘어섬.

실험의 근거: Anuar/Taib 지지·blade DOE https://doi.org/10.1109/EPTC.2004.1396622 ; Xiao 등 혼합 파면 https://doi.org/10.1109/ECTC.2010.5490893 ; Hwang 검사 반례 https://www.osti.gov/servlets/purl/1115026 .

### 7.3 H-C2: 동일 제품 검사방식만 변경하는 음성 대조 및 장비 간 재현 시험

[제안: 미수행] H-C1 이후의 패키지들을 절단/취급 이력이 변하지 않는 조건에서 A/B 두 검사 방식으로 순서를 무작위화해 스캔한다. 검사 기계가 제품 상태를 변화시킬 위험이 있다면 별도 paired split 및 sham handling을 둔다. 원시 검사 설정 및 part ID를 보존하고, 알고 있는 결함/양품 reference와 독립 단면 판독자를 활용한다. 희생 단면은 검사기 출력이 양성이었던 시편뿐 아니라 음성에서도 무작위로 선정한다. 일부만 선택하여 단면을 확인하는 경우에는 표본확률을 기록하고 가중 분석한다. 이 조치는 verification bias를 피하기 위한 설계 제안이다.

Null 가설은 물리 상태가 변하지 않은 검사-only 변경에서 물리 모델의 predicted true defect rate가 달라지지 않는다는 것이다. 검사 관측 q는 바뀔 수 있다. 출력은 Se, Sp, q의 pp 오차와 동일 unit label의 불일치율이다. 각 inspection type의 참양품/참불량을 검증한 confusion matrix를 기록하고, 불확실한 판독은 제3상태로 둔다. 동일 ID의 두 검사 판정이 불일치하는 횟수 b=n(A positive,B negative), c=n(A negative,B positive)에 대해 관측 양성률 차이는 (b-c)/n [무차원], n은 양쪽 유효 검사 수다. 이는 쌍비율 차이의 정의이며 test의 유의성을 자동 보장하지 않는다. 독립 strip/lot 수준 상관을 고려하여 사전 정한 paired interval로 판단한다.

만일 q 개선이 컸는데 참불량이 동일하다면 그것은 검사 false reject 감소 또는 검사 민감도 차이이지 절단 개선의 실증이 아니다. Hwang 및 Serapio가 직접 제기한 문제가 이 음성 대조의 근거다. https://www.osti.gov/servlets/purl/1115026 ; https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf ; ESCC의 설정 기록 https://escies.org/download/specdraftapppub?id=4592 .

### 7.4 허용오차를 결과를 보기 전에 선택하는 방법

[제안] tolerance는 논문에 나온 가장 큰 residual 또는 좋아 보이는 R²에 맞춰 설정하지 않는다. 검증 시작 전에 intended use(레시피 순위, 절대 수율, 안전한 설정점 검색), 제품 판정 경계, 위험한 false negative 허용한계 및 최소 의미 있는 개선량 Δ_decision을 품질/공정 책임자가 정한다. 실제 제품 규격·경제 손실 함수 및 고객 허용량: not found. 이에 따라 수치 예시는 보편적인 pass 기준으로 제공하지 않는다.

| 사전 동결 endpoint | 오차 단위와 분모 | 합격 기준 결정 원칙 |
|---|---|---|
| kerf/offset/edge chip/burr | µm, 사전 지정 paired location 수 n | 제품의 허용오차 예산 중 모델 허용분; 단면 계측 분해능과 반복성으로 확인 |
| 힘/온도 | N/K, sensor timestamp 및 event 수 | 센서 동적 calibration과 응답 차이; peak와 평균을 분리 |
| delam area ratio | percentage points, 해당 계면의 reference area | 단면 또는 검증된 SAM에 대한 측정 불확도와 고객 판정 영역 |
| 불량률 및 레시피 차이 | pp 또는 ppm, 고유 검사/참라벨 확인된 package 수 및 lot 수 | 의사결정에 필요한 최소 효과·품질 상한; 군집 interval |
| 중대 불량 누락 | FN/(TP+FN) 및 count | 위험한 false negative 상한을 미리 고정; 평균 개선으로 상쇄 금지 |
| 새 모델/기존 모델 | 같은 held-out 입력에서 paired error 차이 | 복잡한 모델이 단순 기하/상수율 기준을 이기는지, 사전 오차 margin |

정의: e_i=ŷ_i-y_i, MAE=Σ|e_i|/n, bias=Σe_i/n, RMSE=√(Σe_i²/n). 모두 y의 단위. Ppm=10^6 k/n, pp error=100( p_hat-p_obs ), p_hat 및 p_obs는 동일 정의·분모의 무차원 비율이다. TP는 참불량 중 검사 양성, FN은 참불량 중 검사 음성이다. 절단 1개를 공유하는 다수 package는 같은 cluster로 처리한다. 각 항목의 샘플수와 결측 규칙도 사전에 동결한다.

[제안/guard band] 측정과 입력/예측의 불확도를 고려한 차이의 표준불확도는

$$u_e^2=u_{\hat y}^2+u_y^2-2\,\operatorname{cov}(\hat y,y),\qquad U_e=k_{\rm cov}u_e.$$

u_e,u_hat_y,u_y,U_e는 y와 동일한 단위, cov는 그 단위의 제곱, k_cov는 무차원 coverage factor. 실제 uncertainty budget을 확보한 스칼라에 한해 |e|+U_e≤τ를 합격의 보수적 규칙, |e|-U_e>τ를 실패, 그 사이는 불확정으로 제안한다. τ는 사전 tolerance이며, 이 규칙은 특정 국제 표준의 강제 조항이 아니다. NIST TN1297의 결합·확장 불확도 개념 참고: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty . 모델 불확도와 표본 신뢰구간을 같은 항목으로 중복 계산하지 않는다. actual uncertainty numerical values: not found.

[제안/검정력] 독립 동일분포 표본에서 0건 관측의 단측 상한 p_U=1-α^(1/N)은 참불량률이 0이라는 뜻이 아니다. 동일 strip 군집에 적용하여 N을 개별 package 수로 부풀리지 않는다. 예를 들어 같은 m개를 갖는 cluster에 동일 intraclass correlation ρ≥0을 가정한 평균의 분산 팽창 factor는 1+(m-1)ρ이고, 설계 근사 N_eff≈N/[1+(m-1)ρ]다. 이는 상관을 무시한 표본 수 과장을 설명하는 설계용 식이며, N_eff를 exact binomial 상한에 기계적으로 대입해 정확한 CI라고 부르지 않는다. 독립 lot를 확보하고 pilot으로 군집 변동성을 추정한 뒤 재표본화나 계층모형으로 검정력을 계산한다. 독립 이항 신뢰구간의 근거: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm . 로트별 실제 상관 ρ, 변동성, severe-defect 비율과 적정 sample size: not found.

### 7.5 승격의 필요조건 — 반례에 살아남아야 한다

[제안] 학습/보정, 수치 검증, 독립 물리 검증, 검사 검증, 운영 검증을 별개 gate로 둔다.

| Gate | 통과해야 할 사항 | 실패 시 처리 |
|---|---|---|
| V0 geometry & events | 제거된 재료/절단 ID/시간분할·저장복원 일관성 | 물리 모델 이전에 구현 오류 수정 |
| V1 constitutive & mesh | 독립 쿠폰, 경로별 인성, 수치 정밀도/피크 및 메시 수렴 | strength를 바꾸어 맞춘 계산은 별도 표시, 원 물성으로 승격 금지 |
| V2 cut physics | held-out support/blade/stack의 단면·부하·모드별 측정 비교 | 적용 영역 축소, 해당 레시피 순위 보류 |
| V3 observation | 검사-only 대조, device별 repeatability/reproducibility | 물리 yield와 관측 yield를 나눠 uncertainty로 반환 |
| V4 yield decision | 독립 lot의 사전 허용오차, 심각 불량 상한, 단순 baseline 대비 가치 | 절대수율·자동 최적 설정점 승인 금지 |

특히 동일 데이터에서 식별한 θ로 그 데이터의 error를 다시 계산하는 것은 calibration residual이며 held-out가 아니다. FEM으로 산출한 G를 같은 FEM 결과와 맞춘 것은 numerical verification이지 독립 force 및 파단 시험으로 확인한 물리 validation이 아니다. 기존 출판 논문의 public output을 이미 읽었으므로 이번 연구에서 수행한 진정한 blind prediction은 **없다**. 결과를 동결하기 전에 실제 H-C1/H-C2의 계수 및 tolerance를 확정하고 holdout outcome을 분리 보관해야 한다. 일반적 검증 체계 참고: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; 구체적 전이 및 fit 사례 https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf .

## 8. 확립된 것·반대 증거·미확보를 최종 구분

| 쟁점 | 판정 | 범위/출처 |
|---|---|---|
| 기존 균열에 대한 K/G 기준 | 확립, 탄성/준정적·정의 일치 조건부 | https://doi.org/10.1115/1.3173668 ; https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec |
| 강도가 높은 계면은 항상 계면 파괴가 먼저 발생 | 기각, 혼합 파면의 실제 반례 | https://doi.org/10.1109/ECTC.2010.5490893 |
| 하나의 Gc가 CZM 개시/성장을 결정 | 기각, traction law 식별과 메시 문제 | https://doi.org/10.1016/j.engfracmech.2006.08.025 |
| 낮은 wear/높은 RPM으로 모든 지표 개선 | 조건부·논쟁/일반화 기각 | https://doi.org/10.1109/EPTC.2004.1396622 |
| SAM 및 AOI가 물리 손상의 정답 | 기각, 검사 재현 실패 및 false reject | https://www.osti.gov/servlets/purl/1115026 ; https://escies.org/download/specdraftapppub?id=4592 ; https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf |
| 합성 최적화 결과가 양산 품질 개선 증거 | 기각, 시뮬레이션과 독립 데이터의 차이 | https://doi.org/10.3390/math14203670 |
| 절단 양품 개선은 후속 신뢰성 개선과 항상 동일 | 기각, lead pullback trade-off | https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf |
| 표준 접착 시험의 적용 | 관행/규격 확인, 동적 절단 계수와 동일하다는 증거 없음 | https://store-us.semi.org/products/g06900-semi-g69-test-method-for-measurement-of-adhesive-strength-between-leadframes-and-molding-compounds |
| 절단 수율에 대한 동일 조건의 독립 반복시험 실패 논문 | not found | SAM 관측 재현 실패와 downstream 모델 전이 실패는 위에 보고했으나 동일 saw recipe의 직접 독립 replication failure로 바꾸어 부르지 않음 |
| 절단 조건별 raw cut sections + package k/N + 독립 계수 + instrument uncertainty | not found | 확인된 개별 원문 및 결손 §5.1 |
| 반증용 H-C1/H-C2 실측 및 실제 사전등록 | not found, 설계만 제안 | §7 |

## 9. 최종 권고 — 이 시각이 우리 사례를 무엇으로 바꾸는가

| ID | 우리 공통 물리 엔진/TAKT에서 바꿀 것 | 직접 근거 URL |
|---|---|---|
| S117-C01 | 몰딩 전력/경화/금속 finishing·초기 박리와 cut 신규 손상을 별도 상태로 관리 | https://doi.org/10.1109/IEMT.2006.4456483 ; https://doi.org/10.1109/ECTC.2010.5490893 |
| S117-C02 | 평균 두께·feed·공구 wear만 사용하지 않고 street별 stack, support/브리지, cut transient, radial/lateral wear 분리 | https://www.nazrulanuar.com/author/wp-content/uploads/2008/11/c3-0004pg298-302.pdf |
| S117-C03 | SEMI G69 계수의 시험법/단위/시편/잔류응력과 파면을 기록, 실제 파괴 경로와 rate의 미검증 표시 | https://store-us.semi.org/products/g06900-semi-g69-test-method-for-measurement-of-adhesive-strength-between-leadframes-and-molding-compounds ; https://www.instron.com/wp-content/uploads/2024/07/characterisationinterfacialcrackinginmicroelectronicpackagingpdf.pdf ; https://doi.org/10.1109/ECTC.2010.5490893 |
| S117-C04 | 계면 강도·Gc·CZM mesh 보정값을 각각 분리하고 물리 계수의 자동 변경 금지 | https://userweb.fct.unl.pt/~pgc/tame/Turon_Davila_Camanho_Costa__2007.pdf |
| S117-C05 | 상온 건조 Gc에서 가혹환경/다른 mixity로 외삽 금지, 온도·수분·속도별 validity card | https://doi.org/10.1109/ICEPT.2009.5270607 ; https://repository.tudelft.nl/file/File_b3830d3e-40e5-494f-aa50-c307b365abec |
| S117-C06 | 물리 defect와 검사 false reject/escape를 별도 observation model로 분리; 동일 ID의 검사-only 대조 실시 | https://www.osti.gov/servlets/purl/1115026 ; https://escies.org/download/specdraftapppub?id=4592 ; https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf |
| S117-C07 | Ppk/정규 OOS를 치수 지표로 한정, 꼬리와 lot mixture 검증 및 합성 최적화와 현장 validation 구분 | https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm ; https://www.itl.nist.gov/div898/handbook/ppc/section4/ppc47.htm ; https://doi.org/10.3390/math14203670 |
| S117-C08 | 즉시 손실과 잠재 damage/후속 reliability를 분리, 공정 레시피의 경제·품질 목표 충돌을 별도 판정 | https://www.utacgroup.com/wp-content/uploads/2019/09/EuroSime2007_SunW_TCoB_QFN.pdf ; https://doi.org/10.3390/math14203670 |
| S117-C09 | H-C1 신규 lot와 H-C2 검사-only 음성 대조, 독립 계수, 사전 tolerance·uncertainty·중대 결함 누락 한계; V4 전 절대수율 승인 보류 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://doi.org/10.1109/EPTC.2004.1396622 ; https://www.osti.gov/servlets/purl/1115026 |
