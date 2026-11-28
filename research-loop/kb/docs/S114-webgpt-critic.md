---
id: S114-webgpt-critic
question_id: S114
domain: semiconductor-processes
source: webgpt-critic
title: 다이 접착층의 두께와 빈 공간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIE_ATTACH 행의 공정 모델·실측 연결 한계
---
# S114 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S114 반증 보고서 — 접착제 다이 접합의 BLT·보이드 축약 모델은 언제 실패하는가

조사일: 2026-11-29. 조사 방식: 일반 채팅에서 GitHub 원문 확인, 웹 검색, 공개 논문·학회 자료·공식 검사 지침 열람. Deep Research 미사용.

## 0. 판정 요약과 조사 범위

기존 종합 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S114/webgpt.md (master, blob 89fcaaad7b787a75524cf1f954d69a37020b3f4b)를 먼저 읽었다. 기존 보고서의 Stefan/power-law 해석해, 유한 체적 전환, 자료 목록 및 일반적인 시험 계약은 반복하지 않는다. 이번 조사에서는 새 출처를 중심으로 그 모델을 **반증할 수 있는 관측과 실패 방향**을 찾았다. 기존 출처는 교차 확인이나 직접적인 반례에 필요한 경우만 재인용한다.

대상은 액상 또는 페이스트 고분자 접착제를 사용하는 다이 접합이다. 일반 구조용 접착제·실리콘 오일·B-stage 필름·Ag 소결의 연구는 적용 대상이 다른 **기구적 반례/계측 비교**로 명시하고, 그 물성이나 허용값을 실제 다이 접착제에 이식하지 않는다. TAKT의 실제 접착제 품명, lot, 장비 힘 제어 이력, 실제 공정 허용폭은 제공되지 않았다.

판정 표기:
- **확립**: 명시한 경계조건에서의 물리식, 수학적 결과 또는 계측 원리.
- **실측 반례**: 문헌에서 특정 조건의 관측과 예측 불일치가 제시됨.
- **영 결과**: 특정 실험에서 효과를 확인하지 못함; 효과가 정확히 0이라는 뜻은 아님.
- **관행**: 특정 업체·시험법에서의 선택, 일반 법칙 아님.
- **논쟁/미해결**: 여러 기구의 상대 기여, 외삽, 인과 및 재현성에 불확실성이 남음.
- **제안/유도**: 본 보고서의 구현/실험 설계/계산이며 발표된 실측값이 아님.
- **not found**: 이번 검색에서 요청된 수준의 자료를 확인하지 못함. 부재의 증명은 아님.

**핵심 결론: BLT 압착 해석해를 폐기할 이유는 없지만, 그 식의 성공으로 보이드 모델까지 채택하면 안 된다.** 두께의 유동 저항, 접촉선의 연결성, 가스 압축·배출, 경화 중 질량이동, 검사기의 관측 연산은 다른 검증 대상이다. 특히 다음 네 가지는 기존 일반론을 실제 반증 계약으로 바꾸어야 하는 이유다.

| 반증 | 관측된 결과와 한계 | 우리 엔진에 주는 의미 |
|---|---|---|
| 압착 모델의 정확한 힘 예측 | Almeida et al. (2026) 구조용 epoxy 연구에서 이론력이 실험보다 커지는 경향, 최대 힘 정합에 높이 오차를 부과 | 최종 두께 한 점을 맞춘 것과 힘–두께 전체 이력 예측을 분리. https://doi.org/10.1007/s44245-026-00210-1 |
| 압착이 기포를 단조 감소시킨다는 가정 | Müller et al. (2023), 공기 포켓 방출 시 힘 급락, 시뮬레이션 방출 시점 약 20 µm 차이; 재폐쇄 가능 | 기포의 연결/분리 사건과 압력 보존이 필요. https://doi.org/10.1007/s42757-021-0125-3 |
| 모든 공정 레버가 결함에 영향을 준다는 가정 | Cantos et al., 도포 높이 효과 검정 p=0.1188, 노즐 변경은 불량률 차이 | 레버 효과를 일괄 부여하지 말 것. https://seipi.org.ph/wp-content/uploads/2026/01/34TH-ANTS_A-SIX-SIGMA-APPROACH-TO-ADDRESS-HIGH-PPM-AT-DIE-ATTACH-DUE-TO-EPOXY-RELATED-REJECTS.pdf |
| SAM의 밝은 결함만 보이드로 읽는 가정 | Bolebruh et al. (2020), 희미한 C-scan 결함이 Q-BAM 및 실제 단면에서 확인됨 | 검사 미검출과 실제 무결함을 구분. https://doi.org/10.1088/1757-899X/919/2/022003 |

정식 독립 연구기관의 동일 다이 접합 모델·동일 조건 재현 실패 보고서: **not found**. 그러나 아래에 기술하는 저자 자신의 실험–이론 불일치, 국소 영 결과 및 생산 결함 사례는 실제 반증 근거다. 이를 독립 재현 실패라고 과장하지 않는다.

## 1. (a) 공정 경계와 입력 측정의 함정 — 설정값은 물리 입력이 아니다

### 1.1 반증 가능한 경계

도포기 → 젖기 시작 → 다이 압착/위치 제어 → 헤드 해제 → 경화 대기 → 경화 → 검사로 경계를 분리한다. 다음은 제안하는 최소 관측 계약이다. 경화 전후나 헤드 해제 전후를 합치면 두께/보이드 차이가 어느 모델의 오차인지 식별할 수 없다. 압착 후 언로딩에서 공기 침입 형태가 관측된 사례는 Almeida et al. (2026), Fig. 16, https://doi.org/10.1007/s44245-026-00210-1 ; 경화 전 대기시간을 달리한 실제 다이 접합 연구는 Paktramook et al. (2017/2018), https://indico.global/event/8304/contributions/76318/contribution.pdf 및 https://doi.org/10.1109/ECTICON.2018.8619956 .

| 입력/경계 | 무엇을 측정해야 하는가 (제안) | 빠진 경우에 생기는 잘못된 결론 |
|---|---|---|
| 도포량 V_d [m³ 또는 µL] | 도포 전후 질량, 동일 lot의 밀도, 초기 3D 높이맵. 개별 shot ID; 노즐에 남은 재료, 도포 영역 밖 손실 구분 | 공압이나 밸브 시간만으로 V_d를 확정. 동일 질량의 고리형과 중앙점형을 동일 상태로 취급 |
| 점도 η [Pa·s] | 온도·전단률·gap·벽 재질·사전전단·휴지/해동/사용시간. 회전 및 가능한 모세관 레오미터 결과 | 브룩필드 단일 수치를 모든 유동에 적용, 겉보기 점도 변동을 경화 반응으로 오인 |
| 배치 하중 F(t) [N] | 로드셀 영점·동적 교정·샘플 시간·실제 접촉력·헤드 위치, 압축을 양수로 정의 | dispensing pressure [Pa]를 placement force [N]로 대입. 공압 액추에이터의 유효 면적과 마찰을 무시 |
| gap h(t) [m] | 무부하 기판면, 다이 하부면, 헤드/지그 순응도, 다이 기울기. 접촉식 변위 또는 독립 광학 계측 | 헤드 명령 z와 wet BLT를 동일시. 힘과 높이 모두를 독립 경계조건으로 강제 |
| 초기 포획 공기 | 도포 3D 형상, 첫 접촉 시 젖음 마스크, 외부 연결 경로, 초기 기포 분포 | V_d 및 평균 h만으로 기포 개수와 면적을 확정 |
| 경화/대기 | 실제 시편 온도 T(t), 대기시간, 경화도, 수분/휘발분, 기체 배출 경계 | 경화 후 결함을 전부 최초 압착에서 생겼다고 가정 |

측정법의 근거: Müller et al. (2023) §4.2.1의 질량 측정·변위·하중·광학 이력 https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf ; Almeida et al. (2026) §2.3, §2.5의 레오미터 및 gap 교정 https://doi.org/10.1007/s44245-026-00210-1 ; 실제 다이 접합 노즐과 점도 관리 https://seipi.org.ph/wp-content/uploads/2026/01/34TH-ANTS_A-SIX-SIGMA-APPROACH-TO-ADDRESS-HIGH-PPM-AT-DIE-ATTACH-DUE-TO-EPOXY-RELATED-REJECTS.pdf ; 밀도/하중 표준 범위 https://store.astm.org/standards/d1475 및 https://store.astm.org/e0004-24.html (유료 전문은 열람하지 않음).

질량법에서 주사기 내부의 포함 기포 때문에 bulk density가 진짜 액체/고체 혼합물 밀도와 다를 가능성을 구분해야 한다. 질량 m [kg], 재료 밀도 ρ [kg/m³], V_l=m/ρ [m³]는 가스 질량을 무시한 재료 체적의 정의다. 초기 가스 부피 V_g가 존재하면 외형 체적은 V_l+V_g이다. 그러므로 질량법과 3D 외형법 차이를 곧바로 계측 오류라 결론짓지 말고 별도의 초기 공기/밀도 검사 후보로 둔다(제안). 실제 접착제에서 두 방법을 동시에 교정한 공개 paired 데이터 및 분해능: **not found**.

### 1.2 실제 생산의 영 결과와 점도 방향 반례

