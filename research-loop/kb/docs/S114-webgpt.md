---
id: S114-webgpt
question_id: S114
domain: semiconductor-processes
source: webgpt
title: 다이 접착층의 두께와 빈 공간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIE_ATTACH 행의 공정 모델·실측 연결 한계
---
# S114 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S114 연구보고서 — 접착제 다이 접합(adhesive die attach)의 접합층 두께(BLT) 및 보이드 축약 물리 모델

- 조사일: 2026-11-28
- 연구 대상: 이산 시간 제조 시뮬레이터의 단위 공정 물리 모델, 재료 계수와 독립 검증 자료
- 조사 방법: 일반 웹 검색, 원 논문·대학 학위논문·표준 발행기관·제조사 기술자료 검색 및 열람. Deep Research 미사용.
- 판정 용어: **확립** = 명시된 가정에서 성립하는 물리식 또는 표준 정의; **실측** = 특정 시편·조건에서 관측된 결과; **관행** = 업체/공정별 방법 또는 예시 규격; **제안** = 본 연구에서 도출한 구현·시험 설계이며 문헌에서 검증 완료했다는 뜻이 아님; **미해결/논쟁** = 인과 설명·전이 가능성이 충분히 확인되지 않음. **not found** = 이번 조사에서 해당 정보의 공개 원자료 또는 필요한 세부 조건을 확인하지 못했음. 미발견을 존재하지 않는다는 뜻으로 쓰지 않는다.

## 0. 결론 및 연구 채택 판정

권장하는 모델은 **유한 체적–접촉면 전환형 압착 유동(squeeze flow) + 보이드의 별도 상태 및 관측 모델**이다. 첫 단계에서는 원형 등가 평판 사이의 유동을 1개 두께 상태와 접착제 체적으로 계산한다. 점도가 일정하면 Stefan 식을, 전단박화가 측정되면 독립 레오미터 자료의 power-law 계수를 사용하는 모델을 채택한다. 초기에는 접착제가 퍼지는 자유 경계, 다이 면적을 채운 이후에는 가장자리 유출이라는 다른 체적 경계 조건을 적용한다. 이 모델의 직접적인 다이 접합 실험 근거는 Macurova(2015), Montanuniversitaet Leoben 박사학위논문 2장, 식 (9)–(13), 표 1 및 그림 13–16이다. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf

**BLT와 보이드율을 동일한 식으로 산출하면 안 된다.** BLT는 압착 저항과 체적 보존으로 계산 가능한 반면, 갇힌 공기와 경화 중 발생한 기체, 접합 계면 박리는 서로 다른 상태이다. 보이드와 비접합 영역을 검사하는 MIL-STD-883 Method 2030.2는 이러한 구분의 중요성을 보여준다. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf ; 실제 압력 부착과 무압력 부착의 결함 비교 및 단면 검사는 Abdelwahab et al.(2026), Journal of Materials Research and Technology 43, 2810–2824, 표 6 및 그림 17–18, 31에 있다. https://doi.org/10.1016/j.jmrt.2026.06.226

| 항목 | 판정 | 이유 및 근거 |
|---|---|---|
| 뉴턴 유체 압착 식 | 채택: 수식 검증 기준 | 가정과 단위가 명확한 해석해. https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| power-law 유한 체적 압착 | 조건부 채택: 특정 접착제 | 독립 회전 레오미터 계수 및 BLT 실험이 존재하지만, 큰 하중에서 해석해가 벗어난다. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| 공간적 공기 포획 판별 | 시험 구현 권고 | 도포 패턴과 폐곡선의 형성 여부가 필요하다. https://doi.org/10.1016/j.jmrt.2026.06.226 ; https://doi.org/10.1016/S0143-7496(00)00022-1 |
| 보이드율의 보편적 경험 계수 | 보류 | 적용 가능한 독립 측정 계수와 완전한 입력–출력 원자료: not found. |
| 공정 허용 BLT·보이드율 | 제품별 프로파일 | 산업 발표의 허용범위와 군용 검사 기준을 서로 대체하지 않는다. https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf ; https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf |
| 실제 데이터 독립 검증 완료 | 미완료 | 공개 자료에 실측 힘 이력·계측 불확도·시편별 원시 자료가 부족함. 아래에 별도의 동결 검증 계약을 제시한다. |

## 1. (a) 공정 경계 및 측정 가능한 입출력

### 1.1 공정 경계

가정: 이번 모델은 실리콘 다이와 금속 리드프레임 또는 기판 사이에 액상/페이스트상 고분자 접착제를 도포하고 다이를 압착 또는 위치 제어로 장착하는 공정에 한정한다. 은 충전 전도성 및 비전도성 접착제를 구분한다. 다이 접착 필름(DAF), 솔더 용융·응고, 소결 은, 공정 중 다이 파괴, 와이어 본딩, 몰딩 및 수명 열화는 이 압착 식의 적용 범위에서 제외한다. 서로 다른 접착제의 물성값을 하나의 재료로 합치지 않는다.

권장 공정 상태 전이:

1. 도포 전: 재료 lot, 해동·보관 상태, 온도, 다이/기판 형상 및 표면.
2. 도포 직후: 도포 체적과 3차원 형상, 패턴, 초기 기포.
3. 첫 접촉 및 압착: 실제 힘 F(t) 또는 위치 z(t), 접촉 면적과 유동 전선의 변화.
4. 유지 및 헤드 이탈: 미경화 BLT, 가장자리 필렛, 기포 또는 미도포 영역.
5. 대기 및 경화: 온도 이력, 체적 변화, 기체 발생/배출 가능성; 경화 이후 BLT와 계면 결함.
6. 관측: 단면·광학/공초점, C-SAM, X-ray; 다음 공정으로 접합층 상태를 전달한다.

공정 순서의 근거는 Lewis와 Babiarz(1999), Nepcon West, *Conductive Adhesive Dispensing Process Considerations*의 die attach 및 dispense pattern 부분, Macurova(2015) 2–3장 및 Capili(2019)의 대기 시간 시험이다. https://citeseerx.ist.psu.edu/document?doi=99cc9e31def3e0d9184f5520d787b48179714969&repid=rep1&type=pdf ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf

### 1.2 입력 계약 및 측정법

아래 계측 방식은 연구실 및 장비 통합을 위한 제안이다. 인용된 표준의 적용 범위를 벗어나면 해당 표준에 적합하다고 선언하지 않는다.

| 측정량 | 단위/정의 | 계측·저장 권고 | 근거 URL |
|---|---|---|---|
| 도포량 V_d | m³ 내부, µL/다이 또는 mm³/다이 표시; 1 µL = 1 mm³ | 도포 전후 질량을 측정하고 동일 lot·온도의 밀도로 나눈다. N회 도포 평균과 개별 편차를 별도 저장. | https://citeseerx.ist.psu.edu/document?doi=99cc9e31def3e0d9184f5520d787b48179714969&repid=rep1&type=pdf ; https://store.astm.org/standards/d1475 |
| 도포 형상 z_d(x,y) | m, 면적 m² | 3D 광학 프로파일러로 기판 기준면을 제거하고 높이 적분; 패턴 ID 및 원시 높이 맵 저장. | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf (그림 4, 12) |
| 밀도 ρ | kg/m³ | 동일 상태의 재료로 질량/체적 측정; ASTM D1475는 관련 액상 코팅류에 대한 참고법이며 페이스트에서 기포·충전재 영향을 확인할 것. | https://store.astm.org/standards/d1475 |
| 점도 η, K, n | Pa·s, Pa·sⁿ, 무차원 | 회전 레오미터, 전단률·온도·상하행 스윕·휴지시간·사전전단·aging 기록; gap 및 slip 조건 고정. | https://www.iso.org/standard/76033.html ; https://store.astm.org/standards/d2196 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| 실하중 F(t) | N, 양수는 압축 | 다이 위치에서 압축 로드셀/교정된 센서 사용; 최초 접촉부터 힘 램프, 오버슈트, 유지, 이탈까지 시간 동기 기록. ASTM E4의 추적 가능한 정적/준정적 힘 교정 원칙을 참고하되 동적 응답은 별도 검증. | https://store.astm.org/e0004-24.html ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf (2.4.1) |
| 명목 압력 P_nom | Pa = F/A_die | 단위 변환 1 N/mm² = 1 MPa. 실제 유체 국소 압력과 구분; 다이 면적 및 실제 젖음 면적 별도 저장. | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf (식 6–9) |
| stand-off h(t) | m, 표시 µm | 다이 아랫면과 기판의 간격. 헤드 인코더/광학 변위계에서 기준면, 다이 두께, 헤드·기판 순응도 보정. 힘 제어/위치 제어 및 목표 높이를 별도 기록. 단면으로 최종 교차 확인. | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://doi.org/10.1016/j.jmrt.2026.06.226 |
| 다이 면적 A_d, 형상 | m², 길이 m | CAD 또는 치수 계측; 실제 접촉 대상 면적과 와이어 본딩 금지 구역 등 저장. | https://doi.org/10.1016/S0143-7496(00)00022-1 |
| 표면 장력 σ, 접촉각 θ | N/m, rad(표시는 °) | 독립 액적 시험; 다이 및 기판에서 각각 정적/전진/후퇴 접촉각, 표면 처리와 온도를 기록. | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf (표 1, 2.3절) ; https://doi.org/10.1016/0021-9797(71)90188-3 |
| 경화 조건 | K 또는 °C, s | 실제 시편 온도 T(t), 대기시간, 분위기 및 압력; 공급사 오븐 설정값과 실제 시편 온도를 구분. | https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf ; https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-8390A-en_GL.pdf |

정의 및 계산:

$$
V_d=\frac{m_{\rm after}-m_{\rm before}}{N\rho},\qquad V_{\rm profile}=\int_{A_{\rm deposit}}[z_d(x,y)-z_b(x,y)]_+\,dA.
$$

