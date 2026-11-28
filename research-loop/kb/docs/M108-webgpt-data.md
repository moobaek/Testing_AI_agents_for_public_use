---
id: M108-webgpt-data
question_id: M108
domain: manufacturing-processes
source: webgpt-data
title: 전극 코팅의 건조 부하와 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ELECTRODE_COATING 행의 공정 모델·실측 연결 한계
---
# M108 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M108 심화 조사 — 전극 코팅 1 m당 용매 제거량: 재사용 가능한 공개 증거와 검증 벤치마크

- 조사일: 2026-11-29.
- 범위: 습식 전극 코팅 직후부터 1차 건조기 출구까지. 수계 흑연 음극과 NMP계 양극은 독립 레시피로 취급한다. 배터리 조립 후 전해액 건조, 캘린더링, 2차 진공 건조, 무용매 건식 전극은 제외한다.
- 기존 조사본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M108/webgpt.md (master, 읽은 blob SHA 74d81d1c59a2f933c31b801803c1442de345365d). 기존 본문에서 이미 정리한 Kumberg, Bryntesen, Román-Ramírez, Mohacsi, von Horstig 등의 일반 이론과 실험은 필요한 비교 기준으로만 사용하고, 이번에는 추가 공개 보충자료, 접근 조건, 직접 관측량, 데이터 결손과 수치 검증 도구를 중점적으로 찾았다.
- 방법: 일반 웹 검색(전극 건조 중량곡선, TGA, ultrasound, NIR, Zenodo, Figshare, ARTISTIC, 공개 수치해석 코드), 출판사·기관 저장소·데이터 등록 페이지 조회. 일부 출판사 페이지는 403, Zenodo는 429, Figshare 공유 링크는 403, 일부 PDF 페이지 이미지는 캐시 오류. Altvater 논문의 Table 1/Fig. 3–4는 PDF 페이지 이미지까지 확인했다. 두 대용량 ZIP과 Figshare의 내부 원시 파일은 다운로드·실행하지 않았으며 원시 행 수와 변수별 실측 불확도를 확인하지 못한 항목을 명시한다. 이 연구 자체에서 모델을 적합하거나 독립 실험을 실행하지 않았다.
- 표시: **확립**은 보존식 또는 명시된 실험에서 직접 얻은 결과, **통상 실무**는 계측·검증 절차, **조건부/논쟁**은 장비·레시피·가정 의존, **제안**은 TAKT에 적용할 연구 설계, **not found**는 이번 조사 범위에서 해당 수준의 증거를 못 찾음이다. 공개 접근, 재사용 허가, 측정 원시자료, 독립 검증을 각각 별도 속성으로 관리한다.

## 0. 결론 — 공개 데이터가 바꾸는 우선순위

**항률–감률 2구간 축약식은 구현하되, 검증은 ① 보존·수치해법, ② 정지 쿠폰의 용매량–온도 동시 측정, ③ 실제 이동 웹의 입·출구, ④ 동일 운전 이력의 축방향 잔류성분 정량 순서로 분리해야 한다.** 현재 공개 근거는 ①–③의 부분적인 시험 후보를 제공한다. 동일한 실제 이동 웹의 여러 건조기 위치에서 직접 측정한 잔류 NMP/물의 수치 테이블, 실측 입력 이력, 불확도 및 독립 실행 단위가 모두 갖춰진 데이터셋은 **not found**. 기존 보고서의 공백을 이번 조사에서도 메우지 못했다.

이번에 새로 확인한 주요 자원은 다음이다.

| 자원 | 재사용 우선순위 | 핵심 이유 |
|---|---|---|
| Kukay 등(2024), 물/NMP 양극 중량곡선 및 전달계수 표 | 높음 — 계수 재현 | 동일 연구 내 두 용매 및 두 wet gap을 비교할 수 있음. 독립 계수 계측은 아님. https://doi.org/10.1002/batt.202400113 |
| Altvater 등(2022 온라인/2023 권호), NIR+대류 중량·온도곡선 | 높음 — 열원 전환 도전 사례 | 실측 질량·온도와 전력 입력을 비교하는 8개 조건. https://doi.org/10.1002/ente.202200785 |
| Zhang 등(2021, 2022), TGA·초음파 | 높음 — 건조단계와 잔류량의 구별 | TGA 실측과 대리 센서의 관계를 평가할 수 있음. https://doi.org/10.1021/acsami.1c10472 ; https://doi.org/10.1021/acsami.1c22150 |
| Burger(2024), Zenodo 2개 보충자료 | 높음 — 별도 품질 판정 | 합계 1,110.0 MB(등록 표시값 합산); 조성/프라이머에 따른 품질 한계 자료. 원시 용매량 프로파일 존재 여부 not found. https://zenodo.org/records/10893349 ; https://zenodo.org/records/13880280 |
| Joo 등(2026), 다구역 모델 figure-data | 중간 — 수치 재현 후보 | 모델 전환·다구역 경계 비교; 파일 접근 실패로 실측/계산 시리즈 분리 미확인. https://doi.org/10.1016/j.tsep.2026.104649 ; https://figshare.com/s/b90160105fa7a6e92328 |
| FiPy / ARTISTIC | 높음(수치 검증) / 제한적(미세구조) | 전자는 독립 PDE 비교 도구, 후자는 질량 제거 정답 대신 구조 변화 보조 검증. https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html ; https://www.erc-artistic.eu/computational-portal |

핵심 판단: 데이터를 공개한다는 설명 자체는 원시값이 실제로 내려받아지는지, 그리고 상용/배포에 허용되는지 보장하지 않는다. 또한 미세구조 계산 결과와 실측 용매 잔량은 서로 대체할 수 없다. 위 분류는 본 조사에서 제안한 도입 우선순위이지 데이터 정확도의 순위가 아니다.

## 1. (a) 공개 자료를 같은 물리량으로 비교하기 위한 최소 계측 계약

### 1.1 공정과 측정 분모

[확립/정의] 한 코팅면에 대해 집전체를 제외한 습윤 면적질량 $m_w$ [kg wet coating/m² coated face], 비휘발 고형물 면적질량 $m_d$ [kg dry solids/m² coated face], 고형분 질량분율 $f_s$ [kg dry solids/kg wet slurry]라 하면, 단일 주요 용매 및 고형물 보존 가정에서

$$m_d=f_s m_w,\qquad s_0=m_w-m_d,\qquad X=s/m_d.$$

$s(t)$ [kg solvent/m² coated face]는 남은 용매, $X$ [kg solvent/kg dry solids]는 건량 기준 부하이다. $s$는 집전체 포함 중량이 아니다. $b_i$ [m]는 i번째 코팅면의 실제 도포 폭이다.

$$r(x)=1000\sum_i b_i s_i(x)\quad[\mathrm{g\ solvent/m\ web}],$$
$$R_m=1000\sum_i b_i(s_{i,0}-s_{i,out})\quad[\mathrm{g\ removed/m\ web}].$$

속도가 일정할 때 체류시간 $t=x/v$; 일반적으로 $x(t)=\int_0^t v(\tau)d\tau$, $v$ [m/s]는 실제 웹 속도. $v=0$이어도 위치만 고정될 뿐 건조 시간은 진행한다. 단면/양면, 비도포 여백, 코팅 중단 구간은 면적에 반영한다. 산식은 질량보존과 단위 환산에서 직접 유도하였다. 데이터 원형: Altvater 등, Eq. (5)와 실험 기하; Román-Ramírez 등의 wet/dry 센서 기록.
https://doi.org/10.1002/ente.202200785
https://doi.org/10.1016/j.dib.2021.107720

### 1.2 재현에 필요한 입력 채널과 계측 근거

