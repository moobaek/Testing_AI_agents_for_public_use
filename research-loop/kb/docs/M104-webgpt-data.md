---
id: M104-webgpt-data
question_id: M104
domain: manufacturing-processes
source: webgpt-data
title: 전극 슬러리 혼합 동력과 균질화 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — BATTERY_MIXING 행의 공정 모델·실측 연결 한계
---
# M104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 전극 슬러리 균질화의 시간·에너지 모델 — 재사용 가능한 실험 증거와 검증 자산

조사 기준일: 2026-11-29. 대상: 이산시간 제조 시뮬레이터 TAKT 및 공통 물리 엔진의 배치 혼합 공정. Deep Research는 사용하지 않았다. 기존 M104 일반 보고서를 GitHub master에서 읽고(원본 blob a6f72093a1f02db5f1e28faf44b260e784c6ae39), 그 보고서의 모델 설명·실험 그림을 가능한 한 반복하지 않고 공개 원자료, 보류 시험, 실행 코드, 데이터 라이선스 및 실패 자료 중심으로 재조사했다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M104/webgpt.md

## 0. 결론: 공개 데이터로 검증할 수 있는 것과 아직 할 수 없는 것

**권고: 계측에 기반한 동력 장부 + 레시피 이벤트별 비뉴턴 부하 모델 + 공간 혼합 및 미세구조 상태의 분리 모델을 채택하되, 각각 서로 다른 공개 벤치마크로 검증하고 통합 실험이 끝날 때까지 실제 전극 슬러리 균질화 시간과 전력량의 정확도는 미승인 상태로 유지한다.**

새로 확인한 자산에는 NMC622 슬러리의 시간축 초음파 원자료, 실패한 Si/흑연 슬러리 배치 레시피, 활성탄 전극의 혼합 단계별 유변학·보충자료, 30 L 교반조의 반복 혼합시간 계측 및 수치 비교 자료, 희석 입자 교반조 PIV/PSV 자료, 비뉴턴 교반 CFD 결과, 공개 솔버 코드가 있다. 그러나 같은 산업용 전극 슬러리 배치에서 투입 시각·실제 토크·회전속도·소비전력·위치별 조성·시간별 입도 및 유변학·교정 불확도를 모두 원시 시계열로 공개한 자료는 **not found**이다. 따라서 아래 자료의 각 검증 범위를 합쳐서 하나의 완전한 전극 혼합 검증으로 인정해서는 안 된다.

| 검증 층 | 우선 자산 | 판정 |
|---|---|---|
| 물질 상태의 휴지·회복 | NMC622 초음파 HDF5 | 실제 전극 데이터. 혼합 정지 후 관측값 검증 가능; 혼합 중 동력/공간 균일성은 불가 |
| 레시피·실패 이벤트 | Si/흑연 배치 표와 사진 | 입력 이력과 실패 조건 후보; 인과계수나 성공 확률은 불가 |
| 투입 단계별 유변학 | 활성탄 전극 Zenodo 및 논문 | 인접 공정 실측; 배터리 계수로 직접 이식 금지 |
| 추적자 혼합시간 | 30 L DaRUS 실험 | 시간 산출·프로브 위치·반복 변동 검증; 전극 슬러리 응집 해체 불가 |
| 입자 이동 및 공간 유동 | RODARE 교반조 | 희박 현탁액 CFD 검증; 고형분 높은 비뉴턴 전극계 외삽 금지 |
| 비뉴턴 유동 식/해석 | Khapre–Munshi 및 OpenFOAM | 수치 재현 및 인터페이스 검증; 독립 실험 정확도 아님 |
| 전극 미세구조 모의 | ARTISTIC/LAMMPS | 오프라인 후보 모델; 탱크 시간·에너지 계측 아님 |
| 생산라인 통합 판정 | 동일 장치·독립 배치 | 공개 완전 자료 not found; 실제 계측 필요 |

근거 원문/저장소: https://doi.org/10.17632/vhdf9shds2.2 ; https://doi.org/10.17632/my23r6shy3.1 ; https://doi.org/10.5281/zenodo.15805287 ; https://doi.org/10.18419/DARUS-5523 ; https://doi.org/10.14278/rodare.264 ; https://doi.org/10.1016/j.dib.2016.08.023 ; https://openfoam.org/licence/ ; https://github.com/ravinsingh166/Manufacturing-Model-Codes

### 0.1 증거와 범위의 분류 규칙

- **확립:** 물리 정의/단위/질량보존, 또는 명시된 기하·조성·실험조건에서 관측된 결과. 실험 관측을 다른 조성/기하에 보편화하지 않는다.
- **관행:** 공학 상관식, 보정 및 보류 시험의 조건부 사용법.
- **논쟁/한계:** 관측값으로부터 공간 미세구조나 원인·다른 장치의 성능을 추론하는 주장, 해석 가정, 외삽.
- **설계안:** 이 연구에서 제안한 엔진 인터페이스·계측·검증 절차. 문헌의 발표된 합격 결과가 아니다.
- **not found:** 이번 검색에서 확인하지 못한 항목. 존재하지 않는다고 단정하지 않는다.
- 공개 논문, 실제 다운로드 가능한 데이터 파일, 실행 가능한 코드, 시뮬레이션 결과, 요청 시 제공 데이터는 서로 다른 등급이다. 라이선스는 논문·데이터·코드마다 별도로 확인한다. 무료 열람을 재배포 또는 상업적 이용 허가로 해석하지 않는다.
- 조사에서 저장소 메타데이터·원문·그림/표 위치를 확인했으나 모든 ZIP/HDF5를 내려받아 해시, 행 수, 실제 실행 여부를 검증한 것은 아니다. 아래 명시적으로 구별한다. 이미 공개 결과를 읽은 조사이므로 제안한 보류 검증을 실제 블라인드 통과 결과로 부르지 않는다.
- 대상은 습식 배치 전극 슬러리. 연속 혼합, 건식 전극, 볼밀, 유성식, 다축 장치는 별도 장치 모델을 필요로 할 수 있다. 물리 적분 시간은 공장 작업 이벤트 시간과 분리한다. 프로젝트 제공 02-COMMON-ENGINE-BRIEF.md의 저장/복원 및 단위·물리시간 관리 목표를 적용한 설계안이며, 물류판의 30초 틱을 배터리 공정 계측 시간으로 그대로 가정하지 않는다.

## 1. 재사용 자산 목록과 획득 계약

아래 표의 크기는 저장소가 실제 공개한 파일의 크기, 또는 관측된 시험/자료 규모를 구분해 적었다. 바이트 수를 추정하거나 그래프 점 수를 독립 배치 수로 간주하지 않는다.

| ID | 자산·저자·연도·출처 | 취득 및 라이선스 | 규모 | 검증 가능 / 한계 |
|---|---|---|---|---|
| D1 | Guk, Tolie, Niri, Marco (2026), Mendeley Data v2, NMC622 슬러리; Guk & Tolie, Data in Brief 66, 112795 | https://data.mendeley.com/datasets/vhdf9shds2/2 ; https://doi.org/10.17632/vhdf9shds2.2 ; CC BY 4.0 | 63/65/67/69 wt%; A-scan 8000점; HDF5 바이트 수·독립 배치 수 not found | 정지 후 시간 신호 및 품질 proxy; 토크·동력·공간 분산 아님 |
| D2 | Behera, Chandio, Cheong (2023), Mendeley Data v1, Si/흑연 전극 | https://data.mendeley.com/datasets/my23r6shy3/1 ; https://doi.org/10.17632/my23r6shy3.1 ; CC BY 4.0 | Tables 1–3, Fig. 1a–c; 파일 크기 not found | 실패/성공 레시피 이력; 원인 분리·확률 보정 불가 |
| D3 | Luís, Martín-Fuentes, Arnaiz, Ajuria (2025), J. Applied Electrochemistry 55, 2841–2852 | https://zenodo.org/records/15805287 ; https://doi.org/10.5281/zenodo.15805287 ; CC BY 4.0 | ZIP 576.9 kB, 논문 단계별 흐름곡선·보충자료 | 활성탄 전극의 유변학 변화; LIB 고유 계수·전기 실측 에너지 아님 |
| D4 | Rautenbach 등 (2026), Computers & Chemical Engineering 210, 109615 | https://doi.org/10.18419/DARUS-5523 ; https://tore.tuhh.de/entities/product/8b67b914-828f-40da-8bc2-c39de0cf3c1f ; CC0 1.0 | 30 L, 실제 11회 반복, 2개 프로브; 전체 파일 크기 not found | 추적자 혼합시간·확률적 편차, 수치 해석 비교; 전극 품질과 동시 실측 토크 아님 |
| D5 | Sommer, Rox, Eckert, Shi, Rzehak (2020), RODARE; 관련 연구 Chemical Engineering Science (2021), 116743 | https://rodare.hzdr.de/record/264 ; https://doi.org/10.14278/rodare.264 ; CC BY 4.0 | ZIP 161.9 MB, 희석 단상/고액상 교반 | 유속·입자 부피분율·변동; 고농도 전극 슬러리 아님 |
| D6 | Khapre & Munshi (2016), Data in Brief 8, 1416–1420 | https://doi.org/10.1016/j.dib.2016.08.023 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5036514/ ; 공개 논문 CC BY, 독립 원시 시뮬레이션 파일 라이선스 not found | 5쪽, 표 2개 및 그림 4개 | 비뉴턴 추적자 CFD 출력 재현; 독립 계측 아님 |
| D7 | Rautenbach 계열 (2026), DaRUS 이중축 교반·기액 전달 자료 | https://doi.org/10.18419/DARUS-5953 ; 라이선스 세부 및 크기 not found | 역회전 동축 교반; 동력 및 전달 자료, 파일 목록 상세 not found | 다축 동력 및 운전조건 인터페이스 후보; 배터리 배치 품질 아님 |
| C1 | OpenFOAM Foundation | https://openfoam.org/licence/ ; GPL | 버전 14 mixerVessel2D blockMesh 자원 8.16 kB/341행; 전체 배포 크기 not found | 메시·회전영역·응력/토크 계산 검증; 실험 데이터 아님 |
| C2 | ARTISTIC-ERC 전극 제조 모델/LAMMPS | https://github.com/ARTISTIC-ERC/Manufacturing-Model-Codes ; 확인한 공개 미러 https://github.com/ravinsingh166/Manufacturing-Model-Codes ; 미러 README CC BY-NC-SA 4.0, LAMMPS GPLv2 | NMC 예제 및 입력 스크립트; 코드 전체 크기 not found | 미세구조/점도 계산 후보, 산업 교반 에너지 아님; NC 제한 |
| C3 | Battery Value Chain Ontology 및 General Process Ontology | https://github.com/Battery-Value-Chain-Ontology/ontology ; https://github.com/General-Process-Ontology/ontology ; CC BY 4.0 | TTL 온톨로지, 버전 고정 후 크기/트리플 수 산정; 현재 수치 not found | 레시피·자원·물질 상태의 의미 체계; 물리 정확도 검증 자료 아님 |