질량 m [kg], 도포 횟수 N [회], 밀도 ρ [kg/m³], z_b는 기판 높이 [m], [x]_+=max(x,0). 개별 도포면 N=1. 여러 번 도포의 합을 평균화할 때 개별량 분산을 잃지 않게 별도 측정한다. 첫 식은 질량과 체적의 정의, 두 번째는 높이 적분의 기하학적 정의이며 구현 제안이다. 출처 근거: https://store.astm.org/standards/d1475 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf

질량법에서 독립 입력의 일차 상대 표준 불확도는

$$
\frac{u(V_d)^2}{V_d^2}\simeq\frac{u(\Delta m)^2}{\Delta m^2}+\frac{u(\rho)^2}{\rho^2}.
$$

상관이 있으면 공분산을 추가한다. 도포 횟수는 정확하다고 가정했다. NIST TN 1297 §5의 불확도 합성 원칙 적용. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

**주의:** 도포 장비의 공압은 접합 하중 F가 아니며, 목표 높이는 실측 BLT가 아니다. F/A_die는 명목 압력이고 압착 유동에는 공간적으로 변하는 유체 압력이 존재한다. 실제 하중 파형을 계측하지 않으면 고속 최초 접촉 구간의 모델 검증은 불완전하다. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf

### 1.3 출력 정의

| 출력 | 정의 및 분모 |
|---|---|
| 평균 BLT | h_bar = (1/A_m) ∫_A_m h(x,y)dA [m]. A_m은 정의된 측정 가능 영역; 이 영역과 전체 의도 접합면 A_int을 구분. 단면 점 평균은 별도 통계량이다. |
| 단면 BLT | h_cs = (1/M) Σ h_j [µm], M은 동일한 정의의 측정점 수. 시편 평균과 측정점 평균은 별개로 저장. |
| tilt | θ_tilt = arctan(sqrt(a²+b²)), 높이 평면 h(x,y)=h_c+a x+b y의 기울기. rad 또는 °. |
| 젖음 면적 비 | C_w = 100 A_w/A_int [%], A_w는 실제 젖은 면적. |
| 둘레 coverage | C_p=100 L_w/L_int [%], L_w는 젖은 둘레 길이. 면적 비와 다름. |
| 내부 보이드 면적률 | φ_v=100 A_void,proj/A_int [%]. 투영 중복은 합집합으로 처리. |
| 비접합 면적률 | φ_u=100 A_unbonded,proj/A_int [%], 계면 박리 및 미접합을 구분하여 태그. |
| 최대 단일 결함 | φ_max=100 max_i(A_i)/A_int [%]. |
| 체적 기공률 | ε_g=V_g/(V_g+V_liq), 무차원 또는 ×100%. 면적률로 자동 환산하지 않는다. |

위 식은 본 보고서의 모델–계측 인터페이스 정의다. intended contact area, 단일/코너/사분면 결함은 MIL-STD-883 Method 2030.2 §4.12 및 ESCC 25200 §6.3.2, §7.3, 그림 IG에 근거한다. 둘레 coverage의 독립 응답 사용 예는 Quattrocchio & Stadler(2024) 발표 p.17. 단면 위치는 Macurova(2015) 그림 13. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf ; https://escies.org/escc-specs/published/25200.pdf ; https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf

필렛은 다이 밖으로 퍼진 재료로 별도 부피 V_out, 최대 높이 h_f, 외곽 침범을 출력한다. h_f/d_die×100 [%]와 젖음 면적은 다른 응답이다. 출처: https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf ; https://doi.org/10.1016/j.jmrt.2026.06.226

## 2. (b) 지배 방정식과 축약 모델

### 2.1 Newtonian squeeze flow (확립된 이상화)

문헌: Jan Engmann, Colin Servais, Adam S. Burbidge (2005), *Squeeze flow theory and applications to rheometry: A review*, Journal of Non-Newtonian Fluid Mechanics 132, 1–27, https://doi.org/10.1016/j.jnnfm.2005.08.007 ; G. J. Dienes & H. F. Klemm (1946), *Theory and Application of the Parallel Plate Plastometer*, Journal of Applied Physics 17, 458–471, https://doi.org/10.1063/1.1707739 (서지 확인; 원 논문 전문은 이번 조사에서 열람하지 못함); Katerina Macurova (2015), *Simulation of the packaging process of embedded components in printed circuit boards*, Montanuniversitaet Leoben, 2.1절 식 (3)–(13), https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf .

가정: 평행하고 강체인 원형 평판, 균일 gap h, h/R ≪ 1, 등온, 비압축성 단일상, 관성 무시, 두 평판에서 no-slip, 외부 유체 압력 p_a가 일정, 표면 장력과 접촉선 저항이 무시 가능. U=-dh/dt≥0는 접근 속도 [m/s]. 원형 젖음 반경 R [m]는 해당 단계의 실제 유체 영역이다.

$$
\partial_r p=\eta\partial_z^2 u_r,\quad \partial_z p=0,\quad
q_r=-\frac{h^3}{12\eta}\partial_r p,\quad
\dot h+\frac1r\partial_r(rq_r)=0.
$$

p [Pa], r,z [m], u_r [m/s], q_r=∫u_r dz [m²/s], η [Pa·s]. 경계조건: u_r(r,0)=u_r(r,h)=0, ∂_r p(0)=0, p(R)=p_a. 적분하면

$$
p(r)-p_a=\frac{3\eta U}{h^3}(R^2-r^2),\qquad
F_{\rm liquid}=2\pi\int_0^R[p(r)-p_a]r\,dr
=\frac{3\pi\eta R^4}{2h^3}U.
$$

따라서 고정 면적, 힘 제어에서는

$$
\dot h=-\frac{2 F_{\rm liquid}h^3}{3\pi\eta R^4},
\qquad h(t)=\left[h_0^{-2}+\frac4{3\pi R^4}\int_0^t\frac{F_{\rm liquid}(s)}{\eta(s)}ds\right]^{-1/2}.
$$

상수 F, η이면 적분은 Ft/η. 이산 구간에서 F와 η를 상수로 고정하면

$$
h_{j+1}=\left[h_j^{-2}+\frac{4F_j\Delta t_j}{3\pi\eta_j R^4}\right]^{-1/2}.
$$

Δt [s]; 위 업데이트는 상수 입력 구간의 해석해이므로 명시 Euler의 음수 두께 문제를 피한다. 단순 압착에서 F_j는 액체가 지탱하는 순수 압축 하중이지 헤드가 명령한 힘과 항상 같지는 않다. 위 식은 Macurova 식 (6), (8)–(9)의 압력을 면적에 직접 적분한 것. 해당 PDF 추출본 식 (7)에는 π가 누락되어 보이나 식 (8)–(9) 및 압력 적분과 일치하는 계수는 3πηR⁴/2이다. 원본 그림 호출 실패로 인쇄본 오탈자 여부는 not found. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf

### 2.2 초기 유한 체적과 가장자리 도달

초기에 도포량 V_0 [m³]가 보존되고 원형 젖음 면적이 증가한다면

$$
R(h)=\sqrt{\frac{V_0}{\pi h}},\quad A_w=\frac{V_0}{h},\quad
F=\frac{3\eta V_0^2}{2\pi h^5}U,
\qquad
h_{j+1}=\left[h_j^{-4}+\frac{8\pi F_j\Delta t}{3\eta_j V_0^2}\right]^{-1/4}.
$$

Macurova 식 (10), https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf . 이 식은 기포가 없는 원통형 유체라는 가정 아래에서만 성립한다.

**전환 규칙(제안):** 원형 다이 또는 등가 반경 R_d에서 h_fill=V_0/A_d, A_d=πR_d². h>h_fill이면 초기 체적 보존 모델, h=h_fill에 도달하면 남은 시간에 고정 반경 모델로 전환한다. 두 번째 구간에서는 V_in=A_d h, V_out=V_0−V_in으로 재료 수지를 맞춘다. 경계에서 h, A_w, V가 연속이어야 한다. 도포 직후 이미 전면 젖음이면 바로 고정 면적 모델을 사용한다. 접착제가 부족하고 목표 stand-off에서 A_w<A_d라면 부족 도포/미접합 후보이지 내부 기포라고 부르지 않는다. 직사각형의 경우 초기 원이 첫 변에 닿는 시점과 모서리를 채우는 시점이 달라 등가 원 전환이 실제 젖음 패턴을 보장하지 않는다. 기하학 근거: M. Babič (2001), *Bonding of rectangular plates: a theoretical approach*, International Journal of Adhesion and Adhesives 21, 11–15, https://doi.org/10.1016/S0143-7496(00)00022-1 ; Macurova, https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf .

### 2.3 Power-law 유체: 독립 계수로 직접 압착 계산

전단박화가 측정된 경우 전단 응력 τ [Pa]와 전단률 γdot [s⁻¹]에 대해

$$
\tau=K|\dot\gamma|^{n-1}\dot\gamma,\qquad
\eta_{\rm app}=K|\dot\gamma|^{n-1}.
$$

K [Pa·sⁿ]는 consistency index, n [무차원]은 flow behavior index. n=1, K=η이면 Newtonian, 0<n<1이면 shear-thinning이다. 주의: K는 n이 달라지면 차원 자체가 달라져 수치 범위를 독립적으로 샘플링하는 계수가 아니다. 표 1의 K,n은 쌍으로 보존한다. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://doi.org/10.1016/j.jnnfm.2005.08.007

다음은 윤활 근사에서 본 보고서가 직접 적분한 명시적 구현 형태(해석 검증 기준)이다. G=−∂_r p≥0, gap 중심을 기준으로 전단 응력의 크기는 G|z|이다. 유량 적분은

$$
q_r=\frac{2n}{2n+1}(G/K)^{1/n}(h/2)^{2+1/n}=\frac{Ur}{2}.
$$

그러므로

$$
G=2K\left(\frac{2n+1}{n}\right)^n\frac{U^n r^n}{h^{2n+1}},\quad
F=\frac{2\pi K}{n+3}\left(\frac{2n+1}{n}\right)^n
\frac{R^{n+3}U^n}{h^{2n+1}}.
$$

