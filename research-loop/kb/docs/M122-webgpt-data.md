---
id: M122-webgpt-data
question_id: M122
domain: manufacturing-processes
source: webgpt-data
title: 다단 신선의 단면 감소와 다이별 동력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROD_BREAKDOWN_DRAWING 행의 공정 모델·실측 연결 한계
---
# M122 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 신선 다이별 변형일의 재사용 가능 증거: 데이터·재현 패키지·수치 벤치마크

조사일: 2026-11-29. 범위: 원형 금속 선재의 고정 다이 냉간 신선 및 다단 wire breakdown. 대상 시스템: 작업물의 상태를 이산시간으로 갱신하는 제조 시뮬레이터. 이번 보고서는 모델의 일반론이 아니라 **실제로 입수하고 재사용할 수 있는 입력·관측·코드와 독립 검증 가능성**만을 중심으로 한다.

선행 보고서 확인: GitHub master의 M122/webgpt.md 전체 565행, blob SHA 817814504f15d83d660ab77d7d323aa8a0fdd95e. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M122/webgpt.md . 이 보고서에서 이미 설명한 ASM/Wright, Siebel/Avitzur 이론 및 Larsson의 강선 5조건, Radionova의 Ni 7패스, Suliga의 산업 전체전력, del Rey의 2026년 ZnAl 6패스 자료의 긴 수치표는 반복하지 않는다. 신규 데이터·코드·추가 검증에 필요한 연결만 남긴다.

판정 표기:
- **[확립]** 보존식, 측정량 정의, 또는 특정 출판 실험에서 직접 기록된 결과. 다른 재료·속도까지 보장한다는 뜻은 아니다.
- **[관행]** 널리 사용되는 측정·근사 방법으로 구현 후보. 계수의 전이 가능성은 별도 검증한다.
- **[조건부/논쟁]** 모델 가정, 역산, 외삽, 분류 오류 또는 불확도에 좌우되는 결과.
- **[제안]** 이 프로젝트의 데이터 계약과 시험 계획. 출판된 보편 기준으로 해석하면 안 된다.
- **not found**: 이번 검색/열람으로 확인하지 못했다. 자료가 세상에 존재하지 않는다는 뜻은 아니다.

검색 경로: Zenodo, Mendeley Data, AGH RODBUK, DaRUS, GitHub 저장소 및 실제 파일 목록, Wiley/MDPI/Springer, J-STAGE, Waseda 기관 저장소. 영문 검색어 wire drawing force raw data, rod breakdown motor current dataset, multi-pass drawing back tension experimental data, wire drawing open source FEM damage, wire drawing benchmark 및 일본어 역장력 신선 관련 검색을 사용했다. 일반 채팅에서 직접 웹 검색 및 GitHub 플러그인 읽기를 수행했다. 논문 출판사 403/429, 데이터 API 및 일부 PDF 스크린샷 실패가 있었으므로 색인에서 확인한 표·텍스트와 실제 다운로드한 원시 데이터를 구분한다. 이 보고서는 데이터 확보·등록 설계이지 solver 실행 또는 신규 실기 시험 완료 보고서가 아니다.

## 1. 요약: 지금 확보할 수 있는 것은 무엇인가?

**결론: 공개 실험 표로 힘 모델을 재현하고, 실제 생산 시계열로 계측 인터페이스를 검증하며, 공개 수치해석 코드로 적용 한계를 시험하는 세 갈래의 검증이 필요하다.**

새로 발견한 가장 직접적인 생산 데이터는 Pismisoglu 등의 2026년 Zenodo 자료이다. 8개의 연속 신선 블록에서 30초 간격의 전류·진동과 전체 선속도를 기록했으며 평가 스크립트까지 있다. 그러나 공개 설명에는 다이별 힘, 토크, 실효 전력, 직경 및 유동곡선이 없다. 전류를 신선일의 참값으로 쓸 수 없다. 출처: https://zenodo.org/records/21526135 .

새로 발견한 가장 직접적인 힘 벤치마크는 del Rey 등의 2025년 ZnAl15% 단일 패스 9조건 실험이다. 윤활·다이·속도에 따른 힘 평균 및 마찰 역산표가 있고, 실제 관측과 모델로 생성한 수치를 분리할 수 있다. 하지만 9조건은 연속 9패스가 아니며, 18시편 원시 하중 파일과 로드셀 교정 불확도는 확보되지 않았다. 출처: https://doi.org/10.3390/lubricants13110481 .

역장력에 대해서는 Gondo의 2019년 공개 학위논문과 Gokyu 등의 1950~1960년대 실험을 추가했다. 신선 저항과 다이 접촉압력이 달라지는 실제 근거가 있으며, 학위논문에는 하중 계측 교정 실패 사례도 나타난다. 다만 그래프를 원시 파일과 동일시하면 안 된다. 출처: https://waseda.repo.nii.ac.jp/records/46648 ; https://doi.org/10.2320/jinstmet1952.16.12_679 ; https://doi.org/10.2320/jinstmet1952.31.1_83 .

다이별 힘·입출구 장력·선속도·재료곡선·유효전력의 동기 원시파일과 완전한 교정 불확도를 모두 가진 구리 rod breakdown 공개 데이터: **not found**. 전용 공개 대회, 표준화된 train/test 힘 예측 리더보드, 범용 실측 허용오차: **not found**.

### 1.1 재사용 가능성 등급 (프로젝트 제안)

| 등급 | 의미 | 수용 가능한 주장 |
|---|---|---|
| E0 | 해석식/단위/보존법칙 | 코드 검증(verification) |
| E1 | 수치 솔버 입력 및 계산 결과 | 수치 모델 간 비교, 수렴성 및 극한 |
| E2 | 논문에 공개된 실험 평균, 표 또는 그림 | 특정 조건에서의 회고 재현, 조건부 물리 비교 |
| E3 | 다운로드 가능한 개별 시험/원시 시계열과 메타데이터 | 공개된 관측량의 반복 가능한 검증, 단 측정 경계와 독립성 확인 필요 |
| E4 | 독립 보정과 봉인된 검증 데이터, 교정·불확도·사전 판정 계약 | 특정 목적·운전영역에 대한 독립 유효성 판정 |

이 등급은 본 연구가 정한 것이고 공인 표준 등급이 아니다. 측정 불확도 및 intended use 기반 모델 신뢰도에 관한 근거: https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 . E3의 전류가 E2의 직접 측정 힘보다 물리적으로 강한 검증이라는 뜻은 아니다. 등급과 **관측량 일치 여부**를 따로 표시한다.

## 2. (a) 벤치마크에 필요한 최소 공정 경계와 측정량

[제안] 재사용 자료를 다음 세 경계에 연결한다. ① 금속이 다이 입구에서 베어링 출구까지 변형되는 경계, ② 다이 사이의 캡스턴과 장력 전달 경계, ③ 인버터/전동기 및 보조 유틸리티 전력 경계. 세 경계의 입력·출력 이름이 다른 데이터를 강제로 동일 열에 매핑하지 않는다. 문헌의 힘/역장력 정의와 생산 전류 사례: https://waseda.repo.nii.ac.jp/records/46648 ; https://doi.org/10.4028/p-g4wbpz ; https://zenodo.org/records/21526135 .

[가정] 원형 치밀한 금속, 체적 보존 소성변형, 정렬된 고정 원추 다이, 준정상 통과, 질량 유실 없음. 열변화·회복·유막 상태·탄성변형·손상은 독립 모델 없이는 예측하지 않는다. 기존 모델과 검증 경계: https://doi.org/10.1016/j.heliyon.2024.e39867 ; https://doi.org/10.3390/met9101089 .

| 변수 | 측정/데이터 연결 | 단위·분모 | 출처 URL |
|---|---|---|---|
| 입출구 직경 d0,d1 | 동일 소재 구간의 교정 직경계, 명목 다이 직경과 실제 선재 직경 분리 | m 또는 mm | https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ |
| 면적 A0,A1, 감소율 r | 원형 단면 계산, 타원도 별도 기록 | m², r의 분모는 입구 면적 | https://doi.org/10.3390/met9101089 |
| 반각 α, 베어링 길이 Lb | 단면 프로파일 측정, 압력 다이와 일반 다이를 구분 | rad, m; 입력 전체각 2α를 반으로 변환 | https://doi.org/10.3390/lubricants13110481 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ |
| v0,v1 | 각 경간 선재 자체 속도, 캡스턴 표면 속도/RPM 별도; 시간 동기화 | m/s | https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.3390/machines11020252 |
| Fb,Ff,Rdie | 입구 역장력, 출구 인발력, 다이 홀더 반력 각각 교정 힘 센서 | N, 인장력 크기는 양수 | https://waseda.repo.nii.ac.jp/records/46648 ; https://doi.org/10.2320/jinstmet1952.16.12_679 |
| μ,p,τ | Coulomb 유효 계수 μ=τ/p; 정상·전단 접촉력 독립시험 또는 별도 조건 역산 | 무차원, p와 τ는 Pa | https://doi.org/10.1243/PIME_PROC_1955_169_070_02 ; https://doi.org/10.1016/j.wear.2011.05.029 |
| Y(κ,T,εdot) | 사전 인장시험에서 얻은 진유동응력 및 소재 열·변형 이력, 패스마다 소둔 여부 | Pa, κ 무차원, T K, εdot s⁻¹ | https://www.iso.org/standard/78322.html ; https://data.mendeley.com/datasets/3cp7n6svzj/1 ; https://doi.org/10.3390/lubricants13110481 |
| I,Pel,ω,M | 전류, 전기 유효전력, 회전속도와 토크 각각 동기 취득 | A,W,rad/s,N·m | 생산 전류 예 https://zenodo.org/records/21526135 ; 전체전력 예 https://doi.org/10.3390/ma16051940 |

[확립/정의] 원형이고 위의 보존 가정을 만족할 때 다음 식은 기하와 질량 보존으로부터 유도된다.

$$
A_j=\pi d_j^2/4,\qquad r=1-A_1/A_0,\qquad
\varepsilon=\ln(A_0/A_1)=-\ln(1-r).
$$

$$
Q=A_0v_0=A_1v_1,\quad \dot m=\rho Q,\quad
\ell_1/\ell_0=A_0/A_1.
$$

Q는 금속 체적유량(m³/s), ρ 밀도(kg/m³), m-dot 질량유량(kg/s), ℓ 동일 소재 길이(m)이다. r은 무차원으로 저장하고 표시할 때만 100r%. 진변형률 ε와 퍼센트 면적 감소를 혼용하지 않는다. 문헌 연결: https://doi.org/10.3390/met9101089 ; https://doi.org/10.3390/machines11020252 .

[확립/유도] 원추 축길이 Lz=(d0−d1)/(2 tan α), 모선길이 Ls=(d0−d1)/(2 sin α). 형상계수의 축길이/모선길이 정의를 각각 쓰면 다음과 같다.