| 측정 채널 | 요구하는 원자료/단위 | 검증 시 주의 및 출처 |
|---|---|---|
| 습윤 도포량 | $(M_{\mathrm{wet+foil}}-M_{\mathrm{foil}})/A$ [kg/m²]; 쿠폰 면적 A [m²], 타레 질량 kg, 또는 인라인 센서 실측 | 건조 시작 전 질량인지, 측정 중 증발 여부 및 집전체 차감 확인. Román-Ramírez(2022), https://pmc.ncbi.nlm.nih.gov/articles/PMC8703052/ |
| 건조 고형분 | 독립 고형분 분석, 건조 쿠폰 질량, 조성 및 바인더/첨가제의 비휘발성 확인 | 단순 항량을 잔류 성분 0이라고 가정하면 꼬리 부분이 왜곡된다. Zhang(2021), https://doi.org/10.1021/acsami.1c10472 |
| 실제 웹 속도·거리 | 엔코더 거리 m와 시간 s, 정지 및 슬립 플래그, 각 건조 구역 시작/끝 좌표 | 코터·입구·출구 센서를 같은 소재 좌표로 연결. 파일럿 자료: https://doi.org/10.1016/j.dib.2021.107720 ; https://doi.org/10.1002/batt.202500845 |
| 공기·필름 온도 | 구역별 공급/배기 온도와 필름 온도 K, 각각 센서 위치, 시간응답 및 교정 정보 | 필름 온도는 열전대 또는 교정된 IR; 공기 설정온도와 다르다. Altvater(2022/2023), https://publikationen.bibliothek.kit.edu/1000151288/149413857 |
| 공기 유속 및 유량 | 노즐 국소 유속 $u$ [m/s], 덕트 유량 $Q=\int_A u_n dA$ [m³/s], 공급·재순환·배기 구분 | 풍속 측정 면적과 노즐 거리, 팬 설정을 함께 기록. ISO 3966:2025 공개 적용 범위: https://www.iso.org/standard/86000.html ; von Horstig(2026), https://doi.org/10.1002/batt.202500845 |
| 용매 기상 농도 | 물의 노점/습도 및 전체 압력, NMP는 용매별로 교정된 분석값, 분압 Pa 또는 몰분율 | RH만으로 NMP 분압을 대체하지 않음. 재순환·배기의 기상 경계 필요. https://doi.org/10.1002/batt.202500845 |
| 실제 유틸리티 | 전력 W, 시간 s, IR 전력과 실제 흡수열, 히터·팬·회수 장치 별도 계량 | NIR 전기 입력은 필름 흡수열과 같지 않다. Altvater Table 1: https://doi.org/10.1002/ente.202200785 |
| 잔류 성분 | 물은 KF, NMP는 매트릭스 검증 GC-FID/GC-MS; 보조 중량/TGA | ppm의 분모(건조 코팅/습윤 코팅/foil 포함)를 기록. TGA는 전체 휘발 질량이며 용매별 정량이 자동 성립하지 않음. https://store.astm.org/e0203-24.html ; https://www.agilent.com/cs/library/applications/an-residual-nmp-lithium-ion-battery-electrodes-5994-7677en-agilent.pdf |

[제안] 모든 원자료의 입력/출력을 하나의 표에 억지로 합치지 않고, run_id, recipe_id, coating_side, material_coordinate, time_s, x_m, instrument_id를 키로 관측값과 입력 이력을 연결한다. 실측과 설정값, 모델 계산값은 서로 다른 열로 분리한다. 구역마다 Q의 기준 상태(실제 온도·압력 또는 표준상태), 바람의 위치(노즐/덕트/표면)를 기록한다. 센서의 유효 폭, 웹 전체 폭과 실제 코팅 폭도 구분한다.

## 2. (b) 최소 모델과 독립적인 수치 검증

### 2.1 항률과 감률의 연결

[확립/조건부] 보존식 $ds/dt=-J$에서 $J$ [kg solvent/(m² s)]는 코팅에서 기체로 향하는 순질량유속. 외부 열·물질전달이 지배하고 경계가 일정한 기간에는 거의 일정한 건조율이 가능하며, 내부 전달저항이 중요해지면 감률이 관찰된다. Altvater 등의 중량·온도 실측, Kumberg 등의 두께 의존 모델 비교, Bryntesen 등의 NMP 항률/감률 실험을 근거로 한다.
https://doi.org/10.1002/ente.202200785
https://doi.org/10.1002/ente.202100013
https://doi.org/10.3390/batteries9020096

[제안] 단순한 희석 기상 경계에서

$$J_c=k_g[C^*-C_\infty]_+,\quad C^*=M_s a_s p_{\rm sat}(T_f)/(RT_f),\quad C_\infty=M_s p_s/(RT_a).$$

$k_g$ [m/s]는 기상 물질전달계수, $C^*,C_\infty$ [kg/m³ gas]는 표면 평형 및 벌크 농도, $M_s$ [kg/mol]는 용매 몰질량, $a_s$ 무차원 활동도, $R$ [J/(mol K)]는 기체상수, $p_s,p_{\rm sat}$ [Pa], $T_f,T_a$ [K]. $[z]_+=\max(0,z)$는 단방향 증발 가정이며 응축/재흡착 상태에는 적용하지 않는다. 큰 온도차의 경우 기상 농도 평가에 동일한 경계층 온도를 사용하고, 비희석 영역에는 적절한 Stefan 보정이 필요하다. 원문에 있는 몰분율 로그 구동력은 Altvater Eq. (3) 참조. 
https://publikationen.bibliothek.kit.edu/1000151288/149413857

기본 감률의 형태:

$$
J=J_c \begin{cases}
1 & s\ge s_c\\
(s-s_e)/(s_c-s_e)&s_e<s<s_c\\
0&s\le s_e
\end{cases},\qquad s_c>s_e\ge0.
$$

$s_c,s_e$ [kg/m²]는 전이 및 평형 용매량. 일정 경계에서 $k_{\rm FR}=J_c/(s_c-s_e)$ [1/s]이고 $s-s_e$는 지수적으로 감소한다. 이것은 실험적으로 보편화된 전극 고유 확산계수식이 아니라 경험적 모델이다. 동일 두께·조성 범위에서 적합하고 다른 두께에 대해 독립 검증한다.

물리 모델 승격 후보는 내부 건조층을 별도 저항으로 두는 $J=(C^*-C_\infty)/(1/k_g+\ell_d/D_{\rm eff})$; $\ell_d$ [m] 등가 건조층 두께, $D_{\rm eff}$ [m²/s] 내부 기상 유효확산계수. 별도 평형 경계가 필요하다. 단일 확산 PDE와의 비교도 가능하다.

$$\partial_t c=\partial_z(D_{\rm int}\partial_z c),\quad j_z=-D_{\rm int}\partial_z c.$$

$c$ [kg solvent/m³ film], $D_{\rm int}$ [m²/s], $z$ [m], $j_z$ [kg/(m² s)]. 집전체 무유속/노출면 흡수 경계가 대표적인 수치 검증 문제이다. 실제 슬러리 수축과 농도 의존성이 중요한 경우 상수 D 문제의 정확해는 구현 검증일 뿐이다. MDF 원문 및 일반 확산 검증 도구:
https://doi.org/10.1002/ente.202100013
https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html

### 2.2 유틸리티 연결과 수치 보존

[제안] 집중 열용량 $C_A$ [J/(m² K)]의 필름 열수지는

$$C_A\,dT_f/dt=h(T_a-T_f)+q''_{\rm bottom}+q''_{\rm IR,abs}-J\Delta h_{\rm vap}.$$

$h$ [W/(m² K)], $q''$ [W/m²], $\Delta h_{\rm vap}$ [J/kg]. $q''_{\rm IR,abs}$를 전기 입력 $p''_{\rm IR,el}$과 구분한다. 전력계 기반 단위 길이당 에너지는 $E_m=\int P_{\rm meter}dt/\int vdt$ [J/m], 용매 제거당 에너지는 $\int P_{\rm meter}dt/\Delta M_s$ [J/kg solvent]; 생산 길이 또는 제거량이 0이면 해당 비율 NA. 배기 기상 질량수지에 증발질량을 정확히 한 번 추가한다. 원문 열·증발 엔탈피 관계: Altvater Eq. (1)–(3) 및 파일럿 공기 모델.
https://doi.org/10.1002/ente.202200785
https://doi.org/10.1002/batt.202500845

### 2.3 공개 계산 벤치마크: FiPy

Guyer, Wheeler, Warren (2009), FiPy: PDEs in Python, NIST 등록 논문. NIST의 Python 유한체적법 도구이며, 아래 공개 1D 예제에는 상수/가변 확산계수, 가변 경계, 명시/암시 적분 및 정확해 비교가 있다.
https://www.nist.gov/publications/fipy-pdes-python
https://www.nist.gov/programs-projects/fipy
https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html
https://github.com/usnistgov/fipy/blob/master/examples/diffusion/mesh1D.py