C_n=2πK[(2n+1)/n]ⁿ/(n+3), F=C_n R^{n+3} Uⁿ/h^{2n+1}. C_n [Pa·sⁿ], F [N]. n=1로 치환하면 정확히 3πηR⁴U/(2h³)가 된다. 이 식은 Macurova의 power-law 가정과 윤활 운동량 방정식에 기반한 재유도이며, PDF의 복잡하게 추출된 식 (13)을 그대로 구현하지 않는 선택이다. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://doi.org/10.1016/j.jnnfm.2005.08.007

고정 반경 R에서 한 스텝 동안 F,K,n 상수이면 m=(n+1)/n, B=(F/(C_n R^{n+3}))^{1/n}로

$$
h_{j+1}=[h_j^{-m}+mB\Delta t]^{-1/m}.
$$

유한 체적 V_0 단계에서 R=(V_0/πh)^{1/2}를 대입하고 m_v=(3n+5)/(2n), B_v=[F/(C_n(V_0/\pi)^{(n+3)/2})]^{1/n}로 두면

$$
h_{j+1}=[h_j^{-m_v}+m_v B_v\Delta t]^{-1/m_v}.
$$

이산 업데이트는 모두 F≥0, h>0, K>0, n>0의 압착 전용이다. 하중 해제 후 탄성 회복 또는 인장 분리는 별도 모델로 처리한다. 위치 제어에서는 h(t)를 입력하고 동일 F 식으로 유체 저항력을 예측해 장비 하중 제약을 검사한다. 힘과 위치를 동시에 독립적으로 강제하지 말고 제어 모드를 분기한다.

전단률 측정범위 검사에 사용할 벽 전단률:

$$
|\dot\gamma_w(r)|=\frac{2n+1}{n}\frac{Ur}{h^2},\qquad
|\dot\gamma_{w,\max}|=|\dot\gamma_w(R)|.
$$

r=0에서 전단률 0이므로 단순 power-law의 n<1에서 겉보기 점도가 발산하나 τ는 0으로 수렴한다. 실제 저전단 점도 plateau가 필요하면 별도 유동곡선에 의해 regularization한다. 고전단·저전단 외삽을 감추지 않는다. n=1이면 3Ur/h². 근거: 위 q_r 적분 및 https://doi.org/10.1016/j.jnnfm.2005.08.007 .

### 2.4 항복 응력·시간 의존·경화

전단 곡선에서 항복 및 시간 의존이 독립적으로 확인되면 Herschel–Bulkley를 후보로 둔다.

$$
|\tau|\le \tau_y:\dot\gamma=0;\quad
|\tau|>\tau_y:\ |\tau|=\tau_y+K|\dot\gamma|^n.
$$

τ_y [Pa]. 이 경우 항복한 층과 plug 구간을 포함하여 gap 방향 적분을 다시 풀어야 한다. 단순히 Newtonian η에 항복응력을 더하는 것은 차원 및 유동법칙에 맞지 않는다. L. Bergamasco, S. Izquierdo, E. Duvivier, J.M. Royo, A. Chiminelli, M.A. Jiménez (2014), *Generalized analytical solution for compressive forces in adhesively-bonded-joint assembling*, International Journal of Adhesion and Adhesives 52, 26–30, https://doi.org/10.1016/j.ijadhadh.2014.03.010 (초록에서 구조용 epoxy 압착의 이론/실험 및 HB 사용 확인; 반도체용 τ_y 범위는 not found).

시간 의존성(진정한 thixotropy)은 단순 shear-thinning과 구별한다. 공급사 두 회전수 점도의 비는 고유 회복 시정수가 아니다. ASTM D2196의 점도·전단박화·요변성 측정 구분을 참고한다. https://store.astm.org/standards/d2196 . 다음은 선택적 경험 모델의 예(제안, 보정 필요):

$$
\dot\lambda=\frac{1-\lambda}{t_r}-a|\dot\gamma|^b\lambda,\quad 0\le\lambda\le1.
$$

λ는 구조 변수, t_r [s]는 회복 시정수, b 무차원, a [s^(b−1)]. λ에 따른 K 또는 η 함수가 추가로 필요하다. 이 모델의 해당 다이 접착제에 대한 독립 t_r,a,b: not found. 그러므로 초기 구현에는 사용하지 않는다.

경화의 체적 변화는 별도 함수 s_v(T history, cure state)를 이용한다.

$$
s_v=(V_{\rm pre}-V_{\rm post})/V_{\rm pre},\qquad
V_{\rm post}=(1-s_v)V_{\rm pre}.
$$

이 식은 체적 수축률의 정의다. 자유 상태로 면적 고정·필렛 이동 없음·균일 gap이면 h_post=(1−s_v)h_pre가 기하학적 특수 경우지만, 실제 경화된 조립체의 구속과 젖음, 수축 불균일 및 박리까지 예측하지 않는다. Abdelwahab et al.(2026) 표 3–5에서 부착 전후와 경화 전후를 분리했으며, Macurova(2015) 3장은 수축을 별도로 다룬다. https://doi.org/10.1016/j.jmrt.2026.06.226 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf . DSC 등으로 독립 측정한 대상 재료의 경화 속도·젤화·가스 발생 계수: not found.

### 2.5 공기 포획과 보이드: 단일 압착 식의 한계

확립된 내용: 단일상 압착 식에는 접착제–공기 계면의 연결성, 기체 압축성, 기포 생성/소멸 및 박리 변수가 없다. 접촉선에 단순 no-slip을 끝까지 적용하는 연속체 모델은 특이점을 일으킬 수 있다. Chun Huh & L.E. Scriven (1971), *Hydrodynamic model of steady movement of a solid/liquid/fluid contact line*, Journal of Colloid and Interface Science 35, 85–101, https://doi.org/10.1016/0021-9797(71)90188-3 ; Macurova, https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf (2.4.2).

실측 사례 및 미해결 원인: Abdelwahab et al. (2026)에서는 무압력 접합의 큰 중앙 X-ray 결함과 압력 접합의 작은 결함이 관찰되었다. 가장자리 선접촉으로 공기가 갇힌다는 설명과 경화 중 불균일 수축에 의한 공극/박리 가능성이 함께 논의되었으며, SEM 단면 준비에 따른 인공 결함 가능성도 검토되었다. 이 연구의 해석을 모든 도포 패턴에 통용되는 확정 인과법칙으로 승격하지 않는다. https://doi.org/10.1016/j.jmrt.2026.06.226

**추천하는 보이드 모델 단계:**

- V0: 체적수지만 가능한 경우 void_area=null, void_status=unknown. 초기 접착제 체적과 BLT만으로 보이드율을 단정하지 않는다.
- V1: 저해상도 평면 격자에서 도포 영역, 액체 분율, 다이 외곽에 연결된 공기 영역과 고립 공기 영역을 관리한다. 다이 외곽과 연결되는 gas cell 경로가 사라졌을 때 포획 사건을 기록한다. 미접합 영역, 기존 페이스트 기포, 계면 박리와 별개의 태그를 사용한다.
- V2: 압력·경화에 따라 바뀌는 포획 공기 상태, 확산/유출 및 기체 발생을 독립 계수와 함께 추가한다. 3D VOF/유동–구조 연성 해석 또는 실험으로 위상 및 관측 모델을 보정한다.

이 단계 구분 자체는 구현 제안이다. 공간 패턴이 중요한 근거는 Babič(2001), https://doi.org/10.1016/S0143-7496(00)00022-1 및 Abdelwahab et al.(2026), https://doi.org/10.1016/j.jmrt.2026.06.226 .

평면 격자의 Newtonian 유체 유량, 체적수지 및 단순 이상 기체 모델(제안):

$$
\mathbf q_l=-\frac{h^3}{12\eta}\nabla_\parallel p_l,\quad
\partial_t(h\alpha_l)+\nabla_\parallel\cdot\mathbf q_l=0
$$

위 식의 q_l은 액체로 채워진 영역의 면적당 깊이적분 유량이며, 혼합 셀의 액체 face flux는 분율과 계면 추적 규칙으로 제한한다. α_l∈[0,1]은 면적/깊이평균 액체 분율, h [m], ∇∥ [1/m], p_l [Pa], q_l [m²/s]. 열린 경계에서 기체는 외부 압력, 닫힌 포켓은 각각

$$
p_gV_g=N_gR_uT,\qquad
V_{g,k}=\sum_{i\in k}(1-\alpha_{l,i})h_i\Delta A_i,\qquad
\frac{dN_g}{dt}=S_{\rm gas}-J_{\rm vent}-J_{\rm dissolve}.
$$

p_g [Pa 절대압], N_g [mol], R_u [J/(mol·K)] 기체 상수, T [K], V_g [m³], S,J [mol/s], k는 연결된 포켓 ID, ΔA [m²]. 기체 압력과 접착제 압력 사이의 계면 압력 점프는 정해진 곡률 부호에 대해 p_g−p_l=σκ [Pa]로 두되 κ [1/m]의 부호와 정의를 일관되게 적용한다. 기체가 하중을 지지하는 경우 액체 하중과 기체 초과압 하중을 합해 힘 균형을 풀어야 한다. 간단한 균일 포켓에서 F_g=(p_g−p_a)A_g이다. 음압, 접촉각, 점성 계면 응력, 기체의 이동 또는 벤트 연결을 무시하지 않는 상위 모델이 필요할 수 있다. 유체 계면 응력 조건 근거: Macurova(2015) 식 (14), (17)–(19), https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf . 이상기체식의 사용은 갇힌 공기의 단순 폐쇄계 근사로 제안한 것이며, 페이스트에서 용해·기체 조성·경화가 달라지면 실패할 수 있다.

폐쇄계 등온·기체 생성 없음에서는 p_g V_g=p_g,0 V_g,0. 즉 기체 체적 감소를 기체 제거로 간주하면 안 된다. 경화 가스 발생량, 벤트 유동계수, 확산·용해 계수, 접촉선 이동계수에 대해 이 공정에서 독립적으로 계측한 일반화 가능한 공개 수치: **not found**. 이를 임의의 exp(−kFt) 식으로 대체하지 않는다. 특히 보이드의 투영 면적률은 기체 체적률과 같지 않으므로 검사기의 측정 관측 함수를 분리한다. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf ; https://escies.org/escc-specs/published/25200.pdf