$$
\Delta_z=\frac{d_0+d_1}{d_0-d_1}\tan\alpha,\qquad
\Delta_s=\frac{d_0+d_1}{d_0-d_1}\sin\alpha.
$$

작은 각 근사에서는 tan α 또는 sin α 대신 α를 쓸 수 있으나 출판 계수의 정의를 같이 저장한다. 2019 Cu 연구 Eq.(1)의 작은 각 형상계수: https://doi.org/10.3390/met9101089 . 2025 ZnAl 연구의 인쇄 각도/기하식 일관성 문제는 4절에 명시한다.

[제안] 데이터 열 사전은 원본 표기의 단위·분모·센서 위치·측정 방법·교정 상태·raw/mean/model/inverse/digitized 여부를 보존한다. 예: force_N_mean, force_kind=holder_reaction, speed_kind=wire_measured/capstan_surface/calculated, power_kind=active_electrical/shaft/calculated/unknown. 이 이름들은 우리가 정한 인터페이스이다.

## 3. (b) 데이터로 식별 가능한 축약식과 에너지 장부

선행 보고서와 같은 기호를 사용하되 벤치마크 식별에 필요한 식만 남긴다. 표준 참고문헌의 위치: ASM Handbook 14A (2005) https://doi.org/10.31399/asm.hb.v14a.a0004008 ; R.N. Wright (2016), Wire Technology 2판 Ch. 4–5 https://doi.org/10.1016/B978-0-12-802650-2.00004-2 ; https://doi.org/10.1016/B978-0-12-802650-2.00005-4 ; Larsson, Pettersson, Korin (2024), Heliyon 10 e39867 https://doi.org/10.1016/j.heliyon.2024.e39867 ; Di Donato, Donati, Negozio (2022), Key Engineering Materials 926, 499–510 https://doi.org/10.4028/p-g4wbpz . 이 분야의 공개 표준 test suite: **not found**.

### 3.1 이상일과 잉여일·마찰일

[확립/정의] 평균 유동응력 Ybar를 독립 소재 시험으로 구한다. κ0는 입구의 누적 유효소성변형률, ε는 이상 변형률 증분이다. 균일한 변형과 해당 경화 경로를 가정하면

$$
w_{\rm id}=\int_{\kappa_0}^{\kappa_0+\varepsilon}
Y(\kappa,T,\dot\kappa)\,d\kappa,\qquad
\bar Y=w_{\rm id}/\varepsilon .
$$

w_id는 J/m³=Pa, Ybar는 Pa. 소재의 소둔·회복, 반경방향 이력 차이는 이 1상태로 검증되지 않는다. Hollomon형 Y=Kκ^n (K Pa, n 무차원, κ≥0, n>−1)이라면 이 가정에서

$$
w_{\rm id}=\frac{K}{n+1}
[(\kappa_0+\varepsilon)^{n+1}-\kappa_0^{n+1}].
$$

출처: https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.1016/B978-0-12-802650-2.00005-4 . 단순 경화곡선과 초기 항복의 차이는 독립 인장시험으로 확인할 것.

[관행] 공개 힘 표를 재현할 기준 M0는 Siebel–Kobitzsch 3항이다(무역장력, 원추 다이, α rad):

$$
w_0=\bar Y\left(\varepsilon+\frac{2\alpha}{3}
+\frac{\mu\varepsilon}{\alpha}\right),\qquad F_{f,0}=A_1w_0.
$$

두 번째 항은 잉여 변형일, 세 번째는 원추부 마찰일의 근사다. M0-L은 강선 실험에 근거한 Larsson의 베어링 길이 보정 +0.4 Ybar μ Lb/d1을 더한다. 출처: Larsson 등 Eq.(1)–(4),(21) https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ . 무변형 r=0에서 잉여항이 남고 α→0에서 마찰항이 발산하는 것은 식 자체의 한계이다. r=0 우회 경로와 극단 형상은 별도 모드로 처리한다.

[조건부] 2019 Cu-ETP 연구에서 제시한 대안 잉여변형계수는 Φ≈1+0.27Δ (해당 소재 및 Δ≥1 논의)이다.

$$
w_{\rm def}=\Phi w_{\rm id},\quad
w_{\rm red}=(\Phi-1)w_{\rm id}.
$$

출처: Santana Martinez 등 (2019) Eq.(1)–(3) https://doi.org/10.3390/met9101089 . 이는 M0의 2α/3 항과 **교체** 비교하는 후보이지 동시에 더하는 독립 항이 아니다. 해당 Φ와 μ를 서로 다른 원 논문에서 조합했을 때의 독립 검증 데이터: **not found**.

### 3.2 역장력 및 캡스턴 연결: 힘과 일의 관측량을 구별

[확립/가정 내 에너지 수지] 입구와 출구의 인장력이 각각 Fb,Ff (N)일 때 σb=Fb/A0, σf=Ff/A1 (Pa). 정지한 다이, 준정상 통과, 운동·탄성 에너지 축적 무시 조건에서

$$
P_{\rm die,net}=F_fv_1-F_bv_0
=Q(\sigma_f-\sigma_b),\qquad
R_{\rm die}=F_f-F_b .
$$

R_die는 축방향 다이 반력의 크기/부호를 인발 방향에 맞추어 정한 값이다. P_die,net (W)는 금속에 전달된 순기계 일률이다. 뒤쪽 인장력의 속도 v0가 전방 v1과 다르므로 단순히 (Ff−Fb)v1을 순일로 쓰면 안 된다. Gondo (2019), §1.5 및 Eq.(1-5)–(1-8)의 길이별 일 수지 https://waseda.repo.nii.ac.jp/records/46648 ; Gokyu, Kikkawa (1952), 역장력 실험 https://doi.org/10.2320/jinstmet1952.16.12_679 . 위 식은 정의와 정상 경계의 유도다.

[제안] 데이터 수준별 두 모델을 구현한다.
- M0+는 σf≈σb+w0. 측정 σb를 경계로 주고 역장력에 의한 접촉압력 변화를 무시한 첫 대조군. 역장력이 큰 시험에 확정 적용하지 않는다.
- M1은 Coulomb 마찰, 원추, 등방성 축대칭 slab, p≈Ybar−σ라는 가정으로 입구부터 출구까지 축응력을 푼다. 역장력에 따라 압력 및 마찰이 낮아지는 경향을 표현하는 비교용 합성 모델이다. B=μ cot α(무차원), x=ln(A0/A) (무차원)라 두면 상수 평균 유동응력에 대해

$$
\frac{d\sigma}{dx}=(1+B)\bar Y-B\sigma,\quad \sigma(0)=\sigma_b,
$$

$$
\sigma_{f,{\rm slab}}
=\sigma_b e^{-B\varepsilon}
+\bar Y\frac{1+B}{B}(1-e^{-B\varepsilon}).
$$

B→0 극한은 σb+Ybar ε. 수치 구현은 작은 B에서 expm1이나 극한을 사용한다. 여기에 M0 잉여항이나 베어링 보정을 붙일 경우 새 근사 M1-R로 이름을 달고 중복 마찰일 및 압력의 일관성을 확인한다. 이는 본 보고서의 유도/구현 제안이지 직접 출판된 Avitzur 전체 식과 동일하다는 주장이 아니다. 비교 근거: Wright Ch.5 https://doi.org/10.1016/B978-0-12-802650-2.00005-4 ; Avitzur 계열의 다단 적용 https://doi.org/10.4028/p-g4wbpz ; 1952 역장력 실험 https://doi.org/10.2320/jinstmet1952.16.12_679 . p<0, 항복 이상의 출구 응력, 고속 윤활 변화의 경우 단순 slab의 전제가 맞지 않는다. M1-R 합성식 자체의 독립 공개 검증: **not found**.

[관행/조건부] 캡스턴의 접촉 한계는 이상 유연 선재의 감김 마찰 관계 T_high/T_low≤exp(μc θ)로 점검할 수 있다. θ rad, T는 N, μc는 캡스턴 유효 계수이다. 등호는 이상적인 미끄럼 한계이며 모든 정상 운전에서 강제하지 않는다. 다이의 μ와 캡스턴의 μc를 같은 숫자로 두지 않는다. 근거: https://doi.org/10.4028/p-g4wbpz . 실제 다단 슬립·장력 동적 계측을 포함한 공개 시계열: **not found**.

### 3.3 이산시간과 전력: 30초 기록이 곧 다이 체류시간은 아니다

[제안/유도] Δt(s) 동안 통과 금속 체적 ΔV(m³)를 실제 유량 적분 및 남은 작업물 질량으로 제한한다. 준정상 한 스텝이라면

$$
\Delta V=\min(Q\Delta t,m_{\rm remaining}/\rho),\quad
\Delta m=\rho\Delta V,\quad
\Delta W_{\rm die}=(\sigma_f-\sigma_b)\Delta V.
$$

W_die는 J. 질량당 일 e_die=W_die/m (J/kg), kWh/t로 환산은 e_die/3600 (1 kWh=3.6×10⁶ J, 1 t=1000 kg). 스텝 중 유량·경계가 크게 바뀌면 적분/서브스텝을 사용한다. 작업물 상태에는 d, ℓ, κ, 온도와 누적 일, 패스 ID를 저장하여 재시작 때 이미 처리한 질량에 중복 부과하지 않는다. 물리 경계 근거: https://doi.org/10.3390/machines11020252 ; https://waseda.repo.nii.ac.jp/records/46648 . 상태·스텝 정의는 본 프로젝트 제안.

[확립/정의] 축 기계 전력은 P_shaft=Mω; 전기 입력의 유효전력은 모든 상의 순간전력 합을 시간 평균한 값으로 정의한다.

$$
P_{\rm el}=\frac{1}{T_w}\int_0^{T_w}
\sum_j v_{{\rm elec},j}(t)i_j(t)\,dt .
$$

T_w는 계측 창(s), 전압 V, 전류 A. 균형 정현파 3상일 때만 P_el=√3 V_LL I_line PF라는 축약이 가능하다. 인버터·고조파·부하 및 효율을 모르면 전류 한 채널로 유효전력을 확정할 수 없다. 이 정의는 전력의 수학적 정의 및 조건 내 유도이다. 산업 기계의 전체 전력/부하율 데이터 사례: https://doi.org/10.3390/ma16051940 ; 전류만 제공된 실제 데이터: https://zenodo.org/records/21526135 .

[제안] 전력 예측은 경계별 P_shaft,η(효율), P_aux(보조기기)와 대기·가속 손실을 분리한다. 예를 들어 정상 motoring 조건에서 P_el≈P_shaft/η+P_aux. 캡스턴에 전달된 경간 장력의 일이 이중 집계되지 않도록 한다. 공급사 효율맵/전력계 교정/회생 조건 확인 전에는 계산 전력으로 표시한다. 다이 마찰 식별값의 전력 독립 검증: **not found**.

## 4. (c),(d) 신규 공개 실험 힘과 계수: 자료 단위로 검증