| 항목 | 확인 및 활용 |
|---|---|
| 입수 | GitHub 저장소를 고정 버전으로 내려받고 예제 루트에서 python examples/diffusion/mesh1D.py 실행; 버전 및 SciPy 등 의존성을 고정. |
| 라이선스 | NIST Terms of Use: 미국 내 공공영역, 기타 관할에서 NIST가 갖는 권리에 대해서도 고지 및 면책을 유지하는 조건으로 무상 이용·수정·배포 허용. https://pages.nist.gov/fipy/en/Newton_iterations/LICENSE.html ; https://www.ctcms.nist.gov/~wd15/fipy/documentation/design.html |
| 크기 | 확인한 코드 파일 872 lines, 26.9 KB; 예제 1D 격자 50점. 저장소 전체 고정 버전 용량 not found. |
| 정답 | 반무한 고정경계 확산에서 $\phi=1-\operatorname{erf}(z/(2\sqrt{Dt}))$; 예제에서 명시 적분의 시간스텝 조건 $\Delta t\le\Delta z^2/(2D)$, allclose 절대오차 인자 7e-4를 사용. $\phi$는 정규화 값, 이 수치를 용매 g/m 허용오차로 가져오지 않는다. |
| 검증 가능 | 확산 연산자, 질량수지 구현, 공간·시간 수렴, 구역 경계 변경에 대한 적분기 회귀시험. |
| 검증 불가/결손 | 실제 전극 D, 활동도, 수축, 최종 ppm, 장비 풍량, 제품 성능. 반무한 근사와 유한막의 경계가 다르면 정확해를 그대로 사용하지 않는다. 재현 실행 및 버전별 결함 조사 not found. |

### 2.4 본 프로젝트용 합성 테스트 인스턴스(실측 아님)

수학적으로 정확한 단위시험 1개를 새로 정의한다. 실제 계수를 제시하는 목적은 아니다.

- $b=0.20$ m 단면, $s_0=0.100,\ s_c=0.040,\ s_e=0.005$ kg/m², $J_c=0.002$ kg/(m² s) 일정. $v=0.05$ m/s, 총 시간 40 s, 거리 2 m.
- 항률은 30 s까지; 다음 10 s는 감률. 정답:
$$s(40)=0.005+0.035\exp[-(0.002/0.035)10]\quad \mathrm{kg/m^2}.$$
$$r(2)=200s(40)\quad\mathrm{g/m},\qquad R_m=20-r(2)\quad\mathrm{g/m}.$$
- 한 번에 40 s를 계산하는 경우와 1 s씩 40회, 경계에서 30+10 s, 저장·복원 후 재실행이 같은 결과를 내는지 비교. 수치 단위시험 허용오차 예시 $10^{-8}$ kg/m²(본 보고서 선택, 제품 합격규격 아님). 열·공기 결합을 켠 경우에는 고정 $J_c$의 정확해 대신 시간스텝 수렴성을 사용한다.
- 웹 정지, 미도포 폭 0, 두 면, $J_c=0$, $s=s_e$ 경계도 별도 인스턴스로 시험한다. 이 테스트의 성공은 실제 계수나 제품 물리 검증을 의미하지 않는다.

수학적 구조는 기존 M108 항률/감률의 해와 FiPy의 코드 검증 관행을 참조한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M108/webgpt.md ; https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html

## 3. (c) 기존 조사에 추가하는 실험 계수 및 유효 범위

### 3.1 Kukay 등(2024): 물/NMP 양극의 전달계수 비교

Alexander J. Kukay, Georgios Polyzos, Emily G. Bott, Anton Ievlev, Runming Tao, Jaswinder K. Sharma, Jianlin Li, Mechanical and Electrochemical Implications of Drying Temperature on Lithium-Ion Battery Electrodes, Batteries & Supercaps 7(7), e202400113, 2024.
https://doi.org/10.1002/batt.202400113
https://impact.ornl.gov/en/publications/mechanical-and-electrochemical-implications-of-drying-temperature/
https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/batt.202400113

[확립: 논문 보고값] Table 1에 DI water와 NMP 기반 양극의 열·물질전달계수 및 증발량이 있다. wet gap은 코팅기 간격으로 실제 습윤막 두께와 동일하다고 단정하지 않는다. 아래는 표에서 확인한 열전달계수와 속도 차원의 물질전달계수 열을 SI 환산한 발췌이다. 총 증발속도 mg/s는 샘플 전체 값이므로 면적 확인 없이 면적유속으로 쓰지 않는다.

| 용매 | 건조 설정 °C | wet gap µm | h W/(m² K) | 속도형 k_g m/s(원문 cm/s × 0.01) | 총 증발량 mg/s |
|---|---:|---:|---:|---:|---:|
| DI | 60 | 400 | 115.1 | 0.100 | 13.5 |
| DI | 60 | 750 | 118.7 | 0.104 | 13.4 |
| DI | 90 | 400 | 155.8 | 0.136 | 32.5 |
| DI | 90 | 750 | 168.6 | 0.147 | 35.8 |
| DI | 125 | 400 | 183.3 | 0.160 | 59.0 |
| DI | 125 | 750 | 215.5 | 0.188 | 70.5 |
| NMP | 60 | 400 | 3.5 | 0.003 | 1.2 |
| NMP | 60 | 750 | 2.6 | 0.002 | 1.0 |
| NMP | 90 | 400 | 5.7 | 0.005 | 4.1 |
| NMP | 90 | 750 | 5.4 | 0.005 | 3.9 |
| NMP | 125 | 400 | 6.1 | 0.006 | 6.7 |
| NMP | 125 | 750 | 5.9 | 0.005 | 6.5 |

出처: 위 논문 Table 1 (두 번째 물질전달 열의 속도 단위를 사용, 첫 번째 열과 혼용하지 않음). 원문의 실험 절에 따르면 초기 고형분은 DI 52 wt%, NMP 48 wt%. Fig. 3은 초기 코팅 질량으로 정규화한 시간곡선 4패널이다. 전달계수 추정에 초기 500 s를 사용하고 질량 변화율의 계산에 이동창 50점을 사용했다.
https://doi.org/10.1002/batt.202400113

[조건부] 이 수치는 독립적인 건조기 유동 특성치가 아니라 실측 건조량을 이용한 모델 기반 추정값이다. 두 용매의 조성과 고형분이 달라 용매만을 바꾼 통제 실험이 아니다. 특히 물/NMP 간 h의 큰 차이를 모든 노즐에서 성립하는 대류 열전달 상수로 간주하지 않는다. 정확한 전달계수 정의/구동력의 원문 수식, 공급/배기 유량의 원시 시간 기록, 계수별 신뢰구간과 독립 장비 계측 및 감률 내부 확산계수의 범위는 이번 접근 수준에서 **not found**. 표 수치를 교정 사전범위로 참고하되 Fig. 3을 동시에 학습·검증하는 것은 금지한다.

### 3.2 Altvater 등(2022/2023): 전기 입력 및 대류 경계의 독립 변화

Andreas Altvater, Thilo Heckmann, Jochen Christoph Eser, Sandro Spiegel, Philip Scharfer, Wilhelm Schabel, (Near-) Infrared Drying of Lithium-Ion Battery Electrodes: Influence of Energy Input on Process Speed and Electrode Adhesion, Energy Technology 11(5), 2200785, 온라인 2022-09-16, 권호 2023. 원문 Fig. 3–5, Table 1, Experimental Section/Fig. 11–12.
https://doi.org/10.1002/ente.202200785
https://publikationen.bibliothek.kit.edu/1000151288/149413857

| 방식 | 공기 °C | h W/(m² K) | IR 전기 면적입력 kW/m² | J_c g/(m² s) | 정상 필름 °C |
|---|---:|---:|---:|---:|---:|
| 강제대류 | 45 | 80 | 0 | 0.81 | 23.1 |
| 강제대류 | 120 | 80 | 0 | 2.80 | 31.8 |
| IR+강제대류 | 21.3 | 36.5 | 12.2 | 0.75 | 31.1 |
| IR+강제대류 | 21.3 | 36.5 | 29.3 | 2.05 | 49.2 |
| IR+강제대류 | 21.3 | 36.5 | 48.9 | 5.54 | 60.8 |
| IR+자연대류 | 21.3 | 6.0 | 12.2 | 0.60 | 51.4 |
| IR+자연대류 | 21.3 | 6.8 | 29.3 | 2.54 | 74.6 |
| IR+자연대류 | 21.3 | 6.9 | 48.9 | 6.08 | 81.1 |