### 2.6 이산 시간 엔진 상태 및 구현 계약 (제안)

| 구분 | 최소 필드 |
|---|---|
| 재료 | material_id, lot_id, ρ, K,n 또는 η(T,γdot), 측정범위, source_url, aging_state, calibration_id |
| 기하 | die polygon, A_int, R_equiv, h0, deposit volume, pattern/heightmap ID, substrate surface ID |
| 상태 | phase, time_s, h, A_w, V_in, V_out, trapped_gas_components, V_g, void_status, cure_state(optional) |
| 입력 | time-stamped F(t) 또는 z(t), T(t), 외기압, 실제 접촉 시각, 유지 및 이탈 이벤트 |
| 출력 | wet/cured BLT(별도), coverage, fillet, void area(미검증이면 null), predicted force, flags |
| 계측 | instrument_id, calibration_id, uncertainty, units, raw image/data ID, measurement stage |
| 검증 | model_version, parameter_set, source_url, fixed validation contract, prediction hash, error, decision |

순서: 도포–접촉–압착–전환–유지–경화 이벤트의 실제 물리 시간 간격에서 해석 업데이트, 경계 전환에 이벤트 삽입, 체적 검사, 고립 기포 판정, 범위 이탈 검사, 관측량 생성. 이산 제조 틱이 길면 그 내부에서 적분 또는 이벤트 해석해를 사용한다. 장비의 밀리초 접촉 과정을 전체 제조 틱으로 평균화하여 오버슈트를 지우지 않는다. 저장/복원에는 공기 포켓 ID와 잔여 이벤트 시간도 포함한다.

필수 테스트: n=1 극한에서 Newtonian 식으로 환원, F=0에서 무변화(이 모델에서 표면장력 무시), h>0 및 F 증가 시 다른 조건이 같으면 압착 속도 증가, 체적 보존, 전환 이벤트 전후 연속성, timestep 분할 일치, 동일 상태 저장 후 복원 일치. 순수 유체의 검증과 실제 재료의 실험 검증을 별도 기록한다. 방법론 근거: ASME V&V 20-2009(R2021) https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; 압착 물리 근거 https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf .

## 3. (c) 공개 계수·측정 조건과 적용 한계

### 3.1 독립 레오미터 측정이 있는 핵심 사례

Macurova(2015), 2.3절, 그림 11, 표 1 (논문 인쇄 p.17–18). 회전 레오미터 Anton Paar MCR501, 평행판. 시험 온도 24, 40, 60 °C; 각주파수 0.1–500 rad/s, 전단률 0.001–10 s⁻¹. 실온에서 새 접착제와 저온에서 며칠 aging한 접착제의 power-law 적합값은 아래와 같다. 저온 aging의 정확한 온도·일수 및 해당 값의 표준오차는 not found. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf

| 변수 | 새 접착제 | aging 접착제 | 근거와 제한 |
|---|---:|---:|---|
| K (Pa·sⁿ) | 37.19 | 81.09 | 표 1. 서로 다른 n과 쌍. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| n | 0.503 | 0.726 | 표 1. 무차원. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| ρ (kg/m³) | 1175 | not found (별도 값) | 표 1, 저자가 인용한 값으로 자체 측정 여부는 확정 못함. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| σ (N/m) | 0.043 | not found (별도 값) | 표 1, 인용값; 동일 lot의 독립 표면장력 시험으로 간주하지 않음. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| θ_Cu | 11° | not found | 3D 액적 형상으로 추정한 정적 각. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| θ_Si | 50° | not found | 논문 내 다른 문헌 인용값이며 해당 시편의 실측값 아님. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |

위의 두 행으로부터 η_app(1 s⁻¹)=37.19 또는 81.09 Pa·s이고, η_app(10 s⁻¹)는 각각 약 11.8 및 43.2 Pa·s(본 보고서 계산, 실측점 아님). K의 37.19–81.09, n의 0.503–0.726을 전 재료 모집단의 신뢰구간으로 읽으면 안 된다. 40, 60 °C에 대한 각각의 K,n 표 및 공분산은 not found. 동적 진동의 complex viscosity와 steady shear 점도는 독립적으로 관리한다. ISO 6721-10:2025는 진동 평행판 또는 콘-플레이트의 복소 전단점도를 다루며, 2015판은 대체되었다. https://www.iso.org/standard/84510.html ; https://www.iso.org/standard/62159.html

### 3.2 다른 실제 재료의 공개 데이터: 범위 비교용, 계수 전이 금지

| 출처와 재료 | 공개 수치 | 조건 및 해석 |
|---|---|---|
| Henkel, LOCTITE ABLESTIK 8390A TDS, April 2014, 은 충전 epoxy | η_app=9.5 Pa·s, TI≥4.3 | Brookfield CP51, 25°C, 5 rpm; TI=0.5/5 rpm 점도비. work life 24 h @25°C. https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-8390A-en_GL.pdf |
| Henkel, LOCTITE ABLESTIK 2025DSI TDS, April 2014, 실리카 충전 hybrid | η_app=11.5 Pa·s, TI=5.0 | CP51, 25°C, 5 rpm; work life 24 h/10 cc 또는 20 h/30 cc; 추천 wet BLT 25–50 µm. https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-2025DSI-en_GL.pdf |
| Lewis & Babiarz, 1999, Nepcon West | 5–100 Pa·s (원문 5,000–100,000 cP) | 산업용 전도성 접착제 점도에 대한 경험 범위. 각 재료의 전단률·온도 및 불확도 not found. https://citeseerx.ist.psu.edu/document?doi=99cc9e31def3e0d9184f5520d787b48179714969&repid=rep1&type=pdf |
| Abdelwahab et al., 2026, Ag-filled bismaleimide/acrylate | 18.5 Pa·s | 논문에서 사용한 점도 값; 독립 full rheogram, 측정 전단률 및 표준불확도는 확인한 텍스트에서 not found. https://doi.org/10.1016/j.jmrt.2026.06.226 |
| Babič, 2001, 저점도 cyanoacrylate | 약 0.16 Pa·s | 16×14 mm 유리판 부착 자유경계 실험; 반도체 페이스트 물성으로 전용 불가. https://doi.org/10.1016/S0143-7496(00)00022-1 |

위 제조사 TDS는 제품 대표값으로 독립 연구실 검증값이나 lot별 허용 한계가 아니다. 두 회전수 점도비로부터 동일 power-law의 n을 추정할 수도 있지만, 전단률 환산·평형·이력·벽면 조건이 확보되지 않으면 실제 계수로 등록하지 않는다. ASTM D2196-20(2026 재승인) 공개 범위는 600 mL 비커 회전 점도계에서 0.1–50 s⁻¹의 겉보기 점도와 전단박화 및 요변성 특성이다. 소량 다이 접착제용 평행판에 그대로 적용되는 인증이라고 주장하지 않는다. https://store.astm.org/standards/d2196 ; https://www.iso.org/standard/76033.html

### 3.3 작동 범위 및 실패 경계

핵심 실험: Macurova(2015) 2장. 다이 실제 치수 7.2×6.75×0.12 mm, 모델의 등가 다이 반경 3.375 mm, 등가 초기 액적 반경 2.42 mm, 초기 높이 150 µm. 하중 명령 1/5/10/15 N, 유지시간 명목 0/2/5/10 s. 실험에서는 10 s의 BLT가 약 45 µm로 모이고, 해석해와 실험은 1 N에서 잘 맞았으나 5 N 이상에서 차이가 커졌다. 실제 하중 오버슈트 계측은 실시되지 않았다. 이는 해당 장치/재료/별 모양 도포에 대한 사례이지 모든 접착제에 대한 1 N 한계가 아니다. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf (2.1, 2.4.1, 그림 14–16)

유의: 논문의 등가 반경은 실제 직사각형 면적과 동일한 반경이라고 가정하지 않는다. 본 계산에서 R_d=3.375 mm인 원의 면적은 약 35.79 mm², 실제 직사각형 면적은 48.60 mm². 등가 원통 초기 체적은 π(2.42 mm)²(0.150 mm)≈2.76 mm³=2.76 µL. 이는 논문 치수로부터 계산한 등가 모델 체적이지 독립 질량 실측값이 아니다. 이 모델의 h_fill≈77.1 µm는 실제 다이의 충전 시점을 의미하지 않는다. 출처: https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf

다음 무차원 수 및 guard는 **본 보고서의 적용성 검사 제안**이며 임계 수치가 보편적으로 검증되었다고 주장하지 않는다.

| guard | 정의/의미 | 실패 및 조치 |
|---|---|---|
| thin gap | ε=h/R ≪1 | 큰 초기 액적, edge/moving-contact-line에선 윤활 근사 불량. 공간 모델 사용. |
| inertia | I=ρUh/η_app ≪1 | 압착의 대표 관성/점성 비; 고속 충돌·가속 시 헤드/다이 동역학 추가. |
| 전단률 | γdot_w,max=(2n+1)UR/(nh²) [s⁻¹] | 측정 상한 밖이면 extrapolated. 실제 γdot 공간분포 고려. |
| capillary | Ca=η_app U_r/σ, U_r~UR/(2h) | 점성–표면장력 경쟁 지표. Ca만으로 접촉선 폐쇄 여부를 판정하지 않는다. |
| 항복/시간 의존 | τ_y/τ_char, relaxation time / load time | 의미 있는 항복 응력·탄성·요변성은 독립 재료 시험 후 확장. |
| 입자/거칠기 | d_particle/h, roughness/h | gap이 입자 크기/거칠기와 비슷할 때 균질 연속체 및 no-slip 가정 불확실. 최소 gap 하드코딩 금지. |
| 접촉 형상 | 실제 다이 footprint, pattern, tilt | 다점 합류, ring-shaped deposit, 별 모양 및 휜 다이는 단일 R로 보이드 예측 금지. |
| 열/경화 | T(t), gel time, aging | viscosity의 시간·온도 변화 또는 고화 발생 시 일정 K,n 불가. |
| 제어/하중 | 실측 F(t), h(t), compliance | 힘 오버슈트, 하중 제한 및 기계 변위 오차를 모델 경계와 일치시킬 것. |