### 4.1 D01 — ZnAl15% 9조건: 실측 평균 힘과 마찰 역산의 차이

J.C. del Rey, G. Guerrero-Vacas, E. Ochoa-Rodríguez, O. Rodríguez-Alabanda (2025), Lubricants 13(11), 481, Effect of Die Design and Lubricant on ZnAl15% Wire Drawing: An Experimental Approach with Pressure/Hydrodynamic and Conventional Drawing Dies. DOI https://doi.org/10.3390/lubricants13110481 ; 원문 https://www.mdpi.com/2075-4442/13/11/481 .

[확립/특정 실험] L9 설계의 9조건, 조건별 2시편(합계 18), 약 3 m 열처리 시편, 명목 d0=2.18 mm→d1=2.00 mm. 실측 출력 직경은 1.97–1.99 mm. 시험 속도 0.16, 0.22, 0.28 m/s. 일반 다이의 전체각 15°, 두 압력 다이의 전체각 9°. 윤활제 세 종류, 다이 세 종류, 속도 세 종류이다. 다음 표는 Table 2,5,6의 관측 및 역산 수치를 구분해 재배열한 것이다. 조건별 원시 파일이 아닌 출판 평균이다. 출처: https://www.mdpi.com/2075-4442/13/11/481 .

| Run | 윤활 | 다이 | 속도 m/s | 실제 d1 mm | 관측 평균 힘 N | 역산 μ(인장 항복값 사용) | 역산 μ(재료식 사용) |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | Multidraw AL WM | 일반 | 0.16 | 1.98 | 338.75 | 0.112 | 0.140 |
| 2 | Multidraw AL WM | P19.38 | 0.22 | 1.97 | 344.01 | 0.104 | 0.125 |
| 3 | Multidraw AL WM | P_H3F | 0.28 | 1.97 | 321.13 | 0.092 | 0.112 |
| 4 | Multipress PEK | 일반 | 0.22 | 1.98 | 334.78 | 0.109 | 0.136 |
| 5 | Multipress PEK | P19.38 | 0.28 | 1.97 | 327.25 | 0.095 | 0.115 |
| 6 | Multipress PEK | P_H3F | 0.16 | 1.99 | 335.14 | 0.096 | 0.116 |
| 7 | Besal 35 | 일반 | 0.28 | 1.98 | 347.46 | 0.118 | 0.147 |
| 8 | Besal 35 | P19.38 | 0.16 | 1.98 | 321.66 | 0.091 | 0.110 |
| 9 | Besal 35 | P_H3F | 0.22 | 1.97 | 379.43 | 0.123 | 0.146 |

출처: 위 논문 Tables 2,5,6. 9개는 서로 다른 시험 조건이며 연속 9패스의 경화 이력은 아니다. Figure 6은 시험 하중 이력의 그림 위치, Table 5는 평균 힘·출구 치수·온도 측정값, Table 6은 힘과 소재 응력 가정으로 계산한 마찰계수 위치이다.

[조건부] 두 역산 μ 범위는 각각 0.091–0.123 및 0.110–0.147이다. Table 6의 재료 응력 입력은 181.20 MPa와 207.98 MPa. 따라서 소재 응력 가정에 따라 마찰의 추정값도 달라진다. 181.20 MPa를 해당 패스의 독립 평균 유동응력으로 무조건 읽지 않는다. Table 4의 인장 변형률속도에 따른 재료 모델 계수도 신선 속도 전 범위에서 독립 검증된 계수는 아니다. 출처: https://doi.org/10.3390/lubricants13110481 .

**계측·불확도:** Lorenz K-14 힘센서, LCV 계열 신호처리, VS3 소프트웨어가 보고되며 센서는 다이 지지부에 연결된다. 기기 제품군의 하중 범위와 측정 시스템의 실제 불확도는 다르다. 두 시편의 반복 산포가 보고되더라도 센서 바이어스와 교정 불확도가 아니다. 하중 교정 성적서, 적용 하중에서의 분해능·확장불확도, 개별 시험 파일, 실제 입출구 역장력 시간 이력: **not found**. 이 값은 우선 holder_reaction/unknown으로 태그하고, 역장력 무시가 입증된 뒤에만 Ff로 승격한다. 출처: 위 논문의 실험방법 및 Fig.6; 계측 원칙 https://doi.org/10.59161/JCGM100-2008E .

**발견된 데이터 품질 문제 (본 보고서 교차 점검):**
1. Table 6은 각도 2α(°) 열에 15/9를 두고 2α(rad) 열에 0.13/0.08을 두었다. 실제로 15°/2×π/180≈0.13090, 9°/2×π/180≈0.07854이므로 rad 열의 숫자는 반각에 해당한다. 원래 표를 보존하면서 normalized_semi_angle_rad 열을 명시적으로 만든다.
2. Eq.(3)의 인쇄 기하 관계에 d0+df가 분모 길이로 등장하는 부분은 실제 원추 모선 길이 (d0−df)/(2 sin α)와 맞지 않는다. 명목 직경 2.18/2.00 mm를 써서 Δs≈3.03 및 1.82를 계산하면 Table 6의 값과 맞는다. 원본 수식과 교정 제안의 차이를 기록하고 저자 확인 전 원본을 조용히 덮어쓰지 않는다.
3. L9은 3×3×3=27 전체 조합을 채우는 설계가 아니다(9개의 고유 조건). 속도·윤활·다이 간 상호작용을 자유롭게 식별하기 어렵다. 저자 회귀의 설명력도 제한적(R² 33.11%로 보고). 따라서 다이별 μ를 현장 전체 구간의 상수로 취급하지 않는다.
근거: https://www.mdpi.com/2075-4442/13/11/481 Table 6, Eq.(3), 통계분석 절. 1–2의 수치 변환은 본 보고서의 기하 계산이며 저자 정정이 확인되었다는 뜻은 아니다.

입수 방법: DOI 원문에서 Tables 2,4,5,6 및 Fig.6을 저장하고 표의 각 셀에 원본 위치를 기록한다. 표를 공개 다운로드 가능한 raw CSV로 오인하지 말 것. 파일 크기: 논문 PDF의 실제 다운로드 크기 **not found**, 관측 데이터 크기 9개 조건 평균/18개 시편 실험. 공개 열람과 데이터 재배포 권한을 구분하며 개별 원시 데이터의 별도 명시 라이선스 **not found**. 검증 가능: 동일 조건 평균 힘과 형상 변화, 마찰 역산의 민감도. 검증 불가: 연속 다단, 독립 μ, 개별 시편 분산의 완전 추정, 다이별 실제 전력, 산업 Cu의 물리 정확도. E2.

### 4.2 D02 — 고속 Cu-ETP: 마찰 최저점이 윤활에 따라 이동

G.A. Santana Martinez, E.F. dos Santos, L.K. Kabayama, E.S. Guidi, F.A. Silva (2019), Metals 9(10), 1089, Influences of Different Die Bearing Geometries on the Wire-Drawing Process. https://doi.org/10.3390/met9101089 ; https://www.mdpi.com/2075-4701/9/10/1089 .

[확립/특정 실험] 실제 힘의 위치는 Fig.3. Cu-ETP 99.94%, 초기 연질 0.50→0.45 mm, PCD C형 다이, 전체각 10°, 베어링 출구 직경의 35%, 속도 범위 0–25 m/s로 표시된다. 면적 감소율은 19%. 광유 윤활에서 최소 힘 11.60 N가 11.99 m/s에서 기록되었고, 수용성 윤활의 최저 유효 마찰계수 0.026은 24.20 m/s에서 역산되었다. 속도별 전체 숫자 원시표는 **not found**. 광유와 수용성 윤활의 최저점을 섞어 하나의 일반 계수로 사용하지 않는다. 출처: 위 논문 Sec.2–3, Fig.3.

[조건부] FE에 넣은 역산 계수 후보는 0.136/0.046/0.090/0.026. 이후 각도 14°/18°, 곡면 베어링 비교 등은 FE 해석 조건으로서 실제 Fig.3의 측정 다이 전체각 10°와 분리한다. 논문의 해석된 응력 분포 그림을 독립 실측 응력으로 취급하지 않는다. 논문에 기재된 탄성계수 E=14 GPa는 그 재료시험 결과로 기록하되 일반 Cu 입력값으로 채택하지 않는다(시험 셋업/컴플라이언스의 독립 확인: not found). 실측 힘으로 계수를 역산한 뒤 힘을 비교하는 절차의 독립성도 제한적이다. 출처: https://doi.org/10.3390/met9101089 .

입수: 원문 Fig.3 그림과 Fig.2/ Table 2의 FE 형상; 저자 기관 저장소 https://repositorio.unesp.br/entities/publication/16848f87-e322-45db-a9b1-8b6d1eda9861/full . 공개 접근 가능한 실험 그림. 원시 CSV, 전체 점수, 로드셀 적용 범위의 교정 불확도, 그림의 픽셀 디지타이징 불확도, 모델 파일 및 별도 데이터 라이선스: **not found**. 본 보고서에서 그림 디지타이징 미실시. E2(그림 및 저자 명시 앵커). 검증 가능: 윤활/속도에 따른 힘의 변화와 상수 μ 근사의 실패 조건. 검증 불가: 원래 재료 상태가 다른 대직경 rod breakdown의 힘, 실제 전력, 잔류응력의 독립 실험 정확도.

비슷한 저자군의 2020 Metals 10(1),105 https://doi.org/10.3390/met10010105 및 기존 M122의 2022 IJAMT https://doi.org/10.1007/s00170-021-08172-2 와 조건이 겹칠 수 있다. 원 시험 ID·원시 파일의 동일성은 **not found**. 서로 다른 연도 논문을 자동으로 독립 표본 세트로 세지 않는다.

### 4.3 D03 — 역장력 실험 및 공개 학위논문: 측정 경계와 실패 사례

Shiori Gondo (2019), Waseda University 박사학위논문, 기관 리포지터리 https://waseda.repo.nii.ac.jp/records/46648 ; 원문 PDF https://waseda.repo.nii.ac.jp/record/46648/files/Honbun-8119.pdf ; 영구 식별자 http://hdl.handle.net/2065/00062469 . PDF 약 12.3 MB(리포지터리 표기). 파일 공개 열람; 원 데이터의 별도 재배포 라이선스 및 부속 데이터 다운로드: **not found**.