출처: https://publikationen.bibliothek.kit.edu/1000151288/149413857 , 논문 Table 1의 표시값. 강제대류 h는 TLC를 이용한 장비 특성화, 자연대류 h는 VDI Heat Atlas 상관식 계산값으로 증거 수준이 다르다. 수계 graphite/CMC/SBR 음극, 건조 고형물 약 130 g/m², 90×90 mm 쿠폰, 초기 노점 8.9°C, IR 거리 120 mm이다. 각 시나리오의 곡선은 대표 단일 측정이고, 공기 힘에 의해 저울에 생긴 산포와 일부 질량곡선의 Savitzky–Golay 평활을 저자가 설명한다. 실측 원시 시계열은 요청 시 제공으로 명시되어 공개 CSV not found.

[조건부] 이 8개 점은 열원별 매개변수를 검증할 때 유용하지만 직접 흡수율이나 감률 내부 D의 독립 실측값은 아니다. 전기 입력을 그대로 열유속으로 쓸 경우 과대 또는 과소 계산 위험이 있다. 출구 잔류 ppm을 온도 상승으로 대체해서도 안 된다. 실제 라인의 동일 축위치 데이터도 아니다. 출처 동일 논문 §2, §3, §5, Data Availability.

### 3.3 Burger 계열: 다른 조성과 품질 제약이 만드는 외삽 한계

Burger 등(2024), Additive Influence on Binder Migration in Electrode Drying, Energy Technology, 2400057.
https://doi.org/10.1002/ente.202400057
https://d-nb.info/132871604X/34
Burger 등(2024 온라인/2025 권호), Simultaneous Primer Coating for Fast Drying of Battery Electrodes, Energy Technology 13(3), 2401668.
https://doi.org/10.1002/ente.202401668

두 연구의 Table 2 및 Table 4에는 다음 공통 운전 설정이 보고된다.

| 목표/설정 건조율 g/(m² s) | h W/(m² K) | 필름 온도 범위 °C |
|---:|---:|---:|
| 0.75 | 35 | 27.6–31.7 |
| 3 | 35 | 49.9–51.4 |
| 6 | 35 | 62.7–63.4 |

노점은 −1~14°C 범위였고, 노점을 고려하여 건조 조건을 조정하였다. 이 표는 각 독립 시료의 감률 계수나 순간 유속 시계열이 아니다. 두 연구는 수계 흑연 전극에 한정된 재료/공정 설계 결과이다. 프라이머를 포함하면 초기 제거해야 할 용매 자체도 달라진다. 첨가제 연구에서는 건조 속도 개선과 tortuosity(굴곡도) 관련 제약을 동시에 고려해야 함을 명시한다. 따라서 동일 잔류량이라도 서로 다른 접착력·구조 상태가 생기는 반례 후보로 등록한다.
https://doi.org/10.1002/ente.202400057
https://doi.org/10.1002/ente.202401668

### 3.4 계수의 독립성 체크

| 종류 | 공개 수치 근거와 판정 | 사용할 수 없는 일반화 |
|---|---|---|
| $J_c$ | 위 Altvater Table 1 및 기존 Bryntesen Table 5. 실제 레시피별 기울기. https://doi.org/10.1002/ente.202200785 ; https://doi.org/10.3390/batteries9020096 | 수계/NMP 및 열원 간 단일 상수 |
| $h$ | Altvater 강제대류는 장비 특성화 값, 자연대류는 상관식, Kukay는 건조곡선 기반 산출. | 세 유형을 동일 신뢰도로 취급 |
| $k_g$ | Kukay Table 1의 속도형 전달계수는 모델 산출. https://doi.org/10.1002/batt.202400113 | 외부 독립 교정 없이 검증용 동일 곡선에 대입 |
| 내부 $D_{\rm int}$, $D_{\rm eff}$ | Renganathan, Khan, Srinivasan(2022), Drying Technology, NMP계 70/80/90°C tray dryer의 반경험 추정 연구; 공개 수치 표 및 독립 직접 계측 not found. https://doi.org/10.1080/07373937.2021.1929292 | 기상 D, 액상 D, 바인더 D 및 감률 k를 혼용 |
| 평형 $s_e(T,p_s)$ 및 임계 $s_c$ | 동일 레시피/경계별 수착·성분 분석 원시표 not found. | 항량 도달을 ppm 0으로 고정 |
| 순수 NMP 증기압 | Eastman 제품자료: 20, 40, 80°C에서 각각 0.324, 1.357, 13.473 hPa(32.4, 135.7, 1347.3 Pa); 3개 명목 물성 점, 측정 불확도 및 자유 재배포 라이선스 not found. https://productcatalog.eastman.com/tds/ProdDatasheet.aspx?pn=n-methyl-2-pyrrolidone-nmp&product=71103627 | 전극 슬러리 활동도 또는 고온 전 범위 상관식 검증 |

[제안] 데이터 적합용 파라미터 레지스트리에 value, SI_unit, measured_or_inferred, fit_dataset_id, uncertainty, recipe, dryer_geometry, temperature_range, airflow_range, source_url, licence를 기록. 위 점들의 최솟값과 최댓값을 합쳐 보편적 계수 범위를 만들지 않는다. 직접 실측 계수와 결과 곡선으로 피팅한 계수에 다른 evidence_grade를 부여한다.

## 4. (d) 재사용 자료 목록 — 획득, 크기, 라이선스, 원표 및 결함

### 4.1 다운로드 가능한 데이터/보충자료와 제한