데이터 라이선스의 원문: https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/publicdomain/zero/1.0/ ; https://creativecommons.org/licenses/by-nc-sa/4.0/ ; https://www.gnu.org/licenses/old-licenses/gpl-2.0.html

### 1.1 엔진에 등록할 증거 manifest (설계안)

각 자산은 immutable source record를 갖는다. 다운로드한 원본은 보존하고, 추출/변환 데이터는 다른 파일로 저장한다. 소스의 공개 범위를 벗어난 바이너리를 이 보고서 또는 저장소에 복제하지 않는다.

| 필드 | 내용 |
|---|---|
| source_id, doi, version, retrieved_at, source_url | DOI 버전 및 실제 파일 URL; 게시일과 다운로드일 분리 |
| authors, venue, licence_data, licence_code, licence_figure | 데이터·코드·그림 권리의 별도 상태 |
| filename, sha256, bytes, parser_version | 실제 수집 후 기록; 해시 미계산은 null, 추측 금지 |
| provenance_type | raw_experiment / derived_experiment / digitized_figure / simulation_output / code / metadata_only |
| physical_scope, geometry, material, independent_batch_id | 장치, 조성, 시험단위 |
| time_origin, units, boundary, denominator | 시간 원점·습윤/건조 질량·부피 기준·측정 장부 |
| measurand, instrument, calibration, uncertainty, missing_mask | 직접 관측 및 유도량 구별 |
| permitted_use, split_group, train_holdout | 상업 이용 제한, 동일 배치 중복 방지 |
| verified_claim, excluded_claim, failure_reason | 검증할 수 있는 주장 및 금지된 외삽 |

**채택 판정:** 다운로드 가능성, 읽기 성공, 라이선스, 수치 재현 성공, 실험 비교 합격을 각각 분리한다. 이는 엔진 운영용 설계이며 라이선스 근거는 각 저장소 및 위 원문 URL이다.

## 2. (a) 측정 경계 및 공개 자료에 맞는 최소 데이터 스키마

### 2.1 물질 경계와 고형분

배치 혼합 공정의 시작/종료는 혼합 명령 시각, 실제 회전 시작·종료, 투입 시각, 휴지·숙성, 탈포, 품질 승인, 배출로 나눈다. D2와 D3의 단계별 레시피가 이를 구분해야 한다는 실제 사례이며 보편 레시피는 아니다. https://doi.org/10.17632/my23r6shy3.1 ; https://doi.org/10.1007/s10800-025-02340-y

질량보존으로 원료 i 투입량 $m_i$ [kg] 및 비휘발성 질량분율 $s_i$ [kg/kg]를 사용한다.

$$
m_s(t)=\sum_i s_i m_i(t),\quad
m(t)=\sum_i m_i(t),\quad
w_s(t)=m_s(t)/m(t).
$$

위는 손실 없는 경우의 정의이다. 제거된 용매·샘플·배출은 각각 부호 있는 질량 이벤트를 추가한다. TSC [wt%]는 $100w_s$이며 건조 고형분 내 성분비 $x_{i,d}=s_i m_i/m_s$와 다르다. 습윤 질량분율, 건조 조성비 및 부피분율을 혼용하지 않는다. D1의 63–69 wt%는 배치 최종 고형분 비교이고 D2의 graphite 표기와 직접 같은 분모라고 가정할 수 없다. https://doi.org/10.17632/vhdf9shds2.2 ; https://doi.org/10.17632/my23r6shy3.1

건조 중량법의 측정 정의: 용기 무게 $m_0$, 젖은 시료 포함 무게 $m_1$, 건조 후 무게 $m_2$ [kg]라 하면 $w_{s,\mathrm{grav}}=(m_2-m_0)/(m_1-m_0)$. 시험 온도, 건조시간, 반복, 잔류 용매 및 저울 불확도를 기록한다. ISO 3251:2019는 비휘발성 물질 측정의 참고 표준이며 특정 배터리계에 그대로 인증되었다는 뜻은 아니다. https://www.iso.org/standard/73848.html

밀도 $\rho$ [kg/m³]는 실측 질량/부피로 관리하고, 부피 가산 근사가 타당할 때만 $\phi_s=(\sum_{\mathrm{solid}}m_i/\rho_i)/(\sum_{\mathrm{all}}m_i/\rho_i)$를 계산한다. D5의 0.025–0.1 vol%는 D1의 63–69 wt%와 물리적으로 전혀 다른 시험 범위로 취급한다. https://doi.org/10.14278/rodare.264 ; https://doi.org/10.17632/vhdf9shds2.2

### 2.2 기하, 회전 및 토크: 실제 계측을 다시 사용할 수 있는 구조

기하 벡터 $g=(D,T,H,C,\theta,b,\ldots)$에는 임펠러 직경 $D$ [m], 탱크 내경 $T$ [m], 액높이 $H$ [m], 간극 $C$ [m], 날개 각 $\theta$ [rad 또는 °], 배플 및 날개 수/치수, 축의 위치·방향, 임펠러 간 거리, 액체 부피 $V$ [m³]를 포함한다. D4의 Table 1과 Fig. 1은 실제 위치가 지정된 벤치마크로 사용한다. D6 Table 1은 CFD 기하를 재생하기 위한 자료이다. https://doi.org/10.1016/j.compchemeng.2026.109615 ; https://doi.org/10.1016/j.dib.2016.08.023

속도 $N=\mathrm{rpm}/60$ [rev/s], 각속도 $\omega=2\pi N$ [rad/s], 원형 임펠러 팁속도 $u_{\rm tip}=\pi DN$ [m/s]. 서로 다른 축은 별도 기록하며 공전과 자전 rpm을 단순 합산하지 않는다. 축 j의 부호 있는 유체 부하 토크 $\Gamma_j$ [N·m]에 대해

$$
P_{\rm shaft}=\sum_j\omega_j\Gamma_j,\qquad
E_{\rm shaft}=\int_{t_0}^{t_1}P_{\rm shaft}\,dt.
$$

단위 W 및 J. 계측기 경계에 존재할 경우 영점·베어링·기어 손실 및 가속 관성 토크를 보정한다. 모터축 토크와 임펠러축 토크를 동시에 더하는 것은 이중계산이다. 교반 토크 측정의 참조 실험 Kaiser, Werner, Jossen, Kraume, Eibl (2017), Engineering in Life Sciences 17, 500–511: https://doi.org/10.1002/elsc.201600096

전기 입력은 실제 유효전력 계량기 $P_{\rm elec}$ [W]의 시간적분이며 유체 동력과 구분한다. 각 경계의 분모를 지정한다.

$$
E_{\rm grid}=\int P_{\rm elec}\,dt,\qquad
e_w=E/m_{\rm final,wet},\quad
e_d=E/m_{\rm final,dry},\quad
e_V=E/V_{\rm final}.
$$

단위 J/kg wet, J/kg dry, J/m³. 1 Wh=3600 J. 단계별 체적당 에너지 합계와 최종 부피당 총에너지가 다를 수 있다. 기존 M104에서 다룬 실측 Eirich 로터 순전력의 정의는 Haberzettl 등 (2023), Batteries 9, 581, Fig. 5 및 Table 2를 따른다. https://doi.org/10.3390/batteries9120581

측정 계약(설계안): 실제 rpm과 명령 rpm, 토크 영점 및 방향, 장비 유효전력과 주변 유틸리티, 액체 온도 및 투입 이력을 동기화한다. 데이터 파일에 장치 ID, 축 ID, 시간 원점, 기록 간격, 상태 플래그, 보정 ID를 함께 기록한다. D1–D6 중 이를 전부 만족하는 원시 데이터는 **not found**이다.

## 3. (b) 재현할 수 있는 동력식·투입 순서 모델

### 3.1 비뉴턴 동력수 상사: 단위 시험과 계수 식별을 분리

표준적 출발점: Metzner & Otto (1957), Agitation of Non-Newtonian Fluids, AIChE Journal 3(1), 3–10. https://doi.org/10.1002/aic.690030103 ; 형상 및 유동지수에 대한 추가 실험 Jain & Misumi (2024), Journal of Chemical Engineering of Japan 57, 2387459. https://doi.org/10.1080/00219592.2024.2387459

$$
Po=P_{\rm fluid}/(\rho N^3D^5),\quad
\dot\gamma_{\rm eff}=K_sN,\quad
Re_g=\rho ND^2/\eta_{\rm eff}.
$$

$Po,Re_g,K_s$는 무차원, $\dot\gamma_{\rm eff}$ [s⁻¹], $N$ [s⁻¹], $\eta$ [Pa·s]. 이 식의 유효 전단속도는 탱크 전체의 국소 전단속도가 아니라 동력 상관용이다. **관행:** 지정된 기하와 유변학 조건에서 $Po=f_g(Re_g)$를 식별한다. 동일 계수를 유성/다축 장치로 옮기지 않는다.

Power-law: $\tau=K\dot\gamma^n$, $\eta=K\dot\gamma^{n-1}$, 여기서 전단응력 $\tau$ [Pa], $K$ [Pa·sⁿ], $n$ 무차원. Herschel–Bulkley (HB) 흐르는 영역: $\tau=\tau_y+K\dot\gamma^n$, $\tau_y$ [Pa]. 따라서 $N>0$일 때

$$
\eta_{\rm eff}=\frac{\tau_y}{K_s N}+K(K_sN)^{n-1}.
$$

층류에서 실측으로 $Po=B_g/Re_g$를 확인한 경우에만 다음으로 축약한다.

$$
P_{\rm fluid}=B_gD^3\left[\tau_yN/K_s+KK_s^{n-1}N^{n+1}\right].
$$

$B_g$ 무차원. 난류에서 실측 평탄부 $Po_\infty$를 확인한 경우 $P_{\rm fluid}=Po_\infty\rho N^3D^5$. 전이 구간은 실측 곡선 보간을 우선한다. 근거: https://doi.org/10.1002/aic.690030103 ; https://doi.org/10.1080/00219592.2024.2387459 ; https://doi.org/10.1002/elsc.201600096