자료별 위치:
- §1.5, Eq.(1-1), (1-5)–(1-8): 전·후방 인장력과 다이 저항, 길이 기준 일의 정의. 벤치마크 관측량 연결에 활용.
- Fig.1-8,1-9(인쇄 p.14): 역사적 강선 역장력 시험 인용. 탄소강 0.6%C, 1.79 mm→1.60 또는 1.55 mm, 저속 56 mm/min, 역장력 응력비 20/40/60/80/93% 조건. 역사 자료 힘 축의 단위/보정은 원 논문과 대조 필요. 그림의 모든 원시 점 수와 교정 오차: **not found**.
- Fig.1-11(인쇄 p.16): ETP 구리 15.1→13.5 mm, 속도 0.3 mm/s, 역장력 응력 0/78/167 MPa에 대한 접촉압력 비교. 구간별 압력의 원시 점·불확도: **not found**. 제3의 역장력 조건을 모델의 압력 변화 방향 검증에 사용할 후보.
- Chapter 4 Table 4-1/4-2와 Fig.4-11(인쇄 p.95): 다단 신선 계산·실험의 하중 비교 위치. 일부 모델 조건은 초경이 아닌 재료 모델의 입력값과 유한요소 해석 설정이므로 실측으로 분류하지 않는다. 특히 2패스 실험 하중은 계측기 교정 문제로 확보되지 않았다는 저자 설명이 있다. **missing_reason=calibration_failure**로 기록하고 0 N으로 채우거나 인접 평균을 검증 정답으로 사용하지 않는다.
- §4.3.1의 역장력 비율에 따른 누적 변형률 한계 논의는 해당 시험·형상·경로에 종속된다. 파단 관측이 없이 시험이 종료된 경우는 right-censored로 기록하는 것이 본 보고서의 제안이다. 실제 공장 전이 한계는 **not found**.

출처: 위 학위논문. PDF 텍스트 열람에 성공했으나 페이지 이미지 스크린샷 요청은 실패했다. 위 그림은 위치와 본문 설명을 기록한 것이고 실제 곡선을 본 보고서에서 픽셀 단위 확인하거나 정확한 N으로 복원하지 않았다. Chapter 4의 실제 힘 파일, 전체 실험 속도/장력 이력, 센서 불확도 및 교정 실패의 원인 분석 세부: **not found**. E2 후보.

원전 추적:
| 원 연구 | 공개 입수 위치 | 검증에 유용한 측정 | 미확인 |
|---|---|---|---|
| Gokyu & Kikkawa (1952), Journal of the Japan Institute of Metals 16(12),679–682 | https://doi.org/10.2320/jinstmet1952.16.12_679 ; J-STAGE 무료 PDF 약 650 kB | 역장력 증가와 전방 힘, 다이 압력 및 마찰 감소 관계 | 숫자 전체표, 센서 교정·단위 추적 |
| Gokyu & Oyama (1953), 같은 저널 17(1),40~ | https://doi.org/10.2320/jinstmet1952.17.1_40 | 역장력 관련 후속 실험 | 원시 이력, 현대 단위 교정 |
| Gokyu, Fukuyama & Iwata (1953), 같은 저널 17(1),43–47 | https://doi.org/10.2320/jinstmet1952.17.1_43 ; 공개 PDF 약 857 kB | 산업 신선기의 역장력/냉각 조건 비교 | 단계별 실제 kW 원시 파일 |
| Gokyu, Kishi & Ninomiya (1967), 같은 저널 31(1),83~ | https://doi.org/10.2320/jinstmet1952.31.1_83 | 구리 다이 접촉압력 분포 | 압력 센서 교정, 원시 표 |

원 연구의 공개 페이지·초록과 Gondo의 재인용을 확인하였다. 원전 PDF 모든 표·그림의 독립 대조는 이번 조사에서 미완료이며 각 PDF의 개별 데이터 재배포 라이선스도 **not found**. 이 표의 숫자는 서지 및 페이지에 표시된 파일 크기이다. 1952년 결과는 역장력에 따른 압력 변화가 없는 M0+의 구조적 약점을 시험할 근거이며 1952년 장비의 계수를 오늘날 전체 설비에 옮기라는 의미가 아니다.

### 4.4 선행 보고서 자료의 등록 상태만 재정리

이미 M122에 수치표가 있는 자료는 이 보고서에서 추가 데이터인 것처럼 세지 않는다. 출처와 재사용 결손을 명시한다.

| ID | 선행 자료 | 정확한 위치/크기 | 관측량 | 한계/라이선스 |
|---|---|---|---|---|
| B01 | Larsson et al. (2024), Heliyon 10 e39867 | Tables 1,3,5, 5개 형상 조건 https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ | 강선 단일 패스 평균 힘 N, 소재 항복, 실측 다이 형상 | 2개 센서 0–30 kN, 오차 <1%의 기준 불명; raw 요청형/다운로드 not found; 데이터 재배포 별도 권리 not found |
| B02 | Radionova et al. (2023), Machines 11(2),252 | Tables 2,4,5 및 Figs.8,9, Ni 7패스 https://www.mdpi.com/2075-1702/11/2/252 | 패스별 관측 평균·SD·최소·최대 N | 속도/전력은 계산 열, 9800 N은 센서 용량; raw 및 교정 not found; 데이터 재배포 별도 권리 not found |
| B03 | Di Donato et al. (2022), KEM 926 | Table 1, Fig.5 이후 https://doi.org/10.4028/p-g4wbpz | Cu 다단 경로, 소재 시험, 계산 장력 | 계산 장력은 관측이 아님; 개별 하중 원시 및 별도 데이터 라이선스 not found |
| B04 | Suliga et al. (2023), Materials 16,1940 | Figs.10–11, Table 1 https://doi.org/10.3390/ma16051940 | 산업 전체 전력 비교, 모터 부하율 | 표의 계산 kW와 실제 측정 구분; 패스별 활성전력·계측기 교정 not found |
| B05 | del Rey et al. (2026), CIRP J. Manufacturing Science and Technology 67,29–47 | Tables 6,7,13, ZnAl 6패스 https://doi.org/10.1016/j.cirpj.2026.02.014 | 실제 평균 인발력과 순차 소재 연화 이력 | 별도 건조 저속 역산 μ와 실제 패스 역산 μ의 차이; raw/불확도/별도 데이터 권리 not found |

자세한 실험 수치·기존 재현 계산은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M122/webgpt.md 를 참조한다. 원 연구의 E2 수준을 넘는 새 증거가 아닌 항목은 그 상태를 유지한다.

## 5. 실제 다운로드 가능한 데이터 패키지 — 공개 파일과 권리

### 5.1 D04 — 8블록 생산 시계열: 전류/진동과 평가 누출

Ahmet Pismisoglu, Erkan Caner Ozkat, Mehmet Konar (2026), Zenodo Dataset v1, Multi-Block Vibration and Motor-Current Dataset from an Industrial Wire-Drawing Machine, 게시 2026-07-24. https://zenodo.org/records/21526135 ; https://doi.org/10.5281/zenodo.21526135 . 연결 논문 Account for Evaluation Leakage in Vibration-Based Wire-Drawing Machine Diagnosis; 이번 조사에서 학술지/권호/동료심사 출판 상태 **not found**.

| 등록 항목 | 공개 메타데이터로 확인한 값 |
|---|---|
| 기간 | 2026-01-07~2026-02-26 |
| 레코드 | 47,706, 활성 생산일 33일 |
| 이력 | 유지보수까지 운전한 3개 에피소드 |
| 블록 | 2~9, 8개 |
| 간격 | 30 s |
| 신호 | timestamp, 각 블록 motor current, RMS vibration velocity, RMS acceleration, peak acceleration, 전체 line speed |
| 데이터 파일 | dataset.xlsx, 10.2 MB, MD5 d38d88e474b40e791b96290ad6565295 |
| 설명 | README.md, 3.4 kB |
| 코드 | 6개 Python 스크립트: e da가 아니라 eda_figures.py, eval_comparison.py, eval_multimodal.py, figures_final.py, makale3yeni_v2.py, protocolB_details.py |
| 입수 | Zenodo의 개별 Download/Download all |
| 라이선스 | 페이지에 Rights/License 항목은 있으나 이번 열람에서 구체 값 확인 실패; 데이터·코드 라이선스 **not found**, 별도 확인 전 재배포·제품 내 코드 복제 보류 |

모든 수치 및 파일명 출처: https://zenodo.org/records/21526135 . 레코드 페이지의 누적 다운로드 데이터량은 실제 단일 데이터셋 파일 크기가 아니다. 페이지 및 파일 목록은 확인했지만 xlsx/README 원문 다운로드·파싱과 스크립트 실행은 이번 조사에서 미실시. 파일의 센서 단위·샘플 정의·결측률·중복 타임스탬프·정확한 에피소드 경계·교정 정보와 버전별 내용은 원시파일 확인 필요: **not found**.

[제안] 데이터 입수 시 다음 순서:
1. 원본 파일 읽기 전용 보존 및 제공 MD5 대조, 별도 SHA-256 계산, DOI/v1과 획득일 기록.
2. 시트명/열명/단위/타임존/중복 시간/센서 고정값과 결측을 보고. 30초마다 단일 순간 읽기인지 구간 평균인지 구분한다.
3. 에피소드 전체로 훈련/검증 분리; 무작위 행 분할 금지. 세 에피소드에서 검증 가능한 그룹 수가 작다는 점을 명시하고 에피소드별 성능을 함께 기록한다. 유지보수 이후의 정보를 앞선 예측 특징에 섞지 않는다. 이 데이터의 저자도 평가 누출을 연구 주제로 명시했다. 출처: https://zenodo.org/records/21526135 .
4. 전류 모델이 목적이면 실제 장비에서 사전 식별한 I=f(토크,속도,전압,운전모드) 또는 보정 데이터가 필요하다. 전류 예측은 A 단위로 채점하고 힘 N/전력 W와 구분한다. 실제 속도는 전체 라인 선속도인지 각 블록의 실제 선속도인지 원자료에서 확인한다.
5. 스크립트의 패키지 버전·seed·데이터 분할·라벨 정의를 고정 후 재현. 논문 결과를 실행했다고 표시하지 않는다.

**검증 범위:** 데이터 설명상 E3 후보(원시파일을 열어 확정하기 전), 생산 시간축과 블록 ID의 연결, 경향/운전상태/전류 관측의 평가 코드. 실제 P_el, Ff, Fb, 직경 감소, 재료의 독립 Y, μ, 다이 기계일 및 발전·회생 조건은 공개 설명에서 확인되지 않음: **not found**. 물리 힘 모델의 정답지로 쓰지 않는다. 블록 1의 관측도 명시적으로 없다.

### 5.2 D05 — 독립 소재 상태 데이터 후보: Guelton Mendeley

Nicolas Guelton (2019), Mendeley Data, v1, https://data.mendeley.com/datasets/3cp7n6svzj/1 ; DOI https://doi.org/10.17632/3cp7n6svzj.1 . 파일 Experimental results.zip, 18.3 KB, CC BY 4.0으로 등록. 냉간 인발·선택적 전기화학 용해·인장시험 관련 실험 파일이라고 설명되어 있다. 관련 연구: Guelton & François (2020), Metallurgical and Materials Transactions A 51, 1602–1613 https://doi.org/10.1007/s11661-020-05640-4 ; 같은 저자군/저널 51, 1543–1566 https://doi.org/10.1007/s11661-019-05613-2 . 이 두 논문의 모든 표가 ZIP과 정확히 일치하는지: **not found**.