Cantos, Lopez, Wagan, *A Six Sigma Approach to Address High PPM at Die Attach Due to Epoxy Related Rejects*, 34th ASEMEP National Technical Symposium, 공개 PDF 경로 2026-01(정확한 학회 개최일은 원문에서 not found). 이 산업 발표의 §3.3 및 Fig. 11–16, Table 2, §3.4를 확인했다. 출처: https://seipi.org.ph/wp-content/uploads/2026/01/34TH-ANTS_A-SIX-SIGMA-APPROACH-TO-ADDRESS-HIGH-PPM-AT-DIE-ATTACH-DUE-TO-EPOXY-RELATED-REJECTS.pdf .

| 결과 | 보고된 수치 | 비판적 해석 |
|---|---|---|
| 도포 높이 비교 | 50–70 µm, p=0.1188 (Fig. 12, Table 2) | 그 범위에서 해당 불량률 차이 증거 부족. 압착 stand-off의 영향이 없다는 뜻 아님 |
| 노즐 변경 | 신형 74/36,185, 구형 264/36,185 reject (Fig. 14) | 형상/분산 정보 누락 시 도포량 평균만으로 차이 설명 불가 |
| 접착제 사용시간과 점도 | r=-0.97868, p=0.0213, N=4 (Fig. 16) | 해당 생산 관측에서는 점도 하락 방향. 표본이 작고 온도/전단 이력 분리 불충분 |
| 공압·점도 범위 | 70–90 kPa, 20,400–27,000 cP (Table 2) | 해당 도포기의 관리창. SI 변환 점도 20.4–27 Pa·s. 압착용 K,n이나 하중값 아님 |

본 표의 모든 관측값은 위 PDF에서 가져왔다. 장비 설정, 노즐 개선, 점도 관리가 함께 변경된 전후 결과로부터 개별 보이드 인과 계수를 추정하면 안 된다. 예를 들어 reject율 100×74/36185≈0.205%, 100×264/36185≈0.730%로 차이 약 −0.525 percentage point(pp)다(원문의 개수를 사용한 본 보고서 계산). 분모는 검사한 제품 수이며 결함 면적 분모가 아니다. 동일 die의 X-ray void fraction, BLT, 힘 이력, 전단률/온도 조건의 paired raw table 및 로드셀 불확도: **not found**.

비판적 통계 해석: p>0.05를 귀무가설의 입증으로 해석하지 않는다. '효과 없음'을 엔진 레버의 물리 상수 0으로 넣으려면 별도의 동등성 한계와 불확도를 정한다. Wasserstein & Lazar (2016), *The ASA Statement on p-Values: Context, Process, and Purpose*, The American Statistician 70(2), 129–133, https://doi.org/10.1080/00031305.2016.1154108 . 따라서 기존 모델이 점도가 시간에 따라 무조건 증가한다고 설정했을 때 위 생산 사례는 반대 방향을 검토할 근거이지, 모든 epoxy가 시간이 지날수록 묽어진다는 증거는 아니다.

### 1.3 하중 분해와 구조물 순응도

제안하는 준정적 힘 수지(이상화):

$$F_{\rm meas}-F_{\rm tare}=F_l+F_g+F_{\rm stop}+F_{\rm cap}+F_{\rm other}.$$

모든 항 단위 N. F_l은 액체 유동 저항, F_g는 외기에 대한 포켓 게이지 압력의 면적 적분, F_stop은 스페이서/고체 접촉력, F_cap은 접촉선/표면장력의 수직 성분(부호 가능), F_other는 미보정 마찰·헤드 가속·탄성 등 잔여. 면적 적분에서 액체와 기체 영역을 중복하지 않는다. 준정적이지 않은 경우 질량×가속도의 관성 항도 분리한다. 지그 강성 k_m [N/m]의 독립 교정으로 단순화된 순응 변위 Δh=F_meas/k_m [m]의 부호와 기준을 실제 장비 좌표에서 정한다. 이러한 수지의 필요성은 힘–gap 측정 오차 및 포켓 방출에 따른 힘의 변화에서 확인된다. https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1007/s42757-021-0125-3 .

즉, 센서의 힘이 증가해도 점도가 증가했다는 유일한 결론은 나오지 않는다. 힘–gap–온도–가스 관측을 함께 기록해야 원인 분해가 가능하다. 실제 TAKT 다이 본더 k_m, 오프셋 및 동적 교정 자료: **not found**.

## 2. (b) 압착 유동의 숨은 가정과 수학적 반례

### 2.1 작은 높이 오차가 큰 힘 오차로 증폭되는 문제

기준식만 재인용한다. 평행한 강체 원판, 등온, 비압축성 Newtonian, no-slip, 얇은 gap, 관성 및 모세관력 무시, U=-dh/dt>0 [m/s], 점도 η [Pa·s], 젖음 반경 R [m]일 때,

$$F_0=\frac{3\pi\eta R^4 U}{2h^3}\quad\text{(고정 젖음 반경)},\qquad
F_v=\frac{3\eta V_l^2 U}{2\pi h^5}\quad\text{(초기 체적 보존 원형 자유 경계)}.$$

F_0,F_v [N], V_l [m³], h [m]. 근거: Almeida et al. (2026) §2.4, https://doi.org/10.1007/s44245-026-00210-1 ; 기존 검토 논문 Engmann, Servais, Burbidge (2005), JNNFM 132, 1–27, https://doi.org/10.1016/j.jnnfm.2005.08.007 .

위 식을 로그 미분한 본 보고서의 민감도 유도:

$$\frac{dF_0}{F_0}=\frac{d\eta}{\eta}+4\frac{dR}{R}+\frac{dU}{U}-3\frac{dh}{h},$$
$$\frac{dF_v}{F_v}=\frac{d\eta}{\eta}+2\frac{dV_l}{V_l}+\frac{dU}{U}-5\frac{dh}{h}.$$

예를 들어 실제 h=50 µm를 55 µm로 기록했다면(가상 시험값) 힘 예측 비율은 고정 반경에서 (50/55)^3≈0.751, 자유 경계에서 (50/55)^5≈0.621이다. 실제보다 각각 약 25%, 38% 작게 예측할 수 있다. 반대로 45 µm로 기록하면 비율 약 1.372 및 1.694이다. 이는 특정 장비 오차 수치가 아니라 위 식의 정확한 민감도 예제다.

따라서 실험 결과를 보고 h의 영점을 조정한 뒤 최대 힘이 잘 맞는다는 것은 독립 물성 검증이 아니다. 자유 경계에서 h 오차와 η 오차, V_l 오차가 서로 보상될 수 있고, 단일 힘 관측으로는 식별 불가다. 해결: dry-contact reference와 광학 높이 표준을 별도 실험에서 동결하고, 그 후 하중 잔차의 부호/곡률을 그대로 남긴다.

### 2.2 새로운 실측 반례 — 이론이 힘을 과대 예측하고 표면 처리 효과가 약한 경우

Pedro M. S. Almeida, Daniel G. L. Raymundo, Alireza Akhavan-Safar, Ricardo J. C. Carbas, Eduardo A. S. Marques, Alexandre Afonso, Jana Hrachova, Hans Leenders, Lucas F. M. da Silva (2026), *Experimental investigation of squeeze flow mechanics of structural adhesives in dissimilar polymer–metal joints*, Discover Mechanical Engineering 5, 59. 공개 본문, Fig. 2, Table 1, Fig. 7, 9, 12–16: https://link.springer.com/article/10.1007/s44245-026-00210-1 .

- 조건: 구조용 2액형 epoxy, 초기 10×10×2 mm 도포 패치, 압착 0.1 mm/s, 일부 0.5 mm/s, 마지막 gap 0.3 mm.
- 결과: 처리된 Al/PP와 처리하지 않은 표면의 전체 힘 및 퍼짐 차이는 작았지만 이론력은 측정력을 대체로 초과했다. 저자들은 일부 비교에서 높이 오차를 부과해 최대 힘을 맞췄다(Fig. 9, 12–14).
- Fig. 12의 고속 조건에서는 높이 오차 42 µm를 부과한 사례가 있다. §3.4에서 거칠기가 약 3 µm인 laser-treated Al에도 전체 힘의 뚜렷한 차이가 없었으며 해당 시험의 최소 gap은 300 µm였다.
- 결과 한계: 실제 접착제 다이 접합의 얇은 층에 같은 비율로 외삽할 수 없다. 곡선에는 반복 분산대가 빠져 있다. 일부 표면 처리 조건은 기밀이다. 서로 다른 표면에 따른 보이드율의 통계적 동등성 검증 및 원시 하중 시계열: **not found**.

위 수치와 관측 출처는 논문의 §2.2–2.5, §3.1–3.4이다. 우리에게 중요한 것은 접촉각/표면 거칠기 모델을 무조건 활성화하지 않는 동시에, 특정 구조용 실험에서 영 결과가 나왔다고 실제 미세 gap의 젖음/박리 모델까지 빼지 않는 것이다.

### 2.3 no-slip이 깨지면 힘의 부호가 아니라 두께 예측 방향이 달라진다

H. M. Laun, M. Rady, O. Hassager (1999), *Analytical solutions for squeeze flow with partial wall slip*, Journal of Non-Newtonian Fluid Mechanics 81(1–2), 1–15, https://doi.org/10.1016/S0377-0257(98)00083-4 ; 대학의 저자/서지 및 초록 https://orbit.dtu.dk/en/publications/analytical-solutions-for-squeeze-flow-with-partial-wall-slip/ . 이 논문은 부분 미끄럼이 있을 때의 압착력과 전단/슬립 분리 방법을 제시한다. 전문 직접 접속은 403이므로 아래는 표준 Navier 경계조건에서 직접 유도한 특수 경우이며 논문의 수식 그대로라는 주장이 아니다.