**식별 한계(대수적 결론):** power-law 층류에서 토크 및 속도 관측만 있고 독립 유변학/기하 교정이 없으면 $B_gKK_s^{n-1}$의 결합값만 식별할 수 있다. $B_g,K,K_s$를 모두 개별 측정한 것으로 보고할 수 없다. 뉴턴 유체 교정, 독립 유변계 측정, 유동지수 변화 시험을 통해 분리 식별을 시도한다. D6의 계수는 유변학 식 구현용 테스트 데이터이고, D4의 수치 Po는 별도의 장치·수치 조건을 비교하는 용도이다. 두 자료를 결합하여 실제 전극 혼합 동력 계수를 생성하지 않는다. https://doi.org/10.1016/j.dib.2016.08.023 ; https://doi.org/10.1016/j.compchemeng.2026.109615

정지($N=0$) 시 강제 교반 부하는 0으로 분기 처리한다. 그러나 전기 대기부하, 휴지·구조 회복은 별개다. D1은 이 회복 상태의 직접 관측 후보이다. https://doi.org/10.17632/vhdf9shds2.2

### 3.2 투입 순서를 물질 변화 이벤트로 구현

$z$를 조성 및 재료 상태 벡터, $q$를 품질 벡터라 하면 투입 이벤트 r에 대해

$$
z(t_r^+)=\mathcal M(z(t_r^-),\Delta m_r,s_r),\qquad
q(t_r^+)=\mathcal J_r(q(t_r^-),z(t_r^-),\Delta m_r).
$$

$\mathcal M$은 질량보존 연산, $\mathcal J_r$은 투입 직후 불균일/응집/구조 상태의 갱신 모델이다. 후자는 식별해야 할 모델이며 값은 보편적으로 **not found**. 최종 조성이 같아도 $\mathcal J_2\circ\mathcal J_1$과 역순은 일반적으로 동일하다고 가정하지 않는다. D2의 숙성과 투입 사례, D3의 단계별 곡선, 기존 보고서 Takeno 등 (2021), Electrochemistry 89, 585–589의 배터리 실험이 서로 다른 이력의 기록 필요성을 뒷받침한다. https://doi.org/10.17632/my23r6shy3.1 ; https://doi.org/10.1007/s10800-025-02340-y ; https://doi.org/10.5796/electrochemistry.21-00076

설계안: 품질 상태는 최소 공간 혼합 $h$, 응집체 지표 $d$, 휴지 중 회복/유변 상태 $r$을 분리한다. 예를 들어 성분 질량분율 $c_i$를 위치 i에서 측정하고 대표 부피 비중 $v_i$를 부여하면

$$
\bar c=\frac{\sum_i v_i c_i}{\sum_i v_i},\quad
h=CV=\frac{\sqrt{\sum_i v_i(c_i-\bar c)^2/\sum_i v_i}}{\bar c}.
$$

$h$ 무차원, $c_i$ [kg/kg], $\bar c>0$일 때의 정의. 표본 단순평균과 부피 가중평균을 구분한다. $d$는 미리 고정한 입도 지표, 예를 들어 체적기준 $x_{50,3}$ [µm]이다. $r$은 관측 장비별 변수로 정의한다. D1 초음파 신호와 D4 추적자 시계열은 서로 다른 관측량이다. D1의 반사 진폭을 $h$나 $d$로 변환하는 검증된 보편식은 **not found**. https://doi.org/10.1016/j.dib.2026.112795 ; https://doi.org/10.1016/j.compchemeng.2026.109615 ; https://doi.org/10.14356/kona.2023006

후보 국소 축약식(설계안):

$$
h_{k+1}=h_\infty+(h_k-h_\infty)e^{-k_h\Delta t},
$$
$$
d_{k+1}=d_\infty+(d_k-d_\infty)e^{-k_e\Delta e},\qquad
\Delta e=\int_{t_k}^{t_{k+1}} P_{\rm fluid}(t)/m(t)\,dt.
$$

$k_h$ [s⁻¹], $k_e$ [kg/J], $\Delta e$ [J/kg wet], $h_\infty,d_\infty$는 해당 조건의 평탄부. 시간/에너지 상수가 고정된 짧은 구간에 대한 정확한 지수 갱신식이다. 실제 과혼합·응집 재형성·농도변화·휴지 회복에는 이 단조 모형이 실패할 수 있으므로 상태 전이 및 모델 거부 조건을 둔다. D3의 단계별 비단조 유변 거동과 기존 KONA의 장치별 에너지/응집체 관계가 이런 분리를 검토할 증거이다. https://doi.org/10.1007/s10800-025-02340-y ; https://doi.org/10.14356/kona.2023006

완료시간은 마지막 투입 이후 사전에 승인한 공간 균일성, 응집체 크기 및 유변학 합격 영역에 동시에 도달한 때로 정의한다. 이 정의는 사용자 공정별 품질계약이며 공개 배터리 보편 임계값은 **not found**. 단지 일정 에너지나 점도 안정화만으로 합격시키지 않는다. https://doi.org/10.3390/polym13224033

## 4. (c) 공개 계수와 재현 가능한 조건, 외삽 금지 구간

### 4.1 D6: 비뉴턴 CFD에 넣을 수 있는 실제 공개 숫자

Khapre & Munshi (2016), Data in Brief 8, 1416–1420, https://doi.org/10.1016/j.dib.2016.08.023 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5036514/

Table 1의 탱크 직경 및 액높이 0.627 m, 임펠러 직경 0.209 m, 바닥 간극 0.209 m, 배플 폭 0.060 m. Fig. 2 비교 조건은 180 rpm ($N=3$ s⁻¹). Table 2의 power-law 계수(원문 선행문헌에서 가져온 유변 입력값이지 이 데이터 논문 자체의 독립 계측값은 아님):

| 유체 | K [Pa·sⁿ] | n [–] | 용도 |
|---|---:|---:|---|
| CMC 용액 | 0.0132 | 0.85 | 전단박화 구현 시험 |
| Xanthan 용액 1 | 0.0095 | 0.80 | 다른 유동지수 시험 |
| Xanthan 용액 2 | 0.034 | 0.64 | 더 큰 전단박화 사례 |

출처: D6 Table 1–2, https://doi.org/10.1016/j.dib.2016.08.023 . 이 표의 $K$는 논문 표기 kg·m⁻¹·sⁿ⁻²와 같은 차원이다. 이 세 유체의 범위는 $K=0.0095$–$0.034$ Pa·sⁿ, $n=0.64$–$0.85$라는 시험 입력 집합이지 모든 CMC 또는 전극 슬러리의 계수 범위가 아니다. 해당 논문은 전이/난류의 CFD 비교를 위한 자료이므로 이 세 수치와 층류식을 결합한 실제 배터리 동력 예측의 근거로 사용하지 않는다. 계수 계측 불확도, 실제 동력계수 $B_g,K_s$의 동시 독립 교정, 정확한 측정 전단 범위: **not found**.

D6 Fig. 1의 프로브 P1–P4와 탱크 하부 추적자 투입점 P5, Fig. 2의 정규화 농도 곡선, Fig. 3의 무차원 혼합시간 $Nt_m$을 디지털화할 수 있다. ANSYS Fluent 13의 sliding-mesh 기반 수치 결과이므로 오차는 독립 실험 오차가 아니라 구현/수치 결과 차이다. 원시 CSV, 전체 설정 파일 및 독립 실험 불확도는 **not found**. https://doi.org/10.1016/j.dib.2016.08.023

Fig. 4의 dispersive mixing efficiency (DME)는 유동 변형 성분과 회전 성분의 노름으로 만든 지표이다.

$$
DME=\frac{\|\mathbf D\|}{\|\mathbf D\|+\|\mathbf W\|},\quad
\mathbf D=\tfrac12(\nabla \mathbf u+\nabla \mathbf u^\mathsf T),\quad
\mathbf W=\tfrac12(\nabla \mathbf u-\nabla \mathbf u^\mathsf T).
$$

$\mathbf u$ [m/s], $\mathbf D,\mathbf W$ [s⁻¹], DME 무차원. 분모 0일 때 별도 처리. 이 유동학적 지표가 실제 CB 응집체의 파괴 또는 공간 성분 균일성을 직접 입증하는 것은 아니다. 출처 D6 Fig. 4: https://doi.org/10.1016/j.dib.2016.08.023

### 4.2 다른 데이터의 명시 조건과 금지된 외삽

| 자료 | 공개 조건 / 계수의 위치 | 적용 한계 | 원문 |
|---|---|---|---|
| D1 | NMC622, 고형분 63/65/67/69 wt%, 5 MHz 고정 초음파 | 단일 주파수·컵·정지 후 신호; 토크와 $K_s$, $B_g$ not found | https://doi.org/10.1016/j.dib.2026.112795 |
| D3 | 20°C의 활성탄 전극 슬러리, 0.1–1000 s⁻¹ 흐름 시험; HB 식 Eq. 1 및 Table S1 | LIB 조성 아님; 항복/전단박화/전단농화는 구간별 확인. Table S1 전체 계수의 수치 추출 및 공분산 not found | https://doi.org/10.1007/s10800-025-02340-y |
| D4 | 30 L, 200 rpm, Rushton + pitched blade, 11회 독립 실험 | 추적자 거동, 전극 응집 해체 아님; Fig. 6–7 Po는 수치 결과 | https://doi.org/10.1016/j.compchemeng.2026.109615 |
| D5 | 90 mm 탱크, 물, 구형 PE/유리 입자 63–500 µm, 0.025–0.1 vol%, 650–1500 rpm | 희석 고액계; 고형분 농축·항복·카본블랙 네트워크 아님 | https://doi.org/10.14278/rodare.264 |
| D6 | 위 K, n 및 Table 1 기하 | 비뉴턴 CFD용 입력값, 독립 실측 배터리 계수 아님 | https://doi.org/10.1016/j.dib.2016.08.023 |

기존 보고서의 실제 배터리 유변계수는 Reynolds 등 (2022), Energy Technology 10, 2200545, Table 2 및 원문에 있다. 이는 이번에 새로 찾은 공개 원시 데이터가 아니므로 같은 수치를 반복 전사하지 않는다. https://doi.org/10.1002/ente.202200545 ; https://pure-oai.bham.ac.uk/ws/files/177835661/Energy_Tech_2022_Reynolds_Rheology_and_Structure_of_Lithium_Ion_Battery_Electrode_Slurries.pdf