근거: 윤활 근사 및 여러 레올로지/벽면 조건 https://doi.org/10.1016/j.jnnfm.2005.08.007 ; Macurova의 고하중 차이와 계면 문제 https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; 접촉선 문제 https://doi.org/10.1016/0021-9797(71)90188-3 ; 형상 영향 https://doi.org/10.1016/S0143-7496(00)00022-1 ; 경화 및 대기 영향 https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf .

ε, I, Ca 및 입자 크기 비의 보편적인 수치 cut-off, 재료별 허용 최대 장착 속도·하중, 3차원 임계 포획량, 점도 허용 오차, 전이 가능한 τ_y, dynamic contact angle 곡선, 실제 페이스트 벽면 slip 길이, 동적 힘 센서 대역폭: **not found**. 목표는 조건 밖에 대해 invalid 또는 extrapolated flag를 내는 것이지 그 영역을 검증된 것처럼 보여주는 것이 아니다.

## 4. (d) 공개 단면·보이드 데이터 및 계측 불확도

### 4.1 데이터셋 A — BLT 독립 레올로지 및 단면

**Katerina Macurova (2015)**, Montanuniversitaet Leoben, Institute of Mechanics, doctoral thesis, *Simulation of the packaging process of embedded components in printed circuit boards*. 공개 PDF: https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf

| 원 자료 위치 | 관측과 사용 방법 |
|---|---|
| 그림 4, 12 | 도포 3D 형상 및 중간 단면 프로파일. 초기 모델 기하 생성. |
| 그림 11, 표 1 | 회전 레오미터 곡선 및 계수. BLT 결과에 맞추지 않는 물성 입력. |
| 그림 13 (2.4.1) | 구리박–접착제–다이 단면, 두 단면의 4개 위치 측정에 대한 배치 설명. |
| 그림 14 | 힘과 유지시간별 평균 최종 BLT. 인쇄 본문은 10 s에서 약 45 µm라고 보고. |
| 그림 15(a,b), 16(a,b) | 1, 5, 10, 15 N에서의 해석 예측과 실험 비교. 저하중/고하중 구분에 유용. |

실험은 압착과 경화를 마친 시편의 공초점 단면이다. 시간별 측정이 동일한 시편의 실시간 추적은 아니다. 명목 0 s는 실제 순간 힘/접촉 이력을 뜻하지 않는다. 개별 h_j 원시 테이블/CSV, 실제 힘 이력, 독립 시편 수의 상세, 공초점 장비 분해능·교정 불확도: **not found**. 그림 이미지 호출도 실패해 이번에는 본문에서 명시된 수치 외에 디지타이징 값을 만들지 않았다. 공개 데이터로 정성적/근사적 재현 검토는 가능하나, 완전한 held-out 판정에 필요한 메타데이터가 부족하다.

### 4.2 데이터셋 B — 압력에 따른 전후 BLT, 도포 체적 및 X-ray

**Ahmed Abdelwahab, Fiona J. Horne, Zohreh Farmani, Henk van Zeijl, Hans Kuipers, Jiajie Fan, G. Q. Zhang (2026)**, *Contactless drop-attach adhesive bonding: An experimental study of mounting-pressure effects in microchip assembly*, Journal of Materials Research and Technology 43, 2810–2824. DOI: https://doi.org/10.1016/j.jmrt.2026.06.226 ; 저자·공개 PDF 소장처: https://repository.tudelft.nl/record/uuid%3Aae8b236c-e667-451e-96c8-ea0697397920 ; 출판사: https://www.sciencedirect.com/science/article/pii/S2238785426016546 .

은 충전 bismaleimide/acrylate와 ENIG 패드의 실험이며, 1 MPa 장착압력 비교군과 drop-attach 무압력군을 비교한다. 아래는 공개 검색 인덱스에서 확인한 저자 논문의 표 3, 4, 5, 6의 값이다. 출판사 직접 열람은 HTTP 403, DOI/대학 저장소 재열람은 cache miss여서 전문 전체를 독립적으로 확인하지 못했다. 표·그림의 원래 이미지 픽셀을 확보한 것이 아니고 숫자가 확인된 범위만 인용한다. 저자와 수치의 출처는 위 URL들이다.

표 3: 프린트 접착제 체적 및 경화 후 체적 (패드 크기와 다이 크기는 서로 다름). 아래 수치는 대표 실험값, 표의 단위 µL이다.

| 패드 mm | 도포 이론값 | 도포 실측값 | 경화 후 | 체적 감소 % (저자 보고값) |
|---|---:|---:|---:|---:|
| 1.10×1.10 | 0.1338 | 0.1011 | 0.0780 | 22.87 |
| 2.20×2.20 | 0.4403 | 0.3842 | 0.3026 | 21.25 |
| 3.25×3.25 | 0.9424 | 0.8477 | 0.6322 | 25.42 |
| 4.30×4.30 | 1.6103 | 1.5652 | 1.2001 | 23.33 |

출처: https://doi.org/10.1016/j.jmrt.2026.06.226 (Table 3). 수축률은 인쇄 반올림값으로 역산할 때 소폭 다를 수 있다. 전체 프린트의 체적 감소값을 조립 후 접합층의 z 수축률과 동일하게 가정하지 않는다.

표 5: 압력 부착군, BLT 단위 µm. ±는 저자 표기 그대로이며 표준편차인지 표준오차/확장불확도인지 이번 확인 범위에서는 not found.

| 다이 mm | 초기 접착제 높이 | 장착 후 BLT | 경화 후 BLT |
|---|---:|---:|---:|
| 1×1 | 110.06 ±2.34 | 52 ±5.05 | 29 ±5.11 |
| 2×2 | 90.97 ±1.74 | 46 ±2.22 | 31 ±2.33 |
| 3×3 | 89.22 ±1.66 | 49 ±4.81 | 33 ±4.50 |
| 4×4 | 87.09 ±2.20 | 43 ±4.12 | 32 ±4.66 |

출처: https://doi.org/10.1016/j.jmrt.2026.06.226 (Table 5). 표 4의 무압력 1×1 mm 행: 110.06 ±2.34 → 99.07 ±2.04 → 64.88 ±2.03 µm. 다른 행은 전문 재열람 실패로 not found. 동일 시편 ID의 원시 짝자료는 not found. 그림 16은 필렛 차이의 3D 스캔, 그림 17–18은 X-ray 비교, 그림 31은 SEM 결함 단면 위치. https://doi.org/10.1016/j.jmrt.2026.06.226

표 6의 X-ray 결함 면적 분류:

| 다이 mm | drop-attach | 1 MPa |
|---|---|---|
| 1×1 | 거의 없음, 일부 가장자리 결함 | 중앙 미세 보이드 일부 |
| 2×2 | ≤3%, 일부 가장자리 결함 | 거의 없음, Au 다이 일부 가장자리 미세 보이드 |
| 3×3 | ≤10% | ≤1% |
| 4×4 | ≤7% | ≤2% |

출처: https://doi.org/10.1016/j.jmrt.2026.06.226 (Table 6, Figs. 17–18). 이는 관측된 상한/분류 표현이지 개별 측정값의 평균 또는 정확한 연속 데이터가 아니다. 검출 한계, X-ray 픽셀 크기·교정·segmentation threshold 불확도, 시편별 실제 힘/높이 시간파형과 파일은 이번 확인 범위에서 **not found**. 따라서 단순 회귀 학습용 정확한 레이블로 쓰지 않고, 구간 또는 결함 유형 데이터로 등록한다.

### 4.3 데이터셋 C — 산업 공정 창의 동시 BLT 및 면적률

**Matteo Luca Quattrocchio & Paul Andreas Stadler (2024)**, *Novel Pressure-less Adhesive Dispensing Strategy for Thin Die Applications*, IMAPS 20th International Conference on Device Packaging, 18–21 March 2024. 공개 학회 발표 PDF: https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf . 공개 열람 가능하지만 슬라이드 내부에 ST Confidential 표시가 있으므로 원본 이미지 자체를 재배포하지 않고 수치 및 위치를 인용한다.

p.17 (문서 표기 0829), Process Window Validation. 두 입력은 도포 압력 및 bond height의 상대 수준 N/H/L, 즉 normal/high/low이다. 출판된 출력 요약:

| 도포압력 | bond height | BLT µm | 필렛 높이/다이 두께 % | void/die area % | coverage/die perimeter % |
|---|---|---:|---:|---:|---:|
| N | N | 27 | 27 | 1.3 | 100 |
| H | H | 32 | 28 | 1.1 | 100 |
| L | L | 20 | 30 | 2.2 | 100 |
| L | H | 21 | 20 | 3.0 | 100 |
| H | L | 23 | 62 | 0.5 | 100 |

같은 페이지의 목표 창: BLT 10–50 µm, fillet height≤80% of die thickness, void≤5% of die area, coverage=100% of die perimeter. 중앙점 단면 및 검사 이미지도 같은 페이지. 출처: https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf .

이는 제품/압력 없는 Ag-based adhesive의 해당 공정 창 예시이며 표준 보편값이 아니다. 절대 도포 압력과 bond height 수준, 실측 도포량, 힘 이력, 사용 점도 계수, 보이드 검사의 정확한 장비·오차·원시 이미지·시편별 행은 이번 열람 범위에서 **not found**. 원본 화면 호출 실패. 절대 입력이 없으므로 이 표에 억지로 물리 계수를 맞추지 않고 상대 수준에서의 BLT–void–fillet 연관 검토에 한정한다.

### 4.4 데이터셋 D — 경화 전 대기 시간과 X-ray/단면