두 면에 동일한 slip length b [m], 속도 u [m/s], z는 gap 수직 좌표 [m], 정지 평판 기준 u(0)=b∂_zu(0), u(h)=-b∂_zu(h). G=-∂_rp [Pa/m]로 놓으면, Newtonian 유동에서

$$q=\frac{Gh^3}{12\eta}\left(1+\frac{6b}{h}\right),\qquad q=\frac{Ur}{2},\qquad
F_b=\frac{3\pi\eta R^4U}{2h^3(1+6b/h)}.$$

q [m²/s]는 단위 둘레 길이당 두께 적분 유량. b=0이면 no-slip. 힘 제어의 고정 반경에서는 U_b/U_0=1+6b/h (같은 h,F,η,R에서 비교). 즉 실제 슬립이 존재하면 같은 접근 속도에서는 힘이 작고, 같은 힘에서는 더 빨리 얇아진다. 가상 민감도 b=2.5 µm, h=50 µm이면 F_b/F_0=1/1.3≈0.769; h=10 µm에서는 0.4. 실제 접착제의 b 값이라고 주장하지 않는다. 측정 조건을 명시한 액상 다이 접착제의 양면 slip length 범위: **not found**.

고정 반경 및 상수 F,η,b 구간에서

$$\dot h=-C(h^3+6bh^2),\quad C=\frac{2F}{3\pi\eta R^4}.$$

C의 단위 m⁻²s⁻¹. b≥0, h>0에서 단조 압착한다. 공통 엔진에서는 이 미분식의 적분 또는 양의 h를 보장하는 암시적 해를 사용하고, b=0 해석해로 코드 검증한다(제안). 관측 F(h,U)만으로는 b와 η의 보상을 배제할 수 없으므로 여러 gap에서 동일한 경계 재질의 레오미터 측정 및 독립 슬립 시험을 요구한다.

또 다른 구조적 문제: 충전 paste에서는 액체와 고체가 상대 이동할 수 있다. J. D. Sherwood (2002), *Liquid–solid relative motion during squeeze flow of pastes*, JNNFM 104, 1–32, https://doi.org/10.1016/S0377-0257(02)00011-3 는 느린 접근에서 고액 상대 이동을 모델링했다. 이는 이론 연구로, 은 충전 die adhesive에서의 특정 분리율 실측을 증명하지 않는다. 느릴수록 항상 더 균질해진다는 가정에 반례가 되는 기구이고, 필러 체적률을 별도 상태로 측정할 근거다. 해당 재료의 필러 migration 계수: **not found**.

### 2.4 요변성과 항복응력 — power-law의 무한 시간 유동은 실물이 아닐 수 있다

본 보고서의 비교용 구성식:

$$\tau=\tau_y\,\operatorname{sgn}(\dot\gamma)+K|\dot\gamma|^{n-1}\dot\gamma\quad(|\tau|>\tau_y),\qquad
\dot\gamma=0\quad(|\tau|\le\tau_y).$$

τ, τ_y [Pa], K [Pa·s^n], n 무차원, γdot [s⁻¹]. 이는 이상 Herschel–Bulkley 전단 구성식이며 실제 접착제에 항복응력이 있다는 가정은 독립 실험이 필요하다. squeeze flow에서 항복/벽 슬립과 유변학 구별의 기본 근거 https://doi.org/10.1016/j.jnnfm.2005.08.007 및 https://doi.org/10.1016/S0377-0257(98)00083-4 .

Newtonian 평판 압착의 응력 스케일에서 전단 항복을 넘지 않는 영역이 생길 수 있다. 유한 gap에는 신장 변형도 존재하므로 이 전단 구성식만으로 전체 정지 하중을 정확히 정했다고 선언하지 않는다. 저하중 장시간 유지 후 creep 정지, 하중 해제 회복, 상하행 전단률 스윕에서의 이력 차이를 시험한다. 단순 power-law로 fit된 K,n을 압착 저전단 영역까지 외삽하면 실제 항복/시간 의존성을 잘못 해석할 수 있다. 해당 접착제의 독립 τ_y, 구조 회복 시간, 항복 측정 protocol 및 재현 구간: **not found**.

## 3. (b,c) 보이드 기구 — 포획·방출·재포획·경화는 다른 현상

### 3.1 압착 중 가스는 감소 함수가 아니다: 공개 실험과 모델의 오차

Michael Müller, Steffen Willenbrock, Lukas Stahl, Till Vallée, Holger Fricke (2023; online 2022-01-19), *Towards the efficient modelling of trapped air pockets during squeeze flow*, Experimental and Computational Multiphase Flow 5, 29–52, https://doi.org/10.1007/s42757-021-0125-3 . 공개 전문 https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf , §4.2, PDF p.14–18(0-based index 13–17 및 이후 Fig. 28 index 18), 인쇄 pp.42–47.

실험과 모델 비교에서 특히 반대 증거가 되는 값은 다음과 같다(원문 Fig. 20–28 및 설명).

| 항목 | 보고된 값 |
|---|---|
| 재료 | 고점도 실리콘 오일 Elbesil B 2.000.000; 1 s⁻¹ 미만에서 약 1744 Pa·s, 3 s⁻¹에서 약 1500 Pa·s |
| 위치 제어 | 시작 gap 5 mm, 0.1 mm/s, 종료 0.4 mm |
| 실험의 사건 | 포켓 배출 때 힘 약 2 N 급락, gap 약 0.54 mm |
| 시뮬레이션–실측 오차 | 배출 gap 약 0.02 mm 차이(예측이 더 큰 gap에서 발생), 계산 힘 급락 약 3 N vs 실측 2 N |
| 초기화 및 재현 한계 | 수동 ring 도포; 실제 첫 접촉 영상으로 40×40 격자 초기화. 저자들은 정성 비교 목적임을 명시 |

출처: 동일 논문 §4.2.1–4.2.2, Fig. 20–23, 27–28. 압착 말기에 Newtonian 점도 선택 때문에 하중 과대예측도 예상된다. 저자들이 설명한 유사한 포켓 배출 방향을 독립 정량 검증 성공이라고 확대하지 않는다.

본 보고서의 잔차 환산: gap 사건 오차 ≈ +20 µm, 위치 제어 속도 100 µm/s로 환산한 예측 사건 시간의 차이 ≈ −0.2 s(동일한 접근 궤적이라는 조건). 힘 급락 크기 오차 ≈ +1 N, 실측 급락 크기 2 N을 분모로 한 상대 오차 ≈ +50%. 근사값의 계산이므로 오차 막대나 신뢰구간을 뜻하지 않는다. 특히 우리 제품의 BLT 오차 허용치보다 작다고 주장할 근거는 없다.

이 연구의 재현성 주의점은 중요하다. 포켓 형태와 사건 시점을 평가하는데 초기 영상의 형상을 이미 사용했다. 초기 분포의 불확실성과 물리모델 자체 오차를 분리하기 어렵다. 독립 lot/자동 도포로 같은 영상 및 힘 이력을 반복한 데이터와 장비 교정 불확도: **not found**.

### 3.2 '패턴을 잘 디자인하면 공기가 없다'는 가정의 실패

Marvin Kaufmann, Florian Flaig, Michael Müller, Holger Fricke, Till Vallée (2023), *How adhesives flow during joining*, International Journal of Adhesion and Adhesives 122, 103315, https://doi.org/10.1016/j.ijadhadh.2022.103315 . 공개 출판사 초록/절 발췌 https://www.sciencedirect.com/science/article/abs/pii/S0143749622002317 . 4개의 적용 패턴을 PIV로 시험했다. 기포가 변형되어 평평한 cavity를 만들 수 있고, 여러 유동 전선이 병합되어도 결함이 없는 경우가 보고되었다. 즉 다점 도포를 항상 나쁘다고 판정하는 것도 틀리다.

또 *A practical strategy to identify appropriate application patterns for adhesively bonded joints* (2023), Proceedings in Applied Mathematics and Mechanics, https://doi.org/10.1002/pamm.202300080 의 검색 가능한 Fig. 3 설명에서는 목표 정사각형에 가깝게 퍼진 star 패턴에서도 기포가 나타났다. 출판사 원문 직접 접속 403, 저자 전체/원시 데이터/불확도: **not found** (보조 근거로만 사용).

포켓 내부가 외기와 연결되었다는 사실이 전체 가스 체적을 0으로 만든다는 뜻은 아니다. 외기와 연결된 비접합 빈 공간도 남을 수 있고, 접착제가 경로를 다시 막을 수 있다. Müller et al. (2023) §4 및 결론: https://doi.org/10.1007/s42757-021-0125-3 .

### 3.3 가장 작은 반증 가능한 상태 모델 (제안)

PFGM의 핵심을 재사용하되 처음부터 검증됐다고 선언하지 않는다. 실수 상태의 최소 집합은 cell별 액체 분율 α_l(x,y), gap h(x,y), 포켓 ID 및 외기 연결성, 포켓 기체 몰수 n_g, 포켓 온도 T, 독립 경화 상태 ξ와 가스 발생 상태이다. 0≤α_l≤1, cell 면적 A_i [m²]이다. 액체와 기체가 깊이 방향에서 동일 평면상에서 경쟁한다고 이상화하는 2D thin gap 상태이므로 구형 미세기포나 중첩 계면 박리를 완전히 표현하지 못한다.