**검증되지 않은 범용 값:** $K_s,B_g,Po_\infty,k_h,k_e,h_\infty,d_\infty$의 산업 전극 슬러리 공통 계수·공차·실패 경계는 **not found**. 각각 geometry_id / material_id / recipe_stage / temperature_range / speed_range / solids_range / shear_rate_range를 등록하고, 그 밖에서는 자동 외삽하지 않는다. 토크 범위 이탈, 정체/항복 영역, 전단농화, 과혼합, 온도/수분 변동, 벽면 미끄럼, 공기 혼입 및 다른 장치로 변경은 재확인이 필요한 조건이다. 수치 한계는 현장 시험으로 정한다. 근거: https://doi.org/10.1080/00219592.2024.2387459 ; https://doi.org/10.1007/s10800-025-02340-y ; https://doi.org/10.17632/vhdf9shds2.2 ; https://doi.org/10.14278/rodare.264

## 5. (d) 실제 재사용 자료 상세: 어디에 무엇이 있고 어떤 증거가 아닌가

### 5.1 D1 — NMC622 초음파 HDF5: 시간 관측의 재사용

Guk, Tolie, Niri, Marco (2026), Mendeley Data v2, 공개 버전 2026-04-15. https://data.mendeley.com/datasets/vhdf9shds2/2 ; https://doi.org/10.17632/vhdf9shds2.2

Guk & Tolie (2026), Data in Brief 66, 112795. 논문 전문/데이터 설명: https://doi.org/10.1016/j.dib.2026.112795 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13156995/ ; https://www.sciencedirect.com/science/article/pii/S2352340926003483

- 데이터 레코드에 slurry_dataset.h5, README, data_load.py, data_load_streamlit.py, trend_change_detection.py, clustering_fft.py가 소개된다. 재사용 시작점은 버전 2 파일 목록 및 README이다. CC BY 4.0. 저장소의 전체 바이트 수 및 실제 파일별 행 수는 확인하지 못했다.
- 대상 NMC622 슬러리 63, 65, 67, 69 wt%; Thinky ARE-250 장치, 7.5 mm 시험 컵 조건, EPOCH650, 5 MHz 초음파; A-scan 20 µs 창의 8000개 점, 시간 영역과 FFT, 반사 진폭 및 비행시간(ToF). 논문은 혼합 후 시간에 따른 신호와 초기 1시간 관측을 다룬다. 자료의 획득 시간축과 A-scan 내부 시간축을 구분해야 한다.
- 측정 대상은 신호의 시간 변화다. 초음파 산란/감쇠/계면 반사 및 구조 변화의 관계를 이용한 관측이며, 이를 위치별 성분 농도 또는 실제 입도와 동일하게 취급할 수 없다. 단일 주파수·시험 컵·경로 가정의 한계가 있다.
- 정확한 장치 rpm 이력, 부하 토크, 전력량, 동일 시각의 공간 분산 실측, 전체 독립 배치 수, 추적 가능한 교정 불확도는 **not found**이다. 8000점은 파형 샘플 수이지 8000개의 독립 배치가 아니다.
- 이 자료에 적합한 검증은 신호 추출 코드 재현, ToF 변화, 시간별 상대 진폭 및 휴지 상태의 회복 예측이다. 혼합시간, 공장 전기요금, CB 응집체 크기의 예측 검증은 아니다.

원자료 위치: HDF5 파일 및 위 Python 스크립트. 취득 절차(설계안): 버전 2 고정 → HDF5와 README 다운로드 → SHA256/바이트 수 기록 → data_load.py의 파일 키 및 단위 확인 → raw A-scan에서 시간/진폭을 추출 → trend_change_detection 및 FFT를 동일 버전에서 비교. 추출한 시간점마다 batch_id/solids/loading/probe/channel을 기록한다. 파일을 실제 실행하여 데이터 키와 성공률을 확인한 결과: **not found**(이번 조사에서는 미실행).

신호 지표의 검증 정의:

$$
A_r(t)=A(t)/A(t_0),\qquad
\Delta \mathrm{ToF}(t)=\mathrm{ToF}(t)-\mathrm{ToF}(t_0).
$$

$A_r$ 무차원, 초기 진폭이 0이 아니고 같은 특징 정의를 쓸 때만 계산. $\Delta\mathrm{ToF}$ [µs]. $t$는 혼합 정지 이후 실측 경과시간 [s]. 파형 창의 표본 간격이 작다는 사실은 절대 시간 측정 정확도와 동일하지 않다. 장비 교정·신호처리·샘플 간 상관을 별도 기록한다. 출처: https://doi.org/10.1016/j.dib.2026.112795

### 5.2 D2 — 성공보다 실패 자료가 더 유용한 레시피 경계

Behera, Chandio, Cheong (2023), Mendeley Data v1. https://data.mendeley.com/datasets/my23r6shy3/1 ; https://doi.org/10.17632/my23r6shy3.1 ; CC BY 4.0.

Tables 1–2는 실패 배치, Table 3은 개선된 배치 사례를 정리한다. Fig. 1a,b에는 NMP 0.9 및 1.0 mL 조건의 문제 사례, Fig. 1c에는 숙성 후 성공 사례가 제시된다. Si, graphite, PVDF, NMP의 질량·혼합 조건 및 코팅 전후 포일 중량을 제공한다. DAC400.2 VAC-P 장치를 사용하며 PVDF+NMP의 01:00, 01:00, 04:00으로 표기된 혼합 단계, overnight 숙성, Si/graphite 투입 이후 추가 숙성과 코팅까지의 대기 이력이 있다. 원문 시간 표기를 그대로 보존하고 장비 기록으로 단위를 확인하기 전 임의 해석하지 않는다. 출처는 위 데이터 레코드의 표 및 그림이다.

**실제로 유용한 점:** 실패와 재작업을 단순히 시간이 더 길어지는 사건으로 표현하지 말고 물질 상태의 실패 라벨, 샘플 승인, 대기/숙성 및 후속 코팅 불합격으로 모델링할 수 있다. 동일하게 보이는 최종 배합이라도 단계와 이력이 중요하다는 사례의 목록으로 사용한다.

**알려진 결함 또는 제한:** 혼합 순서, 용매량, 숙성 조건 등 여러 변수가 함께 달라 원인 하나의 독립 효과로 분리할 수 없다. 메타데이터의 graphite 10% 문구와 실제 표의 고형분/습윤 분모는 수집 시 확인한다. 포일 두께 등의 단위 표기 모호성은 결측/원문 문자열로 유지한다. 토크, 실제 속도, 시계열, 정량적 공간 분산, 입도 및 계측 불확도는 **not found**. 실패 사례가 데이터 수집에서 얼마나 누락되었는지도 not found이다. 이 자료로 성공확률·민감도·false accept rate를 발표하거나, 숙성 시간이 특정 원인의 확정 치료라고 결론 내리지 않는다. https://doi.org/10.17632/my23r6shy3.1

### 5.3 D3 — 전극 혼합 단계별 유변학과 보충자료: 인접 공정의 교정 후보

Luís, Martín-Fuentes, Arnaiz, Ajuria (2025), Journal of Applied Electrochemistry 55, 2841–2852. https://doi.org/10.1007/s10800-025-02340-y

재현 자료 Zenodo v1: https://zenodo.org/records/15805287 ; https://doi.org/10.5281/zenodo.15805287 ; CC BY 4.0. 레코드의 ZIP은 576.9 kB, 게시 MD5 81abbaf010b2c200a9d132975d70786e. MD5를 실제 내려받은 파일로 대조하거나 ZIP 내부 내용을 읽어 확인한 것은 아니다. 논문의 Supplementary Information에는 Table S1과 Fig. S2/S3가 있다.

이 연구는 리튬이온 NMC/흑연 배터리가 아닌 활성탄 기반 전기이중층 커패시터 전극에 관한 것이다. 냉각 DISPERMAT dissolver, 약 20°C, 물+CMC → CB → 활성탄(AC) → SBR 투입, SBR 분산액 40 wt%, 활성탄은 건조 고형분 중 90%라는 레시피 조건이다. HAAKE Rheostress, 60 mm/1° cone, 44 µm 간극, 0.1–1000 s⁻¹ 전단속도, 각 점 3.60 s의 조건을 사용한다. 출처 논문 Methods 및 Table 2: https://doi.org/10.1007/s10800-025-02340-y

| 논문 원위치 | 관측 | 가능한 재사용 |
|---|---|---|
| Eq. 1, Table S1 | HB 적합 계수 | 단계별 유변학 함수/단위 테스트, 계수 직접 전사 전 파일 확인 |
| Fig. 1a–d | 시간 및 투입 단계별 흐름 곡선 | 곡선 적합, 비단조·전단농화 검출, 조건부 보류 곡선 |
| Fig. 2 | 조건 비교 | 조합 변화 및 이력에 대한 관측 비교 |
| Fig. 3 | 건조 전극 표면·단면 SEM | 후속 코팅 구조의 정성 비교, wet slurry 공간 CV 아님 |
| Table 2 | 각 단계 시간 | 이벤트 타임라인 재현 |
| Figs. S2–S3 | 보충 유변 자료 | 추가 확인 후 보류 검증 가능 |

원위치 전체 URL: https://doi.org/10.1007/s10800-025-02340-y ; https://zenodo.org/records/15805287

논문에서 선정한 단계 시간 50/48/48/10 min은 합 156 min(단순 합산)이며 연구가 보고한 혼합시간 감소는 약 35%이다. 저자는 에너지 절감도 서술하지만 이 조사에서 실제 계량 전력 또는 토크 시계열을 확인하지 못했다. 따라서 35% 시간을 35% 실제 전기에너지로 검증하였다고 보고하지 않는다. 동일 평균전력이라는 조건이 추가로 필요하다. Fig. 1c에서 5 min의 약 200 s⁻¹, 90 min의 약 600 s⁻¹ 부근으로 제시되는 hydroclustering 관련 거동은 과혼합/유변 비단조의 관측 사례로 사용하되, 전단농화나 응집 메커니즘의 확정적 보편 법칙으로 사용하지 않는다. https://doi.org/10.1007/s10800-025-02340-y

수식상 HB의 $n=1$이라도 $\tau_y>0$이면 뉴턴 유체와 동일하지 않다. $\tau=\tau_y+K\dot\gamma$이며 항복항이 사라질 때만 Newtonian $\tau=K\dot\gamma$가 된다. 이는 Eq. 1의 대수적 귀결이다. 적합 구간에 전단농화가 포함된 경우 하나의 HB 곡선이 전체 범위를 적절히 대표하는지 별도 확인한다. 모든 Table S1 수치 계수 및 계측 반복 불확도는 이번 조사에서 **not found**. 보충파일 확인 후만 정량적으로 도입한다.

### 5.4 D4 — 30 L 반복 추적자 실험: 혼합시간 벤치마크의 핵심