| ID / 원저자·연도·매체 | 입수 위치·크기 | 라이선스/접근 | 확인된 검증 범위와 결손 |
|---|---|---|---|
| D1 David Burger(등록자), Burger·Klemens·Keim·Müller·Bauer·Schmatz·Kumberg·Scharfer·Schabel(2024), Energy Technology 2400057 | https://zenodo.org/records/10893349 ; additive-influence-dataset.zip, 601.6 MB, MD5 705991ff2d454f9a5ad0144071d1ab6e. 논문 https://doi.org/10.1002/ente.202400057 | 레코드 Open; 파일별 라이선스 직접 확인 not found(페이지 재조회 429, API 접근 실패). 권리 확인 전 재배포 보류. | 저자 보충자료·메타데이터 공개 확인. 조성/건조율에 따른 점도, 접착, 미세구조·셀 성능 연구. ZIP 내부의 질량-시간 원시파일, 개수, 기기 불확도, 독립 감률 파라미터, 축방향 잔류표 not found. |
| D2 David Burger(등록자), Burger·Keim·Shabbir·Gao·Müller·Bauer·Hoffmann·Scharfer·Schabel(2025 권호), Energy Technology 13(3), 2401668 | https://zenodo.org/records/13880280 ; meta.zip, 508.4 MB, MD5 910e4d503c73226070200706225fbac3. 논문 https://doi.org/10.1002/ente.202401668 | Zenodo 권리 표시 CC BY 4.0 확인. 출처표시 조건. | 다층/단층의 건조율–품질 관계. Fig. 2, 7과 Table 4 비교. ZIP 내부 원시 질량 이력 및 축방향 잔류량 정량 not found. 젖은 프라이머까지 입구 물질수지에 추가해야 함. Zenodo 레코드에는 2024 권호 기재와 논문 최종 2025 권호 차이가 있어 DOI를 식별 기준으로 사용. |
| D3 Joo, Oh, Han, Kim(2026), Thermal Science and Engineering Progress 73, 104649 | https://figshare.com/s/b90160105fa7a6e92328 ; 논문 https://doi.org/10.1016/j.tsep.2026.104649 | 논문의 Data availability에서 모든 그림의 수치 기반 데이터 링크 명시; 공유 링크 접속 403. 크기·라이선스·파일명 not found. | 다구역 모델 전환, 예측 경계 및 최적화 수치 비교 후보. 어떤 열이 실험/모델인지 아직 확인하지 못했다. 실측 잔류용매의 독립 검증 데이터로 분류하지 않음. |
| D4 Fernandez, Franco, Galvez-Aranda(2025), ACS Applied Materials & Interfaces, 보충자료 | https://acs.figshare.com/articles/dataset/Physics-Assisted_Machine_Learning_for_the_Simulation_of_the_Slurry_Drying_in_the_Manufacturing_Process_of_Battery_Electrodes_A_Hybrid_Time-Dependent_VGG16-DEM_Model/28941629 ; https://doi.org/10.1021/acsami.4c23103.s002 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0000790052 | NLM Dataset Catalog에 CC BY-NC 4.0. 원 저장소 403; 크기·파일 수 not found. | VGG16-DEM 결합의 슬러리 건조 미세구조 모델 데이터. 실제 열풍 이동 웹의 NMP 잔류 정량으로 사용할 수 없음; 파일 내용과 코드 재실행 not found. 상용 내장 금지, 연구용 권리 범위 확인. |
| D5 Román-Ramírez, Apachitei, Faraji-Niri, Lain, Widanage, Marco(2022), Data in Brief 40, 107720 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8703052/ ; Supplementary material mmc1.zip, Operating variables and responses.xlsx, Megtech and Mesys recordings. 15 coatings(12 DoE+3 validation), 45 half-cells. ZIP byte size not found. | 공개 논문 및 보충파일 안내 확인; ZIP의 개별 권리/라이선스 문구 직접 확인 not found, 재배포 보류. | 실제 연속 코터의 wet/dry loading, 공정 설정, 품질·셀 데이터. 입출구 총 질량차 후보. 중간 위치별 잔류 성분 없음. 저자 처리에서 wet 원시기록 오류 및 대체값이 존재(기존 조사도 지적). 원 ZIP 검증/원시 누락 상세 not found. |
| D6 Lombardo, Caro, Ngandjong, Hoock, Duquesnoy, Delepine, Ponchelet, Doison, Franco(2021), ARTISTIC calculator 소프트웨어 | https://zenodo.org/records/5956128 ; https://doi.org/10.1002/batt.202100324 | 레코드 Restricted, 접근 요청 및 로그인 필요; CC BY-NC-SA 4.0. 파일 실제 크기 not found(페이지의 data volume은 다운로드 누적량이지 압축 크기가 아님). | Slurry/Drying/Calendering 연속 모사, 균질/첨가제 이동 건조 모델. 현재 접근 가능한 실행 코드 미확인, 실측 용매-온도 이력 및 장비 계수의 정답 아님. |

D1+D2는 등록 페이지에 표시된 파일 크기를 합산하면 601.6+508.4=1,110.0 MB이다. 위 두 압축파일은 아직 직접 열어보지 않았다. 파일 존재와 공개 논문의 확인만으로 실제 행 수/센서 채널/데이터 품질을 보증하지 않는다. D3, D4는 직접 공유 페이지 접근이 막혔으므로 등록 카탈로그와 논문의 명시적 설명 이상을 추정하지 않는다.

### 4.2 원시 데이터가 없는 공개 그림 및 측정법의 정확한 위치

| ID / 원저자·연도·매체 | 원표/그림, 입력과 계측 | 공개성·크기·불확도·한계 |
|---|---|---|
| P1 Kukay 등(2024), Batteries & Supercaps 7(7) | Fig. 3a–d 정규화 중량-시간 곡선; Table 1 12 조건 전달계수. https://doi.org/10.1002/batt.202400113 | 공개 논문 페이지/기관 서지 확인, 원시 CSV·정확한 파일 바이트·재사용 라이선스 세부·저울 불확도 not found. 정규화 총 코팅질량이지 잔류용매 자체가 아님. |
| P2 Altvater 등(2022/2023), Energy Technology 11(5) | Fig. 3 강제대류 2곡선, Fig. 4 IR+강제대류 3곡선, Fig. 5 IR+자연대류, Table 1 전체 8조건; Fig. 11 저울/열전대, Fig. 12 기울기 평가. https://publikationen.bibliothek.kit.edu/1000151288/149413857 | 논문 CC BY-NC-ND; 11쪽 논문(저장본 표지 별도), 원시 파일은 요청 시 제공. 정량 저울 교정 및 전체 불확도 not found; 공기 충격 노이즈·평활 영향 있음. 수정된 그림의 배포는 별도 권리 확인. |
| P3 Ye Shui Zhang, Anand Narayanan Pallipurath Radhakrishnan, James B. Robinson, Rhodri E. Owen, Thomas G. Tranter, Emma Kendrick, Paul R. Shearing, Dan J. L. Brett(2021), ACS Applied Materials & Interfaces 13(30), 36605–36620 | SI Fig. S1(b) 건조 후 잔류량 TGA, Fig. S3(a–d) 60/80/100/120°C cathode slurry TGA 및 (e) 건조율. 본문 열·초음파 측정. https://doi.org/10.1021/acsami.1c10472 ; https://pubs.acs.org/doi/suppl/10.1021/acsami.1c10472/suppl_file/am1c10472_si_001.pdf ; https://discovery.ucl.ac.uk/id/eprint/10134567/ | SI 무료 열람, UCL 저자 원고 공개(재사용은 출판사 조건 확인). SI는 PDF, CSV 공개 다운로드·크기·라이선스 세부 not found. TGA와 초음파의 물리량/실험 경계가 다름. |
| P4 Zhang, Robinson, Owen, Radhakrishnan, Li, Majasan, Shearing, Kendrick, Brett(2022), ACS Applied Materials & Interfaces 14(1), 2092–2101 | SI Fig. S1 실온 음극 wet thickness 200/250/300/350 µm별 acoustic ToF. 저자들은 중량 분석과 비교. https://doi.org/10.1021/acsami.1c22150 ; https://discovery.ucl.ac.uk/id/eprint/10144730/ | 저자 원고와 SI 공개; 파일 byte size, raw CSV 및 잔류 정량 불확도, 재배포 권리 not found. ToF는 용매 질량과 동일하지 않다. |
| P5 Yao, Xiao, Cao, Guo, Su, Yan, Chen(2026), Energy Storage Materials, 105608 | https://doi.org/10.1016/j.ensm.2026.105608 ; 실제 롤투롤 pyrometer 온도와 불소 분포 분석, 모델 증발율. | 논문 Data availability: 요청 시. 원시 위치별 잔류 용매, 파일 크기, 데이터 라이선스 not found. 온도 평탄구간과 증발률의 동시 변화가 반드시 일정하다는 가정에 대한 도전 사례. 직접 용매 프로파일과 구별. |
| P6 Kumberg 등(2021) Energy Technology 2100013; Mohacsi 등(2025) EPJ Special Topics; von Horstig 등(2026) Batteries & Supercaps | 기존 M108이 확인한 Fig. 4/9, Fig. 6, Fig. 3–5. https://doi.org/10.1002/ente.202100013 ; https://doi.org/10.1140/epjs/s11734-025-01649-1 ; https://doi.org/10.1002/batt.202500845 | 정지 쿠폰, 조건 변화로 얻은 출구 단계값, 이동 웹 온도/배기 노점 각각의 증거. 원시 CSV·완전 불확도·라이선스 세부 not found. 같은 라인에서 동일한 입력 이력으로 측정한 x별 직접 용매량은 아님. |

[확립: 특정 실험] P3의 저자 공개 원고 §2.2.1에는 음향신호를 CSV로 기록했다고 되어 있다. 이것은 CSV를 공개 배포했다는 의미가 아니다. 60°C에서 건조한 양극의 잔류량을 Perkin Elmer Pyris 1 TGA로 확인: 시료 약 4–8 mg, Pt crucible, 80°C 가열, Ar 20 mL/min, 약 0.4 wt% 잔류(원고 및 SI Fig. S1b), 각 실험 조건 4회 이상 반복. 정확한 질량분모, 성분별 회수율, LOQ 및 expanded uncertainty는 이번 조사 수준에서 not found.
https://discovery.ucl.ac.uk/id/eprint/10134567/3/Zhang_Acoustic%20measurement%20manuscript_Revised_15072021.pdf
https://doi.org/10.1021/acsami.1c10472