$$V_l=\sum_i \alpha_{l,i} A_i h_i,\quad
V_{g,j}=\sum_{i\in j}(1-\alpha_{l,i}) A_i h_i,\quad
p_j V_{g,j}=n_{g,j}R_g T_j.$$

V [m³], p_j 절대압력 [Pa], n_g [mol], R_g [J/(mol·K)], T [K]. 외기 연결 시 p_j≈p_a는 빠른 압력 평형을 가정한 근사이지 V_g=0이 아니다. 압축·병합·분리에서는 몰수와 체적 보존을 검사한다. 두 포켓의 p가 다르면 합체 전후 압력 평형 처리가 필요하다.

액체상 thin-gap Newtonian 유량 벡터:

$$\mathbf{q}_l=-\frac{h^3}{12\eta}\nabla_\parallel p_l,\qquad
\partial_t(h\alpha_l)+\nabla_\parallel\cdot\mathbf{q}_l=0$$

q_l [m²/s]는 **액체가 차 있는 영역**에서의 깊이 적분 유량이다. 부분 충전 cell에 이 식을 그대로 적용하면 공기 cell을 통과하는 비물리적 액체 유출이 생길 수 있다. 실제 수치 구현에는 전선의 flux/위상 연결에 따른 면적 분율과 질량 보존 제한이 필요하다. 이는 PFGM 전문의 수치 구현 전체가 아닌 설계의 핵심 수지다. 근거 https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf 및 https://doi.org/10.1080/00218464.2021.1971081 (Kaufmann et al., Journal of Adhesion, 온라인 2021).

계면 곡률을 무시할 수 없다면 Young–Laplace 관계를 검사한다.

$$p_g-p_l=\sigma\kappa,\qquad \kappa=\frac1{r_1}+\frac1{r_2}.$$

σ [N/m], 곡률 κ [m⁻¹]는 기체에서 액체를 향한 법선 정의에 맞추어 부호를 정하며, 볼록 구형 기포에서 κ=2/r>0. 얇은 판 사이에서는 두 주곡률이 다르므로 2/r을 모든 결함에 대입하지 않는다. 기체가 젖음 전선을 밀고 외부에 도달하는 저항에는 모세관 압력, 점성 저항 및 실제 경로 형상이 포함된다. 기체·액체 압력을 동일시하는 단순 PFGM를 소형 기포에 그대로 이식할 수 있는 임계 반경: **not found**. 근거: Dytiuk et al. (2019) https://imapsource.org/article/56027-control-of-void-formation-in-adhesively-bonded-joints/attachment/120690.pdf ; Müller et al. (2023) https://doi.org/10.1007/s42757-021-0125-3 .

단조 감소 경험식의 반증: dV_g/dt=-kV_g, k≥0를 무조건 사용하면 가스 팽창, 새 가스 발생, 재포획, 포켓 분할과 언로딩 공기 침입을 표현할 수 없다. 반대로 항상 증가한다고 가정해도 실제 포켓의 배출 및 용해가 반례다. 가스 몰수의 제안 수지:

$$\dot n_g=\dot n_{\rm gen}-\dot n_{\rm vent}-\dot n_{\rm diss}.$$

각 항 mol/s. dissolution은 기체에서 액상으로의 이동을 양수로 정의하고 실제로는 부호가 반전될 수 있다. 해당 adhesive의 independently measured 생성·배출·용해 계수 및 검증된 전이 임계값: **not found**. 임의의 k를 제품 전체에 부여하지 않는다.

### 3.4 경화가 보이드를 줄이는 경우도 있다 — 필름의 반대 사례

Nina S. Dytiuk, Thomas F. Marinis, Joseph W. Soucy (2019), *Control of Void Formation in Adhesively Bonded Joints*, IMAPS 52nd International Symposium on Microelectronics, https://imapsource.org/article/56027-control-of-void-formation-in-adhesively-bonded-joints/attachment/120690.pdf . 대상은 투명하고 필러가 없는 solvent-cast B-staged die bond epoxy film(20, 40 µm)으로 액상 paste와 다르다. Fig. 18의 120°C, 0–100 min 영상과 Fig. 19의 110°C, 20 µm film 기포 직경 추적은 경화 도중 일부 기포가 축소될 수 있고 다른 기포는 초기 성장할 수 있음을 보이는 비교 자료다. Fig. 19의 시간축 s, 직경축 µm, §VI에 결과가 있다. 그림을 정밀 디지타이즈한 수치와 원시 궤적·장비 불확도: **not found**.

기구적 시사점: 기체와 용존 성분의 질량이동을 무시할 수 있는지 확인해야 한다. 구형 고립 기포와 한 가지 성분을 가정하는 시험용 경계 수지의 예(본 보고서 제안):

$$c_s=H p_g,\quad J=k_L(c_\infty-c_s),\quad \dot n_g=A_g J+\dot n_{\rm gen}-\dot n_{\rm vent}.$$

c_s,c_inf [mol/m³]는 계면 및 먼 곳 액체의 용존농도, H [mol/(m³·Pa)]는 이 식의 Henry 상수 convention, k_L [m/s]는 물질전달계수, J [mol/(m²·s)], A_g [m²]는 계면적. H,p_g는 동일 기체 성분의 부분압을 사용해야 하며, 식은 경화 중 변화하는 점도 및 확산계수와 별도 결합해야 한다. 구형·단일성분·준정상 가정 밖에서는 이 모델이 정확하다는 근거가 없다. Dytiuk 연구의 이동 경계/확산 모형을 참조했지만 이 k_L의 실제 수치를 그 연구에서 가져온 것이 아니다.

실제 다이 접합의 대기시간 효과는 Varunee Paktramook, Kessararat Ugsornrat, Chalermsak Sumithpibul, P. Boonyaporn (2018), ECTI-CON, pp.278–281, https://doi.org/10.1109/ECTICON.2018.8619956 ; 선행 2017 Siam Physics Congress poster abstract https://indico.global/event/8304/contributions/76318/contribution.pdf 에서 0–8 h, 1 h 간격의 대기 조건을 조사한 바 있다. 방향/크기의 전체 원시 표, 동일 재료 물성 및 경화 기체 발생 곡선은 **not found**. 초록만으로 가스 발생 계수나 유효 보관 수명을 산출하지 않는다.

추가 경계 반례: Kevin Becker & Harry Kuder (2003), 특허 출원 공개 US20030129438A1, https://patents.google.com/patent/US20030129438A1/en , [0043]–[0044]에는 다른 B-stage 배합의 보이드 차이가 육안/현미경 검사로 보고됐다. 6×11 mm glass die, 120°C에서 1 s 및 500 gf(약 4.90 N), 175°C 1 h 경화에서 대조 배합 약 5% 면적, 개선 배합 약 1% 미만이라는 출원인의 평가다. 이는 동일 압착 조건도 배합에 따라 결과가 달라질 수 있다는 약한 근거이며, 특허의 주장·추정 면적을 독립 재현 데이터로 사용하지 않는다. 액상 paste 전이, raw image, 계측 불확도: **not found**.

## 4. (c) 계수와 운전창 — 수치가 있다고 대상 재료 계수인 것은 아니다

### 4.1 독립 레오미터와 범위 밖 거동

Almeida et al. (2026) §2.3.1, Table 1, Fig. 2의 Bird–Carreau–Yasuda(BCY) 구성식:

$$\eta(\dot\gamma)=\eta_\infty+(\eta_0-\eta_\infty)[1+(\lambda|\dot\gamma|)^a]^{(n-1)/a}.$$

η_0,η_inf [Pa·s], λ [s], a,n 무차원, γdot [s⁻¹]. 장점은 power-law의 저전단 무한 점도 문제를 완화하는 plateau이지만 이 식도 시간 이력·항복·경화는 자동으로 설명하지 않는다. 측정한 전단률 범위와 장비/온도에 한해 fit을 사용한다.

| 출처 및 재료 | 계수/관측 범위 | 측정 조건과 한계 |
|---|---|---|
| Almeida et al. (2026), 구조용 2액 epoxy | η_0=1827.1 Pa·s, η_inf=86.5 Pa·s, λ=37.57 s, n=0.3, a=2.4 | 20°C, 50 mm 평행판 회전 레오미터, 0.01–100 s⁻¹ 로그 스윕. Fig. 2/Table 1. 미측정 전단률에서의 plateau는 fit 결과. https://doi.org/10.1007/s44245-026-00210-1 |
| Müller et al. (2023), 실리콘 오일 | η≈1744 Pa·s(γdot<1 s⁻¹), 약 1500 Pa·s(3 s⁻¹), 압착 마지막 국소 최대 전단률 약 10 s⁻¹ | 회전 및 모세관 레오미터, Fig. 20; 경화 없는 대체유체. https://doi.org/10.1007/s42757-021-0125-3 |
| Cantos et al., 실제 생산 도포 | 점도 관리 범위 20.4–27 Pa·s(원문 cP에서 변환) | 전단률·측정 온도·벽 슬립 보정까지 명시된 독립 구성식 계수는 not found; nozzle/도포기의 공정 입력 관리창만 의미. https://seipi.org.ph/wp-content/uploads/2026/01/34TH-ANTS_A-SIX-SIGMA-APPROACH-TO-ADDRESS-HIGH-PPM-AT-DIE-ATTACH-DUE-TO-EPOXY-RELATED-REJECTS.pdf |
| 대상 TAKT 재료 | τ_y, b, η(T,γdot,age), 경화도별 점도, 표면장력/동적 접촉각, 가스 확산/생성 계수 | not found (품명/lot/측정 자체 미지정) |