**Michael D. Capili (2019)**, *Epoxy Staging Time Effect on Voiding & Adhesion Strength*, International Research Journal of Advanced Engineering and Science 4(4), 162–164. https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf

원문 p.162 Fig.2 X-ray와 Fig.3 단면, p.163 Table I 및 Fig.5 void ANOVA, Fig.6 접착 강도. 대기시간 0–5 h, 1 h 간격; 저자는 4–5 h에서 보이드 관측 및 5 h까지의 비교에서 보이드 응답 변화에 대해 보고했다. 강도의 유의한 변화는 관측하지 않았다고 보고했다. 원본 표 픽셀을 확인할 수 없었으므로 개별 면적률, X-ray 검사기 모델·분해능·측정 불확도, 대기 구간의 온도/습도와 시편별 원시 행: **not found**. 이 데이터는 압착 후 대기/경화 분리의 근거로 사용하며, 대기시간과 보이드의 범용 수치 계수를 추정하지 않는다.

### 4.5 데이터셋 E — C-SAM 결함 검출과 단면 교차검사

**John S. Fitch (1992)**, *A Comparison of Acoustic and Infrared Inspection Techniques for Die Attach*, DEC Western Research Laboratory Technical Note TN-24, ITHERM 1992 발표용 preprint. https://ftp.zx.net.nz/pub/mirror/gatekeeper.dec.com/pub/DEC/WRL/technical-notes/WRL-TN-24.pdf

Fig.3–5(인쇄 pp.8–10)의 명목 1, 2, 3.5 mm 직경 인공 보이드와 acoustic/IR 이미지; §4.1에서 2/3.5 mm는 잘 보이고 1 mm는 약한 신호, 0.5 mm는 검출이 어려웠다고 보고한다. 경화 중 일부가 채워졌을 가능성도 있다. 이는 특정 검사 셋업의 검출 특성이지 최신 C-SAM 장비의 일반 분해능이 아니다. 실제 경화 후 각 보이드의 참면적과 면적 불확도, paired 원시 픽셀 데이터: **not found**. 이 자료의 용도는 작은 결함의 미검출 위험 및 인공 결함 phantom 설계 참고이다.

**Sayan Seal, Brandon Passmore, Brice McPherson (2018)**, *Evaluation of Low Cost, High Temperature Die and Substrate Attach Materials for Silicon Carbide (SiC) Power Modules*, IMAPS 51st International Symposium on Microelectronics, pp.000317 ff. https://imapsource.org/article/56603-evaluation-of-low-cost-high-temperature-die-and-substrate-attach-materials-for-silicon-carbide-sic-power-modules.pdf

Fig.4의 X-ray 및 Fig.5(a,b,c)의 C-SAM과 단면 대응; 초록은 die/substrate attach voiding <5%의 결과를 보고한다. **단, 이 실험은 고온 접합재 preform/reflow 공정으로, 액상 고분자 die attach의 압착 계수 검증에는 사용할 수 없다.** 검사 교차검증의 방법론 예시로만 사용한다. 시편별 면적 원시 표 및 계측 불확도: not found. 원문 이미지 화면 호출 실패.

### 4.6 표준·장비 불확도와 검사 관측 모델

| 자료 | 적용 범위·수치 및 제한 |
|---|---|
| US DoD/DLA, MIL-STD-883-2 w/Change 1 (2022-01-12), Method 2030.2 (2013-06-07), §§3.1,4.7,4.9,4.12 | 다이 접합 초음파 비파괴검사. 다이 경유 검사에서 직경 0.0254 mm 결함 검출 능력 목표, 구조에 따라 달성 불가할 수 있음. 자동 면적계산은 시각검사와 정확도 비교 필요. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf |
| ESA/ESCC 25200 issue 4 (2024-02), §§4.1,5.2–5.3,6.3,7.3, Annex I, Fig. IG | 플라스틱 봉지 소자의 SAM 검사, broad-band 중심주파수 10–150 MHz; 단순 진폭뿐 아니라 phase/polarity A-scan으로 결함 성격 확인. 이미지 해석 함정 및 장비 설정 기록. https://escies.org/escc-specs/published/25200.pdf |
| MIL-STD-883 Method 2012.11 | 방사선검사 방법. 재료·두께·투과율에 따라 X-ray 결함 영상의 해석 가능성 별도 확인. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf |
| NIST Technical Note 1297 §5 | 표준불확도와 공분산 합성 원칙. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |

예시 군용 기준(제품의 별도 규격이 우선): Method 2030.2 §4.12.1–4.12.4는 전체 의도 접합 면적의 보이드 합 >50%, 단일 결함 >15%, 단일 코너 결함 >10%, 사분면 자체 면적의 결함 >70%를 불허 조건으로 열거한다. ESCC 25200 §7.3 역시 해당 종류의 기준을 다룬다. 이 수치들은 검사 합부 기준이며 공정 물리모델의 정확도 허용 오차가 아니고, 고출력 die의 내부 허용 보이드율로 보편 적용할 수도 없다. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf ; https://escies.org/escc-specs/published/25200.pdf

**관측 모델(제안)**: C-SAM 깊이 gate에 따른 음향 불연속 마스크 M_SAM, X-ray 투영에서 정한 감쇠/contrast 마스크 M_X를 각각 만든다. 동일 위치의 단면에 의해 내부 기공과 박리/미젖음을 교차 확인한다. 전체 의도 접합 면적 ROI의 유효 픽셀수 N_ROI, 결함 마스크 픽셀 N_def이면

$$
\hat\phi=100\frac{N_{\rm def}}{N_{\rm ROI}}\quad[\%],
$$

균일 픽셀 면적일 때의 정의다. 서로 다른 크기의 픽셀이면 실제 면적으로 합산한다. 임계값에 따른 차이를 보려면 사전 정의한 두 임계값과 판정자 반복 측정을 포함한다. 해상도보다 작은 기포를 면적 0으로 간주하지 말고 검출 한계 이하로 처리한다. C-SAM에서 25.4 µm 직경 결함 검출 요구는 ±25.4 µm의 측정 불확도나 면적 정확도를 뜻하지 않는다. X-ray 투영은 깊이 위치와 3D 체적을 독립적으로 결정하지 못하며, SAM의 불연속 역시 곧 공기만을 뜻하는 것은 아니다. 근거: 위 MIL-STD-883 §3,4.7,4.12 및 ESCC 25200 §5.3,6.3; SEM과 X-ray의 비교 https://doi.org/10.1016/j.jmrt.2026.06.226 .

계측 불확도 예산(장비별 실제 수치는 시험으로 채울 것):

$$
u_h^2=u_{\rm scale}^2+u_{\rm repeat}^2+u_{\rm ref}^2+u_{\rm section}^2+u_{\rm operator}^2,
\qquad
u_\phi^2=u_{\rm pixel}^2+u_{\rm segmentation}^2+u_{\rm repeat}^2+u_{\rm registration}^2+u_{\rm reference}^2.
$$

u_h는 µm, u_φ는 percentage point(pp); 항들은 서로 독립인 근사이고 공분산이 있으면 추가. 현미경의 scale 교정, 연마/절단 손상, 기준면, 반복 측정, 결함 경계 segmentation 및 교차검사 기준 시편의 영향이 포함되어야 한다. NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty . 공개 자료에서 해당 다이 단면의 교정된 µm 불확도 및 X-ray/SAM 면적률의 pp 확장불확도를 함께 제공한 경우: **not found**. 논문의 ± 통계 산포, 장비 분해능, 픽셀 크기를 교정된 확장불확도로 바꿔 쓰지 않는다.

## 5. (e) 동결된 held-out 검증 사례 설계

### 5.1 검증 계약: V&V의 구분

ASME V&V 20-2009(R2021)은 특정 변수와 시험점에서 실제 실험 조건을 모델링하고, 수치·입력·측정의 불확도를 고려한 비교를 요구하는 틀을 제공한다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 이를 근거로 다음 세 가지를 분리한다.

- 코드 verification: 수식·단위·보존·수렴·n=1 극한을 테스트.
- Calibration: 별도 재료 시편에서 K,n,ρ 및 계측 보정을 결정.
- Validation: BLT나 void 관측을 보지 않고 모델과 계수를 고정한 뒤 독립 시편의 동일 관측량과 비교한다.

공개 논문의 표/그림을 이미 읽었기 때문에 그 관측 결과를 지금 미관측이라고 선언할 수 없다. 데이터셋 A–E는 공개 재현 및 벤치마크 후보이다. 엄격한 블라인드 holdout에 필요한 완전한 시편별 도포량·시간별 실제 하중/위치·온도·독립 물성·BLT/보이드 원시값 및 불확도를 한 번에 갖춘 공개 데이터셋: **not found**. 아래는 별도의 실험 담당자가 결과를 숨기고 실시하는 **전향적 held-out 시험 계획**이다. 이 연구에서 실제 시험을 수행하지 않았으며 합격했다고 주장하지 않는다.

### 5.2 사례 H1: 단일상 BLT, 독립 물성 기반 정량 검증

목적: 완전히 젖은 원형 압착 영역에서 power-law 수치 구현과 재료 기반 BLT 예측 검증. 원형 강체 Si/기판 쿠폰을 사용한다(실제 직사각형 생산 다이와 동등하다는 주장이 아님). 아래의 숫자는 본 보고서가 정한 **시험 설계값/예제 계산값**이며 양산 권장 범위나 실측값이 아니다. 독립 레올로지 범위의 출처는 Macurova(2015) 표 1, https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf .

| 입력 | 시험 계약 |
|---|---|
| 형상 | R=3.000 mm; 평행 원형 평판; 실측 반경/평탄도 저장; initial gap h0=150 µm |
| 도포 | 원형을 완전히 채울 충분한 V_d; 목표 초기 원통 체적 πR²h0=4.241 µL; 초기 기포 미검출 및 외부 배출 확인 |
| 재료 | Macurova의 새 접착제와 같은 계수라고 임시 가정한 계산 예 K=37.19 Pa·sⁿ, n=0.503. 실제 시험에는 결과를 보지 않고 해당 lot의 독립 레오미터 적합값으로 교체, 사전 등록. 동일 상용 재료의 확보 여부 not found. |
| 시간/온도 | t=0에서 첫 전면 접촉 상태로 초기화, 24°C 일정, 목표 0.020 N 하중을 2.000 s 유지. |
| 실제 입력 history | 측정 F(t)를 저장하고, 힘 램프/오버슈트/경계시각 포함. 예제는 이상적 계단 하중. 현실 시험에서는 관측 담당자가 BLT 출력 없이 입력 파형만 전달. |
| 출력 | 압착 종료 직전 wet BLT h(2.000 s) [µm] 및 가능하면 시간별 h(t); 경화하지 않은 상태를 별도 광학/변위 계측으로 확인. |
| 데이터 분리 | 재료 lot의 독립 레오미터 시편과 검증 접합 시편 분리; 장비·두께 교정은 별도 표준시편; 검증 접합 시편 10개를 새로 제작하는 설계안. |
| 고장 조건 | 힘 센서가 0.020 N을 신뢰성 있게 분해 못함, 가장자리 meniscus 힘이 무시 불가, 기포 발생, 유동곡선의 범위 밖이면 이 case invalid; 낮은 힘을 무조건 적용 가능한 장비 사양으로 주장하지 않음. |

예측 예시: 위 §2.3의 고정 반경 해석 업데이트로 이상적 계단 하중에서 h(2 s)≈140.862 µm. 초기 U≈5.186 µm/s, 벽 최대 전단률은 처음 약 2.758 s⁻¹, 마지막 약 2.434 s⁻¹. 계산된 R/h, 힘 및 전단률은 본 시험 설계값을 식에 대입한 결과이다. 벽 최대 전단률은 논문의 0.001–10 s⁻¹ 계측 상한 이내지만 중심부의 낮은 전단률 영역은 존재한다. 표면장력·meniscus가 실제 하중과 비교해 작다는 전제는 검증해야 한다. 출처(공식 및 입력 계수): https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://doi.org/10.1016/j.jnnfm.2005.08.007 . 실제 해당 조건의 BLT 참값 및 오차: **not found (실험 미실시)**.

코드 테스트를 위한 Newtonian 극한도 동일 조건에서 n=1,K=η를 넣고 §2.1 해석해와 비교한다. 하중을 2개의 1 s 또는 4개의 0.5 s로 나누어도 같은 상수 입력 해가 나와야 한다. 입력을 불연속적으로 바꿀 경우에는 변화점에서 step을 분할한다. 수치 일치 허용은 floating-point/단위 변환 테스트에서 별도로 정한다.

### 5.3 사례 H2: 포획/보이드율, 패턴만 바꾼 독립 검증

본 연구의 시험 설계값(실측 아님): 3×3 mm 다이, gap 목표 50 µm, 의도 접합 면적 9 mm²; 도포량 목표 0.450 µL(9 mm²×0.050 mm), 실제 질량 및 프로파일로 확인. 같은 lot·온도에서 단일 중앙 점과 테두리가 연결되는 패턴을 두 군으로 구성하되 도포량과 초기 재료 기포를 동등하게 관리한다. 무조건 후자에서 더 많은 기포가 관측된다고 전제하지 않는다. 패턴 효과의 물리적 개연성은 https://doi.org/10.1016/S0143-7496(00)00022-1 ; https://doi.org/10.1016/j.jmrt.2026.06.226 .

입력 이력 계약(장비가 지원하는 경우의 제안): 도포 및 첫 접촉의 3D 형상을 저장; t=0에서 접촉, 위치제어로 h0=100 µm→50 µm까지 1 s 선형 하강, t=1–3 s stand-off 유지, 이후 헤드 이탈. 실제 z(t), F(t), 온도(24°C 설계), 압력, 외기, 초기 air fraction을 저장. 목표 높이에서 재료 부족/유출 발생 여부를 모델이 자체 보고한다. 같은 기준으로 경화 전 검사 가능하면 wet, 지정된 경화 프로파일을 사용한 뒤에는 cured로 분리한다. 경화 프로파일은 사용한 실제 재료의 검증된 recipe가 확보되기 전에는 not found이며 임의의 다른 제품 TDS를 전용하지 않는다.

사전 고정 출력: trapped gas mask, C-SAM gate별 불연속 면적률과 X-ray projected area 각각 [%], 최대 단일 void [%], 중앙/가장자리 위치, BLT [µm], 미접합 면적 [%]. 마스크의 분모 A_int=9 mm², 양 모드의 실제 ROI 등록. 중간 영상에서 액체 연결성이 보이는 투명 surrogate 실험은 기하/기포 포획 보정에 쓸 수 있으나 실제 금속/Si의 표면조건 재현 여부를 별도 점검한다. 독립 확인군은 각 패턴 10개(설계안, 표본 수는 독립 분산/검정력 계획으로 조정 가능)를 무작위 순서로 제작한다. 계수 보정과 검사 임계값 결정에 쓰지 않은 시편만 포함한다. 원시 영상/단면과 입력 파형의 결과는 **not found (시험 미실시)**.

### 5.4 결과 보기 전 허용 오차 확정 방법

비교량 y_i는 시편 i의 동일 단계·동일 측정량. 예측 s_i, 측정 d_i, 잔차 e_i=s_i−d_i.

$$
MAE=\frac1N\sum_i|e_i|,\quad
RMSE=\sqrt{\frac1N\sum_i e_i^2},\quad
bias=\frac1N\sum_i e_i.
$$

N은 독립 검증 시편 수. BLT는 µm, 면적률은 pp(예: 예측 4%, 관측 3%이면 +1 pp)로 보고한다. 상대오차 %는 작은 보이드율에서 불안정하므로 주 지표로 삼지 않는다. 같은 시편 여러 측정점은 별도 독립 N으로 계산하지 않는다. 이는 본 연구의 metric 정의이다.

독립 입력이라 가정하면 e의 표준불확도는

$$
u_e=\sqrt{u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2},\quad U_e=k_{\rm cov}u_e .
$$

u_input은 K,n 공분산·V·F(t)·치수·온도 오차를 예측치로 전파한 값이고, u_num은 step/격자 수렴을 평가한 값이다. k_cov는 coverage factor로 사전 선택하며 분포/자유도 근거를 기록한다. 단순 k=2가 항상 정확한 95%라는 의미는 아니다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

허용폭 δ_h, δ_void는 **사용 목적과 제품 규격을 기반으로 독립적으로 결정**한다. 예를 들어 공정 창 BLT 10–50 µm, 보이드 5% 이하를 출처 C처럼 가진 제품이라면, 팀이 시뮬레이션의 레시피 선택 오류 허용 예산을 BLT 5 µm, 보이드 1 pp로 할당하는 안을 검토할 수 있다. 이 5 µm/1 pp는 본 보고서의 제안이지 표준 권고, 실험 결과, 기존 시스템 확정값이 아니다. 출처의 실제 제품 창: https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf .

권장 동결 판정: 각 핵심 조건에서 |e|+U_e≤δ면 통과, |e|−U_e>δ면 실패, 중간이면 inconclusive. 검증 목적에 따라 사전 합의한 평균/최대/RMSE 판정 및 동시검정 방법을 별도로 명시. 제품 허용폭에 대한 검사용 guard band와 물리모델 허용폭을 분리한다. 불확도가 허용폭보다 크면 허용폭을 늘리는 대신 더 정확한 계측 또는 목적 조정으로 해결한다. 이 판정식은 ASME/NIST가 특정 허용폭을 정했다는 뜻이 아닌 보수적 내부 제안이다.

동결 기록에는 hypothesis, geometry, recipe history, material coefficients + covariance, data split IDs, thresholds, model version, code hash, input file hash, blind predictions hash, expected observable, uncertainty budget, exclusions/invalid rules를 포함한다. 결과 공개 후 계수나 허용폭을 바꾸면 해당 시편은 개발/보정 자료로 이동하고 새로운 holdout을 만든다.

### 5.5 기존 공개 데이터를 활용한 후속 검증 우선순위

| 후보 | 할 수 있는 일 | 할 수 없는 일 |
|---|---|---|
| A: Macurova Fig.14–16 | 저하중에서 BLT 수준/시간 경향 재현 및 고하중 실패 재현. 물성은 Table 1. | 실측 F(t) 없이 정량 합격 판정, wet BLT를 cured BLT와 직접 비교. |
| B: Abdelwahab Table 3–6 | 부착과 경화의 별도 상태, 압력 비교의 BLT 및 보이드 범주 확인. | 보고된 ≤ 수치를 정확한 관측값으로 회귀, 힘 이력·장비 불확도 없는 모델 정확도 인증. |
| C: Quattrocchio & Stadler p.17 | 입력 상대 수준별 BLT/void/fillet/perimeter coverage 동시 변화. | 물리 단위의 힘·시간·도포량 없이 절대 예측 검증. |
| D: Capili Table I/Fig.5 | 대기시간의 영향 확인. | 면적률 원시 데이터 없이 가스 발생 계수 추정. |
| E: Fitch Fig.3–5 / Seal Fig.5 | SAM 검출한계·영상/단면 교차 확인 설계. | 명목 인공 결함을 실제 기포 참면적으로 간주하거나 preform 결과를 액상 접착제 계수로 전이. |

출처: https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://doi.org/10.1016/j.jmrt.2026.06.226 ; https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf ; https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf ; https://ftp.zx.net.nz/pub/mirror/gatekeeper.dec.com/pub/DEC/WRL/technical-notes/WRL-TN-24.pdf ; https://imapsource.org/article/56603-evaluation-of-low-cost-high-temperature-die-and-substrate-attach-materials-for-silicon-carbide-sic-power-modules.pdf .

## 6. 참고문헌 및 연구 한계

### 6.1 원자료 목록 및 접근 수준