Rautenbach 등 (2026), Computers & Chemical Engineering 210, 109615. https://doi.org/10.1016/j.compchemeng.2026.109615

공개 데이터: https://doi.org/10.18419/DARUS-5523 ; TORE 등록: https://tore.tuhh.de/entities/product/8b67b914-828f-40da-8bc2-c39de0cf3c1f ; CC0 1.0, DaRUS v3 데이터 인용 연도 2025. TORE 논문 레코드와 데이터 발행연도는 구별한다. 논문 공개 파일: https://tore.tuhh.de/dspace-cris-server/api/core/bitstreams/b6751055-e133-4043-a3bd-6746899337c0/content

원자료 패키지에는 실험 프로브 시계열, 수치 결과, 처리 스크립트 및 표, README가 포함되는 것으로 기술된다. 단일 일괄 다운로드가 어려운 자료이며 전체 크기 및 실제 파일별 SHA256은 **not found**. 먼저 실험 부분과 README만 취득하는 것을 권장한다. 논문 PDF 그림 스크린샷 열람도 시도했으나 캐시 접근 실패로 원시 그림 좌표는 전사하지 않았다.

실험 조건은 30 L, 200 rpm, 하부 Rushton 및 상부 pitched-blade 조합, 11회 독립 반복, 5 mL 4 M NaOH 추적자, 2개의 WTW IDS TetraCon 925 전도도 프로브이다. 프로브의 약 1 s 응답시간은 정확도와 다른 사양이다. 대표 혼합시간은 약 25 s이며 정확한 각 반복 값은 원시 파일에서 읽어야 한다. Fig. 1 및 Table 1의 기하/좌표(논문 좌표계, m):

| 위치 | x [m] | y [m] | z [m] |
|---|---:|---:|---:|
| P1 | −0.1270 | 0.4015 | −0.0180 |
| P2 | 0.0530 | 0.4015 | −0.1180 |
| 추적자 투입 | 0 | 0.4055 | 0.1164 |

출처: https://doi.org/10.1016/j.compchemeng.2026.109615 ; 위 공개 PDF Table 1. CAD 가져오기 전 축 방향과 좌표 원점을 원문 Fig. 1로 검증한다.

추적자 혼합시간의 정의를 재현한다. 프로브 j의 신호 $c_j(t)$ 및 초기/평탄부 $c_{j,0},c_{j,\infty}$로

$$
C_j(t)=\frac{c_j(t)-c_{j,0}}{c_{j,\infty}-c_{j,0}},\qquad
t_{95}=\max_j(t_{95,j}).
$$

$C_j$ 무차원, $t_{95,j}$ [s]는 논문에서 정의한 95% 혼합 기준의 도달시간. 같은 최초 도달/밴드 지속 정의를 비교에 사용한다. 별도 지속 판정 기준을 도입하면 원 논문의 기준과 다른 새 지표라는 사실을 표시한다. 두 지점의 기준을 모두 만족한다는 사실은 전체 공간의 모든 위치가 균일하다는 뜻이 아니다. https://doi.org/10.1016/j.compchemeng.2026.109615

| 데이터 위치 | 검증 가능한 내용 |
|---|---|
| 실험 폴더 및 처리 스크립트 | 실제 프로브 시계열 → 정규화 → 반복별 혼합시간 |
| Fig. 2–3 | 반복 및 수치 분포, 편차의 비교 |
| Fig. 4 | 수치 농도 스냅샷 및 프로브 곡선 |
| Fig. 6–7 | 수치 격자/동력수 이력; 같은 배치의 실측 토크 자료라고 보지 않음 |

수치 비교는 M-Star 3.12.21 및 Fluent 2024R1을 사용하며, 10개의 투입 시점에 각 5회 반복하는 구성, 안정화 약 25 s와 1 s 주입 조건을 포함한다. 보고된 예의 격자는 M-Star 약 9×10⁷ lattice nodes, Fluent 약 3.408×10⁶ cells이다. 격자 수는 이 사례의 설정일 뿐 보편적 수렴 기준이 아니다. 수치 계산의 부동소수점·유동의 변동성, 추적자 밀도/주입 운동량과 수치의 수동 중성 추적자 가정의 차이 때문에 결과 불일치가 생길 수 있음을 저자들은 논의한다. 상용 솔버의 결과가 공개된 것이지 상용 솔버 자체가 오픈소스라는 뜻은 아니다. https://doi.org/10.1016/j.compchemeng.2026.109615

실험 프로브 교정의 숫자 불확도, 실제 토크 동시 계측, 전극 슬러리와의 전이계수 및 전체 공간 분산에 관한 독립 실측은 **not found**. 이 벤치마크는 추적자 혼합시간 모형 및 타임라인/반복 통계 검증에는 유력하지만 전극 응집체 분쇄 시간 예측을 인증하지 않는다.

### 5.5 D5 — CFD-grade 교반조 입자 공간 데이터

Sommer, Rox, Eckert, Shi, Rzehak (2020), RODARE, https://rodare.hzdr.de/record/264 ; https://doi.org/10.14278/rodare.264 ; CC BY 4.0. 관련 논문 Chemical Engineering Science (2021), 116743: https://doi.org/10.1016/j.ces.2021.116743 . Shi 등 (2022), Minerals Engineering 185, 107679의 비교 연구: https://doi.org/10.1016/j.mineng.2022.107679

공개 파일: CFD_grade_database_Stirred_Tank.zip, 161.9 MB, 게시 MD5 676fde2581f5f406e47aae8e707dff32. 데이터 저장소 버전 1, 2020-11-15. 게시 해시를 실제 다운로드로 재계산하지는 않았다.

실험 조건: 탱크 직경 90 mm, 물, PE 및 유리 구형 입자, 입경 63–500 µm, 희박 고형분 0.025–0.1 vol%, 교반속도 650–1500 rpm, 배플 사이 중간 평면에서 50회전 관측의 PIV/PSV 자료. 파일의 평균 유속·입자 부피분율 및 변동을 모델 비교에 활용할 수 있다. https://doi.org/10.14278/rodare.264

검증안: 동일 평면의 실측 벡터 $\mathbf u_i$ [m/s]에 대하여 같은 좌표·마스크·평균 창에서

$$
RMSE_u=\sqrt{\frac{1}{M}\sum_{i=1}^M\|\hat{\mathbf u}_i-\mathbf u_i\|^2}.
$$

$M$은 유효 공간 표본 수이며 독립 실험 반복 수가 아니다. 부피분율 오차는 $\hat\phi_i-\phi_i$ [–] 또는 vol%의 percentage point로 표시한다. 이 지표는 본 조사 설계안이다.

**한계:** 고형분 높은 전극 슬러리의 네트워크, 바인더 흡착, 응집체 해체, 항복 응력과는 다른 유체/입자 영역이다. 2차원 관측 평면을 3차원 전체 균일성 정답으로 사용하지 않는다. 동일 연구팀이 같은 데이터에 대해 발표한 후속 비교는 새로운 독립 실험으로 카운트하지 않는다. 정량 계측 불확도 및 전체 파일의 데이터 열 구조는 **not found**. https://doi.org/10.14278/rodare.264 ; https://doi.org/10.1016/j.mineng.2022.107679

### 5.6 공개 재현 자료와 원시 동력 자료의 간극

기존 M104에서 이미 상세히 검토한 배터리 실험의 연결점만 아래에 보존한다. 새 증거처럼 중복 계산하지 않는다.

| 기존 문헌 | 정확한 원위치 | 공개/미확인 상태 |
|---|---|---|
| Haberzettl 등 (2023), Batteries 9, 581 | Fig. 2 레시피, Fig. 5 로터 순전력 시계열, Table 2 에너지, Fig. 6 최종 점도 | 그림/표 공개. 동기화 원시 CSV·토크·교정 상세 not found. https://doi.org/10.3390/batteries9120581 |
| Kwade 등 (2023), KONA 40, 50–73 | §4.1 Fig. 9 혼합시간·팁속도·비에너지 및 CB 크기 | 그림 공개. 원시 수치표·독립 교정 불확도 not found. https://doi.org/10.14356/kona.2023006 |
| Cushing 등 (2021), Polymers 13, 4033 | Figs. 2–3 시간별 점도 및 영상 | 그림/영상 관측. 공간 농도 정량 및 동력 동시 원시 데이터 not found. https://doi.org/10.3390/polym13224033 |

문헌 Figure에서 디지털화할 경우 provenance_type=digitized_figure로 기록하고 선 두께/축 해상도/로그 축/좌표 보정에 따른 추출 불확도와 실제 계측 불확도를 별도로 남긴다. 원시 데이터 공개처럼 표기하지 않는다. D3의 레코드 및 D4의 실험 원자료가 실제 취득되는 경우 우선한다.

## 6. 오픈소스 코드·재현 패키지와 사용 제한

### 6.1 C1 — OpenFOAM: 탱크 CFD를 오프라인 참조기로 사용

OpenFOAM Foundation GPL 라이선스: https://openfoam.org/licence/

버전 14 소스의 mixerVessel2D blockMesh 자원: https://github.com/OpenFOAM/OpenFOAM-14/blob/master/tutorials/resources/blockMesh/mixerVessel2D . 검색에서 확인한 파일은 약 8.16 kB, 341행이며 rotor tip 반경 0.05 m, stator tip 반경 0.07 m, 탱크 반경 0.1 m, 반쪽 깊이 0.005 m의 2D 예제 기하를 갖는다. 버전 14 파일만으로 완전한 실행 케이스를 보장하지 않으므로 같은 버전의 튜토리얼 경로와 필요한 solver/mesh/BC를 함께 고정한다. 전극 슬러리 데이터가 아니라 기하·메시·회전 처리 단위 검증 자원이다.

Herschel–Bulkley 유변 모델의 소스 문서(Foundation v13): https://cpp.openfoam.org/v13/classFoam_1_1laminarModels_1_1generalisedNewtonianViscosityModels_1_1HerschelBulkley.html . 동점도 $\nu=\eta/\rho$ [m²/s] 표현 및 정칙화/상한을 확인해야 한다. 실제 점성 계수 [Pa·sⁿ]를 솔버의 운동학적 계수로 바꿀 때 $\rho$로 나누는지 해당 버전 문서에서 확인한다. 저전단 수치 상한이 탱크의 실제 항복/정체 영역을 물리적으로 재현한다는 보장은 없다. 상한·정칙화·격자에 대한 민감도 시험을 실시한다.