이 표의 수치들을 하나의 재료의 상한/하한으로 합치지 말 것. 서로 다른 유체, 온도 및 전단률이다. 신뢰구간과 계수 공분산이 명시되지 않은 경우 균일 확률분포로 임의 부여하지 않는다. BCY 또는 power-law의 계수 fitting에는 데이터의 원래 단위·전단률·온도와 잔차 구조를 보존한다.

효과 점도를 이용한 근사 압착력은 Almeida et al. §2.4처럼 γdot_eff≈√3 UR/h²를 적용할 수 있으나, 그 연구에서도 실측 대비 힘 곡선 편차가 나타났다. 이는 정확한 전단장 적분의 대체가 아니라 계산비용을 낮춘 근사식이다. 검증 기준으로는 구성식에서 τ=η(γdot)γdot를 풀고 gap 내 속도를 적분하여 압력과 힘을 산출하는 독립 수치 적분을 둔다. 출처 https://doi.org/10.1007/s44245-026-00210-1 .

### 4.2 운전 창을 '경고 벡터'로 저장 (제안)

무차원 진단값 및 비교 스케일은 다음과 같다. 숫자 하나로 합격을 판정하지 않는다. L은 실제 젖음 길이 [m], h [m], U [m/s], U_parallel≈UL/(2h) [m/s]는 squeeze의 대표 평면 속도, ρ [kg/m³], η [Pa·s], σ [N/m], t_flow [s]는 압착 시간, λ_r [s]는 독립 측정한 재료 구조/완화 시간, d_p [m]는 필러 크기, r_q [m]는 거칠기, p_l, p_a [Pa]는 액체·외기 압력.

| 진단 | 식 / 경고 이유 | 수치 임계값 |
|---|---|---|
| 얇은 gap 근사 | ε=h/L; 크면 3D 유동/신장 성분 검토 | 실제 die adhesive의 범용 임계값 not found |
| 관성/점성 | Re_h=ρ U_parallel h/η; squeeze 윤활 근사에서 ε Re_h가 작아야 함. 가속 구간의 비정상성은 추가 검사 | not found |
| 점성/표면장력 | Ca=η U_parallel/σ; 국소 모세관 영향 및 압력 점프 | 공통 임계 Ca not found |
| 시간 의존성 | De=λ_r/t_flow; 큰 경우 경화·요변성·탄성 이력 검토 | 재료별 λ_r not found |
| 미끄럼/거칠기 | b/h, r_q/h; h 감소 시 커짐 | 대상 재료 b, 실제 거칠기 분포 not found |
| 입자 구속 | d_p/h; 큰 입자/응집체가 gap을 지배할 가능성 | 대상 재료의 입도 및 임계비 not found |
| 가스 효과 | |p_g−p_a| A_g/F_meas (F_meas>0일 때만), 가스 하중 비율 | 실제 가스 압력·면적 입력 및 임계값 not found |
| 모델 전단률 적용범위 | local γdot와 레오미터 스윕 범위를 비교. no-slip Newtonian 벽 최대는 3UR/h² [s⁻¹] | 해당 측정 범위 밖이면 외삽 표시 |

이 표는 차원분석과 앞 절의 물리식에 따른 진단 제안이다. 관련 가정/물리 근거: https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://doi.org/10.1016/S0377-0257(98)00083-4 ; https://doi.org/10.1016/S0377-0257(02)00011-3 ; https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1007/s42757-021-0125-3 . Ca나 Re의 숫자 경계값을 문헌 근거 없이 제품의 합격창으로 확정하지 않는다. 유효 점도는 대표값을 쓸 때만 정의하며, 시간/공간적으로 변한다면 분포를 저장한다.

특히 시간 간격: 제조 DES의 이벤트 시간과 압착 솔버의 substep을 분리한다. 접촉 전선의 폐쇄, 포켓 개방, 힘 제어 전환, 헤드 이탈, 경화 시작은 중간 사건으로 기록하고 substep의 Δt [s]를 줄여 사건 시간·면적·힘이 수렴하는지 평가한다. 음수 체적이나 clamp로 지워진 질량이 없어야 한다. save/restore에는 모든 포켓 ID/연결성/몰수 및 제어기 상태가 필요하다. 수치 오차가 실제 검사 오차보다 충분히 작다고 확인할 때만 스텝을 늘리는 것이 제안이다.

## 5. (d) 관측 방법 자체의 반례 — 단면, SAM, X-ray의 '정답'은 서로 다르다

### 5.1 실제 다이 접합의 공개 단면+음향 영상

O. N. Bolebruh, V. A. Arslanov, T. A. Ekimova, M. A. Belyaev (2020), *The identification of internal defects in integrated circuits with the use of acoustic microscopy*, IOP Conference Series: Materials Science and Engineering 919(2), 022003, https://doi.org/10.1088/1757-899X/919/2/022003 . 저자가 공개한 논문 본문/그림 설명: https://www.researchgate.net/publication/345454744_The_identification_of_internal_defects_in_integrated_circuits_with_the_use_of_acoustic_microscopy .

| 원자료 위치 | 관측 반례 | 이 자료로 할 수 없는 것 |
|---|---|---|
| §3, Fig. 1(a–c), p.3 | C-scan·Q-BAM 결함을 단면으로 확인. 단면의 die damage가 절단 과정에서 생겼을 가능성도 제기 | 단면을 오류 없는 truth라고 가정 |
| Fig. 1(d–f), p.3 | C-scan에서 희미한 중앙 결함, Q-BAM과 단면으로 확인 | 밝은 결함만 세는 단일 threshold의 완전 검출 가정 |
| Fig. 2(a–c), p.4 | 다이 아래 몰드재를 단면에서 확인 | 몰딩 이후 결함 영상에서 빈 공간/미도포를 전부 air void로 분류 |
| Fig. 3(a–b), p.4 | 불균일 adhesive thickness의 C-scan/단면 | 실제 3D gap 전체를 한 절단선으로 확정 |

위 자료는 생산 중 우발적 결함을 수집한 사례이며, 발생률을 추정할 무작위 모집단 샘플이 아니다. raw A-scan RF 배열, 정량 void 면적률 표, 동일 시편의 입력 history 및 검사 불확도: **not found**. 그러나 개별 사례의 모드간 불일치는 직접적인 관측 반증이다.

### 5.2 공식 검사 지침이 경고하는 다층 검사의 한계

미 해군 NAVSEA/NSWC Crane의 *Introduction to Sonoscan* (공식 페이지, 발행연도 not found), https://www.navsea.navy.mil/Home/Warfare-Centers/NSWC-Crane/Resources/SD-18/Reports-Papers/Test-Methods/Introduction-to-Sonoscan/ . A-scan의 깊이 방향 echo를 이용해 gate를 정하고 C-SAM을 구성한다. 공동이나 분리층은 그 아래 인터페이스 관측을 막을 수 있고, 다층의 다중 echo는 깊이 결정을 어렵게 한다. 따라서 실제 장비 gate, gain, 주파수, 검사면(위/아래), coupling, 초점 및 시간창을 메타데이터로 남긴다. 검사기의 불확도를 각 조건에 연결한 공개 다이 접착제 표준시편 데이터: **not found**.

정상 입사하는 평면 압력파의 이상 경계식:

$$Z_i=\rho_i c_i,\qquad r_p=\frac{Z_2-Z_1}{Z_2+Z_1},\qquad R_I=|r_p|^2.$$

Z [kg/(m²·s)]는 음향 임피던스, ρ [kg/m³], c [m/s], r_p는 압력파 반사 계수, R_I는 이상 반사 강도 비. 이 식은 무손실 평면 정상 입사 경계의 유도이며 실제 SAM 영상의 색 값과 동일하지 않다. gate와 경로의 영향 때문에 void shape/면적을 이 식만으로 역산할 수 없다. 실제 접합층의 음향 임피던스 대비 및 검사 설정에 관한 근거: https://doi.org/10.1088/1757-899X/919/2/022003 ; 위 NAVSEA 공식 설명.

### 5.3 X-ray의 보이드 면적과 접착력 상실은 같지 않다

Philipp Dreher, R. Schmidt, A. Vetter, J. Hepp, A. Karl, C. Brabec (2018), *Non-destructive imaging of defects in Ag-sinter die attach layers – A comparative study including X-ray, Scanning Acoustic Microscopy and Thermography*, Microelectronics Reliability 88–90, 365–370, https://doi.org/10.1016/j.microrel.2018.07.121 ; 대학 서지/초록 https://cris.fau.de/publications/205638422/ . 재료는 Ag-sinter이며 고분자 접착제가 아니다. 출판사 초록과 Fig. 6/표 1의 검색 가능한 설명(전문 직접 403): https://www.sciencedirect.com/science/article/pii/S0026271418306930 . 순수 계면 접착 문제는 X-ray에서 검출되지 않을 수 있다는 비교와, 약 604 µm/588 µm 직경 부피 결함의 여러 검사 방식 비교가 있다. 이 수치를 우리 epoxy SAM/X-ray의 최소 검출 직경으로 사용하지 않는다. 장비 uncertainty 및 전체 Table 1 원본: **not found**.

X-ray 이상화의 투과식:

$$I=I_0\exp(-\int_{\rm ray}\mu_x(s)ds).$$