P1의 정규화 관측 $q(t)=M_{\rm coat}(t)/M_{\rm coat}(0)$ [무차원]을 모델과 비교할 때
$$\hat q(t)=(m_d+\hat s(t))/(m_d+s_0).$$
따라서 초기 고형분이 $f_s$이면 $s(t)=m_w[q(t)-f_s]$이다(균일 조성·타레 일치·면적 고정·비휘발 고형물 보존 전제). 그래프의 q가 실제 용매 잔여비 $s/s_0$라고 가정하면 잘못된 결과가 나온다. 출처: Kukay Fig. 3과 초기 고형분, 보존식의 직접 유도.
https://doi.org/10.1002/batt.202400113

### 4.3 실제 축방향 측정의 공백을 명시한다

| 요구사항 | 결과 |
|---|---|
| 측정 위치 x[m]별 잔류 NMP 질량 원시표 | **not found** |
| 동일 실제 라인 운전에서 x별 직접 수분 정량 원시표 | **not found** |
| 실제 롤투롤 wet/dry mass loading 쌍 | D5 후보 존재. 내부 파일 및 센서 소재좌표 정합 미확인. |
| 실제 롤투롤 구역별 필름 온도 | 기존 von Horstig 및 신규 Yao 논문 후보; 잔류 용매량과는 다름. |
| 실험실 시간별 직접 중량 및 온도 | P1, P2, P3 및 기존 Kumberg/Bryntesen. 원시 시계열 공개는 미확인. |
| 실제 계측 기기의 전체 불확도·교정성적서·LOQ가 포함된 동일 라인 검증 세트 | **not found** |

일정 웹 속도에서 $x=vt$로 실험실 건조곡선을 가상의 위치곡선으로 표현할 수 있다. 그러나 움직임에 따른 열전달/기상 경계가 실제 라인과 같다는 조건이 추가된다. 변환 데이터의 source_class를 synthetic_mapping 또는 batch_equivalent로 두며 actual_line_axial_measurement로 승격하지 않는다.

### 4.4 대리센서와 계측 불확도

[통상 실무/제안] 동일 소재 좌표의 습윤/건조 쿠폰 질량 차를 $s=(M_w-M_d)/A$로 정의하면, 면적과 질량이 독립인 경우 표준불확도 전파는

$$u_s^2=(u_{M_w}^2+u_{M_d}^2-2\operatorname{cov}(M_w,M_d))/A^2+s^2u_A^2/A^2.$$

단면에서 폭과 면적부하가 독립이면
$$u_r^2=10^6(b^2u_s^2+s^2u_b^2).$$

$M_w,M_d,u_M$ [kg], $A,u_A$ [m²], $b,u_b$ [m], $s,u_s$ [kg/m²], $u_r$ [g/m]. $U=k_{\rm cov}u_r$는 명시한 coverage factor의 확장불확도. 같은 저울의 상관 오차, 샘플 채취 후 증발, 추출 회수율, 검출한계, 분모 선택, 그래프 디지털화 오차는 추가로 취급한다. 반복 SD, 기기 분해능, 계측 불확도는 같은 것이 아니다. GUM 및 적합성 판정 참조:
https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
https://www.bipm.org/en/doi/10.59161/JCGM106-2012

[제안] P2에서는 원 그래프와 평활 후 곡선을 분리하고, 공기 충격에 의한 질량 관측 노이즈를 독립 오류 모델로 둔다. P3–P4에서는 초음파 ToF [s]와 감쇠값의 변화 시점만 보조 관측으로 사용하고, 중량과 성분분석으로 교정하기 전 ToF→g/m 직접 환산을 하지 않는다. 해당 연구의 실측 불확도 전체 예산은 not found. 
https://doi.org/10.1002/ente.202200785
https://doi.org/10.1021/acsami.1c10472
https://doi.org/10.1021/acsami.1c22150

## 5. 오픈소스 및 재현 도구의 도입 판단

### 5.1 ARTISTIC 및 Manufacturing Model Codes

공개 프로젝트 포털: https://www.erc-artistic.eu/computational-portal (등록 필요, 라이선스 세부는 플랫폼/레코드별 확인).
공개 GitHub 코드: https://github.com/ravinsingh166/Manufacturing-Model-Codes (README 및 LICENCE.md 항목 존재; README가 CC BY-NC-SA 4.0 명시).
주요 참조: Lombardo, Ngandjong, Belhcen, Franco(2021), Carbon-Binder Migration: A Three-Dimensional Drying Model for Lithium-ion Battery Electrodes, Energy Storage Materials 43, 337. https://doi.org/10.1016/j.ensm.2021.09.015 ; Lombardo 등(2022), Batteries & Supercaps, ARTISTIC Online Calculator, https://doi.org/10.1002/batt.202100324.

| 항목 | 내용 |
|---|---|
| 입수·실행 | 공개 저장소에서 코드 확인 및 clone 가능. README에 LAMMPS(초기 구조/슬러리/건조), LIGGGHTS(캘린더링) 의존성을 명시. NMC 아래 소형/두꺼운 전극 예시. 별도 Zenodo 온라인 계산기 코드 v1은 제한 접근. |
| 라이선스 | CC BY-NC-SA 4.0. 소스 열람 가능하지만 상업 목적 이용까지 허용하는 일반적인 permissive OSS가 아니다. 원 권리 조건을 확인하고 TAKT 제품 코드에 직접 통합하지 않는 것을 권고. |
| 크기 | README에서 코드 예시 범주 확인; 고정 SHA별 바이트, 입자 수, 실행시간, 전체 다운로드 크기 not found. |
| 검증 가능 | 구조/밀도/공극률 및 바인더 재배치 모델의 구현 비교, 별도 품질 모듈 후보. |
| 검증 불가 | 실제 건조기에 공급한 풍량, 웹 m당 제거되는 NMP 또는 수분의 독립 실측값, 에너지 계량기 대조, 동일 x별 잔류량. |
| 알려진 결손 | 재현에 논문별 force-field 설정과 실행 순서가 필요하며, 현재 코드 실행 및 결함 목록 검증 not found. 계산으로 얻은 공극률을 직접 실측 잔류값으로 바꿀 수 없다. |

근거: https://github.com/ravinsingh166/Manufacturing-Model-Codes ; https://zenodo.org/records/5956128 ; https://www.erc-artistic.eu/computational-portal

### 5.2 FiPy와 PyBaMM의 역할 구별