OpenCFD 배포판 v2312 forces 기능 문서: https://doc.openfoam.com/2312/tools/post-processing/function-objects/forces/forces/ . 적절한 회전날 표면에 대한 압력/점성력 및 모멘트, 기준점 CofR을 출력한다. Foundation v13/v14와 OpenCFD v2312의 문서가 서로 다른 배포판임을 유의하고 호환 입력 사전이라 가정하지 않는다.

모멘트 정의(연속체 역학으로부터의 계산):

$$
\boldsymbol\Gamma=\int_{S}(\mathbf x-\mathbf x_0)\times(\boldsymbol\sigma\mathbf n)\,dA,\qquad
P=\boldsymbol\omega\cdot\boldsymbol\Gamma .
$$

$\mathbf x,\mathbf x_0$ [m], $\boldsymbol\sigma$ [Pa], $S$ [m²], $\boldsymbol\Gamma$ [N·m], $\boldsymbol\omega$ [rad/s]. 표면 법선 방향 및 유체가 날개에 주는 토크와 모터가 유체에 전달하는 토크의 부호를 확인한다. 각 축의 대응 회전날만 집계한다. 출처: 위 forces 문서. 이 수치 적분이 실제 토크 계측과 맞는지 D4 등 공개 실험이 실제 동일 동력 경계를 측정하는지 따로 확인해야 한다.

추천 사용(설계안): CAD → 기하 분류 → 오프라인 메시/유동 모델 → 파라미터별 $Po$ 지도 → 축약식 보정 및 독립 검증. 실행 시점의 솔버·커밋·메시·잔차·시간간격·점도 regularization·경계조건·결과를 저장한다. 공장 시뮬레이터 매 틱에 고해상도 CFD를 수행하는 것은 이번 제안이 아니다. 실제 엔진 실행 시간 및 FMI 연동 성공은 **not found**.

### 6.2 C2 — ARTISTIC / LAMMPS: 전극 미세구조와 유변학의 계산 후보

ARTISTIC 전극 제조 모델 원 저장소: https://github.com/ARTISTIC-ERC/Manufacturing-Model-Codes . 접근 가능한 미러 README: https://github.com/ravinsingh166/Manufacturing-Model-Codes . README에 소개되는 기여자 Alain Ngandjong, Teo Lombardo, Emiliano Primo, Mehdi Chouchane, Abbos Shodiev, Oier Arcelus, Alejandro Franco. 관련 논문 Journal of Power Sources (2021), 229320: https://doi.org/10.1016/j.jpowsour.2020.229320 ; 관련 force field 자료 https://doi.org/10.1002/batt.202000049

미러에는 NMC 소형/두꺼운 전극 예시와 in_structure.run, slurry.run, viscosity_Shear-rate.run 등 입력 스크립트가 있다. 상위 저장소 원본의 현재 커밋/전체 파일 크기 및 원본 라이선스는 이번 조사에서 독립 확인하지 못했다. **미러 README의 CC BY-NC-SA 4.0은 비상업 조건을 포함하므로 상업 사용 가능한 OSI 오픈소스 코드와 같은 등급으로 등록하지 않는다.** 사용 허락 및 원본 권리 확인 전 제품에 복제하지 않는다. https://creativecommons.org/licenses/by-nc-sa/4.0/

LAMMPS 자체는 GPLv2로 제공된다. https://docs.lammps.org/stable/Intro_opensource.html ; https://www.lammps.org/download/ . LAMMPS의 자유 라이선스가 외부 ARTISTIC 입력 모델·데이터의 이용 조건을 변경하지 않는다. 공개된 패키지 후보 https://zenodo.org/records/5956128 는 접근 요청이 필요한 자료로, 즉시 다운로드 가능한 공개 원시 데이터로 카운트하지 않는다. 공식 계산 포털 https://www.erc-artistic.eu/computational-portal/ 도 별도 접근 및 사용 조건을 확인한다.

검증 범위: 입자/미세구조 표현, 지정 전단에서 모의 점도·구조에 대한 민감도와 수치 재현. 실제 장치의 탱크 전체 혼합 시간, 투입 순서, 소비전력, 생산 분산에 대한 독립 검증 아님. 코드 실행/컴파일 및 출력과 실험의 수치 비교는 이번 조사에서 하지 않았다. 실제 상업 사용 허가, 전체 크기, 버전별 재현 성공은 **not found**이다.

### 6.3 D7과 C3 — 추가 축 및 데이터 의미 연결

DaRUS https://doi.org/10.18419/DARUS-5953 는 역회전 동축 교반, 산소 전달, 동력 입력, 운전조건 및 유동/기체 분산 이미지에 관한 자료 후보다. 다축 토크의 부호/축 분리, 회전방향에 따른 인터페이스 검토에 유용할 수 있다. 전극 슬러리 자료가 아니며 이번 조사에서 개별 원시 파일·정확한 크기·라이선스·저자 전체·계측 불확도는 **not found**. 다운로드 및 실제 내용 확인 전 채택하지 않는다.

Battery Value Chain Ontology와 General Process Ontology는 배치·원료·공정·출력·기기의 의미를 정렬하는 참고 자산이다. 저장소: https://github.com/Battery-Value-Chain-Ontology/ontology ; https://github.com/General-Process-Ontology/ontology . CC BY 4.0, TTL 온톨로지. 공개 저장소의 버전 및 import 의존성을 고정하고 실제 클래스 관계를 검토한 뒤 내부 상태/레시피 스키마와 매핑한다. 전체 클래스/트리플 수, 논문 서지사항, TAKT 데이터에 대한 검증 사례는 **not found**. 이 온톨로지는 물리식 또는 실험 정답 데이터가 아니다.

### 6.4 접근 불가 또는 요청 시 제공: 공개 벤치마크가 아닌 자료

| 문헌/경로 | 검색에서 확인한 정보 | 판정 |
|---|---|---|
| Journal of Power Sources Advances 26, 100141 (2024), https://doi.org/10.1016/j.powera.2024.100141 | NMC622 혼합속도 2000/3000/4000 rpm, 유변학 및 수치 비교, data available on request 표기 | 관련 실험이나 자동 다운로드 원자료·라이선스·독립 반복·계측 불확도 not found; 저자 전체는 이번 검색에서 미확인 |
| Energy and AI 22, 100661 (2025), https://doi.org/10.1016/j.egyai.2025.100661 | 파일럿 배치의 1/10/100 s⁻¹ 점도 사례, data on request | 독립 배치 보류 설계의 참고; 원시 공개 다운로드 not found, 저자 전체 미확인 |
| Kim 등 (2026), Journal of Energy Storage 154 B, 121296, https://doi.org/10.1016/j.est.2026.121296 | 볼밀 시간/과혼합 및 재응집 관련 초록 | 장치 상이. 공개 원시 시계열 및 라이선스 not found; 본문 수치 전사하지 않음 |
| 전극 슬러리 균질화 시간+동력+공간품질의 표준 공개 경진대회/벤치마크 | 일반 검색 및 저장소 탐색 | **not found**. 일반 배터리 수명 예측 경진대회는 본 공정의 정답 자료가 아니다 |

요청 시 제공한다는 설명은 재현 가능성의 잠재적 근거일 수 있으나 재사용을 위한 자동 접근, 이용 허락, 파일 형식이 실제 확보되기 전에는 공개 원자료로 분류하지 않는다.

## 7. 계측 불확도: 원시 데이터가 있어도 판정에 필요한 추가 조건

Taylor & Kuyatt (1994), NIST Technical Note 1297, https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

유도량 $y=f(\mathbf x)$, 입력 공분산 $\Sigma$에 대해 1차 근사 $u_y^2=\nabla f^\mathsf T\Sigma\nabla f$, 확장불확도 $U=k_{\rm cov}u_y$. 포함계수와 포함확률의 근거를 별도 기록한다.

독립 토크/속도라는 가정 아래

$$
u_P^2=(2\pi\Gamma)^2u_N^2+(2\pi N)^2u_\Gamma^2.
$$

타레 및 공분산이 있으면 일반식으로 돌아간다. $E=\sum_k P_k\Delta t_k$에서 시간간격 불확도를 무시한 경우

$$
u_E^2=\sum_{j,k}\Delta t_j\Delta t_k\,\mathrm{Cov}(P_j,P_k).
$$

동일 교정/영점 오차가 반복 시간점에 공통이면 독립으로 가정하지 않는다. $Po$를 계산할 경우 독립 입력 가정에서

$$
\left(u_{Po}/Po\right)^2=
\left(u_P/P\right)^2+
\left(u_\rho/\rho\right)^2+
9\left(u_N/N\right)^2+
25\left(u_D/D\right)^2.
$$

$P$가 동일한 $N$에서 유도된 경우 공분산이 존재할 수 있으므로 위 독립 근사 대신 일반식을 사용한다. 식은 NIST의 전파 원리 및 본문의 정의로부터 유도한 것이며 D1–D7의 실제 측정 불확도 수치가 아니다.

| 자산 | 알려진 측정 조건 | 수치 불확도 확인 상태 |
|---|---|---|
| D1 | 5 MHz, A-scan 시간 창/샘플 수 | 교정 정확도, 신호 추출 및 배치간 변동 not found. https://doi.org/10.1016/j.dib.2026.112795 |
| D2 | 실패/성공 레시피 및 포일 계측 | 원료 저울 및 시료 분석 교정·독립 반복 not found. https://doi.org/10.17632/my23r6shy3.1 |
| D3 | 유변계 콘/간극, 전단 시험 범위 및 점별 시간 | 전단응력/점도별 표준불확도·반복 공분산 not found. https://doi.org/10.1007/s10800-025-02340-y |
| D4 | 2 전도도 프로브, 1 s 응답시간, 11회 반복 | 응답시간 ≠ 정확도. 원시 반복 편차는 데이터에서 계산 가능하나 이번에 미계산, 교정 불확도 not found. https://doi.org/10.1016/j.compchemeng.2026.109615 |
| D5 | PIV/PSV, 평면 및 관측 회전수 | 수치 교정·공간 표본 오차 및 독립 배치 수 not found. https://doi.org/10.14278/rodare.264 |
| D6 | CFD 결과 | 실험기 불확도 해당 없음; 수치 불확도 및 수렴 상세 not found. https://doi.org/10.1016/j.dib.2016.08.023 |

정확도, 분해능, 장비 응답시간, 표본간 분산, 배치간 공정 변동을 서로 대체하지 않는다. 위 자료에서 알려지지 않은 교정 불확도에 제조사 카탈로그의 명목 스펙을 대신 넣지 않는다. 재현 시 원자료의 실제 인스트루먼트 메타데이터를 확인한다.