| 구분 | 서지 및 URL | 접근 수준 |
|---|---|---|
| R1 | Katerina Macurova (2015), Montanuniversitaet Leoben doctoral thesis, *Simulation of the packaging process of embedded components in printed circuit boards*. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf | PDF 본문/표 텍스트 열람, 원본 그림 화면 호출 실패. |
| R2 | Engmann, Servais & Burbidge (2005), J. Non-Newtonian Fluid Mech. 132, 1–27. https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://www.sciencedirect.com/science/article/pii/S0377025705001977 | 초록/절 요약, 전문 전체 열람 아님. |
| R3 | Dienes & Klemm (1946), J. Appl. Phys. 17, 458–471. https://doi.org/10.1063/1.1707739 | 서지 및 R1의 인용 확인; 원문 전문 not found. |
| R4 | Babič (2001), Int. J. Adhesion and Adhesives 21, 11–15. https://doi.org/10.1016/S0143-7496(00)00022-1 ; https://www.sciencedirect.com/science/article/pii/S0143749600000221 | 출판사 초록/본문 일부. |
| R5 | Huh & Scriven (1971), J. Colloid Interface Sci. 35, 85–101. https://doi.org/10.1016/0021-9797(71)90188-3 | 출판사 초록. |
| R6 | Bergamasco et al. (2014), Int. J. Adhesion and Adhesives 52, 26–30. https://doi.org/10.1016/j.ijadhadh.2014.03.010 | 초록, 전문 물성표 not found. |
| R7 | Abdelwahab, Horne, Farmani, van Zeijl, Kuipers, Fan & Zhang (2026), J. Mater. Res. Technol. 43, 2810–2824. https://doi.org/10.1016/j.jmrt.2026.06.226 ; https://repository.tudelft.nl/record/uuid%3Aae8b236c-e667-451e-96c8-ea0697397920 | 저자/본문·표 발췌 검색 확인, 직접 원문 열람 차단. |
| R8 | Quattrocchio & Stadler (2024), IMAPS 20th Device Packaging Conference. https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf | 공개 학회 PDF 텍스트/표. 그림 화면 실패. |
| R9 | Capili (2019), IRJAES 4(4), 162–164. https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf | PDF 본문; 원 그림·Table I 화면 미확보. |
| R10 | Fitch (1992), DEC WRL TN-24 / ITHERM preprint. https://ftp.zx.net.nz/pub/mirror/gatekeeper.dec.com/pub/DEC/WRL/technical-notes/WRL-TN-24.pdf | PDF 본문, 이미지 화면 실패. |
| R11 | Seal, Passmore & McPherson (2018), IMAPS 51st Int. Symposium on Microelectronics. https://imapsource.org/article/56603-evaluation-of-low-cost-high-temperature-die-and-substrate-attach-materials-for-silicon-carbide-sic-power-modules.pdf | PDF 본문, 이미지 화면 실패, 비고분자 접합 예시. |
| R12 | Lewis & Babiarz (1999), Nepcon West, Asymtek/Nordson. https://citeseerx.ist.psu.edu/document?doi=99cc9e31def3e0d9184f5520d787b48179714969&repid=rep1&type=pdf | PDF 본문, 업체 경험. |
| T1 | Henkel 8390A (2014) TDS. https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-8390A-en_GL.pdf | PDF 텍스트, 제조사 대표 물성. |
| T2 | Henkel 2025DSI (2014) TDS. https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-2025DSI-en_GL.pdf | PDF 텍스트, 제조사 대표 물성. |
| S1 | MIL-STD-883-2 w/Change 1, 2022, Methods 2030.2, 2012.11. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf | 공개 표준 텍스트. 계약에 적용할 현행 판은 별도 확인. |
| S2 | ESCC 25200 Issue 4, February 2024. https://escies.org/escc-specs/published/25200.pdf | 공개 표준 텍스트. |
| S3 | ISO 3219-2:2021. https://www.iso.org/standard/76033.html | ISO 공개 범위/초록. |
| S4 | ISO 6721-10:2025 (2015판 대체). https://www.iso.org/standard/84510.html ; https://www.iso.org/standard/62159.html | ISO 공개 범위/초록. |
| S5 | ASTM D2196-20R26. https://store.astm.org/standards/d2196 | ASTM 공개 범위. |
| S6 | ASTM D1475-13(2025). https://store.astm.org/standards/d1475 | ASTM 공개 범위. |
| S7 | ASTM E4-24. https://store.astm.org/e0004-24.html | ASTM 공개 범위. |
| S8 | NIST Technical Note 1297, §5. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty | 공식 공개 불확도 지침. |
| S9 | ASME V&V 20-2009(R2021). https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer | 공식 공개 범위/설명. |

### 6.2 확립/관행/미해결의 경계 및 이번 조사 한계

확립: 이상적인 squeeze flow 해석식과 분모가 명확한 결함 면적률, 표준 검사 절차의 정의. 특정 연구에서 관측된 힘/시간별 BLT, 레오미터 계수 및 결함 면적의 보고값은 해당 조건에서의 실측 근거로만 다룬다. 관행: 제조사 권장 BLT, 도포 패턴, 필렛 기준 및 산업 공정창은 제품별 선택. 미해결: 포획과 경화 생성·박리의 기여 분리, 고하중의 불일치 원인 정량분해 및 보이드율의 보편 계수. 근거: https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://doi.org/10.1016/j.jmrt.2026.06.226 ; https://escies.org/escc-specs/published/25200.pdf .

웹 도구에서 여러 공개 PDF의 screenshot 요청이 cache miss/internal error로 실패하였다. PDF 본문과 인덱스의 표에 있는 사실만 기록했으며 원본 그림을 실제로 보았거나 픽셀을 디지타이징했다고 주장하지 않는다. R7의 전문 직접 접근이 제한되었으므로 원문 세부 계측법과 통계 정의에 대해서는 추가 원문 확인이 필요하다. ISO/ASTM/ASME의 유료 전문을 보았다고 주장하지 않는다. 이번 보고서에서 새로 선택한 격자 모델, 시험 설계값, δ 예시, 상태 계약은 연구 제안이며 실제 구현/독립 시험은 하지 않았다. 실제 접착제 품명 및 완전한 recipe가 지정되지 않아 공개 문헌 재료를 임의로 현장 제품에 배정하지 않았다.

**따라서 연구 라이브러리 등록 권고는 BLT 물리식 conditional-ready, 재료 계수 특정 실험에 한정, void 예측 unvalidated이다.** 보이드율을 실제로 측정하기 전까지 0%라는 기본값 또는 양산 수율/불량률로의 자동 매핑을 금지한다.

## 7. 최종 권고–출처 매핑표

| ID | 권고 | 판정/필요 검증 | 근거 출처 URL |
|---|---|---|---|
| S114-R01 | 도포량·초기 패턴·레올로지·실제 힘과 위치 이력을 SI 단위로 수집 | 채택; 도포 장비 교정, 실제 lot 필요 | https://citeseerx.ist.psu.edu/document?doi=99cc9e31def3e0d9184f5520d787b48179714969&repid=rep1&type=pdf ; https://store.astm.org/standards/d1475 ; https://store.astm.org/e0004-24.html ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| S114-R02 | Newtonian Stefan 고정 면적 및 Dienes 유한 체적 해석 업데이트를 수식 검증 기준으로 채택 | 확립 가정 내 채택 | https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://doi.org/10.1063/1.1707739 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| S114-R03 | Power-law 압착을 별도 물성 K,n 쌍으로 확장 | 조건부; 레오미터 전단률/온도/aging 범위 필요 | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://www.iso.org/standard/76033.html ; https://store.astm.org/standards/d2196 |
| S114-R04 | 원형 등가 모델의 충전 전후 경계 및 유출 체적 분리; 다이 형상 보정 별도 | 조건부; 직사각형 모서리, 다점 패턴 검증 | https://doi.org/10.1016/S0143-7496(00)00022-1 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| S114-R05 | 고하중·관성·접촉선·입자/거칠기·경화 guard 및 invalid flag | 필수; 보편 cut-off not found | https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://doi.org/10.1016/0021-9797(71)90188-3 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| S114-R06 | 항복/요변성은 필요할 때만 독립 측정으로 추가 | 보류/재료별; 독립 계수 not found | https://doi.org/10.1016/j.ijadhadh.2014.03.010 ; https://store.astm.org/standards/d2196 ; https://www.iso.org/standard/84510.html |
| S114-R07 | 공기 연결성/포켓 상태를 BLT와 분리하고 미검증 void는 null | 제안; 보이드 계수 및 포획 검증 필요 | https://doi.org/10.1016/j.jmrt.2026.06.226 ; https://doi.org/10.1016/S0143-7496(00)00022-1 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| S114-R08 | wet BLT와 cured BLT 분리, 대기·경화 및 체적 수축 독립 기록 | 채택; 대상 lot 경화 파라미터 not found | https://doi.org/10.1016/j.jmrt.2026.06.226 ; https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf ; https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-8390A-en_GL.pdf |
| S114-R09 | 공초점/단면 BLT 및 X-ray/C-SAM을 구분하고 동일 ROI의 마스크 교차검사 | 채택; 원시 이미지 및 불확도 필요 | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf ; https://escies.org/escc-specs/published/25200.pdf ; https://doi.org/10.1016/j.jmrt.2026.06.226 |
| S114-R10 | 제품별 BLT·void·fillet 기준을 설정; 산업 발표/군용 기준을 모델 허용오차로 전용하지 않음 | 채택; 제품 요구사항 확인 필요 | https://imapsource.org/article/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications/attachment/263371.pdf ; https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-2025DSI-en_GL.pdf ; https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf |
| S114-R11 | H1의 해석 예측 및 별도 시편 BLT 검증, H2의 패턴별 보이드 검증 | 제안; 실험 미실시, 공개 완전 holdout not found | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://doi.org/10.1016/j.jmrt.2026.06.226 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| S114-R12 | 계측·입력·수치 불확도 합성, 허용폭 사전 등록, 결과 공개 전 예측 동결 | 채택할 검증 절차; 허용폭은 용도별 독립 결정 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