FiPy는 §2.3에서 본 수치 연산자 검증에 우선 도입할 후보이다. PyBaMM은 공개 BSD-3-Clause의 전기화학 배터리 모델·파라미터·실험 도구 프레임워크(https://github.com/pybamm-team/PyBaMM). 입수는 pip install pybamm 또는 고정 버전 저장소. 크기와 해당 용도 벤치마크 실행 not found. PyBaMM의 전지 동작 모델 및 단위 검증은 후단 제품 모델에 유용할 수 있지만, 1차 전극 건조기 용매 제거량의 검증된 내장 공정 어댑터와 실측 잔류용매 데이터는 이번 조사에서 not found. 명칭이 battery라고 해서 건조 모델을 지원한다고 간주하지 않는다.

### 5.3 별도 다구역 재현 자료

Joo, Oh, Han, Kim(2026), Thermal Science and Engineering Progress 73, 104649는 다구역 건조기의 상태 의존 물리 전환과 최적화를 연구했다. 저자의 figure-data 제공 선언은 재현 자료를 찾는 유용한 출발점이다. 그러나 공유 링크의 데이터 접근 실패로 원시 관측값과 계산 출력 구별, 파라미터, 라이선스, 실제 코드 공개 여부를 확인하지 못했다. 논문의 최적화 성능 수치를 TAKT의 기대 절감률로 채택하지 않는다. 
https://doi.org/10.1016/j.tsep.2026.104649
https://figshare.com/s/b90160105fa7a6e92328

### 5.4 공개 경진대회·정답 벤치마크

전극 습식 코팅의 구역별 입력 로그와 직접 잔류용매 프로파일을 제공하고, 독립 시험용 split·평가 지표·리더보드를 함께 운영하는 공개 경쟁/벤치마크: **not found**. 이에 따라 전지 용량·수명 예측 경진대회나 미세구조 이미지 분할 과제를 억지로 본 과제의 벤치마크로 포함하지 않았다. 표준화된 라이선스 포함 원시 데이터 패키지를 가진 실험실 간 round-robin도 **not found**. 대신 D5의 DoE/validation 분리, P2의 열원 변화 조건, FiPy의 수치 정확해를 서로 독립적인 시험 유형으로 관리한다.

## 6. (e) 사전 고정 홀드아웃 — 실제 정답, 회귀시험, 수치 검증을 분리

### 6.1 바로 준비할 수 있는 공개 자료 기반 도전 사례

[제안] 아래는 공개 연구의 입력과 관측량에 기반한 시험 설계이며, 실제 채점 결과는 없다.

| ID | 교정/홀드아웃 | 입력 이력·예측 관측량 | 결손과 판정 |
|---|---|---|---|
| M108-DATA-P1 | Kukay Fig. 3의 DI/NMP 별로 60,90°C 및 400 µm 조건을 교정 후보, 예를 들어 NMP 125°C/750 µm 전체 실행을 holdout | 고형분 NMP 48 wt%, wet gap 750 µm, 설정 온도 125°C 일정. 실측 초기 coat weight/film temp와 독립 h,k_g가 필요. 예측 q(t) 무차원, $s(t)$ g/m², $r(t)$ g/m 환산은 b 필요. | 원시 입력/출력, b/기기불확도 not found. Table 1의 holdout h·k_g 및 증발량은 목표에서 추정된 값이므로 입력 금지. 이미 공개 표를 조사자가 봤으므로 새로운 독립 맹검이 아니라 고정 재현 후보. https://doi.org/10.1002/batt.202400113 |
| M108-DATA-P2 | Altvater Fig. 3의 강제대류와 Fig. 4의 12.2/48.9 kW/m² IR+강제대류를 교정 후보, 29.3 kW/m² 전체 곡선을 봉인 | 수계 graphite/CMC/SBR, 130 g/m² 건량, 90×90 mm, 공기 21.3°C, 초기 노점 8.9°C, h=36.5 W/(m² K), IR 전기 면적입력 29.3 kW/m² 일정, 거리 120 mm. 예측 X(t) kg/kg dry solids, T(t) K, $r(t)=1000 b m_d X(t)$ g/m; 실험실 쿠폰에는 b=0.09 m를 가상 웹 폭으로 사용 가능. | 초기 실측 s와 공기 이력·흡수율·전체 불확도 not found. 독립 장비 계수/흡수율 필요. 원문 표의 중간 IR 조건 결과를 조사자가 이미 확인했으므로 새 독립 블라인드 결과라고 주장하지 않는다. https://doi.org/10.1002/ente.202200785 |
| M108-DATA-D5 | 12 DoE runs 교정, 저자 지정 validation 3 runs를 전부 제외 후 최종 평가 | 실측 입구/출구 loading, 고형분, 실제 속도/온도/풍량 및 코팅 폭 사용. 예측 제거량 g/m, 잔류 질량과 총 질량차를 분리. | ZIP 행별 이력 미확인. 오류/대체 wet 기록 제외 또는 별도 관측 플래그. 잔류 성분 직접 분석이 없으면 ppm 검증 불가. https://doi.org/10.1016/j.dib.2021.107720 |
| M108-DATA-P3 | TGA 60/80°C 조건 교정 후보, 100°C 조건 독립 곡선으로 봉인 | 원문 SI Fig. S3의 시간축과 각 설정온도. 실제 TGA 가열 이력·시료 질량·기체조건 확보 후 모델 입력. 정규화 질량 또는 잔류량. | SI 원시 수치 및 전체 측정불확도 not found. TGA 장비 경계와 실제 충돌제트 라인의 차이를 명시. https://doi.org/10.1021/acsami.1c10472 |

자료가 불완전하면 결측값을 모델 출력에서 거꾸로 채우지 않는다. 동일 곡선의 일부 시간점만 무작위로 떼는 것은 배치/장비 전이 평가가 아니다. 검증용 실행 전체를 분리하고 분석자가 정답을 본 공개 문헌은 별도 담당자가 실행 전 수치 입력과 코드 해시를 잠그는 회귀시험으로만 분류한다.

### 6.2 독립 신규 라인 홀드아웃 제안: M108-DATA-H1

기존 M108-H1의 단순 반복이 아니라, 이번 시각에서는 원시 데이터 패키지를 직접 남길 수 있는 측정 설계를 제안한다. 아래 수치는 모두 연구용 명목 설정이며 실제 설비의 승인 운전조건 또는 기존 실험 결과가 아니다. von Horstig의 파일럿 조건 및 Altvater의 질량·열 측정 관행을 참조하되 실제 안전·설비 검토가 우선이다.
https://doi.org/10.1002/batt.202500845
https://doi.org/10.1002/ente.202200785

| 항목 | 사전 등록안 |
|---|---|
| 레시피 | 물계 graphite/CMC/SBR 한 배치, 단면 0.12 m, 목표 건조 고형물 0.105 kg/m², 고형분 50 wt%. 실측 초기값과 불확도가 실제 입력. NMP는 별도 시험 H2. |
| 입력 이력 | 6 m, 각 1 m 구역. 웹 속도 2 m/min 일정 목표; 구역 1~2는 공급 45°C, 3~4는 60°C, 5~6는 45°C를 명목 목표로 한다. 명목 건공기 노점 8°C. 각 구역 노즐풍속은 교정된 장비에서 사전 선택한 실제 유속 목표로 고정하고 실측 m/s와 m³/s를 기록. 구체적인 승인 가능한 유속 수치 not found; 결과 열람 전 별도 장비 특성화로 확정. 1 s 간격 로그(권고). |
| 독립 경계 | 입구 필름 온도, 상/하부 열유속, 실제 공기·노즐 온도, 풍량, 배기 노점, 압력, IR 전력(사용한다면)을 로그화. h 및 k_g는 별도 dummy/참조체 시험 또는 교정 배치에서 결정; H1 잔류량을 사용하지 않음. |
| 정답 | x=0,1,2,3,4,5,6 m. 각 위치에서 동일 소재좌표의 중량 및 KF(물) 잔류 분석. 출구는 분석법/LOQ 명시. 다점 인라인 장비가 없으면 반복 실행을 구역별로 중단·밀봉하는 준프로파일로 낮춰 분류. |
| 반복 | 별도 생산일/배치를 교정·검증으로 분리. 예시로 독립 run 3개 이상, 각 위치 폭방향 여러 쿠폰. 실제 반복수와 위치수는 사전 정밀도 계획으로 결정. |
| 예측 제출 | $s(x)$ g/m², $r(x)$ g/m, 제거량 $R_m$ g/m, 필름 온도 K, 실제 전력계 E_m J/m 및 배기 질량수지. 모델·파라미터·입력 파일 해시 및 불확도 포함. |
| 상태 | 신규 실측 입력/출력·채점 결과 not found, 미실행. |

NMP H2에서 위 온도/풍량을 그대로 복사하지 않는다. 승인 레시피에 대한 실제 코팅·건조 이력을 별도로 정하고 GC로 직접 성분량을 확인한다. NMP 전용 분석법 참고: https://www.agilent.com/cs/library/applications/an-residual-nmp-lithium-ion-battery-electrodes-5994-7677en-agilent.pdf

### 6.3 오차 단위와 판정 계약

실측 $r_i$와 예측 $\hat r_i$는 모두 g/m. $e_i=\hat r_i-r_i$ [g/m], $n$은 사전 지정한 유효 측정 지점 수(시간 포인트 수와 독립 run 수는 별도 보고).

$$\operatorname{MAE}=\frac1n\sum_i|e_i|,\qquad
\operatorname{RMSE}=\sqrt{\frac1n\sum_i e_i^2},\qquad
\operatorname{Bias}=\frac1n\sum_i e_i.$$

출구 오차 $e_L$, 총 제거 오차 $e_R$를 따로 계산한다. P1의 q(t)와 비교한 오차는 무차원, P2의 X(t) 오차는 kg/kg dry solids, T 오차는 K이다. 여러 종류의 오차를 단위가 있는 원값 그대로 더하지 않는다. 0 근처 잔류값에 상대오차를 주요 지표로 사용하지 않는다. LOQ 미만 관측은 0으로 대체하지 않고 검열 구간을 기록한다.

사전 허용오차는 용도별 의사결정 허용오차와 측정 불확도에 근거하여 잠근다. 예를 들어 공정 책임자가 잔류 목표-규격 사이 여유 G=0.20 g/m를 부여하는 경우, 모델 오차 예산 $\delta_{\rm app}=0.10$ g/m를 사전에 선택할 수 있다. $U_{\rm cmp}=0.04$ g/m가 독립 교정에서 정해졌다면 $|e_L|+U_{\rm cmp}\le\delta_{\rm app}$라는 보수적인 판정 규칙을 사용할 수 있다. 모두 가상 예시이며 실제 제품 기준은 not found. 모델 추정오차를 U에 이중 계상하지 않도록 어떤 불확도가 포함되는지 명시한다. 계측 정밀도가 부족해 판정불능이면 허용오차를 사후 확대하지 않는다. 전체 프로파일 허용치 $\delta_{\rm prof}$와 종료시간 허용치를 별도 사전 등록한다. 참조: JCGM 100, 106의 측정불확도·적합성 판정 원칙.
https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf
https://www.bipm.org/en/doi/10.59161/JCGM106-2012

## 7. 공개 데이터 라이브러리의 실제 도입 방법(제안)

### 7.1 수집·권리·검증 상태를 분리한 목록

원본을 재배포하는 파일은 원 자료별 라이선스가 허용되는 경우에 한한다. CC BY-NC, BY-NC-SA, BY-NC-ND 자료는 상업 제품 내장 또는 변형 데이터 재배포에 별도 권리 검토가 필요하다. 라이선스 문구가 없는 공개 논문/ZIP의 권리는 미확인 상태로 둔다. 참조:
https://creativecommons.org/licenses/by/4.0/
https://creativecommons.org/licenses/by-nc/4.0/
https://creativecommons.org/licenses/by-nc-sa/4.0/
https://creativecommons.org/licenses/by-nc-nd/4.0/

권고 스키마:

| 필드 | 내용 |
|---|---|
| evidence_id, source_url, DOI, authors, publication_year, venue | 논문·데이터·코드 레코드 별도 ID |
| retrieval_date, version, file_name, file_size, hash, license, access_status | 원본 고정 및 재사용 권한 추적 |
| run_id, recipe_id, solvent_id, dryer_id, sample_id | 동일 실행 및 레시피 관리 |
| measurement_class | actual_line_axial / actual_line_endpoint / batch_direct_mass / surrogate_temperature / microstructure / simulation / analytic |
| time_s, x_m, width_m, coating_face, wet_loading_kg_m2, dry_loading_kg_m2 | 물질 및 좌표 기준 |
| observed_value, observed_unit, denominator, instrument_id, uncertainty, LOQ | 계측 및 정답 계약 |
| temperature_K, airflow_m_s, flow_m3_s, dewpoint_K, pressure_Pa, power_W | 실제 경계 이력. 설정값과 실측값 별도 |
| data_status | metadata_only / downloaded / parsed / QC_pass / calibrated / heldout_locked / independently_validated |
| transformation, missing_flag, imputation_flag, split_id | 단위환산·그래프 추출·결측·대체·분할 이력 |

D1/D2의 ZIP은 저장소 링크와 MD5가 확인되었으므로 다운로드 시 해시와 크기 검증을 하고 내부 파일별 manifest를 만든다. 대용량 이미지를 무조건 시뮬레이터에 넣지 않는다. 처음에는 관련 수치표 및 메타데이터만 선별하되 출처 및 원본 해시는 보존한다. D3/D4는 접근/권리 조건이 해결될 때까지 metadata_only. D5의 센서 대체 관측 및 타레 의심 단위는 원시 데이터와 비교하기 전 미검증으로 둔다. 그래프 추출 시 독립 2회 디지털화의 차이, 해상도, 축/로그 변환, 표에 제시된 값과의 일치, 표본의 실제 정답 단위를 기록한다. 원시값과 추출점을 섞지 않는다.

### 7.2 검증 사다리와 현재 상태

| 레벨 | 필요 증거 | 지금 판정 |
|---|---|---|
| V0 | 보존·단위·정확해·스텝/저장복원 | 구현 및 실행 가능; 프로젝트 시험 결과 not found |
| V1 | 독립 수치 PDE 또는 저항 모델과 비교 | FiPy 공개 예제와 논문 수치자료 후보; 실행 not found |
| V2 | 직접 쿠폰 중량·온도 프로파일 | P1/P2/P3와 기존 Kumberg/Bryntesen 그림 확인; 원시 자료 및 독립 홀드아웃 결과 not found |
| V3 | 실제 웹 입·출구 질량 및 동일 소재좌표 정합 | D5 자료 후보, ZIP 내부 QC 및 독립 판정 not found |
| V4 | 실제 이동 웹 x별 잔류성분 및 불확도, 고정 이력 | 완전한 공개 세트 not found |
| V5 | 다른 레시피·다른 장비로의 독립 이전, 최종 품질 및 유틸리티 판정 | D1/D2, P2와 von Horstig 등 부분 근거. 독립 TAKT 결과 not found |

프로젝트에서 실행 가능한 축약 모델이 있다는 것과 제조 공정 정확도가 독립 입증되었다는 것은 다르다. 이 보고서는 V0~V3 후보를 발굴했으며 V4를 통과시키지는 못한다. 선택한 구현은 경험적 CRP/FRP + 독립 PDE 기준이며, 고형분/용매 보존과 실제 폭을 공통 인터페이스로 고정한다. 구체적 허용오차 및 계수의 상용 제품 승인 여부는 공정 책임자가 정해야 한다.

## 8. 최종 — 이번 관점이 우리 사례를 바꾸는 점 → 원출처

| 변경할 항목 | 적용 결정 및 근거 URL |
|---|---|
| 용매 제거량 모델 | 기존 CRP/FRP 유지, 정확해와 독립 FiPy 비교를 첫 번째 채택 조건으로 등록. https://doi.org/10.1002/ente.202100013 ; https://pages.nist.gov/fipy/en/latest/generated/examples.diffusion.mesh1D.html |
| 새로운 계수 검증 | Kukay의 물/NMP 12조건 표와 Altvater의 8조건 표를 서로 다른 장비·용매·열원의 시험으로 등록. 역산된 계수와 독립 계측 구별. https://doi.org/10.1002/batt.202400113 ; https://doi.org/10.1002/ente.202200785 |
| 전력 입력 | IR 전기 입력과 필름 흡수열을 분리하며 열·질량수지를 연성. https://doi.org/10.1002/ente.202200785 |
| 새 공개 ZIP | Burger의 601.6 MB, 508.4 MB 자료 manifest 및 라이선스 확인 후 품질/조성 경계 테스트에 사용. 원시 잔류 시계열은 not found. https://zenodo.org/records/10893349 ; https://zenodo.org/records/13880280 |
| 독립 잔류 정답 | 초음파·온도 plateau는 대리 센서, 중량/TGA도 성분별 분석과 구별. https://doi.org/10.1021/acsami.1c10472 ; https://doi.org/10.1021/acsami.1c22150 ; https://doi.org/10.1016/j.ensm.2026.105608 |
| 실제 라인 검증 | D5 저자 validation 3 runs를 봉인하되 입출구·대체값·센서 정합 확인. 축방향 직접 잔류 정량은 신규 H1/H2 요구. https://doi.org/10.1016/j.dib.2021.107720 ; https://doi.org/10.1002/batt.202500845 |
| 오픈소스 재사용 | FiPy는 수치 검증 우선, ARTISTIC은 제한 라이선스 및 구조 관측에 한정. https://www.nist.gov/programs-projects/fipy ; https://pages.nist.gov/fipy/en/Newton_iterations/LICENSE.html ; https://zenodo.org/records/5956128 ; https://github.com/ravinsingh166/Manufacturing-Model-Codes |
| 다구역 재현 | Joo 등의 그림 수치자료는 접근·권리·실측/계산 구분 해결 전 재현 후보에만 둔다. https://doi.org/10.1016/j.tsep.2026.104649 ; https://figshare.com/s/b90160105fa7a6e92328 |
| 검증 계약 | 사전 고정 절대오차 g/m 및 측정 불확도, 검열값, 독립 run/배치 split, 판정불능 상태 명시. https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