I,I_0는 동일 노출의 측정 강도 [상대 강도 또는 광자 계수], μ_x [m⁻¹]는 해당 에너지의 선감쇠계수, s [m]. 다층 적분이므로 얇은 계면 박리와 두꺼운 기공의 대비가 같지 않을 수 있다. 위 Ag-sinter 비교는 이를 검사 기구 차원에서 보여주는 인접 분야 근거다. 동일 투영 면적에서 기공 높이가 다르면 감쇠 차이도 다를 수 있으므로 void volume fraction을 2D 면적률로 자동 변환하지 않는다. 유한 해상도 CT의 threshold 문제 참고: https://doi.org/10.1080/10589759.2022.2086547 (2022 온라인, CFRP 합성 CT 연구, 다이 접합 전이 불가).

### 5.4 면적률이 있는데도 물리 모델 검증이 불가능한 사례

Raymart P. Ibarreta, Gina S. Panganiban, June F. Mendoza, *Reducing Electrical Test Outliers through Silver Sintering Die Attach Method Optimization*, 32nd ASEMEP National Technical Symposium (정확한 개최연도 원문에서 not found; 공개 PDF 경로 2025-06), https://seipi.org.ph/wp-content/uploads/2025/06/REDUCING-ELECTRICAL-TEST-OUTLIERS-THROUGH-SILVER-SINTERING-DIE-ATTACH-METHOD-OPTIMIZATION.pdf . 대상 Ag 소결 공정임을 다시 명시한다. Fig. 2–5, p.1–2에는 이미 전기 특성이 높은 표본을 선별하여 X-ray와 BLT를 비교한 사례가 있다.

| 보고된 시편 | 전기 측정 | void 면적률 | BLT |
|---|---:|---:|---:|
| #1 | 174 mV | 34.9% | 1.79 mil (45.466 µm) |
| #11 | 113 mV | 1.9% | 2.5 mil (63.5 µm) |

단위 환산 1 mil=25.4 µm, 원본 수치는 위 자료 §1.3 및 Fig. 4–5. 이 비교는 얇은 BLT만 달성하면 품질이 높다는 목표함수의 위험을 보여준다. 다만 선택된 outlier 표본이므로 두께가 보이드를 원인적으로 늘리거나 줄인다는 회귀 계수를 얻을 수 없다. 원문의 결함 정의(단일 및 누적 면적), 재료가 다른 점, paired force/dispense history, 검사 불확도·ROI 원본: 후자의 세부자료는 **not found**. 고분자 paste의 정량 검증 근거로 승격하지 않는다.

### 5.5 기존 원문 출처에서 재확인한 직접 비교 — 압력이 결함의 충분조건은 아님

Abdelwahab et al. (2026), Journal of Materials Research and Technology 43, 2810–2824, https://doi.org/10.1016/j.jmrt.2026.06.226 , Fig. 17–19, 31. 압력이 없는 4×4 mm 다이에서 큰 중앙 결함이 관찰됐지만, 약 20×20 mm의 더 큰 인쇄 패턴에서 중앙의 큰 결함이 사라진 제어 사례가 보고됐다. 단면에는 박리와 접착층 자체 불연속이 함께 관찰되어 원인이 단일하지 않다. 이미 종합 보고서에 등장하는 출처이나 이 반대 사례의 기하학 개입 때문에 필요한 최소 중복이다. 직접 전문 접속에 제한이 있어 공개 검색 발췌로 확인한 범위만 기술했다. 동일 시편의 정확한 void mask 원시 데이터 및 불확도는 **not found**.

### 5.6 측정량과 불확도 — 분해능은 불확도와 같지 않다

다음은 검사 모델 구현을 위한 본 보고서의 정의다. NDT의 결함별 반응이 다르다는 경험적 근거는 https://doi.org/10.1088/1757-899X/919/2/022003 ; https://doi.org/10.1016/j.microrel.2018.07.121 ; 검사 기준의 의도 접합면 정의 https://escies.org/escc-specs/published/25200.pdf . NIST TN1297 §5의 표준불확도 전파 원칙 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

$$\hat\phi_{\rm mode}=100\frac{\sum_{i\in ROI} a_i M_i^{(\rm mode)}}{\sum_{i\in ROI} a_i},$$

a_i [mm²]는 픽셀 투영면적, M_i는 검사 모드 및 사전 고정 threshold가 정한 이진 결함 여부. 분모는 의도 접합 영역 A_int, 단위 [%]이다. 면적률 residual은 pp로 보고한다. 서로 다른 층을 투영할 때 중복을 합집합으로 처리하더라도 어느 층인지 별도 기록해야 한다. 모드가 검사하지 못한 영역이 있다면 unobservable 면적을 별도 표시하며, 그 영역을 0으로 채우지 않는다.

공간 해상도를 단순 길이 ε_b [mm]의 경계 위치 불확도로 표현할 경우, 1차 기하학적 민감도

$$|\Delta A|\approx P_{\rm void}\epsilon_b,\quad
|\Delta\phi|\approx100P_{\rm void}\epsilon_b/A_{\rm int}.$$

P_void [mm]는 결함 경계 길이. 이는 매끄러운 경계의 작은 변위에 대한 근사이며 검출 누락, 병합, ROI 오류에는 적용되지 않는다. 예제(설계용): A_int=9 mm², P_void=4 mm, ε_b=0.01 mm라고 가정하면 ≈0.444 pp. 실제 SAM 정확도나 표준 허용치가 아님. 작은 다수 void는 같은 총면적에서도 둘레가 다르므로 threshold 변화에 대한 불확도가 달라질 수 있다.

면적과 BLT 측정의 사전 불확도 예산:
- BLT: 단면 표준의 scale 오차, 절단 방향/기울기, 시편 변형, 연마 artefact, 샘플링 위치, 반복 및 계측자 차이, wet/cured 시점 차이. 다점 측정은 동일 다이에 종속됨.
- SAM: 기준 A-scan, gate shift, gain, focus, scan step, point-spread, 검사면, 반복 장착 및 threshold/판독자 변화.
- X-ray: magnification/pixel pitch 교정, 투영 각, 노출, 재료 대비, segmentation, 중첩, ROI 등록.
- 오차량의 검교정: 공정 재료·두께와 일치하는 참조 시편에서 알려진 결함 크기를 단계별로 부여하고, 일부를 단면/CT로 교차 확인한다. 인공 결함과 실제 박리/기포를 별도 분류한다. 결함 감지 한계 이하의 결과는 0이 아니라 censored/unobservable로 둔다.

제안하는 불확도 합성: y=f(x_1,…,x_m), 표준 불확도 u_c²=Σ_iΣ_j (∂f/∂x_i)(∂f/∂x_j)Cov(x_i,x_j). 동일 스케일 기준의 면적·분모 오차는 상관될 수 있으므로 무조건 독립 합성하지 않는다. 모든 공분산을 모르는데 추정 불확도를 0으로 놓아서는 안 된다. 근거 NIST TN1297 §5 위 URL.

시편별로 같은 다이의 도포량, 점도 전단 곡선, F(t), h(t), wet/cured BLT, calibrated SAM 및 X-ray area, 실제 단면, ROI, 검출한계, 표준불확도를 모두 연결한 공개 다운로드 raw table/원시 파일: **not found**. Fig. 단면 또는 영상 예시가 있는 것과 완전한 수치 독립 검증 자료가 있는 것을 구분한다.

## 6. (e) 독립 검증 — 성공 사례보다 먼저 실패 가능성을 고정

### 6.1 공개 재현 후보를 진정한 holdout으로 오인하지 않는다

| 후보 | 원자료의 위치 | 이용 목적 | 부족한 자료 |
|---|---|---|---|
| Almeida (2026) | Fig. 2, Table 1, Fig. 7, 9, 12–16; https://doi.org/10.1007/s44245-026-00210-1 | 위치 제어 힘 모델, rate effect 및 null effect 비교 | 원시 F,h 시계열/개별 시편 분산, 독립 h 오프셋 |
| Müller (2023) | Fig. 20–23, 27–28; https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf | 포획·방출 사건/힘 급락을 재현하는 retrospective benchmark | 반복 가능한 초기 분포, raw force, 독립 계측 불확도 |
| Bolebruh (2020) | Fig. 1–3; https://doi.org/10.1088/1757-899X/919/2/022003 | 관측 분류와 검사 모드별 반례 | 시편별 수치 area table, 실제 공정 입력 |
| Cantos et al. | Fig. 12,14–16/Table 2; https://seipi.org.ph/wp-content/uploads/2026/01/34TH-ANTS_A-SIX-SIGMA-APPROACH-TO-ADDRESS-HIGH-PPM-AT-DIE-ATTACH-DUE-TO-EPOXY-RELATED-REJECTS.pdf | 입력 변동 및 레버의 무효 사례 재현 | 실제 압착/void paired 이력 |
| Dytiuk (2019) | Fig. 18–20; https://imapsource.org/article/56027-control-of-void-formation-in-adhesively-bonded-joints/attachment/120690.pdf | 경화 중 기포 크기 변화의 부호 및 시간 의존성 | 액상 paste 전이와 독립 원시 기포 추적 |

이미 이 수치를 보고 모델을 선택했으므로 위 자료에 맞추는 것은 개발·회귀 시험이지 신규 blind validation이 아니다. 공개 데이터만으로 요구 항목을 모두 갖춘 held-out case: **not found**. 다음 검증 계획은 신규 실험 설계안이고 아직 실행하지 않았다.