입수: Mendeley Data 페이지에서 버전 1 ZIP 다운로드, CC BY 4.0 표시 및 버전 고정. 데이터 파일 실제 해제 및 파싱 미실시. 정확한 소재 종류별 시편 수, 변형률–응력 열 및 실험 조건의 완전성, 교정 불확도, 패스별 힘 및 전기 전력: **not found**. [제안] 인장 결과의 원자료 및 해당 합금의 초기 변형 이력이 실제 들어 있음을 확인한 경우에만 재료 모듈의 독립 입력으로 사용한다. 동종 재료의 경화 상태 추적 후보이지 Cu rod breakdown의 다이별 힘 검증 데이터가 아니다. CC BY 라이선스 원문 https://creativecommons.org/licenses/by/4.0/ . E3 소재 후보.

### 5.3 D06 — 다단 복합 선재 시뮬레이션 패키지

Piotr Pabich (2025), AGH RODBUK, v1.1, https://doi.org/10.58032/AGH/IAZ7XN ; https://agh.rodbuk.pl/dataset.xhtml?persistentId=doi%3A10.58032%2FAGH%2FIAZ7XN . 등록된 ZIP 약 71.6 MB. 철강/Ti 계열 이종 복합소재의 압연과 다단 신선 계산/조직 및 기계적 성질 관련, 주요 직경 1 mm 및 0.3 mm. 관련 논문 (2025), Metallurgical and Materials Transactions A https://doi.org/10.1007/s11661-025-07999-8 . 정확한 전체 저자 목록은 DOI 원문에서 재확인 필요.

입수: DOI 기관 저장소에서 ZIP과 metadata를 같은 버전으로 획득. 저장소 직접 열람이 제한되어 검색 색인의 메타데이터를 확인한 상태이며 개별 파일 열람/실행 미실시. 정확한 솔버/재료 및 각 단계 원시 힘 열, 시험 개수, 기계적 성질의 불확도, 라이선스: **not found**. 조건부 활용: 다단 소재 변경에 대한 입출력 데이터 계약의 사례, 이종 재료의 계면 상태/구성모델 시험. 균질 단일 금속 모델의 정답으로 쓰면 안 된다. E1/E3 후보(실제 raw 분류 전).

### 5.4 D07 — 무다이 및 회전 가공 자료: 잘못된 전이 방지용

Kapusta (2026), AGH RODBUK, https://doi.org/10.58032/AGH/CKVMSB , 등록 자료 약 3.1 MB, 형상·각도 및 QForm 관련 문서. Kapusta & Milenin (2026), https://doi.org/10.58032/AGH/SYRAQQ , 약 7.5 MB, ZnMg의 회전/무다이 신선 관련 형상·거칠기·해석 자료. DOI를 통한 다운로드 후보이며 두 패키지의 실제 파일 내용·개별 라이선스·전체 시험 수·계측 불확도: **not found**. 원자료 미실행.

[제안] 고정 원추 다이의 M0/M1에 적용하지 않는다. 공정 타입과 형상 역할을 잘못 연결하지 않는 음성 대조군, 또는 소재 상태/표면 관측 데이터 계약의 참고 자료로만 분류한다. QForm 프로젝트 파일의 공개 여부와 상용 솔버 자체 라이선스를 구분한다. 독립적으로 실행 가능한 오픈소스 무다이 신선 계산 패키지: **not found**.

### 5.5 D08 — 인접 금속성형의 벤치마크 형식은 재사용, 물리 데이터는 전이 금지

Sebastian Baum, Heinzelmann 등 (2026), DaRUS RDDAC, https://doi.org/10.18419/DARUS-5589 ; 코드 https://github.com/BaumSebastian/RDDAC . 데이터셋은 판재 딥드로잉 및 절단, DP600, 약 9,000 HDF5 레코드와 18개 조건군(두 형상×세 블랭크홀더 힘×세 윤활 패턴), 조건군당 최대 약 500회, sample.zip에 18개 예제. 메타데이터의 힘 수준은 100/300/500 kN. 데이터 라이선스 CC BY 4.0; 코드 별도 라이선스, 총 압축 다운로드 바이트, 실제 불완전 레코드 수: **not found**. 입수: DOI 페이지에서 sample.zip과 공정 파라미터 파일 먼저 확인한 뒤 전체 HDF5 및 코드 버전 획득. 센서별 누락 가능성을 메타데이터/유효성 표시로 처리하는 구조를 확인할 후보이며 이번 실행은 미실시.

[제안] 다음 부분만 재사용: 원시 파일 ID와 공정 파라미터 별도 연결, 전체 조건 매트릭스, 작은 샘플 번들, 반복 시험 및 결측 표시. 판재 블랭크홀더 힘은 선재 다이 힘이 아니며 DP600 판재의 실측 분포는 Cu 선재의 검증 범위가 아니다. 출처: https://doi.org/10.18419/DARUS-5589 . 전용 wire drawing force prediction 공개 대회·공식 리더보드: **not found**. 단순 금속성형 공통 키워드만으로 직접 벤치마크를 늘리지 않는다.

## 6. 오픈소스 도구와 재현 패키지 — 실제 파일까지 점검

### 6.1 S01 — Whelan 등의 유한체적 신선 손상 프레임워크

A. Whelan, T. Tang, V. Pakrashi, P. Cardiff (2025), International Journal for Numerical Methods in Engineering 126, e7640, A Finite Volume Framework for Damage and Fracture Prediction in Wire Drawing. https://doi.org/10.1002/nme.7640 . 공개 코드 저자 포크 https://github.com/awhelanUCD/solids4foam . 논문은 OA CC BY 표시, 논문 권리와 코드 권리 별개. 접근 제한으로 출판사 색인 및 공개 저자 페이지의 본문을 함께 조사했다. https://www.researchgate.net/publication/387720207_A_Finite_Volume_Framework_for_Damage_and_Fracture_Prediction_in_Wire_Drawing .

[확립/실제 GitHub 플러그인 읽기 결과] 기본 branch master, 조사 시점의 tree 조회에 나타난 SHA fb7a867665d790f1098aa2474c5b28935aa76b0e, 재귀 tree 3471개 항목, truncated=false. GitHub repo size 47648 KB(저장소 메타데이터; ZIP 다운로드 크기가 아님), license=null. 출처: https://api.github.com/repos/awhelanUCD/solids4foam ; https://api.github.com/repos/awhelanUCD/solids4foam/git/trees/master?recursive=1 .

| 실제 확인 경로 | 재사용 의미 |
|---|---|
| README.md | 손상/파괴 모델과 지원 환경 |
| thesisCases/GTN_axiNotched | Gurson–Tvergaard–Needleman 축대칭 노치 시편 |
| thesisCases/Lemaitre_axiNotched, Lemaitre_flatNotched | Lemaitre 손상 모델 시험 케이스 |
| thesisCases/noDamage_axiNotched | 손상 없는 대조군 |
| thesisCases/phaseField_flatNotched | phase-field 예제 |
| 각 케이스의 Allrun, constant/mechanicalProperties, createDataVisualisation | 실행·물성·비교 그래프의 입력/후처리 |
| Lemaitre_axiNotched/createDataVisualisation/abaqusDispForce.txt | 비교용 Abaqus 수치 결과 파일; 실험 원시 힘으로 사용 금지 |
| docs/images/wireDrawing.gif | 신선 시각 자료 경로; 계산 케이스 아님 |

출처: https://github.com/awhelanUCD/solids4foam/tree/fb7a867665d790f1098aa2474c5b28935aa76b0e/thesisCases ; https://github.com/awhelanUCD/solids4foam/blob/fb7a867665d790f1098aa2474c5b28935aa76b0e/README.md ; 위 재귀 API.

**중요한 재현 결손:** master 재귀 tree에서 draw/extrus 경로를 검색한 결과 wireDrawing.gif 이외에 이름으로 확인 가능한 완전한 wire drawing 입력 케이스를 찾지 못했다. 논문의 신선 결과를 바로 실행할 수 있는 패키지, 정확한 버전·메시·해석 스크립트·전체 출력: **not found**. 이는 확인한 master 경로의 검색 결과이며 모든 다른 브랜치/다른 아카이브에 파일이 없다는 결론은 아니다. 소스는 실제 빌드/실행하지 않았다.

**라이선스:** 루트에 LICENSE가 확인되지 않았고 API license=null. 실제 읽은 linearLemaitreDamage.C 헤더는 GPL-3.0-or-later라고 명시한다. https://github.com/awhelanUCD/solids4foam/blob/fb7a867665d790f1098aa2474c5b28935aa76b0e/src/solids4FoamModels/materialModels/mechanicalModel/mechanicalLaws/linearGeometryLaws/linearLemaitreDamage/linearLemaitreDamage.C . GPL이 표시된 파일과 전체 포크/모든 외부 시험 입력의 권리를 동일시하지 않는다. 상위 프로젝트 https://github.com/solids4foam/solids4foam 및 라이선스 https://www.gnu.org/licenses/gpl-3.0.html . 직접 라이브러리 결합·배포 전 별도 라이선스 확인. 본 연구에서는 독립 프로세스/파일 기반 수치 대조 방식만 제안한다.

**호환성 결손:** 포크 README는 OpenFOAM.com v2012와 OpenFOAM-9에 대한 비호환을 명시한다. 루트의 Dockerfile 존재만으로 해당 환경에서 신선 모델 실행이 보장된다고 해석하지 않는다. https://github.com/awhelanUCD/solids4foam/blob/fb7a867665d790f1098aa2474c5b28935aa76b0e/README.md .

입수 예시(실행 미검증):

    git clone https://github.com/awhelanUCD/solids4foam.git
    cd solids4foam
    git checkout fb7a867665d790f1098aa2474c5b28935aa76b0e
    # README의 지원 버전과 의존성을 먼저 확인
    # thesisCases의 소형 노치 예제 및 비교 파일부터 재현

### 6.2 S01 논문의 수치 벤치마크와 실제 파단 비교를 분리

[조건부] Section 4.7 Fig.19는 재료를 통과시키는 격자 층 추가 방식과 Lagrangian 방식의 **수치 비교**이다. 저자 설정의 45 mm/150 ms 이동에서 초기 및 종료부의 영향, 메시·접촉력 진동이 나타난다. 약 20 ms 이후의 유사 응답과 약 140 ms 이후 유한 시편 끝단 영향은 해당 계산 조건의 결과이지 공장 신선의 시간상수나 보편적인 안정화 시간은 아니다. 저자의 실행시간 279 s vs 783 s 역시 해당 계산기/설정에 종속된다. 출처: https://doi.org/10.1002/nme.7640 Sec.4.7, Fig.19 .