## 8. (e) 보류 검증: 신규 공개 자산으로 실제 수행 가능한 계약

다음은 독립 검증을 위한 사전 설계이며 실제 수치적 예측·합격을 산출한 결과가 아니다. 기존 보고서의 Haberzettl P63, KONA 9 m/s 보류 계획을 반복하는 대신 신규 D1/D4를 대상으로 하며, D3 유변 곡선은 보조 시험으로 둔다.

### 8.1 V1 — 30 L D4 반복 전체 보류: 시간 산출/반복 검증

**목적:** 알려진 장치의 추적자 혼합시간 예측 및 95% 기준 산출 로직을 시험한다. 전극 슬러리 시간 또는 실제 소비전력 검증이 아님을 결과에 명시한다.

입력 고정:
- D4 Fig. 1/Table 1 기하, 30 L, 200 rpm 일정($N=200/60$ s⁻¹), 하부 Rushton/상부 pitched-blade, P1/P2 및 추적자 좌표, 실측 용액 조건과 5 mL 4 M NaOH 투입 이력. 원자료에서 확인한 실제 회전·투입 시간으로 이벤트를 고정한다. https://doi.org/10.1016/j.compchemeng.2026.109615 ; https://doi.org/10.18419/DARUS-5523
- 수치 해석의 25 s 안정화 및 1 s pulse와 실제 실험의 주입을 무조건 동일시하지 않는다. 실제 투입 파형이 원자료에서 확인되지 않으면 그 불확실성을 표시하고 실측 주입 모델의 검증은 보류한다.
- 데이터 관리자가 11회의 독립 실험을 식별하고, 파일명을 고정 정렬한 뒤 예를 들어 1–7번을 훈련, 8–11번을 보류한다. 실제 파일이 11개의 독립 배치를 구분하는지 먼저 검증하고 확인되지 않으면 배치 ID를 제공받을 때까지 보류한다. 파일을 임의 시계열 행 단위로 섞지 않는다. 공개 자료를 이미 읽은 본 보고서가 아니라 별도 평가자가 출력 봉인을 수행한다.

축약 예측기 후보(설계안):
- 균일해지는 말기의 단순 기준선 $1-C_j(t)\approx \exp[-k_j(t-t_{0,j})]$, $k_j$ [s⁻¹], $t_{0,j}$ [s] 지연 시간. 전체 곡선의 과도 진동을 표현하지 못하면 구간 한정 또는 대안 모형을 채택하고, 보류 결과를 본 후 식을 바꾸지 않는다.
- 기준선의 단순 95% 도달시간은 $t_{0,j}+\ln(20)/k_j$ [s]이며 최종 $\hat t_{95}=\max_j\hat t_{95,j}$. 논문 실제 기준과 초기화, overshoot 처리, 밴드/지속 정의가 일치할 때만 비교한다.
- 단순 기준선과 물리 기반 예측기의 성능을 구별한다. 입력이 동일한 반복의 경우 분포의 대표값 및 예측구간을 예측하는 시험으로 간주하고, 난류의 개별 반복 결과까지 결정론적으로 정확히 맞힌다는 주장 금지.

오차:
$$
e_{t,b}=\hat t_{95,b}-t_{95,b}\quad[\mathrm{s}],\qquad
MAE_t=\frac{1}{B}\sum_{b=1}^B |e_{t,b}|.
$$
$B$는 독립 보류 실험 수. $RMSE_C=\sqrt{\sum_{j,k}(\hat C_{jk}-C_{jk})^2/L}$ [무차원], $L$은 사전에 정한 유효 프로브×시각 수. 센서별 점수 및 반복별 편차도 보고한다. 측정된 holdout 최종 농도를 정규화 관측 정의에 쓰는 것과 예측기에게 알려주는 것은 구별한다.

공차: 실제 사용자의 시간 할당 예산 $\delta_t$ [s]와 프로브 응답/표본 간격·독립 반복을 고려한다. 예를 들어 일정상 필요한 최대 오차가 정해지면 그 값을 데이터 평가자가 미리 봉인한다. 1 s 응답 사양을 그대로 ±1 s 정확도라 가정하지 않는다. 공정 요구와 교정이 불명확한 현재 허용오차 숫자는 **not found**. 25 s 규모 벤치마크를 30 s 간격으로만 관측하면 시간 판별이 지나치게 거칠 수 있으므로 물리 적분 서브스텝 및 이벤트 시각 기록을 검증한다(설계안).

### 8.2 V2 — NMC622 D1의 고형분 조건 전체 보류: 구조 회복 관측

**목적:** 실제 배터리 슬러리의 혼합 정지 후 시간에 따른 신호/회복 상태를 예측한다. 회전 중의 혼합 완료시간이나 동력량을 검증하지 않는다.

입력 이력: D1에서 NMC622 63/65/69 wt% 시료를 보정, 67 wt% 전체 조건을 보류하는 설계. 장치 Thinky ARE-250, 동일 시험 컵 및 5 MHz 관측 조건, 초기 A-scan과 실제 데이터의 시간 원점을 입력한다. 초음파 관측 시작의 정확한 물리적 정지 시각 오프셋과 투입·RPM·토크 이력은 확인되지 않으면 not found로 표시한다. 초기 관측에서의 상대 변화 예측으로 한정한다. 출처: https://doi.org/10.17632/vhdf9shds2.2 ; https://doi.org/10.1016/j.dib.2026.112795

후보 모델:
$$
\hat r(t;w_s)=r_\infty(w_s)+[r_0-r_\infty(w_s)]\exp[-t/\tau_r(w_s)].
$$
$\tau_r$ [s], $r$는 사전 정의된 상대 진폭 또는 ToF 변화(각각 무차원 또는 µs), $r_0$는 예측 시작 이전 실제 관측값. 보정 조건에서만 $\tau_r(w_s)$ 및 $r_\infty(w_s)$ 관계를 맞추고 함수 형태·시간 창·처리 코드를 고정한 후 67 wt% 전체를 공개한다. Holdout 평탄값을 미리 읽어서 초기화/정규화하지 않는다. 단일 지수의 방향 또는 함수 형태가 틀릴 수 있는 것을 포함해 평가한다.

예측 observable: $A_r(t)$ [–], $\Delta \mathrm{ToF}(t)$ [µs], 사전에 고정한 실제 경과시각에서의 curve error. 예:

$$
RMSE_{\rm ToF}=\sqrt{\frac1L\sum_{k=1}^L(\widehat{\Delta\mathrm{ToF}}_k-\Delta\mathrm{ToF}_k)^2}
\quad[\mu s].
$$

$L$은 유효 공통 시간점 수. 상대진폭은 같은 형태의 무차원 RMSE로 계산한다. 실제 보류 자료가 여러 배치라면 배치별 RMSE와 배치 수를 따로 보고한다. 허용오차는 초음파 활용 목적, 신호 계측 불확도, 독립 반복 측정 및 다운스트림 품질 판정에 필요한 허용오차에 따라 평가 전 승인한다. 초음파 오차를 실제 슬러리 품질 허용치로 변환하는 독립 상관식은 **not found**. 따라서 초음파 검증은 보조 관측층으로만 채택한다.

### 8.3 V3 — D3 유변학의 단계/시간 보류 시험

D3 Zenodo와 논문 Fig. 1, Table S1, Table 2에서 실제 파일의 단계 ID·혼합시간·온도·전단 시험 순서·곡선 값을 확인한 뒤, 동일 레시피의 일부 시간곡선 전체 또는 한 단계의 후반 시점 전체를 보류한다. 예컨대 충분한 앞 시점 곡선이 있는 AC 투입 단계의 마지막 시점을 결과 확인 전 보류하되, 실제 파일의 시각 목록이 확인된 뒤 목록과 SHA256을 고정한다. 20°C, 0.1–1000 s⁻¹ 전단 격자 및 프로토콜은 원문의 조건을 사용한다. https://doi.org/10.5281/zenodo.15805287 ; https://doi.org/10.1007/s10800-025-02340-y

같은 곡선의 전단속도 행을 무작위로 분리하는 것만으로 새 혼합 이력 예측을 검증하지 않는다. 예측 관측값은 정해진 시간·전단에서의 $\hat\tau$ [Pa] 및 $\hat\eta$ [Pa·s]이다. 양의 점도에서

$$
RMSE_{\log\eta}=\sqrt{\frac1L\sum_{\ell=1}^L\ln^2(\hat\eta_\ell/\eta_\ell)}.
$$

$L$은 사전에 지정한 유효 전단점 수, 무차원. $\hat\eta-\eta$ [Pa·s]도 각 주요 전단속도에 대해 기록한다. D3는 활성탄 EDLC라는 사실을 시험 이름에 표시한다. 실제 전극 슬러리 품질 합격 공차는 not found이다. ZIP 및 Table S1 실제 파싱/수치 적합을 하지 않아 현재 점수는 not found이다.

### 8.4 V4 — 실제 장치에서만 완성 가능한 통합 에너지·시간 보류 시험

기존 보고서의 Eirich 공개 곡선/표는 임시 참조로 유지하고, 실제 생산 장치의 독립 배치에서 다음 동시 관측을 확보한다.

입력: 배치 질량·초기 고형분, 시간별 $\Delta m_i,s_i$, 기하/축/회전수, 초기 독립 유변학 및 입도/공간 분산, 온도·냉각/진공 조건, 토크 타레·전력 경계. 출력(봉인): 실측 토크 및 전력, 단계별/전체 에너지, 사전 고정 위치별 성분, 시간별 입도, 동일 유변 프로토콜, 실제 합격 여부 및 시간. 입력/출력 동기화가 없으면 결측 표시한다. 설계 근거: https://doi.org/10.3390/batteries9120581 ; https://doi.org/10.14356/kona.2023006 ; https://doi.org/10.17632/vhdf9shds2.2 ; https://doi.org/10.1016/j.compchemeng.2026.109615

예측 모드 A: 실측 토크 또는 전력을 입력하면 품질 상태의 시간 변화만 평가. 모드 B: 명령 속도·투입 이력 및 독립 재료 계수로부터 토크/전력 및 품질 상태를 함께 예측. **A를 B의 에너지 예측 합격으로 인정하지 않는다.**

오차 정의:
- $e_E=\hat E-E$ [J], 상대오차 $100e_E/E$ [%], $E>0$.
- $e_e=\hat e-e$ [J/kg 또는 Wh/dm³], 동일 분모.
- $RMSE_P$ [W], 불균등 시각이면 $\sqrt{\sum_k \Delta t_k(\hat P_k-P_k)^2/\sum_k\Delta t_k}$.
- $e_h=100(\hat h-h)$ [percentage point], 정의된 위치/성분 가중치.
- $e_d=\hat d-d$ [µm], 동일 입도 지표·희석 처리.
- $e_t=\hat t_{\rm ready}-t_{\rm ready}$ [s], 마지막 실패·최초 합격 시각 사이의 실측 시간 구간 및 미도달/우측 검열 분리.