### 6.2 H-C1: no-slip 모델을 일부러 실패시킬 수 있는 힘 제어 holdout

목표: 물성이 독립 측정된 액상 paste에서 단일 평균 BLT 식이 충분한지와 얇은 gap에서 slip/순응도 등의 모형 오차가 발생하는지 시험한다. 모든 수치가 연구자의 **설계값**이며 제품 규격/공개 실측이 아니다.

| 항목 | 동결 계획 |
|---|---|
| 시편 | 지름 2 mm 원형 rigid coupon, 젖음 반경 R=1 mm, 평행 초기 gap h_0=50 µm, 초기 기포가 검출한계 이하이며 처음부터 전면 충전된 시편. 실제 Si와 기판으로 별도 전이군 |
| 도포량 | 초기 전면 재료 체적 πR²h_0≈0.1571 µL; 질량 및 초기 높이맵으로 확인, 초과 필렛·유출은 별도 측정 |
| 재료 | 예제 계산의 η=20 Pa·s는 가상 상수. 실제 실험에는 먼저 독립 레오미터와 미끄럼 시험, 벽 재질·온도(설계 25°C)에서 확인된 η 또는 별도 구성식 동결 |
| 하중 history | 이상적 목표 F=0.020 N, 0≤t<0.2 s; F=0.050 N, 0.2≤t≤1.0 s. 실측 파형만 입력으로 사용하고 램프 시간 보존. 압축 외 다른 하중은 교정 |
| 출력 | h(t), h(0.2 s), h(1.0 s), 최소 및 최대 국소 gap [µm], 유출 체적 [µL]. force-controlled 조건에서 힘 자체를 예측했다고 채점하지 않음 |
| 비교군 | 같은 점도 lot에서 벽면 처리 및 target gap 변경. 별도 위치 제어군은 F(t) [N]을 blind 예측. 실제 벽 슬립 여부는 별도 측정으로 판단 |
| 블라인드 | material fit/장비 교정/시험 시편을 구분. 개발 조건과 다른 gap 및 입력 이력, 전체 lot 혹은 시편 단위 분리. 출력 봉인 담당자는 실측 입력 history만 먼저 전달 |

위 설정의 no-slip 해석 예측:

$$h(1)=\left[h_0^{-2}+\frac4{3\pi\eta R^4}(0.020\times0.2+0.050\times0.8)\right]^{-1/2}\simeq27.38\,\mu\mathrm m.$$

F는 N, 시간 s, η Pa·s, R 및 h는 m. 예측을 실험 결과로 오인하지 말 것. no-slip 모델과 b>0 모델이 동일한 η를 이용한 힘 제어에서 서로 다른 h(t)를 내는 것을 확인한다. 입력 궤적이 실제 장비에서 실현 가능한지는 not found; 로드셀의 측정 하한과 gap 교정이 설계값을 충족하지 않으면 실행 전에 레시피 자체를 새로 등록한다. 수식 근거 https://doi.org/10.1016/S0377-0257(98)00083-4 ; https://doi.org/10.1007/s44245-026-00210-1 .

### 6.3 H-C2: 가스 방출과 재포획, 언로딩을 포함한 독립 검증

목표: 같은 도포량·gap 이력에서 패턴에 따라 포켓이 다르게 형성되는지, 압착 중 보이드가 감소하더라도 해제 후 재증가하는지 검증한다. 설계값은 예시이며 사전 파일로 확정할 계획이다.

- 3×3 mm coupon, 목표 gap 50 µm, 초기 100 µm에서 1 s 선형 접근, 1–2 s 유지, 2–2.1 s에 5 µm 부분 해제(실측 z/h를 입력). 온도 일정. 초기 도포 목표 0.405 µL(목표 gap 전체 체적 0.45 µL의 90%); 실제 도포량과 초기 높이맵 측정. 이 설정에서는 목표 gap에서 전체 접합면이 모두 액체로 채워질 수 없다는 체적 제약을 의도적으로 도입한다.
- 같은 lot의 중앙점, 약한 개구 경로가 있는 고리, 폐쇄 고리의 세 군. 가급적 자동 도포. 동일 질량이라도 처음부터 액체의 공간 분포와 공기 연결성은 다름. 투명 surrogate에서 고속 top-view와 실제 힘의 동기 기록, 다음에 Si/금속 coupon에서 별도 경화 조건 및 검사. 두 재료의 젖음/슬립이 동등하지 않으면 정량 전이 검증으로 합치지 않는다.
- 독립 출력: F(t) [N], 포켓 최초 폐쇄/방출/재폐쇄 시각 [s], 각각의 gap [µm], 힘 급락 크기 [N], 젖음 mask의 intersection-over-union, trapped/edge-connected 각각의 면적률 [%], 경화 전후 별도의 SAM/X-ray 관측 마스크 및 단면.
- 시편별 출력이 실제로 '관측 가능한'지 구분한다. 예측된 사건이 관측되지 않았거나 관측 사건을 모델이 놓치면 수치 잔차를 0으로 놓지 않는다. 이벤트 검출 실패를 별도 false positive/false negative로 기록.
- 시험 순서 무작위화, 개발용 초기 영상은 입력으로만 사용, 결과 보지 않고 geometry/threshold/모델/수치 스텝 동결. 표본 수는 별도의 pilot 분산과 검정력에 근거해 결정. 실제 재료와 원시 이력은 not found(실험 미실시).

본 설계가 반증하려는 기구적 근거는 Müller et al. (2023), https://doi.org/10.1007/s42757-021-0125-3 및 Kaufmann et al. (2023), https://doi.org/10.1016/j.ijadhadh.2022.103315 ; 해제 후 형태 변화 근거 Almeida et al. (2026), Fig. 16, https://doi.org/10.1007/s44245-026-00210-1 . H-C2의 90% 체적 제약은 원통형/전면 평행 gap에서 V_l/(A_int h)=0.9의 기하학적 계산이며 실제 void area가 정확히 10%라는 뜻은 아니다(부분 높이, 유출, 비접합 등이 달라짐).

### 6.4 H-C3: 관측 연산 및 경화 분리

동일 시편의 wet 상태(투명 surrogate 또는 독립 검증된 비접촉법), dwell 종료, 실제 경화 이력 T(t), cured 상태를 짝지어 검사. 경화 중 생성/용해를 따로 예측하는 모델만 post-cure void 변화를 예측할 수 있는지 평가한다. 대상 재료의 독립 DSC·물질전달 계수 및 경화 recipe not found라면 H-C3는 실행 대기이며 post-cure void 수치를 0으로 내놓지 않는다.

C-SAM과 X-ray를 같은 ROI에 등록하고, 검사자에게 모델 예측 mask를 보이지 않는다. 각 검사 모드 별 인공 결함 및 실제 결함의 참조를 구축하고, 일부 무작위 시편을 단면 절단한다(검사기 검증용 표본을 예측 모델 보정에 재사용하지 않음). 결함 미검출, wrong interface, 절단 artefact를 각각 기록한다. 근거 https://doi.org/10.1088/1757-899X/919/2/022003 ; https://doi.org/10.1016/j.microrel.2018.07.121 ; https://imapsource.org/article/56027-control-of-void-formation-in-adhesively-bonded-joints/attachment/120690.pdf .

### 6.5 결과를 보기 전에 허용폭을 어떻게 정하는가

측정량 y_i, 동일량 예측 ŷ_i, e_i=ŷ_i−y_i. BLT 및 사건 gap 오차 [µm], 힘 및 급락 크기 [N], 시간 [s], void fraction residual [pp]. 독립 검증 시편 수 N을 분모로 정의:

$$\mathrm{bias}=\frac1N\sum_i e_i,\quad \mathrm{MAE}=\frac1N\sum_i|e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac1N\sum_i e_i^2}.$$

동일 시편의 수천 프레임을 N개의 독립 시편으로 세지 않는다. 힘 이력 RMSE는 시편별로 사전에 정의한 공통 시간 구간과 샘플 간격(또는 시간 가중 적분)에서 계산한 후 시편 수준으로 집계한다. 사건 누락은 RMSE를 산출할 수 없는 별도 실패로 기록한다.

마스크 평가(본 보고서 정의):

$$\mathrm{IoU}=\frac{|M_{\rm pred}\cap M_{\rm obs}|}{|M_{\rm pred}\cup M_{\rm obs}|}.$$

면적 [mm²]의 비로 무차원. 두 mask가 모두 비어 있을 때의 IoU는 따로 정의(예: not applicable + 별도 true-negative), 매우 작은 void에 대한 큰 상대 오차와 0 분모를 숨기지 않는다. 면적이 같아도 위치가 다르면 IoU가 낮다. 예측 물리 mask와 검사 검출 mask를 비교할 때는 관측 연산을 먼저 적용한다.