Section 5.2 Table 7의 예시 형상: 선재 13 mm, 출구 다이 12.33 mm(약 10% 면적 감소), 다이 반각 6°, 시편 길이 30 mm. 계산 시작을 위해 겹침 상태가 사용되고 초기 2 mm 변위에서 손상 진전을 억제한 설정이 보고된다. 이와 같은 수치 초기화 조건은 실제 공정 데이터가 아니다. 출처: https://doi.org/10.1002/nme.7640 .

Section 5.4 Table 15에는 Roh 등의 실험으로부터 인용된 15개 각도/감소율 조합의 파단 유무가 있다. 공개 저자 페이지 렌더링을 기준으로 추출한 조건 분류(원전의 독립 대조 미완료):

| 면적 감소율 | 시험된 반각 ° | 파단이 보고된 반각 ° |
|---:|---|---|
| 20% | 2,4,6,8,10,12,14,16 | 12,14,16 |
| 36% | 4,6,8,10,12,14,16 | 12,14,16 |

출처: https://doi.org/10.1002/nme.7640 Table 15 ; https://www.researchgate.net/publication/387720207_A_Finite_Volume_Framework_for_Damage_and_Fracture_Prediction_in_Wire_Drawing . 원전 원시 파일, 원 실험 전체 입력 역사, 하중의 계측 불확도, 원 출판 서지 및 완전한 시험 조건: **not found**. 위 분류는 후속 논문의 표이며 실제 원자료가 아니다. 논문 해석에 쓰인 μ=0.08, 역장력 응력 20 MPa 등의 조건을 실험에서 직접 측정한 값으로 등록하지 않는다. 여러 손상법의 파단 경계 예측은 일치하지 않을 수 있으며 해당 연구의 검증 결과를 모델 간 범위 비교에 사용한다.

[제안] 파단 유무를 힘의 오차와 별개의 분류 벤치마크로 둔다. 예: 검증 조합 수 N, 파단을 양성으로 둔 TP, FP, TN, FN에 대해 sensitivity=TP/(TP+FN), specificity=TN/(TN+FP); 분모가 0이면 not applicable. 단일 스칼라 일 모델은 이 표에서 파단 여부를 자동으로 판정하지 않는다. FEM 또는 독립 손상 모델을 연결한 경우에만 채점. 안전 목적의 허용 누락률은 운영 안전 요구에서 사전 설정하며 논문 15조건만으로 안전 인증하지 않는다.

### 6.3 S02 — 상위 solids4foam 및 수치 회귀 도구

상위 프로젝트 https://github.com/solids4foam/solids4foam , 튜토리얼 벤치마크 결과 https://github.com/solids4foam/solids4foam-tutorials-benchmark-data . GPL-3.0 계열 공개 코드/수치 회귀 자료. 각 저장소의 현재 다운로드 크기, 전용 wire drawing 측정 케이스 및 힘 불확도 파일: **not found**. 입수 방법은 저장소 clone 및 해당 릴리스/commit 고정, 솔버 지원 버전 확인. 일반 탄소성·접촉·수치회귀 검증에 활용 가능; 공개 FEM 비교는 solver verification이며 실측 검증(validation)을 대신하지 못한다. 실행 확인 미실시.

[제안] 본 프로젝트 공통 물리 엔진에는 우선 저비용 M0/M1 어댑터를 넣고, S01/S02는 오프라인 수치 비교로 둔다. 실제 제품에서 어떤 코드를 통합할지는 라이선스 및 지원 버전 확인 후 결정. 전체 공개 실행형 다단 원추 wire breakdown, 마찰·장력·전기전력까지 연결된 오픈소스 구현: **not found**.

### 6.4 공개 논문이라고 공개 데이터인 것은 아니다

Caso 등 (2023), Mechanical Systems and Signal Processing 200, 110598, https://doi.org/10.1016/j.ymssp.2023.110598 . 신선 공정의 산업 acoustic-emission 기반 관측 연구이지만 산업 데이터의 공개 접근이 제한되는 사례이다. 원시 데이터 크기·재배포 라이선스·공개 평가 패키지: **not found**. 소재 품질이나 신선력의 공개 참값으로 등록하지 않는다. 이 사례는 공개 본문 접근과 실제 데이터 재사용 권리가 다름을 보여주는 음성 대조 후보이다.

## 7. 계수와 적용영역을 등록하는 방법

다른 데이터에서 역산된 μ를 하나의 범위로 합쳐 "신선 마찰계수 0.026~0.147"이라는 기본값을 주지 않는다. 아래는 서로 다른 자료의 조건·식별법을 명시한 범위이며 교집합이 곧 검증 영역인 것은 아니다.

| 자료 | 수치/조건 | 식별 성격 | 사용 가능 범위와 실패 조건 | URL |
|---|---|---|---|---|
| D01 ZnAl (2025) | 0.091–0.123 또는 0.110–0.147, 0.16–0.28 m/s, 전체각 9/15°, 2.18→약 2 mm | 동일 힘에서 소재 응력 가정을 바꾼 역산 | 단일 패스·해당 윤활/다이만; 세 요인의 상호작용, 역장력, 고속 전이 not found | https://doi.org/10.3390/lubricants13110481 |
| D02 Cu (2019) | 역산 예 0.026, 0.046, 0.090, 0.136; 0.5→0.45 mm, 실측 C형 다이 전체각 10°, 베어링 35% | 속도/윤활별 실측 힘으로 역산 | 속도에 따른 비단조 힘 변화; 동일 μ로 전 속도·윤활을 설명하기 어려움; 별도 소재/대직경 전이 미검증 | https://doi.org/10.3390/met9101089 |
| D03 역사적 구리 압력 | 역장력 0/78/167 MPa, 15.1→13.5 mm, 0.3 mm/s | 접촉압력 계측 비교, μ의 완전한 독립 원시값 not found | 역장력 영향의 방향성; 고속 현대 라인/전체 압력 경계 미검증 | https://waseda.repo.nii.ac.jp/records/46648 ; https://doi.org/10.2320/jinstmet1952.31.1_83 |
| S01 해석 | μ=0.08, 역장력 응력 20 MPa(해석 조건), 20/36% 감소 비교 | 저자 해석 입력 및 원전 인용 | 손상모델·형상에 따라 파단 판정 변화; 직접 마찰·실제 힘 계측 not found | https://doi.org/10.1002/nme.7640 |
| B01/B02 선행 강선·Ni | 강선 베어링 보정 및 Ni 문헌 가정 μ=0.05 | 보정/가정 | 특정 저속 실험 및 재료·다이 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; https://doi.org/10.3390/machines11020252 |

[제안] 각 coefficient_record 필수 열: symbol, value/curve, unit, equation_id, material_grade, heat_treatment, lubricant, die_type, alpha_convention, bearing, speed_range, T_range, strain_rate_range, back_tension_range, inference_method, independent_measurement_flag, source_url, raw_locator, calibration_group, uncertainty, license_status. 조건 누락은 unknown으로 명시한다.

[조건부] 적용영역의 강제 실패 검사는 다음과 같이 구분한다.
- 수학적 불능: 음/0 직경, r≤0(별도 바이패스), r≥1, α≤0, 역산 분모 0, 음의 접촉압력.
- 증거 밖: 새로운 윤활 방식/온도/속도/소재/다이 형상, 독립 장력 범위 밖. 실행은 탐색용이어도 validated=false.
- 관측량 불일치: 전류를 W로, 홀더 반력을 출구 힘으로, 계산 속도를 실측 속도로 이름만 바꾸는 경우에는 채점 금지.
- 물리 모델 부족: 소둔/동적 회복, 다이 변형·마모, 국부 내부 균열, 단선, 불안정/가속 구간. 스칼라 일 예측을 넘어서는 별도 검증을 요구한다.

근거: 축약식 https://doi.org/10.1016/j.heliyon.2024.e39867 ; 속도 윤활 실험 https://doi.org/10.3390/met9101089 ; 소재 회복 https://doi.org/10.1016/j.cirpj.2026.02.014 ; 손상 및 수치 한계 https://doi.org/10.1002/nme.7640 ; 전류 데이터 https://zenodo.org/records/21526135 .

모든 재료 및 속도에 통용되는 독립 마찰계수 범위, 베어링 보정 오차 상한, 다이별 모터 효율 표, 공통 파단 한계: **not found**.

## 8. (e) Held-out validation: 입력 이력, 관측값, 오차, 사전 합격 기준

### 8.1 V-A — D01 공개 9조건의 회고 검증 파이프라인

**상태: retrospective replay, 독립 블라인드 아님.** 위 9개 평균값을 이미 열람했으므로 시험군을 나중에 가려도 과거에 관측을 몰랐다고 할 수 없다. 이 설계는 자동 재현 스크립트의 분할 계약을 검증하는 목적이다. 출처: D01 Tables 2,5,6 https://doi.org/10.3390/lubricants13110481 .

입력 이력: 각 시험은 별개 열처리 소재 구간으로 초기 상태를 다시 설정한다. 명목 2.18→2.00 mm, 일반 다이 반각 7.5°, 두 압력 다이 4.5°, 각 시험의 속도/윤활/다이 ID는 Table 2. 힘 검증용에는 실제 d1의 입력 사용 여부를 봉인하며, 직경 자체의 예측도 검증하려면 실제 d1을 보지 않고 명목값으로 계산하는 별도 테스트를 둔다. 각 조건에서 F_b=0 가정이 실측으로 확인되지 않으면 provisional로 기록한다.

| 분할 | Run ID | 독립적으로 사용 가능한 입력 | 사용할 수 없는 입력 |
|---|---|---|---|
| 개발/보정 | 1,2,4,6,8,9 | 명목 형상, 속도/윤활/다이 ID, 개발 힘, 별도 소재 시험 | 검증 run의 힘·역산 μ |
| 검증 replay | 3,5,7 | 속도 0.28 m/s 및 해당 형상/윤활, 사전 고정 소재곡선 및 μ모델 | 관측 평균 힘, 해당 힘으로 역산한 Table 6 μ |
| 신규 독립 검증 | 별도 coil 및 별도 생산일 | 사전 승인된 시험 입력 및 독립 계측 교정 | 모든 신규 검증 힘·전력 결과(예측 봉인 전) |

위 split은 본 보고서 제안이다. D01에는 최고 속도 조합 전체를 가린 경우 속도 외삽이 포함되고 각 다이 종류에서 개발용 2조건뿐이다. 따라서 전체 운전영역의 확정 검증으로 사용할 수 없다. 압력 다이를 일반 다이와 별도 family로 두며 비교 목적에 한해 family별 상수 μ를 보정할 수 있다. 이를 속도 독립·윤활 독립 계수가 식별되었다고 부르지 않는다.

간단한 식별 예시(M0, 반각 rad, 독립 Ybar가 확보된 경우):

$$
F_j=a_j+s_j\mu,\quad
a_j=A_{1j}\bar Y_j(\varepsilon_j+2\alpha_j/3),\quad
s_j=A_{1j}\bar Y_j\varepsilon_j/\alpha_j .
$$