이 식들은 검증 점수의 정의이다. 통합 모델의 독립 실측 데이터, 실제 합격 점수 및 공차는 **not found**. 이 상태에서는 TAKT의 해당 물리 프로파일을 실측 검증 완료로 표시하지 않는다.

### 8.5 결과 확인 전 공차 및 판정 규칙

현장 의사결정 기준에서 $\delta_t$ [s], $\delta_E$ [J], $\delta_h$ [percentage point], $\delta_d$ [µm], $\delta_\eta$ [Pa·s 또는 log ratio]를 산정하고 승인한다. 예를 들어 일정의 허용 지연, 유틸리티 비용 오차 허용액, 후속 코팅 품질 사양에서 역산한다. 전력 단가 $p_E$ [원/kWh]가 고정이고 에너지 비용만 평가하면 $\delta_E[\mathrm{kWh}]\le\delta_{\rm cost}[\mathrm{원}]/p_E$가 한 방법이다(설계안). 공정 실측 불확도가 사용 목적의 공차를 초과하면 비교 정밀도가 충분하지 않으므로 미판정한다.

스칼라 오차 $e$ 및 확장불확도 $U_e$를 사용한 보수적 판정 예:

$$
|e|+U_e\le \delta\Rightarrow pass,\quad
|e|-U_e>\delta\Rightarrow fail.
$$

그 사이 inconclusive. 불확도 일반 원칙: https://www.nist.gov/pml/nist-technical-note-1297 . 이 규칙은 본 연구 제안이며 NIST가 전극 슬러리용 특정 acceptance rule을 지정했다는 뜻이 아니다. 보류 평가 전에 승인된 tolerance, 훈련 데이터와 보류 목록의 hash, 모형 버전, 관측 단위·분모, 반복 수, 불확도 계산법을 봉인한다. 실제 결과를 본 다음 공차를 넓혀 합격시키지 않는다. 표본수가 작으면 평균만 제시하지 말고 개별 배치 오차와 미판정 수를 함께 보고한다.

## 9. 공통 물리 엔진에서 구현 순서와 알려진 결함 처리

프로젝트 내부 brief의 저장/복원 및 공정 독립 실행 구조에 맞춘 설계안이다.

| 순서 | 작업 | 통과 조건 |
|---|---|---|
| 1 | D1/D2/D3/D4/D5의 manifest 작성 및 실제 파일 다운로드 | DOI/version/license/hash/bytes/파일 구조 확인; 실패는 결측 기록 |
| 2 | 단위·질량·전력·시간 계측 장부 구현 | 합성 보존/단위 시험, event boundary, 축 방향 및 분모 오류 없음 |
| 3 | D6 유변 입력 및 C1 수치 참조기 | 원문 조건의 계산 재현, 수치/실험 증거 라벨 분리 |
| 4 | D4 혼합시간 보류 시험 | 독립 반복의 공차 승인 및 time/error/uncertainty 보고 |
| 5 | D1 회복 및 D3 단계별 유변학 보류 시험 | 각각 별도 관측층과 적용영역 안에서만 합격 |
| 6 | 실제 배터리 장치의 독립 동력 교정 | torque-speed map, Po–Re 구간, 기하와 물질 고정, 측정 교정 |
| 7 | 실제 배치 V4 통합 검증 | 전체 출력과 불확도, 사전 승인 시간·에너지·품질 조건에 합격 |

합성 단위 테스트(문헌에서 관측한 값이 아닌 생성 입력): $N=2$ s⁻¹, $\Gamma=1$ N·m, 60 s 정속·일정토크라면 $P=4\pi$ W, $E=240\pi$ J. 상태 저장 후 30 s + 30 s 연속 실행을 한 번의 60 s와 비교한다. 토크를 합산할 축 경계, 질량분모, 전기 대기와 유체 에너지의 차이를 점검한다. 이 테스트는 수식/저장복원 검증이며 실험 정확도 승인 아님.

프로파일 결과는 verified_for: mass_balance, shaft_work, tracer_mixing_time, rest_signal, rheology_curve 등의 부분 태그로 분리한다. 실험과 수치 각각의 검증을 섞지 않는다. 범위 밖이면 unknown/out_of_domain, 장비 로그 부족은 measurement_missing, 라이선스 미확인은 licence_pending, 수치 불안정은 numerical_failure, 도달하지 않으면 censored/unfinished 등으로 표기한다. 실패 상태가 비용장부에서 무료 완료로 변환되지 않도록 시간 및 에너지의 이미 소비된 부분을 보존한다.

**재현성의 한계와 독자 결정:** 논문의 그림 및 저장소 설명을 읽었으나 모든 바이너리 원자료/코드를 실제 다운로드·실행하지 않았다. 일부 원문/그림 접근과 저장소 파일 상세 확인은 제한되었다. 데이터 크기와 해시의 경우 게시 메타데이터를 인용했으며 직접 검산한 값이 아니다. 라이선스가 명시되지 않은 파일은 not found로 처리했다. D1/D4의 보류 조건 및 공차 산출법은 본 조사에서 선택한 비교 설계이며 실제 독립 검증에 합격한 결과는 없다. 상용 솔버 결과, 비상업 제한 모델, 공개 데이터 및 코드의 차이를 보존하였다. 서로 다른 공정을 보완 자료로 채택한 것은 한 배치에서 필요한 모든 관측이 공개된 자료를 찾지 못한 데 따른 선택이며, 전극 슬러리의 통합 검증을 대신하지 않는다.

## 10. 이 관점에서 우리 사례의 판단이 어떻게 바뀌는가 — 권고와 근거 매핑

| 권고 | 우리 엔진의 변경 | 원문/원자료 URL |
|---|---|---|
| M104-D01 | NMC622 시간신호 원자료로 정지 후 상태 회복층부터 독립 검증. 혼합 중 에너지와 분리 | https://doi.org/10.17632/vhdf9shds2.2 ; https://doi.org/10.1016/j.dib.2026.112795 |
| M104-D02 | 실패 배치·투입순서·숙성을 이벤트와 물질 상태에 기록. 성공률 계수는 미확정 | https://doi.org/10.17632/my23r6shy3.1 ; https://doi.org/10.5796/electrochemistry.21-00076 |
| M104-D03 | EDLC의 단계 유변학 데이터로 상태모형 및 비단조 거동 시험. LIB 계수 직접 이식 금지 | https://doi.org/10.5281/zenodo.15805287 ; https://doi.org/10.1007/s10800-025-02340-y |
| M104-D04 | 30 L 실험 원시 프로브로 95% 혼합시간 산출·반복 편차·시간 서브스텝 시험 | https://doi.org/10.18419/DARUS-5523 ; https://doi.org/10.1016/j.compchemeng.2026.109615 |
| M104-D05 | 공간 CFD의 별도 희석 입자 벤치마크 구축. 고농도 전극 슬러리 보증은 금지 | https://doi.org/10.14278/rodare.264 ; https://doi.org/10.1016/j.mineng.2022.107679 |
| M104-D06 | 비뉴턴 계수와 추적자 곡선을 수치 회귀 시험으로 쓰되 실험 증거로 승격 금지 | https://doi.org/10.1016/j.dib.2016.08.023 |
| M104-D07 | 동력 장부를 회전축/전기/분모별 분리, 실제 장치의 Po–Re 및 유변 계수 독립 식별 | https://doi.org/10.1002/aic.690030103 ; https://doi.org/10.1080/00219592.2024.2387459 ; https://doi.org/10.1002/elsc.201600096 |
| M104-D08 | OpenFOAM은 오프라인 참조 모델, 코드 버전/기하/정칙화 및 응력 모멘트 검증 | https://openfoam.org/licence/ ; https://github.com/OpenFOAM/OpenFOAM-14/blob/master/tutorials/resources/blockMesh/mixerVessel2D ; https://cpp.openfoam.org/v13/classFoam_1_1laminarModels_1_1generalisedNewtonianViscosityModels_1_1HerschelBulkley.html ; https://doc.openfoam.com/2312/tools/post-processing/function-objects/forces/forces/ |
| M104-D09 | ARTISTIC은 비상업 권리 확인 후 오프라인 연구 후보로만 사용; LAMMPS 라이선스 별도 | https://github.com/ARTISTIC-ERC/Manufacturing-Model-Codes ; https://github.com/ravinsingh166/Manufacturing-Model-Codes ; https://creativecommons.org/licenses/by-nc-sa/4.0/ ; https://docs.lammps.org/stable/Intro_opensource.html |
| M104-D10 | 물질·레시피·설비·측정의 식별자를 공통 온톨로지와 비교하되 물리 검증으로 카운트하지 않음 | https://github.com/Battery-Value-Chain-Ontology/ontology ; https://github.com/General-Process-Ontology/ontology |
| M104-D11 | 데이터 파일별 출처·라이선스·원시/그림/수치 구분, 계측 불확도 및 독립 보류 공차 봉인 | https://www.nist.gov/pml/nist-technical-note-1297 ; https://doi.org/10.18419/DARUS-5523 ; https://doi.org/10.17632/vhdf9shds2.2 |
| M104-D12 | 통합 실제 균질화 시간/에너지 승인 보류. 장치별 동기화된 원시 입력·출력과 현장 허용오차 확보 후 판정 | https://doi.org/10.3390/batteries9120581 ; https://doi.org/10.14356/kona.2023006 ; https://doi.org/10.3390/polym13224033 ; https://www.nist.gov/pml/nist-technical-note-1297 |

**최종 결론:** 공개 자료가 있다는 사실과 우리 전극 슬러리 모델이 실제 균질화 시간·에너지까지 검증되었다는 사실을 분리한다. 가장 먼저 D4의 실제 혼합시간 원자료, D1의 실제 배터리 시간 관측, D3의 유변 자료를 수집하여 각각의 검증 층을 구축한다. D2는 실패 레시피, D5/D6/C1은 별도 물리/수치 재현 근거로 둔다. 동시에 실제 장치에서 토크·회전수·전력·질량·공간 품질이 짝지어진 독립 배치 로그를 취득해야 최종 공정 모델의 신뢰성을 판단할 수 있다. 완전 공개된 동일 배치 통합 데이터 및 보편적인 공차·균질화 계수는 not found.