허용폭 결정은 다음 순서로 한다(내부 판정 계약 제안, 표준의 특정 숫자가 아님).
1. 실제 제품이 필요한 설계창, 불량 분류의 의사결정 margin, 잘못된 레시피 선택 비용을 담당자와 독립적으로 결정한다. 허용폭 δ_h [µm], δ_F [N], δ_t [s], δ_A [pp] 및 필요한 공간 일치 한계를 결과 보기 전에 할당한다. 본 사례의 확정 제품 규격은 not found. 예를 들어 가상 설계에서 5 µm/1 pp/0.2 s를 허용 예산으로 정할 수 있지만 실제 기준으로 채택하지 않는다.
2. 반복 참조 시편으로 측정 불확도 u_meas, 입력 전파 u_in, 수치 스텝/격자 오차 u_num을 평가한다. 독립일 경우 u_e²=u_meas²+u_in²+u_num², 상관이 있으면 공분산 포함. U=k_cov u_e는 확장 불확도이며 k_cov의 선택 및 적용 확률을 문서화. NIST TN1297 §5, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .
3. 사전 결정한 지표의 오차가 δ 안에 드는지 판단한다. 예시 단일 조건 판정: |e|+U≤δ이면 보수적 통과, |e|−U>δ이면 실패, 그 사이는 판정 보류. 여러 시편의 평균, 최대, quantile, 다중 비교의 판정 방법은 미리 고정한다. NDT 불확도가 δ보다 크면 계측을 개선하거나 사용 목적을 제한한다. 이 부등식은 본 보고서의 보수적 규칙이며 ASME의 고정 허용폭은 아니다. 검증 원칙 참고 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .
4. 실제 비교값이 모형을 벗어나도 제외하지 않는다. 사전 invalid 조건(센서 포화, 장비 이탈, 기록 누락 등)과 물리 적용범위 밖 조건을 나누고 제외한 수와 이유도 공개한다. 예측 모델이 적용범위 밖인 시편은 실제 생산에서의 coverage 지표를 떨어뜨려야 한다.
5. 사전 동결 기록: intended use, 자료 ID, 계수와 공분산, 독립 교정·holdout 구분, 원시 이력 hash, geometry, 코드/모델 hash, 관측 마스크 threshold, tolerance 및 판정 코드. 결과를 본 후 파라미터나 허용폭을 바꾼다면 이 시편은 개발 자료로 재분류한다.

특히 영 결과를 채택할 때는 통계 유의성과 실제 동등성을 분리한다. 효과 차이의 신뢰구간 전체가 사전에 정한 실용적 동등성 범위 안에 들어가는지 확인한다. 그렇지 않으면 결론은 불충분이지 효과 0이 아니다. 근거 https://doi.org/10.1080/00031305.2016.1154108 . 제시한 수치 예제, 시험군 및 tolerance는 제안일 뿐 실제 독립 측정 결과가 아니다.

## 7. 기존 모델에 대한 회의적 채택 판정

| 모델 상태 | 허용하는 결과 | 금지하는 결과 |
|---|---|---|
| analytic baseline | 가정 내 BLT 수식 검증, 민감도, 단위 및 상태 저장 시험 | 수식 해석 일치로 실험적 정확성 인증 |
| calibrated single phase | 독립 유변 물성이 있고 동일 운전창일 때 조건부 BLT 추정 | 접촉력/표면 물성이 미확인된 조건의 확정 BLT |
| partially filled gap | 젖음 분율, 외기 연결성, 포켓 압력과 사건의 조건부 예측 | 검증 없이 절대 보이드 면적/수율 산출 |
| cure & gas model | 독립 확산·경화·가스 데이터 확보된 재료에서만 검증 후보 | 경화 미확인 조건에 void=0 또는 고정 수축률 적용 |
| observation model | 모드별 예측 mask, 미검출/관측불가 flag, uncertainty | X-ray·SAM·단면을 동일한 오류 없는 정답으로 합치기 |
| independent validation | 모델별 accepted/failed/inconclusive 및 적용범위 coverage | 불량률/설비 레버의 인과관계를 억지로 확정 |

근거는 각 행의 모델에 대해 앞 절에서 제시한 출처이며 최종 URL 매핑은 아래 표에 있다. TAKT에서 학술 모델과 공정 adapters를 연결할 때 단위는 SI로 유지하되 출력에 µm, µL, pp를 명시하고, 적용하지 못한 모델의 상태와 이유를 같이 내보낸다. 단계별 검증의 실패를 보상하는 하나의 총점만 두지 않는다. 예컨대 BLT가 정확해도 force trajectory, void mask, 사건 시간은 각각 독립 판정을 받도록 한다. 동일 레시피에서 두께가 감소해도 기포·미접합·필러 분포·제품 손상이 개선된다는 자동 규칙은 금지한다.

## 8. 조사 한계 및 증거의 강도

- 실제 대상 공정의 완전한 raw paired 데이터와 계측 불확도, 독립 측정된 계수 세트: not found. 공개적으로 확인한 그림/표 및 수치의 위치를 명시했지만 원시 픽셀·시계열 파일을 확보한 것은 아니다.
- Müller, Cantos, Paktramook, Dytiuk, Ibarreta PDF는 텍스트 및 그림 설명을 열람했으나 웹 PDF screenshot 요청은 cache miss/internal error로 실패했다. 원 그림을 눈으로 확인·정밀 디지타이징했다고 주장하지 않는다.
- Bolebruh는 저자 공개본 본문/그림 캡션, Almeida는 출판사의 공개 HTML 전문을 확인했다. Laun, Sherwood, Kaufmann (2023), Dreher, Paktramook (2018), Abdelwahab은 원문 전문 접근 제한 또는 공개 초록/절 발췌 수준의 확인이다. 특허 예시는 출원인의 주장으로 낮은 근거 수준을 적용했다.
- 산업 학회 Cantos 및 Ibarreta 자료는 행사 회차와 PDF 공개 경로는 확인했으나 정확한 개최연도는 원문에서 not found. 관련 용어에 논문이 사용한 epoxy/Ag-sinter의 혼용이 있어 본 보고서는 소결과 고분자 경화를 분리했다.
- 관련 분야에서 발견된 실패 또는 무효 결과를 우리 재료의 보편 계수로 전이하지 않았다. 출판된 정식 독립 재현 실패 논문: not found; 자체 실험–시뮬레이션 오차 및 생산 사례는 존재한다.
- 본 보고서는 비판적 관점에 집중하였으며 보편적 재료 데이터베이스, 실제 구현 코드, 신규 실험 및 실제 공정의 최종 합격 판정을 제공하지 않는다. 독립 실험을 실시하지 않았고 acceptance tolerance는 확정하지 않았다. 모델 등급, 경고 벡터와 H-C1~C3 설계는 연구자의 제안이다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 — 권고와 출처 URL 매핑

| ID | 변경 권고 | 반대 증거/출처 URL |
|---|---|---|
| S114-C01 | BLT 수식 통과와 실제 힘–gap 검증 분리; 결과 보고 높이 영점 보정 금지 | https://doi.org/10.1007/s44245-026-00210-1 |
| S114-C02 | 실제 도포량·힘·gap 이력 및 전단/온도 조건을 기록; 단일 점도·공압을 대체 입력으로 사용 금지 | https://doi.org/10.1007/s44245-026-00210-1 ; https://seipi.org.ph/wp-content/uploads/2026/01/34TH-ANTS_A-SIX-SIGMA-APPROACH-TO-ADDRESS-HIGH-PPM-AT-DIE-ATTACH-DUE-TO-EPOXY-RELATED-REJECTS.pdf |
| S114-C03 | 부분 벽 슬립·필러 이동·저하중 정지 시험; 계수 독립 측정 전 외삽 제한 | https://doi.org/10.1016/S0377-0257(98)00083-4 ; https://doi.org/10.1016/S0377-0257(02)00011-3 ; https://doi.org/10.1016/j.jnnfm.2005.08.007 |
| S114-C04 | 포켓의 압축/배출/재폐쇄와 시간 오차를 separate event로 기록, 단조 void 감소식 폐기 | https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1016/j.ijadhadh.2022.103315 |
| S114-C05 | 경화 전후 및 헤드 해제 경계 분리; 기체 질량이동 미보정이면 post-cure void 예측 보류 | https://doi.org/10.1007/s44245-026-00210-1 ; https://imapsource.org/article/56027-control-of-void-formation-in-adhesively-bonded-joints/attachment/120690.pdf ; https://doi.org/10.1109/ECTICON.2018.8619956 |
| S114-C06 | 도포 높이 영 결과를 레버 무효 확정으로 쓰지 않고 동등성 검증; 노즐/분산과 reject율을 별도 | https://seipi.org.ph/wp-content/uploads/2026/01/34TH-ANTS_A-SIX-SIGMA-APPROACH-TO-ADDRESS-HIGH-PPM-AT-DIE-ATTACH-DUE-TO-EPOXY-RELATED-REJECTS.pdf ; https://doi.org/10.1080/00031305.2016.1154108 |
| S114-C07 | SAM/X-ray/단면 관측량의 층·분모·threshold를 분리, 관측불가를 0으로 처리하지 않음 | https://doi.org/10.1088/1757-899X/919/2/022003 ; https://doi.org/10.1016/j.microrel.2018.07.121 ; https://www.navsea.navy.mil/Home/Warfare-Centers/NSWC-Crane/Resources/SD-18/Reports-Papers/Test-Methods/Introduction-to-Sonoscan/ |
| S114-C08 | 평균 BLT만의 최적화 금지; 부족 도포와 내부 기포를 구분하고 원인 추정을 보류 | https://seipi.org.ph/wp-content/uploads/2025/06/REDUCING-ELECTRICAL-TEST-OUTLIERS-THROUGH-SILVER-SINTERING-DIE-ATTACH-METHOD-OPTIMIZATION.pdf ; https://doi.org/10.1016/j.jmrt.2026.06.226 |
| S114-C09 | 공개 실패 데이터를 회귀 시험으로 사용하고 H-C1~C3의 blind 시편·오차 허용폭을 결과 전에 동결 | https://doi.org/10.1007/s42757-021-0125-3 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