$$
\hat\mu_g=\frac{\sum_{j\in{\cal C}_g}s_j(F_j^{\rm obs}-a_j)}
{\sum_{j\in{\cal C}_g}s_j^2}.
$$

g는 다이 유형, C_g 개발 시험 집합. a,s,F는 N, μ 무차원. 베어링 길이와 적용 보정식이 확인되지 않으면 M0-L을 몰래 쓰지 않는다. Ybar 미확보 시 초기 항복값 대용(예: D01의 181.20 MPa)은 명시적 가정으로만 사용한다. 힘이 다이 홀더 반력이면 R_die 예측으로 비교한다. M0 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; 재료값 https://doi.org/10.3390/lubricants13110481 . 위 식은 기준 모델의 선형회귀 유도. 보정·예측 스크립트 실제 실행, hold-out 오차 수치: **not found / 미실시**.

### 8.2 V-B — 연속 다단의 상태 및 힘 시험

선행 B02 Ni 7패스와 B05 ZnAl 6패스의 순차 직경·소재 변화를 재사용한다. 기존 M122의 숫자표를 그대로 참조한다. https://www.mdpi.com/2075-1702/11/2/252 ; https://doi.org/10.1016/j.cirpj.2026.02.014 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M122/webgpt.md .

[제안] 동일 물질의 패스 이력을 유지하여 (i) 초기 소재 ID와 d0, (ii) 순차 직경, 반각, 속도(실측/계산 플래그), 장력과 윤활, (iii) 각 패스 유동응력 이력, (iv) 패스별 평균 힘 및 센서 경계를 저장한다. 초기 몇 패스의 관측으로 보정한 뒤 후반 힘을 가리는 것은 replay test이지 다른 coil의 독립 시험이 아니다. 초반의 실측 출구 경화를 후반 모델에 제공할 경우 경화 예측은 별도 평가한다. ZnAl의 회복/연화로 인해 단순 양의 경화지수 가정이 틀어질 수 있다. 모든 관측량의 동기 이력 및 교정 불확도: **not found**. 따라서 이 단계의 힘 오차는 공개표 회고 비교로만 판정하고 패스별 유효전력 검증을 주장하지 않는다.

### 8.3 V-C — D03 역장력 검증과 S01 수치 테스트

역장력은 Gondo 및 역사적 연구의 조건을 기준으로, 다른 입력을 유지한 채 Fb를 올릴 때 Ff 및 R_die와 순일의 응답을 구분하여 비교한다. 출처: https://waseda.repo.nii.ac.jp/records/46648 ; https://doi.org/10.2320/jinstmet1952.16.12_679 . D03의 교정 실패 2패스는 관측 누락으로 남기고, 예측 자체는 입력이 있을 때만 생성하되 오차 산출에는 포함하지 않는다. Fig.1-11의 압력 변화는 압력 프로파일을 가진 확장 모델에서 별도 Pa 관측으로 채점한다. 정확한 원시 점과 측정 불확도가 없으므로 현재는 **방향성 시험만 가능**.

S01 Fig.19의 수치 비교는 해석 메시 크기/시간스텝·수렴 기준·접촉조건을 기록하고 초기 및 마지막 구간을 명시적으로 분리한다. 기존 그림의 수치 실험 재실행과 새 형상 hold-out은 다른 작업이다. 수치 오차는 N, 응력은 Pa 또는 MPa, 기계일은 J로 비교하고 메시 수렴 오차를 포함한다. 수렴된 고정밀 모델 역시 실측값이 아니다. 실제 신선 입력 케이스가 미확보되어 **실행 미완료**. 출처: https://doi.org/10.1002/nme.7640 ; https://github.com/awhelanUCD/solids4foam .

### 8.4 V-D — D04 실제 생산 시간 이력: 전류/블록 데이터만 평가

입력은 제공 파일의 timestamp 및 전체 line speed, 이용 가능하면 별도 확인된 운전모드와 과거 시점의 센서 신호. 각 블록의 현재 전류를 예측할 때 해당 시점의 정답 전류를 특징으로 다시 넣지 않는다. 개발은 앞선 에피소드, 검증은 나중 에피소드 전체로 고정하며 데이터 누출을 피하기 위해 스케일러·결측 보정·특징 생성도 훈련 내에서만 적합한다. 3에피소드 가운데 정확한 경계는 README/파일 확인 후 봉인한다. 출처: https://zenodo.org/records/21526135 .

예측량은 I_block(A) 또는 진동의 해당 센서 단위로만 평가한다. A의 RMSE가 작다는 사실이 다이 힘의 N 오차 혹은 전력의 W 오차를 보증하지 않는다. 블록별 전류 편향과 시간·에피소드별 오차, 결측 수 및 사용 행 수를 별도로 보고한다. 블라인드 물리 검증에 필요한 독립 측정 전력·힘·토크는 **not found**. 원시 파일/평가 스크립트 미실행.

### 8.5 V-E — 새 생산 데이터가 필요한 실제 블라인드 계약

[제안] 최소 3패스의 같은 재료 경로를 갖는 별도 coil을 검증 단위로 잡는다. 재료와 승인 운전 조건은 실제 설비 담당자가 정하며, 다음 수치는 시험 파일 형식의 예시이지 검증된 안전 운전 지시가 아니다.

| 입력 이력의 예시 필드 | 사전 봉인 내용 |
|---|---|
| 소재 | coil_id, 합금, 소둔/경화 상태, ρ, 독립 유동곡선 ID |
| 순차 다이 | 8.0→7.0→6.1→5.3 mm 명목 예시, 실제 승인 직경 및 반각·베어링 실측으로 교체 |
| 선속도 | 승인된 출구 선속도 이력, 각 경간 실제 선재 속도 및 캡스턴 RPM |
| 장력 | 입·출구 로드셀 동기 이력(장력 입력 조건부 시험), 또는 사전 설정/초기 상태(장력 자체도 예측하는 별도 시험) |
| 마찰 | 개발 배치의 독립 시험/보정 μ·μc, 윤활 온도/조건, 유효성 영역 |
| 시간 | 안정화 기준, 정상 기록 창, 가속·정지 별도 상태, 공통 시계 및 작업물 구간 ID |
| 가릴 관측 | 출구 힘, 홀더 반력, 축 토크/전기 유효전력, 출구 직경(치수 예측 별도 시험) |
| 고정 산출물 | 모델 버전/hash, 입력 파일 hash, 예측 파일 hash, 사전 판정 계약 |

출처 및 설계 근거: https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.3390/met9101089 ; https://doi.org/10.3390/ma16051940 ; https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 . 예시 직경 경로 및 안전 운전 범위의 출판 검증: **not found**. 실제 시험 미실施. 직경 실측을 모델 입력으로 쓴 힘 시험은 직경 예측 검증으로 계산하지 않는다.

**사전 합격선의 선택 (제안):** 측정 결과를 보기 전에 intended use, 제품/원가/모터 여유에 따라 최대 허용 편차를 정한다. 힘의 허용치 T_F(N)는 독립적으로 정한 기계전력 오차 예산 δP(W)를 기준 속도 v_ref(m/s)로 나눈 δP/v_ref 또는 다른 제품 의사결정 요구의 더 엄격한 값으로 설정할 수 있다. 이는 속도 및 역장력 고정의 단일 출구 힘 오차 전파 예이다. 순전력 오차에 두 장력 및 속도 오차가 모두 있으면 따로 합성해야 한다. 정격/안전한계가 가까운 경우에는 해당 설비 안전 기준을 별도로 적용한다. 특정 숫자 하나를 모든 장비에 요구하는 공개 표준은 **not found**.

예를 들어 계획용 검증에서 100 N, 10% 등의 후보를 단순 채택하지 말고 필요한 전력/원가 판단 분해능과 교정 능력에서 수치를 도출한다. 승인자·날짜·목적·계측 불확도·절대/상대 기준·제외 규칙을 저장하고 검증 관측 공개 후 변경하지 않는다. 수치가 아직 미승인된 본 연구에서는 합격 판정을 수행하지 않는다. 권위 지침: https://standards.nasa.gov/node/263 ; https://doi.org/10.59161/JCGM100-2008E .

### 8.6 오차 정의 및 불확도 장부

[제안/정의] y_j는 같은 계측 경계의 관측 평균, yhat_j는 예측, N은 사전 지정한 유효 패스×독립 시험/정상 구간 수. 연속 표본 수를 독립 시험 수로 간주하지 않는다.

$$
e_j=\hat y_j-y_j,\quad
{\rm Bias}=\frac{\sum e_j}{N},\quad
{\rm MAE}=\frac{\sum |e_j|}{N},\quad
{\rm RMSE}=\sqrt{\frac{\sum e_j^2}{N}}.
$$

단위: 힘 N, 전력 W, 전류 A, 에너지 J/kg 또는 kWh/t, 압력 Pa/MPa 중 해당 관측량. 상대오차 100e_j/y_j%, MAPE=100/N Σ|e_j/y_j|은 y_j가 0 또는 해상도 이하일 때 사용하지 않는다. 그 경우 절대오차를 보고. 총에너지 오차와 패스별 오차는 별도이다.

[확립/유도] 독립 직경 측정의 표준불확도를 u_d0,u_d1라 하면 r=1−(d1/d0)²에서 1차 전파식은

$$
u_r^2=\left(\frac{2d_1^2}{d_0^3}\right)^2u_{d0}^2
+\left(\frac{2d_1}{d_0^2}\right)^2u_{d1}^2.
$$

상관이 있으면 편미분 곱의 공분산 항 2(∂r/∂d0)(∂r/∂d1)cov(d0,d1)을 포함한다. F=Aσ도 동일하게 기하·소재·장력 불확도를 전파한다. 계측 불확도에 관한 근거 GUM https://doi.org/10.59161/JCGM100-2008E ; 힘 교정 참고 https://www.nist.gov/programs-projects/calibration-force-transducers ; https://store.astm.org/standards/e4 .

[제안] 그림 디지타이징을 사용하는 경우 관측 원래 불확도 u_exp와 축 보정·픽셀 위치·반복 digitizer의 불확도 u_digit을 구분하고 digitized_flag=true로 표시한다. 그래프 축 단위, 로그/선형 축, 범례와 서로 겹친 점, 원본 그림 SHA, 추출 도구 버전, 확대 비율, 추출자 두 명의 차이를 남긴다. 원래 계측의 불확도를 픽셀 오차만으로 대체할 수 없다. WebPlotDigitizer 도구 https://automeris.io/WebPlotDigitizer/ 및 코드 https://github.com/automeris-io/WebPlotDigitizer ; 버전별 코드 라이선스/설치 크기 본 조사에서 **not found**, 실제 추출 미실시. 이 도구는 표준화된 정답을 공급하지 않고 그림에서 숫자를 복원하는 보조 수단이다.

독립 성분일 때 비교 표준불확도 예:

$$
u_{{\rm comp},j}^2=u_{{\rm exp},j}^2+u_{{\rm input},j}^2+
u_{{\rm num},j}^2+u_{{\rm digit},j}^2,\quad
U_j=k u_{{\rm comp},j}.
$$

k는 사전 정한 포함 인자, U는 관측량과 동일 단위. 상관·공유 교정이 있으면 합성 공분산 포함. 알려지지 않은 계측 불확도를 0으로 두거나 모델 구조 오차를 임의로 큰 U에 흡수하지 않는다. 제안 판정:
- PASS: 모든 필수 관측에서 |e_j|+U_j≤T_j, 사전 합의한 총오차 및 보존 계약 만족.
- FAIL: 필수 관측에서 |e_j|−U_j>T_j 또는 사전 지정 물질/에너지 불변조건 실패.
- INCONCLUSIVE: 그 사이 또는 교정/비교 불확도·사전 허용오차의 필수 항목 미확보.
- NOT SCORED: 원래 관측 누락, 다른 관측량, 데이터 권리/단위/경계 미확인, 입력 결손 등. N 및 제외 이유를 같이 보고한다.

근거: GUM https://doi.org/10.59161/JCGM100-2008E ; NASA-STD-7009B https://standards.nasa.gov/node/263 . 위 PASS/FAIL 공식은 본 연구가 제안한 보수적 계약이며 해당 기관이 신선 공정에 규정한 허용오차가 아니다.

## 9. 재현 패키지를 프로젝트에 넣는 최소 구조 (제안, 코드 구현 미실시)

다음 파일 구성은 향후 evidence pack의 예시이며 이번 커밋에서는 이 보고서 이외 어떤 파일도 만들지 않는다.

    M122-evidence/
      manifest.json
      source-index.tsv
      raw/                 # 권한이 확인된 원본만; 원본 수정 금지
      extracted/           # 출판 표/그림에서 재구성, raw와 별도
      inputs/
      calibration/
      holdout-inputs/
      sealed-predictions/
      observed/
      verdicts/
      scripts/
      licenses/
      README.md

manifest 항목: source_id, version, DOI, source_url, retrieve_date, sha256, raw_file_size, row_count, license_id, rights_evidence_url, measurement_kind, instrument, range, calibration_date, standard_uncertainty, uncertainty_unit, expanded_uncertainty, coverage_factor, figure/table/page, extraction_method, dataset_group_id, lot_id, die_id, pass_id, timestamp, time_reference, input_status, measured/calculated/inferred flag, missing_reason, model_id.

데이터 판정의 최소 단계:
1. 파일·논문·데이터 라이선스 검증. 다운로드 가능 여부와 제품 재배포 허가를 나눔.
2. 단위·면적/각도·기하·속도와 표의 반올림 검사. D01 각도 문제의 regression test.
3. force kind 및 power kind 엄격 매핑. 역장력 및 전력 경계 테스트.
4. 같은 coil/시험 에피소드 단위 그룹화. 논문 사이 중복 원자료 가능성 확인.
5. 원시표/평균/계산값/역산값/디지타이징 분리.
6. 모델 식별 및 검증 분리, 독립 소재/마찰 데이터, freeze/hashes.
7. 수치 회귀와 물리 검증을 구분하고 승인 목적에 맞는 오차 단위로 결과 표시.
8. 관측 누락·알려진 결함·계측 불확도에 따라 INCONCLUSIVE/NOT SCORED를 정상 결과로 유지.

근거: 실제 시계열 파일 구조 https://zenodo.org/records/21526135 ; 인접 분야 대용량 실험 데이터 구조 https://doi.org/10.18419/DARUS-5589 ; 측정 불확도 https://doi.org/10.59161/JCGM100-2008E ; 모델 검증 https://standards.nasa.gov/node/263 .

### 9.1 재사용 자료 우선순위와 비용/권리

| 우선순위 | ID | 확보할 작업 | 완료 조건 |
|---|---|---|---|
| P0 | D01 | Table 5/6 추출, 반각 단위 검사, 교정·힘 종류 질의 | 표 재현 가능, 역산 μ/힘의 동일 자료 누출 표시 |
| P0 | B01/B02 | 기존 M122 표 재현 및 정확한 센서 경계/순차 경화 연결 | N 단위 오차 산출, 독립 검증 아님 표시 |
| P1 | D04 | Zenodo v1 파일·MD5·라이선스 확인, 코드 환경 고정 | 8블록 전류/진동 시간축 분석, W/N 변환 금지 |
| P1 | D02/D03 | 공개 그림의 원전 대조·디지타이징·측정 메타데이터 | 수치와 추출 불확도 구분, 교정 실패 표시 |
| P1 | D05 | ZIP 내 인장시험 원자료/조건 확인 | 독립 Y(κ) 입력 후보, 재료 조건 불일치 차단 |
| P2 | S01/S02 | 호환 솔버 및 실제 신선 케이스 확보 | 독립 FEM 수치 비교, 원시 힘 검증과 분리 |
| P2 | D06/D07/D08 | 별도 공정 유형으로 분류, 권리·데이터 구조 점검 | 소재/형상/데이터 계약만 참고, 직접 전이 금지 |
| P0 별도 | V-E | 신규 생산 coil/계측/사전 계약 | E4 독립 실측 검증, 조건부 힘/일/전력 각각 판정 |

순위는 이 보고서의 판단이다. 데이터 패키지의 내용이 확정되거나 권리가 확인되지 않으면 순위를 변경할 수 있다. 출처는 각 ID의 앞 절에 URL로 명시하였다.

## 10. 남은 증거 공백과 조사 제한

| 필요한 증거 | 이번 결과 |
|---|---|
| Cu rod breakdown에서 전 패스 실제 Ff,Fb, v0,v1, d0,d1, μ, 소재 곡선 및 유효전력의 동기 원시 CSV | **not found** |
| 독립 마찰시험 및 적용 실제 접촉압력·속도·온도를 같이 가진 공개 산업 데이터 | **not found** |
| 출판 힘 표의 로드셀 설치 교정·불확도 전체 | **not found**; 일부 센서 사양/산포만 있음 |
| 모터별 실제 유효 kW, 토크·효율 및 전류의 보정 쌍 | **not found**; D04 전류와 B04 전체전력은 별개 |
| D04의 명확한 데이터 및 각 스크립트 라이선스·컬럼 단위·실제 결측과 에피소드 경계 | **not found**; 원본 파싱 미실시 |
| D01 및 D02의 개별 원시 시계열/부속 실행 파일 | **not found** |
| D03의 역사 그래프 원시점·원전 단위/불확도 완전 대조 | **not found**; PDF 이미지 확인 장애 |
| S01의 논문 신선 케이스 전체 실행 파일·완전 재현 환경 | **not found**; master tree 및 코드 확인, 실행 미실시 |
| 공개 전용 신선 힘/일 예측 대회·벤치마크 리더보드 | **not found** |
| 모든 모델/계수의 공통 적용 상한·일률적 정확도 보증 | **not found** |
| 실제 held-out 오차, 사전 승인된 합격선, 신규 현장 시험 | **not found / 미실시** |

결정과 가정의 공개: 본 보고서는 준정상 원형 고정 다이, 체적 보존, 기계/전기/장력 경계 분리로 범위를 잡았다. 데이터 분할 및 증거 등급, V-E 입력 숫자와 합격선 결정 절차는 프로젝트용 제안이다. 데이터 패키지 실제 다운로드/파싱/코드 실행을 하지 않았고, 개별 논문 403/429 및 일부 저장소 접근 제한으로 검색 색인의 본문·표 및 메타데이터를 사용한 부분이 있다. Gondo PDF의 페이지 스크린샷은 실패했다. Github S01 소스 경로와 README/파일 헤더는 실제 플러그인으로 검사했다. 라이선스가 확인되지 않은 자료의 재배포를 가정하지 않는다. 신규 계측 및 참값이 없으므로 독립 물리 정확도가 검증됐다고 선언하지 않는다.

## 11. 최종 권고 — 이 시각이 우리 시스템에서 바꾸는 것

| 변경 권고 | 직접 근거 URL |
|---|---|
| 공개 힘의 9조건 신규 benchmark D01 추가; 18시편/9평균 구별, rad 각도 검사 및 holder force 태그 | https://doi.org/10.3390/lubricants13110481 ; https://www.mdpi.com/2075-4442/13/11/481 |
| 다이·윤활·속도별 μ의 출처 및 식별법을 저장; 상수 μ 및 고속 외삽은 조건부 | https://doi.org/10.3390/met9101089 ; https://doi.org/10.3390/lubricants13110481 |
| 이상일+잉여일+마찰일 M0를 수치 재현 기준으로 유지, 장력 포함 모델은 별도 검증 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ ; https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.1016/B978-0-12-802650-2.00005-4 |
| 반력·출구 인장력·순기계일 및 캡스턴 전력 경계를 분리; 역장력에 의한 압력변화의 방향성 시험 추가 | https://waseda.repo.nii.ac.jp/records/46648 ; https://doi.org/10.2320/jinstmet1952.16.12_679 ; https://doi.org/10.2320/jinstmet1952.31.1_83 |
| 8블록 30초 공개 시계열 D04를 수집 후보로 등록; 에피소드 단위 평가, 전류를 직접 kW/N으로 변환 금지 | https://zenodo.org/records/21526135 ; https://doi.org/10.3390/ma16051940 |
| 독립 소재 시험 패키지 D05를 검토, 소재 경화 입력을 힘 보정과 분리 | https://doi.org/10.17632/3cp7n6svzj.1 ; https://www.iso.org/standard/78322.html |
| 공개 수치 solver S01의 실제 케이스·GPL 파일·호환성 확인 후 offline reference로만 연결; 파단 검증 별도 | https://doi.org/10.1002/nme.7640 ; https://github.com/awhelanUCD/solids4foam ; https://github.com/awhelanUCD/solids4foam/blob/fb7a867665d790f1098aa2474c5b28935aa76b0e/README.md |
| 다른 공정 자료는 provenance/반복/결측/형상 계약 참고로만 사용; 판재·복합·무다이를 직접 선재 검증값으로 전이 금지 | https://doi.org/10.58032/AGH/IAZ7XN ; https://doi.org/10.58032/AGH/CKVMSB ; https://doi.org/10.58032/AGH/SYRAQQ ; https://doi.org/10.18419/DARUS-5589 |
| 결측·교정 실패·역산 누출·그림 추출 불확도에 따른 NOT SCORED/INCONCLUSIVE 추가 | https://waseda.repo.nii.ac.jp/records/46648 ; https://doi.org/10.59161/JCGM100-2008E ; https://zenodo.org/records/21526135 |
| 공개 replay와 독립 신규 coil 검증을 분리하고 허용오차·입력·예측을 결과 공개 전 봉인; 물리 정확도 및 전력 예측은 독립 계측 이후 승격 | https://standards.nasa.gov/node/263 ; https://doi.org/10.59161/JCGM100-2008E ; https://www.nist.gov/programs-projects/calibration-force-transducers |
